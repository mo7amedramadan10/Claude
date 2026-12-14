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
    /// <summary>«manual» = البيانات تُكتب يدويًا أو تُرفع من Excel في صفحة البيانات نفسها (بلا مصدر)، وإلا null = من مصدر.</summary>
    public string? Mode { get; set; }

    public const string ManualMode = "manual";
    public bool IsManual => Mode == ManualMode;
    /// <summary>هل يمكن حساب العناصر من هذا الجدول: مربوط بمصدر أو مكتوب يدويًا.</summary>
    public bool IsReady => SourceTable is not null || IsManual;

    /// <summary>JSON: عمود العقد ← (قيمة في المصدر ← القيمة المعتمدة في النموذج، أو null = تبقى كما هي عمدًا).</summary>
    public string? ValueMapJson { get; set; }

    public Dictionary<string, Dictionary<string, string?>> ValueMaps()
    {
        if (string.IsNullOrWhiteSpace(ValueMapJson)) return new(StringComparer.Ordinal);
        try { return JsonSerializer.Deserialize<Dictionary<string, Dictionary<string, string?>>>(ValueMapJson) ?? new(StringComparer.Ordinal); }
        catch (JsonException) { return new(StringComparer.Ordinal); }
    }

    public Dictionary<string, string?> Mapping() =>
        string.IsNullOrWhiteSpace(MappingJson) ? new() :
        (JsonSerializer.Deserialize<Dictionary<string, string?>>(MappingJson) ?? new());

    /// <summary>JSON: المصادر الإضافية بعد المصدر الأول (جدول العقد قد تجتمع صفوفه من أكثر من ملف) — كل منها بربط أعمدته وعدد صفوفه.</summary>
    public string? ExtraSourcesJson { get; set; }

    public List<ContractTableSource> ExtraSources()
    {
        if (string.IsNullOrWhiteSpace(ExtraSourcesJson)) return new();
        try { return JsonSerializer.Deserialize<List<ContractTableSource>>(ExtraSourcesJson) ?? new(); }
        catch (JsonException) { return new(); }
    }

    /// <summary>كل مصادر الجدول بالترتيب (الأول هو المحفوظ في SourceTable)، وصفوف الأول = الإجمالي ناقص صفوف الإضافية.</summary>
    public List<ContractTableSource> Sources()
    {
        var list = new List<ContractTableSource>();
        if (SourceTable is null || IsManual) return list;
        var extra = ExtraSources();
        list.Add(new ContractTableSource(SourceTable, SourceName ?? SourceTable, Mapping(), Math.Max(0, Rows - extra.Sum(e => e.Rows))));
        list.AddRange(extra);
        return list;
    }

    /// <summary>هل لعمود العقد مقابل في أي مصدر (أو الجدول مكتوب يدويًا فكل أعمدته متاحة).</summary>
    public bool HasColumn(string column) =>
        IsManual || Sources().Any(s => s.Mapping.TryGetValue(column, out var v) && !string.IsNullOrWhiteSpace(v));

    /// <summary>أسماء المصادر مجتمعة للعرض («المبيعات 2025، المبيعات 2026»).</summary>
    public string? SourceNames => Sources() is { Count: > 0 } s ? string.Join("، ", s.Select(x => x.Name)) : null;
}

/// <summary>مصدر واحد من مصادر جدول العقد: جدول الملف واسمه وربط أعمدة العقد بأعمدته، وعدد الصفوف التي جاءت منه في آخر ملء.</summary>
public record ContractTableSource(
    [property: System.Text.Json.Serialization.JsonPropertyName("table")] string Table,
    [property: System.Text.Json.Serialization.JsonPropertyName("name")] string Name,
    [property: System.Text.Json.Serialization.JsonPropertyName("mapping")] Dictionary<string, string?> Mapping,
    [property: System.Text.Json.Serialization.JsonPropertyName("rows")] long Rows = 0);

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

    // التوحيد والتخمين من الاسم مكلفان (قواعد مرادفات لكل مفهوم)، والاقتراح يقارن كل عمود عقد بكل عمود في كل ملف — فكانت
    // صفحة البيانات تأخذ ثوانٍ في كيان بملفات كثيرة (2026-12-09). النتيجة تُحفظ لكل اسم مرة واحدة (حد أقصى ثم تُفرَّغ).
    private static readonly System.Collections.Concurrent.ConcurrentDictionary<string, (string Norm, string? Guess)> NameMemo = new(StringComparer.Ordinal);
    private const int NameMemoLimit = 50_000;

    private static (string Norm, string? Guess) NameInfo(string name)
    {
        if (NameMemo.TryGetValue(name, out var v)) return v;
        if (NameMemo.Count >= NameMemoLimit) NameMemo.Clear();
        v = (ConceptCatalog.Normalize(name), ConceptCatalog.GuessFromName(name)?.Concept.Id);
        NameMemo[name] = v;
        return v;
    }

    private static string? ConceptOf(string name, string? stored) =>
        !string.IsNullOrWhiteSpace(stored) ? stored : NameInfo(name).Guess;

    internal static int Score(TemplateDataColumn c, ContractSourceColumn s)
    {
        if (!Compatible(c.Type, s.Kind)) return 0;
        if (NameInfo(c.Name).Norm == NameInfo(s.Name).Norm) return 3;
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
                IF COL_LENGTH('dbo.DashboardContractTables', 'Mode') IS NULL
                    ALTER TABLE {Meta} ADD Mode NVARCHAR(16) NULL;
                IF COL_LENGTH('dbo.DashboardContractTables', 'ValueMapJson') IS NULL
                    ALTER TABLE {Meta} ADD ValueMapJson NVARCHAR(MAX) NULL;
                IF COL_LENGTH('dbo.DashboardContractTables', 'ExtraSourcesJson') IS NULL
                    ALTER TABLE {Meta} ADD ExtraSourcesJson NVARCHAR(MAX) NULL;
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

    /// <summary>أصغر وأكبر قيمة في عمود (تاريخ yyyy-MM-dd أو رقم) — لحدود فلتر المدى؛ null بلا قيم.</summary>
    public async Task<(string Min, string Max)?> RangeAsync(DashboardContractTable t, string column, bool date, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        var q = Q(column);
        var expr = date ? $"CONVERT(NVARCHAR(10), MIN({q}), 23), CONVERT(NVARCHAR(10), MAX({q}), 23)"
                        : $"CONVERT(NVARCHAR(40), MIN({q})), CONVERT(NVARCHAR(40), MAX({q}))";
        var row = await c.QueryFirstOrDefaultAsync<(string? Min, string? Max)>(new CommandDefinition(
            $"SELECT {expr} FROM {Phys(t)}", cancellationToken: ct));
        if (string.IsNullOrWhiteSpace(row.Min) || string.IsNullOrWhiteSpace(row.Max)) return null;
        return (row.Min!, row.Max!);
    }

    /// <summary>يحفظ ربط جدول العقد ويعيد ملأه من المصدر. ربط بلا جدول مصدر = جدول فارغ بأعمدة العقد.</summary>
    public async Task<DashboardContractTable> SaveAndFillAsync(DashboardContractTable? existing, string historyId, string? entityId,
        string? organizationId, string templateId, TemplateDataTable table, string? sourceTable, string? sourceName,
        Dictionary<string, string?> mapping, string? userName, CancellationToken ct = default, IReadOnlyList<ContractTableSource>? extras = null)
    {
        await EnsureSchemaAsync(ct);
        // المصادر الإضافية: null = تبقى كما هي (تغيير المصدر الأول أو إعادة الملء لا تمسحها)؛ فكّ الربط يمسحها كلها.
        var keep = extras ?? existing?.ExtraSources() ?? new List<ContractTableSource>();
        var t = existing ?? new DashboardContractTable
        {
            Id = Guid.NewGuid().ToString("N")[..12], HistoryId = historyId, EntityId = entityId, OrganizationId = organizationId,
            TemplateId = templateId, TableKey = table.Key,
        };
        if (string.IsNullOrWhiteSpace(t.PhysName)) t.PhysName = PhysPrefix + t.Id;
        var clean = table.Columns.ToDictionary(col => col.Name,
            col => mapping.TryGetValue(col.Name, out var v) && !string.IsNullOrWhiteSpace(v) && sourceTable is not null ? v : null);
        t.SourceTable = sourceTable; t.SourceName = sourceTable is null ? null : sourceName;
        t.Mode = null;
        t.MappingJson = JsonSerializer.Serialize(clean);
        t.UpdatedBy = userName; t.UpdatedAt = DateTime.UtcNow;

        await using var c = await _db.OpenConnectionAsync(ct);
        // كيان بلا ملفات مرفوعة بعد ليس له مخطط بيانات — يُنشأ هنا (وإلا فشل إنشاء جدول الصفحة)
        await _db.CreateEntitySchemaIfMissingAsync(c, t.EntityId, null, ct);
        await using var tx = await c.BeginTransactionAsync(ct);
        await c.ExecuteAsync(new CommandDefinition($"DROP TABLE IF EXISTS {Phys(t)}", transaction: tx, cancellationToken: ct));
        var cols = string.Join(", ", table.Columns.Select(col => $"{Q(col.Name)} {ContractMatcher.SqlType(col.Type)} NULL"));
        await c.ExecuteAsync(new CommandDefinition(
            $"CREATE TABLE {Phys(t)} ([__rid] BIGINT IDENTITY(1,1) NOT NULL PRIMARY KEY, {cols})", transaction: tx, cancellationToken: ct));
        long rows = 0;
        // كل مصدر يُضاف بصفوفه بربط أعمدته (صفوف الملفات تجتمع تحت بعضها في جدول العقد)
        async Task<long> FillFrom(string table0, Dictionary<string, string?> map)
        {
            var mapped = table.Columns.Where(col => map.GetValueOrDefault(col.Name) is not null).ToList();
            if (mapped.Count == 0) return 0;
            var into = string.Join(", ", mapped.Select(col => Q(col.Name)));
            var read = string.Join(", ", mapped.Select(col => ContractMatcher.ReadExpr(col.Type, "s." + Q(map[col.Name]!))));
            return await c.ExecuteAsync(new CommandDefinition(
                $"INSERT INTO {Phys(t)} ({into}) SELECT TOP ({DashboardDataStore.MaxRows}) {read} FROM {_db.QualifiedTable(table0)} AS s",
                transaction: tx, commandTimeout: 300, cancellationToken: ct));
        }
        var extraOut = new List<ContractTableSource>();
        if (sourceTable is not null)
        {
            rows += await FillFrom(sourceTable, clean);
            foreach (var e in keep)
            {
                if (string.Equals(e.Table, sourceTable, StringComparison.OrdinalIgnoreCase) || extraOut.Any(x => string.Equals(x.Table, e.Table, StringComparison.OrdinalIgnoreCase))) continue;
                var em = table.Columns.ToDictionary(col => col.Name, col => e.Mapping.GetValueOrDefault(col.Name) is { } v && !string.IsNullOrWhiteSpace(v) ? v : null);
                var n = await FillFrom(e.Table, em);
                rows += n;
                extraOut.Add(new ContractTableSource(e.Table, e.Name, em, n));
            }
            t.FilledAt = DateTime.UtcNow;
        }
        else t.FilledAt = null;
        t.ExtraSourcesJson = extraOut.Count == 0 ? null : JsonSerializer.Serialize(extraOut);
        t.Rows = rows;
        if (existing is null)
            await c.ExecuteAsync(new CommandDefinition($"""
                INSERT INTO {Meta} (Id, HistoryId, EntityId, OrganizationId, TemplateId, TableKey, PhysName, SourceTable, SourceName, MappingJson, Rows, FilledAt, UpdatedBy, UpdatedAt, ValueMapJson, ExtraSourcesJson)
                VALUES (@Id, @HistoryId, @EntityId, @OrganizationId, @TemplateId, @TableKey, @PhysName, @SourceTable, @SourceName, @MappingJson, @Rows, @FilledAt, @UpdatedBy, @UpdatedAt, @ValueMapJson, @ExtraSourcesJson)
                """, t, transaction: tx, cancellationToken: ct));
        else
            await c.ExecuteAsync(new CommandDefinition($"""
                UPDATE {Meta} SET SourceTable = @SourceTable, SourceName = @SourceName, MappingJson = @MappingJson, Rows = @Rows,
                    FilledAt = @FilledAt, UpdatedBy = @UpdatedBy, UpdatedAt = @UpdatedAt, PhysName = @PhysName, Mode = @Mode,
                    ValueMapJson = @ValueMapJson, ExtraSourcesJson = @ExtraSourcesJson WHERE Id = @Id
                """, t, transaction: tx, cancellationToken: ct));
        await tx.CommitAsync(ct);
        return t;
    }

    /// <summary>يحفظ مقابلة القيم (قيمة المصدر ← قيمة النموذج). البيانات نفسها لا تتغيّر — المقابلة تُطبَّق على جمل العناصر.</summary>
    public async Task SetValueMapsAsync(DashboardContractTable t, Dictionary<string, Dictionary<string, string?>> maps, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        var clean = maps.Where(kv => kv.Value.Count > 0).ToDictionary(kv => kv.Key, kv => kv.Value);
        t.ValueMapJson = clean.Count == 0 ? null : JsonSerializer.Serialize(clean);
        await using var c = await _db.OpenConnectionAsync(ct);
        await c.ExecuteAsync(new CommandDefinition($"UPDATE {Meta} SET ValueMapJson = @ValueMapJson WHERE Id = @Id", t, cancellationToken: ct));
    }

    /// <summary>صفحة من صفوف جدول العقد (القيم نصوصًا بأسماء أعمدة العقد).</summary>
    public async Task<List<Dictionary<string, object?>>> RowsAsync(DashboardContractTable t, TemplateDataTable table, int offset, int limit, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        var exists = await c.ExecuteScalarAsync<int>("SELECT CASE WHEN OBJECT_ID(@n) IS NULL THEN 0 ELSE 1 END", new { n = Phys(t) });
        if (exists == 0) return new();
        var cols = string.Join(", ", table.Columns.Select(col => Q(col.Name)));
        var rows = await c.QueryAsync(new CommandDefinition(
            $"SELECT [__rid], {cols} FROM {Phys(t)} ORDER BY [__rid] OFFSET @offset ROWS FETCH NEXT @limit ROWS ONLY",
            new { offset = Math.Max(0, offset), limit = Math.Clamp(limit, 1, 500) }, cancellationToken: ct));
        return rows.Select(r => ((IDictionary<string, object?>)r).ToDictionary(kv => kv.Key, kv => kv.Value)).ToList();
    }

    // ---- الكتابة اليدوية (الخطوة 4) ----

    private static string CreateSql(string phys, TemplateDataTable table) =>
        $"CREATE TABLE {phys} ([__rid] BIGINT IDENTITY(1,1) NOT NULL PRIMARY KEY, " +
        string.Join(", ", table.Columns.Select(col => $"{Q(col.Name)} {ContractMatcher.SqlType(col.Type)} NULL")) + ")";

    /// <summary>
    /// يحوّل جدول العقد إلى «مكتوب يدويًا»: يُنشأ فارغًا إن لم يوجد، وإلا تبقى صفوفه الحالية (المملوءة من المصدر) نقطة بداية
    /// تُعدَّل يدويًا. لا يُقرأ أي مصدر بعدها.
    /// </summary>
    public async Task<DashboardContractTable> SetManualAsync(DashboardContractTable? existing, string historyId, string? entityId,
        string? organizationId, string templateId, TemplateDataTable table, string? userName, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        var t = existing ?? new DashboardContractTable
        {
            Id = Guid.NewGuid().ToString("N")[..12], HistoryId = historyId, EntityId = entityId, OrganizationId = organizationId,
            TemplateId = templateId, TableKey = table.Key,
        };
        if (string.IsNullOrWhiteSpace(t.PhysName)) t.PhysName = PhysPrefix + t.Id;
        t.SourceTable = null; t.SourceName = null; t.ExtraSourcesJson = null; t.Mode = DashboardContractTable.ManualMode;
        t.MappingJson = JsonSerializer.Serialize(table.Columns.ToDictionary(col => col.Name, _ => (string?)null));
        t.UpdatedBy = userName; t.UpdatedAt = DateTime.UtcNow;
        await using var c = await _db.OpenConnectionAsync(ct);
        await _db.CreateEntitySchemaIfMissingAsync(c, t.EntityId, null, ct);
        await using var tx = await c.BeginTransactionAsync(ct);
        var exists = await c.ExecuteScalarAsync<int>(new CommandDefinition(
            "SELECT CASE WHEN OBJECT_ID(@n) IS NULL THEN 0 ELSE 1 END", new { n = Phys(t) }, transaction: tx, cancellationToken: ct));
        if (exists == 0)
            await c.ExecuteAsync(new CommandDefinition(CreateSql(Phys(t), table), transaction: tx, cancellationToken: ct));
        t.Rows = await c.ExecuteScalarAsync<long>(new CommandDefinition($"SELECT COUNT_BIG(*) FROM {Phys(t)}", transaction: tx, cancellationToken: ct));
        if (existing is null)
            await c.ExecuteAsync(new CommandDefinition($"""
                INSERT INTO {Meta} (Id, HistoryId, EntityId, OrganizationId, TemplateId, TableKey, PhysName, SourceTable, SourceName, MappingJson, Rows, FilledAt, UpdatedBy, UpdatedAt, Mode)
                VALUES (@Id, @HistoryId, @EntityId, @OrganizationId, @TemplateId, @TableKey, @PhysName, @SourceTable, @SourceName, @MappingJson, @Rows, @FilledAt, @UpdatedBy, @UpdatedAt, @Mode)
                """, t, transaction: tx, cancellationToken: ct));
        else
            await c.ExecuteAsync(new CommandDefinition($"""
                UPDATE {Meta} SET SourceTable = NULL, SourceName = NULL, ExtraSourcesJson = NULL, MappingJson = @MappingJson, Rows = @Rows,
                    UpdatedBy = @UpdatedBy, UpdatedAt = @UpdatedAt, Mode = @Mode WHERE Id = @Id
                """, t, transaction: tx, cancellationToken: ct));
        await tx.CommitAsync(ct);
        return t;
    }

    /// <summary>يحوّل قيمًا نصية (كما كتبها المستخدم أو قرأها ملف) إلى قيم بأنواع أعمدة العقد. يعيد رسالة الخطأ الأولى إن رُفضت قيمة.</summary>
    internal static Dictionary<string, object?> ConvertRow(TemplateDataTable table, IReadOnlyDictionary<string, string?> input, out string? error)
    {
        error = null;
        var row = new Dictionary<string, object?>(StringComparer.Ordinal);
        foreach (var col in table.Columns)
        {
            if (!input.TryGetValue(col.Name, out var raw)) continue;
            var kind = col.Type == "number" ? "number" : col.Type == "date" ? "date" : "text";
            if (!DashboardDataSql.TryConvert(raw, kind, out var v, out var e)) { error ??= $"«{col.Name}»: {e}"; continue; }
            if (v is string str && str.Length > 1000) v = str[..1000];
            if (v is decimal d) v = (double)d;
            row[col.Name] = v;
        }
        return row;
    }

    private async Task TouchAsync(System.Data.Common.DbConnection c, System.Data.Common.DbTransaction? tx, DashboardContractTable t, string? userName, CancellationToken ct)
    {
        t.Rows = await c.ExecuteScalarAsync<long>(new CommandDefinition($"SELECT COUNT_BIG(*) FROM {Phys(t)}", transaction: tx, cancellationToken: ct));
        t.UpdatedBy = userName; t.UpdatedAt = DateTime.UtcNow; t.FilledAt = DateTime.UtcNow;
        await c.ExecuteAsync(new CommandDefinition($"UPDATE {Meta} SET Rows = @Rows, UpdatedBy = @UpdatedBy, UpdatedAt = @UpdatedAt, FilledAt = @FilledAt WHERE Id = @Id",
            t, transaction: tx, cancellationToken: ct));
    }

    /// <summary>يضيف صفوفًا (أو يستبدل كل الصفوف بها) في جدول العقد. الصف الفارغ يُتجاهل.</summary>
    public async Task<int> InsertRowsAsync(DashboardContractTable t, TemplateDataTable table, IReadOnlyList<Dictionary<string, object?>> rows,
        bool replace, string? userName, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        await using var tx = await c.BeginTransactionAsync(ct);
        if (replace) await c.ExecuteAsync(new CommandDefinition($"DELETE FROM {Phys(t)}", transaction: tx, cancellationToken: ct));
        var n = 0;
        foreach (var row in rows)
        {
            var cols = table.Columns.Where(col => row.TryGetValue(col.Name, out var v) && v is not null).ToList();
            if (cols.Count == 0) continue;
            var p = new DynamicParameters();
            for (var i = 0; i < cols.Count; i++) p.Add("p" + i, row[cols[i].Name]);
            await c.ExecuteAsync(new CommandDefinition(
                $"INSERT INTO {Phys(t)} ({string.Join(", ", cols.Select(col => Q(col.Name)))}) VALUES ({string.Join(", ", cols.Select((_, i) => "@p" + i))})",
                p, transaction: tx, cancellationToken: ct));
            n++;
        }
        await TouchAsync(c, tx, t, userName, ct);
        await tx.CommitAsync(ct);
        return n;
    }

    /// <summary>يعدّل خلايا صف (الأعمدة المرسلة فقط؛ القيمة الفارغة = NULL).</summary>
    public async Task<bool> UpdateRowAsync(DashboardContractTable t, TemplateDataTable table, long rid, Dictionary<string, object?> values,
        string? userName, CancellationToken ct = default)
    {
        var cols = table.Columns.Where(col => values.ContainsKey(col.Name)).ToList();
        if (cols.Count == 0) return true;
        await using var c = await _db.OpenConnectionAsync(ct);
        var p = new DynamicParameters(); p.Add("rid", rid);
        for (var i = 0; i < cols.Count; i++) p.Add("p" + i, values[cols[i].Name]);
        var n = await c.ExecuteAsync(new CommandDefinition(
            $"UPDATE {Phys(t)} SET {string.Join(", ", cols.Select((col, i) => $"{Q(col.Name)} = @p{i}"))} WHERE [__rid] = @rid", p, cancellationToken: ct));
        if (n > 0) await TouchAsync(c, null, t, userName, ct);
        return n > 0;
    }

    public async Task<bool> DeleteRowAsync(DashboardContractTable t, long rid, string? userName, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        var n = await c.ExecuteAsync(new CommandDefinition($"DELETE FROM {Phys(t)} WHERE [__rid] = @rid", new { rid }, cancellationToken: ct));
        if (n > 0) await TouchAsync(c, null, t, userName, ct);
        return n > 0;
    }

    /// <summary>كل صفوف الجدول بقيمها الخام (للتصدير إلى Excel).</summary>
    public async Task<List<object?[]>> AllValuesAsync(DashboardContractTable t, TemplateDataTable table, CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        var exists = await c.ExecuteScalarAsync<int>("SELECT CASE WHEN OBJECT_ID(@n) IS NULL THEN 0 ELSE 1 END", new { n = Phys(t) });
        if (exists == 0) return new();
        var cols = string.Join(", ", table.Columns.Select(col => Q(col.Name)));
        var rows = await c.QueryAsync(new CommandDefinition($"SELECT TOP ({DashboardDataStore.MaxRows}) {cols} FROM {Phys(t)} ORDER BY [__rid]", cancellationToken: ct));
        return rows.Select(r => ((IDictionary<string, object?>)r).Values.ToArray()).ToList();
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
        // مُدخلو بيانات اللوحة يُحذفون معها (DashboardDataEntrantStore)
        await using var c = await _db.OpenConnectionAsync(ct);
        await c.ExecuteAsync("IF OBJECT_ID('dbo.DashboardDataEntrants') IS NOT NULL DELETE FROM [dbo].[DashboardDataEntrants] WHERE HistoryId = @historyId", new { historyId });
    }

    /// <summary>عند الإقلاع ومسح السجل: يحذف جداول لوحات لم تعد موجودة.</summary>
    public async Task<int> CleanupOrphansAsync(CancellationToken ct = default)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        if (await c.ExecuteScalarAsync<int>("SELECT CASE WHEN OBJECT_ID('dbo.DashboardContractTables') IS NULL OR OBJECT_ID('dbo.DashboardHistory') IS NULL THEN 0 ELSE 1 END") == 0) return 0;
        var orphans = (await c.QueryAsync<DashboardContractTable>(
            $"SELECT * FROM {Meta} d WHERE NOT EXISTS (SELECT 1 FROM [dbo].[DashboardHistory] h WHERE h.Id = d.HistoryId)")).ToList();
        foreach (var t in orphans) await DeleteAsync(t, ct);
        await c.ExecuteAsync("IF OBJECT_ID('dbo.DashboardDataEntrants') IS NOT NULL DELETE e FROM [dbo].[DashboardDataEntrants] e WHERE NOT EXISTS (SELECT 1 FROM [dbo].[DashboardHistory] h WHERE h.Id = e.HistoryId)");
        return orphans.Count;
    }
}
