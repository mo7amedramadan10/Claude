using System.Text.Json;
using System.Text.Json.Nodes;
using ChatToDashboard.Api.History;
using ChatToDashboard.Api.Templates;
using ChatToDashboard.Api.Widgets;

namespace ChatToDashboard.Api.DashboardData;

/// <summary>نتيجة تشغيل عناصر اللوحة من جمل النموذج.</summary>
public sealed record ContractApplyResult(
    int Applied, IReadOnlyList<ContractPending> Pending, IReadOnlyList<string> Warnings, int Filters,
    JsonNode? Widgets, JsonNode? FiltersJson);

/// <summary>نتيجة الربط الآلي لجدول في صفحة البيانات: من أي ملف مُلئ، وكم عمودًا وُجد له مقابل، وما الناقص.</summary>
public sealed record ContractLinkReport(string Key, string Name, string? SourceName, int Matched, int Total, IReadOnlyList<string> Missing, long Rows);

/// <summary>ما حدث لجدول في صفحة بيانات نموذج بعد تحديث ملفه المصدر.</summary>
public sealed record ContractFollowReport(string HistoryId, string Title, string Table, bool Ok, string? Error, long Rows,
    IReadOnlyList<string> Remapped, IReadOnlyList<string> Lost, int Applied, int Pending);

/// <summary>عنصر من النموذج لم يُشغَّل بعد ولماذا.</summary>
public sealed record ContractPending(string Title, string Reason);

/// <summary>
/// الخطوة 3 من «صفحة بيانات النموذج»: كل عنصر في اللوحة يطابق عنصرًا في عقد النموذج (بعنوانه الأصلي) يُحسب من جملة العقد
/// على جداول صفحة البيانات المملوءة (dct_…) بلا موديل، وفلاتر العقد تصير فلاتر اللوحة بقيم حقيقية من تلك الجداول.
/// التنفيذ يمر من <see cref="WidgetQueryService.ExecuteSqlFilterAsync"/> نفسه (القراءة فقط وفحص الصلاحيات) بصلاحية صاحب بيانات اللوحة.
/// </summary>
public class DashboardContractService
{
    private const int MaxFilterOptions = 50;
    private readonly DashboardContractStore _store;
    private readonly DashboardDataService _data;
    private readonly WidgetQueryService _widgets;
    private readonly HistoryStore _history;
    private readonly ContractValueMapper _mapper;
    private readonly ILogger<DashboardContractService> _logger;

    public DashboardContractService(DashboardContractStore store, DashboardDataService data, WidgetQueryService widgets,
        HistoryStore history, ContractValueMapper mapper, Semantics.ColumnSemanticsService semantics, ContractColumnMatcher columns,
        TemplateDataContracts contracts, ILogger<DashboardContractService> logger)
    {
        _store = store; _data = data; _widgets = widgets; _history = history; _mapper = mapper; _semantics = semantics; _columns = columns;
        _contracts = contracts; _logger = logger;
    }

    private readonly TemplateDataContracts _contracts;
    private readonly System.Collections.Concurrent.ConcurrentDictionary<string, (DateTime At, List<ContractFollowReport> Reports)> _lastFollow = new();

    /// <summary>
    /// يُنادى بعد كل استبدال لبيانات ملف (رفع نسخة، مزامنة رابط، نظام خارجي): كل جدول في صفحة بيانات نموذج مربوط بهذا الملف
    /// يُعاد ملؤه منه ثم تُحسب عناصر لوحته. الجدول المربوط بملف لا يحمل تعديلات يدوية، فإعادة الملء لا تُضيّع شيئًا.
    /// إن اختفى عمود مربوط (تغيّر اسمه في النسخة الجديدة) أو تغيّرت أعمدة الملف يُعاد ربط الأعمدة الناقصة فقط (بالموديل ثم
    /// بالأسماء) ويبقى الربط الصحيح كما هو؛ وما لم يُوجد له مقابل يصير فارغًا وعناصره «تنتظر» بسببها. لا يرمي استثناءً.
    /// </summary>
    public async Task<List<ContractFollowReport>> FollowSourceAsync(Repository.RepositoryFile file, CancellationToken ct)
    {
        var reports = new List<ContractFollowReport>();
        try
        {
            var source = _data.SourceTableOf(file);
            if (source is null) return reports;
            bool Same(string? a) => a is not null && (string.Equals(a, source, StringComparison.OrdinalIgnoreCase)
                || string.Equals(a[(a.IndexOf('.') + 1)..], source[(source.IndexOf('.') + 1)..], StringComparison.OrdinalIgnoreCase));
            var links = (await _store.ListForEntityAsync(file.EntityId, ct)).Where(l => !l.IsManual && l.Sources().Any(x => Same(x.Table))).ToList();
            foreach (var group in links.GroupBy(l => l.HistoryId))
            {
                var entry = await _history.GetByIdAsync(group.Key, ct);
                var contract = entry is null || !string.IsNullOrWhiteSpace(entry.RenderKind) ? null : _contracts.Find(entry.TemplateId);
                if (entry is null || contract is null) continue;
                var src = (await _data.CandidateTablesAsync(entry, ct)).FirstOrDefault(c => Same(c.Table));
                foreach (var link in group)
                {
                    var table = contract.Tables.FirstOrDefault(t => t.Key == link.TableKey);
                    if (table is null || link.TemplateId != contract.Id) continue;
                    if (src is null)
                    {
                        reports.Add(new ContractFollowReport(entry.Id, entry.Question ?? "", table.Name, false,
                            "الملف لم يعد ضمن مصادر صاحب اللوحة — بقيت البيانات السابقة.", link.Rows, Array.Empty<string>(), Array.Empty<string>(), 0, 0));
                        continue;
                    }
                    // الجدول قد يجمع أكثر من ملف: يُعاد ربط المصدر المطابق للملف وحده، وتبقى بقية المصادر كما هي
                    var all = link.Sources();
                    var remapped = new List<string>(); var lost = new List<string>();
                    for (var i = 0; i < all.Count; i++)
                    {
                        if (!Same(all[i].Table)) continue;
                        var (m, r, l) = await RemapAsync(entry, contract, table, all[i].Mapping, link.FilledAt, src, file, ct);
                        all[i] = all[i] with { Table = src.Table, Name = src.Name, Mapping = m };
                        remapped.AddRange(r); lost.AddRange(l);
                    }
                    try
                    {
                        var t = await _store.SaveAndFillAsync(link, entry.Id, entry.EntityId, link.OrganizationId, contract.Id, table, all[0].Table, all[0].Name,
                            all[0].Mapping, $"تحديث الملف «{src.Name}»", ct, all.Skip(1).ToList());
                        await MapValuesAsync(entry, contract, t, ct);
                        reports.Add(new ContractFollowReport(entry.Id, entry.Question ?? "", table.Name, true, null, t.Rows, remapped, lost, 0, 0));
                    }
                    catch (System.Data.Common.DbException ex)
                    {
                        _logger.LogWarning(ex, "تعذّر إعادة ملء «{Table}» بعد تحديث «{Source}»", table.Name, src.Name);
                        reports.Add(new ContractFollowReport(entry.Id, entry.Question ?? "", table.Name, false,
                            "تعذّر إعادة الملء من النسخة الجديدة: " + ex.Message, link.Rows, remapped, lost, 0, 0));
                    }
                }
                if (!reports.Any(r => r.HistoryId == entry.Id && r.Ok)) continue;
                var applied = await ApplyAsync(entry, contract, ct);
                for (var i = 0; i < reports.Count; i++)
                    if (reports[i].HistoryId == entry.Id)
                        reports[i] = reports[i] with { Applied = applied.Applied, Pending = applied.Pending.Count };
            }
            if (reports.Count > 0)
            {
                _lastFollow[file.Id] = (DateTime.UtcNow, reports);
                _logger.LogInformation("تحديث الملف {File}: أُعيد ملء {Count} جدول في صفحات بيانات النماذج", file.Id, reports.Count(r => r.Ok));
            }
        }
        catch (Exception ex) when (ex is not OperationCanceledException) { _logger.LogWarning(ex, "تعذّر تتبّع تحديث الملف {File} في صفحات بيانات النماذج", file.Id); }
        return reports;
    }

    /// <summary>
    /// الربط بعد تحديث المصدر: الأعمدة المربوطة الموجودة تبقى؛ المربوطة التي اختفت والفارغة تُقترح من جديد إن تغيّرت أعمدة الملف
    /// (لا نداء موديل في التحديث العادي بلا تغيّر أعمدة). يعيد الربط وأسماء أعمدة العقد التي رُبطت من جديد والتي ضاع مقابلها.
    /// </summary>
    private async Task<(Dictionary<string, string?> Mapping, List<string> Remapped, List<string> Lost)> RemapAsync(DashboardHistoryEntry entry,
        TemplateDataContract contract, TemplateDataTable table, Dictionary<string, string?> old, DateTime? filledAt, ContractSourceTable src,
        Repository.RepositoryFile file, CancellationToken ct)
    {
        var have = new HashSet<string>(src.Columns.Select(c => c.Name), StringComparer.OrdinalIgnoreCase);
        var mapping = table.Columns.ToDictionary(c => c.Name, c => old.GetValueOrDefault(c.Name) is { } v && have.Contains(v) ? v : null);
        var gone = table.Columns.Where(c => old.GetValueOrDefault(c.Name) is { } v && !have.Contains(v)).Select(c => c.Name).ToList();
        var schemaChanged = file.SchemaChangedAt is { } at && (filledAt is null || at >= filledAt.Value.AddSeconds(-5));
        var remapped = new List<string>();
        if (gone.Count > 0 || (schemaChanged && mapping.Values.Any(v => v is null)))
        {
            Dictionary<string, string?> sug;
            try { sug = await SuggestMappingAsync(entry, contract, table, src, ct); }
            catch (Exception ex) when (ex is not OperationCanceledException) { _logger.LogWarning(ex, "تعذّر اقتراح الربط بعد تحديث المصدر"); sug = new(); }
            var used = new HashSet<string>(mapping.Values.Where(v => v is not null)!, StringComparer.OrdinalIgnoreCase);
            foreach (var col in table.Columns)
            {
                if (mapping[col.Name] is not null) continue;
                if (sug.GetValueOrDefault(col.Name) is { } s && have.Contains(s) && used.Add(s)) { mapping[col.Name] = s; remapped.Add(col.Name); }
            }
        }
        return (mapping, remapped, gone.Where(g => mapping[g] is null).ToList());
    }

    /// <summary>تقرير آخر تتبّع لملف (خلال دقيقتين) — يُقرأ مرة بعد التحديث مع تقرير «بيانات اللوحة».</summary>
    public List<ContractFollowReport>? TakeLastFollow(string fileId) =>
        _lastFollow.TryRemove(fileId, out var v) && DateTime.UtcNow - v.At < TimeSpan.FromMinutes(2) ? v.Reports : null;

    private readonly ContractColumnMatcher _columns;

    /// <summary>
    /// ربط أعمدة جدول عقد بملف مصدر اختاره المستخدم: بالموديل (يرى قيم الأعمدة) وإلا بالأسماء والمعاني.
    /// </summary>
    public async Task<Dictionary<string, string?>> SuggestMappingAsync(DashboardHistoryEntry entry, TemplateDataContract contract,
        TemplateDataTable table, ContractSourceTable source, CancellationToken ct)
    {
        var (sug, _) = await _columns.SuggestAsync($"{contract.Id} — {table.Name}", entry.EntityId, table, new[] { source },
            new Dictionary<string, Build.ProfiledTable?>(StringComparer.OrdinalIgnoreCase), ct);
        return sug.SourceTable == source.Table ? sug.Mapping : ContractMatcher.MapColumns(table, source).Mapping;
    }

    /// <summary>ربط ملف إضافي لجدول له مصادر: الموديل يرى قيم الملف الجديد وربط الملفات السابقة وقيمها مرجعًا.</summary>
    public async Task<Dictionary<string, string?>> SuggestExtraMappingAsync(DashboardHistoryEntry entry, TemplateDataContract contract,
        TemplateDataTable table, ContractSourceTable source, IReadOnlyList<(ContractSourceTable Src, Dictionary<string, string?> Mapping)> references,
        CancellationToken ct)
    {
        var (m, _) = await _columns.SuggestExtraAsync($"{contract.Id} — {table.Name}", entry.EntityId, table, source, references, ct);
        return m;
    }

    private readonly Semantics.ColumnSemanticsService _semantics;

    /// <summary>
    /// يكمل مقابلة القيم لجدول مملوء من مصدر: لكل عمود نصي يقارنه النموذج بقيم ثابتة، قيم المصدر التي لا تطابق قيمة نموذج
    /// ولا سبقت مقابلتها تُقابَل (حتميًا ثم بالموديل) وتُحفظ. البيانات لا تتغيّر. يعيد تحذيرًا إن تعذّر الموديل.
    /// </summary>
    public async Task<string?> MapValuesAsync(DashboardHistoryEntry entry, TemplateDataContract contract, DashboardContractTable link, CancellationToken ct)
    {
        if (link.IsManual || link.SourceTable is null) return null;
        var table = contract.Tables.FirstOrDefault(t => t.Key == link.TableKey);
        if (table is null) return null;
        var maps = link.ValueMaps();
        var ask = new Dictionary<string, (IReadOnlyCollection<string>, IReadOnlyList<string>)>(StringComparer.Ordinal);
        foreach (var ((key, column), terms) in ContractValues.Terms(contract))
        {
            if (key != link.TableKey || !link.HasColumn(column)) continue;
            List<string> values;
            try { values = await _store.DistinctAsync(link, column, MaxValuesPerColumn, ct); }
            catch (System.Data.Common.DbException ex) { _logger.LogWarning(ex, "تعذّرت قراءة قيم «{Column}»", column); continue; }
            maps.TryGetValue(column, out var known);
            var unknown = values.Where(v => !terms.Contains(v) && (known is null || !known.ContainsKey(v))).ToList();
            if (unknown.Count > 0) ask[column] = (terms, unknown);
        }
        if (ask.Count == 0) return null;
        var (suggested, warning) = await _mapper.SuggestAsync($"{contract.Id} — {table.Name}", entry.EntityId, ask, ct);
        foreach (var (column, m) in suggested)
        {
            if (!maps.TryGetValue(column, out var cur)) maps[column] = cur = new Dictionary<string, string?>(StringComparer.Ordinal);
            foreach (var (v, to) in m) cur[v] = to;
        }
        await _store.SetValueMapsAsync(link, maps, ct);
        return warning;
    }

    /// <summary>
    /// يربط كل جدول في صفحة البيانات بأنسب ملف من مصادر صاحب اللوحة (الاقتراح نفسه في الصفحة) ويملؤه ويقابل قيمه؛ والجدول
    /// الذي لا يناسبه ملف يُترك فارغًا للكتابة اليدوية. <paramref name="onlyTables"/> يقصر البحث على جداول بعينها (المصادر المختارة).
    /// الجداول المربوطة سلفًا أو المكتوبة يدويًا ببيانات لا تُمس.
    /// </summary>
    public async Task<(List<ContractLinkReport> Reports, List<string> Warnings)> AutoLinkAsync(DashboardHistoryEntry entry,
        TemplateDataContract contract, ISet<string>? onlyTables, string? organizationId, string? userName, CancellationToken ct)
    {
        var reports = new List<ContractLinkReport>();
        var warnings = new List<string>();
        IReadOnlyList<ContractSourceTable> candidates = await _data.CandidateTablesAsync(entry, ct);
        bool Wanted(ContractSourceTable c) => onlyTables is null || onlyTables.Contains(c.Table) || onlyTables.Contains(c.Table[(c.Table.IndexOf('.') + 1)..]);
        candidates = candidates.Where(Wanted).ToList();
        // الربط يعتمد على معاني الأعمدة (Value WO VAT = الإيراد…): جدول لم يُحلَّل بعد يُحلَّل أولًا بمهلة، كما في البناء المرحلي.
        if (candidates.Count > 0)
        {
            try
            {
                await _semantics.EnsureAnalyzedAsync(entry.EntityId, candidates.Select(c => c.Table), TimeSpan.FromSeconds(45), ct);
                candidates = (await _data.CandidateTablesAsync(entry, ct)).Where(Wanted).ToList();
            }
            catch (Exception ex) when (ex is not OperationCanceledException) { _logger.LogWarning(ex, "تعذّر تحليل معاني الأعمدة قبل ربط صفحة البيانات"); }
        }
        var existing = (await _store.ListForHistoryAsync(entry.Id, ct)).ToDictionary(t => t.TableKey, StringComparer.Ordinal);
        var profiles = new Dictionary<string, Build.ProfiledTable?>(StringComparer.OrdinalIgnoreCase);
        foreach (var table in contract.Tables)
        {
            existing.TryGetValue(table.Key, out var link);
            if (link is not null && (link.SourceTable is not null || (link.IsManual && link.Rows > 0)))
            {
                var mm = link.Mapping();
                reports.Add(new ContractLinkReport(table.Key, table.Name, link.IsManual ? null : link.SourceNames,
                    link.IsManual ? table.Columns.Count : mm.Count(kv => kv.Value is not null), table.Columns.Count,
                    link.IsManual ? Array.Empty<string>() : table.Columns.Where(c => mm.GetValueOrDefault(c.Name) is null).Select(c => c.Name).ToList(), link.Rows));
                continue;
            }
            // الموديل يرى عيّنة قيم كل عمود فيربط بالمعنى لا بالاسم وحده؛ تعذّره يعود للربط الحتمي.
            var (sug, matchWarning) = await _columns.SuggestAsync($"{contract.Id} — {table.Name}", entry.EntityId, table, candidates, profiles, ct);
            if (matchWarning is not null) warnings.Add(matchWarning);
            var source = sug.SourceTable is null ? null : candidates.First(c => c.Table == sug.SourceTable);
            if (source is null)
            {
                link = await _store.SetManualAsync(link, entry.Id, entry.EntityId, organizationId, contract.Id, table, userName, ct);
                reports.Add(new ContractLinkReport(table.Key, table.Name, null, 0, table.Columns.Count, table.Columns.Select(c => c.Name).ToList(), link.Rows));
                continue;
            }
            try
            {
                link = await _store.SaveAndFillAsync(link, entry.Id, entry.EntityId, organizationId, contract.Id, table, source.Table, source.Name,
                    sug.Mapping, userName, ct);
                if (await MapValuesAsync(entry, contract, link, ct) is { } w) warnings.Add(w);
                reports.Add(new ContractLinkReport(table.Key, table.Name, source.Name, sug.Matched, table.Columns.Count,
                    table.Columns.Where(c => sug.Mapping.GetValueOrDefault(c.Name) is null).Select(c => c.Name).ToList(), link.Rows));
            }
            catch (System.Data.Common.DbException ex)
            {
                _logger.LogWarning(ex, "تعذّر ملء «{Table}» من «{Source}»", table.Name, source.Name);
                warnings.Add($"تعذّر ملء «{table.Name}» من «{source.Name}»: {ex.Message}");
                link = await _store.SetManualAsync(link, entry.Id, entry.EntityId, organizationId, contract.Id, table, userName, ct);
                reports.Add(new ContractLinkReport(table.Key, table.Name, null, 0, table.Columns.Count, table.Columns.Select(c => c.Name).ToList(), link.Rows));
            }
        }
        return (reports, warnings.Distinct().ToList());
    }

    /// <summary>أقصى عدد قيم مميزة تُقابَل لعمود واحد (العمود الأكثر تنوّعًا ليس عمود حالة).</summary>
    internal const int MaxValuesPerColumn = 80;

    /// <summary>المقابلات الفعّالة بأسماء الأعمدة لكل جداول صفحة البيانات (لتعديل جمل العناصر). تشمل الجدول المكتوب يدويًا:
    /// جدول مربوط حُوِّل إلى الكتابة اليدوية تبقى صفوفه بقيم الملف فتبقى مقابلتها سارية (وجدول يدوي من البداية بلا مقابلات).</summary>
    internal static Dictionary<string, Dictionary<string, string>> ActiveMaps(IEnumerable<DashboardContractTable> links)
    {
        var result = new Dictionary<string, Dictionary<string, string>>(StringComparer.Ordinal);
        foreach (var l in links)
            foreach (var (column, map) in l.ValueMaps())
            {
                var active = ContractValues.Active(map);
                if (active.Count == 0) continue;
                if (!result.TryGetValue(column, out var cur)) result[column] = cur = new Dictionary<string, string>(StringComparer.Ordinal);
                foreach (var (k, v) in active) cur.TryAdd(k, v);
            }
        return result;
    }

    /// <summary>
    /// عنصر العقد المقابل لعنصر اللوحة بعنوانه: العنوان قد يتكرر في صفحات مختلفة بجمل مختلفة («أوامر البيع» مؤشرًا في صفحة
    /// وجدولًا في أخرى)، فالظهور رقم n للعنوان في اللوحة يقابل الظهور رقم n في العقد (اللوحة تُبنى بترتيب النموذج نفسه)،
    /// وما زاد يأخذ آخر ظهور.
    /// </summary>
    internal static TemplateDataWidget? MatchWidget(TemplateDataContract contract, string title, int occurrence)
    {
        TemplateDataWidget? last = null;
        var i = 0;
        foreach (var cw in contract.Widgets)
        {
            if (!string.Equals(cw.Title, title, StringComparison.Ordinal)) continue;
            if (i++ == occurrence) return cw;
            last = cw;
        }
        return last;
    }

    /// <summary>يبدّل في جملة العقد كل <c>{key}</c> (خارج النصوص المقتبسة) بالاسم المؤهَّل لجدول صفحة البيانات.</summary>
    internal static string Bind(string sql, IReadOnlyDictionary<string, string> qualified)
    {
        var sb = new System.Text.StringBuilder(sql.Length + 64);
        var inString = false;
        for (var i = 0; i < sql.Length; i++)
        {
            var ch = sql[i];
            if (ch == '\'') { inString = !inString; sb.Append(ch); continue; }
            if (!inString && ch == '{')
            {
                var end = sql.IndexOf('}', i + 1);
                if (end > i && qualified.TryGetValue(sql[(i + 1)..end], out var name)) { sb.Append(name); i = end; continue; }
            }
            sb.Append(ch);
        }
        return sb.ToString();
    }

    /// <summary>سبب عدم إمكان تشغيل عنصر العقد الآن (جدول بلا مصدر أو عمود بلا مقابل)، أو null إن كان جاهزًا.</summary>
    internal static string? PendingReason(TemplateDataContract contract, TemplateDataWidget cw,
        IReadOnlyDictionary<string, DashboardContractTable> links)
    {
        foreach (var key in TemplateDataContracts.TablesOf(cw.Sql))
        {
            var name = contract.Tables.FirstOrDefault(t => t.Key == key)?.Name ?? key;
            if (!links.TryGetValue(key, out var link) || !link.IsReady)
                return $"بيانات «{name}» غير موجودة في مصادرك — اربطها بملف أو اكتبها من «🗄️ البيانات».";
            if (link.IsManual && link.Rows == 0)
                return $"بيانات «{name}» غير موجودة في مصادرك — اكتبها أو ارفعها من Excel في «🗄️ البيانات».";
        }
        foreach (var (key, column) in TemplateDataContracts.ColumnsOf(contract, cw))
        {
            // الجدول المكتوب يدويًا كل أعمدته متاحة للكتابة.
            if (links[key].IsManual) continue;
            if (!links[key].HasColumn(column))
            {
                var name = contract.Tables.First(t => t.Key == key).Name;
                return $"«{column}» غير موجود في مصدر «{name}» — اختر له عمودًا من «🗄️ البيانات».";
            }
        }
        return null;
    }

    /// <param name="strict">كل عناصر النموذج تُحسب من صفحة البيانات وحدها: ما لا يمكن حسابه يصير «بلا بيانات» بسببه حتى لو كان
    /// يعرض بيانات من مكان آخر (البناء من النموذج، ونقل لوحة قديمة إلى صفحة النموذج).</param>
    public async Task<ContractApplyResult> ApplyAsync(DashboardHistoryEntry entry, TemplateDataContract contract, CancellationToken ct, bool strict = false)
    {
        var pending = new List<ContractPending>();
        var warnings = new List<string>();
        JsonArray widgets;
        try { widgets = JsonNode.Parse(string.IsNullOrWhiteSpace(entry.WidgetsJson) ? "[]" : entry.WidgetsJson) as JsonArray ?? new JsonArray(); }
        catch (JsonException) { return new ContractApplyResult(0, pending, new[] { "بيانات اللوحة تالفة." }, 0, null, null); }

        var links = (await _store.ListForHistoryAsync(entry.Id, ct)).ToDictionary(t => t.TableKey, StringComparer.Ordinal);
        var displayOf = links.Values.ToDictionary(t => t.TableKey, t => _store.DisplayName(t), StringComparer.Ordinal);
        var qualified = links.Values.ToDictionary(t => t.TableKey, t => _store.QualifiedName(t), StringComparer.Ordinal);
        var ours = new HashSet<string>(displayOf.Values, StringComparer.OrdinalIgnoreCase);
        var valueMaps = ActiveMaps(links.Values);

        var selection = await _data.OwnerSelectionAsync(entry, ct);
        if (selection is null) return new ContractApplyResult(0, pending, new[] { "تعذّر العثور على صاحب بيانات اللوحة." }, 0, null, null);

        // سياق المصادر والمخطط مرة واحدة لكل العناصر (وصفها لكل عنصر يكلّف ثانية أو أكثر على كيان فيه ملفات كثيرة).
        WidgetQueryService.QueryScope? scope = null;
        var applied = 0;
        var seen = new Dictionary<string, int>(StringComparer.Ordinal);
        foreach (var node in widgets)
        {
            if (node is not JsonObject w) continue;
            var title = Str(w["templateTitle"]) ?? Str(w["title"]);
            if (title is null) continue;
            seen[title] = seen.TryGetValue(title, out var k) ? k + 1 : 0;
            var cw = MatchWidget(contract, title, seen[title]);
            if (cw is null) continue;

            var currentTable = w["query"] is JsonObject q0 ? Str(q0["table"]) : null;
            var driven = currentTable is not null && ours.Contains(currentTable);
            var isNoData = w["noData"] is JsonValue nv && nv.TryGetValue<bool>(out var nd) && nd;

            var reason = PendingReason(contract, cw, links);
            if (reason is not null)
            {
                pending.Add(new ContractPending(cw.Title, reason));
                // عنصر كان يُحسب من صفحة البيانات (أو بلا بيانات أصلًا) يصير «بلا بيانات» بالسبب؛ غيره يبقى كما هو.
                if (strict || driven || isNoData)
                {
                    w["noData"] = true; w["missingReason"] = reason; w["data"] = new JsonArray();
                    w.Remove("query");
                }
                continue;
            }

            // مقابلة القيم تُطبَّق على الجملة لا على البيانات: «المكسوبة» تُقرأ «Won» عند هذا العميل.
            var sql = ContractValues.Canonicalize(Bind(cw.Sql, qualified), valueMaps);
            List<object> rows;
            try
            {
                scope ??= await _widgets.PrepareScopeAsync(selection, ct);
                var result = await _widgets.ExecuteSqlFilterAsync(displayOf[cw.Table], sql, null, selection, scope, ct);
                rows = result.Data as List<object> ?? new List<object>();
            }
            catch (Exception ex) when (ex is WidgetQueryValidationException or System.Data.Common.DbException)
            {
                _logger.LogWarning(ex, "تعذّر تشغيل عنصر النموذج «{Title}» على صفحة البيانات", cw.Title);
                warnings.Add($"«{cw.Title}»: تعذّر حسابه من صفحة البيانات ({ex.Message}).");
                if (strict)
                {
                    w["noData"] = true; w["missingReason"] = "تعذّر حسابه من صفحة البيانات."; w["data"] = new JsonArray(); w.Remove("query");
                    pending.Add(new ContractPending(cw.Title, "تعذّر حسابه من صفحة البيانات."));
                }
                continue;
            }

            w["templateTitle"] ??= cw.Title;
            w["type"] = cw.Type;
            w["query"] = new JsonObject { ["table"] = displayOf[cw.Table], ["sql"] = sql };
            var mainLink = links[cw.Table];
            var mainName = contract.Tables.FirstOrDefault(t => t.Key == cw.Table)?.Name ?? cw.Table;
            // الجملة الأولى «مصدر البيانات» والباقي «طريقة الحساب» في نافذة ⓘ: وصف مقروء للجملة نفسها (ContractFormula)
            var method = ContractFormula.Describe(cw.Sql, cw.Type, contract.Tables.ToDictionary(t => t.Key, t => t.Name));
            w["source"] = (mainLink.IsManual
                ? $"من صفحة بيانات النموذج: جدول «{mainName}» المكتوب يدويًا في اللوحة."
                : $"من صفحة بيانات النموذج: جدول «{mainName}» المملوء من «{mainLink.SourceNames}».")
                + (string.IsNullOrEmpty(method) ? "" : " " + method);
            w["data"] = JsonSerializer.SerializeToNode(rows.Select(r => ((IDictionary<string, object?>)r)
                .ToDictionary(kv => kv.Key, kv => kv.Value)).ToList());
            SetOrRemove(w, "xKey", cw.XKey);
            SetOrRemove(w, "yKey", cw.YKey);
            if (cw.Series is { Count: > 0 })
                w["series"] = new JsonArray(cw.Series.Select(s => (JsonNode)new JsonObject { ["key"] = s.Key, ["label"] = s.Label }).ToArray());
            else w.Remove("series");
            w.Remove("noData"); w.Remove("missingReason");
            applied++;
        }

        // الفلاتر: فلاتر العقد على أعمدة نصية مربوطة، بقيم حقيقية؛ وتبقى فلاتر اللوحة القديمة التي ما زال عنصر يقرأ جدولها.
        JsonArray oldFilters;
        try { oldFilters = JsonNode.Parse(string.IsNullOrWhiteSpace(entry.FiltersJson) ? "[]" : entry.FiltersJson) as JsonArray ?? new JsonArray(); }
        catch (JsonException) { oldFilters = new JsonArray(); }
        var stillUsed = widgets.OfType<JsonObject>().Select(w => w["query"] is JsonObject q ? Str(q["table"]) : null)
            .Where(t => t is not null).ToHashSet(StringComparer.OrdinalIgnoreCase);
        var filters = new JsonArray();
        var contractFilters = 0;
        var filterIndex = 0;
        foreach (var f in contract.Filters)
        {
            filterIndex++; // المعرّف بترتيب الفلتر في العقد فيبقى ثابتًا مهما سقط غيره (القيم النشطة محفوظة به)
            if (!links.TryGetValue(f.Table, out var link) || !link.IsReady) continue;
            var col = contract.Tables.FirstOrDefault(t => t.Key == f.Table)?.Columns.FirstOrDefault(c => c.Name == f.Column);
            if (col is null || col.Type is not ("text" or "date" or "number")) continue;
            if (!link.HasColumn(f.Column)) continue;
            JsonObject fo;
            if (col.Type == "text")
            {
                List<string> values;
                try { values = await _store.DistinctAsync(link, f.Column, MaxFilterOptions, ct); }
                catch (System.Data.Common.DbException ex) { _logger.LogWarning(ex, "تعذّرت قراءة قيم فلتر «{Label}»", f.Label); continue; }
                if (values.Count < 2) continue;
                fo = new JsonObject
                {
                    ["id"] = $"tpl-{f.Table}-{filterIndex}",
                    ["label"] = f.Label, ["field"] = f.Column, ["table"] = displayOf[f.Table], ["type"] = "multi_select",
                    ["options"] = new JsonArray(values.Select(v => (JsonNode)new JsonObject { ["label"] = v, ["value"] = v }).ToArray()),
                    ["appliesTo"] = "dashboard",
                };
            }
            else
            {
                // فلتر مدى (تاريخ أو رقم): حدّاه من بيانات الصفحة نفسها، ويُعاد تنفيذه بلا موديل (RangeClause).
                (string Min, string Max)? range;
                try { range = await _store.RangeAsync(link, f.Column, col.Type == "date", ct); }
                catch (System.Data.Common.DbException ex) { _logger.LogWarning(ex, "تعذّرت قراءة مدى فلتر «{Label}»", f.Label); continue; }
                if (range is null || range.Value.Min == range.Value.Max) continue;
                fo = new JsonObject
                {
                    ["id"] = $"tpl-{f.Table}-{filterIndex}",
                    ["label"] = f.Label, ["field"] = f.Column, ["table"] = displayOf[f.Table],
                    ["type"] = col.Type == "date" ? "date_range" : "numeric_range",
                    ["min"] = range.Value.Min, ["max"] = range.Value.Max,
                    ["appliesTo"] = "dashboard",
                };
            }
            var prev = oldFilters.OfType<JsonObject>().FirstOrDefault(o => Str(o["label"]) == f.Label);
            if (prev is not null && Str(prev["display"]) is { } display) fo["display"] = display;
            filters.Add(fo);
            contractFilters++;
        }
        foreach (var o in oldFilters.OfType<JsonObject>())
        {
            var t = Str(o["table"]);
            if (t is null || ours.Contains(t) || !stillUsed.Contains(t)) continue;
            // فلتر قديم باسم فلتر من النموذج يُسقط حتى لا يظهر الاسم نفسه مرتين في الشريط.
            if (contract.Filters.Any(cf => cf.Label == Str(o["label"])) && filters.OfType<JsonObject>().Any(x => Str(x["label"]) == Str(o["label"]))) continue;
            filters.Add(o.DeepClone());
        }

        var widgetsText = widgets.ToJsonString();
        var filtersText = filters.ToJsonString();
        if (widgetsText != entry.WidgetsJson || filtersText != entry.FiltersJson)
        {
            await _history.UpdateContentAsync(entry.Id, entry.Summary, widgetsText, filtersText, entry.ActiveFiltersJson, ct);
            entry.WidgetsJson = widgetsText; entry.FiltersJson = filtersText;
        }
        _logger.LogInformation("صفحة بيانات النموذج {History}: شُغِّل {Applied} عنصر، {Pending} معلّق، {Filters} فلتر",
            entry.Id, applied, pending.Count, contractFilters);
        return new ContractApplyResult(applied, pending, warnings, contractFilters, widgets, filters);
    }

    private static string? Str(JsonNode? n) => n is JsonValue v && v.TryGetValue<string>(out var s) && !string.IsNullOrWhiteSpace(s) ? s : null;

    private static void SetOrRemove(JsonObject w, string name, string? value)
    {
        if (string.IsNullOrWhiteSpace(value)) w.Remove(name); else w[name] = value;
    }
}
