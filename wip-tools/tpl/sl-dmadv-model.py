# -*- coding: utf-8 -*-
# نموذج «نموذج DMADV»: شريحتان لمراحل التعريف والقياس والتحليل والتصميم والتحقق.
# الأولى خمسة أعمدة ملوّنة (حرف كبير، شريط اسم المرحلة، أيقونة، ثلاث نقاط)، والثانية خمسة صفوف أفقية
# (دائرة أيقونة، اسم المرحلة، خلية الحرف، نقطتان). الحروف اللاتينية المفردة D/M/A/D/V تبقى في العربية لأنها حروف النموذج.
KEY = 'sl-dmadv-model'
TITLE = {'ar': 'نموذج دي ماد في', 'en': 'DMADV Model'}
COMMENT = ('نموذج «DMADV»: كل مرحلة بلون ثابت (رمادي مزرق، أزرق، برتقالي، أخضر، رمادي) بثلاث درجات: الأساس والداكن (شريط الاسم '
           'وخلية الحرف) والفاتح (علامة النقاط). الشريحة الأولى أعمدة والثانية صفوف؛ كل الأيقونات SVG خطية بيضاء.')
VARS = '--ink: #FFFFFF; --accent: #2172B1; --bg: #FFFFFF;'
FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&family=Open+Sans:wght@700&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

# (الأساس، الداكن، الفاتح، الدائرة في الشريحة الثانية)
COLS = [('#44546B', '#364354', '#92A1B4', '#313E4E'), ('#2172B1', '#175E8C', '#AAD7F6', '#134D73'),
        ('#ED7D31', '#BE6426', '#E9BB9A', '#C35B12'), ('#72AC46', '#5A893B', '#C0DEAC', '#558132'),
        ('#A5A5A5', '#848484', '#CDCDCD', '#7C7C7C')]
LET = ['D', 'M', 'A', 'D', 'V']

_S = 'fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"'
ICONS = [
    '<svg viewBox="0 0 80 80" aria-hidden="true"><g %s><circle cx="40" cy="40" r="37"/><path d="M31 32a9 9 0 1 1 13.5 7.8c-3 1.8-4.5 3.6-4.5 7.2"/></g><circle cx="40" cy="56" r="2" fill="currentColor"/></svg>' % _S,
    '<svg viewBox="0 0 80 80" aria-hidden="true"><g %s><path d="M4 2V78H78Z"/><path d="M17 37V65H45Z"/><path d="M4 18h6M4 30h6M4 42h6M4 54h6M4 66h6M18 78v-6M30 78v-6M42 78v-6M54 78v-6M66 78v-6"/></g></svg>' % _S,
    '<svg viewBox="0 0 80 80" aria-hidden="true"><g %s><circle cx="31" cy="30" r="27"/><path d="M50 51l17 18a5 5 0 0 0 7-7L56 45"/></g></svg>' % _S,
    '<svg viewBox="0 0 80 80" aria-hidden="true"><g %s><rect x="2" y="6" width="76" height="52" rx="2"/><rect x="8" y="12" width="64" height="40"/><path d="M33 58v9M47 58v9M24 68h32"/><path d="M24 22c14-3 22 5 18 24"/><path d="M24 22h18"/><path d="M47 20l8 13-6-1-3 6z"/></g><g fill="currentColor"><rect x="20" y="18" width="7" height="7" fill="none" stroke="currentColor" stroke-width="2"/><rect x="39" y="43" width="7" height="7" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="42" cy="22" r="2.5"/></g></svg>' % (_S, ),
    '<svg viewBox="0 0 80 80" aria-hidden="true"><g %s><circle cx="56" cy="18" r="16"/><path d="M49 18l5 5 9-10"/><path d="M38 32H16L4 50v26h72V50L64 32h-2"/><path d="M4 50h20a16 9 0 0 0 32 0h20"/></g></svg>' % _S,
]

STYLE = """  .frame { color: #fff; }
  /* 1 — الأعمدة */
  .s1 .col { position: absolute; top: 55px; width: 228px; height: 610px; }
  .s1 .col .lt { position: absolute; top: 0; inset-inline-start: 0; width: 100%; height: 169px; display: grid; place-items: center; margin: 0; font-size: 112px; line-height: 1; font-weight: 700; padding-top: 4px; }
  .s1 .col .nm { position: absolute; top: 169px; inset-inline-start: 0; width: 100%; height: 84px; display: grid; place-items: center; margin: 0; font-size: 20px; font-weight: 700; letter-spacing: 0.3px; }
  .s1 .col .ic { position: absolute; top: 285px; inset-inline-start: 76px; width: 76px; height: 76px; }
  .s1 .col ul { position: absolute; top: 382px; inset-inline-start: 24px; width: 196px; margin: 0; padding: 0; list-style: none; }
  .s1 .col li { position: relative; padding-inline-start: 34px; height: 69.5px; font-size: 18.5px; line-height: 24px; }
  .s1 .col .lt, .s2 .row .cell { font-family: 'Open Sans', 'Segoe UI', Arial, sans-serif; }
  .chk { position: absolute; top: 4px; inset-inline-start: 2px; width: 18px; height: 18px; border-radius: 50%; display: grid; place-items: center; }
  .chk svg { width: 10px; height: 10px; }
  .ic svg { width: 100%; height: 100%; display: block; }
  /* 2 — الصفوف */
  .s2 .row { position: absolute; inset-inline-start: 113px; width: 1107px; height: 121px; }
  .s2 .row .bg { position: absolute; top: 0; inset-inline-start: 0; width: 339px; height: 100%; }
  .s2 .row .cell { position: absolute; top: 0; inset-inline-start: 343px; width: 157px; height: 100%; display: grid; place-items: center; font-size: 62px; font-weight: 700; padding-top: 2px; }
  .s2 .row .rt { position: absolute; top: 0; inset-inline-start: 500px; width: 607px; height: 100%; }
  .s2 .row .cir { position: absolute; top: -2px; inset-inline-start: -62px; width: 125px; height: 125px; border-radius: 50%; display: grid; place-items: center; }
  .s2 .row .cir .ic { width: 62px; height: 62px; }
  .s2 .row .nm { position: absolute; top: 45px; inset-inline-start: 85px; margin: 0; font-size: 22px; line-height: 30px; font-weight: 700; letter-spacing: 0.2px; }
  .s2 .row .pt { position: absolute; top: 37px; width: 186px; padding-inline-start: 34px; margin: 0; font-size: 18.5px; line-height: 24px; }
  .s2 .row .pa { inset-inline-start: 550px; } .s2 .row .pb { inset-inline-start: 784px; }
  html[lang="ar"] .s1 .col .nm, html[lang="ar"] .s2 .row .nm { letter-spacing: 0; font-size: 23px; }
  html[lang="ar"] .s1 .col li, html[lang="ar"] .s2 .row .pt { font-size: 19px; line-height: 26px; }"""

CHECK = '<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M2 5.2l2 2 4-4.4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def chk(c):
    return '<span class="chk" style="background:%s; color:%s">%s</span>' % (c[2], c[0], CHECK)


def col(i):
    c = COLS[i]
    return ('<div class="col" style="inset-inline-start:%dpx; background:%s">'
            '<p class="lt" lang="en">%s</p><p class="nm" style="background:%s">§NM%d§</p><span class="ic">%s</span>'
            '<ul>%s</ul></div>' % (63 + i * 231.5, c[0], LET[i], c[1], i, ICONS[i],
                                   ''.join('<li>%s§PT§</li>' % chk(c) for _ in range(3))))


def row(i):
    c = COLS[i]
    return ('<div class="row" style="top:%dpx">'
            '<div class="bg" style="background:%s"></div><div class="cell" lang="en" style="background:%s">%s</div><div class="rt" style="background:%s"></div>'
            '<span class="cir" style="background:%s"><span class="ic">%s</span></span><p class="nm">§NM%d§</p>'
            '<p class="pt pa">%s§PT§</p><p class="pt pb">%s§PT§</p></div>'
            % (55 + i * 122.5, c[0], c[1], LET[i], c[0], c[3], ICONS[i], i, chk(c), chk(c)))


SLIDES = ['\n    ' + '\n    '.join(col(i) for i in range(5)) + '\n  ',
          '\n    ' + '\n    '.join(row(i) for i in range(5)) + '\n  ']

STR = {
    'en': {'NM0': 'DEFINE', 'NM1': 'MEASURE', 'NM2': 'ANALYZE', 'NM3': 'DESIGN', 'NM4': 'VERIFY',
           'PT': 'Insert your desired text here.'},
    'ar': {'NM0': 'التعريف', 'NM1': 'القياس', 'NM2': 'التحليل', 'NM3': 'التصميم', 'NM4': 'التحقق',
           'PT': 'أدخل النص المطلوب هنا.'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'ops', 'icon': '🧭',
    'name': 'نموذج دي ماد في', 'nameEn': 'DMADV Model',
    'description': 'شريحتان لمراحل نموذج دي ماد في الخمس: التعريف والقياس والتحليل والتصميم والتحقق، بأعمدة ثم بصفوف',
    'descriptionEn': 'Two slides of the five DMADV phases (Define, Measure, Analyze, Design, Verify) as columns and rows',
    'sections': [
        {'title': 'المراحل الخمس بأعمدة', 'titleEn': 'DMADV Columns'},
        {'title': 'المراحل الخمس بصفوف', 'titleEn': 'DMADV Rows'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والألوان والأيقونات، وغيّر النصوص فقط؛ حروف المراحل D/M/A/D/V ثابتة.',
}
