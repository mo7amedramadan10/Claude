using System.Text.Json;
using ChatToDashboard.Api.Interactive;
using ChatToDashboard.Api.Templates;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>موفّرو البيانات الحقيقية للنماذج التفاعلية الخمسة الأولى: التشكيل من الصفوف، وظهور عقودها في صفحة البيانات.</summary>
public class ProcurementSuiteProviderTests
{
    private static List<Dictionary<string, JsonElement>> Rows(object rows) =>
        JsonSerializer.Deserialize<List<Dictionary<string, JsonElement>>>(JsonSerializer.Serialize(rows))!
            .Select(d => new Dictionary<string, JsonElement>(d, StringComparer.OrdinalIgnoreCase)).ToList();

    private static JsonElement Data(InteractiveDataResult r)
    {
        Assert.True(r.Linked);
        var el = JsonSerializer.SerializeToElement(r.Data);
        // ناتج الاختبار يُكتب لاختبار المتصفح إن طُلب (متغير بيئة)
        return el;
    }

    private static void Dump(string name, JsonElement el)
    {
        var dir = Environment.GetEnvironmentVariable("JEEM_DUMP_DIR");
        if (!string.IsNullOrWhiteSpace(dir)) File.WriteAllText(Path.Combine(dir, name + ".json"), el.GetRawText());
    }

    [Fact]
    public void Marketplace_DerivesClientsTypesSuppliersAndDays()
    {
        var rows = Rows(new object[]
        {
            new { code = "PR-1", name = "خوادم", client = "الجهة أ", type = "تقنية", supplier = "المورد أ", value = 500000, created_date = "2026-01-05", award_date = "2026-01-15", sla_days = 30, completed_date = "2026-02-10" },
            new { code = "PR-2", name = "صيانة", client = "الجهة ب", type = "صيانة", supplier = "المورد ب", value = 120000, created_date = "2026-03-01", award_date = "2026-03-08", sla_days = 20, completed_date = (string?)null },
            new { code = "PR-3", name = "أثاث", client = "الجهة أ", type = "تجهيزات", supplier = (string?)null, value = 80000, created_date = "2026-04-20", award_date = (string?)null, sla_days = 0, completed_date = (string?)null, status = "ملغى" },
        });
        var d = Data(MarketBuilder.Shape(rows));
        Dump("procurement-marketplace", d);
        Assert.Equal(2, d.GetProperty("clients").GetArrayLength());
        Assert.Equal(3, d.GetProperty("types").GetArrayLength());
        Assert.Equal(2, d.GetProperty("suppliers").GetArrayLength());
        Assert.Equal(4, d.GetProperty("months").GetArrayLength()); // يناير ← أبريل
        var reqs = d.GetProperty("requests").EnumerateArray().ToList();
        Assert.Equal(4, reqs[0].GetProperty("created").GetInt32()); // اليوم 0 = أول يناير
        Assert.Equal(10, reqs[0].GetProperty("offerDays").GetInt32());
        Assert.Equal(26, reqs[0].GetProperty("actual").GetInt32());
        Assert.Equal(JsonValueKind.Number, reqs[2].GetProperty("cancelAt").ValueKind);
        Assert.True(reqs.All(r => r.GetProperty("sla").ValueKind == JsonValueKind.Number));
    }

    [Fact]
    public void Workflow_DerivesStagesFlowsVisitsAndEnd()
    {
        var ev = Rows(new object[]
        {
            new { request = "Q1", stage = "استلام", entered_date = "2026-01-01", exited_date = "2026-01-02", client = "الجهة أ", final_status = "مكتمل" },
            new { request = "Q1", stage = "دراسة", entered_date = "2026-01-02", exited_date = "2026-01-10", client = "الجهة أ", final_status = "مكتمل" },
            new { request = "Q1", stage = "استلام", entered_date = "2026-01-10", exited_date = "2026-01-11", client = "الجهة أ", final_status = "مكتمل" },
            new { request = "Q1", stage = "دراسة", entered_date = "2026-01-11", exited_date = "2026-01-15", client = "الجهة أ", final_status = "مكتمل" },
            new { request = "Q1", stage = "ترسية", entered_date = "2026-01-15", exited_date = "2026-01-20", client = "الجهة أ", final_status = "مكتمل" },
            new { request = "Q2", stage = "استلام", entered_date = "2026-02-01", exited_date = "2026-02-02", client = "الجهة ب", final_status = "مرفوض" },
            new { request = "Q2", stage = "دراسة", entered_date = "2026-02-02", exited_date = "2026-02-05", client = "الجهة ب", final_status = "مرفوض" },
            new { request = "Q3", stage = "استلام", entered_date = "2026-03-01", exited_date = (string?)null, client = "الجهة أ", final_status = (string?)null },
        });
        var stages = Rows(new object[] { new { name = "استلام", sla_days = 1, order = 1 }, new { name = "دراسة", sla_days = 5, order = 2 }, new { name = "ترسية", sla_days = 7, order = 3 } });
        var d = Data(ProcurementWorkflowDataProvider.Shape(ev, stages));
        Dump("procurement-workflow", d);
        Assert.Equal(new[] { "استلام", "دراسة", "ترسية" }, d.GetProperty("stages").EnumerateArray().Select(s => s.GetProperty("n").GetString()).ToArray());
        var flows = d.GetProperty("flows").EnumerateArray().Select(f => f.GetProperty("a").GetString() + ">" + f.GetProperty("b").GetString() + ":" + f.GetProperty("kind").GetString()).ToList();
        Assert.Contains("S2>S1:rework", flows);
        Assert.Contains("S3>DONE:main", flows);
        Assert.Contains("S2>REJ:end", flows);
        var reqs = d.GetProperty("requests").EnumerateArray().ToList();
        Assert.Equal("done", reqs.Single(r => r.GetProperty("code").GetString() == "Q1").GetProperty("end").GetString());
        Assert.Equal(JsonValueKind.Null, reqs.Single(r => r.GetProperty("code").GetString() == "Q3").GetProperty("end").ValueKind);
        Assert.Equal(5, reqs.Single(r => r.GetProperty("code").GetString() == "Q1").GetProperty("visits").GetArrayLength());
    }

    [Fact]
    public void ProcurementNetwork_MapsStatusesOffersPosAndIssues()
    {
        var rows = Rows(new object[]
        {
            new { code = "R-1", title = "أجهزة", client = "الجهة أ", category = "أجهزة", status = "مُرسى", created_date = "2026-02-01", value = 900000, offers = "المورد أ، المورد ب", supplier = "المورد أ", po_number = "PO-9", delivery_pct = 40 },
            new { code = "R-2", title = "صيانة", client = "الجهة ب", category = "صيانة", status = "متعثر", created_date = "2026-03-01", value = 200000, offers = "المورد ب", supplier = (string?)null, po_number = (string?)null, delivery_pct = 0 },
        });
        var issues = Rows(new object[] { new { title = "تأخر الاعتماد", request_codes = "R-2", cause = "الجهة ب", date = "2026-03-10" } });
        var d = Data(ProcurementNetworkDataProvider.Shape(rows, issues));
        Dump("procurement-network", d);
        var reqs = d.GetProperty("requests").EnumerateArray().ToList();
        Assert.Equal("award", reqs[0].GetProperty("st").GetString());
        Assert.Equal("stuck", reqs[1].GetProperty("st").GetString());
        Assert.Equal(2, reqs[0].GetProperty("offers").GetArrayLength());
        Assert.Equal(40, reqs[0].GetProperty("po").GetProperty("done").GetInt32());
        var iss = d.GetProperty("issues").EnumerateArray().Single();
        Assert.Equal("R2", iss.GetProperty("reqs")[0].GetString());
        Assert.Equal("C2", iss.GetProperty("by")[0].GetString());
    }

    [Fact]
    public void PolicyNetwork_AcceptsArabicTypesAndRelations_DropsUnknown()
    {
        var nodes = Rows(new object[]
        {
            new { id = "L1", type = "نظام", name = "نظام المنافسات", year = 2019, complaints = 120, compliance = 80 },
            new { id = "E1", type = "جهة حكومية", name = "الجهة أ", year = 2020, complaints = 10, compliance = 75 },
            new { id = "K1", type = "شكاوى", name = "تأخر المستحقات", year = 2021, complaints = 60 },
            new { id = "X1", type = "شيء آخر", name = "غير معروف" },
        });
        var links = Rows(new object[]
        {
            new { from_id = "E1", to_id = "L1", relation = "مُلزمة بتطبيق" },
            new { from_id = "K1", to_id = "L1", relation = "شكاوى بموجب", year = 2021 },
            new { from_id = "K1", to_id = "X1", relation = "شكاوى ضد" },
        });
        var d = Data(PolicyNetworkDataProvider.Shape(nodes, links));
        Dump("policy-network", d);
        Assert.Equal(new[] { "law", "entity", "complaint" }, d.GetProperty("nodes").EnumerateArray().Select(n => n.GetProperty("t").GetString()).ToArray());
        Assert.Equal(new[] { "apply", "under" }, d.GetProperty("edges").EnumerateArray().Select(e => e.GetProperty("r").GetString()).ToArray());
    }

    [Fact]
    public void FiveTemplates_HaveDataPageContracts()
    {
        var providers = new IInteractiveDataProvider[]
        {
            new PolicyNetworkDataProvider(null!), new ProcurementNetworkDataProvider(null!), new ClientSupplierNetworkDataProvider(null!),
            new ProcurementWorkflowDataProvider(null!), new ProcurementMarketplaceDataProvider(null!),
        };
        var contracts = new TemplateDataContracts(Path.Combine(AppContext.BaseDirectory, "no-such-folder"), providers);
        foreach (var p in providers)
        {
            var c = contracts.Find(p.TemplateId);
            Assert.NotNull(c);
            Assert.True(c!.Interactive);
            Assert.NotEmpty(c.Tables);
        }
        // كل نموذج تفاعلي في الكتالوج له موفّر حقيقي الآن
        var withProvider = providers.Select(p => p.TemplateId).ToHashSet();
        Assert.All(new[] { "policy-network", "procurement-network", "client-supplier-network", "procurement-workflow", "procurement-marketplace" }, id => Assert.Contains(id, withProvider));
    }
}
