namespace ChatToDashboard.Api.Templates;

/// <summary>
/// بيانات توضيحية لصفحة بيانات نموذج («ابنِ بأرقام توضيحية»): صفوف تُكتب في جداول اللوحة المكتوبة يدويًا فتُحسب منها كل
/// العناصر بجمل النموذج نفسها، ثم يعدّلها المستخدم من صفحة البيانات أو يستبدلها ببياناته. حتمية (البذرة من معرّف النموذج):
/// القيم المعتمدة للعمود تُستخدم كما هي، والعمود المفتاح فريد في جدوله ومشترك بالاسم مع الجداول الأخرى (فتعمل الروابط بينها)،
/// والأعمدة النصية الحرّة بالاسم نفسه تأخذ المجموعة نفسها من القيم في كل الجداول. الأرقام من نطاق يناسب اسم العمود، والتواريخ
/// في آخر 12 شهرًا (وتاريخ الانتهاء بعد تاريخ البدء في الصف نفسه). لا أسماء أشخاص ولا جهات حقيقية: «المشروع أ»، «القسم ب»…
/// </summary>
public static class TemplateSampleData
{
    private static readonly string[] Letters = { "أ", "ب", "ج", "د", "هـ", "و", "ز", "ح" };

    public static Dictionary<string, List<Dictionary<string, object?>>> Generate(TemplateDataContract contract, DateTime? today = null)
    {
        var rnd = new Random(StableSeed(contract.Id));
        var end = (today ?? DateTime.Today).Date;
        // مجموعات المفاتيح: كل عمود مفتاح في جدوله يُعرَّف هنا أولًا ليستخدمه الجدول الآخر بالاسم نفسه
        var keyPools = new Dictionary<string, List<string>>(StringComparer.Ordinal);
        var tableRows = contract.Tables.ToDictionary(t => t.Key, t => RowsFor(t, contract));
        foreach (var t in contract.Tables)
            // مُعرِّف حقيقي فقط: جدول بعمود مفتاح واحد نصي/رقمي. المفتاح المركّب (الشهر + المنطقة) قيمه عادية مشتركة بالاسم.
            foreach (var col in t.Columns.Where(c => c.Key && c.Type != "date" && t.Columns.Count(x => x.Key) == 1))
                if (!keyPools.ContainsKey(col.Name))
                    keyPools[col.Name] = Enumerable.Range(1, tableRows[t.Key]).Select(i => $"{Prefix(t, col)}-{i:000}").ToList();
        var textPools = new Dictionary<string, List<string>>(StringComparer.Ordinal);
        // القيم التي تقارنها جمل العناصر بكل عمود (مثل «الجنسية = N'سعودي'») تدخل قيمه حتى لا تخرج الرسوم بفئة واحدة
        var terms = DashboardData.ContractValues.Terms(contract);

        var result = new Dictionary<string, List<Dictionary<string, object?>>>();
        foreach (var t in contract.Tables)
        {
            var rows = new List<Dictionary<string, object?>>();
            for (var i = 0; i < tableRows[t.Key]; i++)
            {
                var row = new Dictionary<string, object?>();
                DateTime? start = null;
                foreach (var col in t.Columns)
                {
                    object? v;
                    if (col.Key && keyPools.TryGetValue(col.Name, out var own) && IsOwner(contract, t, col))
                        v = own[i % own.Count];
                    else if (keyPools.TryGetValue(col.Name, out var shared))
                        v = shared[rnd.Next(shared.Count)];
                    else if (col.Type == "date" && Has(col.Name, "الشهر", "شهر")) v = new DateTime(end.Year, end.Month, 1).AddMonths(-(i % 12)); // شهري: أول كل شهر
                    else if (col.Type == "date" && col.Key) v = end.AddDays(-(i % 60)); // يومي (صف لكل يوم وفئة): آخر 60 يومًا
                    else if (col.Type == "number") v = Number(col.Name, rnd);
                    else if (col.Type == "date" && Has(col.Name, "ميلاد")) v = end.AddYears(-(22 + rnd.Next(38))).AddDays(-rnd.Next(365));
                    else if (col.Type == "date" && Has(col.Name, "تعيين", "التحاق", "انضمام", "توظيف")) v = end.AddDays(-rnd.Next(365 * 15));
                    else if (col.Type == "date")
                    {
                        var isEnd = Has(col.Name, "انتهاء", "إغلاق", "اغلاق", "تسليم", "إنجاز", "نهاية", "استحقاق");
                        var d = isEnd && start is { } s ? s.AddDays(10 + rnd.Next(110)) : end.AddDays(-rnd.Next(365));
                        if (d > end && !Has(col.Name, "مخطط", "مستهدف", "استحقاق")) d = end;
                        if (!isEnd) start ??= d;
                        v = d;
                    }
                    else if (col.Values is { Count: > 0 }) v = Weighted(col.Values, rnd);
                    else if (terms.TryGetValue((t.Key, col.Name), out var used) && used.Count > 0)
                        v = Weighted(used.Concat(new[] { $"{Stem(col.Name)} أخرى" }).ToList(), rnd);
                    else
                    {
                        if (!textPools.TryGetValue(col.Name, out var pool))
                            textPools[col.Name] = pool = Letters.Take(Math.Min(Letters.Length, 4 + Math.Abs(StableSeed(col.Name) % 3)))
                                .Select(l => $"{Stem(col.Name)} {l}").ToList();
                        v = pool[rnd.Next(pool.Count)];
                    }
                    row[col.Name] = v;
                }
                rows.Add(row);
            }
            result[t.Key] = rows;
        }
        return result;
    }

    /// <summary>عدد الصفوف: جدول يُعرِّف مفتاحًا يستخدمه غيره (جدول رئيسي) أقل، وجدول الحركات أكثر.</summary>
    private static int RowsFor(TemplateDataTable t, TemplateDataContract c)
    {
        if (t.Columns.Count(x => x.Key) > 1)
            return t.Columns.Any(x => x.Key && x.Type == "date" && !Has(x.Name, "الشهر", "شهر")) ? 240 : 48; // يوم × فئة، أو شهر × فئة
        var referenced = t.Columns.Any(col => col.Key && c.Tables.Any(o => o != t && o.Columns.Any(x => x.Name == col.Name)));
        return referenced ? 24 : 160;
    }

    /// <summary>الجدول «المالك» للمفتاح: أول جدول يعلّمه مفتاحًا.</summary>
    private static bool IsOwner(TemplateDataContract c, TemplateDataTable t, TemplateDataColumn col) =>
        c.Tables.First(x => x.Columns.Count(y => y.Key) == 1 && x.Columns.Any(y => y.Key && y.Name == col.Name)) == t;

    private static string Prefix(TemplateDataTable t, TemplateDataColumn col)
    {
        var letters = new string(t.Key.Where(char.IsLetter).Take(3).ToArray()).ToUpperInvariant();
        return letters.Length == 0 ? "ID" : letters;
    }

    private static string Stem(string name)
    {
        foreach (var p in new[] { "اسم ", "رقم ", "نوع " }) if (name.StartsWith(p)) return name[p.Length..];
        return name;
    }

    private static object Number(string name, Random rnd)
    {
        if (Has(name, "نسبة", "معدل", "%", "٪", "نسبه")) return Math.Round(20 + rnd.NextDouble() * 78, 1);
        if (Has(name, "تقييم", "رضا")) return Math.Round(2.5 + rnd.NextDouble() * 2.5, 1);
        if (Has(name, "درجة", "مؤشر")) return Math.Round(40 + rnd.NextDouble() * 60, 1);
        if (Has(name, "ميزانية", "قيمة", "تكلفة", "تكاليف", "إيراد", "ايراد", "مبلغ", "سعر", "راتب", "مبيعات", "إنفاق", "انفاق", "ربح", "دخل", "مصروف"))
            return Math.Round((5_000 + rnd.NextDouble() * 495_000) / 100) * 100;
        if (Has(name, "العمر", "عمر ")) return (double)(22 + rnd.Next(38));
        if (Has(name, "سنوات", "سنة")) return (double)rnd.Next(26);
        if (Has(name, "أشهر", "اشهر", "شهور", "الشهر")) return (double)(1 + rnd.Next(36));
        if (Has(name, "ساعات", "ساعة")) return (double)(4 + rnd.Next(160));
        if (Has(name, "أيام", "ايام", "مدة", "يوم")) return (double)(1 + rnd.Next(60));
        if (Has(name, "عدد", "كمية", "الكمية")) return (double)(1 + rnd.Next(120));
        return (double)(1 + rnd.Next(1000));
    }

    /// <summary>القيم المعتمدة بأوزان متناقصة (الأولى أكثر شيوعًا) حتى لا تتساوى الرسوم.</summary>
    private static string Weighted(IReadOnlyList<string> values, Random rnd)
    {
        var total = values.Count * (values.Count + 1) / 2;
        var pick = rnd.Next(total);
        for (var i = 0; i < values.Count; i++)
        {
            pick -= values.Count - i;
            if (pick < 0) return values[i];
        }
        return values[^1];
    }

    private static bool Has(string s, params string[] keys) => keys.Any(k => s.Contains(k, StringComparison.OrdinalIgnoreCase));

    private static int StableSeed(string s)
    {
        unchecked
        {
            var h = 17;
            foreach (var ch in s) h = h * 31 + ch;
            return h;
        }
    }
}
