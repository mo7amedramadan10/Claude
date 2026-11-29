# -*- coding: utf-8 -*-
# نموذج «وكالة التأمين»: اثنتا عشرة شريحة بهوية ذهبية وكحلية وفقاعات زخرفية رمادية زرقاء.
# كل الزخارف (الكتل والفقاعات والحلقات) طبقات SVG بحجم الإطار تنعكس كاملة في العربية بالصنف mir،
# والنصوص والبطاقات عناصر HTML بإحداثيات منطقية تنعكس تلقائيًا.
import math

KEY = 'sl-insurance-agency'
TITLE = {'ar': 'وكالة التأمين', 'en': 'Insurance Agency'}
COMMENT = ('نموذج «وكالة التأمين»: غلاف بصورة دائرية، محتويات، من نحن، الفريق، الخدمات، الحلول الشخصية وحلول الأعمال، '
           'رحلة العميل، ميزة المطالبات، التقنية، آراء العملاء، والختام. الزخارف SVG مرآتها في العربية بالصنف mir.')
VARS = ('--ink: #111111; --ink-2: #1E1E1E; --accent: #C29F62; --gold: #C29F62; --gold-2: #C4A46E; --beige: #DDCBA7; '
        '--navy: #37515E; --blue: #829FCB; --green: #0DAC76; --slate: #3C4C54; --logo-tx: #AEC1CB; --bg: #FFFFFF;')
FONTS = {
    'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">',
    'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">',
}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

STYLE = """  /* طبقات الزخرفة بحجم الإطار؛ تنعكس أفقيًا في العربية */
  .layer { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }
  html[dir="rtl"] .mir { transform: scaleX(-1); }
  .b0 { fill: url(#bub0); } .b1 { fill: url(#bub1); } .b2 { fill: url(#bub2); } .b3 { fill: url(#bub3); }
  .navy { fill: var(--navy); } .beige { fill: var(--beige); }
  /* الترويسة المشتركة: اسم الشركة ثم عنوان بسطرين (غامق ثم خفيف) */
  .co { position: absolute; top: 110px; inset-inline-start: 111px; margin: 0; font-size: 15px; font-weight: 400; letter-spacing: 2.6px; line-height: 18px; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 17px; font-weight: 500; }
  .tt { position: absolute; top: 140px; inset-inline-start: 110px; margin: 0; font-size: 46px; line-height: 57px; color: var(--gold); white-space: nowrap; }
  .tt b { display: block; font-weight: 700; } .tt span { display: block; font-weight: 300; color: var(--gold-2); }
  html[lang="ar"] .tt b { font-weight: 800; } html[lang="ar"] .tt span { font-weight: 400; }
  .lead { position: absolute; margin: 0; font-size: 21px; line-height: 29.5px; color: var(--ink); }
  html[lang="ar"] .lead { font-size: 22px; }
  .h { margin: 0; font-size: 19px; font-weight: 700; line-height: 24.5px; color: #000; }
  .p { margin: 0; font-size: 17px; line-height: 23px; color: var(--ink-2); }
  html[lang="ar"] .h { font-size: 20px; } html[lang="ar"] .p { font-size: 18px; }
  .ic svg { display: block; width: 100%; height: 100%; }
  /* 1) الغلاف */
  .s1 .ring { position: absolute; top: 190px; inset-inline-start: 715px; width: 630px; height: 630px; border-radius: 50%; background: linear-gradient(225deg, #D3DDE3 35%, #E9EFF2 62%, #FFFFFF 82%); }
  .s1 .photo { position: absolute; top: 210px; inset-inline-start: 738px; width: 542px; height: 510px; object-fit: cover; clip-path: circle(300px at 300px 300px); }
  html[dir="rtl"] .s1 .photo { transform: scaleX(-1); }
  .s1 .big { position: absolute; top: 152px; inset-inline-start: 110px; margin: 0; font-size: 64px; line-height: 77px; font-weight: 700; color: var(--gold); letter-spacing: .3px; }
  html[lang="ar"] .s1 .big { font-weight: 800; font-size: 72px; }
  .s1 .sub { position: absolute; top: 340px; inset-inline-start: 111px; margin: 0; font-size: 28px; line-height: 36px; font-weight: 400; letter-spacing: 2.9px; color: var(--slate); white-space: nowrap; }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; font-size: 32px; }
  .logo { position: absolute; display: flex; align-items: center; gap: 32px; }
  .logo .mk { width: 60px; height: 64px; color: var(--beige); flex: none; }
  .logo p { margin: 0; font-size: 14.5px; line-height: 20px; letter-spacing: 1.3px; color: var(--logo-tx); }
  html[lang="ar"] .logo p { letter-spacing: 0; font-size: 16px; line-height: 22px; }
  .s1 .logo { top: 594px; inset-inline-start: 109px; }
  /* 2) المحتويات */
  .s2 .toc { position: absolute; display: flex; align-items: center; }
  .s2 .toc .n { width: 76px; font-size: 30px; font-weight: 300; color: var(--blue); line-height: 1; }
  .s2 .toc .t { font-size: 25px; font-weight: 400; color: #000; line-height: 1; white-space: nowrap; }
  .s2 .c1 { inset-inline-start: 119px; } .s2 .c2 { inset-inline-start: 497px; }
  .s2 .r1 { top: 272px; } .s2 .r2 { top: 388px; } .s2 .r3 { top: 504px; }
  /* 3) من نحن */
  .s3 .stat { position: absolute; inset-inline-start: 120px; display: flex; gap: 20px; }
  .s3 .stat .num { margin: 0; font-size: 39px; line-height: 44px; font-weight: 700; color: var(--beige); white-space: nowrap; }
  .s3 .stat .num sup { font-size: 22px; vertical-align: 15px; margin-inline-start: 3px; }
  .s3 .stat .h { color: #fff; } .s3 .stat .p { color: #fff; margin-top: 13px; width: 214px; }
  .s3 .st1 { top: 348px; } .s3 .st1 .tx { margin-inline-start: 20px; } .s3 .st2 { top: 505px; gap: 22px; } .s3 .st2 .tx { padding-top: 7px; }
  .s3 .col { position: absolute; width: 250px; }
  .s3 .col .our { margin: 0 0 32px; font-size: 33px; line-height: 44px; font-weight: 400; color: #000; }
  .s3 .col .our b { display: block; font-weight: 700; }
  html[lang="ar"] .s3 .col .our b { font-weight: 800; }
  .s3 .col .p { margin: 13px 0 72px; width: 230px; }
  .s3 .v { top: 172px; inset-inline-start: 630px; } .s3 .v .our b { color: var(--gold); }
  .s3 .m { top: 238px; inset-inline-start: 942px; } .s3 .m .our b { color: var(--blue); }
  .s3 .col .it { margin-inline-start: 4px; }
  .s3 .m .it { margin-inline-start: 0; }
  /* 4) الفريق */
  .s4 .mem { position: absolute; top: 299px; width: 190px; }
  .s4 .mem img { display: block; width: 189px; height: 212px; object-fit: cover; border-radius: 38px; }
  .s4 .mem .nm { margin: 22px 0 0 7px; margin-inline-start: 7px; margin-inline-end: 0; font-size: 19px; line-height: 25px; font-weight: 700; color: var(--beige); }
  .s4 .mem .rl { margin: 10px 0 0; margin-inline-start: 7px; font-size: 18px; line-height: 23px; color: #fff; }
  html[lang="ar"] .s4 .mem .nm { font-size: 20px; } html[lang="ar"] .s4 .mem .rl { font-size: 19px; }
  .s4 .m1 { inset-inline-start: 111px; } .s4 .m2 { inset-inline-start: 346px; } .s4 .m3 { inset-inline-start: 582px; } .s4 .m4 { inset-inline-start: 817px; }
  .s4 .m2 .nm, .s4 .m2 .rl { margin-inline-start: 10px; } .s4 .m3 .nm, .s4 .m3 .rl, .s4 .m4 .nm, .s4 .m4 .rl { margin-inline-start: 10px; }
  /* 5) الخدمات الأساسية */
  .s5 .card { position: absolute; top: 392px; width: 192px; }
  .s5 .card .p { margin-top: 14px; }
  .s5 .k1 { inset-inline-start: 143px; } .s5 .k2 { inset-inline-start: 516px; } .s5 .k3 { inset-inline-start: 895px; }
  .s5 .k2 .h, .s5 .k2 .p, .s5 .k3 .h, .s5 .k3 .p { color: #fff; }
  .s5 .ic { position: absolute; top: 428px; width: 46px; height: 46px; color: #fff; }
  .s5 .i1 { inset-inline-start: 370px; } .s5 .i2 { inset-inline-start: 744px; } .s5 .i3 { inset-inline-start: 1112px; }
  /* 6) الحلول الشخصية */
  .s6 .pc { position: absolute; top: 281px; width: 250px; height: 350px; }
  .s6 .pc .top { height: 157px; padding: 82px 0 0; padding-inline-start: 24px; border-start-start-radius: 30px; }
  .s6 .pc .bot { height: 193px; padding: 29px 20px 0 24px; padding-inline-start: 24px; padding-inline-end: 20px; background: linear-gradient(180deg, rgb(224 228 232 / .88) 0%, rgb(240 242 244 / .55) 55%, rgb(255 255 255 / 0) 100%); }
  .s6 .pc .h { width: 170px; } .s6 .pc .p { width: 168px; }
  .s6 .pc .dot { position: absolute; top: -12px; inset-inline-end: -15px; width: 70px; height: 70px; border-radius: 50%; background: #fff; }
  .s6 .pc .dot::after { content: ""; position: absolute; inset: 8px; border-radius: 50%; background: #E6E6E6; }
  .s6 .q1 { inset-inline-start: 111px; } .s6 .q1 .top { background: var(--beige); }
  .s6 .q2 { inset-inline-start: 394px; } .s6 .q2 .top { background: var(--blue); }
  .s6 .q3 { inset-inline-start: 677px; } .s6 .q3 .top { background: var(--navy); }
  .s6 .q4 { inset-inline-start: 960px; } .s6 .q4 .top { background: var(--green); }
  .s6 .q2 .h, .s6 .q3 .h, .s6 .q4 .h { color: #fff; }
  /* 7) حلول الأعمال */
  .s7 .ph1 { position: absolute; top: 0; inset-inline-start: 561px; width: 396px; height: 197px; object-fit: cover; clip-path: circle(198px at 50% -1px); }
  .s7 .ph2 { position: absolute; top: 159px; inset-inline-start: 793px; width: 419px; height: 419px; object-fit: cover; border-radius: 50%; }
  .s7 .lead { top: 296px; inset-inline-start: 115px; width: 560px; }
  .s7 .wc { position: absolute; top: 381px; width: 213px; height: 260px; padding: 59px 20px 0; padding-inline-start: 21px; background: #fff; border: 2px solid #EFE7D8; border-radius: 36px; box-shadow: 0 7px 12px rgb(0 0 0 / .13); }
  .s7 .wc .p { margin-top: 20px; width: 170px; }
  .s7 .w1 { inset-inline-start: 114px; } .s7 .w2 { inset-inline-start: 365px; } .s7 .w3 { inset-inline-start: 616px; }
  /* 8) رحلة العميل */
  .s8 .num { position: absolute; top: 278px; margin: 0; font-size: 60px; line-height: 70px; font-weight: 300; color: var(--blue); }
  .s8 .stp { position: absolute; top: 293px; width: 136px; height: 136px; border-radius: 50%; background: #fff; border: 3px solid var(--beige); display: grid; place-items: center; }
  .s8 .stp .ic { width: 50px; height: 50px; color: var(--gold); }
  .s8 .vl { position: absolute; top: 429px; width: 3px; height: 140px; background: linear-gradient(180deg, #E2D4B8, rgb(226 212 184 / 0)); }
  .s8 .tx { position: absolute; top: 500px; width: 170px; text-align: end; }
  .s8 .tx .p { margin-top: 9px; }
  /* 9) ميزة المطالبات */
  .s9 .lead { top: 296px; inset-inline-start: 115px; width: 320px; }
  .s9 .pill { position: absolute; width: 396px; height: 123px; }
  .s9 .pill .cl { position: absolute; top: 8px; inset-inline-start: 0; width: 140px; height: 106px; border-radius: 53px; }
  .s9 .pill .ck { position: absolute; top: 46px; inset-inline-start: 26px; width: 31px; height: 31px; }
  .s9 .pill .wh { position: absolute; top: 0; inset-inline-start: 75px; width: 320px; height: 123px; border-radius: 62px; background: #fff; border: 3px solid; box-shadow: 0 9px 12px rgb(0 0 0 / .14); padding: 22px 0 0; padding-inline-start: 37px; }
  .s9 .pill .p { margin-top: 8px; }
  .s9 .l1 { top: 514px; inset-inline-start: 199px; } .s9 .l2 { top: 374px; inset-inline-start: 463px; } .s9 .l3 { top: 227px; inset-inline-start: 637px; } .s9 .l4 { top: 75px; inset-inline-start: 799px; }
  .s9 .l1 .cl { background: var(--beige); } .s9 .l1 .wh { border-color: var(--beige); } .s9 .l1 .ck { color: var(--beige); }
  .s9 .l2 .cl, .s9 .l3 .cl { background: var(--blue); } .s9 .l2 .wh, .s9 .l3 .wh { border-color: var(--blue); } .s9 .l2 .ck, .s9 .l3 .ck { color: var(--blue); }
  .s9 .l4 .cl { background: var(--navy); } .s9 .l4 .wh { border-color: var(--navy); } .s9 .l4 .ck { color: var(--navy); }
  /* 10) التقنية */
  .s10 .co { color: #fff; }
  .s10 .tt span { color: #C9AE7D; }
  .s10 .lead { top: 296px; inset-inline-start: 115px; width: 520px; color: #fff; }
  .s10 .photo { position: absolute; top: 0; inset-inline-start: 761px; width: 519px; height: 433px; object-fit: cover; }
  .s10 .box { position: absolute; top: 433px; inset-inline-start: 343px; width: 937px; height: 213px; background: #E3E3E3; border-inline-start: 42px solid var(--beige); }
  .s10 .tc { position: absolute; top: 470px; width: 215px; }
  .s10 .tc .p { margin-top: 20px; }
  .s10 .t1 { inset-inline-start: 427px; } .s10 .t2 { inset-inline-start: 702px; } .s10 .t3 { inset-inline-start: 978px; }
  /* 11) آراء العملاء */
  .s11 .qm { position: absolute; width: 52px; height: 40px; color: #E0CCA6; }
  .s11 .qt { position: absolute; margin: 0; width: 186px; font-size: 19px; line-height: 25.5px; color: var(--ink); }
  html[lang="ar"] .s11 .qt { font-size: 19px; }
  .s11 .who { position: absolute; margin: 0; font-size: 19px; line-height: 25px; color: var(--ink); white-space: nowrap; }
  .s11 .who b { display: block; font-weight: 700; color: #000; }
  /* 12) الختام */
  .s12 .tt { top: 146px; } .s12 .tt span { font-size: 50px; color: var(--blue); margin-top: 4px; }
  .s12 .lead { top: 296px; inset-inline-start: 115px; width: 396px; }
  .s12 .logo { top: 102px; inset-inline-start: 1001px; gap: 32px; }
  .s12 .ci { position: absolute; inset-inline-start: 682px; width: 52px; height: 52px; color: var(--beige); }
  .s12 .cx { position: absolute; inset-inline-start: 762px; }
  .s12 .cx .lb { margin: 0; font-size: 23px; line-height: 30px; font-weight: 700; color: var(--blue); }
  .s12 .cx .vl { margin: 8px 0 0; font-size: 20px; line-height: 26px; color: var(--ink); }
  .s12 .hr { position: absolute; inset-inline-start: 683px; width: 197px; height: 1px; background: #222; }"""

# ---------------- أدوات مساعدة ----------------
def bubbles(lst):
    """فقاعات رمادية زرقاء: (cx, cy, r, tone) — tone من 0 (الأغمق) إلى 3 (الأفتح)."""
    return ''.join('<circle class="b%d" cx="%d" cy="%d" r="%d"/>' % (t, x, y, r) for x, y, r, t in lst)


def layer(inner, extra=''):
    return '<svg class="layer mir%s" viewBox="0 0 1280 720" aria-hidden="true">%s</svg>' % (extra, inner)


def rpoly(pts, r):
    """مضلّع بزوايا مدوّرة بمنحنيات تربيعية."""
    n = len(pts); d = ''
    for i in range(n):
        p0, v, p1 = pts[i - 1], pts[i], pts[(i + 1) % n]
        def toward(a, b):
            dx, dy = a[0] - b[0], a[1] - b[1]; L = math.hypot(dx, dy)
            return (b[0] + dx / L * r, b[1] + dy / L * r)
        a, b = toward(p0, v), toward(p1, v)
        d += ('M' if i == 0 else 'L') + '%.1f,%.1f Q%.1f,%.1f %.1f,%.1f ' % (a[0], a[1], v[0], v[1], b[0], b[1])
    return d + 'Z'


def arc(cx, cy, r, a0, a1):
    """قوس دائري من الزاوية a0 إلى a1 (بالدرجات، باتجاه عقارب الساعة على الشاشة)."""
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return 'M%.1f,%.1f A%d,%d 0 %d 1 %.1f,%.1f' % (x0, y0, r, r, large, x1, y1)


def img(name, cls, alt):
    return '<img class="%s" src="/templates/freeform/%s/assets/%s.jpg" alt="%s">' % (cls, KEY, name, alt)


HEAD = '<p class="co">§CO§</p>'


def title(n):
    return '<h1 class="tt"><b>§T%dA§</b><span>§T%dB§</span></h1>' % (n, n)


ICONS = {
    # شعار مجرد: مربّع مدوّر منحرف بخط سميك
    'logo': '<svg viewBox="0 0 60 64" fill="none" stroke="currentColor" stroke-width="9" stroke-linejoin="round" aria-hidden="true"><path d="M14 9 C25 4 42 5 50 9 C56 13 56 30 52 46 C50 54 44 56 34 56 C22 56 12 57 8 52 C4 46 5 30 7 18 C8 12 10 10 14 9 Z"/></svg>',
    'car': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7.5 1.2c.5.9 1 1.5 1 2.1a1 1 0 0 1-2 0c0-.6.5-1.2 1-2.1zm4.5 0c.5.9 1 1.5 1 2.1a1 1 0 0 1-2 0c0-.6.5-1.2 1-2.1zm4.5 0c.5.9 1 1.5 1 2.1a1 1 0 0 1-2 0c0-.6.5-1.2 1-2.1z"/><path d="M7.2 7.5h9.6c.7 0 1.2.4 1.5 1l1.4 3.4c.9.3 1.5 1.1 1.5 2.1v4.2c0 .5-.4.8-.8.8H19v1.4c0 .6-.4 1-1 1h-1.3c-.6 0-1-.4-1-1V19H8.3v1.4c0 .6-.4 1-1 1H6c-.6 0-1-.4-1-1V19h-1.4c-.4 0-.8-.3-.8-.8V14c0-1 .6-1.8 1.5-2.1l1.4-3.4c.3-.6.8-1 1.5-1zm.4 1.8L6.5 12h11l-1.1-2.7zM6.2 14.2a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zm11.6 0a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z"/></svg>',
    'heart': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 21.2 3.6 13A5.3 5.3 0 0 1 12 6.1a5.3 5.3 0 0 1 8.4 6.9z"/><path fill="none" stroke="#829FCB" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" d="M4.5 13h4l1.4-3 2 6 1.6-4.2 1 1.2h5"/></svg>',
    'family': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="8.6" cy="3.6" r="1.8"/><circle cx="15.4" cy="3.6" r="1.8"/><circle cx="3.6" cy="10.4" r="1.4"/><circle cx="20.4" cy="10.4" r="1.4"/><path d="M6.8 6.3h3.6c.7 0 1.2.5 1.2 1.2v5.3h-1.1v8.4H9.1v-5.6h-1v5.6H6.7v-8.4H5.6V7.5c0-.7.5-1.2 1.2-1.2zm6.8 0h3.6c.7 0 1.2.5 1.2 1.2v5.3h-1.1v8.4h-1.4v-5.6h-1v5.6h-1.4v-8.4h-1.1V7.5c0-.7.5-1.2 1.2-1.2zM2.3 12.4h2.6c.5 0 .9.4.9.9v3.4H5v4.5H3.8v-3.2h-.4v3.2H2.2v-4.5h-.8v-3.4c0-.5.4-.9.9-.9zm16.8 0h2.6c.5 0 .9.4.9.9v3.4h-.8v4.5h-1.2v-3.2h-.4v3.2h-1.2v-4.5h-.8v-3.4c0-.5.4-.9.9-.9z"/></svg>',
    'doc': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5 1.5h9.5L19.5 6.5V22.5H5zM6.6 3.1V20.9h11.3V7.2h-4.1V3.1z"/><rect x="8.3" y="5.6" width="4" height="1.3"/><rect x="8.3" y="8.6" width="7.9" height="1.3"/><rect x="8.3" y="11.2" width="7.9" height="1.3"/><rect x="8.3" y="13.8" width="7.9" height="1.3"/><rect x="8.3" y="16.4" width="7.9" height="1.3"/></svg>',
    'folder': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M1.5 4h7l1.6 2H19c.8 0 1.4.6 1.4 1.4v1H5.3L3 17.3V5.5c0-.8.6-1.5 1.5-1.5z" opacity=".95"/><path d="M5.8 9.4h17L20.2 19H1.8z"/><circle cx="17" cy="15.8" r="3.7" fill="#fff"/><circle cx="17" cy="15.8" r="2.7" fill="none" stroke="currentColor" stroke-width="1.3"/><path d="M14.7 18.2l-2.8 3" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    'laptop': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3.2 4.5h17.6v11.7H3.2zm1.4 1.4v8.9h14.8V5.9z"/><path d="M.6 17.2h22.8v.9c0 .6-.5 1-1 1H1.6c-.6 0-1-.4-1-1z"/><g fill="none" stroke="currentColor" stroke-width=".9"><circle cx="12" cy="10.3" r="3.2"/><ellipse cx="12" cy="10.3" rx="1.4" ry="3.2"/><path d="M8.8 10.3h6.4"/></g></svg>',
    'inbox': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 12.2h5.5l1.2 2.6h6.6l1.2-2.6H22v8.6H2z"/><path d="M4.6 6.8h6v1.4H5.6L3.4 12h-1.3z"/><circle cx="17.8" cy="6.2" r="5"/><path d="M15.4 6.3l1.7 1.7 3.2-3.3" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'check': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#fff"/><path d="M6.9 12.3l3.4 3.4 6.9-7.1" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'quote': '<svg viewBox="0 0 52 40" fill="currentColor" aria-hidden="true"><path d="M2 21C2 8 8 2 20 0l1.5 4.5C14 7 11 11 11 17h10v22H2zm29 0c0-13 6-19 18-21l1.5 4.5C43 7 40 11 40 17h10v22H31z"/></svg>',
    'mail': '<svg viewBox="0 0 52 52" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round" aria-hidden="true"><path d="M3 21 26 4l23 17v27H3z"/><path d="M3 21l23 16 23-16M3 48l17-14M49 48 32 34"/><path d="M11 25V11h30v14" fill="#fff"/><path d="M17 16h18M17 21h18M17 26h12" stroke-width="2.4"/></svg>',
    'phone': '<svg viewBox="0 0 52 52" fill="currentColor" aria-hidden="true"><path d="M9 19c-2-4 0-8 4-10l3 6c.6 1.3.2 2.7-.9 3.5l-1.6 1.1c1.8 4.7 5 8.8 9.4 11.6l1.5-1.2c1.1-.8 2.6-.8 3.6.1l5.2 4.3c-2.5 3.6-6.8 4.6-10.6 2.3C16.5 33 11.4 26.6 9 19z"/><g fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M27 15a9 9 0 0 1 9 9"/><path d="M27 8.5A15.5 15.5 0 0 1 42.5 24"/><path d="M27 2a22 22 0 0 1 22 22"/></g></svg>',
    'globe': '<svg viewBox="0 0 52 52" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><circle cx="26" cy="26" r="21"/><ellipse cx="26" cy="26" rx="9" ry="21"/><path d="M5 26h42M26 5v42M8.5 15h35M8.5 37h35"/></svg>',
}

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="bub0" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#CBD4DA"/><stop offset="1" stop-color="#D9E1E7"/></linearGradient>'
               '<linearGradient id="bub1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#CBDAE4"/><stop offset="1" stop-color="#DFE8EF"/></linearGradient>'
               '<linearGradient id="bub2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D7E3EC"/><stop offset="1" stop-color="#EDF2F7"/></linearGradient>'
               '<linearGradient id="bub3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#EAF0F5"/><stop offset="1" stop-color="#FAFBFD"/></linearGradient>'
               '<filter id="sh" x="-10%" y="-10%" width="125%" height="130%"><feDropShadow dx="0" dy="7" stdDeviation="6" flood-color="#000" flood-opacity=".18"/></filter>'
               '</defs>')

# ---------------- الشرائح ----------------
# 1) الغلاف
S1_BEIGE = [(766, 73, 14), (874, 73, 14), (986, 50, 14), (1067, 50, 27), (1175, 50, 40), (1275, 50, 40),
            (658, 154, 27), (767, 154, 27), (874, 154, 27), (983, 148, 27), (1067, 157, 27), (1175, 157, 40), (1275, 157, 40),
            (577, 262, 14), (658, 262, 27), (762, 262, 40), (1275, 262, 27), (577, 370, 14), (658, 370, 27), (658, 477, 27)]
S1 = (layer(''.join('<circle cx="%d" cy="%d" r="%d" fill="#F2EADD"/>' % b for b in S1_BEIGE)
            + '<circle cx="1030" cy="505" r="352" fill="#fff"/>'
            + '<path class="navy" d="M0,440 C150,478 290,513 375,553 C462,596 512,652 517,720 L0,720 Z"/>')
      + '<div class="ring"></div>' + img('cover-family', 'photo', '§ALT1§')
      + '<h1 class="big">§C1§<br>§C2§</h1><p class="sub">§C3§</p>'
      + '<div class="logo"><div class="mk ic">' + ICONS['logo'] + '</div><p>§LG1§<br>§LG2§</p></div>')

# 2) المحتويات
S2_B = [(918, 13, 30, 0), (780, 68, 15, 0), (1020, 73, 45, 1), (1183, 32, 30, 2), (1272, 92, 25, 3), (856, 113, 30, 0),
        (1122, 134, 45, 2), (959, 175, 45, 1), (1224, 195, 30, 3), (796, 216, 30, 0), (1061, 236, 45, 2), (897, 277, 30, 0),
        (1163, 297, 30, 3), (1000, 338, 30, 1), (852, 353, 15, 0), (1101, 398, 30, 3), (954, 414, 15, 2)]
S2 = (layer(bubbles(S2_B)
            + '<path class="beige" d="M0,505 L168,597 C222,628 236,672 222,720 L0,720 Z"/>'
            + '<path class="navy" d="M1280,320 C1266,321 1254,326 1243,332 L1012,462 C948,500 920,566 956,636 L1012,720 L1280,720 Z"/>')
      + HEAD + '<h1 class="tt"><b>§T2A§</b></h1>'
      + ''.join('<div class="toc c%d r%d"><span class="n">0%d</span><span class="t">§TOC%d§</span></div>'
                % ((i // 3) + 1, (i % 3) + 1, i + 1, i + 1) for i in range(6)))

# 3) من نحن
S3_B = [(912, 35, 30, 0), (1061, 5, 30, 1), (1177, 55, 45, 2), (1014, 96, 30, 1), (1275, 115, 30, 3), (1116, 157, 30, 2),
        (968, 172, 15, 1), (1218, 218, 30, 3), (1070, 233, 15, 2)]
S3 = (layer(bubbles(S3_B) + '<path class="navy" d="M0,255 C70,252 220,272 400,302 C525,322 590,400 590,490 C590,566 520,630 448,720 L0,720 Z"/>')
      + HEAD + title(3)
      + '<div class="stat st1"><p class="num"><bdi dir="ltr">25<sup>+</sup></bdi></p><div class="tx"><h2 class="h">§HH§</h2><p class="p">§P2§</p></div></div>'
      + '<div class="stat st2"><p class="num">§NUM2§</p><div class="tx"><h2 class="h">§HH§</h2><p class="p">§P2§</p></div></div>'
      + '<div class="col v"><h2 class="our">§OUR§<b>§VIS§</b></h2><div class="it"><h3 class="h">§HH§</h3><p class="p">§P2§</p><h3 class="h">§HH§</h3><p class="p">§P2§</p></div></div>'
      + '<div class="col m"><h2 class="our">§OUR§<b>§MIS§</b></h2><div class="it"><h3 class="h">§HH§</h3><p class="p">§P2§</p><h3 class="h">§HH§</h3><p class="p">§P2§</p></div></div>')

# 4) الفريق
S4_B = [(992, 13, 15, 0), (1232, 22, 28, 1), (1068, 59, 30, 0), (1171, 120, 45, 1), (931, 115, 15, 0), (1007, 161, 30, 0),
        (1270, 181, 45, 2), (1110, 222, 45, 1), (946, 263, 30, 0), (1212, 283, 45, 2), (1048, 324, 30, 1), (1150, 385, 30, 2),
        (1008, 400, 15, 1), (1252, 446, 30, 3), (1105, 461, 15, 2)]
S4 = (layer(bubbles(S4_B) + '<path class="navy" d="M0,451 L1009,451 A100,100 0 0 1 1109,551 L1109,720 L0,720 Z"/>')
      + HEAD + title(4)
      + ''.join('<div class="mem m%d">%s<h2 class="nm">§NM1§<br>§NM2§</h2><p class="rl">§ROLE§</p></div>'
                % (i, img('team-%d' % i, '', '§ALT4§')) for i in range(1, 5)))

# 5) الخدمات الأساسية
S5_B = [(835, 0, 10, 0), (912, 35, 30, 0), (1075, 5, 28, 1), (774, 91, 15, 0), (1014, 96, 45, 1), (1177, 55, 30, 2), (851, 137, 30, 0),
        (1116, 157, 45, 2), (1275, 115, 30, 3), (953, 198, 45, 1), (1218, 218, 30, 3), (790, 239, 30, 0), (1055, 259, 45, 2),
        (890, 300, 30, 1), (1157, 320, 30, 3), (843, 376, 15, 1), (1232, 362, 15, 3)]
TRI = [(118, 264), (118, 656), (468, 460)]
COLORS5 = ['var(--beige)', 'var(--blue)', 'var(--navy)']


def tri(dx, color):
    pts = [(x + dx, y) for x, y in TRI]
    d = rpoly(pts, 82)
    return ('<path d="%s" fill="#fff" stroke="#fff" stroke-width="22" stroke-linejoin="round" filter="url(#sh)"/>' % d
            + '<path d="%s" style="fill:%s"/>' % (d, color))


S5 = (layer(bubbles(S5_B) + '<path class="navy" d="M0,340 C120,378 300,468 380,550 C422,596 427,660 417,720 L0,720 Z"/>'
            + tri(0, COLORS5[0]) + tri(374, COLORS5[1]) + tri(749, COLORS5[2]))
      + HEAD + title(5)
      + ''.join('<div class="card k%d"><h2 class="h">§HH§</h2><p class="p">§P3§</p></div>' % i for i in range(1, 4))
      + '<div class="ic i1">' + ICONS['car'] + '</div><div class="ic i2">' + ICONS['heart'] + '</div><div class="ic i3">' + ICONS['family'] + '</div>')

# 6) الحلول الشخصية
S6_B = [(1186, 72, 30, 0), (1048, 128, 15, 0), (1125, 174, 30, 0), (987, 230, 15, 0), (1227, 235, 45, 1), (1064, 276, 30, 1),
        (1275, 132, 30, 1), (1265, 398, 45, 3), (1104, 446, 30, 2), (1206, 500, 30, 2), (1060, 515, 15, 2), (1161, 577, 15, 1)]
S6 = (layer(bubbles(S6_B)) + HEAD + title(6)
      + ''.join('<div class="pc q%d"><div class="top"><h2 class="h">§HP1§<br>§HP2§</h2></div><div class="bot"><p class="p">§P1§</p></div><span class="dot"></span></div>' % i
                for i in range(1, 5)))

# 7) حلول الأعمال
S7_B = [(118, 430, 30, 0), (28, 510, 30, 0), (100, 602, 45, 1), (28, 682, 30, 1), (180, 684, 45, 2), (340, 561, 15, 1),
        (346, 702, 25, 3), (270, 620, 30, 2)]
S7 = (layer(bubbles(S7_B) + '<path class="navy" d="M955,168 L1180,10 C1196,0 1206,0 1215,0 L1280,0 L1280,398 L1222,398 C1150,398 1060,330 990,250 C960,215 945,185 955,168 Z"/>')
      + img('handshake', 'ph1', '§ALT7A§') + img('buildings', 'ph2', '§ALT7B§')
      + HEAD + title(7) + '<p class="lead">§L1§</p>'
      + ''.join('<div class="wc w%d"><h2 class="h">§HP1§<br>§HP2§</h2><p class="p">§P1§</p></div>' % i for i in range(1, 4)))

# 8) رحلة العميل
S8_B = [(870, 0, 30, 0), (1037, 18, 45, 1), (1205, 35, 30, 3), (778, 75, 30, 0), (945, 93, 45, 1), (1112, 110, 45, 2),
        (1272, 127, 30, 3), (853, 167, 30, 0), (1020, 185, 45, 2), (1187, 202, 30, 3), (783, 223, 15, 0), (927, 260, 30, 1),
        (1095, 277, 30, 3), (858, 316, 15, 2), (1240, 268, 15, 3), (1003, 345, 15, 3), (1150, 345, 15, 3)]
STEPS = [(261, 'doc'), (525, 'folder'), (788, 'laptop'), (1052, 'inbox')]
S8 = (layer(bubbles(S8_B) + '<rect x="0" y="357.5" width="1280" height="3" fill="#D9C7A3"/>')
      + HEAD + title(8)
      + ''.join('<p class="num" style="inset-inline-start:%dpx">%d</p>' % (cx - 78, i + 1) for i, (cx, _) in enumerate(STEPS))
      + ''.join('<div class="stp" style="inset-inline-start:%dpx"><div class="ic">%s</div></div><div class="vl" style="inset-inline-start:%dpx"></div>'
                '<div class="tx" style="inset-inline-start:%dpx"><h2 class="h">§HH§</h2><p class="p">§P1§</p></div>'
                % (cx - 68, ICONS[ic], cx - 1, cx - 186) for cx, ic in STEPS))

# 9) ميزة المطالبات
S9_B = [(1084, 431, 15, 0), (1232, 431, 30, 1), (988, 502, 15, 0), (1136, 503, 30, 1), (1280, 527, 15, 2), (1041, 573, 30, 1),
        (1208, 598, 45, 2), (946, 645, 30, 0), (1113, 669, 45, 2), (1268, 690, 30, 3), (1018, 722, 15, 1)]
S9 = (layer(bubbles(S9_B) + '<path class="beige" d="M0,380 C90,395 155,470 155,560 L155,720 L0,720 Z"/>')
      + HEAD + title(9) + '<p class="lead">§L3§</p>'
      + ''.join('<div class="pill l%d"><span class="cl"></span><span class="ck ic">%s</span><div class="wh"><h2 class="h">§HH§</h2><p class="p">§P4§<br>§P5§</p></div></div>'
                % (i, ICONS['check']) for i in range(1, 5)))

# 10) التقنية
S10_B = [(48, 420, 15, 1), (197, 416, 30, 1), (105, 490, 30, 0), (272, 508, 30, 1), (335, 452, 15, 2), (18, 566, 30, 0),
         (180, 583, 45, 1), (87, 658, 45, 1), (254, 675, 45, 2), (345, 600, 30, 2), (420, 690, 30, 3), (160, 718, 30, 2)]
S10 = (layer('<path class="navy" d="M0,0 L760,0 L760,495 L130,495 A130,130 0 0 1 0,365 Z"/>' + bubbles(S10_B), ' bub-soft')
       + img('workspace', 'photo', '§ALT10§') + '<div class="box"></div>'
       + HEAD + title(10) + '<p class="lead">§L10§</p>'
       + ''.join('<div class="tc t%d"><h2 class="h">§HP1§<br>§HP2§</h2><p class="p">§P2§</p></div>' % i for i in range(1, 4)))

# 11) آراء العملاء
S11_B = [(944, 455, 30, 0), (1092, 439, 15, 1), (806, 511, 15, 0), (1046, 516, 30, 1), (1194, 500, 15, 3), (883, 557, 30, 0),
         (1148, 577, 30, 2), (745, 613, 15, 0), (985, 618, 45, 1), (1250, 638, 30, 3), (822, 659, 30, 0), (1087, 679, 45, 3), (924, 712, 45, 1)]
RINGS = [(260, 465), (635, 366), (997, 246)]


def ring(cx, cy):
    return ''.join('<path d="%s" fill="none" stroke="#DCC9A6" stroke-width="5" stroke-linecap="round"/>' % arc(cx, cy, 148, a0, a1)
                   for a0, a1 in ((43, 175), (213, 369)))


S11 = (layer(bubbles(S11_B) + ''.join(ring(x, y) for x, y in RINGS))
       + HEAD + title(11)
       + ''.join('<span class="qm ic" style="top:%dpx;inset-inline-start:%dpx">%s</span>'
                 '<p class="qt" style="top:%dpx;inset-inline-start:%dpx">§Q§</p>'
                 '<p class="who" style="top:%dpx;inset-inline-start:%dpx"><b>§NH§</b>§DS§</p>'
                 % (cy - 56, cx - 169, ICONS['quote'], cy - 58, cx - 87, cy + 43, cx + 87) for cx, cy in RINGS))

# 12) الختام
S12_B = [(296, 449, 30, 0), (444, 433, 15, 1), (158, 505, 15, 0), (398, 510, 30, 1), (546, 494, 15, 3), (235, 551, 30, 0),
         (500, 571, 30, 2), (97, 607, 15, 0), (337, 612, 45, 1), (602, 632, 30, 3), (174, 653, 30, 0), (439, 673, 45, 2),
         (276, 706, 45, 1), (540, 718, 28, 3)]
S12 = (layer('<circle class="beige" cx="-86" cy="434" r="191"/>' + bubbles(S12_B) + '<circle class="navy" cx="1146" cy="104" r="228"/>')
       + HEAD + '<h1 class="tt"><b>§T12A§</b><span>§T12B§</span></h1><p class="lead">§L3B§</p>'
       + '<div class="logo"><div class="mk ic">' + ICONS['logo'] + '</div><p>§LG1§<br>§LG2§</p></div>'
       + '<span class="ci ic" style="top:252px">' + ICONS['mail'] + '</span><div class="cx" style="top:250px"><h2 class="lb">§EM§</h2><p class="vl">§TX§</p></div>'
       + '<span class="hr" style="top:359px"></span>'
       + '<span class="ci ic" style="top:406px">' + ICONS['phone'] + '</span><div class="cx" style="top:405px"><h2 class="lb">§CT§</h2><p class="vl">§TX§</p></div>'
       + '<span class="hr" style="top:510px"></span>'
       + '<span class="ci ic" style="top:566px">' + ICONS['globe'] + '</span><div class="cx" style="top:566px"><h2 class="lb">§WB§</h2><p class="vl">§TX§</p></div>')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

STR = {
    'en': {
        'CO': 'YOUR COMPANY NAME HERE',
        'C1': 'INSURANCE', 'C2': 'AGENCY', 'C3': 'PRESENTATION TEMPLATE', 'LG1': 'YOUR COMPANY', 'LG2': 'LOGO HERE',
        'ALT1': 'A father and his daughter playing in an autumn park',
        'T2A': 'Table of Contents', 'TOC1': 'Heading Here', 'TOC2': 'Heading Here', 'TOC3': 'Heading Here',
        'TOC4': 'Heading Here', 'TOC5': 'Heading Here', 'TOC6': 'Heading Here',
        'T3A': 'Who We Are', 'T3B': '&amp; Our Mission Slide', 'HH': 'Heading Here',
        'P2': 'Insert your desired text here. This is a sample text.', 'NUM2': '$3.5B',
        'OUR': 'Our', 'VIS': 'Vision', 'MIS': 'Mission',
        'T4A': 'Our Insurance Agency', 'T4B': 'Professional Team', 'NM1': 'Name', 'NM2': 'Placeholder', 'ROLE': 'Role Description',
        'ALT4': 'Team member portrait',
        'T5A': 'Our Core', 'T5B': 'Insurance Offerings',
        'P3': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'T6A': 'Personal', 'T6B': 'Insurance Solutions', 'HP1': 'Heading', 'HP2': 'Placeholder',
        'P1': 'Insert your desired text here. This is a sample text.',
        'T7A': 'Business', 'T7B': 'Insurance Solutions',
        'L1': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'ALT7A': 'Business partners shaking hands', 'ALT7B': 'Office towers seen from below',
        'T8A': 'The Client Experience:', 'T8B': 'Our Process',
        'T9A': 'The Insurance', 'T9B': 'Claims Advantage',
        'L3': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'P4': 'Insert your desired text here.', 'P5': 'This is a sample text.',
        'T10A': 'Technology &amp;', 'T10B': 'Accessibility',
        'L10': 'Here you can discuss about technology in the insurance space and AI tools for insurance.',
        'ALT10': 'People working on laptops at a coffee table',
        'T11A': 'Client Testimonials', 'T11B': '&amp; Social Proof',
        'Q': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'NH': 'Name Here', 'DS': 'Description',
        'T12A': 'Thank You', 'T12B': 'Connect With Us',
        'L3B': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'EM': 'Email', 'CT': 'Contact', 'WB': 'Website', 'TX': 'Insert your text here',
    },
    'ar': {
        'CO': 'اسم شركتك هنا',
        'C1': 'وكالة', 'C2': 'التأمين', 'C3': 'قالب عرض تقديمي', 'LG1': 'شعار', 'LG2': 'شركتك هنا',
        'ALT1': 'أب وابنته يلعبان في حديقة خريفية',
        'T2A': 'جدول المحتويات', 'TOC1': 'عنوان هنا', 'TOC2': 'عنوان هنا', 'TOC3': 'عنوان هنا',
        'TOC4': 'عنوان هنا', 'TOC5': 'عنوان هنا', 'TOC6': 'عنوان هنا',
        'T3A': 'من نحن', 'T3B': 'وشريحة رسالتنا', 'HH': 'عنوان هنا',
        'P2': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'NUM2': '<bdi dir="ltr">$3.5B</bdi>',
        'OUR': 'نظرة على', 'VIS': 'رؤيتنا', 'MIS': 'رسالتنا',
        'T4A': 'وكالة التأمين لدينا', 'T4B': 'فريق محترف', 'NM1': 'اسم', 'NM2': 'نائب', 'ROLE': 'وصف الدور',
        'ALT4': 'صورة شخصية لعضو الفريق',
        'T5A': 'عروضنا الأساسية', 'T5B': 'في التأمين',
        'P3': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'T6A': 'الحلول الشخصية', 'T6B': 'في التأمين', 'HP1': 'عنوان', 'HP2': 'نائب',
        'P1': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'T7A': 'حلول الأعمال', 'T7B': 'في التأمين',
        'L1': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'ALT7A': 'شريكا أعمال يتصافحان', 'ALT7B': 'أبراج مكاتب من الأسفل',
        'T8A': 'تجربة العميل:', 'T8B': 'منهجيتنا',
        'T9A': 'ميزة مطالبات', 'T9B': 'التأمين لدينا',
        'L3': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'P4': 'أدخل النص المطلوب هنا.', 'P5': 'هذا نص توضيحي.',
        'T10A': 'التقنية', 'T10B': 'وسهولة الوصول',
        'L10': 'يمكنك هنا الحديث عن التقنية في قطاع التأمين وأدوات الذكاء الاصطناعي للتأمين.',
        'ALT10': 'أشخاص يعملون على حواسيب محمولة حول طاولة',
        'T11A': 'آراء العملاء', 'T11B': 'والدليل الاجتماعي',
        'Q': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'NH': 'الاسم هنا', 'DS': 'الوصف',
        'T12A': 'شكرًا لكم', 'T12B': 'تواصل معنا',
        'L3B': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'EM': 'البريد الإلكتروني', 'CT': 'الهاتف', 'WB': 'الموقع الإلكتروني', 'TX': 'أدخل النص هنا',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🛡️',
    'name': 'وكالة التأمين', 'nameEn': 'Insurance Agency',
    'description': 'اثنتا عشرة شريحة لوكالة تأمين: غلاف، محتويات، من نحن، الفريق، الخدمات والحلول، رحلة العميل، المطالبات، الآراء والختام',
    'descriptionEn': '12 insurance agency slides: cover, contents, about, team, offerings, solutions, process, claims, testimonials, contact',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'من نحن ورسالتنا', 'titleEn': 'Who We Are & Our Mission', 'needsData': True},
        {'title': 'فريقنا المحترف', 'titleEn': 'Professional Team'},
        {'title': 'عروض التأمين الأساسية', 'titleEn': 'Core Insurance Offerings'},
        {'title': 'حلول التأمين الشخصية', 'titleEn': 'Personal Insurance Solutions'},
        {'title': 'حلول تأمين الأعمال', 'titleEn': 'Business Insurance Solutions'},
        {'title': 'تجربة العميل: منهجيتنا', 'titleEn': 'The Client Experience: Our Process'},
        {'title': 'ميزة مطالبات التأمين', 'titleEn': 'The Insurance Claims Advantage'},
        {'title': 'التقنية وسهولة الوصول', 'titleEn': 'Technology & Accessibility'},
        {'title': 'آراء العملاء والدليل الاجتماعي', 'titleEn': 'Client Testimonials & Social Proof'},
        {'title': 'شكرًا لكم — تواصل معنا', 'titleEn': 'Thank You — Connect With Us'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والزخارف (طبقات SVG والفقاعات) وغيّر النصوص والأرقام والصور فقط.',
}
