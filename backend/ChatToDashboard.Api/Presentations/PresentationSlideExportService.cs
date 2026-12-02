using System.Collections.Concurrent;
using ChatToDashboard.Api.Freeform;
using ChatToDashboard.Api.Rendering;

namespace ChatToDashboard.Api.Presentations;

/// <summary>
/// صور شرائح عرض منشور للتصدير (PowerPoint/PDF بالتصميم نفسه): تُلتقط مرة بمتصفح الخادم وتُحفظ في الذاكرة دقائق بمفتاح
/// (العرض، آخر تعديل) فطلبا PDF ثم PowerPoint لا يصوّران مرتين. المسار عام بلا دخول فللتصوير سقف لكل عرض.
/// </summary>
public sealed class PresentationSlideExportService
{
    private readonly PageRenderService _render;
    private readonly IConfiguration _config;
    private readonly ConcurrentDictionary<string, (string Stamp, DateTime At, List<RenderedImage> Images, bool Truncated)> _cache = new();
    private readonly ConcurrentDictionary<string, SemaphoreSlim> _locks = new();
    private readonly PresentationAssistantService.RateLimiter _limiter = new(8, TimeSpan.FromHours(1));

    public PresentationSlideExportService(PageRenderService render, IConfiguration config) { _render = render; _config = config; }

    /// <summary>نوع التصوير للصفحة: «motion» لمسرح الحركة، «slides» لصفحة بشريحتين فأكثر، وإلا null (ليست شرائح).</summary>
    internal static string? PagedKind(string html)
    {
        if (FreeformScope.FindSlides(html).Count >= 2) return html.Contains("jm-scene", StringComparison.Ordinal) && html.Contains("data-jeem-motion", StringComparison.Ordinal) && !html.Contains("data-jeem-motion-embed", StringComparison.Ordinal) ? "motion" : "slides";
        return html.Contains("data-jeem-motion", StringComparison.Ordinal) && html.Contains("jm-scene", StringComparison.Ordinal) ? "motion" : null;
    }

    public bool Available => _render.ChromiumPath() is not null;

    /// <summary>صور الشرائح، أو null إن لم تكن الصفحة شرائح أو لا متصفح على الخادم. يرمي <see cref="PageRenderException"/> عند الفشل أو بلوغ السقف.</summary>
    public async Task<(List<RenderedImage> Images, bool Truncated)?> SlidesAsync(Presentation p, string html, CancellationToken ct)
    {
        var kind = PagedKind(html);
        if (kind is null || !Available) return null;
        var stamp = p.UpdatedAt.Ticks.ToString(System.Globalization.CultureInfo.InvariantCulture);
        var ttl = TimeSpan.FromMinutes(_config.GetValue("Presentations:ExportCacheMinutes", 15));
        if (_cache.TryGetValue(p.Id, out var hit) && hit.Stamp == stamp && DateTime.UtcNow - hit.At < ttl) return (hit.Images, hit.Truncated);
        var gate = _locks.GetOrAdd(p.Id, _ => new SemaphoreSlim(1, 1));
        await gate.WaitAsync(ct);
        try
        {
            if (_cache.TryGetValue(p.Id, out hit) && hit.Stamp == stamp && DateTime.UtcNow - hit.At < ttl) return (hit.Images, hit.Truncated);
            if (!_limiter.TryConsume(p.Id)) throw new PageRenderException("طلبات تصدير كثيرة لهذا العرض — حاول بعد قليل.");
            var max = _config.GetValue("Presentations:ExportMaxSlides", 120);
            var result = await _render.RenderAsync(new PageRenderRequest { Html = html, Kind = kind, MaxImages = max, Scale = 2, TimeoutSeconds = _config.GetValue("Presentations:ExportTimeoutSeconds", 300) }, ct);
            if (result.Images.Count == 0 || result.Total < 2) return null;
            foreach (var k in _cache.Keys) if (_cache.TryGetValue(k, out var old) && DateTime.UtcNow - old.At > ttl) _cache.TryRemove(k, out _);
            _cache[p.Id] = (stamp, DateTime.UtcNow, result.Images, result.Truncated);
            return (result.Images, result.Truncated);
        }
        finally { gate.Release(); }
    }
}
