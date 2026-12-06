using ChatToDashboard.Api.Data;
using ChatToDashboard.Api.Organizations;
using Xunit;

namespace ChatToDashboard.Api.Tests;

public class OrganizationPurgeTests
{
    private static IReadOnlySet<string> Cols(params string[] c) => new HashSet<string>(c, StringComparer.OrdinalIgnoreCase);

    [Fact]
    public void Plan_CoversEveryEntityTable_AndEndsWithAccountsThenOrganization()
    {
        var tables = OrganizationPurge.Deletes.Select(d => d.Table).ToHashSet(StringComparer.OrdinalIgnoreCase);
        // كل جدول يحمل عمود كيان في قائمة الترحيل الصريحة يجب أن يكون في خطة الحذف
        foreach (var t in DataStore.EntityColumnTables) Assert.Contains(t, tables);
        foreach (var t in new[] { "AppUsers", "Entities", "EntityTypes", "OrgSystems", "Presentations", "SharedDashboard", "EmailSchedules", "ApiTokens", "FreeformRecords" })
            Assert.Contains(t, tables);
        // جداول المنصّة المشتركة لا تُمس
        foreach (var t in new[] { "LlmSettings", "LlmCredentials", "ConceptPriors", "SchemaAliasEntries", "PromptTemplateOverrides", "StartupMarkers" })
            Assert.DoesNotContain(t, tables);

        var order = OrganizationPurge.Deletes.Select(d => d.Table).ToList();
        Assert.Equal("Organizations", order[^1]);
        Assert.Equal("AppUsers", order[^2]);
        Assert.True(order.IndexOf("FreeformVersions") < order.IndexOf("FreeformDesigns"));
        Assert.True(order.IndexOf("repo_FilePermissions") < order.IndexOf("repo_Files"));
        Assert.Equal(order.Count, order.Distinct().Count());

        // كل مجموعة معرّفات لا تعتمد إلا على ما قبلها
        var seen = new HashSet<string>();
        foreach (var set in OrganizationPurge.Sets)
        {
            foreach (var a in set.Alts)
                foreach (System.Text.RegularExpressions.Match m in System.Text.RegularExpressions.Regex.Matches(a.Predicate, @"#(\w+)"))
                    Assert.Contains(m.Groups[1].Value, seen);
            seen.Add(set.Name);
        }
        foreach (var d in OrganizationPurge.Deletes)
            foreach (var a in d.Alts)
                foreach (System.Text.RegularExpressions.Match m in System.Text.RegularExpressions.Regex.Matches(a.Predicate, @"#(\w+)"))
                    Assert.Contains(m.Groups[1].Value, seen);
    }

    [Fact]
    public void BuildSql_SkipsMissingTablesAndColumns_AndNeverDeletesWithoutCondition()
    {
        var schema = new Dictionary<string, IReadOnlySet<string>>(StringComparer.OrdinalIgnoreCase)
        {
            ["Organizations"] = Cols("Id", "Name"),
            ["AppUsers"] = Cols("Id", "OrganizationId"),
            ["Entities"] = Cols("Id", "OrganizationId"),
            ["repo_Files"] = Cols("Id", "EntityId"),             // بلا CreatedByUserId
            ["DashboardRoles"] = Cols("Something"),               // بلا أي عمود معروف
        };
        var sql = OrganizationPurge.BuildSql(schema);

        Assert.Contains("INSERT INTO #f (Id) SELECT DISTINCT CAST([Id] AS NVARCHAR(200)) FROM [dbo].[repo_Files] WHERE [Id] IS NOT NULL AND ([EntityId] IN (SELECT Id FROM #e));", sql);
        Assert.DoesNotContain("CreatedByUserId", sql);
        Assert.DoesNotContain("DashboardRoles", sql);
        Assert.DoesNotContain("FreeformDesigns]", sql);            // الجدول غير موجود
        Assert.Contains("CREATE TABLE #d ", sql);                  // لكن جدوله المؤقت يُنشأ فارغًا
        Assert.Contains("DELETE FROM [dbo].[Organizations] WHERE [Id] = @org;", sql);
        foreach (var line in sql.Split('\n').Where(l => l.StartsWith("DELETE")))
            Assert.Contains(" WHERE ", line);
        Assert.Null(OrganizationPurge.Where(new[] { new OrganizationPurge.Alt("X", "[X] = 1") }, Cols("Y")));
    }
}
