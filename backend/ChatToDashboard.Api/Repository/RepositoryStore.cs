using System.Data;
using System.Data.Common;
using System.Text.RegularExpressions;
using ChatToDashboard.Api.Data;
using ChatToDashboard.Api.Llm;
using Dapper;
using Microsoft.Data.SqlClient;

namespace ChatToDashboard.Api.Repository;

/// <summary>
/// Persists uploaded files in the database: metadata (display name, original filename,
/// description, category, counts, schema-change tracking) in a catalogue table, tabular
/// rows in their own queryable table so query_data can reach them, and PDF text alongside
/// the metadata so search_documents can. Per-file named-user permissions and declared
/// file-to-file relationships live in two small side tables, both keyed by file id.
/// </summary>
public class RepositoryStore
{
    private readonly DataStore _db;
    private readonly ITableNamingAssistant _tableNaming;
    private readonly Entities.EntityStore _entities;
    private readonly ILogger<RepositoryStore> _logger;

    public RepositoryStore(
        DataStore db, ITableNamingAssistant tableNaming, Entities.EntityStore projects, ILogger<RepositoryStore> logger)
    {
        _db = db;
        _tableNaming = tableNaming;
        _entities = projects;
        _logger = logger;
    }

    /// <summary>Dapper's default SqlCommand timeout (30s) is fine for the small metadata
    /// queries elsewhere in this class, but the two writes below also carry the file's raw
    /// bytes (FileContent, VARBINARY(MAX)/BLOB) — seen live timing out ("Execution Timeout
    /// Expired") on a real upload over a slower/shared SQL Server link, well after the actual
    /// table load had already finished. A larger, generous ceiling here costs nothing on a
    /// fast link and gives a slow one the room a single-row blob write can genuinely need.</summary>
    private const int FileWriteCommandTimeoutSeconds = 120;

    private string CatalogueTable => "[dbo].[repo_Files]";
    private string PermissionsTable => "[dbo].[repo_FilePermissions]";
    private string RelationshipsTable => "[dbo].[repo_FileRelationships]";
    private string HistoryTable => "[dbo].[DashboardHistory]";

    public async Task EnsureSchemaAsync(CancellationToken ct = default)
    {
        await using var connection = await _db.OpenConnectionAsync(ct);
        await _db.CreateContainerIfMissingAsync(connection, ct);

        var text = $"""
               IF OBJECT_ID('dbo.repo_Files') IS NULL
               CREATE TABLE {CatalogueTable} (
                 [Id] NVARCHAR(64) PRIMARY KEY, [DisplayName] NVARCHAR(400), [OriginalFileName] NVARCHAR(400),
                 [Description] NVARCHAR(1000), [Category] NVARCHAR(200), [Kind] NVARCHAR(20),
                 [RowCount] INT, [ColumnCount] INT, [PageCount] INT,
                 [UploadedAt] DATETIME2, [LastUpdatedAt] DATETIME2, [TableName] NVARCHAR(200),
                 [TextContent] NVARCHAR(MAX), [ColumnsJson] NVARCHAR(MAX), [SchemaChangedAt] DATETIME2,
                 [CreatedByUserId] NVARCHAR(200), [FileContent] VARBINARY(MAX))
               """;
        await using (var command = connection.CreateCommand())
        {
            command.CommandText = text;
            await command.ExecuteNonQueryAsync(ct);
        }

        // Migration for a catalogue created before the fields above existed — the
        // duplicate-column failure is just swallowed (same pattern as HistoryStore/ShareStore).
        // Pre-existing rows' "Name" column (the old,
        // single "uploaded filename" field) becomes the DisplayName fallback below, since
        // that's the only name they ever had. A pre-migration row's FileContent stays NULL —
        // its original bytes were never kept — so GET .../download 404s for it specifically
        // rather than the whole feature failing; re-uploading via "Update this file" fixes it.
        foreach (var (column, sqlServerType) in new[]
                 {
                     ("DisplayName", "NVARCHAR(400)"),
                     ("OriginalFileName", "NVARCHAR(400)"),
                     ("Description", "NVARCHAR(1000)"),
                     ("LastUpdatedAt", "DATETIME2"),
                     ("ColumnsJson", "NVARCHAR(MAX)"),
                     ("SchemaChangedAt", "DATETIME2"),
                     ("CreatedByUserId", "NVARCHAR(200)"),
                     ("FileContent", "VARBINARY(MAX)"),
                     ("EntityId", "NVARCHAR(64)"),
                     ("SourceUrl", "NVARCHAR(2000)"),
                     ("LastSyncedAt", "DATETIME2"),
                     ("SyncError", "NVARCHAR(1000)"),
                     ("SourceSheet", "NVARCHAR(200)"),
                     ("SourceSheetsJson", "NVARCHAR(MAX)"),
                 })
        {
            try
            {
                await using var alter = connection.CreateCommand();
                alter.CommandText = $"ALTER TABLE {CatalogueTable} ADD [{column}] {sqlServerType}";
                await alter.ExecuteNonQueryAsync(ct);
            }
            // Error 2705: "Column names in each table must be unique" — SQL Server's actual
            // wording for a duplicate ADD COLUMN never contains "already" (see UserStore's
            // identical migration loop for the full explanation).
            catch (SqlException ex) when (ex.Number == 2705)
            {
            }
        }
        // A pre-migration row has DisplayName/OriginalFileName NULL but its old "Name" value
        // is gone (the column was never renamed, just superseded) — nothing to backfill from
        // here since ListAsync's COALESCE already falls back sensibly on read.

        var permText = $"""
               IF OBJECT_ID('dbo.repo_FilePermissions') IS NULL
               CREATE TABLE {PermissionsTable} (
                 [FileId] NVARCHAR(64), [UserId] NVARCHAR(200), PRIMARY KEY ([FileId], [UserId]))
               """;
        await using (var command = connection.CreateCommand()) { command.CommandText = permText; await command.ExecuteNonQueryAsync(ct); }

        var relText = $"""
               IF OBJECT_ID('dbo.repo_FileRelationships') IS NULL
               CREATE TABLE {RelationshipsTable} (
                 [Id] NVARCHAR(64) PRIMARY KEY, [FileId] NVARCHAR(64), [RelatedFileId] NVARCHAR(64),
                 [SharedColumn] NVARCHAR(200))
               """;
        await using (var command = connection.CreateCommand()) { command.CommandText = relText; await command.ExecuteNonQueryAsync(ct); }
    }

    private const string SelectColumns =
        "Id, EntityId, COALESCE(DisplayName, OriginalFileName, '') AS DisplayName, " +
        "COALESCE(OriginalFileName, '') AS OriginalFileName, COALESCE(Description, '') AS Description, " +
        // RowCount bracketed: SQL Server's parser rejects it bare here ("Incorrect syntax
        // near the keyword 'RowCount'") even though it isn't formally reserved.
        "Category, Kind, [RowCount], ColumnCount, PageCount, UploadedAt, " +
        "COALESCE(LastUpdatedAt, UploadedAt) AS LastUpdatedAt, TableName, SchemaChangedAt, " +
        "COALESCE(CreatedByUserId, '') AS CreatedByUserId, SourceUrl, LastSyncedAt, SyncError, SourceSheet, SourceSheetsJson";

    /// <summary>Attaches every file that predates project scoping (EntityId still NULL) to
    /// the organization's default project — called once from Program.cs's startup, the same
    /// "give pre-existing rows the one project everything used to belong to implicitly"
    /// backfill UserStore.BackfillMissingOrganizationAsync already does for OrganizationId.</summary>
    public async Task BackfillMissingEntityAsync(string entityId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        await connection.ExecuteAsync(
            $"UPDATE {CatalogueTable} SET EntityId = @entityId WHERE EntityId IS NULL OR EntityId = ''",
            new { entityId });
    }

    /// <summary>One-time move of each project's existing uploaded-file tables out of the shared
    /// schema and into that project's own (see DataStore.EntitySchema) — called once from
    /// Program.cs's startup, after BackfillMissingEntityAsync above has already given every
    /// pre-existing file a EntityId.
    /// Uses ALTER SCHEMA ... TRANSFER — a metadata-only move with no data copy — so it's fast
    /// and safe to run even with real data already in place; no need for the "rebuild table,
    /// copy rows, drop old" pattern UserStore.RelaxUsernameUniquenessAsync uses for a change
    /// SQL Server has no simpler primitive for. Idempotent by construction — re-checks
    /// OBJECT_ID rather than any local "did I run before" flag, so it's safe to call on every
    /// startup; a single row's failure is logged and skipped rather than aborting the rest, the
    /// same best-effort posture as every other migration in this codebase.</summary>
    public async Task MigrateExistingTablesToEntitySchemasAsync(CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        var sharedSchema = _db.EntitySchema(null);
        var rows = await connection.QueryAsync<(string Id, string TableName, string EntityId)>(
            $"SELECT Id, TableName, EntityId FROM {CatalogueTable} " +
            "WHERE TableName IS NOT NULL AND TableName <> '' AND EntityId IS NOT NULL AND EntityId <> ''");

        foreach (var row in rows)
        {
            var targetSchema = _db.EntitySchema(row.EntityId);
            if (string.Equals(targetSchema, sharedSchema, StringComparison.Ordinal))
                continue; // blank/malformed project id — DataStore.EntitySchema already fell back to shared

            var bareName = _db.BareTableName(row.TableName);
            try
            {
                var project = await _entities.FindByIdAsync(row.EntityId, ct);
                await _db.CreateEntitySchemaIfMissingAsync(connection, row.EntityId, project?.Name, ct);

                await using var check = connection.CreateCommand();
                check.CommandText = "SELECT OBJECT_ID(@target)";
                check.Parameters.Add(new SqlParameter("@target", $"{targetSchema}.{bareName}"));
                var alreadyMoved = (await check.ExecuteScalarAsync(ct)) is not (null or DBNull);
                if (alreadyMoved) continue; // migrated on a previous startup already

                await using var transfer = connection.CreateCommand();
                transfer.CommandText =
                    $"IF OBJECT_ID('{sharedSchema}.{bareName.Replace("'", "''")}') IS NOT NULL " +
                    $"ALTER SCHEMA [{targetSchema}] TRANSFER [{sharedSchema}].[{bareName.Replace("]", "]]")}]";
                await transfer.ExecuteNonQueryAsync(ct);
            }
            catch (Exception ex)
            {
                _logger.LogWarning(ex,
                    "Could not migrate table {Table} (file {Id}) from {Shared} to project schema {Schema} — left in place.",
                    bareName, row.Id, sharedSchema, targetSchema);
            }
        }
    }

    /// <summary>
    /// Every file belonging to <paramref name="entityId"/> — the project isolation boundary
    /// files sit behind (see RepositoryFile.EntityId). Passing null returns every file
    /// regardless of project; only Program.cs's startup backfill and the one-time migration
    /// path should ever do that — every normal caller resolves a real project id first (see
    /// EntityStore.ResolveCurrentEntityIdAsync) so a brand new organization/project never
    /// sees another project's files, which is exactly the leak this parameter closes.
    /// </summary>
    public Task<IReadOnlyList<RepositoryFile>> ListAsync(string? entityId, CancellationToken ct = default) =>
        ListAsync(entityId, includeUsage: false, ct);

    /// <summary>
    /// مع <paramref name="includeUsage"/> يُحسب لكل ملف عدد اللوحات التي تذكر جدوله وآخر استخدام — مسح LIKE على كل
    /// اللوحات يكلّف قرابة ثانية لكل نداء، فلا تطلبه إلا صفحة «البيانات» التي تعرضه؛ وصف المصادر (مع كل عنصر يُنفَّذ
    /// ولكل لوحة في «السجل») لا يحتاجه.
    /// </summary>
    public async Task<IReadOnlyList<RepositoryFile>> ListAsync(string? entityId, bool includeUsage, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        var where = entityId is null ? "" : " WHERE EntityId = @entityId";
        var files = (await connection.QueryAsync<RepositoryFile>($"SELECT {SelectColumns} FROM {CatalogueTable}{where}", new { entityId }))
            .OrderByDescending(r => r.UploadedAt).ToList();
        if (files.Count == 0) return files;

        var permRows = await connection.QueryAsync<(string FileId, string UserId)>($"SELECT FileId, UserId FROM {PermissionsTable}");
        var permsByFile = permRows.GroupBy(p => p.FileId).ToDictionary(g => g.Key, g => g.Select(p => p.UserId).ToList());

        var relRows = (await connection.QueryAsync(
            $"SELECT r.Id, r.FileId, r.RelatedFileId, r.SharedColumn, f.DisplayName AS RelatedFileName " +
            $"FROM {RelationshipsTable} r LEFT JOIN {CatalogueTable} f ON f.Id = r.RelatedFileId")).ToList();
        var relsByFile = relRows.GroupBy(r => (string)r.FileId).ToDictionary(
            g => g.Key,
            g => g.Select(r => new FileRelationship
            {
                Id = r.Id, RelatedFileId = r.RelatedFileId,
                RelatedFileName = r.RelatedFileName ?? "", SharedColumn = r.SharedColumn ?? "",
            }).ToList());

        // Usage: how many Draft (History) dashboards currently reference this file's table —
        // a simple, deterministic proxy (no separate tracking table to keep in sync) since
        // every widget that queries a table already names it literally in its stored SQL/
        // structured query, both serialized into WidgetsJson.
        var usageCounts = new Dictionary<string, int>(StringComparer.OrdinalIgnoreCase);
        var lastUsedAt = new Dictionary<string, DateTime>(StringComparer.OrdinalIgnoreCase);
        if (includeUsage) try
        {
            // قراءة نص اللوحات مرة واحدة (بلا تخزين الكل في الذاكرة) ثم بحث نصي لكل ملف، بدل LIKE على كل اللوحات لكل ملف
            // داخل SQL — كان المسح يتكرر بعدد الملفات على حقل نصي كبير بمقارنة الترتيب العربي (7 ثوانٍ لـ51 ملفًا و60 لوحة).
            // الحكم نفسه: اسم الجدول المجرد يظهر في نص عناصر اللوحة، بلا حساسية لحالة الأحرف. لوحات الكيان نفسه فقط (جداول
            // كل كيان في مخططه)، ومعها لوحات قديمة بلا كيان.
            var needles = files.Where(f => !string.IsNullOrWhiteSpace(f.TableName))
                .Select(f => (f.Id, Name: _db.BareTableName(f.TableName!))).Where(n => n.Name.Length > 0).ToList();
            var historyWhere = entityId is null ? "" : " WHERE EntityId = @entityId OR EntityId IS NULL";
            var rows = await connection.QueryAsync<(string Json, DateTime CreatedAt)>(new CommandDefinition(
                $"SELECT WidgetsJson, CreatedAt FROM {HistoryTable}{historyWhere}", new { entityId },
                flags: CommandFlags.None, cancellationToken: ct));
            foreach (var (json, created) in rows)
            {
                if (string.IsNullOrEmpty(json)) continue;
                foreach (var (id, name) in needles)
                {
                    if (json.IndexOf(name, StringComparison.OrdinalIgnoreCase) < 0) continue;
                    usageCounts[id] = usageCounts.GetValueOrDefault(id) + 1;
                    if (!lastUsedAt.TryGetValue(id, out var last) || created > last) lastUsedAt[id] = created;
                }
            }
        }
        catch (DbException)
        {
            // The History table may not exist yet on a brand-new install — usage just
            // reads as 0 rather than failing the whole file list.
        }

        foreach (var f in files)
        {
            f.PermittedUserIds = permsByFile.TryGetValue(f.Id, out var ids) ? ids : new List<string>();
            f.Relationships = relsByFile.TryGetValue(f.Id, out var rels) ? rels : new List<FileRelationship>();
            f.UsageCount = usageCounts.TryGetValue(f.Id, out var c) ? c : 0;
            f.LastUsedAt = lastUsedAt.TryGetValue(f.Id, out var lu) ? lu : null;
        }
        return files;
    }

    public async Task<IReadOnlyList<string>> ListCategoriesAsync(string? entityId, CancellationToken ct = default)
    {
        var files = await ListAsync(entityId, ct);
        return files.Select(f => f.Category).Where(c => !string.IsNullOrWhiteSpace(c))
            .Distinct(StringComparer.OrdinalIgnoreCase).OrderBy(c => c).ToList();
    }

    /// <summary>"Upload new file": creates a brand new file identity.</summary>
    public async Task<RepositoryFile> SaveAsync(
        ParsedUpload parsed, string displayName, string description, string category,
        string createdByUserId, string? entityId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        var id = Guid.NewGuid().ToString("N");
        var now = DateTime.UtcNow;
        var record = new RepositoryFile
        {
            Id = id,
            EntityId = entityId,
            DisplayName = string.IsNullOrWhiteSpace(displayName) ? parsed.FileName : displayName.Trim(),
            OriginalFileName = parsed.FileName,
            Description = description?.Trim() ?? "",
            Category = string.IsNullOrWhiteSpace(category) ? "عام" : category.Trim(),
            Kind = parsed.Kind,
            RowCount = parsed.Table?.Rows.Count ?? 0,
            ColumnCount = parsed.Table?.Columns.Count ?? 0,
            PageCount = parsed.PageCount,
            UploadedAt = now,
            LastUpdatedAt = now,
            CreatedByUserId = createdByUserId,
        };

        // Resolved before opening the connection below — ResolveBareTableNameAsync makes its
        // own independent, potentially slow LLM call (ITableNamingAssistant) plus its own
        // separate GetSchemaAsync connection for the collision check, neither of which touch
        // `connection`. Holding it open and idle across that call was a real bug (seen live,
        // reported as "Execution Timeout Expired" on save): a pooled connection to a remote/
        // shared SQL Server can be reset by an idle network hop while it sits unused, and the
        // next command run on it then fails as if IT had timed out, even though the actual
        // DROP/CREATE/bulk-copy work is fast. Resolving the name first and opening fresh right
        // before it's used means the connection is never open longer than the DB work itself.
        var table = parsed.Table;
        var columnsJson = "[]";
        string? bareName = null;
        if (table is not null && table.Columns.Count > 0)
        {
            var columnNames = table.Columns.Cast<DataColumn>().Select(c => c.ColumnName).ToList();
            bareName = await ResolveBareTableNameAsync(record.DisplayName, record.Description, columnNames, parsed.FileName, id, entityId, ct);
            record.TableName = _db.DisplayTable(entityId, bareName);
            columnsJson = System.Text.Json.JsonSerializer.Serialize(columnNames);
        }

        await using var connection = await _db.OpenConnectionAsync(ct);

        if (table is not null && bareName is not null)
        {
            var project = entityId is null ? null : await _entities.FindByIdAsync(entityId, ct);
            await _db.CreateEntitySchemaIfMissingAsync(connection, entityId, project?.Name, ct);
            await _db.RecreateAndLoadAsync(connection, entityId, bareName, table, ct);
        }

        try
        {
            await connection.ExecuteAsync(new CommandDefinition(
                $"INSERT INTO {CatalogueTable} (Id, EntityId, DisplayName, OriginalFileName, Description, Category, Kind, " +
                "[RowCount], ColumnCount, PageCount, UploadedAt, LastUpdatedAt, TableName, TextContent, ColumnsJson, CreatedByUserId, FileContent) " +
                "VALUES (@Id, @EntityId, @DisplayName, @OriginalFileName, @Description, @Category, @Kind, " +
                "@RowCount, @ColumnCount, @PageCount, @UploadedAt, @LastUpdatedAt, @TableName, @TextContent, @ColumnsJson, @CreatedByUserId, @FileContent)",
                new
                {
                    record.Id, record.EntityId, record.DisplayName, record.OriginalFileName, record.Description, record.Category,
                    record.Kind, record.RowCount, record.ColumnCount, record.PageCount, record.UploadedAt,
                    record.LastUpdatedAt, record.TableName, TextContent = parsed.Text, ColumnsJson = columnsJson,
                    record.CreatedByUserId, FileContent = parsed.Content,
                },
                commandTimeout: FileWriteCommandTimeoutSeconds, cancellationToken: ct));
        }
        catch (Exception ex) when (bareName is not null)
        {
            // جدول البيانات أُنشئ وحُمِّل أعلاه ثم فشل تسجيل الملف في الفهرس (مهلة SQL Server مثلًا تحت ضغط
            // الذاكرة): بلا هذا التنظيف يبقى الجدول يتيمًا، وكل محاولة رفع تالية تأخذ اسمًا جديدًا (opportunities_2…).
            _logger.LogWarning(ex, "Catalogue insert for {File} failed after its data table was loaded — dropping {Table}", record.DisplayName, record.TableName);
            try { await _db.DropTableAsync(connection, entityId, bareName, CancellationToken.None); }
            catch (Exception dropEx) { _logger.LogWarning(dropEx, "Could not drop the orphan table {Table}", record.TableName); }
            throw;
        }

        _logger.LogInformation("Saved {File} to repository under category {Category}", record.DisplayName, record.Category);
        return record;
    }

    /// <summary>
    /// New-file table naming only (see SaveAsync) — "update this file" always reuses the
    /// existing TableName untouched (UpdateDataAsync below), since table identity must stay
    /// stable across updates. Tries ITableNamingAssistant for a short, clean identifier first
    /// (e.g. "opportunities" instead of "repo_Opportunities_Tracker_V_3_0__1__976323") — the
    /// long filename-derived kind of name is exactly what the model tends to mentally
    /// "simplify" when writing SQL later, which is how it ends up querying a table that
    /// doesn't exist (see AnalyticsTools' "Invalid object name" error-hint fix, the other half
    /// of this same problem). Falls back to the original filename-sanitized name — unchanged
    /// from before this method existed — whenever the suggestion is missing, unusable, or the
    /// call fails for any reason; ITableNamingAssistant itself never throws, but nothing here
    /// depends on that promise holding.
    /// </summary>
    private async Task<string> ResolveBareTableNameAsync(
        string displayName, string description, IReadOnlyList<string> columnNames,
        string fileName, string id, string? entityId, CancellationToken ct)
    {
        var fallback = $"repo_{TabularFileParser.SanitizeTableName(Path.GetFileNameWithoutExtension(fileName))}_{id[..6]}";

        string? suggestion;
        try
        {
            suggestion = await _tableNaming.SuggestTableNameAsync(displayName, description, columnNames, null, ct);
        }
        catch
        {
            suggestion = null;
        }
        var sanitized = SanitizeSuggestedTableName(suggestion);
        if (sanitized is null) return fallback;

        // Only the AI-suggested short name needs a collision check — the fallback above is
        // already effectively unique on its own (filename plus 6 hex chars of the file's own
        // new GUID), which a short generic name like "sales_orders" very much is not. Scoped to
        // this project's own schema (plus the shared one) — a short name like "sales" no longer
        // collides with an unrelated project's table of the same name.
        var existing = (await _db.GetSchemaAsync(entityId, ct))
            .Select(t => _db.BareTableName(t.Table))
            .ToHashSet(StringComparer.OrdinalIgnoreCase);
        if (!existing.Contains(sanitized)) return sanitized;

        for (var suffix = 2; ; suffix++)
        {
            var candidate = $"{sanitized}_{suffix}";
            if (!existing.Contains(candidate)) return candidate;
        }
    }

    /// <summary>Never trusts a model reply as already a safe SQL identifier: takes only its
    /// first line, strips anything outside lowercase ASCII letters/digits/underscores, and
    /// enforces the same "doesn't start with a digit" rule and a 30-character cap the way
    /// TabularFileParser.SanitizeTableName enforces its own (much looser, 100-character) rule
    /// for the filename-derived fallback. Returns null for anything that sanitizes down to
    /// nothing usable, telling the caller to fall back instead of using a mangled name.</summary>
    private static string? SanitizeSuggestedTableName(string? suggestion)
    {
        if (string.IsNullOrWhiteSpace(suggestion)) return null;
        var firstLine = suggestion.Split('\n', 2)[0].Trim().ToLowerInvariant();
        var cleaned = Regex.Replace(firstLine, @"[^a-z0-9_]", "_");
        cleaned = Regex.Replace(cleaned, @"_{2,}", "_").Trim('_');
        if (cleaned.Length == 0) return null;
        if (char.IsDigit(cleaned[0])) cleaned = "t_" + cleaned;
        const int MaxLength = 30;
        if (cleaned.Length > MaxLength) cleaned = cleaned[..MaxLength].TrimEnd('_');
        return cleaned.Length == 0 ? null : cleaned;
    }

    /// <summary>
    /// "Update this file": replaces the data behind an existing identity. Display name,
    /// category, relationships and permissions are untouched — only the data,
    /// OriginalFileName and LastUpdatedAt change, and TableName never changes, which is
    /// what keeps every dashboard already built against this file working. If the new
    /// column set differs from the old one, stamps SchemaChangedAt so a dashboard saved
    /// before this moment can be flagged as possibly depending on a column that's gone.
    /// </summary>
    public async Task<RepositoryFile?> UpdateDataAsync(string id, ParsedUpload parsed, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);

        var row = await connection.QuerySingleOrDefaultAsync(
            $"SELECT TableName, ColumnsJson, EntityId FROM {CatalogueTable} WHERE Id = @id", new { id });
        if (row is null) return null; // no file with this id at all
        string existingTableName = (string?)row.TableName ?? "";
        string existingColumnsJson = (string?)row.ColumnsJson ?? "[]";
        string? entityId = (string?)row.EntityId;

        var now = DateTime.UtcNow;
        string? newColumnsJson = null;
        DateTime? schemaChangedAt = null;

        if (parsed.Table is { } table && table.Columns.Count > 0 && !string.IsNullOrWhiteSpace(existingTableName))
        {
            var bareName = _db.BareTableName(existingTableName);
            var project = entityId is null ? null : await _entities.FindByIdAsync(entityId, ct);
            await _db.CreateEntitySchemaIfMissingAsync(connection, entityId, project?.Name, ct);
            await _db.RecreateAndLoadAsync(connection, entityId, bareName, table, ct);

            var newColumns = table.Columns.Cast<DataColumn>().Select(c => c.ColumnName).ToList();
            newColumnsJson = System.Text.Json.JsonSerializer.Serialize(newColumns);
            var oldColumns = System.Text.Json.JsonSerializer.Deserialize<List<string>>(existingColumnsJson) ?? new();
            if (!newColumns.OrderBy(x => x, StringComparer.OrdinalIgnoreCase)
                    .SequenceEqual(oldColumns.OrderBy(x => x, StringComparer.OrdinalIgnoreCase), StringComparer.OrdinalIgnoreCase))
                schemaChangedAt = now;
        }

        var updated = await connection.ExecuteAsync(new CommandDefinition(
            $"UPDATE {CatalogueTable} SET OriginalFileName = @OriginalFileName, [RowCount] = @RowCount, " +
            "ColumnCount = @ColumnCount, PageCount = @PageCount, LastUpdatedAt = @LastUpdatedAt, " +
            "TextContent = @TextContent, FileContent = @FileContent" +
            (newColumnsJson is not null ? ", ColumnsJson = @ColumnsJson" : "") +
            (schemaChangedAt is not null ? ", SchemaChangedAt = @SchemaChangedAt" : "") +
            " WHERE Id = @Id",
            new
            {
                Id = id, OriginalFileName = parsed.FileName, RowCount = parsed.Table?.Rows.Count ?? 0,
                ColumnCount = parsed.Table?.Columns.Count ?? 0, PageCount = parsed.PageCount,
                LastUpdatedAt = now, TextContent = parsed.Text, FileContent = parsed.Content,
                ColumnsJson = newColumnsJson, SchemaChangedAt = schemaChangedAt,
            },
            commandTimeout: FileWriteCommandTimeoutSeconds, cancellationToken: ct));
        if (updated == 0) return null;

        _logger.LogInformation("Updated data for repository file {Id}{Schema}", id,
            schemaChangedAt is not null ? " (schema changed)" : "");
        var file = (await ListAsync(null, ct)).FirstOrDefault(f => f.Id == id);
        // «بيانات اللوحة»: اللوحات التي لها نسخة من هذا الجدول تُحدَّث إن اختار صاحب المصدر ذلك (يُضبط في Program.cs).
        if (file is not null && newColumnsJson is not null && DataUpdated is { } hook)
        {
            try { await hook(file, ct); } catch (Exception ex) { _logger.LogWarning(ex, "DataUpdated hook failed for file {Id}", id); }
        }
        return file;
    }

    /// <summary>يُنادى بعد كل استبدال ناجح لبيانات جدول ملف (أيًّا كان الطريق).</summary>
    public Func<RepositoryFile, CancellationToken, Task>? DataUpdated { get; set; }

    /// <summary>Edits display name/description/category without touching the data.</summary>
    public async Task<bool> UpdateMetaAsync(string id, string displayName, string description, string category, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        var affected = await connection.ExecuteAsync(
            $"UPDATE {CatalogueTable} SET DisplayName = @displayName, Description = @description, Category = @category WHERE Id = @id",
            new { id, displayName = displayName.Trim(), description = description?.Trim() ?? "", category = string.IsNullOrWhiteSpace(category) ? "عام" : category.Trim() });
        return affected > 0;
    }

    /// <summary>The raw bytes exactly as uploaded, for GET .../download — null if this file
    /// predates FileContent (re-upload via "Update this file" to backfill), or the id
    /// doesn't exist at all; the caller can't tell the two apart from this alone, so it
    /// checks existence itself first (see RepositoryController.Download).</summary>
    public async Task<(byte[] Content, string OriginalFileName)?> GetFileContentAsync(string id, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        var row = await connection.QuerySingleOrDefaultAsync(
            $"SELECT FileContent, COALESCE(OriginalFileName, '') AS OriginalFileName FROM {CatalogueTable} WHERE Id = @id",
            new { id });
        if (row is null) return null;
        byte[]? content = row.FileContent;
        return content is null ? null : (content, (string)row.OriginalFileName);
    }

    /// <summary>Just the creator id — for an authorization check (Owner-or-Admin) that
    /// doesn't need the full joined ListAsync row. COALESCEd to "" (matching SelectColumns
    /// above) rather than a raw SELECT: a file uploaded before creator-tracking existed has
    /// CreatedByUserId = NULL in the database, and ExecuteScalarAsync returns C# null both
    /// for "row has a NULL value" and "no row matched at all" — without the COALESCE those
    /// two cases were indistinguishable, so callers (GetPermissions/SetPermissions) treated
    /// a perfectly real, listed file as 404 "not found" the moment anyone tried to manage its
    /// permissions, with no such file actually missing.</summary>
    public async Task<string?> GetCreatedByUserIdAsync(string fileId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        return await connection.ExecuteScalarAsync<string?>(
            $"SELECT COALESCE(CreatedByUserId, '') FROM {CatalogueTable} WHERE Id = @fileId", new { fileId });
    }

    /// <summary>The project a file belongs to, or null if the file itself doesn't exist —
    /// RepositoryController's by-id endpoints (download, update, permissions, relationships,
    /// delete) call this to 404 a file that exists but belongs to a different project, the
    /// same "don't even confirm it exists" treatment UsersController gives a cross-organization
    /// user id.</summary>
    /// <summary>أعمدة الجدول كما سُجّلت عند آخر رفع/مزامنة — للمقارنة بعد المزامنة وإبلاغ المستخدم بما تغيّر.</summary>
    public async Task<List<string>> GetColumnsAsync(string fileId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        var json = await connection.ExecuteScalarAsync<string?>($"SELECT ColumnsJson FROM {CatalogueTable} WHERE Id = @fileId", new { fileId });
        try { return System.Text.Json.JsonSerializer.Deserialize<List<string>>(json ?? "[]") ?? new(); } catch { return new(); }
    }

    /// <summary>ربط الملف برابط مصدر (أو فكّه بـ null) وحالة آخر مزامنة.</summary>
    public async Task SetSourceAsync(string fileId, string? sourceUrl, DateTime? syncedAt, string? error, string? sheet = null, IReadOnlyList<string>? sheets = null, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        await connection.ExecuteAsync($"UPDATE {CatalogueTable} SET SourceUrl = @sourceUrl, LastSyncedAt = @syncedAt, SyncError = @error, SourceSheet = @sheet, SourceSheetsJson = @sheetsJson WHERE Id = @fileId",
            new { fileId, sourceUrl, syncedAt, error = error is { Length: > 1000 } ? error[..1000] : error, sheet = string.IsNullOrWhiteSpace(sheet) ? null : sheet.Trim(), sheetsJson = sheets is null ? null : System.Text.Json.JsonSerializer.Serialize(sheets) });
    }

    /// <summary>الملفات المرتبطة بمصدر داخلي يبدأ بالبادئة (مثل <c>jeem-design://&lt;id&gt;/</c> لجداول سجلات تصميم حر).</summary>
    public async Task<IReadOnlyList<RepositoryFile>> FindBySourcePrefixAsync(string prefix, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        return (await connection.QueryAsync<RepositoryFile>($"SELECT {SelectColumns} FROM {CatalogueTable} WHERE SourceUrl LIKE @p", new { p = prefix.Replace("[", "[[]").Replace("%", "[%]").Replace("_", "[_]") + "%" })).ToList();
    }

    public async Task<RepositoryFile?> FindAsync(string fileId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        return await connection.QuerySingleOrDefaultAsync<RepositoryFile>($"SELECT {SelectColumns} FROM {CatalogueTable} WHERE Id = @fileId", new { fileId });
    }

    public async Task<string?> GetEntityIdAsync(string fileId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        return await connection.ExecuteScalarAsync<string?>(
            $"SELECT EntityId FROM {CatalogueTable} WHERE Id = @fileId", new { fileId });
    }

    public async Task<List<string>> GetPermittedUserIdsAsync(string fileId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        var rows = await connection.QueryAsync<string>($"SELECT UserId FROM {PermissionsTable} WHERE FileId = @fileId", new { fileId });
        return rows.ToList();
    }

    public async Task SetPermittedUserIdsAsync(string fileId, IReadOnlyList<string> userIds, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        await connection.ExecuteAsync($"DELETE FROM {PermissionsTable} WHERE FileId = @fileId", new { fileId });
        foreach (var userId in userIds.Distinct(StringComparer.OrdinalIgnoreCase))
            await connection.ExecuteAsync($"INSERT INTO {PermissionsTable} (FileId, UserId) VALUES (@fileId, @userId)", new { fileId, userId });
    }

    public async Task<FileRelationship> AddRelationshipAsync(string fileId, string relatedFileId, string sharedColumn, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        var relId = Guid.NewGuid().ToString("N");
        await connection.ExecuteAsync(
            $"INSERT INTO {RelationshipsTable} (Id, FileId, RelatedFileId, SharedColumn) VALUES (@relId, @fileId, @relatedFileId, @sharedColumn)",
            new { relId, fileId, relatedFileId, sharedColumn = sharedColumn.Trim() });
        var relatedName = await connection.ExecuteScalarAsync<string?>(
            $"SELECT COALESCE(DisplayName, OriginalFileName, '') FROM {CatalogueTable} WHERE Id = @relatedFileId", new { relatedFileId });
        return new FileRelationship { Id = relId, RelatedFileId = relatedFileId, RelatedFileName = relatedName ?? "", SharedColumn = sharedColumn.Trim() };
    }

    public async Task DeleteRelationshipAsync(string fileId, string relationshipId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        await connection.ExecuteAsync($"DELETE FROM {RelationshipsTable} WHERE Id = @relationshipId AND FileId = @fileId", new { relationshipId, fileId });
    }

    public async Task DeleteAsync(string id, CancellationToken ct = default)
    {
        await using var connection = await _db.OpenConnectionAsync(ct);
        var row = await connection.QuerySingleOrDefaultAsync(
            $"SELECT TableName, EntityId FROM {CatalogueTable} WHERE Id = @id", new { id });
        string? tableName = row is null ? null : (string?)row.TableName;
        string? entityId = row is null ? null : (string?)row.EntityId;

        if (!string.IsNullOrWhiteSpace(tableName))
            await _db.DropTableAsync(connection, entityId, _db.BareTableName(tableName), ct);

        await connection.ExecuteAsync($"DELETE FROM {CatalogueTable} WHERE Id = @id", new { id });
        await connection.ExecuteAsync($"DELETE FROM {PermissionsTable} WHERE FileId = @id", new { id });
        await connection.ExecuteAsync($"DELETE FROM {RelationshipsTable} WHERE FileId = @id OR RelatedFileId = @id", new { id });
    }

    /// <summary>Text of PDF files in the enabled categories, for document search.</summary>
    public async Task<IReadOnlyList<(string Id, string Name, string Category, string Text)>> GetTextDocumentsAsync(
        string? entityId, CancellationToken ct = default)
    {
        await EnsureSchemaAsync(ct);
        await using var connection = await _db.OpenConnectionAsync(ct);
        var rows = await connection.QueryAsync<(string Id, string Name, string Category, string Text)>(
            $"SELECT Id, COALESCE(DisplayName, OriginalFileName, '') AS Name, Category, TextContent FROM {CatalogueTable} " +
            "WHERE TextContent IS NOT NULL AND TextContent <> '' AND EntityId = @entityId", new { entityId });
        return rows.ToList();
    }
}
