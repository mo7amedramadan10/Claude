using System.Globalization;
using System.Text.RegularExpressions;
using ChatToDashboard.Api.Data;
using ChatToDashboard.Api.Llm;
using ChatToDashboard.Api.Sources;
using Dapper;

namespace ChatToDashboard.Api.Widgets;

/// <summary>
/// Executes a structured widget query (metric/aggregation/dimension/time range/filters —
/// no SQL, chosen entirely through the "Add Widget" wizard or a dashboard filter) directly
/// against the data tables, without going through the LLM. This is what lets simple,
/// deterministic dashboard edits (add a KPI, change the period, apply a filter, change the
/// chart type) skip the model entirely: natural language still goes through GPT, but
/// "click a button" never does.
///
/// Every table/column name that ends up in generated SQL is first matched against the real
/// schema (<see cref="DataStore.GetSchemaAsync"/>) and the caller's own source
/// permissions (<see cref="AnalyticsTools.DescribeSourcesAsync"/>) — the same gate
/// query_data enforces for the LLM path — so nothing the client sends is interpolated into
/// SQL verbatim; only names the schema itself reports back are used. Filter *values* (which
/// are much less constrained than identifiers) are always passed as real ADO.NET parameters,
/// never string-interpolated.
/// </summary>
public class WidgetQueryService
{
    private static readonly HashSet<string> NumericSqlTypes = new(StringComparer.OrdinalIgnoreCase)
    {
        "INTEGER", "REAL", "BIGINT", "INT", "SMALLINT", "TINYINT", "DECIMAL", "NUMERIC",
        "FLOAT", "MONEY", "SMALLMONEY", "DOUBLE",
    };
    private static readonly HashSet<string> DateSqlTypes = new(StringComparer.OrdinalIgnoreCase)
        { "DATETIME", "DATETIME2", "DATE", "SMALLDATETIME", "DATETIMEOFFSET" };
    private static readonly HashSet<string> Aggregations = new(StringComparer.OrdinalIgnoreCase)
        { "sum", "avg", "count", "min", "max" };
    private static readonly HashSet<string> TimeRanges = new(StringComparer.OrdinalIgnoreCase)
        { "all", "this_month", "last_month", "last_3_months", "last_6_months", "this_year", "custom" };
    // The SQL type alone can't tell a date column stored as text from any other text column
    // — this name heuristic fills that gap.
    private static readonly Regex DateNameHint = new(@"date|_at$|^at$", RegexOptions.IgnoreCase | RegexOptions.Compiled);

    // The default SqlCommand timeout (30s) is what previously caused live "Execution Timeout
    // Expired" failures on a real, shared SQL Server link (see RepositoryStore/DataStore's own
    // FileWriteCommandTimeoutSeconds/LoadCommandTimeoutSeconds) — every query here needs the
    // same headroom, since a dashboard filter change fires one of these per widget
    // concurrently, and a query that times out is swallowed by the frontend's own try/catch,
    // leaving that widget stuck on stale data with nothing on screen explaining why.
    private const int QueryCommandTimeoutSeconds = 120;

    private readonly DataStore _db;
    private readonly AnalyticsTools _tools;

    public WidgetQueryService(DataStore db, AnalyticsTools tools)
    {
        _db = db;
        _tools = tools;
    }

    public async Task<FieldsResponse> GetAvailableFieldsAsync(SourceSelection selection, CancellationToken ct)
    {
        var context = await _tools.DescribeSourcesAsync(selection, ct);
        var schema = await _db.GetSchemaAsync(context.EntityId, ct);

        var tables = schema
            // Keep only tables this project actually knows about — GetSchemaAsync otherwise
            // reflects every project's tables on a shared deployment (see
            // AnalyticsTools.IsTableKnownToEntity).
            .Where(t => AnalyticsTools.IsTableKnownToEntity(t.Table, context))
            // جداول «بيانات اللوحة» لا تُعرض للاختيار: العنصر يُبنى على المصدر ثم يُوجَّه إلى بيانات لوحته عند الحفظ.
            .Where(t => !context.DashboardDataTables.ContainsKey(t.Table))
            .Where(t => !context.DisabledFileTables.ContainsKey(t.Table))
            .Where(t => !context.DisabledSystemTables.ContainsKey(t.Table))
            // Every file is now auto-restricted to its creator (see
            // AnalyticsTools.DescribeSourcesAsync) — without this, the wizard would offer a
            // table it then rejects the moment the user tries to actually query it.
            .Where(t => !context.RestrictedFileTables.ContainsKey(t.Table))
            .Select(t => new TableFields
            {
                Table = t.Table,
                File = context.TableFiles.TryGetValue(t.Table, out var c) ? c : null,
                System = context.TableSystems.TryGetValue(t.Table, out var s) ? s : null,
                Metrics = t.Columns.Where(c => IsNumeric(c.SqlType)).Select(c => c.Name).ToList(),
                Dimensions = t.Columns.Where(c => !IsNumeric(c.SqlType) && !IsDate(c)).Select(c => c.Name).ToList(),
                DateColumns = t.Columns.Where(IsDate).Select(c => c.Name).ToList(),
                AllColumns = t.Columns.Select(c => c.Name).ToList(),
            })
            .Where(t => t.Metrics.Count > 0 || t.AllColumns.Count > 0)
            .ToList();

        return new FieldsResponse { Tables = tables };
    }

    /// <summary>
    /// Distinct, non-null values of one real column — the only legitimate source for a
    /// filter's option list (never invented; see the system prompt's "الفلاتر" section).
    /// Capped at 50 values: a column with more distinct values than that is not a usable
    /// filter dimension anyway.
    /// </summary>
    public async Task<FilterValuesResponse> GetFilterValuesAsync(
        string tableName, string field, SourceSelection selection, CancellationToken ct)
    {
        var table = await ResolveTableAsync(tableName, selection, ct);
        var col = FindColumn(table, field)
            ?? throw new WidgetQueryValidationException("العمود المطلوب غير موجود في هذا الجدول.");

        var tableRef = _db.QualifiedTable(table.Table);
        var colQuoted = Quote(col.Name);
        var limit = 50;
        var sql = $"SELECT DISTINCT TOP {limit} {colQuoted} AS v FROM {tableRef} WHERE {colQuoted} IS NOT NULL ORDER BY v";

        await using var connection = await _db.OpenConnectionAsync(ct);
        var values = (await connection.QueryAsync<string>(new CommandDefinition(sql, commandTimeout: QueryCommandTimeoutSeconds, cancellationToken: ct)))
            .Where(v => !string.IsNullOrEmpty(v))
            .ToList();

        return new FilterValuesResponse { Values = values };
    }

    public async Task<WidgetQueryResult> ExecuteAsync(WidgetQueryRequest request, SourceSelection selection, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(request.Table))
            throw new WidgetQueryValidationException("لم يتم اختيار مصدر بيانات.");

        var table = await ResolveTableAsync(request.Table, selection, ct);

        var aggregation = (request.Aggregation ?? "sum").ToLowerInvariant();
        if (!Aggregations.Contains(aggregation))
            throw new WidgetQueryValidationException("طريقة التجميع غير مدعومة.");

        var isTableWidget = string.Equals(request.ChartType, "table", StringComparison.OrdinalIgnoreCase)
            && string.IsNullOrWhiteSpace(request.Dimension) && string.IsNullOrWhiteSpace(request.TimeGranularity);

        TableColumn? metricCol = null;
        if (!isTableWidget)
        {
            metricCol = FindColumn(table, request.Metric)
                ?? throw new WidgetQueryValidationException("المؤشر المطلوب غير موجود في هذا الجدول.");
            if (!IsNumeric(metricCol.SqlType) && !string.Equals(aggregation, "count", StringComparison.OrdinalIgnoreCase))
                throw new WidgetQueryValidationException("المؤشر المختار ليس رقميًا — اختر مؤشرًا رقميًا أو التجميع \"عدد\".");
        }

        TableColumn? dimensionCol = null;
        if (!string.IsNullOrWhiteSpace(request.Dimension))
            dimensionCol = FindColumn(table, request.Dimension)
                ?? throw new WidgetQueryValidationException("حقل التصنيف المطلوب غير موجود في هذا الجدول.");

        TableColumn? dateCol = null;
        if (!string.IsNullOrWhiteSpace(request.DateColumn))
            dateCol = FindColumn(table, request.DateColumn)
                ?? throw new WidgetQueryValidationException("حقل التاريخ المطلوب غير موجود في هذا الجدول.");

        var tableRef = _db.QualifiedTable(table.Table);

        // Every filter value becomes a real parameter — never string-interpolated — even
        // though the field name itself is schema-verified like any other identifier here.
        var parameters = new DynamicParameters();
        var clauses = new List<string>();
        var filterNote = "";
        if (dateCol is not null && !string.IsNullOrWhiteSpace(request.TimeRange) && request.TimeRange != "all")
        {
            if (!TimeRanges.Contains(request.TimeRange))
                throw new WidgetQueryValidationException("الفترة الزمنية غير مدعومة.");
            clauses.Add(BuildTimeRangeFilter(tableRef, Quote(dateCol.Name), request.TimeRange!, request.CustomFrom, request.CustomTo));
        }
        if (request.Filters is { Count: > 0 })
        {
            var (filterClauses, note) = BuildFilterClauses(table, request.Filters, parameters);
            clauses.AddRange(filterClauses);
            filterNote = note;
        }
        var where = clauses.Count > 0 ? " WHERE " + string.Join(" AND ", clauses) : "";

        await using var connection = await _db.OpenConnectionAsync(ct);

        if (isTableWidget)
            return await BuildTableWidgetAsync(connection, table, tableRef, request, dateCol, where, parameters, filterNote, ct);

        var aggExpr = string.Equals(aggregation, "count", StringComparison.OrdinalIgnoreCase)
            ? "COUNT(*)"
            : $"{aggregation.ToUpperInvariant()}({Quote(metricCol!.Name)})";

        if (dateCol is not null && !string.IsNullOrWhiteSpace(request.TimeGranularity))
            return await BuildTrendWidgetAsync(connection, table, tableRef, request, dateCol, aggExpr, aggregation, metricCol!, where, parameters, filterNote, ct);

        if (dimensionCol is not null)
            return await BuildComparisonWidgetAsync(connection, table, request, dimensionCol, aggExpr, aggregation, metricCol!, where, parameters, filterNote, ct);

        return await BuildKpiWidgetAsync(connection, table, tableRef, request, aggExpr, aggregation, metricCol!, where, parameters, filterNote, ct);
    }

    /// <summary>
    /// Re-runs a chat-authored widget's own stored SQL (see DashboardWidget.Query) with the
    /// active dashboard filter(s) added as an extra WHERE condition — the counterpart to
    /// <see cref="ExecuteAsync"/> for widgets the model built directly with SQL rather than
    /// through the wizard. Splicing text into an already-written SELECT is inherently more
    /// fragile than building one from scratch (it can't handle every shape a model might
    /// write — e.g. a filtered column that only exists inside a subquery's own scope — and a
    /// widget it can't handle safely just stays visibly "غير متأثر بالفلتر" rather than
    /// silently returning a wrong result), but it covers the common single-SELECT,
    /// no-nested-subquery shape the system prompt's own SQL rules already push the model
    /// toward, without a fresh model round-trip on every filter click.
    ///
    /// Security note: unlike every other method here, "sql" itself comes from the client —
    /// it can only live there, since the model returns it once and the frontend holds it from
    /// then on. Three checks keep this from being an open SQL-execution endpoint: (1)
    /// ValidateReadOnlySql rejects anything but a single read-only SELECT/WITH statement
    /// (checked both before and after splicing), (2) CheckSourcePermission — the exact scan
    /// query_data applies to every LLM-issued query — rejects any reference to a disabled
    /// system or category table, and (3) the filter condition itself goes through
    /// BuildFilterClauses, which only accepts a schema-verified column name and always
    /// parameterizes the values, never string-interpolates them.
    /// </summary>
    public Task<SqlFilterResult> ExecuteSqlFilterAsync(
        string tableName, string sql, List<FilterCondition>? filters, SourceSelection selection, CancellationToken ct) =>
        ExecuteSqlFilterAsync(tableName, sql, filters, selection, null, ct);

    /// <summary>
    /// سياق المصادر والمخطط محسوبين مرة واحدة لتنفيذ عدة عناصر متتالية بالصلاحية نفسها (مثل حساب كل عناصر لوحة من
    /// صفحة بيانات النموذج) — بدل إعادة وصف المصادر وقراءة المخطط لكل عنصر. الفحوص نفسها تجري عليه.
    /// </summary>
    public sealed record QueryScope(AnalyticsTools.SourceContext Context, IReadOnlyList<TableSchema> Schema);

    public async Task<QueryScope> PrepareScopeAsync(SourceSelection selection, CancellationToken ct)
    {
        var context = await _tools.DescribeSourcesAsync(selection, ct);
        return new QueryScope(context, await _db.GetSchemaAsync(context.EntityId, ct));
    }

    public async Task<SqlFilterResult> ExecuteSqlFilterAsync(
        string tableName, string sql, List<FilterCondition>? filters, SourceSelection selection, QueryScope? scope, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(tableName))
            throw new WidgetQueryValidationException("لم يتم تحديد الجدول.");
        if (string.IsNullOrWhiteSpace(sql) || AnalyticsTools.ValidateReadOnlySql(sql) is not null)
            throw new WidgetQueryValidationException("الاستعلام المخزّن لهذا العنصر غير صالح.");

        scope ??= await PrepareScopeAsync(selection, ct);
        var table = ResolveTable(tableName, scope);
        var context = scope.Context;
        var schema = scope.Schema;
        if (AnalyticsTools.CheckSourcePermission(sql, context, schema) is not null)
            throw new WidgetQueryValidationException("لا يوجد صلاحية لتنفيذ هذا الاستعلام.");

        var parameters = new DynamicParameters();
        var (clauses, _) = BuildFilterClauses(table, filters ?? new List<FilterCondition>(), parameters);
        var filteredSql = clauses.Count > 0 ? SpliceWhereClause(sql, string.Join(" AND ", clauses)) : sql;

        if (AnalyticsTools.ValidateReadOnlySql(filteredSql) is not null)
            throw new WidgetQueryValidationException("تعذّر تطبيق الفلتر على استعلام هذا العنصر.");

        await using var connection = await _db.OpenConnectionAsync(ct);
        var rows = (await connection.QueryAsync(
                new CommandDefinition(filteredSql, parameters, commandTimeout: QueryCommandTimeoutSeconds, cancellationToken: ct)))
            .Take(AnalyticsTools.MaxRowsReturned)
            .Select(r => (IDictionary<string, object?>)r)
            .ToList<object>();

        return new SqlFilterResult { Data = rows };
    }

    /// <summary>
    /// «التغيّر عن الفترة السابقة» لبطاقة مؤشر: يعيد تنفيذ استعلام المؤشر نفسه مرتين بنافذتين زمنيتين
    /// متتاليتين (آخر 30 يومًا حتى أحدث تاريخ في الجدول، والـ30 يومًا التي قبلها) على عمود التاريخ الذي
    /// يستخدمه الاستعلام (أو أول عمود تاريخ في الجدول)، مع الفلاتر النشطة إن وُجدت. بلا موديل. null
    /// عندما لا يوجد عمود تاريخ، أو لا يرجع الاستعلام صفًا واحدًا برقم (مؤشر غير مجمَّع).
    /// </summary>
    public Task<KpiDeltaResult?> ComputeKpiDeltaAsync(
        string tableName, string sql, List<FilterCondition>? filters, SourceSelection selection, CancellationToken ct) =>
        ComputeKpiDeltaAsync(tableName, sql, filters, selection, null, ct);

    /// <param name="scope">سياق مصادر محسوب مسبقًا لعدة مؤشرات في طلب واحد (وإلا يُحسب هنا).</param>
    public async Task<KpiDeltaResult?> ComputeKpiDeltaAsync(
        string tableName, string sql, List<FilterCondition>? filters, SourceSelection selection, QueryScope? scope, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(tableName) || string.IsNullOrWhiteSpace(sql) || AnalyticsTools.ValidateReadOnlySql(sql) is not null)
            return null;
        scope ??= await PrepareScopeAsync(selection, ct);
        var table = ResolveTable(tableName, scope);
        if (AnalyticsTools.CheckSourcePermission(sql, scope.Context, scope.Schema) is not null) return null;

        var dateCols = table.Columns.Where(IsDate).Select(c => c.Name).ToList();
        if (dateCols.Count == 0) return null;
        var column = SqlColumnRewriter.UsedColumns(sql, dateCols).FirstOrDefault() ?? dateCols[0];
        var q = Quote(column);

        await using var connection = await _db.OpenConnectionAsync(ct);
        var maxRaw = await connection.ExecuteScalarAsync<object?>(new CommandDefinition(
            $"SELECT MAX({q}) FROM {_db.QualifiedTable(table.Table)} WHERE {q} IS NOT NULL",
            commandTimeout: QueryCommandTimeoutSeconds, cancellationToken: ct));
        if (!TryDate(maxRaw, out var max)) return null;

        const int window = 30;
        var end = max.Date.AddDays(1);
        var curFrom = end.AddDays(-window);
        var prevFrom = curFrom.AddDays(-window);

        var current = await WindowValueAsync(connection, table, sql, q, filters, curFrom, end, ct);
        var previous = await WindowValueAsync(connection, table, sql, q, filters, prevFrom, curFrom, ct);
        if (current is null || previous is null) return null;
        double? pct = previous.Value == 0 ? null : (current.Value - previous.Value) / Math.Abs(previous.Value) * 100;
        // الخط المصغّر: ٨ أسابيع متتالية تنتهي بأحدث تاريخ (نافذة فارغة = ٠).
        var series = new List<double>();
        for (var k = 7; k >= 0; k--)
        {
            var wTo = end.AddDays(-7 * k);
            series.Add(await WindowValueAsync(connection, table, sql, q, filters, wTo.AddDays(-7), wTo, ct) ?? 0);
        }
        return new KpiDeltaResult(column, window, curFrom.ToString("yyyy-MM-dd"), end.AddDays(-1).ToString("yyyy-MM-dd"),
            current.Value, previous.Value, pct, series);
    }

    private async Task<double?> WindowValueAsync(System.Data.Common.DbConnection connection, TableSchema table, string sql, string quotedCol,
        List<FilterCondition>? filters, DateTime from, DateTime toExclusive, CancellationToken ct)
    {
        var parameters = new DynamicParameters();
        var (clauses, _) = BuildFilterClauses(table, filters ?? new List<FilterCondition>(), parameters);
        parameters.Add("@kdFrom", from); parameters.Add("@kdTo", toExclusive);
        clauses.Add($"{quotedCol} >= @kdFrom AND {quotedCol} < @kdTo");
        var windowed = SpliceWhereClause(sql, string.Join(" AND ", clauses));
        if (AnalyticsTools.ValidateReadOnlySql(windowed) is not null) return null;
        var rows = (await connection.QueryAsync(new CommandDefinition(windowed, parameters, commandTimeout: QueryCommandTimeoutSeconds, cancellationToken: ct)))
            .Take(2).Select(r => (IDictionary<string, object?>)r).ToList();
        if (rows.Count != 1) return null;
        foreach (var v in rows[0].Values)
        {
            switch (v)
            {
                case null: continue;
                case double d: return d;
                case float f: return f;
                case decimal m: return (double)m;
                case long l: return l;
                case int i: return i;
                case string s when double.TryParse(s, System.Globalization.NumberStyles.Any, System.Globalization.CultureInfo.InvariantCulture, out var ps): return ps;
            }
        }
        return 0; // صف واحد بلا رقم (مثلًا SUM على نافذة فارغة = NULL) يُعدّ صفرًا
    }

    private static bool TryDate(object? raw, out DateTime value)
    {
        value = default;
        switch (raw)
        {
            case DateTime dt: value = dt; return true;
            case DateTimeOffset dto: value = dto.DateTime; return true;
            case string s when DateTime.TryParse(s, System.Globalization.CultureInfo.InvariantCulture, System.Globalization.DateTimeStyles.AssumeLocal, out var p): value = p; return true;
            default: return false;
        }
    }

    /// <summary>
    /// Inserts <paramref name="condition"/> into <paramref name="sql"/> as an additional WHERE
    /// condition, respecting the statement's real structure — a keyword inside parentheses or
    /// a string literal (a subquery, a CTE, a quoted value) is never mistaken for a clause
    /// boundary. Combines with an existing WHERE via AND; adds a new WHERE if none exists.
    /// </summary>
    private static string SpliceWhereClause(string sql, string condition)
    {
        var (whereIndex, nextClauseIndex) = FindTopLevelClauses(sql);
        var insertAt = nextClauseIndex ?? sql.TrimEnd(';', ' ', '\t', '\r', '\n').Length;
        var prefix = sql[..insertAt].TrimEnd();
        var suffix = sql[insertAt..];
        return whereIndex is not null
            ? $"{prefix} AND ({condition}) {suffix}"
            : $"{prefix} WHERE {condition} {suffix}";
    }

    private static readonly Regex TopLevelClauseKeyword =
        new(@"\b(WHERE|GROUP\s+BY|ORDER\s+BY|LIMIT)\b", RegexOptions.IgnoreCase | RegexOptions.Compiled);

    /// <summary>
    /// The position of the statement's own WHERE (if any) and of the first clause keyword
    /// after it — GROUP BY/ORDER BY/LIMIT, or the same WHERE position if none of those exist
    /// — skipping any match that falls inside parentheses or a string literal, so a
    /// subquery's or CTE's own clauses are never mistaken for the main statement's.
    /// </summary>
    private static (int? WhereIndex, int? NextClauseIndex) FindTopLevelClauses(string sql)
    {
        int? whereIndex = null, nextIndex = null;
        foreach (Match m in TopLevelClauseKeyword.Matches(sql))
        {
            if (ParenDepthAt(sql, m.Index) != 0) continue;
            var keyword = Regex.Replace(m.Value, @"\s+", " ").Trim().ToUpperInvariant();
            if (keyword == "WHERE")
            {
                whereIndex ??= m.Index;
                continue;
            }
            if (nextIndex is null) { nextIndex = m.Index; break; }
        }
        return (whereIndex, nextIndex);
    }

    /// <summary>Parenthesis depth just before <paramref name="index"/>, ignoring parens inside quoted strings.</summary>
    private static int ParenDepthAt(string sql, int index)
    {
        var depth = 0;
        var inSingleQuote = false;
        var inDoubleQuote = false;
        for (var i = 0; i < index; i++)
        {
            var c = sql[i];
            if (inSingleQuote) { if (c == '\'') inSingleQuote = false; continue; }
            if (inDoubleQuote) { if (c == '"') inDoubleQuote = false; continue; }
            switch (c)
            {
                case '\'': inSingleQuote = true; break;
                case '"': inDoubleQuote = true; break;
                case '(': depth++; break;
                case ')': depth--; break;
            }
        }
        return depth;
    }

    private async Task<TableSchema> ResolveTableAsync(string tableName, SourceSelection selection, CancellationToken ct) =>
        ResolveTable(tableName, await PrepareScopeAsync(selection, ct));

    private static TableSchema ResolveTable(string tableName, QueryScope scope)
    {
        var context = scope.Context;
        var schema = scope.Schema;

        // tableName comes straight from the client (the widget wizard's own picker, or a
        // stored widget's query.table replayed on a filter click) — unlike query_data's SQL,
        // there's no model in the loop to have followed any instruction about which project's
        // tables it may name. schema is every table on the whole shared deployment, so without
        // the IsTableKnownToEntity check, a table name simply guessed or reused from another
        // project would resolve successfully here and this service would go on to query (and
        // return) that other project's actual data. Treated identically to "doesn't exist" —
        // same exception, same message — so a prober can't tell "foreign table" apart from
        // "no such table" by the error alone.
        var table = schema.FirstOrDefault(t => string.Equals(t.Table, tableName, StringComparison.OrdinalIgnoreCase)
                && AnalyticsTools.IsTableKnownToEntity(t.Table, context))
            ?? throw new WidgetQueryValidationException("الجدول المطلوب غير موجود أو غير متاح.");

        // Same permission gate query_data enforces for the LLM path.
        if (context.DisabledFileTables.TryGetValue(table.Table, out var fileLabel))
            throw new WidgetQueryValidationException($"لا يوجد صلاحية للوصول لملف \"{fileLabel}\".");
        if (context.DisabledSystemTables.TryGetValue(table.Table, out var systemName))
            throw new WidgetQueryValidationException($"النظام \"{systemName}\" غير مفعّل حاليًا.");
        if (context.RestrictedFileTables.TryGetValue(table.Table, out var fileName))
            throw new WidgetQueryValidationException($"لا يوجد صلاحية لاستخدام ملف \"{fileName}\" كمصدر بيانات.");

        return table;
    }

    /// <summary>
    /// Builds "<paramref name="table"/>.field IN (@p0, @p1...)" clauses for every filter
    /// whose field actually belongs to this widget's table; a filter for an unrelated table
    /// is silently skipped here rather than rejected — see the frontend's "غير متأثر
    /// بالفلتر" badge for widgets a dashboard filter cannot reach.
    /// </summary>
    private (List<string> Clauses, string Note) BuildFilterClauses(
        TableSchema table, List<FilterCondition> filters, DynamicParameters parameters)
    {
        var clauses = new List<string>();
        var notes = new List<string>();
        var p = 0;
        foreach (var f in filters)
        {
            if (string.IsNullOrWhiteSpace(f.Field)) continue;
            if (f.Values is not { Count: > 0 })
            {
                // فلتر مدى (تاريخ أو رقم): حدّان شاملان بمعاملات مكتوبة النوع، والعمود يُحوَّل بـ TRY_CONVERT
                // فلا يكسر الاستعلام عمود نصي فيه قيم غير صالحة (تُستبعد فقط).
                var range = RangeClause(table, f, parameters, ref p);
                if (range is not null) { clauses.Add(range.Value.Clause); notes.Add(range.Value.Note); }
                continue;
            }
            var col = FindColumn(table, f.Field);
            if (col is null) continue; // field belongs to a different table — not applicable here

            var names = f.Values.Select(_ => $"@wf{p++}").ToList();
            for (var i = 0; i < f.Values.Count; i++)
                parameters.Add(names[i], f.Values[i]);
            clauses.Add(f.Values.Count == 1
                ? $"{Quote(col.Name)} = {names[0]}"
                : $"{Quote(col.Name)} IN ({string.Join(", ", names)})");
            notes.Add($"{col.Name} = {string.Join("/", f.Values)}");
        }
        return (clauses, notes.Count > 0 ? " مع تطبيق فلتر: " + string.Join("، ", notes) : "");
    }

    /// <summary>
    /// شرط مدى لفلتر date_range/numeric_range: يُقبل الحدّان رقمين (عمود رقمي) أو تاريخين (أي عمود آخر)؛
    /// الحد غير الصالح يُهمل، وبلا حد صالح لا شرط. نهاية التاريخ شاملة ليومها كله (&lt; اليوم التالي).
    /// </summary>
    internal static (string Clause, string Note)? RangeClause(
        TableSchema table, FilterCondition f, DynamicParameters parameters, ref int p)
    {
        var col = FindColumn(table, f.Field);
        if (col is null) return null;
        var from = f.From?.Trim(); var to = f.To?.Trim();
        if (string.IsNullOrEmpty(from) && string.IsNullOrEmpty(to)) return null;
        var parts = new List<string>();
        var q = Quote(col.Name);
        var numeric = IsNumericColumn(col)
            || ((string.IsNullOrEmpty(from) || TryNumber(from, out _)) && (string.IsNullOrEmpty(to) || TryNumber(to, out _))
                && !LooksLikeDate(from) && !LooksLikeDate(to));
        if (numeric)
        {
            if (!string.IsNullOrEmpty(from) && TryNumber(from, out var a)) { var n = $"@wf{p++}"; parameters.Add(n, a); parts.Add($"TRY_CONVERT(float, {q}) >= {n}"); }
            if (!string.IsNullOrEmpty(to) && TryNumber(to, out var b)) { var n = $"@wf{p++}"; parameters.Add(n, b); parts.Add($"TRY_CONVERT(float, {q}) <= {n}"); }
        }
        else
        {
            if (!string.IsNullOrEmpty(from) && TryDate(from, out var a)) { var n = $"@wf{p++}"; parameters.Add(n, a.Date, System.Data.DbType.Date); parts.Add($"TRY_CONVERT(date, {q}) >= {n}"); }
            if (!string.IsNullOrEmpty(to) && TryDate(to, out var b)) { var n = $"@wf{p++}"; parameters.Add(n, b.Date.AddDays(1), System.Data.DbType.Date); parts.Add($"TRY_CONVERT(date, {q}) < {n}"); }
        }
        if (parts.Count == 0) return null;
        return ("(" + string.Join(" AND ", parts) + ")", $"{col.Name} من {(string.IsNullOrEmpty(from) ? "…" : from)} إلى {(string.IsNullOrEmpty(to) ? "…" : to)}");
    }

    private static bool IsNumericColumn(TableColumn c)
    {
        var t = (c.SqlType ?? "").ToLowerInvariant();
        var i = t.IndexOf('(');
        if (i > 0) t = t[..i];
        return t is "int" or "bigint" or "smallint" or "tinyint" or "float" or "real" or "decimal" or "numeric" or "money" or "smallmoney" or "number" or "integer";
    }
    private static bool LooksLikeDate(string? v) => !string.IsNullOrEmpty(v) && System.Text.RegularExpressions.Regex.IsMatch(v, @"^\d{4}-\d{1,2}-\d{1,2}");
    private static bool TryNumber(string v, out double d) =>
        double.TryParse(v, System.Globalization.NumberStyles.Float, System.Globalization.CultureInfo.InvariantCulture, out d);
    private static bool TryDate(string v, out DateTime d) =>
        DateTime.TryParse(v, System.Globalization.CultureInfo.InvariantCulture, System.Globalization.DateTimeStyles.None, out d);

    private async Task<WidgetQueryResult> BuildTableWidgetAsync(
        System.Data.Common.DbConnection connection, TableSchema table, string tableRef,
        WidgetQueryRequest request, TableColumn? dateCol, string where, DynamicParameters parameters,
        string filterNote, CancellationToken ct)
    {
        var cols = (request.Columns is { Count: > 0 }
                ? request.Columns.Select(c => FindColumn(table, c)?.Name
                    ?? throw new WidgetQueryValidationException($"العمود \"{c}\" غير موجود."))
                : table.Columns.Select(c => c.Name).Take(8))
            .ToList();
        if (cols.Count == 0)
            throw new WidgetQueryValidationException("لم يتم اختيار أي أعمدة لهذا الجدول.");

        var selectList = string.Join(", ", cols.Select(Quote));
        var order = dateCol is not null ? $" ORDER BY {Quote(dateCol.Name)} DESC" : "";
        var limit = Cap(request.TopN, 50);
        var sql = $"SELECT TOP {limit} {selectList} FROM {tableRef}{where}{order}";

        var rows = (await connection.QueryAsync(new CommandDefinition(sql, parameters, commandTimeout: QueryCommandTimeoutSeconds, cancellationToken: ct)))
            .Select(r => (IDictionary<string, object?>)r).ToList();

        return new WidgetQueryResult
        {
            Type = "table",
            Title = request.Title ?? table.Table,
            Data = rows,
            Source = $"من جدول {table.Table}. عرض الأعمدة المختارة كما هي بدون تجميع{filterNote}.",
            Query = request,
        };
    }

    private async Task<WidgetQueryResult> BuildTrendWidgetAsync(
        System.Data.Common.DbConnection connection, TableSchema table, string tableRef, WidgetQueryRequest request,
        TableColumn dateCol, string aggExpr, string aggregation, TableColumn metricCol, string where,
        DynamicParameters parameters, string filterNote, CancellationToken ct)
    {
        var granularity = request.TimeGranularity!.ToLowerInvariant();
        var periodExpr = PeriodExpr(dateCol.Name, granularity);
        var sql = $"SELECT {periodExpr} AS period, {aggExpr} AS value FROM {tableRef}{where} " +
                  $"GROUP BY {periodExpr} ORDER BY period ASC";

        var rows = (await connection.QueryAsync(new CommandDefinition(sql, parameters, commandTimeout: QueryCommandTimeoutSeconds, cancellationToken: ct)))
            .Select(r => (IDictionary<string, object?>)r)
            .Select(r => new Dictionary<string, object?> { ["period"] = r["period"], ["value"] = r["value"] })
            .ToList<object>();

        return new WidgetQueryResult
        {
            Type = request.ChartType is "bar" or "kpi" or "pie" or "table" ? request.ChartType : "line",
            Title = request.Title ?? metricCol.Name,
            Data = rows, XKey = "period", YKey = "value",
            Source = $"من جدول {table.Table}. تم تجميع {aggregation.ToUpperInvariant()}({metricCol.Name}) حسب {dateCol.Name} ({GranularityArabic(granularity)}){filterNote}.",
            Query = request,
        };
    }

    private async Task<WidgetQueryResult> BuildComparisonWidgetAsync(
        System.Data.Common.DbConnection connection, TableSchema table, WidgetQueryRequest request,
        TableColumn dimensionCol, string aggExpr, string aggregation, TableColumn metricCol, string where,
        DynamicParameters parameters, string filterNote, CancellationToken ct)
    {
        var topN = Cap(request.TopN, 10);
        var sortDir = string.Equals(request.Sort, "asc", StringComparison.OrdinalIgnoreCase) ? "ASC" : "DESC";
        var tableRef = _db.QualifiedTable(table.Table);
        var dimQuoted = Quote(dimensionCol.Name);
        var sql = $"SELECT TOP {topN} {dimQuoted} AS label, {aggExpr} AS value FROM {tableRef}{where} " +
                  $"GROUP BY {dimQuoted} ORDER BY value {sortDir}";

        var rows = (await connection.QueryAsync(new CommandDefinition(sql, parameters, commandTimeout: QueryCommandTimeoutSeconds, cancellationToken: ct)))
            .Select(r => (IDictionary<string, object?>)r)
            .Select(r => new Dictionary<string, object?> { ["label"] = r["label"], ["value"] = r["value"] })
            .ToList<object>();

        return new WidgetQueryResult
        {
            Type = request.ChartType is "line" or "kpi" or "table" ? request.ChartType : (request.ChartType ?? "bar"),
            Title = request.Title ?? metricCol.Name,
            Data = rows, XKey = "label", YKey = "value",
            Source = $"من جدول {table.Table}. تم تجميع {aggregation.ToUpperInvariant()}({metricCol.Name}) حسب {dimensionCol.Name}{filterNote}.",
            Query = request,
        };
    }

    private async Task<WidgetQueryResult> BuildKpiWidgetAsync(
        System.Data.Common.DbConnection connection, TableSchema table, string tableRef, WidgetQueryRequest request,
        string aggExpr, string aggregation, TableColumn metricCol, string where, DynamicParameters parameters,
        string filterNote, CancellationToken ct)
    {
        var sql = $"SELECT {aggExpr} AS value FROM {tableRef}{where}";
        var value = await connection.ExecuteScalarAsync<double?>(new CommandDefinition(sql, parameters, commandTimeout: QueryCommandTimeoutSeconds, cancellationToken: ct)) ?? 0;

        var data = new List<object> { new Dictionary<string, object?> { ["label"] = request.Title ?? metricCol.Name, ["value"] = value } };
        var periodNote = where.Length > 0 && filterNote.Length == 0 ? " للفترة المحددة" : "";

        return new WidgetQueryResult
        {
            Type = "kpi",
            Title = request.Title ?? metricCol.Name,
            Data = data,
            Source = $"من جدول {table.Table}. تم حساب {aggregation.ToUpperInvariant()}({metricCol.Name}){periodNote}{filterNote}.",
            Query = request,
        };
    }

    // ---- helpers ----

    private static bool IsNumeric(string sqlType) => NumericSqlTypes.Contains(BaseType(sqlType));
    private static bool IsDate(TableColumn c) => DateSqlTypes.Contains(BaseType(c.SqlType)) || DateNameHint.IsMatch(c.Name);
    private static string BaseType(string sqlType) => sqlType.Split('(')[0].Trim();

    private static TableColumn? FindColumn(TableSchema table, string name) =>
        table.Columns.FirstOrDefault(c => string.Equals(c.Name, name, StringComparison.OrdinalIgnoreCase));

    private static int Cap(int? requested, int fallback) => requested is > 0 and <= 100 ? requested.Value : fallback;

    /// <summary>اقتباس معرّف بحسب المزوّد — للمسارات التي تبني SQL خارج هذه الخدمة (تصحيح الأعمدة).</summary>
    public string QuoteIdentifier(string identifier) => Quote(identifier);

    private static string Quote(string identifier) => $"[{identifier.Replace("]", "]]")}]";

    private string PeriodExpr(string dateColName, string granularity)
    {
        var col = Quote(dateColName);
        return granularity switch
        {
            "day" => $"FORMAT({col}, 'yyyy-MM-dd')",
            "week" => $"FORMAT({col}, 'yyyy') + '-W' + RIGHT('0' + CAST(DATEPART(ISO_WEEK, {col}) AS VARCHAR(2)), 2)",
            _ => $"FORMAT({col}, 'yyyy-MM')",
        };
    }

    private static string GranularityArabic(string granularity) => granularity switch
    {
        "day" => "يوميًا", "week" => "أسبوعيًا", _ => "شهريًا",
    };

    /// <summary>
    /// Anchors every relative range ("this month", "last 3 months"...) to the latest date
    /// actually present in the column — not real-world "today" — matching the same time
    /// semantics the chat agent's system prompt uses, so the two paths never disagree about
    /// what "this month" means for data that stopped updating a while ago.
    /// </summary>
    private string BuildTimeRangeFilter(string tableRef, string col, string range, string? customFrom, string? customTo)
    {
        return range switch
        {
            "this_month" => $"FORMAT({col}, 'yyyy-MM') = (SELECT FORMAT(MAX({col}), 'yyyy-MM') FROM {tableRef})",
            "last_month" => $"FORMAT({col}, 'yyyy-MM') = (SELECT FORMAT(DATEADD(month, -1, MAX({col})), 'yyyy-MM') FROM {tableRef})",
            "last_3_months" => $"{col} >= (SELECT DATEADD(month, -3, MAX({col})) FROM {tableRef})",
            "last_6_months" => $"{col} >= (SELECT DATEADD(month, -6, MAX({col})) FROM {tableRef})",
            "this_year" => $"YEAR({col}) = (SELECT YEAR(MAX({col})) FROM {tableRef})",
            "custom" => BuildCustomRangeFilter(col, customFrom, customTo),
            _ => throw new WidgetQueryValidationException("الفترة الزمنية غير مدعومة."),
        };
    }

    private static string BuildCustomRangeFilter(string col, string? customFrom, string? customTo)
    {
        var from = ParseDateLiteral(customFrom) ?? throw new WidgetQueryValidationException("تاريخ البداية غير صحيح.");
        var to = ParseDateLiteral(customTo) ?? throw new WidgetQueryValidationException("تاريخ النهاية غير صحيح.");
        return $"{col} BETWEEN '{from}' AND '{to} 23:59:59'";
    }

    // Re-parsed and re-formatted from a validated DateTime — never the raw client string —
    // before it is embedded as a SQL literal.
    private static string? ParseDateLiteral(string? raw) =>
        !string.IsNullOrWhiteSpace(raw) &&
        DateTime.TryParse(raw, CultureInfo.InvariantCulture, DateTimeStyles.None, out var d)
            ? d.ToString("yyyy-MM-dd", CultureInfo.InvariantCulture)
            : null;
}
