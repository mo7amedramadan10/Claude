using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.Organizations;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>«بيانات اللوحة»: توجيه الاستعلام من جدول المصدر إلى نسخة اللوحة، وتحويل القيم المكتوبة إلى نوع العمود.</summary>
public class DashboardDataTests
{
    private const string S = "ent_abc";

    [Theory]
    [InlineData("SELECT SUM(Revenue) FROM ent_abc.Sales", "SELECT SUM(Revenue) FROM [ent_abc].[dd_1] AS [Sales]")]
    [InlineData("SELECT * FROM [ent_abc].[Sales] WHERE Region = 'x'", "SELECT * FROM [ent_abc].[dd_1] AS [Sales] WHERE Region = 'x'")]
    [InlineData("SELECT s.Region FROM ent_abc.Sales s GROUP BY s.Region", "SELECT s.Region FROM [ent_abc].[dd_1] s GROUP BY s.Region")]
    [InlineData("SELECT s.Region FROM ent_abc.Sales AS s", "SELECT s.Region FROM [ent_abc].[dd_1] AS s")]
    [InlineData("SELECT Sales.Region FROM Sales ORDER BY 1", "SELECT Sales.Region FROM [ent_abc].[dd_1] AS [Sales] ORDER BY 1")]
    [InlineData("SELECT (SELECT COUNT(*) FROM ent_abc.Sales) AS n", "SELECT (SELECT COUNT(*) FROM [ent_abc].[dd_1] AS [Sales]) AS n")]
    [InlineData("SELECT a.x FROM ent_abc.Other a JOIN ent_abc.Sales b ON a.id = b.id", "SELECT a.x FROM ent_abc.Other a JOIN [ent_abc].[dd_1] b ON a.id = b.id")]
    public void Retarget_PointsTableReferencesAtTheCopy(string sql, string expected) =>
        Assert.Equal(expected, DashboardDataSql.Retarget(sql, S, "Sales", "dd_1"));

    [Fact]
    public void Retarget_LeavesColumnsAndLongerNamesAlone()
    {
        // عمود اسمه كاسم الجدول، وجدول آخر يبدأ بالاسم نفسه، لا يُمسّان
        var sql = "SELECT Sales, Sales_2.x FROM ent_abc.Sales_2 WHERE Sales > 0";
        Assert.Equal(sql, DashboardDataSql.Retarget(sql, S, "Sales", "dd_1"));
        // مؤهِّل عمود بالاسم الكامل يصير الاسم المستعار
        Assert.Equal("SELECT [Sales].Amount FROM [ent_abc].[dd_1] AS [Sales]",
            DashboardDataSql.Retarget("SELECT ent_abc.Sales.Amount FROM ent_abc.Sales", S, "Sales", "dd_1"));
    }

    [Fact]
    public void Retarget_IsIdempotent_AndUntargetRestoresTheSource()
    {
        var once = DashboardDataSql.Retarget("SELECT COUNT(*) FROM ent_abc.Sales", S, "Sales", "dd_1");
        Assert.Equal(once, DashboardDataSql.Retarget(once, S, "Sales", "dd_1"));
        var back = DashboardDataSql.Untarget(once, S, "dd_1", "Sales");
        Assert.Equal("SELECT COUNT(*) FROM [ent_abc].[Sales] AS [Sales]", back);
        Assert.DoesNotContain("dd_1", back);
    }

    [Fact]
    public void Retarget_HandlesArabicTableNames() =>
        Assert.Equal("SELECT COUNT(*) FROM [ent_abc].[dd_9] AS [المبيعات]",
            DashboardDataSql.Retarget("SELECT COUNT(*) FROM [ent_abc].[المبيعات]", S, "المبيعات", "dd_9"));

    [Theory]
    [InlineData("1,250", "integer", 1250L)]
    [InlineData("١٢٥٠", "integer", 1250L)]
    [InlineData("12.5%", "number", 12.5)]
    [InlineData("٣٫٥", "number", 3.5)]
    public void TryConvert_AcceptsNumbersInCommonForms(string input, string kind, double expected)
    {
        Assert.True(DashboardDataSql.TryConvert(input, kind, out var v, out _));
        Assert.Equal(expected, Convert.ToDouble(v));
    }

    [Fact]
    public void TryConvert_RejectsWrongTypes_AndTreatsEmptyAsNull()
    {
        Assert.False(DashboardDataSql.TryConvert("abc", "number", out _, out var e1)); Assert.NotNull(e1);
        Assert.False(DashboardDataSql.TryConvert("1.5", "integer", out _, out _));
        Assert.False(DashboardDataSql.TryConvert("غدًا", "date", out _, out _));
        Assert.True(DashboardDataSql.TryConvert("  ", "number", out var empty, out _)); Assert.Null(empty);
        Assert.True(DashboardDataSql.TryConvert("31/03/2026", "date", out var d, out _)); Assert.Equal(new DateTime(2026, 3, 31), d);
        Assert.True(DashboardDataSql.TryConvert("نعم", "bool", out var b, out _)); Assert.Equal(true, b);
    }

    [Fact]
    public void Format_IsStableForComparison()
    {
        Assert.Equal("2026-03-31", DashboardDataSql.Format(new DateTime(2026, 3, 31)));
        Assert.Equal("1400", DashboardDataSql.Format(1400L));
        Assert.Equal("12.5", DashboardDataSql.Format(12.5000m));
        Assert.Null(DashboardDataSql.Format(DBNull.Value));
        // ما يكتبه المستخدم بعد التحويل يطابق المخزَّن فيُعدّ «بلا تغيير»
        DashboardDataSql.TryConvert("1,400", "integer", out var v, out _);
        Assert.Equal("1400", DashboardDataSql.Format(v));
    }

    [Fact]
    public void QueriesOf_ReadsSqlAndTables_SkippingIntegrationWidgets()
    {
        var json = """
            [{"title":"a","query":{"table":"ent_abc.Sales","sql":"SELECT 1 FROM ent_abc.Sales"}},
             {"title":"b","query":{"table":"client.T","sql":"SELECT 1","integrationId":"i1"}},
             {"title":"c"}]
            """;
        var (sqls, tables) = DashboardDataService.QueriesOf(json);
        Assert.Single(sqls); Assert.Equal(new[] { "ent_abc.Sales" }, tables);
    }

    [Fact]
    public void OrganizationPurge_CoversDashboardData() =>
        Assert.Contains(OrganizationPurge.Deletes, d => d.Table == "DashboardDataTables");

    // ---- المرحلة 2: قاعدة دمج الصف المعدَّل مع المصدر ----

    private static DashboardDataSql.RowMerge Merge(Dictionary<string, string?> orig, string?[] mine, string?[] source) =>
        DashboardDataSql.MergeRow(new[] { "Region", "Revenue", "Quantity" }, orig, new Dictionary<string, string?>(), mine, source);

    [Fact]
    public void MergeRow_UneditedCellsTakeSource_EditedCellKeepsUserValue()
    {
        var m = Merge(new() { ["Revenue"] = "100" }, new[] { "جدة", "999", "2" }, new[] { "جدة", "100", "5" });
        Assert.Equal(new[] { 2 }, m.TakeSource);                    // الكمية غير معدَّلة فتأخذ المصدر
        Assert.Equal("100", m.Original["Revenue"]);                 // التعديل باقٍ
        Assert.Empty(m.Conflicts);                                  // المصدر لم يغيّر الخلية المعدَّلة
    }

    [Fact]
    public void MergeRow_SourceChangedEditedCell_IsConflictNotOverwrite()
    {
        var m = Merge(new() { ["Revenue"] = "100" }, new[] { "جدة", "999", "2" }, new[] { "جدة", "555", "2" });
        Assert.Empty(m.TakeSource);
        Assert.Equal("555", m.Conflicts["Revenue"]);
        Assert.Equal("100", m.Original["Revenue"]);
    }

    [Fact]
    public void MergeRow_SourceCaughtUpWithEdit_EditDisappears()
    {
        var m = Merge(new() { ["Revenue"] = "100" }, new[] { "جدة", "999", "2" }, new[] { "جدة", "999", "2" });
        Assert.Empty(m.Original); Assert.Empty(m.Conflicts); Assert.Empty(m.TakeSource);
    }

    [Fact]
    public void MergeRow_NullsAndRemovedColumns()
    {
        // خلية معدَّلة أصلها فارغ والمصدر ما زال فارغًا: لا تعارض. وتعديل على عمود اختفى من المصدر يبقى.
        var m = DashboardDataSql.MergeRow(new[] { "Region" }, new Dictionary<string, string?> { ["Region"] = null, ["Old"] = "x" },
            new Dictionary<string, string?>(), new string?[] { "أبها" }, new string?[] { null });
        Assert.Empty(m.Conflicts);
        Assert.True(m.Original.ContainsKey("Region") && m.Original["Old"] == "x");
    }

    [Fact]
    public void Purge_CoversSourceOptions()
    {
        Assert.Contains(ChatToDashboard.Api.Organizations.OrganizationPurge.Deletes, d => d.Table == "DashboardDataSourceOptions");
    }
}
