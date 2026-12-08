using ChatToDashboard.Api.Data;
using ChatToDashboard.Api.Widgets;
using Dapper;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>فلاتر المدى (تاريخ/رقم) في المسار الحتمي — WidgetQueryService.RangeClause.</summary>
public class RangeFilterTests
{
    private static readonly TableSchema Table = new("t", new[]
    {
        new TableColumn("تاريخ الطلب", "date"), new TableColumn("القيمة", "decimal(18,2)"), new TableColumn("الشهر", "nvarchar(50)"),
    });

    private static (string Clause, string Note)? Run(string field, string? from, string? to, out DynamicParameters ps)
    {
        ps = new DynamicParameters(); var p = 0;
        return WidgetQueryService.RangeClause(Table, new FilterCondition { Field = field, From = from, To = to }, ps, ref p);
    }

    [Fact]
    public void DateRange_InclusiveEnd_AsNextDayExclusive()
    {
        var r = Run("تاريخ الطلب", "2026-02-01", "2026-03-31", out var ps);
        Assert.NotNull(r);
        Assert.Contains("TRY_CONVERT(date, [تاريخ الطلب]) >= @wf0", r!.Value.Clause);
        Assert.Contains("TRY_CONVERT(date, [تاريخ الطلب]) < @wf1", r.Value.Clause);
        Assert.Equal(new DateTime(2026, 4, 1), ps.Get<DateTime>("wf1"));
    }

    [Fact]
    public void NumericColumn_UsesFloatBounds_AndOpenEnded()
    {
        var r = Run("القيمة", "5000", null, out var ps);
        Assert.Equal("(TRY_CONVERT(float, [القيمة]) >= @wf0)", r!.Value.Clause);
        Assert.Equal(5000d, ps.Get<double>("wf0"));
    }

    [Fact]
    public void TextColumnWithDates_TreatedAsDate()
    {
        var r = Run("الشهر", "2026-01-01", null, out _);
        Assert.Contains("TRY_CONVERT(date, [الشهر])", r!.Value.Clause);
    }

    [Fact]
    public void InvalidOrEmptyBounds_NoClause_UnknownColumn_Null()
    {
        Assert.Null(Run("تاريخ الطلب", "garbage", "x", out _));
        Assert.Null(Run("تاريخ الطلب", "", null, out _));
        Assert.Null(Run("غير موجود", "2026-01-01", null, out _));
    }
}
