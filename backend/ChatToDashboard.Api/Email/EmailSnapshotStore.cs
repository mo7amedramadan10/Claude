using Dapper;
using ChatToDashboard.Api.Data;

namespace ChatToDashboard.Api.Email;

/// <summary>لقطة بريد لتصميم: صور صفحته كما صُوِّرت لإصدار بعينه وخيارات بعينها.</summary>
public sealed class EmailSnapshot
{
    public string Id { get; set; } = "";
    public string DesignId { get; set; } = "";
    public int Version { get; set; }
    public string OptionsKey { get; set; } = "";
    public string Kind { get; set; } = "design";
    public string Lang { get; set; } = "ar";
    public int Total { get; set; }
    public bool Truncated { get; set; }
    public DateTime CreatedAt { get; set; }
    /// <summary>شجرة النسخة النصية (null = صور فقط).</summary>
    public string? BodyJson { get; set; }
    public List<EmailSnapshotImage> Images { get; set; } = new();
}

/// <summary>صورة في لقطة بريد (بلا البايتات): ترتيبها ومقاسها ورقم الشريحة/المقطع الذي تمثله.</summary>
public sealed class EmailSnapshotImage { public int Idx { get; set; } public int Width { get; set; } public int Height { get; set; } public int SourceIndex { get; set; } }

/// <summary>مخزن صور «نسخة البريد»: الصور تُحفظ في القاعدة وتُقدَّم برابط عام بمعرّف عشوائي لأن الرسالة تشير إليها بعد
/// إرسالها — فلا تُحذف مع تعديل التصميم ولا مع حذفه. يُحتفظ بآخر <see cref="KeepPerDesign"/> لقطة لكل تصميم.</summary>
public class EmailSnapshotStore
{
    public const int KeepPerDesign = 30;
    private readonly DataStore _db;
    private readonly SemaphoreSlim _gate = new(1, 1);
    private volatile bool _ready;
    private const string T = "[dbo].[EmailSnapshots]", TI = "[dbo].[EmailSnapshotImages]";
    public EmailSnapshotStore(DataStore db) => _db = db;

    private async Task EnsureAsync(CancellationToken ct)
    {
        if (_ready) return;
        await _gate.WaitAsync(ct);
        try
        {
            if (_ready) return;
            await using var c = await _db.OpenConnectionAsync(ct);
            await _db.CreateContainerIfMissingAsync(c, ct);
            await c.ExecuteAsync($"""
                IF OBJECT_ID('dbo.EmailSnapshots') IS NULL
                CREATE TABLE {T} ([Id] NVARCHAR(32) PRIMARY KEY, [DesignId] NVARCHAR(64) NOT NULL, [Version] INT NOT NULL, [OptionsKey] NVARCHAR(100) NOT NULL,
                  [Kind] NVARCHAR(16) NOT NULL, [Lang] NVARCHAR(8) NOT NULL, [Total] INT NOT NULL, [Truncated] BIT NOT NULL,
                  [CreatedByUserId] NVARCHAR(200) NOT NULL, [CreatedAt] DATETIME2 NOT NULL);
                IF OBJECT_ID('dbo.EmailSnapshotImages') IS NULL
                CREATE TABLE {TI} ([SnapshotId] NVARCHAR(32) NOT NULL, [Idx] INT NOT NULL, [Width] INT NOT NULL, [Height] INT NOT NULL, [SourceIndex] INT NOT NULL,
                  [Bytes] VARBINARY(MAX) NOT NULL, CONSTRAINT PK_EmailSnapshotImages PRIMARY KEY ([SnapshotId], [Idx]));
                IF NOT EXISTS (SELECT 1 FROM sys.indexes WHERE name = 'IX_EmailSnapshots_Design' AND object_id = OBJECT_ID('dbo.EmailSnapshots'))
                CREATE INDEX IX_EmailSnapshots_Design ON {T} ([DesignId], [Version], [OptionsKey]);
                """);
            await c.ExecuteAsync($"IF COL_LENGTH('dbo.EmailSnapshots', 'BodyJson') IS NULL ALTER TABLE {T} ADD [BodyJson] NVARCHAR(MAX) NULL;");
            _ready = true;
        }
        finally { _gate.Release(); }
    }

    private async Task<EmailSnapshot?> WithImagesAsync(System.Data.Common.DbConnection c, EmailSnapshot? s)
    {
        if (s is null) return null;
        s.Images = (await c.QueryAsync<EmailSnapshotImage>($"SELECT Idx, Width, Height, SourceIndex FROM {TI} WHERE SnapshotId = @id ORDER BY Idx", new { id = s.Id })).ToList();
        return s.Images.Count == 0 && s.BodyJson is null ? null : s;
    }

    /// <summary>أحدث لقطة للتصميم بالإصدار والخيارات نفسها (لإعادة استخدامها بلا تصوير جديد).</summary>
    public async Task<EmailSnapshot?> FindAsync(string designId, int version, string optionsKey, CancellationToken ct)
    {
        await EnsureAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        var s = await c.QueryFirstOrDefaultAsync<EmailSnapshot>($"SELECT TOP 1 Id, DesignId, Version, OptionsKey, Kind, Lang, Total, Truncated, CreatedAt, BodyJson FROM {T} WHERE DesignId = @designId AND Version = @version AND OptionsKey = @optionsKey ORDER BY CreatedAt DESC", new { designId, version, optionsKey });
        return await WithImagesAsync(c, s);
    }

    public async Task<EmailSnapshot?> GetAsync(string id, CancellationToken ct)
    {
        await EnsureAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        var s = await c.QueryFirstOrDefaultAsync<EmailSnapshot>($"SELECT Id, DesignId, Version, OptionsKey, Kind, Lang, Total, Truncated, CreatedAt, BodyJson FROM {T} WHERE Id = @id", new { id });
        return await WithImagesAsync(c, s);
    }

    public async Task<EmailSnapshot> SaveAsync(string designId, int version, string optionsKey, string kind, string userId, Rendering.PageRenderResult result, CancellationToken ct)
    {
        await EnsureAsync(ct);
        var s = new EmailSnapshot
        {
            Id = Convert.ToHexString(System.Security.Cryptography.RandomNumberGenerator.GetBytes(12)).ToLowerInvariant(),
            DesignId = designId, Version = version, OptionsKey = optionsKey, Kind = kind, Lang = result.Lang, Total = result.Total, Truncated = result.Truncated, CreatedAt = DateTime.UtcNow, BodyJson = result.BodyJson,
        };
        await using var c = await _db.OpenConnectionAsync(ct);
        await c.ExecuteAsync($"INSERT INTO {T} (Id, DesignId, Version, OptionsKey, Kind, Lang, Total, Truncated, CreatedByUserId, CreatedAt, BodyJson) VALUES (@Id, @DesignId, @Version, @OptionsKey, @Kind, @Lang, @Total, @Truncated, @userId, @CreatedAt, @BodyJson)",
            new { s.BodyJson, s.Id, s.DesignId, s.Version, s.OptionsKey, s.Kind, s.Lang, s.Total, s.Truncated, userId, s.CreatedAt });
        for (var i = 0; i < result.Images.Count; i++)
        {
            var img = result.Images[i];
            await c.ExecuteAsync($"INSERT INTO {TI} (SnapshotId, Idx, Width, Height, SourceIndex, Bytes) VALUES (@id, @i, @Width, @Height, @Index, @Bytes)", new { id = s.Id, i, img.Width, img.Height, img.Index, img.Bytes });
            s.Images.Add(new EmailSnapshotImage { Idx = i, Width = img.Width, Height = img.Height, SourceIndex = img.Index });
        }
        // الأقدم من آخر KeepPerDesign لقطة لهذا التصميم يُحذف (رسائل قديمة جدًّا تفقد صورها).
        var old = (await c.QueryAsync<string>($"SELECT Id FROM {T} WHERE DesignId = @designId ORDER BY CreatedAt DESC OFFSET {KeepPerDesign} ROWS", new { designId })).ToList();
        if (old.Count > 0)
        {
            await c.ExecuteAsync($"DELETE FROM {TI} WHERE SnapshotId IN @old", new { old });
            await c.ExecuteAsync($"DELETE FROM {T} WHERE Id IN @old", new { old });
        }
        return s;
    }

    public async Task<byte[]?> ImageAsync(string snapshotId, int idx, CancellationToken ct)
    {
        await EnsureAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return await c.QueryFirstOrDefaultAsync<byte[]>($"SELECT Bytes FROM {TI} WHERE SnapshotId = @snapshotId AND Idx = @idx", new { snapshotId, idx });
    }
}
