using System.Reflection;
using System.Text.Json;
using System.Text.Json.Serialization;
using System.Text.RegularExpressions;
using ChatToDashboard.Api.Interactive;

namespace ChatToDashboard.Api.Templates;

/// <summary>عمود في جدول من «صفحة بيانات» النموذج: اسم عربي ثابت، نوع، ومعنى اختياري من قاموس المفاهيم
/// (يُستخدم لمطابقة أعمدة مصادر العميل)، و<see cref="Values"/> حين تعتمد جمل العناصر على قيم بعينها.</summary>
public sealed class TemplateDataColumn
{
    [JsonPropertyName("name")] public string Name { get; set; } = "";
    [JsonPropertyName("type")] public string Type { get; set; } = "text";
    [JsonPropertyName("concept")] public string? Concept { get; set; }
    [JsonPropertyName("key")] public bool Key { get; set; }
    [JsonPropertyName("values")] public List<string>? Values { get; set; }
    [JsonPropertyName("note")] public string? Note { get; set; }
}

public sealed class TemplateDataTable
{
    [JsonPropertyName("key")] public string Key { get; set; } = "";
    [JsonPropertyName("name")] public string Name { get; set; } = "";
    [JsonPropertyName("grain")] public string? Grain { get; set; }
    [JsonPropertyName("columns")] public List<TemplateDataColumn> Columns { get; set; } = new();
}

public sealed class TemplateDataFilter
{
    [JsonPropertyName("label")] public string Label { get; set; } = "";
    [JsonPropertyName("table")] public string Table { get; set; } = "";
    [JsonPropertyName("column")] public string Column { get; set; } = "";
}

public sealed class TemplateDataSeries
{
    [JsonPropertyName("key")] public string Key { get; set; } = "";
    [JsonPropertyName("label")] public string Label { get; set; } = "";
}

/// <summary>عنصر من النموذج بجملته على جداول العقد: الجداول تُكتب <c>{key}</c> والأعمدة بين أقواس مربعة.</summary>
public sealed class TemplateDataWidget
{
    [JsonPropertyName("title")] public string Title { get; set; } = "";
    [JsonPropertyName("type")] public string Type { get; set; } = "table";
    [JsonPropertyName("table")] public string Table { get; set; } = "";
    [JsonPropertyName("sql")] public string Sql { get; set; } = "";
    [JsonPropertyName("xKey")] public string? XKey { get; set; }
    [JsonPropertyName("yKey")] public string? YKey { get; set; }
    [JsonPropertyName("series")] public List<TemplateDataSeries>? Series { get; set; }
}

/// <summary>
/// «عقد بيانات» نموذج لوحة: جداوله الحقيقية بأعمدتها (صفحة البيانات الثابتة للنموذج في كل الكيانات واللوحات)
/// وجملة كل عنصر محسوبة منها. ملف لكل نموذج في <c>Templates/Contracts/&lt;id&gt;.json</c>؛ والنماذج التفاعلية
/// تُشتق عقودها من عقد موفّر بياناتها (<see cref="Interactive"/> = true، بلا جمل: المحرك يقرأ الصفوف).
/// </summary>
public sealed class TemplateDataContract
{
    [JsonPropertyName("id")] public string Id { get; set; } = "";
    [JsonPropertyName("tables")] public List<TemplateDataTable> Tables { get; set; } = new();
    [JsonPropertyName("filters")] public List<TemplateDataFilter> Filters { get; set; } = new();
    [JsonPropertyName("widgets")] public List<TemplateDataWidget> Widgets { get; set; } = new();
    [JsonIgnore] public bool Interactive { get; set; }
}

/// <summary>أين يُستخدم عمود: عناوين العناصر وتسميات الفلاتر التي تقرؤه.</summary>
public sealed record TemplateColumnUsage(IReadOnlyList<string> Widgets, IReadOnlyList<string> Filters);

/// <summary>يحمّل عقود بيانات النماذج مرة واحدة عند الإقلاع ويجيب عنها بالمعرّف.</summary>
public sealed class TemplateDataContracts
{
    private static readonly Regex Bracketed = new(@"\[([^\]]+)\]", RegexOptions.Compiled);
    private static readonly Regex Placeholder = new(@"\{([a-z][a-z0-9_]*)\}", RegexOptions.Compiled);
    private static readonly Regex Literal = new(@"N?'(?:[^']|'')*'", RegexOptions.Compiled);

    private readonly Dictionary<string, TemplateDataContract> _byId = new(StringComparer.OrdinalIgnoreCase);
    public IReadOnlyList<string> Problems { get; }

    public TemplateDataContracts(IEnumerable<IInteractiveDataProvider> providers, ILogger<TemplateDataContracts> logger)
        : this(Path.Combine(AppContext.BaseDirectory, "Templates", "Contracts"), providers)
    {
        logger.LogInformation("Template data contracts: {Count} loaded, {Problems} rejected", _byId.Count, Problems.Count);
        foreach (var p in Problems) logger.LogWarning("Template data contract rejected: {Problem}", p);
    }

    internal TemplateDataContracts(string folder, IEnumerable<IInteractiveDataProvider>? providers = null)
    {
        var problems = new List<string>();
        if (Directory.Exists(folder))
        {
            foreach (var file in Directory.EnumerateFiles(folder, "*.json").OrderBy(f => f, StringComparer.Ordinal))
            {
                try
                {
                    var c = JsonSerializer.Deserialize<TemplateDataContract>(File.ReadAllText(file));
                    var problem = c is null ? "ملف فارغ" : Validate(c, Path.GetFileNameWithoutExtension(file));
                    if (problem is null) _byId[c!.Id] = c;
                    else problems.Add($"{Path.GetFileName(file)}: {problem}");
                }
                catch (JsonException ex) { problems.Add($"{Path.GetFileName(file)}: {ex.Message}"); }
            }
        }
        // عقود نماذج المجلدات (Templates/Dashboards) — مُتحقَّق منها في المحمِّل نفسه
        foreach (var c in DashboardFolderTemplates.Contracts)
            _byId.TryAdd(c.Id, c);
        foreach (var p in providers ?? Array.Empty<IInteractiveDataProvider>())
        {
            if (_byId.ContainsKey(p.TemplateId)) continue;
            if (FromProvider(p) is { } c) _byId[c.Id] = c;
        }
        Problems = problems;
    }

    public int Count => _byId.Count;
    public IEnumerable<string> Ids => _byId.Keys;
    public TemplateDataContract? Find(string? id) => id is not null && _byId.TryGetValue(id, out var c) ? c : null;

    /// <summary>فحص بنيوي فقط (الجمل نفسها مُتحقَّق منها على SQL Server عند التأليف).</summary>
    internal static string? Validate(TemplateDataContract c, string fileId)
    {
        if (!string.Equals(c.Id, fileId, StringComparison.Ordinal)) return "id لا يطابق اسم الملف";
        if (c.Tables.Count == 0) return "بلا جداول";
        var keys = new HashSet<string>(StringComparer.Ordinal);
        foreach (var t in c.Tables)
        {
            if (!Regex.IsMatch(t.Key, "^[a-z][a-z0-9_]{0,30}$") || !keys.Add(t.Key)) return $"مفتاح جدول غير صالح أو مكرر: {t.Key}";
            if (string.IsNullOrWhiteSpace(t.Name) || t.Columns.Count == 0) return $"{t.Key}: اسم وأعمدة مطلوبة";
            var names = new HashSet<string>(StringComparer.Ordinal);
            foreach (var col in t.Columns)
            {
                if (string.IsNullOrWhiteSpace(col.Name) || col.Name.IndexOfAny(new[] { '[', ']', '\'', '"', '{', '}' }) >= 0 || !names.Add(col.Name))
                    return $"{t.Key}: عمود غير صالح أو مكرر «{col.Name}»";
                if (col.Type is not ("text" or "number" or "date")) return $"{t.Key}.{col.Name}: نوع غير معروف";
            }
        }
        foreach (var w in c.Widgets)
        {
            if (string.IsNullOrWhiteSpace(w.Title) || string.IsNullOrWhiteSpace(w.Sql)) return "عنصر بلا عنوان أو جملة";
            var used = TablesOf(w.Sql);
            if (used.Count == 0 || used.Any(k => !keys.Contains(k)) || !used.Contains(w.Table)) return $"«{w.Title}»: جدول غير معرَّف في العقد";
        }
        foreach (var f in c.Filters)
            if (c.Tables.FirstOrDefault(t => t.Key == f.Table)?.Columns.Any(x => x.Name == f.Column) != true) return $"فلتر على عمود غير موجود: {f.Label}";
        return null;
    }

    /// <summary>مفاتيح الجداول المذكورة في جملة (<c>{key}</c>)، خارج النصوص المقتبسة.</summary>
    public static IReadOnlySet<string> TablesOf(string sql) =>
        Placeholder.Matches(Literal.Replace(sql ?? "", "''")).Select(m => m.Groups[1].Value).ToHashSet(StringComparer.Ordinal);

    /// <summary>الأعمدة (جدول، عمود) التي تقرؤها جملة عنصر: كل اسم بين قوسين مربعين يطابق عمودًا في جدول تذكره الجملة.</summary>
    public static IReadOnlyList<(string Table, string Column)> ColumnsOf(TemplateDataContract c, TemplateDataWidget w)
    {
        var bare = Literal.Replace(w.Sql ?? "", "''");
        var refs = Bracketed.Matches(bare).Select(m => m.Groups[1].Value).ToHashSet(StringComparer.Ordinal);
        var tables = TablesOf(w.Sql ?? "");
        return c.Tables.Where(t => tables.Contains(t.Key))
            .SelectMany(t => t.Columns.Where(col => refs.Contains(col.Name)).Select(col => (t.Key, col.Name))).ToList();
    }

    /// <summary>لكل (جدول، عمود): العناصر والفلاتر التي تستخدمه — أساس «العنصر المحذوف من اللوحة تُحذف أعمدته من البيانات».</summary>
    public static IReadOnlyDictionary<(string Table, string Column), TemplateColumnUsage> Usage(TemplateDataContract c)
    {
        var widgets = new Dictionary<(string, string), List<string>>();
        foreach (var w in c.Widgets)
            foreach (var key in ColumnsOf(c, w))
            {
                if (!widgets.TryGetValue(key, out var list)) widgets[key] = list = new List<string>();
                if (!list.Contains(w.Title)) list.Add(w.Title);
            }
        var result = new Dictionary<(string, string), TemplateColumnUsage>();
        foreach (var t in c.Tables)
            foreach (var col in t.Columns)
                result[(t.Key, col.Name)] = new TemplateColumnUsage(
                    widgets.GetValueOrDefault((t.Key, col.Name)) ?? new List<string>(),
                    c.Filters.Where(f => f.Table == t.Key && f.Column == col.Name).Select(f => f.Label).ToList());
        return result;
    }

    /// <summary>عقد نموذج تفاعلي من عقد موفّر بياناته (حقل <c>Contract</c> الساكن الخاص في كل موفّر).</summary>
    private static TemplateDataContract? FromProvider(IInteractiveDataProvider provider)
    {
        var field = provider.GetType().GetField("Contract", BindingFlags.Static | BindingFlags.NonPublic | BindingFlags.Public);
        if (field?.GetValue(null) is not IReadOnlyList<InteractiveTableContract> tables || tables.Count == 0) return null;
        return new TemplateDataContract
        {
            Id = provider.TemplateId,
            Interactive = true,
            Tables = tables.Select(t => new TemplateDataTable
            {
                Key = t.Key,
                Name = t.Key,
                Grain = t.Description + (t.Required ? "" : " (اختياري)"),
                Columns = t.Columns.Select(col => new TemplateDataColumn
                {
                    Name = col.Key,
                    Type = "text",
                    Note = col.Description + (col.Required ? "" : " (اختياري)"),
                }).ToList(),
            }).ToList(),
        };
    }
}
