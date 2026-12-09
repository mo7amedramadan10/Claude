using ChatToDashboard.Api.Models;
using ChatToDashboard.Api.Templates;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>نموذج «تحليلات إدارة المشاريع»: في الكتالوج بصفحاته الثلاث، العناوين فريدة داخل كل صفحة (المؤشرات تتكرر بين
/// الصفحات بالجملة نفسها)، صفحة بياناته بجدولين (المهام والتكاليف)، ومدخل المعاينة بالعناوين والصفحات نفسها.</summary>
public class ProjectAnalyticsTemplateTests
{
    private static string ApiRoot()
    {
        var dir = new DirectoryInfo(AppContext.BaseDirectory);
        while (dir is not null && !Directory.Exists(Path.Combine(dir.FullName, "ChatToDashboard.Api", "wwwroot"))) dir = dir.Parent;
        return Path.Combine(dir!.FullName, "ChatToDashboard.Api");
    }

    [Fact]
    public void InCatalog_WithContract_AndMatchingGalleryEntry()
    {
        var t = BuiltinTemplates.Dashboards.Single(d => d.Id == "pl-project-management-analytics");
        Assert.Equal("projects", t.Category);
        Assert.Equal(3, t.Widgets.Select(w => w.Page).Distinct().Count());
        Assert.All(t.Widgets, w => Assert.Contains(w.Type, DashboardSpec.AllowedWidgetTypes));
        Assert.All(t.Widgets.GroupBy(w => w.Page), g => Assert.Equal(g.Count(), g.Select(w => w.Title).Distinct().Count()));

        var contracts = new TemplateDataContracts(Path.Combine(ApiRoot(), "Templates", "Contracts"));
        var c = contracts.Find(t.Id);
        Assert.NotNull(c);
        // جدولان مربوطان برقم المهمة: المهام (إدارة المشاريع) والتكاليف (المالية).
        Assert.Equal(new[] { "tasks", "costs" }, c!.Tables.Select(x => x.Key));
        Assert.All(c.Tables, x => Assert.Contains(x.Columns, col => col.Name == "رقم المهمة" && col.Key));
        // العنوان المكرر بين الصفحات له الجملة نفسها في العقد.
        Assert.All(c.Widgets.GroupBy(w => w.Title), g => Assert.Single(g.Select(w => w.Sql).Distinct()));
        Assert.Contains(c.Filters, f => f.Column == "مستوى خبرة الموظف");

        var lib = File.ReadAllText(Path.Combine(ApiRoot(), "wwwroot", "js", "dash-library.js"));
        Assert.Contains("\"id\":\"pl-project-management-analytics\"", lib);
        Assert.All(t.Widgets, w => Assert.Contains($"\"ti\":\"{w.Title}\"", lib));
        Assert.All(t.Widgets.Select(w => w.Page!).Distinct(), p => Assert.Contains($"\"n\":\"{p}\"", lib));
    }
}
