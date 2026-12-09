using ChatToDashboard.Api.Data;
using Dapper;

namespace ChatToDashboard.Api.DashboardData;

public class DashboardDataEntrant
{
    public string HistoryId { get; set; } = "";
    public string UserId { get; set; } = "";
    public DateTime CreatedAt { get; set; }
    public string? CreatedBy { get; set; }
}

/// <summary>
/// «مُدخلو البيانات» لصفحة بيانات لوحة: مستخدمون من المنظمة بالاسم يفتحون رابط صفحة البيانات ويكتبون فيها فقط
/// (إضافة الصفوف وتعديلها وحذفها ورفع Excel) دون صلاحية على اللوحة نفسها. كل تعديل يُسجَّل باسم صاحبه.
/// جدول <c>dbo.DashboardDataEntrants</c>؛ يُحذف مع اللوحة ومع المنظمة.
/// </summary>
public class DashboardDataEntrantStore
{
    private const string Table = "[dbo].[DashboardDataEntrants]";
    /// <summary>أقصى عدد مُدخلين للوحة واحدة.</summary>
    public const int MaxPerDashboard = 100;
    private readonly DataStore _db;
    private bool _ready;
    private readonly SemaphoreSlim _gate = new(1, 1);

    public DashboardDataEntrantStore(DataStore db) => _db = db;

    private async Task EnsureSchemaAsync(CancellationToken ct)
    {
        if (_ready) return;
        await _gate.WaitAsync(ct);
        try
        {
            if (_ready) return;
            await using var c = await _db.OpenConnectionAsync(ct);
            await c.ExecuteAsync($"""
                IF OBJECT_ID('dbo.DashboardDataEntrants') IS NULL
                CREATE TABLE {Table} (
                    HistoryId NVARCHAR(64) NOT NULL,
                    UserId NVARCHAR(64) NOT NULL,
                    CreatedAt DATETIME2 NOT NULL,
                    CreatedBy NVARCHAR(200) NULL,
                    CONSTRAINT PK_DashboardDataEntrants PRIMARY KEY (HistoryId, UserId)
                );
                """);
            _ready = true;
        }
        finally { _gate.Release(); }
    }

    public async Task<IReadOnlyList<DashboardDataEntrant>> ListAsync(string historyId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return (await c.QueryAsync<DashboardDataEntrant>($"SELECT * FROM {Table} WHERE HistoryId = @historyId ORDER BY CreatedAt", new { historyId })).ToList();
    }

    public async Task<bool> IsEntrantAsync(string historyId, string userId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return await c.ExecuteScalarAsync<int>($"SELECT COUNT(1) FROM {Table} WHERE HistoryId = @historyId AND UserId = @userId", new { historyId, userId }) > 0;
    }

    /// <summary>يضيف مُدخلًا (لا شيء إن كان موجودًا). يعيد false عند بلوغ الحد.</summary>
    public async Task<bool> AddAsync(string historyId, string userId, string? by, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        var count = await c.ExecuteScalarAsync<int>($"SELECT COUNT(1) FROM {Table} WHERE HistoryId = @historyId", new { historyId });
        if (count >= MaxPerDashboard) return false;
        await c.ExecuteAsync($"""
            IF NOT EXISTS (SELECT 1 FROM {Table} WHERE HistoryId = @historyId AND UserId = @userId)
                INSERT INTO {Table} (HistoryId, UserId, CreatedAt, CreatedBy) VALUES (@historyId, @userId, @now, @by)
            """, new { historyId, userId, now = DateTime.UtcNow, by });
        return true;
    }

    public async Task<bool> RemoveAsync(string historyId, string userId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return await c.ExecuteAsync($"DELETE FROM {Table} WHERE HistoryId = @historyId AND UserId = @userId", new { historyId, userId }) > 0;
    }

    public async Task DeleteForHistoryAsync(string historyId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        await c.ExecuteAsync($"DELETE FROM {Table} WHERE HistoryId = @historyId", new { historyId });
    }
}
