using ChatToDashboard.Api.Data;
using Dapper;

namespace ChatToDashboard.Api.Freeform;

/// <summary>ملف رفعه شخص من صفحة تصميم حر عبر <c>jeem.files(name).upload(file)</c>: البايتات في القاعدة مع بيانات وصفية اختيارية (JSON).</summary>
public sealed class FreeformFile
{
    public long Id { get; set; }
    public string DesignId { get; set; } = "";
    public string Collection { get; set; } = "";
    public string Name { get; set; } = "";
    public string ContentType { get; set; } = "application/octet-stream";
    public long Size { get; set; }
    public string? FieldsJson { get; set; }
    public string? CreatedByUserId { get; set; }
    public string? CreatedByName { get; set; }
    public string? AnonId { get; set; }
    public DateTime CreatedAt { get; set; }
}

/// <summary>
/// جدول <c>dbo.FreeformFiles</c>: ملفات ترفعها صفحات «تصميم حر» (مجموعة لكل غرض: «ملفات الفريق»، «المرفقات»…). مخزَّنة بمعرّف التصميم
/// لا العرض، فالمحرر والرابط المنشور يتشاركانها كسجلات <c>jeem.records</c>، وبالصلاحيات نفسها (<see cref="FreeformRecordAccess"/>).
/// </summary>
public class FreeformFileStore
{
    public const long MaxFileBytes = 25L * 1024 * 1024;
    public const int MaxFilesPerDesign = 2000;
    public const long MaxBytesPerDesign = 2L * 1024 * 1024 * 1024;
    public const int MaxCollections = 20;
    private const string T = "[dbo].[FreeformFiles]";
    private const string Meta = "Id, DesignId, [Collection], [Name], ContentType, Size, FieldsJson, CreatedByUserId, CreatedByName, AnonId, CreatedAt";
    private readonly DataStore _db;
    private readonly SemaphoreSlim _schemaGate = new(1, 1);
    private volatile bool _schemaReady;
    public FreeformFileStore(DataStore db) => _db = db;

    /// <summary>امتدادات تنفيذية تُرفض (تُرفع من صفحات قد يفتحها زائر مجهول وتُنزَّل لدى أعضاء المنظمة).</summary>
    private static readonly HashSet<string> Blocked = new(StringComparer.OrdinalIgnoreCase)
    {
        ".exe", ".msi", ".msp", ".bat", ".cmd", ".com", ".scr", ".pif", ".cpl", ".ps1", ".psm1", ".vbs", ".vbe", ".js", ".jse", ".wsf", ".wsh",
        ".hta", ".jar", ".dll", ".sys", ".sh", ".lnk", ".reg", ".appx", ".msix", ".application", ".gadget", ".iso", ".img",
    };

    /// <summary>null = مقبول؛ وإلا سبب الرفض.</summary>
    public static string? ValidateName(string? name)
    {
        if (string.IsNullOrWhiteSpace(name)) return "الملف بلا اسم.";
        if (name.Length > 200) return "اسم الملف أطول من 200 حرف.";
        if (Blocked.Contains(Path.GetExtension(name))) return $"نوع الملف «{Path.GetExtension(name)}» غير مسموح (ملفات تنفيذية).";
        return null;
    }

    /// <summary>اسم آمن للحفظ: بلا مسار ولا أحرف تحكم.</summary>
    public static string CleanName(string name)
    {
        var n = Path.GetFileName(name.Replace('\\', '/'));
        n = new string(n.Where(c => !char.IsControl(c)).ToArray()).Trim();
        return n.Length == 0 ? "ملف" : n;
    }

    private async Task EnsureSchemaAsync(CancellationToken ct)
    {
        if (_schemaReady) return;
        await _schemaGate.WaitAsync(ct);
        try
        {
            if (_schemaReady) return;
            await using var connection = await _db.OpenConnectionAsync(ct);
            await _db.CreateContainerIfMissingAsync(connection, ct);
            await connection.ExecuteAsync($"""
                IF OBJECT_ID('dbo.FreeformFiles') IS NULL
                CREATE TABLE {T} (
                  [Id] BIGINT IDENTITY PRIMARY KEY, [DesignId] NVARCHAR(32) NOT NULL, [Collection] NVARCHAR(100) NOT NULL, [Name] NVARCHAR(260) NOT NULL,
                  [ContentType] NVARCHAR(200) NOT NULL, [Size] BIGINT NOT NULL, [Bytes] VARBINARY(MAX) NOT NULL, [FieldsJson] NVARCHAR(MAX) NULL,
                  [CreatedByUserId] NVARCHAR(200) NULL, [CreatedByName] NVARCHAR(200) NULL, [AnonId] NVARCHAR(64) NULL, [CreatedAt] DATETIME2 NOT NULL);
                IF NOT EXISTS (SELECT 1 FROM sys.indexes WHERE name = 'IX_FreeformFiles_Design') CREATE INDEX IX_FreeformFiles_Design ON {T} ([DesignId], [Collection], [Id]);
                """);
            _schemaReady = true;
        }
        finally { _schemaGate.Release(); }
    }

    public async Task<IReadOnlyList<FreeformRecordCollection>> CollectionsAsync(string designId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return (await c.QueryAsync<FreeformRecordCollection>(
            $"SELECT [Collection] AS Name, COUNT(*) AS [Count], MAX([CreatedAt]) AS LastAt FROM {T} WHERE DesignId = @designId GROUP BY [Collection] ORDER BY [Collection]",
            new { designId })).ToList();
    }

    public async Task<IReadOnlyList<FreeformFile>> ListAsync(string designId, string collection, bool onlyOwn, string? ownerUserId, string? ownerAnon, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        var own = !onlyOwn ? "" : ownerUserId is not null ? " AND CreatedByUserId = @ownerUserId" : ownerAnon is not null ? " AND CreatedByUserId IS NULL AND AnonId = @ownerAnon" : " AND 1 = 0";
        return (await c.QueryAsync<FreeformFile>(
            $"SELECT TOP (2000) {Meta} FROM {T} WHERE DesignId = @designId AND [Collection] = @collection{own} ORDER BY Id DESC",
            new { designId, collection, ownerUserId, ownerAnon })).ToList();
    }

    public async Task<FreeformFile?> GetAsync(string designId, string collection, long id, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return await c.QuerySingleOrDefaultAsync<FreeformFile>($"SELECT {Meta} FROM {T} WHERE Id = @id AND DesignId = @designId AND [Collection] = @collection", new { id, designId, collection });
    }

    public async Task<byte[]?> BytesAsync(long id, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return await c.QuerySingleOrDefaultAsync<byte[]>($"SELECT [Bytes] FROM {T} WHERE Id = @id", new { id });
    }

    /// <summary>إضافة ملف؛ يرفض بعد حدود العدد والحجم والمجموعات للتصميم. يعيد (الملف، الخطأ).</summary>
    public async Task<(FreeformFile? File, string? Error)> AddAsync(FreeformFile f, byte[] bytes, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        var stats = await c.QuerySingleAsync<(int Total, long Bytes, int Collections, int InThis)>(
            $"SELECT COUNT(*) AS Total, ISNULL(SUM(Size), 0) AS Bytes, COUNT(DISTINCT [Collection]) AS Collections, ISNULL(SUM(CASE WHEN [Collection] = @Collection THEN 1 ELSE 0 END), 0) AS InThis FROM {T} WHERE DesignId = @DesignId",
            new { f.DesignId, f.Collection });
        if (stats.Total >= MaxFilesPerDesign) return (null, $"بلغت ملفات هذه الصفحة الحد ({MaxFilesPerDesign:N0} ملف).");
        if (stats.Bytes + bytes.LongLength > MaxBytesPerDesign) return (null, "بلغ حجم ملفات هذه الصفحة الحد (2 جيجابايت).");
        if (stats.InThis == 0 && stats.Collections >= MaxCollections) return (null, $"عدد مجموعات الملفات يتجاوز الحد ({MaxCollections}).");
        f.Size = bytes.LongLength; f.CreatedAt = DateTime.UtcNow;
        f.Id = await c.ExecuteScalarAsync<long>(
            $"INSERT INTO {T} (DesignId, [Collection], [Name], ContentType, Size, [Bytes], FieldsJson, CreatedByUserId, CreatedByName, AnonId, CreatedAt) OUTPUT INSERTED.Id VALUES (@DesignId, @Collection, @Name, @ContentType, @Size, @bytes, @FieldsJson, @CreatedByUserId, @CreatedByName, @AnonId, @CreatedAt)",
            new { f.DesignId, f.Collection, f.Name, f.ContentType, f.Size, bytes, f.FieldsJson, f.CreatedByUserId, f.CreatedByName, f.AnonId, f.CreatedAt });
        return (f, null);
    }

    public async Task DeleteAsync(long id, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        await c.ExecuteAsync($"DELETE FROM {T} WHERE Id = @id", new { id });
    }

    public async Task DeleteDesignAsync(string designId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        await c.ExecuteAsync($"DELETE FROM {T} WHERE DesignId = @designId", new { designId });
    }
}
