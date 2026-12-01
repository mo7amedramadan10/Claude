using ChatToDashboard.Api.Email;
using ChatToDashboard.Api.Rendering;
using ChatToDashboard.Api.Share;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

public class ShareEmailRequest { public string? Note { get; set; } }

// «نسخة البريد» للوحة متابعة منشورة: صورة اللوحة بأرقامها الآن + زر يفتح الرابط الحيّ. لصاحب الرابط.
public partial class ShareController
{
    private static readonly Presentations.PresentationAssistantService.RateLimiter BoardEmailLimiter = new(15, TimeSpan.FromMinutes(10));

    private string PublicBaseUrl()
    {
        var configured = HttpContext.RequestServices.GetRequiredService<IConfiguration>()["Rendering:PublicBaseUrl"]?.Trim();
        return string.IsNullOrEmpty(configured) ? $"{Request.Scheme}://{Request.Host}" : configured.TrimEnd('/');
    }

    private async Task<(SharedDashboard? Share, IActionResult? Error)> OwnShareAsync(string id, CancellationToken ct)
    {
        var entry = await _store.GetAsync(id, ct);
        if (entry is null || entry.CreatedByUserId != UserId) return (null, NotFound(new { error = "الرابط غير موجود." }));
        if (!entry.IsLive) return (null, BadRequest(new { error = "رابط هذه اللوحة موقوف أو منتهٍ — انشرها من جديد ثم جهّز الرسالة." }));
        return (entry, null);
    }

    /// <summary>يصوّر اللوحة المنشورة الآن (بأرقام محدَّثة) ويعيد HTML الرسالة ونصها — بالشكل نفسه لنسخة بريد تصميم حر.</summary>
    [HttpPost("{id}/email")]
    public async Task<IActionResult> Email(string id, [FromBody] ShareEmailRequest? request, [FromServices] DashboardEmailService boards, CancellationToken ct)
    {
        var (share, err) = await OwnShareAsync(id, ct); if (err is not null) return err;
        if (!boards.Available) return StatusCode(503, new { error = PageRenderService.UnavailableMessage, code = "render_unavailable" });
        if (!BoardEmailLimiter.TryConsume(UserId)) return StatusCode(429, new { error = "جهّزت رسائل كثيرة في وقت قصير — انتظر بضع دقائق ثم حاول." });
        EmailSnapshot snap;
        try { snap = await boards.CaptureAsync(share!, UserId, ct); }
        catch (PageRenderException ex) { return StatusCode(502, new { error = ex.Message, code = "render_failed" }); }
        var model = boards.Model(share!, snap, PublicBaseUrl(), await OrgSlugAsync(share!.OrganizationId, ct), request?.Note);
        return Ok(new
        {
            snapshotId = snap.Id, subject = model.Title, html = EmailHtmlBuilder.BuildFragment(model), text = EmailHtmlBuilder.BuildText(model),
            images = model.Images.Select(i => new { url = i.Url, width = i.Width, height = i.Height, index = i.SourceIndex }),
            total = 0, truncated = snap.Truncated, lang = snap.Lang, kind = "track", cached = false, publishedUrl = model.OpenUrl, mode = "image", fallback = false,
        });
    }

    /// <summary>مسودة <c>.eml</c> للقطة مجهّزة (الصور داخل الملف).</summary>
    [HttpPost("{id}/email/{snapshotId}/eml")]
    public async Task<IActionResult> EmailDraft(string id, string snapshotId, [FromBody] ShareEmailRequest? request, [FromServices] DashboardEmailService boards, [FromServices] EmailSnapshotStore snapshots, CancellationToken ct)
    {
        var (share, err) = await OwnShareAsync(id, ct); if (err is not null) return err;
        var snap = await snapshots.GetAsync(snapshotId, ct);
        if (snap is null || snap.DesignId != DashboardEmailService.SnapshotOwner(share!.Id)) return NotFound(new { error = "اللقطة غير موجودة — جهّز الرسالة من جديد." });
        var model = boards.Model(share, snap, PublicBaseUrl(), await OrgSlugAsync(share.OrganizationId, ct), request?.Note);
        var images = new List<byte[]>();
        foreach (var i in snap.Images) images.Add(await snapshots.ImageAsync(snap.Id, i.Idx, ct) ?? Array.Empty<byte>());
        return File(EmailHtmlBuilder.BuildEml(model, images), "message/rfc822", "dashboard.eml");
    }

    // ---------------- إرسال المنصة: الآن والمجدول ----------------
    private static readonly Presentations.PresentationAssistantService.RateLimiter SendLimiter = new(10, TimeSpan.FromMinutes(10));

    private async Task<(Users.AppUser? User, SharedDashboard? Share, IActionResult? Error)> SendTargetAsync(string id, CancellationToken ct)
    {
        var (share, err) = await OwnShareAsync(id, ct); if (err is not null) return (null, null, err);
        var user = await _users.FindByIdAsync(UserId, ct);
        return user is null ? (null, null, Unauthorized()) : (user, share, null);
    }

    [HttpGet("{id}/email/schedules")]
    public async Task<IActionResult> EmailSchedules(string id, [FromServices] EmailScheduleService svc, CancellationToken ct)
    { var (u, _, e) = await SendTargetAsync(id, ct); return e ?? await EmailSendEndpoints.StatusAsync(svc, u!, "share", id, ct); }

    [HttpPost("{id}/email/schedules")]
    public async Task<IActionResult> EmailScheduleCreate(string id, [FromBody] EmailScheduleRequest? r, [FromServices] EmailScheduleService svc, CancellationToken ct)
    { var (u, sh, e) = await SendTargetAsync(id, ct); return e ?? await EmailSendEndpoints.CreateAsync(svc, u!, "share", id, sh!.Question, PublicBaseUrl(), r, ct); }

    [HttpPut("{id}/email/schedules/{scheduleId}")]
    public async Task<IActionResult> EmailScheduleUpdate(string id, string scheduleId, [FromBody] EmailScheduleRequest? r, [FromServices] EmailScheduleService svc, CancellationToken ct)
    { var (u, _, e) = await SendTargetAsync(id, ct); return e ?? await EmailSendEndpoints.UpdateAsync(svc, u!, "share", id, scheduleId, PublicBaseUrl(), r, ct); }

    [HttpDelete("{id}/email/schedules/{scheduleId}")]
    public async Task<IActionResult> EmailScheduleDelete(string id, string scheduleId, [FromServices] EmailScheduleService svc, CancellationToken ct)
    { var (u, _, e) = await SendTargetAsync(id, ct); return e ?? await EmailSendEndpoints.DeleteAsync(svc, u!, "share", id, scheduleId, ct); }

    [HttpPost("{id}/email/schedules/{scheduleId}/run")]
    public async Task<IActionResult> EmailScheduleRun(string id, string scheduleId, [FromServices] EmailScheduleService svc, CancellationToken ct)
    {
        var (u, _, e) = await SendTargetAsync(id, ct); if (e is not null) return e;
        if (!SendLimiter.TryConsume(UserId)) return StatusCode(429, new { error = "أرسلت رسائل كثيرة في وقت قصير — انتظر بضع دقائق." });
        return await EmailSendEndpoints.RunAsync(svc, u!, "share", id, scheduleId, ct);
    }

    [HttpPost("{id}/email/send")]
    public async Task<IActionResult> EmailSend(string id, [FromBody] EmailScheduleRequest? r, [FromServices] EmailScheduleService svc, CancellationToken ct)
    {
        var (u, _, e) = await SendTargetAsync(id, ct); if (e is not null) return e;
        if (!SendLimiter.TryConsume(UserId)) return StatusCode(429, new { error = "أرسلت رسائل كثيرة في وقت قصير — انتظر بضع دقائق." });
        return await EmailSendEndpoints.SendAsync(svc, u!, "share", id, PublicBaseUrl(), r, ct);
    }
}
