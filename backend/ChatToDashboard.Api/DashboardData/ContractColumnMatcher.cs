using System.Globalization;
using System.Text;
using System.Text.Json.Nodes;
using ChatToDashboard.Api.Build;
using ChatToDashboard.Api.Llm;
using ChatToDashboard.Api.Sources;
using ChatToDashboard.Api.Templates;

namespace ChatToDashboard.Api.DashboardData;

/// <summary>
/// ربط أعمدة جدول في صفحة بيانات النموذج بأعمدة ملف المصدر بمساعدة الموديل: يرى الموديل لكل عمود مصدر نوعه ومعناه
/// و<b>عيّنة من قيمه</b> لا اسمه فحسب (فيعرف أن «Owner» فيه أسماء جهات فهو «الجهة المالكة» لا «مدير الحساب»).
/// الموديل يختار أعمدة فقط ولا يكتب جملًا؛ وكل اختيار يُتحقَّق منه: الجدول من المرشّحين، والعمود موجود فيه، ونوعه مناسب،
/// وكل عمود مصدر لعمود عقد واحد. أي فشل أو رد غير صالح يعود للاقتراح الحتمي (<see cref="ContractMatcher.Suggest"/>).
/// </summary>
public class ContractColumnMatcher
{
    /// <summary>أقصى عدد ملفات مرشّحة تُعرض على الموديل لجدول واحد (الأعلى مطابقةً حتمية أولًا).</summary>
    internal const int MaxCandidates = 5;
    private const int MaxValuesShown = 8;

    private readonly LlmRouter _router;
    private readonly AnalyticsTools _tools;
    private readonly DataProfileService _profiles;
    private readonly ILogger<ContractColumnMatcher> _logger;

    public ContractColumnMatcher(LlmRouter router, AnalyticsTools tools, DataProfileService profiles, ILogger<ContractColumnMatcher> logger)
    {
        _router = router; _tools = tools; _profiles = profiles; _logger = logger;
    }

    /// <summary>
    /// اقتراح الربط لجدول عقد. <paramref name="profileCache"/> يُشارَك بين جداول العقد في البناء الواحد حتى لا يُفحص الملف مرتين.
    /// يعيد الاقتراح وتحذيرًا إن تعذّر الموديل (عندها الاقتراح حتمي).
    /// </summary>
    public async Task<(ContractSuggestion Suggestion, string? Warning)> SuggestAsync(string label, string? entityId,
        TemplateDataTable table, IReadOnlyList<ContractSourceTable> candidates, Dictionary<string, ProfiledTable?> profileCache, CancellationToken ct)
    {
        var fallback = ContractMatcher.Suggest(table, candidates);
        if (candidates.Count == 0) return (fallback, null);
        try
        {
            var resolved = await _router.ResolveSemanticsStagedAsync(ct);
            if (resolved is null) return (fallback, null);

            var shown = candidates
                .Select((c, i) => (c, i, n: ContractMatcher.MapColumns(table, c).Matched))
                .OrderByDescending(x => x.n).ThenBy(x => x.i).Take(MaxCandidates).Select(x => x.c).ToList();
            var profiles = new List<(ContractSourceTable Src, ProfiledTable? Profile)>();
            foreach (var c in shown)
            {
                if (!profileCache.TryGetValue(c.Table, out var p))
                {
                    try { p = await _profiles.ProfileOneAsync(c.Table, entityId, ct); }
                    catch (Exception ex) when (ex is not OperationCanceledException) { _logger.LogWarning(ex, "تعذّر فحص «{Table}» لربط الأعمدة", c.Table); p = null; }
                    profileCache[c.Table] = p;
                }
                profiles.Add((c, p));
            }

            var selection = new SourceSelection { SystemsUnset = true, FilesUnset = true, EntityId = entityId, IsAdmin = true };
            var context = await _tools.DescribeSourcesAsync(selection, ct);
            var call = new StagedCall($"[ربط الأعمدة] {label}", SystemPrompt, BuildPrompt(table, profiles), null, context, 2, false, null, resolved.Value.Model);
            var result = await resolved.Value.Llm.RunStagedAsync(call, ct);
            var parsed = Parse(result.Json, table, shown);
            return (parsed ?? fallback, null);
        }
        catch (OperationCanceledException) when (ct.IsCancellationRequested) { throw; }
        catch (Exception ex)
        {
            _logger.LogWarning(ex, "تعذّر ربط أعمدة {Label} بالموديل", label);
            return (fallback, "تعذّر ربط الأعمدة بالموديل فرُبطت بالأسماء فقط — راجع الربط في «🗄️ البيانات».");
        }
    }

    /// <summary>
    /// ربط ملف <b>إضافي</b> لجدول مربوط سلفًا بملف أو أكثر: الموديل يرى قيم الملف الجديد ومعها كيف رُبط كل عمود في الملفات
    /// السابقة وقيمه (مرجع)، فيختار العمود الذي يحمل المعنى نفسه ولو اختلف الاسم واللغة. بلا موديل أو عند فشله: الأسماء ثم
    /// مطابقة القيم الحتمية (<see cref="ContractValueMatch"/>). يعيد الربط وتحذيرًا إن تعذّر الموديل.
    /// </summary>
    public async Task<(Dictionary<string, string?> Mapping, string? Warning)> SuggestExtraAsync(string label, string? entityId,
        TemplateDataTable table, ContractSourceTable source, IReadOnlyList<(ContractSourceTable Src, Dictionary<string, string?> Mapping)> references,
        CancellationToken ct)
    {
        async Task<ProfiledTable?> Profile(string t)
        {
            try { return await _profiles.ProfileOneAsync(t, entityId, ct); }
            catch (Exception ex) when (ex is not OperationCanceledException) { _logger.LogWarning(ex, "تعذّر فحص «{Table}» لربط الأعمدة", t); return null; }
        }
        var profile = await Profile(source.Table);
        var refProfiles = new List<(ContractSourceTable Src, Dictionary<string, string?> Mapping, ProfiledTable? Profile)>();
        foreach (var r in references) refProfiles.Add((r.Src, r.Mapping, await Profile(r.Src.Table)));

        var refs = new Dictionary<string, ContractValueMatch.Reference>(StringComparer.Ordinal);
        foreach (var c in table.Columns)
        {
            var cols = refProfiles.Select(r => r.Mapping.TryGetValue(c.Name, out var m) && m is not null
                    ? r.Profile?.Columns.FirstOrDefault(x => string.Equals(x.Name, m, StringComparison.OrdinalIgnoreCase)) : null)
                .Where(x => x is not null).Cast<ProfiledColumn>().ToList();
            var vals = c.Values ?? new List<string>();
            if (cols.Count > 0 || vals.Count > 0) refs[c.Name] = new(cols, vals);
        }
        var fallback = ContractValueMatch.Complete(table, source, profile, ContractMatcher.MapColumns(table, source).Mapping, refs);

        try
        {
            var resolved = await _router.ResolveSemanticsStagedAsync(ct);
            if (resolved is null) return (fallback, null);
            var selection = new SourceSelection { SystemsUnset = true, FilesUnset = true, EntityId = entityId, IsAdmin = true };
            var context = await _tools.DescribeSourcesAsync(selection, ct);
            var prompt = BuildPrompt(table, new[] { (source, profile) }) + BuildReferences(table, refProfiles);
            var call = new StagedCall($"[ربط الأعمدة] {label} — مصدر إضافي", SystemPrompt + ExtraRule, prompt, null, context, 2, false, null, resolved.Value.Model);
            var result = await resolved.Value.Llm.RunStagedAsync(call, ct);
            var parsed = ParseExtra(result.Json, table, source);
            return (parsed ?? fallback, null);
        }
        catch (OperationCanceledException) when (ct.IsCancellationRequested) { throw; }
        catch (Exception ex)
        {
            _logger.LogWarning(ex, "تعذّر ربط أعمدة {Label} بالموديل", label);
            return (fallback, "تعذّر ربط الأعمدة بالموديل فرُبطت بالأسماء والقيم — راجع الربط.");
        }
    }

    internal const string ExtraRule = """

        هذا ملف إضافي لجدول مربوط سلفًا بملفات أخرى: قسم «# المرجع» يذكر لكل عمود في النموذج العمود الذي رُبط به في الملفات السابقة
        وقيمه. اختر من الملف الجديد العمود الذي يحمل البيانات نفسها (قيم مشتركة، أو صيغة القيم نفسها مثل ORD-1 وORD-1001، أو مدى أرقام
        وتواريخ متقارب) حتى لو اختلف الاسم أو اللغة. الملف هنا هو الملف الوحيد المعروض فاكتب معرّفه في "file".
        """;

    internal static string BuildReferences(TemplateDataTable table,
        IReadOnlyList<(ContractSourceTable Src, Dictionary<string, string?> Mapping, ProfiledTable? Profile)> refs)
    {
        if (refs.Count == 0) return "";
        var sb = new StringBuilder("# المرجع: كيف رُبطت أعمدة النموذج في الملفات السابقة\n");
        foreach (var c in table.Columns)
        {
            var parts = new List<string>();
            foreach (var r in refs)
            {
                if (!r.Mapping.TryGetValue(c.Name, out var m) || m is null) continue;
                var pc = r.Profile?.Columns.FirstOrDefault(x => string.Equals(x.Name, m, StringComparison.OrdinalIgnoreCase));
                var sample = SampleOf(pc, r.Profile, m);
                parts.Add($"«{m}» في «{r.Src.Name}»" + (sample.Length > 0 ? $" — {sample}" : ""));
            }
            if (parts.Count > 0) sb.AppendLine($"- «{c.Name}» ← " + string.Join("؛ ", parts));
        }
        return sb.ToString();
    }

    /// <summary>رد الموديل لملف إضافي: الملف معروف سلفًا، فلا حد أدنى لعدد الأعمدة ولا يُرفض الرد لاسم الملف.</summary>
    internal static Dictionary<string, string?>? ParseExtra(JsonObject? json, TemplateDataTable table, ContractSourceTable source)
    {
        if (json?["columns"] is not JsonObject answers) return null;
        var mapping = table.Columns.ToDictionary(c => c.Name, _ => (string?)null);
        var used = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
        foreach (var c in table.Columns)
        {
            var a = answers[c.Name] is JsonValue av && av.TryGetValue<string>(out var s) && !string.IsNullOrWhiteSpace(s) ? s.Trim() : null;
            if (a is null) continue;
            var col = source.Columns.FirstOrDefault(x => string.Equals(x.Name, a, StringComparison.OrdinalIgnoreCase));
            if (col is null || !ContractMatcher.Compatible(c.Type, col.Kind) || !used.Add(col.Name)) continue;
            mapping[c.Name] = col.Name;
        }
        return mapping.Values.Any(v => v is not null) ? mapping : null;
    }

    internal const string SystemPrompt = """
        تربط أعمدة جدول في «صفحة بيانات» نموذج لوحة بأعمدة ملف بيانات العميل. لكل عمود في جدول النموذج اختر عمود الملف الذي
        يحمل المعنى نفسه، معتمدًا على <قيم> العمود وعيّنته أكثر من اسمه: عمود اسمه Owner وقيمه أسماء جهات أو شركات هو «الجهة»
        لا «مدير الحساب»، وعمود قيمه أسماء أشخاص هو الشخص المسؤول. انتبه لنوع العمود (رقم/تاريخ/نص) وللقيم المعتمدة في النموذج
        إن وُجدت: عمود الملف يحمل المعنى نفسه حتى لو كانت قيمه بلغة أخرى أو بصيغة مختلفة.
        القواعد: اختر ملفًا واحدًا (أنسب الملفات لهذا الجدول كله) أو null إن لم يصلح أي ملف. كل عمود في الملف يُربط بعمود واحد على
        الأكثر في النموذج. لا تربط عمودًا لمجرد تشابه الاسم إن كانت قيمه لا تناسب المعنى، واترك العمود null إن لم يوجد له مقابل حقيقي.
        اكتب أسماء الأعمدة حرفيًا كما وردت.
        الرد كائن JSON واحد: {"file": "معرّف الملف حرفيًا أو null", "columns": {"عمود النموذج": "عمود الملف أو null"}}
        """;

    internal static string BuildPrompt(TemplateDataTable table, IReadOnlyList<(ContractSourceTable Src, ProfiledTable? Profile)> candidates)
    {
        var sb = new StringBuilder();
        sb.AppendLine($"# جدول النموذج «{table.Name}»" + (string.IsNullOrWhiteSpace(table.Grain) ? "" : $" — كل صف: {table.Grain}"));
        foreach (var c in table.Columns)
        {
            sb.Append($"- «{c.Name}» ({TypeAr(c.Type)})");
            if (!string.IsNullOrWhiteSpace(c.Note)) sb.Append($": {c.Note}");
            if (c.Values is { Count: > 0 }) sb.Append($" — قيمه المعتمدة: {string.Join(" | ", c.Values)}");
            sb.AppendLine();
        }
        sb.AppendLine();
        foreach (var (src, profile) in candidates)
        {
            sb.AppendLine($"# ملف «{src.Name}» — المعرّف: {src.Table}" + (profile is { RowCount: >= 0 } ? $" ({profile.RowCount} صف)" : ""));
            foreach (var col in src.Columns)
            {
                sb.Append($"- «{col.Name}» ({TypeAr(col.Kind)})");
                if (!string.IsNullOrWhiteSpace(col.Concept)) sb.Append($" [معناه: {Semantics.ConceptCatalog.Find(col.Concept)?.Label ?? col.Concept}]");
                var pc = profile?.Columns.FirstOrDefault(x => string.Equals(x.Name, col.Name, StringComparison.OrdinalIgnoreCase));
                var sample = SampleOf(pc, profile, col.Name);
                if (sample.Length > 0) sb.Append(" — " + sample);
                sb.AppendLine();
            }
            sb.AppendLine();
        }
        return sb.ToString();
    }

    private static string SampleOf(ProfiledColumn? pc, ProfiledTable? profile, string name)
    {
        if (pc is not null)
        {
            if (pc.TopValues is { Count: > 0 })
                return (pc.HighCardinality ? "أمثلة (قيم كثيرة): " : "قيمه: ") + string.Join(" | ", pc.TopValues.Take(MaxValuesShown).Select(v => Cut(v.Value)));
            if (pc.Min is not null || pc.Max is not null) return $"من {pc.Min} إلى {pc.Max}";
        }
        var vals = profile?.SampleRows.Select(r => r.TryGetValue(name, out var v) ? v : null).Where(v => !string.IsNullOrWhiteSpace(v)).Select(v => Cut(v!)).Distinct().ToList();
        return vals is { Count: > 0 } ? "أمثلة: " + string.Join(" | ", vals) : "";
    }

    private static string Cut(string v) => v.Length > 40 ? v[..40] + "…" : v;

    private static string TypeAr(string kind) => kind switch
    {
        "number" or "integer" => "رقم",
        "date" => "تاريخ",
        _ => "نص",
    };

    /// <summary>
    /// يحوّل رد الموديل إلى اقتراح بعد التحقق. يعيد null (فيُستخدم الحتمي) إن كان الرد غير مفهوم أو اختار ملفًا خارج المرشّحين.
    /// ملف null من الموديل = لا مصدر. ويُشترط الحد الأدنى نفسه للحتمي حتى لا يصير ملف بعمود مشترك واحد مصدرًا.
    /// </summary>
    internal static ContractSuggestion? Parse(JsonObject? json, TemplateDataTable table, IReadOnlyList<ContractSourceTable> candidates)
    {
        if (json is null || !json.ContainsKey("file")) return null;
        var empty = new ContractSuggestion(null, table.Columns.ToDictionary(c => c.Name, _ => (string?)null), 0);
        var file = json["file"] is JsonValue fv && fv.TryGetValue<string>(out var f) && !string.IsNullOrWhiteSpace(f) ? f.Trim() : null;
        if (file is null) return empty;
        var src = candidates.FirstOrDefault(c => string.Equals(c.Table, file, StringComparison.OrdinalIgnoreCase))
            ?? candidates.FirstOrDefault(c => string.Equals(c.Name, file, StringComparison.OrdinalIgnoreCase));
        if (src is null) return null;

        var answers = json["columns"] as JsonObject;
        var mapping = table.Columns.ToDictionary(c => c.Name, _ => (string?)null);
        var used = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
        foreach (var c in table.Columns)
        {
            var a = answers?[c.Name] is JsonValue av && av.TryGetValue<string>(out var s) && !string.IsNullOrWhiteSpace(s) ? s.Trim() : null;
            if (a is null) continue;
            var col = src.Columns.FirstOrDefault(x => string.Equals(x.Name, a, StringComparison.OrdinalIgnoreCase));
            if (col is null || !ContractMatcher.Compatible(c.Type, col.Kind) || !used.Add(col.Name)) continue;
            mapping[c.Name] = col.Name;
        }
        var matched = mapping.Count(kv => kv.Value is not null);
        if (matched < ContractMatcher.MinMatches(table.Columns.Count)) return empty;
        return new ContractSuggestion(src.Table, mapping, matched);
    }
}
