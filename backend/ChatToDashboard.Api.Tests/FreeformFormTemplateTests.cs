using ChatToDashboard.Api.Freeform;
using System.Text.RegularExpressions;

namespace ChatToDashboard.Api.Tests;

/// <summary>نماذج الإدخال الجاهزة (fm-*): نوع «تصميم» في تصنيف «النماذج والاستمارات»، تحفظ الإرسال في المنصة لا خارجها.</summary>
public class FreeformFormTemplateTests
{
    private static string WebRoot()
    {
        var d = new DirectoryInfo(AppContext.BaseDirectory);
        while (d is not null && !Directory.Exists(Path.Combine(d.FullName, "ChatToDashboard.Api", "wwwroot"))) d = d.Parent;
        return Path.Combine(d!.FullName, "ChatToDashboard.Api", "wwwroot");
    }

    [Fact]
    public void FormTemplates_SaveThroughJeem_Bilingual_NoExternalSubmit()
    {
        var root = WebRoot();
        var forms = FreeformFolderTemplates.Load(root).Templates.Where(t => t.Key.StartsWith("fm-")).ToList();
        Assert.True(forms.Count >= 82, $"عدد نماذج الإدخال {forms.Count}");
        Assert.True(File.Exists(Path.Combine(root, "js", "jeem-forms.js")));
        foreach (var t in forms)
        {
            Assert.Equal("design", t.Kind);
            Assert.Equal("forms", t.Category);
            Assert.True(t.HasEn, t.Key);
            foreach (var page in new[] { t.Page!, t.PageEn! })
            {
                var html = File.ReadAllText(Path.Combine(root, page));
                Assert.DoesNotContain("staticforms", html, StringComparison.OrdinalIgnoreCase);
                Assert.DoesNotContain("YOUR_API_KEY", html);
                Assert.DoesNotMatch(new Regex(@"<form[^>]*\baction="), html);
                var col = Regex.Match(html, "<form[^>]*data-jeem-form=\"([^\"]+)\"");
                Assert.True(col.Success, page);
                Assert.Matches(new Regex(@"^[\p{L}\p{N}_.-]{1,60}$"), col.Groups[1].Value); // قيد اسم المجموعة في jeem.records
                var bridge = html.IndexOf("/js/jeem-page.js", StringComparison.Ordinal);
                var kit = html.IndexOf("/js/jeem-forms.js", StringComparison.Ordinal);
                Assert.True(bridge > 0 && kit > bridge, page);
            }
            Assert.Contains("dir=\"rtl\"", File.ReadAllText(Path.Combine(root, t.Page!)));
        }
    }
}
