# -*- coding: utf-8 -*-
# نموذج «نموذج غريد لتحليل القرار»: شريحتان؛ خمسة أعمدة ملوّنة (حرف + تسمية + أيقونة + نص)، ثم خمسة صفوف أفقية بدائرة أيقونة وتسمية وخانة حرف ونص.
KEY = 'sl-decision-grade-analysis-model'
TITLE = {'ar': 'نموذج غريد لتحليل القرار', 'en': 'Decision GRADE Analysis Model'}
COMMENT = 'نموذج «غريد لتحليل القرار»: عنوان أعلى وخمس مراحل بخمسة ألوان (كحلي، أزرق داكن، أزرق، برتقالي، أخضر) ولكل لون درجة أغمق لشريط التسمية وخانة الحرف. الشريحة الأولى أعمدة، والثانية صفوف أفقية تنعكس تلقائيًا في العربية.'
VARS = ('--ink: #000000; --accent: #3598DB; --bg: #FFFFFF; --tx: #F2F2F2;'
        ' --c1: #44546B; --d1: #364353; --o1: #333E50;'
        ' --c2: #1F74AD; --d2: #1A5D88; --o2: #134D73;'
        ' --c3: #3598DB; --d3: #2A7AAF; --o3: #1F74AD;'
        ' --c4: #ED7D31; --d4: #BE6428; --o4: #C55B11;'
        ' --c5: #70AD46; --d5: #5A8939; --o5: #ED7D31;')

STYLE = """  .ttl { position: absolute; top: 40px; inset-inline-start: 64px; margin: 0; font-size: 40px; font-weight: 400; line-height: 1.2; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .ttl { font-weight: 500; }
  /* ألوان كل مرحلة: c = الأساسي، d = الأغمق (التسمية وخانة الحرف)، o = دائرة الأيقونة في الشريحة الثانية (كما في الأصل) */
  .p1 { --c: var(--c1); --d: var(--d1); --o: var(--o1); } .p2 { --c: var(--c2); --d: var(--d2); --o: var(--o2); }
  .p3 { --c: var(--c3); --d: var(--d3); --o: var(--o3); } .p4 { --c: var(--c4); --d: var(--d4); --o: var(--o4); }
  .p5 { --c: var(--c5); --d: var(--d5); --o: var(--o5); }
  .ico { color: #fff; } .ico svg { width: 100%; height: 100%; fill: currentColor; }
  .ico .ln { fill: none; stroke: currentColor; stroke-linecap: round; stroke-linejoin: round; }
  /* الحروف اللاتينية بخط Inter في الصفحتين حتى يتطابق موضعها */
  .lt { margin: 0; font-family: 'Inter', 'Segoe UI', Arial, sans-serif; font-weight: 700; line-height: 1; color: #fff; }
  .lb { margin: 0; font-weight: 700; color: #fff; white-space: nowrap; }
  .tx { margin: 0; color: var(--tx); }
  /* الشريحة 1: خمسة أعمدة */
  .cols { position: absolute; top: 121px; inset-inline-start: 63px; width: 1154px; height: 542px; display: flex; gap: 3px; }
  .col { position: relative; flex: 1 1 0; min-width: 0; background: var(--c); }
  .col .band { position: absolute; top: 176px; height: 85px; inset-inline: 0; background: var(--d); display: grid; place-items: center; }
  .col .lb { font-size: 18.5px; letter-spacing: .1px; }
  html[lang="ar"] .col .lb { font-size: 21px; }
  .col .lt { position: absolute; top: 37px; inset-inline: 0; text-align: center; font-size: 112px; }
  .col .ico { position: absolute; top: 294px; inset-inline-start: 50%; width: 86px; height: 86px; transform: translateX(-50%); }
  html[dir="rtl"] .col .ico { transform: translateX(50%); }
  .col .tx { position: absolute; top: 407px; inset-inline: 24px; text-align: center; font-size: 18px; line-height: 25px; }
  /* الشريحة 2: خمسة صفوف */
  .rows { position: absolute; top: 120px; inset-inline-start: 51px; width: 1165px; height: 546px; display: flex; flex-direction: column; gap: 2px; }
  .row { position: relative; flex: 1 1 0; }
  .row .bar { position: absolute; top: 0; bottom: 0; inset-inline-start: 55px; width: 341px; background: var(--c); }
  .row .cell { position: absolute; top: 0; bottom: 0; inset-inline-start: 398px; width: 140px; background: var(--d); display: grid; place-items: center; }
  .row .rest { position: absolute; top: 0; bottom: 0; inset-inline-start: 538px; inset-inline-end: 0; background: var(--c); }
  .row .cir { position: absolute; top: 50%; inset-inline-start: 0; width: 110px; height: 110px; margin-top: -55px; border-radius: 50%; background: var(--o); z-index: 1; display: grid; place-items: center; }
  .row .cir .ico { width: 62px; height: 62px; }
  .row .cir { --c: var(--o); } /* علامة شارة الصح بلون الدائرة */
  .row .lt { font-size: 60px; }
  .row .lb { position: absolute; top: 50%; transform: translateY(-50%); inset-inline-start: 129px; font-size: 22px; }
  html[lang="ar"] .row .lb { font-size: 24px; }
  .row .tx { position: absolute; top: 50%; transform: translateY(-50%); inset-inline-start: 575px; width: 390px; font-size: 17.5px; line-height: 25px; }"""

ICONS = [
    # درجة «A+»
    '<path fill-rule="evenodd" d="M5 44L16 13H23L34 44H27.2L24.9 37H14.1L11.8 44ZM15.8 31.5H23.2L19.5 20.5Z"/><path d="M34.6 3H37.6V10.4H45V13.4H37.6V20.8H34.6V13.4H27.2V10.4H34.6Z"/>',
    # مكبّر صوت
    '<g transform="rotate(-30 24 24)"><polygon points="11,19 33,10.5 33,37.5 11,29"/><rect x="32.5" y="8.5" width="4.5" height="31" rx="2.2"/>'
    '<rect x="5" y="19" width="5" height="10" rx="2"/><path class="ln" stroke-width="2.6" d="M16 30.5L17.5 38H25.5L24.8 33.5"/></g>',
    # لوح ملاحظات بقائمة تحقق
    '<g class="ln" stroke-width="2.8"><rect x="9" y="8" width="30" height="37" rx="2.5"/><path d="M18 8V5.5H30V8"/>'
    '<path d="M14 17.5L16 19.5L19.5 16M14 24.5L16 26.5L19.5 23M14 31.5L16 33.5L19.5 30M14 38.5L16 40.5L19.5 37M24 18H34M24 25H34M24 32H34M24 39H34"/></g><circle cx="24" cy="5.5" r="2"/>',
    # ثلاثة أشخاص وسهم صاعد
    ''.join('<circle cx="%s" cy="8" r="3.2"/><path d="M%s 12.5h7.6l1.6 9.5h-2.1l-.5 10h-2.4v-8h-1.3v8h-2.4l-.5-10h-2.1z"/>' % (x, x - 3.8) for x in (13, 22, 31))
    + '<path class="ln" stroke-width="3.2" d="M5 44L17 31L23 37L37 23"/><polygon points="32,19.5 43.5,16.5 40.5,28"/>',
    # مستند بقائمة تحقق وشارة صح
    '<g class="ln" stroke-width="2.8"><path d="M18 42H9V3H39V42H30"/><path d="M14 11.5L16 13.5L19.5 10M14 19.5L16 21.5L19.5 18M14 27.5L16 29.5L19.5 26M24 12H34M24 20H34M24 28H34"/></g>'
    '<circle cx="24" cy="41" r="6.5"/><path class="ln" stroke-width="2.4" style="stroke: var(--c)" d="M21 41L23 43L27 39"/>',
]


def ico(k):
    return '<div class="ico"><svg viewBox="0 0 48 48" aria-hidden="true">%s</svg></div>' % ICONS[k - 1]


def slide1():
    cols = ''.join('<div class="col p%d"><p class="lt">§L%d§</p><div class="band"><p class="lb">§N%d§</p></div>%s<p class="tx">§T§</p></div>' % (k, k, k, ico(k)) for k in range(1, 6))
    return '\n    <h1 class="ttl">§TTL§</h1>\n    <div class="cols">' + cols + '</div>\n  '


def slide2():
    rows = ''.join('<div class="row p%d"><div class="bar"></div><div class="cir">%s</div><p class="lb">§N%d§</p><div class="cell"><p class="lt">§L%d§</p></div><div class="rest"></div><p class="tx">§T2§</p></div>'
                   % (k, ico(k), k, k) for k in range(1, 6))
    return '\n    <h1 class="ttl">§TTL§</h1>\n    <div class="rows">' + rows + '</div>\n  '


SLIDES = [slide1(), slide2()]

# العربية تحمّل Inter أيضًا لحروف غريد اللاتينية
FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&family=Inter:wght@700&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">'}

LETTERS = {'L1': 'G', 'L2': 'R', 'L3': 'A', 'L4': 'D', 'L5': 'E'}
STR = {
    'ar': dict(LETTERS, TTL='قالب نموذج غريد لتحليل القرار',
               N1='التقدير', N2='التوصيات', N3='التقييم', N4='التطوير', N5='التقويم',
               T='هذا نص توضيحي. أدرج النص المطلوب هنا.',
               T2='هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.'),
    'en': dict(LETTERS, TTL='Decision GRADE Analysis Model PowerPoint Template',
               N1='GRADING', N2='RECOMMENDATIONS', N3='ASSESSMENT', N4='DEVELOPMENT', N5='EVALUATION',
               T='This is a sample text. Insert your desired text here.',
               T2='This is a sample text. Insert your desired text here. This is a sample text.'),
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🅰️',
    'name': 'نموذج غريد لتحليل القرار', 'nameEn': 'Decision GRADE Analysis Model',
    'description': 'شريحتان لمراحل غريد الخمس: أعمدة بالحروف والأيقونات، وصفوف أفقية بالتفاصيل',
    'descriptionEn': 'Two slides of the five GRADE steps: letter-and-icon columns, then detailed rows',
    'sections': [
        {'title': 'المراحل الخمس أعمدة', 'titleEn': 'Five Steps as Columns'},
        {'title': 'المراحل الخمس صفوفًا', 'titleEn': 'Five Steps as Rows'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والألوان الخمسة وغيّر النصوص فقط؛ الحروف G/R/A/D/E تبقى كما هي، والأيقونات رسوم SVG.',
}
