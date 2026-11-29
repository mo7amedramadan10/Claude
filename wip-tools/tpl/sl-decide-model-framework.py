# -*- coding: utf-8 -*-
# نموذج «إطار ديسايد لاتخاذ القرار»: ثلاث شرائح؛ ستة أعمدة ملوّنة (حرف + عنوان + أيقونة + نقطتان)، ثم أعمدة (حرف + أيقونة + عنوان)، ثم ستة صفوف أفقية بدائرة أيقونة وعنوان وخانة حرف ونقطتين.
KEY = 'sl-decide-model-framework'
TITLE = {'ar': 'إطار ديسايد لاتخاذ القرار', 'en': 'DECIDE Model Framework'}
COMMENT = 'نموذج «إطار ديسايد»: ست مراحل بستة ألوان (كحلي داكن، كحلي، أزرق، برتقالي، أخضر، رمادي) ولكل لون درجة أغمق للشريط الأوسط والدوائر وخانات الحروف. الشريحتان الأوليان أعمدة، والثالثة صفوف أفقية تنعكس تلقائيًا في العربية.'
VARS = ('--ink: #1F2328; --accent: #3598DB; --bg: #FFFFFF; --tx: #F2F2F2;'
        ' --c1: #333E50; --d1: #232A34; --k1: #56657A;'
        ' --c2: #44546B; --d2: #333E50; --k2: #2A3344;'
        ' --c3: #3598DB; --d3: #1F74AD; --k3: #1F74AD;'
        ' --c4: #EC7D35; --d4: #C25B16; --k4: #C25B16;'
        ' --c5: #70AD46; --d5: #538234; --k5: #538234;'
        ' --c6: #A5A5A5; --d6: #7C7C7C; --k6: #7C7C7C;')

STYLE = """  /* ألوان كل مرحلة: c = اللون الأساسي، d = الدرجة الأغمق، k = دائرة علامة الصح */
  .p1 { --c: var(--c1); --d: var(--d1); --k: var(--k1); } .p2 { --c: var(--c2); --d: var(--d2); --k: var(--k2); }
  .p3 { --c: var(--c3); --d: var(--d3); --k: var(--k3); } .p4 { --c: var(--c4); --d: var(--d4); --k: var(--k4); }
  .p5 { --c: var(--c5); --d: var(--d5); --k: var(--k5); } .p6 { --c: var(--c6); --d: var(--d6); --k: var(--k6); }
  .ico { color: #fff; } .ico svg { width: 100%; height: 100%; fill: none; stroke: currentColor; stroke-width: 1.15; stroke-linecap: round; stroke-linejoin: round; }
  /* النقاط بعلامة صح داخل دائرة */
  .bl { list-style: none; margin: 0; padding: 0; }
  .bl li { position: relative; padding-inline-start: 32px; font-size: 18px; line-height: 24.6px; color: var(--tx); }
  .bl li::before { content: ""; position: absolute; inset-inline-start: 0; top: 4px; width: 16px; height: 16px; border-radius: 50%; background: var(--k); }
  .bl li::after { content: ""; position: absolute; inset-inline-start: 5.5px; top: 7.6px; width: 3.4px; height: 6.4px; border: solid #fff; border-width: 0 1.6px 1.6px 0; transform: rotate(45deg); }
  /* الشريحتان 1 و2: ستة أعمدة */
  .cols { position: absolute; top: 45px; inset-inline-start: 51px; width: 1178px; height: 630px; display: flex; gap: 3px; }
  .col { position: relative; flex: 1 1 0; min-width: 0; background: var(--c); }
  .col .band { position: absolute; inset-inline: 0; background: var(--d); }
  /* الحروف اللاتينية بخط Inter في الصفحتين حتى يتطابق موضعها */
  .lt { font-family: 'Inter', 'Segoe UI', Arial, sans-serif; }
  .col .lt { position: absolute; inset-inline: 0; margin: 0; text-align: center; font-weight: 700; line-height: 1; color: #fff; }
  .col h2 { position: absolute; inset-inline: 12px; margin: 0; text-align: center; font-size: 20px; font-weight: 700; line-height: 25.5px; color: #fff; }
  .col .ico { position: absolute; inset-inline-start: 50%; transform: translateX(-50%); }
  html[dir="rtl"] .col .ico { transform: translateX(50%); }
  .s1 .band { top: 130px; height: 188px; }
  .s1 .lt { top: 22px; font-size: 92px; }
  .s1 h2 { top: 130px; height: 188px; display: flex; align-items: center; justify-content: center; }
  .s1 .ico { top: 329px; width: 76px; height: 76px; }
  .s1 .p1 h2 { inset-inline: 30px; }
  .s1 .bl { position: absolute; top: 425px; inset-inline-start: 22px; width: 160px; }
  .s1 .bl li + li { margin-top: 14px; }
  .s2 .band { top: 190px; height: 127px; }
  .s2 .lt { top: 55px; font-size: 110px; }
  .s2 .ico { top: 207px; width: 92px; height: 92px; }
  .s2 h2 { top: 356px; }
  /* الشريحة 3: ستة صفوف */
  .rows { position: absolute; top: 54px; inset-inline-start: 53px; width: 1167px; height: 621px; display: flex; flex-direction: column; gap: 3px; }
  .row { position: relative; flex: 1 1 0; }
  .row .bar { position: absolute; top: 0; bottom: 0; inset-inline-start: 52px; inset-inline-end: 0; background: var(--c); }
  .row .cir { position: absolute; top: 50%; inset-inline-start: 0; width: 104px; height: 104px; margin-top: -52px; border-radius: 50%; background: var(--d); z-index: 1; display: grid; place-items: center; }
  .row .cir .ico { width: 70px; height: 70px; }
  .row .cell { position: absolute; top: 0; bottom: 0; inset-inline-start: 437px; width: 137px; background: var(--d); display: grid; place-items: center; }
  .row .lt { margin: 0; font-size: 76px; font-weight: 700; line-height: 1; color: #fff; }
  .row h2 { position: absolute; top: 50%; transform: translateY(-50%); inset-inline-start: 122px; width: 290px; margin: 0; font-size: 20px; font-weight: 700; line-height: 25.5px; color: #fff; }
  .row .bl { position: absolute; top: 50%; transform: translateY(-50%); width: 215px; }
  .row .b1 { inset-inline-start: 630px; } .row .b2 { inset-inline-start: 914px; }"""


def gear(cx, cy, r=4.2):
    # ترس صغير: دائرة بحدّ متقطع تمثل الأسنان + حلقة + محور
    return ('<circle cx="%s" cy="%s" r="%s" stroke-width="2.4" stroke-dasharray="1.65 1.65"/>'
            '<circle cx="%s" cy="%s" r="%s"/><circle cx="%s" cy="%s" r="1.2"/>' % (cx, cy, r, cx, cy, r - 1.2, cx, cy))


ICONS = [
    # طريق متفرّع بلافتة اتجاهات
    '<path d="M8 12C13 18 19 21 19 27L13 42M40 12C35 18 29 21 29 27L35 42"/><path d="M24 29V42" stroke-dasharray="2.2 2.2"/>'
    '<path d="M24 5V24M24 7.5H29L31 9.5L29 11.5H24M24 13H19L17 15L19 17H24"/>',
    # رأس بترسين
    '<path d="M18 43V35C12 32 9 27 9 20C9 12 15 6 23 6C31 6 37 12 37 19L40 25L37 26V31C37 33 35 34 33 34H30V43"/>' + gear(18, 22) + gear(25, 13.5),
    # شخص يقفز فوق ترسين
    '<circle cx="31" cy="7" r="2.6"/><path d="M28 12L23 20L29 23L32 28M23 20L16 24H9M17 15L23 12.5L29 16L35 14.5M30 19L38 19"/>' + gear(18.5, 37) + gear(27, 34),
    # شبكة عنكبوت في زاوية مع ترس
    '<path d="M10 7H40M10 7V43M10 7L38 10M10 7L30 25M10 7L18 40M40 7C33 19 25 31 10 43"/>'
    '<path d="M19 8C18 12 15 14 10 14.5M28 8.5C25 17 19 21 10 23M35 9.5C30 21 22 28 10.5 33"/><path d="M33 23V28"/>' + gear(33, 32.5),
    # طبقتان
    '<path d="M24 10L40 18L24 26L8 18Z"/><path d="M14 22.5L8 25.5L24 33.5L40 25.5L34 22.5"/>',
    # لوح ملاحظات بقائمة تحقق
    '<rect x="12" y="9" width="24" height="34" rx="2"/><path d="M19 9V5.5H29V9"/><circle cx="24" cy="7.2" r="1"/>'
    '<path d="M16 17L17.5 18.5L20.5 15.5M16 24L17.5 25.5L20.5 22.5M16 31L17.5 32.5L20.5 29.5M16 38L17.5 39.5L20.5 36.5M24 17.5H32M24 24.5H32M24 31.5H32M24 38.5H32"/>',
]


def ico(k):
    return '<div class="ico"><svg viewBox="0 0 48 48" aria-hidden="true">%s</svg></div>' % ICONS[k - 1]


def bullets(extra=''):
    return '<ul class="bl%s"><li>§B§</li><li>§B§</li></ul>' % extra


def slide1():
    cols = ''.join('<div class="col p%d"><div class="band"></div><p class="lt">§L%d§</p><h2>§H%d§</h2>%s%s</div>' % (k, k, k, ico(k), bullets()) for k in range(1, 7))
    return '\n    <div class="cols">' + cols + '</div>\n  '


def slide2():
    cols = ''.join('<div class="col p%d"><div class="band"></div><p class="lt">§L%d§</p>%s<h2>§H%d§</h2></div>' % (k, k, ico(k), k) for k in range(1, 7))
    return '\n    <div class="cols">' + cols + '</div>\n  '


def slide3():
    rows = ''.join('<div class="row p%d"><div class="bar"></div><div class="cir">%s</div><h2>§H%d§</h2><div class="cell"><p class="lt">§L%d§</p></div>%s%s</div>'
                   % (k, ico(k), k, k, '<ul class="bl b1"><li>§B3§</li></ul>', '<ul class="bl b2"><li>§B3§</li></ul>') for k in range(1, 7))
    return '\n    <div class="rows">' + rows + '</div>\n  '


SLIDES = [slide1(), slide2(), slide3()]

# العربية تحمّل Inter أيضًا لحروف ديسايد اللاتينية
FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&family=Inter:wght@700&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">'}

LETTERS = {'L1': 'D', 'L2': 'E', 'L3': 'C', 'L4': 'I', 'L5': 'D', 'L6': 'E'}
STR = {
    'ar': dict(LETTERS, H1='حدِّد القرار الحقيقي', H2='افحص طريقة تفكيرك بحثًا عن التحيزات المعرفية',
               H3='تحدَّ افتراضاتك بصورة منهجية', H4='حدِّد فخاخ القرار الخاصة بسياقات الابتكار',
               H5='صمِّم خيارات متعددة ومختلفة فعلًا', H6='قيِّم باستخدام أطر قائمة على الأدلة',
               B='أدرج النص المطلوب هنا.', B3='أدرج النص المطلوب هنا.'),
    'en': dict(LETTERS, H1='Define the real decision', H2='Examine your thinking process for cognitive biases',
               H3='Challenge your assumptions systematically', H4='Identify decision traps specific to innovation contexts',
               H5='Design multiple genuinely different options', H6='Evaluate with evidence frameworks',
               B='Insert your desired text here.', B3='Insert your desired text here.'),
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🧭',
    'name': 'إطار ديسايد لاتخاذ القرار', 'nameEn': 'DECIDE Model Framework',
    'description': 'ثلاث شرائح لمراحل ديسايد الست: أعمدة بالنقاط، أعمدة بالأيقونات، وصفوف أفقية بالتفاصيل',
    'descriptionEn': 'Three slides of the six DECIDE steps: columns with bullets, icon columns, and detailed rows',
    'sections': [
        {'title': 'المراحل الست بالنقاط', 'titleEn': 'Six Steps with Bullets'},
        {'title': 'المراحل الست بالأيقونات', 'titleEn': 'Six Steps with Icons'},
        {'title': 'صفوف المراحل بالتفاصيل', 'titleEn': 'Step Rows with Details'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والألوان الستة وغيّر النصوص فقط؛ الحروف D/E/C/I/D/E تبقى كما هي، والأيقونات رسوم SVG.',
}
