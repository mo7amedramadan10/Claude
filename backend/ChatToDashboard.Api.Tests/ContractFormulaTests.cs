using System.Text.Json;
using ChatToDashboard.Api.Templates;
using Xunit;

namespace ChatToDashboard.Api.Tests;

public class ContractFormulaTests
{
    static readonly Dictionary<string, string> Tables = new() { ["tasks"] = "مهام المشاريع", ["costs"] = "تكاليف المهام" };

    [Fact]
    public void Kpi_Ratio_IsDescribedAsFormula()
    {
        var d = ContractFormula.Describe("SELECT N'نسبة' AS label, 100.0 * (SUM([الميزانية الفعلية]) - SUM([الميزانية المخططة])) / NULLIF(SUM([الميزانية المخططة]), 0) AS value FROM {tasks} t LEFT JOIN {costs} c ON c.[رقم المهمة] = t.[رقم المهمة]", "kpi", Tables);
        Assert.Equal("القيمة = (مجموع «الميزانية الفعلية» − مجموع «الميزانية المخططة») ÷ مجموع «الميزانية المخططة» × 100. بعد ربط جدول «تكاليف المهام» عبر «رقم المهمة».", d);
    }

    [Fact]
    public void ConditionalCount_AndGrouping_AndTop()
    {
        var d = ContractFormula.Describe("SELECT N'x' AS label, 100.0 * SUM(CASE WHEN [حالة المهمة] = N'مكتملة' THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0) AS value FROM {tasks}", "kpi");
        Assert.Equal("القيمة = (عدد السجلات التي «حالة المهمة» = «مكتملة») ÷ عدد السجلات × 100.", d);
        var g = ContractFormula.Describe("SELECT TOP 6 [حالة المشروع] AS label, COUNT(DISTINCT [المشروع]) AS value FROM {tasks} WHERE [حالة المشروع] IS NOT NULL GROUP BY [حالة المشروع] ORDER BY value DESC", "pie");
        Assert.Equal("لكل «حالة المشروع»: القيمة = عدد قيم «المشروع» المختلفة. على السجلات التي «حالة المشروع» غير فارغ فقط. يعرض أعلى 6.", g);
    }

    [Fact]
    public void ValueMapWrapper_AndQualifiedNames_AreStripped()
    {
        var d = ContractFormula.Describe("SELECT N'x' AS label, COUNT(*) AS value FROM [ent_ab].[dct_cd] WHERE (CASE [الحالة] WHEN N'Won' THEN N'مكسوبة' ELSE [الحالة] END) = N'مكسوبة'", "kpi");
        Assert.Equal("القيمة = عدد السجلات. على السجلات التي «الحالة» = «مكسوبة» فقط.", d);
    }

    [Fact]
    public void Unknown_FallsBackToColumns_NeverInvents()
    {
        var d = ContractFormula.Describe("SELECT N'x' AS label, SUM([a]) OVER (PARTITION BY [b]) AS value FROM {t}", "kpi");
        Assert.Equal("يُحسب من الأعمدة: «a»، «b».", d);
    }

    [Fact]
    public void UpgradeSources_ReplacesLegacySentence()
    {
        var json = JsonSerializer.Serialize(new[] { new { type = "kpi", source = "من صفحة بيانات النموذج: جدول «x» المملوء من «y». " + ContractFormula.LegacyMethod,
            query = new { table = "ent_a.dct_b", sql = "SELECT N'x' AS label, SUM([ق]) AS value FROM [ent_a].[dct_b]" } } });
        var up = JsonDocument.Parse(ContractFormula.UpgradeSources(json)).RootElement[0].GetProperty("source").GetString()!;
        Assert.Equal("من صفحة بيانات النموذج: جدول «x» المملوء من «y». القيمة = مجموع «ق».", up);
        Assert.Equal("[]", ContractFormula.UpgradeSources("[]"));
    }

    [Fact]
    public void AllContractWidgets_AreDescribed()
    {
        var dir = new DirectoryInfo(AppContext.BaseDirectory);
        while (dir is not null && !Directory.Exists(Path.Combine(dir.FullName, "ChatToDashboard.Api", "Templates", "Contracts"))) dir = dir.Parent;
        var contracts = new TemplateDataContracts(Path.Combine(dir!.FullName, "ChatToDashboard.Api", "Templates", "Contracts"));
        int total = 0, generic = 0; var dump = new List<string>();
        foreach (var c in contracts.Ids.Select(i => contracts.Find(i)!))
        {
            var names = c.Tables.ToDictionary(t => t.Key, t => t.Name);
            foreach (var w in c.Widgets)
            {
                var d = ContractFormula.Describe(w.Sql, w.Type, names);
                total++; Assert.False(string.IsNullOrWhiteSpace(d), w.Title);
                if (d.StartsWith("يُحسب من الأعمدة")) generic++;
                dump.Add($"{c.Id} | {w.Type} | {w.Title}\n  {d}\n  {w.Sql}\n");
            }
        }
        var scratch = Environment.GetEnvironmentVariable("FORMULA_DUMP");
        if (!string.IsNullOrEmpty(scratch)) File.WriteAllText(scratch, $"total {total} generic {generic}\n" + string.Join("\n", dump));
        Assert.True(generic * 4 < total, $"generic {generic} of {total}");
    }
}
