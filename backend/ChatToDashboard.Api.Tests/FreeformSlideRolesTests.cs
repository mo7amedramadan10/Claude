using ChatToDashboard.Api.Freeform;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>صلاحية نماذج الشرائح لتحويل لوحة: ملف التصنيف الحقيقي يغطي كل نموذج شرائح، وقراءته لا تثق بالمدخل.</summary>
public class FreeformSlideRolesTests
{
    private static string WebRoot()
    {
        var dir = new DirectoryInfo(AppContext.BaseDirectory);
        while (dir is not null && !Directory.Exists(Path.Combine(dir.FullName, "ChatToDashboard.Api", "wwwroot"))) dir = dir.Parent;
        Assert.NotNull(dir);
        return Path.Combine(dir!.FullName, "ChatToDashboard.Api", "wwwroot");
    }

    [Fact]
    public void RealFile_CoversEverySlideTemplate_WithMatchingSlideCount()
    {
        var root = WebRoot();
        Assert.True(FreeformSlideRoles.Load(root) > 0, "slide-roles.json مفقود — شغّل tools/slide-roles/classify.js");
        var folder = FreeformFolderTemplates.Load(root).Templates.Where(t => t.Kind == "slides").ToList();
        Assert.NotEmpty(folder);
        foreach (var t in folder)
        {
            var fit = FreeformSlideRoles.Fit(t.Key);
            Assert.True(fit is not null, $"«{t.Key}» غير مصنَّف — أعد تشغيل tools/slide-roles/classify.js بعد إضافة النماذج");
            Assert.Equal(t.Sections.Count, FreeformSlideRoles.Slides(t.Key).Count);
            Assert.Contains(fit!.Level, FreeformSlideRoles.Levels);
        }
        // نموذج ثقة: شرائح رسومه الأصلية مكتشفة، ونموذج قمع ثابت غير مناسب
        Assert.Equal("good", FreeformSlideRoles.Fit("sl-thiqah-corporate")!.Level);
        Assert.True(FreeformSlideRoles.Fit("sl-thiqah-corporate")!.ChartSlides >= 8);
        Assert.Equal("none", FreeformSlideRoles.Fit("sl-4-stage-inverted-funnel")!.Level);
    }

    [Fact]
    public void Use_IgnoresUnknownLevels_AndDashFitOnlyForSlidePages()
    {
        try
        {
            var n = FreeformSlideRoles.Use("""
            {"templates":{
              "a":{"slides":[{"role":"cover","charts":0,"kpis":0,"tables":0,"title":"x"}],"fit":{"level":"good","reason":"r","chartSlides":2,"chartSlots":3,"kpiSlides":1,"tableSlides":0,"slides":1}},
              "b":{"slides":[],"fit":{"level":"excellent","reason":"r","chartSlides":0,"chartSlots":0,"kpiSlides":0,"tableSlides":0,"slides":0}},
              "c":{"slides":[]}}}
            """);
            Assert.Equal(1, n);
            Assert.Equal("good", FreeformSlideRoles.Fit("a")!.Level);
            Assert.Null(FreeformSlideRoles.Fit("b"));
            Assert.Null(FreeformSlideRoles.Fit("c"));
            Assert.Single(FreeformSlideRoles.Slides("a"));
            Assert.NotNull(new FreeformTemplate { Key = "a", Kind = "slides", Page = "x.html" }.DashFit);
            Assert.Null(new FreeformTemplate { Key = "a", Kind = "doc", Page = "x.html" }.DashFit);
            Assert.Null(new FreeformTemplate { Key = "a", Kind = "slides" }.DashFit);
        }
        finally { FreeformSlideRoles.Load(WebRoot()); }
    }
}
