# -*- coding: utf-8 -*-
# نموذج «رؤى قائمة على الأدلة»: 18 شريحة بلوحة ألوان فيروزية/زرقاء/كحلية/خضراء: غلاف بشبكة بطاقات، محتويات، فاصل قسم،
# ملخص تنفيذي، أسئلة البحث، المنهجية، مشهد الأدلة، نتائج رئيسية برسم خطي، تعمق برسم أعمدة مكدسة، مقارنة، اتجاهات،
# محرّكات، أدلة نوعية، قوة الأدلة، توصيات، خطوات تالية، أسئلة وأجوبة، وشكر وتواصل.
KEY = 'sl-evidence-based-insights'
TITLE = {'ar': 'رؤى قائمة على الأدلة', 'en': 'Evidence-Based Insights'}
COMMENT = ('نموذج «رؤى قائمة على الأدلة»: 18 شريحة. الشرائح الملوّنة (1، 3، 17، 18) خلفية متدرجة من الفيروزي إلى الأزرق مع شبكة خطوط '
           'وبطاقات بيضاء مرسومة SVG (تنعكس في العربية)، وشرائح المحتوى بيضاء بعنوان فيروزي غامق + كلمة خفيفة. الرسوم من كتل chart-data*.')
VARS = ('--ink: #111418; --ink-2: #222; --accent: #4AA0A3; --teal: #4AA0A3; --teal-d: #2F7B7E; --blue: #2451A4; --navy: #1C2F65; '
        '--green: #A2EE8B; --green-d: #4FCB34; --lteal: #B4DEDE; --sky: #98D8FB; --card-ic: #8CCACB; --gray: #F2F2F2; --bg: #FFFFFF; '
        '--te: to right; --tre: to top right; --bre: to bottom right; --dg: 135deg;')

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}


def pos(x, y, w=None, h=None, extra=''):
    s = 'top:%dpx;inset-inline-start:%dpx;' % (y, x)
    if w is not None: s += 'width:%dpx;' % w
    if h is not None: s += 'height:%dpx;' % h
    return 'style="%s%s"' % (s, extra)


# ---------- الأيقونات ----------
IC_FILL = 'fill="currentColor" aria-hidden="true"'
ICONS = {
    'target': '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="4"><circle cx="22" cy="26" r="18"/><circle cx="22" cy="26" r="10"/><circle cx="22" cy="26" r="3" fill="currentColor"/><path d="M22 26 40 8M34 6l1 7 7 1" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'pie': '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M22 6a20 20 0 1 0 20 20H22z" fill="currentColor"/><path d="M26 2v20h20A20 20 0 0 0 26 2z" fill="currentColor" opacity=".75"/><path d="M27 26h16a17 17 0 0 1-5 11z" fill="#fff"/></svg>',
    'people': '<svg viewBox="0 0 64 56" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3"><circle cx="32" cy="11" r="9"/><circle cx="32" cy="9" r="3" fill="currentColor"/><path d="M26 18a8 6 0 0 1 12 0" fill="currentColor"/><circle cx="12" cy="44" r="9"/><circle cx="12" cy="42" r="3" fill="currentColor"/><path d="M6 51a7 5 0 0 1 12 0" fill="currentColor"/><circle cx="52" cy="44" r="9"/><circle cx="52" cy="42" r="3" fill="currentColor"/><path d="M46 51a7 5 0 0 1 12 0" fill="currentColor"/><path d="M27 20l-9 15M37 20l9 15M23 44h18" stroke-dasharray="4 3"/></svg>',
    'inbox': '<svg viewBox="0 0 56 48" aria-hidden="true"><path d="M4 22h14l4 7h12l4-7h14v20a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3z" fill="currentColor"/><path d="M8 20l5-10h8M48 20l-5-10h-8" stroke="currentColor" stroke-width="3" fill="none"/><circle cx="34" cy="12" r="10" fill="currentColor"/><path d="M29 12l4 4 6-7" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'search': '<svg viewBox="0 0 56 48" aria-hidden="true"><circle cx="10" cy="16" r="5" fill="currentColor"/><path d="M2 32a8 7 0 0 1 16 0z" fill="currentColor"/><circle cx="44" cy="16" r="5" fill="currentColor"/><path d="M36 32a8 7 0 0 1 16 0z" fill="currentColor"/><circle cx="27" cy="20" r="11" fill="#fff" stroke="currentColor" stroke-width="3.5"/><circle cx="27" cy="17" r="4" fill="currentColor"/><path d="M20 27a7 5 0 0 1 14 0" fill="currentColor"/><path d="M35 28l9 9" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>',
    'org': '<svg viewBox="0 0 64 56" aria-hidden="true"><circle cx="32" cy="11" r="10" fill="currentColor"/><circle cx="32" cy="8" r="3.5" fill="#fff"/><path d="M26 17a6 5 0 0 1 12 0" fill="#fff"/><circle cx="12" cy="44" r="10" fill="currentColor"/><circle cx="12" cy="41" r="3.5" fill="#fff"/><path d="M6 50a6 5 0 0 1 12 0" fill="#fff"/><circle cx="52" cy="44" r="10" fill="currentColor"/><circle cx="52" cy="41" r="3.5" fill="#fff"/><path d="M46 50a6 5 0 0 1 12 0" fill="#fff"/><path d="M27 21l-9 14M37 21l9 14M24 44h16" stroke="currentColor" stroke-width="3" stroke-dasharray="3 3"/></svg>',
    'area': '<svg viewBox="0 0 76 68" aria-hidden="true"><path d="M6 66V10l26 46 12-8 15-10 15 28z" fill="currentColor"/><circle cx="7" cy="9" r="6" fill="#fff" stroke="currentColor" stroke-width="3"/><circle cx="38" cy="53" r="5" fill="#fff" stroke="currentColor" stroke-width="3"/><circle cx="58" cy="39" r="6" fill="#fff" stroke="currentColor" stroke-width="3"/></svg>',
    'mag': '<svg viewBox="0 0 34 34" aria-hidden="true" fill="none" stroke="currentColor"><circle cx="13" cy="13" r="10" stroke-width="3.2"/><path d="M21 21l10 10" stroke-width="4.5" stroke-linecap="round"/></svg>',
    'arrow': '<svg viewBox="0 0 50 50" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M3 47 47 3M19 3h28v28"/></svg>',
    'arrow-sm': '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M2 22 22 2M8 2h14v14"/></svg>',
    'arrow-dl': '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M22 2 2 22M2 8v14h14"/></svg>',
    'circ-arrow': '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M7 12h9M12 7.5l4.5 4.5-4.5 4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'minus': '<svg viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="15" fill="#C9D4F3"/><path d="M9 15h12" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>',
    'check': '<svg viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="15" fill="#A2EE8B"/><path d="M9 15.5l4 4 8-8.5" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'quote': '<svg viewBox="0 0 44 34" aria-hidden="true" fill="currentColor"><path d="M2 34V18C2 8 7 2 16 0l2 5c-5 2-7 5-7 9h7v20zM26 34V18c0-10 5-16 14-18l2 5c-5 2-7 5-7 9h7v20z"/></svg>',
    'mail': '<svg viewBox="0 0 36 40" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"><path d="M2 16 18 3l16 13v22H2z"/><path d="M2 16l16 12 16-12"/><path d="M8 20V10h20v10M12 14h12M12 18h8"/></svg>',
    'globe': '<svg viewBox="0 0 34 34" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="17" cy="17" r="15"/><ellipse cx="17" cy="17" rx="7" ry="15"/><path d="M2 17h30M5 9h24M5 25h24"/></svg>',
    'phone': '<svg viewBox="0 0 34 34" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M7 4l5 6-3 4c2 4 5 7 9 9l4-3 6 5-3 5C14 29 5 20 4 7z" fill="currentColor" stroke="none"/><path d="M20 4a10 10 0 0 1 10 10M20 9a5 5 0 0 1 5 5"/></svg>',
}


def ic(name, cls='ic'):
    return '<span class="%s">%s</span>' % (cls, ICONS[name])


# الشعار المجرد العام (حلقة رباعية مدوّرة خضراء)
LOGO_SVG = ('<svg class="lg-mark" viewBox="0 0 58 60" aria-hidden="true"><path d="M12 7c10-2 24-4 34-4 6 0 8 3 8 9 0 11 1 23 0 36 0 6-3 9-9 9-10 0-23 0-33 '
            '0-6 0-9-3-9-9C3 37 2 26 3 15c0-5 3-7 9-8z" fill="none" stroke="url(#lgG)" stroke-width="9" stroke-linejoin="round"/></svg>')


def logo(x, y):
    return '<div class="lg" %s>%s<p>§LOGO§</p></div>' % (pos(x, y), LOGO_SVG)


# ---------- البطاقات البيضاء في شبكة الشرائح الملوّنة ----------
def bars(ws, cls='bars'):
    return '<span class="%s">%s</span>' % (cls, ''.join('<i style="width:%dpx"></i>' % w for w in ws))


def card(kind, x, y):
    if kind == 'target': inner = ic('target', 'cic') + bars((76, 54, 36))
    elif kind == 'pie': inner = ic('pie', 'cic') + bars((76, 54, 36))
    elif kind == 'bars3': inner = bars((106, 76, 58), 'bars strong')
    elif kind == 'people': inner = bars((86, 64)) + ic('people', 'cic')
    elif kind == 'org': inner = bars((86, 64)) + ic('org', 'cic')
    elif kind == 'inbox': inner = ic('inbox', 'cic') + bars((84, 66))
    elif kind == 'search': inner = ic('search', 'cic') + bars((76, 54, 36))
    elif kind == 'area': inner = ic('area', 'cic big') + '<span class="c700">§N700§</span>'
    return '<div class="crd crd-%s" %s>%s</div>' % (kind, pos(x, y), inner)


def deco(body):
    return '<svg class="deco" viewBox="0 0 1280 720" aria-hidden="true">%s</svg>' % body


def band(d, w=24, g='bandG'):
    return '<path d="%s" fill="none" stroke="url(#%s)" stroke-width="%d"/>' % (d, g, w)


def line(d):
    return '<path d="%s" fill="none" stroke="#fff" stroke-width="1.6"/>' % d


def dot(x, y, r, op=1):
    return '<circle cx="%d" cy="%d" r="%d" fill="#fff" fill-opacity="%s"/>' % (x, y, r, op)


GLOBAL_DEFS = ('<defs>'
    '<linearGradient id="lgG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C3F6AE"/><stop offset=".5" stop-color="#A2EE8B"/><stop offset="1" stop-color="#7FDF6A"/></linearGradient>'
    '<linearGradient id="bandG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".12"/><stop offset=".6" stop-color="#fff" stop-opacity=".32"/><stop offset="1" stop-color="#fff" stop-opacity=".5"/></linearGradient>'
    '<linearGradient id="bandR" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".12"/><stop offset=".6" stop-color="#fff" stop-opacity=".32"/><stop offset="1" stop-color="#fff" stop-opacity=".55"/></linearGradient>'
    '<linearGradient id="bandV" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="720"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".45" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity=".95"/></linearGradient>'
    '<linearGradient id="arrG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#B4DEDE"/></linearGradient>'
    '</defs>')

STYLE = """  /* ===== مشترك ===== */
  .frame p, .frame h1, .frame h2, .frame h3 { margin: 0; }
  .a { position: absolute; }
  .co { position: absolute; top: 73px; inset-inline-start: 42px; font-size: 16px; letter-spacing: 3.3px; color: var(--ink); }
  .ttl { position: absolute; top: 112px; inset-inline-start: 35px; font-size: 41px; font-weight: 700; line-height: 1.2; color: var(--teal); letter-spacing: -0.3px; white-space: nowrap; }
  .ttl span { font-weight: 300; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 17px; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-weight: 800; }
  html[lang="ar"] .ttl span { font-weight: 400; }
  sup { font-size: .5em; vertical-align: .75em; line-height: 0; font-weight: inherit; }
  .tx { font-size: 18px; line-height: 1.3; color: var(--ink-2); }
  .hs { font-size: 20px; font-weight: 700; line-height: 1.2; }
  .big { font-weight: 300; line-height: 1; }
  .ic { display: inline-grid; place-items: center; }
  .ic svg { width: 100%; height: 100%; }
  .prog { position: absolute; height: 6px; }
  .prog::before { content: ""; position: absolute; inset-inline: 0; top: 2.5px; height: 1px; background: currentColor; opacity: .9; }
  .prog::after { content: ""; position: absolute; inset-inline-start: 0; top: 0; width: 90px; height: 6px; border-radius: 3px; background: currentColor; }
  .deco { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .deco, html[dir="rtl"] .flip { transform: scaleX(-1); }
  html[dir="rtl"] { --te: to left; --tre: to top left; --bre: to bottom left; --dg: 225deg; }
  .gradbg { position: absolute; inset: 0; background: linear-gradient(var(--te), #4AA2A3 4%, #3A80A2 40%, #2451A4 92%); }
  /* الشعار */
  .lg { position: absolute; display: flex; align-items: center; gap: 22px; color: #fff; }
  .lg-mark { width: 56px; height: 58px; }
  .lg p { font-size: 17px; letter-spacing: 2.2px; line-height: 1.4; }
  html[lang="ar"] .lg p { letter-spacing: 0; font-size: 18px; }
  /* البطاقات البيضاء */
  .crd { position: absolute; width: 160px; height: 85px; background: #fff; border-radius: 9px; box-shadow: 0 8px 18px rgb(10 40 90 / .22); display: flex; align-items: center; gap: 14px; padding-inline: 14px; color: var(--card-ic); }
  .crd .cic { flex: none; width: 44px; height: 44px; display: grid; place-items: center; }
  .crd .cic svg { width: 100%; height: 100%; }
  .crd .bars { display: flex; flex-direction: column; gap: 6px; }
  .crd .bars i { display: block; height: 9px; border-radius: 5px; background: #D5ECEC; }
  .crd .bars i:first-child { background: #B9DFDF; }
  .crd .bars.strong i { background: #8CCACB; height: 10px; }
  .crd-bars3 { padding-inline-start: 30px; }
  .crd-people, .crd-org { justify-content: space-between; }
  .crd-people .cic, .crd-org .cic { width: 56px; height: 50px; }
  .crd-area { align-items: flex-start; padding-top: 6px; }
  .crd .cic.big { width: 72px; height: 66px; }
  .crd .c700 { font-size: 21px; font-weight: 300; color: var(--teal); margin-top: 8px; }
  .crd .c700 sup { font-size: .55em; }

  /* ===== 1 الغلاف ===== */
  .s1 .panel { position: absolute; top: 185px; inset-inline-start: -40px; width: 770px; height: 407px; border-radius: 42px; background: linear-gradient(var(--te), #4AA2A3 28%, #2451A4 86%); box-shadow: 0 22px 40px rgb(10 30 70 / .28); }
  .s1 .ct1 { position: absolute; top: 258px; inset-inline-start: 70px; color: #fff; font-weight: 700; line-height: 1; letter-spacing: -0.5px; }
  .s1 .ct1 .l1 { display: block; font-size: 73px; }
  .s1 .ct1 .l2 { display: block; font-size: 91px; margin-top: 9px; }
  html[lang="ar"] .s1 .ct1 { top: 250px; letter-spacing: 0; font-weight: 800; }
  html[lang="ar"] .s1 .ct1 .l2 { margin-top: 4px; }
  .s1 .gl { position: absolute; top: 467px; inset-inline-start: 72px; width: 123px; height: 3px; background: var(--green); }
  .s1 .sub { position: absolute; top: 504px; inset-inline-start: 71px; font-size: 30px; letter-spacing: 4.2px; color: #fff; }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; font-size: 32px; }

  /* ===== 2 المحتويات ===== */
  .s2 .co2 { position: absolute; top: 97px; inset-inline-start: 63px; font-size: 17px; letter-spacing: 3.6px; color: var(--blue); }
  html[lang="ar"] .s2 .co2 { letter-spacing: 0; }
  .s2 h1 { position: absolute; top: 140px; inset-inline-start: 56px; font-size: 64px; font-weight: 700; line-height: 76px; color: var(--teal); }
  html[lang="ar"] .s2 h1 { font-weight: 800; }
  .s2 .intro { position: absolute; top: 315px; inset-inline-start: 67px; font-size: 22px; line-height: 1.33; color: var(--ink); }
  .s2 .row { position: absolute; inset-inline-start: 580px; width: 640px; height: 60px; border-bottom: 1px solid var(--teal); }
  .s2 .row::after { content: ""; position: absolute; inset-inline-start: 0; bottom: -3px; width: 90px; height: 5px; border-radius: 3px; background: var(--teal); }
  .s2 .row .n { position: absolute; top: -5px; inset-inline-start: 2px; font-size: 40px; font-weight: 300; line-height: 1; color: var(--teal); }
  .s2 .row .h { position: absolute; top: 1px; inset-inline-end: 10px; font-size: 26px; font-weight: 700; color: #1C2F5E; line-height: 1.2; letter-spacing: -0.3px; }

  /* ===== 3 فاصل القسم ===== */
  .s3 .ttl3 { position: absolute; top: 343px; inset-inline-start: 70px; font-size: 58px; font-weight: 700; line-height: 74px; color: #fff; }
  html[lang="ar"] .s3 .ttl3 { font-weight: 800; top: 338px; }
  .s3 .intro { position: absolute; top: 535px; inset-inline-start: 72px; font-size: 22px; line-height: 1.38; color: #fff; }
  .s3 .bignum { position: absolute; top: 352px; inset-inline-start: 890px; font-family: Arial, 'Helvetica Neue', sans-serif; font-size: 318px; font-weight: 700; line-height: 1; color: transparent; -webkit-text-stroke: 3px var(--green); letter-spacing: -14px; }

  /* ===== 4 الملخص التنفيذي ===== */
  .card4 { position: absolute; border-radius: 30px; }
  .pill { position: absolute; display: flex; align-items: center; padding-inline-start: 15px; font-size: 20px; font-weight: 700; border-radius: 15px; }
  .s4 .c1 { top: 203px; inset-inline-start: 36px; width: 359px; height: 454px; background: var(--teal); color: #fff; }
  .s4 .c2 { top: 204px; inset-inline-start: 421px; width: 357px; height: 452px; border: 3px solid var(--blue); }
  .s4 .c3 { top: 133px; inset-inline-start: 803px; width: 432px; height: 523px; border: 3px solid var(--navy); }
  .s4 .c1 .pill { top: 13px; inset-inline-start: 14px; width: 207px; height: 46px; background: #fff; color: var(--teal); }
  .s4 .c2 .pill { top: 9px; inset-inline-start: 10px; width: 207px; height: 46px; background: var(--blue); color: #fff; }
  .s4 .c3 .pill { top: 9px; inset-inline-start: 6px; width: 263px; height: 46px; background: var(--navy); color: #fff; }
  .s4 .c1 .big { position: absolute; inset-inline-start: 30px; font-size: 36px; }
  .s4 .c1 .hs { position: absolute; top: 140px; inset-inline-start: 30px; }
  .s4 .c1 .tx { position: absolute; inset-inline-start: 30px; color: #fff; }
  .s4 .c1 .prog { top: 268px; inset-inline-start: 30px; width: 281px; color: #fff; }
  .ev { position: absolute; display: flex; gap: 16px; }
  .ev .ic { flex: none; width: 34px; height: 34px; color: var(--blue); margin-top: -3px; }
  .ev .hs { color: var(--blue); margin-bottom: 7px; }
  .im { position: absolute; display: grid; grid-template-columns: 66px 1fr 30px; }
  .im .n { font-size: 38px; font-weight: 300; line-height: 1; color: var(--navy); margin-top: -8px; }
  .im .hs { color: var(--navy); margin-bottom: 7px; }
  .im .tri { width: 26px; height: 20px; margin-top: 2px; }
  .tri.up { background: var(--navy); clip-path: polygon(50% 0, 100% 100%, 0 100%); }
  .tri.dn { background: var(--green); clip-path: polygon(0 0, 100% 0, 50% 100%); }
  .tri.rt { background: var(--sky); width: 20px !important; height: 24px !important; clip-path: polygon(0 0, 100% 50%, 0 100%); }
  html[dir="rtl"] .tri.rt { transform: scaleX(-1); }

  /* ===== 5 سؤال البحث ===== */
  .ring { position: absolute; border-radius: 50%; border: 3px solid var(--teal); background: #fff; }
  .orb { position: absolute; border-radius: 50%; background: linear-gradient(var(--dg), #3F8A99 0%, #22466F 38%, #152B55 52%, #1F3F62 70%, #234E5B 100%); color: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }
  .s5 .orb { padding-top: 36px; }
  .s5 .orb .hs { font-size: 24px; line-height: 1.3; }
  .s5 .orb .tx { color: #fff; margin-top: 30px; }
  .knob { position: absolute; width: 31px; height: 31px; border-radius: 50%; background: #fff; border: 3px solid var(--teal); }
  .obj { position: absolute; width: 287px; height: 182px; border: 3px solid var(--teal); border-radius: 26px; padding: 52px 0 0 16px; padding-inline: 16px 10px; }
  .obj .hs { color: var(--blue); margin-bottom: 7px; }
  .obj .n { position: absolute; top: -16px; inset-inline-end: -16px; width: 64px; height: 48px; background: #fff; font-size: 38px; font-weight: 300; color: var(--navy); line-height: 1; text-align: center; padding-top: 2px; }

  /* ===== 6 المنهجية ===== */
  .mcol { position: absolute; top: 190px; width: 300px; height: 500px; }
  .mcol svg.flip, .mcol > svg { position: absolute; top: 0; inset-inline-start: 0; width: 300px; height: 500px; }
  .mcol .hs { position: absolute; top: 50px; inset-inline-start: 10px; color: var(--teal); line-height: 1.22; }
  .mcol .bul { position: absolute; inset-inline-start: 30px; }
  .mcol .num { position: absolute; top: 418px; inset-inline-start: 24px; font-size: 34px; font-weight: 300; color: var(--teal); line-height: 1; }
  .mcol .bul.b3 { inset-inline-start: 148px; top: 419px; }

  /* ===== 7 مشهد الأدلة ===== */
  .s7 .side { position: absolute; top: 0; inset-inline-end: 0; width: 368px; height: 720px; background: linear-gradient(to bottom, #B4DDDD 0%, #E9F4F5 50%, #FFFFFF 100%); }
  .s7 .side .big { position: absolute; inset-inline-start: 45px; font-size: 36px; color: var(--ink); }
  .s7 .side .hs { position: absolute; top: 284px; inset-inline-start: 45px; color: var(--ink); }
  .s7 .side .tx { position: absolute; inset-inline-start: 45px; }
  .s7 .side .prog { top: 410px; inset-inline-start: 45px; width: 280px; color: var(--teal); }
  .bx { position: absolute; width: 215px; height: 136px; border: 3px solid; border-radius: 16px; display: flex; align-items: center; padding-inline: 18px 12px; background: #fff; }
  .bx.t { border-color: var(--teal); } .bx.b { border-color: var(--blue); } .bx.g { border-color: var(--green); }
  .bx.t.f { background: var(--lteal); } .bx.b.f { background: #CDDAF5; } .bx.g.f { background: #DBF9D3; }
  .s7 .orb .hs { font-size: 22px; line-height: 1.32; }

  /* ===== 8 نظرة عامة على النتائج ===== */
  .gcard { position: absolute; border-radius: 30px; border: 3px solid var(--teal); background: linear-gradient(var(--dg), #4A9FA6 0%, #2A5A84 22%, #172E5C 45%, #172E5C 62%, #234F5C 100%); color: #fff; }
  .s8 .gcard .big { position: absolute; top: 78px; inset-inline-start: 27px; font-size: 42px; }
  .s8 .gcard .ar { position: absolute; top: 70px; inset-inline-start: 194px; width: 50px; height: 50px; color: var(--green); }
  html[dir="rtl"] .s8 .gcard .ar { transform: scaleX(-1); }
  .s8 .gcard .hs { position: absolute; top: 152px; inset-inline-start: 27px; font-size: 22px; line-height: 1.32; }
  .s8 .gcard .prog { top: 252px; inset-inline-start: 24px; width: 281px; color: var(--teal); }
  .s8 .gcard .tx { position: absolute; top: 285px; inset-inline-start: 27px; color: #fff; }
  .kp { position: absolute; }
  .kp .v { font-size: 32px; font-weight: 700; line-height: 1; letter-spacing: -0.3px; }
  .kp .l { font-size: 18px; margin-top: 13px; color: var(--ink); }
  .hl { position: absolute; height: 1px; background: #D9D9D9; }
  .bar { position: absolute; height: 37px; border-radius: 6px; }
  .chart { position: absolute; overflow: visible; }
  .chart text { font-family: var(--font); font-size: 14px; fill: #595959; }
  .s8 .rtx { position: absolute; top: 400px; inset-inline-start: 937px; width: 310px; }
  .s8 .rtx .hs { color: var(--ink); line-height: 1.28; letter-spacing: .1px; }
  .s8 .rtx .tx { margin-top: 23px; }

  /* ===== 9 و11 التعمق والاتجاهات ===== */
  .fade { position: absolute; inset-inline: 0; top: 0; background: linear-gradient(to bottom, #FFFFFF 50%, #F2F2F2 100%); }
  .lead .hs { color: var(--ink); line-height: 1.28; }
  .lead .tx { margin-top: 20px; }
  .li { position: absolute; display: flex; align-items: center; gap: 22px; }
  .li .n { width: 46px; height: 48px; background: #fff; font-size: 30px; font-weight: 300; color: var(--navy); line-height: 48px; padding-inline-start: 1px; }
  .li .vl { width: 1px; height: 54px; background: var(--teal); margin-inline-start: -2px; }
  .ft { position: absolute; display: flex; gap: 16px; }
  .ft .ic { flex: none; width: 34px; height: 34px; color: var(--blue); }
  .ft .hs { color: var(--blue); margin-bottom: 7px; }
  .vsep { position: absolute; width: 1px; height: 90px; background: #555; }

  /* ===== 10 المقارنة ===== */
  .s10 .ttl { line-height: 50px; top: 114px; }
  .s10 .lead2 { position: absolute; top: 226px; inset-inline-start: 37px; font-size: 22px; font-weight: 700; line-height: 1.33; color: var(--ink); }
  .s10 .then { position: absolute; top: 314px; inset-inline-start: 38px; font-size: 17px; color: var(--ink); }
  .s10 .now { position: absolute; top: 307px; inset-inline-start: 345px; width: 180px; height: 38px; border-radius: 19px; background: linear-gradient(var(--te), #A2EE8B 30%, rgb(162 238 139 / 0) 100%); font-size: 18px; font-weight: 700; color: #31A510; padding-inline-start: 22px; line-height: 38px; }
  .cmp { position: absolute; width: 262px; }
  .cmp .v { font-size: 34px; line-height: 1; letter-spacing: -0.5px; }
  .cmp .l { font-size: 18px; margin-top: 15px; color: var(--ink); }
  .cmp .ic { position: absolute; top: 0; inset-inline-end: 0; width: 22px; height: 22px; }
  html[dir="rtl"] .cmp .ic { transform: scaleX(-1); }
  .s10 .ch { position: absolute; inset-inline-start: 712px; font-size: 20px; font-weight: 700; }

  /* ===== 11 الاتجاهات ===== */
  .s11 .band { position: absolute; top: 545px; inset-inline: 0; height: 175px; background: var(--navy); }
  .kpi11 { position: absolute; top: 580px; display: flex; gap: 40px; align-items: flex-start; }
  .kpi11 .big { font-size: 40px; color: var(--green); letter-spacing: -0.5px; }
  .kpi11 .hs { color: #fff; line-height: 1.25; margin-top: 3px; }

  /* ===== 12 المحرّكات ===== */
  .s12 .colbg { position: absolute; top: 187px; width: 316px; height: 420px; border-radius: 30px 30px 0 0; background: linear-gradient(to bottom, #F2F2F2 0%, #F7F7F7 60%, rgb(255 255 255 / 0) 100%); }
  .s12 .colbg h2 { margin-top: 33px; text-align: center; font-size: 20px; font-weight: 700; color: var(--navy); letter-spacing: .3px; }
  .nd { position: absolute; width: 235px; border-radius: 16px; background: var(--blue); color: #fff; display: flex; align-items: center; justify-content: center; text-align: center; font-size: 18px; line-height: 1.3; padding: 0 14px; }
  .nd.k { background: var(--navy); }
  .nd.root { background: var(--teal); width: 216px; font-weight: 700; font-size: 20px; }
  .badge { position: absolute; width: 78px; height: 78px; border-radius: 50%; background: var(--green); border: 3px solid #fff; display: grid; place-items: center; font-size: 21px; color: #222; font-weight: 300; }
  .badge sup { font-size: .55em; }

  /* ===== 13 الأدلة النوعية ===== */
  .qc { position: absolute; top: 193px; width: 375px; height: 448px; border: 3px solid; border-radius: 32px; overflow: hidden; }
  .qc .top { position: absolute; top: -3px; inset-inline: -3px; height: 285px; border-radius: 32px; }
  .qc .tail { position: absolute; top: 280px; inset-inline-start: 238px; width: 74px; height: 44px; clip-path: polygon(0 0, 100% 0, 100% 100%); }
  html[dir="rtl"] .qc .tail { clip-path: polygon(0 0, 100% 0, 0 100%); }
  .qc .low { position: absolute; top: 280px; inset-inline: 0; bottom: 0; }
  .qc .qm { position: absolute; top: 33px; inset-inline-start: 20px; width: 42px; height: 33px; }
  html[dir="rtl"] .qc .qm { transform: scaleX(-1); }
  .qc .hs { position: absolute; top: 92px; inset-inline-start: 50px; color: #fff; font-size: 22px; line-height: 1.32; }
  .qc .tx { position: absolute; top: 169px; inset-inline-start: 50px; color: #fff; font-size: 20px; line-height: 1.27; }
  .qc .foot { position: absolute; top: 343px; inset-inline-start: 48px; display: flex; align-items: center; gap: 25px; }
  .qc .foot .big { font-size: 36px; letter-spacing: -0.5px; }
  .qc .foot .tx { position: static; color: var(--ink); font-size: 18px; }
  .qc.t { border-color: var(--teal); } .qc.t .top, .qc.t .tail { background: var(--teal); } .qc.t .qm { color: #2F7072; } .qc.t .low { background: linear-gradient(to bottom, #B9DEDE, #FFFFFF 85%); } .qc.t .big { color: var(--teal); }
  .qc.b { border-color: var(--blue); } .qc.b .top, .qc.b .tail { background: var(--blue); } .qc.b .qm { color: #1A3A80; } .qc.b .low { background: linear-gradient(to bottom, #C2D0F1, #FFFFFF 85%); } .qc.b .big { color: var(--blue); }
  .qc.n { border-color: var(--blue); } .qc.n .top, .qc.n .tail { background: var(--navy); } .qc.n .qm { color: #111E44; } .qc.n .low { background: linear-gradient(to bottom, #B4C0EA, #FFFFFF 85%); } .qc.n .big { color: var(--blue); }

  /* ===== 14 قوة الأدلة ===== */
  .hp { position: absolute; height: 45px; border-radius: 14px 14px 14px 14px; color: #fff; font-size: 20px; font-weight: 700; display: grid; place-items: center; letter-spacing: .3px; }
  .vp { position: absolute; width: 46px; height: 226px; border-radius: 14px; display: grid; place-items: center; }
  .vp span { display: block; writing-mode: vertical-rl; transform: rotate(180deg); white-space: nowrap; font-size: 20px; font-weight: 700; letter-spacing: .3px; }
  .qd { position: absolute; }
  .nt { position: absolute; background: #fff; border-radius: 12px; border-top: 1.5px solid; box-shadow: 0 4px 10px rgb(0 0 0 / .13); font-size: 15px; line-height: 1.3; color: var(--ink); padding: 14px 12px 0; padding-inline: 13px 8px; }
  .nt.t { border-top-color: var(--teal); } .nt.b { border-top-color: var(--blue); } .nt.g { border-top-color: #6FDB57; } .nt.n { border-top-color: var(--navy); }
  .s14 .rh { position: absolute; top: 177px; inset-inline-start: 948px; font-size: 18px; font-weight: 700; color: var(--navy); letter-spacing: .2px; }
  .s14 .prog { top: 216px; inset-inline-start: 946px; width: 299px; color: var(--navy); }
  .ai { position: absolute; inset-inline-start: 948px; display: flex; gap: 27px; }
  .ai .ic { flex: none; width: 22px; height: 22px; color: var(--teal); margin-top: 0; }
  html[dir="rtl"] .ai .ic { transform: scaleX(-1); }

  /* ===== 15 التوصيات ===== */
  .s15 .hp { justify-content: start; padding-inline-start: 14px; top: 193px; height: 45px; }
  .s15 .rowbg { position: absolute; inset-inline: 0; background: linear-gradient(to bottom, #FFFFFF 0%, #F2F2F2 100%); }
  .rc { position: absolute; display: flex; gap: 12px; align-items: flex-start; }
  .rc .n { font-size: 30px; font-weight: 300; color: var(--teal); line-height: 1; width: 46px; margin-top: 0; }
  .rc .vl { width: 1px; height: 54px; background: var(--teal); margin-top: -6px; }
  .rc .ic { flex: none; width: 30px; height: 30px; margin-top: -3px; margin-inline-end: 5px; }

  /* ===== 16 الخطوات ===== */
  .s16 .sky { position: absolute; top: 200px; inset-inline-start: 0; width: 1280px; height: 214px; background: linear-gradient(to bottom, #FFFFFF 0%, #FFFFFF 18%, #CBDAF2 100%); }
  .s16 .tl { position: absolute; top: 412px; inset-inline-start: 0; width: 1280px; height: 3px; background: var(--navy); }
  .s16 .pc { position: absolute; top: 206px; inset-inline-start: 14px; width: 354px; height: 450px; border-radius: 30px; background: var(--teal); border: 3px solid #fff; box-shadow: 8px 10px 16px rgb(0 0 0 / .2); color: #fff; }
  .s16 .pc .pill { top: 7px; inset-inline-start: 8px; width: 207px; height: 46px; background: #fff; color: var(--teal); }
  .s16 .pc .li { inset-inline-start: 15px; }
  .s16 .pc .li .n { background: transparent; color: #fff; width: 48px; }
  .s16 .pc .li .vl { background: #fff; }
  .s16 .pc .li .tx { color: #fff; }
  .stp { position: absolute; top: 269px; width: 300px; height: 380px; }
  .stp .sp { position: absolute; top: 0; inset-inline-start: 0; width: 153px; height: 47px; border-radius: 24px; border: 3px solid var(--navy); background: #fff; font-size: 20px; font-weight: 700; color: var(--navy); padding-inline-start: 14px; line-height: 41px; }
  .stp .stem { position: absolute; top: 47px; inset-inline-start: 21px; width: 3px; height: 98px; background: var(--navy); }
  .stp .knot { position: absolute; top: 136px; inset-inline-start: 13px; width: 19px; height: 19px; border-radius: 50%; background: var(--navy); }
  .stp .hs { position: absolute; top: 64px; inset-inline-start: 50px; color: var(--navy); line-height: 1.24; }
  .stp .tx0 { position: absolute; top: 164px; inset-inline-start: 51px; }
  .stp .bl { position: absolute; inset-inline-start: 52px; display: flex; gap: 14px; }
  .stp .bl .ic { flex: none; width: 20px; height: 20px; color: var(--navy); margin-top: 1px; }
  html[dir="rtl"] .stp .bl .ic { transform: scaleX(-1); }

  /* ===== 17 أسئلة وأجوبة ===== */
  .s17 .gradbg { background: linear-gradient(var(--tre), #2451A4 0%, #3A80A2 50%, #4AA2A3 100%); }
  .s17 .qa { position: absolute; top: 152px; inset-inline-start: 58px; font-size: 158px; font-weight: 800; color: #fff; line-height: 1.1; letter-spacing: -2px; }
  html[lang="ar"] .s17 .qa { font-size: 76px; top: 214px; letter-spacing: 0; }
  .s17 .q2 { position: absolute; top: 349px; inset-inline-start: 72px; font-size: 28px; font-weight: 700; color: #fff; letter-spacing: .3px; }
  .s17 .intro { position: absolute; top: 419px; inset-inline-start: 72px; font-size: 20px; line-height: 1.25; color: #fff; letter-spacing: .2px; }
  .qi { position: absolute; inset-inline-start: 688px; width: 500px; color: #fff; }
  .qi .n { position: absolute; top: 4px; inset-inline-start: 0; font-size: 30px; font-weight: 300; line-height: 1; }
  .qi .hs { position: absolute; top: 0; inset-inline-start: 80px; }
  .qi .tx { position: absolute; top: 37px; inset-inline-start: 80px; color: #fff; white-space: nowrap; }
  .s17 .prog { inset-inline-start: 768px; width: 220px; color: var(--green); }

  /* ===== 18 الشكر ===== */
  .s18 .gradbg { background: linear-gradient(var(--bre), #2451A4 0%, #3A80A2 50%, #4AA2A3 100%); }
  .s18 .ty { position: absolute; top: 171px; inset-inline-start: 34px; font-size: 72px; font-weight: 700; line-height: 87px; letter-spacing: -0.5px; }
  html[lang="ar"] .s18 .ty { font-weight: 800; letter-spacing: 0; }
  .s18 .ty .g { color: var(--green); } .s18 .ty .w { color: #fff; }
  .s18 .intro { position: absolute; top: 396px; inset-inline-start: 46px; font-size: 20px; line-height: 1.25; color: #fff; letter-spacing: .2px; }
  .ci { position: absolute; inset-inline-start: 912px; width: 260px; color: #fff; }
  .ci .ic { position: absolute; top: 0; inset-inline-start: 0; width: 36px; height: 38px; }
  .ci .prog { top: 60px; inset-inline-start: 0; width: 220px; color: var(--green); }
  .ci .hs { position: absolute; top: 104px; inset-inline-start: 5px; }
  .ci .tx { position: absolute; top: 136px; inset-inline-start: 5px; color: #fff; white-space: nowrap; }"""


def co():
    return '<p class="co">§CO§</p>'


def ttl(tok):
    return '<h1 class="ttl">§%s§</h1>' % tok


def p(cls, tok, x=None, y=None, w=None, extra=''):
    st = (' ' + pos(x, y, w, extra=extra)) if x is not None else ''
    return '<p class="%s"%s>§%s§</p>' % (cls, st, tok)


# ---------- 1 الغلاف ----------
S1 = ('<div class="gradbg"></div>'
      + deco(band('M690 250 L780 250 C840 250 860 125 920 125 L1010 125')
             + band('M955 352 L1015 352 C1065 352 1075 232 1125 232 L1290 232')
             + band('M920 400 C955 440 970 498 1030 498 L1100 498')
             + band('M690 372 L820 372')
             + band('M690 505 L735 505 C790 510 800 615 860 615 L1040 615')
             + band('M-10 625 L40 625 C95 625 105 700 135 735', 24, 'bandR')
             + line('M730 246 L1000 246 C1040 246 1055 210 1075 168')
             + line('M1120 74 C1135 52 1145 44 1168 44 C1195 30 1215 28 1290 28')
             + line('M730 470 L836 465 C860 462 870 440 885 412')
             + line('M945 330 C990 262 1000 255 1040 255 L1090 255')
             + line('M730 487 L790 487 C845 487 880 560 921 615 C950 660 960 703 1000 703 L1290 703')
             + dot(730, 245, 12) + dot(935, 247, 6) + dot(1168, 44, 13) + dot(836, 465, 6) + dot(921, 615, 14, .85) + dot(1210, 704, 6))
      + '<div class="panel"></div>'
      + card('target', 625, 70) + card('bars3', 996, 84) + card('pie', 1088, 199) + card('area', 810, 328)
      + card('people', 1088, 458) + card('inbox', 1030, 588)
      + logo(72, 87)
      + '<h1 class="ct1"><span class="l1">§C1A§</span><span class="l2">§C1B§</span></h1>'
      + '<div class="gl"></div><p class="sub">§C1S§</p>')

# ---------- 2 المحتويات ----------
ROWS2 = [(167, 227), (268, 329), (378, 440), (480, 542), (589, 651)]
S2 = ('<p class="co2">§CO§</p><h1>§TOC§</h1><p class="intro">§INTRO§</p>'
      + ''.join('<div class="row" %s><span class="n">0%d</span><span class="h">§HP§</span></div>' % (pos(580, b - 60), i + 1) for i, (t, b) in enumerate(ROWS2)))

# ---------- 3 فاصل القسم ----------
S3 = ('<div class="gradbg"></div>'
      + deco(band('M-10 232 L70 232 C140 232 160 100 230 100 L580 100 C640 100 660 236 720 236 L800 236', 26)
             + band('M380 285 L425 285 C485 285 495 410 560 410 L700 410', 26)
             + line('M-10 133 L95 133 C150 133 170 256 240 256 L525 256 C585 256 605 210 640 186 C690 150 715 40 790 40 L1124 40')
             + line('M840 407 L880 407 C940 407 980 320 1018 277 C1060 225 1080 190 1130 190 L1290 190')
             + dot(640, 186, 13) + dot(1124, 38, 13) + dot(1018, 277, 7))
      + card('people', 357, 64) + card('area', 241, 234) + card('target', 783, 195) + card('bars3', 683, 373)
      + logo(972, 82)
      + '<h1 class="ttl3">§TT3§</h1><p class="intro">§INTRO§</p><p class="bignum" aria-hidden="true">01</p>')


# ---------- 4 الملخص التنفيذي ----------
def ev(x, y):
    return '<div class="ev" %s>%s<div><p class="hs">§HS§</p><p class="tx">§DT§</p></div></div>' % (pos(x, y), ic('mag'))


def im(x, y, n, tri):
    return ('<div class="im" %s><span class="n">0%d</span><div><p class="hs">§HS§</p><p class="tx">§DT§</p></div><span class="tri %s"></span></div>'
            % (pos(x, y, 392), n, tri))


S4 = (co() + ttl('T4')
      + '<div class="card4 c1"><p class="pill">§FIND§</p>'
      + '<p class="big" style="top:84px">§N185§</p><p class="hs">§HS§</p><p class="tx" style="top:191px">§DT§</p>'
      + '<div class="prog"></div><p class="big" style="top:304px">§N700§</p><p class="tx" style="top:361px">§DT§</p></div>'
      + '<div class="card4 c2"><p class="pill">§EVID§</p></div>'
      + ev(450, 290) + ev(450, 413) + ev(450, 541)
      + '<div class="card4 c3"><p class="pill">§IMPL§</p></div>'
      + im(826, 229, 1, 'up') + im(826, 371, 2, 'dn') + im(826, 521, 3, 'rt'))


# ---------- 5 سؤال البحث ----------
def obj(x, y, n):
    return '<div class="obj" %s><span class="n">0%d</span><p class="hs">§HS§</p><p class="tx">§DT§</p></div>' % (pos(x, y), n)


S5 = (co() + ttl('T5')
      + deco('<path d="M346 293H440M821 293H912M346 567H440M821 567H912" stroke="#4AA0A3" stroke-width="1.3" fill="none"/>')
      + '<div class="ring" %s></div>' % pos(407, 209, 446, 446)
      + '<div class="orb" %s><p class="hs">§RQ§</p><p class="tx">§DT§</p></div>' % pos(437, 240, 384, 384)
      + ''.join('<div class="knob" %s></div>' % pos(x - 15, y - 15) for x, y in ((452, 293), (806, 293), (452, 567), (806, 567)))
      + obj(59, 201, 1) + obj(912, 201, 2) + obj(59, 481, 4) + obj(912, 481, 3))


# ---------- 6 المنهجية ----------
MCOL_SVG = ('<svg class="flip" viewBox="0 0 300 500" aria-hidden="true">'
            '<path d="M11 17 L188 17 Q194 17 198 21 L245 70 Q252 78 245 86 L198 134 Q194 139 188 139 L11 139 Z" fill="url(#arrG)"/>'
            '<path d="M41 10 L194 10 L259 78 L194 145 L49 145 Q1 145 1 193 L1 490" fill="none" stroke="#4AA0A3" stroke-width="2"/>'
            '<circle cx="41" cy="10" r="4" fill="#4AA0A3"/>'
            + ''.join('<circle cx="1" cy="%d" r="11" fill="#4AA0A3" stroke="#fff" stroke-width="2.5"/><circle cx="1" cy="%d" r="12.5" fill="none" stroke="#4AA0A3" stroke-width="1.2"/>' % (y, y) for y in (214, 325, 436))
            + '</svg>')


def mcol(x, num):
    return ('<div class="mcol" %s>' % pos(x, 190) + MCOL_SVG
            + '<p class="hs">§HP2§</p><p class="tx bul" style="top:202px">§DT2§</p><p class="tx bul" style="top:307px">§DT2§</p>'
            + '<p class="num">§%s§</p><p class="tx bul b3">§DT3§</p></div>' % num)


S6 = co() + ttl('T6') + mcol(46, 'N185') + mcol(359, 'N700') + mcol(672, 'N700') + mcol(986, 'N700')


# ---------- 7 مشهد الأدلة ----------
def bx(cls, x, y):
    return '<div class="bx %s" %s><p class="tx">§DT4§</p></div>' % (cls, pos(x, y))


S7 = ('<div class="side"><p class="big" style="top:228px">§N185§</p><p class="hs">§HS§</p><p class="tx" style="top:331px">§DT§</p>'
      '<div class="prog"></div><p class="big" style="top:448px">§N700§</p><p class="tx" style="top:502px">§DT§</p></div>'
      + co() + ttl('T7')
      + deco('<g fill="none" stroke-width="2.4"><path d="M312 246H371M585 277L646 336" stroke="#4AA0A3"/><path d="M251 414H306M520 438H604" stroke="#2451A4"/>'
             '<path d="M275 592H330M545 606L628 524" stroke="#A2EE8B"/></g>')
      + bx('t f', 96, 178) + bx('t', 371, 202) + bx('b', 37, 346) + bx('b f', 306, 375) + bx('g f', 61, 515) + bx('g', 330, 549)
      + '<div class="ring" %s></div>' % pos(602, 293, 296, 296)
      + '<div class="orb" %s><p class="hs">§HS2§</p></div>' % pos(623, 315, 254, 254))

# ---------- 8 النتائج الرئيسية ----------
S8 = (co() + ttl('T8')
      + '<div class="gcard" %s><p class="big">§N185§</p>%s<p class="hs">§HS2B§</p><div class="prog"></div><p class="tx">§DT§</p></div>'
      % (pos(36, 203, 340, 453), ic('arrow', 'ic ar'))
      + '<div class="kp" %s><p class="v" style="color:var(--teal)">§N85B§</p><p class="l">§HHS§</p></div>' % pos(428, 228)
      + '<div class="kp" %s><p class="v" style="color:var(--blue)">§N185B§</p><p class="l">§HHS§</p></div>' % pos(604, 228)
      + '<div class="kp" %s><p class="v" style="color:#5BD845">§N75B§</p><p class="l">§HHS§</p></div>' % pos(1012, 228)
      + '<div class="hl" %s></div><div class="hl" %s></div>' % (pos(421, 315, 822), pos(421, 375, 822))
      + '<div class="bar" %s></div>' % pos(421, 325, 173, extra='background:var(--teal);')
      + '<div class="bar" %s></div>' % pos(602, 325, 400, extra='background:var(--blue);')
      + '<div class="bar" %s></div>' % pos(1011, 325, 232, extra='background:var(--green);')
      + '<svg class="chart" data-chart="chart-data" data-type="line" data-plot="35,10,492,219" viewBox="0 0 500 255" %s aria-hidden="true"></svg>' % pos(420, 397, 500, 255)
      + '<div class="rtx"><p class="hs">§HS3§</p><p class="tx">§DS1§</p></div>')

# ---------- 9 التعمق ----------
S9 = ('<div class="fade" style="height:535px;background:linear-gradient(to bottom,#FFFFFF 50%,#F2F2F2 100%)"></div>'
      + co() + ttl('T9')
      + '<div class="lead a" %s><p class="hs">§HS4§</p><p class="tx">§DS2§</p></div>' % pos(37, 201, 560)
      + '<div class="li" %s><span class="n">01</span><span class="vl"></span><p class="tx">§DT§</p></div>' % pos(35, 343)
      + '<div class="li" %s><span class="n">02</span><span class="vl"></span><p class="tx">§DT§</p></div>' % pos(35, 444)
      + '<svg class="chart" data-chart="chart-data-2" data-type="stack" data-plot="52,10,570,382" viewBox="0 0 580 420" %s aria-hidden="true"></svg>' % pos(660, 89, 580, 420)
      + ''.join('<div class="ft" %s>%s<div><p class="hs">§HS§</p><p class="tx">§DT§</p></div></div>' % (pos(x, 566), ic('mag')) for x in (41, 462, 895))
      + '<div class="vsep" %s></div><div class="vsep" %s></div>' % (pos(413, 565), pos(837, 565)))


# ---------- 10 المقارنة ----------
def cmp(x, y, tok, color, w, arrow):
    return ('<div class="cmp" %s><p class="v" style="color:%s;font-weight:%d">§%s§</p><p class="l">§TXH§</p>%s</div>'
            % (pos(x, y), color, w, tok, ic(arrow)))


S10 = (co() + ttl('T10') + '<p class="lead2">§HS5§</p><p class="then">§THEN§</p><p class="now">§NOW§</p>'
       + '<div class="prog" %s></div><div class="prog" %s></div>' % (pos(36, 354, 264, extra='color:var(--teal);'), pos(363, 354, 265, extra='color:var(--green);'))
       + '<div class="hl" %s></div><div class="hl" %s></div>' % (pos(30, 469, 598), pos(30, 579, 598))
       + cmp(36, 386, 'N85', 'var(--teal)', 300, 'arrow-dl').replace('class="ic"', 'class="ic" style="color:#BFBFBF"')
       + cmp(364, 386, 'N185', '#2F7477', 700, 'arrow-sm').replace('class="ic"', 'class="ic" style="color:#7EDD66"')
       + cmp(36, 492, 'N45B', '#7F9EDC', 300, 'arrow-dl').replace('class="ic"', 'class="ic" style="color:#BFBFBF"')
       + cmp(364, 492, 'N85BB', 'var(--blue)', 700, 'arrow-sm').replace('class="ic"', 'class="ic" style="color:#7EDD66"')
       + cmp(36, 601, 'N300', '#A9E89A', 300, 'arrow-dl').replace('class="ic"', 'class="ic" style="color:#BFBFBF"')
       + cmp(364, 601, 'N5K', '#5BD845', 700, 'arrow-sm').replace('class="ic"', 'class="ic" style="color:#7EDD66"')
       + '<p class="ch" style="top:73px;color:var(--blue)">§HS§</p>'
       + '<svg class="chart" data-chart="chart-data-3" data-type="stack" data-plot="33,10,522,193" viewBox="0 0 530 230" %s aria-hidden="true"></svg>' % pos(712, 127, 530, 230)
       + '<div class="prog" %s></div>' % pos(712, 378, 515, extra='color:var(--teal);')
       + '<p class="ch" style="top:407px;color:var(--navy)">§HS§</p>'
       + '<svg class="chart" data-chart="chart-data-4" data-type="line" data-plot="33,10,515,184" viewBox="0 0 530 220" %s aria-hidden="true"></svg>' % pos(712, 459, 530, 220))

# ---------- 11 الاتجاهات ----------
S11 = ('<div class="fade" style="height:545px;background:linear-gradient(to bottom,#FFFFFF 40%,#F2F2F2 100%)"></div><div class="band"></div>'
       + co() + ttl('T11')
       + '<svg class="chart" data-chart="chart-data-5" data-type="line" data-plot="38,10,672,301" viewBox="0 0 690 335" %s aria-hidden="true"></svg>' % pos(30, 187, 690, 335)
       + '<div class="lead a" %s><p class="hs">§HS4§</p><p class="tx">§DS1L§</p></div>' % pos(754, 199, 500)
       + '<div class="li" %s><span class="n">01</span><span class="vl"></span><p class="tx">§DT§</p></div>' % pos(752, 337)
       + '<div class="li" %s><span class="n">02</span><span class="vl"></span><p class="tx">§DT§</p></div>' % pos(752, 438)
       + ''.join('<div class="kpi11" %s><p class="big" style="width:%dpx">§%s§</p><p class="hs">§HPB§</p></div>' % (pos(x, 578), w, t)
                 for x, w, t in ((38, 123, 'N185'), (438, 131, 'N53400'), (860, 118, 'N45BD'))))


# ---------- 12 المحرّكات ----------
def nd(x, y, h, cls=''):
    return '<div class="nd %s" %s><p>§DT5§</p></div>' % (cls, pos(x, y, None, h))


def badge(cx, cy, tok):
    return '<div class="badge" %s><span>§%s§</span></div>' % (pos(cx - 39, cy - 39), tok)


S12 = (co() + ttl('T12')
       + ''.join('<div class="colbg" %s><h2>§HHU§</h2></div>' % pos(x, 187) for x in (282, 614, 945))
       + deco('<g fill="none" stroke="#BFBFBF" stroke-width="1.2"><path d="M251 453L312 354M251 453L312 549M546 343H643M546 549L643 491M546 549L643 630'
              'M878 331H975M878 331L975 382M878 481H975M878 630L975 504M878 630L975 591"/></g>'
              '<g fill="#BDBDBD">' + ''.join('<circle cx="%d" cy="%d" r="6.5"/>' % c for c in ((312, 354), (312, 549), (643, 343), (643, 491), (643, 630), (975, 331), (975, 382), (975, 481), (975, 504), (975, 591))) + '</g>')
       + '<div class="nd root" %s><p>§DT5B§</p></div>' % pos(35, 391, None, 124)
       + nd(311, 291, 125) + nd(311, 486, 125) + nd(643, 291, 80) + nd(643, 428, 125) + nd(643, 591, 79, 'k')
       + nd(974, 294, 125) + nd(974, 445, 80, 'k') + nd(974, 551, 80)
       + badge(48, 381, 'B18') + badge(537, 292, 'B8') + badge(537, 486, 'B5') + badge(870, 428, 'B25') + badge(1201, 294, 'B13'))


# ---------- 13 الأدلة النوعية ----------
def qc(cls, x, tok):
    return ('<div class="qc %s" %s><div class="low"></div><div class="top"></div><div class="tail"></div>%s'
            '<p class="hs">§HS2B§</p><p class="tx">§DT§</p><div class="foot"><p class="big">§%s§</p><p class="tx">§DT3§</p></div></div>'
            % (cls, pos(x, 193), ic('quote', 'qm'), tok))


S13 = ('<div class="fade" style="height:535px;background:linear-gradient(to bottom,#FFFFFF 50%,#F2F2F2 100%)"></div>'
       + co() + ttl('T13') + qc('t', 32, 'N700') + qc('b', 426, 'N98') + qc('n', 821, 'N43K'))


# ---------- 14 قوة الأدلة ----------
def nt(cls, x, y, w, h, tok):
    return '<div class="nt %s" %s><p>§%s§</p></div>' % (cls, pos(x, y, w, h), tok)


S14 = (co() + ttl('T14')
       + '<div class="hp" %s>§HHU§</div><div class="hp" %s>§HHU§</div>' % (pos(110, 178, 388, extra='background:var(--teal);'), pos(519, 178, 388, extra='background:var(--blue);'))
       + '<div class="vp" %s><span>§HHU§</span></div><div class="vp" %s><span>§HHU§</span></div>'
       % (pos(50, 224, extra='background:var(--navy);color:#fff;'), pos(50, 466, extra='background:var(--green);color:#111;'))
       + '<div class="qd" %s></div>' % pos(96, 224, 402, 226, 'background:linear-gradient(to bottom,#FFFFFF,#F2F2F2 40%);border-end-end-radius:32px;')
       + '<div class="qd" %s></div>' % pos(519, 224, 388, 226, 'background:linear-gradient(to bottom,#FFFFFF,#CBD9F2);border-end-start-radius:32px;')
       + '<div class="qd" %s></div>' % pos(96, 466, 402, 226, 'background:linear-gradient(to bottom,#D7F8CF,#FFFFFF);border-start-end-radius:32px;')
       + '<div class="qd" %s></div>' % pos(519, 466, 388, 226, 'background:linear-gradient(to bottom,#F2F2F2,#FFFFFF);border-start-start-radius:32px;')
       + nt('t', 130, 256, 160, 86, 'NA') + nt('t', 310, 292, 159, 86, 'NB') + nt('t', 130, 378, 172, 54, 'NC')
       + nt('b', 555, 270, 159, 86, 'NA') + nt('b', 731, 321, 158, 86, 'NB') + nt('b', 542, 378, 172, 54, 'NC')
       + nt('g', 130, 500, 160, 86, 'NA') + nt('g', 310, 536, 159, 86, 'NB')
       + nt('n', 587, 537, 259, 86, 'ND')
       + '<p class="rh">§HPU§</p><div class="prog"></div>'
       + ''.join('<div class="ai" %s>%s<p class="tx">§DT§</p></div>' % (pos(948, y), ic('arrow-sm')) for y in (254, 354, 455, 555)))

# ---------- 15 التوصيات ----------
ROWS15 = [(237, 330, 258), (330, 446, 361), (446, 560, 472), (560, 677, 591)]
S15 = (co() + ttl('T15')
       + ''.join('<div class="rowbg" %s></div>' % pos(0, a, None, b - a) for a, b, _ in ROWS15)
       + '<div class="hp" %s>§EVID§</div>' % pos(35, 193, 310, extra='background:var(--teal);')
       + '<div class="hp" %s>§IMPL§</div>' % pos(375, 193, 386, extra='background:var(--blue);')
       + '<div class="hp" %s>§RACT§</div>' % pos(791, 193, 454, extra='background:var(--green);color:#111;')
       + ''.join(('<div class="rc" %s><span class="n">0%d</span><span class="vl"></span><p class="tx">§DT2§</p></div>' % (pos(42, y + 6), i + 1))
                 + ('<div class="rc" %s>%s<p class="tx">§DT§</p></div>' % (pos(390, y + 4), ic('minus')))
                 + ('<div class="rc" %s>%s<p class="tx">§DT§</p></div>' % (pos(810, y + 4), ic('check')))
                 for i, (_, _, y) in enumerate(ROWS15)))


# ---------- 16 الخطوات ----------
def stp(x, n):
    return ('<div class="stp" %s><p class="sp">§STEP§ %d</p><div class="stem"></div><div class="knot"></div><p class="hs">§HPB§</p>'
            '<p class="tx tx0">§DT2§</p>' % (pos(x, 269), n)
            + ''.join('<div class="bl" %s>%s<p class="tx">§DT6§</p></div>' % (pos(52, y), ic('circ-arrow')) for y in (241, 320))
            + '</div>')


S16 = ('<div class="sky"></div><div class="tl"></div>' + co() + ttl('T16')
       + stp(386, 1) + stp(663, 2) + stp(977, 3)
       + '<div class="pc"><p class="pill">§PRIO§</p>'
       + ''.join('<div class="li" style="top:%dpx"><span class="n">0%d</span><span class="vl"></span><p class="tx">§DT2§</p></div>' % (y, i + 1)
                 for i, y in enumerate((100, 208, 318)))
       + '</div>')

# ---------- 17 أسئلة وأجوبة ----------
S17 = ('<div class="gradbg"></div>'
       + deco(line('M-10 146 L330 146 C365 146 380 135 394 119 C420 90 450 40 478 -5')
              + band('M612 162 C670 130 718 50 765 -10', 30, 'bandR')
              + band('M-10 532 L180 532 C240 532 262 645 322 645 L400 645', 28)
              + line('M-10 690 L140 688 C160 685 175 665 190 640 C222 580 240 515 300 515 L586 515')
              + dot(394, 119, 7) + dot(156, 676, 7) + dot(586, 515, 13))
       + card('inbox', 460, 112) + card('area', 385, 606) + logo(60, 52)
       + '<h1 class="qa">§QA§</h1><p class="q2">§QQ§</p><p class="intro">§INTRO2§</p>'
       + ''.join('<div class="qi" style="top:%dpx"><span class="n">0%d</span><p class="hs">§HP§</p><p class="tx">§DS3§</p></div>' % (y, i + 1)
                 for i, y in enumerate((179, 315, 463)))
       + '<div class="prog" style="top:280px"></div><div class="prog" style="top:420px"></div>')

# ---------- 18 الشكر ----------
S18 = ('<div class="gradbg"></div>'
       + deco(band('M755 20 L755 330 C755 420 532 470 532 560 L532 740', 50, 'bandV')
              + line('M532 -5 L532 72') + line('M532 154 C532 230 640 270 725 328 C745 345 752 370 752 420 L752 725')
              + line('M643 -5 L643 330 C643 420 700 430 760 470 C830 515 862 540 862 600 L862 725')
              + dot(532, 28, 7) + dot(725, 328, 14) + dot(751, 544, 7))
       + card('search', 455, 70) + card('org', 636, 572)
       + '<h1 class="ty"><span class="g">§TY§</span><br><span class="w">§CWU§</span></h1><p class="intro">§INTRO2§</p>'
       + logo(52, 580)
       + ''.join('<div class="ci" style="top:%dpx">%s<div class="prog"></div><p class="hs">§%s§</p><p class="tx">§DT7§</p></div>' % (y, ic(i), t)
                 for y, i, t in ((80, 'mail', 'EML'), (290, 'globe', 'WEB'), (493, 'phone', 'CNT'))))

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18]


def num(v):
    """رقم بإشارة مرتفعة: v مثل '+|18.5%'؛ في العربية داخل bdi."""
    sg, n = v.split('|')
    h = '<sup>%s</sup>%s' % (sg, n)
    return {'en': h, 'ar': '<bdi dir="ltr">%s</bdi>' % h}


NUMS = {'N185': '+|18.5%', 'N700': '+|700', 'N85B': '+|8.5%', 'N185B': '+|18.5%', 'N75B': '+|7.5%', 'N85': '+|8.5%',
        'N45B': '$|4.5B', 'N85BB': '$|8.5B', 'N300': '-|300', 'N5K': '+|5K', 'N53400': '+|53400', 'N45BD': '+|$4.5B',
        'B18': '+|18%', 'B8': '+|8%', 'B5': '+|5%', 'B25': '+|25%', 'B13': '+|1.3%', 'N98': '+|98%', 'N43K': '+|4.3K'}

STR = {
    'en': {
        'CO': 'YOUR COMPANY NAME HERE', 'LOGO': 'YOUR COMPANY<br>LOGO HERE',
        'C1A': 'EVIDENCE-BASED', 'C1B': 'INSIGHTS', 'C1S': 'PRESENTATION TEMPLATE',
        'TOC': 'TABLE OF<br>CONTENTS', 'INTRO': 'Insert your heading statement here.<br>A brief statement about your topic.',
        'HP': 'Heading Placeholder', 'TT3': 'TOPIC TITLE<br>PLACEHOLER',
        'T4': '<b>EXECUTIVE SUMMARY</b> <span>SLIDE</span>', 'T5': '<b>RESEARCH QUESTION &amp; OBJECTIVES</b> <span>SLIDE</span>',
        'T6': '<b>METHODOLOGY &amp; DATA SOURCES</b> <span>SLIDE</span>', 'T7': '<b>EVIDENCE LANDSCAPE</b> <span>SLIDE</span>',
        'T8': '<b>KEY FINDINGS OVERVIEW</b> <span>SLIDE</span>', 'T9': '<b>FINDING DEEP DIVE</b> <span>SLIDE</span>',
        'T10': '<b>COMPARATIVE</b><br><b>ANALYSIS</b> <span>SLIDE</span>', 'T11': '<b>TREND ANALYSIS</b> <span>SLIDE</span>',
        'T12': '<b>DRIVERS &amp; CONTRIBUTING FACTORS</b> <span>SLIDE</span>', 'T13': '<b>QUALITATIVE EVIDENCE</b> <span>SLIDE</span>',
        'T14': '<b>EVIDENCE STRENGTH &amp; LIMITATIONS</b> <span>SLIDE</span>', 'T15': '<b>IMPLICATIONS &amp; RECOMMENDATIONS</b> <span>SLIDE</span>',
        'T16': '<b>PRIORITIES &amp; NEXT STEPS</b> <span>SLIDE</span>',
        'FIND': 'FINDINGS', 'EVID': 'EVIDENCE', 'IMPL': 'IMPLICATIONS', 'RACT': 'RECOMMENDED&nbsp; ACTIONS',
        'HS': 'Heading statement&nbsp; here', 'DT': 'Insert your desired text here.<br>This is a sample text.',
        'RQ': 'Insert your research<br>question here.',
        'HP2': 'Heading<br>Placeholder', 'DT2': 'Insert your desired text<br>here. This is a sample text.', 'DT3': 'Insert your<br>desired text here.',
        'DT4': 'Insert your desired<br>text here. This is a<br>sample text.', 'HS2': 'Insert your<br>heading<br>statement here.',
        'HS2B': 'Insert your heading<br>statement here.', 'HHS': 'HEADING HERE',
        'HS3': 'Insert your heading<br>statement&nbsp; here. A brief<br>statement&nbsp; about your topic.',
        'DS1': 'Insert your desired statement here.<br>This is a sample text.',
        'HS4': 'Insert your heading statement&nbsp; here.<br>A brief statement&nbsp; about your topic.',
        'DS2': 'Insert your desired statement here. This is a sample text.',
        'DS1L': 'Insert your desired statement here. This is a sample text.',
        'HS5': 'Insert your heading statement here. A brief<br>statement about your topic.',
        'THEN': 'THEN...', 'NOW': 'NOW.', 'TXH': 'Insert your text here',
        'HPB': 'Heading<br>Placeholder', 'HHU': 'HEADING HERE', 'DT5': 'Insert your desired text here.', 'DT5B': 'Insert your<br>desired text here.',
        'NA': 'Insert your desired<br>text here.', 'NB': 'Insert your desired<br>statement here.', 'NC': 'This is a sample text.',
        'ND': 'Insert your desired text here.<br>This is a sample text.', 'HPU': 'HEADING PLACEHOLDER',
        'STEP': 'STEP', 'DT6': 'Insert your desired<br>statement here.', 'PRIO': 'PRIORITIES',
        'QA': 'Q&amp;A', 'QQ': 'DO YOU HAVE ANY QUESTIONS?', 'INTRO2': 'Insert your desired&nbsp; text here. This is a sample text.<br>A brief statement about your topic.',
        'DS3': 'Insert your desired text here. This is a sample text.',
        'TY': 'Thank You', 'CWU': 'Connect With Us', 'EML': 'EMAIL', 'WEB': 'WEBSITE', 'CNT': 'CONTACT', 'DT7': 'Insert your desired text here.',
    },
    'ar': {
        'CO': 'اسم شركتك هنا', 'LOGO': 'شعار<br>شركتك هنا',
        'C1A': 'رؤى قائمة على', 'C1B': 'الأدلة', 'C1S': 'قالب عرض تقديمي',
        'TOC': 'جدول<br>المحتويات', 'INTRO': 'أدخل عبارة العنوان هنا.<br>عبارة موجزة عن موضوعك.',
        'HP': 'عنوان نائب', 'TT3': 'عنوان الموضوع<br>النائب',
        'T4': '<span>شريحة</span> <b>الملخص التنفيذي</b>', 'T5': '<span>شريحة</span> <b>سؤال البحث وأهدافه</b>',
        'T6': '<span>شريحة</span> <b>المنهجية ومصادر البيانات</b>', 'T7': '<span>شريحة</span> <b>مشهد الأدلة</b>',
        'T8': '<span>شريحة</span> <b>نظرة عامة على النتائج الرئيسية</b>', 'T9': '<span>شريحة</span> <b>التعمق في النتيجة</b>',
        'T10': '<span>شريحة</span> <b>التحليل</b><br><b>المقارن</b>', 'T11': '<span>شريحة</span> <b>تحليل الاتجاهات</b>',
        'T12': '<span>شريحة</span> <b>المحرّكات والعوامل المساهمة</b>', 'T13': '<span>شريحة</span> <b>الأدلة النوعية</b>',
        'T14': '<span>شريحة</span> <b>قوة الأدلة وحدودها</b>', 'T15': '<span>شريحة</span> <b>الدلالات والتوصيات</b>',
        'T16': '<span>شريحة</span> <b>الأولويات والخطوات التالية</b>',
        'FIND': 'النتائج', 'EVID': 'الأدلة', 'IMPL': 'الدلالات', 'RACT': 'الإجراءات الموصى بها',
        'HS': 'عبارة العنوان هنا', 'DT': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'RQ': 'أدخل سؤال<br>البحث هنا.',
        'HP2': 'عنوان<br>نائب', 'DT2': 'أدخل النص المطلوب<br>هنا. هذا نص توضيحي.', 'DT3': 'أدخل النص<br>المطلوب هنا.',
        'DT4': 'أدخل النص المطلوب<br>هنا. هذا نص<br>توضيحي.', 'HS2': 'أدخل<br>عبارة العنوان<br>هنا.',
        'HS2B': 'أدخل عبارة العنوان<br>هنا.', 'HHS': 'العنوان هنا',
        'HS3': 'أدخل عبارة العنوان<br>هنا. عبارة موجزة<br>عن موضوعك.',
        'DS1': 'أدخل العبارة المطلوبة هنا.<br>هذا نص توضيحي.',
        'HS4': 'أدخل عبارة العنوان هنا.<br>عبارة موجزة عن موضوعك.',
        'DS2': 'أدخل العبارة المطلوبة هنا. هذا نص توضيحي.',
        'DS1L': 'أدخل العبارة المطلوبة هنا. هذا نص توضيحي.',
        'HS5': 'أدخل عبارة العنوان هنا. عبارة موجزة<br>عن موضوعك.',
        'THEN': 'سابقًا...', 'NOW': 'الآن.', 'TXH': 'أدخل النص هنا',
        'HPB': 'عنوان<br>نائب', 'HHU': 'العنوان هنا', 'DT5': 'أدخل النص المطلوب هنا.', 'DT5B': 'أدخل النص<br>المطلوب هنا.',
        'NA': 'أدخل النص المطلوب<br>هنا.', 'NB': 'أدخل العبارة<br>المطلوبة هنا.', 'NC': 'هذا نص توضيحي.',
        'ND': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.', 'HPU': 'عنوان نائب',
        'STEP': 'الخطوة', 'DT6': 'أدخل العبارة<br>المطلوبة هنا.', 'PRIO': 'الأولويات',
        'QA': 'أسئلة وأجوبة', 'QQ': 'هل لديكم أي أسئلة؟', 'INTRO2': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'DS3': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'TY': 'شكرًا لكم', 'CWU': 'تواصلوا معنا', 'EML': 'البريد الإلكتروني', 'WEB': 'الموقع الإلكتروني', 'CNT': 'التواصل', 'DT7': 'أدخل النص المطلوب هنا.',
    },
}
for _k, _v in NUMS.items():
    _n = num(_v)
    STR['en'][_k] = _n['en']; STR['ar'][_k] = _n['ar']

# بيانات الرسوم: ثلاث سلاسل (فيروزي، أزرق، كحلي) بأربع فئات
_SERIES = lambda: [{'name': 'Series 1', 'color': '#4AA0A3', 'values': [4.3, 2.5, 3.5, 4.5]},
                   {'name': 'Series 2', 'color': '#2451A4', 'values': [2.4, 4.4, 1.8, 2.8]},
                   {'name': 'Series 3', 'color': '#1C2F65', 'values': [2, 2, 3, 5]}]


def _cd(mx, step):
    return {'en': {'categories': ['Item 1', 'Item 2', 'Item 3', 'Item 4'], 'max': mx, 'step': step, 'series': _SERIES()},
            'ar': {'categories': ['البند 1', 'البند 2', 'البند 3', 'البند 4'], 'max': mx, 'step': step,
                   'series': [dict(s, name='السلسلة %d' % (i + 1)) for i, s in enumerate(_SERIES())]}}


JSON_BLOCKS = {'chart-data': _cd(6, 2), 'chart-data-2': _cd(14, 2), 'chart-data-3': _cd(16, 4), 'chart-data-4': _cd(6, 2), 'chart-data-5': _cd(6, 2)}

EXTRA_SCRIPT = """  // ----- الرسوم: خطّي (line) أو أعمدة مكدّسة (stack) من كتل chart-data*؛ الفئة الأولى في جهة البداية -----
  var NS = 'http://www.w3.org/2000/svg';
  function el(t, a, p) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  Array.prototype.forEach.call(document.querySelectorAll('svg.chart[data-chart]'), function (svg) {
    var blk = document.getElementById(svg.getAttribute('data-chart')); if (!blk) return;
    var d = JSON.parse(blk.textContent), vb = svg.viewBox.baseVal, W = vb.width;
    var pl = svg.getAttribute('data-plot').split(',').map(Number), x0 = pl[0], y0 = pl[1], x1 = pl[2], y1 = pl[3];
    var X = function (x) { return RTL ? W - x : x; };
    var Y = function (v) { return y1 - (v / d.max) * (y1 - y0); };
    var n = d.categories.length, cw = (x1 - x0) / n;
    for (var v = 0; v <= d.max; v += d.step) {
      el('line', { x1: X(x0), x2: X(x1), y1: Y(v), y2: Y(v), stroke: '#D9D9D9', 'stroke-width': 1 }, svg);
      var t = el('text', { x: X(x0 - 14), y: Y(v) + 5, 'text-anchor': RTL ? 'start' : 'end' }, svg); t.textContent = v;
    }
    d.categories.forEach(function (c, i) { var t = el('text', { x: X(x0 + cw * (i + .5)), y: y1 + 28, 'text-anchor': 'middle' }, svg); t.textContent = c; });
    if (svg.getAttribute('data-type') === 'stack') {
      var bw = Math.min(58, cw * .45);
      d.categories.forEach(function (c, i) {
        var acc = 0, cx = x0 + cw * (i + .5);
        d.series.forEach(function (s) { var v = s.values[i]; el('rect', { x: X(cx) - bw / 2, y: Y(acc + v), width: bw, height: Y(acc) - Y(acc + v), fill: s.color }, svg); acc += v; });
      });
    } else {
      d.series.forEach(function (s) {
        var pts = s.values.map(function (v, i) { return X(x0 + cw * (i + .5)) + ',' + Y(v); });
        el('polyline', { points: pts.join(' '), fill: 'none', stroke: s.color, 'stroke-width': 2.6 }, svg);
        s.values.forEach(function (v, i) { el('circle', { cx: X(x0 + cw * (i + .5)), cy: Y(v), r: 6.5, fill: s.color }, svg); });
      });
    }
  });
"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🔎',
    'name': 'رؤى قائمة على الأدلة', 'nameEn': 'Evidence-Based Insights',
    'description': '18 شريحة: غلاف، محتويات، ملخص تنفيذي، منهجية، نتائج برسوم، مقارنة، اتجاهات، توصيات، خطوات، أسئلة وشكر',
    'descriptionEn': '18 slides: cover, contents, summary, methodology, charted findings, comparison, trends, recommendations, Q&A',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'فاصل القسم', 'titleEn': 'Section Divider'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'سؤال البحث والأهداف', 'titleEn': 'Research Question & Objectives'},
        {'title': 'المنهجية ومصادر البيانات', 'titleEn': 'Methodology & Data Sources', 'needsData': True},
        {'title': 'مشهد الأدلة', 'titleEn': 'Evidence Landscape', 'needsData': True},
        {'title': 'نظرة عامة على النتائج الرئيسية (رسم)', 'titleEn': 'Key Findings Overview (chart)', 'needsData': True},
        {'title': 'التعمق في النتيجة (رسم)', 'titleEn': 'Finding Deep Dive (chart)', 'needsData': True},
        {'title': 'التحليل المقارن (رسمان)', 'titleEn': 'Comparative Analysis (charts)', 'needsData': True},
        {'title': 'تحليل الاتجاهات (رسم)', 'titleEn': 'Trend Analysis (chart)', 'needsData': True},
        {'title': 'المحرّكات والعوامل المساهمة', 'titleEn': 'Drivers & Contributing Factors', 'needsData': True},
        {'title': 'الأدلة النوعية', 'titleEn': 'Qualitative Evidence', 'needsData': True},
        {'title': 'قوة الأدلة وحدودها', 'titleEn': 'Evidence Strength & Limitations'},
        {'title': 'الدلالات والتوصيات', 'titleEn': 'Implications & Recommendations'},
        {'title': 'الأولويات والخطوات التالية', 'titleEn': 'Priorities & Next Steps'},
        {'title': 'أسئلة وأجوبة', 'titleEn': 'Q&A'},
        {'title': 'شكر وتواصل', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ '
              'أرقام الرسوم في كتل JSON بالمعرّفات chart-data وchart-data-2 حتى chart-data-5 (فئات وسلاسل بقيمها، والحد الأعلى والخطوة)، '
              'والشبكة والبطاقات البيضاء في الشرائح الملوّنة زخرفة SVG ثابتة.'),
}
