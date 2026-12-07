using System.Security.Claims;
using System.Text.Json.Serialization;
using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.Entities;
using ChatToDashboard.Api.History;
using ChatToDashboard.Api.Semantics;
using ChatToDashboard.Api.Templates;
using ChatToDashboard.Api.Users;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

public class DashboardContractMapRequest
{
    /// <summary>جدول المصدر كما أعادته قائمة المرشّحين، أو null لفكّ الربط.</summary>
    [JsonPropertyName("sourceTable")] public string? SourceTable { get; set; }
    /// <summary>عمود العقد ← عمود المصدر (أو null = بلا مقابل).</summary>
    [JsonPropertyName("mapping")] public Dictionary<string, string?>? Mapping { get; set; }
}

/// <summary>
/// صفحة بيانات النموذج داخل لوحة (الخطوة 2): ربط أعمدة عقد النموذج بأعمدة مصادر الكيان، وملء جداول العقد منها.
/// العرض لمن يرى اللوحة؛ الربط والملء لمالكها ومحرّرها والمسؤول.
/// </summary>
[ApiController]
[Authorize]
[Route("api/dashboard-contract/{historyId}")]
public class DashboardContractController : ControllerBase
{
    private readonly DashboardContractStore _store;
    private readonly DashboardDataService _service;
    private readonly TemplateDataContracts _contracts;
    private readonly HistoryStore _history;
    private readonly UserStore _users;
    private readonly EntityStore _entities;
    private readonly DashboardContractService _apply;

    public DashboardContractController(DashboardContractStore store, DashboardDataService service, TemplateDataContracts contracts,
        HistoryStore history, UserStore users, EntityStore entities, DashboardContractService apply)
    {
        _store = store; _service = service; _contracts = contracts; _history = history; _users = users; _entities = entities; _apply = apply;
    }

    private static object ApplyDto(ContractApplyResult r) => new
    {
        applied = r.Applied, filters = r.Filters,
        pending = r.Pending.Select(p => new { title = p.Title, reason = p.Reason }),
        warnings = r.Warnings, widgets = r.Widgets, dashboardFilters = r.FiltersJson,
    };

    /// <summary>يشغّل عناصر اللوحة المطابقة للنموذج من جمله على صفحة البيانات المملوءة، ويضبط فلاترها، ويحفظ اللوحة.</summary>
    [HttpPost("apply")]
    public async Task<IActionResult> Apply(string historyId, CancellationToken ct)
    {
        var (entry, canEdit) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        if (!canEdit) return StatusCode(403, new { error = "لا تملك صلاحية تعديل هذه اللوحة." });
        var contract = ContractOf(entry);
        if (contract is null) return NotFound(new { error = "هذه اللوحة ليست مبنية على نموذج له صفحة بيانات." });
        return Ok(ApplyDto(await _apply.ApplyAsync(entry, contract, ct)));
    }

    private string UserId => User.FindFirstValue(ClaimTypes.NameIdentifier)!;
    private bool IsAdmin => User.IsInRole(UserRoles.Admin);

    private async Task<(DashboardHistoryEntry? Entry, bool CanEdit)> AccessAsync(string historyId, CancellationToken ct)
    {
        var entry = await _history.GetByIdAsync(historyId, ct);
        if (entry is null) return (null, false);
        var role = await _history.ResolveRoleAsync(UserId, entry, ct);
        var creator = entry.UserId == UserId;
        var owner = role == "owner" || (!entry.IsActive && creator);
        var editor = role == DashboardRoles.Editor;
        if (!(IsAdmin || owner || editor || role is not null || creator)) return (null, false);
        return (entry, IsAdmin || owner || editor);
    }

    private TemplateDataContract? ContractOf(DashboardHistoryEntry entry) =>
        string.IsNullOrWhiteSpace(entry.TemplateId) || !string.IsNullOrWhiteSpace(entry.RenderKind) ? null : _contracts.Find(entry.TemplateId!);

    private static object SourceDto(ContractSourceTable s) => new
    {
        table = s.Table, name = s.Name,
        columns = s.Columns.Select(c => new { name = c.Name, kind = c.Kind, concept = c.Concept, conceptLabel = ConceptCatalog.Find(c.Concept)?.Label }),
    };

    [HttpGet]
    public async Task<IActionResult> Get(string historyId, CancellationToken ct)
    {
        var (entry, canEdit) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        var contract = ContractOf(entry);
        if (contract is null) return NotFound(new { error = "هذه اللوحة ليست مبنية على نموذج له صفحة بيانات." });
        var saved = await _store.ListForHistoryAsync(historyId, ct);
        var candidates = canEdit ? await _service.CandidateTablesAsync(entry, ct) : Array.Empty<ContractSourceTable>();
        return Ok(new
        {
            templateId = contract.Id, canEdit,
            sources = candidates.Select(SourceDto),
            tables = contract.Tables.Select(t =>
            {
                var s = saved.FirstOrDefault(x => x.TableKey == t.Key && x.TemplateId == contract.Id);
                var sug = canEdit ? ContractMatcher.Suggest(t, candidates) : null;
                return new
                {
                    key = t.Key, linked = s is not null,
                    sourceTable = s?.SourceTable, sourceName = s?.SourceName,
                    mapping = s?.Mapping(), rows = s?.Rows ?? 0, filledAt = s?.FilledAt, updatedBy = s?.UpdatedBy,
                    suggested = sug is null || sug.SourceTable is null ? null : new { sourceTable = sug.SourceTable, mapping = sug.Mapping, matched = sug.Matched },
                };
            }),
        });
    }

    private async Task<string> UserNameAsync(CancellationToken ct)
    {
        var u = await _users.FindByIdAsync(UserId, ct);
        return string.IsNullOrWhiteSpace(u?.DisplayName) ? u?.Username ?? "" : u!.DisplayName;
    }

    /// <summary>يحفظ ربط جدول عقد بجدول مصدر وأعمدته، ويملؤه من المصدر الآن.</summary>
    [HttpPut("tables/{key}")]
    public async Task<IActionResult> Map(string historyId, string key, [FromBody] DashboardContractMapRequest? request, CancellationToken ct)
    {
        var (entry, canEdit) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        if (!canEdit) return StatusCode(403, new { error = "لا تملك صلاحية تعديل بيانات هذه اللوحة." });
        var contract = ContractOf(entry);
        var table = contract?.Tables.FirstOrDefault(t => t.Key == key);
        if (contract is null || table is null) return NotFound(new { error = "الجدول غير موجود في صفحة بيانات النموذج." });

        ContractSourceTable? source = null;
        if (!string.IsNullOrWhiteSpace(request?.SourceTable))
        {
            // جدول المصدر يُقبل فقط من قائمة المرشّحين (صلاحية صاحب بيانات اللوحة) — لا اسم حر من الطلب.
            source = (await _service.CandidateTablesAsync(entry, ct))
                .FirstOrDefault(s => string.Equals(s.Table, request!.SourceTable, StringComparison.OrdinalIgnoreCase));
            if (source is null) return BadRequest(new { error = "جدول المصدر غير متاح لهذه اللوحة." });
        }
        // اختيار جدول مصدر بلا ربط أعمدة = الربط المقترح على هذا الجدول.
        var requested = request?.Mapping;
        if (source is not null && requested is null) requested = ContractMatcher.MapColumns(table, source).Mapping;
        var mapping = new Dictionary<string, string?>();
        foreach (var col in table.Columns)
        {
            string? v = null;
            if (source is not null && requested is not null && requested.TryGetValue(col.Name, out var want) && !string.IsNullOrWhiteSpace(want))
            {
                var sc = source.Columns.FirstOrDefault(c => string.Equals(c.Name, want, StringComparison.OrdinalIgnoreCase));
                if (sc is null) return BadRequest(new { error = $"العمود «{want}» غير موجود في «{source.Name}»." });
                if (!ContractMatcher.Compatible(col.Type, sc.Kind))
                    return BadRequest(new { error = $"العمود «{sc.Name}» نصّي ولا يصلح للعمود الرقمي «{col.Name}»." });
                v = sc.Name;
            }
            mapping[col.Name] = v;
        }
        var existing = (await _store.ListForHistoryAsync(historyId, ct)).FirstOrDefault(x => x.TableKey == key && x.TemplateId == contract.Id);
        var org = string.IsNullOrWhiteSpace(entry.EntityId) ? null : (await _entities.FindByIdAsync(entry.EntityId!, ct))?.OrganizationId;
        try
        {
            var t = await _store.SaveAndFillAsync(existing, historyId, entry.EntityId, org, contract.Id, table, source?.Table, source?.Name,
                mapping, await UserNameAsync(ct), ct);
            // كل تغيير في صفحة البيانات يعيد حساب عناصر اللوحة منها فورًا.
            var applied = await _apply.ApplyAsync(entry, contract, ct);
            return Ok(new { key, sourceTable = t.SourceTable, sourceName = t.SourceName, mapping = t.Mapping(), rows = t.Rows, filledAt = t.FilledAt,
                apply = ApplyDto(applied) });
        }
        catch (System.Data.Common.DbException ex) { return StatusCode(500, new { error = "تعذّر ملء الجدول من المصدر: " + ex.Message }); }
    }

    /// <summary>يعيد ملء جدول العقد من مصدره بالربط المحفوظ (بعد تغيّر بيانات المصدر).</summary>
    [HttpPost("tables/{key}/refill")]
    public async Task<IActionResult> Refill(string historyId, string key, CancellationToken ct)
    {
        var (entry, _) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        var saved = (await _store.ListForHistoryAsync(historyId, ct)).FirstOrDefault(x => x.TableKey == key);
        if (saved is null) return NotFound(new { error = "الجدول لم يُربط بمصدر بعد." });
        return await Map(historyId, key, new DashboardContractMapRequest { SourceTable = saved.SourceTable, Mapping = saved.Mapping() }, ct);
    }

    [HttpGet("tables/{key}/rows")]
    public async Task<IActionResult> Rows(string historyId, string key, [FromQuery] int offset = 0, [FromQuery] int limit = 100, CancellationToken ct = default)
    {
        var (entry, _) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        var contract = ContractOf(entry);
        var table = contract?.Tables.FirstOrDefault(t => t.Key == key);
        if (contract is null || table is null) return NotFound(new { error = "الجدول غير موجود" });
        var saved = (await _store.ListForHistoryAsync(historyId, ct)).FirstOrDefault(x => x.TableKey == key && x.TemplateId == contract.Id);
        if (saved is null) return Ok(new { total = 0, rows = Array.Empty<object>() });
        var rows = await _store.RowsAsync(saved, table, offset, limit, ct);
        return Ok(new { total = saved.Rows, rows });
    }
}
