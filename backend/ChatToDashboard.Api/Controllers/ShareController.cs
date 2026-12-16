using System.Security.Claims;
using System.Text.Json;
using ChatToDashboard.Api.History;
using ChatToDashboard.Api.Organizations;
using ChatToDashboard.Api.Presentations;
using ChatToDashboard.Api.Sources;
using ChatToDashboard.Api.Widgets;
using ChatToDashboard.Api.Share;
using ChatToDashboard.Api.Users;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

/// <summary>
/// Publishes a frozen snapshot of a dashboard — summary/widgets exactly as they were the
/// moment the link was created, never re-executed and never permission-checked again (Part
/// 3 of the design: independent of the Active-dashboard Owner/Editor/Viewer model in
/// HistoryController). "Who created it" is the signed-in account; GET-by-id is the one
/// deliberate exception to "everything requires login" — the whole point of a share link
/// is that the person opening it doesn't need an account.
/// </summary>
[ApiController]
[Route("api/share")]
public partial class ShareController : ControllerBase
{
    private readonly ShareStore _store;
    private readonly UserStore _users;
    private readonly HistoryStore _history;
    private readonly PresentationAssistantService _assistant;
    private readonly DashboardAccessService _access;
    private readonly WidgetQueryService _widgets;
    private readonly PermissionsService _permissions;
    private readonly OrganizationStore _organizations;

    public ShareController(ShareStore store, UserStore users, HistoryStore history, PresentationAssistantService assistant, DashboardAccessService access, WidgetQueryService widgets, PermissionsService permissions, OrganizationStore organizations)
    {
        _organizations = organizations;
        _store = store;
        _users = users;
        _history = history;
        _assistant = assistant;
        _access = access;
        _widgets = widgets;
        _permissions = permissions;
    }

    private string UserId => User.FindFirstValue(ClaimTypes.NameIdentifier)!;

    [HttpPost]
    public async Task<IActionResult> Create([FromBody] CreateShareRequest request, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(request.Question))
            return BadRequest(new { error = "question is required." });

        // A Draft has no Owner and is visible only to its creator — a share link off one
        // would be an orphaned, unmanageable copy of someone's private work-in-progress.
        // Only a dashboard that's been promoted to Active (see HistoryController.Activate)
        // may be shared.
        if (string.IsNullOrWhiteSpace(request.HistoryId))
            return BadRequest(new { error = "يجب تفعيل اللوحة أولاً قبل مشاركتها." });
        var dashboard = await _history.GetByIdAsync(request.HistoryId, ct);
        if (dashboard is null || !dashboard.IsActive)
            return BadRequest(new { error = "يجب تفعيل اللوحة أولاً قبل مشاركتها." });

        var orgId = User.FindFirstValue("OrganizationId");
        var orgSlug = await OrgSlugAsync(orgId, ct);
        // إعادة النشر: اللوحة نفسها لها رابط حيّ لصاحبها → تُحدَّث لقطته في مكانه ويبقى الرابط كما هو
        var existing = await _store.FindByHistoryAsync(UserId, request.HistoryId, ct);
        if (existing is not null && existing.IsLive && !string.IsNullOrWhiteSpace(existing.Slug))
        {
            await _store.UpdateSnapshotAsync(UserId, existing.Id, request.Question, request.Summary,
                request.Widgets.ValueKind == System.Text.Json.JsonValueKind.Undefined ? "[]" : request.Widgets.GetRawText(),
                request.Filters.ValueKind == System.Text.Json.JsonValueKind.Undefined ? "[]" : request.Filters.GetRawText(),
                request.ActiveFilters.ValueKind == System.Text.Json.JsonValueKind.Undefined ? "{}" : request.ActiveFilters.GetRawText(), ct);
            var refreshed = await _store.GetAsync(existing.Id, ct) ?? existing;
            return Ok(new { refreshed.Id, refreshed.Slug, refreshed.HistoryId, url = refreshed.PublicPath(orgSlug), updated = true });
        }
        string? slug = null;
        if (orgId is not null)
        {
            var requested = PresentationSlug.Normalize(string.IsNullOrWhiteSpace(request.Slug) ? request.Question : request.Slug);
            if (requested.Length < 2) requested = "dashboard";
            slug = requested;
            for (var n = 2; await _store.SlugTakenAsync(orgId, slug, null, ct); n++) slug = $"{requested}-{n}";
        }

        var entry = new SharedDashboard
        {
            Slug = slug, OrganizationId = orgId, HistoryId = request.HistoryId,
            CreatedByUserId = UserId,
            Question = request.Question,
            Summary = request.Summary,
            WidgetsJson = request.Widgets.ValueKind == System.Text.Json.JsonValueKind.Undefined
                ? "[]"
                : request.Widgets.GetRawText(),
            FiltersJson = request.Filters.ValueKind == System.Text.Json.JsonValueKind.Undefined
                ? "[]"
                : request.Filters.GetRawText(),
            ActiveFiltersJson = request.ActiveFilters.ValueKind == System.Text.Json.JsonValueKind.Undefined
                ? "{}"
                : request.ActiveFilters.GetRawText(),
            ExpiresAt = request.ExpiresAt,
        };

        var saved = await _store.SaveAsync(entry, ct);
        return Ok(new { saved.Id, saved.Slug, saved.HistoryId, url = saved.PublicPath(orgSlug), updated = false });
    }

    private async Task<string?> OrgSlugAsync(string? organizationId, CancellationToken ct) =>
        organizationId is null ? null : (await _organizations.FindByIdAsync(organizationId, ct))?.Slug;

    /// <summary>روابط لوحات المستخدم الحيّة بمعرّف اللوحة المحفوظة — لشارات «منشور» وزر الرابط في «لوحات المتابعة».</summary>
    [HttpGet("links")]
    public async Task<IActionResult> Links(CancellationToken ct)
    {
        var orgSlug = await OrgSlugAsync(User.FindFirstValue("OrganizationId"), ct);
        var list = await _store.ListAsync(UserId, ct);
        return Ok(list.Where(e => e.IsLive && !string.IsNullOrWhiteSpace(e.HistoryId)).GroupBy(e => e.HistoryId!).Select(g => g.First())
            .Select(e => new { e.Id, historyId = e.HistoryId, url = e.PublicPath(orgSlug) }));
    }

    /// <summary>الرابط المقروء العام /d/{org}/{slug} — يعيد ما يعيده GET بالمعرّف.</summary>
    [HttpGet("by/{org}/{slug}")]
    [AllowAnonymous]
    public async Task<IActionResult> GetBySlug(string org, string slug, CancellationToken ct)
    {
        var organization = await _organizations.FindBySlugAsync(org, ct);
        if (organization is null) return NotFound(new { error = "الرابط غير موجود أو تم حذفه." });
        var entry = await _store.GetBySlugAsync(organization.Id, slug, ct);
        if (entry is null) return NotFound(new { error = "الرابط غير موجود أو تم حذفه." });
        return await Get(entry.Id, ct);
    }

    /// <summary>
    /// Public: anyone with the id can view the shared dashboard — no login needed. Once
    /// expired or manually revoked, this stops serving the snapshot and instead returns a
    /// clear "no longer active" message naming the creator, rather than a generic 404 —
    /// the link itself still "exists", it's just inactive.
    /// </summary>
    [HttpGet("{id}")]
    [AllowAnonymous]
    public async Task<IActionResult> Get(string id, CancellationToken ct)
    {
        var entry = await _store.GetAsync(id, ct);
        if (entry is null) return NotFound(new { error = "الرابط غير موجود أو تم حذفه." });

        if (entry.RevokedAt is not null || (entry.ExpiresAt is not null && entry.ExpiresAt < DateTime.UtcNow))
        {
            var creator = await _users.FindByIdAsync(entry.CreatedByUserId, ct);
            var creatorName = creator?.DisplayName ?? creator?.Username ?? "صاحب الرابط";
            return StatusCode(StatusCodes.Status410Gone, new
            {
                inactive = true,
                reason = entry.RevokedAt is not null
                    ? $"تم إلغاء هذا الرابط من قِبل {creatorName}."
                    : "انتهت صلاحية هذا الرابط.",
                creatorName,
            });
        }

        await _store.IncrementViewCountAsync(id, ct);
        var by = await _users.FindByIdAsync(entry.CreatedByUserId, ct);
        // حيّة: الفلاتر والتحديث يعيدان تنفيذ الاستعلامات بصلاحية صاحب الرابط ما دام حسابه قائمًا وصلاحيته على البيانات صالحة
        var live = by is not null && await _access.CheckEligibilityAsync(by, entry.WidgetsJson, ct) is null
            && JsonHasQuery(entry.WidgetsJson);
        // «بيانات اللوحة»: إن عُدّلت بيانات اللوحة يدويًا يُعلَن ذلك للمشاهد (الأرقام قد تختلف عن المصدر).
        object? dataEdits = null;
        if (!string.IsNullOrWhiteSpace(entry.HistoryId))
        {
            try
            {
                var dataStore = HttpContext.RequestServices.GetRequiredService<DashboardData.DashboardDataStore>();
                dataEdits = await DashboardDataController.SummaryOfAsync(dataStore, entry.HistoryId!, ct, HttpContext.RequestServices.GetService<ChatToDashboard.Api.DashboardData.DashboardContractStore>());
            }
            catch (System.Data.Common.DbException) { }
        }
        return Ok(new
        {
            dataEdits,
            entry.Id, entry.Question, entry.Summary, WidgetsJson = Templates.ContractFormula.UpgradeSources(entry.WidgetsJson),
            entry.FiltersJson, entry.ActiveFiltersJson, entry.CreatedAt, entry.ExpiresAt,
            creatorName = by?.DisplayName ?? by?.Username, // لرأس صفحة المشاركة («من فلان») كصفحة العرض المنشور
            live, entry.Slug, url = entry.PublicPath(await OrgSlugAsync(entry.OrganizationId, ct)),
        });
    }

    /// <summary>The current user's own published links, for management — includes each
    /// one's expiry/revoked state and view count.</summary>
    [HttpGet]
    public async Task<IActionResult> List(CancellationToken ct)
    {
        var orgSlug = await OrgSlugAsync(User.FindFirstValue("OrganizationId"), ct);
        var list = await _store.ListAsync(UserId, ct);
        return Ok(list.Select(e => new { e.Id, e.CreatedByUserId, e.Question, e.Summary, e.CreatedAt, e.ExpiresAt, e.RevokedAt, e.ViewCount, e.Slug, e.HistoryId, url = e.PublicPath(orgSlug) }));
    }

    /// <summary>Manually disables a link before it expires — the creator only.</summary>
    [HttpPost("{id}/revoke")]
    public async Task<IActionResult> Revoke(string id, CancellationToken ct)
    {
        var revoked = await _store.RevokeAsync(UserId, id, ct);
        return revoked ? NoContent() : NotFound(new { error = "غير موجود" });
    }

    [HttpDelete("{id}")]
    public async Task<IActionResult> Delete(string id, CancellationToken ct)
    {
        var deleted = await _store.DeleteAsync(UserId, id, ct);
        return deleted ? NoContent() : NotFound(new { error = "غير موجود" });
    }

    private static bool IsLive(SharedDashboard e) => e.RevokedAt is null && (e.ExpiresAt is null || e.ExpiresAt >= DateTime.UtcNow);

    /// <summary>مساعد «جيم» على رابط لوحة متابعة مشارَكة — متاح لأي من يفتح الرابط (اللقطة عامة أصلًا)، بلا تسجيل دخول.</summary>
    [HttpGet("{id}/assistant")]
    [AllowAnonymous]
    public async Task<IActionResult> AssistantInfo(string id, CancellationToken ct)
    {
        var entry = await _store.GetAsync(id, ct);
        if (entry is null || !IsLive(entry)) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        Response.Headers["Cache-Control"] = "no-store";
        return Ok(new { name = PresentationAssistantService.Name, enabled = true, allowed = true, signedIn = User.Identity?.IsAuthenticated == true, policy = "anyone", reason = (string?)null });
    }

    /// <summary>سؤال المساعد عن محتوى اللوحة المشارَكة (الملخص والعناصر وبياناتها). 429 عند تجاوز السقف.</summary>
    [HttpPost("{id}/assistant/ask")]
    [AllowAnonymous]
    public async Task<IActionResult> AssistantAsk(string id, [FromBody] PresentationsController.AssistantAskRequest request, CancellationToken ct)
    {
        var entry = await _store.GetAsync(id, ct);
        if (entry is null || !IsLive(entry)) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        var question = (request.Question ?? "").Trim();
        if (question.Length == 0) return BadRequest(new { error = "اكتب سؤالًا." });
        if (question.Length > PresentationAssistantService.MaxQuestionChars) return BadRequest(new { error = $"السؤال أطول من الحد ({PresentationAssistantService.MaxQuestionChars} حرفًا)." });
        var viewerKey = User.FindFirstValue(ClaimTypes.NameIdentifier) ?? HttpContext.Connection.RemoteIpAddress?.ToString() ?? "anon";
        if (!_assistant.TryConsume("share:" + entry.Id, viewerKey)) return StatusCode(429, new { error = "أسئلة كثيرة في وقت قصير — انتظر قليلًا ثم أعد المحاولة." });
        var history = (request.History ?? new()).Where(h => !string.IsNullOrWhiteSpace(h.Text)).TakeLast(PresentationAssistantService.MaxHistoryTurns)
            .Select(h => new AssistantTurn(h.Role == "user" ? "user" : "assistant", h.Text!.Trim())).ToList();
        try
        {
            var context = PresentationAssistantService.DashboardContext(entry.Question, entry.Summary, entry.WidgetsJson);
            var reply = await _assistant.AskWithContextAsync(entry.Question, context, entry.CreatedByUserId, question, history, ct);
            return Ok(new { reply });
        }
        catch (InvalidOperationException ex) { return StatusCode(503, new { error = ex.Message }); }
        catch (Exception ex) when (ex is not OperationCanceledException)
        {
            return StatusCode(502, new { error = "تعذّر الحصول على رد من المساعد الآن — حاول مرة أخرى.", detail = ex.Message });
        }
    }

    private static bool JsonHasQuery(string widgetsJson)
    {
        try
        {
            using var doc = JsonDocument.Parse(widgetsJson ?? "[]");
            return doc.RootElement.ValueKind == JsonValueKind.Array
                && doc.RootElement.EnumerateArray().Any(w => w.TryGetProperty("query", out var q) && q.ValueKind == JsonValueKind.Object && q.TryGetProperty("table", out _));
        }
        catch (JsonException) { return false; }
    }

    /// <summary>
    /// رابط المشاركة حيّ (طلب المستخدم: الفلاتر والتحديث تعمل في الصفحة نفسها): إعادة تنفيذ عنصر واحد من لقطة الرابط
    /// بفهرسه فقط (لا جدول ولا SQL من العميل) مع الفلاتر المطلوبة، بصلاحية **صاحب الرابط** لا المشاهد المجهول —
    /// بالشكل نفسه الذي تعمل به HistoryController.RefreshWidget للوحة النشطة. 409 إن فقد صاحب الرابط صلاحيته.
    /// </summary>
    [HttpPost("{id}/widgets/{index:int}/refresh")]
    [AllowAnonymous]
    public async Task<IActionResult> RefreshWidget(string id, int index, [FromBody] RefreshDashboardWidgetRequest request, CancellationToken ct)
    {
        var entry = await _store.GetAsync(id, ct);
        if (entry is null || !IsLive(entry)) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        var owner = await _users.FindByIdAsync(entry.CreatedByUserId, ct);
        if (owner is null) return Conflict(new { disabled = true, reason = "تعذّر العثور على صاحب الرابط — الأرقام المعروضة لقطة وقت المشاركة." });
        var ineligible = await _access.CheckEligibilityAsync(owner, entry.WidgetsJson, ct);
        if (ineligible is not null) return Conflict(new { disabled = true, reason = "صاحب الرابط لم تعد له صلاحية وصول صالحة للبيانات — الأرقام المعروضة لقطة وقت المشاركة." });
        var selection = await _permissions.GetEffectiveSelectionAsync(owner, SourceSelection.AllEnabled(), ct);

        JsonElement widget;
        try
        {
            var widgets = JsonDocument.Parse(entry.WidgetsJson).RootElement;
            if (index < 0 || index >= widgets.GetArrayLength()) return BadRequest(new { error = "عنصر غير موجود." });
            widget = widgets[index];
        }
        catch (JsonException) { return BadRequest(new { error = "بيانات اللوحة تالفة." }); }
        if (!widget.TryGetProperty("query", out var query) || query.ValueKind != JsonValueKind.Object)
            return BadRequest(new { error = "هذا العنصر غير قابل بالتحديث." });
        try
        {
            if (query.TryGetProperty("sql", out var sqlProp) && sqlProp.ValueKind == JsonValueKind.String && !string.IsNullOrWhiteSpace(sqlProp.GetString()))
            {
                var table = query.TryGetProperty("table", out var t) ? t.GetString() ?? "" : "";
                var result = await _widgets.ExecuteSqlFilterAsync(table, sqlProp.GetString()!, request.Filters, selection, ct);
                return Ok(new { data = result.Data });
            }
            if (query.TryGetProperty("table", out var tableProp) && tableProp.ValueKind == JsonValueKind.String && !string.IsNullOrWhiteSpace(tableProp.GetString()))
            {
                var wizardRequest = query.Deserialize<WidgetQueryRequest>() ?? throw new WidgetQueryValidationException("تعذّرت قراءة استعلام هذا العنصر.");
                wizardRequest.Filters = request.Filters;
                return Ok(await _widgets.ExecuteAsync(wizardRequest, selection, ct));
            }
        }
        catch (WidgetQueryValidationException ex) { return BadRequest(new { error = ex.Message }); }
        return BadRequest(new { error = "هذا العنصر غير قابل بالتحديث." });
    }

    /// <summary>تحديث عدة عناصر في رابط حيّ بطلب واحد (بصلاحية صاحب الرابط، بالفهرس فقط). 409 إن فقد صلاحيته.</summary>
    [HttpPost("{id}/widgets/refresh-batch")]
    [AllowAnonymous]
    public async Task<IActionResult> RefreshWidgetsBatch(string id, [FromBody] IndexedRefreshBatchRequest request, CancellationToken ct)
    {
        if (request.Items.Count > IndexedWidgetRefresher.MaxItems)
            return BadRequest(new { error = $"أقصى عدد عناصر في الطلب {IndexedWidgetRefresher.MaxItems}." });
        var entry = await _store.GetAsync(id, ct);
        if (entry is null || !IsLive(entry)) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        var owner = await _users.FindByIdAsync(entry.CreatedByUserId, ct);
        if (owner is null) return Conflict(new { disabled = true, reason = "تعذّر العثور على صاحب الرابط — الأرقام المعروضة لقطة وقت المشاركة." });
        if (await _access.CheckEligibilityAsync(owner, entry.WidgetsJson, ct) is not null)
            return Conflict(new { disabled = true, reason = "صاحب الرابط لم تعد له صلاحية وصول صالحة للبيانات — الأرقام المعروضة لقطة وقت المشاركة." });
        var selection = await _permissions.GetEffectiveSelectionAsync(owner, SourceSelection.AllEnabled(), ct);
        return Ok(new { items = await IndexedWidgetRefresher.RefreshAsync(_widgets, entry.WidgetsJson, request.Items, selection, ct) });
    }

    /// <summary>التغيّر عن الفترة السابقة لعدة مؤشرات في رابط حيّ بطلب واحد؛ أي تعذّر = delta null.</summary>
    [HttpPost("{id}/widgets/kpi-delta-batch")]
    [AllowAnonymous]
    public async Task<IActionResult> KpiDeltaBatch(string id, [FromBody] IndexedRefreshBatchRequest request, CancellationToken ct)
    {
        if (request.Items.Count > IndexedWidgetRefresher.MaxItems)
            return BadRequest(new { error = $"أقصى عدد عناصر في الطلب {IndexedWidgetRefresher.MaxItems}." });
        var entry = await _store.GetAsync(id, ct);
        if (entry is null || !IsLive(entry)) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        var none = request.Items.Select(_ => new { delta = (KpiDeltaResult?)null }).ToList();
        var owner = await _users.FindByIdAsync(entry.CreatedByUserId, ct);
        if (owner is null || await _access.CheckEligibilityAsync(owner, entry.WidgetsJson, ct) is not null)
            return Ok(new { items = none });
        var selection = await _permissions.GetEffectiveSelectionAsync(owner, SourceSelection.AllEnabled(), ct);
        var deltas = await IndexedWidgetRefresher.KpiDeltasAsync(_widgets, entry.WidgetsJson, request.Items, selection, ct);
        return Ok(new { items = deltas.Select(d => new { delta = d }) });
    }

    /// <summary>
    /// «التغيّر عن الفترة السابقة» والخط المصغّر لمؤشر في رابط مشاركة حيّ (طلب المستخدم: تظهر في صفحة النشر كما في
    /// التصميم). بالفهرس فقط مثل RefreshWidget، وبصلاحية صاحب الرابط؛ أي تعذّر يعيد delta = null (يُخفى الحامل).
    /// </summary>
    [HttpPost("{id}/widgets/{index:int}/kpi-delta")]
    [AllowAnonymous]
    public async Task<IActionResult> KpiDelta(string id, int index, [FromBody] RefreshDashboardWidgetRequest request, CancellationToken ct)
    {
        var entry = await _store.GetAsync(id, ct);
        if (entry is null || !IsLive(entry)) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        var owner = await _users.FindByIdAsync(entry.CreatedByUserId, ct);
        if (owner is null) return Ok(new { delta = (KpiDeltaResult?)null });
        if (await _access.CheckEligibilityAsync(owner, entry.WidgetsJson, ct) is not null) return Ok(new { delta = (KpiDeltaResult?)null });
        string table, sql;
        try
        {
            var widgets = JsonDocument.Parse(entry.WidgetsJson).RootElement;
            if (index < 0 || index >= widgets.GetArrayLength()) return BadRequest(new { error = "عنصر غير موجود." });
            var w = widgets[index];
            if (!w.TryGetProperty("query", out var q) || q.ValueKind != JsonValueKind.Object
                || !q.TryGetProperty("sql", out var s) || s.ValueKind != JsonValueKind.String
                || !q.TryGetProperty("table", out var t) || t.ValueKind != JsonValueKind.String)
                return Ok(new { delta = (KpiDeltaResult?)null });
            table = t.GetString() ?? ""; sql = s.GetString() ?? "";
            if (table.Length == 0 || sql.Trim().Length == 0) return Ok(new { delta = (KpiDeltaResult?)null });
        }
        catch (JsonException) { return BadRequest(new { error = "بيانات اللوحة تالفة." }); }
        try
        {
            var selection = await _permissions.GetEffectiveSelectionAsync(owner, SourceSelection.AllEnabled(), ct);
            return Ok(new { delta = await _widgets.ComputeKpiDeltaAsync(table, sql, request.Filters, selection, ct) });
        }
        catch (OperationCanceledException) { throw; }
        catch (Exception) { return Ok(new { delta = (KpiDeltaResult?)null }); }
    }
}
