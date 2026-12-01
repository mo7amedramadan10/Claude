using ChatToDashboard.Api.Presentations;
using Microsoft.Extensions.Configuration;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>العرض المباشر: جلسة لكل عرض، بث الشريحة للمتابعين، الجمهور، الحد الأقصى، والانتهاء بالمهلة.</summary>
public class PresentationBroadcastTests
{
    private sealed class Clock : TimeProvider { public DateTimeOffset Now = new(2026, 12, 1, 9, 0, 0, TimeSpan.Zero); public override DateTimeOffset GetUtcNow() => Now; }

    private static (PresentationBroadcastHub Hub, Clock Clock) NewHub(int max = 300)
    {
        var config = new ConfigurationBuilder().AddInMemoryCollection(new Dictionary<string, string?> { ["Presentations:BroadcastMaxViewers"] = max.ToString() }).Build();
        var clock = new Clock();
        return (new PresentationBroadcastHub(config, clock), clock);
    }
    private static Presentation P(string id = "p1") => new() { Id = id, OrganizationId = "org1", Title = "عرض" };
    private static List<string> Drain(System.Threading.Channels.ChannelReader<string> r) { var l = new List<string>(); while (r.TryRead(out var e)) l.Add(e); return l; }

    [Fact]
    public void Start_GivesRandomCode_AndReplacesPreviousSessionOfSamePresentation()
    {
        var (hub, _) = NewHub();
        var a = hub.Start(P(), "u1", "سارة", null);
        Assert.Matches("^[0-9a-f]{16}$", a.Code);
        Assert.Equal(BroadcastAudience.Anyone, a.Audience);
        var sub = hub.Subscribe(a)!.Value;
        var b = hub.Start(P(), "u1", "سارة", "members");
        Assert.NotEqual(a.Code, b.Code);
        Assert.Null(hub.Find("p1", a.Code));                       // الرابط القديم يتوقف
        Assert.Contains(Drain(sub.Reader), e => e.StartsWith("event: end"));
        Assert.Same(b, hub.ActiveFor("p1"));
        Assert.Null(hub.Find("other", b.Code));                    // الرمز لا يعمل على عرض آخر
        Assert.Null(hub.Find("p1", "nope"));
    }

    [Fact]
    public void Subscriber_GetsCurrentState_ThenEachSlideChange_AndEnd()
    {
        var (hub, _) = NewHub();
        var s = hub.Start(P(), "u1", "سارة", null);
        hub.SetState(s, 2, 16);
        var sub = hub.Subscribe(s)!.Value;
        var first = Drain(sub.Reader);
        Assert.Contains("event: state\ndata: {\"index\":2,\"total\":16}\n\n", first);
        Assert.Contains(first, e => e.Contains("\"viewers\":1"));
        hub.SetState(s, 2, 16);                                     // لا تغيير ← لا حدث
        Assert.Empty(Drain(sub.Reader));
        hub.SetState(s, 99, 16);                                    // خارج المدى يُقصر
        Assert.Equal(new[] { "event: state\ndata: {\"index\":15,\"total\":16}\n\n" }, Drain(sub.Reader));
        hub.End(s);
        Assert.Contains(Drain(sub.Reader), e => e.StartsWith("event: end"));
        Assert.True(sub.Reader.Completion.IsCompleted);
        Assert.Null(hub.ActiveFor("p1"));
        Assert.Null(hub.Subscribe(s));
    }

    [Fact]
    public void Viewers_AreCounted_AndCappedAtMax()
    {
        var (hub, _) = NewHub(max: 2);
        var s = hub.Start(P(), "u1", "سارة", null);
        var a = hub.Subscribe(s)!.Value; var b = hub.Subscribe(s)!.Value;
        Assert.Equal(2, s.Viewers);
        Assert.Null(hub.Subscribe(s));                              // ممتلئة
        hub.Unsubscribe(s, a.Id);
        Assert.Equal(1, s.Viewers);
        Assert.Contains(Drain(b.Reader), e => e.Contains("\"viewers\":1"));
        Assert.NotNull(hub.Subscribe(s));
    }

    [Fact]
    public void Session_Expires_WhenPresenterIsSilent_OrTooOld()
    {
        var (hub, clock) = NewHub();
        var s = hub.Start(P(), "u1", "سارة", null);
        clock.Now += TimeSpan.FromMinutes(44); hub.SetState(s, 1, 5);   // نبضة المقدّم تمدّها
        clock.Now += TimeSpan.FromMinutes(44);
        Assert.NotNull(hub.Find("p1", s.Code));
        clock.Now += TimeSpan.FromMinutes(2);
        Assert.Null(hub.Find("p1", s.Code));
        Assert.True(s.Ended);

        var t = hub.Start(P("p2"), "u1", "سارة", null);
        for (var i = 0; i < 17; i++) { clock.Now += TimeSpan.FromMinutes(30); hub.SetState(t, i % 3, 5); }   // 8.5 ساعة بنبضات
        Assert.Null(hub.Find("p2", t.Code));
    }

    [Theory]
    [InlineData("anyone", null, false, null)] [InlineData("members", null, false, "sign_in_required")]
    [InlineData("members", "org2", true, "forbidden")] [InlineData("members", "org1", true, null)] [InlineData("MEMBERS", "org1", true, null)]
    public void Audience_DecidesWhoMayFollow(string audience, string? viewerOrg, bool signedIn, string? expected)
    {
        var (hub, _) = NewHub();
        var s = hub.Start(P(), "u1", "سارة", audience);
        Assert.Equal(expected, PresentationBroadcastHub.FollowBlock(s, viewerOrg, signedIn));
    }
}

public class TeamsAppTests
{
    [Fact]
    public void PresenterKey_IsSeparateFromFollowCode_AndMatchesOnlyItself()
    {
        var hub = new PresentationBroadcastHub(new Microsoft.Extensions.Configuration.ConfigurationBuilder().Build());
        var s = hub.Start(new Presentation { Id = "p1", OrganizationId = "o1" }, "u1", "سارة", null);
        Assert.Equal(32, s.PresenterKey.Length);
        Assert.NotEqual(s.Code, s.PresenterKey);
        Assert.DoesNotContain(s.Code, s.PresenterKey);
        Assert.True(PresentationBroadcastHub.KeyMatches(s, s.PresenterKey));
        Assert.False(PresentationBroadcastHub.KeyMatches(s, s.Code));
        Assert.False(PresentationBroadcastHub.KeyMatches(s, ""));
        Assert.False(PresentationBroadcastHub.KeyMatches(s, null));
        Assert.False(PresentationBroadcastHub.KeyMatches(s, new string('0', 32)));
        var again = hub.Start(new Presentation { Id = "p1", OrganizationId = "o1" }, "u1", "سارة", null);
        Assert.False(PresentationBroadcastHub.KeyMatches(again, s.PresenterKey));   // جلسة جديدة = مفتاح جديد
    }

    [Theory]
    [InlineData("http://jeem.example.com", false)]
    [InlineData("https://localhost:5001", false)]
    [InlineData("https://10.0.0.5", false)]
    [InlineData("https://intranet", false)]
    [InlineData("https://jeem.example.com", true)]
    public void Package_RequiresPublicHttpsDomain(string url, bool ok) =>
        Assert.Equal(ok, TeamsAppPackage.Problem(new Uri(url)) is null);

    [Fact]
    public void Manifest_HasStageSharing_AndPointsOnlyAtThePlatform()
    {
        var uri = new Uri("https://jeem.example.com/anything");
        using var doc = System.Text.Json.JsonDocument.Parse(TeamsAppPackage.Manifest(uri));
        var m = doc.RootElement;
        Assert.Equal(TeamsAppPackage.AppId(uri).ToString(), m.GetProperty("id").GetString());
        Assert.Equal(TeamsAppPackage.AppId(new Uri("https://JEEM.example.com")), TeamsAppPackage.AppId(uri));
        Assert.NotEqual(TeamsAppPackage.AppId(new Uri("https://other.example.com")), TeamsAppPackage.AppId(uri));
        var tab = m.GetProperty("configurableTabs")[0];
        Assert.Equal("https://jeem.example.com/teams/config.html", tab.GetProperty("configurationUrl").GetString());
        var ctx = tab.GetProperty("context").EnumerateArray().Select(x => x.GetString()).ToList();
        Assert.Contains("meetingSidePanel", ctx); Assert.Contains("meetingStage", ctx);
        Assert.Equal("jeem.example.com", m.GetProperty("validDomains")[0].GetString());
        var rsc = m.GetProperty("authorization").GetProperty("permissions").GetProperty("resourceSpecific")[0];
        Assert.Equal("MeetingStage.Write.Chat", rsc.GetProperty("name").GetString());
        Assert.Equal("Delegated", rsc.GetProperty("type").GetString());
        Assert.True(m.GetProperty("description").GetProperty("short").GetString()!.Length <= 80);
        Assert.True(m.GetProperty("name").GetProperty("short").GetString()!.Length <= 30);
    }

    [Fact]
    public void Package_IsZip_WithManifestAndIconsAtRoot()
    {
        var zip = TeamsAppPackage.Build(new Uri("https://jeem.example.com"), new byte[] { 1, 2 }, new byte[] { 3 });
        using var archive = new System.IO.Compression.ZipArchive(new MemoryStream(zip));
        Assert.Equal(new[] { "color.png", "manifest.json", "outline.png" }, archive.Entries.Select(e => e.FullName).OrderBy(x => x).ToArray());
    }

    [Fact]
    public void TeamsPages_Exist_AndUseTheBundledLibrary()
    {
        var root = Path.GetFullPath(Path.Combine(AppContext.BaseDirectory, "..", "..", "..", "..", "ChatToDashboard.Api", "wwwroot", "teams"));
        foreach (var f in new[] { "config.html", "panel.html", "teams-js.min.js", "color.png", "outline.png" }) Assert.True(File.Exists(Path.Combine(root, f)), f);
        Assert.Contains("/teams/teams-js.min.js", File.ReadAllText(Path.Combine(root, "config.html")));
        Assert.Contains("registerOnSaveHandler", File.ReadAllText(Path.Combine(root, "config.html")));
        Assert.DoesNotContain("cdn", File.ReadAllText(Path.Combine(root, "panel.html")), StringComparison.OrdinalIgnoreCase);
    }
}

public class ZoomAppTests
{
    [Fact]
    public void SecurityHeaders_AreTheFourZoomRequires_AndCspAllowsOnlyThePlatform()
    {
        var h = ZoomApp.SecurityHeaders;
        foreach (var name in new[] { "Strict-Transport-Security", "X-Content-Type-Options", "Content-Security-Policy", "Referrer-Policy" }) Assert.True(h.ContainsKey(name), name);
        Assert.Equal("nosniff", h["X-Content-Type-Options"]);
        var csp = h["Content-Security-Policy"];
        Assert.Contains("script-src 'self'", csp);
        Assert.DoesNotContain("unsafe-inline'; img", csp.Split("style-src")[0]);   // لا سكربتات مضمّنة
        Assert.DoesNotContain("http", csp);                                          // لا أصل خارجي
        Assert.Contains("frame-src 'self'", csp);
    }

    [Theory]
    [InlineData("/zoom/app", true)]
    [InlineData("/zoom/auth", true)]
    [InlineData("/zoom/app.js", true)]
    [InlineData("/ZOOM/app", true)]
    [InlineData("/zoomer", false)]
    [InlineData("/p/x/y", false)]
    [InlineData("/api/zoom/status", false)]
    public void IsZoomPath_CoversOnlyTheAppFolder(string path, bool expected) => Assert.Equal(expected, ZoomApp.IsZoomPath(path));

    [Fact]
    public void AppFiles_Exist_AndPageHasNoInlineScript_AndCapabilitiesMatchTheClient()
    {
        var root = Path.GetFullPath(Path.Combine(AppContext.BaseDirectory, "..", "..", "..", "..", "ChatToDashboard.Api", "wwwroot", "zoom"));
        foreach (var f in new[] { "app.html", "app.js", "installed.html", "zoom-sdk.es.js" }) Assert.True(File.Exists(Path.Combine(root, f)), f);
        var html = File.ReadAllText(Path.Combine(root, "app.html"));
        // سياسة المحتوى تمنع السكربت المضمّن ومعالجات الأحداث في الوسوم
        Assert.Single(System.Text.RegularExpressions.Regex.Matches(html, "<script"));
        Assert.Contains("<script type=\"module\" src=\"/zoom/app.js\"></script>", html);
        Assert.DoesNotMatch(@"\son[a-z]+\s*=", html);
        var js = File.ReadAllText(Path.Combine(root, "app.js"));
        foreach (var cap in ZoomApp.Capabilities) Assert.Contains("'" + cap + "'", js);
        Assert.DoesNotContain("appssdk.zoom.us", js);
    }
}
