using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.History;
using ChatToDashboard.Api.Templates;
using ClosedXML.Excel;
using Microsoft.AspNetCore.Mvc;

namespace ChatToDashboard.Api.Controllers;

/// <summary>
/// بناء لوحة من نموذج بلا مصدر في الكيان: (1) ملف Excel بورقة لكل جدول من صفحة بيانات النموذج يُنزَّل فارغًا ثم يُملأ ويُرفع
/// فتُبنى اللوحة منه، (2) «ابنِ بأرقام توضيحية»: اللوحة تُبنى فورًا على صفوف توضيحية مكتوبة في صفحة بياناتها فيعدّلها المستخدم
/// بعد ذلك من الصفحة نفسها أو يستبدلها ببياناته. في الحالتين كل جداول صفحة البيانات «مكتوبة يدويًا» والعناصر تُحسب بجمل النموذج.
/// </summary>
public partial class HistoryController
{
    private const long MaxWorkbookBytes = 25 * 1024 * 1024;

    /// <summary>لوحة مسودة بعناصر النموذج وكل جداول صفحة بياناته يدوية فارغة (المسار المشترك لـ«ابدأ بلا بيانات» وما بعده).</summary>
    private async Task<(DashboardHistoryEntry Entry, Dictionary<string, DashboardContractTable> Tables)> CreateManualDashboardAsync(
        BuiltinDashboardTemplate template, TemplateDataContract contract, CancellationToken ct)
    {
        var entityId = await CurrentEntityIdAsync(ct);
        var saved = await _store.SaveAsync(new DashboardHistoryEntry
        {
            UserId = UserId, Question = template.Name, QueryDescription = template.Name, Summary = template.Description,
            WidgetsJson = TemplateWidgets(template, contract).ToJsonString(), FiltersJson = "[]", ActiveFiltersJson = "{}",
            EntityId = entityId, TemplateId = template.Id,
        }, ct);
        var org = string.IsNullOrWhiteSpace(entityId) ? null : (await _entities.FindByIdAsync(entityId!, ct))?.OrganizationId;
        var tables = new Dictionary<string, DashboardContractTable>();
        var name = await MyNameAsync(ct);
        foreach (var t in contract.Tables)
            tables[t.Key] = await _contractStore.SetManualAsync(null, saved.Id, entityId, org, contract.Id, t, name, ct);
        return (saved, tables);
    }

    private async Task<string?> MyNameAsync(CancellationToken ct)
    {
        var me = await _users.FindByIdAsync(UserId, ct);
        return string.IsNullOrWhiteSpace(me?.DisplayName) ? me?.Username : me!.DisplayName;
    }

    private (BuiltinDashboardTemplate? T, TemplateDataContract? C, IActionResult? Error) GridTemplate(string? templateId)
    {
        var template = string.IsNullOrWhiteSpace(templateId) ? null : BuiltinTemplates.Dashboards.FirstOrDefault(d => d.Id == templateId);
        var contract = template is null ? null : _contracts.Find(template.Id);
        if (template is null || contract is null) return (null, null, NotFound(new { error = "النموذج غير موجود أو ليس له صفحة بيانات." }));
        if (!string.IsNullOrWhiteSpace(template.RenderKind) || contract.Interactive)
            return (template, contract, BadRequest(new { error = "هذا نموذج تفاعلي: بياناته تُقرأ من ملفات الكيان — ارفع ملفاتك من «البيانات» ثم استخدم النموذج.", code = "interactive" }));
        return (template, contract, null);
    }

    /// <summary>
    /// ملف Excel لصفحة بيانات النموذج: ورقة لكل جدول باسمه، والعناوين أعمدة الجدول بتلميح لكل عمود (النوع والقيم المعتمدة
    /// والوصف). <c>sample=true</c> يملؤه بالبيانات التوضيحية نفسها التي يستخدمها «ابنِ بأرقام توضيحية».
    /// </summary>
    [HttpGet("template-workbook/{templateId}")]
    public IActionResult TemplateWorkbook(string templateId, [FromQuery] bool sample = false)
    {
        var template = BuiltinTemplates.Dashboards.FirstOrDefault(d => d.Id == templateId);
        var contract = template is null ? null : _contracts.Find(template.Id);
        if (template is null || contract is null) return NotFound(new { error = "النموذج غير موجود أو ليس له صفحة بيانات." });
        var data = sample && !contract.Interactive ? TemplateSampleData.Generate(contract) : null;
        using var wb = new XLWorkbook();
        foreach (var t in contract.Tables)
            ContractExcel.AddSheet(wb, t, data?.GetValueOrDefault(t.Key)?.Select(r => (IReadOnlyList<object?>)t.Columns.Select(c => r.GetValueOrDefault(c.Name)).ToList()).ToList());
        using var ms = new MemoryStream();
        wb.SaveAs(ms);
        return File(ms.ToArray(), "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            (sample ? "بيانات توضيحية - " : "نموذج بيانات - ") + ContractExcel.SafeName(template.Name) + ".xlsx");
    }

    /// <summary>«ابنِ بأرقام توضيحية»: لوحة جديدة على بيانات توضيحية مكتوبة في صفحة بياناتها، محسوبة بجمل النموذج.</summary>
    [HttpPost("sample-from-template")]
    public async Task<IActionResult> SampleFromTemplate([FromBody] CreateFromTemplateRequest request, CancellationToken ct)
    {
        var (template, contract, error) = GridTemplate(request.TemplateId);
        if (error is not null) return error;
        var (entry, tables) = await CreateManualDashboardAsync(template!, contract!, ct);
        var data = TemplateSampleData.Generate(contract!);
        var name = await MyNameAsync(ct);
        foreach (var t in contract!.Tables)
            if (data.TryGetValue(t.Key, out var rows) && rows.Count > 0)
                await _contractStore.InsertRowsAsync(tables[t.Key], t, rows, false, name, ct);
        var applied = await _contractService.ApplyAsync(entry, contract, ct, strict: true);
        var summary = $"بُنيت «{template!.Name}» على بيانات توضيحية ({data.Values.Sum(r => r.Count):N0} صف في {contract.Tables.Count} جدول): " +
            $"{applied.Applied} من {contract.Widgets.Count} عنصر محسوب. عدّل الأرقام أو استبدلها ببياناتك من «🗄️ البيانات» (الكتابة المباشرة أو رفع Excel).";
        entry.Summary = summary;
        await _store.UpdateContentAsync(entry.Id, summary, entry.WidgetsJson, entry.FiltersJson, entry.ActiveFiltersJson, ct);
        var saved = await _store.GetByIdAsync(entry.Id, ct) ?? entry;
        return Ok(new { entry = await EnrichAsync(saved, ct), apply = DashboardContractController.ApplyDto(applied) });
    }

    /// <summary>
    /// رفع ملف Excel المملوء (بورقة لكل جدول، بأسماء الجداول أو مفاتيحها؛ وملف بورقة واحدة لنموذج بجدول واحد) فتُبنى لوحة جديدة
    /// منه: الأعمدة تُطابَق بالعناوين، والقيم تُحوَّل إلى أنواعها، والمرفوض يُعدّ ويُذكر.
    /// </summary>
    [HttpPost("excel-from-template")]
    [RequestSizeLimit(MaxWorkbookBytes)]
    public async Task<IActionResult> ExcelFromTemplate([FromForm] string? templateId, IFormFile? file, CancellationToken ct)
    {
        var (template, contract, error) = GridTemplate(templateId);
        if (error is not null) return error;
        if (file is null || file.Length == 0) return BadRequest(new { error = "اختر ملف Excel." });
        if (!file.FileName.EndsWith(".xlsx", StringComparison.OrdinalIgnoreCase)) return BadRequest(new { error = "الصيغة المقبولة: ‎.xlsx (نزّل النموذج من صفحة البيانات واملأه)." });
        Dictionary<string, List<Dictionary<string, string?>>> sheets;
        try
        {
            await using var stream = file.OpenReadStream();
            sheets = ContractExcel.Read(stream, contract!);
        }
        catch (Exception ex) when (ex is not OperationCanceledException) { return BadRequest(new { error = "تعذّرت قراءة الملف: " + ex.Message }); }
        if (sheets.Values.All(r => r.Count == 0))
            return BadRequest(new { error = "لا توجد صفوف في أوراق الملف المطابقة لجداول النموذج — املأ الأوراق بأسماء الجداول نفسها تحت العناوين كما هي." });

        var (entry, tables) = await CreateManualDashboardAsync(template!, contract!, ct);
        var name = await MyNameAsync(ct);
        var report = new List<object>();
        foreach (var t in contract!.Tables)
        {
            var input = sheets.GetValueOrDefault(t.Key) ?? new();
            var rows = new List<Dictionary<string, object?>>();
            var rejected = 0; string? firstRejected = null;
            foreach (var r in input.Take(DashboardDataStore.MaxRows))
            {
                var row = DashboardContractStore.ConvertRow(t, r, out var bad);
                if (bad is not null) { rejected++; firstRejected ??= bad; }
                if (row.Values.Any(v => v is not null)) rows.Add(row);
            }
            if (rows.Count > 0) await _contractStore.InsertRowsAsync(tables[t.Key], t, rows, false, name, ct);
            report.Add(new { table = t.Name, sheet = sheets.ContainsKey(t.Key), rows = rows.Count, rejected, firstRejected });
        }
        var applied = await _contractService.ApplyAsync(entry, contract, ct, strict: true);
        var summary = $"بُنيت «{template!.Name}» من ملف «{file.FileName}»: {applied.Applied} من {contract.Widgets.Count} عنصر محسوب" +
            (applied.Pending.Count > 0 ? $"، و{applied.Pending.Count} ينتظر بيانات لم تُملأ." : ".") + " عدّل البيانات من «🗄️ البيانات».";
        entry.Summary = summary;
        await _store.UpdateContentAsync(entry.Id, summary, entry.WidgetsJson, entry.FiltersJson, entry.ActiveFiltersJson, ct);
        var saved = await _store.GetByIdAsync(entry.Id, ct) ?? entry;
        return Ok(new { entry = await EnrichAsync(saved, ct), tables = report, apply = DashboardContractController.ApplyDto(applied) });
    }
}
