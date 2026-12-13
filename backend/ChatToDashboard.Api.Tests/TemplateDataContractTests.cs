using ChatToDashboard.Api.Templates;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>عقود بيانات النماذج (صفحة البيانات الثابتة لكل نموذج): تُقرأ من مجلد العقود الحقيقي.</summary>
public class TemplateDataContractTests
{
    private static string Folder()
    {
        var dir = new DirectoryInfo(AppContext.BaseDirectory);
        while (dir is not null && !Directory.Exists(Path.Combine(dir.FullName, "ChatToDashboard.Api", "Templates", "Contracts"))) dir = dir.Parent;
        Assert.NotNull(dir);
        return Path.Combine(dir!.FullName, "ChatToDashboard.Api", "Templates", "Contracts");
    }

    [Fact]
    public void EveryGridTemplate_HasContract_MatchingItsWidgets()
    {
        var contracts = new TemplateDataContracts(Folder());
        Assert.Empty(contracts.Problems);
        var missing = new List<string>();
        foreach (var t in BuiltinTemplates.Dashboards.Where(d => d.RenderKind is null))
        {
            var c = contracts.Find(t.Id);
            if (c is null) { missing.Add(t.Id); continue; }
            Assert.True(t.Widgets.Select(w => w.Title).SequenceEqual(c.Widgets.Select(w => w.Title)), $"{t.Id}: عناوين العناصر لا تطابق النموذج");
        }
        Assert.True(missing.Count == 0, "نماذج بلا عقد: " + string.Join(", ", missing));
    }

    [Fact]
    public void EveryColumn_IsUsed_OrIsKey()
    {
        var contracts = new TemplateDataContracts(Folder());
        foreach (var id in contracts.Ids)
        {
            // نماذج المجلدات تسلّمها ثريد مستقلة ولا تُعدَّل هنا؛ العمود غير المستخدم فيها تُسقطه صفحة البيانات من العرض
            if (DashboardFolderTemplates.IsFolderTemplate(id)) continue;
            var c = contracts.Find(id)!;
            var usage = TemplateDataContracts.Usage(c);
            foreach (var t in c.Tables)
                foreach (var col in t.Columns)
                    Assert.True(col.Key || usage[(t.Key, col.Name)].Widgets.Count > 0 || usage[(t.Key, col.Name)].Filters.Count > 0,
                        $"{id}: العمود «{col.Name}» في {t.Key} لا يستخدمه شيء");
        }
    }

    [Fact]
    public void ColumnsOf_ReadsBracketedNames_OutsideLiterals_AndOnlyFromMentionedTables()
    {
        var c = new TemplateDataContract
        {
            Id = "x",
            Tables =
            {
                new TemplateDataTable { Key = "orders", Name = "الطلبات", Columns = { new() { Name = "القيمة", Type = "number" }, new() { Name = "الحالة" } } },
                new TemplateDataTable { Key = "targets", Name = "المستهدفات", Columns = { new() { Name = "القيمة", Type = "number" } } },
            },
            Widgets = { new TemplateDataWidget { Title = "ع", Type = "kpi", Table = "orders", Sql = "SELECT N'[الحالة]' AS label, SUM([القيمة]) AS value FROM {orders}" } },
        };
        Assert.Null(TemplateDataContracts.Validate(c, "x"));
        var cols = TemplateDataContracts.ColumnsOf(c, c.Widgets[0]);
        Assert.Equal(new[] { ("orders", "القيمة") }, cols);
        var usage = TemplateDataContracts.Usage(c);
        Assert.Empty(usage[("targets", "القيمة")].Widgets);
        Assert.Empty(usage[("orders", "الحالة")].Widgets);
    }

    [Fact]
    public void Validate_RejectsUnknownTable_AndMismatchedId()
    {
        var c = new TemplateDataContract
        {
            Id = "x",
            Tables = { new TemplateDataTable { Key = "orders", Name = "الطلبات", Columns = { new() { Name = "القيمة", Type = "number" } } } },
            Widgets = { new TemplateDataWidget { Title = "ع", Type = "kpi", Table = "orders", Sql = "SELECT 1 FROM {other}" } },
        };
        Assert.NotNull(TemplateDataContracts.Validate(c, "x"));
        c.Widgets[0].Sql = "SELECT 1 FROM {orders}";
        Assert.Null(TemplateDataContracts.Validate(c, "x"));
        Assert.NotNull(TemplateDataContracts.Validate(c, "y"));
    }
}
