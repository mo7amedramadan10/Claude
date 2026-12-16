using System.Globalization;
using System.Text;
using System.Text.RegularExpressions;

namespace ChatToDashboard.Api.Templates;

/// <summary>
/// يحوّل جملة SQL لعنصر نموذج (من عقد صفحة البيانات) إلى وصف عربي مقروء لطريقة الحساب يُعرض في نافذة ⓘ:
/// «القيمة = (مجموع «الميزانية الفعلية» − مجموع «الميزانية المخططة») ÷ مجموع «الميزانية المخططة» × 100».
/// حتمي بلا موديل: محلّل صغير لصيغ T-SQL الشائعة في العقود (التجميع، CASE، الحساب، الشروط، دوال التاريخ). ما لا يفهمه
/// (جمل فرعية، دوال نافذة، أسماء مستعارة من جداول مشتقة) يعود إلى وصف عام بالأعمدة المستخدمة — لا يخترع معادلة أبدًا.
/// </summary>
public static class ContractFormula
{
    /// <summary>الجملة الثابتة القديمة في مصدر العنصر؛ تُستبدل بالوصف عند القراءة للوحات بُنيت قبل الوصف.</summary>
    public const string LegacyMethod = "محسوب بجملة النموذج نفسها بلا موديل.";

    /// <param name="tableNames">مفتاح جدول العقد ← اسمه الظاهر (لذكر الربط بين الجداول).</param>
    public static string Describe(string sql, string type, IReadOnlyDictionary<string, string>? tableNames = null)
    {
        if (string.IsNullOrWhiteSpace(sql)) return "";
        var clean = Normalize(sql);
        try
        {
            var text = new Describer(clean, type, tableNames).Run();
            if (!string.IsNullOrWhiteSpace(text)) return text;
        }
        catch (FormulaException) { /* صيغة لا يفهمها المحلّل: الوصف العام */ }
        return Generic(clean);
    }

    /// <summary>
    /// للوحات المحفوظة قبل الوصف: كل عنصر مصدره ينتهي بالجملة الثابتة القديمة وله <c>query.sql</c> تُستبدل جملته بوصف الجملة نفسها.
    /// يعيد النص كما هو إن لم يكن فيه ما يُستبدل (الفحص نصي سريع قبل أي تحليل).
    /// </summary>
    public static string UpgradeSources(string? widgetsJson)
    {
        // النص المحفوظ قد يكون بحروف عربية أو مهرَّبًا (\u0645…) بحسب من كتبه
        if (string.IsNullOrEmpty(widgetsJson)
            || (!widgetsJson.Contains("بلا موديل", StringComparison.Ordinal)
                && !widgetsJson.Contains("\\u0645\\u0648\\u062F\\u064A\\u0644", StringComparison.OrdinalIgnoreCase)))
            return widgetsJson ?? "";
        try
        {
            if (System.Text.Json.Nodes.JsonNode.Parse(widgetsJson) is not System.Text.Json.Nodes.JsonArray arr) return widgetsJson;
            var changed = false;
            foreach (var node in arr)
            {
                if (node is not System.Text.Json.Nodes.JsonObject w) continue;
                var src = w["source"]?.GetValue<string>();
                if (src is null || !src.EndsWith(LegacyMethod, StringComparison.Ordinal)) continue;
                var sqlText = (w["query"] as System.Text.Json.Nodes.JsonObject)?["sql"]?.GetValue<string>();
                if (string.IsNullOrWhiteSpace(sqlText)) continue;
                var type = w["type"]?.GetValue<string>() ?? "table";
                w["source"] = src[..^LegacyMethod.Length] + Describe(sqlText, type);
                changed = true;
            }
            return changed ? arr.ToJsonString() : widgetsJson;
        }
        catch (Exception ex) when (ex is System.Text.Json.JsonException or InvalidOperationException or FormatException)
        {
            return widgetsJson;
        }
    }

    // ---------------------------------------------------------------- التطبيع

    internal static string Normalize(string sql)
    {
        var s = sql;
        // غلاف مقابلة القيم: (CASE [col] WHEN N'Won' THEN N'مكسوبة' … ELSE [col] END) ← [col]
        s = Regex.Replace(s, @"\(\s*CASE\s+(\[[^\]]+\])\s+WHEN\b.*?\bELSE\s+\1\s+END\s*\)", "$1",
            RegexOptions.IgnoreCase | RegexOptions.Singleline);
        // الأسماء المؤهَّلة: [ent_x].[dct_y] و t.[col] ← آخر جزء فقط
        s = Regex.Replace(s, @"(?:(?:\[[^\]]+\]|\b[A-Za-z_]\w*)\s*\.\s*)+(?=\[)", "");
        return s;
    }

    static string Generic(string sql)
    {
        var cols = Regex.Matches(sql, @"\[([^\]]+)\]").Select(m => m.Groups[1].Value)
            .Where(c => !c.StartsWith("ent_", StringComparison.OrdinalIgnoreCase) && !c.StartsWith("dct_", StringComparison.OrdinalIgnoreCase))
            .Distinct().Take(8).ToList();
        return cols.Count == 0 ? "" : "يُحسب من الأعمدة: " + string.Join("، ", cols.Select(Q)) + ".";
    }

    static string Q(string name) => "«" + name + "»";

    sealed class FormulaException : Exception { public FormulaException(string m) : base(m) { } }

    // ---------------------------------------------------------------- الرموز

    enum T { Ident, Word, Str, Num, Op, LParen, RParen, Comma, Placeholder, End }
    readonly record struct Tok(T Kind, string Text);

    static List<Tok> Lex(string s)
    {
        var list = new List<Tok>();
        var i = 0;
        while (i < s.Length)
        {
            var c = s[i];
            if (char.IsWhiteSpace(c)) { i++; continue; }
            if (c == '-' && i + 1 < s.Length && s[i + 1] == '-') { while (i < s.Length && s[i] != '\n') i++; continue; }
            if (c == '[')
            {
                var j = s.IndexOf(']', i);
                if (j < 0) throw new FormulaException("bracket");
                list.Add(new Tok(T.Ident, s[(i + 1)..j])); i = j + 1; continue;
            }
            if (c == '{')
            {
                var j = s.IndexOf('}', i);
                if (j < 0) throw new FormulaException("brace");
                list.Add(new Tok(T.Placeholder, s[(i + 1)..j])); i = j + 1; continue;
            }
            if (c == '\'' || ((c == 'N' || c == 'n') && i + 1 < s.Length && s[i + 1] == '\''))
            {
                if (c != '\'') i++;
                var sb = new StringBuilder(); i++;
                while (i < s.Length)
                {
                    if (s[i] == '\'') { if (i + 1 < s.Length && s[i + 1] == '\'') { sb.Append('\''); i += 2; continue; } break; }
                    sb.Append(s[i++]);
                }
                i++; list.Add(new Tok(T.Str, sb.ToString())); continue;
            }
            if (char.IsDigit(c) || (c == '.' && i + 1 < s.Length && char.IsDigit(s[i + 1])))
            {
                var j = i; while (j < s.Length && (char.IsDigit(s[j]) || s[j] == '.')) j++;
                list.Add(new Tok(T.Num, s[i..j])); i = j; continue;
            }
            if (char.IsLetter(c) || c == '_' || c == '@' || c == '#')
            {
                var j = i; while (j < s.Length && (char.IsLetterOrDigit(s[j]) || s[j] == '_' || s[j] == '@' || s[j] == '#')) j++;
                list.Add(new Tok(T.Word, s[i..j])); i = j; continue;
            }
            if (c == '(') { list.Add(new Tok(T.LParen, "(")); i++; continue; }
            if (c == ')') { list.Add(new Tok(T.RParen, ")")); i++; continue; }
            if (c == ',') { list.Add(new Tok(T.Comma, ",")); i++; continue; }
            if (c == ';') { i++; continue; }
            if (i + 1 < s.Length && (s.Substring(i, 2) is "<=" or ">=" or "<>" or "!="))
            { list.Add(new Tok(T.Op, s.Substring(i, 2))); i += 2; continue; }
            if ("=<>+-*/%".IndexOf(c) >= 0) { list.Add(new Tok(T.Op, c.ToString())); i++; continue; }
            if (c == '.') { i++; continue; }
            throw new FormulaException("char " + c);
        }
        list.Add(new Tok(T.End, ""));
        return list;
    }

    // ---------------------------------------------------------------- شجرة التعبير

    abstract record Node;
    sealed record Col(string Name) : Node;
    sealed record Lit(string Text, bool IsString) : Node;
    sealed record Star : Node;
    sealed record Fn(string Name, IReadOnlyList<Node> Args, bool Distinct) : Node;
    sealed record Bin(string Op, Node L, Node R) : Node;
    sealed record Neg(Node E) : Node;
    sealed record Case(IReadOnlyList<(Cond When, Node Then)> Arms, Node? Else, Node? Subject) : Node;

    abstract record Cond;
    sealed record Cmp(string Op, Node L, Node R) : Cond;
    sealed record IsNull(Node E, bool Not) : Cond;
    sealed record InList(Node E, IReadOnlyList<Node> Items, bool Not) : Cond;
    sealed record Like(Node E, Node Pattern, bool Not) : Cond;
    sealed record Between(Node E, Node Lo, Node Hi) : Cond;
    sealed record AndOr(string Op, Cond L, Cond R) : Cond;
    sealed record NotC(Cond C) : Cond;

    static readonly HashSet<string> Aggregates = new(StringComparer.OrdinalIgnoreCase) { "SUM", "COUNT", "AVG", "MIN", "MAX", "COUNT_BIG" };
    static readonly HashSet<string> Reserved = new(StringComparer.OrdinalIgnoreCase)
    {
        "SELECT", "FROM", "WHERE", "GROUP", "BY", "ORDER", "HAVING", "AS", "AND", "OR", "NOT", "IN", "IS", "NULL", "LIKE", "BETWEEN",
        "CASE", "WHEN", "THEN", "ELSE", "END", "DISTINCT", "TOP", "ASC", "DESC", "JOIN", "LEFT", "RIGHT", "INNER", "OUTER", "FULL",
        "CROSS", "ON", "UNION", "ALL", "WITH", "OVER", "PARTITION", "APPLY",
    };

    sealed class Parser
    {
        readonly List<Tok> _t; int _p;
        public Parser(List<Tok> t, int start = 0) { _t = t; _p = start; }
        public int Pos { get => _p; set => _p = value; }
        Tok Cur => _t[_p];
        bool IsWord(string w) => Cur.Kind == T.Word && Cur.Text.Equals(w, StringComparison.OrdinalIgnoreCase);
        bool IsWordAt(int k, string w) => _p + k < _t.Count && _t[_p + k].Kind == T.Word && _t[_p + k].Text.Equals(w, StringComparison.OrdinalIgnoreCase);
        void Expect(T k) { if (Cur.Kind != k) throw new FormulaException("expected " + k); _p++; }
        void ExpectWord(string w) { if (!IsWord(w)) throw new FormulaException("expected " + w); _p++; }
        public bool AtEnd => Cur.Kind == T.End;

        public Node Expr()
        {
            var l = Term();
            while (Cur.Kind == T.Op && Cur.Text is "+" or "-") { var op = Cur.Text; _p++; l = new Bin(op, l, Term()); }
            return l;
        }
        Node Term()
        {
            var l = Factor();
            while (Cur.Kind == T.Op && Cur.Text is "*" or "/" or "%") { var op = Cur.Text; _p++; l = new Bin(op, l, Factor()); }
            return l;
        }
        Node Factor()
        {
            var t = Cur;
            switch (t.Kind)
            {
                case T.Op when t.Text == "-": _p++; return new Neg(Factor());
                case T.Op when t.Text == "+": _p++; return Factor();
                case T.Num: _p++; return new Lit(t.Text, false);
                case T.Str: _p++; return new Lit(t.Text, true);
                case T.Ident: _p++; return new Col(t.Text);
                case T.Op when t.Text == "*": _p++; return new Star();
                case T.LParen:
                    _p++;
                    if (IsWord("SELECT")) throw new FormulaException("subquery");
                    var e = Expr(); Expect(T.RParen); return e;
                case T.Word:
                    if (t.Text.Equals("CASE", StringComparison.OrdinalIgnoreCase)) return CaseExpr();
                    if (t.Text.Equals("NULL", StringComparison.OrdinalIgnoreCase)) { _p++; return new Lit("NULL", false); }
                    if (_t[_p + 1].Kind == T.LParen && !Reserved.Contains(t.Text)) return Call();
                    throw new FormulaException("word " + t.Text);
                default: throw new FormulaException("token " + t.Kind);
            }
        }
        Node Call()
        {
            var name = Cur.Text.ToUpperInvariant(); _p++; Expect(T.LParen);
            var distinct = false;
            if (IsWord("DISTINCT")) { distinct = true; _p++; }
            var args = new List<Node>();
            if (name is "DATEDIFF" or "DATEADD" or "DATEPART" or "DATENAME" or "DATETRUNC" or "DATEDIFF_BIG")
            {
                if (Cur.Kind != T.Word) throw new FormulaException("datepart");
                args.Add(new Lit(Cur.Text.ToLowerInvariant(), false)); _p++; Expect(T.Comma);
            }
            if (name is "CAST" or "TRY_CAST")
            {
                var e = Expr(); ExpectWord("AS"); SkipType(); Expect(T.RParen);
                return new Fn("CAST", new[] { e }, false);
            }
            if (name is "CONVERT" or "TRY_CONVERT")
            {
                SkipType(); Expect(T.Comma); var e = Expr();
                while (Cur.Kind == T.Comma) { _p++; Expr(); }
                Expect(T.RParen); return new Fn("CAST", new[] { e }, false);
            }
            if (Cur.Kind != T.RParen)
            {
                args.Add(Expr());
                while (Cur.Kind == T.Comma) { _p++; args.Add(Expr()); }
            }
            Expect(T.RParen);
            if (IsWord("OVER")) throw new FormulaException("window");
            return new Fn(name, args, distinct);
        }
        void SkipType()
        {
            if (Cur.Kind != T.Word) throw new FormulaException("type");
            _p++;
            if (Cur.Kind == T.LParen) { while (Cur.Kind != T.RParen && !AtEnd) _p++; Expect(T.RParen); }
        }
        Node CaseExpr()
        {
            ExpectWord("CASE");
            Node? subject = null;
            if (!IsWord("WHEN")) subject = Expr();
            var arms = new List<(Cond, Node)>();
            while (IsWord("WHEN"))
            {
                _p++;
                Cond c = subject is null ? Condition() : new Cmp("=", subject, Expr());
                ExpectWord("THEN"); arms.Add((c, Expr()));
            }
            Node? els = null;
            if (IsWord("ELSE")) { _p++; els = Expr(); }
            ExpectWord("END");
            if (arms.Count == 0) throw new FormulaException("case");
            return new Case(arms, els, subject);
        }

        public Cond Condition()
        {
            var l = AndCond();
            while (IsWord("OR")) { _p++; l = new AndOr("OR", l, AndCond()); }
            return l;
        }
        Cond AndCond()
        {
            var l = NotCond();
            while (IsWord("AND")) { _p++; l = new AndOr("AND", l, NotCond()); }
            return l;
        }
        Cond NotCond()
        {
            if (IsWord("NOT")) { _p++; return new NotC(NotCond()); }
            if (Cur.Kind == T.LParen)
            {
                var save = _p;
                try { _p++; var c = Condition(); Expect(T.RParen); if (!IsComparisonAhead()) return c; }
                catch (FormulaException) { }
                _p = save;
            }
            return Predicate();
        }
        bool IsComparisonAhead() => Cur.Kind == T.Op || IsWord("IS") || IsWord("IN") || IsWord("LIKE") || IsWord("BETWEEN") || (IsWord("NOT") && (IsWordAt(1, "IN") || IsWordAt(1, "LIKE")));
        Cond Predicate()
        {
            var e = Expr();
            if (IsWord("IS"))
            {
                _p++; var not = false; if (IsWord("NOT")) { not = true; _p++; }
                ExpectWord("NULL"); return new IsNull(e, not);
            }
            var negate = false;
            if (IsWord("NOT")) { negate = true; _p++; }
            if (IsWord("IN"))
            {
                _p++; Expect(T.LParen);
                if (IsWord("SELECT")) throw new FormulaException("in-subquery");
                var items = new List<Node> { Expr() };
                while (Cur.Kind == T.Comma) { _p++; items.Add(Expr()); }
                Expect(T.RParen); return new InList(e, items, negate);
            }
            if (IsWord("LIKE")) { _p++; return new Like(e, Expr(), negate); }
            if (IsWord("BETWEEN")) { _p++; var lo = Expr(); ExpectWord("AND"); return new Between(e, lo, Expr()); }
            if (negate) throw new FormulaException("not");
            if (Cur.Kind == T.Op && Cur.Text is "=" or "<>" or "!=" or "<" or ">" or "<=" or ">=")
            { var op = Cur.Text; _p++; return new Cmp(op, e, Expr()); }
            throw new FormulaException("predicate");
        }
    }

    // ---------------------------------------------------------------- الوصف

    sealed class Describer
    {
        readonly List<Tok> _t;
        readonly string _type;
        readonly IReadOnlyDictionary<string, string>? _tables;

        public Describer(string sql, string type, IReadOnlyDictionary<string, string>? tables)
        { _t = Lex(sql); _type = (type ?? "").ToLowerInvariant(); _tables = tables; }

        // حدود الأقسام في المستوى الأعلى (عمق الأقواس صفر)
        Dictionary<string, (int Start, int End)> Clauses()
        {
            var marks = new List<(string Name, int At, int Skip)>();
            var depth = 0;
            for (var i = 0; i < _t.Count; i++)
            {
                var k = _t[i];
                if (k.Kind == T.LParen) depth++;
                else if (k.Kind == T.RParen) depth--;
                else if (depth == 0 && k.Kind == T.Word)
                {
                    var w = k.Text.ToUpperInvariant();
                    var next = i + 1 < _t.Count && _t[i + 1].Kind == T.Word ? _t[i + 1].Text.ToUpperInvariant() : "";
                    if (w is "SELECT" or "FROM" or "WHERE" or "HAVING") marks.Add((w, i, 1));
                    else if (w is "GROUP" or "ORDER" && next == "BY") marks.Add((w, i, 2));
                    else if (w is "UNION" or "WITH" or "INTERSECT" or "EXCEPT") throw new FormulaException("compound");
                }
            }
            var res = new Dictionary<string, (int, int)>();
            for (var m = 0; m < marks.Count; m++)
            {
                var end = m + 1 < marks.Count ? marks[m + 1].At : _t.Count - 1;
                if (res.ContainsKey(marks[m].Name)) throw new FormulaException("dup clause");
                res[marks[m].Name] = (marks[m].At + marks[m].Skip, end);
            }
            if (!res.ContainsKey("SELECT") || marks[0].Name != "SELECT") throw new FormulaException("no select");
            return res;
        }

        public string Run()
        {
            var cl = Clauses();
            var (ss, se) = cl["SELECT"];
            var p = new Parser(_t, ss);
            int? top = null; var distinctRows = false;
            if (_t[p.Pos].Kind == T.Word && _t[p.Pos].Text.Equals("DISTINCT", StringComparison.OrdinalIgnoreCase)) { distinctRows = true; p.Pos++; }
            if (_t[p.Pos].Kind == T.Word && _t[p.Pos].Text.Equals("TOP", StringComparison.OrdinalIgnoreCase))
            {
                p.Pos++;
                var paren = _t[p.Pos].Kind == T.LParen; if (paren) p.Pos++;
                if (_t[p.Pos].Kind != T.Num) throw new FormulaException("top");
                top = int.Parse(_t[p.Pos].Text, CultureInfo.InvariantCulture); p.Pos++;
                if (paren) { if (_t[p.Pos].Kind != T.RParen) throw new FormulaException("top)"); p.Pos++; }
            }

            var items = new List<(Node Expr, string? Alias)>();
            while (p.Pos < se)
            {
                var e = p.Expr();
                string? alias = null;
                if (_t[p.Pos].Kind == T.Word && _t[p.Pos].Text.Equals("AS", StringComparison.OrdinalIgnoreCase))
                {
                    p.Pos++;
                    var a = _t[p.Pos];
                    if (a.Kind is not (T.Ident or T.Word or T.Str)) throw new FormulaException("alias");
                    alias = a.Text; p.Pos++;
                }
                items.Add((e, alias));
                if (p.Pos < se) { if (_t[p.Pos].Kind != T.Comma) throw new FormulaException("select list"); p.Pos++; }
            }
            if (p.Pos != se || items.Count == 0) throw new FormulaException("select end");

            var from = cl.TryGetValue("FROM", out var f) ? FromText(f.Start, f.End) : "";
            Cond? where = cl.TryGetValue("WHERE", out var w) ? CondIn(w.Start, w.End) : null;
            Cond? having = cl.TryGetValue("HAVING", out var h) ? CondIn(h.Start, h.End) : null;
            var order = cl.TryGetValue("ORDER", out var o) ? OrderIn(o.Start, o.End) : null;
            if (cl.TryGetValue("GROUP", out var g)) _ = ExprListIn(g.Start, g.End); // يتحقق أن التجميع مفهوم

            var parts = new List<string>();
            var isKpi = _type is "kpi" or "radial-gauge" or "radial" or "gauge" or "bullet";
            var aggItems = items.Where(i => HasAggregate(i.Expr)).ToList();
            var keyItems = items.Where(i => !HasAggregate(i.Expr) && !(i.Expr is Lit { IsString: true })).ToList();

            if (isKpi || (keyItems.Count == 0 && aggItems.Count > 0))
            {
                var value = items.FirstOrDefault(i => string.Equals(i.Alias, "value", StringComparison.OrdinalIgnoreCase));
                var chosen = value.Expr is not null ? new List<(Node Expr, string? Alias)> { value } : aggItems;
                if (chosen.Count == 0) throw new FormulaException("no value");
                if (chosen.Count == 1) parts.Add("القيمة = " + R(chosen[0].Expr) + ".");
                else parts.Add(string.Join("؛ ", chosen.Select(i => Q(i.Alias ?? "القيمة") + " = " + R(i.Expr))) + ".");
            }
            else if (aggItems.Count == 0)
            {
                // جدول سجلات بلا تجميع
                var cols = items.Select(i => i.Alias is not null && (i.Expr is not Col c || c.Name != i.Alias) && i.Expr is not Col
                    ? Q(i.Alias) + " (" + R(i.Expr) + ")" : Q(i.Alias ?? R(i.Expr).Trim('«', '»'))).ToList();
                parts.Add((distinctRows ? "القيم المختلفة لـ " : "يعرض السجلات بالأعمدة: ") + string.Join("، ", cols) + ".");
            }
            else
            {
                var keys = keyItems.Select(i => KeyText(i.Expr, i.Alias)).ToList();
                parts.Add("لكل " + string.Join(" و", keys) + ":");
                parts.Add(string.Join("؛ ", aggItems.Select(i =>
                    (i.Alias is null || IsGenericAlias(i.Alias) ? "القيمة" : Q(i.Alias)) + " = " + R(i.Expr))) + ".");
            }

            if (where is not null) parts.Add("على السجلات التي " + C(where) + " فقط.");
            if (having is not null) parts.Add("ويُعرض منها ما " + C(having) + ".");
            if (top is int n && !isKpi)
            {
                if (order is { } ord && ord.Desc && ord.Aggregate) parts.Add($"يعرض أعلى {n}.");
                else if (order is { } ord2 && !ord2.Desc && ord2.Aggregate) parts.Add($"يعرض أقل {n}.");
                else parts.Add($"بحد أقصى {n}.");
            }
            if (!string.IsNullOrEmpty(from)) parts.Add(from);
            return string.Join(" ", parts);
        }

        static bool IsGenericAlias(string a) => a.Equals("value", StringComparison.OrdinalIgnoreCase) || a.Equals("y", StringComparison.OrdinalIgnoreCase);

        string KeyText(Node e, string? alias)
        {
            var r = R(e);
            if (alias is null || IsGenericAlias(alias) || alias.Equals("label", StringComparison.OrdinalIgnoreCase) || alias.Equals("x", StringComparison.OrdinalIgnoreCase)) return r;
            return e is Col c && c.Name == alias ? Q(alias) : Q(alias) + " (" + r + ")";
        }

        string FromText(int s, int e)
        {
            // الجداول والربط فقط؛ جدول مشتق (جملة فرعية) أو CROSS APPLY لا يُوصف
            var joins = new List<string>();
            string? first = null;
            for (var i = s; i < e; i++)
            {
                var k = _t[i];
                if (k.Kind == T.LParen) throw new FormulaException("derived table");
                if (k.Kind == T.Word && (k.Text.Equals("APPLY", StringComparison.OrdinalIgnoreCase) || k.Text.Equals("CROSS", StringComparison.OrdinalIgnoreCase)))
                    throw new FormulaException("apply");
                if (k.Kind == T.Placeholder)
                {
                    var name = _tables is not null && _tables.TryGetValue(k.Text, out var n) ? n : null;
                    if (first is null) first = name ?? "";
                    else
                    {
                        // ON a = b بعد الجدول
                        var on = Array.FindIndex(_t.ToArray(), i + 1, x => x.Kind == T.Word && x.Text.Equals("ON", StringComparison.OrdinalIgnoreCase));
                        string? keyCol = null;
                        if (on > 0 && on < e && on + 1 < e && _t[on + 1].Kind == T.Ident) keyCol = _t[on + 1].Text;
                        joins.Add((name is null ? "جدول آخر" : "جدول " + Q(name)) + (keyCol is null ? "" : " عبر " + Q(keyCol)));
                    }
                }
                else if (k.Kind == T.Word && Reserved.Contains(k.Text)) continue;
            }
            return joins.Count == 0 ? "" : "بعد ربط " + string.Join(" و", joins) + ".";
        }

        Cond CondIn(int s, int e)
        {
            var p = new Parser(_t, s);
            var c = p.Condition();
            if (p.Pos != e) throw new FormulaException("cond end");
            return c;
        }

        List<Node> ExprListIn(int s, int e)
        {
            var p = new Parser(_t, s); var list = new List<Node>();
            while (p.Pos < e) { list.Add(p.Expr()); if (p.Pos < e) { if (_t[p.Pos].Kind != T.Comma) throw new FormulaException("list"); p.Pos++; } }
            return list;
        }

        (bool Desc, bool Aggregate)? OrderIn(int s, int e)
        {
            // الترتيب بالاسم المستعار «value» أو برقم العمود أو بتجميع = ترتيب بالقيمة
            var end = s; var depth = 0;
            while (end < e && !(depth == 0 && _t[end].Kind == T.Comma)) { if (_t[end].Kind == T.LParen) depth++; else if (_t[end].Kind == T.RParen) depth--; end++; }
            var last = _t[end - 1];
            var desc = last.Kind == T.Word && last.Text.Equals("DESC", StringComparison.OrdinalIgnoreCase);
            var first = _t[s];
            bool agg;
            if (first.Kind == T.Word && first.Text.Equals("value", StringComparison.OrdinalIgnoreCase)) agg = true;
            else
            {
                try { var p = new Parser(_t, s); agg = HasAggregate(p.Expr()); }
                catch (FormulaException) { agg = false; }
            }
            return (desc, agg);
        }

        static bool HasAggregate(Node n) => n switch
        {
            Fn f => Aggregates.Contains(f.Name) || f.Args.Any(HasAggregate),
            Bin b => HasAggregate(b.L) || HasAggregate(b.R),
            Neg x => HasAggregate(x.E),
            Case c => c.Arms.Any(a => HasAggregate(a.Then)) || (c.Else is not null && HasAggregate(c.Else)),
            _ => false,
        };

        // ---------------------------------------------------- تعبيرات

        static bool IsZero(Node? n) => n is Lit { IsString: false } l && decimal.TryParse(l.Text, NumberStyles.Number, CultureInfo.InvariantCulture, out var d) && d == 0;
        static bool IsOne(Node? n) => n is Lit { IsString: false } l && decimal.TryParse(l.Text, NumberStyles.Number, CultureInfo.InvariantCulture, out var d) && d == 1;
        static bool IsNullLit(Node? n) => n is null || n is Lit { IsString: false, Text: "NULL" };
        static bool IsHundred(Node n) => n is Lit { IsString: false } l && decimal.TryParse(l.Text, NumberStyles.Number, CultureInfo.InvariantCulture, out var d) && d == 100;

        static Node Unwrap(Node n) => n switch
        {
            Fn { Name: "NULLIF" or "ISNULL" or "COALESCE" or "CAST" or "ROUND" or "ABS" } f when f.Args.Count > 0 && f.Name != "ABS" => Unwrap(f.Args[0]),
            _ => n,
        };

        string R(Node n) => n switch
        {
            Col c => Q(c.Name),
            Lit { IsString: true } l => Q(l.Text),
            Lit l when l.Text == "NULL" => "لا شيء",
            Lit l => Number(l.Text),
            Star => "كل السجلات",
            Neg x => "−" + RP(x.E, 3),
            Bin b => BinText(b),
            Fn f => FnText(f),
            Case c => CaseText(c),
            _ => throw new FormulaException("node"),
        };

        static string Number(string t)
        {
            if (decimal.TryParse(t, NumberStyles.Number, CultureInfo.InvariantCulture, out var d))
                return d.ToString("0.############", CultureInfo.InvariantCulture);
            return t;
        }

        // العدّ والجمع بشرط («عدد السجلات التي … و…») وCASE تُقوَّس داخل الحساب حتى لا يختلط شرطها بما حولها
        static int Prec(Node n) => Unwrap(n) switch
        {
            Bin { Op: "+" or "-" } => 1,
            Bin => 2,
            Case => 1,
            Fn { Name: "SUM" or "COUNT" or "COUNT_BIG" } f when f.Args.Count == 1 && Unwrap(f.Args[0]) is Case => 1,
            _ => 3,
        };
        string RP(Node n, int min) => Prec(n) < min ? "(" + R(n) + ")" : R(n);

        string BinText(Bin b)
        {
            var l = Unwrap(b.L); var r = Unwrap(b.R);
            switch (b.Op)
            {
                case "*":
                    // 100.0 * x ← x × 100 (نسبة مئوية)
                    if (IsHundred(l)) return RP(r, 2) + " × 100";
                    if (IsHundred(r)) return RP(l, 2) + " × 100";
                    return RP(l, 2) + " × " + RP(r, 3);
                case "/":
                    // (100 × أ) ÷ ب ← أ ÷ ب × 100: النسبة المئوية تُقرأ قسمةً ثم ضربًا
                    if (l is Bin { Op: "*" } lm && (IsHundred(Unwrap(lm.L)) || IsHundred(Unwrap(lm.R))))
                        return RP(IsHundred(Unwrap(lm.L)) ? Unwrap(lm.R) : Unwrap(lm.L), 2) + " ÷ " + RP(r, 3) + " × 100";
                    return RP(l, 2) + " ÷ " + RP(r, 3);
                case "%": return "باقي قسمة " + RP(l, 3) + " على " + RP(r, 3);
                case "+": return R(l) + " + " + RP(r, 2);
                case "-": return R(l) + " − " + RP(r, 2);
            }
            throw new FormulaException("op");
        }

        string CaseText(Case c)
        {
            if (c.Arms.Count == 1)
            {
                var (when, then) = c.Arms[0];
                return R(then) + " إذا " + C(when) + (IsNullLit(c.Else) ? "" : "، وإلا " + R(c.Else!));
            }
            return "حسب الحالة: " + string.Join("؛ ", c.Arms.Select(a => R(a.Then) + " إذا " + C(a.When)))
                + (IsNullLit(c.Else) ? "" : "؛ وإلا " + R(c.Else!));
        }

        string FnText(Fn f)
        {
            var a = f.Args;
            switch (f.Name)
            {
                case "SUM":
                    if (a.Count == 1 && Unwrap(a[0]) is Case sc && sc.Arms.Count == 1 && (IsZero(sc.Else) || IsNullLit(sc.Else)))
                    {
                        var (when, then) = sc.Arms[0];
                        return IsOne(then) ? "عدد السجلات التي " + C(when) : "مجموع " + RP(then, 3) + " للسجلات التي " + C(when);
                    }
                    return "مجموع " + RP(One(a), 3);
                case "COUNT":
                case "COUNT_BIG":
                    if (a.Count == 1 && a[0] is Star) return "عدد السجلات";
                    if (f.Distinct) return "عدد قيم " + RP(One(a), 3) + " المختلفة";
                    if (a.Count == 1 && Unwrap(a[0]) is Case cc && cc.Arms.Count == 1 && IsNullLit(cc.Else))
                        return f.Distinct ? "عدد قيم " + R(cc.Arms[0].Then) + " المختلفة التي " + C(cc.Arms[0].When) : "عدد السجلات التي " + C(cc.Arms[0].When);
                    return "عدد السجلات التي فيها " + RP(One(a), 3);
                case "AVG": return "متوسط " + RP(One(a), 3);
                case "MIN": return "أقل " + RP(One(a), 3);
                case "MAX": return "أعلى " + RP(One(a), 3);
                case "NULLIF": case "ISNULL": case "COALESCE": case "CAST":
                    return R(a[0]);
                case "ROUND": return R(a[0]);
                case "ABS": return "القيمة المطلقة لـ " + RP(One(a), 3);
                case "YEAR": return "سنة " + RP(One(a), 3);
                case "MONTH": return "شهر " + RP(One(a), 3);
                case "DAY": return "يوم " + RP(One(a), 3);
                case "EOMONTH": return "آخر يوم في شهر " + RP(a[0], 3);
                case "GETDATE": case "SYSDATETIME": case "CURRENT_TIMESTAMP": case "GETUTCDATE": return "اليوم";
                case "DATEPART": case "DATENAME":
                    return PartName(((Lit)a[0]).Text) + " " + RP(a[1], 3);
                case "DATETRUNC": return PartName(((Lit)a[0]).Text) + " " + RP(a[1], 3);
                case "DATEDIFF": case "DATEDIFF_BIG":
                    return "عدد " + UnitPlural(((Lit)a[0]).Text) + " من " + RP(a[1], 3) + " إلى " + RP(a[2], 3);
                case "DATEADD":
                    {
                        var unit = ((Lit)a[0]).Text; var amount = a[1];
                        if (amount is Neg ng) return RP(a[2], 3) + " ناقص " + R(ng.E) + " " + UnitPlural(unit);
                        if (amount is Lit { IsString: false } la && la.Text.StartsWith('-')) return RP(a[2], 3) + " ناقص " + la.Text[1..] + " " + UnitPlural(unit);
                        return RP(a[2], 3) + " زائد " + R(amount) + " " + UnitPlural(unit);
                    }
                case "DATEFROMPARTS":
                    if (a.Count == 3 && Unwrap(a[0]) is Fn { Name: "YEAR" } y && Unwrap(a[1]) is Fn { Name: "MONTH" } && IsOne(a[2]))
                        return "شهر " + RP(y.Args[0], 3);
                    if (a.Count == 3 && Unwrap(a[0]) is Fn { Name: "YEAR" } y2 && IsOne(a[1]) && IsOne(a[2]))
                        return "سنة " + RP(y2.Args[0], 3);
                    throw new FormulaException("datefromparts");
                case "FORMAT":
                    {
                        var fmt = a.Count > 1 && a[1] is Lit { IsString: true } fl ? fl.Text : "";
                        var inner = RP(a[0], 3);
                        if (fmt.Contains('d')) return inner;
                        if (fmt.Contains('M')) return "شهر " + inner;
                        if (fmt.Contains('y')) return "سنة " + inner;
                        return inner;
                    }
                case "CONCAT":
                    {
                        var dates = a.Select(Unwrap).OfType<Fn>().ToList();
                        if (dates.Any(d => d.Name == "DATEPART" && d.Args[0] is Lit { Text: "quarter" or "qq" or "q" }))
                            return "ربع " + RP(dates.First(d => d.Name == "DATEPART").Args[1], 3);
                        if (dates.Any(d => d.Name == "MONTH")) return "شهر " + RP(dates.First(d => d.Name == "MONTH").Args[0], 3);
                        var shown = a.Where(x => x is not Lit { IsString: true }).Select(R).ToList();
                        if (shown.Count == 0) throw new FormulaException("concat");
                        return string.Join(" و", shown);
                    }
                case "LEFT": case "RIGHT": case "SUBSTRING": case "LTRIM": case "RTRIM": case "TRIM": case "UPPER": case "LOWER":
                    return R(a[0]);
                case "LEN": return "طول " + RP(One(a), 3);
                case "IIF":
                    {
                        if (a.Count != 3) throw new FormulaException("iif");
                        throw new FormulaException("iif");
                    }
            }
            throw new FormulaException("fn " + f.Name);
        }

        static Node One(IReadOnlyList<Node> a) => a.Count == 1 ? a[0] : throw new FormulaException("args");

        static string PartName(string p) => p switch
        {
            "year" or "yy" or "yyyy" => "سنة",
            "quarter" or "qq" or "q" => "ربع",
            "month" or "mm" or "m" => "شهر",
            "week" or "wk" or "ww" or "iso_week" or "isowk" => "أسبوع",
            "day" or "dd" or "d" or "dayofyear" or "dy" => "يوم",
            "weekday" or "dw" => "يوم الأسبوع من",
            "hour" or "hh" => "ساعة",
            _ => throw new FormulaException("part " + p),
        };

        static string UnitPlural(string p) => p switch
        {
            "year" or "yy" or "yyyy" => "السنوات",
            "quarter" or "qq" or "q" => "الأرباع",
            "month" or "mm" or "m" => "الأشهر",
            "week" or "wk" or "ww" => "الأسابيع",
            "day" or "dd" or "d" => "الأيام",
            "hour" or "hh" => "الساعات",
            "minute" or "mi" or "n" => "الدقائق",
            _ => throw new FormulaException("unit " + p),
        };

        // ---------------------------------------------------- شروط

        string C(Cond c) => c switch
        {
            Cmp m => R(m.L) + " " + OpText(m.Op) + " " + R(m.R),
            IsNull n => R(n.E) + (n.Not ? " غير فارغ" : " فارغ"),
            InList i => R(i.E) + (i.Not ? " ليس من: " : " من: ") + string.Join("، ", i.Items.Select(R)),
            Like l => R(l.E) + (l.Not ? " لا يحتوي " : " يحتوي ") + (l.Pattern is Lit { IsString: true } pl ? Q(pl.Text.Trim('%')) : R(l.Pattern)),
            Between b => R(b.E) + " بين " + R(b.Lo) + " و" + R(b.Hi),
            AndOr { Op: "AND" } a => C(a.L) + " و" + C(a.R),
            AndOr a => "(" + C(a.L) + " أو " + C(a.R) + ")",
            NotC n => "ليس (" + C(n.C) + ")",
            _ => throw new FormulaException("cond"),
        };

        static string OpText(string op) => op switch
        {
            "=" => "=",
            "<>" or "!=" => "≠",
            "<" => "<",
            ">" => ">",
            "<=" => "≤",
            ">=" => "≥",
            _ => op,
        };
    }
}
