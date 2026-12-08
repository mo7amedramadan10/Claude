using System.Globalization;
using System.Text;
using System.Text.Json.Nodes;
using System.Text.RegularExpressions;
using ChatToDashboard.Api.Llm;
using ChatToDashboard.Api.Sources;
using ChatToDashboard.Api.Templates;

namespace ChatToDashboard.Api.DashboardData;

/// <summary>
/// مقابلة القيم في صفحة بيانات النموذج: جمل النموذج تقارن أعمدة نصية بقيم ثابتة (<c>[المرحلة] = N'مكسوبة'</c>)، وبيانات العميل
/// بقيمه هو («Won»). البيانات لا تتغيّر أبدًا؛ تُحفظ مقابلة «قيمة المصدر ← قيمة النموذج» لكل عمود، وعند التشغيل يُستبدل العمود
/// في مواضع المقارنة فقط بتعبير يترجم قيمه إلى قيم النموذج — فالتجميع والعرض والفلاتر تبقى بقيم العميل.
/// </summary>
public static class ContractValues
{
    private static readonly Regex Compared = new(
        @"\[(?<col>[^\]]+)\]\s*(?:(?<![<>!])=|<>|!=)\s*N'(?<v>(?:[^']|'')*)'", RegexOptions.Compiled);
    private static readonly Regex InList = new(
        @"\[(?<col>[^\]]+)\]\s*(?:NOT\s+)?IN\s*\((?<list>(?:\s*N'(?:[^']|'')*'\s*,?)+)\)", RegexOptions.Compiled | RegexOptions.IgnoreCase);
    private static readonly Regex Literal = new(@"N'(?<v>(?:[^']|'')*)'", RegexOptions.Compiled);

    /// <summary>
    /// قيم النموذج لكل عمود نصي في كل جدول: القيم المعتمدة المعلنة في العقد + كل قيمة ثابتة تقارنها جمل العناصر بذلك العمود.
    /// المفتاح (مفتاح الجدول، اسم العمود).
    /// </summary>
    public static Dictionary<(string Table, string Column), SortedSet<string>> Terms(TemplateDataContract contract)
    {
        var result = new Dictionary<(string, string), SortedSet<string>>();
        void Add(string table, string column, string value)
        {
            if (string.IsNullOrWhiteSpace(value)) return;
            if (!result.TryGetValue((table, column), out var set)) result[(table, column)] = set = new SortedSet<string>(StringComparer.Ordinal);
            set.Add(value);
        }
        foreach (var t in contract.Tables)
            foreach (var c in t.Columns.Where(c => c.Type == "text" && c.Values is { Count: > 0 }))
                foreach (var v in c.Values!) Add(t.Key, c.Name, v);

        foreach (var w in contract.Widgets)
        {
            var tables = TemplateDataContracts.TablesOf(w.Sql);
            string? TableOf(string column) => tables.FirstOrDefault(k =>
                contract.Tables.FirstOrDefault(t => t.Key == k)?.Columns.Any(c => c.Name == column && c.Type == "text") == true);
            foreach (Match m in Compared.Matches(w.Sql))
                if (TableOf(m.Groups["col"].Value) is { } k) Add(k, m.Groups["col"].Value, m.Groups["v"].Value.Replace("''", "'"));
            foreach (Match m in InList.Matches(w.Sql))
                if (TableOf(m.Groups["col"].Value) is { } k)
                    foreach (Match l in Literal.Matches(m.Groups["list"].Value)) Add(k, m.Groups["col"].Value, l.Groups["v"].Value.Replace("''", "'"));
        }
        return result;
    }

    /// <summary>توحيد للمقارنة: حروف صغيرة، بلا تشكيل ولا تطويل، والهمزات ألفًا، والتاء المربوطة هاءً، والألف المقصورة ياءً، والفواصل مسافة.</summary>
    public static string Normalize(string value)
    {
        var sb = new StringBuilder(value.Length);
        foreach (var ch in value.Normalize(NormalizationForm.FormD))
        {
            var cat = CharUnicodeInfo.GetUnicodeCategory(ch);
            if (cat == UnicodeCategory.NonSpacingMark || ch == 'ـ') continue;
            sb.Append(ch switch
            {
                'أ' or 'إ' or 'آ' or 'ٱ' => 'ا',
                'ة' => 'ه',
                'ى' => 'ي',
                '_' or '-' or '/' or '.' => ' ',
                _ => char.ToLowerInvariant(ch),
            });
        }
        return Regex.Replace(sb.ToString().Normalize(NormalizationForm.FormC), @"\s+", " ").Trim();
    }

    /// <summary>المقابلة الحتمية: قيمة المصدر التي تساوي قيمة نموذج بعد التوحيد.</summary>
    public static string? Deterministic(string source, IEnumerable<string> terms)
    {
        var n = Normalize(source);
        return terms.FirstOrDefault(t => Normalize(t) == n);
    }

    private static string Lit(string v) => "N'" + v.Replace("'", "''") + "'";

    /// <summary>
    /// يستبدل في الجملة كل عمود له مقابلة — في مواضع المقارنة فقط (قبل = أو &lt;&gt; أو IN، أو بعد = أو CASE) — بتعبير
    /// <c>(CASE [col] WHEN N'Won' THEN N'مكسوبة' … ELSE [col] END)</c>. ما عدا ذلك (SELECT/GROUP BY/النصوص المقتبسة) يبقى كما هو.
    /// </summary>
    public static string Canonicalize(string sql, IReadOnlyDictionary<string, Dictionary<string, string>> maps)
    {
        if (maps.Count == 0 || maps.All(m => m.Value.Count == 0)) return sql;
        var inString = new bool[sql.Length];
        for (int i = 0, open = 0; i < sql.Length; i++)
        {
            if (sql[i] == '\'') open ^= 1;
            inString[i] = open == 1 || sql[i] == '\'';
        }
        var refRx = new Regex(@"(?<ref>(?:(?:\[[^\]]+\]|[A-Za-z_]\w*)\.)?\[(?<col>[^\]]+)\])");
        var after = new Regex(@"^\s*(?:(?<![<>!])=(?!=)|<>|!=|(?:NOT\s+)?IN\b)", RegexOptions.IgnoreCase);
        var before = new Regex(@"(?:\bCASE|(?<![<>!])=|<>|!=)\s*$", RegexOptions.IgnoreCase);
        var sb = new StringBuilder(sql.Length + 256);
        var last = 0;
        foreach (Match m in refRx.Matches(sql))
        {
            if (inString[m.Index]) continue;
            if (!maps.TryGetValue(m.Groups["col"].Value, out var map) || map.Count == 0) continue;
            var rest = sql[(m.Index + m.Length)..];
            var head = sql[..m.Index];
            // لا يُستبدل الاسم المستعار بعد AS ولا عمود يُقارن بعمود محسوب سبق استبداله.
            if (Regex.IsMatch(head, @"\bAS\s*$", RegexOptions.IgnoreCase)) continue;
            // MAX([col]) = N'x' / MIN([col]) = N'x': العمود داخل تجميع يُقارَن ناتجه.
            var aggregated = Regex.IsMatch(head, @"\b(?:MAX|MIN)\s*\(\s*$", RegexOptions.IgnoreCase)
                && Regex.IsMatch(rest, @"^\s*\)\s*(?:(?<![<>!])=|<>|!=|(?:NOT\s+)?IN\b)", RegexOptions.IgnoreCase);
            if (!after.IsMatch(rest) && !before.IsMatch(head) && !aggregated) continue;
            var r = m.Groups["ref"].Value;
            var expr = new StringBuilder("(CASE ").Append(r);
            foreach (var (src, canon) in map.OrderBy(kv => kv.Key, StringComparer.Ordinal))
                expr.Append(" WHEN ").Append(Lit(src)).Append(" THEN ").Append(Lit(canon));
            expr.Append(" ELSE ").Append(r).Append(" END)");
            sb.Append(sql, last, m.Index - last).Append(expr);
            last = m.Index + m.Length;
        }
        sb.Append(sql, last, sql.Length - last);
        return sb.ToString();
    }

    /// <summary>المقابلات الفعّالة لعمود: قيم المصدر المربوطة بقيمة نموذج تختلف عنها (null = تبقى كما هي عمدًا).</summary>
    public static Dictionary<string, string> Active(Dictionary<string, string?>? map) =>
        map is null ? new(StringComparer.Ordinal)
        : map.Where(kv => kv.Value is not null && kv.Value != kv.Key).ToDictionary(kv => kv.Key, kv => kv.Value!, StringComparer.Ordinal);
}

/// <summary>
/// يقترح مقابلة قيم المصدر بقيم النموذج: حتميًا بالتوحيد أولًا، ثم نداء واحد صغير للموديل (موديل تحليل المعاني) لما بقي في جدول
/// واحد. الموديل يقابل القيم فقط ولا يكتب أي جملة؛ وأي رد خارج قيم النموذج يُهمل.
/// </summary>
public class ContractValueMapper
{
    private readonly LlmRouter _router;
    private readonly AnalyticsTools _tools;
    private readonly ILogger<ContractValueMapper> _logger;

    public ContractValueMapper(LlmRouter router, AnalyticsTools tools, ILogger<ContractValueMapper> logger)
    {
        _router = router; _tools = tools; _logger = logger;
    }

    /// <summary>يعيد لكل عمود: قيمة المصدر ← قيمة النموذج أو null (لا مقابل)، ورسالة تحذير إن تعذّر الموديل.</summary>
    public async Task<(Dictionary<string, Dictionary<string, string?>> Maps, string? Warning)> SuggestAsync(
        string label, string? entityId, IReadOnlyDictionary<string, (IReadOnlyCollection<string> Terms, IReadOnlyList<string> Unknown)> columns,
        CancellationToken ct)
    {
        var maps = new Dictionary<string, Dictionary<string, string?>>(StringComparer.Ordinal);
        var ask = new Dictionary<string, (IReadOnlyCollection<string> Terms, List<string> Values)>(StringComparer.Ordinal);
        foreach (var (column, (terms, unknown)) in columns)
        {
            var m = new Dictionary<string, string?>(StringComparer.Ordinal);
            var rest = new List<string>();
            foreach (var v in unknown)
            {
                var d = ContractValues.Deterministic(v, terms);
                if (d is not null) m[v] = d; else rest.Add(v);
            }
            maps[column] = m;
            if (rest.Count > 0) ask[column] = (terms, rest);
        }
        if (ask.Count == 0) return (maps, null);

        try
        {
            var resolved = await _router.ResolveSemanticsStagedAsync(ct);
            if (resolved is null) return (maps, "مقابلة القيم بالموديل معطّلة من «الإعدادات» — قابل القيم يدويًا من صفحة البيانات.");
            var system = """
                تقابل قيم عمود في بيانات عميل بقيم ثابتة يستخدمها نموذج لوحة. لكل قيمة من قيم العميل اختر قيمة النموذج التي
                تعني الشيء نفسه، أو null إن لم تطابق أيًّا منها. لا تخترع قيمة خارج قائمة قيم النموذج، ولا تربط قيمتين مختلفتين
                في المعنى لمجرد التشابه في الكتابة. قيم العميل قد تكون بلغة أخرى أو اختصارات.
                الرد كائن JSON واحد: {"columns": {"اسم العمود": {"قيمة العميل حرفيًا": "قيمة النموذج حرفيًا أو null"}}}
                """;
            var user = new StringBuilder();
            foreach (var (column, (terms, values)) in ask)
            {
                user.AppendLine($"# العمود «{column}»");
                user.AppendLine("قيم النموذج: " + string.Join(" | ", terms));
                user.AppendLine("قيم العميل: " + string.Join(" | ", values));
                user.AppendLine();
            }
            var selection = new SourceSelection { SystemsUnset = true, FilesUnset = true, EntityId = entityId, IsAdmin = true };
            var context = await _tools.DescribeSourcesAsync(selection, ct);
            var call = new StagedCall($"[قيم النموذج] {label}", system, user.ToString(), null, context, 2, false, null, resolved.Value.Model);
            var result = await resolved.Value.Llm.RunStagedAsync(call, ct);
            var cols = result.Json["columns"] as JsonObject;
            foreach (var (column, (terms, values)) in ask)
            {
                var o = cols?[column] as JsonObject;
                foreach (var v in values)
                {
                    var answer = o?[v] is JsonValue jv && jv.TryGetValue<string>(out var s) ? s : null;
                    maps[column][v] = answer is not null && terms.Contains(answer) ? answer : null;
                }
            }
            return (maps, null);
        }
        catch (OperationCanceledException) when (ct.IsCancellationRequested) { throw; }
        catch (Exception ex)
        {
            _logger.LogWarning(ex, "تعذّرت مقابلة قيم {Label} بالموديل", label);
            // ما لم يُقابَل يبقى بلا مقابلة محفوظة فيُعاد سؤاله في الملء التالي.
            return (maps, "تعذّرت مقابلة بعض القيم آليًا — قابلها يدويًا من صفحة البيانات.");
        }
    }
}
