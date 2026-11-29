# -*- coding: utf-8 -*-
# نموذج «تقييم فرصة الاستثمار»: ثلاث عشرة شريحة بهوية كحلي وذهبي (غلاف بمنحنى نمو، نظرة عامة، سياق السوق، ملف الأصول،
# مبررات الاستثمار، الوضع الحالي، توزيع رأس المال، جدول الملكية، خطة خلق القيمة، الإيراد المتوقع، السيناريوهات، المخاطر، التوصية).
KEY = 'sl-investment-opportunity-assessment'
TITLE = {'ar': 'تقييم فرصة الاستثمار', 'en': 'Investment Opportunity Assessment'}
COMMENT = 'نموذج «تقييم فرصة الاستثمار»: عناوين كحلية غامقة مع كلمة «شريحة» خفيفة، عنوان فرعي رمادي مزرق، قيم ذهبية، لوحات كحلية وخلفيات رمادية فاتحة، ورسوم SVG من كتل chart-data.'
VARS = ('--ink: #102A43; --navy: #263A55; --navy-2: #13294A; --line: #4A5E78; --accent: #D4A64F; --gold-d: #74571B; '
        '--sub: #8090A7; --gray: #7A7A7A; --light: #F4F5F7; --bg: #FFFFFF;')

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  /* عناصر مشتركة */
  .ttl { position: absolute; top: 49px; inset-inline-start: 84px; margin: 0; font-size: 53px; font-weight: 700; line-height: 1.2; color: var(--ink); letter-spacing: -1.4px; white-space: nowrap; z-index: 1; }
  .ttl .lt { font-weight: 300; letter-spacing: -1px; }
  .sub { position: absolute; top: 127px; inset-inline-start: 84px; margin: 0; font-size: 23px; font-weight: 700; line-height: 1.2; color: var(--sub); letter-spacing: .2px; }
  html[lang="ar"] .ttl { font-size: 54px; letter-spacing: 0; } html[lang="ar"] .ttl .lt { letter-spacing: 0; }
  html[lang="ar"] .sub { font-size: 24px; letter-spacing: 0; }
  .abs { position: absolute; }
  .v { margin: 0; font-weight: 700; color: var(--accent); line-height: 1.2; letter-spacing: -.5px; white-space: nowrap; }
  .h { margin: 0; font-size: 21px; font-weight: 700; color: var(--ink); line-height: 1.3; letter-spacing: -.2px; }
  .p { margin: 0; font-size: 18.5px; line-height: 26px; color: var(--gray); letter-spacing: -.15px; }
  html[lang="ar"] .h { font-size: 22px; letter-spacing: 0; } html[lang="ar"] .p { font-size: 19px; letter-spacing: 0; } html[lang="ar"] .v { letter-spacing: 0; }
  .band { position: absolute; inset-inline-start: 0; width: 1280px; }
  .ibox { position: absolute; width: 63px; height: 72px; background: var(--navy); color: #fff; display: grid; place-items: center; }
  .ibox svg { width: 44px; height: 44px; }
  .gic { position: absolute; color: var(--accent); }
  .gic svg { width: 100%; height: 100%; }
  .fade-h { background: linear-gradient(to right, var(--line), rgb(74 94 120 / 0)); }
  html[dir="rtl"] .fade-h { background: linear-gradient(to left, var(--line), rgb(74 94 120 / 0)); }
  .arr2 { position: absolute; width: 23px; height: 16px; color: var(--navy); }
  html[dir="rtl"] .arr2 { transform: scaleX(-1); }
  .chart-ax { font-size: 14px; fill: #595959; }
  html[lang="ar"] .chart-ax { font-size: 15px; }

  /* 1: الغلاف */
  .s1 .curve { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .s1 .curve { transform: scaleX(-1); }
  .s1 .logo { position: absolute; top: 56px; inset-inline-start: 90px; width: 44px; height: 46px; color: #7F95B0; }
  .s1 .logotx { position: absolute; top: 60px; inset-inline-start: 200px; width: 178px; margin: 0; text-align: end; font-size: 13px; line-height: 19px; letter-spacing: 2.8px; color: #3D4A5C; }
  html[lang="ar"] .s1 .logotx { letter-spacing: 0; font-size: 15px; line-height: 20px; }
  .s1 .dash { position: absolute; top: 187px; inset-inline-start: 0; width: 46px; height: 3px; background: var(--gold-d); }
  .s1 .ct { position: absolute; top: 141px; inset-inline-start: 80px; margin: 0; font-size: 84px; font-weight: 700; line-height: 85px; letter-spacing: -2.4px; color: var(--ink); }
  html[lang="ar"] .s1 .ct { font-size: 86px; line-height: 88px; letter-spacing: 0; top: 136px; }
  .s1 .cs { position: absolute; top: 415px; inset-inline-start: 82px; margin: 0; font-size: 33px; font-weight: 400; letter-spacing: 3.4px; color: var(--accent); white-space: nowrap; }
  html[lang="ar"] .s1 .cs { letter-spacing: 0; font-size: 36px; top: 412px; }
  .s1 .ck { position: absolute; top: 474px; inset-inline-start: 84px; margin: 0; font-size: 23px; font-weight: 700; color: var(--sub); white-space: nowrap; letter-spacing: -.3px; word-spacing: 2px; }
  .s1 .cv { position: absolute; margin: 0; font-size: 24px; font-weight: 700; line-height: 30px; color: #C5D0DE; letter-spacing: -.3px; }
  .s1 .cv span { display: block; font-size: 17px; font-weight: 400; line-height: 26px; color: #C9D0DA; }
  .s1 .cv1 { top: 535px; inset-inline-start: 338px; } .s1 .cv2 { top: 494px; inset-inline-start: 674px; }
  .s1 .cv3 { top: 252px; inset-inline-end: 314px; text-align: end; }

  /* 2: نظرة عامة على الفرصة */
  .s2 .hl { position: absolute; top: 215px; inset-inline-start: 0; width: 1280px; height: 2px; background: var(--line); }
  .s2 .vl { position: absolute; top: 216px; width: 2px; height: 282px; background: linear-gradient(var(--line), rgb(74 94 120 / .05)); }
  .s2 .col { position: absolute; top: 276px; width: 240px; }
  .s2 .col .v { font-size: 44px; }
  .s2 .col .h { margin-top: 13px; }
  .s2 .col .p { margin-top: 4px; }
  .s2 .band { top: 524px; height: 196px; background: var(--light); }
  .s2 .ibox { top: 509px; }
  .s2 .ft { position: absolute; top: 601px; width: 280px; }
  .s2 .ft .p { margin-top: 6px; }

  /* 3: سياق السوق */
  .s3 .panel { position: absolute; top: 0; inset-inline-start: 601px; width: 679px; height: 720px; background: var(--light); }
  .s3 .big { position: absolute; top: 343px; inset-inline-start: 84px; font-size: 128px; letter-spacing: -4px; }
  .s3 .blk { position: absolute; top: 515px; inset-inline-start: 84px; width: 345px; }
  .s3 .blk .h { font-size: 26px; letter-spacing: -.5px; }
  .s3 .blk .p { margin-top: 10px; }
  .s3 .chart { position: absolute; top: 0; inset-inline-start: 601px; }

  /* 4: ملف الأصول والأعمال */
  .s4 .band { top: 462px; height: 258px; background: var(--light); }
  .s4 .card { position: absolute; top: 216px; width: 375px; height: 308px; background: var(--navy); }
  .s4 .card .gic { top: 46px; inset-inline-start: 28px; width: 54px; height: 54px; }
  .s4 .card .h { position: absolute; top: 137px; inset-inline-start: 31px; color: #fff; font-size: 22px; }
  .s4 .card .p { position: absolute; top: 178px; inset-inline-start: 31px; width: 305px; color: #D7DCE4; }
  .s4 .num { position: absolute; top: 553px; font-size: 42px; font-weight: 700; color: var(--accent); line-height: 1.2; margin: 0; }
  .s4 .ln { position: absolute; top: 577px; height: 2px; }
  .s4 .ln:not(.fade-h), .s9 .ln:not(.fade-h) { background: var(--navy); }
  .s4 .arr2 { top: 570px; }
  .s4 .st { position: absolute; top: 632px; width: 280px; }
  .s4 .st .p { margin-top: 6px; }

  /* 5: مبررات الاستثمار الاستراتيجية */
  .s5 .vl { position: absolute; top: 0; inset-inline-start: 639px; width: 2px; height: 720px; background: var(--line); }
  .s5 .ttl { line-height: 63px; top: 54px; white-space: normal; width: 520px; }
  .s5 .sub { top: 266px; }
  .s5 .gic { top: 442px; inset-inline-start: 82px; width: 56px; height: 66px; }
  .s5 .blk { position: absolute; top: 538px; inset-inline-start: 84px; width: 420px; }
  .s5 .blk .h { font-size: 25px; letter-spacing: -.4px; }
  .s5 .blk .p { margin-top: 10px; }
  .s5 .row { position: absolute; inset-inline-start: 686px; width: 552px; }
  .s5 .row .n { margin: 0; font-size: 40px; font-weight: 700; color: var(--accent); line-height: 1.2; }
  .s5 .row .h { font-size: 30px; margin-top: 16px; letter-spacing: -.4px; }
  .s5 .row .p { margin-top: 8px; }
  .s5 .r1 { top: 30px; } .s5 .r2 { top: 271px; } .s5 .r3 { top: 511px; }
  .s5 .sep { position: absolute; inset-inline-start: 640px; width: 520px; height: 2px; }

  /* 6: الوضع الاستثماري الحالي */
  .s6 .c6 { position: absolute; top: 216px; width: 376px; height: 281px; border-top: 2px solid #2A3B4D; }
  .s6 .c6::before, .s6 .c6::after { content: ''; position: absolute; top: -2px; width: 2px; height: 283px; background: linear-gradient(#2A3B4D, rgb(42 59 77 / 0)); }
  .s6 .c6::before { inset-inline-start: 0; } .s6 .c6::after { inset-inline-end: 0; }
  .s6 .c6 .in { position: absolute; top: 58px; inset-inline-start: 40px; width: 268px; }
  .s6 .c6 .v { font-size: 58px; letter-spacing: -1.5px; }
  .s6 .c6 .h { margin-top: 12px; }
  .s6 .c6 .p { margin-top: 10px; color: #A3A3A3; }
  .s6 .band { top: 497px; height: 223px; background: var(--navy); }
  .s6 .gbox { position: absolute; top: 535px; width: 76px; height: 89px; background: var(--accent); color: #fff; display: grid; place-items: center; }
  .s6 .gbox svg { width: 48px; height: 48px; }
  .s6 .bt { position: absolute; top: 540px; width: 260px; }
  .s6 .bt .h { color: #fff; }
  .s6 .bt .p { color: #DDE2E9; margin-top: 2px; }
  .s6 .bt .v { font-size: 44px; margin-top: 12px; letter-spacing: -1px; }

  /* 7: رأس المال المقترح */
  .s7 .panel { position: absolute; top: 0; inset-inline-start: 0; width: 660px; height: 720px; background: var(--light); }
  .s7 .chart { position: absolute; top: 0; inset-inline-start: 0; }
  .s7 .ctr { position: absolute; top: 272px; inset-inline-start: 176px; width: 284px; text-align: center; }
  .s7 .ctr .v { font-size: 62px; letter-spacing: -1.5px; }
  .s7 .ctr .h { margin-top: 6px; }
  .s7 .cap { position: absolute; top: 614px; inset-inline-start: 58px; width: 520px; text-align: center; }
  .s7 .ttl { inset-inline-start: 708px; line-height: 63px; top: 54px; white-space: normal; width: 540px; }
  .s7 .sub { inset-inline-start: 708px; top: 194px; }
  .s7 .it { position: absolute; inset-inline-start: 712px; width: 520px; }
  .s7 .it .gic { top: 0; inset-inline-start: 0; width: 46px; height: 46px; }
  .s7 .it .h { margin-inline-start: 68px; }
  .s7 .it .p { margin-inline-start: 68px; margin-top: 8px; }
  .s7 .i1 { top: 306px; } .s7 .i2 { top: 403px; } .s7 .i3 { top: 500px; } .s7 .i4 { top: 597px; }

  /* 8: أثر الاستثمار على جدول الملكية */
  .s8 .hl { position: absolute; inset-inline-start: 0; width: 1280px; height: 2px; background: var(--line); }
  .s8 .vl { position: absolute; top: 216px; inset-inline-start: 639px; width: 2px; height: 504px; background: var(--line); z-index: 1; }
  .s8 .cell { position: absolute; }
  .s8 .colh { position: absolute; top: 232px; margin: 0; font-size: 29px; font-weight: 700; color: var(--ink); line-height: 1.2; letter-spacing: -.4px; }
  .s8 .colh.g { color: var(--accent); }
  .s8 .pct { position: absolute; margin: 0; font-weight: 700; line-height: 1.2; letter-spacing: -1.5px; }
  .s8 .tb { position: absolute; width: 300px; }
  .s8 .tb .h { font-size: 22px; }
  .s8 .tb .p { margin-top: 6px; }

  /* 9: خطة خلق القيمة */
  .s9 .band { top: 497px; height: 223px; background: var(--navy); }
  .s9 .box { position: absolute; top: 233px; inset-inline-start: 52px; width: 1176px; height: 382px; background: #fff; border: 1.5px solid #D9BC7E; }
  .s9 .sq { position: absolute; top: 265px; width: 64px; height: 73px; background: var(--navy); color: var(--accent); display: grid; place-items: center; font-size: 40px; font-weight: 700; }
  .s9 .ln { position: absolute; top: 304px; height: 2px; }
  .s9 .arr2 { top: 297px; }
  .s9 .gic { top: 382px; width: 56px; height: 58px; }
  .s9 .st { position: absolute; top: 458px; width: 200px; }
  .s9 .st .p { margin-top: 8px; }
  .s9 .st .h { white-space: nowrap; }
  .s9 .cap { position: absolute; top: 650px; inset-inline-start: 90px; width: 1100px; margin: 0; font-size: 19px; color: #DDE2E9; line-height: 28px; letter-spacing: -.15px; }
  html[lang="ar"] .s9 .cap { font-size: 20px; letter-spacing: 0; }

  /* 10: نظرة عامة بالإيراد المتوقع */
  .s10 { background: #F2F2F2; }
  .s10 .band { top: 611px; height: 109px; background: var(--navy); }
  .s10 .card { position: absolute; top: 217px; height: 463px; background: #fff; }
  .s10 .card .h { position: absolute; top: 238px; font-size: 22px; }
  .s10 .sep { position: absolute; top: 288px; height: 2px; background: linear-gradient(to right, rgb(32 56 94 / 0), rgb(32 56 94 / .9) 55%, rgb(32 56 94 / 0)); }
  .s10 .chart { position: absolute; top: 217px; inset-inline-start: 52px; }
  .s10 .km { position: absolute; inset-inline-start: 936px; width: 255px; }
  .s10 .km .v { font-size: 38px; letter-spacing: -.8px; }
  .s10 .km .h { margin-top: 8px; }
  .s10 .km .p { margin-top: 10px; color: #A3A3A3; }

  /* 11: السيناريوهات والحساسية */
  .s11 table { position: absolute; top: 216px; inset-inline-start: 66px; width: 1148px; border-collapse: collapse; table-layout: fixed; }
  .s11 th { height: 72px; background: var(--navy-2); color: var(--accent); font-size: 24px; font-weight: 700; text-align: start; padding: 0 0 0 21px; letter-spacing: -.3px; }
  .s11 td { height: 55.5px; padding: 0 0 0 21px; font-size: 18px; color: #595959; text-align: start; }
  html[dir="rtl"] .s11 th, html[dir="rtl"] .s11 td { padding: 0 21px 0 0; }
  .s11 td:first-child { font-weight: 700; color: var(--ink); font-size: 19px; }
  .s11 tr:nth-child(even) td { background: #E8E9ED; }
  .s11 .cap { position: absolute; top: 655px; inset-inline-start: 84px; width: 1120px; }

  /* 12: مقارنة المخاطر والبدائل */
  .s12 .panel { position: absolute; top: 0; inset-inline-start: 629px; width: 651px; height: 720px; background: var(--light); }
  .s12 .ttl { line-height: 63px; top: 54px; white-space: normal; width: 540px; }
  .s12 .sub { top: 258px; }
  .s12 .rk { position: absolute; inset-inline-start: 76px; width: 420px; }
  .s12 .rk .gic { top: 0; inset-inline-start: 0; width: 52px; height: 52px; }
  .s12 .rk .h { margin-inline-start: 74px; font-size: 23px; }
  .s12 .rk .p { margin-inline-start: 74px; margin-top: 8px; width: 335px; }
  .s12 .k1 { top: 376px; } .s12 .k2 { top: 532px; }
  .s12 .gl { position: absolute; inset-inline-start: 732px; width: 473px; height: 0; border-top: 1px dashed #D3D8DE; }
  .s12 .ya { position: absolute; top: 80px; inset-inline-start: 730px; width: 2px; height: 566px; background: linear-gradient(rgb(38 58 85 / .05), var(--navy)); }
  .s12 .xa { position: absolute; top: 644px; inset-inline-start: 730px; width: 465px; height: 2px; background: linear-gradient(to right, var(--navy), rgb(38 58 85 / 0)); }
  html[dir="rtl"] .s12 .xa { background: linear-gradient(to left, var(--navy), rgb(38 58 85 / 0)); }
  .s12 .yl { position: absolute; inset-inline-start: 650px; width: 68px; margin: 0; text-align: end; font-size: 17px; color: #595959; line-height: 20px; }
  .s12 .xl { position: absolute; top: 661px; width: 120px; margin: 0; text-align: center; font-size: 17px; color: #595959; }
  .s12 .bub { position: absolute; border-radius: 50%; background: var(--accent); color: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }
  .s12 .bub b { font-size: 50px; line-height: 1; letter-spacing: -1px; }
  .s12 .bub span { font-size: 19px; line-height: 1.2; margin-top: 6px; }

  /* 13: التوصية الاستثمارية */
  .s13 .why { position: absolute; top: 208px; inset-inline-start: 84px; margin: 0; font-size: 35px; font-weight: 700; color: var(--ink); line-height: 1.2; letter-spacing: -.5px; }
  .s13 .wp { position: absolute; top: 270px; inset-inline-start: 84px; width: 262px; }
  .s13 ul { position: absolute; top: 225px; margin: 0; padding: 0; list-style: none; width: 330px; }
  .s13 li { position: relative; padding-inline-start: 30px; font-size: 18.5px; line-height: 25px; color: var(--gray); margin-bottom: 8.5px; letter-spacing: -.15px; }
  html[lang="ar"] .s13 li { font-size: 18.5px; letter-spacing: 0; }
  .s13 li svg { position: absolute; top: 6px; inset-inline-start: 0; width: 13px; height: 13px; color: var(--accent); }
  .s13 .band { top: 449px; height: 271px; background: var(--light); }
  .s13 .ibox { top: 442px; }
  .s13 .rc { position: absolute; top: 543px; width: 300px; }
  .s13 .rc .h { font-size: 23px; }
  html[lang="ar"] .s13 .rc .h { font-size: 21px; }
  .s13 .rc .p { margin-top: 6px; }
  .s13 .rc .v { font-size: 47px; margin-top: 14px; letter-spacing: -1px; }"""

# ---------- الأيقونات (خطوط بسيطة بلون currentColor) ----------
_S = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
ICONS = {
    'trend': _S + '<path d="M5.2 16.8 9 11.6M11.2 11.4l2.2 2.6M15.3 13.4 18.6 7.6"/><circle cx="4.3" cy="18" r="1.7"/><circle cx="9.8" cy="10.3" r="1.7"/><circle cx="14.4" cy="15.3" r="1.7"/><circle cx="19.6" cy="6" r="1.7"/></svg>',
    'db': _S + '<ellipse cx="10" cy="5.5" rx="6.5" ry="2.5"/><path d="M3.5 5.5v11c0 1.4 2.9 2.5 6.5 2.5h.3M16.5 5.5v6M3.5 11c0 1.4 2.9 2.5 6.5 2.5 1.2 0 2.3-.1 3.2-.4"/><circle cx="17.5" cy="17.5" r="3.5"/><path d="m16 17.6 1.1 1.1 2-2.2"/></svg>',
    'users': _S + '<circle cx="9" cy="8.5" r="3"/><path d="M3.5 18.5c.5-3 2.7-4.8 5.5-4.8s5 1.8 5.5 4.8z"/><path d="M13.2 5.9a3 3 0 1 1 1.8 5.6M16.3 13.8c2.3.4 3.8 2.1 4.2 4.7h-3.2"/></svg>',
    'pie': _S + '<path d="M10.5 6.5a7.5 7.5 0 1 0 7.5 7.5h-7.5z"/><path d="M13.5 3.5V11H21a7.5 7.5 0 0 0-7.5-7.5z"/><path d="M4.4 15.3 9.2 10.5M5.4 18.2l5.1-5.1M8 19.9l2.5-2.5"/></svg>',
    'target': _S + '<circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="2"/><path d="M12 2v3.5M12 18.5V22M2 12h3.5M18.5 12H22"/></svg>',
    'sprout': _S + '<circle cx="12" cy="7.5" r="5"/><path d="M9.8 8.2h4.4"/><path d="M12 15.5c-1.8-1.8-5-2.4-8-1.8.4 3.2 2.8 5.8 5.4 5.8 1.6 0 2.6-1.2 2.6-4z"/><path d="M12 15.5c1.8-1.8 5-2.4 8-1.8-.4 3.2-2.8 5.8-5.4 5.8-1.6 0-2.6-1.2-2.6-4z"/></svg>',
    'bars': _S + '<rect x="3.5" y="5" width="3.6" height="14" rx="1.8"/><rect x="10.2" y="9.5" width="3.6" height="9.5" rx="1.8"/><rect x="16.9" y="7.5" width="3.6" height="11.5" rx="1.8"/></svg>',
    'steps': _S + '<path d="M3 20h5v-5h5v-5h5v10H3z"/><path d="M18 10V3.5l3 1.4-3 1.4"/></svg>',
    'globe': _S + '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.4 3.6 5.2 3.6 8.5s-1.2 6.1-3.6 8.5c-2.4-2.4-3.6-5.2-3.6-8.5s1.2-6.1 3.6-8.5z"/><path d="M5.5 6.8c4 1.6 9 1.6 13 0M5.5 17.2c4-1.6 9-1.6 13 0"/></svg>',
    'laptop': _S + '<rect x="4" y="4.5" width="16" height="11" rx="1"/><path d="M2 18.5h20M2 18.5c0 .8.6 1 1.2 1h17.6c.6 0 1.2-.2 1.2-1"/><circle cx="8.6" cy="10" r="2.3"/><path d="M8.6 7.7V10h2.3M13 8.3h4M13 10.3h4M13 12.3h2.5"/></svg>',
    'head': _S + '<path d="M7.5 21v-3.6C5.3 16 4 13.6 4 11a8 8 0 0 1 15.4-3l1.4 3.6-1.8.6v3.1c0 1.2-1 2.1-2.2 2.1H15V21"/><circle cx="11.8" cy="10.3" r="2.8"/><path d="m10.6 11.3 1.1-1 1 .5 1.2-1.4"/></svg>',
    'gauge': _S + '<path d="M3.3 17.5a9 9 0 1 1 17.4 0"/><path d="M11 13.5 6.5 6.8M9.9 14.4a2 2 0 1 0 2.4-2.6"/></svg>',
    'mobile': _S + '<rect x="4" y="2.5" width="11" height="19" rx="1.8"/><path d="M8.3 18.5h2.4"/><rect x="10" y="9" width="11" height="7.5" rx=".8" fill="#fff"/><path d="m10.4 9.6 5.1 3.6 5.1-3.6"/></svg>',
    'dollar': _S + '<circle cx="12" cy="12" r="5.3"/><path d="M13.6 10.2c-.3-.6-.9-.9-1.6-.9-.9 0-1.6.5-1.6 1.2 0 1.6 3.3.9 3.3 2.6 0 .7-.7 1.3-1.7 1.3-.8 0-1.4-.4-1.7-1M12 8.2v1.1M12 14.4v1.3"/><path d="M8 3.6c3-1.6 6.8-1.2 9.4 1.2l1.5 1.4M19 2.8v3.4h-3.4M16 20.4c-3 1.6-6.8 1.2-9.4-1.2l-1.5-1.4M5 21.2v-3.4h3.4"/></svg>',
    'seesaw': _S + '<path d="M2 11.5 22 8"/><circle cx="5" cy="8.4" r="2.2"/><circle cx="19.2" cy="5.3" r="2.2"/><path d="M12 10.2 7.8 19.5h8.4z"/><path d="M6.5 19.5h11"/></svg>',
    'knight': _S + '<path d="M6.5 20.5h12M8 20.5c0-3.4 2.4-5.1 3.8-7.6-1.6.5-3.6.4-4.9 1.4l-1.6-1.5c1.1-3.1 2.8-6 6-7.6l-.3-2 2.4 1.7c3.1.8 4.6 4 4.1 8.6-.3 2.9-.9 4.8-.9 7"/><circle cx="12.5" cy="7.6" r=".6" fill="currentColor"/></svg>',
    'flag': _S + '<path d="M6 21V5.5"/><circle cx="6" cy="4" r="1.5"/><path d="M8.5 8h11.5l-2.5 3.3L20 14.6H8.5z"/><path d="M6 11.5c0 1.3 1.3 2 2.5 1.4"/></svg>',
    'dart': _S + '<path d="M19.4 9.4A8 8 0 1 1 14.6 4.6"/><path d="M16.4 11.2a4.6 4.6 0 1 1-3.6-3.6"/><circle cx="12" cy="12" r="1.4"/><path d="m12.6 11.4 7-7M16.8 4.3l2.8-.6-.6 2.8"/></svg>',
}
STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 1.5c.6 5.6 4.9 9.9 10.5 10.5-5.6.6-9.9 4.9-10.5 10.5-.6-5.6-4.9-9.9-10.5-10.5C7.1 11.4 11.4 7.1 12 1.5z"/></svg>'
ARR2 = '<svg class="arr2" style="inset-inline-start:%dpx" viewBox="0 0 20 14" aria-hidden="true"><path fill="currentColor" d="M0 0l9 7-9 7zM9 0l9 7-9 7z"/></svg>'
LOGO = ('<svg class="logo" viewBox="0 0 44 46" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="6" stroke-linejoin="round" '
        'd="M9 6.5c8-2.4 17-3 27-1.4 1.8 9.2 1.8 22.7-.5 31.8-8.8 2.4-17.8 3.3-26.6 2.7C6.3 30.5 5.6 16.4 9 6.5z" transform="rotate(-4 22 23)"/></svg>')


def gic(name, cls='', style=''):
    return '<div class="gic%s"%s>%s</div>' % ((' ' + cls) if cls else '', (' style="%s"' % style) if style else '', ICONS[name])


TT = lambda n: '<h1 class="ttl">§T%d§</h1>' % n
SUB = '<p class="sub">§SUB§</p>'

# ---------- 1: الغلاف — منحنى نمو زخرفي (صورة SVG ثابتة) والقيم نصوص HTML ----------
GOLD = [(0, 610), (130, 632), (203, 610), (313, 665), (383, 610), (652, 583), (785, 600), (922, 332), (987, 354), (1178, 90), (1280, 57)]
DASH = [(0, 572), (147, 660), (278, 592), (427, 680), (528, 660), (720, 563), (866, 652), (967, 634), (1088, 482), (1210, 518), (1280, 503)]
_pts = lambda pts: ' '.join('%d,%d' % p for p in pts)
S1 = ('<svg class="curve" viewBox="0 0 1280 720" aria-hidden="true">'
      '<polygon points="%s 1280,720 0,720" fill="#FDF7EB"/>' % _pts(GOLD)
      + ''.join('<line x1="%d" y1="%d" x2="%d" y2="720" stroke="#ECECEC" stroke-width="1.5"/>' % (x, y, x) for x, y in ((314, 538), (652, 497), (994, 245)))
      + '<polyline points="%s" fill="none" stroke="#BDBDBD" stroke-width="1.8" stroke-dasharray="7 5"/>' % _pts(DASH)
      + '<polyline points="%s" fill="none" stroke="#DDA73E" stroke-width="7" stroke-linejoin="round"/>' % _pts(GOLD)
      + '</svg>'
      + LOGO + '<p class="logotx">§LOGO§</p><div class="dash"></div>'
      + '<h1 class="ct">§C1§</h1><p class="cs">§C2§</p><p class="ck">§C3§</p>'
      + '<p class="cv cv1">$3,289<span>2036</span></p><p class="cv cv2">$53,061<span>2038</span></p><p class="cv cv3">$182,276<span>2041</span></p>')

# ---------- 2 ----------
COLS2 = [84, 398, 720, 1028]
S2 = (TT(2) + SUB + '<div class="hl"></div>'
      + ''.join('<div class="vl" style="inset-inline-start:%dpx"></div>' % x for x in (351, 666, 973))
      + ''.join('<div class="col" style="inset-inline-start:%dpx"><p class="v">§V2_%d§</p><h2 class="h">§H2_%d§</h2><p class="p">§SMP§</p></div>' % (x, i + 1, i + 1) for i, x in enumerate(COLS2))
      + '<div class="band"></div>'
      + ''.join('<div class="ibox" style="inset-inline-start:%dpx">%s</div><div class="ft" style="inset-inline-start:%dpx"><h2 class="h">§F2_%d§</h2><p class="p">§ADD§</p></div>'
                % (x, ICONS[ic], x + 1, i + 1) for i, (x, ic) in enumerate(((83, 'trend'), (401, 'db'), (720, 'users')))))

# ---------- 3: رسم أعمدة من chart-data ----------
S3 = (TT(3) + SUB + '<div class="panel"></div>'
      '<p class="v big">§BIG3§</p><div class="blk"><h2 class="h">§H3§</h2><p class="p">§P3§</p></div>'
      '<svg class="chart" id="c3" width="679" height="720" viewBox="0 0 679 720" role="img" aria-label="§T3A§"></svg>')

# ---------- 4 ----------
CARDS4 = [(52, 'db'), (453, 'pie'), (853, 'target')]
S4 = (TT(4) + SUB + '<div class="band"></div>'
      + ''.join('<div class="card" style="inset-inline-start:%dpx">%s<h2 class="h">§K4_%d§</h2><p class="p">§SMP2§</p></div>' % (x, gic(ic), i + 1) for i, (x, ic) in enumerate(CARDS4))
      + ''.join('<p class="num" style="inset-inline-start:%dpx">%d</p>' % (x, i + 1) for i, x in enumerate((100, 403, 706, 1010)))
      + ''.join('<div class="ln" style="inset-inline-start:%dpx;width:%dpx"></div>' % (a, b - a) for a, b in ((141, 389), (444, 693), (748, 997)))
      + '<div class="ln fade-h" style="inset-inline-start:1056px;width:142px"></div>'
      + ''.join(ARR2 % x for x in (253, 557, 861))
      + ''.join('<div class="st" style="inset-inline-start:%dpx"><h2 class="h">§S4_%d§</h2><p class="p">§ADD§</p></div>' % (x, i + 1) for i, x in enumerate((83, 386, 689, 993))))

# ---------- 5 ----------
S5 = (TT(5) + SUB + '<div class="vl"></div>' + gic('sprout')
      + '<div class="blk"><h2 class="h">§H5§</h2><p class="p">§P5§</p></div>'
      + ''.join('<div class="row r%d"><p class="n">%d</p><h2 class="h">§R5_%d§</h2><p class="p">§P5R§</p></div>' % (i, i, i) for i in (1, 2, 3))
      + ''.join('<div class="sep fade-h" style="top:%dpx"></div>' % y for y in (239, 479)))

# ---------- 6 ----------
S6 = (TT(6) + '<p class="sub">§SUB6§</p>'
      + ''.join('<div class="c6" style="inset-inline-start:%dpx"><div class="in"><p class="v">§V6_%d§</p><h2 class="h">§H6_%d§</h2><p class="p">§P6§</p></div></div>' % (x, i + 1, i + 1) for i, x in enumerate((52, 452, 852)))
      + '<div class="band"></div>'
      + ''.join('<div class="gbox" style="inset-inline-start:%dpx">%s</div><div class="bt" style="inset-inline-start:%dpx"><h2 class="h">§B6_%d§</h2><p class="p">§SMS§</p><p class="v">§BV6_%d§</p></div>'
                % (x, ICONS[ic], x + 98, i + 1, i + 1) for i, (x, ic) in enumerate(((52, 'bars'), (453, 'steps'), (853, 'globe')))))

# ---------- 7: حلقة من chart-data-2 ----------
S7 = ('<div class="panel"></div><svg class="chart" id="c7" width="660" height="720" viewBox="0 0 660 720" role="img" aria-label="§T7A§"></svg>'
      '<div class="ctr"><p class="v">§V7§</p><h2 class="h">§H7§</h2></div><p class="p cap">§CAP7§</p>'
      + TT(7) + SUB
      + ''.join('<div class="it i%d">%s<h2 class="h">§I7_%d§</h2><p class="p">§SMA§</p></div>' % (i + 1, gic(ic), i + 1) for i, ic in enumerate(('pie', 'laptop', 'head', 'gauge'))))

# ---------- 8 ----------
S8 = (TT(8) + SUB
      + '<div class="cell" style="top:291px;inset-inline-start:0;width:640px;height:236px;background:#F4F5F7"></div>'
      + '<div class="cell" style="top:527px;inset-inline-start:0;width:640px;height:193px;background:#EBECEE"></div>'
      + '<div class="cell" style="top:291px;inset-inline-start:640px;width:640px;height:170px;background:#FAF6ED"></div>'
      + '<div class="cell" style="top:461px;inset-inline-start:640px;width:640px;height:137px;background:#F7EEDD"></div>'
      + '<div class="cell" style="top:598px;inset-inline-start:640px;width:640px;height:122px;background:#F5E7CD"></div>'
      + '<div class="hl" style="top:215px"></div><div class="hl" style="top:289px"></div><div class="vl"></div>'
      + '<p class="colh" style="inset-inline-start:84px">§BEF§</p><p class="colh g" style="inset-inline-start:717px">§AFT§</p>'
      + '<p class="pct" style="top:322px;inset-inline-start:82px;font-size:58px;color:#263A55">§P8_1§</p>'
      + '<p class="pct" style="top:558px;inset-inline-start:82px;font-size:58px;color:#4F6582">§P8_2§</p>'
      + '<div class="tb" style="top:325px;inset-inline-start:246px;width:245px"><h2 class="h">§N8_1§</h2><p class="p">§SMB§</p></div>'
      + '<div class="tb" style="top:560px;inset-inline-start:246px;width:245px"><h2 class="h" style="color:#4F6582">§N8_2§</h2><p class="p">§SMB§</p></div>'
      + ''.join('<p class="pct" style="top:%dpx;inset-inline-start:716px;font-size:52px;color:var(--accent)">§Q8_%d§</p>'
                '<div class="tb" style="top:%dpx;inset-inline-start:860px;width:360px"><h2 class="h">§M8_%d§</h2><p class="p">§SMC§</p></div>'
                % (y, i + 1, y + 3, i + 1) for i, y in enumerate((323, 485, 620))))

# ---------- 9 ----------
S9 = (TT(9) + SUB + '<div class="band"></div><div class="box"></div>'
      + ''.join('<div class="sq" style="inset-inline-start:%dpx">%d</div>' % (x, i + 1) for i, x in enumerate((106, 397, 689, 983)))
      + ''.join('<div class="ln" style="inset-inline-start:%dpx;width:%dpx"></div>' % (a, b - a) for a, b in ((170, 397), (461, 689), (752, 983)))
      + '<div class="ln fade-h" style="inset-inline-start:1047px;width:130px"></div>'
      + ''.join(ARR2 % x for x in (296, 610, 919))
      + ''.join(gic(ic, '', 'inset-inline-start:%dpx' % x) for x, ic in ((102, 'db'), (390, 'pie'), (684, 'laptop'), (978, 'mobile')))
      + ''.join('<div class="st" style="inset-inline-start:%dpx"><h2 class="h">§S9_%d§</h2><p class="p">§SMD§</p></div>' % (x, i + 1) for i, x in enumerate((106, 398, 691, 983)))
      + '<p class="cap">§CAP9§</p>')

# ---------- 10: خط من chart-data-3 ----------
S10 = (TT(10) + SUB + '<div class="band"></div>'
       '<div class="card" style="inset-inline-start:52px;width:833px"></div><div class="card" style="inset-inline-start:897px;width:331px"></div>'
       '<h2 class="h" style="position:absolute;top:238px;inset-inline-start:95px;font-size:22px">§G10§</h2>'
       '<h2 class="h" style="position:absolute;top:238px;inset-inline-start:936px;font-size:22px">§K10§</h2>'
       '<div class="sep" style="inset-inline-start:62px;width:813px"></div><div class="sep" style="inset-inline-start:902px;width:321px"></div>'
       '<svg class="chart" id="c10" width="833" height="463" viewBox="0 0 833 463" role="img" aria-label="§G10A§"></svg>'
       '<div class="km" style="top:330px"><p class="v">§V10_1§</p><h2 class="h">§H10_1§</h2><p class="p">§P10§</p></div>'
       '<div class="km" style="top:510px"><p class="v">§V10_2§</p><h2 class="h">§H10_2§</h2><p class="p">§P10§</p></div>')

# ---------- 11: جدول السيناريوهات ----------
ROWS11 = [('R1', '$3.8M', '$6.0M', '$8.2M'), ('R2', '7%', '11%', '15%'), ('R3', '16%', '25%', '30%'),
          ('R4', '$6M', '$9.6M', '$12.8M'), ('R5', '1.5x', '2.4x', '3.2x'), ('R6', '11%', '19%', '27%')]
S11 = (TT(11) + SUB + '<table><thead><tr><th>§M11§</th><th>§C11_1§</th><th>§C11_2§</th><th>§C11_3§</th></tr></thead><tbody>'
       + ''.join('<tr><td>§%s§</td>%s</tr>' % (r[0], ''.join('<td><bdi dir="ltr">%s</bdi></td>' % c for c in r[1:])) for r in ROWS11)
       + '</tbody></table><p class="p cap">§CAP11§</p>')

# ---------- 12: فقاعات العائد مقابل المخاطر ----------
S12 = ('<div class="panel"></div>' + TT(12) + SUB
       + '<div class="rk k1">%s<h2 class="h">§RK1§</h2><p class="p">§SME§</p></div>' % gic('dollar')
       + '<div class="rk k2">%s<h2 class="h">§RK2§</h2><p class="p">§SME§</p></div>' % gic('seesaw')
       + ''.join('<div class="gl" style="top:%dpx"></div>' % y for y in (104, 174, 245, 315, 386, 456, 527, 597))
       + '<div class="ya"></div><div class="xa"></div>'
       + ''.join('<p class="yl" style="top:%dpx"><bdi dir="ltr">%s</bdi></p>' % (y, t) for y, t in ((95, '20%'), (277, '15%'), (459, '5%'), (622, '0%')))
       + ''.join('<p class="xl" style="inset-inline-start:%dpx">§X12_%d§</p>' % (x - 60, i + 1) for i, x in enumerate((782, 962, 1148)))
       + ''.join('<div class="bub" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"><b><bdi dir="ltr">%s</bdi></b><span>§BB12_%d§</span></div>'
                 % (cy - r, cx - r, 2 * r, 2 * r, v, i + 1) for i, (cx, cy, r, v) in enumerate(((1097, 184, 96, '19%'), (1018, 392, 87, '10%'), (860, 524, 76, '4%')))))

# ---------- 13 ----------
def ul(x):
    return '<ul style="inset-inline-start:%dpx">%s</ul>' % (x, ''.join('<li>%s§L13_%d§</li>' % (STAR, i) for i in range(1, 5)))


S13 = (TT(13) + SUB + '<h2 class="why">§WHY§</h2><p class="p wp">§WP§</p>' + ul(440) + ul(844)
       + '<div class="band"></div>'
       + ''.join('<div class="ibox" style="inset-inline-start:%dpx">%s</div><div class="rc" style="inset-inline-start:%dpx"><h2 class="h">§RC13_%d§</h2><p class="p">§ADD§</p><p class="v">§RV13_%d§</p></div>'
                 % (x, ICONS[ic], tx, i + 1, i + 1) for i, (x, tx, ic) in enumerate(((83, 84, 'knight'), (407, 405, 'trend'), (725, 726, 'flag'), (1012, 1012, 'dart')))))

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]

# ---------- بيانات الرسوم ----------
JSON_BLOCKS = {
    'chart-data': {'en': {'labels': ['2036', '2037', '2038', '2039', '2040', '2041'], 'values': [19, 23, 28, 34, 41, 45], 'max': 50, 'step': 5, 'yTitle': 'USD Billion', 'xTitle': 'Year'},
                   'ar': {'labels': ['2036', '2037', '2038', '2039', '2040', '2041'], 'values': [19, 23, 28, 34, 41, 45], 'max': 50, 'step': 5, 'yTitle': 'مليار دولار', 'xTitle': 'السنة'}},
    'chart-data-2': {'labels': ['$1.6 M', '$1.2 M', '$0.8 M', '$0.4 M'], 'values': [1.6, 1.2, 0.8, 0.4], 'colors': ['#131D29', '#1D2C41', '#263A55', '#4F6783']},
    'chart-data-3': {'labels': ['2036', '2037', '2038', '2039', '2040'], 'values': [1.2, 2.5, 3.8, 5.1, 6], 'tags': ['$1.2M', '$2.5M', '$3.8M', '$5.1M', '$6.M'], 'max': 7, 'step': 1},
}

EXTRA_SCRIPT = r"""  // الرسوم الثلاثة من كتل البيانات؛ الإحداثيات للنسخة الإنجليزية وتنعكس أفقيًا للعربية (الفئة الأولى في جهة البداية)
  function J(id) { return JSON.parse(document.getElementById(id).textContent); }
  function fx(x, W) { return RTL ? W - x : x; }
  var AE = RTL ? 'start' : 'end';
  // أعمدة سياق السوق (الشريحة 3)
  (function () {
    var d = J('chart-data'), svg = document.getElementById('c3'), W = 679, s = '', y0 = 602, y1 = 96, unit = (y0 - y1) / d.max;
    for (var v = 0; v <= d.max; v += d.step) {
      var y = y0 - v * unit;
      s += '<line x1="' + fx(131, W) + '" x2="' + fx(634, W) + '" y1="' + y + '" y2="' + y + '" stroke="' + (v ? '#C9CDD3' : '#D0D0D0') + '" stroke-width="1"' + (v ? ' stroke-dasharray="6 4"' : '') + '/>';
      s += '<text class="chart-ax" x="' + fx(115, W) + '" y="' + (y + 5) + '" text-anchor="' + AE + '">' + v + '</text>';
    }
    d.values.forEach(function (val, i) {
      var cx = fx(172 + 84 * i, W);
      s += '<rect x="' + (cx - 30) + '" y="' + (y0 - val * unit) + '" width="60" height="' + (val * unit) + '" fill="#D4A64F"/>';
      s += '<text class="chart-ax" x="' + cx + '" y="' + (y0 + 26) + '" text-anchor="middle">' + d.labels[i] + '</text>';
    });
    s += '<text class="chart-ax" x="' + fx(381, W) + '" y="' + 662 + '" text-anchor="middle" style="font-size:16px">' + d.xTitle + '</text>';
    s += '<text class="chart-ax" transform="translate(' + fx(65, W) + ' 349) rotate(-90)" text-anchor="middle" style="font-size:15px">' + d.yTitle + '</text>';
    svg.innerHTML = '<g direction="ltr">' + s + '</g>';
  })();
  // حلقة توزيع رأس المال (الشريحة 7): تبدأ من الأعلى باتجاه القراءة
  (function () {
    var d = J('chart-data-2'), svg = document.getElementById('c7'), W = 660, cx = fx(318, W), cy = 325, R = 258, r = 142, s = '', tot = 0, acc = 0;
    d.values.forEach(function (v) { tot += v; });
    function pt(rad, deg) { var a = (deg - 90) * Math.PI / 180, sg = RTL ? -1 : 1; return [cx + sg * rad * Math.cos(a), cy + rad * Math.sin(a)]; }
    d.values.forEach(function (v, i) {
      var a0 = acc / tot * 360, a1 = (acc + v) / tot * 360, big = a1 - a0 > 180 ? 1 : 0, sw = RTL ? 0 : 1, sw2 = RTL ? 1 : 0;
      var p0 = pt(R, a0), p1 = pt(R, a1), q1 = pt(r, a1), q0 = pt(r, a0), m = pt(200, (a0 + a1) / 2);
      s += '<path d="M' + p0 + ' A' + R + ',' + R + ' 0 ' + big + ' ' + sw + ' ' + p1 + ' L' + q1 + ' A' + r + ',' + r + ' 0 ' + big + ' ' + sw2 + ' ' + q0 + 'Z" fill="' + d.colors[i] + '"/>';
      s += '<text x="' + m[0] + '" y="' + (m[1] + 10) + '" text-anchor="middle" fill="#fff" style="font-size:28px;font-weight:700">' + d.labels[i] + '</text>';
      acc += v;
    });
    svg.innerHTML = '<g direction="ltr">' + s + '</g>';
  })();
  // خط الإيراد السنوي المتكرر المتوقع (الشريحة 10)
  (function () {
    var d = J('chart-data-3'), svg = document.getElementById('c10'), W = 833, s = '', y0 = 401, y1 = 117, unit = (y0 - y1) / d.max, pts = [];
    for (var v = 0; v <= d.max; v += d.step) {
      var y = y0 - v * unit;
      s += '<line x1="' + fx(53, W) + '" x2="' + fx(786, W) + '" y1="' + y + '" y2="' + y + '" stroke="' + (v ? '#CFCFCF' : '#D9D9D9') + '" stroke-width="1"' + (v ? ' stroke-dasharray="6 4"' : '') + '/>';
      s += '<text class="chart-ax" x="' + fx(34, W) + '" y="' + (y + 5) + '" text-anchor="middle">' + v + '</text>';
    }
    d.values.forEach(function (val, i) { pts.push([fx(125 + 146.5 * i, W), y0 - val * unit]); });
    s += '<polyline points="' + pts.join(' ') + '" fill="none" stroke="#D4A64F" stroke-width="4" stroke-linejoin="round"/>';
    pts.forEach(function (p, i) {
      s += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="6.5" fill="#263A55"/>';
      s += '<text x="' + p[0] + '" y="' + (p[1] - 17) + '" text-anchor="middle" fill="#102A43" style="font-size:16px;font-weight:700">' + d.tags[i] + '</text>';
      s += '<text class="chart-ax" x="' + p[0] + '" y="' + (y0 + 25) + '" text-anchor="middle" style="font-size:13px">' + d.labels[i] + '</text>';
    });
    svg.innerHTML = '<g direction="ltr">' + s + '</g>';
  })();"""

# ---------- النصوص ----------
SMP_EN = 'This is a sample text. Add your desired text here.'
STR = {
    'en': {
        'LOGO': 'YOUR COMPANY<br>LOGO HERE', 'C1': 'INVESTMENT<br>OPPORTUNITY<br>ASSESSMENT', 'C2': 'PRESENTATION TEMPLATE',
        'C3': '$4M | 5 Years  | $6M', 'SUB': 'SUBHEADING GOES HERE',
        'T2': 'Investment Opportunity Overview', 'T3': 'Market Context', 'T4': 'Asset &amp; Business Profile <span class="lt">Slide</span>',
        'T5': 'Strategic<br>Investment<br>Rationale <span class="lt">Slide</span>', 'T6': 'Current Investment Position <span class="lt">Slide</span>',
        'T7': 'Proposed Capital<br>Investment <span class="lt">Slide</span>', 'T8': 'Ownership &amp; Cap Table Impact <span class="lt">Slide</span>',
        'T9': 'Value Creation Plan <span class="lt">Slide</span>', 'T10': 'Investment Opportunity Overview <span class="lt">Slide</span>',
        'T11': 'Scenario &amp; Sensitivity <span class="lt">Slide</span>', 'T12': 'Risk &amp; Alternative<br>Investment<br>Comparison <span class="lt">Slide</span>',
        'T13': 'Investment Recommendation <span class="lt">Slide</span>',
        'SMP': 'This is a sample text. Add your desired text here.', 'ADD': 'Add your text here.',
        'V2_1': '$4M', 'V2_2': '5 Years', 'V2_3': '$6M', 'V2_4': '2.4x',
        'H2_1': 'Initial Investment', 'H2_2': 'Investment Horizon', 'H2_3': 'Target ARR', 'H2_4': 'Target Multiple',
        'F2_1': 'High Growth Market', 'F2_2': 'Scalable Product', 'F2_3': 'Clear Value Creation',
        'BIG3': '$92,3B', 'H3': 'Addressable AI Market', 'P3': 'This is a sample text. Add your desired text here. Ad text here. Add desired text here. Add text here.',
        'T3A': 'Bar chart of market size in USD billion by year',
        'K4_1': 'Product', 'K4_2': 'Revenue Model', 'K4_3': 'Target Market',
        'SMP2': 'This is a sample text. Add your desired text here. This is a sample text. Add your desired text here.',
        'S4_1': 'Customer', 'S4_2': 'Subscription', 'S4_3': 'Recurring Revenue', 'S4_4': 'Product Expansion',
        'H5': 'Strategic Investment Rationale',
        'P5': 'This is a sample text. Add your desired text here. Ad text here. Add desired text here. Add text here. This is a sample text. This is a sample text.',
        'R5_1': 'Market Potential', 'R5_2': 'Strategic Fit', 'R5_3': 'Return Profile',
        'P5R': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here. Add text here. This is a sample text.',
        'SUB6': 'AS OF Q2 2036', 'V6_1': '$1.5M', 'V6_2': '18%', 'V6_3': '$8.3M',
        'H6_1': 'Capital Invested', 'H6_2': 'Ownership', 'H6_3': 'Current Valuation', 'P6': 'This is a sample text. Add your text here. Add text here.',
        'B6_1': 'Initial Investment', 'B6_2': 'Current Value', 'B6_3': 'Unrealized Gain', 'SMS': 'This is a sample text.',
        'BV6_1': '$1.5M', 'BV6_2': '$2.7M', 'BV6_3': '+$1.2M',
        'V7': '$4M', 'H7': 'Total Investment', 'CAP7': 'Add investment opportunity overview here. Add text here. Add your desired text here. This is a sample text.',
        'T7A': 'Donut chart of proposed capital allocation',
        'I7_1': 'Capital Invested', 'I7_2': 'Go-to-Market', 'I7_3': 'Talent &amp; Operations', 'I7_4': 'Reserve', 'SMA': 'This is a sample text. Add your text here.',
        'BEF': 'Before Investment', 'AFT': 'After Investment', 'P8_1': '60%', 'P8_2': '40%', 'N8_1': 'Founder', 'N8_2': 'Existing Investors',
        'SMB': 'This is a sample text. Add your text here. Add text here.', 'Q8_1': '48%', 'Q8_2': '32%', 'Q8_3': '20%',
        'M8_1': 'Founder', 'M8_2': 'Existing Investor', 'M8_3': 'New Investor', 'SMC': 'This is a sample text. Add text here.',
        'S9_1': 'Build Product', 'S9_2': 'Scale Revenue', 'S9_3': 'Improve Economics', 'S9_4': 'Expand Market',
        'SMD': 'This is a sample text. Add your desired text here. Add text here.',
        'CAP9': 'This is a sample text. Add your desired text here. Ad text here. Add your desired text here. Add text here.',
        'G10': 'Projected ARR', 'G10A': 'Line chart of projected ARR in millions by year', 'K10': 'Key Financial Metrics',
        'V10_1': '$4M', 'H10_1': 'Capital Committed', 'V10_2': '19%', 'H10_2': 'Target IRR', 'P10': 'This is a sample text. Add your text here. Add text here.',
        'M11': 'Metric', 'C11_1': 'Conservative', 'C11_2': 'Base Case', 'C11_3': 'Upside',
        'R1': 'ARR (2030)', 'R2': 'Revenue Growth', 'R3': 'EBITDA Margin', 'R4': 'Exit Value', 'R5': 'Investment Multiple', 'R6': 'Target IRR',
        'CAP11': 'This is a sample text. Add your desired text here. Ad text here. Add your desired text here. Add text here.',
        'RK1': 'Market Risk', 'RK2': 'Competitive Risk',
        'SME': 'This is a sample text. Add desired text here. Add text here. This is a sample text. Add desired text here.',
        'X12_1': 'Low', 'X12_2': 'Medium', 'X12_3': 'High', 'BB12_1': 'AI Product', 'BB12_2': 'Public Equities', 'BB12_3': 'Treasuries',
        'WHY': 'Why Invest?', 'WP': 'Add investment opportunity overview here. Add text here. Add your desired text here. This is a sample text.',
        'L13_1': 'Add text here. This is a sample text.', 'L13_2': 'Add your desired text here.', 'L13_3': 'This is a sample text.',
        'L13_4': 'This is a sample text. Add your desired text here. Add text here.',
        'RC13_1': 'Capital Commitment', 'RC13_2': 'Investment Horizon', 'RC13_3': 'Target ARR', 'RC13_4': 'Target IRR',
        'RV13_1': '$4M', 'RV13_2': '5 Years', 'RV13_3': '$6M', 'RV13_4': '19%',
    },
    'ar': {
        'LOGO': 'شعار شركتك<br>هنا', 'C1': 'تقييم<br>الفرصة<br>الاستثمارية', 'C2': 'قالب عرض تقديمي',
        'C3': '<bdi dir="ltr">$4M</bdi> | 5 سنوات | <bdi dir="ltr">$6M</bdi>', 'SUB': 'العنوان الفرعي هنا',
        'T2': 'نظرة عامة على الفرصة الاستثمارية', 'T3': 'سياق السوق', 'T4': '<span class="lt">شريحة</span> ملف الأصول والأعمال',
        'T5': '<span class="lt">شريحة</span> المبررات<br>الاستراتيجية<br>للاستثمار', 'T6': '<span class="lt">شريحة</span> الوضع الاستثماري الحالي',
        'T7': '<span class="lt">شريحة</span> الاستثمار<br>الرأسمالي المقترح', 'T8': '<span class="lt">شريحة</span> أثر الاستثمار على جدول الملكية',
        'T9': '<span class="lt">شريحة</span> خطة خلق القيمة', 'T10': '<span class="lt">شريحة</span> نظرة عامة على الفرصة الاستثمارية',
        'T11': '<span class="lt">شريحة</span> السيناريوهات والحساسية', 'T12': '<span class="lt">شريحة</span> مقارنة<br>المخاطر والبدائل<br>الاستثمارية',
        'T13': '<span class="lt">شريحة</span> التوصية الاستثمارية',
        'SMP': 'هذا نص توضيحي. أضف النص المطلوب هنا.', 'ADD': 'أضف نصك هنا.',
        'V2_1': '<bdi dir="ltr">$4M</bdi>', 'V2_2': '5 سنوات', 'V2_3': '<bdi dir="ltr">$6M</bdi>', 'V2_4': '<bdi dir="ltr">2.4x</bdi>',
        'H2_1': 'الاستثمار الأولي', 'H2_2': 'أفق الاستثمار', 'H2_3': 'الإيراد المتكرر المستهدف', 'H2_4': 'المضاعف المستهدف',
        'F2_1': 'سوق عالي النمو', 'F2_2': 'منتج قابل للتوسع', 'F2_3': 'خلق قيمة واضح',
        'BIG3': '<bdi dir="ltr">$92,3B</bdi>', 'H3': 'سوق الذكاء الاصطناعي القابل للاستهداف',
        'P3': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. أضف النص المطلوب هنا. أضف نصًا هنا.',
        'T3A': 'رسم أعمدة لحجم السوق بمليارات الدولارات حسب السنة',
        'K4_1': 'المنتج', 'K4_2': 'نموذج الإيرادات', 'K4_3': 'السوق المستهدفة',
        'SMP2': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'S4_1': 'العميل', 'S4_2': 'الاشتراك', 'S4_3': 'الإيراد المتكرر', 'S4_4': 'توسيع المنتج',
        'H5': 'المبررات الاستراتيجية للاستثمار',
        'P5': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. هذا نص توضيحي.',
        'R5_1': 'إمكانات السوق', 'R5_2': 'الملاءمة الاستراتيجية', 'R5_3': 'ملف العائد',
        'P5R': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي.',
        'SUB6': 'حتى الربع الثاني <bdi dir="ltr">2036</bdi>', 'V6_1': '<bdi dir="ltr">$1.5M</bdi>', 'V6_2': '<bdi dir="ltr">18%</bdi>', 'V6_3': '<bdi dir="ltr">$8.3M</bdi>',
        'H6_1': 'رأس المال المستثمر', 'H6_2': 'نسبة الملكية', 'H6_3': 'التقييم الحالي', 'P6': 'هذا نص توضيحي. أضف نصك هنا. أضف نصًا هنا.',
        'B6_1': 'الاستثمار الأولي', 'B6_2': 'القيمة الحالية', 'B6_3': 'الربح غير المحقق', 'SMS': 'هذا نص توضيحي.',
        'BV6_1': '<bdi dir="ltr">$1.5M</bdi>', 'BV6_2': '<bdi dir="ltr">$2.7M</bdi>', 'BV6_3': '<bdi dir="ltr">+$1.2M</bdi>',
        'V7': '<bdi dir="ltr">$4M</bdi>', 'H7': 'إجمالي الاستثمار', 'CAP7': 'أضف نظرة عامة على الفرصة الاستثمارية هنا. أضف نصًا هنا. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'T7A': 'رسم حلقي لتوزيع رأس المال المقترح',
        'I7_1': 'رأس المال المستثمر', 'I7_2': 'الدخول إلى السوق', 'I7_3': 'الكفاءات والعمليات', 'I7_4': 'الاحتياطي', 'SMA': 'هذا نص توضيحي. أضف نصك هنا.',
        'BEF': 'قبل الاستثمار', 'AFT': 'بعد الاستثمار', 'P8_1': '<bdi dir="ltr">60%</bdi>', 'P8_2': '<bdi dir="ltr">40%</bdi>', 'N8_1': 'المؤسس', 'N8_2': 'المستثمرون الحاليون',
        'SMB': 'هذا نص توضيحي. أضف نصك هنا. أضف نصًا هنا.', 'Q8_1': '<bdi dir="ltr">48%</bdi>', 'Q8_2': '<bdi dir="ltr">32%</bdi>', 'Q8_3': '<bdi dir="ltr">20%</bdi>',
        'M8_1': 'المؤسس', 'M8_2': 'المستثمر الحالي', 'M8_3': 'المستثمر الجديد', 'SMC': 'هذا نص توضيحي. أضف نصًا هنا.',
        'S9_1': 'بناء المنتج', 'S9_2': 'توسيع الإيرادات', 'S9_3': 'تحسين الاقتصاديات', 'S9_4': 'توسيع السوق',
        'SMD': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.',
        'CAP9': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. أضف النص المطلوب هنا. أضف نصًا هنا.',
        'G10': 'الإيراد السنوي المتكرر المتوقع', 'G10A': 'رسم خطي للإيراد السنوي المتكرر المتوقع بالملايين حسب السنة', 'K10': 'المؤشرات المالية الرئيسية',
        'V10_1': '<bdi dir="ltr">$4M</bdi>', 'H10_1': 'رأس المال الملتزم به', 'V10_2': '<bdi dir="ltr">19%</bdi>', 'H10_2': 'العائد الداخلي المستهدف',
        'P10': 'هذا نص توضيحي. أضف نصك هنا. أضف نصًا هنا.',
        'M11': 'المؤشر', 'C11_1': 'متحفظ', 'C11_2': 'الحالة الأساسية', 'C11_3': 'متفائل',
        'R1': 'الإيراد السنوي المتكرر (<bdi dir="ltr">2030</bdi>)', 'R2': 'نمو الإيرادات', 'R3': 'هامش الأرباح التشغيلية', 'R4': 'قيمة التخارج',
        'R5': 'مضاعف الاستثمار', 'R6': 'معدل العائد الداخلي المستهدف',
        'CAP11': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. أضف النص المطلوب هنا. أضف نصًا هنا.',
        'RK1': 'مخاطر السوق', 'RK2': 'المخاطر التنافسية',
        'SME': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'X12_1': 'منخفضة', 'X12_2': 'متوسطة', 'X12_3': 'مرتفعة', 'BB12_1': 'منتج ذكاء اصطناعي', 'BB12_2': 'الأسهم العامة', 'BB12_3': 'سندات الخزانة',
        'WHY': 'لماذا نستثمر؟', 'WP': 'أضف نظرة عامة على الفرصة الاستثمارية هنا. أضف نصًا هنا. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'L13_1': 'أضف نصًا هنا. هذا نص توضيحي.', 'L13_2': 'أضف النص المطلوب هنا.', 'L13_3': 'هذا نص توضيحي.',
        'L13_4': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.',
        'RC13_1': 'الالتزام الرأسمالي', 'RC13_2': 'أفق الاستثمار', 'RC13_3': 'الإيراد المتكرر المستهدف', 'RC13_4': 'العائد الداخلي المستهدف',
        'RV13_1': '<bdi dir="ltr">$4M</bdi>', 'RV13_2': '5 سنوات', 'RV13_3': '<bdi dir="ltr">$6M</bdi>', 'RV13_4': '<bdi dir="ltr">19%</bdi>',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'finance', 'icon': '💼',
    'name': 'تقييم فرصة الاستثمار', 'nameEn': 'Investment Opportunity Assessment',
    'description': '13 شريحة لتقييم فرصة استثمارية: السوق، الأصول، رأس المال، الملكية، خطة القيمة، السيناريوهات، المخاطر والتوصية',
    'descriptionEn': '13 slides to assess an investment: market, assets, capital, cap table, value plan, scenarios, risk, recommendation',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover', 'needsData': True},
        {'title': 'نظرة عامة على الفرصة الاستثمارية', 'titleEn': 'Investment Opportunity Overview', 'needsData': True},
        {'title': 'سياق السوق', 'titleEn': 'Market Context', 'needsData': True},
        {'title': 'ملف الأصول والأعمال', 'titleEn': 'Asset & Business Profile'},
        {'title': 'المبررات الاستراتيجية للاستثمار', 'titleEn': 'Strategic Investment Rationale'},
        {'title': 'الوضع الاستثماري الحالي', 'titleEn': 'Current Investment Position', 'needsData': True},
        {'title': 'الاستثمار الرأسمالي المقترح', 'titleEn': 'Proposed Capital Investment', 'needsData': True},
        {'title': 'أثر الاستثمار على جدول الملكية', 'titleEn': 'Ownership & Cap Table Impact', 'needsData': True},
        {'title': 'خطة خلق القيمة', 'titleEn': 'Value Creation Plan'},
        {'title': 'الإيراد المتوقع والمؤشرات المالية', 'titleEn': 'Projected ARR & Key Metrics', 'needsData': True},
        {'title': 'السيناريوهات والحساسية', 'titleEn': 'Scenario & Sensitivity', 'needsData': True},
        {'title': 'مقارنة المخاطر والبدائل الاستثمارية', 'titleEn': 'Risk & Alternative Investment Comparison', 'needsData': True},
        {'title': 'التوصية الاستثمارية', 'titleEn': 'Investment Recommendation', 'needsData': True},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ أرقام رسم الأعمدة في كتلة chart-data، وتوزيع رأس المال في chart-data-2، والإيراد المتوقع في chart-data-3 (من query_data عند طلب بيانات حقيقية)، وفقاعات المخاطر والجدول نصوص HTML.',
}
