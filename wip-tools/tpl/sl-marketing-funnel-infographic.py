# -*- coding: utf-8 -*-
# نموذج «رسم قمع التسويق»: ست شرائح بالتخطيط نفسه — قمع زجاجي بخمس مراحل ملوّنة في المنتصف، وأشرطة أفقية متدرّجة،
# وثلاث أيقونات لكل مرحلة في جهة البداية، ورقم وعنوان ونص في جهة النهاية. الشريحة الأولى ملوّنة كلها،
# وكل شريحة بعدها تُبرز مرحلة واحدة بلونها وتُبقي الباقي رماديًا (الصنف off).
import math

KEY = 'sl-marketing-funnel-infographic'
TITLE = {'ar': 'رسم قمع التسويق', 'en': 'Marketing Funnel Graphic'}
COMMENT = 'نموذج «رسم قمع التسويق»: قمع زجاجي خماسي المراحل (SVG) فوق أشرطة متدرّجة، أيقونات خطية في جهة البداية، ورقم دائري وعنوان ونص وسهم في جهة النهاية. الصنف off يحوّل المرحلة إلى الرمادي.'
VARS = '--ink: #000000; --ink-2: #3A3A3A; --accent: #2E8ED8; --bg: #FFFFFF;'

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

# ألوان المراحل: (لون الخط والعنوان، لون الشريط RGB، تعبئة الجسم، تعبئة الحافة العليا، الظل الجانبي)
STAGES = [
    ('#30B19B', '176 241 233', '#55CFC4', '#B8ECE5', '#2FB3A0'),
    ('#2E8ED8', '196 225 248', '#8CC4F4', '#D2E8FC', '#4E9DE6'),
    ('#8A32B4', '228 208 240', '#C398E0', '#EBDDF5', '#A266CC'),
    ('#EA8D26', '251 228 206', '#F7C68B', '#FCE6CC', '#F0A957'),
    ('#CC3440', '242 200 202', '#E79599', '#F6D7D9', '#D9646C'),
]
# صفوف الأشرطة: أعلى كل شريط (الارتفاع 87)
BAND_TOP = [181, 282, 383, 485, 586]
# العناصر اليمنى (بالإنجليزية): بداية السهم، طرفه، ارتفاعه، مركز الدائرة، بداية العنوان، أعلى حروف العنوان، عرض النص
RIGHT = [
    (845, 916, 230, 941, 211, 970, 199, 190),
    (805, 875, 330, 904, 311, 932, 300, 190),
    (762, 834, 432, 864, 413, 891, 401, 190),
    (722, 795, 529, 827, 514, 855, 502, 190),
    (690, 760, 628, 788, 615, 816, 604, 222),
]

STYLE_PARTS = ["""  .ttl { position: absolute; top: 40px; inset-inline-start: 66px; margin: 0; font-size: 42px; font-weight: 400; line-height: 1.2; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .ttl { font-size: 40px; font-weight: 500; top: 36px; }
  /* متغيّرات كل مرحلة؛ off تحوّلها إلى الرمادي */
  .row { --tx: var(--ink-2); --ic: #222; }
  .row.off { --c: #7C7C7C !important; --b: 229 229 229 !important; --tx: #8A8A8A; --ic: #9A9A9A; }
  .band { position: absolute; inset-inline-start: 115px; width: 1055px; height: 87px;
          background: linear-gradient(var(--gd, 90deg), rgb(var(--b) / 0) 0%, rgb(var(--b)) 31%, rgb(var(--b) / .92) 72%, rgb(var(--b) / 0) 100%); }
  html[dir="rtl"] .band { --gd: -90deg; }
  .ar { position: absolute; height: 2px; background: var(--c); }
  .ar::after { content: ""; position: absolute; inset-inline-end: 0; top: -5px; border-block: 6px solid transparent; border-inline-start: 11px solid var(--c); }
  .num { position: absolute; width: 30px; height: 30px; border-radius: 50%; background: var(--c); color: #fff; font-size: 14px; font-weight: 700; display: grid; place-items: center; line-height: 1; }
  .tx { position: absolute; }
  .tx h2 { margin: 0; font-size: 20.5px; font-weight: 700; line-height: 1.2; color: var(--c); white-space: nowrap; }
  .tx p { margin: 5px 0 0; font-size: 14px; line-height: 15.5px; color: var(--tx); }
  html[lang="ar"] .tx h2 { font-size: 21px; font-weight: 800; }
  html[lang="ar"] .tx p { font-size: 14.5px; line-height: 18px; margin-top: 1px; }
  .ico { position: absolute; width: 60px; height: 60px; color: var(--ic); }
  .ico svg { width: 60px; height: 60px; overflow: visible; }
  html[dir="rtl"] .ico.flip svg { transform: scaleX(-1); }
  .lbl { position: absolute; color: var(--ic); font-weight: 700; text-align: center; line-height: 1.08; }
  .lbl.rate { font-size: 20px; width: 70px; } .lbl.buy { font-size: 20px; width: 90px; }
  html[lang="ar"] .lbl.buy { font-size: 19px; line-height: 1.2; }
  .stars { position: absolute; width: 56px; height: 18px; color: var(--ic); }
  /* القمع: طبقة الشكل (تنعكس في العربية) وطبقة الرموز (لا تنعكس) */
  .fun { position: absolute; top: 120px; inset-inline-start: 421px; width: 460px; height: 580px; overflow: visible; }
  html[dir="rtl"] .fun.shape { transform: scaleX(-1); }
  .seg { filter: drop-shadow(0 0 2px #fff) drop-shadow(0 0 4px #fff) drop-shadow(0 0 4px #fff); }
  .seg .body { fill: var(--f); opacity: .82; }
  .seg .shade { fill: var(--sh); opacity: .55; }
  .seg .rim { fill: var(--rm); fill-opacity: .55; stroke: var(--c); stroke-width: 2.4; }
  .seg .ln { fill: none; stroke: var(--c); stroke-width: 2.5; stroke-linejoin: round; }
  .seg .bot { fill: none; stroke: var(--c); stroke-width: 2; }
  .seg .pl { stroke: rgb(255 255 255 / .75); stroke-width: 3; fill: none; }
  .seg .pl.c { stroke: var(--c); stroke-width: 2.5; }
  .seg .cy { stroke: #5DE6EF; stroke-width: 4; fill: none; filter: drop-shadow(0 0 3px #7FF3F7); }
  .seg .front { fill: var(--sh); opacity: .45; }
  .seg.off { --c: #BEBEBE; --f: #E4E4E4; --rm: #F4F4F4; --sh: #D2D2D2; }
  .seg.off .body { opacity: .6; } .seg.off .pl { stroke: rgb(255 255 255 / .9); }
  .dots .d { fill: url(#mfDot); } .dots.off .d { fill: url(#mfDotG); }
  .gl { fill: #1E1E1E; stroke: #1E1E1E; } .gl.off { fill: #7D7D7D; stroke: #7D7D7D; }
  .gl .s { fill: none; stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; } .gl .f { stroke: none; }"""]

for i, (c, b, f, rm, sh) in enumerate(STAGES):
    n = i + 1
    STYLE_PARTS.append('  .c%d { --c: %s; --b: %s; --f: %s; --rm: %s; --sh: %s; }' % (n, c, b, f, rm, sh))
    STYLE_PARTS.append('  .band.c%d { top: %dpx; }' % (n, BAND_TOP[i]))
    a0, tip, ay, ccx, ccy, hx, hy, pw = RIGHT[i]
    STYLE_PARTS.append('  .ar.c%d { top: %dpx; inset-inline-start: %dpx; width: %dpx; }' % (n, ay - 1, a0, tip - a0))
    STYLE_PARTS.append('  .num.c%d { top: %dpx; inset-inline-start: %dpx; }' % (n, ccy - 15, ccx - 15))
    STYLE_PARTS.append('  .tx.c%d { top: %dpx; inset-inline-start: %dpx; } .tx.c%d p { width: %dpx; }' % (n, hy - 4, hx, n, pw))
    STYLE_PARTS.append('  html[lang="ar"] .tx.c%d { top: %dpx; }' % (n, hy - 7))
STYLE = '\n'.join(STYLE_PARTS)

# ----- أيقونات خطية (viewBox 0 0 48 48، خط بلون currentColor) -----
def star(cx, cy, ro, ri):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        r = ro if k % 2 == 0 else ri
        pts.append('%.1f,%.1f' % (cx + r * math.cos(a), cy + r * math.sin(a)))
    return '<polygon points="%s"/>' % ' '.join(pts)


def gear(cx, cy, ro, ri, teeth):
    pts = []
    for k in range(teeth * 4):
        a = 2 * math.pi * k / (teeth * 4)
        r = ro if k % 4 in (1, 2) else ri
        pts.append('%.1f,%.1f' % (cx + r * math.cos(a), cy + r * math.sin(a)))
    return '<polygon points="%s"/>' % ' '.join(pts)


def seal(cx, cy, ro, ri, n):
    pts = []
    for k in range(n * 2):
        a = math.pi * k / n
        r = ro if k % 2 == 0 else ri
        pts.append('%.1f,%.1f' % (cx + r * math.cos(a), cy + r * math.sin(a)))
    return '<polygon points="%s" stroke-linejoin="round"/>' % ' '.join(pts)


def node_net(nodes, center_r=5.5, node_r=3.6):
    # شبكة: دائرة مركزية بشخص، وعقد حولها موصولة بخطوط
    out = []
    for (x, y) in nodes:
        dx, dy = x - 24, y - 24
        d = math.hypot(dx, dy)
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (24 + dx / d * center_r, 24 + dy / d * center_r, x - dx / d * node_r, y - dy / d * node_r))
        out.append('<circle cx="%.1f" cy="%.1f" r="%.1f"/>' % (x, y, node_r))
    out.append('<circle cx="24" cy="24" r="%.1f"/>' % center_r)
    out.append('<circle cx="24" cy="22.6" r="1.6"/><path d="M20.6 27.4c.6-1.9 2-2.8 3.4-2.8s2.8.9 3.4 2.8"/>')
    return ''.join(out)


def svg48(inner, sw=1.15):
    return ('<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="%.1f" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (sw, inner))


ICONS = {
    'mega': svg48('<path d="M9 22.5 30 13v20L9 26.5z"/><path d="M9 22.5v4"/><path d="M6.5 22.8v3.4l2.5.3v-4z"/><path d="M13.5 28l1.6 5.6h4.4l-1.4-4.4"/><path d="M33 14.5l3.6-3.2M34.2 20.5h4.6M33 26.5l3.6 2.6"/>'),
    'bulb': svg48('<path d="M18.6 31.5c0-3-4.6-5.4-4.6-10.6a10 10 0 0 1 20 0c0 5.2-4.6 7.6-4.6 10.6z"/><path d="M18.8 34.5h10.4M19.8 37.5h8.4M22 40.5h4"/><path d="M24 4.5v3.6M11.4 9.6l2.5 2.5M36.6 9.6l-2.5 2.5M6.5 21h3.6M38 21h3.6M10.8 31.5l2.4-2M37.2 31.5l-2.4-2"/>'),
    'net1': svg48(node_net([(24, 9.5), (37, 17), (37, 32), (24, 39.5), (11, 32), (11, 17)], 5.5, 3.4)
                  + '<path d="M9.4 17h3.2M11 15.4v3.2"/><path d="M22.6 9.1l1.4 1.4 1.4-1.4"/><path d="M35.6 32.4l1.4 1.2 1.4-1.2"/>'),
    'magnet': svg48('<g transform="rotate(-45 24 24)"><path d="M9.5 36V22a14.5 14.5 0 0 1 29 0v14h-8V22a6.5 6.5 0 0 0-13 0v14z"/><path d="M9.5 30h8M30.5 30h8"/></g>'),
    'search': svg48('<circle cx="20" cy="20" r="11.5"/><path d="M28.4 29.6l8.6 8.6a2.3 2.3 0 0 0 3.2-3.2l-8.6-8.6"/>'),
    'gears': svg48(gear(30, 15, 9.6, 7.6, 9) + '<circle cx="30" cy="15" r="3.4"/>' + gear(17, 32, 9.6, 7.6, 9) + '<circle cx="17" cy="32" r="3.4"/>', 1.05),
    'scale': svg48('<path d="M24 7v31M14 38.5h20M17 41h14"/><circle cx="24" cy="9" r="1.6"/><path d="M10 13.5 24 11l14 2.5"/><path d="M10 13.5 5 25.5M10 13.5l5 12M38 13.5l-5 12M38 13.5l5 12"/><path d="M4 25.5h12a6 3.6 0 0 1-12 0zM32 25.5h12a6 3.6 0 0 1-12 0z"/>'),
    'chart': svg48('<path d="M7 6v35h35"/><rect x="11" y="29" width="6" height="9"/><rect x="21" y="22" width="6" height="16"/><rect x="31" y="11" width="6" height="27"/><path d="M10 25 24 12"/><path d="M18.5 11.5H24.5V17.5"/>'),
    'cart': svg48('<path d="M3 9h5l2 4"/><path d="M10 13h32v17H13z"/><path d="M10 13l3 17-1.5 4.5h28"/><path d="M18.5 13v17M24.5 13v17M30.5 13v17M36.5 13v17M11.5 18.5h30.5M12.5 24.2h29.5"/><circle cx="16" cy="38.5" r="2.4"/><circle cx="36" cy="38.5" r="2.4"/>'),
    'badge': svg48(seal(24, 24, 20, 17.6, 22) + '<circle cx="24" cy="24" r="12.5"/><path d="M18.5 24.5l3.8 3.8 7.4-7.4"/>', 1.05),
    'gift': svg48('<rect x="9" y="17" width="30" height="6.5"/><rect x="11" y="23.5" width="26" height="18"/><path d="M21.5 17v24.5M26.5 17v24.5"/><path d="M24 17c-2-4.6-7.8-7-8.6-3.6-.6 2.6 4.2 3.6 8.6 3.6zM24 17c2-4.6 7.8-7 8.6-3.6.6 2.6-4.2 3.6-8.6 3.6z"/><path d="M11 30.5h26"/>'),
    'thumb': svg48('<rect x="6" y="21" width="7.5" height="17.5"/><path d="M13.5 22.5l6.3-8.8c.8-1.2 1.3-3 1.3-4.7V6.6c0-1.3 3.5-1.1 4.6 1.2 1.3 2.7.4 6.7-.9 9.6h9.4a3 3 0 0 1 .8 5.9 2.9 2.9 0 0 1-.2 5.4 2.9 2.9 0 0 1-.9 5.1 2.6 2.6 0 0 1-1.7 4.6H20.6c-2.8 0-5.1-.8-7.1-1.9"/><path d="M34.4 23.3h-3.2M34.6 28.7h-3.4M33.7 33.8h-3"/>'),
    'net2': svg48(node_net([(24, 8), (38, 16), (38, 32), (24, 40), (10, 32), (10, 16)], 5.8, 3.6)),
}
STARS = ('<svg class="stars" viewBox="0 0 56 18" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" aria-hidden="true">'
         + star(9, 9.5, 8.4, 3.8) + star(28, 9.5, 8.4, 3.8) + star(47, 9.5, 8.4, 3.8) + '</svg>')

# مواضع الأيقونات اليسرى (مراكزها بالإنجليزية)
LEFT = [
    [('mega', 190, 225, True), ('bulb', 275, 223, False), ('net1', 359, 225, False)],
    [('magnet', 238, 325, False), ('search', 322, 325, False), ('gears', 407, 322, False)],
    [('scale', 269, 424, False), ('RATE', 354, 0, False), ('chart', 437, 425, False)],
    [('cart', 314, 527, False), ('BUY', 399, 526, False), ('badge', 482, 527, False)],
    [('gift', 352, 632, False), ('thumb', 436, 630, False), ('net2', 521, 631, False)],
]


def left_icons(i):
    out = []
    for (name, cx, cy, flip) in LEFT[i]:
        if name == 'RATE':
            out.append(STARS.replace('class="stars"', 'class="stars" style="top:403px; inset-inline-start:%dpx"' % (cx - 28)))
            out.append('<span class="lbl rate" style="top:424px; inset-inline-start:%dpx">§RATE§</span>' % (cx - 35))
        elif name == 'BUY':
            out.append('<span class="lbl buy" style="top:503px; inset-inline-start:%dpx">§BUY§</span>' % (cx - 45))
        else:
            out.append('<div class="ico%s" style="top:%dpx; inset-inline-start:%dpx">%s</div>' % (' flip' if flip else '', cy - 30, cx - 30, ICONS[name]))
    return ''.join(out)


# ----- القمع -----
CX = 651
SEGS = [  # (cy أعلى، rx، ry، cy أسفل، rx، ry، نوع خطوط اللوح)
    (180, 214, 25, 265, 176, 22, 'w'),
    (286, 171, 23, 368, 134, 21, 'cy'),
    (387, 130, 21, 466, 95, 17, 'cy'),
    (483, 89, 17, 560, 60, 12, 'c'),
]

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="mfDot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2FC3B3"/><stop offset="1" stop-color="#1B62B3"/></linearGradient>'
               '<linearGradient id="mfDotG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DCDCDC"/><stop offset="1" stop-color="#A9A9A9"/></linearGradient>'
               '</defs>')


def seg_svg(i, off):
    cy1, rx1, ry1, cy2, rx2, ry2, kind = SEGS[i]
    c = 'seg c%d%s' % (i + 1, ' off' if off else '')
    body = ('M%d,%d L%d,%d A%d,%d 0 0 0 %d,%d L%d,%d A%d,%d 0 0 0 %d,%d Z'
            % (CX - rx1, cy1, CX - rx2, cy2, rx2, ry2, CX + rx2, cy2, CX + rx1, cy1, rx1, ry1, CX - rx1, cy1))
    k1, k2 = 0.80, 0.80
    shade = '%d,%d %d,%d %.1f,%.1f %.1f,%.1f' % (CX - rx1, cy1, CX - rx2, cy2, CX - k2 * rx2, cy2 + 0.6 * ry2, CX - k1 * rx1, cy1 + 0.6 * ry1)
    pl = ''
    for sgn in (-1, 1):
        pl += '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (
            {'w': 'pl', 'cy': 'cy', 'c': 'pl c'}[kind], CX + sgn * 0.54 * rx1, cy1 + 0.84 * ry1, CX + sgn * 0.54 * rx2, cy2 + 0.84 * ry2)
    return ('<g class="%s"><path class="body" d="%s"/><polygon class="shade" points="%s"/>%s'
            '<ellipse class="bot" cx="%d" cy="%d" rx="%d" ry="%d"/>'
            '<path class="ln" d="M%d,%d L%d,%d M%d,%d L%d,%d"/>'
            '<ellipse class="rim" cx="%d" cy="%d" rx="%d" ry="%d"/></g>'
            % (c, body, shade, pl, CX, cy2, rx2, ry2, CX - rx1, cy1, CX - rx2, cy2, CX + rx1, cy1, CX + rx2, cy2, CX, cy1, rx1, ry1))


def seg5_svg(off):
    c = 'seg c5%s' % (' off' if off else '')
    return ('<g class="%s"><path class="body" d="M600,584 L627,681 L678.6,664 L702,584 A51,9 0 0 0 600,584 Z"/>'
            '<polygon class="front" points="627,592 678.6,592.5 678.6,664 627,681"/>'
            '<path class="ln" d="M600,584 L627,681 L678.6,664 L702,584 M627,592 V681 M678.6,592.5 V664"/>'
            '<ellipse class="rim" cx="651" cy="584" rx="51" ry="9"/></g>' % c)


def person(x, y, s, cls='f'):
    # شخص مصمت: رأس دائري وجذع نصف بيضاوي، مركز الرأس (x, y) وs مقياس
    return ('<circle class="%s" cx="%.1f" cy="%.1f" r="%.1f"/><path class="%s" d="M%.1f,%.1f a%.1f,%.1f 0 0 1 %.1f,0 v%.1f h-%.1f z"/>'
            % (cls, x, y, 4.6 * s, cls, x - 9 * s, y + 15 * s, 9 * s, 8 * s, 18 * s, 1.5 * s, 18 * s))


def group(x, y):
    return person(x - 17, y - 9, 0.95) + person(x + 17, y - 9, 0.95) + person(x, y, 1.3)


def dots(on):
    d = ''.join('<circle class="d" cx="%.1f" cy="%.1f" r="%.1f"/>' % t for t in
                [(536.5, 148, 5.5), (575.5, 170.5, 10.5), (613, 191, 5.5), (670.5, 161.5, 5.5), (706.5, 144, 10.5), (739.5, 172, 10.5)])
    d += '<circle class="d" cx="561.5" cy="140.5" r="2.4"/><path class="d" d="M556,147.5 a5.5,4 0 0 1 11,0 v2.2 h-11 z"/>'
    d += '<circle class="d" cx="775.5" cy="148.7" r="4.6"/><path class="d" d="M766,160 a9.5,6.5 0 0 1 19,0 v4.2 h-19 z"/>'
    return '<g class="dots%s">%s</g>' % ('' if on else ' off', d)


def funnel_shape(on, all_on):
    off = lambda n: (not all_on) and n not in on
    return ('<svg class="fun shape" viewBox="421 120 460 580" aria-hidden="true">'
            + seg_svg(0, off(1)) + seg_svg(1, off(2)) + seg_svg(2, off(3)) + seg_svg(3, off(4)) + seg5_svg(off(5))
            + dots(all_on or 1 in on) + '</svg>')


def arrow_down(y1, y2, cls):
    return ('<g class="gl%s"><path class="s" d="M%d,%d V%d M%d,%d L%d,%d L%d,%d"/></g>'
            % (cls, CX, y1, y2, CX - 7.5, y2 - 8, CX, y2, CX + 7.5, y2 - 8))


def funnel_glyphs(on, all_on):
    g = lambda n: '' if (all_on or n in on) else ' off'
    # رمز المكبّر والترس للمرحلة الثانية
    search = ('<circle class="s" cx="628" cy="333" r="7.4"/><path class="s" d="M633.5,338.5 L641,346"/>')
    gearp = gear(669, 336.5, 10, 7.4, 8).replace('<polygon', '<polygon class="f"') + '<circle cx="669" cy="336.5" r="3" fill="#fff" stroke="none"/>'
    check = '<path class="s" d="M635,539 L645,549 L663,530" style="stroke-width:3.4"/>'
    arr = lambda k: '' if (all_on or k in on or (k == 4 and 5 in on)) else ' off'
    return ('<svg class="fun glyphs" viewBox="421 120 460 580" aria-hidden="true">'
            + '<g class="gl%s">%s</g>' % (g(1), group(651, 241))
            + '<g class="gl%s">%s%s%s</g>' % (g(2), search, gearp, person(651, 351, 1.15))
            + '<g class="gl%s">%s</g>' % (g(3), group(651, 444))
            + '<g class="gl%s">%s</g>' % (g(4), check)
            + '<g class="gl%s">%s</g>' % (g(5), person(651, 622, 1.15))
            + arrow_down(276, 299, arr(1)) + arrow_down(387, 411, arr(2)) + arrow_down(490, 512, arr(3)) + arrow_down(566, 590, arr(4))
            + '</svg>')


def row(i, off):
    n = i + 1
    cls = 'row c%d%s' % (n, ' off' if off else '')
    return ('<div class="%s">' % cls
            + '<div class="band %s"></div>' % cls
            + '<div class="ar %s"></div>' % cls
            + '<span class="num %s">%d</span>' % (cls, n)
            + '<div class="tx %s"><h2>§H%d§</h2><p>§P%d§</p></div>' % (cls, n, n)
            + left_icons(i) + '</div>')


def slide(on):
    all_on = on is None
    on = on or set()
    rows = ''.join(row(i, (not all_on) and (i + 1) not in on) for i in range(5))
    # الأشرطة أولًا (داخل الصفوف) ثم القمع فوقها
    return ('\n    <h1 class="ttl">§TTL§</h1>\n    ' + rows + '\n    '
            + funnel_shape(on, all_on) + '\n    ' + funnel_glyphs(on, all_on) + '\n  ')


SLIDES = [slide(None), slide({1}), slide({2}), slide({3}), slide({4}), slide({5})]

STR = {
    'ar': {'TTL': 'رسم قمع التسويق للعروض التقديمية',
           'H1': 'الوعي', 'P1': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
           'H2': 'الاهتمام', 'P2': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
           'H3': 'الدراسة والمقارنة', 'P3': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
           'H4': 'التحويل', 'P4': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
           'H5': 'الولاء والمناصرة', 'P5': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
           'RATE': '<bdi dir="ltr">4.5/5</bdi>', 'BUY': 'اشترِ<br>الآن'},
    'en': {'TTL': 'Marketing Funnel Graphic for PowerPoint',
           'H1': 'AWARENESS', 'P1': 'This is a sample text. Insert your desired text here.',
           'H2': 'INTEREST', 'P2': 'This is a sample text. Insert your desired text here.',
           'H3': 'CONSIDERATION', 'P3': 'This is a sample text. Insert your desired text here.',
           'H4': 'CONVERSION', 'P4': 'This is a sample text. Insert your desired text here.',
           'H5': 'LOYALTY &amp; ADVOCACY', 'P5': 'This is a sample text. Insert your desired text here.',
           'RATE': '4.5/5', 'BUY': 'BUY<br>NOW'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'marketing', 'icon': '📣',
    'name': 'رسم قمع التسويق', 'nameEn': 'Marketing Funnel Infographic',
    'description': 'ست شرائح لقمع تسويق بخمس مراحل: نظرة عامة ملوّنة ثم إبراز كل مرحلة على حدة',
    'descriptionEn': 'Six slides of a 5-stage marketing funnel: colored overview, then each stage highlighted',
    'sections': [
        {'title': 'القمع كاملًا', 'titleEn': 'Full Funnel'},
        {'title': 'مرحلة الوعي', 'titleEn': 'Awareness'},
        {'title': 'مرحلة الاهتمام', 'titleEn': 'Interest'},
        {'title': 'مرحلة الدراسة والمقارنة', 'titleEn': 'Consideration'},
        {'title': 'مرحلة التحويل', 'titleEn': 'Conversion'},
        {'title': 'مرحلة الولاء والمناصرة', 'titleEn': 'Loyalty & Advocacy'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ القمع رسم SVG بخمس مراحل، والصنف off يجعل المرحلة رمادية فتبقى المرحلة المُبرزة في كل شريحة بلونها.',
}
