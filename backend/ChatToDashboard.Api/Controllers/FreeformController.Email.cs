using ChatToDashboard.Api.Email;
using ChatToDashboard.Api.Freeform;
using ChatToDashboard.Api.Rendering;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

/// <summary>طلب «نسخة البريد»: أي الشرائح (all | first | current) وملاحظة المرسل.</summary>
public class FreeformEmailRequest
{
    /// <summary>all (افتراضي) | first (أول <see cref="Count"/>) | current (الشريحة <see cref="Index"/> وحدها).</summary>
    public string? Slides { get; set; }
    public int? Index { get; set; }
    public int? Count { get; set; }
    public string? Note { get; set; }
    /// <summary>شكل الرسالة للصفحات العادية: text (نص حقيقي والرسوم صور — افتراضي للمستند) أو image (الصفحة صورة مطابقة).</summary>
    public string? Mode { get; set; }
}

// «نسخة البريد» لتصميم حر: الصفحة تُصوَّر على الخادم (Chromium) وتُبنى منها رسالة HTML تصلح لبرامج البريد.
public partial class FreeformController
{
    private static readonly Presentations.PresentationAssistantService.RateLimiter EmailLimiter = new(15, TimeSpan.FromMinutes(10));

    /// <summary>هل التصوير متاح على هذا الخادم (لإظهار السبب في النافذة قبل المحاولة).</summary>
    [HttpGet("email/status")]
    public IActionResult EmailStatus([FromServices] PageRenderService render) =>
        Ok(new { available = render.ChromiumPath() is not null, reason = render.ChromiumPath() is null ? PageRenderService.UnavailableMessage : null });

    /// <summary>خيارات التصوير من الطلب: مفتاحها (للتخزين المؤقت) وفهارس الشرائح (null = الكل).</summary>
    internal static (string Key, List<int>? Slides) EmailOptions(FreeformEmailRequest? r, int maxSlides)
    {
        var mode = (r?.Slides ?? "all").Trim().ToLowerInvariant();
        if (mode == "current" && r?.Index is { } i && i >= 0) return ($"one:{i}", new List<int> { i });
        if (mode == "first" && r?.Count is { } n && n > 0) { n = Math.Min(n, maxSlides); return ($"first:{n}", Enumerable.Range(0, n).ToList()); }
        return ($"all:{maxSlides}", null);
    }

    /// <summary>هل تُبنى الرسالة نصًّا حقيقيًّا: للصفحات العادية فقط (لا الشرائح والحركة)؛ الافتراضي نص للمستند وصورة لغيره.</summary>
    internal static bool EmailRich(string? mode, string kind)
    {
        if (kind is "slides" or "motion") return false;
        return (mode ?? "").Trim().ToLowerInvariant() switch { "text" => true, "image" => false, _ => kind == "doc" };
    }

    /// <summary>عنوان المنصة كما يراه مستلم الرسالة: <c>Rendering:PublicBaseUrl</c> إن ضُبط، وإلا عنوان الطلب الحالي.</summary>
    private string PublicBaseUrl()
    {
        var configured = HttpContext.RequestServices.GetRequiredService<IConfiguration>()["Rendering:PublicBaseUrl"]?.Trim();
        return string.IsNullOrEmpty(configured) ? $"{Request.Scheme}://{Request.Host}" : configured.TrimEnd('/');
    }

    private async Task<EmailModel> EmailModelAsync(FreeformDesign d, EmailSnapshot snap, string? note, CancellationToken ct)
    {
        var baseUrl = PublicBaseUrl();
        string? open = null;
        if (d.PresentationId is not null && await _presentations.GetAsync(d.PresentationId, ct) is { IsActive: true } p)
        {
            var orgSlug = p.OrganizationId is null ? null : (await _organizations.FindByIdAsync(p.OrganizationId, ct))?.Slug;
            open = baseUrl + p.PublicPath(orgSlug);
        }
        note = string.IsNullOrWhiteSpace(note) ? null : note.Trim();
        if (note is { Length: > 2000 }) note = note[..2000];
        return new EmailModel
        {
            Title = d.Title, Kind = snap.Kind, Lang = snap.Lang, Note = note, Total = snap.Total, Truncated = snap.Truncated, OpenUrl = open, BodyJson = snap.BodyJson,
            Images = snap.Images.Select(i => new EmailImage($"{baseUrl}/api/freeform/email/{snap.Id}/{i.Idx}.jpg", i.Width, i.Height, i.SourceIndex)).ToList(),
        };
    }

    /// <summary>يجهّز نسخة البريد: يصوّر الصفحة (أو يعيد استخدام لقطة الإصدار نفسه بالخيارات نفسها) ويعيد HTML الرسالة ونصها.</summary>
    [HttpPost("{id}/email")]
    public async Task<IActionResult> Email(string id, [FromBody] FreeformEmailRequest? request, [FromServices] PageRenderService render, [FromServices] EmailSnapshotStore snapshots, CancellationToken ct)
    {
        var cur = await CurrentAsync(ct); if (cur is null) return Unauthorized();
        var (user, selection) = cur.Value;
        var (d, _, err) = await LoadAsync(id, user, selection, FreeformAccess.View, ct); if (err is not null) return err;
        if (string.IsNullOrWhiteSpace(d!.Html)) return BadRequest(new { error = "لا توجد صفحة لتجهيزها بعد." });
        var config = HttpContext.RequestServices.GetRequiredService<IConfiguration>();
        var max = Math.Clamp(config.GetValue("Rendering:EmailMaxSlides", 20), 1, 40);
        var (key, slides) = EmailOptions(request, max);
        var rich = EmailRich(request?.Mode, d.Kind);
        if (rich) { key = "text"; slides = null; }
        var snap = await snapshots.FindAsync(d.Id, d.Version, key, ct);
        var cached = snap is not null;
        if (snap is null)
        {
            if (render.ChromiumPath() is null) return StatusCode(503, new { error = PageRenderService.UnavailableMessage, code = "render_unavailable" });
            if (!EmailLimiter.TryConsume(user.Id)) return StatusCode(429, new { error = "جهّزت رسائل كثيرة في وقت قصير — انتظر بضع دقائق ثم حاول." });
            var html = ApplyBrandAssets(d.Html, await BrandAsync(d.EntityId, ct, d.IdentityId));
            html = FreeformDataBlock.EnsureBlocksKit(html);
            html = FreeformDataBlock.EnsureMotionKit(html);
        html = FreeformDataBlock.EnsurePopupKit(html);
            PageRenderResult result;
            try { result = await render.RenderAsync(new PageRenderRequest { Html = html, Kind = d.Kind, Slides = slides, MaxImages = max, Rich = rich }, ct); }
            catch (PageRenderException ex) { return StatusCode(502, new { error = ex.Message, code = "render_failed" }); }
            if (result.Images.Count == 0 && result.BodyJson is null) return StatusCode(502, new { error = "لم ينتج عن تصوير الصفحة أي صورة.", code = "render_failed" });
            snap = await snapshots.SaveAsync(d.Id, d.Version, key, d.Kind, user.Id, result, ct);
        }
        var model = await EmailModelAsync(d, snap, request?.Note, ct);
        return Ok(new
        {
            snapshotId = snap.Id, subject = model.Title, html = EmailHtmlBuilder.BuildFragment(model), text = EmailHtmlBuilder.BuildText(model),
            images = model.Images.Select(i => new { url = i.Url, width = i.Width, height = i.Height, index = i.SourceIndex }),
            total = snap.Total, truncated = snap.Truncated, lang = snap.Lang, kind = snap.Kind, version = snap.Version, cached,
            publishedUrl = model.OpenUrl, mode = snap.BodyJson is null ? "image" : "text", fallback = rich && snap.BodyJson is null,
        });
    }

    /// <summary>صورة من لقطة بريد بلا دخول (برامج البريد تجلبها عند فتح الرسالة)؛ المعرّف عشوائي 24 hex.</summary>
    [HttpGet("email/{snapshotId}/{file}")]
    [AllowAnonymous]
    [ResponseCache(Duration = 86400 * 365, Location = ResponseCacheLocation.Any)]
    public async Task<IActionResult> EmailImage(string snapshotId, string file, [FromServices] EmailSnapshotStore snapshots, CancellationToken ct)
    {
        var m = System.Text.RegularExpressions.Regex.Match(file, @"^(\d{1,3})\.jpg$");
        if (!m.Success || !System.Text.RegularExpressions.Regex.IsMatch(snapshotId, "^[0-9a-f]{24}$")) return NotFound();
        var bytes = await snapshots.ImageAsync(snapshotId, int.Parse(m.Groups[1].Value), ct);
        if (bytes is null) return NotFound();
        Response.Headers["X-Content-Type-Options"] = "nosniff";
        return File(bytes, "image/jpeg");
    }

    /// <summary>مسودة <c>.eml</c> للقطة مجهّزة: الصور مضمّنة داخل الملف، يفتحها Outlook رسالة جاهزة للإرسال.</summary>
    [HttpPost("{id}/email/{snapshotId}/eml")]
    public async Task<IActionResult> EmailDraft(string id, string snapshotId, [FromBody] FreeformEmailRequest? request, [FromServices] EmailSnapshotStore snapshots, CancellationToken ct)
    {
        var cur = await CurrentAsync(ct); if (cur is null) return Unauthorized();
        var (user, selection) = cur.Value;
        var (d, _, err) = await LoadAsync(id, user, selection, FreeformAccess.View, ct); if (err is not null) return err;
        var snap = await snapshots.GetAsync(snapshotId, ct);
        if (snap is null || snap.DesignId != d!.Id) return NotFound(new { error = "اللقطة غير موجودة — جهّز الرسالة من جديد." });
        var model = await EmailModelAsync(d, snap, request?.Note, ct);
        var images = new List<byte[]>();
        foreach (var i in snap.Images) images.Add(await snapshots.ImageAsync(snap.Id, i.Idx, ct) ?? Array.Empty<byte>());
        return File(EmailHtmlBuilder.BuildEml(model, images), "message/rfc822", Slugify(d.Title) + ".eml");
    }

    // ---------------- إرسال المنصة: الآن والمجدول (لمن يرى التصميم) ----------------
    private static readonly Presentations.PresentationAssistantService.RateLimiter SendLimiter = new(10, TimeSpan.FromMinutes(10));

    private async Task<(Users.AppUser? User, FreeformDesign? Design, IActionResult? Error)> SendTargetAsync(string id, CancellationToken ct)
    {
        var cur = await CurrentAsync(ct); if (cur is null) return (null, null, Unauthorized());
        var (user, selection) = cur.Value;
        var (d, _, err) = await LoadAsync(id, user, selection, FreeformAccess.View, ct);
        return err is not null ? (null, null, err) : (user, d, null);
    }

    [HttpGet("{id}/email/schedules")]
    public async Task<IActionResult> EmailSchedules(string id, [FromServices] EmailScheduleService svc, CancellationToken ct)
    { var (u, d, e) = await SendTargetAsync(id, ct); return e ?? await EmailSendEndpoints.StatusAsync(svc, u!, "design", d!.Id, ct); }

    [HttpPost("{id}/email/schedules")]
    public async Task<IActionResult> EmailScheduleCreate(string id, [FromBody] EmailScheduleRequest? r, [FromServices] EmailScheduleService svc, CancellationToken ct)
    { var (u, d, e) = await SendTargetAsync(id, ct); return e ?? await EmailSendEndpoints.CreateAsync(svc, u!, "design", d!.Id, d.Title, PublicBaseUrl(), r, ct); }

    [HttpPut("{id}/email/schedules/{scheduleId}")]
    public async Task<IActionResult> EmailScheduleUpdate(string id, string scheduleId, [FromBody] EmailScheduleRequest? r, [FromServices] EmailScheduleService svc, CancellationToken ct)
    { var (u, d, e) = await SendTargetAsync(id, ct); return e ?? await EmailSendEndpoints.UpdateAsync(svc, u!, "design", d!.Id, scheduleId, PublicBaseUrl(), r, ct); }

    [HttpDelete("{id}/email/schedules/{scheduleId}")]
    public async Task<IActionResult> EmailScheduleDelete(string id, string scheduleId, [FromServices] EmailScheduleService svc, CancellationToken ct)
    { var (u, d, e) = await SendTargetAsync(id, ct); return e ?? await EmailSendEndpoints.DeleteAsync(svc, u!, "design", d!.Id, scheduleId, ct); }

    [HttpPost("{id}/email/schedules/{scheduleId}/run")]
    public async Task<IActionResult> EmailScheduleRun(string id, string scheduleId, [FromServices] EmailScheduleService svc, CancellationToken ct)
    {
        var (u, d, e) = await SendTargetAsync(id, ct); if (e is not null) return e;
        if (!SendLimiter.TryConsume(u!.Id)) return StatusCode(429, new { error = "أرسلت رسائل كثيرة في وقت قصير — انتظر بضع دقائق." });
        return await EmailSendEndpoints.RunAsync(svc, u, "design", d!.Id, scheduleId, ct);
    }

    [HttpPost("{id}/email/send")]
    public async Task<IActionResult> EmailSend(string id, [FromBody] EmailScheduleRequest? r, [FromServices] EmailScheduleService svc, CancellationToken ct)
    {
        var (u, d, e) = await SendTargetAsync(id, ct); if (e is not null) return e;
        if (!SendLimiter.TryConsume(u!.Id)) return StatusCode(429, new { error = "أرسلت رسائل كثيرة في وقت قصير — انتظر بضع دقائق." });
        return await EmailSendEndpoints.SendAsync(svc, u, "design", d!.Id, PublicBaseUrl(), r, ct);
    }
}
