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
