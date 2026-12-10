using System.Text.Json;
using ChatToDashboard.Api.Presentations;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Freeform;

/// <summary>
/// منطق ملفات الصفحات (<c>jeem.files</c>) المشترك بين المحرر (<c>/api/freeform/{id}/files…</c>) والرابط المنشور
/// (<c>/api/presentations/{id}/files…</c>). الصلاحيات نفسها لسجلات الإدخال: الرفع بحسب سياسة التصميم (أعضاء المنظمة افتراضيًا
/// أو أي أحد)، العضو يرى كل الملفات وغيره ما رفعه هو، والحذف لصاحب الملف أو لمن يملك تعديل التصميم.
/// </summary>
public class FreeformFilesService
{
    private readonly FreeformFileStore _store;
    private readonly PresentationAssistantService.RateLimiter _anonLimit = new(20, TimeSpan.FromMinutes(10));
    private readonly PresentationAssistantService.RateLimiter _userLimit = new(100, TimeSpan.FromMinutes(10));
    private readonly PresentationAssistantService.RateLimiter _designLimit = new(1000, TimeSpan.FromHours(1));

    public FreeformFilesService(FreeformFileStore store) => _store = store;

    private static ObjectResult Fail(int status, string error, string? code = null) => new(new { error, code }) { StatusCode = status };
    private const string BadCollection = "اسم مجموعة غير صالح (حروف وأرقام وشرطات، حتى 60 حرفًا).";

    private static object Dto(FreeformFile f, FreeformRecordAccess.Viewer v)
    {
        JsonElement? fields = null;
        if (!string.IsNullOrEmpty(f.FieldsJson)) try { fields = JsonSerializer.Deserialize<JsonElement>(f.FieldsJson); } catch (JsonException) { }
        return new { id = f.Id, name = f.Name, size = f.Size, type = f.ContentType, fields, createdAt = f.CreatedAt, createdBy = f.CreatedByName,
            mine = FreeformRecordAccess.Owns(v, f.CreatedByUserId, f.AnonId), canChange = v.Manager || FreeformRecordAccess.Owns(v, f.CreatedByUserId, f.AnonId) };
    }

    public async Task<IActionResult> CollectionsAsync(FreeformDesign d, FreeformRecordAccess.Viewer v, CancellationToken ct) =>
        new OkObjectResult(new { collections = FreeformRecordAccess.SeesAll(v, d) ? await _store.CollectionsAsync(d.Id, ct) : Array.Empty<FreeformRecordCollection>() });

    public async Task<IActionResult> ListAsync(FreeformDesign d, FreeformRecordAccess.Viewer v, string collection, bool mine, CancellationToken ct)
    {
        if (!FreeformRecordStore.IsValidCollection(collection)) return Fail(400, BadCollection);
        var onlyOwn = mine || !FreeformRecordAccess.SeesAll(v, d);
        if (onlyOwn && v.UserId is null && v.AnonId is null) return new OkObjectResult(new { items = Array.Empty<object>(), total = 0, onlyOwn });
        var items = await _store.ListAsync(d.Id, collection, onlyOwn, v.UserId, v.AnonId, ct);
        return new OkObjectResult(new { items = items.Select(f => Dto(f, v)), total = items.Count, onlyOwn,
            canAdd = FreeformRecordAccess.CanAdd(v, d) is null, maxBytes = FreeformFileStore.MaxFileBytes });
    }

    public async Task<IActionResult> UploadAsync(FreeformDesign d, FreeformRecordAccess.Viewer v, string collection, IFormFile? file, string? fieldsJson,
        string? userName, string? ip, CancellationToken ct)
    {
        if (!FreeformRecordStore.IsValidCollection(collection)) return Fail(400, BadCollection);
        if (FreeformRecordAccess.CanAdd(v, d) is { } deny) return Fail(deny.Status, deny.Error, deny.Status == 401 ? "sign_in_required" : "forbidden");
        if (file is null || file.Length == 0) return Fail(400, "لم يصل ملف، أو الملف فارغ.", "bad_file");
        if (file.Length > FreeformFileStore.MaxFileBytes) return Fail(400, $"حجم الملف يتجاوز الحد ({FreeformFileStore.MaxFileBytes / 1024 / 1024} ميجابايت).", "too_large");
        var name = FreeformFileStore.CleanName(file.FileName);
        if (FreeformFileStore.ValidateName(name) is { } badName) return Fail(400, badName, "bad_type");
        string? fields = null;
        if (!string.IsNullOrWhiteSpace(fieldsJson))
        {
            JsonElement el;
            try { el = JsonSerializer.Deserialize<JsonElement>(fieldsJson); } catch (JsonException) { return Fail(400, "الحقول المرافقة ليست JSON صالحًا.", "bad_record"); }
            if (FreeformRecordStore.Validate(el) is { } bad) return Fail(400, bad, "bad_record");
            fields = el.GetRawText();
        }
        var who = v.UserId ?? v.AnonId ?? ip ?? "?";
        var limiter = v.UserId is null ? _anonLimit : _userLimit;
        if (!limiter.TryConsume(d.Id + "|" + who) || !_designLimit.TryConsume(d.Id))
            return Fail(429, "رُفعت ملفات كثيرة في وقت قصير — انتظر قليلًا ثم أعد المحاولة.", "rate_limited");
        byte[] bytes;
        await using (var s = file.OpenReadStream()) { using var ms = new MemoryStream((int)file.Length); await s.CopyToAsync(ms, ct); bytes = ms.ToArray(); }
        var type = string.IsNullOrWhiteSpace(file.ContentType) || file.ContentType.Length > 200 ? "application/octet-stream" : file.ContentType;
        var (f, error) = await _store.AddAsync(new FreeformFile
        {
            DesignId = d.Id, Collection = collection, Name = name, ContentType = type, FieldsJson = fields,
            CreatedByUserId = v.UserId, CreatedByName = userName ?? (v.UserId is null ? "زائر" : null), AnonId = v.UserId is null ? v.AnonId : null,
        }, bytes, ct);
        if (f is null) return Fail(400, error!, "limit");
        return new OkObjectResult(Dto(f, v));
    }

    public async Task<IActionResult> DownloadAsync(FreeformDesign d, FreeformRecordAccess.Viewer v, string collection, long id, CancellationToken ct)
    {
        if (!FreeformRecordStore.IsValidCollection(collection)) return Fail(400, BadCollection);
        var f = await _store.GetAsync(d.Id, collection, id, ct);
        if (f is null || (!FreeformRecordAccess.SeesAll(v, d) && !FreeformRecordAccess.Owns(v, f.CreatedByUserId, f.AnonId))) return Fail(404, "الملف غير موجود.", "not_found");
        var bytes = await _store.BytesAsync(f.Id, ct);
        if (bytes is null) return Fail(404, "الملف غير موجود.", "not_found");
        // يُقدَّم مرفقًا دائمًا، وصفحات HTML/SVG بنوع ثنائي حتى لا تُفتح على أصل المنصة.
        var risky = f.ContentType.Contains("html", StringComparison.OrdinalIgnoreCase) || f.ContentType.Contains("svg", StringComparison.OrdinalIgnoreCase)
            || f.ContentType.Contains("javascript", StringComparison.OrdinalIgnoreCase) || f.ContentType.Contains("xml", StringComparison.OrdinalIgnoreCase);
        return new FileContentResult(bytes, risky ? "application/octet-stream" : f.ContentType) { FileDownloadName = f.Name };
    }

    public async Task<IActionResult> DeleteAsync(FreeformDesign d, FreeformRecordAccess.Viewer v, string collection, long id, CancellationToken ct)
    {
        if (!FreeformRecordStore.IsValidCollection(collection)) return Fail(400, BadCollection);
        var f = await _store.GetAsync(d.Id, collection, id, ct);
        var owns = f is not null && FreeformRecordAccess.Owns(v, f.CreatedByUserId, f.AnonId);
        if (f is null || (!FreeformRecordAccess.SeesAll(v, d) && !owns)) return Fail(404, "الملف غير موجود.", "not_found");
        if (!v.Manager && !owns) return Fail(403, "يحذف الملفَّ رافعُه أو من يملك تعديل التصميم.", "forbidden");
        await _store.DeleteAsync(f.Id, ct);
        return new NoContentResult();
    }
}
