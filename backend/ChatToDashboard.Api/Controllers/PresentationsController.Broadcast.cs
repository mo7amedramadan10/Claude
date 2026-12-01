using ChatToDashboard.Api.Presentations;
using ChatToDashboard.Api.Users;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

public class BroadcastStartRequest { public string? Audience { get; set; } }
public class BroadcastStateRequest { public int Index { get; set; } public int Total { get; set; } }

// «العرض المباشر» لعرض منشور: المقدّم (صاحبه أو المسؤول) يبدأ جلسة برمز، ومن يفتح الرابط بالرمز يتابع شريحته لحظيًّا (SSE).
public partial class PresentationsController
{
    private PresentationBroadcastHub Hub => HttpContext.RequestServices.GetRequiredService<PresentationBroadcastHub>();
    private Task<Presentation?> ById(string id, CancellationToken ct) => _store.GetAsync(id, ct);

    private static bool CanPresent(AppUser? user, Presentation p) =>
        user is not null && string.Equals(user.OrganizationId, p.OrganizationId, StringComparison.Ordinal) && CanManage(user, p);

    public const string PresentKeyHeader = "X-Jeem-Present-Key";
    private bool HasPresenterKey(BroadcastSession s) => PresentationBroadcastHub.KeyMatches(s, Request.Headers[PresentKeyHeader].ToString());

    private static bool IsPresenter(AppUser? user, BroadcastSession s, Presentation p) =>
        user is not null && (string.Equals(user.Id, s.PresenterUserId, StringComparison.Ordinal) || CanPresent(user, p));

    [HttpPost("{id}/present")]
    public Task<IActionResult> BroadcastStart(string id, [FromBody] BroadcastStartRequest? request, CancellationToken ct) => BroadcastStartCore(ById(id, ct), request, ct);
    [HttpPost("by/{org}/{slug}/present")]
    public Task<IActionResult> BroadcastStartBySlug(string org, string slug, [FromBody] BroadcastStartRequest? request, CancellationToken ct) => BroadcastStartCore(FindBySlugAsync(org, slug, ct), request, ct);

    private async Task<IActionResult> BroadcastStartCore(Task<Presentation?> find, BroadcastStartRequest? request, CancellationToken ct)
    {
        var p = await find;
        if (p is null || !p.IsActive) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        if (!CanPresent(user, p)) return StatusCode(403, new { error = "العرض المباشر لصاحب العرض أو مسؤول المنظمة." });
        var s = Hub.Start(p, user.Id, string.IsNullOrWhiteSpace(user.DisplayName) ? user.Username : user.DisplayName, request?.Audience);
        return Ok(new { code = s.Code, audience = s.Audience, presenterKey = s.PresenterKey });
    }

    [HttpGet("{id}/present/{code}")]
    [AllowAnonymous]
    public Task<IActionResult> BroadcastInfo(string id, string code, CancellationToken ct) => BroadcastInfoCore(ById(id, ct), code, ct);
    [HttpGet("by/{org}/{slug}/present/{code}")]
    [AllowAnonymous]
    public Task<IActionResult> BroadcastInfoBySlug(string org, string slug, string code, CancellationToken ct) => BroadcastInfoCore(FindBySlugAsync(org, slug, ct), code, ct);

    private async Task<IActionResult> BroadcastInfoCore(Task<Presentation?> find, string code, CancellationToken ct)
    {
        var p = await find;
        if (p is null || !p.IsActive) return NotFound(new { error = "الرابط غير موجود أو غير نشط." });
        var s = Hub.Find(p.Id, code);
        if (s is null) return Ok(new { active = false });
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        var block = PresentationBroadcastHub.FollowBlock(s, user?.OrganizationId, user is not null);
        var presenting = HasPresenterKey(s) || IsPresenter(user, s, p);
        return Ok(new
        {
            active = true, presenting, presenterKey = presenting ? s.PresenterKey : null, presenterName = s.PresenterName, audience = s.Audience,
            canFollow = block is null, block, index = s.Index, total = s.Total, viewers = s.Viewers, full = s.Viewers >= Hub.MaxViewers,
        });
    }

    [HttpPost("{id}/present/{code}/state")]
    [AllowAnonymous]
    public Task<IActionResult> BroadcastState(string id, string code, [FromBody] BroadcastStateRequest request, CancellationToken ct) => BroadcastStateCore(ById(id, ct), code, request, ct);
    [HttpPost("by/{org}/{slug}/present/{code}/state")]
    [AllowAnonymous]
    public Task<IActionResult> BroadcastStateBySlug(string org, string slug, string code, [FromBody] BroadcastStateRequest request, CancellationToken ct) => BroadcastStateCore(FindBySlugAsync(org, slug, ct), code, request, ct);

    private async Task<(Presentation? P, BroadcastSession? S, IActionResult? Fail)> PresenterAsync(Task<Presentation?> find, string code, CancellationToken ct)
    {
        var p = await find;
        if (p is null || !p.IsActive) return (null, null, NotFound(new { error = "الرابط غير موجود أو غير نشط." }));
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        var s = Hub.Find(p.Id, code);
        // بمفتاح المقدّم (لوحة Teams الجانبية بلا كوكي) أو بحساب المقدّم. بلا أيٍّ منهما لا يُكشف هل الجلسة قائمة.
        if (s is not null && HasPresenterKey(s)) return (p, s, null);
        if (user is null) return (p, null, Unauthorized());
        if (s is null) return (p, null, StatusCode(410, new { error = "انتهى العرض المباشر.", code = "ended" }));
        if (!IsPresenter(user, s, p)) return (p, s, StatusCode(403, new { error = "التحكم في العرض المباشر لمقدّمه." }));
        return (p, s, null);
    }

    private async Task<IActionResult> BroadcastStateCore(Task<Presentation?> find, string code, BroadcastStateRequest request, CancellationToken ct)
    {
        var (_, s, fail) = await PresenterAsync(find, code, ct); if (fail is not null) return fail;
        Hub.SetState(s!, request.Index, request.Total);
        return Ok(new { index = s!.Index, total = s.Total, viewers = s.Viewers });
    }

    [HttpDelete("{id}/present/{code}")]
    [AllowAnonymous]
    public Task<IActionResult> BroadcastEnd(string id, string code, CancellationToken ct) => BroadcastEndCore(ById(id, ct), code, ct);
    [HttpDelete("by/{org}/{slug}/present/{code}")]
    [AllowAnonymous]
    public Task<IActionResult> BroadcastEndBySlug(string org, string slug, string code, CancellationToken ct) => BroadcastEndCore(FindBySlugAsync(org, slug, ct), code, ct);

    private async Task<IActionResult> BroadcastEndCore(Task<Presentation?> find, string code, CancellationToken ct)
    {
        var (_, s, fail) = await PresenterAsync(find, code, ct);
        if (fail is not null) return fail is ObjectResult { StatusCode: 410 } ? NoContent() : fail;
        Hub.End(s!);
        return NoContent();
    }

    /// <summary>قناة المتابع (Server-Sent Events): الحالة الحالية فورًا، ثم كل تغيير شريحة، وعدد المتابعين، و«end» عند الإنهاء.</summary>
    [HttpGet("{id}/present/{code}/events")]
    [AllowAnonymous]
    public Task BroadcastEvents(string id, string code, CancellationToken ct) => BroadcastEventsCore(ById(id, ct), code, ct);
    [HttpGet("by/{org}/{slug}/present/{code}/events")]
    [AllowAnonymous]
    public Task BroadcastEventsBySlug(string org, string slug, string code, CancellationToken ct) => BroadcastEventsCore(FindBySlugAsync(org, slug, ct), code, ct);

    private async Task BroadcastEventsCore(Task<Presentation?> find, string code, CancellationToken ct)
    {
        var p = await find;
        var s = p is null || !p.IsActive ? null : Hub.Find(p.Id, code);
        if (s is null) { Response.StatusCode = StatusCodes.Status404NotFound; return; }
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (PresentationBroadcastHub.FollowBlock(s, user?.OrganizationId, user is not null) is { } block)
        { Response.StatusCode = block == "sign_in_required" ? StatusCodes.Status401Unauthorized : StatusCodes.Status403Forbidden; return; }
        var sub = Hub.Subscribe(s);
        if (sub is null) { Response.StatusCode = StatusCodes.Status503ServiceUnavailable; return; }
        Response.Headers.ContentType = "text/event-stream; charset=utf-8";
        Response.Headers.CacheControl = "no-cache, no-transform";
        Response.Headers["X-Accel-Buffering"] = "no";
        try
        {
            await Response.WriteAsync("retry: 3000\n\n", ct);
            await Response.Body.FlushAsync(ct);
            var reader = sub.Value.Reader;
            while (!ct.IsCancellationRequested)
            {
                using var tick = CancellationTokenSource.CreateLinkedTokenSource(ct);
                tick.CancelAfter(TimeSpan.FromSeconds(20));
                bool more;
                try { more = await reader.WaitToReadAsync(tick.Token); }
                catch (OperationCanceledException) when (!ct.IsCancellationRequested)
                {
                    // نبضة تُبقي الاتصال حيًّا عبر الوسطاء، وتكشف جلسة انتهت مهلتها بلا إنهاء صريح
                    if (Hub.Find(s.PresentationId, s.Code) is null) { await Response.WriteAsync(PresentationBroadcastHub.Event("end", new { }), ct); break; }
                    await Response.WriteAsync(": ping\n\n", ct); await Response.Body.FlushAsync(ct);
                    continue;
                }
                if (!more) break;
                while (reader.TryRead(out var evt)) await Response.WriteAsync(evt, ct);
                await Response.Body.FlushAsync(ct);
            }
        }
        catch (OperationCanceledException) { }
        catch (IOException) { }
        finally { Hub.Unsubscribe(s, sub.Value.Id); }
    }
}
