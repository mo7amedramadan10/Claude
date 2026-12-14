using System.Text.Json;
using ChatToDashboard.Api.DashboardData;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>جدول صفحة بيانات النموذج من أكثر من ملف: المصادر بالترتيب، وتوفّر العمود من أي مصدر، وأسماء المصادر.</summary>
public class ContractMultiSourceTests
{
    private static DashboardContractTable Link() => new()
    {
        SourceTable = "ent_x.repo_a", SourceName = "طلبات 2025", Rows = 110,
        MappingJson = JsonSerializer.Serialize(new Dictionary<string, string?> { ["قيمة الطلب"] = "القيمة", ["المنطقة"] = null }),
        ExtraSourcesJson = JsonSerializer.Serialize(new[] { new ContractTableSource("ent_x.repo_b", "طلبات 2026",
            new Dictionary<string, string?> { ["قيمة الطلب"] = "Amount", ["المنطقة"] = "Region" }, 60) }),
    };

    [Fact]
    public void Sources_PrimaryFirst_WithRowsSplit()
    {
        var s = Link().Sources();
        Assert.Equal(2, s.Count);
        Assert.Equal("ent_x.repo_a", s[0].Table);
        Assert.Equal(50, s[0].Rows);
        Assert.Equal(60, s[1].Rows);
        Assert.Equal("طلبات 2025، طلبات 2026", Link().SourceNames);
    }

    [Fact]
    public void HasColumn_FromAnySource()
    {
        var l = Link();
        Assert.True(l.HasColumn("المنطقة")); // من المصدر الثاني وحده
        Assert.True(l.HasColumn("قيمة الطلب"));
        Assert.False(l.HasColumn("المنتج"));
        l.Mode = DashboardContractTable.ManualMode;
        Assert.True(l.HasColumn("المنتج"));
        Assert.Empty(l.Sources());
    }
}
