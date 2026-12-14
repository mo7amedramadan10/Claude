using ChatToDashboard.Api.Templates;
using ClosedXML.Excel;

namespace ChatToDashboard.Api.DashboardData;

/// <summary>ملفات Excel لصفحة بيانات النموذج: ورقة لكل جدول بعناوين أعمدته (كتابة)، وقراءة الأوراق المطابقة (رفع).</summary>
public static class ContractExcel
{
    /// <summary>اسم ورقة صالح في Excel (≤31 حرفًا، بلا \ / ? * [ ] :).</summary>
    public static string SheetName(TemplateDataTable t)
    {
        var n = string.Concat((string.IsNullOrWhiteSpace(t.Name) ? t.Key : t.Name).Where(ch => !"\\/?*[]:".Contains(ch))).Trim();
        if (n.Length == 0) n = t.Key;
        return n.Length > 31 ? n[..31] : n;
    }

    public static string SafeName(string s)
    {
        var n = string.Concat(s.Where(ch => !Path.GetInvalidFileNameChars().Contains(ch))).Trim();
        return n.Length == 0 ? "data" : n;
    }

    /// <summary>ورقة جدول: العناوين بتلميح لكل عمود، والصفوف (اختيارية) بقيمها المكتوبة بأنواعها.</summary>
    public static IXLWorksheet AddSheet(XLWorkbook wb, TemplateDataTable table, IReadOnlyList<IReadOnlyList<object?>>? rows = null, string? sheetName = null)
    {
        var name = sheetName ?? SheetName(table);
        var unique = name; var k = 2;
        while (wb.Worksheets.Any(w => w.Name == unique)) unique = (name.Length > 28 ? name[..28] : name) + " " + k++;
        var sheet = wb.Worksheets.Add(unique);
        sheet.RightToLeft = true;
        for (var i = 0; i < table.Columns.Count; i++)
        {
            var col = table.Columns[i];
            var cell = sheet.Cell(1, i + 1);
            cell.Value = col.Name;
            var hint = col.Type == "number" ? "رقم" : col.Type == "date" ? "تاريخ (2026-03-31)" : "نص";
            if (col.Values is { Count: > 0 }) hint += " — القيم: " + string.Join("، ", col.Values);
            if (!string.IsNullOrWhiteSpace(col.Note)) hint += "\n" + col.Note;
            cell.CreateComment().AddText(hint);
        }
        sheet.Row(1).Style.Font.Bold = true;
        sheet.SheetView.FreezeRows(1);
        if (rows is not null)
            for (var r = 0; r < rows.Count; r++)
                for (var i = 0; i < table.Columns.Count && i < rows[r].Count; i++)
                {
                    var cell = sheet.Cell(r + 2, i + 1);
                    switch (rows[r][i])
                    {
                        case null: break;
                        case DateTime dt: cell.Value = dt; cell.Style.DateFormat.Format = "yyyy-mm-dd"; break;
                        case double or float or decimal or long or int: cell.Value = Convert.ToDouble(rows[r][i]); break;
                        default: cell.Value = rows[r][i]!.ToString(); break;
                    }
                }
        for (var i = 0; i < table.Columns.Count; i++) sheet.Column(i + 1).Width = Math.Clamp(table.Columns[i].Name.Length + 6, 12, 40);
        return sheet;
    }

    /// <summary>
    /// يقرأ أوراق الملف المطابقة لجداول العقد (باسم الورقة = اسم الجدول أو مفتاحه بعد التوحيد؛ ملف بورقة واحدة لعقد بجدول واحد
    /// يُقبل أيًّا كان اسمها). لكل جدول: الصفوف قيمًا نصية بأسماء أعمدة العقد (المطابقة بالعناوين بعد التوحيد).
    /// </summary>
    public static Dictionary<string, List<Dictionary<string, string?>>> Read(Stream stream, TemplateDataContract contract)
    {
        using var wb = new XLWorkbook(stream);
        var result = new Dictionary<string, List<Dictionary<string, string?>>>();
        var sheets = wb.Worksheets.ToList();
        foreach (var t in contract.Tables)
        {
            var sheet = sheets.FirstOrDefault(s => Same(s.Name, SheetName(t)) || Same(s.Name, t.Name) || Same(s.Name, t.Key))
                ?? (contract.Tables.Count == 1 && sheets.Count == 1 ? sheets[0] : null);
            if (sheet is null) continue;
            var used = sheet.RangeUsed();
            if (used is null) { result[t.Key] = new(); continue; }
            var first = used.FirstRow().RowNumber(); var last = used.LastRow().RowNumber();
            var lastCol = used.LastColumn().ColumnNumber();
            var map = new Dictionary<int, string>();
            for (var c = 1; c <= lastCol; c++)
            {
                var h = DashboardDataSql.NormalizeHeader(sheet.Cell(first, c).GetString());
                var col = t.Columns.FirstOrDefault(x => DashboardDataSql.NormalizeHeader(x.Name) == h);
                if (col is not null && !map.ContainsValue(col.Name)) map[c] = col.Name;
            }
            var rows = new List<Dictionary<string, string?>>();
            for (var r = first + 1; r <= last; r++)
            {
                var row = new Dictionary<string, string?>();
                foreach (var (c, name) in map)
                {
                    var cell = sheet.Cell(r, c);
                    if (cell.IsEmpty()) continue;
                    row[name] = cell.DataType switch
                    {
                        XLDataType.DateTime => cell.GetDateTime().ToString("yyyy-MM-dd"),
                        XLDataType.Number => cell.GetDouble().ToString(System.Globalization.CultureInfo.InvariantCulture),
                        XLDataType.Boolean => cell.GetBoolean() ? "1" : "0",
                        _ => cell.GetString().Trim(),
                    };
                }
                if (row.Values.Any(v => !string.IsNullOrWhiteSpace(v))) rows.Add(row);
            }
            result[t.Key] = rows;
        }
        return result;
    }

    private static bool Same(string a, string b) => DashboardDataSql.NormalizeHeader(a) == DashboardDataSql.NormalizeHeader(b);
}
