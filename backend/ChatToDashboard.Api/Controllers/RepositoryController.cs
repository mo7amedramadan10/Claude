using ChatToDashboard.Api.Data;
using ChatToDashboard.Api.Repository;
using ChatToDashboard.Api.Users;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

[ApiController]
[Route("api/repository")]
public class RepositoryController : ControllerBase
{
    private const long MaxUploadBytes = 50 * 1024 * 1024;

    private readonly RepositoryStore _store;
    private readonly UploadParser _parser;
    private readonly PermissionsService _permissions;
    private readonly UserStore _users;
    private readonly ChatToDashboard.Api.Semantics.ColumnSemanticsService _semantics;
    private readonly ChatToDashboard.Api.Semantics.ColumnSemanticsStore _semanticsStore;
    private readonly ILogger<RepositoryController> _logger;
    private readonly LinkedFileFetcher _linked;

    public RepositoryController(
        RepositoryStore store, UploadParser parser, PermissionsService permissions, UserStore users,
        ChatToDashboard.Api.Semantics.ColumnSemanticsService semantics, ChatToDashboard.Api.Semantics.ColumnSemanticsStore semanticsStore,
        ILogger<RepositoryController> logger, LinkedFileFetcher linked)
    {
        _linked = linked;
        _semantics = semantics;
        _semanticsStore = semanticsStore;
        _store = store;
        _parser = parser;
        _permissions = permissions;
        _users = users;
        _logger = logger;
    }

    /// <summary>
    /// Every file an Admin has, but for anyone else only the ones they can actually reach:
    /// the same two-layer rule DescribeSourcesAsync already applies before a query runs
    /// (the user's own file/category permission, AND — independently — a file with a
    /// recorded creator being auto-restricted to that creator/an Admin/whoever's explicitly
    /// granted). Actually *using* a file was always gated this way (download, query_data);
    /// this makes the file even being listed follow the same rule, so a user with no access
    /// to it never sees it exists at all, rather than a "🔒 مقيّد" entry they can't open.
    /// </summary>
    [HttpGet("files")]
    public async Task<IActionResult> Files(CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();

        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        var files = await _store.ListAsync(selection.EntityId, includeUsage: true, ct);
        if (user.Role == UserRoles.Admin) return Ok(files);

        var visible = files.Where(f =>
            selection.AllowsFile(f.Id) &&
            (string.IsNullOrWhiteSpace(f.CreatedByUserId)
                || string.Equals(f.CreatedByUserId, user.Id, StringComparison.OrdinalIgnoreCase)
                || f.PermittedUserIds.Contains(user.Id, StringComparer.OrdinalIgnoreCase)))
            .ToList();
        return Ok(visible);
    }

    [HttpGet("categories")]
    public async Task<IActionResult> Categories(CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        return Ok(await _store.ListCategoriesAsync(selection.EntityId, ct));
    }

    /// <summary>True only if <paramref name="id"/> names a file that actually belongs to the
    /// caller's current project — every by-id endpoint below checks this before acting, so a
    /// real file belonging to a different project 404s exactly like one that doesn't exist at
    /// all, the same "don't even confirm it exists" treatment UsersController gives a
    /// cross-organization user id.</summary>
    private async Task<bool> FileInCallerEntityAsync(string fileId, string? callerEntityId, CancellationToken ct)
    {
        var fileEntityId = await _store.GetEntityIdAsync(fileId, ct);
        return fileEntityId is not null && string.Equals(fileEntityId, callerEntityId, StringComparison.OrdinalIgnoreCase);
    }

    /// <summary>
    /// Parses uploaded files on the server and returns them as "pending" — they are only
    /// stored once the user assigns each one a category (and, for a new file, a display
    /// name/description) via POST files, or points them at an existing file's identity via
    /// POST files/{id}/update.
    /// </summary>
    [HttpPost("upload")]
    [RequestSizeLimit(MaxUploadBytes)]
    public async Task<IActionResult> Upload(
        [FromForm] IFormFileCollection files, [FromForm] string? progressToken, CancellationToken ct)
    {
        if (files is null || files.Count == 0)
            return BadRequest(new { error = "No files were uploaded." });

        // Only needed so a PDF's AI-extraction attempt (see UploadParser.TryExtractWithAiAsync)
        // is attributed to whoever uploaded it on the usage page — parsing itself needs no
        // permission check here, same as before this was resolved.
        var user = await _permissions.GetCurrentUserAsync(User, ct);

        var results = new List<PendingUpload>();
        foreach (var file in files)
        {
            if (!UploadParser.IsSupported(file.FileName))
            {
                results.Add(new PendingUpload
                {
                    Name = file.FileName,
                    Kind = "unknown",
                    Error = "نوع الملف غير مدعوم. المدعوم: xlsx و xls و csv و pdf.",
                });
                continue;
            }

            using var stream = file.OpenReadStream();
            results.Add(await _parser.ParseAsync(file.FileName, stream, user, progressToken, ct));
        }
        return Ok(results);
    }

    /// <summary>Polled by the browser (see wwwroot/index.html's upload flow) while the POST
    /// above is still running, for a PDF being read page-by-page by an AI document reader
    /// (see UploadParser/OllamaClient) — not background processing, just a second connection
    /// reading state the first one is updating live. 204 means nothing has been reported yet
    /// (a non-PDF file, a provider that reads the whole document in one call, or the request
    /// hasn't reached the AI-extraction step yet).</summary>
    [HttpGet("upload-progress/{token}")]
    public IActionResult UploadProgress(string token, [FromServices] UploadProgressTracker progress)
    {
        var current = progress.Get(token);
        return current is null ? NoContent() : Ok(current);
    }

    /// <summary>"Upload new file" — a completely new file identity, unrelated to any existing one.</summary>
    [HttpPost("files")]
    public async Task<IActionResult> Save([FromBody] SaveUploadRequest request, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(request.Token))
            return BadRequest(new { error = "token is required." });
        if (string.IsNullOrWhiteSpace(request.DisplayName))
            return BadRequest(new { error = "displayName is required." });
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        if (!_parser.TryTake(request.Token, out var parsed))
            return NotFound(new { error = "انتهت صلاحية الملف المرفوع. ارفعه من جديد." });

        try
        {
            var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
            var saved = await _store.SaveAsync(
                parsed, request.DisplayName, request.Description, request.Category, user.Id, selection.EntityId, ct);
            // طبقة المعنى: فهم أعمدة الجدول مرة واحدة في الخلفية — لا يؤخّر الحفظ ولا يُفشله.
            _semantics.AnalyzeInBackground(saved.EntityId, saved.TableName);
            return Ok(saved);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Failed to save {File} to the repository", parsed.FileName);
            return StatusCode(500, new { error = ex.Message });
        }
    }

    // ---------- ملف مرتبط برابط عام: ربط + مزامنة (الخيار الأول من مزامنة الجداول السحابية) ----------

    /// <summary>ينزّل الملف من الرابط ويمرّره على محلّل الرفع نفسه ثم يحفظه ملفًا جديدًا في المشروع مع الرابط للمزامنة لاحقًا.</summary>
    [HttpPost("link")]
    public async Task<IActionResult> Link([FromBody] LinkFileRequest request, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        if (!LinkedFileFetcher.IsValidUrl(request.Url)) return BadRequest(new { error = "أدخل رابطًا صحيحًا يبدأ بـ https://" });
        if (string.IsNullOrWhiteSpace(request.DisplayName)) return BadRequest(new { error = "اسم العرض مطلوب." });
        var (parsed, sheets, error) = await FetchAndParseAsync(request.Url.Trim(), request.DisplayName.Trim(), request.Sheet, user, ct);
        if (parsed is null) return BadRequest(new { error });
        try
        {
            var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
            var saved = await _store.SaveAsync(parsed, request.DisplayName.Trim(), request.Description ?? "", request.Category ?? "", user.Id, selection.EntityId, ct);
            await _store.SetSourceAsync(saved.Id, request.Url.Trim(), DateTime.UtcNow, null, request.Sheet, sheets, ct);
            _semantics.AnalyzeInBackground(saved.EntityId, saved.TableName);
            return Ok(await _store.FindAsync(saved.Id, ct) ?? saved);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Failed to save linked file {Url}", request.Url);
            return StatusCode(500, new { error = ex.Message });
        }
    }

    /// <summary>مزامنة ملف مرتبط: إعادة التنزيل واستبدال الجدول (هوية الجدول ثابتة كـ«تحديث الملف»)، مع تقرير بالأعمدة المضافة/المحذوفة.
    /// الفشل يبقي الجدول القديم ويُسجَّل سببه على الملف.</summary>
    [HttpPost("files/{id}/sync")]
    public async Task<IActionResult> Sync(string id, [FromBody] SyncFileRequest? request, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        if (!await FileInCallerEntityAsync(id, selection.EntityId, ct)) return NotFound(new { error = "الملف غير موجود." });
        var file = await _store.FindAsync(id, ct);
        // جدول سجلات تصميم حر: يُعاد بناؤه من السجلات لا من رابط خارجي.
        if (Freeform.FreeformRecordTableService.Parse(file?.SourceUrl) is { } rec)
        {
            var before0 = await _store.GetColumnsAsync(id, ct);
            var rf = await HttpContext.RequestServices.GetRequiredService<Freeform.FreeformRecordTableService>().SyncAsync(rec.DesignId, rec.Collection, ct);
            if (rf is null) return BadRequest(new { error = "لا سجلات في هذه المجموعة بعد، أو حُذف التصميم.", keptOld = true });
            var after0 = await _store.GetColumnsAsync(id, ct);
            var add0 = after0.Except(before0, StringComparer.OrdinalIgnoreCase).ToList(); var rem0 = before0.Except(after0, StringComparer.OrdinalIgnoreCase).ToList();
            return Ok(new { file = rf, rows = rf.RowCount, columns = rf.ColumnCount, addedColumns = add0, removedColumns = rem0, schemaChanged = add0.Count > 0 || rem0.Count > 0 });
        }
        // جدول نظام خارجي للمنظمة: تُعاد مزامنة النظام كله (لكل الكيانات المسموح لها).
        if (ExternalSystems.OrgSystemSyncService.Parse(file?.SourceUrl) is { } sys)
        {
            var before1 = await _store.GetColumnsAsync(id, ct);
            var outcome = await HttpContext.RequestServices.GetRequiredService<ExternalSystems.OrgSystemSyncService>().SyncAsync(sys.SystemId, ct);
            if (!outcome.Ok) return StatusCode(502, new { error = outcome.Error, keptOld = true });
            var sf = await _store.FindAsync(id, ct);
            if (sf is null) return NotFound(new { error = "هذا الجدول لم يعد متاحًا لهذا الكيان." });
            var after1 = await _store.GetColumnsAsync(id, ct);
            var add1 = after1.Except(before1, StringComparer.OrdinalIgnoreCase).ToList(); var rem1 = before1.Except(after1, StringComparer.OrdinalIgnoreCase).ToList();
            return Ok(new { file = sf, rows = sf.RowCount, columns = sf.ColumnCount, addedColumns = add1, removedColumns = rem1, schemaChanged = add1.Count > 0 || rem1.Count > 0 });
        }
        if (file?.SourceUrl is null) return BadRequest(new { error = "هذا الملف غير مرتبط برابط. استخدم «تحديث البيانات» لرفع نسخة جديدة." });
        var before = await _store.GetColumnsAsync(id, ct);
        var sheet = string.IsNullOrWhiteSpace(request?.Sheet) ? file.SourceSheet : request!.Sheet!.Trim();
        var (parsed, sheets, error) = await FetchAndParseAsync(file.SourceUrl, file.DisplayName, sheet, user, ct);
        if (parsed is null)
        {
            await _store.SetSourceAsync(id, file.SourceUrl, file.LastSyncedAt, error, file.SourceSheet, file.SourceSheets, ct);
            return StatusCode(502, new { error, keptOld = true });
        }
        try
        {
            var updated = await _store.UpdateDataAsync(id, parsed, ct);
            if (updated is null) return NotFound(new { error = "الملف غير موجود." });
            await _store.SetSourceAsync(id, file.SourceUrl, DateTime.UtcNow, null, sheet, sheets, ct);
            _semantics.AnalyzeInBackground(updated.EntityId, updated.TableName);
            var after = await _store.GetColumnsAsync(id, ct);
            var added = after.Except(before, StringComparer.OrdinalIgnoreCase).ToList();
            var removed = before.Except(after, StringComparer.OrdinalIgnoreCase).ToList();
            return Ok(new { file = await _store.FindAsync(id, ct) ?? updated, rows = updated.RowCount, columns = updated.ColumnCount, addedColumns = added, removedColumns = removed, schemaChanged = added.Count > 0 || removed.Count > 0 });
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Failed to sync linked file {Id}", id);
            await _store.SetSourceAsync(id, file.SourceUrl, file.LastSyncedAt, ex.Message, file.SourceSheet, file.SourceSheets, ct);
            return StatusCode(500, new { error = ex.Message, keptOld = true });
        }
    }

    /// <summary>فكّ الربط: يبقى الملف وجدوله كلقطة أخيرة، ويزول زر المزامنة.</summary>
    [HttpDelete("files/{id}/link")]
    public async Task<IActionResult> Unlink(string id, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        if (!await FileInCallerEntityAsync(id, selection.EntityId, ct)) return NotFound(new { error = "الملف غير موجود." });
        await _store.SetSourceAsync(id, null, null, null, null, null, ct);
        return NoContent();
    }

    /// <summary>تنزيل من الرابط ثم التحليل بمحلّل الرفع (نفس المسار: مؤقت → ParsedUpload) — يعيد (null, سبب) عند أي فشل برسالة للمستخدم.</summary>
    /// <summary>يعيد أيضًا أسماء أوراق ملف Excel (فارغة لـ CSV) لتعرضها الواجهة للاختيار.</summary>
    private async Task<(ParsedUpload? Parsed, List<string> Sheets, string? Error)> FetchAndParseAsync(string url, string displayName, string? sheet, AppUser user, CancellationToken ct)
    {
        FetchedFile fetched;
        try { fetched = await _linked.FetchAsync(url, displayName, ct); }
        catch (OperationCanceledException) when (ct.IsCancellationRequested) { throw; }
        catch (InvalidOperationException ex) { return (null, new(), ex.Message); }
        catch (HttpRequestException ex) { return (null, new(), "تعذّر الوصول إلى الرابط: " + ex.Message); }
        catch (TaskCanceledException) { return (null, new(), "انتهت مهلة التنزيل (60 ثانية). جرّب لاحقًا أو تأكد من الرابط."); }
        var sheets = new List<string>();
        if (fetched.FileName.EndsWith(".xlsx", StringComparison.OrdinalIgnoreCase))
        {
            var temp = Path.Combine(Path.GetTempPath(), Guid.NewGuid().ToString("N") + ".xlsx");
            try { await System.IO.File.WriteAllBytesAsync(temp, fetched.Bytes, ct); sheets = TabularFileParser.SheetNames(temp); }
            catch (Exception ex) { return (null, new(), "تعذّرت قراءة ملف Excel: " + ex.Message); }
            finally { try { System.IO.File.Delete(temp); } catch { } }
        }
        else sheet = null;
        PendingUpload pending;
        using (var ms = new MemoryStream(fetched.Bytes)) pending = await _parser.ParseAsync(fetched.FileName, ms, user, null, sheet, ct);
        if (pending.Error is not null) return (null, sheets, "تعذّرت قراءة الملف: " + pending.Error);
        if (!_parser.TryTake(pending.Token, out var parsed)) return (null, sheets, "تعذّرت قراءة الملف.");
        if (parsed.Table is null || parsed.Table.Columns.Count == 0) return (null, sheets, $"لم يُعثر على جدول بيانات في {(sheet is null ? "الورقة الأولى" : "الورقة «" + sheet + "»")} — هل هي فارغة؟{(sheets.Count > 1 ? " الأوراق المتاحة: " + string.Join("، ", sheets) + "." : "")}");
        return (parsed, sheets, null);
    }

    /// <summary>
    /// "Update this file" — re-uploads data into an existing file's identity. Display name,
    /// category, relationships and permissions are preserved; only the data and "last
    /// updated" change, and the queryable table identity never changes.
    /// </summary>
    [HttpPost("files/{id}/update")]
    public async Task<IActionResult> UpdateData(string id, [FromBody] UpdateFileDataRequest request, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(request.Token))
            return BadRequest(new { error = "token is required." });
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        if (!await FileInCallerEntityAsync(id, selection.EntityId, ct))
            return NotFound(new { error = "الملف غير موجود." });
        if (!_parser.TryTake(request.Token, out var parsed))
            return NotFound(new { error = "انتهت صلاحية الملف المرفوع. ارفعه من جديد." });

        try
        {
            var updated = await _store.UpdateDataAsync(id, parsed, ct);
        // طبقة المعنى: بيانات جديدة قد تغيّر معاني الأعمدة — تحليل في الخلفية.
        _semantics.AnalyzeInBackground(updated?.EntityId, updated?.TableName);
            return updated is null ? NotFound(new { error = "الملف غير موجود." }) : Ok(updated);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Failed to update data for repository file {Id}", id);
            return StatusCode(500, new { error = ex.Message });
        }
    }

    /// <summary>
    /// The original file exactly as uploaded (or as of the last "Update this file"), for the
    /// user to download. Gated the same way actually *using* this file as a data source
    /// already is — creator, an Admin, or someone explicitly granted (see
    /// AnalyticsTools.DescribeSourcesAsync's RestrictedFileTables) — since a raw export is at
    /// least as sensitive as a query result. Merely seeing the file listed in "مستودع
    /// الملفات" does not itself grant this, same as it doesn't grant querying it.
    /// </summary>
    // ---------- طبقة المعنى (Semantics/): معاني أعمدة ملف مرفوع ----------

    /// <summary>معاني أعمدة جدول الملف كما خُزّنت (آلية أو مؤكدة من المستخدم) مع القاموس للمراجعة.</summary>
    [HttpGet("files/{id}/semantics")]
    public async Task<IActionResult> GetSemantics(string id, CancellationToken ct)
    {
        var (file, error) = await FindAccessibleFileAsync(id, ct);
        if (file is null) return error!;
        if (string.IsNullOrWhiteSpace(file.TableName)) return Ok(new { columns = Array.Empty<object>(), concepts = ChatToDashboard.Api.Semantics.ConceptCatalog.Concepts });
        var rows = await _semanticsStore.ListForTableAsync(file.EntityId ?? "", file.TableName, ct);
        return Ok(new { tableName = file.TableName, columns = rows, concepts = ChatToDashboard.Api.Semantics.ConceptCatalog.Concepts });
    }

    /// <summary>إعادة تحليل معاني الأعمدة الآن (متزامن) — بعد تغيّر البيانات أو عند الشك في النتيجة.</summary>
    [HttpPost("files/{id}/semantics/analyze")]
    public async Task<IActionResult> AnalyzeSemantics(string id, CancellationToken ct)
    {
        var (file, error) = await FindAccessibleFileAsync(id, ct);
        if (file is null) return error!;
        if (string.IsNullOrWhiteSpace(file.TableName) || string.IsNullOrWhiteSpace(file.EntityId))
            return BadRequest(new { error = "هذا الملف ليس له جدول بيانات." });
        var rows = await _semantics.AnalyzeTableAsync(file.EntityId, file.TableName, ct);
        return Ok(new { tableName = file.TableName, columns = rows });
    }

    /// <summary>تأكيد أو تصحيح معنى عمود من المستخدم — يفوز على أي تحليل آلي لاحق.</summary>
    [HttpPut("files/{id}/semantics/{column}")]
    public async Task<IActionResult> SetSemantic(string id, string column, [FromBody] ChatToDashboard.Api.Semantics.SetColumnSemanticRequest request, CancellationToken ct)
    {
        var (file, error) = await FindAccessibleFileAsync(id, ct);
        if (file is null) return error!;
        if (string.IsNullOrWhiteSpace(file.TableName) || string.IsNullOrWhiteSpace(file.EntityId))
            return BadRequest(new { error = "هذا الملف ليس له جدول بيانات." });
        if (request.Concept is not null && !ChatToDashboard.Api.Semantics.ConceptCatalog.IsKnown(request.Concept))
            return BadRequest(new { error = "المفهوم غير معروف في القاموس." });
        var role = request.Role ?? ChatToDashboard.Api.Semantics.ConceptCatalog.Find(request.Concept)?.Role ?? ChatToDashboard.Api.Semantics.ConceptRoles.Text;
        var valueMap = request.ValueMap is { Count: > 0 } ? System.Text.Json.JsonSerializer.Serialize(request.ValueMap) : null;
        await _semantics.SetByUserAsync(file.EntityId, file.TableName, column, request.Concept, role, request.Unit, valueMap, ct);
        return NoContent();
    }

    private async Task<(RepositoryFile? File, IActionResult? Error)> FindAccessibleFileAsync(string id, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return (null, Unauthorized());
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        var file = (await _store.ListAsync(selection.EntityId, ct)).FirstOrDefault(f => f.Id == id);
        return file is null ? (null, NotFound(new { error = "الملف غير موجود." })) : (file, null);
    }

    [HttpGet("files/{id}/download")]
    public async Task<IActionResult> Download(string id, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();

        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        if (!await FileInCallerEntityAsync(id, selection.EntityId, ct))
            return NotFound(new { error = "الملف غير موجود." });

        var createdByUserId = await _store.GetCreatedByUserIdAsync(id, ct);
        if (createdByUserId is null) return NotFound(new { error = "الملف غير موجود." });

        if (user.Role != UserRoles.Admin && !string.Equals(createdByUserId, user.Id, StringComparison.OrdinalIgnoreCase))
        {
            var granted = await _store.GetPermittedUserIdsAsync(id, ct);
            if (!granted.Contains(user.Id, StringComparer.OrdinalIgnoreCase))
                return Forbid();
        }

        var file = await _store.GetFileContentAsync(id, ct);
        if (file is null)
            return NotFound(new { error = "الملف الأصلي غير محفوظ (رُفع قبل إتاحة التنزيل) — أعد رفعه عبر «تحديث البيانات»." });

        var (content, originalFileName) = file.Value;
        var downloadName = string.IsNullOrWhiteSpace(originalFileName) ? $"{id}.bin" : originalFileName;
        // CSV بترميز UTF-8 بلا BOM يفتحه Excel على Windows بترميز النظام فيظهر العربي مشوّهًا؛ إضافة BOM تصلحه ولا تؤثر في غيره.
        if (downloadName.EndsWith(".csv", StringComparison.OrdinalIgnoreCase) && content.Length >= 3 && !(content[0] == 0xEF && content[1] == 0xBB && content[2] == 0xBF))
            content = new byte[] { 0xEF, 0xBB, 0xBF }.Concat(content).ToArray();
        return File(content, ContentTypeFor(downloadName), downloadName);
    }

    private static string ContentTypeFor(string fileName) => Path.GetExtension(fileName).ToLowerInvariant() switch
    {
        ".xlsx" => "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        ".xls" => "application/vnd.ms-excel",
        ".csv" => "text/csv",
        ".pdf" => "application/pdf",
        _ => "application/octet-stream",
    };

    /// <summary>Edits display name/description/category without touching the data.</summary>
    [HttpPut("files/{id}/meta")]
    public async Task<IActionResult> UpdateMeta(string id, [FromBody] UpdateFileMetaRequest request, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(request.DisplayName))
            return BadRequest(new { error = "displayName is required." });
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        if (!await FileInCallerEntityAsync(id, selection.EntityId, ct))
            return NotFound(new { error = "الملف غير موجود." });
        var ok = await _store.UpdateMetaAsync(id, request.DisplayName, request.Description, request.Category, ct);
        return ok ? NoContent() : NotFound(new { error = "الملف غير موجود." });
    }

    /// <summary>The file's creator (its automatic, un-removable access) plus every named
    /// user explicitly granted on top of that — names resolved here (not left to the
    /// frontend) so a non-Admin creator, who can't call the Admin-only GET /api/users to
    /// build their own id->name map, still sees real names for the people already granted.</summary>
    [HttpGet("files/{id}/permissions")]
    public async Task<IActionResult> GetPermissions(string id, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        if (!await FileInCallerEntityAsync(id, selection.EntityId, ct))
            return NotFound(new { error = "الملف غير موجود." });

        var createdByUserId = await _store.GetCreatedByUserIdAsync(id, ct);
        if (createdByUserId is null) return NotFound(new { error = "الملف غير موجود." });

        var creator = string.IsNullOrWhiteSpace(createdByUserId) ? null : await _users.FindByIdAsync(createdByUserId, ct);
        var grantedIds = await _store.GetPermittedUserIdsAsync(id, ct);
        var granted = new List<object>();
        foreach (var userId in grantedIds)
        {
            var u = await _users.FindByIdAsync(userId, ct);
            granted.Add(new { userId, displayName = u?.DisplayName ?? u?.Username ?? userId, username = u?.Username });
        }
        return Ok(new
        {
            creatorId = createdByUserId,
            creatorName = creator?.DisplayName ?? creator?.Username,
            granted,
        });
    }

    /// <summary>
    /// Grants named users access to this file on top of its automatic, un-removable
    /// creator-only restriction (see RepositoryModels.cs) — the file's own creator, or an
    /// Admin standing in for them. request.UserIds is the *additional* grant list; the
    /// creator's own access never needs to be (and can't be) listed here to keep it.
    /// </summary>
    [HttpPut("files/{id}/permissions")]
    public async Task<IActionResult> SetPermissions(string id, [FromBody] UpdateFilePermissionsRequest request, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        if (!await FileInCallerEntityAsync(id, selection.EntityId, ct))
            return NotFound(new { error = "الملف غير موجود." });
        var createdByUserId = await _store.GetCreatedByUserIdAsync(id, ct);
        if (createdByUserId is null) return NotFound(new { error = "الملف غير موجود." });
        if (user.Role != UserRoles.Admin && !string.Equals(createdByUserId, user.Id, StringComparison.OrdinalIgnoreCase))
            return Forbid();

        await _store.SetPermittedUserIdsAsync(id, request.UserIds, ct);
        return NoContent();
    }

    [HttpPost("files/{id}/relationships")]
    public async Task<IActionResult> AddRelationship(string id, [FromBody] AddFileRelationshipRequest request, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(request.RelatedFileId) || string.IsNullOrWhiteSpace(request.SharedColumn))
            return BadRequest(new { error = "relatedFileId and sharedColumn are required." });
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        if (!await FileInCallerEntityAsync(id, selection.EntityId, ct)
            || !await FileInCallerEntityAsync(request.RelatedFileId, selection.EntityId, ct))
            return NotFound(new { error = "الملف غير موجود." });
        var relationship = await _store.AddRelationshipAsync(id, request.RelatedFileId, request.SharedColumn, ct);
        return Ok(relationship);
    }

    [HttpDelete("files/{id}/relationships/{relationshipId}")]
    public async Task<IActionResult> DeleteRelationship(string id, string relationshipId, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        if (!await FileInCallerEntityAsync(id, selection.EntityId, ct))
            return NotFound(new { error = "الملف غير موجود." });
        await _store.DeleteRelationshipAsync(id, relationshipId, ct);
        return NoContent();
    }

    /// <summary>Drops a pending upload that the user cancelled.</summary>
    [HttpDelete("pending/{token}")]
    public IActionResult DiscardPending(string token)
    {
        _parser.Discard(token);
        return NoContent();
    }

    /// <summary>Deleting a file is at least as sensitive as managing its permissions —
    /// gated the same way SetPermissions above is: the file's creator, or an Admin standing
    /// in for them. Someone merely granted query/view access to the file is not enough.</summary>
    [HttpDelete("files/{id}")]
    public async Task<IActionResult> Delete(string id, CancellationToken ct)
    {
        var user = await _permissions.GetCurrentUserAsync(User, ct);
        if (user is null) return Unauthorized();
        var selection = await _permissions.GetEffectiveSelectionAsync(user, null, ct);
        if (!await FileInCallerEntityAsync(id, selection.EntityId, ct))
            return NotFound(new { error = "الملف غير موجود." });
        var createdByUserId = await _store.GetCreatedByUserIdAsync(id, ct);
        if (createdByUserId is null) return NotFound(new { error = "الملف غير موجود." });
        if (user.Role != UserRoles.Admin && !string.Equals(createdByUserId, user.Id, StringComparison.OrdinalIgnoreCase))
            return Forbid();

        // طبقة المعنى: صفوف أعمدة هذا الجدول تُحذف معه حتى لا تُلحق بجدول لاحق يحمل الاسم نفسه.
        var doomed = (await _store.ListAsync(selection.EntityId, ct)).FirstOrDefault(f => f.Id == id);
        await _store.DeleteAsync(id, ct);
        if (doomed is { TableName.Length: > 0, EntityId.Length: > 0 })
            await _semanticsStore.DeleteForTableAsync(doomed.EntityId, doomed.TableName, ct);
        return NoContent();
    }
}
