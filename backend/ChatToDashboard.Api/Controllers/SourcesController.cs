using ChatToDashboard.Api.Integrations;
using ChatToDashboard.Api.Repository;
using ChatToDashboard.Api.Sources;
using ChatToDashboard.Api.Users;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

[ApiController]
[Route("api/sources")]
public class SourcesController : ControllerBase
{
    private readonly RepositoryStore _store;
    private readonly PermissionsService _permissions;
    private readonly IntegrationStore _integrations;
    private readonly ChatToDashboard.Api.Semantics.ColumnSemanticsService _semantics;

    public SourcesController(
        RepositoryStore store,
        PermissionsService permissions, IntegrationStore integrations, ChatToDashboard.Api.Semantics.ColumnSemanticsService semantics)
    {
        _semantics = semantics;
        _store = store;
        _permissions = permissions;
        _integrations = integrations;
    }

    /// <summary>
    /// The source list the header dropdown is built from. Filtered to what the signed-in
    /// user is actually permitted to see (admins see everything) — so a system or file
    /// someone has no access to doesn't even appear as an option. Each repository file is
    /// its own independent source here, at the same level as a system — not grouped by
    /// category.
    /// </summary>
    [HttpGet]
    public async Task<IActionResult> Get(CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var allowed = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        var isAdmin = user.Role == UserRoles.Admin;

        var repoFiles = await _store.ListAsync(allowed.EntityId, ct);
        // allowed.AllowsFile is now always true (file access is never set per-user anymore —
        // see UsersController), so the actual gate for a non-Admin is the same creator/
        // explicitly-granted rule RepositoryController.Files applies to the file list itself.
        var files = repoFiles.Where(f => allowed.AllowsFile(f.Id) && (isAdmin
                || string.IsNullOrWhiteSpace(f.CreatedByUserId)
                || string.Equals(f.CreatedByUserId, user.Id, StringComparison.OrdinalIgnoreCase)
                || f.PermittedUserIds.Contains(user.Id, StringComparer.OrdinalIgnoreCase)))
            .Select(f => new { id = f.Id, name = f.DisplayName, category = f.Category })
            .ToList();

        // External integrations, offered as data sources exactly like a configured system —
        // an integration id is just another entry in the same "systems" toggle list the
        // frontend already sends per chat request (see SourceSelection/AnalyticsTools.
        // DescribeSourcesAsync). Only one whose client schema has actually been discovered is
        // worth offering — an integration still being set up has nothing to build on yet.
        var allIntegrations = await _integrations.ListAsync(allowed.EntityId, ct);
        var integrations = allIntegrations
            .Where(i => allowed.AllowsSystem(i.Id) && !string.IsNullOrWhiteSpace(i.ClientSchemaDescription))
            .Select(i => new { id = i.Id, name = i.Name, connected = true, kind = "integration" })
            .ToList();

        return Ok(new
        {
            // أنظمة المنصّة أُزيلت (أنظمة المنظمة تظهر ملفاتٍ)؛ الحقل باقٍ فارغًا لأن الواجهة تدمج معه التكاملات.
            systems = Array.Empty<object>(),
            files,
            integrations,
            tableLabels = BuildTableLabels(repoFiles, allowed),
        });
    }

    /// <summary>
    /// Staging-table name -> a friendly Arabic label ("اسم النظام" for a system-backed table,
    /// "اسم الملف (تصنيف الملف)" for a file-repository one) — lets the dashboard header show
    /// which real-world sources a set of widgets depends on (see index.html's
    /// computeDashboardSources) without the frontend ever needing to know a raw table name.
    /// Filtered to the same files the rest of this response already allows, for the same
    /// reason: a file the user has no access to shouldn't even be named to them.
    /// </summary>
    private IReadOnlyDictionary<string, string> BuildTableLabels(
        IReadOnlyList<RepositoryFile> repoFiles, SourceSelection allowed)
    {
        var labels = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        foreach (var f in repoFiles)
        {
            if (string.IsNullOrWhiteSpace(f.TableName) || !allowed.AllowsFile(f.Id)) continue;
            labels[f.TableName!] = $"{f.DisplayName} (تصنيف {f.Category})";
        }
        return labels;
    }
}
