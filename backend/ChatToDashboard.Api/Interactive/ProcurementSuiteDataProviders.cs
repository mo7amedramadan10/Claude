using System.Globalization;
using System.Text.Json;
using static ChatToDashboard.Api.Interactive.InteractiveRowHelpers;

namespace ChatToDashboard.Api.Interactive;

/// <summary>
/// موفّرو البيانات الحقيقية للنماذج التفاعلية الخمسة الأولى (الشبكات الثلاث، سير عمل المشتريات، منصة المشتريات) — كانت
/// مسجّلة بموفّر فارغ (<see cref="StubInteractiveDataProvider"/>) فلا تُبنى لها لوحة ولا صفحة بيانات. المبدأ نفسه في باقي
/// الموفّرين: أقل عدد من الجداول الخام على مستوى السجل، وكل الحسابات (الحالات، الأعمار، التدفقات، الأيام) مشتقة هنا.
/// الأيام تُحسب نسبةً إلى أول يوم في أول شهر ضمن نافذة آخر 12 شهرًا حتى أحدث تاريخ في البيانات («اليوم»)، وأسماء الأشهر معها.
/// </summary>
internal static class ProcurementTime
{
    public static readonly string[] MonthNames = { "يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر" };

    /// <summary>نافذة زمنية من التواريخ: البداية أول شهر (≤ 12 شهرًا قبل اليوم)، واليوم أحدث تاريخ، وأسماء الأشهر بينهما.</summary>
    public sealed record Window(DateTime Start, DateTime Today, List<string> Months)
    {
        public int TodayDay => Day(Today);
        public int Day(DateTime d) => (int)Math.Round((d.Date - Start).TotalDays);
        public int Month(DateTime d) => Math.Clamp((d.Year - Start.Year) * 12 + d.Month - Start.Month + 1, 1, Months.Count);
    }

    public static Window Of(IEnumerable<DateTime?> dates)
    {
        var list = dates.Where(d => d.HasValue).Select(d => d!.Value.Date).ToList();
        var today = list.Count == 0 ? DateTime.Today : list.Max();
        var first = list.Count == 0 ? today : list.Min();
        var start = new DateTime(first.Year, first.Month, 1);
        var minStart = new DateTime(today.Year, today.Month, 1).AddMonths(-11);
        if (start < minStart) start = minStart;
        var months = new List<string>();
        for (var m = start; m <= today; m = m.AddMonths(1)) months.Add(MonthNames[m.Month - 1]);
        return new Window(start, today, months);
    }

    /// <summary>اسم مختصر للعرض في المساحات الضيقة.</summary>
    public static string Short(string name) => name.Length <= 22 ? name : name[..20].TrimEnd() + "…";

    public static List<string> SplitList(string? s) =>
        string.IsNullOrWhiteSpace(s) ? new() : s.Split(new[] { ',', '،', ';', '|' }, StringSplitOptions.RemoveEmptyEntries | StringSplitOptions.TrimEntries).ToList();

    public static bool Has(string? s, params string[] keys) =>
        !string.IsNullOrWhiteSpace(s) && keys.Any(k => s.Contains(k, StringComparison.OrdinalIgnoreCase));

    public static bool IsCancelled(string? s) => Has(s, "ملغ", "إلغاء", "الغاء", "رفض", "مرفوض", "cancel", "reject");
    public static bool IsDone(string? s) => Has(s, "مكتمل", "منجز", "مُنجز", "مسلم", "مُسلَّم", "سُلّم", "مغلق", "done", "complete", "closed", "deliver");

    /// <summary>يعطي كل اسم معرّفًا ثابتًا (البادئة + ترتيب أول ظهور).</summary>
    public sealed class Ids
    {
        private readonly string _prefix;
        public readonly Dictionary<string, string> Map = new(StringComparer.OrdinalIgnoreCase);
        public readonly List<string> Names = new();
        public Ids(string prefix) => _prefix = prefix;
        public string? Of(string? name)
        {
            if (string.IsNullOrWhiteSpace(name)) return null;
            name = name.Trim();
            if (!Map.TryGetValue(name, out var id)) { id = _prefix + (Names.Count + 1); Map[name] = id; Names.Add(name); }
            return id;
        }
    }
}

/// <summary>
/// «منصة المشتريات» (procurement-marketplace) و«شبكة العملاء والموردين» (client-supplier-network): جدول طلبات واحد على
/// مستوى الطلب يكفي للاثنين — العملاء والأنواع والموردون وحالة كل طلب في أي يوم مشتقة منه. الشكل الناتج هو شكل
/// <c>window.JEEM_MARKET</c> نفسه الذي يرسمه <c>marketplace-graph.js</c> وتبني منه الواجهة الشبكة (<c>JEEM_CS_NET_BUILD</c>).
/// </summary>
internal static class MarketBuilder
{
    public static readonly IReadOnlyList<InteractiveTableContract> Contract = new List<InteractiveTableContract>
    {
        new("requests", "طلبات الشراء عبر المنصة، صف لكل طلب", new List<InteractiveColumnContract>
        {
            new("code", "رقم الطلب", Required: false),
            new("name", "عنوان الطلب أو وصفه المختصر"),
            new("client", "اسم العميل أو الجهة الطالبة"),
            new("type", "نوع الطلب أو فئة المشتريات"),
            new("supplier", "المورد المُرسى عليه الطلب (فارغ إن لم يُرسَ بعد)", Required: false),
            new("value", "قيمة الطلب", Required: false),
            new("created_date", "تاريخ إنشاء الطلب"),
            new("award_date", "تاريخ الترسية أو انتهاء تلقي العروض", Required: false),
            new("sla_days", "مدة التنفيذ المستهدفة بالأيام بعد الترسية", Required: false),
            new("completed_date", "تاريخ إنجاز الطلب (فارغ إن لم ينجز)", Required: false),
            new("cancel_date", "تاريخ إلغاء الطلب إن أُلغي", Required: false),
            new("status", "حالة الطلب نصًا (مثل: مكتمل، ملغى، قيد التنفيذ)", Required: false),
        }),
    };

    private static readonly string[] Palette = { "#127DBD", "#00BAB3", "#6E62B0", "#28B6E6", "#D9822B", "#8A94A0", "#3D9B5C", "#C2547A" };

    public static async Task<InteractiveDataResult> BuildAsync(InteractiveContractMatcher matcher, string entityId, CancellationToken ct)
    {
        var missing = new[] { "طلبات الشراء (requests)" };
        var matched = await matcher.MatchAsync(entityId, Contract, ct);
        if (matched is null) return InteractiveDataResult.Unlinked(missing);
        var t = matched.Tables["requests"];
        var rows = await matcher.QueryAsync(BuildSelect(t, "code", "name", "client", "type", "supplier", "value", "created_date",
            "award_date", "sla_days", "completed_date", "cancel_date", "status"), matched.Context, ct);
        return Shape(rows);
    }

    /// <summary>صفوف الطلبات (بالمفاتيح المنطقية) ← شكل <c>JEEM_MARKET</c>. منفصلة عن الاستعلام لتُختبر.</summary>
    internal static InteractiveDataResult Shape(List<Dictionary<string, JsonElement>> rows)
    {
        var missing = new[] { "طلبات الشراء (requests)" };
        rows = rows.Where(r => ParseDate(r, "created_date") is not null && !string.IsNullOrWhiteSpace(Str(r, "client"))).ToList();
        if (rows.Count == 0) return InteractiveDataResult.Unlinked(missing);
        rows = rows.OrderByDescending(r => ParseDate(r, "created_date")).Take(2000).ToList();

        var win = ProcurementTime.Of(rows.SelectMany(r => new[] { ParseDate(r, "created_date"), ParseDate(r, "award_date"), ParseDate(r, "completed_date"), ParseDate(r, "cancel_date") }));
        var clients = new ProcurementTime.Ids("C");
        var suppliers = new ProcurementTime.Ids("V");
        // أكثر 7 أنواع تكرارًا بأسمائها والباقي «أخرى» — لكل نوع لون ثابت من لوحة الهوية
        var topTypes = rows.GroupBy(r => (Str(r, "type") ?? "").Trim()).Where(g => g.Key.Length > 0)
            .OrderByDescending(g => g.Count()).Select(g => g.Key).Take(7).ToList();
        var types = new ProcurementTime.Ids("T");
        foreach (var n in topTypes) types.Of(n);
        string TypeOf(Dictionary<string, JsonElement> r)
        {
            var n = (Str(r, "type") ?? "").Trim();
            return types.Map.TryGetValue(n, out var id) ? id : types.Of("أخرى")!;
        }
        var slaByType = new Dictionary<string, List<double>>();
        var supTypes = new Dictionary<string, HashSet<string>>();
        var requests = new List<object>();
        var i = 0;
        foreach (var r in rows.OrderBy(r => ParseDate(r, "created_date")))
        {
            i++;
            var created = ParseDate(r, "created_date")!.Value;
            var award = ParseDate(r, "award_date");
            var done = ParseDate(r, "completed_date");
            var cancel = ParseDate(r, "cancel_date");
            var status = Str(r, "status");
            if (cancel is null && ProcurementTime.IsCancelled(status)) cancel = created.AddDays(1);
            var type = TypeOf(r);
            var sup = cancel is null ? suppliers.Of(Str(r, "supplier")) : null;
            if (sup is not null) (supTypes.TryGetValue(sup, out var set) ? set : supTypes[sup] = new()).Add(type);
            var createdDay = win.Day(created);
            var offerDays = award is { } a ? Math.Max(0, (int)Math.Round((a - created).TotalDays)) : 7;
            var sla = Num(r, "sla_days");
            if (sla <= 0) sla = double.NaN;
            int actual;
            if (done is { } d) actual = Math.Max(1, (int)Math.Round((d - created).TotalDays) - offerDays);
            else if (ProcurementTime.IsDone(status)) actual = Math.Max(1, win.TodayDay - createdDay - offerDays);
            else actual = Math.Max(1, win.TodayDay - createdDay - offerDays + 1); // لم ينجز بعد: أبعد من اليوم
            if (done is not null && !double.IsNaN(sla)) (slaByType.TryGetValue(type, out var l) ? l : slaByType[type] = new()).Add(sla);
            requests.Add(new
            {
                id = "M" + i,
                code = Str(r, "code") ?? "PR-" + i,
                n = Str(r, "name") ?? "طلب " + i,
                client = clients.Of(Str(r, "client")),
                type, supplier = sup,
                value = Math.Round(Num(r, "value")),
                created = createdDay, offerDays,
                sla = double.IsNaN(sla) ? (double?)null : Math.Round(sla),
                actual,
                cancelAt = cancel is { } c ? (int?)win.Day(c) : null,
            });
        }
        // مدة مستهدفة غائبة: الوسيط لنوعها، وإلا 30 يومًا
        var defaultSla = types.Names.Select((n, k) => "T" + (k + 1)).ToDictionary(id => id, id =>
            slaByType.TryGetValue(id, out var l) && l.Count > 0 ? Math.Round(l.OrderBy(x => x).ElementAt(l.Count / 2)) : 30d);
        var reqs = requests.Select(o => JsonSerializer.SerializeToNode(o)!.AsObject()).ToList();
        foreach (var q in reqs) if (q["sla"] is null) q["sla"] = defaultSla.GetValueOrDefault(q["type"]!.GetValue<string>(), 30);

        return InteractiveDataResult.Ready(new
        {
            today = win.TodayDay,
            months = win.Months,
            types = types.Names.Select((n, k) => new { id = "T" + (k + 1), n, col = Palette[k % Palette.Length] }),
            clients = clients.Names.Select((n, k) => new { id = "C" + (k + 1), n, @short = ProcurementTime.Short(n) }),
            suppliers = suppliers.Names.Select((n, k) => new
            {
                id = "V" + (k + 1), n, @short = ProcurementTime.Short(n),
                types = supTypes.TryGetValue("V" + (k + 1), out var s) ? s.ToList() : new List<string>(),
            }),
            requests = reqs,
        });
    }
}

public sealed class ProcurementMarketplaceDataProvider : IInteractiveDataProvider
{
    public string TemplateId => "procurement-marketplace";
    private static readonly IReadOnlyList<InteractiveTableContract> Contract = MarketBuilder.Contract;
    private readonly InteractiveContractMatcher _matcher;
    public ProcurementMarketplaceDataProvider(InteractiveContractMatcher matcher) => _matcher = matcher;
    public Task<InteractiveDataResult> BuildAsync(string entityId, CancellationToken ct) => MarketBuilder.BuildAsync(_matcher, entityId, ct);
}

public sealed class ClientSupplierNetworkDataProvider : IInteractiveDataProvider
{
    public string TemplateId => "client-supplier-network";
    private static readonly IReadOnlyList<InteractiveTableContract> Contract = MarketBuilder.Contract;
    private readonly InteractiveContractMatcher _matcher;
    public ClientSupplierNetworkDataProvider(InteractiveContractMatcher matcher) => _matcher = matcher;
    public Task<InteractiveDataResult> BuildAsync(string entityId, CancellationToken ct) => MarketBuilder.BuildAsync(_matcher, entityId, ct);
}

/// <summary>
/// «خريطة سير عمل المشتريات» (procurement-workflow): سجل أحداث المراحل (صف لكل دخول طلب إلى مرحلة) يكفي — مسار كل طلب
/// ومدة كل زيارة والتدفقات بين المراحل (الأساسي، الإعادة، التخطي، الرفض) ونهايته مشتقة منه. جدول المراحل اختياري لمدة
/// الخدمة والترتيب وأسباب التأخير؛ بدونه يُستنتج الترتيب من متوسط موضع المرحلة في المسارات، والمدة المستهدفة من وسيط المدد.
/// الشكل الناتج هو شكل <c>window.JEEM_WORKFLOW</c> الذي يرسمه <c>workflow-graph.js</c> (مخطط 1200×664 بمواضع ثابتة).
/// </summary>
public sealed class ProcurementWorkflowDataProvider : IInteractiveDataProvider
{
    public string TemplateId => "procurement-workflow";
    private readonly InteractiveContractMatcher _matcher;
    public ProcurementWorkflowDataProvider(InteractiveContractMatcher matcher) => _matcher = matcher;

    private static readonly IReadOnlyList<InteractiveTableContract> Contract = new List<InteractiveTableContract>
    {
        new("stage_events", "سجل مراحل الطلبات: صف لكل دخول طلب إلى مرحلة من مراحل سير العمل", new List<InteractiveColumnContract>
        {
            new("request", "رقم الطلب أو معرّفه"),
            new("stage", "اسم المرحلة"),
            new("entered_date", "تاريخ دخول الطلب إلى المرحلة"),
            new("exited_date", "تاريخ خروجه منها (فارغ إن كان ما زال فيها)", Required: false),
            new("title", "عنوان الطلب", Required: false),
            new("client", "العميل أو الجهة الطالبة", Required: false),
            new("supplier", "المورد المُرسى عليه", Required: false),
            new("value", "قيمة الطلب", Required: false),
            new("priority", "أولوية الطلب (مستعجل/اعتيادي)", Required: false),
            new("final_status", "الحالة النهائية للطلب (مكتمل، مرفوض، ملغى، مفتوح)", Required: false),
        }),
        new("stages", "مراحل سير العمل بترتيبها ومدة الخدمة المستهدفة لكل منها", new List<InteractiveColumnContract>
        {
            new("name", "اسم المرحلة (يطابق المرحلة في سجل المراحل)"),
            new("sla_days", "مدة الخدمة المستهدفة بالأيام", Required: false),
            new("order", "ترتيب المرحلة في سير العمل", Required: false),
            new("delay_reasons", "أسباب التأخير الشائعة مفصولة بفواصل", Required: false),
        }, Required: false),
    };

    // مواضع البطاقات في مخطط المحرك (صفّان متعرّجان) — حتى 9 مراحل، والموضع العاشر لنقطة «مكتمل»
    private static readonly (int X, int Y)[] Slots =
        { (960, 150), (770, 150), (580, 150), (390, 150), (200, 150), (200, 410), (390, 410), (580, 410), (770, 410), (960, 410) };

    public async Task<InteractiveDataResult> BuildAsync(string entityId, CancellationToken ct)
    {
        var missing = new[] { "سجل مراحل الطلبات (stage_events)" };
        var matched = await _matcher.MatchAsync(entityId, Contract, ct);
        if (matched is null) return InteractiveDataResult.Unlinked(missing);
        var ev = await _matcher.QueryAsync(BuildSelect(matched.Tables["stage_events"], "request", "stage", "entered_date", "exited_date",
            "title", "client", "supplier", "value", "priority", "final_status"), matched.Context, ct);
        ev = ev.Where(r => !string.IsNullOrWhiteSpace(Str(r, "request")) && !string.IsNullOrWhiteSpace(Str(r, "stage")) && ParseDate(r, "entered_date") is not null).ToList();
        if (ev.Count == 0) return InteractiveDataResult.Unlinked(missing);
        var stageRows = matched.Tables.TryGetValue("stages", out var st)
            ? await _matcher.QueryAsync(BuildSelect(st, "name", "sla_days", "order", "delay_reasons"), matched.Context, ct)
            : new List<Dictionary<string, JsonElement>>();
        return Shape(ev, stageRows);
    }

    /// <summary>سجل المراحل وجدول المراحل ← شكل <c>JEEM_WORKFLOW</c>. منفصلة عن الاستعلام لتُختبر.</summary>
    internal static InteractiveDataResult Shape(List<Dictionary<string, JsonElement>> ev, List<Dictionary<string, JsonElement>> stageRows)
    {
        var missing = new[] { "سجل مراحل الطلبات (stage_events)" };
        ev = ev.Where(r => !string.IsNullOrWhiteSpace(Str(r, "request")) && !string.IsNullOrWhiteSpace(Str(r, "stage")) && ParseDate(r, "entered_date") is not null).ToList();
        if (ev.Count == 0) return InteractiveDataResult.Unlinked(missing);
        var win = ProcurementTime.Of(ev.SelectMany(r => new[] { ParseDate(r, "entered_date"), ParseDate(r, "exited_date") }));
        var byReq = ev.GroupBy(r => Str(r, "request")!.Trim())
            .Select(g => g.OrderBy(r => ParseDate(r, "entered_date")).ToList())
            .OrderByDescending(l => ParseDate(l[0], "entered_date")).Take(1500).ToList();

        // الترتيب: من جدول المراحل إن وُجد، وإلا متوسط موضع المرحلة في مسارات الطلبات
        var names = ev.Select(r => Str(r, "stage")!.Trim()).Distinct(StringComparer.OrdinalIgnoreCase).ToList();
        var defined = stageRows.Where(r => !string.IsNullOrWhiteSpace(Str(r, "name")))
            .ToDictionary(r => Str(r, "name")!.Trim(), r => r, StringComparer.OrdinalIgnoreCase);
        double Rank(string n)
        {
            if (defined.TryGetValue(n, out var d) && Num(d, "order") > 0) return Num(d, "order");
            var pos = byReq.Select(l => l.FindIndex(r => string.Equals(Str(r, "stage")!.Trim(), n, StringComparison.OrdinalIgnoreCase))).Where(p => p >= 0).ToList();
            return 1000 + (pos.Count == 0 ? 99 : pos.Average());
        }
        var ordered = names.OrderBy(Rank).Take(9).ToList();
        var sid = ordered.Select((n, k) => (n, id: "S" + (k + 1))).ToDictionary(x => x.n, x => x.id, StringComparer.OrdinalIgnoreCase);
        var order = ordered.Select((n, k) => (n, k)).ToDictionary(x => sid[x.n], x => x.k);

        var clients = new ProcurementTime.Ids("C");
        var suppliers = new ProcurementTime.Ids("V");
        var durations = ordered.ToDictionary(n => sid[n], _ => new List<double>());
        var flows = new Dictionary<(string A, string B), string>();
        var requests = new List<object>();
        var k2 = 0;
        foreach (var l in byReq.AsEnumerable().Reverse())
        {
            var visits = new List<object[]>();
            string? prev = null;
            for (var j = 0; j < l.Count; j++)
            {
                if (!sid.TryGetValue(Str(l[j], "stage")!.Trim(), out var s)) continue;
                var enter = ParseDate(l[j], "entered_date")!.Value;
                var exit = ParseDate(l[j], "exited_date") ?? (j + 1 < l.Count ? ParseDate(l[j + 1], "entered_date") : null) ?? win.Today;
                var days = Math.Max(0.5, Math.Round((exit - enter).TotalDays * 2) / 2);
                visits.Add(new object[] { s, days });
                durations[s].Add(days);
                if (prev is not null)
                {
                    var kind = order[s] == order[prev] + 1 ? "main" : order[s] <= order[prev] ? "rework" : "skip";
                    flows.TryAdd((prev, s), kind);
                }
                prev = s;
            }
            if (visits.Count == 0) continue;
            var last = l[^1];
            var fs = Str(last, "final_status");
            string? end = ProcurementTime.IsCancelled(fs) ? "rejected"
                : ProcurementTime.IsDone(fs) || (fs is null && order[prev!] == ordered.Count - 1 && ParseDate(last, "exited_date") is not null) ? "done" : null;
            if (end == "done") flows.TryAdd((prev!, "DONE"), "main");
            if (end == "rejected") flows.TryAdd((prev!, "REJ"), "end");
            var pri = Str(l[0], "priority") ?? Str(last, "priority");
            requests.Add(new
            {
                id = "Q" + (++k2),
                code = Str(l[0], "request")!.Trim(),
                n = Str(l[0], "title") ?? Str(last, "title") ?? "طلب " + Str(l[0], "request"),
                client = clients.Of(Str(l[0], "client") ?? Str(last, "client")) ?? clients.Of("غير محدد"),
                supplier = suppliers.Of(Str(last, "supplier") ?? l.Select(r => Str(r, "supplier")).FirstOrDefault(x => !string.IsNullOrWhiteSpace(x))),
                value = Math.Round(l.Select(r => Num(r, "value")).DefaultIfEmpty(0).Max()),
                pri = ProcurementTime.Has(pri, "مستعجل", "عاجل", "urgent", "high") ? "مستعجل" : "اعتيادي",
                start = Math.Max(0, win.Day(ParseDate(l[0], "entered_date")!.Value)),
                visits, end,
            });
        }
        // التدفق الأساسي بين المراحل المتتالية يُرسم دائمًا ولو لم يمر به طلب
        for (var j = 0; j + 1 < ordered.Count; j++) flows.TryAdd(("S" + (j + 1), "S" + (j + 2)), "main");
        flows.TryAdd(("S" + ordered.Count, "DONE"), "main");

        var stages = ordered.Select((n, j) =>
        {
            var id = sid[n];
            defined.TryGetValue(n, out var d);
            var sla = d is not null && Num(d, "sla_days") > 0 ? Num(d, "sla_days")
                : durations[id].Count == 0 ? 1 : Math.Max(1, Math.Round(durations[id].OrderBy(x => x).ElementAt(durations[id].Count / 2)));
            var why = d is null ? new List<string>() : ProcurementTime.SplitList(Str(d, "delay_reasons"));
            return new { id, n, sla, x = Slots[j].X, y = Slots[j].Y, why };
        }).ToList();
        var done = Slots[Math.Min(ordered.Count, Slots.Length - 1)];
        // عنق الزجاجة: أعلى متوسط مدة نسبةً إلى المدة المستهدفة
        // مرحلة التوريد التي يُقاس عليها التزام الموردين: بالاسم، وإلا ما قبل الأخيرة
        var delivery = stages.FirstOrDefault(s => ProcurementTime.Has(s.n, "توريد", "استلام", "تسليم", "deliver", "receiv"))?.id
            ?? stages[Math.Max(0, stages.Count - 2)].id;
        var bottleneck = stages.OrderByDescending(s => durations[s.id].DefaultIfEmpty(0).Average() / s.sla).First().id;

        return InteractiveDataResult.Ready(new
        {
            today = win.TodayDay, months = win.Months,
            stages,
            terminals = new object[] { new { id = "DONE", n = "مكتمل", x = done.X, y = done.Y, tone = "ok" }, new { id = "REJ", n = "مرفوض أو ملغى", x = 485, y = 280, tone = "bad" } },
            flows = flows.Select(f => new
            {
                a = f.Key.A, b = f.Key.B, kind = f.Value,
                label = f.Value switch { "rework" => f.Key.A == f.Key.B ? "تكرار المرحلة" : "إعادة", "skip" => "تخطٍّ", "end" => "رفض أو إلغاء", _ => (string?)null },
            }),
            clients = clients.Names.Select((n, j) => new { id = "C" + (j + 1), n, @short = ProcurementTime.Short(n) }),
            suppliers = suppliers.Names.Select((n, j) => new { id = "V" + (j + 1), n, @short = ProcurementTime.Short(n) }),
            requests,
            risk = 0.8, deliveryStage = delivery,
            asks = new object[]
            {
                new { q = "أين عنق الزجاجة في سير العمل؟", kind = "stage", id = bottleneck },
                new { q = "ما الطلبات المتجاوزة لمدة الخدمة الآن؟", kind = "sla", st = "bad" },
                new { q = "ما المسار الذي سلكه أقدم طلب مفتوح؟", kind = "oldest" },
                new { q = "أي الموردين يتأخرون في التوريد؟", kind = "supplier" },
                new { q = "أي العملاء أكثر تأثرًا بالتأخير؟", kind = "client" },
            },
        });
    }
}

/// <summary>
/// «شبكة العملاء وطلبات الشراء» (procurement-network): جدول طلبات الشراء على مستوى الطلب (العميل والفئة والحالة والعروض
/// والترسية وأمر الشراء) + جدول اختياري للتعثرات والشكاوى. العقد والحواف تبنيها الواجهة (<c>JEEM_PROC_NET_BUILD</c>) بالقواعد
/// نفسها التي تُبنى بها المعاينة التوضيحية.
/// </summary>
public sealed class ProcurementNetworkDataProvider : IInteractiveDataProvider
{
    public string TemplateId => "procurement-network";
    private readonly InteractiveContractMatcher _matcher;
    public ProcurementNetworkDataProvider(InteractiveContractMatcher matcher) => _matcher = matcher;

    private static readonly IReadOnlyList<InteractiveTableContract> Contract = new List<InteractiveTableContract>
    {
        new("requests", "طلبات الشراء، صف لكل طلب", new List<InteractiveColumnContract>
        {
            new("code", "رقم الطلب"),
            new("title", "عنوان الطلب"),
            new("client", "العميل أو الجهة الطالبة"),
            new("category", "فئة المشتريات"),
            new("status", "حالة الطلب (جديد، قيد الدراسة الفنية، بانتظار الاعتماد، مطروح للعروض، مُرسى، مُسلَّم، متعثر)"),
            new("created_date", "تاريخ تقديم الطلب"),
            new("value", "القيمة التقديرية للطلب", Required: false),
            new("offers", "الموردون الذين قدّموا عروضًا (مفصولون بفواصل)", Required: false),
            new("supplier", "المورد المُرسى عليه", Required: false),
            new("po_number", "رقم أمر الشراء الصادر", Required: false),
            new("po_value", "قيمة أمر الشراء", Required: false),
            new("delivery_pct", "نسبة التسليم المنجزة من أمر الشراء", Required: false),
            new("satisfaction", "تقييم رضا العميل من −100 إلى +100", Required: false),
        }),
        new("issues", "التعثرات والشكاوى المرتبطة بالطلبات", new List<InteractiveColumnContract>
        {
            new("title", "عنوان التعثر أو الشكوى"),
            new("request_codes", "أرقام الطلبات المتأثرة (مفصولة بفواصل)"),
            new("description", "وصف التعثر", Required: false),
            new("date", "تاريخ رصده", Required: false),
            new("cause", "الطرف المسبب (اسم عميل أو مورد)", Required: false),
        }, Required: false),
    };

    private static string StatusKey(string? s) =>
        ProcurementTime.Has(s, "متعثر", "متأخر", "معلق", "stuck", "delay", "hold") ? "stuck"
        : ProcurementTime.Has(s, "مسلم", "مُسلَّم", "سُلّم", "مكتمل", "منجز", "deliver", "done", "complete") ? "done"
        : ProcurementTime.Has(s, "مرسى", "مُرسى", "ترسي", "award") ? "award"
        : ProcurementTime.Has(s, "طرح", "عروض", "rfq", "tender") ? "rfq"
        : ProcurementTime.Has(s, "اعتماد", "approv") ? "appr"
        : ProcurementTime.Has(s, "دراس", "فني", "review", "tech") ? "tech" : "new";

    public async Task<InteractiveDataResult> BuildAsync(string entityId, CancellationToken ct)
    {
        var missing = new[] { "طلبات الشراء (requests)" };
        var matched = await _matcher.MatchAsync(entityId, Contract, ct);
        if (matched is null) return InteractiveDataResult.Unlinked(missing);
        var rows = await _matcher.QueryAsync(BuildSelect(matched.Tables["requests"], "code", "title", "client", "category", "status",
            "created_date", "value", "offers", "supplier", "po_number", "po_value", "delivery_pct", "satisfaction"), matched.Context, ct);
        rows = rows.Where(r => !string.IsNullOrWhiteSpace(Str(r, "client")) && ParseDate(r, "created_date") is not null)
            .OrderByDescending(r => ParseDate(r, "created_date")).Take(400).OrderBy(r => ParseDate(r, "created_date")).ToList();
        if (rows.Count == 0) return InteractiveDataResult.Unlinked(missing);
        var issueRows = matched.Tables.TryGetValue("issues", out var it)
            ? await _matcher.QueryAsync(BuildSelect(it, "title", "request_codes", "description", "date", "cause"), matched.Context, ct)
            : new List<Dictionary<string, JsonElement>>();
        return Shape(rows, issueRows);
    }

    /// <summary>صفوف الطلبات والتعثرات ← بيانات <c>JEEM_PROC_NET_BUILD</c>. منفصلة عن الاستعلام لتُختبر.</summary>
    internal static InteractiveDataResult Shape(List<Dictionary<string, JsonElement>> rows, List<Dictionary<string, JsonElement>> issueRows)
    {
        var missing = new[] { "طلبات الشراء (requests)" };
        rows = rows.Where(r => !string.IsNullOrWhiteSpace(Str(r, "client")) && ParseDate(r, "created_date") is not null)
            .OrderByDescending(r => ParseDate(r, "created_date")).Take(400).OrderBy(r => ParseDate(r, "created_date")).ToList();
        if (rows.Count == 0) return InteractiveDataResult.Unlinked(missing);
        var win = ProcurementTime.Of(rows.Select(r => ParseDate(r, "created_date")).Concat(issueRows.Select(r => ParseDate(r, "date"))));
        var clients = new ProcurementTime.Ids("C");
        var cats = new ProcurementTime.Ids("G");
        var suppliers = new ProcurementTime.Ids("S");
        var supCats = new Dictionary<string, HashSet<string>>();
        var reqByCode = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        var requests = new List<object>();
        var clientSat = new Dictionary<string, List<double>>();
        var i = 0;
        foreach (var r in rows)
        {
            i++;
            var id = "R" + i;
            var code = Str(r, "code") ?? id;
            reqByCode[code.Trim()] = id;
            var c = clients.Of(Str(r, "client"))!;
            var g = cats.Of(Str(r, "category")) ?? cats.Of("غير مصنّف")!;
            var win2 = suppliers.Of(Str(r, "supplier"));
            var offers = ProcurementTime.SplitList(Str(r, "offers")).Select(n => suppliers.Of(n)!).ToList();
            if (win2 is not null && !offers.Contains(win2)) offers.Add(win2);
            foreach (var s in offers) (supCats.TryGetValue(s, out var set) ? set : supCats[s] = new()).Add(g);
            var created = ParseDate(r, "created_date")!.Value;
            var sat = Str(r, "satisfaction");
            if (sat is not null) (clientSat.TryGetValue(c, out var l) ? l : clientSat[c] = new()).Add(Num(r, "satisfaction"));
            var po = Str(r, "po_number");
            requests.Add(new
            {
                id, code, n = Str(r, "title") ?? code, client = c, cat = g,
                v = Math.Round(Num(r, "value")), st = StatusKey(Str(r, "status")),
                age = Math.Max(0, (int)Math.Round((win.Today - created).TotalDays)), y = win.Month(created),
                offers, win = win2,
                po = win2 is null && po is null ? null : new
                {
                    n = po is null ? "أمر شراء " + code : "أمر شراء " + po,
                    v = Math.Round(Num(r, "po_value") > 0 ? Num(r, "po_value") : Num(r, "value")),
                    done = (int)Math.Round(Num(r, "delivery_pct") > 0 ? Num(r, "delivery_pct") : StatusKey(Str(r, "status")) == "done" ? 100 : 0),
                },
            });
        }
        var issues = issueRows.Where(r => !string.IsNullOrWhiteSpace(Str(r, "title"))).Select((r, k) => new
        {
            id = "K" + (k + 1), n = Str(r, "title")!, d = Str(r, "description") ?? "",
            y = ParseDate(r, "date") is { } d ? win.Month(d) : win.Months.Count,
            reqs = ProcurementTime.SplitList(Str(r, "request_codes")).Select(x => reqByCode.GetValueOrDefault(x)).Where(x => x is not null).ToList(),
            by = Str(r, "cause") is { } cause ? new[] { clients.Map.GetValueOrDefault(cause.Trim()) ?? suppliers.Map.GetValueOrDefault(cause.Trim()) }.Where(x => x is not null).ToList() : new List<string?>(),
        }).Where(x => x.reqs.Count > 0).ToList();

        return InteractiveDataResult.Ready(new
        {
            months = win.Months,
            clients = clients.Names.Select((n, k) => new
            {
                id = "C" + (k + 1), n, d = "",
                s = clientSat.TryGetValue("C" + (k + 1), out var l) && l.Count > 0 ? Math.Round(l.Average()) : 0,
            }),
            cats = cats.Names.Select((n, k) => new { id = "G" + (k + 1), n }),
            suppliers = suppliers.Names.Select((n, k) => new { id = "S" + (k + 1), n, g = supCats.TryGetValue("S" + (k + 1), out var s) ? s.ToList() : new List<string>() }),
            requests, issues,
        });
    }
}

/// <summary>
/// «شبكة الأنظمة واللوائح» (policy-network): بياناتها شبكة بطبيعتها — جدول العقد (الأنظمة واللوائح والجهات والمنصات
/// والشكاوى ومحاور الأنظمة) وجدول العلاقات بينها. النوع والعلاقة يُقبلان بالمفتاح أو بالاسم العربي، وما لا يُعرف يُهمل.
/// </summary>
public sealed class PolicyNetworkDataProvider : IInteractiveDataProvider
{
    public string TemplateId => "policy-network";
    private readonly InteractiveContractMatcher _matcher;
    public PolicyNetworkDataProvider(InteractiveContractMatcher matcher) => _matcher = matcher;

    private static readonly IReadOnlyList<InteractiveTableContract> Contract = new List<InteractiveTableContract>
    {
        new("nodes", "عناصر شبكة الأنظمة: صف لكل نظام أو لائحة أو جهة أو منصة أو مجموعة شكاوى أو محور في نظام", new List<InteractiveColumnContract>
        {
            new("id", "معرّف العنصر"),
            new("type", "نوع العنصر: نظام، لائحة أو قرار، جهة، منصة، شكاوى، محور"),
            new("name", "اسم العنصر"),
            new("description", "وصف مختصر", Required: false),
            new("year", "سنة الإصدار أو بدء الارتباط", Required: false),
            new("complaints", "عدد الشكاوى المرتبطة (آخر 12 شهرًا)", Required: false),
            new("compliance", "نسبة الامتثال المئوية", Required: false),
            new("sentiment", "صافي الرأي العام من −100 إلى +100", Required: false),
        }),
        new("links", "العلاقات بين عناصر الشبكة", new List<InteractiveColumnContract>
        {
            new("from_id", "معرّف العنصر الأول"),
            new("to_id", "معرّف العنصر الثاني"),
            new("relation", "نوع العلاقة: لائحة تنفيذية لـ، يُعدِّل، يتضمن المحور، تُشرف على، مُلزمة بتطبيق، يُنفَّذ عبر، شكاوى بموجب، شكاوى ضد، يتقاطع مع، مستفيد من، تتلقى البلاغات"),
            new("year", "سنة نشوء العلاقة", Required: false),
        }),
    };

    private static readonly (string Key, string[] Words)[] Types =
    {
        ("law", new[] { "law", "نظام", "أنظمة" }), ("reg", new[] { "reg", "لائح", "قرار" }), ("entity", new[] { "entity", "جه" }),
        ("platform", new[] { "platform", "منص" }), ("complaint", new[] { "complaint", "شكو", "شكاو", "تظلم" }), ("chapter", new[] { "chapter", "محور", "فصل", "باب" }),
    };
    private static readonly (string Key, string[] Words)[] Rels =
    {
        ("exec", new[] { "exec", "تنفيذ" }), ("amend", new[] { "amend", "يعدل", "يُعدِّل", "تعديل" }), ("has", new[] { "has", "يتضمن", "محور" }),
        ("super", new[] { "super", "تشرف", "تُشرف", "إشراف" }), ("apply", new[] { "apply", "ملزم", "مُلزم", "تطبيق" }), ("via", new[] { "via", "عبر", "ينفذ", "يُنفَّذ" }),
        ("against", new[] { "against", "ضد" }), ("under", new[] { "under", "بموجب" }), ("cross", new[] { "cross", "يتقاطع", "تقاطع" }),
        ("benefit", new[] { "benefit", "مستفيد" }), ("report", new[] { "report", "بلاغ" }),
    };
    private static string? Key((string Key, string[] Words)[] table, string? s) =>
        string.IsNullOrWhiteSpace(s) ? null : table.FirstOrDefault(t => t.Key == s.Trim().ToLowerInvariant() || t.Words.Any(w => s.Contains(w, StringComparison.OrdinalIgnoreCase))).Key;

    public async Task<InteractiveDataResult> BuildAsync(string entityId, CancellationToken ct)
    {
        var missing = new[] { "عناصر الشبكة (nodes)", "العلاقات (links)" };
        var matched = await _matcher.MatchAsync(entityId, Contract, ct);
        if (matched is null) return InteractiveDataResult.Unlinked(missing);
        var nodeRows = await _matcher.QueryAsync(BuildSelect(matched.Tables["nodes"], "id", "type", "name", "description", "year", "complaints", "compliance", "sentiment"), matched.Context, ct);
        var linkRows = await _matcher.QueryAsync(BuildSelect(matched.Tables["links"], "from_id", "to_id", "relation", "year"), matched.Context, ct);
        return Shape(nodeRows, linkRows);
    }

    /// <summary>صفوف العقد والعلاقات ← بيانات الشبكة. منفصلة عن الاستعلام لتُختبر.</summary>
    internal static InteractiveDataResult Shape(List<Dictionary<string, JsonElement>> nodeRows, List<Dictionary<string, JsonElement>> linkRows)
    {
        var missing = new[] { "عناصر الشبكة (nodes)", "العلاقات (links)" };
        var thisYear = DateTime.Today.Year;
        int Year(Dictionary<string, JsonElement> r)
        {
            var y = (int)Num(r, "year");
            if (y > 1900) return y;
            return ParseDate(r, "year")?.Year ?? 0;
        }
        var nodes = nodeRows.Select(r => new { r, t = Key(Types, Str(r, "type")), id = Str(r, "id")?.Trim() })
            .Where(x => x.t is not null && !string.IsNullOrWhiteSpace(x.id) && !string.IsNullOrWhiteSpace(Str(x.r, "name")))
            .GroupBy(x => x.id!).Select(g => g.First()).Take(600).ToList();
        if (nodes.Count == 0) return InteractiveDataResult.Unlinked(missing);
        var ids = nodes.Select(x => x.id!).ToHashSet();
        var minYear = nodes.Select(x => Year(x.r)).Where(y => y > 0).DefaultIfEmpty(thisYear).Min();
        var edges = linkRows.Select(r => new { a = Str(r, "from_id")?.Trim(), b = Str(r, "to_id")?.Trim(), r = Key(Rels, Str(r, "relation")), y = Year(r) })
            .Where(e => e.r is not null && e.a is not null && e.b is not null && ids.Contains(e.a) && ids.Contains(e.b))
            .Select(e => new { e.a, e.b, e.r, y = e.y > 0 ? (int?)e.y : null }).ToList();

        return InteractiveDataResult.Ready(new
        {
            nodes = nodes.Select(x => new
            {
                id = x.id, t = x.t, n = Str(x.r, "name")!, d = Str(x.r, "description") ?? "",
                y = Year(x.r) is var y && y > 0 ? y : minYear,
                c = Math.Round(Num(x.r, "complaints")), cm = Math.Round(Num(x.r, "compliance")), s = Math.Round(Num(x.r, "sentiment")),
            }),
            edges,
        });
    }
}
