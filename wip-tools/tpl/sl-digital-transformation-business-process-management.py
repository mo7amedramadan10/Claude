# -*- coding: utf-8 -*-
# نموذج «التحول الرقمي — إدارة إجراءات الأعمال»: ثلاث عشرة شريحة بهوية زرقاء تقوم على أشكال سداسية مسطّحة
# بزوايا مدوّرة (كحلي وأزرق فاتح) في الأركان، وعناوين كحلية، وصورتين فوتوغرافيتين (الغلاف والختام).
# كل الزخارف SVG بإحداثيات الإطار تُعكس أفقيًا في العربية، والنصوص وسوم HTML بخصائص منطقية.
import math

KEY = 'sl-digital-transformation-business-process-management'
TITLE = {'ar': 'التحول الرقمي — إدارة إجراءات الأعمال', 'en': 'Digital Transformation — Business Process Management'}
COMMENT = ('نموذج «التحول الرقمي — إدارة إجراءات الأعمال»: لكل شريحة طبقة زخرفية .art (SVG بحجم الإطار تُعكس في العربية) '
           'تحمل الأشكال السداسية والموصلات، وفوقها النصوص. الرسمان في شريحة المقاييس يُرسمان من كتلة chart-data.')
VARS = ('--ink: #111111; --accent: #013F92; --bg: #FFFFFF; --navy: #013F92; --sky: #5EA9EA; --gold: #FFBC41;'
        ' --plum: #6D316D; --plum-d: #3A1F48; --gray: #8C8C8C;')
FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

K = 0.5774  # ميل أضلاع السداسي (ظل 30°)


def rp(pts, r):
    """مسار مضلع بزوايا مدوّرة: كل نقطة (x, y) أو (x, y, r)؛ الزاوية تُدوَّر بمنحنى تربيعي على مسافة r من الرأس."""
    n = len(pts)
    P = [(p[0], p[1], p[2] if len(p) > 2 else r) for p in pts]
    out = []
    for i in range(n):
        x, y, rr = P[i]
        px, py = P[i - 1][:2]
        nx, ny = P[(i + 1) % n][:2]
        d1 = math.hypot(px - x, py - y); d2 = math.hypot(nx - x, ny - y)
        d = min(rr, d1 / 2, d2 / 2)
        a = (x + (px - x) * d / d1, y + (py - y) * d / d1)
        b = (x + (nx - x) * d / d2, y + (ny - y) * d / d2)
        out.append(('M' if i == 0 else 'L') + '%.1f,%.1f' % a + ' Q%.1f,%.1f %.1f,%.1f' % (x, y, b[0], b[1]))
    return ' '.join(out) + ' Z'


def hexa(xl, xr, yt, yb, r, rl=None, rr=None):
    """سداسي مسطّح القمة: الضلع العلوي من xl إلى xr عند yt والسفلي عند yb، والرأسان الجانبيان في المنتصف."""
    ym = (yt + yb) / 2.0; s = K * (yb - yt) / 2.0
    return rp([(xl, yt), (xr, yt), (xr + s, ym, rr or r), (xr, yb), (xl, yb), (xl - s, ym, rl or r)], r)


def hexv(cx, cy, w, h, r):
    """سداسي مدبّب القمة (ضلعان رأسيان)."""
    return rp([(cx, cy - h / 2.0), (cx + w / 2.0, cy - h / 4.0), (cx + w / 2.0, cy + h / 4.0), (cx, cy + h / 2.0),
               (cx - w / 2.0, cy + h / 4.0), (cx - w / 2.0, cy - h / 4.0)], r)


def shift(xl, xr, yt, yb, dx, dy):
    return xl + dx, xr + dx, yt + dy, yb + dy


def art(body):
    return '<svg class="art" viewBox="0 0 1280 720" aria-hidden="true">' + body + '</svg>'


def path(d, fill, extra=''):
    return '<path d="%s" fill="%s"%s/>' % (d, fill, extra)


# الأشكال الزخرفية المتكررة
TR_D = (973.6, 1230, -381, 181)
TR = path(hexa(*shift(*TR_D, 210, 58), r=55), 'var(--sky)') + path(hexa(*TR_D, r=55), 'var(--navy)')
BL1_D = (62, 379, 493, 1093)
BL1 = path(hexa(*shift(*BL1_D, -269, -70), r=55), 'var(--sky)') + path(hexa(*BL1_D, r=55), 'var(--navy)')
BL2_D = (67, 363, 502, 1102)
BL2 = path(hexa(*shift(*BL2_D, -258, -67), r=55), 'var(--sky)') + path(hexa(*BL2_D, r=55), 'var(--navy)')

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="dt-g1" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="340"><stop offset="0" stop-color="#5EA9EA"/><stop offset="1" stop-color="#5EA9EA" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="dt-g2" gradientUnits="userSpaceOnUse" x1="0" y1="102" x2="0" y2="470"><stop offset="0" stop-color="#5BAAEC"/><stop offset="1" stop-color="#5BAAEC" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="dt-pill" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#BFDAF5" stop-opacity="0"/><stop offset="1" stop-color="#BFDAF5"/></linearGradient>'
               '<linearGradient id="dt-pil" gradientUnits="objectBoundingBox" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5EA9EA" stop-opacity="0"/><stop offset="1" stop-color="#5EA9EA"/></linearGradient>'
               '<linearGradient id="dt-pil2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5EA9EA" stop-opacity=".45"/><stop offset="1" stop-color="#5EA9EA" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="dt-pln" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9CC4FF" stop-opacity=".2"/><stop offset="1" stop-color="#6AA8FF"/></linearGradient>'
               '<linearGradient id="dt-c-out" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5EA9EA"/><stop offset=".5" stop-color="#9CCBF3"/><stop offset="1" stop-color="#C3DFF8"/></linearGradient>'
               '<linearGradient id="dt-c-in" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C9E2F9"/><stop offset="1" stop-color="#5EA9EA"/></linearGradient>'
               '<linearGradient id="dt-sat" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#8FC0F2"/><stop offset=".6" stop-color="#D3E6FA"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="dt-bar-v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5EA9EA" stop-opacity=".25"/><stop offset="1" stop-color="#5EA9EA"/></linearGradient>'
               '<linearGradient id="dt-bar-h" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5EA9EA"/><stop offset="1" stop-color="#5EA9EA" stop-opacity=".25"/></linearGradient>'
               '<linearGradient id="dt-hx" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8CBEFF"/><stop offset="1" stop-color="#C9E0FF"/></linearGradient>'
               '<linearGradient id="dt-con" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9CDFF"/><stop offset="1" stop-color="#4C93FF"/></linearGradient>'
               '<linearGradient id="dt-road" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5EA9EA"/><stop offset="1" stop-color="#013F92"/></linearGradient>'
               '<linearGradient id="dt-mit" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#93C2FF"/><stop offset=".13" stop-color="#5BA0FF"/><stop offset=".42" stop-color="#5B9DFF"/><stop offset="1" stop-color="#023F94"/></linearGradient>'
               '<linearGradient id="dt-risk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C4DEF6" stop-opacity="0"/><stop offset=".3" stop-color="#E3EFFB"/><stop offset="1" stop-color="#C2DDF6"/></linearGradient>'
               '<linearGradient id="dt-dk" gradientUnits="userSpaceOnUse" x1="0" y1="112" x2="0" y2="470"><stop offset="0" stop-color="#003271"/><stop offset=".7" stop-color="#003271"/><stop offset="1" stop-color="#003271" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="dt-st1" gradientUnits="userSpaceOnUse" x1="341" y1="341" x2="583" y2="583"><stop offset="0" stop-color="#B8D7FF"/><stop offset="1" stop-color="#5A9CFA"/></linearGradient>'
               '<linearGradient id="dt-st2" gradientUnits="userSpaceOnUse" x1="496" y1="496" x2="738" y2="738"><stop offset="0" stop-color="#2A6BC5"/><stop offset="1" stop-color="#5AA0FB"/></linearGradient>'
               '<linearGradient id="dt-ty" gradientUnits="userSpaceOnUse" x1="700" y1="0" x2="0" y2="720"><stop offset="0" stop-color="#013F92"/><stop offset="1" stop-color="#5EA9EA"/></linearGradient>'
               '<filter id="dt-sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="8" stdDeviation="9" flood-color="#1F3A66" flood-opacity=".18"/></filter>'
               '</defs>')

IMG = '/templates/freeform/' + KEY + '/assets/'

# الأيقونات (SVG بسيط بلون النص)
ICONS = {
    'logo': '<svg viewBox="0 0 60 64" aria-hidden="true"><path transform="rotate(-7 30 32)" fill="currentColor" fill-rule="evenodd" d="M14 2 C5 3 1 9 1 20 L1 44 C1 56 7 62 18 61 L44 58 C54 57 59 51 59 41 L59 19 C59 8 53 2 42 3 Z M18 12 L42 11 C47 11 49 14 49 19 L49 41 C49 46 47 48 42 49 L19 51 C13 52 11 49 11 43 L11 21 C11 15 13 12 18 12 Z"/></svg>',
    'down': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 6.5v10M7.8 12.6 12 16.8l4.2-4.2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'right': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M6.5 12h10M12.6 7.8 16.8 12l-4.2 4.2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'mail': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 10.5 12 4l9 6.5V20H3z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="M3 10.5 12 16l9-5.5M3 20l6.5-6M21 20l-6.5-6" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="M8 7.5h8M8 10h8" stroke="currentColor" stroke-width="1.3"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 3.5 9 6.9c.4.6.3 1.3-.2 1.8l-1.2 1.1c.9 2 2.5 3.7 4.5 4.6l1.1-1.2c.5-.5 1.2-.6 1.8-.2l3.4 2.4c.6.4.7 1.2.3 1.8l-1.1 1.6c-.6.8-1.6 1.2-2.6.9C9.6 18.2 5.8 14.4 4.3 9c-.3-1 .1-2 .9-2.6l1.6-1.1c-.1-.1-.1-1.4-.2-1.8z"/><path d="M14 3.5a6.5 6.5 0 0 1 6.5 6.5M14 6.5a3.5 3.5 0 0 1 3.5 3.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    'globe': '<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.5 12h19M4 7h16M4 17h16"/></g></svg>',
    'layers': '<svg viewBox="0 0 92 62" aria-hidden="true"><path fill="#fff" d="M46 0 92 16 46 33 0 16z"/><path fill="#fff" d="M9 29 46 42 83 29 92 33 46 50 0 33z" transform="translate(0 10)"/></svg>',
}

STYLE = """  /* الطبقة الزخرفية بإحداثيات الإطار؛ تُعكس في العربية */
  .art { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .art, html[dir="rtl"] .mir { transform: scaleX(-1); }
  .co { position: absolute; top: 109px; inset-inline-start: 111px; margin: 0; font-size: 14px; line-height: 18px; letter-spacing: 3.4px; color: #1A1A1A; white-space: nowrap; }
  .ttl { position: absolute; top: 140px; inset-inline-start: 110px; margin: 0; font-size: 46px; line-height: 57px; font-weight: 700; letter-spacing: -0.5px; color: var(--navy); white-space: nowrap; }
  .ttl .lt { font-weight: 400; }
  .lead { position: absolute; margin: 0; font-size: 22px; line-height: 29px; color: var(--ink); }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 16px; font-weight: 500; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-weight: 800; }
  html[lang="ar"] .ttl .lt { font-weight: 400; }
  html[lang="ar"] .lead { font-size: 22px; line-height: 31px; }
  .ic { display: inline-block; }
  .ic svg { width: 100%; height: 100%; display: block; }

  /* 1 — الغلاف */
  .s1 .ph { position: absolute; top: 215px; inset-inline-start: 690px; width: 590px; height: 505px; filter: drop-shadow(0 0 7px #fff) drop-shadow(0 0 3px #fff); }
  .s1 .ph img { display: block; width: 590px; height: 505px; object-fit: cover; }
  .s1 .t1 { position: absolute; top: 236px; inset-inline-start: 110px; margin: 0; font-size: 90px; line-height: 100px; font-weight: 700; color: var(--navy); white-space: nowrap; }
  .s1 .t2 { position: absolute; top: 349px; inset-inline-start: 108px; margin: 0; font-size: 62px; line-height: 70px; font-weight: 700; color: var(--navy); white-space: nowrap; }
  .s1 .t3 { position: absolute; top: 427px; inset-inline-start: 110px; margin: 0; font-size: 30px; line-height: 50px; letter-spacing: 4.5px; color: var(--sky); white-space: nowrap; }
  html[lang="ar"] .s1 .t1 { font-size: 92px; font-weight: 800; }
  html[lang="ar"] .s1 .t2 { font-size: 70px; font-weight: 800; }
  html[lang="ar"] .s1 .t3 { letter-spacing: 0; font-size: 32px; }
  .logo { position: absolute; display: flex; align-items: center; gap: 28px; }
  .logo .ic { width: 58px; height: 63px; color: var(--navy); }
  .logo p { margin: 0; font-size: 14.5px; line-height: 20px; letter-spacing: 2.6px; color: var(--gray); }
  html[lang="ar"] .logo p { letter-spacing: 0; font-size: 16px; }
  .s1 .logo { top: 554px; inset-inline-start: 110px; }

  /* 2 — المحتويات */
  .s2 .lead { top: 241px; inset-inline-start: 111px; width: 400px; }
  .s2 .it { position: absolute; inset-inline-start: 640px; width: 455px; height: 100px; }
  .s2 .it h3 { position: absolute; top: 0; inset-inline-start: 11px; margin: 0; font-size: 25px; line-height: 30px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s2 .it hr { position: absolute; top: 41px; inset-inline-start: 0; width: 455px; margin: 0; border: 0; border-top: 1px solid #D4D4D4; }
  .s2 .it .n { position: absolute; top: 53px; inset-inline-start: 10px; font-size: 26px; line-height: 30px; color: var(--sky); }
  .s2 .it p { position: absolute; top: 51px; inset-inline-end: 8px; margin: 0; width: 260px; text-align: end; font-size: 17.5px; line-height: 23px; color: var(--ink); }
  .s2 .i1 { top: 154px; } .s2 .i2 { top: 277px; } .s2 .i3 { top: 396px; } .s2 .i4 { top: 522px; }

  /* 3 — تقييم الوضع الراهن */
  .s3 .lead { top: 143px; inset-inline-start: 607px; width: 380px; }
  .s3 .row { position: absolute; inset-inline-start: 150px; width: 286px; text-align: end; }
  .s3 .row h3 { margin: 0; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--ink); }
  .s3 .row p { margin: 6px 0 0; font-size: 17.5px; line-height: 22px; color: var(--ink); white-space: nowrap; }
  .s3 .r1 { top: 302px; } .s3 .r2 { top: 400px; } .s3 .r3 { top: 497px; } .s3 .r4 { top: 596px; }
  .s3 .hd { position: absolute; top: 319px; inset-inline-end: 110px; width: 330px; text-align: end; color: #fff; }
  .s3 .hd h3 { margin: 0; font-size: 22px; line-height: 26px; font-weight: 700; }
  .s3 .hd p { margin: 17px 0 0; font-size: 19.5px; line-height: 25px; }
  .s3 .kp { position: absolute; top: 487px; width: 230px; color: #fff; }
  .s3 .kp .v { display: flex; align-items: center; gap: 18px; font-size: 36px; line-height: 44px; font-weight: 700; color: var(--gold); }
  .s3 .kp .v .ic { width: 25px; height: 25px; color: #fff; }
  .s3 .kp h3 { margin: 12px 0 0; font-size: 20px; line-height: 24px; font-weight: 700; }
  .s3 .kp p { margin: 1px 0 0; font-size: 17.5px; line-height: 22px; }
  .s3 .k1 { inset-inline-start: 783px; } .s3 .k2 { inset-inline-start: 1010px; }

  /* 4 — الرؤية والأهداف */
  .s4 .cb { position: absolute; width: 175px; color: #fff; }
  .s4 .cb h3 { margin: 0; font-size: 20px; line-height: 24px; font-weight: 700; }
  .s4 .cb p { margin: 15px 0 0; width: 150px; font-size: 18px; line-height: 23px; }
  .s4 .c1 { top: 428px; inset-inline-start: 111px; } .s4 .c2 { top: 277px; inset-inline-start: 358px; } .s4 .c3 { top: 428px; inset-inline-start: 608px; }
  .s4 .vis { position: absolute; top: 470px; inset-inline-start: 303px; width: 262px; margin: 0; text-align: center; font-size: 34px; line-height: 44px; font-weight: 700; color: var(--gold); }
  .s4 .gl { position: absolute; top: 187px; inset-inline-start: 839px; margin: 0; font-size: 35px; line-height: 44px; font-weight: 700; color: var(--sky); }
  .s4 .g { position: absolute; inset-inline-start: 851px; width: 340px; }
  .s4 .g .n { position: absolute; top: 4px; inset-inline-start: 0; font-size: 25px; line-height: 30px; color: var(--sky); }
  .s4 .g h3 { margin: 0; margin-inline-start: 76px; font-size: 25px; line-height: 30px; font-weight: 700; color: var(--ink); }
  .s4 .g p { margin: 20px 0 0; margin-inline-start: 76px; font-size: 17.5px; line-height: 23px; color: var(--ink); }
  .s4 .g1 { top: 255px; } .s4 .g2 { top: 406px; } .s4 .g3 { top: 557px; }

  /* 5 — إطار التحول الرقمي */
  .s5 .lead { top: 332px; inset-inline-start: 111px; width: 320px; }
  .s5 .sat { position: absolute; width: 170px; text-align: center; }
  .s5 .sat h3 { margin: 0; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--navy); }
  .s5 .sat p { margin: 11px auto 0; width: 150px; font-size: 17.5px; line-height: 23px; color: var(--ink); }
  .s5 .ly { position: absolute; top: 330px; inset-inline-start: 816px; width: 92px; height: 62px; }

  /* 6 — دورة حياة إدارة الإجراءات */
  .s6 .st { position: absolute; top: 239px; width: 258px; height: 76px; display: flex; align-items: center; border-start-start-radius: 38px; border-end-start-radius: 38px; background: linear-gradient(90deg, var(--c) 0%, var(--c) 22%, rgb(255 255 255 / 0) 100%); }
  html[dir="rtl"] .s6 .st { background: linear-gradient(270deg, var(--c) 0%, var(--c) 22%, rgb(255 255 255 / 0) 100%); }
  .s6 .st .c { flex: none; width: 58px; height: 58px; margin-inline-start: 9px; border-radius: 50%; display: grid; place-items: center; font-size: 26px; font-weight: 300; color: #fff; box-shadow: 0 5px 7px rgb(0 0 0 / .22); }
  .s6 .st b { margin-inline-start: 10px; font-size: 21px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s6 .col { position: absolute; top: 338px; width: 172px; }
  .s6 .col > p { margin: 0; font-size: 18.5px; line-height: 23px; color: var(--ink); }
  .s6 .col hr { margin: 0; position: absolute; top: 97px; inset-inline-start: -2px; width: 76px; border: 0; border-top: 1px solid #D0D0D0; }
  .s6 .col ul { position: absolute; top: 131px; inset-inline-start: 0; width: 175px; margin: 0; padding: 0; padding-inline-start: 19px; font-size: 15.5px; line-height: 19px; color: var(--ink); }
  .s6 .col li { margin: 0 0 16px; }
  .s6 .p1 { inset-inline-start: 111px; } .s6 .p2 { inset-inline-start: 319px; } .s6 .p3 { inset-inline-start: 527px; } .s6 .p4 { inset-inline-start: 735px; } .s6 .p5 { inset-inline-start: 943px; }
  .s6 .q1 { inset-inline-start: 124px; } .s6 .q2 { inset-inline-start: 340px; } .s6 .q3 { inset-inline-start: 545px; } .s6 .q4 { inset-inline-start: 753px; } .s6 .q5 { inset-inline-start: 962px; }

  /* 7 — الممكّنات التقنية */
  .s7 .lead { top: 332px; inset-inline-start: 111px; width: 320px; }
  .s7 .hx { position: absolute; width: 170px; text-align: center; }
  .s7 .hx h3 { margin: 0; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--navy); }
  .s7 .hx p { margin: 11px auto 0; width: 150px; font-size: 17.5px; line-height: 23px; color: var(--ink); }

  /* 8 — خارطة الطريق */
  .s8 .ms { position: absolute; width: 190px; padding-inline-start: 14px; }
  .s8 .ms h3 { margin: 0; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--ink); }
  .s8 .ms p { margin: 12px 0 0; width: 150px; font-size: 18px; line-height: 23px; color: var(--ink); }
  .s8 .up { top: 279px; } .s8 .dn { top: 481px; }
  .s8 .m1 { inset-inline-start: 110px; } .s8 .m2 { inset-inline-start: 303px; } .s8 .m3 { inset-inline-start: 476px; }
  .s8 .m4 { inset-inline-start: 672px; } .s8 .m5 { inset-inline-start: 868px; } .s8 .m6 { inset-inline-start: 1070px; }

  /* 9 — المقاييس ومؤشرات الأداء */
  .s9 .tb { position: absolute; top: 140px; color: var(--ink); }
  .s9 .tb h3 { margin: 0; font-size: 20px; line-height: 24px; font-weight: 700; }
  .s9 .tb p { margin: 0; font-size: 20px; line-height: 26px; }
  .s9 .tb1 { inset-inline-start: 622px; } .s9 .tb2 { inset-inline-start: 945px; }
  .s9 .ch { position: absolute; inset: 0; }
  .s9 .dc { position: absolute; top: 386px; inset-inline-start: 194px; width: 180px; margin: 0; text-align: center; font-size: 20px; line-height: 25px; font-weight: 700; color: #000; }
  .s9 .lg { position: absolute; top: 369px; inset-inline-start: 484px; margin: 0; padding: 0; list-style: none; font-size: 15px; line-height: 20px; color: #595959; }
  .s9 .lg li { display: flex; align-items: center; gap: 4px; height: 20px; margin-bottom: 20px; }
  .s9 .lg i, .s9 .lb i { display: inline-block; width: 10px; height: 10px; }
  .s9 .lb { position: absolute; top: 611px; inset-inline-start: 641px; width: 572px; display: flex; justify-content: center; gap: 18px; font-size: 15px; line-height: 20px; color: #595959; }
  .s9 .lb span { display: flex; align-items: center; gap: 6px; }

  /* 10 — دراسة حالة */
  .s10 .lead { top: 270px; inset-inline-start: 111px; width: 320px; }
  .s10 .cn, .s10 .cg { position: absolute; top: 0; height: 720px; }
  .s10 .cn { inset-inline-start: 568px; width: 334px; background: var(--navy); color: #fff; }
  .s10 .cg { inset-inline-start: 902px; width: 378px; background: var(--gold); color: var(--ink); }
  .s10 h3 { position: absolute; margin: 0; font-size: 19.5px; line-height: 24px; font-weight: 700; white-space: nowrap; }
  .s10 .bar { position: absolute; width: 90px; height: 5px; border-radius: 3px; }
  .s10 .cn .bar { background: var(--sky); } .s10 .cg .bar { background: var(--navy); }
  .s10 .tx { position: absolute; margin: 0; font-size: 17.5px; line-height: 23px; }
  .s10 .nm { position: absolute; margin: 0; font-size: 34px; line-height: 40px; color: var(--gold); }
  .s10 .kv { position: absolute; margin: 0; font-size: 36px; line-height: 44px; font-weight: 700; color: var(--navy); }
  .s10 .kh { position: absolute; margin: 0; font-size: 20px; line-height: 24px; font-weight: 700; }
  .s10 .cg h3 { color: var(--navy); }

  /* 11 — المخاطر والتخفيف */
  .s11 .hd { position: absolute; top: 249px; margin: 0; font-size: 23px; line-height: 28px; font-weight: 700; white-space: nowrap; }
  .s11 .h1 { inset-inline-start: 114px; color: var(--ink); } .s11 .h2 { inset-inline-start: 792px; color: #fff; }
  .s11 .rk { position: absolute; inset-inline-start: 113px; margin: 0; font-size: 18.5px; line-height: 24px; color: var(--ink); white-space: nowrap; }
  .s11 .mt { position: absolute; inset-inline-start: 660px; width: 534px; margin: 0; text-align: center; font-size: 18.5px; line-height: 24px; color: #fff; white-space: nowrap; }
  .s11 .ar { position: absolute; inset-inline-start: 605px; width: 36px; height: 36px; color: #F5BB4B; }
  html[dir="rtl"] .s11 .ar svg { transform: scaleX(-1); }

  /* 12 — الخطوات التالية */
  .s12 .lead { top: 270px; inset-inline-start: 111px; width: 320px; }
  .s12 .ns { position: absolute; width: 190px; }
  .s12 .ns h3 { margin: 0; font-size: 20px; line-height: 24px; font-weight: 700; }
  .s12 .ns p { margin: 12px 0 0; width: 150px; font-size: 18px; line-height: 23px; }
  .s12 .dk { color: var(--ink); } .s12 .wh { color: #fff; }
  .s12 .num { position: absolute; width: 44px; height: 44px; border-radius: 50%; background: var(--navy); border: 3px solid #fff; display: grid; place-items: center; font-size: 21px; line-height: 1; color: #fff; }

  /* 13 — شكرًا */
  .s13 .bgp { position: absolute; top: 0; inset-inline-start: 600px; width: 680px; height: 720px; object-fit: cover; }
  .s13 .co, .s13 .lead { color: #fff; }
  .s13 .lead { top: 316px; inset-inline-start: 110px; width: 560px; }
  .s13 .ty { position: absolute; top: 140px; inset-inline-start: 110px; margin: 0; font-size: 56px; line-height: 70px; font-weight: 700; white-space: nowrap; }
  .s13 .ty span { display: block; } .s13 .ty .a { color: #fff; } .s13 .ty .b { color: var(--sky); }
  html[lang="ar"] .s13 .ty { font-weight: 800; }
  .s13 .ct { position: absolute; inset-inline-start: 113px; width: 455px; height: 90px; }
  .s13 .ct .ic { position: absolute; top: 0; inset-inline-start: 2px; width: 36px; height: 36px; color: #fff; }
  .s13 .ct p { position: absolute; top: 5px; inset-inline-start: 86px; margin: 0; font-size: 18.5px; line-height: 24px; color: #fff; white-space: nowrap; }
  .s13 .ct hr { position: absolute; top: 66px; inset-inline-start: 0; width: 455px; margin: 0; border: 0; border-top: 1px solid rgb(255 255 255 / .85); }
  .s13 .logo { top: 553px; inset-inline-start: 965px; }
  .s13 .logo .ic { color: #fff; } .s13 .logo p { color: #fff; }"""


def num(v):
    return '<bdi dir="ltr">%s</bdi>' % v


# ---------- 1 الغلاف ----------
S1_ART = art(
    path(hexa(879, 1500, -50, 710, r=50), 'url(#dt-g1)')
    + path(hexa(883, 1251, 102, 762, r=50), 'url(#dt-g2)')
    + path(hexa(652, 1000, 578, 1300, r=40), 'var(--sky)')
    + path(hexa(-500, 58.6, -137, 197, r=40), 'var(--navy)'))
PH_CLIP = hexa(893 - 690, 1300 - 690, 223 - 215, 911 - 215, r=55, rl=76)
S1 = ('\n    ' + S1_ART
      + '\n    <div class="ph mir"><img src="' + IMG + 'cover.jpg" alt="§ALT1§" style="clip-path: path(\'' + PH_CLIP + '\')"></div>'
      + '\n    <h1 class="t1">§C1§</h1><h1 class="t2">§C2§</h1><p class="t3">§C3§<br>§C4§</p>'
      + '\n    <div class="logo"><span class="ic">' + ICONS['logo'] + '</span><p>§LG1§<br>§LG2§</p></div>\n  ')

# ---------- 2 المحتويات ----------
def toc(i):
    return ('<div class="it i%d"><h3>§HH§</h3><hr><span class="n">§N%d§</span><p>§T2A§<br>§T2B§</p></div>' % (i, i))


S2 = ('\n    ' + art(TR + BL1) + '\n    <p class="co">§CO§</p>\n    <h1 class="ttl">§TT2§</h1>\n    <p class="lead">§LEAD§</p>\n    '
      + ''.join(toc(i) for i in range(1, 5)) + '\n  ')

# ---------- 3 تقييم الوضع الراهن ----------
S3_SH = hexa(871, 1225, 238, 842, r=70, rl=76)
pills3 = ''
for i, (t, cy) in enumerate(((284, 327), (382, 425), (479, 522), (577, 621))):
    pills3 += '<rect x="30" y="%d" width="505" height="87" rx="43.5" fill="url(#dt-pill)"/><circle cx="490" cy="%d" r="31" fill="var(--navy)"/>' % (t, cy)
S3_ART = art(path(S3_SH, 'var(--navy)') + pills3
             + '<path d="M521,327 H835 M521,428 H693 L758,327 M521,522 H587 L652,428 M521,622 H597 L664,522 H720" fill="none" stroke="var(--navy)" stroke-width="5" stroke-linejoin="miter"/>')
S3 = ('\n    ' + S3_ART + '\n    <p class="co">§CO§</p>\n    <h1 class="ttl">§TT3§</h1>\n    <p class="lead">§LEAD3§</p>\n    '
      + ''.join('<div class="row r%d"><h3>§HH§</h3><p>§INS§</p></div>' % i for i in range(1, 5))
      + '\n    <div class="hd"><h3>§HH§</h3><p>§T2A§<br>§T2B§</p></div>'
      + '\n    <div class="kp k1"><div class="v">§V37§<span class="ic">' + ICONS['down'] + '</span></div><h3>§HH§</h3><p>§SMP§</p></div>'
      + '<div class="kp k2"><div class="v">§V53§<span class="ic">' + ICONS['down'] + '</span></div><h3>§HH§</h3><p>§SMP§</p></div>\n  ')

# ---------- 4 الرؤية والأهداف ----------
def pillar(x, y1, y2):
    return ('<rect x="%d" y="%d" width="67" height="%d" fill="url(#dt-pil)"/><rect x="%d" y="%d" width="3" height="%d" fill="url(#dt-pln)"/>'
            % (x, y1, y2 - y1, x + 32, y1, y2 - y1))


S4_ART = art(TR + pillar(153, 560, 720) + pillar(400, 518, 720) + pillar(649, 560, 720)
             + '<rect x="400" y="410" width="67" height="56" fill="url(#dt-pil2)"/><rect x="432" y="410" width="3" height="56" fill="#9CC4FF" opacity=".45"/>'
             + '<path d="M171,436 A304,304 0 0 1 697,436" fill="none" stroke="var(--navy)" stroke-width="4"/>'
             + '<circle cx="186" cy="462" r="102" fill="var(--navy)"/><circle cx="434" cy="311" r="102" fill="var(--navy)"/><circle cx="683" cy="462" r="102" fill="var(--navy)"/>')
S4 = ('\n    ' + S4_ART + '\n    <p class="co">§CO§</p>\n    <h1 class="ttl">§TT4§</h1>\n    '
      + ''.join('<div class="cb c%d"><h3>§HH§</h3><p>§INS2§</p></div>' % i for i in range(1, 4))
      + '\n    <p class="vis">§VIS§</p>\n    <h2 class="gl">§GOALS§</h2>\n    '
      + ''.join('<div class="g g%d"><span class="n">§N%d§</span><h3>§HH§</h3><p>§T2A§<br>§T2B§</p></div>' % (i, i) for i in range(1, 4)) + '\n  ')

# ---------- 5 إطار التحول ----------
SATS = [(877.5, 138), (621, 370), (1113.5, 355), (844, 587.5)]
S5_BARS = ('<rect x="785" y="200" width="74" height="70" fill="url(#dt-bar-v)"/>'
           '<rect x="935" y="265" width="118" height="60" fill="url(#dt-bar-h)" transform="rotate(180 994 295)"/>'
           '<rect x="695" y="335" width="90" height="85" fill="url(#dt-bar-h)"/>'
           '<rect x="866" y="440" width="72" height="60" fill="url(#dt-bar-v)" transform="rotate(180 902 470)"/>')
S5_ART = art(BL1 + S5_BARS
             + path(hexa(801.6, 922.4, 250, 474, r=34), 'url(#dt-c-out)')
             + path(hexa(816.2, 908.8, 278, 445, r=26), 'url(#dt-c-in)')
             + ''.join(path(hexv(x, y, 190, 222, 34), '#fff', ' stroke="url(#dt-sat)" stroke-width="9" filter="url(#dt-sh)"') for x, y in SATS))
S5 = ('\n    ' + S5_ART + '\n    <p class="co">§CO§</p>\n    <h1 class="ttl">§TT5§</h1>\n    <p class="lead">§LEAD§</p>\n    <span class="ly">' + ICONS['layers'] + '</span>\n    '
      + ''.join('<div class="sat" style="top:%dpx; inset-inline-start:%dpx"><h3>§HH§</h3><p>§INS2§</p></div>' % (y - 40, x - 85) for x, y in ((877, 139), (617, 376), (1117, 363), (843, 601))) + '\n  ')

# ---------- 6 دورة الحياة ----------
PCOL = [('#5EA9EA', '#5EA9EA'), ('#A9CEFE', 'var(--navy)'), ('#FBDCA0', 'var(--gold)'), ('#D7C1E7', 'var(--plum-d)'), ('#D39ED2', 'var(--plum)')]
st6 = ''
for i, (bg, cc) in enumerate(PCOL, 1):
    st6 += ('<div class="st p%d" style="--c:%s">'
            '<span class="c" style="background:%s">%s</span><b>§P%d§</b></div>' % (i, bg, cc, '§SN%d§' % i, i))
S6 = ('\n    ' + art(TR) + '\n    <p class="co">§CO§</p>\n    <h1 class="ttl">§TT6§</h1>\n    ' + st6 + '\n    '
      + ''.join('<div class="col q%d"><p>§INS3§</p><hr><ul><li>§B1§</li><li>§B2§</li><li>§B3§</li></ul></div>' % i for i in range(1, 6)) + '\n  ')

# ---------- 7 الممكّنات التقنية ----------
S7_SH = rp([(524, -40), (1150, -40), (1150, 141.5, 90), (837, 322, 200), (524, 141.5, 90)], 0)
HX7 = [(593.5, 250), (838, 292.5), (1083, 248.5), (684, 510), (965, 510)]


def bar(a, b, w=52):
    (x1, y1), (x2, y2) = a, b
    ln = math.hypot(x2 - x1, y2 - y1); ang = math.degrees(math.atan2(y2 - y1, x2 - x1)) - 90
    return '<rect x="%.1f" y="%.1f" width="%d" height="%.1f" fill="url(#dt-con)" transform="rotate(%.1f %.1f %.1f)"/>' % (x1 - w / 2, y1, w, ln, ang, x1, y1)


S7_ART = art(path(S7_SH, 'var(--navy)')
             + bar(HX7[0], HX7[3]) + bar(HX7[1], HX7[3]) + bar(HX7[1], HX7[4]) + bar(HX7[2], HX7[4])
             + ''.join(path(hexv(x, y, 194, 222, 30), '#fff', ' stroke="url(#dt-hx)" stroke-width="3" filter="url(#dt-sh)"') for x, y in HX7))
S7 = ('\n    ' + S7_ART + '\n    <p class="co">§CO§</p>\n    <h1 class="ttl">§TT7§</h1>\n    <p class="lead">§LEAD§</p>\n    '
      + ''.join('<div class="hx" style="top:%dpx; inset-inline-start:%dpx"><h3>§HH§</h3><p>§INS2§</p></div>' % (y - 25, x - 85) for x, y in HX7) + '\n  ')

# ---------- 8 خارطة الطريق ----------
MX = [110, 298, 476, 667, 868, 1065]
mk = ''
for i, x in enumerate(MX):
    mk += ('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="var(--navy)" stroke-width="1.5"/>' % (x, 267 if i % 2 == 0 else 419, x, 419 if i % 2 == 0 else 572))
    mk += '<circle cx="%d" cy="419" r="14" fill="#fff"/><circle cx="%d" cy="419" r="7.5" fill="var(--navy)"/>' % (x, x)
S8_ART = art(TR + '<rect x="0" y="401" width="1280" height="36" fill="url(#dt-road)"/>' + mk)
S8 = ('\n    ' + S8_ART + '\n    <p class="co">§CO§</p>\n    <h1 class="ttl">§TT8§</h1>\n    '
      + ''.join('<div class="ms m%d %s"><h3>§HH§</h3><p>§INS2§</p></div>' % (i + 1, 'up' if i % 2 == 0 else 'dn') for i in range(6)) + '\n  ')

# ---------- 9 المقاييس ----------
S9 = ('\n    <p class="co">§CO§</p>\n    <h1 class="ttl">§TT9§</h1>\n'
      '    <div class="tb tb1"><h3>§HH§</h3><p>§T9A§<br>§T2B§</p></div><div class="tb tb2"><h3>§HH§</h3><p>§T9A§<br>§T2B§</p></div>\n'
      '    <div class="ch" id="dt-charts"></div>\n'
      '    <p class="dc">§BUDGET§</p>\n'
      '    <ul class="lg"><li><i style="background:var(--navy)"></i>§IT1§</li><li><i style="background:var(--sky)"></i>§IT2§</li><li><i style="background:var(--gold)"></i>§IT3§</li><li><i style="background:var(--plum-d)"></i>§IT4§</li></ul>\n'
      '    <div class="lb"><span><i style="background:var(--navy)"></i>§PLN§</span><span><i style="background:var(--gold)"></i>§ACT§</span><span><i style="background:var(--plum)"></i>§FRC§</span></div>\n  ')

# ---------- 10 دراسة حالة ----------
S10 = ('\n    ' + art(BL2) + '\n    <p class="co">§CO§</p>\n    <h1 class="ttl">§TT10§</h1>\n    <p class="lead">§LEAD§</p>\n'
       '    <div class="cn">'
       '<h3 style="top:128px; inset-inline-start:35px">§PS§</h3><span class="bar" style="top:173px; inset-inline-start:34px"></span>'
       '<p class="tx" style="top:189px; inset-inline-start:35px">§T2A§<br>§T2B§</p>'
       '<h3 style="top:306px; inset-inline-start:35px">§PSOL§</h3><span class="bar" style="top:351px; inset-inline-start:34px"></span>'
       '<p class="nm" style="top:401px; inset-inline-start:38px">' + num('1') + '</p><p class="tx" style="top:401px; inset-inline-start:85px; width:230px">§INS4§</p>'
       '<p class="nm" style="top:516px; inset-inline-start:38px">' + num('2') + '</p><p class="tx" style="top:512px; inset-inline-start:85px; width:230px">§INS4§</p>'
       '</div>\n    <div class="cg">'
       '<h3 style="top:128px; inset-inline-start:46px">§KO§</h3><span class="bar" style="top:173px; inset-inline-start:44px"></span>'
       '<p class="kv" style="top:203px; inset-inline-start:48px">§V37§</p><p class="kh" style="top:262px; inset-inline-start:49px">§HH§</p><p class="tx" style="top:287px; inset-inline-start:49px">§SMP§</p>'
       '<p class="kv" style="top:357px; inset-inline-start:48px">§V34§</p><p class="kh" style="top:419px; inset-inline-start:49px">§HH§</p><p class="tx" style="top:443px; inset-inline-start:49px">§SMP§</p>'
       '<p class="kv" style="top:514px; inset-inline-start:48px">§V53H§</p><p class="kh" style="top:576px; inset-inline-start:49px">§HH§</p><p class="tx" style="top:600px; inset-inline-start:49px">§SMP§</p>'
       '</div>\n  ')

# ---------- 11 المخاطر ----------
S11_BIG = hexa(891.8, 1500, 38, 835.2, r=62, rl=60)
S11_DK = hexa(1124, 1500, 112, 548, r=50, rl=60)
rows11 = ''
txt11 = ''
for t in (300, 383, 466, 549):
    rows11 += ('<rect x="30" y="%d" width="557" height="70" rx="14" fill="url(#dt-risk)"/>'
               '<rect x="88" y="%d" width="15" height="52" rx="7.5" fill="var(--navy)"/>'
               '<path d="M674,%d H1247 V%d H674 Q660,%d 660,%d V%d Q660,%d 674,%d Z" fill="url(#dt-mit)"/>') % (t, t + 9, t, t + 70, t + 70, t + 56, t + 14, t, t)
    txt11 += ('<p class="rk" style="top:%dpx">§INS§</p><span class="ar ic" style="top:%dpx">%s</span><p class="mt" style="top:%dpx">§INS§</p>'
              % (t + 23, t + 17, ICONS['right'], t + 23))
S11_ART = art(path(rp([(610, -200), (899, 300), (1500, 300), (1500, -200)], 0), 'var(--sky)')
              + path(S11_BIG, 'var(--navy)') + path(S11_DK, 'url(#dt-dk)') + rows11)
S11 = ('\n    ' + S11_ART + '\n    <p class="co">§CO§</p>\n    <h1 class="ttl">§TT11§</h1>\n    <h2 class="hd h1">§IR§</h2><h2 class="hd h2">§MP§</h2>\n    '
       + txt11 + '\n  ')

# ---------- 12 الخطوات التالية ----------
def zpair(ax, ay, bx, by, s=242, r=62):
    """مربّعان مدوّران متصلان بشريط على شكل S: الأول أسفل اليسار والثاني أعلى اليمين."""
    a1, a2, b1, b2 = ax + s, ay + s, bx + s, by + s
    return ('M%d,%d Q%d,%d %d,%d L%d,%d C%d,%d %d,%d %d,%d L%d,%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%d '
            'L%d,%d C%d,%d %d,%d %d,%d L%d,%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%d Z'
            % (ax, ay + r, ax, ay, ax + r, ay, a1 - 80, ay, a1 - 5, ay, bx, ay - 50, bx, by + s - 95,
               bx, by + r, bx, by, bx + r, by, b1 - r, by, b1, by, b1, by + r, b1, b2 - r, b1, b2, b1 - r, b2,
               bx + 85, b2, a1 + 15, b2, a1, b2 + 40, a1, ay + 80, a1, a2 - r, a1, a2, a1 - r, a2, ax + r, a2, ax, a2, ax, a2 - r))


S12_ART = art(BL2
              + '<path d="%s" fill="url(#dt-st1)" stroke="#fff" stroke-width="26" paint-order="stroke"/>' % zpair(293, 390, 565, 118)
              + '<path d="%s" fill="url(#dt-st2)"/>' % zpair(600, 392, 870, 121)
              + '<path d="%s" fill="var(--gold)"/>' % zpair(907, 395, 1177, 124))
NS12 = [(293, 390, 'dk'), (565, 118, 'dk'), (600, 392, 'wh'), (870, 121, 'wh'), (907, 395, 'dk')]
S12 = ('\n    ' + S12_ART + '\n    <p class="co">§CO§</p>\n    <h1 class="ttl">§TT12§</h1>\n    <p class="lead">§LEAD§</p>\n    '
       + ''.join('<div class="ns %s" style="top:%dpx; inset-inline-start:%dpx"><h3>§HH§</h3><p>§INS2§</p></div><span class="num" style="top:%dpx; inset-inline-start:%dpx">%s</span>'
                 % (c, y + 79, x + 46, y + 18, x - 17, num(str(i + 1))) for i, (x, y, c) in enumerate(NS12)) + '\n  ')

# ---------- 13 الختام ----------
S13_SH = rp([(-20, -20), (607, -20), (619, 0, 0), (909, 492, 150), (777, 720, 0), (766, 740), (-20, 740)], 0)
S13 = ('\n    <img class="bgp mir" src="' + IMG + 'thanks.jpg" alt="§ALT13§">\n    '
       + art(path(S13_SH, 'url(#dt-ty)'))
       + '\n    <p class="co">§CO§</p>\n    <h1 class="ty"><span class="a">§TY1§</span><span class="b">§TY2§</span></h1>\n    <p class="lead">§LEAD13A§<br>§LEAD13B§</p>\n    '
       + ''.join('<div class="ct" style="top:%dpx"><span class="ic">%s</span><p>§%s§</p>%s</div>' % (y, ICONS[ic], k, '<hr>' if k != 'WEB' else '')
                 for y, ic, k in ((421, 'mail', 'MAIL'), (511, 'phone', 'TEL'), (600, 'globe', 'WEB')))
       + '\n    <div class="logo"><span class="ic">' + ICONS['logo'] + '</span><p>§LG1§<br>§LG2§</p></div>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]

# ---------- الرسوم (شريحة 9) ----------
CHART = {
    'donut': {'cx': 284, 'cy': 416, 'R': 171, 'r': 104,
              'items': [{'v': 58, 'c': '#013F92', 'lc': '#FFFFFF'}, {'v': 23, 'c': '#5EA9EA', 'lc': '#404040'},
                        {'v': 10, 'c': '#FFBC41', 'lc': '#404040'}, {'v': 9, 'c': '#3A1F48', 'lc': '#FFFFFF'}]},
    'bars': {'box': [641, 285, 572, 285], 'max': 6, 'step': 1, 'bar': 27,
             'series': [{'c': '#013F92', 'v': [4.3, 2.5, 3.5, 4.5]}, {'c': '#FFBC41', 'v': [2.4, 4.4, 1.8, 2.8]},
                        {'c': '#6D316D', 'v': [2.0, 2.0, 3.0, 5.0]}]},
}
CATS = {'en': ['Q1', 'Q2', 'Q3', 'Q4'], 'ar': ['الربع 1', 'الربع 2', 'الربع 3', 'الربع 4']}


def chart_data(lang):
    d = {'donut': CHART['donut'], 'bars': dict(CHART['bars'])}
    d['bars']['cats'] = CATS[lang]
    return d


JSON_BLOCKS = {'chart-data': {'ar': chart_data('ar'), 'en': chart_data('en')}}

EXTRA_SCRIPT = r"""  // ----- رسما الشريحة 9: حلقة الميزانية وأعمدة مجمّعة؛ X() يعكس الإحداثي الأفقي في العربية -----
  (function () {
    var host = document.getElementById('dt-charts'); if (!host) return;
    var NS = 'http://www.w3.org/2000/svg', D = JSON.parse(document.getElementById('chart-data').textContent);
    function E(t, a, p) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); (p || svg).appendChild(e); return e; }
    function X(x) { return RTL ? 1280 - x : x; }
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('viewBox', '0 0 1280 720'); svg.setAttribute('width', 1280); svg.setAttribute('height', 720); svg.setAttribute('aria-hidden', 'true'); host.appendChild(svg);
    // الحلقة: تبدأ من الأعلى باتجاه عقارب الساعة (عكسها في العربية)
    var dn = D.donut, tot = dn.items.reduce(function (s, it) { return s + it.v; }, 0), a0 = -Math.PI / 2;
    dn.items.forEach(function (it) {
      var a1 = a0 + it.v / tot * 2 * Math.PI, big = a1 - a0 > Math.PI ? 1 : 0;
      function P(a, r) { return [X(dn.cx + r * Math.cos(a)), dn.cy + r * Math.sin(a)]; }
      var p1 = P(a0, dn.R), p2 = P(a1, dn.R), p3 = P(a1, dn.r), p4 = P(a0, dn.r), sw = RTL ? 0 : 1;
      E('path', { d: 'M' + p1 + ' A' + dn.R + ',' + dn.R + ' 0 ' + big + ' ' + sw + ' ' + p2 + ' L' + p3 + ' A' + dn.r + ',' + dn.r + ' 0 ' + big + ' ' + (1 - sw) + ' ' + p4 + ' Z', fill: it.c });
      var am = (a0 + a1) / 2, pl = P(am, (dn.R + dn.r) / 2);
      var t = E('text', { x: pl[0], y: pl[1], 'text-anchor': 'middle', 'dominant-baseline': 'central', 'font-size': 17, 'font-weight': 700, fill: it.lc, direction: 'ltr' }); t.textContent = it.v + '%';
      a0 = a1;
    });
    // الأعمدة المجمّعة مع الشبكة ومحور القيم
    var b = D.bars, bx = b.box[0], by = b.box[1], bw = b.box[2], bh = b.box[3], n = b.cats.length;
    function Y(v) { return by + bh - v / b.max * bh; }
    for (var g = 0; g <= b.max; g += b.step) {
      E('line', { x1: X(bx), y1: Y(g), x2: X(bx + bw), y2: Y(g), stroke: '#D9D9D9', 'stroke-width': 1 });
      var tl = E('text', { x: X(bx - 14), y: Y(g), 'text-anchor': 'end', 'dominant-baseline': 'central', 'font-size': 15, fill: '#595959', direction: 'ltr' }); tl.textContent = g;
      if (RTL) tl.setAttribute('text-anchor', 'start');
    }
    b.cats.forEach(function (c, i) {
      var cx = bx + bw / n * (i + 0.5), gw = b.bar * b.series.length;
      b.series.forEach(function (s, j) { var x = cx - gw / 2 + j * b.bar, y = Y(s.v[i]); E('rect', { x: RTL ? 1280 - x - b.bar : x, y: y, width: b.bar, height: by + bh - y, fill: s.c }); });
      var t = E('text', { x: X(cx), y: by + bh + 23, 'text-anchor': 'middle', 'dominant-baseline': 'central', 'font-size': 15, fill: '#595959' }); t.textContent = c;
    });
  })();"""

INS = 'Insert your desired text here.'
STR = {
    'en': {
        'ALT1': 'Glowing blue server tunnel', 'ALT13': 'Neon ring tunnel reflected on water',
        'C1': 'DIGITAL', 'C2': 'TRANSFORMATION', 'C3': 'BUSINESS PROCESS MANAGEMENT', 'C4': 'PRESENTATION TEMPLATE',
        'LG1': 'YOUR COMPANY', 'LG2': 'LOGO HERE', 'CO': 'YOUR COMPANY NAME HERE',
        'LEAD': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'LEAD3': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'HH': 'Heading Here', 'INS': INS, 'INS2': 'Insert your desired text here.', 'INS3': 'Insert your desired text here. This is a sample text.',
        'INS4': 'Insert your desired text here. This is a sample text.',
        'T2A': 'Insert your desired text here.', 'T2B': 'This is a sample text.', 'SMP': 'This is a sample text.',
        'N1': '01', 'N2': '02', 'N3': '03', 'N4': '04',
        'TT2': 'Table of Contents',
        'TT3': 'Current State<br>Assessment <span class="lt">Slide</span>',
        'TT4': 'Vision &amp; Goals <span class="lt">Slide</span>',
        'TT5': 'Digital Transformation<br><span class="lt">Framework Slide</span>',
        'TT6': 'BPM Lifecycle <span class="lt">Slide</span>',
        'TT7': 'Technology<br>Enablers <span class="lt">Slide</span>',
        'TT8': 'Process Improvement Roadmap', 'TT9': 'Key Metrics &amp; KPIs',
        'TT10': 'Case Study<br><span class="lt">Sample Process</span>', 'TT11': 'Risk &amp; Mitigation Plan',
        'TT12': 'Next Steps &amp;<br>Call to Action',
        'V37': '37%', 'V53': '$53.4M', 'V34': '$34.3M', 'V53H': '5,300+',
        'VIS': 'Our Vision', 'GOALS': 'Our Goals',
        'P1': 'Design', 'P2': 'Modelling', 'P3': 'Execution', 'P4': 'Monitoring', 'P5': 'Optimization',
        'SN1': '1', 'SN2': '2', 'SN3': '3', 'SN4': '4', 'SN5': '5',
        'B1': 'Insert your desired text here.', 'B2': 'This is a sample text.', 'B3': 'Insert text here.',
        'T9A': 'Insert desired text here.', 'BUDGET': 'Budget<br>Allocation',
        'IT1': 'Item 1', 'IT2': 'Item 2', 'IT3': 'Item 3', 'IT4': 'Item 4', 'PLN': 'Planned', 'ACT': 'Actual', 'FRC': 'Forecasted',
        'PS': 'Problem Statement', 'PSOL': 'Proposed Solutions', 'KO': 'Key Outcomes',
        'IR': 'IDENTIFIED RISKS', 'MP': 'MITIGATION PLAN',
        'TY1': 'Thank You', 'TY2': 'Connect With Us',
        'LEAD13A': 'Insert your desired text here. This is a sample text.', 'LEAD13B': 'A brief statement about your topic.',
        'MAIL': 'Insert your email here', 'TEL': 'Insert your contact number here', 'WEB': 'Insert your website here',
    },
    'ar': {
        'ALT1': 'نفق خوادم أزرق مضيء', 'ALT13': 'نفق حلقات نيون منعكس على الماء',
        'C1': 'التحول', 'C2': 'الرقمي', 'C3': 'إدارة إجراءات الأعمال', 'C4': 'قالب عرض تقديمي',
        'LG1': 'شعار', 'LG2': 'شركتك هنا', 'CO': 'اسم شركتك هنا',
        'LEAD': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'LEAD3': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'HH': 'العنوان هنا', 'INS': 'أدخل النص المطلوب هنا.', 'INS2': 'أدخل النص المطلوب هنا.', 'INS3': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'INS4': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'T2A': 'أدخل النص المطلوب هنا.', 'T2B': 'هذا نص توضيحي.', 'SMP': 'هذا نص توضيحي.',
        'N1': num('01'), 'N2': num('02'), 'N3': num('03'), 'N4': num('04'),
        'TT2': 'جدول المحتويات',
        'TT3': '<span class="lt">شريحة</span> تقييم<br>الوضع الراهن',
        'TT4': '<span class="lt">شريحة</span> الرؤية والأهداف',
        'TT5': 'التحول الرقمي<br><span class="lt">شريحة الإطار</span>',
        'TT6': '<span class="lt">شريحة</span> دورة حياة إدارة الإجراءات',
        'TT7': '<span class="lt">شريحة</span> الممكّنات<br>التقنية',
        'TT8': 'خارطة طريق تحسين الإجراءات', 'TT9': 'المقاييس والمؤشرات',
        'TT10': 'دراسة حالة<br><span class="lt">نموذج إجراء</span>', 'TT11': 'خطة المخاطر والتخفيف',
        'TT12': 'الخطوات التالية<br>والدعوة إلى العمل',
        'V37': num('37%'), 'V53': num('$53.4M'), 'V34': num('$34.3M'), 'V53H': num('5,300+'),
        'VIS': 'رؤيتنا', 'GOALS': 'أهدافنا',
        'P1': 'التصميم', 'P2': 'النمذجة', 'P3': 'التنفيذ', 'P4': 'المراقبة', 'P5': 'التحسين',
        'SN1': num('1'), 'SN2': num('2'), 'SN3': num('3'), 'SN4': num('4'), 'SN5': num('5'),
        'B1': 'أدخل النص المطلوب هنا.', 'B2': 'هذا نص توضيحي.', 'B3': 'أدخل النص هنا.',
        'T9A': 'أدخل النص المطلوب هنا.', 'BUDGET': 'توزيع<br>الميزانية',
        'IT1': 'البند 1', 'IT2': 'البند 2', 'IT3': 'البند 3', 'IT4': 'البند 4', 'PLN': 'المخطط', 'ACT': 'الفعلي', 'FRC': 'المتوقع',
        'PS': 'بيان المشكلة', 'PSOL': 'الحلول المقترحة', 'KO': 'النتائج الرئيسية',
        'IR': 'المخاطر المحددة', 'MP': 'خطة التخفيف',
        'TY1': 'شكرًا لكم', 'TY2': 'تواصل معنا',
        'LEAD13A': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'LEAD13B': 'عبارة موجزة عن موضوعك.',
        'MAIL': 'أدخل بريدك الإلكتروني هنا', 'TEL': 'أدخل رقم التواصل هنا', 'WEB': 'أدخل عنوان موقعك هنا',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'ops', 'icon': '🔄',
    'name': 'التحول الرقمي وإدارة الإجراءات', 'nameEn': 'Digital Transformation BPM',
    'description': 'ثلاث عشرة شريحة للتحول الرقمي: الوضع الراهن، الرؤية، الإطار، دورة الحياة، الممكّنات، الخارطة، المؤشرات والمخاطر',
    'descriptionEn': '13 digital transformation slides: current state, vision, framework, BPM lifecycle, roadmap, KPIs, risks',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'تقييم الوضع الراهن', 'titleEn': 'Current State Assessment', 'needsData': True},
        {'title': 'الرؤية والأهداف', 'titleEn': 'Vision & Goals'},
        {'title': 'إطار التحول الرقمي', 'titleEn': 'Digital Transformation Framework'},
        {'title': 'دورة حياة إدارة الإجراءات', 'titleEn': 'BPM Lifecycle'},
        {'title': 'الممكّنات التقنية', 'titleEn': 'Technology Enablers'},
        {'title': 'خارطة طريق تحسين الإجراءات', 'titleEn': 'Process Improvement Roadmap'},
        {'title': 'المقاييس ومؤشرات الأداء', 'titleEn': 'Key Metrics & KPIs', 'needsData': True},
        {'title': 'دراسة حالة', 'titleEn': 'Case Study', 'needsData': True},
        {'title': 'خطة المخاطر والتخفيف', 'titleEn': 'Risk & Mitigation Plan'},
        {'title': 'الخطوات التالية والدعوة إلى العمل', 'titleEn': 'Next Steps & Call to Action'},
        {'title': 'شكرًا وتواصل معنا', 'titleEn': 'Thank You'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والأشكال السداسية، وغيّر النصوص والأرقام فقط؛ رسما الحلقة والأعمدة في شريحة المقاييس يُرسمان من كتلة chart-data فعدّل قيمها هناك.',
}
