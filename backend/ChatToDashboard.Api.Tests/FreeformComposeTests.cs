using System.Text.Json;
using System.Text.Json.Nodes;
using ChatToDashboard.Api.Freeform;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>وصف بلوكات عناصر اللوحة للمُركِّب الحتمي (تحويل اللوحة إلى شرائح — المرحلة 2): مؤشر بمرجع قيمة، رسمة بمواصفة، وجدول.</summary>
public class FreeformComposeTests
{
    static JsonElement W(string json) => JsonDocument.Parse(json).RootElement;
    static JsonArray Rows(string json) => (JsonArray)JsonNode.Parse(json)!;

    [Fact]
    public void Describe_Kpi_GivesValueRef_NoChartCfg()
    {
        var sp = FreeformDashboardBlocks.Describe(W("{\"type\":\"kpi\",\"title\":\"الإيرادات\",\"yKey\":\"value\"}"), "q3", Rows("[{\"label\":\"x\",\"value\":12.5}]"));
        Assert.Equal("kpi", sp.Kind);
        Assert.Equal("q3.value", sp.Ref);
        Assert.Null(sp.Cfg);
        Assert.Contains("data-jeem-value=\"q3.value\"", FreeformDashboardBlocks.Markup(sp));
    }

    [Fact]
    public void Describe_StackedBar_KeepsSeriesAndLabels()
    {
        var w = W("{\"type\":\"bar\",\"title\":\"المبيعات\",\"xKey\":\"m\",\"stacked\":true,\"series\":[{\"key\":\"a\",\"label\":\"أ\"},{\"key\":\"b\",\"label\":\"ب\"}]}");
        var sp = FreeformDashboardBlocks.Describe(w, "q1", Rows("[{\"m\":\"يناير\",\"a\":1,\"b\":2}]"));
        Assert.Equal("chart", sp.Kind); Assert.Equal("bar", sp.Type);
        Assert.Equal("q1", (string?)sp.Cfg!["q"]); Assert.Equal("m", (string?)sp.Cfg["x"]);
        Assert.Equal(2, ((JsonArray)sp.Cfg["y"]!).Count);
        Assert.True((bool)sp.Cfg["stacked"]!);
        Assert.Equal("أ", (string?)sp.Cfg["labels"]!["a"]);
        // الوسم كما كان قبل الفصل (يقبله مدقق البلوكات)
        var html = "<html><body>" + FreeformDashboardBlocks.Markup(sp) + "</body></html>";
        Assert.Empty(FreeformBlockValidator.Validate(html, new[] { new FreeformQuery("q1", "select 1", JsonNode.Parse("{\"rows\":[{\"m\":\"يناير\",\"a\":1,\"b\":2}]}")) }));
    }

    [Theory]
    [InlineData("table", "table", "table")]
    [InlineData("progress-table", "table", "table")]
    [InlineData("radial-gauge", "chart", "donut")]
    [InlineData("stages", "chart", "funnel")]
    [InlineData("area", "chart", "line")]
    public void Describe_MapsTypes(string type, string kind, string blockType)
    {
        var sp = FreeformDashboardBlocks.Describe(W($"{{\"type\":\"{type}\",\"title\":\"ع\"}}"), "q2", Rows("[{\"label\":\"س\",\"value\":3}]"));
        Assert.Equal(kind, sp.Kind); Assert.Equal(blockType, sp.Type);
    }
}
