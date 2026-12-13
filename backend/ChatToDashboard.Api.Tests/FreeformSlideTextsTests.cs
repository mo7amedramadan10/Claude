using System.Text.Json.Nodes;
using ChatToDashboard.Api.Freeform;
using Xunit;

namespace ChatToDashboard.Api.Tests;

public class FreeformSlideTextsTests
{
    private static readonly List<SlideTextData> Data = new()
    {
        new("الميزانية الفعلية", (JsonArray)JsonNode.Parse("""[{"label":"الميزانية الفعلية","value":15912345.5}]""")!),
        new("نسبة التسليم في الموعد", (JsonArray)JsonNode.Parse("""[{"label":"النسبة","value":0.378}]""")!),
        new("المشاريع حسب الحالة", (JsonArray)JsonNode.Parse("""[{"label":"مكتمل","value":"42"},{"label":"متأخر","value":17}]""")!),
    };
    private static readonly List<SlideTextSlot> Slots = new()
    {
        new("s1", 2, "title", "عنوان الشريحة", 30),
        new("s2", 2, "body", "أدرج عبارتك هنا لوصف المحتوى", 30),
        new("s3", 3, "label", "اسم الشركة", 12),
    };

    [Fact]
    public void Numbers_MustComeFromData_WithRoundingAndUnits()
    {
        var nums = FreeformSlideTexts.NumbersOf(Data);
        Assert.True(FreeformSlideTexts.NumbersGrounded("الإنفاق الفعلي 15.9 مليون ريال", nums));
        Assert.True(FreeformSlideTexts.NumbersGrounded("التسليم في الموعد ٣٨٪ فقط", nums));
        Assert.True(FreeformSlideTexts.NumbersGrounded("42 مشروعًا مكتملًا و17 متأخرًا", nums));
        Assert.True(FreeformSlideTexts.NumbersGrounded("أبرز 3 نتائج", nums));
        Assert.False(FreeformSlideTexts.NumbersGrounded("نمو 250٪ في الإيرادات", nums));
        Assert.False(FreeformSlideTexts.NumbersGrounded("الميزانية 22 مليون", nums));
    }

    [Fact]
    public void Parse_KeepsKnownSlots_FitsLength_RejectsInventedNumbers_AllowsEmpty()
    {
        var json = (JsonObject)JsonNode.Parse("""
            {"texts": {"s1": "<b>الإنفاق</b> الفعلي يتجاوز الخطة بوضوح شديد جدًا في كل المشاريع",
                       "s2": "نمو 250٪ في عدد المشاريع",
                       "s3": "",
                       "zz": "خانة غير معروفة"}}
            """)!;
        var r = FreeformSlideTexts.Parse(json, Slots, FreeformSlideTexts.NumbersOf(Data), out var rejected);
        Assert.Equal(new[] { "s2" }, rejected);
        Assert.False(r.ContainsKey("zz"));
        Assert.Equal("", r["s3"]);
        Assert.DoesNotContain("<b>", r["s1"]);
        Assert.True(r["s1"].Length <= 31);
        Assert.EndsWith("…", r["s1"]);
        Assert.DoesNotContain("  ", r["s1"]);
    }

    [Fact]
    public void Fit_CutsAtWordBoundary()
    {
        Assert.Equal("قصير", FreeformSlideTexts.Fit("قصير", 20));
        var t = FreeformSlideTexts.Fit("هذه جملة طويلة تتجاوز الحد المسموح به", 16);
        Assert.Equal("هذه جملة طويلة…", t);
    }

    [Fact]
    public void Message_HasSlidesDataAndSlots_NoSql()
    {
        var slides = new List<SlideTextSlide> { new(1, "cover", "تحليلات", null), new(2, "chart", "المشاريع", new() { "المشاريع حسب الحالة" }) };
        var msg = FreeformSlideTexts.BuildMessage("تحليلات المشاريع", "en", slides, Slots, Data);
        Assert.Contains("الإنجليزية", msg);
        Assert.Contains("شريحة 2 (رسوم)", msg);
        Assert.Contains("«المشاريع حسب الحالة»", msg);
        Assert.Contains("15912345.5", msg);
        Assert.Contains("\"id\":\"s2\"", msg);
        Assert.DoesNotContain("SELECT", msg);
        Assert.Contains("\"texts\"", FreeformSlideTexts.SystemPrompt);
    }
}
