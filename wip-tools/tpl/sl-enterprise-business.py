# -*- coding: utf-8 -*-
# نموذج «أعمال المؤسسات»: إحدى عشرة شريحة بأسلوب مؤسسي أزرق — عرض القيمة بشبكة صور، ملخص تنفيذي، نظرة عامة على المؤسسة،
# سياق الأعمال والتحديات، الأهداف الاستراتيجية، الحل المقترح، خارطة طريق التنفيذ، نموذج التشغيل، مؤشرات الأداء، المخاطر، والخلاصة.
KEY = 'sl-enterprise-business'
TITLE = {'ar': 'عرض أعمال المؤسسات', 'en': 'Enterprise Business Presentation'}
COMMENT = 'نموذج «أعمال المؤسسات»: خلفية بيضاء، عناوين بتدرّج أزرق أفقي (جزء غامق وجزء خفيف)، أشرطة مائلة متدرّجة من الأزرق الداكن إلى السماوي مع خطوط رفيعة، وصور مكتبية مقصوصة بأشكال مائلة. الزخارف والصور المائلة تنعكس في العربية.'
VARS = '--ink: #000000; --tx: #000000; --muted: #444444; --navy: #2C4F77; --navy-2: #1F3B5C; --accent: #2C4F77; --sky: #4EA8CF; --mid: #2390BA; --bg: #FFFFFF;'

A = '/templates/freeform/sl-enterprise-business/assets/'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

# ---------- الأيقونات (SVG مضمّن بلون currentColor) ----------
def ic(body, stroke=False, sw=1.6, vb='0 0 24 24'):
    if stroke:
        return '<svg viewBox="%s" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (vb, sw, body)
    return '<svg viewBox="%s" fill="currentColor" aria-hidden="true">%s</svg>' % (vb, body)

I = {
    'dollar': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="#fff"/><path d="M12.6 6v1.3c1.3.2 2.2.9 2.5 2l-1.5.5c-.2-.7-.8-1.1-1.7-1.1-1 0-1.6.4-1.6 1 0 .5.4.8 1.6 1.1l.9.2c1.8.4 2.6 1.2 2.6 2.5 0 1.3-1 2.2-2.8 2.4V17h-1.2v-1.2c-1.5-.2-2.5-1-2.8-2.2l1.6-.5c.2.8.9 1.3 2 1.3 1.1 0 1.7-.4 1.7-1 0-.5-.4-.8-1.5-1.1l-1-.2c-1.7-.4-2.5-1.2-2.5-2.4 0-1.2.9-2.1 2.5-2.3V6z" fill="#2C4F77"/></svg>',
    'docs': ic('<path d="M9 4h7l4 4v11a1 1 0 0 1-1 1H9a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1z"/><path d="M16 4v4h4"/><path d="M5 7v12a2 2 0 0 0 2 2h9"/><path d="M11 11h5M11 14h6M11 17h4"/>', True, 1.7),
    'bank': ic('<path d="M12 2.5 2.5 7.5v1.6h19V7.5z"/><rect x="4.3" y="10.4" width="2.4" height="7.4"/><rect x="8.6" y="10.4" width="2.4" height="7.4"/><rect x="13" y="10.4" width="2.4" height="7.4"/><rect x="17.3" y="10.4" width="2.4" height="7.4"/><rect x="2.5" y="19" width="19" height="2.5"/>'),
    'pie': ic('<path d="M11 3.1A9 9 0 1 0 20.9 13H11z"/><path d="M13 1.1V11h9.9A9.9 9.9 0 0 0 13 1.1z"/>'),
    'pie2': ic('<path d="M10.6 4a8.4 8.4 0 1 0 9.4 9.4h-9.4z"/><path d="M12.6 2.1v9.3h9.3a9.3 9.3 0 0 0-9.3-9.3z"/>'),
    'mega': ic('<path d="M3 9.5h3.5l9-5v15l-9-5H3z"/><path d="M6.5 14.5 8 20h2.6l-1.4-5.5"/><path d="M18 9.2a3.5 3.5 0 0 1 0 5.6" fill="none" stroke="currentColor" stroke-width="1.8"/>'),
    'filechart': ic('<path d="M5 2h9.5L19 6.5V22H5z"/><path d="M14.5 2v4.5H19" fill="#fff" opacity=".35"/><path d="M7.5 18.5l3-3.5 2.3 2 3.7-4.5" fill="none" stroke="#fff" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.3 12.5h2.4v2.4" fill="none" stroke="#fff" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M7.5 10v9.5h10" fill="none" stroke="#fff" stroke-width="1.1"/>'),
    'bars': ic('<rect x="2.5" y="11" width="5.2" height="10.5" rx=".4"/><rect x="9.4" y="7.5" width="5.2" height="14" rx=".4"/><rect x="16.3" y="2.5" width="5.2" height="19" rx=".4"/>'),
    'manager': ic('<circle cx="9" cy="5.6" r="3.6"/><path d="M2 21.5v-4.2c0-2.9 2.4-4.8 5.4-5.1L9 15.6l1.6-3.4c1.2.1 2.3.5 3.2 1.1V21.5z"/><path d="M8.3 12.4h1.4l-.2 1.6.7 4.2-1.2 1.2-1.2-1.2.7-4.2z" fill="#fff"/><rect x="15" y="16" width="2" height="5.5"/><rect x="18" y="13.5" width="2" height="8"/><path d="M14.6 13.8 19 9.6l-1.6-.1 3.6-2.7.4 4.4-1.1-1.2-4.6 4.4z"/>'),
    'websearch': ic('<path d="M3 4.5A1.5 1.5 0 0 1 4.5 3h15A1.5 1.5 0 0 1 21 4.5V14h-2V8H5v10h7v2H4.5A1.5 1.5 0 0 1 3 18.5z"/><circle cx="6.2" cy="5.5" r=".8" fill="#fff"/><circle cx="8.6" cy="5.5" r=".8" fill="#fff"/><path d="M16 11a4 4 0 0 1 3.3 6.3l2.4 2.4-1.4 1.4-2.4-2.4A4 4 0 1 1 16 11zm0 1.8a2.2 2.2 0 1 0 0 4.4 2.2 2.2 0 0 0 0-4.4z"/>'),
    'piggy': ic('<path d="M10.5 5.5c3.6 0 6.6 1.8 7.6 4.4H20v4h-1.8c-.5 1.2-1.4 2.2-2.5 2.9V20h-2.8v-2.3h-4V20H6.1v-3.6C4.2 15.2 3 13.4 3 11.4c0-.8.2-1.6.5-2.3L2 7.6l1.4-1.4 1.6 1.6c1.4-1.4 3.4-2.3 5.5-2.3z"/><circle cx="15.2" cy="10.5" r=".9" fill="#fff"/><path d="M8.5 8.5h3.6" stroke="#fff" stroke-width="1.2" stroke-linecap="round"/>'),
    'ring': ic('<circle cx="12" cy="12" r="8.5"/>', True, 1.6),
    'mail': ic('<rect x="2" y="4" width="20" height="16" rx="2.6"/><path d="M3 6.2l9 6.6 9-6.6" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/>'),
    'phone': ic('<path d="M7 2.8 9.6 6.4c.4.6.3 1.4-.2 1.9L8 9.6c.8 2.3 3.5 5 5.9 5.9l1.3-1.4c.5-.5 1.3-.6 1.9-.2l3.6 2.6c.6.4.8 1.3.3 1.9l-1.6 2.1c-.6.8-1.7 1.1-2.7.8C10.5 19.5 4.6 13.6 2.8 7.4c-.3-1 0-2.1.8-2.7L5.1 3c.6-.5 1.5-.4 1.9.2z"/><path d="M14 3.5a6.5 6.5 0 0 1 6.5 6.5M14 6.6a3.4 3.4 0 0 1 3.4 3.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>'),
    'globe': ic('<circle cx="11" cy="11" r="8.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M2.5 11h17M11 2.5c-2.6 2.6-3.6 5.4-3.6 8.5s1 5.9 3.6 8.5M11 2.5c2.6 2.6 3.6 5.4 3.6 8.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M13 12.5l9 3.6-4 1.3 3 3-1.6 1.6-3-3-1.3 4z" stroke="#fff" stroke-width="1.2" stroke-linejoin="round"/>'),
    # أيقونات خطية لشريحة نموذج التشغيل
    'design': ic('<rect x="3" y="4" width="18" height="12.5" rx="1"/><path d="M9.5 20.5h5M12 16.5v4"/><path d="M6.5 13.5 8 7.5l1.5 6M7 11.5h2"/><path d="M11.5 13.5V8h2.2a1.4 1.4 0 0 1 0 2.8h-2.2"/><path d="M15.5 13.5l1.8-5.5 1.7 5.5"/>', True, 1.2),
    'resume': ic('<path d="M15.5 21H5a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h11a1 1 0 0 1 1 1v6"/><circle cx="10.5" cy="7.6" r="2.4"/><path d="M7.4 12.5a3.4 3.4 0 0 1 6.2 0"/><path d="M7 15.5h1M10 15.5h3.5M7 18h1M10 18h2.5"/><path d="M19.5 10.8l1.7 1.7-6.4 6.4-2.5.8.8-2.5z"/>', True, 1.2),
    'money': ic('<rect x="2" y="7.5" width="12.5" height="7.5" rx=".6"/><circle cx="8.2" cy="11.2" r="2"/><path d="M4 6l11-1.8.6 2.4"/><ellipse cx="18.5" cy="12" rx="3.5" ry="1.3"/><path d="M15 12v7.2c0 .7 1.6 1.3 3.5 1.3s3.5-.6 3.5-1.3V12M15 14.4c0 .7 1.6 1.3 3.5 1.3s3.5-.6 3.5-1.3M15 16.8c0 .7 1.6 1.3 3.5 1.3s3.5-.6 3.5-1.3M5.5 19.5h7.5"/>', True, 1.2),
    'runner': ic('<circle cx="14.5" cy="3.6" r="1.6"/><path d="M9 9.5l3.2-2.7 3 .6 1.8 3 2.5.6"/><path d="M12.4 7l-1 5.2 3 2.6-1 3.8"/><path d="M11.4 12.2 8.6 15.5H5.5"/><rect x="3.5" y="8.5" width="4.5" height="3.6" rx=".5" transform="rotate(-20 5.7 10.3)"/><path d="M8.5 21l4-3.5 2.5 1.5 6-6.5M18 12.5h3v3"/>', True, 1.2),
    'hands': ic('<path d="M12 9.6c1-1.8 3.6-1.4 3.6.6 0 1.6-1.9 2.8-3.6 4.3-1.7-1.5-3.6-2.7-3.6-4.3 0-2 2.6-2.4 3.6-.6z"/><path d="M5 5.5A9 9 0 0 1 16.6 4.3M19 18.5A9 9 0 0 1 7.4 19.7"/><path d="M15.4 2.8l1.5 1.5-1.8 1"/><path d="M8.6 21.2l-1.5-1.5 1.8-1"/><path d="M2.5 13.5h3.2l2.6-1.6h2.2"/><path d="M5.7 13.5v4.5"/><path d="M21.5 10.5h-3.2l-2.6 1.6"/><path d="M18.3 10.5V6"/>', True, 1.2),
    'network': ic('<circle cx="12" cy="7" r="3.2"/><path d="M10.6 6.6a1.4 1.4 0 0 1 2.8 0M10 9.4a2.6 2.6 0 0 1 4 0"/><circle cx="6.8" cy="16.2" r="2.8"/><circle cx="16.4" cy="17" r="3.4"/><path d="M5.6 15.6a1.2 1.2 0 0 1 2.4 0M15 16.5a1.4 1.4 0 0 1 2.8 0M14.4 19.4a2.6 2.6 0 0 1 4 0M5.2 18.5a2.2 2.2 0 0 1 3.2 0"/><path d="M9.5 9.2 7.8 13.5M14 10l1.4 3.6M9.6 16.5h3.4"/><path d="M15.2 7H20l1.5-1.5M8.8 7H4L2.5 8.5M20.5 12.5h1.5"/><circle cx="21.7" cy="5.2" r=".6"/><circle cx="2.3" cy="8.7" r=".6"/>', True, 1.1),
}


# ---------- أدوات بناء الشرائح ----------
def svg(cls, body, vb='0 0 1280 720'):
    """رسم زخرفي بإحداثيات الإطار كاملًا؛ الصنف deco يُعكس في العربية."""
    return '<svg class="deco %s" viewBox="%s" aria-hidden="true">%s</svg>' % (cls, vb, body)


def pts(p):
    return ' '.join('%s,%s' % xy for xy in p)


def img(name, cls, alt):
    return '<img class="%s" src="%s%s.jpg" alt="%s">' % (cls, A, name, alt)


def ttl(b1, l1=None, b2=None, l2=None, cls='ttl'):
    """عنوان بتدرّج: سطر أول (غامق وخفيف اختياري) وسطر ثانٍ اختياري."""
    h = '<b>§%s§</b>' % b1 + (' §%s§' % l1 if l1 else '')
    if b2 or l2:
        h += '<br>' + ('<b>§%s§</b>' % b2 if b2 else '') + ((' ' if b2 else '') + '§%s§' % l2 if l2 else '')
    return '<h1 class="%s">%s</h1>' % (cls, h)


# ---------- الزخارف المتكررة ----------
BAND_TR = svg('band-tr', '<polygon points="1045,0 1208,0 1133,150 970,150" fill="none" stroke="#5AAACC" stroke-width="1.3"/>'
              '<polygon points="1073,0 1220,0 1280,120 1280,412" fill="url(#gband)"/>')

# ---------- الشريحة 1: عرض القيمة ----------
S1 = ('\n    ' + ttl('T1B', None, None, 'T1L')
      + '<p class="lead l1">§P1§</p>'
      + img('tile-a', 'tile ta', '§ALT1A§') + img('tile-b', 'tile tb', '§ALT1B§') + img('tile-c', 'tile tc', '§ALT1C§') + img('tile-d', 'tile td', '§ALT1D§')
      + '<div class="stat"><p class="n"><bdi dir="ltr">+287</bdi></p><p class="c">§SMP§</p></div>'
      + '<div class="dsq">' + I['dollar'] + '</div>'
      + '<div class="card"><div class="pc"><p class="n"><bdi dir="ltr">80%</bdi></p><p class="c">§ADD§</p></div><p class="big"><bdi dir="ltr">$367,000</bdi></p></div>'
      + '<p class="n328"><bdi dir="ltr">+328</bdi></p>\n  ')

# ---------- الشريحة 2: الملخص التنفيذي ----------
S2 = ('\n    ' + ttl('T2B', None, None, 'T1L')
      + '<p class="lead l2">§P2§</p>'
      + '<div class="gpanel"></div>' + img('team', 'ph1', '§ALT2A§') + img('control', 'ph2', '§ALT2B§')
      + '<div class="hr"></div>'
      + '<h2 class="bh"><i></i>§EDY§</h2><p class="bp">§P2B§</p><p class="bq">§P2C§</p>\n  ')

# ---------- الشريحة 3: نظرة عامة على المؤسسة ----------
S3 = ('\n    ' + img('meeting', 'ph', '§ALT3§')
      + svg('lines3', '<polygon points="748,78 900,78 590,720 437,720" fill="none" stroke="#3F6E9C" stroke-width="1.3"/>'
            '<polygon points="533,173 676,173 948,720 805,720" fill="url(#gband)"/>')
      + ttl('T3B1', None, 'T3B2', 'TSL')
      + '<p class="lead l3">§P3§</p>'
      + '<div class="gcard"><div class="ci">' + I['docs'] + '</div><span class="num"><bdi dir="ltr">01</bdi></span><h2>§EDT§</h2><p>§P3B§</p></div>\n  ')

# ---------- الشريحة 4: سياق الأعمال والتحديات ----------
# الصورة مقصوصة مرة واحدة ومقسومة إلى ثلاث قطع (معيّن أيسر، قطعة يمنى، قطعة سفلية) بمسار قصّ واحد
S4_CLIP = ("M359,0 L529,170 L358,341 L188,171 Z "
           "M677,43 L792,158 L792,538 L559,538 L370,350 Z "
           "M269,268 L539,538 L0,538 Z")
S4 = ('\n    ' + svg('bars4', '<polygon points="727,0 780,0 1034,254 1007,281" fill="url(#gband)"/>'
                     '<polygon points="722,455 743,455 478,720 457,720" fill="#A9D4E8"/>')
      + img('office', 'ph', '§ALT4§')
      + ttl('T4B1', None, 'T4B2', 'TSL')
      + '<p class="lead l4">§P4§</p>'
      + '<div class="vl"></div>'
      + '<div class="it it1"><h2>§EDT§</h2><p>§P4B§</p></div><div class="it it2"><h2>§EDT§</h2><p>§P4B§</p></div>\n  ')


# ---------- الشريحة 5: الأهداف الاستراتيجية ----------
def hexagon(cx, cy, r, rot, sw, fill):
    import math
    p = [(round(cx + r * math.cos(math.radians(a + rot)), 1), round(cy + r * math.sin(math.radians(a + rot)), 1)) for a in range(0, 360, 60)]
    return '<polygon points="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (pts(p), fill, fill, sw)


SHAPES5 = svg('shapes5', hexagon(419, 421, 122, -14, 52, '#50AACF') + hexagon(340, 511, 97, -14, 42, '#2390BA')
              + hexagon(274, 577, 77, -14, 34, '#2C4F77') + hexagon(222, 634, 60, -14, 28, '#1F3A57'))


def lab(n, cx, cy):
    return '<div class="lab" style="top:%dpx; inset-inline-start:%dpx"><p class="v"><bdi dir="ltr">%s</bdi></p><p>§ADD§</p></div>' % (cy - 24, cx - 70, n)


def chip(cls, icon, val):
    return '<div class="chip %s"><span class="ci">%s</span><b>%s</b></div>' % (cls, I[icon], val)


S5 = ('\n    ' + BAND_TR + ttl('T5B', 'TSL') + '<p class="lead wide">§PW§</p>'
      + SHAPES5 + lab('45%', 440, 350) + lab('30%', 363, 452) + lab('15%', 288, 534) + lab('10%', 221, 637)
      + chip('c1', 'bank', '20K') + chip('c2', 'pie', '56K') + chip('c3', 'mega', '76K')
      + '<div class="vl5"></div>'
      + ''.join('<div class="it5" style="top:%dpx"><h2>§EDT§</h2><p>§P4B§</p></div>' % t for t in (303, 441, 579)) + '\n  ')

# ---------- الشريحة 6: الحل المقترح ----------
X6 = [73, 355, 636, 917]


def chev(x0):
    return '<polygon points="%s" fill="url(#gchev)"/>' % pts([(x0, 322), (x0 + 267, 322), (x0 + 295, 365), (x0 + 267, 408), (x0, 408), (x0 + 32, 365)])


def conn(x0):
    bx = x0 + 249  # منتصف عمود الوصل
    return ('<rect x="%d" y="387" width="14" height="73" fill="#4BA6CF"/>' % (bx - 7)
            + '<path d="M%d,460 V620 Q%d,650 %d,650 H%d" fill="none" stroke="#2C4F77" stroke-width="2"/>' % (bx, bx, bx - 30, x0 + 95)
            + '<circle cx="%d" cy="650" r="4" fill="#2C4F77"/>' % (x0 + 95))


S6_ICONS = ['filechart', 'pie2', 'bars', 'manager']
S6 = ('\n    ' + BAND_TR + ttl('T6B', 'TSL') + '<p class="lead wide">§PW§</p>'
      + svg('chev6', ''.join(chev(x) for x in X6) + ''.join(conn(x) for x in X6))
      + ''.join('<div class="circ" style="inset-inline-start:%dpx">%s</div>' % (x + 77, I[S6_ICONS[i]]) for i, x in enumerate(X6))
      + ''.join('<div class="it6" style="inset-inline-start:%dpx"><h2>§EDT§</h2><p>§P4B§</p></div>' % (x + 7) for x in X6) + '\n  ')

# ---------- الشريحة 7: خارطة طريق التنفيذ ----------
def pin(n, cx, cy, color, toend, icon):
    d = 'pe' if toend else 'ps'
    dot_x = cx + 72 if toend else cx - 78
    return ('<div class="pin %s" style="top:%dpx; inset-inline-start:%dpx; color:%s"><i class="drop"></i><span class="in">%s</span></div>'
            % (d, cy - 47, cx - 47, color, I[icon])
            + '<i class="dot" style="top:%dpx; inset-inline-start:%dpx; background:%s"></i>' % (cy - 6, dot_x - 6, color))


def rcard(x, y, end):
    return '<div class="rcard%s" style="top:%dpx; inset-inline-start:%dpx"><h2>§EDT§</h2><p>§P8B§</p></div>' % (' re' if end else '', y, x)


S8 = ('\n    ' + svg('band-bl', '<polygon points="150,560 305,560 228,720 73,720" fill="none" stroke="#5AAACC" stroke-width="1.3"/>'
                     '<polygon points="0,305 205,720 0,720" fill="url(#gband2)"/>')
      + ttl('T8B1', None, 'T8B2', 'TSL') + '<p class="lead l8">§P8§</p>'
      + rcard(892, 76, False) + rcard(496, 219, True) + rcard(892, 360, False) + rcard(496, 502, True)
      + pin(1, 778, 148, '#1F3B5C', True, 'bank') + pin(2, 942, 290, '#2C4F77', False, 'pie')
      + pin(3, 778, 431, '#6894C4', True, 'websearch') + pin(4, 942, 573, '#4FA9CF', False, 'piggy') + '\n  ')

# ---------- الشريحة 8: نموذج التشغيل ----------
def hx(x, y, w, h):
    q = w * 0.25
    return [(x, y + h / 2), (x + q, y), (x + w - q, y), (x + w, y + h / 2), (x + w - q, y + h), (x + q, y + h)]


HX_N = [73, 446.5, 820]
HX_O = [243, 616.5, 990]
S9_SVG = svg('hex9', ''.join('<polygon points="%s" fill="#2C4F77"/>' % pts(hx(x, 370, 183, 158)) for x in HX_N)
             + ''.join('<polygon points="%s" fill="#fff" stroke="#6CB4D4" stroke-width="1.3"/>' % pts(hx(x, 418, 217, 189)) for x in HX_O))
S9_IN = ['design', 'money', 'hands']
S9_IO = ['resume', 'runner', 'network']
S9 = ('\n    ' + ttl('T9B', 'T1L') + '<p class="lead wide">§PW§</p>' + S9_SVG
      + ''.join('<span class="hi n" style="inset-inline-start:%dpx">%s</span>' % (x + 91.5 - 32, I[S9_IN[i]]) for i, x in enumerate(HX_N))
      + ''.join('<span class="hi o" style="inset-inline-start:%dpx">%s</span>' % (x + 108.5 - 34, I[S9_IO[i]]) for i, x in enumerate(HX_O))
      + ''.join('<div class="it9 dn" style="inset-inline-start:%dpx"><h2>§EDT§</h2><p>§P8B§</p></div>' % (x + 91.5 - 110) for x in HX_N)
      + ''.join('<div class="it9 up" style="inset-inline-start:%dpx"><h2>§EDT§</h2><p>§P8B§</p></div>' % (x + 108.5 - 110) for x in HX_O) + '\n  ')

# ---------- الشريحة 9: مؤشرات الأداء ومقاييس النجاح ----------
S10 = ('\n    ' + svg('band10', '<polygon points="1033,0 1220,0 1280,120 1280,495" fill="url(#gband)"/>'
                     '<line x1="1222" y1="378" x2="1055" y2="720" stroke="#5AAACC" stroke-width="1.3"/>'
                     '<line x1="1281" y1="666" x2="1255" y2="720" stroke="#5AAACC" stroke-width="1.3"/>')
       + ttl('T10B1', None, 'T10B2')
       + '<div class="panel"><h2>§SUM§</h2><p class="date">§DATE§</p><span class="pill">' + I['ring'] + '§ADD§</span>'
       + '<svg class="bars" data-chart="chart-data" viewBox="0 0 745 275" role="img" aria-label="§ALTCH§"></svg></div>'
       + '<div class="kic">' + I['pie'] + '</div><h2 class="kh">§EDT§</h2><p class="kp">§INS§</p>'
       + '<div class="kbox"><p class="kv"><bdi dir="ltr">56%</bdi></p><h2>§EDT§</h2><p>§P8B§</p></div>\n  ')

# ---------- الشريحة 10: المخاطر والتخفيف ----------
S11_CLIP = "M0,0 L697,0 L697,295 L538,440 Q463,508 400,440 Z"
S11 = ('\n    ' + img('team-standing', 'ph', '§ALT11§') + ttl('T11B', None, None, 'T1L') + '<p class="lead l11">§P11§</p>'
       + ''.join('<div class="col" style="inset-inline-start:%dpx"><p class="cn"><bdi dir="ltr">%s</bdi></p><i></i><h2>§EDT§</h2><p>§P11B§</p></div>' % (x, n)
                 for x, n in ((73, '01'), (425, '02'), (778, '03'))) + '\n  ')

# ---------- الشريحة 11: الخلاصة والخطوات التالية ----------
S12 = ('\n    ' + img('boardroom', 'ph', '§ALT12§') + ttl('T12B1', None, 'T12B2', 'TSL', 'ttl t12')
       + '<div class="ccard"><i class="vb"></i><div class="ci1"><h2>§EDT§</h2><p>§P4B§</p></div><div class="ci2"><h2>§EDT§</h2><p>§P4B§</p></div>'
       + '<div class="ct mail">' + I['mail'] + '<span>§MAIL§</span></div>'
       + '<div class="ct tel">' + I['phone'] + '<span dir="ltr">+1 (212) 123-4567</span></div>'
       + '<div class="ct web">' + I['globe'] + '<span>§WEB§</span></div></div>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S8, S9, S10, S11, S12]

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="gband" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E5A83"/><stop offset="1" stop-color="#4EA8CF"/></linearGradient>'
               '<linearGradient id="gband2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#52A8CE"/><stop offset="1" stop-color="#2E5C85"/></linearGradient>'
               '<linearGradient id="gchev" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2C5080"/><stop offset=".45" stop-color="#3C79A8"/><stop offset="1" stop-color="#52ABD2"/></linearGradient>'
               '</defs>')

STYLE = """  /* زخارف وصور بإحداثيات الإطار: تُعكس في العربية */
  .deco { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }
  html[dir="rtl"] .deco, html[dir="rtl"] .frame .ph, html[dir="rtl"] .frame .tile { transform: scaleX(-1); }
  /* العنوان: تدرّج أزرق أفقي، والجزء الخفيف بوزن عادي */
  .ttl { position: absolute; top: 102px; inset-inline-start: 73px; margin: 0; font-size: 52px; line-height: 57px; font-weight: 400; letter-spacing: -.6px; white-space: nowrap; width: max-content; color: transparent;
         background: linear-gradient(90deg, #6592C8 0%, #2C4D76 100%); -webkit-background-clip: text; background-clip: text; z-index: 2; }
  html[dir="rtl"] .ttl { background-image: linear-gradient(270deg, #6592C8 0%, #2C4D76 100%); letter-spacing: 0; line-height: 62px; top: 96px; }
  .ttl b { font-weight: 700; }
  html[lang="ar"] .ttl b { font-weight: 800; }
  .lead { position: absolute; margin: 0; font-size: 19px; line-height: 25.5px; color: var(--tx); z-index: 2; }
  html[lang="ar"] .lead { line-height: 27px; }
  .lead.wide { top: 196px; inset-inline-start: 73px; width: 1022px; }
  h2 { margin: 0; }
  /* الخط العربي أصغر بصريًا من اللاتيني بالحجم نفسه: تكبير متناسب لنصوص المحتوى */
  html[lang="ar"] .frame p, html[lang="ar"] .frame h2, html[lang="ar"] .frame .ct span { font-size-adjust: 0.47; }
  /* 1: عرض القيمة */
  .s1 .l1 { top: 265px; inset-inline-start: 73px; width: 476px; }
  .s1 .tile { position: absolute; width: 272px; object-fit: cover; }
  .s1 .ta { top: 0; inset-inline-start: 906px; height: 214px; } .s1 .tb { top: 225px; inset-inline-start: 622px; height: 272px; }
  .s1 .tc { top: 225px; inset-inline-start: 906px; height: 272px; } .s1 .td { top: 507px; inset-inline-start: 622px; height: 213px; }
  .s1 .stat { position: absolute; top: 76px; inset-inline-end: 429px; text-align: end; }
  .s1 .stat .n { margin: 0; font-size: 36px; line-height: 44px; font-weight: 700; color: var(--navy); }
  .s1 .stat .c { margin: 0; font-size: 17px; line-height: 22px; color: #414141; }
  .s1 .dsq { position: absolute; top: 81px; inset-inline-start: 880px; width: 54px; height: 54px; border-radius: 10px; background: var(--navy); display: grid; place-items: center; }
  .s1 .dsq svg { width: 26px; height: 26px; }
  .s1 .card { position: absolute; top: 466px; inset-inline-start: 76px; width: 624px; height: 161px; background: #fff; border-radius: 30px; box-shadow: 0 10px 34px rgb(0 0 0 / .13); z-index: 3; }
  .s1 .pc { position: absolute; top: 40px; inset-inline-start: 41px; width: 140px; text-align: center; }
  .s1 .pc .n { margin: 0; font-size: 42px; line-height: 52px; font-weight: 700; color: var(--navy); }
  .s1 .pc .c { margin: 0; font-size: 17px; line-height: 26px; color: #444; }
  .s1 .big { position: absolute; top: 38px; inset-inline-start: 218px; margin: 0; font-size: 70px; line-height: 88px; font-weight: 700; color: var(--navy); letter-spacing: -1px; }
  .s1 .n328 { position: absolute; top: 562px; inset-inline-start: 906px; width: 272px; margin: 0; text-align: center; font-size: 68px; line-height: 86px; font-weight: 700; color: var(--navy); }
  /* 2: الملخص التنفيذي */
  .s2 .l2 { top: 249px; inset-inline-start: 73px; width: 476px; }
  .s2 .gpanel { position: absolute; top: 0; inset-inline-start: 730px; width: 320px; height: 720px; background: linear-gradient(250deg, #2E5B84 0%, #4A9AC0 55%, #52A6CB 100%); }
  html[dir="rtl"] .s2 .gpanel { background: linear-gradient(110deg, #2E5B84 0%, #4A9AC0 55%, #52A6CB 100%); }
  .s2 .ph1 { position: absolute; top: 0; inset-inline-start: 900px; width: 298px; height: 457px; object-fit: cover; border-radius: 0 0 10px 10px; }
  .s2 .ph2 { position: absolute; top: 539px; inset-inline-start: 614px; width: 273px; height: 181px; object-fit: cover; border-radius: 10px 10px 0 0; }
  .s2 .hr { position: absolute; top: 388px; inset-inline-start: 0; width: 245px; height: 2px; background: #3F6390; }
  .s2 .bh { position: absolute; top: 424px; inset-inline-start: 128px; font-size: 20px; line-height: 26px; font-weight: 700; display: flex; align-items: center; gap: 16px; }
  .s2 .bh i { width: 12px; height: 12px; border-radius: 2px; background: linear-gradient(135deg, #2E5A88, #4C8BC0); flex: none; }
  .s2 .bp { position: absolute; top: 479px; inset-inline-start: 127px; width: 480px; margin: 0; font-size: 19px; line-height: 25.5px; }
  .s2 .bq { position: absolute; top: 570px; inset-inline-start: 127px; width: 410px; margin: 0; font-size: 19px; line-height: 25.5px; padding-inline-start: 19px; border-inline-start: 2px solid #4A6D93; }
  /* 3: نظرة عامة على المؤسسة */
  .s3 .ph { position: absolute; top: 0; inset-inline-start: 705px; width: 575px; height: 720px; object-fit: cover; clip-path: polygon(113px 0, 575px 0, 575px 720px, 243px 720px, 0 231px); }
  .s3 .l3 { top: 249px; inset-inline-start: 73px; width: 402px; }
  .s3 .gcard { position: absolute; top: 394px; inset-inline-start: 73px; width: 523px; height: 290px; border-radius: 14px; background: linear-gradient(150deg, #2D5482 0%, #3F82B0 55%, #4FA8D0 100%); color: #fff; z-index: 3; }
  html[dir="rtl"] .s3 .gcard { background: linear-gradient(210deg, #2D5482 0%, #3F82B0 55%, #4FA8D0 100%); }
  .s3 .ci { position: absolute; top: 39px; inset-inline-start: 27px; width: 70px; height: 70px; border-radius: 50%; background: #fff; color: var(--navy); display: grid; place-items: center; }
  .s3 .ci svg { width: 36px; height: 36px; }
  .s3 .num { position: absolute; top: 18px; inset-inline-end: 22px; font-size: 84px; line-height: 96px; font-weight: 300; color: transparent; background: linear-gradient(180deg, rgb(255 255 255 / .1), rgb(255 255 255 / .55)); -webkit-background-clip: text; background-clip: text; }
  .s3 .gcard h2 { position: absolute; top: 138px; inset-inline-start: 27px; font-size: 22px; line-height: 28px; font-weight: 700; }
  .s3 .gcard p { position: absolute; top: 183px; inset-inline-start: 27px; width: 450px; margin: 0; font-size: 17px; line-height: 22.5px; color: #EEF6FB; }
  /* 4: سياق الأعمال والتحديات */
  .s4 .ph { position: absolute; top: 182px; inset-inline-start: 488px; width: 792px; height: 538px; clip-path: path('""" + S4_CLIP + """'); }
  .s4 .l4 { top: 249px; inset-inline-start: 73px; width: 472px; }
  .s4 .vl { position: absolute; top: 393px; inset-inline-start: 72px; width: 3px; height: 214px; background: linear-gradient(180deg, #2E5682, #6FB1D6); }
  .s4 .it { position: absolute; inset-inline-start: 120px; width: 440px; }
  .s4 .it1 { top: 393px; } .s4 .it2 { top: 517px; }
  .s4 .it h2 { font-size: 21px; line-height: 28px; font-weight: 700; }
  .s4 .it p { margin: 13px 0 0; font-size: 18px; line-height: 23px; }
  /* 5: الأهداف الاستراتيجية */
  .s5 .lab { position: absolute; width: 140px; text-align: center; color: #F1F7FB; }
  .s5 .lab p { margin: 0; font-size: 18px; line-height: 25px; }
  .s5 .lab .v { font-size: 20px; font-weight: 700; }
  .s5 .chip { position: absolute; width: 136px; height: 50px; border-radius: 12px; background: #E8E7E8; box-shadow: 0 8px 18px rgb(0 0 0 / .08); display: flex; align-items: center; gap: 15px; padding-inline-start: 10px; }
  .s5 .chip .ci { width: 36px; height: 36px; border-radius: 7px; background: linear-gradient(180deg, #2C5C89, #4DA6CF); color: #fff; display: grid; place-items: center; }
  .s5 .chip .ci svg { width: 20px; height: 20px; }
  .s5 .chip b { font-size: 17px; color: var(--navy); font-weight: 700; }
  .s5 .c1 { top: 312px; inset-inline-start: 190px; } .s5 .c2 { top: 490px; inset-inline-start: 72px; } .s5 .c3 { top: 593px; inset-inline-start: 402px; }
  .s5 .vl5 { position: absolute; top: 302px; inset-inline-start: 677px; width: 3px; height: 382px; background: linear-gradient(180deg, #2E5682, #5FAED3); }
  .s5 .it5 { position: absolute; inset-inline-start: 725px; width: 440px; }
  .s5 .it5 h2 { font-size: 22px; line-height: 28px; font-weight: 700; }
  .s5 .it5 p { margin: 13px 0 0; font-size: 18px; line-height: 23px; }
  /* 6: الحل المقترح */
  .s6 .circ { position: absolute; top: 294px; width: 142px; height: 142px; border-radius: 50%; background: #F1F1F1; color: #4BA3CD; display: grid; place-items: center; }
  .s6 .circ svg { width: 68px; height: 68px; }
  .s6 .it6 { position: absolute; top: 476px; width: 218px; text-align: end; }
  .s6 .it6 h2 { font-size: 21px; line-height: 30px; font-weight: 700; }
  .s6 .it6 p { margin: 13px 0 0; font-size: 17.5px; line-height: 22.3px; }
  /* 7: خارطة طريق التنفيذ */
  .s7 .l8 { top: 263px; inset-inline-start: 73px; width: 352px; }
  .s7 .rcard { position: absolute; width: 330px; height: 142px; background: #fff; border-radius: 18px; box-shadow: 0 6px 28px rgb(0 0 0 / .09); padding: 28px 18px 0; }
  .s7 .rcard.re { text-align: end; }
  .s7 .rcard h2 { font-size: 21px; line-height: 30px; font-weight: 700; }
  .s7 .rcard p { margin: 8px 0 0; font-size: 17px; line-height: 23px; }
  .s7 .pin { position: absolute; width: 94px; height: 94px; }
  .s7 .pin .drop { position: absolute; inset: 0; background: currentColor; transform: rotate(45deg); border-radius: 50%; }
  .s7 .pin.pe .drop { border-radius: 50% 0 50% 50%; } .s7 .pin.ps .drop { border-radius: 50% 50% 50% 0; }
  html[dir="rtl"] .s7 .pin.pe .drop { border-radius: 50% 50% 50% 0; } html[dir="rtl"] .s7 .pin.ps .drop { border-radius: 50% 0 50% 50%; }
  .s7 .pin .in { position: absolute; inset: 16px; border-radius: 50%; background: #fff; display: grid; place-items: center; }
  .s7 .pin .in svg { width: 34px; height: 34px; }
  .s7 .dot { position: absolute; width: 12px; height: 12px; border-radius: 50%; }
  /* 8: نموذج التشغيل */
  .s8 .hi { position: absolute; width: 64px; height: 64px; }
  .s8 .hi.n { top: 417px; color: #fff; } .s8 .hi.o { top: 478px; width: 68px; height: 68px; color: #111; }
  .s8 .hi svg { width: 100%; height: 100%; }
  .s8 .it9 { position: absolute; width: 220px; text-align: center; }
  .s8 .it9.up { top: 291px; } .s8 .it9.dn { top: 555px; }
  .s8 .it9 h2 { font-size: 21px; line-height: 30px; font-weight: 700; }
  .s8 .it9 p { margin: 8px 0 0; font-size: 17.5px; line-height: 22.5px; }
  /* 9: مؤشرات الأداء */
  .s9 .panel { position: absolute; top: 264px; inset-inline-start: 73px; width: 804px; height: 400px; background: #fff; box-shadow: 0 10px 40px rgb(0 0 0 / .08); }
  .s9 .panel h2 { position: absolute; top: 24px; inset-inline-start: 32px; font-size: 25px; line-height: 32px; font-weight: 700; color: var(--navy); }
  .s9 .panel .date { position: absolute; top: 56px; inset-inline-start: 32px; margin: 0; font-size: 17px; line-height: 22px; color: #BBBBBB; }
  .s9 .pill { position: absolute; top: 30px; inset-inline-end: 22px; height: 36px; padding: 0 16px 0 10px; border-radius: 18px; background: var(--navy); color: #fff; font-size: 18px; display: flex; align-items: center; gap: 6px; }
  html[dir="rtl"] .s9 .pill { padding: 0 10px 0 16px; }
  .s9 .pill svg { width: 20px; height: 20px; }
  .s9 .bars { position: absolute; top: 118px; inset-inline-start: 32px; width: 745px; height: 275px; }
  .s9 .bars text { font-size: 18px; fill: #222; font-family: var(--font); }
  html[lang="ar"] .s9 .bars text { font-size: 12.5px; }
  .s9 .kic { position: absolute; top: 279px; inset-inline-start: 905px; width: 47px; height: 47px; background: var(--navy); color: #fff; display: grid; place-items: center; }
  .s9 .kic svg { width: 26px; height: 26px; }
  .s9 .kh { position: absolute; top: 346px; inset-inline-start: 905px; font-size: 22px; line-height: 30px; font-weight: 700; }
  .s9 .kp { position: absolute; top: 376px; inset-inline-start: 905px; margin: 0; font-size: 18px; line-height: 24px; }
  .s9 .kbox { position: absolute; top: 419px; inset-inline-start: 905px; width: 284px; height: 246px; background: var(--navy); color: #fff; padding: 30px 23px 0; }
  .s9 .kbox .kv { margin: 0; font-size: 66px; line-height: 80px; font-weight: 300; }
  .s9 .kbox h2 { margin-top: 11px; font-size: 22px; line-height: 30px; font-weight: 700; }
  .s9 .kbox p { margin: 6px 0 0; font-size: 18px; line-height: 23px; }
  /* 10: المخاطر والتخفيف */
  .s10 .ph { position: absolute; top: 0; inset-inline-start: 583px; width: 697px; height: 480px; object-fit: cover; clip-path: path('""" + S11_CLIP + """'); }
  .s10 .l11 { top: 241px; inset-inline-start: 73px; width: 535px; }
  .s10 .col { position: absolute; top: 427px; width: 292px; }
  .s10 .col .cn { margin: 0; font-size: 66px; line-height: 80px; font-weight: 700; color: var(--navy); }
  .s10 .col i { display: block; width: 75px; height: 3px; background: var(--navy); margin-top: 3px; }
  .s10 .col h2 { margin-top: 30px; font-size: 25px; line-height: 32px; font-weight: 700; }
  .s10 .col p { margin: 6px 0 0; font-size: 19.5px; line-height: 25px; }
  /* 11: الخلاصة والخطوات التالية */
  .s11 .ph { position: absolute; top: 0; inset-inline-start: 0; width: 587px; height: 720px; object-fit: cover; }
  .s11 .t12 { top: 146px; inset-inline-start: 640px; }
  .s11 .ccard { position: absolute; top: 321px; inset-inline-start: 235px; width: 955px; height: 296px; background: #fff; box-shadow: 0 10px 40px rgb(0 0 0 / .1); z-index: 3; }
  .s11 .vb { position: absolute; top: 42px; inset-inline-start: 42px; width: 3px; height: 215px; background: var(--navy); }
  .s11 .ci1, .s11 .ci2 { position: absolute; inset-inline-start: 75px; width: 440px; }
  .s11 .ci1 { top: 50px; } .s11 .ci2 { top: 166px; }
  .s11 .ccard h2 { font-size: 21px; line-height: 28px; font-weight: 700; }
  .s11 .ccard p { margin: 6px 0 0; font-size: 18px; line-height: 23px; }
  .s11 .ct { position: absolute; inset-inline-start: 557px; height: 68px; display: flex; align-items: center; gap: 22px; padding-inline-start: 18px; font-size: 20px; color: #34506F; }
  .s11 .ct svg { width: 36px; height: 36px; color: var(--navy); flex: none; }
  .s11 .mail { top: 22px; } .s11 .web { top: 203px; }
  .s11 .tel { top: 111px; width: 345px; background: var(--navy); color: #fff; }
  .s11 .tel svg { color: #fff; width: 32px; height: 32px; }"""

# الرسم البياني: قيم الأعمدة نسبة مئوية من ارتفاع المسار، والشهران المُبرزان بالأزرق الداكن
CHART = {
    'ar': {'labels': ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر'],
           'values': [47, 56, 25, 41, 70, 12, 50, 38, 61, 20, 70, 29], 'max': 100, 'highlight': [4, 9]},
    'en': {'labels': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
           'values': [47, 56, 25, 41, 70, 12, 50, 38, 61, 20, 70, 29], 'max': 100, 'highlight': [4, 9]},
}
JSON_BLOCKS = {'chart-data': CHART}

EXTRA_SCRIPT = r"""  // ----- أعمدة الأشهر داخل مسارات مدوّرة: الشهر الأول في جهة البداية -----
  var NS = 'http://www.w3.org/2000/svg';
  function E(tag, a, p) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  Array.prototype.forEach.call(document.querySelectorAll('svg[data-chart]'), function (s) {
    var d = JSON.parse(document.getElementById(s.getAttribute('data-chart')).textContent);
    var n = d.labels.length, W = 745, gap = 8, w = (W - gap * (n - 1)) / n, H = 230, inner = H - 6;
    while (s.firstChild) s.removeChild(s.firstChild);
    d.labels.forEach(function (lb, i) {
      var x = RTL ? W - (i + 1) * w - i * gap : i * (w + gap);
      E('rect', { x: x, y: 0, width: w, height: H, rx: 15, fill: '#EEF3F9' }, s);
      var h = Math.max(28, d.values[i] / d.max * inner);
      E('rect', { x: x + 3, y: H - 3 - h, width: w - 6, height: h, rx: 13, fill: d.highlight.indexOf(i) >= 0 ? '#2C4F77' : '#9BB8D9' }, s);
      var t = E('text', { x: x + w / 2, y: 262, 'text-anchor': 'middle', 'dominant-baseline': 'central' }, s); t.textContent = lb;
    });
  });"""

# ---------- النصوص ----------
SENT = {'This is a sample text.': 'هذا نص توضيحي.', 'Insert your desired text here.': 'أضف النص المطلوب هنا.',
        'You can add sample text.': 'يمكنك إضافة نص توضيحي.', 'Insert your text here.': 'أضف نصك هنا.', 'You can add text.': 'يمكنك إضافة نص.'}


def ar(en):
    out = []
    for s in en.replace('. ', '.|').split('|'):
        out.append(SENT[s])
    return ' '.join(out)


EN_P = {
    'P1': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. This is a sample text. Insert your desired text here.',
    'P2': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your desired text here. You can add sample text.',
    'P2B': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
    'P2C': 'This is a sample text. Insert your desired text here. You can add sample text.',
    'P3': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your desired text here.',
    'P3B': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your desired text here. You can add sample text.',
    'P4': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your desired text here. This is a sample text.',
    'P4B': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
    'PW': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. You can add sample text.',
    'P8': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. This is a sample text. Insert your text here.',
    'P8B': 'This is a sample text. Insert your desired text here. You can add text.',
    'P11': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. You can add sample text.',
    'P11B': 'This is a sample text. Insert your desired text here. You can add text. This is a sample text.',
    'INS': 'Insert your desired text here.',
}

STR = {
    'en': dict(EN_P, **{
        'T1B': 'Value Proposition', 'T1L': 'Presentation Slide', 'T2B': 'Executive Summary',
        'T3B1': 'Organization', 'T3B2': 'Overview', 'TSL': 'Slide',
        'T4B1': 'Business Context', 'T4B2': '&amp; Challenges', 'T5B': 'Strategic Objectives', 'T6B': 'Proposed Solution',
        'T8B1': 'Implementation', 'T8B2': 'Roadmap', 'T9B': 'Operating Model', 'T10B1': 'KPIs &amp;', 'T10B2': 'Success Metrics',
        'T11B': 'Risks &amp; Mitigation', 'T12B1': 'Conclusion &amp;', 'T12B2': 'Next Steps',
        'SMP': 'This is a sample text', 'ADD': 'Add Text', 'EDT': 'Edit Text Here', 'EDY': 'Edit Your Text Here',
        'SUM': 'Summary', 'DATE': 'Date', 'MAIL': 'Enter your email address here', 'WEB': 'Enter your website here',
        'ALT1A': 'Glass facade of an office building', 'ALT1B': 'Office lobby with tall windows', 'ALT1C': 'Modern office building exterior',
        'ALT1D': 'Open-plan office with desks', 'ALT2A': 'Colleagues reviewing documents at a desk', 'ALT2B': 'Team working in a control room',
        'ALT3': 'Business meeting at a conference table', 'ALT4': 'Executive office with city view', 'ALT11': 'Team discussing in an office',
        'ALT12': 'Colleagues in a boardroom', 'ALTCH': 'Monthly bar chart',
    }),
    'ar': dict({k: ar(v) for k, v in EN_P.items()}, **{
        'T1B': 'عرض القيمة', 'T1L': 'شريحة عرض تقديمي', 'T2B': 'الملخص التنفيذي',
        'T3B1': 'نظرة عامة على', 'T3B2': 'المؤسسة', 'TSL': 'شريحة',
        'T4B1': 'سياق الأعمال', 'T4B2': 'والتحديات', 'T5B': 'الأهداف الاستراتيجية', 'T6B': 'الحل المقترح',
        'T8B1': 'خارطة طريق', 'T8B2': 'التنفيذ', 'T9B': 'نموذج التشغيل', 'T10B1': 'مؤشرات الأداء', 'T10B2': 'ومقاييس النجاح',
        'T11B': 'المخاطر وسبل التخفيف', 'T12B1': 'الخلاصة', 'T12B2': 'والخطوات التالية',
        'SMP': 'هذا نص توضيحي', 'ADD': 'أضف نصًا', 'EDT': 'حرّر النص هنا', 'EDY': 'حرّر نصك هنا',
        'SUM': 'الملخص', 'DATE': 'التاريخ', 'MAIL': 'أدخل بريدك الإلكتروني هنا', 'WEB': 'أدخل موقعك الإلكتروني هنا',
        'ALT1A': 'واجهة زجاجية لمبنى مكاتب', 'ALT1B': 'ردهة مكاتب بنوافذ عالية', 'ALT1C': 'مبنى مكاتب حديث من الخارج',
        'ALT1D': 'مكتب مفتوح بمكاتب عمل', 'ALT2A': 'زميلان يراجعان مستندات على مكتب', 'ALT2B': 'فريق يعمل في غرفة تحكم',
        'ALT3': 'اجتماع عمل حول طاولة اجتماعات', 'ALT4': 'مكتب تنفيذي بإطلالة على المدينة', 'ALT11': 'فريق يتناقش في مكتب',
        'ALT12': 'زملاء في قاعة اجتماعات', 'ALTCH': 'رسم بياني شهري بالأعمدة',
    }),
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🏢',
    'name': 'عرض أعمال المؤسسات', 'nameEn': 'Enterprise Business',
    'description': 'إحدى عشرة شريحة مؤسسية: عرض القيمة، ملخص تنفيذي، أهداف، حل مقترح، خارطة طريق، مؤشرات أداء، مخاطر وخلاصة',
    'descriptionEn': 'Eleven corporate slides: value proposition, summary, objectives, solution, roadmap, KPIs, risks and next steps',
    'sections': [
        {'title': 'عرض القيمة', 'titleEn': 'Value Proposition', 'needsData': True},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary'},
        {'title': 'نظرة عامة على المؤسسة', 'titleEn': 'Organization Overview'},
        {'title': 'سياق الأعمال والتحديات', 'titleEn': 'Business Context & Challenges'},
        {'title': 'الأهداف الاستراتيجية', 'titleEn': 'Strategic Objectives', 'needsData': True},
        {'title': 'الحل المقترح', 'titleEn': 'Proposed Solution'},
        {'title': 'خارطة طريق التنفيذ', 'titleEn': 'Implementation Roadmap'},
        {'title': 'نموذج التشغيل', 'titleEn': 'Operating Model'},
        {'title': 'مؤشرات الأداء ومقاييس النجاح', 'titleEn': 'KPIs & Success Metrics', 'needsData': True},
        {'title': 'المخاطر وسبل التخفيف', 'titleEn': 'Risks & Mitigation'},
        {'title': 'الخلاصة والخطوات التالية', 'titleEn': 'Conclusion & Next Steps'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ أعمدة شريحة مؤشرات الأداء تُرسم من كتلة chart-data (القيم نسبة من 100 والشهران المُبرزان في highlight)، والأشرطة المائلة والأشكال رسوم SVG.',
}
