using System.Text.Json;
using ChatToDashboard.Api.Sources;

namespace ChatToDashboard.Api.Widgets;

/// <summary>
/// تحديث عدة عناصر لوحة محفوظة بالفهرس فقط (لا جدول ولا SQL من العميل) في طلب واحد: سياق المصادر والصلاحيات
/// يُحسب مرة واحدة ثم تُنفَّذ العناصر بتوازٍ محدود. يستخدمه اللوحة النشطة ورابط المشاركة الحيّ — كان كل عنصر طلبًا
/// مستقلًا يعيد حساب المصادر وأهلية المالك فيبطئ الفلتر مع اللوحات الكبيرة.
/// </summary>
public static class IndexedWidgetRefresher
{
    public const int MaxItems = 80;
    private const int Parallelism = 4;

    public static async Task<object?[]> RefreshAsync(
        WidgetQueryService service, string widgetsJson, IReadOnlyList<IndexedRefreshItem> items,
        SourceSelection selection, CancellationToken ct)
    {
        var results = new object?[items.Count];
        JsonElement widgets;
        try { widgets = JsonDocument.Parse(widgetsJson).RootElement.Clone(); }
        catch (JsonException) { return items.Select(_ => (object?)new { error = "بيانات اللوحة تالفة." }).ToArray(); }

        var scope = await service.PrepareScopeAsync(selection, ct);
        using var gate = new SemaphoreSlim(Parallelism);
        await Task.WhenAll(items.Select(async (item, i) =>
        {
            await gate.WaitAsync(ct);
            try { results[i] = await OneAsync(service, widgets, item, selection, scope, ct); }
            catch (WidgetQueryValidationException ex) { results[i] = new { error = ex.Message }; }
            catch (Exception ex) when (ex is not OperationCanceledException) { results[i] = new { error = "تعذّر تنفيذ استعلام هذا العنصر." }; }
            finally { gate.Release(); }
        }));
        return results;
    }

    private static async Task<object> OneAsync(
        WidgetQueryService service, JsonElement widgets, IndexedRefreshItem item,
        SourceSelection selection, WidgetQueryService.QueryScope scope, CancellationToken ct)
    {
        if (widgets.ValueKind != JsonValueKind.Array || item.Index < 0 || item.Index >= widgets.GetArrayLength())
            return new { error = "عنصر غير موجود." };
        var widget = widgets[item.Index];
        if (!widget.TryGetProperty("query", out var query) || query.ValueKind != JsonValueKind.Object)
            return new { error = "هذا العنصر غير قابل بالتحديث." };
        if (query.TryGetProperty("sql", out var sqlProp) && sqlProp.ValueKind == JsonValueKind.String
            && !string.IsNullOrWhiteSpace(sqlProp.GetString()))
        {
            var table = query.TryGetProperty("table", out var t) ? t.GetString() ?? "" : "";
            var r = await service.ExecuteSqlFilterAsync(table, sqlProp.GetString()!, item.Filters, selection, scope, ct);
            return new { data = r.Data };
        }
        if (query.TryGetProperty("table", out var tableProp) && tableProp.ValueKind == JsonValueKind.String
            && !string.IsNullOrWhiteSpace(tableProp.GetString()))
        {
            var req = query.Deserialize<WidgetQueryRequest>()
                ?? throw new WidgetQueryValidationException("تعذّرت قراءة استعلام هذا العنصر.");
            req.Filters = item.Filters;
            return await service.ExecuteAsync(req, selection, ct);
        }
        return new { error = "هذا العنصر غير قابل بالتحديث." };
    }

    /// <summary>التغيّر عن الفترة السابقة لعدة مؤشرات بالفهرس (للرابط الحيّ). أي تعذّر = null.</summary>
    public static async Task<KpiDeltaResult?[]> KpiDeltasAsync(
        WidgetQueryService service, string widgetsJson, IReadOnlyList<IndexedRefreshItem> items,
        SourceSelection selection, CancellationToken ct)
    {
        var results = new KpiDeltaResult?[items.Count];
        JsonElement widgets;
        try { widgets = JsonDocument.Parse(widgetsJson).RootElement.Clone(); }
        catch (JsonException) { return results; }
        var scope = await service.PrepareScopeAsync(selection, ct);
        using var gate = new SemaphoreSlim(Parallelism);
        await Task.WhenAll(items.Select(async (item, i) =>
        {
            await gate.WaitAsync(ct);
            try
            {
                if (widgets.ValueKind != JsonValueKind.Array || item.Index < 0 || item.Index >= widgets.GetArrayLength()) return;
                var w = widgets[item.Index];
                if (!w.TryGetProperty("query", out var q) || q.ValueKind != JsonValueKind.Object
                    || !q.TryGetProperty("sql", out var s) || s.ValueKind != JsonValueKind.String
                    || !q.TryGetProperty("table", out var t) || t.ValueKind != JsonValueKind.String) return;
                results[i] = await service.ComputeKpiDeltaAsync(t.GetString() ?? "", s.GetString() ?? "", item.Filters, selection, scope, ct);
            }
            catch (Exception ex) when (ex is not OperationCanceledException) { results[i] = null; }
            finally { gate.Release(); }
        }));
        return results;
    }
}
