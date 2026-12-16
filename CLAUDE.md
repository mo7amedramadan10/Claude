# جيم (Chat to Dashboard) — دليل العمل على §4.16-4.24

هذا الملف يُقرأ تلقائيًا في أول كل جلسة Claude Code على هذا الـ repo. الهدف
منه إنك متبدأش من الصفر: السبيك والمرجع البصري والقرارات المعمارية كلها
موثّقة هنا أو مُشار لمكانها.

## السياق العام

- بنية التطبيق الأساسية (ASP.NET Core + SQL Server حصرًا، كيف البيانات
  بتتحمّل، إزاي المحادثة بتولّد لوحات) موثّقة في [README.md](README.md) —
  اقرأه لو محتاج خلفية عن مخططات القاعدة (`dbo` المشترك + `proj_<id>` لكل مشروع) أو مسار `/api/chat`.
- فرع العمل الحالي: **`claude/chat-to-dashboard-app-at0up6`** (مش `main`) —
  كل الشغل بتاع §4.16-4.24 عليه.

## السبيك الملزم (اقرأه قبل أي حاجة)

**[docs/reference/jeem-ui-prototype/INTERACTIVE-HANDOFF.md](docs/reference/jeem-ui-prototype/INTERACTIVE-HANDOFF.md)**
هو السبيك الملزم لمهمة §4.16-4.24 (اللوحات التفاعلية). هو اللي يحسم أي خلاف
مع أي مصدر تاني، بما فيه النموذج الأولي نفسه.

**[docs/reference/jeem-ui-prototype/IMPLEMENTATION.md](docs/reference/jeem-ui-prototype/IMPLEMENTATION.md)**
دليل التنفيذ الأوسع للمنتج كله (مش بس اللوحات التفاعلية) — خلفية مفيدة لو
السؤال طلع برّه نطاق §4.16-4.24.

**[docs/reference/jeem-ui-prototype/](docs/reference/jeem-ui-prototype/)**
النموذج الأولي الكامل (HTML/CSS/JS ثابت) — **مرجع بصري وسلوكي فقط، لا
يُنسخ أو يُشحن كما هو**. كل مولّد بيانات تجريبية فيه لازم يتستبدل ببيانات
حقيقية في كود الإنتاج (البيانات التجريبية تفضل بس لمعاينة معرض النماذج).

## القيود الثابتة (ما تتخالفش)

- ممنوع إضافة أي عنصر navigation اسمه "Interactive Dashboards" أو مشابه.
- كل مولّد بيانات تجريبية من النموذج الأولي يتستبدل بـ API حقيقي في كود
  الإنتاج — ملفات `-demo.js` تفضل للمعاينة في معرض النماذج فقط.
- قواعد RTL/تنسيق الأرقام، ألوان الحالة المحجوزة، أيقونة+نص (لا لون لوحده)،
  ممنوع رسوم بمحورين (dual-axis)، `prefers-reduced-motion` يلغي كل حركة،
  قواعد الوصولية (accessibility).
- ممنوع حذف أو إعادة تسمية أي شيء موجود من غير ما تسأل المستخدم أولًا.
- عند التعارض: السبيك يفوز على النموذج الأولي.
- التنفيذ مرحلة بمرحلة: ابنِ، اختبر، لخّص للمستخدم بعد كل مرحلة — ما
  تكملش عدة مراحل من غير توقف.
- كل نص وتعليقات الكود بالعربية الفصحى.

## حالة المشروع

- ✅ **Phase 1 (§4.16-4.21)**: 6 نماذج تفاعلية مستقلة — واجهة + موفّري
  بيانات حقيقية. كاملة.
- ✅ **Phase 2 (§4.22)**: `dash-kit.js` المشتركة + 11 لوحة (saas-metrics،
  project-studio، campaign-project، treasury-funding، construction-crm،
  task-board، crm-leads، supplier-risk، crm-analysis، supply-command،
  finance-ops) — كل واحدة فيها محرك JS + بيانات تجريبية للمعرض + موفّر
  بيانات حقيقي. كاملة.
- ✅ **Phase 3 (§4.23)**: شاشة "اللوحات المنشورة" (`screen-published`).
  جدول `PublishedDashboards` مستقل (`Projects/PublishedDashboardStore.cs`)
  عن `PublishedDashboardSlots` الخاص بالتكاملات، و`/api/published-dashboards`
  (`PublishedDashboardsController`). الجمهور مفردات ثابتة مربوطة بأدوار
  المشروع (`all`/`editors`/`owners`)، والحساب بلا دور صريح يُعامل كمشاهد.
  كل لوحة (محادثة أو تفاعلية) تُعرض في iframe بوضع `?embed=1&pub=<id>&p=<n>`
  (`bootEmbedView` في app.js) يتبادل postMessage مع `wwwroot/js/project-published.js`.
  النشر من زر 📌 في «اللوحات النشطة» أو زر «نشر لوحة» في الشاشة.
- ✅ **Phase 4 (§4.24)**: `stages` + `vals` في `bars` + أبعاد متتبع الفرص في
  `dash-render.js` (معاينة المعرض)، ومدخل `pl-opportunities-tracker` في
  `dash-library.js`. عنصر `stages` الحقيقي في app.js (`StagesCard`) يقبل الآن الشكل
  الطويل العددي `{stage,label,count,tone,value?,row?: main|sub|total}` مع بقاء
  الشكل الأقدم يعمل، ومُعرَّف للذكاء الاصطناعي في `AnalyticsTools.cs`. النموذج
  في الكتالوج مكتوب يدويًا في `Templates/BuiltinDashboardsOpportunities.cs`
  (لا في الملف المولَّد).
- ✅ **مراجعة قبول نهائية (§9)**: مرّت كل نماذج JR (213) ولوحات المعرض التفاعلية (22)
  بلا أخطاء، وبلا تمرير أفقي على 390px، ومع `prefers-reduced-motion` بلا حركة جارية.
  إخفاء أزرار التنفيذ عن المشاهد مركزي في app.js (`INTERACTIVE_EXEC_HIDE`/`_LOCK`/
  `_KEYMOVE` + `applyInteractiveViewerGuard`) — أي محرك جديد بأزرار تنفيذ يُضاف
  محدِّده لهذه القوائم.

## البناء المرحلي لقوالب اللوحات (`Build/`)

مسار بناء القالب الحقيقي («استخدم هذا النموذج») لم يعد حلقة أدوات واحدة بسقف 15
دورة — ده كان السبب الرئيسي في اللوحات الفاضية (قالب بـ28 عنصر محتاج 28+ استعلام
في 11 دورة، والباقي `noData`). الجديد في `Build/StagedTemplateBuilder.cs`:

1. **ملف تعريف البيانات** (`DataProfileService`، بلا موديل): لكل جدول مرئي عدد الصفوف،
   والأعمدة بنوعها الدلالي (number/date/text) ومداها وقيمها الشائعة (≤20)، وعينة
   3 صفوف. مخزّن مؤقتًا 10 دقائق ببصمة الجداول.
2. **نداء تخطيط واحد** بلا أدوات: لكل عنصر إما SQL أو «غير ممكن» بسبب، + سياق مشترك
   (تعريفات المقاييس والفترة) + فلاتر مقترحة.
3. **نداء لكل عنصر ممكن** بالتوازي (`Build:Parallelism`، افتراضي 4)، أداة
   `query_data` فقط، 5 دورات كحد أقصى، شكل `data` للنوع المطلوب فقط من
   `WidgetShapeCatalog`. العنوان ثابت من القالب (التسوية في `ChatController` تعتمد عليه).
4. **تجميع**: نداء صغير للملخص والسرد؛ والفلاتر تُتحقَّق قيمها من قاعدة البيانات
   مباشرة (`SELECT DISTINCT`) لا من الموديل.

- الطبقة الموحّدة للمزوّدين: `Llm/IStagedLlm.cs` تنفّذها `OpenAiClient` و`ClaudeClient`
  و`OllamaClient` (نفس حلقة الأدوات القديمة بسقف وإجبار قابلين للضبط؛ OpenAI بوضع `json_object`).
  **Ollama** (بوابة qwen3): لا `tool_choice` فيُحاكى إجبار الأداة في الدورة الأولى بتذكير «نادِ
  query_data أولًا» (`forceToolRounds`)، و`format: json` يُطلب فقط في دورة الرد النهائي (مع الأدوات
  يمنع بعض الموديلات من ندائها)، وكتلة `<think>…</think>` تُحذف قبل التفسير (`StripThinking`).
  مُختبَر على خادم وهمي بشكل Ollama (`mock-ollama.js` في scratchpad الجلسة: 14/28 عنصرًا
  باستعلامات + فلاتر محقَّقة)؛ **لم يُختبر على بوابة qwen3 حقيقية** (غير متاحة من بيئة الجلسة).
- التبديل: `Build:TemplateMode` = `staged` (افتراضي) أو `legacy`. الأسئلة الحرة ومتابعة
  لوحة معروضة تبقى على المسار القديم دائمًا.
- كل نداء مرحلي بيتسجّل في صفحة الاستهلاك بعنوان `[قالب] <الاسم> — <المرحلة/العنصر>`.
- **قياس حقيقي على gpt-4o** (ملف CSV مبيعات 240 صف، 9 أعمدة، نفس الجلسة):
  - «مسار المبيعات» (28 عنصر): القديم بنى **2** (kpi فقط، بلا فلاتر، بلا `query`)؛
    المرحلي بنى **12–16** بأنواع bar/line/kpi/table + 4 فلاتر بقيم حقيقية، في ~25 ثانية.
  - «متتبع الفرص» (23): القديم **1**؛ المرحلي **12–13** في ~16 ثانية.
  - أسباب `noData` في المرحلي صارت محددة وصادقة («لا يوجد عمود لسبب الخسارة»).
- **اختبار بلا مفتاح:** `OpenAI:BaseUrl` قابل للضبط؛ خادم وهمي يحاكي chat/completions
  (`mock-openai.js` في scratchpad الجلسة) يكفي لاختبار التنسيق من طرف لطرف.
- علّة قديمة أُصلحت بالمناسبة: عنصر `noData` الذي يضيفه `ChatController` عند التسوية كان بلا
  `Data` (JsonElement غير معرَّف) فيُسقط تسلسل الرد كله بـ 500 كلما أسقط الموديل عنصرًا
  مطلوبًا — أي أن المسار القديم كان يفشل بالكامل لا يرجع لوحة ناقصة فحسب.
- حقول `series`/`stacked`/`areaFill`/`centerLabel` أُضيفت إلى `DashboardWidget` (كانت تضيع
  عند إعادة التسلسل).

## طبقة المعنى (`Semantics/`) — المراحل (أ) ✅، (ج) ✅، (ب) ✅

المنتج SaaS: أي عميل يرفع أي ملف، فلا يمكن كتابة القوالب على أعمدة معروفة. الحل طبقة معنى
بين البيانات الخام والقوالب (بديل حقيقي لمكتبة الأسماء `SchemaLibrary/` التي تطابق
أسماءً بأسماء وتتعلّم فقط من اللوحات الناجحة):

- **`ConceptCatalog`**: قاموس ثابت (~55 مفهومًا: `revenue`، `deal_status`، `owner`…) بدور
  (measure/dimension/time/identifier/text/flag) ومرادفات عربية/إنجليزية وقيم قياسية للحالات.
  **الإضافة آمنة؛ إعادة تسمية معرّف تكسر المخزَّن.**
- **`ColumnSemanticsStore`**: جدول `ColumnSemantics(ProjectId, TableName, ColumnName, Concept,
  Role, Unit, ValueMapJson, Confidence, Source: rule|ai|user)`. صف `user` لا يُستبدل آليًا أبدًا.
- **`ColumnSemanticsService.AnalyzeTableAsync`**: ملف تعريف الجدول ← تخمين حتمي من الاسم ←
  نداء واحد للموديل بلا أدوات (يستدل من **القيم والعينة** لا الاسم وحده) يحدد المفهوم والثقة
  وخريطة القيم (`مفتوحة=open`). يعمل في الخلفية بعد الرفع والتحديث (`RepositoryController`)،
  ويُحذف مع الملف. على gpt-4.1: 9 أعمدة في ~6 ثوانٍ بثقة 1.0 وخريطة قيم صحيحة.
- API: `GET/POST(analyze) /api/repository/files/{id}/semantics`،
  `PUT …/semantics/{column}` لتأكيد/تصحيح المستخدم.
- الربط الحالي بالبناء: `GetPromptNotesAsync` تُلحق «المعنى: الإيراد (revenue)» بكل عمود في
  ملف تعريف البيانات لنداءات البناء المرحلي (ثقة ≥ 0.4).
- **(ج) ✅ الجدوى الحتمية** (`WidgetRequirements.cs`): `WidgetRequirementResolver.TitleRules`
  قواعد regex على عنوان العنصر → متطلبات مفاهيم. متطلب **صلب** (hard: مستهدف، ميزانية، احتمالية،
  مرحلة/حالة الصفقة، عميل، مورّد، قناة، تكلفة، زيارات، نقرات…) غيابه يحسم «غير ممكن» قبل أي
  نداء للموديل؛ متطلب **ليّن** (soft: منطقة، منتج، إيراد) تلميح فقط. **مجموعة معانٍ فارغة =
  مجهول** (لا رفض). `WidgetFeasibilityService.EvaluateAsync` تُستدعى في
  `StagedTemplateBuilder.BuildAsync` قبل المخطِّط: العناصر المرفوضة تخرج بـ `noData` وسبب
  «يحتاج «X» وهو غير موجود في بياناتك — أضف عمودًا له أو أكّد معنى عمود موجود من «المصادر»»،
  والمخطِّط يرى الممكن فقط. `GET /api/templates/feasibility` يعيد لكل قالب في الكتالوج
  `{templateId,total,buildable,topMissing}` (`buildable` null بلا ملفات). قياس حي (gpt-4.1،
  ملف مبيعات 9 أعمدة): pl-sales-pipeline 16 من 19 noData محسومة حتميًا بلا نداء، 17.7 ثانية.
- **(ج) ✅ التعلّم العابر للعملاء** (`ConceptPriorStore`): جدول `ConceptPriors(NormalizedName,
  Concept, Hits, UserHits)` — اسم العمود المُوحَّد فقط (`ConceptCatalog.Normalize`)، بلا أي
  بيانات عميل. يُسجَّل عند تأكيد المستخدم (`ColumnSemanticsService.SetByUserAsync`) وعند
  نتيجة موديل بثقة ≥ 0.9؛ يُستشار قبل التخمين من الاسم (تأكيد مستخدم واحد → 0.9، ثلاث نتائج
  موديل → 0.85).
- **الإدارة المجمّعة** (تبويب «معاني الأعمدة» في «مكتبة النماذج» بجوار «مكتبة الحقول والجداول»):
  `Controllers/SemanticsController.cs` — `GET /api/semantics` (كل جداول المشروع الحالي بأعمدتها:
  النوع، المعنى، المصدر، الثقة، الملاحظة، خريطة القيم، عينة قيم، وحالة التحليل لكل جدول
  `analyzed|rule|none`)، `PUT /api/semantics/{table}/{column}`، `POST /api/semantics/{table}/analyze`.
  في app.js: `TPLADM_KINDS.semantics` + `tpladmSemanticsPane()` (تحميل كسول عند فتح التبويب،
  بحث، فلتر «غير محلَّلة/فيها أعمدة بلا معنى»، تصحيح فوري من قائمة المفهوم، إعادة تحليل جدول،
  إبطال `dashGalFeasibility`). نطاقها المشروع الحالي للمستخدم لا كل المنظمات (بخلاف باقي التبويبات).
  تحقق حي على gpt-4.1: 9 أعمدة محلَّلة، تصحيح يُحفظ كـ user ويصمد بعد إعادة التحليل، بلا تمرير
  أفقي على 390px.
- **صفحة «مصادر المشروع»** (`renderSourcesPage`): كل بطاقة ملف فيها شارة حالة التحليل وعدد الأعمدة
  وزر «🏷️ معاني الأعمدة» يفتح جدول المعاني داخل البطاقة (نفس `semTableHtml`/`bindSemTable`/
  `semReanalyze` المشتركة مع تبويب الإدارة) مع التصحيح الفوري وإعادة التحليل — فمالك المنظمة أو
  المشروع يصحّح من مكانه بلا صفحة إدارة. البيانات من `/api/semantics` تُحمَّل مع الصفحة وتُربط
  بالملف عبر `fileId`؛ البطاقات المفتوحة تبقى مفتوحة عبر إعادة الرسم (`sourcesSemOpen`).
- **التحليل الآلي تلقائي لكل جدول** (`ColumnSemanticsService`): `RunAnalysisAsync` مشغّل خلفي واحد
  بمنع تكرار (`_inFlight` بمفتاح المشروع|الجدول) وحد توازٍ 3 (`_gate`) يستخدمه الرفع (`AnalyzeInBackground`)
  وتحديث نظام خارجي (`SourcesController.Refresh`) و`EnsureAnalyzedAsync(projectId, tables, budget)`:
  تحلّل كل جدول بلا صف من الموديل/المستخدم (ملف قديم، جدول نظام، أو نداء فشل) وتنتظر حتى المهلة
  (البناء المرحلي 45 ثانية، `BuildOneAsync` 30) ثم يستمر الباقي في الخلفية. `GET /api/semantics` يشغّلها
  بمهلة صفر ويعيد `analysis: "pending"` فتظهر «⏳ قيد التحليل الآلي» في «المصادر» وتبويب الإدارة، مع
  إعادة تحميل واحدة بعد 8 ثوانٍ (`semScheduleRefresh`). تحقق حي (gpt-4.1): الرفع → محلَّل في 4 ثوانٍ؛
  حذف الصفوف → القائمة تعيد pending ثم analyzed في 5 ثوانٍ؛ بناء قالب على جدول بلا معانٍ يُسبقه نداء
  `[معاني]` قبل التخطيط؛ صفحة المصادر تعرض «قيد التحليل» ثم «✓ محلَّل» بلا أخطاء JS.
- **فشل نداء الموديل مرئي لا صامت**: `AnalyzeTableAsync` تحفظ آخر سبب فشل لكل جدول في الذاكرة
  (`GetFailure`؛ مثل «Ollama API token is not configured» أو تعذّر الاتصال بالبوابة) — وبدونها كان الملف
  المرفوع يظهر «تخمين من الأسماء فقط» بلا تفسير. `GET /api/semantics` يعيد `analysis: "failed"` +
  `analysisError`، والواجهة تعرض «! فشل التحليل الآلي» وصندوق `.sem-error` بالسبب وإرشاد للإعدادات ثم
  «إعادة التحليل الآلي»؛ و`POST …/analyze` يعيد `analysisError` فتقول الحالة «تعذّر…» لا «اكتمل». التشغيل
  التلقائي لا يعيد المحاولة قبل 10 دقائق من آخر فشل (`RetryAfter`)؛ الزر اليدوي يعيدها فورًا.
  تحقق حي بمزوّد Ollama بلا مفتاح: الرفع → «فشل التحليل الآلي» بالسبب على البطاقة وفي حالة الزر، بلا
  أخطاء JS وبلا تمرير أفقي على 390px.
- **(ب) ✅ الواجهة** (app.js، قسم «طبقة المعنى (ب)»): زر 🏷️ «معاني الأعمدة» في صف كل ملف
  جدولي في «المصادر» يفتح `file-sem-modal` (index.html): صف لكل عمود باسمه ودوره، قائمة مفاهيم
  مجمّعة بالدور من `concepts` في رد `GET …/semantics`، وشارة المصدر/الثقة (تخمين من الاسم /
  تحليل آلي · 95٪ / ✅ مؤكّد منك)، والملاحظة وخريطة القيم. تغيير المفهوم يحفظ فورًا عبر
  `PUT …/semantics/{column}`؛ زر «إعادة التحليل الآلي» يستدعي `POST …/analyze`. في المعرض:
  `loadDashGalFeasibility()` تجلب `/api/templates/feasibility` مرة (تُبطَل بـ
  `dashGalFeasibility = null` عند تغيّر الملفات أو المعاني) وتعرض على كل بطاقة غير تفاعلية
  شارة «✓/◐/! 15 من 28 ببياناتك» (أيقونة+نص؛ ≥80٪ ok، ≥40٪ warn، وإلا danger)، وفي
  المعاينة أكثر المفاهيم نقصًا مع إرشاد إلى «المصادر». لا شارة قبل تحليل أي جدول
  (`buildable` null). تحقق حي بـ Playwright على gpt-4.1: بلا أخطاء، وتأكيد
  Category=sector رفع sales-exec من 8 إلى 9 من 10، وبلا تمرير أفقي على 390px.

- **تصحيح الأعمدة ورسالة الملخص** (بعد المراحل الثلاث):
  - بعد بناء قالب، `pushMissingConceptsMessage` في app.js تضيف رسالة واحدة في المحادثة بعدد
    العناصر المحسومة حتميًا («يحتاج «X»…») وأكثر المفاهيم نقصًا، برابط يفتح نافذة معاني الأعمدة
    للجدول الذي اعتمدت عليه اللوحة (`openSemModalForTable`). الرسائل تقبل `m.html` لمحتوى
    نبنيه نحن فقط (لا من الموديل).
  - بند «🧩 تصحيح الأعمدة» في قائمة العنصر ⋮ (لعنصر له `query.sql` أو `noData`) يفتح
    `widget-cols-modal`: (أ) الأعمدة التي يستخدمها الاستعلام من جدوله مع بديل لكل منها ←
    `POST /api/widgets/columns/remap` يعيد كتابة المعرّفات (`Widgets/SqlColumnRewriter.cs`: لا داخل
    النصوص المقتبسة ولا أسماء الدوال ولا الاسم المستعار بعد AS) وينفّذ عبر `ExecuteSqlFilterAsync`
    ويعيد `renamedKeys` لتحديث xKey/yKey؛ خيار «learn» ينقل معنى العمود القديم للجديد **للمشروع
    فقط** (بلا سابقة عابرة للعملاء). (ب) المفاهيم التي يحتاجها العنصر (`WidgetRequirementResolver`)
    وحالتها في كل جداول المشروع مع اختيار عمود لأي مفهوم ← `PUT …/semantics/{column}`.
    (ج) لعنصر `noData` في لوحة لها `templateKey` (حقل جديد في `DashboardSpec` يضبطه
    `ChatController` عند البناء من قالب): «إعادة بناء هذا العنصر الآن» ←
    `POST /api/widgets/columns/rebuild` → `StagedTemplateBuilder.BuildOneAsync` (جدوى ← تخطيط ←
    بناء لعنصر واحد). `inspect` في `Controllers/WidgetColumnsController.cs`.
  - المخطِّط يتلقّى الآن لكل عنصر «الأعمدة المؤكدة لمفاهيم هذا العنصر: القطاع ← Category»
    (`WithConceptHints`) فلا يرفض عنصرًا لأن اسم العمود لا يطابق المفهوم حرفيًا.
  - تحقق حي (gpt-4.1، Playwright): رسالة الملخص بـ13 عنصرًا، استبدال Revenue→Quantity أعاد تنفيذ
    الاستعلام بلا موديل، وتأكيد مفهوم ناقص ثم إعادة بناء العنصر في 5 ثوانٍ، بلا أخطاء JS.
  - **علّة أُصلحت**: `templateKey` كان يضيع عند إعادة فتح اللوحة من السجل فلا يظهر زر إعادة
    البناء (المستخدم يحدد العمود ولا يحدث شيء). الآن يُحفظ في `HistoryEntry.TemplateId` للوحات
    المحادثة (`SaveHistoryRequest.templateId`) ويُستعاد في `openHistoryEntry`. و`rebuild` يعمل
    بلا مفتاح قالب (عنصر مفرد من عنوانه ونوعه). وبعد تحديد عمود لآخر مفهوم ضروري ناقص يُعاد البناء
    تلقائيًا. تحقق حي: إعادة فتح من السجل تحتفظ بالمفتاح، وتحديد عمود لعنصر «دورة البيع»
    أعاد بناءه تلقائيًا في 4.5 ثانية.

## إعدادات الموديلات: موديل تحليل المعاني المستقل + صفحة «مفاتيح الموديلات»

- **نموذج تحليل معاني الأعمدة** (قسم في «الإعدادات»): `LlmSettingsStore.GetSemanticsAsync/SetSemanticsAsync`
  (أعمدة `SemanticsProvider/SemanticsOllamaModel/SemanticsOpenAiModel`)، `PUT /api/llm-settings/semantics-analyzer`.
  null = نفس موديل اللوحات، `"none"` = معطَّل (تخمين الأسماء فقط، ويظهر كسبب فشل على البطاقة)، وإلا مزوّد
  مستقل بموديله. `LlmRouter.ResolveSemanticsStagedAsync` يعيد `(IStagedLlm, model?)` و`StagedCall.ModelOverride`
  (حقل اختياري جديد) يمرّر الموديل للنداء الواحد في المزوّدين الثلاثة (Claude عبر `RunLoopAsync(model:)`).
- **صفحة «مفاتيح الموديلات»** (`screen-llm-keys`، في قائمة الإدارة بعد «الإعدادات»): `Llm/LlmCredentialStore.cs`
  جدول `LlmCredentials(Provider, ApiKey, BaseUrl, UpdatedAt)` — المفتاح مشفّر بـ Data Protection (مجلد
  `dp-keys/` بجوار التطبيق، في .gitignore؛ فقدانه يجعل المفاتيح المحفوظة «لا تُقرأ» ويُطلب إعادة إدخالها).
  القاعدة تغلب الإعدادات (`OpenAI:ApiKey`…) حقلًا بحقل، والافتراضي للعناوين في `DefaultBaseUrl`.
  **المزوّدون الثلاثة لم يعودوا يقرؤون المفتاح في المنشئ** بل عند كل نداء (`RequireApiKeyAsync` برسالة تشير
  إلى الصفحة، و`BaseUriAsync` يبني عنوانًا مطلقًا فيغلب `BaseAddress`). API:
  `GET /api/llm-settings/credentials` (المصدر db/config/none/unreadable + آخر 4 أحرف فقط)،
  `PUT/DELETE …/credentials/{provider}`، `POST …/credentials/{provider}/test` (قائمة الموديلات بالمفتاح
  الفعلي). `providers[].configured` وقائمة موديلات Ollama تعتمدان على المخزن لا على الإعدادات.
  **المفتاح لا يُرجَع للواجهة أبدًا ولا يُكتب في المستودع.** تحقق حي بلا أي مفتاح في الإعدادات: حفظ
  مفتاح خطأ → اختبار 401 واضح؛ المفتاح الصحيح → «متصل — 141 موديل»؛ عنوان غير صالح → 400 برسالة؛
  رفع ملف → نداء `[معاني]` على gpt-4o (موديل المعاني) واقتراح الاسم على gpt-4.1 (موديل اللوحات).

## العروض التقديمية (صفحات HTML مرفوعة برابط عام)

- `Presentations/` (`Presentation`، `PresentationStore` جدول `Presentations` بالمحتوى كاملًا في القاعدة) +
  `Controllers/PresentationsController.cs` (`/api/presentations`): رفع ملف `.html` واحد (≤15MB، multipart) بعنوان
  وانتهاء اختياري، قائمة **على مستوى المنظمة** (كل مستخدمي المنظمة يرونها؛ الإلغاء/الاستبدال/الحذف لصاحبه أو
  المسؤول — `canManage`)، `PUT {id}/file` استبدال بنسخة أحدث على نفس الرابط، `PUT {id}/expiry` (إعادة تفعيل)،
  `POST {id}/revoke`، `DELETE`. المسارات العامة بلا دخول: `GET {id}/meta` (410 مع السبب عند الإلغاء/الانتهاء)
  و`GET {id}/content` (يزيد المشاهدات).
- **رابط مقروء** `/p/{اسم-المنظمة}/{اسم-العرض}`: عمود `Slug` (فريد داخل المنظمة، يُفرض في الكود عبر `SlugTakenAsync`؛
  `PresentationSlug.Normalize`: حروف بأي لغة وأرقام وشرطات، صغيرة، 2–80 حرفًا) يُشتق من العنوان إن لم يُدخله المستخدم،
  والتعارض يعيد 409 مع `suggestion` (`q3-results-2`) تملؤه الواجهة تلقائيًا. `GET slug-available` للتحقق الحي أثناء
  الكتابة، `PUT {id}/slug` لإعادة التسمية (الرابط القديم بالاسم يتوقف، والرابط بالمعرّف يبقى). المسارات العامة بالاسم:
  `GET by/{org}/{slug}/meta|content` ومسار الصفحة `/p/{org}/{slug}` في Program.cs؛ `presentation.html` يميّز بين
  مقطع واحد (معرّف) ومقطعين. الروابط تُعاد بلا ترميز (`PublicPath`) ليبقى العربي مقروءًا عند النسخ؛ القائمة تعيد
  `{orgSlug, items[].url}`. أداة `publish_presentation` في الجسر تقبل `slug` اختياريًا.
- **العزل**: الرابط العام `/p/{id}` (في Program.cs) يخدم `wwwroot/presentation.html` — شريط عنوان + iframe
  بسمة `sandbox` **بلا `allow-same-origin`** (أصل معتم: لا كوكي ولا API بصلاحيات المشاهد)، ومسار المحتوى يرسل
  `Content-Security-Policy: sandbox …` + `nosniff` + `no-referrer` + `no-store` احتياطًا لمن يفتحه مباشرة.
  تحقق حي: صفحة مرفوعة تحاول `document.cookie` و`fetch('/api/…')` من داخل الإطار → `cookie-err | api-blocked`
  حتى مع مشاهد مسجَّل دخوله.
- الواجهة: شاشة مستقلة `screen-presentations` ببند «العروض التقديمية» في القائمة الجانبية تحت «المنظمة» (مع شارة
  العدد `presentations-badge`) — كانت في البداية قسمًا داخل «روابط المشاركة» التي لا تظهر إلا كأيقونة في الشريط
  العلوي فلم يجدها المستخدم. `loadPresentations`، نافذة `presentation-modal` للرفع والاستبدال، نسخ الرابط `/p/{id}`،
  فتح، إلغاء/إعادة تفعيل/حذف، وزر «🔑 ربط Claude». بلا تمرير أفقي على 390px للقائمة وللعارض.

## بيانات العرض: أجزاء قابلة للتعديل في صفحات HTML المرفوعة (المرحلة الأولى)

- **الهدف**: صفحة العرض تبقى ثابتة وبياناتها القابلة للتعديل (مهام، جداول…) في القاعدة بصلاحيات من المنصة —
  بدل إعادة نشر الصفحة كلها أو تنزيل نسخة (ما كانت تفعله صفحة المستخدم عبر واجهة Claude artifact).
- **المخزن** `Presentations/PresentationDataStore.cs`: جدول `dbo.PresentationData(PresentationId, Key, Json, Version,
  UpdatedAt, UpdatedBy)`؛ مفتاح `[\w.-]{1,100}`، قيمة ≤256KB، ≤50 مفتاحًا للعرض؛ `SetAsync` بإصدار متوقع (null = بلا
  تحقق) ويعيد تعارضًا عند عدم التطابق، والتحديث مشروط بـ`Version = current` ضد السباق. تُحذف مع العرض.
- **السياسة** `Presentation.EditPolicy` (عمود جديد، افتراضي `anyone` بقرار المستخدم): `anyone` = أي من يفتح الرابط حتى
  بلا دخول، `members` = مسجَّل من نفس المنظمة، `owner` = صاحبه/المسؤول. `CanWriteData` (internal، مختبَرة).
  قائمة العروض فيها قائمة منسدلة لتغييرها (`PUT {id}/edit-policy`).
- **API عامة** (`[AllowAnonymous]`، بالمعرّف أو `by/{org}/{slug}`): `GET …/access` (signedIn/canEdit/editPolicy)،
  `GET …/data` (المفاتيح)، `GET …/data/{key}` (مفقود → `value:null, version:0`)، `PUT …/data/{key}` `{value, version?}`
  (401 بلا دخول حين تلزم، 403، 409 تعارض مع `version` الحالي)، `DELETE …/data/{key}` لصاحبه.
- **الجسر**: الصفحة داخل iframe معزول (أصل معتم) فلا تنادي الـ API مباشرة. `wwwroot/js/jeem-page.js` (تضمّنه الصفحة
  بـ `<script src="/js/jeem-page.js">`) يرسل `{jeem:1,id,type,payload}` بـ postMessage إلى `presentation.html`
  (`installBridge`: يتحقق أن `event.source === frame.contentWindow`، ينفّذ على الـ API بكوكي المشاهد، ويرد بنفس
  المعرّف). الواجهة: `jeem.store.get/set/list/getWithMeta`، `jeem.viewer()`، `jeem.onChange(key, fn)` (استطلاع 20 ث).
  `set` يرسل آخر إصدار قرأته تلقائيًا (`{force:true}` يتجاوز)؛ الأخطاء بـ `code`: conflict/sign_in_required/forbidden/
  bad_key. خارج المنصة يعمل على localStorage بنفس العقد (للتأليف). الدليل للمؤلفين `docs/presentations-data.md`
  (يُخدم على `/docs/presentations-data.md`) ومقتطف في نافذة الرفع.
- **تحقق** (بلا SQL Server: خادم Node وهمي يحاكي الـ API + صفحة المشاهدة الحقيقية + الجسر الحقيقي في Playwright):
  get/set/الإصدار/409/list/bad_key، `fetch` مباشر من داخل الإطار محجوب، سياسة members بلا دخول → 401 والقراءة تعمل؛
  وصفحة المستخدم («دور الإدارة في مشروع الخوارزمي») بعد تكييف تبويب المهام: حفظ ← API v1 ← إعادة تحميل تحتفظ ←
  تعارض يعرض الرسالة. اختبارات وحدة للسياسات والمفاتيح (146/146). **المرحلتان 2 و3** (وضع التحديد + الأنماط الجاهزة،
  ثم التحويل بالـ AI) لم تبدآ.

## ربط Claude Desktop: مفاتيح الوصول الشخصية + جسر MCP (`tools/jeem-mcp/`)

- **مفاتيح الوصول** (`Users/ApiTokenStore.cs`، جدول `ApiTokens`): `jeem_<48 hex>`، يُخزَّن SHA-256 فقط + بادئة 12 حرفًا
  للعرض؛ يُعرض كاملًا مرة واحدة من `POST /api/tokens`. `GET /api/tokens` قائمة، `DELETE {id}` إلغاء،
  `GET /api/tokens/whoami` للتحقق (يعمل بالكوكي أو بالمفتاح). الإنشاء والإلغاء مرفوضان (403) لطلب مصادَق بمفتاح
  حتى لا يولّد مفتاح مسرَّب مفاتيح أخرى.
- **المصادقة** (`Users/ApiTokenAuthenticationHandler.cs`): المخطط الافتراضي صار سياسة `CookieOrApiToken` في Program.cs
  تحوّل الطلب إلى مخطط `ApiToken` عند ترويسة `Authorization: Bearer jeem_…` وإلا إلى الكوكي. المعالج يبني **نفس
  مطالبات** دخول الكوكي (+ `AuthVia=ApiToken`) فكل المتحكمات تعمل بلا تغيير وبصلاحيات صاحب المفتاح. الدخول/الخروج
  ما زالا يسمّيان مخطط الكوكي صراحة.
- **الواجهة**: زر «🔑 ربط Claude» في شاشة «العروض التقديمية» يفتح `api-token-modal`: إنشاء باسم، عرض المفتاح مرة واحدة مع
  مقطع `claude_desktop_config.json` جاهز (`apiTokenSnippet`: عنوان المنصة الحالي + المفتاح)، قائمة بالبادئات وآخر
  استخدام، إلغاء.
- **الجسر** `tools/jeem-mcp/index.js` (Node ≥20، `@modelcontextprotocol/sdk` عبر stdio؛ `node_modules/` في .gitignore):
  أدوات `publish_presentation(title, html|filePath, slug?, expiresInDays?)` → multipart إلى `/api/presentations` ويعيد الرابط المقروء،
  `replace_presentation`، `list_presentations`، `revoke_presentation`، `whoami`. البيئة `JEEM_URL` + `JEEM_TOKEN`.
  القيد: المنصة داخلية فلا Custom Connector من claude.ai؛ الجسر يعمل من **Claude Desktop فقط** على جهاز داخل الشبكة
  (التركيب في `tools/jeem-mcp/README.md`). لو أُتيح نطاق عام لاحقًا تتحول الأدوات نفسها إلى خادم MCP بعيد.
- **`filePath` بدل `html`** في النشر والاستبدال (`resolveHtml` في index.js): الجسر محلي فيقرأ ملف `.html` من جهاز
  المستخدم (مسار مطلق أو `~`، ≤15MB) ويرسله — أُضيف لأن Claude كان يضطر إلى إعادة كتابة صفحة 1.1MB حرفًا بحرف في كل
  تحديث. تحقق حي: نشر واستبدال ملف 1.15MB من المسار، ورسائل واضحة لملف مفقود أو بلا أي مصدر.
- تحقق حي: إنشاء مفتاح → whoami بالـBearer 200 بلا كوكي، إنشاء مفتاح بمفتاح 403، مفتاح مُلغى/خاطئ 401؛ عميل MCP
  stdio حقيقي ضد الجسر: نشر → رابط عام 200، استبدال يغيّر المحتوى على نفس الرابط، قائمة، إلغاء → 410، HTML أقصر
  من الحد يُرفض من المخطط؛ النافذة بلا أخطاء JS وبلا تمرير أفقي على 390px.

## محادثة Claude (Claude Code CLI على الخادم) — `ClaudeChat/`

- **الفكرة**: شاشة `screen-claude-chat` (بند «محادثة Claude» تحت «المنظمة»، يظهر فقط لمن تسمح له
  `ClaudeCli:AllowedRoles`، افتراضيًا Admin): شريط محادثة يسارًا بعرض الشات المعتاد + لوحة نتائج يمينًا تعرض
  الرد الكامل منسّقًا من Markdown (`ccMarkdown` في app.js: محوّل صغير يهرّب النص كله أولًا؛ عناوين/قوائم/كود مع زر
  نسخ/جداول/اقتباسات/روابط). الشريط يعرض رسائل المستخدم وردودًا مختصرة؛ الضغط على رد يعرضه في اللوحة.
- **الخادم** `ClaudeCliService`: يشغّل `claude -p --output-format stream-json --verbose --include-partial-messages
  --tools "" --permission-prompts none --no-chrome` (محادثة فقط، بلا أدوات ولا ملفات)، الرسالة عبر stdin، ومعرّف
  الجلسة نختاره (`--session-id`) ثم `--resume` للمتابعة فتبقى الذاكرة لدى الـ CLI. يزيل `CLAUDECODE` من البيئة.
  يبث `init/delta/done/error`؛ مهلة `ClaudeCli:TimeoutSeconds` (600) وقتل العملية عند إلغاء الطلب.
  `ClaudeChatStore`: جدولا `ClaudeChats`/`ClaudeChatMessages` (لكل مستخدم محادثاته فقط) مع التكلفة والمدة من حدث
  `result`. `ClaudeChatController` (`/api/claude-chat`): `status` (مفعّل؟ مسموح؟ الأمر متاح؟ بالإصدار)، `chats`،
  `chats/{id}/messages`، `PUT/DELETE chats/{id}`، و`POST chats/{id}/send` بـ Server-Sent Events (`id=new` ينشئ
  محادثة ويعيد `chat` أولًا). الإعدادات `ClaudeCli` في appsettings (Command/WorkingDirectory/Model/AllowedRoles).
  **الأمر `claude` يجب أن يكون مثبّتًا ومسجَّل دخوله على الخادم**، والتكلفة على حساب Claude الخاص بالخادم.
  **Windows**: `Process.Start` بلا shell لا يكمل الامتداد، فالاسم «claude» وحده يفشل (علّة حقيقية ظهرت للمستخدم).
  `ResolvedCommand` يبحث في PATH بكل PATHEXT ثم `%USERPROFILE%\.local\bin` (المثبّت الأصلي `claude.exe`) و`%APPDATA%\npm`
  (`claude.cmd`)، ورسالة التعذّر تذكر أين بحث وكيف يُضبط المسار الكامل في `ClaudeCli:Command`؛ `status` يعيد `command` المحلول.
- **أدوات القراءة عبر MCP (الخطوات 1–4 من `docs/plans/claude-chat-mcp-tools.md`)** — `ClaudeChat/Mcp/`، منطق مستقل
  بالكامل عن `AnalyticsTools`/`WidgetQueryService`/البنّاء (قيد الخطة):
  - خادم MCP بالحزمة الرسمية `ModelContextProtocol.AspNetCore` 2.3.0 على `/api/claude-chat/mcp` (Streamable HTTP،
    `Stateless = true`، `MapMcp(...).AllowAnonymous()`)، يحرسه `McpTokenMiddleware` (`UseMcpSessionGate` قبل
    `UseAuthentication`): `Authorization: Bearer mcp_…` لمفتاح صالح وإلا 401، والجلسة تُوضع في `HttpContext.Items`.
  - `McpSessionTokens` في الذاكرة: `Issue(userId, projectId, عمر)` → `mcp_<48 hex>`، `Resolve` يرفض المنتهي/المجهول،
    `Revoke` عند انتهاء الرسالة، وعدّاد استعلامات لكل جلسة (`McpSession.CountQuery`).
  - `JeemMcpTools` (`[McpServerToolType]`): `list_tables` (من `dbo.repo_Files` حيث `ProjectId` = مشروع المستخدم وضمن
    مخطط `proj_<id>` فقط + `dbo.sys_*` للأنظمة المفعَّلة الموجودة فعلًا)، `describe_table` (INFORMATION_SCHEMA +
    `dbo.ColumnSemantics` بالاسم الكامل أو المجرد + عينة 5 صفوف؛ يرفض ما ليس في القائمة)، `run_sql` (المدقّق ثم تنفيذ
    بمهلة `QueryTimeoutSeconds` وقراءة حتى `MaxRows`+1 لتحديد `truncated`). سقف `MaxQueriesPerMessage` يعيد
    «توقف وأجب بما لديك». الأخطاء نص يبدأ بـ«خطأ:» ليقرأه الموديل.
  - `ReadOnlySqlValidator` (ساكن، مختبَر): يزيل التعليقات ويفرّغ النصوص المقتبسة قبل الفحص؛ جملة واحدة تبدأ بـ
    SELECT/WITH؛ كلمات ممنوعة بحدود كلمات + بادئات `xp_/sp_/fn_`؛ كل اسم بعد FROM/JOIN/APPLY وفي قائمة FROM يجب أن
    يطابق `schema.name` مسموحًا (أو اسمًا مجردًا فريدًا؛ أسماء CTE مسموحة)؛ `EnsureTop` يُدرج `TOP (n)` بعد SELECT
    الرئيسي (بعد DISTINCT/ALL) ما لم يوجد TOP أو OFFSET. 
  - `ClaudeCliService.SendAsync(…, userId, projectId)`: مع `ClaudeCli:ToolsEnabled` (true) يصدر مفتاح جلسة ويكتب
    `mcp-config` مؤقتًا (`{"mcpServers":{"jeem":{"type":"http","url":…,"headers":{"Authorization":…}}}}`) ويشغّل الـ CLI
    بـ `--tools ""` (المدمجة معطَّلة دائمًا) + `--mcp-config <file> --strict-mcp-config --allowedTools mcp__jeem__*
    --append-system-prompt <ToolsSystemPrompt>`، ويحذف الملف ويلغي المفتاح في `finally`. عنوان الخادم من
    `ClaudeCli:McpBaseUrl` أو أول عنوان HTTP يستمع إليه الخادم (`IServerAddressesFeature`، 0.0.0.0→127.0.0.1).
    المتحكم يمرّر `GetEffectiveSelectionAsync(user).ProjectId`؛ `status` يعيد `toolsEnabled` و`mcpUrl`.
  - اختبارات `ClaudeChatMcpTests.cs` (21): المفاتيح (إصدار/رفض/انتهاء بـ FakeTimeProvider/إلغاء) والمدقّق
    (UPDATE/DELETE/INSERT/DROP/INTO/xp_/OPENROWSET/WAITFOR مرفوضة، جمل متعددة مرفوضة، جدول خارج المشروع و
    `dbo.repo_Files`/`INFORMATION_SCHEMA`/`sys.` مرفوضة، WITH مقبول، TOP يُفرض ولا يُكرَّر ولا مع OFFSET، الكلمات
    داخل النصوص/التعليقات لا تُرفض) ومطابقة الأسماء في الكتالوج، وملخص نداء الأداة. 137/137.
  - **الخطوة 5 (الواجهة)**: رسائل `assistant` في stream-json تحمل كتل `tool_use`؛ الخدمة تبث `StreamEvent("tool")`
    بـ `SummarizeToolUse` (الاسم بلا `mcp__jeem__` + أهم مدخل: SQL مختصر 160 حرفًا أو اسم الجدول)، والمتحكم يكتب حدث
    SSE `tool`، وapp.js (`ccShowToolActivity`) يعرض «🔎 يستعلم عن `SQL`» في الشريط أثناء العمل ثم يطويه بعد الرد في
    `<details>` «n عمليات على البيانات». الخطوة 6 (الإعدادات) أُنجزت ضمن الخطوة 4.
  - **ما تحقق هنا بلا SQL Server**: الـ CLI يقبل ملف `mcp-config` بالشكل المكتوب (`type: http` + `headers`) مع
    `--strict-mcp-config --allowedTools mcp__jeem__*`: حدث `init` يعرض `mcp_servers: [{name: jeem}]` (status failed
    لأن الخادم غير شغّال هنا). **التحقق الحي الكامل (الخطوة 8) لم يُجرَ** — على جهاز المستخدم.
- تحقق حي ضد CLI حقيقي (2.1.312): غير المسؤول لا يرى البند و`status.allowed=false`؛ المسؤول: بث يبدأ فورًا، رد
  بعنوان وقائمة وكود مُنسَّق في 3.6 ثانية مع المدة والتكلفة؛ متابعة بذاكرة («كم بندًا؟» → 3)؛ القائمة والفتح
  بعد إعادة التحميل؛ بلا أخطاء JS وبلا تمرير أفقي على 390px.

## رسوم لوحات المحادثة: DevExtreme بدل ApexCharts (`wwwroot/js/jeem-dx.js`)

- **النطاق**: لوحات المحادثة فقط (bar/line/pie/multi-series/forecast/radial-gauge). اللوحات
  التفاعلية (`dash-kit.js` + 17 محركًا) ومعاينة المعرض (`dash-render.js`) لا تستخدم المكتبة ولم تُمس.
  باقي الأنواع (kpi، table، progress-table، stages، bullet…) HTML/SVG مخصص كما كانت.
- **الحزمة**: `wwwroot/lib/devextreme/dx.viz.jeem.js` مبنية بـ esbuild من `devextreme@26.1.5`
  (مكوّنات viz فقط، ~920KB بدل dx.all.js 4.7MB) — وصفة البناء في `lib/devextreme/build/`
  والشرح في `lib/devextreme/README.md`. ملفات ApexCharts القديمة (`lib/apexcharts.min.js`،
  `vendor/apexcharts.min.js`، `js/jeem-charts.js`) ودالة `applyLollipopStyle` **حُذفت** بطلب المستخدم.
- **الترخيص**: لكل مطوّر. المفتاح من `DevExtreme:LicenseKey` (user-secrets / `DevExtreme__LicenseKey`)
  يحقنه `Controllers/UiConfigController.cs` عبر `GET /api/ui-config.js` → `window.JEEM_UI_CONFIG`
  قبل تحميل الحزمة؛ `jeem-dx.js` يستدعي `DevExpress.config({licenseKey})`. بلا مفتاح: نسخة
  تجريبية بشريط تنبيه أعلى الصفحة (`.dx-license`). **لا يُكتب المفتاح في المستودع أبدًا.**
- **العقد في app.js**: `chartConfig`/`forecastChartConfig`/`buildMultiSeriesChart`/`radialGaugeConfig`
  تعيد **مواصفة محايدة** `{kind: bar|line|pie|multi|forecast|radial, …, onPointClick?}` تُصطفّ في
  `pendingCharts`، وحلقة الرسم في `renderDashboard` تستدعي `JEEM_DX.mount(holder, spec, {theme: THEME, fmt})`
  التي تعيد مقبضًا `{instance, rendered, svg(), freeze(), destroy()}`. الأسماء `card.__apexChart/
  __apexHolder/__apexRendered` أُبقيت لأن تصدير PPTX يقرأها (`widgetToPptxInput` يستدعي `freeze()`
  ثم يلتقط SVG). `attachCrossFilterClick` يضبط `spec.onPointClick(idx)` للتصفية المتقاطعة.
- **القرارات البصرية**: أعمدة الفئات أفقية (`rotated`) مع قيمة عند طرف كل شريط، والسلاسل الزمنية
  (`looksTemporal`) رأسية؛ الخط spline بعلامات مفرغة؛ الدائري حلقة بإجمالي + تسمية في المنتصف
  (`centerTemplate`) وشرح جانبي بالنسب؛ المكدّس تسميات داخلية بيضاء؛ التنبؤ خط متقطع بحدّي ثقة منقّطين؛
  المقياس الدائري حلقة doughnut بشريحتين. `rtlEnabled` من `dir`، والحركة تُعطَّل مع
  `prefers-reduced-motion`. التخطيط الأكثر كثافة في ذيل `jeem.css` (ملخص أصغر، بطاقات مؤشرات 108px،
  فجوة 12px، ارتفاع الرسم 250px).
- تحقق حي (gpt-4.1 + Playwright): لوحة «أداء المبيعات» 3 رسوم SVG بلا أخطاء، التقاط PPTX يعمل،
  وكل الأنواع الستة تُرسم بلا أخطاء، وبلا تمرير أفقي على 390px.
- **الشبكة بحسب عرض منطقة اللوحة** (container query على `#dash-pane`، ذيل jeem.css): ≥1040px أربعة
  أعمدة (رسمان جنبًا إلى جنب، 4 مؤشرات في صف)، 640–1039px عمودان وكل رسم/جدول عمود واحد، <640px عمود
  واحد. المتصفحات بلا دعم container queries تبقى على `auto-fit` القديمة.
- **التغيّر عن الفترة السابقة في المؤشرات** (`WidgetQueryService.ComputeKpiDeltaAsync`،
  `POST /api/widgets/kpi-delta`): بلا موديل — يعيد تنفيذ استعلام المؤشر نفسه على آخر 30 يومًا (حتى
  أحدث تاريخ في الجدول) وعلى الـ30 التي قبلها، على عمود التاريخ الذي يستخدمه الاستعلام أو أول عمود
  تاريخ، مع الفلاتر النشطة. null بلا عمود تاريخ أو إن لم يرجع الاستعلام صفًا واحدًا. في app.js:
  `KpiCard` يضيف حامل `.kpi-delta` لمؤشر له `query.sql`، و`loadKpiDeltas()` في نهاية
  `renderDashboard` تملؤه (▲/▼/◆ + نسبة + «آخر 30 يومًا مقابل التي قبلها (A مقابل B)») بذاكرة
  `kpiDeltaCache` بمفتاح الجدول+الاستعلام+الفلاتر. تحقق حي: 4 مؤشرات في «أداء المبيعات» (▲25٪، ▲7.9٪،
  ◆0٪×2) ورسمان في صف واحد عند عرض لوحة 920px.

- **الدفعة الثانية (كل اللازم)**:
  - **أنواع جديدة**: `funnel` (قمع تحويل بنسب من الأولى)، `treemap` (حصص هرمية، `group` اختياري)،
    `scatter` (مقياسان لكل نقطة، `xKey`/`yKey` أسماء محورين). مُعرَّفة في `DashboardSpec.AllowedWidgetTypes`،
    `WidgetShapeCatalog`، وثائق الذكاء الاصطناعي في `AnalyticsTools.BuildSystemPrompt`، وفي app.js
    (`WIDGET_TYPES`، `FunnelCard/TreemapCard/ScatterCard`، قائمة «نوع الرسم»). الحزمة أُعيد بناؤها مع
    `tree_map` (~944KB). `NormalizeType`: `bubble→scatter`، و`funnel/scatter` كما هما.
  - **خط مصغّر في المؤشر**: `KpiDeltaResult.series` = ٨ نوافذ أسبوعية تنتهي بأحدث تاريخ؛ `renderKpiDelta`
    يرسمه بـ `dxSparkline` في `.kpi-spark` بلون اتجاه التغيّر (مخفي على ≤420px وفي الطباعة).
  - **الثيم من رموز التصميم**: `tokenTheme(fallback, holder)` في jeem-dx.js يقرأ `--chart-1..4`، `--line`،
    `--ink`، `--ink-3`، `--surface`، `--font` من **حاوية الرسم** (الرموز مقيّدة بـ `.jeem-scope` لا `:root`)
    فتتبع الرسوم الصفحة دائمًا. كائن `THEMES.dark` في app.js لا يقابله أي CSS (لا يوجد وضع داكن فعلي في
    الهوية الجديدة) — كان يقلب الرسوم داكنة على بطاقات فاتحة.
  - **الطباعة** (ذيل jeem.css، `@media print`): إخفاء `aside.sidebar`/`.topbar`/زر ⋮/الخط المصغّر، شبكة
    عمودين تغلب container query، والرسوم SVG تُطبع كما هي (مُتحقَّق بـ `page.pdf`). **شريط النسخة
    التجريبية `<dx-license>` لا يُخفى** (أنماط مضمّنة مفروضة) ويزول فقط بتركيب المفتاح.
  - غير منفَّذ عمدًا: معاينة المعرض تبقى SVG خفيفًا (`dash-render.js`) لأداء 200+ بطاقة؛ تحديث البيانات
    في مكانها بحركة (الرسوم تُبنى من جديد عند الفلترة كما كان).

## إعادة محاولة فتح الاتصال بقاعدة البيانات (2026-12-09)

- بلاغ المستخدم أثناء تحويل لوحة إلى شرائح بنموذج: «تعذّر التحويل: Connection Timeout Expired … pre-login handshake … handshake=15015» —
  خادم SQL لم يردّ على المصافحة خلال 15 ثانية (مشغول/انقطاع لحظي؛ أُعيد إنتاجه محليًا بـ`docker pause sql`). لا كود متزامن يحجب الخيوط في الخادم.
- `DataStore.OpenConnectionAsync` (يمر منه كل فتح اتصال تقريبًا) يعيد المحاولة مرتين بتأخير 1 ثم 3 ثوانٍ عند الأخطاء المؤقتة فقط
  (`IsTransientConnectError`: مهلة -2، أخطاء شبكة/Azure المعروفة، أو رقم 0 بخطورة ≥20 على لينكس)، مع تفريغ مجمّع الاتصالات؛ كلمة المرور الخاطئة
  والقاعدة غير الموجودة تُرمى فورًا. `DataStoreRetryTests`. **لا يعالج خادمًا متوقفًا فعلًا** — يحوّل الانقطاع اللحظي فقط إلى تأخير بدل فشل.

## مراجعة التثبيت (بعد DevExtreme وطبقة المعنى)

مراجعة كود على النطاق `2bb0dff~1..HEAD` طلعت 16 ملاحظة؛ أُصلح 14 وقُبل 2 بوعي:
- أُصلح: `GET /api/ui-config.js` صار `[AllowAnonymous]` (كان يرجع 401 قبل الدخول فلا يُطبَّق الترخيص)؛
  اختيار المفهوم في «تصحيح الأعمدة» عند تعدد المفاهيم للمتطلب (`.wc-concept-pick`) بدل أولها؛
  `SqlColumnRewriter.Rewrite` مرور واحد بنمط مجمّع (التبادل والسلاسل لا تتداخل)؛ `ConceptPriorStore`
  مخطط مرة واحدة + إدراج آمن للتزامن + `LookupManyAsync` (كان N+1 مع DDL لكل عمود)؛ إبطال
  `kpiDeltaCache` عند تحديث الملفات؛ تضييق قواعد العنوان الإنجليزية بحدود كلمات وإزالة «قسم/عمر»
  المطلقة (تقسيم ≠ القسم)؛ حذف `RebuildLegacyAsync` غير القابل للوصول وتحديث التوثيق؛
  `WidgetFeasibilityService.Evaluate` الساكنة تعيد استخدام خريطة المفاهيم (قراءة واحدة لكل بناء)؛
  `WidgetQueryService.QuoteIdentifier` بدل نسخة اقتباس ثانية؛ `looksTemporal` بحدود كلمات
  (Marketing ≠ mar)؛ `templateKey` يُحتفظ به عبر أسئلة المتابعة؛ لون الخط المصغّر من ألوان الحالة
  المحجوزة (`--ok`/`--danger`) لا لوحة السلاسل؛ قواعد الطباعة في jeem.css فقط؛ تعليق index.html.
- مقبول بوعي: `ComputeKpiDeltaAsync` ينفّذ 11 استعلامًا لكل مؤشر (لا يمكن دمجها في GROUP BY على SQL
  عشوائي بأمان لمقاييس غير جمعية مثل AVG) — مخفَّف بذاكرة العميل؛ والبناء المرحلي مُفهرَس بعنوان
  العنصر (عنوان مكرر في قالب واحد يرث جدوى الأول) وهو قرار تصميم موثّق («العنوان ثابت»).
- اختبارات مضافة (`ReviewRegressionTests`): تبادل/سلسلة الأعمدة، حدود كلمات قواعد العنوان،
  `WithConceptHints` (صارت `internal`)، و`Evaluate` الساكنة. 114/114.
- §9 أُعيدت بعد تبديل المكتبة: 213 نموذج JR و22 تفاعلية على 1400px و390px مع تقليل الحركة — بلا
  أخطاء وبلا تمرير أفقي.

## القرارات المعمارية المتّبعة (§4.16+)

### محرك اللوحة التفاعلية (frontend)

كل لوحة من نوع `RenderKind` لها:
- `wwwroot/js/<name>.js` — `window.JEEM_<X>_MOUNT = function mount(root, data, opts = {})`
  بدل IIFE ذاتي التشغيل، يقبل `data` حقيقية أو من مكتبة العرض التجريبي.
- `wwwroot/js/<name>-demo.js` — `window.JEEM_<X>_DEMO` لمعاينة معرض النماذج
  فقط، بنفس أرقام/توزيعات النموذج الأولي لكن بشكل عقد البيانات الجديد.
- قسم CSS في `wwwroot/css/jeem.css` تحت تعليق `/* §4.22 — <name> (<key>) */`.
- في `wwwroot/js/app.js`: دالة `interactive<Name>SkeletonHtml(d)`، فرع
  `else if` في `mountInteractiveDashboard`، قيد في `DASH_GAL_RENDER_ICON`،
  فرع في `dashGalDemoAvailable`، فرع في موزّع `gal-demo-btn`، دالة
  `open<Name>GalDemo(d)`.
- قيد في `Templates/BuiltinTemplates.cs` بـ `RenderKind: "<key>"`.
- وسوم `<script>` في `wwwroot/index.html`.

**المبدأ:** مفردات تصنيف ثابتة (أعمدة كانبان، مراحل مسار مبيعات، فئات
KPI) تبقى في المحرك نفسه — مش بيانات مشروع. أي شيء تاني (أسماء، قيم،
أبعاد) يجي من `data` الممرَّرة.

### موفّر البيانات الحقيقية (backend)

كل لوحة لها `Interactive/<Name>DataProvider.cs` يطبّق `IInteractiveDataProvider`:
- `Contract`: قائمة `InteractiveTableContract`/`InteractiveColumnContract`
  تصف الجداول/الأعمدة المنطقية المطلوبة بالعربية — تُستخدم كمدخل لمطابقة
  بمساعدة الذكاء الاصطناعي عبر `InteractiveContractMatcher.MatchAsync`
  (تطابق جداول المشروع الحقيقية، وتُعيد التحقق منها مقابل الكتالوج الفعلي
  قبل الثقة بها — لا تثق أبدًا باسم رجعه النموذج فقط).
- يُسجَّل كـ singleton في `Program.cs` (قسم "§4.22 — 11-dashboard batch").
- يستخدم `Interactive/InteractiveRowHelpers.cs` المشتركة
  (`BuildSelect`/`Str`/`Num`/`Bool`/`ParseDate`/`DateStr`) بدل تكرارها.

**مبدأ التصميم المتكرر:** اشتق أكبر قدر من البيانات من أقل عدد من الجداول
الخام (سجلّ واحد على مستوى الصف غالبًا كافٍ) بدل طلب عدة جداول مُجمَّعة
مسبقًا ممكن تتعارض حسابيًا مع بعضها. مثال: `supply-command` كل اتجاهه
الهرمي (سنة←ربع←شهر) مُشتق من سلسلة شهرية واحدة؛ `saas-metrics` شلال
الدخل وتحليل الاحتفاظ كلاهما من سجلّ لقطات أسبوعية واحد.

**لا تلفيق أبدًا:** رقم خارجي بطبيعته (نسبة LTV:CAC، العائد على الإنفاق
الإعلاني، مستهدف SLA) يصير حقل مطلوب/اختياري صريح في العقد، مش معادلة
مُخترَعة لحسابه من بيانات تانية.

**تسلسل JSON:** استخدم أسماء خصائص صريحة بحروف صغيرة أول كل كلمة
(camelCase) في الـ anonymous objects دايمًا — لا تعتمد على افتراض وجود
naming policy تلقائية في السيريلايزر.

### التحقق

- `dotnet build` بعد كل موفّر/محرك.
- اختبارات وحدة مستهدفة في `backend/ChatToDashboard.Api.Tests/` للحسابات
  الأكثر عرضة للخطأ (تجميع تواريخ، رياضيات دفعات/احتفاظ، نوافذ توقع
  بالمتوسط المتحرك) — ضروري لأن **مسار المطابقة بالذكاء الاصطناعي الحي
  (رفع جداول حقيقية فعلًا واختباره) محتاج مفتاح OpenAI/Anthropic خاص
  بتطبيق جيم نفسه** (مش مفاتيح الجلسة) — تأكد منه في `appsettings.json`/
  user-secrets قبل ما تفترض إن التحقق الحي مش ممكن.
- تحقّق حيّ عبر Playwright: شغّل السيرفر محليًا **على SQL Server لا SQLite** (قرار المستخدم: لا
  تشغيل محلي على SQLite إطلاقًا؛ منذ 2026-11-02 أُزيل دعم SQLite من الكود كله: لا `DbProvider` ولا
  `DataStore.Provider`، وحزمة `Microsoft.Data.Sqlite` محذوفة من مشروع API، و`DatabaseProvider=Sqlite` يوقف الإقلاع
  برسالة. **`ClientDbProvider` في التكاملات شيء آخر**: نوع قاعدة بيانات العميل لمشروع `IntegrationConnector`
  المستقل الذي ما زال يدعم SqlServer/Sqlite عند العميل ولم يُمس) بـ
  `ASPNETCORE_ENVIRONMENT=Development ASPNETCORE_URLS=http://127.0.0.1:5050 dotnet bin/Debug/net8.0/ChatToDashboard.Api.dll`.
  بيئة Development ضرورية لأن سلسلة الاتصال `ConnectionStrings:DataDb` (قاعدة `ChatToDashboard` على
  `OL-MHGOMAA\SQLEXPRESS`) ومفاتيح الموديلات في user-secrets للمشروع (`chat-to-dashboard-api`)، ولا تُقرأ في
  Production. تأكد في السجل من «database: SqlServer». سجّل دخول بمنظمة «المنظمة الافتراضية»
  (slug `المنظمة-الافتراضية`) وحساب `admin` (كلمة المرور في user-secrets تحت `Auth:SeedAdmin`)، افتح معرض
  النماذج → التصنيف المناسب → زر المعاينة التجريبية، وتأكد من الشكل وعدم وجود أخطاء جافاسكربت.
  القاعدة حقيقية فيها ملفات العميل التجريبية، فلا تحذف منها شيئًا أثناء الفحص.

## مالك المنصّة المستقل بلا منظمة (2026-11-26) ✅

- **القرار** (الخيار «ب» من المستخدم): مالك المنصّة حساب مستقل بلا منظمة يدير المنصّة فقط ولا يدخل أي منظمة؛ و`admin` القديم بقي
  مسؤول «المنظمة الافتراضية» (بلا صفة مالك المنصّة) فتبقى كل تصاميمه ولوحاته واختياره للكيان باسمه.
- **الحساب**: `AppUser{IsPlatformOwner = true, OrganizationId = null, Role = Admin}`. الإقلاع (Program.cs بعد زرع المسؤول) ينشئه من
  `Auth:PlatformOwner:Username` (افتراضيًا `owner`) و`Auth:PlatformOwner:Password` في user-secrets، أو بكلمة عشوائية تُسجَّل مرة في تثبيت جديد
  تمامًا؛ **على قاعدة قائمة بلا كلمة مضبوطة لا يُنشأ شيء** ويبقى المالك القديم داخل منظمته (حتى لا يفقد نشر قائم كـ Azure صلاحية المنصّة).
  متى وُجد مالك مستقل: `DemoteOrganizationOwnersAsync` ينزع الصفة عن أي حساب داخل منظمة (يبقى مسؤولها). `Auth:PlatformOwner:ResetPassword`
  لاستعادة كلمته. `Auth:SeedAdmin` (والزرع الأول و`ResetPassword` الخاص به) صار لمسؤول المنظمة الافتراضية لا لمالك المنصّة.
  **`Auth:ResetAllPasswordsTo`** (سيرفر التيست فقط، مضبوط `123qwe` في env الـ pipeline): **مرة واحدة فقط** (أول إقلاع بعد ضبطها)، بعد كل زرع وإعادة ضبط،
  تصير كلمة مرور كل الحسابات المحلية (كل المنظمات + المالك) هذه القيمة (`SetAllLocalPasswordsOnceAsync`)؛ التطبيق يُسجَّل في `dbo.StartupMarkers` ببصمة
  القيمة فلا يتكرر، وتغيير القيمة يطبّقها مرة جديدة؛ حسابات AD والتفعيل لا تُمس. لا يُضبط محليًا ولا في appsettings.
  `BackfillMissingOrganizationAsync` يتخطّى حسابات `IsPlatformOwner` بلا منظمة. **على Azure**: يلزم متغير `Auth__PlatformOwner__Password` ليُفصل الحسابان.
- **الدخول**: `POST /api/auth/platform-login {username,password}` (حسابات مالك مستقلة محلية فقط؛ حساب منظمة يُرفض بـ401، والمالك لا يدخل من
  `/api/auth/login` لأنه ليس في أي منظمة). الصفحة `/platform` (عبر الاحتياطي) تعرض شريط «دخول إدارة المنصّة»؛ الخروج يعود إليها.
- **البوابة** `Users/PlatformGate.cs` (وسيط Program.cs قبل EntityGate، مختبَر): المالك المستقل يصل فقط إلى `/api/auth`, `/api/organizations`,
  `/api/templates`, `/api/schema-aliases`, `/api/llm-settings`؛ غيرها 403 بالرمز `platform_only`. `templates/feasibility` تعيد قائمة فارغة له.
- **إعدادات الموديلات ومفاتيحها** (`LlmSettingsController`) صارت بسياسة `PlatformOwner` لا `Admin` (كانت متاحة لمسؤول أي منظمة وهي تسري على الكل)؛
  بندا «الإعدادات» و«مفاتيح الموديلات» انتقلا من قائمة «الإدارة» إلى قائمة «المنصّة».
- **الواجهة**: `isPlatformMode()` (مالك بلا منظمة) → `PLATFORM_SCREENS` فقط (المنظمات، مكتبة النماذج بلا تبويب «معاني الأعمدة»، الإعدادات، مفاتيح
  الموديلات)، `startApp` يحمّل الكتالوج ويفتح «المنظمات» بلا كيانات ولا مصادر، وأي شاشة أخرى تُحوَّل إلى «المنظمات».
- تحقق حي (SQL Server + puppeteer على 1400 و390): المالك يدخل من `/platform` ويرى 4 شاشات فقط، الكتالوج والإعدادات تعمل، المحادثة تُحوَّل للمنظمات،
  واجهات البيانات 403؛ `admin` يدخل من رابط منظمته بلا قائمة المنصّة ولا الإعدادات (403 على المنظمات والإعدادات) وباقي شاشاته 200؛ بلا أخطاء JS
  وبلا تمرير أفقي. `PlatformGateTests` — 342/342.

## الأنظمة الخارجية في `Sources:Systems` — خاصية `Enabled`

- `SystemSource.Enabled` (افتراضيًا true). `false` = النظام مخفي تمامًا كأنه غير معرَّف: لا يُحمَّل عند الإقلاع ولا
  يُحدَّث (`refresh` يعيد 404) ولا يظهر في «المصادر» ولا يراه الموديل. كل الاستهلاك يمر من `SourceOptions.ActiveSystems`
  لا من `Systems` مباشرة — أي مستهلك جديد يستخدمها.
- «نظام المشتريات» (`procurement`، بوابة `platformtest.ahad.sa`) معطَّل حاليًا في appsettings.json بقرار المستخدم
  (2026-10-29) لأن البوابة غير متاحة؛ أعده إلى true عند الحاجة. التكامل المستقل «نظام المشتريات» في
  «التكاملات» (IntegrationConnector) شيء آخر ولم يُمس.

## حالة القاعدة الحقيقية (SQL Server) — إعادة ضبط 2026-10-29

- بطلب المستخدم حُذفت كل المنظمات وملفاتها (صفوف 26 جدول مستأجرين بـ TRUNCATE + إسقاط جداول الرفع ومخططات
  `proj_*`)، مع الاحتفاظ بمكتبة الأسماء وسوابق المفاهيم وإعدادات/مفاتيح الموديلات وتعديلات القوالب، وبكل جداول
  `dbo` (KPI/OKR/All…) لأنها ليست من التطبيق. نسخة احتياطية كاملة قبل الحذف:
  `C:\Program Files\Microsoft SQL Server\MSSQL16.SQLEXPRESS\MSSQL\Backup\ChatToDashboard_before_reset_20261029.bak`.
- المنصة تبدأ الآن بـ«المنظمة الافتراضية» وحساب `admin` (مالك المنصّة، كلمة مروره في user-secrets تحت
  `Auth:SeedAdmin:Password`) وهو من ينشئ المنظمات من `POST /api/organizations` (شاشة «المنظمات»).
- **`Auth:SeedDemoOrganization`** (appsettings.json، افتراضيًا false): كان Program.cs يزرع «شركة النموذج التجريبي»
  بحسابي `org.admin`/`project.owner` في كل إقلاع ويعيد إنشاءها إن حُذفت. فعّله true في بيئة عرض فقط.
- درس تشغيلي: حذف `usage_Log` بـ DELETE فشل بـ«insufficient memory in the buffer pool» (184 صفًا بحجم 231MB نصوصًا)
  على جهاز بذاكرة شبه معدومة؛ `TRUNCATE` لكل جدول في دفعة مستقلة هو الطريق. لا مفاتيح أجنبية في القاعدة.

## مخطط القاعدة: `dbo` بدل `staging` (2026-11-02)

- بقرار المستخدم انتقلت كل جداول التطبيق (31 جدولًا) من مخطط `staging` إلى `dbo` بـ `ALTER SCHEMA dbo TRANSFER` مع
  حفظ البيانات، وحُذف مخطط `staging`. الكود: `DataStore.SqlServerSchema = "dbo"` وكل الأسماء الثابتة `[dbo].[X]`
  و`OBJECT_ID('dbo.X')`. مخططات المشاريع `proj_<id>` كما هي. نسخة احتياطية قبل النقل:
  `ChatToDashboard_before_dbo_move_20261102.bak` في مجلد Backup بتاع SQLEXPRESS.
- تبعة أمنية واعية: الموديل يرى كل أعمدة `dbo` (`GetSchemaAsync` بـ `@shared = dbo`)، فأي جدول غريب يوضع في `dbo`
  يصير مرئيًا للذكاء الاصطناعي. القاعدة الآن للتطبيق وحده.
- أسماء `staging_x` في قوالب `Templates/BuiltinDashboards*.cs` والاختبارات أسماء افتراضية (placeholders) من عهد
  SQLite لا أسماء جداول حقيقية، وتُطابَق على جداول العميل عند البناء؛ لم تُغيَّر.

## إزالة «مجلد البيانات» وملف العينة (2026-11-02)

- بقرار المستخدم حُذف `data/sample_sales.csv` وآلية `DataFolderLoader` (المسح والتحميل عند كل إقلاع + `DataFolderPath`
  في appsettings/Dockerfile/docker-compose/pipeline). ما بقي من الصنف صار `Data/TabularFileParser.cs`: دوال ساكنة
  فقط (`ReadCsv`/`ReadXlsx`/`InferTypes`/`SanitizeTableName`) يستخدمها رفع الملفات والأنظمة الخارجية.
- `AnalyticsTools` و`WidgetQueryService` و`DataController` تقرأ الكتالوج من `DataStore.GetSchemaAsync` مباشرة.
  `POST /api/data/refresh` صار يعيد تحميل الأنظمة الخارجية المفعَّلة فقط.
- `DocumentSearchService` (RAG، `EnableRag=false`) كان يفهرس مستندات المجلد نفسه؛ بلا مجلد لم يعد يُستدعى `Reindex`
  من أي مكان، فالصنف وأداة `search_documents` معطَّلان فعليًا — مرشّحان للحذف لاحقًا إن لم تُعد RAG على ملفات المستودع.
- لا بيانات مشتركة افتراضية الآن: كل جدول إما ملف مرفوع في `proj_<id>` أو نظام خارجي في `dbo`.

## جاهزية النشر على Azure بعد تغييرات 2026-11 (قرار المستخدم: كل شيء يعمل هناك عدا محادثة Claude)

- **ترحيل المخطط تلقائي**: `DataStore.MigrateLegacyStagingSchemaAsync` يعمل عند كل إقلاع قبل أي مخزن (Program.cs بعد
  `EnsureDatabaseExistsAsync`): ينقل كل جدول في `staging` لا نظير له في `dbo` بـ `ALTER SCHEMA TRANSFER` (البيانات
  والفهارس كما هي)، يعيد كتابة `repo_Files.TableName` ذات البادئة القديمة، ويحذف المخطط إن فرغ. جدول له نظير في `dbo`
  يُترك مع تحذير. مُتحقَّق منه محليًا بجدول تجريبي (صفّان انتقلا، المخطط حُذف، الدخول القديم يعمل). لا SQL يدوي على
  قاعدة الإنتاج مطلوب.
- **محادثة Claude على Azure**: لا Claude Code CLI في الحاوية بعد، فالـ pipeline يضبط `ClaudeCli__Enabled: "false"`
  (البند يختفي من القائمة، و`status.enabled=false`). خادم MCP الداخلي يُسجَّل لكنه بلا فائدة دون الـ CLI. تفعيلها لاحقًا =
  تثبيت الـ CLI وتسجيل دخوله داخل الصورة + إزالة هذا السطر.
- «نظام المشتريات» معطَّل في appsettings؛ لتفعيله على Azure دون تعديل الملف: متغير بيئة `Sources__Systems__0__Enabled=true`.
- **استعادة كلمة مرور مالك المنصّة على نشر قائم** (2026-11-03): الزرع في Program.cs لا يعمل إلا على قاعدة بلا حسابات،
  فأُضيف `Auth:SeedAdmin:ResetPassword` (افتراضيًا false): true عند الإقلاع يعيد كتابة كلمة مرور حساب مالك المنصّة المحلي
  الحامل لاسم `Auth:SeedAdmin:Username` من `Auth:SeedAdmin:Password` (ويفعّله)، أو **ينشئه** مالكَ منصّة في المنظمة
  الافتراضية إن لم يوجد (اسم جديد = حساب جديد)، ثم يسجّل تحذيرًا بإزالة العلم؛ بلا كلمة أو مع أكثر من حساب بالاسم لا يغيّر
  شيئًا. على Azure: `Auth__SeedAdmin__ResetPassword: "true"` **مفعَّل الآن في env الـ pipeline** (المستخدم بلا وصول للقاعدة
  هناك) مع `SEED_ADMIN_PASSWORD` التي يحلّها القالب `deploy-app.yml@platform` بـ `$(VAR)` من مجموعة المكتبة `ai-dashboard`
  أو متغيرات الـ pipeline؛ يُعاد إلى false بعد أول نشر ناجح. البديل الفوري بلا نشر: UPDATE على
  `dbo.AppUsers.PasswordHash` بتجزئة بصيغة `PasswordHasher` (`100000.<salt b64>.<hash b64>`، PBKDF2-HMACSHA256) —
  سكربت جاهز في `Claude outputs/azure-reset-admin-password.sql` (مجلد غير متتبَّع؛ لا يُرفع).
- لوحات محفوظة قديمة في `DashboardHistory` قد تحمل SQL بأسماء `staging.sys_*`؛ لا يُعاد كتابتها تلقائيًا (نادرة، والنظام
  الوحيد معطَّل).

## المستودعان: GitHub (`origin`) و Azure DevOps (`azure`) من مجلد واحد

- هذا المجلد وحده يكفي. `origin` = GitHub (فرع العمل `claude/chat-to-dashboard-app-at0up6`)، و`azure` = Azure DevOps
  (`THQ_MVPs/AI_Dashboard`). المجلد القديم `chat-to-dashboard-Azure/` لم يعد مطلوبًا للمزامنة.
- التاريخان رُبطا مرة واحدة بدمج `-s ours --allow-unrelated-histories azure/develop` (الشجرة بقيت شجرة GitHub)،
  فصار `develop` على Azure سلفًا لفرعنا وكل دفع بعده fast-forward بلا force. قبل الربط أُعيدت إصلاحات Azure الخاصة
  (ترحيل الأعمدة الناقصة backfill في 13 مخزنًا، نسخ `IntegrationConnector/` في Dockerfile، و`azure-pipelines.yml`) إلى الفرع.
- `remote.azure.push` مضبوط على `claude/chat-to-dashboard-app-at0up6:feature/newSaaS`، فالدورة:
  `git pull origin claude/chat-to-dashboard-app-at0up6` ثم `git push origin` ثم `git push azure`، وبعدها PR من
  `feature/newSaaS` إلى `develop` على Azure (الـ pipeline يعمل على `develop`).
- `frontend/node_modules` كان متتبَّعًا بالخطأ على Azure (5265 ملفًا، سبب بطء النسخ القديم) ويُحذف من هناك مع أول PR؛ وهو في
  `.gitignore` أصلًا. أي إصلاح خاص بالنشر يُكتب هنا ويُدفع للاثنين حتى لا يتباعد المستودعان ثانية.

## منشئ العروض (`Decks/`) — صفحة على مستوى المشروع تحت «المحلل الذكي»

- **القرار**: شاشة «العروض التقديمية» (مستوى المنظمة، رفع HTML جاهز) بقيت كما هي. الجديد شاشة `screen-decks`
  («منشئ العروض» في القائمة بعد «المحلل الذكي»، ضمن `PROJECT_SCOPED_SCREENS`): محادثة يسارًا ومعاينة/محرر يمينًا،
  يبني عرضًا من **مواصفة JSON منظّمة** (`DeckSpec`) لا HTML خام، فيُحرَّر يدويًا ويُصدَّر ويُنشر.
- **النموذج** `Decks/DeckModels.cs`: `DeckSpec{title,subtitle,theme,slides[]}` مع `Normalize()`؛ تخطيطات الشريحة
  `title|section|bullets|two-column|kpis|chart|table|image|tasks|quote`؛ `DeckChart{type: bar|line|pie, labels, values|series, unit}`،
  `DeckTable`، `DeckKpi`، و`DeckEditable{key,kind}` لكتلة المهام القابلة للتعديل عبر بيانات العرض. المخزن `DeckStore`
  (جدول `dbo.Decks` بالمشروع والمنشئ والمواصفة JSON و`PresentationId` إن نُشر).
- **القوالب** `DeckTemplates.cs`: 20 نموذجًا في 9 تصنيفات بمفاتيح ثابتة (`mgmt`, `sales`, `projects`, `finance`, `hr`,
  `marketing`, `ops`, `cx`, `general`؛ الأسماء والأيقونات في `DK_CATS` في app.js — لا تُعاد تسميتها) بعناوين وشرائح ونوايا
  بيانات، و`Hint` نوع الرسم أو عناوين العمودين (`أ|ب`). `GET /api/decks/templates` يعيد لكل قالب جدوى حتمية بنفس آلية
  اللوحات (`WidgetRequirementResolver.Resolve(title,intent)` + `WidgetFeasibilityService.Evaluate`) تظهر شارة «✓/◐/! n من m ببياناتك».
- **معرض «عرض جديد»** (`deck-gallery-modal` في index.html، يعيد استخدام أنماط `.dash-gallery-box`): بطلب المستخدم نفس تجربة
  معرض «لوحة جديدة» — زر «جديد» في الشريط أو بطاقة «عرض جديد» في حالة البداية يفتحانه؛ تصنيفات بعدّاد، بحث، بطاقتا
  «عرض فارغ»/«اطلب من جيم»، وبطاقة لكل نموذج مصغّرتها **شريحة حقيقية من المحرك** (أول شريحة مؤشرات/رسم/جدول)، ثم معاينة
  (قائمة الشرائح + الجدوى + «استخدم هذا النموذج») ثم «معاينة بأرقام توضيحية» تعرض العرض كاملًا بالتنقّل (`openDeckGalDemo`).
  البيانات التجريبية في `wwwroot/js/jeem-deck-demo.js` (`JEEM_DECK_DEMO.build(template)`: مصفوفة لكل مفتاح نموذج بترتيب
  شرائحه + احتياطي حسب التخطيط لأي نموذج جديد بلا بيانات) — **للمعرض فقط**، والبناء الحقيقي يبدأ فارغًا ويُملأ من
  بيانات المشروع. لوحة العرض بلا عرض مفتوح تعرض حالة بداية (`.dk-start`) + عروض المشروع المحفوظة فقط.
- **هوية المشروع** (`Decks/DeckBrandStore.cs`، جدول `dbo.DeckBrands` صف لكل مشروع): `DeckBrand{name,tagline,logo(data URL PNG ≤400KB),
  primary,secondary,accent,font(من قائمة `DeckBrand.Fonts`),footer}` مع `Validate()` (مختبَرة). `GET/PUT/DELETE /api/decks/brand`
  (التعديل للمسؤول أو مالك/محرّر المشروع عبر `ProjectStore.ListRolesAsync`؛ الباقي عرض فقط). **لا تُحفظ داخل مواصفة العرض**:
  الواجهة ترفقها `spec.brand` عند الرسم فقط (`dkSpecForSave` يحذفها قبل الحفظ/الإرسال للموديل)، والخادم يرفقها من المخزن عند
  النشر (`Publish`) وتصل مع طلب PPTX (`DeckPptxRequest.Brand`: شعار على كل شريحة + ألوان العناوين والمؤشرات + تذييل) — فأي
  تغيير يسري على كل النماذج والمعاينات والعروض الجديدة فورًا وعلى المنشورة عند إعادة نشرها. المحرك `jeem-deck.js`: متغيّرات
  `--jd-primary/--jd-secondary/--jd-accent/--jd-font` من `brandVars(spec)` (تدرّج شريحة العنوان، لون العناوين والمؤشرات، الخط)،
  `.jd-logo` (أعلى اليسار في شرائح المحتوى وفي منتصف شريحة العنوان)، والتذييل في سطر المصدر وفي `.jd-foot` لشريحة العنوان؛
  `thumbnail(slide, index, spec)` يأخذ المواصفة للألوان. الصفحة المنشورة تحمّل خط الهوية من Google Fonts (`DeckHtmlExporter`).
  الواجهة: زر «🎨 الهوية» في شريط أدوات منشئ العروض (`.dk-always` لا يُعطَّل في حالة البداية) يفتح `deck-brand-modal`: اسم،
  شعار (يُصغَّر في المتصفح إلى 512px ويُحوَّل PNG في `dkbLogoFromFile`)، 3 ألوان، خط، تذييل، ومعاينة حيّة بشريحتين،
  حفظ/إعادة الافتراضي. تحقق Playwright على الـ mock: المعاينة الحيّة، الحفظ يطبّقها على مصغّرات المعرض الـ20 والعرض التوضيحي
  والمحرر، الحفظ لا يرسل `brand`، طلب PPTX يحملها، إعادة الافتراضي تزيل الشعار، بلا تمرير أفقي على 390px.
- **خطوط الشركة** (`Decks/DeckBrandFontStore.cs`، جدول `dbo.DeckBrandFonts` بالبايتات في القاعدة): قسم «خطوط الشركة» في نافذة الهوية
  يرفع ttf/otf/woff/woff2 (≤6MB للملف، ≤12 للمشروع) عبر `POST /api/decks/brand/fonts` (multipart `files` متعددة + `family` اختياري):
  العائلة والوزن والميل تُقرأ من جدول `name` في ملفات sfnt بمحلّل صغير بلا مكتبة (`ReadSfntNames`: nameID 16/17 تغلب 1/2؛
  `WeightStyleOf` من العائلة الفرعية)، وملفات woff/woff2 تأخذ العائلة من اسم الملف. `DELETE brand/fonts/{id}` (ويعيد الهوية
  إلى الخط الافتراضي إن كانت تختار عائلة لم يبقَ لها ملف)، و`GET brand/fonts/{id}/file` **بلا دخول** مع تخزين مؤقت 30 يومًا
  (الصفحة المنشورة داخل iframe بأصل معتم بلا كوكي؛ المعرّف عشوائي 16 hex والخط ليس سرًّا). `DeckBrand.FontFaces` تُملأ من
  المخزن عند القراءة والنشر فقط (`BrandWithFontsAsync`) ولا تُخزَّن؛ `Validate(uploadedFamilies)` يقبل العائلات المرفوعة في
  `Font` إلى جانب القائمة الحرة. الحقن: الواجهة `dkInjectBrandFonts` (وسم `<style id="dk-brand-fonts-css">` بقواعد
  `@font-face` من `brand.fontFaces`/`uploadedFonts`) فتعمل في المحرر والمعرض والمعاينة الحيّة؛ الصفحة المنشورة عبر
  `DeckHtmlExporter` (`DeckBrandFont.FontFaceCss`)؛ وPPTX يسمّي العائلة في `a:latin`/`a:cs` لكل نص (`PptxBuilder.TextBox(typeface:)`)
  فيظهر على أي جهاز الخط مثبّت عليه (لا تضمين للخط داخل الملف). قائمة الخط في النافذة مجموعتان: «خطوط الشركة (مرفوعة)»
  و«خطوط حرة (Google Fonts)». اختبارات `DeckBrandFontTests` (TTF حقيقي إن وُجد، ملف تالف، الأوزان، @font-face، قبول العائلة
  المرفوعة). تحقق Playwright على الـ mock برفع DejaVuSerif عادي+عريض: الصفان، `document.fonts` 400/700 loaded، المعاينة والمعرض
  بالخط، الحفظ يحمل `fontFaces`، الحذف يعيد الافتراضي، بلا تمرير أفقي على 390px.
- **قالب الشركة PowerPoint — المرحلة 1 ✅** (طلب المستخدم: «نفس الخلفية ونفس الصفحات» في الويب لا الألوان فقط؛ رفض LibreOffice،
  والموديل لا يرسم): محرّك حتمي `Decks/PptxSvgRenderer.cs` يحوّل تخطيط/شريحة/أساس إلى SVG بالإحداثيات نفسها (EMU÷9525 = px):
  الخلفية (لون/تدرّج/صورة، بالوراثة صفحة←تخطيط←أساس)، أشكال الأساس والتخطيط غير المحجوزة ثم الصفحة، `prstGeom` (مستطيل، مدوّر،
  بيضاوي، خطوط/موصّلات، مثلث، معيّن، أسهم، شيفرون، سداسي، أسطوانة…؛ غير المعروف ← مستطيل) و`custGeom` (moveTo/lnTo/cubic/quad/arcTo/
  close بتحجيم مسار w/h)، تعبئة (solid/grad خطي/blip بقص clipPath/noFill أو من `p:style`)، حدود (عرض، لون، شرطات)، ألوان الثيم
  عبر `clrMap` مع `lumMod/lumOff/alpha/tint/shade/satMod` (HSL)، الصور مع `srcRect` (svg متداخل) و`alphaModFix`، المجموعات
  (`chOff/chExt` → تحويل محلي)، الجداول، الرسوم البيانية كمنطقة «رسم بياني»، والنص داخل `foreignObject` (XHTML) ليلتفّ ويعمل RTL
  تلقائيًا للعربي: وراثة الحجم/اللون/الخط/الغامق/التنقيط من lstStyle الشكل ← المحجوز في التخطيط ← المحجوز في الأساس ← `txStyles`؛
  `bodyPr` (هوامش، anchor، `normAutofit fontScale`)؛ المحجوز بلا نص على التخطيط يُعرض بنص المطالبة باهتًا، وعلى الشريحة لا يُعرض.
  يُتجاهل: الظلال/التأثيرات/SmartArt. **EMF/WMF** تُعلَّم بإطار أحمر «غير مدعومة» (`Unsupported`؛ التحويل على Windows مؤجَّل).
  الصور تُحال عبر `MediaUrl` (data URL في الاختبارات، `/api/decks/brand/template/{tid}/media/{name}` في المنصة).
  `Decks/DeckBrandTemplateStore.cs`: قالب واحد لكل مشروع (`dbo.DeckBrandTemplates` بالبايتات + `InfoJson`، و`dbo.DeckBrandTemplatePages`
  SVG لكل صفحة تُرسم مرة عند الرفع)؛ `Analyze` يعيد `TemplateInfo` (الحجم، ألوان الثيم، أكثر الخطوط، تخطيطات بأسمائها وأساسها
  وأماكنها المحجوزة كنسب `TemplatePlaceholder{type,idx,x,y,w,h,prompt}` وعدد الصفحات التي تستخدمها، وصفحات الأمثلة بعنوانها وعدد
  نصوصها ورسومها) ويعلّم `generic` التخطيطات الافتراضية (أسماء PowerPoint الإنجليزية القياسية غير المستخدمة) فتُخفى افتراضيًا.
  API: `GET/POST/DELETE /api/decks/brand/template` (≤64MB، .pptx/.potx، صلاحية الهوية نفسها؛ `?all=true` يُظهر الافتراضية)،
  `GET …/template/{tid}/pages/{layout|slide}/{i}.svg` و`…/media/{name}` **بلا دخول** مع تخزين مؤقت (ذاكرة بايتات 15 دقيقة).
  الواجهة: قسم «قالب الشركة (PowerPoint)» في نافذة الهوية: رفع/استبدال/حذف، ملخص وتحذيرات، تبويبا «التخطيطات/الصفحات الجاهزة»
  بمصغّرات **SVG مضمّنة** (تُجلب بثلاث قنوات متتابعة؛ داخل `<img>` لا تُحمَّل الصور الخارجية ولا يُرسم foreignObject)، وخيار إظهار
  الافتراضية. قياس على قالب ثقة (19.8MB، 4 أساسات، 69 تخطيطًا منها 33 افتراضية، 73 صفحة، 1,871 صورة): كل الصفحات تُرسم بلا أخطاء
  وبدقة عالية (الخلفيات والشعارات صور فتطابق، الأشكال والمجموعات والنصوص في مكانها)؛ النواقص: 12 EMF، وخط Tanseek غير متاح
  (يُحل برفع ملفاته من قسم الخطوط). اختبارات `PptxSvgRendererTests`/`DeckBrandTemplateAnalyzeTests` (ملف مولَّد دائمًا + قالب المستخدم
  إن وُجد في scratchpad بكتابة SVG لكل صفحة للفحص البصري بـ Playwright).
- **قالب الشركة — المرحلة 2 ✅ (الشرائح على صفحات القالب)**: التحليل يستنتج لكل تخطيط **أدوار** الأماكن المحجوزة
  (`TemplatePlaceholder.Role`: title = ctrTitle/title أو أعلى محجوز بمطالبة «عنوان»/قصير، subtitle، body = أكبر مساحة متبقية، pic) مع
  حجم/لون/خط/محاذاة النص من `lstStyle lvl1pPr defRPr` للتخطيط، و`TemplateDefaults{title,section,content,end}` بالاسم ثم البنية
  (`GuessDefaults`؛ على قالب ثقة: Cover Slide / Separator2 / 1_General Slide / End Cover) قابلة للتعديل من 4 قوائم في قسم القالب
  (`PUT /api/decks/brand/template/defaults`). لكل تخطيط نسخة SVG ثانية **بلا الأماكن المحجوزة** (`RenderLayoutBackground`، kind `bg`،
  `TemplatePage.BgUrl`) تُستخدم خلفيةً — النسخة بالمطالبات للمعرض فقط. المواصفة: `DeckSpec.Template` تُرفق عند الرسم/النشر فقط (الواجهة
  من `DK.template`، والخادم في `Publish` ما لم يكن `templateMode == "off"`)، `DeckSpec.TemplateMode` ("off" يعطّل القالب للعرض كله؛
  زر «🏢 القالب: مفعّل/معطّل» في شريط الأدوات)، و`DeckSlide.Page{kind: layout|slide|none, index}` لصفحة بعينها (قائمة «صفحة القالب»
  في مفتّش الشريحة: تلقائي / بلا قالب / التخطيطات / الصفحات الجاهزة). المحرك `jeem-deck.js`: `templatePage(spec, slide)` يحسم الصفحة
  (صريحة أو الافتراضية بحسب التخطيط)، و`renderOnTemplate` يرسم `.jd-slide.jd-tpl` بنسبة أبعاد القالب (`--jd-ar`): خلفية `.jd-tpl-bg`
  (SVG يُجلب مرة ويُخزَّن في `svgCache`) + صناديق `.jd-box` مطلقة بإحداثيات الأماكن المحجوزة (نسب مئوية) للعنوان والفرعي والمحتوى
  بحجم خط pt→cqw ولون المحجوز؛ بلا محجوز محتوى يُصنَّع صندوق تحت العنوان؛ **الصفحة الجاهزة** (kind slide) تُعرض كما هي مع العنوان فقط
  (رسوماتها تشغل المساحة). `bodyHtml(slide, L, ce, ed)` صار مشتركًا بين الشكلين. شعار الهوية والتذييل لا يُرسمان في وضع القالب (القالب
  يحملهما). تحقق Playwright على الـ mock بقالب ثقة: بلا قالب الشكل الافتراضي، بعد الرفع الغلاف بعنوان 72pt بلون 38B6E7 في مكانه
  وخلفية الدوائر والشعار والتذييل، شريحة المؤشرات والرسم على «1_General Slide» بلا نصوص مطالبة، التعديل المباشر يحدّث المواصفة،
  اختيار صفحة جاهزة/بلا قالب/تعطيل، الحفظ لا يرسل `template`/`templateMode` الافتراضي، مصغّرات المعرض الـ20 على القالب، بلا تمرير
  أفقي على 390px. نافذة الهوية صارت قابلة للتمرير (`max-height: calc(100vh - 32px)`). **المرحلة 3** (تصدير PowerPoint فوق القالب
  بالتخطيطات والشرائح الأصلية) لم تبدأ — PPTX الحالي ما زال بالأساس المولَّد.
- **استيراد ملف موجود** (`Decks/DeckImporter.cs`، `POST /api/decks/import` multipart `file` + `refine` + `title`، ≤25MB):
  بطاقة «استيراد ملف موجود» في معرض «عرض جديد» تفتح `deck-import-modal`. الاستخراج **حتمي بلا موديل**: PPTX بـ OpenXML (عنوان
  من placeholder العنوان، فقرات/أسطر النص كنقاط بلا رموز التنقيط، جداول `a:tbl`، صور مضمّنة ≤600KB حتى 20، وأول سلسلة من رسوم
  الأعمدة/الخط/الدائري عبر `ChartPart` → `DeckChart`، وملاحظات المتحدث)، PDF بـ PdfPig (كلمات → أسطر بالإحداثي → أول سطر عنوان،
  دمج الأسطر فقرات، النقاط بالرموز)، HTML بقارئ regex خفيف بلا مكتبة (إزالة script/style/svg، العناوين تبدأ شرائح، p/li/div نقاط،
  الجداول، صور data URL فقط والخارجية تُذكر في `warnings`). `ToSpec`: شريحة عنوان من الصفحة الأولى إن كانت عنوانًا فقط، نقاط
  بحد 8 لكل شريحة (+ «تابع»)، 2–6 نقاط بصيغة «تسمية: رقم» → شريحة kpis، جدول/رسم/صورة شريحة لكل منها، حد 30 شريحة.
  خيار «تحسين الترتيب بالذكاء الاصطناعي» = نداء واحد بلا أدوات (`RefineAsync`، الصور تُستبدل بمعرّفات قبل الإرسال وتُعاد بعده؛
  أي فشل يُبقي الحتمي ويضيف ملاحظة). العرض يُنشأ بـ `templateKey` null ويُفتح في المحرر بهوية المشروع. اختبارات
  `DeckImporterTests` (PPTX مولَّد ببنّائنا ذهابًا وإيابًا، HTML بعناوين/قوائم/جدول/صورة/script، PDF يدوي بسيط، امتداد مرفوض).
  تحقق Playwright على الـ mock: البطاقة، أخطاء بلا ملف/امتداد خاطئ، استيراد يفتح المحرر برسالة الملخص، بلا تمرير أفقي على 390px.
  **درس من صفحة المستخدم «دور الإدارة في مشروع الخوارزمي»** (تطبيق تفاعلي بناه Claude): محتواها الحقيقي في مصفوفات
  جافاسكربت (`R`/`P`/`L`) وكتلة `tk-data` JSON لا في الوسوم، فالاستخراج الحتمي أعاد هيكل الواجهة فقط (أزرار، تلميحات، «لديك
  تعديلات غير محفوظة»). الإصلاح: (1) قارئ HTML يتجاهل شجرة `nav/button/input/select/form` و`aria-hidden=true` و`role=tab|tablist|
  button` (مكدّس `skipTag/skipDepth`)، يجمع `<a href=http…>` في `ImportedPage.Links` → شريحة «روابط»، ويحذف رسائل الواجهة
  (`UiTextRx`)؛ **لا يتجاهل سمة `hidden`** لأن تبويبات الصفحة المخفية محتوى. (2) `CollectDataBlocks` يحفظ كتل
  `<script type="application/json">` كما هي والنصوص الحرفية من السكربتات المضمّنة التي تبدو كلامًا (عربي، أو لاتيني بحرف كبير
  أو ≥4 كلمات؛ يستبعد الكود والمحددات ورسائل الواجهة) في `ImportedDocument.DataBlocks` بلا تنفيذ أي كود. (3) وضع
  `mode=understand` (الافتراضي لـ .html في الواجهة؛ `none` للباقي): `UnderstandAsync` نداء واحد بلا أدوات يتلقى
  `BuildUnderstandInput` (مخطط الصفحات + الجداول + الروابط + الصور بمعرّفات `image:p-k` + كتل البيانات، ≤80K حرف) ويبني
  المواصفة كاملة بتخطيطات `two-column`/`table`/`tasks` (الحقل الجديد `DeckSlide.Tasks[{t,done}]`)، و`ApplyUnderstood` يعيد
  الصور ويضيف `editable` لشرائح المهام؛ الفشل يُبقي الحتمي مع ملاحظة. `mode=refine` هو التحسين القديم. الاختبارات
  `DeckImporterAppPageTests` (تجاهل الواجهة، الروابط، كتل البيانات بلا كود، تفسير رد الموديل) + اختبار على ملف المستخدم إن وُجد
  في scratchpad. **نداء الفهم بالموديل لم يُجرَّب حيًا** (لا مفتاح في بيئة الجلسة) — والمطابقة البصرية لصفحة تفاعلية ليست هدفًا:
  الصفحة نفسها تُنشر كما هي من «العروض التقديمية».
- **البناء بالذكاء الاصطناعي** `DeckBuilder.cs` (`POST /api/decks/generate {message, deckId?, templateKey?, spec?}`):
  نداء تخطيط واحد بلا أدوات يعيد `{reply, spec}` وكل شريحة بيانات فيها `needsData/intent/sql`، ثم نداءات ملء بالتوازي
  لكل شريحة (`FillSlideAsync`، أداة `query_data` فقط) على بيانات المشروع الحقيقية. تعديل عرض مفتوح يمرّر `spec` الحالية
  فيعيد الموديل نسخة معدَّلة (إضافة شريحة، تغيير عنوان…). يُسجَّل في الاستهلاك بعنوان `[عرض] …`.
- **المحرك** `wwwroot/js/jeem-deck.js` (`window.JEEM_DECK`): `renderSlide/thumbnail/present/chartSvg/CSS` — رسوم SVG
  خفيفة (أعمدة/خط/دائري) بوحدات `cqw` فتتدرج مع الحاوية، تحرير مباشر `contenteditable` بمسارات `data-f` إلى المواصفة،
  وكتلة المهام تُخزَّن عبر `opts.editableStore` (في الصفحة المنشورة = `jeem.store` من `jeem-page.js`، وإلا محليًا).
  `present()` عرض ملء الشاشة بلوحة مفاتيح وطباعة.
- **التصدير والنشر**: `DeckHtmlExporter.Build(spec, runtimeJs, includeBridge)` صفحة HTML واحدة تضمّن المحرك والجسر؛
  `POST /api/decks/{id}/publish` ينشئ عرضًا في «العروض التقديمية» (أو يستبدل ملفه على نفس الرابط إن نُشر قبلًا) ويعيد
  الرابط المقروء؛ `POST /api/decks/export/pptx` عبر `DeckPptxBuilder` (يعيد استخدام دوال `PptxBuilder` التي صارت
  `internal`؛ الرسوم تُرسل PNG من الواجهة بـ `dkSvgToPng`)؛ PDF من نافذة طباعة.
- **الواجهة** في app.js (قسم `DK`): معرض القوالب + العروض المحفوظة (`dkShowGallery`)، المحرر (`dkRender`: الشريحة +
  شريط مصغّرات بسحب لإعادة الترتيب + مفتّش `dkInspectorHtml` لبيانات الرسم/الجدول/المؤشرات/النقاط/الصورة/الملاحظات)،
  شريط أدوات (إضافة/حذف/نقل/تخطيط/حفظ/نشر/PPTX/طباعة)، والمحادثة `dkAsk`.
- **ما تحقق** (بلا SQL Server: خادم Node وهمي يحاكي `/api/decks/*` + Playwright): المعرض بـ20 نموذجًا و9 تصنيفات وبحث
  ومعاينة وعرض توضيحي بكل شرائح الـ20 بلا `jd-missing`، حالة البداية، توليد 7 شرائح
  من المحادثة، رسم KPI/خط/دائري/جدول، التحرير المباشر والمفتّش، إضافة/تخطيط/نقل/حذف، مهام تُحفظ، حفظ، تعديل بالمحادثة،
  نشر برابط، تنزيل PPTX، بلا تمرير أفقي على 390px. اختبارات الوحدة 146/146.
- **تحقق حي على جهاز المستخدم (2026-11-03، gpt-4.1، SQL Server، عبر API)**: قالب sales-pipeline على ملف الفرص (1069 صفًا)
  → 6 شرائح و4/4 شرائح بيانات مبنية (مؤشرات بقيم حقيقية، رسمان، جدول أكبر 10 فرص) في 29 ثانية؛ تعديل بالمحادثة
  («أضف شريحة دائرية…») على `deckId` → 7 شرائح، 1/1، 28 ثانية؛ النشر أنشأ عرضًا برابط مقروء، وإعادة النشر بعد التعديل
  أعادت `updated: true` على نفس الرابط والصفحة العامة تحمل المحرك والمواصفة الجديدة؛ تصدير PPTX بـ7 شرائح و3 صور
  صالح؛ صفر أخطاء في سجل الخادم. لم يُختبر هنا الرسم في متصفح حقيقي (Playwright غير متاح على الجهاز).

## تصميم حر (`Freeform/`) — صفحة تحت «منشئ العروض» بتجربة Claude artifacts

- **الفكرة** (طلب المستخدم: «زي اللي متنفذ في Claude»): شاشة `screen-freeform` («تصميم حر» في القائمة بعد «منشئ العروض»، ضمن
  `PROJECT_SCOPED_SCREENS`): محادثة يسارًا، والموديل يكتب **صفحة HTML كاملة ومستقلة** تُعرض يمينًا فورًا في `<iframe sandbox>`
  (بلا `allow-same-origin` فلا كوكي ولا API — مُتحقَّق: `document.cookie` محجوب داخل الإطار) عبر `srcdoc`. الفرق عن «منشئ العروض»: لا
  مواصفة ولا قالب شرائح؛ الموديل حرّ في التصميم (صفحة تفاعلية، لوحة، تقرير…) لكنه داخل المنصة: يرى ملف تعريف بيانات المشروع ويستعلم
  بـ `query_data` ليضمّن أرقامًا حقيقية، ويلتزم بهوية المشروع (ألوان/خط/قواعد @font-face لخطوط الشركة/التذييل)، ويضمّن
  `jeem-page.js` + `jeem.store` للأجزاء القابلة للتعديل، ويضع `<img data-jeem-logo>` تملؤه المنصة بالشعار عند العرض/النشر
  (`FreeformController.ApplyBrandAssets`؛ المخزَّن بلا بيانات الشعار).
- **الخادم**: `Freeform/FreeformStore.cs` — جداول `dbo.FreeformDesigns` (آخر HTML ≤4MB، `Version`، `PresentationId`)،
  `dbo.FreeformVersions` (كل إصدار بطلبه، يُحتفظ بآخر 40) و`dbo.FreeformMessages`. `Freeform/FreeformBuilder.cs`: `GenerateAsync` نداء
  مرحلي واحد (`StagedCall` بأداة `query_data` إن وُجدت بيانات، 6 دورات، بلا إجبار) بنظام يصف القواعد (صفحة واحدة مضمّنة، RTL، متجاوبة،
  لا مكتبات إلا Google Fonts، لا اختلاق، الأجزاء القابلة للتعديل عبر الجسر، التعديل يعيد الصفحة كاملة) ويعيد JSON
  `{reply, html, usedData}`؛ `ExtractHtml` يقبل حقل `html` أو أول `<html>…</html>` في النص ويغلّف المقتطف بوثيقة RTL.
  التعديل يمرّر HTML الحالي كاملًا (≤180K حرف) + آخر 8 رسائل. `Controllers/FreeformController.cs` (`/api/freeform`): قائمة، `GET {id}`
  (التصميم + HTML + الإصدارات + الرسائل + رابط النشر)، `GET {id}/versions/{v}`، `POST generate {message, designId?, html?}` (بلا
  designId ينشئ تصميمًا بعنوان من الطلب `TitleFrom`)، `PUT {id}` (HTML معدَّل يدويًا = إصدار جديد، و/أو عنوان)، `POST {id}/restore/{v}`،
  `POST {id}/publish` (إلى «العروض التقديمية» أو تحديث المنشور على نفس الرابط، بنفس منطق نشر العروض)، `DELETE` (صاحبه أو المسؤول).
- **الواجهة** (app.js قسم `FF`): حالة بداية ببطاقات تصاميم المشروع، شريط أدوات (عنوان قابل للتعديل، قائمة الإصدارات مع «استعادة» عند
  عرض إصدار قديم، «📱 جوال» معاينة 390px، «</> الكود» محرر نصي يحفظ إصدارًا جديدًا، فتح في نافذة، تنزيل HTML، نشر)، والمحادثة
  (`ffAsk`؛ عند عرض إصدار قديم يُرسَل HTML المعروض ليُعدَّل هو). تحقق Playwright على الـ mock: الترتيب في القائمة، التوليد والمعاينة داخل
  الإطار المعزول، التعديل بالمحادثة → إصدار 2، عرض إصدار قديم واستعادته، تعديل الكود وتطبيقه، معاينة الجوال 390px، حفظ العنوان،
  النشر برابط، التنزيل، رسالة خطأ 503 واضحة، إعادة فتح تصميم برسائله، بلا تمرير أفقي على 390px. اختبارات `FreeformTests` (استخراج HTML،
  العنوان، حقن الشعار، نظام الموديل) 176/176. **التوليد الحي بموديل حقيقي لم يُجرَّب** (لا مفتاح هنا) — أول تجربة على جهاز
  المستخدم ستحدد جودة الصفحات وحاجة الـ prompt للضبط؛ الصفحات الكبيرة (> ~40KB) قد تُقتطع بحد `Anthropic:MaxTokens` (16000).
- **أنواع المخرجات كما في Claude** (طلب المستخدم: «نفس اللي في Claude بالضبط وسيبك من اللي عندنا»): بطاقات «اصنع شيئًا جديدًا»
  في حالة البداية (`.ff-kinds`: مستند، شرائح، تصميم، لوحة، حركة — أيقونات SVG مضمّنة وألوان خلفية كبطاقات Claude، شارات «جديد/تجريبي»).
  لا بد من اختيار نوع قبل أول طلب (رسالة إرشاد وإلا). `FreeformDesign.Kind` (`doc|slides|design|dashboard|motion`، عمود `Kind` يُضاف
  بـ `COL_LENGTH` للجداول القائمة، `NormalizeKind` → design)، يُرسل مع `generate` ويثبت للتصميم. `FreeformBuilder.KindInstructions`
  تضيف لكل نوع بنيته: مستند = ورقة 820px بترويسة/محتويات/تذييل و`@page A4` للطباعة؛ شرائح = `<section class="slide">` 16:9 بتنقّل
  لوحة مفاتيح/لمس وشريط تقدّم وملء شاشة وطباعة شريحة لكل صفحة؛ لوحة = بطاقات مؤشرات + رسوم SVG من مصفوفة JS واحدة (بيانات حقيقية من
  `query_data` أو شارة «توضيحية») وفلاتر وألوان حالة ثابتة بلا محورين؛ حركة = مشهد SVG/CSS 10–30 ثانية بتحكم تشغيل/إيقاف/إعادة وتكرار
  ويحترم `prefers-reduced-motion`؛ تصميم = حرّ. الواجهة لكل نوع: placeholder مختلف، شريحة النوع في العنوان والقائمة، معاينة المستند
  على خلفية رمادية بعرض 980px، أزرار سياقية: «⛶ ملء الشاشة» (شرائح/حركة، `requestFullscreen` على الإطار)، «↻ إعادة» (حركة، إعادة
  تحميل srcdoc)، «PDF» (مستند/شرائح، نافذة جديدة تطبع عند التحميل). تحقق Playwright على الـ mock: البطاقات الخمس، إرشاد بلا نوع، اختيار
  مستند يغيّر الـ placeholder ويُرسل `kind=doc` ويُظهر PDF ويخفي ملء الشاشة، حركة تُظهر إعادة/ملء الشاشة، الشرائح، شارات الأنواع في
  القائمة، بلا تمرير أفقي على 390px. اختبارات `FreeformKindTests` 182/182. غير منفَّذ بعد (مقترح): تصدير Word (.docx) للمستند
  وWebM للحركة من المتصفح.
- **معرض البداية كمعرض Artifacts في Claude** (طلب المستخدم: «نسخة طبق الأصل»): `#ff-start` صار رأسًا بعنوان «تصميم حر» وتبويبات
  «الكل / تصاميمي / مشترك معي» (`FF.gal.tab`؛ تصاميمي = `createdByUserId === state.currentUser.id`، مشترك معي = الباقي في المشروع)،
  وأدوات يمينًا: بحث يتوسّع عند النقر (`.ff-search.open`)، تصفية بالنوع (قائمة `ff-filter-panel` — تحتاج `stopPropagation` لأن
  `closeAllDropdowns` مربوطة على نقر المستند)، وتبديل شبكة/قائمة (`FF.gal.list`، يُحفظ في localStorage `ffGalView`). ثم بطاقات
  «اصنع شيئًا جديدًا» الخمس (`.ff-kinds` بخمسة أعمدة ثابتة، تلتف تحت 760px)، ثم التصاميم السابقة كبطاقات `.ff-card.k-<kind>`
  (`ffRenderGallery`): منطقة فنية ملوّنة بلون النوع وفيها «ورقة» بيضاء بمعاينة حيّة مصغّرة — `iframe.ff-thumb` بعرض 1100px
  مُصغَّر بـ `--ff-s` (`ffScaleThumbs`) تُجلب صفحته كسولًا عند الظهور (`IntersectionObserver` → `ffLoadThumb` → `GET /api/freeform/{id}`
  بذاكرة `FF.gal.htmlCache` تُبطَل لتصميم مفتوح عند `ffRender`)؛ وتذييل بمربع أيقونة النوع (نسخة من أيقونة بطاقة النوع
  `ffKindIcon`) والعنوان و«فُتح قبل …» (يُسجَّل محليًا لكل مشاهد في `ffOpened:<id>` عند `ffOpen`، وإلا «عُدِّل قبل …»)
  بجمع عربي صحيح (`ffAgo`). **ضبط الطباعة** (طلب المستخدم: الفرق بين الأقسام والخطوط): رأس بعنوان 26px/700 وخط فاصل، رؤوس أقسام
  `.ff-sec-head` (18px/700 + وصف 13px) لـ«اصنع شيئًا جديدًا» و«تصاميمك السابقة» بفاصل علوي وشارة عدد `#ff-count`، بطاقات الأنواع باسم 15px/700
  ووصف 13px وبدون سطر التلميح (`#ff-make-hint` مخفي)، تذييل البطاقة 14px/700 بفاصل علوي، فجوات 28px بين الأقسام. **قرار المستخدم**:
  فصل الشريط/اللوحة/القائمتين يبقى بالشكل الأصلي (خطوط فاصلة رفيعة) — جُرِّبت حشوة وبطاقات ثم 5 بدائل (ظلال، تباين نغمة، لمسة هوية،
  مجارٍ، شريط داكن) ورُفضت كلها وأُزيلت من CSS؛ لا تعد إليها بلا طلب. درس CSS: `.ff-make`/`.ff-start` شبكات بعمود `minmax(0,1fr)` صراحة وإلا يحسب `auto-fill` داخل عمود
  `auto` عرضه بالمحتوى الأقصى فيتمدد 780px ويظهر تمرير أفقي. تحقق Playwright على الـ mock (مزروع بـ4 تصاميم لمستخدمَين): التبويبات
  والبحث والتصفية والقائمة، 5 معاينات محمّلة، «فُتح الآن» بعد الفتح، تصميم جديد يتصدّر، بلا أخطاء وبلا تمرير أفقي على 390px.
  **لمسة كلود المقبولة** (بعد الرجوع للشكل القديم، بطلب المستخدم): شريط رأس مساحة العمل (`.cc-pane-head.dk-toolbar`) ورأس المحادثة في
  شاشات منشئ العروض/تصميم حر/محادثة Claude (`.chat-head`) بخلفية رمادية خفيفة `#F3F5F7` وحشوة أكبر و`line-height` 1.5/1.6 فلا يلاصق
  النص الخطوط الفاصلة؛ صندوق الكتابة `.cc-composer .input-box` بزوايا 16px وظل ناعم وحلقة تركيز زرقاء؛ وقاعدة عامة `.jeem-scope .send`
  (زر مربّع 38px أزرق زاهٍ بأيقونة `#i-send` معكوسة للـ RTL وظل وتحويم) — كانت القاعدة القديمة مقيّدة بـ`#send.send` فبقي `#ff-send`/`#dk-send`
  بلا تنسيق وبلا أيقونة. لا يغيّر فصل اللوحات نفسه (الخطوط الرفيعة باقية).
  **التبويبات بجوار «تصاميمك السابقة»** (بطلب المستخدم): صف الكل/تصاميمي/مشترك معي + البحث/التصفية/القائمة انتقل من تحت عنوان
  الصفحة إلى رأس قسم «تصاميمك السابقة» (`.ff-recent-head .ff-tabs/.ff-tools`)؛ المعرّفات والسلوك كما هي. **علّة التمرير العام أُصلحت**:
  كل الشاشات ذات الارتفاع الثابت كانت `calc(100vh - 53px)` بينما الشريط العلوي 68px (`min-height`) فظهر شريط تمرير 15px للصفحة كلها؛
  الآن `calc(100vh - var(--topbar-h, 68px))` في jeem.css وapp.css، و`trackTopbarHeight` في app.js (ResizeObserver على `.topbar`) يضبط
  المتغيّر على `#app-shell` بالارتفاع الفعلي فيصحّ على الجوال أيضًا حين يلتف مسار التنقل. تحقق: لا تمرير للصفحة في المحادثة/تصميم حر/
  منشئ العروض على 950px ولا على 390px.
  **القائمة المطوية تُبقي صفحات المشروع** (علّة أبلغ عنها المستخدم: كانت تختفي كليًا): `.proj-sub` خرجت من قائمة الإخفاء في
  `.app.is-collapsed` وتُعرض أيقونات تحت نقطة المشروع بلا الخط العمودي، وكل `.nav-link` يأخذ `title` من نصه عند الإقلاع (app.js قبل
  `sbCollapseBtn`) فتُقرأ الأيقونات بالتلميح. **حالة الانتظار** (طلب المستخدم): `ccSetLoading(paneId, title, hint)` في app.js تضع طبقة
  `.cc-loading` (دوّار + عنوان + تلميح، `role=status`) فوق `#ff-pane`/`#dk-pane` أثناء `ffAsk`/`ffRefreshFast`/`ffConvert`/`dkAsk`/`dkRefreshData`
  وتزيلها في `finally`؛ وفي المحادثة فقاعة «يكتب…» بثلاث نقاط متحركة (`.cc-msg .typing::before`؛ نص الحالة في `FF.busyText`، ورسالة
  `thinking` في منشئ العروض صارت `isHtml` بـ`span.typing`). `prefers-reduced-motion` يوقف الدوّار والنقاط. تحقق Playwright بتأخير 1.5 ث على
  `generate`: 8 صفحات ظاهرة بأيقوناتها عند الطي والتنقل منها يعمل، الطبقة والفقاعة تظهران أثناء الانتظار وتزولان بعد الرد في الشاشتين،
  بلا أخطاء وبلا تمرير أفقي على 390px.
- **نماذج تصميم حر مرفقة في المحادثة ✅** (`Freeform/FreeformTemplates.cs`): كتالوج ثابت 29 نموذجًا في الأنواع الخمسة (مستند 6، شرائح 6،
  تصميم 6، لوحة 6، حركة 5) بتصنيفات `DK_CATS` نفسها؛ النموذج **موجز بنيوي لا HTML**: `{key, kind, category, icon, name, description,
  sketch, sections[{title, needsData}], brief}` (المفاتيح تُحفظ في `FreeformDesigns.TemplateKey` — الإضافة آمنة وإعادة التسمية تكسر المحفوظ).
  `BriefFor` يُلحق بنظام الموديل «النموذج المختار… الأقسام بترتيبها… تعليمات الشكل» (`BuildSystemPrompt(…, template)`). `GET /api/freeform/templates?kind=`،
  و`generate` يقبل `templateKey` في الطلب الأول ويُثبّته على التصميم فتحافظ التعديلات اللاحقة على البنية (نموذج من نوع آخر يُتجاهل).
  الواجهة: النقر على بطاقة نوع يفتح `ff-gallery-modal` (نفس `dash-gallery-box` ومحدّداته أُضيفت لـ`#ff-gallery-modal`): تصنيفات بعدّاد،
  بحث، بطاقة «تصميم حر بلا نموذج»، وبطاقة لكل نموذج مصغّرتها **رسم تخطيطي (wireframe)** من `sketch` (`ffSketchHtml`: صفوف `/` وكتل `,`؛
  `h p b k3 c l d t i f g n s a` بأنماط `.ff-sk .sk-*` بلون النوع)، ثم معاينة بالأقسام والموجز و«استخدم هذا النموذج». الاختيار في
  `FF.template` (undefined = لم يُختر بعد → رسالة إرشاد؛ null = حر؛ كائن = نموذج) ويظهر **شريحة مرفق** فوق صندوق الكتابة (`#ff-attach`،
  `ffRenderAttach`: «📎 نموذج: X · مستند» بزر ✕ يحوّل إلى حر، أو «✦ تصميم حر بلا نموذج»؛ النقر يعيد فتح المعرض)، وفي أول رسالة بالمحادثة
  (`.ff-msg-attach`) فيبقى الاختيار واضحًا. بعد البناء تثبت الشريحة بلا ✕، وإعادة فتح تصميم تستعيدها من `design.templateKey`.
  اختبارات `FreeformTemplateTests` (اتساق الكتالوج، الموجز في النظام، وإسقاط JSON للـ mock) 185/185. تحقق Playwright على الـ mock: المعرض
  بـ6 نماذج للمستند و5 تصنيفات و33 كتلة مصغّرة، بحث وتصنيف ومعاينة، الاستخدام يغلق ويُظهر الشريحة، الإرسال يحمل `templateKey` والرسالة
  تحمل المرفق، الحر يرسل null، ✕ يحوّل لحر، الشريحة تعود عند إعادة الفتح، بلا أخطاء وبلا تمرير أفقي على 390px. **التوليد الحي على
  نموذج لم يُجرَّب** (لا مفتاح هنا).
- **معاينة تفاعلية ببيانات تجريبية لكل نموذج** (`wwwroot/js/jeem-ff-demo.js`، `JEEM_FF_DEMO.build(template)` — **للمعرض فقط**):
  يبني صفحة HTML كاملة من أقسام النموذج بكلمات مفتاحية في عناوينها (مؤشرات ← بطاقات KPI، اتجاه ← خط SVG، توزيع ← أعمدة/دائري،
  جدول/تفاصيل ← جدول، مهام/خطوات ← قائمة تعليم تفاعلية، أسئلة ← details، نموذج/تواصل ← نموذج بإرسال، فريق/ميزات ← بطاقات،
  زمني ← محطات بنقر، وإلا فقرة ونقاط) بأرقام حتمية من بذرة المفتاح (`rng`) وشارة «بيانات توضيحية». لكل نوع هيكله: مستند = ورقة A4
  بترويسة وتذييل؛ شرائح = `<section class="slide">` بتنقّل أزرار/لوحة مفاتيح/لمس وشريط تقدّم؛ تصميم = شريط تنقّل + hero (للهبوط/
  التعريف) + كتالوج بتصفية حيّة (`ds-catalog`) وخطوات للنموذج (`ds-form`)؛ لوحة = رأس بفلاتر (تغيير الفترة يضاعف المؤشرات)؛ حركة =
  مشهد SVG بمسار يُرسم ومحطات تظهر تباعًا مع إيقاف/إعادة/تكرار و`prefers-reduced-motion`. في المعرض: معاينة النموذج تعرض الصفحة
  نفسها مصغّرة (`.ff-live` + `ffLiveInto`، iframe بلا تفاعل) وزر «معاينة تفاعلية ببيانات تجريبية» يفتح `ffgal-view-demo` بشريط
  تنبيه أصفر وإطار كامل `sandbox="allow-scripts allow-modals"` و«استخدم هذا النموذج». خلفية حالة البداية صارت بيضاء (`.ff-start`).
  تحقق Playwright: الـ29 صفحة تُبنى بلا أخطاء، فلتر الفترة يغيّر المؤشر، التنقّل بين الشرائح، تصفية الكتالوج 2 من 6، إيقاف الحركة،
  بلا تمرير أفقي على 390px.
- **نماذج كتالوج اللوحات داخل نوع «لوحة»** (طلب المستخدم: «انقل كل نماذج المحادثة واللوحات إلى تصميم حر تحت نوع لوحة»):
  `Freeform/FreeformDashboardTemplates.cs` (singleton) يحوّل **حتميًا** كل نموذج لوحة منشور في الكتالوج (`BuiltinTemplates.Dashboards`
  = 8 أصلية + 212 مولَّدة + متتبع الفرص + 22 تفاعلية، مع تعديلات/إخفاء/إضافات مالك المنصّة من `TemplateStore` بنفس منطق
  `TemplatesController.Catalog`) إلى `FreeformTemplate` من نوع `dashboard` بمفتاح `d:<id>` (**لا يُعاد تسميته**: يُحفظ في
  `FreeformDesigns.TemplateKey`): قسم لكل عنصر (`needsData` دائمًا، بادئة اسم الصفحة عند تعدد الصفحات، ≤40، بلا تكرار) مع حقل جديد
  `FreeformTemplateSection.Type` (kpi/bar/line/donut/table/funnel/heat/interactive — `SectionType` يختزل أنواع المرجع الـ28)،
  رسم تخطيطي من الأنواع (`Sketch`: h/k{n}/رسمان في الصف/t)، أيقونة بالتصنيف، و`Brief` يلزم الموديل بصفحة لوحة واحدة (رأس وفلاتر، صف
  مؤشرات، رسوم SVG بالعناوين والأنواع نفسها، تبويب لكل صفحة، تفاعل للوحات التفاعلية) وبأرقام من `query_data` على جداول المشروع
  **لا أسماء الجداول الافتراضية في النموذج**. مخزَّن 5 دقائق ويُبطَل عند حفظ/حذف الإدارة. `GET /api/freeform/templates` يلحقها
  بعد الثابتة لنوع `dashboard` (العلم `dashboard: true` وشريحة «من كتالوج اللوحات» في المعاينة)، و`ResolveTemplateAsync` يحلّ `d:`.
  الواجهة: تصنيفات كتالوج اللوحات (`DASH_GAL_CATS`) تُضاف لقائمة المعرض عند نوع لوحة؛ `jeem-ff-demo.js` يحترم `section.type` ويجمع
  أقسام kpi المتتالية في صف بطاقات واحد (`kpiOne`). **كتالوج «المحادثة واللوحات» نفسه لم يُمس** (نسخة لا نقل — الحذف يحتاج قرار
  المستخدم). اختبارات `FreeformDashboardTemplateTests` (تحويل الـ243 كلها، تعدد الصفحات، التفاعلية، الأنواع، المفاتيح) 225/225
  وتُسقط `templates.json` في scratchpad للفحص؛ Playwright بالواجهة الحقيقية: 243 بطاقة و22 تصنيفًا، البحث، المعاينة بـ16 قسمًا،
  المعاينة التفاعلية (7 مؤشرات، 8 رسوم، جدول)، الاستخدام يرفق `d:pl-workforce-insights`، بلا أخطاء وبلا تمرير أفقي على 390px.
  **البناء الحي بموديل على نموذج لوحة محوَّل لم يُجرَّب هنا**.
  **ثم بطلب المستخدم («نفس الشكل بالضبط دون أي تغيير… أعد هيكلتها فقط لتناسب اللوحة»)**: اختيار «لوحة» يفتح **معرض تصميم حر نفسه**
  (`ff-gallery-modal` ببطاقاته الثلاث والنماذج الستة القديمة)، لكن كل نموذج منقول من الكتالوج (`t.dashboard`، يُطابَق بـ`DASH_GALLERY`
  على `d:<id>`) يُعرض **ببطاقة معرض المحادثة حرفيًا** (`dashGalThumb` + «n عنصر» + المصادر + شارة الجدوى `dashGalFeasBadge`)، والنقر
  يفتح `openDashGalPreview` الأصلية (المصغّرة الكبيرة، وسوم المصادر، تلميح الجدوى، قائمة العناصر، «معاينة تفاعلية بأرقام توضيحية»
  بالمحركات الحقيقية: JR والـ21 محركًا). الآلية: **مضيف المعرض** `GAL_HOSTS {chat, ff}` + `galHost/galEl(part)/galSetHost(kind)`؛ كل
  إشارات `el('gal-view-demo'|'gal-view-preview'|'gal-view-list')` في دوال المعاينة والعروض التوضيحية (80+46+3) صارت `galEl(...)`
  فترسم في حاويات المضيف الحالي (`ffgal-view-preview`/`ffgal-view-demo` في تصميم حر) بلا تكرار؛ `galSetHost` يفرّغ حاويات المضيف
  الآخر لأن معرّفات الأزرار داخل المعاينة ثابتة (`gal-use-btn`…). كل أزرار «استخدم هذا النموذج» (المعاينة + 21 عرضًا) تمر من
  `galUseTemplate(d)`: في مضيف تصميم حر تغلق المعرض وترفق `d:<id>` من `FF.templates` (أو تبنيه من بيانات الكتالوج احتياطًا)، وإلا
  المسار القديم كما هو. `openFfGallery('dashboard')` يحمّل الكتالوج والجدوى إن لزم ثم `galSetHost('ff')`؛ `openDashGallery` يضبط
  `chat`. الرسم التخطيطي والمعاينة التجريبية من الأقسام يبقيان للنماذج الستة القديمة والمرفوعة فقط. تحقق Playwright بالواجهة
  الحقيقية (1280 و390): معرض تصميم حر يفتح لا معرض المحادثة، البطاقات الثلاث، بطاقة الكتالوج بالمصغّرة الشبكية و«4 عنصر» وشارة
  «◐ 3 من 4 ببياناتك»، بطاقة تفاعلية بأيقونة المحرك، المعاينة الأصلية (4 عناصر، مصادر، جدوى، زر العرض)، العرض التوضيحي JR
  داخل نافذة تصميم حر (10 عناصر + شريط الفلاتر)، «استخدم» يغلق ويرفق `d:pl-workforce-insights`، ثم معرض المحادثة يعمل في مضيفه
  وحاوية تصميم حر فارغة، بلا أخطاء وبلا تمرير أفقي. **علّة أبلغ عنها المستخدم بصورة**: العرض التوضيحي داخل تصميم حر ظهر بلا شبكة ولا
  شريط تبويبات/فلاتر لأن كل CSS العرض التوضيحي (390 قاعدة في jeem.css: `.grid`/`.span-N`/`.widget`/`.jr-*`) مقفول بالمعرّف
  `#gal-view-demo` عمدًا (حتى لا يكسر اللوحة الحقيقية). الحل: كل محدِّد صار `:is(#gal-view-demo, #ffgal-view-demo)` (التخصيص نفسه)؛
  أي قاعدة جديدة للعرض التوضيحي تُكتب بالصيغة نفسها. تحقق Playwright بلقطتين متطابقتين للعرض نفسه في المعرضين.
- **تبويب «المنشورة» والرابط الدائم** (طلب المستخدم): لكل تصميم عرض منشور واحد (`PresentationId`؛ إعادة النشر تحدّث الصفحة على
  الرابط نفسه). `GET /api/freeform` صار يعيد لكل تصميم `publishedUrl` (المسار المقروء) و`publishedActive` (الرابط ليس مُلغى/منتهيًا)
  بتحليل قائمة عروض المنظمة مرة واحدة. في معرض البداية: تبويب رابع «المنشورة» (`FF.gal.tab === 'published'`)، وشارة «🔗 منشور» (أو
  «منشور (الرابط موقوف)» بالأحمر) في تذييل البطاقة، وزر `.ff-card-link` ينسخ الرابط الكامل بلا فتح التصميم (`ffCopyLink`:
  «✓ نُسخ» 1.4 ثانية، وعند فشل الحافظة `prompt`). في شريط التصميم المفتوح: زر «🔗 الرابط» (`#ff-link`، يظهر فقط لتصميم منشور) ينسخ
  الرابط الدائم، وزر «نشر» يصير «تحديث النشر». تحقق Playwright بالواجهة الحقيقية و`page.route` بدل الخادم: التبويبات الأربعة،
  المنشورة تعرض 2 من 3، النسخ من البطاقة لا يفتح التصميم، الفتح يُظهر الزر بالرابط، بلا أخطاء وبلا تمرير أفقي على 390px.
- **علّة أُصلحت — روابط `#قسم` داخل المعاينة تفتح المنصة**: وثيقة `srcdoc` ترث عنوان الصفحة الأم، فالرابط `href="#s1"` يُحلّ إلى
  `/index.html#s1` وينتقل الإطار إلى المنصة نفسها (ظهرت للمستخدم في معاينة «صفحة تعريفية بمشروع»). الحل في العرض فقط:
  `ffSandboxHtml(html)` في app.js يحقن `<script id="ff-anchor-fix">` يعترض نقر أي `a[href^="#"]` ويمرّر إلى العنصر بـ
  `scrollIntoView` — يُطبَّق على معاينة التصميم الحقيقية (`ffRender`)، ومصغّرات البطاقات، ومعاينة النموذج الحيّة، والمعاينة
  التفاعلية. الصفحة المحفوظة/المنشورة/المنزَّلة لا تُمس (خارج srcdoc تعمل الروابط طبيعيًا). صفحات العرض التوضيحي صارت تستخدم
  `data-go` بتمرير JS أيضًا. تحقق Playwright: نقر رابط في العرض التوضيحي وفي صفحة حقيقية بروابط `#` يبقي الإطار على `about:srcdoc`
  ويمرّر إلى القسم.
- **رفع من ملف موجود → نموذج مخصص** (`Freeform/FreeformTemplateStore.cs`، جدول `dbo.FreeformTemplates` لكل مشروع): بطاقة «رفع من ملف
  موجود» في معرض النماذج تفتح `ff-import-modal` (ملف .pptx/.pdf/.html ≤25MB + اسم اختياري؛ النوع = نوع المعرض المفتوح) →
  `POST /api/freeform/templates/import` يقرأ الملف **حتميًا بلا موديل** بـ `DeckImporter.Extract` و`FromDocument` يحوّله إلى نموذج:
  قسم لكل صفحة غير فارغة بعنوانها (أو أول فقرة قصيرة/«القسم n»، `needsData` إن فيها جدول/رسم) + `Content` نصي مرجعي (فقرات، جداول،
  رسوم، روابط، كتل بيانات؛ ≤30K حرف) يُلحق بموجز الموديل («# محتوى الملف المرفوع») مع `Brief` يلزمه ببنية الملف ومحتواه بلا اختلاق.
  المفتاح `u:<id>`، `custom: true`، تصنيف `uploaded` («مرفوعة من ملف» أول التصنيفات)، أيقونة 🗂️؛ `GET templates` يدمج المخصص قبل
  الثابت، و`ResolveTemplateAsync` في `generate` يحلّ المفتاحين. بعد الرفع يُغلق المعرض ويُرفق النموذج في المحادثة مباشرة برسالة تلخيص.
  `DELETE templates/{key}` لصاحبه أو المسؤول (زر «🗑️ حذف النموذج» في المعاينة؛ التصاميم المبنية عليه لا تتأثر). `Content` لا يُرسل للواجهة.
- **رفع صفحة HTML كما هي** (طلب المستخدم: «تتحط زي ما هي بالظبط بدون تعديل»): بطاقة ثالثة «رفع صفحة HTML كما هي» في معرض النماذج
  (`#ffgal-start-page`، أيقونة `code` أُضيفت إلى icons.js) تفتح `ff-page-modal` (ملف .html/.htm ≤4MB + عنوان اختياري) →
  `POST /api/freeform/import-page` (multipart `file` + `kind` + `title`): يحفظ الملف **حرفيًا** كتصميم جديد (إصدار 1، بلا موديل ولا نموذج،
  `templateKey` null)، العنوان من `<title>` ثم `<h1>` (`TitleFromHtml`) وإلا اسم الملف، ورسالتان في المحادثة؛ ثم يُفتح في المحرر فيُعدَّل نصيًا
  أو بالمحادثة أو يُنشر. حقن الشعار (`ApplyBrandAssets`) لا يمس الصفحة إلا إن كان فيها `<img data-jeem-logo>`. تحقق Playwright على الـ mock:
  البطاقة، خطأ بلا ملف، رفع صفحة → `FF.html` مطابق للملف حرفيًا والعنوان من `<title>` والمعاينة تعرضه، بلا أخطاء وبلا تمرير أفقي على 390px.
  اختبار `FreeformImportPageTests` 198/198.
  **وPowerPoint كما هو** (طلب المستخدم التالي): البطاقة صارت «رفع ملف كما هو» (HTML أو .pptx، ≤25MB) والمسار نفسه `import-page`:
  ملف .pptx يُحوَّل بـ`Freeform/PptxPageBuilder.cs` **حتميًا بلا موديل** إلى صفحة شرائح واحدة مستقلة: كل شريحة `<section class="slide">`
  فيها SVG من `PptxSvgRenderer.RenderSlide` (الخلفيات والأشكال والصور والنصوص بمواضعها الأصلية) بالصور مضمّنة `DataUrl` (لا روابط
  خادم)، تنقّل أزرار/لوحة مفاتيح/لمس، شريط تقدّم، `window.goToSlide`، حدث `jeem:slide`، طباعة شريحة لكل صفحة، نسبة الأبعاد من الملف
  (`--ar`)؛ النوع يُفرض `slides` فيظهر شريط المصغّرات، وEMF/WMF تُذكر في `notes`. حد صفحة التصميم `FreeformStore.MaxHtmlBytes` رُفع من 4
  إلى 16MB ليتسع للصور. **شريط المصغّرات صار يعلن ارتفاعه** في `--jeem-strip-h` على `<html>` (ResizeObserver في jeem-slides.js، يتحدّث عند
  الإخفاء) لأنه ثابت أسفل الصفحة وكان يغطي أزرار التنقّل؛ صفحة PowerPoint تطرحه من ارتفاعها، ونظام الموديل لنوع شرائح يطلب حجز
  `padding-bottom:var(--jeem-strip-h,0px)`. اختبار `PptxPageBuilderTests` (ملف مولَّد + ملف المستخدم `imp/user.pptx` في scratchpad إن وُجد،
  بكتابة الصفحتين للفحص) 199/199. تحقق Playwright على الـ mock بملف المستخدم (15 شريحة): النوع شرائح، 15 SVG، الشريط يعلن 95px والأزرار فوقه
  لا تحته، التالي وgoToSlide يعملان، PDF مرفوض برسالة، بلا أخطاء وبلا تمرير أفقي على 390px.
- **تحويل تصميم إلى نوع آخر**: زر «⇄ تحويل إلى» في شريط أدوات التصميم (قائمة بالأنواع الأربعة الأخرى) → `POST /api/freeform/{id}/convert
  {kind, note?}`: نداء بناء واحد بالـ HTML الحالي كاملًا ورسالة «حوّل الصفحة من X إلى Y محتفظًا بالمحتوى والهوية» و`KindInstructions`
  النوع الجديد → **تصميم جديد** بعنوان «الأصل (شرائح)» ورسالتين، والأصل يبقى كما هو؛ الواجهة تفتحه (`ffConvert` → `ffOpen`) برسالة توضّح
  ذلك. اختبارات `FreeformImportConvertTests` (أقسام من الصفحات، إهمال الفارغة، الاسم المعطى، الاقتطاع، دخول المحتوى في النظام) 187/187.
  تحقق Playwright على الـ mock: البطاقة والتصنيف، خطأ بلا ملف، رفع HTML → شريحة النموذج ورسالة، الإرسال بمفتاح `u:1`، الحذف من المعاينة،
  تحويل مستند إلى شرائح يفتح نسخة جديدة بعنوانها وأزرار الشرائح والأصل باقٍ في المعرض. **القراءة الحية لملفات حقيقية والتحويل بموديل
  لم يُجرَّبا هنا**.
- **تعديل النص مباشرة من مساحة العمل**: زر «✏️ تعديل النص» في شريط أدوات التصميم يفعّل وضعًا على إطار المعاينة (شريط أصفر
  `#ff-edit-bar` بعدّاد العناصر المعدَّلة وزرّي «حفظ كإصدار جديد/إلغاء»). العدّة `FF_EDIT_KIT` (سكربت `#ff-edit-kit`) تُحقن مع صفحة
  التصميم المفتوحة فقط (`ffSandboxHtml(html, true)` في `ffRender`؛ المصغّرات والمعرض بلا عدّة) وتبقى خاملة حتى تتلقى
  `postMessage {jeemEdit:1,type:enable}` من الأم (الإطار معزول بلا `allow-same-origin` فالتواصل بـ postMessage فقط، ويتحقق كل طرف من
  `source`). النقر على نص يختار أقرب عنصر نصي (قائمة وسوم + أبناء نصية/تنسيقية فقط) ويجعله `contenteditable` بإطار أزرق؛ Escape ينهي
  العنصر؛ `input` يرسل `dirty` بعدد العناصر المعدَّلة. «حفظ» يطلب `get` فيعيد الإطار HTML الصفحة **بعد تنظيف كل أثر** (السكربتان
  المحقونان، نمط التحرير، سمات contenteditable/data-ff-*) مع DOCTYPE، فتُحفظ بـ `PUT /api/freeform/{id}` بملاحظة «تعديل نصي مباشر من
  مساحة العمل» كإصدار جديد ويُعاد الرسم؛ «إلغاء» يعيد رسم الأصل (بتأكيد إن وُجدت تعديلات). أي `ffRender` يخرج من الوضع. **قيد واعٍ**:
  يُحفظ DOM الصفحة كما يظهر لحظة الحفظ (بما غيّرته سكربتات الصفحة نفسها، كشريحة نشطة أو عناصر مخفية بفلتر)، لا المصدر الأصلي حرفيًا.
  تحقق Playwright: العدّة محقونة، التفعيل، النقر على العنوان يجعله قابلًا للتحرير، الكتابة تفعّل الحفظ بعدّاد، Escape، الحفظ يرسل
  HTML نظيفًا بالتعديل ويرفع الإصدار ويعرضه برسالة، والإلغاء يعيد الأصل.
- **عقد البيانات الحيّة وتحديث البيانات بلا موديل — المرحلة 1 ✅** (قرار المستخدم: الأرقام الفعلية تتغيّر فلا بد من تحديث بلا إعادة توليد):
  - **تسجيل استعلامات الموديل**: `AnalyticsTools.ToolObserver` (AsyncLocal) مراقب محيطي يراه `ExecuteToolAsync` في المزوّدين الثلاثة؛
    `FreeformBuilder.GenerateAsync` يضبطه حول `RunStagedAsync` فيسجّل كل `query_data` ناجح (SQL + النتيجة) بمفتاح `q1, q2…`
    (يُكمل مفاتيح الكتلة القائمة في الصفحة عند التعديل) ويُلحق بنص النتيجة «مفتاح هذه النتيجة في الصفحة: JEEM_DATA.qN».
  - **كتلة البيانات** (`Freeform/FreeformDataBlock.cs`): `<script type="application/json" id="jeem-data">{refreshedAt, queries:{qN:{sql,result}}}</script>`
    + `<script id="jeem-data-rt">` يعرّف `window.JEEM_DATA = {qN:{sql,rows,rowCount}}` و`JEEM_DATA_META`، تُحقن أول `<head>` لتسبق سكربتات
    الصفحة (`Inject` يستبدل القائمة؛ `Parse`؛ `NextKey`؛ `</` يُهرَّب). نظام الموديل عند وجود بيانات يُلزمه بقراءة الأرقام من
    `JEEM_DATA.qN.rows` في جافاسكربت الصفحة لا حرفيًا، وبعدم إدراج الكتلة بنفسه.
  - **التخزين**: جدول `dbo.FreeformQueries(DesignId, Key, Sql, Seq)` + عمودا `QueryCount`/`DataRefreshedAt` في `FreeformDesigns`
    (`SetQueriesAsync`/`QueriesAsync`)، تُحدَّث بعد كل توليد أنتج استعلامات. `FreeformResult.Queries`.
  - **`POST /api/freeform/{id}/refresh`** بلا موديل: يعيد تنفيذ الاستعلامات المسجَّلة (أو المقروءة من الكتلة لتصميم قديم) عبر
    `RunReadOnlyQueryAsync` (نفس بوابة الصلاحيات والقراءة فقط)، يستبدل الكتلة، يحفظ إصدارًا «تحديث البيانات (n من m)»؛ الاستعلام
    الفاشل يحتفظ بنتيجته القديمة ويُبلَّغ؛ 400 `noQueries` لتصميم بلا استعلامات، 502 إن فشلت كلها.
  - **الواجهة**: قائمة «🔄 تحديث البيانات» في شريط الأدوات ببندين: «تحديث البيانات» (بلا موديل إن وُجدت استعلامات مسجَّلة؛ وإلا — بطلب
    المستخدم أن يبقى متاحًا لكل الأنواع — يعيد البناء بالموديل هذه المرة فتُسجَّل استعلاماته وتصير التحديثات التالية فورية، بتلميح في البند
    ورسالة في المحادثة) و«إعادة البناء
    بالبيانات الحالية» (رسالة للموديل عبر `ffAsk` تطلب إعادة تنفيذ الاستعلامات بلا تغيير التصميم — للصفحات القديمة أو التي كتبت
    أرقامها حرفيًا). سطر الوصف يعرض «بيانات حيّة (n استعلام، آخر تحديث قبل …)».
  - **منشئ العروض**: `POST /api/decks/{id}/refresh` + زر «🔄 تحديث البيانات»: لكل شريحة بـ`query.sql` تُعاد الصفوف وتُصاغ **حتميًا**
    بـ`Decks/DeckDataRefresher.Apply` (أول عمود نصي تسميات، أول رقمي قيم؛ صف واحد = مؤشر لكل عمود؛ table كل الأعمدة؛ غيرها نقاط
    «تسمية: قيمة»؛ تنسيق N0/N2 إنجليزي) ثم `UpdateSpecAsync`؛ الواجهة تحفظ المسودّة أولًا إن كانت معدَّلة.
  - اختبارات `FreeformDataRefreshTests` (حقن/قراءة/استبدال/مفاتيح/تهريب، وصياغة الشرائح) 190/190. تحقق Playwright على الـ mock:
    صفحة بكتلة تعرض 5 → التحديث يرفع الإصدار ويعرض 99 ومعلومة «آخر تحديث الآن»؛ تصميم بلا استعلامات يعطّل البند السريع ويرسل
    إعادة البناء للموديل؛ شريحة مؤشرات تُحدَّث. **التزام الموديل الحقيقي بالعقد (قراءة JEEM_DATA لا الأرقام الحرفية) لم يُجرَّب هنا**
    وهو ما يحدد فائدة التحديث السريع؛ الاحتياط بالموديل يغطي غيره.
- **المرحلة 2 ✅ — شارة «تغيّرت البيانات» والتحديث التلقائي عند الفتح**: `Data/DataFingerprintService.cs` (singleton): `ExtractTables`
  يقرأ أسماء الجداول بعد FROM/JOIN (أقواس/مخططات/عربي) من SQL الاستعلامات، ويقبل منها ما في كتالوج المشروع فقط؛ لكل جدول
  `COUNT_BIG(*)` + `CHECKSUM_AGG(BINARY_CHECKSUM(*))` (يكتشف الإضافة والحذف والتعديل؛ عند نوع لا يقبله ← العدد وحده؛ جدول مفقود ←
  `missing`) بذاكرة 45 ثانية لكل جدول، والناتج تجزئة SHA-256 مقطوعة (24 حرفًا). تُحفظ `DataFingerprint` + `AutoRefresh` على
  `FreeformDesigns` (مع `SetQueriesAsync(..., fingerprint)` بعد كل بناء/تحديث) وعلى `Decks` (`SetDataStateAsync` بعد التوليد والتحديث).
  `GET /api/freeform/{id}` و`GET /api/decks/{id}` يعيدان `dataChanged` (null بلا بصمة؛ true إن اختلفت البصمة الحالية عن المحفوظة).
  `PUT /api/freeform/{id} {autoRefresh}` و`PUT /api/decks/{id}/auto-refresh {on}`. الواجهة: شارة صفراء «⚠️ تغيّرت البيانات — حدّث»
  (`#ff-stale`/`#dk-stale`) تظهر عند الفتح وتُطلق التحديث بلا موديل بالنقر وتختفي بعده؛ خيار «تحديث تلقائي عند الفتح» (مربع في
  قائمة 🔄 لتصميم حر، زر «⏱ تلقائي» في منشئ العروض) يجعل الفتح يحدّث فورًا إن تغيّرت البصمة برسالة في المحادثة. اختبار
  `DataFingerprintTests` (استخراج الجداول) 191/191. تحقق Playwright على الـ mock: الشارة تظهر لتصميم ببيانات وتختفي بعد التحديث
  ولا تظهر لتصميم بلا استعلامات، ضبط التلقائي يُحفظ، الفتح مع التلقائي يحدّث فورًا، والعرض: شارة + تلقائي + تحديث. **البصمة الحقيقية
  على SQL Server لم تُجرَّب هنا**؛ تكلفتها مسح كامل للجدول مرة كل 45 ثانية على الأكثر عند الفتح.
- **المرحلة 3 ✅ — الصفحات المنشورة حيّة** (`Presentations/PresentationLiveDataService.cs`): العرض المنشور يحمل مصدره داخل المنصة
  (`Presentation.SourceKind` = `freeform|deck` + `SourceId`، و`LiveData` تُفعَّل تلقائيًا عند النشر من مصدر له استعلامات؛ النشر المكرر
  يحترم إيقافًا سابقًا). `GET …/content` العام يحقن قبل التقديم آخر نتائج الاستعلامات المسجَّلة (تصميم حر: `FreeformDataBlock.Inject`؛
  عرض: `ReplaceDeckSpec` يستبدل `#deck-spec` مع الإبقاء على `brand/template/templateMode` المرفقة في الصفحة المنشورة) — الاستعلامات
  ثابتة من البناء وتُنفَّذ بـ`RunReadOnlyQueryAsync` بصلاحيات **صاحب التصميم** (`SourceSelection.AllEnabled` + `UserId`/`IsAdmin` من
  حسابه) لا بصلاحيات المشاهد المجهول، ومخزَّنة مؤقتًا لكل عرض `Presentations:LiveDataCacheSeconds` (60) ببوابة لكل عرض ضد التزاحم؛
  الفشل يعيد آخر نتيجة مخزَّنة. `GET …/live-data` (بلا دخول، بالمعرّف أو بالاسم) يعيد `{live, refreshedAt, queries:{qN:{rows,rowCount}},
  spec?, failed}` **بلا SQL**؛ `PUT {id}/live-data {on}` لصاحبه/المسؤول (400 لملف مرفوع بلا مصدر). الإبطال عند إعادة النشر والتحديث
  اليدوي. الجسر: `presentation.html` نوع `data` → `/live-data`؛ `jeem-page.js` يضيف `jeem.data.{get, load, watch, autoInterval, meta}`:
  `load` يحدّث `window.JEEM_DATA`/`JEEM_DATA_META` ويبث `document` حدث `jeem:data` عند تغيّر `refreshedAt`، والاستطلاع التلقائي كل 60
  ثانية داخل المنصة لصفحة فيها `JEEM_DATA` أو `#deck-spec` (`autoInterval = 0` يعطّله؛ يتوقف عند `live:false`). النشر من تصميم حر
  ببيانات يضمن `jeem-page.js` (`FreeformDataBlock.EnsurePageBridge`)، ونظام الموديل يطلب `render()` واحدة تُستدعى عند التحميل وفي
  مستمع `jeem:data`. الصفحة المنشورة للعرض (`DeckHtmlExporter`، الجسر مضمَّن متى وُجدت شرائح باستعلام) تعيد `JEEM_DECK.present` على
  الشريحة الحالية (`opts.startAt`) عند وصول `spec`؛ `present` صار يستبدل مستمع لوحة المفاتيح السابق بدل مضاعفته. الواجهة: زر
  «🟢 حيّة / ⚪ لقطة» في قائمة «العروض التقديمية» (لصاحبه؛ شارة فقط لغيره؛ لا يظهر لملف مرفوع)، ورسالة النشر تذكر أن الصفحة حيّة.
  توثيق المؤلفين في `docs/presentations-data.md`. اختبارات `PresentationLiveDataTests` (الحقن، استبدال المواصفة مع الهوية، كائن الجسر
  بلا SQL، الجسر مرة واحدة) 197/197، وتحقق Playwright بصفحة المشاهدة الحقيقية والجسر الحقيقي على الـ mock: المحتوى يُقدَّم بقيمة متغيّرة،
  الـ API محجوبة من داخل الإطار، `load` يحدّث القيمة ويبث الحدث، `watch` يعمل، العرض يعيد الرسم على الشريحة نفسها بقيم جديدة وسهم واحد
  ينقل شريحة واحدة، ملف مرفوع يعيد `live:false`، الزر يرسل PUT ويتبدّل، بلا تمرير أفقي على 390px. **قيد واعٍ**: كتلة `jeem-data`
  المحقونة في صفحة تصميم حر تحمل جمل SQL (قرار المرحلة 1) فهي مرئية لمن يفتح مصدر الصفحة المنشورة؛ مسار `live-data` لا يرسلها.
- **شريط مصغّرات الشرائح** (`wwwroot/js/jeem-slides.js`، لصفحات نوع «شرائح»): يكتشف `section.slide`/`.slide`/`[data-slide]` (≥2) ويضيف
  شريطًا ثابتًا أسفل الصفحة (`#jeem-strip`) بمصغّرات **حيّة** لكل شريحة (نسخة `cloneNode` بلا ids/سكربتات، مفروض عليها display/opacity
  وأبعاد الشريحة الظاهرة، مصغّرة بـ `transform: scale(128/العرض)`)، ورقم كل شريحة وعدّاد «4 / 8»، وزر «▾ إخفاء/▴ إظهار المصغّرات» يُحفظ في
  localStorage (داخل srcdoc المعزول يفشل بصمت). التنقّل بالنقر: `window.goToSlide(i)` إن عرّفتها الصفحة (نظام الموديل لنوع شرائح صار
  يطلبها ويطلب تضمين `<script src="/js/jeem-slides.js">`)، وإلا نقل صنف التفعيل المكتشف (on/active/current/…) إلى الشريحة المستهدفة
  وبث `jeem:slide`، وإلا `scrollIntoView`. المزامنة مع تنقّل الصفحة نفسها بـ MutationObserver على class + scroll. مخفي في الطباعة.
  الحقن: المعاينة (`ffSandboxHtml(html, withEditor, kind)` تضيف `<script id="ff-slides-kit">` إن غاب، وفي المعاينة التفاعلية للمعرض)،
  وعند النشر في الخادم (`FreeformDataBlock.EnsureSlidesKit` في `Publish` لنوع slides). عدّة التعديل المباشر تحذف `#ff-slides-kit`/
  `#jeem-strip`/`#jeem-strip-style` قبل الحفظ فلا يُحفظ الشريط في الصفحة. صفحات العرض التوضيحي للشرائح تعرّف `goToSlide`. تحقق
  Playwright: 8 مصغّرات بمحتوى لعرض توضيحي، النقر ينقل ويحدّث العدّاد، زر «التالي» في الصفحة يحدّث المصغّرة النشطة، الإخفاء يعمل،
  وصفحة شرائح بلا `goToSlide` تنتقل بنقل الصنف، والحفظ من وضع التعديل بلا أثر للشريط.

## مساعد «جيم» في صفحة العرض المنشور — المرحلة 1 ✅ (`Presentations/PresentationAssistantService.cs`)

- **الفكرة** (طلب المستخدم): زر عائم في صفحة المشاهدة العامة `presentation.html` (خارج الإطار المعزول، فالميكروفون والـ API
  بكوكي المشاهد يعملان) بشخصية جيم: **الشعار نفسه بمساراته الأصلية** مع عينين على الضلع العلوي وفم على الضلع السفلي السميك
  (`wwwroot/js/jeem-assistant.js`، SVG مضمّن `CHAR`) في أربع حالات بـ`data-state` على الجذر `.ja`: `idle` (رمش)، `listening`
  (عينان واسعتان + حلقة نبض)، `thinking` (الأعمدة تنبض)، `speaking` (عينان مبتسمتان + فم يفتح ويغلق + الأعمدة تتمايل).
  `prefers-reduced-motion` يلغي كل الحركة (مُتحقَّق: 0 حركات). المساعد **يعرف الملف كله لا الشريحة الظاهرة**.
- **السياق** حتمي من الصفحة المنشورة كما تُقدَّم (بعد حقن البيانات الحيّة) — `ExtractContext(html, title)`: `#deck-spec` → نص كل
  شريحة (عناوين، نقاط، أعمدة، مؤشرات، رسوم، جداول حتى 60 صفًا، مهام، ملاحظات المتحدث)؛ وإلا `section.slide` (≥2) → أسطر كل شريحة
  بما فيها نص SVG/foreignObject (PowerPoint المرفوع كما هو)؛ وإلا `DeckImporter.Extract` للصفحة (فقرات/جداول/روابط/كتل بيانات).
  ثم صفوف `JEEM_DATA` (`FreeformDataBlock.Parse`) **بلا جمل SQL** (الكتلة تُحذف قبل الاستخراج). سقف 60K حرف، مخزَّن 10 دقائق ما لم
  يتغيّر `UpdatedAt` (`Invalidate` عند الاستبدال وتبديل البيانات الحيّة).
- **النداء**: `AskAsync` نداء مرحلي واحد **بلا أدوات** (`StagedCall` بـ `SystemPrompt` ثابت يلزمه بالمحتوى فقط وبأسلوب يصلح للقراءة
  الصوتية ويعيد `{reply}`)، المحادثة السابقة (≤12 دورة) تُرسل من المتصفح ولا تُخزَّن في الخادم، ويُسجَّل في الاستهلاك باسم
  **صاحب العرض** بعنوان `[مساعد العرض] <العنوان> — <السؤال>`. **لا وصول لقاعدة البيانات في هذه المرحلة** (المرحلة 2 المقترحة:
  `query_data` بصلاحيات صاحب العرض).
- **التحكم**: `Presentation.Assistant` (افتراضيًا true) و`AssistantPolicy` (`anyone`/`members`) — أعمدة جديدة في `Presentations`،
  `PUT /api/presentations/{id}/assistant {enabled, policy}` لصاحبه/المسؤول؛ قائمة «العروض التقديمية» فيها قائمة «جيم: لأي شخص /
  لأعضاء المنظمة / موقوف» (`data-pres-assistant`). عام بلا دخول (بالمعرّف أو `by/{org}/{slug}`): `GET …/assistant`
  (`enabled/allowed/reason`) و`POST …/assistant/ask {question, history}` (401/403 بحسب السياسة، 429 عند السقف، 503 بلا مزوّد).
  السقف في الذاكرة (`RateLimiter` بنافذة منزلقة): `Presentations:AssistantPerViewerPer10Min` (20، بمفتاح المستخدم أو IP) و
  `Presentations:AssistantPerPresentationPerHour` (300).
- **الصوت**: Web Speech API (`SpeechRecognition` بلغة الصفحة `ar-SA`) للاستماع — الضغط على الميكروفون يشغّل **حلقة صوتية**: استماع →
  إرسال → قراءة الرد بـ`SpeechSynthesis` (صوت عربي إن وُجد، مقطّع جملًا لتفادي توقف Chrome بعد ~15 ثانية) → استماع مجددًا حتى يضغط
  المستخدم مرة أخرى أو يغلق اللوحة؛ زر 🔊 يوقف القراءة التلقائية للكتابة. بلا دعم: زر الميكروفون يختفي ويبقى الشات. يحتاج HTTPS.
  المحادثة تُحفظ في `sessionStorage` (`ja:<apiBase>`). **فقاعة تنبيه عند الفتح** (طلب المستخدم): بعد ~0.9 ثانية من تحميل الصفحة تظهر
  فوق الزر `#ja-hello` («👋 أهلًا! أنا جيم، أعرف محتوى هذا العرض كاملًا…») مع إيماءة للشخصية (`.ja-wave`)؛ النقر عليها يفتح اللوحة، ✕ يغلقها،
  وتختفي وحدها بعد 12 ثانية؛ مرة واحدة لكل جلسة متصفح (`ja:<apiBase>:hello`) ولا تظهر إن كانت هناك محادثة سابقة أو المساعد غير مسموح. الموديل غير معطَّل: الصفحة بلا سمة `enabled` تزيل الزر كليًا؛ `allowed=false`
  يعرض السبب ورابط الدخول ويعطّل الإدخال.
- اختبارات `PresentationAssistantTests` (مواصفة عرض، شرائح SVG، بيانات بلا SQL، اقتطاع، سياسة، سقف) 214/214. تحقق Playwright على خادم
  وهمي بصفحة المشاهدة الحقيقية: الزر والحالات الأربع، الترحيب والاقتراحات، سؤال من اقتراح ثم بالكتابة مع تاريخ المحادثة، تنسيق الرد
  (غامق/قائمة)، 429 برسالة، الاحتفاظ بالمحادثة بعد إعادة التحميل، Escape يغلق، `members` بلا دخول يعرض الإشعار ويعطّل الإدخال، موقوف
  يزيل الزر، بلا أخطاء JS وبلا تمرير أفقي على 390px. **الرد الحي بموديل حقيقي والصوت في متصفح حقيقي لم يُجرَّبا هنا**
  (لا مفتاح ولا ميكروفون في بيئة الجلسة) — أول تجربة على جهاز المستخدم.

## ربط ملف برابط عام ومزامنته (الخيار الأول من مزامنة الجداول السحابية) — المرحلة 1 ✅

- **القرار** (بعد عرض ثلاثة خيارات: رابط عام / OAuth لملفات الحساب الخاصة / مصدر خارجي مركزي): البدء بالرابط العام على مستوى
  الملف في «الملفات». الشرط: الملف مشارك «أي شخص معه الرابط» (عرض). الملفات الخاصة داخل الحساب تحتاج الخيار الثاني (لم يُنفَّذ).
- **الخادم** `Repository/LinkedFileFetcher.cs`: `ToDownloadUrl` يحوّل رابط المشاركة إلى تنزيل مباشر — Google Sheets (`/spreadsheets/d/<id>`
  → `export?format=xlsx` للملف كاملًا، أو `format=csv&gid=` لورقة بعينها إن حمل الرابط `gid`)، OneDrive (`1drv.ms`/`onedrive.live.com` →
  `api.onedrive.com/v1.0/shares/u!<base64url>/root/content`)، SharePoint (`download=1`)، Dropbox (`dl=1`)، وأي رابط مباشر. `FetchAsync`
  ينزّل (≤60MB، عميل `linked-files` بمهلة 60 ث) ويكشف الصيغة بـ`DetectExtension` (توقيع zip = xlsx، اسم الملف في الترويسة، نوع المحتوى،
  الرابط، أو شمّ CSV) ويرفض صفحة HTML برسالة «غالبًا الملف غير مشارك للعامة» و401/403 برسالة «يتطلب تسجيل دخول». ثم يمر الملف على
  `UploadParser.ParseAsync` نفسه (`FetchAndParseAsync` في `RepositoryController`) فيدخل مسار الرفع العادي بلا استثناء.
- **النموذج والمخزن**: أعمدة `SourceUrl/LastSyncedAt/SyncError` على `repo_Files` (`SourceProvider` محسوب: google/onedrive/sharepoint/
  dropbox/url)، `SetSourceAsync`، `GetColumnsAsync` (من `ColumnsJson`)، `FindAsync`.
- **API**: `POST /api/repository/link {url, displayName, category, description}` → ملف جديد في المشروع بالرابط؛
  `POST files/{id}/sync` → إعادة التنزيل و`UpdateDataAsync` (هوية الجدول ثابتة كـ«تحديث الملف») ويعيد `{rows, columns, addedColumns,
  removedColumns, schemaChanged}`؛ الفشل 502/500 مع `keptOld` ويُسجَّل `SyncError` على الملف والجدول القديم يبقى؛ `DELETE files/{id}/link`
  فكّ الربط (يبقى الملف لقطة). تحليل المعاني في الخلفية بعد الربط والمزامنة.
- **الواجهة**: زر «🔗 ربط ملف برابط» بجوار «رفع ملفات جديدة» يفتح `link-modal` (رابط، اسم، تصنيف، وصف)؛ صف الملف المرتبط يحمل شارة
  `.link-badge` «🔗 Google Sheets · آخر مزامنة» (حمراء ⚠️ مع سبب الفشل في التلميح) وزر 🔄 يصير «مزامنة من الرابط» (`syncLinkedFile`) بدل
  رفع نسخة؛ `linkToast` يعرض النتيجة ويفصّل الأعمدة المضافة/المختفية ويذكّر بـ«تصحيح الأعمدة» عند تغيّر البنية.
- **سلوك تغيّر الأعمدة** (سؤال المستخدم): الصفوف والقيم آمنة؛ عمود جديد آمن؛ إعادة تسمية/حذف عمود تكسر الاستعلامات المحفوظة عليه
  (لوحات/تصاميم/عروض) وتُعالَج بـ«تصحيح الأعمدة» أو إعادة البناء — نفس سلوك «تحديث الملف» اليدوي.
- اختبارات `LinkedFileFetcherTests` (تحويل الروابط، المزوّد، كشف الصيغة) و`LinkedFileFetcherHttpTests` (CSV من تصدير Google بعنوان
  التصدير الصحيح، صفحة HTML → رسالة المشاركة، 403 → رسالة الدخول) 206/206. تحقق Playwright على الـ mock: الزر، خطأ رابط خاص، الربط يرسل
  الحقول ويغلق النافذة ويضيف الصف بالشارة وزر المزامنة، المزامنة تعرض تقرير الأعمدة، الفشل يبقي الجدول ويعلّم الشارة، بلا أخطاء وبلا تمرير
  أفقي على 390px. **التنزيل الحي من Google/OneDrive لم يُجرَّب هنا** (لا ملف مشارك متاح من بيئة الجلسة) — أول تجربة على جهاز المستخدم.
  **المرحلة 2** (مزامنة مجدولة كل ساعة/يوم بخدمة خلفية) لم تبدأ.
- **تصحيح بعد أول تجربة للمستخدم** (الملف المنزَّل فيه تبويب واحد والعربي مشوّه): رابط Google بـ`gid` كان يصدّر CSV لورقة واحدة فيُحفظ
  «الأصل» بلا باقي التبويبات، وExcel على Windows يفتح CSV UTF-8 بلا BOM بترميز النظام. الآن: (1) Google يُصدَّر **xlsx كاملًا دائمًا**
  (`ToDownloadUrl`؛ `GoogleGid` تلميح فقط) فـ«تنزيل الملف» يعيد كل التبويبات بترميز صحيح؛ (2) اختيار الورقة **بالاسم**: `TabularFileParser.
  ReadXlsx(file, sheetName)` و`SheetNames(file)` و`UploadParser.ParseAsync(..., sheetName)`، حقل «الورقة» في نافذة الربط
  (`LinkFileRequest.Sheet`)، وأعمدة `SourceSheet`/`SourceSheetsJson` على الملف (`RepositoryFile.SourceSheets`)؛ `POST files/{id}/sync
  {sheet?}` يغيّر الورقة ويزامن، وصف الملف يعرض قائمة `.link-sheet-pick` بالأوراق حين تزيد عن واحدة (التغيير يزامن فورًا) أو شارة
  الورقة؛ ورقة غير موجودة أو فارغة → رسالة تذكر الأوراق المتاحة؛ (3) تنزيل أي CSV من `files/{id}/download` يُسبق بـBOM إن غاب.
  **قيد باقٍ**: الملف الواحد = جدول واحد (ورقة واحدة)؛ لقراءة عدة تبويبات اربط الملف أكثر من مرة بورقة مختلفة لكل ربط. اختبار
  `MultiSheetXlsxTests` 207/207، وPlaywright: قائمة الأوراق الثلاث تظهر وتغييرها يرسل `{sheet}` للمزامنة.

## حقن سكربتات المنصة في صفحة مرفوعة: قبل «آخر» `</body>` (2026-11-05)

- **علّة حقيقية**: صفحة المستخدم «دور الإدارة في مشروع الخوارزمي» المرفوعة كما هي في «تصميم حر» ظهرت ميتة بالكامل (لا تبويبات ولا
  قائمة مسؤوليات، والمهام على «جارٍ التحميل…») بخطأ `Unexpected identifier 'click'`. السبب أن `ffSandboxHtml` كانت تحقن سكربتَي
  إصلاح الروابط وتعديل النصوص قبل **أول** `</body>`، والصفحة تحمل `</body>` داخل نص JavaScript مقتبس (دالة تعيد بناء الملف عند الحفظ)،
  فوقع الحقن داخل سكربت الصفحة وكسره. الشيء نفسه كان في `FreeformDataBlock.EnsurePageBridge/EnsureSlidesKit` (وأسوأ: `Regex.Replace`
  لكل التكرارات) وزر الطباعة.
- **الإصلاح**: `ffInsertBeforeBodyEnd` في app.js و`FreeformDataBlock.InsertBeforeBodyEnd` في الخادم (آخر `</body>` بلا حساسية لحالة
  الأحرف، وبلا وسم يُلحق في النهاية) — أي حقن جديد في صفحة ليست من إنتاجنا يمر منهما. اختبارات `FreeformInjectionTests`.
- **جسر بيانات العرض داخل معاينة المحرر** (app.js، قبل مستمع `jeemEdit`): صفحة تضمّن `jeem-page.js` تنادي `jeem.store/viewer/data`
  بـ postMessage ولم يكن في المحرر من يجيبها (مهلة 15 ثانية ثم خطأ). الآن `ffBridgeHandle`: تصميم منشور → وكيل إلى
  `/api/presentations/{presentationId}/…` (نفس عقد `presentation.html`) فيتشارك المحرر والمشاهدون البيانات؛ غير منشور → مخزن مؤقت
  في localStorage المتصفح بمفتاح `jeem.ff.<designId>:<key>` بإصدار وتعارض 409؛ مصغّرات المعرض تُجاب للعرض فقط (`set` → forbidden).
- **تكييف تبويب المهام في صفحة المستخدم** (إصدار 2 من التصميم): بدل `claude.use("artifact")`/تنزيل الملف صار يضمّن `jeem-page.js`
  ويقرأ/يحفظ تحت المفتاح `tasks` (البذرة من كتلة `tk-data` حين لا قيمة محفوظة، تعارض يطلب إعادة الحفظ بعد المراجعة، `onChange` للتحديث
  من الآخرين، وخارج المنصة عرض فقط). تحقق حي بـ puppeteer-core على Chrome المثبّت (Playwright غير متاح): المسؤوليات والعلاقات والمهام
  تعمل في المعاينة، الحفظ يكتب الإصدار 1 ويظهر بعد إعادة الفتح، وصفر أخطاء من صفحة المستخدم (الأخطاء الباقية في الكونسول من تصاميم
  أخرى ولّدها الموديل).
- **«فتح في نافذة» كان يفقد الجسر**: الصفحة تُفتح من رابط `blob:` فلا تُحل الروابط الجذرية (`/js/jeem-page.js` لا يُحمَّل ولا حتى `fetch`
  نسبي) فتتحول الأجزاء القابلة للتعديل إلى عرض فقط — وهذا ما ظنّه المستخدم «العرض لا يسمح بالتعديل». `ffStandaloneHtml` في app.js
  يجعل الروابط الجذرية مطلقة إلى أصل المنصة ويضيف `<meta name="jeem-design" content="<designId>" data-presentation="<presentationId?>">`؛
  و`jeem-page.js` خارج الإطار: مع `data-presentation` ينادي واجهة بيانات العرض المنشور مباشرة (`viaApi` بأصل المنصة من `platformOrigin()`
  = مصدر السكربت نفسه، بكوكي المستخدم) فتتشارك النافذة ومساحة العمل والرابط العام البيانات؛ وبلا نشر يستخدم `jeem.ff.<designId>:<key>`
  في localStorage، وهو المفتاح نفسه الذي يستخدمه جسر المحرر. تحقق حي: النافذة تحفظ الإصدار 7 في بيانات العرض ومساحة العمل تراه.
  الصفحة المنشورة نفسها (`/p/…`) كانت تسمح بالإضافة والحذف والتعديل لأي زائر (سياسة `anyone`) — مُتحقَّق مسجَّلًا وبدون تسجيل.
- **قائمة «التصاميم»/«العروض» في رأس شريط المحادثة كانت مبتورة** (علّة أبلغ عنها المستخدم بصورة): الزر عند الحافة الداخلية للشريط
  (يسار النافذة في RTL) و`.dropdown-panel` العادية تمتد من الزر إلى الخارج فتُقطع عند حافة النافذة، وبنودها `nowrap`. الحل في ذيل
  jeem.css كقائمة محادثات الاستفسارات: `#ff-list-panel.dropdown-panel`/`#dk-list-panel.dropdown-panel` تمتد إلى الداخل
  (`inset-inline-end:0`) بعرض `min(340px, 100vw - 32px)` وتمرير رأسي، وبنود «التصاميم» تلتف (`white-space:normal`) والإصدار سطر مستقل.
  تحقق puppeteer على 1400px و390px: 16 و10 بنود كلها داخل النافذة بلا بتر.
- **نافذة «ربط ملف برابط» (الملفات)**: حقولها كانت بعرضها الافتراضي الضيق لأنها بلا غلاف `label` كنموذج «تفاصيل الملف». بطلب المستخدم
  أُضيفت في app.css قواعد `#link-form` (الحقول `width:100%` بمظهر حقول `#file-form`، تسمية فوق كل حقل، النافذة 520px). تحقق puppeteer:
  الحقول الأربعة بعرض النموذج كاملًا على 1200px و390px بلا تمرير أفقي.

## وثيقة المميزات (`docs/features/`)

- 11 فصلًا بالعربية تصف خصائص المنصة كمنتج (ما هي، المشكلة، كيف تعمل، ما يميزها، القيود) — لا دليل استخدام.
  الجمهور: الإدارة والعملاء والمبيعات والمنضمون الجدد. الفهرس في `docs/features/README.md`.
- **عند إضافة ميزة جديدة** تُحدَّث بطاقتها في الفصل المناسب هنا مع توثيقها التقني في هذا الملف؛ والملحق
  `11-limits.md` يذكر ما لم يُختبر حيًّا وما على الخارطة — يُحدَّث عند إنجاز أي بند منه.

## مظهر معاينة المعرض (JR) للوحة المحادثة الحقيقية (2026-11-18)

- **القرار** (بعد مقارنة المستخدم بين لوحة المحادثة ولوحة تصميم حر): لوحة المحادثة أصح بيانات لكن أقل جمالًا؛ بدل ابتكار مظهر
  جديد أُخذ مظهر معاينة المعرض (`dash-render.js`/قواعد `.jr-*` في jeem.css) الذي أعجب المستخدم وطُبِّق على اللوحة الحقيقية بالكود،
  مع بقاء رسوم DevExtreme للبيانات الحقيقية. المعاينة نفسها لم تُمس.
- **الرأس** (`renderDashboard` في app.js): شعار المشروع واسمه من `/api/decks/brand` (`state.dashBrand`: undefined = لم تُطلب،
  تُجلب مرة بـ `loadDashBrand` وتُعاد الرسم عند وصولها؛ تُبطَل عند حفظ الهوية من منشئ العروض)، سطر «لوحة متابعة · <الجهة>»،
  عنوان = اسم اللوحة المحفوظ أو أول جملة من الملخص (`firstSentence`)، الملخص كسطر فرعي `.dash-sub`، وشارة «بيانات حيّة» حين يحمل
  أي عنصر `query.sql` (لا في المشاركة). مصادر البيانات بلا بادئة المخطط `proj_<id>.`.
- **رأس البطاقة** (`widgetShell`): `.widget-head-t` يضم العنوان وتحته `.widget-src` (أول جملة من `source` بلا بادئة المخطط، سطران
  كحد أقصى) لغير المؤشرات؛ نافذة ⓘ تبقى للنص الكامل.
- **المؤشرات**: التسمية أعلى (عنوان البطاقة بخط صغير)، الرقم 28px تحتها بمحاذاة البداية، ثم التغيّر والخط المصغّر. المؤشرات
  المتتالية تُجمَّع في `.kpi-row` (شبكة فرعية تملأ العرض، حتى 4 في الصف، 2 على الجوال) حتى لا تتمدد البطاقة إلى ارتفاع رسم مجاور.
  السحب والإفلات يعمل بمعرّف العنصر فلا يتأثر بالتجميع.
- **الشبكة**: 12 عمودًا — رسم 6، جدول/`large`/`full`/مقارنة 12، `small` 3؛ container query على `#dash-pane`: 640–1039px كل شيء 12
  والمؤشرات نصف الصف، <640px كلها 12 والمؤشرات اثنان في الصف. **الفلاتر** بطاقة واحدة برقائق 26px، **التبويبات** أزرار داخل إطار.
- تحقق Playwright بالواجهة الحقيقية ولوحة الفرص الحقيقية (7 عناصر، 5 فلاتر) على 1900 و1280px مع هوية وهمية: الرأس والشعار
  والشارة والفلاتر والمؤشرات في صفها والرسوم SVG وسطر المصدر، بلا أخطاء JS وبلا تمرير أفقي. 225/225 اختبار.

## محرّك الرسوم الموحّد `wwwroot/js/jeem-viz.js` بدل DevExtreme (2026-11-18)

- **القرار** (المستخدم: «وحّد الرسوم على محركنا»): رسوم لوحات المحادثة صارت SVG خالصًا يكتبه كودنا بلغة معاينة المعرض
  (dash-render.js)، بلا مكتبة خارجية ولا ترخيص ولا شريط «For evaluation purposes only». **العقد نفسه** الذي كانت عليه
  `jeem-dx.js`: `JEEM_VIZ.mount(holder, spec, {theme, fmt})` يعيد `{instance, holder, rendered, svg(), freeze(), destroy()}`،
  والمواصفات من app.js كما هي (`bar|line|multi|forecast|pie|radial|funnel|treemap|scatter|sparkline` + `onPointClick`).
  `window.JEEM_DX` اسم بديل للمحرك نفسه، ومراجع app.js صارت `JEEM_VIZ`. تصدير PPTX يلتقط SVG المحرك كما كان (`freeze()`
  يزيل صنف الحركة).
- **اللغة البصرية**: أشرطة أفقية مدوّرة بقيمة عند الطرف (فئات ≤14 غير زمنية)، أعمدة رأسية للزمني (أول فترة في جهة البداية
  بحسب RTL)، خط ناعم (Catmull-Rom) بعلامات مفرغة ومساحة باهتة، حلقة بإجمالي في المنتصف وشرح جانبي بالنسب، تنبؤ بخط متقطع
  ونطاق ثقة مظلل، مقياس دائري، قمع، خريطة شجرية (squarify)، مبعثر، خط مصغّر بلون الحالة. الألوان من رموز الهوية
  (`--chart-1..4`، `--line`، `--ink-3`…) تُقرأ من الحاوية. تلميح `.viz-tip` عند التحويم/التركيز، شرح `.viz-legend` تحت الرسم،
  حركة دخول بـ CSS (`.viz-anim`) تُلغى مع `prefers-reduced-motion`، وإعادة رسم عند تغيّر عرض الحاوية (ResizeObserver).
  **الـ SVG بسمة `direction="ltr"`** حتى تكون `text-anchor` هندسية؛ الاتجاه المنطقي يُحسب من `isRtl()` في كل رسم.
- **الحذف بإذن المستخدم («احذف»)**: `wwwroot/lib/devextreme/` (الحزمة ووصفة البناء وREADME)، `js/jeem-dx.js`،
  `Controllers/UiConfigController.cs` (مسار `/api/ui-config.js`)، قواعد `.dx-license`، والاسم البديل `JEEM_DX`. إعداد
  `DevExtreme:LicenseKey` في user-secrets لم يعد يُقرأ. القسم القديم «DevExtreme بدل ApexCharts» أعلاه تاريخ فقط.
- تحقق Playwright بالواجهة الحقيقية: لوحة بكل الأنواع (مؤشران بخط مصغّر، أشرطة أفقية، أعمدة زمنية، خط، دائري، مكدّس، خطوط
  متعددة، مقياس، قمع، خريطة شجرية، مبعثر) + تنبؤ على الخط: 10 رسوم SVG، 5 شروح، تلميح عند التحويم، نقر يضيف تصفية متقاطعة،
  `widgetToPptxInput` يعيد صورة لكل رسم، صفر حركات مع تقليل الحركة، بلا أخطاء وبلا تمرير أفقي. 225/225 اختبار.

## «لوحات المتابعة» نوعًا سادسًا داخل تصميم حر (2026-11-18) — المرحلة (أ) ✅

- **القرار** (المستخدم: «انقل صفحة المحادثة واللوحات داخل صفحة التصميم الحر بنوع جديد اسمه لوحات المتابعة»، ثم «لما أضغط على
  لوحة متابعة تظهر لي تلقائيًا الـpopup الخاصة بإضافة لوحة متابعة وأختار منها النموذج فيتعمل له attachment زي بالضبط اللي بيحصل
  في تصميم حر»؛ البند في القائمة يبقى اختصارًا؛ الاستفسارات لا تنتقل): بطاقة `.ff-kind.k-track` (`data-kind="track"`،
  `FF_KINDS.track`) سادسة في «اصنع شيئًا جديدًا» تعمل **كباقي الأنواع تمامًا**:
  1. النقر يفتح معرض تصميم حر نفسه (`openFfGallery('track')`): `ffGalItems()` لهذا النوع = كتالوج لوحات المحادثة كاملًا
     (`DASH_GALLERY`: العادية والتفاعلية) عبر `ffTrackItems()`/`ffTrackTemplateOf(d)` (مفتاح `chat:<id>` + `dashId` + `renderKind`)،
     فتُعرض ببطاقة معرض المحادثة الحرفية (`catalogOf` يحلّ `dashId`) مع شارة الجدوى، والتصنيفات `DASH_GAL_CATS`، والمعاينة الأصلية
     `openDashGalPreview` بعروضها التوضيحية. بطاقة «بلا نموذج» تصير «لوحة متابعة بلا نموذج»، وبطاقتا الرفع تُخفيان (نتاجهما صفحات).
  2. «استخدم هذا النموذج» في مضيف تصميم حر بنوع track → `ffSetTemplate(ffTrackTemplateOf(d))`: شريحة «📎 نموذج: X · لوحات المتابعة»
     فوق صندوق الكتابة (أو «✦ لوحة متابعة بلا نموذج»)، وتظهر في أول رسالة بالمحادثة، وتثبت بلا ✕ بعد البناء (`locked` في
     `ffRenderAttach` يشمل لوحة متابعة مبنية). المفتاح `chat:` لا يُحفظ في أي مكان — اللوحة تُحفظ في السجل كالمعتاد.
  3. الإرسال (`ffAsk` → `ffTrackAsk`): أول رسالة `startBlankDashboard()` ثم `ffTrackMount()` ثم المسار الحقيقي نفسه — نموذج عادي:
     `ask(text, text, {kind:'dashboard', key})`؛ نموذج تفاعلي: `useInteractiveTemplate(d, true)` (معامل `inPlace` جديد يتخطّى
     `showScreen('chat')`، و`openHistoryEntry` لا يبدّل الشاشة حين `ffTrackActive()`)؛ بلا نموذج: `ask(text)`. ما بعدها متابعة
     `ask(text)` على اللوحة نفسها.
  4. **الاستضافة**: عقدة `#dash-pane` نفسها (بشريط أدوات اللوحة: عرض/تحرير، تفعيل، تحديث، تصدير، مشاركة، نشر، تراجع، الأدوار،
     إضافة عنصر) تُنقل إلى `#ff-body` (`ffTrackMount`، مرساة تعليق `ffDashAnchor`، صنف `in-ff` عليها و`ff-track` على `#ff-pane`
     يخفي أزرار تصميم حر ويقفل العنوان)، وتعود إلى `#screen-chat` عند الخروج (`ffTrackUnmount`: من `showScreen` لأي شاشة أخرى،
     و«جديد»، و`ffOpen`، وبطاقات الأنواع). الحالة واحدة (`state.dashboard`/`state.messages`) فبند «المحادثة واللوحات» في القائمة
     يعرض اللوحة نفسها مع تبويب الاستفسارات. الرسائل: `renderMessages` تستدعي `ffTrackRenderMessages()` فتُعرض `state.messages`
     في `#ff-messages` بشكل `.cc-msg` مع فقاعة «يبني اللوحة…» أثناء `state.loading`؛ رأس اللوحة (`ffTrackHead`) اسم اللوحة/أول جملة
     من الملخص + عدد العناصر. `loadFreeformScreen` يعيد التركيب إن كان `FF.track`.
  - مضيف المرحلة 1 القديم (نقل `#screen-chat` كاملًا، `#ff-dash-host`/`ffOpenTrack`/`ffCloseTrack`/`ff-track-mode`) **أُزيل**.
  - تحقق Playwright بالواجهة الحقيقية (1600 و390، كتالوج وهمي ببطاقتين): المعرض يفتح من البطاقة بعنوان «لوحات المتابعة جديد»
    و«لوحة متابعة بلا نموذج» وإخفاء الرفع، المعاينة ثم الاستخدام يرفق الشريحة بالمفتاح `chat:pl-sales-pipeline`، الإرسال يحمل
    `template:{kind:'dashboard',key}` إلى `/api/chat` ويعرض اللوحة (7 عناصر، 5 رسوم، شريط أدوات اللوحة) داخل لوحة تصميم حر
    بعرض 920px والرسائل في الشريط بالمرفق، المتابعة ترسل `currentDashboard`، الاختصار من القائمة يعيد `#dash-pane` إلى شاشة
    المحادثة باللوحة نفسها والاستفسارات ظاهرة، العودة لتصميم حر تعرض البداية، «بلا نموذج» يبني من الصفر، والنموذج التفاعلي
    يستدعي `from-template` ويفتح السجل داخل تصميم حر؛ بلا أخطاء وبلا تمرير أفقي. 225/225.
- **شريط الأدوات بمنطق تصميم حر ✅** (طلب المستخدم: لا تصدير/طباعة/مشاركة/نشر للتكاملات/تفعيل/أدوار هنا؛ «نشر» يعطي رابطًا؛
  و«تحويل إلى» للتحويل إلى HTML): في وضع track يُخفى `#dash-toolbar` ويظهر `#ff-track-actions` في رأس لوحة تصميم حر (`.ff-track-actions`
  بدل `.dk-actions` الأصلية) بأزرار تنادي منطق اللوحة الموجود: **✏️ تعديل** (`ffTrackSetEdit` = `state.editMode` نفسه؛ شريط أصفر
  `#ff-tk-edit-bar` في `#ff-body` بإضافة عنصر/تراجع/إعادة/إنهاء يعكس `btn-add-widget`/`undo`/`redo` وحالة الحفظ التلقائي عبر
  MutationObserver على `#autosave-status`)، **📱 جوال** (صنف `mobile` على `#dash-pane`: عرض 390px و`align-self:center` — في عمود flex
  تلغي `margin:auto` التمدد فلا بد من `width` صريح — وcontainer query تعطي تخطيط الجوال)، **🔄 تحديث البيانات** (قائمة: بلا موديل =
  `btn-refresh`؛ بالموديل = متابعة بالمحادثة)، **⇄ تحويل إلى** (الأنواع الأربعة)، **🔗 الرابط**، **نشر**.
  - **نشر بنقرة** (`ffTrackPublish`): يفعّل اللوحة إن لم تكن مفعّلة (`activateHistoryEntry`؛ رابط المشاركة يحتاج مالكًا) ثم
    `POST /api/share` بـ`expiresAt: null` (بلا انتهاء) و`historyId`؛ (لاحقًا: الرابط مقروء ويُحدَّث في مكانه — انظر بند «رابط مقروء» أدناه؛ لم يعد يُستخدم localStorage). اللوحة التفاعلية تُستثنى برسالة.
  - **تحويل إلى HTML** (`POST /api/freeform/from-dashboard {kind, title, dashboard:{name,summary,widgets}}` في `FreeformController`):
    `DashboardSpecText` يصوغ المواصفة نصًا (العنوان، الملخص، ولكل عنصر العنوان/النوع/الحجم/الصفحة/SQL/البيانات ≤2500 حرف، ≤60K) ويطلب
    من الموديل تنفيذ SQL كل عنصر بـ`query_data` (فتُسجَّل في `JEEM_DATA` ويعمل التحديث بلا موديل)، ثم `GenerateAsync` بالنوع المطلوب →
    تصميم جديد «<العنوان> (لوحة)» يُفتح في تصميم حر (`ffTrackConvert` → `ffOpen`)، واللوحة الأصلية تبقى في السجل. اختبار
    `FreeformFromDashboardTests`.
  - **تعديل المسميات مباشرة** (في الشاشتين، وضع التحرير فقط): `makeInlineEditable` تجعل عنوان كل عنصر (`widgetShell`/`NoDataPlaceholderCard`/
    المقارنة) وعنوان اللوحة `#dash-head-title` وملخصها `#dash-head-sub` (يُعرض فارغًا بعنصر نائب في التحرير) `contenteditable` بإطار متقطع
    (`[data-inline-edit]`)؛ Enter يحفظ وEscape يلغي والسحب يُعطَّل أثناء التركيز. `renameWidget` (تراجع + حفظ تلقائي؛ يحفظ `templateTitle`
    الأصلي أول مرة ويستخدمه `rebuild`)، `renameDashboard` (`d.name` + `PUT /api/history/{id}/rename`)، `setDashboardSummary` (تراجع + حفظ).
  - تحقق Playwright بالواجهة الحقيقية (1600 و390): الشريط بأزراره السبعة وشريط اللوحة مخفي، التعديل يُظهر الشريط الأصفر و9 عناوين قابلة
    للتحرير، إعادة تسمية عنصر تُحفظ (`PUT` بالعنوان الجديد) مع `templateTitle`، عنوان اللوحة → `rename` ويظهر في رأس تصميم حر، الملخص →
    حفظ، إنهاء التحرير يبقي العناوين، الجوال 388px، النشر → تفعيل ثم `share` بلا انتهاء ورابط في الرسالة وزر الرابط و«تحديث النشر» (الثاني
    يوقف الأول)، التحديث السريع، التحويل → `from-dashboard` بـ7 عناصر ويفتح التصميم الجديد والمعاينة و`#dash-pane` يعود لشاشة المحادثة،
    والتعديل المباشر يعمل في الشاشة الأصلية أيضًا؛ بلا أخطاء وبلا تمرير أفقي. 227/227. **التحويل الحي بموديل لم يُجرَّب هنا.**
- **رابط المشاركة بصفحة كصفحة العرض المنشور ✅** (طلب المستخدم بصورة: الرابط كان يعرض المنصة بقائمتها الجانبية وشريطها):
  `bootSharedView` يضيف `body.is-shared` فتُخفى القائمة الجانبية والشريط العلوي وشريط أدوات اللوحة (app.css)، و`#shared-banner`
  صار رأسًا بشكل `presentation.html` نفسه (شعار `logo-lockup`، العنوان، «من <المنشئ>» من `creatorName` الذي صار يعيده
  `GET /api/share/{id}`، و«لوحة مشارَكة عبر جيم»). **مساعد جيم** يُحمَّل عند الحاجة (`sharedMountAssistant` → `js/jeem-assistant.js`)
  على `apiBase=/api/share/{id}`: `GET …/assistant` (مفعّل ومسموح لأي من يفتح الرابط، اللقطة عامة أصلًا) و`POST …/assistant/ask`
  في `ShareController` بسقف `TryConsume("share:"+id)` وسياق حتمي `PresentationAssistantService.DashboardContext(question, summary,
  widgetsJson)` (الملخص وكل عنصر بعنوانه ونوعه وتبويبه وصفوف بياناته حتى 60، **بلا SQL**) عبر `AskWithContextAsync` (المشترك مع
  العروض؛ الاستهلاك باسم صاحب الرابط). اختبار `ShareAssistantTests`. تحقق Playwright (1600 و390): الرأس بالشعار والعنوان والمنشئ،
  لا قائمة ولا شريط ولا أدوات، 7 عناصر و5 رسوم بعرض الصفحة، زر جيم يظهر والسؤال يصل ويُعرض الرد؛ بلا أخطاء وبلا تمرير أفقي.
- **رابط المشاركة حيّ: الفلاتر والتحديث في الصفحة نفسها ✅** (طلب المستخدم): `GET /api/share/{id}` يعيد `live` = صاحب الرابط
  موجود وصلاحيته على البيانات صالحة (`DashboardAccessService.CheckEligibilityAsync`) وفي اللوحة عنصر له `query.table`. مع `live`
  تضبط الواجهة `state.shareLive`: شريط الفلاتر التفاعلي (`buildFilterBar`) بدل القراءة فقط، التصفية المتقاطعة بالنقر، زر «🔄 تحديث»
  في رأس الصفحة (`#shared-refresh`) مع «آخر تحديث …» (`formatUpdatedAt`)، و**تحديث تلقائي عند كل فتح** (`applyFilters` بعد الرسم).
  `applyFilters` في وضع المشاركة الحيّ ينادي `POST /api/share/{id}/widgets/{index}/refresh` (`[AllowAnonymous]`، الفهرس فقط لا جدول
  ولا SQL من العميل — الشكل نفسه لـ`HistoryController.RefreshWidget`) ويُنفَّذ **بصلاحية صاحب الرابط** (`GetEffectiveSelectionAsync(owner)`)
  لا المشاهد؛ 409 عند فقدان الصلاحية فتعود الصفحة لقطة مجمّدة بسبب ظاهر (`filterRefreshWarning` يُحتفظ به، الزر يختفي، الشريط للقراءة).
  الحفظ التلقائي معطَّل في وضع المشاركة (`scheduleAutosave`) حتى لا ينشئ مستخدم مسجَّل يفتح الرابط لوحة جديدة في سجله. الرابط بلا
  `live` (ملف/صاحب محذوف) يبقى كما كان: لقطة مجمّدة بفلاتر للقراءة. التغيّر عن الفترة السابقة صار يعمل هنا (2026-12-09، انظر أدناه). تحقق Playwright (1600 و390 + حالة مجمّدة): 6 نداءات عند الفتح والمؤشر يتغيّر، اختيار رقاقة فلتر يعيد
  التنفيذ بالفلتر، زر التحديث يعيد النداءات ويحدّث الوقت، 409 يحوّل الصفحة لقطة بسبب، والمجمّدة بلا زر وبلا فلاتر تفاعلية؛ بلا أخطاء
  وبلا تمرير أفقي. 229/229.
- **التغيّر والخط المصغّر للمؤشرات في رابط المشاركة الحيّ ✅** (2026-12-09، صورة المستخدم: تظهر في التصميم ولا تظهر في صفحة النشر):
  كان `loadKpiDeltas` معطّلًا في المشاركة لأن `/api/widgets/kpi-delta` يتطلب دخولًا. الآن `POST /api/share/{id}/widgets/{index}/kpi-delta`
  (`[AllowAnonymous]`، بالفهرس فقط كمسار التحديث، بصلاحية صاحب الرابط، أي تعذّر = `delta: null` فيُخفى الحامل) والواجهة تناديه حين
  `state.shareLive`؛ اللقطة المجمّدة بلا تغيّر.
  **وزر «🔮 توقّع الأشهر الجاية»** في الرابط نفسه كان يفشل (401): `POST /api/widgets/forecast` صار `[AllowAnonymous]` (لا يلمس القاعدة — يحسب على
  الأرقام المرسلة) بحد 2000 نقطة (`MaxForecastPoints`) وسقف 30 طلبًا/10 دقائق لكل IP للزائر المجهول (429)؛ باقي `/api/widgets` يطلب دخولًا كما هو. تحقق حي (SQL Server، لوحة تحليلات المشاريع): 8 مؤشرات بالتغيّر والخط على 1400 والإنجليزية،
  والخط مخفي على 390 بقاعدة ≤420px نفسها في التصميم، بلا أخطاء. **غير مضمون في صورة البريد**: التصوير لا ينتظر اكتمال هذه الطلبات.
- **رابط مقروء للوحة المشارَكة `/d/{اسم-المنظمة}/{اسم-اللوحة}` ✅** (سؤال المستخدم: لماذا `?share=` بينما تصميم حر `/p/…`):
  أعمدة `Slug/OrganizationId/HistoryId` على `SharedDashboard` (ترحيل بالحلقة نفسها)، `SharedDashboard.PublicPath(orgSlug)` (بلا اسم →
  `/?share=<id>` القديم الذي ما زال يعمل) و`IsLive`. `POST /api/share`: الاسم من `request.Slug` أو العنوان بـ`PresentationSlug.Normalize`
  وفريد داخل المنظمة بلاحقة `-2`…؛ **وإن كان للوحة (`historyId`) رابط حيّ لصاحبه حُدّثت لقطته في مكانه** (`UpdateSnapshotAsync`) وأُعيد
  `{url, updated:true}` — فلا رابط جديد عند «تحديث النشر» ولا localStorage. `GET /api/share/by/{org}/{slug}` (عام) يحلّ الاسم ثم يعيد ما
  يعيده `GET {id}` (+`slug`/`url`)، `GET /api/share/links` (للمستخدم: `{id, historyId, url}` للروابط الحيّة) تغذّي `FF.trackLinks` (شارات
  «منشور» في المعرض وزر الرابط و«تحديث النشر»)، وقائمة `GET /api/share` تعيد `url` فتنسخه «روابط المشاركة». Program.cs: `/d/{org}/{slug}`
  يخدم `index.html` و`boot` يلتقط المسار ويمرّر `bySlugApi` إلى `bootSharedView`. `loadHistory` صار يتحقق أن الرد مصفوفة. اختبارات
  `SharePublicPathTests`. تحقق Playwright: النشر يعرض `/d/ثقة/لوحة-الإيرادات` والثاني «حُدّثت… على رابطها نفسه»، المعرض يعلّم «منشور» من
  الخادم، وفتح `/d/ثقة/x` يحلّ المعرّف ويعمل الرابط الحيّ كاملًا؛ بلا أخطاء. 231/231.
- **علّة حقيقية عند المستخدم: صفحة المشاركة ظهرت بقائمة جانبية وشريط قديم وزر عرض/تحرير** رغم أن index.html وapp.js الجديدين
  وصلا (زر التحديث ظاهر): المتصفح احتفظ بنسخة قديمة من `app.css` بلا قواعد `body.is-shared` (لا ترويسات تخزين على الملفات الثابتة).
  الإصلاح في Program.cs: `UseStaticFiles` بـ`Cache-Control: no-cache` (إعادة مصادقة بـETag عند كل تحميل) لكل الملفات الثابتة؛ وبالمناسبة
  `index.html` تحت مسار بمقطعين (`/d/{org}/{slug}` و`/o/{slug}` عبر الاحتياطي) كان يحلّ مراجعه النسبية `css/ js/ img/` تحت المسار
  نفسه فتفشل — `SpaIndex.Rewrite` يجعلها مطلقة (`/css/ …`) بلا مساس بمراجع `<use href="#i-…">`، ويُخدم من `/d/…` و`MapFallback`
  (مخزَّن بحسب وقت تعديل الملف). `sharedMountAssistant` يحمّل `/js/jeem-assistant.js` بمسار مطلق. اختبار `SpaIndexTests` (على ملف
  index.html الحقيقي). 233/233.
- **إزالة رأس اللوحة (2026-11-19، بقرار المستخدم)**: كتلة `.dash-head` (شعار الهوية، «لوحة متابعة · الجهة»، العنوان، الملخص، سطر
  المصادر/آخر تحديث/شارة «بيانات حيّة») لم تعد تُرسم في البناء ولا في المشاركة؛ `renderDashboard` يضع `state.dashMeta`
  (`sourceText/updatedText/metaHtml`) و`renderDashMetaLine()` يعرض المصادر وآخر تحديث في **شريط أدوات اللوحة** (`#dash-meta-line` في شاشة
  المحادثة)، وفي **رأس الصفحة المشارَكة** بجوار زر التحديث (`#shared-sources`)، وفي **رأس لوحة «لوحات المتابعة»** (`ff-meta`: العدد ·
  المصادر · آخر تحديث). تعديل اسم اللوحة في وضع track صار من `#ff-title` نفسه (blur → `renameDashboard`) بدل العنوان داخل اللوحة؛ الملخص
  لم يعد ظاهرًا (يبقى محفوظًا ويُحدَّث بالمحادثة). قواعد `.dash-head` في CSS باقية بلا استخدام. تحقق Playwright: لا `.dash-head`، المصادر في
  الشريط والمعرض والمشاركة، إعادة التسمية من `ff-title` تحفظ. 233/233.
- **علّة أبلغ عنها المستخدم: معرض تصميم حر «يرجع لأسفل وحده» عند التمرير لأعلى**: المصغّرات iframes بـ`sandbox="allow-scripts"`،
  وصفحة مولَّدة تنادي `focus()`/`scrollIntoView()`/`autofocus` (شرائح، لوحات بمؤقّتات) فيمرّر المتصفح الحاوية الأم `#ff-start`
  لإظهار العنصر المركَّز داخل الإطار ولو بلا تفاعل. الإصلاح: `ffSandboxHtml(html, withEditor, kind, quiet)` — مع `quiet` يُحقن
  `FF_THUMB_QUIET` أول `<head>` يعطّل `focus`/`scrollIntoView`/`scrollTo`/`scrollBy`/`window.focus` ويزيل `autofocus` داخل المصغّرة فقط
  (بطاقات المعرض `ffLoadThumb` ومعاينة النموذج الحيّة `ffLiveInto`)؛ المعاينة الحقيقية والتفاعلية بلا تغيير. تحقق Playwright بصفحة
  تنادي focus/scrollIntoView كل 300ms: بلا الإصلاح يثبت `scrollTop` عند 918، ومعه يبقى حيث يضعه المستخدم (0/400/0).
- **المرحلة (ب) ✅ — اللوحات المحفوظة في «تصاميمك السابقة»** (علّة أبلغ عنها المستخدم بصورة: لوحات المتابعة لا تظهر هناك):
  `ffShowStart` يحمّل السجل (`loadHistory` إن لم يكن محمَّلًا) ويدمج `ffTrackDesigns()` في `FF.list`: لكل لوحة محادثة محفوظة بطاقة
  `k-track` بمعرّف `h:<historyId>` وعنوانها سؤال اللوحة، ومصغّرتها **شبكة عناصرها** بـ`dashGalThumb` (أيقونة المحرك للتفاعلية) داخل
  `.ff-card-dash` بدل iframe، و«عُدِّل/فُتح قبل…»، وتبويبات الكل/تصاميمي/مشترك معي (`userId`) والتصفية بالنوع والبحث تعمل عليها؛ تبويب
  «المنشورة» وشارة «🔗 منشور» وزر نسخ الرابط من رابط المشاركة المسجَّل محليًا (`jeem.trackShare:<id>` → `/?share=<id>`). النقر →
  `ffOpenTrack(historyId)`: يرفق شريحة النموذج من `templateId` (أو «بلا نموذج»)، `startBlankDashboard` + `ffTrackMount` +
  `openHistoryEntry` (الحالة نفسها التي تعرضها شاشة المحادثة، مع رسالتي السجل في الشريط). تحقق Playwright (1600 و390): 3 بطاقات (مستند
  + لوحتان) بمصغّرة 7 عناصر وأيقونة المحرك، المنشورة تعرض اللوحة ذات الرابط، «مشترك معي» تعرض لوحة المستخدم الآخر، التصفية بالنوع،
  الفتح يعرض اللوحة داخل المضيف بعنوانها وشريحتها ورابطها و«تحديث النشر»، «جديد» يعيد المعرض، والتفاعلية تُفتح بلا تعديل؛ بلا أخطاء
  وبلا تمرير أفقي.

## تصدير PDF وPowerPoint من صفحات النشر لكل الأنواع (2026-11-19)

- **القرار** (طلب المستخدم): صفحتا النشر العامتان (العرض المنشور `/p/…` بأنواعه: تصميم حر، منشئ العروض، صفحة HTML/PowerPoint
  مرفوعة؛ واللوحة المشارَكة `/d/…`) تحملان في الرأس «تصدير: PDF · PowerPoint» بلا دخول.
- **PDF** = الصفحة نفسها عبر نافذة طباعة المتصفح (حفظ كـ PDF): في `presentation.html` رابط `…/content?print=1` يُفتح في تبويب جديد،
  و`PresentationsController.Content` مع `print=1` يحقن `<script id="jeem-print">` ينادي `window.print()` بعد التحميل (عبر
  `FreeformDataBlock.InsertBeforeBodyEnd`). في اللوحة المشارَكة الزر `#shared-exp-pdf` → `window.print()` (قواعد الطباعة تخفي
  `#shared-banner`).
- **PowerPoint**: `GET /api/presentations/{id}/export/pptx` و`GET by/{org}/{slug}/export/pptx` (`[AllowAnonymous]`، نفس شروط عرض
  المحتوى): لعرض من منشئ العروض (`SourceKind == deck`) المواصفة من `DeckStore` + هوية المشروع → `DeckPptxBuilder.SlidesFromSpec`
  (دالة جديدة: الرسم جدولًا بقيمه، المؤشرات، المهام ☑/☐، العمودان، الاقتباس، الصور data URL) ثم `DeckPptxBuilder.Build`؛ ولأي صفحة
  أخرى (تصميم حر، HTML مرفوع، PowerPoint مرفوع) الاستخراج الحتمي `DeckImporter.Extract` → `ToSpec` → الشرائح نفسها (بلا موديل). اسم الملف
  من العنوان (`SafeFileName`). في اللوحة المشارَكة الزر `#shared-exp-pptx` → `exportPptx(btn)` (صارت تقبل زرًا؛ التسمية = `.btn-label`
  أو نص الزر؛ العنوان من `d.name` أو عنوان الرأس) على `POST /api/export/pptx` الذي صار `[AllowAnonymous]` (المدخلات صور SVG وبيانات
  الواجهة فقط).
- اختبار `DeckPptxSpecExportTests` (التخطيطات والرسم جدولًا وبناء الملف) 234/234. تحقق Playwright (1400 و390): روابط التصدير في
  صفحة العرض بالمسارين الصحيحين وتنزيل من رابط PowerPoint، وفي اللوحة المشارَكة الزران في الرأس، PDF يستدعي الطباعة، PowerPoint يرسل
  7 عناصر بالعنوان ويعيد التسمية بعد التنزيل، بلا أخطاء وبلا تمرير أفقي. **جودة ملف PowerPoint لصفحة HTML حرّة تعتمد على الاستخراج
  الحتمي** (عناوين/فقرات/جداول) لا على الشكل البصري.
- **حالة الانتظار في «لوحات المتابعة» كتصميم حر** (علّة أبلغ عنها المستخدم بصورة: هيكل الأعمدة الداكن القديم): `dashLoadingHtml(title, hint)`
  في app.js بدل الهيكل الثابت في المواضع الثلاثة (`renderDashboard` بلا لوحة أثناء `state.loading`، `useInteractiveTemplate`،
  `mountInteractiveDashboard`): داخل وضع track تضع طبقة `ccSetLoading('ff-pane', …)` نفسها (دوّار + عنوان + تلميح) وتترك اللوحة فارغة،
  وفي شاشة المحادثة الهيكل كما كان؛ `dashLoadingDone()` تزيلها عند وصول لوحة عادية (`renderDashboard`) أو بعد جلب بيانات التفاعلية أو
  عند الخطأ. تحقق Playwright: الطبقة بعنوانها أثناء البناء ولا هيكل، تزول عند الرسم (7 عناصر)، وشاشة المحادثة تحتفظ بالهيكل.
- **المؤشرات أول اللوحة في وضع التحرير أيضًا** (علّة أبلغ عنها المستخدم بصورة: في التحرير نزلت البطاقات تحت الجدول بينما في العرض
  فوقه): كان `renderDashboard` يقدّم المؤشرات في العرض فقط ويبقي الترتيب الحقيقي في التحرير. الآن الترتيب نفسه في الوضعين، و`reorderWidget`
  يتجاهل إسقاط مؤشر على غير مؤشر (أو العكس) بلا تراجع لأنه بلا أثر ظاهر؛ السحب بين المؤشرات وبين باقي العناصر يعمل كما كان. تحقق
  Playwright بترتيب مخزَّن `kpi,kpi,table,kpi×3`: صف واحد بخمسة مؤشرات ثم الجدول في العرض والتحرير، سحب مؤشر على مؤشر يعيد الترتيب،
  وإسقاطه على الجدول لا يغيّر شيئًا.
- **مؤشّر تحميل بشعار جيم في كل حالات الانتظار** (طلب المستخدم: «لوجو جيم وأعمدته تتحرك فوق وتحت… في البناء أو العرض»):
  `wwwroot/js/jeem-loader.js` (`JEEM_LOADER.html({title, hint, size})`/`node`): الشعار بمساره الأصلي (المسار نفسه الذي يستخدمه المساعد)
  وأعمدته الثلاثة `rect.jl-bar` بحركة `jl-bounce` (scaleY من القاعدة بتأخير متدرج)، CSS تُحقن مرة (`#jeem-loader-css`)، وبلا حركة مع
  `prefers-reduced-motion`. يُستخدم في: طبقة `ccSetLoading` (تصميم حر، منشئ العروض، لوحات المتابعة) بدل `.cc-spin`؛ `dashLoadingHtml`
  في شاشة المحادثة (حاوية `.empty.dash-wait` بالشعار والعنوان والتلميح بدل هيكل الأعمدة الداكن — الهيكل احتياط فقط إن غاب السكربت)؛
  طبقة «جارٍ التحديث…» عند تطبيق الفلاتر (`#dash-loading .jl-slot` تُملأ عند الإقلاع)؛ الرابط العام للوحة (`bootSharedView` قبل الجلب)؛
  وصفحة العرض المنشور `presentation.html` (`#loading` حتى حدث `load` للإطار، ثم يُغطّي منطقة المحتوى تحت الشريط بـ`frame-pending`).
  تحقق Playwright (1600 و390): الشعار بثلاثة أعمدة وحركة `jl-bounce` في لوحات المتابعة والمحادثة والفلاتر والرابط العام وصفحة العرض،
  يزول عند وصول المحتوى، وبلا حركة مع تقليل الحركة؛ بلا أخطاء.
- **قائمة ⋮ لآخر بطاقة في الصف كانت تُبتر** (علّة أبلغ عنها المستخدم بصورة): `positionWidgetMenu` كانت تحصر القائمة داخل النافذة فقط،
  بينما اللوحة داخل `#dash-pane` بـ`overflow:auto` يقصّ ما يخرج عنه، فقائمة البطاقة عند الطرف الداخلي (أقصى اليسار في RTL) تمتد
  خارج الحاوية. الآن الحدود = أقرب حاوية قصّ (`#dash-pane`/`.modal-body`/`[data-menu-clip]`) ∩ النافذة، وعند الخروج من الطرف
  تنعكس القائمة لتمتد من الزر إلى الداخل. تحقق Playwright (1600 و390): قبل الإصلاح القائمة تبدأ عند 286 والحاوية عند 400؛ بعده
  تبدأ عند 438 داخل البطاقة.

## اختيار المصادر في تصميم حر (2026-11-19) ✅

- **الطلب**: «اختيار مصدر محدد لبناء اللوحة عليه» في صفحة تصميم حر. بنّاء تصميم حر كان يرى كل مصادر المشروع دائمًا
  (`CurrentAsync` بـ`GetEffectiveSelectionAsync(user, null)`).
- **الخادم**: عمود `SourcesJson` على `FreeformDesigns` (JSON بشكل `SourceSelection {systems, files}`؛ null = كل المصادر المتاحة للمستخدم)،
  يُعرض للواجهة باسم `sources` (`FreeformDesign.SourcesSelection`). الطلبات `generate`/`convert`/`from-dashboard` تقبل `sources`
  (قوائم صريحة؛ عدم الإرسال = لا تغيير)، و`PUT {id}` يقبل `sources` أو `clearSources:true`. الاختيار الفعلي = المرسل في الطلب وإلا
  المحفوظ مع التصميم وإلا الكل، **مقيَّدًا دائمًا بصلاحيات المستخدم** (`CurrentAsync(ct, requested)` → `GetEffectiveSelectionAsync`
  يقاطع مع المسموح). يُحفظ عند الإنشاء (`CreateAsync(..., sourcesJson)`) ويُحدَّث عند إرساله مع تعديل، و`refresh` بلا موديل يلتزم بالمحفوظ.
  `SourcesJsonOf` (internal) تعيد null للكل. اختبارات `FreeformSourcesTests` 237/237.
- **الواجهة** (app.js، قسم «مصادر البيانات لتصميم حر»): شريحة «🗄️ المصادر: X» بجوار شريحة النموذج في `#ff-attach` (`#ff-src-chip`؛ صنف
  `narrow` عند التقييد) تفتح لوحة `#ff-src-panel` فوق صندوق الكتابة: «كل المصادر» + الأنظمة + الملفات من `state.systems/sourceFiles`
  (تُحمَّل بـ`loadSources` عند الحاجة). `FF.sources` null = الكل؛ التغيير على تصميم مفتوح يُحفظ فورًا بـ`PUT` ويُعرض في سطر الوصف
  (`ff-meta`)؛ أول رسالة في المحادثة تحمل «🗄️ المصادر: …» مع مرفق النموذج؛ `generate` يرسل `sources` للتصميم الجديد، و`convert`
  و`from-dashboard` كذلك؛ إعادة فتح تصميم تستعيد الاختيار من `design.sources`. **في وضع لوحات المتابعة** الشريحة تتحكم في اختيار
  المحادثة نفسه (`state.onSystems/onFiles`، لأن اللوحة تُبنى عبر `/api/chat`) فتصل المصادر المختارة مع الطلب كما في شاشة المحادثة.
- تحقق Playwright (1600 و390): الشريحة «كل المصادر» ثم لوحة بـ3 مصادر، إلغاء اثنين → «المصادر: الفرص.csv» و`generate` يحمل
  `{systems:[], files:[f2]}` والرسالة والوصف يذكرانها، فتح تصميم محفوظ يستعيد الشريحة و«كل المصادر» يرسل `clearSources`، وفي لوحات
  المتابعة يصل `/api/chat` بـ`{systems:[crm], files:[f1]}`؛ بلا أخطاء وبلا تمرير أفقي. **البناء الحي بموديل على مصادر مقيَّدة لم يُجرَّب هنا.**
- **إعادة تسمية التبويبات (صفحات اللوحة) مباشرة** (طلب المستخدم بصورة): في وضع التحرير اسم **التبويب النشط** داخل `buildDashTabs` يصير
  `span` قابلًا للكتابة بـ`makeInlineEditable` (التبويبات الأخرى تبقى أزرار تبديل؛ النقر على الاسم القابل للتعديل لا يبدّل التبويب).
  الاسم ليس كيانًا مستقلًا بل حقل `page` في كل عنصر، فـ`renameDashboardPage(old, new)` يحدّثه في كل عناصر الصفحة مع التراجع والحفظ
  التلقائي وينقل `state.activeDashTab`. «عناصر أخرى» (التبويب الضمني للعناصر بلا صفحة) وصفحة المشاركة لا تُعدَّل. تحقق Playwright
  (1600 و390): بلا تحرير لا شيء قابل للكتابة، في التحرير النشط فقط، الكتابة + Enter تغيّر الاسم في التبويب وفي 4 عناصر مع تراجع،
  Escape يلغي، التبديل ينقل القابلية للتبويب الآخر، وإنهاء التحرير يزيلها.
- **«اختر مصدرًا يدويًا» يبدأ من اختيار المصدر لا النوع** (علّة أبلغ عنها المستخدم بصورة): كان `openFillPlaceholderWizard` يفتح المعالج
  على «ماذا تريد أن تضيف؟» رغم أن نوع العنصر معروف من القالب. الآن `wizardKindOfWidgetType` يحوّل نوع العنصر إلى شكل المعالج
  (kpi→مؤشر، bar/funnel/treemap…→مقارنة، line/area/forecast→اتجاه، pie/donut/radial→توزيع، table/progress-table→جدول) ويبدأ من
  `loading`→اختيار الجدول مباشرة؛ نوع بلا شكل مقابل (مراحل، مصفوفة اتجاه…) يبقى على خطوة الاختيار. تحقق Playwright: عنصر bar يفتح
  «من أي مصدر بيانات؟» بخيارين و`kind=comparison` بلا خطوة نوع، وعنصر stages يفتح خطوة النوع.

## نافذة «إضافة عناصر» باختيار متعدد (2026-11-19) ✅

- **الطلب**: زر «+ إضافة عنصر» في شريط التحرير يفتح معرضًا بأسلوب معرض النماذج فيه العناصر الجاهزة ومكتبة المؤشرات والعناصر
  الخام، باختيار أكثر من عنصر وإضافتها معًا.
- **الخادم**: `POST /api/widgets/columns/batch {sources, lang, items[{ref?: TemplateRef, title, type, prompt}]}` (≤12) في
  `WidgetColumnsController`: لكل عنصر مواصفة `BuiltinDashboardWidgetSpec` — نموذج عنصر (`ref.kind=widget`) أو مؤشر من المكتبة
  (`ref.kind=kpi` بحقوله المعروضة) عبر `TemplatePromptService.ResolveAsync` نفسه الذي تستخدمه المحادثة (النص المحلول + مسودة الجدول/SQL
  للمؤشر)، أو حر بعنوانه ونوعه؛ العناوين تُجعل فريدة داخل الدفعة (البنّاء يفهرس بالعنوان)، ثم `StagedTemplateBuilder.BuildOneAsync` لكل
  عنصر بالتوازي بحد 3 (`SemaphoreSlim`). يعيد `items[{index, title, widget|null, error}]`. `DashboardSpec.AllowedWidgetTypes` صار internal.
- **الواجهة** (app.js، قسم «نافذة إضافة عناصر»): `#add-widget-modal` (index.html، يعيد استخدام `.dash-gallery-box` وقواعدها) بثلاثة
  أقسام في `#aw-cats`: عناصر خام (`WIZARD_KINDS`)، عناصر جاهزة (`TEMPLATES` من الكتالوج)، مكتبة المؤشرات (`KPI_LIB` بتصفية التصنيف
  ونوع القياس والبحث وعرض 60 فأكثر، مع احترام إيقاف المسؤول `KPI_ROW_OVERRIDES/KPI_CAT_OFF`). البطاقات `.aw-card` بتبديل الاختيار
  (`AW.sel`) وعلامة ✓، وشريط سفلي `#aw-picked` بشرائح المختار (✕ للإزالة) وزر «إضافة (n)». البحث مشترك بين الأقسام. عند الإضافة
  (`awAddSelected`): الجاهزة والمؤشرات تُضاف فورًا كحوامل `noData` «جارٍ البناء من بياناتك…» (تراجع واحد) ثم `batch` يستبدلها بالنتيجة أو
  يترك الحامل بالسبب الصادق؛ والخام تُفتح لها نوافذ المعالج بالتتابع (`AW.queue` + `awNextRaw` من `closeWizard`) على خطوة اختيار
  المصدر مباشرة بنوعها. زر «+ إضافة عنصر» القديم (`btn-add-widget`) يفتح النافذة الجديدة، والمعالج القديم ما زال يُستخدم للخام.
- تحقق Playwright (1600 و390): النافذة بأقسامها الثلاثة (5 / 2 / 3,839)، اختيار خام + جاهز + مؤشر من البحث «رضا» → 3 شرائح و«إضافة (3)»
  وعدّاد لكل قسم، الإزالة من الشريط، الإضافة تغلق النافذة وتظهر حاملان «جارٍ البناء» ثم `batch` بعنصرين (kpi+widget) يستبدل الأول
  بعنصر مبني ويترك الثاني بسبب الخطأ، ثم معالج المؤشر الخام يفتح على «من أي مصدر بيانات؟»؛ بلا أخطاء وبلا تمرير أفقي. 237/237.
  **البناء الحي بموديل على دفعة لم يُجرَّب هنا.**
- **تصنيفات المكتبة في الشريط الجانبي** (طلب المستخدم: كمعرض اللوحات): عند اختيار «مكتبة المؤشرات» تظهر تحتها قائمة فرعية `.aw-subs`
  («كل التصنيفات» + كل تصنيف بعدد مؤشراته الفعّالة من `awKpiCatCounts`، بأزرار `.aw-sub[data-kpi-cat]`) فيُختار التصنيف ثم المؤشر؛ القائمة
  المنسدلة القديمة في شريط الفلاتر أُزيلت وبقيت رقائق «نوع القياس». عدّاد بند المكتبة صار عدد المؤشرات الفعّالة لا كل الصفوف. وعلّة أُصلحت:
  شريط الفلاتر وزر «عرض المزيد» (بعدّاد سالب) كانا يظهران في تبويبي الخام والجاهزة لأن قواعد display أقوى من `.hidden`/`[hidden]`.
- **بطاقة «قيد البناء» بشعار جيم** (طلب المستخدم بصورة: الحامل القديم «جارٍ البناء…» بزر «اختر مصدرًا يدويًا» لم يوضح أن الموديل
  يعمل): `NoDataPlaceholderCard` لعنصر `building` يرسم `.widget.widget-building` (إطار متقطع أزرق) بـ`JEEM_LOADER` («جيم يبني هذا العنصر
  الآن…» + تلميح «يقرأ بياناتك ويكتب الاستعلام بالموديل ثم ينفّذه») بلا أزرار؛ وبعد رد `batch` أي حامل بلا نتيجة يخرج من حالة البناء
  بسبب «لم يُعد الخادم نتيجة» بدل البقاء معلّقًا. تحقق Playwright بتأخير 900ms على `batch`: البطاقة بالشعار الثلاثي الأعمدة وبلا زر يدوي
  أثناء الانتظار، ثم تتحول إلى `noData` بالسبب.
- **معاينة شكل العنصر عند التحويم** (طلب المستخدم: «أعرف شكل المؤشر وأنا أختاره بلا زر عرض»): نافذة منبثقة `#aw-peek` (تُنشأ مرة داخل
  `.dash-gallery-box`) تظهر بعد 220ms من التحويم أو التركيز بلوحة المفاتيح على أي بطاقة (`awBindPeek`)، وتختفي بالمغادرة/التمرير/الإغلاق.
  المحتوى `awPeekHtml`: مؤشر (من المكتبة أو الخام أو الجاهز) = بطاقة مؤشر بعنوانه ورقم توضيحي بحسب نوع القياس (`awSampleValue`: نسبة
  72.4٪، زمن 4.2 يوم، مالية 3.7M ر.س، درجة 8.6/10، عدد 1,284) وتغيّر وخط مصغّر؛ وغيره رسم SVG صغير بأرقام ثابتة (`awPeekSvg`: bar/line/
  pie/funnel/table) بألوان الهوية. شكل العنصر الجاهز يُستنتج من أيقونة الكتالوج وكلمات العنوان (`awReadyShape`: filter→قمع، share→دائري،
  chart/calendar→خط، table→جدول، kpi→مؤشر) لأن الكتالوج لا يحمل نوع الرسم. سطر «أرقام توضيحية — يُبنى من بياناتك بعد الإضافة» أسفلها.
  الموضع: جهة البداية من البطاقة إن اتسع، وإلا الجهة الأخرى، وإلا تحتها، داخل حدود النافذة. على شاشات اللمس (`(hover: none)`) زر 👁
  على البطاقة يفتح/يغلق المعاينة ولا يختار. تحقق Playwright (1400 + جوال 390 بلمس): المعاينة تظهر بالتحويم والتركيز وتختفي بالمغادرة،
  القمع 4 أشرطة والخط مساران والدائري 4 شرائح والجدول، كلها داخل النافذة، النقر يختار، وزر العين على اللمس يبدّل بلا اختيار؛ بلا تمرير أفقي.

## استيراد ملف إلى عرض موجود في منشئ العروض (2026-11-22) ✅

- **الطلب**: «أعدّل عرضًا موجودًا برفع عرض آخر». الاستيراد القديم (`POST /api/decks/import`) ينشئ عرضًا جديدًا دائمًا (رابط نشر جديد).
- **الخادم**: `POST /api/decks/{id}/import` (multipart `file` + `mode` + `apply = replace|append`) في `DecksController`: الاستخراج المشترك
  `ImportSpecAsync` (نفس `DeckImporter.Extract/ToSpec` وأوضاع `understand/refine/none`) ثم تُستبدل شرائح العرض أو تُلحق بعد الحالية مع
  الاحتفاظ بالعنوان/العنوان الفرعي/اللون/القالب/وضع القالب والمعرّف ورابط النشر؛ حد `DeckSpec.MaxSlides` (30) وإلا 400؛ `UpdateSpecAsync`
  و`SetDataStateAsync(null)` (الشرائح المستوردة بلا استعلامات). يعيد `{deck, spec, kind, pagesRead, apply, slidesBefore, slidesAdded, warnings,
  published}`. الرابط المنشور لا يتغير إلا بـ«تحديث النشر».
- **الواجهة**: زر «📥 استيراد إلى هذا العرض» في شريط أدوات العرض المفتوح (معطَّل في حالة البداية كباقي الأزرار) يفتح نافذة الاستيراد نفسها
  (`openDeckImportModal(into)`، `dkiInto`) بعنوان «استيراد إلى هذا العرض» وبلا حقل العنوان ومع قائمة `#dki-apply` (استبدال/إلحاق) وتنبيه بأن
  الرابط يحتاج «تحديث النشر». بعد الاستيراد تبقى الرسائل ورابط النشر، والمؤشر ينتقل لأول شريحة ملحقة، ورسالة في المحادثة بالعدد قبل/بعد
  وتذكير بتحديث النشر إن كان منشورًا. تحقق Playwright (1600 و390): الزر معطَّل قبل فتح عرض، النافذة بالوضع الصحيح، إلحاق ملف pptx →
  `apply=append` و5 شرائح والمؤشر على 3 والرسالة، استبدال بملف pdf → شريحتان، ومعرض «عرض جديد» يبقي الاستيراد القديم بحقل العنوان؛
  بلا تمرير أفقي. 237/237. **القراءة الحية لملف حقيقي على عرض موجود لم تُجرَّب هنا.**

## استيراد ملف إلى تصميم موجود في تصميم حر (2026-11-22) ✅

- **الطلب** («نفذ الميزة دي في تصميم حر أيضًا»): بطاقة «رفع ملف كما هو» في المعرض تنشئ تصميمًا جديدًا دائمًا؛ الآن يمكن استبدال صفحة
  تصميم مفتوح بملف مرفوع مع بقاء معرّفه ورابطه.
- **الخادم**: قراءة الملف صارت مشتركة في `FreeformController.ReadPageFileAsync` (HTML حرفيًا بترميزه، أو .pptx عبر `PptxPageBuilder.Build`
  إلى صفحة شرائح بلا موديل؛ حدود الحجم والصيغة ورسائل الخطأ نفسها) يستخدمها `POST import-page` (تصميم جديد) و**`POST /api/freeform/{id}/import-page`**
  الجديد: `AddVersionAsync` بملاحظة «استيراد الملف «X» كما هو» (العنوان والرسائل والمصادر و`PresentationId` كما هي؛ الإصدارات السابقة تُستعاد
  من القائمة)، وملف PowerPoint يحوّل النوع إلى `slides` (`FreeformStore.SetKindAsync` الجديدة)؛ رسالتان في المحادثة، والرد يذكّر بأن الرابط
  المنشور يعرض النسخة السابقة حتى «تحديث النشر». يعيد `{design, html, version, versions, messages, slides, notes, kindChanged, published}`.
- **الواجهة**: زر «📥 استيراد إلى هذا التصميم» في شريط أدوات التصميم (معطَّل في حالة البداية كباقي الأزرار) يفتح نافذة `ff-page-modal` نفسها
  في وضع «into» (`openFfPageModal(into)`، `ffpInto`): عنوان «استيراد ملف إلى هذا التصميم»، ملاحظة `#ffp-into-note` بدل `#ffp-new-note`، حقل
  العنوان `#ffp-title-wrap` مخفي، زر «استيراد كما هو». بعد الاستيراد تُحدَّث `FF.design/FF.html/FF.versions/FF.messages` من الرد ويُعاد الرسم
  (الزر يبقى «تحديث النشر» وزر الرابط ظاهرًا). تحقق Playwright (1600 و390): الزر معطَّل قبل الفتح، النافذة بالوضع الصحيح بلا حقل عنوان، خطأ
  بلا ملف، HTML → الإصدار 3 والمعاينة بالمحتوى الجديد والعنوان والرابط باقيان والرسالة تذكّر بالنشر، PowerPoint → النوع شرائح وزر ملء الشاشة
  والإصدار 4، والمعرض يبقي الرفع كتصميم جديد بحقل العنوان؛ بلا أخطاء وبلا تمرير أفقي. 237/237. **القراءة الحية لملف حقيقي لم تُجرَّب هنا.**

## نماذج صفحات جاهزة في تصميم حر: «الأزرق المؤسسي» (2026-11-22) ✅

- **الطلب** (المستخدم بخمس صور لقالب PowerPoint: أبرز الخلاصات، خارطة الطريق الاستراتيجية، نموذج التشغيل، محرّكات نمو الأعمال، نظرة على
  الأداء): إضافته نموذجًا داخل نوع «شرائح» في تصميم حر ليُستخدم ويُعدَّل. لا ملف pptx متاح، فأُعيد بناء التصميم **صفحة HTML كاملة** بالعربية
  وRTL (مرآة التخطيط الأصلي: النص في جهة البداية والصور في جهة النهاية).
- **نوع جديد من النماذج — نموذج صفحة جاهزة**: `FreeformTemplate.Page` (مسار ملف تحت wwwroot؛ `page` في JSON) بخلاف النماذج البنيوية.
  `wwwroot/templates/freeform/corporate-blue.html`: خمس `section.slide` بإطار ثابت 1280×720 يُصغَّر ليلائم الحاوية (`flex:none` ضروري وإلا
  يتقلص الإطار في المعاينة الضيقة ويُقص)، خط Tajawal من Google Fonts، ألوان `--navy/--blue`، كتل زرقاء مائلة بـ`clip-path`، أماكن صور
  `.photo-ph` بنمط هندسي ونص «صورة — استبدلها بصورتك»، رسم أعمدة مجمّعة SVG في الشريحة الخامسة من كتلة `<script type="application/json"
  id="chart-data">` (الفئة الأولى في اليمين)، تنقّل أسهم/مسافة/لمس/أزرار وشريط تقدّم، `window.goToSlide`، حدث `jeem:slide`، تضمين
  `/js/jeem-slides.js` وحجز `--jeem-strip-h`، وطباعة شريحة لكل صفحة. البند في الكتالوج `sl-corporate-blue` (تصنيف mgmt) بـ`Brief` يلزم الموديل
  عند التعديل بالحفاظ على البنية والأنماط وتغيير النصوص/الأرقام فقط، وبتعديل أرقام الرسم في `chart-data` (من `query_data` عند طلب بيانات).
- **الخادم** (`FreeformController` + `IWebHostEnvironment`): `GET /api/freeform/templates/{key}/page` يعيد ملف الصفحة (لمعاينة المعرض؛
  يرفض `..`)، و`POST /api/freeform/templates/{key}/use {title?, sources?}` ينشئ تصميمًا **فورًا بلا موديل** من الملف بنوع النموذج ومفتاحه
  (`templateKey`) ورسالتين إرشاديتين ويعيده بشكل `import-page`؛ ثم التعديل نصيًا من «✏️ تعديل النص» أو بالمحادثة (الموديل يتلقى HTML
  الصفحة كاملًا مع الموجز).
- **الواجهة**: بطاقة النموذج في المعرض تعرض **معاينة حيّة** للشريحة الأولى (`.ff-live-card` بإطار صامت) بدل الرسم التخطيطي وشارة «جاهز»؛
  المعاينة تعرض الصفحة نفسها وزر «معاينة الشرائح كاملة» يفتحها بالتنقّل وشريط المصغّرات؛ كل أزرار «استخدم هذا النموذج» تمر من
  `ffUseTemplate(t)`: نموذج صفحة → `use` ثم `ffOpen` (شريحة المرفق تُستعاد من `templateKey`)، وغيره → الإرفاق في المحادثة كما كان.
  الصفحة تُجلب مرة وتُخزَّن (`ffPageCache`).
- اختبار `PageTemplates_PointToExistingFiles_WithSlidesAndNavigation` (الملف موجود، عدد الشرائح = الأقسام، التنقّل، الشريط، الموجز) 238/238.
  تحقق Playwright بالواجهة الحقيقية (1400 و390): البطاقة بالمعاينة الحيّة والشارة، المعاينة بالصفحة، المعاينة الكاملة بخمس شرائح وشريط
  المصغّرات، «استخدم» يستدعي `use` ويفتح التصميم بنوع شرائح وشريحة النموذج وزر ملء الشاشة والرسالة والشرائح الخمس في المعاينة؛ ولقطات
  الشرائح الخمس على 1280×760 مطابقة للتصميم المطلوب. **التعديل الحي بالموديل على الصفحة لم يُجرَّب هنا.** لإضافة نموذج جاهز آخر: ملف تحت
  `wwwroot/templates/freeform/` + بند بـ`Page` في `FreeformTemplates.All`.

## لغة النموذج في معرض تصميم حر: العربية/English لكل الأنواع (2026-11-22) ✅

- **الطلب** (بصورة): أزرار «العربية | English» فوق «استخدم هذا النموذج» في معاينة أي نموذج، تبدأ بلغة المنصة، فيستعرض المستخدم النموذج
  باللغة الأخرى ويستخدمه بها — في كل أنواع تصميم حر.
- **الترجمة** `Freeform/FreeformTemplateI18n.cs`: جدول ثابت (المفتاح → الاسم والوصف وعناوين الأقسام بالترتيب بالإنجليزية) للنماذج الثابتة
  الـ29 + «الأزرق المؤسسي». `FreeformTemplate` يعرض `nameEn/descriptionEn` (محسوبة من الجدول)، و`sections[].titleEn` (تُحقن في `All` عبر
  `WithEnglish`)، و`hasEn` (ترجمة كاملة) و`pageEn`. نماذج كتالوج اللوحات والمرفوعة بلا ترجمة (`hasEn=false`): المعاينة تبقى عربية داخل
  صفحة إنجليزية مع ملاحظة «المعاينة بالعربية، وتُبنى الصفحة بالإنجليزية»، لكن اللغة تصل للبناء.
- **الخادم**: `GET templates/{key}/page?lang=en` يعيد `PageEn` إن وُجد (`corporate-blue.en.html`: مرآة LTR للصفحة العربية بنصوص إنجليزية
  مولَّدة بسكربت `make_en_page.py` في scratchpad: تبديل right/left والاختصارات الرباعية ومرآة `clip-path` وزوايا التدرّج واتجاه الرسم ولوحة
  المفاتيح/اللمس)؛ `POST templates/{key}/use {lang}` ينشئ التصميم من ملف اللغة؛ `POST generate {lang}` للتصميم الجديد →
  `FreeformBuilder.GenerateAsync(..., lang)` → `LanguageOf(requested, currentHtml)` (الصريحة، وإلا من وسم `<html lang="en"/dir="ltr">`
  للتصميم القائم، وإلا العربية) → كتلة «# لغة الصفحة: الإنجليزية» في النظام (كل النصوص و`<html lang="en" dir="ltr">`، و`reply` يبقى
  بالعربية) و`BriefFor(t, lang)` يضيف الأسماء الإنجليزية للأقسام.
- **الواجهة** (app.js): `ffGalLang` (null = لغة المنصة `state.lang`) + `ffGalLangNow/ffTplName/ffTplDesc/ffTplSection`؛ `ffLangToggleHtml`
  (رقاقتان `.ff-lang [data-lang]`) في `pv-actions` يعيد رسم المعاينة بالاسم والأقسام والصفحة الحيّة باللغة المختارة؛ `ffTemplatePageHtml(t, lang)`
  بذاكرة لكل لغة؛ `JEEM_FF_DEMO.build(t, lang)` (الصفحة التوضيحية صارت ثنائية اللغة: جدول `I18N` للنصوص والأسماء والأشهر والأشخاص، والكشف عن
  نوع المحتوى يبقى بالعنوان العربي بينما يُعرض `titleEn`)؛ «استخدم» يرسل `lang` لنموذج الصفحة ويحفظ `FF.lang` للبنيوي فتظهر «· English»
  في شريحة المرفق وأول رسالة ويصل `lang` مع `generate`؛ فتح تصميم محفوظ يستنتج `FF.lang` من وسم صفحته. «جديد» يعيد الضبط.
- **علّة أُصلحت في `jeem-slides.js`**: المصغّرات كانت فارغة في صفحة LTR لأن المرساة `inset-inline-start` داخل شريط `direction:rtl` مع أصل
  تحويل `top left` تدفع المحتوى خارج الإطار؛ الآن مرساة فيزيائية `left:0` + `transform-origin:top left` دائمًا، ونص زر الإخفاء إنجليزي في
  صفحات LTR.
- اختبارات: `StaticTemplates_AllHaveEnglishNamesAndSections` (ترجمة كاملة لكل نموذج ثابت، الموجز، `LanguageOf`، كتلة اللغة في النظام) +
  فحص ملف `PageEn` (lang/dir وعدد الشرائح) 239/239. Playwright (منصة عربية 1400، منصة إنجليزية 1400، جوال 390): الزر يبدأ بلغة المنصة،
  English يعرض الاسم والأقسام والصفحة التوضيحية بالإنجليزية (`lang="en" dir="ltr"`، «Key Results»، «Next →») والمعاينة الكاملة كذلك،
  الاستخدام يُظهر «· English» في الشريحة و`generate` يحمل `lang:'en'`؛ نموذج الصفحة يجلب `?lang=en` ويرسل `lang` مع `use` ويفتح الصفحة
  الإنجليزية؛ نموذج بلا ترجمة يعرض الملاحظة؛ بلا أخطاء وبلا تمرير أفقي. **البناء الحي بالإنجليزية بموديل لم يُجرَّب هنا.**

## نماذج الشرائح الجاهزة كمجلدات + المحمِّل التلقائي (2026-11-23) ✅

- **التسليم** (العقد في `docs/freeform-template-spec.md`): ثريد مستقلة تحوّل صور شرائح PowerPoint إلى نماذج وتدفعها على فرع
  `templates/batch-1` في `wwwroot/templates/freeform/<key>/` (`template.json` + `ar.html` + `en.html` + `assets/` بالصور الفوتوغرافية
  الأصلية، بمسار مطلق `/templates/freeform/<key>/assets/…`). الدفعة الأولى 56 نموذجًا (مع «الأزرق المؤسسي» = 57) دُمجت fast-forward.
- **المحمِّل** `Freeform/FreeformFolderTemplates.cs`: `Load(webRoot)` يقرأ كل مجلد فيه `template.json` (المجلد بلا ملف يُتجاهل)، يتحقق
  (المفتاح = اسم المجلد وبصيغة `[a-z0-9-]`، النوع والتصنيف من المفردات الثابتة، `name`، أقسام بعناوين، `ar.html` موجود، وللشرائح عدد
  `<section class="slide">` = الأقسام) ويبني `FreeformTemplate` بـ`Page`/`PageEn` و`NameEn`/`DescriptionEn`/`TitleEn` من الملف و`Brief`
  الافتراضي `DefaultBrief` إن غاب؛ المخالف في `Rejected` بسببه. Program.cs بعد `builder.Build()` يستدعيه ويسجّل
  `FreeformTemplates.RegisterFolderTemplates` ويكتب عدد المقبول والمرفوض وسبب كل مرفوض في السجل.
- **الكتالوج**: `FreeformTemplates.Builtin` (المكتوبة في الكود) و`All` صارت خاصية = الثابتة ثم المجلدات (المفتاح المكرر مع ثابت يُتجاهل).
  `NameEn`/`DescriptionEn` صارتا حقلين يُملآن في `WithEnglish` من `FreeformTemplateI18n` للثابتة ومن `template.json` للمجلدات. لا تغيير في
  الـ API: `templates`/`templates/{key}/page?lang=`/`templates/{key}/use` تعمل على نماذج المجلدات كما على «الأزرق المؤسسي».
- **الواجهة**: معاينات بطاقات النماذج الجاهزة في المعرض صارت كسولة (`IntersectionObserver` بهامش 300px في `renderFfGalGrid`: عند الفتح
  6 إطارات على 1400px و1 على 390px بدل 57 دفعة واحدة بمئات الصور)، والمصغّرات الصامتة تخفي شريط `#jeem-strip` (`FF_THUMB_QUIET`).
- **علّتان في `jeem-slides.js` أُصلحتا** (ظهرتا مع الدفعة وكانتا في «الأزرق المؤسسي» أيضًا): (1) الشريط كان `direction:rtl` دائمًا فيبدأ
  من اليمين في الصفحات الإنجليزية — صار يتبع `dir` الصفحة؛ (2) نسخة المصغّرة كانت تُفرض `display:block` فيضيع توسيط الإطار الثابت
  (flex) ويظهر المحتوى منزاحًا مصغّرًا في الركن — صار `slideDisplay()` يأخذ عرض الشريحة الظاهرة.
- **تحقق**: فحص ثابت (scratchpad `check_batch.py`) و224 تحميل صفحة في Playwright (56 × عربي/إنجليزي × 1280/390): صفر أخطاء JS،
  صفر صور مكسورة، التنقّل والشريط، بلا تمرير أفقي. الواجهة الحقيقية بخادم وهمي: 57 بطاقة و9 تصنيفات بأعدادها، البحث، المعاينة
  بالعربية ثم English بالصفحة الإنجليزية، المعاينة الكاملة 14 شريحة و14 صورة بلا كسر، «استخدم» يرسل `lang:'en'` ويفتح المحرر بالصور.
  اختبارات `FreeformFolderTemplateTests` (المجلد الحقيقي كله مقبول وثنائي اللغة، التسجيل والأولوية، ورفض 5 حالات مخالفة) 241/241.
- **ملاحظة مفتوحة للثريد الأخرى**: `sl-business-case-study/en.html` فيه 30 وصف صورة (`alt`) بالعربية.
- **لم يُجرَّب هنا**: الإقلاع الحقيقي على SQL Server (يلزم ظهور «Freeform folder templates: 56 loaded, 0 rejected» في السجل)، والتعديل
  بالموديل على هذه الصفحات (حجمها حتى 95KB، داخل حد 180K حرف للتعديل).

## إخفاء شريط المحادثة في تصميم حر (2026-11-23) ✅

- **الطلب**: خيار لإخفاء المحادثة لمساحة عمل أوسع، ثم بصورة: «حط إخفاء المحادثة بدل زر التصاميم» في رأس المحادثة.
- **الزران**: «إخفاء المحادثة» (`#ff-chat-hide`، أيقونة `sidebar` + نص) في رأس `#ff-rail` بجوار «جديد» **مكان قائمة «التصاميم»**
  (`#ff-list-dropdown`/`#ff-list-btn`/`#ff-list-panel` ومعالجاها وقواعد CSS الخاصة بها **أُزيلت بطلب المستخدم**؛ التصاميم السابقة متاحة من
  «تصاميمك السابقة» في معرض البداية عبر «جديد»)؛ و«إظهار المحادثة» (`#ff-chat-toggle`، `aria-label`) آخر عنصر في رأس `#ff-pane` خارج
  مجموعتَي الأزرار، **يظهر فقط والمحادثة مخفية** (`.hidden`)، وأيقونة فقط على ≤520px.
- `ffSetChatHidden(hidden, persist)` يضع صنف `ff-chat-hidden` على `#screen-freeform` (`#ff-rail { display:none }`)، يبدّل زر الإظهار، ينقل
  التركيز إليه عند الإخفاء وإلى صندوق الكتابة عند الإظهار، ويحفظ الاختيار في localStorage `ffChatHidden` فيُستعاد عند الإقلاع. `ffAsk`
  يُظهر المحادثة تلقائيًا (بلا حفظ) حتى يُرى الرد لأي طلب للموديل من شريط الأدوات.
- تحقق Playwright (1400 و390): لا زر «التصاميم»، الإخفاء من رأس المحادثة يوسّع مساحة العمل 720→1120px (والجوال 410→683px ارتفاعًا) ويُظهر
  زر الإظهار ويركّزه، الاختيار يصمد بعد إعادة التحميل وفتح تصميم، طلب بالموديل يُظهر المحادثة برسالته، الإظهار يعيد الزر إلى الرأس ويركّز
  صندوق الكتابة، بلا أخطاء JS وبلا تمرير أفقي.

## مشاركة تصميم حر داخل المنصة (2026-11-23) ✅ — المرحلة 1 من «الصلاحيات»

- **الطلب**: مشاركة التصميم مع مستخدمين محددين أو المشروع أو المنظمة، و«مشترك معي» تعرض فقط ما يحق للمستخدم رؤيته. (المرحلة 2
  «صلاحيات الشاشات» أُنجزت لاحقًا — القسم التالي.)
- **النموذج**: عمودان على `FreeformDesigns`: `ShareScope` (`private|project|org`) و`ShareScopeRole` (`view|edit`)، وجدول
  `dbo.FreeformShares(DesignId, UserId, Role, CreatedAt)`. **التصاميم القائمة** تأخذ بقيم الأعمدة الافتراضية `project`/`edit` (سلوكها السابق:
  كل المشروع يراها ويعدّلها)، **والجديدة** `private`/`view` (`CreateAsync`). الحذف يحذف المشاركات.
- **القاعدة** `Freeform/FreeformAccess.Resolve` (نقية، مختبَرة): منظمة أخرى ← لا وصول أبدًا (تصميم قديم بلا منظمة يُعامل بمشروعه)؛ صاحبه أو
  المسؤول ← `owner`؛ وإلا الأعلى بين دور المشاركة بالاسم، ودور الوصول العام إن كان `org` أو `project` ومشروع المستخدم الحالي هو مشروع التصميم؛
  وإلا null. «المشروع» = المشروع الحالي للمستخدم (`ResolveCurrentProjectIdAsync`) كباقي المنصة.
- **الخادم** (`FreeformController`): `LoadAsync(id, user, selection, need)` بدل `GetAsync(id, projectId)` في كل نقطة: غير المرئي 404 (لا يُكشف
  وجوده)، والمرئي بدور أقل 403 برسالة. **مشاهدة**: الفتح والإصدارات، و«تحويل إلى» (ينشئ نسخة ملك المستخدم في مشروعه). **تعديل**: generate على
  تصميم، refresh، PUT، restore، import-page into، publish. **مالك**: الحذف والمشاركة. عمليات البيانات تجري في مشروع التصميم
  (`InDesignProject`) بصلاحيات المستخدم نفسه على الملفات (قيد صاحب الملف كما هو). الهوية من مشروع التصميم. البصمة لا تُحسب للمشاهد.
  `GET /api/freeform` صار `ListVisibleAsync` (كل ما يحق له في المنظمة؛ للمسؤول كل تصاميم المنظمة) ويعيد لكل تصميم `ownerName`، `access`،
  `shareScope`، `shareScopeRole`، `shareCount`. `GET {id}` يعيد `access`/`ownerName`/`shareCount`. جديد: `GET/PUT {id}/sharing` (الإعدادات؛
  التغيير للمالك فقط، مستخدمون نشطون من المنظمة نفسها ≤100، صاحبه يُتجاهل) و`GET share-candidates?q=` (مستخدمو المنظمة النشطون عدا نفسه، ≤50).
- **الواجهة** (app.js، قسم «مشاركة تصميم حر داخل المنصة»): زر «👥 مشاركة» (`#ff-share`، للمالك فقط) يفتح `ff-share-modal`: بحث عن أشخاص من المنظمة
  (النتائج تُفتح بالكتابة أو النقر لا بالتركيز البرمجي، وتُغلق بالنقر خارجها)، قائمتهم بدور عرض/تعديل وإزالة، والوصول العام (خاص/المشروع/المنظمة)
  بدوره (معطَّل مع «خاص»)؛ Escape/الخلفية تغلق. `FF.access` من الخادم؛ `ffApplyAccess` للمشاهد: تعطيل تعديل النص/الكود/الاستيراد/التحديث/النشر/
  الاستعادة والعنوان وصندوق الكتابة بنص يوضّح السبب (صنف `ff-readonly`)، و`ffAsk` يرفض برسالة. سطر الوصف يذكر «مشترك معك من X (عرض فقط)» أو
  «مشترك مع المشروع ومع شخص واحد». بطاقات المعرض: «👥 من سارة · عرض فقط» لتصاميم الآخرين و«👥 مشترك مع …» لتصاميمي. التبويبات كما هي (تصاميمي =
  أنشأتها، مشترك معي = غيرها مما يحق لي).
- **ملاحظة**: «مشاركة» داخل المنصة تختلف عن «نشر» (رابط عام لأي شخص) — مذكور في النافذة.
- تحقق: `FreeformAccessTests` 245/245؛ Playwright (1400 و390) بخادم وهمي: التبويبات بالشارات، المالك يضيف شخصًا بالبحث بدور تعديل ويضبط المشروع/تعديل
  فيُرسل PUT الصحيح ويتحدّث الوصف والرسالة، إعادة الفتح تعرض الشخص، Escape يغلق، المشاهد معطَّل بلا زر مشاركة ومحاولة الطلب ترفض، المحرّر بالمنظمة
  يعدّل بلا زر مشاركة، النافذة داخل الشاشة، بلا أخطاء وبلا تمرير أفقي. **لم يُجرَّب هنا على SQL Server** (ترحيل الأعمدة والاستعلام بـ`IN @ids`).

## صلاحيات الشاشات لكل مستخدم (2026-11-23) ✅ — المرحلة 2 من «الصلاحيات»

- **الطلب**: إعطاء شخص صلاحية يدخل بها فيجد «تصميم حر» وبياناته فقط؛ وبقرار المستخدم (الاختيار الأول) تبقى معه شاشة «الملفات» ليرفع بياناته،
  وهي تعرض أصلًا ملفاته فقط (`RepositoryController.Files`: صاحبه أو ممنوح بالاسم، وملف قديم بلا صاحب مسجَّل يبقى مفتوحًا).
- **النموذج**: عمود `AppUsers.AllowedScreensJson` (null = كل الشاشات؛ يُضاف بحلقة الترحيل نفسها) و`UserInfo/UserRequest.allowedScreens`.
  المسؤول يُحفظ له null دائمًا ويُعاد null. قائمة فارغة لمستخدم عادي تُرفض 400 («اختر شاشة واحدة على الأقل»).
- **`Users/ScreenAccess.cs`** (ساكن، مختبَر): `Screens` (13 شاشة قابلة للتقييد: chat, published, analyst, decks, freeform, sources, repo, users,
  history, active, sharelinks, presentations, projects)، `FreeformOnly = [freeform, repo]`، و**خريطة بادئة ← الشاشات التي تحتاجها**: البادئة
  تُرفض فقط إن لم تحتجها أي شاشة مسموحة، لأن تصميم حر يستخدم واجهات اللوحات (`/api/chat|history|share|widgets|interactive|inquiry|export`
  لـ«لوحات المتابعة»)، و`/api/templates`، و`/api/sources|repository|semantics`، و`/api/presentations` (جسر البيانات والنشر)، و`/api/decks/brand`.
  فعليًا «تصميم حر فقط» يُرفض له: `/api/analyst`، `/api/decks` (عدا brand)، `/api/published-dashboards`، `/api/tokens`. البادئة غير المذكورة
  مسموحة (الدخول، المشاريع، …)، وواجهات المسؤول تحميها صلاحية الدور أصلًا. **أي واجهة برمجية جديدة لشاشة تُضاف إلى الخريطة.**
- **الفرض في الخادم**: وسيط في Program.cs بعد `UseAuthentication`: لمسار مقيَّد فقط (`IsGated`) يُقرأ المستخدم ويُعاد 403 برسالة إن لم يُسمح.
- **الواجهة**: `screenAllowed`/`firstAllowedScreen`/`applyScreenAccess` (قسم «صلاحيات الشاشات» قبل `showScreen`): بنود `[data-screen]` غير المسموحة
  تُخفى (`.screen-denied`، في القائمة الجانبية وأيقونات الشريط العلوي)، ومجموعة القائمة التي فرغت تُخفى برأسها («المنظمة»)؛ `showScreen` يحوّل
  أي شاشة غير مسموحة (ومنها `data-goto-screen`) إلى أول مسموحة؛ `startApp` يبدأ المستخدم المقيَّد من أول شاشة مسموحة بلا الجولة التعريفية.
  نموذج المستخدم (الإدارة ← المستخدمون): كتلة «الوصول لكل الشاشات» + قائمة الشاشات + زر «✎ تصميم حر فقط (مع الملفات)» الذي يضبط الشاشتين
  **ويوقف «الوصول لكل الأنظمة»** (فلا يرى إلا ملفاته وما شورك معه؛ يمكن إعادة نظام يدويًا)؛ الكتلة مخفية لدور المسؤول؛ جدول المستخدمين يعرض
  ملخص الشاشات تحت الأنظمة. المعرض صار يقبل ردًا غير مصفوفة من `/api/freeform` بلا كسر.
- تحقق: `ScreenAccessTests` 247/247؛ Playwright (1400 و390) بخادم وهمي: المستخدم المقيَّد يبدأ في تصميم حر ويرى «تصميم حر» و«الملفات» فقط بلا
  رأس «المنظمة» ولا أيقونات الشريط العلوي، `showScreen('chat')` يبقيه في تصميم حر و«الملفات» تعمل؛ مستخدم بلا تقييد والمسؤول يريان كل شيء؛
  النموذج: الزر الجاهز يحدد الشاشتين ويوقف الأنظمة ويُرسل `allowedScreens:[freeform,repo], allowAllSystems:false`، «كل الشاشات» يُرسل null،
  دور المسؤول يخفي الكتلة؛ بلا أخطاء وبلا تمرير أفقي. اختبارا المشاركة وإخفاء المحادثة بلا تراجع. **الوسيط على خادم حقيقي بـSQL Server لم يُجرَّب
  هنا** (الخريطة مختبَرة بالوحدة).
- **علّة أُصلحت (2026-11-26)**: الوسيط كان يرفض (403) واجهات الرابط المنشور العامة (`/api/presentations/by/…`، `/api/share/by/…`) لحساب
  «اطلاع فقط» **وهو مسجَّل دخوله**، فيرى «الرابط غير موجود أو تم حذفه» في كل صفحة منشورة يفتحها من «للاطلاع» — بينما يصلها الزائر المجهول.
  الآن `ScreenAccess.AppliesTo(path, isPublic)`: نقطة النهاية الموسومة `[AllowAnonymous]` (`ctx.GetEndpoint()`) لا تخضع للوسيط، والخاصة ما زالت 403.
  تحقق حي على SQL Server بالمقارنة: قبل الإصلاح 403 للحساب على `/p` (meta/content) و`/d`، وبعده 200، و`/api/decks` وقائمة العروض 403 كما هي.
- **شاشة البداية للمستخدم المقيَّد** (2026-12-16، بلاغ المستخدم: «التصاميم المنشورة» تُفتح وحدها عند الدخول): `firstAllowedScreen` كانت تأخذ أول
  مسموح بترتيب `RESTRICTABLE_SCREENS` وأوله `viewing`، فكل من مُنح «التصاميم المنشورة» مع غيرها يبدأ منها. الآن `START_SCREEN_ORDER`: التصاميم ←
  التصاميم المنشورة ← المصادر ← البيانات ← الباقي (حساب «اطلاع فقط» ما زال يبدأ منها). انتبه للتشابه في قائمة «صلاحية الشاشات» بين «اللوحات المنشورة»
  (`published`) و«التصاميم المنشورة» (`viewing`). تحقق Playwright: مستخدم بالتصاميم+المنشورة يبدأ بالتصاميم، و«اطلاع فقط» بالمنشورة (1400 و390).
- **`/api/freeform` صارت مقيَّدة بشاشة `freeform`** (2026-11-26، بطلب المستخدم؛ كانت خارج خريطة البادئات فيصلها أي حساب مقيَّد، كـ«اطلاع فقط»).
  كل نداءاتها من شاشة تصميم حر (دوال `ff*`، ومنها «لوحات المتابعة» داخلها والنافذة المستقلة عبر `jeem-page.js`)؛ الأصول `assets/{id}` موسومة
  `[AllowAnonymous]` فلا تخضع. تحقق حي: «اطلاع فقط» 403 على القائمة والنماذج، «تصميم حر فقط» والمسؤول 200 وشاشتهما بلا أي 403 ولا أخطاء JS، والأصل يرد 404 لا 403.

## ضبط تصميم معرض تصميم حر وشاشة الملفات (2026-11-23) ✅

- **عرض كقائمة كان يُخفي التصاميم**: `.ff-cards.list` كانت `overflow:hidden`، والعنصر ذو overflow غير المرئي يفقد حده الأدنى في شبكة
  `#ff-start` فتنضغط الصفوف إلى 25px (1px على الجوال). صارت `overflow: clip` (القص نفسه للزوايا بلا هذا الأثر).
- **رقائق أنواع التصميم بدل قائمة التصفية** (طلب المستخدم: «تظهر زي الكل وتصاميمي والمنشورة، جذابة وسهلة»): أُزيل `#ff-filter-dropdown`
  ومعالجاه، وصار `#ff-kind-chips` صفًا كاملًا في رأس «تصاميمك السابقة»: «كل الأنواع» ثم كل نوع له تصاميم في التبويب الحالي (والمختار يبقى ولو
  صار صفرًا) بأيقونة النوع بلونه وعدد تصاميمه، `aria-pressed`، والمختار بلون النوع الداكن؛ يُمرَّر أفقيًا داخله على الجوال.
  `ffGalBase()` (التبويب + البحث) أساس العدّادات، و`ffGalFiltered()` = الأساس + النوع، و`ffRenderKindChips()` تُستدعى من `ffRenderGallery`.
- **بطاقة «مالك المنصّة» أُزيلت** من القائمة الجانبية بطلب المستخدم (`#platform-badge` وسطر إظهارها وقواعدها)؛ قائمة مالك المنصّة
  (`#platform-menu`) باقية كما هي.
- **زر «🔗 ربط ملف برابط»** في «الملفات» كان بلا حشوة ومسطّرًا لأن قاعدة `.link-btn` العامة في app.css (روابط نصية) تأتي بعده؛
  `.upload-btn.link-btn` صارت تحدد الحشوة وتلغي الخط مع حالة تحويم.
- تحقق Playwright (1400 و390): ارتفاع بطاقات القائمة 56px بعد أن كان 25/1، البطاقة غير موجودة، الرقائق بأعدادها (7/2/2/1/1/1)، «شرائح» تعرض 2
  و«تصاميمي» تعيد الحساب (4) مع بقاء النوع، بلا أخطاء JS وبلا تمرير أفقي.


## قائمة «إعداداتي» بجوار اسم المستخدم (2026-11-23) ✅

- بطلب المستخدم: «قراءة تلقائية» و«دليل الاستخدام» و«الوضع الليلي» و«اللغة» خرجت من ذيل القائمة الجانبية إلى قائمة `#user-settings-panel`
  تُفتح من زر الترس `#user-settings-btn` في بطاقة المستخدم (بجوار الخروج). المعرّفات كما هي (`auto-read-toggle`/`tour-btn`/`theme-toggle`/
  `lang-toggle`) فمعالجاتها لم تتغير؛ صفّا المظهر واللغة قابلان للنقر كاملين (`data-us-for`). `usSetOpen(open)`: تُفتح فوق البطاقة بعرض الذيل،
  وفي القائمة المطوية تُثبَّت `fixed` بجوار الشريط الجانبي لأنه يقص ما يخرج عنه؛ Escape والنقر خارجها يغلقانها، ودليل الاستخدام يغلقها قبل البدء.
  القواعد في ذيل jeem.css بمحدِّد `#user-settings-panel` لتغلب قواعد المعرّفات القديمة في app.css.
- تحقق Playwright (1400، مطوية، 390 بالدرج): العناصر مخفية قبل الفتح، الأربعة تظهر، نقر صف المظهر يبدّله والقائمة باقية، Escape والنقر خارجها
  يغلقان، المطوية بجوار الشريط داخل الشاشة، بلا أخطاء وبلا تمرير أفقي.

## الوضع الليلي الحقيقي (2026-11-24) ✅

- كان `data-theme="dark"` هو الافتراضي لكنه لا يغيّر شيئًا في الهوية الجديدة (رموز `.jeem-scope` فاتحة دائمًا). الآن:
  الافتراضي **فاتح** (سكربت الرأس في index.html: `dark` فقط إن حُفظ صراحة في `chatToDashboardTheme`)، و`:root[data-theme="dark"]
  .jeem-scope` في ذيل tokens.css يعيد تعريف كل رموز الهوية (الأسطح والنصوص والحدود، ألوان الهوية والحالات مفتّحة للتباين، ألوان الرسوم،
  الظلال) + `color-scheme: dark`. الرسوم (`jeem-viz.js` → `tokenTheme`) تتبع الرموز تلقائيًا، و`applyTheme` يعيد رسم اللوحة.
- `background: #fff` في jeem.css/app.css (42 موضعًا) صار `var(--surface)` (مطابق في الفاتح). والألوان الفاتحة المكتوبة مباشرة لها كتلة تصحيح
  في ذيل jeem.css مقيّدة بـ`:root[data-theme="dark"]`: الشريط العلوي، رؤوس المحادثة ومساحة العمل (`#F3F5F7`)، زر «ربط ملف برابط»، ألوان أنواع
  تصميم حر (`--kh` لكل نوع مخلوطًا بالسطح بـ`color-mix` بدل الباستيل)، ورقاقة «كل الأنواع». الشعار: `img/logo-lockup-dark.svg` (كلمة «جيم»
  فاتحة) عبر `content: url()`. **أي لون فاتح مكتوب مباشرة يُضاف تصحيحه في الكتلة نفسها.**
- زر «الوضع الليلي» في «إعداداتي» صار مفتاحًا بنص «مفعّل/معطّل» و`aria-pressed` (`syncThemeToggle`).
- خارج النطاق عمدًا: المحركات التفاعلية (`dash-kit` وأخواتها، لها مفتاح فاتح/داكن خاص بها)، معاينات المعرض والعروض التوضيحية، ومحتوى
  صفحات تصميم حر/العروض داخل الإطارات، وصفحة العرض المنشور `presentation.html` — تبقى بمظهرها.
- تحقق Playwright (1400 داكن وفاتح، 390 داكن): المحادثة، تصميم حر بمعرضه ونافذة نماذجه، لوحة متابعة، الملفات ونافذة الربط، المصادر، منشئ العروض،
  المستخدمون، الإعدادات، العروض، السجل، نافذة إضافة عناصر؛ الفاتح مطابق لما قبل؛ التبديل من القائمة يغيّر الألوان فورًا ويحفظ `dark`؛ بلا أخطاء JS.

## مرفقات وإملاء صوتي في محادثة تصميم حر (2026-11-24) ✅

- **الواجهة** (app.js، قسم «مرفقات محادثة تصميم حر والإملاء الصوتي»): زر 📎 (`#ff-attach-btn` + `#ff-file-input` متعدد) والسحب والإفلات على
  صندوق الكتابة واللصق، حتى 10 مرفقات في `FF.atts` تظهر شرائح `#ff-files` (أيقونة/مصغّرة، الاسم، الحالة: «جارٍ الرفع…» أو الملاحظة أو ⚠️ السبب،
  وزر ✕). الإرسال ينتظر اكتمال الرفع، ثم `ffTakeAttachments()` يرسل الجاهز في `generate.attachments` ويضيف سطر «📎 …» لرسالة المستخدم.
  زر 🎤 (`#ff-mic`، يظهر حيث يدعم المتصفح `SpeechRecognition`) يكتب في `#ff-q` بلغة الواجهة ويستمر عبر التوقفات حتى يُضغط ثانية
  (`aria-pressed`)، والنص قابل للتعديل قبل الإرسال. المشاهد (عرض فقط) يُعطَّل له الزران.
- **ثلاثة أنواع** (`ffAttKind`): **صورة** (PNG/JPG/GIF/WebP) → `POST /api/freeform/attachments` يخزّنها في `dbo.FreeformAssets`
  (`Freeform/FreeformAttachments.cs`، `FreeformAssetStore`، ≤5MB، النوع من **التوقيع** لا الامتداد؛ SVG مرفوض) ويعيد `/api/freeform/assets/{24 hex}`
  الذي يُقدَّم **بلا دخول** مع تخزين مؤقت (الصفحة داخل إطار معزول وفي الرابط المنشور)؛ **مستند** (PDF/PowerPoint/HTML عبر `DeckImporter` +
  `FromDocument`، Word عبر OpenXML، txt/md) → النص المستخرج حتميًا (≤30K حرف) يعود للمتصفح ويُرسل مع الطلب؛ **بيانات** (CSV/Excel) → مسار
  «الملفات» المعتاد (`/api/repository/upload` ثم `files` بتصنيف «مرفقات تصميم حر») فيصير جدولًا في المشروع، ويُضاف للمصادر المقيَّدة إن وُجدت.
- **الموديل**: `FreeformBuilder.GenerateAsync(..., attachments)` → `FreeformAttachmentText.Build` كتلة «# مرفقات المستخدم» قبل الطلب: الصورة برابطها
  حرفيًا (رابط غير أصولنا يُتجاهل)، البيانات باسم الجدول ليستعلم عنه، والمستند نصًا مرجعيًا (≤60K حرف للمرفقات معًا).
- **لوحات المتابعة**: ملفات البيانات فقط (تصير مصادر اللوحة)؛ الصور والمستندات تُرفض برسالة على الشريحة.
- **قيد**: الصورة في صفحة «تنزيل HTML» تبقى رابطًا للمنصة (لا تُضمَّن داخل الملف).
- اختبارات `FreeformAttachmentTests` (الكتلة، الاقتطاع، استخراج txt/html/docx، نوع الصورة بالتوقيع) 251/251. تحقق Playwright بخادم وهمي (1400 و390):
  الزران ظاهران، الإملاء يكتب في الصندوق ويتوقف بالضغط ثانية، رفع CSV+نص+صورة يمر بـ«جارٍ الرفع» ثم ثلاث شرائح جاهزة، الطلب يحمل
  `data:proj_1.sales` و`doc:…` و`image:/api/freeform/assets/…` ورسالة المستخدم تعرض المرفقات، الشرائح تُمسح بعد الإرسال، ملف مرفوض يظهر بالسبب ويُزال
  بـ✕، بلا تمرير أفقي. **على SQL Server والموديل الحقيقي لم يُجرَّب** (جدول `FreeformAssets` يُنشأ عند أول رفع).

## تغيير الصور داخل التصميم من وضع التعديل (2026-11-24) ✅

- **الطلب**: تغيير الصور داخل الشرائح في تصميم حر. وُسِّع وضع «✏️ تعديل النص» (الزر صار «✏️ تعديل» والشريط «اضغط أي نص لتعديله أو أي صورة
  لتغييرها») بلا موديل.
- **داخل الإطار** (`ffImgKit` في app.js، يُحقن كـ`FF_IMG_KIT` مع `FF_EDIT_KIT` في المعاينة فقط؛ مكتوب دالة عادية تُسلسل بـ`toString()`): في وضع التعديل
  يُعلَّم المرشّح عند التحويم بإطار وشارة «🖼️ اضغط لتغيير الصورة» (`#ff-img-badge`). المرشّحات: `.photo-ph`/`[data-jeem-photo]` بلا صورة (مكان فارغ،
  أولوية)، `<img>`، `<image>` داخل SVG (صفحات PowerPoint المرفوعة)، وعنصر بخلفية `url()` حتى 4 مستويات أعلى — **إلا إن كان المنقور نصًا مباشرًا**
  فيبقى لتعديل النص. معالج النقر على `window` بطور الالتقاط فيسبق معالج النصوص على `document` ويوقفه. يرسل `{type:'img-pick', id, kind, src, fit, pos,
  alt, w, h}` (`data-ff-img-id`)، ويطبّق `{type:'img-set'}`: `<img>` → `src` (يزيل `srcset`/`<source>`) + `object-fit/position` + `alt`؛ خلفية →
  `background-image/size/position`؛ مكان فارغ → يُستبدل محتواه بـ`<img>` يملؤه؛ SVG → `href` + `preserveAspectRatio`. ويعدّ الصور المعدَّلة (`img-dirty`).
- **في المنصة**: `ff-img-modal` (`ffImgOpen`): معاينة الصورة الحالية ومقاس إطارها، رفع/سحب صورة → `POST /api/freeform/attachments` (أصول المرفقات نفسها،
  PNG/JPG/GIF/WebP ≤5MB)، «صور مستخدمة في هذا التصميم» (`ffImgDesignImages`: أصول `/api/freeform/assets/…` وصور `/templates/freeform/…` في الصفحة + ما رُفع
  في الجلسة)، طريقة الملء (ملء/احتواء)، مكان التركيز (وسط/أعلى/أسفل/يمين/يسار)، والوصف البديل. مكان فارغ بلا صورة مختارة → رسالة. Escape/الخلفية تغلق.
  شريط التعديل يعدّ «معدَّل: نص واحد و3 صور» (`ffEditCountText`)، والحفظ هو نفسه (إصدار جديد، ملاحظة «تعديل نصوص وصور مباشر…»). التنظيف عند
  الحفظ يزيل `#ff-img-kit/#ff-img-style/#ff-img-badge` وسمات `data-ff-img-*`.
- **قيد**: صورة تُرسم في `<canvas>` أو تُضبط بسكربت الصفحة عند التشغيل لا تُغيَّر بهذه الطريقة؛ والمحفوظ DOM الصفحة لحظة الحفظ (قيد التعديل النصي نفسه).
- تحقق Playwright بخادم وهمي (1400 و390): الزر «✏️ تعديل»، الشارة عند التحويم، النقر على `<img>` يفتح النافذة بالصورة والوصف والمقاس وصورتي التصميم،
  الرفع ثم «احتواء/أعلى» يطبَّق داخل الإطار، النقر على نص فوق الخلفية يبقى تعديل نص، والنقر على فراغ الخلفية يغيّرها من صورة مختارة، المكان الفارغ يرفض
  بلا صورة ثم يتحول إلى `<img>`، العدّاد «نص واحد و3 صور»، Escape يغلق، والحفظ يرسل HTML بالروابط الجديدة والنص بلا أي أثر للأدوات؛ بلا أخطاء JS
  وبلا تمرير أفقي.

- **إصلاحان بعد أول تجربة للمستخدم** (2026-11-24، بصورتين): (1) **أزرار التنقّل بين الشرائح كانت تُعامل كنص** فتصير قابلة للتحرير ولا تنقل؛ الآن
  العناصر الحيّة `button,[role=button],input,select,textarea,summary,#jeem-strip` مستثناة في عدّتي النصوص (`LIVE` في `textual`) والصور (`find`)، فتعمل
  كما هي في وضع التعديل (ثمن واعٍ: نص الأزرار لا يُعدَّل مباشرة). (2) **مكان الشعار «شعار شركتك هنا»** لم يكن صورة بل أيقونة SVG ونص: `logoSlot` يتعرّف
  عليه (صنف `logo`/`lg`، أو `.logo-t` بجوار `.logo`، أو حاوية بأيقونة SVG ونص «شعار/logo» ≤40 حرفًا) بنوع `logo` (`data-ff-img-kind`) وشارة «🖼️ اضغط
  لإضافة شعارك» ونافذة «إضافة الشعار»؛ التطبيق يستبدل الأيقونة بـ`<img>` بارتفاعها **قبل تصغير الشريحة** (`offsetHeight`، والمقاس في النافذة كذلك) مع
  الحفاظ على نسبة الشعار، ويزيل نص «شعار شركتك هنا» من الحاوية أو شقيقه `.logo-t`. تحقق Playwright على نموذجين حقيقيين (`sl-ai-business-plan` بـ`.lg`،
  و`sl-ai-corporate-training` بـ`.logo`+`.logo-t`) على 1400 و390: التالي/السابق ينقلان في وضع التعديل بلا تحرير، الشعار يُضاف مكان الأيقونة بارتفاع 56/52px
  ويختفي النص، والحفظ بلا آثار؛ واختبار الصور السابق بلا تراجع.
- **التنقّل بين الشرائح خرج من الصفحة إلى المنصة** (2026-11-24، المستخدم رفض أن يكون ثمن الإصلاح السابق عدم تعديل نص الأزرار): استثناء
  `button/[role=button]/summary` من التعديل **أُلغي** (المستثنى الآن `input,select,textarea,#jeem-strip` فقط)، فنص أي زر يُعدَّل بالنقر. بدلًا منه
  `ffNavKit` (يُحقن كـ`FF_NAV_KIT` في معاينة المحرر فقط) **يخفي أزرار تنقّل الصفحة نفسها** (أزرار/روابط خارج الشرائح بمعرّف/صنف/وصف/نص يطابق
  prev/next/السابق/التالي أو سهمًا وحده، وحاويتها المشتركة مع العدّاد إن وُجدت) بسمة `data-ff-navhide` ونمط `#ff-nav-style`، ويعلن
  `{type:'nav-state', i, n}` (الشرائح بلا نسخ شريط المصغّرات ولا المتداخلة) وينفّذ `{type:'nav', dir|index}` عبر `goToSlide` أو صنف التفعيل.
  في المنصة شريط `#ff-slide-nav` تحت المعاينة («→ السابقة · 1 / 16 · التالية ←» بأسهم لا تنعكس في RTL، يُقلب في LTR) يظهر لصفحة بشريحتين فأكثر،
  ويعمل في العرض وفي وضع التعديل. **الانتقال المباشر** (طلب المستخدم): رقم الشريحة في العدّاد حقل `#ff-nav-go` (نصي بلوحة أرقام، يقبل الأرقام
  العربية) — كتابة رقم ثم Enter أو مغادرة الحقل تنقل إليها (`ffNavGo` → `{type:'nav', index}`)، والرقم خارج المدى يُقصر على أول/آخر شريحة، وEscape يعيد الحالي. الأسهم ومفاتيح التنقّل أثناء الكتابة لا تقلب الشريحة (`stopPropagation` في عدّة النصوص)، والمسافة/Enter
  داخل زر تُدرج نصًا بدل الضغط عليه (`insertText`). **الصفحة المحفوظة والمنشورة لا تتغيّر**: أزرار تنقّلها باقية فيها، والتنظيف عند الحفظ يزيل
  `#ff-nav-kit/#ff-nav-style` و`data-ff-navhide`. تحقق Playwright على نموذجين حقيقيين (1400 و390): أزرار الصفحة مخفية في المحرر، شريط المنصة
  «1 / 16» والسابق معطَّل، التالي/السابق ينقلان في العرض وفي التعديل، زر داخل الشريحة يُعدَّل («اطلب عرضًا الآن» بمسافة) والأسهم لا تقلب الشريحة،
  والحفظ يحمل النص الجديد وأزرار الصفحة الأصلية بلا آثار؛ واختبارا الصور والشعار بلا تراجع.

## هوية العرض في تصميم حر: مكتبة هويات + إعادة تلوين بلا موديل (2026-11-24) ✅ — المرحلة 1

- **الطلب**: «المستخدم يختار identity مختلفة للعرض فيتغيّر العرض بناءً عليها».
- **مكتبة الهويات** (`Decks/BrandIdentityStore.cs`، جدول `dbo.BrandIdentities(Id, ProjectKey, OrganizationId, Name, BrandJson, CreatedBy,
  CreatedAt, UpdatedAt)`، ≤30 لكل مشروع): هويات مسمّاة بشكل `DeckBrand` (بلا الخطوط المرفوعة التي تبقى للمشروع). الهوية الافتراضية تبقى في
  `DeckBrands` كما هي. API في `DecksController`: `GET /api/decks/brand/identities` (`items` أولها الافتراضية بمعرّف `""` + `fonts`/`uploadedFonts`/
  `canEdit`)، `POST`، `PUT {id}`، `DELETE {id}` بصلاحية `CanEditBrandAsync` وتحقق `DeckBrand.Validate` (ولون أو خط أو شعار واحد على الأقل).
- **التصميم يتذكّر هويته**: عمود `FreeformDesigns.IdentityId` (null = الافتراضية)، `PUT /api/freeform/{id} {identityId}` ("" = الافتراضية؛ يرفض هوية
  ليست في مشروع التصميم) ويعيد `html` بالشعار الجديد. `BrandAsync(projectId, ct, identityId)` يحلّ هوية التصميم لكل نقاط العرض والبناء والتحديث
  والاستعادة والنشر (`ApplyBrandAssets` يملأ `<img data-jeem-logo>` بشعارها).
- **الواجهة** (app.js، قسم «هوية العرض في تصميم حر»): زر «🎨 الهوية» (`#ff-identity`، ضمن `FF_RO_IDS`) يفتح شريط `#ff-id-bar` فوق المعاينة: رقائق
  الهويات بألوانها وشعارها و«الحالية»، صف «ألوان العرض ←» لكل عائلة لون مكتشفة قائمة أساسي/ثانوي/إبراز/بلا تغيير، «✎ تعديل الهوية»، «+ هوية
  جديدة» (`ff-idm-modal`: اسم، 3 ألوان، خط من خطوط الشركة أو Google، شعار ≤400KB، معاينة؛ تعديل الافتراضية يحفظ في `PUT /api/decks/brand`)، وإلغاء/
  «تطبيق كإصدار جديد» (PUT بالـ HTML بعد إزالة `src` من `data-jeem-logo` + `identityId` + ملاحظة «تطبيق الهوية «X»»). المعاينة فورية في الإطار بلا حفظ.
- **اكتشاف أماكن الشعار عند تطبيق هوية** (2026-12-14، بلاغ المستخدم: اللوجو لا يتغيّر): `ffidApplyLogo` كانت تلتقط حاوية بصنف logo/lg فيها SVG
  فقط، ففاتها نصف النماذج تقريبًا. الآن خمس قواعد: صورة شعار قائمة (صنف/وصف/ملف فيه logo/شعار)، SVG يحمل هو صنف الشعار (`svg.logo`)، حاوية بصنف
  logo/brand/lg/mk فيها أيقونة (لا عنصر وسيلة إيضاح «lg» بمربع لون)، أيقونة بجوار «شعار…» قصير (حتى مستويين)، ونص «(ضع) شعار شركتك هنا/YOUR COMPANY
  LOGO HERE» وحده (يُسمح بـ`<br>`) — تأخذ الشعار الأيقونةُ المطلقة قبله مباشرة إن وُجدت وإلا يحل محل النص، وتُزال أيقونة صغيرة مرسومة آخر SVG الخلفية
  قبله. `<img data-jeem-logo>` يرث صنف المكان وموضعه (top/inset) بلا مقاس/قلب/لون. القوالب التي يُكتشف فيها شعار: 92 ← 141 من 241 (عربي وإنجليزي)؛ الباقي
  بلا مكان شعار أو شعاره داخل صور PowerPoint (ثقة). تحقق حي (SQL Server): تطبيق هوية بشعار على `sl-blue-white-business` و`sl-corporate-ai-training`
  يظهر الشعار مكان الأيقونة/النص، والمخزَّن بلا `src`، وإعادة الفتح تملؤه.
- **تعديل هوية موجودة من رقاقتها** (سؤال المستخدم «إزاي أعدّل الهوية الموجودة؟»: زر «✎ تعديل الهوية» كان لا يظهر إلا بعد اختيار هوية وفي آخر
  الشريط): زر ✎ دائري (`.ffid-pen[data-ffid-edit]`) بجوار كل رقاقة لمن يملك التعديل يفتح `ff-idm-modal` مباشرة (الافتراضية تحفظ في `PUT /api/decks/brand`).
  بعد الحفظ تُختار الهوية وتُعاين ويقول السطر إن العرض لا يتغيّر إلا بـ«تطبيق كإصدار جديد» (التطبيق السابق مخبوز في الصفحة). تحقق Playwright (1400 و390).
- **`ffRebrand(html, brand, map)`** (DOMParser ثم تسلسل): الألوان من `<style>` (داخل `{…}` فقط حتى لا تُلتقط محدِّدات مثل `#fade`)، سمات `style`،
  `fill/stroke/stop-color/color/flood-color`، والنصوص المقتبسة في السكربتات (عدا `jeem-data`)؛ لا `url(#…)`. الملوّن = تشبّع ≥0.18 وفاتحية بين 0.08
  و0.95؛ العائلات بتقارب الدرجة (<25°)، ممثلها الأكثر تكرارًا؛ الربط الافتراضي أكبر ثلاث → أساسي/ثانوي/إبراز والباقي لأقربها. التحويل: الدرجة من
  الهدف + فرق اللون عن ممثله، التشبّع بالنسبة، والفاتحية مقطعيًا (فوق الممثل تُمدّ نحو الأبيض، تحته نحو الأسود) فتبقى الدرجات الفاتحة فاتحة؛ يحفظ
  صيغة اللون والشفافية. الثانوي الناقص = الأساسي أدكن، والإبراز الناقص = الثانوي. **`<meta name="jeem-identity" data-roles>`** يسجّل دور كل لون ناتج،
  فالتطبيق التالي يبني العائلات بالدور أولًا (بدونه اندمج الأخضر الأساسي والداكن الثانوي في عائلة واحدة وضاع لون). الخط: يُضاف أول كل
  `font-family` ومتغيرات `--*font*` (و`data-font` يحذف خط الهوية السابقة)، و`<style id="jeem-identity-font">` بـ@font-face لخطوط الشركة أو `@import`
  من Google. الشعار: أماكن الشعار (صنف logo/lg بأيقونة SVG، أو أيقونة + «شعار…» ≤40 حرفًا) تصير `<img data-jeem-logo>` بارتفاع الأيقونة ويُحذف نصها.
- تحقق Playwright على `sl-ai-business-plan` (1400 و390): 106 موضع لون أُعيد تلوينه (الكحلي→أخضر، الوردي→برتقالي)، الخط Cairo، الشعار في 4 مواضع،
  تغيير الربط يعيد المعاينة، التطبيق يرسل `identityId` والصفحة بلا بيانات الشعار، هوية جديدة من المحرّر تُضاف وتُختار، Escape يغلق، بلا أخطاء وبلا
  تمرير أفقي. **جدول الهويات وعمود `IdentityId` على SQL Server لم يُجرَّبا هنا.** المرحلة 2 ✅ أدناه (منشئ العروض مستبعد بقرار المستخدم).

## أدوات التصميم ولوحة الخصائص في تصميم حر (2026-11-24) ✅ — المرحلة 1

- **الطلب** (بصور من محرر Claude): شريط أدوات عائم (نص، صورة، فيديو، جدول، أشكال، تعليق، Ask Claude) ولوحة خصائص (Table/Layout/Appearance).
  نُفّذ ضمن وضع «✏️ تعديل» القائم؛ **الفيديو والتعليقات مؤجَّلان للمرحلة 2**.
- **داخل الإطار** `ffDesignKit` (app.js، يُحقن `FF_DESIGN_KIT` **قبل** `FF_IMG_KIT` حتى يسبق معالجه على window معالج الصور فيلغي نقرة ما بعد
  السحب): التحديد على `pointerdown` (طور الالتقاط، لا يمنع تعديل النص ولا الصور)، صفة `data-ff-sel` بإطار بنفسجي، وإرسال `{type:'d-sel'}` بالخصائص
  المحسوبة (تُقرأ بعد إزالة إبراز التحرير المؤقت `data-ff-editing` وإلا قُرئت خلفيته الزرقاء) ومعلومات الجدول الأقرب. أوامر `{type:'d-op'}`: `style`
  (خصائص CSS مضمّنة)، `insert` (text/image/table/shape: rect/circle/line/triangle/arrow)، `table` (rows/cols/width/header)، `parent`، `duplicate`، `delete`،
  `undo`، `deselect`، `mark`. الإدراج: في الشريحة الظاهرة (أو شريحة المحدد) مطلقًا في منتصفها بـ`data-jeem-free` (يُسحب؛ معامل التصغير من
  `getBoundingClientRect/offsetWidth`)، وإلا بعد العنصر المحدد في التدفق. الصورة المدرجة مكان `.photo-ph[data-jeem-photo]` تلتقطه طبقة الصور.
  عرض عمود الجدول يُطبَّع فيبقى المجموع 100٪ (colgroup + `table-layout:fixed`). التراجع مكدّس دوال (نمط العنصر السابق، إزالة المُدرج، إعادة
  المحذوف، لقطة `outerHTML` للجدول) — لا لقطة للصفحة كلها لأنها تفقد مستمعي سكربتات الصفحة. `d-dirty` يعدّ التغييرات.
- **الحفظ**: `serialize(keep)` في `FF_EDIT_KIT` يحذف `#ff-design-kit/#ff-design-style` و`data-ff-sel` و`data-jeem-target` (إلا مع `keepTarget`)، و`get`
  يعيد `purpose`. عدّاد الشريط «n تغييرات تصميم»، والملاحظة «تعديل تصميم مباشر من مساحة العمل (أدوات وخصائص)».
- **الأم** (قسم «أدوات التصميم ولوحة الخصائص»): `#ff-dtools` (شريط عائم، يرتفع فوق `#ff-slide-nav` بـ`:has`) و`#ff-insp` (`ffdRenderInsp`). على ≤640px
  اللوحة ورقة سفلية ثابتة **مغلقة افتراضيًا** وتُفتح من زر الخصائص، و✕ يغلقها حتى تُفتح ثانية (وإلا غطّت المعاينة الصغيرة كلها)؛ على سطح المكتب ✕ يلغي التحديد.
- **«اطلب من جيم»**: `mark` ثم `get {keepTarget, purpose:'ask'}` → `ffAsk(msg, {html, display})` (معامل جديد): الطلب + «طبّق على العنصر المعلَّم بالسمة
  data-jeem-target فقط»، والصفحة الحالية بتعديلاتها غير المحفوظة تُرسل `html`. الخادم (`generate`) يحذف `data-jeem-target` من ناتج الموديل.
- تحقق Playwright على `sl-ai-business-plan` (1400 و390): الشريط يظهر في التعديل فقط، تحديد العنوان يعرض التخطيط/النص/المظهر ويبقى قابلًا للكتابة، الحشوة
  والتعبئة والحد المتقطع تُطبَّق، جدول مُدرج → 5 أعمدة و6 صفوف وعرض 40٪ وإلغاء صف العناوين، دائرة تُسحب 60×30، الصورة تفتح نافذة الصور والتراجع يزيلها،
  الحفظ بلا آثار الأدوات، «اطلب من جيم» يرسل عنصرًا معلَّمًا واحدًا، بلا أخطاء JS وبلا تمرير أفقي. **التعديل الحي بالموديل على عنصر معلَّم لم يُجرَّب هنا.**

## إصلاحات بعد تجربة المستخدم: حذف الصورة، انتظار تعديل لوحة المتابعة، والتمرير الذي يرجع لأسفل (2026-11-24)

- **حذف الصورة** في `ff-img-modal`: زر «🗑 حذف الصورة» (`#ffim-remove`، مخفي لمكان فارغ أو مكان شعار) يرسل `img-set {remove:true}`: `<img>`/`<image>`
  يُزال (مع `<picture>`)، والخلفية المصوّرة `background-image:none`. يُعدّ تعديل صورة ويُحفظ بالمسار نفسه.
- **انتظار تعديل لوحة المتابعة**: المتابعة بالمحادثة على لوحة مفتوحة (`ffTrackAsk` غير الأول) لم تكن تضع طبقة الانتظار، فكانت اللوحة قابلة للتعديل
  أثناء عمل الموديل. الآن `FF.trackBusy` + `ccSetLoading('ff-pane', 'جارٍ تعديل اللوحة', …)` حتى ينتهي الطلب، و`dashLoadingDone` لا يزيلها ما دام `FF.trackBusy`.
- **الصفحة «ترجع لتحت» فلا يصل المستخدم إلى «جديد»**: سببان معًا — (1) شريطا التعديل/الهوية فوق المعاينة كانا يزيدان ارتفاع `#ff-preview-wrap` (صف flex ملتف
  والإطار `height:100%`) فتصير صفحة المنصة كلها قابلة للتمرير؛ (2) `jeem-slides.js` كان ينادي `scrollIntoView` على المصغّرة النشطة عند كل تغيّر، وهي
  داخل إطار فتمرّر كل الصفحات الأم. الإصلاح: `#ff-preview-wrap` عمود flex (`justify-content:flex-start`، الأشرطة `flex:none`، الإطار `flex:1 1 0`،
  تمرير داخلي فقط؛ على ≥641px فقط) فلا يتجاوز الشاشة، وعلى ≤640px الشاشة بارتفاعها الطبيعي والصفحة تتمرّر (المعاينة `min-height:78vh` ثم المحادثة — كان رأس
  مساحة العمل يأخذ معظم 60٪ فتصير المعاينة ~80px ويفيض شريط الشرائح فوق المحادثة)؛ و`jeem-slides.js` بلا `scrollIntoView`: الشريط يُمرَّر أفقيًا بـ`scrollBy` على حاويته، والانتقال لشريحة بـ`reveal`
  (أقرب حاوية قابلة للتمرير داخل الصفحة أو `window.scrollTo`)، وكذلك عدّة التنقّل وإدراج عنصر في المستند. **قاعدة: لا `scrollIntoView` في أي كود يعمل
  داخل إطار معاينة.** وفي وضع التعديل يُحجز أسفل المعاينة مكان الشريط العائم (`padding-bottom`) فلا يغطي أسفل الصفحة.
- تحقق Playwright (1400×700 و390): الحذف يزيل `<img>` ويجعل الخلفية بلا صورة والزر مخفي لمكان فارغ، الطبقة ظاهرة أثناء تعديل لوحة المتابعة وتزول بعده، وكل
  ارتفاعات أسلاف الإطار = ارتفاع الشاشة (لا تمرير للصفحة) مع الهوية مفتوحة.
- **ملء الشاشة في وضع التعديل** (طلب المستخدم): زر «⛶ ملء الشاشة» (`#ff-edit-full`) في شريط التعديل → `ffEditFull(on)`: صنف `ff-full` على `#ff-preview-wrap`
  (`position:fixed; inset:0; z-index:70` تحت النوافذ 80) فيبقى شريط التعديل والأدوات العائمة ولوحة الخصائص وتنقّل الشرائح، ويُطلب ملء الشاشة **للصفحة كلها**
  (`documentElement.requestFullscreen`) لا للمعاينة وحدها حتى تظهر النوافذ (تغيير الصورة، الهوية). الخروج بالزر أو Esc المتصفح (`fullscreenchange`) أو
  إنهاء التعديل. **نافذة تغيير الصورة كانت تطول ~660px** لأن `<img>` المعاينة بلا مصدر (مكان فارغ) يتجاهل `aspect-ratio`: الآن ارتفاع ثابت 165px
  (150 على الجوال)، واختيار صورة من «صور التصميم» يزيل `empty` فتظهر المعاينة. تحقق Playwright (1384 و390): التغطية الكاملة والأدوات والنافذة فوقها (469px).

## النوافذ المنبثقة في «التصاميم» (2026-12-14) ✅

- **الطلب**: النقر على شيء في العرض يفتح نافذة منبثقة فيها بيانات يضعها المستخدم بنفس تصميم العرض، والصفحة خلفها، وتُغلق للعودة.
- **العقد في الصفحة**: `<section data-jeem-popup id="jp-…" [data-w data-h]>` (آخر `body`) والعنصر المرتبط `data-jeem-open="jp-…"` (أكثر من عنصر
  يمكن أن يفتح النافذة نفسها). `data-w/h` = نافذة مبنية من شريحة بإطار ثابت فتُصغَّر لتلائم الشاشة.
- **وقت التشغيل** `wwwroot/js/jeem-popup.js` (`window.JEEM_POPUP {open, close, current, refresh, fit}`): النافذة تُنقل مؤقتًا إلى `#jeem-popup-backdrop`
  (z أعلى من شريط المصغّرات) داخل `.jp-card` (`role=dialog`، `aria-modal`، ✕، حبس Tab، Esc والنقر خارجها يغلقان، التركيز يعود للعنصر، الأسهم لا تصل
  للصفحة، الشريط مخفي بـ `body.jp-open`، حدث `jeem:popup` و`resize` بعد الفتح لتُرسم البلوكات)، ثم تعود مكانها عند الإغلاق. الإطار المصغَّر يُثبَّت في ركن
  البطاقة (`.jp-stage` مطلق left:0) — في RTL كان العرض الأوسع ينحاز يمينًا فيقصّ التصغير من الركن الأيسر المحتوى. العناصر المرتبطة تأخذ وقت التشغيل
  `tabindex/role=button/aria-haspopup` بعلامة `data-jp-rt` (تُزال عند الحفظ). في وضع التعديل (`body.ff-edit-on`) النقر لا يفتح وEsc لا يغلق.
- **الحقن**: المعاينة (`ffSandboxHtml` → `#ff-popup-kit`)، «فتح في نافذة»/التنزيل/PDF (`ffWithRuntimeKits`)، والنشر وجدولة البريد (`FreeformDataBlock.EnsurePopupKit`).
  الحفظ من التعديل يغلق النافذة أولًا ويحذف `#ff-popup-kit/#jeem-popup-css/#jeem-popup-backdrop` وسمات `data-jp-*` و`jp-stage/jp-open`.
- **المحرر** (`ffDesignKit`): `popupNew` من العنصر المحدد: `popupFrom` = `blankFrom` للشريحة الظاهرة (الخلفية والزخارف، أصناف الشريحة بلا `slide`
  حتى لا تعدّها سكربتات القالب شريحة، الإطار بلا إزاحة القالب) بعنوان وفقرة، أو بطاقة بخط الصفحة وألوانها لصفحة بلا شرائح؛ ثم تُفتح للتعديل.
  `insert` يضع ما يُدرج في النافذة المفتوحة. عمليات `popup-open/close/link/unlink/delete` بتراجع، و`info()` يعيد `popup {linked, inside}` و`popups {list, open}`.
  الواجهة: زر `#ffd-popup` في الشريط العائم، شريط `#ff-popup-bar` أثناء تعديل نافذة (إغلاق/حذف)، وقسم «نافذة منبثقة» في لوحة الخصائص.
- **اختيار أي شريحة لتكون النافذة** (2026-12-15، طلب المستخدم): زر «نافذة منبثقة» (وزر لوحة الخصائص) في صفحة شرائح يفتح نافذة «إضافة شريحة»
  نفسها بوضع `FFSL.popup` (`ffpChoose`): «نافذة فارغة» (السلوك القديم) أو «شريحة من هذا العرض» بمصغّرات الشرائح (الحالية بإطار متقطع) ومربع
  «انقلها من تسلسل العرض». `popupNew(m)` بـ`m.slide`: `slideCopy` نسخة كاملة (معرّفات مكررة تُعاد تسميتها، canvas يُثبَّت صورة، بلا شريط ومشغّل)
  بمعالجة الإطار نفسها و`aria-label` من عنوانها. **نسخة**: تبقى الشريحة مكانها والتعديل غير محفوظ كالمعتاد. **نقل** (`m.move`): تُحذف من التسلسل
  ويُحفظ فورًا إصدارًا (`popup-made` ← `ffpMade`، سكربتات القوالب تحفظ قائمة شرائحها) برسالة «🪟 نُقلت الشريحة n…» وزر تراجع؛ يُرفض إن كان العنصر
  المفتوح منها في الشريحة نفسها أو كانت الوحيدة. صفحة بلا شرائح: نافذة فارغة مباشرة. **علّة أُصلحت بالمناسبة**: بعد حفظ إضافة/حذف شريحة لم يكن
  وضع التعديل يعود إن كانت شريحة الاستعادة هي الأولى نفسها (لا تصل حالة تنقّل ثانية) — شرط `FF.reEdit` يقبل الآن الاستعادة إلى الشريحة نفسها.
  تحقق Playwright (1400 و390): النافذة بعنوانها و16 مصغّرة بلا تبويب النماذج، النسخة تفتح نافذة «شريحة آلية العمل» بلا معرّفات مكررة و16 شريحة،
  رفض النقل من الشريحة نفسها، نقل الشريحة 10 ← 15 شريحة ونافذتان وإصدار 2 ووضع التعديل عائد، والنقر في العرض يفتحها؛ بلا أخطاء JS.
- **«منطقة نقر» بلا عنصر** (2026-12-15، طلب المستخدم): زر «نافذة منبثقة» **بلا تحديد** (أو والنافذة مفتوحة) يغلق النافذة ويُدرج
  `DEF.hotspot` (صندوق حر شفاف `data-jeem-hotspot` 240×150 بـ`aria-label`) في منتصف الشريحة ثم يكمل اختيار محتوى النافذة نفسه (`ffpHotspot` → `ffpChoose`)
  فيُربط بها. في التعديل إطار بنفسجي متقطع وشارة «منطقة نقر» (`background-image` لا `background` حتى لا تقرأها لوحة الخصائص لونًا)، يُسحب ويُضبط مقاسه من
  «التخطيط»؛ في العرض شفاف بمؤشر يد وإطار عند التحويم (`jeem-popup.js`) و`role=button`/`tabindex` كأي عنصر مرتبط. تحقق Playwright (1400 و390): الإنشاء
  والربط، السحب، الحفظ، والنقر في العرض يفتح النافذة وEscape يغلقها.
  بلاغ «لا يحدث شيء عند الضغط بعد الحفظ» لم يُعَد إنتاجه (بعد الحفظ، إعادة الفتح، النشر، ومسار نقل شريحة: النقر يفتح النافذة) — السببان المرجّحان: الضغط وهو
  ما زال في وضع التعديل (مسار «نقل الشريحة» يحفظ ويعيد التعديل، والنقر فيه يحدد فقط) أو رابط منشور قبل «تحديث النشر». صار `z-index` المنطقة 30 (فوق
  عناصر القوالب) ورسالة الإضافة تذكر الاثنين.
- تحقق Playwright على الخادم (1400 و390، `sl-ai-business-plan` وصفحة مستند مرفوعة): الإنشاء بتصميم الشريحة، تعديل العنوان داخلها، الإدراج داخلها، الحفظ
  بلا آثار وقت التشغيل، الفتح بالنقر في المعاينة، الأسهم لا تقلب الشريحة، Esc يغلق ويعيد التركيز، الرابط المنشور يفتحها، الربط بعنصر ثانٍ والحذف والتراجع،
  بطاقة المستند بخطه وألوانه؛ بلا أخطاء JS ولا تمرير أفقي. **قيود**: لا تظهر في تصدير PowerPoint/PDF ولا البريد، ومساعد جيم لا يقرأ محتواها.

## إدراج تصميم كامل أو لوحة متابعة كاملة من شريط أدوات التصميم (2026-12-15) ✅

- **الطلب** (بصورة الشريط العائم): زر لإدراج تصميم كامل موجود (صفحة HTML) وزر لإدراج لوحة متابعة كاملة، وإزالة خانة «اطلب من جيم» من الشريط
  (المحادثة صارت على الجانب). `#ffd-ask` ومستمعه أُزيلا (معالج `purpose: 'ask'` في الأم بقي بلا استخدام).
- **الزران** `#ffd-embed-design` و`#ffd-embed-dash` ← نافذة `ff-embed-modal` (`FFEB` في app.js، أنماط نافذة الحركة `.ffmo-*` صارت
  `:is(#ff-motion-modal, #ff-embed-modal)`): بحث، بطاقات، والمكان (داخل الشريحة الحالية / بعد العنصر المحدد في الصفحة / مكان العنصر المحدد).
  - **تصميم**: تصاميم المشروع بمعاينة حيّة؛ المنشور يُربط بنسخته المنشورة (إطار على `/api/presentations/…/content#jeem-embed` فيتحدّث مع كل
    «تحديث النشر») أو نسخة ثابتة (`srcdoc` من إصداره الحالي مع عُدد التشغيل و`<meta name="jeem-embed">`). `jeem-slides.js` لا يرسم شريط
    المصغّرات في صفحة مُضمَّنة (الوسم أو `#jeem-embed`).
  - **لوحة متابعة**: لوحات `data/catalog` بشكل عناصرها وقائمة تحديد العناصر ← `POST /api/freeform/{id}/data/dashboard {historyId, indexes}` (صلاحية
    تعديل، مصادر التصميم): ينفّذ استعلام كل عنصر بلا موديل ويسجّله في `FreeformQueries` (فيتحدّث مع «تحديث البيانات» والرابط الحيّ) ويعيد
    `entries` و`items` بمواصفة `FreeformDashboardBlocks.Describe`. الواجهة تبني شبكة (عنوان، صف مؤشرات، رسوم عمودين، الجدول بعرض الصف) على
    بطاقة فاتحة ثابتة الألوان فتُقرأ فوق أي قالب.
- **الصندوق** `<div data-jeem-embed='{kind,id,title,live}' data-w [data-h] [data-flow]><div class="jeem-embed-in">…` و`fitEmbeds` في
  `jeem-blocks.js`: المحتوى بعرضه الافتراضي (1280 للتصميم، 1160 للوحة) يُصغَّر ليملأ الصندوق ويتوسّطه؛ في الشريحة صندوق حر (90٪×84٪ من الإطار
  يُسحب)، وفي الصفحة العادية في التدفق (`data-flow`) بارتفاع المحتوى المصغَّر. `fitSlides` يتجاهل البلوكات داخل التضمين. كشف عُدد البلوكات صار
  `data-jeem-(chart|value|embed)` في المعاينة والتنزيل والنشر. في وضع التعديل طبقة فوق الصندوق تجعل النقر يحدده (الإطار الداخلي يبتلع النقر)،
  ولوحة الخصائص تعرض قسم «تصميم مُدرج/لوحة متابعة مُدرجة».
- تحقق Playwright على الخادم (1400 و390): الزران بلا «اطلب من جيم»، لوحة «أداء المبيعات التنفيذي» (8 عناصر) داخل شريحة بأرقام حقيقية ومحتوى
  داخل الصندوق، تصميم منشور مرتبط يعرض 16 شريحة بلا شريط مصغّرات، الحفظ وإعادة الرسم، ومستند: الصندوق بعرض الصفحة بلا تمرير أفقي؛ صفر أخطاء JS.
  **قيود**: التصميم المُدرج لا يظهر في نسخة البريد ولا تصدير PowerPoint، وجسر `jeem.store/records` داخل التصميم المُدرج لا يُجاب (للعرض).
- **علّة أُصلحت** (بلاغ المستخدم): الإدراج والنافذة المنبثقة مفتوحة للتعديل كان يذهب للشريحة خلفها؛ الآن `insertEmbed` وإدراج الحركة يقدّمان
  `openPopupEl()` (كما يفعل `insert`): نافذة من شريحة (`data-w`) ← صندوق حر في إطارها، وبطاقة ← في التدفق داخلها. تحقق Playwright (1400 و390): لوحة وتصميم
  داخل النافذة وضمن حدود بطاقتها، وبعد إغلاقها يعود الإدراج للشريحة.

## سحب الأشكال المُدرجة وتحديدها (2026-12-15) ✅

- **العلّة** (بلاغ المستخدم): الشكل المُدرج (`data-jeem-shape`، بلا نص) كان `regionAt` في `onDown` يعامله كخلفية الشريحة فيحدد رسمة القالب
  تحته ويخرج قبل بدء السحب. الآن أي عنصر داخل `[data-jeem-free]` يتخطّى `regionAt`. تحقق Playwright على 3 نماذج × 5 أشكال: كلها تُحدَّد وتتحرك.
  ملاحظة اختبار: نسخ شريط المصغّرات تحمل الشكل أيضًا — استبعد `#jeem-strip` عند البحث عنه.

## «إعادة» بعد «تراجع» في أدوات التصميم (2026-12-15) ✅

- زر `#ffd-redo` (↷) بجوار `#ffd-undo` في الشريط العائم، وCtrl+Y / Ctrl+Shift+Z داخل المعاينة. آلية عامة في `ffDesignKit` بلا كود لكل عملية:
  `recorded(fn)` يشغّل دالة التراجع تحت MutationObserver ويأخذ سجلاتها (`takeRecords`)، و`inverse(recs)` يعكسها — فالإعادة = عكس ما فعله التراجع،
  والتراجع بعد الإعادة = عكس ما فعلته الإعادة. سمات المحرر المؤقتة (`data-ff-*`، contenteditable) وشريط المصغّرات تُستبعد. أي تغيير جديد يمسح كومة
  الإعادة (`changed()` ما لم يكن `replaying`). الزران معطَّلان حين لا شيء (`d-dirty` يحمل `undo/redo`). تعديل النص المباشر خارج هذه الكومة (كما كان مع التراجع).
  تحقق Playwright (1400 و390): إدراج ← سحب ← لون، ثم 3 تراجعات و3 إعادات بالحالات الصحيحة، الاختصاران، وتغيير جديد يعطّل الإعادة.
- **تعديل النص المباشر داخل الكومة نفسها** (بطلب المستخدم): مراقب سمة `data-ff-editing` في `ffDesignKit` يأخذ لقطة `innerHTML` للعنصر عند بدء
  تحريره (`txtStart`)، وعند انتهائه أو قبل أي تراجع/إعادة (`txtCommit`) يُدفع تغييره خطوةً بعلامة `text` (لا تُعدّ «تغيير تصميم» لأن عدّة النصوص تعدّها).
  زر التراجع يُفعَّل مع أول كتابة. أثناء الكتابة Ctrl+Z هو تراجع المتصفح داخل العنصر. تحقق Playwright: تعديلان للعنوان (الثاني والعنصر ما زال يحرَّر)
  ثم تراجعان وإعادتان، ومزيج شكل ونص، والحفظ يحمل النص الأخير.

## خيار «يملأ الشريحة كاملة» في لوحة الخصائص (2026-12-15) ✅

- بطلب المستخدم (صورة قسم «التخطيط»): مربع في أول قسم «التخطيط» للعنصر المحدد (`[data-full]` → `op:'fill'` في `ffDesignKit`، `fillPage`):
  في الشريحة يُنقل العنصر إلى إطارها (`.frame` أو القسم) ويغطيه `position:absolute; inset:0; 100%×100%` بلا هامش ولا تحويل (يُزال `data-jeem-free`)،
  وفي الصفحة العادية `width:100%` بلا `max-width` وهامش جانبي. العلامة `data-jeem-full="slide|page"` والنمط الأصلي في `data-jeem-full-style` يُحفظان مع
  الصفحة فإلغاء المربع يعيد النمط ولو بعد الحفظ (المكان الأصلي يعود بالتراجع فقط)؛ صفوف العرض/الارتفاع/الهامش تُخفى وهو مفعّل. لا يظهر للمناطق داخل SVG.
  تحقق Playwright (1400 و390): لوحة متابعة مُدرجة 790×415 ← 878×494 = الإطار، الإلغاء يعيدها، الحفظ يحمل العلامة، وفقرة مستند ← عرض الصفحة؛ بلا أخطاء.

## نطاق تعديل الموديل في تصميم حر: الشريحة الحالية / العنصر المحدد / العرض كله (2026-11-24) ✅

- **الطلب**: الموديل كان يغيّر كل الشرائح ويعيد تصميم القالب حين يُطلب منه تعديل شريحة. السبب بنيوي: كان يتلقى الصفحة كلها ويعيدها كلها،
  فأي قيد في التعليمات «رجاء» لا ضمان. **القيد صار في الكود**: الموديل لا يرى إلا الجزء المطلوب، وجوابه يُتحقَّق منه ويُركَّب مكانه.
- **`Freeform/FreeformScope.cs`** (ساكن، مختبَر): `FindSlides` (عناصر بصنف `slide` كلمةً كاملة أو `data-slide`، غير متداخلة — القاعدة نفسها في
  `ffNavKit` فيتطابق الترتيب مع شريط التنقّل؛ <2 = لا شرائح)، `FindMarked` (العنصر بـ`data-jeem-target`)، `ElementEnd` بعدّ الوسوم المتداخلة من الاسم
  نفسه على نسخة `Mask` تُفرَّغ فيها script/style/التعليقات، `PageCss`/`KnownClasses` (أصناف الوسوم ومحدِّدات CSS)، `CheckFragment` (يزيل
  script/style/link وأسوار ```، يشترط عنصرًا جذرًا واحدًا بالوسم نفسه **ويعيد وسم البداية الأصلي حرفيًا** فلا يتغيّر إطار الشريحة ولا أصنافه، ويرفض
  أي صنف غير موجود في الصفحة؛ الرد الفارغ = سؤال بلا تعديل)، `Splice`، `StripLogoSrc`.
- **`FreeformBuilder.GenerateFragmentAsync`**: النظام المعتاد + `FragmentRules(scopeLabel)` (قيود: أعد الجزء وحده في `fragment`، لا أنماط/سكربتات/
  أصناف جديدة/سمات style تغيّر التصميم، المسموح نصوص وأرقام وصور وبنود من النوع نفسه، اللغة والاتجاه، لا صور/شعار بلا طلب، لا أرقام مخترعة،
  الغموض = سؤال بلا تعديل، `reply` يذكر ما تغيّر تحديدًا). المدخل: أنماط الصفحة للقراءة فقط + الجزء + آخر 6 رسائل؛ `query_data` متاح وتُسجَّل
  استعلاماته في كتلة الصفحة كلها. **محاولة ثانية واحدة** بسبب الرفض، ثم «لم أغيّر شيئًا» بالسبب (بلا إصدار).
- **الخادم** (`generate`): `FreeformGenerateRequest.Scope {kind: all|slide|element, index}` لتصميم قائم: slide ← `FindSlides[index]` (400 برسالة لصفحة
  ليست شرائح أو فهرس خارج المدى)، element ← `FindMarked` في `request.Html`؛ الجزء العائد يُركَّب في الصفحة (بقية الصفحة حرفيًا) ثم إصدار جديد. الرد
  يعيد `scope` و`changed`.
- **الواجهة**: `#ff-scope` فوق صندوق الكتابة لتصميم قائم (لا للمشاهد ولا لوحات المتابعة): «🎯 نطاق التعديل: الشريحة الحالية (3 من 16) | العرض كله»
  (الافتراضي الشريحة الحالية لصفحة بشريحتين فأكثر؛ «العرض كله» بإطار أصفر وتلميح «قد يُعدَّل أي جزء»). `FF.nav` من `nav-state`، و`ffCurrentScope()`
  يُرسل مع `generate`. «اطلب من جيم» في شريط الأدوات صار نطاق `element` (بلا تعليمات نصية). بعد إعادة الرسم تعود المعاينة إلى الشريحة نفسها
  (`FF.navRestore` → `{type:'nav', index}`) بدل القفز للأولى. رد كل تعديل فيه زر «↶ تراجع عن هذا التعديل» (`.ff-undo-msg` → `POST restore/{السابق}`،
  يُزال بعد الاستخدام)، ورد بلا تغيير يذكر «لم يتغيّر شيء في الصفحة».
- اختبارات `FreeformScopeTests` (الشرائح العليا فقط وتجاهل السكربتات والأصناف الشبيهة، التركيب يغيّر الشريحة وحدها، فرض القالب والرفض، العنصر المعلَّم
  والشعار، وتطابق عدد الشرائح مع `template.json` في كل نماذج الشرائح الحقيقية) 256/256. Playwright (1400 و390): الشريحة الحالية 1 ثم 3 من 16 بعد التنقّل،
  الطلب يحمل `{slide, 2}` والمعاينة تبقى على 3/16، زر التراجع يستدعي `restore/1` ويختفي، «العرض كله» يرسل `all`، «اطلب من جيم» يرسل `element` بعنصر
  معلَّم واحد، بلا أخطاء وبلا تمرير أفقي. **التزام الموديل الحقيقي بالجزء (ونسبة الرفض والمحاولة الثانية) لم يُجرَّب هنا.**
- **فحص فيض النص بعد كل تعديل ✅**: `ffNavKit` يجيب `{type:'check-overflow'}` بـ`{type:'overflow', i, items}` للشريحة الظاهرة: كل عقدة نص يخرج مستطيلها عن
  الشريحة أو عن أقرب حاوية بـ`overflow` غير مرئي (بتسامح 3px × معامل التصغير)، مع تجاهل النص القصير/الأرقام الزخرفية (≤3 أحرف أو أرقام فقط — «01» مقصوصة
  عمدًا في بعض القوالب). الأم تطلب الفحص بعد آخر `nav-state` لأي رد غيّر الصفحة (`FF.overflowCheck`)، وتعرض «⚠️ النص في الشريحة n أطول من مساحتها…» بزر
  «✂️ اختصره» يرسل طلب اختصار بنطاق تلك الشريحة. فحص الإنذار الكاذب على **كل نماذج الشرائح الجاهزة (56 نموذجًا، 485 شريحة): صفر**.
- **تنبيه تغيّر عدد الشرائح ✅**: في نطاق «العرض كله» يقارن `generate` `FindSlides` قبل وبعد ويعيد `slideCount {before, after}` عند الاختلاف، والرد يعرض
  «⚠️ عدد الشرائح تغيّر من 16 إلى 15 — إن لم تطلب ذلك اضغط «تراجع»» بجوار زر التراجع.

## بلوكات البيانات في تصميم حر: رسوم وأرقام من بياناتك الفعلية (2026-11-24) — المرحلة 1 ✅ (المحرك)

- **الفكرة** (طلب المستخدم: رسوم في العرض من بياناته الفعلية وإضافة رسمة جديدة منها): بدل أن يرسم الموديل SVG بنفسه في كل مرة (شكل متفاوت،
  وتحديث يعتمد على التزامه بقراءة `JEEM_DATA`)، الرسمة في الصفحة **وصف فقط** يرسمه محرّك المنصة من نتائج الاستعلامات المسجَّلة:
  `<div data-jeem-chart='{"q":"q3","type":"bar|line|pie|donut|funnel|treemap|scatter","x":"<عمود>","y":"<عمود>|[أعمدة]","title":"…","fmt":"compact|currency|percent|number","unit":"…","stacked":true,"limit":30}'>`
  و`<span data-jeem-value="q2.<عمود>" data-fmt="…" data-agg="sum|avg|min|max|count" data-row="0">`. **الخطة**: (1) المحرك ✅، (2) «📊 رسمة من بياناتي» في
  شريط الأدوات (اختيار جدول/مقياس/تقسيم/نوع أو عنصر من لوحة محفوظة) + قسم «البيانات» في لوحة الخصائص، (3) المحادثة وربط رسوم/أرقام القوالب الموجودة.
- **`wwwroot/js/jeem-blocks.js`** (`window.JEEM_BLOCKS.render/renderChart/renderValue/spec/format`): يقرأ `window.JEEM_DATA[q].rows`، يحوّل المواصفة إلى مواصفة
  `jeem-viz.js` (`specOf`: bar/line، multi لأكثر من y، pie مع تجميع ما بعد 7 في «أخرى»، funnel، treemap، scatter) ويرسم داخل `.jb-plot` بعنوان `.jb-title`؛
  العمود بالاسم بلا حساسية للحالة وإلا أول نصي للتسميات وأول رقمي للقيم؛ الأرقام العربية والفواصل تُفهم. **الألوان من القالب**: `colors`/`data-colors` وإلا متغيّرات
  الصفحة الشائعة (`--chart-1..4`، `--primary`، `--brand`، `--accent`، `--blue`، `--navy`…) تُضبط على الحاوية كرموز المحرّك، ودرجات أفتح منها حتى أربعة ألوان
  (المحرّك يعود لألوانه الافتراضية بأقل من ثلاثة). بلا نتيجة → `.jb-empty` («لا توجد نتيجة للاستعلام q9 — حدّث البيانات»/«غير مربوط»). يعيد الرسم عند
  التحميل وتحميل الخطوط وحدث `jeem:data` (الصفحة المنشورة الحيّة)، والشريحة المخفية تُرسم عند ظهورها (ResizeObserver في المحرّك). CSS مستقل يُحقن
  (`#jeem-blocks-css`) لأن الصفحة لا ترى أنماط المنصة؛ حركة الدخول من `opacity:0` فقط (`to` كانت تلغي شفافية مساحة الخط).
- **الحقن**: المعاينة (`ffSandboxHtml`: `#ff-viz-kit` + `#ff-blocks-kit` متى وُجد `data-jeem-chart|value`) والنشر (`FreeformDataBlock.EnsureBlocksKit` قبل آخر
  `</body>`). **الحفظ** من وضع التعديل يفرّغ محتوى كل `[data-jeem-chart]` (الرسم يُعاد دائمًا) ويحذف السكربتين و`#jeem-blocks-css`. التحديث بلا موديل
  و`live-data` لا يحتاجان شيئًا جديدًا: يستبدلان `JEEM_DATA` فيُعاد الرسم.
- **الموديل**: نظام البناء (عند وجود بيانات) صار يطلب البلوكات للرسوم والأرقام من الاستعلامات بدل رسم SVG/Canvas يدويًا، بارتفاع مناسب للبلوك.
- اختبارات `FreeformBlocksTests` (الحقن مرة واحدة وقبل آخر `</body>`، والنظام يذكر البلوكات مع البيانات فقط) 258/258. Playwright (1400 و390): 4 رسوم SVG (أشرطة،
  خط زمني، حلقة بالإجمالي، سلسلتان بشرح) بلون القالب `#1B7F4B`، قيم «9.8M ر.س» و«37.4٪» و«4»، بلوك بلا استعلام يعرض السبب، تحديث `JEEM_DATA` + `jeem:data`
  يغيّر القيمة إلى «15.5M ر.س»، الحفظ من التعديل ببلوك فارغ وبلا سكربتات المنصة، بلا أخطاء وبلا تمرير أفقي. **التزام الموديل الحقيقي باستخدام البلوكات لم يُجرَّب هنا.**

### المرحلة 2 ✅ — «📊 رسمة من بياناتي» وقسم «البيانات» في لوحة الخصائص (2026-11-24)

- **الخادم** (`Controllers/FreeformController.Data.cs`، `FreeformController` صار `partial`؛ صلاحية **تعديل** التصميم، في مشروعه وبمصادره المختارة):
  - `GET /api/freeform/{id}/data/catalog` → `{tables:[{table, name, rows, columns:[{name, kind: number|date|text}]}], dashboards:[{historyId, title, widgets:[{index, title, type}]}]}`
    من `DataProfileService` (الجداول المرئية للمستخدم فقط) ومن لوحاته المحفوظة (`HistoryStore.ListAsync` المفلترة بالصلاحيات) ذات العناصر بـ`query.sql`.
  - `POST …/data/query {table, agg, measure, dimension, grain, limit | historyId, widgetIndex, preview}` → SQL حتمي من `Freeform/FreeformDataQuery.Build`
    (الجدول والأعمدة من ملف التعريف فقط، معرّفات مقتبسة دائمًا `[…]` مع تهريب `]`، التجميع sum|avg|min|max|count|count_distinct على `TRY_CONVERT(float,…)`،
    التقسيم: عمود فئة `ORDER BY 2 DESC` أو تاريخ بحبيبة day|month|quarter|year على `TRY_CONVERT(date,…)` بآخر N فترات ثم تصاعديًا، بلا تقسيم = قيمة واحدة،
    الحد 1..60 وافتراضيًا 12/24؛ الأسماء المستعارة «إجمالي X»/«عدد السجلات»…) أو SQL عنصر اللوحة المحفوظة، ثم `RunReadOnlyQueryAsync` (بوابة الصلاحيات
    والقراءة فقط نفسها). بلا `preview` يُسجَّل الاستعلام في `FreeformQueries` (موثوق من الخادم، فيُحدَّث مع «تحديث البيانات» والنشر الحيّ؛ لتصميم قديم بلا
    تسجيل تُضم استعلامات كتلة الصفحة أولًا) بمفتاح جديد لا يتعارض مع المسجَّل والكتلة و`keys` المرسلة. يعيد `{key, sql, result, rows, columns, x, y, widgetType, title}`.
- **الواجهة**: زر 📊 (`#ffd-chart`) في الشريط العائم → `ff-data-modal` (`ffdmOpen`): تبويبا «من جدول» (الجدول بعدد صفوفه، المقياس + العمود (الرقمية فقط إلا
  للعدّ)، «التقسيم حسب» مع «بلا تقسيم — رقم واحد»، والفترة للتاريخ) و«من لوحة محفوظة» (عناصر اللوحات، والنوع يُقترح من نوع العنصر)، رقائق «طريقة العرض»
  (أعمدة/خط/حلقة/قمع/شجرية/رقم واحد؛ الرقم وحده بلا تقسيم)، العنوان (تلقائي من الاختيار)، و**معاينة بنتيجة حقيقية** (`preview:true` بتأخير 350ms، بمحرّك
  `JEEM_VIZ` و`JEEM_BLOCKS.spec` المحمَّل في المنصة بلا رسم تلقائي — حارس `#app-shell` في jeem-blocks.js). «إدراج في الشريحة» يسجّل الاستعلام ويرسل للإطار
  `insert {kind: chart|value, cfg|ref, entry}`.
- **داخل الإطار** (`ffDesignKit`): `addData(entry)` يضيف النتيجة إلى كتلة `#jeem-data` (أو ينشئها مع `#jeem-data-rt` أول `<head>`) وإلى `window.JEEM_DATA` —
  فتُحفظ مع الصفحة؛ `ensureBlocks` يحمّل `jeem-viz.js`/`jeem-blocks.js` عند أول بلوك (`#ff-viz-kit`/`#ff-blocks-kit`، تُحذف عند الحفظ)؛ البلوك المُدرج حر
  (560×320 في الشريحة) أو في التدفق، والرقم بطاقة رقم كبير + عنوان. **البيانات تُضاف قبل التحديد** (وإلا قرأت لوحة الخصائص أعمدة فارغة). النقر داخل الرسمة
  يحدد البلوك نفسه، والبلوكات مستثناة من تحرير النص (`LIVE` في عدّة النص) لأنها تُرسم من المواصفة.
- **لوحة الخصائص**: قسم «البيانات» للرسمة (النوع، عمود التسميات، عمود القيم من أعمدة النتيجة، العنوان، التنسيق) و«القيمة من البيانات» للرقم (العمود، التجميع،
  التنسيق) → `chart-cfg`/`value-cfg` مع تراجع، وزر «📊 تغيير مصدر البيانات…» يفتح النافذة بوضع الاستبدال.
- اختبارات `FreeformDataQueryTests` (مجمّع/زمني/قيمة واحدة/تهريب، ورفض الجدول والأعمدة والتجميع غير المعروفة) 260/260. Playwright (1400 و390) بخادم وهمي: المعاينة
  3 أشرطة و«3 صف من بياناتك الفعلية» والعنوان التلقائي، التاريخ يُظهر الفترة والخط يُعاين، الإدراج يسجّل ويضع البلوك برسمه و`#jeem-data` فيه q1، لوحة الخصائص
  بأعمدة النتيجة، التحويل إلى حلقة ثم التراجع، رقم واحد «9.9M»، عنصر لوحة محفوظة بنوع قمع، الحفظ: بلوكات فارغة وكتلة بثلاثة مفاتيح وبلا سكربتات المنصة، وإعادة
  الرسم بعد الحفظ ترسمها؛ بلا أخطاء وبلا تمرير أفقي. **على SQL Server حقيقي لم يُجرَّب** (صياغة التاريخ والتجميع على أعمدة نصية).
### المرحلة 3 ✅ — ربط رسوم وأرقام القالب الموجودة + تحقق بلوكات الموديل (2026-11-24)

- **الربط من وضع التعديل** (`ffDesignKit`): `info()` يضيف `bind` لعنصر محدد ليس بلوكًا: `numHost` (عنصر بلا أبناء نصه رقم ≤24 حرفًا بعد حذف
  العملات/الوحدات/الرموز) ← `{kind:'value', text, fmt}`، وإلا `chartHost` (حتى 5 مستويات لأعلى حتى الشريحة: `canvas`، أو صنف chart/graph/plot/donut/pie/gauge/bars،
  أو `svg` فيه ≥3 أشكال ونص؛ يُستبعد `.deco` وما ≥80٪ من الشريحة وما أصغر من 90×60) ← `{kind:'chart', w, h}`. لوحة الخصائص: قسم «ربط ببياناتك» بزر
  «🔗 اربط…» → `ffdmOpen('bind')` (`FFDM.bind`): للرقم «التقسيم» معطَّل و«رقم واحد» فقط، وللرسمة يبدأ بأول تقسيم و«رقم واحد» ممنوع (`ffdmBindPreset`).
  «ربط» يسجّل الاستعلام كالمعتاد ثم `op:'bind'`: **الرقم** يأخذ `data-jeem-value` + `data-fmt` (نسبة/عملة ر.س/مختصر من نصه) ورمز العملة الأصلي
  `data-prefix` («$3.5B») أو `data-unit` («3.5B$») — `jeem-blocks.js` صار يقرأ `data-prefix`، ولوحة الخصائص فيها «قبل الرقم/بعد الرقم»؛ **الرسمة**
  تُستبدل ببلوك حر داخل حاوية الأصل نفسها بإحداثياته ومقاسه بوحدات CSS الأصلية (`scaleOf`: من أقرب عنصر HTML له `offsetWidth`، لأن القالب إطار ثابت
  مصغَّر بـ transform) وبألوان أشكاله (`colorsOf` ← `cfg.colors`)، **والأصل يُخفى لا يُحذف** (`data-jeem-replaced` + `display:none !important`) لأن سكربت
  القالب يرسم فيه عند التحميل. التراجع يعيد كل شيء. `ffRebrand` يعيد تلوين ألوان `data-jeem-chart`.
- **تحقق بلوكات الموديل** (`Freeform/FreeformBlockValidator.cs`): `Validate(html, queries)` (خارج السكربتات، مواصفة مرمّزة HTML مقبولة): JSON صالح، نوع من
  `ChartTypes`، `q` نتيجة مسجَّلة، x/y وأعمدة `qN.col` موجودة في صفّها الأول بلا حساسية لحالة الأحرف (نتيجة بلا صفوف لا تُفحص أعمدتها). في
  `GenerateFragmentAsync` المشاكل تُعاد للموديل في المحاولة الثانية ثم يُقبل الجزء مع «⚠️ تنبيه» في الرد؛ في الصفحة كاملة تُلحق بالرد. نداء الجزء
  يتلقى `Describe(...)` (المفاتيح المسجَّلة وأعمدتها وعدد صفوفها) و`FragmentRules` تسمح ببلوكات البيانات مع style للمقاس والموضع فقط. ذيل نتيجة
  `query_data` يذكر المفتاح للبلوك. اختبارات `FreeformBlockValidatorTests` 263/263.
- تحقق Playwright على `sl-ai-business-plan` الشريحة 12 (1400 و390): «$3.5B» → `$9.9M` ثم «بعد الرقم: ر.س» → «9.9M ر.س»، `svg#c12` → بلوك في المكان والمقاس
  نفسيهما (374×181 و180×87 على الشاشة) بألوان القالب الثلاثة، التراجع يعيد الأصل، والحفظ يحمل `data-jeem-value` والبلوك والأصل المخفي ومفاتيح البيانات؛
  بلا أخطاء JS وبلا تمرير أفقي. **التزام الموديل الحقيقي بالبلوكات ونسبة التصحيح لم يُجرَّبا هنا.** قيد واعٍ: نتيجة استعلام ربطٍ تُرُوجع عنه تبقى في كتلة
  البيانات (تُحدَّث بلا حاجة) — لا تُحذف آليًا لأن سكربت الصفحة قد يقرؤها.
- **علّة أبلغ عنها المستخدم** («استبدل الرسومات الموجودة بالرسومات من ملف المصدر المرفق» بنطاق الشريحة والمصدر Opportunities مختار ← الموديل ردّ
  «ملف المصدر غير متاح، أرسله»): النظام لم يربط كلمة «المصدر» بالجداول المختارة. الآن `FreeformBuilder.SourcesNote` (مع البيانات: «المصدر/ملف
  المصدر/الملف المرفق/البيانات = هذه الجداول، استعلم منها ولا تطلب الملف») و`NoDataNote` (بلا بيانات: لا اختلاق، وأرشده لـ«🗄️ المصادر» أو «الملفات»)،
  و`ReplaceChartRule`: رسمة القالب (svg/canvas يرسمها سكربت الصفحة بالمعرّف) **لا تُحذف**؛ تأخذ `data-jeem-replaced` (و`jeem-blocks.js` صار يخفيه
  بـ`[data-jeem-replaced]{display:none!important}`) ويُوضع بعدها بلوك بالأصناف نفسها فيأخذ موضعها من أنماط القالب. نداء الجزء يتلقى
  `FreeformScope.ChartElements(fragment)` («svg#c12.chart»، بلا الزخارف والمستبدَلة والبلوكات). تحقق Playwright على الشريحة 12: الأصل مخفي، البلوك
  بثلاثة أشرطة في مكانه، التنقّل يعمل، صفر أخطاء. اختبارات `FreeformSourceReferenceTests` 265/265. **رد الموديل الحقيقي على الطلب نفسه لم يُجرَّب هنا.**
- **«من لوحة محفوظة» بقائمة اللوحات و«كما في اللوحة»** (طلب المستخدم بصورة: القائمة الطويلة لكل اللوحات صعبة، والرسمة يجب أن تظهر كما في اللوحة):
  `#ffdm-dash-pick` قائمة منسدلة باللوحات (العنوان + عدد العناصر) ثم عناصر اللوحة المختارة بطاقات `.ffdm-wi` (العنوان + نوعه بالعربية `FFDM_WTYPE_AR`).
  نوع العرض الجديد `asis` «كما في اللوحة» (في تبويب اللوحة فقط، ويُختار تلقائيًا عند اختيار عنصر؛ لا يظهر لربط رقم): الخادم صار يعيد مع نتيجة عنصر
  اللوحة `widget {xKey, yKey, series, stacked, areaFill, centerLabel}`، و`ffdmAsIs(d)` يحوّله إلى مواصفة بلوك تُرسم بمحرّك اللوحات نفسه (`jeem-viz`):
  السلاسل المتعددة بأسمائها (`cfg.labels`) والتكديس، kpi → رقم، table/progress-table → **بلوك جدول جديد** (`type:"table"` في `jeem-blocks.js`
  `tableOf`: الأعمدة من `cols` أو كلها، حتى `limit` صفًا، أرقام منسّقة؛ مضاف لـ`ChartTypes` في المدقّق ولوثائق الموديل ولقائمة النوع في لوحة الخصائص)،
  والأنواع بلا مقابل (مراحل/مقياس…) بأقرب شكل مع تنبيه في سطر الحالة. **علّة أُصلحت**: تبديل التبويب كان يُبقي معاينة التبويب الآخر وعدد صفوفه
  («4 صف» مع «اختر مصدر البيانات») — `ffdmSetMode` والطلب بلا مصدر يفرّغان المعاينة والحالة ويلغيان الطلب الجاري (`++FFDM.seq`). تحقق Playwright
  (1400 و390): لوحتان في القائمة، عنصر مكدّس بسلسلتين وشرح بأسمائهما، دائري، مؤشر «1.2M»، جدول بثلاثة صفوف، مراحل بتنبيه، التبديل لأعمدة والعودة،
  الإدراج يضع بلوك جدول مرسومًا، وتبويب الجدول بلا «كما في اللوحة»؛ بلا أخطاء JS. 265/265.
- **الألوان: «ألوان العرض» أو «ألوان اللوحة»** (طلب المستخدم): صف «الألوان» في نافذة البيانات (`#ffdm-colors`، `FFDM.pal`؛ مخفي للرقم الواحد).
  «ألوان العرض» (الافتراضي) = لا ألوان في المواصفة فتتبع الصفحة والهوية — والمعاينة تعرضها فعلًا: النافذة تطلب من الإطار `op:'palette'`
  (`d-palette`: ألوان رسمة القالب عند الربط `colorsOf`، وإلا `JEEM_BLOCKS.palette` للشريحة) وتضعها على `--chart-1..4` للمعاينة (`ffdmPreviewPal`).
  «ألوان اللوحة» = `FFDM_DASH_PAL` (رموز `--chart-1..4` الفاتحة في tokens.css) تُثبَّت في المواصفة `colors` + `"palette":"dashboard"`، و`ffRebrand`
  يتخطّاها فلا تغيّرها الهوية. لوحة الخصائص فيها قائمة «الألوان» للتبديل بعد الإدراج (تحذف `colors/palette` للعودة لألوان العرض). تحقق Playwright
  (1400 و390): المعاينة بألوان القالب (#7532BF) ثم بألوان اللوحة (#127DBD/#00BAB3)، الإدراج يحفظ `palette:dashboard`، التبديل من الخصائص يعيد ألوان
  القالب، والرقم الواحد بلا صف الألوان؛ بلا أخطاء.
- **علّة أبلغ عنها المستخدم: الرسمة المضافة تظهر في المحرر ولا تظهر في «العرض»**: الصفحة المحفوظة لا تحمل `jeem-viz.js`/`jeem-blocks.js`
  (الحفظ من وضع التعديل يحذف سكربتات المنصة، والمعاينة تحقنها في `ffSandboxHtml` والنشر في الخادم بـ`EnsureBlocksKit`)، لكن «فتح في نافذة»
  والتنزيل و«PDF» كانت تستخدم الصفحة المحفوظة كما هي فتظهر البلوكات فارغة. الآن `ffWithRuntimeKits(html, kind)` في app.js تضيف محرّك الرسوم
  وراسم البلوكات (وشريط المصغّرات للشرائح) لهذه النسخ الثلاث، والتنزيل صار بروابط مطلقة إلى المنصة كالنافذة. الرابط المنشور يحتاج «تحديث
  النشر» ليعرض الإصدار الجديد. تحقق Playwright (1400 و390): رسمة على الشريحة 7 ← حفظ ← المعاينة بعد الحفظ والنافذة المستقلة ترسمان SVG.
- **قائمة «🔄 تحديث البيانات» متداخلة** (علّة أبلغ عنها المستخدم بصورة): بنودها بعنوان وشرح، والارتفاع الثابت 34px لـ`.dropdown-item` كان يقصّها فيطفو
  الشرح فوق البند التالي ويخرج آخرها من القائمة. الآن `#ff-refresh-panel .dropdown-item` بارتفاع تلقائي والعنوان والشرح سطران (بلا «—»)، ومربع «تحديث
  تلقائي» بجوار نصّيه؛ وعلى ≤640px القائمة `fixed` بعرض الشاشة تحت الزر (كانت تخرج 63px من حافة الشاشة).
- **تبويب ثالث «من المكتبة» في نافذة البيانات** (طلب المستخدم: كما في «إضافة عناصر» باللوحة): رقائق «عناصر جاهزة | مكتبة المؤشرات | عناصر خام» + بحث
  + تصنيف المؤشرات + قائمة اختيار (60 ثم «عرض المزيد»)؛ القوائم من `awItems(o)` نفسها (صارت تقبل حالة غير `AW`) وجسم الطلب من `awItemBody`
  (مُستخرَج من `awAddSelected`). **العنصر الجاهز والمؤشر وصفٌ بلا أعمدة فيحتاج الموديل**: بعد الاختيار تعرض المعاينة شكله بأرقام توضيحية
  (`awPeekHtml`) وزر «🪄 ابنِه من بياناتي» (لا بناء تلقائي) → `POST /api/freeform/{id}/data/build` (`FreeformDataBuildRequest {ref,title,type,
  prompt,lang}`، صلاحية تعديل، مصادر التصميم): `TemplatePromptService.ResolveAsync` ثم `StagedTemplateBuilder.BuildOneAsync` (نداء موديل واحد)؛
  العنصر المبني يُحفظ **في ذاكرة الخادم** 30 دقيقة (`BuiltWidgets` بمفتاح المستخدم|التصميم|المعرّف) ويُعاد `buildId` فقط، أو `reason` صادق إن تعذّر
  (`noData`). ثم `data/query {buildId}` يعامله كعنصر لوحة محفوظة (SQL من الذاكرة لا من المتصفح، «كما في اللوحة» افتراضيًا، التسجيل في
  `FreeformQueries` عند الإدراج) — فالموديل لا يُستدعى عند المعاينة ولا الإدراج ولا «تحديث البيانات». **العنصر الخام بلا موديل**: هو «من جدول»
  نفسه، فبطاقته تنقل إليه بطريقة العرض المقابلة وأول عمود مناسب (تاريخ للاتجاه). `ffdmW()` = وضع اللوحة أو المكتبة. تحقق Playwright بخادم وهمي
  (1400 و390): البطاقتان، الشكل قبل البناء والزر، انتظار بشعار جيم، المعاينة 4 أشرطة «كما في اللوحة»، الإدراج بـ`buildId` وبلوك مرسوم، سبب
  الرفض للمؤشر غير الممكن، المكتبة 60 من 3,839 و38 تصنيفًا والبحث، جسم `kpi`، والخام ينقل إلى «من جدول» بخط على عمود التاريخ؛ بلا أخطاء. 265/265.
  **البناء الحي بالموديل لم يُجرَّب هنا.**
- **زر «ربط» معطّل بلا سبب واضح** (سؤال المستخدم بصورة): ربط رسمة قالب بمؤشر من المكتبة يعيد رقمًا واحدًا، والرقم لا يحل محل رسمة فيُعطَّل الزر عمدًا،
  لكن السبب كان سطرًا رماديًا صغيرًا. الآن: (1) عند ربط رسمة، المؤشر يُبنى **اتجاهًا شهريًا تلقائيًا** (`trend:true` في `data/build` → النوع line، تعليمات
  «قيمته لكل شهر آخر 12 شهرًا» تُلحق بالموجز، ومسودة SQL المكتبة للرقم الواحد لا تُمرَّر)، وشاشة ما قبل البناء تذكر ذلك؛ (2) إن عاد رقم واحد رغم ذلك، السبب
  في صندوق تنبيه `#ffdm-status.warn` («⚠️ «ربط» معطّل: …») وزر «📈 ابنِه اتجاهًا عبر الزمن» داخل المعاينة. تحقق Playwright (1400 و390): البناء الآلي
  بـ`trend` يفعّل «ربط» برسمة خط، الرقم الواحد يعطّل بالسبب والزر، الزر يعيد البناء ويفعّل الربط، والربط يضع بلوك خط ويخفي `svg#c12`. 265/265.

## الصفحة الرئيسية للمنصة `wwwroot/home.html` (2026-11-25) ✅

- **القرار** (طلب المستخدم): صفحة رئيسية بأسلوب العرض الاستراتيجي للإدارة العليا، بالعربية الفصحى والإنجليزية، تظهر أول ما يُفتح النظام وفيها
  زر «تسجيل الدخول». المنتجات المعروضة هي أنواع «تصميم حر» الستة فقط، كل نوع منتج مستقل بقوالبه.
- **التوجيه** (Program.cs): أُزيل `UseDefaultFiles`؛ `MapGet("/")`: سلسلة استعلام (روابط `?share=`/`?embed=1&pub=` القديمة) أو مستخدم مسجَّل →
  التطبيق (`SpaIndex.Result`)، وإلا `home.html` (`HomePage`، `no-cache`). `/home` الصفحة دائمًا، و`/app` التطبيق دائمًا (شاشة الدخول/اختيار
  المنظمة لغير المسجَّل) — أزرار الدخول تشير إليه. `/o/{slug}` و`/d/…` و`/p/…` كما هي. «مش منظمتك؟» في شاشة الدخول صار يوجّه إلى `/app`،
  والخروج إلى `/` (الصفحة الرئيسية). **قرار افتراضي (لم يُحسم صراحة)**: المسجَّل يذهب إلى التطبيق مباشرة.
- **الصفحة**: مستقلة تمامًا (لا app.js ولا jeem.css)، خط Tanseek وألوان الهوية، أقسام: الافتتاحية، التحدي، الحل بثلاث خطوات، المنتجات (تبويبات
  `role=tablist` بلوحة المفاتيح ولقطة وقيمة ومثال وعدد القوالب ومزايا)، قالب لكل شيء، ما يميّزنا، الحوكمة (قسم داكن)، الأثر، الختام. النصوص في
  كائن `T.ar/T.en` وعناصر `data-i`/`data-i-html`/`data-i-aria`/`data-i-alt`؛ التبديل يغيّر `lang/dir` والعنوان واللقطات ويُحفظ في localStorage
  `jeemHomeLang`. الأعداد من الكتالوج الفعلي: مستندات 6، شرائح 63 (6 + «الأزرق المؤسسي» + 56 مجلدًا)، تصاميم 6، لوحات 6 + كتالوج 240، حركة 5، لوحات
  المتابعة كتالوج 240 منها 22 تفاعلية؛ «+320 قالبًا» و«+3,800 مؤشر»؛ زمن «25 ثانية» من القياس الحقيقي الموثّق أعلاه مع ملاحظته. **عند تغيّر
  الكتالوج تُحدَّث الأعداد في `home.html`.** ظهور تدريجي للأقسام فقط حين يعمل `IntersectionObserver` (صنف `js-reveal`)، ويُلغى مع
  `prefers-reduced-motion` وفي الطباعة.
- **اللقطات** `wwwroot/img/home/<kind>-<ar|en>.jpg` (لوحات المتابعة عربية فقط): مولَّدة بسكربت Playwright في scratchpad (`home/shots.js`) من
  صفحات المعرض التوضيحية (`JEEM_FF_DEMO`)، ونموذج شرائح جاهز (`sl-ai-business-plan`)، ومحرّك معرض اللوحات (`JR.mount` على `pl-sales-pipeline`) —
  أرقام توضيحية فقط، بلا بيانات عملاء.
- تحقق Playwright (1440 و390 وتقليل الحركة): الاتجاه والعنوان، 6 تبويبات و3 أزرار دخول إلى `/app`، التبديل للإنجليزية بلا نص عربي متبقٍّ وبلقطات
  إنجليزية، حفظ اللغة بعد إعادة التحميل، لوحة المفاتيح على التبويبات، صفر صور مكسورة وصفر أخطاء JS وبلا تمرير أفقي، وصفر حركات مع تقليل الحركة.
  **التوجيه على الخادم الحقيقي لم يُجرَّب هنا** (يحتاج SQL Server) — `dotnet build` ناجح.


### تحديث الصفحة الرئيسية: «الجديد في جيم» وتطبيق الجوال (2026-12-09) ✅

- بطلب المستخدم أُضيف إلى `home.html` قبل «ما يميّزنا» قسمان (مع روابطهما في الشريط العلوي): **«الجديد في جيم»** (`#new`، 6 بطاقات `.newgrid`
  بشارة «جديد»: صفحة بيانات لكل لوحة، الأنظمة الخارجية (21)، العرض المباشر وTeams/Zoom، البريد والإرسال المجدول، التصدير بالتصميم، اللوحات المنشورة
  بالفلاتر والتغيّر والتوقّع) و**«تطبيق جيم للجوال»** (`#mobile`: نص ونقاط وزر `/m/`، وجوالان مرسومان بـCSS `.phone` بصورتين). نصوصهما في `T.ar/T.en`
  (`nw*`, `n1t…n6d`, `mb*`). «تصميم حر» في النصوص صار «التصاميم» (اسم الصفحة الجديد).
- الصور `img/home/mobile-home-{ar,en}.jpg` و`mobile-viewer-ar.jpg` (585×996) لُقطت بـPlaywright (iPhone 13) من تطبيق الجوال على الخادم المحلي بقائمة
  منتقاة وأسماء مشاركين مختلَقة (`scratchpad/home/mshots.js`)؛ اللوحة في الصورة «تحليلات إدارة المشاريع» على ملفات تجربة توضيحية. صورة العارض عربية
  في اللغتين (محتوى اللوحة عربي). **في تطبيق الجوال** عنوان القائمة الإنجليزي كان «For Review» فصار «Published Designs» (وعامل الخدمة `jeem-m-v5`).
- تحقق Playwright (1440/390/820، عربي وإنجليزي، تقليل الحركة): 6 بطاقات، الصور محمّلة، لا نص عربي في القسمين بالإنجليزية، بلا أخطاء ولا تمرير أفقي.
  درس: «و» العربية الملاصقة لاسم إنجليزي («وZoom») تكسر اتجاه السطر — افصل بفواصل أو «أو».

## تصاميم حر كمصدر بيانات: سجلات الإدخال `jeem.records` (2026-11-25) — المرحلة 1 ✅

- **الطلب**: صفحات تصميم حر التي فيها إدخال (نماذج، طلبات، استبيانات) تصير مصدر بيانات تُبنى عليه لوحات المتابعة. **قرار المستخدم**:
  الإدخال في الرابط المنشور لأعضاء المنظمة افتراضيًا، ويُفتح للعامة لكل تصميم وحده. الخطة: (1) مخزن سجلات وواجهة الصفحة ✅،
  (2) جدول SQL في مخطط المشروع يظهر في «المصادر» وطبقة المعنى ولوحة عليه، (3) تعليم الموديل + قوالب إدخال + «اعمل لوحة من بيانات هذا التصميم».
- **لماذا لا `jeem.store`**: قيمة واحدة لكل مفتاح (≤256KB) فيتعارض المُدخلون المتزامنون، وقبل النشر في localStorage المتصفح فقط.
- **المخزن** `Freeform/FreeformRecordStore.cs`: جدول `dbo.FreeformRecords(Id IDENTITY, DesignId, Collection, Json, CreatedByUserId, CreatedByName,
  AnonId, CreatedAt, UpdatedAt, UpdatedByName)` بفهرس (DesignId, Collection, Id). **بمعرّف التصميم لا العرض** فالمحرر والنافذة والرابط المنشور
  يتشاركونها منذ البداية. الحدود: مجموعة `[حروف أي لغة/أرقام/_.-]{1,60}`، ≤20 مجموعة و≤50,000 سجل لكل تصميم، السجل كائن JSON ≤32KB و≤100 حقل.
  `Merge` للتعديل الجزئي (null يحذف الحقل). تُحذف مع التصميم.
- **السياسة**: عمود `FreeformDesigns.RecordsPolicy` (`members` افتراضيًا للقائم والجديد، أو `public`)، `PUT /api/freeform/{id}/records-policy` لصاحبه.
  **القواعد** `FreeformRecordAccess` (نقية، مختبَرة): داخل المنصة يُدخل كل من يرى التصميم؛ في الرابط: members = مسجَّل من منظمة التصميم (وإلا 401/403)،
  public = أي أحد. القراءة: العضو والمدير يريان الكل، والزائر سجلاته فقط (بمعرّفه المجهول). التعديل/الحذف: صاحب السجل أو المدير (من يملك تعديل
  التصميم: صاحبه، المسؤول، مشاركة بالتعديل). **الزائر المجهول**: `presentation.html` يولّد `jeem.anon` (32 hex في localStorage) ويرسله بترويسة
  `X-Jeem-Anon` (`NormalizeAnon` يقبل 16–64 hex/شرطة). حد الإدخال (`FreeformRecordsService`، `RateLimiter` المساعد): 60/10 دقائق للزائر، 300 للمسجَّل،
  3000/ساعة للتصميم → 429.
- **API**: داخل المنصة `GET /api/freeform/{id}/records` (المجموعات بأعدادها + السياسة + `manager`)، `GET|POST …/records/{collection}`
  (`?limit≤1000&order=desc&after=&mine=true` → `{items, total, hasMore, next, onlyOwn}`)، `PUT|DELETE …/records/{collection}/{rowId}` (`{data, replace}`)،
  `GET …/records/{collection}/export.csv` (للمدير، UTF-8 بـBOM، أعمدة = اتحاد الحقول + أدخله/التاريخ). والرابط المنشور بالمسارات نفسها تحت
  `/api/presentations/{id}` و`by/{org}/{slug}` (`[AllowAnonymous]`، يحلّ التصميم من `SourceKind=freeform`/`SourceId`، وإلا 400 `no_records`)؛
  `/access` صار يعيد `records {policy, canAdd, seesAll}`. الحقل في كل سجل: `{id, data, createdAt, createdBy, updatedAt, mine, canChange}`.
- **الجسر** (`jeem-page.js`): `jeem.records(name)` → `add(fields)`, `list({limit, order, after, mine})`, `all()` (يجمع الصفحات), `update(id, fields, {replace})`,
  `remove(id)`, `watch(fn, ms)` (استطلاع ≥10 ث). رسائل `rec-list/rec-add/rec-update/rec-remove` تجيبها: `presentation.html` (بالترويسة المجهولة)،
  ومعاينة المحرر `ffRecordsCall` في app.js (واجهة التصميم دائمًا، منشورًا أو لا؛ المصغّرات قراءة فقط)، والنافذة المستقلة (`meta jeem-design` → واجهة
  التصميم مباشرة)، وخارج المنصة مصفوفة في localStorage بالعقد نفسه.
- **الواجهة**: زر «📝 السجلات» في شريط أدوات التصميم بعدّاد (`#ff-records-count`) يفتح `ff-rec-modal`: سياسة الإدخال (لصاحبه، مع تأكيد قبل الفتح للعامة
  ورسالة في المحادثة)، رقائق المجموعات بأعدادها، جدول أحدث 500 سجل بالحقول والمُدخِل والتاريخ وحذف لمن يحق له، تحديث، وتنزيل CSV. حالة فارغة
  تشرح `jeem.records` وما يُطلب من جيم. Escape على المستند (بعد `confirm` يعود التركيز إلى body).
- تحقق: `FreeformRecordsTests` (السياسة الافتراضية والعامة، الرؤية، الملكية بالمستخدم والمعرّف المجهول، التحقق، الدمج، CSV) 271/271. Playwright (1400 و390)
  بخادم وهمي بالقواعد نفسها: صفحة نموذج تضيف سجلين من المعاينة وتعرضهما، العدّاد ٢، النافذة بالمجموعة والجدول وCSV، الحذف، تغيير السياسة يرسل PUT،
  Escape يغلق؛ الرابط المنشور لزائر: members → «sign_in_required» داخل الصفحة، public → الإضافة بترويسة `X-Jeem-Anon` و«طلباتك فقط»؛ بلا أخطاء JS وبلا
  تمرير أفقي. **على SQL Server والرابط الحقيقي لم يُجرَّب هنا.**

### استمارات جاهزة من StaticForms: 82 نموذج «تصميم» تحفظ في جيم (2026-12-15) ✅

- **الطلب**: ملف المستخدم `StaticForms_Templates.zip` (82 صفحة نموذج HTML بالإنجليزية ترسل إلى `api.staticforms.dev`) يدخل نماذج نوع «تصميم»
  ويحفظ عندنا. صارت مجلدات `wwwroot/templates/freeform/fm-<اسم>/` (**المفاتيح لا يُعاد تسميتها**) بـ`template.json` (`kind: design`، تصنيف جديد
  **`forms`** «النماذج والاستمارات» في `FreeformFolderTemplates.Categories` و`FF_EXTRA_CATS`) و`en.html` (الأصل بلا مفتاح StaticForms ولا action ولا
  حقل الطُعم) و`ar.html` (ترجمة فصحى 582 نصًّا، `dir="rtl"`، خط Tajawal، Bootstrap RTL؛ المبالغ بالريال). الأقسام = تسميات الحقول. التحويل بسكربت
  في scratchpad الجلسة (`sf/tools/convert.py` + `names.py`) — لا يُرفع.
- **الحفظ** `wwwroot/js/jeem-forms.js` (بعد `jeem-page.js`): يربط كل `<form data-jeem-form="<مجموعة>">`، يمنع الإرسال العادي ويتحقق
  (`reportValidity`)، ثم `jeem.records(<المجموعة>).add(...)` — مفتاح كل حقل نص تسميته الظاهر (`data-field` يغلب؛ مجموعة الخيارات بتسمية الـ fieldset
  أو التسمية السابقة؛ مربع موافقة مفرد ← نعم/لا)، والقيمة نص الخيار الظاهر لا قيمته الداخلية، و`number` والخيارات الرقمية أرقام؛ حقل `file` يُرفع
  بـ`jeem.files(<المجموعة>)` ويُحفظ اسمه. صندوق حالة (أيقونة+نص، `role=status`) ورسائل لأكواد الأخطاء؛ لا يُرسل في وضع التعديل. اسم المجموعة
  بشرطات سفلية (قيد `jeem.records`: بلا مسافات). نماذج التواصل التسعة لكل منها مجموعتها (`رسائل_التواصل`، `رسائل_تواصل_داكن`، `رسائل_تواصل_Bootstrap`…؛
  بالإنجليزية `contact_*_messages`)، ونموذجا التوظيف يتشاركان `طلبات_التوظيف`. أي صفحة بنموذج تستطيع استخدام الآلية نفسها.
- تحقق: `FreeformFormTemplateTests` (82 نموذجًا، لا StaticForms ولا action، اسم مجموعة صالح، ترتيب السكربتين، RTL) 533/533؛ السجل «323 loaded, 0 rejected»؛
  Playwright: كل الصفحات الـ328 (82 × عربي/إنجليزي × 1280/390) بلا أخطاء JS ولا تمرير أفقي وكل مفاتيح السجل تسميات مقروءة؛ ومن المعرض حتى الإرسال
  (NPS، رفع ملف، Bootstrap؛ 1400 عربي/إنجليزي و390): السجل محفوظ بأعمدته («درجة التوصية»: 9) والملف مرفوع. `home.html`: التصاميم 92، المجموع «+570».

### استمارات Formbold (35) وColorlib (30) — نوع «تصميم»، تصنيف «النماذج والاستمارات» (2026-12-15) ✅

- **الطلب**: ملفا المستخدم `Formbold_Templates.zip` و`Colorlib_HTML_Form_Templates.zip` تُضاف كما أُضيفت StaticForms. المفاتيح `fm-fb-*` و`fm-cl-*`
  (**لا يُعاد تسميتها**)، ولكل نموذج مجموعة سجلات مستقلة. أدوات التحويل في scratchpad الجلسة (`f2/tools/base2.py` + `final2.py` + `names2.py` + `rtlcss.py`) — لا تُرفع.
- **Formbold**: صفحة Tailwind (CDN المتصفح) بلا `action` ولا سكربت `sendHeight` ولا خط مكسور، مغلّفة ببطاقة وعنوان، وأصناف الاتجاه صارت منطقية
  (`ml-`→`ms-`…) فتصح في RTL؛ `form.submit()` في متعدد الخطوات صار `requestSubmit()` (وإلا لا يمر الحفظ)، واختيار «نعم/لا» في خطوته الأخيرة يُحفظ في حقل `confirm`.
  نموذج رفع الملف حُذفت منه كتلتا «ملف مرفوع» الوهميتان.
- **Colorlib**: كل نموذج له CSS وسكربت وخطوط وصور خاصة في `assets/` بمسار مطلق؛ العربية `style.rtl.css` (مرآة آلية لـ left/right والهوامش والزوايا
  والتدرّجات) و`snippet.ar.js` (نصوص السكربت مترجمة بوكلاء مع جمع عربي صحيح) وخط Tajawal مفروض. عبارة «Demo — nothing is sent» استُبدلت.
  سكربت النموذج يتحقق ويعرض شاشة النجاح بنفسه، فأُضيف إلى `jeem-forms.js` **وضع المراقبة** `data-jeem-mode="observe"`: تُلتقط القيم لحظة الإرسال
  (طور الالتقاط) وتُحفظ حين تظهر `data-jeem-success` (افتراضيًا `[data-success]`) أو يختفي النموذج؛ الإرسال الأحدث يحل محل السابق (متعدد الخطوات)،
  والخطأ يظهر داخل شاشة النجاح.
- **إصلاحات في `jeem-forms.js` يستفيد منها الكل**: `form.elements` يضم `fieldset` بمعرّف فكان `collect` ينهار (`value.trim`)؛ `data-field` الفارغة
  (يستخدمها Colorlib حاوياتٍ) لا تُعد اسمًا، والاسم الصريح الجديد `data-jeem-field` (يغلب `data-field`)؛ سؤال مجموعة الخيارات يُقرأ من الإخوة السابقين
  حتى خمسة مستويات (وتسمية `for` تشير لعنصر غير موجود مقبولة)؛ «(اختياري)/Optional» في آخر التسمية تُحذف من اسم العمود.
- تحقق: 260 تحميل صفحة (65 × عربي/إنجليزي × 1280/390) بملء آلي وإرسال وحدث `jeem:submitted` — كلها مرّت بلا أخطاء JS ولا تمرير أفقي، وأسماء الأعمدة
  مقروءة؛ الـ82 القديمة 328/328 بلا تراجع؛ السجل «388 loaded, 0 rejected»؛ ومن المعرض حتى السجل في القاعدة (fm-fb-contact وfm-cl-survey-nps، 1400 عربي/إنجليزي و390).
  **قيود**: ترجمة نصوص سكربتات Colorlib آلية بوكلاء (قد تبقى عبارة إنجليزية في رسالة خطأ نادرة)؛ نموذج يدير ملفاته في قائمة خاصة (portfolio) قد لا تصل ملفاته للحفظ.

### تصنيفات معرض نوع «تصميم»: مجموعات الاستمارات (2026-12-15) ✅

- بطلب المستخدم (صورة تصنيفات StaticForms): معرض نوع «تصميم» صار يعرض 20 تصنيفًا فرعيًا بدل التصنيفات العامة («النماذج والاستمارات» 147،
  الإدارة 1…): نماذج التواصل، الآراء والتقييمات، البريد والنشرات، التسجيل والاشتراك، الاستبيانات، الفعاليات، التوظيف، الدعم، الحجوزات، المبيعات،
  الطلبات والمدفوعات، رفع الملفات، التعليم، الموارد البشرية، الموافقات، العقارات، استمارات الاستقبال، التقييم، أنماط وأطر، وصفحات ومواقع تفاعلية.
- الحقل `group` في `template.json` (اختياري، يُتحقق من `FreeformFolderTemplates.FormGroups` — **المفاتيح لا يُعاد تسميتها**) و`FreeformTemplate.Group`؛
  نماذج «تصميم» المكتوبة في الكود مجموعاتها في `FreeformTemplates.BuiltinGroups`. `category` يبقى `forms` كما هو. الواجهة: `FF_FORM_GROUPS`
  (الأسماء والأيقونات) و`ffGalCatOf(t)` في app.js (المجموعة في نوع «تصميم» وإلا التصنيف). مجموعات StaticForms من مجلدات الملف الأصلي، وFormbold/Colorlib
  بالتقابل. **نموذج «تصميم» جديد يأخذ `group`** (اختبار `DesignTemplates_AllHaveKnownGroup`). تحقق Playwright (1400 عربي/إنجليزي، 390): 21 بندًا بأعدادها،
  التصفية، وباقي الأنواع بتصنيفاتها القديمة، بلا أخطاء ولا تمرير أفقي. 534/534.

### استمارات SurveyMonkey (176) بتصميم جيم الخاص (2026-12-15) ✅

- **الطلب**: ملف المستخدم `SurveyMonkey_Form_Templates.zip` (176 صفحة بلا سكربتات) — «خذ منها بياناتها وضع لها تصميمًا جذابًا من عندك». أُخذت
  **الأسئلة فقط** (العناوين، الأقسام، الملاحظات، الحقول والخيارات؛ حُذفت روابط SurveyMonkey وملاحظاته القانونية) بمحلّل في scratchpad الجلسة
  (`sm/tools/parse.py`) وترجمها 8 وكلاء بالتوازي إلى الفصحى (2,681 نصًا؛ بعض التكييف للجمهور السعودي: ر.س، السعودية بدل الولايات المتحدة، مشروبات
  بلا كحول، سم/كجم)، ثم مولّد واحد (`sm/tools/render.py` — لا يُرفع) يكتب `wwwroot/templates/freeform/fm-sm-<slug>/` (**المفاتيح لا يُعاد تسميتها**):
  `template.json` (`kind: design`، `category: forms`، `group`) و`ar.html`/`en.html`.
- **التصميم** (CSS مضمّن في كل صفحة، لون مميز لكل مجموعة يحقق تباين 4.5 مع الأبيض): خلفية متدرجة بنقاط، لوحة جانبية ثابتة (أيقونة المجموعة، اسمها،
  العنوان، الوصف، شريط إنجاز `role=progressbar` يعدّ الأسئلة المجاب عنها، أزرار أقسام النموذج تمرّر بـ`window.scrollTo`، وسطر الخصوصية)، وبطاقة
  النموذج: رؤوس أقسام مرقّمة، بطاقة لكل سؤال برقمه (الاختيار المتعدد/الفردي بطاقات خيارات `fieldset`+`legend` بعلامة مرسومة، المقاييس أزرار أرقام
  بتسميتي الطرفين، الحقول المركّبة شبكة عمودين، الجداول جدول قوائم يصير بطاقات على الجوال، «أخرى» بحقل يظهر عند اختيارها، المدى بمخرَج)، وزر إرسال
  بلون المجموعة، وعند `jeem:submitted` شاشة شكر بنص النموذج و«إرسال رد آخر». عمود واحد تحت 900px، و`prefers-reduced-motion` يلغي الانتقالات.
- **الحفظ** بـ`jeem-forms.js` كما هو: `data-field` على مجموعة الخيارات = نص السؤال، و`data-jeem-field` للحقول المركّبة («الاسم الأول») وخلايا
  الجداول («الكعكة 1 — النكهة») والموافقات. المجموعة بالعنوان العربي بشرطات سفلية، وبالإنجليزية `<slug>_responses`.
- **مجموعة جديدة** `quizzes` «الاختبارات والمسابقات» (11) في `FormGroups` و`FF_FORM_GROUPS` (21 مجموعة). التوزيع: الطلبات والمدفوعات 31، الموافقات 18،
  الآراء 16، الفعاليات 15، الموارد البشرية 15، التوظيف 14… `home.html`: التصاميم 333، والمجموع «أكثر من 800».
- تحقق: الاختبارات (323 استمارة، لا «surveymonkey» في أي صفحة)؛ Playwright بملء آلي وإرسال على كل الصفحات (176 × عربي/إنجليزي × 1280/390).

### صفحة السجلات الكاملة `/records/{id}` (2026-12-15) ✅

- زر «↗ افتح في صفحة كاملة» (`#ffr-full`) في نافذة «📝 السجلات» يفتح في تبويب جديد `/records/{designId}?t=<العنوان>&col=<المجموعة>`
  (`MapGet` في Program.cs بـ`AllowAnonymous` يخدم `wwwroot/records.html`؛ الصفحة بلا بيانات وتجلبها من `/api/freeform/{id}/records` بصلاحية من فتحها،
  وبلا دخول تعرض «سجّل الدخول» برابط `/app`؛ 403/404 رسالة صلاحية). الصفحة مستقلة (tokens.css، السمة واللغة من localStorage المنصة): تبويبات
  المجموعات بأعدادها (الأسهم وHome/End، المختارة في الرابط)، بحث فوري، ترتيب بالنقر على أي عمود (`aria-sort`؛ الأرقام رقميًا)، تحميل 1000 ثم «تحميل
  المزيد/الكل» (حتى 50 ألفًا)، نافذة تفاصيل لكل سجل بالنقر أو Enter، حذف لمن يحق له، تنزيل CSV للمدير، و«تحديث تلقائي» كل 30 ثانية (يُحفظ في
  `jeemRecordsAuto`). تحقق Playwright (1400، 390، الإنجليزية، بلا دخول) بلا أخطاء JS ولا تمرير أفقي.

### المرحلة 2 ✅ — السجلات جداول في «المصادر» (2026-11-25)

- **`Freeform/FreeformRecordTableService.cs`** (singleton): كل مجموعة سجلات تُبنى جدولًا حقيقيًا في مخطط المشروع عبر مسار «الملفات» نفسه — ملف
  في `repo_Files` مرتبط بمصدر داخلي `SourceUrl = jeem-design://<designId>/<collection مرمّزة>` (`SourceUrlOf`/`Parse`)، فيظهر في «المصادر» وتحلّله
  طبقة المعنى وتعمل عليه المحادثة ولوحات المتابعة و«📊 رسمة من بياناتي» والتحديث الحيّ والبصمة **بلا أي تغيير فيها**. `BuildUpload`: `Flatten`
  (في `FreeformRecordsService`؛ «رقم السجل» + اتحاد الحقول بترتيب أول ظهور + «أدخله» و«تاريخ الإدخال»؛ المركّب JSON نصًا) ← `TabularFileParser.InferTypes`
  (أنواع رقم/تاريخ/نص كأي CSV) و`Content` = CSV بـBOM للتنزيل. أول مرة `RepositoryStore.SaveAsync` (الاسم «سجلات: <المجموعة> — <عنوان التصميم>»،
  التصنيف «بيانات من التصاميم»، **الصاحب = صاحب التصميم**، مشروع التصميم) + تحليل المعاني؛ بعدها `UpdateDataAsync` (هوية الجدول ثابتة) والمعاني تُعاد
  فقط إن تغيّرت الأعمدة (لا نداء موديل مع كل إدخال). `Schedule` بعد كل إضافة/تعديل/حذف بتأخير 4 ثوانٍ يدمج المتتالي في بناء واحد، وقفل لكل
  (تصميم، مجموعة). مجموعة بلا سجلات لا تُنشئ جدولًا.
- **التحكم**: عمود `FreeformDesigns.RecordsAsSource` (BIT افتراضيًا 1)، `PUT /api/freeform/{id}/records-source {on}` (لمن يملك التعديل؛ التشغيل يبني كل
  المجموعات فورًا، والإيقاف يُبقي الجداول لقطة أخيرة)، `POST …/records/{collection}/sync` (بناء الآن). `GET …/records` يعيد `asSource` و`tables` (لكل
  مجموعة: الملف والجدول والصفوف والأعمدة وآخر تحديث). حذف التصميم يفكّ ربط جداوله (`UnlinkDesignAsync`) فتبقى لقطة. `RepositoryStore.FindBySourcePrefixAsync`.
- **«الملفات»**: `LinkedFileFetcher.ProviderOf` يعيد `design` للمخطط الداخلي؛ شارة `.link-badge.design` «📝 من تصميم حر» بلون بنفسجي، وزر 🔄 «إعادة البناء من
  سجلات التصميم» يمر من `POST /api/repository/files/{id}/sync` الذي يتعرّف على المخطط ويعيد البناء من السجلات بالرد نفسه (أعمدة مضافة/محذوفة).
- **نافذة «📝 السجلات»**: قسم `#ffr-source`: مربع «استخدم السجلات مصدر بيانات» وسطر الجدول للمجموعة المختارة («🗄️ سجلات: … · n صف · n عمود · حُدِّث …»
  أو «⏳ لم يُبنَ بعد») وزر «🔄 مزامنة الآن»؛ التغيير يعيد تحميل المصادر ويبطل جدوى المعرض.
- **قيود واعية**: الجدول ملك صاحب التصميم فيراه هو ومن يمنحه الملف بالاسم (قيد الملفات المعتاد)، لا كل من يرى التصميم. حذف الملف من «الملفات» والسجلات
  ما زالت مصدرًا يعيد إنشاءه مع الإدخال التالي — لإيقافه أطفئ «استخدم السجلات مصدر بيانات». إعادة تسمية حقل في الصفحة = عمود جديد (يُعالج بـ«تصحيح الأعمدة»).
- تحقق: `FreeformRecordTableTests` (المخطط الداخلي ذهابًا وإيابًا بالعربية، المزوّد، الاسم، أنواع الأعمدة والتسطيح والـBOM) 273/273. Playwright (1400 و390) بخادم
  وهمي: القسم «لم يُبنَ بعد» ثم «مزامنة الآن» يعرض الجدول بصفّيه، الإيقاف يرسل `on:false` ويخفي السطر والتشغيل يعيده، «الملفات» تعرض الشارة البنفسجية وزر
  إعادة البناء، بلا أخطاء JS وبلا تمرير أفقي. **إنشاء الجدول الفعلي على SQL Server (SaveAsync/UpdateDataAsync من سجلات) لم يُجرَّب هنا.**

### المرحلة 3 ✅ — الموديل وقوالب الإدخال و«اعمل لوحة متابعة منه» (2026-11-25)

- **نظام الموديل** (`FreeformBuilder.BuildSystemPrompt`): قاعدة جديدة بعد `jeem.store`: الصفحات التي تجمع إدخالات من أشخاص كثيرين (طلب، استبيان، حضور،
  سجل متابعة، شكوى، حجز) تحفظ كل إرسال بـ`jeem.records('<مجموعة>').add({…})` لا بـ`jeem.store`، باسم مجموعة عربي قصير وحقول **ثابتة واضحة**
  وقيم رقمية أرقامًا واختيارات من قائمة ثابتة (لأن كل حقل يصير عمودًا في جدول المصدر)، والعرض بـ`list/watch/update/remove`، والتعامل مع
  `sign_in_required`/`rate_limited`/`forbidden`، وعدم عرض بيانات الآخرين حين `onlyOwn`.
- **أربعة قوالب إدخال** من نوع «تصميم» في `FreeformTemplates.Builtin` (مع ترجمتها في `FreeformTemplateI18n`؛ **المفاتيح لا يُعاد تسميتها**):
  `ds-entry-request` «نموذج طلبات» (ops، مجموعة «الطلبات»)، `ds-entry-survey` «استبيان رأي» (cx، «الردود»)، `ds-entry-log` «سجل متابعة»
  (projects، «التحديثات»)، `ds-entry-attendance` «تسجيل حضور» (hr، «الحضور») — كل موجز يحدد المجموعة والحقول بأسمائها وأنواعها. أعداد قوالب
  التصاميم في `home.html` صارت 10. المعاينة التوضيحية (`jeem-ff-demo.js`): `rating()` لأقسام «تقييم/استبيان» (أسئلة 1–5 بأزرار `aria-pressed`)،
  و«الاختيار والتعليق/التسجيل» ← نموذج.
- **«📊 اعمل لوحة متابعة منه»** في قسم المصدر بنافذة «📝 السجلات» (يظهر حين بُني جدول المجموعة): `ffRecordsMakeDashboard` يغلق النافذة، يحمّل المصادر،
  ويبدأ لوحة جديدة في «لوحات المتابعة» داخل تصميم حر (`ff-new-btn` → `ffSetKind('track')` → `ffSetSources({files:[الجدول]})` → `ffSetTemplate(null)`)
  ثم يرسل طلبًا جاهزًا (مؤشرات العدد والقيم الرقمية، اتجاه بحسب «تاريخ الإدخال»، توزيعات حقول الخيارات، أحدث السجلات، فلاتر) عبر `ffAsk` → `/api/chat`
  مقصورًا على جدول السجلات وحده. جدول لم يظهر في المصادر بعد → رسالة «اضغط مزامنة الآن».
- تحقق: `FreeformRecordEntryTemplateTests` (القوالب الأربعة بمجموعاتها والجسر والترجمة، والنظام يعلّم `jeem.records`) 278/278. Playwright (1400 و390): الزر ظاهر،
  النقر يغلق النافذة ويفتح لوحات المتابعة بشريحتي «بلا نموذج» و«المصادر: سجلات: الطلبات…» و`/api/chat` يحمل `files:[f9], systems:[]` وطلب «ابنِ لوحة
  متابعة لبيانات…» واللوحة تُرسم (عنصران)؛ المعاينات التوضيحية للقوالب الأربعة بنماذجها (الاستبيان بأسئلة تقييم) بلا أخطاء وبلا تمرير أفقي.
  **التزام الموديل الحقيقي بـ`jeem.records` في الصفحات المولَّدة لم يُجرَّب هنا.**

## إضافة شريحة من شريط أدوات التصميم (2026-11-25) ✅

- **الطلب** (بصورة لشريط الأدوات العائم): زر «إضافة شريحة» يفتح نافذة للاختيار بين شريحة من أي نموذج موجود أو شريحة فارغة بتصميم العرض الحالي.
- **الزر** `#ffd-slide` أول الشريط العائم (`#ff-dtools`) في وضع «✏️ تعديل»، يظهر فقط لتصميم شرائح (`kind=slides` أو `FF.nav.n ≥ 2`). يفتح `ff-slide-modal`
  بثلاثة تبويبات: **شريحة فارغة** (بطاقة واحدة)، **من هذا العرض** (مصغّرة لكل شريحة → نسخة منها)، **من نماذج أخرى** (نماذج الشرائح الجاهزة `kind=slides`
  ذات `page` من `/api/freeform/templates` ببحث ورقائق تصنيف `.ffsl-cats` (`DK_CATS`: «كل النماذج» + التصنيفات التي فيها نماذج شرائح بعدد ما يطابق البحث، `FFSL.cat` يبقى عند الرجوع من شرائح نموذج ويُعاد عند فتح النافذة)، ثم مصغّرات شرائح النموذج المختار بلغة العرض الحالي). الإضافة بعد الشريحة الظاهرة وتُحفظ **فورًا إصدارًا جديدًا**
  (ملاحظة الإصدار «أُضيفت…») لأن سكربتات القوالب تحفظ قائمة شرائحها عند التحميل فلا تتنقّل إلى شريحة أُدرجت بعده؛ بعد الحفظ تُعرض الشريحة الجديدة
  (`FF.navTarget` → `ffRender` يقدّمه على الاستعادة المعتادة) ويعود وضع التعديل (`FF.reEdit` عند أول `nav-state`)، ورسالة بزر «↶ تراجع عن إضافة الشريحة».
- **داخل الإطار** (`ffDesignKit`، أمر `slide-add`): `blank` = نسخة من الشريحة الظاهرة يُحذف من إطارها (`.frame` أو القسم) كل ابن ليس زخرفة (`DECOR`: deco/bg/lg/logo/
  brand/co/mir/foot/pn/num/shape…)، ويُضاف عنوان وفقرة بخط ولون أول عنوان في الشريحة الأصلية، مطلقين قابلين للسحب (`data-jeem-free`) حين الإطار ثابت
  (العنوان على 240px والفقرة 330px لتفادي الشعار)؛ `dup` = نسخة من الشريحة بالفهرس؛ `import` = HTML + CSS + خطوط مستوردة (`<style id="jeem-slide-css-…">` في
  الرأس، و`<script id="jeem-slide-fit">` يصغّر الإطار 1280×720 المستورد إن لم يكن للعرض إطار ثابت، بسمة `data-jeem-fit`). `cleanSlide` يزيل التفعيل وسمات المحرر
  والسكربتات وتحويل `fit()` من الإطار. يرد `{type:'slide-added', index}` ثم تطلب الأم `get` وتحفظ.
- **الاستيراد من نموذج آخر** (`ffslExtract` في الأم): صفحة النموذج تُحمَّل في إطار مخفي `sandbox="allow-scripts allow-same-origin"` (ملفات نماذجنا الثابتة) فتعمل
  سكربتاتها وتُرسم رسومها، ثم تُنسخ الشريحة المطلوبة. **العزل**: كل الأصناف (عدا `slide/active/frame`) والمعرّفات في الشريحة تُسبق ببادئة فريدة `x<tag>-` مع
  مراجعها (`url(#…)`، `href="#…"`، `for/aria-*`) — `ffslRename`؛ وكل قواعد صفحاتها من CSSOM (`ffslScopeRules`: style/media/supports، وfont-face/keyframes كما هي،
  و`@import` خطوطًا) تُعاد كتابة محدّداتها بالبادئة نفسها وتُقيَّد بصنف `jx<tag>` على الشريحة (`ffslScopeSel`: `:root` ← الصنف، `html[dir] …` ← `html[dir] .jx …`،
  قواعد `body` وحدها تُحذف). فلا تتصادم أنماط النموذجين في أي اتجاه. نموذج العرض نفسه (`templateKey` متطابق) يُدرج بلا عزل.
- **مصغّرة الصفحة الأولى لكل نموذج** في تبويب «من نماذج أخرى» (طلب المستخدم، 2026-12-13): بطاقة النموذج: الاسم والوصف ثم مصغّرة شريحته الأولى بجوارهما (140px، 110 على الجوال)
  (`ffslLoadTplThumbs`: صفحة النموذج تُجلب عند ظهور بطاقته فقط، ثلاث في وقت واحد، و`ffslThumbDoc(html, 0)` نفسه) بدل أيقونة النوع. وكل المصغّرات الصامتة (`FF_THUMB_QUIET`: هذه البطاقات، مصغّرات الشرائح، ومعرض التصاميم) تخفي أزرار تنقّل الصفحة
  بقاعدة `ffNavKit` نفسها (أزرار خارج الشرائح بتسمية prev/next/السابق/التالي أو سهم، وحاويتها المشتركة) — على النماذج الـ241 لا يبقى زر ظاهر.
- **حذف الشريحة** (طلب المستخدم: «زي إضافة شريحة»): زر `#ffd-slide-del` (أيقونة حمراء) بجوار «إضافة شريحة» في الشريط العائم، يظهر بالشرط
  نفسه. `ffslRemove` يطلب تأكيدًا («حذف الشريحة 3 من 16؟») ثم أمر `slide-remove` في `ffDesignKit` يحذف الشريحة الظاهرة (يرفض حذف الشريحة
  الوحيدة) ويرد `slide-removed {index, n}`؛ `ffslRemoved` يحفظ فورًا إصدارًا جديدًا بملاحظة «حُذفت الشريحة n» (للسبب نفسه في الإضافة: سكربت
  القالب يحتفظ بقائمة شرائحه) وتُعرض الشريحة التي حلّت مكانها ويعود وضع التعديل، ورسالة «🗑 …» بزر «↶ تراجع عن حذف الشريحة». رفض التأكيد لا يغيّر
  شيئًا. تحقق Playwright (1400 و390): 16 → 15، العرض على 3/15، التراجع متاح، الإلغاء بلا حفظ.
- **تعريفات SVG المشتركة** (علّة أبلغ عنها المستخدم: «قمع مقلوب بثلاث مراحل» ظهر بلا تدرّجاته): بعض النماذج تضع `<defs>` (تدرّجات/أنماط/قصّ/رموز)
  في SVG خارج الشرائح وتشير إليها الشرائح وأنماط الصفحة بـ`url(#…)`/`href="#…"`. `ffslCarryDefs(doc, sec)` قبل إعادة التسمية يجمع هذه المراجع
  من الشريحة ومن CSS الصفحة (وما تشير إليه التعريفات نفسها)، وينسخ كل عنصر SVG غير موجود داخل الشريحة إلى `<svg data-jeem-defs>` مخفي أول الشريحة،
  فيأخذ البادئة نفسها مع مراجعه. تحقق Playwright (1400 و390): التدرّج `x…-fb` يُحَل والقمع مرسوم كما في النموذج.
- **اهتزاز الشرائح في وضع التعديل** (علّة أبلغ عنها المستخدم): حلقة تذبذب في `jeem-slides.js` — ارتفاع المصغّرة = نسبة الشريحة الظاهرة، والشريحة
  تُحجَّم بـ`100vh - --jeem-strip-h` في النماذج ذات الإطار الثابت، فيتأرجح ارتفاع الشريط بين قيمتين بفارق بكسل (58↔59) ويتغيّر مقياس الإطار باستمرار.
  الآن ارتفاع مصغّرة قائمة لا يتغيّر إلا بفارق >3px، و`announceHeight` يتجاهل فرق ≤1px. تحقق Playwright على 40 مقاسًا (محادثة ظاهرة/مخفية): صفر تذبذب.
- **المصغّرات** (`ffslThumbDoc`): الصفحة نفسها بشريحة واحدة — الشريحة المطلوبة تُنقل أولًا (سكربت القالب يفعّل الأولى عند التحميل) والبقية أغلفة فارغة فيها
  عناصرها ذات المعرّف و`.frame` فقط بلا صور (حتى لا تفشل سكربتات الرسم و`fit()`)، صامتة (`FF_THUMB_QUIET`)، تُحمَّل كسولًا ومتتابعة (3 معًا) ومقياسها من عرض
  البطاقة (`--ffsl-k`). تحميل 31 صفحة كاملة دفعة واحدة كان يُسقط المتصفح.
- تحقق Playwright (1400 و390) على `sl-ai-business-plan` بخادم وهمي: الزر في وضع التعديل، فارغة → 17 شريحة وعنوان «عنوان الشريحة» والعرض على 2/17 ووضع التعديل
  عاد، نسخة من الشريحة 3 → 18 والعرض على 3، من «دراسة حالة أعمال» (31 مصغّرة بعد البحث) الشريحة 2 → 19 بـ`jeem-slide-css-` وصنف `jx…` والشريحة مرسومة
  نشطة بصورتها بلا كسر وإطار مُصغَّر؛ صفر أخطاء JS وبلا تمرير أفقي. **قيود**: نموذج يرسم بسكربت عند التحميل يُنقل بلقطته المرسومة (لا يُعاد رسمه بعد الحفظ —
  أرقامه ثابتة حتى تُربط ببياناتك)؛ صفحة مولَّدة بلا إطار ثابت قد تحتاج ضبطًا يدويًا للشريحة المستوردة.

## تحويل لوحة متابعة إلى شرائح/تصميم برسوم حيّة (2026-11-25) ✅

- **الطلب**: الشرائح المبنية من لوحة متابعة («⇄ تحويل إلى» في «لوحات المتابعة») تعرض رسومها بالبيانات الحقيقية وتتحدّث، كأنها أُضيفت من
  «📊 رسمة من بياناتي ← من لوحة محفوظة ← كما في اللوحة». قبلها كان الموديل يُطلب منه تنفيذ SQL كل عنصر ورسمه بنفسه فتخرج رسومًا ثابتة.
- **الخادم** (`FreeformController.FromDashboard` + `DashboardBlocksAsync`): استعلام كل عنصر (`query.sql`، حتى 40 عنصرًا) يُنفَّذ **على الخادم بلا موديل**
  بـ`RunReadOnlyQueryAsync` (صلاحيات المستخدم ومصادره)، ويُسجَّل `q1, q2…` بنتيجته، ويُبنى له **وسم بلوك جاهز** بـ`Freeform/FreeformDashboardBlocks.Markup`
  (نقل خادمي لـ`ffdmAsIs`: kpi → `<span data-jeem-value="qN.<عمود>" data-fmt="number">` مع التسمية، table/progress-table → بلوك جدول، bar/line/area/pie/donut/
  funnel/treemap/scatter كما هي، radial/gauge → donut، stages → funnel، والباقي bar؛ المفاتيح `xKey/yKey/series` بأسمائها وتسمياتها والتكديس و`centerLabel`؛
  **بلا عنوان داخل البلوك** لأن الموديل يكتبه عنوانًا للبطاقة/الشريحة؛ JSON السمة يُهرَّب `&`/`'`). الرسالة للموديل تسرد لكل عنصر وسمه وتُلزمه بوضعه
  **حرفيًا** بلا SVG ولا أرقام ولا `query_data` لها. `FreeformBuilder.GenerateAsync(…, seedQueries)` (معامل جديد) يبدأ بالنتائج المسجَّلة فتدخل كتلة
  `JEEM_DATA` و`FreeformQueries` ويقبلها المدقّق. بعد التوليد `FreeformDashboardBlocks.EnsureBlocks` يضيف ما لم يضعه الموديل (`Present` يفحص `"q":"qN"`
  مرمّزًا أو لا و`data-jeem-value="qN.`): لصفحة شرائح شريحة `section.slide[data-jeem-added=chart]` لكل بلوك بعد آخر شريحة (`FreeformScope.FindSlides`)، ولغيرها
  قسم قبل آخر `</body>`، ويُذكر العدد في الرد. العنصر بلا استعلام أو الفاشل أو بلا صفوف يبقى للموديل كما كان.
- **النتيجة**: الرسوم تُرسم بمحرّك المنصة (`jeem-blocks.js` على `jeem-viz.js`) من صفوف حقيقية، وتتحدّث بـ«🔄 تحديث البيانات» بلا موديل (الاستعلامات مسجَّلة)،
  وفي الرابط المنشور الحيّ، وتظهر في لوحة الخصائص كأي بلوك (تغيير النوع/الأعمدة/الألوان، «تغيير مصدر البيانات»).
- تحقق: `FreeformDashboardBlocksTests` (الوسم لكل نوع، السلاسل المكدّسة بالتسميات، المؤشر، الجدول، الفاصلة العليا في العنوان، اجتياز `FreeformBlockValidator`،
  الإضافة بعد آخر شريحة أو قبل `</body>` وعدم التكرار) 281/281. Playwright بالواجهة الحقيقية على صفحة شرائح مولَّدة من `Markup` + `Inject` (الموديل يضع 3
  بلوكات وينسى الرابع): 4 شرائح، المؤشر «1,069» من البيانات، الأشرطة 4 والخط والحلقة مرسومة بلا `jb-empty`، الشريحة المضافة آليًا مرسومة، وتغيير
  `JEEM_DATA` + `jeem:data` يحدّث الرقم فورًا (1400 و390، بلا أخطاء وبلا تمرير أفقي). **التزام الموديل الحقيقي بوضع الوسوم حرفيًا لم يُجرَّب هنا** — الإضافة
  الآلية تضمن ظهور الرسوم وإن لم يلتزم.

## «⇄ تحويل إلى» يفتح معرض النوع المختار لاختيار نموذج (2026-11-25) ✅

- **الطلب** (بصورة لقائمة «تحويل إلى»): اختيار النوع يفتح صفحة الإضافة (المعرض) الخاصة به ليختار منها نموذجًا.
- **الواجهة** (app.js): بنود قائمتَي التحويل (`#ff-convert-panel` لتصميم، و`#ff-tk-convert-panel` للوحة متابعة) تنادي `ffStartConvert(from, kind)`: يفتح
  `openFfGallery(kind)` ثم يضع `FF.convert = {from, kind, title, sources}` ويغيّر العنوان («تحويل «X» إلى شرائح») والوصف وبطاقة «بلا نموذج» («تحويل بلا
  نموذج»)، ويخفي بطاقتي الرفع. كل نقاط الاختيار تمر من `ffConvertPick(t)` قبل سلوكها المعتاد: `ffUseTemplate` (النماذج البنيوية والجاهزة ومن العرض
  التوضيحي)، بطاقة «بلا نموذج»، و`galUseTemplate` في مضيف تصميم حر (نماذج كتالوج اللوحات `d:` ولوحات المتابعة `chat:`) — فيُغلق المعرض ويُنفَّذ
  `ffDoConvert(conv, t)`: تصميم → `ffConvert(kind, t)`، لوحة → `ffTrackConvert(kind, t)`، و**تصميم → لوحات المتابعة** = لوحة جديدة في «لوحات المتابعة» بمصادر
  التصميم والنموذج المختار وطلب جاهز. `closeFfGallery` يلغي `FF.convert` (الإغلاق بلا اختيار لا يحوّل). **علّة أُصلحت بالمناسبة**: بطاقتا الرفع لم تكونا
  تُخفيان (قاعدة display الخاصة بهما تغلب `.hidden`) فكانتا تظهران في معرض «لوحات المتابعة» أيضًا — صارتا تُخفيان بـ`style.display`.
- **الخادم**: `FreeformConvertRequest.TemplateKey` و`FreeformFromDashboardRequest.TemplateKey` → `ConvertTemplateAsync` (يحلّ المفتاح بـ`ResolveTemplateAsync` ويرفض
  نموذجًا من نوع آخر). **نموذج بنيوي** (بلا `Page`): يُمرَّر `template` إلى `GenerateAsync` + «ابنِ النتيجة على نموذج X». **نموذج صفحة جاهزة**: صفحة النموذج (بلغة
  المصدر) تصير `currentHtml` والمصدر مرجعًا في الرسالة (`TemplatePageConvertMessage`: انقل المحتوى وبلوكات `data-jeem-*` كما هي محافظًا على تصميم النموذج، أضف/احذف
  شرائح من النوع نفسه، ≤90K حرف من المصدر)، وكتلة `JEEM_DATA` للمصدر تُمرَّر `seedQueries` فتبقى بلوكاته مربوطة؛ من لوحة متابعة: الرسالة نفسها مع الرسوم الحيّة
  الجاهزة. التصميم الجديد يحفظ `TemplateKey` (شريحة النموذج تظهر عند فتحه)، و`convert` صار يسجّل استعلامات الناتج في `FreeformQueries`.
- تحقق: `FreeformConvertTemplateTests` 282/282. Playwright (1400 و390) بخادم وهمي: قائمة التحويل من مستند، اختيار «شرائح» يفتح المعرض بعنوان التحويل ونماذج الشرائح فقط
  و«تحويل بلا نموذج» وبلا بطاقتي الرفع، نموذج جاهز → `convert {kind:slides, templateKey:sl-ai-business-plan}` ويفتح الناتج، «بلا نموذج» → `templateKey:null`، الإغلاق
  يلغي الوضع، ومن لوحة متابعة إلى مستند بنموذج بنيوي → `from-dashboard {kind:doc, templateKey:doc-report}`؛ بلا أخطاء وبلا تمرير أفقي. **التحويل الحي بالموديل على
  نموذج لم يُجرَّب هنا.**

## أيقونات الشريط العلوي لـ«المحادثة واللوحات» فقط (2026-11-25)

- بطلب المستخدم: مجموعة `.topbar-nav-group` (السجل، اللوحات النشطة، روابط المشاركة) تظهر فقط في شاشة `chat` وشاشاتها الثلاث نفسها
  (`history`/`active`/`sharelinks`)، وتُخفى في غيرها من `showScreen` (`style.display` لأن قواعد الشريط تغلب `.hidden`). الشاشات نفسها ما زالت
  متاحة بروابطها. تحقق Playwright (1400 و390): ظاهرة في المحادثة/السجل/الروابط، مخفية في تصميم حر/منشئ العروض/الملفات، بلا أخطاء.

## قالب ثقة المؤسسي «نماذج ثقة» من PowerPoint (2026-11-25) ✅

- **الطلب**: إضافة ملف PowerPoint ثقة (العربي ثم الإنجليزي) قالبًا تحت تصنيف «ثقة». المجلد `wwwroot/templates/freeform/sl-thiqah-corporate/`
  (**المفتاح لا يُعاد تسميته**): `ar.html` (73 شريحة، 750KB) و`en.html` (88 شريحة — الملف الإنجليزي أطول، كلٌّ كما سلّمه المستخدم؛ المحمِّل يطابق
  الأقسام مع العربية فقط) و`assets/` (4,341 PNG مشتركة باسم بصمة المحتوى، ~12.6MB بعد ضغط لوحة 256 لونًا بلا تنعيم؛ كان 34MB) و`template.json`
  (`category: "thiqah"`، 73 قسمًا «الشريحة n»، موجز يلزم الموديل بتغيير النصوص والأرقام فقط).
- **التوليد** (مرة واحدة، أداة خارج المستودع في scratchpad `thq/gen`): `PptxPageBuilder.Build(pptx, title, mediaUrl, unsupportedUrl, lang)` — الصور ملفات في
  `assets/` بمسار مطلق لا data URL، و**EMF** (16 صورة) حُوّلت PNG بـLibreOffice→PDF→`pdftoppm` مع قصّ إطار EMF من رأسه وجعل الأبيض شفافًا، وتُمرَّر
  بـ`PptxSvgRenderer.UnsupportedUrl` (خاصية جديدة اختيارية: بديل للصورة غير المدعومة بدل الإطار الأحمر). LibreOffice للتأليف فقط لا في المنصة.
- **`PptxPageBuilder`**: معامل `lang` (en = `lang="en" dir="ltr"` وأزرار وتنقّل لوحة مفاتيح/لمس معكوسة)، وتحميل خط البديل **IBM Plex Sans Arabic** من
  Google Fonts (المحرّك يسمّيه بديلًا لكل نص؛ بدونه سقط إلى Arial فقُصّت النصوص) — يفيد «رفع ملف كما هو» أيضًا.
- **رسم الرسوم البيانية في `PptxSvgRenderer`** (كانت مكانًا محجوزًا «رسم بياني»): `ChartSvg` من القيم المخزّنة في `ChartPart` بألوان السلاسل
  ونقاطها (`dPt`) والثيم: حلقة/دائري (`holeSize`)، أعمدة وأشرطة (`barDir`، clustered/stacked/percentStacked)، خط، مساحة (مكدّسة أو لا)، خطوط شبكة وتسميات الفئات.
  أنواع أخرى تبقى مكانًا محجوزًا. القيد: لا تسميات بيانات ولا محاور قيم، وفئات التاريخ تظهر أرقامًا تسلسلية.
- **الواجهة**: `FF_EXTRA_CATS = [['thiqah','نماذج ثقة','briefcase']]` أول التصنيفات في معرض تصميم حر وفي «إضافة شريحة» (لا يمس `DK_CATS` لمنشئ العروض)؛
  `FreeformFolderTemplates.Categories` تقبل `thiqah`. أعداد الشرائح في `home.html` صارت 64.
- **أماكن الكتابة**: الأماكن المحجوزة الفارغة في شرائح PowerPoint لا تُرسم افتراضيًا (كما يعرضها PowerPoint)، فضاع العنوان والفرعي
  من القالب. `PptxSvgRenderer.SlidePromptLang` (اختياري، `PptxPageBuilder.Build(..., slidePrompts: true)` من أداة التوليد فقط) يرسمها
  بنص مطالبة التخطيط («عنوان العرض، تنسيق 72pt» / «Headline 72pt»، وإلا نص افتراضي بحسب النوع واللغة) نصًّا كاملًا لا باهتًا فيُعدَّل من
  «✏️ تعديل»؛ التاريخ/التذييل/رقم الشريحة/الصور/الرسوم مستثناة. «رفع ملف كما هو» بلا تغيير. الصفحتان أُعيد توليدهما (335 نصًّا بدل 261).
- **الرسوم البيانية قابلة للربط ببيانات المستخدم** (طلب المستخدم: شرائح 7 و12–14 و16–19 فيها 25 رسمًا أصليًا، و20 أرقام كبيرة):
  `RenderFrame` يعلّم كل رسم رسمه `ChartSvg` بـ`<g class="pptx-chart" data-jeem-chartable="bar|line|pie|donut" data-w data-h>` (النوع من نوع رسم
  PowerPoint) ومستطيل نقر شفاف `rect.pptx-chart-hit` (وإلا وقع النقر في الفراغ بين الأعمدة على صورة الخلفية). في `ffDesignKit`: `chartHost` يقبل
  أقرب `[data-jeem-chartable]` أولًا، و`info().bind.type` يقترح طريقة العرض («حلقة» لـpie/donut)، و`bind` يضع البلوك في `<foreignObject
  data-jeem-chart-fo>` شقيق للرسم بتحويله ومقاسه (فيتدرّج مع الشريحة كالأصل) ويخفي الأصل بـ`data-jeem-replaced`؛ التراجع يزيله، ولوحة الخصائص
  بلا قسم «التخطيط» له (`inSvg`). الأرقام داخل فقرة بـspan واحد (شريحة 20) صارت تُربط بـ`numTarget` (ينزل إلى الابن الوحيد). يسري أيضًا على
  «رفع ملف كما هو» لأي PowerPoint. تحقق Playwright على القالب الحقيقي (1400 و390): حلقة الشريحة 7 وخط الشريحة 13 → بلوك مرسوم في مكانه بألوان
  القالب، «70.000» في الشريحة 20 → «9.9M»، التراجع، الحفظ وإعادة الرسم بعده.
- **القيود**: خط ثقة Tanseek غير متاح فتُقص كلمات قليلة في صناديق ضيقة (مثل «Tittle» وهي خطأ إملائي في الملف الأصلي)؛ يُحل برفع ملفات الخط.
- تحقق: `ThiqahTemplateTests` (التصنيف، 73/88 شريحة، الاتجاه، لا data URL ولا «غير مدعومة» ولا «رسم بياني»، كل صورة موجودة، رسم الحلقات والأعمدة) 284/284؛
  Playwright: الصفحتان بلا أخطاء JS ولا صور مفقودة ولقطات مطابقة بصريًا للأصل (أغلفة، حلقات 50/70/30/90، أعمدة/أشرطة/خطوط/مساحات، مخططات)؛ المعرض على 1400 و390:
  «نماذج ثقة» أول تصنيف، البطاقة والمعاينة بالغلاف، بلا تمرير أفقي. **«استخدم» على خادم حقيقي لم يُجرَّب هنا.**

## محرّك المشاهد المتحركة لنوع «حركة» في تصميم حر (2026-11-25) — المرحلة 1 ✅

- **العلّة** (صورة المستخدم: صفحة «حركة» ظهرت بمشاهدها الأربعة فوق بعضها بلا حركة رغم أن العدّاد وشريط الزمن يعملان): تعليمات النوع
  كانت تقول «احترم prefers-reduced-motion: اعرض الحالة النهائية ثابتة» ففهمها الموديل «أظهر كل المشاهد معًا»، وتقليل الحركة مفعّل في كروم
  متى أُطفئت «تأثيرات الحركة» في ويندوز (شائع في أجهزة العمل). والسبب الأعمق: الموديل يكتب محرّك الحركة كله من الصفر في كل مرة.
- **`wwwroot/js/jeem-motion.js`** (`window.JEEM_MOTION {play,pause,seek,goTo,scene,time,total,scenes}` + `window.goToSlide`): الصفحة تصف المشاهد
  فقط — مسرح `[data-jeem-motion]` (16:9 افتراضيًا، `data-loop`) وأبناؤه `section.jm-scene[data-slide][data-duration][data-title]`، والعناصر بـ
  `data-in="fade|up|down|start|end|zoom|pop|draw|count"` و`data-delay`/`data-dur` (بلا تأخير تدخل بالتتابع). المحرّك: مشهد واحد ظاهر (`.on`، مفروض
  بـ`!important` لأنه جوهري)، دخول العناصر بصنف `jm-in` وانتقالات CSS، `draw` بـ`pathLength=1`، `count` يقرأ الرقم المكتوب (عربي/لاتيني بفواصل
  وكسور، مع ما قبله وبعده) ويعدّه من الصفر، شريط تحكم `#jm-controls` (تشغيل/إيقاف، إعادة، شريط زمن، تكرار، «المشهد n من m — العنوان»؛ بلا كلمات
  «السابق/التالي» حتى لا تخفيه عدّة التنقّل في المحرر)، مسافة للتشغيل وأسهم للمشاهد (بحسب الاتجاه)، توقف عند إخفاء التبويب، وطباعة مشهد لكل صفحة.
  **تقليل الحركة**: لا انتقالات ولا تشغيل تلقائي؛ المشهد الأول مكتمل وملاحظة في الشريط، والتنقّل بالشريط/الأسهم (تشغيل يدوي يقلّب المشاهد بلا حركة).
  **وضع التعديل** (`body.ff-edit-on`): إيقاف وعرض المشهد الحالي مكتملًا (الأرقام بقيمتها النهائية فتُحفظ صحيحة)؛ `goToSlide` يجعل شريط تنقّل المنصة
  و«الانتقال المباشر» ونطاق «الشريحة الحالية» تعمل على المشاهد (`data-slide`).
- **الحقن**: المعاينة (`FF_MOTION_RX` في `ffSandboxHtml` → `#ff-motion-kit`)، «فتح في نافذة»/التنزيل/PDF (`ffWithRuntimeKits`)، والنشر
  (`FreeformDataBlock.EnsureMotionKit`). الحفظ من وضع التعديل يحذف `#ff-motion-kit/#jeem-motion-css/#jm-controls` وصنف `jm-in`.
- **الموديل**: `KindInstructions("motion")` صارت تُلزمه بالعقد (لا محرّك ولا مؤقّتات ولا أزرار ولا keyframes ولا JS للحركة، 3–6 مشاهد بنص قليل)،
  وموجزات قوالب الحركة الخمسة (`mo-*`) عُدّلت لتستخدمه.
- تحقق: `FreeformMotionTests` 287/287؛ Playwright بصفحة من 4 مشاهد (1400 و390 وتقليل الحركة): مشهد واحد ظاهر في كل لحظة والانتقال للثاني بعد 5 ث، الإيقاف
  يثبّت الزمن، الشريط يقفز للمشهد 4، الإعادة، تقليل الحركة يبدأ متوقفًا بالملاحظة والسهم ينقل؛ وفي المحرر بخادم وهمي: الحقن، شريط المنصة «1 / 4»،
  الانتقال المباشر للمشهد 3، التعديل يوقف ويُظهره مكتملًا، الحفظ بالنص المعدَّل وبلا أثر للمحرّك، وإعادة الرسم بعده؛ بلا أخطاء وبلا تمرير أفقي.
  **التصاميم القديمة لا تستفيد** (تحتاج إعادة توليد)، و**التزام الموديل الحقيقي بالعقد لم يُجرَّب هنا**.
- **المرحلة 2 ✅ — فحص بعد التوليد** (`Freeform/FreeformMotionCheck.cs`، حتمي نصي بلا تشغيل): `Validate(html)` يرفض صفحة بلا مسرح
  `data-jeem-motion` ومشاهد `jm-scene` (فيُحوَّل أي تصميم «حركة» قديم إلى العقد عند تعديله بنطاق «العرض كله»)، ومشهدًا واحدًا أو أكثر من 8، ومشهدًا
  فوق `MaxWordsPerScene` (45 كلمة)، ومؤقّتات `setInterval/setTimeout/requestAnimationFrame` في سكربت مضمّن (سكربتات `src` وJSON وكتل `jeem-*`
  مستثناة)، و`@keyframes`، وأزرار تشغيل/إيقاف من صنع الموديل. في `FreeformBuilder.GenerateAsync` لنوع motion: عند وجود مشاكل **محاولة ثانية واحدة**
  (`call with {UserMessage = … + RetryMessage(html, problems)}` بعنوان «— تصحيح» في الاستهلاك، والمراقب المحيطي لـ`query_data` يبقى فعّالًا)، ويُعتمد
  الناتج الأقل مشاكل، والباقي يُلحق بالرد «⚠️ الحركة قد لا تعمل كما ينبغي…». يشمل التحويل إلى «حركة» (`convert` يمر بـ`GenerateAsync`)؛ تعديل
  مشهد واحد (نطاق الجزء) لا يمر بالفحص. اختبارات `FreeformMotionTests` 289/289. **نداء التصحيح الحي بموديل لم يُجرَّب هنا.**
- **المرحلة 3**: قالب «شرح فكرة أو منتج» (`mo-explainer`) صار موجزه «المشكلة، ثمنها، الحل، الفائدة» بأرقام count — وهو ما كانت المرحلة 3 ستضيفه؛
  قالب مستقل لم يُضف إلا بطلب.
- **حركة داخل شريحة — المرحلة 1 ✅** (طلب المستخدم: «أدخل حركة كاملة من النوع حركة في شريحة كما أُدخل رسمة من البيانات»):
  - **المحرّك** صار يشغّل كل مسرح مستقلًا (`mount(root, embedded)`، `window.JEEM_MOTION_MOUNT(stage)` لمسرح أُضيف بعد التحميل). **الوضع المُضمَّن**:
    `<div data-jeem-motion-embed='{"id","v","title"}' data-autoplay data-loop data-controls>` ابنه المباشر `<div data-jeem-motion data-w="1280" data-h="720">`؛
    المسرح بمقاسه الأصلي يُصغَّر (contain) ويتوسّط البلوك (ResizeObserver)، شريط تحكم صغير `.jm-bar.jm-mini` يظهر عند التحويم/التركيز (دائمًا على اللمس،
    مخفي في التعديل وبـ`data-controls=false`)، **لا يلمس `window.goToSlide` ولا لوحة المفاتيح** (هي لتنقّل الشرائح) ولا يبث `jeem:slide`، ولا يضع
    `data-slide` على مشاهده. يعمل فقط وشريحته ظاهرة فعلًا (IntersectionObserver + فحص display/visibility/opacity للشريحة وأسلافها عند `jeem:slide`
    وتغيّر صنفها) ويبدأ من أوله كلما ظهرت ويقف حين تختفي؛ بلا تشغيل تلقائي أو مع تقليل الحركة أو في التعديل يقف على أول مشهد مكتملًا (`parked`).
    صفحة «حركة» العادية (المسرح الذي ليس داخل بلوك) بلا تغيير: `goToSlide`/`JEEM_MOTION`/الأسهم/`#jm-controls`.
  - **الإدراج** (زر 🎬 `#ffd-motion` في شريط الأدوات العائم ← `ff-motion-modal`): تصاميم «حركة» في المشروع (`/api/freeform` بنوع motion عدا الحالي)
    بمصغّرة حيّة كسولة ومعرفة عدد المشاهد؛ التصميم القديم بلا عقد المحرّك معطّل بإرشاد «عدّله بنطاق العرض كله أولًا». `ffmoExtract` **نصي بـDOMParser
    لا يشغّل شيئًا** (صفحة المستخدم لا تُحمَّل بأصل المنصة — بخلاف `ffslExtract` لنماذجنا): ينسخ المسرح بلا سكربتات/شريط/`data-slide`، يسبق الأصناف
    والمعرّفات (`ffslRename(…, FFMO_KEEP)` يُبقي `jm-scene/on/jm-in`)، ويقيّد الأنماط بـ`CSSStyleSheet.replaceSync` + `ffslScopeRules(…, {keep, body:true})`
    (قواعد `body` تصير للبلوك فتنتقل الخلفية والخط؛ `@import` خطوط Google تُجمع)، ويحمل تعريفات SVG المشتركة (`ffslCarryDefs(doc, sec, cssText)`).
    في الإطار (`ffDesignKit`): `op:'motion'` يضيف `<style id="jeem-motion-css-<scope>">` ويضع البلوك 640×360 في منتصف الشريحة الظاهرة (حرًا يُسحب)، أو
    **مكان العنصر المحدد** (`slotOf`: عنصر في الشريحة ≥120×68 وأصغر من 85٪ منها — يُخفى بـ`data-jeem-replaced` ويعود بالتراجع؛ خيار في النافذة)، أو مكان
    حركة محددة (استبدال)، ثم يحمّل المحرّك (`ensureMotion`) ويشغّله. النقر داخل الحركة يحدد البلوك (نصوصها تُعدَّل بالنقر)، `motion-cfg` للتشغيل
    التلقائي/التكرار/الأزرار مع تراجع، والتكرار (⧉) يعيد التشغيل للنسخة. لوحة الخصائص: قسم «الحركة» (المصدر وعدد المشاهد، 3 مربعات، «استبدال بحركة
    أخرى…»). الحفظ يحذف `.jm-bar`؛ المعاينة والنافذة والتنزيل والنشر تحقن المحرّك بالكشف نفسه (`data-jeem-motion`).
  - **قرار**: نسخة داخل الشريحة لا ربط حي بالتصميم الأصلي (تعمل في الرابط المنشور بلا اعتماد عليه)؛ «تحديث من الأصل» في المرحلة 3. الـ iframe
    مرفوض لأن عزل المعاينة يورَّث للإطار الداخلي فلا يحمّل التصميم بلا رابط عام.
  - تحقق Playwright (1400 و390 وتقليل الحركة) على `sl-ai-business-plan`: نافذة ببطاقتين (4 مشاهد / قديم معطّل بالرسالة)، الإدراج في الشريحة 2 مُصغَّرًا
    0.5 بأنماط معزولة وبلا `data-slide` وبلا `JEEM_MOTION` صفحي، لوحة الخصائص والتكرار ثم التراجع، مكان صورة الشريحة 11 (تُخفى، البلوك بمقاسها)، الحفظ
    (16 شريحة، بلا شريط)، بعده تعمل وحدها وتقف بالانتقال لشريحة أخرى وتبدأ من أولها عند العودة، تقليل الحركة متوقفة مكتملة؛ اختبارات صفحة «حركة»
    السابقة بلا تراجع؛ اختبار `EmbeddedMotion_InSlide_KeepsSlideCount_AndGetsEngineOnPublish` 290/290.
- **حركة داخل شريحة — المرحلة 2 ✅ «اطلب من جيم حركة لهذه الشريحة»**: نموذج أعلى نافذة 🎬 (`#ffmo-ask`: طلب اختياري + «ابنِ الحركة»).
  - الإطار يرسل محتوى الشريحة الظاهرة (`op:'slide-info'` → `d-slide`، `slideInfo` في `ffDesignKit`): النص بفواصل الكتل (TreeWalker؛ textContent كان يلصق
    الكلمات)، بلا الحركات المُضمَّنة وشريط المصغّرات والعناصر المستبدَلة؛ العنوان؛ **الألوان** الملوّنة أولًا بوزن المساحة من الخلفيات والتدرّجات وألوان العناوين
    و**محطات تدرّجات SVG** (`fill:url(#id)` — قوالبنا ترسم خلفياتها هكذا فكانت النتيجة أبيض فقط) ثم لون محايد واحد؛ الخط؛ ونص العنصر المحدد إن كانت ستحل مكانه.
  - `POST /api/freeform/{id}/slide-motion` (`FreeformSlideMotionRequest`، صلاحية تعديل، مصادر التصميم ومشروعه وهويته): `SlideMotionMessage` (internal، مختبَرة:
    حركة 3–5 مشاهد تُعرض مصغَّرة في بلوك فنص قليل كبير، count للأرقام، لا ترويسة خارج المسرح، لا تكرار حرفي ولا أرقام مخترعة، ألوان الشريحة وخطها، اللغة،
    اقتطاع النص 6000) ← `GenerateAsync(..., "motion")` نفسه (عقد المحرّك + الفحص + المحاولة الثانية + `query_data`) ← **يُحفظ تصميم «حركة» مستقلًا**
    «حركة: <عنوان الشريحة>» في مشروع العرض برسالتيه واستعلاماته (يُعاد استخدامه ويُعدَّل، وأساس «تحديث من الأصل»). يعيد `{design, html, reply}`.
  - الواجهة `ffmoGenerate`: انتظار بشعار جيم داخل النافذة، يمكن إغلاقها والإدراج يتم عند الاكتمال (ما دام وضع التعديل مفتوحًا على التصميم نفسه، وإلا رسالة بأنها
    في تصاميم الحركة)، ثم الإدراج كالاختيار (مكان العنصر المحدد إن اختير) ورسالة في المحادثة بعدد المشاهد وتذكير بالحفظ و«⚠️» الفحص إن بقي. الفشل يظهر في
    النافذة. علّة أُصلحت: مربع «ضعها مكان…» كان يظهر بلا تحديد لأن `display` يغلب `hidden`.
  - تحقق Playwright (1400 و390) بخادم وهمي: الطلب يحمل النص «جدول المحتويات» بفواصله والألوان `#1c3367, #3a1b61, #f3698d, #3d68c7, #69e2db` والخط Tajawal
    واللغة، الإدراج والتسجيل والرسالة بالتنبيه، 503 يبقي النافذة بالسبب، مكان صورة الفريق مع إغلاق النافذة أثناء البناء؛ 291/291. **البناء الحي بموديل لم
    يُجرَّب هنا.** المرحلة 3 (تحديث من الأصل، التصدير) لم تبدأ.
- **حركة كشريحة مستقلة كاملة ✅** (طلب المستخدم): صف «مكان الحركة» في ذيل نافذة 🎬 (`#ffmo-place`، أزرار اختيار): «داخل الشريحة الحالية» (الافتراضي)،
  «مكان «X» المحدد» (يظهر حين يصلح المحدد، ويُختار افتراضيًا حينها)، و«شريحة مستقلة كاملة بعد الحالية» (لصفحة شرائح فقط) — يسري على الاختيار من القائمة وعلى
  «اطلب من جيم» (`ffmoPlace` + `ffmoPlaceInsert`). الشريحة المستقلة تمر بمسار «إضافة شريحة» نفسه (`ffslInsert({mode:'motion'})` → حفظ فوري إصدارًا والانتقال
  إليها وعودة التعديل، مع زر التراجع؛ `FFSL.motion` يوجّه أخطاءها إلى المحادثة لأن نافذة الشرائح مغلقة): `motionSlide` في `ffDesignKit` = غلاف الشريحة الظاهرة
  نفسه (القسم وإطاره `.frame`) فارغًا تمامًا والحركة `position:absolute; inset:0` بعلامة `data-jeem-slide-motion` (الإطار يُجعل `relative` إن كان static، والقسم
  بلا إطار يأخذ `min-height: min(56.25vw, 100vh)`)، والمسرح يُصغَّر ليملأها. لوحة الخصائص بلا «التخطيط» لها (`motion.full`). تحقق Playwright (1400 و390):
  الخيارات الثلاثة بإخفاء «المحدد» بلا تحديد، الإضافة → 17 شريحة وإصدار «أُضيفت حركة … شريحةً مستقلة» والعرض على 3/17 والتعديل عائد، البلوك بمقاس الإطار
  نفسه (692×389 / 360×203) وتعمل وحدها خارج التعديل، و«اطلب من جيم» كشريحة مستقلة من شريحة نصية → 18؛ من شريحة الحركة نفسها يعتذر «الشريحة بلا نص».
- **زر «🔁 تكرار / 1× مرة واحدة» بجوار «إعادة» ✅** (طلب المستخدم: خيار أن تتوقف الحركة عند انتهائها بدل أن تبدأ من جديد): في شريط الصفحة
  (`#jm-loop` بعد `#jm-replay` بدل مربع «تكرار» القديم في آخر الشريط) وفي الشريط الصغير للحركة المُضمَّنة (`.jm-mini [data-jm=loop]`). زر `aria-pressed`
  بنص يتغيّر وتلميح يشرح الحالة؛ القيمة في `data-loop` (على المسرح في الصفحة، وعلى البلوك في المُضمَّن) فيقرؤها المحرّك كل دورة: بلا تكرار تقف عند آخر مشهد
  مكتملًا وزر التشغيل «تشغيل» يبدأ من الأول. **الحفظ**: الضغط في وضع التعديل يبث `jeem:motion-loop` فيعدّه `ffDesignKit` تغيير تصميم بتراجع (`setLoop`)
  ويُحفظ `data-loop` مع الصفحة؛ خارج التعديل للعرض الحالي فقط؛ وللمُضمَّن أيضًا مربع «تكرار (وإلا تتوقف عند آخر مشهد)» في لوحة الخصائص. `.jm-bar`
  مستثنى من تحرير النص والصور والتحديد في المحرر (كان النقر على أزرار الشريط في التعديل يجعلها نصًا قابلًا للكتابة). نظام الموديل يكتب `data-loop="false"`
  إن طُلب عدم التكرار. تحقق Playwright: ترتيب الشريط تشغيل/إعادة/تكرار، مرة واحدة تقف عند 20/20 على المشهد 4 وتبقى، التكرار يعود للمشهد 1، في المحرر
  (1400 و390) الضغط في التعديل يفعّل الحفظ «تغيير تصميم واحد» بلا تحرير الزر والصفحة المحفوظة فيها `data-loop="false"` بلا الشريط، والشريط الصغير يبدّل
  `data-loop` البلوك؛ 291/291.

## صفحة «للاطلاع» (`screen-viewing`) — كل ما شورك مع المستخدم وله رابط منشور (2026-11-25) ✅

- **القرار** (المستخدم رفض عارضًا جديدًا): الصفحة **تجمع الروابط فقط** كبطاقات بأسلوب معرض تصميم حر، والنقر يفتح الرابط المنشور نفسه
  في تبويب جديد (`<a target=_blank rel=noopener>`) — كل ما يحتاجه المدير (الأرقام الحيّة، التنقّل، التصدير، مساعد جيم) موجود في صفحة الرابط.
- **الخادم** `Controllers/ViewingController.cs` (`/api/viewing`): تصاميم `ListVisibleAsync` (الصلاحية نفسها لـ`FreeformAccess`: بالاسم أو المشروع
  أو المنظمة) **من غير المستخدم** ولها عرض منشور فعّال، ولوحات المتابعة المفعّلة التي له دور فيها (لا مالكها) ولها رابط `/d/` حيّ
  (`ShareStore.ListByHistoryIdsAsync`، أحدث رابط لكل لوحة، أيًّا كان ناشره). صف واحد لكل عنصر (لا تكرار عند وصوله بأكثر من طريق). لكل عنصر:
  `{key: f:<id>|d:<id>, source, kind, title, url, ownerName, sharedVia: user|project|org, publishedAt, editedAfterPublish, widgets?, renderKind?}`.
  `editedAfterPublish` = `UpdatedAt` التصميم بعد `UpdatedAt` العرض بأكثر من دقيقتين. `GET thumb/{designId}` يعيد الصفحة المنشورة للمصغّرة
  (بلا عدّاد المشاهدات ولا بيانات حيّة، بعد التحقق من `FreeformAccess`). مصغّرة اللوحة `WidgetSketch` (النوع/الحجم/العنوان فقط، بلا بيانات ولا SQL).
  عمود جديد `SharedDashboard.UpdatedAt` (يُضبط عند الإنشاء ويُحدَّث في `UpdateSnapshotAsync`).
- **الصلاحية**: شاشة `viewing` في `ScreenAccess.Screens` + `ViewOnly = ["viewing"]` + البادئة `/api/viewing`. زر «👁 اطلاع فقط (للمديرين)»
  (`#user-screens-viewonly`) في نموذج المستخدم. `startApp` صار يحسم الشاشة المسموحة **قبل** تحميل المصادر والملفات والكتالوج، وكل تحميل في
  `try`، و`loadSources`/`loadFiles` تتجاهل رد غير ناجح — كان حساب «اطلاع فقط» يقع في شاشة المحادثة لأن تلك الطلبات تُرفض له بـ403.
- **الواجهة** (app.js قسم «للاطلاع»، `VW`): بند في «المنظمة» بأيقونة `eye` (أُضيفت لـicons.js) وعدّاد `#viewing-badge` يُحمَّل عند الدخول؛ رأس
  وتبويبات «الكل / جديد (بعدّاد) / لي بالاسم» وبحث (العنوان أو اسم المشارِك) و«↻ تحديث» ورقائق الأنواع؛ بطاقات `.ff-card` نفسها (`a.vw-card`)
  بمصغّرة كسولة (iframe صامت `ffSandboxHtml(..., true)`) أو شبكة عناصر اللوحة (`dashGalThumb`)، وشارة «جديد» و«✎ فيه تعديلات لم تُنشر بعد».
  «جديد» محلي لكل مشاهد: `localStorage jeemViewSeen` (مفتاح العنصر ← `publishedAt` آخر فتح)؛ الفتح يزيل الشارة وينقص العدّاد، والعودة للتبويب
  تعيد تحميل القائمة. CSS في ذيل jeem.css (`#screen-viewing`، `.vw-*`).
- تحقق: `ViewingTests` (الاختيار الجاهز وحدود البادئات، مصغّرة بلا بيانات) 293/293. Playwright بخادم وهمي (مسؤول 1400 و390، ومستخدم «اطلاع فقط» تُرفض
  له الواجهات الأخرى بـ403): البند وحده في القائمة والبدء في الصفحة، 4 بطاقات بالمشارِك والتاريخ والتنبيه، 3 مصغّرات صفحات وشبكة لوحة، التبويبات
  (جديد 3، بالاسم 2) والنوع والبحث، النقر يفتح الرابط في تبويب جديد وينقص العدّاد 3→2، بلا أخطاء JS وبلا تمرير أفقي. **على SQL Server حقيقي لم يُجرَّب**.
- **داخل المشروع + منشوراتي (2026-11-25، طلب المستخدم)**: البند انتقل من «المنظمة» إلى صفحات المشروع الحالي (بعد «تصميم حر»، ضمن
  `PROJECT_SCOPED_SCREENS`)، والقائمة مقصورة على المشروع الحالي (`ViewingController.InProject`: مشروع العنصر = الحالي، والعنصر القديم بلا مشروع
  يظهر في كل المشاريع). **منشورات المستخدم نفسه تظهر** (`mine: true`، `sharedVia: "mine"`؛ لوحات المتابعة التي يملكها أيضًا)، ولا تُعدّ «جديدًا»
  ولا تدخل العدّاد. التبويبات: الكل / جديد / مشترك معي / منشوراتي (حلّت «مشترك معي» محل «لي بالاسم»). تنبيه منشوري المعدَّل بعد النشر: «عدّلته
  بعد النشر — حدّث النشر». اختبار `InProject` 294/294، وPlaywright (مسؤول 1400 و390 ومستخدم «اطلاع فقط»): البند تحت المشروع، 5 بطاقات، منشوراتي
  واحدة بتنبيهها، مشترك معي 4، العدّاد 3 لا يتأثر بفتح منشوري، بلا أخطاء وبلا تمرير أفقي.
- **مسؤول المنظمة يرى كل لوحات الكيان المنشورة (2026-12-16)** — بلاغ: لوحة متابعة نشرها مستخدم لا تظهر لمسؤول المنظمة في «التصاميم
  المنشورة» (الويب والجوال). السبب: `HistoryStore.ListAsync` يعيد اللوحات المفعّلة التي يملكها المستخدم أو له دور فيها فقط. الآن
  `ViewingController` يضيف للمسؤول `HistoryStore.ListActiveInEntityAsync(entityId)` (كل اللوحات المفعّلة في الكيان الحالي) كما يرى كل تصاميم
  الكيان، وطريقة المشاركة لها `project` («مع الكيان»). غير المسؤول بلا تغيير (المالك أو صاحب دور). تحقق حي (SQL Server): لوحة لمستخدم آخر بلا دور
  للمسؤول تظهر له بعد النشر.
- **حد الاحتفاظ بالسجل كان يحذف اللوحات المنشورة (2026-12-16)** — بلاغ: لوحة أنشأها المسؤول ونشرها لا تظهر له في «التصاميم المنشورة».
  `HistoryStore.SaveAsync` يُبقي أحدث 60 صفًا لكل مستخدم ويحذف الباقي **ومنها اللوحات المفعّلة**، فمن يكثر البناء (كل سؤال/بناء صف جديد) تُحذف
  لوحته المنشورة ويبقى رابطها `/d/` يعمل بلقطته بلا لوحة خلفه. الآن الحد يحذف المسودّات فقط (`IsActive = 0`)، و`ViewingController` يعرض في
  «منشوراتي» روابط المستخدم الحيّة التي حُذفت لوحتها (`HistoryStore.ExistingIdsAsync`) فتعود المنشورات السابقة. تحقق حي (SQL Server): المسؤول عند 60
  صفًا + 6 مسودّات ← 64 صفًا والمفعّلة الأربع باقية؛ حذف صف لوحة منشورة يدويًا ← تظهر في القائمة بشكل عناصرها. 540/540. **لم يُتحقق من سبب البلاغ
  على خادم المستخدم نفسه** — المرجّح هذا أو نسخة لم تُنشر بعد.
- **علّة مصغّرة لوحة المتابعة أُصلحت (2026-11-26)**: `dashGalThumb` كان يرسم `DASH_GAL_GLYPH[w.type]` حرفيًا، وأنواع اللوحات الحقيقية (`bar`،
  `pie`، `area`، `stages`…) لا مفتاح لها فظهرت كلمة «undefined» داخل الخلية — في «للاطلاع» وبطاقات «لوحات المتابعة» في تصميم حر و14 عنصرًا في
  الكتالوج (pie 5، bar 8، stages 1)؛ وكانت اللوحة الحقيقية تُوزَّع بتراتيب نماذج الكتالوج (أول 4 عناصر «مؤشرات» بعرض 3 أيًّا كان نوعها). الآن
  `dashGalGlyphOf(type)` يحوّل أي نوع إلى شكل موجود، و`dashGalArrange` يوزّع اللوحة التي لا تبدأ بأربعة مؤشرات (ولا `layout` لها) بحسب نوع كل
  عنصر وحجمه (مؤشر/صغير 3، جدول/كبير/كامل 12، وإلا 6؛ حتى 12 عنصرًا) مع صنف `.s12` جديد؛ نماذج الكتالوج بتراتيبها كما كانت. تحقق Playwright
  (1400 و390): لا «undefined» في 244 مصغّرة بالمعرض ولا في «للاطلاع» وتصميم حر، وتوزيع النماذج دون تغيير، بلا أخطاء.

## الكيانات وأنواعها (مشروع / قسم / إدارة…) — المرحلة 1 ✅ أنواع الكيانات والأسماء أمام المستخدم (2026-11-25)

- **القرار** (المستخدم): «المشروع» كيان (entity) اسمه يختلف بحسب الجهة، ولكل كيان نوع، والاسم يتغيّر أمام المستخدم **وفي الكود والقاعدة**. الخطة:
  (1) الأنواع والأسماء في الواجهة ✅؛ (2) إعادة التسمية في كود C#/JS (Project → Entity) مع بقاء القاعدة والـ API؛ (3) إعادة تسمية القاعدة والـ API
  بترحيل تلقائي عند الإقلاع. الاسم في الكود: **Entity**.
- **الخادم**: `Projects/EntityTypeStore.cs` — جدول `dbo.EntityTypes(Id, OrganizationId, Singular, Plural, Icon, Feminine, IsDefault, SortOrder, CreatedAt)`؛
  منظمة بلا أنواع يُنشأ لها «مشروع/مشاريع» افتراضيًا عند أول قراءة (إدراج آمن للتزامن)؛ `Validate` يحذف «ال» من الاسم (يُخزَّن نكرة)، والجمع = المفرد إن غاب،
  والجنس من التاء المربوطة ما لم يُحدَّد، والأيقونة من قائمة ثابتة `Icons`؛ `Resolve(types, typeId)` = نوعه الصريح من منظمته وإلا الافتراضي. عمود
  `Projects.TypeId` (null = الافتراضي). `ProjectsController`: `GET` يعيد `types` و`typeId` الفعلي لكل كيان، `POST {name, typeId}`، و**`PUT /api/projects/{id}
  {name, typeId}`** جديد (المسؤول؛ الاسم المختصر لا يتغيّر). `Controllers/EntityTypesController.cs` (`/api/entity-types`): GET لكل مستخدم في المنظمة
  (`types, icons, usage`)، POST/PUT/DELETE للمسؤول (≤20 نوعًا، اسم مكرر 409، الافتراضي يُنقل بجعل نوع آخر افتراضيًا ولا يُحذف، نوع مستخدَم لا يُحذف 409).
- **الواجهة** (app.js، قسم «الكيانات وأنواعها» قبل `loadCurrentProjectNav`): `ENT.cur` = نوع الكيان الحالي (أول كيان في `/api/projects`)، و`ENT.all` = كلمات
  المجموعة (نوع واحد ← اسمه؛ أكثر من نوع مستخدَم ← «كيان/كيانات»). **الاستبدال الآلي** `entReplace` لعبارات تعني الكيان فقط — «هذا المشروع»، «المشروع
  الحالي/الجديد/…» (بلا التقاط «الحالية» الأطول)، «مشروعك» (التاء المربوطة ← مفتوحة: «إدارتك»)، «بيانات/مصادر/هوية/أعضاء/… المشروع»، «مع/على/في… المشروع»،
  «للمشروع/بالمشروع» — مع الجنس («الإدارة الحالية»، «هذه الإدارة»، «إدارة جديدة»)؛ لا تُستبدل «مشروع» المفردة ولا «المشاريع» لأنها محتوى أعمال في النماذج
  («حالة المشاريع»). يعمل على النصوص و`title/placeholder/aria-label` عند الإقلاع ومع كل إضافة للصفحة (`MutationObserver`)، ويحفظ الأصل لكل عقدة فيعود عند
  تغيير النوع؛ مستثنى `[data-ent-skip]` و`#dash` والعروض التوضيحية وحقول الكتابة، والواجهة الإنجليزية. **شاشة الكيانات** (`data-ent-skip`، نصوصها يدوية في
  `entSyncProjectsScreen`): العنوان «كيانات ثقة»/«أقسام ثقة»، مجموعات بحسب النوع بعنوان وعدد (`.proj-group-head`) عند تعدد الأنواع، شارة النوع وأيقونته على
  البطاقة، زر ✎ لتعديل الاسم والنوع، نافذة الإضافة/التعديل بقائمة النوع وعنوان يتبعه («إدارة جديدة»، «تعديل القسم»)، وزر «⚙ أنواع الكيانات» → `entity-types-modal`
  (صف لكل نوع: أيقونة، مفرد، جمع، مؤنث، افتراضي، عدد الاستخدام، حذف معطَّل للافتراضي والمستخدَم؛ أنواع جاهزة: قسم، إدارة، فريق، وحدة، برنامج، فرع، مبادرة،
  مشروع؛ وإضافة حرة). بند القائمة الجانبية `#nav-entities-text` ومسار الصفحة من `ENT.all`.
- تحقق: `EntityTypeTests` (التطبيع، الجنس، التعديل الجزئي، النوع الفعلي) 297/297. Playwright بخادم وهمي (1400 و390، نوعان: «إدارة» مؤنث حالي و«قسم»): «الإدارة الحالية»
  في القائمة، «ببيانات إدارتك»، «سجل… لهذه الإدارة»، «بيانات الإدارة الحالية» بلا تكرار التاء، نص مضاف بعد الإقلاع يُستبدل ومحتوى اللوحة لا، «كيانات ثقة»
  بمجموعتي «الإدارات 1/الأقسام 2»، تغيير نوع كيان يعيد التجميع، «إدارة جديدة/قسم جديد»، إضافة «فريق» وحذفه، إعادة تسمية «إدارة» ← «وكالة» تحدّث القائمة
  والنصوص فورًا، Escape يغلق، بلا أخطاء وبلا تمرير أفقي. **على SQL Server لم يُجرَّب.**

## الكيانات — المرحلة 2 ✅ إعادة التسمية في الكود والقاعدة والـ API: Project → Entity (2026-11-25)

- **تعديل الخطة**: المرحلة 2 كانت «الكود فقط مع بقاء القاعدة»، لكن Dapper يطابق الأعمدة بأسماء الخصائص والكائنات المجهولة تحدد أسماء JSON،
  ففصل الكود عن القاعدة يعني تحويل أسماء في مئات الاستعلامات — أخطر من تغيير الاثنين معًا. فصارت المرحلة 2 = الكود + الجداول والأعمدة + الـ API معًا،
  والمرحلة 3 = مخططات البيانات `proj_<id>` (مع أسماء الجداول المحفوظة داخل SQL اللوحات والتصاميم والعروض).
- **الكود** (سكربت إعادة تسمية بقائمة صريحة، 105 ملفات C# + app.js): المجلد `Projects/` ← `Entities/` (namespace `ChatToDashboard.Api.Entities`)،
  `ProjectStore` ← `EntityStore`، `Project` ← `Entity`، `ProjectInfo/Request/RoleEntry/Roles` ← `Entity…`، `ProjectsController` ← `EntitiesController`،
  `ProjectId/projectId` ← `EntityId/entityId` و`ProjectKey` ← `EntityKey` في كل مكان، `ResolveCurrentEntityIdAsync`، `EntitySchema`… وفي app.js:
  `ENTITY_SCOPED_SCREENS`، `loadCurrentEntityNav`، `state_entities`، `loadEntities/renderEntities`، `openNewEntityModal`… **لم يُمس عمدًا**
  (معنى «مشروع» التجاري أو مفاتيح محفوظة): `ProjectStudioDataProvider`، `CampaignProjectDataProvider`، `ProjectsOverdue/InTrack/Active`، أسماء الجداول
  الافتراضية `staging_project*`/`board_projects`، أعمدة العقود `project_id`/`projects`، محركات JS (project-studio، task-board، time-tracking)، مفتاح الشاشة
  `projects` ومفتاح التصنيف `projects` في النماذج، معرّفات DOM وأصناف CSS (`new-project-modal`، `proj-card`…)، وأسماء الفهارس في القاعدة.
- **الـ API**: `/api/entities` (والقديم `/api/projects` مسار ثانٍ على المتحكم نفسه مؤقتًا)، والرد `{organization, types, entities}`؛ كل JSON صار `entityId`
  (و`entityName` في اللوحات المنشورة، و`entityCount` في المنظمات).
- **القاعدة** `DataStore.MigrateProjectToEntityAsync` عند الإقلاع بعد ترحيل staging وقبل أي مخزن: `sp_rename` للجدولين `Projects` ← `Entities` و`ProjectRoles`
  ← `EntityRoles`، ثم `ProjectId` ← `EntityId` و`ProjectKey` ← `EntityKey` في **قائمة صريحة** `EntityColumnTables` (31 جدولًا للتطبيق؛ dbo فيه جداول ليست
  من التطبيق لا تُمس)؛ كل خطوة مشروطة (القديم موجود والجديد غائب)، وإن وُجد العمودان تُنسخ القيم للجديد؛ داخل معاملة؛ و**فشله يوقف الإقلاع** (وإلا أنشأت
  المخازن جداول فارغة بالاسم الجديد فتبدو البيانات مفقودة). **أي مخزن جديد بعمود كيان يُكتب بـ`EntityId` مباشرة.**
- تحقق: `EntityRenameMigrationTests` (الشرطية، القائمة الصريحة، ترتيب الجدول قبل أعمدته) 298/298؛ Playwright لشاشة الكيانات على `/api/entities` و«للاطلاع»
  والحركة داخل الشريحة بلا تراجع. **الترحيل على SQL Server حقيقي لم يُجرَّب هنا — خذ نسخة احتياطية قبل أول إقلاع بالنسخة الجديدة (محليًا وعلى Azure)،
  والرجوع لنسخة أقدم بعد الترحيل لا يعمل (تبحث عن الأسماء القديمة).** الأقسام السابقة في هذا الملف تذكر الأسماء القديمة (ProjectStore/ProjectId…) كتاريخ.

## الكيانات — المرحلة 3 ✅ مخططات البيانات `proj_<id>` ← `ent_<id>` (2026-11-25)

- **الكود**: `DataStore.EntitySchema` = `EntitySchemaPrefix ("ent_") + id` (المصدر الوحيد لاسم المخطط)؛ تعابير app.js التي تحذف اسم المخطط من سطر
  المصدر تقبل `(?:ent|proj)_`؛ أمثلة الموديل (AnalyticsTools) وأدوات MCP صارت `ent_`. `ClaudeChat/Mcp/ProjectCatalog.cs` ← `EntityCatalog.cs`.
- **الترحيل** `DataStore.MigrateEntitySchemasAsync` (Program.cs بعد ترحيل الأسماء؛ فشله يوقف الإقلاع؛ معاملة واحدة؛ لا شيء إن لم يبقَ مخطط `proj_<hex>`):
  (1) نسخة احتياطية لكل صف فيه «proj_» في مخطط مستقل **`bak_proj2ent`** (خارج dbo فلا يراه الموديل؛ جدول لكل جدول تطبيق فيه صفوف مطابقة)، (2) استبدال
  `proj_<id>` ← `ent_<id>` حرفيًا لكل معرّف كيان في كل أعمدة nvarchar/varchar لقائمة صريحة `EntitySchemaTextTables` (34 جدولًا: الملفات، اللوحات، الروابط
  المشارَكة، التصاميم وإصداراتها واستعلاماتها، العروض والصفحات المنشورة، المعاني، المحلل، الرسم، التكاملات…؛ **مستثنى** `usage_Log` لحجمه ولأنه سجل تاريخي،
  وجداول الحسابات والمفاتيح والإعدادات)، (3) `CREATE SCHEMA ent_<id>` + `ALTER SCHEMA TRANSFER` لكل جدول (البيانات والفهارس كما هي) + نقل وصف المخطط
  (`MS_Description`) + حذف القديم إن فرغ. حذف `bak_proj2ent` يدويًا بعد التأكد.
- **تحقق حي على SQL Server 2022 حقيقي (حاوية Docker في الجلسة)** للمرحلتين 2 و3 معًا: النسخة السابقة (d2b2f7d) أنشأت القاعدة ورفعت ملفًا (مخطط `proj_…`) وحفظت لوحة
  بـSQL على الجدول + تصميم حر باستعلام وكتلة بيانات + جدول فخ `dbo.KPI` (عمود ProjectId ونص proj_). ثم النسخة الجديدة على القاعدة نفسها: السجل «Migrated 7…» و
  «1 proj_ schema(s) → ent_, 1 table(s) moved, 7 stored row(s) rewritten»؛ `Entities/EntityRoles`، لا أعمدة قديمة إلا في KPI (لم يُمس ونصه كما هو)، الجدول في `ent_…`
  بصفوفه الثلاثة، `repo_Files.TableName` وSQL اللوحة واستعلام التصميم وصفحته كلها `ent_`؛ الدخول، `/api/entities` (والقديم `/api/projects`)، قائمة الملفات، كتالوج
  البيانات، تنفيذ SQL اللوحة المرحَّل (3 صفوف حقيقية)، تحديث بيانات التصميم، ورفع جديد يذهب إلى `ent_` مباشرة؛ وإعادة تشغيل ثانية بلا ترحيل ولا أخطاء. اختبارات 299/299.
- **قبل النشر**: نسخة احتياطية كاملة من القاعدة (محليًا وعلى Azure)؛ الرجوع لنسخة أقدم بعد الترحيل لا يعمل.

## الكيانات في الواجهة الإنجليزية (2026-11-25) ✅

- **ما وُجد**: الواجهة الإنجليزية (`lang=en`) قاموس `I18N_EN` قديم جزئي يترجم النص كاملًا أو يتركه عربيًا (`translateText`)، فمعظم الشاشات الجديدة تبقى
  عربية في الوضع الإنجليزي — **فجوة قائمة خارج هذا الطلب** (ترجمة الواجهة كلها عمل مستقل).
- **الأنواع بالإنجليزية**: `EntityType.SingularEn/PluralEn` (عمودان جديدان بـ`COL_LENGTH`، اختياريان؛ المفرد وحده ← الجمع بـ s؛ إفراغ المفرد يمسح الاثنين؛ الافتراضي
  الجديد «Project/Projects»). الأنواع الجاهزة تحمل الاسمين (Department، Directorate، Team، Unit، Program، Branch، Initiative، Project). نافذة الأنواع: صف لكل نوع
  بخانتين عربيتين وخانتين إنجليزيتين (`.et-names` + `.et-meta`) ونموذج إضافة بأربع خانات. `entEn(t)`: الاسم الإنجليزي وإلا Project لنوع «مشروع» وإلا Entity.
- **العرض بلغة الواجهة** (app.js): `entShow(t)` (العربية = `entWords` + «جديد» متّفقة؛ الإنجليزية = الاسم و`New x`) و`L(ar, en)`؛ تستخدمها القائمة الجانبية (`#sb-current-entity`
  «Current department»، `#nav-entities-text`)، ومسار الصفحة، وشاشة الكيانات كلها («Entities in ثقة»، «Each department has…/click an entity»، «My departments»،
  عناوين المجموعات، شارات النوع، أزرار البطاقة)، ونافذة الإضافة/التعديل («New department»، «Edit directorate»، «Department name»)، ونافذة الأعضاء
  (`#project-roles-title`)، ونافذة الأنواع (`#et-note` والتسميات). الاستبدال العربي الآلي صار يعمل في الوضع الإنجليزي أيضًا على ما بقي عربيًا.
  مدخلات `I18N_EN` جديدة لنصوص شاشة الكيانات ونوافذها **ولكل بنود القائمة الجانبية** (Chat & Dashboards، Freeform Design، For Review، Files…)؛ مسار الصفحة يترجم
  عنوان الشاشة.
- **اسم الكيان نفسه لا يُستبدل** (2026-11-26، ظهر عند تغيير اسم النوع «مشروع» ← «إدارة»): `#current-project-name` في القائمة الجانبية صار
  `data-ent-skip` (كان الاستبدال الآلي يحوّل اسم الكيان «المشروع الرئيسي» إلى «الإدارة الرئيسية» بينما الكارت يعرضه صحيحًا)، وتلميح
  `#current-project-link` يتبع الاسم (كان «المشروع» ثابتًا من الإقلاع). تحقق: بنوع واحد معاد تسميته لا يبقى «مشروع/مشاريع» في شاشة الكيانات
  والقائمة وسماتهما إلا اسم الكيان نفسه.
- **علّة قائمة أُصلحت**: في الوضع الإنجليزي على الجوال كانت القائمة الجانبية تبقى نصف ظاهرة فوق الصفحة وتحجب النقر، لأن إخفاءها `translateX(105%)` مكتوب للـ RTL؛
  الآن `:root[dir="ltr"] .sidebar { translateX(-105%) }` (ذيل قسم الاستجابة في jeem.css).
- تحقق: `EntityTypeTests` (الأسماء الإنجليزية، الاشتقاق، التعديل الجزئي، المسح، الطول) 300/300. Playwright (عربي 1400 و390 بلا تراجع، وإنجليزي 1400 و390): القائمة
  بالإنجليزية كاملة، «Current directorate»، «Entities in ثقة» بمجموعتي «Directorates 1 / Departments 2»، «New department/Edit directorate»، الأنواع الجاهزة بالإنجليزية
  وإضافة «Team» ترسل `singularEn/pluralEn`، Escape يغلق، بلا أخطاء وبلا تمرير أفقي؛ و«للاطلاع» بلا تراجع.

## هوية العرض — المرحلة 2 ✅ اختيار الهوية عند إنشاء تصميم حر (2026-11-26)

- **القرار**: لتصميم حر فقط — **منشئ العروض مستبعد بقرار المستخدم** («في الغالب هنلغي كله ما عدا التصميم الحر»).
- **الواجهة** (app.js، قسم «هوية العرض عند إنشاء تصميم جديد»): شريحة «🎨 الهوية: X» بألوانها في `#ff-attach` بجوار شريحتي النموذج والمصادر
  (`ffRenderIdentityChip`؛ لا تظهر في «لوحات المتابعة»). قبل البناء تفتح لوحة `#ff-id-pick` (بأسلوب لوحة المصادر: الهويات بألوانها وشعارها وخطها،
  ✓ للمختارة، «+ هوية جديدة» يفتح `ff-idm-modal` ويختار الهوية المحفوظة مباشرة عبر `FFIDM.forNew`، Escape/النقر خارجها يغلقان). `FF.identityId`:
  undefined = لم يُختر، '' = الافتراضية، وإلا معرّف؛ «جديد» يعيد ضبطه. أول رسالة في المحادثة تحمل «🎨 الهوية: …». لتصميم قائم تعرض الشريحة هويته
  وتفتح شريط «🎨 الهوية» (المرحلة 1) لتغييرها؛ وللمشاهد عرض فقط.
- **البناء بالموديل**: `generate` يقبل `identityId` للتصميم الجديد → `NewIdentityAsync` (معرّف ليس في مكتبة الكيان = 400) → `BrandAsync` بهويتها
  فيبني الموديل بألوانها وخطها وشعارها، ثم `SetIdentityAsync` على التصميم.
- **نموذج الصفحة الجاهزة** (بلا موديل): `templates/{key}/use` يقبل `identityId` ويحفظه، والواجهة (`ffApplyIdentityToNew`) تعيد تلوين صفحة النموذج
  بالهوية (`ffRebrand` بالربط الافتراضي: ألوان وخط وشعار) وتحفظها إصدارًا ثانيًا «تطبيق الهوية «X»» قبل فتح التصميم؛ الفشل يُبقي ألوان النموذج.
- **التحويل** («⇄ تحويل إلى»): التصميم الجديد يرث هوية الأصل.
- تحقق Playwright بخادم وهمي (1400 و390): اللوحة داخل الشاشة، اختيار «علامة خضراء» → `generate {identityId:i1}` وأول رسالة تذكرها والشريحة تبقى بعد البناء،
  «جديد» يعيدها للافتراضية، نموذج «الأزرق المؤسسي» → `use {identityId:i1}` ثم PUT بصفحة خضراء بخط Cairo، هوية جديدة من اللوحة تُختار تلقائيًا، Escape
  يغلق، بلا أخطاء وبلا تمرير أفقي؛ واختبار شريط الهوية القديم بلا تراجع. 300/300. **على SQL Server والموديل الحقيقي لم يُجرَّب هنا.**

## تطبيق «جيم» للجوال (PWA، `/m`) — المرحلة 1 ✅ الهيكل (2026-11-26)

- الموجز والقرارات وخطة المراحل في `docs/mobile-app-brief.md`. بُني على فرع `mobile-pwa` ودُمج في فرع المنصة (2026-11-26). للاستعراض فقط.
- `wwwroot/m/`: `index.html` (شاشات التحميل/لا اتصال/الدخول/الرئيسية + ورقة «حسابي»)، `app.css` (رموز `/css/tokens.css` على
  `body.jeem-scope`)، `app.js` (دخول بالكوكي `POST /api/auth/login`، `me`، خروج، لغة ar/en في `jeemMobileLang`، المنظمة الأخيرة
  `{slug,name}` في `jeemMobileOrg` — يقبل الاسم أو رابط `/o/…` كاملًا؛ إعادة فحص الجلسة عند العودة للتطبيق)، `manifest.webmanifest`،
  `sw.js` (نطاق `/m/`، يخزّن الغلاف فقط بالشبكة أولًا، **لا `/api/` ولا الصفحات المنشورة**)، وأيقونات `icons/` من شعار الحرف.
- Program.cs: `/m` → `/m/` (قالب «/m» يطابق «/m/» فالتحويل مشروط)، و`/m/{**rest}` يخدم الغلاف؛ `.webmanifest` بنوع
  `application/manifest+json`. المسار الأساسي لا يطلب إلا `/api/auth/*` فيعمل لحساب «اطلاع فقط».
- تحقق حي على SQL Server 2022 (حاوية في الجلسة) + Playwright (iPhone 13، Pixel 7، 390px، تقليل الحركة): 99 فحصًا — الدخول بمنظمة خاطئة/
  كلمة مرور خاطئة/رابط كامل، الجلسة بعد إعادة التحميل، الورقة (تركيز، Escape، أهداف ≥44px)، الإنجليزية LTR، الخروج يمسح الكوكي ويتذكّر
  المنظمة، عامل الخدمة ونطاقه وذاكرته (11 ملفًا بلا `/api`)، العمل بلا اتصال يعرض الغلاف و«لا يوجد اتصال» ثم يتعافى، بلا أخطاء JS وبلا
  تمرير أفقي؛ وحساب «اطلاع فقط» يدخل ويصل إلى `/api/viewing` (200) لا غيره (403).

### المرحلة 2 ✅ — «للاطلاع» في تطبيق الجوال (2026-11-26)

- الرئيسية بعد الدخول = قائمة `GET /api/viewing` (المصدر الوحيد مع `/api/viewing/thumb/{id}`؛ لا طلبات أخرى فتعمل لحساب «اطلاع فقط»):
  تبويبات `role=tablist` (الكل / جديد بعدّاد / مشترك معي / منشوراتي، بالأسهم بحسب الاتجاه وHome/End)، بحث بالعنوان أو اسم المشارِك،
  رقائق الأنواع بأيقونة النوع ولونه وعدده (تمرير أفقي داخلي فقط)، وبطاقة لكل عنصر: معاينة الصفحة المنشورة في إطار `sandbox="allow-scripts"`
  صامت (بلا تركيز/تمرير/شريط شرائح، وبلا حركة مع تقليلها؛ يُحقن محرّك البلوكات والحركة عند الحاجة) تُجلب كسولًا بحد اثنين معًا، أو شكل
  عناصر لوحة المتابعة من `widgets` (نوع وحجم فقط) أو أيقونة المحرّك للتفاعلية؛ شارة «★ جديد»، «✎» للمعدَّل بعد النشر، المشارِك وطريقة
  المشاركة و«نُشر قبل…» بجمع عربي صحيح أو بالإنجليزية. «جديد» محلي بمفتاح المنصة نفسه `jeemViewSeen` (منشوراتي لا تُعدّ جديدة).
  الفتح حتى المرحلة 3: الرابط المنشور في نافذة جديدة. حالات: هيكل تحميل، فارغ لكل تبويب، خطأ بزر إعادة، 403 برسالة صلاحية، 401 يعيد للدخول؛
  التحديث الصامت الفاشل يُبقي القائمة. لا تُخزَّن القائمة ولا المعاينات خارج الذاكرة، والخروج يمسحها.
- تحقق حي على SQL Server (حاوية) ببيانات توضيحية مبذورة (4 تصاميم لمستخدم ثانٍ مشتركة مع المنظمة، تصميم بالاسم، لوحة متابعة برابط ودور):
  Playwright 145 فحصًا على iPhone 13 و390px وPixel 7 بالإنجليزية وتقليل الحركة و820px — 6 بطاقات و5 معاينات معزولة وشكل لوحة بخمسة عناصر،
  التبويبات والأسهم والرقائق والبحث، الفتح في نافذة جديدة يُنقص «جديد» 6→5، التحديث، منشوراتي للمسؤول (2) وجديد بلا منشوراته (4)، تنبيه
  التعديل، 403/خطأ الشبكة/فارغ، الخروج يمسح القائمة؛ بلا أخطاء JS ولا تمرير أفقي ولا طلبات خارج `auth/viewing`.

### المرحلة 3 ✅ — العارض داخل التطبيق + اختيار الكيان + الوضع الليلي (2026-11-26)

- **العارض** (`#scr-viewer`): النقر على بطاقة يفتح الرابط المنشور نفسه (`/p/…` أو `/d/…`) ملء الشاشة داخل التطبيق بشريط فيه رجوع والعنوان
  و«النوع · المشارِك» وزر «فتح في المتصفح»؛ Ctrl/Cmd/Shift أو الزر الأوسط يتركان المتصفح يفتح الرابط. `history.pushState('#view')` فزر الرجوع في
  الجهاز وEscape يغلقانه ويعيدان التركيز للبطاقة؛ القائمة `inert` أثناء العرض؛ طبقة تحميل بالشعار، و«لا يوجد اتصال» بزر إعادة. **الإطار يُنشأ عند كل فتح
  ويُزال عند الإغلاق** — تغيير `src` لإطار قائم يضيف قيدًا في سجل التصفّح المشترك فكان زر الرجوع يرجع الإطار بدل إغلاق العارض (علّة وُجدت بالاختبار).
- **الكيان**: المنصة لا تبدّل «الكيان الحالي» (الخادم يأخذ أول كيان للمستخدم في `ResolveCurrentEntityIdAsync`)، فأُضيف معامل اختياري `entity` إلى
  `GET /api/viewing` و`GET /api/viewing/thumb/{id}` يُقبل فقط إن كان مما يعيده `/api/entities` للمستخدم (`ViewingController.PickEntity`، مختبَرة)،
  و`/api/viewing` يعيد `entityId` الفعلي. في التطبيق شريحة «🏢 <نوع الكيان>: <الاسم>» تظهر لمن له أكثر من كيان وتفتح ورقة اختيار (`role=radiogroup`
  بالأسهم)؛ الاختيار في `jeemMobileEntity` (معرّف فقط) ويُمسح إن لم يعد مسموحًا.
- **التطبيق يتبع كيان المنصة (2026-12-16)** — بلاغ: لوحة متابعة منشورة تظهر في الويب ولا تظهر في التطبيق. السبب: التطبيق كان يحفظ اختيار
  كيان محليًا (`jeemMobileEntity`) من قبل أن يصير للمنصة تبديل حقيقي للكيان، فيعرض كيانًا غير الذي يعمل فيه المستخدم على الويب (أُنشئت اللوحة
  في الكيان الآخر). الآن المفتاح القديم يُحذف عند التحميل، والقائمة على كيان المنصة الحالي، واختيار كيان من الشريحة ينادي `PUT /api/entities/current`
  فيتبدّل في الويب أيضًا (معامل `entity` احتياط لهذه الجلسة إن رُفض). عامل الخدمة `jeem-m-v7`. تحقق Playwright (iPhone 13): مفتاح قديم على الكيان
  الأول والويب على الثاني ← التطبيق يعرض لوحة الثاني ويحذف المفتاح؛ الاختيار من الشريحة يبدّل كيان المنصة؛ بلا أخطاء.
- **شريط «تحديث جديد» (2026-12-16)**: التطبيق المثبَّت يبقى مفتوحًا في الخلفية بنسخة قديمة. `MobileAppVersion` في Program.cs = بصمة SHA-256
  (12 حرفًا) لملفات `m/index.html`، `app.js`، `app.css`، `sw.js`، و`css/tokens.css` (تُعاد عند تغيّر وقت تعديل أحدها)، تُكتب في
  `<meta name="jeem-m-version">` عند تقديم `/m/` وتُعاد من `GET /m/version.json` (`no-store`). `checkUpdate` في app.js يقارن عند الفتح (بعد 2.5 ث)
  وكل عودة للتطبيق وعودة الاتصال وكل 30 دقيقة ← شريط `#upd-bar` أعلى الشاشة «يتوفّر تحديث جديد للتطبيق» بزر «حدّث الآن» (يحدّث عامل الخدمة
  ويمسح مخازن `jeem-m-*` ثم يعيد التحميل) و✕ «لاحقًا» (يخفيه لهذه النسخة في الجلسة). **لا رقم إصدار يدوي**: أي نشر يغيّر هذه الملفات يُظهره.
  تحقق Playwright (iPhone 13، 390 إنجليزي): لا شريط قبل التغيير، تعديل app.css ← الشريط بالنص الصحيح بلا تمرير أفقي، «لاحقًا» يبقيه مخفيًا،
  «حدّث الآن» يعيد التحميل بالنسخة الجديدة بلا شريط. عامل الخدمة `jeem-m-v8`.
- **المظهر** في «حسابي»: تلقائي (يتبع النظام حيًّا) / فاتح / داكن في `jeemMobileTheme`، يُطبَّق بسكربت في الرأس قبل أول رسم؛ الداكن من رموز tokens.css
  + ألوان الأنواع مخلوطة بالسطح + الشعار الداكن + `theme-color`.
- **علّة في المنصة أُصلحت هنا** (`Program.cs` + `ScreenAccess.AppliesTo`): وسيط صلاحيات الشاشات كان يرفض (403) واجهات الرابط المنشور العامة
  (`/api/presentations/by/…`، `/api/share/by/…`) لحساب «اطلاع فقط» **وهو مسجَّل دخوله**، فيرى «الرابط غير موجود أو تم حذفه» في كل صفحة منشورة —
  في التطبيق وفي «للاطلاع» بالمنصة. الآن نقاط النهاية `[AllowAnonymous]` لا تخضع للوسيط (الزائر المجهول يصلها أصلًا)؛ الخاصة ما زالت 403.
- تحقق حي (SQL Server + Playwright، iPhone 13 و390 وPixel 7 بالإنجليزية وتقليل الحركة): 168 فحصًا — الكيانان والتبديل والحفظ بعد إعادة التحميل وتجاهل كيان
  غير مسموح وإخفاء الشريحة لمن بلا أدوار، العارض بمحتوى العرض المنشور الفعلي (لا رسالة الخطأ) ولوحة `/d/` بعناصرها، الرجوع/Escape/زر الجهاز، بلا اتصال
  ثم إعادة، الداكن/الفاتح/التلقائي؛ بلا أخطاء JS ولا تمرير أفقي، والتطبيق لا يطلب إلا `auth/viewing/entities`. اختبارات الوحدة 302/302، واختبار المرحلة 1 99/99.

### المرحلة 4 ✅ — التحقق الشامل والتوثيق (2026-11-26)

- **إصلاحان وجدهما التحقق**: (1) التباين: الحرف الأول في الصورة الرمزية وشارة «★ جديد» كانا نصًا أبيض على أزرق الهوية
  (4.47:1 فاتح، 2.62:1 داكن لأن أزرق الوضع الداكن أفتح) — صارا على `--m-solid` (`#0F6DA6`، معرَّف على `.jeem-scope` في app.css)
  في الوضعين؛ (2) على الشاشات القصيرة (الجوال بالعرض) كان تمرير شاشة الدخول إلى زرها ينتقل إلى الرئيسية فيختفي سطر الترحيب تحت
  الشريط العلوي — `show()` صار يعيد التمرير إلى الأعلى عند تبديل الشاشة. إصدار عامل الخدمة `jeem-m-v4`.
- **التحقق** (SQL Server 2022 في حاوية + Playwright، 113 فحصًا): iPhone SE، عرض 320px، Galaxy S9+، iPhone 13 بالعرض، iPad Mini،
  الوضع الداكن، وتقليل الحركة مع الداكن — بلا تمرير أفقي في الدخول والرئيسية والورقتين والعارض، أهداف لمس ≥44px، العارض يملأ الشاشة،
  وفحص **axe-core** (WCAG 2.1 A/AA، بعد انتهاء حركات الفتح؛ الإطارات مستثناة) بلا مخالفات في الدخول والرئيسية و«حسابي» واختيار الكيان
  والعارض؛ لوحة المفاتيح وحدها من الدخول حتى فتح بطاقة وإغلاقها مع حلقة تركيز ظاهرة؛ قابلية التثبيت (نوع البيان وحقوله، الاتجاه
  واللغة، أيقونات 192/512/maskable كلها متاحة، apple-touch-icon، عامل خدمة يتحكم في الصفحة بنطاق `/m/`، ذاكرة واحدة بإصدارها بلا
  `/api/` ولا صفحات منشورة) والإقلاع بلا اتصال يعرض «لا يوجد اتصال». واختبارات المرحلتين 1 (99) و3 (168) بلا تراجع.
- التوثيق: بطاقة «7.7 تطبيق «جيم» للجوال» في `docs/features/07-publishing.md`، وبندان في `11-limits.md` (الإشعارات/بلا اتصال/خارج الشبكة
  غير منفَّذة؛ التثبيت على جهاز حقيقي عبر HTTPS لم يُجرَّب).
- **لم يُجرَّب**: التثبيت الفعلي على iOS/Android عبر HTTPS (يحتاج نشرًا)، والوصول من خارج الشبكة (VPN).

## تبديل الكيان الحالي (مساحة العمل) (2026-11-26) ✅

- **العلّة** (صورة المستخدم: أضاف «قسم المبيعات» ولا يظهر في القائمة الجانبية إلا «المشروع الرئيسي»): لم يكن هناك تبديل أصلًا — كل مستخدم
  مربوط دائمًا بأول كيان في المنظمة (المسؤول) أو أول كيان له فيه دور، والكيانات الأخرى سجلات فقط («سيُربط بمساحة عمل خاصة قريبًا»).
- **الخادم**: جدول `dbo.UserCurrentEntity(UserId PK, EntityId, UpdatedAt)` في `EntityStore.EnsureSchemaAsync`؛ `ResolveCurrentEntityIdAsync` (الدالة الوحيدة
  التي تحسم «الكيان الحالي» لكل الشاشات والواجهات: المحادثة، اللوحات، التصاميم، الملفات، المصادر، للاطلاع…) تقرأ اختيار المستخدم أولًا ما دام الكيان في منظمته
  وله فيه دور (أو مسؤول)، وإلا السلوك القديم. `CanWorkInAsync` (مسؤول: أي كيان في منظمته؛ غيره: كيان له فيه دور فقط — أُلغي الإسناد لأول كيان، انظر «المستخدم بلا دور» أدناه)،
  `SetCurrentChoiceAsync`. API: `GET /api/entities` يعيد `currentId`، و`PUT /api/entities/current {entityId}` (403 برسالة لكيان لا يحق له).
- **الواجهة** (app.js، قسم «قائمة الكيانات في الشريط الجانبي»): بطلب المستخدم لا زر «تبديل» ولا قائمة منسدلة — كل كيانات المستخدم تحت بعضها في
  القائمة الجانبية (`#entity-nav`، `entRenderNavList`): الحالي مفتوح بصفحاته (`#current-project-item`) والباقي بنود `li.proj-item.ent-other` بالترتيب
  نفسه؛ النقر على أي منها `entSwitchTo(id)` → PUT ثم `location.reload()` (ذاكرات الشاشات كلها للكيان السابق). مع أكثر من كيان يصير عنوان القسم جمع النوع
  («الأقسام»، أو «الكيانات» للأنواع المختلطة) بدل «القسم الحالي». شاشة الكيانات: «مساحة العمل النشطة الآن» للحالي و«اضغط للانتقال إلى مساحة عمله» لغيره،
  والنقر على الكارت يبدّل. `ENT.list`/`ENT.entityId` (لا تخلط مع `ENT.currentId` = معرّف **نوع** الكيان الحالي). تحقق Playwright (1600 و390 والإنجليزية):
  الكيانان تحت بعضهما والحالي بصفحاته، النقر على الآخر يبدّل ويعيد التحميل، بلا أخطاء وبلا تمرير أفقي.
- **تحقق حي على SQL Server 2022 (حاوية Docker)**: رفع ملف في «المشروع الرئيسي» يظهر في قائمة الملفات، التبديل إلى «قسم المبيعات» → القائمة فارغة و`currentId`
  الجديد، معرّف غير صالح → 403، الرجوع → الملف يعود. Playwright (1600 و390 والإنجليزية) بخادم وهمي: الزر والقائمة بالمجموعتين، Escape، التبديل من القائمة
  ومن الكارت يعيد التحميل على الكيان الجديد («القسم الحالي»)، بلا أخطاء وبلا تمرير أفقي. 303/303.
- **قيد**: الكيان الجديد يبدأ فارغًا (لا ملفات ولا لوحات) — البيانات لا تُنسخ بين الكيانات.
- **المحتوى القديم بلا كيان يُسند لأول كيان في منظمته** (بطلب المستخدم): `DataStore.BackfillOrphanEntitiesAsync` عند كل إقلاع (Program.cs بعد إسناد الحسابات
  للمنظمة الافتراضية، **قبل** إسناد الملفات/التكاملات الباقية للكيان الافتراضي؛ في try مستقلة وكل جدول في محاولة مستقلة فلا يوقف فشلُه الإقلاع) لجداول
  `OrphanEntityTables` (DashboardHistory، FreeformDesigns، FreeformTemplates، Decks، PublishedDashboards، AnalystConversations، repo_Files، ExternalIntegrations):
  `EntityId` الفارغ ← أقدم كيان في منظمة الصف — من `OrganizationId` إن وُجد، وإلا من حساب صاحبه (`OwnerId/CreatedByUserId/UserId/CreatedBy` → `AppUsers`)، وإلا
  المنظمة الافتراضية (`OrphanBackfillSql`، مختبَر؛ COALESCE بمعامل واحد خطأ نحوي فيُكتب التعبير مباشرة). آمن للتكرار. **قائمة تصاميم تصميم حر** (`ListVisibleAsync`)
  صارت بحسب الكيان الحالي: المسؤول يرى كل تصاميم كيانه، والمستخدم تصاميمه وما شورك مع الكيان فيه؛ وما شورك مع المنظمة أو بالاسم يظهر في كل الكيانات (كانت كل
  تصاميم المنظمة تظهر للمسؤول في كل كيان). تحقق حي على SQL Server: لوحة وتصميمان وعرض بلا كيان في منظمتين ← كلٌّ إلى أول كيان في منظمته (تصميم المنظمة الثانية
  بلا `OrganizationId` عبر حساب صاحبه)، «قسم المبيعات» يعرض صفرًا ثم التصميم بعد مشاركته مع المنظمة، والمنظمة الثانية لا ترى غير تصميمها؛ بلا أخطاء إقلاع. 307/307.

## ترجمة الواجهة الإنجليزية كلها — المرحلة 1 ✅ النصوص الثابتة (2026-11-26)

- **الآلية كما هي** (`I18N_EN` + `translateText`/`translateNode` + مراقب DOM في الوضع الإنجليزي): مطابقة جزئية بالأطول أولًا، ولا يُقبل ناتج يبقى فيه حرف عربي.
  الجديد: القاموس الموسّع في **`wwwroot/js/i18n-en.js`** (`window.JEEM_I18N_EN`، يُحمَّل قبل app.js ويُدمج في `I18N_EN`) — **أي نص واجهة عربي جديد يُضاف هناك
  مع ترجمته**. «المشروع» بمعنى الكيان يُترجم **workspace** ليصح مع أي نوع كيان؛ الأسماء العامة للكيان (مشروع/مشاريع/مشروع جديد) لا تُضاف لأن كود الكيانات
  يكتبها بالإنجليزية بحسب النوع.
- **إصلاحات في الآلية**: (1) المطابقة على النص بعد طيّ المسافات (`\s+` ← مسافة) — نصوص index.html الطويلة تمتد على أسطر فلم تكن تطابق مفاتيحها؛ (2) `textarea/pre/code`:
  تُترجم سماتها (placeholder…) لا محتواها، والعنصر القابل للتحرير **وهو قيد الكتابة** لا يُترجم (لا تُستبدل كلمة أثناء الكتابة)؛ (3) `data-empty`/`data-placeholder`
  أُضيفا لـ`I18N_ATTRS` لأن CSS يعرضهما بـ`attr()`.
- **المغطّى**: كل نصوص `index.html` (587 نصًا: الشاشات العشرون والنوافذ الأربعون والتلميحات والـplaceholder) + نصوص الحالات الفارغة التي يولّدها الكود في الشاشات.
- **أداة الفحص** (scratchpad `i18n/crawl2.js`، Playwright بالإنجليزية على خادم وهمي): تزور الشاشات العشرين وتفتح النوافذ الأربعين وتسرد النص العربي الظاهر (عدا محتوى
  اللوحات والمعاينات التوضيحية والإطارات). النتيجة: **صفر** في كل الشاشات بحالتها الفارغة وكل النوافذ (عدا عنوان نافذة الكيان الذي يكتبه كودها عند الفتح).
- **المرحلة 2 ✅ — النصوص التي يولّدها الكود** (2026-11-26):
  - **قواعد بنمط** `window.JEEM_I18N_EN_PATTERNS` في i18n-en.js (178 قاعدة): المفتاح العربي فيه `{}` لكل جزء متغيّر والقيمة الإنجليزية `{1}`، `{2}`…
    (`'{} عنصر':'{1} widgets'`، `'من {} · {}':'From {1} · {2}'`). تُترجَم إلى `I18N_PATTERNS` (regex مرتبة بأطول جزء ثابت) ويجرّبها `translateText` بعد
    القاموس إن بقي حرف عربي؛ كل جزء متغيّر يُترجم بدوره (عمق 2) فيبقى اسم المستخدم/التصميم عربيًا داخل الجملة الإنجليزية.
  - القاموس صار ~1,776 مدخلًا (نصوص الكود، وقسم لقيم السمات title/aria-label/placeholder في HTML المولَّد، و«،» → «,»).
  - **من المصدر**: `uiLocale()` (en-GB/ar-EG) بدل `'ar-EG'` الثابت في 19 تنسيق تاريخ/رقم، `ffAgo` بفرع إنجليزي («2 hours ago»)، و`ffShareLabel`
    يكتب الإنجليزية مباشرة.
  - **أي نص عربي جديد يولّده الكود** يُضاف إلى `JEEM_I18N_EN` (ثابت) أو `JEEM_I18N_EN_PATTERNS` (بأرقام/أسماء).
  - تحقق Playwright بالإنجليزية ببيانات مملوءة (خادم وهمي): صفر نص عربي ظاهر في الشاشات العشرين ونوافذها (عدا اسم الكيان وبيانات المستخدم)،
    وكل القواعد والثوابت تُترجم في المتصفح؛ والعربية بلا تغيير. 307/307.
  - **خارج النطاق**: المحركات التفاعلية (dash-kit وأخواتها) ومعاينات المعرض التوضيحية ومحتوى صفحات تصميم حر وردود الموديل؛ ونوافذ alert/confirm
    تُترجم فقط إن كان نصها في القاموس؛ وبعض ترجمات المقاطع تخمين للسياق.
## نموذج «لوحة أداء المتجر» في لوحات المتابعة (2026-11-26) ✅

- **الطلب**: نموذج في «لوحات المتابعة» يماثل نموذج الشرائح الجاهز «لوحة أداء المتجر الزرقاء» (`sl-blue-store-performance-dashboard`).
- **الكتالوج**: `Templates/BuiltinDashboardsStorePerformance.cs` (مكتوب يدويًا كمتتبع الفرص، يُلحق بـ`BuiltinTemplates.Dashboards`)، المفتاح
  `pl-store-performance` (**لا يُعاد تسميته**)، فئة sales، 3 صفحات بعناوين بطاقات الشرائح نفسها: «مؤشرات المبيعات» (الإيرادات، صافي الربح،
  صافي الدخل لكل قدم مربع، معدل الاحتفاظ، المبيعات لكل قدم مربع حسب الموقع، الوحدات لكل معاملة، المبيعات حسب المنتج والسنة)، «المناطق والمتاجر»
  (4 مؤشرات، جدول إيرادات المتاجر الرئيسية بأعمدة الشريحة، المبيعات حسب الفئة، حسب المنطقة، معدل التحويل `radial-gauge`، قيمة السلة)، و«الاستراتيجية
  والمخزون» (4 مؤشرات، أكثر المنتجات مبيعًا هذا العام/السابق، الزوار مقابل العملاء، سعر الوحدة، الفعلية مقابل المتوقعة حسب الفئة/المنطقة). الموجز
  يبني كل شيء من سجل مبيعات واحد ولا يلفّق المساحة والزوار والمتوقع والخصم/التكلفة (noData بسببها).
- **المعاينة**: مدخل بالعناوين والصفحات نفسها حرفيًا في **آخر** `wwwroot/js/dash-library.js` (`JEEM_DASH_LIBRARY.push`، خارج الجزء المولَّد) بأرقام
  الشرائح التوضيحية وجدول المتاجر الستة. يظهر تلقائيًا في معرض «لوحات المتابعة» وفي نوع «لوحة» بتصميم حر (`d:pl-store-performance`).
- اختبار `StorePerformanceTemplateTests` (الكتالوج، الأنواع المسموحة، تطابق العناوين مع مدخل المعاينة) 308/308؛ Playwright للمعاينة (1400 و390): الصفحات
  الثلاث بمؤشراتها ورسومها والجدول، بلا أخطاء وبلا تمرير أفقي. الكتالوج صار 244 لوحة (حُدِّث في `home.html`). **البناء الحي بموديل لم يُجرَّب هنا.**

## نافذة المستخدم بتبويبات (2026-11-26) ✅

- بطلب المستخدم: نافذة إضافة/تعديل المستخدم (`#user-modal`) صارت ثلاثة تبويبات (`.um-tabs`، `role=tablist`): «البيانات الأساسية»
  (الاسم، الاسم المعروض، طريقة الدخول، كلمة المرور، الدور، نشط)، «صلاحية الأنظمة»، «صلاحية الشاشات» (مع ملاحظة للمسؤول بدل الكتلة).
  المعرّفات كما هي. `umSetTab(name, focus)` في app.js؛ الأسهم بحسب الاتجاه وHome/End؛ `openUserModal` يبدأ بالأساسي؛ مستمع `invalid`
  (طور الالتقاط) على النموذج ينقل للتبويب الذي فيه الحقل الناقص. الأنماط في ذيل jeem.css. تحقق Playwright (1400، 390، الإنجليزية، الداكن):
  التبديل بالنقر والأسهم، الاختيار الجاهز، ملاحظة المسؤول، الانتقال للحقل الناقص، الحفظ بالحمولة الصحيحة، بلا أخطاء وبلا تمرير أفقي.
- رسالة «لا يوجد عناصر بعد» في قوائم الصلاحيات كانت تأخذ `height:70vh` من `.empty` العامة؛ `.perm-list .empty` صارت بحجمها، ونص الأنظمة
  الفارغة «لا توجد أنظمة خارجية مفعّلة…».
- **تبويب رابع «صلاحية الكيانات»**: صف لكل كيان في المنظمة (أيقونة نوعه، الاسم، النوع) بقائمة بلا وصول/مشاهد/محرّر/مالك (أثرها الفعلي: أي دور يُدخله الكيان؛ المالك والمحرّر فقط ينشران في «اللوحات المنشورة» ويعدّلون الهوية؛ جمهور «المالكون» يفرّق المالك عن المحرّر؛ ولا تقيّد البناء والمحادثة — تلك «صلاحية الشاشات»). الخادم:
  `GET /api/entities/user-roles/{userId}` (كيانات المنظمة بدور المستخدم) و`PUT …/user-roles/{userId} {roles:[{entityId, role}]}` يستبدل كل أدواره
  (الغائب = بلا دور؛ كيان خارج المنظمة 400) — للمسؤول فقط. الواجهة (`UM_ENT`، `umLoadEntities/umRenderEntities/umSaveEntities`): مستخدم جديد يأخذ
  القائمة من `/api/entities`، والأدوار تُحفظ بعد حفظ المستخدم (بمعرّف رد الإنشاء)؛ دور «مسؤول» يخفي القائمة بملاحظة ولا يُرسلها؛ فشل حفظ الأدوار
  يُبقي النافذة برسالة. التبويبات شبكة 2×2 على ≤520px. تحقق Playwright (1400، 390، الإنجليزية، الداكن): الأدوار الحالية تُعرض، التعديل يرسل الحمولة
  الصحيحة، المستخدم الجديد يُحفظ ثم أدواره على `u9`، ملاحظة المسؤول، بلا أخطاء وبلا تمرير أفقي.

## المستخدم بلا دور في أي كيان لا يرى أي كيان (2026-11-26) ✅

- **قرار المستخدم**: كان المستخدم العادي بلا أي دور يُسند تلقائيًا إلى أول كيان في المنظمة — أُلغي. `ResolveCurrentEntityIdAsync` تعيد null له
  و`CanWorkInAsync` لا تقبل إلا كيانًا له فيه دور. ولأن مخازن كثيرة تعامل `entityId` null بلا تصفية (`RepositoryStore/IntegrationStore/HistoryStore.ListAsync`)،
  أُضيفت **بوابة** `Entities/EntityGate.cs` في وسيط Program.cs (قبل صلاحيات الشاشات): مستخدم غير مسؤول بلا دور في منظمته (`EntityStore.HasAnyRoleAsync`)
  يُرفض له كل `/api/*` غير العام بـ403 `{error, code:"no_entity"}` عدا `auth`، `entities`/`projects`، `entity-types`، `templates`، `presentations`، `organizations`.
  **أي واجهة جديدة لا تتعلق بكيان وتلزم هذا المستخدم تُضاف إلى `EntityGate.Exempt`.**
- **الواجهة**: `startApp` ينتظر `loadCurrentEntityNav` أولًا؛ `state.noEntity` (لا كيانات وغير مسؤول) → شاشة `screen-no-entity` («لم تُضف إلى أي كيان بعد» + إرشاد
  لتبويب «صلاحية الكيانات» + «إعادة التحميل»)، و`showScreen` يحوّل إليها أي شاشة عدا «العروض التقديمية»، و`entApplyNoEntity` يخفي قسم الكيان وبنود القائمة الأخرى.
- تحقق حي على SQL Server 2022 (حاوية): مستخدم جديد بلا دور → `entities` فارغة و`currentId` null، `auth/me` و`templates` 200، `repository/files`/`freeform`/`history`/
  `sources`/`viewing` 403 `no_entity`، التبديل لكيان 403؛ إضافته محرّرًا في «قسم المبيعات» من `PUT user-roles` → يرى الكيان وحده والواجهات 200؛ المسؤول 200؛ كيان مجهول 400.
  Playwright (1400، 390، الإنجليزية، مستخدم بكيان، مسؤول): الشاشة والقائمة المخفية، وبلا تغيير لمن له كيان. اختبارات `EntityGateTests` 323/323.

## مفاتيح تشغيل/إيقاف في نافذة المستخدم (2026-11-26) ✅

- **«صلاحية الأنظمة» بالشكل نفسه**: «الوصول لكل الأنظمة» مفتاح في رأس الكتلة بوصف، وقائمة `#user-systems-list.um-sw-list` بصف لكل نظام (أيقونة `#i-database`) ومفتاح، وبلا أنظمة رسالة داخل القائمة.
- بطلب المستخدم: **«صلاحية الكيانات» صارت خيارين** (مفعّل/موقوف) بدل قائمة الأدوار الأربعة — صف لكل كيان (أيقونة نوعه، الاسم، النوع)
  بمفتاح `.switch`؛ التفعيل يُبقي الدور السابق إن وُجد وإلا `editor` (يرى الكيان وينشر فيه ويعدّل هويته)، والإيقاف = بلا دور. الخادم كما هو
  (`PUT user-roles`). **«صلاحية الشاشات» قائمة رأسية** (`#user-screens-list.um-sw-list`، أقصى ارتفاع 340px بتمرير): صف لكل شاشة بأيقونتها من
  القائمة/الشريط ومفتاح، و«الوصول لكل الشاشات» صار مفتاحًا في رأس الكتلة بوصف، و«اختيارات جاهزة:» قبل الزرين. `umSwitchRow` في app.js مشترك
  بين القائمتين؛ قيمة كل مفتاح في `input.value` فالحفظ (`input:checked`) لم يتغيّر. قاعدة `.switch` في LTR تنقل المقبض يمينًا. تحقق Playwright
  (1400، 390، الإنجليزية، الداكن): الحالات الحالية تُعرض، النقر على الصف يبدّل، الحفظ بالحمولة الصحيحة، الجديد يُحفظ ثم أدواره، بلا أخطاء وبلا تمرير أفقي.


## «الدخول كمسؤول» من شاشة المنظمات لمالك المنصّة (2026-11-26) ✅

- **الطلب**: مالك المنصّة المستقل يدخل أي منظمة بصلاحية مسؤولها الكاملة من زر في جدول «المنظمات»، ويعود لإدارة المنصّة.
- **التصميم**: لا تعديل لهوية الجلسة على حساب المالك (منظمته null وكثير من المسارات تعامل null بلا تصفية) — بل **حساب دعم حقيقي داخل كل منظمة**:
  `UserStore.EnsurePlatformSupportAccountAsync` ينشئ عند أول دخول `__platform_owner__` («مالك المنصّة»، Admin، نشط، كلمة مرور عشوائية لا تُعرف)
  أو يعيد تفعيله. **مخفي** من `ListByOrganizationAsync`/`CountByOrganizationAsync`/`SearchAsync` (فلا يظهر في «المستخدمون» ولا عدد المستخدمين ولا
  المشاركة)، و`UsersController` يرفض تعديله/حذفه (404) وإنشاء أي اسم يبدأ بـ`__` (`IsReservedUsername`)، و`/api/auth/login` يرفضه.
- **API** (`AuthController`): `POST /api/auth/enter-org/{orgId}` (لمالك مستقل نشط فقط، المنظمة نشطة) يسجّل الدخول بحساب الدعم مع مطالبتين
  `ImpersonatedBy`/`ImpersonatedByName`؛ `POST /api/auth/return-to-platform` يعيد الدخول بحساب المالك من المطالبة بعد التحقق أنه ما زال مالكًا نشطًا.
  `GET /api/auth/me` يعيد `impersonatedBy` و`organizationName` في هذه الجلسة. كل ما يُنشأ داخل المنظمة يُنسب إلى «مالك المنصّة»، والدخول يُسجَّل تحذيرًا.
- **الواجهة**: زر «الدخول كمسؤول» (`data-enter-org`) لكل منظمة نشطة، وشريحة `#imp-chip` في الشريط العلوي «أنت داخل «X» كمسؤول بصفتك مالك المنصّة»
  بزر «العودة لإدارة المنصّة» (`#imp-return`).
- تحقق حي على SQL Server 2022 (حاوية): المالك 403 على بيانات المنظمات قبل الدخول، بعده كل واجهات المنظمة 200 (المنظمات 403 لأنه داخلها)، حساب الدعم
  لا يظهر لمسؤول المنظمة ولا يُحذف ولا يُنشأ اسمه ولا يدخل بكلمة مرور، مسؤول المنظمة لا يستطيع enter/return، العودة تعيد المالك، والدخول ثانية يعيد
  استخدام الحساب. Playwright (1400، 390، الإنجليزية): الزر، الدخول للمحادثة كمسؤول بالشريحة وقائمة الإدارة، العودة إلى «المنظمات» بوضع المنصّة، بلا أخطاء.

## صفحة «الإعدادات» بتبويبين و«الاستهلاك» لمالك المنصّة (2026-11-26) ✅

- **الإعدادات** (`screen-settings`): تبويبا «الموديلات» و«مفاتيح الموديلات» (`.set-tab`، `setSetTab` في app.js بالأسهم وHome/End). محتوى شاشة
  «مفاتيح الموديلات» انتقل كما هو إلى `#set-panel-keys` (المعرّفات نفسها، `loadLlmKeysPage` عند فتح التبويب)؛ `screen-llm-keys` بقي عنصرًا فارغًا
  و`showScreen('llm-keys')` يفتح تبويب المفاتيح، وبند القائمة الجانبية مخفي. تبويب الموديلات: «الموديل المستخدم حاليًا» صار شارة بجوار عنوان
  «موديل اللوحات والمحادثة»، والبطاقات الخمس في شبكة عمودين (≤1000px عمود)، والمزوّدون رقائق أفقية، والوصف الطويل سطران يتوسّع بالنقر/Enter
  (`.set-desc`)، وأزرار الحفظ موحّدة. الأنماط في ذيل jeem.css (`#screen-settings …`).
- **الاستهلاك** (`/usage`): كان لمسؤول أي منظمة ويعرض نداءات **كل المنظمات** — صار `UsageController` بسياسة `PlatformOwner` و`/api/usage` ضمن
  `PlatformGate.Allowed`، والبند انتقل من قائمة «الإدارة» إلى قائمة «المنصّة»؛ `usage.html` يعرض «هذه الصفحة لمالك المنصّة وحده» عند 401/403.
- تحقق حي (SQL Server + Playwright 1600/390/الإنجليزية): التبويبان، البطاقات، توسيع الوصف، المفاتيح تُحمَّل، التحويل من `llm-keys` والرابط؛ الاستهلاك:
  المالك 200 والبند ظاهر في «المنصّة»، مسؤول المنظمة (وجلسة «الدخول كمسؤول») 403 بلا البند والصفحة بالرسالة؛ بلا أخطاء وبلا تمرير أفقي.

## الدفعة الثانية من نماذج الشرائح الجاهزة (2026-11-29) ✅

- دُمج فرع `templates/batch-1` ثانيةً: 111 نموذج شرائح جديدًا كمجلدات تحت `wwwroot/templates/freeform/` (المجموع 168 مجلدًا + «الأزرق المؤسسي»؛
  المجلد 65MB). لا تغيير في الكود — المحمِّل `FreeformFolderTemplates` يلتقطها عند الإقلاع. أعداد `home.html`: الشرائح 175، والمجموع «+430».
- تحقق: 342/342 (اختبار المجلد الحقيقي يقبلها كلها)، و444 تحميل صفحة في Playwright (111 × عربي/إنجليزي × 1280/390): صفر أخطاء JS وصور مكسورة
  وتمرير أفقي، وعدد الشرائح = الأقسام، و`goToSlide` معرَّفة. أُصلح هنا وصف صور (`alt`) عربي في `en.html` لنموذجَي `sl-corporate-pro`
  و`sl-corporate-strategy-planning`. ملاحظة `sl-business-case-study/en.html` (أوصاف عربية) ما زالت مفتوحة.
- **لم يُجرَّب**: المعرض بـ168 بطاقة على الخادم الحقيقي (المعاينات كسولة)، وزمن النشر على Azure مع حجم المجلد.

## حذف نماذج الشرائح البنيوية الأولية (2026-11-29)

- بطلب المستخدم حُذفت من `FreeformTemplates.Builtin` نماذج الشرائح الستة التي كانت موجزًا بنيويًا بلا صفحة (بطاقاتها رسم تخطيطي):
  `sl-launch`، `sl-qbr`، `sl-kickoff`، `sl-company`، `sl-training`، `sl-status`، مع ترجمتها في `FreeformTemplateI18n`. بقي «الأزرق المؤسسي»
  وكل نماذج المجلدات. تصميم قديم بُني على أحدها يبقى كما هو (شريحة النموذج فقط لا تظهر عند فتحه). نوع «شرائح» صار كله نماذج صفحات جاهزة
  (169)، و`home.html` «+420». نماذج الأنواع الأخرى البنيوية (مستند/تصميم/لوحة/حركة) لم تُمس. 342/342.

## ربط رسمة قالب داخل SVG مشترك بحجم الشريحة (2026-11-29) ✅

- **العلّة** (سؤال المستخدم بصورة شريحة «ملخص الميزانية» في `sl-project-update`): الحلقة والأعمدة يرسمهما سكربت القالب في عنصر واحد
  `svg#budget-chart` بحجم الشريحة و`pointer-events:none`، فالنقر لا يصل إليه أصلًا و`chartHost` يتجاهل ما فوق 80٪ من الشريحة — فلا يظهر
  «ربط ببياناتك». فحص النماذج الـ168: 52 رسمة يرسمها سكربت في 20 نموذجًا لم تكن تُكتشف (35 SVG بحجم الشريحة في 12 نموذجًا، و17 صغيرة بلا نص).
- **المحرر** (`ffDesignKit`): `regionAt(e, t)` في `onDown` — لكل SVG في الشريحة (الذي نُقر داخله أولًا) `clustersOf` يجمّع أشكاله عناقيد
  بالتقارب المكاني (فجوة 3.5٪ من عرضه، مع استبعاد ما يغطي >70٪ منه)، والعنقود تحت نقطة النقر هو «الرسمة» (`region`: ≥3 أشكال، أو شكلان فيهما
  قوس لحلقة النسبة). النقر على خلفية الشريحة أو عنصر زخرفي بلا نص يكفيه الوقوع داخل حدود العنقود؛ وفوق عنصر آخر يلزم شكل مرسوم تحت النقطة
  (`isPointInFill/Stroke`، لا يتأثر بـpointer-events)؛ والنقر على **حروف** نص (`onGlyph`: عقد النص وحدها) يبقى لتعديل النص دائمًا. التحديد
  `sel = svg` مع `region` وإطار عائم `#ff-region-mark` (يُزال عند الحفظ) بدل إحاطة الـ SVG كله؛ `info()` يعيد `bind {kind:'chart', w, h, type}`
  (`regionType`: donut/bar/line) و`region:true` (لا «التخطيط» ولا «المظهر» ولا تكرار/أعلى؛ **الحذف يحذف الرسمة المحددة وحدها** `deleteRegion`).
  `refArea` = إطار `.frame` لا الشريحة بهوامشها (كانت نسبة الـ80٪ تتغيّر مع مقاس المعاينة). `chartHost` للـ SVG الصغير بلا نص: معرّف، أو صنف
  مختصر (`ch|cv|dn|ring|rings|lines|spark`)، أو مربّع فيه قوسان؛ والصغير الذي لا يستقبل النقر يُحدَّد كله من `regionAt` (`whole`).
- **الربط** `bindRegion`: بلوك حر في حاوية الـ SVG بإحداثيات العنقود وألوان أشكاله (`colorsFrom`)؛ الأشكال تُخفى (`data-jeem-replaced`) ومعها
  عناصر HTML التابعة (`regionExtras`: تسمية داخل حدود الرسمة، وشرح ألوان `ul/ol/.lg/.legend` الأقرب إليها ≤9٪ من العرض)؛ والمنطقة تُسجَّل على
  الـ SVG `data-jeem-hide='[[x,y,w,h],…]'` بوحدات viewBox. التراجع يعيد كل شيء.
- **`jeem-blocks.js`** `hideRegions`: لأن سكربت القالب يعيد رسم أشكاله عند كل تحميل، يُخفى كل مرة كل شكل مركزه داخل منطقة مسجَّلة ولا يتجاوزها
  مقاسًا (عند التحميل، وبمراقبة أبناء الـ SVG ومقاسه، وحدث `jeem:slide`). يعمل في المعاينة والنافذة والتنزيل والنشر لأن الراسم يُحقن متى وُجد بلوك.
- تحقق Playwright بخادم وهمي (1400 و390) على الشريحة 6: الحلقة ثم الأعمدة كلٌّ بإطاره ونوعه، الربط يخفي أشكالها وتسمية الوسط وشرحها وحدها، التراجع،
  الحفظ بلا آثار، وبعد إعادة الفتح الأشكال المعاد رسمها مخفية والبلوكان مرسومان؛ النقر على حروف «توزيع الميزانية» والعنوان يبقى تعديل نص؛ اختبار الربط
  القديم (`sl-ai-business-plan` الشريحة 12) بلا تراجع. إعادة فحص الـ52 بنقر حقيقي على أشكالها: **كلها تُكتشف** (منها لوحات بثلاث رسوم وأربع في SVG واحد).
- **قيود**: التجميع مكاني — رسمتان متلاصقتان (<3.5٪) تُعدّان واحدة، ورسمة أعمدة متباعدة بلا خطوط شبكة قد تنقسم؛ والمخططات الزخرفية (قمع، خارطة
  طريق) في SVG كبير صارت تعرض «ربط ببياناتك» أيضًا. **الربط الحي على SQL Server والنشر لم يُجرَّبا هنا.**

## المنصة عامة لا داخلية + نسخة البريد لتصميم حر — المرحلة 1 ✅ (2026-12-01)

- **قرار المستخدم**: «جيم» منصة عامة (public) لا داخلية — لا تُبنَ ميزة على افتراض أن المستلمين داخل الشبكة. (ملاحظات «المنصة داخلية»
  الأقدم في هذا الملف، مثل قيد جسر MCP، تاريخ.)
- **الطلب**: إرسال أي تصميم حر بالبريد فيكون التصميم جزءًا من HTML الرسالة. برامج البريد تحذف JavaScript وSVG، فالحل «نسخة بريد»:
  الصفحة تُصوَّر على الخادم وتُبنى منها رسالة جداول وأنماط مضمّنة. **قرار المستخدم**: Chromium على الخادم (LibreOffice يُبحث لاحقًا).
  الخطة: (1) ✅ التصوير + «نسخ كبريد» + مسودة Outlook؛ (2) نص حقيقي للمستندات، لوحات المتابعة؛ (3) إرسال المنصة والإرسال المجدول.
- **التصوير** `Rendering/PageRenderService.cs` (singleton، حزمة `PuppeteerSharp` — CDP خالص بلا مشغّل Node، مع أي Chromium بمساره):
  `ChromiumPath()` = `Rendering:ChromiumPath` ثم `CHROMIUM_PATH` ثم الأماكن المعتادة (لينكس `/usr/bin/chromium`…، **ويندوز Chrome ثم Edge**
  فيعمل على جهاز المطوّر بلا تثبيت). المتصفح **يُشغَّل لكل مهمة ويُغلق** (لا ذاكرة مشغولة بلا عمل)، والمهام بالدور (`Rendering:Parallelism` = 1).
  الصفحة تُحمَّل من `GET /api/render/page/{token}` (`RenderController`: مفتاح عشوائي يعيش مدة المهمة، ومن loopback فقط) مع
  `prefers-reduced-motion: reduce` و`QuietCss` (لا شريط مصغّرات ولا شريط الحركة ولا انتقالات جارية). **شرائح/حركة** (1280×720): لكل شريحة
  `goToSlide(i)` (أو نقل صنف التفعيل) ثم لقطة لإطارها `.frame`/المسرح، وأزرار تنقّل الصفحة تُخفى بقاعدة `ffNavKit` نفسها (`HideNavJs`).
  **مستند/تصميم/لوحة** (عرض 820/760 بكثافة 2): الصفحة كاملة شرائط 1100px حتى 10. JPEG. `Dockerfile` يثبّت `chromium fonts-noto-core
  fonts-liberation` في صورة التشغيل.
- **أمن الشبكة** `RenderNetworkPolicy` (نقية، مختبَرة) — الصفحة يكتبها المستخدم/الموديل وتعمل في متصفح على الخادم، فكل طلب منها يُعترض:
  من الخادم نفسه GET لبادئات ثابتة فقط (`/js/ /css/ /img/ /fonts/ /templates/ /api/freeform/assets/ /api/decks/brand/fonts|template/`) —
  **لا واجهات بيانات**؛ لا POST ولا إطارات ولا تنقّل؛ والخارجي (خطوط Google، صور) يجلبه الخادم بعميل محروس (`CreateGuardedClient`:
  بلا تحويلات تلقائية، و`ConnectCallback` يرفض أي عنوان غير عام بعد حل الاسم — loopback/خاص/169.254/CGNAT/fc00؛ عند وسيط نظام يُسمح
  بعنوان الوسيط) بحد 8MB وذاكرة مؤقتة ساعة. **أي مسار ثابت جديد تحتاجه الصفحات يُضاف إلى `LocalPrefixes`.**
- **الرسالة** `Email/EmailHtmlBuilder.cs` (ساكن، مختبَر): `BuildFragment` جداول بعرض 640 وأنماط مضمّنة، اتجاه ولغة من الصفحة، العنوان،
  ملاحظة المرسل، الصور بوصف بديل («الشريحة 5 من 16 — العنوان»)، سطر الاقتطاع، زر «افتح النسخة التفاعلية» **فقط لتصميم منشور فعّال**،
  والتذييل؛ `BuildText`؛ `BuildEml` (multipart/alternative ← related بالصور CID، `X-Unsent: 1`، أسطر ≤78، عنوان RFC 2047).
- **الصور** `Email/EmailSnapshotStore.cs`: `dbo.EmailSnapshots` + `dbo.EmailSnapshotImages` (البايتات في القاعدة)، لقطة لكل (تصميم، إصدار،
  خيارات) تُعاد استخدامها بلا تصوير؛ آخر 30 لكل تصميم؛ **لا تُحذف مع التصميم** (رسائل مرسلة تشير إليها).
- **API** (`FreeformController.Email.cs`): `GET /api/freeform/email/status`؛ `POST {id}/email {slides: all|first|current, index, count, note}`
  (صلاحية **عرض**، 15 تجهيزًا/10 دقائق للمستخدم، 503 `render_unavailable` بلا متصفح، 502 عند الفشل) يعيد `{snapshotId, subject, html, text,
  images, total, truncated, publishedUrl, cached}`؛ `GET email/{snapshotId}/{i}.jpg` **بلا دخول** (معرّف 24 hex، تخزين مؤقت سنة)؛
  `POST {id}/email/{snapshotId}/eml {note}` ملف المسودة. روابط الصور من `Rendering:PublicBaseUrl` أو عنوان الطلب.
- **الواجهة** (app.js قسم «نسخة البريد»، `FFEM`): زر «✉️ بريد» (`#ff-email`، للمشاهد أيضًا) ← `ff-email-modal`: «ما الذي يُرسل؟» للشرائح
  والحركة، ملاحظة، «تجهيز الرسالة» بانتظار شعار جيم، معاينة في إطار `sandbox=""`، «📋 نسخ كبريد» (`ClipboardItem` text/html + نص، وبديل
  `execCommand`) و«⬇ مسودة Outlook». تغيير الخيارات أو الملاحظة يعيد لحالة التجهيز. تلميحات: غير منشور = بلا زر؛ على localhost الصور
  في النسخ روابط لا يصلها المستلم.
- **قيود واعية**: الرسالة من الإصدار **المحفوظ** وببياناته المحفوظة (لا تحديث حي ولا `jeem.store`: الصفحة تُصوَّر بلا جسر)؛ المستند صور
  لا نص (المرحلة 2)؛ منشئ العروض مستبعد.
- **تحقق حي** (SQL Server في حاوية + Chromium الجلسة): 4 شرائح من `sl-ai-business-plan` في 5.7 ث بخط القالب (Tajawal عبر العميل المحروس)
  وبلا أزرار التنقّل، مستند 2700px شريحتين في 2.9 ث، حركة 3 مشاهد مكتملة (العدّاد بقيمته النهائية)؛ صورة لعنوان 169.254 ولواجهة
  `/api/auth/me` محجوبتان. Playwright (1400 و390): النافذة، 5 صور تُحمَّل في المعاينة، الحافظة تحمل HTML بالملاحظة، المسودة بخمس صور CID،
  Escape، بلا أخطاء JS وبلا تمرير أفقي. `EmailVersionTests` 362/362. **وصورة التشغيل نفسها** (aspnet:8.0 + سطر apt في الـ Dockerfile + نشر محلي؛
  بناء الـ Dockerfile كاملًا تعذّر هنا لأن NuGet لا يُوصل من حاوية البناء في بيئة الجلسة): Chromium 156 يعمل جذرًا بـ`--no-sandbox`،
  خطوط Noto العربية موجودة، شريحة في 2.5 ث ومستند في 1.6 ث؛ وبلا إنترنت للخطوط يسقط النص إلى Noto/Liberation مقروءًا.
  **حجم طبقة Chromium وتوابعه 717MB غير مضغوطة** (Chromium 356MB + mesa/llvm/gtk + الخطوط). وملاحظة جانبية لم تُمس: مجلد `runtimes`
  في ناتج النشر 555MB (مكتبات أصلية لكل الأنظمة من PDFtoImage/SkiaSharp؛ linux-x64 منها 19MB) — النشر بـ`-r linux-x64` يحذف الباقي. **لم يُجرَّب**: اللصق والمسودة في Outlook/Gmail حقيقيين.

## نسخة البريد — المرحلة 2 ✅ نص حقيقي للمستندات (2026-12-01)

- **الطلب**: المستند في الرسالة نصًّا حقيقيًّا لا صورة. الصفحة تُقرأ داخل متصفح التصوير **شجرة بيانات** والخادم يبني منها HTML البريد.
- **القارئ** `Rendering/EmailDomWalker.Script` (يعمل في الصفحة، يعيد JSON لا HTML): يمشي على العناصر الظاهرة ويصنّف: `p` (فقرة/عنوان h1–6 بتشغيلات
  نصية `r`: نص، `br`، تنسيق داخلي بفروق اللون/الوزن/الحجم/الخلفية، روابط http/mailto، ☑/☐ لمربعات الاختيار)، `box` (حاوية بخلفيتها وحدودها
  وحشوتها)، `row` (**أبناء متجاورون أفقيًّا** — flex/grid/inline-block، يُكتشفون بالهندسة لا بنوع العرض — خلايا بنسب عرضهم وفجوتهم)، `list`،
  `table`، `hr`، `bar`، و`img` = **لقطة** بمستطيلها لكل ما لا يصلح نصًّا: SVG/canvas/img/video/iframe، بلوكات `data-jeem-chart|motion`، خلفية
  مصوّرة، عنصر مدوَّر أو بـ clip-path، وعنصر صغير فوقه أبناء `absolute`. المسافة الرأسية بين الأشقاء `mt` من مواضعهم الفعلية. يُهمل: السكربتات،
  الأزرار وحقول الإدخال وتسميات حقولها، `nav`، العناصر `fixed`/`absolute`، الصور التي لم تُحمَّل. الألوان تُحوَّل `#rrggbb` (الشفاف يُمزج بالأبيض،
  والتدرّج يأخذ أول ألوانه). حدود: 5000 عنصر و40 لقطة.
- **المُنشئ** `Email/EmailRichRenderer.cs` (ساكن، مختبَر): **لا يثق بالشجرة** — كل نص يُهرَّب، الوسوم من قائمة ثابتة في الكود، والألوان/الأرقام/الخطوط/
  الروابط تُتحقَّق بنمطها وتُقصر (حجم 10–34، حشوة ≤24، عمق ≤60، 8000 عقدة). ما تحترمه Outlook: الصندوق والصف جداول والحشوة والخلفية على `td`،
  المسافات `div` بارتفاع ثابت، والصور بعرض المساحة المتاحة لها (592 ناقص الحشوات ونسب الخلايا). خلفية الصندوق الجذر وحشوته تُهملان (بطاقة
  الرسالة تحشو) و`rootBg` لخلية المحتوى. `Text()` للبديل النصي (الجداول أعمدة بـ« | »). `JsonOptions.MaxDepth = 512` — الافتراضي 64 يُسقط أي صفحة
  متداخلة فوق ~30 مستوى (علّة كشفها الاختبار).
- **الربط**: `PageRenderRequest.Rich` → `CaptureRichAsync` (بلا شجرة أو نص <40 حرفًا أو فشل → الصفحة صورًا كما في المرحلة 1 و`fallback: true`)،
  `PageRenderResult.BodyJson` = `{tree, dir, rootBg}` يُحفظ في `EmailSnapshots.BodyJson` (عمود جديد بـ`COL_LENGTH`)، و`EmailHtmlBuilder`: مع الشجرة
  يُحذف صف العنوان (عنوان الصفحة داخل الجسم) وتُعرض بدل صفوف الصور، وأي خطأ في قراءتها يعود للصور. الطلب `mode: text|image`
  (`FreeformController.EmailRich`: الافتراضي نص للمستند وصورة للتصميم واللوحة، ولا نص للشرائح والحركة)، مفتاح اللقطة `text`، والرد `mode`/`fallback`.
- **الواجهة**: «شكل الرسالة» (`#ffem-mode`) للصفحات العادية، الحالة «نص حقيقي وn صورة للرسوم»، وتلميح بأن الترتيب قد يختلف قليلًا. المعاينة صارت
  بعرض الرسالة الحقيقي 688px مصغّرة لتلائم النافذة (`ffemFitPreview`) — كانت تُقص من الجانب.
- **تحقق حي** (SQL Server + Chromium): تقرير المعرض التوضيحي ← عنوان وملخص وقائمة و**4 بطاقات مؤشرات في صف** وجدول بألوان الحالة حقيقية والرسم
  الخطي صورة واحدة، في 1.5 ث؛ مستند بجدول 12 صفًا؛ صفحة هبوط (بطاقات 3×2، أسئلة شائعة) بلا تسميات حقول النموذج؛ لوحة بصفَّي مؤشرات؛ صفحة بـ45
  مستوى تداخل. Playwright (1400 و390): الافتراضي نص للمستند، المعاينة فيها `h1` و`th` وصورة واحدة، الحافظة تحمل النص في HTML وفي النص العادي،
  المسودة بصورة CID واحدة، التبديل إلى «صورة مطابقة» يعيد التجهيز. `EmailRichRendererTests` (منها شجرة معادية: سكربت، `javascript:`، `url()`،
  سمات أحداث، خط/لون/محاذاة محقونة — لا شيء يمر) 372/372. **لم يُجرَّب**: Outlook/Gmail حقيقيان، وصفحات يولّدها الموديل فعلًا.

## العرض المباشر لعرض منشور — المرحلة 1 ✅ رابط المتابعة (2026-12-01)

- **الطلب**: عرض الشرائح في اجتماع بلا مشاركة الشاشة. Teams/Zoom لا يعرضان صفحة داخلهما إلا بتطبيق مسجَّل، فالخطة: (1) ✅ رابط متابعة يعمل
  مع أي اجتماع؛ (2) تطبيق Teams غلافًا حوله؛ Zoom بعده. مزامنة فلاتر لوحات المتابعة وتمرير المستندات لاحقًا.
- **القناة** `Presentations/PresentationBroadcastHub.cs` (singleton في الذاكرة، مختبَر): جلسة واحدة فعّالة لكل عرض برمز 16 hex؛ `Start` ينهي السابقة،
  `SetState(index,total)` يبث للمتابعين عند التغيّر فقط، `Subscribe` قناة تبدأ بالحالة الحالية (حد `Presentations:BroadcastMaxViewers` = 300)،
  `End`، وانتهاء بالمهلة (45 دقيقة بلا إشارة من المقدّم، 8 ساعات من البدء). `BroadcastAudience` anyone|members و`FollowBlock`. **لا شيء في القاعدة،
  وخادم واحد** (أكثر من نسخة يلزمه وسيط مشترك). القناة القديمة `Live/LiveChannelHub` (WebSocket للوحات التفاعلية، للمسجَّلين داخل كيان) شيء آخر.
- **API** (`PresentationsController.Broadcast.cs`؛ المتحكم صار `partial`؛ كل مسار بالمعرّف وبـ`by/{org}/{slug}`): `POST …/present {audience}` (صاحب العرض
  أو مسؤول منظمته) ← `{code}`؛ `GET …/present/{code}` عام ← `{active, presenting, canFollow, block, presenterName, index, total, viewers, full}`؛
  `GET …/present/{code}/events` عام **SSE** (`state`/`viewers`/`end`، نبضة كل 20 ث، 401/403 لجمهور الأعضاء، 503 عند الامتلاء)؛
  `POST …/present/{code}/state {index,total}` و`DELETE …/present/{code}` للمقدّم (410 لجلسة انتهت). `…/access` يعيد `canPresent` و`presentCode`
  (جلسته الجارية، له وحده). `content?follow=1` يحقن `<script src="/js/jeem-present.js">` قبل آخر `</body>`.
- **داخل الصفحة** `wwwroot/js/jeem-present.js`: يعلن `{jeemPresent:1,type:'state',i,n}` للأم (عند `jeem:slide`/تمرير/نقر/مفتاح + فحص كل 400ms) وينفّذ
  `{type:'go',index}` و`ping` من الأم وحدها؛ الشرائح بقاعدة المنصة (بلا شريط المصغّرات ولا مشاهد حركة مُضمَّنة) والانتقال بـ`goToSlide` ثم صنف التفعيل
  ثم التمرير. مشاهد صفحة «حركة» تُتابَع كشرائح.
- **صفحة المشاهدة** `presentation.html`: `setupLiveStart` (زر «🎥 عرض مباشر» لمن `canPresent`، نافذة `<dialog>` لاختيار الجمهور، `?present=1` يفتحها
  أو يعيد لجلسته الجارية) و`setupLive` بشريط `#live-bar`: **المقدّم** يرسل حالته عند التغيّر ونبضة كل 10 ث (منها عدد المتابعين)، «نسخ رابط
  المتابعة» (`<الرابط>?live=<الرمز>`) و«إنهاء»؛ **المتابع** `EventSource` وينقل صفحته **فقط إن اختلفت شريحته عن شريحة المقدّم** (فلا تُعاد حركة
  جارية)، زر «إيقاف المتابعة/تابع المقدّم»، ورسائل: انتهى، للأعضاء فقط (برابط الدخول)، ممتلئ. بلا رمز صالح الصفحة تعمل عادية.
- **تصميم حر**: زر «🎥 عرض مباشر» (`#ff-live`) لتصميم شرائح/حركة منشور يفتح `publishedUrl?present=1`.
- **تحقق حي** (SQL Server في حاوية، Playwright بسياقين: مقدّم مسجَّل ومتابع مجهول، 1400 و390): المجهول بلا زر و401 على البدء، نافذة البدء، الرمز،
  شريط المقدّم «الشريحة 1 من 16 · لا متابعين بعد»، نسخ الرابط، المتابع ينتقل للشريحة 5 ثم 10 خلال أقل من ثانية والمقدّم يرى «متابع واحد»، إيقاف
  المتابعة يثبّته ثم العودة تنقله، الداخل متأخرًا يبدأ على شريحة المقدّم، المتابع 401 على التحكم، الإنهاء يظهر عند المتابع والرابط القديم «انتهى»،
  جمهور الأعضاء يمنع المجهول، ومشاهد الحركة تُتابَع؛ بلا أخطاء JS وبلا تمرير أفقي. `PresentationBroadcastTests` 381/381.
  **لم يُجرَّب**: اجتماع فعلي عبر الإنترنت، وSSE خلف وسيط Azure (إن خُزّن الرد مؤقتًا هناك تتأخر الأحداث — الترويسات `no-cache`/`X-Accel-Buffering` مضبوطة).

## تطبيق «جيم» في Microsoft Teams — العرض المباشر على منصة الاجتماع (2026-12-01) ✅ (المرحلة 2 من العرض المباشر)

- **الفكرة**: غلاف حول رابط المتابعة. تبويب قابل للإعداد بسياق `meetingSidePanel` + `meetingStage`: اللوحة الجانبية يلصق فيها المقدّم
  رابط جلسته، و«📺 اعرض للجميع» ينادي `microsoftTeams.meeting.shareAppContentToStage(cb, <رابط المتابعة>&teams=stage)` فتعرض
  منصة الاجتماع صفحة المتابعة لكل الحاضرين.
- **مفتاح المقدّم** (إطار Teams طرف ثالث فلا يحمل كوكي الدخول): `BroadcastSession.PresenterKey` (32 hex، لكل جلسة) يعيده `POST …/present`
  و`GET …/present/{code}` للمقدّم فقط؛ الترويسة `X-Jeem-Present-Key` (`PresentationBroadcastHub.KeyMatches` بزمن ثابت) تقوم مقام الكوكي في
  `GET info` (`presenting`) و`POST state` و`DELETE` (صارت `[AllowAnonymous]` والتحقق في `PresenterAsync`: مفتاح أو حساب؛ بلا أيهما 401).
  **رابط المقدّم** = رابط المتابعة + `#pk=<المفتاح>` (بعد # فلا يُرسل للخادم ولا يدخل رابط المتابعة ولا رابط المنصة)؛ يعمل أيضًا في متصفح
  عادي على جهاز آخر.
- **الصفحات** `wwwroot/teams/`: `teams-js.min.js` (**مكتبة `@microsoft/teams-js` 2.59.0 مضمَّنة**، MIT، لا CDN)، `config.html` (صفحة الإعداد:
  `pages.config.registerOnSaveHandler` ← `setConfig {entityId:'jeem-live', contentUrl:<origin>/teams/panel.html}` و`setValidityState(true)`)،
  `panel.html` (لصق الرابط: يُقبل فقط رابط `/p/…?live=<رمز>` من أصل المنصة نفسه، يُتحقق من الجلسة ثم ينتقل إلى
  `<المسار>?live=<رمز>&teams=panel#pk=…`؛ آخر رابط في localStorage `jeem.teams.link` بزر «العودة إلى العرض الجاري»)، `color.png` 192
  و`outline.png` 32 شفافة.
- **`presentation.html`**: `?teams=panel|stage` ← أصناف `in-teams`/`teams-panel`/`teams-stage` (تُخفى الروابط التي تُخرج من الإطار والتصدير
  ومساعد جيم؛ في `stage` الرأس والشريط مخفيان إلا عند الانتهاء/المنع). في اللوحة: `#live-stage` (`setupTeamsStage`: يحمّل المكتبة في
  هذا الوضع فقط، مهلة 5 ث، `getAppContentStageSharingCapabilities` يعطّل الزر لغير المقدِّمين)، `#live-prev/#live-next` للمقدّم (الهدف من
  آخر طلب فلا تضيع الضغطات السريعة)، الإنهاء بضغطتين (confirm قد يُحجب في Teams)، والعودة إلى `/teams/panel.html`. في المتصفح: زر
  `#live-teams` «🟦 رابط المقدّم لـ Teams» وملاحظة `#live-note`.
- **الحزمة** `Presentations/TeamsAppPackage.cs` (ساكن، مختبَر) + `Controllers/TeamsController.cs`: `GET /api/teams/status`
  (`ready/problem/publicUrl/canDownload`) و`GET /api/teams/app-package` (مسؤول المنظمة؛ zip فيه manifest.json والأيقونتان في الجذر).
  ملف التطبيق بإصدار 1.17: `configurableTabs` (scopes `groupChat`، السياقات الأربعة)، `validDomains` = نطاق المنصة،
  `authorization.permissions.resourceSpecific: MeetingStage.Write.Chat/Delegated`، `meetingExtensionDefinition.supportsAnonymousGuestUsers`.
  العنوان من `Rendering:PublicBaseUrl` أو عنوان الطلب، ويُرفض (400) إن لم يكن HTTPS باسم نطاق عام (`Problem`). معرّف التطبيق GUID مشتق من
  نطاق المنصة (`AppId`) فإعادة التنزيل تحدّث التطبيق نفسه.
- **الواجهة**: زر «🟦 تطبيق Teams» في «العروض التقديمية» ← `teams-app-modal` (خطوات التركيب والاستخدام، حالة الجاهزية، تنزيل الحزمة).
- **لا ترويسات تمنع التضمين** في المنصة (لا `X-Frame-Options` ولا `frame-ancestors`) — **لو أضافها وسيط أو أُضيفت لاحقًا يلزم السماح بنطاقات
  Teams** وإلا لا تظهر الصفحات داخله.
- **قيود** (من توثيق Microsoft): المدعوون المجهولون لا يرون محتوى المنصة؛ المشاركة للمنظِّم والمقدِّمين؛ سطح المكتب (الويب بمعاينة
  المطوّرين). جمهور `members` لا يعمل داخل Teams.
- **تحقق** (SQL Server + Playwright بمحاكاة `microsoftTeams` على 320/390/1280/1400): 43 فحصًا — الحزمة، رابط المقدّم بلا تسرب المفتاح
  لرابط المتابعة أو المنصة، 401 بلا مفتاح/بمفتاح خاطئ، صفحة الإعداد، أخطاء اللصق الأربعة، اللوحة مقدّمًا ومتابعًا، المنصة تتبع
  الشريحة 4، الإنهاء بضغطتين، المكتبة الحقيقية خارج Teams برسالة واضحة، النافذة والتنزيل؛ واختبار العرض المباشر السابق بلا تراجع.
  `TeamsAppTests` 390/390. **لم يُجرَّب داخل Teams حقيقي** (قبول ملف التطبيق بقيمه — ومنها `groupChat` والإصدار 1.17 — واعتماد
  المسؤول وسلوك المنصة الفعلي). تطبيق Zoom لم يبدأ.

## تطبيق «جيم» في Zoom — العرض المباشر داخل الاجتماع (2026-12-01) ✅ (المرحلة 3 من العرض المباشر)

- **الفكرة**: Zoom App (صفحة ويب في متصفح Zoom المضمَّن) حول رابط المتابعة. بخلاف Teams لا «منصة اجتماع» مشتركة: كل حاضر يفتح
  التطبيق عنده، ونسخ التطبيق تتبادل رابط المتابعة عبر `zoomSdk.sendMessage/onMessage` (بثّ بين نسخ التطبيق نفسه لكل المشاركين، ≤1KB).
- **الصفحة** `/zoom/app` (Program.cs ← `wwwroot/zoom/app.html` + `app.js` وحدة ES؛ **لا سكربت مضمَّن** لأن CSP تمنعه): صفحة واحدة لا
  تتنقّل (رمز `config` مربوط بعنوان الفتح) — العرض في `<iframe id="deck">` من الأصل نفسه: المقدّم `…?live=<رمز>&zoom=panel#pk=…`
  والمتابع `…&zoom=stage`. `zoomSdk.config({capabilities})` بمهلة 7 ث (خارج Zoom: تنبيه)، `runningContext` خارج الاجتماع: إرشاد.
  **المقدّم**: يلصق الرابط (القبول نفسه في لوحة Teams: `/p/…?live=` من أصل المنصة فقط)، «📣 ادعُ الحاضرين»
  (`sendAppInvitationToAllParticipants` ثم بثّ `{jeem:1,t:'link',u:<مسار المتابعة بلا مفتاح>,n:<اسمه>}` كل 6 ث وعند `hello` من نسخة
  جديدة)، «🖥 شارك النافذة» (`shareApp start/stop`)، «↩ عرض آخر». **المتابع**: أول رابط يصله يفتح المتابعة تلقائيًّا؛ الخروج يُبقي
  شريط «يعرض الآن — تابع العرض». الرسالة الواردة تُفحص بـ`parse` ويُصفَّر مفتاحها (لا يُقبل مفتاح مقدّم ولا أصل آخر من رسالة).
  الإنهاء يبثّ `end`. آخر رابط في localStorage `jeem.zoom.link`.
- **`presentation.html`**: `?zoom=panel|stage` = وضعا Teams نفساهما (`in-teams`/`teams-panel|stage`) بلا زر منصة Teams، و`goHome`
  يطلب من الصفحة الأم (`parent.postMessage({jeemHost:1,type:'home'|'ended'}, origin)`) بدل التنقّل.
- **المكتبة** `wwwroot/zoom/zoom-sdk.es.js` = `@zoom/appssdk` 0.16.43 (MIT) مضمَّنة — الحزمة ES فقط، فتُستورد وحدةً؛ بلا CDN فلا يلزم
  `version` في `config` ولا `appssdk.zoom.us` في CSP.
- **الخادم**: `Presentations/ZoomApp.cs` (`Capabilities` السبع — **تُطابق `CAPS` في app.js وما يُعلَّم في التسجيل**، `Scopes`
  `zoomapp:inmeeting`، `SecurityHeaders`: الترويسات الأربع التي يشترطها Zoom على Home URL — HSTS، nosniff، Referrer-Policy، وCSP
  `script-src 'self'`/`frame-src 'self'`)؛ وسيط في Program.cs يضعها على كل `/zoom/*` (لا على غيرها). `Controllers/ZoomController.cs`:
  `GET /api/zoom/status` (`ready/problem/publicUrl/installUrl/oauthConfigured` + `setup` للمسؤول: Home URL، Redirect URL، النطاق، الواجهات،
  النطاقات — **بلا أي سر**)، و`GET /zoom/auth` (OAuth Redirect URL، بلا دخول): مع `Zoom:ClientId/ClientSecret` يبادل الرمز في
  `zoom.us/oauth/token` ويطلب `api.zoom.us/v2/zoomapp/deeplink` ويحوّل إليه (إلى `*.zoom.us` فقط)، وأي تعذّر أو بلا ضبط ←
  `/zoom/installed.html`. **لا يُخزَّن رمز وصول**. الإعدادات `Zoom:ClientId`، `Zoom:ClientSecret` (user-secrets/متغير بيئة — لا في
  المستودع)، `Zoom:InstallUrl` (رابط الإضافة من Zoom بعد التسجيل).
- **الواجهة**: زر «🎦 تطبيق Zoom» في «العروض التقديمية» ← `zoom-app-modal`: خطوات الاجتماع، «➕ أضف جيم إلى Zoom» إن ضُبط الرابط،
  ولمسؤول المنظمة قيم التسجيل للنسخ. **لا ملف manifest**: توثيق Zoom يدعم رفع manifest لكن مفاتيحه الداخلية لم تُتحقَّق فلم يُختلق.
- **تحقق** (SQL Server + Playwright بوحدة SDK وهمية تبثّ بـBroadcastChannel، 360/390/1400): 43 فحصًا — الترويسات الأربع على `/zoom/*`
  لا على `/p`، `auth` يعود لصفحة «أُضيف»، أخطاء اللصق، المقدّم بمفتاحه داخل الإطار، مشارك قبل الدعوة لا يصله شيء، بعد الدعوة يتابع
  (الإعلان بلا مفتاح وأقل من 1KB)، متأخر يصله عبر `hello`، المتابع على الشريحة 3، مشاركة النافذة، روابط معادية مُهمَلة، الإنهاء يُعلَن،
  خارج الاجتماع/خارج Zoom برسالة، النافذة؛ واختبارا Teams والعرض المباشر بلا تراجع. `ZoomAppTests` 399/399.
  **لم يُجرَّب داخل Zoom حقيقي**: قبول الترويسات والنطاقات، وصول الدعوة ووضع الضيف، `sendMessage` بين مشاركين فعليين، وصيغة طلب
  deeplink (من الذاكرة لا من التوثيق المقروء؛ فشلها ينتهي بصفحة «أُضيف»). وضع Collaborate غير منفَّذ.

## «متتبع الفرص والعروض»: أرقام وأسماء المعاينة صارت توضيحية (2026-12-01)

- المستخدم أرسل صور اللوحة الأصلية طالبًا إضافتها نموذجًا في «لوحات المتابعة» بفلاتر بشكلنا وأرقام توضيحية. النموذج موجود منذ §4.24
  (`pl-opportunities-tracker`، 3 صفحات، شريط فلاتر المنصة) لكن مدخل معاينته في `dash-library.js` كان يحمل **أرقام اللوحة الحقيقية حرفيًا**
  وبُعد `AMGR` في `dash-render.js` أسماء قريبة من أسماء موظفين حقيقيين. الآن: كل القيم بدّلت بأرقام توضيحية متّسقة بين الصفحات (مقدَّم
  1,420.6م/148 فرصة، مكسوب 312.4م/46، مستهدف 1,100م → 28٪، المراحل 150/21/104/46، ومجاميع الأرباع ومديري الحسابات تطابق الإجماليات)،
  وأسماء مديري الحسابات مختلَقة. البنية والعناوين وملف الكتالوج `BuiltinDashboardsOpportunities.cs` بلا تغيير. **قاعدة: مدخل معاينة يُبنى
  من لوحة عميل لا يحمل أرقامه ولا أسماء أشخاصه.** تحقق Playwright (1400 و390): الصفحات الثلاث بلا أخطاء ولا تمرير أفقي ولا أثر للقيم القديمة.

## الأنظمة الخارجية على مستوى المنظمة: كتالوج 21 نظامًا (`ExternalSystems/`) (2026-12-01) ✅

- **القرار** (المستخدم): الأنظمة تُربط لكل منظمة لا للمنصّة؛ كل نظام يطلب بياناته فقط؛ من يرى البيانات يُحدَّد بمنح الكيانات
  صلاحية على أنظمة المنظمة (ومن نافذة الكيان أيضًا)؛ القديم يُزال والمشتريات نظام عام يُحذف.
- **الكتالوج** `SystemCatalog.cs`: `SystemDefinition{Key, Name, NameEn, Category, Icon, Description, Fields[], Auth, Datasets[], Custom}`
  — **المفاتيح لا يُعاد تسميتها** (تُحفظ في `OrgSystems.Kind`). وصفي: `RestAuth` (bearer/basic/header/oauth_refresh/oauth_client)،
  `RestPaging` (page/offset/cursor/next_url/link)، قوالب `{حقل}` (مرمَّز) و`{حقل|raw}`. جالبون خاصون: `azure_devops`، `odoo`،
  `google_sheets`، `generic_api`، `sql_database`. الأيقونات من `icons.js` (اختبار يتحقق). **نظام جديد = بند في `All`** (وجالب في
  `SystemFetcher` إن لم يكفِ الوصفي).
- **المحرّك** `SystemFetcher.cs`: عميل محروس (`RenderNetworkPolicy.CreateGuardedClient`: عناوين عامة فقط، https) ما لم يُضبط
  `ExternalSystems:AllowPrivateNetwork=true`؛ رابط الصفحة التالية على خادم آخر يوقف السحب؛ تسطيح JSON (كائن متداخل ← اسمه،
  مصفوفة ← قيم مفصولة، ≤120 عمودًا، ≤2000 حرف)؛ حدود 20,000 سجل و400 صفحة ومهلة 60 ث؛ الأخطاء `SystemFetchException` برسالة عربية بلا أسرار.
  Azure DevOps: WIQL ثم `workitemsbatch` بدفعات 200، أعمدة عربية ثابتة، والميزة/الملحمة من سلسلة الآباء. SQL: `SqlProblem` (SELECT واحدة).
- **التخزين** `OrgSystemStore.cs`: `dbo.OrgSystems` (الإعدادات JSON، الأسرار `SecretEnc` بـ Data Protection، `AllEntities`، `Enabled`،
  نتيجة آخر سحب)، `dbo.OrgSystemEntities`، `dbo.OrgSystemSeeds` (بذرة تُزرع مرة ولا تعود بعد الحذف). ≤30 نظامًا للمنظمة.
- **المزامنة** `OrgSystemSyncService.cs`: سحب واحد ثم ملف في «الملفات» لكل (كيان مسموح، جدول) بمصدر `jeem-system://<id>/<dataset>`
  وتصنيف «أنظمة خارجية» و**بلا صاحب** (يراه كل أعضاء الكيان)؛ `ProviderOf` يعيد `system`؛ الكيان المسحوبة صلاحيته والنظام الموقوف/المحذوف
  تُحذف جداوله ومعانيها؛ الفشل يُبقي البيانات ويسجّل `SyncError`. السحب بعد كل حفظ في الخلفية، ومن `POST files/{id}/sync` في «الملفات».
- **API** `/api/org-systems` (مسؤول المنظمة): `catalog`، قائمة (القيم غير السرية + `secretsSet` فقط)، POST/PUT/DELETE، `test` (عيّنة 25 بلا حفظ؛
  سر فارغ عند التعديل = المحفوظ)، `{id}/sync`، و`for-entity/{entityId}` GET/PUT (سحب كيان من نظام «لكل الكيانات» يحوّله لقائمة صريحة).
- **الواجهة**: شاشة `screen-org-systems` («الأنظمة الخارجية» في قائمة الإدارة؛ دوال `os*` في app.js): بطاقات بالحالة (أيقونة+نص)، نافذة
  `os-modal` (كتالوج ببحث وتصنيفات ← نموذج من الحقول + الكيانات + اختبار الاتصال)، وقسم «الأنظمة الخارجية المتاحة له» في نافذة الكيان
  (`entLoadSystems/entSaveSystems`)، وشارة «🔌 نظام خارجي» في «الملفات».
- **إزالة القديم (كاملة، 2026-12-01)**: حُذف `Sources/SystemApiLoader.cs` و`Sources/SourceOptions.cs` (`SystemSource`/`SystemApi`)، وقسم
  `Sources:Systems` من appsettings، وعميلا HTTP `SystemApiClients` (ومنهما العميل الذي يقبل أي شهادة TLS)، و`POST /api/sources/{id}/refresh`
  و`POST /api/data/refresh`، وفروع الأنظمة في `AnalyticsTools.DescribeSourcesAsync` و`SourcesController` و`EntityCatalog` (لم تعد أدوات MCP تعرض
  `dbo.sys_*`)، وفي الواجهة أزرار «جلب/تحديث الآن» و`refreshSystem`/`systemStatusText` وأنماطها. `GET /api/sources` ما زال يعيد `systems: []`
  لأن الواجهة تدمج معه التكاملات. «نظام المشتريات» يُزرع مرة نظامَ `generic_api` موقوفًا في المنظمة الافتراضية. **باقٍ عمدًا**: تبويب «صلاحية
  الأنظمة» في نافذة المستخدم و`AllowAllSystems/AllowedSystems` و`SourceSelection.Systems` لأنها تحكم «التكاملات» (IntegrationConnector)؛ وجدول
  `dbo.sys_procurement` إن وُجد في قاعدة قائمة لا يُحذف آليًا (بيانات). الأقسام الأقدم في هذا الملف عن `Sources:Systems` تاريخ.
- **تحقق**: `ExternalSystemsTests` (الكتالوج، القوالب، التقليب بأنواعه، OAuth، Azure DevOps، التسطيح، SQL، الأيقونات) 422/422. حي على SQL Server
  بواجهة وهمية: 22 فحص API (اختبار، ربط، سحب 40 ثم 45 صفًا على الملف نفسه، منح/سحب كيان، كل الكيانات ← صريح، فشل يبقي البيانات، إيقاف، حذف،
  لا سر في الرد ولا السجل، المشتريات لا تعود بعد الحذف وإعادة التشغيل) وPlaywright 1400 و390 بلا أخطاء JS ولا تمرير أفقي.
  **لم يُجرَّب أي موصّل على خدمته الحقيقية.** لاحقًا: مزامنة مجدولة، سجل حالات Azure، دخول Microsoft/Google.

## طريقة عرض فلاتر اللوحة: رقائق أو قائمة منسدلة (2026-12-01) ✅

- **الطلب**: في وضع التحرير يختار المستخدم لكل فلتر اختيار طريقة عرضه (فلتر بـ18 قيمة كرقائق يملأ الشريط).
- **النموذج**: `DashboardFilter.Display` (`display` في JSON؛ null = رقائق، `"dropdown"` = قائمة) — يضبطه المستخدم لا الموديل، ويُحفظ مع اللوحة
  (الحفظ التلقائي) ويدخل التراجع (`snapshotDashboard.filterDisplay`). فلاتر المدى (تاريخ/رقم) بلا خيار.
- **الواجهة** (app.js): `buildFilterLabel` يضيف في التحرير مبدّل `.filter-mode` (رقائق | قائمة، `aria-pressed`) ← `setFilterDisplay`؛ `buildFilterDropdown`:
  زر يلخّص المختار («الكل» / القيمة / «n مختارة») ولوحة `role=listbox` بخيار «الكل» وعلامة ✓، بحث حين تزيد الخيارات عن 8، الأسهم وEscape، تنقلب لجهة
  النهاية إن خرجت من `#dash-pane`. المفرد يغلق عند الاختيار، والمتعدد يبقى مفتوحًا عبر إعادة رسم الشريط (`state.filterDdOpen/filterDdFocus`). يعمل في
  الرابط الحيّ للمشاركة أيضًا (بلا مبدّل). CSS في ذيل jeem.css (`.filter-dd*`، `.filter-mode`).
- تحقق Playwright على الخادم الحقيقي (1400 في شاشة المحادثة، 390 داخل «لوحات المتابعة»): 36 فحصًا — لا مبدّل في العرض، التبديل يحفظ، البحث، المتعدد يبقى
  مفتوحًا والملخص «2 مختارة»، المفرد يغلق، Escape، العودة لرقائق، التراجع، بقاء القائمة في وضع العرض، بلا أخطاء وبلا تمرير أفقي. 422/422.
- **ملاحظة لم تُعالَج**: في شاشة «المحادثة واللوحات» نفسها على 390px منطقة اللوحة عرضها ~30px بجوار المحادثة (سلوك قائم قبل هذا التعديل).

## نسخة البريد للوحات المتابعة: صورة + رابط حي (2026-12-01) ✅ — المرحلة 1 من «بريد اللوحات» (المرحلة 2: الإرسال المجدول)

- **السؤال**: هل يمكن iframe داخل البريد؟ لا — برامج البريد تحذف iframe والسكربت. الحل: صورة اللوحة بأرقامها + زر للرابط الحيّ.
- **التصوير**: `PageRenderRequest.SelfPath` + `Allow` (`RenderAllow(Method, Regex)`): بدل صفحة HTML بمفتاح، يفتح المتصفح مسارًا على الخادم نفسه
  — صفحة الرابط العام `/?share=<id>&mailshot=1` — ولا يُسمح لها زيادةً على الملفات الثابتة إلا بـ`GET /api/share/<id>` و
  `POST /api/share/<id>/widgets/<n>/refresh` لهذا الرابط وحده (`DashboardEmailService.Plan`، مختبَرة)؛ فالأرقام تُحدَّث **بصلاحية صاحب الرابط**
  كما عند أي فتح. `RenderNetworkPolicy.Decide(..., selfPath, allow)`.
- **وضع التصوير في الواجهة**: `bootSharedView` مع `mailshot=1` يضع `body.is-mailshot` (ذيل app.css: بلا رأس ولا مساعد ولا ⓘ/⋮/توقّع، الصفحة بطولها،
  الجداول بلا تمرير داخلي، المؤشرات في صف) ويعلن الاكتمال بـ`window.__jeemShotReady` (والخطأ بـ`__jeemShotError`) بعد `applyFilters`.
- **`CaptureBoardAsync`**: عرض 820 بكثافة 2؛ كل تبويب (حتى 8) يُنقر ويُصوَّر؛ `BoardSlices` يقطع عند أسافل صفوف اللوحة بحد 1300px للمقطع
  (مختبَرة)؛ الحد `Rendering:EmailMaxBoardImages` (12). `RenderedImage.Index` = رقم التبويب.
- **`Email/DashboardEmailService`** (singleton؛ سيُعاد استخدامه في الإرسال المجدول): `CaptureAsync(share, userId)` يحفظ لقطة في
  `EmailSnapshots` بمالك `share:<id>` ونوع `track` (لا إعادة استخدام — كل تجهيز تصوير جديد)، و`Model(...)` بعنوان اللوحة و`Caption`
  «الأرقام كما في <وقت>» بتوقيت `Email:TimeZone` (افتراضيًا Asia/Riyadh) وزر «افتح اللوحة الحيّة» (`EmailModel.Kind == "track"`).
  الصور من مسار اللقطات العام نفسه `/api/freeform/email/{snapshotId}/{i}.jpg`.
- **API** (`ShareController.Email.cs`؛ المتحكم صار partial): `POST /api/share/{id}/email {note}` و`POST …/email/{snapshotId}/eml` — لصاحب الرابط
  فقط، رابط فعّال، 15 تجهيزًا/10 دقائق.
- **الواجهة**: زر «✉️ بريد» (`#ff-tk-email`) في شريط «لوحات المتابعة» يفتح `ff-email-modal` نفسها (`FFEM.board`، `openFfEmailBoard`، `ffemApi()`):
  عند التجهيز `ffTrackPublishCore()` (نواة النشر المستخرجة من `ffTrackPublish`) تنشر اللوحة أو تحدّث رابطها بحالتها الحالية — والنافذة تقول
  ذلك صراحة قبل الضغط («انشر وجهّز الرسالة» لغير المنشورة) — ثم تُصوَّر. اللوحات التفاعلية مستثناة برسالة.
- **تحقق حي** (SQL Server + Chromium، لوحة بتبويبين و10 عناصر على ملف مبيعات توضيحي): 3 صور في 5 ثوانٍ (15 أول مرة) بأرقام محدَّثة،
  مسودة بثلاث صور CID؛ Playwright 1400 و390: النافذة، الصور الثلاث محمّلة في المعاينة، الزر والسطر والملاحظة، بلا أخطاء JS وبلا تمرير
  أفقي. `DashboardEmailTests` 425/425. **لم يُجرَّب**: Outlook/Gmail حقيقيان، ولوحة عميل حقيقية كبيرة.

## «الدخول كمستخدم» من شاشة المستخدمين لمسؤول المنظمة (2026-12-01) ✅

- **الطلب**: مثل «الدخول كمسؤول» لمالك المنصّة، لكن لمسؤول المنظمة على مستخدمي منظمته.
- **API** (`AuthController`): `POST /api/auth/enter-user/{userId}` — المنادي مسؤول نشط في منظمة، والهدف مستخدم نشط في المنظمة نفسها (لا نفسه،
  ولا حساب الدعم المحجوز، ولا بمفتاح وصول، ولا من داخل جلسة دخول كمستخدم) → تسجيل دخول بحساب الهدف بمطالبات `ImpersonatedBy`/
  `ImpersonatedByName` + `ImpersonationKind = "admin"`، و`ImpersonationRoot` = مالك المنصّة إن كان المسؤول نفسه جلسة «الدخول كمسؤول» (فلا يضيع
  طريق عودته). `POST /api/auth/return-to-admin` يعيد جلسة المسؤول (بعد التحقق أنه ما زال مسؤولًا نشطًا في المنظمة نفسها) ومعها جذرها.
  `return-to-platform` يرفض هذه الجلسة (المنتحِل ليس مالكًا). `me` يعيد `impersonationKind` (`owner`|`admin`). يُسجَّل الدخول تحذيرًا.
  **كل ما يُفعل في الجلسة يُنسب إلى المستخدم نفسه** (لا سجل تدقيق منفصل).
- **الواجهة**: زر «الدخول كمستخدم» في صف كل مستخدم نشط غير المسؤول نفسه (بتأكيد يذكر أن الأفعال تُسجَّل باسمه)، والشريحة نفسها في الشريط
  العلوي «أنت داخل بحساب «X» — دخلت بصفتك Y» بزر «العودة لحسابي».
- تحقق حي (SQL Server): 12 فحص API (نفسه 400، مجهول 404، العودة بلا جلسة 403، الدخول، المستخدم لا يرى المستخدمين ولا يدخل غيره،
  return-to-platform 403، العودة نظيفة، مستخدم عادي 403) وPlaywright 1400 و390 (16 فحصًا) بلا أخطاء وبلا تمرير أفقي.

## إرسال المنصة: الآن والمجدول — المرحلة 2 من «بريد اللوحات» (2026-12-01) ✅

- **قرارا المستخدم**: بيانات البريد «مع الأنظمة الخارجية ولها إعداداتها» (لكل منظمة لا للمنصّة)، وأي عنوان بريد يستلم.
- **بريد المنصة نظام خدمة في الكتالوج**: `SystemCatalog.MailKind = "email_smtp"` (**لا يُعاد تسميته**) بـ`SystemDefinition.Service = "mail"`
  (`IsService`: بلا جداول، لا يُسحب، لا يُمنح لكيانات، ويُستثنى من `for-entity`)، تصنيف `mail`. الحقول: host، port (587)، security
  (starttls|ssl|none)، username، password (سر مشفّر)، from_address، from_name، test_to. `OrgSystemsController.Test` لنظام خدمة =
  `MailSender.TestAsync` (اتصال + دخول + رسالة تجريبية إن كُتب `test_to`) ويعيد `message`. الواجهة: البطاقة «✓ جاهز للإرسال» بلا
  «سحب الآن»، والنموذج بلا قسم الكيانات (`[data-os-entities-block]`).
- **`Email/MailSender.cs`** (MailKit 5 — `SendAsync(new SendRequest(msg))`): `SettingsAsync(orgId)` = أول نظام بريد مفعّل؛ الاتصال **بمقبس نفتحه
  نحن** بعد التحقق أن عنوان الخادم عام (`RenderNetworkPolicy.IsPublic`) ما لم يُضبط `ExternalSystems:AllowPrivateNetwork`؛ `Explain` رسائل
  عربية بلا أسرار؛ `ParseRecipients`/`IsAddress` (يرفض أحرف التحكم)؛ `Build` رسالة multipart بالصور **CID داخلها** (لا روابط للمنصة)؛
  `SendAsync` رسالة لكل مستلم على حدة ويعيد العدد وأول خطأ.
- **الجداول** `Email/EmailSchedule.cs`: `dbo.EmailSchedules` (هدف `share`|`design`، مستلمون JSON ≤20، daily|weekly|monthly، اليوم، الساعة،
  `TimeZone` من `Email:TimeZone`، `OptionsJson` لخيارات تصوير التصميم، `BaseUrl` من طلب الإنشاء إن لم يُضبط `Rendering:PublicBaseUrl`،
  `NextRunAt`، نتيجة آخر إرسال، `FailCount`). `EmailScheduleMath.Next` (نقية مختبَرة؛ يوم 31 = آخر يوم في الشهر الأقصر). ≤30 جدولًا للمستخدم.
  **الحجز `ClaimAsync` بشرط `NextRunAt <= @now` لا بالمساواة** — معامل DateTime يُرسل بدقة أقل من DATETIME2 فلم تكن الدورة تعمل.
- **`Email/EmailScheduleService`** (singleton + HostedService، دورة كل 60 ث، `Email:SchedulerEnabled`): `RunAsync` = مالك نشط ← بريد المنظمة ←
  تصوير ← بناء ← إرسال. لوحة: `DashboardEmailService.CaptureAsync` (أرقام محدَّثة بصلاحية صاحب الرابط). تصميم: `DesignHtmlAsync` — إن كان
  منشورًا ببيانات حيّة تُحقن نتائج استعلاماته الآن (`PresentationLiveDataService.GetAsync(force)`)، ثم الهوية والعُدد، واللقطة بمفتاح
  `sched:<key>` (لا تُعاد لطلب يدوي). خمس إخفاقات متتالية توقف الجدول بسببه. حد يومي للمنظمة في الذاكرة `Email:MaxMessagesPerOrgPerDay` (500).
  خادم واحد (الحجز في القاعدة يمنع التكرار بين نسخ، والحد اليومي لا).
- **API** (تحت واجهة البريد لكل هدف؛ المنطق المشترك `Controllers/EmailSendEndpoints.cs`): `/api/share/{id}/email/…` (لصاحب الرابط)
  و`/api/freeform/{id}/email/…` (لمن يرى التصميم): `GET schedules` (`mailReady, mailFrom, renderReady, timeZone, items`)، `POST schedules`،
  `PUT|DELETE schedules/{sid}`، `POST schedules/{sid}/run`، `POST send {recipients, note, options}`. 10 إرسالات/10 دقائق للمستخدم. الجدول
  لصاحبه فقط.
- **الواجهة**: `<details id="ffem-send">` «📨 إرسال من المنصة — الآن أو بجدول» في `ff-email-modal` (دوال `ffemSendGo/ffemLoadSchedules/
  ffemRenderSchedules`): المستلمون، «متى؟» (الآن/يومي/أسبوعي/شهري) باليوم والساعة، زر واحد يتبدّل «إرسال الآن/حفظ الجدول»، وقائمة الجداول
  (إيقاف/تشغيل، أرسل الآن، حذف، آخر إرسال والتالي). للوحة: النشر/تحديث النشر أولًا (`ffTrackPublishCore`). بلا بريد مضبوط: تنبيه يرشد لـ«الأنظمة الخارجية».
- **تحقق حي** (SQL Server + Chromium + خادم SMTP وهمي في scratchpad `mail/smtp.py`): 37 فحص API (اختبار الاتصال بكلمة خاطئة/صحيحة/رسالة تجريبية،
  الإرسال الآن لمستلمَين برسالتين منفصلتين وثلاث صور CID وزر الرابط الحيّ، مستلم مرفوض = تحذير جزئي، الجدول وإيقافه وتشغيله، **الدورة الخلفية
  أرسلت بعد 12 ثانية ونقلت الموعد**، تصميم نصي، مستخدم آخر 404، لا سر في السجل) وPlaywright 1400 و390 (36 فحصًا) بلا أخطاء وبلا تمرير أفقي.
  `EmailScheduleTests` 430/430. **لم يُجرَّب**: خادم بريد حقيقي (Office 365/Gmail بـSTARTTLS/SSL)، ووصول الرسائل لصناديق حقيقية.

## المزامنة التلقائية للأنظمة الخارجية (2026-12-01) ✅

- **السياق**: المستخدم سأل لماذا تُنسخ بيانات Azure بدل الاتصال المباشر؛ الجواب المتّفق عليه: النسخة لازمة (اللوحات SQL بتجميع وربط،
  وواجهات الأنظمة ليست كذلك، واللوحة لا تقع مع النظام)، والحل للأرقام القديمة مزامنة تلقائية يفعّلها لكل نظام.
- **النموذج**: عمودا `OrgSystems.SyncEveryMinutes` (null/0 = يدوي) و`NextSyncAt` (بـ`COL_LENGTH`). الفترات المسموحة
  `OrgSystemStore.SyncIntervals = {0, 15, 30, 60, 180, 360, 720, 1440}` و`NormalizeInterval` (غيرها = 0). الطلب `syncEveryMinutes` في
  POST/PUT؛ كل حفظ يسحب الآن ويضبط الموعد التالي بعد فترة كاملة؛ نظام الخدمة (البريد) دائمًا 0. القائمة تعيد `syncIntervals`، وكل نظام
  `syncEveryMinutes` و`nextSyncAt` (null للموقوف).
- **`ExternalSystems/OrgSystemSyncScheduler`** (HostedService، دورة كل 60 ث بعد 30 ث من الإقلاع، `ExternalSystems:SchedulerEnabled`):
  `DueForSyncAsync` ← `ClaimSyncAsync` (ينقل الموعد بشرط «ما زال مستحقًّا» — يمنع السحب المزدوج بين نسخ الخادم) ← `SyncAsync` نفسها بالدور.
  الفشل يُبقي البيانات ويُسجَّل `SyncError` كالسحب اليدوي، والموعد التالي يبقى بعد فترة كاملة (لا إيقاف تلقائي).
- **الواجهة**: قائمة «المزامنة التلقائية» في نموذج النظام (مخفية للبريد — `[data-os-entities-block]` صار يُخفى بـ`style.display` لأن
  `.field` تغلب `.hidden`)، وعلى البطاقة «🔄 مزامنة تلقائية كل ساعة · التالية 14:31» أو «السحب يدوي…» (`osEveryText`). الأوقات بأرقام لاتينية
  (`numberingSystem: 'latn'`).
- **تحقق حي** (SQL Server + نظام API وهمي): 9 فحوص — فترة غير مسموحة = موقوفة، السحب الأول، **الخدمة الخلفية سحبت البيانات المتغيّرة (40→45 صفًا)
  بعد 24 ثانية ونقلت الموعد 15 دقيقة**، الموقوف بلا موعد، البريد لا يُزامَن؛ وPlaywright 1400 و390 (17 فحصًا) بلا أخطاء. 431/431.
  **لم يُنفَّذ**: سحب المتغيّر فقط (كل دورة سحب كامل)، و«تحديث عند فتح اللوحة».

## سحب المتغيّر فقط من Azure DevOps في المزامنة التلقائية (2026-12-01) ✅

- **`SystemFetcher.FetchWithStateAsync(def, values, prior)`** → `FetchOutcome(Tables, State, Incremental, Delta)`؛ `SupportsIncremental` = Azure DevOps
  فقط (غيره سحب كامل بلا حالة). الحالة `FetchState(Key, FullAt, SyncedAt, Rows)` = الصفوف **الخام** بمعرّفاتها؛ `StateKey` تجزئة الحقول غير
  السرية (تغيّر المنظمة/المشروع/الاستعلام يُهمل الحالة).
- **الخوارزمية**: (1) WIQL المجموعة كاملة (معرّفات فقط، طلب واحد) — يكشف المحذوف والخارج من الاستعلام ويعمل مع أي WIQL مخصص؛ (2) WIQL مستقل
  على المشروع `[System.ChangedDate] >= '<آخر سحب − 10 دقائق>'` بـ`timePrecision=true`؛ (3) تفاصيل (المتغيّر ∩ المجموعة) ∪ (غير المحفوظ) فقط؛
  (4) دمج مع المحفوظ ثم `AzureTable` تعيد حساب الأب/الميزة/الملحمة على المجموعة كلها (تغيّر عنوان أب ينعكس على أبنائه غير المتغيّرين).
  ما أُعيد جلبه ضمن الهامش وطابق المحفوظ حرفيًّا لا يُعدّ تغييرًا (`FetchDelta.Fetched`). فشل استعلام المتغيّر أو بلوغه السقف = سحب كامل.
- **التخزين**: `dbo.OrgSystemSyncState(SystemId, StateKey, FullAt, SyncedAt, Data gzip JSON)` (`Get/SetSyncStateAsync`؛ يُحذف مع النظام).
- **`OrgSystemSyncService.SyncAsync(id, ct, incremental)`**: المجدول `incremental: true`؛ الحفظ و«سحب الآن» كامل دائمًا. حالة مضى على سحبها
  الكامل أكثر من `FullEvery` (24 ساعة) تُهمل (صمام أمان). `Delta.Unchanged` + جدول موجود لكل كيان مسموح = **لا إعادة كتابة للجداول**.
  `SyncedTable.Changed` يُحفظ في `ResultJson` (`changed`) فتعرض البطاقة «تغيّر n عنصر / لا تغيير منذ السحب السابق» (`osChangedText`)،
  والكتالوج يعيد `incremental` لتلميح النموذج.
- `ExternalSystems:AzureDevOpsBaseUrl` (اختياري، للاختبار على خادم وهمي؛ الافتراضي `https://dev.azure.com`).
- **تحقق**: اختبار وحدة بخمس حالات (كامل، جزئي بطلب `ids:[2,4]` فقط، بلا تغيير بلا طلب تفاصيل، مطابق للمحفوظ، تغيّر الإعداد، فشل الجزئي) 432/432؛
  وحي على SQL Server بـAzure وهمي 600 عنصر (scratchpad `mail/azmock.js`): كامل 3 دفعات، ثم بعد تعديل 3 وحذف 1 وإضافة 2 **جُلبت 5 عناصر فقط
  بدفعة واحدة** والجدول 601 بالتعديلات وأبناء الميزة المعدَّلة بعنوانها الجديد، دورة بلا تغيير لم تُعد كتابة الجدول، «سحب الآن» كامل،
  وحالة أقدم من يوم = كامل. **لم يُجرَّب على Azure DevOps الحقيقي** (خصوصًا `timePrecision` وصيغة التاريخ في WIQL).

## علّة: هيكل المنصة يظهر تحت شاشة اختيار المنظمة عند التمرير (2026-12-02)

- (صورة المستخدم من نشر حقيقي) `#org-picker-screen` لم تكن لها قاعدة `position: fixed` كـ`#login-screen` فبقيت في تدفق الصفحة و`#app-shell`
  مرسومًا تحتها يظهر بالتمرير. الآن الشاشتان بالقاعدة نفسها (ثابتة تملأ الشاشة بتمرير داخلي)، والهيكل يُخفى ما دامت إحداهما ظاهرة
  (`body:has(#…:not(.hidden)) #app-shell { display: none }` في jeem.css). تحقق Playwright على الواجهة الحقيقية بلا دخول (1900×940، 1400×600،
  390×700): الهيكل مخفي، الصفحة لا تتمرّر، الزر يُوصل إليه بالتمرير الداخلي، ويعود الهيكل بعد الدخول.

## أسماء الصفحات الجديدة (2026-12-02، بطلب المستخدم)

- الاسم الظاهر فقط تغيّر؛ **مفاتيح الشاشات (`freeform`/`viewing`/`repo`) والمعرّفات والمسارات والـ API كما هي**:
  «تصميم حر» ← **«التصاميم»**، «للاطلاع» ← **«التصاميم المنشورة»**، «الملفات» ← **«البيانات»**.
- المواضع: بنود القائمة الجانبية، عناوين الشاشتين (`.ff-gal-title`، `.vw-title`، `<h2>` رأس المحادثة)، مسار الصفحة (`SCREEN_TITLES`)، قائمة
  «صلاحية الشاشات» (`SCREEN_PICK_LABELS`) وزر «✎ التصاميم فقط (مع البيانات)»، تطبيق الجوال (`vw.title`)، وكل إشارة بين «» إلى اسم الصفحة في
  رسائل الواجهة والخادم (`«الملفات»` ← `«البيانات»`، `«للاطلاع»` ← `«التصاميم المنشورة»`) ومفاتيحها في `i18n-en.js`. الإنجليزية: Designs /
  Published Designs / Data.
- **لم يتغيّر عمدًا**: «تصميم حر» كاسم للمفهوم داخل النصوص («تصميم حر بلا نموذج»، رسائل المحادثة…)، والأقسام الأقدم في هذا الملف وفي
  `docs/features` تذكر الأسماء القديمة كتاريخ.
- تحقق Playwright (عربي وإنجليزي، 1400 و390): القائمة والعناوين وزر الصلاحيات بالأسماء الجديدة، بلا أخطاء وبلا تمرير أفقي. 432/432.


## العرض المباشر لصفحة بمحرّكها الخاص: عقد `window.jeemSlides` (2026-12-02)

- **العلّة** (المستخدم رفع صفحة حركة «كما هي» تدير 33 مشهدًا بمحرّكها في عنصر واحد `#scene`، فبقي المتابع على أول صفحة): `jeem-present.js`
  لا يعرف إلا عناصر `slide`/`data-slide`، فأعلن `n=0` ولم ينتقل شيء. الآن يقبل عقدًا اختياريًّا تعرّفه الصفحة:
  `window.jeemSlides = {count, index(), go(i)}` (يُقدَّم على اكتشاف العناصر متى كان `count ≥ 2`). الصفحات المولَّدة بعقد محرّك الحركة لا تحتاجه.
- تحقق Playwright بإطارين لملف المستخدم بعد إضافة العقد (3 أسطر آخر سكربته): 33 مشهدًا، المتابع ينتقل للمشهد 3 ويتخطّى شاشة البدء، بلا أخطاء.
  **صفحة مرفوعة بمحرّك خاص وبلا هذا العقد لا تُتابَع** (لا اكتشاف آلي).

## تصدير الشرائح من الرابط المنشور بتصميمها: PowerPoint وPDF صورة لكل شريحة (2026-12-02) ✅

- **العلّة** (المستخدم: «بينزل بدون ديزاين»): PowerPoint كان يُبنى من استخراج نصي حتمي (`DeckImporter.Extract` → عناوين ونقاط على قالب أبيض)، وPDF
  نافذة طباعة المتصفح. الآن لعرض شرائح/حركة منشور (غير عروض منشئ العروض): الخادم يصوّر كل شريحة بمتصفحه (`PageRenderService` بكثافة 2 =
  2560×1440) ويبني الملفين منها.
- `Export/SlideImageExport.cs`: `BuildPptx` (شريحة لكل صورة تملؤها، مقاس الشريحة من نسبة الصورة الأولى) و`BuildPdf` (PDF مكتوب يدويًا بلا مكتبة:
  صفحة 960pt لكل صورة، JPEG كما هي DCTDecode). `Presentations/PresentationSlideExportService.cs` (singleton): `PagedKind(html)` (≥2 شرائح بقاعدة
  `FreeformScope.FindSlides` أو مسرح حركة)، ذاكرة مؤقتة لكل عرض بمفتاح `UpdatedAt` (`Presentations:ExportCacheMinutes` 15) فطلب PDF بعد PowerPoint بلا
  تصوير ثانٍ، قفل لكل عرض، سقف 8 تصويرات/ساعة للعرض (المسار عام)، `Presentations:ExportMaxSlides` (120) و`ExportTimeoutSeconds` (300).
  `PageRenderRequest.Scale`/`TimeoutSeconds` جديدان، وحد الصور الأقصى 200.
- **API**: `GET /api/presentations/{id}/export/pptx` (الصور أولًا؛ بلا متصفح أو صفحة ليست شرائح ← الاستخراج النصي القديم) و**`…/export/pdf`** جديد (ملف PDF
  للشرائح، وإلا `{print:true}` فتفتح الواجهة `content?print=1` كما كان)، وبالاسم `by/{org}/{slug}`. فشل التصوير 503 برسالته.
- **الواجهة** `presentation.html`: الرابطان يجلبان الملف بـfetch مع حالة `#exp-status` («⏳ جارٍ تجهيز… بتصميم الشرائح» ← «✓ نُزِّل الملف» أو الخطأ)، واسم الملف من عنوان العرض.
- **ثمن واعٍ**: الشرائح صور — النص لا يُعدَّل داخل PowerPoint (التعديل في المنصة ثم إعادة التصدير). صفحة بمحرّكها الخاص (بلا عناصر slide) تبقى على المسار القديم.
- تحقق حي (SQL Server + Chromium): `sl-ai-business-plan` 16 شريحة في 10 ث (PowerPoint 1.9MB يفتح في LibreOffice بـ16 صفحة، PDF 2.4MB) والثاني من الذاكرة فورًا،
  قالب ثقة 73 شريحة في 34 ث (8MB)، مستند ← نافذة الطباعة؛ Playwright 1400 و390: التنزيلان والحالة، بلا أخطاء وبلا تمرير أفقي. `SlideImageExportTests` 435/435.
  **لم يُجرَّب**: الفتح في PowerPoint الحقيقي، وعلى saso-test (يلزم Chromium في الصورة — موجود في الـ Dockerfile).

## معاينة التصميم تظهر بيضاء عند الفتح أحيانًا (2026-12-02) — معالجة وقائية، السبب غير مؤكَّد

- **البلاغ** (صورة المستخدم): بعض التصاميم تُفتح ومعاينتها بيضاء، وبمجرد ضغط «الكود» ثم العودة تظهر سليمة. زر «الكود» **لا يعيد الرسم** —
  يخفي `#ff-preview-wrap` ويظهره فقط — فالصفحة محمَّلة لكنها لم تُرسم.
- **لم يُعَد إنتاجها هنا**: خمس صفحات اختبار (إظهار بـIntersectionObserver، رسم بعد `jeem.records`/`jeem.store`/`jeem.data`، حركات CSS، إظهار بحسب
  `innerHeight` عند التحميل) فُتحت كلها سليمة في Chromium بلا واجهة، والتبديل لا يُحدث `resize` ولا أي حدث داخل الإطار. لا عنصر في المنصة يغطي المعاينة.
- **الفرضية**: الإطار المعزول (`sandbox` بلا `allow-same-origin`) يُرسم في عملية مستقلة في Chrome المكتبي ويفوته إشعار الظهور حين تُحمَّل صفحته
  لحظة إظهار حاويته. **المعالجة** (app.js قبل معالج `ff-code`): بعد كل `load` لـ`#ff-preview` يُخفى بـ`visibility` إطارًا واحدًا ثم يُعاد
  (لا `display` حتى لا يتغيّر مقاس الصفحة فتختلّ قياسات فحص فيض النص). **إن بقيت العلّة يلزم ملف التصميم واسم المتصفح وإصداره.**

## الدفعة الثالثة من نماذج الشرائح الجاهزة (2026-12-06) ✅

- دُمج فرع `templates/batch-1` مرة ثالثة: 57 نموذج شرائح جديدًا (المجموع 225 مجلدًا + «الأزرق المؤسسي» = 226؛ المجلد 79MB). لا تغيير في
  الكود. أعداد `home.html`: الشرائح 226، والمجموع «+470».
- تحقق: 435/435 (اختبار المجلد الحقيقي يقبلها كلها)، و228 تحميل صفحة في Playwright (57 × عربي/إنجليزي × 1280/390): صفر أخطاء JS وصور
  مكسورة وتمرير أفقي، عدد الشرائح = الأقسام (بلا نسخ شريط المصغّرات)، `goToSlide` معرَّفة، والإنجليزية LTR بلا أوصاف صور عربية.
- **لم يُجرَّب**: المعرض بـ226 بطاقة على الخادم الحقيقي، وزمن النشر على Azure مع حجم المجلد.

## «الاستهلاك» شاشة داخل المنصة (2026-12-06)

- بطلب المستخدم: بند «الاستهلاك» في قائمة «المنصّة» صار شاشة `screen-usage` (ضمن `PLATFORM_SCREENS`) بالقائمة الجانبية والشريط العلوي، بدل
  الانتقال إلى صفحة `/usage` المستقلة. الشاشة إطار من الأصل نفسه `#usage-frame` على `/usage?embed=1` يُحمَّل عند أول فتح ويُعاد تحميله عند كل
  عودة؛ `usage.html` بوضع `html.embed` يخفي شعاره ورابط «العودة» ويأخذ خط المنصة ولونها. الرابط المباشر `/usage` ما زال يعمل كما كان.
- تحقق حي (SQL Server + Playwright بحساب مالك المنصّة، 1400 و390): الشاشة والبند النشط ومسار الصفحة، 6 بطاقات إجمالي داخل الإطار، بلا أخطاء JS
  ولا تمرير للصفحة ولا أفقي. **الوضع الليلي لا يسري داخل الإطار** (الصفحة فاتحة دائمًا).

## حذف منظمة بالكامل من شاشة «المنظمات» (2026-12-06) ✅

- **الطلب**: زر «حذف» لمالك المنصّة يحذف المنظمة بكل ما فيها. **لا تراجع بعده** (لا سلة محذوفات).
- **`Organizations/OrganizationPurge.cs`** (singleton): خطة صريحة مختبَرة — `Sets` (مجموعات معرّفات تُجمع أولًا في جداول مؤقتة: الكيانات، الحسابات،
  الملفات، اللوحات، التصاميم، العروض، الروابط المشارَكة، الأنظمة، التكاملات، المحلل، محادثات Claude، قوالب الهوية، لقطات البريد) ثم `Deletes`
  (الأبناء قبل الآباء، وآخرها `AppUsers` ثم `Organizations`). كل شرط مربوط بعمود: الجدول أو العمود غير الموجود في القاعدة يُتخطّى (`BuildSql`
  يقرأ أعمدة dbo الفعلية). قبلها تُسقط جداول مخطط كل كيان `ent_<id>` (و`proj_<id>` إن بقي) والمخطط نفسه. **معاملة واحدة**: إما كل شيء أو لا شيء.
  لا تُمس جداول المنصّة المشتركة (إعدادات/مفاتيح الموديلات، سوابق المفاهيم، مكتبة الأسماء، تعديلات القوالب). **أي جدول جديد يحمل بيانات منظمة
  يُضاف إلى الخطة** (اختبار يتحقق أن كل `DataStore.EntityColumnTables` فيها).
- **API**: `DELETE /api/organizations/{id}` بجسم `{confirm: "<اسم المنظمة حرفيًا>"}` (سياسة `PlatformOwner`): 400 `confirm_mismatch`، 400 `default_org`
  للمنظمة الأولى (الإقلاع يعتمد عليها — تُعطَّل ولا تُحذف)، 404، 500 مع بقاء كل شيء عند الفشل. يُسجَّل تحذيرًا.
- **الواجهة**: زر «حذف» أحمر في صف كل منظمة عدا الأولى ← `delete-org-modal`: تحذير، عدد المستخدمين والكيانات، وزر «حذف نهائي» لا يُفعَّل إلا بكتابة
  الاسم حرفيًا؛ Escape/الخلفية تغلق.
- **تحقق حي** (SQL Server): منظمة بمسؤول ومستخدم وملف CSV وتصميم منشور ومفتاح وصول ← بعد الحذف لا صف لها في أي جدول، مخطط بياناتها وجدوله
  أُسقطا، والمنظمة الأخرى بملفاتها وتصاميمها كما هي؛ مسؤول المنظمة 403، اسم خاطئ/بلا جسم 400، الافتراضية 400؛ جلسة المحذوف 401 ولا يدخل ثانية.
  Playwright (1400، 390، الإنجليزية): الزر والنافذة والحذف، بلا تمرير أفقي. `OrganizationPurgeTests` 437/437.
- **قيود**: صور لقطات البريد التي أرسلتها المنظمة تُحذف (روابط الصور في رسائل «نسخ كبريد» القديمة تنكسر)؛ التكاملات عند العميل
  (IntegrationConnector) لا تُبلَّغ؛ منظمة كبيرة جدًّا قد تتجاوز مهلة 10 دقائق فلا يُحذف شيء.

## مؤشرات القيمة المكتسبة وأداء المشاريع في مكتبة المؤشرات (2026-12-07) ✅

- بطلب المستخدم أُضيفت 9 مؤشرات تحت تصنيف «إدارة المشاريع» (مجموعة فرعية جديدة «القيمة المكتسبة وأداء المشاريع»): CPI، SPI، EAC، VAC، TCPI،
  EMV، تأخر المعالم عن خط الأساس، نسبة استغلال الموارد، نسبة المنفعة إلى التكلفة (BCR). المكتبة صارت 3,848 مؤشرًا (الفهارس 3839–3847).
- **`wwwroot/js/kpi-library-extra.js`** (يُحمَّل بعد `kpi-library.js`): ملف الإضافات اليدوية — `kpi-library.js` مولَّد آليًا ويقرؤه الخادم بشكله الثابت
  (`SchemaAliasSeedGenerator`) فلا يُعدَّل. **الإضافة في آخر الملف فقط ولا يُحذف صف ولا يُعاد ترتيبه**: فهرس الصف معرّف المؤشر الذي تُحفظ به
  تعديلات وإيقاف مالك المنصّة. المعادلة تصل الموديل من الاسم الإنجليزي ومسودة الاستعلام (`NULLIF` ضد القسمة على صفر).
- الأسماء العربية اختيرت بحيث لا تُطلق قواعد الجدوى الصلبة خطأً (`WidgetRequirementResolver.TitleRules`): لا «الخطة» (تطلب مستهدفًا) ولا
  «احتمالية» (تطلب احتمالية الفوز) ولا «الميزانية»؛ «التكلفة» في CPI/EAC/BCR تطلب عمود تكلفة وهو صحيح.
- تحقق: تحميل الملفين في Node (3839 → 3848، التصنيف والمجموعة وأنواع القياس، والتحميل المكرر لا يضاعف). **البناء الحي بموديل على بيانات مشروع
  حقيقية (أعمدة EV/AC/PV/BAC) لم يُجرَّب، ولم يُفتح في المتصفح هنا** (الخادم التجريبي متوقف).

## «بيانات اللوحة» — المرحلة 1 ✅ نسخة بيانات خاصة بكل لوحة وصفحة البيانات (2026-12-07)

- **الخطة والقرارات** في `docs/plans/dashboard-data.md` (5 مراحل: 1 ✅ النسخة وصفحة البيانات؛ 2 التحديث من المصدر والتعارضات؛ 3 الإصدارات
  المحفوظة؛ 4 «قارن بإصدار»؛ 5 البدء من نموذج بلا بيانات). قرار المستخدم: لكل لوحة بياناتها وحدها، التعديل لا يمس المصدر، وكل بيان
  يقول من أين جاء وهل عُدِّل. اللوحة القائمة تبقى تقرأ من المصدر حتى يضغط المستخدم «انسخ البيانات إلى اللوحة».
- **التخزين** `DashboardData/DashboardDataStore.cs`: فهرس `dbo.DashboardDataTables(Id, HistoryId, EntityId, OrganizationId, SourceTable,
  SourceName, ViewName, RawName…)`، ولكل (لوحة، جدول مصدر) في مخطط الكيان **جدول فعلي** `ddr_<id>` (أعمدة المصدر بأنواعها بـ`SELECT … INTO`
  + أعمدة تتبّع: `__rid` معرّف، `__state` 0 أصلي/1 معدَّل/2 مضاف، `__del` محذوف، `__src` المصدر، `__orig` JSON القيم الأصلية للخلايا
  المعدَّلة، `__edits` JSON من عدّل كل خلية ومتى، `__at`/`__by`) و**طبقة عرض** `dd_<id>` (VIEW بأعمدة المصدر وحدها بلا المحذوف) هي ما تقرؤه
  استعلامات اللوحة. الحد `MaxRows` 200 ألف صف. التعديل في مكانه (UPDATE) بلا إعادة بناء؛ كتابة القيمة الأصلية نفسها تزيل علامة التعديل.
- **التوجيه** `DashboardDataSql.Retarget` (نقية، مختبَرة): بعد FROM/JOIN/APPLY يُستبدل الجدول (مؤهَّلًا أو مجردًا) بـ`[schema].[dd_x]` مع
  الاسم الأصلي اسمًا مستعارًا إن لم يكن له اسم مستعار؛ خارجها تُستبدل الصيغة المؤهَّلة فقط. `Untarget` العكس. `TryConvert`/`Format` لتحويل
  ما يكتبه المستخدم إلى نوع العمود (أرقام عربية، فواصل، ٪، تواريخ) ومقارنته.
- **الخدمة** `DashboardDataService`: `SourceTablesAsync` (جداول ملفات الكيان المذكورة في عناصر اللوحة بصلاحية صاحب بياناتها)، `CopyAsync`
  (ينسخ، ينسخ معاني الأعمدة، يوجّه `query.sql`/`query.table` وفلاتر اللوحة، **ويتحقق من كل استعلام مُعاد توجيهه بتنفيذه** — الفاشل يبقى
  على المصدر بتحذير)، `RetargetOnSaveAsync` (عند كل حفظ للوحة لها نسخة: عنصر جديد على جدول مصدر يُوجَّه، وجدول مصدر جديد يُنسخ — إلا
  لمحرّر غير المالك)، `UntargetForEntityAsync` (في `ChatController` قبل الموديل: لوحة المتابعة تُرسل له بأسماء المصادر)، `CleanupOrphansAsync`
  (عند الإقلاع ومسح السجل). حذف اللوحة يحذف بياناتها (`HistoryController`).
- **الصلاحيات** (`AnalyticsTools.DescribeSourcesAsync`): جداول `dd_…` تُضاف إلى `TableFiles` (معروفة لفحص الاستعلام) وإلى
  `SourceContext.DashboardDataTables`، ومقيَّدة لغير المسؤول إلا من أنشأ اللوحة/يملكها/له دور عليها (`ReadableHistoryIdsAsync`)؛
  **ولا تدخل الاكتشاف**: `GetVisibleTablesAsync` وقائمة جداول المعالج (`WidgetQueryService`) تستثنيانها — فالموديل والمعالج يعملان على
  المصادر دائمًا والتوجيه إلى النسخة يتم عند الحفظ. **أي قائمة جداول جديدة تُعرض للمستخدم أو الموديل تستثني `DashboardDataTables`.**
- **API** `Controllers/DashboardDataController.cs` (`/api/dashboard-data/{historyId}`، ضمن شاشات اللوحات في `ScreenAccess`): `GET` نظرة عامة
  (الجداول المنسوخة بأعمدتها وعدّاداتها + المصادر غير المنسوخة)، `GET summary` (لمن يرى اللوحة: `copied, edits, editedTables, labels`)،
  `GET source-rows?table=` (عيّنة 50 قبل النسخ)، `POST copy` (للمالك/المسؤول)، `GET tables/{tid}/rows?offset&limit&only&q`،
  `POST|PUT|DELETE tables/{tid}/rows[/{rid}]`، `POST …/restore`، `POST …/revert {column?}`، `GET tables/{tid}/export.xlsx[?empty=true]`
  (ClosedXML)، `POST tables/{tid}/upload` (يقرأ ويقترح مطابقة الأعمدة) ثم `POST …/upload/{token} {mapping, mode: append|replace}`.
  العرض والتعديل للمالك والمحرّر والمسؤول. `PUT /api/history/{id}` يعيد `{retargeted, filters}` حين وُجّه شيء، و`GET /api/share/{id}` يعيد
  `dataEdits`. `OrganizationPurge` يحذف طبقات العرض قبل الجداول وصفوف الفهرس.
- **الواجهة** (app.js قسم «بيانات اللوحة»، `DD`): زر «🗄️ البيانات» في شريط اللوحة (`#btn-dash-data`) وفي شريط «لوحات المتابعة» (`#ff-tk-data`)،
  وبند «🗄️ بيانات هذا العنصر» في قائمة ⋮. `dash-data-modal`: قبل النسخ المصادر بعيّنة وزر النسخ؛ بعده تبويب لكل جدول، رقائق تصفية بعدّاد
  (الكل/معدَّل/مضاف يدويًا/محذوف)، بحث، جدول بعمود الحالة (أيقونة+نص) وعمود المصدر، تعديل الخلية بالنقر أو Enter/F2، الخلية المعدَّلة ملوّنة
  وتحتها «كان: X» وزر ↶، حذف/استعادة/إرجاع الصف، «＋ صف جديد»، تنزيل Excel (بالبيانات أو نموذج فارغ)، ورفع Excel بمطابقة أعمدة وإضافة/استبدال.
  الإغلاق بعد تغيير يعيد تنفيذ عناصر اللوحة. `loadDashDataSummary` → `state.dashData`: شارة «✎ n تعديل يدوي على البيانات» في سطر المصادر
  (وفي رأس «لوحات المتابعة» والرابط العام) وعلامة ✎ على عنوان كل عنصر يقرأ من جدول معدَّل، وأسماء جداول النسخة تُعرض باسم مصدرها.
- **قيود المرحلة**: لا تحديث من المصدر بعد النسخ (المرحلة 2)؛ اللوحات التفاعلية وعناصر التكاملات الخارجية والعناصر بتخطيط المقارنة
  مستثناة؛ الاستعلام الذي يضم جدولين بفاصلة (`FROM a, b`) لا يُوجَّه؛ العمود الجديد لا يُضاف من الرفع؛ الاستبدال يمحو التعديلات اليدوية
  (بتأكيد)؛ رابط صفحة البيانات لمسؤول البيانات لم يُنفَّذ.
- **تحقق حي على SQL Server 2022 (حاوية)**: 38 فحص API (النسخ ووجّه 10 عناصر وفلتر، الأرقام نفسها بعد النسخ، تعديل/إرجاع خلية وصف، إضافة،
  حذف/استعادة، بحث، Excel ذهابًا وإيابًا بمطابقة أعمدة وقيمة مرفوضة، استبدال، عنصر جديد عند الحفظ يُوجَّه ويقرأ النسخة) و**المصدر في القاعدة
  كما هو** (240 صفًا بالإجمالي نفسه)، وحذف اللوحة يُسقط جدولها وطبقتها؛ Playwright 1400 و390 (33 فحصًا) بلا أخطاء JS ولا تمرير أفقي.
  `DashboardDataTests` 455/455. **لم يُجرَّب**: متابعة لوحة لها نسخة بالمحادثة بموديل حقيقي، جدول قريب من 200 ألف صف، ولوحة عميل حقيقية
  باستعلامات معقّدة (CTE، ضم عدة جداول).

## «بيانات اللوحة» — المرحلة 2 ✅ السحب من المصدر، مفتاح الصف، التعارضات، والتحديث التلقائي من جهة المصدر (2026-12-07)

- **قاعدة الدمج واحدة في الاتجاهين** (`DashboardDataStore.PullAsync(t, force)`، بقفل لكل جدول ومعاملة واحدة): بمفتاح صف — الصف غير المعدَّل
  يأخذ قيم المصدر (UPDATE بمقارنة EXCEPT)، المعدَّل يُعالَج خلية خلية بـ`DashboardDataSql.MergeRow` (نقية، مختبَرة: غير المعدَّلة تأخذ المصدر؛
  المعدَّلة تبقى، فإن لحق بها المصدر زال التعديل، وإن غيّرها المصدر عن «الأصل» سُجّل **تعارض** في `__conf` بقيمة المصدر الجديدة)، المضاف يدويًا
  يبقى، المحذوف من المصدر يُحذف إلا المعدَّل فيُعلَّم `__gone`، صف جديد يُضاف، عمود جديد `ALTER TABLE ADD` بنوعه ثم تُعاد طبقة العرض، وعمود
  اختفى يبقى بقيمه ويُسجَّل في `GoneColumnsJson`. **بلا مفتاح**: استبدال صفوف المصدر كلها (المضاف يدويًا يبقى). **التعديل لا يُمحى بصمت**:
  ما سيضيع (بلا مفتاح: كل تعديل/حذف يدوي؛ وبأي وضع: صفوف رُفعت من Excel بـ«استبدال» أي `__src` ≠ اسم المصدر) يعيد `needsForce` + `lostEdits`
  بلا تغيير ما لم يُرسل `force`. فشل SQL (تغيّر نوع عمود) = تراجع كامل برسالة. أعمدة جديدة على الجدول الفعلي `__conf`/`__gone` (تُضاف لنسخ
  المرحلة 1 عند أول قراءة `EnsureRawAsync`؛ **`__gone` يقبل NULL**) وعلى الفهرس `KeyColumn/SourceFingerprint/PulledAt/LastPullJson/GoneColumnsJson`.
- **مفتاح الصف** (عمود واحد يختاره المستخدم): `KeyCandidatesAsync` = أعمدة موجودة في المصدر والنسخة قيمها في المصدر فريدة وبلا فراغ (يُقترح ما
  يشبه اسمه معرّفًا)، `SetKeyAsync` يرفض عمودًا مكررًا/فارغًا في بيانات اللوحة نفسها. المفتاح لا يُعدَّل من صفحة البيانات. مفتاح صار مكررًا في المصدر = خطأ بلا تغيير.
- **«المصدر تغيّر»**: بصمة المصدر (`COUNT_BIG` + `CHECKSUM_AGG(BINARY_CHECKSUM(*))`، بلا ذاكرة مؤقتة) تُحفظ عند النسخ وكل سحب وتُقارن في
  `SourceChangedAsync` (null = المصدر اختفى)؛ `summary` يعيد `sourceChanged/changedSources/conflicts`.
- **الحسم**: `ResolveCellAsync` (قيمة المصدر: يزول التعديل؛ تعديلي: يصير المصدر الحالي هو «الأصل»)، `ResolveGoneAsync` (احذفه، أو أبقِه صفًّا
  يدويًّا)، وإرجاع خلية عليها تعارض يأخذ قيمة المصدر الحالية.
- **API**: `POST /api/dashboard-data/{hid}/pull {tableId?, force?}` → `reports[]`، `GET tables/{tid}/key-candidates`، `PUT tables/{tid}/key {column}`،
  `POST tables/{tid}/rows/{rid}/resolve {column?, take: source|mine}`؛ الصفوف تعيد `conflicts`/`gone` و`only=conflict`.
- **جهة المصدر**: الخيار يُحفظ على المصدر في `dbo.DashboardDataSourceOptions(EntityId, SourceTable, AutoPush)` (في `OrganizationPurge`).
  الخطاف `RepositoryStore.DataUpdated` (يُضبط في Program.cs) يُنادى بعد **كل** استبدال لبيانات جدول ملف (رفع نسخة، مزامنة رابط، نظام خارجي،
  سجلات تصميم) → `DashboardDataService.PushFromSourceAsync`: إن كان الخيار مفعّلًا تُسحب البيانات إلى كل لوحة لها نسخة من الجدول **بلا إجبار**
  (جدول سيفقد تعديلات يُتخطّى ويُذكر)، والتقرير يُحفظ في الذاكرة دقيقتين. `DashboardDataLinksController` (`/api/dashboard-data-links`): `GET`
  (لكل ملف: عدد اللوحات وعناوينها و`auto`/`canManage`)، `PUT {fileId}/auto {on}`، `POST {fileId}/push` (ادفع الآن)، `GET {fileId}/last` (تقرير آخر دفع، يُقرأ مرة).
- **الواجهة**: في صفحة البيانات شريط `#dd-srcbar` (الحالة + «⬇ اسحب من المصدر» + زر «🔑 مفتاح الصف» بلوحة اختيار)، رقاقة «⚠ تعارض»، الخلية
  المتعارضة تعرض «في المصدر الآن: X» بزرّي «خذ قيمة المصدر/أبقِ تعديلي»، والصف المحذوف من المصدر بزرّي «احذفه/أبقِه». على اللوحة للمحرّر شارة
  «⚠️ المصدر تغيّر — اسحب» أو «n تعارض ينتظر قرارك». في «البيانات» شارة على الملف «📊 n لوحة مرتبطة · التحديث التلقائي مفعّل/موقوف» (النقر
  يبدّل، والتفعيل يدفع البيانات الحالية فورًا)، وعند رفع نسخة لملف له لوحات والخيار موقوف يُسأل صاحبه مرة، وبعد أي تحديث/مزامنة إشعار بتقرير اللوحات.
- **قيود**: مفتاح من عمود واحد (لا مركّب)؛ صف يدوي بمفتاح يساوي صفًّا جديدًا في المصدر يبقى مكررًا؛ تقرير الدفع وقفل الجدول في الذاكرة (خادم واحد)؛
  البصمة مسح كامل للمصدر عند كل فتح للوحة لها نسخة؛ تحديث مصدر بمزامنة مجدولة يدفع بصمت (التقرير في `LastPullJson` فقط).
- **تحقق حي على SQL Server**: 56 فحص API (دمج، تعارض وحسمه بالاتجاهين، صف محذوف، عمود جديد وطبقة العرض، التلقائي، ادفع الآن، بلا مفتاح
  يُتخطّى ثم يُستبدل بالإجبار، المصدر لا يتأثر بتعديلات اللوحة) + Playwright 1400 و390 (27 فحصًا) بلا أخطاء JS ولا تمرير أفقي، والمرحلة 1 بلا
  تراجع (38). 460/460. **لم يُجرَّب**: جدول قريب من 200 ألف صف، مصدر تغيّر نوع عموده فعلًا، والدفع من مزامنة نظام خارجي حقيقي.

## صفحة بيانات النموذج: عقود بيانات لكل النماذج (2026-12-07) — الخطوة 1 ✅

- **القرار** (المستخدم بعد تجربة «بيانات اللوحة»): لكل نموذج صفحة بيانات ثابتة الجداول والأعمدة في كل الكيانات واللوحات؛ تُملأ من المصدر
  بمطابقة الأعمدة، والعمود بلا مقابل فارغ بالأحمر، والعنصر المحذوف من اللوحة تسقط أعمدته. أعمدة حقيقية بمستوى الصف (لا عمود لكل مؤشر)
  مع إعادة كتابة جمل العناصر عليها لكل النماذج، وأكثر من جدول عند الحاجة. **المرحلة 3 من «بيانات اللوحة» (الإصدارات) أُوقفت.**
- **العقود** `Templates/Contracts/<id>.json` (222 ملفًا = كل نماذج اللوحات غير التفاعلية؛ `Content Update … CopyToOutputDirectory`):
  `{id, tables[{key, name, grain, columns[{name, type: text|number|date, concept?, key?, values?, note}]}], filters[{label, table, column}],
  widgets[{title, type, table, sql, xKey?, yKey?, series?}]}`. العناصر بعدد عناصر النموذج وترتيبها وعناوينها حرفيًا. الجمل T-SQL والجداول
  `{key}` والأعمدة بين `[ ]` والنصوص `N'…'`؛ أشكال الناتج: kpi = `label, value` صف واحد؛ pie/funnel = `label, value`؛ bar/line بأعمدة عربية
  و`xKey/yKey|series`؛ table عناوين عربية؛ scatter `label, x, y`. **كتبها 16 وكيلًا بالتوازي** بموجز ومدقق في scratchpad الجلسة
  (`tc/BRIEF.md`، `tc/validate.py`: ينشئ الجداول في مخطط `tcv` على SQL Server وينفّذ كل جملة على جدول فارغ ثم بيانات تجريبية ويفحص الشكل
  والحدود وأن كل عمود مستخدم) — **222/222 مرّت**؛ 1–5 جداول للنموذج، 2,640 عمودًا، 2,680 عنصرًا. **تعديل عقد يدويًا يجب أن يُعاد عليه المدقق.**
  النماذج التفاعلية الـ17 عقودها مشتقة وقت الإقلاع من حقل `Contract` الخاص في كل موفّر (`InteractiveTableContract`، انعكاسًا، بلا جمل).
- **الخادم** `Templates/TemplateDataContracts.cs` (singleton): تحميل + `Validate` بنيوي (المرفوض يُسجَّل تحذيرًا)، `TablesOf`، `ColumnsOf`
  (الأسماء بين أقواس خارج النصوص من جداول الجملة)، `Usage` (لكل عمود العناصر والفلاتر). `GET /api/templates/{id}/data-contract`
  (بلا SQL؛ مع `widgets/filters` لكل عمود و`conceptLabel`) و`GET /api/templates/data-contracts`.
- **الواجهة** (app.js قسم «صفحة بيانات النموذج»، `DD.tpl`): زر «صفحة البيانات» (`#gal-data-btn`) في معاينة المعرض → `openTemplateData`؛
  و`openDashData` للوحة لها `templateKey` يفتح صفحة النموذج أولًا مع تبديل «بيانات المصادر الحالية» (المسار القديم صار `openDashDataCopy`).
  `ddRenderTemplate`: تبويب لكل جدول بعدد أعمدته، صف عناوين + صف «النوع / ✕ لا يوجد له مقابل» بالأحمر، و«تعريف الأعمدة» (النوع، ما يُكتب
  فيه، القيم المعتمدة، يستخدمه). العمود الذي لا يستخدمه أي عنصر باقٍ في اللوحة (بالعنوان الأصلي `templateTitle` أو `title`) ولا فلتر يسقط،
  مع «إظهارها» مشطوبة. CSS في ذيل jeem.css (`.dd-tpl-*`).
- **تحقق**: `TemplateDataContractTests` (كل نموذج له عقد بعناوينه، كل عمود مستخدم، الاستخراج والتحقق) 464/464؛ Playwright على الخادم الحقيقي
  (1400، 390، الإنجليزية) 35 فحصًا: المعرض → صفحة «مسار المبيعات» بجدولين و14+3 عمودًا بالأحمر، لوحة بلا عنصري الخسارة تُسقط «سبب الخسارة»
  وتعرضه مشطوبًا عند الطلب، نموذج تفاعلي، Escape، بلا أخطاء JS ولا تمرير أفقي.
- **ملاحظات من الوكلاء** (الخطوة 3 أُنجزت أدناه): جمل كثيرة بجداول مشتقة/`CROSS JOIN` لأحدث تاريخ لن يصلها حقن الفلتر في
  WHERE الرئيسية؛ «التحويل/الهدف» بعضها تحوّل kpi بنسبة؛ التوحيد داخل كل دفعة لا بين الدفعات («الفرص» مقابل «الصفقات»).

### الخطوة 2 ✅ ربط أعمدة صفحة البيانات بالمصدر وملؤها (2026-12-07)

- **التخزين** `DashboardData/DashboardContractData.cs`: فهرس `dbo.DashboardContractTables(Id, HistoryId, EntityId, OrganizationId, TemplateId,
  TableKey, PhysName, SourceTable, SourceName, MappingJson, Rows, FilledAt, UpdatedBy, UpdatedAt)` + جدول فعلي `dct_<12hex>` لكل (لوحة، جدول عقد) في
  مخطط الكيان بأعمدة العقد بأسمائها وأنواعها (نص `NVARCHAR(1000)`، رقم `FLOAT`، تاريخ `DATE`) + `__rid`. `SaveAndFillAsync` في معاملة: حذف وإنشاء
  ثم `INSERT … SELECT TOP (200000) TRY_CONVERT(...)` من المصدر للأعمدة المربوطة فقط (الباقي NULL). يُحذف مع اللوحة (`HistoryController`)
  ومع اللوحات اليتيمة عند الإقلاع ومسح السجل، وفي `OrganizationPurge`.
- **الاقتراح** `ContractMatcher` (ساكن، مختبَر، بلا موديل): درجة 3 لتطابق الاسم الموحَّد (`ConceptCatalog.Normalize`)، 2 لتطابق المعنى (مفهوم العمود في
  `ColumnSemantics` أو تخمينه من الاسم مقابل `concept` العقد)، بشرط توافق النوع (`Compatible`: الرقم يقبل رقمًا فقط، التاريخ تاريخًا أو نصًا)؛
  ربط جشع بكل عمود مصدر مرة؛ الجدول المقترح أكثرها مطابقة بحد أدنى `MinMatches` (عمودان أو ثلث الأعمدة).
- **المرشّحون** `DashboardDataService.CandidateTablesAsync`: جداول ملفات الكيان المرئية لصاحب بيانات اللوحة (`GetVisibleTablesAsync` — بلا جداول
  اللوحات الخاصة) بأعمدتها وأنواعها ومعانيها. جداول `dct_` لا تظهر للموديل ولا في «البيانات» ولا المعالج (منذ الخطوة 3 تُسجَّل «معروفةً» فقط — انظر أدناه).
- **API** `Controllers/DashboardContractController.cs` (`/api/dashboard-contract/{historyId}`، ضمن شاشات اللوحات في `ScreenAccess`): `GET` (العقد،
  المرشّحون، لكل جدول الربط والصفوف والاقتراح)، `PUT tables/{key} {sourceTable, mapping}` (المصدر من المرشّحين فقط؛ بلا `mapping` = الربط
  المقترح على ذلك الجدول؛ `sourceTable:null` يفكّ الربط ويفرغ الجدول؛ عمود نصي لعمود رقمي 400)، `POST tables/{key}/refill`، `GET tables/{key}/rows`.
  العرض لمن يرى اللوحة، والتعديل للمالك والمحرّر والمسؤول.
- **الواجهة** (`ddTplLoadState/ddTplSave/ddTplLoadRows` في app.js): في وضع اللوحة شريط «المصدر» بقائمة الملفات وعدد الصفوف و«⟳ أعد الملء من المصدر»،
  وصندوق «💡 اقتراح: «X» يطابق n من m عمود» بزر «طبّق الاقتراح واملأ»، وتحت كل عمود قائمة مقابله (الأحمر «✕ لا يوجد له مقابل»، والأخضر «← العمود»)،
  والصفوف المملوءة (أول 100) بخلايا حمراء فاتحة للأعمدة بلا مقابل، وشارة «✓ كل الأعمدة لها مقابل». كل تغيير يحفظ ويعيد الملء فورًا.
- تحقق حي على SQL Server: 17 فحص API (الاقتراح يختار الملف ويربط 5 من 7 أعمدة، ملء 240 صفًا، غير المربوط NULL، إعادة الربط، رفض نص→رقم وجدول خارجي
  ومفتاح مجهول، الربط الآلي، إعادة الملء، فكّ الربط، بقاء الحالة، لا `dct_` في المصادر والملفات) وحذف اللوحة يُسقط جداولها؛ Playwright (1400، 390،
  الإنجليزية) 30 فحصًا بلا أخطاء JS ولا تمرير أفقي. `ContractMatcherTests` 467/467. **لم يُجرَّب** على بيانات عميل حقيقية ولا جدول قريب من 200 ألف صف.

### الخطوة 3 ✅ عناصر اللوحة تُحسب من جمل النموذج على صفحة البيانات (2026-12-07)

- **الخدمة** `DashboardData/DashboardContractService.cs` (singleton) — `ApplyAsync(entry, contract)` بلا موديل: كل عنصر في اللوحة عنوانه
  (`templateTitle` ثم `title`) يطابق عنصر عقد: إن كانت كل جداوله مربوطة وكل أعمدته المستخدمة (`ColumnsOf`) لها مقابل ← `Bind` يبدّل `{key}`
  (خارج النصوص المقتبسة) بالاسم المؤهَّل `[ent_x].[dct_y]` وينفّذ عبر `WidgetQueryService.ExecuteSqlFilterAsync` (القراءة فقط وفحص الصلاحيات)
  بصلاحية صاحب بيانات اللوحة (`DashboardDataService.OwnerSelectionAsync`، مثبَّتة على كيان اللوحة)، ثم يضع `type` و`query {table: ent_x.dct_y, sql}`
  و`data` و`xKey/yKey/series` من العقد، و`source` «من صفحة بيانات النموذج: جدول «X» المملوء من «Y»…»، ويحفظ `templateTitle`. وإلا `PendingReason`
  («جدول «X» بلا مصدر» / «العمود «X» في «Y» بلا مقابل») — يصير العنصر `noData` بالسبب **فقط إن كان يُحسب من الصفحة أو بلا بيانات أصلًا**، وغيره يبقى
  على حاله. فشل التنفيذ = تحذير والعنصر كما هو. العناصر غير الموجودة في العقد لا تُمس. **الفلاتر**: فلاتر العقد على أعمدة **نصية** مربوطة تصير
  `multi_select` على جدول الصفحة بقيم `SELECT DISTINCT` (≤50، يُتخطّى ما له أقل من قيمتين)، و`display` يُحفظ من فلتر سابق بالاسم نفسه؛ فلاتر اللوحة
  القديمة تبقى إن كان عنصر ما زال يقرأ جدولها وليس لها اسم فلتر من العقد. فلاتر التاريخ في العقود (256) **لا تُضاف** لأن المسار الحتمي لا ينفّذ فلاتر المدى.
  يحفظ بـ`HistoryStore.UpdateContentAsync`.
- **الصلاحيات** (`AnalyticsTools.DescribeSourcesAsync`، معامل اختياري جديد `DashboardContractStore`): جداول `dct_` **المربوطة** تُسجَّل كجداول «بيانات اللوحة»
  (`TableFiles` بالوسم «بيانات النموذج: …»، `DashboardDataTables`، ومقيَّدة لمن لا دور له على اللوحة بـ`ReadableHistoryIdsAsync`) — فتعمل التحديثات والفلاتر
  والرابط الحيّ ولا تدخل الاكتشاف. `DashboardContractStore`: `ListForEntityAsync`، `DisplayName`، `QualifiedName`، `DistinctAsync`.
- **API**: `PUT tables/{key}` و`refill` صارا يشغّلان `ApplyAsync` بعد الملء ويعيدان `apply {applied, filters, pending[{title,reason}], warnings, widgets,
  dashboardFilters}`؛ و`POST /api/dashboard-contract/{hid}/apply` جديد (للمحرّر). ملخص «بيانات اللوحة» (`SummaryOfAsync`، ومعه رابط المشاركة) يضيف
  `labels` لجداول الصفحة باسم مصدرها فيُعرض سطر المصادر بالاسم لا «dct_…».
- **الواجهة** (`ddTplTakeApply/ddTplApplyNow/ddTplApplyHtml`): بعد كل ربط/ملء تُستبدل `state.dashboard.widgets/filters` بما حفظه الخادم (وتُحذف الفلاتر
  النشطة لمعرّفات زالت) وتُعاد رسم اللوحة؛ صندوق `.dd-tpl-applied` «✓ n عنصر يُحسب من صفحة البيانات · m فلتر بقيم حقيقية» بزر «⟳ أعد حساب العناصر»
  (أو «احسب عناصر اللوحة من صفحة البيانات» قبل أول تشغيل) وقائمة «⏳ n عنصر ينتظر» بالأسباب.
- **قيود**: نوع العنصر يُضبط من العقد (تغيير المستخدم لنوع الرسم يُستبدل عند إعادة الحساب)؛ الفلتر يُحقن في WHERE الرئيسية فلا يصل لجمل بجداول
  مشتقة/`CROSS JOIN`، وقد يفشل في جملة تضم جدولين بنفس اسم العمود (غموض)؛ فلتر جدول لا يؤثر على عناصر جدول آخر في الصفحة؛ (الملء صار يتبع تحديث
  المصدر تلقائيًا — انظر «تتبّع تحديث الملف» أدناه).
- **تحقق حي على SQL Server**: 16 فحص API (ربط الطلبات يشغّل 7 عناصر و2 معلّقان بسببهما، الإجمالي = مجموع المصدر 1,164,500، العدّ 240، الخط الشهري، المناطق 4،
  عنصر المستهدف يبقى، الصفقات `noData` بالسبب، العنصر الخاص لا يُمس، فلتر المنطقة بأربع قيم، التحديث بفلتر «الرياض» = 313,600، فكّ مقابل عمود ← `noData`
  بالسبب وإعادته تعيد العنصر، `apply`، لا `dct_` في المصادر)؛ Playwright (1400، 390، الإنجليزية) 28 فحصًا بلا أخطاء JS ولا تمرير أفقي.
  `ContractApplyTests` 469/469. **لم يُجرَّب** على بيانات عميل حقيقية ولا على أكثر من نموذج واحد حيًّا (`sales-exec`).

### الخطوة 4 ✅ البناء من نموذج بلا بيانات: الكتابة اليدوية ورفع Excel (2026-12-08)

- **الوضع اليدوي**: عمود `DashboardContractTables.Mode` (`manual` أو null، بـ`COL_LENGTH`)؛ `IsManual`، و`IsReady` = مربوط بمصدر أو يدوي — كل
  مكان كان يشترط `SourceTable != null` صار `IsReady` (`PendingReason`، فلاتر العقد، تسجيل `dct_` في `AnalyticsTools`). في اليدوي كل الأعمدة متاحة
  (لا ربط)، والجدول **الفارغ** يُبقي عناصره «تنتظر» بسبب «جدول «X» … فارغ». `SetManualAsync` يُنشئ الجدول إن غاب وإلا **تبقى صفوفه** (نقطة بداية)؛
  `SaveAndFillAsync` (الربط بمصدر) يعيد `Mode` إلى null ويُعيد البناء من المصدر (الواجهة تؤكّد قبل حذف صفوف يدوية). `refill` على جدول يدوي 400.
  `InsertRowsAsync`/`UpdateRowAsync`/`DeleteRowAsync`/`AllValuesAsync`، و`ConvertRow` (ساكنة، مختبَرة) تحوّل النص لنوع العمود عبر
  `DashboardDataSql.TryConvert` (أرقام عربية، فواصل، تواريخ). `RowsAsync` صار يعيد `__rid`. `Rows` يُحدَّث بعد كل تعديل.
- **API** (`DashboardContractController`): `PUT tables/{key}/manual`، `POST tables/{key}/rows {values}`، `PUT|DELETE tables/{key}/rows/{rid}` (للجدول اليدوي
  فقط، وإلا 400)، `GET tables/{key}/export.xlsx[?empty=true]` (العناوين بتلميح لكل عمود بنوعه وقيمه)، `POST tables/{key}/upload?mode=append|replace`
  (multipart؛ `UploadParser`؛ مطابقة العناوين بـ`NormalizeHeader`؛ يعيد `added/total/rejected/firstRejected/unmatched` و`apply`). تعديل الصفوف **لا** يعيد
  الحساب؛ الواجهة تنادي `apply` عند الإغلاق (`T.dirty`، يُعلَّم قبل الطلب حتى لو أُغلقت الصفحة قبل الرد)، والرفع يعيده فورًا.
- **«ابدأ بلا بيانات»**: `POST /api/history/blank-from-template {templateId}` (`HistoryController`) — لوحة مسودة بعناصر العقد (عنوان/نوع/`templateTitle`/صفحة
  الكتالوج، `noData` بسبب «اكتب بيانات «X»…») و`TemplateId`، وكل جداول العقد يدوية فارغة. زر `#gal-blank-btn` في معاينة المعرض (غير التفاعلية، مضيف
  المحادثة فقط) → `startBlankFromTemplate`: تُفتح اللوحة من رد الإنشاء مباشرة (لا تنتظر `loadHistory`) ثم صفحة بياناتها.
- **الواجهة** (`ddRenderTemplate`): خيار «✍️ اكتب البيانات بنفسك (أو ارفعها من Excel)» (`__manual`) في قائمة المصدر، الجدول خانات قابلة للتعديل (`.dd-tpl-cell`،
  Enter/مغادرة يحفظ، Escape يعيد القيمة ولا يغلق النافذة، القيمة المرفوضة `.bad`)، سطر جديد `.dd-tpl-newrow` بـ«＋ أضف» (Enter)، 🗑 لكل صف، `datalist` للقيم
  المعتمدة، وأزرار نموذج Excel/Excel بالبيانات/رفع Excel مع «إضافة/استبدال». الاقتراح لا يظهر للجدول اليدوي.
- **أداء**: (1) `WidgetQueryService.PrepareScopeAsync` + `ExecuteSqlFilterAsync(..., QueryScope?, ct)`: وصف المصادر والمخطط مرة واحدة لكل عناصر اللوحة في `ApplyAsync`
  (كان ~1.8 ثانية لكل عنصر: 14 ثانية للوحة → 1.1). (2) `RepositoryStore.ListAsync`: عدّ استخدام الملفات في اللوحات صار استعلامًا واحدًا (`VALUES` + `LEFT JOIN … LIKE`،
  دفعات 500) بدل استعلامين لكل ملف — يُستدعى مع كل وصف للمصادر. باقٍ: «السجل» يفحص صلاحية مالك كل لوحة نشطة بوصف مصادر لكل واحدة (8 ثوانٍ لـ47 لوحة هنا).
- تحقق حي على SQL Server: API 26/26 (الإنشاء بعشرة عناصر تنتظر وجداول يدوية، إضافة بأرقام عربية، رفض قيمة، تعديل، الحساب 4500 والعدّ 2 والمصدر «يدويًا» وفلتر
  المنطقة، الجدول الفارغ ينتظر، Excel فارغ وبالبيانات، رفع CSV بإضافة ثم استبدال مع قيمة مرفوضة، حذف، refill 400، الصفوف على جدول غير يدوي 400، الملخص «بيانات
  مكتوبة في اللوحة»، لا `dct_` في «البيانات»)؛ Playwright (1400، 390، الإنجليزية) 55/55 من المعرض حتى اللوحة المحسوبة (5,000)؛ رجوع الخطوة 3: API 16/16 والواجهة
  28/28. `ContractApplyTests` 471/471. **لم يُجرَّب** إلا على `sales-exec`.

### فلاتر المدى (تاريخ/رقم) في المسار الحتمي (2026-12-08) ✅

- كانت فلاتر `date_range`/`numeric_range` تُرسم ولا تُعاد بها أي عناصر (app.js كان يتخطّاها). الآن `FilterCondition` يحمل `from`/`to` اختياريين
  (فارغ `values`)، و`WidgetQueryService.RangeClause` (internal static، مختبَرة) يحوّلهما شرطًا شاملًا بمعاملات مكتوبة النوع: عمود رقمي (`SqlType`
  أو حدّان رقميان بلا شكل تاريخ) ← `TRY_CONVERT(float, …) >=/<=`، وغيره ← `TRY_CONVERT(date, …) >= من` و`< اليوم التالي للنهاية`؛ الحد غير الصالح
  يُهمل. يسري على كل مسارات التحديث (`/api/widgets/query|sql-filter|kpi-delta`، تحديث اللوحة النشطة، الرابط الحيّ). app.js: `filterConditionOf(def, values)`
  في `applyFilters` و`loadKpiDeltas`؛ `buildRangeFilterControl` يضع `min/max` من الفلتر و`aria-label` للحقلين.
- **صفحة بيانات النموذج**: فلاتر العقد على أعمدة تاريخ/رقم مربوطة صارت `date_range`/`numeric_range` بحدّين `min/max` من بيانات الصفحة
  (`DashboardContractStore.RangeAsync`، يُتخطّى عمود بقيمة واحدة)، ومعرّف كل فلتر بترتيبه في العقد (`tpl-<table>-<n>`) فيبقى ثابتًا مهما سقط غيره.
- **علّة أُصلحت بالمناسبة**: سطر المصادر كان يعرض «dct_…» بدل اسم المصدر لأن `loadSources` يستبدل `state.tableLabels` كله فيمسح أسماء ملخص
  «بيانات اللوحة» إن وصل قبله؛ الآن تُحفظ في `state.dashDataLabels` وتُدمج عند كل تحميل للمصادر.
- تحقق حي (SQL Server): API 10/10 (min/max من البيانات، مدى مغلق ومفتوح، مع فلتر المنطقة، حدود غير صالحة، مدى رقمي، الخط الشهري بشهرين)، Playwright 27/27 (1400، 390، الإنجليزية: الحقلان بحدّيهما، الحساب للمدى، المسح يعيد الإجمالي، اسم المصدر بلا dct_)، و`RangeFilterTests` 475/475.

### الخطوة 5 ✅ «استخدم هذا النموذج» يبني من صفحة البيانات وحدها + مقابلة القيم (2026-12-08)

- **قرار المستخدم**: لا عنصر من النموذج يقرأ من مكان غير صفحة البيانات، وكل الجمل جمل النموذج؛ البيان غير الموجود = عنصر فارغ بسببه. والقيم
  **تبقى بقيم ملف العميل** والجمل هي التي تُترجم. النماذج التفاعلية الـ17 مرحلة لاحقة (لها مزوّدات بيانات تطابق بالموديل في كل فتح، وبياناتها
  على مستوى الكيان لا اللوحة).
- **البناء** `POST /api/history/build-from-template {templateId, files?}` (`HistoryController.BuildFromTemplate`؛ `from-template` القديم للتفاعلية):
  لوحة بعناصر العقد (`TemplateWidgets`) ← `DashboardContractService.AutoLinkAsync` (لكل جدول: `EnsureAnalyzedAsync` لمعاني أعمدة المرشّحين بمهلة 45 ث ثم
  `ContractMatcher.Suggest`؛ بلا ملف مناسب → جدول يدوي فارغ؛ الجداول المربوطة سلفًا لا تُمس) ← `MapValuesAsync` ← `ApplyAsync(strict: true)` (كل عنصر
  من العقد لا يُحسب يصير `noData` بسببه حتى لو كان له بيانات من مكان آخر) ← ملخص في `Summary`. نموذج بلا عقد → 400 `no_contract` والواجهة تعود لـ`ask`.
  الواجهة `buildFromTemplate(d, text)` من `galUseTemplate` و`ffTrackAsk`. `POST /api/dashboard-contract/{hid}/adopt` ينقل لوحة قديمة (AutoLink + strict)،
  ولافتة `ddTplAdoptHtml` في الصفحة حين يقرأ عنصر من العقد جدولًا ليس `dct_`. بطاقة `noData` لعنصر من نموذج (`templateTitle` + `templateKey`) زرها الوحيد
  «🗄️ افتح صفحة البيانات».
- **مقابلة القيم** `DashboardData/ContractValues.cs`: `Terms(contract)` = القيم المعتمدة + كل ثابت نصي تقارنه جمل العناصر بعمود (مثل `الجنسية = N'سعودي'`)،
  `Normalize`/`Deterministic`، و`Canonicalize(sql, maps)` يستبدل العمود **في مواضع المقارنة فقط** (قبل `=`/`<>`/`IN`، بعد `=`/`CASE`، و`MAX|MIN(عمود) =`) بـ
  `(CASE [col] WHEN N'Won' THEN N'مكسوبة' … ELSE [col] END)` — لا داخل النصوص ولا بعد AS؛ SELECT/GROUP BY تبقى بقيم العميل. التخزين `ValueMapJson` على
  `DashboardContractTables` (`{عمود: {قيمة المصدر: قيمة النموذج | null}}`؛ null = بلا مقابل عمدًا فلا يُعاد سؤاله). `ContractValueMapper.SuggestAsync`: حتمي ثم
  نداء واحد بموديل تحليل المعاني لكل جدول (`[قيم النموذج] …` في الاستهلاك)، والرد خارج قيم النموذج يُهمل؛ الفشل يُبقي ما لم يُقابَل لملء لاحق. يعمل بعد كل
  ملء (`Map`/`refill`/البناء). `GET` الصفحة يعيد لكل جدول `values[{column, terms, sourceValues[{value, to, status: same|mapped|none|pending}]}]`،
  و`PUT tables/{key}/values {column, map}` يحفظ ويعيد الحساب بلا إعادة ملء. الواجهة `ddTplValuesHtml` («🔁 مقابلة القيم»، يبقى مفتوحًا عبر إعادة الرسم).
- **علّة أُصلحت بالمناسبة** (`ColumnSemanticsService`): جدول قيد التحليل (رُفع للتو) كان `EnsureAnalyzedAsync` يتخطّاه بلا انتظار فيُبنى بلا معانٍ؛ صار
  `_inFlight` قاموس مهام يعيد المهمة الجارية فينتظرها (يفيد البناء المرحلي أيضًا).
- **تحقق**: `ContractValuesTests` + 482/482؛ كل جمل النماذج الـ2,680 بعد المقابلة نُفّذت على SQL Server ببيانات بقيم «EN:…» وقورنت بالأصلية على بيانات بقيم
  النموذج: **صفر اختلاف** (`scratchpad/cv/compare.py`). حي على SQL Server بموديل وهمي (`scratchpad/bt/mock_llm.py`) وملف فرص إنجليزي القيم 300 صف: 12 من 13
  عمودًا، **20 من 23 عنصرًا** محسوبة (الثلاثة الباقية: المستهدفات والاتفاقيات ونوع القطاع غير موجودة)، «الفرص المكسوبة» = مجموع Won في الملف بالضبط، والمسار
  بمراحل «Qualification…» بترتيب النموذج؛ Playwright 55/55 (1400، 390، الإنجليزية: المعرض، «لوحات المتابعة»، قسم المقابلة وتغييرها، لافتة النقل والنقل)، والرجوع:
  c3 16/16، c4 26/26 و55/55، فلاتر المدى 10/10 و27/27. **لم يُجرَّب بموديل حقيقي ولا على ملف عميل.**

### ربط أعمدة صفحة البيانات بقراءة القيم (2026-12-08) ✅

- **العلّة** (لوحة «متتبع الفرص» عند المستخدم فارغة بعد البناء الجديد، والقديم كان مملوءًا من الملف نفسه): الربط الحتمي بالاسم والمعنى وحدهما
  ربط `Owner` (قيمه أسماء جهات) بـ«مدير الحساب» لأن معناه «المسؤول»، فبقيت «الجهة المالكة» بلا مقابل، ولم يجد «نوع القطاع» لعمود `Private or Public`.
  المسار القديم كان سليمًا لأن الموديل يرى القيم.
- **`DashboardData/ContractColumnMatcher.cs`** (singleton): لكل جدول عقد نداء واحد بموديل تحليل المعاني (`[ربط الأعمدة] …` في الاستهلاك) يرى أعمدة
  النموذج (النوع، الملاحظة، القيم المعتمدة) وأعلى `MaxCandidates` (5) ملفات مرشّحة بأعمدتها ونوعها ومعناها و**عيّنة قيمها** (`DataProfileService.ProfileOneAsync`،
  ≤8 قيم أو المدى؛ الملف يُفحص مرة لكل بناء)، ويرد `{file, columns}`. `Parse` لا يثق بالرد: الملف من المرشّحين وإلا يُهمل الرد، العمود موجود ومتوافق النوع،
  كل عمود مصدر مرة واحدة، والحد الأدنى `MinMatches` نفسه؛ `file: null` = لا مصدر. أي فشل يعود للحتمي مع تحذير «رُبطت بالأسماء فقط».
  يُستخدم في `AutoLinkAsync` (البناء والنقل) وفي `PUT tables/{key}` بلا `mapping` (`SuggestMappingAsync` على الملف المختار). اقتراح `GET` في الصفحة ما زال حتميًا (لا نداء موديل عند كل فتح).
- **الواجهة**: زر «🪄 أعد ربط الأعمدة آليًا» (`#dd-tpl-rematch`) بجوار «أعد الملء» بتأكيد (يستبدل الاختيار اليدوي) — للوحات بُنيت قبل الإصلاح.
- **تحقق**: `ContractColumnMatcherTests` 486/486. حي على SQL Server بموديل وهمي يقرّر من القيم وملف `Owner` بأسماء جهات و`AM` بأسماء أشخاص و`Private or Public`:
  13 من 13 عمودًا صحيحة و21 من 23 عنصرًا (الباقيان المستهدفات والاتفاقيات)؛ وبلا موديل يعود الحتمي ويُعيد خطأ المستخدم نفسه بالتحذير (18 من 23)؛ و«أعد الربط»
  يصحّح لوحة مربوطة غلط؛ Playwright 61/61 (1400، 390، الإنجليزية). **لم يُجرَّب بموديل حقيقي** — جودة الاختيار تعتمد عليه.

### صفحة البيانات في تبويب مستقل ومُدخلو البيانات بالاسم (2026-12-09) ✅

- **الطلب**: صفحة بيانات النموذج تُفتح في تبويب جديد صفحةً كاملة، ويُشارَك رابطها مع من يُدخل البيانات. قرارا المستخدم: «مستخدمون من المنظمة بالاسم»،
  و«كل الجداول» (تعديل جدول مربوط بملف يفصله عنه ويصيّره يدويًا).
- **قبلها** (طلب المستخدم): زرّا «صفحة بيانات النموذج / بيانات المصادر الحالية» أُزيلا من صفحة لوحة النموذج، ورسالة «بيانات المصادر الحالية» الفارغة
  للوحة نموذج صارت تشرح أن بياناتها في صفحة النموذج بزر يفتحها.
- **المُدخلون** `DashboardData/DashboardDataEntrantStore.cs`: `dbo.DashboardDataEntrants(HistoryId, UserId, CreatedAt, CreatedBy)` (≤100 للوحة؛ يُحذف مع
  اللوحة ومع اللوحات اليتيمة في `DashboardContractStore`، وفي `OrganizationPurge`).
- **الصلاحية** (`DashboardContractController.AccessFullAsync` → `ContractAccess(Entry, CanEdit, CanEnter, IsEntrant)`): `CanEdit` كما كان (مالك/محرّر/مسؤول —
  والمسؤول صار مقيَّدًا بمنظمة اللوحة)؛ `CanEnter` = `CanEdit` أو مُدخل مضاف ومن منظمة اللوحة (`OrganizationOfAsync`: من كيانها وإلا صاحبها). الكتابة
  (`ManualAsync`: تحويل إلى يدوي، الصفوف، الرفع) و`apply` لـ`CanEnter`؛ الربط والمقابلة والإعادة والمُدخلون لـ`CanEdit`. `GET` يعيد `canEnter/isEntrant/name/link`
  (`/data/<slug>/<id>`) و`widgets` (العنوان/الأصلي/noData/الجدول) و`entrants` (للمحرّر) و`contract` مع `?full=1` (`TemplatesController.ContractDto`). جديد:
  `GET entrants/candidates?q=` (`UserStore.SearchAsync` في منظمة اللوحة)، `POST entrants {userId}`، `DELETE entrants/{userId}`.
- **البوابات**: `/api/dashboard-contract` مستثنى من `EntityGate` (المُدخل قد يكون بلا كيان) ومن خريطة `ScreenAccess` (يفتحها أيًّا كانت شاشاته) — الصلاحية دوره على اللوحة.
- **المقابلة**: `ActiveMaps` صارت تشمل الجداول اليدوية — جدول مربوط حُوِّل يدويًا يحتفظ بقيم ملفه (`Won`) فتبقى مقابلته سارية.
- **الصفحة الكاملة**: `MapGet("/data/{org}/{id}")` في Program.cs يخدم التطبيق؛ `boot` → `bootDataPage(org, hid)`: بلا جلسة شاشة الدخول بمنظمة الرابط و`state.afterLogin`
  (الدخول يعيده للرابط)؛ وإلا `DD.full = true`، نافذة `dash-data-modal` تُنقل إلى `<body>` (هي داخل `#app-shell` المخفي في هذا الوضع) بصنف `jeem-scope`، و
  `body.is-datapage` (ذيل jeem.css: تملأ الشاشة بلا زر إغلاق؛ Escape لا يغلقها). دوال صفحة النموذج لا تعتمد على `state.dashboard` في هذا الوضع:
  `ddTplWidgetsOf(T)` (من رد الخادم)، و`ddTplTakeApply` يحدّث `T.st.widgets`. الكتابة تجدول حسابًا صامتًا بعد 2.5 ث (`ddTplScheduleApply`) و`sendBeacon` عند المغادرة.
- **الواجهة**: «↗ افتح في تبويب جديد» (`#dd-newtab`) في رأس صفحة لوحة النموذج؛ قسم «🔗 شارك صفحة البيانات لإدخال البيانات» (`ddTplShareHtml/ddTplBindShare`:
  الرابط ونسخه، بحث بالاسم وإضافة، القائمة وإزالة) للمحرّر؛ للمُدخل لافتة `.dd-tpl-entrant` وزر «✍️ عدّل البيانات يدويًا / اكتب البيانات بنفسك» (`#dd-tpl-tomanual`)
  بتأكيد الفصل، والمصدر معطَّل له.
- **تحقق حي** (SQL Server + موديل وهمي): API 24/24 (المُدخل 404 قبل إضافته، يرى ويكتب ولا يربط ولا يدير، `history` 403، التحويل يُبقي 300 صف ويحسب العناصر، `UpdatedBy`
  باسمه، الإزالة تعيد 404)؛ Playwright 68/68 (1400، 390، الإنجليزية: الزر والرابط، الصفحة الكاملة، الإضافة بالبحث، دخول المُدخل من الرابط والعودة إليه، الفصل والكتابة
  والحساب التلقائي، بلا تمرير أفقي ولا أخطاء JS)؛ وصفحة النموذج السابقة 61/61؛ الوحدة 489/489. **لم يُجرَّب** مع مستخدمين حقيقيين ولا إشعار للمُدخل.

### أكثر من مصدر لجدول واحد، والسؤال وقت رفع Excel (2026-12-14) ✅

- **طلب المستخدم**: «المصدر عامله مكان واحد مع إنه ممكن يكون من أكتر من مكان»، و«خليه يسأل وقت الرفع» بدل قائمة «إضافة/استبدال».
- **التخزين**: عمود `DashboardContractTables.ExtraSourcesJson` (بـ`COL_LENGTH`): المصادر بعد الأول، كل منها `ContractTableSource{table, name, mapping, rows}`.
  الأول يبقى في `SourceTable/SourceName/MappingJson` (لا ترحيل). `Sources()` بالترتيب (صفوف الأول = الإجمالي ناقص الإضافية)، `HasColumn(col)` = للعمود
  مقابل في أي مصدر (أو يدوي) — يستخدمه `PendingReason` والفلاتر ومقابلة القيم، و`SourceNames` للعرض («طلبات 2025، طلبات 2026»).
- **الملء** (`SaveAndFillAsync(..., extras)`): `INSERT … SELECT` من كل مصدر بربط أعمدته تحت بعضها في جدول `dct_` نفسه. `extras` null = تبقى كما هي
  (تغيير المصدر الأول وإعادة الملء لا تمسحها)، وفكّ الربط يمسح الكل، والجدول المكرر يُتجاهل. `FollowSourceAsync`: تحديث أي ملف من المصادر يعيد ربط
  ذلك المصدر وحده (`RemapAsync` صارت تأخذ ربطه) ويعيد الملء من الكل.
- **API**: `POST tables/{key}/sources {sourceTable, mapping?}` (ربط مقترح إن غاب؛ ≤10 مصادر؛ المكرر 400)، `PUT tables/{key}/sources/{i} {mapping}`،
  `DELETE tables/{key}/sources/{i}` (حذف الأول يرفع التالي). `GET` و`PUT tables/{key}` يعيدان `allSources`.
- **الواجهة**: رقائق المصادر بعدد صفوف كل ملف و✕ للإزالة (بتأكيد) و«＋ أضف مصدرًا آخر…» في شريط المصدر؛ في «ربط الأعمدة» تبويب لكل ملف (`T.mapSrc`)
  وقوائم المقابل لذلك الملف؛ بطاقة الحالة «المصادر: n ملفات». **الرفع**: قائمة `#dd-tpl-upmode` أُزيلت؛ `ddTplUpload` يسأل بنافذة `ddChoice` (dialog
  أصلي) «أضف صفوف الملف / استبدل كل الصفوف» حين في الجدول صفوف، والجدول الفارغ يُضاف إليه بلا سؤال.
- تحقق حي (SQL Server): ملفان (عربي وإنجليزي الرؤوس) → 100 صف و«إجمالي المبيعات» = مجموع الملفين (508,481)، تعديل ربط المصدر الأول، رفض المكرر، إعادة الملء
  تبقي الاثنين، حذف الأول يرفع الثاني؛ تحديث الملف الثاني بنسخة أعيدت تسمية عمودها (Amount→Total) و60 صفًا → أُعيد ربطه وحده (110 صف). Playwright (1400، 390،
  الإنجليزية): الرقائق، تبويب ربط كل ملف، الرفع الأول بلا سؤال والثاني يسأل، Escape يلغي، «استبدل» يستبدل، بلا تمرير أفقي ولا أخطاء JS. `ContractMultiSourceTests` 529/529.

- **ربط الملف الإضافي بقراءة القيم** (2026-12-14، طلب المستخدم): «＋ أضف مصدرًا آخر» بلا ربط صريح →
  `ContractColumnMatcher.SuggestExtraAsync`: الموديل يرى قيم الملف الجديد ومعها قسم «# المرجع» (كل عمود عقد ← العمود المربوط في الملفات
  السابقة وعيّنة قيمه)، و`ParseExtra` بلا حد أدنى للأعمدة (الملف معروف). بلا موديل أو عند فشله: الأسماء ثم `DashboardData/ContractValueMatch.cs`
  (حتمي، مختبَر): النص بنسبة القيم المشتركة أو تشابه الشكل المميِّز (`Shape`: «ORD-1» و«ORD-1001» واحد، والأسماء العربية وحدها لا تُعدّ)، والرقم
  والتاريخ بتداخل المدى (الأرقام لوغاريتميًا)، حد 0.35، والقيم المعتمدة في العقد مرجع إضافي. حي على SQL Server بلا موديل: الملف الإنجليزي ربط
  أعمدته السبعة كلها (كان يفوّت «رقم الطلب» و«القطاع»). `ContractValueMatchTests` 532/532. **بموديل حقيقي لم يُجرَّب.**

### «طريقة الحساب» بوصف المعادلة، وتعديل/Excel لجدول مربوط بملف (2026-12-16) ✅

- **طريقة الحساب** (بلاغ المستخدم: نافذة ⓘ كانت تقول «محسوب بجملة النموذج نفسها بلا موديل»): `Templates/ContractFormula.cs` محلّل حتمي صغير لـT-SQL
  العقود يصف الجملة بالعربية: «القيمة = (مجموع «الميزانية الفعلية» − مجموع «الميزانية المخططة») ÷ مجموع «الميزانية المخططة» × 100»، و«لكل «القسم»: …»،
  والشروط («على السجلات التي «الحالة» = «مكتملة» فقط»)، و«يعرض أعلى n»، والربط بين جداول الصفحة. يفهم التجميع وSUM/COUNT بشرط CASE، الحساب، NULLIF/ISNULL،
  دوال التاريخ (YEAR/MONTH/DATEPART/DATEDIFF/DATEADD/FORMAT/EOMONTH/DATEFROMPARTS) وغلاف مقابلة القيم والأسماء المؤهَّلة؛ وما لا يفهمه (جمل فرعية، دوال نافذة،
  CROSS APPLY، أسماء من جداول مشتقة) يعود إلى «يُحسب من الأعمدة: …» — لا يخترع معادلة. على 7,486 عنصرًا في كل العقود: 82٪ بمعادلة. `DashboardContractService`
  يكتبها بعد جملة المصدر (فيقسمها `sourcePopover` إلى «مصدر البيانات» و«طريقة الحساب»)، و`ContractFormula.UpgradeSources` يستبدل الجملة القديمة عند القراءة في
  `HistoryController` والرابط المشارَك (اللوحات القديمة بلا إعادة حساب). الوصف عربي فقط (الواجهة الإنجليزية تترجم جملة المصدر لا المعادلة). `ContractFormulaTests`.
- **صفحة البيانات لجدول مربوط بملف** (بلاغ المستخدم: لا تعديل مباشر ولا Excel): تنزيل «Excel بالبيانات» و«نموذج Excel فارغ» صار متاحًا دائمًا، و«رفع Excel» و«✍️ عدّل
  البيانات يدويًا» (كان للمُدخل وحده) يظهران للمحرّر أيضًا — بتأكيد أن الجدول يُفصل عن الملف (تبقى صفوفه، ولا يتحدّث منه بعد ذلك)؛ الرفع يختار الملف أولًا ثم يؤكد ثم
  يحوّل (`ddTplSetManual` تعيد نجاحها) ثم يسأل إضافة/استبدال. ملاحظة `.dd-tpl-fromfile` فوق الجدول تشرح لماذا الخلايا للقراءة وبديل تعديل الملف من «البيانات».
  تحقق Playwright (1400 و390): الأزرار والملاحظة، تنزيل xlsx، الرفع على جدول مربوط بملفين → تأكيد → سؤال الإضافة → 111 صفًا وخلايا قابلة للتعديل، بلا أخطاء JS. 540/540.

### تسريع صفحة بيانات النموذج وحالة تحميلها (2026-12-09) ✅

- **بلاغ المستخدم بصورتين**: الصفحة الكاملة تبقى على «جارٍ تحميل صفحة البيانات…» طويلًا، والنافذة تظهر بلا ملخص ولا شريط «المصدر» وتقول
  «اختر الملف المصدر من «المصدر» أعلاه».
- **السبب**: `ContractMatcher.Suggest` في `GET /api/dashboard-contract/{hid}` يقارن كل عمود عقد بكل عمود في كل ملف، ولكل زوج يعيد
  `ConceptCatalog.Normalize` و`GuessFromName` (قواعد مرادفات) — ~1.1 ثانية لجدولين و43 ملفًا هنا، وأكثر في كيان بملفات كثيرة. الآن `NameInfo`
  يحفظ التوحيد والتخمين لكل اسم مرة (ذاكرة 50 ألف اسم ثم تُفرَّغ): الطلب من ~2.6 ث إلى ~0.17 ث.
- **الواجهة**: `ddTplLoadState` كان يفشل بصمت فتبقى الصفحة بلا `T.st`؛ الآن مؤشر «جارٍ تحميل المصادر والربط…» (`.dd-tpl-stwait`) أثناء الانتظار، وعند
  الفشل صندوق `.dd-tpl-sterr` بالسبب وزر «أعد المحاولة» (`#dd-tpl-retry`)، وتبويب «ربط الأعمدة» لا يقول «اختر من المصدر أعلاه» قبل وصول الحالة.
  تحقق Playwright (1400 و390، رد مؤخَّر ثم 500 ثم إعادة): المؤشر، الشريط والملخص بعد الوصول، الخطأ بسببه، الإعادة تحمّل، بلا أخطاء ولا تمرير أفقي.

### تسريع «السجل» وتحديث العناصر (2026-12-08) ✅

- **السبب** (قياس `sys.dm_exec_query_stats`): عدّ «كم لوحة تستخدم كل ملف» في `RepositoryStore.ListAsync` (مسح `LIKE` على `WidgetsJson` لكل
  اللوحات، ~1 ث للنداء) كان يجري مع **كل** وصف للمصادر (`AnalyticsTools.DescribeSourcesAsync`) — أي لكل عنصر يُحدَّث ولكل لوحة نشطة في «السجل».
- **الإصلاح**: `ListAsync(entityId, includeUsage, ct)` — العدّ فقط لصفحة «البيانات» (`RepositoryController.Files` بـ`includeUsage: true`)، والنداء القديم
  بلا عدّ. و`DashboardAccessService.CheckEligibilityAsync(..., memo, ct)` + ذاكرة مالكين في `HistoryController.List/EnrichAsync`: سياق مصادر كل مالك ومخططه
  يُحسب مرة واحدة **داخل الطلب نفسه** (لا تأخير لأي صلاحية بين الطلبات).
- القياس على القاعدة نفسها (57 لوحة): `GET /api/history` من 17.9 ث إلى 0.17 ث، وتحديث عنصر من 2.3 ث إلى 0.2 ث، وصفحة «البيانات» 1.3 ث بعدّادها كما هو.
  رجوع: الوحدة 475/475، صفحة بيانات النموذج c3 16/16 وc4 26/26، فلاتر المدى API 10/10 وواجهة 27/27 (في 26 ثانية بدل دقيقتين ونصف)، و«السجل»/«البيانات» في
  المتصفح على 1400 و390 بلا أخطاء. **باقٍ**: صفحة «البيانات» نفسها ما زالت تمسح اللوحات كلها (ثانية تقريبًا) — يحتاج جدول استخدام مستقلًا إن كبرت القاعدة.

## معرض نماذج اللوحات: النقر يفتح المعاينة التفاعلية مباشرة (2026-12-14) ✅

- بطلب المستخدم: النقر على بطاقة نموذج (معرض المحادثة ومعرض «التصاميم») يمر بـ`openDashGalDirect` في app.js: يرسم صفحة المعاينة مخفية ثم يفتح
  المعاينة التفاعلية بأرقام توضيحية (أي محرّك)، ويضيف بجوار «استخدم هذا النموذج» (`#gal-demo-use-btn` في كل العروض الـ21) زر «صفحة البيانات»
  (`#gal-demo-data-btn` → `openTemplateData`)، و«رجوع» يصير «كل النماذج» ويعيد إلى القائمة (مستمع التقاط على حاوية العرض). نموذج بلا معاينة تفاعلية
  يفتح صفحة المعاينة كما كان. وقائمة «عناصر اللوحة» أُزيلت من صفحة المعاينة بطلب المستخدم.

## بناء لوحة نموذج من Excel أو على أرقام توضيحية قابلة للتعديل (2026-12-14) ✅

- **صفحة بيانات النموذج من المعرض** (قبل وجود لوحة) فيها صندوق «ابنِ اللوحة بلا مصدر في بياناتك» (`ddTplGalleryBuildHtml` في app.js):
  «⬇ نموذج Excel فارغ» و«⬇ Excel ببيانات توضيحية» (`GET /api/history/template-workbook/{templateId}[?sample=true]`: ورقة لكل جدول بعناوين أعمدته وتلميح لكل
  عمود — `DashboardData/ContractExcel.cs`)، «⬆ ارفع Excel المملوء وابنِ اللوحة» (`POST /api/history/excel-from-template` multipart: الأوراق تُطابَق باسم الجدول أو
  مفتاحه، والأعمدة بالعناوين، والقيم المرفوضة تُعدّ وتُذكر في المحادثة)، و«⚡ ابنِ بأرقام توضيحية» (`POST /api/history/sample-from-template`). الزر الأخير أيضًا بجوار
  «استخدم هذا النموذج» في المعاينة التفاعلية وصفحة المعاينة (مضيف المحادثة فقط). في الحالتين اللوحة الجديدة كل جداول صفحة بياناتها «مكتوبة يدويًا»
  والعناصر بجمل النموذج (strict)، فتُعدَّل الأرقام بعد ذلك من «🗄️ البيانات». النماذج التفاعلية: التنزيل فقط (بياناتها من ملفات الكيان).
- **المولّد** `Templates/TemplateSampleData.cs` (حتمي ببذرة من معرّف النموذج): القيم المعتمدة بأوزان متناقصة، والقيم التي تقارنها جمل العناصر بالعمود
  (`ContractValues.Terms`)، والمفتاح المفرد فريد في جدوله ومشترك بالاسم مع الجداول الأخرى (الروابط تعمل)، والمفتاح المركّب: يومي (آخر 60 يومًا، 240 صفًا) أو
  شهري (48)، والنصوص الحرّة «القسم أ/ب…» مشتركة بالاسم، والأرقام بنطاق يناسب اسم العمود، والتواريخ في آخر سنة (الانتهاء بعد البدء، الميلاد 22–60 سنة).
  **ليست أرقام المعاينة التفاعلية نفسها** (تلك مولَّدة لكل عنصر على حدة لا من صفوف). قياس حي على SQL Server: الـ343 نموذجًا العادية تُبنى كلها، 6,679 عنصرًا
  منها 6 فارغة و68 رسمًا بنقطة واحدة (فئات بنطاقات أرقام خاصة مثل درجة الائتمان).
- **أرقام المعاينة = أرقام اللوحة المبنية** (2026-12-14، بطلب المستخدم): `Templates/TemplateSamplePreviewService.cs` (singleton) يولّد
  `TemplateSampleData.Generate(contract)` باليوم نفسه، ويحمّلها في جداول مؤقتة `[#s_<key>]` على اتصال واحد، وينفّذ عليها جمل عناصر العقد
  (`DashboardContractService.Bind`) — النتيجة مخزّنة لكل (نموذج، يوم) والفشل لا يُخزَّن. `GET /api/templates/{id}/sample-preview` يعيد لكل عنصر
  صفوف ناتجه (بلا SQL) وقيم الفلاتر النصية. في app.js `openDashGalDemo` يجلبها أولًا (طبقة انتظار بشعار جيم) و`galApplySample` تستبدل عناصر
  مدخل المكتبة بالعنوان بعناصر بقيم صريحة بحسب نوع العقد (kpi بـ`fmt` كما في اللوحة، bar/line/pie/funnel/scatter/table…)، والفلاتر بقيم البيانات،
  ونموذج بلا عقد يبقى على المعاينة القديمة. `dash-render.js` صار يقبل `vals` لكل سلسلة في الأعمدة المتعددة، و`pts` للمبعثر، و`none/noneMsg` لعنصر بلا صفوف.
  **علّة أُصلحت بالمناسبة**: العنوان المكرر في صفحتين بجملتين مختلفتين («أوامر البيع» مؤشرًا وجدولًا) كان يأخذ الجملة الأولى في البناء؛ الآن
  `DashboardContractService.MatchWidget` يقابل الظهور رقم n بالظهور رقم n (والمعاينة كذلك). تحقق على SQL Server: الـ343 نموذجًا العادية، 6,679 عنصرًا،
  **صفر اختلاف** بين صفوف المعاينة وصفوف اللوحة المبنية؛ متوسط الحساب 0.26 ث للنموذج؛ Playwright (1400، 390، الإنجليزية) بلا أخطاء ولا تمرير أفقي.
- **اللوحة المبنية تُفتح داخل «التصاميم»** (2026-12-14، بلاغ المستخدم): «ابنِ بأرقام توضيحية» ورفع Excel و«ابدأ بلا بيانات» كانت تفتح شاشة
  المحادثة المخفية من القائمة. الآن `openBuiltDashboard(id)` في app.js يفتحها في «لوحات المتابعة» داخل «التصاميم» (`ffOpenTrack` ثم `showScreen('freeform')`)،
  والمحادثة احتياط فقط لمن لا يملك شاشة التصاميم. تحقق Playwright (1400 و390): الشاشة النشطة «التصاميم» واللوحة بـ13 عنصرًا داخلها، وصفحة البيانات تُفتح فوقها في «ابدأ بلا بيانات».
- **علّة أُصلحت**: كيان بلا ملفات مرفوعة ليس له مخطط بيانات فكان «ابدأ بلا بيانات» يفشل؛ `DashboardContractStore` يُنشئ المخطط قبل جداول الصفحة.
- **القائمة الجانبية** (بطلب المستخدم): «العروض التقديمية» و«محادثة Claude» مخفيتان (مجموعة «المنظمة» بصنف `nav-hidden`؛ الشاشتان باقيتان)،
  وبند الكيانات (`data-screen="projects"`) انتقل إلى «الإدارة» (فلا يراه إلا المسؤول).

- **ومعرض «التصاميم» بكل أنواعه** (2026-12-15، طلب المستخدم): النقر على بطاقة نموذج (مستند/شرائح/تصميم/لوحة/حركة) يمر بـ`openFfGalDirect`
  فيفتح العرض الكامل للنموذج مباشرة (`openFfGalDemo(t, true)`: الصفحة الجاهزة أو صفحة `JEEM_FF_DEMO`) وفيه لغة النموذج و«استخدم هذا النموذج»
  و«تفاصيل النموذج» (صفحة الأقسام وحذف المرفوع)، و«كل النماذج» يعيد للقائمة؛ النموذج بلا عرض يفتح صفحة التفاصيل كما كان. تحقق Playwright
  (1400، 390، الإنجليزية) على الأنواع الستة بلا أخطاء ولا تمرير أفقي.

## كل نماذج اللوحات لها عرض توضيحي وصفحة بيانات (2026-12-14) ✅

- **العروض التوضيحية للنماذج الثمانية الأولى** (`sales-exec`، `finance`، `hr`، `marketing`، `ops`، `cx`، `pmo`، `procurement`): مدخلات مكتوبة يدويًا
  في آخر `dash-library.js` بعناوين عناصر النموذج وترتيبها وأرقام توضيحية. محرّك المعرض (`dash-render.js`) صار يقبل `vals` قيمًا فعلية
  لرسوم الخط والدائري والقمع، والدائري يدمج ما زاد عن 4 فئات في «أخرى» (كان اللون الخامس غير معرَّف).
- **موفّرو البيانات الحقيقية للنماذج التفاعلية الخمسة الأولى** (`Interactive/ProcurementSuiteDataProviders.cs`، بدل `StubInteractiveDataProvider`
  في Program.cs) فصارت لها لوحة حقيقية وصفحة بيانات (عقودها مشتقة من حقل `Contract` كالباقي): `procurement-marketplace` و`client-supplier-network`
  من جدول طلبات واحد (`MarketBuilder`)، `procurement-workflow` من سجل أحداث المراحل (+ جدول مراحل اختياري؛ الترتيب والتدفقات والمدة المستهدفة
  ومرحلة التوريد `deliveryStage` مشتقة)، `procurement-network` من الطلبات (+ التعثرات اختياريًا)، `policy-network` من جدولي عقد وعلاقات (النوع
  والعلاقة بالمفتاح أو بالاسم العربي). الأيام نسبةً إلى أول شهر في نافذة آخر 12 شهرًا حتى أحدث تاريخ (`ProcurementTime`). التشكيل في دوال `Shape`
  منفصلة عن الاستعلام ومختبَرة (`ProcurementSuiteProviderTests`).
- **الواجهة**: ملفا العرض التوضيحي للشبكتين صارا دالتي بناء (`JEEM_CS_NET_BUILD(M)`، `JEEM_PROC_NET_BUILD(D)`) تُستخدمان للمعاينة وللبيانات الحقيقية
  (`interactiveNetworkG` في app.js؛ «الأنظمة واللوائح» تأخذ محاورها وسنواتها من البيانات). المحركات لم تعد تفترض 9 أشهر ولا المرحلة S8. وأُزيلت
  نسب التغيّر المكتوبة ثابتة («+12.6%»…) وقيمة الالتزام الاحتياطية «81%» من مؤشرات المحركات الخمسة، ورسوم الشبكتين صارت من قيم العقد الظاهرة
  بدل أرقام مولَّدة. أنماط مكوّنات المعرض صارت تسري أيضًا على `.jr-host` (حاوية هذه اللوحات الحقيقية) — أي قاعدة جديدة للعرض التوضيحي تُكتب
  `:is(#gal-view-demo, #ffgal-view-demo, .jr-host)`.
- **لم يُجرَّب**: المطابقة بالذكاء الاصطناعي على ملفات حقيقية لهذه النماذج الخمسة على SQL Server (التشكيل مختبَر بالوحدة والرسم في المتصفح بناتجه).

## نموذج «تحليلات إدارة المشاريع» (2026-12-09) ✅

- بطلب المستخدم (صور لوحة Power BI «Project Management Analytics»): `Templates/BuiltinDashboardsProjectAnalytics.cs` (`pl-project-management-analytics`،
  **لا يُعاد تسميته**، تصنيف projects، 3 صفحات و32 عنصرًا بعناوين البطاقات الأصلية بالعربية) يُلحق بالكتالوج بعد «لوحة أداء المتجر». المؤشرات تتكرر
  بين الصفحات بالعنوان نفسه والجملة نفسها (العناوين فريدة داخل كل صفحة)، و`radial-gauge` لدرجة كفاءة مديري المشاريع (`kpi` في العقد).
- **صفحة البيانات** `Templates/Contracts/pl-project-management-analytics.json`: جدول واحد «مهام المشاريع» (`tasks`، 17 عمودًا: القسم، المشروع، المهمة،
  حالة المهمة/الأولوية/حالة المشروع/مستوى المخاطر بقيم معتمدة، الدولة، مستوى خبرة الموظف، تواريخ البدء والانتهاء الفعلية والانتهاء المخطط، الساعات
  والميزانية المخططة والفعلية) و5 فلاتر. مولَّد بسكربت في scratchpad (`pm_gen.py`) ومرّ على `tc/validate.py`. التعريفات معلنة في الموجز: كفاءة الوقت =
  المخططة ÷ الفعلية، درجة كفاءة المهام = المكتملة ÷ الكل، ودرجة مديري المشاريع متوسط التسليم في الموعد وكفاءة الوقت (مقصورة على 100) وكفاءة المهام.
- المعاينة في آخر `dash-library.js` بأرقام وأسماء توضيحية (لا أرقام الصور). `home.html`: الكتالوج 245.
- **علّة أُصلحت**: `HistoryController.TemplateWidgets` كان يأخذ صفحة العنصر بأول عنوان مطابق في النموذج فتنتقل المؤشرات المكررة في الصفحة الثالثة إلى الأولى؛
  الآن بالموضع (العقد بترتيب النموذج نفسه).
- تحقق: `ProjectAnalyticsTemplateTests` 490/490؛ حي على SQL Server بموديل وهمي وملف 200 مهمة بقيم إنجليزية: 17/17 عمودًا، 32/32 عنصرًا، القيم الأربع
  مقابَلة، الأرقام مطابقة للملف (الميزانية الفعلية، التسليم في الموعد، المشاريع حسب الحالة)، والصفحات الثلاث بعناصرها 13/10/9؛ Playwright (1400، 390،
  الإنجليزية): المعاينة التوضيحية واللوحة المبنية والجدول بـ15 صفًا بلا أخطاء JS ولا تمرير أفقي. **لم يُجرَّب بموديل حقيقي ولا على ملف عميل.**

## تصميم صفحة بيانات النموذج بأقسام (2026-12-09) ✅

- بطلب المستخدم (الصفحة كانت كتلًا متراصة بوزن واحد): `ddRenderTemplate` في app.js صار: (1) **ملخص حالة** `.dd-stats` بأربع بطاقات (المصدر
  بصفوفه ووقت الملء، الأعمدة المربوطة n من m بشريط تقدّم، مقابلة القيم، عناصر اللوحة المحسوبة n من m) بأيقونة+نص لكل حالة؛ (2) المشاركة واللافتات
  (النقل، الاقتراح `sugHtml`)؛ (3) **بطاقة الجدول** `.dd-card` (الاسم والوصف، شريط المصدر، الحساب)؛ (4) **تبويبات** `.dd-views` (`role=tablist`،
  الأسهم بحسب الاتجاه وHome/End، `T.view`): «البيانات» (الجدول بعنوان واحد لكل عمود: الاسم، النوع، والمقابل للقراءة فقط)، «ربط الأعمدة» (بطاقة
  `.dd-mapc` لكل عمود بملاحظته وقائمة `.dd-tpl-colpick`؛ لا يظهر للجدول اليدوي)، «مقابلة القيم» (`ddTplValuesHtml` صار قسمًا لا `<details>`)،
  و«تعريف الأعمدة». الأقسام غير النشطة `hidden` في DOM. الافتراضي «البيانات» إن وُجد مصدر أو كتابة يدوية وإلا «ربط الأعمدة». الأنماط في ذيل jeem.css.
- تحقق: Playwright للصفحة الكاملة (1400، 390، الإنجليزية، الداكن) بلا أخطاء JS ولا تمرير أفقي؛ واختبارات الواجهة السابقة بعد فتح تبويب «مقابلة القيم»
  في أحدها: 61/61، 68/68، 28/28، 55/55.

- **صفحة البيانات صارت جدولين (2026-12-09، بطلب المستخدم: ملف من المالية وملف من إدارة المشاريع)**: «مهام المشاريع» (`tasks`، 15 عمودًا) و«تكاليف
  المهام» (`costs`: رقم المهمة، الميزانية المخططة، الميزانية الفعلية). عناصر الميزانية (13) جداولها الأساسية `tasks` بـ`LEFT JOIN {costs} c ON c.[رقم المهمة] =
  t.[رقم المهمة]` فتسري عليها فلاتر الدولة والقسم… (مُتحقَّق: فلتر «مصر» يطابق مجموع Excel). كل جدول في صفحة البيانات يُربط بملف واحد، فقبل هذا لم يكن
  ممكنًا البناء من ملفين. ملفا تجربة (228 مهمة في 12 مشروعًا، رؤوس عربية مختلفة عن أسماء العقد) في scratchpad `pmx/`؛ حي بموديل وهمي: ملف المهام وحده
  ← 19 عنصرًا و13 تنتظر «تكاليف المهام»، والملفان ← 32/32 بأرقام مطابقة.

### تتبّع تحديث الملف في صفحة بيانات النموذج (2026-12-09) ✅

- **سؤال المستخدم**: ماذا يحدث للوحة نموذج حين يُحدَّث ملفها المصدر بنسخة بأعمدة زائدة وأسماء مختلفة؟ كان: لا شيء — جداول `dct_` لا تُعاد
  تلقائيًا، و«أعد الملء» يدويًا بربط على عمود تغيّر اسمه يفشل بخطأ SQL (الخطاف `RepositoryStore.DataUpdated` كان لنسخ «بيانات اللوحة» `dd_` فقط).
- **الآن** `DashboardContractService.FollowSourceAsync(file)` يُنادى من الخطاف نفسه (Program.cs، بعد `PushFromSourceAsync`) بعد **كل** استبدال
  لبيانات ملف (رفع نسخة، مزامنة رابط أو نظام خارجي، سجلات تصميم): كل جدول عقد غير يدوي مربوط بالملف يُعاد ملؤه ثم مقابلة قيمه ثم حساب عناصر
  لوحته — دائمًا وبلا خيار، لأن الجدول المربوط بملف لا يحمل تعديلات يدوية. `RemapAsync`: الربط الذي ما زال عموده موجودًا يبقى؛ المربوط الذي
  اختفى عموده والفارغ يُقترح من جديد (`SuggestMappingAsync`: الموديل بعيّنة القيم ثم الأسماء) **فقط** إن اختفى عمود أو تغيّرت أعمدة الملف
  (`SchemaChangedAt` ≥ آخر ملء) — التحديث العادي بلا نداء موديل؛ ما لم يُوجد له مقابل يصير فارغًا وعناصره «تنتظر» بسببها. الأعمدة الزائدة في الملف
  تُهمل ما لم يُربط بها عمود عقد ناقص. الملف الذي خرج من مصادر صاحب اللوحة أو فشل ملؤه يُبقي البيانات السابقة بسببه.
- التقرير (`ContractFollowReport`: الجدول، الصفوف، المُعاد ربطه، الضائع، المحسوب، المنتظر) في الذاكرة دقيقتين، ويعيده
  `GET /api/dashboard-data-links/{fileId}/last` في `templates` بجوار `push`؛ الواجهة `ddFollowText` تضيفه للتنبيه بعد التحديث/المزامنة (عربي وإنجليزي).
- **علّة أُصلحت بالمناسبة**: التنبيه العائم `.toast` كان يُلحق بـ`<body>` خارج `.jeem-scope` فرموز ألوانه غير معرَّفة ويظهر نصًا بلا خلفية؛ صار
  `toast jeem-scope` (app.js وanalyst.js) ويلتف داخل الشاشة (`max-width`).
- **تحقق حي** (SQL Server + موديل وهمي يقرّر بالقيم): ملفا مهام ومالية ← لوحة «تحليلات إدارة المشاريع» 32/32؛ تحديث المالية بنسخة v2 (13 عمودًا: «رمز المهمة»،
  «الميزانية المقرّة»، «التكلفة الفعلية» + 10 أعمدة زائدة، أرقام مختلفة) ← الأعمدة الثلاثة أُعيد ربطها، 228 صفًا، 32/32 عنصرًا، و«الميزانية الفعلية» = مجموع
  التكلفة الفعلية في v2 (17,221,384)؛ تحديث ثانٍ بالأعمدة نفسها بلا أي نداء موديل؛ التنبيه بالعربية والإنجليزية على 1400 و390 بلا أخطاء JS. 491/491.
  **لم يُجرَّب بموديل حقيقي** — إعادة ربط عمود تغيّر اسمه تعتمد عليه (الربط الحتمي وحده ربط عمودي الميزانية ولم يربط «رمز المهمة» بـ«رقم المهمة»).

## تسريع تطبيق الفلاتر: طلب واحد بدل طلب لكل عنصر (2026-12-09) ✅

- **البلاغ**: الفلتر في لوحة المتابعة بطيء. السبب: كل عنصر كان طلبًا مستقلًا (32 طلبًا للوحة «تحليلات إدارة المشاريع»)، وكل طلب يعيد وصف
  المصادر وقراءة المخطط (`DescribeSourcesAsync` + `GetSchemaAsync`) — وفي اللوحة النشطة والرابط الحيّ يعيد فحص أهلية المالك أيضًا.
- **الخادم**: `POST /api/widgets/sql-filter/batch` و`POST /api/widgets/kpi-delta/batch` (`{sources, filters, items[{table, sql}]}`، ≤80)
  للوحة غير المفعّلة؛ و`POST /api/history/{id}/widgets/refresh-batch` و`POST /api/share/{id}/widgets/refresh-batch|kpi-delta-batch`
  (`{items[{index, filters}]}`، بالفهرس فقط كالمسارات الفردية) عبر `Widgets/IndexedWidgetRefresher.cs`: الشروط والأهلية تُفحص مرة، ثم
  `PrepareScopeAsync` مرة، والعناصر بتوازٍ 4 (`ExecuteSqlFilterAsync(..., scope)`/`ComputeKpiDeltaAsync(..., scope)`). لكل عنصر `{data}` أو `{error}`؛
  409 بالسبب للوحة فقد مالكها صلاحيته. المسارات الفردية القديمة باقية.
- **الواجهة** (`applyFilters`/`loadKpiDeltas` في app.js): العناصر تُجمع بمجموعة الفلاتر (أو بالفهرس) في طلب واحد لكل 80 عنصرًا؛ ما يفشل طلبه كله يمر
  من المسار الفردي القديم (مع المحاولة الثانية).
- **القياس** (SQL Server محلي، 32 عنصرًا، فلتر «الدولة»): غير المفعّلة 1.35 ← 0.44 ث، النشطة 4.1 ← 1.2 ث، الرابط الحيّ 2.2 ← 0.34 ث؛ نتائج الدفعة
  مطابقة حرفيًا للمسار الفردي في الـ32 عنصرًا. رجوع: c3 (16/16، 28/28)، فلاتر المدى (10/10، 27/27)، 491/491.
- **صفحة «البيانات» أُصلحت بعده**: `GET /api/repository/files` كان يعدّ استخدام كل ملف بـ`LIKE` داخل SQL على نص كل اللوحات لكل ملف (51 ملفًا × 60 لوحة، 5MB،
  بمقارنة الترتيب العربي = 7.3 ث). الآن `RepositoryStore.ListAsync(includeUsage)` يقرأ نص لوحات الكيان (ومعها القديمة بلا كيان) مرة واحدة بلا تخزين كامل
  (`CommandFlags.None`) ويبحث عن اسم الجدول المجرد في الذاكرة (`OrdinalIgnoreCase`): 0.05–0.1 ث، والعدّ وآخر استخدام مطابقان للقديم في الملفات الـ51.

## شريط أدوات «التصاميم» المضغوط (2026-12-10) ✅

- بطلب المستخدم (صورة الشريط بسطرين من الأزرار المعطّلة): رأس مساحة العمل في «التصاميم» (`#ff-pane .cc-pane-head`) **لا يظهر في معرض البداية**
  (`ff-start-mode` يضعه `ffShowStart` ويزيله `ffRender`/`ffTrackMount`؛ يبقى فقط إن كان زر «إظهار المحادثة» ظاهرًا)، ويظهر لتصميم أو لوحة متابعة
  مفتوحة **أيقونات فقط**: `ffCompactBtn` يفصل الرمز الأول (`.ff-ti`) عن الاسم (`.ff-tl`، مخفي) ويضع الاسم في `aria-label`/`title`، ويعيد التقسيم بمراقب
  كلما غيّر الكود نص الزر؛ الأزرار المهمة تبقى بأسمائها (`FF_TOOL_KEEP`: تعديل، نشر، الشارة «تغيّرت البيانات»، استعادة) وكذلك أي زر بلا رمز.
  أضيفت رموز لأزرار كانت نصًا فقط (↺ استعادة، ↗ فتح، ⬇ تنزيل، ⎙ PDF).
- زر «إخفاء الأدوات/الأدوات» (`#ff-tools-toggle`، `aria-expanded`) يطوي الأزرار ويُحفظ في localStorage `ffToolsHidden` (`ffSetToolsHidden`).
- على ≤760px الأزرار صف واحد يُمرَّر أفقيًا داخله، والقوائم المنسدلة داخله `position: fixed` بعرض الشاشة (وإلا قصّها التمرير).
- ارتفاع الرأس: 83px على 1400 (كان سطرين بأسماء)، 101px على الجوال. تحقق Playwright (1400 عربي/إنجليزي، 390، 700): البداية بلا شريط، الإخفاء والحفظ
  بعد إعادة التحميل، قائمتا «تحديث البيانات» و«تحويل إلى» داخل الشاشة وقابلتان للنقر، لوحات المتابعة، بلا تمرير أفقي. أخطاء localStorage في الكونسول
  من صفحات التصاميم نفسها داخل الإطار المعزول (قائمة قبل التعديل).

## مساحة عمل «التصاميم»: المحادثة زر عائم والأدوات عمود جانبي (2026-12-10) ✅

- **قرار المستخدم** («تغيير جذري»): لا عمود محادثة ثابت. `#ff-rail` صار لوحة عائمة (`.ff-chat-panel`، `role=dialog`) تُفتح من زر
  «اطلب من جيم» (`#ff-chat-toggle.ff-chat-fab`، شكل زر مساعد جيم في صفحة النشر: شعار + اسم، أسفل مساحة العمل بجوار عمود الأدوات)، وفيها رأس
  المحادثة («جديد» و✕ `#ff-chat-hide`) والرسائل وصندوق الكتابة كما هي. `ffSetChatHidden(hidden)` = إغلاق/فتح (صنف `ff-chat-hidden`،
  `aria-expanded`)، مغلقة افتراضيًا والاختيار في localStorage `ffChatOpen`؛ تُفتح تلقائيًا عند اختيار نموذج (`ffSetTemplate`) وعند أي طلب للموديل
  (`ffAsk`)؛ Escape داخلها يغلقها ويعيد التركيز للزر؛ رسالة من جيم واللوحة مغلقة تضع نقطة على الزر (`ffChatNotify` من `ffPushMsg`). الجوال: ورقة سفلية
  82vh والزر مخفي وهي مفتوحة (لا يغطي زر الإرسال).
- **عمود الأدوات** `#ff-toolrail` (nav) في أقصى طرف مساحة العمل (يسار في العربية، يمين في الإنجليزية — `#ff-pane` شبكة: الرأس صف كامل، ثم
  `#ff-body` والعمود): كل أزرار `.dk-actions` (التصميم ولوحات المتابعة `.ff-track-actions`) أيقونات 44×40 فوق بعضها، وزر الطي/الفتح
  `#ff-tools-toggle` أعلاه (`ffSetToolsHidden`، localStorage `ffToolsHidden`). الاسم والوصف في تلميح عائم واحد `#ff-tip` عند التمرير/التركيز بلوحة
  المفاتيح (العمود يقص ما يخرج منه)؛ `ffCompactBtn` ينقل `title` إلى `data-ff-hint`/`aria-description`، ونشر بأيقونة 🚀 (`FF_TOOL_ICON`) وبلون الهوية.
  القوائم المنسدلة داخل العمود تُثبَّت `fixed` بجوار زرها بمراقب صنف `hidden`. **الإصدار والاستعادة وتنبيه «تغيّرت البيانات»** انتقلت إلى الرأس
  بجوار العنوان (`.dk-actions.ff-headtools`). الرأس والعمود لا يظهران في معرض البداية (`ff-start-mode`). على ≤760px العمود صف أفقي يُمرَّر تحت الرأس.
- تحقق Playwright (1400 عربي/إنجليزي، 390، والداكن): الزر واللوحة وEscape والتركيز، العمود في الطرف الصحيح بكل لغة، التلميح مترجم، قائمة «تحديث البيانات»
  قابلة للنقر بجوار العمود، الطي والفتح، نقطة الرسالة، لوحات المتابعة، بلا تمرير أفقي وبلا أخطاء JS (عدا أخطاء localStorage من صفحات التصاميم داخل الإطار
  المعزول، قائمة قبل التعديل). القسم السابق «شريط أدوات التصاميم المضغوط» استُبدل بهذا.

## ملفات يرفعها الزوار في صفحات تصميم حر: `jeem.files` (2026-12-10) ✅

- **البلاغ**: صفحة «اجمع فيها الملفات من الفريق» كانت تحفظ اسم الملف فقط (محتواه يضيع)، وتقرأ `jeem.store.get` كأنها متزامنة فتظهر القائمة فارغة
  بعد إعادة التحميل ويمسح أول حفظ تالٍ ما سبق. نظام الموديل صار يذكر أن كل دوال `jeem` غير متزامنة (`await`) وألا يحفظ قبل التحميل الأول.
- **التخزين** `Freeform/FreeformFileStore.cs`: `dbo.FreeformFiles` (البايتات VARBINARY + الاسم والنوع والحجم و`FieldsJson` اختياري + الرافع/المعرّف المجهول)،
  بمعرّف التصميم كسجلات `jeem.records`. الحدود: 25MB للملف، 2000 ملف و2GB للتصميم، 20 مجموعة؛ الامتدادات التنفيذية مرفوضة (`ValidateName`)
  والاسم بلا مسار (`CleanName`). يُحذف مع التصميم وفي `OrganizationPurge`.
- **الصلاحيات** نفسها للسجلات (`FreeformRecordAccess`، و`Owns(v, userId, anonId)` الجديدة): الرفع بسياسة التصميم (أعضاء المنظمة افتراضيًا أو عام)، العضو
  يرى كل الملفات والزائر ما رفعه، الحذف للرافع أو مدير التصميم. حدود: 20/10 دقائق للزائر، 100 للمسجَّل، 1000/ساعة للتصميم.
- **API** (`FreeformFilesService`): داخل المنصة `/api/freeform/{id}/files[/{collection}[/{fileId}]]`، وفي الرابط المنشور `/api/presentations/{id}/files/…`
  و`by/{org}/{slug}/files/…` (`[AllowAnonymous]`): GET قائمة، POST multipart (`file` + `fields` JSON)، GET `{fileId}` تنزيل (مرفق دائمًا، وHTML/SVG/JS/XML
  بنوع ثنائي)، DELETE. الأخطاء تحمل `code`: sign_in_required/forbidden/too_large/bad_type/bad_file/rate_limited/limit/not_found.
- **الجسر**: `jeem.files(name)` في `jeem-page.js` → `upload(file, fields)`، `list({mine})`، `download(id)`، `get(id)` → Blob، `remove(id)`، `watch(fn)`.
  الملف يُرسل Blob بـ postMessage؛ الرفع والتنزيل ينفّذهما الأب (`presentation.html` `files()`، المحرر `ffFilesCall` في app.js) لأن الإطار المعزول لا ينزّل؛
  النافذة المستقلة تنادي واجهة التصميم مباشرة (`filesVia`)؛ وخارج المنصة في الذاكرة فقط. مهلة رسائل الملفات 5 دقائق.
- تحقق حي (SQL Server + Chrome): الرفع بأسماء عربية وحقول، التنزيل مطابق بايتًا بايتًا، exe والحجم الزائد مرفوضان، الزائر في سياسة الأعضاء 401 ولا يرى
  ملفات الأعضاء، ومن داخل الصفحة المنشورة الحقيقية رفع/قائمة/قراءة/تنزيل/حذف بلا أخطاء. `FreeformFilesTests` 500/500. **بناء صفحة بموديل حقيقي يستخدم
  `jeem.files` لم يُجرَّب.**

## رأس مساحة «التصاميم» مخفي، والإصدارات في عمود الأدوات، والمصغّرات على الجانب (2026-12-10) ✅

- **بطلب المستخدم** («الجزء ده كله ملوش فايده»): رأس مساحة العمل (`#ff-pane > .cc-pane-head`: العنوان والوصف والإصدار) **لا يُعرض** (CSS `display:none`)
  ويبقى في DOM لأن الكود يكتب فيه (`#ff-title`/`#ff-meta`). الإصدارات صارت قائمة منسدلة في عمود الأدوات: زر «🕘 الإصدارات» (`#ff-versions-btn`) يفتح
  `#ff-version-panel` وفيها `#ff-version` و«↺ استعادة هذا الإصدار» (`#ff-restore`، يظهر لإصدار قديم فقط)؛ Escape يغلقها ويعيد التركيز. تنبيه «تغيّرت البيانات»
  (`#ff-stale`) صار زرًا في العمود. **ثمن واعٍ**: إعادة تسمية التصميم/اللوحة من `#ff-title` لم تعد ظاهرة.
- **شريط المصغّرات على الجانب** (`jeem-slides.js`، طلب المستخدم): عرض الإطار ≥700px → عمود رأسي 156px (`#jeem-strip.side`) على جهة بداية الصفحة (يمين
  في العربية) يُعلن عرضه في `--jeem-strip-w` (و`--jeem-strip-h` = 0)، و`body{padding-inline-start:var(--jeem-strip-w)}` بـborder-box يزيح الصفحة فلا تُغطّى
  الشريحة، ثم يُطلق `resize` لتعيد القوالب حساب مقياسها. زر الإخفاء لسان سهم على حافة العمود بخصائص فيزيائية بحسب `dir` (`writing-mode` الرأسي يقلب
  الخصائص المنطقية — لا تستخدمه). أضيق من 700px يبقى شريطًا سفليًا كما كان. يسري على المعاينة والرابط المنشور والنافذة؛ التصوير والمصغّرات الصامتة
  وتطبيق الجوال تصفّر المتغيّرين (`--jeem-strip-w:0px!important` في `PageRenderService.QuietCss` و`FF_THUMB_QUIET` و`m/app.js`، عامل الخدمة `jeem-m-v6`).
- تحقق Playwright: المعاينة (1400 عربي/إنجليزي، 390) بلا رأس والإصدارات والاستعادة وEscape؛ والشريط على كل نماذج الشرائح (عربي/إنجليزي × 1200/390): جانبي/سفلي
  بحسب العرض، بلا تداخل مع الشريحة، بلا أخطاء JS.

## الدفعة الرابعة من نماذج الشرائح الجاهزة (2026-12-11) ✅

- دُمج فرع `templates/batch-1` مرة رابعة: 16 نموذج شرائح جديدًا (Q077–Q086: sl-strategic-overview، sl-stratum-business، sl-swot-tows،
  sl-togaf-adm، sl-tombstone-presentation، sl-universal-purpose-business، sl-vibrant-company-profile، sl-vision-slide،
  sl-vision-strategy-transformation، sl-visual-corporate-profile، sl-vmost-analysis/framework/model/pyramid،
  sl-wellness-brand-product-presentation، sl-who-we-are). المحمِّل في السجل «241 loaded, 0 rejected»؛ الشرائح 242 مع «الأزرق المؤسسي».
  أعداد `home.html`: الشرائح 242، والمجموع «+490». أُصلحت هنا أوصاف صور (`alt`) عربية في `sl-visual-corporate-profile/en.html`.
- تحقق: 500/500، و64 تحميل صفحة في Playwright (16 × عربي/إنجليزي × 1280/390): صفر أخطاء JS وصور مكسورة وتمرير أفقي، عدد الشرائح = الأقسام،
  `goToSlide` معرَّفة، الاتجاه صحيح، والشريط الجانبي للمصغّرات بلا تداخل.

## أيقونات خطية لعمود أدوات «التصاميم» وزر «إضافة مؤشر أو عنصر» (2026-12-11) ✅

- بطلب المستخدم («الأزرار مش احترافية»): أزرار عمود الأدوات كانت رموزًا تعبيرية ملوّنة. الآن `FF_TOOL_SVG` في app.js (معرّف الزر ← أيقونة) يجعل
  `ffCompactBtn` يرسم `<svg class="icon"><use href="#i-…"/>` من مكتبة `icons.js` (أُضيفت: refresh، swap، phone، palette، printer، external، upload، alert،
  mail، video، undo، notes، collapse)؛ الرمز التعبيري يبقى احتياطًا لزر بلا مقابل. زر الطي `collapse`/`menu`. الألوان في ذيل jeem.css: لون واحد `--ink-2`،
  تمرير رمادي خفيف، المفعّل (`aria-pressed`/القائمة المفتوحة) أزرق فاتح، و«نشر» أزرق ممتلئ. **زر جديد في العمود يُضاف إلى `FF_TOOL_SVG`.**
- زر الإضافة في وضع التحرير (`#btn-add-widget` و`#ff-tk-add`) صار «إضافة مؤشر أو عنصر» بصنف `.add-widget-strong` (إطار وخلفية بلون الهوية، غامق)،
  ونافذة «إضافة عناصر» تفتح على **مكتبة المؤشرات** مباشرة (`AW.cat = 'kpi'`، والعناصر الخام إن لم تُحمَّل المكتبة).
- تحقق Playwright (1400 عربي/إنجليزي، 390، الداكن): 18 زرًّا كلها أيقونات خطية بلا رمز تعبيري، التلميح، الزر بإطار الهوية، النافذة على المكتبة بـ60 بطاقة، بلا تمرير أفقي.
- **«العودة إلى التصاميم» بدل إخفاء الأدوات و«جديد»** (طلب المستخدم: الإخفاء لا يوفّر مساحة، و«جديد» في رأس المحادثة بلا فائدة): `#ff-new-btn` مخفي
  (`hidden`، يبقى في DOM لأن الكود ينقر عليه برمجيًّا لبدء تصميم جديد)، و`#ff-tools-toggle` أعلى عمود الأدوات صار «العودة إلى التصاميم» (أيقونة `grid`)
  ينقره فيعود إلى معرض البداية؛ `ffSetToolsHidden` ومفتاح `ffToolsHidden` أُزيلا (قواعد `.ff-tools-hidden` في CSS باقية بلا استخدام).
- **تصنيفات عمود الأدوات** (طلب المستخدم: «الأدوات كتير»): `ffBuildToolCats` في app.js ينقل الأزرار كما هي (بمعرّفاتها ومستمعاتها) إلى
  خمسة تصنيفات `FF_TOOL_CATS` (العرض والمعاينة، التصميم، البيانات، الملف والإصدارات، المشاركة والإرسال)؛ زر التصنيف `.ff-cat-btn` يفتح لوحة
  عائمة `.ff-cat-panel` (fixed، نحو داخل مساحة العمل، وتحت الزر على الجوال) بالأدوات بأسمائها. «تعديل» و«نشر» وتنبيه «تغيّرت البيانات» تبقى ظاهرة.
  التصنيف يختفي حين تُخفى كل أدواته، وعليه نقطة حين تكون إحدى أدواته مفعّلة (`aria-pressed`). الأداة العادية تغلق اللوحة، وزر القائمة المنسدلة
  (تحديث البيانات، الإصدارات، تحويل إلى) يفتح قائمته بجوار اللوحة. الإغلاق بالنقر خارجها أو داخل المعاينة أو Escape؛ الأسهم وHome/End بين الأدوات.
  **أداة جديدة في العمود تُضاف إلى تصنيف في `FF_TOOL_CATS`** (وإلا بقيت ظاهرة مباشرة). تحقق Playwright (1400 عربي/إنجليزي/داكن، 390) 48/48.
- **سكرول شريط المصغّرات الجانبي كان يرجع** (بلاغ المستخدم): `mark()` في jeem-slides.js كان يعيد توسيط المصغّرة النشطة مع كل تغيّر صنف في الصفحة
  (حركات القوالب) وكل تمرير. الآن يمرّر الشريط فقط عند تغيّر الشريحة فعلًا، ولا خلال 1.5 ثانية من تمرير المستخدم للشريط بنفسه (wheel/touch/keys).
  والعدّاد `dir="ltr"` («8 / 13» لا «13 / 8»). تحقق: يعود مع النسخة القديمة ويختفي مع الجديدة، و`side.js` على كل نماذج الشرائح بلا مشاكل.

## مؤشرات من مكتبة Databox بعد المقارنة، وشكل مقترح لكل مؤشر (2026-12-11) ✅

- **الطلب**: ملف المستخدم «Databox_Metrics_Library.xlsx» (3,068 مقياسًا من 67 أداة) يُضاف بعد مقارنته بالمكتبة، **وما يشبه الموجود لا يُضاف**.
- **المقارنة**: «X حسب Y» = المقياس X نفسه، والمقياس نفسه من أدوات مختلفة واحد ← 1,258 مقياسًا مختلفًا؛ قورن كل منها بالمكتبة (3,848) بالاسم
  الإنجليزي والعربي (ثمانية وكلاء بالتوازي ثم مراجعة يدوية للتكرار بين المجموعات): **225 أُضيفت**، 844 لها شبيه عندنا، 154 مكررة داخل الملف،
  35 ليست مؤشرات. التقرير في scratchpad الجلسة `dbx/مقارنة-Databox-بالمكتبة.xlsx` (لا يُرفع). المكتبة صارت 4,073 (و`home.html` «+4,000»).
- **الإضافة** في آخر `kpi-library-extra.js` (كتلة `L.__databox`، مجموعة فرعية «من مكتبة مقاييس Databox»؛ لا تغيير في فهارس الموجود): اسم عربي،
  إنجليزي بتعريف/معادلة، نوع القياس، جدول ومسودة استعلام بحسب الشكل.
- **الشكل المقترح** = عنصر سابع اختياري في صف المكتبة: `kpi|line|bar|pie` (غيابه = رقم). نافذة «إضافة عناصر» تعرض المعاينة بالشكل (`peek`) وترسله
  `type` للبناء (`KPI_SHAPES` في app.js)؛ `WidgetColumnsController.Batch` يقبل line/bar/pie لمؤشر المكتبة ولا يمرّر مسودة الرقم الواحد إلا لشكل kpi،
  ويضيف للموجز «اعرضه اتجاهًا/مقسّمًا…». تحقق Playwright (1400/390/الإنجليزية): 4,073 صفًا، البحث، معاينة الخط، والدفعة بنوعي line وkpi. **البناء الحي
  بموديل لمؤشر بشكل غير الرقم لم يُجرَّب.**

## صفحات الكيان في القائمة: أربع فقط (2026-12-11)

- بطلب المستخدم تحت الكيان في القائمة الجانبية: «التصاميم»، «التصاميم المنشورة»، «المصادر»، «البيانات» فقط. `NAV_HIDDEN_SCREENS` في app.js
  (`chat`، `published`، `analyst`، `decks`) يضع `nav-hidden` على بنودها (إخفاء من القائمة فقط؛ **الشاشات نفسها باقية** — «لوحات المتابعة» داخل
  «التصاميم» تستضيف `#dash-pane` من شاشة المحادثة، والروابط الداخلية تعمل). الدخول يبدأ من «التصاميم» بلا الجولة التعريفية (خطواتها على
  الشاشات المخفية). لإعادة بند: احذفه من `NAV_HIDDEN_SCREENS`. تحقق Playwright (1400/390/الإنجليزية).
- **علّة أُصلحت**: بعد الدخول كانت شاشة المحادثة (النشطة افتراضيًا في index.html لأجل روابط المشاركة) تظهر ثواني حتى تنتهي
  `loadSources/loadFiles/loadTemplateCatalog` ثم تُبدَّل. الآن `startApp` يخفيها فورًا ويحسم شاشة البداية بعد `loadCurrentEntityNav` مباشرة وقبل تلك التحميلات.

## ملاءمة شرائح التحويل داخل إطار القالب (2026-12-11) ✅

- **البلاغ** (صورة المستخدم: لوحة الفرص محوّلة إلى شرائح على قالب ثقة، وشريحة «توزيع قيمة العروض» مقصوصة من أسفلها وأرقام «0»
  متراكبة): الشريحة في القالب إطار ثابت النسبة `overflow:hidden`، والكروت التي يضعها الموديل بارتفاعات بكسل ثابتة أطول منه.
- **`jeem-blocks.js` `fitSlides`** (يعمل في كل مكان يُحقن فيه راسم البلوكات: المعاينة، النافذة، النشر، التصوير/تصدير PowerPoint وPDF):
  لكل شريحة ظاهرة فيها بلوك بيانات تُؤخذ الحاوية التي تضم البلوكات (أعلى سلف تحت أقرب حاوية قاصّة، أو أول عنصر HTML داخل
  foreignObject)، ويُقاس أسفل محتواها (العناصر المرئية؛ تُتجاهل الزخارف المطلقة بلا نص وداخل الرسوم)، وإن تجاوز الحد تُصغَّر من أعلاها
  (`scale` ≥0.2 مع أي تحويل قائم) بوسم `#jeem-fit-css` وسمة مؤقتة `data-jeem-fit` — **لا تُحفظ** (عدّة التعديل تحذفهما). يُعاد عند `jeem:slide`
  وتغيّر المقاس وتغيّر الأصناف وبعد كل رسم. البلوك الحر (يضعه المستخدم) لا يُصغَّر.
- **لون نص الرسوم**: كان يرث لون نص الصفحة (قالب ثقة: فاتح لمسرحه الداكن) فيختفي على الشريحة البيضاء؛ `applyTheme` يتحقق من التباين مع أول خلفية
  غير شفافة (<3 ← حبر داكن/فاتح) ويضبط `--surface` بها.
- **`jeem-viz.js`** الأعمدة الرأسية: القيمة فوق العمود فقط إن اتسع لها، والصفر لا يُكتب مع أكثر من 6 أعمدة؛ وآخر تسمية محور لا تُرسم فوق ما قبلها.
- **الموديل**: رسالة التحويل إلى نموذج صفحة شرائح/حركة (`TemplatePageConvertMessage`) تطلب رسمين على الأكثر في الشريحة وارتفاعات نسبية وتقسيم الكثير على شرائح.
- تحقق Playwright بقالب ثقة + شريحة بكرتين (1400 و390): المحتوى داخل الإطار بعد الملاءمة، النصوص مقروءة، لا أصفار متراكبة، الشرائح الأخرى بلا تصغير؛ 500/500.
  **لم يُجرَّب على صفحة المستخدم نفسها ولا تحويل حي بموديل** — الشرائح المحوَّلة سابقًا تستفيد عند الفتح بلا إعادة تحويل.

## تحويل لوحة متابعة إلى شرائح — المرحلة 1 ✅ صلاحية نماذج الشرائح للوحات (2026-12-11)

- **السؤال** (المستخدم): هل كل نماذج الشرائح تصلح لتحويل لوحة إليها؟ لا — كثير منها مخطط ثابت واحد (قمع، SWOT، خارطة طريق) بلا مكان
  لرسوم أو مؤشرات. الخطة: (1) ✅ تصنيف شرائح كل نموذج وتصفية معرض التحويل؛ (2) تركيب حتمي للشرائح من عناصر اللوحة على أدوار الشرائح؛
  (3) الموديل للعناوين والملاحظات فقط؛ (4) فحوص بعد التحويل.
- **التصنيف مرة واحدة** `tools/slide-roles/classify.js` (Node + Playwright، خادم ثابت خاص، 4 عمّال؛ `node tools/slide-roles/classify.js [جزء-من-المفتاح]`
  يدمج في الملف القائم، وبلا وسيط يعيد كتابته): يرسم كل شريحة 1280×760 بتقليل الحركة ويصنّفها cover/agenda/divider/kpi/chart/table/image/text/closing
  مع عدد الرسوم (canvas، `data-jeem-chartable`، SVG بأشكال وأرقام أو صنف رسم، مساحة ≥2٪) والمؤشرات (رقم كبير بوحدة/كسر/فاصل أو ≥3 أرقام، لا سنوات)
  والجداول (≥3 صفوف). الناتج `wwwroot/templates/freeform/slide-roles.json` بمستوى لكل نموذج: `good` (رسمان فأكثر مع مؤشر أو جدول أو 3 رسوم)، `partial`
  (أي شريحة بيانات)، `none`. **بعد كل دفعة نماذج جديدة يُعاد تشغيله** وإلا فشل اختبار الحراسة `FreeformSlideRolesTests`.
- **الخادم**: `Freeform/FreeformSlideRoles.cs` يحمّل الملف عند الإقلاع (Program.cs، سطر في السجل)، و`FreeformTemplate.DashFit` (`dashFit` في JSON) لنماذج
  الشرائح ذات الصفحة.
- **الواجهة** (app.js، `ffGalFitMode` = تحويل من لوحة متابعة إلى شرائح): شريط `#ffgal-fitbar` بالأعداد وزر إظهار/إخفاء غير المناسبة، الترتيب مناسب ← جزئي
  ← غير مصنَّف ← غير مناسب (مخفي افتراضيًا)، شارة بالمستوى وسببه على كل بطاقة، وصندوق تفصيل في المعاينة (شرائح الرسوم/المؤشرات/الجداول)، و«استخدم»
  معطّل لغير المناسب بسببه. خارج وضع التحويل لا تغيير.
- **المرحلة 2 ✅ — التركيب الحتمي بلا موديل** (`wwwroot/js/jeem-compose.js`، `Controllers/FreeformController.Compose.cs`): «⇄ تحويل إلى ← شرائح» من لوحة
  متابعة على نموذج صفحة مستواه `good`/`partial` لا يمر بالموديل (`ffTrackConvert` ← `ffTrackCompose`؛ غير المصنَّف والبنيوي على المسار القديم):
  1. `POST /api/freeform/from-dashboard/prepare {dashboard, sources}`: استعلام كل عنصر يُنفَّذ بصلاحيات المستخدم (`DashboardSpecsAsync`) والنتائج تُحفظ في الذاكرة 30 دقيقة
     بـ`prepId` (للمستخدم وحده)، والرد وصف البلوكات فقط بلا SQL: `FreeformDashboardBlocks.Describe` ← `Spec{kind: kpi|chart|table, type, title, ref|cfg}`
     (`Markup` صار مبنيًا عليه بالسلوك نفسه).
  2. `JEEM_COMPOSE.compose({html, items, title, subtitle, lang})` في المتصفح: صفحة النموذج في إطار مخفي من الأصل نفسه (`allow-same-origin`، 1280×760،
     بلا انتقالات)، `goToSlide` لكل شريحة و`inspect` يقيس: الرسوم (canvas، `data-jeem-chartable`، SVG بأرقام أو صنف رسم، و**عناقيد أشكال SVG بحجم الشريحة**
     كـ«ربط ببياناتك»)، الأرقام الكبيرة (لا رقم داخل جملة بخط مماثل، ورقم قصير بخط ضخم)، الجداول، العنوان (الفقرة كلها لا قطعة منها)، بطاقة كل رسمة
     وتسميتها وشرحها، بلاطة كل رقم وتسميته (أو أقرب نص فوقه/تحته لصناديق PowerPoint المستقلة)، والنصوص فوق الرسوم. ثم تُبنى الشرائح من **نسخ شرائح
     النموذج نفسه**: الغلاف بعنوان اللوحة والتاريخ، شرائح مؤشرات (موزّعة بالتساوي) بـ`data-jeem-value` مكان أرقامها، شرائح رسوم ببلوكات `data-jeem-chart`
     مكان رسوم القالب بمواضعها ومقاساتها وألوانها (foreignObject لرسوم PowerPoint، و`data-jeem-hide` للعناقيد)، الجدول على شريحة جدول إن وُجدت،
     وشريحة الختام؛ بلا شريحة رسوم/مؤشرات تُستخدم «شريحة عامة» من تصميمه (محتواها مخفي، عنوان وشبكة بلوكات تحته). **لا تلفيق**: الأماكن الزائدة
     تُخفى، وكل رقم آخر من أرقام القالب على شرائح البيانات يُفرَّغ. حد 40 شريحة.
  3. `POST /api/freeform/from-dashboard/compose {prepId, html, title, templateKey, …}`: يحقن نتائج التجهيز (`FreeformDataBlock.Inject`؛ مفاتيح الصفحة
     لا تُقبل إلا منها)، يتحقق بـ`FreeformBlockValidator`، ينشئ التصميم بنوع شرائح ومفتاح النموذج، ويسجّل الاستعلامات المستخدمة فيعمل «🔄 تحديث البيانات»
     بلا موديل والرابط المنشور الحيّ.
  - **ما تنشئه سكربتات القالب عند التحميل لا يُحفظ**: علامة `jc-mark` قبل أول سكربت في جسم الصفحة تسجّل العناصر الثابتة، وكل عنصر أنشأه سكربت يُحذف عند
    التسلسل (السكربت يعيد إنشاءه عند التحميل — ولو بقي رسم فوقه ثانية أو تعطّل ومعه التنقّل؛ ظهر في `sl-business-strategy-planning`)، والرسمة التي ينشئها
    سكربت داخل حاوية ثابتة تُعامل الحاوية رسمةً. صفحة فيها محتوى حقيقي بعد أول سكربت تُستثنى من الآلية. الشرائح غير المستخدمة تُركن مخفية في
    `[data-jeem-parked]` بلا صنف `slide` (سكربتات القالب ترسم فيها بالمعرّف). النسخ تُفهرس قبل أي تعديل (إدراج بلوك يزيح ترتيب الإخوة).
  - **`jeem-blocks.js`**: الخلفية تحت البلوك بالموضع (`elementsFromPoint`) لا بالأسلاف، ولون السلسلة الذي لا يكاد يُرى عليها يُفتَّح/يُغمَّق (تباين 1.8)،
    والبلوك المرسوم في شريحة مخفية يُعاد رسمه مرة حين يظهر — يفيد «ربط ببياناتك» في المحرر أيضًا.
  - تحقق: التركيب على كل النماذج الـ131 (`good`/`partial`) بعناصر تجريبية بلا أخطاء JS وكل العناصر موضوعة، ولقطات لعشرة نماذج (منها ثقة وPowerPoint)؛
    من طرف لطرف على SQL Server بلوحة «تحليلات إدارة المشاريع» (32 عنصرًا، 19 مؤشرًا): 20 شريحة في ~5 ثوانٍ، 24 رسمة وجدولان بأرقام حقيقية، والتحديث 32/32،
    على 1400 و390 والإنجليزية بلا أخطاء ولا تمرير أفقي. `FreeformComposeTests` 509/509. **قيود**: النصوص الوصفية تبقى نصوص النموذج («أدرج عبارتك هنا»)
    حتى المرحلة 3 (الموديل للعناوين والملاحظات)؛ رسمة قالب لم يكتشفها القياس تبقى بأرقامها؛ قيمة طويلة في صندوق رقم ضيق يُصغَّر خطها حتى النصف.
- **المرحلة 3 ✅ — العناوين والنصوص الوصفية بالموديل من بيانات اللوحة وحدها + فحص الفيض** (2026-12-13):
  - **المُركِّب** (`jeem-compose.js`، `opts.rewrite`): بعد التركيب وقبل التسلسل تُجمع **خانات النص الباقية من القالب** (`collectSlots`): كل عنصر نصّه كله سطري
    (بلا كتل داخله) وفيه حرفان على الأقل، غير مخفي، وليس مما وضعه المُركِّب من البيانات (`LOCK`: عنوان الغلاف وتاريخه، تسميات المؤشرات والرسوم، شبكة الشريحة
    العامة)، وليس داخل بلوك أو قيمة. نوع الخانة `title` (عنوان الشريحة) أو `label` (≤3 كلمات) أو `body`، وحدها الأقصى من طول نص القالب (`max`)، و`near` = عنوان
    عنصر اللوحة الأقرب إليها في الشريحة (`ITEM`: قيمة/بلوك ← عنوان العنصر) — يعالج تسميات بطاقات لم يتعرّف عليها القياس. التسمية القصيرة داخل بطاقة رسمة
    استُبدلت (شرح فئات القالب) تُخفى ولا تُرسل. ثم `rewrite({slides, slots})` ← `POST /api/freeform/from-dashboard/texts`.
  - **الخادم** (`Freeform/FreeformSlideTexts.cs`، singleton): نداء واحد بالموديل الرئيسي **بلا أدوات** (`[تحويل لوحة] <العنوان> — نصوص الشرائح` في الاستهلاك)،
    والرسالة: لغة العرض، الشرائح بأدوارها وعناصرها، أول 8 صفوف من نتيجة كل عنصر من **نتائج التجهيز المحفوظة** (لا SQL؛ ≤14K حرف)، والخانات. الرد لا يُوثق به
    (`Parse`): الخانات المعروفة فقط، بلا وسوم، مقصور على `max` عند حد كلمة (`Fit` + «…»)، و**كل رقم فيه يقابله رقم في البيانات** (`NumbersGrounded`: فارق
    6٪، اختصار آلاف/ملايين/مليارات أو نسبة؛ الأعداد ≤12 والسنة الحالية وما يجاورها مقبولة) وإلا رُفضت الخانة وبقي نص القالب؛ والنص الفارغ = إخفاء الخانة
    (اسم شركة، تواصل، حقل لا يخص اللوحة). `ComposePrep.Titles` (مفتاح النتيجة ← عنوان العنصر). 503 بلا مزوّد، 502 عند الفشل → المُركِّب يكمل بنصوص القالب وملاحظة.
  - **فحص الفيض** بعد التطبيق في إطار التركيب نفسه (`rewriteInner`): كل شريحة تُظهر مؤقتًا (`showOnly`/`restoreSlides`) وتُقاس خاناتها قبل الكتابة وبعدها؛ الفيض =
    خروج عن أقرب صندوق قاصّ، أو **اصطدام مستطيل النص (Range) بعنصر لم يكن يتقاطع معه** (`obstaclesOf`: نصوص، صور، رسوم، بلوكات، صناديق ملوّنة؛ القيم المربوطة
    تُملأ مؤقتًا بـ«88.8K» لأن إطار التركيب بلا بيانات)، أو تجاوز الصندوق نفسه (`scrollWidth/Height` فوق ما كان)، أو طول ×1.6. العلاج: تصغير الخط حتى 72٪ ثم الاختصار
    بالكلمات. الملاحظات (المرفوض/المصغَّر/المخفي) تصل لرسالة المحادثة، والرد يذكر عدد النصوص التي كتبها الموديل (`FreeformComposeRequest.Texts`).
  - تحقق (بلا SQL Server ولا موديل في هذه الجلسة): `FreeformSlideTextsTests` (الأرقام من البيانات بالتقريب والوحدات، الرفض، الإخفاء، القص عند كلمة، رسالة بلا SQL)
    513/513؛ وفي المتصفح بخادم ثابت وكاتب نصوص وهمي (`scratchpad/p3/t.js`): النصوص تُطبَّق في أماكنها، كاتب يرمي خطأ يُبقي القالب بملاحظة، الإنجليزية، ووضع نصوص
    بضعف الطول على «تحديث المشروع» وثقة: العناوين لم تعد تغطي أرقام البطاقات (صُغّرت/اختُصرت). وعلى كل النماذج الـ131 (`good`/`partial`) بلا أخطاء JS: 4,919 خانة، طُبِّق 4,135 نصًّا، وعولج فيض 314. **لم يُجرَّب بموديل حقيقي ولا من طرف لطرف على SQL Server** —
    جودة النصوص والتزام الموديل بالطول والأرقام على أول تجربة؛ الحماية الحتمية (القص، رفض الأرقام، الفيض) تعمل أيًّا كان الرد.
  - **الصناديق الفارغة بعد التركيب** (`emptyBoxes`، 2026-12-13): صندوق من القالب بإطار أو خلفية كان فيه نص ثم فرغ كله (رقم زائف فرّغه المُركِّب وتسميته
    أُخفيت — مثل مربع «8.6%» فوق الرسم الخطي في `sl-ai-business-plan`) يُخفى بعد كتابة النصوص؛ الزخارف التي لم يكن فيها نص (أشرطة تقدّم، خطوط) لا تُمس
    (`EMPTIED` يتتبع ما فرّغه `setText`). على النماذج الـ131: 41 صندوقًا في 9 نماذج (أعمدة قيم بخط جانبي، فقاعات، شارات، بطاقات مصغّرة) بلا أخطاء.

## مواصفة تسليم نماذج «لوحات المتابعة» من الصور (2026-12-13)

- المستخدم عنده ~3000 لوحة متابعة كصور (عدة صور لكل لوحة) ستُحضَّر في ثريد أخرى. العقد: `docs/dashboard-template-spec.md` — مجلد لكل لوحة
  `templates/dashboards/<db-…>/dashboard.json` (بطاقة الكتالوج + جداول صفحة البيانات + فلاتر + صفحات وعناصر بجمل T-SQL بصيغة `Templates/Contracts`
  + `sample` بأرقام توضيحية للمعاينة). **لا أرقام ولا أسماء من الصور.** مدقّق بنيوي بلا قاعدة بيانات `tools/dashboard-templates/validate.py`، ومثال
  مرجعي يمر عليه `tools/dashboard-templates/example/db-project-analytics/`.
- **المحمِّل ✅ و130 لوحة مدموجة** (الدفعتان الأوليان 36 في 2026-12-13، والثالثة 84 والرابعة 10 جديدة + إثراء 25 في 2026-12-14): المجلدات تبقى في `templates/dashboards/` بجذر المستودع — مسار تسليم الثريد
  المستقلة كما هو (قرار المستخدم: لا تغيير عليها؛ ما يلزم يُعدَّل هنا)، فالدمج من `dashboards/batch-1` بلا تعارض. الـ csproj يضمّها `Content` بـ`Link`
  إلى `Templates/Dashboards/` في ناتج البناء والنشر (`DashboardTemplatesDir`)، والـ Dockerfile ينسخها إلى `/templates/dashboards/`). `Templates/DashboardFolderTemplates.cs` يقرأها عند
  أول استخدام: يتحقق (المعرّف = اسم المجلد بصيغة `db-…`، التصنيف والأنواع، عناوين فريدة في الصفحة، ثم `TemplateDataContracts.Validate`)، والمرفوض
  يُكتب في السجل بسببه («Dashboard folder templates: n loaded, m rejected»). كل لوحة تصير بندًا في `BuiltinTemplates.Dashboards` (بعد المكتوبة في
  الكود، والمعرّف المكرر يُتجاهل) بموجز مولَّد، وعقدًا في `TemplateDataContracts` — فيعمل «استخدم هذا النموذج» عبر صفحة البيانات
  (`build-from-template`) كأي نموذج له عقد. **المعاينة التوضيحية تُحمَّل عند الطلب**: الكتالوج يعيد `preview: true`، و`GET /api/templates/{id}/preview`
  يحوّل `sample` إلى بند بصيغة `dash-library.js` (`PreviewEntry`/`PreviewWidget`: kpi، bars/hbars، grouped/stacked، line/area، donut، funnel، ring،
  scatter، table؛ فلاتر نصية من القيم المعتمدة أو عيّنات العناصر؛ بلا SQL)، و`openDashGalDemo` يجلبه مرة ويضيفه إلى `JEEM_DASH_LIBRARY`.
  اختبارات `DashboardFolderTemplateTests` 517/517؛ Playwright للمعاينة الـ14 (1400، 390، الإنجليزية) بلا أخطاء ولا تمرير أفقي. الكتالوج 375 (حُدِّث
  في `home.html`)؛ والمعاينات الـ120 مفحوصة بالطريقة نفسها. **لم يُجرَّب**: الإقلاع الحقيقي على SQL Server والبناء من نموذج مجلد بملف حقيقي (الجمل نفّذتها الثريد الأخرى على SQL Server).
  باقٍ: مقارنة الدفعات القادمة بالكتالوج لإسقاط المكرر (تفعلها الثريد الأخرى في `REPORT.md`). ما خُفِّف هنا لتسليمها: مفتاح جدول من حرف واحد
  مقبول (`{0,30}`)، واختبار «كل عمود مستخدم» لا يسري على نماذج المجلدات (العمود غير المستخدم تُسقطه صفحة البيانات).
