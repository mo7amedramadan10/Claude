using System.Diagnostics;
using ChatToDashboard.Api.Data;
using Microsoft.Data.SqlClient;
using Microsoft.Extensions.Configuration;
using Xunit;

namespace ChatToDashboard.Api.Tests;

/// <summary>فتح الاتصال يعيد المحاولة مرتين عند تعذّر مؤقت (منفذ مغلق هنا) ثم يرمي الخطأ الأصلي.</summary>
public class DataStoreRetryTests
{
    [Fact]
    public async Task OpenConnection_RetriesTransientFailures_ThenThrows()
    {
        var config = new ConfigurationBuilder().AddInMemoryCollection(new Dictionary<string, string?>
        {
            ["ConnectionStrings:DataDb"] = "Server=127.0.0.1,1;Database=x;User Id=sa;Password=x;Connect Timeout=1;Encrypt=False;Pooling=false",
        }).Build();
        var store = new DataStore(config);
        var sw = Stopwatch.StartNew();
        var ex = await Assert.ThrowsAsync<SqlException>(() => store.OpenConnectionAsync());
        sw.Stop();
        Assert.True(DataStore.IsTransientConnectError(ex), $"رقم الخطأ {ex.Number} {ex.InnerException?.GetType()} {ex.InnerException?.InnerException?.GetType()} {ex.Message}");
        Assert.True(sw.Elapsed >= TimeSpan.FromSeconds(3.5), $"لم يُعد المحاولة: {sw.Elapsed}");
    }
}
