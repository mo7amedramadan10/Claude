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
        ILogger<DashboardContractService> logger)
    {
        _store = store; _data = data; _widgets = widgets; _history = history; _mapper = mapper; _semantics = semantics; _columns = columns; _logger = logger;
    }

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
        var mapping = link.Mapping();
        var maps = link.ValueMaps();
        var ask = new Dictionary<string, (IReadOnlyCollection<string>, IReadOnlyList<string>)>(StringComparer.Ordinal);
        foreach (var ((key, column), terms) in ContractValues.Terms(contract))
        {
            if (key != link.TableKey || !mapping.TryGetValue(column, out var src) || string.IsNullOrWhiteSpace(src)) continue;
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
                reports.Add(new ContractLinkReport(table.Key, table.Name, link.IsManual ? null : link.SourceName,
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
            var map = links[key].Mapping();
            if (!map.TryGetValue(column, out var src) || string.IsNullOrWhiteSpace(src))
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
        foreach (var node in widgets)
        {
            if (node is not JsonObject w) continue;
            var title = Str(w["templateTitle"]) ?? Str(w["title"]);
            var cw = title is null ? null : contract.Widgets.FirstOrDefault(x => string.Equals(x.Title, title, StringComparison.Ordinal));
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
            w["source"] = mainLink.IsManual
                ? $"من صفحة بيانات النموذج: جدول «{mainName}» المكتوب يدويًا في اللوحة. محسوب بجملة النموذج نفسها بلا موديل."
                : $"من صفحة بيانات النموذج: جدول «{mainName}» المملوء من «{mainLink.SourceName}». محسوب بجملة النموذج نفسها بلا موديل.";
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
            if (!link.IsManual && (!link.Mapping().TryGetValue(f.Column, out var src) || string.IsNullOrWhiteSpace(src))) continue;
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
