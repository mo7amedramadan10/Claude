using System.Globalization;
using System.Text;
using System.Text.Json;
using System.Text.Json.Nodes;
using System.Text.RegularExpressions;
using ChatToDashboard.Api.Llm;
using ChatToDashboard.Api.Users;

namespace ChatToDashboard.Api.Freeform;

/// <summary>خانة نص في الشرائح المركّبة: عنوان شريحة أو نص وصفي من نص القالب، بطوله الأقصى المسموح.</summary>
public sealed record SlideTextSlot(string Id, int Slide, string Kind, string Text, int Max, string? Near = null);
/// <summary>شريحة في العرض المركّب: ترتيبها ودورها وعنوانها الحالي وعناوين عناصر اللوحة الموضوعة عليها.</summary>
public sealed record SlideTextSlide(int N, string Role, string? Title, List<string>? Widgets);
/// <summary>بيانات عنصر من اللوحة كما نُفّذ في التجهيز: عنوانه وصفوف نتيجته.</summary>
public sealed record SlideTextData(string Title, JsonArray Rows);

/// <summary>
/// المرحلة 3 من «تحويل اللوحة إلى شرائح»: الموديل يكتب عناوين الشرائح ونصوصها الوصفية **من بيانات اللوحة وحدها**، بطول نص القالب،
/// في نداء واحد بلا أدوات. التصميم والأرقام المربوطة لا تصل إليه أصلًا (المُركِّب يرسل الخانات النصية فقط). الرد لا يُوثق به: كل نص
/// يُقصر على حده عند حدود كلمة، وأي رقم فيه لا يقابله رقم في البيانات يُرفض (تبقى الخانة على حالها)، والنص الفارغ = إخفاء الخانة
/// (بيانات تواصل أو حقل لا يخص اللوحة).
/// </summary>
public sealed class FreeformSlideTexts
{
    private readonly LlmRouter _router;
    public FreeformSlideTexts(LlmRouter router) { _router = router; }

    public const int MaxSlots = 160;
    private const int MaxDataChars = 14000;

    internal static readonly string SystemPrompt = """
        أنت تكتب نصوص عرض شرائح بُني من لوحة متابعة. الشرائح جاهزة: رسومها ومؤشراتها مربوطة بالبيانات ولا تراها ولا تغيّرها.
        مهمتك نص كل خانة مذكورة فقط (عنوان شريحة أو نص وصفي كان نصًا تجريبيًا في القالب).
        القواعد:
        - اكتب بلغة العرض المذكورة، بأسلوب تقرير إداري موجز.
        - لا تتجاوز "max" حرفًا لأي خانة (المساحة محدودة بتصميم القالب)، وقارب طول النص الأصلي.
        - "title": عنوان قصير للشريحة يلخّص ما عليها (يجوز أن يكون خلاصة مثل «الإنفاق الفعلي أعلى من المخطط»).
        - "body": جملة أو جملتان عن عناصر الشريحة نفسها مستنتجة من البيانات (أعلى/أدنى، اتجاه، مقارنة). في شريحة بلا عناصر (غلاف، محتويات، فاصل، ختام)
          اكتب ما يناسب دورها من موضوع اللوحة وعناوين صفحاتها.
        - "label": كلمة إلى ثلاث كلمات (عنوان قسم أو بند).
        - "near" (إن وُجد) اسم عنصر اللوحة الأقرب إلى الخانة في الشريحة: تسمية قصيرة بجوار رقم أو رسمة غالبًا اسمه، ونص وصفي بجوارهما يتحدث عنه.
        - كل رقم تكتبه يجب أن يكون من البيانات المعطاة (يجوز تقريبه واختصاره: 15.9 مليون، 38٪). لا تخترع رقمًا ولا نسبة ولا تاريخًا.
        - خانة لا تخص اللوحة (اسم شركة، هاتف، بريد، عنوان، اسم شخص، موقع) أو لا يوجد لها محتوى صادق: أعد لها "" فتُخفى.
        - لا تكتب وسوم HTML ولا رموز تنسيق.
        أعد JSON فقط بالشكل: {"texts": {"<id>": "<النص>", ...}}
        """;

    /// <summary>رسالة الموديل: موضوع اللوحة، الشرائح وعناصرها، البيانات المختصرة، ثم الخانات بأطوالها.</summary>
    internal static string BuildMessage(string title, string lang, IReadOnlyList<SlideTextSlide> slides, IReadOnlyList<SlideTextSlot> slots, IReadOnlyList<SlideTextData> data)
    {
        var sb = new StringBuilder();
        sb.AppendLine($"# لغة العرض: {(lang == "en" ? "الإنجليزية — اكتب كل النصوص بالإنجليزية" : "العربية")}");
        sb.AppendLine($"# موضوع اللوحة: {title}");
        sb.AppendLine();
        sb.AppendLine("# الشرائح");
        foreach (var s in slides)
            sb.AppendLine($"- شريحة {s.N} ({RoleLabel(s.Role)}){(string.IsNullOrWhiteSpace(s.Title) ? "" : $" عنوانها الحالي «{s.Title}»")}{(s.Widgets is { Count: > 0 } w ? " — عليها: " + string.Join("، ", w.Take(8).Select(x => $"«{x}»")) : "")}");
        sb.AppendLine();
        sb.AppendLine("# بيانات العناصر (أول الصفوف من كل نتيجة)");
        var used = 0;
        foreach (var d in data)
        {
            var rows = new JsonArray();
            foreach (var r in d.Rows.Take(8)) rows.Add(r?.DeepClone());
            var line = $"- «{d.Title}» ({d.Rows.Count} صف): {rows.ToJsonString(new JsonSerializerOptions { Encoder = System.Text.Encodings.Web.JavaScriptEncoder.UnsafeRelaxedJsonEscaping })}";
            if (line.Length > 1500) line = line[..1500] + "…";
            if (used + line.Length > MaxDataChars) { sb.AppendLine("- (بقية العناصر مختصرة لطولها)"); break; }
            sb.AppendLine(line); used += line.Length;
        }
        sb.AppendLine();
        sb.AppendLine("# الخانات المطلوبة (النص الحالي من القالب للإشارة إلى المقام فقط)");
        foreach (var x in slots)
            sb.AppendLine(JsonSerializer.Serialize(new { id = x.Id, slide = x.Slide, kind = x.Kind, max = x.Max, near = x.Near, current = x.Text.Length > 160 ? x.Text[..160] : x.Text },
                new JsonSerializerOptions { Encoder = System.Text.Encodings.Web.JavaScriptEncoder.UnsafeRelaxedJsonEscaping }));
        return sb.ToString();
    }

    private static string RoleLabel(string role) => role switch
    {
        "cover" => "غلاف", "kpi" => "مؤشرات", "chart" => "رسوم", "table" => "جدول", "closing" => "ختام", "agenda" => "محتويات", "divider" => "فاصل", _ => "نص",
    };

    /// <summary>يقرأ رد الموديل ويتحقق منه: الخانات المعروفة فقط، النص بلا وسوم، مقصور على حده عند حدود كلمة، وأرقامه من البيانات.</summary>
    internal static Dictionary<string, string> Parse(JsonObject? json, IReadOnlyList<SlideTextSlot> slots, IReadOnlyCollection<double> numbers, out List<string> rejected)
    {
        rejected = new List<string>();
        var result = new Dictionary<string, string>();
        if (json?["texts"] is not JsonObject texts) return result;
        var byId = slots.ToDictionary(s => s.Id, StringComparer.Ordinal);
        foreach (var (id, node) in texts)
        {
            if (!byId.TryGetValue(id, out var slot) || node is not JsonValue v || !v.TryGetValue<string>(out var raw)) continue;
            var t = Clean(raw);
            if (t.Length > 0 && !NumbersGrounded(t, numbers)) { rejected.Add(id); continue; }
            result[id] = Fit(t, slot.Max);
        }
        return result;
    }

    internal static string Clean(string s)
    {
        s = Regex.Replace(s ?? "", "<[^>]*>", "");
        s = s.Replace("**", "").Replace("__", "");
        s = Regex.Replace(s, @"[ \t\r\n]+", " ").Trim();
        return s.Trim('"', '«', '»').Trim();
    }

    /// <summary>يقصر النص على <paramref name="max"/> حرفًا عند آخر حد كلمة (بلا قطع كلمة) مع «…».</summary>
    internal static string Fit(string t, int max)
    {
        max = Math.Max(4, max);
        if (t.Length <= max) return t;
        var cut = t[..max];
        var sp = cut.LastIndexOf(' ');
        if (sp > max / 2) cut = cut[..sp];
        return cut.TrimEnd(' ', '،', ',', '.', '-', '–', ':', '؛') + "…";
    }

    private static readonly Regex NumRx = new(@"\d+(?:[.,]\d+)*", RegexOptions.Compiled);

    internal static string LatinDigits(string s)
    {
        var sb = new StringBuilder(s.Length);
        foreach (var c in s)
        {
            if (c >= '٠' && c <= '٩') sb.Append((char)('0' + (c - '٠')));
            else if (c >= '۰' && c <= '۹') sb.Append((char)('0' + (c - '۰')));
            else if (c == '٫') sb.Append('.');
            else if (c == '٬') sb.Append(',');
            else sb.Append(c);
        }
        return sb.ToString();
    }

    /// <summary>كل رقم في النص يقابله رقم في البيانات (بفارق 6٪، مع الاختصار بالآلاف/الملايين/المليارات أو كنسبة مئوية)؛ الأعداد الصغيرة
    /// (≤ 12) والسنة الحالية وما يجاورها مقبولة.</summary>
    internal static bool NumbersGrounded(string text, IReadOnlyCollection<double> numbers)
    {
        foreach (Match m in NumRx.Matches(LatinDigits(text)))
        {
            var tok = m.Value;
            // 1,234,567 فواصل آلاف؛ 3,5 كسر أوروبي نادر يُعامل كسرًا
            var norm = Regex.IsMatch(tok, @"^\d{1,3}(,\d{3})+(\.\d+)?$") ? tok.Replace(",", "") : tok.Replace(",", ".");
            if (!double.TryParse(norm, NumberStyles.Float, CultureInfo.InvariantCulture, out var x)) return false;
            if (x <= 12 && Math.Abs(x - Math.Round(x)) < 1e-9) continue;
            var year = DateTime.UtcNow.Year;
            if (x >= year - 2 && x <= year + 1 && Math.Abs(x - Math.Round(x)) < 1e-9) continue;
            if (!numbers.Any(v => Near(v, x))) return false;
        }
        return true;
    }

    private static bool Near(double v, double x)
    {
        foreach (var k in new[] { 1d, 1e3, 1e6, 1e9, 0.01, 100 })
        {
            var y = x * k;
            var d = Math.Abs(v - y);
            if (d <= Math.Max(Math.Abs(v), Math.Abs(y)) * 0.06 || d < 0.51 && k == 1) return true;
        }
        return false;
    }

    /// <summary>كل الأرقام في صفوف النتائج (القيم الرقمية والنصوص التي هي أرقام).</summary>
    internal static List<double> NumbersOf(IEnumerable<SlideTextData> data)
    {
        var list = new List<double>();
        void Walk(JsonNode? n)
        {
            switch (n)
            {
                case JsonObject o: foreach (var (_, c) in o) Walk(c); break;
                case JsonArray a: foreach (var c in a) Walk(c); break;
                case JsonValue v:
                    if (v.TryGetValue<double>(out var d)) list.Add(d);
                    else if (v.TryGetValue<string>(out var s) && double.TryParse(LatinDigits(s).Replace(",", ""), NumberStyles.Float, CultureInfo.InvariantCulture, out var p)) list.Add(p);
                    break;
            }
        }
        foreach (var d in data) Walk(d.Rows);
        return list;
    }

    public sealed record WriteResult(Dictionary<string, string> Texts, List<string> Rejected);

    public async Task<WriteResult> WriteAsync(string title, string lang, IReadOnlyList<SlideTextSlide> slides, IReadOnlyList<SlideTextSlot> slots, IReadOnlyList<SlideTextData> data, AnalyticsTools.SourceContext context, AppUser? user, CancellationToken ct)
    {
        var llm = await _router.ResolveStagedAsync(ct) ?? throw new InvalidOperationException("لا يوجد مزوّد موديل مهيأ — اضبط مفاتيح الموديلات من الإعدادات.");
        var shortTitle = title.Length > 40 ? title[..40] + "…" : title;
        var call = new StagedCall($"[تحويل لوحة] {shortTitle} — نصوص الشرائح", SystemPrompt, BuildMessage(title, lang, slides, slots, data), null, context, 2, false, user);
        var res = await llm.RunStagedAsync(call, ct);
        var texts = Parse(res.Json, slots, NumbersOf(data), out var rejected);
        return new WriteResult(texts, rejected);
    }
}
