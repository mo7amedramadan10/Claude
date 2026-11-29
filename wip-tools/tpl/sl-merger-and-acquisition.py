# -*- coding: utf-8 -*-
# نموذج «الاندماج والاستحواذ»: سبع عشرة شريحة بهوية زرقاء بنفسجية؛ عناوين يسبقها شريط متدرّج، كتل متدرّجة (أزرق←بنفسجي وأسود←رمادي)،
# جداول بصفوف متناوبة، مؤشرات رقمية كبيرة، رسم أعمدة مجمّع (الإيرادات والأرباح التشغيلية)، ودوائر متداخلة للمقابل المالي.
KEY = 'sl-merger-and-acquisition'
TITLE = {'ar': 'الاندماج والاستحواذ', 'en': 'Merger & Acquisition'}
COMMENT = 'نموذج «الاندماج والاستحواذ»: 17 شريحة (غلاف، ملخص تنفيذي، من نحن، المبررات، السوق، المالية، لمحة الصفقة، التآزر، الدمج، المخاطر، القانون، التواصل، الموارد البشرية، الأنظمة، الملخص، الخطوات، الختام). الأشكال بالإحداثيات المطلقة وخصائص CSS المنطقية فتنعكس الصفحة العربية تلقائيًا.'
VARS = '--ink: #1F1F1F; --ink-2: #595959; --accent: #3D5AFF; --navy: #161769; --purple: #48087B; --light: #F2F4FF; --stripe: #E9EDFD; --bg: #FFFFFF;'
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/sl-merger-and-acquisition/assets/'

STYLE = """  /* عناصر مشتركة */
  .abs { position: absolute; }
  .fill { position: absolute; background: var(--light); }
  .gbp { background: linear-gradient(to top right, #48087B, #3C59FF); }
  .gdk { background: linear-gradient(to top right, #000000, #404040); }
  html[dir="rtl"] .gbp { background: linear-gradient(to top left, #48087B, #3C59FF); }
  html[dir="rtl"] .gdk { background: linear-gradient(to top left, #000000, #404040); }
  .bar { position: absolute; width: 8px; height: 151px; top: 67px; inset-inline-start: 0; background: linear-gradient(#3D58FD, #460C7A); }
  .bar.w { width: 16px; }
  .bar.dk { background: linear-gradient(#1E1E1E, #5A5A5A); }
  .hd { position: absolute; top: 87px; inset-inline-start: 66px; width: 560px; }
  .hd.c { inset-inline-start: 0; width: 1280px; text-align: center; }
  .tt { margin: 0; font-size: 50px; font-weight: 400; line-height: 57px; color: #000; white-space: nowrap; }
  .sub { margin: 12px 0 0; font-size: 25px; line-height: 30px; color: var(--accent); }
  .p { position: absolute; margin: 0; font-size: 18px; line-height: 26px; letter-spacing: .2px; color: var(--ink-2); }
  html[lang="ar"] .p, html[lang="ar"] .pp { letter-spacing: 0; }
  .pp { margin: 0; font-size: 18px; line-height: 26px; letter-spacing: .2px; color: var(--ink-2); }
  .h3 { position: absolute; margin: 0; font-size: 22px; line-height: 28px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .lb { position: absolute; margin: 0; font-size: 22px; line-height: 28px; color: var(--ink); white-space: nowrap; }
  .num { position: absolute; margin: 0; font-weight: 700; color: var(--accent); white-space: nowrap; line-height: 1.1; }
  .ic { position: absolute; width: 44px; height: 44px; color: var(--ink); }
  .ic svg { width: 100%; height: 100%; }
  .ln { position: absolute; height: 1px; background: #D8D8D8; }
  .vl { position: absolute; width: 1px; background: #D8DAE6; }
  .dots { position: absolute; display: flex; gap: 9px; }
  .dots i { width: 22px; height: 22px; border-radius: 50%; background: radial-gradient(circle at 35% 35%, #3D5AFF, #1B2794 80%); }
  .ph { position: absolute; display: block; object-fit: cover; }
  .logo { position: absolute; width: 42px; height: 46px; color: var(--accent); }
  .logo-t { position: absolute; margin: 0; font-size: 16px; line-height: 23px; letter-spacing: 2.8px; color: var(--ink); }
  html[lang="ar"] .logo-t { letter-spacing: 0; font-size: 17px; }
  .tb { position: absolute; border-collapse: collapse; table-layout: fixed; font-size: 18px; color: var(--ink-2); }
  .tb th { background: var(--accent); color: #fff; font-weight: 700; font-size: 20px; text-align: start; }
  .tb td, .tb th { padding: 0 0 0 0; padding-inline-start: 19px; text-align: start; white-space: nowrap; }
  .tb td.b { font-weight: 700; color: var(--ink); }
  .arw { position: absolute; }
  html[dir="rtl"] .arw, html[dir="rtl"] .mir { transform: scaleX(-1); }
  html[lang="ar"] .num, html[lang="ar"] .tt, html[lang="ar"] .h3 { letter-spacing: 0; }
  html[lang="ar"] .tt { font-weight: 500; }

  /* 1 الغلاف */
  .s1 .ph { top: 0; inset-inline-end: 0; width: 491px; height: 720px; }
  .s1 .logo { top: 44px; inset-inline-start: 59px; }
  .s1 .logo-t { top: 45px; inset-inline-start: 120px; }
  .s1 .bar { top: 172px; inset-inline-start: 68px; height: 281px; }
  .s1 .ct { position: absolute; top: 170px; inset-inline-start: 122px; margin: 0; font-size: 91px; line-height: 106px; font-weight: 400; color: var(--ink); white-space: nowrap; }
  .s1 .pt { position: absolute; top: 403px; inset-inline-start: 122px; margin: 0; font-size: 30px; line-height: 36px; letter-spacing: 4.2px; color: var(--accent); white-space: nowrap; }
  html[lang="ar"] .s1 .pt { letter-spacing: 0; font-size: 32px; }
  .s1 .p1 { top: 518px; inset-inline-start: 78px; width: 560px; }
  .s1 .p2 { top: 661px; inset-inline-start: 78px; }
  .s1 .ln { top: 675px; inset-inline-start: 246px; width: 342px; }
  .s1 .dots { top: 664px; inset-inline-start: 636px; }

  /* 2 الملخص التنفيذي */
  .s2 .nv { position: absolute; top: 0; inset-inline-end: 0; width: 426px; height: 68px; background: var(--navy); }
  .s2 .fill { top: 418px; inset-inline-start: 0; width: 1280px; height: 302px; }
  .s2 .ph { top: 68px; inset-inline-end: 0; width: 604px; height: 380px; }
  .s2 .h3 { top: 270px; inset-inline-start: 66px; }
  .s2 .p1 { top: 312px; inset-inline-start: 66px; width: 470px; }
  .s2 .vl { top: 477px; height: 208px; }
  .s2 .ic { top: 486px; }
  .s2 .num { top: 554px; font-size: 71px; }
  .s2 .lb { top: 645px; }

  /* 3 من نحن */
  .s3 .ph { top: 0; inset-inline-start: 0; width: 1280px; height: 288px; }
  html[dir="rtl"] .s3 .ph { transform: scaleX(-1); }
  .s3 .fill { top: 288px; inset-inline-start: 452px; width: 828px; height: 433px; }
  .s3 .co { position: absolute; top: 164px; width: 380px; height: 202px; padding: 40px 30px 0 0; padding-inline-start: 45px; padding-inline-end: 30px; color: #fff; }
  .s3 .co h3 { margin: 0; font-size: 22px; line-height: 28px; font-weight: 700; }
  .s3 .co p { margin: 18px 0 0; font-size: 18px; line-height: 25.5px; letter-spacing: .2px; color: rgb(255 255 255 / .85); }
  html[lang="ar"] .s3 .co p { letter-spacing: 0; }
  .s3 .hd { top: 432px; }
  .s3 .p1 { top: 584px; inset-inline-start: 66px; width: 290px; line-height: 25.5px; }
  .s3 .ic { top: 435px; }
  .s3 .num { top: 510px; font-size: 48px; }
  .s3 .lb { top: 570px; }
  .s3 .p2 { top: 609px; width: 210px; }
  html[lang="ar"] .s3 .p2 { width: 150px; }

  /* 4 المبررات الاستراتيجية */
  .s4 .fill { top: 0; inset-inline-start: 0; width: 558px; height: 720px; }
  .s4 .bx { position: absolute; width: 560px; height: 268px; color: #fff; }
  .s4 .bx.l { background: var(--light); color: var(--ink); }
  .s4 .bx .ic { top: 40px; inset-inline-start: 56px; color: inherit; }
  .s4 .bx.l .ic { color: var(--accent); }
  .s4 .bx h3 { position: absolute; top: 111px; inset-inline-start: 60px; margin: 0; font-size: 22px; line-height: 28px; font-weight: 700; }
  .s4 .bx p { position: absolute; top: 161px; inset-inline-start: 60px; width: 450px; margin: 0; font-size: 18px; line-height: 26px; letter-spacing: .2px; color: rgb(255 255 255 / .82); }
  .s4 .bx.l p { color: var(--ink-2); }
  html[lang="ar"] .s4 .bx p { letter-spacing: 0; }
  .s4 .bar { top: 82px; inset-inline-start: 721px; height: 125px; }
  .s4 .hd { inset-inline-start: 758px; }
  .s4 .p1 { top: 288px; inset-inline-start: 758px; width: 390px; }

  /* 5 تحليل السوق */
  .s5 .kp { position: absolute; top: 78px; width: 231px; height: 137px; background: var(--accent); color: #fff; padding-inline-start: 29px; }
  .s5 .kp b { position: absolute; top: 29px; inset-inline-start: 29px; font-size: 47px; line-height: 52px; font-weight: 700; white-space: nowrap; }
  .s5 .kp span { position: absolute; top: 88px; inset-inline-start: 29px; font-size: 22px; line-height: 28px; white-space: nowrap; }
  .s5 .fill { top: 262px; inset-inline-start: 0; width: 1280px; height: 458px; }
  .s5 .tb { top: 304px; inset-inline-start: 56px; width: 1179px; }
  .s5 .tb th:first-child { background: transparent; }
  .s5 .tb tr { height: 60.5px; }
  .s5 .tb tbody tr:nth-child(even) { background: #DFE4FF; }
  .s5 .p1 { top: 650px; inset-inline-start: 66px; width: 1160px; }

  /* 6 نظرة مالية */
  .s6 .fill { top: 0; inset-inline-start: 533px; width: 747px; height: 720px; }
  .s6 .p1 { top: 340px; inset-inline-start: 66px; width: 405px; }
  .s6 .ic { top: 490px; width: 36px; height: 34px; }
  .s6 .num { top: 545px; font-size: 48px; }
  .s6 .lb { top: 605px; }
  .s6 .chart { position: absolute; top: 60px; inset-inline-start: 590px; width: 660px; height: 600px; }
  .s6 .chart text { font-size: 17px; fill: var(--ink-2); font-family: var(--font); }
  .s6 .lg { position: absolute; top: 652px; inset-inline-start: 626px; width: 574px; display: flex; justify-content: center; gap: 20px; font-size: 17px; color: var(--ink-2); }
  .s6 .lg span { display: inline-flex; align-items: center; gap: 7px; }
  .s6 .lg i { width: 11px; height: 11px; display: inline-block; }

  /* 7 لمحة عن الصفقة */
  .s7 .nvp { position: absolute; top: 0; inset-inline-start: 0; width: 640px; height: 720px; background: var(--navy); }
  .s7 .dks { position: absolute; top: 0; inset-inline-start: 640px; width: 23px; height: 720px; background: #1F1F1F; }
  .s7 .kb { position: absolute; inset-inline-start: 54px; width: 231px; height: 137px; background: #3D58FD; color: #fff; display: grid; place-items: center; font-size: 52px; font-weight: 700; }
  .s7 .kt { position: absolute; inset-inline-start: 328px; width: 260px; color: #fff; }
  .s7 .kt h3 { margin: 0; font-size: 22px; line-height: 28px; font-weight: 700; white-space: nowrap; }
  .s7 .kt p { margin: 15px 0 0; font-size: 18px; line-height: 26px; letter-spacing: .2px; color: #C9CBEA; width: 240px; }
  html[lang="ar"] .s7 .kt p { letter-spacing: 0; }
  .s7 .hd { inset-inline-start: 758px; }
  .s7 .p1 { top: 291px; inset-inline-start: 758px; width: 405px; }
  .s7 .p1 + .p1 { top: 393px; }
  .s7 .btn { position: absolute; top: 509px; inset-inline-start: 752px; width: 177px; height: 53px; border-radius: 27px; background: linear-gradient(to right, #3D5AFF, #161769); color: #fff; font-size: 21px; display: grid; place-items: center; }
  html[dir="rtl"] .s7 .btn { background: linear-gradient(to left, #3D5AFF, #161769); }
  .s7 .ln { top: 664px; inset-inline-start: 700px; width: 413px; }
  .s7 .dots { top: 653px; inset-inline-start: 1144px; }

  /* 8 التآزر وخلق القيمة */
  .s8 .fill { inset: 0; }
  .s8 .tt { font-size: 51px; }
  .s8 .cir { position: absolute; top: 255px; inset-inline-start: 144px; width: 993px; height: 234px; }
  .s8 .cv { position: absolute; top: 358px; width: 320px; text-align: center; color: #fff; }
  .s8 .cv b { display: block; font-size: 52px; line-height: 57px; font-weight: 700; }
  .s8 .cv span { display: block; margin-top: 14px; font-size: 20px; line-height: 24px; color: rgb(255 255 255 / .8); white-space: nowrap; }
  .s8 .wh { position: absolute; top: 489px; inset-inline-start: 69px; width: 1142px; height: 146px; background: #fff; }
  .s8 .fl { position: absolute; top: 635px; inset-inline-start: 0; width: 1280px; height: 85px; }
  .s8 .tl { position: absolute; top: 534px; white-space: nowrap; }
  .s8 .tl b { display: block; font-size: 22px; line-height: 28px; font-weight: 700; color: var(--accent); }
  .s8 .tl span { display: block; margin-top: 3px; font-size: 24px; line-height: 28px; color: var(--ink); }
  .s8 .arw { top: 530px; width: 65px; height: 64px; }

  /* 9 خطة الدمج */
  .s9 .dots { top: 106px; inset-inline-start: 70px; }
  .s9 .ln { top: 117px; inset-inline-start: 200px; width: 412px; }
  .s9 .bar { top: 87px; inset-inline-start: 719px; width: 15px; height: 111px; }
  .s9 .hd { inset-inline-start: 758px; }
  .s9 .vl { top: 300px; height: 306px; background: #DADADA; }
  .s9 .ic { top: 298px; width: 60px; height: 64px; color: var(--accent); }
  .s9 .rg { position: absolute; top: 416px; margin: 0; font-size: 23px; line-height: 28px; color: var(--accent); white-space: nowrap; }
  .s9 .h3 { top: 461px; color: #000; }
  .s9 .p { top: 510px; width: 215px; }
  .s9 .band { position: absolute; top: 628px; inset-inline-start: 0; width: 1280px; height: 92px; background: var(--light); }
  .s9 .bt { position: absolute; top: 658px; inset-inline-start: 343px; margin: 0; white-space: nowrap; font-size: 28px; line-height: 34px; color: var(--ink-2); }
  .s9 .bt b { color: var(--accent); margin-inline-end: 14px; }

  /* 10 تحليل المخاطر */
  .s10 .ln { top: 82px; inset-inline-start: 700px; width: 413px; }
  .s10 .dots { top: 71px; inset-inline-start: 1144px; }
  .s10 .p1 { top: 120px; inset-inline-end: 65px; width: 505px; text-align: end; }
  .s10 .dkb { position: absolute; top: 568px; inset-inline-start: 0; width: 1280px; height: 152px; }
  .s10 .tb { top: 251px; inset-inline-start: 56px; width: 1179px; background: #fff; }
  .s10 .tb th, .s10 .tb td { padding-inline-start: 28px; }
  .s10 .tb th { font-size: 22px; }
  .s10 .tb tr { height: 59px; }
  .s10 .tb td { letter-spacing: .2px; }
  html[lang="ar"] .s10 .tb td { letter-spacing: 0; }
  .s10 .tb tbody tr:nth-child(even) { background: var(--stripe); }
  .s10 .tb td.hi { font-weight: 700; color: var(--navy); }
  .s10 .tb td.md { font-weight: 700; color: var(--accent); }
  .s10 .shd { position: absolute; top: 639px; inset-inline-start: 84px; width: 34px; height: 38px; color: var(--accent); }
  .s10 .qt { position: absolute; top: 639px; inset-inline-start: 140px; margin: 0; font-size: 28px; line-height: 34px; color: #fff; white-space: nowrap; }

  /* 11 الاعتبارات القانونية والتنظيمية */
  .s11 .ic { top: 104px; inset-inline-start: 733px; width: 48px; height: 36px; color: var(--accent); }
  .s11 .h3 { top: 163px; inset-inline-start: 734px; }
  .s11 .p1 { top: 207px; inset-inline-start: 734px; width: 470px; }
  .s11 .blu { position: absolute; top: 498px; inset-inline-start: 0; width: 1280px; height: 222px; background: var(--accent); }
  .s11 .cd { position: absolute; top: 327px; width: 289px; height: 345px; background: var(--light); }
  .s11 .cd .n { position: absolute; top: 22px; inset-inline-start: 25px; font-size: 114px; line-height: 114px; font-weight: 800; background: linear-gradient(#8495F9, #F0F2FE 92%); -webkit-background-clip: text; background-clip: text; color: transparent; }
  .s11 .cd h3 { position: absolute; top: 172px; inset-inline-start: 38px; margin: 0; font-size: 22px; line-height: 28px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s11 .cd p { position: absolute; top: 219px; inset-inline-start: 38px; width: 205px; }
  .s11 .tt { font-size: 51px; }

  /* 12 خطة التواصل */
  .s12 .fill { top: 0; inset-inline-start: 0; width: 1280px; height: 348px; }
  .s12 .ln { top: 117px; inset-inline-start: 700px; width: 413px; }
  .s12 .dots { top: 106px; inset-inline-start: 1144px; }
  .s12 .tb { top: 232px; inset-inline-start: 56px; width: 1179px; background: #fff; }
  .s12 .tb th { height: 67px; }
  .s12 .tb td { height: 66.5px; }
  .s12 .tb tbody tr:nth-child(even) { background: var(--stripe); }
  .s12 .dkb { position: absolute; top: 606px; inset-inline-start: 0; width: 1280px; height: 114px; }
  .s12 .fw { position: absolute; top: 644px; margin: 0; font-size: 26px; line-height: 32px; color: #fff; white-space: nowrap; }
  .s12 .arw { top: 642px; width: 40px; height: 38px; }
  .s12 .vl { top: 625px; inset-inline-start: 727px; height: 75px; background: #6E6E6E; }
  .s12 .p1 { top: 638px; inset-inline-start: 777px; width: 440px; color: #D9D9D9; }

  /* 13 الموارد البشرية */
  .s13 .fill { top: 0; inset-inline-start: 649px; width: 631px; height: 720px; }
  .s13 .num { inset-inline-start: 64px; font-size: 72px; }
  .s13 .p { inset-inline-start: 66px; width: 450px; }
  .s13 .pr { position: absolute; top: 101px; inset-inline-start: 726px; margin: 0; font-size: 30px; line-height: 36px; font-weight: 700; color: var(--accent); }
  .s13 .ic { inset-inline-start: 718px; width: 46px; height: 48px; }
  .s13 .lb { inset-inline-start: 791px; }
  .s13 .p.r { inset-inline-start: 791px; width: 400px; }

  /* 14 تكامل تقنية المعلومات والأنظمة */
  .s14 .nb { position: absolute; inset-inline-start: 54px; width: 160px; height: 139px; display: grid; place-items: center; }
  .s14 .nb b { font-size: 82px; line-height: 1; font-weight: 800; background: linear-gradient(#6E6E6E, #262626); -webkit-background-clip: text; background-clip: text; color: transparent; }
  .s14 .nb.on { background: linear-gradient(to top right, #3D5AFF, #161769); }
  html[dir="rtl"] .s14 .nb.on { background: linear-gradient(to top left, #3D5AFF, #161769); }
  .s14 .nb.on b { background: linear-gradient(#A3AAF0, #4A5BD8); -webkit-background-clip: text; background-clip: text; color: transparent; }
  .s14 .pn { position: absolute; inset-inline-start: 214px; width: 445px; height: 139px; background: var(--light); }
  .s14 .pn h3 { position: absolute; top: 28px; inset-inline-start: 31px; margin: 0; font-size: 22px; line-height: 28px; font-weight: 700; color: #000; white-space: nowrap; }
  .s14 .pn p { position: absolute; top: 68px; inset-inline-start: 31px; width: 395px; }
  .s14 .bar { top: 86px; inset-inline-start: 719px; width: 15px; height: 139px; }
  .s14 .hd { inset-inline-start: 758px; }
  .s14 .num { top: 356px; inset-inline-start: 758px; font-size: 72px; }
  .s14 .bl { position: absolute; top: 447px; inset-inline-start: 757px; margin: 0; font-size: 19.5px; line-height: 26px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s14 .p1 { top: 490px; inset-inline-start: 757px; width: 470px; }
  .s14 .p1 + .p1 { top: 592px; }

  /* 15 ملخص النقاط الرئيسية */
  .s15 .ln { top: 117px; inset-inline-start: 700px; width: 413px; }
  .s15 .dots { top: 106px; inset-inline-start: 1144px; }
  .s15 .dkb { position: absolute; top: 477px; inset-inline-start: 0; width: 1280px; height: 243px; }
  .s15 .big { position: absolute; top: 263px; inset-inline-start: 53px; width: 472px; height: 276px; color: #fff; }
  .s15 .big b { position: absolute; top: 48px; inset-inline-start: 63px; font-size: 107px; line-height: 110px; font-weight: 700; white-space: nowrap; }
  .s15 .big p { position: absolute; top: 179px; inset-inline-start: 63px; width: 360px; margin: 0; font-size: 18px; line-height: 26px; letter-spacing: .2px; color: rgb(255 255 255 / .8); }
  html[lang="ar"] .s15 .big p { letter-spacing: 0; }
  .s15 .lt { position: absolute; top: 263px; inset-inline-start: 525px; width: 702px; height: 276px; background: var(--light); }
  .s15 .h3 { top: 300px; font-size: 22px; color: #000; }
  .s15 .num { top: 364px; font-size: 72px; color: var(--ink); line-height: 80px; }
  .s15 .p { top: 458px; width: 240px; }
  .s15 .vl { top: 302px; inset-inline-start: 877px; height: 209px; }
  .s15 .fw { position: absolute; top: 585px; margin: 0; font-size: 24px; line-height: 32px; color: #fff; }
  .s15 .arw { top: 586px; width: 66px; height: 64px; }

  /* 16 الخطوات التالية */
  .s16 .ph { top: 0; inset-inline-end: 0; width: 426px; height: 720px; }
  .s16 .ln { top: 125px; inset-inline-start: 544px; width: 154px; }
  .s16 .dots { top: 114px; inset-inline-start: 730px; }
  .s16 .rows { position: absolute; top: 240px; inset-inline-start: 53px; width: 728px; border-top: 1px solid #CFCFCF; }
  .s16 .row { display: flex; align-items: center; height: 84.4px; border-bottom: 1px solid #CFCFCF; }
  .s16 .row b { flex: none; width: 325px; padding-inline-start: 12px; font-size: 20px; color: var(--ink); white-space: nowrap; }
  .s16 .row .pp { width: 400px; }

  /* 17 الختام */
  .s17 .logo { top: 72px; inset-inline-start: 129px; }
  .s17 .logo-t { top: 74px; inset-inline-start: 190px; }
  .s17 .ln { top: 95px; inset-inline-start: 596px; width: 437px; }
  .s17 .dots { top: 84px; inset-inline-start: 1082px; }
  .s17 .dkr { position: absolute; top: 318px; inset-inline-start: 869px; width: 411px; height: 402px; }
  .s17 .sq { position: absolute; top: 198px; inset-inline-start: 927px; width: 353px; height: 456px; }
  .s17 .co { position: absolute; top: 250px; inset-inline-start: 139px; margin: 0; font-size: 25px; line-height: 30px; color: var(--accent); white-space: nowrap; }
  .s17 .ct { position: absolute; top: 304px; inset-inline-start: 132px; margin: 0; font-size: 74px; line-height: 88px; font-weight: 400; color: #000; white-space: nowrap; }
  html[lang="ar"] .s17 .ct { font-weight: 500; }
  .s17 .ic { top: 576px; width: 32px; height: 32px; }
  .s17 .p1 { top: 618px; inset-inline-start: 132px; width: 175px; }
  .s17 .p2 { top: 618px; inset-inline-start: 403px; }"""

# ---------- أيقونات خطية (تتبع currentColor) ----------
def ic(body, sw=1.6, vb='0 0 24 24'):
    return '<svg viewBox="%s" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (vb, sw, body)

ICONS = {
    'coin': ic('<circle cx="12" cy="12" r="10"/><path d="M12 5.5a6.5 6.5 0 1 1-6.5 6.5"/><rect x="9.6" y="9.6" width="4.8" height="4.8" rx="1"/>'),
    'knight': ic('<path d="M7 20h11"/><path d="M8 18h9"/><path d="M9 18c0-3 2.5-4.5 2.5-7l-3 1.5-2-2L10 6l.5-2 1.6 1.4C16 5.5 18 9 17 18"/><circle cx="11.6" cy="7.8" r=".5" fill="currentColor"/>'),
    'bag': ic('<path d="M13 6h4l-1.2-3h-1.6z"/><path d="M14.6 6c4 1.5 6.6 5.6 6 9.5-.4 2.6-2.6 3.5-5.6 3.5-1.7 0-3-.2-3.8-.8"/><ellipse cx="6.5" cy="13.5" rx="3.5" ry="1.6"/><path d="M3 13.5v2.5c0 .9 1.6 1.6 3.5 1.6S10 16.9 10 16v-2.5"/><path d="M3 16.5v2.5c0 .9 1.6 1.6 3.5 1.6S10 19.9 10 19v-2.5"/>'),
    'case': ic('<rect x="3" y="7" width="18" height="13" rx="1.5"/><path d="M9 7V5h6v2"/><path d="M3 12h18"/><path d="M10.5 12v2h3v-2"/>'),
    'chart': ic('<path d="M3 3v18h18"/><path d="M6.5 15l3.5-4.5 3 3L18 7l1.5 2"/>'),
    'userp': ic('<circle cx="10" cy="7.5" r="4"/><path d="M3 21v-1.5c0-3 2.7-5.5 6-5.5h2"/><circle cx="17" cy="17.5" r="3.6"/><path d="M17 15.8v3.4M15.3 17.5h3.4"/>'),
    'mega': ic('<path d="M3 9.5h3.5L16 5v13l-9.5-4.5H3z"/><path d="M6 13.5l1.2 5h2.6l-1-4.3"/><path d="M19 8.5a4 4 0 0 1 0 6"/>', 1.9),
    'ad': ic('<rect x="2.5" y="3.5" width="19" height="17" rx="2.5"/><path d="M15.5 6.5h0M17.5 6.5h0M19.5 6.5h0" stroke-width="1.4"/><path d="M6.2 16l2.3-6.3 2.3 6.3M7 14.2h3"/><path d="M13 9.7h1.8c1.8 0 3 1.3 3 3.15S16.6 16 14.8 16H13z"/>', 1.6),
    'thumb': ic('<rect x="2.5" y="11" width="3.5" height="9.5" rx="1"/><path d="M6 12l4-7c1.4-.5 2.6.5 2.2 2l-1 3.5h7.3c1.2 0 2 1.1 1.7 2.2l-1.7 6.6c-.3 1-1.1 1.6-2.1 1.6H6"/>', 1.9),
    'bars': ic('<rect x="2.5" y="4" width="3.5" height="16" rx="1.6"/><rect x="10.2" y="11" width="3.5" height="9" rx="1.6"/><rect x="17.9" y="11" width="3.5" height="9" rx="1.6"/>', 1.6),
    'nodes': ic('<circle cx="4" cy="17" r="2.3"/><circle cx="10" cy="7" r="2.3"/><circle cx="15" cy="16" r="2.3"/><circle cx="21" cy="6" r="2.3"/><path d="M5.2 15l3.6-6M11.2 9l2.6 5M16.2 14l3.6-6"/>', 1.6),
    'link': ic('<path d="M8.5 3.5l-3 3a3 3 0 0 0 0 4.2l2 2"/><path d="M8.5 3.5a3 3 0 0 1 4.2 0l2 2a3 3 0 0 1 0 4.2"/><path d="M15.5 20.5l3-3a3 3 0 0 0 0-4.2l-2-2"/><path d="M15.5 20.5a3 3 0 0 1-4.2 0l-2-2a3 3 0 0 1 0-4.2"/><path d="M9.5 9.5l5 5"/>', 2),
    'cross': ic('<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="2.6"/><path d="M12 1.5v4M12 18.5v4M1.5 12h4M18.5 12h4"/>', 2),
    'hand': ic('<path d="M2.5 5.5h17a2 2 0 0 1 0 4h-11"/><path d="M2.5 5.5v4h6"/><path d="M8.5 9.5l-1.5 4"/><circle cx="10" cy="14" r="2.5"/><path d="M12 12.5l1.8-3"/>', 2),
    'gauge': ic('<path d="M3.5 18a8.5 8.5 0 1 1 17 0"/><path d="M8 8.5l4 7.5"/><path d="M8 8.5l1.2 6.5a1.6 1.6 0 0 0 2.8.8"/>', 2),
    'shield': ic('<path d="M12 2.5l8 3v6c0 5-3.4 8.6-8 10-4.6-1.4-8-5-8-10v-6z"/><path d="M8.3 12l2.6 2.6 4.8-5"/>', 1.7),
    'align': ic('<rect x="3" y="3" width="11" height="5" rx=".8"/><rect x="6" y="9.5" width="15" height="5" rx=".8"/><rect x="3" y="16" width="11" height="5" rx=".8"/><path d="M3 8v8"/>', 1.7),
    'target': ic('<circle cx="11" cy="12" r="9"/><circle cx="11" cy="12" r="5.8"/><circle cx="11" cy="12" r="2.6"/><path d="M11 12h11M19 9.5l3 2.5-3 2.5"/>', 1.7),
    'mail': ic('<path d="M3 4h10v8H3z"/><path d="M3 4l5 4 5-4"/><path d="M13 7h4a4 4 0 0 1 4 4v3H11"/><path d="M13 14v8h3v-8"/><path d="M17 7v3"/>', 1.7),
    'phone': ic('<path d="M6.5 3.5l3 3.5-2 2.3c1 2.6 3.2 4.8 5.8 5.8l2.3-2 3.5 3-1.8 2.8C11 18.6 5.4 13 4 6.5z"/><path d="M14 2.5l-1 3M17.5 4l-2.5 2.5M19 7.5l-3 1"/>', 1.6),
}


def I(name, cls='ic', style=''):
    return '<div class="%s"%s>%s</div>' % (cls, (' style="%s"' % style) if style else '', ICONS[name])


LOGO = ('<svg class="logo" viewBox="0 0 42 46" aria-hidden="true"><path d="M9 6.5C16 3 26 2.5 34 6c3.6 1.6 4.6 5 4.2 9.5-.5 7.5-1.8 15.5-5.8 21.5-2.5 3.6-6.5 4.8-11 4.6-5-.2-10.8-1.5-14.5-4.8C3.6 34.4 3 30 3.1 24.5 3.3 17 4.2 9 9 6.5z" '
        'fill="none" stroke="currentColor" stroke-width="7" stroke-linejoin="round"/></svg>')
DOTS = '<div class="dots" aria-hidden="true"><i></i><i></i><i></i></div>'

# سهم متدرّج (يتلاشى من جهة البداية) يُعكس في العربية
def arrow(cls_style, gid):
    return ('<svg class="arw" style="%s" viewBox="0 0 65 64" aria-hidden="true"><polygon points="0,17 34,17 34,0 65,32 34,64 34,47 0,47" fill="url(#%s)"/></svg>' % (cls_style, gid))


def hd(t, s, style=''):
    return '<div class="hd%s"><h1 class="tt">§%s§</h1><p class="sub">§%s§</p></div>' % (style, t, s)


# ---------- الشرائح ----------
S1 = ('\n    <img class="ph" src="' + A + 'cover.jpg" alt="§ALT1§">'
      '\n    ' + LOGO + '<p class="logo-t">§LOGO1§<br>§LOGO2§</p>'
      '\n    <div class="bar w" aria-hidden="true"></div>'
      '\n    <h1 class="ct">§C1§<br>§C2§</h1><p class="pt">§C3§</p>'
      '\n    <p class="p p1">§C4§</p><p class="p p2">§C5§</p>'
      '\n    <div class="ln"></div>' + DOTS + '\n  ')

S2 = ('\n    <div class="nv"></div><div class="fill"></div>'
      '\n    <img class="ph" src="' + A + 'meeting.jpg" alt="§ALT2§">'
      '\n    <div class="bar dk" aria-hidden="true"></div>' + hd('ES_T', 'SUB') +
      '\n    <h3 class="h3">§KTR§</h3><p class="p p1">§S2P§</p>'
      '\n    <div class="vl" style="inset-inline-start:411px"></div><div class="vl" style="inset-inline-start:781px"></div>'
      '\n    ' + I('coin', style='inset-inline-start:68px') + I('knight', style='inset-inline-start:496px') + I('bag', style='inset-inline-start:891px') +
      '\n    <p class="num" style="inset-inline-start:63px">§S2N1§</p><p class="num" style="inset-inline-start:492px">§S2N2§</p><p class="num" style="inset-inline-start:888px">§S2N3§</p>'
      '\n    <p class="lb" style="inset-inline-start:66px">§S2L1§</p><p class="lb" style="inset-inline-start:494px">§S2L2§</p><p class="lb" style="inset-inline-start:891px">§S2L3§</p>\n  ')

def co(x, cls, n):
    return '<div class="co %s" style="inset-inline-start:%dpx"><h3>§CO%d§</h3><p>§COP§</p></div>' % (cls, x, n)

def stat3(x, icon, n):
    return (I(icon, style='inset-inline-start:%dpx' % (x + 1)) + '<p class="num" style="inset-inline-start:%dpx">§S3N%d§</p>' % (x - 2, n)
            + '<p class="lb" style="inset-inline-start:%dpx">§S3L%d§</p><p class="p p2" style="inset-inline-start:%dpx">§S3P§</p>' % (x, n, x))

S3 = ('\n    <img class="ph" src="' + A + 'building.jpg" alt="§ALT3§"><div class="fill"></div>'
      '\n    ' + co(432, 'gbp', 1) + co(846, 'gdk', 2) + hd('AB_T', 'SUB') +
      '\n    <p class="p p1">§S3P1§</p>'
      '\n    ' + stat3(507, 'case', 1) + '\n    ' + stat3(778, 'chart', 2) + '\n    ' + stat3(1048, 'userp', 3) + '\n  ')

def bx(top, x, cls, icon, n):
    return '<div class="bx %s" style="top:%dpx;inset-inline-start:%dpx">%s<h3>§R%d§</h3><p>§RP§</p></div>' % (cls, top, x, I(icon), n)

S4 = ('\n    <div class="fill"></div>'
      '\n    ' + bx(82, 71, 'gdk', 'mega', 1) + bx(370, 70, 'gbp', 'ad', 2) + bx(370, 649, 'l', 'thumb', 3) +
      '\n    <div class="bar w" aria-hidden="true"></div>' + hd('SR_T', 'SUB') + '<p class="p p1">§S4P§</p>\n  ')

def kp(x, n):
    return '<div class="kp" style="inset-inline-start:%dpx"><b>§K%d§</b><span>§KL%d§</span></div>' % (x, n, n)

S5 = ('\n    <div class="bar" aria-hidden="true"></div>' + hd('MA_T', 'SUB') +
      '\n    ' + kp(530, 1) + kp(785, 2) + kp(1034, 3) + '<div class="fill"></div>'
      '\n    <table class="tb"><colgroup><col style="width:295px"><col style="width:295px"><col style="width:295px"><col></colgroup>'
      '<thead><tr><th></th><th>§TH1§</th><th>§TH2§</th><th>§TH3§</th></tr></thead><tbody>'
      '<tr><td class="b">§CA§</td><td>§HI§</td><td>§MD§</td><td>§HI§</td></tr>'
      '<tr><td class="b">§CB§</td><td>§MD§</td><td>§HI§</td><td>§HI§</td></tr>'
      '<tr><td class="b">§CP1§</td><td>§HI§</td><td>§MD§</td><td>§MD§</td></tr>'
      '<tr><td class="b">§CP2§</td><td>§MD§</td><td>§MD§</td><td>§MD§</td></tr></tbody></table>'
      '\n    <p class="p p1">§S5P§</p>\n  ')

S6 = ('\n    <div class="fill"></div>' + hd('FO_T', 'SUB') + '<p class="p p1">§S6P§</p>'
      '\n    ' + I('bars', style='inset-inline-start:66px') + I('nodes', style='inset-inline-start:318px') +
      '\n    <p class="num" style="inset-inline-start:64px">§S6N1§</p><p class="num" style="inset-inline-start:318px">§S6N2§</p>'
      '\n    <p class="lb" style="inset-inline-start:66px">§S6L1§</p><p class="lb" style="inset-inline-start:320px">§S6L2§</p>'
      '\n    <svg class="chart" id="c6" viewBox="0 0 660 600" aria-hidden="true"></svg><div class="lg" id="lg6"></div>\n  ')

def kb(top, n):
    return ('<div class="kb" style="top:%dpx">§DV%d§</div><div class="kt" style="top:%dpx"><h3>§DH%d§</h3><p>§DP§</p></div>'
            % (top, n, top + 20, n))

S7 = ('\n    <div class="nvp"></div><div class="dks"></div>'
      '\n    ' + kb(55, 1) + kb(211, 2) + kb(367, 3) + kb(523, 4) + hd('DS_T', 'SUB') +
      '\n    <p class="p p1">§S7P1§</p><p class="p p1">§S7P2§</p><div class="btn">§RM§</div>'
      '\n    <div class="ln"></div>' + DOTS + '\n  ')

CIRCLES = ('<svg class="cir mir" viewBox="144 255 993 234" aria-hidden="true">'
           '<circle cx="956.5" cy="434.5" r="179.5" fill="url(#gcir)"/><circle cx="639.5" cy="434.5" r="179.5" fill="url(#gcir)"/>'
           '<circle cx="323.5" cy="434.5" r="179.5" fill="url(#gcir)"/></svg>')

def cv(cx, n):
    return '<div class="cv" style="inset-inline-start:%dpx"><b>§SV%d§</b><span>§SC%d§</span></div>' % (cx - 160, n, n)

def tl(x, n):
    return '<div class="tl" style="inset-inline-start:%dpx"><b>§Q%d§</b><span>§QS%d§</span></div>' % (x, n, n)

S8 = ('\n    <div class="fill"></div>' + hd('SY_T', 'SUB', ' c') +
      '\n    ' + CIRCLES + cv(323.5, 1) + cv(639.5, 2) + cv(956.5, 3) +
      '\n    <div class="wh"></div><svg class="fl" viewBox="0 0 1280 85" preserveAspectRatio="none" aria-hidden="true"><polygon points="69,0 1211,0 1272,85 8,85" fill="url(#gfl)"/></svg>'
      '\n    ' + tl(130, 1) + arrow('inset-inline-start:296px', 'gar') + tl(405, 2) + arrow('inset-inline-start:596px', 'gar') + tl(705, 3) + arrow('inset-inline-start:881px', 'gar') + tl(992, 4) + '\n  ')

def col9(x, icon, n):
    return (I(icon, style='inset-inline-start:%dpx' % (x - 4)) + '<p class="rg" style="inset-inline-start:%dpx">§IR%d§</p>' % (x, n)
            + '<h3 class="h3" style="inset-inline-start:%dpx">§IH%d§</h3><p class="p" style="inset-inline-start:%dpx">§IP§</p>' % (x, n, x))

S9 = ('\n    ' + DOTS + '<div class="ln"></div><div class="bar" aria-hidden="true"></div>' + hd('IP_T', 'SUB') +
      '\n    <div class="vl" style="inset-inline-start:339px"></div><div class="vl" style="inset-inline-start:652px"></div><div class="vl" style="inset-inline-start:965px"></div>'
      '\n    ' + col9(80, 'link', 1) + '\n    ' + col9(393, 'cross', 2) + '\n    ' + col9(707, 'hand', 3) + '\n    ' + col9(1020, 'gauge', 4) +
      '\n    <div class="band"></div><p class="bt"><b>§IB1§</b>§IB2§</p>\n  ')

S10 = ('\n    <div class="bar" aria-hidden="true"></div>' + hd('RA_T', 'SUB') + '<div class="ln"></div>' + DOTS +
       '\n    <p class="p p1">§S10P§</p><div class="dkb gdk"></div>'
       '\n    <table class="tb"><colgroup><col style="width:393px"><col style="width:233px"><col></colgroup>'
       '<thead><tr><th>§RH1§</th><th>§RH2§</th><th>§RH3§</th></tr></thead><tbody>'
       '<tr><td>§RR1§</td><td class="hi">§HI2§</td><td>§RM1§</td></tr>'
       '<tr><td>§RR2§</td><td class="hi">§HI2§</td><td>§RM2§</td></tr>'
       '<tr><td>§RR3§</td><td class="md">§MD2§</td><td>§RM3§</td></tr>'
       '<tr><td>§RR4§</td><td class="md">§MD2§</td><td>§RM4§</td></tr>'
       '<tr><td>§RR5§</td><td class="md">§MD2§</td><td>§RM1§</td></tr></tbody></table>'
       '\n    ' + I('shield', 'shd') + '<p class="qt">§RQ§</p>\n  ')

def cd(x, n):
    return '<div class="cd" style="inset-inline-start:%dpx"><span class="n" aria-hidden="true">0%d</span><h3>§LH%d§</h3><p class="p">§IP§</p></div>' % (x, n, n)

S11 = ('\n    ' + hd('LR_T', 'SUB') + I('nodes') + '<h3 class="h3">§KTR§</h3><p class="p p1">§S2P§</p>'
       '\n    <div class="blu"></div>' + cd(42, 1) + cd(345, 2) + cd(648, 3) + cd(951, 4) + '\n  ')

def fw(x, k):
    return '<p class="fw" style="inset-inline-start:%dpx">§%s§</p>' % (x, k)

S12 = ('\n    <div class="fill"></div><div class="bar" aria-hidden="true"></div>' + hd('CP_T', 'SUB') + '<div class="ln"></div>' + DOTS +
       '\n    <table class="tb"><colgroup><col style="width:233px"><col style="width:357px"><col style="width:295px"><col></colgroup>'
       '<thead><tr><th>§CH1§</th><th>§CH2§</th><th>§CH3§</th><th>§CH4§</th></tr></thead><tbody>'
       '<tr><td>§CA1§</td><td>§CM1§</td><td>§CC1§</td><td>§CT1§</td></tr>'
       '<tr><td>§CA2§</td><td>§CM2§</td><td>§CC2§</td><td>§CT2§</td></tr>'
       '<tr><td>§CA3§</td><td>§CM3§</td><td>§CC3§</td><td>§CT3§</td></tr>'
       '<tr><td>§CA4§</td><td>§CM4§</td><td>§CC4§</td><td>§CT4§</td></tr></tbody></table>'
       '\n    <div class="dkb gdk"></div>' + fw(65, 'F1') + arrow('inset-inline-start:183px;width:40px;height:38px', 'gal') + fw(246, 'F2')
       + arrow('inset-inline-start:365px;width:40px;height:38px', 'gal') + fw(426, 'F3') + arrow('inset-inline-start:545px;width:40px;height:38px', 'gal') + fw(606, 'F4') +
       '\n    <div class="vl"></div><p class="p p1">§S12P§</p>\n  ')

def pr(top, icon, n):
    return (I(icon, style='top:%dpx' % top) + '<p class="lb" style="top:%dpx">§PR%d§</p><p class="p r" style="top:%dpx">§PRP§</p>' % (top + 4, n, top + 44))

S13 = ('\n    <div class="fill"></div>' + hd('HR_T', 'SUB') +
       '\n    <p class="num" style="top:300px">§HN1§</p><p class="p" style="top:395px">§HP§</p>'
       '<p class="num" style="top:508px">§HN2§</p><p class="p" style="top:603px">§HP§</p>'
       '\n    <p class="pr">§PRT§</p>' + pr(193, 'shield', 1) + pr(364, 'align', 2) + pr(535, 'target', 3) + '\n  ')

def it14(top, n, on=False):
    return ('<div class="nb %s" style="top:%dpx" aria-hidden="true"><b>0%d</b></div><div class="pn" style="top:%dpx"><h3>§ST%d§</h3><p class="p">§S14P§</p></div>'
            % ('gbp on' if on else 'gdk', top, n, top, n)).replace('gbp on', 'on')

S14 = ('\n    ' + it14(53, 1) + it14(211, 2) + it14(370, 3, True) + it14(528, 4) +
       '\n    <div class="bar" aria-hidden="true"></div>' + hd('IT_T', 'SUB') +
       '\n    <p class="num">§S14N§</p><p class="bl">§S14B§</p><p class="p p1">§S14P1§</p><p class="p p1">§S14P2§</p>\n  ')

S15 = ('\n    ' + hd('SK_T', 'SUB') + '<div class="ln"></div>' + DOTS + '<div class="dkb gdk"></div>'
       '\n    <div class="big gbp"><b>§S15N§</b><p>§S15P§</p></div><div class="lt"></div>'
       '\n    <h3 class="h3" style="inset-inline-start:583px">§SP1§</h3><p class="num" style="inset-inline-start:580px">§SN1§</p><p class="p" style="inset-inline-start:583px">§DP§</p>'
       '\n    <div class="vl"></div>'
       '\n    <h3 class="h3" style="inset-inline-start:929px">§SP2§</h3><p class="num" style="inset-inline-start:932px">§SN2§</p><p class="p" style="inset-inline-start:929px">§DP§</p>'
       '\n    ' + fw(116, 'V1') + arrow('inset-inline-start:296px', 'gaw') + fw(408, 'V2') + arrow('inset-inline-start:604px', 'gaw') + fw(715, 'V3') + arrow('inset-inline-start:926px', 'gaw') + fw(1039, 'V4') + '\n  ')

def row16(n):
    return '<div class="row"><b>§NS%d§</b><p class="pp">§NP%d§</p></div>' % (n, n)

S16 = ('\n    <img class="ph" src="' + A + 'discussion.jpg" alt="§ALT16§">'
       '\n    <div class="bar" aria-hidden="true"></div>' + hd('NS_T', 'SUB') + '<div class="ln"></div>' + DOTS +
       '\n    <div class="rows">' + ''.join(row16(n) for n in range(1, 6)) + '</div>\n  ')

S17 = ('\n    ' + LOGO + '<p class="logo-t">§LOGO1§<br>§LOGO2§</p><div class="ln"></div>' + DOTS +
       '\n    <div class="dkr gdk"></div><div class="sq gbp"></div>'
       '\n    <p class="co">§E1§</p><h1 class="ct">§E2§<br>§E3§</h1>'
       '\n    ' + I('mail', style='inset-inline-start:129px') + I('phone', style='inset-inline-start:401px') +
       '\n    <p class="p p1">§E4§</p><p class="p p2"><bdi dir="ltr">+1 (234) 567 8901</bdi></p>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17]

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="gcir" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#47087A"/><stop offset=".55" stop-color="#4040C8"/><stop offset="1" stop-color="#3C59FF"/></linearGradient>'
               '<linearGradient id="gfl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C2C4CE"/><stop offset="1" stop-color="#F0F2FD"/></linearGradient>'
               '<linearGradient id="gar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E4DDF0" stop-opacity="0"/><stop offset=".45" stop-color="#A08CC4"/><stop offset="1" stop-color="#25257A"/></linearGradient>'
               '<linearGradient id="gal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2A2230" stop-opacity="0"/><stop offset=".4" stop-color="#5A4C66"/><stop offset="1" stop-color="#DCD6E2"/></linearGradient>'
               '<linearGradient id="gaw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1A1820" stop-opacity="0"/><stop offset=".45" stop-color="#5A5260"/><stop offset="1" stop-color="#EFEAF2"/></linearGradient>'
               '</defs>')

JSON_BLOCKS = {
    'chart-data': {
        'ar': {'labels': ['2024', '2025', '2026', '2027', '2028'], 'max': 700, 'step': 100,
               'series': [{'name': 'الإيرادات', 'color': '#3D5AFF', 'values': [480, 515, 550, 594, 645]},
                          {'name': 'الأرباح التشغيلية', 'color': '#161769', 'values': [72, 80, 88, 101, 116]}]},
        'en': {'labels': ['2024', '2025', '2026', '2027', '2028'], 'max': 700, 'step': 100,
               'series': [{'name': 'Revenue', 'color': '#3D5AFF', 'values': [480, 515, 550, 594, 645]},
                          {'name': 'EBITDA', 'color': '#161769', 'values': [72, 80, 88, 101, 116]}]},
    },
}

EXTRA_SCRIPT = r"""  // رسم الأعمدة المجمّعة (الشريحة 6) من كتلة chart-data؛ الفئة الأولى والمحور في جهة البداية
  (function () {
    var d = JSON.parse(document.getElementById('chart-data').textContent), svg = document.getElementById('c6');
    var W = 660, px0 = 61, px1 = 635, y0 = 541, y1 = 26, unit = (y0 - y1) / d.max, n = d.labels.length, step = (px1 - px0) / n, bw = 44, s = '';
    function fx(x) { return RTL ? W - x : x; }
    for (var v = 0; v <= d.max; v += d.step) {
      var y = y0 - v * unit;
      if (v > 0) s += '<line x1="' + fx(px0) + '" x2="' + fx(px1) + '" y1="' + y + '" y2="' + y + '" stroke="#D5D9EA" stroke-width="1" stroke-dasharray="6 4"/>';
      s += '<text x="' + fx(px0 - 18) + '" y="' + (y + 6) + '" text-anchor="end" direction="ltr" style="text-anchor:' + (RTL ? 'start' : 'end') + '">' + v + '</text>';
    }
    s += '<line x1="' + fx(px0) + '" x2="' + fx(px1) + '" y1="' + y0 + '" y2="' + y0 + '" stroke="#D0D3E0" stroke-width="1"/>';
    for (var i = 0; i < n; i++) {
      var c = px0 + step * (i + .5), m = d.series.length;
      for (var k = 0; k < m; k++) {
        var val = d.series[k].values[i], x = c - m * bw / 2 + k * bw, h = val * unit;
        s += '<rect x="' + (RTL ? W - x - bw : x) + '" y="' + (y0 - h) + '" width="' + bw + '" height="' + h + '" fill="' + d.series[k].color + '"/>';
      }
      s += '<text x="' + fx(c) + '" y="' + (y0 + 34) + '" text-anchor="middle">' + d.labels[i] + '</text>';
    }
    svg.innerHTML = s;
    document.getElementById('lg6').innerHTML = d.series.map(function (r) { return '<span><i style="background:' + r.color + '"></i>' + r.name + '</span>'; }).join('');
  })();"""

# ---------- النصوص ----------
SAMPLE = [('This is a sample text.', 'هذا نص توضيحي.'), ('Add your desired text here.', 'أضف النص المطلوب هنا.'), ('Add text here.', 'أضف النص هنا.'),
          ('Add your text here.', 'أضف نصك هنا.'), ('Add your text here', 'أضف نصك هنا')]

def ar(s):
    for e, a in SAMPLE:
        s = s.replace(e, a)
    return s

EN_TXT = {
    'C4': 'This is a sample text. Add text here. Add your desired text here. Add your desired text here. This is a sample text.',
    'S2P': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. This is a sample text.',
    'COP': 'This is a sample text. Add your desired text here. Add text here. This is a sample text.',
    'S3P1': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add text here.',
    'S3P': 'This is a sample text. Add your text here.',
    'RP': 'This is a sample text. Add your desired text here. Add text here. This is a sample text.',
    'S4P': 'This is a sample text. Add your desired text here. Add text here. This is a sample text.',
    'S5P': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here. Add text here.',
    'S6P': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here. Add text here.',
    'DP': 'This is a sample text. Add your desired text here.',
    'S7P1': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here. Add text here.',
    'S7P2': 'This is a sample text. Add your desired text here. Add text here. This is a sample text.',
    'IP': 'This is a sample text. Add your desired text here. Add text here.',
    'S10P': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here.',
    'S12P': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text.',
    'HP': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here.',
    'PRP': 'This is a sample text. Add your text here. This is a sample text. Add your desired text here. Add your text here This is a sample text.',
    'S14P': 'This is a sample text. Add your desired text here. Add text here. This is a sample text.',
    'S14P1': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here.  Add your desired text here. This is a sample text.',
    'S14P2': 'Add text here. Add your desired text here. Add your desired text here. This is a sample text.',
    'S15P': 'This is a sample text. Add your desired text here. Add your text here.',
    'NP1': 'This is a sample text. Add your text here.<br>Add your desired text here.',
    'NP2': 'Add text here. This is a sample text. Add your text here. Add your desired text here.',
    'NP3': 'Add your text here. Add your desired text here. Add text here.',
    'NP4': 'Add your desired text here. This is a sample text. Add your desired text here.',
    'NP5': 'Add text here. This is a sample text. Add your text here. Add your desired text here.',
}

STR = {
    'en': dict(EN_TXT, **{
        'ALT1': 'Corner of a dark building with blue lit windows', 'ALT2': 'Business team meeting in an office overlooking the city',
        'ALT3': 'Modern office building on a street', 'ALT16': 'Two colleagues discussing at a meeting table',
        'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE', 'C1': 'Merger &amp;', 'C2': 'Acquisition', 'C3': 'PRESENTATION TEMPLATE', 'C5': 'Add date here',
        'SUB': 'Add subheading here', 'ES_T': 'Executive Summary', 'KTR': 'Key Transaction Rationale',
        'S2N1': '$420M', 'S2N2': 'High', 'S2N3': '$68M', 'S2L1': 'Transaction', 'S2L2': 'Strategic Fit', 'S2L3': 'Value Creation',
        'CO1': 'Company A', 'CO2': 'Company B', 'AB_T': 'About Us',
        'S3N1': '2,400+', 'S3N2': '$620M', 'S3N3': '34K+', 'S3L1': 'Employees', 'S3L2': 'Revenue', 'S3L3': 'Customers',
        'R1': 'Expand Market Reach', 'R2': 'Enhance Capabilities', 'R3': 'Accelerate Growth', 'SR_T': 'Strategic<br>Rationale',
        'MA_T': 'Market Analysis', 'K1': '$12.4B', 'K2': '+8.6%', 'K3': '42%', 'KL1': 'Market Size', 'KL2': 'Growth Rate', 'KL3': 'Market Share',
        'TH1': 'Scale', 'TH2': 'Growth', 'TH3': 'Capability', 'CA': 'Company  A', 'CB': 'Company  B', 'CP1': 'Competitor  1', 'CP2': 'Competitor  2',
        'HI': 'High', 'MD': 'Medium',
        'FO_T': 'Financial<br>Overview', 'S6N1': '$645M', 'S6N2': '18.0%', 'S6L1': 'Projected Revenue', 'S6L2': 'EBITDA Margin',
        'DV1': '$850M', 'DV2': '1.8x', 'DV3': '12.4x', 'DV4': '42%', 'DH1': 'Transaction Value', 'DH2': 'Revenue Multiple', 'DH3': 'EBITDA Multiple', 'DH4': 'Premium',
        'DS_T': 'Deal Snapshot', 'RM': 'Read More',
        'SY_T': 'Synergy &amp; Value Creation', 'SV1': '$250M', 'SV2': '$120M', 'SV3': '$50M',
        'SC1': 'Cash Consideration', 'SC2': 'Equity Consideration', 'SC3': 'Deferred Consideration',
        'Q1': 'Q3 2030', 'Q2': 'Q4 2030', 'Q3': 'Q1 2031', 'Q4': 'Q2 2031', 'QS1': 'Sign', 'QS2': 'Approve', 'QS3': 'Close', 'QS4': 'Integrate',
        'IP_T': 'Integration Plan', 'IR1': '0–30 DAYS', 'IR2': '31–90 DAYS', 'IR3': '3–6 MONTHS', 'IR4': '6–12 MONTHS',
        'IH1': 'Stabilize', 'IH2': 'Align', 'IH3': 'Integrate', 'IH4': 'Optimize', 'IB1': '90%+', 'IB2': 'of priority integration initiatives completed.',
        'RA_T': 'Risk Analysis', 'RH1': 'Risk Area', 'RH2': 'Impact', 'RH3': 'Mitigation',
        'RR1': 'Customer Retention', 'RR2': 'Talent Attrition', 'RR3': 'System Integration', 'RR4': 'Regulatory Approval', 'RR5': 'Culture Alignment',
        'HI2': 'High', 'MD2': 'Medium', 'RM1': 'This is a sample text. Add text here.', 'RM2': 'Add your desired text here. This is a sample text.',
        'RM3': 'Add text here. Add your desired text here.', 'RM4': 'This is a sample text. Add your desired text here.',
        'RQ': 'Protect the core while transforming the combined business.',
        'LR_T': 'Legal &amp; Regulatory<br>Considerations', 'LH1': 'Due Diligence', 'LH2': 'Review', 'LH3': 'Documentation', 'LH4': 'Approvals',
        'CP_T': 'Communication Plan', 'CH1': 'Audience', 'CH2': 'Core Message', 'CH3': 'Channel', 'CH4': 'Timing',
        'CA1': 'Employees', 'CA2': 'Customers', 'CA3': 'Investors', 'CA4': 'Partners',
        'CM1': 'What changes &amp; why', 'CM2': 'Continuity &amp; benefits', 'CM3': 'Strategic &amp; financial value', 'CM4': 'Future opportunities',
        'CC1': 'Town Hall', 'CC2': 'Direct Outreach', 'CC3': 'Investor Briefing', 'CC4': 'Partner Updates',
        'CT1': 'Day 1', 'CT2': 'Day 1–7', 'CT3': 'Close', 'CT4': 'Week 1', 'F1': 'Inform', 'F2': 'Reassure', 'F3': 'Engage', 'F4': 'Align',
        'HR_T': 'Human Resources', 'HN1': '2,400+', 'HN2': '95%', 'PRT': '3 Priorities', 'PR1': 'Retain', 'PR2': 'Align', 'PR3': 'Engage',
        'ST1': 'Assess &amp; Align', 'ST2': 'Consolidate Platforms', 'ST3': 'Migrate &amp; Connect', 'ST4': 'Stabilize &amp; Optimize',
        'IT_T': 'IT &amp; Systems<br>Integration', 'S14N': '100%', 'S14B': 'Of critical systems assessed before migration',
        'SK_T': 'Summary of Key Points', 'S15N': '$420M', 'SP1': 'Synergy Potential', 'SP2': 'Revenue Growth', 'SN1': '$68M', 'SN2': '+17%',
        'V1': 'Cost<br>Efficiency', 'V2': 'Revenue<br>Expansion', 'V3': 'Margin<br>Improvement', 'V4': 'Enterprise<br>Value',
        'NS_T': 'Next Steps', 'NS1': 'Finalize Due Diligence', 'NS2': 'Secure Approvals', 'NS3': 'Execute Transaction', 'NS4': 'Launch Integration', 'NS5': 'Capture Synergies',
        'E1': 'Company A x Company B', 'E2': "Let's Create The", 'E3': 'Next Chapter.', 'E4': 'Insert your email here',
    }),
}

N = lambda s: '<bdi dir="ltr">%s</bdi>' % s
STR['ar'] = dict({k: ar(v) for k, v in EN_TXT.items()}, **{
    'ALT1': 'زاوية مبنى داكن بنوافذ مضاءة بالأزرق', 'ALT2': 'فريق أعمال في اجتماع بمكتب يطل على المدينة',
    'ALT3': 'مبنى مكاتب حديث على شارع', 'ALT16': 'زميلان يتناقشان على طاولة اجتماع',
    'LOGO1': 'شعار', 'LOGO2': 'شركتك هنا', 'C1': 'الاندماج', 'C2': 'والاستحواذ', 'C3': 'قالب عرض تقديمي', 'C5': 'أضف التاريخ هنا',
    'SUB': 'أضف عنوانًا فرعيًا هنا', 'ES_T': 'الملخص التنفيذي', 'KTR': 'المبررات الرئيسية للصفقة',
    'S2N1': N('$420M'), 'S2N2': 'عالية', 'S2N3': N('$68M'), 'S2L1': 'قيمة الصفقة', 'S2L2': 'الملاءمة الاستراتيجية', 'S2L3': 'خلق القيمة',
    'CO1': 'الشركة (أ)', 'CO2': 'الشركة (ب)', 'AB_T': 'من نحن',
    'S3N1': N('2,400+'), 'S3N2': N('$620M'), 'S3N3': N('34K+'), 'S3L1': 'موظف', 'S3L2': 'الإيرادات', 'S3L3': 'عميل',
    'R1': 'توسيع الانتشار في السوق', 'R2': 'تعزيز القدرات', 'R3': 'تسريع النمو', 'SR_T': 'المبررات<br>الاستراتيجية',
    'MA_T': 'تحليل السوق', 'K1': N('$12.4B'), 'K2': N('+8.6%'), 'K3': N('42%'), 'KL1': 'حجم السوق', 'KL2': 'معدل النمو', 'KL3': 'الحصة السوقية',
    'TH1': 'الحجم', 'TH2': 'النمو', 'TH3': 'القدرات', 'CA': 'الشركة (أ)', 'CB': 'الشركة (ب)', 'CP1': 'المنافس 1', 'CP2': 'المنافس 2',
    'HI': 'مرتفع', 'MD': 'متوسط',
    'FO_T': 'نظرة مالية<br>عامة', 'S6N1': N('$645M'), 'S6N2': N('18.0%'), 'S6L1': 'الإيرادات المتوقعة', 'S6L2': 'هامش الأرباح التشغيلية',
    'DV1': N('$850M'), 'DV2': N('1.8x'), 'DV3': N('12.4x'), 'DV4': N('42%'), 'DH1': 'قيمة الصفقة', 'DH2': 'مضاعف الإيرادات', 'DH3': 'مضاعف الأرباح التشغيلية', 'DH4': 'علاوة الاستحواذ',
    'DS_T': 'لمحة عن الصفقة', 'RM': 'اقرأ المزيد',
    'SY_T': 'التآزر وخلق القيمة', 'SV1': N('$250M'), 'SV2': N('$120M'), 'SV3': N('$50M'),
    'SC1': 'المقابل النقدي', 'SC2': 'المقابل بالأسهم', 'SC3': 'المقابل المؤجل',
    'Q1': 'الربع الثالث 2030', 'Q2': 'الربع الرابع 2030', 'Q3': 'الربع الأول 2031', 'Q4': 'الربع الثاني 2031',
    'QS1': 'التوقيع', 'QS2': 'الموافقة', 'QS3': 'الإغلاق', 'QS4': 'الدمج',
    'IP_T': 'خطة الدمج', 'IR1': N('0–30') + ' يومًا', 'IR2': N('31–90') + ' يومًا', 'IR3': N('3–6') + ' أشهر', 'IR4': N('6–12') + ' شهرًا',
    'IH1': 'التثبيت', 'IH2': 'المواءمة', 'IH3': 'الدمج', 'IH4': 'التحسين', 'IB1': N('90%+'), 'IB2': 'من مبادرات الدمج ذات الأولوية مكتملة.',
    'RA_T': 'تحليل المخاطر', 'RH1': 'مجال الخطر', 'RH2': 'الأثر', 'RH3': 'إجراءات التخفيف',
    'RR1': 'الاحتفاظ بالعملاء', 'RR2': 'تسرّب الكفاءات', 'RR3': 'تكامل الأنظمة', 'RR4': 'الموافقة التنظيمية', 'RR5': 'مواءمة الثقافة',
    'HI2': 'مرتفع', 'MD2': 'متوسط', 'RM1': 'هذا نص توضيحي. أضف النص هنا.', 'RM2': 'أضف النص المطلوب هنا. هذا نص توضيحي.',
    'RM3': 'أضف النص هنا. أضف النص المطلوب هنا.', 'RM4': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
    'RQ': 'احمِ جوهر الأعمال أثناء تحويل الكيان المدمج.',
    'LR_T': 'الاعتبارات القانونية<br>والتنظيمية', 'LH1': 'العناية الواجبة', 'LH2': 'المراجعة', 'LH3': 'التوثيق', 'LH4': 'الموافقات',
    'CP_T': 'خطة التواصل', 'CH1': 'الجمهور', 'CH2': 'الرسالة الأساسية', 'CH3': 'القناة', 'CH4': 'التوقيت',
    'CA1': 'الموظفون', 'CA2': 'العملاء', 'CA3': 'المستثمرون', 'CA4': 'الشركاء',
    'CM1': 'ما الذي يتغير ولماذا', 'CM2': 'الاستمرارية والمزايا', 'CM3': 'القيمة الاستراتيجية والمالية', 'CM4': 'الفرص المستقبلية',
    'CC1': 'لقاء مفتوح', 'CC2': 'تواصل مباشر', 'CC3': 'إحاطة المستثمرين', 'CC4': 'تحديثات الشركاء',
    'CT1': 'اليوم 1', 'CT2': 'اليوم ' + N('1–7'), 'CT3': 'عند الإغلاق', 'CT4': 'الأسبوع 1', 'F1': 'الإبلاغ', 'F2': 'الطمأنة', 'F3': 'الإشراك', 'F4': 'المواءمة',
    'HR_T': 'الموارد البشرية', 'HN1': N('2,400+'), 'HN2': N('95%'), 'PRT': '3 أولويات', 'PR1': 'الاحتفاظ', 'PR2': 'المواءمة', 'PR3': 'الإشراك',
    'ST1': 'التقييم والمواءمة', 'ST2': 'توحيد المنصات', 'ST3': 'الترحيل والربط', 'ST4': 'التثبيت والتحسين',
    'IT_T': 'تكامل تقنية المعلومات<br>والأنظمة', 'S14N': N('100%'), 'S14B': 'من الأنظمة الحرجة قُيّمت قبل الترحيل',
    'SK_T': 'ملخص النقاط الرئيسية', 'S15N': N('$420M'), 'SP1': 'إمكانات التآزر', 'SP2': 'نمو الإيرادات', 'SN1': N('$68M'), 'SN2': N('+17%'),
    'V1': 'كفاءة<br>التكاليف', 'V2': 'توسّع<br>الإيرادات', 'V3': 'تحسين<br>الهوامش', 'V4': 'قيمة<br>المنشأة',
    'NS_T': 'الخطوات التالية', 'NS1': 'إتمام العناية الواجبة', 'NS2': 'الحصول على الموافقات', 'NS3': 'تنفيذ الصفقة', 'NS4': 'إطلاق الدمج', 'NS5': 'تحقيق أوجه التآزر',
    'E1': 'الشركة (أ) × الشركة (ب)', 'E2': 'لنصنع معًا', 'E3': 'الفصل التالي.', 'E4': 'أدخل بريدك الإلكتروني هنا',
})

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'finance', 'icon': '🤝',
    'name': 'الاندماج والاستحواذ', 'nameEn': 'Merger & Acquisition',
    'description': 'سبع عشرة شريحة لصفقة اندماج واستحواذ: الملخص والسوق والمالية والتآزر والدمج والمخاطر والتواصل والخطوات التالية',
    'descriptionEn': '17 slides for an M&A deal: summary, market, financials, synergies, integration, risks, communication, next steps',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'من نحن', 'titleEn': 'About Us', 'needsData': True},
        {'title': 'المبررات الاستراتيجية', 'titleEn': 'Strategic Rationale'},
        {'title': 'تحليل السوق', 'titleEn': 'Market Analysis', 'needsData': True},
        {'title': 'نظرة مالية عامة', 'titleEn': 'Financial Overview', 'needsData': True},
        {'title': 'لمحة عن الصفقة', 'titleEn': 'Deal Snapshot', 'needsData': True},
        {'title': 'التآزر وخلق القيمة', 'titleEn': 'Synergy & Value Creation', 'needsData': True},
        {'title': 'خطة الدمج', 'titleEn': 'Integration Plan', 'needsData': True},
        {'title': 'تحليل المخاطر', 'titleEn': 'Risk Analysis'},
        {'title': 'الاعتبارات القانونية والتنظيمية', 'titleEn': 'Legal & Regulatory Considerations'},
        {'title': 'خطة التواصل', 'titleEn': 'Communication Plan'},
        {'title': 'الموارد البشرية', 'titleEn': 'Human Resources', 'needsData': True},
        {'title': 'تكامل تقنية المعلومات والأنظمة', 'titleEn': 'IT & Systems Integration', 'needsData': True},
        {'title': 'ملخص النقاط الرئيسية', 'titleEn': 'Summary of Key Points', 'needsData': True},
        {'title': 'الخطوات التالية', 'titleEn': 'Next Steps'},
        {'title': 'الختام والتواصل', 'titleEn': 'Closing & Contact'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ رسم الأعمدة في شريحة النظرة المالية يُرسم من كتلة chart-data (السنوات وقيم الإيرادات والأرباح التشغيلية) فعدّل أرقامه هناك.',
}
