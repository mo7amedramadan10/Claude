using System.Globalization;
using System.Text;
using System.Text.RegularExpressions;
using ChatToDashboard.Api.Build;
using ChatToDashboard.Api.Templates;

namespace ChatToDashboard.Api.DashboardData;

/// <summary>
/// ربط أعمدة ملف مصدر <b>إضافي</b> لجدول عقد بقراءة القيم، بلا موديل: الجدول مربوط سلفًا بملف آخر، فلكل عمود في العقد قيم
/// معروفة (قيم العمود المربوط في الملف المرجعي والقيم المعتمدة في النموذج)، ويُختار من الملف الجديد العمود الأقرب إليها:
/// النص بالقيم المشتركة أو بشكل القيم («ORD-1» و«ORD-1001» شكلهما واحد)، والرقم والتاريخ بتقارب المدى.
/// يكمّل الربط بالأسماء ولا يغيّر ما ربطته الأسماء.
/// </summary>
public static class ContractValueMatch
{
    /// <summary>أقل درجة تشابه ليُقبل الربط بالقيم.</summary>
    internal const double MinScore = 0.35;

    /// <summary>القيم المعروفة لعمود عقد: من عمود مرجعي مربوط في ملف سابق (أو أكثر) ومن القيم المعتمدة.</summary>
    public record Reference(IReadOnlyList<ProfiledColumn> Columns, IReadOnlyList<string> Values);

    public static Dictionary<string, string?> Complete(TemplateDataTable table, ContractSourceTable source, ProfiledTable? profile,
        Dictionary<string, string?> byName, IReadOnlyDictionary<string, Reference> refs)
    {
        var mapping = table.Columns.ToDictionary(c => c.Name, c => byName.TryGetValue(c.Name, out var v) ? v : null);
        if (profile is null) return mapping;
        var used = new HashSet<string>(mapping.Values.Where(v => v is not null)!, StringComparer.OrdinalIgnoreCase);
        var pairs = new List<(double Score, string Col, string Src)>();
        foreach (var c in table.Columns)
        {
            if (mapping[c.Name] is not null || !refs.TryGetValue(c.Name, out var r)) continue;
            foreach (var s in source.Columns)
            {
                if (used.Contains(s.Name) || !ContractMatcher.Compatible(c.Type, s.Kind)) continue;
                var pc = profile.Columns.FirstOrDefault(x => string.Equals(x.Name, s.Name, StringComparison.OrdinalIgnoreCase));
                if (pc is null) continue;
                var sc = Similarity(c.Type, pc, r);
                if (sc >= MinScore) pairs.Add((sc, c.Name, s.Name));
            }
        }
        foreach (var p in pairs.OrderByDescending(p => p.Score))
        {
            if (mapping[p.Col] is not null || used.Contains(p.Src)) continue;
            mapping[p.Col] = p.Src; used.Add(p.Src);
        }
        return mapping;
    }

    internal static double Similarity(string contractType, ProfiledColumn cand, Reference r)
    {
        var best = 0.0;
        foreach (var rc in r.Columns)
            best = Math.Max(best, contractType == "text" || (cand.Kind == "text" && rc.Kind == "text")
                ? TextScore(ValuesOf(cand), ValuesOf(rc)) : RangeScore(cand, rc));
        if (r.Values.Count > 0 && cand.Kind == "text") best = Math.Max(best, TextScore(ValuesOf(cand), r.Values));
        return best;
    }

    private static List<string> ValuesOf(ProfiledColumn c) =>
        c.TopValues?.Select(v => v.Value).Where(v => !string.IsNullOrWhiteSpace(v)).ToList() ?? new();

    /// <summary>تشابه قيم نصية: نسبة المشترك، أو تشابه الشكل حين يكون مميِّزًا (فيه أرقام أو رموز).</summary>
    internal static double TextScore(IReadOnlyList<string> a, IReadOnlyList<string> b)
    {
        if (a.Count == 0 || b.Count == 0) return 0;
        var na = a.Select(Norm).ToHashSet();
        var nb = b.Select(Norm).ToHashSet();
        var common = na.Count(nb.Contains);
        var overlap = (double)common / Math.Min(na.Count, nb.Count);
        var sa = a.Select(Shape).Where(Distinctive).ToHashSet();
        var sb = b.Select(Shape).Where(Distinctive).ToHashSet();
        var shape = sa.Count == 0 || sb.Count == 0 ? 0 : (double)sa.Count(sb.Contains) / Math.Min(sa.Count, sb.Count);
        return Math.Max(overlap, 0.8 * shape);
    }

    private static string Norm(string v) => v.Trim().ToLowerInvariant();

    /// <summary>شكل القيمة: الحروف اللاتينية a، العربية ع، كل تتابع أرقام 9، والرموز كما هي.</summary>
    internal static string Shape(string v)
    {
        var sb = new StringBuilder();
        foreach (var ch in v.Trim())
        {
            char m = char.IsDigit(ch) ? '9' : ch is >= '؀' and <= 'ۿ' ? 'ع' : char.IsLetter(ch) ? 'a' : ch;
            if (m is 'a' or 'ع' or '9' && sb.Length > 0 && sb[^1] == m) continue;
            sb.Append(m);
        }
        return sb.ToString();
    }

    private static bool Distinctive(string shape) => shape.Contains('9') || shape.Any(ch => ch is not ('a' or 'ع' or ' '));

    /// <summary>تقارب مدى رقمين أو تاريخين: طول التداخل على طول الاتحاد (الأرقام على مقياس لوغاريتمي).</summary>
    internal static double RangeScore(ProfiledColumn a, ProfiledColumn b)
    {
        if (!Range(a, out var a0, out var a1) || !Range(b, out var b0, out var b1)) return 0;
        var lo = Math.Max(a0, b0); var hi = Math.Min(a1, b1);
        var span = Math.Max(a1, b1) - Math.Min(a0, b0);
        if (span <= 0) return a0 == b0 ? 1 : 0;
        return Math.Max(0, hi - lo) / span;
    }

    private static bool Range(ProfiledColumn c, out double lo, out double hi)
    {
        lo = hi = 0;
        if (c.Kind == "date")
        {
            if (!DateTime.TryParse(c.Min, CultureInfo.InvariantCulture, DateTimeStyles.None, out var d0)
                || !DateTime.TryParse(c.Max, CultureInfo.InvariantCulture, DateTimeStyles.None, out var d1)) return false;
            lo = d0.ToOADate(); hi = d1.ToOADate() + 1; return true;
        }
        if (!double.TryParse(c.Min, NumberStyles.Any, CultureInfo.InvariantCulture, out var n0)
            || !double.TryParse(c.Max, NumberStyles.Any, CultureInfo.InvariantCulture, out var n1)) return false;
        lo = Log(n0); hi = Log(n1) + 0.01; return true;
    }

    private static double Log(double x) => Math.Sign(x) * Math.Log10(1 + Math.Abs(x));
}
