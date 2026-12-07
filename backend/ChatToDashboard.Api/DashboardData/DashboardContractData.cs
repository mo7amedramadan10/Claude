using System.Data.Common;
using System.Text.Json;
using ChatToDashboard.Api.Data;
using ChatToDashboard.Api.Semantics;
using ChatToDashboard.Api.Templates;
using Dapper;

namespace ChatToDashboard.Api.DashboardData;

/// <summary>
/// جدول من جداول صفحة بيانات النموذج داخل لوحة بعينها: أعمدته ثابتة من عقد النموذج، ويُملأ من جدول مصدر بربط
/// كل عمود في العقد بعمود في المصدر (أو بلا مقابل فيبقى فارغًا).
/// </summary>
public class DashboardContractTable
{
    public string Id { get; set; } = "";
    public string HistoryId { get; set; } = "";
    public string? EntityId { get; set; }
    public string? OrganizationId { get; set; }
    public string TemplateId { get; set; } = "";
    /// <summary>مفتاح الجدول في العقد (orders، targets…).</summary>
    public string TableKey { get; set; } = "";
    /// <summary>الجدول الفعلي في مخطط الكيان (dct_…).</summary>
    public string PhysName { get; set; } = "";
    /// <summary>جدول المصدر بالاسم المعروض (ent_x.T)، أو null قبل الربط.</summary>
    public string? SourceTable { get; set; }
    public string? SourceName { get; set; }
    /// <summary>JSON: عمود العقد ← عمود المصدر (أو null).</summary>
    public string MappingJson { get; set; } = "{}";
    public long Rows { get; set; }
    public DateTime? FilledAt { get; set; }
    public string? UpdatedBy { get; set; }
    public DateTime UpdatedAt { get; set; }

    public Dictionary<string, string?> Mapping() =>
        string.IsNullOrWhiteSpace(MappingJson) ? new() :
        (JsonSerializer.Deserialize<Dictionary<string, string?>>(MappingJson) ?? new());
}

/// <summary>عمود في جدول مصدر مرشّح، بنوعه ومعناه من طبقة المعنى.</summary>
public record ContractSourceColumn(string Name, string Kind, string? Concept);

public record ContractSourceTable(string Table, string Name, IReadOnlyList<ContractSourceColumn> Columns);

public record ContractSuggestion(string? SourceTable, Dictionary<string, string?> Mapping, int Matched);

/// <summary>
/// اقتراح الربط حتميًا بلا موديل: لكل عمود في العقد أفضل عمود في المصدر — تطابق الاسم الموحَّد أولًا، ثم تطابق المعنى
/// (مفهوم طبقة المعنى للعمود أو تخمينه من الاسم) — بشرط توافق النوع، وكل عمود مصدر يُستخدم مرة واحدة.
/// </summary>
public static class ContractMatcher
{
    /// <summary>هل يصلح عمود مصدر بنوعه لعمود عقد بنوعه؟ النصي يقبل أي شيء.</summary>
    internal static bool Compatible(string contractType, string sourceKind) => contractType switch
    {
        "number" => sourceKind is "number" or "integer",
        "date" => sourceKind is "date" or "text",
        _ => true,
    };

    private static string? ConceptOf(string name, string? stored) =>
        !string.IsNullOrWhiteSpace(stored) ? stored : ConceptCatalog.GuessFromName(name)?.Concept.Id;

    internal static int Score(TemplateDataColumn c, ContractSourceColumn s)
    {
        if (!Compatible(c.Type, s.Kind)) return 0;
        if (ConceptCatalog.Normalize(c.Name) == ConceptCatalog.Normalize(s.Name)) return 3;
        var want = ConceptOf(c.Name, c.Concept);
        var have = ConceptOf(s.Name, s.Concept);
        if (want is not null && have is not null && want == have) return 2;
        return 0;
    }

    /// <summary>ربط أعمدة جدول عقد بجدول مصدر واحد. الناتج يحمل كل أعمدة العقد (null لما لا مقابل له).</summary>
    public static (Dictionary<string, string?> Mapping, int Matched) MapColumns(TemplateDataTable table, ContractSourceTable source)
    {
        var pairs = new List<(int Score, int Ci, int Si)>();
        for (var i = 0; i < table.Columns.Count; i++)
            for (var j = 0; j < source.Columns.Count; j++)
            {
                var sc = Score(table.Columns[i], source.Columns[j]);
                if (sc > 0) pairs.Add((sc, i, j));
            }
        var mapping = table.Columns.ToDictionary(c => c.Name, _ => (string?)null);
        var usedC = new HashSet<int>(); var usedS = new HashSet<int>();
        foreach (var p in pairs.OrderByDescending(p => p.Score).ThenBy(p => p.Ci).ThenBy(p => p.Si))
        {
            if (usedC.Contains(p.Ci) || usedS.Contains(p.Si)) continue;
            usedC.Add(p.Ci); usedS.Add(p.Si);
            mapping[table.Columns[p.Ci].Name] = source.Columns[p.Si].Name;
        }
        return (mapping, usedC.Count);
    }

    /// <summary>أقل عدد أعمدة مطابقة ليُقترح جدول: عمودان (أو ثلث الأعمدة إن زاد)، وجدول العقد ذو العمود الواحد يكفيه واحد.
    /// عمود واحد مشترك (مثل «المنطقة») لا يجعل ملف المبيعات مصدرًا لجدول المستهدفات.</summary>
    internal static int MinMatches(int columns) => Math.Min(columns, Math.Max(2, (columns + 2) / 3));

    /// <summary>أفضل جدول مصدر لجدول العقد (أكثرها أعمدة مطابقة)، وإلا بلا مصدر.</summary>
    public static ContractSuggestion Suggest(TemplateDataTable table, IReadOnlyList<ContractSourceTable> sources)
    {
        ContractSuggestion best = new(null, table.Columns.ToDictionary(c => c.Name, _ => (string?)null), 0);
        foreach (var s in sources)
        {
            var (m, n) = MapColumns(table, s);
            if (n > best.Matched && n >= MinMatches(table.Columns.Count)) best = new ContractSuggestion(s.Table, m, n);
        }
        return best;
    }

    /// <summary>نوع العمود الفعلي في جدول العقد.</summary>
    internal static string SqlType(string type) => type switch
    {
        "number" => "FLOAT",
        "date" => "DATE",
        _ => "NVARCHAR(1000)",
    };

    /// <summary>تعبير القراءة من عمود المصدر بنوع العقد؛ ما لا يتحوّل يصير NULL.</summary>
    internal static string ReadExpr(string type, string quotedSource) => type switch
    {
        "number" => $"TRY_CONVERT(FLOAT, {quotedSource})",
        "date" => $"TRY_CONVERT(DATE, {quotedSource})",
        _ => $"LEFT(TRY_CONVERT(NVARCHAR(4000), {quotedSource}), 1000)",
    };
}

/// <summary>
/// تخزين جداول صفحة بيانات النموذج لكل لوحة: فهرس <c>dbo.DashboardContractTables</c> وجدول فعلي لكل جدول عقد في مخطط
/// الكيان (<c>dct_…</c>) بأعمدة العقد بأسمائها وأنواعها. الملء يعيد بناء الجدول من المصدر كاملًا (المصدر يُقرأ فقط).
/// هذه الجداول ليست في «البيانات» ولا يراها الموديل (لا تُسجَّل في كتالوج المصادر).
/// </summary>
public class DashboardContractStore
{
    public const string PhysPrefix = "dct_";
    private const string Meta = "[dbo].[DashboardContractTables]";
    private readonly DataStore _db;
    private bool _ready;
    private readonly SemaphoreSlim _gate = new(1, 1);

    public DashboardContractStore(DataStore db) => _db = db;

    private async Task EnsureSchemaAsync(CancellationToken ct)
    {
        if (_ready) return;
        await _gate.WaitAsync(ct);
        try
        {
            if (_ready) return;
            await using var c = await _db.OpenConnectionAsync(ct);
            await c.ExecuteAsync($"""
                IF OBJECT_ID('dbo.DashboardContractTables') IS NULL
                CREATE TABLE {Meta} (
                    Id NVARCHAR(32) NOT NULL PRIMARY KEY,
                    HistoryId NVARCHAR(64) NOT NULL,
                    EntityId NVARCHAR(64) NULL,
                    OrganizationId NVARCHAR(64) NULL,
                    TemplateId NVARCHAR(128) NOT NULL,
                    TableKey NVARCHAR(64) NOT NULL,
                    PhysName NVARCHAR(128) NOT NULL,
                    SourceTable NVARCHAR(400) NULL,
                    SourceName NVARCHAR(400) NULL,
                    MappingJson NVARCHAR(MAX) NOT NULL,
                    Rows BIGINT NOT NULL,
                    FilledAt DATETIME2 NULL,
                    UpdatedBy NVARCHAR(200) NULL,
                    UpdatedAt DATETIME2 NOT NULL
                );
                IF NOT EXISTS (SELECT 1 FROM sys.indexes WHERE name = 'IX_DashboardContractTables_History')
                    CREATE INDEX IX_DashboardContractTables_History ON {Meta} (HistoryId);
                """);
            _ready = true;
        }
        finally { _gate.Release(); }
    }

    private static string Q(string identifier) => $"[{identifier.Replace("]", "]]")}]";
    private string Phys(DashboardContractTable t) => $"{Q(_db.EntitySchema(t.EntityId))}.{Q(t.PhysName)}";

    public async Task<IReadOnlyList<DashboardContractTable>> ListForHistoryAsync(string historyId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return (await c.QueryAsync<DashboardContractTable>($"SELECT * FROM {Meta} WHERE HistoryId = @historyId", new { historyId })).ToList();
    }

    /// <summary>كل جداول صفحات البيانات في كيان (لتسجيلها معروفةً في فحص صلاحيات الاستعلام).</summary>
    public async Task<IReadOnlyList<DashboardContractTable>> ListForEntityAsync(string? entityId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return (await c.QueryAsync<DashboardContractTable>(
            $"SELECT * FROM {Meta} WHERE (@entityId IS NULL AND EntityId IS NULL) OR EntityId = @entityId", new { entityId })).ToList();
    }

    /// <summary>اسم الجدول كما يظهر في كتالوج الكيان («ent_x.dct_y») — قيمة <c>query.table</c> للعنصر.</summary>
    public string DisplayName(DashboardContractTable t) => _db.DisplayTable(t.EntityId, t.PhysName);

    /// <summary>الاسم المؤهَّل بين أقواس للاستعمال داخل جمل SQL.</summary>
    public string QualifiedName(DashboardContractTable t) => Phys(t);

    /// <summary>القيم المميزة لعمود (خيارات فلتر)، حتى <paramref name="limit"/> قيمة.</summary>
    public async Task<List<string>> DistinctAsync(DashboardContractTable t, string column, int limit, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        var q = Q(column);
        var values = await c.QueryAsync<string?>(new CommandDefinition(
            $"SELECT DISTINCT TOP ({Math.Clamp(limit, 1, 200)}) CONVERT(NVARCHAR(400), {q}) AS v FROM {Phys(t)} WHERE {q} IS NOT NULL ORDER BY v",
            cancellationToken: ct));
        return values.Where(v => !string.IsNullOrWhiteSpace(v)).Select(v => v!).ToList();
    }

    /// <summary>يحفظ ربط جدول العقد ويعيد ملأه من المصدر. ربط بلا جدول مصدر = جدول فارغ بأعمدة العقد.</summary>
    public async Task<DashboardContractTable> SaveAndFillAsync(DashboardContractTable? existing, string historyId, string? entityId,
        string? organizationId, string templateId, TemplateDataTable table, string? sourceTable, string? sourceName,
        Dictionary<string, string?> mapping, string? userName, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        var t = existing ?? new DashboardContractTable
        {
            Id = Guid.NewGuid().ToString("N")[..12], HistoryId = historyId, EntityId = entityId, OrganizationId = organizationId,
            TemplateId = templateId, TableKey = table.Key,
        };
        if (string.IsNullOrWhiteSpace(t.PhysName)) t.PhysName = PhysPrefix + t.Id;
        var clean = table.Columns.ToDictionary(col => col.Name,
            col => mapping.TryGetValue(col.Name, out var v) && !string.IsNullOrWhiteSpace(v) && sourceTable is not null ? v : null);
        t.SourceTable = sourceTable; t.SourceName = sourceTable is null ? null : sourceName;
        t.MappingJson = JsonSerializer.Serialize(clean);
        t.UpdatedBy = userName; t.UpdatedAt = DateTime.UtcNow;

        await using var c = await _db.OpenConnectionAsync(ct);
        await using var tx = await c.BeginTransactionAsync(ct);
        await c.ExecuteAsync(new CommandDefinition($"DROP TABLE IF EXISTS {Phys(t)}", transaction: tx, cancellationToken: ct));
        var cols = string.Join(", ", table.Columns.Select(col => $"{Q(col.Name)} {ContractMatcher.SqlType(col.Type)} NULL"));
        await c.ExecuteAsync(new CommandDefinition(
            $"CREATE TABLE {Phys(t)} ([__rid] BIGINT IDENTITY(1,1) NOT NULL PRIMARY KEY, {cols})", transaction: tx, cancellationToken: ct));
        long rows = 0;
        var mapped = table.Columns.Where(col => clean[col.Name] is not null).ToList();
        if (sourceTable is not null && mapped.Count > 0)
        {
            var into = string.Join(", ", mapped.Select(col => Q(col.Name)));
            var read = string.Join(", ", mapped.Select(col => ContractMatcher.ReadExpr(col.Type, "s." + Q(clean[col.Name]!))));
            rows = await c.ExecuteAsync(new CommandDefinition(
                $"INSERT INTO {Phys(t)} ({into}) SELECT TOP ({DashboardDataStore.MaxRows}) {read} FROM {_db.QualifiedTable(sourceTable)} AS s",
                transaction: tx, commandTimeout: 300, cancellationToken: ct));
            t.FilledAt = DateTime.UtcNow;
        }
        else t.FilledAt = null;
        t.Rows = rows;
        if (existing is null)
            await c.ExecuteAsync(new CommandDefinition($"""
                INSERT INTO {Meta} (Id, HistoryId, EntityId, OrganizationId, TemplateId, TableKey, PhysName, SourceTable, SourceName, MappingJson, Rows, FilledAt, UpdatedBy, UpdatedAt)
                VALUES (@Id, @HistoryId, @EntityId, @OrganizationId, @TemplateId, @TableKey, @PhysName, @SourceTable, @SourceName, @MappingJson, @Rows, @FilledAt, @UpdatedBy, @UpdatedAt)
                """, t, transaction: tx, cancellationToken: ct));
        else
            await c.ExecuteAsync(new CommandDefinition($"""
                UPDATE {Meta} SET SourceTable = @SourceTable, SourceName = @SourceName, MappingJson = @MappingJson, Rows = @Rows,
                    FilledAt = @FilledAt, UpdatedBy = @UpdatedBy, UpdatedAt = @UpdatedAt, PhysName = @PhysName WHERE Id = @Id
                """, t, transaction: tx, cancellationToken: ct));
        await tx.CommitAsync(ct);
        return t;
    }

    /// <summary>صفحة من صفوف جدول العقد (القيم نصوصًا بأسماء أعمدة العقد).</summary>
    public async Task<List<Dictionary<string, object?>>> RowsAsync(DashboardContractTable t, TemplateDataTable table, int offset, int limit, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        var exists = await c.ExecuteScalarAsync<int>("SELECT CASE WHEN OBJECT_ID(@n) IS NULL THEN 0 ELSE 1 END", new { n = Phys(t) });
        if (exists == 0) return new();
        var cols = string.Join(", ", table.Columns.Select(col => Q(col.Name)));
        var rows = await c.QueryAsync(new CommandDefinition(
            $"SELECT {cols} FROM {Phys(t)} ORDER BY [__rid] OFFSET @offset ROWS FETCH NEXT @limit ROWS ONLY",
            new { offset = Math.Max(0, offset), limit = Math.Clamp(limit, 1, 500) }, cancellationToken: ct));
        return rows.Select(r => ((IDictionary<string, object?>)r).ToDictionary(kv => kv.Key, kv => kv.Value)).ToList();
    }

    public async Task DeleteAsync(DashboardContractTable t, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        try { await c.ExecuteAsync($"DROP TABLE IF EXISTS {Phys(t)}"); } catch (DbException) { }
        await c.ExecuteAsync($"DELETE FROM {Meta} WHERE Id = @Id", new { t.Id });
    }

    public async Task DeleteForHistoryAsync(string historyId, CancellationToken ct = default)
    {
        foreach (var t in await ListForHistoryAsync(historyId, ct)) await DeleteAsync(t, ct);
    }

    /// <summary>عند الإقلاع ومسح السجل: يحذف جداول لوحات لم تعد موجودة.</summary>
    public async Task<int> CleanupOrphansAsync(CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        if (await c.ExecuteScalarAsync<int>("SELECT CASE WHEN OBJECT_ID('dbo.DashboardContractTables') IS NULL OR OBJECT_ID('dbo.DashboardHistory') IS NULL THEN 0 ELSE 1 END") == 0) return 0;
        var orphans = (await c.QueryAsync<DashboardContractTable>(
            $"SELECT * FROM {Meta} d WHERE NOT EXISTS (SELECT 1 FROM [dbo].[DashboardHistory] h WHERE h.Id = d.HistoryId)")).ToList();
        foreach (var t in orphans) await DeleteAsync(t, ct);
        return orphans.Count;
    }
}
