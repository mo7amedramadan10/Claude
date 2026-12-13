using System.Text.Json;
using ChatToDashboard.Api.Models;
using ChatToDashboard.Api.Templates;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>محمِّل نماذج «لوحات المتابعة» المسلَّمة مجلداتٍ (Templates/Dashboards/&lt;id&gt;/dashboard.json): كل المجلدات الحقيقية
/// مقبولة، تدخل الكتالوج بصفحاتها وعناصرها، ولها عقد صفحة بيانات ومدخل معاينة يرسمه محرّك المعرض؛ والملفات المخالفة تُرفض بسببها.</summary>
public class DashboardFolderTemplateTests
{
    private static string Folder()
    {
        var dir = new DirectoryInfo(AppContext.BaseDirectory);
        while (dir is not null && !Directory.Exists(Path.Combine(dir.FullName, "ChatToDashboard.Api", "wwwroot"))) dir = dir.Parent;
        return Path.Combine(dir!.FullName, "ChatToDashboard.Api", "Templates", "Dashboards");
    }

    [Fact]
    public void RealFolders_AllAccepted_InCatalog_WithContracts()
    {
        var load = DashboardFolderTemplates.Load(Folder());
        Assert.Empty(load.Rejected);
        var folders = Directory.EnumerateDirectories(Folder()).Count(d => File.Exists(Path.Combine(d, "dashboard.json")));
        Assert.Equal(folders, load.Defs.Count);
        Assert.True(load.Defs.Count >= 14);

        var contracts = new TemplateDataContracts(Path.Combine(Folder(), "..", "Contracts"));
        foreach (var def in load.Defs)
        {
            var t = BuiltinTemplates.Dashboards.SingleOrDefault(d => d.Id == def.Id);
            Assert.NotNull(t);
            Assert.All(t!.Widgets, w => Assert.Contains(w.Type, DashboardSpec.AllowedWidgetTypes));
            Assert.Equal(def.Pages.Sum(p => p.Widgets.Count), t.Widgets.Length);
            Assert.Equal(def.Pages.Select(p => p.Name), t.Widgets.Select(w => w.Page!).Distinct());

            var c = contracts.Find(def.Id);
            Assert.NotNull(c);
            Assert.Equal(t.Widgets.Select(w => w.Title), c!.Widgets.Select(w => w.Title));
        }
    }

    [Fact]
    public void PreviewEntry_UsesGalleryWidgetShapes_AndKeepsTitlesAndPages()
    {
        var load = DashboardFolderTemplates.Load(Folder());
        var known = new HashSet<string> { "kpi", "bars", "hbars", "grouped", "stacked", "line", "area", "donut", "funnel", "ring", "scatter", "table" };
        foreach (var def in load.Defs)
        {
            var json = JsonSerializer.Serialize(DashboardFolderTemplates.PreviewEntry(def));
            using var doc = JsonDocument.Parse(json);
            var p = doc.RootElement.GetProperty("p");
            Assert.Equal(def.Pages.Count, p.GetArrayLength());
            for (var i = 0; i < def.Pages.Count; i++)
            {
                var ws = p[i].GetProperty("w");
                Assert.Equal(def.Pages[i].Widgets.Count, ws.GetArrayLength());
                foreach (var w in ws.EnumerateArray())
                {
                    Assert.Contains(w.GetProperty("t").GetString(), known);
                    Assert.False(string.IsNullOrWhiteSpace(w.GetProperty("ti").GetString()));
                }
            }
            // لا جمل SQL في المعاينة
            Assert.DoesNotContain("SELECT", json, StringComparison.OrdinalIgnoreCase);
        }
    }

    [Fact]
    public void PreviewWidget_MapsSamples()
    {
        static FolderDashboardWidget W(string type, string sample, string? look = null) => new()
        {
            Title = "ع", Type = type, Span = 6,
            Sample = JsonDocument.Parse(sample).RootElement.Clone(),
            Look = look is null ? null : JsonDocument.Parse(look).RootElement.Clone(),
        };
        var kpi = DashboardFolderTemplates.PreviewWidget(W("kpi", """{"value":"48.6","unit":"مليون"}"""));
        Assert.Equal("kpi", kpi["t"]); Assert.Equal("48.6", kpi["v"]); Assert.Equal("مليون", kpi["u"]);

        var h = DashboardFolderTemplates.PreviewWidget(W("bar", """{"x":["أ","ب"],"series":[[3,5]]}""", """{"orientation":"horizontal"}"""));
        Assert.Equal("hbars", h["t"]); Assert.Equal(new List<double> { 3, 5 }, h["vals"]);

        var g = new FolderDashboardWidget { Title = "ع", Type = "bar", Series = new() { new() { Key = "a", Label = "المخطط" }, new() { Key = "b", Label = "الفعلي" } },
            Sample = JsonDocument.Parse("""{"x":["أ"],"series":[[3],[9]]}""").RootElement.Clone() };
        var gp = DashboardFolderTemplates.PreviewWidget(g);
        Assert.Equal("grouped", gp["t"]); Assert.Equal(9d, gp["b"]);

        var t = DashboardFolderTemplates.PreviewWidget(W("table", """{"columns":[["القسم","text"],["القيمة","number"]],"rows":[["ع",12000]]}"""));
        Assert.Equal("table", t["t"]);
        Assert.Equal("12,000", ((List<List<string>>)t["vals"]!)[0][1]);

        var pie = DashboardFolderTemplates.PreviewWidget(W("pie", """{"x":["أ","ب"],"values":[10,30]}"""));
        Assert.Equal("donut", pie["t"]); Assert.Equal("40", pie["tot"]);
    }

    [Fact]
    public void Invalid_Folders_Rejected_WithReason()
    {
        var root = Path.Combine(Path.GetTempPath(), "dft-" + Guid.NewGuid().ToString("N"));
        try
        {
            var good = File.ReadAllText(Path.Combine(Folder(), "db-email-engagement", "dashboard.json"));
            void Put(string folder, string json) { Directory.CreateDirectory(Path.Combine(root, folder)); File.WriteAllText(Path.Combine(root, folder, "dashboard.json"), json); }
            Put("db-email-engagement", good);
            Put("db-wrong-name", good);                                                       // المعرّف لا يساوي اسم المجلد
            Put("db-bad-cat", good.Replace("\"db-email-engagement\"", "\"db-bad-cat\"").Replace("\"marketing\"", "\"xx\""));
            Put("db-bad-type", good.Replace("\"db-email-engagement\"", "\"db-bad-type\"").Replace("\"type\": \"pie\"", "\"type\": \"donut\""));
            Put("db-bad-json", "{");
            Directory.CreateDirectory(Path.Combine(root, "no-file"));                         // مجلد بلا ملف يُتجاهل

            var load = DashboardFolderTemplates.Load(root);
            Assert.Single(load.Defs);
            Assert.Equal(4, load.Rejected.Count);
            Assert.Contains(load.Rejected, r => r.StartsWith("db-wrong-name") && r.Contains("اسم المجلد"));
            Assert.Contains(load.Rejected, r => r.StartsWith("db-bad-cat") && r.Contains("تصنيف"));
            Assert.Contains(load.Rejected, r => r.StartsWith("db-bad-type") && r.Contains("donut"));
            Assert.Contains(load.Rejected, r => r.StartsWith("db-bad-json"));
        }
        finally { try { Directory.Delete(root, true); } catch { } }
    }
}
