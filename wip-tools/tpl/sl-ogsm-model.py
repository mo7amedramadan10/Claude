# -*- coding: utf-8 -*-
# نموذج «OGSM»: ثلاث شرائح بالألوان الأربعة نفسها (كحلي، أزرق، برتقالي، أخضر):
# 1) أربعة أعمدة بحرف كبير وشريط عنوان داكن وأيقونة ونص.
# 2) أربعة صفوف بدائرة أيقونة وتسمية وخلية حرف داكنة ونص.
# 3) أربعة أعمدة بحرف ونص أعلى، وشريط أسهم متتابعة بالتسميات، وأيقونة أسفل.
import math

KEY = 'sl-ogsm-model'
TITLE = {'ar': 'نموذج الغايات والأهداف والاستراتيجيات والمقاييس', 'en': 'OGSM Model'}
COMMENT = 'نموذج «OGSM»: أربعة ألوان ثابتة لكل عنصر (لون أساسي ولون داكن)؛ الأعمدة والصفوف والأسهم بإحداثيات مطلقة، والأيقونات رسوم خطية SVG.'
VARS = ('--ink: #3F3F3F; --accent: #3598DB; --bg: #FFFFFF; '
        '--c1: #44546B; --d1: #333E50; --c2: #3598DB; --d2: #1F74AD; --c3: #ED7D31; --d3: #C55B11; --c4: #70AD46; --d4: #538234;')

FONTS = {
    'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">',
    'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;700;800&family=Carlito:wght@400;700&display=swap" rel="stylesheet">',
}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  /* خط النصوص: Carlito (مكافئ Calibri) للإنجليزية، والخط العام للعربية */
  html[lang="en"] { --fb: 'Carlito', Calibri, 'Open Sans', sans-serif; }
  html[lang="ar"] { --fb: var(--font); }
  .k1 { --c: var(--c1); --d: var(--d1); } .k2 { --c: var(--c2); --d: var(--d2); }
  .k3 { --c: var(--c3); --d: var(--d3); } .k4 { --c: var(--c4); --d: var(--d4); }
  .ico { display: block; color: #fff; }
  .ico svg { width: 100%; height: 100%; overflow: visible; }
  /* أعمدة الشريحتين 1 و3 */
  .col { position: absolute; width: 286px; background: var(--c); color: #fff; }
  .col.k1 { inset-inline-start: 63px; } .col.k2 { inset-inline-start: 353px; } .col.k3 { inset-inline-start: 642px; } .col.k4 { inset-inline-start: 932px; }
  .col .lt { position: absolute; inset-inline: 0; margin: 0; text-align: center; font-size: 120px; font-weight: 800; line-height: 1; }
  .col .lb { position: absolute; inset-inline: 0; margin: 0; text-align: center; font-size: 25px; font-weight: 700; line-height: 1; }
  html[lang="ar"] .col .lb { font-size: 27px; }
  .col .tx { position: absolute; margin: 0; text-align: center; font-family: var(--fb); font-size: 19px; line-height: 22.5px; }
  html[lang="ar"] .col .tx { font-size: 18px; line-height: 26px; }
  .col .ico { position: absolute; inset-inline-start: 50%; transform: translateX(-50%); }
  html[dir="rtl"] .col .ico { transform: translateX(50%); }
  /* الشريحة 1 */
  .s1 .col { top: 55px; height: 610px; }
  .s1 .band { position: absolute; top: 208px; inset-inline: 0; height: 79px; background: var(--d); }
  .s1 .lt { top: 42px; }
  .s1 .lb { top: 236px; }
  .s1 .ico { top: 326px; width: 80px; height: 80px; }
  .s1 .tx { top: 446px; inset-inline: 38px; }
  /* الشريحة 3 */
  .s3 .col.top { top: 55px; height: 314px; }
  .s3 .col.bot { top: 457px; height: 204px; }
  .s3 .lt { top: 52px; }
  .s3 .tx { top: 192px; inset-inline: 22px; }
  .s3 .ico { top: 48px; width: 80px; height: 80px; }
  .chev { position: absolute; top: 372px; inset-inline-start: 63px; width: 1175px; height: 81px; }
  html[dir="rtl"] .chev { transform: scaleX(-1); }
  .chev polygon.k1 { fill: var(--d1); } .chev polygon.k2 { fill: var(--d2); } .chev polygon.k3 { fill: var(--d3); } .chev polygon.k4 { fill: var(--d4); }
  .s3 .clb { position: absolute; top: 372px; height: 81px; width: 286px; display: grid; place-items: center; margin: 0; color: #fff; font-size: 23px; font-weight: 700; line-height: 1; }
  html[lang="ar"] .s3 .clb { font-size: 25px; }
  .s3 .clb.k1 { inset-inline-start: 70px; } .s3 .clb.k2 { inset-inline-start: 360px; } .s3 .clb.k3 { inset-inline-start: 649px; } .s3 .clb.k4 { inset-inline-start: 939px; }
  /* الشريحة 2 */
  .s2 .ttl { position: absolute; top: 42px; inset-inline-start: 65px; margin: 0; font-size: 38px; font-weight: 400; line-height: 1.3; color: var(--ink); }
  html[lang="ar"] .s2 .ttl { font-size: 36px; font-weight: 500; }
  .row { position: absolute; inset-inline-start: 48px; width: 1168px; height: 132px; }
  .row .bar { position: absolute; top: 0; bottom: 0; inset-inline-start: 66px; inset-inline-end: 0; background: var(--c); }
  .row .cell { position: absolute; top: 0; bottom: 0; inset-inline-start: 384px; width: 164px; background: var(--d); border-inline-start: 2px solid #fff; color: #fff; display: grid; place-items: center; font-size: 92px; font-weight: 800; line-height: 1; }
  .row .cir { position: absolute; top: 0; inset-inline-start: 0; width: 132px; height: 132px; border-radius: 50%; background: var(--d); display: grid; place-items: center; }
  .row .cir .ico { width: 64px; height: 64px; }
  .row .rl { position: absolute; top: 0; bottom: 0; inset-inline-start: 161px; margin: 0; display: flex; align-items: center; color: #fff; font-size: 20px; font-weight: 700; }
  html[lang="ar"] .row .rl { font-size: 22px; }
  .row .rt { position: absolute; top: 0; bottom: 0; inset-inline-start: 618px; width: 300px; margin: 0; display: flex; align-items: center; color: #fff; font-family: var(--fb); font-size: 23px; line-height: 29px; }
  html[lang="ar"] .row .rt { font-size: 21px; line-height: 32px; width: 420px; }
  .row.k2 .rt, .row.k3 .rt { width: 350px; }
  html[lang="ar"] .row.k2 .rt, html[lang="ar"] .row.k3 .rt { width: 420px; }
  .row.k1 { top: 121px; } .row.k2 { top: 255px; } .row.k3 { top: 389px; } .row.k4 { top: 523px; }"""


def _pt(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def _cycle():
    # ثلاث دوائر صغيرة على دائرة كبيرة تصل بينها أقواس
    cx, cy, R, r = 40, 40, 29, 6
    angs = [-90, 150, 30]
    s = ''.join('<circle cx="%.1f" cy="%.1f" r="%d"/>' % (_pt(cx, cy, R, a) + (r,)) for a in angs)
    gap = 14
    for a, b in [(-90, -210), (150, 30), (30, -90)]:  # من كل دائرة إلى التالية عكس عقارب الساعة
        p1 = _pt(cx, cy, R, a - gap); p2 = _pt(cx, cy, R, b + gap)
        s += '<path d="M%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f"/>' % (p1[0], p1[1], R, R, p2[0], p2[1])
    return s


_SV = '<svg viewBox="0 0 80 80" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
_ICONS = {
    # لوحة عرض بقائمة مهام
    'board': ('<path d="M2,8H78M40,2V8M6,8V50M74,8V50M2,50H78M40,50V74M40,54L22,72M40,54L58,72"/>'
              '<path d="M20,22l4,4 7,-7M20,34l4,4 7,-7M37,23H55M37,35H55"/>'),
    # هدف بسهم
    'target': ('<circle cx="38" cy="42" r="36"/><circle cx="38" cy="42" r="25"/><path d="M47,42A9,9 0 1 1 41,33.5"/>'
               '<path d="M38,42L66,14"/><path d="M60,13L63,3 69,9 66,14 71,11 77,17 67,20 61,20Z"/>'),
    # بحث عن أشخاص: عدسة مكبّرة بشخص وشخصان جانبيان
    'people': ('<circle cx="40" cy="32" r="19"/><circle cx="40" cy="27" r="6.5"/><path d="M28,45C31,38 49,38 52,45"/>'
               '<path d="M54,46L66,60A3.5,3.5 0 0 1 61,65L49,51"/>'
               '<path d="M22,13A7,7 0 1 0 21,27M5,54V47C5,40 11,37 20,36"/>'
               '<path d="M58,13A7,7 0 1 1 59,27M75,54V47C75,40 69,37 60,36"/>'
               '<path d="M27,53V59"/>'),
    'cycle': _cycle(),
}


def icon(name, sw='1.8'):
    return '<span class="ico">' + (_SV % (sw, _ICONS[name])) + '</span>'


ICON_OF = {1: 'board', 2: 'target', 3: 'people', 4: 'cycle'}
LETTER = {1: 'O', 2: 'G', 3: 'S', 4: 'M'}


def s1():
    h = ''
    for k in range(1, 5):
        h += ('\n    <div class="col k%d"><p class="lt">%s</p><div class="band"></div><h2 class="lb">§L%d§</h2>%s<p class="tx">§T§</p></div>'
              % (k, LETTER[k], k, icon(ICON_OF[k])))
    return h + '\n  '


def s2():
    h = '\n    <h1 class="ttl">§TTL§</h1>'
    for k in range(1, 5):
        h += ('\n    <div class="row k%d"><div class="bar"></div><div class="cir">%s</div><h2 class="rl">§U%d§</h2>'
              '<div class="cell">%s</div><p class="rt">§R%d§</p></div>' % (k, icon(ICON_OF[k], '2'), k, LETTER[k], k))
    return h + '\n  '


def s3():
    # شريط الأسهم: لكل عمود سهم بفرضة في البداية ورأس في النهاية (يُعكس كاملًا في العربية)
    polys = ''
    for i, k in enumerate(range(1, 5)):
        x0 = [0, 290, 579, 869][i]
        pts = '%d,0 %d,0 %d,40.5 %d,81 %d,81 %d,40.5' % (x0, x0 + 285, x0 + 302, x0 + 285, x0, x0 + 14)
        polys += '<polygon class="k%d" points="%s"/>' % (k, pts)
    h = '\n    <svg class="chev" viewBox="0 0 1175 81" aria-hidden="true">' + polys + '</svg>'
    for k in range(1, 5):
        h += ('\n    <div class="col top k%d"><p class="lt">%s</p><p class="tx">§T§</p></div>'
              '<h2 class="clb k%d">§L%d§</h2><div class="col bot k%d">%s</div>' % (k, LETTER[k], k, k, k, icon(ICON_OF[k])))
    return h + '\n  '


SLIDES = [s1(), s2(), s3()]

STR = {
    'ar': {'TTL': 'قالب نموذج الغايات والأهداف والاستراتيجيات والمقاييس',
           'L1': 'الغايات', 'L2': 'الأهداف', 'L3': 'الاستراتيجيات', 'L4': 'المقاييس',
           'U1': 'الغايات', 'U2': 'الأهداف', 'U3': 'الاستراتيجيات', 'U4': 'المقاييس',
           'T': 'هذا نص توضيحي. أدرج النص المطلوب هنا.',
           'R1': 'هذا نص توضيحي. أدرج النص المطلوب هنا.', 'R2': 'هذا نص توضيحي. أدرج النص المطلوب هنا.',
           'R3': 'هذا نص توضيحي. أدرج النص المطلوب هنا.', 'R4': 'كيف سيصل الشخص إلى الهدف النهائي؟'},
    'en': {'TTL': 'OGSM Model PowerPoint Template',
           'L1': 'OBJECTIVES', 'L2': 'GOALS', 'L3': 'STRATEGIES', 'L4': 'MEASURES',
           'U1': 'OBJECTIVES', 'U2': 'GOALS', 'U3': 'STRATEGIES', 'U4': 'MEASURES',
           'T': 'This is a sample text. Insert your desired text here.',
           'R1': 'This is a sample text. Insert your desired text here.', 'R2': 'This is a sample text. Insert your desired text here.',
           'R3': 'This is a sample text. Insert your desired text here.', 'R4': 'How is the person going to get to the end goal?'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🎯',
    'name': 'غايات وأهداف واستراتيجيات ومقاييس', 'nameEn': 'OGSM Model',
    'description': 'ثلاث شرائح لنموذج الغايات والأهداف والاستراتيجيات والمقاييس: أعمدة، وصفوف، وأسهم متتابعة',
    'descriptionEn': 'Three OGSM slides (Objectives, Goals, Strategies, Measures): columns, rows and a chevron flow',
    'sections': [
        {'title': 'الأعمدة الأربعة', 'titleEn': 'OGSM Columns'},
        {'title': 'الصفوف بالتفاصيل', 'titleEn': 'OGSM Rows'},
        {'title': 'التسلسل بالأسهم', 'titleEn': 'OGSM Chevron Flow'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والألوان الأربعة والأيقونات، وغيّر النصوص فقط.',
}
