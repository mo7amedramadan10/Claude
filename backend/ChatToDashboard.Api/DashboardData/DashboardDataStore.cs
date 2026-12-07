using System.Data;
using System.Data.Common;
using System.Text.Json;
using ChatToDashboard.Api.Data;
using Dapper;
using Microsoft.Data.SqlClient;

namespace ChatToDashboard.Api.DashboardData;

/// <summary>جدول واحد من بيانات لوحة: نسخة خاصة بها من جدول مصدر.</summary>
public class DashboardDataTable
{
    public string Id { get; set; } = "";
    public string HistoryId { get; set; } = "";
    public string? EntityId { get; set; }
    public string? OrganizationId { get; set; }
    /// <summary>اسم جدول المصدر كما يراه الموديل (ent_x.name).</summary>
    public string SourceTable { get; set; } = "";
    /// <summary>الاسم المقروء للمصدر (اسم الملف).</summary>
    public string SourceName { get; set; } = "";
    /// <summary>الاسم المجرد لطبقة العرض التي تقرؤها اللوحة (dd_…).</summary>
    public string ViewName { get; set; } = "";
    /// <summary>الاسم المجرد للجدول الفعلي بأعمدة التتبّع (ddr_…).</summary>
    public string RawName { get; set; } = "";
    public string? CreatedBy { get; set; }
    public DateTime CreatedAt { get; set; }
    public DateTime UpdatedAt { get; set; }
    /// <summary>عمود يميّز الصف (يختاره المستخدم) ليُعرف الصف نفسه عند السحب من المصدر؛ null = بلا مفتاح.</summary>
    public string? KeyColumn { get; set; }
    /// <summary>بصمة جدول المصدر عند النسخ أو آخر سحب — تُقارن بالحالية لإظهار «المصدر تغيّر».</summary>
    public string? SourceFingerprint { get; set; }
    public DateTime? PulledAt { get; set; }
    /// <summary>تقرير آخر سحب (JSON).</summary>
    public string? LastPullJson { get; set; }
    /// <summary>أعمدة بقيت في بيانات اللوحة ولم تعد في المصدر (JSON).</summary>
    public string? GoneColumnsJson { get; set; }
}

/// <summary>نتيجة سحب جدول من مصدره.</summary>
public class PullReport
{
    public string TableId { get; set; } = "";
    public string Name { get; set; } = "";
    public bool Ok { get; set; }
    public string? Error { get; set; }
    /// <summary>السحب يمحو تعديلات يدوية ويحتاج موافقة صريحة.</summary>
    public bool NeedsForce { get; set; }
    public long LostEdits { get; set; }
    /// <summary>merge = دمج بمفتاح الصف، replace = استبدال كامل.</summary>
    public string Mode { get; set; } = "merge";
    public long Updated { get; set; }
    public long Added { get; set; }
    public long Removed { get; set; }
    public long Kept { get; set; }
    public long Conflicts { get; set; }
    public long GoneFlagged { get; set; }
    public List<string> AddedColumns { get; set; } = new();
    public List<string> MissingColumns { get; set; } = new();
    public DateTime At { get; set; }
}

public record DashboardDataColumn(string Name, string Kind, string SqlType);

public record DashboardDataCounts(long Total, long Modified, long Added, long Deleted, long Conflicts = 0)
{
    /// <summary>عدد الصفوف التي مسّها تعديل يدوي بأي شكل.</summary>
    public long Edits => Modified + Added + Deleted;
}

public record DashboardDataRow(long Rid, int State, bool Deleted, string? Source, DateTime? At, string? By,
    IReadOnlyList<string?> Values, IReadOnlyDictionary<string, string?> Original, IReadOnlyDictionary<string, CellEdit> Edits,
    IReadOnlyDictionary<string, string?> Conflicts, bool Gone);

public record CellEdit(string? By, DateTime At);

/// <summary>
/// تخزين «بيانات اللوحة»: لكل (لوحة، جدول مصدر) جدول فعلي في مخطط الكيان فيه أعمدة المصدر بأنواعها + أعمدة تتبّع
/// (<c>__rid</c> المعرّف، <c>__state</c> 0 أصلي/1 معدَّل/2 مضاف، <c>__del</c> محذوف، <c>__src</c> المصدر، <c>__orig</c> القيم
/// الأصلية للخلايا المعدَّلة JSON، <c>__edits</c> من عدّل كل خلية ومتى)، وطبقة عرض (VIEW) بأعمدة المصدر وحدها بلا المحذوف هي
/// ما تقرؤه استعلامات اللوحة. المصدر نفسه لا يُمس أبدًا.
/// </summary>
public class DashboardDataStore
{
    public const int MaxRows = 200_000;
    public const string ManualSource = "إدخال يدوي";
    private const string Meta = "[dbo].[DashboardDataTables]";
    private static readonly string[] MetaColumns = { "__rid", "__state", "__del", "__src", "__orig", "__edits", "__at", "__by", "__conf", "__gone" };
    private const string Options = "[dbo].[DashboardDataSourceOptions]";
    private readonly System.Collections.Concurrent.ConcurrentDictionary<string, byte> _rawReady = new();
    private readonly System.Collections.Concurrent.ConcurrentDictionary<string, SemaphoreSlim> _locks = new();

    private readonly DataStore _db;
    private bool _ready;
    private readonly SemaphoreSlim _gate = new(1, 1);

    public DashboardDataStore(DataStore db) => _db = db;

    private async Task EnsureSchemaAsync(CancellationToken ct)
    {
        if (_ready) return;
        await _gate.WaitAsync(ct);
        try
        {
            if (_ready) return;
            await using var c = await _db.OpenConnectionAsync(ct);
            await c.ExecuteAsync($"""
                IF OBJECT_ID('dbo.DashboardDataTables') IS NULL
                CREATE TABLE {Meta} (
                    Id NVARCHAR(32) NOT NULL PRIMARY KEY,
                    HistoryId NVARCHAR(64) NOT NULL,
                    EntityId NVARCHAR(64) NULL,
                    OrganizationId NVARCHAR(64) NULL,
                    SourceTable NVARCHAR(400) NOT NULL,
                    SourceName NVARCHAR(400) NOT NULL,
                    ViewName NVARCHAR(128) NOT NULL,
                    RawName NVARCHAR(128) NOT NULL,
                    CreatedBy NVARCHAR(64) NULL,
                    CreatedAt DATETIME2 NOT NULL,
                    UpdatedAt DATETIME2 NOT NULL
                );
                IF NOT EXISTS (SELECT 1 FROM sys.indexes WHERE name = 'IX_DashboardDataTables_History')
                    CREATE INDEX IX_DashboardDataTables_History ON {Meta} (HistoryId);
                IF COL_LENGTH('dbo.DashboardDataTables', 'KeyColumn') IS NULL ALTER TABLE {Meta} ADD KeyColumn NVARCHAR(128) NULL;
                IF COL_LENGTH('dbo.DashboardDataTables', 'SourceFingerprint') IS NULL ALTER TABLE {Meta} ADD SourceFingerprint NVARCHAR(100) NULL;
                IF COL_LENGTH('dbo.DashboardDataTables', 'PulledAt') IS NULL ALTER TABLE {Meta} ADD PulledAt DATETIME2 NULL;
                IF COL_LENGTH('dbo.DashboardDataTables', 'LastPullJson') IS NULL ALTER TABLE {Meta} ADD LastPullJson NVARCHAR(MAX) NULL;
                IF COL_LENGTH('dbo.DashboardDataTables', 'GoneColumnsJson') IS NULL ALTER TABLE {Meta} ADD GoneColumnsJson NVARCHAR(MAX) NULL;
                IF OBJECT_ID('dbo.DashboardDataSourceOptions') IS NULL
                CREATE TABLE {Options} (
                    EntityId NVARCHAR(64) NOT NULL,
                    SourceTable NVARCHAR(400) NOT NULL,
                    AutoPush BIT NOT NULL,
                    UpdatedAt DATETIME2 NOT NULL,
                    CONSTRAINT PK_DashboardDataSourceOptions PRIMARY KEY (EntityId, SourceTable)
                );
                """);
            _ready = true;
        }
        finally { _gate.Release(); }
    }

    private static string Q(string identifier) => $"[{identifier.Replace("]", "]]")}]";
    private string Raw(DashboardDataTable t) => $"{Q(_db.EntitySchema(t.EntityId))}.{Q(t.RawName)}";
    private string View(DashboardDataTable t) => $"{Q(_db.EntitySchema(t.EntityId))}.{Q(t.ViewName)}";
    /// <summary>اسم طبقة العرض كما يظهر في الاستعلامات والكتالوج (ent_x.dd_…).</summary>
    public string DisplayName(DashboardDataTable t) => _db.DisplayTable(t.EntityId, t.ViewName);

    // ---- الفهرس ----

    public async Task<IReadOnlyList<DashboardDataTable>> ListForHistoryAsync(string historyId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        var list = (await c.QueryAsync<DashboardDataTable>($"SELECT * FROM {Meta} WHERE HistoryId = @historyId ORDER BY CreatedAt, Id", new { historyId })).ToList();
        foreach (var t in list) await EnsureRawAsync(c, t);
        return list;
    }

    public async Task<bool> AnyForHistoryAsync(string historyId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return await c.ExecuteScalarAsync<int>($"SELECT COUNT(*) FROM {Meta} WHERE HistoryId = @historyId", new { historyId }) > 0;
    }

    public async Task<IReadOnlyList<DashboardDataTable>> ListForEntityAsync(string? entityId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return (await c.QueryAsync<DashboardDataTable>(
            $"SELECT * FROM {Meta} WHERE (@entityId IS NULL AND EntityId IS NULL) OR EntityId = @entityId", new { entityId })).ToList();
    }

    public async Task<DashboardDataTable?> GetAsync(string id, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        var t = await c.QuerySingleOrDefaultAsync<DashboardDataTable>($"SELECT * FROM {Meta} WHERE Id = @id", new { id });
        if (t is not null) await EnsureRawAsync(c, t);
        return t;
    }

    /// <summary>نسخ المرحلة الأولى بلا عمودَي التعارض: يُضافان مرة.</summary>
    private async Task EnsureRawAsync(DbConnection c, DashboardDataTable t)
    {
        if (_rawReady.ContainsKey(t.Id)) return;
        try
        {
            await c.ExecuteAsync($"""
                IF OBJECT_ID(@full) IS NOT NULL AND COL_LENGTH(@full, '__conf') IS NULL ALTER TABLE {Raw(t)} ADD [__conf] NVARCHAR(MAX) NULL;
                IF OBJECT_ID(@full) IS NOT NULL AND COL_LENGTH(@full, '__gone') IS NULL ALTER TABLE {Raw(t)} ADD [__gone] BIT NULL;
                """, new { full = $"[{_db.EntitySchema(t.EntityId).Replace("]", "]]")}].[{t.RawName.Replace("]", "]]")}]" });
            _rawReady[t.Id] = 1;
        }
        catch (DbException) { }
    }

    private SemaphoreSlim LockFor(string tableId) => _locks.GetOrAdd(tableId, _ => new SemaphoreSlim(1, 1));

    private static (string Schema, string Name) Split(string display)
    {
        var clean = display.Replace("[", "").Replace("]", "");
        var dot = clean.IndexOf('.');
        return dot < 0 ? ("dbo", clean) : (clean[..dot], clean[(dot + 1)..]);
    }

    /// <summary>كل نسخ اللوحات المبنية على جدول مصدر في كيان.</summary>
    public async Task<IReadOnlyList<DashboardDataTable>> ListBySourceAsync(string? entityId, string sourceTable, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return (await c.QueryAsync<DashboardDataTable>(
            $"SELECT * FROM {Meta} WHERE EntityId = @entityId AND SourceTable = @sourceTable ORDER BY CreatedAt", new { entityId, sourceTable })).ToList();
    }

    // ---- خيار المصدر: تحديث اللوحات المرتبطة تلقائيًا ----

    public async Task<bool> GetAutoPushAsync(string? entityId, string sourceTable, CancellationToken ct = default)
    {
        if (string.IsNullOrWhiteSpace(entityId)) return false;
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return await c.ExecuteScalarAsync<int>($"SELECT COUNT(*) FROM {Options} WHERE EntityId = @entityId AND SourceTable = @sourceTable AND AutoPush = 1", new { entityId, sourceTable }) > 0;
    }

    public async Task<HashSet<string>> AutoPushTablesAsync(string? entityId, CancellationToken ct = default)
    {
        if (string.IsNullOrWhiteSpace(entityId)) return new(StringComparer.OrdinalIgnoreCase);
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return (await c.QueryAsync<string>($"SELECT SourceTable FROM {Options} WHERE EntityId = @entityId AND AutoPush = 1", new { entityId })).ToHashSet(StringComparer.OrdinalIgnoreCase);
    }

    public async Task SetAutoPushAsync(string entityId, string sourceTable, bool on, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        await c.ExecuteAsync($"""
            UPDATE {Options} SET AutoPush = @on, UpdatedAt = SYSUTCDATETIME() WHERE EntityId = @entityId AND SourceTable = @sourceTable;
            IF @@ROWCOUNT = 0 INSERT INTO {Options} (EntityId, SourceTable, AutoPush, UpdatedAt) VALUES (@entityId, @sourceTable, @on, SYSUTCDATETIME());
            """, new { entityId, sourceTable, on });
    }

    /// <summary>اللوحات التي يحق للمستخدم قراءة بياناتها: أنشأها، يملكها، أو له دور عليها.</summary>
    public async Task<HashSet<string>> ReadableHistoryIdsAsync(string userId, IEnumerable<string> historyIds, CancellationToken ct = default)
    {
        var ids = historyIds.Distinct().ToList();
        if (ids.Count == 0) return new HashSet<string>();
        await using var c = await _db.OpenConnectionAsync(ct);
        var rows = await c.QueryAsync<string>("""
            SELECT h.Id FROM [dbo].[DashboardHistory] h
            WHERE h.Id IN @ids AND (h.UserId = @userId OR h.OwnerId = @userId
               OR EXISTS (SELECT 1 FROM [dbo].[DashboardRoles] r WHERE r.DashboardId = h.Id AND r.UserId = @userId))
            """, new { ids, userId });
        return rows.ToHashSet(StringComparer.OrdinalIgnoreCase);
    }

    // ---- النسخ والحذف ----

    public async Task<long> CountSourceAsync(string sourceTable, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        return await c.ExecuteScalarAsync<long>(new CommandDefinition($"SELECT COUNT_BIG(*) FROM {_db.QualifiedTable(sourceTable)}", commandTimeout: 120, cancellationToken: ct));
    }

    /// <summary>ينسخ جدول المصدر إلى جدول خاص باللوحة ويبني طبقة العرض. المصدر يُقرأ فقط.</summary>
    public async Task<DashboardDataTable> CopyAsync(string historyId, string? entityId, string? organizationId,
        string sourceTable, string sourceName, string? userId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        var id = Guid.NewGuid().ToString("N")[..12];
        var t = new DashboardDataTable
        {
            Id = id, HistoryId = historyId, EntityId = entityId, OrganizationId = organizationId, SourceTable = sourceTable,
            SourceName = sourceName, ViewName = DashboardDataSql.ViewPrefix + id, RawName = DashboardDataSql.RawPrefix + id,
            CreatedBy = userId, CreatedAt = DateTime.UtcNow, UpdatedAt = DateTime.UtcNow,
        };
        await using var c = await _db.OpenConnectionAsync(ct);
        try
        {
            await c.ExecuteAsync(new CommandDefinition($"""
                SELECT IDENTITY(BIGINT, 1, 1) AS [__rid], CAST(0 AS TINYINT) AS [__state], CAST(0 AS BIT) AS [__del],
                       CAST(@src AS NVARCHAR(400)) AS [__src], CAST(NULL AS NVARCHAR(MAX)) AS [__orig], CAST(NULL AS NVARCHAR(MAX)) AS [__edits],
                       CAST(NULL AS DATETIME2) AS [__at], CAST(NULL AS NVARCHAR(200)) AS [__by],
                       CAST(NULL AS NVARCHAR(MAX)) AS [__conf], CAST(NULL AS BIT) AS [__gone], s.*
                INTO {Raw(t)} FROM {_db.QualifiedTable(sourceTable)} AS s
                """, new { src = sourceName }, commandTimeout: 300, cancellationToken: ct));
            await c.ExecuteAsync(new CommandDefinition(
                $"ALTER TABLE {Raw(t)} ADD CONSTRAINT {Q("PK_" + t.RawName)} PRIMARY KEY ([__rid])", commandTimeout: 300, cancellationToken: ct));
            var columns = await ColumnsAsync(c, t);
            if (columns.Count == 0) throw new InvalidOperationException("جدول المصدر بلا أعمدة.");
            await c.ExecuteAsync(new CommandDefinition(
                $"CREATE VIEW {View(t)} AS SELECT {string.Join(", ", columns.Select(x => Q(x.Name)))} FROM {Raw(t)} WHERE [__del] = 0", cancellationToken: ct));
            t.SourceFingerprint = await FingerprintAsync(c, sourceTable, ct);
            t.PulledAt = t.CreatedAt;
            await c.ExecuteAsync($"""
                INSERT INTO {Meta} (Id, HistoryId, EntityId, OrganizationId, SourceTable, SourceName, ViewName, RawName, CreatedBy, CreatedAt, UpdatedAt, SourceFingerprint, PulledAt)
                VALUES (@Id, @HistoryId, @EntityId, @OrganizationId, @SourceTable, @SourceName, @ViewName, @RawName, @CreatedBy, @CreatedAt, @UpdatedAt, @SourceFingerprint, @PulledAt)
                """, t);
            _rawReady[t.Id] = 1;
        }
        catch
        {
            await DropObjectsAsync(c, t);
            throw;
        }
        return t;
    }

    private async Task DropObjectsAsync(DbConnection c, DashboardDataTable t)
    {
        try { await c.ExecuteAsync($"DROP VIEW IF EXISTS {View(t)}"); } catch (DbException) { }
        try { await c.ExecuteAsync($"DROP TABLE IF EXISTS {Raw(t)}"); } catch (DbException) { }
    }

    public async Task DeleteAsync(DashboardDataTable t, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        await DropObjectsAsync(c, t);
        await c.ExecuteAsync($"DELETE FROM {Meta} WHERE Id = @Id", new { t.Id });
    }

    /// <summary>عند حذف اللوحة: تُحذف كل بياناتها الخاصة.</summary>
    public async Task DeleteForHistoryAsync(string historyId, CancellationToken ct = default)
    {
        foreach (var t in await ListForHistoryAsync(historyId, ct)) await DeleteAsync(t, ct);
    }

    // ---- الأعمدة والعدّ ----

    private async Task<List<DashboardDataColumn>> ColumnsAsync(DbConnection c, DashboardDataTable t)
    {
        var rows = await c.QueryAsync<(string Name, string Type)>(
            "SELECT COLUMN_NAME, DATA_TYPE FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_SCHEMA = @s AND TABLE_NAME = @n ORDER BY ORDINAL_POSITION",
            new { s = _db.EntitySchema(t.EntityId), n = t.RawName });
        return rows.Where(r => !MetaColumns.Contains(r.Name, StringComparer.OrdinalIgnoreCase))
            .Select(r => new DashboardDataColumn(r.Name, DashboardDataSql.KindOf(r.Type), r.Type)).ToList();
    }

    public async Task<IReadOnlyList<DashboardDataColumn>> ColumnsAsync(DashboardDataTable t, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        return await ColumnsAsync(c, t);
    }

    public async Task<DashboardDataCounts> CountsAsync(DashboardDataTable t, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        var r = await c.QuerySingleAsync<(long Total, long Modified, long Added, long Deleted, long Conflicts)>(new CommandDefinition($"""
            SELECT COUNT_BIG(CASE WHEN [__del] = 0 THEN 1 END),
                   COUNT_BIG(CASE WHEN [__del] = 0 AND [__state] = 1 THEN 1 END),
                   COUNT_BIG(CASE WHEN [__del] = 0 AND [__state] = 2 THEN 1 END),
                   COUNT_BIG(CASE WHEN [__del] = 1 THEN 1 END),
                   COUNT_BIG(CASE WHEN [__conf] IS NOT NULL OR [__gone] = 1 THEN 1 END)
            FROM {Raw(t)}
            """, commandTimeout: 120, cancellationToken: ct));
        return new DashboardDataCounts(r.Total, r.Modified, r.Added, r.Deleted, r.Conflicts);
    }

    // ---- القراءة ----

    private static IReadOnlyDictionary<string, string?> ParseOrig(string? json)
    {
        if (string.IsNullOrWhiteSpace(json)) return new Dictionary<string, string?>();
        try { return JsonSerializer.Deserialize<Dictionary<string, string?>>(json) ?? new(); } catch (JsonException) { return new Dictionary<string, string?>(); }
    }

    private static Dictionary<string, CellEdit> ParseEdits(string? json)
    {
        if (string.IsNullOrWhiteSpace(json)) return new();
        try { return JsonSerializer.Deserialize<Dictionary<string, CellEdit>>(json) ?? new(); } catch (JsonException) { return new(); }
    }

    private static string FilterSql(string? only) => only switch
    {
        "modified" => "[__del] = 0 AND [__state] = 1",
        "added" => "[__del] = 0 AND [__state] = 2",
        "deleted" => "[__del] = 1",
        "changed" => "([__del] = 1 OR [__state] <> 0)",
        "conflict" => "([__conf] IS NOT NULL OR [__gone] = 1)",
        _ => "1 = 1",
    };

    /// <summary>صفحة من صفوف الجدول (ومنها المحذوفة معلَّمةً) مع بحث نصي في كل الأعمدة.</summary>
    public async Task<(IReadOnlyList<DashboardDataRow> Rows, long Matching)> RowsAsync(
        DashboardDataTable t, IReadOnlyList<DashboardDataColumn> columns, int offset, int limit, string? only, string? search, CancellationToken ct = default)
    {
        var where = FilterSql(only);
        var p = new DynamicParameters();
        if (!string.IsNullOrWhiteSpace(search))
        {
            p.Add("q", "%" + search.Trim().Replace("[", "[[]").Replace("%", "[%]").Replace("_", "[_]") + "%");
            where += " AND (" + string.Join(" OR ", columns.Select(col => $"CAST({Q(col.Name)} AS NVARCHAR(4000)) LIKE @q")) + ")";
        }
        p.Add("o", Math.Max(0, offset)); p.Add("n", Math.Clamp(limit, 1, 500));
        await using var c = await _db.OpenConnectionAsync(ct);
        var matching = await c.ExecuteScalarAsync<long>(new CommandDefinition($"SELECT COUNT_BIG(*) FROM {Raw(t)} WHERE {where}", p, commandTimeout: 120, cancellationToken: ct));
        var list = new List<DashboardDataRow>();
        await using var reader = await c.ExecuteReaderAsync(new CommandDefinition(
            $"SELECT [__rid], [__state], [__del], [__src], [__orig], [__edits], [__at], [__by], [__conf], [__gone], {string.Join(", ", columns.Select(x => Q(x.Name)))} " +
            $"FROM {Raw(t)} WHERE {where} ORDER BY [__rid] OFFSET @o ROWS FETCH NEXT @n ROWS ONLY", p, commandTimeout: 120, cancellationToken: ct));
        while (await reader.ReadAsync(ct))
        {
            var values = new string?[columns.Count];
            for (var i = 0; i < columns.Count; i++) values[i] = reader.IsDBNull(10 + i) ? null : DashboardDataSql.Format(reader.GetValue(10 + i));
            list.Add(new DashboardDataRow(reader.GetInt64(0), Convert.ToInt32(reader.GetValue(1)), reader.GetBoolean(2),
                reader.IsDBNull(3) ? null : reader.GetString(3), reader.IsDBNull(6) ? null : reader.GetDateTime(6), reader.IsDBNull(7) ? null : reader.GetString(7),
                values, ParseOrig(reader.IsDBNull(4) ? null : reader.GetString(4)), ParseEdits(reader.IsDBNull(5) ? null : reader.GetString(5)),
                ParseOrig(reader.IsDBNull(8) ? null : reader.GetString(8)), !reader.IsDBNull(9) && reader.GetBoolean(9)));
        }
        return (list, matching);
    }

    // ---- التعديل ----

    private async Task TouchAsync(DbConnection c, DashboardDataTable t) =>
        await c.ExecuteAsync($"UPDATE {Meta} SET UpdatedAt = SYSUTCDATETIME() WHERE Id = @Id", new { t.Id });

    /// <summary>
    /// يعدّل خلايا في صف. القيمة الأصلية لكل خلية تُحفظ أول مرة، والعودة إليها (يدويًا أو بكتابة القيمة نفسها) تزيل علامة التعديل.
    /// يعيد false إن لم يوجد الصف.
    /// </summary>
    public async Task<bool> UpdateCellsAsync(DashboardDataTable t, IReadOnlyList<DashboardDataColumn> columns, long rid,
        IReadOnlyDictionary<string, object?> typedValues, string? userName, CancellationToken ct = default)
    {
        var targets = columns.Where(col => typedValues.ContainsKey(col.Name)).ToList();
        if (targets.Count == 0) return true;
        await using var c = await _db.OpenConnectionAsync(ct);
        var row = await c.QuerySingleOrDefaultAsync(
            $"SELECT [__state] AS S, [__orig] AS O, [__edits] AS E, [__conf] AS F, {string.Join(", ", targets.Select((x, i) => $"{Q(x.Name)} AS C{i}"))} FROM {Raw(t)} WHERE [__rid] = @rid", new { rid });
        if (row is null) return false;
        var dict = (IDictionary<string, object>)row;
        var state = Convert.ToInt32(dict["S"]);
        var orig = new Dictionary<string, string?>(ParseOrig(dict["O"] as string), StringComparer.OrdinalIgnoreCase);
        var edits = new Dictionary<string, CellEdit>(ParseEdits(dict["E"] as string), StringComparer.OrdinalIgnoreCase);
        var conf = new Dictionary<string, string?>(ParseOrig(dict["F"] as string), StringComparer.OrdinalIgnoreCase);
        var now = DateTime.UtcNow;
        var p = new DynamicParameters(); var sets = new List<string>();
        for (var i = 0; i < targets.Count; i++)
        {
            var col = targets[i];
            var current = DashboardDataSql.Format(dict["C" + i]);
            var value = typedValues[col.Name];
            var next = DashboardDataSql.Format(value);
            if (current == next) continue;
            if (state != 2)
            {
                if (!orig.ContainsKey(col.Name)) orig[col.Name] = current;
                if (orig[col.Name] == next)
                {
                    orig.Remove(col.Name); edits.Remove(col.Name);
                    // إرجاع خلية عليها تعارض: «الأصل» الآن هو قيمة المصدر الحالية لا القديمة.
                    if (conf.Remove(col.Name, out var sourceNow) && DashboardDataSql.TryConvert(sourceNow, col.Kind, out var typedNow, out _)) value = typedNow;
                }
                else edits[col.Name] = new CellEdit(userName, now);
            }
            sets.Add($"{Q(col.Name)} = @v{i}");
            p.Add("v" + i, value);
        }
        if (sets.Count == 0) return true;
        if (state != 2) state = orig.Count > 0 ? 1 : 0;
        p.Add("rid", rid); p.Add("state", state); p.Add("by", userName); p.Add("at", now);
        p.Add("orig", orig.Count == 0 ? null : JsonSerializer.Serialize(orig));
        p.Add("edits", edits.Count == 0 ? null : JsonSerializer.Serialize(edits));
        p.Add("conf", conf.Count == 0 ? null : JsonSerializer.Serialize(conf));
        await c.ExecuteAsync($"UPDATE {Raw(t)} SET {string.Join(", ", sets)}, [__state] = @state, [__orig] = @orig, [__edits] = @edits, [__conf] = @conf, [__at] = @at, [__by] = @by WHERE [__rid] = @rid", p);
        await TouchAsync(c, t);
        return true;
    }

    /// <summary>القيم الأصلية المحفوظة لصف (لإرجاع خلية أو الصف كله).</summary>
    public async Task<IReadOnlyDictionary<string, string?>?> OriginalAsync(DashboardDataTable t, long rid, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        var row = await c.QuerySingleOrDefaultAsync<(long Rid, string? Orig)>($"SELECT [__rid], [__orig] FROM {Raw(t)} WHERE [__rid] = @rid", new { rid });
        return row.Rid == 0 ? null : ParseOrig(row.Orig);
    }

    public async Task<long> AddRowAsync(DashboardDataTable t, IReadOnlyList<DashboardDataColumn> columns,
        IReadOnlyDictionary<string, object?> typedValues, string? userName, CancellationToken ct = default)
    {
        var used = columns.Where(col => typedValues.ContainsKey(col.Name)).ToList();
        var p = new DynamicParameters();
        p.Add("src", ManualSource); p.Add("by", userName);
        for (var i = 0; i < used.Count; i++) p.Add("v" + i, typedValues[used[i].Name]);
        await using var c = await _db.OpenConnectionAsync(ct);
        var rid = await c.ExecuteScalarAsync<long>(
            $"INSERT INTO {Raw(t)} ([__state], [__del], [__src], [__at], [__by]{string.Concat(used.Select(x => ", " + Q(x.Name)))}) " +
            $"OUTPUT INSERTED.[__rid] VALUES (2, 0, @src, SYSUTCDATETIME(), @by{string.Concat(used.Select((_, i) => ", @v" + i))})", p);
        await TouchAsync(c, t);
        return rid;
    }

    /// <summary>يعلّم الصف محذوفًا (يبقى ظاهرًا مشطوبًا في صفحة البيانات ويُستعاد) أو يستعيده.</summary>
    public async Task<bool> SetDeletedAsync(DashboardDataTable t, long rid, bool deleted, string? userName, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        var n = await c.ExecuteAsync($"UPDATE {Raw(t)} SET [__del] = @deleted, [__at] = SYSUTCDATETIME(), [__by] = @by WHERE [__rid] = @rid",
            new { rid, deleted, by = userName });
        if (n > 0) await TouchAsync(c, t);
        return n > 0;
    }

    // ---- Excel ----

    /// <summary>يضيف صفوفًا من ملف مرفوع (أو يستبدل بها كل شيء). كل صف قاموس «اسم العمود ← قيمة بنوعه».</summary>
    public async Task BulkInsertAsync(DashboardDataTable t, IReadOnlyList<DashboardDataColumn> columns,
        IReadOnlyList<Dictionary<string, object?>> rows, string source, bool replace, string? userName, CancellationToken ct = default)
    {
        var table = new DataTable();
        table.Columns.Add("__state", typeof(byte)); table.Columns.Add("__del", typeof(bool));
        table.Columns.Add("__src", typeof(string)); table.Columns.Add("__at", typeof(DateTime)); table.Columns.Add("__by", typeof(string));
        foreach (var col in columns)
            table.Columns.Add(col.Name, col.Kind switch { "integer" => typeof(long), "number" => typeof(decimal), "date" => typeof(DateTime), "bool" => typeof(bool), _ => typeof(string) });
        var now = DateTime.UtcNow; var state = (byte)(replace ? 0 : 2);
        foreach (var r in rows)
        {
            var dr = table.NewRow();
            dr["__state"] = state; dr["__del"] = false; dr["__src"] = source; dr["__at"] = now; dr["__by"] = (object?)userName ?? DBNull.Value;
            foreach (var col in columns) dr[col.Name] = r.TryGetValue(col.Name, out var v) && v is not null ? v : DBNull.Value;
            table.Rows.Add(dr);
        }
        await using var c = (SqlConnection)await _db.OpenConnectionAsync(ct);
        await using var tx = (SqlTransaction)await c.BeginTransactionAsync(ct);
        if (replace) await c.ExecuteAsync(new CommandDefinition($"DELETE FROM {Raw(t)}", transaction: tx, commandTimeout: 300, cancellationToken: ct));
        using (var bulk = new SqlBulkCopy(c, SqlBulkCopyOptions.Default, tx) { DestinationTableName = Raw(t), BatchSize = 5000, BulkCopyTimeout = 300 })
        {
            foreach (DataColumn col in table.Columns) bulk.ColumnMappings.Add(col.ColumnName, col.ColumnName);
            await bulk.WriteToServerAsync(table, ct);
        }
        await c.ExecuteAsync($"UPDATE {Meta} SET UpdatedAt = SYSUTCDATETIME() WHERE Id = @Id", new { t.Id }, tx);
        await tx.CommitAsync(ct);
    }

    /// <summary>كل الصفوف غير المحذوفة بقيمها المكتوبة بأنواعها (لتنزيل Excel).</summary>
    public async Task<List<object?[]>> AllValuesAsync(DashboardDataTable t, IReadOnlyList<DashboardDataColumn> columns, CancellationToken ct = default)
    {
        var list = new List<object?[]>();
        await using var c = await _db.OpenConnectionAsync(ct);
        await using var reader = await c.ExecuteReaderAsync(new CommandDefinition(
            $"SELECT {string.Join(", ", columns.Select(x => Q(x.Name)))} FROM {Raw(t)} WHERE [__del] = 0 ORDER BY [__rid]", commandTimeout: 300, cancellationToken: ct));
        while (await reader.ReadAsync(ct))
        {
            var row = new object?[columns.Count];
            for (var i = 0; i < columns.Count; i++) row[i] = reader.IsDBNull(i) ? null : reader.GetValue(i);
            list.Add(row);
        }
        return list;
    }

    // ---- السحب من المصدر (المرحلة 2) ----

    private sealed record SourceColumn(string Name, string Type, string Definition);

    private async Task<List<SourceColumn>> SourceColumnsAsync(DbConnection c, string sourceTable, DbTransaction? tx = null)
    {
        var (schema, name) = Split(sourceTable);
        var rows = await c.QueryAsync<(string Name, string Type, int? Len, byte? Prec, int? Scale, short? DtPrec)>("""
            SELECT COLUMN_NAME, DATA_TYPE, CHARACTER_MAXIMUM_LENGTH, NUMERIC_PRECISION, NUMERIC_SCALE, DATETIME_PRECISION
            FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_SCHEMA = @schema AND TABLE_NAME = @name ORDER BY ORDINAL_POSITION
            """, new { schema, name }, tx);
        return rows.Select(r => new SourceColumn(r.Name, r.Type, r.Type.ToLowerInvariant() switch
        {
            "nvarchar" or "varchar" or "nchar" or "char" or "varbinary" or "binary" => $"{r.Type}({(r.Len is null or -1 ? "MAX" : r.Len.ToString())})",
            "decimal" or "numeric" => $"{r.Type}({r.Prec ?? 18},{r.Scale ?? 0})",
            "datetime2" or "time" or "datetimeoffset" => $"{r.Type}({r.DtPrec ?? 7})",
            _ => r.Type,
        })).ToList();
    }

    /// <summary>بصمة جدول المصدر: عدد الصفوف + مجموع تحقق لكل القيم؛ null إن لم يعد الجدول موجودًا.</summary>
    private async Task<string?> FingerprintAsync(DbConnection c, string sourceTable, CancellationToken ct, DbTransaction? tx = null)
    {
        var q = _db.QualifiedTable(sourceTable);
        try
        {
            var row = await c.QuerySingleAsync<(long C, long? H)>(new CommandDefinition(
                $"SELECT COUNT_BIG(*) AS C, CHECKSUM_AGG(BINARY_CHECKSUM(*)) AS H FROM {q}", transaction: tx, commandTimeout: 120, cancellationToken: ct));
            return $"{row.C}:{row.H}";
        }
        catch (DbException)
        {
            if (tx is not null) return null;
            try { return (await c.ExecuteScalarAsync<long>(new CommandDefinition($"SELECT COUNT_BIG(*) FROM {q}", commandTimeout: 120, cancellationToken: ct))).ToString(); }
            catch (DbException) { return null; }
        }
    }

    /// <summary>هل تغيّر المصدر منذ النسخ أو آخر سحب؟ null = المصدر لم يعد موجودًا.</summary>
    public async Task<bool?> SourceChangedAsync(DashboardDataTable t, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        var now = await FingerprintAsync(c, t.SourceTable, ct);
        if (now is null) return null;
        if (string.IsNullOrEmpty(t.SourceFingerprint))
        {
            // نسخة من قبل المرحلة 2 بلا بصمة: تُعتمد الحالية أساسًا.
            await c.ExecuteAsync($"UPDATE {Meta} SET SourceFingerprint = @now WHERE Id = @Id AND SourceFingerprint IS NULL", new { now, t.Id });
            return false;
        }
        return !string.Equals(now, t.SourceFingerprint, StringComparison.Ordinal);
    }

    public static IReadOnlyList<string> ParseList(string? json)
    {
        if (string.IsNullOrWhiteSpace(json)) return Array.Empty<string>();
        try { return JsonSerializer.Deserialize<List<string>>(json) ?? new(); } catch (JsonException) { return Array.Empty<string>(); }
    }

    public static PullReport? ParseReport(string? json)
    {
        if (string.IsNullOrWhiteSpace(json)) return null;
        try { return JsonSerializer.Deserialize<PullReport>(json); } catch (JsonException) { return null; }
    }

    /// <summary>
    /// الأعمدة التي تصلح مفتاحًا للصف: موجودة في المصدر وفي بيانات اللوحة، وقيمها في المصدر فريدة وبلا فراغ.
    /// <c>Suggested</c> أول ما يشبه اسمه معرّفًا.
    /// </summary>
    public async Task<(IReadOnlyList<string> Candidates, string? Suggested)> KeyCandidatesAsync(DashboardDataTable t, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        var source = await SourceColumnsAsync(c, t.SourceTable);
        var mine = (await ColumnsAsync(c, t)).Select(x => x.Name).ToHashSet(StringComparer.OrdinalIgnoreCase);
        var cols = source.Where(x => mine.Contains(x.Name) && x.Type is not ("float" or "real" or "bit")).Take(60).ToList();
        if (cols.Count == 0) return (Array.Empty<string>(), null);
        var parts = cols.Select((x, i) =>
            $"COUNT_BIG(DISTINCT CAST({Q(x.Name)} AS NVARCHAR(400))) AS D{i}, COUNT_BIG(CASE WHEN {Q(x.Name)} IS NULL THEN 1 END) AS N{i}");
        var row = (IDictionary<string, object>)await c.QuerySingleAsync(new CommandDefinition(
            $"SELECT COUNT_BIG(*) AS T, {string.Join(", ", parts)} FROM {_db.QualifiedTable(t.SourceTable)}", commandTimeout: 120, cancellationToken: ct));
        var total = Convert.ToInt64(row["T"]);
        var list = new List<string>();
        for (var i = 0; i < cols.Count; i++)
            if (total > 0 && Convert.ToInt64(row["D" + i]) == total && Convert.ToInt64(row["N" + i]) == 0) list.Add(cols[i].Name);
        var rx = new System.Text.RegularExpressions.Regex(@"(^|[\s_\-])(id|no|code|key|number|ref)($|[\s_\-])|id$|رقم|كود|معر|مرجع|مفتاح", System.Text.RegularExpressions.RegexOptions.IgnoreCase);
        return (list, list.FirstOrDefault(n => rx.IsMatch(n)) ?? list.FirstOrDefault());
    }

    /// <summary>يحدد مفتاح الصف (أو يلغيه بـ null). يعيد سبب الرفض إن لم يصلح العمود.</summary>
    public async Task<string?> SetKeyAsync(DashboardDataTable t, string? column, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        if (string.IsNullOrWhiteSpace(column))
        {
            await c.ExecuteAsync($"UPDATE {Meta} SET KeyColumn = NULL WHERE Id = @Id", new { t.Id });
            t.KeyColumn = null; return null;
        }
        var (candidates, _) = await KeyCandidatesAsync(t, ct);
        var name = candidates.FirstOrDefault(x => string.Equals(x, column, StringComparison.OrdinalIgnoreCase));
        if (name is null) return $"العمود «{column}» لا يصلح مفتاحًا: قيمه في المصدر مكررة أو فيها فراغات.";
        var dup = await c.ExecuteScalarAsync<long>(new CommandDefinition(
            $"SELECT COUNT_BIG(*) FROM (SELECT {Q(name)} AS K FROM {Raw(t)} WHERE [__state] IN (0, 1) GROUP BY {Q(name)} HAVING COUNT(*) > 1 OR {Q(name)} IS NULL) x",
            commandTimeout: 120, cancellationToken: ct));
        if (dup > 0) return $"العمود «{name}» مكرر أو فارغ في بيانات اللوحة نفسها (ربما بعد تعديل يدوي) فلا يصلح مفتاحًا الآن.";
        await c.ExecuteAsync($"UPDATE {Meta} SET KeyColumn = @name WHERE Id = @Id", new { name, t.Id });
        t.KeyColumn = name; return null;
    }

    private async Task RebuildViewAsync(DbConnection c, DashboardDataTable t, DbTransaction tx)
    {
        var columns = await c.QueryAsync<string>(
            "SELECT COLUMN_NAME FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_SCHEMA = @s AND TABLE_NAME = @n ORDER BY ORDINAL_POSITION",
            new { s = _db.EntitySchema(t.EntityId), n = t.RawName }, tx);
        var list = columns.Where(n => !MetaColumns.Contains(n, StringComparer.OrdinalIgnoreCase)).Select(Q);
        await c.ExecuteAsync($"DROP VIEW IF EXISTS {View(t)}", transaction: tx);
        await c.ExecuteAsync($"CREATE VIEW {View(t)} AS SELECT {string.Join(", ", list)} FROM {Raw(t)} WHERE [__del] = 0", transaction: tx);
    }

    /// <summary>
    /// يسحب بيانات المصدر إلى نسخة اللوحة بقاعدة الدمج: الصف غير المعدَّل يأخذ قيم المصدر؛ المعدَّل يبقى بتعديله، وإن غيّر المصدر
    /// الخلية المعدَّلة نفسها تُعلَّم «تعارض»؛ المضاف يدويًا يبقى؛ المحذوف من المصدر يُحذف إلا المعدَّل فيُعلَّم؛ العمود الجديد يُضاف
    /// والمختفي يبقى بقيمه. بلا مفتاح صف: استبدال كامل لصفوف المصدر، ويُرفض (NeedsForce) إن كان سيمحو تعديلات يدوية ما لم
    /// يُطلب صراحة. التعديل اليدوي لا يُمحى بصمت أبدًا.
    /// </summary>
    public async Task<PullReport> PullAsync(DashboardDataTable t, bool force, CancellationToken ct = default)
    {
        var report = new PullReport { TableId = t.Id, Name = t.SourceName, At = DateTime.UtcNow };
        var gate = LockFor(t.Id);
        await gate.WaitAsync(ct);
        try
        {
            await using var c = (SqlConnection)await _db.OpenConnectionAsync(ct);
            await EnsureRawAsync(c, t);
            var source = await SourceColumnsAsync(c, t.SourceTable);
            if (source.Count == 0) { report.Error = "جدول المصدر لم يعد موجودًا (حُذف الملف أو أُلغي النظام)؛ بيانات اللوحة باقية كما هي."; return report; }
            var src = _db.QualifiedTable(t.SourceTable); var raw = Raw(t);
            var total = await c.ExecuteScalarAsync<long>(new CommandDefinition($"SELECT COUNT_BIG(*) FROM {src}", commandTimeout: 120, cancellationToken: ct));
            if (total > MaxRows) { report.Error = $"المصدر فيه {total:N0} صف، والحد الأقصى لبيانات اللوحة {MaxRows:N0} صف."; return report; }

            var mine = await ColumnsAsync(c, t);
            var mineNames = mine.Select(x => x.Name).ToHashSet(StringComparer.OrdinalIgnoreCase);
            var sourceNames = source.Select(x => x.Name).ToHashSet(StringComparer.OrdinalIgnoreCase);
            var newColumns = source.Where(x => !mineNames.Contains(x.Name)).ToList();
            report.AddedColumns = newColumns.Select(x => x.Name).ToList();
            report.MissingColumns = mine.Where(x => !sourceNames.Contains(x.Name)).Select(x => x.Name).ToList();

            var key = source.FirstOrDefault(x => string.Equals(x.Name, t.KeyColumn, StringComparison.OrdinalIgnoreCase) && mineNames.Contains(x.Name))?.Name;
            if (key is not null)
            {
                var bad = await c.ExecuteScalarAsync<long>(new CommandDefinition(
                    $"SELECT COUNT_BIG(*) FROM (SELECT {Q(key)} AS K FROM {src} GROUP BY {Q(key)} HAVING COUNT(*) > 1 OR {Q(key)} IS NULL) x", commandTimeout: 120, cancellationToken: ct));
                if (bad > 0) { report.Error = $"مفتاح الصف «{key}» صار مكررًا أو فارغًا في المصدر ({bad:N0} قيمة). صحّح المصدر أو اختر مفتاحًا آخر."; return report; }
            }
            report.Mode = key is null ? "replace" : "merge";

            // ما الذي سيُمحى؟ بلا مفتاح: كل تعديل وحذف يدوي. وبأي وضع: صفوف استُبدلت برفع Excel (ليست من المصدر).
            var lost = await c.ExecuteScalarAsync<long>(new CommandDefinition(key is null
                ? $"SELECT COUNT_BIG(*) FROM {raw} WHERE [__state] = 1 OR ([__state] = 0 AND ([__del] = 1 OR ISNULL([__src], N'') <> @name))"
                : $"SELECT COUNT_BIG(*) FROM {raw} WHERE [__state] = 0 AND ISNULL([__src], N'') <> @name", new { name = t.SourceName }, commandTimeout: 120, cancellationToken: ct));
            if (lost > 0 && !force) { report.NeedsForce = true; report.LostEdits = lost; return report; }
            report.LostEdits = lost;

            await using var tx = (SqlTransaction)await c.BeginTransactionAsync(ct);
            try
            {
                foreach (var col in newColumns)
                    await c.ExecuteAsync(new CommandDefinition($"ALTER TABLE {raw} ADD {Q(col.Name)} {col.Definition} NULL", transaction: tx, commandTimeout: 300, cancellationToken: ct));
                var all = source.Select(x => x.Name).ToList();
                var allList = string.Join(", ", all.Select(Q));
                var p = new { name = t.SourceName };

                if (key is null)
                {
                    report.Removed = await c.ExecuteAsync(new CommandDefinition($"DELETE FROM {raw} WHERE [__state] IN (0, 1)", transaction: tx, commandTimeout: 300, cancellationToken: ct));
                    report.Added = await c.ExecuteAsync(new CommandDefinition(
                        $"INSERT INTO {raw} ([__state], [__del], [__src], {allList}) SELECT 0, 0, @name, {string.Join(", ", all.Select(n => "s." + Q(n)))} FROM {src} AS s",
                        p, tx, 300, cancellationToken: ct));
                }
                else
                {
                    var cols = all.Where(n => !string.Equals(n, key, StringComparison.OrdinalIgnoreCase)).ToList();
                    var on = $"r.{Q(key)} = s.{Q(key)}";
                    // صفوف رُفعت بدل المصدر (بموافقة صريحة): تُعامل كصفوف مصدر من الآن.
                    await c.ExecuteAsync(new CommandDefinition($"UPDATE {raw} SET [__src] = @name WHERE [__state] = 0 AND ISNULL([__src], N'') <> @name", p, tx, 300, cancellationToken: ct));
                    if (cols.Count > 0)
                        report.Updated = await c.ExecuteAsync(new CommandDefinition($"""
                            UPDATE r SET {string.Join(", ", cols.Select(n => $"r.{Q(n)} = s.{Q(n)}"))}
                            FROM {raw} AS r JOIN {src} AS s ON {on}
                            WHERE r.[__state] = 0 AND EXISTS (SELECT {string.Join(", ", cols.Select(n => "r." + Q(n)))} EXCEPT SELECT {string.Join(", ", cols.Select(n => "s." + Q(n)))})
                            """, transaction: tx, commandTimeout: 300, cancellationToken: ct));

                    // الصفوف المعدَّلة يدويًا: خلية خلية.
                    var modified = new List<(long Rid, string? Orig, string? Conf, string? Edits, object?[] Mine, object?[] Theirs)>();
                    if (cols.Count > 0)
                    {
                        await using var reader = await c.ExecuteReaderAsync(new CommandDefinition(
                            $"SELECT r.[__rid], r.[__orig], r.[__conf], r.[__edits], {string.Join(", ", cols.Select(n => "r." + Q(n)))}, {string.Join(", ", cols.Select(n => "s." + Q(n)))} " +
                            $"FROM {raw} AS r JOIN {src} AS s ON {on} WHERE r.[__state] = 1", transaction: tx, commandTimeout: 300, cancellationToken: ct));
                        while (await reader.ReadAsync(ct))
                        {
                            var a = new object?[cols.Count]; var b = new object?[cols.Count];
                            for (var i = 0; i < cols.Count; i++)
                            {
                                a[i] = reader.IsDBNull(4 + i) ? null : reader.GetValue(4 + i);
                                b[i] = reader.IsDBNull(4 + cols.Count + i) ? null : reader.GetValue(4 + cols.Count + i);
                            }
                            modified.Add((reader.GetInt64(0), reader.IsDBNull(1) ? null : reader.GetString(1), reader.IsDBNull(2) ? null : reader.GetString(2),
                                reader.IsDBNull(3) ? null : reader.GetString(3), a, b));
                        }
                    }
                    foreach (var m in modified)
                    {
                        var plan = DashboardDataSql.MergeRow(cols, ParseOrig(m.Orig), ParseOrig(m.Conf),
                            m.Mine.Select(DashboardDataSql.Format).ToArray(), m.Theirs.Select(DashboardDataSql.Format).ToArray());
                        var edits = ParseEdits(m.Edits);
                        foreach (var gone in edits.Keys.Where(k => !plan.Original.ContainsKey(k)).ToList()) edits.Remove(gone);
                        var dp = new DynamicParameters(); var sets = new List<string>();
                        foreach (var i in plan.TakeSource) { sets.Add($"{Q(cols[i])} = @v{i}"); dp.Add("v" + i, m.Theirs[i]); }
                        dp.Add("rid", m.Rid); dp.Add("state", plan.Original.Count > 0 ? 1 : 0);
                        dp.Add("orig", plan.Original.Count == 0 ? null : JsonSerializer.Serialize(plan.Original));
                        dp.Add("conf", plan.Conflicts.Count == 0 ? null : JsonSerializer.Serialize(plan.Conflicts));
                        dp.Add("edits", edits.Count == 0 ? null : JsonSerializer.Serialize(edits));
                        sets.AddRange(new[] { "[__state] = @state", "[__orig] = @orig", "[__conf] = @conf", "[__edits] = @edits", "[__gone] = 0" });
                        await c.ExecuteAsync(new CommandDefinition($"UPDATE {raw} SET {string.Join(", ", sets)} WHERE [__rid] = @rid", dp, tx, cancellationToken: ct));
                        if (plan.Conflicts.Count > 0) report.Conflicts++;
                        if (plan.Original.Count > 0) report.Kept++; else report.Updated++;
                    }

                    var exists = $"EXISTS (SELECT 1 FROM {src} AS s WHERE {on})";
                    report.GoneFlagged = await c.ExecuteAsync(new CommandDefinition(
                        $"UPDATE r SET r.[__gone] = 1 FROM {raw} AS r WHERE r.[__state] = 1 AND NOT {exists}", transaction: tx, commandTimeout: 300, cancellationToken: ct));
                    report.Kept += report.GoneFlagged;
                    report.Removed = await c.ExecuteAsync(new CommandDefinition(
                        $"DELETE r FROM {raw} AS r WHERE r.[__state] = 0 AND NOT {exists}", transaction: tx, commandTimeout: 300, cancellationToken: ct));
                    report.Added = await c.ExecuteAsync(new CommandDefinition(
                        $"INSERT INTO {raw} ([__state], [__del], [__src], {allList}) SELECT 0, 0, @name, {string.Join(", ", all.Select(n => "s." + Q(n)))} FROM {src} AS s " +
                        $"WHERE NOT EXISTS (SELECT 1 FROM {raw} AS r WHERE r.[__state] IN (0, 1) AND {on})", p, tx, 300, cancellationToken: ct));
                }

                if (newColumns.Count > 0) await RebuildViewAsync(c, t, tx);
                report.Ok = true;
                var fingerprint = await FingerprintAsync(c, t.SourceTable, ct, tx);
                await c.ExecuteAsync($"""
                    UPDATE {Meta} SET UpdatedAt = SYSUTCDATETIME(), PulledAt = @at, SourceFingerprint = @fingerprint, LastPullJson = @json, GoneColumnsJson = @gone WHERE Id = @Id
                    """, new { at = report.At, fingerprint, json = JsonSerializer.Serialize(report), gone = report.MissingColumns.Count == 0 ? null : JsonSerializer.Serialize(report.MissingColumns), t.Id }, tx);
                await tx.CommitAsync(ct);
                t.PulledAt = report.At; t.SourceFingerprint = fingerprint;
            }
            catch (DbException ex)
            {
                try { await tx.RollbackAsync(CancellationToken.None); } catch (Exception) { }
                report.Ok = false;
                report.Error = "تعذّر السحب ولم يتغيّر شيء في بيانات اللوحة — غالبًا تغيّر نوع عمود في المصدر: " + ex.Message;
            }
            return report;
        }
        finally { gate.Release(); }
    }

    /// <summary>يحسم تعارض خلية: قيمة المصدر (يزول التعديل) أو تعديلي (يصير المصدر الحالي هو «الأصل»).</summary>
    public async Task<bool> ResolveCellAsync(DashboardDataTable t, IReadOnlyList<DashboardDataColumn> columns, long rid, string column, bool takeSource,
        string? userName, CancellationToken ct = default)
    {
        var col = columns.FirstOrDefault(x => string.Equals(x.Name, column, StringComparison.OrdinalIgnoreCase));
        if (col is null) return false;
        await using var c = await _db.OpenConnectionAsync(ct);
        var row = await c.QuerySingleOrDefaultAsync<(long Rid, string? Orig, string? Conf, string? Edits)>(
            $"SELECT [__rid], [__orig], [__conf], [__edits] FROM {Raw(t)} WHERE [__rid] = @rid", new { rid });
        if (row.Rid == 0) return false;
        var orig = new Dictionary<string, string?>(ParseOrig(row.Orig), StringComparer.OrdinalIgnoreCase);
        var conf = new Dictionary<string, string?>(ParseOrig(row.Conf), StringComparer.OrdinalIgnoreCase);
        var edits = new Dictionary<string, CellEdit>(ParseEdits(row.Edits), StringComparer.OrdinalIgnoreCase);
        if (!conf.TryGetValue(col.Name, out var sourceNow)) return false;
        conf.Remove(col.Name);
        var p = new DynamicParameters(); var set = "";
        if (takeSource)
        {
            if (!DashboardDataSql.TryConvert(sourceNow, col.Kind, out var typed, out _)) return false;
            orig.Remove(col.Name); edits.Remove(col.Name);
            set = $"{Q(col.Name)} = @v, "; p.Add("v", typed);
        }
        else orig[col.Name] = sourceNow;
        p.Add("rid", rid); p.Add("state", orig.Count > 0 ? 1 : 0); p.Add("by", userName);
        p.Add("orig", orig.Count == 0 ? null : JsonSerializer.Serialize(orig));
        p.Add("conf", conf.Count == 0 ? null : JsonSerializer.Serialize(conf));
        p.Add("edits", edits.Count == 0 ? null : JsonSerializer.Serialize(edits));
        await c.ExecuteAsync($"UPDATE {Raw(t)} SET {set}[__state] = @state, [__orig] = @orig, [__conf] = @conf, [__edits] = @edits, [__at] = SYSUTCDATETIME(), [__by] = @by WHERE [__rid] = @rid", p);
        await TouchAsync(c, t);
        return true;
    }

    /// <summary>صف معدَّل حُذف من المصدر: يُحذف نهائيًا، أو يبقى صفًا يدويًا خاصًا باللوحة.</summary>
    public async Task<bool> ResolveGoneAsync(DashboardDataTable t, long rid, bool keep, string? userName, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        var n = keep
            ? await c.ExecuteAsync($"UPDATE {Raw(t)} SET [__gone] = 0, [__state] = 2, [__orig] = NULL, [__edits] = NULL, [__conf] = NULL, [__src] = @src, [__at] = SYSUTCDATETIME(), [__by] = @by WHERE [__rid] = @rid AND [__gone] = 1",
                new { rid, src = ManualSource, by = userName })
            : await c.ExecuteAsync($"DELETE FROM {Raw(t)} WHERE [__rid] = @rid AND [__gone] = 1", new { rid });
        if (n > 0) await TouchAsync(c, t);
        return n > 0;
    }
}
