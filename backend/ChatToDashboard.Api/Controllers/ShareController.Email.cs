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
}
