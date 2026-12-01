using ChatToDashboard.Api.Email;
using ChatToDashboard.Api.Users;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

/// <summary>واجهات «إرسال المنصة» المشتركة بين التصميم ورابط اللوحة: الحالة والجداول والإرسال الآن. المتحكم يتحقق من
/// صلاحية المستخدم على الهدف ثم يفوّض هنا.</summary>
internal static class EmailSendEndpoints
{
    private static IActionResult Fail(EmailSendException ex) => new ObjectResult(new { error = ex.Message }) { StatusCode = ex.Status };

    public static async Task<IActionResult> StatusAsync(EmailScheduleService svc, AppUser user, string kind, string id, CancellationToken ct) =>
        new OkObjectResult(await svc.StatusAsync(user, kind, id, ct));

    public static async Task<IActionResult> CreateAsync(EmailScheduleService svc, AppUser user, string kind, string id, string title, string baseUrl, EmailScheduleRequest? r, CancellationToken ct)
    {
        try { return new OkObjectResult(svc.Dto(await svc.CreateAsync(user, kind, id, title, baseUrl, r ?? new(), ct))); }
        catch (EmailSendException ex) { return Fail(ex); }
    }

    public static async Task<IActionResult> UpdateAsync(EmailScheduleService svc, AppUser user, string kind, string id, string scheduleId, string baseUrl, EmailScheduleRequest? r, CancellationToken ct)
    {
        try { return new OkObjectResult(svc.Dto(await svc.UpdateAsync(await svc.OwnAsync(user, scheduleId, kind, id, ct), r ?? new(), baseUrl, ct))); }
        catch (EmailSendException ex) { return Fail(ex); }
    }

    public static async Task<IActionResult> DeleteAsync(EmailScheduleService svc, AppUser user, string kind, string id, string scheduleId, CancellationToken ct)
    {
        try { await svc.DeleteAsync(await svc.OwnAsync(user, scheduleId, kind, id, ct), ct); return new NoContentResult(); }
        catch (EmailSendException ex) { return Fail(ex); }
    }

    public static async Task<IActionResult> RunAsync(EmailScheduleService svc, AppUser user, string kind, string id, string scheduleId, CancellationToken ct)
    {
        try
        {
            var s = await svc.OwnAsync(user, scheduleId, kind, id, ct);
            var (sent, error) = await svc.RunNowAsync(s, ct);
            return sent > 0 ? new OkObjectResult(new { sent, warning = error }) : new ObjectResult(new { error }) { StatusCode = 502 };
        }
        catch (EmailSendException ex) { return Fail(ex); }
    }

    public static async Task<IActionResult> SendAsync(EmailScheduleService svc, AppUser user, string kind, string id, string baseUrl, EmailScheduleRequest? r, CancellationToken ct)
    {
        try
        {
            var (sent, error) = await svc.SendNowAsync(user, kind, id, baseUrl, r ?? new(), ct);
            return sent > 0 ? new OkObjectResult(new { sent, warning = error }) : new ObjectResult(new { error }) { StatusCode = 502 };
        }
        catch (EmailSendException ex) { return Fail(ex); }
    }
}
