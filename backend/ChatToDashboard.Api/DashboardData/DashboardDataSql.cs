using System.Globalization;
using System.Text.RegularExpressions;

namespace ChatToDashboard.Api.DashboardData;

/// <summary>
/// دوال نقية لبيانات اللوحة: إعادة توجيه استعلام عنصر من جدول المصدر إلى نسخة اللوحة (والعكس)، وتحويل القيم المكتوبة
/// إلى نوع العمود. مختبَرة بالوحدة لأنها أكثر ما يُخطأ فيه.
/// </summary>
public static class DashboardDataSql
{
    public const string ViewPrefix = "dd_";
    public const string RawPrefix = "ddr_";

    /// <summary>الكلمات التي تعني أن ما بعد اسم الجدول ليس اسمًا مستعارًا له.</summary>
    private static readonly HashSet<string> NotAlias = new(StringComparer.OrdinalIgnoreCase)
    {
        "WHERE", "GROUP", "ORDER", "JOIN", "INNER", "LEFT", "RIGHT", "FULL", "CROSS", "OUTER", "ON", "HAVING", "UNION",
        "EXCEPT", "INTERSECT", "WITH", "PIVOT", "UNPIVOT", "OPTION", "FOR", "OFFSET", "FETCH", "TABLESAMPLE", "APPLY", "WINDOW",
    };

    private static string Ident(string name) => $@"(?:\[{Regex.Escape(name)}\]|(?<![\w\]]){Regex.Escape(name)}(?![\w\[]))";

    /// <summary>
    /// يوجّه كل إشارة إلى الجدول <paramref name="schema"/>.<paramref name="table"/> في الاستعلام إلى
    /// <paramref name="schema"/>.<paramref name="target"/>. بعد FROM/JOIN يُقبل الاسم مؤهَّلًا أو مجردًا، ويُضاف له الاسم
    /// الأصلي اسمًا مستعارًا إن لم يكن له اسم مستعار (فتبقى إشارات الأعمدة «Sales.Amount» صحيحة). خارجها تُستبدل الصيغة
    /// المؤهَّلة فقط (بالاسم المستعار نفسه) حتى لا يُمس عمود يحمل اسم الجدول.
    /// </summary>
    public static string Retarget(string sql, string schema, string table, string target)
    {
        if (string.IsNullOrWhiteSpace(sql) || string.IsNullOrWhiteSpace(table)) return sql;
        var qualified = $@"{Ident(schema)}\s*\.\s*{Ident(table)}";
        var newName = $"[{schema}].[{target.Replace("]", "]]")}]";
        var alias = $"[{table.Replace("]", "]]")}]";

        // بعد FROM/JOIN/APPLY: مؤهَّل أو مجرد، مع النظر إلى ما بعده لمعرفة وجود اسم مستعار.
        var from = new Regex($@"(?<kw>\b(?:FROM|JOIN|APPLY)\s+)(?<name>{qualified}|{Ident(table)})(?<after>\s+(?:AS\s+)?(?<next>\[[^\]]+\]|\w+))?",
            RegexOptions.IgnoreCase | RegexOptions.CultureInvariant);
        var result = from.Replace(sql, m =>
        {
            var next = m.Groups["next"].Success ? m.Groups["next"].Value : null;
            var hasAlias = next is not null && !NotAlias.Contains(next);
            return m.Groups["kw"].Value + newName + (hasAlias ? "" : " AS " + alias) + m.Groups["after"].Value;
        });

        // ما بقي من الصيغة المؤهَّلة خارج FROM (مؤهِّل عمود مثل ent_x.Sales.Amount) ← الاسم المستعار.
        result = Regex.Replace(result, qualified + @"(?=\s*\.)", alias, RegexOptions.IgnoreCase | RegexOptions.CultureInvariant);
        return result;
    }

    /// <summary>العكس: يعيد إشارات نسخة اللوحة إلى جدول المصدر (لعرض اللوحة على الموديل بأسماء المصادر).</summary>
    public static string Untarget(string text, string schema, string target, string table)
    {
        if (string.IsNullOrEmpty(text)) return text;
        return Regex.Replace(text, $@"{Ident(schema)}\s*\.\s*{Ident(target)}", $"[{schema}].[{table.Replace("]", "]]")}]",
            RegexOptions.IgnoreCase | RegexOptions.CultureInvariant);
    }

    /// <summary>نوع العمود الدلالي من نوع SQL Server.</summary>
    public static string KindOf(string sqlType) => sqlType.ToLowerInvariant() switch
    {
        "bigint" or "int" or "smallint" or "tinyint" => "integer",
        "decimal" or "numeric" or "float" or "real" or "money" or "smallmoney" => "number",
        "datetime2" or "datetime" or "date" or "smalldatetime" or "datetimeoffset" => "date",
        "bit" => "bool",
        _ => "text",
    };

    private static string Latin(string s)
    {
        var chars = s.ToCharArray();
        for (var i = 0; i < chars.Length; i++)
        {
            var c = chars[i];
            if (c >= '٠' && c <= '٩') chars[i] = (char)('0' + (c - '٠'));
            else if (c >= '۰' && c <= '۹') chars[i] = (char)('0' + (c - '۰'));
            else if (c == '٫') chars[i] = '.';
        }
        return new string(chars);
    }

    /// <summary>
    /// يحوّل نصًّا كتبه المستخدم (أو قيمة من ملف) إلى قيمة بنوع العمود. الفارغ = NULL. يعيد false مع رسالة عربية إن لم تصلح.
    /// </summary>
    public static bool TryConvert(string? input, string kind, out object? value, out string? error)
    {
        value = null; error = null;
        var s = input?.Trim();
        if (string.IsNullOrEmpty(s)) return true;
        switch (kind)
        {
            case "integer":
            {
                var t = Latin(s).Replace(",", "").Replace("٬", "").Replace(" ", "");
                if (long.TryParse(t, NumberStyles.AllowLeadingSign, CultureInfo.InvariantCulture, out var l)) { value = l; return true; }
                if (decimal.TryParse(t, NumberStyles.Number, CultureInfo.InvariantCulture, out var d) && d == Math.Truncate(d)) { value = (long)d; return true; }
                error = "هذا العمود يقبل أرقامًا صحيحة فقط."; return false;
            }
            case "number":
            {
                var t = Latin(s).Replace(",", "").Replace("٬", "").Replace(" ", "").TrimEnd('%', '٪');
                if (decimal.TryParse(t, NumberStyles.Number | NumberStyles.AllowExponent, CultureInfo.InvariantCulture, out var d)) { value = d; return true; }
                error = "هذا العمود يقبل أرقامًا فقط."; return false;
            }
            case "date":
            {
                var t = Latin(s);
                if (DateTime.TryParse(t, CultureInfo.InvariantCulture, DateTimeStyles.None, out var dt)
                    || DateTime.TryParseExact(t, new[] { "d/M/yyyy", "dd/MM/yyyy", "d-M-yyyy", "yyyy/M/d" }, CultureInfo.InvariantCulture, DateTimeStyles.None, out dt))
                {
                    if (dt.Year < 1753) { error = "تاريخ غير صالح."; return false; }
                    value = dt; return true;
                }
                error = "هذا العمود يقبل تاريخًا (مثل 2026-03-31)."; return false;
            }
            case "bool":
            {
                switch (s.ToLowerInvariant())
                {
                    case "1": case "true": case "yes": case "نعم": case "صح": value = true; return true;
                    case "0": case "false": case "no": case "لا": case "خطأ": value = false; return true;
                }
                error = "هذا العمود يقبل «نعم» أو «لا» فقط."; return false;
            }
            default:
                value = s.Length > 4000 ? s[..4000] : s; return true;
        }
    }

    /// <summary>القيمة كما تُعرض وتُقارن (نص ثابت الصيغة أيًّا كانت ثقافة الخادم).</summary>
    public static string? Format(object? value) => value switch
    {
        null or DBNull => null,
        DateTime dt => dt.TimeOfDay == TimeSpan.Zero ? dt.ToString("yyyy-MM-dd", CultureInfo.InvariantCulture) : dt.ToString("yyyy-MM-dd HH:mm:ss", CultureInfo.InvariantCulture),
        DateTimeOffset dto => dto.ToString("yyyy-MM-dd HH:mm:ss", CultureInfo.InvariantCulture),
        bool b => b ? "true" : "false",
        decimal d => d.ToString("0.############", CultureInfo.InvariantCulture),
        double d => d.ToString("0.############", CultureInfo.InvariantCulture),
        float f => f.ToString("0.######", CultureInfo.InvariantCulture),
        IFormattable f => f.ToString(null, CultureInfo.InvariantCulture),
        _ => value.ToString(),
    };

    /// <summary>توحيد اسم العمود لمطابقة أعمدة ملف مرفوع بأعمدة جدول اللوحة.</summary>
    public static string NormalizeHeader(string name) =>
        Regex.Replace((name ?? "").Trim().ToLowerInvariant(), @"[\s_\-\.]+", "");

    /// <summary>خطة دمج صف معدَّل يدويًا مع صفه في المصدر.</summary>
    public sealed record RowMerge(List<int> TakeSource, Dictionary<string, string?> Original, Dictionary<string, string?> Conflicts);

    /// <summary>
    /// قاعدة دمج الصف المعدَّل: الخلية غير المعدَّلة تأخذ قيمة المصدر. الخلية المعدَّلة تبقى بتعديل المستخدم؛ فإن صار المصدر
    /// مساويًا للتعديل زال التعديل (لا فرق)، وإن تغيّر المصدر عن «الأصل» المحفوظ إلى قيمة أخرى سُجّل تعارض بقيمة المصدر الجديدة،
    /// وإن عاد المصدر إلى الأصل زال التعارض. القيم نصوص موحّدة (<see cref="Format"/>).
    /// </summary>
    public static RowMerge MergeRow(IReadOnlyList<string> columns, IReadOnlyDictionary<string, string?> original,
        IReadOnlyDictionary<string, string?> conflicts, IReadOnlyList<string?> mine, IReadOnlyList<string?> source)
    {
        var orig = new Dictionary<string, string?>(StringComparer.OrdinalIgnoreCase);
        var conf = new Dictionary<string, string?>(StringComparer.OrdinalIgnoreCase);
        var cols = new HashSet<string>(columns, StringComparer.OrdinalIgnoreCase);
        // عمود معدَّل اختفى من المصدر: يبقى تعديله كما هو.
        foreach (var o in original) if (!cols.Contains(o.Key)) orig[o.Key] = o.Value;
        var take = new List<int>();
        for (var i = 0; i < columns.Count; i++)
        {
            var name = columns[i];
            var edited = original.Any(o => string.Equals(o.Key, name, StringComparison.OrdinalIgnoreCase));
            if (!edited) { if (mine[i] != source[i]) take.Add(i); continue; }
            var was = original.First(o => string.Equals(o.Key, name, StringComparison.OrdinalIgnoreCase)).Value;
            if (source[i] == mine[i]) continue;              // المصدر لحق بالتعديل: لم يعد تعديلًا
            orig[name] = was;
            if (source[i] != was) conf[name] = source[i];     // المصدر غيّر الخلية نفسها: تعارض
        }
        return new RowMerge(take, orig, conf);
    }
}
