using System.Globalization;
using System.Net;
using System.Text;
using System.Text.Json;
using System.Text.RegularExpressions;

namespace ChatToDashboard.Api.Email;

/// <summary>يبني HTML بريد من شجرة <see cref="Rendering.EmailDomWalker"/>. الشجرة تأتي من صفحة يكتبها المستخدم أو الموديل فلا
/// يوثق بها: كل نص يُهرَّب، وكل وسم وخاصية من قائمة ثابتة هنا، والألوان والأرقام والخطوط والروابط تُتحقَّق بنمطها — فلا يصل
/// إلى الرسالة سكربت ولا سمة حدث ولا رابط غير http/https/mailto مهما كتبت الصفحة.</summary>
public static class EmailRichRenderer
{
    public const int ContentWidth = EmailHtmlBuilder.Width - 48;
    private const string Fallback = "'Segoe UI',Tahoma,Arial,sans-serif";
    private static readonly Regex HexRx = new("^#[0-9a-fA-F]{6}$", RegexOptions.Compiled);
    private static readonly Regex FontRx = new(@"^[\p{L}\p{N} _\-]{1,40}$", RegexOptions.Compiled);
    private static readonly Regex HrefRx = new(@"^(https?://|mailto:)[^\s""'<>]{1,600}$", RegexOptions.Compiled | RegexOptions.IgnoreCase);
    private static readonly CultureInfo Inv = CultureInfo.InvariantCulture;
    /// <summary>الشجرة تتداخل بعمق عناصر الصفحة (كل صندوق مستويان)، والافتراضي 64 لا يكفي صفحة حقيقية.</summary>
    public static readonly JsonDocumentOptions JsonOptions = new() { MaxDepth = 512 };

    private sealed class Ctx { public Func<int, string> Src = _ => ""; public int Images; public bool Rtl; public int Nodes; }

    private static string E(string? s) => WebUtility.HtmlEncode(s ?? "");
    private static string N(double v) => Math.Round(v, 1).ToString("0.#", Inv);
    private static bool Has(JsonElement e, string name, out JsonElement v) { v = default; return e.ValueKind == JsonValueKind.Object && e.TryGetProperty(name, out v); }
    private static string? Str(JsonElement e, string name) => Has(e, name, out var v) && v.ValueKind == JsonValueKind.String ? v.GetString() : null;
    private static double? Num(JsonElement e, string name) => Has(e, name, out var v) && v.ValueKind == JsonValueKind.Number && v.TryGetDouble(out var d) && double.IsFinite(d) ? d : null;
    private static bool Flag(JsonElement e, string name) => Num(e, name) is > 0;
    private static string? Color(JsonElement e, string name) => Str(e, name) is { } c && HexRx.IsMatch(c) ? c.ToLowerInvariant() : null;
    private static IEnumerable<JsonElement> Arr(JsonElement e, string name) => Has(e, name, out var v) && v.ValueKind == JsonValueKind.Array ? v.EnumerateArray() : Enumerable.Empty<JsonElement>();
    private static JsonElement Style(JsonElement node) => Has(node, "s", out var s) && s.ValueKind == JsonValueKind.Object ? s : default;

    /// <summary>HTML جسم الرسالة من الشجرة. <paramref name="src"/> يعطي مصدر اللقطة برقمها (رابط عام أو cid).</summary>
    public static string Render(JsonElement tree, bool rtl, Func<int, string> src, int imageCount)
    {
        var ctx = new Ctx { Src = src, Images = imageCount, Rtl = rtl };
        var sb = new StringBuilder();
        RenderNode(sb, tree, ctx, ContentWidth, 0, root: true);
        return sb.ToString();
    }

    private static string TextCss(JsonElement s, double? defaultSize = null)
    {
        var sb = new StringBuilder();
        var ff = Str(s, "ff");
        sb.Append("font-family:").Append(ff is not null && FontRx.IsMatch(ff) ? $"'{ff}'," : "").Append(Fallback).Append(';');
        var fs = Num(s, "fs") ?? defaultSize;
        if (fs is { } f) sb.Append("font-size:").Append(N(Math.Clamp(f, 10, 34))).Append("px;");
        sb.Append("line-height:").Append(N(Math.Clamp(Num(s, "lh") ?? 1.7, 1.25, 2.2))).Append(';');
        if (Color(s, "c") is { } c) sb.Append("color:").Append(c).Append(';');
        sb.Append("font-weight:").Append(Num(s, "fw") is >= 600 ? "700" : "400").Append(';');
        if (Flag(s, "it")) sb.Append("font-style:italic;");
        if (Flag(s, "u")) sb.Append("text-decoration:underline;");
        if (Str(s, "ta") is "left" or "right" or "center") sb.Append("text-align:").Append(Str(s, "ta")).Append(';');
        return sb.ToString();
    }

    private static double[] Padding(JsonElement s, double max = 24)
    {
        var p = Arr(s, "pd").Select(x => x.ValueKind == JsonValueKind.Number && x.TryGetDouble(out var d) && double.IsFinite(d) ? Math.Clamp(d, 0, max) : 0).Take(4).ToArray();
        return p.Length == 4 ? p : new double[4];
    }

    private static List<(double W, string C)?> Borders(JsonElement s)
    {
        var list = new List<(double, string)?>();
        foreach (var side in Arr(s, "bd").Take(4))
        {
            if (side.ValueKind == JsonValueKind.Array && side.GetArrayLength() == 2 && side[0].ValueKind == JsonValueKind.Number && side[1].ValueKind == JsonValueKind.String
                && side[0].TryGetDouble(out var w) && w > 0 && side[1].GetString() is { } c && HexRx.IsMatch(c)) list.Add((Math.Clamp(w, 1, 6), c.ToLowerInvariant()));
            else list.Add(null);
        }
        return list.Count == 4 ? list : new List<(double, string)?> { null, null, null, null };
    }

    private static bool Boxy(JsonElement s) => Color(s, "bg") is not null || Borders(s).Any(b => b is not null) || Padding(s).Any(p => p > 0);

    /// <summary>أنماط صندوق على خلية جدول (ما تحترمه Outlook: الحشوة والخلفية والحدود على td).</summary>
    private static (string Css, string Attr, double PadH) BoxCss(JsonElement s, double[]? pad = null)
    {
        var sb = new StringBuilder(); var attr = "";
        if (Color(s, "bg") is { } bg) { sb.Append("background:").Append(bg).Append(';'); attr = $" bgcolor=\"{bg}\""; }
        var p = pad ?? Padding(s);
        sb.Append("padding:").Append(string.Join(' ', p.Select(x => N(x) + "px"))).Append(';');
        var b = Borders(s); var names = new[] { "top", "right", "bottom", "left" }; double bw = 0;
        for (var i = 0; i < 4; i++) if (b[i] is { } side) { sb.Append("border-").Append(names[i]).Append(':').Append(N(side.W)).Append("px solid ").Append(side.C).Append(';'); if (i is 1 or 3) bw += side.W; }
        if (Num(s, "rad") is > 0 and var r) sb.Append("border-radius:").Append(N(Math.Clamp(r, 0, 24))).Append("px;");
        return (sb.ToString(), attr, p[1] + p[3] + bw);
    }

    private static void Spacer(StringBuilder sb, double h)
    {
        if (h < 1) return; var v = N(Math.Clamp(h, 1, 40));
        sb.Append($"<div style=\"height:{v}px;line-height:{v}px;font-size:1px;\">&nbsp;</div>");
    }

    private static void RenderNode(StringBuilder sb, JsonElement n, Ctx ctx, double avail, int depth, bool root = false)
    {
        if (n.ValueKind != JsonValueKind.Object || depth > 60 || ++ctx.Nodes > 8000) return;
        var s = Style(n);
        switch (Str(n, "t"))
        {
            case "p":
            {
                var level = (int)(Num(n, "h") ?? 0); var tag = level is >= 1 and <= 6 ? "h" + level : "p";
                var inner = new StringBuilder(); Runs(inner, Arr(n, "r"), ctx, avail, depth + 1);
                if (inner.Length == 0) return;
                var text = $"<{tag} style=\"margin:0;{TextCss(s, 15)}\">{inner}</{tag}>";
                if (Boxy(s)) { var (css, attr, _) = BoxCss(s); sb.Append($"<table role=\"presentation\" width=\"100%\" cellpadding=\"0\" cellspacing=\"0\" border=\"0\" style=\"border-collapse:separate;\"><tr><td{attr} style=\"{css}\">{text}</td></tr></table>"); }
                else sb.Append(text);
                return;
            }
            case "box":
            {
                // الصندوق الجذر (body): حشوته تُهمل لأن بطاقة الرسالة تحشو، وخلفيته تأخذها خلية المحتوى.
                var boxy = !root && Boxy(s);
                var (css, attr, padH) = boxy ? BoxCss(s) : ("", "", 0d);
                if (boxy) sb.Append($"<table role=\"presentation\" width=\"100%\" cellpadding=\"0\" cellspacing=\"0\" border=\"0\" style=\"border-collapse:separate;\"><tr><td{attr} style=\"{css}\">");
                foreach (var k in Arr(n, "k")) { Spacer(sb, Num(k, "mt") ?? 0); RenderNode(sb, k, ctx, Math.Max(40, avail - padH), depth + 1); }
                if (boxy) sb.Append("</td></tr></table>");
                return;
            }
            case "row":
            {
                var cells = Arr(n, "cells").Take(8).ToList(); if (cells.Count == 0) return;
                var widths = cells.Select(c => Math.Clamp(Num(c, "w") ?? 100.0 / cells.Count, 4, 100)).ToList();
                var sum = widths.Sum(); if (sum > 100) widths = widths.Select(w => w * 100 / sum).ToList();
                var gap = Math.Clamp(Num(n, "gap") ?? 0, 0, 24);
                sb.Append($"<table role=\"presentation\" width=\"100%\" cellpadding=\"0\" cellspacing=\"0\" border=\"0\" dir=\"{(ctx.Rtl ? "rtl" : "ltr")}\" style=\"border-collapse:collapse;\"><tr>");
                for (var i = 0; i < cells.Count; i++)
                {
                    var start = i == 0 ? 0 : gap / 2; var end = i == cells.Count - 1 ? 0 : gap / 2;
                    var (pr, pl) = ctx.Rtl ? (start, end) : (end, start);
                    sb.Append($"<td width=\"{N(widths[i])}%\" valign=\"top\" style=\"width:{N(widths[i])}%;vertical-align:top;padding:0 {N(pr)}px 0 {N(pl)}px;\">");
                    if (Has(cells[i], "n", out var child)) RenderNode(sb, child, ctx, Math.Max(40, avail * widths[i] / 100 - gap), depth + 1);
                    sb.Append("</td>");
                }
                sb.Append("</tr></table>");
                return;
            }
            case "list":
            {
                var plain = Flag(n, "plain"); var tag = Flag(n, "ord") ? "ol" : "ul";
                if (!plain) sb.Append($"<{tag} style=\"margin:0;padding:0;padding-{(ctx.Rtl ? "right" : "left")}:24px;{TextCss(s, 15)}\">");
                foreach (var item in Arr(n, "k"))
                {
                    var body = new StringBuilder();
                    if (Str(item, "t") == "p" && !Boxy(Style(item))) Runs(body, Arr(item, "r"), ctx, avail - 24, depth + 1); else RenderNode(body, item, ctx, avail - (plain ? 0 : 24), depth + 1);
                    if (body.Length == 0) continue;
                    if (plain) { Spacer(sb, Num(item, "mt") ?? 0); sb.Append(Str(item, "t") == "p" && !Boxy(Style(item)) ? $"<p style=\"margin:0;{TextCss(Style(item), 15)}\">{body}</p>" : body.ToString()); }
                    else sb.Append($"<li style=\"margin:0 0 6px;{TextCss(Style(item), 15)}\">{body}</li>");
                }
                if (!plain) sb.Append($"</{tag}>");
                return;
            }
            case "table":
            {
                sb.Append("<table width=\"100%\" cellpadding=\"0\" cellspacing=\"0\" border=\"0\" style=\"border-collapse:collapse;width:100%;\">");
                foreach (var row in Arr(n, "rows").Take(250))
                {
                    if (row.ValueKind != JsonValueKind.Array) continue;
                    sb.Append("<tr>");
                    foreach (var cell in row.EnumerateArray().Take(30))
                    {
                        var cs = Style(cell); var tag = Flag(cell, "th") ? "th" : "td";
                        var pad = Padding(cs, 14); if (pad.All(p => p == 0)) pad = new double[] { 6, 8, 6, 8 };
                        var (css, attr, _) = BoxCss(cs, pad);
                        var span = (Num(cell, "cs") is > 1 and <= 30 and var c ? $" colspan=\"{(int)c}\"" : "") + (Num(cell, "rs") is > 1 and <= 100 and var r ? $" rowspan=\"{(int)r}\"" : "");
                        var inner = new StringBuilder(); Runs(inner, Arr(cell, "r"), ctx, avail, depth + 1);
                        sb.Append($"<{tag}{span}{attr} valign=\"top\" style=\"{css}{TextCss(cs, 14)}\">{(inner.Length == 0 ? "&nbsp;" : inner.ToString())}</{tag}>");
                    }
                    sb.Append("</tr>");
                }
                sb.Append("</table>");
                return;
            }
            case "img": Image(sb, n, ctx, avail, false); return;
            case "hr": sb.Append($"<div style=\"border-top:1px solid {Color(n, "c") ?? "#d9dfe6"};height:1px;line-height:1px;font-size:1px;\">&nbsp;</div>"); return;
            case "bar":
                if (Color(n, "bg") is { } bar) { var h = N(Math.Clamp(Num(n, "h") ?? 3, 2, 24)); var w = N(Math.Clamp(Num(n, "pw") ?? avail, 16, avail)); sb.Append($"<table role=\"presentation\" cellpadding=\"0\" cellspacing=\"0\" border=\"0\" width=\"{w}\" style=\"width:{w}px;\"><tr><td bgcolor=\"{bar}\" style=\"background:{bar};height:{h}px;line-height:{h}px;font-size:1px;\">&nbsp;</td></tr></table>"); }
                return;
        }
    }

    private static void Image(StringBuilder sb, JsonElement n, Ctx ctx, double avail, bool inline)
    {
        var idx = (int)(Num(n, "shot") ?? -1); if (idx < 0 || idx >= ctx.Images) return;
        var w = Num(n, "w") ?? 0; var h = Num(n, "h") ?? 0; if (w < 4 || h < 4) return;
        var width = Math.Clamp(Math.Min(w, avail), 12, ContentWidth); var height = Math.Max(1, Math.Round(h * width / w));
        var display = inline ? "display:inline-block;vertical-align:middle;" : "display:block;";
        sb.Append($"<img src=\"{E(ctx.Src(idx))}\" width=\"{(int)Math.Round(width)}\" height=\"{(int)height}\" alt=\"{E(Str(n, "alt"))}\" style=\"{display}max-width:100%;height:auto;border:0;outline:none;\">");
    }

    private static void Runs(StringBuilder sb, IEnumerable<JsonElement> runs, Ctx ctx, double avail, int depth)
    {
        if (depth > 60) return;
        foreach (var r in runs)
        {
            if (r.ValueKind != JsonValueKind.Object || ++ctx.Nodes > 8000) continue;
            if (Str(r, "x") is { } x) { sb.Append(E(x)); continue; }
            if (Flag(r, "br")) { sb.Append("<br>"); continue; }
            if (Str(r, "t") == "img") { Image(sb, r, ctx, avail, true); continue; }
            if (!Has(r, "k", out _)) continue;
            var css = new StringBuilder();
            if (Color(r, "c") is { } c) css.Append("color:").Append(c).Append(';');
            if (Num(r, "fw") is { } fw) css.Append("font-weight:").Append(fw >= 600 ? "700" : "400").Append(';');
            if (Has(r, "it", out _)) css.Append("font-style:").Append(Flag(r, "it") ? "italic" : "normal").Append(';');
            if (Num(r, "fs") is { } fs) css.Append("font-size:").Append(N(Math.Clamp(fs, 10, 34))).Append("px;");
            if (Color(r, "bg") is { } bg) css.Append("background:").Append(bg).Append(";padding:1px 6px;border-radius:4px;");
            var href = Str(r, "href") is { } h && HrefRx.IsMatch(h) ? h : null;
            if (Flag(r, "u") || href is not null) css.Append("text-decoration:underline;");
            var inner = new StringBuilder(); Runs(inner, Arr(r, "k"), ctx, avail, depth + 1);
            if (inner.Length == 0) continue;
            if (href is not null) sb.Append($"<a href=\"{E(href)}\" target=\"_blank\" style=\"{css}\">{inner}</a>");
            else if (css.Length > 0) sb.Append($"<span style=\"{css}\">{inner}</span>");
            else sb.Append(inner);
        }
    }

    /// <summary>النص العادي للشجرة (للبديل النصي للرسالة)، حتى <paramref name="max"/> حرف.</summary>
    public static string Text(JsonElement tree, int max = 20000)
    {
        var sb = new StringBuilder(); Collect(tree, sb, 0, max);
        return Regex.Replace(sb.ToString(), @"\n{3,}", "\n\n").Trim();
    }

    private static void Collect(JsonElement n, StringBuilder sb, int depth, int max)
    {
        if (depth > 80 || sb.Length > max) return;
        if (n.ValueKind == JsonValueKind.Array) { foreach (var item in n.EnumerateArray()) Collect(item, sb, depth + 1, max); return; }
        if (n.ValueKind != JsonValueKind.Object) return;
        if (Str(n, "x") is { } x) { sb.Append(x); return; }
        if (Flag(n, "br")) { sb.Append('\n'); return; }
        var t = Str(n, "t");
        if (t == "table") { foreach (var row in Arr(n, "rows")) { if (row.ValueKind != JsonValueKind.Array) continue; var first = true; foreach (var cell in row.EnumerateArray()) { if (!first) sb.Append(" | "); first = false; if (Has(cell, "r", out var cr)) Collect(cr, sb, depth + 1, max); } sb.Append('\n'); } sb.Append('\n'); return; }
        foreach (var name in new[] { "r", "k", "n" }) if (Has(n, name, out var v)) Collect(v, sb, depth + 1, max);
        foreach (var c in Arr(n, "cells")) Collect(c, sb, depth + 1, max);
        if (t is "p") sb.Append("\n\n");
    }
}
