using System.Text;
using System.Text.Json.Serialization;

namespace ChatToDashboard.Api.Freeform;

/// <summary>قسم في نموذج تصميم حر: عنوانه، وهل يُملأ من بيانات المشروع.</summary>
/// <summary>قسم في نموذج تصميم حر؛ <c>Type</c> اختياري (kpi/bar/line/donut/table/funnel/heat/interactive) لنماذج اللوحات المحوَّلة من كتالوج اللوحات.</summary>
public sealed record FreeformTemplateSection([property: JsonPropertyName("title")] string Title, [property: JsonPropertyName("needsData")] bool NeedsData = false, [property: JsonPropertyName("type")] string? Type = null)
{
    /// <summary>العنوان الإنجليزي (من <see cref="FreeformTemplateI18n"/>؛ null بلا ترجمة).</summary>
    [JsonPropertyName("titleEn")] public string? TitleEn { get; init; }
}

/// <summary>
/// نموذج جاهز لصفحة «تصميم حر» من نوع معيّن (مستند/شرائح/تصميم/لوحة/حركة). النموذج ليس HTML محفوظًا بل
/// موجز بنيوي يُرفق بطلب المستخدم ليبني الموديل الصفحة عليه: الأقسام بترتيبها، وتعليمات الشكل.
/// <c>Sketch</c> رسم تخطيطي للمصغّرة في المعرض: صفوف مفصولة بـ <c>/</c> وكتل بـ <c>,</c>
/// (h عنوان، p فقرة، b نقاط، k3 ثلاث بطاقات مؤشرات، c أعمدة، l خط، d دائري، t جدول، i صورة، f نموذج، g بطاقات، n شريط تنقّل، s شريحة، a مشهد).
/// </summary>
public sealed class FreeformTemplate
{
    [JsonPropertyName("key")] public string Key { get; init; } = "";
    [JsonPropertyName("kind")] public string Kind { get; init; } = "design";
    [JsonPropertyName("category")] public string Category { get; init; } = "general";
    /// <summary>مجموعة فرعية لنماذج «تصميم» (نماذج التواصل، الاستبيانات…) — انظر <see cref="FreeformFolderTemplates.FormGroups"/>؛ null لغيرها.</summary>
    [JsonPropertyName("group")] public string? Group { get; init; }
    [JsonPropertyName("icon")] public string Icon { get; init; } = "📄";
    [JsonPropertyName("name")] public string Name { get; init; } = "";
    [JsonPropertyName("description")] public string Description { get; init; } = "";
    [JsonPropertyName("sketch")] public string Sketch { get; init; } = "h/p";
    [JsonPropertyName("sections")] public IReadOnlyList<FreeformTemplateSection> Sections { get; init; } = Array.Empty<FreeformTemplateSection>();
    [JsonPropertyName("brief")] public string Brief { get; init; } = "";
    /// <summary>نموذج مرفوع من ملف (مخصص للمشروع) لا من الكتالوج الثابت.</summary>
    [JsonPropertyName("custom")] public bool Custom { get; init; }
    /// <summary>نموذج محوَّل من كتالوج لوحات المتابعة (مفتاحه <c>d:</c>) — انظر <see cref="FreeformDashboardTemplates"/>.</summary>
    [JsonPropertyName("dashboard")] public bool Dashboard { get; init; }
    /// <summary>نموذج صفحة جاهزة: مسار ملف HTML كامل تحت wwwroot (مثل <c>templates/freeform/x.html</c>). «استخدم هذا النموذج» ينشئ
    /// التصميم من الملف فورًا بلا موديل ثم يُعدَّل نصيًا أو بالمحادثة؛ المعاينة في المعرض تعرض الصفحة نفسها.</summary>
    [JsonPropertyName("page")] public string? Page { get; init; }
    /// <summary>النسخة الإنجليزية (LTR) من صفحة النموذج الجاهز إن وُجدت.</summary>
    [JsonPropertyName("pageEn")] public string? PageEn { get; init; }
    /// <summary>الاسم والوصف بالإنجليزية: من جدول <see cref="FreeformTemplateI18n"/> للنماذج الثابتة، ومن <c>template.json</c> لنماذج المجلدات.</summary>
    [JsonPropertyName("nameEn")] public string? NameEn { get; init; }
    [JsonPropertyName("descriptionEn")] public string? DescriptionEn { get; init; }
    /// <summary>هل للنموذج ترجمة إنجليزية كاملة (اسم ووصف وكل الأقسام) فتُعرض معاينته بالإنجليزية.</summary>
    [JsonPropertyName("hasEn")] public bool HasEn => NameEn is not null && Sections.Count > 0 && Sections.All(s => s.TitleEn is not null);
    [JsonPropertyName("sourceFile")] public string? SourceFile { get; init; }
    [JsonPropertyName("createdByUserId")] public string? CreatedByUserId { get; init; }
    [JsonPropertyName("createdAt")] public DateTime? CreatedAt { get; init; }
    /// <summary>محتوى نصي مرجعي من الملف المرفوع يُرفق بنظام الموديل؛ لا يُرسل للواجهة.</summary>
    [JsonIgnore] public string? Content { get; init; }
    /// <summary>صلاحية نموذج الشرائح الجاهز لتحويل لوحة متابعة إليه (من <see cref="FreeformSlideRoles"/>)؛ null لغير الشرائح أو لنموذج لم يُصنَّف.</summary>
    [JsonPropertyName("dashFit")] public SlideTemplateFit? DashFit => Kind == "slides" && Page is not null ? FreeformSlideRoles.Fit(Key) : null;
    [JsonPropertyName("dataSections")] public int DataSections => Sections.Count(s => s.NeedsData);
    [JsonPropertyName("total")] public int Total => Sections.Count;
}

/// <summary>كتالوج نماذج تصميم حر الثابت (المفاتيح ثابتة: تُحفظ في <c>FreeformDesigns.TemplateKey</c>؛ الإضافة آمنة وإعادة التسمية تكسر المحفوظ).</summary>
public static class FreeformTemplates
{
    private static FreeformTemplateSection S(string t, bool d = false) => new(t, d);
    private static FreeformTemplate T(string key, string kind, string cat, string icon, string name, string desc, string sketch, string brief, params FreeformTemplateSection[] sections)
        => new() { Key = key, Kind = kind, Category = cat, Icon = icon, Name = name, Description = desc, Sketch = sketch, Brief = brief, Sections = sections };

    /// <summary>النماذج المكتوبة في الكود.</summary>
    /// <summary>مجموعة كل نموذج «تصميم» مكتوب في الكود ضمن مجموعات الاستمارات (<see cref="FreeformFolderTemplates.FormGroups"/>).</summary>
    private static readonly Dictionary<string, string> BuiltinGroups = new(StringComparer.Ordinal)
    {
        ["ds-landing"] = "pages", ["ds-profile"] = "pages", ["ds-timeline"] = "pages", ["ds-faq"] = "pages", ["ds-catalog"] = "pages",
        ["ds-form"] = "support", ["ds-entry-request"] = "support", ["ds-entry-survey"] = "surveys",
        ["ds-entry-log"] = "intake", ["ds-entry-attendance"] = "events",
    };

    public static readonly IReadOnlyList<FreeformTemplate> Builtin = WithEnglish(new[]
    {
        // ---------- مستند ----------
        T("doc-memo", "doc", "mgmt", "📝", "مذكرة داخلية", "مذكرة رسمية بموضوع وخلفية وتوصية وإجراء مطلوب", "h/p/p/b/p",
            "ورقة رسمية: ترويسة بالجهة والتاريخ والمرجع، ثم الأقسام بعناوين واضحة، وفقرات قصيرة، وخاتمة بالإجراء المطلوب ومن يعتمده.",
            S("الموضوع والترويسة"), S("الخلفية"), S("التحليل والخيارات"), S("التوصية"), S("الإجراء المطلوب والاعتماد")),
        T("doc-report", "doc", "mgmt", "📊", "تقرير أداء دوري", "ملخص تنفيذي ومؤشرات من بياناتك وتحليل وتوصيات", "h/k3/c,p/t/b",
            "تقرير بصفحات: ملخص تنفيذي في صندوق مميّز، بطاقات مؤشرات بأرقام من بيانات المشروع، رسم SVG للاتجاه، جدول تفصيلي، ثم توصيات مرقّمة.",
            S("الملخص التنفيذي"), S("المؤشرات الرئيسية", true), S("اتجاه الفترة", true), S("التفاصيل بالجدول", true), S("التوصيات والخطوات التالية")),
        T("doc-minutes", "doc", "mgmt", "🗒️", "محضر اجتماع", "الحضور وجدول الأعمال والقرارات وبنود المتابعة القابلة للتعديل", "h/t/b/b",
            "محضر: جدول الحضور، جدول الأعمال مرقّمًا، القرارات في صناديق، وبنود المتابعة قائمة مهام قابلة للتعديل تُحفظ عبر jeem.store (المسؤول والموعد).",
            S("بيانات الاجتماع والحضور"), S("جدول الأعمال"), S("المناقشات والقرارات"), S("بنود المتابعة (قابلة للتعديل)")),
        T("doc-proposal", "doc", "sales", "💼", "مقترح وعرض سعر", "نبذة ونطاق وجدول زمني وتكلفة وشروط", "h/p/b/t/t",
            "مقترح تجاري أنيق: غلاف بالعنوان والعميل، نبذة، نطاق العمل بنقاط، جدول زمني بمراحل، جدول تكلفة بإجمالي، شروط وصلاحية العرض، وتوقيع.",
            S("الغلاف والنبذة"), S("نطاق العمل"), S("الجدول الزمني"), S("التكلفة"), S("الشروط والاعتماد")),
        T("doc-policy", "doc", "hr", "📜", "سياسة أو إجراء", "الغرض والنطاق والتعريفات والخطوات والمسؤوليات", "h/p/b/t",
            "وثيقة سياسة بترقيم هرمي (1، 1.1…)، جدول تعريفات، خطوات الإجراء مرقّمة، جدول مسؤوليات (RACI مبسّط)، وسجل الإصدارات.",
            S("الغرض والنطاق"), S("التعريفات"), S("الإجراء خطوة بخطوة"), S("المسؤوليات"), S("سجل الإصدارات")),
        T("doc-onepager", "doc", "general", "📄", "ملخص صفحة واحدة", "أهم الأرقام والنقاط في صفحة واحدة للطباعة", "h/k3/p,b/c",
            "صفحة واحدة A4 كثيفة ومنظّمة: عنوان كبير، 3–4 أرقام بارزة، عمودان (الوضع/النقاط)، رسم صغير، وخلاصة في الأسفل. تُطبع في صفحة واحدة.",
            S("العنوان والسياق"), S("الأرقام البارزة", true), S("الوضع الحالي والنقاط"), S("الخلاصة")),

        // ---------- شرائح ----------
        new()
        {
            Key = "sl-corporate-blue", Kind = "slides", Category = "mgmt", Icon = "🏢", Name = "الأزرق المؤسسي — عرض جاهز",
            Description = "خمس شرائح جاهزة بنسق مؤسسي أزرق (خلاصات، خارطة طريق، نموذج تشغيل، محرّكات نمو، أداء برسم) تُفتح فورًا وتُعدَّل نصيًا أو بالمحادثة",
            Sketch = "s/s/s/s", Page = "templates/freeform/corporate-blue.html", PageEn = "templates/freeform/corporate-blue.en.html",
            Brief = "صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط (الألوان، الكتل المائلة، أماكن الصور .photo-ph، الشبكات) "
                  + "وغيّر النصوص والأرقام فقط ما لم يطلب المستخدم غير ذلك؛ أرقام الرسم في الشريحة الخامسة في كتلة JSON بالمعرّف chart-data فعدّلها هناك (من query_data إن طُلبت بيانات حقيقية). "
                  + "لإضافة شريحة انسخ أقرب شريحة بنيةً وأبقِ التنقّل كما هو.",
            Sections = new[] { S("أبرز الخلاصات"), S("خارطة الطريق الاستراتيجية"), S("نموذج التشغيل"), S("محرّكات نمو الأعمال"), S("نظرة على الأداء (رسم أعمدة)", true) },
        },

        // ---------- تصميم ----------
        T("ds-landing", "design", "marketing", "🌐", "صفحة هبوط", "قسم رئيسي وميزات وشهادات وأسئلة ونموذج تواصل", "n/h,i/g/p/f",
            "صفحة هبوط تسويقية: قسم رئيسي بعنوان ونداء إجراء، شريط ثقة، الميزات في بطاقات بأيقونات SVG، كيف يعمل بخطوات، شهادات، أسئلة شائعة قابلة للطي، ونموذج تواصل.",
            S("القسم الرئيسي"), S("الميزات"), S("كيف يعمل"), S("الشهادات"), S("الأسئلة الشائعة"), S("نموذج التواصل")),
        T("ds-form", "design", "ops", "🧾", "نموذج أولي لشاشة طلب", "نموذج تفاعلي بخطوات وتحقق ومراجعة قبل الإرسال", "n/f/f/b",
            "نموذج أولي تفاعلي لشاشة طلب (مثل طلب إجازة أو شراء): خطوات بشريط تقدّم، حقول بتحقق فوري ورسائل خطأ، خطوة مراجعة، وشاشة نجاح. الحالة تُحفظ عبر jeem.store.",
            S("رأس الشاشة والخطوات"), S("بيانات الطلب"), S("التفاصيل والمرفقات"), S("المراجعة والإرسال")),
        T("ds-profile", "design", "projects", "👥", "صفحة تعريفية بمشروع", "الأهداف والفريق والجدول الزمني ومهام قابلة للتعديل", "h/p,i/g/t/b",
            "صفحة تعريفية بمشروع داخلي: نبذة، الأهداف في بطاقات، الفريق ببطاقات أعضاء، جدول زمني كمخطط مراحل، وقائمة مهام قابلة للتعديل عبر jeem.store.",
            S("النبذة"), S("الأهداف"), S("الفريق"), S("الجدول الزمني"), S("المهام (قابلة للتعديل)")),
        T("ds-timeline", "design", "general", "🕒", "خط زمني تفاعلي", "محطات زمنية بتفاصيل تظهر عند النقر", "h/a/p",
            "خط زمني أفقي/رأسي متجاوب بمحطات؛ النقر على محطة يُظهر تفاصيلها في بطاقة، مع تصفية بالفئة، وحركة خفيفة تحترم prefers-reduced-motion.",
            S("العنوان والتصفية"), S("المحطات"), S("تفاصيل المحطة")),
        T("ds-faq", "design", "cx", "❓", "دليل أو أسئلة شائعة", "بحث فوري وأقسام قابلة للطي وجدول محتويات", "n/h/b/b",
            "صفحة دليل/أسئلة شائعة: بحث فوري يصفّي الأسئلة، جدول محتويات جانبي، أقسام قابلة للطي (details/summary)، وزر «هل أفادك؟» يحفظ التقييم محليًا.",
            S("البحث وجدول المحتويات"), S("الأقسام والأسئلة"), S("التواصل للمساعدة")),
        T("ds-catalog", "design", "sales", "🗂️", "كتالوج بطاقات", "شبكة بطاقات بتصفية وفرز وتفاصيل", "n/g/g",
            "معرض/كتالوج: شبكة بطاقات (صورة SVG رمزية، اسم، وسوم، سعر أو قيمة) بتصفية بالوسوم وفرز وبحث، ونافذة تفاصيل عند النقر. البيانات في مصفوفة JS واحدة.",
            S("شريط التصفية والفرز"), S("شبكة البطاقات", true), S("نافذة التفاصيل")),
        T("ds-entry-request", "design", "ops", "📨", "نموذج طلبات", "يستقبل الطلبات ويحفظ كل طلب سجلًا تُبنى عليه لوحة متابعة", "n/f/t",
            "صفحة نموذج طلبات (صيانة، خدمة، شراء): رأس بعنوان وشرح، نموذج بحقول وتحقق فوري، وقائمة «أحدث الطلبات» بحالتها. تحفظ كل إدخال سجلًا مستقلًا بـ jeem.records('الطلبات').add({…}) (ضمّن <script src=\"/js/jeem-page.js\"></script>) بأسماء حقول عربية ثابتة وواضحة: مقدم الطلب، الجهة، نوع الطلب، الأولوية (عالية/متوسطة/منخفضة)، الوصف، الحالة (جديد افتراضيًا)؛ وتعرض أحدث السجلات بـ list({order:'desc'}) وتتحدّث بـ watch، مع رسالة نجاح بعد الإرسال وتعامل مع الأخطاء (sign_in_required ← «سجّل الدخول»، rate_limited ← «حاول بعد قليل»). السجلات تصير جدولًا في «المصادر» تُبنى عليه لوحة متابعة.",
            S("رأس الصفحة والتعليمات"), S("نموذج الطلب"), S("أحدث الطلبات")),
        T("ds-entry-survey", "design", "cx", "📝", "استبيان رأي", "أسئلة تقييم واختيار وتعليق، وكل رد سجل يُحلَّل في لوحة", "n/f/f/b",
            "استبيان رأي بخطوات أو صفحة واحدة: مقدمة قصيرة، أسئلة تقييم من 1 إلى 5 بنجوم أو أزرار، أسئلة اختيار، وتعليق حر، وشاشة شكر. تحفظ كل إدخال سجلًا مستقلًا بـ jeem.records('الردود').add({…}) (ضمّن <script src=\"/js/jeem-page.js\"></script>) بأسماء حقول عربية ثابتة وواضحة: التقييم العام (رقم 1–5)، سهولة الاستخدام (رقم 1–5)، القناة، هل توصي بنا (نعم/لا)، التعليق؛ وتعرض أحدث السجلات بـ list({order:'desc'}) وتتحدّث بـ watch، مع رسالة نجاح بعد الإرسال وتعامل مع الأخطاء (sign_in_required ← «سجّل الدخول»، rate_limited ← «حاول بعد قليل»). السجلات تصير جدولًا في «المصادر» تُبنى عليه لوحة متابعة. لا تعرض ردود الآخرين للزائر؛ اعرض عدد الردود فقط.",
            S("المقدمة"), S("أسئلة التقييم"), S("أسئلة الاختيار والتعليق"), S("الشكر")),
        T("ds-entry-log", "design", "projects", "📒", "سجل متابعة", "تسجيل التحديثات اليومية بالحالة والنسبة، وجدول قابل للتصفية", "n/f/t",
            "سجل متابعة لمشروع أو مبادرة: نموذج إضافة تحديث، وجدول السجلات بتصفية بالحالة وبحث، وإمكانية تعديل حالة سجل (update) وحذفه (remove) لصاحبه. تحفظ كل إدخال سجلًا مستقلًا بـ jeem.records('التحديثات').add({…}) (ضمّن <script src=\"/js/jeem-page.js\"></script>) بأسماء حقول عربية ثابتة وواضحة: البند، المسؤول، الحالة (لم يبدأ/جارٍ/مكتمل/متعثر)، نسبة الإنجاز (رقم 0–100)، الملاحظة، تاريخ الاستحقاق؛ وتعرض أحدث السجلات بـ list({order:'desc'}) وتتحدّث بـ watch، مع رسالة نجاح بعد الإرسال وتعامل مع الأخطاء (sign_in_required ← «سجّل الدخول»، rate_limited ← «حاول بعد قليل»). السجلات تصير جدولًا في «المصادر» تُبنى عليه لوحة متابعة.",
            S("نموذج إضافة تحديث"), S("جدول السجلات والتصفية"), S("ملخص الحالات")),
        T("ds-entry-attendance", "design", "hr", "🗓️", "تسجيل حضور", "تسجيل حضور فعالية أو تدريب بضغطة، وعدّاد الحاضرين", "n/f/k3",
            "صفحة تسجيل حضور لفعالية أو دورة: بطاقة الفعالية (العنوان والتاريخ والمكان)، نموذج قصير لتسجيل الحضور، وعدّاد حيّ للحاضرين. تحفظ كل إدخال سجلًا مستقلًا بـ jeem.records('الحضور').add({…}) (ضمّن <script src=\"/js/jeem-page.js\"></script>) بأسماء حقول عربية ثابتة وواضحة: الاسم، الجهة، البريد، نوع الحضور (حضوري/عن بعد)، الجلسة؛ وتعرض أحدث السجلات بـ list({order:'desc'}) وتتحدّث بـ watch، مع رسالة نجاح بعد الإرسال وتعامل مع الأخطاء (sign_in_required ← «سجّل الدخول»، rate_limited ← «حاول بعد قليل»). السجلات تصير جدولًا في «المصادر» تُبنى عليه لوحة متابعة.",
            S("بطاقة الفعالية"), S("نموذج التسجيل"), S("عدّاد الحاضرين")),

        // ---------- لوحة ----------
        T("db-sales", "dashboard", "sales", "💰", "متابعة المبيعات", "الإيراد والصفقات والاتجاه الشهري والتوزيع", "n/k3/c,l/t",
            "لوحة مبيعات: 4 مؤشرات (الإيراد، الصفقات، متوسط الصفقة، التحويل)، اتجاه شهري خطي، توزيع بالمنطقة/المنتج أعمدة، جدول أفضل العملاء، وفلاتر بالفترة والمنطقة.",
            S("المؤشرات", true), S("الاتجاه الشهري", true), S("التوزيع", true), S("جدول التفاصيل", true)),
        T("db-projects", "dashboard", "projects", "📋", "متابعة المشاريع", "الحالة والإنجاز والمخاطر والمواعيد", "n/k3/c,d/t",
            "لوحة مشاريع: مؤشرات (عدد المشاريع، المتأخرة، نسبة الإنجاز)، توزيع بالحالة دائري بألوان حالة ثابتة مع أيقونة ونص، إنجاز لكل مشروع أعمدة أفقية، وجدول مواعيد.",
            S("المؤشرات", true), S("التوزيع بالحالة", true), S("الإنجاز لكل مشروع", true), S("المواعيد القادمة", true)),
        T("db-finance", "dashboard", "finance", "🏦", "اللوحة المالية", "الإيرادات والمصروفات والهامش والتدفق", "n/k3/l/c,t",
            "لوحة مالية: مؤشرات (الإيراد، المصروفات، الهامش، النقد)، إيراد مقابل مصروفات خطي، المصروفات بالبند أعمدة، وجدول شهري. أرقام بتنسيق عربي وفاصل آلاف.",
            S("المؤشرات", true), S("الإيراد مقابل المصروفات", true), S("المصروفات بالبند", true), S("الجدول الشهري", true)),
        T("db-hr", "dashboard", "hr", "🧑‍💼", "الموارد البشرية", "الموظفون والتوظيف والدوران والحضور", "n/k3/c,d/t",
            "لوحة موارد بشرية: مؤشرات (العدد، التعيينات، الدوران، الغياب)، التوزيع بالإدارة أعمدة، الجنس/الجنسية دائري، وجدول الشواغر.",
            S("المؤشرات", true), S("التوزيع بالإدارة", true), S("التركيبة", true), S("الشواغر والتوظيف", true)),
        T("db-ops", "dashboard", "ops", "⚙️", "العمليات والخدمة", "التذاكر والاستجابة واتفاقيات مستوى الخدمة", "n/k3/l,c/t",
            "لوحة عمليات/خدمة: مؤشرات (التذاكر المفتوحة، زمن الاستجابة، الالتزام بالاتفاقية، الرضا)، اتجاه يومي، التوزيع بالفئة، وجدول التذاكر الحرجة بألوان حالة ثابتة.",
            S("المؤشرات", true), S("الاتجاه اليومي", true), S("التوزيع بالفئة", true), S("التذاكر الحرجة", true)),
        T("db-exec", "dashboard", "mgmt", "🏛️", "لوحة تنفيذية مختصرة", "أهم 6 مؤشرات مع الاتجاه في شاشة واحدة", "n/k3/k3/l",
            "لوحة تنفيذية في شاشة واحدة بلا تمرير على سطح المكتب: 6 بطاقات مؤشرات كبيرة مع تغيّر عن الفترة السابقة وخط مصغّر، ورسم اتجاه واحد. بلا رسوم بمحورين.",
            S("المؤشرات الستة", true), S("اتجاه المؤشر الرئيسي", true)),

        // ---------- حركة ----------
        T("mo-journey", "motion", "ops", "🛤️", "رحلة أو عملية بخطوات", "مشهد يتقدّم خطوة خطوة مع شرح لكل مرحلة", "a/b",
            "20–30 ثانية بمشهد لكل خطوة (jm-scene): مسار SVG يُرسم (data-in=draw) ومحطة الخطوة تظهر مع نص شارح قصير؛ التحكم وشريط الزمن والتكرار يقدّمها محرّك المنصة.",
            S("المشهد"), S("الخطوات"), S("التحكم")),
        T("mo-explainer", "motion", "marketing", "💡", "شرح فكرة أو منتج", "مشكلة ← حل ← فائدة في مشهد متحرك قصير", "a/p",
            "3–4 مشاهد (jm-scene): المشكلة، ثمنها (وقت/تكلفة بأرقام count إن ذُكرت)، الحل، الفائدة؛ عنوان قصير وسطر واحد وأيقونات SVG لكل مشهد. التحكم يقدّمه محرّك المنصة.",
            S("المشكلة"), S("الحل"), S("الفائدة"), S("التحكم")),
        T("mo-stats", "motion", "mgmt", "🔢", "أرقام متحركة", "عدّادات تتصاعد ورسوم تُرسم من بياناتك", "a/k3",
            "مشاهد أرقام: 3–5 عدّادات (data-in=count) بقيمها (من بيانات المشروع عبر query_data أو توضيحية بشارة واضحة) ثم مشهد رسم SVG يُرسم (draw). التحكم يقدّمه محرّك المنصة.",
            S("العدّادات", true), S("الرسم المتحرك", true), S("التحكم")),
        T("mo-timeline", "motion", "general", "📅", "تسلسل زمني متحرك", "محطات تظهر بالتتابع على خط زمني", "a/b",
            "خط زمني متحرك: مشهد لكل مرحلة أو محطتين، الخط يُرسم (draw) والمحطة تظهر بتاريخها ونص قصير. الإيقاف عند أي محطة والإعادة من محرّك المنصة.",
            S("الخط الزمني"), S("المحطات"), S("التحكم")),
        T("mo-intro", "motion", "general", "✨", "مقدمة بالشعار", "ظهور الشعار والاسم والشعار النصي بحركة قصيرة", "a",
            "مقدمة 8–12 ثانية بمشهد أو مشهدين: شعار الجهة (<img data-jeem-logo> بـ data-in=zoom) ثم الاسم والشعار النصي (up) بألوان الهوية. الإعادة من محرّك المنصة.",
            S("المشهد")),
    });

    /// <summary>يلحق بكل قسم عنوانه الإنجليزي من جدول الترجمة (بالترتيب) لتعرضه المعاينة والصفحة التوضيحية بالإنجليزية.</summary>
    private static IReadOnlyList<FreeformTemplate> WithEnglish(FreeformTemplate[] all)
    {
        for (var i = 0; i < all.Length; i++)
        {
            var t = all[i];
            all[i] = new FreeformTemplate
            {
                Key = t.Key, Kind = t.Kind, Category = t.Category, Group = BuiltinGroups.GetValueOrDefault(t.Key), Icon = t.Icon, Name = t.Name, Description = t.Description, Sketch = t.Sketch, Brief = t.Brief,
                Page = t.Page, PageEn = t.PageEn,
                NameEn = FreeformTemplateI18n.NameEn(t.Key), DescriptionEn = FreeformTemplateI18n.DescriptionEn(t.Key),
                Sections = t.Sections.Select((s, j) => s with { TitleEn = FreeformTemplateI18n.SectionEn(t.Key, j) }).ToList(),
            };
        }
        return all;
    }

    private static volatile IReadOnlyList<FreeformTemplate> _all = Builtin;

    /// <summary>كل النماذج: المكتوبة في الكود ثم نماذج المجلدات (<see cref="FreeformFolderTemplates"/>) المسجَّلة عند الإقلاع.</summary>
    public static IReadOnlyList<FreeformTemplate> All => _all;

    /// <summary>يسجّل نماذج المجلدات بعد الثابتة؛ المفتاح المكرر مع نموذج ثابت يُتجاهل (الثابت يغلب).</summary>
    public static void RegisterFolderTemplates(IEnumerable<FreeformTemplate> folder)
    {
        var keys = Builtin.Select(t => t.Key).ToHashSet(StringComparer.Ordinal);
        _all = Builtin.Concat(folder.Where(t => keys.Add(t.Key))).ToList();
    }

    public static FreeformTemplate? Find(string? key) => string.IsNullOrWhiteSpace(key) ? null : All.FirstOrDefault(t => t.Key == key);

    /// <summary>الموجز الذي يُلحق بنظام الموديل عند اختيار نموذج: البنية المطلوبة بترتيبها وتعليمات الشكل.</summary>
    public static string BriefFor(FreeformTemplate t, string? lang = null)
    {
        var en = lang == "en";
        var sb = new StringBuilder();
        sb.AppendLine($"# النموذج المختار: {t.Name}{(en && t.NameEn is not null ? $" / {t.NameEn}" : "")} ({FreeformBuilder.KindLabel(t.Kind)})");
        sb.AppendLine(t.Description + ".");
        sb.AppendLine(en ? "الأقسام المطلوبة بترتيبها (التزم بها وأضف ما يطلبه المستخدم؛ عناوينها في الصفحة بالإنجليزية):" : "الأقسام المطلوبة بترتيبها (التزم بها وأضف ما يطلبه المستخدم):");
        for (var i = 0; i < t.Sections.Count; i++) sb.AppendLine($"{i + 1}. {t.Sections[i].Title}{(en && t.Sections[i].TitleEn is not null ? $" ({t.Sections[i].TitleEn})" : "")}{(t.Sections[i].NeedsData ? " — من بيانات المشروع عبر query_data إن وُجدت، وإلا توضيحية بشارة" : "")}");
        sb.AppendLine("تعليمات الشكل: " + t.Brief);
        if (!string.IsNullOrWhiteSpace(t.Content)) sb.AppendLine("# محتوى الملف المرفوع (مرجع البنية والمحتوى)").AppendLine(t.Content);
        return sb.ToString();
    }
}
