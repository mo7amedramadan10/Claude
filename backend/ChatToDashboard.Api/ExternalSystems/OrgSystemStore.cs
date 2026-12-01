using System.Text.Json;
using ChatToDashboard.Api.Data;
using Dapper;
using Microsoft.AspNetCore.DataProtection;

namespace ChatToDashboard.Api.ExternalSystems;

/// <summary>نظام خارجي ربطته منظمة: نوعه من الكتالوج، إعداداته غير السرية، وأسراره مشفّرة.</summary>
public class OrgSystem
{
    public string Id { get; set; } = "";
    public string OrganizationId { get; set; } = "";
    public string Kind { get; set; } = "";
    public string Name { get; set; } = "";
    public string SettingsJson { get; set; } = "{}";
    public string? SecretEnc { get; set; }
    /// <summary>متاح لكل كيانات المنظمة (الحالية والقادمة)؛ وإلا للكيانات المسمّاة في OrgSystemEntities.</summary>
    public bool AllEntities { get; set; }
    public bool Enabled { get; set; } = true;
    public string? CreatedBy { get; set; }
    public DateTime CreatedAt { get; set; }
    public DateTime UpdatedAt { get; set; }
    public DateTime? LastSyncedAt { get; set; }
    public string? SyncError { get; set; }
    /// <summary>ملخص آخر مزامنة: [{key,name,rows,columns}].</summary>
    public string? ResultJson { get; set; }
    /// <summary>المزامنة التلقائية: كل كم دقيقة يُسحب النظام (null/0 = يدوي فقط). من <see cref="OrgSystemStore.SyncIntervals"/>.</summary>
    public int? SyncEveryMinutes { get; set; }
    public DateTime? NextSyncAt { get; set; }
}

/// <summary>أنظمة المنظمات الخارجية وصلاحيات الكيانات عليها. الأسرار تُشفَّر بـ Data Protection ولا تُعاد لأي واجهة.</summary>
public class OrgSystemStore
{
    public const int MaxPerOrganization = 30;
    /// <summary>فترات المزامنة التلقائية المسموحة بالدقائق (صفر = موقوفة).</summary>
    public static readonly int[] SyncIntervals = { 0, 15, 30, 60, 180, 360, 720, 1440 };
    public static int NormalizeInterval(int? minutes) => minutes is { } m && SyncIntervals.Contains(m) ? m : 0;
    private readonly DataStore _db;
    private readonly IDataProtector _protector;
    private readonly SemaphoreSlim _schemaLock = new(1, 1);
    private bool _ready;

    public OrgSystemStore(DataStore db, IDataProtectionProvider protection)
    {
        _db = db;
        _protector = protection.CreateProtector("Jeem.OrgSystems.Secrets.v1");
    }

    public async Task EnsureSchemaAsync(CancellationToken ct = default)
    {
        if (_ready) return;
        await _schemaLock.WaitAsync(ct);
        try
        {
            if (_ready) return;
            await using var cn = await _db.OpenConnectionAsync(ct);
            await cn.ExecuteAsync(@"
IF OBJECT_ID('dbo.OrgSystems') IS NULL
CREATE TABLE [dbo].[OrgSystems](
  Id NVARCHAR(64) NOT NULL PRIMARY KEY, OrganizationId NVARCHAR(64) NOT NULL, Kind NVARCHAR(64) NOT NULL, Name NVARCHAR(200) NOT NULL,
  SettingsJson NVARCHAR(MAX) NOT NULL, SecretEnc NVARCHAR(MAX) NULL, AllEntities BIT NOT NULL DEFAULT 0, Enabled BIT NOT NULL DEFAULT 1,
  CreatedBy NVARCHAR(64) NULL, CreatedAt DATETIME2 NOT NULL, UpdatedAt DATETIME2 NOT NULL, LastSyncedAt DATETIME2 NULL,
  SyncError NVARCHAR(1000) NULL, ResultJson NVARCHAR(MAX) NULL);
IF OBJECT_ID('dbo.OrgSystemEntities') IS NULL
CREATE TABLE [dbo].[OrgSystemEntities](SystemId NVARCHAR(64) NOT NULL, EntityId NVARCHAR(64) NOT NULL, CONSTRAINT PK_OrgSystemEntities PRIMARY KEY (SystemId, EntityId));
IF OBJECT_ID('dbo.OrgSystemSeeds') IS NULL
CREATE TABLE [dbo].[OrgSystemSeeds](SeedKey NVARCHAR(100) NOT NULL PRIMARY KEY, CreatedAt DATETIME2 NOT NULL);");
            await cn.ExecuteAsync(@"
IF COL_LENGTH('dbo.OrgSystems', 'SyncEveryMinutes') IS NULL ALTER TABLE [dbo].[OrgSystems] ADD SyncEveryMinutes INT NULL;
IF COL_LENGTH('dbo.OrgSystems', 'NextSyncAt') IS NULL ALTER TABLE [dbo].[OrgSystems] ADD NextSyncAt DATETIME2 NULL;
IF OBJECT_ID('dbo.OrgSystemSyncState') IS NULL
CREATE TABLE [dbo].[OrgSystemSyncState](SystemId NVARCHAR(64) NOT NULL PRIMARY KEY, StateKey NVARCHAR(64) NOT NULL, FullAt DATETIME2 NOT NULL, SyncedAt DATETIME2 NOT NULL, Data VARBINARY(MAX) NOT NULL);");
            _ready = true;
        }
        finally { _schemaLock.Release(); }
    }

    public async Task<IReadOnlyList<OrgSystem>> ListAsync(string organizationId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var cn = await _db.OpenConnectionAsync(ct);
        return (await cn.QueryAsync<OrgSystem>("SELECT * FROM [dbo].[OrgSystems] WHERE OrganizationId = @organizationId ORDER BY CreatedAt", new { organizationId })).ToList();
    }

    public async Task<OrgSystem?> FindAsync(string id, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var cn = await _db.OpenConnectionAsync(ct);
        return await cn.QueryFirstOrDefaultAsync<OrgSystem>("SELECT * FROM [dbo].[OrgSystems] WHERE Id = @id", new { id });
    }

    public async Task<OrgSystem> CreateAsync(OrgSystem s, IReadOnlyDictionary<string, string> secrets, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        s.Id = Guid.NewGuid().ToString("N"); s.CreatedAt = s.UpdatedAt = DateTime.UtcNow; s.SecretEnc = Protect(secrets);
        await using var cn = await _db.OpenConnectionAsync(ct);
        await cn.ExecuteAsync(@"INSERT INTO [dbo].[OrgSystems](Id, OrganizationId, Kind, Name, SettingsJson, SecretEnc, AllEntities, Enabled, CreatedBy, CreatedAt, UpdatedAt, SyncEveryMinutes, NextSyncAt)
VALUES(@Id, @OrganizationId, @Kind, @Name, @SettingsJson, @SecretEnc, @AllEntities, @Enabled, @CreatedBy, @CreatedAt, @UpdatedAt, @SyncEveryMinutes, @NextSyncAt)", s);
        return s;
    }

    public async Task UpdateAsync(OrgSystem s, IReadOnlyDictionary<string, string> secrets, CancellationToken ct = default)
    {
        s.UpdatedAt = DateTime.UtcNow; s.SecretEnc = Protect(secrets);
        await using var cn = await _db.OpenConnectionAsync(ct);
        await cn.ExecuteAsync("UPDATE [dbo].[OrgSystems] SET Name=@Name, SettingsJson=@SettingsJson, SecretEnc=@SecretEnc, AllEntities=@AllEntities, Enabled=@Enabled, UpdatedAt=@UpdatedAt, SyncEveryMinutes=@SyncEveryMinutes, NextSyncAt=@NextSyncAt WHERE Id=@Id", s);
    }

    public async Task SetAllEntitiesAsync(string id, bool all, CancellationToken ct = default)
    {
        await using var cn = await _db.OpenConnectionAsync(ct);
        await cn.ExecuteAsync("UPDATE [dbo].[OrgSystems] SET AllEntities=@all, UpdatedAt=SYSUTCDATETIME() WHERE Id=@id", new { id, all });
    }

    public async Task SetSyncResultAsync(string id, string? error, string? resultJson, CancellationToken ct = default)
    {
        await using var cn = await _db.OpenConnectionAsync(ct);
        if (error is null)
            await cn.ExecuteAsync("UPDATE [dbo].[OrgSystems] SET LastSyncedAt=SYSUTCDATETIME(), SyncError=NULL, ResultJson=@resultJson WHERE Id=@id", new { id, resultJson });
        else
            await cn.ExecuteAsync("UPDATE [dbo].[OrgSystems] SET SyncError=@error WHERE Id=@id", new { id, error = error.Length > 900 ? error[..900] : error });
    }

    // ---------------- حالة سحب المتغيّر (صفوف آخر سحب مضغوطة) ----------------
    private sealed class StateRow { public string StateKey { get; set; } = ""; public DateTime FullAt { get; set; } public DateTime SyncedAt { get; set; } public byte[] Data { get; set; } = Array.Empty<byte>(); }

    public async Task<FetchState?> GetSyncStateAsync(string systemId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var cn = await _db.OpenConnectionAsync(ct);
        var r = await cn.QueryFirstOrDefaultAsync<StateRow>("SELECT StateKey, FullAt, SyncedAt, Data FROM [dbo].[OrgSystemSyncState] WHERE SystemId=@systemId", new { systemId });
        if (r is null) return null;
        try
        {
            using var gz = new System.IO.Compression.GZipStream(new MemoryStream(r.Data), System.IO.Compression.CompressionMode.Decompress);
            var rows = await JsonSerializer.DeserializeAsync<List<Dictionary<string, string?>>>(gz, cancellationToken: ct);
            return rows is null ? null : new FetchState(r.StateKey, DateTime.SpecifyKind(r.FullAt, DateTimeKind.Utc), DateTime.SpecifyKind(r.SyncedAt, DateTimeKind.Utc), rows);
        }
        catch (Exception ex) when (ex is JsonException or InvalidDataException) { return null; }
    }

    public async Task SetSyncStateAsync(string systemId, FetchState? state, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var cn = await _db.OpenConnectionAsync(ct);
        if (state is null) { await cn.ExecuteAsync("DELETE FROM [dbo].[OrgSystemSyncState] WHERE SystemId=@systemId", new { systemId }); return; }
        using var ms = new MemoryStream();
        await using (var gz = new System.IO.Compression.GZipStream(ms, System.IO.Compression.CompressionLevel.Fastest, leaveOpen: true))
            await JsonSerializer.SerializeAsync(gz, state.Rows, cancellationToken: ct);
        var p = new Dapper.DynamicParameters();
        p.Add("systemId", systemId); p.Add("key", state.Key); p.Add("fullAt", state.FullAt); p.Add("syncedAt", state.SyncedAt);
        p.Add("data", ms.ToArray(), System.Data.DbType.Binary, size: -1);
        await cn.ExecuteAsync(@"UPDATE [dbo].[OrgSystemSyncState] SET StateKey=@key, FullAt=@fullAt, SyncedAt=@syncedAt, Data=@data WHERE SystemId=@systemId;
IF @@ROWCOUNT = 0 INSERT INTO [dbo].[OrgSystemSyncState](SystemId, StateKey, FullAt, SyncedAt, Data) VALUES(@systemId, @key, @fullAt, @syncedAt, @data);", p);
    }

    /// <summary>الأنظمة المفعّلة التي حان موعد مزامنتها التلقائية (حتى 10 في الدورة).</summary>
    public async Task<IReadOnlyList<OrgSystem>> DueForSyncAsync(DateTime nowUtc, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var cn = await _db.OpenConnectionAsync(ct);
        return (await cn.QueryAsync<OrgSystem>("SELECT TOP 10 * FROM [dbo].[OrgSystems] WHERE Enabled = 1 AND SyncEveryMinutes > 0 AND (NextSyncAt IS NULL OR NextSyncAt <= @nowUtc) ORDER BY NextSyncAt", new { nowUtc })).ToList();
    }

    /// <summary>يحجز دورة المزامنة: ينقل الموعد للتالي فقط إن كان ما زال مستحقًّا (فلا تسحبه نسختان من الخادم معًا).</summary>
    public async Task<bool> ClaimSyncAsync(string id, DateTime nowUtc, DateTime next, CancellationToken ct = default)
    {
        await using var cn = await _db.OpenConnectionAsync(ct);
        return await cn.ExecuteAsync("UPDATE [dbo].[OrgSystems] SET NextSyncAt=@next WHERE Id=@id AND Enabled = 1 AND SyncEveryMinutes > 0 AND (NextSyncAt IS NULL OR NextSyncAt <= @nowUtc)", new { id, nowUtc, next }) == 1;
    }

    public async Task DeleteAsync(string id, CancellationToken ct = default)
    {
        await using var cn = await _db.OpenConnectionAsync(ct);
        await cn.ExecuteAsync("DELETE FROM [dbo].[OrgSystemEntities] WHERE SystemId=@id; DELETE FROM [dbo].[OrgSystemSyncState] WHERE SystemId=@id; DELETE FROM [dbo].[OrgSystems] WHERE Id=@id;", new { id });
    }

    // ---------------- الكيانات ----------------
    public async Task<IReadOnlyList<string>> EntityIdsAsync(string systemId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var cn = await _db.OpenConnectionAsync(ct);
        return (await cn.QueryAsync<string>("SELECT EntityId FROM [dbo].[OrgSystemEntities] WHERE SystemId=@systemId", new { systemId })).ToList();
    }

    public async Task<ILookup<string, string>> EntityIdsByOrganizationAsync(string organizationId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var cn = await _db.OpenConnectionAsync(ct);
        var rows = await cn.QueryAsync<(string SystemId, string EntityId)>(
            "SELECT e.SystemId, e.EntityId FROM [dbo].[OrgSystemEntities] e JOIN [dbo].[OrgSystems] s ON s.Id = e.SystemId WHERE s.OrganizationId=@organizationId", new { organizationId });
        return rows.ToLookup(r => r.SystemId, r => r.EntityId);
    }

    public async Task SetEntitiesAsync(string systemId, IEnumerable<string> entityIds, CancellationToken ct = default)
    {
        await using var cn = await _db.OpenConnectionAsync(ct);
        await using var tx = await cn.BeginTransactionAsync(ct);
        await cn.ExecuteAsync("DELETE FROM [dbo].[OrgSystemEntities] WHERE SystemId=@systemId", new { systemId }, tx);
        foreach (var entityId in entityIds.Distinct())
            await cn.ExecuteAsync("INSERT INTO [dbo].[OrgSystemEntities](SystemId, EntityId) VALUES(@systemId, @entityId)", new { systemId, entityId }, tx);
        await tx.CommitAsync(ct);
    }

    public async Task SetEntityAsync(string systemId, string entityId, bool on, CancellationToken ct = default)
    {
        await using var cn = await _db.OpenConnectionAsync(ct);
        await cn.ExecuteAsync(on
            ? "IF NOT EXISTS (SELECT 1 FROM [dbo].[OrgSystemEntities] WHERE SystemId=@systemId AND EntityId=@entityId) INSERT INTO [dbo].[OrgSystemEntities](SystemId, EntityId) VALUES(@systemId, @entityId)"
            : "DELETE FROM [dbo].[OrgSystemEntities] WHERE SystemId=@systemId AND EntityId=@entityId", new { systemId, entityId });
    }

    // ---------------- البذور (تُزرع مرة واحدة ولا تعود بعد الحذف) ----------------
    public async Task<bool> TryClaimSeedAsync(string key, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var cn = await _db.OpenConnectionAsync(ct);
        return await cn.ExecuteAsync("IF NOT EXISTS (SELECT 1 FROM [dbo].[OrgSystemSeeds] WHERE SeedKey=@key) INSERT INTO [dbo].[OrgSystemSeeds](SeedKey, CreatedAt) VALUES(@key, SYSUTCDATETIME())", new { key }) > 0;
    }

    // ---------------- القيم ----------------
    public static Dictionary<string, string> Settings(OrgSystem s)
    {
        try { return JsonSerializer.Deserialize<Dictionary<string, string>>(s.SettingsJson) ?? new(); } catch (JsonException) { return new(); }
    }

    /// <summary>الأسرار مفكوكة؛ null إن تعذّرت قراءتها (ضاع مفتاح التشفير) فيُطلب إدخالها من جديد.</summary>
    public Dictionary<string, string>? Secrets(OrgSystem s)
    {
        if (string.IsNullOrEmpty(s.SecretEnc)) return new();
        try { return JsonSerializer.Deserialize<Dictionary<string, string>>(_protector.Unprotect(s.SecretEnc)) ?? new(); }
        catch (Exception) { return null; }
    }

    /// <summary>كل قيم الحقول (إعدادات + أسرار) للسحب.</summary>
    public Dictionary<string, string>? AllValues(OrgSystem s)
    {
        var secrets = Secrets(s); if (secrets is null) return null;
        var all = Settings(s); foreach (var (k, v) in secrets) all[k] = v; return all;
    }

    private string? Protect(IReadOnlyDictionary<string, string> secrets) =>
        secrets.Count == 0 ? null : _protector.Protect(JsonSerializer.Serialize(secrets));
}
