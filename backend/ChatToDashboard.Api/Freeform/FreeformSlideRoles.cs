using System.Text.Json;
using System.Text.Json.Serialization;

namespace ChatToDashboard.Api.Freeform;

/// <summary>دور شريحة في نموذج شرائح جاهز (من التصنيف الآلي): غلاف، فهرس، فاصل، مؤشرات، رسم، جدول، صورة، نص، ختام.</summary>
public sealed record SlideRole(
    [property: JsonPropertyName("role")] string Role,
    [property: JsonPropertyName("charts")] int Charts,
    [property: JsonPropertyName("kpis")] int Kpis,
    [property: JsonPropertyName("tables")] int Tables,
    [property: JsonPropertyName("title")] string? Title);

/// <summary>صلاحية نموذج شرائح لتحويل لوحة متابعة إليه: good (يتسع لعناصرها)، partial (شرائح بيانات قليلة)، none (مخطط/نصوص ثابتة).</summary>
public sealed record SlideTemplateFit(
    [property: JsonPropertyName("level")] string Level,
    [property: JsonPropertyName("reason")] string Reason,
    [property: JsonPropertyName("chartSlides")] int ChartSlides,
    [property: JsonPropertyName("chartSlots")] int ChartSlots,
    [property: JsonPropertyName("kpiSlides")] int KpiSlides,
    [property: JsonPropertyName("tableSlides")] int TableSlides,
    [property: JsonPropertyName("slides")] int Slides);

/// <summary>
/// تصنيف شرائح نماذج الشرائح الجاهزة من <c>templates/freeform/slide-roles.json</c> — يولّده السكربت
/// <c>tools/slide-roles/classify.js</c> (يرسم كل شريحة في متصفح ويعدّ رسومها وأرقامها وجداولها). يُعاد توليده بعد كل دفعة نماذج؛
/// النموذج الغائب عنه «لم يُفحص» فلا يُعلَّم مناسبًا للوحات.
/// </summary>
public static class FreeformSlideRoles
{
    public const string FileName = "slide-roles.json";
    public static readonly string[] Levels = ["good", "partial", "none"];

    private sealed record Entry(
        [property: JsonPropertyName("slides")] List<SlideRole>? Slides,
        [property: JsonPropertyName("fit")] SlideTemplateFit? Fit);
    private sealed record FileModel([property: JsonPropertyName("templates")] Dictionary<string, Entry>? Templates);

    private static IReadOnlyDictionary<string, Entry> _byKey = new Dictionary<string, Entry>();

    /// <summary>يقرأ الملف (يُستدعى عند الإقلاع). يعيد عدد النماذج المصنَّفة؛ ملف مفقود أو تالف = صفر بلا استثناء.</summary>
    public static int Load(string? webRoot)
    {
        _byKey = new Dictionary<string, Entry>();
        if (string.IsNullOrWhiteSpace(webRoot)) return 0;
        var path = Path.Combine(webRoot, FreeformFolderTemplates.RelativeRoot, FileName);
        if (!File.Exists(path)) return 0;
        try { return Use(File.ReadAllText(path)); }
        catch (Exception ex) when (ex is JsonException or IOException) { return 0; }
    }

    /// <summary>يستخدم محتوى ملف التصنيف مباشرة (للاختبارات).</summary>
    internal static int Use(string json)
    {
        var m = JsonSerializer.Deserialize<FileModel>(json);
        var d = new Dictionary<string, Entry>(StringComparer.Ordinal);
        foreach (var (k, v) in m?.Templates ?? new())
            if (v?.Fit is { } f && Levels.Contains(f.Level)) d[k] = v;
        _byKey = d;
        return d.Count;
    }

    public static SlideTemplateFit? Fit(string key) => _byKey.TryGetValue(key, out var e) ? e.Fit : null;
    public static IReadOnlyList<SlideRole> Slides(string key) => _byKey.TryGetValue(key, out var e) && e.Slides is { } s ? s : [];
}
