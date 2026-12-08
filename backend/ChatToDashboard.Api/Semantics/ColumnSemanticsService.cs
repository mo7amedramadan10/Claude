using System.Text;
using System.Text.Json;
using System.Text.Json.Nodes;
using ChatToDashboard.Api.Build;
using ChatToDashboard.Api.Llm;
using ChatToDashboard.Api.Sources;

namespace ChatToDashboard.Api.Semantics;

/// <summary>
/// يفهم جدولًا مرفوعًا مرة واحدة (المرحلة أ من طبقة المعنى): يبني ملف تعريف الجدول (الأعمدة
/// والقيم والعينة)، ثم تخمين حتمي من أسماء الأعمدة (<see cref="ConceptCatalog.GuessFromName"/>)،
/// ثم نداء واحد للموديل بلا أدوات يربط كل عمود بمفهوم من القاموس مع ثقة وخريطة قيم (حالة
/// «مفتوحة» = open). النتيجة تُحفظ في <see cref="ColumnSemanticsStore"/> ولا تلمس ما أكّده
/// المستخدم. يعمل في الخلفية بعد الرفع فلا يؤخّر الحفظ، ويُستدعى يدويًا من واجهة المصادر.
/// </summary>
public class ColumnSemanticsService
{
    private static readonly JsonSerializerOptions JsonOptions = new() { PropertyNameCaseInsensitive = true };

    private readonly ColumnSemanticsStore _store;
    private readonly DataProfileService _profiles;
    private readonly AnalyticsTools _tools;
    private readonly LlmRouter _router;
    private readonly ConceptPriorStore _priors;
    private readonly ILogger<ColumnSemanticsService> _logger;

    public ColumnSemanticsService(
        ColumnSemanticsStore store, DataProfileService profiles, AnalyticsTools tools, LlmRouter router,
        ConceptPriorStore priors, ILogger<ColumnSemanticsService> logger)
    {
        _priors = priors;
        _store = store;
        _profiles = profiles;
        _tools = tools;
        _router = router;
        _logger = logger;
    }

    /// <summary>يشغّل التحليل بلا انتظار (بعد الرفع) ويسجّل أي فشل بدل أن يُسقط الطلب.</summary>
    public void AnalyzeInBackground(string? entityId, string? tableName)
    {
        if (string.IsNullOrWhiteSpace(entityId) || string.IsNullOrWhiteSpace(tableName))
        {
            _logger.LogWarning("لم يُشغَّل تحليل المعاني للجدول {Table}: لا مشروع محدد", tableName);
            return;
        }
        _ = RunAnalysisAsync(entityId, tableName);
    }

    /// <summary>الجداول قيد التحليل الآن (مفتاح المشروع|الجدول) — تمنع تشغيل التحليل نفسه مرتين من الرفع
    /// وقائمة المعاني وبناء اللوحة في وقت واحد.</summary>
    private readonly Dictionary<string, Task> _inFlight = new(StringComparer.OrdinalIgnoreCase);
    /// <summary>حد التوازي لنداءات الموديل في التحليل الخلفي على مستوى التطبيق.</summary>
    private readonly SemaphoreSlim _gate = new(3);

    /// <summary>آخر فشل لنداء الموديل لكل جدول (المشروع|الجدول ← الوقت والسبب) — يُعرض للمستخدم بدل
    /// أن يبدو الجدول «غير محلَّل» بلا تفسير، ويمنع إعادة المحاولة التلقائية قبل <see cref="RetryAfter"/>.</summary>
    private readonly Dictionary<string, (DateTime At, string Message)> _failures = new(StringComparer.OrdinalIgnoreCase);
    public static readonly TimeSpan RetryAfter = TimeSpan.FromMinutes(10);

    public record AnalysisFailure(DateTime At, string Message);

    /// <summary>سبب آخر فشل للتحليل الآلي لهذا الجدول، أو null إن لم يفشل (أو نجح بعده).</summary>
    public AnalysisFailure? GetFailure(string? entityId, string tableName)
    {
        lock (_failures) return _failures.TryGetValue(entityId + "|" + tableName, out var f) ? new AnalysisFailure(f.At, f.Message) : null;
    }

    private void SetFailure(string entityId, string tableName, string? message)
    {
        var key = entityId + "|" + tableName;
        lock (_failures) { if (message is null) _failures.Remove(key); else _failures[key] = (DateTime.UtcNow, message); }
    }

    private bool RecentlyFailed(string? entityId, string tableName)
    {
        var f = GetFailure(entityId, tableName);
        return f is not null && DateTime.UtcNow - f.At < RetryAfter;
    }

    /// <summary>يشغّل تحليل جدول واحد في مهمة خلفية مع منع التكرار وحد التوازي، ويعيد مهمته
    /// (أو null إن كان الجدول نفسه قيد التحليل بالفعل).</summary>
    private Task? RunAnalysisAsync(string entityId, string tableName)
    {
        var key = entityId + "|" + tableName;
        // جدول قيد التحليل بالفعل (رُفع للتو مثلًا) يعيد مهمته نفسها فينتظرها من يحتاج نتيجته، بلا تشغيل ثانٍ.
        lock (_inFlight)
        {
            if (_inFlight.TryGetValue(key, out var running)) return running;
            var task = Task.Run(async () =>
            {
                await _gate.WaitAsync();
                try { await AnalyzeTableAsync(entityId, tableName, CancellationToken.None); }
                catch (Exception ex) { _logger.LogWarning(ex, "فشل تحليل معاني الجدول {Table}", tableName); }
                finally { _gate.Release(); lock (_inFlight) { _inFlight.Remove(key); } }
            });
            _inFlight[key] = task;
            return task;
        }
    }

    /// <summary>الجداول التي لم يُنتج لها الموديل أو المستخدم أي صف بعد (لم تُحلَّل، أو تخمينات أسماء فقط
    /// لأن نداء الموديل فشل) — تشمل جداول الأنظمة الخارجية التي لا تمر بمسار الرفع.</summary>
    public async Task<IReadOnlyList<string>> UnanalyzedTablesAsync(string? entityId, IEnumerable<string> tables, CancellationToken ct = default)
    {
        if (string.IsNullOrWhiteSpace(entityId)) return Array.Empty<string>();
        var analyzed = (await _store.ListForEntityAsync(entityId, ct))
            .Where(r => r.Source is SemanticSources.Ai or SemanticSources.User)
            .Select(r => r.TableName).ToHashSet(StringComparer.OrdinalIgnoreCase);
        return tables.Where(t => !analyzed.Contains(t)).ToList();
    }

    /// <summary>يضمن تحليل كل الجداول المعطاة قبل بناء لوحة: يشغّل التحليل لغير المحلَّلة (بتوازٍ محدود)
    /// وينتظر حتى <paramref name="budget"/>؛ ما لا يكتمل في المهلة يستمر في الخلفية ويُفيد البناء التالي.
    /// جدول قيد التحليل بالفعل (من رفع أو نداء سابق) لا يُعاد تشغيله. يعيد عدد ما اكتمل داخل المهلة.</summary>
    public async Task<int> EnsureAnalyzedAsync(string? entityId, IEnumerable<string> tables, TimeSpan budget, CancellationToken ct = default)
    {
        var pending = (await UnanalyzedTablesAsync(entityId, tables, ct)).Where(t => !RecentlyFailed(entityId, t)).ToList();
        if (pending.Count == 0) return 0;
        var tasks = pending.Select(t => RunAnalysisAsync(entityId!, t)).Where(t => t is not null).Select(t => t!).ToList();
        if (tasks.Count == 0) return 0;
        var all = Task.WhenAll(tasks);
        var finished = await Task.WhenAny(all, Task.Delay(budget, ct)) == all;
        if (!finished && budget > TimeSpan.Zero) _logger.LogInformation("تحليل المعاني لم يكتمل خلال المهلة لـ{Count} جدول — يستمر في الخلفية", tasks.Count);
        return tasks.Count(t => t.IsCompleted);
    }

    /// <summary>يحلّل الجدول ويحفظ النتيجة، ويعيد الصفوف المحفوظة. القاعدة الحتمية وحدها عندما
    /// لا يتوفر مزوّد يدعم النداء المرحلي أو يفشل النداء.</summary>
    public async Task<IReadOnlyList<ColumnSemantic>> AnalyzeTableAsync(string entityId, string tableName, CancellationToken ct = default)
    {
        var profile = await _profiles.ProfileOneAsync(tableName, entityId, ct);
        if (profile is null) throw new InvalidOperationException($"الجدول {tableName} غير موجود.");

        var rows = new List<ColumnSemantic>();
        var priors = await _priors.LookupManyAsync(profile.Columns.Select(c => c.Name), ct);
        foreach (var c in profile.Columns)
        {
            // التعلّم العابر للعملاء أولًا (اسم مُوحَّد سبق تأكيده)، ثم المرادفات.
            (string Concept, double Confidence)? prior = priors.TryGetValue(c.Name, out var p) ? p : null;
            var guess = ConceptCatalog.GuessFromName(c.Name);
            var concept = prior?.Concept ?? guess?.Concept.Id;
            var confidence = prior?.Confidence ?? guess?.Confidence ?? 0.2;
            rows.Add(new ColumnSemantic
            {
                EntityId = entityId, TableName = tableName, ColumnName = c.Name,
                Concept = concept, Role = ConceptCatalog.Find(concept)?.Role ?? RoleFromKind(c.Kind),
                Confidence = confidence, Source = SemanticSources.Rule,
                Note = prior is not null ? "اسم سبق ربطه بهذا المفهوم في ملفات أخرى." : guess is null ? null : "تخمين من اسم العمود.",
            });
        }

        try
        {
            var resolved = await _router.ResolveSemanticsStagedAsync(ct);
            if (resolved is null) SetFailure(entityId, tableName, "التحليل الآلي معطَّل من «الإعدادات» (نموذج تحليل معاني الأعمدة) — اختر موديلًا له ثم أعد التحليل.");
            else
            {
                await RefineWithModelAsync(resolved.Value.Llm, entityId, profile, rows, ct, resolved.Value.Model);
                SetFailure(entityId, tableName, rows.Any(r => r.Source == SemanticSources.Ai) ? null
                    : "رد الموديل لم يحتوِ على أعمدة الجدول (لم يُفهم الرد).");
            }
        }
        catch (OperationCanceledException) when (ct.IsCancellationRequested) { throw; }
        catch (Exception ex)
        {
            _logger.LogWarning(ex, "تعذّر تحليل معاني {Table} بالموديل — اعتُمد التخمين الحتمي", tableName);
            SetFailure(entityId, tableName, Describe(ex));
        }

        await _store.UpsertAnalyzedAsync(rows, ct);
        // نتيجة موديل واثقة تُسجَّل كسابقة (الاسم المُوحَّد فقط، لا بيانات).
        foreach (var r in rows.Where(r => r.Source == SemanticSources.Ai && r.Concept is not null && r.Confidence >= 0.9))
            await _priors.RecordAsync(r.ColumnName, r.Concept!, byUser: false, ct);
        return await _store.ListForTableAsync(entityId, tableName, ct);
    }

    /// <summary>تأكيد المستخدم يُحفظ للمشروع ويُسجَّل سابقةً أقوى من أي نتيجة موديل.</summary>
    public async Task SetByUserAsync(string entityId, string tableName, string columnName, string? concept, string role,
        string? unit, string? valueMapJson, CancellationToken ct = default)
    {
        await _store.SetByUserAsync(entityId, tableName, columnName, concept, role, unit, valueMapJson, ct);
        if (concept is not null) await _priors.RecordAsync(columnName, concept, byUser: true, ct);
    }

    private async Task RefineWithModelAsync(IStagedLlm llm, string entityId, ProfiledTable profile, List<ColumnSemantic> rows, CancellationToken ct, string? modelOverride = null)
    {
        var system = """
            أنت محلل بيانات تربط أعمدة جدول مرفوع بمفاهيم تحليلية من قاموس ثابت. لكل عمود اختر المفهوم
            الأقرب من القاموس أدناه (أو null إن لم يطابق أي مفهوم — عمود مساعد أو غامض)، ودوره، ووحدته إن
            كانت مالية أو زمنية، وثقتك من 0 إلى 1، وسببًا قصيرًا بالعربية. استدل من اسم العمود **وقيمه
            وعينة الصفوف معًا** لا من الاسم وحده: عمود Status قيمه «مفتوحة/مكسوبة/خاسرة» هو deal_status
            ولو كان اسمه مبهمًا. عند مفهوم له قيم قياسية، اربط كل قيمة من قيم العميل بقيمة قياسية في
            valueMap (قيمة العميل → القياسية)؛ اترك ما لا يطابق.
            قواعد: لا تخترع مفهومًا خارج القاموس؛ معرّفات السجلات record_id؛ الأعمدة النصية الحرة name.
            الرد كائن JSON واحد: {"columns": [{"column": "اسم العمود حرفيًا", "concept": "id أو null", "role": "measure|dimension|time|identifier|text|flag", "unit": "اختياري", "confidence": 0.0, "valueMap": {"قيمة": "قياسية"} أو null, "note": "..."}]}

            # القاموس
            """ + ConceptCatalog.ToPromptText();

        var user = new StringBuilder().AppendLine("# الجدول").AppendLine(new DataProfile(new[] { profile }).ToPromptText(9000))
            .AppendLine().AppendLine("# التخمين الأولي من الأسماء (راجعه وصحّحه)")
            .AppendLine(string.Join("\n", rows.Select(r => $"- {r.ColumnName}: {r.Concept ?? "null"} ({r.Confidence:0.0})")))
            .ToString();

        var selection = new SourceSelection { SystemsUnset = true, FilesUnset = true, EntityId = entityId, IsAdmin = true };
        var context = await _tools.DescribeSourcesAsync(selection, ct);
        var call = new StagedCall($"[معاني] {profile.SourceName ?? profile.Table}", system, user, null, context, 2, false, null, modelOverride);
        var result = await llm.RunStagedAsync(call, ct);

        var byName = rows.ToDictionary(r => r.ColumnName, StringComparer.OrdinalIgnoreCase);
        foreach (var node in result.Json["columns"] as JsonArray ?? new JsonArray())
        {
            if (node is not JsonObject o) continue;
            var column = Str(o, "column");
            if (column is null || !byName.TryGetValue(column, out var row)) continue;
            var concept = Str(o, "concept");
            if (concept is not null && !ConceptCatalog.IsKnown(concept)) concept = null; // لا نثق بمفهوم خارج القاموس
            row.Concept = concept;
            var role = Str(o, "role");
            row.Role = role is ConceptRoles.Measure or ConceptRoles.Dimension or ConceptRoles.Time or ConceptRoles.Identifier or ConceptRoles.Text or ConceptRoles.Flag
                ? role : ConceptCatalog.Find(concept)?.Role ?? row.Role;
            row.Unit = Str(o, "unit");
            row.Confidence = o["confidence"] is JsonValue cv && cv.TryGetValue<double>(out var conf) ? Math.Clamp(conf, 0, 1) : row.Confidence;
            row.ValueMapJson = o["valueMap"] is JsonObject vm && vm.Count > 0 ? vm.ToJsonString() : null;
            row.Note = Str(o, "note");
            row.Source = SemanticSources.Ai;
        }
    }

    /// <summary>وصف قصير لخطأ نداء الموديل يصلح للعرض (أعمق استثناء داخلي، بلا تتبّع).</summary>
    private static string Describe(Exception ex)
    {
        while (ex.InnerException is not null) ex = ex.InnerException;
        var msg = ex.Message.Trim();
        return msg.Length > 240 ? msg[..240] + "…" : msg;
    }

    /// <summary>ملاحظات المعنى لكل عمود في المشروع، لتُلحَق بملف تعريف البيانات في نداءات البناء:
    /// «الإيراد (revenue)» أو مع خريطة القيم «حالة الصفقة (deal_status): مفتوحة=open، مكسوبة=won».</summary>
    public async Task<IReadOnlyDictionary<(string Table, string Column), string>> GetPromptNotesAsync(string? entityId, CancellationToken ct = default)
    {
        var notes = new Dictionary<(string, string), string>();
        if (string.IsNullOrWhiteSpace(entityId)) return notes;
        foreach (var s in await _store.ListForEntityAsync(entityId, ct))
        {
            var concept = ConceptCatalog.Find(s.Concept);
            if (concept is null || s.Confidence < 0.4) continue;
            var text = $"{concept.Label} ({concept.Id})";
            if (s.ValueMapJson is { Length: > 2 })
            {
                try
                {
                    var map = JsonSerializer.Deserialize<Dictionary<string, string>>(s.ValueMapJson, JsonOptions);
                    if (map is { Count: > 0 }) text += ": " + string.Join("، ", map.Select(kv => $"{kv.Key}={kv.Value}"));
                }
                catch (JsonException) { }
            }
            notes[(s.TableName, s.ColumnName)] = text;
        }
        return notes;
    }

    private static string RoleFromKind(string kind) => kind switch
    {
        "number" => ConceptRoles.Measure, "date" => ConceptRoles.Time, _ => ConceptRoles.Dimension,
    };

    private static string? Str(JsonObject o, string key) =>
        o[key] is JsonValue v && v.TryGetValue<string>(out var s) && !string.IsNullOrWhiteSpace(s) ? s.Trim() : null;
}
