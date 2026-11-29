# -*- coding: utf-8 -*-
# نموذج «بطاقة أداء الرؤية والاستراتيجية» (بالأهداف والمقاييس): خمس شرائح بالتخطيط نفسه: أربع بطاقات فاتحة لكل منظور (هدف ومقاييس
# رئيسية بعلامات صح) حول دائرة رباعية بحلقة بيضاء ودائرة مركزية؛ الأولى نظرة عامة، وكل شريحة بعدها تُبرز منظورًا واحدًا (الصنف on).
KEY = 'sl-vision-strategy-scorecard'
TITLE = {'ar': 'بطاقة أداء الرؤية والاستراتيجية', 'en': 'Vision Strategy Scorecard'}
COMMENT = 'نموذج «بطاقة أداء الرؤية والاستراتيجية»: بطاقات بألوان فاتحة لكل منظور، دائرة رباعية وحلقة بيضاء في SVG (تُعكس للعربية)، وعناوين المنظورات نصوص HTML مائلة على الحلقة؛ الصنف on على البطاقة والربع يلوّنهما بالكامل ويجعل نصوصهما بيضاء.'
VARS = ('--ink: #262626; --accent: #1A89B4; --bg: #FFFFFF; --body: #404040; --hub: #0C425A; '
        '--q1: #329998; --q1d: #277373; --q1l: #D2F0F0; --q1t: #2A8584; --q2: #1A89B4; --q2d: #126786; --q2l: #CBEBF8; --q2t: #1A6F99; '
        '--q3: #EF6A59; --q3d: #E02E14; --q3l: #FDE1DE; --q3t: #E0301B; --q4: #ED9333; --q4d: #C86F13; --q4l: #FBE9D5; --q4t: #C9771F;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

STYLE = """  .ttl { position: absolute; top: 40px; inset-inline-start: 63px; margin: 0; font-size: 42px; font-weight: 400; line-height: 56px; color: var(--ink); white-space: nowrap; letter-spacing: -.2px; }
  html[lang="ar"] .ttl { font-size: 40px; font-weight: 500; letter-spacing: 0; }
  /* البطاقات: لون فاتح افتراضيًا، ولون كامل مع نص أبيض عند on */
  .cd { position: absolute; width: 571px; height: 272px; border-radius: 18px; }
  .cd.c1 { top: 120px; inset-inline-start: 64px; background: var(--q1l); --c: var(--q1); --cd: var(--q1d); }
  .cd.c2 { top: 120px; inset-inline-start: 645px; background: var(--q2l); --c: var(--q2); --cd: var(--q2d); }
  .cd.c3 { top: 404px; inset-inline-start: 64px; background: var(--q3l); --c: var(--q3); --cd: var(--q3d); }
  .cd.c4 { top: 404px; inset-inline-start: 645px; background: var(--q4l); --c: var(--q4); --cd: var(--q4d); }
  .cd.on { background: var(--c); }
  .blk { position: absolute; margin: 0; color: var(--body); }
  .blk h3 { margin: 0 0 5px; font-size: 18px; font-weight: 700; line-height: 26px; color: var(--ink); }
  .blk p { margin: 0; width: 300px; font-size: 15.5px; line-height: 20px; }
  .blk ul { list-style: none; margin: 0; padding: 0; }
  .blk li { display: flex; align-items: center; gap: 12px; height: 26.4px; font-size: 15.5px; }
  .blk li i { flex: none; width: 17px; height: 17px; border-radius: 50%; background: var(--c); color: #fff; display: grid; place-items: center; margin-inline-start: 0; }
  .blk li i svg { width: 11px; height: 11px; }
  .cd.on .blk, .cd.on .blk h3 { color: #fff; } .cd.on .blk li i { background: var(--cd); }
  html[lang="ar"] .blk p { line-height: 22px; }
  /* الدائرة الرباعية والحلقة: SVG بإحداثيات الإطار، يُعكس للعربية */
  .wheel { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .wheel { transform: scaleX(-1); }
  .wheel .q1 { fill: var(--q1); } .wheel .q2 { fill: var(--q2); } .wheel .q3 { fill: var(--q3); } .wheel .q4 { fill: var(--q4); }
  .wheel .q1.on { fill: var(--q1d); } .wheel .q2.on { fill: var(--q2d); } .wheel .q3.on { fill: var(--q3d); } .wheel .q4.on { fill: var(--q4d); }
  /* عناوين المنظورات المائلة على الحلقة (تنعكس زاويتها في العربية) */
  .arc { position: absolute; width: 200px; height: 60px; margin: 0; display: grid; place-items: center; text-align: center; font-size: 19px; font-weight: 700; line-height: 22px; text-transform: uppercase; transform: rotate(var(--r)); }
  html[dir="rtl"] .arc { transform: rotate(calc(var(--r) * -1)); }
  html[lang="ar"] .arc { font-size: 20px; line-height: 25px; }
  .arc.a1 { color: var(--q1t); } .arc.a2 { color: var(--q2t); } .arc.a3 { color: var(--q3t); } .arc.a4 { color: var(--q4t); }
  .arc.on { color: #fff; }
  .ic { position: absolute; width: 50px; height: 50px; color: #fff; }
  .ic svg { width: 100%; height: 100%; }
  .hub { position: absolute; top: 304px; inset-inline-start: 545px; width: 190px; height: 190px; border-radius: 50%; background: var(--hub); display: grid; place-items: center; text-align: center; margin: 0; padding-top: 2px; color: #fff; font-size: 22px; font-weight: 700; line-height: 29px; text-transform: uppercase; }
  html[lang="ar"] .hub { font-size: 21px; line-height: 30px; }"""

I = {
    'curve': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3v39h39"/><path d="M3 7l3-4 3 4M41 39l4 3-4 3"/><path d="M10 9c3 14 12 24 30 26"/><path d="M10 36c8-2 16-10 22-26"/></svg>',
    'talk': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" aria-hidden="true"><path d="M9 3h32v15H28l-3 4-3-4H9z"/><path d="M14 8h22M14 13h17"/><circle cx="13" cy="28" r="3.6"/><circle cx="25" cy="30" r="3.6"/><circle cx="37" cy="28" r="3.6"/><path d="M5 43c0-5 3.5-8 8-8 2.4 0 4.4.9 5.8 2.3M43 43c0-5-3.5-8-8-8-2.4 0-4.4.9-5.8 2.3M17 45c0-5 3.5-8.5 8-8.5s8 3.5 8 8.5z"/></svg>',
    'gears': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" aria-hidden="true"><path d="M27.5 3h3.5l.6 2.6 1.9 1 2.5-1.1 2.3 2.4-1.1 2.4.9 2 2.6.6v3.4l-2.6.6-.9 1.9 1.1 2.5-2.3 2.3-2.5-1.1-1.9.9-.6 2.6h-3.5l-.6-2.6-1.9-.9-2.4 1.1-2.4-2.3 1.1-2.5-.9-1.9-2.6-.6v-3.4l2.6-.6.9-2-1.1-2.4 2.4-2.4 2.4 1.1 1.9-1z"/><circle cx="29.3" cy="14.8" r="4.4"/><path d="M11.5 21h3.5l.6 2.6 1.9 1 2.5-1.1 2.3 2.4-1.1 2.4.9 2 2.6.6v3.4l-2.6.6-.9 1.9 1.1 2.5-2.3 2.3-2.5-1.1-1.9.9-.6 2.6h-3.5l-.6-2.6-1.9-.9-2.4 1.1-2.4-2.3 1.1-2.5-.9-1.9-2.6-.6v-3.4l2.6-.6.9-2-1.1-2.4 2.4-2.4 2.4 1.1 1.9-1z"/><circle cx="13.3" cy="32.8" r="4.4"/></svg>',
    'bulb': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 33c0-4.5-5-7.5-5-14a11 11 0 0 1 22 0c0 6.5-5 9.5-5 14z"/><path d="M18 36.5h12M19 40h10M21 43.5h6"/><path d="M24 2v4M8 8.5l3 3M40 8.5l-3 3M3 21h4M41 21h4"/></svg>',
    'check': '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m2.5 6.2 2.4 2.3 4.6-5"/></svg>',
}


def wheel(on):
    import math
    r, g, cx, cy = 184, 5, 640, 398
    d = math.sqrt(r * r - g * g)
    q = [(1, '%g,%g V%.1f A%d,%d 0 0 0 %.1f,%g Z' % (cx - g, cy - g, cy - d, r, r, cx - d, cy - g)),
         (2, '%g,%g V%.1f A%d,%d 0 0 1 %.1f,%g Z' % (cx + g, cy - g, cy - d, r, r, cx + d, cy - g)),
         (3, '%g,%g V%.1f A%d,%d 0 0 1 %.1f,%g Z' % (cx - g, cy + g, cy + d, r, r, cx - d, cy + g)),
         (4, '%g,%g V%.1f A%d,%d 0 0 0 %.1f,%g Z' % (cx + g, cy + g, cy + d, r, r, cx + d, cy + g))]
    return ('<svg class="wheel" viewBox="0 0 1280 720" aria-hidden="true">'
            + ''.join('<path class="q%d%s" d="M%s"/>' % (n, ' on' if n == on else '', p) for n, p in q)
            + '<circle cx="640" cy="398" r="262" fill="none" stroke="#fff" stroke-width="5"/>'
            + '<rect x="635" y="130" width="10" height="540" fill="#fff"/><rect x="370" y="393" width="540" height="10" fill="#fff"/></svg>')


CHK = '<i>%s</i>' % I['check']


def goal(x, y):
    return '<div class="blk" style="top:%dpx;inset-inline-start:%dpx"><h3>§GOAL§</h3><p>§GP§</p></div>' % (y, x)


def metrics(x, y):
    return ('<div class="blk" style="top:%dpx;inset-inline-start:%dpx"><h3>§KM§</h3><ul>%s</ul></div>'
            % (y, x, ''.join('<li>%s<span>§PH§</span></li>' % CHK for _ in range(4))))


# مواضع الكتل بإحداثيات البطاقة (البداية والأعلى)
CARDS = [(1, goal(30, 23) + metrics(30, 113)), (2, goal(237, 23) + metrics(288, 113)),
         (3, metrics(30, 22) + goal(30, 175)), (4, metrics(288, 22) + goal(237, 175))]
# عناوين المنظورات: مركز النص والزاوية
ARCS = [(1, 489, 251, -45), (2, 790, 249, 45), (3, 489, 545, 45), (4, 800, 535, -45)]
ICONS = [('curve', 542, 305), ('talk', 736, 305), ('gears', 537, 488), ('bulb', 736, 488)]


def slide(on):
    o = lambda n: ' on' if n == on else ''
    return ('\n    <h1 class="ttl">§TTL§</h1>'
            + ''.join('\n    <div class="cd c%d%s">%s</div>' % (n, o(n), inner) for n, inner in CARDS)
            + '\n    ' + wheel(on)
            + ''.join('\n    <p class="arc a%d%s" style="top:%dpx;inset-inline-start:%dpx;--r:%ddeg">§A%d§</p>' % (n, o(n), y - 30, x - 100, r, n) for n, x, y, r in ARCS)
            + ''.join('\n    <span class="ic" style="top:%dpx;inset-inline-start:%dpx">%s</span>' % (y - 25, x - 25, I[ic]) for ic, x, y in ICONS)
            + '\n    <p class="hub">§HUB§</p>\n  ')


SLIDES = [slide(0), slide(1), slide(2), slide(3), slide(4)]

STR = {
    'en': {'TTL': 'Vision Strategy Scorecard PowerPoint Template', 'HUB': 'Vision<br>Strategy<br>Scorecard',
           'A1': 'Financial<br>Perspective', 'A2': 'Customer<br>Perspective', 'A3': 'Operational<br>Perspective', 'A4': 'Innovation<br>Perspective',
           'GOAL': 'Goal', 'GP': 'This is a sample text.&nbsp; Insert your desired text&nbsp; here. This is a sample text.', 'KM': 'Kay Metrics', 'PH': 'Placeholder'},
    'ar': {'TTL': 'قالب بطاقة أداء الرؤية والاستراتيجية', 'HUB': 'بطاقة أداء<br>الرؤية<br>والاستراتيجية',
           'A1': 'المنظور<br>المالي', 'A2': 'منظور<br>العملاء', 'A3': 'المنظور<br>التشغيلي', 'A4': 'منظور<br>الابتكار',
           'GOAL': 'الهدف', 'GP': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.', 'KM': 'المقاييس الرئيسية', 'PH': 'عنوان نائب'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🗺️',
    'name': 'بطاقة أداء الرؤية والاستراتيجية', 'nameEn': 'Vision Strategy Scorecard',
    'description': 'خمس شرائح لبطاقة أداء بأربعة منظورات بأهدافها ومقاييسها: نظرة عامة ثم إبراز كل منظور',
    'descriptionEn': 'Five scorecard slides with goals and key metrics for four perspectives: overview, then each highlighted',
    'sections': [
        {'title': 'المنظورات الأربعة', 'titleEn': 'All Four Perspectives'},
        {'title': 'المنظور المالي', 'titleEn': 'Financial Perspective'},
        {'title': 'منظور العملاء', 'titleEn': 'Customer Perspective'},
        {'title': 'المنظور التشغيلي', 'titleEn': 'Operational Perspective'},
        {'title': 'منظور الابتكار', 'titleEn': 'Innovation Perspective'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ الدائرة الرباعية والحلقة رسم SVG، وعناوين المنظورات والأهداف والمقاييس نصوص HTML، والصنف on يحدد المنظور المُبرز في كل شريحة.',
}
