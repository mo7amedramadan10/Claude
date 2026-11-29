# -*- coding: utf-8 -*-
# نموذج «تحديث المشروع»: ثلاث عشرة شريحة بهوية زرقاء ومربعات ملوّنة (أزرق، كحلي، مرجاني، أصفر، بنفسجي فاتح).
KEY = 'sl-project-update'
TITLE = {'ar': 'تحديث المشروع', 'en': 'Project Update'}
COMMENT = 'نموذج «تحديث المشروع»: غلاف بصورة ومربعات، جدول أعمال، ملخص تنفيذي، إنجازات، التقدّم مقابل الخطة، الميزانية برسمين، المخاطر بأشكال سداسية، مؤشرات الأداء، الخطوات التالية، آراء أصحاب المصلحة، بنود العمل، أسئلة وأجوبة، وشريحة ختام. الرسوم من كتل chart-data.'
VARS = ('--ink: #111111; --ink-2: #404040; --accent: #1536F3; --blue: #1536F3; --dark: #0A25BC; --coral: #ED7867; '
        '--yellow: #FCEF87; --lav: #EBEEFD; --gray: #DCE1E5; --muted: #A2AEBC; --rule: #CFD1D4; --bg: #FFFFFF;')
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700;900&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Lato', 'Segoe UI', Tahoma, Arial, sans-serif"}

STYLE = """  .frame p, .frame h1, .frame h2, .frame h3, .frame ul { margin: 0; padding: 0; }
  .b { position: absolute; }
  .co { position: absolute; top: 117px; inset-inline-start: 111px; font-size: 15px; line-height: 18px; letter-spacing: 2.6px; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 16px; }
  .co.w { color: #fff; }
  .ttl { position: absolute; top: 149px; inset-inline-start: 110px; font-size: 51px; line-height: 57px; font-weight: 700; color: var(--blue); white-space: nowrap; }
  .ttl.w { color: #fff; }
  .lead { position: absolute; inset-inline-start: 115px; font-size: 24.5px; line-height: 29px; color: var(--ink); }
  .sup { font-size: .58em; vertical-align: .72em; line-height: 0; }
  .hd { font-size: 22.5px; line-height: 26px; font-weight: 700; }
  .tx { font-size: 22.5px; line-height: 26px; }
  .logo { position: absolute; display: flex; align-items: center; gap: 32px; }
  .logo svg { width: 58px; height: 64px; flex: none; }
  .logo span { font-size: 15px; line-height: 19.5px; letter-spacing: 1px; }
  html[lang="ar"] .logo span { font-size: 17px; line-height: 22px; letter-spacing: 0; }
  img.ph { position: absolute; object-fit: cover; display: block; }
  /* 1 الغلاف */
  .s1 .logo { top: 137px; inset-inline-start: 112px; color: #fff; }
  .s1 .big { position: absolute; top: 424px; inset-inline-start: 110px; font-size: 72px; line-height: 72px; font-weight: 700; color: var(--blue); white-space: nowrap; }
  .s1 .sub { position: absolute; top: 520px; inset-inline-start: 112px; font-size: 32px; line-height: 32px; letter-spacing: 2.4px; color: var(--coral); white-space: nowrap; }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; }
  html[dir="rtl"] .s1 img.ph { transform: scaleX(-1); }
  /* 2 جدول الأعمال */
  .s2 .lead { top: 238px; width: 385px; }
  .s2 ol { position: absolute; top: 133px; inset-inline-start: 640px; width: 455px; list-style: none; margin: 0; padding: 0; }
  .s2 li { position: relative; height: 76px; border-bottom: 1px solid var(--rule); display: flex; align-items: center; padding-inline-start: 27px; font-size: 23.5px; }
  .s2 li:last-child { border-bottom: 0; }
  .s2 li b { position: absolute; inset-inline-end: 35px; width: 40px; text-align: center; font-size: 54px; font-weight: 300; color: var(--muted); line-height: 1; }
  /* 3 الملخص التنفيذي */
  .s3 .lead { top: 300px; width: 318px; }
  .s3 .colh { position: absolute; top: 146px; font-size: 23.5px; line-height: 29px; font-weight: 700; }
  .s3 .kc { position: absolute; inset-inline-start: 527px; width: 298px; padding-inline-start: 60px; }
  .s3 .kc b { position: absolute; inset-inline-start: 0; top: -8px; font-size: 46px; line-height: 46px; font-weight: 300; color: var(--coral); }
  .s3 .panel { position: absolute; top: 0; inset-inline-start: 867px; width: 413px; height: 720px; background: var(--blue); color: #fff; }
  .s3 .panel .hd { color: var(--yellow); }
  .s3 .ma { position: absolute; inset-inline-start: 902px; width: 245px; color: #fff; }
  .s3 .rule { position: absolute; inset-inline-start: 905px; width: 312px; height: 1px; background: rgb(255 255 255 / .75); }
  .s3 .st { position: absolute; inset-inline-start: 902px; width: 360px; color: #fff; }
  .s3 .st .n { position: absolute; inset-inline-start: 0; top: 0; font-size: 55px; line-height: 55px; font-weight: 700; }
  .s3 .st .t { margin-inline-start: 126px; padding-top: 1px; width: 145px; }
  .s3 .st .hd { color: var(--yellow); }
  /* 4 الإنجازات الرئيسية */
  .s4 .lead { top: 446px; inset-inline-start: 143px; width: 385px; color: #fff; }
  .s4 .num { position: absolute; inset-inline-start: 604px; font-size: 62px; line-height: 62px; font-weight: 700; white-space: nowrap; }
  .s4 .num .l { font-weight: 300; color: var(--muted); }
  .s4 .num .gt { font-size: 34px; font-weight: 300; color: var(--muted); vertical-align: .55em; margin: 0 16px 0 12px; }
  .s4 .ln { position: absolute; height: 1px; background: var(--rule); }
  .s4 .tx { position: absolute; font-size: 21.5px; line-height: 25.5px; }
  /* 5 التقدّم مقابل الخطة */
  .s5 .it { position: absolute; border-inline-end: 1px solid var(--rule); }
  .s5 .it .tx { line-height: 26px; }
  .s5 .dots { position: absolute; inset-inline-end: 0; width: 35px; height: 7px; background: linear-gradient(to right, var(--c) 7px, transparent 7px) 0 0 / 14px 7px repeat-x; }
  .s5 .tp { top: 283px; height: 108px; } .s5 .tp .dots { bottom: 0; --c: var(--coral); }
  .s5 .bt { top: 483px; height: 103px; padding-top: 14px; } .s5 .bt .dots { top: 0; --c: var(--blue); }
  .s5 .band { position: absolute; top: 397px; inset-inline-start: 0; width: 1280px; height: 76px; background: linear-gradient(to bottom, #D7DCE1 0%, #EEF0F3 22%, #FFFFFF 50%, #EEF0F3 78%, #D7DCE1 100%); }
  .s5 .seg { position: absolute; top: 417px; height: 37px; display: flex; align-items: center; justify-content: flex-end; padding-inline-end: 10px; color: #fff; font-size: 20px; font-weight: 700; }
  .s5 .seg.c { background: linear-gradient(to right, rgb(237 120 103 / 0) 0%, rgb(237 120 103 / .45) 45%, var(--coral) 100%); }
  .s5 .seg.u { background: linear-gradient(to right, rgb(21 54 243 / 0) 0%, rgb(21 54 243 / .45) 45%, var(--blue) 100%); }
  html[dir="rtl"] .s5 .seg.c { background: linear-gradient(to left, rgb(237 120 103 / 0) 0%, rgb(237 120 103 / .45) 45%, var(--coral) 100%); }
  html[dir="rtl"] .s5 .seg.u { background: linear-gradient(to left, rgb(21 54 243 / 0) 0%, rgb(21 54 243 / .45) 45%, var(--blue) 100%); }
  .s5 .flag { position: absolute; top: 347px; inset-inline-start: 341px; width: 34px; height: 44px; color: var(--dark); }
  html[dir="rtl"] .s5 .flag { transform: scaleX(-1); }
  /* 6 الميزانية */
  .s6 .hh { position: absolute; top: 139px; width: 240px; }
  .s6 svg.ch { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; pointer-events: none; }
  .s6 .ctr { position: absolute; top: 386px; inset-inline-start: 194px; width: 180px; text-align: center; font-size: 21px; line-height: 25px; font-weight: 700; }
  .s6 .lg { position: absolute; list-style: none; margin: 0; padding: 0; font-size: 16px; color: #595959; }
  .s6 .lg li { display: flex; align-items: center; gap: 6px; }
  .s6 .lg i { width: 10px; height: 10px; flex: none; }
  .s6 .lg1 { top: 370px; inset-inline-start: 484px; } .s6 .lg1 li { height: 22px; margin-bottom: 18px; }
  .s6 .lg2 { top: 610px; inset-inline-start: 641px; width: 572px; display: flex; justify-content: center; gap: 18px; }
  /* 7 المخاطر والمشكلات */
  .s7 .hx { position: absolute; width: 198px; text-align: center; }
  .s7 .hx svg { position: absolute; top: 0; inset-inline-start: 0; width: 198px; height: 168px; }
  .s7 .hx h3 { position: relative; margin-top: 57px; font-size: 21px; line-height: 25px; font-weight: 700; }
  .s7 .hx .u { position: relative; display: block; width: 60px; height: 3px; margin: 23px auto 0; }
  .s7 .hx p { position: relative; margin: 29px auto 0; width: 165px; font-size: 19.5px; line-height: 22.5px; }
  .s7 .hx.c h3 { color: var(--coral); } .s7 .hx.c .u { background: var(--coral); }
  .s7 .hx.u2 h3 { color: var(--blue); } .s7 .hx.u2 .u { background: var(--blue); }
  .s7 .side { position: absolute; inset-inline-start: 978px; width: 150px; color: #fff; }
  .s7 .side .n { font-size: 55px; line-height: 55px; font-weight: 700; color: var(--coral); margin-bottom: 17px; white-space: nowrap; }
  /* 8 مؤشرات الأداء */
  .s8 .band { position: absolute; top: 239px; inset-inline-start: 0; width: 1280px; height: 98px; background: var(--blue); border-bottom: 23px solid var(--dark); box-sizing: content-box; }
  .s8 .cell { position: absolute; top: 255px; width: 280px; text-align: center; color: #fff; }
  .s8 .cell p { font-size: 20px; line-height: 25px; }
  .s8 .cell b { display: block; margin-top: 10px; font-size: 26px; line-height: 30px; font-weight: 700; }
  .s8 .vd { position: absolute; top: 262px; width: 1px; height: 65px; background: rgb(255 255 255 / .8); }
  .s8 .col { position: absolute; top: 360px; height: 340px; }
  .s8 .col.g { background: linear-gradient(to bottom, #DCE1E5 0%, #F0F2F4 55%, #FFFFFF 100%); }
  .s8 .ch { position: absolute; top: 375px; width: 280px; text-align: center; font-size: 21px; line-height: 26px; font-weight: 700; }
  .s8 table { position: absolute; border-collapse: collapse; font-size: 16px; }
  .s8 td { height: 45px; padding: 0; padding-inline-start: 9px; }
  .s8 .t1 tr + tr td { border-top: 1px solid #fff; }
  .s8 .t2 tr td { border-bottom: 1px solid var(--rule); }
  .s8 .cir { position: absolute; top: 528px; width: 118px; height: 118px; border-radius: 50%; border: 1px solid; text-align: center; padding-top: 26px; }
  .s8 .cir b { display: block; font-size: 25px; line-height: 30px; font-weight: 700; }
  .s8 .cir span { display: block; font-size: 15px; line-height: 19px; color: var(--ink); }
  .s8 .cir.c { border-color: var(--coral); color: var(--coral); } .s8 .cir.u2 { border-color: var(--blue); color: var(--blue); }
  .s8 svg.rings { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; pointer-events: none; }
  .s8 .rv { position: absolute; top: 479px; width: 120px; text-align: center; font-size: 25px; line-height: 30px; font-weight: 700; }
  .s8 .cap { position: absolute; top: 584px; width: 186px; text-align: center; font-size: 16px; line-height: 19px; }
  /* 9 الخطوات التالية */
  .s9 .lead { top: 228px; width: 320px; }
  .s9 .ln { position: absolute; height: 1px; background: var(--rule); }
  .s9 .st { position: absolute; padding-top: 22px; padding-inline-start: 92px; }
  .s9 .st .hd { font-size: 22px; line-height: 27px; }
  .s9 .st .tx { margin-top: 26px; font-size: 22px; line-height: 26px; max-width: 245px; }
  .s9 .st.w { color: #fff; }
  /* 10 آراء أصحاب المصلحة */
  .s10 .card { position: absolute; top: 226px; width: 300px; height: 360px; }
  .s10 .card .bg { position: absolute; top: 18px; inset-inline-start: 0; width: 278px; height: 316px; }
  .s10 .card svg { position: absolute; top: 0; inset-inline-start: 30px; width: 270px; height: 360px; overflow: visible; }
  html[dir="rtl"] .s10 .card svg { transform: scaleX(-1); }
  .s10 .card .q { position: absolute; top: 70px; inset-inline-start: 40px; width: 222px; font-size: 21.5px; line-height: 25.5px; }
  .s10 .card .q p + p { margin-top: 25.5px; }
  .s10 .who { position: absolute; top: 357px; inset-inline-start: 11px; display: flex; gap: 22px; align-items: center; }
  .s10 .who svg { position: static; width: 54px; height: 54px; flex: none; transform: none !important; }
  .s10 .who b { display: block; font-size: 18px; line-height: 22px; font-weight: 700; }
  .s10 .who span { display: block; font-size: 18px; line-height: 22px; }
  /* 11 بنود العمل */
  .s11 .lead { top: 228px; width: 320px; }
  .s11 .vl { position: absolute; width: 1px; background: var(--rule); }
  .s11 .pc { position: absolute; font-size: 44px; line-height: 44px; font-weight: 400; }
  .s11 .bar { position: absolute; width: 242px; padding-top: 52px; padding-inline-start: 17px; padding-inline-end: 20px; }
  .s11 .bar .hd { font-size: 22px; line-height: 27px; }
  .s11 .bar .tx { margin-top: 26px; font-size: 22px; line-height: 25.5px; max-width: 182px; }
  .s11 .bar.w { color: #fff; padding-inline-start: 24px; }
  /* 12 أسئلة وأجوبة */
  .s12 .qa { position: absolute; top: 158px; inset-inline-start: 110px; font-size: 113px; line-height: 118px; font-weight: 900; color: #fff; white-space: nowrap; }
  html[lang="ar"] .s12 .qa { font-size: 78px; top: 175px; font-weight: 800; }
  .s12 .qi { position: absolute; inset-inline-start: 725px; width: 440px; padding-inline-start: 75px; }
  .s12 .qi b { position: absolute; inset-inline-start: 0; top: -16px; font-size: 52px; line-height: 52px; font-weight: 300; color: var(--coral); }
  .s12 .qi .hd { font-size: 22px; line-height: 27px; color: var(--blue); }
  .s12 .qi .tx { margin-top: 26px; font-size: 22px; line-height: 26px; max-width: 245px; }
  .s12 .rl { position: absolute; inset-inline-start: 790px; width: 374px; height: 1px; background: var(--rule); }
  /* 13 الختام */
  .s13 .ttl2 { position: absolute; top: 148px; inset-inline-start: 110px; font-size: 55px; line-height: 62px; font-weight: 700; white-space: nowrap; }
  .s13 .ttl2 span { display: block; color: var(--blue); } .s13 .ttl2 span + span { color: var(--coral); }
  .s13 .lead { top: 288px; width: 318px; }
  .s13 .ct { position: absolute; top: 368px; inset-inline-start: 111px; width: 455px; list-style: none; margin: 0; padding: 0; }
  .s13 .ct li { height: 90px; display: flex; align-items: center; gap: 49px; border-bottom: 1px solid #DCDCDC; font-size: 18.5px; }
  .s13 .ct li:last-child { border-bottom: 0; }
  .s13 .ct svg { width: 36px; height: 36px; color: var(--dark); flex: none; }
  .s13 .logo { top: 73px; inset-inline-start: 945px; color: var(--ink); }
  .s13 .logo svg { color: var(--dark); }
  .s13 .grad { position: absolute; top: 491px; inset-inline-start: 1056px; width: 224px; height: 191px; background: linear-gradient(135deg, #E9796B 0%, #8358AA 55%, #1536F3 100%); }
  html[dir="rtl"] .s13 .grad { background: linear-gradient(225deg, #E9796B 0%, #8358AA 55%, #1536F3 100%); }
  html[dir="rtl"] .s13 img.hs { transform: scaleX(-1); }"""

A = '/templates/freeform/' + KEY + '/assets/'


def blk(x, y, w, h, c):
    return '<i class="b" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;background:var(--%s)"></i>' % (y, x, w, h, c)


def blocks(spec):
    return ''.join(blk(*s) for s in spec)


LOGO = ('<svg viewBox="0 0 60 64" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M10 6C28-1 50 3 56 10C61 28 60 46 52 58C38 64 18 63 6 58C0 42 0 22 10 6Z'
        'M19 17C31 13 43 15 47 19C49 30 48 41 44 49C34 52 24 51 17 49C14 39 14 27 19 17Z"/></svg>')

ICONS = {
    'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" aria-hidden="true"><path d="M3 10l9-7 9 7v11H3z"/><path d="M3 10l9 6.5 9-6.5"/><path d="M3 21l7-6M21 21l-7-6"/><path d="M7 7.5h10v6.2L12 16.5 7 13.7z" fill="currentColor" stroke="none" opacity=".9"/><path d="M9 9.5h6M9 11.5h6" stroke="#fff" stroke-width="1"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7.2 3.5l2.4 3.6-1.6 2a10.5 10.5 0 0 0 4.9 4.9l2-1.6 3.6 2.4-1.2 3a2.6 2.6 0 0 1-2.9 1.4A15 15 0 0 1 3.8 8.6a2.6 2.6 0 0 1 1.4-2.9z"/><path d="M14 4.5a5.5 5.5 0 0 1 5.5 5.5M14 1.8a8.2 8.2 0 0 1 8.2 8.2M14 7.2a2.8 2.8 0 0 1 2.8 2.8" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>',
    'web': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.5 12h19M4 7h16M4 17h16"/></svg>',
    'flag': '<svg viewBox="0 0 34 44" fill="currentColor" aria-hidden="true"><rect x="2" y="1" width="3.5" height="43"/><path d="M5.5 3c6-2.5 10 2.5 15 1.5 3-.6 6-1.8 9-2.5v17c-3 .7-6 1.9-9 2.5-5 1-9-4-15-1.5z"/></svg>',
    'avatar': '<svg viewBox="0 0 54 54" aria-hidden="true"><circle cx="27" cy="27" r="27" fill="#DCE1E5"/><circle cx="27" cy="21" r="9" fill="#EEF1F3"/><path d="M9 46c3-8 10-12 18-12s15 4 18 12a27 27 0 0 1-36 0z" fill="#EEF1F3"/></svg>',
}

S1 = ('\n    ' + blk(0, 0, 640, 360, 'blue')
      + '<img class="ph" src="' + A + 'cover.jpg" alt="§ALT1§" style="top:0;inset-inline-start:640px;width:640px;height:360px">'
      + blocks([(640, 57, 150, 152, 'dark'), (1094, 209, 186, 151, 'coral'), (907, 360, 187, 152, 'yellow'), (1094, 360, 186, 152, 'blue'), (907, 512, 187, 151, 'blue')])
      + '\n    <div class="logo">' + LOGO + '<span>§LOGO1§<br>§LOGO2§</span></div>'
      + '\n    <h1 class="big">§COVER§</h1>\n    <p class="sub">§COVER_SUB§</p>\n  ')

CO = '<p class="co">§CO§</p>'
CO_W = '<p class="co w">§CO§</p>'

S2 = ('\n    ' + CO + '<h1 class="ttl">§AG_T§</h1><p class="lead">§LEAD§</p>\n    '
      + blocks([(0, 359, 226, 122, 'dark'), (226, 362, 112, 119, 'yellow'), (114, 481, 112, 120, 'blue'), (226, 481, 112, 120, 'dark'), (2, 601, 112, 119, 'lav'), (114, 601, 112, 119, 'coral')])
      + '\n    <ol>' + ''.join('<li>§AG_I§<b>%d</b></li>' % n for n in range(1, 7)) + '</ol>\n  ')


def kc(n, top):
    return '<div class="kc" style="top:%dpx"><b>%d</b><p class="hd">§HH§</p><p class="tx">§TX2§</p></div>' % (top, n)


S3 = ('\n    ' + CO + '<h1 class="ttl">§ES_T1§<br>§ES_T2§</h1><p class="lead">§LEAD§</p>\n    '
      + '<img class="ph" src="' + A + 'rings.jpg" alt="§ALT3§" style="top:430px;inset-inline-start:0;width:262px;height:290px">'
      + blk(262, 581, 151, 139, 'lav')
      + '\n    <p class="colh" style="inset-inline-start:528px;color:var(--coral)">§KC1§<br>§KC2§</p>'
      + kc(1, 246) + kc(2, 380) + kc(3, 518)
      + '\n    <div class="panel"></div><p class="colh" style="inset-inline-start:902px;color:var(--yellow)">§MA1§<br>§MA2§</p>'
      + '<div class="ma" style="top:246px"><p class="hd" style="color:var(--yellow)">§HH§</p><p class="tx">§TX2§</p></div>'
      + '<i class="rule" style="top:360px"></i><i class="rule" style="top:489px"></i>'
      + '<div class="st" style="top:378px"><span class="n"><bdi dir="ltr">24<span class="sup">%</span></bdi></span><div class="t"><p class="hd">§HH§</p><p class="tx">§TX3§</p></div></div>'
      + '<div class="st" style="top:516px"><span class="n"><bdi dir="ltr">$5<span class="sup">M</span></bdi></span><div class="t"><p class="hd">§HH§</p><p class="tx">§TX3§</p></div></div>\n  ')

S4 = ('\n    ' + blk(0, 0, 564, 720, 'blue') + CO_W + '<h1 class="ttl w">§KA1§<br>§KA2§</h1><p class="lead">§LEAD§</p>\n    '
      + blocks([(0, 359, 112, 120, 'yellow'), (0, 479, 112, 119, 'dark'), (112, 598, 112, 120, 'coral'), (224, 598, 112, 120, 'lav')])
      + '\n    <p class="num" style="top:176px;color:var(--blue)"><bdi dir="ltr">24<span class="sup">%</span></bdi></p><i class="ln" style="top:204px;inset-inline-start:762px;width:110px"></i>'
      + '<p class="tx" style="top:175px;inset-inline-start:897px;width:238px">§TX2§</p>'
      + '\n    <p class="num" style="top:325px"><bdi dir="ltr"><span class="l">14<span class="sup">%</span></span><span class="gt">&gt;</span><span style="color:var(--coral)">3.5M</span></bdi></p><i class="ln" style="top:356px;inset-inline-start:932px;width:69px"></i>'
      + '<p class="tx" style="top:331px;inset-inline-start:1023px;width:155px">§TX2§</p>'
      + '\n    <p class="num" style="top:478px"><bdi dir="ltr">300<span class="sup">+</span></bdi></p><i class="ln" style="top:511px;inset-inline-start:762px;width:110px"></i>'
      + '<p class="tx" style="top:487px;inset-inline-start:897px;width:238px">§TX2§</p>\n  ')


def tl_item(cls, x, w, tw, txt):
    return ('<div class="it %s" style="inset-inline-start:%dpx;width:%dpx"><p class="hd">§HH§</p><p class="tx" style="width:%dpx">§%s§</p><i class="dots"></i></div>' % (cls, x, w, tw, txt))


S5 = ('\n    ' + CO + '<h1 class="ttl">§PP_T§</h1>\n    '
      + blocks([(944, 0, 112, 120, 'lav'), (1056, 0, 112, 120, 'coral'), (1056, 120, 112, 119, 'blue'), (1168, 120, 112, 119, 'dark'), (1168, 239, 112, 119, 'yellow')])
      + '\n    ' + tl_item('tp', 111, 181, 160, 'TX3') + tl_item('tp', 393, 261, 238, 'TX2') + tl_item('tp', 755, 262, 238, 'TX2')
      + '\n    <div class="flag">' + ICONS['flag'] + '</div>'
      + '\n    <i class="band"></i>'
      + ''.join('<span class="seg %s" style="inset-inline-start:%dpx;width:%dpx">§M%d§</span>' % ('c' if i % 2 == 0 else 'u', x, w, i + 1)
                for i, (x, w) in enumerate([(112, 180), (292, 182), (474, 181), (655, 182), (837, 181), (1018, 182)]))
      + '\n    ' + tl_item('bt', 215, 258, 238, 'TX2') + tl_item('bt', 577, 260, 238, 'TX2') + tl_item('bt', 942, 258, 238, 'TX2') + '\n  ')

S6 = ('\n    ' + CO + '<h1 class="ttl">§BO_T§</h1>\n    '
      + blocks([(0, 430, 88, 97, 'yellow'), (0, 527, 88, 96, 'dark'), (88, 623, 88, 97, 'coral'), (176, 623, 162, 97, 'lav')])
      + '\n    <div class="hh" style="inset-inline-start:622px"><p class="hd">§HH§</p><p class="tx">§TX2§</p></div>'
      + '<div class="hh" style="inset-inline-start:945px"><p class="hd">§HH§</p><p class="tx">§TX2§</p></div>'
      + '\n    <svg class="ch" id="budget-chart" viewBox="0 0 1280 720" aria-hidden="true"></svg>'
      + '<p class="ctr">§BA1§<br>§BA2§</p>'
      + '<ul class="lg lg1"><li><i style="background:#1536F3"></i>§IT1§</li><li><i style="background:#ED7867"></i>§IT2§</li><li><i style="background:#FCEF87"></i>§IT3§</li><li><i style="background:#A2AEBC"></i>§IT4§</li></ul>'
      + '<ul class="lg lg2"><li><i style="background:#1536F3"></i>§PL§</li><li><i style="background:#FCEF87"></i>§AC§</li><li><i style="background:#EBEEFD"></i>§FC§</li></ul>\n  ')


def hexa(cls, x, y):
    return ('<div class="hx %s" style="top:%dpx;inset-inline-start:%dpx"><svg viewBox="0 0 198 168" aria-hidden="true"><polygon points="31,0 167,0 198,84 167,168 31,168 0,84" fill="url(#hexg)"/></svg>'
            '<h3>§HP1§<br>§HP2§</h3><i class="u"></i><p>§TX4§</p></div>' % (cls, y, x))


S7 = ('\n    ' + CO + '<h1 class="ttl">§RI_T§</h1>\n    '
      + hexa('c', 78, 247) + hexa('u2', 291, 311) + hexa('c', 503, 247) + hexa('u2', 720, 311)
      + '\n    ' + blocks([(942, 0, 338, 720, 'blue'), (1192, 430, 88, 97, 'yellow'), (1192, 527, 88, 95, 'dark'), (942, 622, 162, 98, 'lav'), (1104, 622, 88, 98, 'coral')])
      + '\n    <div class="side" style="top:148px"><p class="n"><bdi dir="ltr">24<span class="sup">%</span></bdi></p><p class="hd">§HH§</p><p class="tx">§TX3§</p></div>'
      + '<div class="side" style="top:372px"><p class="n"><bdi dir="ltr">4.5<span class="sup">K</span></bdi></p><p class="hd">§HH§</p><p class="tx">§TX3§</p></div>\n  ')

S8 = ('\n    ' + CO + '<h1 class="ttl">§KPI_T§</h1>\n    <i class="band"></i>'
      + ''.join('<div class="cell" style="inset-inline-start:%dpx"><p>§HH§</p><b><bdi dir="ltr">%s</bdi></b></div>' % (c - 140, v)
                for c, v in [(226, '$ 15,230,000'), (508, '$ 7,640,000'), (784, '48%'), (1074, '$ 103,040.91')])
      + ''.join('<i class="vd" style="inset-inline-start:%dpx"></i>' % x for x in (375, 655, 920))
      + '\n    <i class="col g" style="inset-inline-start:111px;width:263px"></i><i class="col g" style="inset-inline-start:655px;width:264px"></i>'
      + ''.join('<p class="ch" style="inset-inline-start:%dpx">§HH§</p>' % (c - 140) for c in (227, 509, 787, 1075))
      + '\n    <table class="t1" style="top:423px;inset-inline-start:121px;width:239px"><tr><td style="width:149px">§TI§</td><td><bdi dir="ltr">43%</bdi></td></tr><tr><td>§TI§</td><td><bdi dir="ltr">$31,000</bdi></td></tr><tr><td>§TI§</td><td><bdi dir="ltr">129,323</bdi></td></tr></table>'
      + '<table class="t2" style="top:423px;inset-inline-start:398px;width:239px"><tr><td style="width:149px">§TI§</td><td><bdi dir="ltr">43%</bdi></td></tr><tr><td>§TI§</td><td><bdi dir="ltr">$31,000</bdi></td></tr></table>'
      + '<div class="cir c" style="inset-inline-start:386px"><b><bdi dir="ltr">52%</bdi></b><span>§HR1§<br>§HR2§</span></div>'
      + '<div class="cir u2" style="inset-inline-start:523px"><b><bdi dir="ltr">48%</bdi></b><span>§HR1§<br>§HR2§</span></div>'
      + '\n    <svg class="rings" id="kpi-rings" viewBox="0 0 1280 720" aria-hidden="true"></svg>'
      + '<p class="rv" style="inset-inline-start:727px"><bdi dir="ltr">68%</bdi></p><p class="rv" style="inset-inline-start:1012px"><bdi dir="ltr">32%</bdi></p>'
      + '<p class="cap" style="inset-inline-start:694px">§CAP§</p><p class="cap" style="inset-inline-start:979px">§CAP§</p>\n  ')


def step(x, y, w, h, c, pad, cls='', pt=22):
    return ('<div class="st %s" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;background:var(--%s);padding-inline-start:%dpx;padding-top:%dpx"><p class="hd">§HH§</p><p class="tx">§TX2§</p></div>'
            % (cls, y, x, w, h, c, pad, pt))


def ln(x, y, w):
    return '<i class="ln" style="top:%dpx;inset-inline-start:%dpx;width:%dpx"></i>' % (y, x, w)


S9 = ('\n    ' + CO + '<h1 class="ttl">§NS_T§</h1><p class="lead">§LEAD§</p>\n    '
      + ln(640, 57, 151) + ln(489, 209, 152) + ln(338, 360, 152) + ln(186, 511, 153)
      + step(790, 57, 490, 151, 'gray', 82) + step(640, 208, 640, 151, 'coral', 93, 'w') + step(489, 359, 791, 151, 'yellow', 93, pt=24) + step(338, 510, 942, 210, 'blue', 92, 'w', 40) + '\n  ')


def card(x, bg, stroke):
    return ('<div class="card" style="inset-inline-start:%dpx"><i class="bg" style="background:linear-gradient(to bottom, %s 0%%, #FFFFFF 100%%)"></i>'
            '<svg viewBox="0 0 270 360" aria-hidden="true"><polygon points="1.5,1.5 266.5,1.5 266.5,353 212,302 1.5,302" fill="none" stroke="%s" stroke-width="3"/></svg>'
            '<div class="q"><p>§FB1§</p><p>§FB2§</p></div>'
            '<div class="who">%s<div><b>§NAME§</b><span>§ROLE§</span></div></div></div>' % (x, bg, stroke, ICONS['avatar']))


S10 = ('\n    ' + CO + '<h1 class="ttl">§SF_T§</h1>\n    '
       + blocks([(1015, 0, 89, 96, 'lav'), (1104, 0, 88, 96, 'coral'), (1104, 96, 88, 97, 'blue'), (1192, 96, 88, 97, 'dark'), (1192, 193, 88, 96, 'yellow')])
       + '\n    ' + card(111, '#CFD7FE', '#1B3BE0') + card(459, '#FEF7C8', '#FCEF87') + card(806, '#F8C6BF', '#ED7867') + '\n  ')


def bar(x, top, c, cls=''):
    return ('<div class="bar %s" style="top:%dpx;inset-inline-start:%dpx;height:%dpx;background:var(--%s)"><p class="hd">§HH§</p><p class="tx">§TX4§</p></div>' % (cls, top, x, 660 - top, c))


S11 = ('\n    ' + CO + '<h1 class="ttl">§AI_T§</h1><p class="lead">§LEAD§</p>\n    '
       + blocks([(0, 459, 95, 86, 'lav'), (0, 545, 95, 87, 'coral'), (95, 545, 95, 87, 'blue'), (95, 632, 95, 86, 'dark'), (190, 632, 94, 86, 'yellow')])
       + '\n    <i class="vl" style="top:175px;inset-inline-start:489px;height:485px"></i><i class="vl" style="top:102px;inset-inline-start:731px;height:126px"></i><i class="vl" style="top:58px;inset-inline-start:974px;height:80px"></i>'
       + bar(489, 317, 'yellow') + bar(732, 228, 'coral', 'w') + bar(975, 138, 'blue', 'w')
       + '<p class="pc" style="top:241px;inset-inline-start:503px"><bdi dir="ltr">32%</bdi></p><p class="pc" style="top:155px;inset-inline-start:748px"><bdi dir="ltr">32%</bdi></p><p class="pc" style="top:78px;inset-inline-start:994px"><bdi dir="ltr">32%</bdi></p>\n  ')


def qi(n, top):
    return '<div class="qi" style="top:%dpx"><b>%d</b><p class="hd">§HH§</p><p class="tx">§TX2§</p></div>' % (top, n)


S12 = ('\n    ' + blk(0, 0, 638, 720, 'blue') + CO_W + '<p class="qa">§QA§</p>\n    '
       + blocks([(190, 361, 271, 359, 'dark'), (0, 459, 95, 86, 'lav'), (0, 545, 95, 87, 'coral'), (95, 632, 95, 88, 'dark'), (190, 632, 72, 88, 'yellow')])
       + '<img class="ph" src="' + A + 'desk.jpg" alt="§ALT12§" style="top:436px;inset-inline-start:262px;width:376px;height:284px">'
       + '\n    ' + qi(1, 131) + qi(2, 307) + qi(3, 483) + '<i class="rl" style="top:262px"></i><i class="rl" style="top:459px"></i>\n  ')

S13 = ('\n    ' + CO + '<h1 class="ttl2"><span>§TY1§</span><span>§TY2§</span></h1><p class="lead">§TX2§</p>\n    '
       + '<ul class="ct"><li>' + ICONS['mail'] + '<span>§MAIL§</span></li><li>' + ICONS['phone'] + '<span>§PHONE§</span></li><li>' + ICONS['web'] + '<span>§WEB§</span></li></ul>'
       + '\n    ' + blocks([(638, 0, 115, 133, 'blue'), (638, 608, 115, 112, 'coral')])
       + '<img class="ph" src="' + A + 'tower.jpg" alt="§ALT13A§" style="top:156px;inset-inline-start:638px;width:153px;height:431px">'
       + '<img class="ph hs" src="' + A + 'handshake.jpg" alt="§ALT13B§" style="top:156px;inset-inline-start:821px;width:348px;height:431px">'
       + '<i class="grad"></i>'
       + '\n    <div class="logo">' + LOGO + '<span>§LOGO1§<br>§LOGO2§</span></div>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]

GLOBAL_DEFS = ('<defs><linearGradient id="hexg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D9DEE2"/>'
               '<stop offset=".55" stop-color="#EEF0F3"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>')

JSON_BLOCKS = {
    'chart-data': {
        'ar': {'max': 6, 'categories': ['الربع 1', 'الربع 2', 'الربع 3', 'الربع 4'], 'colors': ['#1536F3', '#FCEF87', '#EBEEFD'],
               'series': [[4.3, 2.5, 3.5, 4.5], [2.4, 4.4, 1.8, 2.8], [2.0, 2.0, 3.0, 5.0]]},
        'en': {'max': 6, 'categories': ['Q1', 'Q2', 'Q3', 'Q4'], 'colors': ['#1536F3', '#FCEF87', '#EBEEFD'],
               'series': [[4.3, 2.5, 3.5, 4.5], [2.4, 4.4, 1.8, 2.8], [2.0, 2.0, 3.0, 5.0]]},
    },
    'chart-data-2': {'values': [58, 23, 10, 9], 'colors': ['#1536F3', '#ED7867', '#FCEF87', '#A2AEBC'], 'labelColors': ['#FFFFFF', '#404040', '#404040', '#404040']},
    'chart-data-3': {'rings': [{'cx': 787, 'value': 68, 'color': '#1536F3', 'track': '#C7CED6', 'centered': False},
                               {'cx': 1072, 'value': 32, 'color': '#C7CED6', 'track': '#ED7867', 'centered': True}]},
}

EXTRA_SCRIPT = r"""  // ----- رسوم شريحتي الميزانية ومؤشرات الأداء؛ X() يعكس الإحداثيات للعربية -----
  var NS = 'http://www.w3.org/2000/svg';
  function J(id) { return JSON.parse(document.getElementById(id).textContent); }
  function E(tag, a, p) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function X(x) { return RTL ? 1280 - x : x; }
  (function () { // أعمدة مجمّعة: محور واحد للقيم
    var d = J('chart-data'), s = document.getElementById('budget-chart'), L = 641, R = 1213, B = 570, T = 285, u = (B - T) / d.max;
    for (var v = 0; v <= d.max; v++) {
      E('line', { x1: X(L), x2: X(R), y1: B - v * u, y2: B - v * u, stroke: '#D9D9D9', 'stroke-width': 1 }, s);
      var t = E('text', { x: X(622), y: B - v * u, 'text-anchor': 'middle', 'dominant-baseline': 'central', 'font-size': 15, fill: '#595959' }, s); t.textContent = v;
    }
    var n = d.categories.length, gw = (R - L) / n, bw = 27.5;
    d.categories.forEach(function (c, i) {
      var cx = L + gw * (i + .5), k = d.series.length;
      d.series.forEach(function (ser, j) {
        var x = cx - k * bw / 2 + j * bw, h = ser[i] * u;
        E('rect', { x: RTL ? 1280 - x - bw : x, y: B - h, width: bw, height: h, fill: d.colors[j] }, s);
      });
      var t = E('text', { x: X(cx), y: 593, 'text-anchor': 'middle', 'dominant-baseline': 'central', 'font-size': 15, fill: '#595959' }, s); t.textContent = c;
    });
  })();
  (function () { // حلقة توزيع الميزانية: تبدأ من الأعلى باتجاه عقارب الساعة (عكسها في العربية)
    var d = J('chart-data-2'), s = document.getElementById('budget-chart'), cx = 284, cy = 416, ro = 172, ri = 105, tot = 0, a = 0;
    d.values.forEach(function (v) { tot += v; });
    function P(r, ang) { return [X(cx + r * Math.sin(ang)), cy - r * Math.cos(ang)]; }
    d.values.forEach(function (v, i) {
      var a0 = a, a1 = a + v / tot * 2 * Math.PI, lg = (a1 - a0) > Math.PI ? 1 : 0, sw = RTL ? 0 : 1;
      var p0 = P(ro, a0), p1 = P(ro, a1), q1 = P(ri, a1), q0 = P(ri, a0);
      E('path', { d: 'M' + p0 + 'A' + ro + ',' + ro + ' 0 ' + lg + ' ' + sw + ' ' + p1 + 'L' + q1 + 'A' + ri + ',' + ri + ' 0 ' + lg + ' ' + (1 - sw) + ' ' + q0 + 'Z', fill: d.colors[i] }, s);
      var m = P((ro + ri) / 2, (a0 + a1) / 2), t = E('text', { x: m[0], y: m[1], 'text-anchor': 'middle', 'dominant-baseline': 'central', 'font-size': 17, 'font-weight': 700, fill: d.labelColors[i] }, s);
      t.textContent = v + '%'; a = a1;
    });
  })();
  (function () { // حلقتا مؤشرات الأداء
    var d = J('chart-data-3'), s = document.getElementById('kpi-rings'), cy = 494, r = 56.5, w = 31, C = 2 * Math.PI * r;
    d.rings.forEach(function (g) {
      var cx = X(g.cx);
      E('circle', { cx: cx, cy: cy, r: r, fill: 'none', stroke: g.track, 'stroke-width': w }, s);
      var start = g.centered ? -g.value / 100 * 180 : 0;
      var rot = (RTL ? -1 : 1) * start - 90, len = g.value / 100 * C;
      var c = E('circle', { cx: cx, cy: cy, r: r, fill: 'none', stroke: g.color, 'stroke-width': w, 'stroke-dasharray': len + ' ' + C, transform: 'rotate(' + rot + ' ' + cx + ' ' + cy + ')' }, s);
      if (RTL) c.setAttribute('transform', 'translate(' + (2 * cx) + ' 0) scale(-1 1) rotate(' + (start - 90) + ' ' + cx + ' ' + cy + ')');
    });
  })();"""

LEAD_EN = 'Insert your desired text here. This is a sample text. A brief statement about your topic.'
LEAD_AR = 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.'

STR = {
    'ar': {
        'ALT1': 'زميلان يشرحان خطة على سبورة بيضاء', 'LOGO1': 'شعار شركتك', 'LOGO2': 'هنا', 'COVER': 'تحديث المشروع', 'COVER_SUB': 'قالب عرض تقديمي',
        'CO': 'اسم شركتك هنا', 'AG_T': 'جدول أعمالنا', 'LEAD': LEAD_AR, 'AG_I': 'أدخل النص المطلوب هنا',
        'ES_T1': 'الملخص', 'ES_T2': 'التنفيذي', 'ALT3': 'تموّجات زرقاء مضيئة', 'KC1': 'التحديات', 'KC2': 'الرئيسية', 'MA1': 'أبرز', 'MA2': 'الإنجازات',
        'HH': 'العنوان هنا', 'TX2': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'TX3': 'أدخل النص المطلوب هنا.',
        'KA1': 'الإنجازات', 'KA2': 'الرئيسية', 'PP_T': 'التقدّم مقابل الخطة',
        'M1': 'م1', 'M2': 'م2', 'M3': 'م3', 'M4': 'م4', 'M5': 'م5', 'M6': 'م6',
        'BO_T': 'ملخص الميزانية', 'BA1': 'توزيع', 'BA2': 'الميزانية', 'IT1': 'البند 1', 'IT2': 'البند 2', 'IT3': 'البند 3', 'IT4': 'البند 4',
        'PL': 'المخطط', 'AC': 'الفعلي', 'FC': 'المتوقع',
        'RI_T': 'المخاطر والمشكلات', 'HP1': 'عنوان', 'HP2': 'نائب', 'TX4': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'KPI_T': 'مؤشرات الأداء الرئيسية', 'TI': 'أدخل النص هنا', 'HR1': 'العنوان', 'HR2': 'هنا', 'CAP': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'NS_T': 'الخطوات التالية', 'SF_T': 'آراء أصحاب المصلحة', 'FB1': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'FB2': 'أدخل رأي صاحب المصلحة هنا.',
        'NAME': 'اسم نائب', 'ROLE': 'المنصب/الشركة', 'AI_T': 'بنود العمل', 'QA': 'أسئلة وأجوبة', 'ALT12': 'زميلان يعملان على حاسوبين محمولين حول طاولة',
        'TY1': 'شكرًا لكم', 'TY2': 'تواصل معنا', 'MAIL': 'أدخل بريدك الإلكتروني هنا', 'PHONE': 'أدخل رقم التواصل هنا', 'WEB': 'أدخل موقعك الإلكتروني هنا',
        'ALT13A': 'واجهة مبنى زجاجي', 'ALT13B': 'مصافحة بين رجلي أعمال',
    },
    'en': {
        'ALT1': 'Two colleagues explaining a plan on a whiteboard', 'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE', 'COVER': 'PROJECT UPDATE', 'COVER_SUB': 'PRESENTATION TEMPLATE',
        'CO': 'YOUR COMPANY NAME HERE', 'AG_T': 'Our Agenda', 'LEAD': LEAD_EN, 'AG_I': 'Insert desired text here',
        'ES_T1': 'Executive', 'ES_T2': 'Summary', 'ALT3': 'Glowing blue ripples', 'KC1': 'Key', 'KC2': 'Challenges', 'MA1': 'Major', 'MA2': 'Accomplishments',
        'HH': 'Heading Here', 'TX2': 'Insert desired text here. This is a sample text.', 'TX3': 'Insert desired text here.',
        'KA1': 'Key', 'KA2': 'Accomplishments', 'PP_T': 'Progress against Plan',
        'M1': 'M1', 'M2': 'M2', 'M3': 'M3', 'M4': 'M4', 'M5': 'M5', 'M6': 'M6',
        'BO_T': 'Budget Overview', 'BA1': 'Budget', 'BA2': 'Allocation', 'IT1': 'Item 1', 'IT2': 'Item 2', 'IT3': 'Item 3', 'IT4': 'Item 4',
        'PL': 'Planned', 'AC': 'Actual', 'FC': 'Forecasted',
        'RI_T': 'Risks and Issues', 'HP1': 'Heading', 'HP2': 'Placeholder', 'TX4': 'Insert desired text here. This is a sample text.',
        'KPI_T': 'Key Performance Indicators (KPIs)', 'TI': 'Insert text here', 'HR1': 'Heading', 'HR2': 'Here', 'CAP': 'Insert your desired text here. This is a sample text.',
        'NS_T': 'Next Steps', 'SF_T': 'Stakeholder Feedback', 'FB1': 'Insert your desired text here. This is a sample text.', 'FB2': 'Insert your stakeholder feedback here.',
        'NAME': 'Name Placeholder', 'ROLE': 'Role/Company', 'AI_T': 'Action Items', 'QA': 'Q&amp;A', 'ALT12': 'Two colleagues working on laptops at a table',
        'TY1': 'Thank You', 'TY2': 'Connect With Us', 'MAIL': 'Insert your email here', 'PHONE': 'Insert your contact number here', 'WEB': 'Insert your website here',
        'ALT13A': 'Glass office building facade', 'ALT13B': 'Two businessmen shaking hands',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'projects', 'icon': '📋',
    'name': 'تحديث المشروع', 'nameEn': 'Project Update',
    'description': 'ثلاث عشرة شريحة لتحديث المشروع: الملخص، الإنجازات، التقدّم، الميزانية، المخاطر، المؤشرات والخطوات التالية',
    'descriptionEn': '13 project update slides: summary, accomplishments, progress, budget, risks, KPIs and next steps',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'الإنجازات الرئيسية', 'titleEn': 'Key Accomplishments', 'needsData': True},
        {'title': 'التقدّم مقابل الخطة', 'titleEn': 'Progress against Plan'},
        {'title': 'نظرة عامة على الميزانية (رسمان)', 'titleEn': 'Budget Overview (charts)', 'needsData': True},
        {'title': 'المخاطر والمشكلات', 'titleEn': 'Risks and Issues', 'needsData': True},
        {'title': 'مؤشرات الأداء الرئيسية', 'titleEn': 'Key Performance Indicators', 'needsData': True},
        {'title': 'الخطوات التالية', 'titleEn': 'Next Steps'},
        {'title': 'آراء أصحاب المصلحة', 'titleEn': 'Stakeholder Feedback'},
        {'title': 'بنود العمل', 'titleEn': 'Action Items', 'needsData': True},
        {'title': 'أسئلة وأجوبة', 'titleEn': 'Q&A'},
        {'title': 'شكرًا وتواصل معنا', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والمربعات الملوّنة وغيّر النصوص والأرقام فقط؛ أرقام الرسوم في كتل JSON: chart-data (أعمدة الميزانية الربعية)، chart-data-2 (حلقة توزيع الميزانية)، chart-data-3 (حلقتا مؤشرات الأداء)، وحدّث أرقام النِّسب الظاهرة بجوارها لتطابقها.',
}
