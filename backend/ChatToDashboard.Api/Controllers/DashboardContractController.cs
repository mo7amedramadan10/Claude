using System.Security.Claims;
using System.Text.Json.Serialization;
using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.Entities;
using ChatToDashboard.Api.History;
using ChatToDashboard.Api.Semantics;
using ChatToDashboard.Api.Templates;
using ChatToDashboard.Api.Users;
using ChatToDashboard.Api.Repository;
using ClosedXML.Excel;
using System.Data;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

public class DashboardContractValuesRequest
{
    [JsonPropertyName("column")] public string Column { get; set; } = "";
    /// <summary>قيمة المصدر ← قيمة النموذج، أو null = تبقى كما هي (لا تُعدّ مقابلة لأي قيمة في النموذج).</summary>
    [JsonPropertyName("map")] public Dictionary<string, string?> Map { get; set; } = new();
}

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
    private readonly UploadParser _parser;
    private readonly DashboardDataEntrantStore _entrants;
    private readonly Organizations.OrganizationStore _orgs;

    public DashboardContractController(DashboardContractStore store, DashboardDataService service, TemplateDataContracts contracts,
        HistoryStore history, UserStore users, EntityStore entities, DashboardContractService apply, UploadParser parser,
        DashboardDataEntrantStore entrants, Organizations.OrganizationStore orgs)
    {
        _store = store; _service = service; _contracts = contracts; _history = history; _users = users; _entities = entities; _apply = apply;
        _parser = parser; _entrants = entrants; _orgs = orgs;
    }

    internal static object ApplyDto(ContractApplyResult r) => new
    {
        applied = r.Applied, filters = r.Filters,
        pending = r.Pending.Select(p => new { title = p.Title, reason = p.Reason }),
        warnings = r.Warnings, widgets = r.Widgets, dashboardFilters = r.FiltersJson,
    };

    /// <summary>يشغّل عناصر اللوحة المطابقة للنموذج من جمله على صفحة البيانات المملوءة، ويضبط فلاترها، ويحفظ اللوحة.</summary>
    [HttpPost("apply")]
    public async Task<IActionResult> Apply(string historyId, CancellationToken ct)
    {
        var a = await AccessFullAsync(historyId, ct);
        var entry = a.Entry;
        if (entry is null) return NotFound(new { error = "غير موجود" });
        // مُدخل البيانات يعيد حساب العناصر بعد كتابته (الحساب لا يغيّر إلا ما تعرضه اللوحة من بيانات الصفحة نفسها)
        if (!a.CanEnter) return StatusCode(403, new { error = "لا تملك صلاحية تعديل هذه اللوحة." });
        var contract = ContractOf(entry);
        if (contract is null) return NotFound(new { error = "هذه اللوحة ليست مبنية على نموذج له صفحة بيانات." });
        return Ok(ApplyDto(await _apply.ApplyAsync(entry, contract, ct)));
    }

    private string UserId => User.FindFirstValue(ClaimTypes.NameIdentifier)!;
    private bool IsAdmin => User.IsInRole(UserRoles.Admin);

    private async Task<(DashboardHistoryEntry? Entry, bool CanEdit)> AccessAsync(string historyId, CancellationToken ct)
    {
        var a = await AccessFullAsync(historyId, ct);
        return (a.Entry, a.CanEdit);
    }

    /// <summary>صلاحية المستخدم على صفحة بيانات اللوحة.</summary>
    /// <param name="Entry">null = لا يرى الصفحة (أو غير موجودة).</param>
    /// <param name="CanEdit">مالك اللوحة أو محرّرها أو المسؤول: الربط بالمصادر والمقابلة وإدارة المُدخلين.</param>
    /// <param name="CanEnter">من يكتب في الصفحة: من يملك التعديل، أو مُدخل بيانات مضاف بالاسم (من منظمة اللوحة).</param>
    internal sealed record ContractAccess(DashboardHistoryEntry? Entry, bool CanEdit, bool CanEnter, bool IsEntrant);

    private async Task<ContractAccess> AccessFullAsync(string historyId, CancellationToken ct)
    {
        var entry = await _history.GetByIdAsync(historyId, ct);
        if (entry is null) return new(null, false, false, false);
        var role = await _history.ResolveRoleAsync(UserId, entry, ct);
        var creator = entry.UserId == UserId;
        var owner = role == "owner" || (!entry.IsActive && creator);
        var editor = role == DashboardRoles.Editor;
        var canEdit = IsAdmin || owner || editor;
        if (IsAdmin && !await SameOrganizationAsync(entry, ct)) return new(null, false, false, false);
        var entrant = !canEdit && await _entrants.IsEntrantAsync(historyId, UserId, ct) && await SameOrganizationAsync(entry, ct);
        if (!(canEdit || role is not null || creator || entrant)) return new(null, false, false, false);
        return new(entry, canEdit, canEdit || entrant, entrant);
    }

    /// <summary>منظمة اللوحة (من كيانها، وإلا من صاحبها) = منظمة المستخدم الحالي.</summary>
    private async Task<bool> SameOrganizationAsync(DashboardHistoryEntry entry, CancellationToken ct)
        => (await OrganizationOfAsync(entry, ct)) is { } org && org == (await _users.FindByIdAsync(UserId, ct))?.OrganizationId;

    private async Task<string?> OrganizationOfAsync(DashboardHistoryEntry entry, CancellationToken ct)
    {
        if (!string.IsNullOrWhiteSpace(entry.EntityId) && (await _entities.FindByIdAsync(entry.EntityId!, ct))?.OrganizationId is { } o) return o;
        return (await _users.FindByIdAsync(entry.OwnerId ?? entry.UserId, ct))?.OrganizationId;
    }

    private static IEnumerable<object> WidgetsOf(DashboardHistoryEntry entry)
    {
        var list = new List<object>();
        try
        {
            using var doc = System.Text.Json.JsonDocument.Parse(string.IsNullOrWhiteSpace(entry.WidgetsJson) ? "[]" : entry.WidgetsJson);
            if (doc.RootElement.ValueKind != System.Text.Json.JsonValueKind.Array) return list;
            foreach (var w in doc.RootElement.EnumerateArray())
            {
                string? Str(System.Text.Json.JsonElement e, string n) => e.ValueKind == System.Text.Json.JsonValueKind.Object && e.TryGetProperty(n, out var v) && v.ValueKind == System.Text.Json.JsonValueKind.String ? v.GetString() : null;
                var noData = w.TryGetProperty("noData", out var nd) && nd.ValueKind == System.Text.Json.JsonValueKind.True;
                var table = w.TryGetProperty("query", out var q) ? Str(q, "table") : null;
                list.Add(new { title = Str(w, "title"), templateTitle = Str(w, "templateTitle"), noData, table });
            }
        }
        catch (System.Text.Json.JsonException) { }
        return list;
    }

    private async Task<List<object>> EntrantsDtoAsync(string historyId, CancellationToken ct)
    {
        var result = new List<object>();
        foreach (var e in await _entrants.ListAsync(historyId, ct))
        {
            var u = await _users.FindByIdAsync(e.UserId, ct);
            if (u is null) continue;
            result.Add(new { userId = u.Id, username = u.Username, displayName = u.DisplayName, active = u.IsActive, addedAt = e.CreatedAt, addedBy = e.CreatedBy });
        }
        return result;
    }

    // ---- مُدخلو البيانات: مستخدمون من المنظمة بالاسم يكتبون في صفحة البيانات فقط ----

    public class EntrantRequest
    {
        [JsonPropertyName("userId")] public string UserId { get; set; } = "";
    }

    /// <summary>مرشّحو الإضافة: مستخدمو منظمة اللوحة النشطون بالبحث (≤20).</summary>
    [HttpGet("entrants/candidates")]
    public async Task<IActionResult> EntrantCandidates(string historyId, [FromQuery] string? q, CancellationToken ct)
    {
        var (entry, canEdit) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        if (!canEdit) return StatusCode(403, new { error = "إضافة مُدخلي البيانات لمالك اللوحة ومحرّرها." });
        var org = await OrganizationOfAsync(entry, ct);
        if (org is null) return Ok(new { items = Array.Empty<object>() });
        var users = await _users.SearchAsync(org, (q ?? "").Trim(), 20, ct);
        var existing = (await _entrants.ListAsync(historyId, ct)).Select(x => x.UserId).ToHashSet();
        return Ok(new
        {
            items = users.Where(u => u.Id != (entry.OwnerId ?? entry.UserId))
                .Select(u => new { userId = u.Id, username = u.Username, displayName = u.DisplayName, added = existing.Contains(u.Id) }),
        });
    }

    [HttpPost("entrants")]
    public async Task<IActionResult> AddEntrant(string historyId, [FromBody] EntrantRequest request, CancellationToken ct)
    {
        var (entry, canEdit) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        if (!canEdit) return StatusCode(403, new { error = "إضافة مُدخلي البيانات لمالك اللوحة ومحرّرها." });
        if (ContractOf(entry) is null) return BadRequest(new { error = "هذه اللوحة ليست مبنية على نموذج له صفحة بيانات." });
        var u = string.IsNullOrWhiteSpace(request?.UserId) ? null : await _users.FindByIdAsync(request.UserId, ct);
        var org = await OrganizationOfAsync(entry, ct);
        if (u is null || !u.IsActive || org is null || u.OrganizationId != org || UserStore.IsReservedUsername(u.Username))
            return BadRequest(new { error = "اختر مستخدمًا نشطًا من منظمتك." });
        if (!await _entrants.AddAsync(historyId, u.Id, await UserNameAsync(ct), ct))
            return BadRequest(new { error = $"بلغت اللوحة الحد الأقصى ({DashboardDataEntrantStore.MaxPerDashboard}) لمُدخلي البيانات." });
        return Ok(new { entrants = await EntrantsDtoAsync(historyId, ct) });
    }

    [HttpDelete("entrants/{userId}")]
    public async Task<IActionResult> RemoveEntrant(string historyId, string userId, CancellationToken ct)
    {
        var (entry, canEdit) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        if (!canEdit) return StatusCode(403, new { error = "إدارة مُدخلي البيانات لمالك اللوحة ومحرّرها." });
        await _entrants.RemoveAsync(historyId, userId, ct);
        return Ok(new { entrants = await EntrantsDtoAsync(historyId, ct) });
    }

    private TemplateDataContract? ContractOf(DashboardHistoryEntry entry) =>
        string.IsNullOrWhiteSpace(entry.TemplateId) || !string.IsNullOrWhiteSpace(entry.RenderKind) ? null : _contracts.Find(entry.TemplateId!);

    private static object SourceDto(ContractSourceTable s) => new
    {
        table = s.Table, name = s.Name,
        columns = s.Columns.Select(c => new { name = c.Name, kind = c.Kind, concept = c.Concept, conceptLabel = ConceptCatalog.Find(c.Concept)?.Label }),
    };

    [HttpGet]
    public async Task<IActionResult> Get(string historyId, [FromQuery] string? full = null, CancellationToken ct = default)
    {
        var a = await AccessFullAsync(historyId, ct);
        var (entry, canEdit) = (a.Entry, a.CanEdit);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        var contract = ContractOf(entry);
        if (contract is null) return NotFound(new { error = "هذه اللوحة ليست مبنية على نموذج له صفحة بيانات." });
        var orgId = await OrganizationOfAsync(entry, ct);
        var org = orgId is null ? null : await _orgs.FindByIdAsync(orgId, ct);
        var saved = await _store.ListForHistoryAsync(historyId, ct);
        var candidates = canEdit ? await _service.CandidateTablesAsync(entry, ct) : Array.Empty<ContractSourceTable>();
        var values = await ValuesOfAsync(contract, saved, ct);
        return Ok(new
        {
            templateId = contract.Id, canEdit, canEnter = a.CanEnter, isEntrant = a.IsEntrant,
            name = entry.Question,
            // رابط الصفحة الكاملة (يُفتح في تبويب جديد ويُشارَك مع مُدخلي البيانات)
            link = org is null ? null : $"/data/{org.Slug}/{entry.Id}",
            // عناصر اللوحة (العنوان والعنوان الأصلي وما تقرؤه) لصفحة البيانات الكاملة التي لا تحمّل اللوحة نفسها
            widgets = WidgetsOf(entry),
            contract = full is "1" or "true" ? TemplatesController.ContractDto(contract) : null,
            entrants = canEdit ? await EntrantsDtoAsync(historyId, ct) : null,
            sources = candidates.Select(SourceDto),
            tables = contract.Tables.Select(t =>
            {
                var s = saved.FirstOrDefault(x => x.TableKey == t.Key && x.TemplateId == contract.Id);
                var sug = canEdit ? ContractMatcher.Suggest(t, candidates) : null;
                return new
                {
                    key = t.Key, linked = s is not null, mode = s?.Mode,
                    sourceTable = s?.SourceTable, sourceName = s?.SourceName,
                    mapping = s?.Mapping(), rows = s?.Rows ?? 0,
                    // كل مصادر الجدول (الأول هو sourceTable): صفوف الملفات تجتمع تحت بعضها
                    allSources = s?.Sources().Select(x => new { sourceTable = x.Table, sourceName = x.Name, mapping = x.Mapping, rows = x.Rows }),
                    filledAt = s?.FilledAt, updatedBy = s?.UpdatedBy,
                    values = values.GetValueOrDefault(t.Key),
                    suggested = sug is null || sug.SourceTable is null ? null : new { sourceTable = sug.SourceTable, mapping = sug.Mapping, matched = sug.Matched },
                };
            }),
        });
    }

    /// <summary>
    /// مقابلة القيم لكل جدول مملوء من مصدر: لكل عمود يقارنه النموذج بقيم ثابتة — قيم النموذج، وقيم المصدر الموجودة في الجدول
    /// بحالة كل منها: same (هي نفسها قيمة نموذج)، mapped (مقابلة)، none (لا مقابل عمدًا)، pending (لم تُقابَل بعد).
    /// </summary>
    private async Task<Dictionary<string, List<object>>> ValuesOfAsync(TemplateDataContract contract, IReadOnlyList<DashboardContractTable> saved, CancellationToken ct)
    {
        var result = new Dictionary<string, List<object>>(StringComparer.Ordinal);
        var terms = ContractValues.Terms(contract);
        foreach (var link in saved.Where(l => !l.IsManual && l.SourceTable is not null && l.TemplateId == contract.Id))
        {
            var maps = link.ValueMaps();
            var list = new List<object>();
            foreach (var ((key, column), set) in terms)
            {
                if (key != link.TableKey || !link.HasColumn(column)) continue;
                List<string> present;
                try { present = await _store.DistinctAsync(link, column, DashboardContractService.MaxValuesPerColumn, ct); }
                catch (System.Data.Common.DbException) { continue; }
                maps.TryGetValue(column, out var m);
                list.Add(new
                {
                    column, terms = set,
                    sourceValues = present.Select(v =>
                    {
                        if (set.Contains(v)) return (object)new { value = v, to = v, status = "same" };
                        if (m is not null && m.TryGetValue(v, out var to))
                            return new { value = v, to, status = to is null ? "none" : "mapped" };
                        return new { value = v, to = (string?)null, status = "pending" };
                    }).ToList(),
                });
            }
            if (list.Count > 0) result[link.TableKey] = list;
        }
        return result;
    }

    /// <summary>يحفظ مقابلة قيم عمود (قيمة المصدر ← قيمة النموذج أو null) ويعيد حساب العناصر. البيانات لا تتغيّر.</summary>
    [HttpPut("tables/{key}/values")]
    public async Task<IActionResult> SetValues(string historyId, string key, [FromBody] DashboardContractValuesRequest request, CancellationToken ct)
    {
        var (entry, canEdit) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        if (!canEdit) return StatusCode(403, new { error = "لا تملك صلاحية تعديل بيانات هذه اللوحة." });
        var contract = ContractOf(entry);
        if (contract is null) return NotFound(new { error = "هذه اللوحة ليست مبنية على نموذج له صفحة بيانات." });
        var link = (await _store.ListForHistoryAsync(historyId, ct)).FirstOrDefault(x => x.TableKey == key && x.TemplateId == contract.Id);
        if (link is null || link.IsManual || link.SourceTable is null) return BadRequest(new { error = "مقابلة القيم لجدول مملوء من مصدر فقط." });
        if (!ContractValues.Terms(contract).TryGetValue((key, request.Column ?? ""), out var terms))
            return BadRequest(new { error = "هذا العمود ليس له قيم في النموذج." });
        var maps = link.ValueMaps();
        if (!maps.TryGetValue(request.Column!, out var cur)) maps[request.Column!] = cur = new Dictionary<string, string?>(StringComparer.Ordinal);
        foreach (var (v, to) in request.Map ?? new())
        {
            if (string.IsNullOrEmpty(v) || v.Length > 400) continue;
            if (to is not null && !terms.Contains(to)) return BadRequest(new { error = $"«{to}» ليست من قيم النموذج لهذا العمود." });
            cur[v] = to;
        }
        await _store.SetValueMapsAsync(link, maps, ct);
        return Ok(new { apply = ApplyDto(await _apply.ApplyAsync(entry, contract, ct)) });
    }

    /// <summary>
    /// ينقل لوحة قائمة إلى صفحة بيانات النموذج: كل جدول بلا مصدر يُربط بأنسب ملف ويُملأ ويقابل قيمه، ثم تُحسب كل عناصر النموذج
    /// من الصفحة وحدها (ما لا يمكن حسابه يصير «بلا بيانات» بسببه).
    /// </summary>
    [HttpPost("adopt")]
    public async Task<IActionResult> Adopt(string historyId, CancellationToken ct)
    {
        var (entry, canEdit) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        if (!canEdit) return StatusCode(403, new { error = "لا تملك صلاحية تعديل هذه اللوحة." });
        var contract = ContractOf(entry);
        if (contract is null) return NotFound(new { error = "هذه اللوحة ليست مبنية على نموذج له صفحة بيانات." });
        var org = string.IsNullOrWhiteSpace(entry.EntityId) ? null : (await _entities.FindByIdAsync(entry.EntityId!, ct))?.OrganizationId;
        var (reports, warnings) = await _apply.AutoLinkAsync(entry, contract, null, org, await UserNameAsync(ct), ct);
        var applied = await _apply.ApplyAsync(entry, contract, ct, strict: true);
        return Ok(new { tables = reports.Select(ReportDto), warnings, apply = ApplyDto(applied) });
    }

    internal static object ReportDto(ContractLinkReport r) => new
    {
        key = r.Key, name = r.Name, sourceName = r.SourceName, matched = r.Matched, total = r.Total, missing = r.Missing, rows = r.Rows,
    };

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
        if (source is not null && requested is null) requested = await _apply.SuggestMappingAsync(entry, contract, table, source, ct);
        var (mapping, mapError) = CleanMapping(table, source, requested);
        if (mapError is not null) return BadRequest(new { error = mapError });
        var existing = (await _store.ListForHistoryAsync(historyId, ct)).FirstOrDefault(x => x.TableKey == key && x.TemplateId == contract.Id);
        var org = string.IsNullOrWhiteSpace(entry.EntityId) ? null : (await _entities.FindByIdAsync(entry.EntityId!, ct))?.OrganizationId;
        try
        {
            var t = await _store.SaveAndFillAsync(existing, historyId, entry.EntityId, org, contract.Id, table, source?.Table, source?.Name,
                mapping, await UserNameAsync(ct), ct);
            // قيم المصدر الجديدة تُقابَل بقيم النموذج (البيانات نفسها لا تتغيّر).
            var valueWarning = await _apply.MapValuesAsync(entry, contract, t, ct);
            // كل تغيير في صفحة البيانات يعيد حساب عناصر اللوحة منها فورًا.
            var applied = await _apply.ApplyAsync(entry, contract, ct);
            return Ok(new { key, sourceTable = t.SourceTable, sourceName = t.SourceName, mapping = t.Mapping(), rows = t.Rows, filledAt = t.FilledAt,
                allSources = t.Sources().Select(x => new { sourceTable = x.Table, sourceName = x.Name, mapping = x.Mapping, rows = x.Rows }),
                valueWarning, apply = ApplyDto(applied) });
        }
        catch (System.Data.Common.DbException ex) { return StatusCode(500, new { error = "تعذّر ملء الجدول من المصدر: " + ex.Message }); }
    }

    /// <summary>ربط أعمدة العقد بأعمدة مصدر بعد التحقق: العمود موجود في المصدر ونوعه يصلح.</summary>
    private static (Dictionary<string, string?> Mapping, string? Error) CleanMapping(TemplateDataTable table, ContractSourceTable? source, Dictionary<string, string?>? requested)
    {
        var mapping = new Dictionary<string, string?>();
        foreach (var col in table.Columns)
        {
            string? v = null;
            if (source is not null && requested is not null && requested.TryGetValue(col.Name, out var want) && !string.IsNullOrWhiteSpace(want))
            {
                var sc = source.Columns.FirstOrDefault(c => string.Equals(c.Name, want, StringComparison.OrdinalIgnoreCase));
                if (sc is null) return (mapping, $"العمود «{want}» غير موجود في «{source.Name}».");
                if (!ContractMatcher.Compatible(col.Type, sc.Kind))
                    return (mapping, $"العمود «{sc.Name}» نصّي ولا يصلح للعمود الرقمي «{col.Name}».");
                v = sc.Name;
            }
            mapping[col.Name] = v;
        }
        return (mapping, null);
    }

    // ---- أكثر من مصدر لجدول واحد: صفوف الملفات تجتمع تحت بعضها، ولكل ملف ربط أعمدته ----

    /// <summary>يضيف ملفًا مصدرًا آخر لجدول العقد (بربط مقترح إن لم يُرسل) ويعيد الملء من كل المصادر.</summary>
    [HttpPost("tables/{key}/sources")]
    public Task<IActionResult> AddSource(string historyId, string key, [FromBody] DashboardContractMapRequest request, CancellationToken ct) =>
        EditSourcesAsync(historyId, key, ct, async (entry, contract, table, list, candidates) =>
        {
            var source = candidates.FirstOrDefault(c => string.Equals(c.Table, request?.SourceTable, StringComparison.OrdinalIgnoreCase));
            if (source is null) return "جدول المصدر غير متاح لهذه اللوحة.";
            if (list.Any(x => string.Equals(x.Table, source.Table, StringComparison.OrdinalIgnoreCase))) return $"«{source.Name}» مضاف مصدرًا لهذا الجدول بالفعل.";
            if (list.Count >= MaxSourcesPerTable) return $"الحد الأقصى {MaxSourcesPerTable} مصادر للجدول الواحد.";
            Dictionary<string, string?>? requested = request.Mapping;
            if (requested is null)
            {
                // الملفات المضافة سلفًا مرجع: قيم أعمدتها المربوطة تدل على المقابل في الملف الجديد.
                var refs = list.Select(x => (Src: candidates.FirstOrDefault(c => string.Equals(c.Table, x.Table, StringComparison.OrdinalIgnoreCase)), x.Mapping))
                    .Where(x => x.Src is not null).Select(x => (x.Src!, x.Mapping)).ToList();
                requested = refs.Count > 0
                    ? await _apply.SuggestExtraMappingAsync(entry, contract, table, source, refs, ct)
                    : await _apply.SuggestMappingAsync(entry, contract, table, source, ct);
            }
            var (mapping, err) = CleanMapping(table, source, requested);
            if (err is not null) return err;
            list.Add(new ContractTableSource(source.Table, source.Name, mapping));
            return null;
        });

    /// <summary>يعدّل ربط أعمدة مصدر بعينه (بترتيبه بين مصادر الجدول، 0 = الأول) ويعيد الملء.</summary>
    [HttpPut("tables/{key}/sources/{index:int}")]
    public Task<IActionResult> UpdateSource(string historyId, string key, int index, [FromBody] DashboardContractMapRequest request, CancellationToken ct) =>
        EditSourcesAsync(historyId, key, ct, (entry, contract, table, list, candidates) =>
        {
            if (index < 0 || index >= list.Count) return Task.FromResult<string?>("المصدر غير موجود.");
            var source = candidates.FirstOrDefault(c => string.Equals(c.Table, list[index].Table, StringComparison.OrdinalIgnoreCase));
            if (source is null) return Task.FromResult<string?>("الملف لم يعد ضمن مصادر صاحب اللوحة.");
            var (mapping, err) = CleanMapping(table, source, request?.Mapping ?? new());
            if (err is not null) return Task.FromResult<string?>(err);
            list[index] = list[index] with { Mapping = mapping };
            return Task.FromResult<string?>(null);
        });

    /// <summary>يحذف مصدرًا من مصادر الجدول (حذف الأول يجعل التالي أولًا؛ حذف الأخير يترك الجدول بلا مصدر).</summary>
    [HttpDelete("tables/{key}/sources/{index:int}")]
    public Task<IActionResult> RemoveSource(string historyId, string key, int index, CancellationToken ct) =>
        EditSourcesAsync(historyId, key, ct, (entry, contract, table, list, candidates) =>
        {
            if (index < 0 || index >= list.Count) return Task.FromResult<string?>("المصدر غير موجود.");
            list.RemoveAt(index);
            return Task.FromResult<string?>(null);
        });

    internal const int MaxSourcesPerTable = 10;

    private async Task<IActionResult> EditSourcesAsync(string historyId, string key, CancellationToken ct,
        Func<DashboardHistoryEntry, TemplateDataContract, TemplateDataTable, List<ContractTableSource>, IReadOnlyList<ContractSourceTable>, Task<string?>> edit)
    {
        var (entry, canEdit) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        if (!canEdit) return StatusCode(403, new { error = "لا تملك صلاحية تعديل بيانات هذه اللوحة." });
        var contract = ContractOf(entry);
        var table = contract?.Tables.FirstOrDefault(t => t.Key == key);
        if (contract is null || table is null) return NotFound(new { error = "الجدول غير موجود في صفحة بيانات النموذج." });
        var existing = (await _store.ListForHistoryAsync(historyId, ct)).FirstOrDefault(x => x.TableKey == key && x.TemplateId == contract.Id);
        var list = existing?.Sources() ?? new List<ContractTableSource>();
        var candidates = await _service.CandidateTablesAsync(entry, ct);
        if (await edit(entry, contract, table, list, candidates) is { } error) return BadRequest(new { error });
        var org = string.IsNullOrWhiteSpace(entry.EntityId) ? null : (await _entities.FindByIdAsync(entry.EntityId!, ct))?.OrganizationId;
        try
        {
            var first = list.FirstOrDefault();
            var t = await _store.SaveAndFillAsync(existing, historyId, entry.EntityId, org, contract.Id, table, first?.Table, first?.Name,
                first?.Mapping ?? new(), await UserNameAsync(ct), ct, list.Skip(1).ToList());
            var valueWarning = await _apply.MapValuesAsync(entry, contract, t, ct);
            var applied = await _apply.ApplyAsync(entry, contract, ct);
            return Ok(new { key, sourceTable = t.SourceTable, sourceName = t.SourceName, mapping = t.Mapping(), rows = t.Rows, filledAt = t.FilledAt,
                allSources = t.Sources().Select(x => new { sourceTable = x.Table, sourceName = x.Name, mapping = x.Mapping, rows = x.Rows }),
                valueWarning, apply = ApplyDto(applied) });
        }
        catch (System.Data.Common.DbException ex) { return StatusCode(500, new { error = "تعذّر ملء الجدول من المصادر: " + ex.Message }); }
    }

    /// <summary>يعيد ملء جدول العقد من مصدره بالربط المحفوظ (بعد تغيّر بيانات المصدر).</summary>
    [HttpPost("tables/{key}/refill")]
    public async Task<IActionResult> Refill(string historyId, string key, CancellationToken ct)
    {
        var (entry, _) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        var saved = (await _store.ListForHistoryAsync(historyId, ct)).FirstOrDefault(x => x.TableKey == key);
        if (saved is null) return NotFound(new { error = "الجدول لم يُربط بمصدر بعد." });
        if (saved.IsManual) return BadRequest(new { error = "هذا الجدول مكتوب يدويًا — لا مصدر يُعاد الملء منه." });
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
        return Ok(new { total = saved.Rows, rows, mode = saved.Mode });
    }

    // ---- الكتابة اليدوية ورفع Excel (الخطوة 4) ----

    private const long MaxUploadBytes = 30L * 1024 * 1024;

    /// <summary>جدول العقد المحفوظ للتعديل اليدوي، أو خطأ جاهز.</summary>
    private async Task<(DashboardHistoryEntry? Entry, TemplateDataContract? Contract, TemplateDataTable? Table, DashboardContractTable? Saved, IActionResult? Error)>
        ManualAsync(string historyId, string key, bool requireManual, CancellationToken ct)
    {
        var acc = await AccessFullAsync(historyId, ct);
        var entry = acc.Entry;
        if (entry is null) return (null, null, null, null, NotFound(new { error = "غير موجود" }));
        if (!acc.CanEnter) return (null, null, null, null, StatusCode(403, new { error = "لا تملك صلاحية تعديل بيانات هذه اللوحة." }));
        var contract = ContractOf(entry);
        var table = contract?.Tables.FirstOrDefault(t => t.Key == key);
        if (contract is null || table is null) return (null, null, null, null, NotFound(new { error = "الجدول غير موجود في صفحة بيانات النموذج." }));
        var saved = (await _store.ListForHistoryAsync(historyId, ct)).FirstOrDefault(x => x.TableKey == key && x.TemplateId == contract.Id);
        if (requireManual && (saved is null || !saved.IsManual))
            return (null, null, null, null, BadRequest(new { error = "حوّل الجدول إلى «اكتب البيانات بنفسك» أولًا." }));
        return (entry, contract, table, saved, null);
    }

    /// <summary>يحوّل جدول العقد إلى الكتابة اليدوية (تبقى صفوفه الحالية)، ثم يعيد حساب العناصر.</summary>
    [HttpPut("tables/{key}/manual")]
    public async Task<IActionResult> SetManual(string historyId, string key, CancellationToken ct)
    {
        var (entry, contract, table, saved, error) = await ManualAsync(historyId, key, false, ct);
        if (error is not null) return error;
        var org = string.IsNullOrWhiteSpace(entry!.EntityId) ? null : (await _entities.FindByIdAsync(entry.EntityId!, ct))?.OrganizationId;
        var t = await _store.SetManualAsync(saved, historyId, entry.EntityId, org, contract!.Id, table!, await UserNameAsync(ct), ct);
        var applied = await _apply.ApplyAsync(entry, contract, ct);
        return Ok(new { key, mode = t.Mode, rows = t.Rows, apply = ApplyDto(applied) });
    }

    public class RowRequest
    {
        [JsonPropertyName("values")] public Dictionary<string, string?>? Values { get; set; }
    }

    [HttpPost("tables/{key}/rows")]
    public async Task<IActionResult> AddRow(string historyId, string key, [FromBody] RowRequest? request, CancellationToken ct)
    {
        var (_, _, table, saved, error) = await ManualAsync(historyId, key, true, ct);
        if (error is not null) return error;
        if (saved!.Rows >= DashboardDataStore.MaxRows) return BadRequest(new { error = "بلغ الجدول الحد الأقصى للصفوف." });
        var row = DashboardContractStore.ConvertRow(table!, request?.Values ?? new(), out var bad);
        if (bad is not null) return BadRequest(new { error = bad });
        await _store.InsertRowsAsync(saved, table!, new[] { row }, false, await UserNameAsync(ct), ct);
        return Ok(new { rows = saved.Rows });
    }

    [HttpPut("tables/{key}/rows/{rid:long}")]
    public async Task<IActionResult> UpdateRow(string historyId, string key, long rid, [FromBody] RowRequest? request, CancellationToken ct)
    {
        var (_, _, table, saved, error) = await ManualAsync(historyId, key, true, ct);
        if (error is not null) return error;
        var input = request?.Values ?? new();
        var row = DashboardContractStore.ConvertRow(table!, input, out var bad);
        if (bad is not null) return BadRequest(new { error = bad });
        foreach (var k in input.Keys) if (!row.ContainsKey(k) && table!.Columns.Any(c => c.Name == k)) row[k] = null;
        if (!await _store.UpdateRowAsync(saved!, table!, rid, row, await UserNameAsync(ct), ct)) return NotFound(new { error = "الصف غير موجود." });
        return Ok(new { ok = true });
    }

    [HttpDelete("tables/{key}/rows/{rid:long}")]
    public async Task<IActionResult> DeleteRow(string historyId, string key, long rid, CancellationToken ct)
    {
        var (_, _, _, saved, error) = await ManualAsync(historyId, key, true, ct);
        if (error is not null) return error;
        if (!await _store.DeleteRowAsync(saved!, rid, await UserNameAsync(ct), ct)) return NotFound(new { error = "الصف غير موجود." });
        return Ok(new { rows = saved!.Rows });
    }

    /// <summary>ملف Excel بأعمدة جدول العقد: فارغ للتعبئة أو بالصفوف الحالية.</summary>
    [HttpGet("tables/{key}/export.xlsx")]
    public async Task<IActionResult> Export(string historyId, string key, [FromQuery] bool empty = false, CancellationToken ct = default)
    {
        var (entry, _) = await AccessAsync(historyId, ct);
        if (entry is null) return NotFound(new { error = "غير موجود" });
        var contract = ContractOf(entry);
        var table = contract?.Tables.FirstOrDefault(t => t.Key == key);
        if (contract is null || table is null) return NotFound(new { error = "الجدول غير موجود" });
        var saved = (await _store.ListForHistoryAsync(historyId, ct)).FirstOrDefault(x => x.TableKey == key && x.TemplateId == contract.Id);
        using var workbook = new XLWorkbook();
        var sheet = workbook.Worksheets.Add("البيانات");
        sheet.RightToLeft = true;
        for (var i = 0; i < table.Columns.Count; i++)
        {
            var cell = sheet.Cell(1, i + 1);
            cell.Value = table.Columns[i].Name;
            var col = table.Columns[i];
            var hint = col.Type == "number" ? "رقم" : col.Type == "date" ? "تاريخ (2026-03-31)" : "نص";
            if (col.Values is { Count: > 0 }) hint += " — القيم: " + string.Join("، ", col.Values);
            if (!string.IsNullOrWhiteSpace(col.Note)) hint += "\n" + col.Note;
            cell.CreateComment().AddText(hint);
        }
        sheet.Row(1).Style.Font.Bold = true;
        sheet.SheetView.FreezeRows(1);
        if (!empty && saved is not null)
        {
            var rows = await _store.AllValuesAsync(saved, table, ct);
            for (var r = 0; r < rows.Count; r++)
                for (var i = 0; i < table.Columns.Count; i++)
                {
                    var cell = sheet.Cell(r + 2, i + 1);
                    switch (rows[r][i])
                    {
                        case null: break;
                        case DateTime dt: cell.Value = dt; cell.Style.DateFormat.Format = "yyyy-mm-dd"; break;
                        case double or float or decimal or long or int: cell.Value = System.Convert.ToDouble(rows[r][i]); break;
                        default: cell.Value = rows[r][i]!.ToString(); break;
                    }
                }
        }
        for (var i = 0; i < table.Columns.Count; i++) sheet.Column(i + 1).Width = Math.Clamp(table.Columns[i].Name.Length + 6, 12, 40);
        using var ms = new MemoryStream();
        workbook.SaveAs(ms);
        var safe = string.Concat(table.Name.Where(ch => !Path.GetInvalidFileNameChars().Contains(ch))).Trim();
        if (safe.Length == 0) safe = "data";
        return File(ms.ToArray(), "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", (empty ? "نموذج - " : "") + safe + ".xlsx");
    }

    /// <summary>
    /// رفع ملف Excel/CSV إلى جدول مكتوب يدويًا: الأعمدة تُطابَق بأسماء أعمدة العقد (بعد التوحيد)، والقيم تُحوَّل إلى أنواعها،
    /// ثم إضافة الصفوف أو استبدال كل الصفوف بها، ثم إعادة حساب العناصر.
    /// </summary>
    [HttpPost("tables/{key}/upload")]
    [RequestSizeLimit(MaxUploadBytes)]
    public async Task<IActionResult> Upload(string historyId, string key, IFormFile? file, [FromQuery] string? mode, CancellationToken ct)
    {
        var (entry, contract, table, saved, error) = await ManualAsync(historyId, key, true, ct);
        if (error is not null) return error;
        if (file is null || file.Length == 0) return BadRequest(new { error = "اختر ملفًا." });
        var ext = Path.GetExtension(file.FileName).ToLowerInvariant();
        if (ext is not (".xlsx" or ".csv" or ".xls")) return BadRequest(new { error = "الصيغ المقبولة: ‎.xlsx أو ‎.csv" });
        DataTable data;
        try
        {
            await using var stream = file.OpenReadStream();
            var pending = await _parser.ParseAsync(file.FileName, stream, null, null, ct);
            if (!_parser.TryTake(pending.Token, out var parsed) || parsed.Table is null || parsed.Table.Columns.Count == 0)
                return BadRequest(new { error = "تعذّرت قراءة جدول من هذا الملف." });
            data = parsed.Table;
        }
        catch (Exception ex) when (ex is not OperationCanceledException) { return BadRequest(new { error = "تعذّرت قراءة الملف: " + ex.Message }); }

        var byNorm = data.Columns.Cast<DataColumn>().GroupBy(c => DashboardDataSql.NormalizeHeader(c.ColumnName)).ToDictionary(g => g.Key, g => g.First().ColumnName);
        var map = table!.Columns.Select(c => (Col: c, Header: byNorm.TryGetValue(DashboardDataSql.NormalizeHeader(c.Name), out var h) ? h : null))
            .Where(x => x.Header is not null).ToList();
        if (map.Count == 0)
            return BadRequest(new { error = "لا يطابق أي عمود في الملف أعمدة الجدول — نزّل «نموذج Excel» واملأه بالعناوين نفسها." });
        var replace = string.Equals(mode, "replace", StringComparison.OrdinalIgnoreCase);
        var after = (replace ? 0 : saved!.Rows) + data.Rows.Count;
        if (after > DashboardDataStore.MaxRows) return BadRequest(new { error = $"سيتجاوز الجدول الحد الأقصى ({DashboardDataStore.MaxRows:N0} صف)." });

        var rows = new List<Dictionary<string, object?>>(data.Rows.Count);
        var rejected = 0; string? firstRejected = null;
        foreach (DataRow dr in data.Rows)
        {
            var input = map.ToDictionary(m => m.Col.Name, m => dr[m.Header!] is DBNull ? null : DashboardDataSql.Format(dr[m.Header!]));
            var row = DashboardContractStore.ConvertRow(table, input, out var bad);
            if (bad is not null) { rejected++; firstRejected ??= bad; }
            if (row.Values.Any(v => v is not null)) rows.Add(row);
        }
        if (rows.Count == 0) return BadRequest(new { error = "لا توجد صفوف صالحة في الملف." + (firstRejected is null ? "" : " أول قيمة مرفوضة: " + firstRejected) });
        var n = await _store.InsertRowsAsync(saved!, table, rows, replace, await UserNameAsync(ct), ct);
        var applied = await _apply.ApplyAsync(entry!, contract!, ct);
        return Ok(new
        {
            mode = replace ? "replace" : "append", added = n, total = saved!.Rows, rejected, firstRejected,
            matched = map.Select(m => m.Col.Name), unmatched = table.Columns.Where(c => map.All(m => m.Col.Name != c.Name)).Select(c => c.Name),
            apply = ApplyDto(applied),
        });
    }
}
