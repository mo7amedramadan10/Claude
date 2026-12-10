using System.Collections.Concurrent;
using System.Net;
using System.Net.Sockets;
using Microsoft.AspNetCore.Hosting.Server;
using Microsoft.AspNetCore.Hosting.Server.Features;
using PuppeteerSharp;
using PuppeteerSharp.Media;

namespace ChatToDashboard.Api.Rendering;

/// <summary>صورة ناتجة عن تصوير صفحة: شريحة، مشهد، أو مقطع من صفحة طويلة.</summary>
public sealed record RenderedImage(byte[] Bytes, int Width, int Height, int Index);

/// <summary>طلب تصوير صفحة تصميم: نوعها يحدد الطريقة (شرائح/مشاهد: صورة لكل واحدة؛ غيرها: الصفحة كاملة مقطّعة).</summary>
public sealed class PageRenderRequest
{
    public string Html { get; set; } = "";
    /// <summary>doc | slides | design | dashboard | motion.</summary>
    public string Kind { get; set; } = "design";
    /// <summary>فهارس الشرائح المطلوبة (من صفر)؛ null = الكل حتى <see cref="MaxImages"/>.</summary>
    public List<int>? Slides { get; set; }
    public int MaxImages { get; set; } = 20;
    /// <summary>كثافة لقطة الشرائح (null = 1). التصدير إلى PowerPoint/PDF يطلب 2 لصورة واضحة عند العرض.</summary>
    public double? Scale { get; set; }
    /// <summary>مهلة هذه المهمة بالثواني (null = <c>Rendering:TimeoutSeconds</c>) — لعرض طويل يُصدَّر كاملًا.</summary>
    public int? TimeoutSeconds { get; set; }
    /// <summary>نسخة نصية: الصفحة تُقرأ شجرة نص وأنماط (<see cref="EmailDomWalker"/>) وتُصوَّر الرسوم والصور فقط. للصفحات العادية لا الشرائح.</summary>
    public bool Rich { get; set; }
    /// <summary>بدل <see cref="Html"/>: مسار على الخادم نفسه يُفتح كما هو (مثل صفحة لوحة متابعة منشورة <c>/?share=…&amp;mailshot=1</c>).
    /// الصفحة من كودنا لا من المستخدم، ويُسمح لها فقط بما في <see cref="Allow"/> زيادةً على الملفات الثابتة.</summary>
    public string? SelfPath { get; set; }
    /// <summary>واجهات الخادم المسموحة لصفحة <see cref="SelfPath"/> بالاسم: (الطريقة، نمط المسار كاملًا).</summary>
    public List<RenderAllow> Allow { get; set; } = new();
}

/// <summary>استثناء شبكة لمهمة تصوير واحدة: طريقة HTTP ونمط يطابق المسار كله.</summary>
public sealed record RenderAllow(string Method, System.Text.RegularExpressions.Regex Path);

public sealed class PageRenderResult
{
    public List<RenderedImage> Images { get; } = new();
    /// <summary>عدد الشرائح/المشاهد في الصفحة (صفر لصفحة عادية).</summary>
    public int Total { get; set; }
    /// <summary>هل اقتُطع الناتج (شرائح أكثر من الحد، أو صفحة أطول من الحد).</summary>
    public bool Truncated { get; set; }
    public string Lang { get; set; } = "ar";
    /// <summary>شجرة النسخة النصية {tree, dir, rootBg} (null = الرسالة صور فقط).</summary>
    public string? BodyJson { get; set; }
}

/// <summary>التصوير غير متاح (لا متصفح) أو فشل — برسالة تصلح للعرض على المستخدم.</summary>
public sealed class PageRenderException : Exception { public PageRenderException(string message, Exception? inner = null) : base(message, inner) { } }

/// <summary>يصوّر صفحات التصميم بمتصفح Chromium بلا واجهة يعمل على الخادم نفسه (لنسخة البريد وما شابه).
/// المتصفح يُشغَّل لكل مهمة ويُغلق بعدها (لا ذاكرة مشغولة بلا عمل)، والمهام بالدور (<c>Rendering:Parallelism</c>، افتراضيًا 1).
/// الصفحة تُحمَّل من مسار داخلي بمفتاح مؤقت، وكل طلب شبكة منها يمر بـ<see cref="RenderNetworkPolicy"/>: أصول المنصة
/// الثابتة فقط من الخادم نفسه، والروابط الخارجية تُجلب عبر عميل محروس لا يصل إلى عناوين داخلية.</summary>
public sealed class PageRenderService
{
    public const string PagePath = "/api/render/page/";
    private readonly IConfiguration _config;
    private readonly IServer _server;
    private readonly ILogger<PageRenderService> _log;
    private readonly SemaphoreSlim _gate;
    private readonly ConcurrentDictionary<string, string> _pages = new();
    private readonly ConcurrentDictionary<string, (byte[] Body, string ContentType, DateTime At)> _extCache = new();
    private long _extCacheBytes;
    private readonly HttpClient _external;

    public PageRenderService(IConfiguration config, IServer server, ILogger<PageRenderService> log)
    {
        _config = config; _server = server; _log = log;
        _gate = new SemaphoreSlim(Math.Clamp(config.GetValue("Rendering:Parallelism", 1), 1, 4));
        _external = RenderNetworkPolicy.CreateGuardedClient();
    }

    /// <summary>مسار Chromium: <c>Rendering:ChromiumPath</c> ثم متغيرات البيئة ثم الأماكن المعتادة (Chromium/Chrome على لينكس وماك،
    /// وChrome ثم Edge على ويندوز). null = غير موجود.</summary>
    public string? ChromiumPath()
    {
        foreach (var p in Candidates()) if (!string.IsNullOrWhiteSpace(p) && File.Exists(p)) return p;
        return null;
    }

    private IEnumerable<string?> Candidates()
    {
        yield return _config["Rendering:ChromiumPath"];
        yield return Environment.GetEnvironmentVariable("CHROMIUM_PATH");
        yield return Environment.GetEnvironmentVariable("PUPPETEER_EXECUTABLE_PATH");
        if (OperatingSystem.IsWindows())
        {
            foreach (var root in new[] { Environment.GetEnvironmentVariable("ProgramFiles"), Environment.GetEnvironmentVariable("ProgramFiles(x86)"), Environment.GetEnvironmentVariable("LocalAppData") })
            {
                if (string.IsNullOrEmpty(root)) continue;
                yield return Path.Combine(root, "Google", "Chrome", "Application", "chrome.exe");
                yield return Path.Combine(root, "Chromium", "Application", "chrome.exe");
                yield return Path.Combine(root, "Microsoft", "Edge", "Application", "msedge.exe");
            }
            yield break;
        }
        if (OperatingSystem.IsMacOS())
        {
            yield return "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
            yield return "/Applications/Chromium.app/Contents/MacOS/Chromium";
            yield return "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge";
            yield break;
        }
        yield return "/usr/bin/chromium";
        yield return "/usr/bin/chromium-browser";
        yield return "/usr/bin/google-chrome";
        yield return "/usr/bin/google-chrome-stable";
        yield return "/opt/pw-browsers/chromium";
    }

    public const string UnavailableMessage = "التصوير غير متاح على هذا الخادم: لم أجد متصفح Chromium. ثبّته (أو Chrome/Edge) أو اضبط مساره في الإعداد Rendering:ChromiumPath.";

    /// <summary>عنوان هذا الخادم كما يراه المتصفح الداخلي: <c>Rendering:SelfBaseUrl</c> إن ضُبط، وإلا أول عنوان يستمع إليه الخادم.</summary>
    public string SelfBaseUrl()
    {
        var configured = _config["Rendering:SelfBaseUrl"]?.Trim();
        if (!string.IsNullOrEmpty(configured)) return configured.TrimEnd('/');
        var addresses = _server.Features.Get<IServerAddressesFeature>()?.Addresses ?? Array.Empty<string>();
        var a = addresses.FirstOrDefault(x => x.StartsWith("http://", StringComparison.OrdinalIgnoreCase)) ?? addresses.FirstOrDefault() ?? "http://127.0.0.1:5000";
        return a.Replace("://0.0.0.0", "://127.0.0.1").Replace("://[::]", "://127.0.0.1").Replace("://*", "://127.0.0.1").Replace("://+", "://127.0.0.1").Replace("://localhost", "://127.0.0.1").TrimEnd('/');
    }

    /// <summary>الصفحة المسجَّلة للمفتاح المؤقت (يقرؤها مسار التقديم الداخلي ما دامت المهمة جارية).</summary>
    public string? PageFor(string token) => _pages.TryGetValue(token, out var html) ? html : null;

    public async Task<PageRenderResult> RenderAsync(PageRenderRequest request, CancellationToken ct)
    {
        var exe = ChromiumPath() ?? throw new PageRenderException(UnavailableMessage);
        if (!await _gate.WaitAsync(TimeSpan.FromSeconds(90), ct)) throw new PageRenderException("خدمة التصوير مشغولة الآن — حاول بعد قليل.");
        var token = Convert.ToHexString(System.Security.Cryptography.RandomNumberGenerator.GetBytes(16)).ToLowerInvariant();
        if (request.SelfPath is null) _pages[token] = request.Html;
        IBrowser? browser = null;
        try
        {
            using var limit = CancellationTokenSource.CreateLinkedTokenSource(ct);
            limit.CancelAfter(TimeSpan.FromSeconds(request.TimeoutSeconds ?? _config.GetValue("Rendering:TimeoutSeconds", 120)));
            var args = new List<string> { "--disable-dev-shm-usage", "--disable-gpu", "--hide-scrollbars", "--force-color-profile=srgb", "--font-render-hinting=none", "--mute-audio", "--no-first-run", "--disable-extensions" };
            if (_config.GetValue("Rendering:NoSandbox", !OperatingSystem.IsWindows())) args.Add("--no-sandbox");
            browser = await Puppeteer.LaunchAsync(new LaunchOptions { Headless = true, ExecutablePath = exe, Args = args.ToArray(), AcceptInsecureCerts = true, Timeout = 30000 });
            return await CaptureAsync(browser, request, token, limit.Token);
        }
        catch (PageRenderException) { throw; }
        catch (OperationCanceledException) when (!ct.IsCancellationRequested) { throw new PageRenderException("انتهت مهلة تصوير الصفحة — جرّب عددًا أقل من الشرائح."); }
        catch (Exception ex) when (ex is not OperationCanceledException)
        {
            _log.LogWarning(ex, "Page render failed");
            throw new PageRenderException("تعذّر تصوير الصفحة: " + ex.Message, ex);
        }
        finally
        {
            _pages.TryRemove(token, out _);
            if (browser is not null) { try { await browser.CloseAsync(); } catch { } try { browser.Dispose(); } catch { } }
            _gate.Release();
        }
    }

    private async Task<PageRenderResult> CaptureAsync(IBrowser browser, PageRenderRequest request, string token, CancellationToken ct)
    {
        var self = new Uri(SelfBaseUrl());
        var paged = request.Kind is "slides" or "motion";
        var board = request.SelfPath is not null;
        var width = paged ? 1280 : request.Kind == "doc" || board ? 820 : 760;
        var scale = paged ? Math.Clamp(request.Scale ?? 1.0, 1.0, 3.0) : 2.0;
        await using var page = await browser.NewPageAsync();
        await page.SetViewportAsync(new ViewPortOptions { Width = width, Height = paged ? 720 : 1000, DeviceScaleFactor = scale });
        await page.EmulateMediaFeaturesAsync(new[] { new MediaFeatureValue { MediaFeature = MediaFeature.PrefersReducedMotion, Value = "reduce" } });
        await page.SetRequestInterceptionAsync(true);
        page.Request += (_, e) => _ = HandleRequestAsync(e.Request, self, token, request, ct);
        page.Dialog += (_, e) => _ = e.Dialog.Dismiss();

        await page.GoToAsync(board ? self.GetLeftPart(UriPartial.Authority) + request.SelfPath : self + PagePath.TrimStart('/') + token, new NavigationOptions { Timeout = 30000, WaitUntil = new[] { WaitUntilNavigation.Load } }).WaitAsync(ct);
        if (board)
        {
            // صفحة اللوحة تعلن اكتمالها (بعد جلب اللقطة وتحديث أرقامها) بالعلم __jeemShotReady.
            try { await page.WaitForFunctionAsync("() => window.__jeemShotReady === true", new WaitForFunctionOptions { Timeout = 45000, PollingInterval = 150 }).WaitAsync(ct); }
            catch (Exception ex) when (ex is WaitTaskTimeoutException or TimeoutException) { throw new PageRenderException("لم تكتمل اللوحة في المهلة — حاول مرة أخرى."); }
            var problem = await page.EvaluateFunctionAsync<string>("() => window.__jeemShotError || ''");
            if (!string.IsNullOrEmpty(problem)) throw new PageRenderException("تعذّر فتح اللوحة المنشورة: " + problem);
        }
        try { await page.WaitForNetworkIdleAsync(new WaitForNetworkIdleOptions { IdleTime = 400, Timeout = 8000 }).WaitAsync(ct); } catch (Exception ex) when (ex is not OperationCanceledException || !ct.IsCancellationRequested) { }
        try { await page.EvaluateExpressionAsync("document.fonts && document.fonts.ready ? document.fonts.ready.then(() => 1) : 1").WaitAsync(TimeSpan.FromSeconds(6), ct); } catch (TimeoutException) { }
        await page.AddStyleTagAsync(new AddTagOptions { Content = QuietCss });
        await Task.Delay(350, ct);

        var result = new PageRenderResult { Lang = await page.EvaluateFunctionAsync<string>("() => ((document.documentElement.lang || '').toLowerCase().indexOf('en') === 0 || document.documentElement.dir === 'ltr') ? 'en' : 'ar'") };
        var max = Math.Clamp(request.MaxImages, 1, 200);
        var total = paged || request.Kind == "design" ? await page.EvaluateFunctionAsync<int>(SlidesJs + " return slides().length; }") : 0;
        if (total >= 2 && (paged || request.Slides is not null))
        {
            result.Total = total;
            var wanted = (request.Slides ?? Enumerable.Range(0, total).ToList()).Where(i => i >= 0 && i < total).Distinct().ToList();
            if (wanted.Count == 0) wanted = Enumerable.Range(0, total).ToList();
            if (wanted.Count > max) { wanted = wanted.Take(max).ToList(); result.Truncated = true; }
            else if (request.Slides is null && total > max) result.Truncated = true;
            await page.EvaluateFunctionAsync(SlidesJs + HideNavJs, 0);
            foreach (var i in wanted)
            {
                ct.ThrowIfCancellationRequested();
                var box = await page.EvaluateFunctionAsync<double[]>(SlidesJs + GoJs, i);
                await Task.Delay(320, ct);
                box = await page.EvaluateFunctionAsync<double[]>(SlidesJs + BoxJs, i) ?? box;
                var clip = ClipOf(box, width, 720);
                var bytes = await page.ScreenshotDataAsync(new ScreenshotOptions { Type = ScreenshotType.Jpeg, Quality = 86, Clip = clip });
                result.Images.Add(new RenderedImage(bytes, (int)Math.Round((double)clip.Width * scale), (int)Math.Round((double)clip.Height * scale), i));
            }
            return result;
        }

        if (board) { await CaptureBoardAsync(page, result, width, scale, max, ct); return result; }
        if (request.Rich && await CaptureRichAsync(page, result, scale, ct)) return result;
        // صفحة عادية (مستند، تصميم، لوحة، أو صفحة بلا شرائح): الصفحة كاملة مقطّعة إلى شرائط متتالية.
        const int slice = 1100;
        var height = await page.EvaluateFunctionAsync<double>("() => Math.max(document.documentElement.scrollHeight, document.body ? document.body.scrollHeight : 0, window.innerHeight)");
        var maxHeight = slice * Math.Min(max, 10);
        if (height > maxHeight) { height = maxHeight; result.Truncated = true; }
        var n = 0;
        for (double y = 0; y < height - 1; y += slice)
        {
            ct.ThrowIfCancellationRequested();
            var h = Math.Min(slice, height - y);
            var bytes = await page.ScreenshotDataAsync(new ScreenshotOptions { Type = ScreenshotType.Jpeg, Quality = 84, CaptureBeyondViewport = true, Clip = new Clip { X = 0, Y = (decimal)y, Width = width, Height = (decimal)h } });
            result.Images.Add(new RenderedImage(bytes, (int)Math.Round(width * scale), (int)Math.Round(h * scale), n++));
        }
        return result;
    }

    /// <summary>لوحة متابعة: كل تبويب (صفحة) يُصوَّر كاملًا، والقطع عند حدود العناصر لا في منتصفها. <see cref="RenderedImage.Index"/> = رقم التبويب.</summary>
    private static async Task CaptureBoardAsync(IPage page, PageRenderResult result, int width, double scale, int max, CancellationToken ct)
    {
        var tabs = Math.Max(1, await page.EvaluateFunctionAsync<int>("() => document.querySelectorAll('#dash .dash-tabs button').length"));
        for (var t = 0; t < Math.Min(tabs, 8); t++)
        {
            ct.ThrowIfCancellationRequested();
            if (t > 0)
            {
                await page.EvaluateFunctionAsync("(i) => { var b = document.querySelectorAll('#dash .dash-tabs button')[i]; if (b) b.click(); }", t);
                await Task.Delay(450, ct);
            }
            var info = await page.EvaluateFunctionAsync<double[]>(BoardJs);
            if (info is not { Length: >= 1 }) continue;
            foreach (var (y, h) in BoardSlices(info[0], info.Skip(1).ToArray(), 1300))
            {
                if (result.Images.Count >= max) { result.Truncated = true; return; }
                var bytes = await page.ScreenshotDataAsync(new ScreenshotOptions { Type = ScreenshotType.Jpeg, Quality = 86, CaptureBeyondViewport = true, Clip = new Clip { X = 0, Y = (decimal)y, Width = width, Height = (decimal)h } });
                result.Images.Add(new RenderedImage(bytes, (int)Math.Round(width * scale), (int)Math.Round(h * scale), t));
            }
        }
        if (tabs > 8) result.Truncated = true;
    }

    /// <summary>ارتفاع الصفحة ثم أسافل صفوف اللوحة (نقاط القطع الممكنة) بإحداثيات الوثيقة.</summary>
    private const string BoardJs = @"() => {
      var pane = document.getElementById('dash-pane');
      var h = pane ? Math.ceil(pane.getBoundingClientRect().bottom + window.scrollY) : Math.max(document.documentElement.scrollHeight, document.body.scrollHeight);
      var out = [h], seen = {};
      document.querySelectorAll('#dash .grid > *, #dash .kpi-row, #dash .dash-tabs, #dash .filter-bar').forEach(function (el) {
        var r = el.getBoundingClientRect(); if (r.height < 4) return;
        var b = Math.round(r.bottom + window.scrollY) + 6; if (!seen[b] && b < h - 4) { seen[b] = 1; out.push(b); }
      });
      return out; }";

    /// <summary>يقسم صفحة بارتفاع <paramref name="height"/> إلى مقاطع لا تتجاوز <paramref name="maxSlice"/>، والقطع عند أبعد حدّ
    /// عنصر يسع المقطع (ما لم يكن قريبًا جدًّا من بدايته، فيُقطع عند الحد الأقصى).</summary>
    internal static List<(double Y, double H)> BoardSlices(double height, double[] cuts, double maxSlice)
    {
        var list = new List<(double, double)>();
        Array.Sort(cuts);
        double y = 0;
        while (height - y > 1 && list.Count < 60)
        {
            var end = height;
            if (height - y > maxSlice)
            {
                end = y + maxSlice;
                var best = cuts.Where(c => c > y + maxSlice * 0.3 && c <= y + maxSlice).DefaultIfEmpty(-1).Max();
                if (best > 0) end = best;
            }
            list.Add((y, end - y));
            y = end;
        }
        return list;
    }

    /// <summary>النسخة النصية: شجرة الصفحة من <see cref="EmailDomWalker"/> + لقطة لكل رسم/صورة فيها. false = الصفحة لا تصلح
    /// نصًّا (بلا نص يُذكر أو فشل القارئ) فتُصوَّر كاملة كالمعتاد.</summary>
    private static async Task<bool> CaptureRichAsync(IPage page, PageRenderResult result, double scale, CancellationToken ct)
    {
        string json;
        try { json = await page.EvaluateFunctionAsync<string>(EmailDomWalker.Script).WaitAsync(TimeSpan.FromSeconds(20), ct); }
        catch (Exception ex) when (ex is not OperationCanceledException) { return false; }
        if (string.IsNullOrEmpty(json) || json.Length > 3_000_000) return false;
        System.Text.Json.JsonDocument doc;
        try { doc = System.Text.Json.JsonDocument.Parse(json, Email.EmailRichRenderer.JsonOptions); } catch (System.Text.Json.JsonException) { return false; }
        using var _ = doc;
        var root = doc.RootElement;
        if (!root.TryGetProperty("tree", out var tree) || tree.ValueKind != System.Text.Json.JsonValueKind.Object) return false;
        if (!root.TryGetProperty("textLen", out var tl) || tl.GetInt32() < 40) return false;
        foreach (var s in root.GetProperty("shots").EnumerateArray())
        {
            ct.ThrowIfCancellationRequested();
            double x = Math.Max(0, s[0].GetDouble()), y = Math.Max(0, s[1].GetDouble()), w = s[2].GetDouble(), h = s[3].GetDouble();
            var bytes = await page.ScreenshotDataAsync(new ScreenshotOptions { Type = ScreenshotType.Jpeg, Quality = 88, CaptureBeyondViewport = true, Clip = new Clip { X = (decimal)x, Y = (decimal)y, Width = (decimal)w, Height = (decimal)h } });
            result.Images.Add(new RenderedImage(bytes, (int)Math.Round(w * scale), (int)Math.Round(h * scale), result.Images.Count));
        }
        result.Truncated = root.TryGetProperty("truncated", out var tr) && tr.ValueKind == System.Text.Json.JsonValueKind.True;
        result.BodyJson = System.Text.Json.JsonSerializer.Serialize(new { tree, dir = root.GetProperty("dir").GetString(), rootBg = root.TryGetProperty("rootBg", out var rb) ? rb.GetString() : null }, new System.Text.Json.JsonSerializerOptions { MaxDepth = 512 });
        return true;
    }

    private static Clip ClipOf(double[]? box, int vw, int vh)
    {
        if (box is not { Length: 4 } || box[2] < 40 || box[3] < 40) return new Clip { X = 0, Y = 0, Width = vw, Height = vh };
        var x = Math.Max(0, box[0]); var y = Math.Max(0, box[1]);
        var w = Math.Min(vw - x, box[2]); var h = Math.Min(vh - y, box[3]);
        if (w < 40 || h < 40) return new Clip { X = 0, Y = 0, Width = vw, Height = vh };
        return new Clip { X = (decimal)x, Y = (decimal)y, Width = (decimal)w, Height = (decimal)h };
    }

    /// <summary>أثناء التصوير: لا شريط مصغّرات ولا أزرار تحكم الحركة، ولا انتقالات جارية تُلتقط في منتصفها.</summary>
    private const string QuietCss =
        "#jeem-strip,#jm-controls,.jm-bar{display:none!important}" +
        ":root{--jeem-strip-h:0px!important;--jeem-strip-w:0px!important}" +
        "*,*::before,*::after{animation-delay:0s!important;animation-duration:0s!important;transition-delay:0s!important;transition-duration:0s!important;scroll-behavior:auto!important}";

    /// <summary>الشرائح بقاعدة المنصة نفسها: عناصر بصنف slide أو data-slide، غير متداخلة، خارج شريط المصغّرات.</summary>
    private const string SlidesJs = @"(i) => {
      function slides() {
        var all = Array.prototype.slice.call(document.querySelectorAll('.slide,[data-slide]')).filter(function (s) { return !s.closest('#jeem-strip'); });
        return all.filter(function (s) { var p = s.parentElement; while (p) { if (all.indexOf(p) >= 0) return false; p = p.parentElement; } return true; });
      }
      function box(s) {
        var f = s.matches('[data-jeem-motion] *') ? s.closest('[data-jeem-motion]') : (s.querySelector(':scope > .frame') || s);
        var r = f.getBoundingClientRect();
        if (r.width < 40 || r.height < 40) r = s.getBoundingClientRect();
        return [r.left, r.top, r.width, r.height];
      }
    ";
    private const string GoJs = @"
      var list = slides(), s = list[i]; if (!s) return null;
      if (typeof window.goToSlide === 'function') { try { window.goToSlide(i); } catch (e) {} }
      else {
        var names = ['active', 'on', 'current', 'is-active', 'show', 'visible', 'selected'], cls = null;
        for (var k = 0; k < names.length && !cls; k++) for (var j = 0; j < list.length; j++) if (list[j].classList.contains(names[k])) { cls = names[k]; break; }
        if (cls) list.forEach(function (x, j) { x.classList.toggle(cls, j === i); });
        else window.scrollTo(0, s.getBoundingClientRect().top + window.scrollY);
      }
      return box(s); }";
    /// <summary>يخفي أزرار تنقّل الصفحة نفسها (السابق/التالي والعدّاد) بقاعدة المحرر نفسها: أزرار خارج الشرائح اسمها أو نصها تنقّل.</summary>
    private const string HideNavJs = @"
      var list = slides(), NAV = /(^|[\s_-])(prev|previous|next|back|forward|arrow|chev)|السابق|التالي|^[\s‹›❮❯←→<>«»]+$/i;
      var inSlide = function (el) { return list.some(function (s) { return s.contains(el); }); };
      var btns = Array.prototype.slice.call(document.querySelectorAll('button,a,[role=button]')).filter(function (b) {
        if (inSlide(b)) return false;
        var text = (b.textContent || '').trim();
        var label = [b.id, typeof b.className === 'string' ? b.className : '', b.getAttribute('aria-label') || '', b.getAttribute('title') || '', text].join(' ');
        return NAV.test(label) || NAV.test(text);
      });
      if (!btns.length) return 0;
      var box = null;
      if (btns.length >= 2) { box = btns[0].parentElement; while (box && box !== document.body && !box.contains(btns[1])) box = box.parentElement; if (!box || box === document.body || box === document.documentElement || list.some(function (s) { return box.contains(s); })) box = null; }
      (box ? [box] : btns).forEach(function (x) { x.style.setProperty('display', 'none', 'important'); });
      return btns.length; }";
    private const string BoxJs = " var s = slides()[i]; return s ? box(s) : null; }";

    // ---- الشبكة ----

    private async Task HandleRequestAsync(IRequest req, Uri self, string token, PageRenderRequest request, CancellationToken ct)
    {
        try
        {
            if (!Uri.TryCreate(req.Url, UriKind.Absolute, out var url)) { await req.AbortAsync(); return; }
            var isMain = req.IsNavigationRequest && req.Frame?.ParentFrame is null;
            switch (RenderNetworkPolicy.Decide(url, self, req.Method?.Method ?? "GET", isMain, req.IsNavigationRequest, token, request.SelfPath, request.Allow))
            {
                case RenderNetworkPolicy.Verdict.Local: await req.ContinueAsync(); return;
                case RenderNetworkPolicy.Verdict.External:
                    var hit = await FetchExternalAsync(url, ct);
                    if (hit is null) { await req.AbortAsync(); return; }
                    await req.RespondAsync(new ResponseData { Status = HttpStatusCode.OK, ContentType = hit.Value.ContentType, BodyData = hit.Value.Body, Headers = new Dictionary<string, object> { ["Access-Control-Allow-Origin"] = "*" } });
                    return;
                default: await req.AbortAsync(); return;
            }
        }
        catch (Exception) { try { await req.AbortAsync(); } catch { } }
    }

    /// <summary>يجلب أصلًا خارجيًا (خط، صورة، ملف أنماط) عبر العميل المحروس، بذاكرة مؤقتة ساعة وحد 8MB للملف و80MB للذاكرة.</summary>
    private async Task<(byte[] Body, string ContentType)?> FetchExternalAsync(Uri url, CancellationToken ct)
    {
        var key = url.AbsoluteUri;
        if (_extCache.TryGetValue(key, out var c) && DateTime.UtcNow - c.At < TimeSpan.FromHours(1)) return (c.Body, c.ContentType);
        if (!_config.GetValue("Rendering:AllowExternal", true)) return null;
        try
        {
            var got = await RenderNetworkPolicy.GetAsync(_external, url, 8 * 1024 * 1024, ct);
            if (got is null) return null;
            if (Interlocked.Read(ref _extCacheBytes) > 80L * 1024 * 1024) { _extCache.Clear(); Interlocked.Exchange(ref _extCacheBytes, 0); }
            if (_extCache.TryAdd(key, (got.Value.Body, got.Value.ContentType, DateTime.UtcNow))) Interlocked.Add(ref _extCacheBytes, got.Value.Body.Length);
            return got;
        }
        catch (Exception) { return null; }
    }
}

/// <summary>سياسة شبكة المتصفح الداخلي (نقية ومختبَرة): ما الذي يُسمح للصفحة المصوَّرة بتحميله.</summary>
public static class RenderNetworkPolicy
{
    public enum Verdict { Block, Local, External }

    /// <summary>مسارات الخادم نفسه المسموحة: الملفات الثابتة والأصول العامة فقط — لا واجهات بيانات.</summary>
    public static readonly string[] LocalPrefixes =
    {
        "/js/", "/css/", "/img/", "/fonts/", "/templates/", "/api/freeform/assets/", "/api/decks/brand/fonts/", "/api/decks/brand/template/",
    };

    /// <param name="selfPath">مهمة تفتح صفحة من الخادم نفسه (لوحة منشورة): المسار والاستعلام المسموحان للتنقّل الرئيسي بدل صفحة المفتاح.</param>
    /// <param name="allow">واجهات مسموحة لهذه المهمة وحدها (طريقة + نمط المسار)، ومنها غير GET.</param>
    public static Verdict Decide(Uri url, Uri self, string method, bool isMainNavigation, bool isNavigation, string token, string? selfPath = null, IReadOnlyList<RenderAllow>? allow = null)
    {
        if (url.Scheme is "data" or "blob" or "about") return isNavigation && !isMainNavigation && url.Scheme != "about" ? Verdict.Block : Verdict.Local;
        if (url.Scheme is not ("http" or "https")) return Verdict.Block;
        var path = url.AbsolutePath;
        if (allow is { Count: > 0 } && IsSelf(url, self) && !isNavigation && !path.Contains("..", StringComparison.Ordinal)
            && allow.Any(a => string.Equals(a.Method, method, StringComparison.OrdinalIgnoreCase) && a.Path.IsMatch(path))) return Verdict.Local;
        if (!string.Equals(method, "GET", StringComparison.OrdinalIgnoreCase)) return Verdict.Block;
        if (IsSelf(url, self))
        {
            if (selfPath is not null) { if (isMainNavigation) return url.PathAndQuery == selfPath ? Verdict.Local : Verdict.Block; }
            else if (path == PageRenderService.PagePath + token) return isMainNavigation ? Verdict.Local : Verdict.Block;
            if (isNavigation) return Verdict.Block;
            if (path.Contains("..", StringComparison.Ordinal)) return Verdict.Block;
            return LocalPrefixes.Any(p => path.StartsWith(p, StringComparison.OrdinalIgnoreCase)) ? Verdict.Local : Verdict.Block;
        }
        // خارج الخادم: لا تنقّل ولا إطارات، وعنوان داخلي صريح مرفوض قبل أي اتصال.
        if (isNavigation) return Verdict.Block;
        return IsObviouslyInternalHost(url.Host) ? Verdict.Block : Verdict.External;
    }

    private static bool IsSelf(Uri url, Uri self) =>
        url.Port == self.Port && (string.Equals(url.Host, self.Host, StringComparison.OrdinalIgnoreCase) || url.IsLoopback && self.IsLoopback);

    /// <summary>اسم بلا نقطة (localhost، اسم جهاز داخلي) أو عنوان IP غير عام.</summary>
    public static bool IsObviouslyInternalHost(string host)
    {
        host = host.Trim('[', ']');
        if (IPAddress.TryParse(host, out var ip)) return !IsPublic(ip);
        if (!host.Contains('.')) return true;
        return host.EndsWith(".local", StringComparison.OrdinalIgnoreCase) || host.EndsWith(".internal", StringComparison.OrdinalIgnoreCase) || host.EndsWith(".localhost", StringComparison.OrdinalIgnoreCase);
    }

    /// <summary>عنوان عام: ليس loopback ولا خاصًّا (10/8، 172.16/12، 192.168/16) ولا link-local (169.254/16 حيث بيانات السحابة) ولا CGNAT ولا متعدد البث.</summary>
    public static bool IsPublic(IPAddress ip)
    {
        if (ip.IsIPv4MappedToIPv6) ip = ip.MapToIPv4();
        if (IPAddress.IsLoopback(ip)) return false;
        if (ip.AddressFamily == AddressFamily.InterNetwork)
        {
            var b = ip.GetAddressBytes();
            if (b[0] == 0 || b[0] == 10 || b[0] == 127 || b[0] >= 224) return false;
            if (b[0] == 172 && b[1] >= 16 && b[1] <= 31) return false;
            if (b[0] == 192 && b[1] == 168) return false;
            if (b[0] == 169 && b[1] == 254) return false;
            if (b[0] == 100 && b[1] >= 64 && b[1] <= 127) return false;
            return true;
        }
        if (ip.IsIPv6LinkLocal || ip.IsIPv6SiteLocal || ip.IsIPv6Multicast || ip.Equals(IPAddress.IPv6None) || ip.Equals(IPAddress.IPv6Any)) return false;
        var first = ip.GetAddressBytes()[0];
        return (first & 0xFE) != 0xFC; // fc00::/7 عناوين محلية فريدة
    }

    /// <summary>عميل للروابط الخارجية: بلا تحويلات تلقائية، وكل اتصال مباشر يُتحقق من أن عنوانه عام بعد حل الاسم (فلا يفيد
    /// اسم عام يُحل إلى عنوان داخلي). عند وجود وسيط (proxy) للنظام الاتصال يذهب إليه هو، فيُسمح بعنوانه.</summary>
    public static HttpClient CreateGuardedClient()
    {
        var proxyHosts = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
        foreach (var name in new[] { "HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy", "ALL_PROXY", "all_proxy" })
            if (Uri.TryCreate(Environment.GetEnvironmentVariable(name), UriKind.Absolute, out var p)) proxyHosts.Add(p.Host);
        var handler = new SocketsHttpHandler
        {
            AllowAutoRedirect = false, ConnectTimeout = TimeSpan.FromSeconds(6), AutomaticDecompression = DecompressionMethods.All, UseCookies = false,
            ConnectCallback = async (ctx, ct) =>
            {
                var host = ctx.DnsEndPoint.Host;
                var addresses = IPAddress.TryParse(host, out var literal) ? new[] { literal } : await Dns.GetHostAddressesAsync(host, ct);
                var viaProxy = proxyHosts.Contains(host);
                var ok = addresses.Where(a => viaProxy || IsPublic(a)).ToArray();
                if (ok.Length == 0) throw new HttpRequestException("عنوان غير مسموح للتصوير.");
                var socket = new Socket(SocketType.Stream, System.Net.Sockets.ProtocolType.Tcp) { NoDelay = true };
                try { await socket.ConnectAsync(ok, ctx.DnsEndPoint.Port, ct); return new NetworkStream(socket, ownsSocket: true); }
                catch { socket.Dispose(); throw; }
            },
        };
        var client = new HttpClient(handler) { Timeout = TimeSpan.FromSeconds(12) };
        // خطوط Google تُرسل woff2 لمتصفح حديث فقط.
        client.DefaultRequestHeaders.UserAgent.ParseAdd("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36");
        return client;
    }

    /// <summary>GET بحد حجم وتحويلات يدوية (حتى 4) يُعاد فحص كلٍّ منها.</summary>
    public static async Task<(byte[] Body, string ContentType)?> GetAsync(HttpClient client, Uri url, int maxBytes, CancellationToken ct)
    {
        for (var hop = 0; hop < 5; hop++)
        {
            if (url.Scheme is not ("http" or "https") || IsObviouslyInternalHost(url.Host)) return null;
            using var res = await client.GetAsync(url, HttpCompletionOption.ResponseHeadersRead, ct);
            if ((int)res.StatusCode is >= 300 and < 400 && res.Headers.Location is { } loc) { url = loc.IsAbsoluteUri ? loc : new Uri(url, loc); continue; }
            if (!res.IsSuccessStatusCode) return null;
            if (res.Content.Headers.ContentLength > maxBytes) return null;
            await using var s = await res.Content.ReadAsStreamAsync(ct);
            using var ms = new MemoryStream();
            var buf = new byte[81920]; int n;
            while ((n = await s.ReadAsync(buf, ct)) > 0) { ms.Write(buf, 0, n); if (ms.Length > maxBytes) return null; }
            return (ms.ToArray(), res.Content.Headers.ContentType?.ToString() ?? "application/octet-stream");
        }
        return null;
    }
}
