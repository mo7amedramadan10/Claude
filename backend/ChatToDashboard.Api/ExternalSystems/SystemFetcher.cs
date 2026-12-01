using System.Data;
using System.Net;
using System.Net.Http.Headers;
using System.Text;
using System.Text.Json;
using System.Text.RegularExpressions;
using ChatToDashboard.Api.Rendering;
using Microsoft.Data.SqlClient;

namespace ChatToDashboard.Api.ExternalSystems;

/// <summary>خطأ يُعرض للمسؤول كما هو (سبب فشل الاتصال أو السحب).</summary>
public class SystemFetchException : Exception { public SystemFetchException(string message) : base(message) { } }

/// <summary>جدول مسحوب من نظام: مفتاحه واسمه وأعمدته وصفوفه.</summary>
public record FetchedTable(string Key, string Name, List<string> Headers, List<string?[]> Rows);

/// <summary>حالة آخر سحب لنظام يدعم سحب المتغيّر: الصفوف الخام بمعرّفاتها، ووقت آخر سحب كامل وآخر سحب.</summary>
public record FetchState(string Key, DateTime FullAt, DateTime SyncedAt, List<Dictionary<string, string?>> Rows);
/// <summary>ما غيّره سحب جزئي: المجلوب (متغيّر وجديد)، المحذوف، الإجمالي، وهل لم يتغيّر شيء أصلًا.</summary>
public record FetchDelta(int Fetched, int Removed, int Total, bool Unchanged);
public record FetchOutcome(List<FetchedTable> Tables, FetchState? State, bool Incremental, FetchDelta? Delta);

/// <summary>
/// يسحب جداول نظام خارجي بحسب تعريفه في <see cref="SystemCatalog"/>: محرّك REST وصفي (مصادقة، تقليب صفحات، تسطيح JSON) وجالبون
/// خاصون (Azure DevOps، Odoo، Google Sheets، API عام، SQL Server). كل طلب HTTP يمر بعميل لا يتصل إلا بعناوين عامة (المنصة عامة،
/// والعنوان يكتبه العميل) ما لم يُفعَّل <c>ExternalSystems:AllowPrivateNetwork</c> لنشر داخل شبكة الجهة.
/// </summary>
public class SystemFetcher
{
    public const int MaxRecords = 20000, MaxPages = 400, MaxColumns = 120, MaxCell = 2000;
    private static readonly TimeSpan RequestTimeout = TimeSpan.FromSeconds(60);
    private readonly HttpClient _http;
    private readonly bool _allowPrivate;

    public SystemFetcher(IConfiguration config) : this(config.GetValue("ExternalSystems:AllowPrivateNetwork", false) ? PlainClient() : RenderNetworkPolicy.CreateGuardedClient(),
        config.GetValue("ExternalSystems:AllowPrivateNetwork", false))
    {
        // عنوان Azure DevOps (للاختبار على خادم وهمي؛ الافتراضي الخدمة السحابية)
        if (config["ExternalSystems:AzureDevOpsBaseUrl"] is { Length: > 0 } b) _azureBase = b.TrimEnd('/');
    }

    private readonly string _azureBase = "https://dev.azure.com";

    /// <summary>للاختبارات: عميل HTTP بمعالج وهمي.</summary>
    public SystemFetcher(HttpClient http, bool allowPrivate = true) { _http = http; _allowPrivate = allowPrivate; _http.Timeout = Timeout.InfiniteTimeSpan; }

    private static HttpClient PlainClient() => new(new SocketsHttpHandler { AllowAutoRedirect = false, AutomaticDecompression = DecompressionMethods.All, UseCookies = false, ConnectTimeout = TimeSpan.FromSeconds(8) });

    // ---------------- القوالب ----------------
    private static readonly Regex TokenRx = new(@"\{([a-zA-Z_][a-zA-Z0-9_]*)(\|raw)?\}", RegexOptions.Compiled);

    /// <summary>يملأ <c>{حقل}</c> (مرمَّزًا للعناوين) و<c>{حقل|raw}</c> (كما هو). <c>{offset}</c> يُترك لمحرّك التقليب.</summary>
    public static string Fill(string template, IReadOnlyDictionary<string, string> values, bool escape = true) =>
        TokenRx.Replace(template, m =>
        {
            var key = m.Groups[1].Value;
            if (key == "offset") return m.Value;
            var v = values.TryGetValue(key, out var s) ? s ?? "" : "";
            return m.Groups[2].Success || !escape ? v : Uri.EscapeDataString(v);
        });

    /// <summary>عنوان أساس أدخله المستخدم: بلا شرطة أخيرة، وhttps إن غاب المخطط.</summary>
    public static string NormalizeBaseUrl(string? raw)
    {
        var v = (raw ?? "").Trim().TrimEnd('/');
        if (v.Length > 0 && !v.Contains("://")) v = "https://" + v;
        return v;
    }

    /// <summary>قيم الحقول الجاهزة للقوالب: الافتراضيات، وتطبيع حقول العناوين.</summary>
    public static Dictionary<string, string> Prepare(SystemDefinition def, IReadOnlyDictionary<string, string> values)
    {
        var d = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        foreach (var f in def.Fields)
        {
            var v = values.TryGetValue(f.Key, out var s) ? (s ?? "").Trim() : "";
            if (v.Length == 0 && f.Default is not null) v = f.Default;
            if (f.Type == "url") v = NormalizeBaseUrl(v);
            d[f.Key] = v;
        }
        return d;
    }

    /// <summary>الحقول المطلوبة الناقصة (بأسمائها المعروضة).</summary>
    public static List<string> Missing(SystemDefinition def, IReadOnlyDictionary<string, string> values) =>
        def.Fields.Where(f => f.Required && string.IsNullOrWhiteSpace(Prepare(def, values)[f.Key])).Select(f => f.Label).ToList();

    private Uri CheckUrl(string url)
    {
        if (!Uri.TryCreate(url, UriKind.Absolute, out var uri) || (uri.Scheme != Uri.UriSchemeHttps && uri.Scheme != Uri.UriSchemeHttp))
            throw new SystemFetchException("العنوان غير صالح: " + Short(url, 120));
        if (uri.Scheme == Uri.UriSchemeHttp && !_allowPrivate) throw new SystemFetchException("العنوان يجب أن يبدأ بـ https.");
        return uri;
    }

    // ---------------- الطلب ----------------
    private async Task<(JsonDocument Doc, HttpResponseHeaders Headers)> SendAsync(HttpMethod method, string url, Action<HttpRequestMessage>? prepare, string? jsonBody, CancellationToken ct)
    {
        var uri = CheckUrl(url);
        using var req = new HttpRequestMessage(method, uri);
        req.Headers.Accept.ParseAdd("application/json");
        req.Headers.UserAgent.ParseAdd("JeemConnector/1.0");
        if (jsonBody is not null) req.Content = new StringContent(jsonBody, Encoding.UTF8, "application/json");
        prepare?.Invoke(req);
        using var cts = CancellationTokenSource.CreateLinkedTokenSource(ct); cts.CancelAfter(RequestTimeout);
        HttpResponseMessage res;
        try { res = await _http.SendAsync(req, HttpCompletionOption.ResponseHeadersRead, cts.Token); }
        catch (OperationCanceledException) when (!ct.IsCancellationRequested) { throw new SystemFetchException($"انتهت مهلة الاتصال بـ {uri.Host}."); }
        catch (HttpRequestException ex) { throw new SystemFetchException($"تعذّر الاتصال بـ {uri.Host}: {Short(ex.Message, 160)}"); }
        using (res)
        {
            var text = await res.Content.ReadAsStringAsync(cts.Token);
            if (!res.IsSuccessStatusCode)
            {
                var why = (int)res.StatusCode switch
                {
                    401 => "بيانات الدخول مرفوضة (401) — راجع المفتاح أو اسم المستخدم.",
                    403 => "الحساب لا يملك صلاحية القراءة (403).",
                    404 => "العنوان غير موجود (404) — راجع المعرّفات المدخلة.",
                    429 => "النظام يرفض كثرة الطلبات الآن (429) — أعد المحاولة بعد قليل.",
                    >= 300 and < 400 => "النظام أعاد تحويلًا — راجع العنوان.",
                    _ => $"النظام أعاد الخطأ {(int)res.StatusCode}.",
                };
                throw new SystemFetchException($"{uri.Host}: {why} {Short(StripTags(text), 200)}".Trim());
            }
            try { return (JsonDocument.Parse(text, new JsonDocumentOptions { MaxDepth = 128 }), res.Headers); }
            catch (JsonException) { throw new SystemFetchException($"{uri.Host}: الرد ليس JSON — راجع العنوان."); }
        }
    }

    private async Task<Action<HttpRequestMessage>> AuthAsync(RestAuth? auth, Dictionary<string, string> v, CancellationToken ct)
    {
        if (auth is null) return _ => { };
        switch (auth.Kind)
        {
            case "bearer": { var t = Fill(auth.Value ?? "", v, false); return r => r.Headers.TryAddWithoutValidation("Authorization", (auth.Prefix ?? "Bearer") + " " + t); }
            case "basic": { var t = Convert.ToBase64String(Encoding.UTF8.GetBytes(Fill(auth.Value ?? "", v, false))); return r => r.Headers.TryAddWithoutValidation("Authorization", "Basic " + t); }
            case "header": { var t = Fill(auth.Value ?? "", v, false); var n = Fill(auth.Name ?? "", v, false); return r => { if (n.Length > 0 && t.Length > 0) r.Headers.TryAddWithoutValidation(n, t); }; }
            case "oauth_refresh":
            case "oauth_client":
            {
                var form = new Dictionary<string, string> { ["client_id"] = v.GetValueOrDefault("client_id", ""), ["client_secret"] = v.GetValueOrDefault("client_secret", "") };
                if (auth.Kind == "oauth_refresh") { form["grant_type"] = "refresh_token"; form["refresh_token"] = v.GetValueOrDefault("refresh_token", ""); }
                else { form["grant_type"] = "client_credentials"; form["scope"] = Fill(auth.Scope ?? "", v, false); }
                var tokenUrl = Fill(auth.TokenUrl ?? "", v);
                var uri = CheckUrl(tokenUrl);
                using var req = new HttpRequestMessage(HttpMethod.Post, uri) { Content = new FormUrlEncodedContent(form) };
                req.Headers.Accept.ParseAdd("application/json");
                req.Headers.TryAddWithoutValidation("Authorization", "Basic " + Convert.ToBase64String(Encoding.UTF8.GetBytes(form["client_id"] + ":" + form["client_secret"])));
                using var cts = CancellationTokenSource.CreateLinkedTokenSource(ct); cts.CancelAfter(RequestTimeout);
                string text; HttpStatusCode status;
                try { using var res = await _http.SendAsync(req, cts.Token); status = res.StatusCode; text = await res.Content.ReadAsStringAsync(cts.Token); }
                catch (HttpRequestException ex) { throw new SystemFetchException($"تعذّر الاتصال بخادم الدخول {uri.Host}: {Short(ex.Message, 160)}"); }
                string? token = null;
                try { using var doc = JsonDocument.Parse(text); if (doc.RootElement.ValueKind == JsonValueKind.Object && doc.RootElement.TryGetProperty("access_token", out var at)) token = at.GetString(); } catch (JsonException) { }
                if (string.IsNullOrEmpty(token)) throw new SystemFetchException($"خادم الدخول {uri.Host} رفض بيانات التطبيق ({(int)status}) — راجع المعرّف والسر ورمز التحديث. {Short(StripTags(text), 160)}".Trim());
                return r => r.Headers.TryAddWithoutValidation("Authorization", (auth.Prefix ?? "Bearer") + " " + token);
            }
            default: return _ => { };
        }
    }

    // ---------------- محرّك REST الوصفي ----------------
    public async Task<List<FetchedTable>> FetchAsync(SystemDefinition def, IReadOnlyDictionary<string, string> rawValues, int? limit, CancellationToken ct)
    {
        var missing = Missing(def, rawValues);
        if (missing.Count > 0) throw new SystemFetchException("حقول مطلوبة ناقصة: " + string.Join("، ", missing));
        var v = Prepare(def, rawValues);
        var cap = Math.Clamp(limit ?? MaxRecords, 1, MaxRecords);
        if (def.Custom is not null)
            return def.Custom switch
            {
                "azure_devops" => await AzureDevOpsAsync(def, v, cap, ct),
                "odoo" => await OdooAsync(def, v, cap, limit is not null, ct),
                "google_sheets" => await GoogleSheetsAsync(def, v, cap, ct),
                "generic_api" => await GenericApiAsync(def, v, cap, ct),
                "sql_database" => await SqlAsync(def, v, cap, ct),
                _ => throw new SystemFetchException("نظام غير معروف."),
            };
        var auth = await AuthAsync(def.Auth, v, ct);
        var tables = new List<FetchedTable>();
        foreach (var ds in def.Datasets)
        {
            try { tables.Add(ToTable(ds.Key, ds.Name, await RestItemsAsync(ds, v, auth, cap, ct), ds.Unwrap)); }
            catch (SystemFetchException) when (ds.Optional && tables.Count > 0) { /* جدول اختياري لا يملك الحساب صلاحيته: يُتخطّى */ }
            if (limit is not null) break;   // اختبار الاتصال: أول جدول يكفي
        }
        return tables;
    }

    internal async Task<List<JsonElement>> RestItemsAsync(RestDataset ds, Dictionary<string, string> v, Action<HttpRequestMessage> auth, int cap, CancellationToken ct)
    {
        var p = ds.Paging ?? new RestPaging();
        var baseUrl = Fill(ds.Url, v);
        var host = CheckUrl(baseUrl.Replace("{offset}", "0")).Host;
        var items = new List<JsonElement>();
        string? next = null; string? cursor = null; var page = p.Start; var offset = 0;
        for (var i = 0; i < MaxPages && items.Count < cap; i++)
        {
            string url;
            if (next is not null) url = next;
            else
            {
                url = baseUrl;
                if (p.SizeParam is not null) url = AddQuery(url, p.SizeParam, p.Size.ToString());
                if (p.Kind == "page" && p.Param is not null) url = AddQuery(url, p.Param, page.ToString());
                if (p.Kind == "offset")
                    url = url.Contains("{offset}") ? url.Replace("{offset}", (offset + p.Start).ToString()) : p.Param is not null ? AddQuery(url, p.Param, offset.ToString()) : url;
                if (p.Kind == "cursor" && cursor is not null && p.Param is not null) url = AddQuery(url, p.Param, cursor);
            }
            var (doc, headers) = await SendAsync(new HttpMethod(ds.Method), url, auth, ds.Body is null ? null : Fill(ds.Body, v, false), ct);
            int got;
            using (doc)
            {
                var arr = ItemsAt(doc.RootElement, ds.ItemsPath);
                got = arr.Count;
                foreach (var e in arr) { if (items.Count >= cap) break; items.Add(e.Clone()); }
                var more = p.MorePath is null ? (bool?)null : At(doc.RootElement, p.MorePath) is { } m && m.ValueKind == JsonValueKind.True;
                if (got == 0 || more == false) break;
                switch (p.Kind)
                {
                    case "page": if (p.SizeParam is not null && got < p.Size) return items; page++; continue;
                    case "offset": if (got < p.Size) return items; offset += got; continue;
                    case "cursor":
                    {
                        var c = At(doc.RootElement, p.NextPath ?? "") is { } n ? Scalar(n) : null;
                        if (string.IsNullOrEmpty(c)) return items;
                        cursor = c; continue;
                    }
                    case "next_url":
                    {
                        var n = At(doc.RootElement, p.NextPath ?? "") is { } e && e.ValueKind == JsonValueKind.String ? e.GetString() : null;
                        if (string.IsNullOrEmpty(n)) return items;
                        next = SameHost(url, n, host); continue;
                    }
                    case "link":
                    {
                        var n = headers.TryGetValues("Link", out var links) ? NextLink(string.Join(",", links)) : null;
                        if (n is null) return items;
                        next = SameHost(url, n, host); continue;
                    }
                    default: return items;
                }
            }
        }
        return items;
    }

    /// <summary>رابط الصفحة التالية يجب أن يبقى على الخادم نفسه (وإلا تسرّبت ترويسة المفتاح إلى خادم آخر).</summary>
    private static string SameHost(string current, string next, string host)
    {
        var abs = Uri.TryCreate(next, UriKind.Absolute, out var a) && (a.Scheme == Uri.UriSchemeHttp || a.Scheme == Uri.UriSchemeHttps) ? a : new Uri(new Uri(current), next);
        if (!string.Equals(abs.Host, host, StringComparison.OrdinalIgnoreCase)) throw new SystemFetchException("النظام أعاد رابط صفحة تالية على خادم آخر — أُوقف السحب.");
        return abs.ToString();
    }

    internal static string? NextLink(string header)
    {
        foreach (var part in header.Split(','))
        {
            var m = Regex.Match(part, @"<([^>]+)>\s*;\s*rel=""?next""?", RegexOptions.IgnoreCase);
            if (m.Success) return m.Groups[1].Value;
        }
        return null;
    }

    internal static string AddQuery(string url, string name, string value)
    {
        var hash = url.IndexOf('#'); var tail = hash >= 0 ? url[hash..] : ""; if (hash >= 0) url = url[..hash];
        return url + (url.Contains('?') ? "&" : "?") + Uri.EscapeDataString(name).Replace("%5B", "[").Replace("%5D", "]") + "=" + Uri.EscapeDataString(value) + tail;
    }

    // ---------------- JSON ----------------
    internal static JsonElement? At(JsonElement root, string path)
    {
        var cur = root;
        foreach (var seg in path.Split('.', StringSplitOptions.RemoveEmptyEntries))
        {
            // مفاتيح فيها نقطة (@odata.nextLink) تُجرَّب كاملة أولًا
            if (cur.ValueKind == JsonValueKind.Object && cur.TryGetProperty(path, out var whole)) return whole;
            if (cur.ValueKind != JsonValueKind.Object || !cur.TryGetProperty(seg, out var nx)) return null;
            cur = nx;
        }
        return cur;
    }

    private static readonly string[] ArrayKeys = { "value", "items", "data", "results", "records", "result", "rows", "list", "entries", "content" };

    /// <summary>مصفوفة العناصر عند المسار، أو اكتشاف تلقائي (مصفوفة الجذر، أو أول مفتاح شائع، ولو متداخلًا مستويين).</summary>
    internal static List<JsonElement> ItemsAt(JsonElement root, string path)
    {
        if (!string.IsNullOrWhiteSpace(path))
            return At(root, path) is { ValueKind: JsonValueKind.Array } a ? a.EnumerateArray().ToList() : new List<JsonElement>();
        if (root.ValueKind == JsonValueKind.Array) return root.EnumerateArray().ToList();
        if (root.ValueKind != JsonValueKind.Object) return new List<JsonElement>();
        foreach (var k in ArrayKeys)
            if (root.TryGetProperty(k, out var e))
            {
                if (e.ValueKind == JsonValueKind.Array) return e.EnumerateArray().ToList();
                if (e.ValueKind == JsonValueKind.Object) { var inner = ItemsAt(e, ""); if (inner.Count > 0) return inner; }
            }
        foreach (var prop in root.EnumerateObject()) if (prop.Value.ValueKind == JsonValueKind.Array) return prop.Value.EnumerateArray().ToList();
        return new List<JsonElement>();
    }

    private static readonly string[] NameKeys = { "displayName", "display_value", "name", "fullName", "title", "label", "value", "login", "email", "emailAddress", "key", "id" };

    internal static string? Scalar(JsonElement e) => e.ValueKind switch
    {
        JsonValueKind.String => e.GetString(),
        JsonValueKind.Number => e.GetRawText(),
        JsonValueKind.True => "true",
        JsonValueKind.False => "false",
        _ => null,
    };

    /// <summary>اسم مختصر لكائن متداخل (مسؤول، حالة…): أول حقل اسم معروف فيه.</summary>
    private static string? NameOf(JsonElement obj)
    {
        foreach (var k in NameKeys) if (obj.TryGetProperty(k, out var n) && Scalar(n) is { Length: > 0 } s) return s;
        return null;
    }

    internal static void FlattenInto(Dictionary<string, string?> row, List<string> order, string key, JsonElement e, int depth)
    {
        void Put(string k, string? val)
        {
            if (!row.ContainsKey(k)) { if (order.Count >= MaxColumns && !order.Contains(k)) return; if (!order.Contains(k)) order.Add(k); }
            row[k] = val is { Length: > MaxCell } ? val[..MaxCell] : val;
        }
        switch (e.ValueKind)
        {
            case JsonValueKind.Null: case JsonValueKind.Undefined: Put(key, null); break;
            case JsonValueKind.Object:
                if (NameOf(e) is { } name) { Put(key, name); break; }
                if (depth >= 2) { Put(key, Short(e.GetRawText(), 300)); break; }
                foreach (var p in e.EnumerateObject()) FlattenInto(row, order, key + "." + p.Name, p.Value, depth + 1);
                break;
            case JsonValueKind.Array:
            {
                var parts = new List<string>();
                foreach (var x in e.EnumerateArray())
                {
                    if (parts.Count >= 20) break;
                    var s = x.ValueKind == JsonValueKind.Object ? NameOf(x) : Scalar(x);
                    if (!string.IsNullOrEmpty(s)) parts.Add(s);
                }
                Put(key, parts.Count > 0 ? string.Join("، ", parts) : e.GetArrayLength() == 0 ? null : e.GetArrayLength().ToString());
                break;
            }
            default: Put(key, Scalar(e)); break;
        }
    }

    internal static FetchedTable ToTable(string key, string name, List<JsonElement> items, string? unwrap = null)
    {
        var order = new List<string>(); var rows = new List<Dictionary<string, string?>>();
        foreach (var it in items)
        {
            if (it.ValueKind != JsonValueKind.Object) { rows.Add(new() { ["value"] = Scalar(it) }); if (!order.Contains("value")) order.Add("value"); continue; }
            var row = new Dictionary<string, string?>(StringComparer.OrdinalIgnoreCase);
            foreach (var p in it.EnumerateObject())
            {
                if (unwrap is not null && p.NameEquals(unwrap) && p.Value.ValueKind == JsonValueKind.Object)
                { foreach (var q in p.Value.EnumerateObject()) FlattenInto(row, order, q.Name, q.Value, 0); continue; }
                FlattenInto(row, order, p.Name, p.Value, 0);
            }
            rows.Add(row);
        }
        return FromRows(key, name, order, rows);
    }

    internal static FetchedTable FromRows(string key, string name, List<string> order, List<Dictionary<string, string?>> rows) =>
        new(key, name, order, rows.Select(r => order.Select(h => r.TryGetValue(h, out var x) ? x : null).ToArray()).ToList());

    private static string Short(string? s, int max) { s = (s ?? "").Trim(); return s.Length <= max ? s : s[..max] + "…"; }
    private static string StripTags(string s) => Regex.Replace(Regex.Replace(s ?? "", "<[^>]+>", " "), @"\s+", " ");

    // ---------------- Azure DevOps ----------------
    private static readonly (string Field, string Column)[] AzureColumns =
    {
        ("System.Id", "المعرّف"), ("System.WorkItemType", "النوع"), ("System.Title", "العنوان"), ("System.State", "الحالة"), ("System.Reason", "السبب"),
        ("System.AssignedTo", "المسؤول"), ("System.IterationPath", "السبرنت"), ("System.AreaPath", "المسار"), ("System.Tags", "الوسوم"),
        ("Microsoft.VSTS.Common.Priority", "الأولوية"), ("Microsoft.VSTS.Common.Severity", "الخطورة"), ("Microsoft.VSTS.Scheduling.StoryPoints", "نقاط القصة"),
        ("Microsoft.VSTS.Scheduling.Effort", "الجهد"), ("Microsoft.VSTS.Scheduling.OriginalEstimate", "التقدير الأصلي"), ("Microsoft.VSTS.Scheduling.RemainingWork", "العمل المتبقي"),
        ("Microsoft.VSTS.Scheduling.CompletedWork", "العمل المنجز"), ("System.BoardColumn", "عمود اللوحة"), ("Microsoft.VSTS.Common.ValueArea", "مجال القيمة"),
        ("System.CreatedBy", "أنشأه"), ("System.CreatedDate", "تاريخ الإنشاء"), ("System.ChangedDate", "تاريخ التعديل"), ("Microsoft.VSTS.Common.ActivatedDate", "تاريخ التفعيل"),
        ("Microsoft.VSTS.Common.ResolvedDate", "تاريخ الحل"), ("Microsoft.VSTS.Common.ClosedDate", "تاريخ الإغلاق"), ("System.Parent", "المعرّف الأب"),
    };

    private async Task<List<FetchedTable>> AzureDevOpsAsync(SystemDefinition def, Dictionary<string, string> v, int cap, CancellationToken ct)
    {
        var a = new AzureCall(v);
        var ids = await AzureIdsAsync(a, AzureWiql(v), cap, false, ct);
        var rows = await AzureItemsAsync(a, ids.Take(cap), ct);
        return new() { AzureTable(def, ids.Take(cap).Select(i => rows.GetValueOrDefault(i.ToString())).Where(r => r is not null).Select(r => r!).ToList()) };
    }

    private sealed class AzureCall
    {
        public readonly string Org, Project; private readonly string _basic;
        public AzureCall(Dictionary<string, string> v)
        { Org = Uri.EscapeDataString(v["organization"]); Project = Uri.EscapeDataString(v["project"]); _basic = Convert.ToBase64String(Encoding.UTF8.GetBytes(":" + v["pat"])); }
        public void Auth(HttpRequestMessage r) => r.Headers.TryAddWithoutValidation("Authorization", "Basic " + _basic);
    }

    private static string AzureWiql(Dictionary<string, string> v) =>
        v["wiql"].Length > 0 ? v["wiql"] : "Select [System.Id] From WorkItems Where [System.TeamProject] = @project Order By [System.ChangedDate] Desc";

    /// <summary>معرّفات عناصر استعلام WIQL (طلب واحد خفيف). <paramref name="timePrecision"/> لمقارنة التاريخ بالوقت لا باليوم.</summary>
    private async Task<List<int>> AzureIdsAsync(AzureCall a, string wiql, int cap, bool timePrecision, CancellationToken ct)
    {
        var ids = new List<int>();
        var (doc, _) = await SendAsync(HttpMethod.Post, $"{_azureBase}/{a.Org}/{a.Project}/_apis/wit/wiql?api-version=7.1&$top={cap}{(timePrecision ? "&timePrecision=true" : "")}", a.Auth, JsonSerializer.Serialize(new { query = wiql }), ct);
        using (doc)
            if (At(doc.RootElement, "workItems") is { ValueKind: JsonValueKind.Array } arr)
                foreach (var w in arr.EnumerateArray()) if (w.TryGetProperty("id", out var id) && id.TryGetInt32(out var n)) ids.Add(n);
        return ids;
    }

    /// <summary>تفاصيل العناصر بدفعات 200، صفوفًا خامًا بمعرّفها (قبل حساب الأب والميزة والملحمة).</summary>
    private async Task<Dictionary<string, Dictionary<string, string?>>> AzureItemsAsync(AzureCall a, IEnumerable<int> ids, CancellationToken ct)
    {
        var byId = new Dictionary<string, Dictionary<string, string?>>();
        foreach (var chunk in ids.Chunk(200))
        {
            var (batch, _) = await SendAsync(HttpMethod.Post, $"{_azureBase}/{a.Org}/_apis/wit/workitemsbatch?api-version=7.1", a.Auth,
                JsonSerializer.Serialize(new Dictionary<string, object> { ["ids"] = chunk, ["errorPolicy"] = "Omit" }), ct);
            using (batch)
                foreach (var item in ItemsAt(batch.RootElement, "value"))
                {
                    if (item.ValueKind != JsonValueKind.Object || !item.TryGetProperty("fields", out var f) || f.ValueKind != JsonValueKind.Object) continue;
                    var row = new Dictionary<string, string?>();
                    foreach (var (field, column) in AzureColumns)
                    {
                        if (!f.TryGetProperty(field, out var val)) { row[column] = null; continue; }
                        row[column] = val.ValueKind == JsonValueKind.Object ? NameOf(val) : Scalar(val);
                    }
                    row["المعرّف"] ??= item.TryGetProperty("id", out var iid) ? Scalar(iid) : null;
                    if (row["المعرّف"] is { } key) byId[key] = row;
                }
        }
        return byId;
    }

    /// <summary>الجدول النهائي من الصفوف الخام: الأب والميزة والملحمة من سلسلة الآباء داخل المجموعة كلها (تُعاد في كل مرة،
    /// فتغيّر عنوان أب ينعكس على أبنائه وإن لم يتغيّروا هم).</summary>
    internal static FetchedTable AzureTable(SystemDefinition def, List<Dictionary<string, string?>> rows)
    {
        var byId = new Dictionary<string, Dictionary<string, string?>>();
        foreach (var r in rows) if (r.GetValueOrDefault("المعرّف") is { } key) byId[key] = r;
        foreach (var row in rows)
        {
            string? parentTitle = null, feature = null, epic = null; var cur = row; var guard = 0;
            while (cur.GetValueOrDefault("المعرّف الأب") is { Length: > 0 } pid && byId.TryGetValue(pid, out var parent) && guard++ < 6)
            {
                parentTitle ??= parent.GetValueOrDefault("العنوان");
                var type = parent.GetValueOrDefault("النوع") ?? "";
                if (type.Equals("Feature", StringComparison.OrdinalIgnoreCase)) feature ??= parent.GetValueOrDefault("العنوان");
                if (type.Equals("Epic", StringComparison.OrdinalIgnoreCase)) epic ??= parent.GetValueOrDefault("العنوان");
                cur = parent;
            }
            row["عنوان الأب"] = parentTitle; row["الميزة"] = feature; row["الملحمة"] = epic;
        }
        var order = AzureColumns.Select(c => c.Column).Concat(new[] { "عنوان الأب", "الميزة", "الملحمة" }).ToList();
        // أعمدة لا قيمة لها في أي صف (حقول إجراء آخر) تُحذف
        order = order.Where(h => h is "المعرّف" or "النوع" or "العنوان" or "الحالة" || rows.Any(r => !string.IsNullOrEmpty(r.GetValueOrDefault(h)))).ToList();
        return FromRows("work_items", def.Datasets[0].Name, order, rows);
    }

    // ---------------- سحب المتغيّر فقط ----------------

    /// <summary>هل يدعم النظام سحب المتغيّر فقط (الباقي يُسحب كاملًا في كل مرة).</summary>
    public static bool SupportsIncremental(SystemDefinition def) => def.Custom == "azure_devops";

    /// <summary>مفتاح حالة السحب: يتغيّر بتغيّر ما يحدد مجموعة العناصر (المنظمة/المشروع/الاستعلام) فتُهمل الحالة القديمة.</summary>
    public static string StateKey(SystemDefinition def, IReadOnlyDictionary<string, string> rawValues)
    {
        var v = Prepare(def, rawValues);
        var text = string.Join("\n", def.Fields.Where(f => !f.Secret).Select(f => f.Key + "=" + v.GetValueOrDefault(f.Key, "")));
        return Convert.ToHexString(System.Security.Cryptography.SHA256.HashData(Encoding.UTF8.GetBytes(def.Key + "\n" + text)))[..32];
    }

    /// <summary>
    /// سحب مع حالة سابقة: إن دعم النظام سحب المتغيّر ووُجدت حالة صالحة، يُجلب ما تغيّر منذ آخر سحب فقط ويُدمج مع المحفوظ.
    /// لـAzure DevOps: طلب واحد لمعرّفات المجموعة الحالية (يكشف المحذوف والخارج من الاستعلام)، وطلب واحد لمعرّفات ما تغيّر
    /// في المشروع منذ آخر سحب (ناقص هامش 10 دقائق)، ثم تفاصيل المتغيّر والجديد فقط. بلا حالة صالحة أو عند أي تعذّر: سحب كامل.
    /// </summary>
    public async Task<FetchOutcome> FetchWithStateAsync(SystemDefinition def, IReadOnlyDictionary<string, string> rawValues, FetchState? prior, CancellationToken ct)
    {
        if (!SupportsIncremental(def))
            return new FetchOutcome(await FetchAsync(def, rawValues, null, ct), null, false, null);
        var missing = Missing(def, rawValues);
        if (missing.Count > 0) throw new SystemFetchException("حقول مطلوبة ناقصة: " + string.Join("، ", missing));
        var v = Prepare(def, rawValues);
        var key = StateKey(def, rawValues);
        var a = new AzureCall(v);
        var started = DateTime.UtcNow;
        var ids = (await AzureIdsAsync(a, AzureWiql(v), MaxRecords, false, ct)).Take(MaxRecords).ToList();

        if (prior is not null && prior.Key == key && prior.Rows.Count > 0)
        {
            try
            {
                var since = prior.SyncedAt.AddMinutes(-10).ToString("yyyy-MM-ddTHH:mm:ssZ", System.Globalization.CultureInfo.InvariantCulture);
                var changed = await AzureIdsAsync(a, $"Select [System.Id] From WorkItems Where [System.TeamProject] = @project And [System.ChangedDate] >= '{since}'", MaxRecords, true, ct);
                if (changed.Count < MaxRecords) // بلوغ السقف = لا نثق بأن القائمة كاملة
                {
                    var cached = new Dictionary<string, Dictionary<string, string?>>();
                    foreach (var r in prior.Rows) if (r.GetValueOrDefault("المعرّف") is { } id) cached[id] = r;
                    var changedSet = changed.ToHashSet();
                    var need = ids.Where(i => changedSet.Contains(i) || !cached.ContainsKey(i.ToString())).ToList();
                    var needSet = need.ToHashSet(); var idSet = ids.ToHashSet();
                    var fresh = need.Count == 0 ? new() : await AzureItemsAsync(a, need, ct);
                    var merged = new List<Dictionary<string, string?>>(ids.Count);
                    foreach (var i in ids)
                    {
                        var k = i.ToString();
                        if (fresh.TryGetValue(k, out var f)) merged.Add(f);
                        else if (!needSet.Contains(i) && cached.TryGetValue(k, out var c)) merged.Add(c);
                    }
                    var removed = cached.Keys.Count(k => !int.TryParse(k, out var n) || !idSet.Contains(n));
                    // هامش الدقائق العشر يعيد جلب ما سُحب قبل قليل: ما طابق المحفوظ حرفيًّا لا يُعدّ تغييرًا
                    var really = fresh.Count(f => !cached.TryGetValue(f.Key, out var old) || AzureColumns.Any(c => f.Value.GetValueOrDefault(c.Column) != old.GetValueOrDefault(c.Column)));
                    var unchanged = really == 0 && removed == 0 && merged.Count == prior.Rows.Count;
                    var table = AzureTable(def, merged);
                    return new FetchOutcome(new() { table }, new FetchState(key, prior.FullAt, started, merged), true, new FetchDelta(really, removed, merged.Count, unchanged));
                }
            }
            catch (SystemFetchException) { /* الاستعلام الجزئي لم ينجح: يُكمل بسحب كامل */ }
        }

        var all = await AzureItemsAsync(a, ids, ct);
        var rows = ids.Select(i => all.GetValueOrDefault(i.ToString())).Where(r => r is not null).Select(r => r!).ToList();
        return new FetchOutcome(new() { AzureTable(def, rows) }, new FetchState(key, started, started, rows), false, null);
    }

    // ---------------- Odoo (JSON-RPC) ----------------
    private static readonly (string Key, string Model, string[] Fields)[] OdooModels =
    {
        ("invoices", "account.move", new[] { "name", "partner_id", "move_type", "invoice_date", "invoice_date_due", "amount_untaxed", "amount_total", "amount_residual", "state", "payment_state", "currency_id", "invoice_user_id" }),
        ("sales_orders", "sale.order", new[] { "name", "partner_id", "date_order", "amount_untaxed", "amount_total", "state", "invoice_status", "user_id", "team_id" }),
        ("stock", "stock.quant", new[] { "product_id", "location_id", "quantity", "reserved_quantity", "in_date" }),
    };

    private async Task<JsonElement> OdooCallAsync(string url, string service, string method, object[] args, CancellationToken ct)
    {
        var body = JsonSerializer.Serialize(new { jsonrpc = "2.0", method = "call", id = 1, @params = new { service, method, args } });
        var (doc, _) = await SendAsync(HttpMethod.Post, url + "/jsonrpc", null, body, ct);
        using (doc)
        {
            if (doc.RootElement.TryGetProperty("error", out var err))
                throw new SystemFetchException("Odoo: " + Short(At(err, "data.message") is { } m ? Scalar(m) : err.GetRawText(), 220));
            return doc.RootElement.TryGetProperty("result", out var r) ? r.Clone() : default;
        }
    }

    private async Task<List<FetchedTable>> OdooAsync(SystemDefinition def, Dictionary<string, string> v, int cap, bool testOnly, CancellationToken ct)
    {
        var uid = await OdooCallAsync(v["url"], "common", "authenticate", new object[] { v["db"], v["user"], v["api_key"], new { } }, ct);
        if (uid.ValueKind != JsonValueKind.Number) throw new SystemFetchException("Odoo رفض بيانات الدخول — راجع قاعدة البيانات واسم المستخدم ومفتاح API.");
        var tables = new List<FetchedTable>();
        foreach (var (key, model, fields) in OdooModels)
        {
            var name = def.Datasets.First(d => d.Key == key).Name; var items = new List<JsonElement>();
            try
            {
                for (var offset = 0; items.Count < cap; offset += 1000)
                {
                    var res = await OdooCallAsync(v["url"], "object", "execute_kw", new object[] { v["db"], uid.GetInt32(), v["api_key"], model, "search_read", new object[] { Array.Empty<object>() },
                        new { fields, limit = Math.Min(1000, cap - items.Count), offset } }, ct);
                    if (res.ValueKind != JsonValueKind.Array || res.GetArrayLength() == 0) break;
                    items.AddRange(res.EnumerateArray());
                    if (res.GetArrayLength() < 1000) break;
                }
            }
            catch (SystemFetchException) when (tables.Count > 0 || key != "invoices") { continue; }   // وحدة غير مثبّتة أو بلا صلاحية
            // حقول many2one تأتي [id, name]: نأخذ الاسم
            var order = new List<string>(); var rows = new List<Dictionary<string, string?>>();
            foreach (var it in items)
            {
                var row = new Dictionary<string, string?>();
                foreach (var p in it.EnumerateObject())
                {
                    if (!order.Contains(p.Name)) order.Add(p.Name);
                    row[p.Name] = p.Value.ValueKind == JsonValueKind.Array && p.Value.GetArrayLength() == 2 ? Scalar(p.Value[1]) : p.Value.ValueKind == JsonValueKind.False ? null : Scalar(p.Value);
                }
                rows.Add(row);
            }
            if (rows.Count > 0) tables.Add(FromRows(key, name, order, rows));
            if (testOnly && tables.Count > 0) break;
        }
        if (tables.Count == 0) throw new SystemFetchException("الاتصال بـ Odoo نجح لكن لا بيانات في الفواتير أو أوامر البيع أو المخزون.");
        return tables;
    }

    // ---------------- Google Sheets ----------------
    private async Task<List<FetchedTable>> GoogleSheetsAsync(SystemDefinition def, Dictionary<string, string> v, int cap, CancellationToken ct)
    {
        var id = Regex.Match(v["spreadsheet"], @"/spreadsheets/d/([A-Za-z0-9_-]+)") is { Success: true } m ? m.Groups[1].Value : v["spreadsheet"];
        var url = $"https://sheets.googleapis.com/v4/spreadsheets/{Uri.EscapeDataString(id)}/values/{Uri.EscapeDataString(v["range"])}?key={Uri.EscapeDataString(v["api_key"])}";
        var (doc, _) = await SendAsync(HttpMethod.Get, url, null, null, ct);
        using (doc)
        {
            var lines = ItemsAt(doc.RootElement, "values");
            if (lines.Count < 2) throw new SystemFetchException("الورقة فارغة أو فيها صف العناوين فقط.");
            var headers = new List<string>();
            foreach (var h in lines[0].EnumerateArray()) { var name = (Scalar(h) ?? "").Trim(); if (name.Length == 0) name = "عمود " + (headers.Count + 1); while (headers.Contains(name)) name += "_"; headers.Add(name); }
            var rows = lines.Skip(1).Take(cap).Select(line => { var cells = line.EnumerateArray().Select(Scalar).ToArray(); return headers.Select((_, i) => i < cells.Length ? cells[i] : null).ToArray(); }).ToList();
            return new() { new FetchedTable("sheet", v["range"], headers, rows) };
        }
    }

    // ---------------- API عام ----------------
    private async Task<List<FetchedTable>> GenericApiAsync(SystemDefinition def, Dictionary<string, string> v, int cap, CancellationToken ct)
    {
        var auth = await AuthAsync(new RestAuth("header", "{header_value|raw}", Name: "{header_name|raw}"), v, ct);
        var (doc, _) = await SendAsync(HttpMethod.Get, v["url"], auth, null, ct);
        using (doc)
        {
            var items = ItemsAt(doc.RootElement, v["items_path"]).Take(cap).ToList();
            if (items.Count == 0) throw new SystemFetchException("الرد لا يحتوي مصفوفة سجلات" + (v["items_path"].Length > 0 ? $" عند المسار «{v["items_path"]}»." : " — حدّد مسار المصفوفة."));
            return new() { ToTable("records", v["table_name"], items) };
        }
    }

    // ---------------- SQL Server ----------------
    private static readonly Regex SqlForbidden = new(@"\b(insert|update|delete|merge|drop|alter|create|truncate|exec|execute|grant|revoke|deny|into|backup|restore|shutdown|openrowset|opendatasource|xp_\w+|sp_\w+)\b", RegexOptions.IgnoreCase | RegexOptions.Compiled);

    /// <summary>جملة قراءة واحدة: تبدأ بـ SELECT/WITH، بلا فاصلة منقوطة ولا كلمات تعديل.</summary>
    public static string? SqlProblem(string query)
    {
        var q = Regex.Replace(query ?? "", @"--[^\n]*|/\*[\s\S]*?\*/", " ").Trim().TrimEnd(';').Trim();
        if (q.Length == 0) return "اكتب استعلام القراءة.";
        if (!Regex.IsMatch(q, @"^(select|with)\b", RegexOptions.IgnoreCase)) return "الاستعلام يجب أن يبدأ بـ SELECT.";
        var bare = Regex.Replace(q, @"'(?:[^']|'')*'", "''");
        if (bare.Contains(';')) return "جملة واحدة فقط.";
        return SqlForbidden.IsMatch(bare) ? "الاستعلام للقراءة فقط." : null;
    }

    private async Task<List<FetchedTable>> SqlAsync(SystemDefinition def, Dictionary<string, string> v, int cap, CancellationToken ct)
    {
        if (SqlProblem(v["query"]) is { } problem) throw new SystemFetchException(problem);
        var host = v["server"].Split(',')[0].Split('\\')[0].Replace("tcp:", "", StringComparison.OrdinalIgnoreCase).Trim();
        if (!_allowPrivate)
        {
            IPAddress[] addrs;
            try { addrs = IPAddress.TryParse(host, out var lit) ? new[] { lit } : await Dns.GetHostAddressesAsync(host, ct); }
            catch (Exception) { throw new SystemFetchException($"تعذّر حل اسم الخادم «{host}»."); }
            if (addrs.Length == 0 || addrs.Any(a => !RenderNetworkPolicy.IsPublic(a))) throw new SystemFetchException("الخادم يجب أن يكون على عنوان عام يصل إليه خادم المنصة.");
        }
        var cs = new SqlConnectionStringBuilder
        {
            DataSource = v["server"], InitialCatalog = v["database"], UserID = v["user"], Password = v["password"], Encrypt = true, TrustServerCertificate = true,
            ConnectTimeout = 15, ApplicationIntent = ApplicationIntent.ReadOnly, ApplicationName = "JeemConnector",
        }.ConnectionString;
        try
        {
            await using var cn = new SqlConnection(cs); await cn.OpenAsync(ct);
            await using var cmd = cn.CreateCommand(); cmd.CommandText = v["query"].Trim().TrimEnd(';'); cmd.CommandTimeout = 60;
            await using var rd = await cmd.ExecuteReaderAsync(ct);
            var headers = new List<string>();
            for (var i = 0; i < rd.FieldCount && i < MaxColumns; i++) { var n = rd.GetName(i); if (string.IsNullOrWhiteSpace(n)) n = "عمود " + (i + 1); while (headers.Contains(n)) n += "_"; headers.Add(n); }
            var rows = new List<string?[]>();
            while (rows.Count < cap && await rd.ReadAsync(ct))
            {
                var row = new string?[headers.Count];
                for (var i = 0; i < headers.Count; i++)
                {
                    if (rd.IsDBNull(i)) continue;
                    var val = rd.GetValue(i);
                    var s = val switch { DateTime d => d.ToString("yyyy-MM-dd HH:mm:ss"), DateTimeOffset d => d.ToString("yyyy-MM-dd HH:mm:ss"), byte[] => null, IFormattable f => f.ToString(null, System.Globalization.CultureInfo.InvariantCulture), _ => val.ToString() };
                    row[i] = s is { Length: > MaxCell } ? s[..MaxCell] : s;
                }
                rows.Add(row);
            }
            return new() { new FetchedTable("records", v["table_name"], headers, rows) };
        }
        catch (SqlException ex) { throw new SystemFetchException("قاعدة البيانات: " + Short(ex.Message, 220)); }
    }
}
