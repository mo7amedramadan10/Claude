using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.Templates;
using Xunit;

namespace ChatToDashboard.Api.Tests;

public class ContractMatcherTests
{
    private static TemplateDataTable Table() => new()
    {
        Key = "deals", Name = "الصفقات",
        Columns =
        {
            new TemplateDataColumn { Name = "المنطقة", Type = "text", Concept = "region" },
            new TemplateDataColumn { Name = "قيمة الصفقة", Type = "number", Concept = "deal_value" },
            new TemplateDataColumn { Name = "تاريخ الإغلاق", Type = "date" },
            new TemplateDataColumn { Name = "سبب الخسارة", Type = "text", Concept = "loss_reason" },
        },
    };

    [Fact]
    public void MapColumns_ByNameThenConcept_RespectsTypes_AndUsesEachSourceColumnOnce()
    {
        var src = new ContractSourceTable("ent_x.Sales", "مبيعات.csv", new[]
        {
            new ContractSourceColumn("Region", "text", "region"),
            new ContractSourceColumn("Amount", "text", "deal_value"),   // نص لا يصلح لعمود رقمي
            new ContractSourceColumn("Value", "number", "deal_value"),
            new ContractSourceColumn("تاريخ الإغلاق", "date", null),
        });
        var (m, n) = ContractMatcher.MapColumns(Table(), src);
        Assert.Equal("Region", m["المنطقة"]);
        Assert.Equal("Value", m["قيمة الصفقة"]);
        Assert.Equal("تاريخ الإغلاق", m["تاريخ الإغلاق"]);
        Assert.Null(m["سبب الخسارة"]);
        Assert.Equal(3, n);
        Assert.Equal(4, m.Count);
    }

    [Fact]
    public void Suggest_PicksTableWithMostMatches_OrNone()
    {
        var weak = new ContractSourceTable("ent_x.A", "a", new[] { new ContractSourceColumn("Region", "text", "region") });
        var strong = new ContractSourceTable("ent_x.B", "b", new[]
        {
            new ContractSourceColumn("المنطقة", "text", null), new ContractSourceColumn("Value", "number", "deal_value"),
        });
        Assert.Equal("ent_x.B", ContractMatcher.Suggest(Table(), new[] { weak, strong }).SourceTable);
        var none = ContractMatcher.Suggest(Table(), new[] { new ContractSourceTable("ent_x.C", "c", new[] { new ContractSourceColumn("zzz", "text", null) }) });
        Assert.Null(none.SourceTable);
        Assert.Equal(0, none.Matched);
        // عمود واحد مشترك لا يكفي لاقتراح جدول من أربعة أعمدة.
        Assert.Null(ContractMatcher.Suggest(Table(), new[] { weak }).SourceTable);
        Assert.Equal(2, ContractMatcher.MinMatches(3));
        Assert.Equal(1, ContractMatcher.MinMatches(1));
        Assert.Equal(4, ContractMatcher.MinMatches(12));
    }

    [Fact]
    public void ReadExpr_ConvertsSafely()
    {
        Assert.Equal("TRY_CONVERT(FLOAT, s.[x])", ContractMatcher.ReadExpr("number", "s.[x]"));
        Assert.Equal("TRY_CONVERT(DATE, s.[x])", ContractMatcher.ReadExpr("date", "s.[x]"));
        Assert.Contains("NVARCHAR", ContractMatcher.ReadExpr("text", "s.[x]"));
        Assert.True(ContractMatcher.Compatible("date", "text"));
        Assert.False(ContractMatcher.Compatible("number", "text"));
    }
}
