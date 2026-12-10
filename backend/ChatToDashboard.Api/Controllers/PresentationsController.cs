using System.Text;
using ChatToDashboard.Api.Decks;
using ChatToDashboard.Api.Freeform;
using ChatToDashboard.Api.Organizations;
using ChatToDashboard.Api.Presentations;
using ChatToDashboard.Api.Users;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

/// <summary>
/// العروض التقديمية (صفحات HTML مرفوعة) على مستوى المنظمة — انظر <see cref="Presentation"/>.
/// المسار العام <c>/p/{id}</c> يعرض صفحة مشاهدة (wwwroot/presentation.html) تضع المحتوى داخل iframe
/// بسمة <c>sandbox</c> بلا <c>allow-same-origin</c>: فالصفحة المرفوعة تعمل بأصل معتم لا يقرأ كوكي
/// النظام ولا ينادي واجهاته بصلاحيات المشاهد. مسار المحتوى نفسه يرسل ترويسة CSP sandbox احتياطًا
/// لمن يفتحه مباشرة.
/// </summary>
[ApiController]
[Route("api/presentations")]
public partial class PresentationsController : ControllerBase
{
    /// <summary>حد حجم الصفحة: 15 ميغابايت تكفي لعرض فيه صور مضمّنة (data URI).</summary>
    public const long MaxBytes = 15L * 1024 * 1024;
    private const string SandboxCsp = "sandbox allow-scripts allow-popups allow-forms allow-modals allow-downloads";

    private readonly PresentationStore _store;
    private readonly PresentationDataStore _data;
    private readonly PermissionsService _permissions;
    private readonly OrganizationStore _organizations;
    private readonly PresentationLiveDataService _live;
    private readonly PresentationAssistantService _assistant;
    private readonly DeckStore _decks;
    private readonly DeckBrandStore _brands;

    public PresentationsController(PresentationStore store, PresentationDataStore data, PermissionsService permissions, OrganizationStore organizations, PresentationLiveDataService live, PresentationAssistantService assistant, DeckStore decks, DeckBrandStore brands)
    {
        _decks = decks; _brands = brands;
        _store = store;
        _data = data;
        _permissions = permissions;
        _organizations = organizations;
        _live = live;
        _assistant = assistant;
    }

    private async Task<string?> OrgSlugAsync(string? organizationId, CancellationToken ct) =>
        organizationId is null ? null : (await _organizations.FindByIdAsync(organizationId, ct))?.Slug;

    private object Shape(Presentation p, AppUser user, string? orgSlug) => new
    {
        p.Id, p.Title, p.Slug, p.FileName, p.SizeBytes, p.CreatedByUserId, p.CreatedByName, p.CreatedAt, p.UpdatedAt, p.ExpiresAt, p.RevokedAt,
        p.ViewCount, p.IsActive, p.EditPolicy, p.SourceKind, p.LiveData, p.Assistant, p.AssistantPolicy, canManage = CanManage(user, p), url = p.PublicPath(orgSlug),
    };

    /// <summary>اسم الرابط النهائي: المُدخل أو المشتق من العنوان، مع 409 إن كان مستخدمًا داخل المنظمة (ومقترح بديل).</summary>
    private async Task<(string? Slug, IActionResult? Fail)> ResolveSlugAsync(string? organizationId, string? requested, string title, string? exceptId, CancellationToken ct)
    {
        var slug = PresentationSlug.Normalize(string.IsNullOrWhiteSpace(requested) ? title : requested);
        if (slug.Length < 2) slug = "presentation";
        if (!PresentationSlug.IsValid(slug))
            return (null, BadRequest(new { error = "اسم الرابط يجب أن يكون حروفًا أو أرقامًا أو شرطات فقط (2–80 حرفًا)." }));
        if (await _store.SlugTakenAsync(organizationId, slug, exceptId, ct))
        {
            var suggestion = slug; var n = 1;
            while (await _store.SlugTakenAsync(organizationId, suggestion, exceptId, ct)) suggestion = $"{slug}-{++n}";
            return (null, Conflict(new { error = $"اسم الرابط «{slug}» مستخدم في منظمتك — جرّب «{suggestion}».", suggestion }));
        }
        return (slug, null);
    }

    [HttpGet]
    public async Task<IActionResult> List(CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var list = await _store.ListAsync(user.OrganizationId, ct);
        var orgSlug = await OrgSlugAsync(user.OrganizationId, ct);
        return Ok(new { orgSlug, items = list.Select(p => Shape(p, user, orgSlug)) });
    }

    /// <summary>هل اسم الرابط متاح داخل منظمة المستخدم؟ (للتحقق الحي أثناء الكتابة) — يعيد الاسم بعد التطبيع.</summary>
    [HttpGet("slug-available")]
    public async Task<IActionResult> SlugAvailable([FromQuery] string? slug, [FromQuery] string? exceptId, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var normalized = PresentationSlug.Normalize(slug);
        if (!PresentationSlug.IsValid(normalized)) return Ok(new { slug = normalized, available = false, reason = "حروف وأرقام وشرطات فقط، من حرفين إلى 80." });
        var taken = await _store.SlugTakenAsync(user.OrganizationId, normalized, exceptId, ct);
        return Ok(new { slug = normalized, available = !taken, reason = taken ? "مستخدم في منظمتك." : null, orgSlug = await OrgSlugAsync(user.OrganizationId, ct) });
    }

    /// <summary>رفع عرض جديد: ملف .html/.htm واحد + عنوان + تاريخ انتهاء اختياري.</summary>
    [HttpPost]
    [RequestSizeLimit(MaxBytes + 1024 * 1024)]
    public async Task<IActionResult> Create([FromForm] IFormFile? file, [FromForm] string? title, [FromForm] string? slug, [FromForm] DateTime? expiresAt, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var (html, error) = await ReadHtmlAsync(file, ct);
        if (error is not null) return BadRequest(new { error });
        var finalTitle = string.IsNullOrWhiteSpace(title) ? Path.GetFileNameWithoutExtension(file!.FileName) : title.Trim();
        var (finalSlug, fail) = await ResolveSlugAsync(user.OrganizationId, slug, finalTitle, null, ct);
        if (fail is not null) return fail;
        var presentation = new Presentation
        {
            OrganizationId = user.OrganizationId, CreatedByUserId = user.Id, CreatedByName = user.DisplayName ?? user.Username,
            Title = finalTitle, Slug = finalSlug,
            FileName = Path.GetFileName(file!.FileName), Html = html!, SizeBytes = Encoding.UTF8.GetByteCount(html!),
            ExpiresAt = expiresAt?.ToUniversalTime(),
        };
        await _store.SaveAsync(presentation, ct);
        var orgSlug = await OrgSlugAsync(user.OrganizationId, ct);
        return Ok(new { presentation.Id, presentation.Title, presentation.Slug, orgSlug, url = presentation.PublicPath(orgSlug) });
    }

    public class SlugRequest { public string? Slug { get; set; } }

    /// <summary>إعادة تسمية اسم الرابط (الرابط القديم بالاسم يتوقف؛ الرابط بالمعرّف يبقى).</summary>
    [HttpPut("{id}/slug")]
    public async Task<IActionResult> SetSlug(string id, [FromBody] SlugRequest request, CancellationToken ct)
    {
        var (user, p, fail) = await ManagedAsync(id, ct);
        if (fail is not null) return fail;
        var (slug, slugFail) = await ResolveSlugAsync(p!.OrganizationId, request.Slug, p.Title, id, ct);
        if (slugFail is not null) return slugFail;
        await _store.SetSlugAsync(id, slug!, ct);
        var orgSlug = await OrgSlugAsync(user!.OrganizationId, ct);
        return Ok(new { id, slug, url = $"/p/{orgSlug}/{slug}" });
    }

    /// <summary>العرض بالاسم داخل المنظمة (`/p/{org}/{slug}`) — بلا تسجيل دخول.</summary>
    [HttpGet("by/{org}/{slug}/meta")]
    [AllowAnonymous]
    public async Task<IActionResult> MetaBySlug(string org, string slug, CancellationToken ct)
    {
        var p = await FindBySlugAsync(org, slug, ct);
        return p is null ? NotFound(new { error = "الرابط غير موجود أو تم حذفه." }) : await Meta(p.Id, ct);
    }

    [HttpGet("by/{org}/{slug}/content")]
    [AllowAnonymous]
    public async Task<IActionResult> ContentBySlug(string org, string slug, CancellationToken ct)
    {
        var p = await FindBySlugAsync(org, slug, ct);
        return p is null ? NotFound() : await Content(p.Id, ct);
    }

    /// <summary>
    /// تصدير PowerPoint من صفحة العرض المنشور (بلا دخول كالمحتوى): عرض من منشئ العروض → مواصفته المحفوظة بهويّة مشروعه؛
    /// صفحة حرة أو مرفوعة → استخراج حتمي بـ <see cref="DeckImporter"/> (عناوين، نقاط، جداول، صور مضمّنة) ثم الشرائح نفسها.
    /// </summary>
    [HttpGet("{id}/export/pptx")]
    [AllowAnonymous]
    public async Task<IActionResult> ExportPptx(string id, CancellationToken ct)
    {
        var p = await _store.GetAsync(id, ct);
        if (p is null || !p.IsActive) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        // شرائح أو مشاهد حركة: كل شريحة صورة بتصميمها الكامل (متصفح الخادم)؛ وإن تعذّر التصوير يبقى الاستخراج النصي أدناه.
        if (p.SourceKind != "deck" && await SlideImagesAsync(p, ct) is { } shots)
        {
            if (shots.Error is not null) return StatusCode(503, new { error = shots.Error });
            Response.Headers["Cache-Control"] = "no-store";
            return File(ChatToDashboard.Api.Export.SlideImageExport.BuildPptx(shots.Images!, p.Title), "application/vnd.openxmlformats-officedocument.presentationml.presentation", SafeFileName(p.Title) + ".pptx");
        }
        DeckSpec? spec = null; DeckBrand? brand = null;
        if (p.SourceKind == "deck" && !string.IsNullOrWhiteSpace(p.SourceId) && await _decks.GetByIdAsync(p.SourceId, ct) is { } deck)
        {
            try { spec = System.Text.Json.JsonSerializer.Deserialize<DeckSpec>(deck.SpecJson)?.Normalize(); } catch (System.Text.Json.JsonException) { }
            if (deck.EntityId is not null) brand = await _brands.GetAsync(deck.EntityId, ct);
        }
        if (spec is null)
        {
            var html = await _store.GetHtmlAsync(id, ct) ?? "";
            if (PresentationLiveDataService.IsLive(p) && await _live.GetAsync(p, force: false, ct) is { } live) html = PresentationLiveDataService.ApplyToHtml(html, p, live);
            var doc = DeckImporter.Extract("page.html", Encoding.UTF8.GetBytes(html));
            spec = DeckImporter.ToSpec(doc);
            if (string.IsNullOrWhiteSpace(spec.Title) || spec.Title == "عرض مستورد") spec.Title = p.Title;
        }
        var slides = DeckPptxBuilder.SlidesFromSpec(spec);
        if (slides.Count == 0) return BadRequest(new { error = "لا يوجد محتوى قابل للتصدير في هذه الصفحة." });
        var bytes = DeckPptxBuilder.Build(new DeckPptxRequest { Title = spec.Title, Slides = slides, Brand = brand });
        Response.Headers["Cache-Control"] = "no-store";
        return File(bytes, "application/vnd.openxmlformats-officedocument.presentationml.presentation", SafeFileName(p.Title) + ".pptx");
    }

    /// <summary>الصفحة المنشورة كما تُقدَّم (ببياناتها الحيّة) مصوَّرة شريحةً شريحة؛ null = ليست شرائح أو لا متصفح على الخادم.</summary>
    private async Task<(List<ChatToDashboard.Api.Rendering.RenderedImage>? Images, string? Error)?> SlideImagesAsync(Presentation p, CancellationToken ct)
    {
        var export = HttpContext.RequestServices.GetRequiredService<PresentationSlideExportService>();
        var html = await _store.GetHtmlAsync(p.Id, ct) ?? "";
        if (PresentationLiveDataService.IsLive(p) && await _live.GetAsync(p, force: false, ct) is { } live) html = PresentationLiveDataService.ApplyToHtml(html, p, live);
        try { return await export.SlidesAsync(p, html, ct) is { } r ? (r.Images, null) : null; }
        catch (ChatToDashboard.Api.Rendering.PageRenderException ex) { return (null, ex.Message); }
    }

    /// <summary>
    /// تصدير PDF: عرض شرائح/حركة → ملف PDF صفحة لكل شريحة بتصميمها؛ غيره (مستند، لوحة، عرض من منشئ العروض، أو خادم بلا متصفح)
    /// → الصفحة نفسها بنافذة الطباعة كما كان (<c>content?print=1</c>).
    /// </summary>
    [HttpGet("{id}/export/pdf")]
    [AllowAnonymous]
    public async Task<IActionResult> ExportPdf(string id, CancellationToken ct)
    {
        var p = await _store.GetAsync(id, ct);
        if (p is null || !p.IsActive) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        if (p.SourceKind != "deck" && await SlideImagesAsync(p, ct) is { } shots)
        {
            if (shots.Error is not null) return StatusCode(503, new { error = shots.Error });
            Response.Headers["Cache-Control"] = "no-store";
            return File(ChatToDashboard.Api.Export.SlideImageExport.BuildPdf(shots.Images!), "application/pdf", SafeFileName(p.Title) + ".pdf");
        }
        return Ok(new { print = true });
    }

    [HttpGet("by/{org}/{slug}/export/pdf")]
    [AllowAnonymous]
    public async Task<IActionResult> ExportPdfBySlug(string org, string slug, CancellationToken ct)
    {
        var p = await FindBySlugAsync(org, slug, ct);
        return p is null ? NotFound() : await ExportPdf(p.Id, ct);
    }

    [HttpGet("by/{org}/{slug}/export/pptx")]
    [AllowAnonymous]
    public async Task<IActionResult> ExportPptxBySlug(string org, string slug, CancellationToken ct)
    {
        var p = await FindBySlugAsync(org, slug, ct);
        return p is null ? NotFound() : await ExportPptx(p.Id, ct);
    }

    private static string SafeFileName(string title)
    {
        var cleaned = new string((title ?? "").Select(c => Path.GetInvalidFileNameChars().Contains(c) ? '-' : c).ToArray()).Trim();
        return cleaned.Length == 0 ? "presentation" : cleaned;
    }

    [HttpGet("by/{org}/{slug}/live-data")]
    [AllowAnonymous]
    public async Task<IActionResult> LiveDataBySlug(string org, string slug, CancellationToken ct)
    {
        var p = await FindBySlugAsync(org, slug, ct);
        return p is null ? NotFound() : await LiveData(p.Id, ct);
    }

    private async Task<Presentation?> FindBySlugAsync(string org, string slug, CancellationToken ct)
    {
        var organization = await _organizations.FindBySlugAsync(org, ct);
        return organization is null ? null : await _store.GetBySlugAsync(organization.Id, slug, ct);
    }

    /// <summary>استبدال المحتوى بنسخة أحدث على نفس الرابط (صاحبه أو المسؤول).</summary>
    [HttpPut("{id}/file")]
    [RequestSizeLimit(MaxBytes + 1024 * 1024)]
    public async Task<IActionResult> Replace(string id, [FromForm] IFormFile? file, [FromForm] string? title, CancellationToken ct)
    {
        var (user, p, fail) = await ManagedAsync(id, ct);
        if (fail is not null) return fail;
        var (html, error) = await ReadHtmlAsync(file, ct);
        if (error is not null) return BadRequest(new { error });
        await _store.ReplaceAsync(id, html!, Path.GetFileName(file!.FileName), string.IsNullOrWhiteSpace(title) ? null : title.Trim(), ct);
        _assistant.Invalidate(id);
        return NoContent();
    }

    public class ExpiryRequest { public DateTime? ExpiresAt { get; set; } }

    /// <summary>تمديد/تغيير الصلاحية أو إعادة تفعيل رابط مُلغى.</summary>
    [HttpPut("{id}/expiry")]
    public async Task<IActionResult> SetExpiry(string id, [FromBody] ExpiryRequest request, CancellationToken ct)
    {
        var (_, _, fail) = await ManagedAsync(id, ct);
        if (fail is not null) return fail;
        await _store.SetExpiryAsync(id, request.ExpiresAt?.ToUniversalTime(), ct);
        return NoContent();
    }

    [HttpPost("{id}/revoke")]
    public async Task<IActionResult> Revoke(string id, CancellationToken ct)
    {
        var (_, _, fail) = await ManagedAsync(id, ct);
        if (fail is not null) return fail;
        await _store.RevokeAsync(id, ct);
        return NoContent();
    }

    [HttpDelete("{id}")]
    public async Task<IActionResult> Delete(string id, CancellationToken ct)
    {
        var (_, _, fail) = await ManagedAsync(id, ct);
        if (fail is not null) return fail;
        await _store.DeleteAsync(id, ct);
        await _data.DeleteAllAsync(id, ct);
        return NoContent();
    }

    /// <summary>بيانات العرض لصفحة المشاهدة العامة (العنوان وصاحبه وحالته) — بلا تسجيل دخول.</summary>
    [HttpGet("{id}/meta")]
    [AllowAnonymous]
    public async Task<IActionResult> Meta(string id, CancellationToken ct)
    {
        var p = await _store.GetAsync(id, ct);
        if (p is null) return NotFound(new { error = "الرابط غير موجود أو تم حذفه." });
        if (!p.IsActive)
            return StatusCode(StatusCodes.Status410Gone, new
            {
                inactive = true,
                reason = p.RevokedAt is not null ? $"تم إلغاء هذا الرابط من قِبل {p.CreatedByName ?? "صاحب الرابط"}." : "انتهت صلاحية هذا الرابط.",
                creatorName = p.CreatedByName,
            });
        return Ok(new { p.Id, p.Title, p.CreatedByName, p.UpdatedAt });
    }

    /// <summary>محتوى الصفحة كما رُفع — يُحمَّل داخل iframe معزول في صفحة المشاهدة. يزيد عدّاد المشاهدات.</summary>
    [HttpGet("{id}/content")]
    [AllowAnonymous]
    public async Task<IActionResult> Content(string id, CancellationToken ct)
    {
        var p = await _store.GetAsync(id, ct);
        if (p is null || !p.IsActive) return NotFound();
        var html = await _store.GetHtmlAsync(id, ct) ?? "";
        // البيانات الحيّة: صفحة منشورة من داخل المنصة تُقدَّم بآخر نتائج استعلامات مصدرها لا بلقطة النشر.
        if (PresentationLiveDataService.IsLive(p) && await _live.GetAsync(p, force: false, ct) is { } live)
            html = PresentationLiveDataService.ApplyToHtml(html, p, live);
        await _store.IncrementViewCountAsync(id, ct);
        // ?print=1: تصدير PDF من صفحة العرض — الصفحة نفسها في تبويب جديد تفتح نافذة الطباعة عند التحميل (Save as PDF)؛
        // يبقى العزل كما هو (CSP sandbox مع allow-modals التي تسمح بـ print).
        // ?follow=1: العرض المباشر — عدّة صغيرة تعلن الشريحة الحالية لصفحة المشاهدة وتنفّذ الانتقال الذي يطلبه المقدّم.
        if (Request.Query["follow"] == "1")
            html = FreeformDataBlock.InsertBeforeBodyEnd(html, "<script id=\"jeem-present-kit\" src=\"/js/jeem-present.js\"></script>");
        if (Request.Query["print"] == "1")
            html = FreeformDataBlock.InsertBeforeBodyEnd(html, "<script id=\"jeem-print\">window.addEventListener('load',function(){setTimeout(function(){try{window.print()}catch(e){}},700)});</script>");
        Response.Headers["Content-Security-Policy"] = SandboxCsp;
        Response.Headers["X-Content-Type-Options"] = "nosniff";
        Response.Headers["Referrer-Policy"] = "no-referrer";
        Response.Headers["Cache-Control"] = "no-store";
        return Content(html, "text/html; charset=utf-8");
    }

    /// <summary>البيانات الحيّة للصفحة المفتوحة (تطلبها الصفحة دوريًا عبر الجسر <c>jeem.data</c>) — بلا تسجيل دخول كالمحتوى نفسه.
    /// <c>{live:false}</c> لعرض بلا مصدر حيّ؛ وإلا <c>{refreshedAt, queries, spec?, failed}</c> من الذاكرة المؤقتة (60 ثانية).</summary>
    [HttpGet("{id}/live-data")]
    [AllowAnonymous]
    public async Task<IActionResult> LiveData(string id, CancellationToken ct)
    {
        var p = await _store.GetAsync(id, ct);
        if (p is null || !p.IsActive) return NotFound();
        Response.Headers["Cache-Control"] = "no-store";
        if (!PresentationLiveDataService.IsLive(p)) return Ok(new { live = false });
        var live = await _live.GetAsync(p, force: false, ct);
        if (live is null) return Ok(new { live = false, error = "مصدر العرض لم يعد موجودًا." });
        var o = live.ToJson(); o["live"] = true;
        return Content(o.ToJsonString(), "application/json; charset=utf-8");
    }

    public class LiveDataRequest { public bool On { get; set; } }

    /// <summary>تشغيل/إيقاف البيانات الحيّة — صاحب العرض أو المسؤول. لا يعمل لعرض بلا مصدر داخل المنصة.</summary>
    [HttpPut("{id}/live-data")]
    public async Task<IActionResult> SetLiveData(string id, [FromBody] LiveDataRequest request, CancellationToken ct)
    {
        var (_, p, fail) = await ManagedAsync(id, ct);
        if (fail is not null) return fail;
        if (request.On && (p!.SourceKind is null || p.SourceId is null)) return BadRequest(new { error = "هذا العرض ملف مرفوع يدويًا بلا مصدر بيانات داخل المنصة، فلا بيانات حيّة له." });
        await _store.SetLiveDataAsync(id, request.On, ct);
        _live.Invalidate(id);
        _assistant.Invalidate(id);
        return Ok(new { liveData = request.On });
    }

    // ---------- مساعد «جيم» في صفحة العرض (انظر PresentationAssistantService) ----------

    public class AssistantSettingsRequest { public bool Enabled { get; set; } = true; public string? Policy { get; set; } }
    public class AssistantAskRequest { public string? Question { get; set; } public List<AssistantTurnRequest>? History { get; set; } }
    public class AssistantTurnRequest { public string? Role { get; set; } public string? Text { get; set; } }

    /// <summary>تشغيل/إيقاف المساعد وسياسة من يسأله (anyone/members) — صاحب العرض أو المسؤول.</summary>
    [HttpPut("{id}/assistant")]
    public async Task<IActionResult> SetAssistant(string id, [FromBody] AssistantSettingsRequest request, CancellationToken ct)
    {
        var (_, _, fail) = await ManagedAsync(id, ct);
        if (fail is not null) return fail;
        var policy = string.IsNullOrWhiteSpace(request.Policy) ? PresentationEditPolicy.Anyone : request.Policy.Trim();
        if (policy is not (PresentationEditPolicy.Anyone or PresentationEditPolicy.Members)) return BadRequest(new { error = "سياسة غير معروفة: anyone أو members." });
        await _store.SetAssistantAsync(id, request.Enabled, policy, ct);
        return Ok(new { assistant = request.Enabled, assistantPolicy = policy });
    }

    /// <summary>حالة المساعد لمن يفتح الرابط: مفعَّل؟ مسموح له؟ — بلا تسجيل دخول.</summary>
    [HttpGet("{id}/assistant")]
    [AllowAnonymous]
    public Task<IActionResult> AssistantInfo(string id, CancellationToken ct) => AssistantInfoCoreAsync(() => _store.GetAsync(id, ct), ct);

    [HttpGet("by/{org}/{slug}/assistant")]
    [AllowAnonymous]
    public Task<IActionResult> AssistantInfoBySlug(string org, string slug, CancellationToken ct) => AssistantInfoCoreAsync(() => FindBySlugAsync(org, slug, ct), ct);

    private async Task<IActionResult> AssistantInfoCoreAsync(Func<Task<Presentation?>> find, CancellationToken ct)
    {
        var p = await find();
        if (p is null || !p.IsActive) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        var allowed = PresentationAssistantService.CanAsk(user, p);
        Response.Headers["Cache-Control"] = "no-store";
        return Ok(new
        {
            name = PresentationAssistantService.Name, enabled = p.Assistant, allowed, signedIn = user is not null, policy = p.AssistantPolicy,
            reason = !p.Assistant ? "المساعد موقوف لهذا العرض." : allowed ? null : user is null ? "سجّل الدخول بحساب المنظمة لسؤال جيم عن هذا العرض." : "المساعد متاح لأعضاء منظمة صاحب العرض فقط.",
        });
    }

    /// <summary>سؤال المساعد عن محتوى العرض كله؛ المحادثة السابقة تُرسل من المتصفح ولا تُخزَّن. 429 عند تجاوز السقف.</summary>
    [HttpPost("{id}/assistant/ask")]
    [AllowAnonymous]
    public Task<IActionResult> AssistantAsk(string id, [FromBody] AssistantAskRequest request, CancellationToken ct) => AssistantAskCoreAsync(() => _store.GetAsync(id, ct), request, ct);

    [HttpPost("by/{org}/{slug}/assistant/ask")]
    [AllowAnonymous]
    public Task<IActionResult> AssistantAskBySlug(string org, string slug, [FromBody] AssistantAskRequest request, CancellationToken ct) => AssistantAskCoreAsync(() => FindBySlugAsync(org, slug, ct), request, ct);

    private async Task<IActionResult> AssistantAskCoreAsync(Func<Task<Presentation?>> find, AssistantAskRequest request, CancellationToken ct)
    {
        var p = await find();
        if (p is null || !p.IsActive) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (!p.Assistant) return StatusCode(403, new { error = "المساعد موقوف لهذا العرض." });
        if (!PresentationAssistantService.CanAsk(user, p))
            return StatusCode(user is null ? 401 : 403, new { error = user is null ? "سجّل الدخول بحساب المنظمة لسؤال جيم عن هذا العرض." : "المساعد متاح لأعضاء منظمة صاحب العرض فقط." });
        var question = (request.Question ?? "").Trim();
        if (question.Length == 0) return BadRequest(new { error = "اكتب سؤالًا." });
        if (question.Length > PresentationAssistantService.MaxQuestionChars) return BadRequest(new { error = $"السؤال أطول من الحد ({PresentationAssistantService.MaxQuestionChars} حرفًا)." });
        var viewerKey = user?.Id ?? HttpContext.Connection.RemoteIpAddress?.ToString() ?? "anon";
        if (!_assistant.TryConsume(p.Id, viewerKey)) return StatusCode(429, new { error = "أسئلة كثيرة في وقت قصير — انتظر قليلًا ثم أعد المحاولة." });
        var history = (request.History ?? new()).Where(h => !string.IsNullOrWhiteSpace(h.Text)).TakeLast(PresentationAssistantService.MaxHistoryTurns)
            .Select(h => new AssistantTurn(h.Role == "user" ? "user" : "assistant", h.Text!.Trim())).ToList();
        try
        {
            var reply = await _assistant.AskAsync(p, question, history, ct);
            return Ok(new { reply });
        }
        catch (InvalidOperationException ex) { return StatusCode(503, new { error = ex.Message }); }
        catch (Exception ex) when (ex is not OperationCanceledException)
        {
            return StatusCode(502, new { error = "تعذّر الحصول على رد من المساعد الآن — حاول مرة أخرى.", detail = ex.Message });
        }
    }

    // ---------- بيانات العرض (مخزن مفتاح ← JSON تقرأه/تكتبه الصفحة عبر jeem-page.js) ----------

    public class EditPolicyRequest { public string? Policy { get; set; } }
    public class DataWriteRequest { public System.Text.Json.JsonElement Value { get; set; } public long? Version { get; set; } }

    /// <summary>سياسة الكتابة في بيانات العرض (anyone/members/owner) — صاحب العرض أو المسؤول.</summary>
    [HttpPut("{id}/edit-policy")]
    public async Task<IActionResult> SetEditPolicy(string id, [FromBody] EditPolicyRequest request, CancellationToken ct)
    {
        var (_, _, fail) = await ManagedAsync(id, ct);
        if (fail is not null) return fail;
        if (!PresentationEditPolicy.IsValid(request.Policy)) return BadRequest(new { error = "سياسة غير معروفة: anyone أو members أو owner." });
        await _store.SetEditPolicyAsync(id, request.Policy!, ct);
        return NoContent();
    }

    /// <summary>ما يستطيعه من يفتح الرابط الآن: هل هو مسجَّل؟ هل يستطيع الكتابة بحسب سياسة العرض؟ — بلا تسجيل دخول.</summary>
    [HttpGet("{id}/access")]
    [AllowAnonymous]
    public Task<IActionResult> Access(string id, CancellationToken ct) => AccessCoreAsync(() => _store.GetAsync(id, ct), ct);

    [HttpGet("by/{org}/{slug}/access")]
    [AllowAnonymous]
    public Task<IActionResult> AccessBySlug(string org, string slug, CancellationToken ct) => AccessCoreAsync(() => FindBySlugAsync(org, slug, ct), ct);

    private async Task<IActionResult> AccessCoreAsync(Func<Task<Presentation?>> find, CancellationToken ct)
    {
        var p = await find();
        if (p is null || !p.IsActive) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        var canEdit = CanWriteData(user, p);
        // صفحة من «تصميم حر»: سياسة سجلات الإدخال (jeem.records) ومن يستطيع الإضافة الآن.
        object? records = null;
        if (await RecordsDesignAsync(p, ct) is { } d)
        {
            var v = await RecordsViewerAsync(user, d, ct);
            records = new { policy = FreeformRecordPolicy.Normalize(d.RecordsPolicy), canAdd = FreeformRecordAccess.CanAdd(v, d) is null, seesAll = FreeformRecordAccess.SeesAll(v, d) };
        }
        // العرض المباشر: هل يستطيع بدءه (صاحبه/المسؤول)، ورمز جلسته الجارية إن وُجدت (له وحده).
        var canPresent = CanPresent(user, p);
        return Ok(new { presentationId = p.Id, signedIn = user is not null, name = user?.DisplayName, canEdit, p.EditPolicy, records, canPresent, presentCode = canPresent ? Hub.ActiveFor(p.Id)?.Code : null });
    }

    [HttpGet("{id}/data")]
    [AllowAnonymous]
    public Task<IActionResult> DataList(string id, CancellationToken ct) => DataListCoreAsync(() => _store.GetAsync(id, ct), ct);

    [HttpGet("by/{org}/{slug}/data")]
    [AllowAnonymous]
    public Task<IActionResult> DataListBySlug(string org, string slug, CancellationToken ct) => DataListCoreAsync(() => FindBySlugAsync(org, slug, ct), ct);

    private async Task<IActionResult> DataListCoreAsync(Func<Task<Presentation?>> find, CancellationToken ct)
    {
        var p = await find();
        if (p is null || !p.IsActive) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        var keys = await _data.ListAsync(p.Id, ct);
        return Ok(new { keys = keys.Select(k => new { k.Key, k.Version, k.UpdatedAt, k.UpdatedBy, k.Bytes }) });
    }

    /// <summary>قراءة قيمة: عامة لأي من يفتح الرابط (كما الصفحة نفسها). مفتاح غير موجود → قيمة null وإصدار 0.</summary>
    [HttpGet("{id}/data/{key}")]
    [AllowAnonymous]
    public Task<IActionResult> DataGet(string id, string key, CancellationToken ct) => DataGetCoreAsync(() => _store.GetAsync(id, ct), key, ct);

    [HttpGet("by/{org}/{slug}/data/{key}")]
    [AllowAnonymous]
    public Task<IActionResult> DataGetBySlug(string org, string slug, string key, CancellationToken ct) => DataGetCoreAsync(() => FindBySlugAsync(org, slug, ct), key, ct);

    private async Task<IActionResult> DataGetCoreAsync(Func<Task<Presentation?>> find, string key, CancellationToken ct)
    {
        var p = await find();
        if (p is null || !p.IsActive) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        if (!PresentationDataStore.IsValidKey(key)) return BadRequest(new { error = "مفتاح غير صالح." });
        var entry = await _data.GetAsync(p.Id, key, ct);
        Response.Headers["Cache-Control"] = "no-store";
        if (entry is null) return Ok(new { key, value = (object?)null, version = 0L, updatedAt = (DateTime?)null, updatedBy = (string?)null });
        return Ok(new { key, value = System.Text.Json.JsonSerializer.Deserialize<System.Text.Json.JsonElement>(entry.Json), entry.Version, entry.UpdatedAt, entry.UpdatedBy });
    }

    /// <summary>كتابة قيمة بحسب سياسة العرض (anyone افتراضيًا)، مع إصدار متوقع اختياري (409 عند التعارض).</summary>
    [HttpPut("{id}/data/{key}")]
    [AllowAnonymous]
    public Task<IActionResult> DataSet(string id, string key, [FromBody] DataWriteRequest request, CancellationToken ct) =>
        DataSetCoreAsync(() => _store.GetAsync(id, ct), key, request, ct);

    [HttpPut("by/{org}/{slug}/data/{key}")]
    [AllowAnonymous]
    public Task<IActionResult> DataSetBySlug(string org, string slug, string key, [FromBody] DataWriteRequest request, CancellationToken ct) =>
        DataSetCoreAsync(() => FindBySlugAsync(org, slug, ct), key, request, ct);

    private async Task<IActionResult> DataSetCoreAsync(Func<Task<Presentation?>> find, string key, DataWriteRequest request, CancellationToken ct)
    {
        var p = await find();
        if (p is null || !p.IsActive) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        if (!PresentationDataStore.IsValidKey(key)) return BadRequest(new { error = "مفتاح غير صالح." });
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (!CanWriteData(user, p))
            return StatusCode(user is null ? 401 : 403, new { error = user is null ? "سجّل الدخول لتعديل بيانات هذا العرض." : "لا تملك صلاحية تعديل بيانات هذا العرض." });
        var json = request.Value.ValueKind == System.Text.Json.JsonValueKind.Undefined ? "null" : request.Value.GetRawText();
        if (Encoding.UTF8.GetByteCount(json) > PresentationDataStore.MaxJsonBytes)
            return BadRequest(new { error = $"حجم البيانات يتجاوز الحد ({PresentationDataStore.MaxJsonBytes / 1024} كيلوبايت)." });
        var (ok, version, error) = await _data.SetAsync(p.Id, key, json, request.Version, user?.DisplayName ?? user?.Username ?? "زائر", ct);
        if (!ok) return StatusCode(error!.StartsWith("تعارض") ? 409 : 400, new { error, version });
        return Ok(new { key, version, updatedAt = DateTime.UtcNow });
    }

    [HttpDelete("{id}/data/{key}")]
    public async Task<IActionResult> DataDelete(string id, string key, CancellationToken ct)
    {
        var (_, _, fail) = await ManagedAsync(id, ct);
        if (fail is not null) return fail;
        await _data.DeleteAsync(id, key, ct);
        return NoContent();
    }

    // ---------- سجلات الإدخال (jeem.records) في الرابط المنشور لصفحة من «تصميم حر» ----------
    // السجلات مخزَّنة بمعرّف التصميم لا العرض، فالمحرر والرابط يتشاركانها. السياسة من التصميم: members (افتراضيًا) أو public.

    private async Task<FreeformDesign?> RecordsDesignAsync(Presentation p, CancellationToken ct) =>
        p.SourceKind == PresentationLiveDataService.KindFreeform && !string.IsNullOrEmpty(p.SourceId)
            ? await HttpContext.RequestServices.GetRequiredService<FreeformStore>().GetByIdAsync(p.SourceId!, ct) : null;

    private async Task<FreeformRecordAccess.Viewer> RecordsViewerAsync(AppUser? user, FreeformDesign d, CancellationToken ct)
    {
        var anon = FreeformRecordAccess.NormalizeAnon(Request.Headers["X-Jeem-Anon"].ToString());
        if (user is null) return new FreeformRecordAccess.Viewer(null, null, anon, false, false);
        var sameOrg = string.Equals(user.OrganizationId, d.OrganizationId, StringComparison.Ordinal);
        var manager = sameOrg && (user.Id == d.CreatedByUserId || user.Role == UserRoles.Admin
            || await HttpContext.RequestServices.GetRequiredService<FreeformStore>().ShareRoleAsync(d.Id, user.Id, ct) == FreeformAccess.Edit);
        return new FreeformRecordAccess.Viewer(user.Id, user.OrganizationId, null, manager, false);
    }

    private async Task<IActionResult> RecordsCoreAsync(Func<Task<Presentation?>> find, Func<FreeformRecordsService, FreeformDesign, FreeformRecordAccess.Viewer, string?, Task<IActionResult>> run, CancellationToken ct)
    {
        var p = await find();
        if (p is null || !p.IsActive) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        var d = await RecordsDesignAsync(p, ct);
        if (d is null) return BadRequest(new { error = "سجلات الإدخال متاحة لصفحات «تصميم حر» المنشورة فقط.", code = "no_records" });
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        var v = await RecordsViewerAsync(user, d, ct);
        Response.Headers["Cache-Control"] = "no-store";
        return await run(HttpContext.RequestServices.GetRequiredService<FreeformRecordsService>(), d, v, user is null ? null : (string.IsNullOrWhiteSpace(user.DisplayName) ? user.Username : user.DisplayName));
    }

    [HttpGet("{id}/records/{collection}")]
    [AllowAnonymous]
    public Task<IActionResult> RecordList(string id, string collection, [FromQuery] int? limit, [FromQuery] string? order, [FromQuery] long? after, [FromQuery] bool mine, CancellationToken ct) =>
        RecordsCoreAsync(() => _store.GetAsync(id, ct), (s, d, v, _) => s.ListAsync(d, v, collection, limit, order, after, mine, ct), ct);

    [HttpGet("by/{org}/{slug}/records/{collection}")]
    [AllowAnonymous]
    public Task<IActionResult> RecordListBySlug(string org, string slug, string collection, [FromQuery] int? limit, [FromQuery] string? order, [FromQuery] long? after, [FromQuery] bool mine, CancellationToken ct) =>
        RecordsCoreAsync(() => FindBySlugAsync(org, slug, ct), (s, d, v, _) => s.ListAsync(d, v, collection, limit, order, after, mine, ct), ct);

    [HttpPost("{id}/records/{collection}")]
    [AllowAnonymous]
    public Task<IActionResult> RecordAdd(string id, string collection, [FromBody] Controllers.FreeformRecordWriteRequest request, CancellationToken ct) =>
        RecordsCoreAsync(() => _store.GetAsync(id, ct), (s, d, v, name) => s.AddAsync(d, v, collection, request.Data, name, HttpContext.Connection.RemoteIpAddress?.ToString(), ct), ct);

    [HttpPost("by/{org}/{slug}/records/{collection}")]
    [AllowAnonymous]
    public Task<IActionResult> RecordAddBySlug(string org, string slug, string collection, [FromBody] Controllers.FreeformRecordWriteRequest request, CancellationToken ct) =>
        RecordsCoreAsync(() => FindBySlugAsync(org, slug, ct), (s, d, v, name) => s.AddAsync(d, v, collection, request.Data, name, HttpContext.Connection.RemoteIpAddress?.ToString(), ct), ct);

    [HttpPut("{id}/records/{collection}/{rowId:long}")]
    [AllowAnonymous]
    public Task<IActionResult> RecordUpdate(string id, string collection, long rowId, [FromBody] Controllers.FreeformRecordWriteRequest request, CancellationToken ct) =>
        RecordsCoreAsync(() => _store.GetAsync(id, ct), (s, d, v, name) => s.UpdateAsync(d, v, collection, rowId, request.Data, request.Replace, name, ct), ct);

    [HttpPut("by/{org}/{slug}/records/{collection}/{rowId:long}")]
    [AllowAnonymous]
    public Task<IActionResult> RecordUpdateBySlug(string org, string slug, string collection, long rowId, [FromBody] Controllers.FreeformRecordWriteRequest request, CancellationToken ct) =>
        RecordsCoreAsync(() => FindBySlugAsync(org, slug, ct), (s, d, v, name) => s.UpdateAsync(d, v, collection, rowId, request.Data, request.Replace, name, ct), ct);

    [HttpDelete("{id}/records/{collection}/{rowId:long}")]
    [AllowAnonymous]
    public Task<IActionResult> RecordDelete(string id, string collection, long rowId, CancellationToken ct) =>
        RecordsCoreAsync(() => _store.GetAsync(id, ct), (s, d, v, _) => s.DeleteAsync(d, v, collection, rowId, ct), ct);

    [HttpDelete("by/{org}/{slug}/records/{collection}/{rowId:long}")]
    [AllowAnonymous]
    public Task<IActionResult> RecordDeleteBySlug(string org, string slug, string collection, long rowId, CancellationToken ct) =>
        RecordsCoreAsync(() => FindBySlugAsync(org, slug, ct), (s, d, v, _) => s.DeleteAsync(d, v, collection, rowId, ct), ct);

    // ---------- ملفات الصفحة (jeem.files) في الرابط المنشور: الصلاحيات نفسها لسجلات الإدخال ----------
    private const long FileRequestLimit = FreeformFileStore.MaxFileBytes + 1024 * 1024;
    private Task<IActionResult> FilesCoreAsync(Func<Task<Presentation?>> find, Func<FreeformFilesService, FreeformDesign, FreeformRecordAccess.Viewer, string?, Task<IActionResult>> run, CancellationToken ct) =>
        RecordsCoreAsync(find, (_, d, v, name) => run(HttpContext.RequestServices.GetRequiredService<FreeformFilesService>(), d, v, name), ct);

    [HttpGet("{id}/files/{collection}")]
    [AllowAnonymous]
    public Task<IActionResult> FileList(string id, string collection, [FromQuery] bool mine, CancellationToken ct) =>
        FilesCoreAsync(() => _store.GetAsync(id, ct), (s, d, v, _) => s.ListAsync(d, v, collection, mine, ct), ct);

    [HttpGet("by/{org}/{slug}/files/{collection}")]
    [AllowAnonymous]
    public Task<IActionResult> FileListBySlug(string org, string slug, string collection, [FromQuery] bool mine, CancellationToken ct) =>
        FilesCoreAsync(() => FindBySlugAsync(org, slug, ct), (s, d, v, _) => s.ListAsync(d, v, collection, mine, ct), ct);

    [HttpPost("{id}/files/{collection}")]
    [AllowAnonymous]
    [RequestSizeLimit(FileRequestLimit)]
    [RequestFormLimits(MultipartBodyLengthLimit = FileRequestLimit)]
    public Task<IActionResult> FileUpload(string id, string collection, IFormFile? file, [FromForm] string? fields, CancellationToken ct) =>
        FilesCoreAsync(() => _store.GetAsync(id, ct), (s, d, v, name) => s.UploadAsync(d, v, collection, file, fields, name, HttpContext.Connection.RemoteIpAddress?.ToString(), ct), ct);

    [HttpPost("by/{org}/{slug}/files/{collection}")]
    [AllowAnonymous]
    [RequestSizeLimit(FileRequestLimit)]
    [RequestFormLimits(MultipartBodyLengthLimit = FileRequestLimit)]
    public Task<IActionResult> FileUploadBySlug(string org, string slug, string collection, IFormFile? file, [FromForm] string? fields, CancellationToken ct) =>
        FilesCoreAsync(() => FindBySlugAsync(org, slug, ct), (s, d, v, name) => s.UploadAsync(d, v, collection, file, fields, name, HttpContext.Connection.RemoteIpAddress?.ToString(), ct), ct);

    [HttpGet("{id}/files/{collection}/{fileId:long}")]
    [AllowAnonymous]
    public Task<IActionResult> FileDownload(string id, string collection, long fileId, CancellationToken ct) =>
        FilesCoreAsync(() => _store.GetAsync(id, ct), (s, d, v, _) => s.DownloadAsync(d, v, collection, fileId, ct), ct);

    [HttpGet("by/{org}/{slug}/files/{collection}/{fileId:long}")]
    [AllowAnonymous]
    public Task<IActionResult> FileDownloadBySlug(string org, string slug, string collection, long fileId, CancellationToken ct) =>
        FilesCoreAsync(() => FindBySlugAsync(org, slug, ct), (s, d, v, _) => s.DownloadAsync(d, v, collection, fileId, ct), ct);

    [HttpDelete("{id}/files/{collection}/{fileId:long}")]
    [AllowAnonymous]
    public Task<IActionResult> FileDelete(string id, string collection, long fileId, CancellationToken ct) =>
        FilesCoreAsync(() => _store.GetAsync(id, ct), (s, d, v, _) => s.DeleteAsync(d, v, collection, fileId, ct), ct);

    [HttpDelete("by/{org}/{slug}/files/{collection}/{fileId:long}")]
    [AllowAnonymous]
    public Task<IActionResult> FileDeleteBySlug(string org, string slug, string collection, long fileId, CancellationToken ct) =>
        FilesCoreAsync(() => FindBySlugAsync(org, slug, ct), (s, d, v, _) => s.DeleteAsync(d, v, collection, fileId, ct), ct);

    /// <summary>سياسة الكتابة: anyone = أي من يفتح الرابط (حتى بلا دخول)؛ members = مسجَّل من نفس المنظمة؛ owner = صاحبه/المسؤول.</summary>
    internal static bool CanWriteData(AppUser? user, Presentation p) => p.EditPolicy switch
    {
        PresentationEditPolicy.Members => user is not null && string.Equals(user.OrganizationId, p.OrganizationId, StringComparison.Ordinal),
        PresentationEditPolicy.Owner => user is not null && string.Equals(user.OrganizationId, p.OrganizationId, StringComparison.Ordinal) && CanManage(user, p),
        _ => true,
    };

    private static bool CanManage(AppUser user, Presentation p) =>
        user.Role == UserRoles.Admin || string.Equals(p.CreatedByUserId, user.Id, StringComparison.Ordinal);

    private async Task<(AppUser? User, Presentation? Presentation, IActionResult? Fail)> ManagedAsync(string id, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return (null, null, Unauthorized());
        var p = await _store.GetAsync(id, ct);
        if (p is null || !string.Equals(p.OrganizationId, user.OrganizationId, StringComparison.Ordinal))
            return (user, null, NotFound(new { error = "العرض غير موجود." }));
        if (!CanManage(user, p)) return (user, p, StatusCode(403, new { error = "يمكن لصاحب العرض أو المسؤول فقط تعديله." }));
        return (user, p, null);
    }

    private static async Task<(string? Html, string? Error)> ReadHtmlAsync(IFormFile? file, CancellationToken ct)
    {
        if (file is null || file.Length == 0) return (null, "اختر ملف HTML أولًا.");
        var ext = Path.GetExtension(file.FileName).ToLowerInvariant();
        if (ext is not (".html" or ".htm")) return (null, "الملف يجب أن يكون صفحة HTML واحدة (.html).");
        if (file.Length > MaxBytes) return (null, $"حجم الملف يتجاوز الحد ({MaxBytes / 1024 / 1024} ميغابايت). ضمّن الصور بحجم أصغر أو اربطها من رابط خارجي.");
        using var reader = new StreamReader(file.OpenReadStream(), Encoding.UTF8, detectEncodingFromByteOrderMarks: true);
        var html = await reader.ReadToEndAsync(ct);
        if (string.IsNullOrWhiteSpace(html)) return (null, "الملف فارغ.");
        return (html, null);
    }
}
