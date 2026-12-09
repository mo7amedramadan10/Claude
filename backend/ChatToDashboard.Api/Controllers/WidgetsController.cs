using Microsoft.AspNetCore.Authorization;
using System.Text.Json.Serialization;
using ChatToDashboard.Api.Users;
using ChatToDashboard.Api.Widgets;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

/// <summary>Body of POST /api/widgets/forecast.</summary>
public class ForecastWidgetRequest
{
    [JsonPropertyName("labels")] public List<string> Labels { get; set; } = new();
    [JsonPropertyName("values")] public List<double> Values { get; set; } = new();
    [JsonPropertyName("periods")] public int Periods { get; set; } = 3;
    [JsonPropertyName("seasonLength")] public int? SeasonLength { get; set; }
}

public class ForecastWidgetResponse
{
    [JsonPropertyName("method")] public string Method { get; set; } = "";
    [JsonPropertyName("r2")] public double R2 { get; set; }
    [JsonPropertyName("labels")] public List<string> Labels { get; set; } = new();
    [JsonPropertyName("values")] public List<double> Values { get; set; } = new();
    [JsonPropertyName("lower")] public List<double> Lower { get; set; } = new();
    [JsonPropertyName("upper")] public List<double> Upper { get; set; } = new();
    [JsonPropertyName("note")] public string? Note { get; set; }
}

/// <summary>
/// The deterministic "Add Widget" / edit-widget path: a structured query (metric,
/// aggregation, dimension, time range — chosen through the wizard UI, no SQL involved)
/// executed directly against the data, without calling the LLM. See
/// <see cref="WidgetQueryService"/> for why this exists and how it stays safe.
/// </summary>
[ApiController]
[Route("api/widgets")]
public class WidgetsController : ControllerBase
{
    private readonly WidgetQueryService _service;
    private readonly PermissionsService _permissions;

    internal const int MaxForecastPoints = 2000;
    private static readonly Presentations.PresentationAssistantService.RateLimiter AnonForecastLimiter = new(30, TimeSpan.FromMinutes(10));

    public WidgetsController(WidgetQueryService service, PermissionsService permissions)
    {
        _service = service;
        _permissions = permissions;
    }

    [HttpPost("fields")]
    public async Task<IActionResult> Fields([FromBody] WidgetFieldsRequest request, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var effective = await _permissions.GetEffectiveSelectionAsync(user, request.Sources, ct);
        return Ok(await _service.GetAvailableFieldsAsync(effective, ct));
    }

    [HttpPost("query")]
    public async Task<IActionResult> Query([FromBody] WidgetQueryEnvelope body, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var effective = await _permissions.GetEffectiveSelectionAsync(user, body.Sources, ct);
        try
        {
            return Ok(await _service.ExecuteAsync(body.Query, effective, ct));
        }
        catch (WidgetQueryValidationException ex)
        {
            return BadRequest(new { error = ex.Message });
        }
    }

    /// <summary>
    /// The "🔮 توقّع الأشهر الجاية" button: a real statistical forecast (see ForecastService)
    /// computed directly on whatever data a chart already has client-side — works identically
    /// for a wizard-built widget or a chat-authored one, since neither the original SQL nor an
    /// LLM call is needed, just the numbers already on screen.
    /// </summary>
    /// <remarks>
    /// مفتوح للزوار (2026-12-09، قرار المستخدم): زر التوقع يظهر في رابط المشاركة العام، والخدمة لا تلمس قاعدة البيانات —
    /// تحسب فقط على الأرقام المرسلة. الحماية: حد للمدخلات (MaxForecastPoints) وسقف طلبات للزائر المجهول لكل عنوان IP.
    /// </remarks>
    [HttpPost("forecast")]
    [AllowAnonymous]
    public async Task<IActionResult> Forecast([FromBody] ForecastWidgetRequest request, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null && !AnonForecastLimiter.TryConsume(HttpContext.Connection.RemoteIpAddress?.ToString() ?? "anon"))
            return StatusCode(429, new { error = "طلبات توقع كثيرة في وقت قصير — انتظر قليلًا ثم حاول." });

        if (request.Values is null || request.Values.Count < 2)
            return BadRequest(new { error = "محتاج نقطتين بيانات على الأقل عشان نقدر نتوقع." });

        if (request.Values.Count > MaxForecastPoints || request.Labels.Count > MaxForecastPoints)
            return BadRequest(new { error = $"الحد الأقصى للتوقع {MaxForecastPoints} نقطة." });
        var periods = Math.Clamp(request.Periods <= 0 ? 3 : request.Periods, 1, 12);
        ForecastOutcome outcome;
        try
        {
            outcome = ForecastService.Forecast(request.Values, periods, request.SeasonLength);
        }
        catch (InvalidOperationException ex)
        {
            return BadRequest(new { error = ex.Message });
        }

        var labels = Enumerable.Range(1, periods).Select(h => $"توقّع +{h}").ToList();
        return Ok(new ForecastWidgetResponse
        {
            Method = outcome.Method,
            R2 = outcome.RSquared,
            Note = outcome.Note,
            Labels = labels,
            Values = outcome.Points.Select(p => Math.Round(p.Value, 2)).ToList(),
            Lower = outcome.Points.Select(p => Math.Round(p.Lower, 2)).ToList(),
            Upper = outcome.Points.Select(p => Math.Round(p.Upper, 2)).ToList(),
        });
    }

    /// <summary>
    /// The dashboard-filter path for a chat-authored widget (one with a stored `query` — see
    /// DashboardWidget.Query — rather than the wizard's full structured query). Re-runs that
    /// widget's own SQL with the active filter(s) spliced in server-side; see
    /// WidgetQueryService.ExecuteSqlFilterAsync for why this is safe despite taking SQL text
    /// from the client, and for the cases it can't handle (the widget is simply left
    /// "غير متأثر بالفلتر" rather than risking a wrong result).
    /// </summary>
    [HttpPost("sql-filter")]
    public async Task<IActionResult> SqlFilter([FromBody] SqlFilterRequest request, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var effective = await _permissions.GetEffectiveSelectionAsync(user, request.Sources, ct);
        try
        {
            return Ok(await _service.ExecuteSqlFilterAsync(request.Table, request.Sql, request.Filters, effective, ct));
        }
        catch (WidgetQueryValidationException ex)
        {
            return BadRequest(new { error = ex.Message });
        }
    }

    /// <summary>أقصى عدد عناصر في طلب دفعة واحد، وعدد ما يُنفَّذ منها في وقت واحد.</summary>
    internal const int MaxBatchItems = 80;
    private const int BatchParallelism = 4;

    /// <summary>
    /// تطبيق الفلاتر على كل عناصر اللوحة في طلب واحد. المصادر والصلاحيات والمخطط تُحسب مرة واحدة (كانت تُحسب لكل عنصر في
    /// طلبه المستقل — 32 مرة للوحة بـ32 عنصرًا)، والاستعلامات تُنفَّذ بالتوازي بحد. النتيجة بترتيب العناصر: لكل عنصر
    /// <c>{data}</c> أو <c>{error}</c> (فشل عنصر لا يُسقط الباقي).
    /// </summary>
    [HttpPost("sql-filter/batch")]
    public async Task<IActionResult> SqlFilterBatch([FromBody] SqlFilterBatchRequest request, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        if (request.Items.Count > MaxBatchItems) return BadRequest(new { error = $"أقصى عدد عناصر في الطلب {MaxBatchItems}." });
        var effective = await _permissions.GetEffectiveSelectionAsync(user, request.Sources, ct);
        var scope = await _service.PrepareScopeAsync(effective, ct);
        var results = new object?[request.Items.Count];
        using var gate = new SemaphoreSlim(BatchParallelism);
        await Task.WhenAll(request.Items.Select(async (item, i) =>
        {
            await gate.WaitAsync(ct);
            try { results[i] = new { data = (await _service.ExecuteSqlFilterAsync(item.Table, item.Sql, request.Filters, effective, scope, ct)).Data }; }
            catch (WidgetQueryValidationException ex) { results[i] = new { error = ex.Message }; }
            catch (Exception ex) when (ex is not OperationCanceledException) { results[i] = new { error = "تعذّر تنفيذ استعلام هذا العنصر." }; }
            finally { gate.Release(); }
        }));
        return Ok(new { items = results });
    }

    /// <summary>التغيّر عن الفترة السابقة لعدة مؤشرات في طلب واحد (السياق نفسه مرة واحدة). لكل مؤشر <c>delta</c> أو null.</summary>
    [HttpPost("kpi-delta/batch")]
    public async Task<IActionResult> KpiDeltaBatch([FromBody] SqlFilterBatchRequest request, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        if (request.Items.Count > MaxBatchItems) return BadRequest(new { error = $"أقصى عدد عناصر في الطلب {MaxBatchItems}." });
        var effective = await _permissions.GetEffectiveSelectionAsync(user, request.Sources, ct);
        var scope = await _service.PrepareScopeAsync(effective, ct);
        var results = new KpiDeltaResult?[request.Items.Count];
        using var gate = new SemaphoreSlim(BatchParallelism);
        await Task.WhenAll(request.Items.Select(async (item, i) =>
        {
            await gate.WaitAsync(ct);
            try { results[i] = await _service.ComputeKpiDeltaAsync(item.Table, item.Sql, request.Filters, effective, scope, ct); }
            catch (Exception ex) when (ex is not OperationCanceledException) { results[i] = null; }
            finally { gate.Release(); }
        }));
        return Ok(new { items = results.Select(d => new { delta = d }) });
    }

    /// <summary>بطاقة المؤشر: التغيّر بين آخر 30 يومًا والـ30 السابقة بإعادة تنفيذ استعلام المؤشر على نافذتين.</summary>
    [HttpPost("kpi-delta")]
    public async Task<IActionResult> KpiDelta([FromBody] SqlFilterRequest request, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var effective = await _permissions.GetEffectiveSelectionAsync(user, request.Sources, ct);
        try
        {
            return Ok(new { delta = await _service.ComputeKpiDeltaAsync(request.Table, request.Sql, request.Filters, effective, ct) });
        }
        catch (WidgetQueryValidationException) { return Ok(new { delta = (KpiDeltaResult?)null }); }
        catch (Exception) { return Ok(new { delta = (KpiDeltaResult?)null }); }
    }

    /// <summary>Real DISTINCT values for one column — the only legitimate filter-option source.</summary>
    [HttpPost("filter-values")]
    public async Task<IActionResult> FilterValues([FromBody] FilterValuesRequest request, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var effective = await _permissions.GetEffectiveSelectionAsync(user, request.Sources, ct);
        try
        {
            return Ok(await _service.GetFilterValuesAsync(request.Table, request.Field, effective, ct));
        }
        catch (WidgetQueryValidationException ex)
        {
            return BadRequest(new { error = ex.Message });
        }
    }
}
