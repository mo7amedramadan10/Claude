# -*- coding: utf-8 -*-
# نموذج «خارطة طريق إطلاق منتج»: شريحتان بالتخطيط نفسه (فاتحة ثم داكنة) — جدول زمني بستة أشهر في ربعين وثلاثة مسارات بأشرطة مهام.
KEY = 'sl-product-launch-roadmap-slide'
TITLE = {'ar': 'خارطة طريق إطلاق منتج', 'en': 'Product Launch Roadmap'}
COMMENT = 'نموذج «خارطة طريق إطلاق منتج»: رأس بربعين وستة أشهر في دوائر على خط، أعمدة أشهر متناوبة التظليل، وثلاثة مسارات (المنصة، البرمجيات، التسويق) بدائرة أيقونة وأشرطة مهام ملوّنة تمتد شهرًا أو أكثر. الصنف dk يقلب الشريحة إلى الوضع الداكن.'
VARS = ('--ink: #000000; --ink-2: #404040; --accent: #E5C175; --bg: #FFFFFF;'
        ' --gold: #E5C175; --gold-bar: #F0D9A8; --blue: #A6CCDD; --blue-bar: #CBE0EB; --violet: #ADA8D0; --violet-bar: #D1CDE5;'
        ' --m-dark: #404040; --m-gray: #828282; --shade: #F7F7F7; --rule: #262626; --rule-2: #595959; --qline: #D9D9D9;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .ttl { position: absolute; top: 40px; inset-inline-start: 64px; margin: 0; font-size: 41.5px; font-weight: 400; line-height: 1.2; color: #333; white-space: nowrap; }
  html[lang="ar"] .ttl { font-weight: 500; }
  .pl { position: absolute; inset: 0; }
  /* الربعان */
  .q { position: absolute; top: 108px; height: 24px; width: 437px; display: flex; align-items: center; gap: 12px; }
  .q::before, .q::after { content: ""; flex: 1; height: 1px; background: var(--qline); }
  .q span { font-size: 16px; font-weight: 700; color: #000; }
  .q2 span { color: #898989; }
  .q1 { inset-inline-start: 330px; } .q2 { inset-inline-start: 780px; }
  /* أعمدة الأشهر المظلّلة */
  .shade { position: absolute; top: 171px; height: 507px; width: 143px; background: var(--shade); }
  .rule { position: absolute; inset-inline-start: 65px; width: 1151px; height: 3px; background: var(--rule); }
  .rule.r0 { top: 170px; } .rule.r1 { top: 339px; } .rule.r2 { top: 508px; background: var(--rule-2); } .rule.r3 { top: 677px; }
  .mo { position: absolute; top: 149px; width: 44px; height: 44px; margin-inline-start: -22px; border-radius: 50%; display: grid; place-items: center; color: #fff; font-size: 14.5px; background: var(--m-dark); }
  html[lang="ar"] .mo { font-size: 12px; }
  .mo.g { background: var(--m-gray); }
  /* المسارات */
  .lane { position: absolute; inset-inline-start: 65px; margin: 0; font-size: 20px; font-weight: 400; line-height: 25px; color: #000; text-transform: uppercase; }
  html[lang="ar"] .lane { font-size: 21px; font-weight: 500; }
  .lic { position: absolute; inset-inline-start: 223px; width: 88px; height: 88px; border-radius: 50%; display: grid; place-items: center; color: #000; }
  .lic svg { width: 54px; height: 54px; }
  .bar { position: absolute; height: 36px; display: grid; place-items: center; font-size: 15px; color: var(--ink-2); white-space: nowrap; }
  .bar.c1 { background: var(--gold-bar); } .bar.c2 { background: var(--blue-bar); } .bar.c3 { background: var(--violet-bar); }
  /* الوضع الداكن */
  .pl.dk { background: #262626; }
  .pl.dk .shade { background: #1A1A1A; } .pl.dk .rule { background: #7E7E7E; } .pl.dk .rule.r2 { background: #808080; } .pl.dk .rule.r3 { background: #262626; }
  .pl.dk .q::before, .pl.dk .q::after { background: #808080; } .pl.dk .q span { color: #fff; }
  .pl.dk .lane, .pl.dk ~ .ttl { color: #fff; }"""

COLS = [330, 479, 627, 776, 925, 1074]
CENT = [401, 549, 696, 843, 992, 1139]

ICONS = {
    'layers': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M24 6L44 17 24 28 4 17z"/><path d="M12 22.5L4 27l20 11 20-11-8-4.5"/><path d="M4 22l20 11 20-11" opacity="0"/></svg>',
    'term': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="8" width="42" height="32" rx="1"/><path d="M3 15h42"/><path d="M34 11.5h.5M38 11.5h.5M42 11.5h.01" stroke-width="2.2"/><path d="M9 22l7 4.5-7 4.5"/><path d="M19 33h9"/></svg>',
    'horn': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M8 30l26-18 6 14-29 9z"/><path d="M8 30l-3 2 2 5 4-2"/><path d="M15 34l2 6 6-2-1-5.5"/><path d="M34 12l1.5-1 6 14-1.5 1"/></svg>',
}

# (المسار، الصف، بداية العمود (قد تكون كسرية)، عدد الأعمدة، النص)
BARS = [
    (1, 0, 0, 1, 'PH'), (1, 0, 1, 2, 'INS'), (1, 1, 2, 1, 'PH'), (1, 1, 3, 2, 'INS'), (1, 1, 5, 1, 'PH'), (1, 2, 3, 1, 'PH'), (1, 2, 5, 1, 'PH'),
    (2, 0, 0, 1, 'PH'), (2, 0, 1, 1, 'PH'), (2, 0, 2, 1, 'PH'), (2, 0, 3, 1, 'PH'), (2, 1, 1, 2, 'INS'), (2, 1, 3, 1, 'PH'), (2, 1, 4, 1, 'PH'),
    (2, 1, 5, 1, 'PH'), (2, 2, 2.5, 1, 'PH'), (2, 2, 4, 1, 'PH'), (2, 2, 5, 1, 'PH'),
    (3, 0, 0, 1, 'PH'), (3, 0, 1, 2, 'INS'), (3, 0, 3, 1, 'PH'), (3, 1, 2, 1, 'PH'), (3, 1, 3, 2, 'INS'), (3, 1, 5, 1, 'PH'), (3, 2, 1.45, 1, 'PH'),
    (3, 2, 4, 1, 'PH'), (3, 2, 5, 1, 'PH'),
]
LANE_TOP = {1: 206, 2: 365, 3: 533}


def bar(lane, r, c, span, txt):
    x = round(330 + 148.8 * c)
    w = 143 + round(148.8 * (span - 1))
    return '<div class="bar c%d" style="top:%dpx;inset-inline-start:%dpx;width:%dpx">§%s§</div>' % (lane, LANE_TOP[lane] + 40 * r, x, w, txt)


def slide(dark):
    h = ['<div class="pl%s">' % (' dk' if dark else '')]
    h += ['<div class="shade" style="inset-inline-start:%dpx"></div>' % COLS[i] for i in (0, 2, 4)]
    h += ['<div class="q q1"><span>§Q1§</span></div>', '<div class="q q2"><span>§Q2§</span></div>']
    h += ['<div class="rule r%d"></div>' % i for i in range(4)]
    h += ['<div class="mo%s" style="inset-inline-start:%dpx">§M%d§</div>' % (' g' if i >= 3 else '', CENT[i], i + 1) for i in range(6)]
    for n, (top, icon, color) in enumerate(((253, 'layers', 'gold'), (425, 'term', 'blue'), (590, 'horn', 'violet')), 1):
        h.append('<h2 class="lane" style="top:%dpx">§L%d§</h2>' % (top - (25 if n < 3 else 13), n))
        h.append('<div class="lic" style="top:%dpx;background:var(--%s)">%s</div>' % (top - 44, color, ICONS[icon]))
    h += [bar(*b) for b in BARS]
    h.append('</div>')
    return '\n    ' + '\n    '.join(h) + '\n    <h1 class="ttl">§TTL§</h1>\n  '


SLIDES = [slide(False), slide(True)]

STR = {
    'ar': {'TTL': 'قالب خارطة طريق إطلاق منتج', 'Q1': 'الربع الأول', 'Q2': 'الربع الثاني',
           'M1': 'يناير', 'M2': 'فبراير', 'M3': 'مارس', 'M4': 'أبريل', 'M5': 'مايو', 'M6': 'يونيو',
           'L1': 'تطوير<br>المنصة', 'L2': 'تطوير<br>البرمجيات', 'L3': 'التسويق',
           'PH': 'عنوان نائب', 'INS': 'أضف النص المطلوب هنا.'},
    'en': {'TTL': 'Product Launch Roadmap PowerPoint Template', 'Q1': 'Q1', 'Q2': 'Q2',
           'M1': 'JAN', 'M2': 'FEB', 'M3': 'MAR', 'M4': 'APR', 'M5': 'MAY', 'M6': 'JUN',
           'L1': 'Platform<br>Development', 'L2': 'Software<br>Development', 'L3': 'Marketing',
           'PH': 'Placeholder', 'INS': 'Insert your desired text here.'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'projects', 'icon': '🚀',
    'name': 'خارطة طريق إطلاق منتج', 'nameEn': 'Product Launch Roadmap',
    'description': 'شريحتان (فاتحة وداكنة): جدول ستة أشهر بثلاثة مسارات للمنصة والبرمجيات والتسويق',
    'descriptionEn': 'Two slides (light and dark): a six-month timeline with platform, software and marketing lanes',
    'sections': [
        {'title': 'خارطة الطريق (فاتحة)', 'titleEn': 'Roadmap (Light)'},
        {'title': 'خارطة الطريق (داكنة)', 'titleEn': 'Roadmap (Dark)'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ كل شريط مهمة يحدد موضعه وطوله بالأشهر في style (بداية = 330 + 148.8 × رقم الشهر، والعرض 143 لكل شهر).',
}
