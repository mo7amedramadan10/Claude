# -*- coding: utf-8 -*-
# نموذج «الحقائق والخيارات والمخاطر والمنافع (FORB)»: ثلاث شرائح بالألوان الأربعة نفسها —
# أعمدة رأسية بحرف وتسمية وأيقونة ونقاط، ثم صفوف أفقية بدائرة أيقونة وحرف ونقطتين، ثم أعمدة بنص وشريط أسهم وأيقونة.
KEY = 'sl-facts-options-risks-benefits-model'
TITLE = {'ar': 'نموذج الحقائق والخيارات والمخاطر والمنافع', 'en': 'Facts Options Risks Benefits Model'}
COMMENT = 'نموذج FORB: أربعة ألوان ثابتة (رمادي مزرق، أزرق، برتقالي، أخضر) لكل منها درجة داكنة للتسمية والحرف، أيقونات خطية بيضاء، ونقاط بعلامة صح في دائرة شفافة. ترتيب الأعمدة والأسهم ينعكس في العربية.'
VARS = '--ink: #242424; --accent: #3598DB; --bg: #FFFFFF; --f: #44546B; --fd: #333E50; --o: #3598DB; --od: #1F74AD; --r: #ED7D31; --rd: #C55B11; --b: #70AD46; --bd: #538234;'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}


def ic(body, sw=1.1):
    return '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (sw, body)


# أيقونات خطية بيضاء: مصباح، مفتاحا تبديل، رمز الإشعاع، عملات
ICONS = {
    'f': ic('<path d="M24 4v4M10 10l3 3M38 10l-3 3M4 24h4M40 24h4M10 38l3-3M38 38l-3-3"/><path d="M17 32c0-4-5-6-5-12a12 12 0 0 1 24 0c0 6-5 8-5 12z"/><path d="M18 36h12M19.5 40h9M22 44h4"/>'),
    'o': ic('<rect x="4" y="6" width="40" height="15" rx="7.5"/><circle cx="36.5" cy="13.5" r="4.5"/><rect x="4" y="27" width="40" height="15" rx="7.5"/><circle cx="11.5" cy="34.5" r="4.5"/>'),
    'r': ic('<circle cx="24" cy="26" r="3.6"/><path d="M21.4 23.4 13 9.5A18 18 0 0 0 5.6 26h13.4"/><path d="M26.6 23.4 35 9.5A18 18 0 0 1 42.4 26H29"/><path d="M21 29.6 14 41.6a18 18 0 0 0 20 0l-7-12"/>'),
    'b': ic('<ellipse cx="17" cy="8" rx="11" ry="3.6"/><path d="M6 8v4c0 2 5 3.6 11 3.6S28 14 28 12V8M6 12v4c0 2 5 3.6 11 3.6"/><path d="M8 9.8v3.6M11.5 10.6v3.6M15 11v3.6M19 11v3.6M22.5 10.6v3.6M26 9.8v3.6"/>'
           '<ellipse cx="13" cy="21" rx="10" ry="3.4"/><path d="M3 21v4c0 2 4.5 3.4 10 3.4"/>'
           '<ellipse cx="31" cy="27" rx="12" ry="3.8"/><path d="M19 27v8c0 2.1 5.4 3.8 12 3.8s12-1.7 12-3.8v-8M19 31c0 2.1 5.4 3.8 12 3.8s12-1.7 12-3.8"/><path d="M21.5 29v3.6M25 30.2v3.6M29 30.7v3.6M33 30.7v3.6M37 30.2v3.6M40.5 29v3.6M21.5 33v3.6M25 34.2v3.6M29 34.7v3.6M33 34.7v3.6M37 34.2v3.6M40.5 33v3.6"/>'),
}
KEYS = ['f', 'o', 'r', 'b']
LET = {'f': 'F', 'o': 'O', 'r': 'R', 'b': 'B'}
CHECK = '<i class="ck"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3.2 6.3 5.1 8.1 8.9 4.2" fill="none" stroke="#fff" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg></i>'
X = [63, 351, 641, 931]   # بدايات الأعمدة الأربعة


def li(tok):
    return '<li>' + CHECK + '<span>§%s§</span></li>' % tok


# ---------- الشريحة 1: أعمدة رأسية ----------
S1 = '\n    ' + ''.join(
    '<div class="col k-%s" style="inset-inline-start:%dpx"><p class="let">%s</p><h2 class="lb">§L%s§</h2><span class="ic">%s</span><ul>%s</ul></div>'
    % (k, X[i], LET[k], k.upper(), ICONS[k], li('INS') + li('INS') + li('INS')) for i, k in enumerate(KEYS)) + '\n  '

# ---------- الشريحة 2: صفوف أفقية ----------
S2 = ('\n    <h1 class="ttl">§TTL2§</h1>' + ''.join(
    '<div class="row k-%s" style="top:%dpx"><span class="cir">%s</span><h2 class="lb">§L%s§</h2><p class="let">%s</p><ul>%s</ul></div>'
    % (k, 121 + i * 134, ICONS[k], k.upper(), LET[k], li('INS2') + li('INS2')) for i, k in enumerate(KEYS)) + '\n  ')


# ---------- الشريحة 3: أعمدة بشريط أسهم ----------
def chev(i, k):
    x0 = X[i]
    p = [(x0, 372), (x0 + 287, 372), (x0 + 301, 412.5), (x0 + 287, 453), (x0, 453), (x0 + 13, 412.5)]
    return '<polygon points="%s" fill="var(--%sd)"/>' % (' '.join('%s,%s' % q for q in p), k)


S3 = ('\n    ' + ''.join(
    '<div class="top k-%s" style="inset-inline-start:%dpx"><p class="let">%s</p><p class="tx">§SMP§</p></div>'
    '<div class="bot k-%s" style="inset-inline-start:%dpx"><span class="ic">%s</span></div>'
    % (k, X[i], LET[k], k, X[i], ICONS[k]) for i, k in enumerate(KEYS))
      + '<svg class="chev" viewBox="0 0 1280 720" aria-hidden="true">' + ''.join(chev(i, k) for i, k in enumerate(KEYS)) + '</svg>'
      + ''.join('<h2 class="cl" style="inset-inline-start:%dpx">§L%s§</h2>' % (X[i] + 7, k.upper()) for i, k in enumerate(KEYS)) + '\n  ')

SLIDES = [S1, S2, S3]

STYLE = """  .k-f { --c: var(--f); --cd: var(--fd); --ck: #93A2B5; } .k-o { --c: var(--o); --cd: var(--od); --ck: #8EC2E8; }
  .k-r { --c: var(--r); --cd: var(--rd); --ck: #F5BE98; } .k-b { --c: var(--b); --cd: var(--bd); --ck: #B4D3A0; }
  .let { margin: 0; color: #fff; font-weight: 800; text-align: center; font-family: 'Open Sans', 'Segoe UI', Arial, sans-serif; }
  .lb { margin: 0; color: #fff; font-weight: 700; text-transform: uppercase; }
  .ic { display: block; color: #fff; }
  .ic svg, .cir svg { width: 100%; height: 100%; display: block; }
  ul { list-style: none; margin: 0; padding: 0; }
  li { display: flex; align-items: flex-start; gap: 13px; color: #fff; }
  .ck { flex: none; width: 19px; height: 19px; border-radius: 50%; background: var(--ck); display: grid; place-items: center; margin-top: 4px; }
  .ck svg { width: 13px; height: 13px; }
  html[lang="ar"] .frame li span, html[lang="ar"] .frame .tx { font-size-adjust: 0.47; }
  /* 1: أعمدة رأسية */
  .s1 .col { position: absolute; top: 55px; width: 287px; height: 609px; background: var(--c); }
  .s1 .let { position: absolute; top: 54px; inset-inline-start: 0; width: 100%; font-size: 112px; line-height: 1; margin-top: -20px; }
  .s1 .lb { position: absolute; top: 165px; inset-inline-start: 0; width: 100%; height: 80px; background: var(--cd); font-size: 22px; line-height: 80px; text-align: center; }
  .s1 .ic { position: absolute; top: 267px; inset-inline-start: 102px; width: 82px; height: 82px; }
  .s1 ul { position: absolute; top: 371px; inset-inline-start: 34px; width: 230px; }
  .s1 li { font-size: 18.5px; line-height: 25px; margin-bottom: 20px; }
  /* 2: صفوف أفقية */
  .s2 .ttl { position: absolute; top: 40px; inset-inline-start: 65px; margin: 0; font-size: 41px; line-height: 56px; font-weight: 400; color: var(--ink); }
  .s2 .row { position: absolute; inset-inline-start: 67px; width: 1149px; height: 132px; background: linear-gradient(90deg, var(--c) 0 364px, transparent 364px 367px, var(--cd) 367px 529px, var(--c) 529px); }
  html[dir="rtl"] .s2 .row { background: linear-gradient(270deg, var(--c) 0 364px, transparent 364px 367px, var(--cd) 367px 529px, var(--c) 529px); }
  .s2 .cir { position: absolute; top: 0; inset-inline-start: -19px; width: 132px; height: 132px; border-radius: 50%; background: var(--cd); color: #fff; padding: 27px; }
  .s2 .lb { position: absolute; top: 0; inset-inline-start: 142px; font-size: 20px; line-height: 132px; }
  .s2 .let { position: absolute; top: 0; inset-inline-start: 367px; width: 162px; font-size: 86px; line-height: 132px; }
  .s2 ul { position: absolute; top: 40px; inset-inline-start: 603px; display: flex; gap: 35px; }
  .s2 li { width: 200px; font-size: 18px; line-height: 25px; }
  .s2 li span { max-width: 155px; }
  /* 3: أعمدة بنص وشريط أسهم */
  .s3 .top { position: absolute; top: 55px; width: 287px; height: 313px; background: var(--c); }
  .s3 .bot { position: absolute; top: 457px; width: 287px; height: 203px; background: var(--c); }
  .s3 .let { position: absolute; top: 56px; inset-inline-start: 0; width: 100%; font-size: 108px; line-height: 1; }
  .s3 .tx { position: absolute; top: 198px; inset-inline-start: 20px; width: 247px; margin: 0; color: #fff; text-align: center; font-size: 18px; line-height: 25px; }
  .s3 .ic { position: absolute; top: 58px; inset-inline-start: 101px; width: 84px; height: 84px; }
  .s3 .chev { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .s3 .chev { transform: scaleX(-1); }
  .s3 .cl { position: absolute; top: 372px; width: 287px; height: 81px; line-height: 81px; text-align: center; color: #fff; font-size: 22px; font-weight: 700; margin: 0; text-transform: uppercase; }"""

STR = {
    'en': {'LF': 'Facts', 'LO': 'Options', 'LR': 'Risks', 'LB': 'Benefits',
           'INS': 'Insert your desired text here.', 'INS2': 'Insert your desired text here.',
           'TTL2': 'DRIP Marketing Model PowerPoint Template', 'SMP': 'This is a sample text. Insert your desired text here.'},
    'ar': {'LF': 'الحقائق', 'LO': 'الخيارات', 'LR': 'المخاطر', 'LB': 'المنافع',
           'INS': 'أضف النص المطلوب هنا.', 'INS2': 'أضف النص المطلوب هنا.',
           'TTL2': 'قالب نموذج التسويق بالتنقيط', 'SMP': 'هذا نص توضيحي. أضف النص المطلوب هنا.'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '⚖️',
    'name': 'الحقائق والخيارات والمخاطر والمنافع', 'nameEn': 'Facts Options Risks Benefits Model',
    'description': 'ثلاث شرائح لنموذج FORB لاتخاذ القرار: أعمدة بالنقاط، وصفوف أفقية، وأعمدة بشريط أسهم',
    'descriptionEn': 'Three FORB decision-model slides: bullet columns, horizontal rows, and columns with an arrow band',
    'sections': [
        {'title': 'أعمدة النموذج بالنقاط', 'titleEn': 'FORB Columns with Bullets'},
        {'title': 'صفوف النموذج الأفقية', 'titleEn': 'FORB Horizontal Rows'},
        {'title': 'أعمدة بشريط أسهم', 'titleEn': 'FORB Columns with Arrow Band'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ الألوان الأربعة ثابتة لكل عنصر (الصنف k-f/k-o/k-r/k-b) والحروف F وO وR وB تبقى كما هي.',
}
