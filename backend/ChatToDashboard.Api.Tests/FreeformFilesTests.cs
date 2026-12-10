using ChatToDashboard.Api.Freeform;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>ملفات الصفحات (jeem.files): أسماء الملفات المرفوضة والمنظَّفة، والملكية للمسجَّل والزائر المجهول، وتعليم الموديل بالواجهة.</summary>
public class FreeformFilesTests
{
    [Theory]
    [InlineData("تقرير المالية.xlsx", true)]
    [InlineData("صورة.PNG", true)]
    [InlineData("setup.exe", false)]
    [InlineData("run.PS1", false)]
    [InlineData("x.bat", false)]
    [InlineData("", false)]
    public void ValidateName_BlocksExecutables(string name, bool ok) =>
        Assert.Equal(ok, FreeformFileStore.ValidateName(name) is null);

    [Fact]
    public void CleanName_DropsPathsAndControlChars()
    {
        Assert.Equal("a.txt", FreeformFileStore.CleanName("..\\..\\windows\\a.txt"));
        Assert.Equal("ملف.pdf", FreeformFileStore.CleanName("/etc/ملف\u0001.pdf"));
        Assert.Equal("ملف", FreeformFileStore.CleanName("  "));
    }

    [Fact]
    public void Owns_MatchesUserOrAnonymousUploader()
    {
        var member = new FreeformRecordAccess.Viewer("u1", "o1", null, false, false);
        var anon = new FreeformRecordAccess.Viewer(null, null, "0123456789abcdef0123456789abcdef", false, false);
        Assert.True(FreeformRecordAccess.Owns(member, "U1", null));
        Assert.False(FreeformRecordAccess.Owns(member, "u2", null));
        Assert.True(FreeformRecordAccess.Owns(anon, null, "0123456789abcdef0123456789abcdef"));
        Assert.False(FreeformRecordAccess.Owns(anon, "u1", "0123456789abcdef0123456789abcdef"));
    }

    [Fact]
    public void SystemPrompt_TeachesFilesAndAsyncStore()
    {
        var src = File.ReadAllText(Path.Combine(AppContext.BaseDirectory, "..", "..", "..", "..", "ChatToDashboard.Api", "Freeform", "FreeformBuilder.cs"));
        Assert.Contains("jeem.files(", src);
        Assert.Contains("await jeem.store.get", src);
    }
}
