namespace ChatToDashboard.Api.Templates;

/// <summary>
/// نموذج «تحليلات إدارة المشاريع» (<c>pl-project-management-analytics</c>، فئة المشاريع، 3 صفحات) في «لوحات المتابعة»:
/// الميزانية والساعات المخططة مقابل الفعلية وانحرافاتها، أداء التسليم والكفاءة، وتتبع المشاريع بحسب المخاطر والحالة
/// بجدول تفصيلي على مستوى المهمة. مكتوب يدويًا هنا (كلوحة أداء المتجر) لا في <see cref="BuiltinDashboardsGenerated"/>،
/// ومدخله المطابق للمعاينة في آخر wwwroot/js/dash-library.js بالعناوين والصفحات نفسها حرفيًا، وصفحة بياناته في
/// Templates/Contracts/pl-project-management-analytics.json (جدولان: مهام من إدارة المشاريع وتكاليفها من المالية، مربوطان برقم المهمة).
/// </summary>
public static class BuiltinDashboardsProjectAnalytics
{
    private const string Overview = "نظرة عامة";
    private const string Delivery = "أداء المشاريع والتسليم";
    private const string Tracking = "تتبع المشاريع";

    public static readonly IReadOnlyList<BuiltinDashboardTemplate> Items = new[]
    {
        new BuiltinDashboardTemplate("pl-project-management-analytics", "a", "projects", "تحليلات إدارة المشاريع", false,
            "الميزانية والساعات المخططة مقابل الفعلية وانحرافاتها حسب الربع والقسم والمشروع، وأداء التسليم في الموعد وكفاءة الوقت " +
            "والمهام، وتتبع المشاريع بمستوى المخاطر والحالة مع جدول تفصيلي للمهام.",
            Array.Empty<string>(),
            new[]
            {
                new BuiltinDashboardWidgetSpec("kpi", "الميزانية الفعلية", Page: Overview),
                new BuiltinDashboardWidgetSpec("kpi", "الميزانية المخططة", Page: Overview),
                new BuiltinDashboardWidgetSpec("kpi", "نسبة انحراف التكلفة", Page: Overview),
                new BuiltinDashboardWidgetSpec("kpi", "انحراف التكلفة", Page: Overview),
                new BuiltinDashboardWidgetSpec("kpi", "الساعات الفعلية", Page: Overview),
                new BuiltinDashboardWidgetSpec("kpi", "الساعات المخططة", Page: Overview),
                new BuiltinDashboardWidgetSpec("kpi", "نسبة انحراف الوقت", Page: Overview),
                new BuiltinDashboardWidgetSpec("kpi", "انحراف الوقت", Page: Overview),
                new BuiltinDashboardWidgetSpec("bar", "الميزانية المخططة مقابل الفعلية حسب الربع", Page: Overview),
                new BuiltinDashboardWidgetSpec("bar", "الميزانية مقابل التكلفة الفعلية حسب القسم", Page: Overview),
                new BuiltinDashboardWidgetSpec("bar", "الميزانية مقابل التكلفة الفعلية حسب المشروع", Page: Overview),
                new BuiltinDashboardWidgetSpec("pie", "عدد المشاريع حسب الحالة", Page: Overview),
                new BuiltinDashboardWidgetSpec("pie", "عدد المشاريع حسب مستوى المخاطر", Page: Overview),
                new BuiltinDashboardWidgetSpec("kpi", "نسبة التسليم في الموعد", Page: Delivery),
                new BuiltinDashboardWidgetSpec("kpi", "نسبة كفاءة الوقت", Page: Delivery),
                new BuiltinDashboardWidgetSpec("kpi", "درجة كفاءة المهام", Page: Delivery),
                new BuiltinDashboardWidgetSpec("kpi", "نسبة انحراف التكلفة", Page: Delivery),
                new BuiltinDashboardWidgetSpec("radial-gauge", "درجة كفاءة مديري المشاريع", Page: Delivery),
                new BuiltinDashboardWidgetSpec("bar", "الساعات المخططة مقابل الفعلية سنويًا", Page: Delivery),
                new BuiltinDashboardWidgetSpec("bar", "الساعات المخططة مقابل الفعلية حسب المشروع", Page: Delivery),
                new BuiltinDashboardWidgetSpec("bar", "الساعات المخططة مقابل الفعلية حسب القسم", Page: Delivery),
                new BuiltinDashboardWidgetSpec("pie", "المهام حسب الحالة", Page: Delivery),
                new BuiltinDashboardWidgetSpec("pie", "المهام حسب الأولوية", Page: Delivery),
                new BuiltinDashboardWidgetSpec("kpi", "الميزانية الفعلية", Page: Tracking),
                new BuiltinDashboardWidgetSpec("kpi", "الميزانية المخططة", Page: Tracking),
                new BuiltinDashboardWidgetSpec("kpi", "نسبة انحراف التكلفة", Page: Tracking),
                new BuiltinDashboardWidgetSpec("kpi", "الساعات الفعلية", Page: Tracking),
                new BuiltinDashboardWidgetSpec("kpi", "الساعات المخططة", Page: Tracking),
                new BuiltinDashboardWidgetSpec("kpi", "نسبة انحراف الوقت", Page: Tracking),
                new BuiltinDashboardWidgetSpec("pie", "المشاريع حسب مستوى المخاطر", Page: Tracking),
                new BuiltinDashboardWidgetSpec("bar", "الميزانية المخططة مقابل الفعلية حسب حالة المشروع", Page: Tracking),
                new BuiltinDashboardWidgetSpec("table", "تفاصيل مهام المشاريع", Page: Tracking),
            },
            "ابنِ «تحليلات إدارة المشاريع» من {{sources}}، وتتكون من 3 صفحات بالعناصر التالية:\n{{widgets}}\n" +
            "- الهدف: متابعة الميزانية والساعات المخططة مقابل الفعلية وانحرافاتها، وأداء التسليم والكفاءة، والمشاريع بحسب الحالة والمخاطر.\n" +
            "- المصدر سجلان على مستوى المهمة يُربطان برقم المهمة: سجل المهام من نظام إدارة المشاريع (القسم، المشروع، المهمة، حالة المهمة، الأولوية، حالة المشروع، مستوى المخاطر، الدولة، مستوى خبرة الموظف، تواريخ البدء والانتهاء الفعلية، تاريخ الانتهاء المخطط، الساعات المخططة والفعلية)، وتكاليف المهام من المالية (الميزانية المخططة والفعلية لكل مهمة). اشتق كل العناصر منهما بالتجميع حتى تبقى الأرقام متسقة بين الصفحات.\n" +
            "- انحراف التكلفة = الفعلية − المخططة، ونسبته = الانحراف ÷ المخططة × 100؛ وانحراف الوقت بالساعات بالطريقة نفسها.\n" +
            "- التسليم في الموعد = المهام المكتملة التي انتهت فعليًا في تاريخها المخطط أو قبله ÷ المهام المكتملة؛ كفاءة الوقت = الساعات المخططة ÷ الفعلية × 100؛ درجة كفاءة المهام = المهام المكتملة ÷ كل المهام × 100؛ ودرجة كفاءة مديري المشاريع متوسط النسب الثلاث (وتُقصر كفاءة الوقت على 100).\n" +
            "- عدد المشاريع حسب الحالة والمخاطر يعدّ المشاريع المميزة لا المهام.\n" +
            "- «تفاصيل مهام المشاريع» جدول بالأعمدة: القسم، المشروع، المهمة، حالة المهمة، الأولوية، تاريخ البدء الفعلي، تاريخ الانتهاء الفعلي، المدة بالأيام، حالة المشروع، مستوى المخاطر، الميزانية الفعلية، الميزانية المخططة، انحراف التكلفة ونسبته.\n" +
            "- الميزانية رقم من بياناتك لا يُحسب من الساعات؛ إن غاب عمودها فاعرض عناصرها noData بسببه.\n" +
            "- اعرض القيم المالية بعملة مصادر البيانات.\n" +
            "- أضف فلاتر أعلى اللوحة: الدولة، سنة الانتهاء المخطط، مستوى خبرة الموظف.\n" +
            "- إذا لم يتوفر عمود مطلوب في المصادر، اسأل المستخدم بدل الافتراض."),
    };
}
