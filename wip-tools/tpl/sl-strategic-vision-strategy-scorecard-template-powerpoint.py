# -*- coding: utf-8 -*-
# نموذج «بطاقة أداء الرؤية والاستراتيجية»: شريحة واحدة بأربع بطاقات بيضاء (المالي، العملاء، التشغيلي، الابتكار) حول دائرة
# مقسومة إلى أربعة أرباع ملوّنة بأيقونات، وفي مركزها دائرة داكنة بعنوان البطاقة.
KEY = 'sl-strategic-vision-strategy-scorecard-template-powerpoint'
TITLE = {'ar': 'بطاقة أداء الرؤية والاستراتيجية', 'en': 'Strategic Vision Strategy Scorecard'}
COMMENT = 'نموذج «بطاقة أداء الرؤية والاستراتيجية»: خلفية رمادية فاتحة، أربع بطاقات بيضاء مدوّرة، دائرة من أربعة أرباع SVG (تُعكس للعربية فيبقى كل ربع بجوار بطاقته)، أيقونات HTML فوق الأرباع، ودائرة مركزية داكنة.'
VARS = ('--ink: #262626; --accent: #1A89B4; --bg: #F2F2F2; --q1: #329998; --q2: #1A89B4; --q3: #EF6A59; --q4: #ED9333; '
        '--h1: #207172; --h2: #175C83; --h3: #C7381A; --h4: #B5701F; --hub: #0C425A; --body: #404040;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

STYLE = """  .ttl { position: absolute; top: 40px; inset-inline-start: 63px; margin: 0; font-size: 42px; font-weight: 400; line-height: 56px; color: var(--ink); white-space: nowrap; letter-spacing: -.2px; }
  html[lang="ar"] .ttl { font-size: 40px; font-weight: 500; letter-spacing: 0; }
  .cd { position: absolute; width: 571px; height: 272px; background: #fff; border-radius: 18px; }
  .cd.c1 { top: 120px; inset-inline-start: 64px; } .cd.c2 { top: 120px; inset-inline-start: 645px; }
  .cd.c3 { top: 404px; inset-inline-start: 64px; } .cd.c4 { top: 404px; inset-inline-start: 645px; }
  .cd h2 { position: absolute; top: 22px; margin: 0; font-size: 26px; font-weight: 700; line-height: 32px; text-transform: uppercase; }
  .cd p { position: absolute; top: 101px; width: 290px; margin: 0; font-size: 18px; line-height: 22.5px; color: var(--body); }
  .cd.c1 h2, .cd.c1 p, .cd.c3 h2, .cd.c3 p { inset-inline-start: 30px; text-align: start; }
  .cd.c2 h2, .cd.c2 p, .cd.c4 h2, .cd.c4 p { inset-inline-end: 28px; text-align: end; }
  .cd.c2 p, .cd.c4 p { inset-inline-end: 34px; }
  .cd.c3 h2, .cd.c4 h2 { top: 23px; } .cd.c3 p, .cd.c4 p { top: 103px; }
  .cd.c1 h2 { color: var(--h1); } .cd.c2 h2 { color: var(--h2); } .cd.c3 h2 { color: var(--h3); } .cd.c4 h2 { color: var(--h4); }
  html[lang="ar"] .cd h2 { font-size: 27px; line-height: 34px; } html[lang="ar"] .cd p { line-height: 25px; }
  /* الدائرة الرباعية: SVG بإحداثيات الإطار، يُعكس للعربية */
  .wheel { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .wheel { transform: scaleX(-1); }
  .ic { position: absolute; width: 60px; height: 60px; color: #fff; }
  .ic svg { width: 100%; height: 100%; }
  .hub { position: absolute; top: 304px; inset-inline-start: 545px; width: 190px; height: 190px; border-radius: 50%; background: var(--hub); display: grid; place-items: center; text-align: center; margin: 0; padding-top: 2px; color: #fff; font-size: 22px; font-weight: 700; line-height: 29px; text-transform: uppercase; }
  html[lang="ar"] .hub { font-size: 21px; line-height: 30px; }"""

I = {
    'curve': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3v39h39"/><path d="M3 7l3-4 3 4M41 39l4 3-4 3"/><path d="M10 9c3 14 12 24 30 26"/><path d="M10 36c8-2 16-10 22-26"/></svg>',
    'talk': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" aria-hidden="true"><path d="M9 3h32v15H28l-3 4-3-4H9z"/><path d="M14 8h22M14 13h17"/><circle cx="13" cy="28" r="3.6"/><circle cx="25" cy="30" r="3.6"/><circle cx="37" cy="28" r="3.6"/><path d="M5 43c0-5 3.5-8 8-8 2.4 0 4.4.9 5.8 2.3M43 43c0-5-3.5-8-8-8-2.4 0-4.4.9-5.8 2.3M17 45c0-5 3.5-8.5 8-8.5s8 3.5 8 8.5z"/></svg>',
    'gears': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" aria-hidden="true"><path d="M27.5 3h3.5l.6 2.6 1.9 1 2.5-1.1 2.3 2.4-1.1 2.4.9 2 2.6.6v3.4l-2.6.6-.9 1.9 1.1 2.5-2.3 2.3-2.5-1.1-1.9.9-.6 2.6h-3.5l-.6-2.6-1.9-.9-2.4 1.1-2.4-2.3 1.1-2.5-.9-1.9-2.6-.6v-3.4l2.6-.6.9-2-1.1-2.4 2.4-2.4 2.4 1.1 1.9-1z"/><circle cx="29.3" cy="14.8" r="4.4"/><path d="M11.5 21h3.5l.6 2.6 1.9 1 2.5-1.1 2.3 2.4-1.1 2.4.9 2 2.6.6v3.4l-2.6.6-.9 1.9 1.1 2.5-2.3 2.3-2.5-1.1-1.9.9-.6 2.6h-3.5l-.6-2.6-1.9-.9-2.4 1.1-2.4-2.3 1.1-2.5-.9-1.9-2.6-.6v-3.4l2.6-.6.9-2-1.1-2.4 2.4-2.4 2.4 1.1 1.9-1z"/><circle cx="13.3" cy="32.8" r="4.4"/></svg>',
    'bulb': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 33c0-4.5-5-7.5-5-14a11 11 0 0 1 22 0c0 6.5-5 9.5-5 14z"/><path d="M18 36.5h12M19 40h10M21 43.5h6"/><path d="M24 2v4M8 8.5l3 3M40 8.5l-3 3M3 21h4M41 21h4"/></svg>',
}


def wheel():
    r, c, g = 217, (640, 398), 6
    import math
    d = math.sqrt(r * r - g * g)
    cx, cy = c
    q = [('q1', '%g,%g V%.1f A%d,%d 0 0 0 %.1f,%g Z' % (cx - g, cy - g, cy - d, r, r, cx - d, cy - g)),
         ('q2', '%g,%g V%.1f A%d,%d 0 0 1 %.1f,%g Z' % (cx + g, cy - g, cy - d, r, r, cx + d, cy - g)),
         ('q3', '%g,%g V%.1f A%d,%d 0 0 1 %.1f,%g Z' % (cx - g, cy + g, cy + d, r, r, cx - d, cy + g)),
         ('q4', '%g,%g V%.1f A%d,%d 0 0 0 %.1f,%g Z' % (cx + g, cy + g, cy + d, r, r, cx + d, cy + g))]
    return ('<svg class="wheel" viewBox="0 0 1280 720" aria-hidden="true">'
            + ''.join('<path d="M%s" fill="var(--%s)"/>' % (p, k) for k, p in q) + '</svg>')


ICONS = [('curve', 528, 263), ('talk', 750, 262), ('gears', 529, 473), ('bulb', 750, 478)]

SLIDES = ['\n    <h1 class="ttl">§TTL§</h1>'
          + ''.join('\n    <div class="cd c%d"><h2>§H%d§</h2><p>§P§</p></div>' % (n, n) for n in range(1, 5))
          + '\n    ' + wheel()
          + ''.join('\n    <span class="ic" style="top:%dpx;inset-inline-start:%dpx">%s</span>' % (y - 2, x - 30, I[ic]) for ic, x, y in ICONS)
          + '\n    <p class="hub">§HUB§</p>\n  ']

STR = {
    'en': {'TTL': 'Strategic Vision Strategy Scorecard PowerPoint Template', 'HUB': 'Vision<br>Strategy<br>Scorecard',
           'H1': 'Financial<br>Perspective', 'H2': 'Customer<br>Perspective', 'H3': 'Operational<br>Perspective', 'H4': 'Innovation<br>Perspective',
           'P': 'This is a sample text. Insert your desired text here. This is a sample text.'},
    'ar': {'TTL': 'قالب بطاقة أداء الرؤية والاستراتيجية', 'HUB': 'بطاقة أداء<br>الرؤية<br>والاستراتيجية',
           'H1': 'المنظور<br>المالي', 'H2': 'منظور<br>العملاء', 'H3': 'المنظور<br>التشغيلي', 'H4': 'منظور<br>الابتكار',
           'P': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🧭',
    'name': 'بطاقة أداء الرؤية والاستراتيجية', 'nameEn': 'Strategic Vision Strategy Scorecard',
    'description': 'شريحة بطاقة أداء متوازن بأربعة منظورات: المالي والعملاء والتشغيلي والابتكار حول الرؤية والاستراتيجية',
    'descriptionEn': 'Balanced scorecard slide with four perspectives: financial, customer, operational and innovation',
    'sections': [
        {'title': 'بطاقة أداء الرؤية والاستراتيجية', 'titleEn': 'Vision Strategy Scorecard'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ الدائرة الرباعية رسم SVG، والأيقونات والعناوين والنصوص عناصر HTML.',
}
