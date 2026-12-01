using ChatToDashboard.Api.Email;
using ChatToDashboard.Api.Rendering;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>نسخة البريد للوحة متابعة: ما يُسمح لصفحة التصوير به، وتقطيع اللوحة عند حدود عناصرها، ونص الرسالة.</summary>
public class DashboardEmailTests
{
    private static readonly Uri Self = new("http://127.0.0.1:8080");
    private const string Token = "0123456789abcdef0123456789abcdef";

    [Fact]
    public void Plan_AllowsOnlyThisSharesEndpoints()
    {
        var (path, allow) = DashboardEmailService.Plan("189ee6045bb3191b");
        Assert.Equal("/?share=189ee6045bb3191b&mailshot=1", path);
        RenderNetworkPolicy.Verdict D(string url, string method = "GET", bool main = false, bool nav = false) =>
            RenderNetworkPolicy.Decide(new Uri(url), Self, method, main, nav, Token, path, allow);
        Assert.Equal(RenderNetworkPolicy.Verdict.Local, D("http://127.0.0.1:8080/?share=189ee6045bb3191b&mailshot=1", main: true, nav: true));
        Assert.Equal(RenderNetworkPolicy.Verdict.Local, D("http://127.0.0.1:8080/api/share/189ee6045bb3191b"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Local, D("http://127.0.0.1:8080/api/share/189ee6045bb3191b/widgets/3/refresh", "POST"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Local, D("http://127.0.0.1:8080/js/app.js"));
        // رابط آخر، واجهات أخرى، طرق أخرى، وصفحة أخرى: كلها مرفوضة
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/api/share/ffffffffffffffff"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/api/share/ffffffffffffffff/widgets/0/refresh", "POST"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/api/share/189ee6045bb3191b", "DELETE"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/api/share/189ee6045bb3191b/assistant/ask", "POST"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/api/auth/me"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/api/history"));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://127.0.0.1:8080/app", main: true, nav: true));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D($"http://127.0.0.1:8080/api/render/page/{Token}", main: true, nav: true));
        Assert.Equal(RenderNetworkPolicy.Verdict.Block, D("http://evil.example/x", "POST"));
        Assert.Throws<PageRenderException>(() => DashboardEmailService.Plan("a/../b"));
    }

    [Fact]
    public void BoardSlices_CutAtWidgetBoundaries()
    {
        // صفحة قصيرة: مقطع واحد
        Assert.Equal(new[] { (0d, 900d) }, PageRenderService.BoardSlices(900, new double[] { 300, 600 }, 1300));
        // صفحة طويلة: القطع عند أبعد حد عنصر يسعه المقطع
        var s = PageRenderService.BoardSlices(3000, new double[] { 400, 1200, 1350, 2400, 2900 }, 1300);
        Assert.Equal((0d, 1200d), s[0]);
        Assert.Equal((1200d, 1200d), s[1]);
        Assert.Equal((2400d, 600d), s[2]);
        Assert.Equal(3000, s.Sum(x => x.H));
        // عنصر أطول من المقطع (جدول طويل): يُقطع عند الحد الأقصى ولا تتوقف الحلقة
        var t = PageRenderService.BoardSlices(4000, new double[] { 100 }, 1300);
        Assert.Equal(4, t.Count);
        Assert.Equal(4000, t.Sum(x => x.H));
    }

    [Fact]
    public void TrackMessage_HasLiveButtonAndCaption()
    {
        var m = new EmailModel { Title = "لوحة المبيعات", Kind = "track", OpenUrl = "https://jeem.example/d/org/sales", Caption = "الأرقام كما في 2026-12-01 09:00", Truncated = true };
        m.Images.Add(new EmailImage("https://jeem.example/api/freeform/email/abc/0.jpg", 1640, 2000, 0));
        var html = EmailHtmlBuilder.BuildFragment(m);
        Assert.Contains("افتح اللوحة الحيّة", html);
        Assert.Contains("الأرقام كما في 2026-12-01 09:00", html);
        Assert.Contains("افتح الرابط الحيّ لرؤيتها كاملة", html);
        Assert.DoesNotContain("<script", html);
        var text = EmailHtmlBuilder.BuildText(m);
        Assert.Contains("افتح اللوحة الحيّة: https://jeem.example/d/org/sales", text);
        Assert.Contains("الأرقام كما في", text);
        m.Lang = "en";
        Assert.Contains("Open the live dashboard", EmailHtmlBuilder.BuildFragment(m));
    }
}
