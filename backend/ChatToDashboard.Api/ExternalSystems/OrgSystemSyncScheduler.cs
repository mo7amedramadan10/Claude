namespace ChatToDashboard.Api.ExternalSystems;

/// <summary>المزامنة التلقائية للأنظمة الخارجية: كل دقيقة يُفحص ما حان موعده (<c>SyncEveryMinutes</c> يضبطه مسؤول المنظمة لكل
/// نظام)، يُحجز موعده التالي في القاعدة ثم يُسحب — بالمسار نفسه لـ«سحب الآن» (الفشل يُبقي البيانات ويُسجَّل سببه على النظام).
/// الأنظمة تُسحب بالدور حتى لا تتزاحم على القاعدة. يُعطَّل بـ<c>ExternalSystems:SchedulerEnabled=false</c>.</summary>
public sealed class OrgSystemSyncScheduler : BackgroundService
{
    private readonly OrgSystemStore _store;
    private readonly OrgSystemSyncService _sync;
    private readonly IConfiguration _config;
    private readonly ILogger<OrgSystemSyncScheduler> _log;

    public OrgSystemSyncScheduler(OrgSystemStore store, OrgSystemSyncService sync, IConfiguration config, ILogger<OrgSystemSyncScheduler> log)
    { _store = store; _sync = sync; _config = config; _log = log; }

    protected override async Task ExecuteAsync(CancellationToken stop)
    {
        if (!_config.GetValue("ExternalSystems:SchedulerEnabled", true)) return;
        try { await Task.Delay(TimeSpan.FromSeconds(30), stop); } catch (OperationCanceledException) { return; }
        while (!stop.IsCancellationRequested)
        {
            try { await TickAsync(DateTime.UtcNow, stop); }
            catch (OperationCanceledException) when (stop.IsCancellationRequested) { return; }
            catch (Exception ex) { _log.LogWarning(ex, "External systems sync tick failed"); }
            try { await Task.Delay(TimeSpan.FromSeconds(60), stop); } catch (OperationCanceledException) { return; }
        }
    }

    /// <summary>دورة واحدة: يعيد عدد الأنظمة التي سُحبت.</summary>
    public async Task<int> TickAsync(DateTime nowUtc, CancellationToken ct)
    {
        var ran = 0;
        foreach (var s in await _store.DueForSyncAsync(nowUtc, ct))
        {
            var minutes = OrgSystemStore.NormalizeInterval(s.SyncEveryMinutes);
            if (minutes == 0 || SystemCatalog.Find(s.Kind) is { IsService: true }) continue;
            if (!await _store.ClaimSyncAsync(s.Id, nowUtc, nowUtc.AddMinutes(minutes), ct)) continue;
            if (_sync.IsSyncing(s.Id)) continue; // سحب يدوي جارٍ الآن يكفي
            try
            {
                var r = await _sync.SyncAsync(s.Id, ct, incremental: true);
                if (!r.Ok) _log.LogInformation("Scheduled sync of system {Id} failed: {Error}", s.Id, r.Error);
            }
            catch (Exception ex) when (ex is not OperationCanceledException) { _log.LogWarning(ex, "Scheduled sync of system {Id} threw", s.Id); }
            ran++;
        }
        return ran;
    }
}
