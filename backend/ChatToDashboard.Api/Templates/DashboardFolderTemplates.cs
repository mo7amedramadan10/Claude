using System.Globalization;
using System.Text.Json;
using System.Text.Json.Serialization;
using System.Text.RegularExpressions;

namespace ChatToDashboard.Api.Templates;

/// <summary>صفحة في نموذج لوحة مسلَّم كمجلد.</summary>
public sealed class FolderDashboardPage
{
    [JsonPropertyName("name")] public string Name { get; set; } = "";
    [JsonPropertyName("widgets")] public List<FolderDashboardWidget> Widgets { get; set; } = new();
}

/// <summary>عنصر في نموذج لوحة مسلَّم كمجلد: حقول عنصر العقد نفسها + العرض والشكل وعيّنة المعاينة.</summary>
public sealed class FolderDashboardWidget
{
    [JsonPropertyName("title")] public string Title { get; set; } = "";
    [JsonPropertyName("type")] public string Type { get; set; } = "";
    [JsonPropertyName("span")] public int Span { get; set; }
    [JsonPropertyName("table")] public string Table { get; set; } = "";
    [JsonPropertyName("sql")] public string Sql { get; set; } = "";
    [JsonPropertyName("xKey")] public string? XKey { get; set; }
    [JsonPropertyName("yKey")] public string? YKey { get; set; }
    [JsonPropertyName("series")] public List<TemplateDataSeries>? Series { get; set; }
    [JsonPropertyName("look")] public JsonElement? Look { get; set; }
    [JsonPropertyName("sample")] public JsonElement? Sample { get; set; }
}

/// <summary>ملف <c>dashboard.json</c> كما تعرّفه docs/dashboard-template-spec.md.</summary>
public sealed class FolderDashboardDef
{
    [JsonPropertyName("id")] public string Id { get; set; } = "";
    [JsonPropertyName("category")] public string Category { get; set; } = "";
    [JsonPropertyName("name")] public string Name { get; set; } = "";
    [JsonPropertyName("nameEn")] public string? NameEn { get; set; }
    [JsonPropertyName("description")] public string Description { get; set; } = "";
    [JsonPropertyName("descriptionEn")] public string? DescriptionEn { get; set; }
    [JsonPropertyName("similar")] public List<string>? Similar { get; set; }
    [JsonPropertyName("tables")] public List<TemplateDataTable> Tables { get; set; } = new();
    [JsonPropertyName("filters")] public List<TemplateDataFilter> Filters { get; set; } = new();
    [JsonPropertyName("pages")] public List<FolderDashboardPage> Pages { get; set; } = new();
}

public sealed record DashboardFolderLoad(IReadOnlyList<FolderDashboardDef> Defs, IReadOnlyList<string> Rejected);

/// <summary>
/// نماذج «لوحات المتابعة» المسلَّمة كمجلدات (Templates/Dashboards/&lt;id&gt;/dashboard.json — العقد في
/// docs/dashboard-template-spec.md). من كل ملف تُشتق ثلاثة أشياء بلا كتابة كود: بطاقة الكتالوج
/// (<see cref="ToTemplate"/> تُلحق بـ<see cref="BuiltinTemplates.Dashboards"/>)، وعقد صفحة البيانات
/// (<see cref="ToContract"/> يُسجَّل في <see cref="TemplateDataContracts"/>)، ومدخل المعاينة التوضيحية بصيغة
/// dash-library.js (<see cref="PreviewEntry"/>، يُقدَّم عند الطلب من GET /api/templates/{id}/preview).
/// الملف المخالف يُرفض بسببه ويُسجَّل في السجل عند الإقلاع، ولا يوقفه.
/// </summary>
public static class DashboardFolderTemplates
{
    public static readonly HashSet<string> Categories = new(StringComparer.Ordinal)
    {
        "sales", "projects", "finance", "hr", "procurement", "cx", "ops", "retail", "banking", "supply", "hse", "saas",
        "health", "hospitality", "gov", "marketing", "ads", "social", "dev", "other",
    };
    public static readonly HashSet<string> WidgetTypes = new(StringComparer.Ordinal)
    {
        "kpi", "bar", "line", "pie", "funnel", "table", "radial-gauge", "treemap", "scatter", "progress-table",
    };
    private static readonly Regex IdRx = new("^db-[a-z0-9]+(-[a-z0-9]+)*$", RegexOptions.Compiled);
    private static readonly JsonSerializerOptions ReadOptions = new() { ReadCommentHandling = JsonCommentHandling.Skip, AllowTrailingCommas = true };

    public static string DefaultFolder => Path.Combine(AppContext.BaseDirectory, "Templates", "Dashboards");

    private static readonly Lazy<DashboardFolderLoad> _loaded = new(() => Load(DefaultFolder));
    public static DashboardFolderLoad Loaded => _loaded.Value;

    private static readonly Lazy<Dictionary<string, FolderDashboardDef>> _byId = new(() =>
        Loaded.Defs.ToDictionary(d => d.Id, StringComparer.OrdinalIgnoreCase));

    public static IReadOnlyList<BuiltinDashboardTemplate> Items => Loaded.Defs.Select(ToTemplate).ToList();
    public static IEnumerable<TemplateDataContract> Contracts => Loaded.Defs.Select(ToContract);
    public static FolderDashboardDef? Find(string? id) => id is not null && _byId.Value.TryGetValue(id, out var d) ? d : null;
    public static bool IsFolderTemplate(string? id) => Find(id) is not null;

    public static DashboardFolderLoad Load(string folder)
    {
        var defs = new List<FolderDashboardDef>();
        var rejected = new List<string>();
        if (!Directory.Exists(folder)) return new(defs, rejected);
        var ids = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
        foreach (var dir in Directory.EnumerateDirectories(folder).OrderBy(d => d, StringComparer.Ordinal))
        {
            var name = Path.GetFileName(dir);
            var file = Path.Combine(dir, "dashboard.json");
            if (!File.Exists(file)) continue;
            try
            {
                var def = JsonSerializer.Deserialize<FolderDashboardDef>(File.ReadAllText(file), ReadOptions);
                var problem = def is null ? "ملف فارغ" : Validate(def, name);
                if (problem is null && !ids.Add(def!.Id)) problem = "معرّف مكرر";
                if (problem is null) defs.Add(def!);
                else rejected.Add($"{name}: {problem}");
            }
            catch (JsonException ex) { rejected.Add($"{name}: JSON غير صالح — {ex.Message}"); }
        }
        return new(defs, rejected);
    }

    /// <summary>فحص بنيوي يكفي لقبول الملف في المنصة؛ المدقّق الكامل للمؤلفين في tools/dashboard-templates/validate.py.</summary>
    internal static string? Validate(FolderDashboardDef d, string folderName)
    {
        if (!IdRx.IsMatch(d.Id)) return "المعرّف يجب أن يبدأ بـ db- وبأحرف لاتينية صغيرة";
        if (!string.Equals(d.Id, folderName, StringComparison.Ordinal)) return "المعرّف لا يساوي اسم المجلد";
        if (!Categories.Contains(d.Category)) return $"تصنيف غير معروف «{d.Category}»";
        if (string.IsNullOrWhiteSpace(d.Name)) return "name مطلوب";
        if (d.Pages.Count == 0) return "بلا صفحات";
        foreach (var p in d.Pages)
        {
            if (string.IsNullOrWhiteSpace(p.Name)) return "صفحة بلا اسم";
            if (p.Widgets.Count == 0) return $"الصفحة «{p.Name}» بلا عناصر";
            var titles = new HashSet<string>(StringComparer.Ordinal);
            foreach (var w in p.Widgets)
            {
                if (!WidgetTypes.Contains(w.Type)) return $"نوع غير مسموح «{w.Type}» في «{w.Title}»";
                if (!titles.Add(w.Title)) return $"عنوان مكرر في الصفحة «{p.Name}»: «{w.Title}»";
            }
        }
        return TemplateDataContracts.Validate(ToContract(d), d.Id);
    }

    public static TemplateDataContract ToContract(FolderDashboardDef d) => new()
    {
        Id = d.Id,
        Tables = d.Tables,
        Filters = d.Filters,
        Widgets = d.Pages.SelectMany(p => p.Widgets).Select(w => new TemplateDataWidget
        {
            Title = w.Title, Type = w.Type, Table = w.Table, Sql = w.Sql, XKey = w.XKey, YKey = w.YKey, Series = w.Series,
        }).ToList(),
    };

    public static BuiltinDashboardTemplate ToTemplate(FolderDashboardDef d)
    {
        var widgets = d.Pages.SelectMany(p => p.Widgets.Select(w => new BuiltinDashboardWidgetSpec(w.Type, w.Title, Page: p.Name))).ToArray();
        var pages = d.Pages.Count;
        var tables = string.Join("، ", d.Tables.Select(t => $"«{t.Name}» ({t.Grain ?? "صف لكل سجل"})"));
        var prompt =
            $"ابنِ «{d.Name}» من {{{{sources}}}}، وتتكون من {pages} {(pages == 1 ? "صفحة" : "صفحات")} بالعناصر التالية:\n{{{{widgets}}}}\n" +
            $"- الهدف: {d.Description}\n" +
            $"- البيانات على مستوى السجل: {tables}. اشتق كل العناصر منها بالتجميع حتى تبقى الأرقام متسقة بين الصفحات، " +
            "ولا تختلق رقمًا لا يوجد عمود له.";
        return new BuiltinDashboardTemplate(d.Id, "a", d.Category, d.Name, false, d.Description,
            d.Tables.Select(t => t.Name).ToArray(), widgets, prompt);
    }

    // ---------- مدخل المعاينة التوضيحية بصيغة dash-library.js (يرسمه dash-render.js) ----------

    /// <summary>يحوّل عيّنة كل عنصر (أرقام توضيحية من التسليم) إلى عنصر يرسمه محرّك المعرض. ما لا يقبل فيه المحرّك قيمًا
    /// صريحة (الخطوط، الأعمدة المتعددة، الدوائر) يأخذ التسميات وحدها والمحرّك يولّد أرقامًا توضيحية — والمعاينة كلها توضيحية أصلًا.</summary>
    public static Dictionary<string, object?> PreviewEntry(FolderDashboardDef d)
    {
        var pages = d.Pages.Select(p => new Dictionary<string, object?>
        {
            ["n"] = p.Name,
            ["w"] = p.Widgets.Select(PreviewWidget).ToList(),
        }).ToList();
        return new Dictionary<string, object?>
        {
            ["id"] = d.Id, ["cat"] = d.Category, ["name"] = d.Name, ["en"] = d.NameEn ?? "", ["desc"] = d.Description,
            ["sources"] = d.Tables.Select(t => t.Name).ToList(),
            ["f"] = PreviewFilters(d),
            ["p"] = pages,
            ["prompt"] = "",
        };
    }

    private static List<object> PreviewFilters(FolderDashboardDef d)
    {
        var list = new List<object>();
        foreach (var f in d.Filters)
        {
            var col = d.Tables.FirstOrDefault(t => t.Key == f.Table)?.Columns.FirstOrDefault(c => c.Name == f.Column);
            if (col is null || col.Type != "text") continue;
            List<string>? values = col.Values is { Count: > 0 } ? col.Values : null;
            if (values is null)
            {
                foreach (var w in d.Pages.SelectMany(p => p.Widgets))
                {
                    if (w.XKey != f.Column && !(w.Type is "pie" or "funnel" or "treemap" && Mentions(w.Sql, f.Column))) continue;
                    var x = Strings(Prop(w.Sample, "x"));
                    if (x.Count >= 2) { values = x; break; }
                }
            }
            if (values is { Count: >= 2 }) list.Add(new object[] { f.Label, values.Take(8).ToList() });
            if (list.Count >= 5) break;
        }
        return list;
    }

    private static bool Mentions(string sql, string column) => sql.Contains("[" + column + "] AS label", StringComparison.Ordinal);

    internal static Dictionary<string, object?> PreviewWidget(FolderDashboardWidget w)
    {
        var s = w.Sample;
        var o = new Dictionary<string, object?> { ["ti"] = w.Title };
        if (w.Span is > 0 and <= 12) o["sp"] = w.Span;
        var x = Strings(Prop(s, "x"));
        switch (w.Type)
        {
            case "kpi":
                o["t"] = "kpi";
                o["v"] = Text(Prop(s, "value")) ?? "—";
                if (Text(Prop(s, "unit")) is { Length: > 0 } u) o["u"] = u;
                break;
            case "bar":
            {
                var series = Prop(s, "series") is { ValueKind: JsonValueKind.Array } sa ? sa.EnumerateArray().Select(Numbers).ToList() : new List<List<double>>();
                var horizontal = Text(Prop(w.Look, "orientation")) == "horizontal";
                var stacked = Prop(w.Look, "stacked") is { ValueKind: JsonValueKind.True };
                o["x"] = x;
                if (series.Count <= 1)
                {
                    o["t"] = horizontal ? "hbars" : "bars";
                    if (series.Count == 1 && series[0].Count == x.Count) o["vals"] = series[0];
                    o["ns"] = true;
                }
                else
                {
                    o["t"] = stacked ? "stacked" : "grouped";
                    o["s"] = (w.Series ?? new()).Select(r => string.IsNullOrWhiteSpace(r.Label) ? r.Key : r.Label).Take(4).ToList();
                    o["b"] = Math.Round(series.SelectMany(v => v).DefaultIfEmpty(100).Max(), 2);
                }
                if (Text(Prop(s, "unit")) is { Length: > 0 } bu) o["u"] = bu;
                break;
            }
            case "line":
                o["t"] = Prop(w.Look, "area") is { ValueKind: JsonValueKind.True } ? "area" : "line";
                o["x"] = x;
                if (w.Series is { Count: > 1 }) o["s"] = w.Series.Select(r => string.IsNullOrWhiteSpace(r.Label) ? r.Key : r.Label).Take(4).ToList();
                break;
            case "pie":
            {
                o["t"] = "donut";
                o["x"] = x;
                var v = Numbers(Prop(s, "values"));
                if (v.Count > 0) o["tot"] = Format(v.Sum());
                break;
            }
            case "funnel":
            {
                o["t"] = "funnel";
                o["x"] = x;
                var v = Numbers(Prop(s, "values"));
                if (v.Count > 0) o["b"] = v[0];
                o["int"] = true;
                break;
            }
            case "treemap":
            {
                o["t"] = "hbars";
                o["x"] = x;
                var v = Numbers(Prop(s, "values"));
                if (v.Count == x.Count) o["vals"] = v;
                o["ns"] = true;
                break;
            }
            case "radial-gauge":
                o["t"] = "ring";
                if (Prop(s, "value") is { ValueKind: JsonValueKind.Number } gv) o["v"] = Math.Round(gv.GetDouble(), 1);
                if (Prop(s, "target") is { ValueKind: JsonValueKind.Number } tg) o["tg"] = tg.GetDouble();
                break;
            case "scatter":
                o["t"] = "scatter";
                o["n"] = Math.Max(12, Prop(s, "points") is { ValueKind: JsonValueKind.Array } pa ? pa.GetArrayLength() : 0);
                break;
            default: // table, progress-table
            {
                o["t"] = "table";
                var cols = Prop(s, "columns") is { ValueKind: JsonValueKind.Array } ca
                    ? ca.EnumerateArray().Select(c => Strings(c)).Where(c => c.Count > 0)
                        .Select(c => (object)new[] { c[0], c.Count > 1 && c[1] == "number" ? "n" : "l" }).ToList()
                    : new List<object>();
                var rows = Prop(s, "rows") is { ValueKind: JsonValueKind.Array } ra
                    ? ra.EnumerateArray().Select(r => r.ValueKind == JsonValueKind.Array ? r.EnumerateArray().Select(c => Text(c) ?? "").ToList() : new List<string>()).Take(8).ToList()
                    : new List<List<string>>();
                o["c"] = cols;
                o["rows"] = rows.Select((_, i) => (i + 1).ToString(CultureInfo.InvariantCulture)).ToList();
                o["vals"] = rows;
                o["n"] = rows.Count;
                break;
            }
        }
        return o;
    }

    private static JsonElement? Prop(JsonElement? e, string name) =>
        e is { ValueKind: JsonValueKind.Object } o && o.TryGetProperty(name, out var v) ? v : null;

    private static string? Text(JsonElement? e) => e?.ValueKind switch
    {
        JsonValueKind.String => e.Value.GetString(),
        JsonValueKind.Number => Format(e.Value.GetDouble()),
        _ => null,
    };

    private static List<string> Strings(JsonElement? e) =>
        e is { ValueKind: JsonValueKind.Array } a ? a.EnumerateArray().Select(x => Text(x) ?? "").ToList() : new List<string>();

    private static List<double> Numbers(JsonElement? e) =>
        e is { ValueKind: JsonValueKind.Array } a
            ? a.EnumerateArray().Where(x => x.ValueKind == JsonValueKind.Number).Select(x => x.GetDouble()).ToList()
            : new List<double>();

    private static List<double> Numbers(JsonElement e) => Numbers((JsonElement?)e);

    private static string Format(double v) =>
        Math.Abs(v - Math.Round(v)) < 1e-9 ? v.ToString("N0", CultureInfo.InvariantCulture) : v.ToString("#,0.##", CultureInfo.InvariantCulture);
}
