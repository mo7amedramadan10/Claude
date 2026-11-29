# -*- coding: utf-8 -*-
# نموذج «فئات مؤشرات الأداء»: خمس شرائح بالتخطيط نفسه: أربع لوحات ملوّنة (استراتيجية، تشغيلية، وظيفية، قيادية) بأجنحة مائلة نحو
# دائرة مركزية؛ الشريحة الأولى تعرض الكل ملوّنًا، وكل شريحة بعدها تُبرز فئة واحدة وتُبقي الباقي رماديًا (الصنف on).
KEY = 'sl-kpi-categories'
TITLE = {'ar': 'فئات مؤشرات الأداء', 'en': 'KPI Categories'}
COMMENT = 'نموذج «فئات مؤشرات الأداء»: أربع لوحات HTML بزاوية خارجية مدوّرة، وأجنحة وحلقة شفافة في SVG واحد (يُعكس للعربية)، ودائرة مركزية بتدرّج وظل؛ الصنف on على اللوحة يلوّنها وعلى الجناح يلوّنه، وما ليس on رمادي.'
VARS = ('--ink: #252525; --accent: #0072C5; --bg: #FFFFFF; --q1: #0072C5; --q1d: #035591; --q2: #FFA800; --q2d: #BF7F03; '
        '--q3: #6D3483; --q3d: #4E2760; --q4: #AAAAAA; --q4d: #7F7F7F; --off: #F2F2F2; --offd: #D9D9D9; --offt: #7F7F7F;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

STYLE = """  .ttl { position: absolute; top: 40px; inset-inline-start: 64px; margin: 0; font-size: 40px; font-weight: 400; line-height: 56px; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .ttl { font-weight: 500; }
  /* الأجنحة والحلقة: SVG بإحداثيات الإطار، يُعكس للعربية لأن اللوحات تنعكس */
  .diag { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .diag { transform: scaleX(-1); }
  .diag .f { fill: var(--offd); } .diag .ring { fill: #fff; opacity: .7; }
  .diag .f1.on { fill: var(--q1d); } .diag .f2.on { fill: var(--q2d); } .diag .f3.on { fill: var(--q3d); } .diag .f4.on { fill: var(--q4d); }
  .diag.all .ring { opacity: .1; }
  /* اللوحات: الزاوية الخارجية مدوّرة */
  .pn { position: absolute; width: 396px; height: 228px; background: var(--off); color: var(--offt); }
  .pn.p1 { top: 156px; inset-inline-start: 64px; border-start-start-radius: 46px; }
  .pn.p2 { top: 156px; inset-inline-start: 820px; border-start-end-radius: 46px; }
  .pn.p3 { top: 414px; inset-inline-start: 64px; border-end-start-radius: 46px; }
  .pn.p4 { top: 414px; inset-inline-start: 820px; border-end-end-radius: 46px; }
  .pn.on { color: #fff; } .pn.p1.on { background: var(--q1); } .pn.p2.on { background: var(--q2); } .pn.p3.on { background: var(--q3); } .pn.p4.on { background: var(--q4); }
  .pn .ic { position: absolute; top: 26px; inset-inline-start: 42px; width: 62px; height: 62px; color: inherit; }
  .pn:not(.on) .ic { color: #8C8C8C; }
  .pn.p3 .ic, .pn.p4 .ic { top: 20px; }
  .pn .ic svg { width: 100%; height: 100%; }
  .pn h2 { position: absolute; top: 95px; inset-inline-start: 41px; margin: 0; font-size: 22px; font-weight: 700; line-height: 30px; }
  .pn p { position: absolute; top: 127px; inset-inline-start: 41px; width: 330px; margin: 0; font-size: 17px; line-height: 23px; }
  .pn.p3 h2, .pn.p4 h2 { top: 94px; } .pn.p3 p, .pn.p4 p { top: 126px; }
  html[lang="ar"] .pn p { font-size: 18px; line-height: 25px; }
  /* الدائرة المركزية */
  .hub { position: absolute; top: 272px; inset-inline-start: 512px; width: 257px; height: 257px; border-radius: 50%; background: linear-gradient(165deg, #DCDCDC 0%, #F1F1F1 45%, #FBFBFB 100%); box-shadow: 0 16px 16px -4px rgb(0 0 0 / .22); display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; color: #262626; }
  .hub b { font-size: 46px; font-weight: 700; line-height: 54px; margin-top: 6px; }
  .hub span { font-size: 24px; font-weight: 700; line-height: 30px; }
  html[lang="ar"] .hub b { font-size: 44px; line-height: 56px; } html[lang="ar"] .hub span { font-size: 22px; }"""

# أيقونات خطية (تأخذ لون اللوحة)
I = {
    'bank': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" aria-hidden="true"><path d="M5 15 24 5l19 10z"/><path d="M5 15h38v3H5zM7 37h34v3H7zM4 40h40v3H4z"/><path d="M10 18v19M14 18v19M20 18v19M24 18v19M28 18v19M34 18v19M38 18v19"/><circle cx="24" cy="11.5" r="1.6"/></svg>',
    'team': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><circle cx="24" cy="21" r="4.5"/><path d="M15.5 37c0-5 3.8-8.2 8.5-8.2s8.5 3.2 8.5 8.2"/><circle cx="12" cy="14" r="4"/><path d="M3.5 29c0-4.6 3.6-7.6 8.5-7.6 2.2 0 4 .6 5.5 1.6"/><circle cx="36" cy="14" r="4"/><path d="M44.5 29c0-4.6-3.6-7.6-8.5-7.6-2.2 0-4 .6-5.5 1.6"/></svg>',
    'door': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" aria-hidden="true"><path d="M3 4 15 8v36L3 40z"/><path d="M15 8h5v8M20 32v8h-5"/><path d="M46 24H27M33 17.5 26.5 24l6.5 6.5"/></svg>',
    'bulb': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17.5 32c0-4.5-5-7.5-5-14a11.5 11.5 0 0 1 23 0c0 6.5-5 9.5-5 14z"/><path d="M18 35.5h12M19 39h10M21 42.5h6"/><path d="M24 1.5v4M7 8l3 3M41 8l-3 3M2 22h4M42 22h4M7 36l3-3M41 36l-3-3"/></svg>',
}
PANELS = [(1, 'bank', 'H1', 'P1'), (2, 'team', 'H2', 'P2'), (3, 'door', 'H3', 'P3'), (4, 'bulb', 'H4', 'P4')]


def diag(on):
    cls = 'diag all' if len(on) == 4 else 'diag'
    g = lambda n: ' on' if n in on else ''
    return ('<svg class="%s" viewBox="0 0 1280 720" aria-hidden="true">' % cls
            + '<polygon class="f f1%s" points="459,156 628,384 459,384"/>' % g(1)
            + '<polygon class="f f2%s" points="821,156 652,384 821,384"/>' % g(2)
            + '<polygon class="f f3%s" points="459,642 628,414 459,414"/>' % g(3)
            + '<polygon class="f f4%s" points="821,642 652,414 821,414"/>' % g(4)
            + '<circle class="ring" cx="640" cy="400" r="164"/>'
            + '<rect x="440" y="384" width="400" height="30" fill="#fff"/></svg>')


def slide(on):
    pn = ''.join('\n    <div class="pn p%d%s"><span class="ic">%s</span><h2>§%s§</h2><p>§%s§</p></div>' % (n, ' on' if n in on else '', I[ic], h, p)
                 for n, ic, h, p in PANELS)
    return ('\n    <h1 class="ttl">§TTL§</h1>\n    ' + diag(on) + pn
            + '\n    <div class="hub"><b>§HUB1§</b><span>§HUB2§</span></div>\n  ')


SLIDES = [slide({1, 2, 3, 4}), slide({1}), slide({2}), slide({3}), slide({4})]

BODY = {'en': 'Insert your desired text here. This is a sample text. Insert your desired text here.',
        'ar': 'أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.'}
STR = {
    'en': {'TTL': 'KPI Categories PowerPoint Template', 'HUB1': 'KPI', 'HUB2': 'CATEGORIES',
           'H1': 'Strategic', 'H2': 'Operational', 'H3': 'Functional', 'H4': 'Leading'},
    'ar': {'TTL': 'قالب فئات مؤشرات الأداء', 'HUB1': 'فئات', 'HUB2': 'مؤشرات الأداء',
           'H1': 'استراتيجية', 'H2': 'تشغيلية', 'H3': 'وظيفية', 'H4': 'قيادية'},
}
for l in STR:
    for n in range(1, 5):
        STR[l]['P%d' % n] = BODY[l]

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🎯',
    'name': 'فئات مؤشرات الأداء', 'nameEn': 'KPI Categories',
    'description': 'خمس شرائح لفئات مؤشرات الأداء الأربع: نظرة عامة ثم إبراز كل فئة على حدة',
    'descriptionEn': 'Five slides on the four KPI categories: overview, then each category highlighted',
    'sections': [
        {'title': 'الفئات الأربع', 'titleEn': 'All Four Categories'},
        {'title': 'المؤشرات الاستراتيجية', 'titleEn': 'Strategic KPIs'},
        {'title': 'المؤشرات التشغيلية', 'titleEn': 'Operational KPIs'},
        {'title': 'المؤشرات الوظيفية', 'titleEn': 'Functional KPIs'},
        {'title': 'المؤشرات القيادية', 'titleEn': 'Leading KPIs'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ الأجنحة والحلقة رسم SVG، والصنف on على اللوحة والجناح يحدد الفئة المُبرزة في كل شريحة.',
}
