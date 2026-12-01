namespace ChatToDashboard.Api.ExternalSystems;

/// <summary>حقل يملؤه مسؤول المنظمة عند ربط نظام. النوع <c>secret</c> يُخزَّن مشفّرًا ولا يُعاد للواجهة أبدًا.</summary>
public record SystemField(string Key, string Label, string Type = "text", bool Required = true, string? Placeholder = null, string? Help = null, string? Default = null)
{
    public bool Secret => Type == "secret";
}

/// <summary>طريقة المصادقة لنظام REST. القيم قوالب <c>{حقل}</c> تُملأ من حقول الربط.</summary>
/// <param name="Kind">none | bearer | basic | header | query | oauth_refresh | oauth_client</param>
public record RestAuth(string Kind, string? Value = null, string? Name = null, string? TokenUrl = null, string? Scope = null, string? Prefix = null);

/// <summary>أسلوب تقليب الصفحات.</summary>
/// <param name="Kind">none | page | offset | cursor | next_url | link</param>
public record RestPaging(string Kind = "none", string? Param = null, int Start = 1, string? SizeParam = null, int Size = 100, string? NextPath = null, string? MorePath = null);

/// <summary>جدول يسحبه النظام: عنوان الطلب، مسار مصفوفة العناصر في الرد، والتقليب. <c>Unwrap</c> كائن داخلي تُرفع حقوله للأعلى (fields/properties).</summary>
public record RestDataset(string Key, string Name, string Url, string ItemsPath = "", RestPaging? Paging = null, string Method = "GET", string? Body = null, string? Unwrap = null, bool Optional = false);

/// <summary>تعريف نظام في الكتالوج: حقوله وما يسحبه. <c>Custom</c> = جالب مكتوب خاص (لا يكفيه الوصف).</summary>
public record SystemDefinition(string Key, string Name, string NameEn, string Category, string Icon, string Description,
    SystemField[] Fields, RestAuth? Auth, RestDataset[] Datasets, string? Custom = null, string? Help = null, string? Service = null)
{
    /// <summary>نظام خدمة لا مصدر بيانات (مثل بريد المنصة): لا يُسحب منه شيء ولا يُمنح لكيانات.</summary>
    public bool IsService => Service is not null;
}

/// <summary>
/// كتالوج الأنظمة الخارجية التي تربطها المنظمة ببياناتها: كل نظام تعريف ثابت بحقوله (ما يدخله المسؤول فقط) وجداوله.
/// **المفاتيح (<c>Key</c>) تُحفظ مع كل ربط — الإضافة آمنة وإعادة التسمية تكسر المحفوظ.** إضافة نظام = بند هنا فقط.
/// </summary>
public static class SystemCatalog
{
    public static readonly (string Key, string Name, string NameEn)[] Categories =
    {
        ("work", "إدارة العمل", "Work management"), ("support", "الدعم والخدمة", "Support"), ("sales", "المبيعات والعملاء", "Sales & CRM"),
        ("finance", "المالية والمخزون", "Finance & inventory"), ("tables", "الجداول", "Tables"), ("general", "عام", "General"), ("mail", "البريد", "Mail"),
    };

    private static SystemField Txt(string key, string label, string? ph = null, string? help = null, bool required = true, string? def = null) => new(key, label, "text", required, ph, help, def);
    private static SystemField Sec(string key, string label, string? help = null, bool required = true) => new(key, label, "secret", required, null, help);
    private static SystemField Url(string key, string label, string? ph = null, string? help = null) => new(key, label, "url", true, ph, help);

    public static readonly IReadOnlyList<SystemDefinition> All = new SystemDefinition[]
    {
        // ---------------- إدارة العمل ----------------
        new("azure_devops", "Azure DevOps", "Azure DevOps", "work", "layers", "عناصر العمل (Epic, Feature, User Story, Task, Bug) بحالتها ومسؤولها وسبرنتها.",
            new[] { Txt("organization", "اسم المنظمة في Azure DevOps", "contoso", "الجزء بعد dev.azure.com/"), Txt("project", "المشروع", "MyProject"),
                Sec("pat", "مفتاح الوصول الشخصي (PAT)", "من User settings ← Personal access tokens بصلاحية Work Items (Read)."),
                Txt("wiql", "استعلام مخصص (اختياري)", "", "WIQL يعيد المعرّفات؛ فارغ = كل عناصر المشروع.", false) },
            null, new[] { new RestDataset("work_items", "عناصر العمل", "") }, Custom: "azure_devops"),

        new("jira", "Jira", "Jira", "work", "target", "المهام (Issues) بحالتها ونوعها ومسؤولها وأولويتها.",
            new[] { Url("site", "عنوان Jira", "https://yourcompany.atlassian.net"), Txt("email", "البريد الإلكتروني للحساب"),
                Sec("token", "مفتاح API", "من id.atlassian.com ← Security ← API tokens."), Txt("jql", "تصفية JQL", "project = ABC", "أي JQL؛ الافتراضي كل ما أُنشئ آخر سنتين.", false, "created >= -730d order by created desc") },
            new RestAuth("basic", "{email|raw}:{token|raw}"),
            new[] { new RestDataset("issues", "المهام", "{site|raw}/rest/api/3/search/jql?jql={jql}&fields=summary,status,issuetype,priority,assignee,reporter,project,created,updated,resolutiondate,duedate,labels,parent",
                "issues", new RestPaging("cursor", Param: "nextPageToken", SizeParam: "maxResults", Size: 100, NextPath: "nextPageToken"), Unwrap: "fields") }),

        new("github", "GitHub", "GitHub", "work", "code", "المهام (Issues) وطلبات الدمج لمستودع.",
            new[] { Txt("owner", "المالك (مستخدم أو منظمة)", "octo-org"), Txt("repo", "المستودع", "my-repo"), Sec("token", "مفتاح الوصول", "Fine-grained token بصلاحية قراءة Issues و Pull requests.") },
            new RestAuth("bearer", "{token|raw}"),
            new[] { new RestDataset("issues", "المهام وطلبات الدمج", "https://api.github.com/repos/{owner}/{repo}/issues?state=all", "", new RestPaging("link", SizeParam: "per_page", Size: 100)) }),

        new("trello", "Trello", "Trello", "work", "grid", "بطاقات لوحة بقوائمها وأعضائها ومواعيدها.",
            new[] { Txt("board", "معرّف اللوحة", "abc123XY", "الجزء بعد trello.com/b/ في رابط اللوحة."), Sec("api_key", "مفتاح API", "من trello.com/power-ups/admin."), Sec("token", "الرمز (Token)") },
            new RestAuth("none"),
            new[] { new RestDataset("cards", "البطاقات", "https://api.trello.com/1/boards/{board}/cards?key={api_key}&token={token}&fields=name,desc,due,dueComplete,closed,dateLastActivity,labels,shortUrl&list=true&members=true&member_fields=fullName") }),

        new("asana", "Asana", "Asana", "work", "check", "مهام مشروع بحالتها ومسؤولها ومواعيدها.",
            new[] { Txt("project", "معرّف المشروع", "1201234567890", "الرقم في رابط المشروع."), Sec("token", "مفتاح الوصول الشخصي", "من My settings ← Apps ← Developer apps.") },
            new RestAuth("bearer", "{token|raw}"),
            new[] { new RestDataset("tasks", "المهام", "https://app.asana.com/api/1.0/projects/{project}/tasks?opt_fields=name,completed,completed_at,assignee.name,due_on,start_on,created_at,modified_at,memberships.section.name,tags.name,num_subtasks,permalink_url",
                "data", new RestPaging("next_url", SizeParam: "limit", Size: 100, NextPath: "next_page.uri")) }),

        new("clickup", "ClickUp", "ClickUp", "work", "check", "مهام قائمة بحالتها ومسؤوليها وأولويتها.",
            new[] { Txt("list", "معرّف القائمة", "901234567", "الرقم في رابط القائمة."), Sec("token", "مفتاح API", "من Settings ← Apps.") },
            new RestAuth("header", "{token|raw}", Name: "Authorization"),
            new[] { new RestDataset("tasks", "المهام", "https://api.clickup.com/api/v2/list/{list}/task?include_closed=true&subtasks=true", "tasks", new RestPaging("page", Param: "page", Start: 0, Size: 100)) }),

        // ---------------- الدعم ----------------
        new("zendesk", "Zendesk", "Zendesk", "support", "users", "التذاكر بحالتها وأولويتها ومسؤولها.",
            new[] { Txt("subdomain", "اسم النطاق الفرعي", "yourcompany", "الجزء قبل .zendesk.com"), Txt("email", "البريد الإلكتروني للحساب"), Sec("token", "مفتاح API", "من Admin Center ← Apps and integrations ← Zendesk API.") },
            new RestAuth("basic", "{email|raw}/token:{token|raw}"),
            new[] { new RestDataset("tickets", "التذاكر", "https://{subdomain}.zendesk.com/api/v2/tickets.json?page[size]=100", "tickets", new RestPaging("next_url", NextPath: "links.next", MorePath: "meta.has_more")) }),

        new("freshdesk", "Freshdesk", "Freshdesk", "support", "users", "التذاكر بحالتها وأولويتها ومصدرها.",
            new[] { Txt("domain", "اسم النطاق الفرعي", "yourcompany", "الجزء قبل .freshdesk.com"), Sec("api_key", "مفتاح API", "من Profile settings.") },
            new RestAuth("basic", "{api_key|raw}:X"),
            new[] { new RestDataset("tickets", "التذاكر", "https://{domain}.freshdesk.com/api/v2/tickets?updated_since=2015-01-01T00:00:00Z&include=stats", "", new RestPaging("page", Param: "page", Start: 1, SizeParam: "per_page", Size: 100)) }),

        new("servicenow", "ServiceNow", "ServiceNow", "support", "server", "البلاغات (Incidents) والطلبات بحالتها وأولويتها.",
            new[] { Url("instance", "عنوان النسخة", "https://yourcompany.service-now.com"), Txt("user", "اسم المستخدم"), Sec("password", "كلمة المرور"),
                Txt("table", "الجدول", "incident", "مثل incident أو sc_request أو change_request.", true, "incident") },
            new RestAuth("basic", "{user|raw}:{password|raw}"),
            new[] { new RestDataset("records", "السجلات", "{instance|raw}/api/now/table/{table}?sysparm_display_value=true&sysparm_exclude_reference_link=true", "result", new RestPaging("offset", Param: "sysparm_offset", SizeParam: "sysparm_limit", Size: 1000)) }),

        // ---------------- المبيعات ----------------
        new("hubspot", "HubSpot", "HubSpot", "sales", "chart", "الصفقات وجهات الاتصال والشركات.",
            new[] { Sec("token", "مفتاح التطبيق الخاص", "من Settings ← Integrations ← Private apps بصلاحيات قراءة CRM.") },
            new RestAuth("bearer", "{token|raw}"),
            new[] {
                new RestDataset("deals", "الصفقات", "https://api.hubapi.com/crm/v3/objects/deals?properties=dealname,amount,dealstage,pipeline,closedate,createdate,hubspot_owner_id,dealtype", "results", new RestPaging("cursor", Param: "after", SizeParam: "limit", Size: 100, NextPath: "paging.next.after"), Unwrap: "properties"),
                new RestDataset("contacts", "جهات الاتصال", "https://api.hubapi.com/crm/v3/objects/contacts?properties=firstname,lastname,email,company,lifecyclestage,createdate,hs_lead_status", "results", new RestPaging("cursor", Param: "after", SizeParam: "limit", Size: 100, NextPath: "paging.next.after"), Unwrap: "properties", Optional: true),
                new RestDataset("companies", "الشركات", "https://api.hubapi.com/crm/v3/objects/companies?properties=name,domain,industry,city,country,numberofemployees,annualrevenue,createdate", "results", new RestPaging("cursor", Param: "after", SizeParam: "limit", Size: 100, NextPath: "paging.next.after"), Unwrap: "properties", Optional: true) }),

        new("salesforce", "Salesforce", "Salesforce", "sales", "chart", "الفرص والحسابات عبر استعلام SOQL.",
            new[] { Url("instance", "عنوان النسخة", "https://yourcompany.my.salesforce.com"), Txt("client_id", "معرّف التطبيق (Consumer Key)", null, "من Connected App في Salesforce."),
                Sec("client_secret", "سر التطبيق (Consumer Secret)"), Sec("refresh_token", "رمز التحديث (Refresh token)"),
                Txt("soql", "استعلام SOQL", null, null, true, "SELECT Id, Name, StageName, Amount, CloseDate, Probability, Type, LeadSource, IsClosed, IsWon, CreatedDate, Owner.Name, Account.Name FROM Opportunity") },
            new RestAuth("oauth_refresh", TokenUrl: "{instance|raw}/services/oauth2/token"),
            new[] { new RestDataset("records", "السجلات", "{instance|raw}/services/data/v60.0/query?q={soql}", "records", new RestPaging("next_url", NextPath: "nextRecordsUrl")) }),

        new("zoho_crm", "Zoho CRM", "Zoho CRM", "sales", "chart", "الصفقات والعملاء المحتملون وجهات الاتصال.",
            new[] { Txt("dc", "مركز البيانات", "com", "com أو eu أو sa أو in أو com.au بحسب حسابك.", true, "com"), Txt("client_id", "معرّف العميل", null, "من api-console.zoho.com (Self Client)."),
                Sec("client_secret", "سر العميل"), Sec("refresh_token", "رمز التحديث", "بنطاق ZohoCRM.modules.READ.") },
            new RestAuth("oauth_refresh", TokenUrl: "https://accounts.zoho.{dc|raw}/oauth/v2/token", Prefix: "Zoho-oauthtoken"),
            new[] {
                new RestDataset("deals", "الصفقات", "https://www.zohoapis.{dc|raw}/crm/v2/Deals", "data", new RestPaging("page", Param: "page", Start: 1, SizeParam: "per_page", Size: 200, MorePath: "info.more_records")),
                new RestDataset("leads", "العملاء المحتملون", "https://www.zohoapis.{dc|raw}/crm/v2/Leads", "data", new RestPaging("page", Param: "page", Start: 1, SizeParam: "per_page", Size: 200, MorePath: "info.more_records"), Optional: true),
                new RestDataset("contacts", "جهات الاتصال", "https://www.zohoapis.{dc|raw}/crm/v2/Contacts", "data", new RestPaging("page", Param: "page", Start: 1, SizeParam: "per_page", Size: 200, MorePath: "info.more_records"), Optional: true) }),

        new("dynamics365", "Dynamics 365", "Dynamics 365", "sales", "chart", "الفرص والحسابات من Dataverse.",
            new[] { Url("org_url", "عنوان البيئة", "https://yourorg.crm4.dynamics.com"), Txt("tenant", "معرّف المستأجر (Tenant ID)"), Txt("client_id", "معرّف التطبيق", null, "تسجيل تطبيق في Entra ID مضاف كمستخدم تطبيق في البيئة."), Sec("client_secret", "سر التطبيق"),
                Txt("entity", "الجدول (Entity set)", "opportunities", "مثل opportunities أو accounts أو leads أو incidents.", true, "opportunities") },
            new RestAuth("oauth_client", TokenUrl: "https://login.microsoftonline.com/{tenant}/oauth2/v2.0/token", Scope: "{org_url|raw}/.default"),
            new[] { new RestDataset("records", "السجلات", "{org_url|raw}/api/data/v9.2/{entity}", "value", new RestPaging("next_url", NextPath: "@odata.nextLink")) }),

        // ---------------- المالية والمخزون ----------------
        new("odoo", "Odoo", "Odoo", "finance", "briefcase", "الفواتير وأوامر البيع والمخزون.",
            new[] { Url("url", "عنوان Odoo", "https://yourcompany.odoo.com"), Txt("db", "اسم قاعدة البيانات"), Txt("user", "اسم المستخدم (البريد)"), Sec("api_key", "مفتاح API", "من Preferences ← Account Security ← API Keys.") },
            null, new[] { new RestDataset("invoices", "الفواتير", ""), new RestDataset("sales_orders", "أوامر البيع", ""), new RestDataset("stock", "المخزون", "") }, Custom: "odoo"),

        new("zoho_books", "Zoho Books", "Zoho Books", "finance", "briefcase", "الفواتير والمصروفات.",
            new[] { Txt("dc", "مركز البيانات", "com", "com أو eu أو sa أو in.", true, "com"), Txt("organization_id", "معرّف المنظمة في Zoho Books"), Txt("client_id", "معرّف العميل"),
                Sec("client_secret", "سر العميل"), Sec("refresh_token", "رمز التحديث", "بنطاق ZohoBooks.fullaccess.READ.") },
            new RestAuth("oauth_refresh", TokenUrl: "https://accounts.zoho.{dc|raw}/oauth/v2/token", Prefix: "Zoho-oauthtoken"),
            new[] {
                new RestDataset("invoices", "الفواتير", "https://www.zohoapis.{dc|raw}/books/v3/invoices?organization_id={organization_id}", "invoices", new RestPaging("page", Param: "page", Start: 1, SizeParam: "per_page", Size: 200, MorePath: "page_context.has_more_page")),
                new RestDataset("expenses", "المصروفات", "https://www.zohoapis.{dc|raw}/books/v3/expenses?organization_id={organization_id}", "expenses", new RestPaging("page", Param: "page", Start: 1, SizeParam: "per_page", Size: 200, MorePath: "page_context.has_more_page"), Optional: true) }),

        new("quickbooks", "QuickBooks Online", "QuickBooks Online", "finance", "briefcase", "الفواتير والمشتريات.",
            new[] { Txt("realm", "معرّف الشركة (Realm ID)"), Txt("client_id", "معرّف العميل", null, "من developer.intuit.com."), Sec("client_secret", "سر العميل"), Sec("refresh_token", "رمز التحديث", "يتجدد دوريًّا؛ عند انتهائه أدخل رمزًا جديدًا.") },
            new RestAuth("oauth_refresh", TokenUrl: "https://oauth.platform.intuit.com/oauth2/v1/tokens/bearer"),
            new[] {
                new RestDataset("invoices", "الفواتير", "https://quickbooks.api.intuit.com/v3/company/{realm}/query?minorversion=70&query=select%20*%20from%20Invoice%20startposition%20{offset}%20maxresults%201000", "QueryResponse.Invoice", new RestPaging("offset", Start: 1, Size: 1000)),
                new RestDataset("purchases", "المشتريات", "https://quickbooks.api.intuit.com/v3/company/{realm}/query?minorversion=70&query=select%20*%20from%20Purchase%20startposition%20{offset}%20maxresults%201000", "QueryResponse.Purchase", new RestPaging("offset", Start: 1, Size: 1000), Optional: true) }),

        // ---------------- الجداول ----------------
        new("airtable", "Airtable", "Airtable", "tables", "sheet", "سجلات جدول من قاعدة Airtable.",
            new[] { Txt("base", "معرّف القاعدة", "appXXXXXXXXXXXXXX"), Txt("table", "اسم الجدول أو معرّفه", "Tasks"), Sec("token", "مفتاح الوصول الشخصي", "بصلاحية data.records:read.") },
            new RestAuth("bearer", "{token|raw}"),
            new[] { new RestDataset("records", "السجلات", "https://api.airtable.com/v0/{base}/{table}", "records", new RestPaging("cursor", Param: "offset", SizeParam: "pageSize", Size: 100, NextPath: "offset"), Unwrap: "fields") }),

        new("sharepoint_list", "قائمة SharePoint", "SharePoint list", "tables", "sheet", "عناصر قائمة من موقع SharePoint عبر Microsoft Graph.",
            new[] { Txt("tenant", "معرّف المستأجر (Tenant ID)"), Txt("client_id", "معرّف التطبيق", null, "تسجيل تطبيق في Entra ID بصلاحية Sites.Read.All (Application)."), Sec("client_secret", "سر التطبيق"),
                Txt("site_id", "معرّف الموقع", "contoso.sharepoint.com,xxxx,yyyy", "من Graph: /sites/{hostname}:/sites/{name}"), Txt("list_id", "معرّف القائمة أو اسمها") },
            new RestAuth("oauth_client", TokenUrl: "https://login.microsoftonline.com/{tenant}/oauth2/v2.0/token", Scope: "https://graph.microsoft.com/.default"),
            new[] { new RestDataset("items", "عناصر القائمة", "https://graph.microsoft.com/v1.0/sites/{site_id}/lists/{list_id}/items?expand=fields&$top=200", "value", new RestPaging("next_url", NextPath: "@odata.nextLink"), Unwrap: "fields") }),

        new("google_sheets", "Google Sheets", "Google Sheets", "tables", "sheet", "ورقة من جدول Google بمفتاح API (للجداول المشاركة بالرابط).",
            new[] { Txt("spreadsheet", "رابط الجدول أو معرّفه"), Txt("range", "الورقة أو النطاق", "Sheet1", "اسم الورقة أو نطاق مثل Sheet1!A1:Z5000.", true, "Sheet1"), Sec("api_key", "مفتاح API", "من Google Cloud Console مع تفعيل Google Sheets API.") },
            null, new[] { new RestDataset("sheet", "الورقة", "") }, Custom: "google_sheets"),

        // ---------------- عام ----------------
        new("generic_api", "API عام", "Generic API", "general", "server", "أي واجهة تعيد JSON: عنوان، وترويسة مفتاح اختيارية.",
            new[] { Url("url", "عنوان الطلب", "https://api.example.com/v1/records"), Txt("header_name", "اسم ترويسة المفتاح (اختياري)", "Authorization", null, false),
                new SystemField("header_value", "قيمة الترويسة (اختياري)", "secret", false, null, "مثل Bearer xxxxx."),
                Txt("items_path", "مسار المصفوفة في الرد (اختياري)", "result.items", "فارغ = اكتشاف تلقائي.", false),
                Txt("table_name", "اسم الجدول", "السجلات", null, false, "السجلات") },
            null, new[] { new RestDataset("records", "السجلات", "") }, Custom: "generic_api"),

        new("sql_database", "قاعدة بيانات SQL Server", "SQL Server database", "general", "database", "نتيجة استعلام قراءة من قاعدة بيانات يصل إليها الخادم.",
            new[] { Txt("server", "الخادم", "db.example.com,1433"), Txt("database", "قاعدة البيانات"), Txt("user", "اسم المستخدم", null, "حساب بصلاحية قراءة فقط."), Sec("password", "كلمة المرور"),
                new SystemField("query", "استعلام القراءة", "textarea", true, "SELECT * FROM dbo.Orders", "جملة SELECT واحدة."), Txt("table_name", "اسم الجدول", "السجلات", null, false, "السجلات") },
            null, new[] { new RestDataset("records", "السجلات", "") }, Custom: "sql_database"),

        // ---------------- البريد (خدمة لا مصدر بيانات) ----------------
        new(MailKind, "بريد المنصة (SMTP)", "Platform mail (SMTP)", "mail", "send", "الحساب الذي ترسل منه المنصة رسائل منظمتك: الإرسال الآن والإرسال المجدول للوحات والتصاميم.",
            new[] { Txt("host", "خادم البريد (SMTP)", "smtp.office365.com"), Txt("port", "المنفذ", "587", "587 مع STARTTLS (الأشيع)، أو 465 مع SSL.", true, "587"),
                Txt("security", "التشفير", "starttls", "starttls أو ssl أو none.", false, "starttls"),
                Txt("username", "اسم المستخدم", "reports@yourcompany.com", "فارغ = بلا تسجيل دخول.", false), Sec("password", "كلمة المرور", "كلمة مرور الحساب أو كلمة مرور التطبيق (App password).", false),
                Txt("from_address", "عنوان المرسل", "reports@yourcompany.com"), Txt("from_name", "اسم المرسل", "تقارير الشركة", null, false),
                Txt("test_to", "عنوان لرسالة تجريبية (اختياري)", "you@yourcompany.com", "«اختبار الاتصال» يرسل إليه رسالة قصيرة؛ فارغ = يكتفي بالاتصال وتسجيل الدخول.", false) },
            null, Array.Empty<RestDataset>(), Service: "mail", Help: "نظام بريد واحد مفعّل يكفي للمنظمة."),
    };

    public const string MailKind = "email_smtp";

    public static SystemDefinition? Find(string? key) => All.FirstOrDefault(d => string.Equals(d.Key, key, StringComparison.OrdinalIgnoreCase));
}
