using ChatToDashboard.Api.Data;
using ChatToDashboard.Api.Users;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

// عرض تشغيلي لجداول المخطط المشترك — للمسؤول فقط.
[ApiController]
[Route("api/data")]
[Authorize(Roles = UserRoles.Admin)]
public class DataController : ControllerBase
{
    private readonly DataStore _db;

    public DataController(DataStore db) { _db = db; }

    /// <summary>Returns the tables currently loaded in the shared schema — an admin-only
    /// operational view, deliberately not scoped to any one project (deployment-wide reference
    /// data such as external systems' tables, not any project's own).</summary>
    [HttpGet("tables")]
    public async Task<IActionResult> Tables(CancellationToken ct)
    {
        var schema = await _db.GetSchemaAsync(null, ct);
        return Ok(schema);
    }
}
