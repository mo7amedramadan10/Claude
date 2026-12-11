using System.Text.Json;
using System.Text.Json.Nodes;
using ChatToDashboard.Api.Freeform;
using ChatToDashboard.Api.Llm;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Caching.Memory;

namespace ChatToDashboard.Api.Controllers;

public class FreeformComposePrepareRequest { public JsonElement Dashboard { get; set; } public Sources.SourceSelection? Sources { get; set; } }
public class FreeformComposeRequest
{
    public string? PrepId { get; set; } public string? Html { get; set; } public string? Title { get; set; } public string? TemplateKey { get; set; }
    public Sources.SourceSelection? Sources { get; set; } public int Placed { get; set; } public int Skipped { get; set; } public List<string>? Notes { get; set; }
}

/// <summary>
/// تحويل لوحة متابعة إلى شرائح نموذج جاهز **بلا موديل** (المرحلة 2 من «تحويل اللوحة إلى شرائح»):
/// (1) <c>prepare</c> ينفّذ استعلام كل عنصر بصلاحيات المستخدم ومصادره ويحفظ النتائج في الذاكرة 30 دقيقة، ويعيد للواجهة وصف البلوكات فقط
/// (نوع العنصر، عنوانه، مواصفة الرسمة أو مرجع القيمة) بلا SQL؛ (2) الواجهة تركّب الصفحة حتميًا من شرائح النموذج نفسه (<c>jeem-compose.js</c>)
/// فتضع المؤشرات مكان أرقام شرائح المؤشرات والرسوم مكان رسوم القالب؛ (3) <c>compose</c> يحقن النتائج المحفوظة كتلةَ بيانات ويتحقق من البلوكات
/// وينشئ التصميم. لا يُقبل في الصفحة مفتاح بيانات ليس من نتائج التجهيز.
/// </summary>
public partial class FreeformController
{
    private static readonly MemoryCache ComposePreps = new(new MemoryCacheOptions { SizeLimit = 500 });
    private static string PrepKey(string userId, string prepId) => userId + "|" + prepId;
    private sealed record ComposePrep(List<FreeformQuery> Seeds, string? EntityId);

    [HttpPost("from-dashboard/prepare")]
    public async Task<IActionResult> ComposePrepare([FromBody] FreeformComposePrepareRequest request, CancellationToken ct)
    {
        var cur = await CurrentAsync(ct); if (cur is null) return Unauthorized();
        var (user, selection) = cur.Value;
        if (request.Sources is not null) selection = (await CurrentAsync(ct, request.Sources))!.Value.Selection;
        if (request.Dashboard.ValueKind != JsonValueKind.Object || !request.Dashboard.TryGetProperty("widgets", out var ws) || ws.ValueKind != JsonValueKind.Array || ws.GetArrayLength() == 0)
            return BadRequest(new { error = "اللوحة بلا عناصر." });
        var context = await _tools.DescribeSourcesAsync(selection, ct);
        var (seeds, specs, skipped) = await DashboardSpecsAsync(request.Dashboard, context, ct);
        if (specs.Count == 0) return BadRequest(new { error = "لا عنصر في اللوحة له بيانات تُنقل إلى الشرائح — حدّث اللوحة أولًا.", code = "no_data" });
        var prepId = Guid.NewGuid().ToString("N")[..16];
        ComposePreps.Set(PrepKey(user.Id, prepId), new ComposePrep(seeds, selection.EntityId), new MemoryCacheEntryOptions { Size = 1, AbsoluteExpirationRelativeToNow = TimeSpan.FromMinutes(30) });
        return Ok(new
        {
            prepId,
            items = specs.Select(x => new { index = x.Index, page = x.Page, kind = x.Spec.Kind, type = x.Spec.Type, title = x.Spec.Title, valueRef = x.Spec.Ref, cfg = x.Spec.Cfg }),
            skipped,
        });
    }

    [HttpPost("from-dashboard/compose")]
    public async Task<IActionResult> Compose([FromBody] FreeformComposeRequest request, CancellationToken ct)
    {
        var cur = await CurrentAsync(ct); if (cur is null) return Unauthorized();
        var (user, selection) = cur.Value;
        if (string.IsNullOrWhiteSpace(request.PrepId) || !ComposePreps.TryGetValue(PrepKey(user.Id, request.PrepId), out ComposePrep? prep) || prep is null)
            return BadRequest(new { error = "انتهت صلاحية التجهيز — أعد التحويل.", code = "prep_expired" });
        if (string.IsNullOrWhiteSpace(request.Html) || request.Html.Length > FreeformStore.MaxHtmlBytes) return BadRequest(new { error = "الصفحة المركّبة فارغة أو أكبر من الحد." });
        if (FreeformScope.FindSlides(request.Html).Count < 2) return BadRequest(new { error = "الصفحة المركّبة ليست شرائح." });
        // تُستبعد كتلة بيانات قد تكون في صفحة النموذج، ثم تُحقن نتائج التجهيز وحدها (المفاتيح موثوقة من الخادم)
        var html = FreeformDataBlock.Inject(request.Html, prep.Seeds, DateTime.UtcNow);
        var problems = FreeformBlockValidator.Validate(html, prep.Seeds);
        if (problems.Count > 0) return BadRequest(new { error = "بلوكات البيانات في الصفحة المركّبة غير صالحة: " + string.Join("؛ ", problems.Take(3)) });
        FreeformTemplate? tpl = null;
        if (!string.IsNullOrWhiteSpace(request.TemplateKey)) { tpl = await ResolveTemplateAsync(request.TemplateKey, selection.EntityId, ct); if (tpl is null || tpl.Kind != "slides") return BadRequest(new { error = "النموذج غير موجود أو ليس شرائح." }); }
        var title = string.IsNullOrWhiteSpace(request.Title) ? "لوحة متابعة" : request.Title.Trim(); if (title.Length > 100) title = title[..100];
        var entityId = prep.EntityId ?? selection.EntityId;
        var note = $"تحويل لوحة المتابعة «{title}» إلى شرائح{(tpl is null ? "" : $" على نموذج «{tpl.Name}»")} (تركيب حتمي بلا موديل)";
        var design = await _store.CreateAsync(entityId, user.OrganizationId, user.Id, $"{title} (شرائح)", html, note, "slides", tpl?.Key, ct, SourcesJsonOf(request.Sources));
        var used = prep.Seeds.Where(q => FreeformDashboardBlocks.Present(html, q.Key)).ToList();
        if (used.Count > 0) await _store.SetQueriesAsync(design.Id, used, DateTime.UtcNow, await _fingerprints.ComputeAsync(used.Select(q => q.Sql), entityId, ct), ct);
        var slides = FreeformScope.FindSlides(html).Count;
        var reply = $"رُكّبت {slides} شريحة من شرائح النموذج نفسه بلا موديل: {request.Placed} عنصرًا من اللوحة في أماكن الرسوم والمؤشرات، مربوطة ببياناتك وتتحدّث من «🔄 تحديث البيانات» وفي الرابط المنشور."
            + (request.Skipped > 0 ? $" {request.Skipped} عنصرًا بلا بيانات لم يُنقل." : "")
            + (request.Notes is { Count: > 0 } ns ? "\n" + string.Join("\n", ns.Take(8).Select(n => "• " + (n.Length > 200 ? n[..200] : n))) : "")
            + "\nالنصوص الوصفية في الشرائح ما زالت نصوص النموذج — عدّلها من «✏️ تعديل» أو اطلبها هنا.";
        await _store.AddMessageAsync(design.Id, "user", $"تحويل لوحة المتابعة «{title}» إلى شرائح", null, ct);
        await _store.AddMessageAsync(design.Id, "assistant", reply, design.Version, ct);
        ComposePreps.Remove(PrepKey(user.Id, request.PrepId));
        var brand = await BrandAsync(entityId, ct, design.IdentityId);
        return Ok(new { design, html = ApplyBrandAssets(design.Html, brand), reply });
    }

    /// <summary>ينفّذ استعلام كل عنصر ويعيد النتائج مفاتيحَ q1, q2… ووصف بلوك كل عنصر نجح بترتيب اللوحة وصفحته، وعناوين ما لم يُنقل.</summary>
    private async Task<(List<FreeformQuery> Seeds, List<(int Index, string? Page, FreeformDashboardBlocks.Spec Spec)> Specs, List<string> Skipped)> DashboardSpecsAsync(JsonElement dashboard, AnalyticsTools.SourceContext context, CancellationToken ct)
    {
        var seeds = new List<FreeformQuery>(); var specs = new List<(int, string?, FreeformDashboardBlocks.Spec)>(); var skipped = new List<string>();
        if (!dashboard.TryGetProperty("widgets", out var ws) || ws.ValueKind != JsonValueKind.Array) return (seeds, specs, skipped);
        var i = -1;
        foreach (var w in ws.EnumerateArray().Take(60))
        {
            i++;
            if (w.ValueKind != JsonValueKind.Object) continue;
            var title = w.TryGetProperty("title", out var t) && t.ValueKind == JsonValueKind.String ? t.GetString() ?? "" : "";
            var page = w.TryGetProperty("page", out var pg) && pg.ValueKind == JsonValueKind.String ? pg.GetString() : null;
            if (!w.TryGetProperty("query", out var q) || q.ValueKind != JsonValueKind.Object || !q.TryGetProperty("sql", out var sq) || sq.ValueKind != JsonValueKind.String || string.IsNullOrWhiteSpace(sq.GetString())) { skipped.Add(title); continue; }
            var sql = sq.GetString()!.Trim();
            var (res, isError) = await _tools.RunReadOnlyQueryAsync(sql, context, ct);
            if (isError) { skipped.Add(title); continue; }
            JsonNode? node; try { node = JsonNode.Parse(res); } catch (JsonException) { skipped.Add(title); continue; }
            if (node?["rows"] is not JsonArray rows || rows.Count == 0) { skipped.Add(title); continue; }
            var key = FreeformDataBlock.NextKey(seeds);
            seeds.Add(new FreeformQuery(key, sql, node));
            specs.Add((i, page, FreeformDashboardBlocks.Describe(w, key, rows)));
        }
        return (seeds, specs, skipped);
    }
}
