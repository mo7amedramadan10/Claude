using System.Collections.Concurrent;
using System.Text.Json;
using System.Threading.Channels;

namespace ChatToDashboard.Api.Presentations;

/// <summary>من يتابع العرض المباشر: أي من معه الرابط، أو أعضاء منظمة العرض المسجَّلون فقط.</summary>
public static class BroadcastAudience
{
    public const string Anyone = "anyone", Members = "members";
    public static string Normalize(string? value) => string.Equals(value?.Trim(), Members, StringComparison.OrdinalIgnoreCase) ? Members : Anyone;
}

/// <summary>جلسة عرض مباشر لعرض منشور: المقدّم يحرّك الشرائح والمتابعون يرون شريحته في صفحاتهم.</summary>
public sealed class BroadcastSession
{
    public string Code { get; init; } = "";
    /// <summary>مفتاح المقدّم: يتحكم به في الجلسة من مكان بلا كوكي الدخول (لوحة Teams الجانبية، أو جهاز آخر). لا يدخل رابط المتابعة أبدًا.</summary>
    public string PresenterKey { get; init; } = "";
    public string PresentationId { get; init; } = "";
    public string? OrganizationId { get; init; }
    public string PresenterUserId { get; init; } = "";
    public string PresenterName { get; init; } = "";
    public string Audience { get; init; } = BroadcastAudience.Anyone;
    public DateTime StartedAt { get; init; }
    public DateTime LastPresenterAt { get; set; }
    public int Index { get; set; }
    public int Total { get; set; }
    public bool Ended { get; set; }
    internal ConcurrentDictionary<Guid, Channel<string>> Subscribers { get; } = new();
    public int Viewers => Subscribers.Count;
}

/// <summary>
/// قناة «العرض المباشر» في الذاكرة: جلسة واحدة فعّالة لكل عرض منشور، برمز عشوائي في رابط المتابعة. المقدّم (صاحب العرض أو
/// المسؤول) يرسل رقم شريحته، والمتابعون يستقبلونه بأحداث SSE (<see cref="Subscribe"/>). لا يُخزَّن شيء في القاعدة: الجلسة تنتهي
/// بإنهائها، أو بعد <see cref="IdleTimeout"/> بلا إشارة من المقدّم، أو <see cref="MaxAge"/> من بدئها، أو بإعادة تشغيل الخادم.
/// **خادم واحد**: مع أكثر من نسخة للتطبيق يلزم وسيط مشترك (غير منفَّذ).
/// </summary>
public class PresentationBroadcastHub
{
    public static readonly TimeSpan IdleTimeout = TimeSpan.FromMinutes(45), MaxAge = TimeSpan.FromHours(8);
    private readonly ConcurrentDictionary<string, BroadcastSession> _byCode = new();
    private readonly ConcurrentDictionary<string, string> _codeByPresentation = new();
    private readonly TimeProvider _time;
    private readonly int _maxViewers;

    public PresentationBroadcastHub(IConfiguration config, TimeProvider? time = null)
    {
        _time = time ?? TimeProvider.System;
        _maxViewers = Math.Clamp(config.GetValue("Presentations:BroadcastMaxViewers", 300), 1, 5000);
    }

    private DateTime Now => _time.GetUtcNow().UtcDateTime;
    public int MaxViewers => _maxViewers;

    /// <summary>يبدأ جلسة للعرض (وينهي السابقة له إن وُجدت — روابط متابعتها تتوقف).</summary>
    public BroadcastSession Start(Presentation p, string userId, string userName, string? audience)
    {
        if (_codeByPresentation.TryGetValue(p.Id, out var old) && _byCode.TryGetValue(old, out var prev)) End(prev);
        var s = new BroadcastSession
        {
            Code = Convert.ToHexString(System.Security.Cryptography.RandomNumberGenerator.GetBytes(8)).ToLowerInvariant(),
            PresenterKey = Convert.ToHexString(System.Security.Cryptography.RandomNumberGenerator.GetBytes(16)).ToLowerInvariant(),
            PresentationId = p.Id, OrganizationId = p.OrganizationId, PresenterUserId = userId, PresenterName = userName,
            Audience = BroadcastAudience.Normalize(audience), StartedAt = Now, LastPresenterAt = Now,
        };
        _byCode[s.Code] = s; _codeByPresentation[p.Id] = s.Code;
        return s;
    }

    /// <summary>الجلسة الفعّالة بالرمز لهذا العرض؛ null إن لم توجد أو انتهت (والمنتهية بالمهلة تُنهى هنا).</summary>
    public BroadcastSession? Find(string presentationId, string? code)
    {
        if (string.IsNullOrEmpty(code) || !_byCode.TryGetValue(code, out var s) || s.PresentationId != presentationId) return null;
        if (!s.Ended && (Now - s.LastPresenterAt > IdleTimeout || Now - s.StartedAt > MaxAge)) End(s);
        return s.Ended ? null : s;
    }

    /// <summary>الجلسة الفعّالة للعرض (لصاحبه حين يعيد فتح الصفحة).</summary>
    public BroadcastSession? ActiveFor(string presentationId) =>
        _codeByPresentation.TryGetValue(presentationId, out var code) ? Find(presentationId, code) : null;

    /// <summary>هل يحق لهذا المشاهد متابعة الجلسة؟ null = نعم، وإلا رمز السبب: sign_in_required أو forbidden.</summary>
    public static string? FollowBlock(BroadcastSession s, string? viewerOrganizationId, bool signedIn)
    {
        if (s.Audience != BroadcastAudience.Members) return null;
        if (!signedIn) return "sign_in_required";
        return string.Equals(viewerOrganizationId, s.OrganizationId, StringComparison.Ordinal) ? null : "forbidden";
    }

    /// <summary>هل المفتاح المرسل (ترويسة <c>X-Jeem-Present-Key</c>) هو مفتاح مقدّم هذه الجلسة؟ مقارنة بزمن ثابت.</summary>
    public static bool KeyMatches(BroadcastSession s, string? key) =>
        !string.IsNullOrEmpty(key) && key.Length == s.PresenterKey.Length && s.PresenterKey.Length > 0 &&
        System.Security.Cryptography.CryptographicOperations.FixedTimeEquals(System.Text.Encoding.ASCII.GetBytes(key), System.Text.Encoding.ASCII.GetBytes(s.PresenterKey));

    public void SetState(BroadcastSession s, int index, int total)
    {
        s.LastPresenterAt = Now;
        total = Math.Clamp(total, 0, 2000); index = Math.Clamp(index, 0, Math.Max(0, total - 1));
        if (s.Index == index && s.Total == total) return;
        s.Index = index; s.Total = total;
        Publish(s, StateEvent(s));
    }

    public void End(BroadcastSession s)
    {
        if (s.Ended) return;
        s.Ended = true;
        Publish(s, Event("end", new { }));
        foreach (var ch in s.Subscribers.Values) ch.Writer.TryComplete();
        s.Subscribers.Clear();
        _byCode.TryRemove(s.Code, out _);
        _codeByPresentation.TryRemove(new KeyValuePair<string, string>(s.PresentationId, s.Code));
    }

    /// <summary>اشتراك متابع: قناة تبدأ بالحالة الحالية. null إن امتلأت الجلسة (<see cref="MaxViewers"/>).</summary>
    public (Guid Id, ChannelReader<string> Reader)? Subscribe(BroadcastSession s)
    {
        if (s.Ended || s.Subscribers.Count >= _maxViewers) return null;
        var ch = Channel.CreateBounded<string>(new BoundedChannelOptions(32) { FullMode = BoundedChannelFullMode.DropOldest, SingleReader = true });
        var id = Guid.NewGuid();
        ch.Writer.TryWrite(StateEvent(s));
        s.Subscribers[id] = ch;
        Publish(s, ViewersEvent(s));
        return (id, ch.Reader);
    }

    public void Unsubscribe(BroadcastSession s, Guid id)
    {
        if (s.Subscribers.TryRemove(id, out var ch)) ch.Writer.TryComplete();
        if (!s.Ended) Publish(s, ViewersEvent(s));
    }

    private static void Publish(BroadcastSession s, string sse) { foreach (var ch in s.Subscribers.Values) ch.Writer.TryWrite(sse); }
    private static string StateEvent(BroadcastSession s) => Event("state", new { index = s.Index, total = s.Total });
    private static string ViewersEvent(BroadcastSession s) => Event("viewers", new { viewers = s.Viewers });
    internal static string Event(string name, object data) => $"event: {name}\ndata: {JsonSerializer.Serialize(data)}\n\n";
}
