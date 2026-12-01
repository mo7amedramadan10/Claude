using System.IO.Compression;
using System.Security.Cryptography;
using System.Text;
using System.Text.Json;

namespace ChatToDashboard.Api.Presentations;

/// <summary>
/// حزمة تطبيق Microsoft Teams لـ«جيم» (ملف zip: manifest.json + أيقونتان) تُرفع في Teams فيظهر «جيم» ضمن تطبيقات الاجتماع:
/// لوحة جانبية (<c>/teams/panel.html</c>) يلصق فيها المقدّم رابط العرض المباشر، ثم «اعرض للجميع» يضع العرض على منصة الاجتماع
/// (share to stage) فيراه الحاضرون ويتبع شريحة المقدّم — بلا مشاركة الشاشة. الحزمة مرتبطة بعنوان المنصة العام (HTTPS).
/// </summary>
public static class TeamsAppPackage
{
    public const string ManifestVersion = "1.17";

    /// <summary>هل يصلح العنوان لتطبيق Teams؟ يلزم HTTPS واسم نطاق عام (لا localhost ولا عنوان IP). null = صالح، وإلا السبب.</summary>
    public static string? Problem(Uri? baseUri)
    {
        if (baseUri is null) return "تعذّر تحديد عنوان المنصة العام.";
        if (baseUri.Scheme != Uri.UriSchemeHttps) return "تطبيق Teams يتطلب أن تعمل المنصة على HTTPS بعنوان عام.";
        if (baseUri.HostNameType != UriHostNameType.Dns || baseUri.IsLoopback || !baseUri.Host.Contains('.'))
            return "تطبيق Teams يتطلب اسم نطاق عامًّا للمنصة (لا localhost ولا عنوان IP).";
        return null;
    }

    /// <summary>معرّف التطبيق: ثابت لكل عنوان منصة (فإعادة تنزيل الحزمة تحدّث التطبيق نفسه)، ومختلف بين منصتين.</summary>
    public static Guid AppId(Uri baseUri)
    {
        var hash = SHA256.HashData(Encoding.UTF8.GetBytes("jeem-teams-app|" + baseUri.Authority.ToLowerInvariant()));
        var bytes = hash.AsSpan(0, 16).ToArray();
        bytes[7] = (byte)((bytes[7] & 0x0F) | 0x40);   // شكل GUID الإصدار 4
        bytes[8] = (byte)((bytes[8] & 0x3F) | 0x80);
        return new Guid(bytes);
    }

    public static string Origin(Uri baseUri) => baseUri.GetLeftPart(UriPartial.Authority);

    public static string Manifest(Uri baseUri, string version = "1.0.0")
    {
        var origin = Origin(baseUri);
        var manifest = new Dictionary<string, object?>
        {
            ["$schema"] = $"https://developer.microsoft.com/json-schemas/teams/v{ManifestVersion}/MicrosoftTeams.schema.json",
            ["manifestVersion"] = ManifestVersion,
            ["version"] = version,
            ["id"] = AppId(baseUri).ToString(),
            ["developer"] = new Dictionary<string, object?>
            {
                ["name"] = "Jeem", ["websiteUrl"] = origin + "/home", ["privacyUrl"] = origin + "/home", ["termsOfUseUrl"] = origin + "/home",
            },
            ["name"] = new Dictionary<string, object?> { ["short"] = "جيم", ["full"] = "جيم — العرض المباشر في الاجتماع" },
            ["description"] = new Dictionary<string, object?>
            {
                ["short"] = "اعرض عروض جيم في الاجتماع بلا مشاركة الشاشة.",
                ["full"] = "يعرض عرضًا منشورًا من منصة جيم على منصة الاجتماع بجودته الكاملة: المقدّم يتنقّل بين الشرائح من اللوحة الجانبية والحاضرون يرون شريحته لحظيًّا، بلا مشاركة الشاشة. ابدأ «عرض مباشر» من صفحة العرض في جيم، ثم الصق الرابط في لوحة التطبيق داخل الاجتماع.",
            },
            ["icons"] = new Dictionary<string, object?> { ["color"] = "color.png", ["outline"] = "outline.png" },
            ["accentColor"] = "#0F6DA6",
            ["configurableTabs"] = new object[]
            {
                new Dictionary<string, object?>
                {
                    ["configurationUrl"] = origin + "/teams/config.html",
                    ["canUpdateConfiguration"] = true,
                    ["scopes"] = new[] { "groupChat" },
                    ["context"] = new[] { "meetingSidePanel", "meetingStage", "meetingChatTab", "meetingDetailsTab" },
                },
            },
            ["permissions"] = Array.Empty<string>(),
            ["validDomains"] = new[] { baseUri.Host },
            // إذن وضع محتوى التطبيق على منصة الاجتماع (share to stage)
            ["authorization"] = new Dictionary<string, object?>
            {
                ["permissions"] = new Dictionary<string, object?>
                {
                    ["resourceSpecific"] = new object[] { new Dictionary<string, object?> { ["name"] = "MeetingStage.Write.Chat", ["type"] = "Delegated" } },
                },
            },
            ["meetingExtensionDefinition"] = new Dictionary<string, object?> { ["supportsAnonymousGuestUsers"] = true },
        };
        return JsonSerializer.Serialize(manifest, new JsonSerializerOptions { WriteIndented = true, Encoder = System.Text.Encodings.Web.JavaScriptEncoder.UnsafeRelaxedJsonEscaping });
    }

    /// <summary>ملف الحزمة: manifest.json والأيقونتان في جذر الـ zip (شرط Teams).</summary>
    public static byte[] Build(Uri baseUri, byte[] colorIcon, byte[] outlineIcon)
    {
        using var ms = new MemoryStream();
        using (var zip = new ZipArchive(ms, ZipArchiveMode.Create, leaveOpen: true))
        {
            void Add(string name, byte[] bytes) { using var e = zip.CreateEntry(name, CompressionLevel.Optimal).Open(); e.Write(bytes); }
            Add("manifest.json", new UTF8Encoding(false).GetBytes(Manifest(baseUri)));
            Add("color.png", colorIcon);
            Add("outline.png", outlineIcon);
        }
        return ms.ToArray();
    }
}
