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
    private readonly ILogger<DashboardContractService> _logger;

    public DashboardContractService(DashboardContractStore store, DashboardDataService data, WidgetQueryService widgets,
        HistoryStore history, ILogger<DashboardContractService> logger)
    {
        _store = store; _data = data; _widgets = widgets; _history = history; _logger = logger;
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
                return $"جدول «{name}» في صفحة البيانات بلا مصدر — اربطه أو اكتب بياناته من «🗄️ البيانات».";
            if (link.IsManual && link.Rows == 0)
                return $"جدول «{name}» في صفحة البيانات فارغ — اكتب صفوفه أو ارفعها من Excel في «🗄️ البيانات».";
        }
        foreach (var (key, column) in TemplateDataContracts.ColumnsOf(contract, cw))
        {
            // الجدول المكتوب يدويًا كل أعمدته متاحة للكتابة.
            if (links[key].IsManual) continue;
            var map = links[key].Mapping();
            if (!map.TryGetValue(column, out var src) || string.IsNullOrWhiteSpace(src))
            {
                var name = contract.Tables.First(t => t.Key == key).Name;
                return $"العمود «{column}» في «{name}» بلا مقابل في مصدرك — اختر له عمودًا من «🗄️ البيانات».";
            }
        }
        return null;
    }

    public async Task<ContractApplyResult> ApplyAsync(DashboardHistoryEntry entry, TemplateDataContract contract, CancellationToken ct)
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
                if (driven || isNoData)
                {
                    w["noData"] = true; w["missingReason"] = reason; w["data"] = new JsonArray();
                    w.Remove("query");
                }
                continue;
            }

            var sql = Bind(cw.Sql, qualified);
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
