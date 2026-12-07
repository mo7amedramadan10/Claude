using System.Text.Json;
using System.Text.Json.Nodes;
using ChatToDashboard.Api.Data;
using ChatToDashboard.Api.Entities;
using ChatToDashboard.Api.History;
using ChatToDashboard.Api.Llm;
using ChatToDashboard.Api.Semantics;
using ChatToDashboard.Api.Sources;
using ChatToDashboard.Api.Users;

namespace ChatToDashboard.Api.DashboardData;

public record SourceTableInfo(string Table, string Name, long Rows, int Columns);

public record CopyOutcome(DashboardHistoryEntry Entry, IReadOnlyList<DashboardDataTable> Tables, IReadOnlyList<string> Warnings, int Retargeted);

/// <summary>
/// «بيانات اللوحة»: ينسخ جداول المصادر التي تعتمد عليها لوحة إلى جداول خاصة بها، ويوجّه استعلامات عناصرها وفلاترها إلى
/// النسخة. بعدها كل تعديل يجري على نسخة اللوحة وحدها والمصدر يبقى كما هو.
/// </summary>
public class DashboardDataService
{
    private readonly DashboardDataStore _store;
    private readonly HistoryStore _history;
    private readonly AnalyticsTools _tools;
    private readonly PermissionsService _permissions;
    private readonly UserStore _users;
    private readonly EntityStore _entities;
    private readonly ColumnSemanticsStore _semantics;
    private readonly DataStore _db;
    private readonly ILogger<DashboardDataService> _logger;

    public DashboardDataService(DashboardDataStore store, HistoryStore history, AnalyticsTools tools, PermissionsService permissions,
        UserStore users, EntityStore entities, ColumnSemanticsStore semantics, DataStore db, ILogger<DashboardDataService> logger)
    {
        _store = store; _history = history; _tools = tools; _permissions = permissions; _users = users;
        _entities = entities; _semantics = semantics; _db = db; _logger = logger;
    }

    private static (string Schema, string Name) Split(string display)
    {
        var clean = display.Replace("[", "").Replace("]", "");
        var dot = clean.IndexOf('.');
        return dot < 0 ? ("dbo", clean) : (clean[..dot], clean[(dot + 1)..]);
    }

    /// <summary>صاحب صلاحية البيانات للوحة: مالكها إن فُعّلت، وإلا من أنشأها.</summary>
    public async Task<AppUser?> DataOwnerAsync(DashboardHistoryEntry entry, CancellationToken ct) =>
        await _users.FindByIdAsync(string.IsNullOrWhiteSpace(entry.OwnerId) ? entry.UserId : entry.OwnerId!, ct);

    private async Task<AnalyticsTools.SourceContext?> OwnerContextAsync(DashboardHistoryEntry entry, CancellationToken ct)
    {
        var selection = await OwnerSelectionAsync(entry, ct);
        return selection is null ? null : await _tools.DescribeSourcesAsync(selection, ct);
    }

    /// <summary>صلاحية صاحب بيانات اللوحة على مصادرها، مثبَّتةً على كيان اللوحة (لا كيانه الحالي).</summary>
    public async Task<SourceSelection?> OwnerSelectionAsync(DashboardHistoryEntry entry, CancellationToken ct)
    {
        var owner = await DataOwnerAsync(entry, ct);
        if (owner is null) return null;
        var selection = await _permissions.GetEffectiveSelectionAsync(owner, SourceSelection.AllEnabled(), ct);
        if (!string.IsNullOrWhiteSpace(entry.EntityId)) selection.EntityId = entry.EntityId;
        return selection;
    }

    /// <summary>كل استعلامات SQL وأسماء الجداول المذكورة في عناصر اللوحة.</summary>
    internal static (List<string> Sqls, List<string> Tables) QueriesOf(string widgetsJson)
    {
        var sqls = new List<string>(); var tables = new List<string>();
        try
        {
            if (JsonNode.Parse(widgetsJson) is not JsonArray widgets) return (sqls, tables);
            foreach (var w in widgets)
            {
                if (w?["query"] is not JsonObject q) continue;
                if (q["integrationId"] is JsonValue iv && !string.IsNullOrWhiteSpace(iv.ToString())) continue;
                if (q["sql"] is JsonValue sv && sv.TryGetValue<string>(out var sql) && !string.IsNullOrWhiteSpace(sql)) sqls.Add(sql);
                if (q["table"] is JsonValue tv && tv.TryGetValue<string>(out var table) && !string.IsNullOrWhiteSpace(table)) tables.Add(table);
            }
        }
        catch (JsonException) { }
        return (sqls, tables);
    }

    /// <summary>جداول المصادر (ملفات الكيان) التي تعتمد عليها اللوحة ولم تُنسخ بعد، بصلاحية صاحب بياناتها.</summary>
    public async Task<IReadOnlyList<SourceTableInfo>> SourceTablesAsync(DashboardHistoryEntry entry, CancellationToken ct)
    {
        var context = await OwnerContextAsync(entry, ct);
        if (context is null) return Array.Empty<SourceTableInfo>();
        var (sqls, tables) = QueriesOf(entry.WidgetsJson);
        var mentioned = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
        foreach (var t in tables) { var (s, n) = Split(t); mentioned.Add($"{s}.{n}"); }
        foreach (var t in DataFingerprintService.ExtractTables(sqls)) mentioned.Add(t);
        var bare = mentioned.Select(m => Split(m).Name).ToHashSet(StringComparer.OrdinalIgnoreCase);

        var visible = await _tools.GetVisibleTablesAsync(context, ct);
        var list = new List<SourceTableInfo>();
        foreach (var t in visible)
        {
            if (!context.TableFiles.TryGetValue(t.Table, out var fileName)) continue;
            var (schema, name) = Split(t.Table);
            // الاستعلام قد يذكر الجدول مجردًا بلا مخطط (فيُقرأ dbo.name) — يُقبل بالاسم المجرد أيضًا.
            if (!mentioned.Contains($"{schema}.{name}") && !bare.Contains(name)) continue;
            list.Add(new SourceTableInfo(t.Table, fileName, await _store.CountSourceAsync(t.Table, ct), t.Columns.Count));
        }
        return list;
    }

    /// <summary>
    /// كل جداول ملفات الكيان التي يراها صاحب بيانات اللوحة — مرشّحة لملء صفحة بيانات النموذج — بأعمدتها وأنواعها ومعانيها.
    /// لا تشمل جداول اللوحات الخاصة.
    /// </summary>
    public async Task<IReadOnlyList<ContractSourceTable>> CandidateTablesAsync(DashboardHistoryEntry entry, CancellationToken ct)
    {
        var context = await OwnerContextAsync(entry, ct);
        if (context is null) return Array.Empty<ContractSourceTable>();
        var visible = await _tools.GetVisibleTablesAsync(context, ct);
        var concepts = new Dictionary<(string, string), string?>();
        if (!string.IsNullOrWhiteSpace(entry.EntityId))
        {
            try
            {
                foreach (var s in await _semantics.ListForEntityAsync(entry.EntityId!, ct))
                    concepts[(s.TableName.ToLowerInvariant(), s.ColumnName.ToLowerInvariant())] = s.Concept;
            }
            catch (Exception ex) { _logger.LogWarning(ex, "تعذّرت قراءة معاني الأعمدة لاقتراح الربط"); }
        }
        var list = new List<ContractSourceTable>();
        foreach (var t in visible)
        {
            if (!context.TableFiles.TryGetValue(t.Table, out var fileName)) continue;
            var cols = t.Columns.Select(c => new ContractSourceColumn(c.Name, DashboardDataSql.KindOf(c.SqlType),
                concepts.TryGetValue((t.Table.ToLowerInvariant(), c.Name.ToLowerInvariant()), out var k) ? k : null)).ToList();
            list.Add(new ContractSourceTable(t.Table, fileName, cols));
        }
        return list;
    }

    /// <summary>
    /// يوجّه عناصر اللوحة وفلاترها من جداول المصادر إلى نسخ اللوحة. يعيد النص الجديد وفهارس العناصر التي تغيّرت.
    /// <paramref name="verify"/> اختياري: يُنادى لكل استعلام مُعاد توجيهه، وإن أعاد خطأً يبقى العنصر على المصدر ويُسجَّل تحذير.
    /// </summary>
    internal async Task<(string Widgets, string Filters, List<int> Changed, List<string> Warnings)> RetargetAsync(
        string widgetsJson, string filtersJson, IReadOnlyList<DashboardDataTable> tables, Func<string, Task<string?>>? verify)
    {
        var changed = new List<int>(); var warnings = new List<string>();
        JsonArray? widgets; JsonArray? filters;
        try { widgets = JsonNode.Parse(string.IsNullOrWhiteSpace(widgetsJson) ? "[]" : widgetsJson) as JsonArray; } catch (JsonException) { widgets = null; }
        try { filters = JsonNode.Parse(string.IsNullOrWhiteSpace(filtersJson) ? "[]" : filtersJson) as JsonArray; } catch (JsonException) { filters = null; }
        if (widgets is null) return (widgetsJson, filtersJson, changed, warnings);

        var map = tables.Select(t => (Table: t, Src: Split(t.SourceTable), Display: _store.DisplayName(t))).ToList();
        var failedTables = new HashSet<string>(StringComparer.OrdinalIgnoreCase);

        for (var i = 0; i < widgets.Count; i++)
        {
            if (widgets[i]?["query"] is not JsonObject q) continue;
            if (q["integrationId"] is JsonValue iv && !string.IsNullOrWhiteSpace(iv.ToString())) continue;
            var sql = q["sql"] is JsonValue sv && sv.TryGetValue<string>(out var s0) ? s0 : null;
            var table = q["table"] is JsonValue tv && tv.TryGetValue<string>(out var t0) ? t0 : null;
            var newSql = sql; var newTable = table;
            foreach (var m in map)
            {
                if (!string.IsNullOrWhiteSpace(newSql)) newSql = DashboardDataSql.Retarget(newSql!, m.Src.Schema, m.Src.Name, m.Table.ViewName);
                if (!string.IsNullOrWhiteSpace(table))
                {
                    var (ts, tn) = Split(table!);
                    if (string.Equals(tn, m.Src.Name, StringComparison.OrdinalIgnoreCase)
                        && (string.Equals(ts, m.Src.Schema, StringComparison.OrdinalIgnoreCase) || !table!.Contains('.')))
                        newTable = m.Display;
                }
            }
            if (newSql == sql && newTable == table) continue;
            if (verify is not null && !string.IsNullOrWhiteSpace(newSql) && newSql != sql)
            {
                var error = await verify(newSql!);
                if (error is not null)
                {
                    var title = widgets[i]?["title"]?.ToString() ?? $"العنصر {i + 1}";
                    warnings.Add($"«{title}» بقي يقرأ من المصدر مباشرة (تعذّر توجيه استعلامه إلى بيانات اللوحة).");
                    if (!string.IsNullOrWhiteSpace(table)) failedTables.Add(table!);
                    continue;
                }
            }
            if (newSql != sql) q["sql"] = newSql;
            if (newTable != table) q["table"] = newTable;
            changed.Add(i);
        }

        if (filters is not null)
            foreach (var f in filters)
            {
                if (f is not JsonObject fo || fo["table"] is not JsonValue ftv || !ftv.TryGetValue<string>(out var ft) || string.IsNullOrWhiteSpace(ft)) continue;
                if (failedTables.Contains(ft)) continue;
                var (fs, fn) = Split(ft);
                var hit = map.FirstOrDefault(m => string.Equals(fn, m.Src.Name, StringComparison.OrdinalIgnoreCase)
                    && (string.Equals(fs, m.Src.Schema, StringComparison.OrdinalIgnoreCase) || !ft.Contains('.')));
                if (hit.Table is not null) fo["table"] = hit.Display;
            }

        return (widgets.ToJsonString(), filters?.ToJsonString() ?? filtersJson, changed, warnings);
    }

    /// <summary>يعيد أسماء نسخ اللوحة في نص (JSON اللوحة المرسل للموديل) إلى أسماء جداول المصادر.</summary>
    public async Task<string> UntargetAsync(string historyId, string text, CancellationToken ct)
    {
        if (string.IsNullOrEmpty(text) || !text.Contains(DashboardDataSql.ViewPrefix, StringComparison.OrdinalIgnoreCase)) return text;
        foreach (var t in await _store.ListForHistoryAsync(historyId, ct))
        {
            var (schema, name) = Split(t.SourceTable);
            text = DashboardDataSql.Untarget(text, schema, t.ViewName, name);
            // داخل JSON قد يرد اسم الجدول بلا أقواس في حقل table
            text = text.Replace(_store.DisplayName(t), t.SourceTable, StringComparison.OrdinalIgnoreCase);
        }
        return text;
    }

    /// <summary>كالسابقة لكن لأي لوحة في الكيان (حين لا يُعرف معرّف اللوحة، كمتابعة مسودّة بالمحادثة).</summary>
    public async Task<string> UntargetForEntityAsync(string? entityId, string text, CancellationToken ct)
    {
        if (string.IsNullOrEmpty(text) || !text.Contains(DashboardDataSql.ViewPrefix, StringComparison.OrdinalIgnoreCase)) return text;
        foreach (var t in await _store.ListForEntityAsync(entityId, ct))
        {
            if (!text.Contains(t.ViewName, StringComparison.OrdinalIgnoreCase)) continue;
            var (schema, name) = Split(t.SourceTable);
            text = DashboardDataSql.Untarget(text, schema, t.ViewName, name);
            text = text.Replace(_store.DisplayName(t), t.SourceTable, StringComparison.OrdinalIgnoreCase);
        }
        return text;
    }

    private async Task CopySemanticsAsync(DashboardDataTable t, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(t.EntityId)) return;
        try
        {
            var rows = await _semantics.ListForTableAsync(t.EntityId!, t.SourceTable, ct);
            if (rows.Count == 0) return;
            var target = _store.DisplayName(t);
            var json = JsonSerializer.Serialize(rows);
            var copies = JsonSerializer.Deserialize<List<ColumnSemantic>>(json) ?? new();
            foreach (var r in copies) { r.Id = ""; r.TableName = target; }
            await _semantics.UpsertAnalyzedAsync(copies, ct);
        }
        catch (Exception ex) { _logger.LogWarning(ex, "تعذّر نسخ معاني أعمدة {Table} إلى بيانات اللوحة", t.SourceTable); }
    }

    /// <summary>
    /// ينسخ إلى اللوحة كل جدول مصدر تعتمد عليه ولم يُنسخ بعد، ثم يوجّه عناصرها وفلاترها إلى النسخ ويحفظ اللوحة.
    /// </summary>
    public async Task<CopyOutcome> CopyAsync(DashboardHistoryEntry entry, string? userId, CancellationToken ct)
    {
        var sources = await SourceTablesAsync(entry, ct);
        var tooBig = sources.FirstOrDefault(s => s.Rows > DashboardDataStore.MaxRows);
        if (tooBig is not null)
            throw new InvalidOperationException($"الجدول «{tooBig.Name}» فيه {tooBig.Rows:N0} صف، والحد الأقصى لبيانات اللوحة {DashboardDataStore.MaxRows:N0} صف.");

        var org = string.IsNullOrWhiteSpace(entry.EntityId) ? null : (await _entities.FindByIdAsync(entry.EntityId!, ct))?.OrganizationId;
        var created = new List<DashboardDataTable>();
        try
        {
            foreach (var s in sources)
            {
                var t = await _store.CopyAsync(entry.Id, entry.EntityId, org, s.Table, s.Name, userId, ct);
                created.Add(t);
                await CopySemanticsAsync(t, ct);
            }
        }
        catch
        {
            foreach (var t in created) await _store.DeleteAsync(t, CancellationToken.None);
            throw;
        }

        var all = await _store.ListForHistoryAsync(entry.Id, ct);
        var (updated, warnings, changed) = await ApplyAsync(entry, all, verify: true, ct);
        _logger.LogInformation("بيانات اللوحة {History}: نُسخ {Count} جدول ووُجِّه {Widgets} عنصر", entry.Id, created.Count, changed);
        return new CopyOutcome(updated, all, warnings, changed);
    }

    private async Task<(DashboardHistoryEntry Entry, IReadOnlyList<string> Warnings, int Changed)> ApplyAsync(
        DashboardHistoryEntry entry, IReadOnlyList<DashboardDataTable> tables, bool verify, CancellationToken ct)
    {
        Func<string, Task<string?>>? check = null;
        if (verify)
        {
            var context = await OwnerContextAsync(entry, ct);
            if (context is not null)
                check = async sql =>
                {
                    try { var (res, isError) = await _tools.RunReadOnlyQueryAsync(sql, context, ct); return isError ? res : null; }
                    catch (Exception ex) { return ex.Message; }
                };
        }
        var (widgets, filters, changed, warnings) = await RetargetAsync(entry.WidgetsJson, entry.FiltersJson, tables, check);
        if (changed.Count > 0 || filters != entry.FiltersJson)
        {
            await _history.UpdateContentAsync(entry.Id, entry.Summary, widgets, filters, entry.ActiveFiltersJson, ct);
            entry.WidgetsJson = widgets; entry.FiltersJson = filters;
        }
        return (entry, warnings, changed.Count);
    }

    /// <summary>
    /// عند حفظ لوحة لها بيانات خاصة: أي عنصر جديد (من المحادثة أو المعالج) يقرأ من جدول مصدر يُوجَّه إلى نسخة اللوحة، وجدول مصدر
    /// جديد عليها يُنسخ أولًا. يعيد نص العناصر والفلاتر بعد التوجيه وفهارس ما تغيّر؛ الفشل لا يمنع الحفظ (يبقى العنصر على المصدر).
    /// </summary>
    public async Task<(string Widgets, string Filters, List<int> Changed)> RetargetOnSaveAsync(
        DashboardHistoryEntry entry, string widgetsJson, string filtersJson, string? userId, bool copyNew, CancellationToken ct)
    {
        try
        {
            if (!await _store.AnyForHistoryAsync(entry.Id, ct)) return (widgetsJson, filtersJson, new());
            var probe = new DashboardHistoryEntry
            {
                Id = entry.Id, UserId = entry.UserId, OwnerId = entry.OwnerId, EntityId = entry.EntityId, WidgetsJson = widgetsJson, FiltersJson = filtersJson,
            };
            var org = string.IsNullOrWhiteSpace(entry.EntityId) ? null : (await _entities.FindByIdAsync(entry.EntityId!, ct))?.OrganizationId;
            foreach (var s in copyNew ? await SourceTablesAsync(probe, ct) : Array.Empty<SourceTableInfo>())
            {
                var existing = (await _store.ListForHistoryAsync(entry.Id, ct)).Any(t => string.Equals(t.SourceTable, s.Table, StringComparison.OrdinalIgnoreCase));
                if (existing || s.Rows > DashboardDataStore.MaxRows) continue;
                var t = await _store.CopyAsync(entry.Id, entry.EntityId, org, s.Table, s.Name, userId, ct);
                await CopySemanticsAsync(t, ct);
            }
            var tables = await _store.ListForHistoryAsync(entry.Id, ct);
            var (widgets, filters, changed, _) = await RetargetAsync(widgetsJson, filtersJson, tables, null);
            return (widgets, filters, changed);
        }
        catch (Exception ex)
        {
            _logger.LogWarning(ex, "تعذّر توجيه عناصر اللوحة {History} إلى بياناتها عند الحفظ", entry.Id);
            return (widgetsJson, filtersJson, new());
        }
    }

    /// <summary>تنظيف: بيانات لوحات لم تعد موجودة (حُذفت من السجل أو أُزيحت بحد السجل).</summary>
    public async Task<int> CleanupOrphansAsync(CancellationToken ct)
    {
        var removed = 0;
        try
        {
            await using var c = await _db.OpenConnectionAsync(ct);
            if (await Dapper.SqlMapper.ExecuteScalarAsync<int>(c, "SELECT CASE WHEN OBJECT_ID('dbo.DashboardDataTables') IS NULL OR OBJECT_ID('dbo.DashboardHistory') IS NULL THEN 0 ELSE 1 END") == 0) return 0;
            var ids = (await Dapper.SqlMapper.QueryAsync<string>(c,
                "SELECT d.Id FROM [dbo].[DashboardDataTables] d WHERE NOT EXISTS (SELECT 1 FROM [dbo].[DashboardHistory] h WHERE h.Id = d.HistoryId)")).ToList();
            foreach (var id in ids)
            {
                var t = await _store.GetAsync(id, ct);
                if (t is null) continue;
                await _store.DeleteAsync(t, ct); removed++;
            }
        }
        catch (Exception ex) { _logger.LogWarning(ex, "تعذّر تنظيف بيانات اللوحات اليتيمة"); }
        return removed;
    }

    // ---- المرحلة 2: السحب من المصدر والتحديث التلقائي ----

    /// <summary>يسحب من المصدر جدولًا واحدًا من بيانات اللوحة أو كلها. الأعمدة الجديدة تُنسخ معانيها.</summary>
    public async Task<List<PullReport>> PullAsync(string historyId, string? tableId, bool force, CancellationToken ct)
    {
        var reports = new List<PullReport>();
        foreach (var t in await _store.ListForHistoryAsync(historyId, ct))
        {
            if (!string.IsNullOrWhiteSpace(tableId) && !string.Equals(t.Id, tableId, StringComparison.OrdinalIgnoreCase)) continue;
            var r = await _store.PullAsync(t, force, ct);
            if (r.Ok && r.AddedColumns.Count > 0) await CopySemanticsAsync(t, ct);
            reports.Add(r);
        }
        return reports;
    }

    /// <summary>نتيجة دفع تحديث مصدر إلى اللوحات المرتبطة به.</summary>
    public record PushOutcome(int Linked, bool Auto, IReadOnlyList<PushedDashboard> Dashboards);
    public record PushedDashboard(string HistoryId, string Title, PullReport Report);

    private readonly System.Collections.Concurrent.ConcurrentDictionary<string, (DateTime At, PushOutcome Outcome)> _lastPush = new();

    /// <summary>اسم جدول المصدر كما يُحفظ في بيانات اللوحات، من ملف في «البيانات».</summary>
    public string? SourceTableOf(Repository.RepositoryFile file) =>
        string.IsNullOrWhiteSpace(file.TableName) ? null : _db.DisplayTable(file.EntityId, _db.BareTableName(file.TableName!));

    /// <summary>
    /// يُنادى بعد كل استبدال لبيانات ملف مصدر (رفع نسخة، مزامنة رابط، نظام خارجي، سجلات تصميم). إن كان خيار «حدّث اللوحات
    /// المرتبطة تلقائيًا» مفعّلًا على المصدر تُسحب البيانات إلى كل لوحة مرتبطة بقاعدة الدمج نفسها وبلا إجبار: جدول سيفقد
    /// تعديلات يدوية يُتخطّى ويُذكر في التقرير. لا يرمي استثناءً (تحديث المصدر نفسه نجح).
    /// </summary>
    public async Task<PushOutcome> PushFromSourceAsync(Repository.RepositoryFile file, CancellationToken ct, bool always = false)
    {
        var outcome = new PushOutcome(0, false, Array.Empty<PushedDashboard>());
        try
        {
            var source = SourceTableOf(file);
            if (source is null) return outcome;
            var tables = await _store.ListBySourceAsync(file.EntityId, source, ct);
            if (tables.Count == 0) return outcome;
            var auto = always || await _store.GetAutoPushAsync(file.EntityId, source, ct);
            var done = new List<PushedDashboard>();
            if (auto)
                foreach (var t in tables)
                {
                    var entry = await _history.GetByIdAsync(t.HistoryId, ct);
                    var r = await _store.PullAsync(t, false, ct);
                    if (r.Ok && r.AddedColumns.Count > 0) await CopySemanticsAsync(t, ct);
                    done.Add(new PushedDashboard(t.HistoryId, entry?.Question ?? "", r));
                }
            outcome = new PushOutcome(tables.Count, auto, done);
            _lastPush[file.Id] = (DateTime.UtcNow, outcome);
            if (auto) _logger.LogInformation("تحديث المصدر {File}: سُحب إلى {Count} لوحة مرتبطة", file.Id, done.Count(d => d.Report.Ok));
        }
        catch (Exception ex) { _logger.LogWarning(ex, "تعذّر دفع تحديث المصدر {File} إلى اللوحات المرتبطة", file.Id); }
        return outcome;
    }

    /// <summary>تقرير آخر دفع لملف (خلال دقيقتين) — يقرؤه متحكم «البيانات» ليعرضه بعد التحديث.</summary>
    public PushOutcome? TakeLastPush(string fileId) =>
        _lastPush.TryRemove(fileId, out var v) && DateTime.UtcNow - v.At < TimeSpan.FromMinutes(2) ? v.Outcome : null;

    public static object ReportDto(PullReport r) => new
    {
        tableId = r.TableId, name = r.Name, ok = r.Ok, error = r.Error, needsForce = r.NeedsForce, lostEdits = r.LostEdits, mode = r.Mode,
        updated = r.Updated, added = r.Added, removed = r.Removed, kept = r.Kept, conflicts = r.Conflicts, goneFlagged = r.GoneFlagged,
        addedColumns = r.AddedColumns, missingColumns = r.MissingColumns, at = r.At,
    };

    public static object? PushDto(PushOutcome? o) => o is null || o.Linked == 0 ? null : new
    {
        linked = o.Linked, auto = o.Auto,
        dashboards = o.Dashboards.Select(d => new { historyId = d.HistoryId, title = d.Title, report = ReportDto(d.Report) }),
    };
}
