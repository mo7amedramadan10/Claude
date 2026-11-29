# -*- coding: utf-8 -*-
# نموذج «عرض الشركة الفاتح»: ثماني شرائح بخلفية بيضاء ومساحات رمادية فاتحة ولمسات برتقالية متدرجة:
# غلاف بصورة، نبذة عنا، تحليل سوات، الخدمات، تدفق العملية، الخط الزمني، الفريق، شكرًا.
KEY = 'sl-light-company-presentation'
TITLE = {'ar': 'عرض الشركة الفاتح', 'en': 'Light Company Presentation'}
COMMENT = 'نموذج «عرض الشركة الفاتح»: خلفية بيضاء، مساحات رمادية فاتحة، بطاقات بتدرّج قطري برتقالي، دوائر أيقونات برتقالية بإطار أبيض، شارات أرقام بظل طويل، ولوحات برتقالية عمودية. --gdir اتجاه تدرّج البطاقات و--pdir اتجاه تدرّج اللوحات، وكلاهما ينعكس في العربية.'
VARS = ('--ink: #0D0E20; --ink-2: #262626; --accent: #FF5A00; --orange: #FF5C01; --orange-d: #BF4400; '
        '--gray: #F2F2F2; --muted: #969696; --bg: #FFFFFF; --gdir: to bottom right; --rdir: to top left; --pdir: 195deg;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/' + KEY + '/assets/'


def sv(body, sw='1'):
    """أيقونة خطية بيضاء بإطار 24×24."""
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">%s</svg>' % (sw, body))


IC = {
    'team': sv('<circle cx="12" cy="10.2" r="2.1"/><circle cx="6" cy="7.4" r="2.1"/><circle cx="18" cy="7.4" r="2.1"/>'
               '<path d="M2.3 15.3c.3-2.6 1.8-4 3.7-4 1 0 1.8.3 2.4.9M21.7 15.3c-.3-2.6-1.8-4-3.7-4-1 0-1.8.3-2.4.9"/>'
               '<path d="M7.6 18.2c.3-2.7 2.1-4.1 4.4-4.1s4.1 1.4 4.4 4.1z"/>'),
    'person': sv('<circle cx="12" cy="7.6" r="3.6"/><path d="M4.2 20.3c.4-4.3 3.6-6.6 7.8-6.6s7.4 2.3 7.8 6.6z"/>'),
    'chair': sv('<rect x="8" y="2.6" width="8" height="9.4" rx="2.2"/><path d="M6.2 9.2v3.6c0 .8.6 1.4 1.4 1.4h8.8c.8 0 1.4-.6 1.4-1.4V9.2'
                'M12 14.2v3.4M7.4 17.6h9.2M7.4 17.6v1.6M16.6 17.6v1.6M12 17.6v2"/><circle cx="7.4" cy="20.4" r=".9"/>'
                '<circle cx="16.6" cy="20.4" r=".9"/><circle cx="12" cy="20.8" r=".9"/>'),
    'gate': sv('<path d="M2.6 5.4h18.8M2.6 18.6h18.8M4.4 5.4v13.2M19.6 5.4v13.2M8.2 5.4v13.2M15.8 5.4v13.2"/>'
               '<path d="M8.2 9.6c1.4-.6 2.4-.4 3.8 0s2.4.6 3.8 0M8.2 14.4c1.4-.6 2.4-.4 3.8 0s2.4.6 3.8 0"/>'
               '<rect x="10.6" y="10.4" width="2.8" height="3.2" rx=".5"/><path d="M11.3 10.4V9.6a.7.7 0 0 1 1.4 0v.8"/>'),
    'gear': sv('<circle cx="12" cy="12" r="3.1"/><path d="M10.3 2.8h3.4l.5 2.4c.6.2 1.2.5 1.7.9l2.3-.8 1.7 2.9-1.8 1.6c.1.7.1 1.3 0 2'
               'l1.8 1.6-1.7 2.9-2.3-.8c-.5.4-1.1.7-1.7.9l-.5 2.4h-3.4l-.5-2.4a7 7 0 0 1-1.7-.9l-2.3.8-1.7-2.9 1.8-1.6a6 6 0 0 1 0-2'
               'L3.9 8.2l1.7-2.9 2.3.8c.5-.4 1.1-.7 1.7-.9z"/>'),
    'server': sv('<rect x="5" y="2.8" width="14" height="4.4" rx=".7"/><rect x="5" y="7.2" width="14" height="4.4" rx=".7"/>'
                 '<rect x="5" y="11.6" width="14" height="4.4" rx=".7"/><path d="M7.2 5h.01M9 5h.01M7.2 9.4h.01M9 9.4h.01M7.2 13.8h.01M9 13.8h.01'
                 'M12 16v2.4M3 20.4h7.4M13.6 20.4H21"/><rect x="10.4" y="18.4" width="3.2" height="3.2" rx=".4"/>'),
    'monitor': sv('<rect x="2.6" y="3.6" width="18.8" height="13" rx=".8"/><rect x="4.2" y="5.2" width="15.6" height="9.8"/>'
                  '<path d="M10.4 16.6v3M13.6 16.6v3M7.6 19.8h8.8"/>'),
    'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 12.4l4 3.8 8-8.4"/></svg>',
}

# شعار عام محايد بدل شعار الناشر: حلقة مربعة مدوّرة
MARK = ('<svg class="mk" viewBox="0 0 40 40" aria-hidden="true">'
        '<rect x="5.5" y="5.5" width="29" height="29" rx="10" fill="none" stroke="currentColor" stroke-width="7"/></svg>')


def foot(n):
    return '<p class="ft">§FT§</p><span class="pg">%d</span>' % n


def ttl(k):
    return '<h1 class="ttl">§%s§</h1>' % k


def img(name, cls, alt, style=''):
    st = ' style="%s"' % style if style else ''
    return '<img class="%s" src="%s%s.jpg" alt="%s"%s>' % (cls, A, name, alt, st)


# ---------- 1) الغلاف ----------
S1 = ('\n    <span class="cv-gray"></span><span class="logo lg1">' + MARK + '</span>'
      + '<svg class="cv-shape" viewBox="1150 100 130 620" preserveAspectRatio="none" aria-hidden="true">'
        '<polygon points="1177,104 1280,532 1280,720 1150,720" fill="url(#gv)"/></svg>'
      + img('cover-office', 'cv-photo', '§ALT1§')
      + '<h1 class="cv-t"><span class="w">§C1A§</span><span class="o">§C1B§</span></h1><p class="cv-s">§C1C§</p>\n  ')


# ---------- 2) نبذة عنا ----------
def ck(n, top):
    return ('<div class="ckc" style="top:%dpx"><h3>§AH%d§</h3><p>§AP%d§</p></div>'
            '<span class="ckb" style="top:%dpx">%s</span>' % (top, n, n, top + 44, IC['check']))


S2 = ('\n    <span class="panel-w"></span>' + img('about-office', 'ab-photo', '§ALT2§') + ttl('T2')
      + '<p class="lead ab-lead">§AB§</p>' + ck(1, 310) + ck(2, 465) + foot(2) + '\n  ')


# ---------- 3) تحليل سوات ----------
def sw(n, letter, icon, top, end):
    side = 'inset-inline-end:64px' if end else 'inset-inline-start:64px'
    circ = 'inset-inline-end:%dpx' % (1280 - 858) if end else 'inset-inline-start:422px'
    return ('<div class="sw sw%s" style="top:%dpx;%s"><h2>§SH%d§</h2><p>§SP%d§</p><span class="lt">%s</span></div>'
            '<span class="sc" style="top:%dpx;%s">%s</span>' % (' e' if end else '', top, side, n, n, letter, top + 67, circ, IC[icon]))


S3 = ('\n    <span class="sw-gray"></span>' + ttl('T3') + sw(1, 'S', 'team', 135, False) + sw(2, 'W', 'person', 135, True)
      + sw(3, 'O', 'chair', 391, False) + sw(4, 'T', 'gate', 391, True)
      + '<p class="sw-c">§SC§</p><p class="sw-cp">§SCP§</p>' + foot(3) + '\n  ')


# ---------- 4) الخدمات ----------
def sv_card(n, x, icon):
    return ('<div class="svc" style="inset-inline-start:%dpx"><h2>§VH%d§</h2><p>§VP%d§</p></div>'
            '<span class="svb" style="inset-inline-start:%dpx">%s</span>' % (x, n, n, x + 91, IC[icon]))


S4 = ('\n    <span class="sv-gray"></span>' + ttl('T4') + sv_card(1, 64, 'team') + sv_card(2, 356, 'gear')
      + sv_card(3, 648, 'server') + sv_card(4, 940, 'monitor') + foot(4) + '\n  ')


# ---------- 5) تدفق العملية الأفقي ----------
def badge(x, y, w=102, h=94):
    """شارة رقم مربعة مدوّرة بظل طويل قطري (رسم فقط؛ الرقم نص HTML فوقها)."""
    return ('<polygon points="%d,%d %d,%d %d,%d" fill="url(#gs)"/>' % (x + w - 3, y + 6, x + w + 56, y + h - 2, x + w - 3, y + h - 2)
            + '<rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="url(#gb)" stroke="#FF5A00" stroke-width="2.6"/>' % (x + 1.3, y + 1.3, w - 2.6, h - 2.6))


def box_up(dx):   # الإطار العلوي المفتوح من الزاوية السفلية (1 و3)
    return ('<path d="M%d,338 V230 A40,40 0 0 0 %d,190 H%d A40,40 0 0 0 %d,230 V385 A40,40 0 0 0 %d,425 H%d" />'
            % (380 + dx, 340 + dx, 104 + dx, 64 + dx, 104 + dx, 285 + dx))


def box_dn(dx):   # الإطار السفلي المفتوح من الزاوية العلوية (2 و4)
    return ('<path d="M%d,360 H348 A40,40 0 0 0 308,400 V556 A40,40 0 0 0 348,596 H584 A40,40 0 0 0 624,556 V448" transform="translate(%d 0)"/>'
            % (420, dx))


S5_SVG = ('<svg class="flow" viewBox="0 0 1280 720" aria-hidden="true"><g fill="none" stroke="#FF5A00" stroke-width="4.6" stroke-linecap="butt">'
          + box_up(0) + box_dn(0) + box_up(488)
          + '<rect x="796.3" y="360.3" width="315.4" height="235.4" rx="40"/>'
          + '<polyline points="453,222 478,247 453,272" stroke-width="4.2"/><polyline points="697,487 721,510 697,533" stroke-width="4.2"/></g>'
          + badge(171, 142) + badge(415, 313) + badge(659, 142) + badge(903, 313) + '</svg>')


def num(n, x, y, w=102, h=94):
    return '<span class="num" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"><bdi>%02d</bdi></span>' % (y, x, w, h, n)


def fl(n, x, y):
    return '<div class="fl" style="top:%dpx;inset-inline-start:%dpx"><h2>§FH%d§</h2><p>§FP%d§</p></div>' % (y, x, n, n)


S5 = ('\n    <span class="bar"></span>' + ttl('T5') + S5_SVG
      + num(1, 171, 142) + num(2, 415, 313) + num(3, 659, 142) + num(4, 903, 313)
      + fl(1, 97, 290) + fl(2, 344, 467) + fl(3, 584, 290) + fl(4, 831, 467) + foot(5) + '\n  ')

# ---------- 6) الخط الزمني ----------
TL_X = [113, 364, 630, 897]
S6_SVG = ('<svg class="flow" viewBox="0 0 1280 720" aria-hidden="true"><g fill="none" stroke="#FF5A00" stroke-width="4">'
          '<path d="M74,349 H1101"/><polyline points="1078,326 1101,349 1078,372"/></g>'
          + ''.join(badge(x, 302, 103, 93) for x in TL_X) + '</svg>')
S6 = ('\n    <span class="bar"></span>' + ttl('T6') + S6_SVG
      + ''.join(num(i + 1, x, 302, 103, 93) for i, x in enumerate(TL_X))
      + ''.join('<div class="tl" style="inset-inline-start:%dpx"><h2>§TH%d§</h2><p>§TP%d§</p></div>' % (x, i + 1, i + 1)
                for i, x in enumerate([117, 362, 631, 899])) + foot(6) + '\n  ')


# ---------- 7) الفريق ----------
def member(n, px, pw, top, ph, cx):
    return (img('team-%d' % n, 'tm-photo', '§ALT7_%d§' % n, 'top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx' % (top, px, pw, ph))
            + '<div class="tm" style="inset-inline-start:%dpx"><h2>§MR%d§</h2><p>§MN%d§</p></div>' % (cx, n, n))


S7 = ('\n    <span class="tm-block"></span>' + ttl('T7') + '<p class="lead tm-lead">§TMP§</p>'
      + member(1, 400, 216, 180, 338, 334) + member(2, 683, 232, 190, 328, 634) + member(3, 1005, 215, 190, 328, 935)
      + foot(7) + '\n  ')

# ---------- 8) شكرًا ----------
S8 = ('\n    <span class="ty-block"></span><span class="ty-bar"></span><span class="ty-card"></span>'
      + '<span class="logo lg8">' + MARK + '<span>§LOGO§</span></span>' + img('thanks-office', 'ty-photo', '§ALT8§')
      + '<h1 class="ty-t"><span>§TY1§</span><span>§TY2§</span></h1><p class="ty-p">§TYP§</p>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8]

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="gv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF5A00"/><stop offset=".5" stop-color="#FFA46C"/><stop offset="1" stop-color="#FDEEE4"/></linearGradient>'
               '<linearGradient id="gb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF5E04"/><stop offset=".45" stop-color="#DA4E00"/><stop offset="1" stop-color="#7E2A00"/></linearGradient>'
               '<linearGradient id="gs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF7A30" stop-opacity=".75"/><stop offset=".85" stop-color="#FF8A45" stop-opacity="0"/></linearGradient>'
               '</defs>')

STYLE = """  /* عام */
  .frame { color: var(--ink); }
  .frame h1, .frame h2, .frame h3, .frame p { margin: 0; }
  .ttl { position: absolute; top: 39px; inset-inline-start: 64px; font-size: 46px; font-weight: 700; line-height: 1.2; color: var(--ink); letter-spacing: 0; white-space: nowrap; }
  .ttl em, .cv-t .o { font-style: normal; color: var(--accent); }
  html[lang="ar"] .ttl { letter-spacing: 0; font-weight: 800; }
  .ft { position: absolute; top: 657px; inset-inline-start: 64px; font-size: 14.5px; letter-spacing: 4.5px; color: var(--muted); white-space: nowrap; }
  html[lang="ar"] .ft { letter-spacing: 0; word-spacing: 6px; font-size: 17px; top: 654px; }
  .pg { position: absolute; top: 643px; inset-inline-end: 64px; font-size: 38px; font-weight: 700; color: var(--accent); line-height: 1.2; }
  .lead { position: absolute; font-size: 18px; line-height: 25px; color: var(--ink-2); }
  .logo { position: absolute; display: flex; align-items: center; gap: 6px; }
  .logo .mk { flex: none; }
  html[dir="rtl"] { --gdir: to bottom left; --rdir: to top right; --pdir: 165deg; }
  .bar { position: absolute; top: 0; inset-inline-end: 0; width: 111px; height: 720px; background: linear-gradient(var(--pdir), #FF5C01 0%, #E35000 45%, #BF4400 100%); }
  /* الدائرة البرتقالية بإطار أبيض (أيقونات سوات والخدمات وعلامة الصح) */
  .sc, .svb, .ckb { position: absolute; border-radius: 50%; display: grid; place-items: center; color: #fff;
        background: linear-gradient(var(--gdir), #FF5E04 15%, #E65200 45%, #8E2F00); border: 3px solid #fff; box-shadow: 0 0 0 1px rgb(0 0 0 / .06); }

  /* 1) الغلاف */
  .cv-gray { position: absolute; top: 0; inset-inline-start: 323px; width: 665px; height: 229px; background: var(--gray); border-end-start-radius: 40px; }
  .lg1 { top: 64px; inset-inline-start: 66px; color: #000; }
  .lg1 .mk { width: 78px; height: 84px; }
  .cv-photo { position: absolute; top: 83px; inset-inline-start: 617px; width: 560px; height: 637px; object-fit: cover; border-radius: 20px 20px 0 0; }
  .cv-shape { position: absolute; top: 100px; inset-inline-start: 1150px; width: 130px; height: 620px; }
  html[dir="rtl"] .cv-shape { transform: scaleX(-1); }
  .cv-t { position: absolute; top: 373px; inset-inline-start: 64px; font-size: 61px; font-weight: 700; line-height: 78px; letter-spacing: 0; color: var(--ink); }
  .cv-t span { display: block; white-space: nowrap; }
  html[lang="ar"] .cv-t { font-weight: 800; letter-spacing: 0; line-height: 90px; top: 360px; font-size: 66px; }
  .cv-s { position: absolute; top: 551px; inset-inline-start: 66px; font-size: 24px; letter-spacing: 7.6px; color: var(--ink-2); white-space: nowrap; }
  html[lang="ar"] .cv-s { letter-spacing: 0; word-spacing: 8px; font-size: 28px; top: 546px; }

  /* 2) نبذة عنا */
  .s2 .panel-w { position: absolute; top: 0; inset-inline-end: 0; width: 353px; height: 720px; background: linear-gradient(var(--pdir), #FF5C01 0%, #E35000 40%, #BF4400 100%); }
  .s2 .ttl { top: 86px; }
  html[lang="en"] .frame p:not(.ft):not(.cv-s) { letter-spacing: -.2px; }
  .ab-photo { position: absolute; top: 95px; inset-inline-start: 678px; width: 499px; height: 530px; object-fit: cover; border-radius: 17px; }
  .ab-lead { top: 160px; inset-inline-start: 64px; width: 560px; }
  .ckc { position: absolute; inset-inline-start: 96px; width: 537px; height: 135px; border-radius: 22px; color: #fff; background: linear-gradient(var(--gdir), #FF5C01, #C04300); padding-inline-start: 68px; padding-top: 25px; }
  .ckc h3 { font-size: 22px; font-weight: 700; line-height: 30px; margin-bottom: 7px; }
  .ckc p { font-size: 18px; line-height: 24px; max-width: 380px; }
  .ckb { inset-inline-start: 72px; width: 47px; height: 47px; border: 1.5px solid #FFB58A; box-shadow: 0 1px 3px rgb(0 0 0 / .2); }
  .ckb svg { width: 28px; height: 28px; }

  /* 3) تحليل سوات */
  .sw-gray { position: absolute; top: 135px; inset-inline-start: 405px; width: 480px; height: 497px; background: var(--gray); }
  .sw { position: absolute; width: 411px; height: 241px; border-radius: 30px; color: #fff; background: linear-gradient(var(--gdir), #FF5C01, #C04300); padding-inline-start: 37px; padding-top: 26px; overflow: hidden; }
  .sw.e { padding-inline-start: 66px; }
  .sw h2 { font-size: 29px; font-weight: 700; line-height: 38px; margin-bottom: 6px; }
  .sw p { font-size: 18px; line-height: 23px; max-width: 235px; }
  .sw .lt { position: absolute; bottom: -2px; inset-inline-end: 18px; font-size: 150px; font-weight: 800; line-height: 1; color: rgb(255 255 255 / .1); font-family: 'Open Sans', 'Segoe UI', Arial, sans-serif; }
  .sc { width: 106px; height: 106px; }
  .sc svg { width: 58px; height: 58px; stroke-width: .85; }
  .sw-c { position: absolute; top: 300px; inset-inline-start: 490px; width: 300px; text-align: center; font-size: 78px; font-weight: 800; line-height: 90px; letter-spacing: -1px; color: var(--ink); }
  html[lang="ar"] .sw-c { letter-spacing: 0; }
  .sw-cp { position: absolute; top: 404px; inset-inline-start: 520px; width: 240px; text-align: center; font-size: 20px; line-height: 25.5px; color: var(--ink-2); }

  /* 4) الخدمات */
  .sv-gray { position: absolute; top: 0; inset-inline-end: 0; width: 558px; height: 407px; background: var(--gray); }
  .svc { position: absolute; top: 226px; width: 277px; height: 341px; border-radius: 24px; color: #fff; background: linear-gradient(var(--rdir), #FF5A00, #C24400); text-align: center; padding: 81px 14px 0; }
  .svc h2 { font-size: 26px; font-weight: 700; line-height: 34px; margin-bottom: 11px; }
  .svc p { font-size: 18px; line-height: 23px; }
  .svb { top: 177px; width: 95px; height: 95px; }
  .svb svg { width: 50px; height: 50px; stroke-width: .9; }

  /* 5) و6) تدفق العملية والخط الزمني */
  .flow { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .flow { transform: scaleX(-1); }
  .num { position: absolute; display: grid; place-items: center; font-size: 40px; font-weight: 700; color: #fff; }
  .fl { position: absolute; width: 250px; }
  .fl h2, .tl h2 { font-size: 24px; font-weight: 700; line-height: 32px; margin-bottom: 11px; color: #252525; }
  .fl p, .tl p { font-size: 18px; line-height: 23px; color: var(--ink-2); }
  .tl { position: absolute; top: 429px; width: 210px; }

  /* 7) الفريق */
  .tm-block { position: absolute; top: 0; inset-inline-start: 0; width: 814px; height: 405px; background: var(--orange); }
  .s7 .ttl { color: #fff; }
  .tm-lead { top: 128px; inset-inline-start: 64px; width: 385px; color: #fff; }
  .tm-photo { position: absolute; object-fit: cover; }
  /* صور الفريق تُعكس في العربية لتطابق خلفيتها البرتقالية/البيضاء الكتلة المعكوسة */
  html[dir="rtl"] .tm-photo { transform: scaleX(-1); }
  .tm { position: absolute; top: 518px; width: 281px; height: 88px; color: #fff; border-start-start-radius: 44px; border-end-start-radius: 44px;
        background: linear-gradient(var(--gdir), #FF5A00 0%, #E65000 45%, #B94000 100%); padding-inline-start: 47px; padding-top: 19px; }
  .tm h2 { font-size: 21px; font-weight: 700; line-height: 28px; }
  .tm p { font-size: 16px; line-height: 24px; }

  /* 8) شكرًا */
  .ty-block { position: absolute; top: 0; inset-inline-start: 0; width: 411px; height: 300px; background: var(--orange); }
  .ty-bar { position: absolute; top: 0; inset-inline-end: 0; width: 111px; height: 720px; background: linear-gradient(#FF5A00, #FFF5EF); }
  .lg8 { top: 40px; inset-inline-start: 64px; color: #fff; }
  .lg8 .mk { width: 40px; height: 40px; }
  .lg8 span { font-size: 28px; font-weight: 800; letter-spacing: -.8px; }
  html[lang="ar"] .lg8 span { letter-spacing: 0; }
  .ty-card { position: absolute; top: 135px; inset-inline-start: 64px; width: 411px; height: 600px; border-radius: 20px; background: var(--gray); }
  .ty-photo { position: absolute; top: 114px; inset-inline-start: 731px; width: 549px; height: 348px; object-fit: cover; border-start-start-radius: 18px; border-end-start-radius: 18px; }
  .ty-t { position: absolute; top: 205px; inset-inline-start: 200px; width: 415px; text-align: center; font-size: 98px; font-weight: 800; line-height: 118px; letter-spacing: 1px; color: var(--ink); font-family: Arial, 'Helvetica Neue', sans-serif; }
  html[lang="ar"] .ty-t { font-family: var(--font); letter-spacing: 0; font-size: 104px; line-height: 124px; top: 190px; }
  .ty-t span { display: block; }
  .ty-p { position: absolute; top: 525px; inset-inline-start: 535px; width: 525px; font-size: 18px; line-height: 25px; color: var(--ink-2); }"""

P = 'This is a sample text. Insert your desired text here.'
PA = 'هذا نص توضيحي. أضف النص المطلوب هنا.'

STR = {
    'en': {
        'LOGO': 'Logo', 'FT': 'COMPANY PRESENTATION POWERPOINT TEMPLATE',
        'ALT1': 'Colleagues working together at a laptop in a modern office', 'C1A': 'COMPANY', 'C1B': 'PRESENTATION', 'C1C': 'POWERPOINT TEMPLATE',
        'T2': 'About <em>Us</em>', 'ALT2': 'Open-plan office with a team at work',
        'AB': P + ' ' + P + ' ' + P,
        'AH1': 'Placeholder', 'AP1': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'AH2': 'Placeholder', 'AP2': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'T3': 'SWOT <em>Analysis</em>', 'SC': 'SWOT', 'SCP': P,
        'SH1': 'Strengths', 'SP1': P, 'SH2': 'Weaknesses', 'SP2': P, 'SH3': 'Opportunities', 'SP3': P, 'SH4': 'Threats', 'SP4': P,
        'T4': 'Our <em>Services</em>',
        'VH1': 'Service 01', 'VP1': P, 'VH2': 'Service 02', 'VP2': P, 'VH3': 'Service 03', 'VP3': P, 'VH4': 'Service 04', 'VP4': P,
        'T5': 'Horizontal <em>Process Flow</em>',
        'FH1': 'Placeholder', 'FP1': P, 'FH2': 'Placeholder', 'FP2': P, 'FH3': 'Placeholder', 'FP3': P, 'FH4': 'Placeholder', 'FP4': P,
        'T6': 'Timeline <em>Slide</em>',
        'TH1': 'Placeholder', 'TP1': 'This is a sample text. Insert your text here.', 'TH2': 'Placeholder', 'TP2': 'This is a sample text. Insert your text here.',
        'TH3': 'Placeholder', 'TP3': 'This is a sample text. Insert your text here.', 'TH4': 'Placeholder', 'TP4': 'This is a sample text. Insert your text here.',
        'T7': 'Our Team', 'TMP': P + ' ' + P + ' ' + P,
        'ALT7_1': 'Team member portrait', 'ALT7_2': 'Team member portrait', 'ALT7_3': 'Team member portrait',
        'MR1': 'CEO', 'MN1': 'Name', 'MR2': 'Director', 'MN2': 'Name', 'MR3': 'Marketing Head', 'MN3': 'Name',
        'ALT8': 'Open-plan office with a city view', 'TY1': 'THANK', 'TY2': 'YOU',
        'TYP': 'This is a sample text. Insert your desired text here. This is a sample text. This is a sample text. Insert your desired text here. This is a sample text.',
    },
    'ar': {
        'LOGO': 'الشعار', 'FT': 'قالب عرض تقديمي للشركة',
        'ALT1': 'زميلان يعملان معًا على حاسوب محمول في مكتب عصري', 'C1A': 'العرض التقديمي', 'C1B': 'للشركة', 'C1C': 'قالب عرض تقديمي',
        'T2': 'نبذة <em>عنّا</em>', 'ALT2': 'مكتب مفتوح وفريق أثناء العمل',
        'AB': PA + ' ' + PA + ' ' + PA,
        'AH1': 'عنوان نائب', 'AP1': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'AH2': 'عنوان نائب', 'AP2': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'T3': 'تحليل <em>سوات</em>', 'SC': 'سوات', 'SCP': PA,
        'SH1': 'نقاط القوة', 'SP1': PA, 'SH2': 'نقاط الضعف', 'SP2': PA, 'SH3': 'الفرص', 'SP3': PA, 'SH4': 'التهديدات', 'SP4': PA,
        'T4': 'خدمات <em>شركتنا</em>',
        'VH1': 'الخدمة <bdi dir="ltr">01</bdi>', 'VP1': PA, 'VH2': 'الخدمة <bdi dir="ltr">02</bdi>', 'VP2': PA,
        'VH3': 'الخدمة <bdi dir="ltr">03</bdi>', 'VP3': PA, 'VH4': 'الخدمة <bdi dir="ltr">04</bdi>', 'VP4': PA,
        'T5': '<em>تدفّق العملية</em> الأفقي',
        'FH1': 'عنوان نائب', 'FP1': PA, 'FH2': 'عنوان نائب', 'FP2': PA, 'FH3': 'عنوان نائب', 'FP3': PA, 'FH4': 'عنوان نائب', 'FP4': PA,
        'T6': 'شريحة <em>الخط الزمني</em>',
        'TH1': 'عنوان نائب', 'TP1': 'هذا نص توضيحي. أضف نصك هنا.', 'TH2': 'عنوان نائب', 'TP2': 'هذا نص توضيحي. أضف نصك هنا.',
        'TH3': 'عنوان نائب', 'TP3': 'هذا نص توضيحي. أضف نصك هنا.', 'TH4': 'عنوان نائب', 'TP4': 'هذا نص توضيحي. أضف نصك هنا.',
        'T7': 'فريق عملنا', 'TMP': PA + ' ' + PA + ' ' + PA,
        'ALT7_1': 'صورة عضو الفريق', 'ALT7_2': 'صورة عضو الفريق', 'ALT7_3': 'صورة عضو الفريق',
        'MR1': 'الرئيس التنفيذي', 'MN1': 'الاسم', 'MR2': 'المدير', 'MN2': 'الاسم', 'MR3': 'رئيس التسويق', 'MN3': 'الاسم',
        'ALT8': 'مكتب مفتوح يطل على المدينة', 'TY1': 'شكرًا', 'TY2': 'لكم',
        'TYP': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🏢',
    'name': 'عرض الشركة الفاتح', 'nameEn': 'Light Company Presentation',
    'description': 'ثماني شرائح فاتحة بلمسات برتقالية: غلاف، نبذة، تحليل سوات، الخدمات، تدفق العملية، الخط الزمني، الفريق، شكرًا',
    'descriptionEn': 'Eight light slides with orange accents: cover, about, SWOT, services, process flow, timeline, team, thanks',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'نبذة عنّا', 'titleEn': 'About Us'},
        {'title': 'تحليل سوات', 'titleEn': 'SWOT Analysis'},
        {'title': 'خدماتنا', 'titleEn': 'Our Services'},
        {'title': 'تدفّق العملية الأفقي', 'titleEn': 'Horizontal Process Flow'},
        {'title': 'الخط الزمني', 'titleEn': 'Timeline'},
        {'title': 'فريق العمل', 'titleEn': 'Our Team'},
        {'title': 'شكرًا', 'titleEn': 'Thank You'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور وغيّر النصوص فقط؛ الأشكال والشارات رسوم SVG تنعكس في العربية، والصور في assets النموذج.',
}
