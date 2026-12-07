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
}

public record DashboardDataColumn(string Name, string Kind, string SqlType);

public record DashboardDataCounts(long Total, long Modified, long Added, long Deleted)
{
    /// <summary>عدد الصفوف التي مسّها تعديل يدوي بأي شكل.</summary>
    public long Edits => Modified + Added + Deleted;
}

public record DashboardDataRow(long Rid, int State, bool Deleted, string? Source, DateTime? At, string? By,
    IReadOnlyList<string?> Values, IReadOnlyDictionary<string, string?> Original, IReadOnlyDictionary<string, CellEdit> Edits);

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
    private static readonly string[] MetaColumns = { "__rid", "__state", "__del", "__src", "__orig", "__edits", "__at", "__by" };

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
        return (await c.QueryAsync<DashboardDataTable>($"SELECT * FROM {Meta} WHERE HistoryId = @historyId ORDER BY CreatedAt, Id", new { historyId })).ToList();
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
        return await c.QuerySingleOrDefaultAsync<DashboardDataTable>($"SELECT * FROM {Meta} WHERE Id = @id", new { id });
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
                       CAST(NULL AS DATETIME2) AS [__at], CAST(NULL AS NVARCHAR(200)) AS [__by], s.*
                INTO {Raw(t)} FROM {_db.QualifiedTable(sourceTable)} AS s
                """, new { src = sourceName }, commandTimeout: 300, cancellationToken: ct));
            await c.ExecuteAsync(new CommandDefinition(
                $"ALTER TABLE {Raw(t)} ADD CONSTRAINT {Q("PK_" + t.RawName)} PRIMARY KEY ([__rid])", commandTimeout: 300, cancellationToken: ct));
            var columns = await ColumnsAsync(c, t);
            if (columns.Count == 0) throw new InvalidOperationException("جدول المصدر بلا أعمدة.");
            await c.ExecuteAsync(new CommandDefinition(
                $"CREATE VIEW {View(t)} AS SELECT {string.Join(", ", columns.Select(x => Q(x.Name)))} FROM {Raw(t)} WHERE [__del] = 0", cancellationToken: ct));
            await c.ExecuteAsync($"""
                INSERT INTO {Meta} (Id, HistoryId, EntityId, OrganizationId, SourceTable, SourceName, ViewName, RawName, CreatedBy, CreatedAt, UpdatedAt)
                VALUES (@Id, @HistoryId, @EntityId, @OrganizationId, @SourceTable, @SourceName, @ViewName, @RawName, @CreatedBy, @CreatedAt, @UpdatedAt)
                """, t);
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
        var r = await c.QuerySingleAsync<(long Total, long Modified, long Added, long Deleted)>(new CommandDefinition($"""
            SELECT COUNT_BIG(CASE WHEN [__del] = 0 THEN 1 END),
                   COUNT_BIG(CASE WHEN [__del] = 0 AND [__state] = 1 THEN 1 END),
                   COUNT_BIG(CASE WHEN [__del] = 0 AND [__state] = 2 THEN 1 END),
                   COUNT_BIG(CASE WHEN [__del] = 1 THEN 1 END)
            FROM {Raw(t)}
            """, commandTimeout: 120, cancellationToken: ct));
        return new DashboardDataCounts(r.Total, r.Modified, r.Added, r.Deleted);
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
            $"SELECT [__rid], [__state], [__del], [__src], [__orig], [__edits], [__at], [__by], {string.Join(", ", columns.Select(x => Q(x.Name)))} " +
            $"FROM {Raw(t)} WHERE {where} ORDER BY [__rid] OFFSET @o ROWS FETCH NEXT @n ROWS ONLY", p, commandTimeout: 120, cancellationToken: ct));
        while (await reader.ReadAsync(ct))
        {
            var values = new string?[columns.Count];
            for (var i = 0; i < columns.Count; i++) values[i] = reader.IsDBNull(8 + i) ? null : DashboardDataSql.Format(reader.GetValue(8 + i));
            list.Add(new DashboardDataRow(reader.GetInt64(0), Convert.ToInt32(reader.GetValue(1)), reader.GetBoolean(2),
                reader.IsDBNull(3) ? null : reader.GetString(3), reader.IsDBNull(6) ? null : reader.GetDateTime(6), reader.IsDBNull(7) ? null : reader.GetString(7),
                values, ParseOrig(reader.IsDBNull(4) ? null : reader.GetString(4)), ParseEdits(reader.IsDBNull(5) ? null : reader.GetString(5))));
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
            $"SELECT [__state] AS S, [__orig] AS O, [__edits] AS E, {string.Join(", ", targets.Select((x, i) => $"{Q(x.Name)} AS C{i}"))} FROM {Raw(t)} WHERE [__rid] = @rid", new { rid });
        if (row is null) return false;
        var dict = (IDictionary<string, object>)row;
        var state = Convert.ToInt32(dict["S"]);
        var orig = new Dictionary<string, string?>(ParseOrig(dict["O"] as string), StringComparer.OrdinalIgnoreCase);
        var edits = new Dictionary<string, CellEdit>(ParseEdits(dict["E"] as string), StringComparer.OrdinalIgnoreCase);
        var now = DateTime.UtcNow;
        var p = new DynamicParameters(); var sets = new List<string>();
        for (var i = 0; i < targets.Count; i++)
        {
            var col = targets[i];
            var current = DashboardDataSql.Format(dict["C" + i]);
            var next = DashboardDataSql.Format(typedValues[col.Name]);
            if (current == next) continue;
            if (state != 2)
            {
                if (!orig.ContainsKey(col.Name)) orig[col.Name] = current;
                if (orig[col.Name] == next) { orig.Remove(col.Name); edits.Remove(col.Name); }
                else edits[col.Name] = new CellEdit(userName, now);
            }
            sets.Add($"{Q(col.Name)} = @v{i}");
            p.Add("v" + i, typedValues[col.Name]);
        }
        if (sets.Count == 0) return true;
        if (state != 2) state = orig.Count > 0 ? 1 : 0;
        p.Add("rid", rid); p.Add("state", state); p.Add("by", userName); p.Add("at", now);
        p.Add("orig", orig.Count == 0 ? null : JsonSerializer.Serialize(orig));
        p.Add("edits", edits.Count == 0 ? null : JsonSerializer.Serialize(edits));
        await c.ExecuteAsync($"UPDATE {Raw(t)} SET {string.Join(", ", sets)}, [__state] = @state, [__orig] = @orig, [__edits] = @edits, [__at] = @at, [__by] = @by WHERE [__rid] = @rid", p);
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
}
