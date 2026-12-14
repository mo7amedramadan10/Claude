using System.Collections.Concurrent;
using System.Text.Json.Serialization;
using ChatToDashboard.Api.Data;
using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.Llm;
using Dapper;

namespace ChatToDashboard.Api.Templates;

/// <summary>
/// أرقام المعاينة التوضيحية لنموذج له صفحة بيانات: البيانات التوضيحية نفسها التي يكتبها «ابنِ بأرقام توضيحية»
/// (<see cref="TemplateSampleData.Generate"/> باليوم نفسه) تُحمَّل في جداول مؤقتة على اتصال واحد، وتُنفَّذ عليها جمل عناصر
/// النموذج نفسها — فما يراه المستخدم في المعاينة هو ما تُبنى به اللوحة حرفيًا. الجمل من ملفات العقود لا من المستخدم،
/// والجداول مؤقتة (#) تختفي مع الاتصال. النتيجة مخزّنة في الذاكرة لكل (نموذج، يوم).
/// </summary>
public sealed class TemplateSamplePreviewService
{
    private const int MaxFilterValues = 8;
    private readonly DataStore _db;
    private readonly TemplateDataContracts _contracts;
    private readonly ILogger<TemplateSamplePreviewService> _logger;
    private readonly ConcurrentDictionary<string, Lazy<Task<SamplePreview?>>> _cache = new(StringComparer.Ordinal);

    public TemplateSamplePreviewService(DataStore db, TemplateDataContracts contracts, ILogger<TemplateSamplePreviewService> logger)
    {
        _db = db;
        _contracts = contracts;
        _logger = logger;
    }

    public Task<SamplePreview?> GetAsync(string templateId, CancellationToken ct = default)
    {
        var contract = _contracts.Find(templateId);
        if (contract is null || contract.Interactive) return Task.FromResult<SamplePreview?>(null);
        var key = templateId + "|" + DateTime.Today.ToString("yyyyMMdd");
        if (_cache.Count > 2000) _cache.Clear();
        var lazy = _cache.GetOrAdd(key, _ => new Lazy<Task<SamplePreview?>>(() => BuildAsync(contract, CancellationToken.None)));
        var task = lazy.Value;
        // الفشل لا يُخزَّن: الطلب التالي يحاول من جديد
        task.ContinueWith(t => { if (t.IsFaulted || t.Result is null) _cache.TryRemove(key, out _); }, TaskScheduler.Default);
        return task.WaitAsync(ct);
    }

    /// <summary>اسم الجدول المؤقت لجدول العقد (المفاتيح حروف وأرقام وشرطة سفلية فقط وفق التحقق).</summary>
    internal static string TempName(string key) => "[#s_" + key.Replace("]", "]]") + "]";

    private async Task<SamplePreview?> BuildAsync(TemplateDataContract contract, CancellationToken ct)
    {
        var data = TemplateSampleData.Generate(contract);
        await using var c = await _db.OpenConnectionAsync(ct);
        var qualified = new Dictionary<string, string>(StringComparer.Ordinal);
        foreach (var t in contract.Tables)
        {
            var name = TempName(t.Key);
            qualified[t.Key] = name;
            var cols = string.Join(", ", t.Columns.Select(col => $"{Q(col.Name)} {ContractMatcher.SqlType(col.Type)} NULL"));
            await c.ExecuteAsync(new CommandDefinition($"CREATE TABLE {name} ([__rid] BIGINT IDENTITY(1,1) PRIMARY KEY, {cols})", cancellationToken: ct));
            if (!data.TryGetValue(t.Key, out var rows) || rows.Count == 0) continue;
            // إدراج بدفعات (حد المعاملات في الطلب الواحد 2100)
            var perRow = Math.Max(1, t.Columns.Count);
            var batch = Math.Max(1, Math.Min(500, 2000 / perRow));
            for (var i = 0; i < rows.Count; i += batch)
            {
                var p = new DynamicParameters();
                var values = new List<string>();
                var n = 0;
                foreach (var row in rows.Skip(i).Take(batch))
                {
                    var cells = new List<string>();
                    foreach (var col in t.Columns)
                    {
                        var pn = "p" + n++;
                        p.Add(pn, row.TryGetValue(col.Name, out var v) ? v : null);
                        cells.Add("@" + pn);
                    }
                    values.Add("(" + string.Join(", ", cells) + ")");
                }
                await c.ExecuteAsync(new CommandDefinition(
                    $"INSERT INTO {name} ({string.Join(", ", t.Columns.Select(col => Q(col.Name)))}) VALUES {string.Join(", ", values)}",
                    p, cancellationToken: ct));
            }
        }

        var widgets = new List<SamplePreviewWidget>();
        foreach (var cw in contract.Widgets)
        {
            var w = new SamplePreviewWidget { Title = cw.Title, Type = cw.Type, XKey = cw.XKey, YKey = cw.YKey,
                Series = cw.Series?.Select(s => new SamplePreviewSeries(s.Key, string.IsNullOrWhiteSpace(s.Label) ? s.Key : s.Label)).ToList() };
            try
            {
                var sql = DashboardContractService.Bind(cw.Sql, qualified);
                var rows = (await c.QueryAsync(new CommandDefinition(sql, commandTimeout: 30, cancellationToken: ct)))
                    .Take(AnalyticsTools.MaxRowsReturned)
                    .Select(r => ((IDictionary<string, object?>)r).ToDictionary(kv => kv.Key, kv => Plain(kv.Value)))
                    .ToList();
                w.Rows = rows;
            }
            catch (System.Data.Common.DbException ex)
            {
                _logger.LogWarning(ex, "تعذّر حساب عنصر المعاينة «{Title}» في النموذج {Id}", cw.Title, contract.Id);
                w.Rows = new();
                w.Error = true;
            }
            widgets.Add(w);
        }

        var filters = new List<SamplePreviewFilter>();
        foreach (var f in contract.Filters)
        {
            var col = contract.Tables.FirstOrDefault(t => t.Key == f.Table)?.Columns.FirstOrDefault(x => x.Name == f.Column);
            if (col is null || col.Type != "text" || !qualified.TryGetValue(f.Table, out var tn)) continue;
            var values = (await c.QueryAsync<string>(new CommandDefinition(
                $"SELECT DISTINCT TOP ({MaxFilterValues}) {Q(f.Column)} FROM {tn} WHERE {Q(f.Column)} IS NOT NULL AND {Q(f.Column)} <> N'' ORDER BY {Q(f.Column)}",
                cancellationToken: ct))).ToList();
            if (values.Count >= 2) filters.Add(new SamplePreviewFilter(f.Label, values));
            if (filters.Count >= 5) break;
        }
        return new SamplePreview(contract.Id, widgets, filters);
    }

    private static string Q(string name) => "[" + name.Replace("]", "]]") + "]";

    /// <summary>القيم بشكل يسلسله JSON بلا مفاجآت: التاريخ نصًّا yyyy-MM-dd، والأرقام double.</summary>
    private static object? Plain(object? v) => v switch
    {
        null or DBNull => null,
        DateTime d => d.TimeOfDay == TimeSpan.Zero ? d.ToString("yyyy-MM-dd") : d.ToString("yyyy-MM-dd HH:mm"),
        DateTimeOffset d => d.ToString("yyyy-MM-dd"),
        decimal m => (double)m,
        float f => (double)f,
        long l => (double)l,
        int i => (double)i,
        short s => (double)s,
        byte b => (double)b,
        _ => v,
    };
}

public sealed record SamplePreview(
    [property: JsonPropertyName("templateId")] string TemplateId,
    [property: JsonPropertyName("widgets")] List<SamplePreviewWidget> Widgets,
    [property: JsonPropertyName("filters")] List<SamplePreviewFilter> Filters);

public sealed class SamplePreviewWidget
{
    [JsonPropertyName("title")] public string Title { get; set; } = "";
    [JsonPropertyName("type")] public string Type { get; set; } = "table";
    [JsonPropertyName("xKey")] public string? XKey { get; set; }
    [JsonPropertyName("yKey")] public string? YKey { get; set; }
    [JsonPropertyName("series")] public List<SamplePreviewSeries>? Series { get; set; }
    [JsonPropertyName("rows")] public List<Dictionary<string, object?>> Rows { get; set; } = new();
    [JsonPropertyName("error")] public bool Error { get; set; }
}

public sealed record SamplePreviewSeries([property: JsonPropertyName("key")] string Key, [property: JsonPropertyName("label")] string Label);

public sealed record SamplePreviewFilter([property: JsonPropertyName("label")] string Label, [property: JsonPropertyName("values")] List<string> Values);
