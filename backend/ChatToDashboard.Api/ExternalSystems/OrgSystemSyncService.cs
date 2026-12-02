using System.Collections.Concurrent;
using System.Text;
using System.Text.Json;
using ChatToDashboard.Api.Data;
using ChatToDashboard.Api.Entities;
using ChatToDashboard.Api.Repository;
using ChatToDashboard.Api.Semantics;

namespace ChatToDashboard.Api.ExternalSystems;

/// <param name="Changed">في سحب المتغيّر فقط: عدد العناصر التي جُلبت (متغيّرة وجديدة)؛ null في السحب الكامل.</param>
public record SyncedTable(string Key, string Name, int Rows, int Columns, int? Changed = null);
public record SyncOutcome(bool Ok, string? Error, IReadOnlyList<SyncedTable> Tables, int Entities);

/// <summary>
/// يسحب بيانات نظام خارجي مرة ويكتب كل جدول ملفًّا في «البيانات» لكل كيان مسموح له، بمصدر داخلي
/// <c>jeem-system://&lt;systemId&gt;/&lt;dataset&gt;</c> — فيدخل مسار الملفات المعتاد (المصادر، طبقة المعنى، اللوحات، التصاميم) بلا استثناء.
/// الجداول بلا صاحب فيراها كل أعضاء الكيان. الكيان الذي سُحبت صلاحيته تُحذف جداوله.
/// </summary>
public class OrgSystemSyncService
{
    public const string Scheme = "jeem-system://";
    public const string Category = "أنظمة خارجية";
    private readonly OrgSystemStore _store;
    private readonly SystemFetcher _fetcher;
    private readonly RepositoryStore _repo;
    private readonly EntityStore _entities;
    private readonly ColumnSemanticsService _semantics;
    private readonly ColumnSemanticsStore _semanticsStore;
    private readonly ILogger<OrgSystemSyncService> _log;
    private readonly ConcurrentDictionary<string, SemaphoreSlim> _locks = new();
    private readonly ConcurrentDictionary<string, byte> _syncing = new();

    public OrgSystemSyncService(OrgSystemStore store, SystemFetcher fetcher, RepositoryStore repo, EntityStore entities,
        ColumnSemanticsService semantics, ColumnSemanticsStore semanticsStore, ILogger<OrgSystemSyncService> log)
    { _store = store; _fetcher = fetcher; _repo = repo; _entities = entities; _semantics = semantics; _semanticsStore = semanticsStore; _log = log; }

    public static string SourceUrlOf(string systemId, string dataset) => Scheme + systemId + "/" + Uri.EscapeDataString(dataset);

    public static (string SystemId, string Dataset)? Parse(string? url)
    {
        if (url is null || !url.StartsWith(Scheme, StringComparison.OrdinalIgnoreCase)) return null;
        var rest = url[Scheme.Length..]; var slash = rest.IndexOf('/');
        return slash <= 0 ? null : (rest[..slash], Uri.UnescapeDataString(rest[(slash + 1)..]));
    }

    public bool IsSyncing(string systemId) => _syncing.ContainsKey(systemId);

    /// <summary>الكيانات المسموح لها بالنظام الآن (كل كيانات المنظمة، أو المسمّاة منها).</summary>
    public async Task<IReadOnlyList<Entity>> AllowedEntitiesAsync(OrgSystem s, CancellationToken ct)
    {
        var all = await _entities.ListByOrganizationAsync(s.OrganizationId, ct);
        if (s.AllEntities) return all;
        var ids = (await _store.EntityIdsAsync(s.Id, ct)).ToHashSet();
        return all.Where(e => ids.Contains(e.Id)).ToList();
    }

    public void SyncInBackground(string systemId)
    {
        _ = Task.Run(async () =>
        {
            try { await SyncAsync(systemId, CancellationToken.None); }
            catch (Exception ex) { _log.LogWarning(ex, "External system sync failed for {SystemId}", systemId); }
        });
    }

    /// <summary>أقصى مدة بين سحبين كاملين لنظام يُسحب متغيّره فقط (صمام أمان لأي عنصر فات السحب الجزئي).</summary>
    public static readonly TimeSpan FullEvery = TimeSpan.FromHours(24);

    /// <param name="incremental">سحب المتغيّر فقط إن دعمه النظام ووُجدت حالة سابقة صالحة (المزامنة التلقائية)؛ false = سحب كامل
    /// (الحفظ و«سحب الآن»).</param>
    public async Task<SyncOutcome> SyncAsync(string systemId, CancellationToken ct, bool incremental = false)
    {
        var gate = _locks.GetOrAdd(systemId, _ => new SemaphoreSlim(1, 1));
        await gate.WaitAsync(ct);
        _syncing[systemId] = 1;
        try
        {
            var s = await _store.FindAsync(systemId, ct);
            if (s is null) return new(false, "النظام غير موجود.", Array.Empty<SyncedTable>(), 0);
            // نظام خدمة (بريد المنصة): لا بيانات تُسحب منه
            if (SystemCatalog.Find(s.Kind) is { IsService: true }) return new(true, null, Array.Empty<SyncedTable>(), 0);
            var allowed = s.Enabled ? await AllowedEntitiesAsync(s, ct) : Array.Empty<Entity>();
            await RemoveFilesAsync(s.Id, keepEntityIds: allowed.Select(e => e.Id).ToHashSet(), ct);
            if (!s.Enabled) return new(true, null, Array.Empty<SyncedTable>(), 0);
            if (allowed.Count == 0) return new(true, null, Array.Empty<SyncedTable>(), 0);
            var def = SystemCatalog.Find(s.Kind);
            if (def is null) return await FailAsync(s, "نوع النظام لم يعد مدعومًا.", ct);
            var values = _store.AllValues(s);
            if (values is null) return await FailAsync(s, "تعذّرت قراءة بيانات الدخول المحفوظة — أعد إدخالها.", ct);
            List<FetchedTable> tables; FetchOutcome outcome;
            try
            {
                FetchState? prior = null;
                if (incremental && SystemFetcher.SupportsIncremental(def))
                {
                    prior = await _store.GetSyncStateAsync(s.Id, ct);
                    if (prior is not null && DateTime.UtcNow - prior.FullAt > FullEvery) prior = null;
                }
                outcome = await _fetcher.FetchWithStateAsync(def, values, prior, ct);
                tables = outcome.Tables;
            }
            catch (SystemFetchException ex) { return await FailAsync(s, ex.Message, ct); }
            catch (Exception ex) when (ex is not OperationCanceledException) { _log.LogWarning(ex, "Fetch failed for system {Kind}", s.Kind); return await FailAsync(s, "تعذّر السحب: خطأ غير متوقع.", ct); }
            tables = tables.Where(t => t.Headers.Count > 0 && t.Rows.Count > 0).ToList();
            if (tables.Count == 0) return await FailAsync(s, "الاتصال نجح لكن النظام لم يُعد أي سجلات.", ct);
            // لا شيء تغيّر منذ آخر سحب وكل كيان مسموح عنده جدوله: لا إعادة كتابة للجداول
            var existingFiles = await _repo.FindBySourcePrefixAsync(Scheme + s.Id + "/", ct);
            var skipWrite = outcome.Delta is { Unchanged: true } && allowed.All(e => tables.All(t => existingFiles.Any(f => f.EntityId == e.Id && f.SourceUrl == SourceUrlOf(s.Id, t.Key))));
            if (!skipWrite)
                foreach (var entity in allowed)
                    foreach (var t in tables)
                        await UpsertAsync(s, entity.Id, t, ct);
            if (outcome.State is not null) await _store.SetSyncStateAsync(s.Id, outcome.State, ct);
            // جداول لم تعد تأتي من النظام (جدول اختياري أُلغي) تُحذف
            var keys = tables.Select(t => SourceUrlOf(s.Id, t.Key)).ToHashSet();
            foreach (var f in await _repo.FindBySourcePrefixAsync(Scheme + s.Id + "/", ct))
                if (f.SourceUrl is not null && !keys.Contains(f.SourceUrl)) await DeleteFileAsync(f, ct);
            var summary = tables.Select(t => new SyncedTable(t.Key, t.Name, t.Rows.Count, t.Headers.Count, outcome.Incremental ? outcome.Delta?.Fetched : null)).ToList();
            await _store.SetSyncResultAsync(s.Id, null, JsonSerializer.Serialize(summary.Select(x => new { key = x.Key, name = x.Name, rows = x.Rows, columns = x.Columns, changed = x.Changed })), ct);
            return new(true, null, summary, allowed.Count);
        }
        finally { _syncing.TryRemove(systemId, out _); gate.Release(); }
    }

    private async Task<SyncOutcome> FailAsync(OrgSystem s, string error, CancellationToken ct)
    {
        await _store.SetSyncResultAsync(s.Id, error, null, ct);
        foreach (var f in await _repo.FindBySourcePrefixAsync(Scheme + s.Id + "/", ct))
            await _repo.SetSourceAsync(f.Id, f.SourceUrl, f.LastSyncedAt, error, null, null, ct);
        return new(false, error, Array.Empty<SyncedTable>(), 0);
    }

    internal static ParsedUpload BuildUpload(FetchedTable t)
    {
        var sb = new StringBuilder();
        sb.AppendLine(string.Join(",", t.Headers.Select(Csv)));
        foreach (var r in t.Rows) sb.AppendLine(string.Join(",", r.Select(Csv)));
        var body = Encoding.UTF8.GetBytes(sb.ToString());
        var content = new byte[body.Length + 3]; content[0] = 0xEF; content[1] = 0xBB; content[2] = 0xBF; Buffer.BlockCopy(body, 0, content, 3, body.Length);
        return new ParsedUpload(t.Name + ".csv", "csv", TabularFileParser.InferTypes((t.Headers.ToList(), t.Rows)), null, 0, content);
    }

    private static string Csv(string? v) => v is null ? "" : v.IndexOfAny(new[] { ',', '"', '\n', '\r' }) >= 0 ? "\"" + v.Replace("\"", "\"\"") + "\"" : v;

    public static string DisplayNameOf(string systemName, FetchedTable t, int tableCount) =>
        tableCount <= 1 || string.Equals(systemName, t.Name, StringComparison.OrdinalIgnoreCase) ? systemName : systemName + " — " + t.Name;

    private async Task UpsertAsync(OrgSystem s, string entityId, FetchedTable t, CancellationToken ct)
    {
        var url = SourceUrlOf(s.Id, t.Key);
        var parsed = BuildUpload(t);
        var existing = (await _repo.FindBySourcePrefixAsync(url, ct)).FirstOrDefault(f => f.SourceUrl == url && f.EntityId == entityId);
        if (existing is null)
        {
            var def = SystemCatalog.Find(s.Kind);
            var saved = await _repo.SaveAsync(parsed, DisplayNameOf(s.Name, t, def?.Datasets.Length ?? 1),
                $"بيانات مسحوبة من النظام الخارجي «{s.Name}» ({def?.Name ?? s.Kind}). تُحدَّث بالمزامنة من «الأنظمة الخارجية».", Category, "", entityId, ct);
            await _repo.SetSourceAsync(saved.Id, url, DateTime.UtcNow, null, null, null, ct);
            _semantics.AnalyzeInBackground(saved.EntityId, saved.TableName);
            return;
        }
        var before = await _repo.GetColumnsAsync(existing.Id, ct);
        var updated = await _repo.UpdateDataAsync(existing.Id, parsed, ct);
        await _repo.SetSourceAsync(existing.Id, url, DateTime.UtcNow, null, null, null, ct);
        var after = await _repo.GetColumnsAsync(existing.Id, ct);
        if (!before.SequenceEqual(after)) _semantics.AnalyzeInBackground(updated?.EntityId, updated?.TableName);
    }

    /// <summary>يحذف جداول النظام من كل كيان ليس في <paramref name="keepEntityIds"/> (null = من كل الكيانات).</summary>
    public async Task RemoveFilesAsync(string systemId, HashSet<string>? keepEntityIds, CancellationToken ct)
    {
        foreach (var f in await _repo.FindBySourcePrefixAsync(Scheme + systemId + "/", ct))
            if (keepEntityIds is null || f.EntityId is null || !keepEntityIds.Contains(f.EntityId)) await DeleteFileAsync(f, ct);
    }

    private async Task DeleteFileAsync(RepositoryFile f, CancellationToken ct)
    {
        try
        {
            await _repo.DeleteAsync(f.Id, ct);
            if (!string.IsNullOrEmpty(f.EntityId) && !string.IsNullOrEmpty(f.TableName)) await _semanticsStore.DeleteForTableAsync(f.EntityId, f.TableName, ct);
        }
        catch (Exception ex) when (ex is not OperationCanceledException) { _log.LogWarning(ex, "Could not remove system table file {FileId}", f.Id); }
    }
}
