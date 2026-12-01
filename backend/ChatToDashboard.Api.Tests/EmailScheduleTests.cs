using ChatToDashboard.Api.Email;
using ChatToDashboard.Api.ExternalSystems;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>الإرسال المجدول: حساب الموعد التالي، تنظيف المستلمين، إعدادات البريد، وبناء الرسالة بالصور داخلها.</summary>
public class EmailScheduleTests
{
    private static EmailSchedule S(string freq, int hour = 8, int minute = 0, int dow = 0, int dom = 1) =>
        new() { Frequency = freq, Hour = hour, Minute = minute, DayOfWeek = dow, DayOfMonth = dom, TimeZone = "Asia/Riyadh" };
    private static DateTime Utc(int y, int mo, int d, int h, int mi = 0) => new(y, mo, d, h, mi, 0, DateTimeKind.Utc);

    [Fact]
    public void Next_Daily_IsLocalTimeInScheduleZone()
    {
        // 08:00 الرياض = 05:00 UTC
        Assert.Equal(Utc(2026, 12, 1, 5), EmailScheduleMath.Next(S("daily"), Utc(2026, 12, 1, 4)));
        Assert.Equal(Utc(2026, 12, 2, 5), EmailScheduleMath.Next(S("daily"), Utc(2026, 12, 1, 5)));   // بعد الموعد تمامًا لا عنده
        Assert.Equal(Utc(2026, 12, 2, 5), EmailScheduleMath.Next(S("daily"), Utc(2026, 12, 1, 22)));
        // 01:30 الرياض = 22:30 UTC اليوم السابق
        Assert.Equal(Utc(2026, 12, 1, 22, 30), EmailScheduleMath.Next(S("daily", 1, 30), Utc(2026, 12, 1, 12)));
    }

    [Fact]
    public void Next_WeeklyAndMonthly()
    {
        // 2026-12-01 ثلاثاء؛ الأحد التالي 2026-12-06
        Assert.Equal(Utc(2026, 12, 6, 5), EmailScheduleMath.Next(S("weekly", dow: 0), Utc(2026, 12, 1, 12)));
        Assert.Equal(Utc(2026, 12, 8, 5), EmailScheduleMath.Next(S("weekly", dow: 2), Utc(2026, 12, 1, 12))); // الثلاثاء نفسه فات موعده
        Assert.Equal(Utc(2026, 12, 15, 5), EmailScheduleMath.Next(S("monthly", dom: 15), Utc(2026, 12, 1, 12)));
        Assert.Equal(Utc(2027, 1, 1, 5), EmailScheduleMath.Next(S("monthly", dom: 1), Utc(2026, 12, 1, 12)));
        // يوم 31 في شهر أقصر = آخر يوم فيه
        Assert.Equal(Utc(2027, 2, 28, 5), EmailScheduleMath.Next(S("monthly", dom: 31), Utc(2027, 2, 1, 0)));
        Assert.Equal(Utc(2026, 12, 31, 5), EmailScheduleMath.Next(S("monthly", dom: 31), Utc(2026, 12, 1, 12)));
    }

    [Fact]
    public void Recipients_AreCleanedAndValidated()
    {
        var ok = MailSender.ParseRecipients(new[] { "a@example.com, B@example.com;a@example.com\n<c@example.org>", "سيء، x@y" }, out var bad);
        Assert.Equal(new[] { "a@example.com", "B@example.com", "c@example.org" }, ok);
        Assert.Equal(new[] { "سيء", "x@y" }, bad);
        Assert.False(MailSender.IsAddress("a@b.com\r\nBcc: x@y.com"));
        Assert.False(MailSender.IsAddress("no-at.example.com"));
    }

    [Fact]
    public void MailSettings_DefaultsAndCatalogEntry()
    {
        var m = MailSettings.From(new Dictionary<string, string> { ["host"] = " smtp.example.com ", ["port"] = "465", ["security"] = "", ["from_address"] = "r@example.com" });
        Assert.Equal(("smtp.example.com", 465, "ssl"), (m.Host, m.Port, m.Security));
        Assert.Null(m.Username);
        Assert.Equal("starttls", MailSettings.From(new Dictionary<string, string> { ["host"] = "h", ["port"] = "x", ["security"] = "weird" }).Security);
        var def = SystemCatalog.Find(SystemCatalog.MailKind)!;
        Assert.True(def.IsService);
        Assert.Empty(def.Datasets);
        Assert.Contains(def.Fields, f => f.Key == "password" && f.Secret);
        Assert.All(SystemCatalog.All.Where(d => d.Key != SystemCatalog.MailKind), d => Assert.False(d.IsService));
    }

    [Fact]
    public void Build_EmbedsImagesByContentId()
    {
        var model = new EmailModel { Title = "لوحة المبيعات", Kind = "track", OpenUrl = "https://jeem.example/d/o/s", Caption = "الأرقام كما في 2026-12-01 08:00" };
        model.Images.Add(new EmailImage("", 1640, 900, 0)); model.Images.Add(new EmailImage("", 1640, 700, 0));
        var msg = MailSender.Build(new MailSettings("h", 587, "starttls", null, null, "reports@example.com", "تقارير"), model, new[] { new byte[] { 1, 2, 3 }, new byte[] { 4, 5 } });
        Assert.Equal("لوحة المبيعات", msg.Subject);
        Assert.Equal("reports@example.com", msg.From.Mailboxes.Single().Address);
        var html = msg.HtmlBody!;
        Assert.Equal(2, System.Text.RegularExpressions.Regex.Matches(html, "src=\"cid:").Count);
        Assert.Contains("افتح اللوحة الحيّة", html);
        Assert.Equal(2, msg.BodyParts.Count(p => p.ContentType.MimeType == "image/jpeg"));
        Assert.Contains("https://jeem.example/d/o/s", msg.TextBody);
    }
}
