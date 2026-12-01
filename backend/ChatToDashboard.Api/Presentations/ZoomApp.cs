namespace ChatToDashboard.Api.Presentations;

/// <summary>
/// تطبيق Zoom لـ«جيم» (Zoom App يعمل داخل متصفح Zoom المضمَّن أثناء الاجتماع): الصفحة الرئيسية <see cref="HomePath"/> يلصق فيها
/// المقدّم رابط العرض المباشر، ثم يدعو الحاضرين لفتح التطبيق فيتابعون شريحته بالعرض الحقيقي — أو يشارك نافذة التطبيق كمشاركة شاشة.
/// بخلاف Teams لا حزمة تُرفع: التطبيق يُسجَّل يدويًّا مرة واحدة في Zoom Marketplace بالقيم التي يعرضها <c>/api/zoom/status</c>.
/// </summary>
public static class ZoomApp
{
    public const string HomePath = "/zoom/app", RedirectPath = "/zoom/auth", InstalledPath = "/zoom/installed.html";

    /// <summary>واجهات وأحداث Zoom Apps SDK التي يستخدمها التطبيق — تُعلَّم نفسها في Features ← Zoom App SDK عند التسجيل، وتُمرَّر لـ config.</summary>
    public static readonly string[] Capabilities =
    {
        "getRunningContext", "getUserContext", "sendAppInvitationToAllParticipants", "shareApp", "onShareApp", "sendMessage", "onMessage",
    };

    public static readonly string[] Scopes = { "zoomapp:inmeeting" };

    /// <summary>
    /// ترويسات OWASP الأربع التي يشترطها Zoom على رد الصفحة الرئيسية (بدونها لا يعرض التطبيق). سياسة المحتوى تسمح بسكربتات المنصة
    /// وحدها (مكتبة Zoom مضمَّنة في المنصة) وبإطار صفحة العرض من الأصل نفسه.
    /// </summary>
    public static readonly IReadOnlyDictionary<string, string> SecurityHeaders = new Dictionary<string, string>
    {
        ["Strict-Transport-Security"] = "max-age=31536000",
        ["X-Content-Type-Options"] = "nosniff",
        ["Referrer-Policy"] = "strict-origin-when-cross-origin",
        ["Content-Security-Policy"] =
            "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; " +
            "frame-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'",
    };

    public static bool IsZoomPath(string? path) =>
        path is not null && (path.Equals("/zoom", StringComparison.OrdinalIgnoreCase) || path.StartsWith("/zoom/", StringComparison.OrdinalIgnoreCase));
}
