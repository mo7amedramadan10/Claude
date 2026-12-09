using System.Text.Json;
using ChatToDashboard.Api.DashboardData;
using ChatToDashboard.Api.Templates;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>مقابلة القيم في صفحة بيانات النموذج: البيانات بقيم العميل، وجمل النموذج تُترجم في مواضع المقارنة فقط.</summary>
public class ContractValuesTests
{
    private static readonly Dictionary<string, Dictionary<string, string>> Stage = new()
    {
        ["المرحلة"] = new() { ["Won"] = "مكسوبة", ["Closed Won"] = "مكسوبة", ["Submitted"] = "مقدّمة" },
    };

    private const string Expr = "(CASE [المرحلة] WHEN N'Closed Won' THEN N'مكسوبة' WHEN N'Submitted' THEN N'مقدّمة' WHEN N'Won' THEN N'مكسوبة' ELSE [المرحلة] END)";

    [Fact]
    public void Canonicalize_ComparisonsOnly()
    {
        var sql = "SELECT [المرحلة] AS label, COUNT(*) AS value FROM [s].[t] WHERE [المرحلة] = N'مكسوبة' GROUP BY [المرحلة]";
        var r = ContractValues.Canonicalize(sql, Stage);
        Assert.Equal($"SELECT [المرحلة] AS label, COUNT(*) AS value FROM [s].[t] WHERE {Expr} = N'مكسوبة' GROUP BY [المرحلة]", r);
    }

    [Fact]
    public void Canonicalize_InList_NotIn_SimpleCase_AndRightSide()
    {
        Assert.Contains($"{Expr} IN (N'مقدّمة', N'مكسوبة')", ContractValues.Canonicalize("WHERE [المرحلة] IN (N'مقدّمة', N'مكسوبة')", Stage));
        Assert.Contains($"{Expr} NOT IN (N'خاسرة')", ContractValues.Canonicalize("WHERE [المرحلة] NOT IN (N'خاسرة')", Stage));
        Assert.Contains($"CASE {Expr} WHEN N'تأهيل' THEN 1", ContractValues.Canonicalize("ORDER BY CASE [المرحلة] WHEN N'تأهيل' THEN 1 END", Stage));
        Assert.Contains($"v.s = {Expr}", ContractValues.Canonicalize("ON v.s = [المرحلة]", Stage));
        Assert.Contains($"{Expr} <> N'خاسرة'", ContractValues.Canonicalize("WHERE [المرحلة] <> N'خاسرة'", Stage));
        Assert.Contains($"MAX({Expr}) = N'مكسوبة'", ContractValues.Canonicalize("CASE WHEN MAX([المرحلة]) = N'مكسوبة' THEN 1 END", Stage));
    }

    [Fact]
    public void Canonicalize_KeepsAliases_StringsAndRanges_AndQualifiedReferences()
    {
        // الاسم المستعار بعد AS، والنص المقتبس، والمقارنات العددية لا تُمس.
        Assert.Equal("SELECT x AS [المرحلة]", ContractValues.Canonicalize("SELECT x AS [المرحلة]", Stage));
        Assert.Equal("SELECT N'[المرحلة] = x' AS a", ContractValues.Canonicalize("SELECT N'[المرحلة] = x' AS a", Stage));
        Assert.Equal("WHERE [المرحلة] >= N'a'", ContractValues.Canonicalize("WHERE [المرحلة] >= N'a'", Stage));
        var q = ContractValues.Canonicalize("WHERE o.[المرحلة] = N'مكسوبة'", Stage);
        Assert.StartsWith("WHERE (CASE o.[المرحلة] WHEN", q);
        Assert.EndsWith("ELSE o.[المرحلة] END) = N'مكسوبة'", q);
        // بلا مقابلة الجملة كما هي.
        Assert.Equal("WHERE [المرحلة] = N'x'", ContractValues.Canonicalize("WHERE [المرحلة] = N'x'", new Dictionary<string, Dictionary<string, string>>()));
        // قيمة فيها فاصلة عليا تُهرَّب.
        var esc = ContractValues.Canonicalize("WHERE [المرحلة] = N'a'", new Dictionary<string, Dictionary<string, string>> { ["المرحلة"] = new() { ["O'Neil"] = "a" } });
        Assert.Contains("WHEN N'O''Neil' THEN N'a'", esc);
    }

    [Fact]
    public void Normalize_AndDeterministicMatch()
    {
        Assert.Equal("مقدمه", ContractValues.Normalize(" مقدّمة "));
        Assert.Equal("مقدّمة", ContractValues.Deterministic("مقدمه", new[] { "مكسوبة", "مقدّمة" }));
        Assert.Equal("اعداد الاستجابه", ContractValues.Normalize("إعداد_الاستجابة"));
        Assert.Null(ContractValues.Deterministic("Won", new[] { "مكسوبة" }));
        Assert.Equal("Won", ContractValues.Deterministic("WON", new[] { "Won" }));
    }

    [Fact]
    public void Terms_IncludeDeclaredValues_AndComparedLiterals()
    {
        var c = new TemplateDataContract
        {
            Id = "x",
            Tables = new() { new TemplateDataTable { Key = "p", Name = "الأشخاص", Columns = new() {
                new TemplateDataColumn { Name = "الجنسية", Type = "text" },
                new TemplateDataColumn { Name = "الحالة", Type = "text", Values = new() { "نشط", "متوقف" } },
                new TemplateDataColumn { Name = "العدد", Type = "number" } } } },
            Widgets = new() { new TemplateDataWidget { Title = "a", Type = "kpi", Table = "p",
                Sql = "SELECT N'السعوديون' AS label, COUNT(*) AS value FROM {p} WHERE [الجنسية] = N'سعودي' AND [الحالة] IN (N'نشط')" } },
        };
        var terms = ContractValues.Terms(c);
        Assert.Equal(new[] { "سعودي" }, terms[("p", "الجنسية")]);
        Assert.Equal(new[] { "متوقف", "نشط" }, terms[("p", "الحالة")]);
        Assert.False(terms.ContainsKey(("p", "العدد")));
    }

    [Fact]
    public void ActiveMaps_SkipNullsAndIdentities_KeepConvertedManualTables()
    {
        var link = new DashboardContractTable { SourceTable = "ent_x.T", ValueMapJson = """{"المرحلة":{"Won":"مكسوبة","Hold":null,"مقدّمة":"مقدّمة"}}""" };
        var manual = new DashboardContractTable { Mode = DashboardContractTable.ManualMode, ValueMapJson = """{"الحالة":{"A":"نشط"}}""" };
        var maps = DashboardContractService.ActiveMaps(new[] { link, manual });
        Assert.Equal(2, maps.Count);
        Assert.Equal(new Dictionary<string, string> { ["Won"] = "مكسوبة" }, maps["المرحلة"]);
        // جدول مربوط حُوِّل إلى الكتابة اليدوية: صفوفه بقيم الملف فتبقى مقابلتها سارية
        Assert.Equal(new Dictionary<string, string> { ["A"] = "نشط" }, maps["الحالة"]);
    }

    /// <summary>
    /// كل جمل النماذج الـ222 بعد المقابلة: تُكتب لفحص التنفيذ على SQL Server (سكربت خارجي يقارن نتيجة الجملة الأصلية على بيانات
    /// بقيم النموذج بنتيجة الجملة المقابَلة على بيانات بقيم «إنجليزية»). هنا: كل عمود له قيم في النموذج يُترجم في كل مواضع مقارنته.
    /// </summary>
    [Fact]
    public void AllContracts_Canonicalize_Without_Touching_Literals()
    {
        var dir = new DirectoryInfo(AppContext.BaseDirectory);
        while (dir is not null && !Directory.Exists(Path.Combine(dir.FullName, "ChatToDashboard.Api", "Templates", "Contracts"))) dir = dir.Parent;
        var contracts = new TemplateDataContracts(Path.Combine(dir!.FullName, "ChatToDashboard.Api", "Templates", "Contracts"));
        var dump = new List<object>();
        foreach (var id in contracts.Ids)
        {
            var c = contracts.Find(id)!;
            var terms = ContractValues.Terms(c);
            var maps = new Dictionary<string, Dictionary<string, string>>();
            foreach (var ((_, col), set) in terms)
            {
                if (!maps.TryGetValue(col, out var m)) maps[col] = m = new();
                foreach (var v in set) m.TryAdd("EN:" + v, v);
            }
            foreach (var w in c.Widgets)
            {
                var r = ContractValues.Canonicalize(w.Sql, maps);
                // الثوابت النصية في الجملة لا تتغيّر (المقابلة على الأعمدة فقط) — ولا تبقى مقارنة بعمود مقابَل بلا ترجمة.
                foreach (System.Text.RegularExpressions.Match m in System.Text.RegularExpressions.Regex.Matches(w.Sql, @"N'(?:[^']|'')*'"))
                    Assert.Contains(m.Value, r);
                dump.Add(new { id, title = w.Title, sql = r });
            }
            dump.Add(new { id, terms = terms.Select(kv => new { table = kv.Key.Table, column = kv.Key.Column, values = kv.Value }) });
        }
        const string Scratch = "/tmp/claude-0/-home-user-Claude/da72bb5f-6107-5fbc-b2dd-f8387c2e28b5/scratchpad/cv";
        if (Directory.Exists(Scratch)) File.WriteAllText(Path.Combine(Scratch, "canon.json"), JsonSerializer.Serialize(dump));
    }
}
