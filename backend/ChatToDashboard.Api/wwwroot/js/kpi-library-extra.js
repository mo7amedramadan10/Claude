/* جيم — إضافات يدوية لمكتبة مؤشرات الأداء (تُحمَّل بعد kpi-library.js المولَّد آليًا).
   تُلحق صفوفها في **آخر** المصفوفة فقط: فهرس الصف هو معرّف المؤشر الثابت (إيقاف المسؤول وتعديلاته
   تُحفظ به)، فلا يُحذف صف من هنا ولا يُعاد ترتيبه — الإضافة في الآخر دائمًا.
   شكل الصف كما في الملف الأصلي: [فهرس التصنيف، فهرس المجموعة الفرعية، الاسم العربي، الاسم الإنجليزي
   (مع المعادلة ليقرأها الموديل)، فهرس نوع القياس، [جدول افتراضي، مسودة الاستعلام]]. */
(function () {
  var L = window.JEEM_KPI_LIBRARY;
  if (!L || !L.rows || L.__extra) return;
  L.__extra = true;
  var cat = L.cats.findIndex(function (c) { return c[1] === 'Project Management'; });
  if (cat < 0) return;
  var sub = L.subs.push('القيمة المكتسبة وأداء المشاريع') - 1;
  var T = 'staging_project_management';
  // أنواع القياس: 0 نسبة، 1 زمن/مدة، 2 قيمة مالية، 5 أخرى (مؤشر بلا وحدة)
  [
    ['مؤشر أداء التكلفة (CPI)', 'Cost Performance Index (CPI) = Earned Value (EV) ÷ Actual Cost (AC)', 5,
      'SELECT SUM(EarnedValue) * 1.0 / NULLIF(SUM(ActualCost), 0) AS value FROM ' + T],
    ['مؤشر أداء الجدول الزمني (SPI)', 'Schedule Performance Index (SPI) = Earned Value (EV) ÷ Planned Value (PV)', 5,
      'SELECT SUM(EarnedValue) * 1.0 / NULLIF(SUM(PlannedValue), 0) AS value FROM ' + T],
    ['التكلفة المتوقعة عند الانتهاء (EAC)', 'Estimate at Completion (EAC) = BAC ÷ CPI, where CPI = EV ÷ AC', 2,
      'SELECT SUM(BAC) * 1.0 / NULLIF(SUM(EarnedValue) * 1.0 / NULLIF(SUM(ActualCost), 0), 0) AS value FROM ' + T],
    ['الوفر أو العجز المتوقع عند الانتهاء (VAC)', 'Variance at Completion (VAC) = BAC − EAC, where EAC = BAC ÷ (EV ÷ AC)', 2,
      'SELECT SUM(BAC) - SUM(BAC) * 1.0 / NULLIF(SUM(EarnedValue) * 1.0 / NULLIF(SUM(ActualCost), 0), 0) AS value FROM ' + T],
    ['مؤشر الأداء المطلوب للإكمال (TCPI)', 'To-Complete Performance Index (TCPI) = (BAC − EV) ÷ (BAC − AC)', 5,
      'SELECT (SUM(BAC) - SUM(EarnedValue)) * 1.0 / NULLIF(SUM(BAC) - SUM(ActualCost), 0) AS value FROM ' + T],
    ['القيمة المالية المتوقعة للمخاطر (EMV)', 'Expected Monetary Value (EMV) = Σ (Risk Likelihood × Impact Amount)', 2,
      'SELECT SUM(Likelihood * Impact) AS value FROM ' + T],
    ['تأخر المعالم عن خط الأساس', 'Milestone Variance = Actual Date − Baseline Date (average days late)', 1,
      'SELECT AVG(DATEDIFF(day, BaselineDate, ActualDate) * 1.0) AS value FROM ' + T],
    ['نسبة استغلال الموارد', 'Resource Utilization = Actual Hours ÷ Available Hours', 0,
      'SELECT SUM(ActualHours) * 100.0 / NULLIF(SUM(AvailableHours), 0) AS value FROM ' + T],
    ['نسبة المنفعة إلى التكلفة (BCR)', 'Benefit-Cost Ratio (BCR) = Expected Benefits ÷ Total Cost', 5,
      'SELECT SUM(ExpectedBenefits) * 1.0 / NULLIF(SUM(TotalCost), 0) AS value FROM ' + T],
  ].forEach(function (k) { L.rows.push([cat, sub, k[0], k[1], k[2], [T, k[3]]]); });
})();
