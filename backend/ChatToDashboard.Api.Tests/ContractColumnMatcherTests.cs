using System.Text.Json.Nodes;
using ChatToDashboard.Api.Build;
using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.Templates;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>ربط أعمدة صفحة البيانات بالموديل: الرد يُتحقَّق منه قبل الثقة به، والطلب يحمل قيم الأعمدة لا أسماءها فقط.</summary>
public class ContractColumnMatcherTests
{
    private static TemplateDataTable Opps() => new()
    {
        Key = "opportunities", Name = "الفرص",
        Columns =
        {
            new() { Name = "مدير الحساب", Type = "text", Concept = "owner" },
            new() { Name = "الجهة المالكة", Type = "text", Concept = "department" },
            new() { Name = "نوع القطاع", Type = "text", Values = new() { "عام", "خاص" } },
            new() { Name = "قيمة الفرصة", Type = "number", Concept = "revenue" },
        },
    };

    private static ContractSourceTable File() => new("ent_x.opps", "Opportunities", new ContractSourceColumn[]
    {
        new("AM", "text", null), new("Owner", "text", "owner"), new("Private or Public", "text", null), new("Value", "number", "revenue"),
    });

    [Fact]
    public void Parse_AcceptsValidAnswer_AndRejectsUnknownOrWrongType()
    {
        var json = JsonNode.Parse("""
            {"file":"ent_x.opps","columns":{"مدير الحساب":"AM","الجهة المالكة":"Owner","نوع القطاع":"Private or Public",
             "قيمة الفرصة":"Owner","غير موجود":"Value"}}
            """) as JsonObject;
        var s = ContractColumnMatcher.Parse(json, Opps(), new[] { File() })!;
        Assert.Equal("ent_x.opps", s.SourceTable);
        Assert.Equal("Owner", s.Mapping["الجهة المالكة"]);
        Assert.Equal("AM", s.Mapping["مدير الحساب"]);
        // عمود نصي (وسبق استخدامه) لا يُقبل لعمود رقمي.
        Assert.Null(s.Mapping["قيمة الفرصة"]);
        Assert.Equal(3, s.Matched);
        Assert.DoesNotContain("غير موجود", s.Mapping.Keys);
    }

    [Fact]
    public void Parse_SameSourceColumnTwice_KeepsFirst()
    {
        var json = JsonNode.Parse("""{"file":"ent_x.opps","columns":{"مدير الحساب":"Owner","الجهة المالكة":"owner","نوع القطاع":"Private or Public"}}""") as JsonObject;
        var s = ContractColumnMatcher.Parse(json, Opps(), new[] { File() })!;
        Assert.Equal("Owner", s.Mapping["مدير الحساب"]);
        Assert.Null(s.Mapping["الجهة المالكة"]);
    }

    [Fact]
    public void Parse_FileOutsideCandidates_FallsBack_NullFileMeansNoSource()
    {
        Assert.Null(ContractColumnMatcher.Parse(JsonNode.Parse("""{"file":"dbo.Users","columns":{}}""") as JsonObject, Opps(), new[] { File() }));
        Assert.Null(ContractColumnMatcher.Parse(JsonNode.Parse("""{"columns":{}}""") as JsonObject, Opps(), new[] { File() }));
        var none = ContractColumnMatcher.Parse(JsonNode.Parse("""{"file":null,"columns":{}}""") as JsonObject, Opps(), new[] { File() })!;
        Assert.Null(none.SourceTable);
        // عمود واحد مشترك لا يكفي ليصير الملف مصدرًا.
        var one = ContractColumnMatcher.Parse(JsonNode.Parse("""{"file":"ent_x.opps","columns":{"قيمة الفرصة":"Value"}}""") as JsonObject, Opps(), new[] { File() })!;
        Assert.Null(one.SourceTable);
    }

    [Fact]
    public void Prompt_CarriesSampleValues_AndTemplateValues()
    {
        var profile = new ProfiledTable("ent_x.opps", "Opportunities", 300, new[]
        {
            new ProfiledColumn("Owner", "NVARCHAR", "text", new[] { ("Elm", 80L), ("Thiqah", 70L) }, false, null, null, 0),
            new ProfiledColumn("Value", "FLOAT", "number", null, false, "1000", "9000", 0),
        }, Array.Empty<IReadOnlyDictionary<string, string>>());
        var text = ContractColumnMatcher.BuildPrompt(Opps(), new (ContractSourceTable, ProfiledTable?)[] { (File(), profile) });
        Assert.Contains("قيمه: Elm | Thiqah", text);
        Assert.Contains("من 1000 إلى 9000", text);
        Assert.Contains("قيمه المعتمدة: عام | خاص", text);
        Assert.Contains("المعرّف: ent_x.opps", text);
    }
}
