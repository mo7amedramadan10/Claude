using System.Collections.Concurrent;
using System.Data;
using System.Security.Claims;
using System.Text.Json;
using System.Text.Json.Serialization;
using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.History;
using ChatToDashboard.Api.Llm;
using ChatToDashboard.Api.Repository;
using ChatToDashboard.Api.Sources;
using ChatToDashboard.Api.Users;
using ClosedXML.Excel;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

public class DashboardDataValuesRequest
{
    [JsonPropertyName("values")] public Dictionary<string, string?>? Values { get; set; }
}

public class DashboardDataRevertRequest
{
    /// <summary>العمود المطلوب إرجاعه؛ فارغ = كل خلايا الصف المعدَّلة.</summary>
    [JsonPropertyName("column")] public string? Column { get; set; }
}

public class DashboardDataPullRequest
{
    /// <summary>جدول واحد؛ فارغ = كل جداول اللوحة.</summary>
    [JsonPropertyName("tableId")] public string? TableId { get; set; }
    /// <summary>موافقة صريحة على سحب سيمحو تعديلات يدوية (جدول بلا مفتاح صف).</summary>
    [JsonPropertyName("force")] public bool Force { get; set; }
}

public class DashboardDataKeyRequest
{
    [JsonPropertyName("column")] public string? Column { get; set; }
}

public class DashboardDataResolveRequest
{
    /// <summary>العمود المتعارض؛ فارغ = صف حُذف من المصدر.</summary>
    [JsonPropertyName("column")] public string? Column { get; set; }
    /// <summary>source = خذ ما في المصدر، mine = أبقِ ما عندي.</summary>
    [JsonPropertyName("take")] public string? Take { get; set; }
}

public class DashboardDataAutoPushRequest
{
    [JsonPropertyName("on")] public bool On { get; set; }
}

public class DashboardDataUploadApplyRequest
{
    /// <summary>عمود جدول اللوحة ← عمود الملف المرفوع.</summary>
    [JsonPropertyName("mapping")] public Dictionary<string, string?>? Mapping { get; set; }
    /// <summary>append = إضافة، replace = استبدال كل الصفوف.</summary>
    [JsonPropertyName("mode")] public string? Mode { get; set; }
}

/// <summary>
/// «بيانات اللوحة» (المرحلة 1): لكل لوحة متابعة نسخة بياناتها الخاصة — تُعرض بمصدر كل صف وحالته، وتُعدَّل وتُملأ من
/// Excel بلا مساس بالمصدر. انظر docs/plans/dashboard-data.md.
/// </summary>
[ApiController]
[Authorize]
[Route("api/dashboard-data/{historyId}")]
public class DashboardDataController : ControllerBase
{
    private const int MaxUploadBytes = 30 * 1024 * 1024;
    private static readonly ConcurrentDictionary<string, (DateTime At, string User, string FileName, DataTable Table)> Pending = new();

    private readonly DashboardDataStore _store;
    private readonly DashboardDataService _service;
    private readonly HistoryStore _history;
    private readonly UserStore _users;
    private readonly UploadParser _parser;
    private readonly AnalyticsTools _tools;
    private readonly PermissionsService _permissions;

    public DashboardDataController(DashboardDataStore store, DashboardDataService service, HistoryStore history, UserStore users,
        UploadParser parser, AnalyticsTools tools, PermissionsService permissions)
    {
        _store = store; _service = service; _history = history; _users = users; _parser = parser; _tools = tools; _permissions = permissions;
    }

    private string UserId => User.FindFirstValue(ClaimTypes.NameIdentifier)!;
    private bool IsAdmin => User.IsInRole(UserRoles.Admin);

    private sealed record Access(DashboardHistoryEntry Entry, bool CanView, bool CanEdit, bool CanCopy, bool CanSeeSummary);

    private async Task<Access?> AccessAsync(string historyId, CancellationToken ct)
    {
        var entry = await _history.GetByIdAsync(historyId, ct);
        if (entry is null) return null;
        var role = await _history.ResolveRoleAsync(UserId, entry, ct);
        var creator = entry.UserId == UserId;
        var owner = role == "owner" || (!entry.IsActive && creator);
        var editor = role == DashboardRoles.Editor;
        var any = IsAdmin || owner || editor || role is not null || creator;
        if (!any) return null;
        var manage = IsAdmin || owner || editor;
        return new Access(entry, manage, manage, IsAdmin || owner, true);
    }

    private async Task<string> UserNameAsync(CancellationToken ct)
    {
        var u = await _users.FindByIdAsync(UserId, ct);
        return string.IsNullOrWhiteSpace(u?.DisplayName) ? u?.Username ?? "" : u!.DisplayName;
    }

    private async Task<(Access? Access, DashboardDataTable? Table, IActionResult? Error)> TableAsync(string historyId, string tableId, bool edit, CancellationToken ct)
    {
        var access = await AccessAsync(historyId, ct);
        if (access is null || !access.CanView) return (null, null, NotFound(new { error = "غير موجود" }));
        if (edit && !access.CanEdit) return (null, null, StatusCode(403, new { error = "لا تملك صلاحية تعديل بيانات هذه اللوحة." }));
        var table = await _store.GetAsync(tableId, ct);
        if (table is null || table.HistoryId != historyId) return (null, null, NotFound(new { error = "الجدول غير موجود" }));
        return (access, table, null);
    }

    private static object ColumnDto(DashboardDataColumn c) => new { name = c.Name, kind = c.Kind };

    private async Task<object> TableDtoAsync(DashboardDataTable t, CancellationToken ct)
    {
        var columns = await _store.ColumnsAsync(t, ct);
        var counts = await _store.CountsAsync(t, ct);
        var changed = await _store.SourceChangedAsync(t, ct);
        var last = DashboardDataStore.ParseReport(t.LastPullJson);
        return new
        {
            id = t.Id, name = t.SourceName, sourceTable = t.SourceTable, table = _store.DisplayName(t), copiedAt = t.CreatedAt, updatedAt = t.UpdatedAt,
            columns = columns.Select(ColumnDto), rows = counts.Total, modified = counts.Modified, added = counts.Added, deleted = counts.Deleted, edits = counts.Edits,
            conflicts = counts.Conflicts, keyColumn = t.KeyColumn, pulledAt = t.PulledAt, sourceChanged = changed == true, sourceMissing = changed is null,
            goneColumns = DashboardDataStore.ParseList(t.GoneColumnsJson), lastPull = last is null ? null : DashboardDataService.ReportDto(last),
        };
    }

    /// <summary>نظرة عامة: جداول بيانات اللوحة (إن نُسخت) وجداول المصادر التي ما زالت تُقرأ مباشرة.</summary>
    [HttpGet]
    public async Task<IActionResult> Overview(string historyId, CancellationToken ct)
    {
        var access = await AccessAsync(historyId, ct);
        if (access is null || !access.CanView) return NotFound(new { error = "غير موجود" });
        if (!string.IsNullOrWhiteSpace(access.Entry.RenderKind))
            return BadRequest(new { error = "اللوحات التفاعلية تقرأ بياناتها من جداول المصادر مباشرة، ولا تدعم بيانات خاصة باللوحة بعد." });
        var tables = new List<object>();
        foreach (var t in await _store.ListForHistoryAsync(historyId, ct)) tables.Add(await TableDtoAsync(t, ct));
        var sources = await _service.SourceTablesAsync(access.Entry, ct);
        return Ok(new
        {
            copied = tables.Count > 0, canEdit = access.CanEdit, canCopy = access.CanCopy, maxRows = DashboardDataStore.MaxRows, tables,
            sources = sources.Select(s => new { table = s.Table, name = s.Name, rows = s.Rows, columns = s.Columns, tooBig = s.Rows > DashboardDataStore.MaxRows }),
        });
    }

    /// <summary>ملخص خفيف لشارة اللوحة: هل لها بيانات خاصة وكم تعديلًا يدويًا فيها وعلى أي جداول.</summary>
    [HttpGet("summary")]
    public async Task<IActionResult> Summary(string historyId, CancellationToken ct)
    {
        var access = await AccessAsync(historyId, ct);
        if (access is null) return NotFound(new { error = "غير موجود" });
        return Ok(await SummaryOfAsync(_store, historyId, ct, HttpContext.RequestServices.GetService<DashboardContractStore>()));
    }

    internal static async Task<object> SummaryOfAsync(DashboardDataStore store, string historyId, CancellationToken ct,
        DashboardContractStore? contract = null)
    {
        long edits = 0, conflicts = 0; var edited = new List<string>(); var all = new List<string>(); var labels = new Dictionary<string, string>();
        var changed = new List<string>();
        var tables = await store.ListForHistoryAsync(historyId, ct);
        foreach (var t in tables)
        {
            var c = await store.CountsAsync(t, ct);
            all.Add(store.DisplayName(t)); labels[store.DisplayName(t)] = t.SourceName;
            if (c.Edits > 0) { edits += c.Edits; edited.Add(store.DisplayName(t)); }
            conflicts += c.Conflicts;
            if (await store.SourceChangedAsync(t, ct) == true) changed.Add(t.SourceName);
        }
        // جداول صفحة بيانات النموذج تُعرض باسم مصدرها في سطر المصادر (لا «dct_…»).
        if (contract is not null)
            foreach (var t in await contract.ListForHistoryAsync(historyId, ct))
                if (t.SourceNames is not null) labels[contract.DisplayName(t)] = t.SourceNames;
                else if (t.IsManual) labels[contract.DisplayName(t)] = "بيانات مكتوبة في اللوحة";
        return new { copied = tables.Count > 0, edits, editedTables = edited, tables = all, labels, conflicts, sourceChanged = changed.Count > 0, changedSources = changed };
    }

    /// <summary>عيّنة من جدول مصدر لم يُنسخ بعد (للعرض فقط)، بصلاحية صاحب بيانات اللوحة.</summary>
    [HttpGet("source-rows")]
    public async Task<IActionResult> SourceRows(string historyId, [FromQuery] string table, CancellationToken ct)
    {
        var access = await AccessAsync(historyId, ct);
        if (access is null || !access.CanView) return NotFound(new { error = "غير موجود" });
        var source = (await _service.SourceTablesAsync(access.Entry, ct)).FirstOrDefault(s => string.Equals(s.Table, table, StringComparison.OrdinalIgnoreCase));
        if (source is null) return NotFound(new { error = "الجدول غير موجود" });
        var owner = await _service.DataOwnerAsync(access.Entry, ct);
        if (owner is null) return Conflict(new { error = "تعذّر العثور على صاحب بيانات اللوحة." });
        var selection = await _permissions.GetEffectiveSelectionAsync(owner, SourceSelection.AllEnabled(), ct);
        if (!string.IsNullOrWhiteSpace(access.Entry.EntityId)) selection.EntityId = access.Entry.EntityId;
        var context = await _tools.DescribeSourcesAsync(selection, ct);
        var parts = source.Table.Split('.', 2);
        var sql = $"SELECT TOP 50 * FROM [{parts[0].Replace("]", "]]")}].[{parts[^1].Replace("]", "]]")}]";
        var (res, isError) = await _tools.RunReadOnlyQueryAsync(sql, context, ct);
        if (isError) return StatusCode(502, new { error = res });
        using var doc = JsonDocument.Parse(res);
        var rows = doc.RootElement.TryGetProperty("rows", out var r) ? r.Clone() : default;
        return Ok(new { name = source.Name, total = source.Rows, rows });
    }

    /// <summary>ينسخ بيانات المصادر إلى اللوحة ويوجّه عناصرها إلى النسخة. المصدر لا يتغيّر.</summary>
    [HttpPost("copy")]
    public async Task<IActionResult> Copy(string historyId, CancellationToken ct)
    {
        var access = await AccessAsync(historyId, ct);
        if (access is null || !access.CanView) return NotFound(new { error = "غير موجود" });
        if (!access.CanCopy) return StatusCode(403, new { error = "نسخ البيانات إلى اللوحة لمالكها فقط." });
        if (!string.IsNullOrWhiteSpace(access.Entry.RenderKind)) return BadRequest(new { error = "اللوحات التفاعلية لا تدعم بيانات خاصة باللوحة بعد." });
        try
        {
            var outcome = await _service.CopyAsync(access.Entry, UserId, ct);
            if (outcome.Tables.Count == 0)
                return BadRequest(new { error = "لا توجد جداول بيانات تعتمد عليها هذه اللوحة يمكن نسخها (عناصرها بلا استعلامات على ملفاتك)." });
            return Ok(new
            {
                copied = true, retargeted = outcome.Retargeted, warnings = outcome.Warnings,
                widgets = JsonDocument.Parse(outcome.Entry.WidgetsJson).RootElement.Clone(),
                filters = JsonDocument.Parse(string.IsNullOrWhiteSpace(outcome.Entry.FiltersJson) ? "[]" : outcome.Entry.FiltersJson).RootElement.Clone(),
            });
        }
        catch (InvalidOperationException ex) { return BadRequest(new { error = ex.Message }); }
        catch (System.Data.Common.DbException ex) { return StatusCode(500, new { error = "تعذّر نسخ البيانات: " + ex.Message }); }
    }

    [HttpGet("tables/{tableId}/rows")]
    public async Task<IActionResult> Rows(string historyId, string tableId, [FromQuery] int offset = 0, [FromQuery] int limit = 100,
        [FromQuery] string? only = null, [FromQuery] string? q = null, CancellationToken ct = default)
    {
        var (_, table, error) = await TableAsync(historyId, tableId, false, ct);
        if (error is not null) return error;
        var columns = await _store.ColumnsAsync(table!, ct);
        var (rows, matching) = await _store.RowsAsync(table!, columns, offset, limit, only, q, ct);
        var counts = await _store.CountsAsync(table!, ct);
        return Ok(new
        {
            columns = columns.Select(ColumnDto), matching, offset,
            counts = new { total = counts.Total, modified = counts.Modified, added = counts.Added, deleted = counts.Deleted, edits = counts.Edits, conflicts = counts.Conflicts },
            rows = rows.Select(r => new
            {
                id = r.Rid, state = r.Deleted ? "deleted" : r.State switch { 1 => "modified", 2 => "added", _ => "original" },
                source = r.Source, at = r.At, by = r.By, values = r.Values, original = r.Original, conflicts = r.Conflicts, gone = r.Gone,
                edits = r.Edits.ToDictionary(e => e.Key, e => new { by = e.Value.By, at = e.Value.At }),
            }),
        });
    }

    private static (Dictionary<string, object?> Typed, string? Error) Convert(IReadOnlyList<DashboardDataColumn> columns, Dictionary<string, string?>? values)
    {
        var typed = new Dictionary<string, object?>(StringComparer.OrdinalIgnoreCase);
        foreach (var (key, raw) in values ?? new())
        {
            var col = columns.FirstOrDefault(c => string.Equals(c.Name, key, StringComparison.OrdinalIgnoreCase));
            if (col is null) return (typed, $"العمود «{key}» غير موجود في هذا الجدول.");
            if (!DashboardDataSql.TryConvert(raw, col.Kind, out var v, out var err)) return (typed, $"«{col.Name}»: {err}");
            typed[col.Name] = v;
        }
        return (typed, null);
    }

    [HttpPut("tables/{tableId}/rows/{rid:long}")]
    public async Task<IActionResult> UpdateRow(string historyId, string tableId, long rid, [FromBody] DashboardDataValuesRequest request, CancellationToken ct)
    {
        var (_, table, error) = await TableAsync(historyId, tableId, true, ct);
        if (error is not null) return error;
        var columns = await _store.ColumnsAsync(table!, ct);
        var (typed, problem) = Convert(columns, request.Values);
        if (problem is not null) return BadRequest(new { error = problem });
        if (!string.IsNullOrWhiteSpace(table!.KeyColumn) && typed.ContainsKey(table.KeyColumn!))
            return BadRequest(new { error = $"«{table.KeyColumn}» مفتاح الصف الذي يُعرف به عند السحب من المصدر، فلا يُعدَّل. ألغِ المفتاح أولًا إن لزم." });
        if (!await _store.UpdateCellsAsync(table!, columns, rid, typed, await UserNameAsync(ct), ct)) return NotFound(new { error = "الصف غير موجود" });
        return Ok(await OneRowAsync(table!, columns, ct));
    }

    private async Task<object> OneRowAsync(DashboardDataTable table, IReadOnlyList<DashboardDataColumn> columns, CancellationToken ct)
    {
        var c = await _store.CountsAsync(table, ct);
        return new { ok = true, counts = new { total = c.Total, modified = c.Modified, added = c.Added, deleted = c.Deleted, edits = c.Edits, conflicts = c.Conflicts } };
    }

    [HttpPost("tables/{tableId}/rows")]
    public async Task<IActionResult> AddRow(string historyId, string tableId, [FromBody] DashboardDataValuesRequest request, CancellationToken ct)
    {
        var (_, table, error) = await TableAsync(historyId, tableId, true, ct);
        if (error is not null) return error;
        var columns = await _store.ColumnsAsync(table!, ct);
        var (typed, problem) = Convert(columns, request.Values);
        if (problem is not null) return BadRequest(new { error = problem });
        if (typed.Values.All(v => v is null)) return BadRequest(new { error = "اكتب قيمة واحدة على الأقل." });
        var counts = await _store.CountsAsync(table!, ct);
        if (counts.Total >= DashboardDataStore.MaxRows) return BadRequest(new { error = $"بلغ الجدول الحد الأقصى ({DashboardDataStore.MaxRows:N0} صف)." });
        var rid = await _store.AddRowAsync(table!, columns, typed, await UserNameAsync(ct), ct);
        return Ok(new { id = rid });
    }

    [HttpDelete("tables/{tableId}/rows/{rid:long}")]
    public async Task<IActionResult> DeleteRow(string historyId, string tableId, long rid, CancellationToken ct)
    {
        var (_, table, error) = await TableAsync(historyId, tableId, true, ct);
        if (error is not null) return error;
        return await _store.SetDeletedAsync(table!, rid, true, await UserNameAsync(ct), ct) ? Ok(new { ok = true }) : NotFound(new { error = "الصف غير موجود" });
    }

    [HttpPost("tables/{tableId}/rows/{rid:long}/restore")]
    public async Task<IActionResult> RestoreRow(string historyId, string tableId, long rid, CancellationToken ct)
    {
        var (_, table, error) = await TableAsync(historyId, tableId, true, ct);
        if (error is not null) return error;
        return await _store.SetDeletedAsync(table!, rid, false, await UserNameAsync(ct), ct) ? Ok(new { ok = true }) : NotFound(new { error = "الصف غير موجود" });
    }

    /// <summary>يعيد خلية (أو كل خلايا الصف المعدَّلة) إلى قيمتها الأصلية من المصدر.</summary>
    [HttpPost("tables/{tableId}/rows/{rid:long}/revert")]
    public async Task<IActionResult> RevertRow(string historyId, string tableId, long rid, [FromBody] DashboardDataRevertRequest? request, CancellationToken ct)
    {
        var (_, table, error) = await TableAsync(historyId, tableId, true, ct);
        if (error is not null) return error;
        var original = await _store.OriginalAsync(table!, rid, ct);
        if (original is null) return NotFound(new { error = "الصف غير موجود" });
        var columns = await _store.ColumnsAsync(table!, ct);
        var wanted = original.Where(o => string.IsNullOrWhiteSpace(request?.Column) || string.Equals(o.Key, request!.Column, StringComparison.OrdinalIgnoreCase))
            .ToDictionary(o => o.Key, o => o.Value);
        var (typed, problem) = Convert(columns, wanted);
        if (problem is not null) return BadRequest(new { error = problem });
        await _store.UpdateCellsAsync(table!, columns, rid, typed, await UserNameAsync(ct), ct);
        return Ok(new { ok = true });
    }

    // ---- المرحلة 2: السحب من المصدر، مفتاح الصف، التعارضات ----

    /// <summary>يسحب بيانات المصدر إلى بيانات اللوحة بقاعدة الدمج. جدول سيفقد تعديلات يدوية يعيد needsForce بلا تغيير.</summary>
    [HttpPost("pull")]
    public async Task<IActionResult> Pull(string historyId, [FromBody] DashboardDataPullRequest? request, CancellationToken ct)
    {
        var access = await AccessAsync(historyId, ct);
        if (access is null || !access.CanView) return NotFound(new { error = "غير موجود" });
        if (!access.CanEdit) return StatusCode(403, new { error = "لا تملك صلاحية تعديل بيانات هذه اللوحة." });
        var reports = await _service.PullAsync(historyId, request?.TableId, request?.Force == true, ct);
        if (reports.Count == 0) return NotFound(new { error = "لا بيانات خاصة بهذه اللوحة." });
        return Ok(new { reports = reports.Select(DashboardDataService.ReportDto) });
    }

    [HttpGet("tables/{tableId}/key-candidates")]
    public async Task<IActionResult> KeyCandidates(string historyId, string tableId, CancellationToken ct)
    {
        var (_, table, error) = await TableAsync(historyId, tableId, false, ct);
        if (error is not null) return error;
        var (candidates, suggested) = await _store.KeyCandidatesAsync(table!, ct);
        return Ok(new { current = table!.KeyColumn, candidates, suggested });
    }

    [HttpPut("tables/{tableId}/key")]
    public async Task<IActionResult> SetKey(string historyId, string tableId, [FromBody] DashboardDataKeyRequest? request, CancellationToken ct)
    {
        var (_, table, error) = await TableAsync(historyId, tableId, true, ct);
        if (error is not null) return error;
        var problem = await _store.SetKeyAsync(table!, request?.Column, ct);
        return problem is null ? Ok(new { keyColumn = table!.KeyColumn }) : BadRequest(new { error = problem });
    }

    /// <summary>يحسم تعارض خلية (قيمة المصدر أو تعديلي)، أو صفًّا معدَّلًا حُذف من المصدر (احذفه أو أبقِه صفًّا يدويًّا).</summary>
    [HttpPost("tables/{tableId}/rows/{rid:long}/resolve")]
    public async Task<IActionResult> Resolve(string historyId, string tableId, long rid, [FromBody] DashboardDataResolveRequest? request, CancellationToken ct)
    {
        var (_, table, error) = await TableAsync(historyId, tableId, true, ct);
        if (error is not null) return error;
        var take = request?.Take?.Trim().ToLowerInvariant();
        if (take is not ("source" or "mine")) return BadRequest(new { error = "اختر: قيمة المصدر أو تعديلك." });
        var name = await UserNameAsync(ct);
        var ok = string.IsNullOrWhiteSpace(request!.Column)
            ? await _store.ResolveGoneAsync(table!, rid, take == "mine", name, ct)
            : await _store.ResolveCellAsync(table!, await _store.ColumnsAsync(table!, ct), rid, request.Column!, take == "source", name, ct);
        if (!ok) return NotFound(new { error = "لا تعارض على هذا الصف." });
        var columns = await _store.ColumnsAsync(table!, ct);
        return Ok(await OneRowAsync(table!, columns, ct));
    }

    // ---- Excel ----

    /// <summary>ملف Excel بأعمدة الجدول: فارغ للتعبئة (empty=true) أو بالبيانات الحالية بعد التعديلات.</summary>
    [HttpGet("tables/{tableId}/export.xlsx")]
    public async Task<IActionResult> Export(string historyId, string tableId, [FromQuery] bool empty = false, CancellationToken ct = default)
    {
        var (_, table, error) = await TableAsync(historyId, tableId, false, ct);
        if (error is not null) return error;
        var columns = await _store.ColumnsAsync(table!, ct);
        using var workbook = new XLWorkbook();
        var sheet = workbook.Worksheets.Add("البيانات");
        sheet.RightToLeft = true;
        for (var i = 0; i < columns.Count; i++) sheet.Cell(1, i + 1).Value = columns[i].Name;
        sheet.Row(1).Style.Font.Bold = true;
        sheet.SheetView.FreezeRows(1);
        if (!empty)
        {
            var rows = await _store.AllValuesAsync(table!, columns, ct);
            for (var r = 0; r < rows.Count; r++)
                for (var i = 0; i < columns.Count; i++)
                {
                    var cell = sheet.Cell(r + 2, i + 1);
                    switch (rows[r][i])
                    {
                        case null: break;
                        case DateTime dt: cell.Value = dt; cell.Style.DateFormat.Format = dt.TimeOfDay == TimeSpan.Zero ? "yyyy-mm-dd" : "yyyy-mm-dd hh:mm"; break;
                        case bool b: cell.Value = b; break;
                        case long or int or short or byte: cell.Value = System.Convert.ToInt64(rows[r][i]); break;
                        case decimal or double or float: cell.Value = System.Convert.ToDouble(rows[r][i]); break;
                        default: cell.Value = rows[r][i]!.ToString(); break;
                    }
                }
        }
        for (var i = 0; i < columns.Count; i++) sheet.Column(i + 1).Width = Math.Clamp(columns[i].Name.Length + 6, 12, 40);
        using var ms = new MemoryStream();
        workbook.SaveAs(ms);
        var safe = string.Concat(table!.SourceName.Where(ch => !Path.GetInvalidFileNameChars().Contains(ch))).Trim();
        if (safe.Length == 0) safe = "data";
        safe = Path.GetFileNameWithoutExtension(safe);
        return File(ms.ToArray(), "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", (empty ? "نموذج - " : "") + safe + ".xlsx");
    }

    private static void SweepPending()
    {
        foreach (var kv in Pending.Where(kv => kv.Value.At < DateTime.UtcNow.AddMinutes(-30)).ToList()) Pending.TryRemove(kv.Key, out _);
    }

    /// <summary>رفع ملف Excel/CSV لملء الجدول: يقرأ الملف ويقترح مطابقة أعمدته بأعمدة الجدول، بلا تغيير أي شيء.</summary>
    [HttpPost("tables/{tableId}/upload")]
    [RequestSizeLimit(MaxUploadBytes)]
    public async Task<IActionResult> Upload(string historyId, string tableId, IFormFile? file, CancellationToken ct)
    {
        var (_, table, error) = await TableAsync(historyId, tableId, true, ct);
        if (error is not null) return error;
        if (file is null || file.Length == 0) return BadRequest(new { error = "اختر ملفًا." });
        var ext = Path.GetExtension(file.FileName).ToLowerInvariant();
        if (ext is not (".xlsx" or ".csv" or ".xls")) return BadRequest(new { error = "الصيغ المقبولة: ‎.xlsx أو ‎.csv" });
        if (file.Length > MaxUploadBytes) return BadRequest(new { error = "حجم الملف أكبر من 30MB." });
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

        var columns = await _store.ColumnsAsync(table!, ct);
        var headers = data.Columns.Cast<DataColumn>().Select(c => c.ColumnName).ToList();
        var byNorm = headers.GroupBy(DashboardDataSql.NormalizeHeader).ToDictionary(g => g.Key, g => g.First());
        var mapping = columns.ToDictionary(c => c.Name, c => byNorm.TryGetValue(DashboardDataSql.NormalizeHeader(c.Name), out var h) ? h : null);
        SweepPending();
        var token = Guid.NewGuid().ToString("N");
        Pending[token] = (DateTime.UtcNow, UserId, file.FileName, data);
        var sample = data.Rows.Cast<DataRow>().Take(3).Select(r => headers.ToDictionary(h => h, h => r[h] is DBNull ? null : DashboardDataSql.Format(r[h]))).ToList();
        return Ok(new { token, fileName = file.FileName, rows = data.Rows.Count, headers, mapping, sample, columns = columns.Select(ColumnDto) });
    }

    /// <summary>يطبّق الملف المرفوع: إضافة صفوفه أو استبدال كل صفوف الجدول بها.</summary>
    [HttpPost("tables/{tableId}/upload/{token}")]
    public async Task<IActionResult> ApplyUpload(string historyId, string tableId, string token, [FromBody] DashboardDataUploadApplyRequest request, CancellationToken ct)
    {
        var (_, table, error) = await TableAsync(historyId, tableId, true, ct);
        if (error is not null) return error;
        if (!Pending.TryGetValue(token, out var pending) || pending.User != UserId)
            return BadRequest(new { error = "انتهت صلاحية الملف المرفوع — ارفعه مرة أخرى." });
        var replace = string.Equals(request.Mode, "replace", StringComparison.OrdinalIgnoreCase);
        var columns = await _store.ColumnsAsync(table!, ct);
        var headers = pending.Table.Columns.Cast<DataColumn>().Select(c => c.ColumnName).ToHashSet(StringComparer.OrdinalIgnoreCase);
        var map = new List<(DashboardDataColumn Column, string Header)>();
        foreach (var (target, header) in request.Mapping ?? new())
        {
            if (string.IsNullOrWhiteSpace(header)) continue;
            var col = columns.FirstOrDefault(c => string.Equals(c.Name, target, StringComparison.OrdinalIgnoreCase));
            if (col is null || !headers.Contains(header)) return BadRequest(new { error = $"مطابقة غير صالحة للعمود «{target}»." });
            map.Add((col, header));
        }
        if (map.Count == 0) return BadRequest(new { error = "طابِق عمودًا واحدًا على الأقل." });

        var counts = await _store.CountsAsync(table!, ct);
        var after = (replace ? 0 : counts.Total + counts.Deleted) + pending.Table.Rows.Count;
        if (after > DashboardDataStore.MaxRows) return BadRequest(new { error = $"سيتجاوز الجدول الحد الأقصى ({DashboardDataStore.MaxRows:N0} صف)." });

        var rows = new List<Dictionary<string, object?>>(pending.Table.Rows.Count);
        var rejected = 0; string? firstRejected = null;
        foreach (DataRow dr in pending.Table.Rows)
        {
            var row = new Dictionary<string, object?>(StringComparer.OrdinalIgnoreCase); var any = false;
            foreach (var (col, header) in map)
            {
                var raw = dr[header];
                if (raw is DBNull) continue;
                object? value;
                // القيمة المقروءة قد تكون بنوعها أصلًا (رقم/تاريخ)؛ نمرّها على المحوِّل نفسه بنصها الثابت ليتوحّد الحكم.
                if (!DashboardDataSql.TryConvert(DashboardDataSql.Format(raw), col.Kind, out value, out _))
                {
                    rejected++; firstRejected ??= $"«{col.Name}»: {DashboardDataSql.Format(raw)}";
                    continue;
                }
                if (value is not null) { row[col.Name] = value; any = true; }
            }
            if (any) rows.Add(row);
        }
        if (rows.Count == 0) return BadRequest(new { error = "لا توجد صفوف صالحة في الملف بعد المطابقة." });

        var label = $"Excel: {pending.FileName} ({DateTime.UtcNow:yyyy-MM-dd})";
        await _store.BulkInsertAsync(table!, columns, rows, label, replace, await UserNameAsync(ct), ct);
        Pending.TryRemove(token, out _);
        return Ok(new { ok = true, mode = replace ? "replace" : "append", rows = rows.Count, rejected, firstRejected, unmapped = columns.Where(c => map.All(m => m.Column.Name != c.Name)).Select(c => c.Name) });
    }
}

/// <summary>
/// جهة المصدر من «بيانات اللوحة»: أي لوحات لها نسخة من كل ملف في «البيانات»، وخيار «حدّث اللوحات المرتبطة تلقائيًا» الذي
/// يُحفظ على المصدر، وتقرير آخر تحديث دُفع إليها.
/// </summary>
[ApiController]
[Authorize]
[Route("api/dashboard-data-links")]
public class DashboardDataLinksController : ControllerBase
{
    private readonly DashboardDataStore _store;
    private readonly DashboardDataService _service;
    private readonly RepositoryStore _files;
    private readonly HistoryStore _history;
    private readonly PermissionsService _permissions;
    private readonly DashboardContractService _contract;

    public DashboardDataLinksController(DashboardDataStore store, DashboardDataService service, RepositoryStore files, HistoryStore history,
        PermissionsService permissions, DashboardContractService contract)
    {
        _store = store; _service = service; _files = files; _history = history; _permissions = permissions; _contract = contract;
    }

    private static bool CanSee(RepositoryFile f, AppUser user) =>
        user.Role == UserRoles.Admin || string.IsNullOrWhiteSpace(f.CreatedByUserId)
        || string.Equals(f.CreatedByUserId, user.Id, StringComparison.OrdinalIgnoreCase) || f.PermittedUserIds.Contains(user.Id, StringComparer.OrdinalIgnoreCase);

    private static bool CanManage(RepositoryFile f, AppUser user) =>
        user.Role == UserRoles.Admin || string.IsNullOrWhiteSpace(f.CreatedByUserId) || string.Equals(f.CreatedByUserId, user.Id, StringComparison.OrdinalIgnoreCase);

    /// <summary>لكل ملف في الكيان الحالي له لوحات مرتبطة: عددها وعناوينها وحالة التحديث التلقائي.</summary>
    [HttpGet]
    public async Task<IActionResult> List(CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        var tables = await _store.ListForEntityAsync(selection.EntityId, ct);
        var auto = await _store.AutoPushTablesAsync(selection.EntityId, ct);
        var titles = new Dictionary<string, string>();
        var result = new Dictionary<string, object>();
        foreach (var f in await _files.ListAsync(selection.EntityId, ct))
        {
            var source = _service.SourceTableOf(f);
            if (source is null || !CanSee(f, user)) continue;
            var mine = tables.Where(t => string.Equals(t.SourceTable, source, StringComparison.OrdinalIgnoreCase)).ToList();
            if (mine.Count == 0) continue;
            var list = new List<object>();
            foreach (var t in mine)
            {
                if (!titles.TryGetValue(t.HistoryId, out var title))
                    titles[t.HistoryId] = title = (await _history.GetByIdAsync(t.HistoryId, ct))?.Question ?? "";
                list.Add(new { historyId = t.HistoryId, title, pulledAt = t.PulledAt, hasKey = !string.IsNullOrWhiteSpace(t.KeyColumn) });
            }
            result[f.Id] = new { count = mine.Count, auto = auto.Contains(source), canManage = CanManage(f, user), dashboards = list };
        }
        return Ok(new { files = result });
    }

    private async Task<(RepositoryFile? File, IActionResult? Error)> FileAsync(string fileId, bool manage, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return (null, Unauthorized());
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        var f = await _files.FindAsync(fileId, ct);
        if (f is null || !string.Equals(f.EntityId, selection.EntityId, StringComparison.OrdinalIgnoreCase) || !CanSee(f, user))
            return (null, NotFound(new { error = "الملف غير موجود." }));
        if (manage && !CanManage(f, user)) return (null, StatusCode(403, new { error = "هذا الخيار لصاحب الملف أو المسؤول." }));
        return (f, null);
    }

    /// <summary>يحفظ على المصدر خيار «حدّث اللوحات المرتبطة تلقائيًا» مع كل تحديث قادم لبياناته.</summary>
    [HttpPut("{fileId}/auto")]
    public async Task<IActionResult> SetAuto(string fileId, [FromBody] DashboardDataAutoPushRequest request, CancellationToken ct)
    {
        var (file, error) = await FileAsync(fileId, true, ct);
        if (error is not null) return error;
        var source = _service.SourceTableOf(file!);
        if (source is null || string.IsNullOrWhiteSpace(file!.EntityId)) return BadRequest(new { error = "هذا الملف ليس جدول بيانات." });
        await _store.SetAutoPushAsync(file.EntityId!, source, request.On, ct);
        return Ok(new { auto = request.On });
    }

    /// <summary>يدفع بيانات المصدر الحالية الآن إلى اللوحات المرتبطة (بلا انتظار تحديث قادم)، بقاعدة الدمج وبلا إجبار.</summary>
    [HttpPost("{fileId}/push")]
    public async Task<IActionResult> PushNow(string fileId, CancellationToken ct)
    {
        var (file, error) = await FileAsync(fileId, true, ct);
        if (error is not null) return error;
        var source = _service.SourceTableOf(file!);
        if (source is null || string.IsNullOrWhiteSpace(file!.EntityId)) return BadRequest(new { error = "هذا الملف ليس جدول بيانات." });
        var outcome = await _service.PushFromSourceAsync(file, ct, always: true);
        _service.TakeLastPush(file.Id);
        return Ok(DashboardDataService.PushDto(outcome) ?? new { linked = 0, auto = false, dashboards = Array.Empty<object>() });
    }

    /// <summary>تقرير ما حدث للوحات المرتبطة عند آخر تحديث لهذا الملف (يُقرأ مرة بعد التحديث مباشرة).</summary>
    [HttpGet("{fileId}/last")]
    public async Task<IActionResult> Last(string fileId, CancellationToken ct)
    {
        var (file, error) = await FileAsync(fileId, false, ct);
        if (error is not null) return error;
        // صفحات بيانات النماذج المربوطة بهذا الملف تتبعه دائمًا (لا تعديلات يدوية فيها تضيع) — تقريرها مع تقرير النسخ.
        var follow = _contract.TakeLastFollow(file!.Id)?.Select(r => new
        {
            historyId = r.HistoryId, title = r.Title, table = r.Table, ok = r.Ok, error = r.Error, rows = r.Rows,
            remapped = r.Remapped, lost = r.Lost, applied = r.Applied, pending = r.Pending,
        });
        return Ok(new { push = DashboardDataService.PushDto(_service.TakeLastPush(file.Id)), templates = follow });
    }
}
