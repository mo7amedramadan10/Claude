using Dapper;
using ChatToDashboard.Api.Data;

namespace ChatToDashboard.Api.Email;

/// <summary>جدول إرسال: هدف (رابط لوحة متابعة منشورة <c>share</c> أو تصميم حر <c>design</c>) يُصوَّر ويُرسل لمستلميه دوريًّا.</summary>
public sealed class EmailSchedule
{
    public string Id { get; set; } = "";
    public string? OrganizationId { get; set; }
    public string OwnerUserId { get; set; } = "";
    public string TargetKind { get; set; } = "share";
    public string TargetId { get; set; } = "";
    public string Title { get; set; } = "";
    public string RecipientsJson { get; set; } = "[]";
    public string? Note { get; set; }
    /// <summary>daily | weekly | monthly.</summary>
    public string Frequency { get; set; } = "weekly";
    /// <summary>0 = الأحد … 6 = السبت (للأسبوعي).</summary>
    public int DayOfWeek { get; set; }
    /// <summary>1–31 (للشهري؛ أكبر من أيام الشهر = آخر يوم فيه).</summary>
    public int DayOfMonth { get; set; } = 1;
    public int Hour { get; set; } = 8;
    public int Minute { get; set; }
    public string TimeZone { get; set; } = "Asia/Riyadh";
    /// <summary>خيارات التصوير للتصميم (slides/index/count/mode) بصيغة طلب نسخة البريد.</summary>
    public string? OptionsJson { get; set; }
    /// <summary>عنوان المنصة كما يراه المستلم (لزر الرابط الحيّ) — من طلب الإنشاء إن لم يُضبط <c>Rendering:PublicBaseUrl</c>.</summary>
    public string? BaseUrl { get; set; }
    public bool Enabled { get; set; } = true;
    public DateTime? NextRunAt { get; set; }
    public DateTime? LastRunAt { get; set; }
    public bool? LastOk { get; set; }
    public string? LastError { get; set; }
    public int FailCount { get; set; }
    public int SentCount { get; set; }
    public DateTime CreatedAt { get; set; }

    public List<string> Recipients()
    {
        try { return System.Text.Json.JsonSerializer.Deserialize<List<string>>(RecipientsJson) ?? new(); } catch (System.Text.Json.JsonException) { return new(); }
    }
}

/// <summary>حساب موعد الإرسال التالي (نقي ومختبَر): الوقت المحلي بمنطقة الجدول ← UTC.</summary>
public static class EmailScheduleMath
{
    public static readonly string[] Frequencies = { "daily", "weekly", "monthly" };

    public static TimeZoneInfo Zone(string? id)
    {
        try { return TimeZoneInfo.FindSystemTimeZoneById(string.IsNullOrWhiteSpace(id) ? "Asia/Riyadh" : id); } catch (Exception) { return TimeZoneInfo.Utc; }
    }

    /// <summary>أول موعد بعد <paramref name="afterUtc"/> تمامًا.</summary>
    public static DateTime Next(EmailSchedule s, DateTime afterUtc)
    {
        var tz = Zone(s.TimeZone);
        var local = TimeZoneInfo.ConvertTimeFromUtc(DateTime.SpecifyKind(afterUtc, DateTimeKind.Utc), tz);
        int hour = Math.Clamp(s.Hour, 0, 23), minute = Math.Clamp(s.Minute, 0, 59);
        for (var i = 0; i < 400; i++)
        {
            var day = local.Date.AddDays(i);
            var match = s.Frequency switch
            {
                "daily" => true,
                "monthly" => day.Day == Math.Min(Math.Clamp(s.DayOfMonth, 1, 31), DateTime.DaysInMonth(day.Year, day.Month)),
                _ => (int)day.DayOfWeek == ((s.DayOfWeek % 7) + 7) % 7,
            };
            if (!match) continue;
            var at = DateTime.SpecifyKind(day.AddHours(hour).AddMinutes(minute), DateTimeKind.Unspecified);
            if (tz.IsInvalidTime(at)) at = at.AddHours(1); // ساعة محذوفة عند تقديم التوقيت
            var utc = TimeZoneInfo.ConvertTimeToUtc(at, tz);
            if (utc > afterUtc) return utc;
        }
        return afterUtc.AddDays(1);
    }
}

public class EmailScheduleStore
{
    public const int MaxPerUser = 30, MaxRecipients = 20;
    private const string T = "[dbo].[EmailSchedules]";
    private const string Cols = "Id, OrganizationId, OwnerUserId, TargetKind, TargetId, Title, RecipientsJson, Note, Frequency, DayOfWeek, DayOfMonth, Hour, Minute, TimeZone, OptionsJson, BaseUrl, Enabled, NextRunAt, LastRunAt, LastOk, LastError, FailCount, SentCount, CreatedAt";
    private readonly DataStore _db;
    private readonly SemaphoreSlim _gate = new(1, 1);
    private bool _ready;

    public EmailScheduleStore(DataStore db) => _db = db;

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
                IF OBJECT_ID('dbo.EmailSchedules') IS NULL
                CREATE TABLE {T} ([Id] NVARCHAR(32) PRIMARY KEY, [OrganizationId] NVARCHAR(64) NULL, [OwnerUserId] NVARCHAR(200) NOT NULL,
                  [TargetKind] NVARCHAR(16) NOT NULL, [TargetId] NVARCHAR(64) NOT NULL, [Title] NVARCHAR(400) NOT NULL, [RecipientsJson] NVARCHAR(MAX) NOT NULL, [Note] NVARCHAR(2000) NULL,
                  [Frequency] NVARCHAR(16) NOT NULL, [DayOfWeek] INT NOT NULL, [DayOfMonth] INT NOT NULL, [Hour] INT NOT NULL, [Minute] INT NOT NULL, [TimeZone] NVARCHAR(64) NOT NULL,
                  [OptionsJson] NVARCHAR(1000) NULL, [BaseUrl] NVARCHAR(300) NULL, [Enabled] BIT NOT NULL, [NextRunAt] DATETIME2 NULL, [LastRunAt] DATETIME2 NULL, [LastOk] BIT NULL,
                  [LastError] NVARCHAR(600) NULL, [FailCount] INT NOT NULL DEFAULT 0, [SentCount] INT NOT NULL DEFAULT 0, [CreatedAt] DATETIME2 NOT NULL);
                IF NOT EXISTS (SELECT 1 FROM sys.indexes WHERE name = 'IX_EmailSchedules_Due' AND object_id = OBJECT_ID('dbo.EmailSchedules'))
                CREATE INDEX IX_EmailSchedules_Due ON {T} ([Enabled], [NextRunAt]);
                """);
            _ready = true;
        }
        finally { _gate.Release(); }
    }

    public async Task<IReadOnlyList<EmailSchedule>> ListAsync(string ownerUserId, string? targetKind, string? targetId, CancellationToken ct)
    {
        await EnsureAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return (await c.QueryAsync<EmailSchedule>($"SELECT {Cols} FROM {T} WHERE OwnerUserId = @ownerUserId AND (@targetKind IS NULL OR (TargetKind = @targetKind AND TargetId = @targetId)) ORDER BY CreatedAt", new { ownerUserId, targetKind, targetId })).ToList();
    }

    public async Task<EmailSchedule?> GetAsync(string id, CancellationToken ct)
    {
        await EnsureAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return await c.QueryFirstOrDefaultAsync<EmailSchedule>($"SELECT {Cols} FROM {T} WHERE Id = @id", new { id });
    }

    public async Task<int> CountAsync(string ownerUserId, CancellationToken ct)
    {
        await EnsureAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return await c.ExecuteScalarAsync<int>($"SELECT COUNT(*) FROM {T} WHERE OwnerUserId = @ownerUserId", new { ownerUserId });
    }

    public async Task<EmailSchedule> CreateAsync(EmailSchedule s, CancellationToken ct)
    {
        await EnsureAsync(ct);
        s.Id = Convert.ToHexString(System.Security.Cryptography.RandomNumberGenerator.GetBytes(12)).ToLowerInvariant();
        s.CreatedAt = DateTime.UtcNow;
        await using var c = await _db.OpenConnectionAsync(ct);
        await c.ExecuteAsync($"INSERT INTO {T} ({Cols}) VALUES (@Id, @OrganizationId, @OwnerUserId, @TargetKind, @TargetId, @Title, @RecipientsJson, @Note, @Frequency, @DayOfWeek, @DayOfMonth, @Hour, @Minute, @TimeZone, @OptionsJson, @BaseUrl, @Enabled, @NextRunAt, @LastRunAt, @LastOk, @LastError, @FailCount, @SentCount, @CreatedAt)", s);
        return s;
    }

    public async Task UpdateAsync(EmailSchedule s, CancellationToken ct)
    {
        await EnsureAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        await c.ExecuteAsync($"UPDATE {T} SET Title = @Title, RecipientsJson = @RecipientsJson, Note = @Note, Frequency = @Frequency, DayOfWeek = @DayOfWeek, DayOfMonth = @DayOfMonth, Hour = @Hour, Minute = @Minute, OptionsJson = @OptionsJson, BaseUrl = @BaseUrl, Enabled = @Enabled, NextRunAt = @NextRunAt, FailCount = @FailCount WHERE Id = @Id", s);
    }

    public async Task DeleteAsync(string id, CancellationToken ct)
    {
        await EnsureAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        await c.ExecuteAsync($"DELETE FROM {T} WHERE Id = @id", new { id });
    }

    /// <summary>الجداول المستحقة الآن (حتى 20 في الدورة).</summary>
    public async Task<IReadOnlyList<EmailSchedule>> DueAsync(DateTime nowUtc, CancellationToken ct)
    {
        await EnsureAsync(ct);
        await using var c = await _db.OpenConnectionAsync(ct);
        return (await c.QueryAsync<EmailSchedule>($"SELECT TOP 20 {Cols} FROM {T} WHERE Enabled = 1 AND NextRunAt IS NOT NULL AND NextRunAt <= @nowUtc ORDER BY NextRunAt", new { nowUtc })).ToList();
    }

    /// <summary>يحجز الدورة: ينقل الموعد للتالي فقط إن لم يسبقه أحد (فلا يُرسل الجدول مرتين).</summary>
    public async Task<bool> ClaimAsync(EmailSchedule s, DateTime next, DateTime nowUtc, CancellationToken ct)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        // «ما زال مستحقًّا» لا مساواة الوقت: معامل DateTime يُرسل بدقة أقل من DATETIME2 فلا تتطابق القيمتان
        return await c.ExecuteAsync($"UPDATE {T} SET NextRunAt = @next WHERE Id = @Id AND NextRunAt <= @nowUtc AND Enabled = 1", new { next, s.Id, nowUtc }) == 1;
    }

    public async Task SetResultAsync(string id, bool ok, string? error, int sent, bool disable, CancellationToken ct)
    {
        await using var c = await _db.OpenConnectionAsync(ct);
        if (error is { Length: > 600 }) error = error[..600];
        await c.ExecuteAsync($"UPDATE {T} SET LastRunAt = @now, LastOk = @ok, LastError = @error, SentCount = SentCount + @sent, FailCount = CASE WHEN @ok = 1 THEN 0 ELSE FailCount + 1 END, Enabled = CASE WHEN @disable = 1 THEN 0 ELSE Enabled END WHERE Id = @id",
            new { id, now = DateTime.UtcNow, ok, error, sent, disable });
    }
}
