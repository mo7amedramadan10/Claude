# -*- coding: utf-8 -*-
# نموذج «استراتيجية الشركات والتخطيط»: اثنتا عشرة شريحة بهوية كحلية/بنية فاتحة وخلفيات منقّطة خفيفة: غلاف بصورة مبنى،
# نظرة تنفيذية بمؤشرات، جدول المشهد الحالي، الأولويات، فرص النمو، لمحة الأداء (رسم أعمدة من chart-data)، منظور العملاء،
# نموذج التشغيل (خط زمني)، محفظة المبادرات (جدول)، خارطة طريق بأسهم، النظرة الاستراتيجية، وشريحة التواصل.
KEY = 'sl-corporate-strategy-planning'
TITLE = {'ar': 'استراتيجية الشركات والتخطيط', 'en': 'Corporate Strategy & Planning'}
COMMENT = 'نموذج «استراتيجية الشركات والتخطيط»: عناوين غامقة رمادية داكنة، كتل كحلية (#1B3E50) وبنية فاتحة (#AA8769)، نسيج نقاط خفيف (.dots)، صور مقصوصة، أسهم خارطة الطريق بقصّ مائل ينعكس في العربية، ورسم أعمدة من كتلة chart-data.'
VARS = '--ink: #2B363A; --ink-2: #595959; --navy: #1B3E50; --tan: #AA8769; --gray: #F2F2F2; --light: #D9D9D9; --accent: #AA8769; --bg: #FFFFFF;'
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .t { position: absolute; margin: 0; }
  .blk { position: absolute; }
  .photo { position: absolute; object-fit: cover; display: block; }
  html[dir="rtl"] .flip { transform: scaleX(-1); }
  /* نسيج النقاط الخفيف يتلاشى نحو الداخل */
  .dots { position: absolute; background-image: radial-gradient(circle, rgb(0 0 0 / .07) 1.1px, transparent 1.5px); background-size: 7px 7px;
    -webkit-mask-image: linear-gradient(135deg, #000 0%, rgb(0 0 0 / .45) 35%, transparent 70%); mask-image: linear-gradient(135deg, #000 0%, rgb(0 0 0 / .45) 35%, transparent 70%); }
  html[dir="rtl"] .dots { -webkit-mask-image: linear-gradient(-135deg, #000 0%, rgb(0 0 0 / .45) 35%, transparent 70%); mask-image: linear-gradient(-135deg, #000 0%, rgb(0 0 0 / .45) 35%, transparent 70%); }
  .dots.lt { background-image: radial-gradient(circle, rgb(255 255 255 / .09) 1.2px, transparent 1.6px); -webkit-mask-image: linear-gradient(180deg, #000, rgb(0 0 0 / .6)); mask-image: linear-gradient(180deg, #000, rgb(0 0 0 / .6)); }
  /* العنوان والعنوان الفرعي المشتركان */
  .ttl { position: absolute; top: 50px; inset-inline-start: 83px; margin: 0; font-size: 50px; line-height: 57px; font-weight: 700; color: var(--ink); letter-spacing: -1px; white-space: nowrap; }
  html[lang="ar"] .ttl { font-size: 50px; line-height: 62px; top: 44px; letter-spacing: 0; font-weight: 800; }
  .sub { position: absolute; top: 178px; inset-inline-start: 83px; margin: 0; font-size: 26px; line-height: 36px; color: var(--navy); white-space: nowrap; }
  .sub.one { top: 120px; }
  .p { font-size: 18.5px; line-height: 25.8px; color: var(--ink-2); letter-spacing: .1px; }
  html[lang="ar"] .p { letter-spacing: 0; }
  .h { font-size: 22px; line-height: 29px; font-weight: 700; color: var(--ink); }
  .w { color: #fff; } .wl { color: var(--light); }
  .arch { position: absolute; width: 20px; height: 14px; color: var(--navy); }
  .hl { position: absolute; height: 2px; background: var(--navy); }
  .logo { position: absolute; color: #fff; }
  /* 1) الغلاف */
  .s1 .big { top: 196px; inset-inline-start: 83px; font-size: 64px; line-height: 70px; font-weight: 700; color: #fff; letter-spacing: -1.2px; white-space: nowrap; }
  html[lang="ar"] .s1 .big { font-size: 62px; line-height: 76px; top: 176px; letter-spacing: 0; font-weight: 800; }
  .s1 .logot { top: 66px; inset-inline-start: 152px; font-size: 16px; line-height: 23px; letter-spacing: 2px; color: #fff; }
  html[lang="ar"] .s1 .logot { letter-spacing: 0; font-size: 17px; }
  .s1 .rule { position: absolute; top: 426px; inset-inline-start: 71px; width: 435px; height: 4px; background: var(--tan); }
  .s1 .pt { top: 450px; inset-inline-start: 82px; font-size: 30px; line-height: 40px; letter-spacing: 3.6px; color: #fff; white-space: nowrap; }
  html[lang="ar"] .s1 .pt { letter-spacing: 0; font-size: 32px; }
  .s1 .pn { top: 597px; inset-inline-start: 82px; font-size: 22px; line-height: 30px; font-weight: 700; color: var(--tan); }
  .s1 .pd { top: 648px; inset-inline-start: 82px; font-size: 18px; line-height: 26px; color: #767676; }
  /* 2) نظرة تنفيذية */
  .s2 .q { top: 92px; inset-inline-start: 706px; font-size: 39px; line-height: 52px; color: var(--navy); white-space: nowrap; letter-spacing: -.3px; }
  html[lang="ar"] .s2 .q { letter-spacing: 0; font-size: 38px; line-height: 54px; top: 88px; }
  .s2 .num { top: 380px; font-size: 88px; line-height: 104px; font-weight: 300; color: #fff; letter-spacing: -1px; }
  .s2 .it { position: absolute; top: 530px; width: 300px; }
  .s2 .it h2 { margin: 0; } .s2 .it p { margin: 15px 0 0; }
  /* 3) المشهد الحالي */
  .s3 .tbl { position: absolute; top: 249px; inset-inline-start: 73px; width: 1134px; border-collapse: collapse; table-layout: fixed; }
  .s3 .tbl col.c1 { width: 274px; } .s3 .tbl col.c2 { width: 313px; }
  .s3 .tbl th, .s3 .tbl td { text-align: start; padding: 0; padding-inline-start: 20px; white-space: nowrap; }
  .s3 .tbl th { height: 81px; font-size: 22px; font-weight: 700; color: #fff; border-bottom: 1px solid rgb(255 255 255 / .55); }
  .s3 .tbl td { height: 64px; font-size: 18.5px; color: #fff; border-bottom: 1px solid rgb(255 255 255 / .55); }
  .s3 .tbl tr:last-child td { border-bottom: 0; }
  .s3 .tbl th:nth-child(2), .s3 .tbl td:nth-child(2) { color: var(--ink-2); padding-inline-start: 37px; border-bottom-color: #D9D9D9; }
  .s3 .tbl th:nth-child(2) { color: var(--ink); }
  .s3 .tbl th:nth-child(3), .s3 .tbl td:nth-child(3) { padding-inline-start: 39px; }
  .s3 .tbl td:nth-child(3) { color: #E6E6E6; }
  .s3 .foot { top: 653px; inset-inline-start: 669px; font-size: 21px; line-height: 30px; color: var(--ink-2); white-space: nowrap; }
  /* 4) الأولويات */
  .s4 .q { top: 64px; inset-inline-start: 923px; width: 320px; font-size: 25px; line-height: 32px; color: var(--navy); letter-spacing: -.3px; }
  .s4 .q b { font-weight: 700; }
  .s4 .no { font-size: 23px; line-height: 30px; font-weight: 700; color: var(--navy); }
  .s4 .no.w { color: #fff; }
  .s4 .card { position: absolute; top: 290px; inset-inline-start: 567px; width: 353px; height: 344px; background: #fff; padding: 46px 28px 0 40px; }
  html[dir="rtl"] .s4 .card { padding: 46px 40px 0 28px; }
  .s4 .card .n3 { margin: 0; font-size: 54px; line-height: 70px; font-weight: 700; color: var(--navy); }
  .s4 .card h2 { margin: 26px 0 0; font-size: 25px; line-height: 32px; font-weight: 700; color: var(--ink); }
  .s4 .card p { margin: 18px 0 0; }
  /* 5) فرص النمو */
  .s5 .wq { top: 434px; inset-inline-start: 81px; font-size: 34px; line-height: 44px; color: var(--navy); white-space: nowrap; }
  .s5 .cd { position: absolute; inset-inline-start: 579px; width: 401px; height: 207px; padding: 38px 51px 0; }
  .s5 .cd p { margin: 17px 0 0; }
  .s5 .big { top: 495px; inset-inline-start: 630px; font-size: 66px; line-height: 80px; font-weight: 700; color: #fff; letter-spacing: -1px; }
  /* 6) لمحة الأداء */
  .s6 .kp { top: 470px; inset-inline-start: 84px; font-size: 62px; line-height: 80px; font-weight: 700; color: var(--navy); letter-spacing: -1px; white-space: nowrap; }
  .s6 .chart { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; pointer-events: none; }
  .s6 .co { position: absolute; padding-inline-start: 17px; border-inline-start: 2px solid var(--navy); height: 110px; }
  .s6 .co b { display: block; font-size: 29px; line-height: 38px; font-weight: 700; color: var(--navy); letter-spacing: -1px; white-space: nowrap; }
  .s6 .co span { display: block; font-size: 17.5px; line-height: 24px; color: #808080; white-space: nowrap; }
  .s6 .co.hi { border-inline-start-color: var(--tan); } .s6 .co.hi b { color: var(--tan); }
  /* 7) منظور العملاء */
  .s7 .qb { position: absolute; top: 336px; inset-inline-start: 26px; width: 709px; height: 194px; background: var(--tan); }
  .s7 .bar1 { position: absolute; top: 377px; inset-inline-start: 80px; width: 9px; height: 123px; background: #E3D3C5; }
  .s7 .bar2 { position: absolute; top: 371px; inset-inline-start: 90px; width: 11px; height: 131px; background: #F6EFE9; }
  .s7 .qt { top: 383px; inset-inline-start: 129px; font-size: 40px; line-height: 51px; font-weight: 300; color: #fff; white-space: nowrap; letter-spacing: -.4px; }
  html[lang="ar"] .s7 .qt { font-weight: 400; font-size: 38px; line-height: 54px; top: 378px; letter-spacing: 0; }
  .s7 .no { font-size: 23px; line-height: 30px; font-weight: 700; color: #fff; }
  /* 8) نموذج التشغيل */
  .s8 .tl { position: absolute; top: 40px; inset-inline-start: 204px; width: 2px; height: 640px; background: #A88A70; }
  .s8 .tdot { position: absolute; width: 8px; height: 8px; border-radius: 50%; background: #A88A70; inset-inline-start: 201px; }
  .s8 .chev { position: absolute; inset-inline-start: 197px; width: 18px; height: 10px; color: #A88A70; }
  .s8 .dt { position: absolute; inset-inline-end: 1110px; text-align: end; }
  .s8 .dt b { display: block; font-size: 24px; line-height: 32px; font-weight: 700; color: var(--navy); letter-spacing: -.5px; }
  .s8 .dt span { display: block; margin-top: 7px; font-size: 18.5px; line-height: 25px; color: var(--ink-2); }
  .s8 .st { position: absolute; inset-inline-start: 234px; width: 360px; }
  .s8 .st h2 { margin: 0; white-space: nowrap; } .s8 .st p { margin: 10px 0 0; }
  .s8 .ttl, .s8 .sub { inset-inline-start: 791px; color: #fff; }
  .s8 .rp { top: 432px; inset-inline-start: 791px; width: 425px; }
  .s8 .rp p { margin: 0 0 25px; }
  /* 9) محفظة المبادرات */
  .s9 .th { position: absolute; top: 243px; }
  .s9 .th h2 { margin: 0; font-size: 22px; line-height: 32px; font-weight: 700; color: #fff; }
  .s9 .th p { margin: 6px 0 0; font-size: 18.5px; line-height: 25px; color: #F3EBE3; }
  .s9 .rl { font-size: 22px; line-height: 29px; font-weight: 700; color: var(--navy); }
  .s9 .cell { width: 280px; }
  /* 10) خارطة الطريق */
  .s10 .tanb { position: absolute; top: 207px; inset-inline-start: 0; width: 1280px; height: 180px; background: var(--tan); clip-path: polygon(0 0, 90.86% 0, 100% 68.3%, 100% 100%, 0 100%); }
  .s10 .navb { position: absolute; top: 291px; inset-inline-start: 0; width: 1280px; height: 164px; background: var(--navy); clip-path: polygon(0 0, 94% 0, 100% 50%, 94% 100%, 0 100%); }
  html[dir="rtl"] .s10 .tanb { clip-path: polygon(9.14% 0, 100% 0, 100% 100%, 0 100%, 0 68.3%); }
  html[dir="rtl"] .s10 .navb { clip-path: polygon(6% 0, 100% 0, 100% 100%, 6% 100%, 0 50%); }
  .s10 .yr { top: 228px; font-size: 34px; line-height: 46px; font-weight: 700; color: #fff; }
  .s10 .rh { top: 324px; font-size: 25px; line-height: 32px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s10 .rv { top: 396px; font-size: 19px; line-height: 26px; font-weight: 700; color: var(--tan); white-space: nowrap; letter-spacing: .3px; }
  .s10 .rp { top: 477px; width: 215px; }
  .s10 .ln { position: absolute; top: 645px; inset-inline-start: 0; width: 1280px; height: 1.5px; background: #C9B9AA; }
  .s10 .foot, .s9 .foot { top: 670px; inset-inline-start: 83px; white-space: nowrap; }
  .s9 .foot { inset-inline-start: 81px; color: var(--light); }
  /* 11) النظرة الاستراتيجية */
  .s11 .cx { position: absolute; top: 194px; inset-inline-start: 582px; width: 698px; height: 2px; background: var(--navy); }
  .s11 .cy { position: absolute; top: 48px; inset-inline-start: 903px; width: 2px; height: 268px; background: linear-gradient(180deg, transparent, var(--navy) 18%, var(--navy) 82%, transparent); }
  .s11 .ou { position: absolute; }
  .s11 .ou i { display: block; width: 18px; height: 18px; border-radius: 50%; background: var(--tan); margin-bottom: 15px; }
  .s11 .ou h2 { margin: 0; font-size: 20.5px; white-space: nowrap; } .s11 .ou p { margin: 4px 0 0; }
  /* 12) التواصل */
  .s12 .gt { top: 213px; inset-inline-start: 0; width: 1280px; text-align: center; font-size: 26px; line-height: 36px; font-weight: 400; color: var(--tan); }
  html[lang="ar"] .s12 .gt { font-weight: 400; }
  .s12 .end { top: 276px; inset-inline-start: 0; width: 1280px; text-align: center; font-size: 66px; line-height: 84px; font-weight: 700; color: #fff; letter-spacing: -1.4px; white-space: nowrap; }
  html[lang="ar"] .s12 .end { letter-spacing: 0; font-weight: 800; }
  .s12 .box { position: absolute; top: 421px; inset-inline-start: 250px; width: 780px; height: 225px; background: var(--tan); }
  .s12 .dv { position: absolute; top: 470px; inset-inline-start: 639px; width: 2px; height: 155px; background: linear-gradient(180deg, transparent, #3B3F44 50%, transparent); }
  .s12 .ci { position: absolute; top: 488px; width: 390px; text-align: center; color: #fff; }
  .s12 .ci svg { width: 46px; height: 46px; margin: 0 auto; }
  .s12 .ci p { margin: 26px 0 0; font-size: 19px; line-height: 26px; color: #fff; }
  .s12 .foot { top: 671px; inset-inline-start: 0; width: 1280px; text-align: center; white-space: nowrap; color: #6E6E6E; }"""

ARCH = '<svg class="arch" viewBox="0 0 20 14" aria-hidden="true" style="%s"><path fill="none" stroke="currentColor" stroke-width="2.4" d="M1.5 14V10a8.5 8.5 0 0 1 17 0v4M6.3 14v-4a3.7 3.7 0 0 1 7.4 0v4"/></svg>'
LOGO = ('<svg class="logo" viewBox="0 0 42 46" aria-hidden="true" style="%s"><path fill="currentColor" fill-rule="evenodd" d="M8 2c10-3 26 0 31 4 4 3 3 24-2 34-4 6-23 8-32 4C1 42 0 32 1 21 1 11 3 4 8 2zm6 8c-4 1-5 7-5 14 0 7 1 13 3 14 6 2 17 1 19-3 3-5 3-20 1-22-4-3-14-4-18-3z"/></svg>')
MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14"/><path d="M2.5 5.5l9.5 8 9.5-8"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true"><path d="M8 3.5l3 4.2-2 2.3a12 12 0 0 0 5 5l2.3-2 4.2 3-2.3 3.4c-.5.7-1.4 1-2.2.7A19 19 0 0 1 4 8.3c-.3-.8 0-1.7.7-2.2z"/><path d="M14.5 3.5a6 6 0 0 1 6 6M14 6.8a3 3 0 0 1 3.2 3.2"/></svg>'
CHEV = '<svg class="chev" viewBox="0 0 18 10" aria-hidden="true" style="top:%dpx"><path fill="none" stroke="currentColor" stroke-width="2" d="M1.5 1.5L9 8.5l7.5-7"/></svg>'


def img(cls, name, alt, style):
    return '<img class="photo %s" src="/templates/freeform/%s/assets/%s.jpg" alt="%s" style="%s">' % (cls, KEY, name, alt, style)


def box(x, y, w, h, color, extra=''):
    return '<span class="blk" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;background:%s%s"></span>' % (y, x, w, h, color, extra)


def dots(x, y, w, h, cls='dots'):
    return '<span class="%s" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"></span>' % (cls, y, x, w, h)


def T(x, y, cls, tok, tag='p', style=''):
    return '<%s class="t %s" style="top:%dpx;inset-inline-start:%dpx%s">§%s§</%s>' % (tag, cls, y, x, (';' + style) if style else '', tok, tag)


S1 = ('\n    ' + box(0, 0, 1280, 543, 'var(--navy)') + dots(0, 543, 694, 177) + box(694, 216, 586, 504, 'var(--tan)') +
      '\n    ' + img('', 'building', 'مبنى شركات زجاجي حديث', 'top:83px;inset-inline-start:694px;width:513px;height:571px') +
      '\n    ' + LOGO % 'top:66px;inset-inline-start:91px;width:40px;height:44px' +
      '\n    <p class="t logot">§LOGO§</p>'
      '\n    <h1 class="t big">§BIG§</h1><span class="rule"></span>'
      '\n    <p class="t pt">§PT§</p>'
      '\n    <p class="t pn">§PN§</p><p class="t pd">§PD§</p>\n  ')


def s2it(n, x):
    return ('<p class="t num" style="inset-inline-start:%dpx">§N2%d§</p>' % (x + 3, n) +
            '<div class="it" style="inset-inline-start:%dpx"><h2 class="h">§H2%d§</h2><p class="p">§P2%d§</p></div>' % (x, n, n))


S2 = ('\n    ' + dots(0, 0, 1280, 360) +
      '\n    <h1 class="ttl">§T2§</h1><p class="sub">§SUB§</p>'
      '\n    <p class="t q">§Q2§</p>'
      '\n    ' + ARCH % 'top:240px;inset-inline-start:708px' + '<span class="hl" style="top:246px;inset-inline-start:753px;width:527px"></span>'
      '\n    ' + box(0, 360, 1115, 141, 'var(--navy)') + box(1115, 360, 165, 141, 'var(--tan)') + box(0, 501, 1280, 219, 'var(--gray)') +
      '\n    ' + s2it(1, 81) + s2it(2, 439) + s2it(3, 796) + '\n  ')

ROWS3 = 4
S3 = ('\n    ' + box(0, 0, 1280, 720, 'var(--gray)') + dots(0, 0, 1280, 228) + dots(0, 626, 1280, 94) +
      '\n    <h1 class="ttl">§T3§</h1><p class="sub one">§SUB§</p>'
      '\n    ' + box(0, 228, 1280, 21, 'var(--tan)') + box(0, 249, 1280, 377, 'var(--navy)') + box(347, 228, 313, 378, '#fff') +
      '\n    <table class="tbl"><colgroup><col class="c1"><col class="c2"><col></colgroup>'
      '<thead><tr><th>§A3§</th><th>§B3§</th><th>§C3§</th></tr></thead><tbody>' +
      ''.join('<tr><td>§A3%d§</td><td>§B3%d§</td><td>§C3%d§</td></tr>' % (i, i, i) for i in range(1, ROWS3 + 1)) +
      '</tbody></table>'
      '\n    ' + ARCH % 'top:661px;inset-inline-start:93px' + '<span class="hl" style="top:666px;inset-inline-start:138px;width:472px"></span>'
      '\n    <p class="t foot">§F3§</p>\n  ')

S4 = ('\n    ' + box(0, 0, 1280, 720, 'var(--gray)') + dots(0, 0, 860, 481) + box(860, 0, 420, 261, '#fff') + box(0, 481, 1280, 239, 'var(--navy)') +
      '\n    <h1 class="ttl">§T4§</h1><p class="sub one">§SUB§</p>'
      '\n    <p class="t q">§Q4§</p>'
      '\n    <span class="hl" style="top:245px;inset-inline-start:0;width:526px"></span>' + ARCH % 'top:240px;inset-inline-start:567px' +
      '\n    ' + box(628, 261, 232, 29, 'var(--tan)') +
      '\n    ' + img('flip', 'workshop', 'فريق يناقش خطة على طاولة', 'top:261px;inset-inline-start:860px;width:371px;height:403px') +
      '\n    <div class="card"><p class="n3"><bdi dir="ltr">03</bdi></p><h2>§H43§</h2><p class="p">§P43§</p></div>'
      '\n    ' + T(81, 325, 'no', 'N41') + T(139, 324, 'h', 'H41', 'h2', 'white-space:nowrap') + T(139, 366, 'p', 'P41', 'p', 'width:350px') +
      '\n    ' + T(81, 545, 'no w', 'N42') + T(139, 545, 'h w', 'H42', 'h2', 'white-space:nowrap') + T(139, 586, 'p wl', 'P42', 'p', 'width:350px') + '\n  ')

S5 = ('\n    ' + dots(0, 0, 579, 720) +
      '\n    <h1 class="ttl">§T5§</h1><p class="sub">§SUB§</p>'
      '\n    <p class="t wq">§Q5§</p>'
      '\n    ' + T(81, 576, 'p', 'P5', 'p', 'width:365px') +
      '\n    <div class="cd" style="top:37px;background:var(--navy)"><h2 class="h w">§H51§</h2><p class="p wl">§P51§</p></div>'
      '\n    <div class="cd" style="top:244px;background:var(--gray)"><h2 class="h">§H52§</h2><p class="p">§P52§</p></div>'
      '\n    ' + img('flip', 'team-laptop', 'فريق مبتسم أمام حاسوب', 'top:37px;inset-inline-start:980px;width:300px;height:414px') +
      '\n    ' + box(579, 451, 701, 269, 'var(--tan)') +
      '\n    <p class="t big"><bdi dir="ltr">38+</bdi></p>'
      '\n    ' + T(793, 505, 'h w', 'H53', 'h2', 'font-size:24px;line-height:31px') +
      T(630, 602, 'p w', 'P53', 'p', 'width:600px') + '\n  ')


def co(i, x):
    return '<div class="co%s" id="co%d" style="inset-inline-start:%dpx;top:180px"><b>§V6%d§</b><span>§NT6%d§</span></div>' % (' hi' if i == 4 else '', i, x, i, i)


S6 = ('\n    ' + dots(0, 0, 579, 720) + box(579, 0, 701, 720, 'var(--gray)') +
      '\n    <h1 class="ttl">§T6§</h1><p class="sub">§SUB§</p>'
      '\n    ' + T(81, 265, 'p', 'P61', 'p', 'width:380px') +
      '\n    <p class="t kp">§KP6§</p>'
      '\n    ' + T(81, 567, 'p', 'KL6', 'p', 'font-size:20px;color:#595959;white-space:nowrap') +
      T(81, 616, 'p', 'P62', 'p', 'width:380px') +
      '\n    ' + T(630, 54, 'h', 'CH6', 'h2', 'white-space:nowrap') + T(630, 95, 'p', 'CS6', 'p', 'white-space:nowrap') +
      '\n    <svg class="chart" id="bars" viewBox="0 0 1280 720" aria-hidden="true"></svg>'
      '\n    ' + co(1, 663) + co(2, 808) + co(3, 953) + co(4, 1098) + '\n  ')


def s7it(n, x):
    return (T(x, 575, 'no', 'N7%d' % n) + T(x + 58, 575, 'h w', 'H7%d' % n, 'h2', 'white-space:nowrap') +
            T(x + 58, 615, 'p wl', 'P7%d' % n))


S7 = ('\n    ' + dots(0, 0, 711, 516) +
      '\n    ' + img('flip', 'cafe-meeting', 'فريق يعمل في مقهى', 'top:0;inset-inline-start:711px;width:569px;height:516px') +
      '\n    ' + box(0, 516, 1280, 204, 'var(--navy)') +
      '\n    <h1 class="ttl">§T7§</h1><p class="sub">§SUB§</p>'
      '\n    ' + T(81, 264, 'p', 'P7', 'p', 'white-space:nowrap') +
      '\n    <span class="qb"></span><span class="bar1"></span><span class="bar2"></span>'
      '\n    <p class="t qt">§Q7§</p>'
      '\n    ' + s7it(1, 81) + s7it(2, 476) + s7it(3, 871) + '\n  ')


def s8it(n, y, date, year):
    return ('<div class="dt" style="top:%dpx"><b><bdi dir="ltr">%s</bdi></b><span>%s</span></div>' % (y - 16, date, year) +
            '<div class="st" style="top:%dpx"><h2 class="h">§H8%d§</h2><p class="p">§P8%d§</p></div>' % (y - 15, n, n))


S8 = ('\n    ' + dots(0, 0, 694, 720) + box(694, 0, 29, 720, 'var(--tan)') + box(723, 0, 557, 720, 'var(--navy)') + dots(723, 0, 557, 720, 'dots lt') +
      '\n    <span class="tl"></span><span class="tdot" style="top:36px"></span><span class="tdot" style="top:675px"></span>' +
      ''.join(CHEV % y for y in (179, 349, 520)) +
      '\n    ' + s8it(1, 86, '01/10', 2027) + s8it(2, 249, '05/02', 2028) + s8it(3, 411, '08/16', 2029) + s8it(4, 574, '02/01', 2030) +
      '\n    <h1 class="ttl">§T8§</h1><p class="sub">§SUB§</p>'
      '\n    <div class="t rp"><p class="p wl">§R81§</p><p class="p wl">§R82§</p></div>\n  ')


def s9th(n, x):
    return '<div class="th" style="inset-inline-start:%dpx"><h2>§TH9%d§</h2><p>§TS9%d§</p></div>' % (x, n, n)


S9 = ('\n    ' + box(0, 0, 1280, 720, 'var(--gray)') + dots(0, 0, 1280, 294) +
      '\n    <h1 class="ttl">§T9§</h1><p class="sub one">§SUB§</p>'
      '\n    ' + ARCH % 'top:92px;inset-inline-start:892px' + '<span class="hl" style="top:97px;inset-inline-start:940px;width:340px"></span>'
      '\n    ' + box(0, 294, 1280, 38, 'var(--tan)') + box(0, 332, 1280, 388, 'var(--navy)') + box(41, 209, 1198, 123, 'var(--tan)') + box(41, 332, 1198, 309, '#fff') +
      '\n    ' + s9th(1, 291) + s9th(2, 604) + s9th(3, 924) +
      '\n    ' + T(89, 380, 'rl', 'RL91', 'h2') + T(89, 535, 'rl', 'RL92', 'h2') +
      '\n    ' + ''.join(T(x, y, 'p cell', 'C9%d%d' % (r, c)) for r, y in ((1, 371), (2, 525)) for c, x in ((1, 291), (2, 604), (3, 924))) +
      '\n    <p class="t p foot">§F9§</p>\n  ')


def s10col(n, x, year):
    return ('<p class="t yr" style="inset-inline-start:%dpx">%d</p>' % (x, year) +
            '<h2 class="t rh" style="inset-inline-start:%dpx">§RH%d§</h2>' % (x, n) +
            '<p class="t rv" style="inset-inline-start:%dpx">§RV%d§</p>' % (x, n) +
            '<p class="t p rp" style="inset-inline-start:%dpx">§RP%d§</p>' % (x, n))


S10 = ('\n    ' + box(0, 0, 1280, 455, 'var(--gray)') + dots(0, 0, 1280, 207) +
       '\n    <h1 class="ttl">§T10§</h1><p class="sub one">§SUB§</p>'
       '\n    <span class="tanb"></span><span class="navb"></span>'
       '\n    ' + s10col(1, 83, 2037) + s10col(2, 367, 2038) + s10col(3, 651, 2039) + s10col(4, 935, 2040) +
       '\n    <span class="ln"></span><p class="t p foot">§F10§</p>\n  ')


def s11ou(n, x, y):
    return '<div class="ou" style="top:%dpx;inset-inline-start:%dpx"><i></i><h2 class="h">§O11%d§</h2><p class="p">§OP11%d§</p></div>' % (y, x - 9, n, n)


S11 = ('\n    ' + dots(0, 0, 1280, 371) +
       '\n    <h1 class="ttl">§T11§</h1><p class="sub">§SUB§</p>'
       '\n    ' + ARCH % 'top:189px;inset-inline-start:517px' +
       '\n    <span class="cx"></span><span class="cy"></span>'
       '\n    ' + s11ou(1, 611, 58) + s11ou(2, 986, 57) + s11ou(3, 611, 233) + s11ou(4, 986, 232) +
       '\n    ' + box(0, 371, 1280, 46, 'var(--navy)') +
       '\n    ' + img('', 'meeting-top', 'فريق متنوع في اجتماع حول طاولة', 'top:417px;inset-inline-start:0;width:1280px;height:303px') + '\n  ')

S12 = ('\n    ' + box(0, 0, 1280, 625, 'var(--navy)') + dots(0, 0, 1280, 625, 'dots lt') +
       '\n    ' + LOGO % 'top:66px;inset-inline-start:619px;width:42px;height:46px' +
       '\n    <p class="t gt">§GT§</p>'
       '\n    <h1 class="t end">§END§</h1>'
       '\n    <span class="box"></span><span class="dv"></span>'
       '\n    <div class="ci" style="inset-inline-start:259px">' + MAIL + '<p>§MAIL§</p></div>'
       '<div class="ci" style="inset-inline-start:630px">' + PHONE + '<p>§TEL§</p></div>'
       '\n    <p class="t p foot">§F12§</p>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

# ----- النصوص: جمل نموذجية تُركّب بالترتيب نفسه في اللغتين -----
EN_S = {'A': 'This is a sample text.', 'B': 'Add your desired text here.', 'C': 'Add text here.', 'D': 'Add your text here.', 'c': 'Add text here'}
AR_S = {'A': 'هذا نص توضيحي.', 'B': 'أضف النص المطلوب هنا.', 'C': 'أضف نصًا هنا.', 'D': 'أضف نصك هنا.', 'c': 'أضف نصًا هنا'}


def texts(lang):
    en = lang == 'en'
    d = EN_S if en else AR_S

    def L(s):  # '|' = سطر جديد
        out = []
        for ch in s:
            out.append('<br>' if ch == '|' else d[ch])
        return ' '.join(out).replace(' <br> ', '<br>')
    E = lambda a, b: a if en else b
    s = {
        'SUB': E('Add subheading here', 'أضف عنوانًا فرعيًا هنا'),
        'LOGO': E('YOUR COMPANY<br>LOGO HERE', 'ضع شعار<br>شركتك هنا'),
        'BIG': E('CORPORATE<br>STRATEGY &amp;<br>PLANNING', 'استراتيجية<br>الشركات<br>والتخطيط'),
        'PT': E('PRESENTATION TEMPLATE', 'قالب عرض تقديمي'),
        'PN': E('Add Presenter name', 'أضف اسم مقدّم العرض'),
        'PD': E('Add date or text here', 'أضف التاريخ أو نصًا هنا'),
        'T2': E('EXECUTIVE<br>OVERVIEW', 'نظرة تنفيذية<br>عامة'),
        'Q2': E('A focused view of where<br>the business stands today', 'نظرة مركّزة على موقع<br>الأعمال اليوم'),
        'T3': E('CURRENT BUSINESS LANDSCAPE', 'المشهد الحالي للأعمال'),
        'A3': E('Area', 'المجال'), 'B3': E('Current Focus', 'التركيز الحالي'), 'C3': E('Strategic Need', 'الحاجة الاستراتيجية'),
        'A31': E('Customers', 'العملاء'), 'A32': E('Operations', 'العمليات'), 'A33': E('Technology', 'التقنية'), 'A34': E('Competition', 'المنافسة'),
        'B31': E('Changing expectations', 'توقعات متغيرة'), 'B32': E('Rising complexity', 'تعقيد متزايد'),
        'B33': E('Faster adoption', 'تبنٍّ أسرع'), 'B34': E('More market pressure', 'ضغط أكبر في السوق'),
        'C31': L('CA'), 'C32': L('AB'), 'C33': L('BC'), 'C34': L('AD'),
        'F3': L('AB'),
        'T4': E('STRATEGIC PRIORITIES', 'الأولويات الاستراتيجية'),
        'Q4': E('Turning <b>business challenges</b> into <b>focused strategic action</b>', 'تحويل <b>تحديات الأعمال</b> إلى <b>عمل استراتيجي مركّز</b>'),
        'N41': '<bdi dir="ltr">01</bdi>', 'N42': '<bdi dir="ltr">02</bdi>',
        'H41': E('Strengthen Core Operations', 'تعزيز العمليات الأساسية'), 'P41': L('BAB'),
        'H42': E('Expand Growth Opportunities', 'توسيع فرص النمو'), 'P42': L('BAB'),
        'H43': E('Improve<br>Customer Value', 'تحسين<br>القيمة للعملاء'), 'P43': L('BAC'),
        'T5': E('GROWTH<br>OPPORTUNITY', 'فرص<br>النمو'),
        'Q5': E('Where Growth<br>Can Come From?', 'من أين يمكن<br>أن يأتي النمو؟'),
        'P5': L('ABCAB'),
        'H51': E('Strengthen<br>Core Business', 'تعزيز<br>الأعمال الأساسية'), 'P51': L('ABC'),
        'H52': E('Expand Into<br>New Markets', 'التوسع في<br>أسواق جديدة'), 'P52': L('ABC'),
        'H53': E('Develop<br>New Solutions', 'تطوير<br>حلول جديدة'), 'P53': L('ABCAAB'),
        'T6': E('PERFORMANCE<br>SNAPSHOT', 'لمحة عن<br>الأداء'),
        'P61': L('ABCA'), 'P62': L('ABCA'),
        'KP6': E('+15 pts', '<bdi dir="ltr">+15</bdi> نقطة'),
        'KL6': E('Overall performance improvement', 'تحسّن الأداء الإجمالي'),
        'CH6': E('Strengthen Core Operations', 'تعزيز العمليات الأساسية'), 'CS6': L('BA'),
        'T7': E('CUSTOMER<br>PERSPECTIVE', 'منظور<br>العملاء'),
        'P7': L('BAC'),
        'Q7': E('“Customer value should<br>guide every growth decision”', '«ينبغي أن توجّه قيمة العميل<br>كل قرار للنمو»'),
        'H71': E('Faster Responses', 'استجابات أسرع'), 'H72': E('Simpler Experiences', 'تجارب أبسط'), 'H73': E('Relevant Solutions', 'حلول ملائمة'),
        'T8': E('OPERATING<br>MODEL', 'نموذج<br>التشغيل'),
        'H81': E('Define Strategic Priorities', 'تحديد الأولويات الاستراتيجية'), 'H82': E('Build Execution Plans', 'بناء خطط التنفيذ'),
        'H83': E('Coordinate Team Execution', 'تنسيق تنفيذ الفريق'), 'H84': E('Track Business Results', 'متابعة نتائج الأعمال'),
        'R81': L('ABCAB'), 'R82': L('BACACB'),
        'T9': E('INITIATIVE PORTFOLIO', 'محفظة المبادرات'),
        'TH91': E('FOCUS', 'التركيز'), 'TH92': E('STATUS', 'الحالة'), 'TH93': E('NEXT STEP', 'الخطوة التالية'),
        'RL91': E('Process<br>Renewal', 'تجديد<br>العمليات'), 'RL92': E('Customer<br>Program', 'برنامج<br>العملاء'),
        'F9': L('ABCABC'),
        'T10': E('GROWTH ROADMAP', 'خارطة طريق النمو'),
        'RH1': E('Build The<br>Foundation', 'بناء<br>الأساس'), 'RH2': E('Expand<br>Market Reach', 'توسيع<br>الانتشار في السوق'),
        'RH3': E('Scale Business<br>Performance', 'تنمية<br>أداء الأعمال'), 'RH4': E('Reach Sustainable<br>Growth', 'تحقيق<br>نمو مستدام'),
        'RV1': E('$42M Revenue', '<bdi dir="ltr">$42M</bdi> إيرادات'), 'RV2': E('+18% Revenue Growth', '<bdi dir="ltr">+18%</bdi> نمو الإيرادات'),
        'RV3': E('$68M Revenue', '<bdi dir="ltr">$68M</bdi> إيرادات'), 'RV4': E('+24% Operating Margin', '<bdi dir="ltr">+24%</bdi> هامش التشغيل'),
        'F10': L('ABCAB'),
        'T11': E('STRATEGIC<br>OUTLOOK', 'النظرة<br>الاستراتيجية'),
        'O111': E('Scale What Works', 'توسيع ما ينجح'), 'O112': E('Stay Close to Customers', 'البقاء قريبًا من العملاء'),
        'O113': E('Strengthen Capabilities', 'تعزيز القدرات'), 'O114': E('Maintain Execution', 'الحفاظ على التنفيذ'),
        'GT': E('Get in touch', 'تواصل معنا'),
        'END': E('Turning Strategy into Results', 'تحويل الاستراتيجية إلى نتائج'),
        'MAIL': E('Insert your email here', 'أدخل بريدك الإلكتروني هنا'),
        'TEL': E('+1 (234) 567 8901', '<bdi dir="ltr">+1 (234) 567 8901</bdi>'),
        'F12': L('ABc'),
    }
    for i in (1, 2, 3):
        s['N2%d' % i] = ['14', '35', '21'][i - 1]
        s['H2%d' % i] = E('Strategic<br>Priorities', 'الأولويات<br>الاستراتيجية'); s['P2%d' % i] = L('B|A')
        s['N7%d' % i] = '<bdi dir="ltr">0%d</bdi>' % i; s['P7%d' % i] = L('B|A')
        s['TS9%d' % i] = E('Add text here', 'أضف نصًا هنا')
        for r in (1, 2):
            s['C9%d%d' % (r, i)] = L('CABA')
    for i in range(1, 5):
        s['P8%d' % i] = L('BAB')
        s['RP%d' % i] = L('ABc')
        s['OP11%d' % i] = L('A')
        s['NT6%d' % i] = E('Add text here', 'أضف نصًا هنا')
    for i, v in enumerate(['$92,2K', '$81,6K', '$61,7K', '$97,1K']):
        s['V6%d' % (i + 1)] = v if en else '<bdi dir="ltr">%s</bdi>' % v
    return s


STR = {'ar': texts('ar'), 'en': texts('en')}

JSON_BLOCKS = {'chart-data': {
    'ar': {'labels': ['مؤشر الإيرادات', 'نمو العملاء', 'الكفاءة التشغيلية', 'تسليم المشاريع'], 'values': [90, 82, 62, 100], 'max': 120, 'step': 20, 'highlight': 3},
    'en': {'labels': ['Revenue Index', 'Customer Growth', 'Operational Efficiency', 'Project Delivery'], 'values': [90, 82, 62, 100], 'max': 120, 'step': 20, 'highlight': 3},
}}

EXTRA_SCRIPT = """  // ----- رسم الأعمدة (الشريحة 6) من كتلة chart-data — محور قيم واحد، والتعليقات (.co) تُوضع فوق كل عمود -----
  (function drawBars() {
    var svg = document.getElementById('bars'); if (!svg) return; svg.innerHTML = '';
    var d = JSON.parse(document.getElementById('chart-data').textContent), NS = 'http://www.w3.org/2000/svg';
    var x0 = 663, slot = 145, base = 658, top = 174, max = d.max || 120, step = d.step || 20, k = (base - top) / max;
    function X(x) { return RTL ? 1280 - x : x; }
    function el(tag, at, txt) { var e = document.createElementNS(NS, tag); for (var a in at) e.setAttribute(a, at[a]); if (txt != null) e.textContent = txt; svg.appendChild(e); return e; }
    var n = d.values.length, x1 = x0 + slot * n;
    for (var i = 0; i <= n; i++) el('line', { x1: X(x0 + slot * i), x2: X(x0 + slot * i), y1: top, y2: base, stroke: '#DADADA', 'stroke-width': 1 });
    el('line', { x1: X(x0), x2: X(x1), y1: base, y2: base, stroke: '#DADADA', 'stroke-width': 1 });
    for (var v = 0; v <= max; v += step) el('text', { x: X(x0 - 14), y: base - v * k + 5, 'text-anchor': RTL ? 'start' : 'end', 'font-size': 13.5, fill: '#595959' }, String(v));
    d.values.forEach(function (val, i) {
      var bx = x0 + slot * i + 13, bw = slot - 25, by = base - val * k;
      el('rect', { x: RTL ? X(bx + bw) : bx, y: by, width: bw, height: base - by, fill: i === d.highlight ? '#AA8769' : '#1B3E50' });
      el('text', { x: X(x0 + slot * i + slot / 2), y: base + 25, 'text-anchor': 'middle', 'font-size': 13.5, fill: '#404040' }, d.labels[i]);
      var c = document.getElementById('co' + (i + 1)); if (c) c.style.top = Math.max(150, by - 100) + 'px';
    });
  })();
"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🧭',
    'name': 'استراتيجية الشركات والتخطيط', 'nameEn': 'Corporate Strategy & Planning',
    'description': 'اثنتا عشرة شريحة كحلية: نظرة تنفيذية، المشهد، الأولويات، النمو، الأداء، العملاء، التشغيل، المبادرات، خارطة الطريق',
    'descriptionEn': 'Twelve navy slides: overview, landscape, priorities, growth, performance, customers, operating model, roadmap',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'نظرة تنفيذية عامة (مؤشرات)', 'titleEn': 'Executive Overview (KPIs)', 'needsData': True},
        {'title': 'المشهد الحالي للأعمال (جدول)', 'titleEn': 'Current Business Landscape (table)'},
        {'title': 'الأولويات الاستراتيجية', 'titleEn': 'Strategic Priorities'},
        {'title': 'فرص النمو', 'titleEn': 'Growth Opportunity', 'needsData': True},
        {'title': 'لمحة عن الأداء (رسم أعمدة)', 'titleEn': 'Performance Snapshot (bar chart)', 'needsData': True},
        {'title': 'منظور العملاء', 'titleEn': 'Customer Perspective'},
        {'title': 'نموذج التشغيل (خط زمني)', 'titleEn': 'Operating Model (timeline)'},
        {'title': 'محفظة المبادرات (جدول)', 'titleEn': 'Initiative Portfolio (table)'},
        {'title': 'خارطة طريق النمو', 'titleEn': 'Growth Roadmap', 'needsData': True},
        {'title': 'النظرة الاستراتيجية', 'titleEn': 'Strategic Outlook'},
        {'title': 'التواصل والختام', 'titleEn': 'Get in Touch'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور وغيّر النصوص والأرقام فقط؛ أعمدة رسم الأداء في كتلة chart-data (التسميات والقيم والحد الأعلى والعمود المُبرز) والتعليقات فوقها نصوص في .co.',
}
