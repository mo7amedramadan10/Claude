using System.Text.RegularExpressions;
using ChatToDashboard.Api.Rendering;
using ChatToDashboard.Api.Share;

namespace ChatToDashboard.Api.Email;

/// <summary>«نسخة البريد» للوحة متابعة منشورة: صفحة الرابط العام نفسها تُفتح في متصفح التصوير بوضع <c>mailshot</c>
/// (بلا رأس ولا مساعد، والصفحة بطولها)، فتُحدَّث أرقامها بصلاحية صاحب الرابط كما عند أي فتح، ثم تُصوَّر.
/// الصفحة من كود المنصة لا من المستخدم، ولا يُسمح لها إلا بواجهتي هذا الرابط (اللقطة وتحديث العنصر).</summary>
public sealed class DashboardEmailService
{
    private readonly PageRenderService _render;
    private readonly EmailSnapshotStore _snapshots;
    private readonly IConfiguration _config;

    public DashboardEmailService(PageRenderService render, EmailSnapshotStore snapshots, IConfiguration config)
    {
        _render = render; _snapshots = snapshots; _config = config;
    }

    public bool Available => _render.ChromiumPath() is not null;

    /// <summary>معرّف اللقطات لرابط لوحة في <see cref="EmailSnapshotStore"/> (العمود نفسه الذي يحمل معرّف التصميم).</summary>
    public static string SnapshotOwner(string shareId) => "share:" + shareId;

    /// <summary>مسار صفحة التصوير وما يُسمح لها به من واجهات الخادم.</summary>
    internal static (string Path, List<RenderAllow> Allow) Plan(string shareId)
    {
        if (!Regex.IsMatch(shareId, "^[A-Za-z0-9_-]{6,64}$")) throw new PageRenderException("معرّف الرابط غير صالح.");
        var id = Regex.Escape(shareId);
        return ($"/?share={shareId}&mailshot=1", new List<RenderAllow>
        {
            new("GET", new Regex($"^/api/share/{id}$")),
            new("POST", new Regex($"^/api/share/{id}/widgets/\\d{{1,4}}/refresh$")),
        });
    }

    /// <summary>يصوّر اللوحة المنشورة الآن ويحفظ اللقطة. يرمي <see cref="PageRenderException"/> برسالة تصلح للعرض.</summary>
    public async Task<EmailSnapshot> CaptureAsync(SharedDashboard share, string userId, CancellationToken ct)
    {
        var (path, allow) = Plan(share.Id);
        var max = Math.Clamp(_config.GetValue("Rendering:EmailMaxBoardImages", 12), 1, 40);
        var result = await _render.RenderAsync(new PageRenderRequest { Kind = "track", SelfPath = path, Allow = allow, MaxImages = max }, ct);
        if (result.Images.Count == 0) throw new PageRenderException("لم ينتج عن تصوير اللوحة أي صورة.");
        return await _snapshots.SaveAsync(SnapshotOwner(share.Id), 0, "board", "track", userId, result, ct);
    }

    /// <summary>وقت اللقطة بتوقيت <c>Email:TimeZone</c> (افتراضيًا الرياض) لسطر «الأرقام كما في…».</summary>
    public string StampOf(DateTime utc, string lang)
    {
        var id = _config["Email:TimeZone"] is { Length: > 0 } z ? z : "Asia/Riyadh";
        TimeZoneInfo tz; try { tz = TimeZoneInfo.FindSystemTimeZoneById(id); } catch (Exception) { tz = TimeZoneInfo.Utc; }
        var local = TimeZoneInfo.ConvertTimeFromUtc(DateTime.SpecifyKind(utc, DateTimeKind.Utc), tz);
        var stamp = local.ToString("yyyy-MM-dd HH:mm", System.Globalization.CultureInfo.InvariantCulture);
        return lang == "en" ? $"Figures as of {stamp}" : $"الأرقام كما في {stamp}";
    }

    public EmailModel Model(SharedDashboard share, EmailSnapshot snap, string baseUrl, string? orgSlug, string? note)
    {
        note = string.IsNullOrWhiteSpace(note) ? null : note.Trim();
        if (note is { Length: > 2000 }) note = note[..2000];
        return new EmailModel
        {
            Title = share.Question, Kind = "track", Lang = snap.Lang, Note = note, Total = 0, Truncated = snap.Truncated,
            OpenUrl = share.IsLive ? baseUrl + share.PublicPath(orgSlug) : null, Caption = StampOf(snap.CreatedAt, snap.Lang),
            Images = snap.Images.Select(i => new EmailImage($"{baseUrl}/api/freeform/email/{snap.Id}/{i.Idx}.jpg", i.Width, i.Height, i.SourceIndex)).ToList(),
        };
    }
}
