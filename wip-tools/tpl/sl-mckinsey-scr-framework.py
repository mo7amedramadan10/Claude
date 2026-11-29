# -*- coding: utf-8 -*-
# نموذج «إطار ماكنزي SCR»: أربع شرائح بالتخطيط نفسه — ثلاثة صفوف (الموقف، التعقيد، الحل) لكل منها سهم ملوّن بأيقونة دائرية وعنوان، ثم سهم صغير ونص.
# الشريحة الأولى تُبرز الصفوف كلها، والبقية تُبرز صفًّا واحدًا وتُبقي الباقي رماديًّا (الصنف on).
KEY = 'sl-mckinsey-scr-framework'
TITLE = {'ar': 'إطار ماكنزي للموقف والتعقيد والحل', 'en': 'McKinsey SCR Framework'}
COMMENT = 'نموذج «إطار ماكنزي SCR»: عنوان أعلى ولوحة رمادية بزوايا مدوّرة من ثلاثة صفوف؛ في كل صف سهم ملوّن بأيقونة داخل دائرة بيضاء وعنوان، ثم سهم صغير ونص وصفي. الصنف on يلوّن الصف المُبرز، والصفوف بلا on رمادية.'
VARS = '--ink: #000000; --ink-2: #262626; --accent: #1C3657; --c1: #1C3657; --c2: #588693; --c3: #4AA898; --panel: #F4F4F4; --off: #D9D9D9; --off-ink: #7D7D7D; --off-line: #BDBDBD; --bg: #FFFFFF;'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

STYLE = """  .ttl { position: absolute; top: 40px; inset-inline-start: 64px; margin: 0; font-size: 42px; font-weight: 400; line-height: 1.2; color: var(--ink); letter-spacing: -0.3px; }
  html[lang="ar"] .ttl { font-weight: 500; letter-spacing: 0; }
  /* الصف: شريط رمادي فاتح بعرض اللوحة، والسهم الملوّن مقصوص بـ clip-path في جهة البداية */
  .row { position: absolute; inset-inline-start: 64px; width: 1152px; background: var(--panel); overflow: hidden; --c: var(--off); }
  .row.r1 { top: 127px; height: 178px; border-start-start-radius: 18px; border-start-end-radius: 18px; }
  .row.r2 { top: 307px; height: 176px; }
  .row.r3 { top: 486px; height: 177px; border-end-start-radius: 18px; border-end-end-radius: 18px; }
  .row.on.r1 { --c: var(--c1); } .row.on.r2 { --c: var(--c2); } .row.on.r3 { --c: var(--c3); }
  .chev { position: absolute; top: 0; inset-inline-start: 0; width: 434px; height: 100%; background: var(--c); clip-path: polygon(0 0, 385px 0, 100% 50%, 385px 100%, 0 100%); }
  html[dir="rtl"] .chev { clip-path: polygon(49px 0, 100% 0, 100% 100%, 49px 100%, 0 50%); }
  /* الدائرة: حلقة رفيعة حول قرص أبيض فيه الأيقونة */
  .ring { position: absolute; top: calc(50% - 57px); inset-inline-start: 28px; width: 114px; height: 114px; border-radius: 50%; border: 2.5px solid rgba(255,255,255,.1); display: grid; place-items: center; }
  .row:not(.on) .ring { border-color: var(--off-line); }
  .disc { width: 88px; height: 88px; border-radius: 50%; background: #FFFFFF; display: grid; place-items: center; color: var(--c); }
  .row:not(.on) .disc { color: #ABABAB; }
  .disc svg { width: 42px; height: 42px; }
  .lbl { position: absolute; top: 50%; transform: translateY(-50%); inset-inline-start: 160px; margin: 0; font-size: 26px; font-weight: 700; line-height: 1.2; color: #FFFFFF; letter-spacing: 0.1px; }
  html[lang="ar"] .lbl { font-size: 28px; font-weight: 800; }
  .row:not(.on) .lbl { color: #797979; }
  /* السهم الصغير بين العنوان والنص */
  .arr { position: absolute; top: calc(50% - 23px); inset-inline-start: 464px; width: 28px; height: 46px; color: var(--c); }
  .row:not(.on) .arr { color: #BFBFBF; }
  html[dir="rtl"] .arr { transform: scaleX(-1); }
  .tx { position: absolute; top: 50%; transform: translateY(-50%); inset-inline-start: 525px; width: 530px; margin: 0; font-size: 17.5px; line-height: 1.33; color: var(--ink-2); }
  html[lang="ar"] .tx { font-size: 18px; line-height: 1.5; }
  .row:not(.on) .tx { color: var(--off-ink); }
  html[lang="en"] .r3 .tx { width: 505px; }"""

ICONS = {
    # رسم أعمدة بسهم صاعد
    'chart': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 3.5V21h18"/><rect x="6" y="14.5" width="3" height="4.5"/><rect x="11" y="11" width="3" height="8"/><rect x="16" y="6.5" width="3" height="12.5"/><path d="M5.5 11.5l4.5-4.5 2 1.5L15 4.5"/><path d="M12.6 4.2H15.3v2.6"/></svg>',
    # قطعة أحجية مائلة
    'puzzle': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1" stroke-linejoin="round" aria-hidden="true"><path stroke-width=".9" transform="translate(12 12) rotate(-40) scale(1.12) translate(-11.7 -13.3)" d="M4 8h4.2a2.4 2.4 0 1 1 4.6 0H17v4.2a2.4 2.4 0 1 1 0 4.6V21h-4.2a2.4 2.4 0 1 0-4.6 0H4v-4.2a2.4 2.4 0 1 0 0-4.6z"/></svg>',
    # هدف بسهم
    'target': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="13" r="8"/><circle cx="11" cy="13" r="5"/><circle cx="11" cy="13" r="2"/><path d="M11 13l9-9"/><path d="M17 4l.3 2.7L20 7l2-2-2.6-.4L19 2z"/></svg>',
}

ARROW = '<svg class="arr" viewBox="0 0 28 46" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="4,4 24,23 4,42"/></svg>'


def row(n, icon, on):
    return ('<div class="row r%d%s"><div class="chev"></div><div class="ring"><div class="disc">%s</div></div>'
            '<h2 class="lbl">§L%d§</h2>%s<p class="tx">§T%d§</p></div>' % (n, ' on' if on else '', ICONS[icon], n, ARROW, n))


def slide(on):  # on: مجموعة أرقام الصفوف المُبرزة
    return ('\n    <h1 class="ttl">§TTL§</h1>\n    ' + row(1, 'chart', 1 in on) + '\n    '
            + row(2, 'puzzle', 2 in on) + '\n    ' + row(3, 'target', 3 in on) + '\n  ')


SLIDES = [slide({1, 2, 3}), slide({1}), slide({2}), slide({3})]

STR = {
    'ar': {'TTL': 'قالب إطار ماكنزي للموقف والتعقيد والحل',
           'L1': 'الموقف', 'T1': 'يحظى خطّ ملابسنا الصديقة للبيئة باهتمام كبير، لكنّ المبيعات توقّفت عن النمو.',
           'L2': 'التعقيد', 'T2': 'تؤدي المنافسة المتزايدة واضطرابات سلاسل الإمداد إلى الحدّ من توافر المنتجات والإضرار بالعملاء.',
           'L3': 'الحل', 'T3': 'تعزيز التسويق الرقمي، وإطلاق منتجات مُعاد تدويرها، وتحسين التوريد المحلي، وتقديم برنامج للولاء.'},
    'en': {'TTL': 'McKinsey SCR Framework PowerPoint Template',
           'L1': 'SITUATION', 'T1': 'Strong interest in our eco-friendly clothing line, but sales have plateaued.',
           'L2': 'COMPLICATION', 'T2': 'Increased competition and supply chain disruptions are limiting availability and hurting customers.',
           'L3': 'RESOLUTION', 'T3': 'Boost digital marketing, launch recycled products, optimize local sourcing, and introduce a loyalty program.'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🧭',
    'name': 'إطار ماكنزي: الموقف والتعقيد والحل', 'nameEn': 'McKinsey SCR Framework',
    'description': 'أربع شرائح لإطار الموقف والتعقيد والحل: نظرة عامة ثم إبراز كل مرحلة على حدة',
    'descriptionEn': 'Four slides of the Situation-Complication-Resolution framework: overview, then each stage highlighted',
    'sections': [
        {'title': 'الإطار كاملًا', 'titleEn': 'Full Framework'},
        {'title': 'الموقف', 'titleEn': 'Situation'},
        {'title': 'التعقيد', 'titleEn': 'Complication'},
        {'title': 'الحل', 'titleEn': 'Resolution'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ الصنف on على الصف يلوّنه بلون مرحلته، والصفوف بلا on تظهر رمادية.',
}
