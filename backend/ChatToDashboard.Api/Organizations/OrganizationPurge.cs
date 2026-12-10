using System.Text;
using ChatToDashboard.Api.Data;
using Dapper;
using Microsoft.Data.SqlClient;

namespace ChatToDashboard.Api.Organizations;

/// <summary>
/// حذف منظمة بالكامل: حساباتها وكياناتها وجداول بياناتها (مخططات <c>ent_&lt;id&gt;</c>) وكل ما أُنشئ فيها
/// (ملفات، لوحات، تصاميم، عروض، روابط منشورة، أنظمة خارجية، جداول بريد، سجل الاستهلاك…).
/// الخطة قائمة صريحة بجداول التطبيق (dbo فيه جداول ليست من التطبيق فلا يُعمَّم)، وكل شرط مربوط بعمود:
/// الجدول أو العمود غير الموجود في القاعدة يُتخطّى (المخازن تنشئ جداولها عند أول استخدام).
/// كل شيء في معاملة واحدة — إما تُحذف المنظمة كلها أو لا يتغيّر شيء. لا تراجع بعد النجاح.
/// <b>أي جدول جديد يحمل بيانات منظمة يُضاف إلى <see cref="Sets"/> أو <see cref="Deletes"/>.</b>
/// </summary>
public class OrganizationPurge
{
    /// <summary>شرط بديل (يُجمع بـ OR) يعتمد على وجود عمود بعينه في الجدول.</summary>
    internal sealed record Alt(string Column, string Predicate);

    /// <summary>مجموعة معرّفات تُجمع أولًا في جدول مؤقت (#name) لأن الصفوف الأب تُحذف قبل أن يُستغنى عنها.</summary>
    internal sealed record KeySet(string Name, string Table, string KeyColumn, Alt[] Alts);

    internal sealed record Delete(string Table, Alt[] Alts);

    private static Alt In(string column, string set) => new(column, $"[{column}] IN (SELECT Id FROM #{set})");
    private static Alt Org(string column = "OrganizationId") => new(column, $"[{column}] = @org");

    /// <summary>مجموعات المعرّفات بترتيب الاعتماد (كل مجموعة قد تعتمد على ما قبلها فقط).</summary>
    internal static readonly KeySet[] Sets =
    {
        new("e", "Entities", "Id", new[] { Org() }),
        new("u", "AppUsers", "Id", new[] { Org() }),
        new("f", "repo_Files", "Id", new[] { In("EntityId", "e"), In("CreatedByUserId", "u") }),
        new("h", "DashboardHistory", "Id", new[] { In("EntityId", "e"), In("UserId", "u"), In("OwnerId", "u") }),
        new("d", "FreeformDesigns", "Id", new[] { Org(), In("EntityId", "e"), In("CreatedByUserId", "u") }),
        new("k", "Decks", "Id", new[] { Org(), In("EntityId", "e"), In("CreatedByUserId", "u") }),
        new("p", "Presentations", "Id", new[] { Org(), In("CreatedByUserId", "u") }),
        new("sh", "SharedDashboard", "Id", new[] { Org(), In("CreatedByUserId", "u"), In("HistoryId", "h") }),
        new("s", "OrgSystems", "Id", new[] { Org() }),
        new("i", "ExternalIntegrations", "Id", new[] { In("EntityId", "e") }),
        new("ac", "AnalystConversations", "Id", new[] { In("EntityId", "e"), In("OwnerUserId", "u") }),
        new("ar", "AnalystResults", "Id", new[] { In("EntityId", "e"), In("ConversationId", "ac") }),
        new("cc", "ClaudeChats", "Id", new[] { In("UserId", "u") }),
        new("bt", "DeckBrandTemplates", "Id", new[] { In("EntityKey", "e") }),
        new("es", "EmailSnapshots", "Id", new[]
        {
            In("DesignId", "d"), In("CreatedByUserId", "u"),
            new Alt("DesignId", "[DesignId] IN (SELECT N'share:' + Id FROM #sh)"),
        }),
    };

    /// <summary>الحذف: الأبناء قبل الآباء، والحسابات والكيانات والمنظمة نفسها في الآخر.</summary>
    internal static readonly Delete[] Deletes =
    {
        // البريد
        new("EmailSnapshotImages", new[] { In("SnapshotId", "es") }),
        new("EmailSnapshots", new[] { In("Id", "es") }),
        new("EmailSchedules", new[] { Org(), In("OwnerUserId", "u") }),
        // التصاميم
        new("FreeformVersions", new[] { In("DesignId", "d") }),
        new("FreeformMessages", new[] { In("DesignId", "d") }),
        new("FreeformQueries", new[] { In("DesignId", "d") }),
        new("FreeformShares", new[] { In("DesignId", "d"), In("UserId", "u") }),
        new("FreeformRecords", new[] { In("DesignId", "d") }),
        new("FreeformFiles", new[] { In("DesignId", "d") }),
        new("FreeformAssets", new[] { In("EntityId", "e"), In("CreatedByUserId", "u") }),
        new("FreeformTemplates", new[] { In("EntityId", "e"), In("CreatedByUserId", "u") }),
        new("FreeformDesigns", new[] { In("Id", "d") }),
        // العروض والهوية
        new("PresentationData", new[] { In("PresentationId", "p") }),
        new("Presentations", new[] { In("Id", "p") }),
        new("Decks", new[] { In("Id", "k") }),
        new("DeckBrandTemplatePages", new[] { In("TemplateId", "bt") }),
        new("DeckBrandTemplates", new[] { In("EntityKey", "e") }),
        new("DeckBrandFonts", new[] { In("EntityKey", "e") }),
        new("DeckBrands", new[] { Org(), In("EntityKey", "e") }),
        new("BrandIdentities", new[] { Org(), In("EntityKey", "e") }),
        // اللوحات
        new("DashboardDataTables", new[] { Org(), In("EntityId", "e"), In("HistoryId", "h") }),
        new("DashboardDataSourceOptions", new[] { In("EntityId", "e") }),
        new("DashboardContractTables", new[] { Org(), In("EntityId", "e"), In("HistoryId", "h") }),
        new("SharedDashboard", new[] { In("Id", "sh") }),
        new("PublishedDashboards", new[] { In("EntityId", "e"), In("DashboardId", "h") }),
        new("DashboardRoles", new[] { In("DashboardId", "h"), In("UserId", "u") }),
        new("DashboardDataEntrants", new[] { In("HistoryId", "h"), In("UserId", "u") }),
        new("DashboardHistory", new[] { In("Id", "h") }),
        new("InquiryConversations", new[] { In("UserId", "u") }),
        // التكاملات
        new("IntegrationPublishLog", new[] { In("IntegrationId", "i"), In("LocalHistoryId", "h") }),
        new("PublishedDashboardSlots", new[] { In("IntegrationId", "i"), In("LocalHistoryId", "h") }),
        new("WidgetDataFilters", new[] { In("IntegrationId", "i"), In("LocalHistoryId", "h") }),
        new("ExternalIntegrations", new[] { In("Id", "i") }),
        // الأنظمة الخارجية
        new("OrgSystemEntities", new[] { In("SystemId", "s"), In("EntityId", "e") }),
        new("OrgSystemSyncState", new[] { In("SystemId", "s") }),
        new("OrgSystems", new[] { In("Id", "s") }),
        // المحلل والرسم ومحادثة Claude
        new("AnalystResultSources", new[] { In("ResultId", "ar") }),
        new("AnalystMessages", new[] { In("ConversationId", "ac") }),
        new("AnalystResults", new[] { In("Id", "ar") }),
        new("AnalystConversations", new[] { In("Id", "ac") }),
        new("GraphEdges", new[] { In("EntityId", "e") }),
        new("GraphNodes", new[] { In("EntityId", "e") }),
        new("ClaudeChatMessages", new[] { In("ChatId", "cc") }),
        new("ClaudeChats", new[] { In("Id", "cc") }),
        // الملفات والمعاني
        new("repo_FilePermissions", new[] { In("FileId", "f"), In("UserId", "u") }),
        new("repo_FileRelationships", new[] { In("FileId", "f"), In("RelatedFileId", "f") }),
        new("ColumnSemantics", new[] { In("EntityId", "e") }),
        new("repo_Files", new[] { In("Id", "f") }),
        // الحسابات والكيانات
        new("ApiTokens", new[] { In("UserId", "u") }),
        new("usage_Log", new[] { In("UserId", "u") }),
        new("UserCurrentEntity", new[] { In("UserId", "u"), In("EntityId", "e") }),
        new("EntityRoles", new[] { In("EntityId", "e"), In("UserId", "u") }),
        new("EntityTypes", new[] { Org() }),
        new("Entities", new[] { In("Id", "e") }),
        new("AppUsers", new[] { In("Id", "u") }),
        new("Organizations", new[] { new Alt("Id", "[Id] = @org") }),
    };

    /// <summary>شرط WHERE من البدائل التي أعمدتها موجودة فعلًا؛ null إن لم يوجد أي عمود (الجدول يُتخطّى).</summary>
    internal static string? Where(Alt[] alts, IReadOnlySet<string> columns)
    {
        var usable = alts.Where(a => columns.Contains(a.Column)).Select(a => a.Predicate).ToList();
        return usable.Count == 0 ? null : string.Join(" OR ", usable);
    }

    /// <summary>نص الدفعة كاملًا (مُختبَر نصيًا): الجداول المؤقتة ثم الحذف. <paramref name="schema"/> = أعمدة كل جدول موجود في dbo.</summary>
    internal static string BuildSql(IReadOnlyDictionary<string, IReadOnlySet<string>> schema)
    {
        var sb = new StringBuilder();
        foreach (var set in Sets)
        {
            sb.Append($"CREATE TABLE #{set.Name} (Id NVARCHAR(200) COLLATE DATABASE_DEFAULT NOT NULL);\n");
            if (!schema.TryGetValue(set.Table, out var cols) || !cols.Contains(set.KeyColumn)) continue;
            var where = Where(set.Alts, cols);
            if (where is null) continue;
            sb.Append($"INSERT INTO #{set.Name} (Id) SELECT DISTINCT CAST([{set.KeyColumn}] AS NVARCHAR(200)) FROM [dbo].[{set.Table}] WHERE [{set.KeyColumn}] IS NOT NULL AND ({where});\n");
        }
        foreach (var del in Deletes)
        {
            if (!schema.TryGetValue(del.Table, out var cols)) continue;
            var where = Where(del.Alts, cols);
            if (where is null) continue;
            sb.Append($"DELETE FROM [dbo].[{del.Table}] WHERE {where};\n");
        }
        return sb.ToString();
    }

    private readonly DataStore _db;
    private readonly ILogger<OrganizationPurge> _logger;

    public OrganizationPurge(DataStore db, ILogger<OrganizationPurge> logger)
    {
        _db = db;
        _logger = logger;
    }

    public sealed record PurgeResult(int Users, int Entities, int DataTables, int Rows);

    public async Task<PurgeResult> PurgeAsync(string organizationId, CancellationToken ct = default)
    {
        await using var connection = (SqlConnection)await _db.OpenConnectionAsync(ct);

        // أعمدة كل جداول dbo مرة واحدة — منها يُعرف أي جدول وأي شرط يصلح على هذه القاعدة
        var schema = (await connection.QueryAsync<(string Table, string Column)>(
                "SELECT t.name, c.name FROM sys.tables t JOIN sys.columns c ON c.object_id = t.object_id WHERE SCHEMA_NAME(t.schema_id) = 'dbo'"))
            .GroupBy(r => r.Table, StringComparer.OrdinalIgnoreCase)
            .ToDictionary(g => g.Key, g => (IReadOnlySet<string>)g.Select(r => r.Column).ToHashSet(StringComparer.OrdinalIgnoreCase), StringComparer.OrdinalIgnoreCase);

        var entityIds = schema.ContainsKey("Entities")
            ? (await connection.QueryAsync<string>("SELECT Id FROM [dbo].[Entities] WHERE OrganizationId = @org", new { org = organizationId })).ToList()
            : new List<string>();
        var users = schema.ContainsKey("AppUsers")
            ? await connection.ExecuteScalarAsync<int>("SELECT COUNT(*) FROM [dbo].[AppUsers] WHERE OrganizationId = @org", new { org = organizationId })
            : 0;

        await using var tx = (SqlTransaction)await connection.BeginTransactionAsync(ct);
        try
        {
            // جداول البيانات: كل ما في مخطط كل كيان (الحالي ent_ والقديم proj_ إن بقي) ثم المخطط نفسه
            var dataTables = 0;
            foreach (var id in entityIds.Where(DataStore.IsValidEntityId))
                foreach (var name in new[] { DataStore.EntitySchemaPrefix + id, DataStore.LegacyEntitySchemaPrefix + id })
                {
                    // طبقات العرض أولًا (بيانات اللوحات dd_…) لأنها تعتمد على جداولها وتمنع حذف المخطط.
                    var views = (await connection.QueryAsync<string>(
                        "SELECT v.name FROM sys.views v WHERE SCHEMA_NAME(v.schema_id) = @s", new { s = name }, tx)).ToList();
                    foreach (var v in views)
                        await connection.ExecuteAsync($"DROP VIEW [{name}].[{v.Replace("]", "]]")}]", transaction: tx, commandTimeout: 300);
                    var tables = (await connection.QueryAsync<string>(
                        "SELECT t.name FROM sys.tables t WHERE SCHEMA_NAME(t.schema_id) = @s", new { s = name }, tx)).ToList();
                    foreach (var t in tables)
                    {
                        await connection.ExecuteAsync($"DROP TABLE [{name}].[{t.Replace("]", "]]")}]", transaction: tx, commandTimeout: 300);
                        dataTables++;
                    }
                    await connection.ExecuteAsync(
                        $"IF SCHEMA_ID(@s) IS NOT NULL AND NOT EXISTS (SELECT 1 FROM sys.objects WHERE schema_id = SCHEMA_ID(@s)) EXEC('DROP SCHEMA [{name}]')",
                        new { s = name }, tx);
                }

            var rows = await connection.ExecuteAsync(BuildSql(schema), new { org = organizationId }, tx, commandTimeout: 600);
            await tx.CommitAsync(ct);
            _logger.LogWarning("Organization {OrganizationId} purged: {Users} user(s), {Entities} entity(ies), {Tables} data table(s).",
                organizationId, users, entityIds.Count, dataTables);
            return new PurgeResult(users, entityIds.Count, dataTables, rows);
        }
        catch
        {
            await tx.RollbackAsync(CancellationToken.None);
            throw;
        }
    }
}
