# -*- coding: utf-8 -*-
# نموذج «البناء الرشيق»: ست عشرة شريحة بهوية كحلية/برتقالية/صفراء/فيروزية، وزخرفة رأس ثابتة (مثلث برتقالي وشريط رمادي متدرّج)
# في أعلى زاوية البداية، ومثلثات كحلية في زاوية النهاية السفلى. الزخارف والمخططات SVG تنعكس في العربية بالصنف fx.
import math

KEY = 'sl-lean-construction'
TITLE = {'ar': 'البناء الرشيق', 'en': 'Lean Construction'}
COMMENT = ('نموذج «البناء الرشيق»: غلاف بصورة مقصوصة مائلة، جدول المحتويات، مقدمة بدورة رباعية، أنواع الهدر الثمانية بخلايا سداسية، المبادئ، '
           'خريطة تدفق القيمة بسلّم المهلة، نظام المخطِّط الأخير، الفوائد بمدارات ونسب، الأدوات والأساليب، خارطة طريق التنفيذ، '
           'المؤشرات والمقاييس (حلقة chart-data)، دراسة الحالة، التحديات والحلول، أدوار الفريق، الملخّص، والختام.')
VARS = ('--ink: #111111; --navy: #0C1C5A; --orange: #EC9E39; --yellow: #EED145; --teal: #1283A6; --gray: #D2D6DF;'
        ' --light: #EEEEEE; --mid: #A8A8A8; --rule: #D4D4D4; --accent: #EC9E39; --bg: #FFFFFF;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

_CSS = []


def top(base, f, L):
    """أعلى صندوق السطر بحيث يقع خط الأساس الأول عند base (مقاييس Open Sans)."""
    return round(base - L / 2 - 0.388 * f, 1)


def at(sel, x, base, f, L=None, w=None, mode='start', extra=''):
    """نص مطلق: mode=start (x = بداية النص)، end (x = نهاية النص في الإنجليزية)، center (x = المنتصف وw إلزامي)."""
    L = L or round(f * 1.32)
    r = ['position:absolute', 'margin:0', 'top:%spx' % top(base, f, L), 'font-size:%spx' % f, 'line-height:%spx' % L]
    if mode == 'start':
        r.append('inset-inline-start:%spx' % x)
    elif mode == 'end':
        r += ['inset-inline-end:%spx' % (1280 - x), 'text-align:end']
    else:
        r += ['inset-inline-start:%spx' % round(x - w / 2, 1), 'text-align:center']
    if w:
        r.append('width:%spx' % w)
    if extra:
        r.append(extra)
    _CSS.append('  %s { %s; }' % (sel, '; '.join(r)))


def css(s):
    _CSS.append('  ' + s)


def rpoly(pts, r):
    """مضلّع بزوايا مدوّرة (نصف قطر r) كمسار SVG."""
    n = len(pts); d = []
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        def toward(a, b):
            l = math.hypot(b[0] - a[0], b[1] - a[1]); k = min(r, l / 2) / l
            return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        a = toward(p1, p0); b = toward(p1, p2)
        d.append(('M' if i == 0 else 'L') + '%.1f,%.1f' % a)
        d.append('Q%.1f,%.1f %.1f,%.1f' % (p1[0], p1[1], b[0], b[1]))
    return ''.join(d) + 'Z'


def hexh(cx, cy, w, h, r):  # سداسي برأسين أفقيين (يمين/يسار)
    return rpoly([(cx - w / 2, cy), (cx - w / 4, cy - h / 2), (cx + w / 4, cy - h / 2), (cx + w / 2, cy), (cx + w / 4, cy + h / 2), (cx - w / 4, cy + h / 2)], r)


def hexv(cx, cy, w, h, r):  # سداسي برأسين رأسيين (أعلى/أسفل)
    return rpoly([(cx, cy - h / 2), (cx + w / 2, cy - h / 4), (cx + w / 2, cy + h / 4), (cx, cy + h / 2), (cx - w / 2, cy + h / 4), (cx - w / 2, cy - h / 4)], r)


def full(inner, cls='fx'):
    return '<svg class="full %s" viewBox="0 0 1280 720" aria-hidden="true">%s</svg>' % (cls, inner)


def arrow_head(x, y, d, c='#A8A8A8', s=5):
    """رأس سهم مفتوح عند (x,y) باتجاه d: u/d/l/r."""
    p = {'d': (x - s, y - s, x + s, y - s), 'u': (x - s, y + s, x + s, y + s), 'r': (x - s, y - s, x - s, y + s), 'l': (x + s, y - s, x + s, y + s)}[d]
    return '<polyline points="%s,%s %s,%s %s,%s" fill="none" stroke="%s" stroke-width="1.3"/>' % (p[0], p[1], x, y, p[2], p[3], c)


def line(pts, c='#A8A8A8', w=1.3):
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (' '.join('%s,%s' % p for p in pts), c, w)


# ---------- الأيقونات (SVG مضمّن 24×24) ----------
IC = {
    'inbox': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="16.2" cy="6.3" r="4.6"/><path d="M14 6.4l1.6 1.6 3-3.1" fill="none" stroke="var(--icbg,#0C1C5A)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M4.6 9.5h6.2v1.3H5.6L4 14.6h4.2a3.8 3.8 0 0 0 7.6 0H20l-.8-1.9h1.4l1 2.3v5.5H1.4V15z"/></svg>',
    'building': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 21V9.5L22 5v16h-6.5v-5h-3v5zM4.5 11v2.2h2.2V11zm3.5 0v2.2h2.2V11zm3.5 0v2.2h2.2V11zm3.5-.6v2.2h2.2v-2.2zm3.5-.7v2.2h1.7V9.7zM4.5 14.6v2.2h2.2v-2.2zm3.5 0v2.2h2.2v-2.2zm9.5-1v2.2h2.2v-2.2z"/></svg>',
    'cal': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="15"/><path d="M3 9.5h18M7.5 2.5v4M16.5 2.5v4"/></svg>',
    'tools': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" aria-hidden="true"><path d="M4 4l9 9M3 3l1.5 1"/><path d="M13.5 13.5l6 6"/><path d="M21 6.5a3.8 3.8 0 0 1-5.2 3.5L5.4 20.4a1.4 1.4 0 0 1-2-2L13.8 8a3.8 3.8 0 0 1 4.7-5l-2.4 2.4.6 2 2 .6z" fill="currentColor" stroke="none"/></svg>',
    'excl': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="10.6" y="3" width="2.8" height="12.5" rx="1"/><circle cx="12" cy="19.5" r="1.7"/></svg>',
    'bulb': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M8.3 14.6a5 5 0 1 1 7.4 0c-.8.8-1.2 1.6-1.2 2.6h-5c0-1-.4-1.8-1.2-2.6z"/><path d="M9.6 19.3h4.8M10.4 21.3h3.2M12 2V.8M4.4 5.4l-.9-.8M19.6 5.4l.9-.8M3 11H1.8M22.2 11H21"/></svg>',
    'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M2.5 9.5L12 3l9.5 6.5V21h-19z"/><path d="M2.5 9.5L12 16l9.5-6.5M2.5 21l7-6.3M21.5 21l-7-6.3"/><path d="M6.5 12V6h11v6M9 8h6M9 10h6" /></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 3.2l2.3 3.6-1.6 1.7c.9 2.4 2.8 4.5 5.4 5.6l1.7-1.6 3.5 2.4-1.5 3.2c-.6.6-1.6.9-2.6.6-5.1-1.6-9-5.5-10.6-10.6-.3-1 0-2 .6-2.6z"/><path d="M14 6.2a4.6 4.6 0 0 1 3.8 3.8M14.4 3a7.7 7.7 0 0 1 6.6 6.6M13.6 9.3a1.6 1.6 0 0 1 1.1 1.1" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    'globe': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.5 12h19M4 7h16M4 17h16"/></svg>',
}

LOGO = ('<svg class="logo" viewBox="0 0 60 66" aria-hidden="true"><path d="M14 5C30 1 46 4 52 8c6 6 6 22 4 38-1 8-6 14-14 15-12 2-26 3-32-1C3 56 2 40 4 24 5 14 7 7 14 5z" fill="none" stroke="#fff" stroke-width="10" stroke-linejoin="round"/></svg>')

# ---------- زخرفة الرأس المشتركة ----------
HD = ('<svg class="hd" viewBox="0 0 390 335" aria-hidden="true"><polygon points="145,0 338,0 388,67 0,332 0,200" fill="url(#lcHd)"/>'
      '<polygon points="0,0 145,0 190,63 0,200" fill="#EC9E39"/></svg>')
HD_DARK = ('<svg class="hd" viewBox="0 0 390 335" aria-hidden="true"><polygon points="145,0 338,0 388,67 0,332 0,200" fill="url(#lcHdD)"/>'
           '<polygon points="0,0 145,0 190,63 0,200" fill="#EC9E39"/></svg>')
CO = '<p class="co">§CO§</p>'


def tri(cls):
    return '<div class="tri %s" aria-hidden="true"></div>' % cls


GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="lcHd" gradientUnits="userSpaceOnUse" x1="350" y1="30" x2="40" y2="330"><stop offset="0" stop-color="#D2D6DF"/><stop offset=".55" stop-color="#E6E8EE"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="lcHdD" gradientUnits="userSpaceOnUse" x1="350" y1="30" x2="40" y2="330"><stop offset="0" stop-color="#0A1445"/><stop offset="1" stop-color="#0C1C5A"/></linearGradient>'
               '<linearGradient id="lcTop" gradientUnits="userSpaceOnUse" x1="720" y1="0" x2="150" y2="470"><stop offset="0" stop-color="#D2D6DF"/><stop offset=".45" stop-color="#E3E5EB"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="lcBot" gradientUnits="userSpaceOnUse" x1="720" y1="540" x2="420" y2="720"><stop offset="0" stop-color="#D2D6DF"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="lcSlV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B8BDCC" stop-opacity="0"/><stop offset=".3" stop-color="#B8BDCC" stop-opacity=".9"/><stop offset=".6" stop-color="#C9CDD8" stop-opacity=".6"/><stop offset="1" stop-color="#E4E6EC" stop-opacity="0"/></linearGradient>'
               '</defs>')

# ---------- الأنماط المشتركة ----------
css('.full { position: absolute; inset: 0; width: 1280px; height: 720px; }')
css('html[dir="rtl"] .fx { transform: scaleX(-1); }')
css('html[lang="ar"] .frame * { letter-spacing: 0 !important; }')
css('.hd { position: absolute; top: 0; inset-inline-start: 0; width: 390px; height: 335px; }')
css('html[dir="rtl"] .hd { transform: scaleX(-1); }')
css('.tri { position: absolute; bottom: 0; inset-inline-end: 0; clip-path: polygon(100% 0, 100% 100%, 0 100%); background: var(--navy); }')
css('html[dir="rtl"] .tri { clip-path: polygon(0 0, 100% 100%, 0 100%); }')
css('.tri.t1 { width: 235px; height: 165px; } .tri.t2 { width: 255px; height: 220px; } .tri.t3 { width: 340px; height: 295px; }')
css('.tri.or { background: var(--orange); }')
at('.co', 112, 170, 15, 20, extra='letter-spacing: 2.6px; color: #222; white-space: nowrap')
at('.ttl', 110, 235, 50, 57, extra='font-weight: 700; color: var(--navy); letter-spacing: -0.6px; white-space: nowrap')
css('html[lang="ar"] .ttl { font-weight: 800; }')
at('.lead', 110, 387, 22, 29, w=330, extra='color: var(--ink)')
css('.ic { position: absolute; display: block; }')
css('.num { position: absolute; display: grid; place-items: center; color: #fff; font-size: 24px; }')
css('.hdg { font-weight: 700; color: var(--ink); }')
css('html[lang="ar"] .hdg { font-weight: 800; }')
css('bdi { unicode-bidi: isolate; }')

# ============ 1) الغلاف ============
css('.s1 .ph { position: absolute; top: 138px; inset-inline-start: 495px; width: 785px; height: 455px; object-fit: cover;'
    ' clip-path: polygon(125px 0, 727px 0, 785px 112px, 785px 375px, 373px 375px, 257px 454px, 0 94px); }')
css('html[dir="rtl"] .s1 .ph { transform: scaleX(-1); }')
at('.s1 h1', 110, 373, 54, 67, extra='font-weight: 700; color: var(--navy); letter-spacing: 0.2px')
css('html[lang="ar"] .s1 h1 { font-weight: 800; font-size: 64px; }')
at('.s1 .sub', 112, 507, 29, 36, extra='font-weight: 400; color: var(--orange); letter-spacing: 3.3px')
css('.s1 .logo, .s16 .logo { position: absolute; width: 58px; height: 64px; }')
css('.s1 .logo { top: 553px; inset-inline-start: 911px; }')
at('.s1 .lg', 997, 583, 15, 19, extra='color: #fff; letter-spacing: 2.4px; white-space: nowrap')
S1 = (full('<polygon points="258,0 767,0 0,565 0,352 335,112" fill="url(#lcTop)"/>'
           '<polygon points="0,0 258,0 335,112 0,352" fill="#EC9E39"/>'
           '<polygon points="665,497 737,597 575,720 360,720" fill="url(#lcBot)"/>')
      + '<img class="ph" src="/templates/freeform/sl-lean-construction/assets/cover-rail.jpg" alt="§ALT1§">'
      + full('<polygon points="880,513 1280,513 1280,720 595,720" fill="#0C1C5A"/>')
      + '<h1>§T1A§<br>§T1B§</h1><p class="sub">§T1S§</p>' + LOGO + '<p class="lg">§LOGO1§<br>§LOGO2§</p>')

# ============ 2) جدول المحتويات ============
at('.s2 .ttl', 110, 245, 58, 72)
at('.s2 .toc', 562, 186, 34, 44, extra='color: var(--ink); white-space: nowrap')
css('.s2 .rule { position: absolute; inset-inline-start: 562px; width: 576px; height: 1px; background: var(--rule); }')
css('.s2 .dot { position: absolute; inset-inline-start: 1061px; width: 62px; height: 62px; border-radius: 50%; background: var(--orange); color: #fff; display: grid; place-items: center; font-size: 21px; }')
S2 = [HD, CO, '<h1 class="ttl">§T2A§<br>§T2B§</h1>', '<p class="lead">§LEAD§</p>']
for i in range(6):
    S2.append('<p class="toc toc%d">§TOC%d§</p>' % (i + 1, i + 1))
    css('.s2 .toc%d { top: %spx; }' % (i + 1, top(186 + 75.2 * i, 34, 44)))
    S2.append('<span class="dot" style="top:%spx">§N%d§</span>' % (round(142 + 74.8 * i), i + 1))
    if i < 5:
        S2.append('<span class="rule" style="top:%spx"></span>' % round(209 + 75.6 * i))
S2.append(tri('t1'))
S2 = ''.join(S2)

# ============ 3) المقدمة ============
css('.s3 .ph { position: absolute; top: 337px; inset-inline-start: 113px; width: 293px; height: 383px; object-fit: cover; }')
css('html[dir="rtl"] .s3 .ph { transform: scaleX(-1); }')
css('.s3 .box { position: absolute; top: 512px; inset-inline-start: 274px; width: 306px; height: 135px; background: #fff; }')
at('.s3 .boxt', 297, 560, 20, 26, w=280, extra='color: var(--ink)')
at('.s3 .h1', 884, 145, 20, 26, extra='white-space: nowrap'); at('.s3 .p1', 884, 180, 18, 23, w=170)
at('.s3 .h2', 1039, 382, 20, 26, extra='white-space: nowrap'); at('.s3 .p2', 1039, 418, 18, 23, w=170)
at('.s3 .h3', 884, 578, 20, 26, extra='white-space: nowrap'); at('.s3 .p3', 884, 614, 18, 23, w=170)
at('.s3 .h4', 607, 382, 20, 26, mode='end', extra='white-space: nowrap'); at('.s3 .p4', 607, 418, 18, 23, w=170, mode='end')
NODES3 = [(829, 247, '#0C1C5A'), (978, 374, '#EC9E39'), (829, 535, '#1283A6'), (681, 374, '#A8A8A8')]
S3 = (HD + CO + '<h1 class="ttl">§T3A§<br>§T3B§</h1>'
      + '<img class="ph" src="/templates/freeform/sl-lean-construction/assets/intro-roof.jpg" alt="§ALT3§">'
      + '<div class="box"></div><p class="boxt">§LEAD§</p>'
      + full('<circle cx="829" cy="391" r="144" fill="none" stroke="#D5D8E0" stroke-width="3" stroke-dasharray="11 8"/>'
             + ''.join('<circle cx="%d" cy="%d" r="33" fill="%s"/>' % n for n in NODES3))
      + ''.join('<span class="num" style="top:%dpx; inset-inline-start:%dpx; width:66px; height:66px">%d</span>' % (n[1] - 33, n[0] - 33, i + 1) for i, n in enumerate(NODES3))
      + ''.join('<p class="hdg h%d">§HH§</p><p class="p%d">§PSHORT§</p>' % (i, i) for i in range(1, 5)))

# ============ 4) أنواع الهدر الثمانية ============
at('.s4 .lead', 110, 387, 22, 29, w=400)
HEX4 = [('DEF', 655, 232, '#0C1C5A', 1), ('WAI', 884, 121, '#EED145', 0), ('NUT', 1113, 232, '#D2D6DF', 0), ('OVP', 884, 371, '#EC9E39', 0),
        ('TRN', 655, 497, '#EED145', 0), ('INV', 1113, 497, '#0C1C5A', 1), ('EXP', 884, 623, '#D2D6DF', 0), ('MOT', 427, 628, '#EC9E39', 0)]
css('.s4 .hx { position: absolute; width: 210px; text-align: center; color: var(--ink); }')
css('.s4 .hx.w { color: #fff; } .s4 .hx h2 { margin: 0; height: 50px; display: flex; align-items: center; justify-content: center; font-size: 20px; line-height: 25px; font-weight: 700; }')
css('html[lang="ar"] .s4 .hx h2 { font-weight: 800; }')
css('.s4 .hx p { margin: 0; position: absolute; top: 75px; width: 100%; font-size: 17px; line-height: 23px; }')
S4 = (HD + CO + '<h1 class="ttl">§T4A§<br>§T4B§</h1><p class="lead">§LEAD§</p>'
      + full(''.join('<path d="%s" fill="%s"/>' % (hexh(cx, cy, 252, 228, 40), c) for _, cx, cy, c, _ in HEX4))
      + ''.join('<div class="hx%s" style="top:%dpx; inset-inline-start:%dpx"><h2>§W_%s§</h2><p>§PSHORT2§</p></div>'
                % (' w' if wh else '', cy - (75 if k == 'MOT' else 67), cx - 105, k) for k, cx, cy, _, wh in HEX4))

# ============ 5) المبادئ ============
HEX5 = [(694, 278, '#0C1C5A', 1), (881, 278, '#EC9E39', 1), (1070, 278, '#EED145', 0),
        (594, 431, '#EED145', 0), (789, 431, '#EC9E39', 1), (977, 431, '#0C1C5A', 1)]
css('.s5 .hv { position: absolute; width: 140px; height: 60px; display: flex; align-items: center; justify-content: center; text-align: center;'
    ' font-size: 20px; line-height: 25px; font-weight: 700; color: var(--ink); margin: 0; }')
css('html[lang="ar"] .s5 .hv { font-weight: 800; } .s5 .hv.w { color: #fff; }')
css('.s5 .tx { position: absolute; width: 190px; margin: 0; text-align: center; font-size: 18px; line-height: 23px; color: var(--ink); }')
S5 = [HD, CO, '<h1 class="ttl">§T5A§<br>§T5B§</h1>', '<p class="lead">§LEAD§</p>']
lines5 = ''
for i, (cx, cy, c, wh) in enumerate(HEX5):
    S5.append('<p class="hv%s" style="top:%dpx; inset-inline-start:%dpx">§HH2§</p>' % (' w' if wh else '', cy - 30, cx - 70))
    if i < 3:
        lines5 += line([(cx, 145), (cx, 183)], '#CFCFCF', 1.2)
        S5.append('<p class="tx" style="top:%spx; inset-inline-start:%dpx">§PSHORT2§</p>' % (top(98, 18, 23), cx - 95))
    else:
        lines5 += line([(cx, 528), (cx, 567)], '#CFCFCF', 1.2)
        S5.append('<p class="tx" style="top:%spx; inset-inline-start:%dpx">§PSHORT2§</p>' % (top(604, 18, 23), cx - 95))
S5.insert(4, full(''.join('<path d="%s" fill="%s"/>' % (hexv(cx, cy, 156, 174, 26), c) for cx, cy, c, _ in HEX5) + lines5))
S5.append(tri('t2'))
S5 = ''.join(S5)


# ============ 6) خريطة تدفق القيمة ============
def house(x, y):  # مستودع: سقف مثلث + جسم، مع خطين وصناديق بيضاء
    g = '<polygon points="%d,%d %d,%d %d,%d %d,%d %d,%d" fill="#0C1C5A"/>' % (x, y + 23, x + 45, y, x + 90, y + 23, x + 90, y + 113, x, y + 113)
    g += '<rect x="%d" y="%d" width="56" height="3" fill="#fff"/><rect x="%d" y="%d" width="56" height="3" fill="#fff"/>' % (x + 17, y + 43, x + 17, y + 52)
    for bx, by in ((45, 62), (59, 62), (30, 76), (45, 76), (59, 76)):
        g += '<rect x="%d" y="%d" width="12.5" height="12" fill="#fff"/>' % (x + bx, y + by)
    return g


def truck(x, y, face_left):
    g = ('<g transform="translate(%d %d)%s"><rect x="0" y="0" width="26" height="15" fill="#111"/>'
         '<path d="M27 4h7l5 6v5H27z" fill="#111"/><circle cx="7" cy="17.5" r="3.6" fill="#111" stroke="#fff" stroke-width="1.4"/>'
         '<circle cx="31" cy="17.5" r="3.6" fill="#111" stroke="#fff" stroke-width="1.4"/></g>')
    return g % (x, y, ' translate(39 0) scale(-1 1)' if face_left else '')


VSM = (line([(1108, 314), (1108, 291), (156, 291), (156, 309)]) + arrow_head(156, 310, 'd')
       + truck(459, 278, True)
       + house(111, 310) + house(512, 310)
       + '<rect x="308" y="310" width="117" height="95" fill="#EC9E39"/><rect x="308" y="405" width="117" height="20" fill="#EED145"/>'
       + '<rect x="356" y="342" width="56" height="3" fill="#fff"/><rect x="356" y="350" width="56" height="3" fill="#fff"/>'
       + ''.join('<rect x="%d" y="%d" width="12.5" height="12" fill="#fff"/>' % p for p in ((384, 361), (399, 361), (369, 375), (384, 375), (399, 375)))
       + line([(210, 360), (300, 360)]) + line([(436, 360), (505, 360)])
       + ''.join(line([(cx - 7, 349), (cx + 8, 365), (cx - 7, 381)], '#111', 3) for cx in (641, 834, 1017))
       + ''.join('<rect x="%d" y="314" width="124" height="127" fill="#EEEEEE"/><rect x="%d" y="441" width="124" height="19" fill="#1283A6"/>' % (x, x) for x in (685, 866, 1046))
       + line([(557, 465), (557, 512), (747, 512), (747, 463)]) + arrow_head(747, 462, 'u')
       + truck(630, 500, False)
       + '<rect x="111" y="534" width="830" height="113" fill="#EEEEEE"/>'
       + line([(132, 587), (267, 587), (267, 625), (400, 625), (400, 587), (535, 587), (535, 625), (669, 625), (669, 587), (805, 587), (805, 625), (940, 625)], '#0C1C5A', 1.5)
       + '<rect x="941" y="521" width="228" height="67" fill="#1283A6"/><rect x="941" y="588" width="228" height="67" fill="#0C1C5A"/>')
css('.s6 .lb { font-weight: 700; color: var(--ink); white-space: nowrap; }')
css('html[lang="ar"] .s6 .lb { font-weight: 800; }')
for cls, cx in (('l1', 156), ('l2', 367), ('l3', 557)):
    at('.s6 .' + cls, cx, 453, 18, 24, w=170, mode='center')
for cls, cx in (('pa', 747), ('pb', 928), ('pc', 1108)):
    at('.s6 .' + cls, cx, 384, 18, 24, w=124, mode='center')
at('.s6 .c1', 256, 391, 15, 19, w=90, mode='center'); at('.s6 .c2', 470, 391, 15, 19, w=72, mode='center')
at('.s6 .lt', 128, 560, 18, 24)
for i, cx in enumerate((199, 333, 467, 602, 737, 872)):
    at('.s6 .lv%d' % i, cx, 612, 15, 20, w=130, mode='center')
at('.s6 .bx1', 1055, 549, 15, 20, w=228, mode='center', extra='color: #fff')
at('.s6 .bx1b', 1055, 570, 18, 22, w=228, mode='center', extra='color: #fff; font-weight: 700')
at('.s6 .bx2', 1055, 616, 15, 20, w=228, mode='center', extra='color: #fff')
at('.s6 .bx2b', 1055, 637, 18, 22, w=228, mode='center', extra='color: #fff; font-weight: 700')
S6 = (HD + CO + '<h1 class="ttl">§T6§</h1>' + full(VSM)
      + '<p class="lb l1">§V_CUS§</p><p class="lb l2">§V_PRC§</p><p class="lb l3">§V_SUP§</p>'
      + '<p class="lb pa">§V_PA§</p><p class="lb pb">§V_PB§</p><p class="lb pc">§V_SH§</p>'
      + '<p class="c1">§ITH§</p><p class="c2">§ITH§</p><p class="lb lt">§V_LTL§</p>'
      + ''.join('<p class="lv%d">§V_L%d§</p>' % (i, i) for i in range(6))
      + '<p class="bx1">§V_PLT§</p><p class="bx1b">§V_PLTV§</p><p class="bx2">§V_PT§</p><p class="bx2b">§V_PTV§</p>')

# ============ 7) نظام المخطِّط الأخير ============
css('.s7 .band { position: absolute; top: 262px; inset-inline-start: 0; width: 1280px; height: 150px; background: var(--navy); }')
at('.s7 .intro', 801, 170, 22, 29, w=330, extra='color: var(--ink)')
css('.s7 .bx { position: absolute; margin: 0; display: grid; place-items: center; text-align: center; font-size: 20px; line-height: 25px; font-weight: 700; color: var(--ink); }')
css('html[lang="ar"] .s7 .bx { font-weight: 800; } .s7 .bx.w { color: #fff; }')
css('.s7 .b1 { top: 276px; inset-inline-start: 111px; width: 249px; height: 53px; background: var(--yellow); }')
css('.s7 .b2 { top: 343px; inset-inline-start: 269px; width: 250px; height: 53px; background: var(--orange); }')
css('.s7 .b3 { top: 429px; inset-inline-start: 418px; width: 250px; height: 53px; background: var(--gray); }')
css('.s7 .b4 { top: 504px; inset-inline-start: 418px; width: 177px; height: 139px; background: var(--navy); }')
css('.s7 .b5 { top: 506px; inset-inline-start: 640px; width: 250px; height: 53px; background: var(--teal); }')
css('.s7 .b6 { top: 589px; inset-inline-start: 640px; width: 250px; height: 53px; background: var(--mid); }')
at('.s7 .t1', 436, 298, 17, 23, w=300, extra='color: #fff'); at('.s7 .t2', 593, 365, 17, 23, w=300, extra='color: #fff')
at('.s7 .t3', 735, 451, 17, 23, w=300); at('.s7 .t5', 917, 528, 17, 23, w=300); at('.s7 .t6', 917, 611, 17, 23, w=300)
css('.s7 .lv { font-weight: 700; white-space: nowrap; color: var(--ink); } html[lang="ar"] .s7 .lv { font-weight: 800; }')
at('.s7 .lv1', 113, 393, 20, 26, extra='color: #fff')
at('.s7 .lv2', 401, 463, 20, 26, mode='end'); at('.s7 .lv3', 401, 533, 20, 26, mode='end'); at('.s7 .lv4', 401, 608, 20, 26, mode='end')
LP = (line([(360, 302), (395, 302), (395, 341)]) + arrow_head(395, 342, 'd')
      + line([(519, 369), (544, 369), (544, 427)]) + arrow_head(544, 428, 'd')
      + line([(668, 456), (697, 456), (697, 502)]) + arrow_head(697, 503, 'd')
      + line([(507, 503), (507, 484)]) + arrow_head(507, 483, 'u')
      + line([(595, 533), (638, 533)]) + arrow_head(639, 533, 'r')
      + line([(765, 559), (765, 588)]) + arrow_head(765, 589, 'd')
      + line([(640, 612), (597, 612)]) + arrow_head(596, 612, 'l'))
S7 = ('<div class="band"></div>' + HD + CO + '<h1 class="ttl">§T7§</h1><p class="intro">§LEAD§</p>' + full(LP)
      + '<p class="bx b1">§LP1§</p><p class="bx b2">§LP2§</p><p class="bx b3">§LP3§</p><p class="bx w b4">§LP4§</p>'
      + '<p class="bx w b5">§LP5§</p><p class="bx w b6">§LP6§</p>'
      + '<p class="t1">§PMED§</p><p class="t2">§PMED§</p><p class="t3">§PMED§</p><p class="t5">§PMED§</p><p class="t6">§PMED§</p>'
      + '<p class="lv lv1">§LV1§</p><p class="lv lv2">§LV2§</p><p class="lv lv3">§LV3§</p><p class="lv lv4">§LV4§</p>')

# ============ 8) الفوائد ============
at('.s8 .lead', 110, 346, 22, 29, w=330)
css('.s8 .bar { position: absolute; inset-inline-start: 0; width: 436px; height: 96px; }')
css('.s8 .bar.y { top: 424px; background: var(--yellow); } .s8 .bar.o { top: 533px; background: var(--orange); }')
css('.s8 .pc { position: absolute; inset-inline-start: 108px; margin: 0; font-size: 42px; line-height: 50px; font-weight: 700; color: var(--navy); }')
css('.s8 .pc sup { font-size: 24px; vertical-align: 18px; line-height: 0; }')
css('.s8 .pt { position: absolute; inset-inline-start: 242px; margin: 0; font-size: 17px; line-height: 23px; color: var(--ink); width: 170px; }')
ORB = [(837, 168, 53, '#0C1C5A', 4, '#fff'), (996, 270, 36, '#EC9E39', 1, '#fff'), (707, 472, 48, '#EED145', 3, '#111'), (961, 553, 41, '#1283A6', 2, '#fff')]
at('.s8 .h4', 756, 145, 20, 26, mode='end', extra='white-space: nowrap'); at('.s8 .p4', 756, 182, 18, 23, w=170, mode='end')
at('.s8 .h1', 1053, 275, 20, 26, extra='white-space: nowrap'); at('.s8 .p1', 1053, 312, 18, 23, w=170)
at('.s8 .h3', 625, 465, 20, 26, mode='end', extra='white-space: nowrap'); at('.s8 .p3', 625, 502, 18, 23, w=170, mode='end')
at('.s8 .h2', 1025, 538, 20, 26, extra='white-space: nowrap'); at('.s8 .p2', 1025, 575, 18, 23, w=170)
css('.s8 .cic { position: absolute; top: 334px; inset-inline-start: 858px; width: 72px; height: 66px; color: #fff; --icbg: #0C1C5A; }')
S8 = (CO + '<h1 class="ttl">§T8A§<br>§T8B§</h1><p class="lead">§LEAD2§</p>'
      + '<div class="bar y"></div><div class="bar o"></div>'
      + '<p class="pc" style="top:%spx"><bdi dir="ltr">45<sup>%%</sup></bdi></p>' % top(488, 42, 50)
      + '<p class="pc" style="top:%spx"><bdi dir="ltr">75<sup>%%</sup></bdi></p>' % top(597, 42, 50)
      + '<p class="pt" style="top:%spx">§PSHORT2§</p>' % top(467, 17, 23)
      + '<p class="pt" style="top:%spx">§PSHORT2§</p>' % top(577, 17, 23)
      + full('<circle cx="894" cy="368" r="138" fill="none" stroke="#E3E3E3" stroke-width="1.2"/><circle cx="894" cy="368" r="206" fill="none" stroke="#E3E3E3" stroke-width="1.2"/>'
             '<circle cx="894" cy="368" r="77" fill="#0C1C5A"/>' + ''.join('<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % o[:4] for o in ORB))
      + '<span class="ic cic">' + IC['inbox'] + '</span>'
      + ''.join('<span class="num" style="top:%dpx; inset-inline-start:%dpx; width:%dpx; height:%dpx; color:%s; font-size:%dpx">%d</span>'
                % (cy - r, cx - r, 2 * r, 2 * r, tc, 30 if r > 45 else 28, n) for cx, cy, r, _, n, tc in ORB)
      + ''.join('<p class="hdg h%d">§HH§</p><p class="p%d">§PSHORT§</p>' % (i, i) for i in range(1, 5)))

# ============ 9) الأدوات والأساليب ============
css('.s9 .card { position: absolute; height: 114px; background: #fff; box-shadow: 0 6px 10px rgb(40 50 90 / .14); }')
css('.s9 .hxi { position: absolute; width: 44px; height: 44px; color: #fff; }')
at('.s9 .hdg', 0, 0, 20, 26)
css('.s9 .hdg, .s9 .cp { white-space: nowrap; }')
at('.s9 .cp', 0, 0, 17, 23, extra='color: var(--ink)')
CARDS9 = [(790, 97, 402, 712, '#0C1C5A', 'building', 864), (660, 248, 434, 582, '#EC9E39', 'cal', 735),
          (515, 393, 469, 433, '#EED145', 'inbox', 593), (330, 545, 448, 246, '#1283A6', 'tools', 406)]
S9 = [full('<polygon points="0,0 985,0 169,720 0,720" fill="#EEEEEE"/>'), HD, CO, '<h1 class="ttl">§T9A§<br>§T9B§</h1>', '<p class="lead">§LEAD§</p>', tri('t3')]
S9 += ['<div class="card" style="top:%dpx; inset-inline-start:%dpx; width:%dpx"></div>' % (y, x, w) for x, y, w, *_ in CARDS9]
S9.append(full(''.join('<path d="%s" fill="%s"/>' % (hexh(hx + 66, y + 57, 132, 118, 22), c) for x, y, w, hx, c, *_ in CARDS9)))
for i, (x, y, w, hx, c, icn, tx) in enumerate(CARDS9):
    S9.append('<p class="hdg" style="top:%spx; inset-inline-start:%dpx">§HH§</p>' % (top(y + 41, 20, 26), tx))
    S9.append('<p class="cp" style="top:%spx; inset-inline-start:%dpx">§PMED§</p>' % (top(y + 73, 17, 23), tx + 4))
    S9.append('<span class="ic hxi" style="top:%dpx; inset-inline-start:%dpx%s">%s</span>' % (y + 35, hx + 44, '; --icbg:#EED145' if icn == 'inbox' else '', IC[icn]))
S9 = ''.join(S9)

# ============ 10) خارطة طريق التنفيذ ============
css('.s10 .rb { position: absolute; margin: 0; display: grid; place-items: center; text-align: center; font-size: 18px; line-height: 23px; color: var(--ink); padding: 0 12px; }')
css('.s10 .rb.w { color: #fff; }')
css('.s10 .fade { position: absolute; top: 335px; inset-inline-start: 358px; width: 810px; height: 255px; background: linear-gradient(#FFFFFF, #F1F1F1); }')
css('.s10 .arw { clip-path: polygon(0 0, 336px 0, 100% 50%, 336px 100%, 0 100%); padding-inline-end: 40px; }')
css('html[dir="rtl"] .s10 .arw { clip-path: polygon(100% 0, 39px 0, 0 50%, 39px 100%, 100% 100%); }')
at('.s10 .mo', 0, 625, 18, 24, w=250, extra='letter-spacing: 4px; color: var(--ink)')
RB10 = [(111, 284, 206, 148, '#EEEEEE', 0, 'PLONG'), (111, 443, 206, 61, '#EEEEEE', 0, 'ITH'), (111, 511, 206, 61, '#0C1C5A', 1, 'ITH'),
        (606, 281, 177, 151, '#EC9E39', 0, 'ITH'), (793, 281, 375, 151, '#D2D6DF', 0, 'ITH'),
        (418, 443, 207, 61, '#EED145', 0, 'ITH'), (639, 443, 182, 61, '#EED145', 0, 'ITH'), (834, 443, 144, 129, '#1283A6', 1, 'ITH'),
        (334, 511, 206, 61, '#0C1C5A', 1, 'ITH'), (557, 511, 264, 61, '#0C1C5A', 1, 'ITH')]
S10 = [HD, CO, '<h1 class="ttl">§T10§</h1>', '<div class="fade"></div>']
for i, (x, y, w, h, c, wh, k) in enumerate(RB10):
    S10.append('<p class="rb%s%s" style="top:%dpx; inset-inline-start:%dpx; width:%dpx; height:%dpx; background:%s">§%s§</p>'
               % (' w' if wh else '', ' arw' if i == 4 else '', y, x, w, h, c, k))
S10.append(full(line([(358, 588), (606, 588)], '#0C1C5A', 3) + line([(639, 588), (887, 588)], '#0C1C5A', 3) + line([(920, 588), (1182, 588)], '#0C1C5A', 3)
                + line([(1170, 579), (1183, 588), (1170, 597)], '#0C1C5A', 3)))
for i, cx in enumerate((482, 762, 1043)):
    S10.append('<p class="mo" style="inset-inline-start:%dpx">§MONTH§ %d</p>' % (cx - 125, i + 1))
S10 = ''.join(S10)

# ============ 11) المؤشرات والمقاييس ============
css('html[lang="ar"] .s11 .ttl { font-size: 44px; }')
css('.s11 .side { position: absolute; top: 0; inset-inline-end: 0; width: 338px; height: 720px; background: var(--navy); }')
css('.s11 .ring { position: absolute; inset-inline-start: 1025px; width: 124px; height: 124px; border-radius: 50%; border: 3px solid; display: grid; place-items: center; color: #fff; font-size: 31px; font-weight: 700; }')
css('.s11 .rl { position: absolute; inset-inline-start: 990px; width: 200px; margin: 0; text-align: center; color: #fff; font-size: 18px; line-height: 24px; }')
css('.s11 .donut { position: absolute; top: 287px; inset-inline-start: 111px; width: 308px; height: 308px; }')
at('.s11 .pv', 265, 427, 18, 24, w=260, mode='center', extra='letter-spacing: 2.6px; color: #A0A0A0')
at('.s11 .pvv', 265, 467, 22, 28, w=260, mode='center', extra='font-weight: 700; color: var(--ink)')
css('.s11 .kc { position: absolute; height: 150px; background: linear-gradient(#F1F1F1, #FFFFFF 85%); }')
css('.s11 .tag { position: absolute; width: 47px; height: 52px; clip-path: polygon(0 0, 100% 0, 100% 78%, 50% 100%, 0 78%); }')
css('.s11 .kt { position: absolute; margin: 0; font-size: 18px; line-height: 24px; font-weight: 700; white-space: nowrap; }')
css('.s11 .kl { position: absolute; margin: 0; font-size: 15px; line-height: 20px; color: var(--ink); white-space: nowrap; }')
css('.s11 .kv { position: absolute; margin: 0; font-size: 19px; line-height: 24px; font-weight: 700; color: var(--ink); white-space: nowrap; }')
S11 = [HD, CO, '<h1 class="ttl">§T11§</h1>', '<div class="side"></div>']
for i, (cy, c, v, k) in enumerate(((157, '#EED145', '365', 'K_PD'), (339, '#EC9E39', '20', 'K_PE'), (520, '#1283A6', '86%', 'K_CO'))):
    S11.append('<div class="ring" style="top:%dpx; border-color:%s"><bdi dir="ltr">%s</bdi></div>' % (cy - 62, c, v))
    S11.append('<p class="rl" style="top:%spx">§%s§</p>' % (top((252, 434, 614)[i], 18, 24), k))
S11.append('<svg class="donut" id="lc-donut" viewBox="0 0 308 308" aria-hidden="true"></svg><p class="pv">§K_PV§</p><p class="pvv"><bdi dir="ltr">$623,843,465</bdi></p>')
CARDS11 = [(565, 100, 355, '#1283A6', 'K_AP', [(580, 'K_CI', '$132,000'), (757, 'K_SI', '§K_22H§')]),
           (565, 294, 355, '#EC9E39', 'K_PN', [(580, 'K_CI', '$132,000'), (757, 'K_SI', '§K_46H§')]),
           (489, 486, 431, '#0C1C5A', 'K_PF', [(512, 'K_EAC', '$132,000'), (650, 'K_ETC', '$132,000'), (789, 'K_ETC', '$2,432,000')])]
for x, y, w, c, tk, cols in CARDS11:
    S11.append('<div class="kc" style="top:%dpx; inset-inline-start:%dpx; width:%dpx"></div>' % (y, x, w))
    S11.append('<div class="tag" style="top:%dpx; inset-inline-start:862px; background:%s"></div>' % (y - 22, c))
    S11.append('<p class="kt" style="top:%spx; inset-inline-start:%dpx; color:%s">§%s§</p>' % (top(y + 34, 18, 24), cols[0][0], c, tk))
    for cx, lk, v in cols:
        S11.append('<p class="kl" style="top:%spx; inset-inline-start:%dpx">§%s§</p>' % (top(y + 93, 15, 20), cx + (2 if cx == 757 else 0), lk))
        S11.append('<p class="kv" style="top:%spx; inset-inline-start:%dpx">%s</p>' % (top(y + 130, 19, 24), cx, v if v.startswith('§') else '<bdi dir="ltr">%s</bdi>' % v))
S11 = ''.join(S11)

# ============ 12) دراسة الحالة ============
css('.s12 .pane { position: absolute; top: 0; inset-inline-start: 0; width: 489px; height: 720px; background: var(--navy); }')
css('.s12 .co { color: var(--orange); } .s12 .ttl { color: #fff; }')
css('.s12 .q { position: absolute; top: 346px; inset-inline-start: 110px; width: 52px; height: 40px; color: #5B7BEA; }')
css('html[dir="rtl"] .s12 .q { transform: scaleX(-1); }')
at('.s12 .qt', 151, 392, 22, 29, w=290, extra='color: #fff')
css('.s12 .cc { position: absolute; width: 68px; height: 68px; border-radius: 50%; }')
css('.s12 .ul { position: absolute; margin: 0; padding-inline-start: 30px; font-size: 17px; line-height: 23px; color: var(--ink); } .s12 .ul li { margin-bottom: 11.5px; }')
css('.s12 .ul li::marker { font-size: 14px; }')
css('.s12 .big { position: absolute; margin: 0; font-size: 29px; line-height: 34px; font-weight: 700; color: var(--teal); }')
css('.s12 .big sup { font-size: 17px; vertical-align: 12px; line-height: 0; }')
at('.s12 .bi', 0, 0, 17, 23, w=170, extra='color: var(--ink)')
S12 = ['<div class="pane"></div>', HD_DARK, CO, '<h1 class="ttl">§T12A§<br>§T12B§</h1>',
       '<svg class="q" viewBox="0 0 52 40" fill="currentColor" aria-hidden="true"><path d="M2 40V22C2 10 8 3 19 0l2 5c-6 2-9 6-9.5 12H22v23zM30 40V22c0-12 6-19 17-22l2 5c-6 2-9 6-9.5 12H50v23z"/></svg>',
       '<p class="qt">§LEAD§</p>']
for cx, cy, c in ((553, 123, '#0C1C5A'), (908, 123, '#EED145'), (553, 391, '#EC9E39'), (908, 391, '#1283A6')):
    S12.append('<span class="cc" style="top:%dpx; inset-inline-start:%dpx; background:%s"></span>' % (cy - 34, cx - 34, c))
for x, b, k in ((609, 130, 'C_ABT'), (972, 130, 'C_KI'), (609, 395, 'C_CH'), (972, 395, 'C_BI')):
    S12.append('<p class="hdg" style="position:absolute; margin:0; top:%spx; inset-inline-start:%dpx; font-size:20px; line-height:26px; white-space:nowrap">§%s§</p>' % (top(b, 20, 26), x, k))
S12.append('<p class="bi" style="top:%spx; inset-inline-start:609px; width:218px">§C_ABTP§</p>' % top(175, 17, 23))
S12.append('<p class="bi" style="top:%spx; inset-inline-start:972px; width:225px">§PMED2§</p>' % top(175, 17, 23))
S12.append('<p class="bi" style="top:%spx; inset-inline-start:609px; width:225px">§PMED2§</p>' % top(444, 17, 23))
S12.append('<ul class="ul" style="top:%spx; inset-inline-start:972px">%s</ul>' % (top(242, 17, 23), ''.join('<li>§C_KI1§ %d</li>' % n for n in (1, 2, 3))))
S12.append('<ul class="ul" style="top:%spx; inset-inline-start:609px">%s</ul>' % (top(510, 17, 23), ''.join('<li>§C_CH1§ %d</li>' % n for n in (1, 2, 3))))
S12.append('<p class="big" style="top:%spx; inset-inline-start:972px"><bdi dir="ltr">45<sup>%%</sup></bdi></p>' % top(449, 29, 34))
S12.append('<p class="bi" style="top:%spx; inset-inline-start:973px">§PSHORT2§</p>' % top(486, 17, 23))
S12.append('<p class="big" style="top:%spx; inset-inline-start:972px"><bdi dir="ltr">$3.5M+</bdi></p>' % top(579, 29, 34))
S12.append('<p class="bi" style="top:%spx; inset-inline-start:973px">§PSHORT2§</p>' % top(613, 17, 23))
S12 = ''.join(S12)

# ============ 13) التحديات والحلول ============
css('.s13 .cb { position: absolute; width: 332px; height: 90px; color: #fff; }')
css('.s13 .cb .sep { position: absolute; top: 42px; inset-inline-start: 22px; width: 295px; height: 1px; background: rgb(255 255 255 / .85); }')
css('.s13 .cb .i1, .s13 .cb .i2 { position: absolute; width: 20px; height: 20px; inset-inline-start: 23px; }')
css('.s13 .cb .i1 { top: 10px; } .s13 .cb .i2 { top: 56px; }')
css('.s13 .cb p { position: absolute; margin: 0; inset-inline-end: 24px; text-align: end; font-size: 18px; line-height: 24px; white-space: nowrap; }')
css('.s13 .cb .a { top: 7px; } .s13 .cb .b { top: 52px; font-weight: 700; }')
css('.s13 .cb.r .i1, .s13 .cb.r .i2 { inset-inline-start: auto; inset-inline-end: 23px; }')
css('.s13 .cb.r p { inset-inline-end: auto; inset-inline-start: 19px; text-align: start; }')
css('.s13 .cb.r .sep { inset-inline-start: 16px; }')
CB = '<div class="cb%s" style="top:%dpx; inset-inline-start:%dpx; background:%s"><span class="ic i1">%s</span><p class="a">§ITH§</p><span class="sep"></span><span class="ic i2">%s</span><p class="b">§ITH§</p></div>'
S13 = [HD, CO, '<h1 class="ttl">§T13§</h1>',
       full(line([(443, 304), (617, 304), (617, 720)], '#D4D4D4', 1.2) + line([(443, 405), (595, 405), (595, 720)], '#D4D4D4', 1.2) + line([(443, 511), (572, 511), (572, 720)], '#D4D4D4', 1.2)
            + line([(814, 304), (640, 304), (640, 720)], '#D4D4D4', 1.2) + line([(814, 405), (663, 405), (663, 720)], '#D4D4D4', 1.2) + line([(814, 511), (686, 511), (686, 720)], '#D4D4D4', 1.2))]
for y, cl, cr in ((262, '#0C1C5A', '#0C1C5A'), (364, '#EC9E39', '#1283A6'), (466, '#1283A6', '#EC9E39')):
    S13.append(CB % ('', y, 111, cl, IC['excl'], IC['bulb']))
    S13.append(CB % (' r', y, 814, cr, IC['excl'], IC['bulb']))
S13 = ''.join(S13)

# ============ 14) أدوار الفريق ============
css('.s14 .band { position: absolute; top: 360px; inset-inline-start: 0; width: 1280px; height: 303px; background: var(--navy); }')
css('.s14 .av { position: absolute; top: 313px; width: 78px; height: 78px; }')
css('.s14 .rh { position: absolute; margin: 0; font-size: 20px; line-height: 26px; font-weight: 700; color: var(--orange); white-space: nowrap; }')
css('html[lang="ar"] .s14 .rh { font-weight: 800; }')
css('.s14 .rp { position: absolute; margin: 0; width: 200px; font-size: 19px; line-height: 23px; color: #fff; }')
css('.s14 .ru { position: absolute; margin: 0; padding-inline-start: 30px; width: 210px; font-size: 15px; line-height: 19px; color: #fff; } .s14 .ru li { margin-bottom: 11px; }')
AV = ('<svg class="av" viewBox="0 0 78 78" style="inset-inline-start:%dpx" aria-hidden="true"><defs><clipPath id="lcAv%d"><circle cx="39" cy="39" r="39"/></clipPath></defs>'
      '<circle cx="39" cy="39" r="39" fill="#87D6F2"/><g clip-path="url(#lcAv%d)" fill="#C3EDF9"><circle cx="39" cy="29" r="15"/><ellipse cx="39" cy="74" rx="29" ry="25"/></g></svg>')
S14 = [HD, CO, '<h1 class="ttl">§T14§</h1>', '<div class="band"></div>']
for i in range(4):
    x = 108 + round(272.5 * i)
    S14.append(AV % (x, i, i))
    S14.append('<p class="rh" style="top:%spx; inset-inline-start:%dpx">§HH§</p>' % (top(445, 20, 26), x))
    S14.append('<p class="rp" style="top:%spx; inset-inline-start:%dpx">§PSHORT§</p>' % (top(480, 19, 23), x + 1))
    S14.append('<ul class="ru" style="top:%spx; inset-inline-start:%dpx"><li>§PSHORT§</li><li>§SAMPLE§</li></ul>' % (top(556, 15, 19), x + 1))
S14 = ''.join(S14)

# ============ 15) الملخّص ============
SL15 = [(170, 393, 113, 605), (455, 328, 398, 545), (742, 232, 685, 445), (1013, 108, 955, 325)]
css('.s15 .sh { position: absolute; margin: 0; font-size: 20px; line-height: 26px; font-weight: 700; color: var(--navy); white-space: nowrap; }')
css('html[lang="ar"] .s15 .sh { font-weight: 800; }')
css('.s15 .sp { position: absolute; margin: 0; width: 170px; font-size: 18px; line-height: 22.5px; color: var(--ink); }')
S15 = [HD, CO, '<h1 class="ttl">§T15A§<br>§T15B§</h1>', tri('t3')]
slants = ''
for (x1, y1, x2, y2), (tx, hb) in zip(SL15, ((188, 470), (473, 407), (760, 310), (1031, 189))):
    # ظلّ مائل رفيع: شريط بعرض 12px يتلاشى عند طرفيه
    slants += '<polygon points="%d,%d %d,%d %d,%d %d,%d" fill="url(#lcSlV)"/>' % (x1, y1, x1 + 3, y1, x2 + 3, y2, x2 - 9, y2)
    S15.append('<p class="sh" style="top:%spx; inset-inline-start:%dpx">§HH§</p>' % (top(hb, 20, 26), tx))
    S15.append('<p class="sp" style="top:%spx; inset-inline-start:%dpx">§PSUM§</p>' % (top(hb + 36, 18, 22.5), tx))
S15.insert(3, '<svg class="full fx" viewBox="0 0 1280 720" aria-hidden="true">%s</svg>' % slants)
S15 = ''.join(S15)

# ============ 16) الختام ============
at('.s16 .co', 112, 170, 15, 20, extra='color: #E7C34B')
at('.s16 h1', 110, 243, 58, 71, extra='font-weight: 700; color: #fff; white-space: nowrap')
css('.s16 h1 span { color: var(--orange); } html[lang="ar"] .s16 h1 { font-weight: 800; }')
at('.s16 .lead', 110, 387, 22, 29, w=420, extra='color: #fff')
css('.s16 .logo { top: 553px; inset-inline-start: 108px; }')
at('.s16 .lg', 194, 583, 15, 19, extra='color: #fff; letter-spacing: 2.4px; white-space: nowrap')
css('.s16 .ci { position: absolute; inset-inline-start: 696px; width: 32px; height: 32px; color: var(--navy); }')
css('.s16 .ct { position: absolute; inset-inline-start: 778px; margin: 0; font-size: 18px; line-height: 24px; color: var(--ink); white-space: nowrap; }')
css('.s16 .cr { position: absolute; inset-inline-start: 693px; width: 454px; height: 1px; background: #B5B5B5; }')
S16 = [full('<polygon points="0,0 1100,0 948,133 747,133 640,240 640,403 278,720 0,720" fill="#0C1C5A"/>'), tri('t3 or'), CO,
       '<h1>§T16A§<br><span>§T16B§</span></h1>', '<p class="lead">§LEAD16§</p>', LOGO, '<p class="lg">§LOGO1§<br>§LOGO2§</p>']
for i, (cy, ic, k) in enumerate(((292, 'mail', 'E_MAIL'), (381, 'phone', 'E_PHONE'), (470, 'globe', 'E_WEB'))):
    S16.append('<span class="ic ci" style="top:%dpx">%s</span>' % (cy - 16, IC[ic]))
    S16.append('<p class="ct" style="top:%spx">§%s§</p>' % (top((298, 388, 477)[i], 18, 24), k))
    if i < 2:
        S16.append('<span class="cr" style="top:%dpx"></span>' % (337, 428)[i])
S16 = ''.join(S16)

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16]
STYLE = '\n'.join(_CSS)

# الحلقة: تُرسم من chart-data، تبدأ من الأعلى باتجاه عقارب الساعة (وعكسها في العربية)
JSON_BLOCKS = {'chart-data': {'ar': {'labels': ['البند 1', 'البند 2', 'البند 3', 'البند 4'], 'values': [58.3, 23.2, 9.9, 8.6]},
                              'en': {'labels': ['Item 1', 'Item 2', 'Item 3', 'Item 4'], 'values': [58.3, 23.2, 9.9, 8.6]}}}
EXTRA_SCRIPT = """  // حلقة «قيمة المشروع» في شريحة المؤشرات
  (function () {
    var svg = document.getElementById('lc-donut'); if (!svg) return;
    var d = JSON.parse(document.getElementById('chart-data').textContent);
    var colors = ['#0C1C5A', '#EC9E39', '#EED145', '#1283A6'];
    var tot = d.values.reduce(function (a, b) { return a + b; }, 0), a0 = 0, cx = 154, cy = 154, R = 154, r = 106, out = '';
    function pt(rad, a) { var s = RTL ? -1 : 1; return [cx + s * rad * Math.sin(a), cy - rad * Math.cos(a)]; }
    d.values.forEach(function (v, i) {
      var a1 = a0 + v / tot * 2 * Math.PI, big = (a1 - a0) > Math.PI ? 1 : 0, sw = RTL ? 0 : 1;
      var p1 = pt(R, a0), p2 = pt(R, a1), p3 = pt(r, a1), p4 = pt(r, a0);
      out += '<path fill="' + colors[i % colors.length] + '" d="M' + p1 + 'A' + R + ',' + R + ' 0 ' + big + ' ' + sw + ' ' + p2 + 'L' + p3 + 'A' + r + ',' + r + ' 0 ' + big + ' ' + (1 - sw) + ' ' + p4 + 'Z"><title>' + d.labels[i] + ': ' + v + '%</title></path>';
      a0 = a1;
    });
    svg.innerHTML = out;
  })();"""

STR = {
    'ar': {
        'ALT1': 'أعمال إنشائية على خط سكة حديد', 'ALT3': 'سقف معدني لمحطة قطارات',
        'T1A': 'البناء', 'T1B': 'الرشيق', 'T1S': 'قالب عرض تقديمي', 'LOGO1': 'شعار', 'LOGO2': 'شركتك هنا',
        'CO': 'اسم شركتك هنا',
        'LEAD': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'LEAD2': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'T2A': 'جدول', 'T2B': 'المحتويات',
        'TOC1': 'مبادئ البناء الرشيق', 'TOC2': 'الأدوات', 'TOC3': 'الفوائد', 'TOC4': 'دراسة الحالة', 'TOC5': 'خطة التنفيذ', 'TOC6': 'مؤشرات الأداء الرئيسية',
        'N1': '1', 'N2': '3', 'N3': '5', 'N4': '7', 'N5': '8', 'N6': '9',
        'T3A': 'مقدمة إلى', 'T3B': 'البناء الرشيق', 'HH': 'العنوان هنا', 'HH2': 'العنوان<br>هنا', 'PSHORT': 'أدخل النص<br>المطلوب هنا.', 'PSHORT2': 'أدخل النص<br>المطلوب هنا.',
        'T4A': 'أنواع الهدر الثمانية', 'T4B': 'في البناء',
        'W_DEF': 'العيوب', 'W_WAI': 'الانتظار', 'W_NUT': 'المواهب<br>غير المستغلّة', 'W_OVP': 'الإفراط في الإنتاج', 'W_TRN': 'النقل',
        'W_INV': 'المخزون', 'W_EXP': 'المعالجة<br>الزائدة', 'W_MOT': 'الحركة',
        'T5A': 'مبادئ', 'T5B': 'البناء الرشيق',
        'T6': 'رسم خريطة تدفق القيمة', 'V_CUS': 'العميل', 'V_PRC': 'مراقبة الإنتاج', 'V_SUP': 'المورّد', 'V_PA': 'العملية أ', 'V_PB': 'العملية ب',
        'V_SH': 'الشحن', 'ITH': 'أدخل النص هنا', 'V_LTL': 'سلّم المهلة الزمنية',
        'V_L0': '<bdi dir="rtl">6 أيام</bdi>', 'V_L1': '<bdi dir="rtl">300 ثانية</bdi>', 'V_L2': '<bdi dir="rtl">4 أيام</bdi>', 'V_L3': '<bdi dir="rtl">45 ثانية</bdi>',
        'V_L4': 'يوم واحد', 'V_L5': '<bdi dir="rtl">240 ثانية</bdi>',
        'V_PLT': 'مهلة الإنتاج =', 'V_PLTV': '14 يومًا', 'V_PT': 'زمن المعالجة =', 'V_PTV': '535 ثانية',
        'T7': 'نظام المخطِّط الأخير®', 'LP1': 'تخطيط المشروع', 'LP2': 'تخطيط المرحلة', 'LP3': 'خطة الاستشراف', 'LP4': 'التغذية الراجعة<br>والتعلّم',
        'LP5': 'خطة العمل الأسبوعية', 'LP6': 'تتبّع التقدّم', 'PMED': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'LV1': 'ما ينبغي فعله', 'LV2': 'ما يمكن فعله', 'LV3': 'ما سيُنفَّذ', 'LV4': 'قيد التنفيذ والمنجز',
        'T8A': 'فوائد', 'T8B': 'البناء الرشيق',
        'T9A': 'أدوات البناء الرشيق', 'T9B': 'وأساليبه',
        'T10': 'خارطة طريق التنفيذ', 'PLONG': 'أدخل النص<br>المطلوب هنا.', 'MONTH': 'الشهر',
        'T11': 'المؤشرات والمقاييس', 'K_PD': 'الأيام المخطّطة', 'K_PE': 'الجهد المخطّط', 'K_CO': 'المنجز', 'K_PV': 'قيمة المشروع',
        'K_AP': 'معتمد', 'K_PN': 'قيد الانتظار', 'K_PF': 'الأداء', 'K_CI': 'أثر التكلفة', 'K_SI': 'أثر الجدول الزمني',
        'K_22H': '<bdi dir="rtl">22 ساعة</bdi>', 'K_46H': '<bdi dir="rtl">46 ساعة</bdi>', 'K_EAC': 'التقدير عند الإنجاز', 'K_ETC': 'التقدير حتى الإنجاز',
        'T12A': 'نموذج', 'T12B': 'دراسة حالة', 'C_ABT': 'نبذة عن العميل', 'C_KI': 'المبادرات الرئيسية', 'C_CH': 'التحديات', 'C_BI': 'الأثر على الأعمال',
        'C_ABTP': 'أدخل النص المطلوب هنا. هذا نص توضيحي. خلفية موجزة عن عميلك.', 'PMED2': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'C_KI1': 'المبادرة الرئيسية', 'C_CH1': 'التحدي',
        'T13': 'التحديات والحلول',
        'T14': 'أدوار الفريق في المشاريع الرشيقة', 'SAMPLE': 'هذا نص توضيحي.',
        'T15A': 'الملخّص', 'T15B': 'وأبرز الدروس', 'PSUM': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'T16A': 'شكرًا لكم', 'T16B': 'تواصلوا معنا', 'LEAD16': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة تحثّ على التواصل معك.',
        'E_MAIL': 'أدخل بريدك الإلكتروني هنا', 'E_PHONE': 'أدخل رقم التواصل هنا', 'E_WEB': 'أدخل موقعك الإلكتروني هنا',
    },
    'en': {
        'ALT1': 'Construction works on a railway line', 'ALT3': 'Steel roof of a train station',
        'T1A': 'LEAN', 'T1B': 'CONSTRUCTION', 'T1S': 'PRESENTATION TEMPLATE', 'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE',
        'CO': 'YOUR COMPANY NAME HERE',
        'LEAD': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'LEAD2': 'Insert your desired text here. This is a sample text.',
        'T2A': 'Table of', 'T2B': 'Contents',
        'TOC1': 'Lean Principles', 'TOC2': 'Tools', 'TOC3': 'Benefits', 'TOC4': 'Case Study', 'TOC5': 'Implementation Plan', 'TOC6': 'KPIs',
        'N1': '1', 'N2': '3', 'N3': '5', 'N4': '7', 'N5': '8', 'N6': '9',
        'T3A': 'Introduction to', 'T3B': 'Lean Construction', 'HH': 'Heading Here', 'HH2': 'Heading<br>Here', 'PSHORT': 'Insert your desired<br>text here.', 'PSHORT2': 'Insert your<br>desired text here.',
        'T4A': 'The 8 Wastes', 'T4B': 'in Construction',
        'W_DEF': 'Defects', 'W_WAI': 'Waiting', 'W_NUT': 'Non-Utilized<br>Talent', 'W_OVP': 'Overproduction', 'W_TRN': 'Transportation',
        'W_INV': 'Inventory', 'W_EXP': 'Extra<br>Processing', 'W_MOT': 'Motion',
        'T5A': 'Lean Construction', 'T5B': 'Principles',
        'T6': 'Value Stream Mapping', 'V_CUS': 'Customer', 'V_PRC': 'Prod Control', 'V_SUP': 'Supplier', 'V_PA': 'Process A', 'V_PB': 'Process B',
        'V_SH': 'Shipping', 'ITH': 'Insert text here', 'V_LTL': 'Lead time ladder',
        'V_L0': '6 days', 'V_L1': '300 sec', 'V_L2': '4 days', 'V_L3': '45 sec', 'V_L4': '1 day', 'V_L5': '240 sec',
        'V_PLT': 'Production Lead time =', 'V_PLTV': '14 days', 'V_PT': 'Processing time =', 'V_PTV': '535 sec',
        'T7': 'Last Planner®&nbsp; System', 'LP1': 'Project Planning', 'LP2': 'Phase Planning', 'LP3': 'Look-Ahead Plan', 'LP4': 'Feedback &amp;<br>Learning',
        'LP5': 'Weekly Work Plan', 'LP6': 'Progress Tracking', 'PMED': 'Insert your desired text here.<br>This is a sample text.',
        'LV1': 'Should Do', 'LV2': 'Can Do', 'LV3': 'Will Do', 'LV4': 'Doing &amp; Done',
        'T8A': 'Benefits of', 'T8B': 'Lean Construction',
        'T9A': 'Lean Construction', 'T9B': 'Tools &amp; Methods',
        'T10': 'Implementation Roadmap', 'PLONG': 'Insert your desired<br>text here.', 'MONTH': 'MONTH',
        'T11': 'KPIs and Metrics', 'K_PD': 'Planned Days', 'K_PE': 'Planned Effort', 'K_CO': 'Completed', 'K_PV': 'PROJECT VALUE',
        'K_AP': 'Approved', 'K_PN': 'Pending', 'K_PF': 'Performance', 'K_CI': 'Cost Impact', 'K_SI': 'Schedule Impact',
        'K_22H': '22 Hours', 'K_46H': '46 Hours', 'K_EAC': 'EAC', 'K_ETC': 'ETC',
        'T12A': 'Case Study', 'T12B': 'Sample', 'C_ABT': 'About the Client', 'C_KI': 'Key Initiatives', 'C_CH': 'Challenges', 'C_BI': 'Business Impact',
        'C_ABTP': 'Insert your desired text here. This is a sample text. A brief background about your client.', 'PMED2': 'Insert your desired text here. This is a sample text.',
        'C_KI1': 'Key Initiative', 'C_CH1': 'Challenge',
        'T13': 'Challenges and Solutions',
        'T14': 'Team Roles in Lean Projects', 'SAMPLE': 'This is a sample text.',
        'T15A': 'Summary &amp;', 'T15B': 'Key Takeaways', 'PSUM': 'Insert your desired text here. This is a sample text.',
        'T16A': 'Thank You', 'T16B': 'Connect With Us', 'LEAD16': 'Insert your desired text here. This is a sample text. A call-to-action statement to reach out to you.',
        'E_MAIL': 'Insert your email here', 'E_PHONE': 'Insert your contact number here', 'E_WEB': 'Insert your website here',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'projects', 'icon': '🏗️',
    'name': 'البناء الرشيق', 'nameEn': 'Lean Construction',
    'description': 'ست عشرة شريحة عن البناء الرشيق: الهدر، المبادئ، تدفق القيمة، المخطِّط الأخير، الأدوات، خارطة التنفيذ والمؤشرات',
    'descriptionEn': '16 slides on lean construction: wastes, principles, value stream, Last Planner, tools, roadmap and KPIs',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'مقدمة إلى البناء الرشيق', 'titleEn': 'Introduction to Lean Construction'},
        {'title': 'أنواع الهدر الثمانية في البناء', 'titleEn': 'The 8 Wastes in Construction'},
        {'title': 'مبادئ البناء الرشيق', 'titleEn': 'Lean Construction Principles'},
        {'title': 'رسم خريطة تدفق القيمة', 'titleEn': 'Value Stream Mapping', 'needsData': True},
        {'title': 'نظام المخطِّط الأخير', 'titleEn': 'Last Planner System'},
        {'title': 'فوائد البناء الرشيق', 'titleEn': 'Benefits of Lean Construction', 'needsData': True},
        {'title': 'أدوات البناء الرشيق وأساليبه', 'titleEn': 'Lean Construction Tools & Methods'},
        {'title': 'خارطة طريق التنفيذ', 'titleEn': 'Implementation Roadmap'},
        {'title': 'المؤشرات والمقاييس', 'titleEn': 'KPIs and Metrics', 'needsData': True},
        {'title': 'نموذج دراسة حالة', 'titleEn': 'Case Study Sample', 'needsData': True},
        {'title': 'التحديات والحلول', 'titleEn': 'Challenges and Solutions'},
        {'title': 'أدوار الفريق في المشاريع الرشيقة', 'titleEn': 'Team Roles in Lean Projects'},
        {'title': 'الملخّص وأبرز الدروس', 'titleEn': 'Summary & Key Takeaways'},
        {'title': 'شكرًا لكم وتواصلوا معنا', 'titleEn': 'Thank You — Connect With Us'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والزخارف وغيّر النصوص والأرقام فقط؛ حلقة «قيمة المشروع» تُرسم من كتلة chart-data فعدّل قيمها هناك.',
}
