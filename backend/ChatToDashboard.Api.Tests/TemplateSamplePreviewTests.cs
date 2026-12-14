using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.Templates;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>أرقام المعاينة = أرقام «ابنِ بأرقام توضيحية»: مقابلة العناوين المكررة بالترتيب، واسم الجدول المؤقت.</summary>
public class TemplateSamplePreviewTests
{
    private static TemplateDataContract Contract() => new()
    {
        Id = "t",
        Widgets =
        {
            new TemplateDataWidget { Title = "أوامر البيع", Type = "kpi", Sql = "A" },
            new TemplateDataWidget { Title = "الإيراد", Type = "line", Sql = "B" },
            new TemplateDataWidget { Title = "أوامر البيع", Type = "table", Sql = "C" },
        },
    };

    [Fact]
    public void DuplicateTitles_MatchByOccurrence()
    {
        var c = Contract();
        Assert.Equal("A", DashboardContractService.MatchWidget(c, "أوامر البيع", 0)!.Sql);
        Assert.Equal("C", DashboardContractService.MatchWidget(c, "أوامر البيع", 1)!.Sql);
        Assert.Equal("C", DashboardContractService.MatchWidget(c, "أوامر البيع", 5)!.Sql); // ما زاد يأخذ آخر ظهور
        Assert.Equal("B", DashboardContractService.MatchWidget(c, "الإيراد", 0)!.Sql);
        Assert.Null(DashboardContractService.MatchWidget(c, "غير موجود", 0));
    }

    [Fact]
    public void TempName_IsTemporaryAndBindsIntoSql()
    {
        Assert.Equal("[#s_orders]", TemplateSamplePreviewService.TempName("orders"));
        var sql = DashboardContractService.Bind("SELECT COUNT(*) AS value FROM {orders} WHERE x = N'{orders}'",
            new Dictionary<string, string> { ["orders"] = TemplateSamplePreviewService.TempName("orders") });
        Assert.Equal("SELECT COUNT(*) AS value FROM [#s_orders] WHERE x = N'{orders}'", sql);
    }
}
