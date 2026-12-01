using System.Net;
using System.Text;
using ChatToDashboard.Api.Controllers;
using ChatToDashboard.Api.Email;
using ChatToDashboard.Api.Rendering;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>نسخة البريد: سياسة شبكة متصفح التصوير، وبناء رسالة البريد ومسودتها، وخيارات الشرائح.</summary>
public class EmailVersionTests
{
    private static readonly Uri Self = new("http://127.0.0.1:8080");
    private const string Token = "0123456789abcdef0123456789abcdef";
    private static RenderNetworkPolicy.Verdict D(string url, string method = "GET", bool main = false, bool nav = false) =>
        RenderNetworkPolicy.Decide(new Uri(url), Self, method, main, nav, Token);

    [Fact]
    public void Policy_AllowsOnlyThePageAndStaticAssetsOnSelf()
    {
        Assert.Equal(RenderNetworkPolicy.Verdict.Local, D($"http://127.0.0.1:8080/api/render/page/{Token}", main: true, nav: true));
        Assert.Equal(RenderNetworkPolicy.Verdict.Local, D("http://127.0.0.1:8080/js/jeem-blocks.js"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Local, D("http://localhost:8080/templates/freeform/x/assets/a.png"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Local, D("http://127.0.0.1:8080/api/freeform/assets/0123456789abcdef01234567"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/api/auth/me"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/api/freeform"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/api/render/page/ffffffffffffffffffffffffffffffff", main: true, nav: true));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/js/../api/auth/me"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/js/a.js", method: "POST"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/js/a.js", nav: true)); // إطار داخلي
    }

    [Fact]
    public void Policy_ExternalGoesThroughGuard_AndInternalAddressesAreBlocked()
    {
        Assert.Equal(RenderNetworkPolicy.Verdict.External, D("https://fonts.googleapis.com/css2?family=Cairo"));
        Assert.Equal(RenderNetworkPolicy.Verdict.External, D("https://example.com/a.png"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("https://example.com/", nav: true));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://169.254.169.254/latest/meta-data/"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://10.0.0.5/x.png"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:1433/"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://intranet/x.png"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://[::1]:9000/x"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("file:///etc/passwd"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Local, D("data:image/png;base64,AAAA"));
    }

    [Theory]
    [InlineData("8.8.8.8", true)] [InlineData("10.1.2.3", false)] [InlineData("172.16.0.1", false)] [InlineData("172.32.0.1", true)]
    [InlineData("192.168.1.1", false)] [InlineData("169.254.169.254", false)] [InlineData("100.64.0.1", false)] [InlineData("127.0.0.1", false)]
    [InlineData("::1", false)] [InlineData("fd00::1", false)] [InlineData("fe80::1", false)] [InlineData("::ffff:10.0.0.1", false)] [InlineData("2606:4700::1111", true)]
    public void IsPublic_ClassifiesAddresses(string ip, bool expected) => Assert.Equal(expected, RenderNetworkPolicy.IsPublic(IPAddress.Parse(ip)));

    private static EmailModel Slides(string lang = "ar") => new()
    {
        Title = "خطة <2027> & أكثر", Kind = "slides", Lang = lang, Total = 16, Truncated = false, Note = "مرحبًا،\nمرفق <العرض>.", OpenUrl = "https://jeem.example/p/org/plan",
        Images = { new EmailImage("https://jeem.example/api/freeform/email/abc/0.jpg", 1280, 720, 0), new EmailImage("https://jeem.example/api/freeform/email/abc/1.jpg", 1280, 720, 4) },
    };

    [Fact]
    public void Fragment_IsMailSafe_EscapedAndDirectional()
    {
        var html = EmailHtmlBuilder.BuildFragment(Slides());
        Assert.DoesNotContain("<script", html, StringComparison.OrdinalIgnoreCase);
        Assert.DoesNotContain("<svg", html, StringComparison.OrdinalIgnoreCase);
        Assert.DoesNotContain("<style", html, StringComparison.OrdinalIgnoreCase);
        Assert.Contains("dir=\"rtl\"", html);
        Assert.Contains("خطة &lt;2027&gt; &amp; أكثر", html);
        Assert.Contains("مرحبًا،<br>مرفق &lt;العرض&gt;.", html);
        Assert.Contains("width=\"640\" height=\"360\"", html);
        Assert.Contains("alt=\"الشريحة 5 من 16 — خطة &lt;2027&gt; &amp; أكثر\"", html);
        Assert.Contains("href=\"https://jeem.example/p/org/plan\"", html);
        Assert.Contains("افتح النسخة التفاعلية", html);

        var en = EmailHtmlBuilder.BuildFragment(Slides("en"));
        Assert.Contains("dir=\"ltr\"", en);
        Assert.Contains("Slide 5 of 16", en);
        Assert.Contains("Open the interactive version", en);
    }

    [Fact]
    public void Fragment_WithoutPublishedLink_HasNoButton_AndTruncationIsStated()
    {
        var m = Slides(); m.OpenUrl = null; m.Truncated = true;
        var html = EmailHtmlBuilder.BuildFragment(m);
        Assert.DoesNotContain("افتح النسخة التفاعلية", html);
        Assert.Contains("المعروض 2 من 16 شرائح.", html);
        var page = new EmailModel { Title = "تقرير", Kind = "doc", Truncated = true, Images = { new EmailImage("u0", 1640, 2200, 0), new EmailImage("u1", 1640, 900, 1) } };
        var p = EmailHtmlBuilder.BuildFragment(page);
        Assert.Contains("للصفحة بقية بعد هذا الجزء.", p);
        Assert.Contains("alt=\"تقرير — الجزء 2 من 2\"", p);
    }

    [Fact]
    public void Eml_IsAnUnsentDraft_WithInlineImagesByCid()
    {
        var eml = Encoding.ASCII.GetString(EmailHtmlBuilder.BuildEml(Slides(), new[] { new byte[] { 1, 2, 3 }, new byte[] { 4, 5, 6 } }));
        Assert.StartsWith("X-Unsent: 1\r\n", eml);
        Assert.Contains("Subject: =?UTF-8?B?", eml);
        Assert.Contains("multipart/alternative", eml);
        Assert.Contains("multipart/related", eml);
        Assert.Contains("Content-ID: <img0@jeem>", eml);
        Assert.Contains("Content-ID: <img1@jeem>", eml);
        Assert.Contains(Convert.ToBase64String(new byte[] { 4, 5, 6 }), eml);
        // جسم HTML داخل المسودة يشير إلى الصور بـ cid لا بروابط الخادم
        var start = eml.IndexOf("Content-Type: text/html", StringComparison.Ordinal);
        var body = eml[(eml.IndexOf("\r\n\r\n", start, StringComparison.Ordinal) + 4)..];
        var html = Encoding.UTF8.GetString(Convert.FromBase64String(body[..body.IndexOf("\r\n--", StringComparison.Ordinal)].Replace("\r\n", "")));
        Assert.Contains("src=\"cid:img1@jeem\"", html);
        Assert.DoesNotContain("/api/freeform/email/", html);
        Assert.All(eml.Split("\r\n"), line => Assert.True(line.Length <= 78, "سطر أطول من 78: " + line.Length));
    }

    [Fact]
    public void EncodeHeader_KeepsAscii_AndFoldsArabic()
    {
        Assert.Equal("Quarterly plan", EmailHtmlBuilder.EncodeHeader("Quarterly plan"));
        var h = EmailHtmlBuilder.EncodeHeader("خطة عمل الربع القادم للإدارة العليا والفرق التنفيذية كلها");
        var decoded = string.Concat(h.Split("\r\n ").Select(p => Encoding.UTF8.GetString(Convert.FromBase64String(p["=?UTF-8?B?".Length..^2]))));
        Assert.Equal("خطة عمل الربع القادم للإدارة العليا والفرق التنفيذية كلها", decoded);
        Assert.All(h.Split("\r\n "), p => Assert.True(p.Length <= 75));
        Assert.DoesNotContain("\n", EmailHtmlBuilder.EncodeHeader("a\r\nBcc: x@y.z ب").Replace("\r\n ", ""));
    }

    [Fact]
    public void EmailOptions_MapRequestToSlidesAndCacheKey()
    {
        Assert.Equal(("all:20", (List<int>?)null), FreeformController.EmailOptions(null, 20));
        var one = FreeformController.EmailOptions(new FreeformEmailRequest { Slides = "current", Index = 3 }, 20);
        Assert.Equal("one:3", one.Key); Assert.Equal(new[] { 3 }, one.Slides);
        var first = FreeformController.EmailOptions(new FreeformEmailRequest { Slides = "first", Count = 50 }, 20);
        Assert.Equal("first:20", first.Key); Assert.Equal(20, first.Slides!.Count);
        Assert.Equal("all:20", FreeformController.EmailOptions(new FreeformEmailRequest { Slides = "current" }, 20).Key);
    }
}

/// <summary>النسخة النصية للبريد: مُنشئ HTML من شجرة الصفحة لا يثق بما فيها.</summary>
public class EmailRichRendererTests
{
    private static string Render(string json, int images = 2)
    {
        using var doc = System.Text.Json.JsonDocument.Parse(json, EmailRichRenderer.JsonOptions);
        return EmailRichRenderer.Render(doc.RootElement, true, i => $"https://x/{i}.jpg", images);
    }

    [Fact]
    public void RendersHeadingsRowsTablesAndImages()
    {
        var html = Render("""
        {"t":"box","s":{"bg":"#eeeeee","pd":[40,48,40,48]},"k":[
          {"t":"p","h":1,"s":{"c":"#0f6da6","fs":30,"fw":700,"ta":"right","ff":"Cairo"},"r":[{"x":"تقرير"}]},
          {"t":"row","mt":12,"gap":12,"cells":[{"w":50,"n":{"t":"p","s":{"bg":"#f3f7fb","pd":[14,14,14,14],"rad":10},"r":[{"k":[{"x":"12.4M"}],"fw":700,"fs":26,"c":"#0f6da6"},{"br":1},{"x":"الإيرادات"}]}},{"w":50,"n":{"t":"img","shot":1,"w":900,"h":300,"alt":"اتجاه"}}]},
          {"t":"table","mt":10,"rows":[[{"th":1,"s":{"bg":"#0f6da6","c":"#ffffff"},"r":[{"x":"البند"}]}],[{"s":{},"cs":2,"r":[{"x":"1,250"}]}]]},
          {"t":"list","k":[{"t":"p","li":1,"s":{},"r":[{"x":"نقطة"}]}]}
        ]}
        """);
        Assert.Contains("<h1 style=\"margin:0;font-family:'Cairo','Segoe UI'", html);
        Assert.Contains("color:#0f6da6", html);
        Assert.Contains("width=\"50%\" valign=\"top\"", html);
        Assert.Contains("bgcolor=\"#f3f7fb\"", html);
        Assert.Contains("<br>الإيرادات", html);
        Assert.Contains("src=\"https://x/1.jpg\" width=\"284\" height=\"95\" alt=\"اتجاه\"", html); // نصف العرض ناقص الفجوة، بنسبة الصورة
        Assert.Contains("<th bgcolor=\"#0f6da6\"", html);
        Assert.Contains("colspan=\"2\"", html);
        Assert.Contains("<li style=\"margin:0 0 6px;", html);
        Assert.DoesNotContain("#eeeeee", html); // خلفية الصندوق الجذر وحشوته تُهملان: بطاقة الرسالة تحشو
        Assert.Contains("height:12px", html);   // المسافة قبل الصف
    }

    [Fact]
    public void HostileTree_CannotInjectMarkupStylesOrLinks()
    {
        var html = Render("""
        {"t":"box","s":{},"k":[
          {"t":"p","s":{"c":"red;background:url(javascript:alert(1))","ff":"x';}</style><script>alert(1)</script>","ta":"right\" onmouseover=\"x","fs":9999,"lh":"expression(1)"},
           "r":[{"x":"<script>alert(1)</script> & \"q\""},
                {"k":[{"x":"رابط"}],"href":"javascript:alert(1)","c":"#12345"},
                {"k":[{"x":"سليم"}],"href":"https://ok.example/a?b=1&c=2","bg":"url(x)"},
                {"k":[{"x":"بريد"}],"href":"mailto:a@b.c\" onclick=\"x"},
                {"t":"img","shot":7,"w":100,"h":100,"alt":"خارج المدى"},
                {"t":"img","shot":0,"w":50,"h":50,"alt":"\"><img src=x onerror=alert(1)>"}]},
          {"t":"script","s":{},"k":[{"x":"alert(1)"}]},
          {"t":"hr","c":"red"},
          {"t":"bar","bg":"#ff0000\" onload=\"x","h":4}
        ]}
        """);
        Assert.DoesNotContain("<script", html);
        Assert.DoesNotContain("javascript:", html);
        Assert.DoesNotContain("expression", html);
        Assert.DoesNotContain("url(", html);
        Assert.DoesNotContain("onmouseover", html);
        Assert.DoesNotContain("onclick", html);
        Assert.DoesNotContain("onload", html);
        Assert.DoesNotContain("<img src=x", html);
        Assert.Contains("&lt;script&gt;alert(1)&lt;/script&gt; &amp; &quot;q&quot;", html);
        Assert.Contains("font-size:34px", html);                       // الحجم يُقصر
        Assert.Contains("href=\"https://ok.example/a?b=1&amp;c=2\"", html);
        Assert.Contains("رابط", html);                                  // النص يبقى بلا الرابط المرفوض
        Assert.Equal(1, System.Text.RegularExpressions.Regex.Matches(html, "<a ").Count);
        Assert.Equal(1, System.Text.RegularExpressions.Regex.Matches(html, "<img ").Count);
        Assert.Contains("border-top:1px solid #d9dfe6", html);          // لون غير صالح ← الافتراضي
    }

    [Fact]
    public void DeepOrHugeTree_IsBounded_AndTextIsExtracted()
    {
        var deep = string.Concat(Enumerable.Repeat("{\"t\":\"box\",\"s\":{},\"k\":[", 200)) + "{\"t\":\"p\",\"s\":{},\"r\":[{\"x\":\"قاع\"}]}" + string.Concat(Enumerable.Repeat("]}", 200));
        Assert.DoesNotContain("قاع", Render(deep));
        using var doc = System.Text.Json.JsonDocument.Parse("""{"t":"box","k":[{"t":"p","r":[{"x":"عنوان"}]},{"t":"table","rows":[[{"r":[{"x":"أ"}]},{"r":[{"x":"ب"}]}]]},{"t":"row","cells":[{"n":{"t":"p","r":[{"x":"خلية"}]}}]}]}""");
        var text = EmailRichRenderer.Text(doc.RootElement);
        Assert.Contains("عنوان", text); Assert.Contains("أ | ب", text); Assert.Contains("خلية", text);
    }

    [Fact]
    public void Fragment_UsesRichBody_WithoutDuplicateTitle_AndFallsBackOnBadJson()
    {
        var m = new EmailModel { Title = "عنوان الرسالة", Kind = "doc", Images = { new EmailImage("https://x/0.jpg", 800, 400, 0) },
            BodyJson = """{"dir":"rtl","rootBg":"#ffffff","tree":{"t":"box","s":{},"k":[{"t":"p","h":1,"s":{},"r":[{"x":"عنوان الصفحة"}]},{"t":"img","shot":0,"w":800,"h":400,"alt":"رسم"}]}}""" };
        var html = EmailHtmlBuilder.BuildFragment(m);
        Assert.Contains("عنوان الصفحة", html); Assert.DoesNotContain("عنوان الرسالة", html);
        Assert.Equal(1, System.Text.RegularExpressions.Regex.Matches(html, "<img ").Count);
        Assert.Contains("عنوان الصفحة", EmailHtmlBuilder.BuildText(m));
        m.BodyJson = "{not json";
        var img = EmailHtmlBuilder.BuildFragment(m);
        Assert.Contains("عنوان الرسالة", img); Assert.Contains("src=\"https://x/0.jpg\"", img);
    }

    [Theory]
    [InlineData(null, "doc", true)] [InlineData(null, "design", false)] [InlineData("text", "dashboard", true)] [InlineData("image", "doc", false)]
    [InlineData("text", "slides", false)] [InlineData("text", "motion", false)]
    public void EmailRich_DefaultsByKind(string? mode, string kind, bool expected) => Assert.Equal(expected, FreeformController.EmailRich(mode, kind));
}
