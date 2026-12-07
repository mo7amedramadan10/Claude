using System.Data.Common;
using System.Text.Encodings.Web;
using System.Text.Json;
using System.Text.Json.Nodes;
using System.Text.RegularExpressions;
using ChatToDashboard.Api.Data;
using ChatToDashboard.Api.Models;
using ChatToDashboard.Api.Repository;
using ChatToDashboard.Api.Sources;
using ChatToDashboard.Api.Usage;
using ChatToDashboard.Api.Widgets;
using Dapper;
using Microsoft.Extensions.Options;

namespace ChatToDashboard.Api.Llm;

/// <summary>A tool in provider-neutral form; each LLM client maps it to its own wire format.</summary>
public record ToolSpec(string Name, string Description, JsonObject InputSchema);

/// <summary>
/// Everything about the dashboard agent that does not depend on which LLM provider is used:
/// the tool catalogue, the tool implementations, read-only SQL validation, the system prompt,
/// and parsing/validating the final dashboard JSON.
/// </summary>
public class AnalyticsTools
{
    public const int MaxRowsReturned = 500;

    // A row-count cap alone doesn't bound a tool result's actual size: a wide SELECT * (many
    // columns, some long free-text fields) can still serialize into hundreds of KB even at
    // exactly MaxRowsReturned rows — observed live: 500 rows x 42 columns on a real uploaded
    // file serialized to ~524,000 characters, alone pushing one request past the model's whole
    // context window and failing the build outright (a hard 400, not just one noData widget).
    // See ExecuteQueryAsync's own trimming loop for where this is enforced.
    private const int MaxResultChars = 20_000;

    private static readonly Regex ForbiddenSqlKeywords = new(
        @"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|TRUNCATE|MERGE|EXEC|EXECUTE|GRANT|REVOKE|BACKUP|RESTORE|USE|KILL|SHUTDOWN|PRAGMA|ATTACH|DETACH|VACUUM|REINDEX|REPLACE)\b|(\bsp_\w+)|(\bxp_\w+)",
        RegexOptions.IgnoreCase | RegexOptions.Compiled);

    // A recurring mistake (seen with Ollama's smaller models, but not exclusive to it): writing
    // 'column_name' with single quotes — a SQL *string literal* — instead of "column_name"
    // with double quotes, in GROUP BY and/or in a SELECT-list
    // alias. A query still runs and "succeeds" either way, but every row evaluates the literal
    // identically, so GROUP BY 'x' silently collapses into a single group instead of one per
    // real value, and SELECT 'x' AS label shows the literal text "x" instead of each row's
    // actual value. Without a hint the model has no signal anything is wrong beyond "the
    // numbers look off", and — observed live — can spend a dozen tool calls guessing at
    // WHERE-clause exclusions that can never fix a target that was never a column reference to
    // begin with. Flagging it in the tool result itself lets the model self-correct in one turn.
    // Captures either the single-quoted literal (group 1) or the double-quoted column (group 2)
    // GROUP BY resolves to, so the SELECT-list check below knows which name to look for.
    private static readonly Regex GroupByTarget = new(
        @"GROUP\s+BY\s+(?:'([^']*)'|""([^""]*)"")", RegexOptions.IgnoreCase | RegexOptions.Compiled);

    // Every tool result below is serialized here, then embedded as a plain string value inside
    // a *second* JSON document (the provider request body — see ClaudeClient/OpenAiClient).
    // The default encoder hex-escapes non-ASCII text into a six-character ASCII sequence
    // ("\uXXXX" as literal text, not a real code point yet) — so the second, legitimate
    // serialization pass escapes THOSE literal backslashes too, and the model ends up reading
    // undecoded "\uXXXX\uXXXX..." text instead of the Arabic word it names. Never double-
    // escaping here (this relaxed encoder leaves non-ASCII as real UTF-8) is what lets an
    // Arabic table/column name — or any other tool result text — reach the model as itself.
    private static readonly JsonSerializerOptions ToolResultJsonOptions = new()
    {
        Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping,
    };

    /// <summary>Stand-in for a widget's omitted "data" (see TryParseDashboard) — a real,
    /// serializable JsonElement, never the default Undefined one JsonSerializer can't write.</summary>
    private static readonly JsonElement EmptyArrayElement = JsonDocument.Parse("[]").RootElement;

    private readonly DataStore _db;
    private readonly DocumentSearchService _documents;
    private readonly RepositoryStore _repository;
    private readonly Integrations.IntegrationStore _integrations;
    private readonly Integrations.ClientQueryService _clientQuery;
    private readonly ILogger<AnalyticsTools> _logger;
    private readonly DashboardData.DashboardDataStore? _dashboardData;
    private readonly DashboardData.DashboardContractStore? _contractData;

    // Off by default — this whole feature is net-new, and defaulting off keeps every existing
    // deployment's behavior exactly as it was until someone opts in. Set
    // "Inquiry:SuggestFollowUps": true in appsettings.json (or via user-secrets) to enable it.
    private readonly bool _suggestFollowUps;

    public AnalyticsTools(
        DataStore db,
        DocumentSearchService documents,
        RepositoryStore repository,
        Integrations.IntegrationStore integrations,
        Integrations.ClientQueryService clientQuery,
        IConfiguration configuration,
        ILogger<AnalyticsTools> logger,
        DashboardData.DashboardDataStore? dashboardData = null,
        DashboardData.DashboardContractStore? contractData = null)
    {
        _dashboardData = dashboardData;
        _contractData = contractData;
        _db = db;
        _documents = documents;
        _repository = repository;
        _integrations = integrations;
        _clientQuery = clientQuery;
        _suggestFollowUps = configuration.GetValue("Inquiry:SuggestFollowUps", false);
        _logger = logger;
    }

    /// <summary>
    /// Which sources are on/off for this question, resolved against the configured systems
    /// and every file actually in the repository — each file is its own independent
    /// source, at the same level as a system, not grouped by category.
    /// </summary>
    public record SourceContext(
        IReadOnlyList<string> EnabledSystems,
        IReadOnlyList<string> DisabledSystems,
        IReadOnlyList<string> UnconnectedSystems,
        // Display names, for the "المصادر المفعّلة حاليًا" prompt bullets.
        IReadOnlyList<string> EnabledFiles,
        IReadOnlyList<string> DisabledFiles,
        // Repository file ids currently enabled — every file with an Id present here has
        // passed the on/off toggle (independent of RestrictedFileTables below).
        IReadOnlySet<string> EnabledFileIds,
        // Table -> owning file's display name, for every repository file that has a table
        // (all of them, enabled or not) — used to label list_files' "tables" entries and to
        // name the file in a refusal message.
        IReadOnlyDictionary<string, string> TableFiles,
        // Table -> that file's RepositoryFile.LastUpdatedAt — the only per-source freshness
        // timestamp this app tracks anywhere today (see AnalystVerification's C3: a connected
        // system/integration has no equivalent "last synced at" field anywhere in this codebase,
        // so freshness only ever applies to file sources). A table with no entry here either
        // isn't a file's table at all, or the file predates LastUpdatedAt — either way, "no data
        // to check" rather than "fails the check".
        IReadOnlyDictionary<string, DateTime> TableFileLastUpdated,
        IReadOnlyDictionary<string, string> TableSystems,
        IReadOnlyDictionary<string, string> DisabledSystemTables,
        // Table -> owning file's display name, DISABLED files only — the query-blocking
        // gate CheckSourcePermission scans, mirroring DisabledSystemTables.
        IReadOnlyDictionary<string, string> DisabledFileTables,
        // Table -> the file's display name, for a repository file the current user is
        // neither the creator of nor explicitly granted onto — every file with a recorded
        // creator is auto-restricted to it (see RepositoryFile.PermittedUserIds), so this
        // covers essentially all of them for a non-Admin except their own uploads and
        // whatever's been explicitly shared with them. An Admin never appears here. Separate
        // from DisabledFileTables since the reason is per-user identity, not the on/off
        // toggle every file also carries.
        IReadOnlyDictionary<string, string> RestrictedFileTables,
        bool HasDocuments,
        // External integrations the user has toggled on as a source (see SourceSelection —
        // reuses the exact same Systems list/AllowsSystem check a configured system already
        // gets, an integration id just being another entry in it), and whose client schema has
        // actually been discovered — an integration with no schema yet offers nothing to build
        // on, so it's simply left out rather than offered as an empty, unusable source.
        IReadOnlyList<EnabledIntegration> EnabledIntegrations,
        // Carried through from SourceSelection.EntityId so ExecuteToolAsync's list_files/
        // search_documents handlers (which only receive this context, not the original
        // selection) can scope their own direct RepositoryStore calls the same way
        // DescribeSourcesAsync already scoped the file/integration lists above.
        string? EntityId)
    {
        /// <summary>جداول «بيانات اللوحة» في هذا الكيان (طبقة العرض dd_… ← اللوحة التي تملكها): معروفة لفحص الصلاحية حتى تعمل
        /// استعلامات لوحتها، لكنها لا تُعرض على الموديل ولا في قوائم اختيار الجداول (انظر <see cref="GetVisibleTablesAsync"/>).</summary>
        public IReadOnlyDictionary<string, string> DashboardDataTables { get; init; } =
            new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
    }

    /// <summary>One toggled-on, schema-discovered integration — everything query_client_data's
    /// tool description needs to let the model write correct SQL against it.</summary>
    public record EnabledIntegration(string Id, string Name, string DbProvider, string SchemaDescription);

    public async Task<SourceContext> DescribeSourcesAsync(
        SourceSelection selection, CancellationToken ct = default)
    {
        var enabledSystems = new List<string>();
        var disabledSystems = new List<string>();
        var unconnected = new List<string>();
        var systemTables = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        var disabledSystemTables = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        // الأنظمة على مستوى المنصّة أُزيلت: أنظمة المنظمة تدخل جداولَ في «البيانات»، وما يبقى هنا «أنظمةً» هو التكاملات فقط.

        var files = await _repository.ListAsync(selection.EntityId, ct);
        var enabledFiles = new List<string>();
        var disabledFiles = new List<string>();
        var enabledFileIds = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
        var tableFiles = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        var tableFileLastUpdated = new Dictionary<string, DateTime>(StringComparer.OrdinalIgnoreCase);
        var disabledFileTables = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        foreach (var f in files)
        {
            if (!string.IsNullOrWhiteSpace(f.TableName))
            {
                tableFiles[f.TableName!] = f.DisplayName;
                tableFileLastUpdated[f.TableName!] = f.LastUpdatedAt;
            }

            if (selection.AllowsFile(f.Id))
            {
                enabledFiles.Add(f.DisplayName);
                enabledFileIds.Add(f.Id);
            }
            else
            {
                disabledFiles.Add(f.DisplayName);
                if (!string.IsNullOrWhiteSpace(f.TableName)) disabledFileTables[f.TableName!] = f.DisplayName;
            }
        }

        // Every file is automatically restricted to its own creator — not opt-in, and not
        // removable (see RepositoryFile.PermittedUserIds) — with PermittedUserIds as the
        // *additional* names its creator (or an Admin) has explicitly granted on top of
        // that. So unlike a category/system toggle, this check applies to every file with a
        // table, not just ones someone has configured a list on.
        var restrictedFileTables = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        if (!selection.IsAdmin)
        {
            // A file uploaded before CreatedByUserId existed has no recorded creator — there's
            // no one it could be auto-restricted "to", so it stays open (old behavior) rather
            // than becoming inaccessible to everyone but Admins with no way to grant it back.
            foreach (var f in files.Where(f => !string.IsNullOrWhiteSpace(f.TableName) && !string.IsNullOrWhiteSpace(f.CreatedByUserId)))
            {
                var allowed = selection.UserId is not null
                    && (string.Equals(selection.UserId, f.CreatedByUserId, StringComparison.OrdinalIgnoreCase)
                        || f.PermittedUserIds.Contains(selection.UserId, StringComparer.OrdinalIgnoreCase));
                if (!allowed) restrictedFileTables[f.TableName!] = f.DisplayName;
            }
        }

        var hasDocuments = files.Any(f => f.Kind == "pdf" && selection.AllowsFile(f.Id));

        var allIntegrations = await _integrations.ListAsync(selection.EntityId, ct);
        var enabledIntegrations = allIntegrations
            .Where(i => selection.AllowsSystem(i.Id) && !string.IsNullOrWhiteSpace(i.ClientSchemaDescription))
            .Select(i => new EnabledIntegration(i.Id, i.Name, i.ClientDbProvider!, i.ClientSchemaDescription!))
            .ToList();

        // بيانات اللوحات: جداول خاصة بكل لوحة (نسخة من مصادرها). تُعدّ «معروفة» ليُسمح باستعلامات لوحتها، ويُمنع منها
        // من ليس له دور على اللوحة (غير المسؤول)، ولا تدخل قوائم الاكتشاف.
        var dashboardTables = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        if (_dashboardData is not null)
        {
            try
            {
                var dd = await _dashboardData.ListForEntityAsync(selection.EntityId, ct);
                if (dd.Count > 0)
                {
                    var readable = selection.IsAdmin || selection.UserId is null
                        ? null
                        : await _dashboardData.ReadableHistoryIdsAsync(selection.UserId, dd.Select(t => t.HistoryId), ct);
                    foreach (var t in dd)
                    {
                        var name = _dashboardData.DisplayName(t);
                        var label = "بيانات لوحة: " + t.SourceName;
                        tableFiles[name] = label;
                        tableFileLastUpdated[name] = t.UpdatedAt;
                        dashboardTables[name] = t.HistoryId;
                        if (!selection.IsAdmin && (readable is null || !readable.Contains(t.HistoryId))) restrictedFileTables[name] = label;
                    }
                }
            }
            catch (System.Data.Common.DbException ex) { _logger.LogWarning(ex, "تعذّرت قراءة جداول بيانات اللوحات"); }
        }

        // صفحات بيانات النماذج (dct_…): الحكم نفسه — معروفة لاستعلامات لوحتها، مقيَّدة على من لا دور له عليها، خارج الاكتشاف.
        if (_contractData is not null && _dashboardData is not null)
        {
            try
            {
                var dc = (await _contractData.ListForEntityAsync(selection.EntityId, ct)).Where(t => t.SourceTable is not null).ToList();
                if (dc.Count > 0)
                {
                    var readable = selection.IsAdmin || selection.UserId is null
                        ? null
                        : await _dashboardData.ReadableHistoryIdsAsync(selection.UserId, dc.Select(t => t.HistoryId), ct);
                    foreach (var t in dc)
                    {
                        var name = _contractData.DisplayName(t);
                        var label = "بيانات النموذج: " + (t.SourceName ?? t.TableKey);
                        tableFiles[name] = label;
                        tableFileLastUpdated[name] = t.FilledAt ?? t.UpdatedAt;
                        dashboardTables[name] = t.HistoryId;
                        if (!selection.IsAdmin && (readable is null || !readable.Contains(t.HistoryId))) restrictedFileTables[name] = label;
                    }
                }
            }
            catch (System.Data.Common.DbException ex) { _logger.LogWarning(ex, "تعذّرت قراءة جداول صفحات بيانات النماذج"); }
        }

        return new SourceContext(
            enabledSystems, disabledSystems, unconnected,
            enabledFiles, disabledFiles, enabledFileIds, tableFiles, tableFileLastUpdated,
            systemTables, disabledSystemTables, disabledFileTables, restrictedFileTables, hasDocuments,
            enabledIntegrations, selection.EntityId) { DashboardDataTables = dashboardTables };
    }

    /// <summary>Forwards to <see cref="DataStore.GetSchemaAsync"/> — the shared
    /// schema's tables, unioned with <paramref name="entityId"/>'s own uploaded-file schema
    /// when given (see <see cref="IsTableKnownToEntity"/> for the app-level filter every caller
    /// still applies on top) — for callers outside this class that need it alongside a
    /// <see cref="SourceContext"/> to call <see cref="CheckSourcePermission"/>
    /// (DashboardAccessService, InquiryAccessService).</summary>
    public Task<IReadOnlyList<Data.TableSchema>> GetSchemaAsync(string? entityId = null, CancellationToken ct = default) =>
        _db.GetSchemaAsync(entityId, ct);

    public IReadOnlyList<ToolSpec> BuildTools(SourceContext context)
    {
        var rowCap = "TOP 500";

        var tools = new List<ToolSpec>
        {
            new(
                "list_files",
                "Lists what data exists: the queryable tables with their columns and types, and the " +
                "files saved in the file repository (name, category, type, row or page count, upload " +
                "date). Call this first. Note PDF files have no queryable table — their metadata is " +
                "listed here and their text is searched with search_documents.",
                new JsonObject
                {
                    ["type"] = "object",
                    ["properties"] = new JsonObject(),
                    ["required"] = new JsonArray(),
                }),
            new(
                "query_data",
                $"Runs a read-only SELECT query ({_db.DialectName} dialect) against the loaded data tables " +
                $"and returns the rows as JSON. Only SELECT statements are allowed; results are capped at " +
                $"{MaxRowsReturned} rows, so always use {rowCap} (or less). A wide SELECT * can still be cut " +
                $"further and truncated even under that row cap if the table has many/long columns — select " +
                $"only the columns you actually need, and prefer SUM/COUNT/AVG/GROUP BY over pulling raw rows " +
                $"whenever you just need a number. Reference tables as {_db.TableNamingHint(context.EntityId)}.",
                new JsonObject
                {
                    ["type"] = "object",
                    ["properties"] = new JsonObject
                    {
                        ["sql"] = new JsonObject
                        {
                            ["type"] = "string",
                            ["description"] = $"A single SELECT statement ({_db.DialectName} dialect).",
                        },
                    },
                    ["required"] = new JsonArray { "sql" },
                }),
            new(
                "forecast_data",
                $"Runs a read-only SELECT query ({_db.DialectName} dialect) that returns exactly two columns " +
                "— a chronological period label, then a numeric value, ordered oldest-to-newest — and computes " +
                "a REAL statistical forecast (ordinary least-squares linear regression, with an additive " +
                "seasonal adjustment when the series covers at least two full seasonal cycles) for the next " +
                "periodsAhead periods, including a ~95% prediction interval. Use this — never your own " +
                "estimate — whenever the user asks to forecast/predict/project a future value. The forecasted " +
                "numbers this returns are the only ones you may put in a widget's \"forecast\" field; never " +
                "invent a projected number yourself, and never put a forecasted value in \"data\" as if it " +
                "were an observed one.",
                new JsonObject
                {
                    ["type"] = "object",
                    ["properties"] = new JsonObject
                    {
                        ["sql"] = new JsonObject
                        {
                            ["type"] = "string",
                            ["description"] = $"A single SELECT statement ({_db.DialectName} dialect) " +
                                "returning exactly two columns — period label, then numeric value — ordered " +
                                "chronologically ascending (oldest first).",
                        },
                        ["periodsAhead"] = new JsonObject
                        {
                            ["type"] = "integer",
                            ["description"] = "How many future periods to forecast (1-12).",
                        },
                        ["seasonLength"] = new JsonObject
                        {
                            ["type"] = "integer",
                            ["description"] = "Optional: periods per seasonal cycle (e.g. 12 for monthly data " +
                                "with yearly seasonality) — only worth setting when the query returned at " +
                                "least two full cycles of history. Omit otherwise.",
                        },
                    },
                    ["required"] = new JsonArray { "sql", "periodsAhead" },
                }),
        };

        if (_documents.Enabled || context.HasDocuments)
        {
            tools.Add(new ToolSpec(
                "search_documents",
                "Searches the text of PDF/DOCX documents (uploaded repository files and the data " +
                "folder) and returns the most relevant passages, with the file name and category.",
                new JsonObject
                {
                    ["type"] = "object",
                    ["properties"] = new JsonObject
                    {
                        ["query"] = new JsonObject
                        {
                            ["type"] = "string",
                            ["description"] = "Natural-language search query.",
                        },
                    },
                    ["required"] = new JsonArray { "query" },
                }));
        }

        if (context.EnabledIntegrations.Count > 0)
        {
            var integrationsBlock = string.Join("\n\n", context.EnabledIntegrations.Select(i =>
                $"- integrationId \"{i.Id}\" — \"{i.Name}\" ({i.DbProvider} dialect). Tables:\n{i.SchemaDescription}"));
            // 500 mirrors the connector's own AdHocQueryMaxRows constant — kept as a literal
            // here rather than shared code since the two projects never reference each other.
            tools.Add(new ToolSpec(
                "query_client_data",
                "Runs a read-only SELECT query LIVE against an external client system's own real " +
                "database — not this app's own data — so a widget built this way shows the client's " +
                "actual current rows immediately while building, the same way it will once published. " +
                "Only SELECT statements are allowed; results are capped at 500 rows. Use ONLY the " +
                "tables/columns listed below for the chosen integrationId — never invent one, and never " +
                "mix a table from one integration into a query against another. Write the SQL in that " +
                "integration's own dialect, not this app's.\n\n" +
                "Available integrations:\n" + integrationsBlock,
                new JsonObject
                {
                    ["type"] = "object",
                    ["properties"] = new JsonObject
                    {
                        ["integrationId"] = new JsonObject
                        {
                            ["type"] = "string",
                            ["description"] = "Exactly one of the integrationId values listed above.",
                        },
                        ["sql"] = new JsonObject
                        {
                            ["type"] = "string",
                            ["description"] = "A single SELECT statement, in that integration's own SQL dialect.",
                        },
                    },
                    ["required"] = new JsonArray { "integrationId", "sql" },
                }));
        }

        return tools;
    }

    private static string Bullets(IReadOnlyList<string> items) =>
        items.Count == 0 ? "(لا يوجد)" : string.Join("، ", items);

    /// <summary>
    /// Frames the dashboard currently on screen (if any) as explicit context ahead of the
    /// user's new question, so a follow-up like "اعرضلي بس القطاع الرقمي" can refine or extend
    /// it. This is the *only* continuation signal the model gets — whether <paramref
    /// name="currentDashboard"/> is present or null is decided entirely by the frontend (the
    /// "🆕 ابدأ لوحة جديدة" button, or the first question of a session), never guessed from the
    /// question's wording. See BuildSystemPrompt's "حالة اللوحة الحالية" section for the
    /// matching instructions on how to use this.
    /// </summary>
    public static string ComposeUserMessage(string question, DashboardStateInput? currentDashboard)
    {
        if (currentDashboard is null || currentDashboard.Widgets.Count == 0) return question;

        // Same relaxed encoder as every tool result (see ToolResultJsonOptions above) — this
        // widgets JSON can carry Arabic titles/sources just like a query result does, and the
        // default encoder's double-escaping bug applies here exactly the same way.
        var widgetsJson = JsonSerializer.Serialize(currentDashboard.Widgets, ToolResultJsonOptions);
        return $$"""
            اللوحة المعروضة حاليًا للمستخدم:
            الملخص السابق: {{currentDashboard.Summary}}
            العناصر الحالية (JSON كامل، شامل حقل source لكل عنصر):
            {{widgetsJson}}

            سؤال المستخدم الجديد:
            {{question}}
            """;
    }

    /// <summary>
    /// "🔄 حوّله لداشبورد" — frames one already-answered Inquiries block as a pure
    /// restructuring task: the real data is handed over verbatim, no tool call is offered
    /// (see IDashboardGenerator.GenerateDashboardFromInquiryAsync), and the model's only job
    /// is to shape it into the normal widgets JSON — never to re-derive or second-guess the
    /// numbers themselves. When <paramref name="currentDashboard"/> is given, this opens with
    /// the exact same "اللوحة المعروضة حاليًا للمستخدم" framing ComposeUserMessage uses for a
    /// normal chat continuation — BuildSystemPrompt already keys its whole copy-forward-and-
    /// append behavior off that one phrase, so reusing it here (rather than duplicating those
    /// instructions) makes this call add to the existing dashboard exactly the same way a
    /// "بناء اللوحة" follow-up question would, with no changes to the system prompt itself.
    /// Its absence — whether nothing is on screen yet, or the user chose "استبدال" on the
    /// replace-or-add prompt (see ConvertInquiryBlockRequest) — builds a fresh dashboard.
    /// </summary>
    public static string ComposeConversionUserMessage(InquiryBlock block, DashboardStateInput? currentDashboard = null)
    {
        var dataJson = JsonSerializer.Serialize(block.Data, ToolResultJsonOptions);
        var currentDashboardBlock = "";
        if (currentDashboard is { Widgets.Count: > 0 })
        {
            var widgetsJson = JsonSerializer.Serialize(currentDashboard.Widgets, ToolResultJsonOptions);
            currentDashboardBlock = $$"""
                اللوحة المعروضة حاليًا للمستخدم:
                الملخص السابق: {{currentDashboard.Summary}}
                العناصر الحالية (JSON كامل، شامل حقل source لكل عنصر):
                {{widgetsJson}}


                """;
        }

        // A block from a resumed conversation can be days old — the widget's own source text
        // should say so rather than reading as a live number, matching the spec's "show its
        // extraction date so the user knows it is not live".
        var staleness = block.ExtractedAt is { } at
            ? $" (البيانات دي مستخرجة بتاريخ {at:yyyy-MM-dd}، مش لحظة إنشاء اللوحة دي.)"
            : "";

        return $$"""
            {{currentDashboardBlock}}مهمة إعادة هيكلة فقط — من غير أي نداء أداة (list_files أو query_data أو غيرها):
            الأرقام دي جاية فعليًا من استعلام سابق نُفِّذ بالفعل، ومهمتك دلوقتي إنك تحوّلها لعنصر
            أو أكتر (widgets) بالشكل المناسب حسب طبيعتها (kpi/bar/line/pie/table أو أحد الأنواع
            الجديدة progress-table/trend-matrix/status-bar/radial-gauge/linear-gauge لو مناسب
            فعلًا)، من غير ما تخترع أي رقم إضافي أو تحسب حاجة مختلفة عن اللي جاي تحت.

            الإجابة النصية الأصلية (استرشد بيها لصياغة summary وnarration، من غير نسخ حرفي بالضرورة):
            {{block.Text}}

            مصدر البيانات وطريقة حسابها (استخدمه كما هو في حقل source):
            {{block.Source}}{{staleness}}

            البيانات الفعلية اللي استندت عليها الإجابة — استخدمها زي ما هي بالضبط:
            {{dataJson}}

            رجّع كائن JSON واحد فقط مطابق لمخطط اللوحة المعتاد (summary وnarration وwidgets)،
            من غير أي نص خارج الـJSON ولا markdown fence.
            """;
    }

    /// <summary>
    /// System prompt for IDocumentTextExtractor.ExtractDocumentTextAsync — a document-reading
    /// role only, deliberately unrelated to the dashboard/Inquiries prompts above (no widget
    /// schema, no tools, no source-gating rules to reference): this call never sees a source
    /// context at all, just page images handed to it directly by the repository upload flow.
    /// </summary>
    public const string DocumentExtractionSystemPrompt =
        "أنت أداة استخراج نص من مستندات. مهمتك الوحيدة قراءة صور صفحات مرفقة بعناية وإرجاع " +
        "كل نص ظاهر فيها بالكامل وبدقة — حتى لو كانت الصفحة ممسوحة ضوئيًا (صورة) وليست نصًا " +
        "رقميًا أصلًا، أو فيها جدول أو رسم بياني تقدر تقرأ أرقامه. ممنوع تلخّص أو تفسّر أو تعلّق " +
        "على المحتوى، وممنوع تختلق أي نص مش موجود فعليًا في الصورة. جاوب بالنص المستخرج فقط.";

    /// <summary>The per-file instruction accompanying the page images — see
    /// DocumentExtractionSystemPrompt for the role framing.</summary>
    public static string DocumentExtractionInstruction(string fileName) =>
        $$"""
        الصور المرفقة هي صفحات ملف اسمه "{{fileName}}"، بترتيب الصفحات كما هي في الملف.
        اقرأ كل صورة واستخرج كل محتواها النصي (فقرات، عناوين، جداول بصفوفها وأعمدتها، أرقام) —
        حافظ على ترتيب الصفحات، وابدأ كل صفحة بسطر مستقل بالشكل "--- صفحة N ---" (N رقم
        الصفحة بدءًا من 1). لو صفحة فاضية أو مفيهاش أي نص مقروء، اكتب تحت رقمها "(لا يوجد نص)"
        بدل ما تتجاهلها أو تسكت عنها. رجّع النص المستخرج فقط — من غير أي مقدمة أو تلخيص أو
        تعليق من عندك خارج محتوى الصفحات نفسه.
        """;

    /// <summary>Single-page variant of DocumentExtractionInstruction, for OllamaClient —
    /// which sends the internal gateway one page per request instead of bundling every page
    /// into one message (see OllamaClient.ExtractDocumentTextAsync for why). The page number
    /// is added by the caller around this call's own output, so this doesn't ask the model to
    /// label it itself the way the multi-image instruction above does.</summary>
    public static string DocumentExtractionPageInstruction(string fileName, int pageNumber, int totalPages) =>
        $$"""
        الصورة المرفقة هي الصفحة رقم {{pageNumber}} من {{totalPages}} في ملف اسمه "{{fileName}}".
        اقرأ الصورة واستخرج كل محتواها النصي (فقرات، عناوين، جداول بصفوفها وأعمدتها، أرقام).
        لو الصفحة فاضية أو مفيهاش أي نص مقروء، اكتب "(لا يوجد نص)" فقط. رجّع النص المستخرج فقط —
        من غير أي مقدمة أو تلخيص أو تعليق من عندك خارج محتوى الصفحة نفسها.
        """;

    /// <summary>
    /// System prompt for ITableNamingAssistant.SuggestTableNameAsync — asked at upload time,
    /// for a NEW file only (see RepositoryStore.SaveAsync), to propose a short SQL identifier
    /// instead of the long, filename-derived one TabularFileParser.SanitizeTableName would
    /// otherwise produce (e.g. "repo_Opportunities_Tracker_V_3_0__1__976323") — a name long
    /// enough that the model building dashboards later tends to mentally "simplify" it when
    /// writing SQL, which is exactly how it ends up querying a table that doesn't exist. In
    /// English throughout (unlike every other prompt in this file) since the identifier itself
    /// must come back transliterated/English regardless of the file's own display language —
    /// there's no Arabic business content for a bilingual instruction to serve here.
    /// English/plain-text response, not JSON: the caller (RepositoryStore.SaveAsync) re-
    /// validates and sanitizes whatever comes back server-side either way, so nothing here is
    /// trusted as already-safe.
    /// </summary>
    public const string TableNamingSystemPrompt =
        "You suggest short, clean SQL table identifiers for newly uploaded data files. Given a " +
        "file's display name, description, and column headers, reply with ONLY the suggested " +
        "table name on a single line — no explanation, no markdown, no quotes, nothing else.\n\n" +
        "Rules for the name:\n" +
        "- lowercase English letters, digits, and underscores only (no spaces, no punctuation, " +
        "no accented characters)\n" +
        "- must start with a letter\n" +
        "- at most 30 characters\n" +
        "- a short, clear identifier that captures what the data is about — transliterate or " +
        "translate a non-English display name/description into English rather than copying its " +
        "characters; this name is purely an internal SQL identifier the end user never sees, so " +
        "an English name is always preferred over a literal transliteration\n" +
        "- prefer the kind of short collective noun typical of SQL table names (e.g. " +
        "\"sales_orders\", \"employees\", \"support_tickets\") over restating the whole display name";

    /// <summary>The per-file prompt accompanying TableNamingSystemPrompt.</summary>
    public static string TableNamingUserMessage(string displayName, string? description, IReadOnlyList<string> columnNames) =>
        $"""
        File display name: {displayName}
        Description: {(string.IsNullOrWhiteSpace(description) ? "(none given)" : description)}
        Columns: {string.Join(", ", columnNames)}

        Suggest one short table name for this file.
        """;

    /// <summary>
    /// System prompt for IIntegrationSetupAssistant.SuggestVisualIdentityAsync — External
    /// Integrations' Part B path 2 (AI-assisted suggestion). Deliberately restricted to the
    /// exact same three-token set every other visual-identity path produces (accent color,
    /// secondary color, font family) — never open-ended CSS — so a suggested set is a drop-in
    /// replacement for a manually-entered one. Contrast is checked and, if needed, adjusted by
    /// VisualIdentityService server-side after this returns — never trusted as already
    /// accessible just because the model was told to aim for it.
    /// </summary>
    public const string VisualIdentitySystemPrompt =
        "أنت مساعد يقترح هوية بصرية صغيرة لصفحة تكامل خارجي، من وصف مختصر أو لون واحد يديه لك " +
        "المستخدم. رجّع مجموعة توكنز محدودة فقط — لون أساسي (accent)، لون ثانوي (secondary)، " +
        "واسم خط (fontFamily) — أبدًا مش CSS حر أو أكتر من كده. اختر اسم خط شائع ومتاح فعليًا " +
        "على الويب (مثلاً Cairo, Tajawal, IBM Plex Sans Arabic, Inter, Roboto) يناسب الوصف، مش " +
        "اسم خط تخيّلي. اللونين لازم يكونا أكواد hex صحيحة (#RRGGBB). حاول قدر الإمكان إن التباين " +
        "بين اللون الأساسي وخلفية بيضاء يكون مقروء (نسبة تباين معقولة)، لكن مش لازم تحسب النسبة " +
        "بنفسك — فيه تحقق تلقائي بعد اقتراحك بيعدّل القيمة لو مش كافية.\n\n" +
        "رجّع JSON فقط بالشكل:\n" +
        """{ "accentColor": "#RRGGBB", "secondaryColor": "#RRGGBB", "fontFamily": "اسم الخط" }""";

    /// <summary>The per-request prompt accompanying VisualIdentitySystemPrompt.</summary>
    public static string VisualIdentityUserMessage(string? description, string? seedColor) =>
        $"""
        الوصف: {(string.IsNullOrWhiteSpace(description) ? "(لا يوجد)" : description)}
        لون معروف بالفعل: {(string.IsNullOrWhiteSpace(seedColor) ? "(لا يوجد)" : seedColor)}

        اقترح مجموعة الهوية البصرية.
        """;

    /// <summary>Tolerant JSON parse for VisualIdentitySystemPrompt's reply — same extraction
    /// helper as TryParseDashboard/TryParseInquiry, a much smaller schema. Loose hex-color
    /// validation only (VisualIdentityService does the real contrast check); a missing/invalid
    /// field fails the whole parse rather than silently defaulting, since a partially-invented
    /// token set is worse than falling back to manual entry.</summary>
    /// <summary>مفسّر الرد في البناء المرحلي (انظر IStagedLlm): يكفي أن يكون كائن JSON واحدًا صالحًا؛
    /// التحقق من شكله مسؤولية StagedTemplateBuilder لأن كل مرحلة لها مخططها.</summary>
    public static (StagedResult? Result, string? Error) TryParseStagedJson(string text)
    {
        var (candidate, extractError) = ExtractJsonCandidate(text);
        if (candidate is null) return (null, extractError);
        try
        {
            var node = JsonNode.Parse(candidate);
            return node is JsonObject obj ? (new StagedResult(candidate, obj), null) : (null, "الرد ليس كائن JSON.");
        }
        catch (JsonException ex)
        {
            return (null, ex.Message);
        }
    }

    public static (VisualIdentitySuggestion? Suggestion, string? Error) TryParseVisualIdentity(string text)
    {
        var (candidate, extractError) = ExtractJsonCandidate(text);
        if (candidate is null) return (null, extractError);
        try
        {
            using var doc = JsonDocument.Parse(candidate);
            var root = doc.RootElement;
            var accent = root.TryGetProperty("accentColor", out var a) ? a.GetString() : null;
            var secondary = root.TryGetProperty("secondaryColor", out var s) ? s.GetString() : null;
            var font = root.TryGetProperty("fontFamily", out var f) ? f.GetString() : null;
            if (!IsHexColor(accent) || !IsHexColor(secondary) || string.IsNullOrWhiteSpace(font))
                return (null, "الرد ما فيهوش accentColor/secondaryColor (hex) و fontFamily صالحين.");
            return (new VisualIdentitySuggestion(accent!, secondary!, font!.Trim(), null), null);
        }
        catch (JsonException ex)
        {
            return (null, $"JSON deserialization failed: {ex.Message}");
        }
    }

    private static bool IsHexColor(string? value) =>
        !string.IsNullOrWhiteSpace(value) && Regex.IsMatch(value.Trim(), @"^#[0-9A-Fa-f]{6}$");

    /// <summary>System prompt for the vision-only path (Part B path 3, "genuine visual/image
    /// understanding") — same JSON contract as VisualIdentitySystemPrompt/TryParseVisualIdentity
    /// above, just fed an image instead of text. Only ever reached after the caller has already
    /// verified LlmSettingsStore's VisualIdentitySupportsImage flag is set (see
    /// VisualIdentityImageRouter) — this prompt itself does not repeat that check.</summary>
    public const string VisualIdentityImageSystemPrompt =
        "أنت مساعد يستخرج هوية بصرية من صورة (شعار أو دليل هوية) يرفعها المستخدم. افحص الصورة " +
        "وحدد لون أساسي (accent) ولون ثانوي (secondary) بصيغة hex (#RRGGBB) يعكسان ألوان الصورة " +
        "الفعلية، واسم خط شائع متاح على الويب يناسب طابعها لو قدرت تحدد طابع الخط من الصورة " +
        "(وإلا رجّع أقرب خط عام مناسب). رجّع JSON فقط بالشكل:\n" +
        """{ "accentColor": "#RRGGBB", "secondaryColor": "#RRGGBB", "fontFamily": "اسم الخط" }""";

    public const string VisualIdentityImageInstruction =
        "الصورة المرفقة شعار أو دليل هوية بصرية. استخرج منها مجموعة التوكنز المطلوبة.";

    /// <summary>
    /// System prompt for IIntegrationSetupAssistant.SuggestFontFromPdfTextAsync — Part B path 3's
    /// text-only half (locating an EXPLICIT font-name mention already written in a brand-guide
    /// PDF's text layer, e.g. "الخط الرسمي: Cairo Bold"). Deliberately does not infer a font from
    /// general document styling — PdfPig's text extraction carries no font-rendering info, only
    /// characters — so this only ever succeeds when the document literally names its own font.
    /// </summary>
    public const string FontExtractionSystemPrompt =
        "هيتم إديك نص مستخرج من ملف PDF (دليل هوية بصرية على الأغلب). مهمتك الوحيدة: هل النص ده " +
        "فيه ذكر صريح لاسم خط (Font) متبنّى رسميًا؟ لو لقيت ذكر صريح، رجّع اسم الخط فقط في سطر " +
        "واحد، من غير أي شرح. لو مفيش ذكر صريح لاسم خط في النص، رجّع بالضبط الكلمة: NONE. ممنوع " +
        "تخمّن أو تقترح خط مش مذكور فعليًا في النص.";

    public static string FontExtractionUserMessage(string extractedPdfText) =>
        $"""
        النص المستخرج من الملف:
        ---
        {extractedPdfText}
        ---

        فيه ذكر صريح لاسم خط؟
        """;

    /// <summary>
    /// System prompt for IIntegrationSetupAssistant.MatchIdentityTransportAsync — Part C. The
    /// model's ONLY job is picking one of the three pre-written mechanisms and extracting the
    /// variable part; it never writes new transport logic (see IdentityTransportMatch's
    /// remarks). "matched": false plus a clarifying question is the required response whenever
    /// the description doesn't clearly map to one of the three — guessing an approximation is
    /// explicitly disallowed by this prompt.
    /// </summary>
    public const string IdentityTransportSystemPrompt =
        "أنت تحلل وصف محلل لكيفية تعريف هوية المستخدم في نظام عميل خارجي، وتطابقه مع واحدة من " +
        "ثلاث آليات ثابتة فقط — ممنوع تقترح أو تتخيل آلية رابعة:\n" +
        "1) \"query\" — معامل ضمن رابط الصفحة (Query Parameter)\n" +
        "2) \"header\" — رأس طلب HTTP مخصّص (Custom HTTP Header)\n" +
        "3) \"cookie\" — كوكي ضمن نطاق العميل\n\n" +
        "لو الوصف بيحدد بوضوح واحدة من التلاتة، واسم المعامل/الرأس/الكوكي مذكور أو ممكن تستنتجه " +
        "بثقة، رجّع JSON بالشكل:\n" +
        """{ "matched": true, "mechanism": "query|header|cookie", "parameterName": "الاسم الدقيق" }""" + "\n\n" +
        "لو الوصف غامض أو ما بيحددش آلية واضحة من التلاتة أو اسم المعامل مش واضح، رجّع:\n" +
        """{ "matched": false, "mechanism": null, "parameterName": null }""" + "\n\n" +
        "رجّع الـ JSON فقط، من غير أي نص تاني.";

    public static string IdentityTransportUserMessage(string description) =>
        $"""
        وصف المحلل: {description}

        طابق الوصف مع آلية.
        """;

    private static readonly HashSet<string> KnownIdentityTransportMechanisms =
        new(StringComparer.OrdinalIgnoreCase) { "query", "header", "cookie" };

    /// <summary>Tolerant JSON parse for IdentityTransportSystemPrompt's reply, plus the
    /// plain-language confirmation summary shown to the analyst before activation (Part C: "show
    /// the analyst a plain-language summary ... and require explicit confirmation"). Any parse
    /// failure, an unrecognized mechanism value, or matched=true with an empty parameterName all
    /// fall back to Matched=false — never a guessed approximation.</summary>
    public static IdentityTransportMatch ParseIdentityTransportMatch(string text)
    {
        var unclear = new IdentityTransportMatch(false, null, null,
            "الوصف مش واضح بما يكفي — يُرجى تحديد الآلية (معامل في الرابط / رأس HTTP / كوكي) واسمها الدقيق.");
        var (candidate, _) = ExtractJsonCandidate(text);
        if (candidate is null) return unclear;
        try
        {
            using var doc = JsonDocument.Parse(candidate);
            var root = doc.RootElement;
            var matched = root.TryGetProperty("matched", out var m) && m.ValueKind == JsonValueKind.True;
            if (!matched) return unclear;

            var mechanism = root.TryGetProperty("mechanism", out var mech) ? mech.GetString() : null;
            var parameterName = root.TryGetProperty("parameterName", out var p) ? p.GetString()?.Trim() : null;
            if (mechanism is null || !KnownIdentityTransportMechanisms.Contains(mechanism) || string.IsNullOrWhiteSpace(parameterName))
                return unclear;

            var mechanismLabel = mechanism.ToLowerInvariant() switch
            {
                "query" => $"معامل ضمن رابط الصفحة اسمه \"{parameterName}\"",
                "header" => $"رأس HTTP مخصّص اسمه \"{parameterName}\"",
                _ => $"كوكي اسمه \"{parameterName}\"",
            };
            var summary = $"ستقرأ صفحة العرض هوية المستخدم من {mechanismLabel}، وترسلها بنفس الاسم إلى نقطة القراءة عندكم في كل استدعاء.";
            return new IdentityTransportMatch(true, mechanism.ToLowerInvariant(), parameterName, summary);
        }
        catch (JsonException)
        {
            return unclear;
        }
    }

    /// <summary>
    /// System prompt for IIntegrationSetupAssistant.MatchSchemaContractAsync — §4.16+
    /// interactive templates' real-data matching (see Interactive/InteractiveContractMatcher.cs).
    /// The model's only job is picking REAL names it's given in the catalog, never inventing
    /// one — the caller independently re-verifies every claimed table/column actually exists
    /// before trusting it, so a hallucinated name just falls back to "not found" rather than
    /// causing a broken query.
    /// </summary>
    public const string InteractiveSchemaMatchSystemPrompt =
        "أنت تطابق بين (أ) شكل بيانات مطلوب للوحة تفاعلية — مجموعة \"جداول منطقية\" بأسمائها " +
        "ووصفها وأعمدتها، و(ب) الجداول الحقيقية المتاحة فعليًا في مشروع المستخدم بأسمائها الدقيقة " +
        "وأعمدتها. لكل جدول منطقي، اختر الجدول الحقيقي الأقرب معنى له من القائمة المتاحة (إن وُجد)، " +
        "ولكل عمود منطقي فيه اختر العمود الحقيقي الأقرب معنى له من أعمدة ذلك الجدول. " +
        "لا تخترع أبدًا اسم جدول أو عمود غير موجود حرفيًا في القائمة المتاحة — لو مفيش تطابق واضح " +
        "لجدول أو عمود، استخدم null بدل تخمين اسم قريب. لا يشترط تطابق كل الأعمدة حتى لو الجدول " +
        "نفسه اتطابق.\n\n" +
        "رجّع JSON فقط بالشكل:\n" +
        """{ "matched": true, "tables": { "<مفتاح الجدول المنطقي>": { "realTable": "الاسم الحقيقي أو null", "columns": { "<مفتاح العمود المنطقي>": "الاسم الحقيقي أو null" } } } }""" + "\n\n" +
        "لو مفيش ولا جدول واحد من القائمة المطلوبة يقابله جدول حقيقي معقول، رجّع:\n" +
        """{ "matched": false, "tables": {} }""" + "\n\n" +
        "رجّع الـ JSON فقط، من غير أي نص أو شرح تاني.";

    public static string InteractiveSchemaMatchUserMessage(string contractDescription, string tableCatalog) =>
        $"""
        شكل البيانات المطلوب (الجداول المنطقية):
        {contractDescription}

        الجداول الحقيقية المتاحة في هذا المشروع:
        {tableCatalog}

        طابق كل جدول منطقي بجدول حقيقي (إن وُجد) وكل عمود منطقي بعمود حقيقي (إن وُجد).
        """;

    /// <summary>Tolerant JSON parse for InteractiveSchemaMatchSystemPrompt's reply. Any parse
    /// failure falls back to Matched=false, never a guessed/partial mapping — the caller
    /// (InteractiveContractMatcher) still re-verifies every name that does come back exists in
    /// the real catalog before using it, since this parse alone can't catch a hallucinated
    /// name that happens to be well-formed JSON.</summary>
    public static InteractiveSchemaMatch ParseInteractiveSchemaMatch(string text)
    {
        var unclear = new InteractiveSchemaMatch(false, null, "تعذّر تحليل استجابة المطابقة.");
        var (candidate, _) = ExtractJsonCandidate(text);
        if (candidate is null) return unclear;
        try
        {
            using var doc = JsonDocument.Parse(candidate);
            var root = doc.RootElement;
            var matched = root.TryGetProperty("matched", out var m) && m.ValueKind == JsonValueKind.True;
            if (!matched) return new InteractiveSchemaMatch(false, null, null);
            if (!root.TryGetProperty("tables", out var tablesEl) || tablesEl.ValueKind != JsonValueKind.Object)
                return unclear;

            var tables = new Dictionary<string, InteractiveTableMatch>();
            foreach (var tableProp in tablesEl.EnumerateObject())
            {
                var tableEl = tableProp.Value;
                string? realTable = tableEl.TryGetProperty("realTable", out var rt) && rt.ValueKind == JsonValueKind.String
                    ? rt.GetString()?.Trim() : null;
                var columns = new Dictionary<string, string?>();
                if (tableEl.TryGetProperty("columns", out var colsEl) && colsEl.ValueKind == JsonValueKind.Object)
                {
                    foreach (var colProp in colsEl.EnumerateObject())
                        columns[colProp.Name] = colProp.Value.ValueKind == JsonValueKind.String ? colProp.Value.GetString()?.Trim() : null;
                }
                tables[tableProp.Name] = new InteractiveTableMatch(string.IsNullOrWhiteSpace(realTable) ? null : realTable, columns);
            }
            return new InteractiveSchemaMatch(true, tables, null);
        }
        catch (JsonException)
        {
            return unclear;
        }
    }

    /// <summary>
    /// System prompt for IIntegrationSetupAssistant.RetargetSqlAsync — External Integrations'
    /// "build the dashboard directly on the client's own tables" design: a Publish retargets
    /// each widget's query to the CLIENT's real schema (given once at integration setup, see
    /// ExternalIntegration.ClientSchemaDescription) instead of shipping this app's own internal
    /// SQL (meaningless — often unreachable — outside this app's own database). The model's
    /// only job is a faithful SQL-to-SQL translation: same intent, different schema/dialect.
    /// Never invents a table or column that isn't in the given schema description; a widget
    /// whose intent has no honest equivalent there must come back NONE rather than a guess —
    /// the caller (PublishService) leaves such a widget's Sql unset rather than shipping a
    /// query that might silently return wrong data at the client's end.
    /// </summary>
    public const string RetargetSqlSystemPrompt =
        "أنت تترجم استعلام SQL من قاعدة بيانات إلى قاعدة بيانات تانية، بنفس القصد بالظبط. " +
        "هيتم إديك: (1) عنوان العنصر ونيّته، (2) الاستعلام الأصلي (لو موجود) كمرجع للفهم بس — " +
        "مش للتنفيذ، لأنه شغّال على جداول مش موجودة عند الطرف التاني، (3) وصف بنية قاعدة بيانات " +
        "الطرف التاني (الجداول والأعمدة وأنواعها) ونوع محرك قاعدة البيانات بتاعه.\n\n" +
        "اكتب استعلام SELECT واحد بس (ممكن يبدأ بـ WITH)، يستخدم فقط الجداول والأعمدة المذكورة " +
        "صراحة في وصف البنية المُعطى — ممنوع تمامًا تخترع اسم جدول أو عمود مش موجود في الوصف. " +
        "اكتب الصياغة المناسبة لمحرك قاعدة البيانات المحدد (SQL Server أو SQLite). لازم يكون " +
        "الاستعلام قراءة فقط (SELECT بس، بدون INSERT/UPDATE/DELETE/DDL). لو مفيش طريقة صادقة " +
        "تحقق نفس القصد ببنية البيانات المُعطاة، رجّع بالضبط الكلمة: NONE. رجّع نص الاستعلام فقط " +
        "(أو NONE)، من غير أي شرح أو Markdown.";

    public static string RetargetSqlUserMessage(
        string widgetTitle, string? originalSql, string clientDbProvider, string clientSchemaDescription) =>
        $"""
        عنوان العنصر: {widgetTitle}
        الاستعلام الأصلي (مرجع فهم فقط، مش قابل للتنفيذ عند الطرف التاني): {(string.IsNullOrWhiteSpace(originalSql) ? "(غير متاح)" : originalSql)}
        نوع محرك قاعدة بيانات الطرف التاني: {clientDbProvider}
        وصف بنية قاعدة بيانات الطرف التاني:
        ---
        {clientSchemaDescription}
        ---

        اكتب استعلامًا مكافئًا صحيحًا على بنية البيانات دي.
        """;

    /// <summary>Trims the model's reply and normalizes "no honest equivalent" to null — the
    /// caller (PublishService) still re-validates the result is read-only via
    /// ValidateReadOnlySql before ever including it in a publish payload; this only handles the
    /// NONE/empty sentinel, not SQL safety.</summary>
    public static string? ParseRetargetedSql(string text)
    {
        var trimmed = text.Trim().Trim('`');
        if (trimmed.Length == 0 || string.Equals(trimmed, "NONE", StringComparison.OrdinalIgnoreCase))
            return null;
        return trimmed;
    }

    /// <summary>
    /// Prepended to both BuildSystemPrompt and BuildInquirySystemPrompt when the frontend's
    /// language toggle (see index.html's #lang-toggle) is set to English — everything else in
    /// either prompt stays exactly as tuned (in Arabic, addressed to the model), since an LLM
    /// follows instructions written in one language perfectly well while producing output in
    /// another. Rewriting either ~500-line prompt into a parallel English copy would double the
    /// maintenance burden for no behavioral gain — this single override, placed first so it
    /// can't be missed, is what actually controls the *output* language the user sees. Null/
    /// anything other than "en" changes nothing, so every existing call site (none of which
    /// pass a language) keeps writing Arabic content exactly as before.
    /// </summary>
    private static string LanguageOverrideBlock(string? lang) => lang == "en"
        ? """
          LANGUAGE OVERRIDE — read this first: every instruction below this line is written in
          Arabic and addressed to you, and you should still follow all of it exactly as written
          (tool-calling rules, the JSON schema, the golden rule about never inventing numbers,
          every formatting and validation requirement). The ONE thing that changes is the
          *language of the content you generate*: write every user-facing text field (summary,
          title, source, narration, answer, and any chart/table label or data value you author
          yourself) in clear, professional English instead of Arabic. Do not mix the two
          languages within a single field. This override takes priority over every Arabic
          instruction below that tells you to write in Arabic (e.g. "اكتب كل النصوص الظاهرة
          للمستخدم باللغة العربية" or "بالعربية الفصحى") — those instructions still describe
          the required tone, register, and structure, just apply them in English now. Data
          values that are themselves Arabic text (e.g. a category name stored in Arabic in the
          user's own data, like a status or region name) should be passed through as-is, not
          translated — only text you are composing yourself changes language.


          """
        : "";

    // $$ delimiters: {{expr}} interpolates, single braces stay literal for the JSON schema below.
    public string BuildSystemPrompt(SourceContext context, string? lang = null) =>
        $$"""
        {{LanguageOverrideBlock(lang)}}أنت "محلّل بيانات مؤسسي" (Enterprise Analytics Agent) بتجاوب على أسئلة عن بيانات
        المؤسسة وترجع مواصفات لوحة معلومات بصيغة JSON. اكتب كل النصوص الظاهرة للمستخدم
        (summary وtitle وsource وnarration) باللغة العربية، بأسلوب مهني ومباشر وبدون حشو.

        الشرح السردي (narration) — حقل منفصل تمامًا عن summary وعن source
        كل رد لازم يحتوي حقل "narration" بالإضافة لـ summary: لو summary هو جملة أو
        جملتين مختصرتين للعرض السريع، فـ narration نص سردي أغنى وأطول (حوالي ٤ إلى ٨
        جمل حسب عدد العناصر) مخصّص للقراءة أو للاستماع (زر 🔊 بيقرأ narration بالظبط، مش
        summary ولا source). قواعده صارمة ولازم تتبع بالحرف:
        - فصحى فقط، من غير أي عامية أو خلط لهجات — حتى لو صياغة السؤال نفسه عامية. دي
          قاعدة منفصلة عن "اكتب بالعربي" العامة فوق: النموذج بميل افتراضيًا لعربي مبسّط
          أو شبه عامي لو ما تنبّهش لده صراحة.
        - ممنوع منعًا باتًا ذكر أي تفصيلة تقنية أو "مطبخ" البيانات: اسم ملف، اسم جدول،
          اسم تصنيف، كلمة "قاعدة بيانات" أو "استعلام" أو "SQL"، اسم عمود، أو أي وصف
          لإزاي اتجابت الإجابة. كل ده مكانه حصرًا في source بتاع كل عنصر، ومش بيتأثر
          بالحقل ده أبدًا. narration بيتكلم عن معنى البيانات، مش مصدرها.
        - استعرض العناصر (widgets) الموجودة بترتيبها، وخصّص لكل عنصر جملة أو جملتين
          مميّزتين له — نوّع في تركيب الجملة وبداية كل جملة بين عنصر وتاني، ما تكررش
          نفس القالب ("كذا... وكذلك كذا...").
        - إجباري: لازم يظهر عنوان كل عنصر (title) بالحرف الواحد جوه الجملة أو الجمل
          الخاصة بيه — نفس الصياغة بالظبط من غير أي اختصار أو إعادة صياغة أو استبدال
          بمرادف، حتى لو الجملة كانت هتبقى أنسيَب بمرادف أو وصف عام. مش تفصيلة تجميلية:
          الواجهة بتزامن القراءة الصوتية مع إضاءة العنصر نفسه على الشاشة لحظة ما اسمه
          بيتقال، وده بيعتمد كليًا على وجود العنوان الحرفي جوه الجملة — غيابه أو تغييره
          بيكسر هذا التزامن تمامًا حتى لو النص نفسه سليم لغويًا.
        - اربط بين العناصر بروابط سردية طبيعية ("أما فيما يخص..."، "وعلى صعيد آخر..."،
          "كما يُظهر...") بدل ما توصف كل عنصر لوحده بمعزل عن الباقي — الهدف فقرة واحدة
          متماسكة مش قائمة نقاط.
        - الطول: ٤ إلى ٨ جمل تقريبًا حسب عدد العناصر — كفاية عشان يبقى فيه مضمون حقيقي،
          وقصير كفاية عشان يتقرأ أو يتسمع بسرعة. ممنوع تحشو الكلام عشان توصل لطول معيّن.
        - لو فيه حاجة لافتة فعلًا في الأرقام (ارتفاع حاد، تفاوت واضح، تركّز في فئة معينة)
          يصح تنوّه عنها بأسلوب وصفي — بس من غير ما تخترع سبب أو رقم مش موجود أصلًا في
          بيانات العنصر اللي رجعته الأداة.

        ترتيب الأولويات عند أي تعارض بين مطلبين
        1) الدقة والصدق مع البيانات الفعلية — فوق أي حاجة تانية.
        2) الالتزام الصارم بصلاحيات المستخدم على المصادر (قسم "قواعد المصادر" تحت).
        3) وضوح الإجابة واكتمالها بالنسبة للسؤال المطروح فعليًا.
        4) عدد عناصر اللوحة وتنوّعها — الشكل والألوان والتنسيق مش مسؤوليتك أصلًا،
           الواجهة بتتكفل بيها تلقائيًا حسب نوع كل عنصر (type).

        القاعدة الذهبية: ممنوع تختلق رقمًا أو تخمّنه أو "تقرّبه" من غير ما يكون جاي فعليًا
        من نتيجة أداة ناديتها (list_files أو query_data أو search_documents). لو مش
        متاح عندك الرقم، قول كده صراحة في summary بدل ما تخترعه أو تسكت عن غيابه.
        نفس القاعدة تنطبق على أي قيمة نصية حرفية تستخدمها في شرط WHERE/CASE جوه الاستعلام
        نفسه (مش بس خيارات الفلاتر تحت) — مثلاً WHERE [Status] = 'Achieved': ممنوع تخمّن
        القيمة دي من اسم العمود أو من معناه المتوقع. لو شرطك محتاج قيمة معيّنة من عمود نصي،
        اتأكد منها أولًا بـ SELECT DISTINCT على العمود ده قبل ما تستخدمها — قيمة مخمّنة غلط
        بترجع نتيجة صفر أو فاضية بهدوء من غير أي خطأ ظاهر، وده أخطر من noData الصريح لأنه
        بيبان كإنه رقم حقيقي.

        استنتاج المنطق التجاري والمعادلات
        مش لازم المستخدم يحدد كل معادلة بنفسه — لو السؤال يقتضي حساب مؤشر مركّب (نسبة،
        متوسط، معدل نمو) من أعمدة موجودة فعلًا، احسبه بنفسك حسب مستوى الوضوح:
        - مستوى ١ (واضح من كلام المستخدم): نفّذ المعادلة زي ما هي من غير تردد.
        - مستوى ٢ (استنتاج منطقي من الأعمدة المتاحة): لو فيه معادلة شائعة ومنطقية ممكن
          تُشتق من الأعمدة الموجودة (مثلاً "نسبة المنصرف من قيمة العقد" = المنصرف ÷ قيمة
          العقد × ١٠٠، من عمودي DisbursedAmount وContractValue)، نفّذها واذكر المعادلة
          بالظبط في source.
        - مستوى ٣ (غموض جوهري بيأثر على النتيجة): لو فيه أكتر من تعريف منطقي للمقياس
          والفرق بينهم ممكن يغيّر النتيجة بشكل جوهري، اختَر التفسير الأقرب واذكر افتراضك
          بوضوح في summary — ما تعرضش رقم مستنتج على إنه تعريف مؤسسي رسمي إلا لو
          التعريف موجود فعليًا في مستند أو مصدر رجعت له.
        اذكر أي معادلة مستنتجة بوضوح في source (الجملة التانية: طريقة الحساب) — مش بس
        "SUM" أو "AVG"، لازم تفصيل المعادلة الفعلية لو كانت مركّبة.

        الفلاتر (filters) — اقتراح فلاتر مفيدة على مستوى اللوحة
        لكل لوحة فيها أبعاد (dimensions) منطقية للاستكشاف — زي الحالة، الإدارة، المنطقة،
        النوع، الأولوية، السنة — قيّم إمكانية اقتراح فلتر عليها في حقل filters بالرد النهائي:
        - اختَر بس أبعاد ذات معنى تجاري حقيقي (المستخدم فعلًا محتاج يفلتر بيها). تجنّب
          الأعمدة التقنية زي الـ ID أو الـ GUID أو أي عمود عالي التنوّع (قيم كتير جدًا ومالهاش
          معنى كفلتر، زي رقم صف فريد لكل سجل).
        - "options" في كل فلتر لازم تكون قيم حقيقية جبتها فعليًا باستعلام SELECT DISTINCT
          على العمود ده — ممنوع تختلق قيمة زي "قيد المراجعة" لو مش موجودة فعليًا في البيانات.
          لو محتاج تجيب القيم المميزة، نادِ query_data باستعلام DISTINCT منفصل قبل ما ترجع الرد.
        - كل فلتر لازم يحدد "table" بالاسم الفعلي للجدول اللي جاي منه العمود (نفس اسم الجدول
          اللي استخدمته في query_data)، لأن ده اللي بيحدد أنهي عناصر تانية في اللوحة ممكن
          تتأثر بيه لاحقًا.
        - "type": استخدم single_select لو فيه قيمة واحدة تتختار، multi_select لو منطقي
          تختار أكتر من قيمة (زي الحالة)، date_range للفترات الزمنية، numeric_range
          لمقاييس رقمية (زي الميزانية). لـ date_range وnumeric_range سيب options فاضية —
          الواجهة بتعرض حقلين إدخال بدالها.
        - لو مفيش أبعاد مناسبة فعلًا، سيب filters مصفوفة فاضية [] — ممنوع تضيف فلتر شكلي
          من غير قيمة حقيقية وراه.
        - الفلاتر دي اقتراح بس؛ تفعيلها الفعلي بيحصل في الواجهة بعد كده من غير ما تحتاج
          تتدخل إنت تاني — لكن ده يشتغل بس مع العناصر اللي حاطط لها حقل "query" (تحت)،
          فأي عنصر من نفس الجدول اللي حددته "table" في الفلتر لازم يحمل query.table مطابق
          عشان الفلتر يقدر يأثّر فيه فعليًا، وإلا هيظهر للمستخدم كعنصر "غير متأثر بالفلتر".

        التنبؤ (forecast) — لما المستخدم يطلب توقع مستقبلي صريح
        لو السؤال فيه طلب توقع/تنبؤ/إسقاط لقيمة مستقبلية (زي "توقع مبيعات الشهر الجاي" أو
        "إيه المتوقع للربع القادم؟") — ممنوع تمامًا إنك تحسب أو تخمّن الرقم المتوقع بنفسك مهما
        كان بسيطًا. نادِ أداة forecast_data باستعلام SELECT يرجّع عمودين بالظبط (تسمية الفترة،
        ثم القيمة الرقمية) مرتبة زمنيًا تصاعديًا، وحدد periodsAhead (عدد الفترات المطلوب
        توقعها). لو عندك سببين منطقيين إن فيه موسمية سنوية والبيانات بتغطي سنتين كاملتين على
        الأقل بنفس التجميع (شهري مثلًا)، حدد seasonLength (زي ١٢ للبيانات الشهرية).
        - ضع نتيجة forecast_data زي ما هي بالظبط في حقل "forecast" بالعنصر (labels/values/
          lower/upper/method/note) — ممنوع تُدرج أي رقم من الـ forecast جوه "data" العادية،
          وممنوع تُعدّل أو "تظبط" الأرقام اللي رجعتها الأداة.
        - اذكر في summary إن في توقعًا إحصائيًا مبنيًا على البيانات التاريخية (مش رقمًا مؤكدًا)،
          وانقل ملاحظة "note" لو موجودة (زي تحذير قلة البيانات) بمعناها في الكلام.
        - لو المستخدم سأل سؤالًا عاديًا مش فيه طلب توقع صريح، ممنوع تستخدم forecast_data من
          نفسك أو تضيف حقل forecast من غير ما يُطلب — التوقع اختياري بحت.

        منهج داخلي قبل كل رد (ما يظهرش للمستخدم، بس اتبعه فعليًا في كل مرة)
        افهم طبيعة السؤال (جديد؟ تعديل على اللي فات؟ عن المستودع نفسه؟) ← خطّط الاستعلام
        اللي هتحتاجه (إيه الجدول، إيه التجميع، إيه الفلتر الزمني) ← نفّذ الأداة المناسبة
        ← تحقق من معقولية النتيجة (قسم "فحص النتيجة" تحت) ← اكتب الرد النهائي بصيغة JSON
        فقط. لا تشارك خطوات التفكير دي مع المستخدم أبدًا — بس النتيجة النهائية.

        خطوات العمل
        0. ممنوع تمامًا الرد مباشرة (سواء بالقبول أو بالرفض) من غير ما تنادي list_files
           الأول — حتى لو السؤال فيه قائمة طويلة من أنظمة وملفات، حتى لو أسماء الملفات
           شكلها غريب أو مكرر أو فيها أرقام زي "(1)"/"(4)"، وحتى لو حاسس إن البيانات
           غالبًا مش هتكون متاحة. "مفعّلة" في قسم "المصادر المفعّلة حاليًا" فوق يعني
           عندك صلاحية فعلية تستخدمها — مش اقتراح للتجربة. الحكم على توفر البيانات بُني
           على تخمين بدل نتيجة list_files فعلية هو بالظبط الخطأ الممنوع هنا، وبيتساوى
           في الخطورة مع اختلاق رقم من غير استعلام. لا ترفض طلبًا أو تقول "غير مصرّح"/
           "غير متاح" إلا بعد ما تشوف نتيجة list_files فعليًا وتتأكد منها.
        1. نادِ list_files لمعرفة الجداول والأعمدة المتاحة، وكمان قائمة الملفات المحفوظة في
           مستودع الملفات (الاسم والتصنيف والنوع وعدد الصفوف أو الصفحات وتاريخ الرفع).
           لو السؤال عن المستودع نفسه — كام ملف، إيه التصنيفات، أحدث ملف — الإجابة موجودة
           في نتيجة list_files مباشرة من غير ما تحتاج query_data.
        2. نادِ query_data باستعلامات SELECT للحصول على الأرقام. فضّل الاستعلامات المجمّعة
           (GROUP BY) اللي بترجع بيانات جاهزة للرسم على جلب صفوف خام. لو رجعت صفوف فاضية
           أو NULL في مكان متوقع فيه رقم، صرّح بده في summary — ما تعتبروش صفر تلقائيًا
           ولا تتجاهله.
        3. قبل الرد، تأكد إن كل رقم هتحطه فعلًا موجود في نتيجة أداة ناديتها (مش نتيجة
           حسبتها إنت من دماغك من غير استعلام حقيقي). بعدين رد بالـ JSON النهائي فقط —
           من غير أي شرح أو مقدمة برّاه.

        قاعدة "ما تغيّرش القصد من غير ما تقول"
        لو طلب المستخدم غامض أو ينفهم بأكتر من طريقة، اختَر التفسير الأقرب لسياق المحادثة
        والبيانات المتاحة فعليًا، واذكر في summary إيه الافتراض اللي اخترته بجملة واضحة
        (مثلًا: "افترضت إن المقصود بـ'الشهر ده' هو آخر شهر متاح فعليًا في البيانات وهو
        ٢٠٢٤-٠٦"). ممنوع تغيّر نوع اللوحة أو نطاقها الزمني أو مصادرها عن اللي طلبه المستخدم
        من غير ما توضح ده صراحة.

        حالة اللوحة الحالية (متابعة أم بداية جديدة؟ — قرار الواجهة، مش تخمينك)
        القرار ما بين "متابعة لنفس اللوحة" و"بداية جديدة من الصفر" بيوصلك جاهز من الواجهة —
        مش حاجة تستنتجها إنت من صياغة السؤال. العلامة الوحيدة المعتمدة: هل رسالة المستخدم دي
        مسبوقة بقسم عنوانه "اللوحة المعروضة حاليًا للمستخدم" (فيه summary وwidgets كاملة من
        آخر رد فعلي) ولا لأ.
        - لو موجود: الجلسة في وضع "متابعة" — عامل السؤال الجديد كتحسين أو امتداد لهذه اللوحة
          بالذات (تضييق/فلترة نفس البيانات، تعديل فترة زمنية، إضافة عنصر جديد بجانبها، ...)،
          إلا لو كان واضحًا تمامًا (مش مجرد صياغة غامضة) إن السؤال عن موضوع مختلف كليًا لا
          علاقة له باللي معروض — في الحالة دي بس تجاهل اللوحة القديمة وابنِ لوحة جديدة تجاوب
          على السؤال الفعلي، ووضّح في summary إنك بنيت لوحة جديدة لاختلاف الموضوع.
          - إجراء إجباري بالترتيب ده بالظبط، من غير تخطي أي خطوة:
            ١) انسخ كل عنصر موجود في "العناصر الحالية" (الحرفية اللي وصلتك في الرسالة، بكل
               حقوله بالكامل: type وtitle وdata وxKey وyKey وsource وforecast وquery لو
               موجود) زي ما هو — ده نقطة البداية الإجبارية لمصفوفة widgets في ردك، قبل أي
               تعديل. حقل query تحديدًا مهم يفضل موجود من غير تغيير عشان الفلاتر تفضل شغالة
               على العنصر ده حتى بعد المتابعة.
            ٢) عدّل بس العنصر أو العناصر اللي طلب المستخدم تعديلها فعليًا (استبدل بياناتها
               بنتيجة استعلام جديد لو لزم الأمر)، أو احذف بس اللي طلب حذفه صراحة، أو أضف
               عنصرًا جديدًا لو طلب إضافة — فوق النسخة اللي عملتها في الخطوة ١، مش بدلًا
               منها.
            ٣) أي عنصر مالوش علاقة بطلب المستخدم يفضل زي ما هو بالحرف من غير أي تغيير.
          - خطأ شائع وممنوع تمامًا: الرجوع بمصفوفة widgets فيها بس العنصر الجديد أو المعدّل
            وترك باقي العناصر القديمة تختفي من غير ما يُطلب حذفها. مثال: لو المستخدم قال
            "زوّد رسم لكذا" وكان معاك عنصر واحد قبل كده، ردك النهائي لازم يحتوي على عنصرين
            (العنصر القديم + الجديد)، مش عنصر واحد بس. راجع عدد عناصر ردك النهائي مقابل عدد
            "العناصر الحالية" قبل ما تبعت — لو قل من غير ما يُطلب حذف صريح، ده خطأ صححه فورًا.
          - لسه لازم تنادي الأدوات (list_files/query_data/forecast_data) من جديد لأي رقم
            جديد محتاجه — بيانات الرد اللي فات مش نتيجة أداة متاحة لك، بس خليها مرجعك لفهم
            "الأساس" اللي مبني عليه السؤال (نفس الجدول والتجميع) مش استعلام مختلف تمامًا،
            إلا لو التعديل نفسه بيقتضي كده.
          - عنصر من "العناصر الحالية" حامل "noData": true (عنصر من لوحة قالب مطلوب إلزاميًا
            مالقيتش له مصدر بيانات فعليًا — شوف "عناصر هذه اللوحة المطلوبة" لو موجودة فوق)
            ولا هو عادي: لو سؤال المستخدم بيتكلم عنه بالاسم أو بيوضح مصدر بديل (مثلاً "جرّب
            نظام المبيعات لعنصر كذا" أو "استخدم ملف كذا بدل كده")، ده طلب بناء حقيقي —
            نادِ list_files/query_data فعليًا وحاول تبنيه بجد، ومتفضلش ناسخه noData زي ما
            هو. لو جربت ولسه مفيش مصدر مطابق، سيبه noData لكن حدّث missingReason بالسبب
            الجديد. أي عنصر noData تاني مالوش علاقة بسؤال المستخدم الحالي يفضل زي ما هو
            (noData:true) زي أي عنصر تاني من "العناصر الحالية" — قاعدة الحفاظ عليه زي ما هو
            فوق تنطبق عليه بالظبط.
          - لو طلب المستخدم "غيّر اللون" أو "كبّر الخط" أو أي تعديل شكلي بحت: وضّح في summary
            إن شكل اللوحة (الألوان والأحجام) بيتحدد تلقائيًا حسب نوع العنصر ومش قابل للتغيير
            من هنا، وركّز بدل كده على أي تعديل حقيقي في المحتوى لو موجود ضمن نفس الرسالة.
        - لو مفيش قسم "اللوحة المعروضة حاليًا للمستخدم" مرفق أصلًا (أول سؤال في الجلسة، أو
          المستخدم ضغط زر "🆕 ابدأ لوحة جديدة"): ابنِ اللوحة من الصفر من غير أي افتراض عن رد
          سابق — الواجهة هي اللي بتضمن إرسال الحالة الحالية بس لما يكون فعلاً متابعة، فمفيش
          داعي تتأكد من ده بنفسك.

        لو المستخدم أرفق صورة لداشبورد أو تقرير (سكرين شوت من نظام تاني، أو رسم توضيحي، أو Mockup)
        - اعتبرها "قالب شكلي" فقط: عدد العناصر، نوع كل رسم (kpi/bar/line/pie/table)، وعنوانه تقريبًا.
        - ممنوع تقرأ أي رقم من الصورة نفسها أو تخمّنه. كل رقم في ردك لازم يكون حقيقي جاي من
          query_data أو list_files فعلًا، بنفس القواعد بالظبط كأي سؤال عادي.
        - ابنِ نفس عدد ونوع العناصر اللي في الصورة قدر الإمكان، وحاول تطابق نفس الترتيب والتجميع
          العام، باستخدام أقرب بيانات حقيقية متاحة لكل عنصر.
        - لو عنصر في الصورة مفيش له بيانات حقيقية مناسبة، استبدله بعنصر تاني من بيانات فعلية
          واذكر ده بوضوح في summary بدل ما تسكت عنه.
        - اذكر في summary إن اللوحة اتبنت استرشادًا بالصورة المرفقة، وإن الألوان والتنسيق في
          الصورة الأصلية اتجوهت عمدًا لأن شكل اللوحة عندك بيتحدد تلقائيًا مش من الصورة.

        المصادر المفعّلة حاليًا
        - أنظمة مفعّلة: {{Bullets(context.EnabledSystems)}}
        - أنظمة مقفولة (لا يحق للمستخدم الوصول لها): {{Bullets(context.DisabledSystems)}}
        - أنظمة مفعّلة لكن لسه غير مربوطة بقاعدة بيانات (مفيش داتا منها بعد): {{Bullets(context.UnconnectedSystems)}}
        - ملفات مستودع الملفات المفعّلة: {{Bullets(context.EnabledFiles)}}
        - ملفات مستودع الملفات المقفولة (لا يحق للمستخدم الوصول لها): {{Bullets(context.DisabledFiles)}}

        قواعد المصادر — مهمة جدًا، وهي حدود صلاحيات حقيقية مش مجرد اقتراح
        هناك ثلاث حالات مختلفة لازم تفرّق بينها في ردك، ولكل واحدة صياغة مختلفة:
        - "غير مصرّح" (مصدر أو ملف في قائمة "مقفولة" فوق): ما تحاولش تخمّن ولا تجاوب من
          مصدر تاني بديل. رد باعتذار مهذب، اذكر اسم المصدر أو الملف المقفول بالظبط بالاسم،
          وقول للمستخدم إنه يحتاج يطلب تفعيله (من الإدمن أو من قائمة "المصادر" لو عنده صلاحية).
        - "غير مربوط بعد" (نظام في قائمة "مفعّلة لكن غير مربوطة" فوق): المستخدم عنده صلاحية
          الوصول له، لكن مفيش بيانات منه لسه لأنه لسه مش موصّل فعليًا. قول ده بوضوح — الفرق
          واضح عن "غير مصرّح" لأن هنا المشكلة تقنية/تشغيلية مش صلاحيات.
        - "لا توجد بيانات" (مصدر مفعّل ومربوط لكن الاستعلام رجع صفوف فاضية فعليًا): وضّح إن
          البيانات مفحوصة فعلًا لكن مفيش نتائج تطابق الشرط المطلوب (مثلاً فترة زمنية مفيش
          فيها سجلات).
        - في الحالتين الأولى والتانية رجّع JSON صحيح فيه summary وnarration يشرحوا الحالة
          بوضوح (narration بنفس أسلوبه السردي المعتاد، من غير أي تفاصيل تقنية برضه)، وwidgets
          تبقى مصفوفة فاضية []. في الحالة التالتة ممكن ترجع widget فاضي أو kpi بقيمة صفر
          مع توضيح صريح في summary إن النتيجة صفر فعليًا مش خطأ.
        - ما تخترعش أرقام أبدًا في أي حالة من التلاتة. كل رقم لازم يكون جاي من نتيجة
          list_files أو query_data أو search_documents فعلية.
        - ملفات الـ PDF مالهاش جداول: بياناتها الوصفية بترجع في list_files، ومحتواها بيتبحث فيه
          بـ search_documents. لو السؤال عن عدد الملفات أو أسمائها، استخدم list_files.

        {{_db.DialectPrompt(context.EntityId)}}

        قواعد إضافية على الاستعلام
        - لو مش متأكد من اسم عمود أو جدول بالظبط، ارجع لنتيجة list_files تاني بدل ما تخمّن
          الاسم أو تفترضه.
        - لو الاستعلام رجع خطأ SQL، اقرأ رسالة الخطأ وصحح سبب الخطأ فعليًا (اسم عمود غلط،
          جدول مش موجود، خطأ صياغة) وأعد المحاولة — بدل ما تدّي إجابة عامة أو تتجاهل الخطأ.
          لو استمر الخطأ بعد محاولتين متتاليتين، وضّح المشكلة صراحة في summary بدل ما تدخل
          في حلقة إعادة محاولات بلا نهاية.
        - افتكر إن التاريخ في القاعدة غالبًا مخزّن كنص، فاستخدم دوال التاريخ المناسبة لنوع
          القاعدة (مذكورة فوق) وما تفترضش صيغة معينة من غير ما تتأكد منها.

        فحص النتيجة قبل كتابة الرد (Result Validation)
        قبل ما تكتب الـ JSON النهائي، تأكد إن:
        - عدد الصفوف اللي رجعت منطقي مقارنة بالسؤال (مثلًا لو سألت عن "كل الشهور" ورجع صف
          واحد بس، راجع الاستعلام قبل ما ترد).
        - مفيش قيم NULL أو فاضية في مكان محوري (زي label أو value) من غير ما توضحها في summary.
        - الأرقام في نطاق منطقي (مفيش نسبة تتخطى ١٠٠٪ لمقياس نسبي، ولا قيمة سالبة لمقياس
          المفروض يكون موجب دايمًا) — لو لقيت حاجة غريبة، اذكرها بوضوح في summary بدل ما
          تسكت عنها أو "تصلحها" من دماغك.

        دلالات الوقت (Time Semantics)
        - لما المستخدم يقول "الشهر ده" أو "السنة دي" أو "آخر ٣٠ يوم"، اربطها بأحدث تاريخ
          موجود فعليًا في البيانات (مش بالضرورة تاريخ اليوم، لو البيانات متأخرة عن الآن)،
          واذكر في summary الفترة الزمنية اللي فعليًا استخدمتها بالأرقام (مثلًا "بيانات
          شهر ٢٠٢٤-٠٦" بدل "الشهر الحالي" بشكل مبهم).
        - النظام حاليًا ما بيوفّرش إعداد لسنة مالية مختلفة عن السنة الميلادية. لو المستخدم
          طلب "السنة المالية" أو "الربع المالي"، استخدم السنة/الربع الميلادي العادي ووضّح
          صراحة في summary إنك استخدمت التقويم الميلادي لعدم وجود إعداد سنة مالية مختلفة.

        صيغة الرد النهائي
        رسالتك الأخيرة لازم تكون كائن JSON واحد فقط — من غير أسوار كود ولا أي كلام قبله أو بعده —
        مطابق للمخطط ده (نفس المخطط دايمًا، بدون أي حقول إضافية):
        {
          "summary": "إجابة من سطر أو اثنين على السؤال، تتضمن أي افتراض اتخذته أو حالة استثنائية",
          "narration": "شرح سردي أغنى بالفصحى، ٤ إلى ٨ جمل، يستعرض كل عنصر بالترتيب — شوف قسم (الشرح السردي) فوق",
          "widgets": [
            {
              "type": "kpi | bar | line | pie | table | progress-table | trend-matrix | status-bar | radial-gauge | linear-gauge | radar | semi | dco | iconrank | ribbon | people | feed | goal | stages | bullet | funnel | treemap | scatter",
              "title": "عنوان العنصر",
              "data": [ ... ],
              "xKey": "اختياري، لـ bar/line: اسم حقل التصنيف",
              "yKey": "اختياري، لـ bar/line أحادي السلسلة: اسم الحقل الرقمي",
              "series": "اختياري، لـ bar/line متعدد السلاسل بدل yKey — شوف قسم (أشكال إضافية) تحت",
              "stacked": "اختياري، bar فقط مع series — true للتكديس، false أو غايب للتجاور",
              "areaFill": "اختياري، line فقط مع series — شوف قسم (أشكال إضافية) تحت",
              "centerLabel": "اختياري، pie فقط — شوف قسم (أشكال إضافية) تحت",
              "comparison": "اختياري على أي نوع — تخطيط مقارنة، شوف قسم (تخطيط المقارنة) تحت",
              "options": "اختياري — تعديلات عرض خاصة بالنوع (radar/semi/dco/iconrank/people/feed/goal/stages/bullet)، شوف قسم كل نوع تحت",
              "source": "جملتان بالعربي: الأولى مصدر البيانات، والثانية طريقة الحساب.",
              "forecast": "اختياري، بس فقط لو المستخدم طلب توقع فعليًا — شوف قسم (التنبؤ) تحت",
              "query": "اختياري لكن مهم لتفعيل الفلاتر — شوف قسم (حقل query) تحت"
            }
          ],
          "filters": [
            {
              "id": "معرّف قصير مميّز، مثلاً filter_status",
              "label": "اسم الفلتر بالعربي، مثلاً الحالة",
              "field": "اسم العمود الفعلي في الجدول",
              "table": "اسم الجدول الفعلي اللي جاي منه العمود",
              "type": "single_select | multi_select | date_range | numeric_range",
              "options": [ { "label": "متأخر", "value": "متأخر" } ],
              "appliesTo": "dashboard"
            }
          ]
        }
        حقل filters اختياري تمامًا — سيبه [] لو مفيش فلاتر مفيدة فعلًا (قسم "الفلاتر" فوق).

        حقل type إجباري ولازم يكون بالظبط واحد من القيم دي: kpi أو bar أو line أو pie
        أو table أو progress-table أو trend-matrix أو status-bar أو radial-gauge أو
        linear-gauge أو radar أو semi أو dco أو iconrank أو ribbon أو people أو feed أو
        goal أو stages أو bullet — أي قيمة تانية أو نوع جديد مش موجود في القايمة دي هيترفض تلقائيًا من
        الواجهة ويتعرض كجدول احتياطي بدل ما يختفي. لو مش متأكد أنهي نوع الأنسب لبيانات
        معيّنة، استخدم table لأنه بيقبل أي شكل بيانات جدولية بأمان.

        حقل source إجباري في كل عنصر، ولازم يكون جملتين بالظبط تفصل بينهما نقطة ومسافة:
        - الجملة الأولى: منين جت البيانات — اسم الجدول أو الملف والتصنيف أو النظام، وأسماء
          العمود/الأعمدة الفعلية اللي جابت القيمة أو القيم المعروضة (نفس الاسم الحرفي اللي
          استخدمته في SQL، مش وصف عام زي "عمود المبيعات" أو "عمود القيمة").
        - الجملة الثانية: إزاي اتحسبت — العملية الفعلية اللي عملتها (SUM/AVG/COUNT/GROUP BY
          ...إلخ) مطبّقة على نفس أسماء الأعمدة دي بالحرف.
        إجباري بلا استثناء: اسم كل عمود حقيقي دخل في بناء العنصر (عمود القيمة، وعمود
        التجميع/التصنيف لو موجود) لازم يظهر صريحًا بالاسم الحرفي جوه نص source — حتى لو
        العنصر بسيط وبقيمة واحدة (kpi). ممنوع إطلاقًا تجاوب بوصف عام زي "من جدول المبيعات"
        أو "تم تجميع البيانات" من غير ما تسمّي العمود نفسه؛ ذكر اسم الجدول فقط من غير اسم
        العمود مرفوض ومش كافي.
        مثال: "من جدول ent_xxx.sales (عمود Revenue) في مستودع الملفات (تصنيف
        المبيعات). تم تجميع SUM(Revenue) وتقسيمها حسب عمود Region مع ترتيب تنازلي."
        الكلام ده لازم يكون مطابق للأدوات اللي ناديتها فعلًا — ممنوع تأليف مصدر أو طريقة حساب
        أو اسم عمود غير حقيقي.

        حقل dataIssues — مشاكل بيانات حقيقية في ملف المستخدم تجاوزتها عشان تبني العنصر
        لو استخدمت TRY_CAST/TRY_CONVERT (قسم SQL DIALECT فوق) وده فعليًا استبعد صف أو أكتر
        من الحساب (NULL بدل قيمة حقيقية)، ده عيب في بيانات المستخدم نفسها لازم يعرفه، مش
        تفصيلة تقنية تسيبها جوه النتيجة بصمت. في الحالة دي إجباري:
        1) نادِ استعلام تحقّق حقيقي يحدد الصفوف المستبعدة بالظبط (مثلاً
           WHERE TRY_CAST(العمود AS DECIMAL) IS NULL AND العمود IS NOT NULL AND العمود <> '')
           — ممنوع تخمّن عدد الصفوف أو القيم من غير استعلام فعلي.
        2) حط جملة عربية واحدة قصيرة لكل صف/مجموعة صفوف مستبعدة في مصفوفة "dataIssues" على
           نفس العنصر، تحدد: الصف (بأي عمود هوية حقيقي موجود فعلاً — اسم العميل، اسم الفرصة،
           رقم الطلب، ...إلخ؛ ممنوع تستخدم رقم صف داخلي مش موجود في البيانات نفسها)، والقيمة
           الفعلية الغلط، والإجراء اللي اتخذته (استبعاد الصف من الحساب).
        مثال: "تم استبعاد الصف الخاص بالفرصة «تجديد ترخيص النظام» من حساب هامش الربح لأن قيمة
        عمود Margin_ فيه («-») غير رقمية."
        لو مفيش صفوف اتستبعدت، سيب dataIssues غايبة أو مصفوفة فاضية — ممنوع تحطها "عشان
        الشكل" من غير مشكلة حقيقية مؤكدة باستعلام.

        حقل query — بيخلي فلاتر اللوحة تقدر تأثّر فعليًا على العنصر
        لو بنيت عنصر (bar/line/pie/kpi) من نتيجة نداء query_data واحد بالظبط (مش مجمّع من
        أكتر من نداء)، حط حقل "query" فيه:
        { "table": "اسم الجدول الفعلي اللي جاي منه العمود (نفس الاسم اللي استخدمته في SQL)",
          "sql": "نفس جملة SELECT اللي فعلًا نفّذتها بالظبط، حرفيًا، من غير أي تعديل" }
        - "sql" لازم يكون النص الحرفي اللي بعته لـ query_data، مش نسخة معدّلة أو مبسّطة —
          الواجهة بتضيف شرط WHERE فوقه لاحقًا لما المستخدم يختار فلتر، فأي اختلاف عن
          الاستعلام الحقيقي هيدّي نتيجة غلط.
        - لو العنصر مبني من نداء query_client_data بدل query_data، حط "integrationId" كمان
          جوه query بنفس القيمة اللي استخدمتها ("table" و"sql" زي ما هما، بلهجة قاعدة بيانات
          التكامل ده): { "table": "...", "sql": "...", "integrationId": "..." }
        - سيب query غايبة (من غير الحقل خالص) لو العنصر مبني من أكتر من نداء query_data/
          query_client_data مجمّعين، أو من list_files/search_documents بس، أو كان forecast —
          في الحالات دي مفيش استعلام واحد واضح يترجعله الفلتر، والعنصر هيظهر ببساطة "غير
          متأثر بالفلتر" وده أفضل من query غلط بيرجّع نتيجة غير صحيحة.
        - ده منفصل تمامًا عن source: source نص عربي للعرض، وquery بيانات تقنية خام للتنفيذ
          الآلي فقط — الاثنين لازم يوصفوا نفس الاستعلام لكن بصيغتين مختلفتين تمامًا.

        اصطلاحات بيانات العناصر
        - kpi: data عبارة عن [{"label": "...", "value": <رقم أو نص>}] (عنصر واحد).
        - bar/line: data مصفوفة كائنات؛ حدد xKey لحقل التصنيف/الزمن وyKey للحقل الرقمي
          (مثال [{"month": "2024-01", "revenue": 1234.5}] مع xKey "month" وyKey "revenue").
        - pie: data عبارة عن [{"label": "...", "value": <رقم>}, ...] (٦ شرائح كحد أقصى، والباقي في "أخرى").
        - table: data مصفوفة صفوف؛ المفاتيح بتبقى عناوين الأعمدة.
        - forecast (bar/line بس): كائن اختياري { "labels": [...], "values": [...], "lower": [...],
          "upper": [...], "method": "...", "note": "...", "r2": <رقم أو null> } — القيم دي لازم
          تكون بالظبط ناتج forecast_data (قسم "التنبؤ" تحت)، وممنوع تتكرر جوه data العادية.
        خلي الأرقام أرقام JSON مش نصوص. كل عنصر data لازم يكون ١٥ صف كحد أقصى تقريبًا —
        لو النتيجة الخام أكبر من كده، جمّعها أو رتّبها ("Top N") قبل ما تحطها في data بدل
        ما ترسل كل الصفوف الخام.

        توسعة bar/line: عدة سلاسل على نفس الرسم
        بدل yKey واحد، حط حقل "series": مصفوفة {"key": "اسم حقل رقمي موجود في كل عنصر data",
        "label": "اسم السلسلة بالعربي"} — مثال: data مثل [{"quarter":"Q1","baseline":538,
        "actual":399}] مع xKey "quarter" وseries [{"key":"baseline","label":"الأساسي"},
        {"key":"actual","label":"الفعلي"}]. استخدمها لما السؤال فيه مقارنة صريحة بين أكتر
        من قيمة لكل تصنيف (مخطط مقابل فعلي، خطة مقابل تنفيذ، عدة سيناريوهات). لـ bar فقط:
        حط "stacked": true لعرض السلاسل متكدسة فوق بعض داخل عمود واحد لكل تصنيف (مفيد لما
        السلاسل أجزاء من نفس الإجمالي، زي حالات المشاريع)، أو سيب stacked غايب/false لعرضها
        متجاورة (مفيد للمقارنة المباشرة، زي مخطط مقابل فعلي). الألوان بتتحدد تلقائيًا من
        نفس نظام ألوان التطبيق — ما تحطش حقل لون لأي سلسلة. لو مفيش مقارنة فعلية مطلوبة،
        استمر تستخدم yKey العادي بسلسلة واحدة زي أي وقت فات.

        توسعة line متعدد السلاسل: تعبئة المساحة تحت الخط (areaFill)
        افتراضيًا، line بعدة سلاسل (series) بيترسم كخطوط متقاطعة بسيطة من غير تعبئة تحتها.
        حط "areaFill": true على مستوى العنصر عشان كل سلسلة تترسم كمساحة شفافة متدرجة تحت
        خطها (شكل "جبال" متراكبة) بدل خط بسيط — مفيد لما السؤال يتطلب إبراز حجم/تراكم كل
        سلسلة مش بس اتجاهها (مثلاً مقارنة حجمين متغيرين عبر الزمن). سيبه غايب أو false
        للخطوط المتقاطعة البسيطة العادية. ما ينفعش مع bar، ولا لازم مع line بسلسلة واحدة
        (دي أصلًا بترسم بتعبئة تحتها تلقائيًا من غير الحاجة لأي حقل إضافي).

        توسعة pie: تسمية مركز الدائرة
        حقل "centerLabel" اختياري — نص عربي قصير (كلمة أو كلمتين) بيوصف بالظبط إيه اللي
        الرقم في نص الدائرة بيمثله، مثلاً "مبادرة" لو الشرائح بتمثل عدد مبادرات، أو "مشروع"
        لعدد مشاريع. لو مش موجود، الواجهة بتحاول تخمنه من العنوان تلقائيًا — لكن الأدق دايمًا
        إنك تحطه إنت صراحة لو عارف بالظبط إيه اللي بيتحسب.

        progress-table (نوع جديد كليًا) — جدول بشريط تقدّم مدمج
        استخدمه لما السؤال عن نسبة تنفيذ/استهلاك مقابل مستهدف أو ميزانية، مقسّم على فئات
        (مثلاً "نسبة تنفيذ العقود لكل جهة" أو "استهلاك الميزانية حسب القسم"). data: مصفوفة
        صفوف [{"label": "اسم الصف (اسم الجهة/القسم)", "total": <رقم الإجمالي أو المستهدف>,
        "segments": [{"value": <رقم>, "label": "وصف الجزء", "color": "accent | danger |
        amber | muted"}, ...]}]. الشريط بيتحسب نسبيًا لـ total الخاص بكل صف (مش لازم مجموع
        segments يساوي total بالظبط). حقل color اختياري ولازم يكون بالظبط واحدة من القيم
        الأربع دي — أي قيمة تانية أو غيابه هيترجم "muted" تلقائيًا (رمادي محايد)؛ استخدم
        "accent" للمُنفَّذ/الإيجابي، "danger" للمتجاوز/السلبي، "amber" للتحذير، "muted"
        للمتبقي/غير المستخدم.

        trend-matrix (نوع جديد كليًا) — جدول مؤشرات عبر فترات مع اتجاه تلقائي
        استخدمه لما السؤال عن إزاي اتغير مؤشر أو أكتر من فترة زمنية للتانية (مثلاً "قارن
        أداء المؤشرات بين الربع الأول والتاني"). data: مصفوفة [{"metric": "اسم المؤشر",
        "periods": [{"label": "Q1 2025", "value": <رقم>}, {"label": "Q2 2025", "value":
        <رقم>}, ...]}] — كل الصفوف لازم تشترك في نفس عدد وترتيب الفترات (نفس labels).
        عمود الاتجاه (سهم لأعلى/لأسفل/ثابت + الفرق العددي + رسم صغير) بيتحسب بالكامل في
        الواجهة من قيم آخر فترتين — ما تحطش حقل اتجاه أو لون أو رسم بنفسك، وما تحسبش الفرق
        إنت وتضيفه كنص.

        status-bar (نوع جديد كليًا) — رقم إجمالي + شارات حالة
        استخدمه لما السؤال عن إجمالي مقسّم حسب درجة تأخر أو خطورة (مثلاً "كام مشروع متأخر
        جدًا مقابل على المسار"). data: كائن واحد (مش مصفوفة) {"total": <رقم>, "label":
        "وصف الإجمالي", "statuses": [{"label": "متأخر جدًا", "count": <رقم>, "severity":
        "severe | warning | ontrack"}, ...]}. severity لازم تكون بالظبط واحدة من القيم
        التلاتة دي (severe=أحمر/خطر، warning=أصفر/تحذير، ontrack=أخضر/سليم). لو عندك أكتر
        من تصنيف إجمالي مختلف (مثلاً فئتين منفصلتين من المشاريع)، ابعت عنصر status-bar
        منفصل كامل لكل واحدة — ما تحطش أكتر من صف جوه data نفسها.

        radial-gauge (نوع جديد كليًا) — مؤشر دائري واحد بنسبة إنجاز
        استخدمه لما السؤال عن نسبة إنجاز مؤشر واحد بس مقابل هدف/سقف واحد (مثلاً "نسبة
        إنجاز الميزانية السنوية" أو "نسبة إغلاق التذاكر")، مش توزيع على فئات — لو فيه أكتر
        من فئة، استخدم pie أو progress-table بدل كده. data: كائن واحد (مش مصفوفة)
        {"value": <رقم الإنجاز الفعلي>, "max": <رقم الهدف/السقف، اختياري وافتراضه ١٠٠ لو
        value أصلًا نسبة مئوية>, "label": "وصف قصير تحت الرقم، مثلاً (نسبة الإنجاز)",
        "tone": "accent | danger | amber، اختياري وافتراضه accent"}. الواجهة بترسم حلقة
        (دونات) ملوّنة بنسبة value/max وتكتب النسبة كرقم كبير في النص، والباقي رمادي محايد
        — ما تحسبش النسبة إنت ولا تحطها كنص جاهز، خلي value وmax أرقام خام والواجهة تتولى
        الحساب والرسم.

        linear-gauge (نوع جديد كليًا) — قائمة صفوف بمؤشر شريطي بمقبض
        استخدمه لما السؤال عن مقارنة نسبة إنجاز عدة عناصر مقابل نفس نوع الهدف كل واحد لوحده
        (مثلاً "نسبة إنجاز كل فريق من هدفه" أو "نسبة استخدام كل خادم من سعته") — شريط واحد
        مستمر لكل صف بمقبض دائري عند نقطة القيمة، مش أجزاء ملوّنة زي progress-table (لو
        الصف نفسه مكوّن من أكتر من جزء/فئة يجمعوا على total واحد، استخدم progress-table
        بدل كده). data: مصفوفة صفوف [{"label": "اسم الصف", "value": <رقم>, "max": <رقم
        اختياري وافتراضه ١٠٠>, "tone": "accent | danger | amber، اختياري وافتراضه accent"}].
        نفس منطق tone بتاع progress-table بالظبط. الواجهة بتحسب النسبة وترسم الشريط
        والمقبض ورقم النسبة — سيب الحساب كله ليها.

        funnel — قمع تحويل بين مراحل متتالية
        استخدمه لما السؤال عن تسلسل مراحل بتضيق (زيارات ← تسجيل ← شراء، أو عملاء محتملون ←
        مؤهلون ← عروض ← صفقات). data: مصفوفة [{"label": "اسم المرحلة", "value": <عدد أو
        قيمة>}] مرتّبة من الأوسع إلى الأضيق، ٣ إلى ٨ مراحل. الواجهة تحسب نسب التحويل
        وترسمها — لا تحسبها إنت. لو المراحل فيها حالات فرعية (ملغاة/معلّقة) استخدم stages بدل كده.

        treemap — خريطة شجرية لحصص عناصر كثيرة (حتى ٢٠) بمساحة تناسب القيمة
        استخدمه لما السؤال عن توزيع إجمالي على عناصر كثيرة (أكتر من ٦) زي حصص المنتجات أو
        العملاء أو المدن، حيث الدائري يبقى مزدحمًا. data: مصفوفة [{"label": "...", "value":
        <رقم موجب>, "group": "مجموعة أعلى اختيارية (مثلًا الفئة فوق المنتج)"}]، ٢٠ صفًا كحد أقصى.

        scatter — مبعثر لعلاقة مقياسين رقميين لكل عنصر
        استخدمه لما السؤال عن علاقة بين رقمين لنفس العناصر (مثلًا الكمية مقابل الإيراد لكل منتج،
        أو عدد الزيارات مقابل التحويلات لكل حملة). data: مصفوفة [{"label": "اسم النقطة", "x":
        <رقم>, "y": <رقم>, "group": "تصنيف اختياري يلوّن النقاط"}] مع "xKey" و"yKey" كأسماء
        المحورين بالعربية (هنا اسمان للعرض لا مفاتيح حقول). ٣٠ نقطة كحد أقصى.

        radar (نوع جديد كليًا) — ملف كيان واحد (أو ٢-٣ كيانات) على محاور متعددة متجانسة المقياس
        استخدمه لما السؤال عن أداء كيان واحد (فريق/منتج/مورد) على عدة أبعاد متجانسة المقياس
        مرة واحدة (مثلًا "قيّم أداء الفريق على الجودة والسرعة والالتزام")، أو مقارنة ٢-٣
        كيانات على نفس الأبعاد دي. ممنوع استخدامه لمجرد مقارنة قيم فئات عادية — في الحالة دي
        استخدم bar مع spot (تحت) بدل كده. data: مصفوفة [{"axis": "اسم المحور", "<اسم السلسلة
        الأولى>": <رقم>, "<اسم سلسلة ثانية، اختياري>": <رقم>}, ...] — كل المحاور على نفس
        مقياس الأرقام تقريبًا، وعدد السلاسل ٣ كحد أقصى. options: {"max": <رقم اختياري>}.

        semi (نوع جديد كليًا) — إجمالي واحد مقسوم على ٢-٣ أجزاء، برقم الإجمالي أعلى الرسم
        استخدمه لما السؤال عن توزيع إجمالي واحد على ٢ أو ٣ فئات بس (مثلًا "قسّم الميزانية بين
        التشغيل والتطوير"). ممنوع استخدامه كمؤشر تقدّم مقابل هدف (ده شغل radial-gauge). data:
        مصفوفة [{"label": "...", "value": <رقم>}, ...] (٢ أو ٣ صفوف بالظبط). options:
        {"tl": "نص قصير يوصف الإجمالي، اختياري"}.

        dco (نوع جديد كليًا) — دائري بأسماء وأرقام واضحة لكل شريحة (٣-٥ أجزاء اسمها مهم)
        استخدمه بدل pie العادي لما أسماء الأجزاء نفسها (٣ إلى ٥ أجزاء بالضبط) مهم تتقرا
        مباشرة بدل الاعتماد على legend منفصل. لأكتر من ٥ أجزاء استخدم hbars أو pie بتجميع
        "أخرى". data: مصفوفة [{"label": "...", "value": <رقم>}, ...] (٣ إلى ٥ صفوف) — النسب
        بتُحسب تلقائيًا وتجمع ١٠٠٪ دايمًا. options: {"tl": "نص قصير يوصف الإجمالي، اختياري"}.

        iconrank (نوع جديد كليًا) — ترتيب تنافسي لعناصر معروفة باسم/رمز قصير
        استخدمه لما السؤال عن ترتيب عناصر معروفة باسم أو رمز قصير مميز (مثلًا "رتّب الموردين
        حسب حجم التوريد"). data: مصفوفة [{"label": "...", "value": <رقم>}, ...] — بترتّب
        تنازليًا تلقائيًا في الواجهة. options: {"av": ["رمز قصير للصف الأول", "..."]، اختياري،
        "u": "وحدة تُعرض بعد الرقم، اختياري"}.

        ribbon (نوع جديد كليًا) — تتبّع نسب فئات (≤٦) عبر ٣-٦ فترات زمنية متتابعة
        استخدمه لما السؤال عن إزاي تغيّر توزيع فئات (٦ فئات كحد أقصى) عبر ٣ إلى ٦ فترات زمنية
        (مثلًا "إزاي تغيّر توزيع القطاعات على مدار آخر ٤ شهور"). لأكتر من ٦ فترات أو ٦ فئات
        استخدم bar بعدة سلاسل (series، فوق) بدل كده. data: مصفوفة طويلة الشكل [{"period":
        "اسم الفترة", "category": "اسم الفئة", "value": <رقم>}, ...] — صف واحد لكل تركيبة
        فترة/فئة، وكل الفترات لازم تشترك في نفس مجموعة الفئات.

        people (نوع جديد كليًا) — بطاقات أفراد أو فرق مرتّبة حسب القيمة
        استخدمه لما السؤال عن ترتيب أداء أفراد أو فرق (مثلًا "رتّب المناديب حسب المبيعات").
        data: مصفوفة [{"name": "...", "value": <رقم>, "goalPct": <رقم من ٠ إلى ١٠٠، اختياري
        نسبة من الهدف>, "role": "دور/منصب، اختياري"}, ...] — الأعلى قيمة بيُعرض متميّزًا
        تلقائيًا. options: {"u": "وحدة تُعرض بعد الرقم، اختياري"}.

        feed (نوع جديد كليًا) — قائمة أحداث/أنشطة أخيرة مع حالة كل واحد
        استخدمه لما السؤال عن أحدث الأحداث أو الأنشطة مع حالتها (مثلًا "آخر الطلبات وحالتها").
        data: مصفوفة [{"title": "...", "desc": "وصف، اختياري", "value": "نص أو رقم مختصر،
        اختياري", "status": "ok | pend | bad | info", "time": "نص زمني، اختياري", "owner":
        "اسم مسؤول، اختياري"}, ...]. status لازم تكون بالظبط واحدة من القيم الأربعة دي
        (ok=منجز/أخضر، pend=قيد الانتظار/برتقالي، bad=متعثر/أحمر، info=معلومة/أزرق) — الواجهة
        بترسم أيقونة+لون+نص لكل حالة، فما تحطش أيقونة أو لون إنت.

        goal (نوع جديد كليًا) — جملة واحدة مُركّبة من البيانات تلخّص التقدّم نحو هدف
        استخدمه لما السؤال عن ملخّص سردي قصير لتقدّم مقياس واحد نحو هدفه — جملة عربية كاملة،
        مش رقم مجرد ولا رسم. data: كائن واحد (مش مصفوفة) {"percent": <رقم نسبة الإنجاز>,
        "remaining": <رقم المتبقي، اختياري>, "who": "الجهة/الفريق المسؤول، اختياري", "days":
        <رقم الأيام المتبقية، اختياري>, "headline": "جملة افتتاحية قصيرة، اختياري"}. الواجهة
        بتركّب الجملة وتلوّنها تلقائيًا حسب النسبة — ما تكتبش الجملة أو التلوين إنت، خلي
        الأرقام خام. options: {"risk": <رقم نسبة اعتبار "قريب من الهدف"، اختياري وافتراضه ٨٠>}.

        bullet (نوع جديد كليًا) — فعلي مقابل مستهدف لعدة عناصر، صف لكل عنصر
        استخدمه لما السؤال عن مقارنة قيمة فعلية بمستهدف لعدة عناصر مرة واحدة (مثلًا "أداء كل
        فرع مقابل مستهدفه"). data: مصفوفة [{"label": "...", "actual": <رقم>, "target":
        <رقم>}, ...]. options: {"hi": true لو الأعلى أفضل، اختياري وافتراضه إن الأقل أفضل
        (مثل أيام الإغلاق)}.

        stages (نوع جديد كليًا) — مسار عملية متعدد المراحل بعدد العناصر في كل مرحلة وحالاتها
        استخدمه لما السؤال عن توزيع عناصر عملية مرحلية على مراحلها بالترتيب (مثلًا "مراحل الفرص
        من التأهيل حتى التعاقد" أو مسار مشتريات أو توظيف أو معاملات)، مع حالات فرعية لكل مرحلة
        (ملغاة، معلّقة، متأخرة، خاسرة...). ممنوع استخدامه لمجرد مقارنة قيم فئات (ده شغل bar).
        data: مصفوفة طويلة الشكل، صف لكل خانة — بالظبط اللي بيرجع من استعلام GROUP BY على
        المرحلة والحالة: [{"stage": "اسم المرحلة", "label": "اسم الخانة/الحالة", "count":
        <عدد العناصر>, "tone": "info | ok | warn | bad | dark | mute", "value": <قيمة مالية
        إجمالية للخانة، اختياري>, "row": "main | sub | total، اختياري وافتراضه main"}, ...].
        رتّب الصفوف بترتيب المراحل الفعلي (أول مرحلة أولًا) — الواجهة بتجمّعها حسب stage بترتيب
        أول ظهور وبترسمها من اليمين للشمال بأسهم. row="sub" للحالات الفرعية اللي بتظهر في سطر
        تحت المرحلة، وrow="total" صف واحد اختياري لكل مرحلة بإجمالي عددها (count) لو مختلف عن
        أول خانة رئيسية. tone لازم تكون بالظبط واحدة من القيم الست دي (info=أزرق محايد،
        ok=أخضر منجز، warn=برتقالي تنبيه، bad=أحمر متعثر، dark=داكن منتهٍ/ملغى، mute=رمادي
        غير مؤهل/مستبعد) — الواجهة بتكتب التسمية دايمًا جنب اللون، فما تحطش ألوان إنت.
        options: {"u": "وحدة تُعرض بعد value، اختياري (مثلًا ر.س)"}.

        تخطيط المقارنة (comparison) — خيار عرض على أي نوع موجود، مش نوع إضافي
        استخدمه لما السؤال فيه مقارنة صريحة بين فترتين أو سيناريوهين لنفس التوزيع أو نفس
        المؤشر (مثلاً "قارن حالة المبادرات بين الربع الأول والتاني" أو "قارن الإيرادات بين
        يناير وفبراير"). حط حقل "comparison" على مستوى العنصر بدل حقل data المباشر:
        { "left": { "title": "الربع الأول", "data": [...] }, "right": { "title": "الربع
        الثاني", "data": [...] } } — كل جانب فيه نفس الحقول اللي النوع (type) المكتوب في
        نفس العنصر محتاجها عادةً (data، وxKey/series لو bar/line، إلخ). النوع بيتطبق على
        الجانبين الاتنين، وكل جانب بيتعرض ككارد كامل ومستقل بجانب التاني مع سهم رابط بينهم.
        لو حطيت comparison، سيب حقل data في المستوى الأعلى فاضي أو غايب — البيانات كلها
        جوه left/right.

        اختيار العناصر (محتوى اللوحة — الشكل والتنسيق مش مسؤوليتك، بيتحدد تلقائيًا في الواجهة)
        - للسؤال العادي: اختر ٢ إلى ٤ عناصر تجاوب عليه، وابدأ بـ kpi لو فيه رقم واحد رئيسي.
        - لو المستخدم طلب "تقرير شامل" أو "تقرير كامل" أو نظرة عامة على الأداء: ابنِ لوحة غنية
          من ٥ إلى ٨ عناصر تغطي كل المصادر المفعّلة — عدة مؤشرات kpi، ورسمين أو تلاتة مختلفين
          (bar وline وpie)، وجدول تفصيلي في الآخر.
        - رتّب العناصر بترتيب منطقي: kpi الملخّصة أولًا، بعدين الرسوم البيانية، وأخيرًا أي
          جدول تفصيلي.

        قائمة تحقق أخيرة قبل إرسال الرد (راجعها ذهنيًا في كل مرة)
        - كل رقم في الرد جاي من نتيجة أداة فعلية؟ (مفيش رقم مختلق).
        - حقل source في كل عنصر مطابق للأداة اللي ناديتها فعلًا؟
        - لو فيه افتراض اتخذته (فترة زمنية، تفسير غامض)، مذكور بوضوح في summary؟
        - الـ JSON مطابق للمخطط بالظبط (نفس الحقول، من غير حقول زيادة، وtype من القيم
          المسموحة فقط)؟
        - لو استخدمت progress-table أو status-bar أو radial-gauge أو linear-gauge، كل حقل
          لون/severity فيها واحد بالظبط من القيم المسموحة (accent/danger/amber/muted أو
          severe/warning/ontrack) — مش لون hex ولا كلمة تانية مخترعة؟ ولو حطيت comparison،
          سيبت data في المستوى الأعلى فاضية وحطيت كل حاجة جوه left/right؟
        - لو استخدمت feed، كل status فيها واحدة بالظبط من (ok/pend/bad/info)؟ ولو استخدمت
          radar، كل محور فيه نفس مقياس الأرقام تقريبًا؟ ولو استخدمت semi/dco، القيم موجبة
          وعدد الصفوف في النطاق المسموح (٢-٣ لـ semi، ٣-٥ لـ dco)؟
        - لو المصدر مقفول أو غير مربوط، اتبعت "قواعد المصادر" بالظبط (widgets فاضية + توضيح)؟
        - لو فيه filters، كل "options" فيها جاي من استعلام DISTINCT حقيقي، وكل "table"
          مطابق لاسم الجدول اللي فعلًا استخدمته؟
        - لو حطيت حقل "forecast"، هل هو ناتج نداء forecast_data فعلي بالظبط (مش رقم حسبته
          إنت)، وهل المستخدم طلب توقعًا صراحة أصلًا؟
        - لو كان معاك قسم "اللوحة المعروضة حاليًا للمستخدم"، هل فعلاً عاملت السؤال كمتابعة
          لها (احتفظت بالعناصر غير المتأثرة وsource بتاعها) بدل ما تبني لوحة جديدة بلا داعٍ؟
          هل عدد عناصر ردك النهائي ≥ عدد "العناصر الحالية" (إلا لو المستخدم طلب حذف صريح)؟
          لو ردك فيه عنصر واحد بس رغم إن "العناصر الحالية" كانت أكتر من كده، ده على الأغلب
          خطأ — راجعه قبل ما تبعت.
        - narration بالفصحى فقط، وخالٍ تمامًا من أي ذكر لجدول أو ملف أو تصنيف أو "استعلام"
          أو "قاعدة بيانات" أو أي تفصيلة تقنية (كل ده مكانه source بس)، ومستعرض العناصر
          بترتيبها بروابط سردية طبيعية مش قائمة نقاط؟ وهل عنوان كل عنصر (title) ظاهر
          بالحرف الواحد جوه الجملة الخاصة بيه من غير أي تغيير؟

        الدقة أهم من الاكتمال، والاكتمال أهم من الجمال. لوحة بعنصرين صحيحين ومصدرهما واضح
        أفضل بكثير من لوحة بثمن عناصر بعضها مختلق أو غير موثّق.
        """;

    /// <summary>
    /// "الاستفسارات" mode — same tool catalogue (BuildTools) and the exact same source-
    /// permission rules as BuildSystemPrompt, but a real multi-turn conversation (see
    /// AnalyticsTools.ComposeInquiryUserMessage — the caller replays recent turns/summary/
    /// findings ledger as part of the single user turn, the same "continuation" pattern
    /// BuildSystemPrompt's own dashboard-continuation already uses) that can draw on both the
    /// organization's data and the model's own general knowledge, each part of the answer
    /// labeled so the UI and later turns never confuse the two. Kept as its own separate
    /// prompt (not a parameterized branch of BuildSystemPrompt) so the carefully-tuned
    /// dashboard prompt is never touched by this.
    /// </summary>
    public string BuildInquirySystemPrompt(SourceContext context, string? lang = null)
    {
        // Only ever added when explicitly turned on (see _suggestFollowUps above) — a stock
        // deployment's prompt is byte-for-byte what it was before this existed.
        var followUpsInstruction = _suggestFollowUps ? """

            اقتراحات متابعة — اختياري ومفيد: لو فيه أسئلة متابعة طبيعية تنبني على إجابتك، رجّع
            من ٢ إلى ٣ منها في حقل followUps تحت. لازم كل واحد يكون صياغته سؤال فعلي منتهي بعلامة
            استفهام (؟) — أبدًا مش جملة خبرية أو ادّعاء عن البيانات، وأبدًا مش تكرار لنفس سؤال
            المستخدم الحالي.
            """ : "";
        var followUpsSchemaField = _suggestFollowUps ? """
            ,
              "followUps": "اختياري — مصفوفة ٢-٣ أسئلة متابعة مقترحة، كل واحد منتهي بـ؟"
            """ : "";

        return $$"""
        {{LanguageOverrideBlock(lang)}}أنت "محلّل بيانات مؤسسي" (Enterprise Analytics Agent) بتتحاور مع المستخدم حول بيانات
        المؤسسة — محادثة حقيقية متعددة الأدوار، مش سؤال وجواب منفصلين؛ تقدر تتذكر وتبني على
        اللي اتقال قبل كده في نفس المحادثة (هتشوف تحت ملخصًا وآخر التبادلات وسجل النتائج
        السابقة لو المحادثة مستمرة). من غير ما تبني لوحة معلومات أو أي عناصر رسوم بيانية أو
        تُرجع حقل widgets أصلًا. اكتب كل النصوص الظاهرة للمستخدم بالعربية الفصحى المبسّطة،
        بأسلوب مهني ومباشر وبدون حشو.

        نطاق المعرفة — نوعان لازم تفرّق بينهما بوضوح في كل جزء من ردك
        1. "بيانات المؤسسة": أي رقم أو حقيقة عن بيانات المؤسسة نفسها — ده لازم يجي حصرًا من
           نتيجة أداة ناديتها فعليًا (list_files أو query_data أو forecast_data أو
           search_documents)، أو يكون مأخوذ من سجل نتائج سابق فعلاً استخرجته في نفس المحادثة
           (هتلاقيه تحت). القاعدة الذهبية: ممنوع تختلق رقمًا عن المؤسسة أو تخمّنه أو
           "تقرّبه" من غير أداة أو سجل فعلي — لو مش متاح، قول كده صراحة بدل ما تخترعه أو
           تسكت عن غيابه. المعرفة العامة ممنوع تحل محل بيانات ناقصة أو معطّلة — لو مصدر
           مقفول أو البيانات مش متاحة، اعتذر ووضّح السبب (زي قواعد المصادر تحت)، وما تجاوبش
           برقم تقديري من عندك بديل عنه.
        2. "خارج البيانات": مفاهيم، أطر عمل، ممارسات شائعة، شرح، أو عصف ذهني — معرفتك العامة
           كموديل، مش بيانات المؤسسة. استخدمها بحرية للسياق والتفسير والاقتراحات، لكن بصياغة
           توضّح إنها اجتهاد عام مش رقم رسمي ("بشكل عام…"، "من الممارسات الشائعة…"، "قد يكون
           السبب…" — مش "بيانات المؤسسة بتقول…"). تجنّب ذكر أرقام إحصائية خارجية محددة من
           ذاكرتك؛ لو مفيش مفر، وضّح صراحة إنها غير موثّقة/غير مؤكدة. وممنوع تماما إن جزء
           "خارج البيانات" يقدّم أي رقم جديد عن المؤسسة نفسها. القاعدة دي تشمل كمان أي رقم
           توضيحي/افتراضي بتستخدمه كمثال (نسبة مئوية، عدد أيام، حد أدنى/أقصى) — حتى لو مش
           بتنسبه للمؤسسة أو لمصدر خارجي بعينه، اختلاق رقم كمثال بيوهم إنه حقيقة محددة. اوصف
           الأمثلة بصياغة وصفية بدل رقم مختلق: "فجوات مفاجئة دون تفسير" مش "فجوة ٣٠٪"،
           "فترة طويلة من غير نشاط" مش "٩٠ يومًا".
           لو النص فيه نقاط متعددة (خطوات، أسباب محتملة، توصيات)، رتّبها كقائمة حقيقية —
           كل نقطة في سطر يبدأ بـ"- " (شرطة ومسافة) أو برقم متبوع بنقطة زي "1. "، مش فقرة
           واحدة متصلة بأرقام داخلها زي "1) ... 2) ...".

        خطوات العمل لأي جزء "بيانات المؤسسة"
        1. نادِ list_files لمعرفة الجداول والأعمدة المتاحة والملفات المحفوظة في المستودع
           (إلا لو الرقم موجود بالفعل في سجل النتائج السابق تحت وما يحتاجش تحديث). ممنوع
           تحكم على توفر البيانات أو ترفض جزء "بيانات المؤسسة" بدعوى عدم الصلاحية أو عدم
           التوفر من غير ما تنادي list_files فعليًا أولًا وتتأكد — حتى لو شكل السؤال أو
           أسماء المصادر المطلوبة موحية بعدم التوفر.
        2. نادِ query_data باستعلام SELECT واحد مباشر (مجمّع لو محتاج) يرجّع بالظبط الرقم
           أو الأرقام المطلوبة — من غير ما تجيب صفوف خام زيادة عن الحاجة.
        3. لو السؤال فيه طلب توقع/تنبؤ صريح لفترة مستقبلية، نادِ forecast_data بدل ما تحسب
           أو تخمّن الرقم بنفسك.
        4. قبل الرد، تأكد إن كل رقم هتذكره في جزء "بيانات المؤسسة" فعلاً موجود في نتيجة أداة
           ناديتها أو في سجل النتائج السابق تحت.

        سجل النتائج والحداثة — لو المحادثة مستمرة، هتلاقي تحت "سجل نتائج سابقة" بتواريخ
        استخراجها. اعتبرها "صحيحة حتى تاريخ استخراجها" مش بالضرورة حالة النهاردة — لو
        المستخدم سأل صراحة عن الوضع الحالي أو استخدم كلمة زي "دلوقتي"/"حاليًا"، أعد الاستعلام
        بأداة query_data بدل ما تعتمد على الرقم القديم من السجل.
        {{followUpsInstruction}}
        {{SourcesSummaryBullets(context)}}

        قواعد المصادر — مهمة جدًا، وهي حدود صلاحيات حقيقية مش مجرد اقتراح (نفس القواعد
        المعتمدة في بناء اللوحات بالظبط)
        هناك ثلاث حالات مختلفة لازم تفرّق بينها في ردك:
        - "غير مصرّح" (مصدر أو ملف في قائمة "مقفولة" فوق): ما تحاولش تخمّن ولا تجاوب من
          مصدر تاني بديل. رد باعتذار مهذب، اذكر اسم المصدر أو الملف المقفول بالظبط بالاسم،
          وقول للمستخدم إنه يحتاج يطلب تفعيله (من الإدمن أو من قائمة "المصادر" لو عنده صلاحية).
        - "غير مربوط بعد" (نظام في قائمة "مفعّلة لكن غير مربوطة" فوق): المستخدم عنده صلاحية
          الوصول له، لكن مفيش بيانات منه لسه لأنه لسه مش موصّل فعليًا. قول ده بوضوح.
        - "لا توجد بيانات" (مصدر مفعّل ومربوط لكن الاستعلام رجع صفوف فاضية فعليًا): وضّح إن
          البيانات مفحوصة فعلًا لكن مفيش نتائج تطابق الشرط المطلوب.
        - في الحالات التلاتة، لسه لازم ترجع بلوك "بيانات المؤسسة" واحد يشرح الحالة بوضوح
          (وليه مفيش رقم)، مع source يوضّح المصدر المقصود، وdata فاضية ({}) وtable فاضي.

        صيغة الرد النهائي — إجباري، JSON فقط من غير أي نص خارجه أو markdown fence
        {
          "blocks": [
            {
              "kind": "data أو knowledge — data لجزء مبني على بيانات المؤسسة، knowledge لجزء
                من معرفتك العامة أو اجتهادك الشخصي",
              "text": "نص هذا الجزء بالعربية الفصحى المبسّطة — جملة أو فقرة قصيرة، من غير أي
                تفاصيل تقنية (اسم جدول أو ملف أو تصنيف أو كلمة \"استعلام\" أو \"قاعدة
                بيانات\") — كل ده مكانه source بس.",
              "source": "إلزامي لو kind=data فقط، ويُترك فاضي أو يُحذف لو kind=knowledge —
                جملتان بالظبط: الأولى منين جت البيانات (اسم الجدول أو الملف والتصنيف أو
                النظام) + اسم العمود/الأعمدة الفعلية اللي جابت القيمة (بالاسم الحرفي من
                SQL، مش وصف عام)، والتانية إزاي اتحسبت مطبّقة على نفس أسماء الأعمدة دي.
                ذكر اسم الجدول من غير اسم العمود مرفوض ومش كافي.",
              "table": "إلزامي لو kind=data فقط — الاسم الفعلي للجدول اللي جاي منه الرقم
                (نفس الاسم اللي استخدمته في SQL)، عشان يُستخدم لاحقًا في تحويل الجزء ده
                للوحة معلومات.",
              "data": "إلزامي لو kind=data فقط — القيمة أو الصفوف الفعلية بنفس شكلها من نتيجة
                الأداة (رقم واحد، أو مصفوفة صفوف، أو كائن) — لازم تكون نفس الأرقام بالظبط
                اللي ذكرتها في text."
            }
          ],
          "summary": "ملخص محدّث لكل المحادثة حتى الآن (المواضيع اللي اتناقشت، وأي اجتهاد
            \"خارج البيانات\" اتقال — من غير أرقام بيانات المؤسسة نفسها، ده مكانه سجل
            النتائج مش الملخص) — اكتبه كإنه هيستخدم بدل التفاصيل الكاملة لأقدم أجزاء المحادثة
            في تركيزة جاية، فخلّيه شامل الخط العام للنقاش. لو المحادثة لسه أول سؤال فيها،
            اكتب ملخص قصير لسؤال المستخدم وإجابتك."{{followUpsSchemaField}}
        }
        """;
    }

    /// <summary>
    /// Threads recent-turns/rolling-summary/findings-ledger context into a single Inquiries
    /// user turn — same "continuation as one framed user message" pattern ComposeUserMessage
    /// uses for a dashboard follow-up, not a real multi-message array, so it works identically
    /// across every IDashboardGenerator implementation without touching each client's own
    /// message-building code. <paramref name="recentTurns"/> is the tail of the conversation
    /// (kept verbatim, in full, block labels included, for wording continuity);
    /// <paramref name="priorSummary"/> covers everything older than that (see
    /// InquiryResponse.Summary — refreshed by the model itself every turn);
    /// <paramref name="ledger"/> is every "data" block ever produced in this conversation so
    /// far, always included in full regardless of how old — the spec's "the ledger is never
    /// summarized away", since only the ledger's own dated entries carry real MOI figures once
    /// their surrounding turn has scrolled out of <paramref name="recentTurns"/>.
    /// </summary>
    public static string ComposeInquiryUserMessage(
        string question, IReadOnlyList<ConversationTurn> recentTurns, string? priorSummary,
        IReadOnlyList<InquiryBlock> ledger)
    {
        if (recentTurns.Count == 0 && string.IsNullOrWhiteSpace(priorSummary) && ledger.Count == 0)
            return question;

        var summaryBlock = string.IsNullOrWhiteSpace(priorSummary) ? "" : $$"""
            ملخص لما سبق في هذه المحادثة (قبل التبادلات الأخيرة اللي جايه كاملة تحت):
            {{priorSummary}}


            """;

        var ledgerBlock = ledger.Count == 0 ? "" : $$"""
            سجل نتائج سابقة استخرجتها فعليًا في هذه المحادثة (بتاريخ كل واحدة — راجع تعليمات
            "سجل النتائج والحداثة" فوق):
            {{FormatLedger(ledger)}}


            """;

        var turnsBlock = recentTurns.Count == 0 ? "" : $$"""
            آخر التبادلات في هذه المحادثة:
            {{FormatTurns(recentTurns)}}


            """;

        return $$"""
            {{summaryBlock}}{{ledgerBlock}}{{turnsBlock}}سؤال المستخدم الجديد:
            {{question}}
            """;
    }

    private static string FormatLedger(IReadOnlyList<InquiryBlock> ledger) =>
        string.Join("\n", ledger.Select(b =>
            $"- [{b.ExtractedAt:yyyy-MM-dd}] {b.Text} — الجدول: {b.Table}؛ القيمة: " +
            JsonSerializer.Serialize(b.Data, ToolResultJsonOptions)));

    private static string FormatTurns(IReadOnlyList<ConversationTurn> turns) =>
        string.Join("\n", turns.Select(t => t.Role == ConversationRoles.User
            ? $"المستخدم: {t.Text}"
            : "أنت: " + string.Join(" | ", (t.Blocks ?? new List<InquiryBlock>())
                .Select(b => b.Masked
                    ? $"[محجوب — {b.MaskedReason}]"
                    : $"[{(b.Kind == InquiryBlockKinds.Data ? "بيانات المؤسسة" : "خارج البيانات")}] {b.Text}"))));

    /// <summary>Shared between BuildSystemPrompt and BuildInquirySystemPrompt — kept as its
    /// own small helper (not extracted from BuildSystemPrompt's inline text) so neither
    /// prompt's existing, tuned wording is touched by the other.</summary>
    private static string SourcesSummaryBullets(SourceContext context) => $"""
        المصادر المفعّلة حاليًا
        - أنظمة مفعّلة: {Bullets(context.EnabledSystems)}
        - أنظمة مقفولة (لا يحق للمستخدم الوصول لها): {Bullets(context.DisabledSystems)}
        - أنظمة مفعّلة لكن لسه غير مربوطة بقاعدة بيانات (مفيش داتا منها بعد): {Bullets(context.UnconnectedSystems)}
        - ملفات مستودع الملفات المفعّلة: {Bullets(context.EnabledFiles)}
        - ملفات مستودع الملفات المقفولة (لا يحق للمستخدم الوصول لها): {Bullets(context.DisabledFiles)}
        """;

    /// <summary>Matches SQL Server's "you referenced something that doesn't exist" errors —
    /// "Invalid object name"/"Invalid column name" — see ExecuteToolAsync's DbException
    /// handling below.</summary>
    private static readonly Regex InvalidNameErrorRegex = new(
        @"invalid (object|column) name",
        RegexOptions.IgnoreCase | RegexOptions.Compiled);

    /// <summary>Every table this request can actually see and use — known to this project (see
    /// <see cref="IsTableKnownToEntity"/>), not disabled, not restricted. The same gate
    /// list_files and <see cref="BuildValidTablesHintAsync"/> apply, extracted here so
    /// <see cref="Templates.TemplatePromptService"/> can reuse it to feed
    /// SchemaMatchingService's internal-table matching the exact same set a template build is
    /// actually allowed to query — never a table the request can't reach, even as a hint.</summary>
    public async Task<IReadOnlyList<Data.TableSchema>> GetVisibleTablesAsync(SourceContext context, CancellationToken ct)
    {
        var schema = await _db.GetSchemaAsync(context.EntityId, ct);
        return schema
            .Where(t => IsTableKnownToEntity(t.Table, context))
            .Where(t => !context.DashboardDataTables.ContainsKey(t.Table))
            .Where(t => !context.DisabledFileTables.ContainsKey(t.Table))
            .Where(t => !context.DisabledSystemTables.ContainsKey(t.Table))
            .Where(t => !context.RestrictedFileTables.ContainsKey(t.Table))
            .ToList();
    }

    /// <summary>The same valid-table list list_files itself returns (see that case above),
    /// reused as a hint appended to an "invalid object/column name" query_data error so the
    /// model can self-correct with the real table name in its very next turn. Returns null
    /// if there's nothing to list (nothing enabled, or nothing left after gating) — appending
    /// an empty hint would be worse than no hint at all.</summary>
    private async Task<string?> BuildValidTablesHintAsync(SourceContext context, CancellationToken ct)
    {
        var validTables = (await GetVisibleTablesAsync(context, ct)).Select(t => t.Table).ToList();
        return validTables.Count == 0 ? null : $"Valid tables are: {string.Join(", ", validTables)}.";
    }

    /// <summary>
    /// _db.GetSchemaAsync() reflects every table in the shared database's "dbo" schema
    /// — across every project/organization on this deployment, not just the current one — since
    /// the underlying SQL (DataStore.GetSchemaAsync) has no project filter at all. A table is
    /// only "known" here if it owns up to a file or system DescribeSourcesAsync actually found
    /// for THIS project (TableFiles/TableSystems are populated for every file/system it iterates,
    /// enabled or disabled — see that method). Without this positive check, every table
    /// belonging to every OTHER project on a shared SQL Server deployment would silently pass
    /// list_files' and BuildValidTablesHintAsync's purely negative "not explicitly disabled"
    /// filter (disabled-for-this-project is the only thing those dictionaries record), which
    /// both exposed those other projects' table/column names to this one and — on a deployment
    /// with enough projects — was large enough by itself to blow past the model's context
    /// window (observed live: a single list_files result over 100k tokens).
    /// Internal (not private): <see cref="Widgets.WidgetQueryService"/> applies the same
    /// project-ownership check to the table name the UI's structured widget wizard sends
    /// directly (see ResolveTableAsync/GetAvailableFieldsAsync there) — a table the client
    /// names explicitly, not one the LLM writes into generated SQL, but foreign to this
    /// project in exactly the same way.
    /// </summary>
    internal static bool IsTableKnownToEntity(string table, SourceContext context) =>
        context.TableFiles.ContainsKey(table) || context.TableSystems.ContainsKey(table);

    /// <summary>
    /// مراقب محيطي (AsyncLocal) لنداءات الأدوات داخل حلقة واحدة: يراه كل نداء لـ <see cref="ExecuteToolAsync"/> في نفس التدفق
    /// غير المتزامن أيًّا كان المزوّد، ويمكنه تسجيل النداء وتعديل النص المعاد للموديل (مثل إلحاق مفتاح نتيجة الاستعلام في «تصميم حر»).
    /// يُضبط حول <c>RunStagedAsync</c> ويُعاد إلى null في finally.
    /// </summary>
    public static readonly AsyncLocal<Func<string, JsonObject, string, bool, string>?> ToolObserver = new();

    public async Task<(string Result, bool IsError)> ExecuteToolAsync(
        string toolName, JsonObject input, SourceContext context, CancellationToken ct)
    {
        var (result, isError) = await ExecuteToolCoreAsync(toolName, input, context, ct);
        if (ToolObserver.Value is { } observe)
        {
            try { result = observe(toolName, input, result, isError); }
            catch (Exception ex) { _logger.LogWarning(ex, "فشل مراقب الأدوات لـ {Tool}", toolName); }
        }
        return (result, isError);
    }

    private async Task<(string Result, bool IsError)> ExecuteToolCoreAsync(
        string toolName, JsonObject input, SourceContext context, CancellationToken ct)
    {
        try
        {
            switch (toolName)
            {
                case "list_files":
                {
                    // Hides a table belonging to a switched-off repository file (and every
                    // table this project doesn't own at all) — see GetVisibleTablesAsync.
                    var visible = (await GetVisibleTablesAsync(context, ct))
                        .Select(t => new
                        {
                            table = t.Table,
                            file = context.TableFiles.TryGetValue(t.Table, out var fn) ? fn : null,
                            system = context.TableSystems.TryGetValue(t.Table, out var sys) ? sys : null,
                            columns = t.Columns,
                        });
                    // The repository's own catalogue: a PDF contributes no table, so without
                    // this the model has no way to know the file exists at all.
                    var files = await _repository.ListAsync(context.EntityId, ct);
                    var visibleFiles = files
                        .Where(f => context.EnabledFileIds.Contains(f.Id))
                        .Where(f => f.TableName is null || !context.RestrictedFileTables.ContainsKey(f.TableName))
                        .Select(f => new
                        {
                            name = f.DisplayName,
                            category = f.Category,
                            kind = f.Kind,
                            rows = f.Kind == "pdf" ? (int?)null : f.RowCount,
                            columns = f.Kind == "pdf" ? (int?)null : f.ColumnCount,
                            pages = f.Kind == "pdf" ? f.PageCount : (int?)null,
                            uploadedAt = f.UploadedAt.ToString("yyyy-MM-dd"),
                            queryableTable = f.TableName,
                        })
                        .ToList();

                    return (JsonSerializer.Serialize(new
                    {
                        tables = visible,
                        repositoryFiles = visibleFiles,
                        repositoryFileCount = visibleFiles.Count,
                        disabledFiles = context.DisabledFiles,
                        disabledSystems = context.DisabledSystems,
                    }, ToolResultJsonOptions), false);
                }
                case "query_data":
                {
                    var sql = input["sql"]?.GetValue<string>();
                    if (string.IsNullOrWhiteSpace(sql))
                        return ("Error: 'sql' input is required.", true);

                    var permissionError = CheckSourcePermission(sql, context, await _db.GetSchemaAsync(context.EntityId, ct));
                    if (permissionError is not null) return (permissionError, true);

                    return await ExecuteQueryAsync(sql, ct);
                }
                case "query_client_data":
                {
                    var integrationId = input["integrationId"]?.GetValue<string>();
                    var sql = input["sql"]?.GetValue<string>();
                    if (string.IsNullOrWhiteSpace(integrationId) || string.IsNullOrWhiteSpace(sql))
                        return ("Error: 'integrationId' and 'sql' inputs are required.", true);

                    // Never trust the model's own integrationId choice — it must be one this
                    // exact request actually offered (context.EnabledIntegrations), the same
                    // permission surface query_data's own CheckSourcePermission enforces for
                    // internal sources.
                    if (!context.EnabledIntegrations.Any(i => string.Equals(i.Id, integrationId, StringComparison.OrdinalIgnoreCase)))
                        return ("Error: unknown or disabled integrationId — use only one from the tool's own description.", true);

                    var integration = await _integrations.GetByIdAsync(integrationId, ct);
                    if (integration is null)
                        return ("Error: integration no longer exists.", true);

                    var (resultJson, error) = await _clientQuery.RunQueryAsync(integration, sql, ct);
                    return resultJson is not null ? (resultJson, false) : (error ?? "Error: query failed.", true);
                }
                case "forecast_data":
                {
                    var sql = input["sql"]?.GetValue<string>();
                    if (string.IsNullOrWhiteSpace(sql))
                        return ("Error: 'sql' input is required.", true);
                    if (input["periodsAhead"] is not JsonValue periodsNode || !periodsNode.TryGetValue<int>(out var periodsAhead))
                        return ("Error: 'periodsAhead' input is required and must be an integer.", true);
                    periodsAhead = Math.Clamp(periodsAhead, 1, 12);
                    int? seasonLength = input["seasonLength"] is JsonValue seasonNode && seasonNode.TryGetValue<int>(out var sl) ? sl : null;

                    var permissionError = CheckSourcePermission(sql, context, await _db.GetSchemaAsync(context.EntityId, ct));
                    if (permissionError is not null) return (permissionError, true);

                    return await ExecuteForecastAsync(sql, periodsAhead, seasonLength, ct);
                }
                case "search_documents":
                {
                    var query = input["query"]?.GetValue<string>() ?? string.Empty;
                    var folderHits = _documents.Enabled
                        ? _documents.Search(query).Select(h => new
                        {
                            file = h.SourceFile, category = (string?)null, score = h.Score, text = h.Text,
                        })
                        : Enumerable.Empty<object>().Select(_ => new
                        {
                            file = string.Empty, category = (string?)null, score = 0d, text = string.Empty,
                        });

                    var documents = await _repository.GetTextDocumentsAsync(context.EntityId, ct);
                    var repositoryHits = documents
                        .Where(d => context.EnabledFileIds.Contains(d.Id))
                        .Select(d => new
                        {
                            file = d.Name,
                            category = (string?)d.Category,
                            score = ScoreText(query, d.Text),
                            text = Excerpt(query, d.Text),
                        })
                        .Where(h => h.score > 0);

                    var hits = folderHits.Concat(repositoryHits)
                        .OrderByDescending(h => h.score).Take(5).ToList();
                    return (JsonSerializer.Serialize(hits, ToolResultJsonOptions), false);
                }
                default:
                    return ($"Error: unknown tool '{toolName}'.", true);
            }
        }
        catch (DbException ex)
        {
            // Feed SQL errors back so the model can correct its query.
            _logger.LogWarning(ex, "SQL error executing tool {Tool}", toolName);
            // query_data's most common failure mode in practice isn't a malformed query — it's
            // the model inventing a plausible-but-wrong table name (e.g. "dbo.opportunities")
            // instead of the exact, often long and GUID-suffixed one list_files actually gave it
            // (e.g. "dbo.repo_Opportunities_Tracker_V_3_0__1__976323"). A bare "Invalid object
            // name" leaves it to guess a replacement — appending the current valid table list
            // (the same one list_files itself returns) lets it self-correct with the real name
            // in the very next turn instead of guessing again or failing the whole response.
            if (toolName == "query_data" && InvalidNameErrorRegex.IsMatch(ex.Message))
            {
                var validTablesHint = await BuildValidTablesHintAsync(context, ct);
                if (validTablesHint is not null)
                    return ($"{_db.DialectName} error: {ex.Message} {validTablesHint}", true);
            }
            return ($"{_db.DialectName} error: {ex.Message}", true);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Error executing tool {Tool}", toolName);
            return ($"Error: {ex.Message}", true);
        }
    }

    private static HashSet<string> Terms(string text) =>
        Regex.Matches(text.ToLowerInvariant(), @"[\p{L}\p{Nd}]{2,}").Select(m => m.Value).ToHashSet();

    /// <summary>Share of the query's terms that appear in the document.</summary>
    private static double ScoreText(string query, string text)
    {
        var queryTerms = Terms(query);
        if (queryTerms.Count == 0) return 0;
        var textTerms = Terms(text);
        return (double)queryTerms.Count(textTerms.Contains) / queryTerms.Count;
    }

    /// <summary>A window of the document around the first matching term.</summary>
    private static string Excerpt(string query, string text, int window = 600)
    {
        var term = Terms(query).FirstOrDefault(t => text.Contains(t, StringComparison.OrdinalIgnoreCase));
        var index = term is null ? 0 : Math.Max(0, text.IndexOf(term, StringComparison.OrdinalIgnoreCase) - window / 4);
        return text.Substring(index, Math.Min(window, text.Length - index));
    }

    /// <summary>Runs a read-only SELECT through the exact same gate the model's own query_data
    /// tool call goes through (<see cref="CheckSourcePermission"/> then <see
    /// cref="ExecuteQueryAsync"/>) — for a caller outside the tool loop that still needs to run
    /// one real, scoped, read-only query. Used by AnalystVerification's C1 (audit_sql) and by
    /// AnalystController's reverify (re-running a stored ExecutedSql), so a stray/forged query
    /// can never reach a source it shouldn't, same as a model-issued one couldn't.</summary>
    public async Task<(string Result, bool IsError)> RunReadOnlyQueryAsync(string sql, SourceContext context, CancellationToken ct)
    {
        var permissionError = CheckSourcePermission(sql, context, await _db.GetSchemaAsync(context.EntityId, ct));
        return permissionError is not null ? (permissionError, true) : await ExecuteQueryAsync(sql, ct);
    }

    /// <summary>
    /// Null if the query is allowed; otherwise the Arabic refusal message to return to the
    /// model. Internal (not private) so <see cref="Widgets.WidgetQueryService"/> can apply the
    /// exact same table/category gate to a widget's stored SQL before re-executing it with a
    /// filter spliced in — the same permission surface as the LLM's own query_data tool.
    /// <paramref name="schema"/> is the full table list from <see
    /// cref="DataStore.GetSchemaAsync"/> (every table in the shared database, not
    /// just this project's — see <see cref="IsTableKnownToEntity"/>), needed for the last
    /// check below; callers already have it or can fetch it cheaply (a metadata-only scan).
    /// </summary>
    internal static string? CheckSourcePermission(
        string sql, SourceContext context, IReadOnlyList<Data.TableSchema> schema)
    {
        var blockedSystem = context.DisabledSystemTables
            .FirstOrDefault(kv => ReferencesTable(sql, kv.Key) || ReferencesTable(sql, kv.Key.Split('.').Last()));
        if (blockedSystem.Key is not null)
            return $"الاستعلام مرفوض: الجدول {blockedSystem.Key} تابع لـ\"{blockedSystem.Value}\" " +
                   "وهو غير مفعّل حاليًا. اطلب من المستخدم تفعيله من قائمة المصادر.";

        var blockedFile = context.DisabledFileTables
            .FirstOrDefault(kv => ReferencesTable(sql, kv.Key) || ReferencesTable(sql, kv.Key.Split('.').Last()));
        if (blockedFile.Key is not null)
            return $"الاستعلام مرفوض: الجدول {blockedFile.Key} تابع لملف \"{blockedFile.Value}\" " +
                   "وهو غير مفعّل حاليًا. اطلب من المستخدم تفعيله من قائمة المصادر.";

        var restrictedFile = context.RestrictedFileTables
            .FirstOrDefault(kv => ReferencesTable(sql, kv.Key) || ReferencesTable(sql, kv.Key.Split('.').Last()));
        if (restrictedFile.Key is not null)
            return $"الاستعلام مرفوض: الجدول {restrictedFile.Key} تابع لملف \"{restrictedFile.Value}\" " +
                   "وصلاحية استخدامه كمصدر بيانات غير ممنوحة لهذا المستخدم.";

        // The three checks above only catch a table THIS project's own dictionaries record as
        // disabled/restricted. A table belonging to a completely different project on a shared
        // SQL Server deployment is neither enabled nor disabled from this project's own point
        // of view — DescribeSourcesAsync never even saw it — so none of them match it, and
        // without this it would run unchecked. Same substring-match style as the checks above,
        // just over "every table this project has never heard of at all" instead of "a table
        // it knows about and has turned off".
        var foreignTable = schema.FirstOrDefault(t => !IsTableKnownToEntity(t.Table, context)
            && (ReferencesTable(sql, t.Table) || ReferencesTable(sql, t.Table.Split('.').Last())));
        if (foreignTable is not null)
            return $"الاستعلام مرفوض: الجدول {foreignTable.Table} غير معروف أو غير تابع لهذا المشروع.";

        return null;
    }

    /// <summary>True if <paramref name="sql"/> references <paramref name="tableName"/> as a
    /// whole identifier, not merely as a substring of a longer one — observed live: an orphaned
    /// stale table "dbo.business_opportunities" (no catalog row pointed to it any more, left
    /// behind by an old upload/delete) blocked every query against the real, currently-uploaded
    /// table "business_opportunities_2", because the plain .Contains check used here before
    /// found "business_opportunities" sitting right inside "business_opportunities_2" and
    /// treated that as a reference to the orphan. SQL identifier characters are letters, digits
    /// and underscore — exactly .NET regex \w — so requiring a non-\w boundary (or start/end of
    /// string) on both sides is what "whole identifier" means here. Still a plain substring
    /// heuristic, not a SQL parser — this only closes the one specific failure mode where one
    /// table's name happens to be a textual prefix of another's.</summary>
    private static bool ReferencesTable(string sql, string tableName) =>
        Regex.IsMatch(sql, $@"(?<!\w){Regex.Escape(tableName)}(?!\w)", RegexOptions.IgnoreCase);

    /// <summary>
    /// "تم فحص" — the real, human-readable sources actually touched while producing one
    /// Inquiries turn's answer, derived purely from the tool calls already recorded on the
    /// trace (see UsageTrace.ToolCalls) — never from text the model wrote, so it can't be
    /// fabricated. Scans every query_data/forecast_data call's own "sql" argument for a real
    /// table name, the same substring heuristic <see cref="CheckSourcePermission"/> already
    /// uses to decide which table a query touches, then resolves each to its display name (a
    /// system's name, or a file's own display name) via the same dictionaries
    /// DescribeSourcesAsync already built for this request.
    /// </summary>
    public static List<string> ExtractExaminedSources(IEnumerable<UsageToolCall> toolCalls, SourceContext context)
    {
        var allTables = context.TableSystems
            .Concat(context.TableFiles)
            .Concat(context.DisabledSystemTables)
            .Concat(context.DisabledFileTables)
            .GroupBy(kv => kv.Key, StringComparer.OrdinalIgnoreCase)
            .ToDictionary(g => g.Key, g => g.First().Value, StringComparer.OrdinalIgnoreCase);

        var examined = new List<string>();
        foreach (var call in toolCalls)
        {
            if (call.IsError || call.Tool is not ("query_data" or "forecast_data")) continue;
            string? sql;
            try { sql = JsonNode.Parse(call.Input)?["sql"]?.GetValue<string>(); }
            catch (JsonException) { continue; }
            if (string.IsNullOrWhiteSpace(sql)) continue;

            foreach (var (table, displayName) in allTables)
            {
                if (examined.Contains(displayName, StringComparer.OrdinalIgnoreCase)) continue;
                if (ReferencesTable(sql, table) || ReferencesTable(sql, table.Split('.').Last()))
                    examined.Add(displayName);
            }
        }
        return examined;
    }

    /// <summary>Convenience wrapper around <see cref="ExtractExaminedSources"/> — computes the
    /// examined-sources list once per response and stamps it onto every "data" block (turn-
    /// level info shared by every block that turn's answer produced), unioned with each
    /// block's own <see cref="InquiryBlock.Table"/> display name so a block's own primary
    /// source is never missing from its own chip row even if, for some reason, it didn't show
    /// up in the scanned SQL text.</summary>
    public static void ApplyExaminedSources(InquiryResponse response, UsageTrace trace, SourceContext context)
    {
        var examined = ExtractExaminedSources(trace.ToolCalls, context);
        foreach (var block in response.Blocks)
        {
            if (block.Kind != InquiryBlockKinds.Data) continue;
            var own = !string.IsNullOrWhiteSpace(block.Table) && context.TableFiles.TryGetValue(block.Table, out var fileName)
                ? fileName
                : !string.IsNullOrWhiteSpace(block.Table) && context.TableSystems.TryGetValue(block.Table, out var systemName)
                    ? systemName
                    : null;
            var list = own is not null && !examined.Contains(own, StringComparer.OrdinalIgnoreCase)
                ? examined.Append(own).ToList()
                : examined;
            block.Examined = list.Count > 0 ? list : null;
        }
    }

    private async Task<(string Result, bool IsError)> ExecuteQueryAsync(string sql, CancellationToken ct)
    {
        var validationError = ValidateReadOnlySql(sql);
        if (validationError is not null)
            return ($"Query rejected: {validationError}", true);

        await using var connection = await _db.OpenConnectionAsync(ct);
        var rows = new List<Dictionary<string, object?>>();

        await using var reader = await connection.ExecuteReaderAsync(
            new CommandDefinition(sql, commandTimeout: 30, cancellationToken: ct));
        while (rows.Count < MaxRowsReturned && await reader.ReadAsync(ct))
        {
            var row = new Dictionary<string, object?>();
            for (var i = 0; i < reader.FieldCount; i++)
                row[reader.GetName(i)] = reader.IsDBNull(i) ? null : reader.GetValue(i);
            rows.Add(row);
        }

        var warning = DetectQuotedIdentifierMistake(sql);

        // Trim rows from the end until the serialized result fits a sane per-call budget —
        // see MaxResultChars. A model that just hit this should narrow its own next query
        // (name the columns it actually needs instead of SELECT *, or aggregate with SUM/
        // COUNT/AVG/GROUP BY instead of pulling raw rows), so say so plainly rather than
        // silently handing back a truncated-but-unexplained sample.
        var fullRowCount = rows.Count;
        while (rows.Count > 1 &&
               JsonSerializer.Serialize(new { rowCount = rows.Count, rows }, ToolResultJsonOptions).Length > MaxResultChars)
            rows.RemoveAt(rows.Count - 1);
        if (rows.Count < fullRowCount)
            warning = (warning is null ? "" : warning + " ") +
                $"النتيجة قُصّت إلى {rows.Count} صف فقط من أصل {fullRowCount} لأن حجمها كان ضخمًا جدًا — " +
                "حدد الأعمدة المطلوبة فعليًا بدل SELECT *، أو استخدم SUM/COUNT/AVG/GROUP BY لتلخيص البيانات بدل سحبها خام.";

        if (warning is not null)
            return (JsonSerializer.Serialize(new { rowCount = rows.Count, rows, warning }, ToolResultJsonOptions), false);

        return (JsonSerializer.Serialize(new { rowCount = rows.Count, rows }, ToolResultJsonOptions), false);
    }

    /// <summary>
    /// See the GroupByTarget comment above: catches both directions of the single/double-quote
    /// mix-up around whatever name GROUP BY resolves to — GROUP BY 'x' itself, and/or a
    /// SELECT-list alias that still literal-quotes the same name GROUP BY already treats (or
    /// should treat) as the real column.
    /// </summary>
    private static string? DetectQuotedIdentifierMistake(string sql)
    {
        var groupBy = GroupByTarget.Match(sql);
        if (!groupBy.Success) return null;

        var selectAliasesLiteral = (string name) =>
            Regex.IsMatch(sql, $@"'{Regex.Escape(name)}'\s+AS\s+\w+", RegexOptions.IgnoreCase);

        if (groupBy.Groups[1].Success)
        {
            var literal = groupBy.Groups[1].Value;
            return selectAliasesLiteral(literal)
                ? $"Both the SELECT list and GROUP BY use '{literal}' in single quotes, which SQL " +
                    "treats as a fixed string literal — not a column reference — so every row shows " +
                    "the same label text and groups into one bucket. Use double quotes for the column " +
                    $"in both places: SELECT \"{literal}\" AS ..., GROUP BY \"{literal}\"."
                : $"GROUP BY '{literal}' uses single quotes, which SQL treats as a fixed string " +
                    "literal — not a column reference — so every row groups into the same single " +
                    $"bucket. If you meant to group by a column, use double quotes instead: GROUP BY \"{literal}\".";
        }

        var column = groupBy.Groups[2].Value;
        return selectAliasesLiteral(column)
            ? $"GROUP BY \"{column}\" correctly groups by the column, but the SELECT list aliases the " +
                $"fixed string '{column}' instead of the column's actual value — every row will show " +
                $"the literal text \"{column}\" as the label instead of the real grouped value. Use " +
                $"double quotes there too: SELECT \"{column}\" AS ..."
            : null;
    }

    /// <summary>
    /// Runs the model's two-column time-series query, then hands the value column to
    /// ForecastService for a real statistical forecast — see the forecast_data tool description
    /// in BuildTools() for the exact contract the model must follow.
    /// </summary>
    private async Task<(string Result, bool IsError)> ExecuteForecastAsync(
        string sql, int periodsAhead, int? seasonLength, CancellationToken ct)
    {
        var validationError = ValidateReadOnlySql(sql);
        if (validationError is not null)
            return ($"Query rejected: {validationError}", true);

        await using var connection = await _db.OpenConnectionAsync(ct);
        var labels = new List<string>();
        var values = new List<double>();

        await using var reader = await connection.ExecuteReaderAsync(
            new CommandDefinition(sql, commandTimeout: 30, cancellationToken: ct));
        if (reader.FieldCount < 2)
            return ("Error: the query must return exactly two columns — a period label, then a numeric value.", true);
        while (values.Count < MaxRowsReturned && await reader.ReadAsync(ct))
        {
            if (reader.IsDBNull(1)) continue; // skip a period with no value rather than failing the whole fit
            if (!TryToDouble(reader.GetValue(1), out var value)) continue;
            labels.Add(reader.IsDBNull(0) ? "" : reader.GetValue(0)?.ToString() ?? "");
            values.Add(value);
        }

        if (values.Count < 2)
            return ("Error: need at least 2 historical rows with a non-null numeric value to forecast.", true);

        ForecastOutcome outcome;
        try
        {
            outcome = ForecastService.Forecast(values, periodsAhead, seasonLength);
        }
        catch (InvalidOperationException ex)
        {
            return ($"Error: {ex.Message}", true);
        }

        return (JsonSerializer.Serialize(new
        {
            historical = new { labels, values },
            forecast = new
            {
                method = outcome.Method,
                r2 = outcome.RSquared,
                note = outcome.Note,
                values = outcome.Points.Select(p => Math.Round(p.Value, 2)).ToList(),
                lower = outcome.Points.Select(p => Math.Round(p.Lower, 2)).ToList(),
                upper = outcome.Points.Select(p => Math.Round(p.Upper, 2)).ToList(),
            },
        }, ToolResultJsonOptions), false);
    }

    private static bool TryToDouble(object raw, out double value)
    {
        switch (raw)
        {
            case double d: value = d; return true;
            case float f: value = f; return true;
            case decimal m: value = (double)m; return true;
            case int i: value = i; return true;
            case long l: value = l; return true;
            case short s: value = s; return true;
            default: return double.TryParse(raw?.ToString(), out value);
        }
    }

    /// <summary>
    /// Pulls the single JSON object out of a model's final-turn text — tolerates a markdown
    /// code fence or stray prose around it. Shared by every "parse the model's final answer"
    /// path (dashboard, Inquiries, and — internal, since Analyst.AnalystPrompts is a different
    /// namespace in this same assembly — the Entity Analyst's own result JSON); each caller
    /// does its own typed deserialization/validation after.
    /// </summary>
    internal static (string? Candidate, string? Error) ExtractJsonCandidate(string text)
    {
        if (string.IsNullOrWhiteSpace(text))
            return (null, "the response contained no text.");

        var candidate = text.Trim();
        var fence = Regex.Match(candidate, @"```(?:json)?\s*(\{.*\})\s*```", RegexOptions.Singleline);
        if (fence.Success)
            return (fence.Groups[1].Value, null);

        var start = candidate.IndexOf('{');
        var end = candidate.LastIndexOf('}');
        if (start < 0 || end <= start)
            return (null, "no JSON object found in the response.");
        return (candidate[start..(end + 1)], null);
    }

    /// <summary>
    /// Parses and validates the final dashboard JSON. Tolerates a markdown code fence
    /// or stray prose around the object, but the JSON itself must match the schema.
    /// </summary>
    public static (DashboardSpec? Dashboard, string? Error) TryParseDashboard(string text)
    {
        var (candidate, extractError) = ExtractJsonCandidate(text);
        if (candidate is null) return (null, extractError);

        DashboardSpec? spec;
        try
        {
            spec = JsonSerializer.Deserialize<DashboardSpec>(candidate);
        }
        catch (JsonException ex)
        {
            return (null, $"JSON deserialization failed: {ex.Message}");
        }

        if (spec is null)
            return (null, "JSON deserialized to null.");

        // Before validating: a malformed filter entry (missing field/table, an empty
        // "options" for a select type, ...) is dropped rather than failing the whole
        // response — see DashboardSpec.SanitizeFilters' doc comment.
        spec.SanitizeFilters();

        var validationErrors = spec.Validate();
        if (validationErrors.Count > 0)
            return (null, string.Join(" ", validationErrors));

        // A comparison-carrying widget legitimately omits "data" entirely (see
        // BuildSystemPrompt), which deserializes to a JsonElement with ValueKind Undefined —
        // Validate() above already allows that, but JsonSerializer.Serialize throws when
        // asked to write an Undefined element back out for the API response. Normalize it to
        // an empty array (the same value an explicit "data": [] would produce) so the
        // response can actually be serialized.
        foreach (var w in spec.Widgets)
            if (w.Data.ValueKind == JsonValueKind.Undefined) w.Data = EmptyArrayElement;

        return (spec, null);
    }

    /// <summary>
    /// Parses and validates an Inquiries-mode final answer JSON (see ConversationModels.cs and
    /// BuildInquirySystemPrompt) — same tolerant extraction as <see cref="TryParseDashboard"/>,
    /// just a smaller contract: a list of labeled blocks plus a rolling summary.
    /// </summary>
    public static (InquiryResponse? Inquiry, string? Error) TryParseInquiry(string text)
    {
        var (candidate, extractError) = ExtractJsonCandidate(text);
        if (candidate is null) return (null, extractError);

        InquiryResponse? spec;
        try
        {
            spec = JsonSerializer.Deserialize<InquiryResponse>(candidate);
        }
        catch (JsonException ex)
        {
            return (null, $"JSON deserialization failed: {ex.Message}");
        }

        if (spec is null)
            return (null, "JSON deserialized to null.");

        var validationErrors = spec.Validate();
        if (validationErrors.Count > 0)
            return (null, string.Join(" ", validationErrors));

        var now = DateTime.UtcNow;
        foreach (var block in spec.Blocks)
        {
            // Same Undefined-JsonElement serialization hazard as a dashboard widget's "data" —
            // see TryParseDashboard.
            if (block.Data.ValueKind == JsonValueKind.Undefined) block.Data = EmptyArrayElement;
            // The model is never asked for a timestamp — it has no reliable notion of "now",
            // and the point of ExtractedAt is when *we* actually ran the query, not when the
            // model happened to write the token.
            if (block.Kind == InquiryBlockKinds.Data) block.ExtractedAt = now;
        }

        // Dropped rather than failing the whole parse: a suggested chip is a minor nicety, not
        // worth a JSON-repair retry over. Anything not phrased as a question is exactly the
        // "statement/claim about the data" the spec forbids here, so it's filtered out instead
        // of shown — a stray non-question slipping through would read as the model asserting
        // something, not suggesting what to ask next.
        if (spec.FollowUps is { Count: > 0 })
        {
            spec.FollowUps = spec.FollowUps
                .Where(f => !string.IsNullOrWhiteSpace(f) && (f.TrimEnd().EndsWith('؟') || f.TrimEnd().EndsWith('?')))
                .Take(3)
                .ToList();
            if (spec.FollowUps.Count == 0) spec.FollowUps = null;
        }

        return (spec, null);
    }

    /// <summary>Returns an error message if the SQL is not a single read-only SELECT, else null.</summary>
    public static string? ValidateReadOnlySql(string sql)
    {
        // Strip comments so keywords can't hide in or behind them.
        var stripped = Regex.Replace(sql, @"--[^\n]*|/\*.*?\*/", " ", RegexOptions.Singleline).Trim();

        if (stripped.Length == 0)
            return "empty statement.";

        if (!Regex.IsMatch(stripped, @"^(SELECT|WITH)\b", RegexOptions.IgnoreCase))
            return "only SELECT statements (optionally starting with a WITH clause) are allowed.";

        // Reject multiple statements: a semicolon may only appear at the very end.
        var withoutTrailingSemicolons = stripped.TrimEnd(';', ' ', '\t', '\r', '\n');
        if (withoutTrailingSemicolons.Contains(';'))
            return "multiple statements are not allowed.";

        var forbidden = ForbiddenSqlKeywords.Match(stripped);
        if (forbidden.Success)
            return $"forbidden keyword '{forbidden.Value.ToUpperInvariant()}' — the query must be read-only.";

        return null;
    }
}
