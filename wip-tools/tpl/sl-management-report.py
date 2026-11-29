# -*- coding: utf-8 -*-
# نموذج «تقرير الإدارة»: ثلاث عشرة شريحة بالكحلي والأخضر الزيتوني: غلاف، جدول أعمال، ملخص تنفيذي، نظرة على الأعمال،
# مؤشرات أداء (أعمدة + حلقة)، أداء مالي (خطوط)، أبرز العمليات، تحديثات الأقسام، التحديات والمخاطر، المبادرات،
# الدروس المستفادة، أولويات الربع القادم (درج)، وشريحة شكر وتواصل.
KEY = 'sl-management-report'
TITLE = {'ar': 'تقرير الإدارة', 'en': 'Management Report'}
COMMENT = 'نموذج «تقرير الإدارة»: كتل مطلقة بإحداثيات الأصل وخصائص منطقية تنعكس للعربية؛ الأشكال غير المتماثلة SVG تُقلب بـ scaleX(-1) في RTL؛ الرسوم الثلاثة من كتل chart-data.'
VARS = '--ink: #1A1A1A; --navy: #122F47; --green: #A2BA40; --red: #DC5746; --cyan: #4CC6E2; --line: #C4C4C4; --accent: #A2BA40; --bg: #FFFFFF;'

FONTS = {
    'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">',
    'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">',
}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/sl-management-report/assets/'


def P(top, start, w=None, h=None, extra=''):
    """موضع مطلق بإحداثيات الأصل (جهة البداية تنعكس تلقائيًا)."""
    s = 'top:%spx;inset-inline-start:%spx;' % (top, start)
    if w is not None: s += 'width:%spx;' % w
    if h is not None: s += 'height:%spx;' % h
    return ' style="' + s + extra + '"'


def E_(top, end, w=None, extra=''):
    """موضع مطلق مقيس من جهة النهاية."""
    s = 'top:%spx;inset-inline-end:%spx;' % (top, end)
    if w is not None: s += 'width:%spx;' % w
    return ' style="' + s + extra + '"'


STYLE = """  .frame > * { position: absolute; margin: 0; }
  .frame p, .frame h1, .frame h2, .frame h3 { margin: 0; }
  .f-navy { fill: var(--navy); } .f-green { fill: var(--green); } .f-white { fill: #fff; }
  /* الخلفيات والأشكال غير المتماثلة تُقلب للعربية */
  .bg { top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .bg, html[dir="rtl"] .flip, html[dir="rtl"] .chev { transform: scaleX(-1); }
  /* زخرفة الزاوية العليا */
  .corner { top: 0; inset-inline-end: 0; width: 130px; height: 105px; }
  .corner .g { fill: var(--green); } .corner .b { fill: url(#mrCorner); }
  .corner.w .g, .corner.w .b { fill: #fff; }
  /* رأس الشرائح الداخلية */
  .co { top: 72px; inset-inline-start: 42px; font-size: 17px; letter-spacing: 3.3px; color: var(--ink); line-height: 1.3; white-space: nowrap; }
  .tt { top: 106px; inset-inline-start: 36px; font-size: 42px; font-weight: 700; line-height: 1.24; color: var(--navy); letter-spacing: -0.6px; white-space: nowrap; }
  .tt span { font-weight: 400; letter-spacing: -0.3px; }
  html[lang="ar"] .co, html[lang="ar"] .tt, html[lang="ar"] .tt span { letter-spacing: 0; }
  html[lang="ar"] .tt { font-weight: 800; } html[lang="ar"] .tt span { font-weight: 400; }
  .hd { font-size: 20px; font-weight: 700; line-height: 1.25; color: #111; }
  .tx { font-size: 18px; line-height: 25px; color: var(--ink); }
  .wt { color: #fff; }
  .num { font-weight: 300; color: var(--green); font-size: 28px; line-height: 1; }
  .big { font-weight: 300; font-size: 82px; line-height: 1; white-space: nowrap; letter-spacing: -1px; }
  .big small { font-size: .62em; letter-spacing: 0; }
  .chev { width: 10px; height: 16px; color: var(--green); }
  .stmt { font-size: 30px; font-weight: 700; line-height: 39px; color: var(--navy); }
  /* شريحة 1 — الغلاف */
  .s1 .logo-i { top: 80px; inset-inline-start: 53px; width: 54px; height: 58px; color: #fff; }
  .logo-t { font-size: 17px; letter-spacing: 2.2px; line-height: 23px; color: #fff; }
  html[lang="ar"] .logo-t { letter-spacing: 0; }
  .s1 .logo-t { top: 87px; inset-inline-start: 138px; width: 190px; }
  .s1 .cv-t { top: 265px; inset-inline-start: 40px; width: 560px; font-size: 66px; font-weight: 700; line-height: 77px; color: #fff; letter-spacing: -0.5px; }
  .s1 .cv-s { top: 434px; inset-inline-start: 42px; font-size: 29px; letter-spacing: 2.2px; color: var(--green); white-space: nowrap; }
  .s1 .cv-p { top: 548px; inset-inline-start: 40px; width: 520px; font-size: 22px; line-height: 29px; color: #fff; }
  .s1 .cv-m { top: 306px; inset-inline-end: 40px; font-size: 54px; font-weight: 300; color: var(--navy); line-height: 1.2; }
  .s1 .cv-y { top: 383px; inset-inline-end: 34px; font-size: 28px; letter-spacing: 6px; color: #fff; line-height: 1.2; }
  html[lang="ar"] .s1 .cv-s, html[lang="ar"] .s1 .cv-y, html[lang="ar"] .s1 .cv-t { letter-spacing: 0; }
  html[lang="ar"] .s1 .cv-y { inset-inline-end: 40px; }
  /* شريحة 2 — جدول الأعمال */
  .s2 .ph { top: 173px; inset-inline-start: 0; width: 542px; height: 204px; object-fit: cover; }
  .s2 .band { top: 173px; inset-inline-start: 541px; width: 739px; height: 204px; background: var(--navy); }
  .s2 .bh { top: 235px; inset-inline-start: 598px; font-size: 23px; font-weight: 700; color: var(--green); }
  .s2 .bp { top: 284px; inset-inline-start: 598px; width: 620px; }
  .ag { top: 390px; width: 300px; height: 280px; }
  .ag > * { position: absolute; margin: 0; }
  .ag .ln { top: 0; inset-inline-start: 0; width: 1px; height: 115px; background: var(--navy); }
  .ag .bar { top: 115px; inset-inline-start: 0; width: 15px; height: 165px; background: var(--navy); }
  .ag .n { top: 10px; inset-inline-start: 30px; font-size: 34px; font-weight: 300; color: var(--navy); line-height: 1.1; }
  .ag .h { top: 81px; inset-inline-start: 31px; width: 185px; font-size: 25px; font-weight: 700; line-height: 32px; color: #000; }
  .ag .d { top: 163px; inset-inline-start: 31px; width: 260px; font-size: 18px; color: var(--green); line-height: 25px; }
  /* شريحة 3 — الملخص التنفيذي */
  .panel { top: 0; inset-inline-start: 867px; width: 413px; height: 720px; background: var(--navy); }
  .s3 .stmt { top: 215px; inset-inline-start: 37px; width: 345px; }
  .s3 .p1 { top: 219px; inset-inline-start: 423px; width: 430px; }
  .s3 .p2 { top: 309px; inset-inline-start: 423px; width: 430px; }
  .cut-e { clip-path: polygon(0 0, calc(100% - var(--c)) 0, 100% var(--c), 100% 100%, 0 100%); }
  .cut-s { clip-path: polygon(var(--c) 0, 100% 0, 100% 100%, 0 100%, 0 var(--c)); }
  html[dir="rtl"] .cut-e { clip-path: polygon(var(--c) 0, 100% 0, 100% 100%, 0 100%, 0 var(--c)); }
  html[dir="rtl"] .cut-s { clip-path: polygon(0 0, calc(100% - var(--c)) 0, 100% var(--c), 100% 100%, 0 100%); }
  .box > * { position: absolute; margin: 0; }
  .s3 .box { top: 360px; height: 310px; }
  .s3 .b1 { inset-inline-start: 0; width: 398px; background: var(--navy); --c: 53px; }
  .s3 .b2 { inset-inline-start: 415px; width: 414px; background: var(--green); --c: 50px; }
  .s3 .box .hd { top: 50px; inset-inline-start: 38px; color: #fff; }
  .s3 .box .tx { top: 97px; inset-inline-start: 38px; width: 250px; color: #fff; }
  .s3 .b2 .tx { color: #F6F9E6; }
  .s3 .box .rule { top: 217px; height: 1px; }
  .s3 .b1 .rule { inset-inline-start: 35px; width: 160px; background: var(--green); }
  .s3 .b2 .rule { inset-inline-start: 36px; width: 94px; background: var(--navy); }
  .up { width: 32px; height: 32px; top: 240px; }
  .s3 .b1 .up { inset-inline-start: 157px; color: var(--green); }
  .s3 .b2 .up { inset-inline-start: 92px; color: var(--navy); }
  .s3 .b1 .big { top: 189px; inset-inline-start: 216px; color: var(--green); }
  .s3 .b2 .big { top: 189px; inset-inline-start: 150px; color: var(--navy); }
  .s3 .ri { inset-inline-start: 907px; width: 340px; height: 110px; }
  .s3 .ri > * { position: absolute; margin: 0; }
  .s3 .ri .num { top: 0; inset-inline-start: 0; }
  .s3 .ri .hd { top: 0; inset-inline-start: 60px; color: #fff; }
  .s3 .ri .tx { top: 46px; inset-inline-start: 60px; width: 270px; color: #fff; }
  /* شريحة 4 — نظرة عامة على الأعمال */
  .s4 .lead { top: 182px; inset-inline-start: 40px; width: 430px; font-size: 24px; line-height: 32px; color: var(--ink); }
  .ov { inset-inline-start: 30px; width: 490px; height: 52px; border-bottom: 1px solid var(--line); display: flex; align-items: center; }
  .ov b { flex: none; width: 305px; padding-inline-start: 10px; font-size: 19px; font-weight: 700; color: var(--navy); }
  .ov span { font-size: 19px; color: var(--ink); }
  .s4 .desc { top: 587px; inset-inline-start: 40px; width: 490px; font-size: 19px; line-height: 26px; color: var(--ink); }
  .s4 .ph { top: 0; inset-inline-start: 625px; width: 655px; height: 428px; object-fit: cover; }
  .s4 .pn { top: 428px; inset-inline-start: 564px; width: 716px; height: 292px; background: var(--navy); --c: 58px; }
  .st > * { position: absolute; margin: 0; }
  .st { top: 495px; width: 220px; height: 150px; }
  .st .v { top: 0; inset-inline-start: 0; font-size: 40px; font-weight: 700; color: var(--green); line-height: 1.2; white-space: nowrap; }
  .st .tx { top: 66px; inset-inline-start: 0; width: 192px; font-size: 17px; line-height: 22.5px; color: #fff; }
  /* شريحة 5 — مؤشرات الأداء */
  .chart-h { top: 200px; inset-inline-start: 36px; }
  .s5 .bars { top: 230px; inset-inline-start: 30px; width: 610px; height: 265px; }
  .s5 .kb { top: 504px; inset-inline-start: 0; width: 660px; height: 166px; background: var(--navy); }
  .kv { top: 526px; font-size: 40px; font-weight: 300; line-height: 1.2; white-space: nowrap; }
  .kv small { font-size: 24px; }
  .s5 .kt { top: 588px; width: 190px; color: #fff; }
  .s5 .donut { top: 240px; inset-inline-start: 662px; width: 302px; height: 302px; }
  .s5 .dc { top: 368px; inset-inline-start: 733px; width: 160px; text-align: center; }
  .lg { inset-inline-start: 982px; width: 274px; height: 61px; border-bottom: 1px solid #BDBDBD; display: flex; align-items: center; }
  .lg svg { flex: none; width: 14px; height: 14px; margin-inline-start: 10px; }
  .lg b { width: 60px; margin-inline-start: 19px; font-size: 18px; color: #111; }
  .lg span { font-size: 15px; color: var(--ink); }
  .s5 .rl { top: 572px; inset-inline-start: 660px; width: 594px; height: 1px; background: #333; }
  .s5 .bt { top: 597px; inset-inline-start: 694px; width: 440px; }
  /* شريحة 6 — الأداء المالي */
  .s6 .lines { top: 250px; inset-inline-start: 30px; width: 810px; height: 255px; }
  .s6 .rb { inset-inline-start: 867px; width: 413px; }
  .s6 .rb > * { position: absolute; margin: 0; }
  .s6 .rb .hd { inset-inline-start: 25px; }
  .s6 .rb .tx { inset-inline-start: 25px; width: 180px; }
  .s6 .rb .big { inset-inline-end: 43px; }
  .s6 .fn { top: 535px; width: 270px; height: 110px; }
  .s6 .fn > * { position: absolute; margin: 0; }
  .s6 .fn .num { top: 0; inset-inline-start: -2px; }
  .s6 .fn .tx { top: 57px; inset-inline-start: 0; width: 215px; font-size: 15.5px; line-height: 21.5px; }
  /* شريحة 7 — أبرز العمليات */
  .s7 .stmt { top: 215px; inset-inline-start: 37px; width: 300px; }
  .s7 .p1 { top: 223px; inset-inline-start: 404px; width: 420px; }
  .s7 .p2 { top: 313px; inset-inline-start: 404px; width: 440px; }
  .s7 .tl { top: 436px; inset-inline-start: 47px; width: 803px; height: 1px; background: var(--navy); }
  .s7 .dot { top: 424px; width: 24px; height: 24px; border-radius: 50%; background: var(--navy); }
  .s7 .oc { top: 472px; width: 260px; height: 160px; }
  .s7 .oc > * { position: absolute; margin: 0; }
  .s7 .oc .num { top: 4px; inset-inline-start: 0; }
  .s7 .oc .hd { top: 60px; inset-inline-start: 0; }
  .s7 .oc .tx { top: 106px; inset-inline-start: 0; width: 260px; }
  .s7 .rs { top: 106px; inset-inline-start: 892px; width: 330px; font-size: 26px; font-weight: 700; line-height: 32px; color: #fff; }
  .s7 .rh { inset-inline-start: 892px; color: #fff; }
  .s7 .big { inset-inline-end: 43px; color: var(--green); }
  .s7 .rl { top: 436px; inset-inline-start: 882px; width: 364px; height: 1px; background: var(--green); }
  /* شريحة 8 — تحديثات الأقسام */
  .s8 .dp { top: 206px; inset-inline-start: 0; width: 295px; height: 449px; background: var(--navy); }
  .s8 .dh { top: 289px; inset-inline-start: 38px; color: var(--green); }
  .s8 .dt { top: 346px; inset-inline-start: 38px; width: 235px; color: #fff; }
  .s8 .mb { top: 206px; inset-inline-start: 303px; width: 237px; height: 449px; border: 1px solid var(--navy); }
  .s8 .mv { inset-inline-start: 303px; width: 237px; text-align: center; font-size: 42px; font-weight: 300; color: var(--green); line-height: 1.2; }
  .s8 .ml { inset-inline-start: 303px; width: 237px; text-align: center; }
  .s8 .sep { inset-inline-start: 322px; width: 198px; height: 1px; background: #BDBDBD; }
  .s8 .lc { top: 287px; width: 288px; height: 320px; }
  .s8 .lc > * { position: absolute; margin: 0; }
  .s8 .lc .hd { top: 0; inset-inline-start: 10px; }
  .s8 .lc .rule { top: 36px; inset-inline-start: 0; width: 288px; height: 1px; background: #BDBDBD; }
  .s8 .lc .chev { inset-inline-start: 10px; }
  .s8 .lc .tx { inset-inline-start: 41px; width: 260px; }
  .s8 .lc.red .hd, .s8 .lc.red .chev { color: var(--red); }
  .s8 .lc.grn .hd { color: var(--green); }
  /* شريحة 9 — التحديات والمخاطر */
  .s9 .hr { top: 186px; inset-inline-start: 0; width: 640px; height: 56px; background: var(--red); --c: 20px; }
  .s9 .hn { top: 186px; inset-inline-start: 640px; width: 640px; height: 56px; background: var(--navy); --c: 20px; }
  .s9 .hr p, .s9 .hn p { position: absolute; top: 12px; font-size: 22px; font-weight: 700; color: #fff; line-height: 1.3; }
  .s9 .hr p { inset-inline-end: 42px; } .s9 .hn p { inset-inline-start: 38px; }
  .rw { height: 90px; }
  .rw > * { position: absolute; margin: 0; }
  .rw.l { inset-inline-start: 30px; width: 610px; background: linear-gradient(to right, rgb(248 218 214 / 0), #F8DAD6); }
  .rw.r { inset-inline-start: 640px; width: 585px; background: linear-gradient(to right, #DDEBF6, rgb(221 235 246 / 0)); }
  html[dir="rtl"] .rw.l { background: linear-gradient(to left, rgb(248 218 214 / 0), #F8DAD6); }
  html[dir="rtl"] .rw.r { background: linear-gradient(to left, #DDEBF6, rgb(221 235 246 / 0)); }
  .rw .tx { top: 15px; line-height: 23px; width: 270px; }
  .rw.l .tx { inset-inline-start: 15px; } .rw.r .tx { inset-inline-start: 309px; }
  .rw .hd { top: 14px; width: 200px; line-height: 25px; }
  .rw.l .hd { inset-inline-end: 38px; text-align: end; color: var(--red); }
  .rw.r .hd { inset-inline-start: 38px; color: var(--navy); }
  /* شريحة 10 — المبادرات الاستراتيجية */
  .s10 .gb { top: 235px; inset-inline-start: 0; width: 1280px; height: 185px; background: linear-gradient(#DCDCDC 0, #DFDFE1 46%, #EEEFF1 62%, #fff 100%); }
  .s10 .chevs { top: 187px; inset-inline-start: 0; width: 1260px; height: 135px; }
  .s10 .ch { top: 243px; }
  .s10 .cn { top: 232px; width: 70px; text-align: end; font-size: 34px; font-weight: 300; color: #fff; line-height: 1.2; }
  .s10 .bd { top: 352px; width: 238px; font-weight: 700; color: #111; }
  .s10 .rule { top: 429px; width: 265px; height: 1px; background: #333; }
  .s10 .chev { }
  .s10 .it { width: 250px; }
  /* شريحة 11 — الدروس المستفادة */
  .lc5 { width: 251px; }
  .lc5.t { top: 186px; height: 189px; }
  .lc5.b { top: 413px; height: 234px; }
  .lc5 > * { position: absolute; margin: 0; }
  .lc5.nv { background: var(--navy); }
  .lc5.t.gr { background: linear-gradient(#7B8C30, #849735); }
  .lc5.b.gr { background: linear-gradient(#8FA539, #A3BB42); }
  .lc5 .hd { top: 64px; inset-inline-start: 30px; width: 200px; }
  .lc5.nv .hd { color: var(--green); } .lc5.gr .hd { color: #fff; }
  .lc5 .chev { inset-inline-start: 22px; }
  .lc5.gr .chev { color: var(--navy); }
  .lc5 .tx { inset-inline-start: 58px; width: 190px; color: #fff; }
  .hx { top: 353px; width: 86px; height: 88px; }
  /* شريحة 12 — أولويات الربع القادم */
  .s12 .stairs { top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  .s12 .tt { white-space: normal; width: 380px; line-height: 52px; }
  .s12 .lead { top: 232px; inset-inline-start: 37px; width: 385px; font-size: 24px; line-height: 29.5px; color: var(--ink); }
  .s12 .sh { color: var(--navy); }
  .s12 .sn { width: 60px; text-align: end; font-size: 28px; font-weight: 300; color: #fff; line-height: 1.2; }
  .s12 .wh { top: 444px; inset-inline-start: 837px; color: #fff; }
  .s12 .big { top: 497px; inset-inline-end: 98px; color: var(--green); }
  .s12 .wt2 { top: 596px; inset-inline-end: 98px; width: 250px; text-align: end; color: #fff; }
  /* شريحة 13 — شكر وتواصل */
  .s13 .bn { top: 72px; inset-inline-start: 42px; font-size: 17px; letter-spacing: 3.3px; color: var(--green); line-height: 1.3; white-space: nowrap; }
  html[lang="ar"] .s13 .bn { letter-spacing: 0; }
  .s13 .ty { top: 107px; inset-inline-start: 36px; font-size: 56px; font-weight: 700; color: #fff; line-height: 1.25; }
  .s13 .cw { top: 178px; inset-inline-start: 34px; font-size: 56px; font-weight: 400; color: var(--green); line-height: 1.25; white-space: nowrap; }
  .s13 .tp { top: 290px; inset-inline-start: 37px; width: 460px; font-size: 22px; line-height: 29.5px; color: #fff; }
  .s13 .ci { top: 463px; width: 68px; height: 68px; border-radius: 50%; background: var(--green); color: #fff; display: grid; place-items: center; }
  .s13 .ci svg { width: 38px; height: 38px; }
  .s13 .cl { top: 556px; font-size: 20px; font-weight: 700; color: #000; text-transform: uppercase; }
  .s13 .ct { top: 591px; width: 270px; }
  .s13 .logo-i { top: 320px; inset-inline-start: 975px; width: 58px; height: 64px; color: #fff; }
  .s13 .logo-t { top: 333px; inset-inline-start: 1066px; width: 175px; font-size: 15px; line-height: 19px; letter-spacing: 2.4px; }
  html[lang="ar"] .s13 .logo-t { letter-spacing: 0; font-size: 16px; line-height: 21px; }"""

# ----- عناصر SVG مشتركة -----
GLOBAL_DEFS = ('<defs>'
               '<radialGradient id="mrCorner" cx="0.72" cy="0.18" r="0.95"><stop offset="0" stop-color="#2C6FA8"/><stop offset="0.55" stop-color="#1A4970"/><stop offset="1" stop-color="#0F2E4A"/></radialGradient>'
               '<linearGradient id="mrSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="0.22" stop-color="#F7FAFE"/><stop offset="1" stop-color="#A9CDEA"/></linearGradient>'
               '<linearGradient id="mrBlueH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#12324B"/><stop offset="1" stop-color="#2B6A9D"/></linearGradient>'
               '<linearGradient id="mrBlueV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A6698"/><stop offset="1" stop-color="#143651"/></linearGradient>'
               '<linearGradient id="mrGreenH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7A8B2F"/><stop offset="1" stop-color="#A6BE46"/></linearGradient>'
               '<linearGradient id="mrGreenV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A3BA44"/><stop offset="1" stop-color="#859A33"/></linearGradient>'
               '</defs>')


def corner(white=False):
    return ('<svg class="corner%s" viewBox="1150 0 130 105" aria-hidden="true">'
            '<polygon class="g" points="1179,0 1204,0 1181,28 1160,28"/>'
            '<polygon class="b" points="1219,0 1280,0 1280,102 1251,83 1251,28 1199,28"/></svg>' % (' w' if white else ''))


def head(n):
    return ('\n    <p class="co">§CO§</p>\n    <h1 class="tt">§T%dA§<b>§T%dB§</b><span>§T%dC§</span></h1>' % (n, n, n))


LOGO_SVG = ('<svg class="logo-i" viewBox="0 0 56 60" aria-hidden="true"><path d="M8 14 Q6 4.5 16 4 L40 2.8 Q51 2.3 51.6 13 L52.3 42 Q52.6 52.5 42 53.6 L17 56.4 Q6.2 57.6 5.7 46 Z" '
            'fill="none" stroke="currentColor" stroke-width="8.5" stroke-linejoin="round"/></svg>')
CHEV = '<svg class="chev" viewBox="0 0 10 16" aria-hidden="true"%s><path d="M2 1.5l6.2 6.5L2 14.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
UP = '<svg class="up" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="14.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M16 24V9M10 15l6-6 6 6" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>'


def chev(top, start, color=None):
    st = ' style="top:%dpx;inset-inline-start:%dpx;%s"' % (top, start, ('color:%s;' % color) if color else '')
    return CHEV % st


# ----- الشرائح -----
S1 = ('\n    <svg class="bg" viewBox="0 0 1280 720" aria-hidden="true"><polygon fill="url(#mrSky)" points="365,0 1280,0 1280,200 995,362"/>'
      '<polygon class="f-navy" points="0,0 365,0 995,362 380,720 0,720"/><polygon class="f-green" points="995,362 1280,200 1280,530"/></svg>'
      '\n    ' + LOGO_SVG + '<p class="logo-t">§LOGO§</p>'
      '\n    <h1 class="cv-t">§CV_T§</h1>\n    <p class="cv-s">§CV_S§</p>\n    <p class="cv-p">§CV_P§</p>'
      '\n    <p class="cv-m"><bdi dir="ltr">M1</bdi></p>\n    <p class="cv-y">§YEAR§</p>\n  ')


def agenda_col(n, x):
    return ('\n    <div class="ag"%s><span class="ln"></span><span class="bar"></span><p class="n"><bdi dir="ltr">0%d</bdi></p>'
            '<h2 class="h">§AG_H§</h2><p class="d">§AG_D§</p></div>' % (P(390, x), n))


S2 = (corner() + head(2)
      + '\n    <img class="ph" src="' + A + 'building-facade.jpg" alt="§ALT2§">'
      + '\n    <div class="band"></div>\n    <p class="bh">§AG_BH§</p>\n    <p class="tx wt bp">§AG_BP§</p>'
      + ''.join(agenda_col(i + 1, x) for i, x in enumerate((35, 353, 678, 994))) + '\n  ')


def ri(n, top):
    return ('\n    <div class="ri"%s><p class="num"><bdi dir="ltr">0%d</bdi></p><h3 class="hd">§HH§</h3><p class="tx">§TX2§</p></div>' % (P(top, 907), n))


S3 = ('\n    <div class="panel"></div>' + head(3)
      + '\n    <h2 class="stmt">§ES_ST§</h2>\n    <p class="tx p1">§ES_P1§</p>\n    <p class="tx p2">§ES_P2§</p>'
      + '\n    <div class="box b1 cut-e"><h3 class="hd">§HH§</h3><p class="tx">§TX2§</p><span class="rule"></span>' + UP
      + '<p class="big"><bdi dir="ltr">60<small>%</small></bdi></p></div>'
      + '\n    <div class="box b2 cut-s"><h3 class="hd">§HH§</h3><p class="tx">§TX2§</p><span class="rule"></span>' + UP
      + '<p class="big"><bdi dir="ltr">$4.5b</bdi></p></div>'
      + ri(1, 228) + ri(2, 378) + ri(3, 531) + '\n  ')


def ov(top, lab, val='OV_V'):
    return '\n    <div class="ov"%s><b>§%s§</b><span>§%s§</span></div>' % (P(top, 30), lab, val)


def stat(x, v):
    return ('\n    <div class="st"%s><p class="v"><bdi dir="ltr">%s</bdi></p><p class="tx">§ST_T§</p></div>' % (P(495, x), v))


S4 = (head(4)
      + '\n    <p class="lead">§OV_LEAD§</p>' + ov(276, 'OV_1') + ov(328, 'OV_2') + ov(380, 'OV_3') + ov(431, 'OV_4')
      + '\n    <div class="ov"' + P(527, 30) + '><b>§OV_5§</b></div>\n    <p class="desc">§OV_DESC§</p>'
      + '\n    <img class="ph" src="' + A + 'towers-sky.jpg" alt="§ALT4§">'
      + '\n    <div class="pn cut-s"></div>' + stat(587, '30.5K') + stat(829, '3.5B$') + stat(1071, '87%') + '\n  ')


def lg(top, color):
    return ('\n    <div class="lg"%s><svg viewBox="0 0 14 14" aria-hidden="true" style="color:%s"><circle cx="7" cy="7" r="5.6" fill="none" stroke="currentColor" stroke-width="1.3"/>'
            '<circle cx="7" cy="7" r="1.7" fill="currentColor"/></svg><b><bdi dir="ltr">§LG%dV§</bdi></b><span>§LG_T§</span></div>') % (P(top, 982), color, top)


def kv(x, html, color):
    return '\n    <p class="kv"%s><bdi dir="ltr">%s</bdi></p>' % (P(526, x, extra='color:%s;' % color), html)


S5 = (corner() + head(5)
      + '\n    <h2 class="hd chart-h">§CH_H§</h2>\n    <svg class="bars" id="bar-chart" viewBox="0 0 610 265" aria-hidden="true"></svg>'
      + '\n    <div class="kb"></div>'
      + kv(46, '+17.8<small>%</small>', 'var(--green)') + kv(257, '-404.5<small>K</small>', 'var(--red)') + kv(471, '+$3.5<small>M</small>', 'var(--cyan)')
      + ''.join('\n    <p class="tx kt"%s>§KT§</p>' % P(588, x) for x in (40, 258, 470))
      + '\n    <svg class="donut" id="donut-chart" viewBox="0 0 302 302" aria-hidden="true"></svg>\n    <p class="hd dc">§CH_H§</p>'
      + lg(270, 'var(--navy)') + lg(331, 'var(--green)') + lg(391, 'var(--cyan)') + lg(452, '#C9C9C9')
      + '\n    <span class="rl"></span>\n    <p class="tx bt">§KP_BT§</p>\n  ')


def rb(top, h, bg, num, numtop, numcolor, white, ht):
    c = ' wt' if white else ''
    return (('\n    <div class="rb"%s><h3 class="hd%s" style="top:' + str(ht) + 'px">§HH§</h3><p class="tx%s" style="top:' + str(ht + 47) + 'px">§FP_T§</p><p class="big" style="top:%dpx;color:%s"><bdi dir="ltr">%s</bdi></p></div>')
            % (P(top, 867, h=h, extra='background:%s;' % bg), c, c, numtop, numcolor, num))


S6 = (head(6)
      + '\n    <h2 class="hd chart-h">§CH_H§</h2>\n    <svg class="lines" id="line-chart" viewBox="0 0 810 255" aria-hidden="true"></svg>'
      + ''.join('\n    <div class="fn"%s><p class="num"><bdi dir="ltr">0%d</bdi></p><p class="tx">§TX2§</p></div>' % (P(535, x), i + 1) for i, x in enumerate((40, 324, 609)))
      + rb(0, 260, '#D6D6D6', '60<small>%</small>', 170, 'var(--green)', False, 94)
      + rb(260, 201, 'var(--green)', '$4.5<small>M</small>', 108, '#fff', True, 23)
      + rb(461, 259, 'var(--navy)', '300<small>+</small>', 117, '#fff', True, 30)
      + corner() + '\n  ')


def oc(n, x):
    return ('\n    <span class="dot"%s></span><div class="oc"%s><p class="num"><bdi dir="ltr">0%d</bdi></p><h3 class="hd">§HH§</h3><p class="tx">§TX2§</p></div>'
            % (P(424, x - 12), P(472, x - 9), n))


S7 = ('\n    <div class="panel"></div>' + corner(True) + head(7)
      + '\n    <h2 class="stmt">§OP_ST§</h2>\n    <p class="tx p1">§ES_P1§</p>\n    <p class="tx p2">§ES_P2§</p>'
      + '\n    <span class="tl"></span>' + oc(1, 47) + oc(2, 332) + oc(3, 616)
      + '\n    <h2 class="rs">§OP_RS§</h2>\n    <h3 class="hd rh"' + P(248, 892) + '>§HH§</h3>'
      + '\n    <p class="big" style="top:293px"><bdi dir="ltr">+17.8<small>%</small></bdi></p>\n    <span class="rl"></span>'
      + '\n    <h3 class="hd rh"' + P(500, 892) + '>§HH§</h3>\n    <p class="big" style="top:545px"><bdi dir="ltr">$1.36<small>B</small></bdi></p>\n  ')


def lcol(x, cls, key):
    items = ''.join(chev(56 + i * 94 + 7, 10) + '<p class="tx"%s>§TX2§</p>' % (' style="top:%dpx"' % (56 + i * 94)) for i in range(3))
    return '\n    <div class="lc %s"%s><h3 class="hd">§%s§</h3><span class="rule"></span>%s</div>' % (cls, P(287, x), key, items)


S8 = (corner() + head(8)
      + '\n    <div class="dp"></div>\n    <h2 class="hd dh">§DP_N§</h2>\n    <p class="tx dt">§DP_T§</p>\n    <div class="mb"></div>'
      + ''.join('\n    <p class="mv"%s><bdi dir="ltr">%s</bdi></p>\n    <p class="tx ml"%s>§DP_M§</p>' % (' style="top:%dpx"' % (236 + i * 138), v, ' style="top:%dpx"' % (295 + i * 138))
                for i, v in enumerate(('54.2%', '7.3%', '3.5%')))
      + '\n    <span class="sep" style="top:352px"></span>\n    <span class="sep" style="top:490px"></span>'
      + lcol(572, 'grn', 'HH') + lcol(927, 'red', 'HH') + '\n  ')


def rows9():
    out = ''
    for t in (247, 344, 441, 540):
        out += ('\n    <div class="rw l"%s><p class="tx">§TX2§</p><h3 class="hd">§PH2§</h3></div>' % P(t, 30)
                + '<div class="rw r"%s><h3 class="hd">§PH2§</h3><p class="tx">§TX2§</p></div>' % P(t, 640))
    return out


S9 = (corner() + head(9)
      + '\n    <div class="hr cut-e"><p>§CR_C§</p></div>\n    <div class="hn cut-s"><p>§CR_R§</p></div>' + rows9() + '\n  ')


def chevrons():
    seg = ((0, 308, 'f-navy'), (308, 608, 'f-green'), (608, 910, 'f-navy'), (910, 1213, 'f-green'))
    out = '<svg class="chevs flip" viewBox="0 0 1260 135" aria-hidden="true">'
    for i, (a, b, c) in enumerate(seg):
        if i == 0:
            pts = '0,0 %d,0 %d,67.5 %d,135 0,135' % (b, b + 40, b)
        else:
            pts = '%d,0 %d,0 %d,67.5 %d,135 %d,135 %d,67.5' % (a, b, b + 40, b, a, a + 40)
        out += '<polygon class="%s" points="%s"/>' % (c, pts)
    return out + '</svg>'


def init_col(i, x, hx, nend, hcolor):
    return ('\n    <h3 class="hd ch"%s>§HH§</h3><p class="cn"%s><bdi dir="ltr">0%d</bdi></p>' % (P(243, hx, extra='color:%s;' % hcolor), P(232, nend - 70), i + 1)
            + '\n    <p class="tx bd"%s>§SI_B§</p><span class="rule"%s></span>' % (P(352, x[0]), P(429, x[1]))
            + chev(470, x[2]) + '<p class="tx it"%s>§TX2§</p>' % P(463, x[3])
            + chev(562, x[2]) + '<p class="tx it"%s>§TX2§</p>' % P(555, x[3]))


S10 = (corner() + head(10)
       + '\n    <div class="gb"></div>\n    ' + chevrons()
       + init_col(0, (40, 35, 34, 67), 40, 312, 'var(--green)') + init_col(1, (364, 355, 354, 387), 364, 618, 'var(--navy)')
       + init_col(2, (664, 655, 659, 692), 665, 908, 'var(--green)') + init_col(3, (968, 960, 962, 994), 968, 1212, 'var(--navy)') + '\n  ')

HEX = ('<svg class="hx"%s viewBox="0 0 86 88" aria-hidden="true"><polygon points="43,2 82,23.5 82,64.5 43,86 4,64.5 4,23.5" fill="%s" stroke="#fff" stroke-width="3"/>'
       '<rect x="31.5" y="32.5" width="23" height="23" fill="none" stroke="#fff" stroke-width="2.4"/><path d="M36.5 44l5 5 8.5-10" fill="none" stroke="#fff" stroke-width="2.6"/></svg>')


def lesson(i, x):
    g = i % 2 == 1
    cls = 'gr' if g else 'nv'
    hs = 40 if i == 0 else 30
    return ('\n    <div class="lc5 t %s"%s><h3 class="hd" style="inset-inline-start:%dpx">§LL_H§</h3></div>' % (cls, P(186, x), hs)
            + '<div class="lc5 b %s"%s>%s<p class="tx" style="top:63px">§LL_1§</p>%s<p class="tx" style="top:143px">§LL_2§</p></div>'
            % (cls, P(413, x), chev(68, 22), chev(148, 22))
            + HEX % (P(353, x + 82), '#A2BA42' if g else '#122F47'))


S11 = (corner() + head(11) + ''.join(lesson(i, x) for i, x in enumerate((0, 257, 514, 772, 1029))) + '\n  ')

STAIRS = ('<svg class="stairs flip" viewBox="0 0 1280 720" aria-hidden="true">'
          '<polygon class="f-navy" points="1092,0 1280,0 1280,720 0,720 0,600 458,600 458,463 668,463 668,325 881,325 881,187 1092,187"/>'
          '<rect x="0" y="600" width="458" height="55" fill="url(#mrBlueH)"/>'
          '<rect x="458" y="517" width="54" height="90" fill="url(#mrBlueV)"/>'
          '<rect x="458" y="463" width="210" height="54" fill="url(#mrGreenH)"/>'
          '<polygon points="668,380 722,380 722,478 668,517" fill="url(#mrGreenV)"/>'
          '<rect x="668" y="325" width="213" height="55" fill="url(#mrBlueH)"/>'
          '<rect x="881" y="240" width="55" height="90" fill="url(#mrBlueV)"/>'
          '<rect x="881" y="187" width="211" height="53" fill="url(#mrGreenH)"/>'
          '<polygon points="1092,50 1147,88 1147,200 1092,240" fill="url(#mrGreenV)"/></svg>')


def step(x, top, nend, ntop, n):
    return ('\n    <h3 class="hd sh"%s>§HH§</h3><p class="tx"%s>§TX2§</p><p class="sn"%s><bdi dir="ltr">0%d</bdi></p>'
            % (P(top, x), P(top + 46, x, 260), P(ntop, nend - 60), n))


S12 = ('\n    ' + STAIRS + corner(True)
       + '\n    <p class="co">§CO§</p>\n    <h1 class="tt">§T12A§<b>§T12B§</b><span>§T12C§</span></h1>\n    <p class="lead">§NQ_LEAD§</p>'
       + step(168, 484, 440, 610, 1) + step(393, 346, 652, 472, 2) + step(619, 206, 862, 334, 3) + step(825, 69, 1078, 197, 4)
       + '\n    <h3 class="hd wh">§HH§</h3>\n    <p class="big"><bdi dir="ltr">+17.8<small>%</small></bdi></p>\n    <p class="tx wt2">§TX2§</p>\n  ')

ICON_MAIL = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2.5 9.5 12 3l9.5 6.5V20a1 1 0 0 1-1 1h-17a1 1 0 0 1-1-1z" opacity=".35"/><rect x="6" y="5" width="12" height="9" rx=".6"/><path d="M8 7.5h8M8 9.6h8M8 11.7h5" stroke="#A2BA40" stroke-width="1.1"/><path d="M2.5 10.2 12 16l9.5-5.8V20a1 1 0 0 1-1 1h-17a1 1 0 0 1-1-1z"/></svg>'
ICON_WEB = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9.2"/><ellipse cx="12" cy="12" rx="4" ry="9.2"/><path d="M2.8 12h18.4M4.5 7h15M4.5 17h15"/></svg>'
ICON_TEL = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 3.5 9 6.4c.4.5.4 1.2 0 1.7L7.7 9.6c.9 2 2.6 3.8 4.7 4.7l1.5-1.3c.5-.4 1.2-.4 1.7 0l2.9 2.4c.5.4.6 1.2.1 1.7l-1.5 1.7c-.6.6-1.5.9-2.4.6C9.3 17.9 6.1 14.7 4.6 9.3c-.3-.9 0-1.8.6-2.4l1.4-1.5z"/>'
            '<path d="M13 3.5a7.5 7.5 0 0 1 7.5 7.5M13 6.5a4.5 4.5 0 0 1 4.5 4.5M13 9.3a1.7 1.7 0 0 1 1.7 1.7" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>')

S13 = ('\n    <svg class="bg" viewBox="0 0 1280 720" aria-hidden="true">'
       '<polygon fill="url(#mrSky)" points="547,0 1250,0 885,345"/>'
       '<polygon class="f-navy" points="0,0 533,0 885,358 535,720 0,720"/>'
       '<polygon class="f-green" points="1280,15 889,360 1280,705"/>'
       '<polygon points="35,437 905,437 960,490 960,670 90,670 35,618" fill="#fff" stroke="#A2BA40" stroke-width="3"/></svg>'
       '\n    <p class="bn">§TY_BN§</p>\n    <h1 class="ty">§TY_T§</h1>\n    <p class="cw">§TY_C§</p>\n    <p class="tp">§TY_P§</p>'
       + ''.join('\n    <div class="ci"%s>%s</div><h3 class="cl"%s>§%s§</h3><p class="tx ct"%s>§TY_IT§</p>' % (P(463, cx - 34), ic, P(556, lx), k, P(591, lx))
                 for cx, lx, ic, k in ((107, 75, ICON_MAIL, 'TY_E'), (402, 377, ICON_WEB, 'TY_W'), (707, 680, ICON_TEL, 'TY_P2')))
       + '\n    ' + LOGO_SVG + '<p class="logo-t">§LOGO§</p>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]

JSON_BLOCKS = {
    'chart-data': {
        'ar': {'labels': ['M1', 'M2', 'M3', 'M4'], 'max': 6, 'step': 2, 'series': [
            {'name': 'السلسلة 1', 'color': '#122F47', 'values': [4.3, 2.5, 3.5, 4.5]},
            {'name': 'السلسلة 2', 'color': '#A2BA40', 'values': [2.4, 4.4, 1.8, 2.8]}]},
        'en': {'labels': ['M1', 'M2', 'M3', 'M4'], 'max': 6, 'step': 2, 'series': [
            {'name': 'Series 1', 'color': '#122F47', 'values': [4.3, 2.5, 3.5, 4.5]},
            {'name': 'Series 2', 'color': '#A2BA40', 'values': [2.4, 4.4, 1.8, 2.8]}]},
    },
    'chart-data-2': {
        'ar': {'labels': ['الفئة 1', 'الفئة 2', 'الفئة 3', 'الفئة 4'], 'values': [59, 23, 10, 8], 'colors': ['#122F47', '#A2BA40', '#4CC6E2', '#D6D6D6']},
        'en': {'labels': ['Category 1', 'Category 2', 'Category 3', 'Category 4'], 'values': [59, 23, 10, 8], 'colors': ['#122F47', '#A2BA40', '#4CC6E2', '#D6D6D6']},
    },
    'chart-data-3': {
        'ar': {'labels': ['M1', 'M2', 'M3', 'M4'], 'max': 6, 'step': 2, 'series': [
            {'name': 'السلسلة 1', 'color': '#122F47', 'values': [4.3, 2.5, 3.5, 4.5]},
            {'name': 'السلسلة 2', 'color': '#A2BA40', 'values': [2.4, 4.4, 1.8, 2.8]}]},
        'en': {'labels': ['M1', 'M2', 'M3', 'M4'], 'max': 6, 'step': 2, 'series': [
            {'name': 'Series 1', 'color': '#122F47', 'values': [4.3, 2.5, 3.5, 4.5]},
            {'name': 'Series 2', 'color': '#A2BA40', 'values': [2.4, 4.4, 1.8, 2.8]}]},
    },
}

EXTRA_SCRIPT = r"""  // ----- الرسوم الثلاثة: أعمدة مجمّعة، حلقة، خطوط؛ X() يعكس الإحداثي الأفقي للعربية فتبدأ الفئة الأولى من اليمين -----
  var NS = 'http://www.w3.org/2000/svg';
  function J(id) { return JSON.parse(document.getElementById(id).textContent); }
  function E(tag, a, p) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function T(p, x, y, s, anchor) { var t = E('text', { x: x, y: y, 'text-anchor': anchor || 'middle', 'dominant-baseline': 'central', 'font-size': 15, fill: '#595959' }, p); t.textContent = s; return t; }
  // أعمدة مجمّعة (شريحة 5): محور القيم في جهة البداية
  (function () {
    var d = J('chart-data'), s = document.getElementById('bar-chart'), W = 610, X = function (x) { return RTL ? W - x : x; };
    var y0 = 222, unit = 201 / d.max, gl = 34, gr = 595, step = 140, c0 = 104, bw = 40;
    for (var v = 0; v <= d.max; v += d.step) {
      var y = y0 - v * unit;
      E('line', { x1: X(gl), y1: y, x2: X(gr), y2: y, stroke: '#D9D9D9', 'stroke-width': 1 }, s);
      T(s, X(14), y, String(v));
    }
    d.labels.forEach(function (lb, i) {
      var c = c0 + i * step;
      d.series.forEach(function (se, k) {
        var h = se.values[i] * unit, x = c - bw + k * bw;
        E('rect', { x: RTL ? W - x - bw : x, y: y0 - h, width: bw, height: h, fill: se.color }, s);
      });
      T(s, X(c), 246, lb);
    });
  })();
  // حلقة (شريحة 5): تبدأ من الأعلى باتجاه عقارب الساعة (عكسها للعربية)
  (function () {
    var d = J('chart-data-2'), s = document.getElementById('donut-chart'), cx = 151, cy = 151, r = 121.5, sw = 51;
    var tot = d.values.reduce(function (a, b) { return a + b; }, 0), a0 = 0, dirx = RTL ? -1 : 1;
    function pt(a) { return [cx + dirx * r * Math.sin(a), cy - r * Math.cos(a)]; }
    d.values.forEach(function (v, i) {
      var a1 = a0 + v / tot * Math.PI * 2, p0 = pt(a0), p1 = pt(a1), large = (a1 - a0) > Math.PI ? 1 : 0;
      E('path', { d: 'M' + p0[0] + ',' + p0[1] + ' A' + r + ',' + r + ' 0 ' + large + ' ' + (RTL ? 0 : 1) + ' ' + p1[0] + ',' + p1[1], fill: 'none', stroke: d.colors[i % d.colors.length], 'stroke-width': sw }, s);
      a0 = a1;
    });
  })();
  // خطوط بعلامات (شريحة 6)
  (function () {
    var d = J('chart-data-3'), s = document.getElementById('line-chart'), W = 810, X = function (x) { return RTL ? W - x : x; };
    var y0 = 214, unit = 200 / d.max, gl = 34, gr = 801, x0 = 129, step = 192;
    for (var v = 0; v <= d.max; v += d.step) {
      var y = y0 - v * unit;
      E('line', { x1: X(gl), y1: y, x2: X(gr), y2: y, stroke: '#D9D9D9', 'stroke-width': 1 }, s);
      T(s, X(14), y, String(v));
    }
    d.labels.forEach(function (lb, i) { T(s, X(x0 + i * step), 237, lb); });
    d.series.forEach(function (se) {
      var pts = se.values.map(function (v, i) { return X(x0 + i * step) + ',' + (y0 - v * unit); });
      E('polyline', { points: pts.join(' '), fill: 'none', stroke: se.color, 'stroke-width': 2.6, 'stroke-linejoin': 'round' }, s);
      pts.forEach(function (p) { var q = p.split(','); E('circle', { cx: q[0], cy: q[1], r: 6, fill: se.color }, s); });
    });
  })();"""

TX2 = {'ar': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'en': 'Insert your desired text here. This is a sample text.'}

STR = {
    'ar': {
        'CO': 'اسم شركتك هنا', 'LOGO': 'شعار شركتك هنا', 'HH': 'العنوان هنا', 'TX2': TX2['ar'], 'PH2': 'عنوان نائب',
        'CV_T': 'تقرير الإدارة', 'CV_S': 'قالب عرض تقديمي', 'YEAR': 'السنة',
        'CV_P': 'أدخل العبارة المطلوبة هنا. أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'T2A': 'شريحة ', 'T2B': 'جدول الأعمال', 'T2C': '', 'ALT2': 'واجهة مبنى حديث بشرفات زجاجية متعرجة',
        'AG_BH': 'أدخل عبارة العنوان هنا', 'AG_BP': TX2['ar'], 'AG_H': 'عنوان الموضوع النائب', 'AG_D': 'أدخل النص المطلوب هنا',
        'T3A': 'شريحة ', 'T3B': 'الملخص التنفيذي', 'T3C': '', 'ES_ST': 'أدخل عبارة العنوان هنا حول موضوعك.',
        'ES_P1': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.', 'ES_P2': TX2['ar'],
        'T4A': 'شريحة ', 'T4B': 'نظرة عامة على الأعمال', 'T4C': '', 'OV_LEAD': 'أدخل العبارة المطلوبة هنا. أدخل النص المطلوب هنا.',
        'OV_1': 'اسم الشركة:', 'OV_2': 'تاريخ التأسيس:', 'OV_3': 'القطاعات:', 'OV_4': 'المبيعات السنوية:', 'OV_V': 'أدخل النص هنا',
        'OV_5': 'وصف النشاط:', 'OV_DESC': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن الشركة.',
        'ALT4': 'أبراج شاهقة تحت سماء زرقاء بلقطة من الأسفل', 'ST_T': 'أدخل العبارة المطلوبة هنا. هذا نص توضيحي.',
        'T5A': 'شريحة ', 'T5B': 'مؤشرات الأداء الرئيسية', 'T5C': '', 'CH_H': 'عنوان نائب', 'KT': 'أدخل النص المطلوب هنا.',
        'LG270V': '15%', 'LG331V': '23%', 'LG391V': '45%', 'LG452V': '15%', 'LG_T': 'أدخل النص هنا',
        'KP_BT': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'T6A': 'شريحة ', 'T6B': 'الأداء المالي', 'T6C': '', 'FP_T': 'أدخل النص المطلوب هنا.',
        'T7A': 'شريحة ', 'T7B': 'أبرز العمليات', 'T7C': '', 'OP_ST': 'أدخل عبارة العنوان هنا حول موضوعك.', 'OP_RS': 'أدخل عبارة العنوان هنا.',
        'T8A': 'شريحة ', 'T8B': 'تحديثات الأقسام', 'T8C': '', 'DP_N': 'اسم القسم', 'DP_T': TX2['ar'], 'DP_M': 'أدخل العنوان هنا',
        'T9A': 'شريحة ', 'T9B': 'التحديات والمخاطر', 'T9C': '', 'CR_C': 'التحديات', 'CR_R': 'الحد من المخاطر',
        'T10A': 'شريحة ', 'T10B': 'المبادرات الاستراتيجية', 'T10C': '', 'SI_B': TX2['ar'],
        'T11A': 'شريحة ', 'T11B': 'الدروس المستفادة', 'T11C': '', 'LL_H': 'أدخل عبارة العنوان هنا.', 'LL_1': 'أدخل النص المطلوب هنا.', 'LL_2': 'هذا نص توضيحي.',
        'T12A': 'شريحة ', 'T12B': 'أولويات الربع القادم', 'T12C': '', 'NQ_LEAD': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'TY_BN': 'اسم نشاطك التجاري هنا', 'TY_T': 'شكرًا لكم', 'TY_C': 'تواصل معنا',
        'TY_P': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك. هذا نص توضيحي.',
        'TY_E': 'البريد الإلكتروني', 'TY_W': 'الموقع الإلكتروني', 'TY_P2': 'التواصل', 'TY_IT': 'أدخل النص المطلوب هنا.',
    },
    'en': {
        'CO': 'YOUR COMPANY NAME HERE', 'LOGO': 'YOUR COMPANY LOGO HERE', 'HH': 'Heading Here', 'TX2': TX2['en'], 'PH2': 'Heading Placeholder',
        'CV_T': 'MANAGEMENT REPORT', 'CV_S': 'PRESENTATION TEMPLATE', 'YEAR': 'YEAR',
        'CV_P': 'Insert your desired statement here. Insert your desired text here. This is a sample text.',
        'T2A': '', 'T2B': 'AGENDA', 'T2C': ' SLIDE', 'ALT2': 'Modern building facade with curving glass balconies',
        'AG_BH': 'Insert your heading statement here', 'AG_BP': TX2['en'], 'AG_H': 'Topic Placeholder', 'AG_D': 'Insert desired text here',
        'T3A': '', 'T3B': 'EXECUTIVE SUMMARY', 'T3C': ' SLIDE', 'ES_ST': 'Insert your heading statement here about your topic.',
        'ES_P1': 'Insert your desired text here. This is a sample text. A brief statement about your topic.', 'ES_P2': TX2['en'],
        'T4A': '', 'T4B': 'BUSINESS OVERVIEW', 'T4C': ' SLIDE', 'OV_LEAD': 'Insert your desired statement here. Insert your desired text here.',
        'OV_1': 'COMPANY NAME:', 'OV_2': 'ESTABLISHED DATE:', 'OV_3': 'INDUSTRIES:', 'OV_4': 'ANNUAL SALES:', 'OV_V': 'Insert text here',
        'OV_5': 'BUSINESS DESCRIPTION:', 'OV_DESC': 'Insert your desired text here. This is a sample text. A brief statement about the company.',
        'ALT4': 'Skyscrapers against a blue sky seen from below', 'ST_T': 'Insert your desired statement here. This is a sample text.',
        'T5A': '', 'T5B': 'KEY PERFORMANCE INDICATORS', 'T5C': ' SLIDE', 'CH_H': 'Heading Placeholder', 'KT': 'Insert your desired text here.',
        'LG270V': '15%', 'LG331V': '23%', 'LG391V': '45%', 'LG452V': '15%', 'LG_T': 'Insert text Here',
        'KP_BT': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'T6A': '', 'T6B': 'FINANCIAL PERFORMANCE', 'T6C': ' SLIDE', 'FP_T': 'Insert your desired text here.',
        'T7A': '', 'T7B': 'OPERATIONAL HIGHLIGHTS', 'T7C': ' SLIDE', 'OP_ST': 'Insert your heading statement here about your topic.', 'OP_RS': 'Insert your heading statement here.',
        'T8A': '', 'T8B': 'DEPARTMENT UPDATES', 'T8C': ' SLIDE', 'DP_N': 'Department Name', 'DP_T': TX2['en'], 'DP_M': 'Insert heading here',
        'T9A': '', 'T9B': 'CHALLENGES AND RISKS', 'T9C': ' SLIDE', 'CR_C': 'Challenges', 'CR_R': 'Risk Mitigation',
        'T10A': '', 'T10B': 'STRATEGIC INITIATIVES', 'T10C': ' SLIDE', 'SI_B': TX2['en'],
        'T11A': '', 'T11B': 'LESSONS LEARNED', 'T11C': ' SLIDE', 'LL_H': 'Insert heading statement here.', 'LL_1': 'Insert your desired text here.', 'LL_2': 'This is a sample text.',
        'T12A': '', 'T12B': 'NEXT QUARTER PRIORITIES', 'T12C': ' SLIDE', 'NQ_LEAD': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'TY_BN': 'YOUR BUSINESS NAME HERE', 'TY_T': 'Thank You', 'TY_C': 'Connect With Us',
        'TY_P': 'Insert your desired text here. This is a sample text. A brief statement about your topic. This is a sample text.',
        'TY_E': 'EMAIL', 'TY_W': 'WEBSITE', 'TY_P2': 'CONTACT', 'TY_IT': 'Insert your desired text here.',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '📋',
    'name': 'تقرير الإدارة', 'nameEn': 'Management Report',
    'description': 'ثلاث عشرة شريحة لتقرير إداري: ملخص، أعمال، مؤشرات ورسوم، عمليات، أقسام، مخاطر، مبادرات، دروس وأولويات',
    'descriptionEn': 'Thirteen management report slides: summary, business, KPIs and charts, operations, risks, initiatives and priorities',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'نظرة عامة على الأعمال', 'titleEn': 'Business Overview', 'needsData': True},
        {'title': 'مؤشرات الأداء الرئيسية (رسمان)', 'titleEn': 'Key Performance Indicators (charts)', 'needsData': True},
        {'title': 'الأداء المالي (رسم خطي)', 'titleEn': 'Financial Performance (line chart)', 'needsData': True},
        {'title': 'أبرز العمليات', 'titleEn': 'Operational Highlights', 'needsData': True},
        {'title': 'تحديثات الأقسام', 'titleEn': 'Department Updates', 'needsData': True},
        {'title': 'التحديات والمخاطر', 'titleEn': 'Challenges and Risks'},
        {'title': 'المبادرات الاستراتيجية', 'titleEn': 'Strategic Initiatives'},
        {'title': 'الدروس المستفادة', 'titleEn': 'Lessons Learned'},
        {'title': 'أولويات الربع القادم', 'titleEn': 'Next Quarter Priorities', 'needsData': True},
        {'title': 'شكرًا وتواصل معنا', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ أرقام رسم الأعمدة في chart-data والحلقة في chart-data-2 والخطوط في chart-data-3.',
}
