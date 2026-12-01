using ChatToDashboard.Api.Presentations;
using ChatToDashboard.Api.Users;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

// تطبيق Microsoft Teams: حالة الجاهزية وتنزيل حزمة التطبيق (zip) المرتبطة بعنوان المنصة العام.
[ApiController]
[Route("api/teams")]
[Authorize]
public class TeamsController : ControllerBase
{
    private readonly IConfiguration _config;
    private readonly IWebHostEnvironment _env;

    public TeamsController(IConfiguration config, IWebHostEnvironment env) { _config = config; _env = env; }

    /// <summary>عنوان المنصة العام: <c>Rendering:PublicBaseUrl</c> إن ضُبط، وإلا عنوان الطلب الحالي.</summary>
    private Uri? PublicBase()
    {
        var configured = _config["Rendering:PublicBaseUrl"]?.Trim();
        var raw = string.IsNullOrEmpty(configured) ? $"{Request.Scheme}://{Request.Host}" : configured;
        return Uri.TryCreate(raw, UriKind.Absolute, out var uri) ? uri : null;
    }

    [HttpGet("status")]
    public IActionResult Status()
    {
        var uri = PublicBase(); var problem = TeamsAppPackage.Problem(uri);
        return Ok(new
        {
            ready = problem is null, problem, publicUrl = uri is null ? null : TeamsAppPackage.Origin(uri),
            canDownload = User.IsInRole(UserRoles.Admin), appId = problem is null ? TeamsAppPackage.AppId(uri!).ToString() : null,
        });
    }

    [HttpGet("app-package")]
    [Authorize(Roles = UserRoles.Admin)]
    public IActionResult Package()
    {
        var uri = PublicBase();
        if (TeamsAppPackage.Problem(uri) is { } problem) return BadRequest(new { error = problem });
        var dir = Path.Combine(_env.WebRootPath ?? "wwwroot", "teams");
        var color = System.IO.File.ReadAllBytes(Path.Combine(dir, "color.png"));
        var outline = System.IO.File.ReadAllBytes(Path.Combine(dir, "outline.png"));
        return File(TeamsAppPackage.Build(uri!, color, outline), "application/zip", "jeem-teams-app.zip");
    }
}
