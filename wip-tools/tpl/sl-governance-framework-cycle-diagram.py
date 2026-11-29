# -*- coding: utf-8 -*-
# نموذج «مخطط دورة إطار الحوكمة»: خمس شرائح بالتخطيط نفسه — الدورة كاملة ثم إبراز كل مرحلة (التقييم، التنفيذ، المراقبة، التكرار).
import math

KEY = 'sl-governance-framework-cycle-diagram'
TITLE = {'ar': 'مخطط دورة إطار الحوكمة', 'en': 'Governance Framework Cycle Diagram'}
COMMENT = 'نموذج «مخطط دورة إطار الحوكمة»: دورة من أربعة أسهم منحنية حول دائرة مركزية، وأربع دوائر أيقونات موصولة بالأسهم، ولكل مرحلة عنوان وخط ونقاط بعلامات صح. الصنف on يُبرز المرحلة بالأزرق ويُبقي الباقي رماديًا.'
VARS = '--ink: #000000; --text: #404040; --accent: #1F4E8E; --sky: #4AACE6; --check: #2E75C5; --off: #A6A6A6; --off-2: #D9D9D9; --bg: #FFFFFF;'

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .frame h1, .frame h2, .frame p, .frame ul { margin: 0; }
  .ttl { position: absolute; top: 44px; inset-inline-start: 64px; font-size: 42px; line-height: 1; font-weight: 400; color: var(--ink); white-space: nowrap; letter-spacing: -0.2px; }
  html[lang="ar"] .ttl { font-weight: 500; top: 40px; }
  /* الدورة: SVG بكامل الإطار، يُعكس في العربية فتصير الدورة عكس عقارب الساعة والمراحل في مواضعها المعكوسة */
  .cyc { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .cyc { transform: scaleX(-1); }
  .cyc .arw { fill: var(--off-2); stroke: #fff; stroke-width: 3; stroke-linejoin: miter; filter: drop-shadow(0 0 3px rgb(0 0 0 / .28)); }
  .cyc .on .arw { fill: url(#gv); }
  .cyc .ring { fill: #fff; stroke: var(--off-2); stroke-width: 2.5; }
  .cyc .disc { fill: var(--off-2); }
  .cyc .con { fill: none; stroke: var(--off-2); stroke-width: 2; }
  .cyc .on .ring { stroke: var(--sky); } .cyc .on .disc { fill: url(#gv); } .cyc .on .con { stroke: var(--sky); }
  .cyc .core { fill: #fff; stroke: #5BB4E6; stroke-width: 1; }
  .core-t { position: absolute; top: 370px; inset-inline-start: 531px; width: 220px; text-align: center; font-size: 26px; line-height: 32px; font-weight: 700; color: var(--ink); }
  html[lang="ar"] .core-t { font-size: 30px; line-height: 38px; top: 364px; font-weight: 800; }
  .ico { position: absolute; width: 50px; height: 50px; color: #fff; }
  .ico svg { display: block; width: 100%; height: 100%; }
  .ico.i1 { top: 180px; inset-inline-start: 396px; } .ico.i2 { top: 180px; inset-inline-start: 833px; }
  .ico.i3 { top: 560px; inset-inline-start: 396px; } .ico.i4 { top: 560px; inset-inline-start: 833px; }
  /* المراحل: عنوان وخط بنقطة وقائمة بعلامات صح */
  .ph h2 { position: absolute; font-size: 29px; line-height: 1; font-weight: 700; color: var(--off); white-space: nowrap; }
  .ph .ln { position: absolute; width: 286px; height: 2.5px; background: var(--off-2); }
  .ph .ln::after { content: ""; position: absolute; top: -3px; width: 8.5px; height: 8.5px; border-radius: 50%; background: inherit; }
  .ph ul { position: absolute; padding: 0; list-style: none; }
  .ph li { position: relative; padding-inline-start: 34px; margin-bottom: 12.5px; font-size: 19px; line-height: 23px; color: var(--off); }
  .ph li svg { position: absolute; top: 5px; inset-inline-start: 1px; width: 18px; height: 13px; color: var(--off-2); }
  .ph.on h2 { color: var(--accent); } .ph.on .ln { background: var(--sky); } .ph.on li { color: var(--text); } .ph.on li svg { color: var(--check); }
  html[lang="ar"] .ph li { font-size: 19px; }
  html[lang="ar"] .ph h2 { font-weight: 800; font-size: 31px; }
  .p1 h2, .p3 h2 { inset-inline-start: 64px; } .p2 h2, .p4 h2 { inset-inline-end: 64px; }
  .p1 h2, .p2 h2 { top: 136px; } .p3 h2, .p4 h2 { top: 626px; }
  .p1 .ln, .p3 .ln { inset-inline-start: 64px; } .p2 .ln, .p4 .ln { inset-inline-start: 931px; }
  .p1 .ln, .p2 .ln { top: 178px; } .p3 .ln, .p4 .ln { top: 611px; }
  .p1 .ln::after, .p3 .ln::after { inset-inline-end: -4px; } .p2 .ln::after, .p4 .ln::after { inset-inline-start: -4px; }
  .p1 ul { top: 206px; inset-inline-start: 64px; width: 192px; }
  .p2 ul { top: 207px; inset-inline-start: 950px; width: 280px; }
  .p3 ul { top: 452px; inset-inline-start: 64px; width: 280px; }
  .p4 ul { top: 452px; inset-inline-start: 950px; width: 280px; }
  html[lang="ar"] .p1 ul { width: 250px; }"""

GLOBAL_DEFS = ('<defs><linearGradient id="gv" gradientUnits="userSpaceOnUse" x1="470" y1="230" x2="810" y2="575">'
               '<stop offset="0" stop-color="#4AAEEA"/><stop offset="1" stop-color="#154A92"/></linearGradient></defs>')

CX, CY = 641, 402
R_IN, R_OUT, R_MID, H_IN, H_OUT = 144, 181, 162.5, 129, 195


def pt(r, deg):
    a = math.radians(deg)
    return '%.1f,%.1f' % (CX + r * math.cos(a), CY + r * math.sin(a))


def arrow(k):
    # سهم منحنٍ: ذيل بشق على شكل V، وجسم حلقي، ورأس مثلث أعرض من الجسم؛ الزوايا باتجاه عقارب الساعة
    t, b = 186.6 + 90 * k, 264.4 + 90 * k
    tip, notch = b + 14, t + 4.6
    return ('<path class="arw" d="M%s A%d,%d 0 0 1 %s L%s L%s L%s L%s A%d,%d 0 0 0 %s L%s Z"/>'
            % (pt(R_OUT, t), R_OUT, R_OUT, pt(R_OUT, b), pt(H_OUT, b), pt(R_MID, tip), pt(H_IN, b), pt(R_IN, b), R_IN, R_IN, pt(R_IN, t), pt(R_MID, notch)))


# كل مرحلة: السهم الذي يقودها، ودائرة الأيقونة، والموصل بينهما
STAGES = [  # (رقم المرحلة، رقم السهم، مركز الدائرة، الموصل)
    (1, 0, (421, 205), 'M481,200 H511 C528,200 535,216 546,244'),
    (2, 1, (858, 205), 'M798,200 H768 C751,200 744,216 734,244'),
    (4, 2, (858, 585), 'M798,585 H768 C752,585 747,574 741,557'),
    (3, 3, (421, 585), 'M481,585 H512 C527,585 533,574 540,557'),
]

ICONS = {
    1: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="10" cy="10" r="6.2"/><path d="M14.6 14.6 20 20"/></svg>',
    2: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M10.6 5h2.8l.4 1.9a5.4 5.4 0 0 1 1.5.9l1.8-.6 1.4 2.4-1.4 1.3a5.4 5.4 0 0 1 0 1.8l1.4 1.3-1.4 2.4-1.8-.6a5.4 5.4 0 0 1-1.5.9l-.4 1.9h-2.8l-.4-1.9a5.4 5.4 0 0 1-1.5-.9l-1.8.6-1.4-2.4 1.4-1.3a5.4 5.4 0 0 1 0-1.8L5.5 9.6l1.4-2.4 1.8.6a5.4 5.4 0 0 1 1.5-.9zM12 9.6a2.4 2.4 0 1 0 0 4.8 2.4 2.4 0 0 0 0-4.8z"/></svg>',
    3: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.15" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5.3 9.6A7.2 7.2 0 0 1 17.6 7.1"/><path d="M18.7 14.4A7.2 7.2 0 0 1 6.4 16.9"/><path d="M17.9 4.3l-.2 2.9-2.9-.4M6.1 19.7l.2-2.9 2.9.4"/></svg>',
    4: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="5" width="16" height="11" rx=".6"/><path d="M12 16v3M8.5 19.2h7" stroke-linecap="round"/></svg>',
}

CHECK = '<svg viewBox="0 0 18 13" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M1.5 6.5 6.5 11 16.5 1.5"/></svg>'
COUNTS = {1: 4, 2: 4, 3: 4, 4: 4}


def phase(n, on):
    items = ''.join('<li>%s§L%d%d§</li>' % (CHECK, n, i) for i in range(1, COUNTS[n] + 1))
    return '<div class="ph p%d%s"><h2>§H%d§</h2><span class="ln"></span><ul>%s</ul></div>' % (n, ' on' if on else '', n, items)


def slide(on):
    svg = '<svg class="cyc" viewBox="0 0 1280 720" aria-hidden="true">'
    for n, k, (x, y), con in STAGES:
        svg += ('<g class="st%s"><path class="con" d="%s"/><circle class="ring" cx="%d" cy="%d" r="60"/><circle class="disc" cx="%d" cy="%d" r="50"/>%s</g>'
                % (' on' if n in on else '', con, x, y, x, y, arrow(k)))
    svg += '<circle class="core" cx="%d" cy="%d" r="106.5"/></svg>' % (CX, CY)
    return ('\n    <h1 class="ttl">§TTL§</h1>\n    ' + svg
            + '\n    <p class="core-t">§CORE§</p>'
            + ''.join('\n    <span class="ico i%d">%s</span>' % (n, ICONS[n]) for n in (1, 2, 3, 4))
            + ''.join('\n    ' + phase(n, n in on) for n in (1, 2, 3, 4)) + '\n  ')


SLIDES = [slide({1, 2, 3, 4}), slide({1}), slide({2}), slide({4}), slide({3})]

STR = {
    'en': {'TTL': 'Governance Framework Cycle Diagram', 'CORE': 'CONTINUOUS CYCLE',
           'H1': 'Assess', 'H2': 'Implement', 'H3': 'Iterate', 'H4': 'Monitor',
           'L11': 'Evaluate current landscape', 'L12': 'Identify gaps', 'L13': 'Define ownership', 'L14': 'Set KPIs',
           'L21': 'Create guidelines', 'L22': "Set up prompt's taxonomy", 'L23': 'Enforce structured data', 'L24': 'Roll out templates',
           'L31': 'Analyze insights', 'L32': 'Refine standards', 'L33': 'Update policies', 'L34': 'Continuous improvement',
           'L41': 'Track AI questions', 'L42': 'Content audits', 'L43': 'Compliance checks', 'L44': 'Performance metrics'},
    'ar': {'TTL': 'مخطط دورة إطار الحوكمة', 'CORE': 'دورة<br>مستمرة',
           'H1': 'التقييم', 'H2': 'التنفيذ', 'H3': 'التكرار', 'H4': 'المراقبة',
           'L11': 'تقييم الوضع الراهن', 'L12': 'تحديد الفجوات', 'L13': 'تحديد المسؤوليات', 'L14': 'وضع مؤشرات الأداء الرئيسية',
           'L21': 'إعداد الإرشادات', 'L22': 'إعداد تصنيف الموجِّهات', 'L23': 'فرض البيانات المنظَّمة', 'L24': 'تعميم القوالب',
           'L31': 'تحليل الرؤى', 'L32': 'تحسين المعايير', 'L33': 'تحديث السياسات', 'L34': 'التحسين المستمر',
           'L41': 'تتبّع أسئلة الذكاء الاصطناعي', 'L42': 'تدقيق المحتوى', 'L43': 'فحوص الامتثال', 'L44': 'مقاييس الأداء'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🔄',
    'name': 'مخطط دورة إطار الحوكمة', 'nameEn': 'Governance Framework Cycle Diagram',
    'description': 'خمس شرائح لدورة حوكمة رباعية: نظرة عامة ثم إبراز التقييم والتنفيذ والمراقبة والتكرار',
    'descriptionEn': 'Five slides of a 4-stage governance cycle: overview, then Assess, Implement, Monitor and Iterate highlighted',
    'sections': [
        {'title': 'الدورة كاملة', 'titleEn': 'Full Cycle'},
        {'title': 'التقييم', 'titleEn': 'Assess'},
        {'title': 'التنفيذ', 'titleEn': 'Implement'},
        {'title': 'المراقبة', 'titleEn': 'Monitor'},
        {'title': 'التكرار', 'titleEn': 'Iterate'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ الدورة رسم SVG، والصنف on على المرحلة (.ph) ومجموعتها في الرسم (.st) يحدد ما يُبرز بالأزرق في كل شريحة.',
}
