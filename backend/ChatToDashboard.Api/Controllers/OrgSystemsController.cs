using System.Text.Json;
using ChatToDashboard.Api.Entities;
using ChatToDashboard.Api.ExternalSystems;
using ChatToDashboard.Api.Users;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

public class OrgSystemRequest
{
    public string? Kind { get; set; }
    public string? Name { get; set; }
    /// <summary>قيم الحقول (العادية والسرية). سر فارغ عند التعديل = يبقى المحفوظ.</summary>
    public Dictionary<string, string?>? Values { get; set; }
    public bool? AllEntities { get; set; }
    public List<string>? EntityIds { get; set; }
    public bool? Enabled { get; set; }
    /// <summary>المزامنة التلقائية بالدقائق (0 = موقوفة)؛ من الفترات المسموحة.</summary>
    public int? SyncEveryMinutes { get; set; }
    /// <summary>لاختبار نظام محفوظ بقيم معدَّلة قبل الحفظ.</summary>
    public string? Id { get; set; }
}

public class EntitySystemsRequest { public List<string>? SystemIds { get; set; } }

/// <summary>الأنظمة الخارجية على مستوى المنظمة: كتالوج الأنواع، الربط، الاختبار، المزامنة، وصلاحيات الكيانات. لمسؤول المنظمة.</summary>
[ApiController]
[Route("api/org-systems")]
[Authorize(Roles = UserRoles.Admin)]
public class OrgSystemsController : ControllerBase
{
    private readonly OrgSystemStore _store;
    private readonly OrgSystemSyncService _sync;
    private readonly SystemFetcher _fetcher;
    private readonly EntityStore _entities;
    private readonly PermissionsService _permissions;
    private readonly ChatToDashboard.Api.Email.MailSender _mail;

    public OrgSystemsController(OrgSystemStore store, OrgSystemSyncService sync, SystemFetcher fetcher, EntityStore entities, PermissionsService permissions, ChatToDashboard.Api.Email.MailSender mail)
    { _mail = mail; _store = store; _sync = sync; _fetcher = fetcher; _entities = entities; _permissions = permissions; }

    private async Task<AppUser?> AdminAsync(CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        return user is null || string.IsNullOrEmpty(user.OrganizationId) ? null : user;
    }

    [HttpGet("catalog")]
    public IActionResult Catalog() => Ok(new
    {
        categories = SystemCatalog.Categories.Select(c => new { key = c.Key, name = c.Name, nameEn = c.NameEn }),
        systems = SystemCatalog.All.Select(d => new
        {
            key = d.Key, name = d.Name, nameEn = d.NameEn, category = d.Category, icon = d.Icon, description = d.Description, help = d.Help, service = d.Service,
            incremental = SystemFetcher.SupportsIncremental(d),
            datasets = d.Datasets.Select(x => x.Name),
            fields = d.Fields.Select(f => new { key = f.Key, label = f.Label, type = f.Type, required = f.Required, placeholder = f.Placeholder, help = f.Help, @default = f.Default, secret = f.Secret }),
        }),
    });

    [HttpGet]
    public async Task<IActionResult> List(CancellationToken ct)
    {
        var user = await AdminAsync(ct); if (user is null) return Unauthorized();
        var systems = await _store.ListAsync(user.OrganizationId!, ct);
        var byEntity = await _store.EntityIdsByOrganizationAsync(user.OrganizationId!, ct);
        var entities = await _entities.ListByOrganizationAsync(user.OrganizationId!, ct);
        return Ok(new
        {
            systems = systems.Select(s => Dto(s, byEntity[s.Id].ToList())),
            entities = entities.Select(e => new { id = e.Id, name = e.Name }),
            max = OrgSystemStore.MaxPerOrganization, syncIntervals = OrgSystemStore.SyncIntervals,
        });
    }

    private object Dto(OrgSystem s, IReadOnlyList<string> entityIds)
    {
        var def = SystemCatalog.Find(s.Kind);
        var settings = OrgSystemStore.Settings(s);
        var secrets = _store.Secrets(s);
        object? tables = null;
        if (!string.IsNullOrEmpty(s.ResultJson)) { try { tables = JsonSerializer.Deserialize<JsonElement>(s.ResultJson); } catch (JsonException) { } }
        return new
        {
            id = s.Id, kind = s.Kind, kindName = def?.Name ?? s.Kind, kindNameEn = def?.NameEn ?? s.Kind, icon = def?.Icon ?? "database", name = s.Name,
            enabled = s.Enabled, allEntities = s.AllEntities, entityIds, service = def?.Service,
            // القيم غير السرية فقط؛ للسر: هل هو محفوظ؟ (لا قيمته ولا جزء منها)
            values = def?.Fields.Where(f => !f.Secret).ToDictionary(f => f.Key, f => settings.GetValueOrDefault(f.Key, "")) ?? new(),
            secretsSet = def?.Fields.Where(f => f.Secret && secrets is not null && !string.IsNullOrEmpty(secrets.GetValueOrDefault(f.Key))).Select(f => f.Key).ToList() ?? new(),
            secretsUnreadable = secrets is null,
            syncEveryMinutes = s.SyncEveryMinutes ?? 0, nextSyncAt = s.Enabled && (s.SyncEveryMinutes ?? 0) > 0 ? s.NextSyncAt : null,
            lastSyncedAt = s.LastSyncedAt, syncError = s.SyncError, syncing = _sync.IsSyncing(s.Id), tables,
        };
    }

    /// <summary>يفصل القيم المرسلة إلى إعدادات وأسرار، مع إبقاء السر المحفوظ حين يُترك فارغًا.</summary>
    private (Dictionary<string, string> Settings, Dictionary<string, string> Secrets) Split(SystemDefinition def, Dictionary<string, string?>? values, OrgSystem? existing)
    {
        var oldSecrets = existing is null ? new Dictionary<string, string>() : _store.Secrets(existing) ?? new();
        var settings = new Dictionary<string, string>(); var secrets = new Dictionary<string, string>();
        foreach (var f in def.Fields)
        {
            var v = values is not null && values.TryGetValue(f.Key, out var raw) ? (raw ?? "").Trim() : "";
            if (v.Length > 4000) v = v[..4000];
            if (f.Secret) { if (v.Length == 0) v = oldSecrets.GetValueOrDefault(f.Key, ""); if (v.Length > 0) secrets[f.Key] = v; }
            else settings[f.Key] = v;
        }
        return (settings, secrets);
    }

    private static Dictionary<string, string> Merge(Dictionary<string, string> a, Dictionary<string, string> b)
    { var all = new Dictionary<string, string>(a); foreach (var (k, v) in b) all[k] = v; return all; }

    private async Task<List<string>> ValidEntitiesAsync(string organizationId, List<string>? ids, CancellationToken ct)
    {
        var valid = (await _entities.ListByOrganizationAsync(organizationId, ct)).Select(e => e.Id).ToHashSet();
        return (ids ?? new()).Where(valid.Contains).Distinct().ToList();
    }

    [HttpPost]
    public async Task<IActionResult> Create([FromBody] OrgSystemRequest req, CancellationToken ct)
    {
        var user = await AdminAsync(ct); if (user is null) return Unauthorized();
        var def = SystemCatalog.Find(req.Kind ?? "");
        if (def is null) return BadRequest(new { error = "اختر نوع النظام من القائمة." });
        if ((await _store.ListAsync(user.OrganizationId!, ct)).Count >= OrgSystemStore.MaxPerOrganization)
            return BadRequest(new { error = $"الحد الأقصى {OrgSystemStore.MaxPerOrganization} نظامًا للمنظمة." });
        var (settings, secrets) = Split(def, req.Values, null);
        var missing = SystemFetcher.Missing(def, Merge(settings, secrets));
        if (missing.Count > 0) return BadRequest(new { error = "حقول مطلوبة ناقصة: " + string.Join("، ", missing) });
        var name = string.IsNullOrWhiteSpace(req.Name) ? def.Name : req.Name.Trim();
        if (name.Length > 120) name = name[..120];
        var s = await _store.CreateAsync(new OrgSystem
        {
            OrganizationId = user.OrganizationId!, Kind = def.Key, Name = name, SettingsJson = JsonSerializer.Serialize(settings),
            AllEntities = req.AllEntities ?? false, Enabled = req.Enabled ?? true, CreatedBy = user.Id,
            SyncEveryMinutes = Interval(def, req.SyncEveryMinutes), NextSyncAt = NextSync(Interval(def, req.SyncEveryMinutes)),
        }, secrets, ct);
        var ids = await ValidEntitiesAsync(user.OrganizationId!, req.EntityIds, ct);
        await _store.SetEntitiesAsync(s.Id, ids, ct);
        _sync.SyncInBackground(s.Id);
        return Ok(Dto(s, ids));
    }

    /// <summary>فترة المزامنة التلقائية بعد التحقق؛ نظام الخدمة (البريد) لا يُسحب.</summary>
    private static int Interval(SystemDefinition def, int? minutes) => def.IsService ? 0 : OrgSystemStore.NormalizeInterval(minutes);
    private static DateTime? NextSync(int minutes) => minutes > 0 ? DateTime.UtcNow.AddMinutes(minutes) : null;

    private async Task<OrgSystem?> OwnAsync(string id, AppUser user, CancellationToken ct)
    {
        var s = await _store.FindAsync(id, ct);
        return s is not null && s.OrganizationId == user.OrganizationId ? s : null;
    }

    [HttpPut("{id}")]
    public async Task<IActionResult> Update(string id, [FromBody] OrgSystemRequest req, CancellationToken ct)
    {
        var user = await AdminAsync(ct); if (user is null) return Unauthorized();
        var s = await OwnAsync(id, user, ct); if (s is null) return NotFound(new { error = "النظام غير موجود." });
        var def = SystemCatalog.Find(s.Kind); if (def is null) return BadRequest(new { error = "نوع النظام لم يعد مدعومًا — احذفه." });
        var settings = OrgSystemStore.Settings(s); var secrets = _store.Secrets(s) ?? new();
        if (req.Values is not null)
        {
            (settings, secrets) = Split(def, req.Values, s);
            var missing = SystemFetcher.Missing(def, Merge(settings, secrets));
            if (missing.Count > 0) return BadRequest(new { error = "حقول مطلوبة ناقصة: " + string.Join("، ", missing) });
            s.SettingsJson = JsonSerializer.Serialize(settings);
        }
        if (!string.IsNullOrWhiteSpace(req.Name)) s.Name = req.Name.Trim().Length > 120 ? req.Name.Trim()[..120] : req.Name.Trim();
        if (req.AllEntities is { } all) s.AllEntities = all;
        if (req.Enabled is { } en) s.Enabled = en;
        if (req.SyncEveryMinutes is not null) s.SyncEveryMinutes = Interval(def, req.SyncEveryMinutes);
        // الحفظ نفسه يسحب الآن، فالموعد التالي بعد فترة كاملة
        s.NextSyncAt = NextSync(s.SyncEveryMinutes ?? 0);
        await _store.UpdateAsync(s, secrets, ct);
        if (req.EntityIds is not null) await _store.SetEntitiesAsync(s.Id, await ValidEntitiesAsync(user.OrganizationId!, req.EntityIds, ct), ct);
        _sync.SyncInBackground(s.Id);
        return Ok(Dto(s, await _store.EntityIdsAsync(s.Id, ct)));
    }

    [HttpDelete("{id}")]
    public async Task<IActionResult> Delete(string id, CancellationToken ct)
    {
        var user = await AdminAsync(ct); if (user is null) return Unauthorized();
        var s = await OwnAsync(id, user, ct); if (s is null) return NotFound(new { error = "النظام غير موجود." });
        await _sync.RemoveFilesAsync(s.Id, null, ct);
        await _store.DeleteAsync(s.Id, ct);
        return NoContent();
    }

    /// <summary>اختبار الاتصال بقيم النموذج (قبل الحفظ أو بعده): يسحب عيّنة صغيرة ولا يحفظ شيئًا.</summary>
    [HttpPost("test")]
    public async Task<IActionResult> Test([FromBody] OrgSystemRequest req, CancellationToken ct)
    {
        var user = await AdminAsync(ct); if (user is null) return Unauthorized();
        OrgSystem? existing = null;
        if (!string.IsNullOrEmpty(req.Id)) { existing = await OwnAsync(req.Id, user, ct); if (existing is null) return NotFound(new { error = "النظام غير موجود." }); }
        var def = SystemCatalog.Find(existing?.Kind ?? req.Kind ?? "");
        if (def is null) return BadRequest(new { error = "اختر نوع النظام من القائمة." });
        var (settings, secrets) = Split(def, req.Values, existing);
        if (def.IsService)
        {
            // بريد المنصة: الاختبار اتصال وتسجيل دخول، ورسالة تجريبية إن كُتب عنوانها
            var all = Merge(settings, secrets);
            var missingMail = SystemFetcher.Missing(def, all);
            if (missingMail.Count > 0) return Ok(new { ok = false, error = "حقول مطلوبة ناقصة: " + string.Join("، ", missingMail) });
            var result = await _mail.TestAsync(ChatToDashboard.Api.Email.MailSettings.From(all), all.GetValueOrDefault("test_to"), ct);
            return Ok(new { ok = result.Ok, error = result.Error, message = result.Message });
        }
        try
        {
            var tables = await _fetcher.FetchAsync(def, Merge(settings, secrets), 25, ct);
            var t = tables.FirstOrDefault();
            if (t is null || t.Rows.Count == 0) return Ok(new { ok = false, error = "الاتصال نجح لكن النظام لم يُعد أي سجلات." });
            return Ok(new { ok = true, table = t.Name, rows = t.Rows.Count, columns = t.Headers.Take(12), columnCount = t.Headers.Count, sample = t.Rows.Take(3).Select(r => r.Take(12)) });
        }
        catch (SystemFetchException ex) { return Ok(new { ok = false, error = ex.Message }); }
    }

    [HttpPost("{id}/sync")]
    public async Task<IActionResult> Sync(string id, CancellationToken ct)
    {
        var user = await AdminAsync(ct); if (user is null) return Unauthorized();
        var s = await OwnAsync(id, user, ct); if (s is null) return NotFound(new { error = "النظام غير موجود." });
        var r = await _sync.SyncAsync(s.Id, ct);
        return Ok(new { ok = r.Ok, error = r.Error, entities = r.Entities, tables = r.Tables.Select(t => new { key = t.Key, name = t.Name, rows = t.Rows, columns = t.Columns }) });
    }

    // ---------------- من جهة الكيان: الأنظمة المتاحة له ----------------
    [HttpGet("for-entity/{entityId}")]
    public async Task<IActionResult> ForEntity(string entityId, CancellationToken ct)
    {
        var user = await AdminAsync(ct); if (user is null) return Unauthorized();
        var systems = await _store.ListAsync(user.OrganizationId!, ct);
        var byEntity = await _store.EntityIdsByOrganizationAsync(user.OrganizationId!, ct);
        return Ok(new
        {
            systems = systems.Where(s => SystemCatalog.Find(s.Kind) is not { IsService: true }).Select(s =>
            {
                var def = SystemCatalog.Find(s.Kind);
                return new { id = s.Id, name = s.Name, kindName = def?.Name ?? s.Kind, kindNameEn = def?.NameEn ?? s.Kind, icon = def?.Icon ?? "database", enabled = s.Enabled,
                    allEntities = s.AllEntities, allowed = s.AllEntities || (entityId != "new" && byEntity[s.Id].Contains(entityId)) };
            }),
        });
    }

    /// <summary>يضبط أنظمة الكيان: المذكور يُمنح والباقي يُسحب. نظام «لكل الكيانات» يُحوَّل إلى قائمة صريحة عند سحبه من كيان.</summary>
    [HttpPut("for-entity/{entityId}")]
    public async Task<IActionResult> SetForEntity(string entityId, [FromBody] EntitySystemsRequest req, CancellationToken ct)
    {
        var user = await AdminAsync(ct); if (user is null) return Unauthorized();
        var all = await _entities.ListByOrganizationAsync(user.OrganizationId!, ct);
        if (all.All(e => e.Id != entityId)) return NotFound(new { error = "الكيان غير موجود." });
        var want = (req.SystemIds ?? new()).ToHashSet();
        var changed = 0;
        foreach (var s in await _store.ListAsync(user.OrganizationId!, ct))
        {
            if (SystemCatalog.Find(s.Kind) is { IsService: true }) continue;
            var current = (await _store.EntityIdsAsync(s.Id, ct)).ToHashSet();
            var has = s.AllEntities || current.Contains(entityId);
            var on = want.Contains(s.Id);
            if (has == on) continue;
            if (s.AllEntities)
            {
                // سحب من كيان واحد: يصير النظام لقائمة صريحة = كل الكيانات عدا هذا
                await _store.SetEntitiesAsync(s.Id, all.Select(e => e.Id).Where(x => x != entityId), ct);
                await _store.SetAllEntitiesAsync(s.Id, false, ct);
            }
            else await _store.SetEntityAsync(s.Id, entityId, on, ct);
            changed++;
            _sync.SyncInBackground(s.Id);
        }
        return Ok(new { changed });
    }
}
