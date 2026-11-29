# -*- coding: utf-8 -*-
# نموذج «متجر ديكور»: ثلاث عشرة شريحة بهوية ترابية (أخضر زيتوني داكن + ذهبي بني + بيج فاتح) وصور داخلية فوتوغرافية
# وأغصان أوراق خطية زخرفية وأيقونات أثاث خطية مرسومة SVG.
import random

KEY = 'sl-decor-store'
TITLE = {'ar': 'متجر الديكور', 'en': 'Decor Store'}
COMMENT = 'نموذج «متجر الديكور»: غلاف، عن العلامة، المجموعات، منتجات مميزة بأرقام، أنماط التصميم، أفكار الغرف، فئات المنتجات، تجربة العملاء، مواقع المتاجر على خريطة، لماذا تختارنا، أحدث الصيحات، التواصل، وأيقونات الديكور. شريط سفلي ذهبي مع مربع داكن في جهة النهاية.'
VARS = ('--ink: #313729; --accent: #9E7942; --gold: #9E7942; --dark: #313729; --bg: #FFFFFF; --soft: #F6F5F3; '
        '--beige: #F2EEEB; --sand: #DFD4CE; --chip: #EBEEE7; --gray: #707070; --text: #2B2B2B; --rule: #ECE9E5; --leaf: #EDE3D6;')

FONTS = {
    'ar': '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">',
    'en': '<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700;800&display=swap" rel="stylesheet">',
}
FONT_STACK = {'ar': "'IBM Plex Sans Arabic', 'Segoe UI', Tahoma, sans-serif", 'en': "'Hanken Grotesk', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/sl-decor-store/assets/'


def P(top, start, width=None, height=None):
    """موضع مطلق بإحداثيات الأصل (خصائص منطقية تنعكس في العربية)."""
    s = 'top:%spx;inset-inline-start:%spx' % (top, start)
    if width is not None: s += ';width:%spx' % width
    if height is not None: s += ';height:%spx' % height
    return ' style="%s"' % s


def img(name, alt, top, start, w, h, cls='ph'):
    return '<img class="%s" src="%s%s.jpg" alt="§%s§"%s>' % (cls, A, name, alt, P(top, start, w, h))


def box(cls, top, start, w, h):
    return '<div class="%s" aria-hidden="true"%s></div>' % (cls, P(top, start, w, h))


# ----- الأيقونات الخطية (24×24، حدود بلون currentColor) -----
ICON_D = {
    'chair': 'M8 3h8a1 1 0 0 1 1 1v5H7V4a1 1 0 0 1 1-1z M6 9h12v3H6z M7 12v9 M17 12v9 M7 17h10',
    'stool': 'M3 5h18v2.5H3z M5 7.5l13 13 M19 7.5l-13 13',
    'cabinet': 'M4 3h16v17H4z M12 3v17 M4 9h16 M10.5 6v1 M13.5 6v1 M10.5 12v1 M13.5 12v1 M5 20v1.5 M19 20v1.5',
    'highchair': 'M8 13V7a4 4 0 0 1 8 0v6 M6 13h12v2.5H6z M7 15.5V21 M17 15.5V21 M11 7.5h.01 M13 7.5h.01 M11 10h.01 M13 10h.01',
    'chandelier': 'M9 3h6 M12 3v9 M12 12c0 3-3 4-5 2.5S5 11 3 12 M12 12c0 3 3 4 5 2.5s2-3.5 4-2.5 M12 12v2.5a2 2 0 0 1-3 1.7',
    'director': 'M7 3h10v6H7z M7 6h10 M5 11h14v3H5z M7.5 14 17 21.5 M16.5 14 7 21.5',
    'dresser': 'M3 4h18 M4 4v16h16V4 M4 12h16 M10 8h4 M10 16h4 M5 20v1.5 M19 20v1.5',
    'vanity': 'M12 3c1.8 0 3 1.6 3 3.5S13.8 10 12 10 9 8.4 9 6.5 10.2 3 12 3z M11 6.5l2-2 M12 10v3 M4 13h16v3H4z M5 16v5 M19 16v5',
    'lamp': 'M8.5 3h7l2.5 8H6z M12 11v7 M8 21h8a1.5 1.5 0 0 0-1.5-3h-5A1.5 1.5 0 0 0 8 21z',
    'desk': 'M3 4h18v3H3z M4 7v14 M7.5 7v14 M14 7v14h6V7 M14 12h6 M14 16.5h6 M16.5 9.5h1 M16.5 14h1',
    'bed': 'M5 13V8a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v5 M3 13h18v5H3z M9 13v-2.5h6V13 M4 18v2 M20 18v2',
    'wardrobe2': 'M3 3h18v18H3z M12 3v18 M6 6h3v6H6z M15 6h3v6h-3z M6 15h3v2.5H6z M15 15h3v2.5h-3z',
    'wardrobe': 'M6 3h12v17H6z M12 3v17 M10.5 11v1 M13.5 11v1 M7 20v1.5 M17 20v1.5',
    'fridge': 'M7 3h10v18H7z M7 9h10 M9.5 5v2 M9.5 11v3 M8 21v1 M16 21v1',
    'armchair': 'M6 12V7a3 3 0 0 1 3-3h6a3 3 0 0 1 3 3v5 M4 11a2 2 0 0 1 2 2v3h12v-3a2 2 0 0 1 4 0v6H2v-6a2 2 0 0 1 2-2z M10 7.5h.01 M14 7.5h.01 M10 10.5h.01 M14 10.5h.01',
    'sofa': 'M6 11V8h12v3 M3 11h3v3h12v-3h3v7H3z M5 18v1.5 M19 18v1.5',
    'console': 'M3 5h18v3H3z M4 8v12 M20 8v12 M8.5 6.5h1 M14.5 6.5h1',
    'loveseat': 'M4 12V8a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2 2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v4 M3 12h18v5H3z M4 17v1.5 M20 17v1.5 M7 9h.01 M9 9h.01 M15 9h.01 M17 9h.01',
    'sideboard': 'M3 8h18v8H3z M3 12h18 M12 8v8 M8 10h1 M15 10h1 M8 14h1 M15 14h1 M4 16v1.5 M20 16v1.5',
    'tvstand': 'M7 3h10v7H7z M12 10v3 M5 13h14v7H5z M5 16.5h14 M12 13v7 M6 20v1.5 M18 20v1.5',
    'sofa2': 'M5 10V8a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v2 M3 10h2v3h14v-3h2v6H3z M4 16v1.5 M20 16v1.5 M10 9h.01 M12 9h.01 M14 9h.01',
    'floorlamp': 'M8 21h5 M10.5 21V7a3.5 3.5 0 0 1 7 0 M15 7h5l1 3h-7z',
    'officechair': 'M8 3h8v9H8z M5 9v3h14V9 M6 12h12v2H6z M12 14v4 M8 21l4-3 4 3 M12 18v3',
    'armchair2': 'M6 10V6a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v4 M3 9h3l1 8h10l1-8h3l-2 9H5z M6 18l-1 3 M18 18l1 3',
    'rocking': 'M7 3l3.5 9H18v3h-7.5 M9.5 15H16 M10 15l-2 4.5 M16 15l1 4.5 M4.5 18c4 3.5 11 3.5 15.5 1.5',
    'chair2': 'M8 3h8v6H8z M7 11h10v2H7z M8 9v12 M16 9v12 M8 17h8',
    'coffeetable': 'M3 7h18v3H3z M5 10v7 M19 10v7 M8 10v3h8v-3',
    'sofa3': 'M5 10V7a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v3 M3 10h18v7H3z M3 13h18 M4 17l-1 2 M20 17l1 2',
    'cabinet2': 'M3 7h18v10H3z M12 7v10 M10.5 11v2 M13.5 11v2 M4 17v1.5 M20 17v1.5',
    'tvdesk': 'M6 3h12v8H6z M9.5 6.5l2-2 M3 13h18v4H3z M6 15h1 M11.5 15h1 M17 15h1',
    'nightstand': 'M6 13h12v8H6z M6 16h12 M11 18.5h2 M9 13V9h6v4 M12 9V4 M12 7.5 9 4.5 M12 7.5l3-3',
    'bathtub': 'M3 12h18v2a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5z M5 12V6a2 2 0 0 1 4 0 M8 7l3-3 2 2z M6 19l-1 2 M18 19l1 2',
    'wardrobe3': 'M5 3h14v18H5z M12 3v18 M5 17h14 M10.5 10v1 M13.5 10v1 M6 21v1 M18 21v1',
    'table': 'M3 8h18v3H3z M5 11l-1 6 M19 11l1 6 M8 9.5h1 M15 9.5h1',
    'door': 'M6 3h12v18H6z M9 6h2.5v6H9z M12.5 6H15v6h-2.5z M9 15v1',
    'drawers': 'M3 4h18 M4 4v16h16V4 M4 9.5h16 M4 15h16 M11 7h2 M11 12.5h2 M11 17.5h2 M5 20v1.5 M19 20v1.5',
    'kitchen': 'M13 4h7v17h-7z M13 10h7 M15 6v2 M15 12v2 M3 12h10v9H3z M3 15h10 M5.5 10h1 M8.5 10h1',
    'makeup': 'M9 10V6a3 3 0 0 1 6 0v4 M4 10h16v6H4z M12 10v6 M7 13h1 M16 13h1 M5 16v2 M19 16v2 M11 7l2-2',
    'sofa4': 'M5 10V8a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v2 M3 10a2 2 0 0 1 2 2v2h14v-2a2 2 0 0 1 4 0v5H1v-5a2 2 0 0 1 2-2z M10 8h.01 M14 8h.01 M12 10h.01',
    'buffet': 'M3 6h18 M4 6v12h16V6 M4 12h10 M14 6v12 M8 9h1 M8 15h1 M16.5 12h1 M5 18v1.5 M19 18v1.5',
    # أيقونات الخدمات
    'cart': 'M3 5h2l2 10h11l2-7H7 M9 19.5h.01 M17 19.5h.01 M9 6l3-3 3.5 3.5',
    'briefcase': 'M4 8h16v11H4z M9 8V5h6v3 M4 13h16 M12 12v2',
    'online': 'M14 5V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h5a2 2 0 0 0 2-2v-2 M10 8h10v6H10z M13 11h4 M9 18h1',
    'design': 'M4 9a3 3 0 0 1 6 0v11 M4 9v11h16v-8h-6 M14 14V4l2-2 2 2v10z',
    'clock': 'M9 6.2a7.5 7.5 0 1 1 0 11.6 M14 8.5v4l3 2 M2 10h5 M3 13h4 M4 16h3 M11 3.5l-1.5 1.5 M19 3.5l1.5 1.5',
    'headset': 'M8 3h8a5 5 0 0 1 5 5v8a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5V8a5 5 0 0 1 5-5z M8 15v-3a4 4 0 0 1 8 0v3 M8 13.5v3 M16 13.5v3 M16 16.5a2 2 0 0 1-2 2h-1',
    'diamond': 'M6.5 4h11l3.5 5-9 11L3 9z M3 9h18 M9.5 4 12 9l2.5-5 M8 9l4 11 4-11',
    'tools': 'M14 3l7 7-4 4-7-7z M10.5 7.5 4.5 13.5a3 3 0 0 0 4.2 4.2l6-6 M6 14.5l2.5 2.5 M15 6l1.5 1.5',
    'support': 'M6 21v-4.5A7 7 0 1 1 15 7 M10.5 13a2 2 0 1 1 2.5-2 M13 11v4 M17 10a4 4 0 0 1 0 5 M19.5 8a7 7 0 0 1 0 9',
    'pin': 'M12 21s-7-6-7-11a7 7 0 0 1 14 0c0 5-7 11-7 11z M12 7.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5z M7 22h10',
    'mail': 'M3 5h18v14H3z M3 6l9 7 9-7',
}


def ic(name, cls='ico'):
    return ('<svg class="%s" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>' % (cls, ICON_D[name]))


# ----- غصن الأوراق الزخرفي: رمز واحد يُعاد استخدامه بتدوير مختلف لكل شريحة -----
def _leaf(bx, by, tx, ty, w, dashed=False):
    dx, dy = tx - bx, ty - by
    n = (dx * dx + dy * dy) ** .5
    nx, ny = -dy / n * w, dx / n * w
    p = lambda f, s: '%.1f,%.1f' % (bx + dx * f + nx * s, by + dy * f + ny * s)
    d = 'M%d,%d C%s %s %d,%d C%s %s %d,%d' % (bx, by, p(.25, 1), p(.62, 1), tx, ty, p(.62, -1), p(.25, -1), bx, by)
    rib = '<path d="M%s L%s"%s/>' % (p(.12, 0), p(.72, 0), ' stroke-dasharray="14 7"' if dashed else '')
    return '<path d="%s"/>%s' % (d, rib)


LEAF_SYMBOL = ('<symbol id="leaf-branch" viewBox="0 0 200 300"><g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
               '<path d="M146,300 C148,230 151,170 152,130 M150,236 L96,162 M150,160 L136,140 M151,158 L168,136 M118,192 L86,186 M148,258 L160,250"/>'
               + _leaf(152, 130, 157, 8, 17)
               + _leaf(96, 162, 8, 76, 21, True)
               + _leaf(112, 183, 92, 80, 11)
               + _leaf(86, 186, 6, 172, 12)
               + _leaf(142, 236, 44, 214, 15)
               + _leaf(152, 196, 192, 112, 12)
               + _leaf(160, 250, 200, 212, 9)
               + '</g></symbol>')

GLOBAL_DEFS = '<defs>' + LEAF_SYMBOL + '</defs>'


def leaf(cls):
    return '<svg class="leaf %s" viewBox="0 0 200 300" aria-hidden="true"><use href="#leaf-branch"/></svg>' % cls


# رمز QR توضيحي محايد (نمط عشوائي ثابت بثلاث علامات زوايا؛ غير قابل للمسح، يُستبدل برمز الموقع)
def qr_svg():
    n = 25
    rnd = random.Random(7)
    g = [[rnd.random() < .5 for _ in range(n)] for _ in range(n)]
    def finder(r0, c0):
        for r in range(-1, 8):
            for c in range(-1, 8):
                rr, cc = r0 + r, c0 + c
                if 0 <= rr < n and 0 <= cc < n:
                    g[rr][cc] = (0 <= r <= 6 and 0 <= c <= 6) and (r in (0, 6) or c in (0, 6) or (2 <= r <= 4 and 2 <= c <= 4))
    finder(0, 0); finder(0, n - 7); finder(n - 7, 0)
    d = ''.join('M%d %dh1v1h-1z' % (c, r) for r in range(n) for c in range(n) if g[r][c])
    return '<svg class="qr" viewBox="0 0 25 25" shape-rendering="crispEdges" aria-hidden="true"><path fill="#000" d="%s"/></svg>' % d


MAP_PIN = ('<svg class="mpin" viewBox="0 0 24 34" aria-hidden="true"><path fill="#2F3428" d="M12 1C5.9 1 1 5.8 1 11.8 1 19.6 12 33 12 33s11-13.4 11-21.2C23 5.8 18.1 1 12 1z"/>'
           '<circle cx="12" cy="11.5" r="3.2" fill="#E8E2D2"/></svg>')

STORE_PIN = ('<svg class="spin" viewBox="0 0 70 96" aria-hidden="true">'
             '<path d="M35 2C17 2 3 16 3 33c0 14 9 24 20 31l12 30 12-30c11-7 20-17 20-31C67 16 53 2 35 2z" fill="#EEEAE4" stroke="#5B5348" stroke-width="2"/>'
             '<circle cx="35" cy="33" r="24" fill="#F7F4EF" stroke="#CFC6BA" stroke-width="1.2"/>'
             '<g fill="none" stroke="#3A342C" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
             '<path d="M20 35v-5a3 3 0 0 1 3-3h13a3 3 0 0 1 3 3v5 M17 34a2 2 0 0 1 3 1v3h19v-3a2 2 0 0 1 3-1v8H17z M19 42v2 M40 42v2"/>'
             '<path d="M47 44V24 M44 24h7l-1-4h-5z M44 44h6"/></g></svg>')

STYLE = """  .frame { background: var(--bg); }
  .ph { position: absolute; display: block; object-fit: cover; margin: 0; }
  .bx { position: absolute; }
  .bx.soft { background: var(--soft); } .bx.dk { background: var(--dark); } .bx.beige { background: var(--beige); } .bx.sand { background: var(--sand); } .bx.wh { background: #FFFFFF; }
  .bx.gold { background: var(--gold); } .bx.vr { background: var(--rule); width: 1px; } .bx.hr { background: var(--rule); height: 1px; }
  /* الشريط السفلي: ذهبي ثم مربع في جهة النهاية */
  .fbar { position: absolute; top: 686px; inset-inline-start: 0; width: 1090px; height: 34px; background: var(--gold); }
  .fend { position: absolute; top: 686px; inset-inline-start: 1090px; width: 190px; height: 34px; background: var(--dark); }
  .fend.beige { background: var(--beige); }
  /* العناوين */
  .ttl { position: absolute; top: 66px; inset-inline-start: 98px; margin: 0; font-size: 56px; font-weight: 700; line-height: 64px; letter-spacing: -1.7px; color: var(--ink); white-space: nowrap; }
  .ttl.w { color: #F3F1EA; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-size: 52px; line-height: 64px; }
  .ul { position: absolute; top: 139px; inset-inline-start: 88px; width: 64px; height: 3px; background: var(--gold); }
  .h { position: absolute; margin: 0; font-size: 22.5px; font-weight: 700; line-height: 29px; color: var(--gold); letter-spacing: -0.1px; }
  .t { position: absolute; margin: 0; font-size: 19.5px; font-weight: 400; line-height: 25.5px; color: var(--gray); }
  html[lang="ar"] .t { font-size: 18px; line-height: 26px; }
  html[lang="ar"] .h { font-size: 21px; letter-spacing: 0; }
  .ico { position: absolute; width: 38px; height: 38px; color: var(--gold); }
  .chip { position: absolute; width: 70px; height: 70px; border-radius: 50%; background: var(--chip); display: grid; place-items: center; color: var(--gold); }
  .chip svg { width: 38px; height: 38px; }
  /* أغصان الأوراق: التدوير بالمتغيّر --r والانعكاس في العربية */
  .leaf { position: absolute; color: var(--leaf); transform: rotate(var(--r, 0deg)); overflow: visible; }
  html[dir="rtl"] .leaf { transform: scaleX(-1) rotate(var(--r, 0deg)); }
  /* 1) الغلاف */
  .s1 .logo { position: absolute; top: 51px; inset-inline-start: 106px; width: 56px; height: 60px; }
  .s1 .lgt { position: absolute; top: 59px; inset-inline-start: 187px; margin: 0; font-size: 17px; line-height: 23px; letter-spacing: 3.1px; color: var(--text); }
  html[lang="ar"] .s1 .lgt { letter-spacing: 0; font-size: 18px; }
  .s1 .big { position: absolute; inset-inline-start: 102px; margin: 0; font-size: 132px; font-weight: 800; line-height: 1; letter-spacing: -2px; }
  .s1 .b1 { top: 195px; color: var(--ink); } .s1 .b2 { top: 299px; color: var(--gold); font-size: 146px; letter-spacing: -2.4px; }
  html[lang="ar"] .s1 .big { font-size: 124px; letter-spacing: 0; line-height: 1.05; font-weight: 700; }
  html[lang="ar"] .s1 .b1 { top: 172px; } html[lang="ar"] .s1 .b2 { top: 300px; }
  .s1 .sub { position: absolute; top: 503px; inset-inline-start: 105px; margin: 0; font-size: 25px; line-height: 30px; letter-spacing: 4.6px; color: var(--text); white-space: nowrap; }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; font-size: 28px; font-weight: 500; }
  .s1 .tag { position: absolute; top: 592px; inset-inline-start: 105px; margin: 0; font-size: 23px; line-height: 28px; color: #7B7B7B; }
  .s1 .cover { border-start-start-radius: 82px; }
  .s1 .l1 { top: 398px; inset-inline-start: 572px; width: 200px; height: 300px; }
  /* 2) عن العلامة */
  .s2 .fd { position: absolute; margin: 0; top: 249px; inset-inline-start: 98px; font-size: 22.5px; font-weight: 700; line-height: 29px; color: var(--gold); }
  .s2 .yr { position: absolute; margin: 0; top: 296px; inset-inline-start: 96px; font-size: 76px; font-weight: 800; line-height: 90px; letter-spacing: -2px; color: var(--gold); }
  .s2 .os { position: absolute; margin: 0; top: 416px; inset-inline-start: 98px; font-size: 22.5px; font-weight: 700; line-height: 29px; color: var(--text); }
  .s2 .l2 { top: 470px; inset-inline-start: -40px; width: 200px; height: 300px; --r: 18deg; }
  /* 3) المجموعات */
  .s3 .l3 { top: -95px; inset-inline-start: 1060px; width: 200px; height: 300px; --r: 200deg; color: #EFE6DD; }
  /* 4) منتجات مميزة */
  .s4 .ttl { line-height: 62px; white-space: normal; width: 400px; }
  .s4 .stat { position: absolute; margin: 0; font-size: 48px; font-weight: 800; line-height: 56px; color: #FFFFFF; letter-spacing: -1px; }
  .s4 .st { position: absolute; margin: 0; font-size: 19.5px; line-height: 25px; color: #B4B8AC; }
  .s4 .sic { position: absolute; width: 34px; height: 34px; color: #A3AD97; }
  .s4 .quote { position: absolute; margin: 0; top: 503px; inset-inline-start: 98px; width: 430px; font-size: 35px; font-weight: 400; line-height: 46px; letter-spacing: -1.1px; color: var(--gold); }
  html[lang="ar"] .s4 .quote { letter-spacing: 0; font-size: 33px; line-height: 50px; }
  /* 5) أنماط التصميم */
  .s5 .l5 { top: -78px; inset-inline-start: 1080px; width: 200px; height: 300px; --r: 118deg; color: #EFE7DA; }
  .frame.s5 { background: var(--dark); }
  .s5 .card { position: absolute; background: #F3EEEB; }
  .s5 .bt { color: #C6C9BF; }
  /* 6) أفكار الغرف */
  .s6 .card { position: absolute; background: #F2EEEB; }
  .s6 .rl { position: absolute; margin: 0; font-size: 25px; font-weight: 700; line-height: 32px; color: var(--gold); }
  .s6 .l6 { top: -90px; inset-inline-start: 1060px; width: 200px; height: 300px; --r: 200deg; color: #EFE6DD; }
  /* 7) فئات المنتجات */
  .s7 .dt { color: #DADDD4; }
  .s7 .l7 { top: -110px; inset-inline-start: 1085px; width: 200px; height: 300px; --r: 210deg; color: #EFE3D3; }
  /* 8) تجربة العملاء */
  .s8 .ttl { top: 85px; } .s8 .ul { top: 157px; }
  /* 9) مواقع المتاجر */
  .s9 .frame, .frame.s9 { background: var(--beige); }
  .s9 .ttl { top: 85px; }
  .s9 .num { position: absolute; margin: 0; font-size: 46px; font-weight: 800; line-height: 54px; color: var(--gold); letter-spacing: -1px; }
  .s9 .sh { position: absolute; margin: 0; font-size: 22.5px; font-weight: 700; line-height: 29px; color: var(--text); }
  .s9 .map { position: absolute; top: 140px; inset-inline-start: 485px; width: 755px; height: 435px; }
  /* الخريطة لا تنعكس جغرافيًا؛ في العربية تُزاح يسارًا حتى لا تغطيها الصناديق */
  html[dir="rtl"] .s9 .map { inset-inline-start: 570px; }
  .mapin { position: absolute; inset: 0; direction: ltr; }
  .mapin > img { position: absolute; inset: 0; width: 100%; height: 100%; }
  .s9 .pin { position: absolute; width: 0; height: 0; }
  .s9 .mpin { position: absolute; top: -34px; left: -12px; width: 24px; height: 34px; }
  .s9 .pin span { position: absolute; top: 4px; left: -90px; width: 180px; text-align: center; font-size: 20px; font-weight: 700; line-height: 26px; color: #2E2E2A; white-space: nowrap; }
  .s9 .fnote { position: absolute; margin: 0; top: 651px; inset-inline-start: 0; width: 1280px; text-align: center; font-size: 19.5px; line-height: 26px; color: #5F5852; }
  html[lang="ar"] .s9 .fnote { font-size: 18px; }
  /* 10) لماذا تختارنا */
  .s10 .ttl { line-height: 62px; white-space: normal; width: 400px; color: #F3F1EA; }
  .s10 .ul { top: 210px; }
  .s10 .l10 { top: -105px; inset-inline-start: 405px; width: 200px; height: 300px; --r: 38deg; color: #EEE6D8; }
  /* 11) أحدث الصيحات */
  .s11 .no { position: absolute; margin: 0; font-size: 48px; font-weight: 800; line-height: 56px; color: var(--ink); letter-spacing: -1px; }
  .s11 .l11 { top: -40px; inset-inline-start: 1120px; width: 200px; height: 300px; --r: 235deg; color: #EFE6DD; }
  /* 12) التواصل */
  .s12 .cl { position: absolute; margin: 0; font-size: 19.5px; line-height: 25px; color: var(--gray); }
  .s12 .qr { position: absolute; top: 476px; inset-inline-start: 99px; width: 172px; height: 172px; }
  .s12 .qt { position: absolute; margin: 0; font-size: 19.5px; line-height: 25.5px; color: #4A5260; }
  .s12 .smap { position: absolute; top: 37px; inset-inline-start: 657px; width: 588px; height: 536px; }
  .s12 .spin { position: absolute; top: 192px; left: 261px; width: 68px; height: 94px; }
  .s12 .slbl { position: absolute; top: 290px; left: 195px; width: 200px; text-align: center; font-size: 15px; font-weight: 500; line-height: 20px; color: #1E1E1E; }
  /* 13) أيقونات الديكور */
  .s13 .gi { position: absolute; width: 40px; height: 40px; color: var(--gold); }"""

# ----- الشرائح -----
LOGO = ('<svg class="logo" viewBox="0 0 56 60" aria-hidden="true"><path fill="#9E7942" fill-rule="evenodd" d="M14 3C26 0 42 2 50 6c5 3 5 9 5 23 0 14 0 22-4 25-8 5-26 6-38 4C5 56 2 52 1 40 0 28 0 15 3 9c2-4 6-5 11-6z '
        'M18 13c8-2 18-1 24 2 3 2 3 7 3 15s0 13-3 15c-6 3-17 4-25 2-4-1-6-4-6-12s0-14 2-17c1-3 3-4 5-5z"/>'
        '<path d="M0 34 14 30 M41 30 56 26" stroke="#FFFFFF" stroke-width="3"/></svg>')


def s1():
    return ('\n    ' + leaf('l1') + LOGO
            + '<p class="lgt">§LOGO1§<br>§LOGO2§</p>'
            + '<h1 class="big b1">§DECOR§</h1><h1 class="big b2">§STORE§</h1>'
            + box('bx gold', 472, 107, 64, 3)
            + '<p class="sub">§SUB§</p><p class="tag">§TAG§</p>'
            + img('cover', 'ALT_COVER', 0, 766, 514, 686, 'ph cover')
            + '<div class="fbar"></div><div class="fend"></div>\n  ')


def s2():
    items = ''
    for i, (ico, y) in enumerate([('chandelier', 69), ('dresser', 224), ('armchair', 378), ('nightstand', 533)], 1):
        items += ('<div class="chip"%s>%s</div>' % (P(y, 694), ic(ico, 'i'))
                  + '<h2 class="h"%s>§B%dH§</h2>' % (P(y + 2, 802, 420), i)
                  + '<p class="t"%s>§B%dT§</p>' % (P(y + 43, 802, 348), i))
    return ('\n    ' + box('bx soft', 0, 622, 658, 686) + leaf('l2')
            + '<h1 class="ttl">§S2T§</h1><div class="ul"></div>'
            + '<p class="fd">§FOUND§</p><p class="yr">2003</p><p class="os">§STORY§</p>'
            + '<p class="t"%s>§STORYT§</p>' % P(455, 98, 405)
            + items
            + box('bx hr', 197, 684, 525, None) + box('bx hr', 351, 684, 525, None) + box('bx hr', 506, 684, 525, None)
            + '<div class="fbar"></div><div class="fend"></div>\n  ')


def s3():
    out = '\n    ' + box('bx soft', 0, 0, 1280, 328) + leaf('l3') + '<h1 class="ttl">§S3T§</h1><div class="ul"></div>'
    out += '<p class="t"%s>§S3D§</p>' % P(84, 698, 480)
    for i, (name, x) in enumerate([('furniture', 54), ('accessories', 358), ('lighting', 662), ('seasonal', 966)], 1):
        out += img(name, 'ALT3_%d' % i, 202, x, 262, 246)
        out += '<h2 class="h"%s>§C%dH§</h2>' % (P(482, x + 9, 260), i)
        out += '<p class="t"%s>§C%dT§</p>' % (P(521, x + 9, 235), i)
    return out + '<div class="fbar"></div><div class="fend"></div>\n  '


def s4():
    out = ('\n    ' + box('bx soft', 0, 0, 573, 255) + '<h1 class="ttl">§S4T§</h1>' + box('ul', 203, 88, 64, 3)
           + box('bx dk', 255, 0, 573, 204) + img('dining', 'ALT_DINING', 0, 574, 706, 458))
    for i, (ico, x, val) in enumerate([('bed', 98, '§N1§'), ('sideboard', 257, '§N2§'), ('lamp', 418, '§N3§')], 1):
        out += ic(ico, 'sic').replace('class="sic"', 'class="sic"' + P(290, x))
        out += '<p class="stat"%s>%s</p>' % (P(342, x - 1), val)
        out += '<p class="st"%s>§NT§</p>' % P(400, x)
    out += '<p class="quote">§QUOTE§</p>'
    out += ic('rocking', 'ico').replace('class="ico"', 'class="ico"' + P(509, 711))
    out += '<p class="t"%s>§S4D§</p>' % P(578, 714, 438)
    return out + '<div class="fbar"></div><div class="fend"></div>\n  '


def s5():
    out = '\n    ' + leaf('l5') + '<h1 class="ttl w">§S5T§</h1>' + box('ul', 153, 88, 64, 3)
    cards = [(40, 275, 294, 'scandinavian', 330, 58, 238, 151), (349, 274, 294, 'modern', 330, 366, 238, 151),
             (657, 274, 428, 'minimalist', 392, 674, 238, 226), (965, 275, 428, 'bohemian', 393, 982, 239, 226)]
    for i, (x, w, h, name, py, px, pw, ph) in enumerate(cards, 1):
        out += '<div class="card"%s></div>' % P(210, x, w, h)
        out += '<h2 class="h"%s>§D%dH§</h2>' % (P(242, x + 27, 240), i)
        out += '<p class="t"%s>§D%dT§</p>' % (P(282, x + 27, 228), i)
        out += img(name, 'ALT5_%d' % i, py, px, pw, ph)
    out += '<p class="t bt"%s>§S5B§</p>' % P(545, 50, 560)
    return out + '<div class="fbar"></div><div class="fend beige"></div>\n  '


def s6():
    out = ('\n    ' + box('bx soft', 0, 0, 1280, 208) + leaf('l6') + '<h1 class="ttl">§S6T§</h1><div class="ul"></div>'
           + '<p class="t"%s>§S3D§</p>' % P(84, 698, 480) + box('bx dk', 208, 0, 1280, 478))
    for i, (x, name, px) in enumerate([(69, 'outdoor', 88), (456, 'office', 473), (843, 'bedroom', 858)], 1):
        out += '<div class="card"%s></div>' % P(233, x, 358, 428)
        out += img(name, 'ALT6_%d' % i, 249, px, 324, 329)
        out += '<h2 class="rl"%s>§R%d§</h2>' % (P(606, x + 26, 320), i)
    return out + '<div class="fend beige"></div>\n  '


def s7():
    out = ('\n    ' + img('shelves', 'ALT_SHELVES', 0, 0, 438, 531) + box('bx dk', 531, 0, 439, 155)
           + '<p class="t dt"%s>§S7B§</p>' % P(584, 73, 345)
           + box('bx soft', 0, 438, 842, 188) + leaf('l7')
           + '<h1 class="ttl"%s>§S7T§</h1>' % P(66, 505) + box('ul', 139, 494, 64, 3))
    cells = [('rocking', 503, 250), ('chandelier', 757, 250), ('makeup', 1010, 250),
             ('tvdesk', 503, 484), ('kitchen', 757, 484), ('officechair', 1010, 484)]
    for i, (ico, x, y) in enumerate(cells, 1):
        out += ic(ico).replace('class="ico"', 'class="ico"' + P(y, x - 2))
        out += '<h2 class="h"%s>§E%dH§</h2>' % (P(y + 68, x, 220), i)
        out += '<p class="t"%s>§E%dT§</p>' % (P(y + 107, x, 220), i)
    out += box('bx vr', 237, 732, None, 403) + box('bx vr', 237, 985, None, 403) + box('bx hr', 449, 495, 747, None)
    return out + '<div class="fbar"></div><div class="fend"></div>\n  '


def s8():
    out = '\n    ' + box('bx dk', 0, 0, 1280, 202) + '<h1 class="ttl w">§S8T§</h1><div class="ul"></div>'
    cells = [('cart', 94, 278), ('online', 94, 412), ('clock', 94, 546),
             ('briefcase', 698, 278), ('design', 698, 412), ('headset', 698, 546)]
    for i, (ico, x, y) in enumerate(cells, 1):
        out += '<div class="chip"%s>%s</div>' % (P(y, x), ic(ico, 'i'))
        out += '<h2 class="h"%s>§F%dH§</h2>' % (P(y + 4, x + 108, 420), i)
        out += '<p class="t"%s>§FT§</p>' % P(y + 43, x + 108, 430)
    out += box('bx hr', 382, 94, 1136, None) + box('bx hr', 516, 80, 1136, None) + box('bx vr', 260, 648, None, 382)
    return out + '<div class="fbar"></div><div class="fend"></div>\n  '


def s9():
    pins = [(230, 189, 'NY'), (375, 143, 'LON'), (462, 240, 'DXB'), (583, 275, 'SIN'), (284, 346, 'SAO'), (622, 370, 'SYD')]
    m = '<div class="map"><div class="mapin"><img src="%sworld-map.jpg" alt="§ALT_MAP§">' % A
    for x, y, k in pins:
        m += '<div class="pin" style="left:%dpx;top:%dpx">%s<span>§%s§</span></div>' % (x, y, MAP_PIN, k)
    m += '</div></div>'
    out = ('\n    <h1 class="ttl">§S9T§</h1>' + m
           + box('bx wh', 192, 0, 326, 203) + box('bx wh', 404, 0, 626, 203) + box('bx vr', 425, 326, None, 157))
    for num, x, y, k in [('75+', 98, 224, 1), ('120+', 98, 443, 2), ('24/7', 359, 443, 3)]:
        out += '<p class="num"%s><bdi dir="ltr">%s</bdi></p>' % (P(y, x - 1), num)
        out += '<h2 class="sh"%s>§G%dH§</h2>' % (P(y + 67, x, 260), k)
        out += '<p class="t"%s>§GT§</p>' % P(y + 107, x, 250)
    out += box('bx sand', 607, 0, 1280, 113) + '<p class="fnote">§S9F§</p>'
    return out + '\n  '


def s10():
    out = ('\n    ' + box('bx dk', 0, 0, 549, 309) + leaf('l10') + '<h1 class="ttl">§S10T§</h1><div class="ul"></div>'
           + img('interior', 'ALT_INTERIOR', 0, 551, 729, 345))
    for i, (ico, x) in enumerate([('diamond', 98), ('door', 400), ('tools', 703), ('support', 1006)], 1):
        out += ic(ico).replace('class="ico"', 'class="ico"' + P(404, x - 4))
        out += '<h2 class="h"%s>§W%dH§</h2>' % (P(474, x, 220), i)
        out += '<p class="t"%s>§WT§</p>' % P(542, x, 220)
    out += box('bx vr', 382, 351, None, 218) + box('bx vr', 382, 653, None, 218) + box('bx vr', 382, 956, None, 218)
    return out + '<div class="fbar"></div><div class="fend"></div>\n  '


def s11():
    out = ('\n    ' + box('bx soft', 0, 0, 1280, 227) + leaf('l11') + '<h1 class="ttl">§S11T§</h1><div class="ul"></div>'
           + '<p class="t"%s>§S3D§</p>' % P(84, 689, 480) + img('trends', 'ALT_TRENDS', 197, 0, 523, 489))
    for i, y in enumerate([270, 412, 555], 1):
        out += '<p class="no"%s><bdi dir="ltr">0%d.</bdi></p>' % (P(y, 583), i)
        out += '<h2 class="h"%s>§K%dH§</h2>' % (P(y + 4, 693, 520), i)
        out += '<p class="t"%s>§KT§</p>' % P(y + 43, 693, 530)
    return out + '<div class="fbar"></div><div class="fend"></div>\n  '


def s12():
    out = ('\n    ' + box('bx soft', 0, 622, 658, 686) + '<h1 class="ttl">§S12T§</h1><div class="ul"></div>'
           + ic('pin').replace('class="ico"', 'class="ico"' + P(333, 97))
           + '<p class="cl"%s>§VISIT§</p>' % P(341, 157)
           + '<h2 class="h"%s>§ADDR§</h2>' % P(380, 98, 210)
           + box('bx vr', 342, 316, None, 61)
           + ic('mail').replace('class="ico"', 'class="ico"' + P(334, 368))
           + '<p class="cl"%s>§EMAIL§</p>' % P(341, 429)
           + '<h2 class="h"%s>§ADDM§</h2>' % P(380, 369, 230)
           + box('bx hr', 444, 72, 480, None)
           + qr_svg()
           + '<p class="qt"%s>§SCAN§</p>' % P(546, 325, 220)
           + '<p class="qt"%s>§WEB§</p>' % P(622, 325, 230)
           + '<div class="smap"><div class="mapin"><img src="%sstreet-map.jpg" alt="§ALT_SMAP§">%s<span class="slbl">§PINL§</span></div></div>' % (A, STORE_PIN)
           + ic('diamond').replace('class="ico"', 'class="ico"' + P(601, 663))
           + '<p class="t"%s>§S12D§</p>' % P(601, 729, 500))
    return out + '<div class="fbar"></div><div class="fend"></div>\n  '


GRID = ['chair', 'stool', 'cabinet', 'highchair', 'chandelier', 'director', 'dresser', 'vanity', 'lamp', 'desk',
        'bed', 'wardrobe2', 'wardrobe', 'fridge', 'armchair', 'sofa', 'console', 'loveseat', 'sideboard', 'tvstand',
        'sofa2', 'floorlamp', 'officechair', 'armchair2', 'rocking', 'chair2', 'coffeetable', 'sofa3', 'cabinet2', 'tvdesk',
        'nightstand', 'bathtub', 'wardrobe3', 'table', 'door', 'drawers', 'kitchen', 'makeup', 'sofa4', 'buffet']


def s13():
    out = '\n    <h1 class="ttl">§S13T§</h1><div class="ul"></div>'
    xs = [117, 233, 349, 464, 580, 697, 813, 929, 1045, 1162]
    ys = [245, 355, 465, 575]
    for k, name in enumerate(GRID):
        out += ic(name, 'gi').replace('class="gi"', 'class="gi"' + P(ys[k // 10] - 20, xs[k % 10] - 20))
    return out + '<div class="fbar"></div><div class="fend"></div>\n  '


SLIDES = [s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8(), s9(), s10(), s11(), s12(), s13()]

# ----- النصوص -----
EN = {
    'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE', 'DECOR': 'DECOR', 'STORE': 'STORE', 'SUB': 'PRESENTATION TEMPLATE',
    'TAG': 'Timeless Design For Inspired Living', 'ALT_COVER': 'Living room with an armchair, console and plants',
    'S2T': 'About the Brand', 'FOUND': 'Founded in', 'STORY': 'Our Story',
    'STORYT': 'This is a sample text. Insert your desired text here. This is a sample text. This is a sample text. Insert your desired text here.',
    'B1H': 'Premium Quality', 'B2H': 'Sustainable Living', 'B3H': 'Thoughtful Design', 'B4H': 'Customer Satisfaction',
    'S3T': 'Our Collections', 'S3D': 'This is a sample text. Insert your desired text here.<br>Insert your desired text here. This is a sample text.',
    'C1H': 'Furniture', 'C2H': 'Decor Accessories', 'C3H': 'Lighting', 'C4H': 'Seasonal Collections',
    'ALT3_1': 'Beige sofa with an olive cushion', 'ALT3_2': 'Ceramic vase with green branches', 'ALT3_3': 'Pendant lamp', 'ALT3_4': 'Carved ceramic vase',
    'S4T': 'Featured<br>Products', 'N1': '78K', 'N2': '27+', 'N3': '1yr', 'NT': 'Add text',
    'QUOTE': 'Minimalist comfort with premium fabric upholstery for everyday living.', 'ALT_DINING': 'Wooden dining table with woven chairs',
    'S4D': 'This is a sample text. Insert your desired text here. Insert your desired text here. This is a text.',
    'S5T': 'Interior Design Styles', 'D1H': 'Scandinavian', 'D2H': 'Modern', 'D3H': 'Minimalist', 'D4H': 'Bohemian',
    'D1T': 'This is a sample text.', 'D2T': 'This is a sample text.',
    'D3T': 'This is a sample text. Insert your desired text here. Add text here.', 'D4T': 'This is a sample text. Insert your desired text here. Add text here.',
    'ALT5_1': 'Scandinavian living room', 'ALT5_2': 'Modern dining room', 'ALT5_3': 'Minimalist living room', 'ALT5_4': 'Bohemian interior',
    'S5B': 'This is a sample text. Insert your desired text here.<br>Add text here. This is a sample text. This is a sample text.<br>Insert your desired text here. Insert your desired text here.',
    'S6T': 'Room Inspirations', 'R1': 'Outdoor Living', 'R2': 'Home Office', 'R3': 'Bedroom',
    'ALT6_1': 'Outdoor lounge with rattan furniture', 'ALT6_2': 'Home office desk', 'ALT6_3': 'Neutral bedroom',
    'S7T': 'Product Categories', 'ALT_SHELVES': 'Shelves with decor and framed art',
    'S7B': 'This is a sample text. Insert your desired text. Insert your desired text.',
    'E1H': 'Furniture', 'E2H': 'Lighting', 'E3H': 'Makeup Table', 'E4H': 'Living Room', 'E5H': 'Kitchen Set', 'E6H': 'Home Office',
    'S8T': 'Customer Experience', 'FT': 'This is a sample text. Insert your text here.',
    'F1H': 'In-Store Shopping', 'F2H': 'Online Store', 'F3H': 'Fast Delivery', 'F4H': 'Professional Installation', 'F5H': 'Design Consultation', 'F6H': 'After-Sales Support',
    'S9T': 'Store Locations', 'G1H': 'Retail Partners', 'G2H': 'Cities Served', 'G3H': 'Online Shopping', 'GT': 'This is a sample text.',
    'NY': 'New York', 'LON': 'London', 'DXB': 'Dubai', 'SIN': 'Singapore', 'SAO': 'Sao Paulo', 'SYD': 'Sydney', 'ALT_MAP': 'World map',
    'S9F': 'This is a sample text. Insert your desired text here. This is a sample text. This is a sample text. Insert your desired text.',
    'S10T': 'Why<br>Choose Us', 'ALT_INTERIOR': 'Modern office interior', 'WT': 'Add your text here.<br>This is a sample text.',
    'W1H': 'Premium<br>Quality', 'W2H': 'Curated<br>Collections', 'W3H': 'Expert<br>Craftsmanship', 'W4H': 'Dedicated<br>Support',
    'S11T': 'Latest Trends', 'ALT_TRENDS': 'Round wooden table with a vase and lamp',
    'K1H': 'Seasonal Collections', 'K2H': 'Trending Color Palettes', 'K3H': 'Material Trends',
    'KT': 'This is a sample text. Insert your text here. Add text here.<br>Insert your text here. Add text here. This is a sample text.',
    'S12T': 'Contact', 'VISIT': 'Visit Us', 'EMAIL': 'Email', 'ADDR': 'Add address', 'ADDM': 'Add email',
    'SCAN': 'Scan the QR Code to<br>visit our website', 'WEB': 'yourwebsite.com', 'ALT_SMAP': 'Street map', 'PINL': 'Decor Store',
    'S12D': 'Visit our online showroom and explore our complete collection of furniture, decor, and seasonal arrivals.',
    'S13T': 'Decor Icons',
}
# النص المكرر في عناصر الصفحات 2 و3 و7
for i in range(1, 5):
    EN['B%dT' % i] = 'This is a sample text. Insert your desired text here. Insert your text here'
    EN['C%dT' % i] = 'This is a sample text. Insert your desired text here. Insert your text here'
for i in range(1, 7):
    EN['E%dT' % i] = 'Add your text here.<br>This is a sample text.'

AR = {
    'LOGO1': 'شعار شركتك', 'LOGO2': 'هنا', 'DECOR': 'متجر', 'STORE': 'الديكور', 'SUB': 'قالب عرض تقديمي',
    'TAG': 'تصميم خالد لحياة ملهمة', 'ALT_COVER': 'غرفة معيشة بكرسي وطاولة جانبية ونباتات',
    'S2T': 'عن العلامة التجارية', 'FOUND': 'تأسست عام', 'STORY': 'قصتنا',
    'STORYT': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي. أضف النص المطلوب هنا.',
    'B1H': 'جودة فائقة', 'B2H': 'حياة مستدامة', 'B3H': 'تصميم مدروس', 'B4H': 'رضا العملاء',
    'S3T': 'مجموعاتنا', 'S3D': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص المطلوب هنا. هذا نص توضيحي.',
    'C1H': 'الأثاث', 'C2H': 'إكسسوارات الديكور', 'C3H': 'الإضاءة', 'C4H': 'المجموعات الموسمية',
    'ALT3_1': 'أريكة بيج بوسادة زيتونية', 'ALT3_2': 'مزهرية خزفية بأغصان خضراء', 'ALT3_3': 'مصباح معلّق', 'ALT3_4': 'مزهرية خزفية منقوشة',
    'S4T': 'منتجات<br>مميزة', 'N1': '<bdi dir="ltr">78K</bdi>', 'N2': '<bdi dir="ltr">27+</bdi>', 'N3': '<bdi dir="ltr">1</bdi> سنة', 'NT': 'أضف نصًا',
    'QUOTE': 'راحة بسيطة مع تنجيد قماشي فاخر للحياة اليومية.', 'ALT_DINING': 'طاولة طعام خشبية بكراسٍ منسوجة',
    'S4D': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص المطلوب هنا. هذا نص.',
    'S5T': 'أنماط التصميم الداخلي', 'D1H': 'إسكندنافي', 'D2H': 'عصري', 'D3H': 'بسيط', 'D4H': 'بوهيمي',
    'D1T': 'هذا نص توضيحي.', 'D2T': 'هذا نص توضيحي.',
    'D3T': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.', 'D4T': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.',
    'ALT5_1': 'غرفة معيشة بطراز إسكندنافي', 'ALT5_2': 'غرفة طعام عصرية', 'ALT5_3': 'غرفة معيشة بسيطة', 'ALT5_4': 'ركن داخلي بطراز بوهيمي',
    'S5B': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص المطلوب هنا.',
    'S6T': 'أفكار للغرف', 'R1': 'المعيشة الخارجية', 'R2': 'المكتب المنزلي', 'R3': 'غرفة النوم',
    'ALT6_1': 'جلسة خارجية بأثاث من الخيزران', 'ALT6_2': 'مكتب منزلي', 'ALT6_3': 'غرفة نوم بألوان هادئة',
    'S7T': 'فئات المنتجات', 'ALT_SHELVES': 'رفوف عليها قطع ديكور ولوحات مؤطرة',
    'S7B': 'هذا نص توضيحي. أضف النص المطلوب. أضف النص المطلوب.',
    'E1H': 'الأثاث', 'E2H': 'الإضاءة', 'E3H': 'طاولة الزينة', 'E4H': 'غرفة المعيشة', 'E5H': 'طقم المطبخ', 'E6H': 'المكتب المنزلي',
    'S8T': 'تجربة العملاء', 'FT': 'هذا نص توضيحي. أضف نصك هنا.',
    'F1H': 'التسوق داخل المتجر', 'F2H': 'المتجر الإلكتروني', 'F3H': 'توصيل سريع', 'F4H': 'تركيب احترافي', 'F5H': 'استشارات التصميم', 'F6H': 'دعم ما بعد البيع',
    'S9T': 'مواقع المتاجر', 'G1H': 'شركاء البيع بالتجزئة', 'G2H': 'المدن التي نخدمها', 'G3H': 'التسوق الإلكتروني', 'GT': 'هذا نص توضيحي.',
    'NY': 'نيويورك', 'LON': 'لندن', 'DXB': 'دبي', 'SIN': 'سنغافورة', 'SAO': 'ساو باولو', 'SYD': 'سيدني', 'ALT_MAP': 'خريطة العالم',
    'S9F': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي. أضف النص المطلوب.',
    'S10T': 'لماذا<br>تختارنا', 'ALT_INTERIOR': 'تصميم داخلي لمكتب عصري', 'WT': 'أضف نصك هنا.<br>هذا نص توضيحي.',
    'W1H': 'جودة<br>فائقة', 'W2H': 'مجموعات<br>منتقاة', 'W3H': 'حرفية<br>متقنة', 'W4H': 'دعم<br>مخصص',
    'S11T': 'أحدث الصيحات', 'ALT_TRENDS': 'طاولة خشبية مستديرة عليها مزهرية ومصباح',
    'K1H': 'المجموعات الموسمية', 'K2H': 'لوحات الألوان الرائجة', 'K3H': 'صيحات الخامات',
    'KT': 'هذا نص توضيحي. أضف نصك هنا. أضف نصًا هنا. أضف نصك هنا. أضف نصًا هنا. هذا نص توضيحي.',
    'S12T': 'تواصل معنا', 'VISIT': 'زورونا', 'EMAIL': 'البريد الإلكتروني', 'ADDR': 'أضف العنوان', 'ADDM': 'أضف البريد الإلكتروني',
    'SCAN': 'امسح رمز الاستجابة السريعة لزيارة موقعنا', 'WEB': 'عنوان موقعك الإلكتروني', 'ALT_SMAP': 'خريطة الشوارع', 'PINL': 'متجر الديكور',
    'S12D': 'زر صالة العرض الإلكترونية واستكشف مجموعتنا الكاملة من الأثاث والديكور والمنتجات الموسمية الجديدة.',
    'S13T': 'أيقونات الديكور',
}
for i in range(1, 5):
    AR['B%dT' % i] = 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا'
    AR['C%dT' % i] = 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا'
for i in range(1, 7):
    AR['E%dT' % i] = 'أضف نصك هنا.<br>هذا نص توضيحي.'

STR = {'ar': AR, 'en': EN}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'marketing', 'icon': '🛋️',
    'name': 'متجر الديكور', 'nameEn': 'Decor Store',
    'description': 'ثلاث عشرة شريحة لمتجر ديكور: العلامة والمجموعات والمنتجات والأنماط والفئات والخدمات والفروع والتواصل',
    'descriptionEn': '13 decor store slides: brand, collections, products, styles, categories, services, locations and contact',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'عن العلامة التجارية', 'titleEn': 'About the Brand', 'needsData': True},
        {'title': 'مجموعاتنا', 'titleEn': 'Our Collections'},
        {'title': 'منتجات مميزة', 'titleEn': 'Featured Products', 'needsData': True},
        {'title': 'أنماط التصميم الداخلي', 'titleEn': 'Interior Design Styles'},
        {'title': 'أفكار للغرف', 'titleEn': 'Room Inspirations'},
        {'title': 'فئات المنتجات', 'titleEn': 'Product Categories'},
        {'title': 'تجربة العملاء', 'titleEn': 'Customer Experience'},
        {'title': 'مواقع المتاجر', 'titleEn': 'Store Locations', 'needsData': True},
        {'title': 'لماذا تختارنا', 'titleEn': 'Why Choose Us'},
        {'title': 'أحدث الصيحات', 'titleEn': 'Latest Trends'},
        {'title': 'تواصل معنا', 'titleEn': 'Contact'},
        {'title': 'أيقونات الديكور', 'titleEn': 'Decor Icons'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور والأيقونات وغيّر النصوص والأرقام فقط (سنة التأسيس، أرقام المنتجات والفروع، أسماء المدن على الخريطة)؛ رمز QR نمط توضيحي يُستبدل برمز موقع العميل.',
}
