using System.Net;
using System.Text;
using System.Text.Json;
using ChatToDashboard.Api.ExternalSystems;
using Xunit;

namespace ChatToDashboard.Api.Tests;

public class ExternalSystemsTests
{
    private sealed class Fake : HttpMessageHandler
    {
        public readonly List<HttpRequestMessage> Requests = new();
        public readonly List<string> Bodies = new();
        public Func<HttpRequestMessage, string, HttpResponseMessage> Reply = (_, _) => Json("[]");
        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken ct)
        {
            Requests.Add(request);
            var body = request.Content is null ? "" : await request.Content.ReadAsStringAsync(ct);
            Bodies.Add(body);
            return Reply(request, body);
        }
    }

    private static HttpResponseMessage Json(string body, HttpStatusCode code = HttpStatusCode.OK) =>
        new(code) { Content = new StringContent(body, Encoding.UTF8, "application/json") };

    private static (SystemFetcher, Fake) Make() { var f = new Fake(); return (new SystemFetcher(new HttpClient(f)), f); }

    private static Dictionary<string, string> Demo(SystemDefinition d)
    {
        var v = new Dictionary<string, string>();
        foreach (var f in d.Fields) v[f.Key] = f.Type == "url" ? "https://acme.example.com" : f.Key is "dc" ? "com" : f.Type == "textarea" ? "SELECT 1" : "x1";
        return v;
    }

    [Fact]
    public void SyncInterval_OnlyAllowedValues()
    {
        Assert.Equal(60, OrgSystemStore.NormalizeInterval(60));
        Assert.Equal(1440, OrgSystemStore.NormalizeInterval(1440));
        Assert.Equal(0, OrgSystemStore.NormalizeInterval(null));
        Assert.Equal(0, OrgSystemStore.NormalizeInterval(7));    // ليست من القائمة
        Assert.Equal(0, OrgSystemStore.NormalizeInterval(1));    // لا مزامنة كل دقيقة
        Assert.Equal(0, OrgSystemStore.NormalizeInterval(-15));
        Assert.Equal(15, OrgSystemStore.SyncIntervals.Where(m => m > 0).Min());
    }

    [Fact]
    public void Catalog_IsConsistent()
    {
        Assert.Equal(22, SystemCatalog.All.Count); // 21 مصدر بيانات + بريد المنصة (خدمة)
        Assert.Equal(SystemCatalog.All.Count, SystemCatalog.All.Select(d => d.Key).Distinct().Count());
        var cats = SystemCatalog.Categories.Select(c => c.Key).ToHashSet();
        var custom = new[] { "azure_devops", "odoo", "google_sheets", "generic_api", "sql_database" };
        foreach (var d in SystemCatalog.All)
        {
            Assert.Matches("^[a-z0-9_]+$", d.Key);
            Assert.Contains(d.Category, cats);
            Assert.False(string.IsNullOrWhiteSpace(d.Name)); Assert.False(string.IsNullOrWhiteSpace(d.NameEn));
            Assert.NotEmpty(d.Fields); if (d.IsService) { Assert.Empty(d.Datasets); continue; } Assert.NotEmpty(d.Datasets);
            Assert.Equal(d.Fields.Length, d.Fields.Select(f => f.Key).Distinct().Count());
            if (d.Custom is not null) { Assert.Contains(d.Custom, custom); continue; }
            // كل {حقل} في العناوين والمصادقة معرَّف في حقول النظام
            var keys = d.Fields.Select(f => f.Key).Append("offset").ToHashSet();
            var texts = d.Datasets.SelectMany(x => new[] { x.Url, x.Body ?? "" }).Concat(new[] { d.Auth?.Value ?? "", d.Auth?.TokenUrl ?? "", d.Auth?.Name ?? "", d.Auth?.Scope ?? "" });
            foreach (var t in texts)
                foreach (System.Text.RegularExpressions.Match m in System.Text.RegularExpressions.Regex.Matches(t, @"\{([a-zA-Z_][a-zA-Z0-9_]*)(\|raw)?\}"))
                    Assert.True(keys.Contains(m.Groups[1].Value), $"{d.Key}: {{{m.Groups[1].Value}}} غير معرَّف");
            // العنوان بعد الملء https صالح
            var v = SystemFetcher.Prepare(d, Demo(d));
            foreach (var ds in d.Datasets)
            {
                var url = SystemFetcher.Fill(ds.Url, v).Replace("{offset}", "1");
                Assert.True(Uri.TryCreate(url, UriKind.Absolute, out var u) && u.Scheme == "https", $"{d.Key}/{ds.Key}: {url}");
            }
        }
        Assert.Contains(SystemCatalog.All, d => d.Key == "azure_devops");
    }

    [Fact]
    public void Fill_EscapesValues_AndKeepsRaw()
    {
        var v = new Dictionary<string, string> { ["a"] = "x y/z", ["b"] = "x y" };
        Assert.Equal("p/x%20y%2Fz?q=x y&o={offset}", SystemFetcher.Fill("p/{a}?q={b|raw}&o={offset}", v));
        Assert.Equal("https://acme.example.com", SystemFetcher.NormalizeBaseUrl(" acme.example.com/ "));
    }

    [Fact]
    public void Missing_ListsRequiredFieldsOnly()
    {
        var d = SystemCatalog.Find("generic_api")!;
        Assert.Single(SystemFetcher.Missing(d, new Dictionary<string, string>()));
        Assert.Empty(SystemFetcher.Missing(d, new Dictionary<string, string> { ["url"] = "https://a.example.com/x" }));
    }

    [Fact]
    public void ToTable_FlattensNested_AndUnwraps()
    {
        using var doc = JsonDocument.Parse("""
        [{"id":1,"fields":{"summary":"أ","status":{"name":"Done","id":"3"},"assignee":{"displayName":"سارة"},"labels":["x","y"],"geo":{"lat":1.5,"lng":2}}},
         {"id":2,"fields":{"summary":"ب","status":null,"extra":true}}]
        """);
        var t = SystemFetcher.ToTable("k", "n", doc.RootElement.EnumerateArray().ToList(), "fields");
        Assert.Equal(new[] { "id", "summary", "status", "assignee", "labels", "geo.lat", "geo.lng", "extra" }, t.Headers);
        Assert.Equal(new[] { "1", "أ", "Done", "سارة", "x، y", "1.5", "2", null }, t.Rows[0]);
        Assert.Equal("true", t.Rows[1][7]); Assert.Null(t.Rows[1][2]);
    }

    [Fact]
    public void ItemsAt_AutoDetects()
    {
        using var a = JsonDocument.Parse("""{"result":{"totalCount":2,"items":[{"a":1},{"a":2}]}}""");
        Assert.Equal(2, SystemFetcher.ItemsAt(a.RootElement, "").Count);
        using var b = JsonDocument.Parse("""{"meta":1,"tickets":[{"a":1}]}""");
        Assert.Single(SystemFetcher.ItemsAt(b.RootElement, ""));
        using var c = JsonDocument.Parse("""{"@odata.nextLink":"u","value":[]}""");
        Assert.Equal("u", SystemFetcher.At(c.RootElement, "@odata.nextLink")!.Value.GetString());
        Assert.Equal("https://h/2", SystemFetcher.NextLink("<https://h/9>; rel=\"prev\", <https://h/2>; rel=\"next\""));
    }

    [Fact]
    public async Task Rest_Bearer_LinkPaging_GitHub()
    {
        var (fetcher, fake) = Make();
        fake.Reply = (r, _) =>
        {
            var page2 = r.RequestUri!.Query.Contains("page=2");
            var res = Json(page2 ? """[{"number":3,"title":"c","user":{"login":"u"}}]""" : """[{"number":1,"title":"a","user":{"login":"u"}},{"number":2,"title":"b","user":{"login":"v"}}]""");
            if (!page2) res.Headers.TryAddWithoutValidation("Link", $"<https://api.github.com{r.RequestUri.AbsolutePath}?state=all&per_page=100&page=2>; rel=\"next\"");
            return res;
        };
        var d = SystemCatalog.Find("github")!;
        var v = Demo(d);
        var tables = await fetcher.FetchAsync(d, v, null, default);
        Assert.Equal(3, tables[0].Rows.Count);
        Assert.Equal("Bearer x1", fake.Requests[0].Headers.GetValues("Authorization").Single());
        Assert.Contains("user", tables[0].Headers);
        Assert.Equal("u", tables[0].Rows[0][tables[0].Headers.IndexOf("user")]);
    }

    [Fact]
    public async Task Rest_NextUrl_OnAnotherHost_IsRefused()
    {
        var (fetcher, fake) = Make();
        fake.Reply = (_, _) => Json("""{"tickets":[{"id":1}],"meta":{"has_more":true},"links":{"next":"https://evil.example.net/steal"}}""");
        var d = SystemCatalog.Find("zendesk")!;
        var ex = await Assert.ThrowsAsync<SystemFetchException>(() => fetcher.FetchAsync(d, Demo(d), null, default));
        Assert.Contains("خادم آخر", ex.Message);
        Assert.Single(fake.Requests);
    }

    [Fact]
    public async Task Rest_Cursor_And_Unwrap_HubSpot()
    {
        var (fetcher, fake) = Make();
        fake.Reply = (r, _) => Json(r.RequestUri!.Query.Contains("after=A2")
            ? """{"results":[{"id":"3","properties":{"dealname":"c","amount":"30"}}]}"""
            : """{"results":[{"id":"1","properties":{"dealname":"a","amount":"10"}},{"id":"2","properties":{"dealname":"b","amount":"20"}}],"paging":{"next":{"after":"A2"}}}""");
        var d = SystemCatalog.Find("hubspot")!;
        var tables = await fetcher.FetchAsync(d, Demo(d), 2, default);   // اختبار اتصال: أول جدول، حد 2
        Assert.Single(tables); Assert.Equal(2, tables[0].Rows.Count);
        Assert.Contains("dealname", tables[0].Headers);
    }

    [Fact]
    public async Task OAuthRefresh_GetsToken_ThenCalls()
    {
        var (fetcher, fake) = Make();
        fake.Reply = (r, body) => r.Method == HttpMethod.Post && body.Contains("grant_type=refresh_token")
            ? Json("""{"access_token":"TKN"}""")
            : Json("""{"records":[{"Id":"1","Name":"A","attributes":{"type":"Opportunity"}}],"done":true}""");
        var d = SystemCatalog.Find("salesforce")!;
        var tables = await fetcher.FetchAsync(d, Demo(d), 5, default);
        Assert.Single(tables[0].Rows);
        Assert.Equal("Bearer TKN", fake.Requests[1].Headers.GetValues("Authorization").Single());
    }

    [Fact]
    public async Task Errors_AreReadable_AndCarryNoSecret()
    {
        var (fetcher, fake) = Make();
        fake.Reply = (_, _) => Json("""{"message":"Bad credentials"}""", HttpStatusCode.Unauthorized);
        var d = SystemCatalog.Find("github")!;
        var v = Demo(d); v["token"] = "SECRET-TOKEN-123";
        var ex = await Assert.ThrowsAsync<SystemFetchException>(() => fetcher.FetchAsync(d, v, 5, default));
        Assert.Contains("401", ex.Message); Assert.DoesNotContain("SECRET-TOKEN-123", ex.Message);
    }

    [Fact]
    public async Task AzureDevOps_Wiql_Batch_ParentChain()
    {
        var (fetcher, fake) = Make();
        fake.Reply = (r, _) => r.RequestUri!.AbsolutePath.EndsWith("/wiql")
            ? Json("""{"workItems":[{"id":1},{"id":2},{"id":3}]}""")
            : Json("""
            {"value":[
             {"id":1,"fields":{"System.Id":1,"System.WorkItemType":"Epic","System.Title":"ملحمة","System.State":"Active"}},
             {"id":2,"fields":{"System.Id":2,"System.WorkItemType":"Feature","System.Title":"ميزة","System.State":"Active","System.Parent":1}},
             {"id":3,"fields":{"System.Id":3,"System.WorkItemType":"User Story","System.Title":"قصة","System.State":"Closed","System.Parent":2,
                "System.AssignedTo":{"displayName":"منى","uniqueName":"m@x"},"Microsoft.VSTS.Scheduling.StoryPoints":5.0,"System.IterationPath":"P\\Sprint 4"}}]}
            """);
        var d = SystemCatalog.Find("azure_devops")!;
        var t = (await fetcher.FetchAsync(d, new Dictionary<string, string> { ["organization"] = "org", ["project"] = "My Proj", ["pat"] = "PAT" }, null, default))[0];
        Assert.Equal(3, t.Rows.Count);
        string? Cell(int row, string col) => t.Rows[row][t.Headers.IndexOf(col)];
        Assert.Equal("User Story", Cell(2, "النوع")); Assert.Equal("Closed", Cell(2, "الحالة")); Assert.Equal("منى", Cell(2, "المسؤول"));
        Assert.Equal("ميزة", Cell(2, "الميزة")); Assert.Equal("ملحمة", Cell(2, "الملحمة")); Assert.Equal("ميزة", Cell(2, "عنوان الأب"));
        Assert.DoesNotContain("الخطورة", t.Headers);   // عمود بلا قيمة يُحذف
        Assert.Contains("My%20Proj", fake.Requests[0].RequestUri!.AbsoluteUri);
        Assert.Equal("Basic " + Convert.ToBase64String(Encoding.UTF8.GetBytes(":PAT")), fake.Requests[0].Headers.GetValues("Authorization").Single());
    }

    private static string AzItem(int id, string type, string title, int? parent = null, string state = "Active") =>
        "{\"id\":" + id + ",\"fields\":{\"System.Id\":" + id + ",\"System.WorkItemType\":\"" + type + "\",\"System.Title\":\"" + title + "\",\"System.State\":\"" + state + "\""
        + (parent is null ? "" : ",\"System.Parent\":" + parent) + "}}";

    [Fact]
    public async Task AzureDevOps_Incremental_FetchesOnlyChangedAndNew()
    {
        var (fetcher, fake) = Make();
        var d = SystemCatalog.Find("azure_devops")!;
        var values = new Dictionary<string, string> { ["organization"] = "org", ["project"] = "P", ["pat"] = "PAT" };
        // 1) سحب كامل يبني الحالة
        fake.Reply = (r, _) => r.RequestUri!.AbsolutePath.EndsWith("/wiql") ? Json("""{"workItems":[{"id":1},{"id":2},{"id":3}]}""")
            : Json($$"""{"value":[{{AzItem(1, "Epic", "ملحمة")}},{{AzItem(2, "Feature", "ميزة", 1)}},{{AzItem(3, "Task", "مهمة", 2)}}]}""");
        var full = await fetcher.FetchWithStateAsync(d, values, null, default);
        Assert.False(full.Incremental); Assert.Null(full.Delta); Assert.Equal(3, full.State!.Rows.Count); Assert.Equal(3, full.Tables[0].Rows.Count);
        Assert.True(SystemFetcher.SupportsIncremental(d)); Assert.False(SystemFetcher.SupportsIncremental(SystemCatalog.Find("jira")!));

        // 2) سحب جزئي: المجموعة صارت [1,2,4] (3 حُذف، 4 جديد)، والمتغيّر [2, 99] (99 خارج استعلامنا)
        fake.Requests.Clear(); fake.Bodies.Clear();
        fake.Reply = (r, body) =>
        {
            if (r.RequestUri!.AbsolutePath.EndsWith("/wiql"))
                return r.RequestUri!.Query.Contains("timePrecision=true") ? Json("""{"workItems":[{"id":2},{"id":99}]}""") : Json("""{"workItems":[{"id":1},{"id":2},{"id":4}]}""");
            return Json($$"""{"value":[{{AzItem(2, "Feature", "ميزة معدَّلة", 1)}},{{AzItem(4, "Task", "مهمة جديدة", 2)}}]}""");
        };
        var inc = await fetcher.FetchWithStateAsync(d, values, full.State, default);
        Assert.True(inc.Incremental);
        Assert.Equal(new FetchDelta(2, 1, 3, false), inc.Delta);
        var batch = fake.Requests.Select((r, i) => (r, i)).Where(x => x.r.RequestUri!.AbsolutePath.EndsWith("/workitemsbatch")).ToList();
        Assert.Single(batch);
        Assert.Contains("\"ids\":[2,4]", fake.Bodies[batch[0].i]);                       // لا 1 (لم يتغيّر) ولا 99 (خارج المجموعة)
        Assert.Contains(fake.Requests, r => r.RequestUri!.Query.Contains("timePrecision=true"));
        var t = inc.Tables[0];
        string? Cell(int row, string col) => t.Rows[row][t.Headers.IndexOf(col)];
        Assert.Equal(new[] { "1", "2", "4" }, t.Rows.Select(r => r[t.Headers.IndexOf("المعرّف")]).ToArray());
        Assert.Equal("ملحمة", Cell(0, "العنوان"));                                          // من الحالة المحفوظة
        Assert.Equal("ميزة معدَّلة", Cell(1, "العنوان"));
        Assert.Equal("ميزة معدَّلة", Cell(2, "الميزة")); Assert.Equal("ملحمة", Cell(2, "الملحمة"));  // السلسلة تُعاد على المدموج
        Assert.Equal(full.State.FullAt, inc.State!.FullAt); Assert.True(inc.State.SyncedAt >= full.State.SyncedAt);

        // 3) لا تغيير: بلا أي طلب تفاصيل
        fake.Requests.Clear(); fake.Bodies.Clear();
        fake.Reply = (r, body) => r.RequestUri!.Query.Contains("timePrecision=true") ? Json("""{"workItems":[]}""") : Json("""{"workItems":[{"id":1},{"id":2},{"id":4}]}""");
        var same = await fetcher.FetchWithStateAsync(d, values, inc.State, default);
        Assert.True(same.Delta!.Unchanged); Assert.Equal(2, fake.Requests.Count);
        Assert.Equal(3, same.Tables[0].Rows.Count);

        // 3ب) عنصر أُعيد جلبه (ضمن هامش الأمان) بلا أي فرق عن المحفوظ: لا يُعدّ تغييرًا
        fake.Reply = (r, body) => r.RequestUri!.AbsolutePath.EndsWith("/workitemsbatch") ? Json("{\"value\":[" + AzItem(2, "Feature", "ميزة معدَّلة", 1) + "]}")
            : r.RequestUri!.Query.Contains("timePrecision=true") ? Json("""{"workItems":[{"id":2}]}""") : Json("""{"workItems":[{"id":1},{"id":2},{"id":4}]}""");
        var refetched = await fetcher.FetchWithStateAsync(d, values, same.State, default);
        Assert.Equal(new FetchDelta(0, 0, 3, true), refetched.Delta);

        // 4) تغيّر الإعداد (مشروع آخر) يُهمل الحالة → سحب كامل
        fake.Reply = (r, _) => r.RequestUri!.AbsolutePath.EndsWith("/wiql") ? Json("""{"workItems":[{"id":7}]}""") : Json($$"""{"value":[{{AzItem(7, "Bug", "علّة")}}]}""");
        var other = await fetcher.FetchWithStateAsync(d, new Dictionary<string, string>(values) { ["project"] = "Other" }, inc.State, default);
        Assert.False(other.Incremental); Assert.Single(other.Tables[0].Rows);
        Assert.NotEqual(inc.State.Key, other.State!.Key);

        // 5) فشل استعلام المتغيّر → سحب كامل لا خطأ
        fake.Requests.Clear();
        fake.Reply = (r, body) =>
        {
            if (r.RequestUri!.Query.Contains("timePrecision=true")) return new HttpResponseMessage(System.Net.HttpStatusCode.BadRequest) { Content = new StringContent("{}") };
            return r.RequestUri!.AbsolutePath.EndsWith("/wiql") ? Json("""{"workItems":[{"id":1},{"id":2},{"id":4}]}""")
                : Json($$"""{"value":[{{AzItem(1, "Epic", "ملحمة")}},{{AzItem(2, "Feature", "ميزة", 1)}},{{AzItem(4, "Task", "مهمة", 2)}}]}""");
        };
        var fallback = await fetcher.FetchWithStateAsync(d, values, inc.State, default);
        Assert.False(fallback.Incremental); Assert.Equal(3, fallback.Tables[0].Rows.Count);
    }

    [Fact]
    public async Task GenericApi_HeaderAndAutoPath()
    {
        var (fetcher, fake) = Make();
        fake.Reply = (_, _) => Json("""{"result":{"items":[{"رقم":1,"الحالة":"مفتوح"},{"رقم":2,"الحالة":"مغلق"}]}}""");
        var d = SystemCatalog.Find("generic_api")!;
        var t = (await fetcher.FetchAsync(d, new Dictionary<string, string> { ["url"] = "https://api.example.com/x", ["header_name"] = "X-Key", ["header_value"] = "K", ["table_name"] = "طلبات" }, null, default))[0];
        Assert.Equal("طلبات", t.Name); Assert.Equal(2, t.Rows.Count);
        Assert.Equal("K", fake.Requests[0].Headers.GetValues("X-Key").Single());
    }

    [Fact]
    public async Task GuardedFetcher_RefusesHttp()
    {
        var f = new SystemFetcher(new HttpClient(new Fake()), allowPrivate: false);
        var d = SystemCatalog.Find("generic_api")!;
        var ex = await Assert.ThrowsAsync<SystemFetchException>(() => f.FetchAsync(d, new Dictionary<string, string> { ["url"] = "http://10.0.0.5/x" }, 5, default));
        Assert.Contains("https", ex.Message);
    }

    [Theory]
    [InlineData("SELECT a FROM t", true)]
    [InlineData("with x as (select 1 a) select * from x;", true)]
    [InlineData("select 'drop; it' as a", true)]
    [InlineData("DELETE FROM t", false)]
    [InlineData("select 1; drop table t", false)]
    [InlineData("select * into x from t", false)]
    [InlineData("exec sp_who", false)]
    [InlineData("", false)]
    public void SqlProblem_AllowsSingleReadOnly(string q, bool ok) => Assert.Equal(ok, SystemFetcher.SqlProblem(q) is null);

    [Fact]
    public void SourceUrl_RoundTrips_AndUploadHasBom()
    {
        var url = OrgSystemSyncService.SourceUrlOf("abc", "عناصر العمل");
        Assert.Equal(("abc", "عناصر العمل"), OrgSystemSyncService.Parse(url));
        Assert.Null(OrgSystemSyncService.Parse("https://x"));
        Assert.Equal("system", ChatToDashboard.Api.Repository.LinkedFileFetcher.ProviderOf(url));
        var up = OrgSystemSyncService.BuildUpload(new FetchedTable("k", "جدول", new() { "اسم", "قيمة" }, new() { new[] { "أ,ب", "5" }, new string?[] { null, "7" } }));
        Assert.Equal(0xEF, up.Content[0]); Assert.Equal(2, up.Table!.Rows.Count);
        Assert.Contains("\"أ,ب\"", Encoding.UTF8.GetString(up.Content));
        Assert.Equal("جيرا — المهام", OrgSystemSyncService.DisplayNameOf("جيرا", new FetchedTable("i", "المهام", new(), new()), 2));
        Assert.Equal("جيرا", OrgSystemSyncService.DisplayNameOf("جيرا", new FetchedTable("i", "المهام", new(), new()), 1));
    }
}

public class ExternalSystemsIconTests
{
    [Fact]
    public void CatalogIcons_ExistInIconSet()
    {
        var dir = AppContext.BaseDirectory;
        while (dir is not null && !Directory.Exists(Path.Combine(dir, "ChatToDashboard.Api", "wwwroot"))) dir = Path.GetDirectoryName(dir);
        Assert.NotNull(dir);
        var icons = File.ReadAllText(Path.Combine(dir!, "ChatToDashboard.Api", "wwwroot", "js", "icons.js"));
        foreach (var d in SystemCatalog.All) Assert.True(icons.Contains("'" + d.Icon + "':") || icons.Contains(d.Icon + ":"), $"{d.Key}: الأيقونة {d.Icon} غير موجودة");
    }
}
