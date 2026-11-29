# -*- coding: utf-8 -*-
# نموذج «ملف شركة ابتكار التقنية المالية»: ست عشرة شريحة بهوية أخضر داكن وليموني، وأشكال «ورقية» بزوايا مستديرة متكررة،
# وتدرّج فيروزي يتلاشى إلى الأبيض. كل الأشكال كتل CSS بإحداثيات مطلقة، والرسم البياني SVG يُرسم من كتلة chart-data.
import math

KEY = 'sl-fintech-innovation'
TITLE = {'ar': 'الملف التعريفي لشركة ابتكار التقنية المالية', 'en': 'Fintech Innovation Company Profile'}
COMMENT = 'نموذج «ملف شركة ابتكار التقنية المالية»: غلاف، محتويات، ملخص تنفيذي، فرصة، عرض قيمة، تقنية، نموذج عمل، زخم سوق، امتثال، واجهات، تجربة مستخدم، خارطة طريق، فريقان، أسئلة، وشكر وتواصل. الأشكال الورقية كتل بزوايا منطقية تنعكس تلقائيًا.'
VARS = ('--ink: #111111; --dk: #193834; --lm: #C2E762; --lmt: #A3D21F; --teal: #A5DAD2; --nv: #132E40; '
        '--sky: #ABE0FF; --pale: #E5F6D2; --gry: #F1F1F1; --accent: #C2E762; --bg: #FFFFFF;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .t { position: absolute; margin: 0; }
  .b { position: absolute; }
  .dk { background: var(--dk); } .lm { background: var(--lm); } .nv { background: var(--nv); } .pl { background: var(--pale); }
  /* تدرّج فيروزي يتلاشى نحو البداية (ينعكس في العربية) */
  .fd { background: linear-gradient(90deg, rgb(165 218 210 / 0), var(--teal)); }
  html[dir="rtl"] .fd { background: linear-gradient(270deg, rgb(165 218 210 / 0), var(--teal)); }
  .fd2 { background: linear-gradient(90deg, #17270C, rgb(23 55 50 / 0)); }
  html[dir="rtl"] .fd2 { background: linear-gradient(270deg, #17270C, rgb(23 55 50 / 0)); }
  .mir { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; pointer-events: none; }
  html[dir="rtl"] .mir { transform: scaleX(-1); }
  .full { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; pointer-events: none; }
  .co { font-size: 17px; letter-spacing: 3.3px; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 19px; font-weight: 500; }
  .ttl { font-size: 42px; font-weight: 700; color: var(--dk); white-space: nowrap; letter-spacing: -0.4px; }
  .ttl .l { font-weight: 300; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-weight: 800; }
  html[lang="ar"] .ttl .l { font-weight: 400; }
  .bo { font-weight: 700; } .se { font-weight: 600; } .li { font-weight: 300; }
  html[lang="ar"] .li { font-weight: 400; }
  .w { color: #fff; } .k { color: #000; } .cd { color: var(--dk); } .cl { color: var(--lmt); } .cL { color: var(--lm); }
  .sp { letter-spacing: 2.6px; }
  html[lang="ar"] .sp { letter-spacing: 0; }
  .ic { position: absolute; display: block; }
  .logo { position: absolute; width: 56px; height: 60px; }
  .orb { position: absolute; border-radius: 50%; background: radial-gradient(circle, #E8F5C6 0, #EEF8D8 68%, rgb(255 255 255 / 0) 100%); }
  .orb i { position: absolute; inset: 22%; border-radius: 50%; background: linear-gradient(150deg, #C9EA74, #DDF1A9); }
  .hl { position: absolute; height: 1px; background: #C8C8C8; }
  .sh { box-shadow: 0 6px 18px rgb(0 0 0 / .22); }
  .ph { position: absolute; background: var(--gry); display: flex; align-items: center; justify-content: center; text-align: center; font-size: 18px; line-height: 22.5px; letter-spacing: 3.6px; color: #111; text-transform: uppercase; }
  html[lang="ar"] .ph { letter-spacing: 0; font-size: 20px; line-height: 28px; }
  .ctr { text-align: center; }
  .end { text-align: end; }
  /* الشريحة 4: الجدول */
  .s4 .row { position: absolute; height: 68px; }
  .s4 .r1 { background: #F2F2F2; } .s4 .r2 { background: #E6E6E6; }
  /* الشريحة 6: دائرة التدرّج */
  .s6 .ball { position: absolute; border-radius: 50%; background: linear-gradient(135deg, #A3D9CF 10%, #C2E762 90%); }
  /* الشريحة 8 */
  .s8 .badge { position: absolute; width: 104px; height: 104px; border-radius: 50%; background: var(--nv); color: #fff; display: grid; place-items: center; font-size: 24px; }
  .s8 .lbl { font-size: 17px; letter-spacing: 4.6px; color: var(--dk); }
  html[lang="ar"] .s8 .lbl { letter-spacing: 0; font-size: 19px; font-weight: 500; }
  /* الشريحة 11: بطاقات الآراء */
  .s11 .rv { position: absolute; border: 3px solid var(--lm); border-radius: 16px; }
  /* الشريحة 12: الخط الزمني */
  .s12 .tl { position: absolute; top: 527px; inset-inline-start: 0; width: 1280px; height: 6px;
    background: linear-gradient(90deg, #C2E762 0%, #C2E762 2%, #8CA64C 24%, #C2E762 26.5%, #1E3A40 50%, #6F8C49 73%, #C2E762 75%, #C2E762 100%); }
  html[dir="rtl"] .s12 .tl { transform: scaleX(-1); }
  .s12 .dot { position: absolute; width: 27px; height: 27px; border-radius: 50%; }
  /* الشريحتان 13 و14: إطارات الصور */
  .fr { position: absolute; border: 3px solid var(--nv); }
  .gph { position: absolute; background: #E6E6E6; }
  .role { color: #1D2C33; }
  .s16 { color: #fff; }
"""

CO = '<p class="t co" style="%s">§CO§</p>'

# ---------- أدوات توليد الكتل والنصوص ----------

def P(x, cap, f, lh, end=False):
    """موضع نص بحيث يقع أعلى الحروف الكبيرة عند cap (للخط Open Sans)."""
    top = cap - lh / 2 + 0.326 * f
    side = ('inset-inline-end:%dpx' % (1280 - x)) if end else ('inset-inline-start:%dpx' % x)
    return 'top:%.1fpx;%s' % (top, side)


def T(tok, x, cap, f, lh=None, w=None, cls='', end=False, tag='p', st=''):
    lh = lh or round(f * 1.25)
    s = P(x, cap, f, lh, end) + ';font-size:%spx;line-height:%spx' % (f, lh)
    if w: s += ';width:%dpx' % w
    if end: s += ';text-align:end'
    if st: s += ';' + st
    return '<%s class="t %s" style="%s">§%s§</%s>' % (tag, cls, s, tok, tag)


def B(x, y, w, h, cls='dk', tl=0, tr=0, bl=0, br=0, st='', inner=''):
    s = 'top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx' % (y, x, w, h)
    for v, p in ((tl, 'start-start'), (tr, 'start-end'), (bl, 'end-start'), (br, 'end-end')):
        if v: s += ';border-%s-radius:%dpx' % (p, v)
    if st: s += ';' + st
    return '<div class="b %s" style="%s">%s</div>' % (cls, s, inner)


def ICON(svg, x, y, size, color='currentColor', st=''):
    return '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;color:%s%s">%s</svg>' % (
        y, x, size, size, color, (';' + st) if st else '', svg)


def LOGO(x, y, s=56):
    return ('<svg class="logo" viewBox="0 0 56 60" aria-hidden="true" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx">'
            '<rect x="9" y="11" width="38" height="38" rx="13" transform="rotate(-9 28 30)" fill="none" stroke="#C2E762" stroke-width="9"/></svg>') % (y, x, s, round(s * 60 / 56))


def ORB(cx, cy, r):
    return '<div class="orb" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"><i></i></div>' % (cy - r, cx - r, 2 * r, 2 * r)


def HL(x, y, w, color=''):
    return '<div class="hl" style="top:%dpx;inset-inline-start:%dpx;width:%dpx%s"></div>' % (y, x, w, (';background:' + color) if color else '')


# ---------- الأيقونات ----------
MINUS = '<circle cx="12" cy="12" r="12" fill="currentColor"/><rect x="6.5" y="10.8" width="11" height="2.4" rx="1" fill="#fff"/>'
CHECK = '<circle cx="12" cy="12" r="12" fill="currentColor"/><path d="M6.8 12.4l3.4 3.3 7-7" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
ARR_DN = '<circle cx="12" cy="12" r="10.8" fill="#fff" stroke="#BDBDBD" stroke-width="1.5"/><path d="M12 6v11.5M7.6 13l4.4 4.5 4.4-4.5" fill="none" stroke="#BDBDBD" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
ARR_UP = '<circle cx="12" cy="12" r="10.8" fill="#fff" stroke="#BDBDBD" stroke-width="1.5"/><path d="M12 18V6.5M7.6 11L12 6.5 16.4 11" fill="none" stroke="#BDBDBD" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
I_CHART = ('<path d="M1.5 2.5h1.7v17.8H22.5V22H1.5z" fill="currentColor"/>'
           '<rect x="5" y="13" width="3.2" height="6" fill="currentColor"/><rect x="9.5" y="10.5" width="3.2" height="8.5" fill="currentColor"/>'
           '<rect x="14" y="12" width="3.2" height="7" fill="currentColor"/><rect x="18.5" y="6.5" width="3.2" height="12.5" fill="currentColor"/>'
           '<path d="M5 10.5l4.3-4 3 2.6L17.6 4" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M15.3 3.2l4.2-.9-.9 4.2z" fill="currentColor"/>')


def _shutter():
    s = '<circle cx="12" cy="12" r="10.5" fill="currentColor"/>'
    for k in range(6):
        a = math.radians(k * 60 - 90); b = math.radians(k * 60 - 90 + 115)
        s += '<path d="M%.2f %.2f L%.2f %.2f" stroke="#fff" stroke-width="1.5"/>' % (12 + 11 * math.cos(a), 12 + 11 * math.sin(a), 12 + 4.2 * math.cos(b), 12 + 4.2 * math.sin(b))
    return s


def _cube(cx, cy, r):
    p = [(cx, cy - r), (cx + r * .87, cy - r / 2), (cx + r * .87, cy + r / 2), (cx, cy + r), (cx - r * .87, cy + r / 2), (cx - r * .87, cy - r / 2)]
    d = 'M' + ' L'.join('%.2f %.2f' % q for q in p) + 'z'
    return ('<path d="%s" fill="currentColor"/><path d="M%.2f %.2f L%.2f %.2f L%.2f %.2f M%.2f %.2f V%.2f" fill="none" stroke="#fff" stroke-width=".9"/>'
            % (d, cx - r * .87, cy - r / 2, cx, cy, cx + r * .87, cy - r / 2, cx, cy, cy + r))


I_CUBES = (_cube(12, 5.6, 4.6) + _cube(5.4, 17.2, 4.6) + _cube(18.6, 17.2, 4.6)
           + '<path d="M8.4 9.6l-1.6 2.6M15.6 9.6l1.6 2.6M10 18.6h4" stroke="currentColor" stroke-width="1.4"/>')
I_BRIEF = ('<path d="M8 7V4.6A1.6 1.6 0 0 1 9.6 3h4.8A1.6 1.6 0 0 1 16 4.6V7h-1.9V4.9H9.9V7z" fill="currentColor"/>'
           '<rect x="1.5" y="7" width="21" height="14.5" rx="1.6" fill="currentColor"/><rect x="1.5" y="12.4" width="21" height="1.1" fill="#fff"/>'
           '<rect x="10.2" y="11" width="3.6" height="3.8" rx=".5" fill="#fff"/><rect x="10.9" y="11.7" width="2.2" height="2.4" fill="currentColor"/>')


def _badge():
    pts = []
    for k in range(32):
        r = 11.5 if k % 2 == 0 else 10
        a = math.radians(k * 360 / 32)
        pts.append('%.2f %.2f' % (12 + r * math.cos(a), 12 + r * math.sin(a)))
    return ('<path d="M' + ' L'.join(pts) + 'z" fill="currentColor"/>'
            '<circle cx="12" cy="12" r="6.6" fill="none" stroke="#fff" stroke-width="1.5"/>'
            '<path d="M9 12.2l2.1 2.1 4-4.2" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>')


I_SHUTTER = _shutter()
I_BADGE = _badge()
I_MAIL = ('<path d="M2.5 9.5L12 3l9.5 6.5V21h-19z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>'
          '<rect x="6.2" y="5.5" width="11.6" height="9.5" fill="currentColor"/><path d="M8.3 8h7.4M8.3 10.4h7.4M8.3 12.8h5" stroke="#193834" stroke-width="1.2"/>'
          '<path d="M2.5 9.5l9.5 6.5 9.5-6.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>')
I_PHONE = ('<path d="M6.4 4l2.7 3.3-1.6 2.3a12 12 0 0 0 6.5 6.5l2.3-1.6 3.3 2.7-1.8 3a3 3 0 0 1-3 .9C9.1 19.4 5 15.3 3.3 9.6a3 3 0 0 1 .9-3z" fill="currentColor"/>'
           '<path d="M13.6 3.4a7.6 7.6 0 0 1 7 7M13.4 6.6a4.4 4.4 0 0 1 4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>')
I_GLOBE = ('<circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.6"/><ellipse cx="12" cy="12" rx="4" ry="9.5" fill="none" stroke="currentColor" stroke-width="1.4"/>'
           '<path d="M2.5 12h19M4 7.6h16M4 16.4h16" stroke="currentColor" stroke-width="1.4"/>')
I_CITY = ('<path d="M2 21V9h5V4.5h6.5V21zM14.5 21V11H22v10z" fill="currentColor"/>'
          '<path d="M4 11.5h1.4v1.6H4zM4 15h1.4v1.6H4zM9 7h1.4v1.6H9zM11 7h1.4v1.6H11zM9 10.5h1.4v1.6H9zM11 10.5h1.4v1.6H11zM9 14h1.4v1.6H9zM11 14h1.4v1.6H11zM16.5 13.5h1.4v1.6h-1.4zM19 13.5h1.4v1.6H19zM16.5 17h1.4v1.6h-1.4zM19 17h1.4v1.6H19z" fill="#193834"/>')
AVATAR = ('<svg class="ic" viewBox="0 0 74 74" aria-hidden="true" style="top:%dpx;inset-inline-start:%dpx;width:74px;height:74px">'
          '<circle cx="37" cy="37" r="37" fill="#E6F6D3"/><circle cx="37" cy="31" r="12.5" fill="#C2E762"/>'
          '<path d="M13.5 64a25 17 0 0 1 47 0a37 37 0 0 1-47 0z" fill="#C2E762"/></svg>')
QUOTE = ('<svg class="ic" viewBox="0 0 50 40" aria-hidden="true" style="top:%dpx;inset-inline-start:%dpx;width:50px;height:40px">'
         '<path d="M0 40V21C0 9 5 2 16 0l2.5 4.5C12.5 6.8 10.2 10.5 10 16h10v24zM29 40V21C29 9 34 2 45 0l2.5 4.5C41.5 6.8 39.2 10.5 39 16h10v24z" fill="#3F623A"/></svg>')


def _stars():
    s = ''
    for k in range(5):
        cx = 11 + k * 24
        pts = []
        for j in range(10):
            r = 11 if j % 2 == 0 else 4.6
            a = math.radians(-90 + j * 36)
            pts.append('%.2f %.2f' % (cx + r * math.cos(a), 11.5 + r * math.sin(a)))
        s += '<path d="M' + ' L'.join(pts) + 'z"/>'
    return s


STARS = ('<svg class="ic" viewBox="0 0 118 22" aria-hidden="true" style="top:%dpx;inset-inline-start:%dpx;width:118px;height:22px;fill:#C2E762">' + _stars() + '</svg>')

# زخرفة أعلى النهاية المشتركة (الشرائح 4 و12 و13 و14)
DECO_TR = (B(700, 25, 191, 78, 'fd') + B(891, 25, 194, 78, 'dk', tr=78)
           + B(1235, 0, 45, 45, 'lm') + B(1085, 0, 195, 77, 'dk', bl=77, tr=45)
           + B(1085, 103, 195, 77, 'dk', bl=77))

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="fi-g3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FC6B8"/><stop offset=".7" stop-color="#C9E8E2"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="fi-g7" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C2E762"/><stop offset="1" stop-color="#E8F6D8"/></linearGradient>'
               '</defs>')

# ---------- الشرائح ----------

def head(tok='TTL', cap=121, x=36):
    return CO % P(42, 77, 17, 21) + '<h1 class="t ttl" style="%s;line-height:51px">§%s§</h1>' % (P(x, cap, 42, 51), tok)


# 1) الغلاف
S1 = ''.join([
    B(1210, 90, 70, 70, 'lm'), B(1005, 50, 275, 110, 'dk', tl=110, br=70),
    B(1210, 200, 70, 70, 'lm'), B(1005, 200, 275, 110, 'dk', tl=110, tr=70),
    B(1005, 348, 275, 110, 'dk', tl=110),
    B(1210, 538, 70, 70, 'lm'), B(1005, 498, 275, 110, 'dk', tl=110, br=70),
    B(465, 160, 262, 110, 'fd'), B(727, 200, 70, 70, 'lm'), B(727, 160, 278, 110, 'dk', bl=70, br=110),
    B(727, 310, 70, 70, 'lm'), B(727, 310, 278, 110, 'dk', tl=70, br=110),
    B(465, 459, 262, 110, 'fd'), B(727, 499, 70, 70, 'lm'), B(727, 459, 278, 110, 'dk', bl=70, br=110),
    B(0, 608, 1005, 112, 'dk', br=110),
    LOGO(68, 80),
    T('LOGO', 148, 98, 17, 23, cls='sp k'),
    '<h1 class="t bo k" style="%s;font-size:63px;line-height:77px;white-space:nowrap;letter-spacing:-0.5px">§T1§</h1>' % P(73, 225, 63, 77),
    T('SUB', 73, 505, 31, 38, cls='k', st='letter-spacing:2.2px;white-space:nowrap'),
])

# 2) جدول المحتويات
S2 = [head().replace('<h1 class="t ttl" style="%s;line-height:51px">§TTL§</h1>' % P(36, 121, 42, 51),
                      '<h1 class="t ttl" style="%s;font-size:63px;line-height:77px">§TTL§</h1>' % P(36, 126, 63, 77)),
      B(30, 348, 390, 110, 'fd'), B(483, 388, 70, 70, 'lm'), B(276, 348, 277, 110, 'dk', tl=110, br=70),
      B(0, 498, 70, 70, 'lm'), B(0, 458, 276, 110, 'dk', br=110, bl=70),
      B(483, 498, 70, 70, 'lm'), B(276, 498, 277, 112, 'dk', tl=110, tr=70),
      B(0, 610, 70, 70, 'lm'), B(0, 610, 276, 110, 'dk', br=110, tl=70)]
for i, (cap, cy) in enumerate(zip((116, 247, 378, 510), (135, 270, 402, 534))):
    n = i + 1
    S2 += [T('N%d' % n, 604, cap, 30, 39, cls='li cl'), T('H2_%d' % n, 703, cap, 28, 39, w=360, cls='bo cd'),
           ORB(1191, cy, 39), HL(600, (216, 345, 477, 609)[i], 630, '#C8C8C8')]
S2 = ''.join(S2)

# 3) الملخص التنفيذي
def card3(dx, dy):
    ox, oy = 30 + dx, 400 + dy
    svg = ('<svg class="mir" viewBox="0 0 1280 720" aria-hidden="true">'
           '<path d="M%d,%d V%d Q%d,%d %d,%d H%d A150,150 0 0 1 %d,%d" fill="none" stroke="url(#fi-g3)" stroke-width="3"/></svg>'
           % (ox + 6, oy + 165, oy + 20, ox + 6, oy + 7, ox + 19, oy + 7, ox + 255, ox + 370, oy + 155))
    return ''.join([svg, ORB(348 + dx, 440 + dy, 38),
                    T('H3', 74 + dx, 473 + dy, 20, 25, w=300, cls='bo k'),
                    T('B3', 73 + dx, 514 + dy, 18, 23, w=270, cls='k'),
                    T('SMALL', 77 + dx, 589 + dy, 15, 19, w=280, cls='k'), HL(68 + dx, 615 + dy, 297),
                    T('INS', 77 + dx, 634 + dy, 15, 19, w=280, cls='k'), HL(68 + dx, 661 + dy, 297)])


S3 = [head('TTL3'), B(845, 20, 435, 700, 'dk', tl=190),
      T('HS', 37, 206, 22, 29, w=318, cls='bo k'), T('BODY', 36, 308, 18, 23, w=320, cls='k'),
      card3(0, 0), card3(388, -97)]
for i, cap in enumerate((152, 338, 524)):
    S3 += [T('V3_%d' % (i + 1), 947, cap, 36, 44, cls='li cl', tag='p'), HL(947, (209, 393, 579)[i], 61, '#fff'),
           T('B3R', 946, (247, 432, 618)[i], 18, 23, w=290, cls='w')]
S3 = ''.join(S3)

# 4) الفرصة
S4 = [head('TTL4'), DECO_TR,
      B(35, 201, 463, 68, 'dk', tl=30), B(774, 201, 467, 68, 'lm', tr=30)]
for i in range(5):
    y = 269 + 68 * i
    c = 'row r%d' % (1 if i % 2 == 0 else 2)
    S4 += ['<div class="%s" style="top:%dpx;inset-inline-start:35px;width:463px"></div>' % (c, y),
           '<div class="%s" style="top:%dpx;inset-inline-start:774px;width:467px"></div>' % (c, y),
           ICON(MINUS, 56, y + 23, 22, 'var(--dk)'), T('ROW', 104, y + 27, 18, 23, w=380, cls='k'),
           ICON(CHECK, 804, y + 23, 22, 'var(--lm)'), T('ROW', 855, y + 27, 18, 23, w=370, cls='k')]
S4 += ['<div class="b sh" style="top:193px;inset-inline-start:498px;width:276px;height:454px;background:#fff"></div>',
       T('H4', 101, 229, 20, 25, cls='bo w'), T('H4', 849, 229, 20, 25, cls='bo cd'),
       T('HS4', 518, 350, 20, 25, w=236, cls='bo k ctr'), T('BODY', 528, 441, 18, 23, w=216, cls='k ctr')]
S4 = ''.join(S4)

# 5) عرض القيمة
S5 = [head('TTL5'),
      B(0, 225, 83, 93, 'fd'), B(83, 225, 235, 93, 'dk', tr=93),
      B(318, 194, 130, 94, 'dk', bl=94), B(318, 318, 130, 94, 'dk', bl=94),
      B(436, 194, 242, 461, 'dk', tr=24, br=24, bl=24), B(700, 194, 242, 461, 'dk', tl=24, tr=24, br=24, bl=24),
      B(967, 194, 340, 461, 'dk', tl=24, bl=24),
      T('HS', 37, 457, 22, 29, w=318, cls='bo k'), T('BODY', 37, 564, 19, 25, w=340, cls='k')]
for dx in (0, 268, 537):
    S5 += [T('P75', 459 + dx, 248, 46, 56, cls='li cl'), T('H5', 461 + dx, 457, 20, 25, w=170, cls='bo w'),
           T('B5', 461 + dx, 523, 18, 23, w=175, cls='w')]
S5 = ''.join(S5)

# 6) التقنية والبنية
S6 = [CO % P(42, 77, 17, 21), '<h1 class="t ttl" style="%s;line-height:51px">§TTL6§</h1>' % P(36, 121, 42, 51),
      T('HS6', 37, 320, 22, 29, w=560, cls='bo k'), T('BODY', 36, 398, 19, 25, w=560, cls='k'),
      B(0, 504, 138, 111, 'fd'), B(138, 504, 277, 111, 'dk', tr=110),
      B(620, 467, 70, 70, 'lm'), B(415, 467, 275, 111, 'dk', bl=110, tr=50), B(415, 615, 275, 105, 'dk', bl=110),
      '<div class="ball" style="top:52px;inset-inline-start:886px;width:120px;height:120px"></div>',
      T('H5', 1027, 94, 20, 25, w=200, cls='bo cd'), ICON(ARR_DN, 931, 187, 31)]
for i, (y, c, hc) in enumerate(((224, 'dk', 'w'), (389, 'lm', 'cd'), (554, 'nv', 'w'))):
    S6 += [B(678, y, 537, 106, c, tl=16, tr=16, bl=16, br=16),
           T('H4', 678, y + 25, 20, 25, w=537, cls='bo ctr ' + hc), T('INS', 678, y + 61, 18, 23, w=537, cls='ctr ' + hc)]
for y in (359, 524):
    S6 += [T('TX', 881, y - 7, 18, 23, w=240, cls='k', end=True), ICON(ARR_UP, 903, y - 16, 32), ICON(ARR_DN, 963, y - 16, 32),
           T('TX', 1015, y - 7, 18, 23, w=240, cls='k')]
S6 = ''.join(S6)

# 7) نموذج العمل
C7 = [(656, 138), (352, 303), (963, 303), (340, 580), (977, 580)]
svg7 = ['<svg class="full" viewBox="0 0 1280 720" aria-hidden="true">',
        '<circle cx="656" cy="452" r="215.5" fill="#fff" stroke="#193834" stroke-width="3"/>',
        '<circle cx="656" cy="452" r="195" fill="none" stroke="#193834" stroke-width="1"/>',
        '<circle cx="656" cy="452" r="176" fill="url(#fi-g7)"/>',
        '<path d="M656,212 V468 M352,303 L656,468 L963,303 M340,580 L656,431 L977,580" fill="none" stroke="#193834" stroke-width="4" stroke-linejoin="miter"/>']
for cx, cy in C7:
    svg7.append('<circle cx="%d" cy="%d" r="72" fill="#fff" stroke="#193834" stroke-width="3"/><circle cx="%d" cy="%d" r="65" fill="none" stroke="#193834" stroke-width="1"/>' % (cx, cy, cx, cy))
svg7.append('</svg>')
S7 = [head('TTL7'), ''.join(svg7)]
for (cx, cy), ic in zip(C7, (I_CHART, I_SHUTTER, I_CUBES, I_BRIEF, I_BADGE)):
    S7.append(ICON(ic, cx - 30, cy - 30, 60, 'var(--dk)'))
S7 += [T('H7', 771, 80, 20, 25, w=170, cls='bo k'), T('B7T', 771, 146, 18, 23, w=260, cls='k'),
       T('H7', 239, 256, 20, 25, w=170, cls='bo k', end=True), T('B7', 239, 321, 18, 23, w=170, cls='k', end=True),
       T('H7', 1078, 256, 20, 25, w=170, cls='bo k'), T('B7', 1078, 321, 18, 23, w=170, cls='k'),
       T('H7', 239, 523, 20, 25, w=170, cls='bo k', end=True), T('B7', 239, 589, 18, 23, w=170, cls='k', end=True),
       T('H7', 1078, 523, 20, 25, w=170, cls='bo k'), T('B7', 1078, 589, 18, 23, w=170, cls='k'),
       T('HS7', 541, 518, 20, 25, w=230, cls='bo k ctr')]
S7 = ''.join(S7)

# 8) الزخم في السوق
S8 = [head('TTL8'),
      T('HS', 37, 214, 22, 29, w=318, cls='bo k'), T('B8', 37, 320, 19, 25, w=300, cls='k'),
      '<svg class="full" id="fi-chart" viewBox="0 0 1280 720" aria-hidden="true"></svg>',
      '<div class="badge" style="top:78px;inset-inline-start:863px">§BADGE§</div>',
      B(397, 185, 343, 228, 'lm', tl=24, tr=24, bl=24, br=24),
      T('P75', 430, 222, 46, 56, cls='li cd'), T('H4', 432, 302, 20, 25, cls='bo k'), T('B8', 432, 344, 18, 23, w=290, cls='k'),
      B(34, 435, 343, 228, 'dk', tl=24, tr=24, bl=24, br=24),
      T('P75', 66, 472, 46, 56, cls='li cl'), T('H4', 68, 551, 20, 25, cls='bo w'), T('B8', 68, 593, 18, 23, w=290, cls='w'),
      B(397, 435, 343, 228, '', tl=24, tr=24, bl=24, br=24, st='border:3px solid #C6C6C6;background:#fff'),
      T('P75', 430, 472, 46, 56, cls='li cl'), T('H4', 432, 551, 20, 25, cls='bo k'), T('B8', 432, 593, 18, 23, w=290, cls='k'),
      B(758, 435, 540, 285, '', tl=24, st='background:var(--sky)')]
for dx, v in ((0, 'V8A'), (259, 'V8B')):
    S8 += [T('LBL', 790 + dx, 503, 17, 21, cls='lbl', st='white-space:nowrap'), T(v, 790 + dx, 545, 54, 64, cls='bo cd'),
           T('STMT', 790 + dx, 609, 18, 23, w=200, st='color:#2C403C')]
S8 = ''.join(S8)

# 9) الامتثال والأمن والتنظيم
S9 = [CO % P(42, 77, 17, 21), '<h1 class="t ttl" style="%s;line-height:51px">§TTL9§</h1>' % P(36, 121, 42, 51),
      '<svg class="mir" viewBox="0 0 1280 720" aria-hidden="true" fill="none" stroke-width="1.3">'
      '<path d="M190,595 V364 A50,50 0 0 1 240,314 H427" stroke="#193834"/>'
      '<path d="M447,497 V266 A50,50 0 0 1 497,216 H684" stroke="#A6CF4A"/>'
      '<path d="M695,400 V171 A50,50 0 0 1 745,121 H932" stroke="#193834"/>'
      '<path d="M942,310 V87 A60,60 0 0 1 1002,27 H1290" stroke="#A6CF4A"/></svg>',
      B(942, 314, 311, 84, 'pl', tl=12, bl=12), B(695, 411, 558, 86, 'nv', tl=12, bl=12),
      B(447, 509, 806, 86, 'lm', tl=12, bl=12), B(190, 607, 1063, 86, 'dk', tl=12, bl=12),
      T('SMPL', 951, 349, 20, 26, cls='k'), T('INS', 704, 447, 20, 26, cls='w'),
      T('LONG', 456, 545, 20, 26, cls='k'), T('LONG', 199, 643, 20, 26, cls='w')]
for x, cap in ((218, 384), (465, 301), (715, 201), (968, 115)):
    S9 += [T('H9', x, cap, 18, 23, w=200, cls='bo k'), T('B9', x, cap + 77, 15, 19, w=220, cls='k')]
S9 = ''.join(S9)

# 10) واجهة المنتج
S10 = ''.join([
    B(670, 0, 610, 720, 'dk'), B(670, 41, 305, 121, 'lm', tr=121),
    B(1210, 0, 70, 70, 'lm'), B(975, 0, 305, 122, '', bl=122, tr=70, st='background:#fff'),
    B(1100, 162, 180, 122, 'lm'), head('TTL10'),
    '<div class="ph sh" style="top:72px;inset-inline-start:717px;width:533px;height:281px;border-radius:22px;letter-spacing:4px">§WEB§</div>',
    '<div class="ph sh" style="top:215px;inset-inline-start:56px;width:235px;height:409px;border-radius:30px">§MOB§</div>',
    '<div class="ph sh" style="top:246px;inset-inline-start:321px;width:235px;height:409px;border-radius:30px">§MOB§</div>',
    T('HS', 755, 398, 22, 29, w=470, cls='bo cL'), T('BODY', 755, 476, 20, 25, w=500, cls='w'),
    T('B3R', 753, 543, 18, 23, w=300, cls='w'), T('B3R', 753, 631, 18, 23, w=300, cls='w'),
    HL(670, 550, 65, '#fff'), HL(670, 641, 65, '#fff'),
])

# 11) تجربة المستخدم
S11 = [B(670, 0, 610, 720, 'dk'), head('TTL11'),
       B(0, 500, 125, 111, 'fd'), B(125, 500, 300, 111, 'dk'), B(420, 463, 250, 111, 'dk'), B(405, 610, 265, 110, 'lm', bl=110),
       '<div class="ph sh" style="top:238px;inset-inline-start:297px;width:234px;height:408px;border-radius:30px">§MOB§</div>',
       '<div class="ph sh" style="top:269px;inset-inline-start:561px;width:235px;height:408px;border-radius:30px">§MOB§</div>',
       T('HS', 37, 245, 22, 29, w=245, cls='bo k'), T('B11', 37, 381, 19, 25, w=260, cls='k')]
for cx, cy in ((697, 72), (822, 272), (822, 468)):
    S11 += ['<div class="rv" style="top:%dpx;inset-inline-start:%dpx;width:433px;height:158px"></div>' % (cy, cx),
            AVATAR % (cy + 26, cx + 16), QUOTE % (cy + 24, cx + 109), STARS % (cy + 24, cx + 281),
            T('B3R', cx + 121, cy + 75, 18, 23, w=290, cls='w')]
S11 = ''.join(S11)

# 12) خارطة الطريق
S12 = [head('TTL12'), DECO_TR,
       '<svg class="mir" viewBox="0 0 1280 720" aria-hidden="true" fill="none" stroke="#193834" stroke-width="1.2">']
for x0 in (30, 339, 642, 950):
    S12.append('<path d="M%d,520 V279 A40,40 0 0 1 %d,239 H%d A40,40 0 0 1 %d,279 V285"/><path d="M%d,279 L%d,286 L%d,279"/>'
               % (x0, x0 + 40, x0 + 150, x0 + 190, x0 + 185, x0 + 190, x0 + 195))
S12.append('</svg><div class="tl"></div>')
for i, x in enumerate((47, 356, 659, 968)):
    c, tc = ('dk', 'w') if i % 2 == 0 else ('lm', 'cd')
    S12 += [B(x, 300, 262, 208, c, tl=24, tr=24, bl=24, br=24), B(x, 552, 262, 85, c, tl=16, tr=16, bl=16, br=16),
            T('H5', x + 29, 342, 20, 25, w=200, cls='bo ' + tc), T('B5', x + 29, 406, 18, 23, w=190, cls=tc),
            T('TX', x + (22 if i % 2 == 0 else 29), 589, 18, 23, w=230, cls=tc),
            '<div class="dot %s" style="top:517px;inset-inline-start:%dpx"></div>' % (c, (30, 339, 642, 950)[i] - 13)]
S12 = ''.join(S12)

# 13) فريق القيادة
S13 = [head('TTL13'), DECO_TR, B(0, 445, 1280, 173, 'lm'), B(0, 618, 1280, 18, 'dk')]
for dx in (0, 604):
    S13 += ['<div class="gph" style="top:214px;inset-inline-start:%dpx;width:237px;height:404px"></div>' % (62 + dx),
            '<div class="fr" style="top:231px;inset-inline-start:%dpx;width:270px;height:349px;border-start-start-radius:48px;border-end-end-radius:48px"></div>' % (46 + dx),
            T('NAME', 340 + dx, 272, 28, 32, w=260, cls='bo cd'), T('ROLE', 340 + dx, 346, 20, 25, cls='li role'),
            HL(338 + dx, 388, 65, 'var(--lm)'), T('PROF', 339 + dx, 487, 18, 23, w=265, cls='k')]
S13 = ''.join(S13)

# 14) فريقنا
S14 = [head('TTL14'), DECO_TR, B(0, 316, 1280, 18, 'nv'), B(0, 334, 1280, 90, 'lm')]
for x, fx in ((45, 36), (438, 429), (839, 829)):
    S14 += ['<div class="gph" style="top:175px;inset-inline-start:%dpx;width:147px;height:250px"></div>' % x,
            '<div class="fr" style="top:185px;inset-inline-start:%dpx;width:166px;height:216px;border-start-start-radius:30px;border-end-end-radius:30px"></div>' % fx,
            T('NAME', x, 455, 22, 29, w=250, cls='bo cd'), T('ROLE', x, 521, 18, 23, cls='li', st='color:#4F5F6B'),
            '<div class="b lm" style="top:555px;inset-inline-start:%dpx;width:64px;height:3px"></div>' % x,
            T('PROF', x, 581, 15, 19, w=262, cls='k')]
S14 = ''.join(S14)

# 15) الأسئلة
S15 = [B(0, 36, 146, 110, 'fd'), B(146, 36, 276, 110, 'dk', tr=110),
       B(654, 0, 45, 45, 'lm'), B(422, 0, 277, 108, 'dk', bl=110, tr=45), B(422, 146, 277, 111, 'dk', bl=110),
       B(1084, 564, 196, 78, 'dk', tl=78), B(889, 642, 195, 78, 'dk', br=78),
       LOGO(71, 163), T('LOGO', 157, 181, 17, 23, cls='sp k'),
       '<h1 class="t bo cL" style="%s;font-size:150px;line-height:160px;letter-spacing:-2px;white-space:nowrap">§QA§</h1>' % P(76, 313, 150, 160),
       T('Q', 84, 501, 28, 34, cls='bo k', st='white-space:nowrap'), T('BODY15', 84, 570, 19, 25, w=500, cls='k'),
       HL(858, 236, 138, '#C8C8C8'), HL(858, 418, 138, '#C8C8C8')]
for i, (nc, hc) in enumerate(((113, 109), (294, 290), (476, 471))):
    S15 += [T('N%d' % (i + 1), 780, nc, 28, 34, cls='li cl'), T('H4', 858, hc, 20, 25, w=300, cls='bo k'),
            T('B3R', 858, hc + 39, 18, 23, w=300, cls='k')]
S15 = ''.join(S15)

# 16) الشكر والتواصل
S16 = [B(0, 0, 1280, 720, 'dk'),
       B(581, 0, 277, 111, 'lm', br=110, tl=60), B(858, 37, 276, 111, 'lm', tl=110), B(1134, 37, 146, 111, 'fd2'),
       B(581, 148, 277, 111, 'lm', br=110),
       '<p class="t co w" style="%s">§CO§</p>' % P(42, 152, 17, 21),
       '<h1 class="t bo w" style="%s;font-size:60px;line-height:72px;white-space:nowrap">§TY§</h1>' % P(36, 222, 60, 72),
       T('BODY15', 46, 404, 19, 25, w=520, cls='w'),
       LOGO(48, 595, 58), T('LOGO', 128, 611, 17, 23, cls='sp w'),
       HL(630, 478, 236, '#D9D9D9'), HL(943, 478, 236, '#D9D9D9')]
for ic, ix, iy, lab, lx, cap in ((I_MAIL, 633, 303, 'EMAIL', 633, 362), (I_PHONE, 943, 304, 'CONTACT', 948, 362),
                                 (I_GLOBE, 636, 531, 'WEBSITE', 640, 594), (I_CITY, 943, 531, 'WEBSITE', 948, 594)):
    S16 += [ICON(ic, ix, iy, 34, 'var(--lm)'), T(lab, lx, cap, 20, 25, cls='bo w'), T('INS', lx, cap + 34, 18, 23, w=290, cls='w')]
S16 = ''.join(S16)

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16]

N = lambda s: '<bdi dir="ltr">%s</bdi>' % s

STR = {
    'en': {
        'CO': 'YOUR COMPANY NAME HERE', 'LOGO': 'YOUR COMPANY<br>LOGO HERE',
        'T1': 'FINTECH<br>INNOVATION<br>COMPANY PROFILE', 'SUB': 'PRESENTATION TEMPLATE',
        'TTL': 'TABLE OF<br><span style="color:var(--lm)">CONTENTS</span>',
        'N1': '01', 'N2': '02', 'N3': '03', 'N4': '04',
        'H2_1': 'Heading<br>Placeholder', 'H2_2': 'Heading<br>Placeholder', 'H2_3': 'Heading<br>Placeholder', 'H2_4': 'Heading<br>Placeholder',
        'TTL3': 'THE EXECUTIVE SUMMARY<span class="l"> SLIDE</span>',
        'HS': 'Insert your heading statement here. A brief statement about your topic.',
        'BODY': 'Insert your desired text here. This is a sample text.',
        'H3': 'Heading Placeholder', 'B3': 'Insert your desired text here.<br>This is a sample text.',
        'SMALL': 'This is a sample text.', 'INS': 'Insert your desired text here.',
        'V3_1': '$45.3M', 'V3_2': '100+', 'V3_3': '75%',
        'B3R': 'Insert your desired text here.<br>This is a sample text.',
        'TTL4': 'THE OPPORTUNITY<span class="l"> SLIDE</span>', 'ROW': 'Insert your desired text here.',
        'H4': 'Heading Placeholder', 'HS4': 'Insert your heading statement here. This is a sample text.',
        'TTL5': 'VALUE PROPOSITION<span class="l"> SLIDE</span>', 'P75': '75%',
        'H5': 'Heading<br>Placeholder', 'B5': 'Insert your desired text here. This is a sample text.',
        'TTL6': 'DEEP DIVE: PROPRIETARY<br>TECHNOLOGY &amp;<br>ARCHITECTURE<span class="l"> SLIDE</span>',
        'HS6': 'Insert your heading statement here.<br>A brief statement about your topic.', 'TX': 'Insert your text here.',
        'TTL7': 'BUSINESS MODEL<span class="l"> SLIDE</span>', 'H7': 'Heading<br>Placeholder',
        'B7T': 'Insert your desired text here.<br>This is a sample text.', 'B7': 'Insert your desired text here. This is a sample text.',
        'HS7': 'Insert your heading statement here.',
        'TTL8': 'MARKET TRACTION<span class="l"> SLIDE</span>', 'B8': 'Insert your desired text here.<br>This is a sample text.',
        'BADGE': '+5.4%', 'LBL': 'HEADING&nbsp; HERE', 'V8A': '$200M', 'V8B': '300+', 'STMT': 'Insert your desired statement here.',
        'TTL9': 'COMPLIANCE, SECURITY<br>&amp; REGULATION<span class="l"> SLIDE</span>',
        'H9': 'HEADING<br>PLACEHOLDER', 'B9': 'Insert your desired text here.<br>This is a sample text.',
        'SMPL': 'This is a sample text.', 'LONG': 'Insert your desired text here. This is a sample text.',
        'TTL10': 'PRODUCT INTERFACE<span class="l"> SLIDE</span>', 'WEB': 'WEB INTERFACE PLACEHOLDER', 'MOB': 'MOBILE<br>INTERFACE<br>PLACEHOLDER',
        'TTL11': 'USER EXPERIENCE<span class="l"> SLIDE</span>', 'B11': 'Insert your desired text here. This is a sample text.',
        'TTL12': 'STRATEGIC ROADMAP<span class="l"> SLIDE</span>',
        'TTL13': 'THE LEADERSHIP TEAM<span class="l"> SLIDE</span>', 'NAME': 'NAME<br>PLACEHOLDER', 'ROLE': 'ROLE HERE',
        'PROF': 'Insert your desired text here. This is a sample text. A brief statement about your profile.',
        'TTL14': 'OUR TEAM<span class="l"> SLIDE</span>',
        'QA': 'Q&amp;A', 'Q': 'DO YOU HAVE ANY QUESTIONS?',
        'BODY15': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'TY': 'Thank You<br>Connect With Us', 'EMAIL': 'EMAIL', 'CONTACT': 'CONTACT', 'WEBSITE': 'WEBSITE',
    },
    'ar': {
        'CO': 'اسم شركتك هنا', 'LOGO': 'ضع شعار<br>شركتك هنا',
        'T1': 'الملف التعريفي<br>لشركة ابتكار<br>التقنية المالية', 'SUB': 'قالب عرض تقديمي',
        'TTL': 'جدول<br><span style="color:var(--lm)">المحتويات</span>',
        'N1': '01', 'N2': '02', 'N3': '03', 'N4': '04',
        'H2_1': 'عنوان<br>نائب', 'H2_2': 'عنوان<br>نائب', 'H2_3': 'عنوان<br>نائب', 'H2_4': 'عنوان<br>نائب',
        'TTL3': '<span class="l">شريحة </span>الملخص التنفيذي',
        'HS': 'أدخل عبارة العنوان هنا. عبارة موجزة عن موضوعك.',
        'BODY': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'H3': 'عنوان نائب', 'B3': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'SMALL': 'هذا نص توضيحي.', 'INS': 'أدخل النص المطلوب هنا.',
        'V3_1': N('$45.3M'), 'V3_2': N('100+'), 'V3_3': N('75%'),
        'B3R': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'TTL4': '<span class="l">شريحة </span>الفرصة', 'ROW': 'أدخل النص المطلوب هنا.',
        'H4': 'عنوان نائب', 'HS4': 'أدخل عبارة العنوان هنا. هذا نص توضيحي.',
        'TTL5': '<span class="l">شريحة </span>عرض القيمة', 'P75': N('75%'),
        'H5': 'عنوان<br>نائب', 'B5': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'TTL6': '<span class="l">شريحة </span>نظرة معمّقة:<br>التقنية المملوكة<br>والبنية المعمارية',
        'HS6': 'أدخل عبارة العنوان هنا.<br>عبارة موجزة عن موضوعك.', 'TX': 'أدخل نصك هنا.',
        'TTL7': '<span class="l">شريحة </span>نموذج العمل', 'H7': 'عنوان<br>نائب',
        'B7T': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.', 'B7': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'HS7': 'أدخل عبارة العنوان هنا.',
        'TTL8': '<span class="l">شريحة </span>الزخم في السوق', 'B8': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'BADGE': N('+5.4%'), 'LBL': 'العنوان هنا', 'V8A': N('$200M'), 'V8B': N('300+'), 'STMT': 'أدخل العبارة المطلوبة هنا.',
        'TTL9': '<span class="l">شريحة </span>الامتثال<br>والأمن والتنظيم',
        'H9': 'عنوان<br>نائب', 'B9': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'SMPL': 'هذا نص توضيحي.', 'LONG': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'TTL10': '<span class="l">شريحة </span>واجهة المنتج', 'WEB': 'مكان واجهة الويب', 'MOB': 'مكان<br>واجهة<br>الجوال',
        'TTL11': '<span class="l">شريحة </span>تجربة المستخدم', 'B11': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'TTL12': '<span class="l">شريحة </span>خارطة الطريق الاستراتيجية',
        'TTL13': '<span class="l">شريحة </span>فريق القيادة', 'NAME': 'مكان<br>الاسم', 'ROLE': 'المنصب هنا',
        'PROF': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن ملفك التعريفي.',
        'TTL14': '<span class="l">شريحة </span>فريقنا',
        'QA': 'س&amp;ج', 'Q': 'هل لديكم أي أسئلة؟',
        'BODY15': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'TY': 'شكرًا لكم<br>تواصلوا معنا', 'EMAIL': 'البريد الإلكتروني', 'CONTACT': 'الاتصال', 'WEBSITE': 'الموقع الإلكتروني',
    },
}

JSON_BLOCKS = {'chart-data': {
    'ar': {'labels': ['ش1', 'ش2', 'ش3', 'ش4'], 'max': 6, 'step': 2,
           'series': [{'name': 'السلسلة 1', 'color': '#E3F5C9', 'values': [4.3, 2.5, 3.5, 4.5]},
                      {'name': 'السلسلة 2', 'color': '#C2E762', 'values': [2.4, 4.4, 1.8, 2.8]}]},
    'en': {'labels': ['M1', 'M2', 'M3', 'M4'], 'max': 6, 'step': 2,
           'series': [{'name': 'Series 1', 'color': '#E3F5C9', 'values': [4.3, 2.5, 3.5, 4.5]},
                      {'name': 'Series 2', 'color': '#C2E762', 'values': [2.4, 4.4, 1.8, 2.8]}]},
}}

EXTRA_SCRIPT = """  // رسم خطّي للشريحة 8 من كتلة chart-data، بمحور واحد، والفئة الأولى في جهة البداية
  (function drawChart() {
    var d = JSON.parse(document.getElementById('chart-data').textContent), svg = document.getElementById('fi-chart');
    if (!svg) return;
    var NS = 'http://www.w3.org/2000/svg', X0 = 807, X1 = 1253, Y0 = 362, Y1 = 142, n = d.labels.length;
    function mx(x) { return RTL ? 1280 - x : x; }
    function el(tag, a, txt) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); if (txt != null) e.textContent = txt; svg.appendChild(e); return e; }
    function yv(v) { return Y0 - v / d.max * (Y0 - Y1); }
    function xc(i) { return mx(X0 + (X1 - X0) * (i + 0.5) / n); }
    for (var v = 0; v <= d.max; v += d.step) {
      el('line', { x1: mx(X0), x2: mx(X1), y1: yv(v), y2: yv(v), stroke: '#C8C8C8', 'stroke-width': 1 });
      el('text', { x: mx(792), y: yv(v) + 5, 'text-anchor': RTL ? 'start' : 'end', 'font-size': 15, fill: '#333', direction: 'ltr' }, String(v));
    }
    d.labels.forEach(function (l, i) { el('text', { x: xc(i), y: 391, 'text-anchor': 'middle', 'font-size': 15, fill: '#333' }, l); });
    d.series.forEach(function (s) {
      el('polyline', { points: s.values.map(function (v, i) { return xc(i) + ',' + yv(v); }).join(' '), fill: 'none', stroke: s.color, 'stroke-width': 3 });
      s.values.forEach(function (v, i) { el('circle', { cx: xc(i), cy: yv(v), r: 6, fill: s.color }); });
    });
  })();
"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'finance', 'icon': '💳',
    'name': 'ملف شركة ابتكار التقنية المالية', 'nameEn': 'Fintech Innovation Company Profile',
    'description': 'ست عشرة شريحة بالأخضر والليموني: ملخص تنفيذي وفرصة وعرض قيمة وتقنية ونموذج عمل وزخم وفريق وتواصل',
    'descriptionEn': '16 green-and-lime slides: summary, opportunity, value, tech, business model, traction, team, contact',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'الفرصة', 'titleEn': 'The Opportunity'},
        {'title': 'عرض القيمة', 'titleEn': 'Value Proposition', 'needsData': True},
        {'title': 'التقنية المملوكة والبنية', 'titleEn': 'Proprietary Technology & Architecture'},
        {'title': 'نموذج العمل', 'titleEn': 'Business Model'},
        {'title': 'الزخم في السوق', 'titleEn': 'Market Traction', 'needsData': True},
        {'title': 'الامتثال والأمن والتنظيم', 'titleEn': 'Compliance, Security & Regulation'},
        {'title': 'واجهة المنتج', 'titleEn': 'Product Interface'},
        {'title': 'تجربة المستخدم', 'titleEn': 'User Experience'},
        {'title': 'خارطة الطريق الاستراتيجية', 'titleEn': 'Strategic Roadmap'},
        {'title': 'فريق القيادة', 'titleEn': 'The Leadership Team'},
        {'title': 'فريقنا', 'titleEn': 'Our Team'},
        {'title': 'الأسئلة والأجوبة', 'titleEn': 'Q&A'},
        {'title': 'الشكر والتواصل', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأشكال والألوان، وغيّر النصوص والأرقام فقط؛ أرقام الرسم الخطّي في الشريحة 8 تُعدَّل في كتلة chart-data.',
}
