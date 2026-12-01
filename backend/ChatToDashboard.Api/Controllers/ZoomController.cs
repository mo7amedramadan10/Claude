using System.Net.Http.Headers;
using System.Text;
using System.Text.Json;
using ChatToDashboard.Api.Presentations;
using ChatToDashboard.Api.Users;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

// تطبيق Zoom: قيم التسجيل في Zoom Marketplace وحالة الجاهزية، ومسار إعادة التوجيه بعد أن يضيف المستخدم التطبيق في Zoom.
[ApiController]
public class ZoomController : ControllerBase
{
    private readonly IConfiguration _config;
    private readonly IHttpClientFactory _http;
    private readonly ILogger<ZoomController> _log;

    public ZoomController(IConfiguration config, IHttpClientFactory http, ILogger<ZoomController> log) { _config = config; _http = http; _log = log; }

    private Uri? PublicBase()
    {
        var configured = _config["Rendering:PublicBaseUrl"]?.Trim();
        var raw = string.IsNullOrEmpty(configured) ? $"{Request.Scheme}://{Request.Host}" : configured;
        return Uri.TryCreate(raw, UriKind.Absolute, out var uri) ? uri : null;
    }

    private (string? Id, string? Secret) Credentials() => (_config["Zoom:ClientId"]?.Trim(), _config["Zoom:ClientSecret"]?.Trim());

    /// <summary>الجاهزية وقيم التسجيل (للمسؤول) ورابط إضافة التطبيق (<c>Zoom:InstallUrl</c>، يُضبط بعد التسجيل). لا يعيد أي سر.</summary>
    [HttpGet("api/zoom/status")]
    [Authorize]
    public IActionResult Status()
    {
        var uri = PublicBase(); var problem = TeamsAppPackage.Problem(uri)?.Replace("Teams", "Zoom");
        var origin = uri is null ? null : TeamsAppPackage.Origin(uri);
        var (id, secret) = Credentials();
        var admin = User.IsInRole(UserRoles.Admin);
        var installUrl = _config["Zoom:InstallUrl"]?.Trim();
        return Ok(new
        {
            ready = problem is null, problem, publicUrl = origin,
            installUrl = string.IsNullOrEmpty(installUrl) ? null : installUrl,
            oauthConfigured = !string.IsNullOrEmpty(id) && !string.IsNullOrEmpty(secret),
            setup = !admin || origin is null ? null : new
            {
                homeUrl = origin + ZoomApp.HomePath, redirectUrl = origin + ZoomApp.RedirectPath, domain = uri!.Host,
                capabilities = ZoomApp.Capabilities, scopes = ZoomApp.Scopes,
            },
        });
    }

    /// <summary>
    /// عنوان إعادة التوجيه (OAuth Redirect URL): Zoom يعيد المستخدم إليه بعد الموافقة على إضافة التطبيق. إن ضُبط معرّف التطبيق وسرّه
    /// نبادل الرمز ونطلب رابطًا يفتح التطبيق داخل Zoom مباشرة؛ وأي تعذّر (أو بلا ضبط) ينتهي بصفحة «تمت الإضافة». لا نحتفظ بأي رمز وصول:
    /// التطبيق لا ينادي واجهات Zoom باسم المستخدم.
    /// </summary>
    [HttpGet("zoom/auth")]
    [AllowAnonymous]
    public async Task<IActionResult> Auth([FromQuery] string? code, CancellationToken ct)
    {
        var (id, secret) = Credentials(); var uri = PublicBase();
        if (!string.IsNullOrEmpty(code) && code.Length <= 512 && !string.IsNullOrEmpty(id) && !string.IsNullOrEmpty(secret) && uri is not null)
        {
            try
            {
                var client = _http.CreateClient(); client.Timeout = TimeSpan.FromSeconds(15);
                using var tokenReq = new HttpRequestMessage(HttpMethod.Post, "https://zoom.us/oauth/token")
                {
                    Content = new FormUrlEncodedContent(new Dictionary<string, string>
                    {
                        ["grant_type"] = "authorization_code", ["code"] = code,
                        ["redirect_uri"] = TeamsAppPackage.Origin(uri) + ZoomApp.RedirectPath,
                    }),
                };
                tokenReq.Headers.Authorization = new AuthenticationHeaderValue("Basic", Convert.ToBase64String(Encoding.ASCII.GetBytes($"{id}:{secret}")));
                using var tokenRes = await client.SendAsync(tokenReq, ct);
                if (tokenRes.IsSuccessStatusCode)
                {
                    using var tokenDoc = JsonDocument.Parse(await tokenRes.Content.ReadAsStringAsync(ct));
                    var access = tokenDoc.RootElement.TryGetProperty("access_token", out var at) ? at.GetString() : null;
                    if (!string.IsNullOrEmpty(access))
                    {
                        using var linkReq = new HttpRequestMessage(HttpMethod.Post, "https://api.zoom.us/v2/zoomapp/deeplink")
                        {
                            Content = new StringContent(JsonSerializer.Serialize(new
                            {
                                action = JsonSerializer.Serialize(new { url = "/", role_name = "Owner", verified = 1, role_id = 0 }),
                            }), Encoding.UTF8, "application/json"),
                        };
                        linkReq.Headers.Authorization = new AuthenticationHeaderValue("Bearer", access);
                        using var linkRes = await client.SendAsync(linkReq, ct);
                        if (linkRes.IsSuccessStatusCode)
                        {
                            using var linkDoc = JsonDocument.Parse(await linkRes.Content.ReadAsStringAsync(ct));
                            var deeplink = linkDoc.RootElement.TryGetProperty("deeplink", out var dl) ? dl.GetString() : null;
                            // لا نحوّل إلا إلى Zoom نفسه
                            if (Uri.TryCreate(deeplink, UriKind.Absolute, out var target) && target.Scheme == Uri.UriSchemeHttps &&
                                (target.Host.Equals("zoom.us", StringComparison.OrdinalIgnoreCase) || target.Host.EndsWith(".zoom.us", StringComparison.OrdinalIgnoreCase)))
                                return Redirect(target.ToString());
                        }
                    }
                }
                else _log.LogWarning("Zoom OAuth token exchange failed with status {Status}", (int)tokenRes.StatusCode);
            }
            catch (Exception ex) when (ex is HttpRequestException or TaskCanceledException or JsonException)
            {
                _log.LogWarning("Zoom OAuth redirect could not complete: {Message}", ex.Message);
            }
        }
        return Redirect(ZoomApp.InstalledPath);
    }
}
