using System.Text.Json;
using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.Templates;
using Xunit;

namespace ChatToDashboard.Api.Tests;

public class ContractApplyTests
{
    private static TemplateDataContract Contract() => new()
    {
        Id = "t",
        Tables =
        {
            new TemplateDataTable { Key = "orders", Name = "الطلبات", Columns =
            {
                new TemplateDataColumn { Name = "المنطقة", Type = "text" },
                new TemplateDataColumn { Name = "قيمة الطلب", Type = "number" },
            } },
            new TemplateDataTable { Key = "targets", Name = "المستهدفات", Columns = { new TemplateDataColumn { Name = "المستهدف", Type = "number" } } },
        },
        Widgets =
        {
            new TemplateDataWidget { Title = "الإجمالي", Type = "kpi", Table = "orders", Sql = "SELECT N'الإجمالي' AS label, SUM([قيمة الطلب]) AS value FROM {orders}" },
            new TemplateDataWidget { Title = "التحقيق", Type = "kpi", Table = "orders",
                Sql = "SELECT SUM(o.[قيمة الطلب]) / NULLIF((SELECT SUM([المستهدف]) FROM {targets}), 0) AS value FROM {orders} o" },
        },
    };

    private static DashboardContractTable Link(string key, string? source, params (string Col, string? Src)[] map) => new()
    {
        TableKey = key, SourceTable = source,
        MappingJson = JsonSerializer.Serialize(map.ToDictionary(m => m.Col, m => m.Src)),
    };

    [Fact]
    public void Bind_ReplacesPlaceholders_OutsideStringLiterals()
    {
        var q = new Dictionary<string, string> { ["orders"] = "[ent_a].[dct_1]", ["targets"] = "[ent_a].[dct_2]" };
        var sql = "SELECT N'{orders}' AS l, x FROM {orders} o JOIN {targets} t ON 1=1 WHERE y = '{x}' AND z = '{targets}'";
        Assert.Equal("SELECT N'{orders}' AS l, x FROM [ent_a].[dct_1] o JOIN [ent_a].[dct_2] t ON 1=1 WHERE y = '{x}' AND z = '{targets}'",
            DashboardContractService.Bind(sql, q));
    }

    [Fact]
    public void PendingReason_NamesUnlinkedTable_ThenUnmappedColumn_ElseNull()
    {
        var c = Contract();
        var orders = Link("orders", "ent_a.sales", ("المنطقة", "Region"), ("قيمة الطلب", "Revenue"));
        var links = new Dictionary<string, DashboardContractTable> { ["orders"] = orders };
        Assert.Null(DashboardContractService.PendingReason(c, c.Widgets[0], links));
        Assert.Contains("المستهدفات", DashboardContractService.PendingReason(c, c.Widgets[1], links));

        links["targets"] = Link("targets", null, ("المستهدف", null));
        Assert.Contains("غير موجودة في مصادرك", DashboardContractService.PendingReason(c, c.Widgets[1], links));

        links["orders"] = Link("orders", "ent_a.sales", ("المنطقة", "Region"), ("قيمة الطلب", null));
        var reason = DashboardContractService.PendingReason(c, c.Widgets[0], links);
        Assert.Contains("قيمة الطلب", reason);
        Assert.Contains("غير موجود في مصدر", reason);
    }

    [Fact]
    public void PendingReason_ManualTable_AllColumnsAvailable_ButEmptyIsPending()
    {
        var c = Contract();
        var orders = new DashboardContractTable { TableKey = "orders", Mode = DashboardContractTable.ManualMode, Rows = 0, MappingJson = "{}" };
        var links = new Dictionary<string, DashboardContractTable> { ["orders"] = orders };
        Assert.Contains("غير موجودة في مصادرك", DashboardContractService.PendingReason(c, c.Widgets[0], links));
        orders.Rows = 3;
        Assert.Null(DashboardContractService.PendingReason(c, c.Widgets[0], links));
        Assert.True(orders.IsReady);
    }

    [Fact]
    public void ConvertRow_TypesValues_AndReportsFirstBadValue()
    {
        var t = Contract().Tables[0];
        var row = DashboardContractStore.ConvertRow(t, new Dictionary<string, string?> { ["المنطقة"] = "الرياض", ["قيمة الطلب"] = "١٬٥٠٠" }, out var err);
        Assert.Null(err);
        Assert.Equal("الرياض", row["المنطقة"]);
        Assert.Equal(1500d, row["قيمة الطلب"]);
        DashboardContractStore.ConvertRow(t, new Dictionary<string, string?> { ["قيمة الطلب"] = "abc" }, out err);
        Assert.Contains("قيمة الطلب", err);
        var empty = DashboardContractStore.ConvertRow(t, new Dictionary<string, string?> { ["قيمة الطلب"] = "" }, out err);
        Assert.Null(err);
        Assert.Null(empty["قيمة الطلب"]);
    }
}
