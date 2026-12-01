using System.Net;
using System.Net.Sockets;
using ChatToDashboard.Api.ExternalSystems;
using ChatToDashboard.Api.Rendering;
using MailKit.Net.Smtp;
using MailKit.Security;
using MimeKit;

namespace ChatToDashboard.Api.Email;

/// <summary>إعدادات بريد منظمة (من نظام «بريد المنصة» في الأنظمة الخارجية).</summary>
public sealed record MailSettings(string Host, int Port, string Security, string? Username, string? Password, string FromAddress, string? FromName)
{
    public static MailSettings From(IReadOnlyDictionary<string, string> v)
    {
        string G(string k) => v.TryGetValue(k, out var x) ? (x ?? "").Trim() : "";
        var port = int.TryParse(G("port"), out var p) && p is > 0 and < 65536 ? p : 587;
        var sec = G("security").ToLowerInvariant();
        if (sec is not ("ssl" or "none" or "starttls")) sec = port == 465 ? "ssl" : "starttls";
        return new MailSettings(G("host"), port, sec, G("username") is { Length: > 0 } u ? u : null, G("password") is { Length: > 0 } pw ? pw : null, G("from_address"), G("from_name") is { Length: > 0 } n ? n : null);
    }
}

public sealed record MailResult(bool Ok, string? Error = null, string? Message = null);

/// <summary>يرسل البريد عبر SMTP المنظمة (MailKit). الاتصال بمقبس نفتحه نحن بعد التحقق أن عنوان الخادم عام (ما لم يُسمح
/// بالشبكة الخاصة بـ<c>ExternalSystems:AllowPrivateNetwork</c>) — المنصة عامة وعنوان الخادم يكتبه مسؤول منظمة.</summary>
public sealed class MailSender
{
    private readonly OrgSystemStore _systems;
    private readonly IConfiguration _config;
    private readonly ILogger<MailSender> _log;

    public MailSender(OrgSystemStore systems, IConfiguration config, ILogger<MailSender> log) { _systems = systems; _config = config; _log = log; }

    /// <summary>إعدادات بريد المنظمة: أول نظام «بريد المنصة» مفعّل تُقرأ أسراره. null = غير مضبوط.</summary>
    public async Task<MailSettings?> SettingsAsync(string? organizationId, CancellationToken ct)
    {
        if (string.IsNullOrEmpty(organizationId)) return null;
        foreach (var s in await _systems.ListAsync(organizationId, ct))
        {
            if (!s.Enabled || !string.Equals(s.Kind, SystemCatalog.MailKind, StringComparison.OrdinalIgnoreCase)) continue;
            var values = _systems.AllValues(s);
            if (values is null) continue;
            var m = MailSettings.From(values);
            if (m.Host.Length > 0 && IsAddress(m.FromAddress)) return m;
        }
        return null;
    }

    public static bool IsAddress(string? a) => !string.IsNullOrWhiteSpace(a) && a.Length <= 254 && MailboxAddress.TryParse(a.Trim(), out var m) && m.Address.Contains('@') && m.Address.IndexOf('@') < m.Address.LastIndexOf('.') && !a.Any(char.IsControl);

    /// <summary>ينظّف قائمة مستلمين (فواصل/أسطر/فواصل منقوطة): العناوين الصالحة بلا تكرار، وغير الصالح يُعاد في <paramref name="invalid"/>.</summary>
    public static List<string> ParseRecipients(IEnumerable<string>? raw, out List<string> invalid)
    {
        var ok = new List<string>(); invalid = new List<string>();
        foreach (var part in (raw ?? Array.Empty<string>()).SelectMany(x => (x ?? "").Split(new[] { ',', ';', '\n', '\r', ' ', '\t', '،', '؛' }, StringSplitOptions.RemoveEmptyEntries)))
        {
            var a = part.Trim().Trim('<', '>');
            if (IsAddress(a)) { if (!ok.Contains(a, StringComparer.OrdinalIgnoreCase)) ok.Add(a); }
            else if (a.Length > 0) invalid.Add(a.Length > 60 ? a[..60] : a);
        }
        return ok;
    }

    private async Task<SmtpClient> ConnectAsync(MailSettings m, CancellationToken ct)
    {
        var allowPrivate = _config.GetValue("ExternalSystems:AllowPrivateNetwork", false);
        var addresses = IPAddress.TryParse(m.Host, out var literal) ? new[] { literal } : await Dns.GetHostAddressesAsync(m.Host, ct);
        var ok = addresses.Where(a => allowPrivate || RenderNetworkPolicy.IsPublic(a)).ToArray();
        if (ok.Length == 0) throw new InvalidOperationException("عنوان خادم البريد غير مسموح (عنوان داخلي أو لا يُحل).");
        var socket = new Socket(SocketType.Stream, ProtocolType.Tcp) { NoDelay = true };
        var client = new SmtpClient { Timeout = 30000 };
        try
        {
            using var limit = CancellationTokenSource.CreateLinkedTokenSource(ct); limit.CancelAfter(TimeSpan.FromSeconds(15));
            await socket.ConnectAsync(ok, m.Port, limit.Token);
            var options = m.Security switch { "ssl" => SecureSocketOptions.SslOnConnect, "none" => SecureSocketOptions.None, _ => SecureSocketOptions.StartTls };
            await client.ConnectAsync(socket, m.Host, m.Port, options, ct);
            if (!string.IsNullOrEmpty(m.Username)) await client.AuthenticateAsync(m.Username, m.Password ?? "", ct);
            return client;
        }
        catch { client.Dispose(); socket.Dispose(); throw; }
    }

    /// <summary>رسالة خطأ تصلح للعرض (بلا أسرار).</summary>
    public static string Explain(Exception ex) => ex switch
    {
        AuthenticationException => "رفض خادم البريد اسم المستخدم أو كلمة المرور.",
        SslHandshakeException => "تعذّر الاتصال الآمن بخادم البريد — راجع المنفذ ونوع التشفير (587 مع starttls، 465 مع ssl).",
        SmtpCommandException s => "رفض خادم البريد الإرسال: " + Short(s.Message),
        SmtpProtocolException => "رد غير متوقع من خادم البريد — راجع المنفذ ونوع التشفير.",
        SocketException or OperationCanceledException or TimeoutException => "تعذّر الوصول إلى خادم البريد — راجع العنوان والمنفذ.",
        InvalidOperationException i => i.Message,
        _ => "تعذّر الإرسال: " + Short(ex.Message),
    };
    private static string Short(string s) => s.Length > 200 ? s[..200] : s;

    public async Task<MailResult> TestAsync(MailSettings m, string? testTo, CancellationToken ct)
    {
        if (!IsAddress(m.FromAddress)) return new(false, "عنوان المرسل غير صالح.");
        try
        {
            using var client = await ConnectAsync(m, ct);
            if (IsAddress(testTo))
            {
                var msg = new MimeMessage();
                msg.From.Add(new MailboxAddress(m.FromName ?? "", m.FromAddress)); msg.To.Add(MailboxAddress.Parse(testTo!.Trim()));
                msg.Subject = "رسالة تجريبية من «جيم»";
                msg.Body = new TextPart("plain") { Text = "وصول هذه الرسالة يعني أن بريد المنصة مضبوط لمنظمتك." };
                await client.SendAsync(new MailKit.SendRequest(msg), ct);
                await client.DisconnectAsync(true, ct);
                return new(true, null, $"تم الاتصال وأُرسلت رسالة تجريبية إلى {testTo.Trim()}.");
            }
            await client.DisconnectAsync(true, ct);
            return new(true, null, string.IsNullOrEmpty(m.Username) ? "تم الاتصال بخادم البريد." : "تم الاتصال وتسجيل الدخول بنجاح.");
        }
        catch (Exception ex) when (ex is not OperationCanceledException || !ct.IsCancellationRequested) { return new(false, Explain(ex)); }
    }

    /// <summary>يبني رسالة من نموذج البريد بالصور مضمّنة (CID) — فتظهر عند المستلم بلا روابط إلى المنصة.</summary>
    public static MimeMessage Build(MailSettings m, EmailModel model, IReadOnlyList<byte[]> images)
    {
        var msg = new MimeMessage();
        msg.From.Add(new MailboxAddress(m.FromName ?? "", m.FromAddress));
        msg.Subject = model.Title;
        var builder = new BodyBuilder { TextBody = EmailHtmlBuilder.BuildText(model) };
        var ids = new List<string>();
        for (var i = 0; i < images.Count; i++)
        {
            var res = builder.LinkedResources.Add($"image{i + 1}.jpg", images[i], new ContentType("image", "jpeg"));
            res.ContentId = MimeKit.Utils.MimeUtils.GenerateMessageId(); ids.Add(res.ContentId);
        }
        builder.HtmlBody = EmailHtmlBuilder.BuildDocument(model, (_, i) => i < ids.Count ? "cid:" + ids[i] : "");
        msg.Body = builder.ToMessageBody();
        return msg;
    }

    /// <summary>يرسل الرسالة لكل مستلم على حدة (فلا يرى أحدهم عناوين الباقين). يعيد عدد من أُرسل إليهم وأول خطأ.</summary>
    public async Task<(int Sent, string? Error)> SendAsync(MailSettings m, MimeMessage message, IReadOnlyList<string> recipients, CancellationToken ct)
    {
        SmtpClient client;
        try { client = await ConnectAsync(m, ct); }
        catch (Exception ex) when (ex is not OperationCanceledException || !ct.IsCancellationRequested) { return (0, Explain(ex)); }
        using var _ = client;
        var sent = 0; string? error = null;
        foreach (var to in recipients)
        {
            try
            {
                message.To.Clear(); message.To.Add(MailboxAddress.Parse(to));
                message.MessageId = MimeKit.Utils.MimeUtils.GenerateMessageId();
                await client.SendAsync(new MailKit.SendRequest(message), ct); sent++;
            }
            catch (Exception ex) when (ex is not OperationCanceledException || !ct.IsCancellationRequested)
            {
                error ??= $"{to}: {Explain(ex)}";
                _log.LogWarning("Mail to one recipient failed: {Error}", ex.Message);
                if (!client.IsConnected) break;
            }
        }
        try { await client.DisconnectAsync(true, ct); } catch { }
        return (sent, error);
    }
}
