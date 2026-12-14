using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.Templates;
using ClosedXML.Excel;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>البيانات التوضيحية لصفحة بيانات كل نموذج، وملف Excel ذهابًا وإيابًا.</summary>
public class TemplateSampleDataTests
{
    private static TemplateDataContracts Contracts()
    {
        var dir = new DirectoryInfo(AppContext.BaseDirectory);
        while (dir is not null && !Directory.Exists(Path.Combine(dir.FullName, "ChatToDashboard.Api", "Templates", "Contracts"))) dir = dir.Parent;
        return new TemplateDataContracts(Path.Combine(dir!.FullName, "ChatToDashboard.Api", "Templates", "Contracts"));
    }

    [Fact]
    public void EveryContract_SampleRowsConvert_AndKeysJoin()
    {
        var all = Contracts();
        Assert.NotEmpty(all.Ids);
        foreach (var id in all.Ids)
        {
            var c = all.Find(id)!;
            if (c.Interactive) continue;
            var data = TemplateSampleData.Generate(c, new DateTime(2026, 12, 14));
            foreach (var t in c.Tables)
            {
                Assert.True(data[t.Key].Count > 0, $"{id}/{t.Key}: بلا صفوف");
                foreach (var row in data[t.Key])
                    foreach (var col in t.Columns)
                    {
                        var v = row[col.Name];
                        Assert.True(col.Type switch { "number" => v is double, "date" => v is DateTime, _ => v is string }, $"{id}/{t.Key}/{col.Name}: نوع خاطئ {v?.GetType().Name}");
                        if (col.Values is { Count: > 0 } && col.Type == "text" && !col.Key) Assert.Contains((string)v!, col.Values);
                    }
            }
            // عمود مفتاح مفرد في جدول وموجود في جدول آخر: كل قيمه في الجدول الآخر من قيم الأول (الروابط تعمل)
            foreach (var owner in c.Tables.Where(t => t.Columns.Count(x => x.Key) == 1))
            {
                var key = owner.Columns.Single(x => x.Key);
                if (key.Type == "date") continue;
                // المالك = أول جدول يعرّف هذا المفتاح مفردًا؛ الجداول الأخرى (ولو كان مفتاحها) تأخذ من قيمه
                if (c.Tables.First(x => x.Columns.Count(y => y.Key) == 1 && x.Columns.Any(y => y.Key && y.Name == key.Name)) != owner) continue;
                var ids = data[owner.Key].Select(r => r[key.Name]).ToHashSet();
                foreach (var other in c.Tables.Where(o => o != owner && o.Columns.Any(x => x.Name == key.Name)))
                    Assert.All(data[other.Key], r => Assert.Contains(r[key.Name], ids));
            }
        }
    }

    [Fact]
    public void Sample_IsDeterministic()
    {
        var c = Contracts().Find("pl-sales-pipeline")!;
        var a = TemplateSampleData.Generate(c, new DateTime(2026, 12, 14));
        var b = TemplateSampleData.Generate(c, new DateTime(2026, 12, 14));
        Assert.Equal(a["deals"][5]["المرحلة"], b["deals"][5]["المرحلة"]);
    }

    [Fact]
    public void Workbook_RoundTrips_OneSheetPerTable()
    {
        var c = Contracts().Find("pl-sales-pipeline")!;
        var data = TemplateSampleData.Generate(c);
        using var wb = new XLWorkbook();
        foreach (var t in c.Tables)
            ContractExcel.AddSheet(wb, t, data[t.Key].Select(r => (IReadOnlyList<object?>)t.Columns.Select(x => r[x.Name]).ToList()).ToList());
        using var ms = new MemoryStream();
        wb.SaveAs(ms); ms.Position = 0;
        var read = ContractExcel.Read(ms, c);
        foreach (var t in c.Tables)
        {
            Assert.Equal(data[t.Key].Count, read[t.Key].Count);
            var row = DashboardContractStore.ConvertRow(t, read[t.Key][0], out var bad);
            Assert.Null(bad);
            Assert.Equal(t.Columns.Count, row.Count);
        }
    }
}
