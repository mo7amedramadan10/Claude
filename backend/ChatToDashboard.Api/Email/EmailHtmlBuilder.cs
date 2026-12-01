using System.Net;
using System.Text;

namespace ChatToDashboard.Api.Email;

/// <summary>صورة في رسالة البريد: رابطها العام (للنسخ واللصق) ومقاسها الأصلي ورقم الشريحة/المقطع.</summary>
public sealed record EmailImage(string Url, int Width, int Height, int SourceIndex);

/// <summary>مدخلات «نسخة البريد» لتصميم.</summary>
public sealed class EmailModel
{
    public string Title { get; set; } = "";
    /// <summary>doc | slides | design | dashboard | motion.</summary>
    public string Kind { get; set; } = "design";
    public string Lang { get; set; } = "ar";
    /// <summary>ملاحظة المرسل أعلى الرسالة (نص عادي، أسطر).</summary>
    public string? Note { get; set; }
    public List<EmailImage> Images { get; set; } = new();
    /// <summary>عدد الشرائح/المشاهد في التصميم (صفر لصفحة عادية).</summary>
    public int Total { get; set; }
    public bool Truncated { get; set; }
    /// <summary>الرابط المنشور الكامل (null = غير منشور فلا زر).</summary>
    public string? OpenUrl { get; set; }
    /// <summary>شجرة النسخة النصية {tree, dir, rootBg} من <see cref="Rendering.EmailDomWalker"/> (null = الرسالة صور فقط).</summary>
    public string? BodyJson { get; set; }
    /// <summary>سطر صغير تحت الصور (مثل «الأرقام كما في…» للوحة متابعة).</summary>
    public string? Caption { get; set; }
}

/// <summary>يبني HTML رسالة بريد من صور التصميم: جداول وأنماط مضمّنة فقط (ما تعرضه Outlook وGmail)، بلا سكربت ولا SVG.
/// وملف مسودة <c>.eml</c> بالصور مضمّنة (CID) يفتحه Outlook رسالة جاهزة للإرسال.</summary>
public static class EmailHtmlBuilder
{
    public const int Width = 640;
    private const string Font = "'Segoe UI',Tahoma,Arial,sans-serif";

    private static bool En(EmailModel m) => m.Lang == "en";
    private static string E(string? s) => WebUtility.HtmlEncode(s ?? "");

    /// <summary>وصف الصورة لقارئ الشاشة ولمن يحجب بريده الصور.</summary>
    public static string AltOf(EmailModel m, EmailImage img, int position)
    {
        var paged = m.Total >= 2;
        if (m.Kind == "motion" && paged) return En(m) ? $"Scene {img.SourceIndex + 1} of {m.Total} — {m.Title}" : $"المشهد {img.SourceIndex + 1} من {m.Total} — {m.Title}";
        if (paged) return En(m) ? $"Slide {img.SourceIndex + 1} of {m.Total} — {m.Title}" : $"الشريحة {img.SourceIndex + 1} من {m.Total} — {m.Title}";
        return m.Images.Count > 1 ? (En(m) ? $"{m.Title} — part {position + 1} of {m.Images.Count}" : $"{m.Title} — الجزء {position + 1} من {m.Images.Count}") : m.Title;
    }

    public static string TruncatedText(EmailModel m)
    {
        if (m.Total >= 2)
        {
            var unit = m.Kind == "motion" ? (En(m) ? "scenes" : "مشاهد") : (En(m) ? "slides" : "شرائح");
            return En(m) ? $"Showing {m.Images.Count} of {m.Total} {unit}." : $"المعروض {m.Images.Count} من {m.Total} {unit}.";
        }
        if (m.Kind == "track") return En(m) ? "The dashboard continues — open the live link for the rest." : "للوحة بقية — افتح الرابط الحيّ لرؤيتها كاملة.";
        return En(m) ? "The page continues beyond this point." : "للصفحة بقية بعد هذا الجزء.";
    }

    public static string ButtonText(EmailModel m) => m.Kind == "track"
        ? (En(m) ? "Open the live dashboard" : "افتح اللوحة الحيّة")
        : (En(m) ? "Open the interactive version" : "افتح النسخة التفاعلية");
    public static string FooterText(EmailModel m) => En(m) ? "Prepared with Jeem" : "أُعدَّت عبر «جيم»";

    /// <summary>جسم الرسالة (مقطع HTML بلا html/body) — هو ما يُنسخ ويُلصق في رسالة جديدة. <paramref name="src"/> يحدد مصدر كل
    /// صورة: الرابط العام افتراضيًا، أو <c>cid:</c> في ملف المسودة.</summary>
    public static string BuildFragment(EmailModel m, Func<EmailImage, int, string>? src = null)
    {
        src ??= (img, _) => img.Url;
        var dir = En(m) ? "ltr" : "rtl"; var align = En(m) ? "left" : "right";
        var paged = m.Total >= 2;
        var sb = new StringBuilder();
        sb.Append($"<div dir=\"{dir}\" lang=\"{(En(m) ? "en" : "ar")}\" style=\"margin:0;padding:0;background:#F3F5F7;\">");
        sb.Append("<table role=\"presentation\" width=\"100%\" cellpadding=\"0\" cellspacing=\"0\" border=\"0\" style=\"background:#F3F5F7;border-collapse:collapse;\"><tr><td align=\"center\" style=\"padding:24px 12px;\">");
        sb.Append($"<table role=\"presentation\" width=\"{Width}\" cellpadding=\"0\" cellspacing=\"0\" border=\"0\" dir=\"{dir}\" style=\"width:{Width}px;max-width:100%;background:#FFFFFF;border:1px solid #E1E6EC;border-collapse:collapse;\">");
        var rich = RichBody(m, src);
        if (rich is null) sb.Append($"<tr><td align=\"{align}\" style=\"padding:22px 24px 8px;font-family:{Font};font-size:21px;line-height:1.5;font-weight:700;color:#12263A;text-align:{align};\">{E(m.Title)}</td></tr>");
        if (rich is not null) sb.Append("<tr><td style=\"padding:0 0 14px;font-size:0;line-height:0;\">&nbsp;</td></tr>");
        if (!string.IsNullOrWhiteSpace(m.Note))
        {
            var note = string.Join("<br>", m.Note.Trim().Replace("\r", "").Split('\n').Select(E));
            sb.Append($"<tr><td align=\"{align}\" style=\"padding:0 24px 14px;font-family:{Font};font-size:15px;line-height:1.8;color:#33475B;text-align:{align};\">{note}</td></tr>");
        }
        else sb.Append("<tr><td style=\"padding:0 0 8px;font-size:0;line-height:0;\">&nbsp;</td></tr>");
        if (rich is not null) sb.Append(rich);
        for (var i = 0; rich is null && i < m.Images.Count; i++)
        {
            var img = m.Images[i];
            var h = img.Width > 0 ? (int)Math.Round(img.Height * (double)Width / img.Width) : 0;
            var gap = paged && i < m.Images.Count - 1 ? "0 0 10px" : "0";
            var bg = paged ? "background:#F3F5F7;" : "";
            sb.Append($"<tr><td style=\"padding:{gap};font-size:0;line-height:0;{bg}\"><img src=\"{E(src(img, i))}\" width=\"{Width}\"{(h > 0 ? $" height=\"{h}\"" : "")} alt=\"{E(AltOf(m, img, i))}\" style=\"display:block;width:100%;max-width:{Width}px;height:auto;border:0;outline:none;text-decoration:none;\"></td></tr>");
        }
        if (!string.IsNullOrWhiteSpace(m.Caption))
            sb.Append($"<tr><td align=\"center\" style=\"padding:12px 24px 0;font-family:{Font};font-size:13px;line-height:1.7;color:#5B6B7B;text-align:center;\">{E(m.Caption)}</td></tr>");
        if (m.Truncated)
            sb.Append($"<tr><td align=\"center\" style=\"padding:14px 24px 0;font-family:{Font};font-size:13px;line-height:1.7;color:#5B6B7B;text-align:center;\">{E(TruncatedText(m))}</td></tr>");
        if (!string.IsNullOrWhiteSpace(m.OpenUrl))
        {
            sb.Append("<tr><td align=\"center\" style=\"padding:20px 24px 6px;\">");
            sb.Append($"<table role=\"presentation\" cellpadding=\"0\" cellspacing=\"0\" border=\"0\" style=\"border-collapse:separate;\"><tr><td align=\"center\" bgcolor=\"#0F6DA6\" style=\"background:#0F6DA6;border-radius:8px;\">");
            sb.Append($"<a href=\"{E(m.OpenUrl)}\" target=\"_blank\" style=\"display:inline-block;padding:12px 28px;font-family:{Font};font-size:15px;font-weight:700;color:#FFFFFF;text-decoration:none;\">{E(ButtonText(m))}</a>");
            sb.Append("</td></tr></table></td></tr>");
        }
        sb.Append($"<tr><td align=\"center\" style=\"padding:16px 24px 20px;font-family:{Font};font-size:12px;line-height:1.6;color:#8A97A5;text-align:center;\">{E(FooterText(m))}</td></tr>");
        sb.Append("</table></td></tr></table></div>");
        return sb.ToString();
    }

    /// <summary>صف جسم النسخة النصية: نص الصفحة الحقيقي بأنماطه، والصور للرسوم فقط. null = لا شجرة أو لا تُقرأ.</summary>
    private static string? RichBody(EmailModel m, Func<EmailImage, int, string> src)
    {
        if (string.IsNullOrEmpty(m.BodyJson)) return null;
        try
        {
            using var doc = System.Text.Json.JsonDocument.Parse(m.BodyJson, EmailRichRenderer.JsonOptions);
            var root = doc.RootElement;
            var rtl = !(root.TryGetProperty("dir", out var d) && d.GetString() == "ltr");
            var html = EmailRichRenderer.Render(root.GetProperty("tree"), rtl, i => src(m.Images[i], i), m.Images.Count);
            if (html.Length == 0) return null;
            var bg = root.TryGetProperty("rootBg", out var b) && b.ValueKind == System.Text.Json.JsonValueKind.String && System.Text.RegularExpressions.Regex.IsMatch(b.GetString()!, "^#[0-9a-fA-F]{6}$") ? b.GetString() : null;
            return $"<tr><td dir=\"{(rtl ? "rtl" : "ltr")}\" align=\"{(rtl ? "right" : "left")}\"{(bg is null ? "" : $" bgcolor=\"{bg}\"")} style=\"padding:6px 24px 12px;text-align:{(rtl ? "right" : "left")};{(bg is null ? "" : $"background:{bg};")}\">{html}</td></tr>";
        }
        catch (Exception) { return null; }
    }

    private static string? RichText(EmailModel m)
    {
        if (string.IsNullOrEmpty(m.BodyJson)) return null;
        try { using var doc = System.Text.Json.JsonDocument.Parse(m.BodyJson, EmailRichRenderer.JsonOptions); var t = EmailRichRenderer.Text(doc.RootElement.GetProperty("tree")); return t.Length == 0 ? null : t; }
        catch (Exception) { return null; }
    }

    /// <summary>وثيقة HTML كاملة حول المقطع (لملف المسودة وللمعاينة).</summary>
    public static string BuildDocument(EmailModel m, Func<EmailImage, int, string>? src = null) =>
        $"<!DOCTYPE html><html lang=\"{(En(m) ? "en" : "ar")}\" dir=\"{(En(m) ? "ltr" : "rtl")}\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>{E(m.Title)}</title></head>" +
        $"<body style=\"margin:0;padding:0;background:#F3F5F7;\">{BuildFragment(m, src)}</body></html>";

    /// <summary>البديل النصي للرسالة (لبرامج البريد النصية ولمن يحجب HTML).</summary>
    public static string BuildText(EmailModel m)
    {
        var sb = new StringBuilder();
        sb.AppendLine(m.Title);
        if (!string.IsNullOrWhiteSpace(m.Note)) { sb.AppendLine(); sb.AppendLine(m.Note.Trim()); }
        var body = RichText(m);
        if (body is not null) { sb.AppendLine(); sb.AppendLine(body); }
        else if (string.IsNullOrWhiteSpace(m.OpenUrl)) { sb.AppendLine(); sb.AppendLine(En(m) ? "(The content is in the images of the HTML version of this message.)" : "(المحتوى في صور النسخة المنسّقة من هذه الرسالة.)"); }
        if (!string.IsNullOrWhiteSpace(m.Caption)) { sb.AppendLine(); sb.AppendLine(m.Caption); }
        if (!string.IsNullOrWhiteSpace(m.OpenUrl)) { sb.AppendLine(); sb.AppendLine(ButtonText(m) + ": " + m.OpenUrl); }
        sb.AppendLine(); sb.Append(FooterText(m));
        return sb.ToString();
    }

    /// <summary>مسودة <c>.eml</c>: multipart/alternative (نص + related[HTML + الصور بـ CID])، بترويسة <c>X-Unsent: 1</c>
    /// فيفتحها Outlook رسالة جديدة غير مرسلة.</summary>
    public static byte[] BuildEml(EmailModel m, IReadOnlyList<byte[]> imageBytes)
    {
        var tag = Guid.NewGuid().ToString("N")[..16];
        string alt = "alt_" + tag, rel = "rel_" + tag;
        var html = BuildDocument(m, (_, i) => $"cid:img{i}@jeem");
        var sb = new StringBuilder();
        void L(string s = "") => sb.Append(s).Append("\r\n");
        L("X-Unsent: 1");
        L("Subject: " + EncodeHeader(m.Title));
        L("MIME-Version: 1.0");
        L("Content-Type: multipart/alternative;"); L($" boundary=\"{alt}\"");
        L();
        L("--" + alt);
        L("Content-Type: text/plain; charset=utf-8");
        L("Content-Transfer-Encoding: base64");
        L();
        L(Base64Lines(Encoding.UTF8.GetBytes(BuildText(m))));
        L("--" + alt);
        L("Content-Type: multipart/related;"); L($" boundary=\"{rel}\"; type=\"text/html\"");
        L();
        L("--" + rel);
        L("Content-Type: text/html; charset=utf-8");
        L("Content-Transfer-Encoding: base64");
        L();
        L(Base64Lines(Encoding.UTF8.GetBytes(html)));
        for (var i = 0; i < imageBytes.Count; i++)
        {
            L("--" + rel);
            L($"Content-Type: image/jpeg; name=\"image{i + 1}.jpg\"");
            L("Content-Transfer-Encoding: base64");
            L($"Content-ID: <img{i}@jeem>");
            L($"Content-Disposition: inline; filename=\"image{i + 1}.jpg\"");
            L();
            L(Base64Lines(imageBytes[i]));
        }
        L("--" + rel + "--");
        L();
        L("--" + alt + "--");
        return Encoding.ASCII.GetBytes(sb.ToString());
    }

    /// <summary>ترويسة بنص غير ASCII (RFC 2047) مقسّمة كلمات مشفّرة قصيرة.</summary>
    internal static string EncodeHeader(string value)
    {
        value = (value ?? "").Replace("\r", " ").Replace("\n", " ").Trim();
        if (value.All(ch => ch is >= ' ' and < (char)127)) return value;
        var parts = new List<string>();
        var chunk = new StringBuilder();
        foreach (var rune in value.EnumerateRunes())
        {
            if (Encoding.UTF8.GetByteCount(chunk.ToString()) + rune.Utf8SequenceLength > 39) { parts.Add(chunk.ToString()); chunk.Clear(); }
            chunk.Append(rune.ToString());
        }
        if (chunk.Length > 0) parts.Add(chunk.ToString());
        return string.Join("\r\n ", parts.Select(p => "=?UTF-8?B?" + Convert.ToBase64String(Encoding.UTF8.GetBytes(p)) + "?="));
    }

    private static string Base64Lines(byte[] bytes) => Convert.ToBase64String(bytes, Base64FormattingOptions.InsertLineBreaks);
}
