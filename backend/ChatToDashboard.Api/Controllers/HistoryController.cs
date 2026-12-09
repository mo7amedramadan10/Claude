using System.Security.Claims;
using System.Text.Json;
using ChatToDashboard.Api.History;
using ChatToDashboard.Api.Entities;
using ChatToDashboard.Api.Sources;
using ChatToDashboard.Api.Users;
using ChatToDashboard.Api.Widgets;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

/// <summary>
/// Saved dashboards ("السجل") — Drafts stay private per account (unchanged); an Active
/// dashboard is additionally visible to its Owner and any named Editor/Viewer (Part 2).
/// </summary>
[ApiController]
[Route("api/history")]
public class HistoryController : ControllerBase
{
    private readonly HistoryStore _store;
    private readonly DashboardAccessService _access;
    private readonly UserStore _users;
    private readonly WidgetQueryService _widgets;
    private readonly EntityStore _entities;
    private readonly PermissionsService _permissions;
    private readonly PublishedDashboardStore _published;
    private readonly DashboardData.DashboardDataService _dashboardData;
    private readonly DashboardData.DashboardDataStore _dashboardDataStore;
    private readonly DashboardData.DashboardContractStore _contractStore;
    private readonly Templates.TemplateDataContracts _contracts;
    private readonly DashboardData.DashboardContractService _contractService;
    private readonly Repository.RepositoryStore _repository;

    public HistoryController(
        HistoryStore store, DashboardAccessService access, UserStore users, WidgetQueryService widgets,
        EntityStore projects, PermissionsService permissions, PublishedDashboardStore published,
        DashboardData.DashboardDataService dashboardData, DashboardData.DashboardDataStore dashboardDataStore,
        DashboardData.DashboardContractStore contractStore, Templates.TemplateDataContracts contracts,
        DashboardData.DashboardContractService contractService, Repository.RepositoryStore repository)
    {
        _contractService = contractService;
        _repository = repository;
        _contracts = contracts;
        _contractStore = contractStore;
        _dashboardData = dashboardData;
        _dashboardDataStore = dashboardDataStore;
        _published = published;
        _store = store;
        _access = access;
        _users = users;
        _widgets = widgets;
        _entities = projects;
        _permissions = permissions;
    }

    private string UserId => User.FindFirstValue(ClaimTypes.NameIdentifier)!;
    private bool IsAdmin => User.IsInRole(Users.UserRoles.Admin);

    /// <summary>The caller's currently selected project. An Admin always gets the
    /// organization's first (default) project — still the only one actually wired into a
    /// multi-project org's live workspace (see EntityStore.FirstForOrganizationAsync's own
    /// remarks). A plain "User" account instead gets the first project EntityRoles actually
    /// names them on, if any — so a user scoped to one project genuinely only ever sees that
    /// project's history, even in an org that holds several. Falls back to the same
    /// first-for-org default when they hold no project role at all (the common case before
    /// that table existed), so no pre-existing account's behavior changes. Null only for an
    /// account with no organization at all, which disables project filtering rather than
    /// hiding everything.</summary>
    private Task<string?> CurrentEntityIdAsync(CancellationToken ct) =>
        _entities.ResolveCurrentEntityIdAsync(User.FindFirstValue("OrganizationId"), UserId, IsAdmin, ct);

    /// <summary>Saves a generated dashboard. Called right after the chat flow renders one.
    /// Always creates a Draft — promoting to Active is a separate, explicit step.</summary>
    [HttpPost]
    public async Task<IActionResult> Save([FromBody] SaveHistoryRequest request, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(request.Question))
            return BadRequest(new { error = "question is required." });

        var entry = new DashboardHistoryEntry
        {
            UserId = UserId,
            Question = request.Question,
            // No separate field exists on the model's response for this — see HistoryModels.cs.
            QueryDescription = string.IsNullOrWhiteSpace(request.QueryDescription)
                ? request.Summary
                : request.QueryDescription,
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
            EntityId = await CurrentEntityIdAsync(ct),
            TemplateId = string.IsNullOrWhiteSpace(request.TemplateId) ? null : request.TemplateId.Trim(),
        };

        var saved = await _store.SaveAsync(entry, ct);
        return Ok(await EnrichAsync(saved, ct));
    }

    /// <summary>The current user's Drafts plus every Active dashboard they own or hold a
    /// role on, newest first — each annotated with the caller's role and live disabled
    /// state (see <see cref="EnrichAsync"/>).</summary>
    [HttpGet]
    public async Task<IActionResult> List(CancellationToken ct)
    {
        var entityId = await CurrentEntityIdAsync(ct);
        var entries = await _store.ListAsync(UserId, entityId: entityId, ct: ct);
        var roles = await _store.GetMyRolesAsync(UserId, entries.Select(e => e.Id).ToList(), ct);
        var memo = new Dictionary<string, (Llm.AnalyticsTools.SourceContext, IReadOnlyList<Data.TableSchema>)>(StringComparer.OrdinalIgnoreCase);
        var owners = new Dictionary<string, AppUser?>(StringComparer.OrdinalIgnoreCase);
        var results = new List<object>();
        foreach (var entry in entries)
        {
            // Ownership always wins over a (possibly stale, e.g. left over from before an
            // ownership transfer) Editor/Viewer row for the same user.
            var myRole = entry.IsActive && entry.OwnerId == UserId ? "owner" : roles.GetValueOrDefault(entry.Id);
            results.Add(await EnrichAsync(entry, ct, myRole, memo, owners));
        }
        return Ok(results);
    }

    /// <summary>
    /// Dashboard-editor autosave: overwrites an existing entry's widgets/summary in place
    /// instead of creating a new history row for every edit. A Draft is still creator-only;
    /// an Active dashboard also accepts its Owner or an Editor (their own data permission,
    /// not any standing grant, is what actually gates the query they can build — see
    /// DashboardAccessService).
    /// </summary>
    [HttpPut("{id}")]
    public async Task<IActionResult> Update(string id, [FromBody] UpdateHistoryRequest request, CancellationToken ct)
    {
        var entry = await _store.GetByIdAsync(id, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });

        var role = await ResolveRoleAsync(entry, ct);
        var canEdit = entry.IsActive
            ? role is "owner" or DashboardRoles.Editor || IsAdmin
            : entry.UserId == UserId;
        if (!canEdit) return NotFound(new { error = "غير موجود" });

        var widgetsJson = request.Widgets.ValueKind == JsonValueKind.Undefined ? "[]" : request.Widgets.GetRawText();

        var filtersJson = request.Filters.ValueKind == JsonValueKind.Undefined ? "[]" : request.Filters.GetRawText();
        var activeFiltersJson = request.ActiveFilters.ValueKind == JsonValueKind.Undefined ? "{}" : request.ActiveFilters.GetRawText();
        // «بيانات اللوحة»: لوحة لها نسخة بياناتها — أي عنصر جديد يقرأ من جدول مصدر يُوجَّه إلى نسخة اللوحة قبل الحفظ،
        // ويُعاد للواجهة ما تغيّر لتحدّث استعلاماتها (فلا تعيد إرسال استعلام المصدر في الحفظ التالي).
        var (retWidgets, retFilters, retargeted) = await _dashboardData.RetargetOnSaveAsync(entry, widgetsJson, filtersJson, UserId,
            copyNew: !(entry.IsActive && role == DashboardRoles.Editor && !IsAdmin), ct);
        // Only the Owner (or an Admin standing in for them) may change which data sources
        // an Active dashboard depends on — its live query always executes under the
        // Owner's own permission, so an Editor introducing a table the Owner can't access
        // would break the dashboard for everyone the moment it re-runs. Editors stay free
        // to add/remove/rework widgets built on tables the dashboard already uses.
        if (entry.IsActive && role == DashboardRoles.Editor && !IsAdmin)
        {
            var introduced = WidgetTableExtractor.ExtractTables(retWidgets)
                .Except(WidgetTableExtractor.ExtractTables(entry.WidgetsJson), StringComparer.OrdinalIgnoreCase).ToList();
            if (introduced.Count > 0)
                return BadRequest(new
                {
                    error = $"تغيير مصادر البيانات صلاحية تخص مالك اللوحة فقط — لا يمكنك كمحرِّر إضافة عنصر يعتمد على مصدر بيانات جديد ({string.Join("، ", introduced)}).",
                });
        }

        await _store.UpdateContentAsync(id, request.Summary, retWidgets, retFilters, activeFiltersJson, ct);
        if (retargeted.Count == 0 && retFilters == filtersJson) return NoContent();
        using var wdoc = JsonDocument.Parse(retWidgets);
        using var fdoc = JsonDocument.Parse(string.IsNullOrWhiteSpace(retFilters) ? "[]" : retFilters);
        return Ok(new
        {
            retargeted = retargeted.Select(i => new { index = i, query = wdoc.RootElement[i].GetProperty("query").Clone() }).ToList(),
            filters = fdoc.RootElement.Clone(),
        });
    }

    /// <summary>Renames a dashboard's title/description only — same permission as
    /// <see cref="Update"/> (a Draft's creator; an Active dashboard's Owner/Editor/Admin) but
    /// never touches widgets/filters, so it's safe to call from a plain rename UI without
    /// re-sending the whole dashboard content.</summary>
    [HttpPut("{id}/rename")]
    public async Task<IActionResult> Rename(string id, [FromBody] RenameHistoryRequest request, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(request.Question))
            return BadRequest(new { error = "الاسم مطلوب." });

        var entry = await _store.GetByIdAsync(id, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });

        var role = await ResolveRoleAsync(entry, ct);
        var canEdit = entry.IsActive
            ? role is "owner" or DashboardRoles.Editor || IsAdmin
            : entry.UserId == UserId;
        if (!canEdit) return NotFound(new { error = "غير موجود" });

        await _store.RenameAsync(id, request.Question, request.Summary, ct);
        var updated = await _store.GetByIdAsync(id, ct);
        return Ok(await EnrichAsync(updated!, ct, role));
    }

    [HttpDelete("{id}")]
    public async Task<IActionResult> Delete(string id, CancellationToken ct)
    {
        var entry = await _store.GetByIdAsync(id, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });

        if (!entry.IsActive)
        {
            var deleted = await _store.DeleteAsync(UserId, id, ct);
            if (deleted) { await _dashboardDataStore.DeleteForHistoryAsync(id, ct); await _contractStore.DeleteForHistoryAsync(id, ct); }
            return deleted ? NoContent() : NotFound(new { error = "غير موجود" });
        }

        // Deleting an Active dashboard is Owner/Admin-only — Editors may change its content
        // but not remove it out from under everyone with a role on it.
        if (entry.OwnerId != UserId && !IsAdmin) return NotFound(new { error = "غير موجود" });
        await _store.DeleteUnfilteredAsync(id, ct);
        await _dashboardDataStore.DeleteForHistoryAsync(id, ct);
        await _contractStore.DeleteForHistoryAsync(id, ct);
        return NoContent();
    }

    [HttpDelete]
    public async Task<IActionResult> Clear(CancellationToken ct)
    {
        await _store.ClearAsync(UserId, ct);
        await _dashboardData.CleanupOrphansAsync(ct);
        await _contractStore.CleanupOrphansAsync(ct);
        return NoContent();
    }

    /// <summary>
    /// Creates an Active dashboard directly from an "interactive" (RenderKind) template —
    /// INTERACTIVE-HANDOFF.md §1's "Use in project" action, kept entirely separate from the
    /// normal chat/AI build pipeline since there are no ordinary widgets to generate: the
    /// frontend instead mounts the template's own engine (network/workflow/marketplace, or
    /// a §4.16+ one) against GET /api/projects/{entityId}/interactive/{templateId}/data.
    /// Created Active immediately (never a Draft first) since an interactive dashboard's
    /// whole point is being a live, shared, source-linked view from the start.
    /// </summary>
    [HttpPost("from-template")]
    public async Task<IActionResult> CreateFromTemplate([FromBody] CreateFromTemplateRequest request, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(request.TemplateId)) return BadRequest(new { error = "templateId مطلوب." });
        var template = ChatToDashboard.Api.Templates.BuiltinTemplates.Dashboards
            .FirstOrDefault(d => d.Id == request.TemplateId);
        if (template is null || string.IsNullOrWhiteSpace(template.RenderKind))
            return BadRequest(new { error = "هذا النموذج ليس نموذجًا تفاعليًا." });

        var entry = new DashboardHistoryEntry
        {
            UserId = UserId,
            Question = $"📊 {template.Name}",
            QueryDescription = template.Name,
            Summary = template.Description,
            WidgetsJson = "[]",
            FiltersJson = "[]",
            ActiveFiltersJson = "{}",
            EntityId = await CurrentEntityIdAsync(ct),
            RenderKind = template.RenderKind,
            TemplateId = template.Id,
        };
        var saved = await _store.SaveAsync(entry, ct);

        var reason = await _access.CheckEligibilityAsync(UserId, saved.WidgetsJson, ct);
        if (reason is not null) return BadRequest(new { error = reason });
        await _store.ActivateAsync(saved.Id, UserId, ct);

        var activated = await _store.GetByIdAsync(saved.Id, ct);
        return Ok(await EnrichAsync(activated!, ct, "owner"));
    }

    /// <summary>
    /// «ابدأ بلا بيانات»: لوحة جديدة من نموذج له صفحة بيانات، بلا مصدر ولا موديل — عناصر النموذج بعناوينه وصفحاته تنتظر
    /// البيانات، وكل جداول صفحة البيانات «مكتوبة يدويًا» فارغة. يكتب المستخدم الصفوف أو يرفعها من Excel ثم تُحسب العناصر منها
    /// بجمل النموذج نفسها. تُحفظ مسودة كأي لوحة محادثة جديدة.
    /// </summary>
    [HttpPost("blank-from-template")]
    public async Task<IActionResult> CreateBlankFromTemplate([FromBody] CreateFromTemplateRequest request, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(request.TemplateId)) return BadRequest(new { error = "templateId مطلوب." });
        var template = Templates.BuiltinTemplates.Dashboards.FirstOrDefault(d => d.Id == request.TemplateId);
        var contract = _contracts.Find(request.TemplateId);
        if (template is null || contract is null || !string.IsNullOrWhiteSpace(template.RenderKind))
            return BadRequest(new { error = "هذا النموذج ليس له صفحة بيانات تُكتب يدويًا." });

        var widgets = TemplateWidgets(template, contract);
        var entityId = await CurrentEntityIdAsync(ct);
        var entry = new DashboardHistoryEntry
        {
            UserId = UserId,
            Question = template.Name,
            QueryDescription = template.Name,
            Summary = template.Description,
            WidgetsJson = widgets.ToJsonString(),
            FiltersJson = "[]",
            ActiveFiltersJson = "{}",
            EntityId = entityId,
            TemplateId = template.Id,
        };
        var saved = await _store.SaveAsync(entry, ct);
        var org = string.IsNullOrWhiteSpace(entityId) ? null : (await _entities.FindByIdAsync(entityId!, ct))?.OrganizationId;
        var me = await _users.FindByIdAsync(UserId, ct);
        var name = string.IsNullOrWhiteSpace(me?.DisplayName) ? me?.Username : me!.DisplayName;
        foreach (var t in contract.Tables)
            await _contractStore.SetManualAsync(null, saved.Id, entityId, org, contract.Id, t, name, ct);
        return Ok(await EnrichAsync(saved, ct));
    }

    /// <summary>عناصر النموذج بعناوينها وأنواعها وصفحاتها، كلها «تنتظر بيانات» حتى تُحسب من صفحة البيانات.</summary>
    private static System.Text.Json.Nodes.JsonArray TemplateWidgets(Templates.BuiltinDashboardTemplate template, Templates.TemplateDataContract contract)
    {
        var widgets = new System.Text.Json.Nodes.JsonArray();
        for (var i = 0; i < contract.Widgets.Count; i++)
        {
            var cw = contract.Widgets[i];
            var tables = Templates.TemplateDataContracts.TablesOf(cw.Sql)
                .Select(k => contract.Tables.FirstOrDefault(t => t.Key == k)?.Name ?? k).Distinct().ToList();
            // عناصر العقد بترتيب عناصر النموذج نفسه، فالصفحة بالموضع لا بالعنوان (العنوان قد يتكرر بين الصفحات).
            var page = i < template.Widgets.Length && template.Widgets[i].Title == cw.Title
                ? template.Widgets[i].Page
                : template.Widgets.FirstOrDefault(x => x.Title == cw.Title)?.Page;
            var w = new System.Text.Json.Nodes.JsonObject
            {
                ["id"] = "w" + Guid.NewGuid().ToString("N")[..8],
                ["type"] = cw.Type, ["title"] = cw.Title, ["templateTitle"] = cw.Title,
                ["data"] = new System.Text.Json.Nodes.JsonArray(), ["noData"] = true,
                ["missingReason"] = $"اكتب بيانات {string.Join(" و", tables.Select(n => $"«{n}»"))} في صفحة البيانات «🗄️ البيانات» ليُحسب هذا العنصر.",
            };
            if (!string.IsNullOrWhiteSpace(page)) w["page"] = page;
            widgets.Add(w);
        }
        return widgets;
    }

    /// <summary>
    /// «استخدم هذا النموذج» لنموذج له صفحة بيانات: لوحة بعناصر النموذج، تُربط كل جداول صفحة البيانات بأنسب ملف (من الملفات
    /// المختارة إن حُدّدت) وتُملأ منه وتُقابَل قيمه، ثم تُحسب كل العناصر بجمل النموذج على الصفحة وحدها — بلا موديل يكتب جملًا.
    /// ما لا يوجد في المصادر يبقى «بلا بيانات» بسببه، وجدوله فارغ للكتابة اليدوية. نموذج بلا صفحة بيانات → 400 <c>no_contract</c>.
    /// </summary>
    [HttpPost("build-from-template")]
    public async Task<IActionResult> BuildFromTemplate([FromBody] CreateFromTemplateRequest request, CancellationToken ct)
    {
        var template = Templates.BuiltinTemplates.Dashboards.FirstOrDefault(d => d.Id == request.TemplateId);
        var contract = string.IsNullOrWhiteSpace(request.TemplateId) ? null : _contracts.Find(request.TemplateId);
        if (template is null || contract is null || !string.IsNullOrWhiteSpace(template.RenderKind))
            return BadRequest(new { error = "هذا النموذج ليس له صفحة بيانات.", code = "no_contract" });

        var entityId = await CurrentEntityIdAsync(ct);
        var entry = await _store.SaveAsync(new DashboardHistoryEntry
        {
            UserId = UserId, Question = template.Name, QueryDescription = template.Name, Summary = template.Description,
            WidgetsJson = TemplateWidgets(template, contract).ToJsonString(), FiltersJson = "[]", ActiveFiltersJson = "{}",
            EntityId = entityId, TemplateId = template.Id,
        }, ct);
        var org = string.IsNullOrWhiteSpace(entityId) ? null : (await _entities.FindByIdAsync(entityId!, ct))?.OrganizationId;
        var me = await _users.FindByIdAsync(UserId, ct);
        var name = string.IsNullOrWhiteSpace(me?.DisplayName) ? me?.Username : me!.DisplayName;

        // الملفات المختارة في المحادثة تقصر البحث على جداولها.
        HashSet<string>? only = null;
        if (request.Files is not null)
        {
            only = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
            foreach (var id in request.Files.Take(500))
                if (await _repository.FindAsync(id, ct) is { TableName: { Length: > 0 } tn } f && f.EntityId == entityId)
                    only.Add(tn);
        }
        var (reports, warnings) = await _contractService.AutoLinkAsync(entry, contract, only, org, name, ct);
        var applied = await _contractService.ApplyAsync(entry, contract, ct, strict: true);

        // ملخص اللوحة: من أين مُلئت صفحة البيانات، وكم عنصرًا حُسب، وما ينتظر.
        var lines = new List<string>();
        foreach (var r in reports)
            lines.Add(r.SourceName is null
                ? $"«{r.Name}»: غير موجودة في مصادرك — اكتبها أو ارفعها من «🗄️ البيانات»."
                : $"«{r.Name}»: من «{r.SourceName}» ({r.Rows:N0} صف، {r.Matched} من {r.Total} عمود)" +
                  (r.Missing.Count > 0 ? $"، غير موجود: {string.Join("، ", r.Missing.Take(6))}{(r.Missing.Count > 6 ? "…" : "")}." : "."));
        var total = contract.Widgets.Count;
        var summary = $"بُنيت «{template.Name}» من صفحة بيانات النموذج: {applied.Applied} من {total} عنصر محسوب من بياناتك" +
            (applied.Pending.Count > 0 ? $"، و{applied.Pending.Count} ينتظر بيانات غير موجودة في مصادرك." : ".") +
            "\n" + string.Join("\n", lines.Select(l => "• " + l));
        entry.Summary = summary;
        await _store.UpdateContentAsync(entry.Id, summary, entry.WidgetsJson, entry.FiltersJson, entry.ActiveFiltersJson, ct);
        var saved = await _store.GetByIdAsync(entry.Id, ct) ?? entry;
        return Ok(new
        {
            entry = await EnrichAsync(saved, ct), tables = reports.Select(DashboardContractController.ReportDto), warnings,
            apply = DashboardContractController.ApplyDto(applied),
        });
    }

    /// <summary>Promotes a Draft the caller owns to Active — they become its Owner, which
    /// requires them to hold valid permission on every source the dashboard's widgets
    /// depend on (same check as a fresh question).</summary>
    [HttpPost("{id}/activate")]
    public async Task<IActionResult> Activate(string id, CancellationToken ct)
    {
        var entry = await _store.GetByIdAsync(id, ct);
        if (entry is null || entry.UserId != UserId) return NotFound(new { error = "غير موجود" });
        if (entry.IsActive) return Ok(await EnrichAsync(entry, ct, "owner"));

        var reason = await _access.CheckEligibilityAsync(UserId, entry.WidgetsJson, ct);
        if (reason is not null) return BadRequest(new { error = reason });

        await _store.ActivateAsync(id, UserId, ct);
        var updated = await _store.GetByIdAsync(id, ct);
        return Ok(await EnrichAsync(updated!, ct, "owner"));
    }

    /// <summary>The Owner's/Editors'/Viewers' assignments on one Active dashboard — for the
    /// management UI. Owner-only (or Admin).</summary>
    [HttpGet("{id}/roles")]
    public async Task<IActionResult> GetRoles(string id, CancellationToken ct)
    {
        var entry = await _store.GetByIdAsync(id, ct);
        if (entry is null || !entry.IsActive) return NotFound(new { error = "غير موجود" });
        if (entry.OwnerId != UserId && !IsAdmin) return Forbid();

        var roles = await _store.ListRolesAsync(id, ct);
        // Resolved here (not left to the frontend) so a non-Admin Owner — who can't call
        // GET /api/users to build their own id->name map — still sees real names instead
        // of raw ids for the handful of people already on this dashboard.
        var owner = string.IsNullOrWhiteSpace(entry.OwnerId) ? null : await _users.FindByIdAsync(entry.OwnerId, ct);
        var roleUsers = new List<object>();
        foreach (var r in roles)
        {
            var u = await _users.FindByIdAsync(r.UserId, ct);
            roleUsers.Add(new { userId = r.UserId, role = r.Role, displayName = u?.DisplayName ?? u?.Username ?? r.UserId, username = u?.Username });
        }
        return Ok(new
        {
            ownerId = entry.OwnerId,
            ownerName = owner?.DisplayName ?? owner?.Username,
            roles = roleUsers,
        });
    }

    /// <summary>Grants (or changes) a named user's Editor/Viewer role. Owner or Admin only —
    /// no eligibility check on the target: per the design, an Editor/Viewer's own
    /// pre-existing permission is what's checked at query time, not at assignment time.</summary>
    [HttpPut("{id}/roles/{targetUserId}")]
    public async Task<IActionResult> SetRole(string id, string targetUserId, [FromBody] SetDashboardRoleRequest request, CancellationToken ct)
    {
        var entry = await _store.GetByIdAsync(id, ct);
        if (entry is null || !entry.IsActive) return NotFound(new { error = "غير موجود" });
        if (entry.OwnerId != UserId && !IsAdmin) return Forbid();
        if (request.Role != DashboardRoles.Editor && request.Role != DashboardRoles.Viewer)
            return BadRequest(new { error = "الدور غير صحيح." });
        if (targetUserId == entry.OwnerId)
            return BadRequest(new { error = "صاحب اللوحة لديه الصلاحية الكاملة بالفعل." });

        await _store.SetRoleAsync(id, targetUserId, request.Role, ct);
        return NoContent();
    }

    [HttpDelete("{id}/roles/{targetUserId}")]
    public async Task<IActionResult> RemoveRole(string id, string targetUserId, CancellationToken ct)
    {
        var entry = await _store.GetByIdAsync(id, ct);
        if (entry is null || !entry.IsActive) return NotFound(new { error = "غير موجود" });
        if (entry.OwnerId != UserId && !IsAdmin) return Forbid();

        await _store.RemoveRoleAsync(id, targetUserId, ct);
        return NoContent();
    }

    /// <summary>
    /// Owner transfer — initiated by the current Owner, or by a System Admin standing in for
    /// them. No exceptions to the eligibility rule, Admin included: the candidate must
    /// already hold valid permission on every source the dashboard depends on.
    /// </summary>
    [HttpPost("{id}/transfer-owner")]
    public async Task<IActionResult> TransferOwner(string id, [FromBody] TransferOwnerRequest request, CancellationToken ct)
    {
        var entry = await _store.GetByIdAsync(id, ct);
        if (entry is null || !entry.IsActive) return NotFound(new { error = "غير موجود" });
        if (entry.OwnerId != UserId && !IsAdmin) return Forbid();
        if (string.IsNullOrWhiteSpace(request.NewOwnerId))
            return BadRequest(new { error = "حدد المالك الجديد." });

        var reason = await _access.CheckEligibilityAsync(request.NewOwnerId, entry.WidgetsJson, ct);
        if (reason is not null)
            return BadRequest(new { error = $"لا يمكن نقل الملكية: {reason}" });

        await _store.TransferOwnerAsync(id, request.NewOwnerId, ct);
        // The new Owner's standing is now implicit and full — drop any leftover
        // Editor/Viewer row for them so they don't show up as both.
        await _store.RemoveRoleAsync(id, request.NewOwnerId, ct);
        var updated = await _store.GetByIdAsync(id, ct);
        // Not necessarily "owner" for the response's myRole — the caller (Owner or Admin)
        // may have just transferred ownership away from themselves, in which case their own
        // standing is whatever role (if any) they're left with, resolved fresh below.
        return Ok(await EnrichAsync(updated!, ct));
    }

    /// <summary>
    /// Re-runs one widget already published on this Active dashboard, with a filter
    /// selection — same "index-only, never client-supplied table/sql" shape as
    /// ShareController.RefreshWidget. Always executes under the Owner's live data
    /// permission (re-checked here, not a cached snapshot), regardless of which of the
    /// Owner/Editor/Viewer roles the caller holds — a Viewer sees the same numbers the
    /// Owner would.
    /// </summary>
    [HttpPost("{id}/widgets/{index:int}/refresh")]
    public async Task<IActionResult> RefreshWidget(
        string id, int index, [FromBody] RefreshDashboardWidgetRequest request, CancellationToken ct)
    {
        var entry = await _store.GetByIdAsync(id, ct);
        if (entry is null || !entry.IsActive) return NotFound(new { error = "غير موجود" });

        var role = await ResolveRoleAsync(entry, ct);
        // §4.23: عضو المشروع الذي يعرض اللوحة من «اللوحات المنشورة» قد لا يحمل دورًا على
        // اللوحة نفسها — يكفيه أن يسمح له جمهور النشر بها (المشاهدة فقط، تحت صلاحية المالك).
        if (role is null && !IsAdmin && !await CanViewAsPublishedAsync(entry, ct))
            return NotFound(new { error = "غير موجود" });

        if (string.IsNullOrWhiteSpace(entry.OwnerId))
            return Conflict(new { disabled = true, reason = "هذه اللوحة ليس لها مالك — لا يمكن تحديثها." });

        var owner = await _users.FindByIdAsync(entry.OwnerId, ct);
        if (owner is null)
            return Conflict(new { disabled = true, reason = "تعذّر العثور على مالك اللوحة." });

        var ineligible = await _access.CheckEligibilityAsync(owner, entry.WidgetsJson, ct);
        if (ineligible is not null)
            return Conflict(new
            {
                disabled = true,
                reason = "هذه اللوحة لم يعد لمالكها صلاحية وصول صالحة للبيانات ولا يمكن تحديثها — " +
                         "قم بنقل الملكية إلى شخص يملك صلاحية الوصول.",
            });

        var selection = await _permissions.GetEffectiveSelectionAsync(owner, SourceSelection.AllEnabled(), ct);

        JsonElement widget;
        try
        {
            var widgets = JsonDocument.Parse(entry.WidgetsJson).RootElement;
            if (index < 0 || index >= widgets.GetArrayLength())
                return BadRequest(new { error = "عنصر غير موجود." });
            widget = widgets[index];
        }
        catch (JsonException)
        {
            return BadRequest(new { error = "بيانات اللوحة تالفة." });
        }

        if (!widget.TryGetProperty("query", out var query) || query.ValueKind != JsonValueKind.Object)
            return BadRequest(new { error = "هذا العنصر غير قابل بالتحديث." });

        try
        {
            if (query.TryGetProperty("sql", out var sqlProp) && sqlProp.ValueKind == JsonValueKind.String
                && !string.IsNullOrWhiteSpace(sqlProp.GetString()))
            {
                var table = query.TryGetProperty("table", out var t) ? t.GetString() ?? "" : "";
                var result = await _widgets.ExecuteSqlFilterAsync(
                    table, sqlProp.GetString()!, request.Filters, selection, ct);
                return Ok(new { data = result.Data });
            }

            if (query.TryGetProperty("table", out var tableProp) && tableProp.ValueKind == JsonValueKind.String
                && !string.IsNullOrWhiteSpace(tableProp.GetString()))
            {
                var wizardRequest = query.Deserialize<WidgetQueryRequest>()
                    ?? throw new WidgetQueryValidationException("تعذّرت قراءة استعلام هذا العنصر.");
                wizardRequest.Filters = request.Filters;
                var result = await _widgets.ExecuteAsync(wizardRequest, selection, ct);
                return Ok(result);
            }
        }
        catch (WidgetQueryValidationException ex)
        {
            return BadRequest(new { error = ex.Message });
        }

        return BadRequest(new { error = "هذا العنصر غير قابل بالتحديث." });
    }

    /// <summary>
    /// تحديث عدة عناصر من لوحة نشطة في طلب واحد (الفلتر والتحديث): الشروط نفسها في RefreshWidget — المالك وأهليته
    /// تُفحص مرة واحدة، والعناصر بالفهرس فقط. 409 بالسبب إن فقد المالك صلاحيته. لكل عنصر {data…} أو {error}.
    /// </summary>
    [HttpPost("{id}/widgets/refresh-batch")]
    public async Task<IActionResult> RefreshWidgetsBatch(string id, [FromBody] IndexedRefreshBatchRequest request, CancellationToken ct)
    {
        if (request.Items.Count > IndexedWidgetRefresher.MaxItems)
            return BadRequest(new { error = $"أقصى عدد عناصر في الطلب {IndexedWidgetRefresher.MaxItems}." });
        var entry = await _store.GetByIdAsync(id, ct);
        if (entry is null || !entry.IsActive) return NotFound(new { error = "غير موجود" });
        var role = await ResolveRoleAsync(entry, ct);
        if (role is null && !IsAdmin && !await CanViewAsPublishedAsync(entry, ct))
            return NotFound(new { error = "غير موجود" });
        if (string.IsNullOrWhiteSpace(entry.OwnerId))
            return Conflict(new { disabled = true, reason = "هذه اللوحة ليس لها مالك — لا يمكن تحديثها." });
        var owner = await _users.FindByIdAsync(entry.OwnerId, ct);
        if (owner is null)
            return Conflict(new { disabled = true, reason = "تعذّر العثور على مالك اللوحة." });
        if (await _access.CheckEligibilityAsync(owner, entry.WidgetsJson, ct) is not null)
            return Conflict(new
            {
                disabled = true,
                reason = "هذه اللوحة لم يعد لمالكها صلاحية وصول صالحة للبيانات ولا يمكن تحديثها — " +
                         "قم بنقل الملكية إلى شخص يملك صلاحية الوصول.",
            });
        var selection = await _permissions.GetEffectiveSelectionAsync(owner, SourceSelection.AllEnabled(), ct);
        return Ok(new { items = await IndexedWidgetRefresher.RefreshAsync(_widgets, entry.WidgetsJson, request.Items, selection, ct) });
    }

    /// <summary>"owner" | "editor" | "viewer" | null for a Draft or an Active dashboard the
    /// caller has no standing on. Admins are never blocked but are not implicitly a role
    /// holder either (kept separate — see IsAdmin checks at each call site).</summary>
    /// <summary>هل اللوحة منشورة على المشروع الحالي للمستخدم بجمهور يشمل دوره فيه؟ (§4.23)</summary>
    private async Task<bool> CanViewAsPublishedAsync(DashboardHistoryEntry entry, CancellationToken ct)
    {
        var entityId = await CurrentEntityIdAsync(ct);
        if (entityId is null) return false;
        var rows = await _published.ListForDashboardAsync(entry.Id, ct);
        var row = rows.FirstOrDefault(r => r.EntityId == entityId);
        if (row is null) return false;
        var myRole = (await _entities.ListRolesAsync(entityId, ct)).FirstOrDefault(r => r.UserId == UserId)?.Role;
        return PublishedDashboardRules.CanView(row.Audience, myRole, IsAdmin);
    }

    private Task<string?> ResolveRoleAsync(DashboardHistoryEntry entry, CancellationToken ct) =>
        _store.ResolveRoleAsync(UserId, entry, ct);

    /// <summary>Wraps a raw entry with the caller-facing fields the frontend needs: the
    /// caller's role, and — for an Active dashboard — the live disabled state from
    /// re-validating the Owner's permission on every open (not just at save/transfer time).</summary>
    private async Task<object> EnrichAsync(DashboardHistoryEntry entry, CancellationToken ct, string? myRole = null,
        Dictionary<string, (Llm.AnalyticsTools.SourceContext, IReadOnlyList<Data.TableSchema>)>? memo = null,
        Dictionary<string, AppUser?>? owners = null)
    {
        bool disabled = false;
        string? disabledReason = null;
        string? ownerName = null;
        if (entry.IsActive)
        {
            myRole ??= await ResolveRoleAsync(entry, ct);
            if (string.IsNullOrWhiteSpace(entry.OwnerId))
            {
                disabled = true;
                disabledReason = "هذه اللوحة ليس لها مالك — لا يمكن تحديثها.";
            }
            else
            {
                AppUser? owner;
                if (owners is null || !owners.TryGetValue(entry.OwnerId, out owner))
                {
                    owner = await _users.FindByIdAsync(entry.OwnerId, ct);
                    if (owners is not null) owners[entry.OwnerId] = owner;
                }
                ownerName = owner?.DisplayName ?? owner?.Username;
                var reason = owner is null
                    ? "تعذّر العثور على مالك اللوحة."
                    : await _access.CheckEligibilityAsync(owner, entry.WidgetsJson, memo, ct);
                if (reason is not null)
                {
                    disabled = true;
                    disabledReason = "هذه اللوحة لم يعد لمالكها صلاحية وصول صالحة للبيانات ولا يمكن تحديثها — " +
                                      "قم بنقل الملكية إلى شخص يملك صلاحية الوصول.";
                }
            }
        }

        return new
        {
            entry.Id, entry.UserId, entry.Question, entry.QueryDescription, entry.Summary,
            entry.WidgetsJson, entry.FiltersJson, entry.ActiveFiltersJson, entry.CreatedAt,
            entry.IsActive, entry.OwnerId, entry.EntityId, entry.RenderKind, entry.TemplateId, ownerName,
            myRole = entry.IsActive ? myRole : "owner",
            disabled, disabledReason,
        };
    }
}
