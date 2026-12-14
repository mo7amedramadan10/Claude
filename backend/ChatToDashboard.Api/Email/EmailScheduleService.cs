using System.Collections.Concurrent;
using System.Text.Json;
using ChatToDashboard.Api.Controllers;
using ChatToDashboard.Api.Decks;
using ChatToDashboard.Api.Freeform;
using ChatToDashboard.Api.Organizations;
using ChatToDashboard.Api.Presentations;
using ChatToDashboard.Api.Rendering;
using ChatToDashboard.Api.Share;
using ChatToDashboard.Api.Users;

namespace ChatToDashboard.Api.Email;

/// <summary>خطأ في طلب جدول/إرسال برسالة تصلح للعرض ورمز HTTP.</summary>
public sealed class EmailSendException : Exception
{
    public int Status { get; }
    public EmailSendException(string message, int status = 400) : base(message) { Status = status; }
}

/// <summary>ما يطلبه المستخدم لجدول أو لإرسال الآن.</summary>
public class EmailScheduleRequest
{
    public List<string>? Recipients { get; set; }
    public string? Note { get; set; }
    public string? Frequency { get; set; }
    public int? DayOfWeek { get; set; }
    public int? DayOfMonth { get; set; }
    /// <summary>الوقت المحلي «HH:mm» بتوقيت <c>Email:TimeZone</c>.</summary>
    public string? Time { get; set; }
    public bool? Enabled { get; set; }
    /// <summary>خيارات تصوير التصميم (الشرائح/الشكل) كما في طلب نسخة البريد.</summary>
    public FreeformEmailRequest? Options { get; set; }
}

/// <summary>إرسال المنصة: «إرسال الآن» والإرسال المجدول للوحات المتابعة المنشورة وتصاميم حر. يصوّر الهدف (بأرقام محدَّثة)
/// ويبني الرسالة بالصور داخلها ويرسلها عبر بريد المنظمة (نظام «بريد المنصة» في الأنظمة الخارجية).
/// خدمة خلفية تفحص المستحق كل دقيقة؛ خادم واحد (الحجز في القاعدة يمنع التكرار بين نسخ).</summary>
public sealed class EmailScheduleService : BackgroundService
{
    private readonly EmailScheduleStore _store;
    private readonly MailSender _mail;
    private readonly DashboardEmailService _boards;
    private readonly EmailSnapshotStore _snapshots;
    private readonly PageRenderService _render;
    private readonly ShareStore _shares;
    private readonly FreeformStore _designs;
    private readonly PresentationStore _presentations;
    private readonly PresentationLiveDataService _live;
    private readonly OrganizationStore _organizations;
    private readonly UserStore _users;
    private readonly DeckBrandStore _brands;
    private readonly DeckBrandFontStore _fonts;
    private readonly BrandIdentityStore _identities;
    private readonly IConfiguration _config;
    private readonly ILogger<EmailScheduleService> _log;
    private readonly ConcurrentDictionary<string, (DateOnly Day, int Count)> _sentToday = new();

    public EmailScheduleService(EmailScheduleStore store, MailSender mail, DashboardEmailService boards, EmailSnapshotStore snapshots, PageRenderService render,
        ShareStore shares, FreeformStore designs, PresentationStore presentations, PresentationLiveDataService live, OrganizationStore organizations, UserStore users,
        DeckBrandStore brands, DeckBrandFontStore fonts, BrandIdentityStore identities, IConfiguration config, ILogger<EmailScheduleService> log)
    {
        _store = store; _mail = mail; _boards = boards; _snapshots = snapshots; _render = render; _shares = shares; _designs = designs; _presentations = presentations;
        _live = live; _organizations = organizations; _users = users; _brands = brands; _fonts = fonts; _identities = identities; _config = config; _log = log;
    }

    public string TimeZoneId => _config["Email:TimeZone"] is { Length: > 0 } z ? z : "Asia/Riyadh";

    // ---------------- التحقق والتحويل ----------------

    /// <summary>يطبّق الطلب على جدول (جديد أو قائم) بعد التحقق؛ يرمي <see cref="EmailSendException"/>.</summary>
    public void Apply(EmailSchedule s, EmailScheduleRequest r, bool creating)
    {
        if (r.Recipients is not null || creating)
        {
            var list = MailSender.ParseRecipients(r.Recipients, out var invalid);
            if (invalid.Count > 0) throw new EmailSendException("عناوين غير صالحة: " + string.Join("، ", invalid.Take(5)));
            if (list.Count == 0) throw new EmailSendException("اكتب عنوان بريد واحدًا على الأقل.");
            if (list.Count > EmailScheduleStore.MaxRecipients) throw new EmailSendException($"الحد الأقصى {EmailScheduleStore.MaxRecipients} مستلمًا.");
            s.RecipientsJson = JsonSerializer.Serialize(list);
        }
        if (r.Note is not null) { var n = r.Note.Trim(); s.Note = n.Length == 0 ? null : n.Length > 2000 ? n[..2000] : n; }
        if (r.Frequency is not null || creating)
        {
            var f = (r.Frequency ?? "weekly").Trim().ToLowerInvariant();
            if (!EmailScheduleMath.Frequencies.Contains(f)) throw new EmailSendException("اختر التكرار: يومي أو أسبوعي أو شهري.");
            s.Frequency = f;
        }
        if (r.DayOfWeek is { } dow) { if (dow is < 0 or > 6) throw new EmailSendException("يوم الأسبوع غير صالح."); s.DayOfWeek = dow; }
        if (r.DayOfMonth is { } dom) { if (dom is < 1 or > 31) throw new EmailSendException("يوم الشهر بين 1 و31."); s.DayOfMonth = dom; }
        if (r.Time is not null)
        {
            var m = System.Text.RegularExpressions.Regex.Match(r.Time.Trim(), @"^(\d{1,2}):(\d{2})$");
            if (!m.Success || int.Parse(m.Groups[1].Value) > 23 || int.Parse(m.Groups[2].Value) > 59) throw new EmailSendException("اكتب الوقت بصيغة 08:30.");
            s.Hour = int.Parse(m.Groups[1].Value); s.Minute = int.Parse(m.Groups[2].Value);
        }
        if (r.Options is not null) s.OptionsJson = JsonSerializer.Serialize(new { slides = r.Options.Slides, index = r.Options.Index, count = r.Options.Count, mode = r.Options.Mode });
        if (r.Enabled is { } en) { s.Enabled = en; if (en) s.FailCount = 0; }
        s.TimeZone = TimeZoneId;
        s.NextRunAt = s.Enabled ? EmailScheduleMath.Next(s, DateTime.UtcNow) : null;
    }

    public object Dto(EmailSchedule s) => new
    {
        id = s.Id, recipients = s.Recipients(), note = s.Note, frequency = s.Frequency, dayOfWeek = s.DayOfWeek, dayOfMonth = s.DayOfMonth,
        time = $"{s.Hour:00}:{s.Minute:00}", timeZone = s.TimeZone, enabled = s.Enabled, nextRunAt = s.NextRunAt, lastRunAt = s.LastRunAt, lastOk = s.LastOk, lastError = s.LastError, sentCount = s.SentCount,
    };

    public async Task<object> StatusAsync(AppUser user, string targetKind, string targetId, CancellationToken ct)
    {
        var mail = await _mail.SettingsAsync(user.OrganizationId, ct);
        var items = await _store.ListAsync(user.Id, targetKind, targetId, ct);
        return new
        {
            mailReady = mail is not null, mailFrom = mail?.FromAddress, renderReady = _render.ChromiumPath() is not null, timeZone = TimeZoneId,
            isAdmin = user.Role == UserRoles.Admin, maxRecipients = EmailScheduleStore.MaxRecipients, items = items.Select(Dto),
        };
    }

    public async Task<EmailSchedule> CreateAsync(AppUser user, string targetKind, string targetId, string title, string baseUrl, EmailScheduleRequest r, CancellationToken ct)
    {
        if (await _store.CountAsync(user.Id, ct) >= EmailScheduleStore.MaxPerUser) throw new EmailSendException($"الحد الأقصى {EmailScheduleStore.MaxPerUser} جدول إرسال لكل مستخدم.");
        var s = new EmailSchedule { OrganizationId = user.OrganizationId, OwnerUserId = user.Id, TargetKind = targetKind, TargetId = targetId, Title = title.Length > 400 ? title[..400] : title, BaseUrl = baseUrl, Enabled = true };
        Apply(s, r, creating: true);
        return await _store.CreateAsync(s, ct);
    }

    /// <summary>جدول يملكه المستخدم على هذا الهدف، وإلا خطأ 404.</summary>
    public async Task<EmailSchedule> OwnAsync(AppUser user, string scheduleId, string targetKind, string targetId, CancellationToken ct)
    {
        var s = await _store.GetAsync(scheduleId, ct);
        if (s is null || s.OwnerUserId != user.Id || s.TargetKind != targetKind || s.TargetId != targetId) throw new EmailSendException("الجدول غير موجود.", 404);
        return s;
    }

    public async Task<EmailSchedule> UpdateAsync(EmailSchedule s, EmailScheduleRequest r, string baseUrl, CancellationToken ct)
    {
        s.BaseUrl = baseUrl; Apply(s, r, creating: false);
        await _store.UpdateAsync(s, ct);
        return s;
    }

    public Task DeleteAsync(EmailSchedule s, CancellationToken ct) => _store.DeleteAsync(s.Id, ct);

    /// <summary>إرسال الآن بلا جدول محفوظ.</summary>
    public async Task<(int Sent, string? Error)> SendNowAsync(AppUser user, string targetKind, string targetId, string baseUrl, EmailScheduleRequest r, CancellationToken ct)
    {
        var s = new EmailSchedule { OrganizationId = user.OrganizationId, OwnerUserId = user.Id, TargetKind = targetKind, TargetId = targetId, BaseUrl = baseUrl, Frequency = "daily" };
        Apply(s, new EmailScheduleRequest { Recipients = r.Recipients, Note = r.Note ?? "", Options = r.Options, Frequency = "daily" }, creating: true);
        return await RunAsync(s, ct);
    }

    // ---------------- التنفيذ ----------------

    private bool ConsumeDaily(string? organizationId, int count)
    {
        var cap = _config.GetValue("Email:MaxMessagesPerOrgPerDay", 500);
        var key = organizationId ?? ""; var today = DateOnly.FromDateTime(DateTime.UtcNow);
        var now = _sentToday.AddOrUpdate(key, _ => (today, count), (_, v) => v.Day == today ? (today, v.Count + count) : (today, count));
        return now.Count <= cap;
    }

    private string BaseUrlOf(EmailSchedule s)
    {
        var configured = _config["Rendering:PublicBaseUrl"]?.Trim();
        return (string.IsNullOrEmpty(configured) ? s.BaseUrl ?? "" : configured).TrimEnd('/');
    }

    /// <summary>ينفّذ الجدول مرة: تصوير ثم إرسال. يعيد عدد من أُرسل إليهم وسبب الفشل إن وُجد (لا يرمي).</summary>
    public async Task<(int Sent, string? Error)> RunAsync(EmailSchedule s, CancellationToken ct)
    {
        try
        {
            var owner = await _users.FindByIdAsync(s.OwnerUserId, ct);
            if (owner is null || !owner.IsActive) return (0, "حساب صاحب الجدول غير موجود أو معطّل.");
            var mail = await _mail.SettingsAsync(owner.OrganizationId, ct);
            if (mail is null) return (0, "بريد المنصة غير مضبوط لمنظمتك — يضبطه المسؤول من «الأنظمة الخارجية» ← «بريد المنصة (SMTP)».");
            if (_render.ChromiumPath() is null) return (0, PageRenderService.UnavailableMessage);
            var recipients = s.Recipients();
            if (recipients.Count == 0) return (0, "لا مستلمين.");
            if (!ConsumeDaily(owner.OrganizationId, recipients.Count)) return (0, "بلغت منظمتك الحد اليومي لرسائل المنصة — يُستأنف الإرسال غدًا.");

            var (model, snap) = s.TargetKind == "share" ? await BoardAsync(s, owner, ct) : await DesignAsync(s, owner, ct);
            var images = new List<byte[]>();
            foreach (var i in snap.Images) images.Add(await _snapshots.ImageAsync(snap.Id, i.Idx, ct) ?? Array.Empty<byte>());
            var message = MailSender.Build(mail, model, images);
            var (sent, error) = await _mail.SendAsync(mail, message, recipients, ct);
            if (sent == 0) return (0, error ?? "لم تُرسل أي رسالة.");
            return (sent, error is null ? null : $"أُرسلت إلى {sent} من {recipients.Count} — {error}");
        }
        catch (EmailSendException ex) { return (0, ex.Message); }
        catch (PageRenderException ex) { return (0, ex.Message); }
        catch (Exception ex) when (ex is not OperationCanceledException || !ct.IsCancellationRequested)
        {
            _log.LogWarning(ex, "Email schedule {Id} failed", s.Id);
            return (0, "تعذّر الإرسال: خطأ غير متوقع.");
        }
    }

    private async Task<(EmailModel, EmailSnapshot)> BoardAsync(EmailSchedule s, AppUser owner, CancellationToken ct)
    {
        var share = await _shares.GetAsync(s.TargetId, ct);
        if (share is null || share.CreatedByUserId != owner.Id) throw new EmailSendException("رابط اللوحة لم يعد موجودًا.");
        if (!share.IsLive) throw new EmailSendException("رابط اللوحة موقوف أو منتهٍ — انشر اللوحة من جديد.");
        var snap = await _boards.CaptureAsync(share, owner.Id, ct);
        var orgSlug = share.OrganizationId is null ? null : (await _organizations.FindByIdAsync(share.OrganizationId, ct))?.Slug;
        return (_boards.Model(share, snap, BaseUrlOf(s), orgSlug, s.Note), snap);
    }

    /// <summary>صفحة التصميم جاهزة للتصوير: شعار الهوية وعُدد المنصة، وببيانات محدَّثة إن كان منشورًا ببيانات حيّة.</summary>
    public async Task<string> DesignHtmlAsync(FreeformDesign d, bool fresh, CancellationToken ct)
    {
        var html = d.Html;
        if (fresh && d.PresentationId is not null && await _presentations.GetAsync(d.PresentationId, ct) is { } p && PresentationLiveDataService.IsLive(p))
        {
            try { if (await _live.GetAsync(p, true, ct) is { } data) html = PresentationLiveDataService.ApplyToHtml(html, p, data); }
            catch (Exception ex) when (ex is not OperationCanceledException) { _log.LogWarning(ex, "Live data for scheduled email failed"); }
        }
        DeckBrand? brand = null;
        if (!string.IsNullOrWhiteSpace(d.IdentityId)) brand = (await _identities.GetAsync(d.EntityId, d.IdentityId, ct))?.Brand;
        brand ??= await _brands.GetAsync(d.EntityId, ct);
        var fonts = await _fonts.ListAsync(d.EntityId, ct);
        if (brand is not null || fonts.Count > 0) { brand ??= new DeckBrand(); brand.FontFaces = fonts; }
        html = FreeformController.ApplyBrandAssets(html, brand);
        html = FreeformDataBlock.EnsureBlocksKit(html);
        return FreeformDataBlock.EnsurePopupKit(FreeformDataBlock.EnsureMotionKit(html));
    }

    private async Task<(EmailModel, EmailSnapshot)> DesignAsync(EmailSchedule s, AppUser owner, CancellationToken ct)
    {
        var d = await _designs.GetByIdAsync(s.TargetId, ct);
        if (d is null || (d.OrganizationId is not null && d.OrganizationId != owner.OrganizationId)) throw new EmailSendException("التصميم لم يعد موجودًا.");
        if (string.IsNullOrWhiteSpace(d.Html)) throw new EmailSendException("التصميم بلا صفحة.");
        FreeformEmailRequest? opt = null;
        if (!string.IsNullOrEmpty(s.OptionsJson)) { try { opt = JsonSerializer.Deserialize<FreeformEmailRequest>(s.OptionsJson, new JsonSerializerOptions { PropertyNameCaseInsensitive = true }); } catch (JsonException) { } }
        var max = Math.Clamp(_config.GetValue("Rendering:EmailMaxSlides", 20), 1, 40);
        var (key, slides) = FreeformController.EmailOptions(opt, max);
        var rich = FreeformController.EmailRich(opt?.Mode, d.Kind);
        if (rich) { key = "text"; slides = null; }
        var html = await DesignHtmlAsync(d, fresh: true, ct);
        var result = await _render.RenderAsync(new PageRenderRequest { Html = html, Kind = d.Kind, Slides = slides, MaxImages = max, Rich = rich }, ct);
        if (result.Images.Count == 0 && result.BodyJson is null) throw new PageRenderException("لم ينتج عن تصوير الصفحة أي صورة.");
        // مفتاح مستقل عن لقطات «تجهيز الرسالة» حتى لا تُعاد لقطة مجدولة (ببيانات لحظتها) لطلب يدوي لاحق
        var snap = await _snapshots.SaveAsync(d.Id, d.Version, "sched:" + key, d.Kind, owner.Id, result, ct);
        string? open = null;
        if (d.PresentationId is not null && await _presentations.GetAsync(d.PresentationId, ct) is { IsActive: true } pub)
        {
            var orgSlug = pub.OrganizationId is null ? null : (await _organizations.FindByIdAsync(pub.OrganizationId, ct))?.Slug;
            open = BaseUrlOf(s) + pub.PublicPath(orgSlug);
        }
        var model = new EmailModel
        {
            Title = d.Title, Kind = snap.Kind, Lang = snap.Lang, Note = s.Note, Total = snap.Total, Truncated = snap.Truncated, OpenUrl = open, BodyJson = snap.BodyJson,
            Images = snap.Images.Select(i => new EmailImage("", i.Width, i.Height, i.SourceIndex)).ToList(),
        };
        return (model, snap);
    }

    // ---------------- الدورة الخلفية ----------------

    protected override async Task ExecuteAsync(CancellationToken stop)
    {
        if (!_config.GetValue("Email:SchedulerEnabled", true)) return;
        try { await Task.Delay(TimeSpan.FromSeconds(20), stop); } catch (OperationCanceledException) { return; }
        while (!stop.IsCancellationRequested)
        {
            try { await TickAsync(DateTime.UtcNow, stop); }
            catch (OperationCanceledException) when (stop.IsCancellationRequested) { return; }
            catch (Exception ex) { _log.LogWarning(ex, "Email scheduler tick failed"); }
            try { await Task.Delay(TimeSpan.FromSeconds(60), stop); } catch (OperationCanceledException) { return; }
        }
    }

    /// <summary>دورة واحدة: كل جدول مستحق يُحجز (ينتقل موعده للتالي) ثم يُنفَّذ؛ خمس إخفاقات متتالية توقفه.</summary>
    public async Task<int> TickAsync(DateTime nowUtc, CancellationToken ct)
    {
        var ran = 0;
        foreach (var s in await _store.DueAsync(nowUtc, ct))
        {
            if (!await _store.ClaimAsync(s, EmailScheduleMath.Next(s, nowUtc), nowUtc, ct)) continue;
            var (sent, error) = await RunAsync(s, ct);
            var ok = sent > 0;
            var disable = !ok && s.FailCount + 1 >= 5;
            await _store.SetResultAsync(s.Id, ok, disable ? (error + " — أُوقف الجدول بعد خمس محاولات فاشلة.") : error, sent, disable, ct);
            ran++;
        }
        return ran;
    }

    /// <summary>«أرسل الآن» لجدول محفوظ: تنفيذ فوري يُسجَّل في نتيجته ولا يغيّر موعده.</summary>
    public async Task<(int Sent, string? Error)> RunNowAsync(EmailSchedule s, CancellationToken ct)
    {
        var (sent, error) = await RunAsync(s, ct);
        await _store.SetResultAsync(s.Id, sent > 0, error, sent, false, ct);
        return (sent, error);
    }
}
