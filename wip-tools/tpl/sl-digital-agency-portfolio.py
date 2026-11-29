# -*- coding: utf-8 -*-
# نموذج «معرض أعمال وكالة رقمية»: عشر شرائح بهوية برتقالية وزرقاء مخضرّة؛ غلاف داكن بشعار حلقي متدرّج،
# ثم شرائح فاتحة بخلفية متدرّجة قطرية (من نحن، الخدمات، دراسة حالة، قبل وبعد، مخطط العملية، الأسعار، العملاء، الآراء، الدعوة إلى الإجراء).
import math

KEY = 'sl-digital-agency-portfolio'
TITLE = {'ar': 'معرض أعمال وكالة رقمية', 'en': 'Digital Agency Portfolio'}
COMMENT = 'نموذج «معرض أعمال وكالة رقمية»: غلاف داكن بشعار حلقي متدرّج من البرتقالي، وتسع شرائح فاتحة بعنوان غامق وخفيف وخط برتقالي تحته، وصور فوتوغرافية وبطاقات برتقالية وزرقاء مخضرّة.'
VARS = '--ink: #111111; --ink-2: #333333; --accent: #F67B2B; --teal: #27637B; --navy: #14323D; --bg: #FFFFFF;'

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:ital,wght@0,300;0,400;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/' + KEY + '/assets/'

STYLE = """  /* الخلفية الفاتحة المشتركة: خوخي أعلى جهة النهاية، أبيض في الوسط، رمادي مزرق أسفل جهة البداية */
  .bgl { position: absolute; inset: 0; background: linear-gradient(225deg, #FEE8D8 0%, #FFF6F0 22%, #FFFFFF 42%, #FFFFFF 62%, #F3F6F7 80%, #DCE7EA 100%); }
  html[dir="rtl"] .bgl { background: linear-gradient(135deg, #FEE8D8 0%, #FFF6F0 22%, #FFFFFF 42%, #FFFFFF 62%, #F3F6F7 80%, #DCE7EA 100%); }
  .wm { position: absolute; top: 0; inset-inline-end: 0; width: 340px; height: 320px; }
  html[dir="rtl"] .wm, html[dir="rtl"] .flip { transform: scaleX(-1); }
  .ttl { position: absolute; top: 92px; inset-inline-start: 73px; margin: 0; font-size: 52px; line-height: 1.25; font-weight: 700; color: #000; white-space: nowrap; letter-spacing: -0.5px; }
  .ttl span { font-weight: 300; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-size: 54px; }
  .bar { position: absolute; top: 181px; inset-inline-start: 73px; width: 130px; height: 4px; background: var(--accent); }
  .lead { position: absolute; margin: 0; font-size: 19px; line-height: 25px; color: var(--ink); }
  html[lang="ar"] .lead { font-size: 20px; }
  .ph { position: absolute; display: block; object-fit: cover; }
  .pill { position: absolute; display: grid; place-items: center; border-radius: 999px; color: #fff; font-size: 18px; }

  /* 1) الغلاف */
  .s1 { background: var(--navy); }
  .s1 .menu { position: absolute; top: 24px; inset-inline-end: 27px; width: 25px; height: 15px; border-top: 2px solid #fff; border-bottom: 2px solid #fff; }
  .s1 .menu::after { content: ""; position: absolute; top: 4.5px; inset-inline: 0; height: 2px; background: #fff; }
  .s1 .clogo .gap { stroke: var(--navy); }
  .s1 .clogo { position: absolute; top: 65px; inset-inline-start: 73px; width: 58px; height: 64px; color: #fff; }
  .s1 .cname { position: absolute; top: 78px; inset-inline-start: 155px; margin: 0; font-size: 14px; line-height: 19px; letter-spacing: 1.3px; color: #fff; }
  .s1 .big { position: absolute; top: 193px; inset-inline-start: 70px; margin: 0; font-size: 88px; line-height: 98px; font-weight: 700; color: #fff; white-space: nowrap; letter-spacing: -1px; }
  .s1 .big .ol { display: block; font-weight: 400; color: transparent; -webkit-text-stroke: 1.4px #fff; }
  html[lang="ar"] .s1 .big { font-size: 92px; line-height: 104px; letter-spacing: 0; top: 178px; font-weight: 800; }
  html[lang="ar"] .s1 .big .ol { font-weight: 700; }
  .s1 .obar { position: absolute; top: 443px; inset-inline-start: 74px; width: 130px; height: 4px; background: var(--accent); }
  .s1 .sub { position: absolute; top: 476px; inset-inline-start: 74px; margin: 0; font-size: 20px; letter-spacing: 2.6px; color: var(--accent); }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; font-size: 22px; }
  .s1 .lead { top: 521px; inset-inline-start: 73px; width: 540px; font-size: 20px; color: #fff; }
  html[lang="ar"] .s1 .lead { font-size: 21px; }
  .s1 .btn { position: absolute; top: 622px; inset-inline-start: 73px; width: 308px; height: 40px; border-radius: 20px; background: var(--accent); color: #fff; font-size: 20px; font-weight: 700; line-height: 40px; padding-inline-start: 19px; }
  .s1 .btn i { position: absolute; top: 4px; inset-inline-end: 7px; width: 33px; height: 33px; border-radius: 50%; background: #fff; color: var(--accent); display: grid; place-items: center; }
  .s1 .btn i svg { width: 22px; height: 22px; }
  .s1 .mark { position: absolute; top: 100px; inset-inline-end: 60px; width: 480px; height: 520px; }

  /* 2) من نحن */
  .s2 .vl { position: absolute; top: 93px; inset-inline-start: 465px; width: 1.5px; height: 570px; background: #0C0C0C; }
  .s2 .ttl, .s2 .bar { inset-inline-start: 518px; }
  .s2 .lead { top: 220px; inset-inline-start: 518px; width: 600px; }
  .s2 .ic { position: absolute; top: 314px; inset-inline-start: 518px; width: 105px; height: 116px; }
  .s2 h3 { position: absolute; top: 312px; inset-inline-start: 666px; margin: 0; font-size: 25px; font-weight: 700; color: #000; }
  .s2 .tx { position: absolute; top: 368px; inset-inline-start: 666px; width: 530px; margin: 0; font-size: 17.5px; line-height: 22.5px; color: var(--ink); }
  .s2 ul { position: absolute; top: 457px; inset-inline-start: 666px; width: 540px; margin: 0; padding: 0; list-style: none; font-size: 17.5px; line-height: 30.5px; color: var(--ink); }
  .s2 li { position: relative; padding-inline-start: 18px; }
  .s2 li::before { content: "•"; position: absolute; inset-inline-start: 0; }
  .s2 .pill { top: 626px; inset-inline-start: 666px; width: 142px; height: 36px; background: var(--accent); }
  html[lang="ar"] .s2 .tx, html[lang="ar"] .s2 ul { font-size: 18.5px; }

  /* 3) نظرة على الخدمات */
  .s3 .lead, .s8 .lead, .s9 .lead { top: 209px; inset-inline-start: 73px; width: 1125px; }
  .s3 .row { position: absolute; inset-inline-start: 73px; width: 538px; height: 104px; }
  .s3 .row .n { position: absolute; top: 18px; inset-inline-start: 0; font-size: 29px; font-weight: 700; color: var(--accent); }
  .s3 .row h3 { position: absolute; top: 6px; inset-inline-start: 65px; width: 150px; margin: 0; font-size: 22px; line-height: 29px; font-weight: 700; color: #000; }
  .s3 .row p { position: absolute; top: 0; inset-inline-start: 228px; width: 300px; margin: 0; font-size: 17.5px; line-height: 22.5px; color: var(--ink); }
  html[lang="ar"] .s3 .row p { font-size: 18.5px; }
  .s3 .r1 { top: 311px; } .s3 .r2 { top: 449px; } .s3 .r3 { top: 586px; }
  .s3 .sep { position: absolute; inset-inline-start: 73px; width: 538px; height: 1.2px; background: #E0915C; }

  /* 4) دراسة حالة */
  .s4 .lead { top: 222px; inset-inline-start: 73px; width: 430px; }
  .s4 .go { position: absolute; top: 369px; inset-inline-start: 74px; width: 44px; height: 44px; border-radius: 50%; background: var(--teal); color: #fff; display: grid; place-items: center; }
  .s4 .go svg { width: 26px; height: 26px; }
  .s4 h3 { position: absolute; top: 375px; inset-inline-start: 146px; margin: 0; font-size: 24px; font-weight: 700; color: #000; }
  .s4 .tx { position: absolute; top: 425px; inset-inline-start: 146px; width: 360px; margin: 0; font-size: 19.5px; line-height: 25.5px; color: var(--ink-2); }
  html[lang="ar"] .s4 .tx { font-size: 20px; }
  .s4 .st { position: absolute; inset-inline-start: 146px; width: 384px; height: 48px; border-bottom: 1.5px solid #000; font-size: 21px; font-weight: 700; }
  .s4 .st span { position: absolute; top: 6px; }
  .s4 .st .v { inset-inline-end: 47px; }
  .s4 .st svg { position: absolute; top: 9px; inset-inline-end: 6px; width: 24px; height: 24px; color: #000; }
  .s4 .st1 { top: 535px; color: var(--teal); } .s4 .st2 { top: 607px; color: var(--accent); }
  .s4 .card { position: absolute; border-radius: 16px; color: #fff; }
  .s4 .card h4 { position: absolute; top: 44px; inset-inline-start: 21px; margin: 0; font-size: 29px; font-weight: 300; }
  .s4 .card .num { position: absolute; top: 25px; inset-inline-end: 30px; font-size: 50px; font-weight: 300; line-height: 1.3; }
  .s4 .card p { position: absolute; top: 133px; inset-inline-start: 21px; width: 395px; margin: 0; font-size: 19px; line-height: 25.5px; }
  html[lang="ar"] .s4 .card h4 { font-weight: 400; } html[lang="ar"] .s4 .card p { font-size: 20px; }
  .s4 .c1 { top: 122px; inset-inline-start: 582px; width: 444px; height: 258px; background: var(--teal); }
  .s4 .c2 { top: 397px; inset-inline-start: 772px; width: 445px; height: 258px; background: var(--accent); }
  .s4 .ph { border-radius: 14px; }

  /* 5) قبل وبعد */
  .s5 .vl { position: absolute; top: 92px; inset-inline-start: 580px; width: 1.5px; height: 571px; background: #0C0C0C; }
  .s5 .ttl { inset-inline-start: 627px; }
  .s5 .bar { top: 233px; inset-inline-start: 627px; }
  .s5 .it { position: absolute; inset-inline-start: 627px; width: 590px; height: 160px; }
  .s5 .it .n { position: absolute; top: -4px; inset-inline-start: 0; font-size: 34px; font-weight: 700; }
  .s5 .it h3 { position: absolute; top: 2px; inset-inline-start: 64px; margin: 0; font-size: 24px; font-weight: 700; }
  .s5 .it p { position: absolute; top: 50px; inset-inline-start: 64px; width: 530px; margin: 0; font-size: 17.5px; line-height: 23px; color: var(--ink); }
  .s5 .it .e { top: 118px; }
  html[lang="ar"] .s5 .it p { font-size: 19.5px; }
  .s5 .i1 { top: 298px; color: var(--teal); } .s5 .i2 { top: 522px; color: var(--accent); }
  .s5 .sep { position: absolute; top: 478px; inset-inline-start: 627px; width: 582px; height: 1.3px; background: #222; }

  /* 6) مخطط العملية */
  .s6 .road { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  .s6 .nd { position: absolute; width: 96px; height: 96px; border-radius: 50%; background: #fff; color: #111; display: grid; place-items: center; box-shadow: 0 3px 14px rgb(0 0 0 / .12); }
  .s6 .nd svg { width: 52px; height: 52px; }
  .s6 .pt { position: absolute; width: 260px; }
  .s6 .pt h3 { margin: 0; font-size: 22px; line-height: 28px; font-weight: 400; color: var(--accent); }
  .s6 .pt p { margin: 4px 0 0; font-size: 17.5px; line-height: 23.5px; color: var(--ink-2); }
  html[lang="ar"] .s6 .pt h3 { font-weight: 500; font-size: 23px; } html[lang="ar"] .s6 .pt p { font-size: 18.5px; }
  .s6 .tr { text-align: end; }

  /* 7) باقات الأسعار */
  .s7 .ttl { line-height: 57px; top: 100px; }
  .s7 .bar { top: 233px; }
  .s7 .lead { top: 264px; inset-inline-start: 73px; width: 470px; }
  .s7 h3 { position: absolute; top: 358px; inset-inline-start: 73px; margin: 0; font-size: 28px; font-weight: 700; color: #000; }
  .s7 ul.ck { position: absolute; top: 429px; inset-inline-start: 73px; width: 470px; margin: 0; padding: 0; list-style: none; font-size: 17.5px; line-height: 30.3px; color: var(--ink); }
  .s7 ul.ck li { position: relative; padding-inline-start: 30px; }
  .s7 ul.ck li::before, .s7 .pk li::before { content: "✓"; position: absolute; inset-inline-start: 2px; font-size: 16px; }
  .s7 .pill { top: 604px; inset-inline-start: 73px; width: 145px; height: 36px; background: var(--teal); font-size: 20px; }
  .s7 .pk { position: absolute; width: 295px; border-radius: 30px; color: #fff; text-align: center; }
  .s7 .pk1 { top: 170px; inset-inline-start: 567px; height: 423px; background: var(--accent); }
  .s7 .pk2 { top: 229px; inset-inline-start: 923px; height: 424px; background: var(--teal); }
  .s7 .pk svg { position: absolute; top: 38px; inset-inline-start: 122px; width: 52px; height: 52px; }
  .s7 .pk .pr { position: absolute; top: 128px; inset-inline: 0; font-size: 66px; line-height: 84px; font-weight: 700; }
  .s7 .pk h4 { position: absolute; top: 220px; inset-inline: 0; margin: 0; font-size: 24px; line-height: 34px; font-weight: 700; }
  .s7 .pk ul { position: absolute; top: 267px; inset-inline: 0; margin: 0; padding: 0; list-style: none; font-size: 17.5px; line-height: 30.3px; }
  .s7 .pk li { position: relative; display: table; margin: 0 auto; padding-inline-start: 26px; }
  html[lang="ar"] .s7 ul.ck, html[lang="ar"] .s7 .pk ul { font-size: 18.5px; }

  /* 8) شعارات العملاء */
  .s8 .panel { position: absolute; top: 293px; inset-inline-start: 73px; width: 1121px; height: 371px; border-radius: 20px; background: var(--teal); color: #fff; }
  .s8 .panel h3 { position: absolute; top: 34px; inset-inline-start: 39px; margin: 0; font-size: 24px; font-weight: 700; }
  .s8 .lg { position: absolute; top: 120px; width: 200px; text-align: center; }
  .s8 .lg svg { display: block; width: 116px; height: 72px; margin: 0 auto; }
  .s8 .lg .gap { stroke: var(--teal); }
  .s8 .lg p { margin: 42px 0 0; font-size: 13.5px; line-height: 19px; letter-spacing: 1.5px; }
  html[lang="ar"] .s8 .lg p { letter-spacing: 0; font-size: 15px; line-height: 21px; }

  /* 9) آراء العملاء */
  .s9 .tm { position: absolute; top: 324px; width: 306px; text-align: center; }
  .s9 .tm img { position: relative; display: block; width: 214px; height: 190px; margin: 0 auto; object-fit: cover; clip-path: circle(107px at 107px 107px); }
  .s9 .tm .pill { position: relative; width: 305px; height: 48px; margin-top: 0; font-size: 22px; font-weight: 700; color: #111; background: var(--accent); }
  .s9 .tm.mid .pill { background: var(--teal); color: #fff; }
  .s9 .tm em { display: block; margin-top: 14px; font-size: 18px; line-height: 24px; color: var(--ink-2); }
  .s9 .tm p { margin: 8px auto 0; width: 300px; font-size: 20px; line-height: 25.5px; color: var(--ink-2); }
  html[lang="ar"] .s9 .tm em { font-style: normal; font-weight: 300; }

  /* 10) الدعوة إلى الإجراء */
  .s10 .lead { top: 217px; inset-inline-start: 73px; width: 1125px; }
  .s10 .cd { position: absolute; background: #fff; border-start-end-radius: 30px; box-shadow: 0 6px 22px rgb(30 40 60 / .08); color: var(--ink-2); }
  .s10 .cd svg { position: absolute; color: var(--accent); }
  .s10 .cd p { position: absolute; margin: 0; font-size: 18px; line-height: 23px; }
  html[lang="ar"] .s10 .cd p { font-size: 19px; }
  .s10 .k1 { top: 422px; inset-inline-start: 114px; width: 220px; height: 101px; }
  .s10 .k1 svg { top: 27px; inset-inline-start: 19px; width: 48px; height: 48px; }
  .s10 .k1 p { top: 25px; inset-inline-start: 92px; width: 120px; font-size: 20px; line-height: 25.5px; }
  .s10 .k2 { top: 377px; inset-inline-start: 392px; width: 219px; height: 146px; }
  .s10 .k4 { top: 377px; inset-inline-start: 946px; width: 220px; height: 146px; }
  .s10 .k2 svg, .s10 .k4 svg { top: 14px; inset-inline-start: 14px; width: 46px; height: 46px; }
  .s10 .k2 p, .s10 .k4 p { top: 77px; inset-inline-start: 15px; width: 200px; }
  .s10 .k3 { top: 307px; inset-inline-start: 669px; width: 219px; height: 216px; background: var(--teal); color: #fff; border-start-end-radius: 50px; }
  .s10 .k3 svg { top: 20px; inset-inline-start: 16px; width: 52px; height: 52px; color: #fff; }
  .s10 .k3 h4 { position: absolute; top: 89px; inset-inline-start: 17px; margin: 0; font-size: 22px; font-weight: 700; }
  .s10 .k3 p { top: 128px; inset-inline-start: 17px; width: 196px; }
  .s10 .line { position: absolute; top: 575px; inset-inline-start: 70px; width: 1141px; height: 5px; border-radius: 3px; background: #000; }
  .s10 .dot { position: absolute; top: 567.5px; width: 21px; height: 21px; border-radius: 50%; border: 2.5px solid #fff; background: var(--accent); }
  .s10 .dot.t { background: var(--teal); }
  .s10 .se { position: absolute; top: 624px; margin: 0; font-size: 24px; font-weight: 700; color: #000; }"""

# ----- شعار الوكالة الحلقي (بإحداثيات الغلاف الأصلية) -----


def _pt(cx, cy, r, a):
    t = math.radians(a)
    return '%.1f,%.1f' % (cx + r * math.cos(t), cy + r * math.sin(t))


def mark(paint):
    """حلقتان متشابكتان وقرص داخلي؛ paint معرّف التدرّج."""
    ring_b = 'M%s A151,151 0 1 0 %s' % (_pt(938, 425, 151, -39.7), _pt(938, 425, 151, 43.7))
    ring_a = 'M%s A152,152 0 1 1 %s' % (_pt(1018, 295, 152, -119.6), _pt(1018, 295, 152, 100))
    return ('<path d="%s" fill="none" stroke="url(#%s)" stroke-width="74"/>' % (ring_b, paint)
            + '<path d="%s" fill="none" stroke="url(#%s)" stroke-width="73"/>' % (ring_a, paint)
            + '<circle cx="942" cy="426" r="76" fill="url(#%s)"/>' % paint)


def watermark():
    # العلامة الباهتة أعلى جهة النهاية: الشعار نفسه مُزاحًا (+208، −305) ومقصوصًا بحافة الإطار
    return '<svg class="wm" viewBox="732 305 340 320" aria-hidden="true"><g opacity=".14">' + mark('mgw') + '</g></svg>'


GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="mg1" gradientUnits="userSpaceOnUse" x1="0" y1="105" x2="0" y2="612"><stop offset="0" stop-color="#F47B28"/><stop offset=".38" stop-color="#9E5F33"/><stop offset=".68" stop-color="#5A4536"/><stop offset=".9" stop-color="#2B3A3D"/><stop offset="1" stop-color="#15333E"/></linearGradient>'
               '<linearGradient id="mg2" gradientUnits="userSpaceOnUse" x1="0" y1="105" x2="0" y2="612"><stop offset="0" stop-color="#F67B2B"/><stop offset=".45" stop-color="#F89A5C"/><stop offset=".8" stop-color="#FDE3D2"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="mgw" gradientUnits="userSpaceOnUse" x1="0" y1="300" x2="0" y2="560"><stop offset="0" stop-color="#F47B28"/><stop offset="1" stop-color="#FCE4D3"/></linearGradient>'
               '<filter id="shd" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="4" flood-opacity=".12"/></filter>'
               '</defs>')

# ----- الأيقونات (خطية بلون currentColor) -----


def ico(body, sw=1.6, vb=48):
    return ('<svg viewBox="0 0 %d %d" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
            % (vb, vb, sw, body))


def _person(cx, cy):
    return '<circle cx="%s" cy="%s" r="3.3"/><path d="M%s %s a5.6 5.6 0 0 1 11.2 0"/>' % (cx, cy, cx - 5.6, cy + 10.5)


I_TARGET = ('<circle cx="22" cy="26" r="15"/><circle cx="22" cy="26" r="10"/><circle cx="22" cy="26" r="5"/>'
            '<path d="M22 26L38 10M33 8v6h6M36.5 4.5v6h6M22 5.5v2.5M22 44v2.5M1.5 26H4M40 26h2.5M8 12l1.8 1.8M8 40l1.8-1.8M36 40l-1.8-1.8"/>')
I_SIGN = '<path d="M24 5v37M16 42h16M24 10h12l4.5 4.5L36 19H24zM24 22H12l-4.5 4.5L12 31h12z"/>'
I_COINS = ('<path d="M3 32h6l8-3h8a2.2 2.2 0 0 1 0 4.4h-7M9 40l6 2.5h9l15-8.5a2.4 2.4 0 0 0-3-3.6l-9 5"/>'
           '<ellipse cx="35" cy="9" rx="7" ry="2.6"/><path d="M28 9v13.5c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V9M28 13.5c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6M28 18c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6"/>')
I_GROUP = _person(18, 12) + _person(30, 12) + _person(12, 27) + _person(24, 27) + _person(36, 27)
I_CHART = ('<path d="M6 40h36M6 43h36"/><rect x="9" y="24" width="6" height="16"/><rect x="21" y="20" width="6" height="20"/><rect x="33" y="15" width="6" height="25"/>'
           '<path d="M8 17l10-6 9 4 13-9"/><circle cx="8" cy="17" r="1.6"/><circle cx="18" cy="11" r="1.6"/><circle cx="27" cy="15" r="1.6"/><circle cx="40" cy="6" r="1.6"/>')
I_GLOBE = '<circle cx="24" cy="24" r="16"/><ellipse cx="24" cy="24" rx="7" ry="16"/><path d="M8 24h32M10.5 16h27M10.5 32h27M24 8v32"/>'


def _bubble(cx, cy):
    return ('<circle cx="%s" cy="%s" r="5.5"/><path d="M%s %s l1.5 3 1.5-3"/>' % (cx, cy, cx - 1.5, cy + 5.3)
            + '<path d="M%s %s l4-2.2 M%s %s l4 2.2"/>' % (cx - 2, cy, cx - 2, cy)
            + '<circle cx="%s" cy="%s" r=".9"/><circle cx="%s" cy="%s" r=".9"/><circle cx="%s" cy="%s" r=".9"/>' % (cx - 2, cy, cx + 2, cy - 2.2, cx + 2, cy + 2.2))


I_NET = _bubble(10, 15) + _bubble(24, 9) + _bubble(38, 15) + _person(13, 30) + _person(24, 30) + _person(35, 30)
I_MONEY = ('<path d="M3 33h6l7-2.5h7a2.2 2.2 0 0 1 0 4.4h-6M9 41l6 2.5h8l14-8a2.4 2.4 0 0 0-3-3.6l-8 4.5"/>'
           '<path d="M26 7h9l-2.5 4.5c4 2 6.5 5.5 6.5 9a6.5 6.5 0 0 1-6.5 6.5h-4.5a6.5 6.5 0 0 1-6.5-6.5c0-3.5 2.5-7 6.5-9z"/>'
           '<path d="M33 16.2c-.6-.8-1.5-1.1-2.4-1.1-1.3 0-2.3.7-2.3 1.7s1 1.4 2.3 1.7 2.5.8 2.5 1.9-1.1 1.8-2.5 1.8c-1 0-2-.4-2.6-1.2M30.6 13.6v1.5M30.6 22.2v1.5"/>'
           '<path d="M15 22a17 17 0 0 1 7-14M15 22l-3-3.5M15 22l3.8-2.5"/>')
I_FLAG = ('<rect x="6" y="31" width="7" height="10" rx="1.5"/><rect x="16" y="26" width="7" height="15" rx="1.5"/><rect x="26" y="20" width="7" height="21" rx="1.5"/>'
          '<path d="M29.5 20V5M29.5 5.5h8l-2.2 3.2 2.2 3.3h-8"/>')
I_TICKET1 = ('<path d="M9 12h30a3.5 3.5 0 0 1 3.5 3.5V20a4.5 4.5 0 0 0 0 9v4.5A3.5 3.5 0 0 1 39 37H9a3.5 3.5 0 0 1-3.5-3.5V29a4.5 4.5 0 0 0 0-9v-4.5A3.5 3.5 0 0 1 9 12z"/>'
             '<path d="M24 20.5l1.4 2.9 3.1.4-2.3 2.1.6 3.1-2.8-1.5-2.8 1.5.6-3.1-2.3-2.1 3.1-.4z" fill="currentColor" stroke-width="1"/>')
I_TICKET2 = ('<path d="M9 12h30a3.5 3.5 0 0 1 3.5 3.5V20a4.5 4.5 0 0 0 0 9v4.5A3.5 3.5 0 0 1 39 37H9a3.5 3.5 0 0 1-3.5-3.5V29a4.5 4.5 0 0 0 0-9v-4.5A3.5 3.5 0 0 1 9 12z"/>'
             '<path d="M24 17v2.5M24 23.2v2.6M24 29.5V32"/>')
I_ARROW = '<path d="M5 12h14M13 6l6 6-6 6"/>'
I_CHEV = '<path d="M6 9l6 6 6-6"/>'

# شعار الشركة العام (مربع منحني مفرغ) — يُستخدم في الغلاف وفي شعارات العملاء
SQUIRCLE = ('<path fill="currentColor" fill-rule="evenodd" d="M8 3C24 0 42 1 54 6C58 20 58 40 55 54C40 61 22 63 6 61C1 44 0 22 8 3Z'
            'M11 12C22 9 37 9 48 13C50 25 50 38 48 50C36 53 23 53 11 51C9 38 9 25 11 12Z"/>'
            '<path class="gap" d="M3 4L12 13M47 49L57 59" stroke-width="2.4" fill="none"/>')

LOGOS = [
    # أشرطة مائلة
    '<svg viewBox="0 0 116 72" fill="currentColor" aria-hidden="true"><polygon points="24,13 52,13 30,59 2,59"/><polygon points="59,13 87,13 65,59 37,59"/><polygon points="94,13 116,13 100,59 72,59"/></svg>',
    # مربع منحني
    '<svg viewBox="-29 -4 116 72" aria-hidden="true">' + SQUIRCLE + '</svg>',
    # شبكة أنصاف دوائر
    ('<svg viewBox="0 0 116 72" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true">'
     '<circle cx="40" cy="20" r="16"/><path d="M40 4a16 16 0 0 0 0 32z" fill="currentColor"/>'
     '<path d="M60 4h10a16 16 0 0 1 0 32H60z"/><path d="M24 40h32v16a16 16 0 0 1-32 0z"/>'
     '<circle cx="76" cy="54" r="16"/><path d="M60 54a16 16 0 0 0 32 0z" fill="currentColor"/></svg>'),
    # شيفرون متشابك
    ('<svg viewBox="-8 0 100 84" fill="none" stroke="currentColor" stroke-width="12" stroke-linejoin="miter" stroke-miterlimit="4" aria-hidden="true">'
     '<path d="M78 14H42L24 29l18 14h16"/><path d="M42 43h16l18 14-18 15H22"/>'
     '</svg>'),
]


def ttl(tok):
    return '<h2 class="ttl">§%s§</h2><div class="bar"></div>' % tok


BG = '<div class="bgl"></div>'

# ----- الشرائح -----
S1 = ('\n    <div class="menu" aria-hidden="true"></div>'
      '\n    <svg class="clogo" viewBox="0 0 58 64" aria-hidden="true">' + SQUIRCLE + '</svg>'
      '\n    <p class="cname">§C_LOGO1§<br>§C_LOGO2§</p>'
      '\n    <svg class="mark flip" viewBox="740 100 480 520" aria-hidden="true">' + mark('mg1') + '</svg>'
      '\n    <h1 class="big">§COVER1§<span class="ol">§COVER2§</span></h1>'
      '\n    <div class="obar"></div><p class="sub">§COVER_SUB§</p>'
      '\n    <p class="lead">§COVER_P§</p>'
      '\n    <div class="btn">§EDIT§<i class="flip">' + ico(I_ARROW, 2.6, 24) + '</i></div>\n  ')

S2 = ('\n    ' + BG + '\n    <img class="ph" src="' + A + 'about-team.jpg" alt="§ALT_TEAM§" style="top:89px;inset-inline-start:73px;width:313px;height:573px">'
      '\n    <div class="vl"></div>\n    ' + ttl('T2') +
      '\n    <p class="lead">§LEAD_S§</p>'
      '\n    <svg class="ic" viewBox="750 105 457 505" aria-hidden="true">' + mark('mg2') + '</svg>'
      '\n    <h3>§EDIT§</h3><p class="tx">§P2§</p>'
      '\n    <ul><li>§B1§</li><li>§B2§</li><li>§B1§</li></ul>'
      '\n    <div class="pill">§EDIT§</div>\n  ')


def s3row(n, top):
    return '<div class="row r%d"><span class="n">0%d</span><h3>§EDIT_YOUR§</h3><p>§P3§</p></div>' % (n, n)


S3 = ('\n    ' + BG + watermark() + '\n    ' + ttl('T3') + '\n    <p class="lead">§LEAD_L§</p>'
      '\n    ' + s3row(1, 311) + '<div class="sep" style="top:414px"></div>' + s3row(2, 449) + '<div class="sep" style="top:551px"></div>' + s3row(3, 586)
      + '\n    <img class="ph" src="' + A + 'service-1.jpg" alt="§ALT_S1§" style="top:287px;inset-inline-start:700px;width:248px;height:374px">'
      + '<img class="ph" src="' + A + 'service-2.jpg" alt="§ALT_S2§" style="top:287px;inset-inline-start:959px;width:248px;height:202px">'
      + '<img class="ph" src="' + A + 'service-3.jpg" alt="§ALT_S3§" style="top:502px;inset-inline-start:959px;width:248px;height:159px">\n  ')

S4 = ('\n    ' + BG + '\n    ' + ttl('T4') + '\n    <p class="lead">§LEAD_S§</p>'
      '\n    <div class="go"><span class="flip" style="display:grid">' + ico(I_ARROW, 2.4, 24) + '</span></div><h3>§EDIT§</h3><p class="tx">§P4§</p>'
      '\n    <div class="st st1"><span>§EDIT§</span><span class="v"><bdi dir="ltr">65%</bdi></span>' + ico(I_CHEV, 2.6, 24) + '</div>'
      '<div class="st st2"><span>§EDIT§</span><span class="v"><bdi dir="ltr">80%</bdi></span>' + ico(I_CHEV, 2.6, 24) + '</div>'
      '\n    <div class="card c1"><h4>§EDIT§</h4><span class="num"><bdi dir="ltr">1200+</bdi></span><p>§P4C§</p></div>'
      '\n    <img class="ph" src="' + A + 'case-1.jpg" alt="§ALT_C1§" style="top:122px;inset-inline-start:1038px;width:173px;height:258px">'
      '\n    <img class="ph" src="' + A + 'case-2.jpg" alt="§ALT_C2§" style="top:397px;inset-inline-start:582px;width:173px;height:258px">'
      '\n    <div class="card c2"><h4>§EDIT§</h4><span class="num"><bdi dir="ltr">2500+</bdi></span><p>§P4C§</p></div>\n  ')


def s5item(n, cls, tok):
    return ('<div class="it i%d"><span class="n">0%d</span><h3>§%s§</h3><p>§P5§</p><p class="e">§EDIT§</p></div>' % (n, n, tok))


S5 = ('\n    ' + BG
      + '\n    <img class="ph" src="' + A + 'before.jpg" alt="§ALT_B§" style="top:92px;inset-inline-start:69px;width:477px;height:270px">'
      + '<img class="ph" src="' + A + 'after.jpg" alt="§ALT_A§" style="top:388px;inset-inline-start:69px;width:477px;height:270px">'
      + '\n    <div class="vl"></div>\n    ' + ttl('T5')
      + '\n    ' + s5item(1, 'i1', 'BEFORE') + '<div class="sep"></div>' + s5item(2, 'i2', 'AFTER') + '\n  ')

# مخطط العملية: طريق برتقالي بخط متقطع، دائرة مركزها (960، 457) ونصف قطرها 212
ROAD_D = 'M-20,245 H960 A212,212 0 0 1 1172,457 A212,212 0 0 1 960,669 A212,212 0 0 1 748,457 L748,433'
ROAD = ('<svg class="road flip" viewBox="0 0 1280 720" aria-hidden="true">'
        '<path d="%s" fill="none" stroke="#F67B2B" stroke-width="42" stroke-linecap="round"/>'
        '<path d="%s" fill="none" stroke="#fff" stroke-width="2.6" stroke-dasharray="13 10" stroke-dashoffset="4"/></svg>'
        % (ROAD_D, ROAD_D.replace('L748,433', 'L748,440')))
NODES = [(133, 250, I_TARGET), (463, 250, I_SIGN), (793, 250, I_COINS), (1072, 278, I_GROUP), (1170, 457, I_CHART),
         (1076, 635, I_GLOBE), (875, 655, I_NET), (754, 513, I_MONEY)]


def node(cx, cy, body):
    return '<div class="nd" style="top:%dpx;inset-inline-start:%dpx">%s</div>' % (cy - 48, cx - 48, ico(body, 1.5))


def pt(x, y, extra=''):
    return '<div class="pt%s" style="top:%dpx;%s"><h3>§EDIT§</h3><p>§P6§</p></div>' % (extra, y, x)


S6 = ('\n    ' + BG + '\n    ' + ttl('T6') + '\n    ' + ROAD + '\n    ' + ''.join(node(*n) for n in NODES)
      + '\n    ' + ''.join(pt('inset-inline-start:%dpx' % x, y) for x in (87, 417) for y in (324, 459, 594))
      + pt('inset-inline-end:439px', 71, ' tr') + pt('inset-inline-end:161px', 71, ' tr') + '\n  ')


def pk(n, icon, price):
    return ('<div class="pk pk%d">%s<div class="pr"><bdi dir="ltr">%s</bdi></div><h4>§EDIT§</h4>'
            '<ul><li>§PK1§</li><li>§PK2§</li><li>§PK1§</li><li>§PK2§</li></ul></div>' % (n, ico(icon, 3), price))


S7 = ('\n    ' + BG + watermark() + '\n    <h2 class="ttl">§T7A§<br>§T7B§</h2><div class="bar"></div>'
      '\n    <p class="lead">§P7A§<br>§P7B§</p>\n    <h3>§EDIT§</h3>'
      '\n    <ul class="ck"><li>§CK1§</li><li>§CK2§</li><li>§CK1§</li><li>§CK2§</li></ul>'
      '\n    <div class="pill">§ADD§</div>'
      '\n    ' + pk(1, I_TICKET1, '$99') + pk(2, I_TICKET2, '$299') + '\n  ')

S8 = ('\n    ' + BG + watermark() + '\n    ' + ttl('T8') + '\n    <p class="lead">§LEAD_L§</p>'
      '\n    <div class="panel"><h3>§CLIENTS§</h3>'
      + ''.join('<div class="lg" style="inset-inline-start:%dpx">%s<p>§CL_LOGO1§<br>§C_LOGO2§</p></div>' % (cx - 73 - 100, svg)
                for cx, svg in zip((265, 495, 730, 967), LOGOS))
      + '</div>\n  ')


def tm(n, cx, mid=False):
    return ('<div class="tm%s" style="inset-inline-start:%dpx"><img src="%sperson-%d.jpg" alt="§ALT_P%d§"><div class="pill">§EDIT§</div>'
            '<em>§ADD§</em><p>§P9§</p></div>' % (' mid' if mid else '', cx - 153, A, n, n))


S9 = ('\n    ' + BG + '\n    ' + ttl('T9') + '\n    <p class="lead">§LEAD_L§</p>'
      '\n    ' + tm(1, 258) + tm(2, 640, True) + tm(3, 1017) + '\n  ')

S10 = ('\n    ' + BG + '\n    ' + ttl('T10') + '\n    <p class="lead">§LEAD_L§</p>'
       '\n    <div class="cd k1">' + ico(I_TARGET, 1.6) + '<p>§K1§</p></div>'
       '<div class="cd k2">' + ico(I_SIGN, 1.6) + '<p>§K2§</p></div>'
       '<div class="cd k3">' + ico(I_MONEY, 1.6) + '<h4>§EDIT§</h4><p>§K2§</p></div>'
       '<div class="cd k4">' + ico(I_FLAG, 1.6) + '<p>§K2§</p></div>'
       '\n    <div class="line"></div>'
       + ''.join('<div class="dot%s" style="inset-inline-start:%dpx"></div>' % (' t' if x == 778 else '', x - 10.5) for x in (224, 501, 778, 1055))
       + '\n    <p class="se" style="inset-inline-start:70px">§START§</p><p class="se" style="inset-inline-end:83px">§END§</p>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10]

_SMP = 'This is a sample text. Insert your desired text here.'
_SMP_AR = 'هذا نص توضيحي. أدرج النص المطلوب هنا.'

STR = {
    'en': {
        'C_LOGO1': 'YOUR COMPANY', 'C_LOGO2': 'LOGO HERE', 'CL_LOGO1': 'COMPANY',
        'COVER1': 'DIGITAL AGENCY', 'COVER2': 'PORTFOLIO', 'COVER_SUB': 'PRESENTATION TEMPLATE',
        'COVER_P': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here.',
        'EDIT': 'Edit Text Here', 'EDIT_YOUR': 'Edit Your Text Here', 'ADD': 'Add Text',
        'T2': '<b>About Us</b> <span>Slide</span>',
        'LEAD_S': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text.',
        'P2': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text. This is a sample text. Insert your desired text here.',
        'B1': _SMP, 'B2': 'You can add sample text. Insert your sample text here.',
        'T3': '<b>Service Overview</b> <span>Slide</span>',
        'LEAD_L': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your desired text here.',
        'P3': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your text here.',
        'T4': '<b>Case Study</b> <span>Slide</span>',
        'P4': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here.',
        'P4C': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your text here. This is a sample text.',
        'T5': '<b>Before &amp; After</b> <span>Slide</span>', 'BEFORE': 'BEFORE', 'AFTER': 'AFTER',
        'P5': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text.',
        'T6': 'Process Diagram', 'P6': 'This is a sample text. Insert your desired text here.',
        'T7A': 'Pricing', 'T7B': 'Packages',
        'P7A': 'This is a sample text. Insert your text here.', 'P7B': 'You can add text. Insert your text here.',
        'CK1': 'This is a sample text. Insert your text here.', 'CK2': 'You can add sample text. Insert your text here.',
        'PK1': 'This is a sample text.', 'PK2': 'You can add sample text.',
        'T8': '<b>Client Logos</b> <span>Slide</span>', 'CLIENTS': 'Client Logos',
        'T9': '<b>Testimonials</b> <span>Slide</span>', 'P9': _SMP,
        'T10': '<b>Call-To-Action</b> <span>Slide</span>',
        'K1': 'This is a sample text.', 'K2': 'This is a sample text. Insert your text here.',
        'START': 'Start', 'END': 'End',
        'ALT_TEAM': 'Team meeting around laptops', 'ALT_S1': 'Presenting a chart on a screen', 'ALT_S2': 'Developer writing code',
        'ALT_S3': 'Team reviewing a dashboard', 'ALT_C1': 'Design workstation with monitors', 'ALT_C2': 'Logo design on paper',
        'ALT_B': 'Old website design', 'ALT_A': 'New website design',
        'ALT_P1': 'Client portrait', 'ALT_P2': 'Client portrait', 'ALT_P3': 'Client portrait',
    },
    'ar': {
        'C_LOGO1': 'شعار شركتك', 'C_LOGO2': 'هنا', 'CL_LOGO1': 'شعار الشركة',
        'COVER1': 'وكالة رقمية', 'COVER2': 'معرض الأعمال', 'COVER_SUB': 'قالب عرض تقديمي',
        'COVER_P': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا.',
        'EDIT': 'حرّر النص هنا', 'EDIT_YOUR': 'حرّر نصك هنا', 'ADD': 'أضف نصًا',
        'T2': '<span>شريحة</span> <b>من نحن</b>',
        'LEAD_S': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي.',
        'P2': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي. هذا نص توضيحي. أدرج النص المطلوب هنا.',
        'B1': _SMP_AR, 'B2': 'يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا.',
        'T3': '<span>شريحة</span> <b>نظرة على الخدمات</b>',
        'LEAD_L': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج النص المطلوب هنا.',
        'P3': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك هنا.',
        'T4': '<span>شريحة</span> <b>دراسة حالة</b>',
        'P4': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا.',
        'P4C': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك هنا. هذا نص توضيحي.',
        'T5': '<span>شريحة</span> <b>قبل وبعد</b>', 'BEFORE': 'قبل', 'AFTER': 'بعد',
        'P5': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي.',
        'T6': 'مخطط العملية', 'P6': _SMP_AR,
        'T7A': 'باقات', 'T7B': 'الأسعار',
        'P7A': 'هذا نص توضيحي. أدرج نصك هنا.', 'P7B': 'يمكنك إضافة نص. أدرج نصك هنا.',
        'CK1': 'هذا نص توضيحي. أدرج نصك هنا.', 'CK2': 'يمكنك إضافة نص توضيحي. أدرج نصك هنا.',
        'PK1': 'هذا نص توضيحي.', 'PK2': 'يمكنك إضافة نص توضيحي.',
        'T8': '<span>شريحة</span> <b>شعارات العملاء</b>', 'CLIENTS': 'شعارات العملاء',
        'T9': '<span>شريحة</span> <b>آراء العملاء</b>', 'P9': _SMP_AR,
        'T10': '<span>شريحة</span> <b>الدعوة إلى الإجراء</b>',
        'K1': 'هذا نص توضيحي.', 'K2': 'هذا نص توضيحي. أدرج نصك هنا.',
        'START': 'البداية', 'END': 'النهاية',
        'ALT_TEAM': 'اجتماع فريق حول الحواسيب', 'ALT_S1': 'عرض رسم بياني على الشاشة', 'ALT_S2': 'مطوّر يكتب الشيفرة',
        'ALT_S3': 'فريق يراجع لوحة متابعة', 'ALT_C1': 'محطة تصميم بشاشات', 'ALT_C2': 'تصميم شعار على الورق',
        'ALT_B': 'تصميم الموقع القديم', 'ALT_A': 'تصميم الموقع الجديد',
        'ALT_P1': 'صورة عميل', 'ALT_P2': 'صورة عميل', 'ALT_P3': 'صورة عميل',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🎨',
    'name': 'معرض أعمال وكالة رقمية', 'nameEn': 'Digital Agency Portfolio',
    'description': 'عشر شرائح لوكالة رقمية: غلاف، من نحن، الخدمات، دراسة حالة، قبل وبعد، العملية، الأسعار، العملاء، الآراء، والدعوة',
    'descriptionEn': 'Ten agency slides: cover, about, services, case study, before/after, process, pricing, clients, testimonials, CTA',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'من نحن', 'titleEn': 'About Us'},
        {'title': 'نظرة على الخدمات', 'titleEn': 'Service Overview'},
        {'title': 'دراسة حالة', 'titleEn': 'Case Study', 'needsData': True},
        {'title': 'قبل وبعد', 'titleEn': 'Before & After'},
        {'title': 'مخطط العملية', 'titleEn': 'Process Diagram'},
        {'title': 'باقات الأسعار', 'titleEn': 'Pricing Packages', 'needsData': True},
        {'title': 'شعارات العملاء', 'titleEn': 'Client Logos'},
        {'title': 'آراء العملاء', 'titleEn': 'Testimonials'},
        {'title': 'الدعوة إلى الإجراء', 'titleEn': 'Call-To-Action'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت لمعرض أعمال وكالة رقمية: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور والألوان، وغيّر النصوص والأرقام فقط (أرقام دراسة الحالة ونسبها وأسعار الباقات).',
}
