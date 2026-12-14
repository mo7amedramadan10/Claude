using ChatToDashboard.Api.Build;
using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.Templates;
using Xunit;

public class ContractValueMatchTests
{
    private static ProfiledColumn Text(string n, params string[] v) =>
        new(n, "nvarchar", "text", v.Select(x => (x, 1L)).ToList(), false, null, null, 0);
    private static ProfiledColumn Num(string n, double lo, double hi) =>
        new(n, "float", "number", null, false, lo.ToString(System.Globalization.CultureInfo.InvariantCulture), hi.ToString(System.Globalization.CultureInfo.InvariantCulture), 0);

    [Fact]
    public void Shape_CollapsesDigitsAndLetters()
    {
        Assert.Equal(ContractValueMatch.Shape("ORD-1"), ContractValueMatch.Shape("ORD-1001"));
        Assert.True(ContractValueMatch.TextScore(new[] { "ORD-1", "ORD-2" }, new[] { "ORD-1001", "ORD-1002" }) >= 0.8 * 0.99);
        // أسماء عربية مختلفة شكلها واحد («ع») فلا تُعدّ متشابهة بالشكل
        Assert.Equal(0, ContractValueMatch.TextScore(new[] { "خاص", "حكومي" }, new[] { "الرياض", "جدة" }));
    }

    [Fact]
    public void Complete_MapsSecondFileByValues()
    {
        var table = new TemplateDataTable
        {
            Key = "orders", Name = "الطلبات",
            Columns = new()
            {
                new() { Name = "رقم الطلب", Type = "text" },
                new() { Name = "القطاع", Type = "text" },
                new() { Name = "قيمة الطلب", Type = "number" },
                new() { Name = "الكمية", Type = "number" },
            },
        };
        var src = new ContractSourceTable("ent_x.b", "b", new[]
        {
            new ContractSourceColumn("Order No", "text", null), new ContractSourceColumn("Segment", "text", null),
            new ContractSourceColumn("Amount", "number", null), new ContractSourceColumn("Qty", "number", null),
        });
        var profile = new ProfiledTable("ent_x.b", "b", 50, new[]
        {
            Text("Order No", "ORD-1001", "ORD-1002"), Text("Segment", "حكومي", "خاص"),
            Num("Amount", 1000, 9900), Num("Qty", 1, 20),
        }, Array.Empty<IReadOnlyDictionary<string, string>>());
        var refs = new Dictionary<string, ContractValueMatch.Reference>
        {
            ["رقم الطلب"] = new(new[] { Text("رقم الطلب", "ORD-1", "ORD-2") }, Array.Empty<string>()),
            ["القطاع"] = new(new[] { Text("القطاع", "خاص", "حكومي", "شبه حكومي") }, Array.Empty<string>()),
            ["قيمة الطلب"] = new(new[] { Num("قيمة الطلب", 800, 9800) }, Array.Empty<string>()),
            ["الكمية"] = new(new[] { Num("الكمية", 1, 19) }, Array.Empty<string>()),
        };
        var byName = table.Columns.ToDictionary(c => c.Name, _ => (string?)null);
        var m = ContractValueMatch.Complete(table, src, profile, byName, refs);
        Assert.Equal("Order No", m["رقم الطلب"]);
        Assert.Equal("Segment", m["القطاع"]);
        Assert.Equal("Amount", m["قيمة الطلب"]);
        Assert.Equal("Qty", m["الكمية"]);
    }

    [Fact]
    public void ParseExtra_AcceptsFewColumns_RejectsUnknown()
    {
        var table = new TemplateDataTable { Key = "t", Name = "t", Columns = new() { new() { Name = "أ", Type = "text" }, new() { Name = "ب", Type = "number" }, new() { Name = "ج", Type = "text" } } };
        var src = new ContractSourceTable("x", "x", new[] { new ContractSourceColumn("A", "text", null), new ContractSourceColumn("B", "text", null) });
        var json = System.Text.Json.Nodes.JsonNode.Parse("""{"file":null,"columns":{"أ":"A","ب":"B","ج":"Z"}}""")!.AsObject();
        var m = ContractColumnMatcher.ParseExtra(json, table, src)!;
        Assert.Equal("A", m["أ"]);
        Assert.Null(m["ب"]); // نص لعمود رقمي
        Assert.Null(m["ج"]);
    }
}
