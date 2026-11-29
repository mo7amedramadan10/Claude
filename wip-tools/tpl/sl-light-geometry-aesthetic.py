# -*- coding: utf-8 -*-
# نموذج «جماليات الهندسة الخفيفة»: 12 شريحة بزخارف فسيفساء هندسية (مثلثات وأرباع دوائر وبتلات ونقاط)
# بألوان كحلي ومرجاني وأصفر على خلفية رمادية فاتحة. الزخارف كلها SVG مضمّن بإحداثيات الإطار 1280×720
# في طبقة .deco خلف النصوص، وتنعكس للعربية بـ scaleX(-1) (لا نص داخلها).
KEY = 'sl-light-geometry-aesthetic'
TITLE = {'ar': 'جماليات الهندسة الخفيفة', 'en': 'Light Geometry Aesthetic'}
COMMENT = 'نموذج «جماليات الهندسة الخفيفة»: غلاف، من نحن، نظرة عامة بالأرقام، الخدمات، الأولويات، الفرص، الإطار الاستراتيجي، نموذج التنفيذ (جدول)، قياس النجاح (رسم حلقي)، خارطة الطريق، الفصل التالي، التواصل. الزخارف SVG في طبقة .deco تنعكس للعربية.'
VARS = '--ink: #0D0D0D; --ink-2: #595959; --accent: #FF4F3B; --bg: #F2F2F2; --navy: #003D64; --red: #FF4F3B; --yellow: #FFC501; --gold: #BD9305; --sky: #0AB4F0; --line: #D9D9D9;'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

N, R, Y, W, G, LG = '#003D64', '#FF4F3B', '#FFC501', '#FFFFFF', '#F2F2F2', '#E6E6E6'


# ---------- دوال رسم الفسيفساء (إحداثيات الإطار) ----------
def rect(x, y, w, h, f):
    return '<rect x="%g" y="%g" width="%g" height="%g" fill="%s"/>' % (x, y, w, h, f)


def poly(pts, f):
    return '<polygon points="%s" fill="%s"/>' % (' '.join('%g,%g' % p for p in pts), f)


def circ(cx, cy, r, f):
    return '<circle cx="%g" cy="%g" r="%g" fill="%s"/>' % (cx, cy, r, f)


_Q = {'tl': ((-1, 0), (0, -1)), 'tr': ((0, -1), (1, 0)), 'br': ((1, 0), (0, 1)), 'bl': ((0, 1), (-1, 0))}


def qdisc(cx, cy, r, quad, f):  # ربع قرص في الربع المحدد من المركز
    (ax, ay), (bx, by) = _Q[quad]
    return '<path d="M%g,%g L%g,%g A%g,%g 0 0 1 %g,%g Z" fill="%s"/>' % (cx, cy, cx + ax * r, cy + ay * r, r, r, cx + bx * r, cy + by * r, f)


def qring(cx, cy, r1, r2, quad, f):  # ربع حلقة بين نصفي القطر r2 < r1
    (ax, ay), (bx, by) = _Q[quad]
    return ('<path d="M%g,%g A%g,%g 0 0 1 %g,%g L%g,%g A%g,%g 0 0 0 %g,%g Z" fill="%s"/>'
            % (cx + ax * r1, cy + ay * r1, r1, r1, cx + bx * r1, cy + by * r1, cx + bx * r2, cy + by * r2, r2, r2, cx + ax * r2, cy + ay * r2, f))


def half(cx, cy, r, side, f):  # نصف قرص ينتفخ نحو الجهة side
    a, b = {'r': ((cx, cy - r), (cx, cy + r)), 'l': ((cx, cy + r), (cx, cy - r))}[side]
    return '<path d="M%g,%g A%g,%g 0 0 1 %g,%g Z" fill="%s"/>' % (a[0], a[1], r, r, b[0], b[1], f)


def lens(a, b, r, f):  # ورقة (عدسة) بين نقطتين
    return '<path d="M%g,%g A%g,%g 0 0 1 %g,%g A%g,%g 0 0 1 %g,%g Z" fill="%s"/>' % (a[0], a[1], r, r, b[0], b[1], r, r, a[0], a[1], f)


def petals(x, y, s, c1, c2, bg=N):  # أربع بتلات: c1 أعلى-بداية وأسفل-نهاية، c2 الآخران
    h = s / 2.0; cx, cy = x + h, y + h
    return (rect(x, y, s, s, bg) + lens((x, y), (cx, cy), h, c1) + lens((cx, cy), (x + s, y + s), h, c1)
            + lens((cx, cy), (x + s, y), h, c2) + lens((x, y + s), (cx, cy), h, c2))


def dots(x, y, s, r, cols, bg):  # شبكة 3×3 من الدوائر
    st = s / 3.0
    out = rect(x, y, s, s, bg)
    for j in range(3):
        for i in range(3):
            out += circ(x + st * (i + .5), y + st * (j + .5), r, cols[j * 3 + i])
    return out


def star(cx, cy, r, f):  # نجمة رباعية مقعّرة
    return ('<path d="M%g,%g A%g,%g 0 0 0 %g,%g A%g,%g 0 0 0 %g,%g A%g,%g 0 0 0 %g,%g A%g,%g 0 0 0 %g,%g Z" fill="%s"/>'
            % (cx, cy - r, r, r, cx + r, cy, r, r, cx, cy + r, r, r, cx - r, cy, r, r, cx, cy - r, f))


def corner_top(dy=0):  # ركن أعلى النهاية في الغلاف والفصل التالي: مثلثات صغيرة ودائرة رمادية فوقها قرص مرجاني
    t = lambda pts: [(a, b + dy) for a, b in pts]
    return (rect(1030, -15 + dy, 62, 62, R) + poly(t([(1030, 47), (1092, 47), (1092, -15)]), N)
            + rect(1092, -15 + dy, 62, 62, W) + poly(t([(1092, 47), (1154, 47), (1154, -15)]), N)
            + rect(1030, 47 + dy, 62, 63, G) + poly(t([(1030, 110), (1092, 110), (1092, 47)]), N)
            + rect(1092, 47 + dy, 62, 63, N) + poly(t([(1092, 47), (1155, 47), (1092, 110)]), Y)
            + rect(1154, -15 + dy, 126, 125, N) + circ(1284, -14 + dy, 127, G) + circ(1275, -10 + dy, 57, R))


def corner_tris(y0):  # أربعة مثلثات صغيرة في الركن السفلي
    return (rect(1153, y0, 63, 63, G) + poly([(1216, y0), (1216, y0 + 63), (1153, y0 + 63)], N)
            + rect(1216, y0, 64, 63, W) + poly([(1280, y0), (1280, y0 + 63), (1216, y0 + 63)], R)
            + rect(1153, y0 + 63, 63, 63, W) + poly([(1216, y0 + 63), (1216, y0 + 126), (1153, y0 + 126)], N)
            + rect(1216, y0 + 63, 64, 63, G) + poly([(1280, y0 + 63), (1280, y0 + 126), (1216, y0 + 126)], Y))


def frame_line(x1, y1, x2, y2, col=W, sw=2):
    return '<rect x="%g" y="%g" width="%g" height="%g" fill="none" stroke="%s" stroke-width="%g"/>' % (x1, y1, x2 - x1, y2 - y1, col, sw)


def deco(body):
    return '<svg class="deco" viewBox="0 0 1280 720" aria-hidden="true">' + body + '</svg>'


DOTS_A = [W, N, W, N, Y, N, W, N, W]
DOTS_B = [R, R, R, R, Y, R, R, R, R]

# ---------- الأيقونات (SVG مضمّن، لون النص) ----------
def _bld():  # مبنى طويل بنوافذ
    holes = ''.join('M%g %gh2v2h-2z' % (8 + 3.2 * i, 5 + 3.4 * j) for i in range(3) for j in range(4))
    return '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M6 2h12v21h-4.5v-4h-3v4H6z%s"/><rect x="5" y="22" width="14" height="1.4"/></svg>' % holes


def _city():
    h1 = ''.join('M%g %gh1.4v1.4h-1.4z' % (3.2 + 2.2 * i, 9 + 2.4 * j) for i in range(2) for j in range(4))
    h2 = ''.join('M%g %gh1.4v1.4h-1.4z' % (9.8 + 2.2 * i, 13.5 + 2.4 * j) for i in range(2) for j in range(2))
    h3 = ''.join('M%g %gh1.4v1.4h-1.4z' % (16.2 + 2.2 * i, 7 + 2.4 * j) for i in range(2) for j in range(5))
    return ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M2 7h6v14H2z%s"/>'
            '<path fill-rule="evenodd" d="M8.6 12h6v9h-6z%s"/><path fill-rule="evenodd" d="M15 5h6.5v16H15z%s"/></svg>') % (h1, h2, h3)


ICONS = {
    'building': _bld(),
    'city': _city(),
    'people': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="5" cy="4.5" r="2"/><circle cx="12" cy="4" r="2.2"/><circle cx="19" cy="4.5" r="2"/><path d="M2.6 7.6h4.8l.9 6.4-1.4.3-.4 7.7H5.5l-.3-5.5-.3 5.5H3.9l-.4-7.7-1.4-.3z"/><path d="M9.4 7.2h5.2l1 7-1.5.3-.4 8.5h-1.6l-.3-6-.3 6H9.9l-.4-8.5-1.5-.3z"/><path d="M16.6 7.6h4.8l.5 6.4-1.4.3-.4 7.7H19l-.3-5.5-.3 5.5h-1.1l-.4-7.7-1.4-.3z"/></svg>',
    'chess': '<svg viewBox="0 0 26 24" fill="currentColor" aria-hidden="true"><path d="M1 21h11.5v2.6H1zM2.4 20c-.4-2.6.3-4.6 1.6-6.2 1.1-1.3 2.2-2.2 2.4-3.4l-1.8.9-1.6 1.3c-.7.5-1.7.2-1.9-.6l-.8-2.3c-.2-.7 0-1.4.5-1.9L5 4.1l.4-2.6 1.9 1.4c3.4.2 5.4 2.6 5.2 6.4-.2 3.4-1.3 6.8-.5 10.7z"/><circle cx="5.2" cy="6.6" r=".9" fill="#fff"/><path d="M14 21h11.5v2.6H14zM15.4 20l.9-8.4-1.6-1.7V4.4h2.5v1.9h1.6V4.4h2.3v1.9h1.6V4.4h2.5v5.5l-1.6 1.7.9 8.4z"/></svg>',
    'monitor': '<svg viewBox="0 0 30 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M1 3h17v13H1zM3 5v9h13V5z"/><path d="M7.5 16h4v3h3v2h-10v-2h3z"/><path fill-rule="evenodd" d="M20 3h8v19h-8zM22 6v1.6h4V6zm0 3v1.6h4V9zm2 8.5a1.2 1.2 0 1 0 0 .1z"/></svg>',
    'chat': '<svg viewBox="0 0 26 24" fill="currentColor" aria-hidden="true"><path d="M1 3h14v9.5H6.5L3 15.5v-3H1z"/><path d="M9 8.6h16v10h-2.2v3.2l-3.4-3.2H9z" stroke="#fff" stroke-width="1"/></svg>',
    'coins': '<svg viewBox="0 0 28 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><ellipse cx="9.5" cy="4.5" rx="7.5" ry="2.8"/><path d="M2 4.5v4c0 1.6 3.4 2.8 7.5 2.8S17 10.1 17 8.5v-4M2 8.5v4c0 1.6 3.4 2.8 7.5 2.8"/><ellipse cx="18.5" cy="11.5" rx="7.5" ry="2.8"/><path d="M11 11.5v4c0 1.6 3.4 2.8 7.5 2.8s7.5-1.2 7.5-2.8v-4M11 15.5v4c0 1.6 3.4 2.8 7.5 2.8s7.5-1.2 7.5-2.8v-4"/></svg>',
    'headset': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="7.5" r="5"/><path d="M5.5 7.5a6.5 6.5 0 0 1 13 0v3h-1.7v-3a4.8 4.8 0 0 0-9.6 0v3H5.5z"/><rect x="4.6" y="7.6" width="2.6" height="4" rx="1"/><rect x="16.8" y="7.6" width="2.6" height="4" rx="1"/><path d="M16.8 11h1.2c0 1.6-1.2 2.6-3 2.7v-1.2c1 0 1.8-.6 1.8-1.5z"/><path d="M2 23v-3.5c0-3.4 3.6-5.5 10-5.5s10 2.1 10 5.5V23z"/></svg>',
    'globe': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path fill="currentColor" d="M5.2 6.5c1.6-.8 3.6-1.3 5.2-.6.9.4.4 1.6 1.4 2.1 1.2.6 2.6-.3 3.7.4 1 .7.6 2.2-.3 2.8-1.1.7-2.6.2-3.4 1.2-.6.8.3 1.9-.3 2.7-.5.7-1.7.4-2.3-.3-.8-1-.4-2.5-1.3-3.4-.8-.8-2.2-.5-3-1.3-.9-1 .1-2.8.3-3.6zm10.6 7.8c.9-.4 2-.2 2.7.5.6.6.4 1.7-.2 2.3-.8.8-2.2 1.1-2.9.3-.7-.8-.6-2.6.4-3.1zM17 4.8c1 .3 2.1 1.2 2.4 2.2-.9.3-2.1-.2-2.6-1z"/></svg>',
    'network': '<svg viewBox="0 0 28 24" aria-hidden="true"><path d="M5 9.5L13 4l8.5 2 3.5 7-6 6.5-9 2-6.5-6zM13 4l-1 8 7.5 7.5M5 9.5l7 2.5 9.5-6M3.5 15.5L12 12l13 1" fill="none" stroke="currentColor" stroke-width="1.5"/><g fill="currentColor"><circle cx="5" cy="9.5" r="2.7"/><circle cx="13" cy="4" r="2.7"/><circle cx="21.5" cy="6" r="2.7"/><circle cx="25" cy="13" r="2.4"/><circle cx="19" cy="19.5" r="2.7"/><circle cx="10" cy="21.5" r="2.4"/><circle cx="3.5" cy="15.5" r="2.4"/><circle cx="12" cy="12" r="3"/></g></svg>',
    'brain': '<svg viewBox="0 0 28 24" aria-hidden="true"><path fill="currentColor" d="M6 15.5C2.5 15.5 1 12.5 2.2 10 1 7.5 2.8 4.6 5.6 4.6 6.4 2.2 9.4 1.2 11.6 2.6c1.8-1.8 5-1.7 6.6 0 2.6-.8 5.4.8 5.8 3.4 2.4 1 3.2 4 1.8 6.2.4 2.6-1.8 4.8-4.4 4.4-1.6 1.4-4 1.6-5.6.4V23h-4.4v-5.4c-1.8.2-4-.6-5.4-2.1z"/><path d="M8 6.5c1.5.3 2.5 1.6 2.4 3.2M13.8 3.6v4.2c0 1 .8 1.8 1.8 1.8M19.2 4.6c-1 1-1.2 2.4-.6 3.6M22.6 9.4c-1.2-.2-2.4.4-2.9 1.5M6 11.4c1.2-.6 2.8-.3 3.6.8M11.6 12.8c.8.9 2.1 1.2 3.2.7M17.4 13.2c.4 1 1.4 1.6 2.4 1.6" fill="none" stroke="#fff" stroke-width="1.3" stroke-linecap="round"/></svg>',
    'chevrons': '<svg viewBox="0 0 30 20" fill="currentColor" aria-hidden="true"><path d="M1 1h6l8 9-8 9H1l8-9zM9.5 1h6l8 9-8 9h-6l8-9zM18 1h6l6 9-6 9h-6l8-9z"/></svg>',
    'target': '<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="11" cy="13" r="9.6"/><circle cx="11" cy="13" r="5.6"/></g><circle cx="11" cy="13" r="2" fill="currentColor"/><path d="M11 13l9-9" stroke="currentColor" stroke-width="2"/><path d="M17.4 3.2L20.6 0l.6 2.8 2.8.6-3.2 3.2-3.1-.4z" fill="currentColor"/></svg>',
    'handshake': '<svg viewBox="0 0 30 22" fill="currentColor" aria-hidden="true"><path d="M0 4l5-2 3 8-5 2zM30 4l-5-2-3 8 5 2z"/><path d="M8 3.5l4.5-.5 3 2 4.5-2 3.5 1.5L26 11l-1.8 1.2-6.5-5.5-3.8 2.2c-1 .5-2 .2-2.4-.6l3.6-2.2-2.7-1.4L9 6z"/><path d="M8.5 10.5l1.4-1.2c.6-.5 1.5-.4 2 .2s.4 1.4-.2 1.9l.6-.5c.6-.5 1.5-.4 2 .2s.4 1.4-.2 1.9l.6-.5c.6-.5 1.5-.4 2 .2s.4 1.4-.2 1.9l-.4.3c.6-.4 1.4-.3 1.8.3.4.6.3 1.4-.3 1.8l-2.2 1.7c-.6.4-1.4.3-1.8-.3l-5.6-4.6z"/><path d="M17.6 8.6l5.8 4.8c.5.5.5 1.2.1 1.7-.5.5-1.2.5-1.7.1l-.4-.3c.5.5.5 1.2.1 1.7s-1.2.5-1.7.1l-.6-.5" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>',
    'pie': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M10.6 3.4v10l7.6 7.2A10 10 0 1 1 10.6 3.4z"/><path d="M11.8 14.2h10A10 10 0 0 1 19 20.9z"/><path d="M13 1.6A10 10 0 0 1 22.6 11.6H13z"/></svg>',
    'calendar': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M1 4h22v19H1zM3 9.5v11.5h18V9.5z"/><rect x="5" y="1" width="2.4" height="5" rx="1"/><rect x="16.6" y="1" width="2.4" height="5" rx="1"/><path d="M3 13.2h18M3 17h18M7.5 9.5V21M12 9.5V21M16.5 9.5V21" stroke="currentColor" stroke-width="1.4"/></svg>',
    'mail': '<svg viewBox="0 0 28 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="1" y="1" width="26" height="18"/><path d="M1 1l13 10L27 1M1 19l9.5-10M27 19l-9.5-10"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
}
LOGO = '<svg viewBox="0 0 42 46" aria-hidden="true"><path fill="#003D64" fill-rule="evenodd" d="M9 3.5C17 1 27 1 36 3.6c3.6 1 5 3.4 4.6 7.4l-1.8 23.8c-.3 3.8-2.4 6.4-6.4 7.2C24 43.6 15 43.6 7 41.4 3.4 40.4 1.8 38 1.8 34.2V10.6C1.8 6.8 4.6 4.8 9 3.5zM12.5 11c5.6-1.4 11.6-1.4 17.2 0 .9.2 1.3.9 1.2 1.8l-1.1 18.6c0 .9-.6 1.5-1.4 1.7-5 1.2-10 1.2-15 0-.8-.2-1.4-.9-1.4-1.8V12.8c0-.9.6-1.6 1.5-1.8z"/></svg>'

STYLE = """  .frame { background: var(--bg); }
  .deco { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .deco { transform: scaleX(-1); }
  .t { position: absolute; margin: 0; }
  .h { top: 61px; inset-inline-start: 83px; font-size: 51px; font-weight: 400; line-height: 58px; color: var(--ink); white-space: nowrap; letter-spacing: -.4px; }
  .sub { top: 134px; inset-inline-start: 83px; font-size: 22.5px; line-height: 28px; color: var(--navy); white-space: nowrap; }
  .p { font-size: 18.4px; line-height: 25.5px; color: var(--ink-2); }
  html[lang="ar"] .h { font-weight: 500; letter-spacing: 0; }
  /* الخط العربي أصغر بصريًا فتُكبَّر نصوص المتن والعناوين الفرعية قليلًا */
  html[lang="ar"] .p, html[lang="ar"] .svc p, html[lang="ar"] .col p, html[lang="ar"] .card p, html[lang="ar"] .m p, html[lang="ar"] .ms p, html[lang="ar"] .foot { font-size: 20px; line-height: 27px; }
  html[lang="ar"] .sub, html[lang="ar"] .frame h3, html[lang="ar"] .s5 .quote, html[lang="ar"] .s8 .h3, html[lang="ar"] .s6 .lbl { font-size: 24px; }
  html[lang="ar"] .s8 td { font-size: 19px; }
  html[dir="rtl"] .flip svg { transform: scaleX(-1); }
  .ic { position: absolute; display: block; }
  .ic svg { width: 100%; height: 100%; }
  .navy { color: var(--navy); } .red { color: var(--red); } .gold { color: var(--gold); } .sky { color: var(--sky); } .yel { color: var(--yellow); }
  .rule { position: absolute; height: 2px; }
  .logo { position: absolute; display: flex; align-items: center; gap: 20px; }
  .logo svg { width: 42px; height: 46px; flex: none; }
  .logo span { font-size: 16px; line-height: 23px; letter-spacing: 2.4px; color: var(--ink); text-transform: uppercase; }
  html[lang="ar"] .logo span { letter-spacing: 0; font-size: 18.4px; }
  /* 1 الغلاف */
  .s1 .logo { top: 92px; inset-inline-start: 88px; }
  .s1 .c1 { top: 229px; inset-inline-start: 82px; font-size: 68px; line-height: 80px; font-weight: 400; letter-spacing: -1.6px; color: #000; white-space: nowrap; }
  .s1 .c2 { top: 303px; inset-inline-start: 80px; font-size: 96px; line-height: 108px; font-weight: 400; letter-spacing: 6.2px; color: #000; white-space: nowrap; }
  .s1 .c3 { top: 417px; inset-inline-start: 83px; font-size: 30px; line-height: 40px; letter-spacing: 6.6px; color: var(--red); white-space: nowrap; }
  html[lang="ar"] .s1 .c1 { font-size: 70px; font-weight: 500; letter-spacing: 0; top: 222px; }
  html[lang="ar"] .s1 .c2 { font-size: 92px; font-weight: 700; letter-spacing: 0; top: 296px; }
  html[lang="ar"] .s1 .c3 { letter-spacing: 0; font-size: 30px; }
  .s1 .r1 { top: 489px; inset-inline-start: 74px; width: 315px; background: var(--red); }
  .s1 .r2 { top: 489px; inset-inline-start: 406px; width: 53px; background: var(--red); }
  .s1 .p { top: 555px; inset-inline-start: 88px; width: 460px; }
  /* 2 من نحن */
  .s2 .h { top: 131px; inset-inline-start: 588px; }
  .s2 .sub { top: 208px; inset-inline-start: 588px; }
  .s2 .p1 { top: 385px; inset-inline-start: 588px; width: 486px; }
  .s2 .p2 { top: 487px; inset-inline-start: 588px; width: 486px; }
  /* 3 نظرة عامة */
  .s3 .p { top: 236px; inset-inline-start: 80px; width: 700px; }
  .s3 .stat { position: absolute; top: 447px; width: 200px; }
  .s3 .stat .ic { position: static; width: 56px; height: 56px; color: var(--red); }
  .s3 .stat b { display: block; margin-top: 38px; font-size: 44px; line-height: 56px; font-weight: 400; color: #000; }
  .s3 .stat span { display: block; margin-top: 10px; font-size: 18.4px; line-height: 26px; color: var(--ink-2); }
  .s3 .st1 { inset-inline-start: 346px; } .s3 .st1 .ic { margin-inline-start: -6px; }
  .s3 .st2 { inset-inline-start: 579px; } .s3 .st2 .ic { margin-inline-start: 1px; }
  .s3 .st3 { inset-inline-start: 826px; } .s3 .st3 .ic { margin-inline-start: 1px; }
  .s3 .dv { position: absolute; top: 457px; width: 2px; height: 188px; background: #CFCFCF; }
  /* 4 الخدمات */
  .s4 .p { top: 231px; inset-inline-start: 80px; width: 352px; }
  .s4 .svc { position: absolute; width: 250px; }
  .s4 .svc .ic { position: static; width: 60px; height: 50px; }
  .s4 .svc h3 { margin: 16px 0 0; font-size: 22.5px; line-height: 28px; font-weight: 400; }
  .s4 .svc p { margin: 13px 0 0; font-size: 18.4px; line-height: 25.5px; color: var(--ink-2); width: 200px; }
  .s4 .v1 { top: 186px; inset-inline-start: 697px; } .s4 .v2 { top: 186px; inset-inline-start: 1014px; }
  .s4 .v3 { top: 471px; inset-inline-start: 697px; } .s4 .v4 { top: 471px; inset-inline-start: 1014px; }
  .s4 .svc .tm { display: grid; place-items: center; width: 54px; height: 54px; border-radius: 50%; background: var(--red); color: #fff; font-size: 22.5px; margin-top: -4px; margin-bottom: 0; }
  /* 5 الأولويات */
  .s5 .h { top: 148px; inset-inline-start: 175px; }
  .s5 .sub { top: 219px; inset-inline-start: 175px; }
  .s5 .quote { top: 165px; inset-inline-start: 769px; width: 440px; font-size: 22.5px; line-height: 29px; color: var(--red); }
  .s5 .p { top: 245px; inset-inline-start: 769px; width: 450px; }
  .s5 .col { position: absolute; top: 400px; width: 205px; }
  .s5 .col b { display: block; font-size: 44px; line-height: 54px; font-weight: 400; color: var(--red); }
  .s5 .col h3 { margin: 42px 0 0; height: 58px; font-size: 22.5px; line-height: 29px; font-weight: 400; color: var(--navy); }
  .s5 .col p { width: 192px; margin: 13px 0 0; font-size: 18.4px; line-height: 25.5px; color: var(--ink-2); }
  .s5 .k1 { inset-inline-start: 83px; } .s5 .k2 { inset-inline-start: 393px; } .s5 .k3 { inset-inline-start: 703px; } .s5 .k4 { inset-inline-start: 1013px; }
  .s5 .dv { position: absolute; top: 407px; width: 2px; height: 256px; background: #D9D9D9; }
  /* 6 الفرص */
  .s6 .four { position: absolute; top: 268px; inset-inline-start: 80px; width: 204px; height: 268px; }
  .s6 .lbl { top: 568px; inset-inline-start: 80px; width: 235px; text-align: center; font-size: 22.5px; line-height: 29px; color: var(--navy); }
  .s6 .card { position: absolute; width: 412px; height: 202px; background: #fff; }
  .s6 .card .ic { top: 42px; inset-inline-start: 33px; width: 62px; height: 52px; }
  .s6 .card h3 { position: absolute; top: 44px; inset-inline-start: 136px; margin: 0; font-size: 22.5px; line-height: 28px; font-weight: 400; }
  .s6 .card p { position: absolute; top: 85px; inset-inline-start: 136px; margin: 0; width: 245px; font-size: 18.4px; line-height: 25.5px; color: var(--ink-2); }
  .s6 .o1 { top: 222px; inset-inline-start: 400px; } .s6 .o2 { top: 222px; inset-inline-start: 827px; }
  .s6 .o3 { top: 438px; inset-inline-start: 400px; } .s6 .o4 { top: 438px; inset-inline-start: 827px; }
  .s6 .rule { top: 679px; inset-inline-start: 80px; width: 131px; background: var(--navy); }
  .s6 .foot { top: 668px; inset-inline-start: 233px; font-size: 18.4px; line-height: 26px; color: var(--ink-2); white-space: nowrap; }
  /* 7 الإطار الاستراتيجي */
  .s7 .card { position: absolute; top: 245px; width: 296px; height: 372px; background: #fff; }
  .s7 .card h3 { position: absolute; top: 55px; inset-inline-start: 36px; margin: 0; font-size: 22.5px; line-height: 28px; font-weight: 400; }
  .s7 .card p { position: absolute; top: 97px; inset-inline-start: 36px; margin: 0; width: 205px; font-size: 18.4px; line-height: 25.5px; color: var(--ink-2); }
  .s7 .card .ic { top: 282px; inset-inline-start: 31px; width: 60px; height: 52px; }
  .s7 .f1 { inset-inline-start: 57px; } .s7 .f2 { inset-inline-start: 492px; } .s7 .f3 { inset-inline-start: 927px; }
  .s7 .rule { top: 666px; inset-inline-start: 80px; width: 131px; background: var(--red); }
  .s7 .foot { top: 655px; inset-inline-start: 233px; font-size: 18.4px; line-height: 26px; color: #fff; white-space: nowrap; }
  /* 8 نموذج التنفيذ */
  .s8 table { position: absolute; top: 243px; inset-inline-start: 70px; width: 691px; border-collapse: collapse; table-layout: fixed; }
  .s8 th, .s8 td { height: 79px; padding: 0 0 0 20px; padding-inline: 20px 0; text-align: start; font-size: 18.4px; color: var(--ink-2); }
  .s8 th { background: var(--navy); color: #fff; font-size: 22.5px; font-weight: 700; }
  .s8 td:first-child { color: var(--navy); font-weight: 700; }
  .s8 tr:nth-child(odd) td { background: #DADFE3; }
  .s8 .c1 { width: 204px; } .s8 .c2 { width: 225px; }
  .s8 .h3 { top: 248px; inset-inline-start: 833px; width: 230px; font-size: 22.5px; line-height: 29px; color: var(--navy); }
  .s8 .p1 { top: 331px; inset-inline-start: 833px; width: 266px; }
  .s8 .p2 { top: 459px; inset-inline-start: 833px; width: 272px; }
  /* 9 قياس النجاح */
  .s9 .m { position: absolute; inset-inline-start: 80px; width: 560px; }
  .s9 .m b { position: absolute; top: 0; inset-inline-start: 0; font-size: 44px; line-height: 52px; font-weight: 400; }
  .s9 .m h3 { position: absolute; top: 0; inset-inline-start: 127px; margin: 0; font-size: 22.5px; line-height: 28px; font-weight: 400; white-space: nowrap; }
  .s9 .m p { position: absolute; top: 32px; inset-inline-start: 127px; margin: 0; font-size: 18.4px; line-height: 25.5px; color: var(--ink-2); white-space: nowrap; }
  .s9 .m1 { top: 237px; } .s9 .m2 { top: 342px; } .s9 .m3 { top: 446px; } .s9 .m4 { top: 551px; }
  .s9 .m4 b { color: #000; }
  .s9 .donut { position: absolute; top: 124px; inset-inline-start: 692px; width: 504px; height: 504px; }
  .s9 .donut text { font-weight: 700; font-size: 22px; fill: #fff; font-family: var(--font); }
  /* 10 خارطة الطريق */
  .s10 .h { top: 61px; inset-inline-start: 892px; }
  .s10 .sub { top: 134px; inset-inline-start: 887px; }
  .s10 .date { position: absolute; margin: 0; inset-inline-start: 47px; font-size: 19px; line-height: 25px; color: var(--red); }
  .s10 .dot { position: absolute; inset-inline-start: 114px; width: 42px; height: 42px; border-radius: 50%; background: #fff; }
  .s10 .dot::after { content: ""; position: absolute; inset: 11.5px; border-radius: 50%; background: var(--red); }
  .s10 .vline { position: absolute; top: 95px; inset-inline-start: 134px; width: 2px; height: 552px; background: #44546A; }
  .s10 .ahead { position: absolute; top: 640px; inset-inline-start: 129px; width: 12px; height: 12px; border-inline-end: 2px solid #44546A; border-bottom: 2px solid #44546A; transform: rotate(45deg); }
  html[dir="rtl"] .s10 .ahead { transform: rotate(-45deg); }
  .s10 .dash { position: absolute; inset-inline-start: 27px; width: 730px; border-top: 1.5px dashed #C4C4C4; }
  .s10 .ms h3 { position: absolute; inset-inline-start: 187px; margin: 0; font-size: 22.5px; line-height: 28px; font-weight: 400; color: var(--navy); white-space: nowrap; }
  .s10 .ms p { position: absolute; inset-inline-start: 187px; margin: 0; width: 525px; font-size: 18.4px; line-height: 25.5px; color: var(--ink-2); }
  .s10 .cal { top: 237px; inset-inline-start: 896px; width: 42px; height: 40px; color: var(--red); }
  .s10 .big { top: 299px; inset-inline-start: 893px; font-size: 44px; line-height: 56px; color: var(--navy); white-space: nowrap; }
  .s10 .p { top: 372px; inset-inline-start: 892px; width: 340px; }
  /* 11 الفصل التالي */
  .s11 .big { top: 292px; inset-inline-start: 80px; font-size: 46px; line-height: 57px; color: var(--red); white-space: nowrap; }
  .s11 .p { top: 437px; inset-inline-start: 80px; width: 490px; }
  .s11 .card { position: absolute; inset-inline-start: 661px; width: 577px; height: 188px; background: #fff; }
  .s11 .card .ic { top: 46px; inset-inline-start: 36px; width: 60px; height: 56px; }
  .s11 .card h3 { position: absolute; top: 47px; inset-inline-start: 142px; margin: 0; font-size: 22.5px; line-height: 28px; font-weight: 400; white-space: nowrap; }
  .s11 .card p { position: absolute; top: 89px; inset-inline-start: 142px; margin: 0; width: 395px; font-size: 18.4px; line-height: 25.5px; color: var(--ink-2); }
  .s11 .n1 { top: 69px; } .s11 .n2 { top: 275px; } .s11 .n3 { top: 481px; }
  /* 12 التواصل */
  .s12 .logo { top: 92px; inset-inline-start: 120px; }
  .s12 .kick { top: 307px; inset-inline-start: 109px; font-size: 28px; line-height: 38px; color: var(--red); white-space: nowrap; }
  .s12 .big { top: 357px; inset-inline-start: 107px; font-size: 60px; line-height: 63px; font-weight: 400; letter-spacing: -1.2px; color: #000; }
  html[lang="ar"] .s12 .big { letter-spacing: 0; font-weight: 500; }
  .s12 .ci { position: absolute; top: 539px; }
  .s12 .ci .ic { position: static; width: 28px; height: 28px; color: var(--sky); }
  .s12 .ci span { display: block; margin-top: 16px; font-size: 18px; line-height: 26px; color: var(--ink-2); white-space: nowrap; }
  .s12 .ci i { display: block; margin-top: 12px; margin-inline-start: -5px; width: 53px; height: 2px; background: var(--sky); }
  .s12 .e1 { inset-inline-start: 108px; } .s12 .e2 { inset-inline-start: 405px; }"""


def ic(name, cls, style=''):
    return '<span class="ic %s"%s>%s</span>' % (cls, (' style="%s"' % style) if style else '', ICONS[name])


# ---------- الشرائح ----------
S1 = deco(frame_line(48, 48, 1033, 672)
          + rect(779, 110, 250, 250, Y) + poly([(1029, 110), (1029, 360), (779, 360)], N) + circ(852, 190, 32, W)
          + rect(1029, 110, 251, 250, W) + poly([(1029, 110), (1280, 361), (1029, 361)], N) + circ(1202, 190, 32, R)
          + rect(779, 360, 250, 250, W) + poly([(779, 360), (1029, 360), (1029, 610)], N) + circ(852, 542, 32, N)
          + rect(1029, 360, 251, 250, Y) + rect(1070, 400, 169, 170, W)
          + corner_top(0)
          + rect(1033, 610, 122, 110, N) + rect(1033, 610, 59, 110, W) + poly([(1040, 610), (1088, 610), (1064, 636)], '#EDEDED')
          + poly([(1033, 721), (1075, 679), (1117, 721)], Y) + poly([(1090, 610), (1133, 652), (1090, 695), (1047, 652)], W)
          + poly([(1091, 632), (1112, 652), (1091, 673), (1070, 652)], R)
          + rect(1155, 610, 125, 110, N) + rect(1170, 636, 84, 90, R) + rect(1191, 657, 42, 41, N)) + """
    <div class="logo">""" + LOGO + """<span>§LOGO§</span></div>
    <h1 class="t c1">§C1§</h1>
    <p class="t c2">§C2§</p>
    <p class="t c3">§C3§</p>
    <i class="rule r1"></i><i class="rule r2"></i>
    <p class="t p">§C4§</p>
  """

S2 = deco('<path d="M445,63 H1216 V592" fill="none" stroke="#fff" stroke-width="2"/>'
          + rect(0, 0, 222, 222, Y) + qdisc(0, 0, 222, 'br', LG) + qdisc(0, 0, 150, 'br', N) + qdisc(0, 0, 75, 'br', R)
          + dots(222, 0, 223, 37, DOTS_B, N)
          + rect(0, 222, 222, 223, W) + poly([(0, 222), (0, 445), (222, 445)], R) + poly([(0, 222), (222, 320), (222, 445)], N)
          + rect(222, 222, 223, 223, W) + poly([(222, 222), (222, 445), (445, 445)], Y) + poly([(445, 222), (333.5, 333.5), (445, 445)], N)
          + rect(0, 445, 111, 111, G) + rect(111, 445, 111, 111, G) + rect(0, 556, 222, 111, R)
          + lens((0, 556), (111, 445), 111, N) + lens((111, 556), (222, 445), 111, Y) + lens((0, 556), (111, 667), 111, N) + lens((111, 556), (222, 667), 111, Y)
          + qdisc(222, 445, 222, 'br', W) + qdisc(222, 445, 111, 'br', R)
          + poly([(1153, 0), (1153, 127), (1280, 127)], N) + rect(1216, 0, 64, 63, W) + poly([(1280, 0), (1280, 63), (1216, 63)], R)
          + corner_tris(592)) + """
    <h1 class="t h">§T2§</h1>
    <p class="t sub">§SUB§</p>
    <p class="t p p1">§P2A§</p>
    <p class="t p p2">§P2A§</p>
  """

S3 = deco(rect(0, 360, 1280, 360, W)
          + qdisc(1057, 0, 218, 'bl', W) + qdisc(1057, 0, 110, 'bl', R) + rect(1057, 0, 111, 218, R)
          + lens((1057, 108), (1167, -2), 110, N) + lens((1168, -2), (1279, 108), 110, N)
          + lens((1057, 218), (1168, 108), 110, Y) + lens((1168, 108), (1279, 218), 110, Y)
          + rect(0, 410, 250, 250, R)
          + '<path d="M0,410 H125 A125,125 0 0 1 250,535 H0 Z" fill="%s"/>' % Y
          + '<path d="M0,535 H250 A125,125 0 0 1 125,660 H0 Z" fill="%s"/>' % N
          + '<path d="M0,448 H140 A92,92 0 0 1 140,632 H0 M0,463 H130 A77,77 0 0 1 130,617 H0" fill="none" stroke="#fff" stroke-width="2.5"/>'
          + lens((0, 535), (57, 478), 57, W) + lens((70, 535), (127, 478), 57, W) + lens((0, 535), (57, 592), 57, W) + lens((70, 535), (127, 592), 57, W)
          + star(147, 535, 31, W)
          + rect(1154, 410, 126, 252, Y) + qdisc(1153, 535, 107, 'tl', N) + qdisc(1153, 535, 62, 'tl', LG)
          + qdisc(1154, 535, 126, 'tr', R) + qdisc(1154, 535, 95, 'tr', W) + qdisc(1154, 535, 62, 'tr', R)
          + qdisc(1153, 535, 62, 'bl', R) + qdisc(1154, 535, 62, 'br', N) + qdisc(1280, 662, 62, 'tl', R)
          + '<path d="M1153.5,410 V662" stroke="#fff" stroke-width="2"/>') + """
    <h1 class="t h">§T3§</h1>
    <p class="t sub">§SUB§</p>
    <p class="t p">§P3§</p>
    <div class="stat st1">""" + ic('building', '') + """<b>§N1§</b><span>§L1§</span></div>
    <i class="dv" style="inset-inline-start:517px"></i>
    <div class="stat st2">""" + ic('people', '') + """<b>§N2§</b><span>§L2§</span></div>
    <i class="dv" style="inset-inline-start:752px"></i>
    <div class="stat st3">""" + ic('city', '') + """<b>§N3§</b><span>§L3§</span></div>
  """


def svc(n, icon, cls):
    inner = '<span class="ic tm">TM</span>' if icon == 'tm' else ic(icon, cls)
    return '<div class="svc v%d">%s<h3 class="%s">§SV%d§</h3><p>§SP§</p></div>' % (n, inner, cls, n)


S4 = deco(rect(640, 0, 640, 143, N) + rect(682, 62, 386, 2, Y)
          + rect(628, 143, 652, 577, W) + rect(952, 143, 2, 577, '#E6E6E6') + rect(628, 418, 652, 2, '#E6E6E6')
          + rect(0, 469, 126, 126, R) + poly([(126, 469), (126, 595), (0, 595)], Y)
          + rect(126, 469, 125, 126, Y) + half(126, 532, 63, 'r', N) + half(251, 532, 63, 'l', R)
          + petals(251, 469, 126, G, R) + qring(377, 595, 125, 78, 'tr', Y)
          + rect(0, 595, 126, 125, N) + lens((0, 595), (126, 721), 126, G)
          + dots(126, 595, 125, 14, DOTS_A, R)
          + rect(251, 595, 126, 125, Y) + qdisc(377, 720, 126, 'tl', N)
          + rect(377, 595, 125, 125, N) + qdisc(377, 720, 85, 'tr', G) + poly([(428, 615), (481, 615), (481, 668)], Y)
          + poly([(502, 595), (565, 657), (502, 657)], R) + poly([(565, 595), (627, 657), (565, 657)], N)
          + poly([(502, 657), (565, 720), (502, 720)], Y) + poly([(565, 657), (627, 720), (565, 720)], N)) + """
    <h1 class="t h">§T4§</h1>
    <p class="t sub">§SUB§</p>
    <p class="t p">§P4§</p>
    """ + svc(1, 'chess', 'navy') + svc(2, 'tm', 'red') + svc(3, 'monitor', 'gold') + svc(4, 'chat', 'sky') + """
  """


def prio(n):
    return '<div class="col k%d"><b>0%d</b><h3>§PR%d§</h3><p>§PP§</p></div>' % (n, n, n)


S5 = deco(frame_line(33, 32, 1248, 688)
          + qdisc(114, 114, 114, 'tl', R) + rect(114, 0, 114, 114, Y) + qdisc(114, 114, 114, 'tr', N)
          + rect(0, 114, 114, 114, Y) + qdisc(114, 114, 114, 'bl', N) + circ(114, 114, 50, W) + circ(114, 114, 31, Y)
          + rect(228, 0, 113, 114, N) + poly([(228, 0), (228, 114), (341, 114)], R) + circ(285, 57, 22, W)
          + petals(0, 228, 114, G, R) + petals(1154, 0, 126, G, R)) + """
    <h1 class="t h">§T5§</h1>
    <p class="t sub">§SUB§</p>
    <p class="t quote">§Q5§</p>
    <p class="t p">§P5§</p>
    """ + prio(1) + '<i class="dv" style="inset-inline-start:329px"></i>' + prio(2) + '<i class="dv" style="inset-inline-start:639px"></i>' + prio(3) + '<i class="dv" style="inset-inline-start:949px"></i>' + prio(4) + """
  """

FOUR = ('<svg class="four" viewBox="80 268 204 268" aria-hidden="true">'
        '<path d="M80,437 V422 C121,375 170,312 197,268 H200 V345 C175,375 156,408 133,437 Z" fill="#003D64"/>'
        '<rect x="80" y="437" width="204" height="43" fill="#003D64"/>'
        '<polygon points="80,480 130,437 284,437 226,480" fill="#FFC501"/>'
        '<rect x="198" y="268" width="52" height="170" fill="#003D64"/>'
        '<path d="M198,448 V436 Q198,425 209,425 H239 Q250,425 250,436 V448 Z" fill="#FFC501"/>'
        '<path d="M198,535 V449 Q198,437 210,437 H238 Q250,437 250,449 V535 Z" fill="#003D64"/></svg>')


def opp(n, icon, cls):
    return '<div class="card o%d">%s<h3 class="%s">§OP%d§</h3><p>§OPP§</p></div>' % (n, ic(icon, cls), cls, n)


S6 = deco(poly([(908, 0), (970, 63), (908, 63)], R) + poly([(970, 0), (1033, 63), (970, 63)], N)
          + poly([(908, 63), (970, 125), (908, 125)], Y) + poly([(970, 63), (1033, 125), (970, 125)], N)
          + rect(1033, 0, 125, 125, R) + poly([(1158, 0), (1158, 125), (1033, 125)], Y)
          + rect(1158, 0, 122, 125, Y) + half(1158, 62.5, 62.5, 'r', N) + circ(1285, 62.5, 62.5, R)) + """
    <h1 class="t h">§T6§</h1>
    <p class="t sub">§SUB§</p>
    """ + FOUR + """
    <p class="t lbl">§LB6§</p>
    """ + opp(1, 'coins', 'navy') + opp(2, 'headset', 'red') + opp(3, 'globe', 'yel') + opp(4, 'network', 'sky') + """
    <i class="rule"></i>
    <p class="t foot">§F6§</p>
  """


def arrow(x):
    return poly([(x + 15, 380), (x + 60, 425), (x + 15, 470)], N) + poly([(x, 380), (x + 45, 425), (x, 470)], Y)


def frm(n, icon, cls):
    return '<div class="card f%d"><h3 class="%s">§FR%d§</h3><p>§FP§</p>%s</div>' % (n, cls, n, ic(icon, cls))


S7 = deco(rect(0, 518, 1280, 202, N)
          + qring(903, 0, 125, 74, 'bl', Y) + petals(903, 0, 126, Y, R)
          + rect(1029, 0, 125, 126, N) + half(1029, 63, 63, 'r', W) + half(1154, 63, 63, 'l', Y)
          + rect(1154, 0, 126, 126, W) + poly([(1280, 0), (1280, 126), (1154, 126)], R)
          + arrow(400) + arrow(834)) + """
    <h1 class="t h">§T7§</h1>
    <p class="t sub">§SUB§</p>
    """ + frm(1, 'brain', 'navy') + frm(2, 'chevrons', 'red flip') + frm(3, 'chess', 'yel') + """
    <i class="rule"></i>
    <p class="t foot">§F7§</p>
  """

S8 = deco(frame_line(33, 32, 1248, 688)
          + petals(938, 0, 114, R, G)
          + rect(1052, 0, 113, 114, Y) + qdisc(1165, 114, 113, 'tl', N) + qdisc(1165, 114, 115, 'tr', R)
          + rect(1165, 114, 115, 114, Y) + qdisc(1165, 114, 114, 'br', N) + circ(1165, 114, 50, W) + circ(1165, 114, 31, Y)
          + rect(1165, 228, 115, 114, R) + poly([(1280, 228), (1280, 342), (1165, 342)], N) + circ(1222, 285, 22, W)
          + rect(902, 595, 127, 125, Y) + qdisc(1029, 720, 127, 'tl', N)
          + rect(1029, 595, 125, 125, N) + qdisc(1029, 720, 85, 'tr', G) + poly([(1077, 615), (1132, 615), (1132, 668)], Y)
          + corner_tris(595)) + """
    <h1 class="t h">§T8§</h1>
    <p class="t sub">§SUB§</p>
    <table>
      <tr><th class="c1">§TH1§</th><th class="c2">§TH2§</th><th>§TH3§</th></tr>
      <tr><td>§R1A§</td><td>§R1B§</td><td>§R1C§</td></tr>
      <tr><td>§R2A§</td><td>§R2B§</td><td>§R2C§</td></tr>
      <tr><td>§R3A§</td><td>§R3B§</td><td>§R3C§</td></tr>
      <tr><td>§R4A§</td><td>§R4B§</td><td>§R4C§</td></tr>
    </table>
    <p class="t h3">§H8§</p>
    <p class="t p p1">§P8A§</p>
    <p class="t p p2">§P8B§</p>
  """


def meas(n, cls):
    return '<div class="m m%d"><b class="%s" data-k="%d">§MV%d§</b><h3 class="%s">§MS%d§</h3><p>§MP§</p></div>' % (n, cls, n - 1, n, cls if n < 4 else 'navy', n)


S9 = deco(frame_line(33, 32, 1248, 688) + poly([(63, 657), (63, 720), (0, 720)], R)) + """
    <h1 class="t h">§T9§</h1>
    <p class="t sub">§SUB§</p>
    """ + meas(1, 'red') + meas(2, 'yel') + meas(3, 'sky') + meas(4, '') + """
    <svg class="donut" id="donut" viewBox="-252 -252 504 504" role="img" aria-label="§DONUT§"></svg>
  """


def ms(n, top):
    return ('<p class="date" style="top:%dpx">§D%dM§<br>§D%dY§</p><i class="dot" style="top:%dpx"></i>'
            '<div class="ms"><h3 style="top:%dpx">§MH%d§</h3><p style="top:%dpx">§MSP§</p></div>') % (top - 13, n, n, top - 21, top - 14, n, top + 28)


S10 = deco('<defs><linearGradient id="lg10" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F2F2F2"/><stop offset=".91" stop-color="#F2F2F2"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient></defs>'
           + rect(0, 0, 898, 720, 'url(#lg10)') + rect(898, 0, 382, 720, W)
           + rect(903, 594, 126, 126, N) + lens((903, 594), (1029, 720), 126, G)
           + dots(1029, 594, 125, 14, DOTS_A, R)
           + rect(1154, 594, 126, 126, Y) + qdisc(1280, 720, 126, 'tl', N)
           + rect(1154, 469, 126, 125, N) + qdisc(1154, 594, 85, 'tr', W) + poly([(1204, 490), (1259, 490), (1259, 545)], Y)) + """
    <i class="vline"></i><i class="ahead"></i>
    <i class="dash" style="top:258px"></i><i class="dash" style="top:485px"></i>
    """ + ms(1, 74) + ms(2, 301) + ms(3, 528) + """
    <h1 class="t h">§T10§</h1>
    <p class="t sub">§SUB§</p>
    """ + ic('calendar', 'cal') + """
    <p class="t big">§BIG10§</p>
    <p class="t p">§P10§</p>
  """


def nxt(n, icon, cls):
    return '<div class="card n%d">%s<h3 class="%s">§NX%d§</h3><p>§NXP§</p></div>' % (n, ic(icon, cls), cls, n)


S11 = deco(rect(762, 0, 518, 720, N) + corner_top(12)
           + rect(0, 582, 137, 138, Y) + qdisc(0, 582, 137, 'br', LG) + qdisc(0, 582, 92, 'br', N) + qdisc(0, 582, 47, 'br', R)
           + dots(137, 582, 137, 23, DOTS_B, N) + petals(274, 582, 137, G, R) + qring(411, 720, 137, 87, 'tr', Y)) + """
    <h1 class="t h">§T11§</h1>
    <p class="t sub">§SUB§</p>
    <p class="t big">§BIG11§</p>
    <p class="t p">§P11§</p>
    """ + nxt(1, 'target', 'navy') + nxt(2, 'handshake', 'red') + nxt(3, 'pie', 'yel') + """
  """

S12 = deco(rect(0, 0, 784, 720, W) + frame_line(48, 48, 784, 672, '#D6D6D6', 1.5)
           + rect(784, 0, 496, 720, '#EEEEEE')
           + rect(784, 0, 124, 126, N) + qdisc(784, 126, 84, 'tr', '#EEEEEE') + poly([(834, 13), (889, 13), (889, 68)], Y)
           + poly([(908, 0), (971, 63), (908, 63)], W) + poly([(908, 63), (971, 126), (908, 126)], Y)
           + poly([(971, 0), (1034, 63), (971, 63)], N) + poly([(971, 63), (1034, 126), (971, 126)], N)
           + qring(1157, 0, 125, 74, 'bl', Y) + petals(1157, 0, 123, Y, R)
           + qdisc(784, 720, 418, 'tr', N) + qdisc(784, 720, 245, 'tr', W) + qdisc(784, 720, 124, 'tr', R)
           + poly([(1032, 596), (1156, 472), (1156, 596)], Y) + poly([(1156, 472), (1280, 472), (1156, 596)], N)
           + poly([(1032, 596), (1156, 596), (1032, 720)], N) + poly([(1156, 596), (1156, 720), (1032, 720)], W)
           + poly([(1156, 596), (1280, 596), (1156, 720)], N) + poly([(1280, 596), (1280, 720), (1156, 720)], R)) + """
    <div class="logo">""" + LOGO + """<span>§LOGO§</span></div>
    <p class="t kick">§K12§</p>
    <h1 class="t big">§BIG12§</h1>
    <div class="ci e1">""" + ic('mail', '') + """<span>§EM§</span><i></i></div>
    <div class="ci e2">""" + ic('phone', '') + """<span dir="ltr">+1 (234) 567 8901</span><i></i></div>
  """

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]


SAMPLE_AR = 'هذا نص توضيحي. أضف النص المطلوب هنا.'
STR = {
    'en': {
        'LOGO': 'Your company<br>logo here', 'C1': 'LIGHT GEOMETRY', 'C2': 'AESTHETIC', 'C3': 'PRESENTATION TEMPLATE',
        'C4': 'This is  a sample text. Add your desired text here.<br>Add text here. Add text here. This is a sample text.',
        'SUB': 'Add subheading here.',
        'T2': 'About Us', 'P2A': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add text here. Add your desired text here. This is a sample text.',
        'T3': 'Company Overview', 'P3': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add text here. Add your desired text here. This is a sample text. Add your desired text here.',
        'N1': '2018', 'L1': 'Founded', 'N2': '125', 'L2': 'Employees', 'N3': '18', 'L3': 'Office Branch',
        'T4': 'Our Service', 'P4': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add text here.',
        'SV1': 'Strategy', 'SV2': 'Branding', 'SV3': 'Digital', 'SV4': 'Consulting', 'SP': 'This is a sample text. Add text here. Add your desired text.',
        'T5': 'Strategic Priorities', 'Q5': 'Understanding the problem is the first step toward building a better solution.',
        'P5': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add text here.',
        'PR1': 'Strengthen the<br>Core', 'PR2': 'Accelerate<br>Growth', 'PR3': 'Improve<br>Experience', 'PR4': 'Build<br>Capability',
        'PP': 'This is a sample text. Add text here. Add your desired text.',
        'T6': 'Opportunity Landscape', 'LB6': 'Where Growth<br>Can Be Unlocked',
        'OP1': 'Market', 'OP2': 'Customers', 'OP3': 'Offering', 'OP4': 'Capability', 'OPP': 'This is a sample text. Add text here. Add text here. Add your desired text here.',
        'F6': 'The strongest opportunity sits at the intersection of market demand, customer value, and organizational capability.',
        'T7': 'Strategic Framework', 'FR1': 'Insight', 'FR2': 'Direction', 'FR3': 'Action',
        'FP': 'This is a sample text. Add text here. Add your desired text here. This is a sample text.',
        'F7': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text. Add text here.',
        'T8': 'Execution Model', 'TH1': 'Phase', 'TH2': 'Focus', 'TH3': 'Outcome',
        'R1A': 'Align', 'R1B': 'Set direction', 'R1C': 'Shared priorities', 'R2A': 'Activate', 'R2B': 'Start initiatives', 'R2C': 'Action in motion',
        'R3A': 'Accelerate', 'R3B': 'Scale execution', 'R3C': 'Faster progress', 'R4A': 'Optimize', 'R4B': 'Improve results', 'R4C': 'Sustainable impact',
        'H8': 'One connected<br>execution cycle', 'P8A': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here.',
        'P8B': 'Add text here. This is a sample text. Add your desired text here. Add your text here.',
        'T9': 'Measuring Success', 'MV1': '35%', 'MV2': '25%', 'MV3': '20%', 'MV4': '20%',
        'MS1': 'Growth', 'MS2': 'Customer', 'MS3': 'Efficiency', 'MS4': 'Capability', 'MP': 'Add text here. Add your desired text here.',
        'DONUT': 'Doughnut chart of success measures',
        'T10': 'Roadmap', 'D1M': 'JAN', 'D2M': 'JUL', 'D3M': 'OCT', 'D1Y': '2026', 'D2Y': '2026', 'D3Y': '2026',
        'MH1': 'Establish Strategic Direction', 'MH2': 'Accelerate Business Momentum', 'MH3': 'Optimize Sustainable Performance',
        'MSP': 'This is a sample text. Add text here. Add your desired text. Add text here. Add your desired text. Add your desired text. Add your desired text. This is a sample text. This is a sample text. This is a sample text.',
        'BIG10': '12 Months', 'P10': 'This is a sample text. Add text here. Add your desired text. Add text here.',
        'T11': 'The Next Chapter', 'BIG11': 'The Next Move<br>Is Not More Strategy.',
        'P11': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add text here. Add your desired text here. This is a sample text.',
        'NX1': 'Focus on What Matters', 'NX2': 'Connect Teams Around Goals', 'NX3': 'Measure Business Progress',
        'NXP': 'This is a sample text. Add text here. Add text here. Add your desired text here.',
        'K12': 'GET IN TOUCH', 'BIG12': 'Momentum for<br>what comes next.', 'EM': 'Add your email here',
    },
    'ar': {
        'LOGO': 'شعار شركتك<br>هنا', 'C1': 'الهندسة الخفيفة', 'C2': 'الجمالية', 'C3': 'قالب عرض تقديمي',
        'C4': SAMPLE_AR + '<br>أضف النص هنا. أضف النص هنا. هذا نص توضيحي.',
        'SUB': 'أضف عنوانًا فرعيًا هنا.',
        'T2': 'من نحن', 'P2A': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص هنا. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'T3': 'نظرة عامة على الشركة', 'P3': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص هنا. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'N1': '<bdi dir="ltr">2018</bdi>', 'L1': 'سنة التأسيس', 'N2': '<bdi dir="ltr">125</bdi>', 'L2': 'موظفًا', 'N3': '<bdi dir="ltr">18</bdi>', 'L3': 'فرعًا',
        'T4': 'خدماتنا', 'P4': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص هنا.',
        'SV1': 'الاستراتيجية', 'SV2': 'العلامة التجارية', 'SV3': 'الرقمنة', 'SV4': 'الاستشارات', 'SP': 'هذا نص توضيحي. أضف النص هنا. أضف النص المطلوب.',
        'T5': 'الأولويات الاستراتيجية', 'Q5': 'فهم المشكلة هو الخطوة الأولى نحو بناء حل أفضل.',
        'P5': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص هنا.',
        'PR1': 'تعزيز<br>الأساس', 'PR2': 'تسريع<br>النمو', 'PR3': 'تحسين<br>التجربة', 'PR4': 'بناء<br>القدرات',
        'PP': 'هذا نص توضيحي. أضف النص هنا. أضف النص المطلوب.',
        'T6': 'خريطة الفرص', 'LB6': 'حيث يمكن<br>إطلاق النمو',
        'OP1': 'السوق', 'OP2': 'العملاء', 'OP3': 'العرض', 'OP4': 'القدرات', 'OPP': 'هذا نص توضيحي. أضف النص هنا. أضف النص هنا. أضف النص المطلوب هنا.',
        'F6': 'تكمن أقوى الفرص عند تقاطع طلب السوق وقيمة العميل وقدرات المؤسسة.',
        'T7': 'الإطار الاستراتيجي', 'FR1': 'الرؤية المتبصّرة', 'FR2': 'التوجّه', 'FR3': 'التنفيذ',
        'FP': 'هذا نص توضيحي. أضف النص هنا. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'F7': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي. أضف النص هنا.',
        'T8': 'نموذج التنفيذ', 'TH1': 'المرحلة', 'TH2': 'التركيز', 'TH3': 'النتيجة',
        'R1A': 'المواءمة', 'R1B': 'تحديد التوجّه', 'R1C': 'أولويات مشتركة', 'R2A': 'التفعيل', 'R2B': 'إطلاق المبادرات', 'R2C': 'عمل قيد التنفيذ',
        'R3A': 'التسريع', 'R3B': 'توسيع التنفيذ', 'R3C': 'تقدّم أسرع', 'R4A': 'التحسين', 'R4B': 'تحسين النتائج', 'R4C': 'أثر مستدام',
        'H8': 'دورة تنفيذ<br>واحدة مترابطة', 'P8A': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'P8B': 'أضف النص هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا.',
        'T9': 'قياس النجاح', 'MV1': '<bdi dir="ltr">35%</bdi>', 'MV2': '<bdi dir="ltr">25%</bdi>', 'MV3': '<bdi dir="ltr">20%</bdi>', 'MV4': '<bdi dir="ltr">20%</bdi>',
        'MS1': 'النمو', 'MS2': 'العملاء', 'MS3': 'الكفاءة', 'MS4': 'القدرات', 'MP': 'أضف النص هنا. أضف النص المطلوب هنا.',
        'DONUT': 'رسم حلقي لمؤشرات النجاح',
        'T10': 'خارطة الطريق', 'D1M': 'يناير', 'D2M': 'يوليو', 'D3M': 'أكتوبر', 'D1Y': '<bdi dir="ltr">2026</bdi>', 'D2Y': '<bdi dir="ltr">2026</bdi>', 'D3Y': '<bdi dir="ltr">2026</bdi>',
        'MH1': 'تحديد التوجّه الاستراتيجي', 'MH2': 'تسريع زخم الأعمال', 'MH3': 'تحسين الأداء المستدام',
        'MSP': 'هذا نص توضيحي. أضف النص هنا. أضف النص المطلوب. أضف النص هنا. أضف النص المطلوب. أضف النص المطلوب. أضف النص المطلوب. هذا نص توضيحي. هذا نص توضيحي. هذا نص توضيحي.',
        'BIG10': '<bdi dir="ltr">12</bdi> شهرًا', 'P10': 'هذا نص توضيحي. أضف النص هنا. أضف النص المطلوب. أضف النص هنا.',
        'T11': 'الفصل التالي', 'BIG11': 'الخطوة التالية<br>ليست مزيدًا من الاستراتيجية.',
        'P11': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص هنا. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'NX1': 'التركيز على ما يهم', 'NX2': 'ربط الفرق حول الأهداف', 'NX3': 'قياس تقدّم الأعمال',
        'NXP': 'هذا نص توضيحي. أضف النص هنا. أضف النص هنا. أضف النص المطلوب هنا.',
        'K12': 'تواصل معنا', 'BIG12': 'زخمٌ لما<br>هو قادم.', 'EM': 'أضف بريدك الإلكتروني هنا',
    },
}

JSON_BLOCKS = {'chart-data': {
    'en': {'labels': ['Growth', 'Customer', 'Efficiency', 'Capability'], 'values': [35, 25, 20, 20], 'colors': ['#FF4F3B', '#FFC501', '#003D64', '#0AB4F0']},
    'ar': {'labels': ['النمو', 'العملاء', 'الكفاءة', 'القدرات'], 'values': [35, 25, 20, 20], 'colors': ['#FF4F3B', '#FFC501', '#003D64', '#0AB4F0']},
}}

EXTRA_SCRIPT = """  // الرسم الحلقي لشريحة «قياس النجاح»: يبدأ من الأعلى باتجاه عقارب الساعة (عكسه للعربية)
  function drawDonut() {
    var svg = document.getElementById('donut'); if (!svg) return;
    var d = JSON.parse(document.getElementById('chart-data').textContent);
    var tot = d.values.reduce(function (a, b) { return a + b; }, 0), R1 = 252, R0 = 121, a0 = 0, out = '';
    function pt(r, a) { var s = RTL ? -1 : 1; return [(s * r * Math.sin(a)).toFixed(2), (-r * Math.cos(a)).toFixed(2)]; }
    d.values.forEach(function (v, i) {
      var a1 = a0 + v / tot * Math.PI * 2, big = a1 - a0 > Math.PI ? 1 : 0, sw = RTL ? 0 : 1;
      var p1 = pt(R1, a0), p2 = pt(R1, a1), p3 = pt(R0, a1), p4 = pt(R0, a0), m = pt(186, (a0 + a1) / 2);
      out += '<path fill="' + d.colors[i] + '" d="M' + p1 + ' A' + R1 + ',' + R1 + ' 0 ' + big + ' ' + sw + ' ' + p2 + ' L' + p3 + ' A' + R0 + ',' + R0 + ' 0 ' + big + ' ' + (1 - sw) + ' ' + p4 + ' Z"/>';
      out += '<text x="' + m[0] + '" y="' + m[1] + '" text-anchor="middle" dominant-baseline="central" direction="ltr">' + v + '%</text>';
      a0 = a1;
    });
    svg.innerHTML = out;
  }
  drawDonut();"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🔷',
    'name': 'جماليات الهندسة الخفيفة', 'nameEn': 'Light Geometry Aesthetic',
    'description': 'اثنتا عشرة شريحة بزخارف هندسية: غلاف، تعريف، أرقام، خدمات، أولويات، فرص، إطار، جدول تنفيذ، رسم حلقي، خارطة طريق، تواصل',
    'descriptionEn': '12 geometric slides: cover, about, key figures, services, priorities, framework, table, donut, roadmap, contact',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'من نحن', 'titleEn': 'About Us'},
        {'title': 'نظرة عامة على الشركة', 'titleEn': 'Company Overview', 'needsData': True},
        {'title': 'خدماتنا', 'titleEn': 'Our Service'},
        {'title': 'الأولويات الاستراتيجية', 'titleEn': 'Strategic Priorities'},
        {'title': 'خريطة الفرص', 'titleEn': 'Opportunity Landscape'},
        {'title': 'الإطار الاستراتيجي', 'titleEn': 'Strategic Framework'},
        {'title': 'نموذج التنفيذ', 'titleEn': 'Execution Model'},
        {'title': 'قياس النجاح', 'titleEn': 'Measuring Success', 'needsData': True},
        {'title': 'خارطة الطريق', 'titleEn': 'Roadmap'},
        {'title': 'الفصل التالي', 'titleEn': 'The Next Chapter'},
        {'title': 'تواصل معنا', 'titleEn': 'Get in Touch'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وطبقات الزخارف الهندسية .deco وغيّر النصوص والأرقام فقط؛ قيم الرسم الحلقي ونسبه في كتلة chart-data وتوافقها النسب المكتوبة بجانبه.',
}
