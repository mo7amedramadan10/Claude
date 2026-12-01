using ChatToDashboard.Api.Rendering;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

/// <summary>المسار الداخلي الذي يحمّل منه متصفح التصوير الصفحة: بمفتاح مؤقت عشوائي يعيش مدة المهمة فقط، ومن الجهاز نفسه فقط.</summary>
[ApiController]
[Route("api/render")]
[AllowAnonymous]
public class RenderController : ControllerBase
{
    [HttpGet("page/{token}")]
    public IActionResult Page(string token, [FromServices] PageRenderService render)
    {
        var remote = HttpContext.Connection.RemoteIpAddress;
        if (remote is not null && !System.Net.IPAddress.IsLoopback(remote)) return NotFound();
        if (!System.Text.RegularExpressions.Regex.IsMatch(token, "^[0-9a-f]{32}$") || render.PageFor(token) is not { } html) return NotFound();
        Response.Headers["Cache-Control"] = "no-store";
        Response.Headers["X-Content-Type-Options"] = "nosniff";
        Response.Headers["Referrer-Policy"] = "no-referrer";
        return Content(html, "text/html; charset=utf-8");
    }
}
