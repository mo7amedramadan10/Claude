# -*- coding: utf-8 -*-
# نموذج «مراجعة أداء الموظفين»: سبع عشرة شريحة بلوحة كحلي/فيروزي/برتقالي/أخضر: غلاف، محتويات، فاصل قسم، ملخص تنفيذي،
# إطار التقييم، الكفاءات (جدول + رسم عنكبوتي)، مؤشرات الأداء (حلقة + أعمدة + شريط أرقام)، اتجاهات الإنتاجية (خطوط)،
# نقاط القوة، مجالات النمو، آراء الزملاء، خارطة التطوير، الأهداف القادمة، التقدير والمكافآت، الخطوات التالية، أسئلة، شكر.
KEY = 'sl-employee-performance-review'
TITLE = {'ar': 'مراجعة أداء الموظفين', 'en': 'Employee Performance Review'}
COMMENT = 'نموذج «مراجعة أداء الموظفين»: إحداثيات مطلقة داخل إطار 1280×720، دوائر زخرفية في الزوايا، رسوم SVG من كتل chart-data، وأيقونات SVG مضمّنة.'
VARS = '--ink: #000000; --ink-2: #222222; --title: #1F497D; --navy: #265C80; --teal: #469DB0; --orange: #E28643; --green: #7DCD84; --light: #CAE0EE; --line: #D9D9D9; --dark: #132E3F; --accent: #265C80; --bg: #FFFFFF;'

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@700&family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .frame p, .frame h1, .frame h2, .frame h3 { margin: 0; }
  .a { position: absolute; }
  .t18 { font-size: 17.5px; line-height: 23px; color: var(--ink); }
  .t20 { font-size: 20px; line-height: 25px; color: var(--ink); }
  .hb { font-weight: 700; color: var(--navy); }
  html[lang="ar"] .t18 { font-size: 19px; line-height: 24px; }
  html[lang="ar"] .t20 { font-size: 21px; line-height: 26px; }
  /* رأس الشرائح الداخلية: اسم الشركة ثم العنوان (الجزء الغامق + كلمة «شريحة» الرفيعة) */
  .co { position: absolute; top: 72px; inset-inline-start: 42px; font-size: 17px; line-height: 22px; letter-spacing: 4.6px; color: var(--ink); white-space: nowrap; }
  .ttl { position: absolute; top: 108px; inset-inline-start: 35px; font-size: 42px; line-height: 51px; font-weight: 300; color: var(--title); white-space: nowrap; letter-spacing: -0.3px; }
  .ttl b { font-weight: 700; }
  html[lang="ar"] .co, html[lang="ar"] .ttl, html[lang="ar"] .ls { letter-spacing: 0 !important; }
  html[lang="ar"] .ttl { font-size: 42px; line-height: 52px; }
  /* دوائر الزوايا الزخرفية */
  .cn-tr { position: absolute; top: -114px; inset-inline-end: -117px; width: 228px; height: 228px; border-radius: 50%; background: var(--orange); }
  .cn-bl { position: absolute; top: 645px; inset-inline-start: -78px; width: 150px; height: 150px; border-radius: 50%; background: var(--teal); }
  /* نقطة القائمة: دائرة بسهم */
  .bi { position: absolute; width: 17px; height: 17px; color: #222; }
  .bi svg { width: 17px; height: 17px; }
  html[dir="rtl"] .bi svg { transform: scaleX(-1); }
  .uline { position: absolute; height: 3px; }
  /* شعار عام */
  .logo { position: absolute; width: 54px; height: 58px; color: var(--orange); }
  .logo svg { width: 100%; height: 100%; }
  .logo-t { position: absolute; font-size: 17px; line-height: 23px; letter-spacing: 2.6px; color: var(--ink); white-space: nowrap; }
  .grad-band { position: absolute; background: linear-gradient(90deg, #5FA2CD 0%, #2B6185 48%, #4F8BA6 75%, #8CC3D0 100%); }
  html[dir="rtl"] .grad-band { background: linear-gradient(270deg, #5FA2CD 0%, #2B6185 48%, #4F8BA6 75%, #8CC3D0 100%); }
  .cap { position: absolute; width: 15px; background: #265D7C; }

  /* 1) الغلاف */
  .s1 .bar { position: absolute; top: 0; background: var(--light); }
  .s1 .shp { position: absolute; top: 0; inset-inline-start: 914px; width: 366px; height: 720px; }
  html[dir="rtl"] .s1 .shp { transform: scaleX(-1); }
  .s1 .cvt { top: 191px; inset-inline-start: 70px; font-size: 70px; line-height: 86px; font-weight: 700; color: var(--navy); letter-spacing: -0.3px; }
  html[lang="ar"] .s1 .cvt { font-size: 74px; line-height: 88px; top: 192px; }
  .s1 .sub { top: 465px; inset-inline-start: 71px; font-size: 31px; line-height: 40px; letter-spacing: 3.8px; color: var(--ink); white-space: nowrap; }
  .s1 .yr { top: 201px; inset-inline-start: 970px; font-size: 22px; line-height: 26px; letter-spacing: 7px; color: #fff; }
  .s1 .q { top: 220px; inset-inline-start: 963px; font-size: 92px; line-height: 108px; font-weight: 300; color: #fff; }

  /* 2) المحتويات */
  .s2 .bg { position: absolute; top: 0; inset-inline-start: 0; width: 700px; height: 720px; }
  html[dir="rtl"] .s2 .bg { transform: scaleX(-1); }
  .s2 .co2 { top: 153px; inset-inline-start: 63px; font-size: 17px; line-height: 22px; letter-spacing: 3.3px; color: var(--green); white-space: nowrap; }
  .s2 .tt { top: 196px; inset-inline-start: 57px; font-size: 64px; line-height: 77px; font-weight: 700; color: #fff; letter-spacing: -0.5px; }
  .s2 .hs { top: 375px; inset-inline-start: 67px; font-size: 22px; line-height: 28px; color: #fff; }
  .s2 .num { inset-inline-start: 699px; font-size: 40px; line-height: 48px; font-weight: 300; color: var(--orange); }
  .s2 .hd { inset-inline-start: 819px; font-size: 24px; line-height: 30px; font-weight: 700; color: var(--navy); white-space: nowrap; }

  /* 3) فاصل القسم */
  .s3 .c1 { position: absolute; top: -196px; inset-inline-start: -201px; width: 400px; height: 400px; border-radius: 50%; background: var(--orange); }
  .s3 .c2 { position: absolute; top: 169px; inset-inline-start: 739px; width: 1084px; height: 1084px; border-radius: 50%; background: var(--navy); }
  .s3 .big { top: 330px; inset-inline-start: 858px; font-family: 'Open Sans', Arial, sans-serif; font-size: 378px; line-height: 400px; font-weight: 700; color: transparent; -webkit-text-stroke: 3px #fff; letter-spacing: -8px; }
  html[dir="rtl"] .s3 .big { inset-inline-start: 820px; }
  .s3 .tt { top: 250px; inset-inline-start: 70px; font-size: 57px; line-height: 76px; font-weight: 700; color: var(--orange); }
  .s3 .st { top: 444px; inset-inline-start: 71px; font-size: 25px; line-height: 32px; font-weight: 700; color: var(--ink); }

  /* 4) الملخص التنفيذي */
  .s4 .cir { position: absolute; top: 238px; width: 174px; height: 174px; border-radius: 50%; display: grid; place-items: center; color: #fff; font-size: 46px; font-weight: 300; }
  .s4 .vd { position: absolute; top: 232px; width: 1px; height: 403px; background: #DDDDDD; }
  .s4 .ch { top: 457px; width: 174px; text-align: center; font-size: 19px; line-height: 25px; }
  .s4 .stm { top: 190px; inset-inline-start: 743px; font-size: 25px; line-height: 32px; font-weight: 700; color: var(--teal); white-space: nowrap; }
  .s4 .ic { position: absolute; inset-inline-start: 746px; width: 36px; height: 36px; color: var(--teal); }

  /* 5) إطار التقييم */
  .s5 .ln { position: absolute; width: 230px; height: 140px; border: 4px solid; }
  .s5 .up { border-bottom: 0; border-inline-end: 0; border-start-start-radius: 26px; }
  .s5 .dn { border-top: 0; border-inline-end: 0; border-end-start-radius: 26px; }
  .s5 .nc { position: absolute; top: 392px; width: 75px; height: 75px; border-radius: 50%; border: 3px solid #fff; display: grid; place-items: center; color: #fff; font-size: 30px; font-weight: 300; }
  .s5 .nh { top: 401px; font-size: 22px; line-height: 28px; font-weight: 700; color: #fff; }
  .s5 .bi { background: #fff; border-radius: 50%; }

  /* 6) الكفاءات */
  .s6 table { position: absolute; top: 360px; inset-inline-start: 35px; width: 658px; border-collapse: collapse; table-layout: fixed; }
  .s6 th { height: 56px; padding: 0 10px; text-align: start; color: #fff; font-size: 19px; font-weight: 700; }
  .s6 td { height: 53px; padding: 0 10px; text-align: start; font-size: 18px; border-bottom: 1px solid #E3E3E3; }
  html[lang="ar"] .s6 td { font-size: 19px; }
  .s6 tr:last-child td { border-bottom: 0; }

  /* 7) مؤشرات الأداء */
  .s7 .dl { position: absolute; top: 284px; inset-inline-start: 95px; width: 180px; text-align: center; font-size: 18px; line-height: 23px; font-weight: 700; }
  .s7 .k { top: 520px; width: 160px; text-align: center; color: #fff; font-size: 18px; line-height: 23px; }
  .s7 .kv { top: 597px; width: 160px; text-align: center; color: #fff; font-size: 34px; line-height: 44px; font-weight: 700; }
  .s7 .kv small { font-size: 25px; }
  .s7 .ku { position: absolute; top: 577px; width: 72px; height: 3px; background: #fff; }
  .s7 .kd { position: absolute; top: 512px; width: 1px; height: 143px; background: rgb(255 255 255 / .8); }

  /* 8) الاتجاهات */
  .s8 .pn { position: absolute; top: 0; inset-inline-start: 753px; width: 527px; height: 720px; background: linear-gradient(160deg, #275D81 0%, #337B94 50%, #469EB2 100%); }
  .s8 .edge { position: absolute; top: 113px; inset-inline-start: 1265px; width: 15px; height: 607px; background: #276386; opacity: .9; }
  .s8 .w { color: #fff; }
  .s8 .num { inset-inline-start: 813px; font-size: 46px; line-height: 56px; font-weight: 300; color: #fff; }

  /* 9) نقاط القوة */
  .s9 .bx { position: absolute; width: 372px; height: 364px; border: 3px solid; border-radius: 30px; }
  .s9 .dot { position: absolute; width: 53px; height: 53px; border-radius: 50%; }
  .s9 .hh { font-size: 24px; line-height: 30px; font-weight: 700; white-space: nowrap; }
  .s9 .path { position: absolute; top: 340px; inset-inline-start: 55px; width: 1225px; height: 360px; }
  html[dir="rtl"] .s9 .path { transform: scaleX(-1); }

  /* 10) مجالات النمو */
  .s10 .ax { position: absolute; }
  html[dir="rtl"] .s10 .ax { transform: scaleX(-1); }
  .s10 .shd { position: absolute; width: 200px; height: 200px; }
  html[dir="rtl"] .s10 .shd { transform: scaleX(-1); }
  .s10 .al { font-size: 18px; line-height: 23px; font-weight: 700; white-space: nowrap; }
  .s10 .qh { font-size: 20px; line-height: 25px; font-weight: 700; }

  /* 11) آراء الزملاء */
  .s11 .cd { position: absolute; top: 255px; width: 355px; height: 386px; border: 3px solid var(--navy); border-radius: 38px; }
  .s11 .in { position: absolute; top: 357px; width: 325px; height: 268px; border-radius: 26px 26px 0 0; background: linear-gradient(180deg, #C9DFEE 0%, #E7F0F7 45%, #FFFFFF 100%); }
  .s11 .qm { position: absolute; top: 290px; width: 52px; height: 40px; }
  html[dir="rtl"] .s11 .qm { transform: scaleX(-1); }
  .s11 .fs { top: 404px; width: 300px; font-size: 23px; line-height: 29px; font-weight: 700; }

  /* 12) خارطة التطوير */
  .s12 .gb { position: absolute; top: 470px; inset-inline-start: 0; width: 1280px; height: 185px; background: linear-gradient(180deg, #FFFFFF 0%, #E6F0F7 55%, #C9DFEE 100%); }
  .s12 .base { position: absolute; top: 654px; inset-inline-start: 0; width: 1280px; height: 2px; background: var(--navy); }
  .s12 .ring { position: absolute; width: 132px; height: 132px; border-radius: 50%; border: 4px solid; background: #fff; text-align: center; color: var(--navy); }
  .s12 .ring b { display: block; margin-top: 30px; font-size: 19px; line-height: 22px; }
  .s12 .ring span { display: block; font-size: 42px; line-height: 46px; font-weight: 300; }
  html[lang="ar"] .s12 .ring b { margin-top: 26px; font-size: 20px; }
  .s12 .stem { position: absolute; width: 4px; }

  /* 13) الأهداف القادمة */
  .s13 .card { position: absolute; top: 232px; width: 272px; height: 488px; border-start-end-radius: 40px; overflow: hidden; background: linear-gradient(90deg, rgb(255 255 255 / 0) 0%, #F3F7FB 55%, #C9DFEE 100%); }
  html[dir="rtl"] .s13 .card { background: linear-gradient(270deg, rgb(255 255 255 / 0) 0%, #F3F7FB 55%, #C9DFEE 100%); }
  .s13 .rg { position: absolute; top: 46px; inset-inline-end: -90px; width: 180px; height: 180px; border-radius: 50%; background: var(--navy); }
  .s13 .rg i { position: absolute; inset: 24px; border-radius: 50%; background: var(--teal); }
  .s13 .rn { position: absolute; top: 108px; inset-inline-end: 18px; width: 40px; text-align: center; color: #fff; font-size: 42px; line-height: 50px; font-weight: 300; }
  .s13 .oh { top: 451px; font-size: 20px; line-height: 25px; font-weight: 700; color: var(--navy); }
  .s13 .ot { top: 538px; width: 175px; }

  /* 14) التقدير والمكافآت */
  .s14 .vd { position: absolute; top: 302px; width: 1.5px; height: 333px; background: var(--navy); }
  .s14 .ic { position: absolute; top: 330px; width: 50px; height: 50px; color: var(--navy); }
  .s14 .rh { top: 416px; font-size: 18px; line-height: 23px; font-weight: 700; color: var(--navy); white-space: nowrap; }
  .s14 .rv { top: 448px; font-size: 46px; line-height: 56px; font-weight: 300; color: var(--teal); white-space: nowrap; }
  .s14 .rp { position: absolute; top: 212px; inset-inline-start: 761px; width: 519px; height: 508px; border-start-start-radius: 64px; background: linear-gradient(90deg, #C9DFEE 0%, #EAF2F8 35%, #FFFFFF 65%); }
  html[dir="rtl"] .s14 .rp { background: linear-gradient(270deg, #C9DFEE 0%, #EAF2F8 35%, #FFFFFF 65%); }
  .s14 .st { position: absolute; top: 242px; inset-inline-start: 791px; width: 60px; height: 60px; border-radius: 50%; background: var(--green); color: #fff; display: grid; place-items: center; }
  .s14 .st svg { width: 34px; height: 34px; }

  /* 15) الخطوات التالية */
  .s15 .gb { position: absolute; top: 460px; inset-inline-start: 0; width: 1280px; height: 195px; background: linear-gradient(180deg, rgb(255 255 255 / 0) 0%, #E4EEF6 60%, #C9DFEE 100%); }
  .s15 .stair { position: absolute; top: 40px; inset-inline-start: 110px; width: 1170px; height: 620px; }
  html[dir="rtl"] .s15 .stair { transform: scaleX(-1); }
  .s15 .sn { font-size: 42px; line-height: 50px; font-weight: 300; }
  .s15 .sh { font-size: 20px; line-height: 25px; font-weight: 700; color: var(--navy); white-space: nowrap; }

  /* 16 و17) الشرائح الداكنة */
  .dk { position: absolute; inset: 0; background: linear-gradient(125deg, #142F40 0%, #1D4350 35%, #245262 65%, #265B7D 100%); }
  .s16 .dk::after { content: ''; position: absolute; top: -8px; inset-inline-start: 420px; width: 368px; height: 736px; border-start-end-radius: 368px; border-end-end-radius: 368px; background: rgb(8 28 38 / .18); }
  .s17 .dk::after { content: ''; position: absolute; top: 54px; inset-inline-start: 5px; width: 730px; height: 730px; border-radius: 50%; background: rgb(40 100 130 / .16); }
  .dbar { position: absolute; background: var(--dark); }
  .s16 .logo-t, .s17 .logo-t { color: #fff; }
  .s16 .qa { top: 160px; inset-inline-start: 58px; font-size: 162px; line-height: 200px; font-weight: 700; color: #fff; letter-spacing: -3px; white-space: nowrap; }
  html[lang="ar"] .s16 .qa { font-size: 140px; top: 150px; letter-spacing: 0; }
  .s16 .dq { top: 368px; inset-inline-start: 72px; font-size: 30.5px; line-height: 38px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s16 .w, .s17 .w { color: #fff; }
  .s16 .qn { inset-inline-start: 848px; font-size: 29px; line-height: 36px; font-weight: 300; color: var(--orange); }
  .s16 .sep, .s17 .sep { position: absolute; height: 1px; background: #4E9DB8; }
  .s17 .sep { background: rgb(255 255 255 / .85); }
  .s17 .ty { top: 214px; inset-inline-start: 34px; font-size: 67px; line-height: 86px; font-weight: 700; white-space: nowrap; }
  .s17 .ty span { display: block; color: var(--orange); }
  .s17 .ty b { display: block; color: #fff; }
  .s17 .ci { position: absolute; inset-inline-start: 835px; width: 36px; height: 36px; color: #fff; }
  .s17 .cl { inset-inline-start: 925px; font-size: 20px; line-height: 25px; font-weight: 700; color: #fff; }"""

# ---------- أيقونات ----------
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M7 12h9M12.5 8l4 4-4 4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LOGO = '<svg viewBox="0 0 56 60" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M14,4 L44,2 Q52.5,1.5 53,10 L54.5,45 Q55,54 46,55 L12,58 Q3,58.5 2.5,49.5 L1,14 Q0.5,5 14,4 Z M18,13.5 L41,12 Q45.5,11.8 45.7,16 L46.5,40.5 Q46.7,45.3 42,45.7 L18.5,47.8 Q13,48.3 12.8,43.5 L12,19 Q11.8,14 18,13.5 Z"/></svg>'
I_BARS = '<svg viewBox="0 0 36 36" fill="currentColor" aria-hidden="true"><rect x="2" y="27" width="6" height="7"/><rect x="10" y="20" width="6" height="14"/><rect x="18" y="13" width="6" height="21"/><rect x="26" y="4" width="6" height="30"/></svg>'
I_NET = '<svg viewBox="0 0 36 36" fill="currentColor" aria-hidden="true"><circle cx="18" cy="8" r="5.5"/><circle cx="7" cy="27" r="5.5"/><circle cx="29" cy="27" r="5.5"/><g fill="#fff"><circle cx="18" cy="6.5" r="1.9"/><path d="M14.6 11.4a3.6 3.6 0 0 1 6.8 0z"/><circle cx="7" cy="25.5" r="1.9"/><path d="M3.6 30.4a3.6 3.6 0 0 1 6.8 0z"/><circle cx="29" cy="25.5" r="1.9"/><path d="M25.6 30.4a3.6 3.6 0 0 1 6.8 0z"/></g><path d="M15 13l-5 8M21 13l5 8M13 27h10" stroke="currentColor" stroke-width="1.8" fill="none"/></svg>'
I_STARC = '<svg viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="17" fill="currentColor"/><path fill="#fff" d="M18 7.5l3 6.6 7.2.7-5.4 4.8 1.6 7.1L18 23l-6.4 3.7 1.6-7.1-5.4-4.8 7.2-.7z"/></svg>'
I_STAR = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.2l2.9 6.2 6.8.7-5.1 4.6 1.5 6.7L12 17l-6.1 3.4 1.5-6.7L2.3 9.1l6.8-.7z"/></svg>'
I_CASH = '<svg viewBox="0 0 50 50" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><rect x="3" y="17" width="44" height="23" rx="1"/><circle cx="25" cy="28.5" r="4.5" fill="currentColor"/><circle cx="10" cy="28.5" r="1.6" fill="currentColor" stroke="none"/><circle cx="40" cy="28.5" r="1.6" fill="currentColor" stroke="none"/><path d="M8 12.5l32-5 1.5 6M12 13.5h30"/></svg>'
I_SHOOT = '<svg viewBox="0 0 50 50" fill="currentColor" aria-hidden="true"><path d="M38 2l2.8 6 6.6.7-4.9 4.5 1.4 6.5-5.9-3.4-5.8 3.4 1.4-6.5-4.9-4.5 6.5-.7z"/><path d="M30 18c-9 2-17 8-22 16l-5 13c3-3 6-6 9-7-1-3 1-6 3-8 3-3 8-6 13-8z"/><path d="M33 23c-6 3-12 8-15 13l-2 6c4-4 9-8 14-11z"/></svg>'
I_MAIL = '<svg viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M3 14L18 3l15 11v19H3z"/><path d="M3 14l15 11 15-11M3 33l11-10M33 33L22 23"/><rect x="9" y="7" width="18" height="13" fill="#24536a"/><path d="M12 11h12M12 14.5h12M12 18h8"/></svg>'
I_GLOBE = '<svg viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="18" cy="18" r="15"/><ellipse cx="18" cy="18" rx="6.5" ry="15"/><path d="M3 18h30M6 10h24M6 26h24"/></svg>'
I_PHONE = '<svg viewBox="0 0 36 36" aria-hidden="true"><path fill="currentColor" d="M8 4l5 7-2.5 3.5c1.5 4 5 7.5 9 9.5l3.5-2.5 7 5-3 4c-1 1.3-3 1.6-5 1C13 28.5 7.5 23 4.5 14c-.6-2 0-4 1.2-5z"/><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M21 9a7 7 0 0 1 6 6M21 4a12 12 0 0 1 11 11M21 14a2.5 2.5 0 0 1 1.5 1.5"/></svg>'
QUOTE = '<svg viewBox="0 0 52 40" fill="currentColor" aria-hidden="true"><path d="M2 14C2 5 7 0 14 0h6v8c-4 0-6 2-6.5 6H22v26H2zM30 14c0-9 5-14 12-14h6v8c-4 0-6 2-6.5 6H50v26H30z"/></svg>'


def bi(x, y):  # نقطة سهم: x,y مركزها
    return '<span class="bi" style="top:%dpx;inset-inline-start:%dpx">%s</span>' % (y - 8, x - 8, ARROW)


def P(cls, top, start, tok, w=None, extra=''):
    st = 'top:%spx;inset-inline-start:%spx' % (top, start) + (';width:%spx' % w if w else '') + (';' + extra if extra else '')
    return '<p class="a %s" style="%s">§%s§</p>' % (cls, st, tok)


def PE(cls, top, end, tok, w=None, extra=''):
    st = 'top:%spx;inset-inline-end:%spx;text-align:end' % (top, end) + (';width:%spx' % w if w else '') + (';' + extra if extra else '')
    return '<p class="a %s" style="%s">§%s§</p>' % (cls, st, tok)


def UL(top, start, parts):  # خط سفلي بأجزاء ملونة متتالية [(لون، عرض)]
    out, x = '', start
    for c, w in parts:
        out += '<span class="uline" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;background:%s"></span>' % (top, x, w, c)
        x += w
    return out


def HEAD(tok, bl=True):
    return '<p class="co">§CO§</p><h1 class="ttl">§%s§</h1><span class="cn-tr"></span>' % tok + ('<span class="cn-bl"></span>' if bl else '')


def LOGOB(x, y, tx, ty):
    return '<span class="logo" style="top:%dpx;inset-inline-start:%dpx">%s</span><p class="a logo-t" style="top:%dpx;inset-inline-start:%dpx">§LOGO§</p>' % (y, x, LOGO, ty, tx)


# ---------- الشرائح ----------
S1 = ('<span class="bar" style="top:152px;inset-inline-start:665px;width:8px;height:416px"></span>'
      '<span class="bar" style="top:123px;inset-inline-start:688px;width:25px;height:474px"></span>'
      '<span class="bar" style="top:93px;inset-inline-start:728px;width:41px;height:534px"></span>'
      '<span class="bar" style="top:49px;inset-inline-start:785px;width:46px;height:622px"></span>'
      '<span class="bar" style="top:0;inset-inline-start:847px;width:51px;height:720px"></span>'
      '<svg class="shp" viewBox="914 0 366 720" aria-hidden="true"><path d="M914,-4 A364,364 0 0 1 914,724 Z" fill="#469DB0"/>'
      '<circle cx="1280" cy="720" r="372" fill="#265C80" fill-opacity=".7"/><circle cx="1283" cy="0" r="114" fill="#E28643"/></svg>'
      + LOGOB(72, 86, 150, 98) +
      '<h1 class="a cvt">§CV_T§</h1><p class="a sub ls">§CV_S§</p>'
      + P('t18', 589, 70, 'IDS1', extra='white-space:nowrap') +
      '<p class="a yr ls">§YEAR§</p><p class="a q">§Q1§</p>')

TOC_Y = [157, 268, 379, 489, 599]
S2 = ('<svg class="bg" viewBox="0 0 700 720" aria-hidden="true"><defs><clipPath id="toc-clip"><rect x="0" y="0" width="220" height="720"/><circle cx="220" cy="360" r="433"/></clipPath></defs>'
      '<rect x="0" y="43" width="47" height="634" fill="#CAE0EE"/><rect x="67" y="0" width="54" height="720" fill="#CAE0EE"/><rect x="141" y="0" width="60" height="720" fill="#CAE0EE"/>'
      '<path d="M220,-73 A433,433 0 0 1 220,793 Z" fill="#469DB0"/>'
      '<rect x="0" y="125" width="700" height="342" fill="#265C80" fill-opacity=".78" clip-path="url(#toc-clip)"/></svg>'
      '<p class="a co2">§CO§</p><h1 class="a tt">§TOC_T§</h1><p class="a hs">§HS2§</p>'
      + ''.join('<p class="a num" style="top:%dpx">0%d</p><p class="a hd" style="top:%dpx">§HP§</p>' % (y - 25, i + 1, y - 15) for i, y in enumerate(TOC_Y))
      + ''.join(UL(y, 700, [('#E28643', 61), ('#265C80', 424)]) for y in (200, 314, 427, 541)))

S3 = ('<span class="c1"></span><span class="c2"></span><p class="a big">01</p>'
      + LOGOB(950, 87, 1028, 98) +
      '<h1 class="a tt">§SEC_T§</h1><p class="a st">§HS2§</p>')

S4 = (HEAD('T4')
      + ''.join('<span class="cir" style="inset-inline-start:%dpx;background:%s">%s</span>' % (x, c, v) for x, c, v in ((35, 'var(--navy)', '<bdi dir="ltr">100+</bdi>'), (254, 'var(--teal)', '<bdi dir="ltr">4.7</bdi>'), (474, 'var(--orange)', '<bdi dir="ltr">87%</bdi>')))
      + '<span class="vd" style="inset-inline-start:233px"></span><span class="vd" style="inset-inline-start:452px"></span>'
      + ''.join(P('ch hb', 457, x, 'HP2') for x in (28, 247, 467))
      + '<p class="a stm">§HS2§</p>' + P('t20', 292, 743, 'BODY2', extra='white-space:nowrap')
      + UL(373, 741, [('#7DCD84', 20), ('#265C80', 139)])
      + ''.join('<span class="ic" style="top:%dpx">%s</span>' % (y - 18, ic) + P('t18', y - 24, 819, 'IS2') for y, ic in ((441, I_BARS), (520, I_NET), (606, I_STARC))))

S5 = (HEAD('T5') + '<span class="grad-band" style="top:367px;inset-inline-start:15px;width:1250px;height:125px"></span>'
      '<span class="cap" style="top:367px;inset-inline-start:0;height:125px"></span><span class="cap" style="top:367px;inset-inline-start:1265px;height:125px"></span>'
      '<span class="ln up" style="top:184px;inset-inline-start:69px;height:212px;width:215px;border-color:var(--navy)"></span>'
      '<span class="ln up" style="top:184px;inset-inline-start:661px;height:212px;width:215px;border-color:var(--orange)"></span>'
      '<span class="ln dn" style="top:464px;inset-inline-start:366px;height:209px;width:214px;border-color:var(--teal)"></span>'
      '<span class="ln dn" style="top:464px;inset-inline-start:958px;height:209px;width:214px;border-color:var(--green)"></span>'
      + ''.join('<span class="nc" style="inset-inline-start:%dpx;background:%s">%d</span>' % (x - 37, c, i + 1) for i, (x, c) in enumerate(((72, 'var(--navy)'), (368, 'var(--teal)'), (663, 'var(--orange)'), (960, 'var(--green)'))))
      + ''.join(P('nh', 401, x, 'HP2') for x in (131, 424, 720, 1017))
      + ''.join(bi(x, y1) + P('t18', y1 - 9, x + 40, 'IS2') + bi(x, y2) + P('t18', y2 - 7, x + 40, 'SS') for x, y1, y2 in ((72, 241, 324), (663, 241, 324), (368, 525, 607), (960, 525, 607))))

S6 = (HEAD('T6') + P('t20', 254, 36, 'BODY2', extra='white-space:nowrap')
      + '<table><colgroup><col><col><col></colgroup><thead><tr><th style="background:var(--navy)">§HDH§</th><th style="background:var(--teal)">§HDH§</th><th style="background:var(--green)">§HDH§</th></tr></thead><tbody>'
      + ''.join('<tr><td>§ITH§</td><td>§ITH§</td><td>§ITH§</td></tr>' for _ in range(4)) + '</tbody></table>'
      + '<svg class="a" data-chart="chart-data" width="580" height="580" style="top:80px;inset-inline-start:680px" role="img" aria-label="§RADAR_A§"></svg>')

S7 = (HEAD('T7', False)
      + '<svg class="a" data-chart="chart-data-2" width="310" height="310" style="top:167px;inset-inline-start:30px" role="img" aria-label="§DONUT_A§"></svg>'
      + '<p class="dl">§HTH2§</p>'
      + P('hb', 228, 372, 'HPU2', extra='font-size:20px;line-height:25px') + UL(289, 372, [('#E28643', 20), ('#265C80', 139)])
      + P('t18', 312, 369, 'IS3', w=175)
      + P('', 191, 611, 'HTH', extra='font-size:18px;line-height:24px;font-weight:700;white-space:nowrap')
      + '<svg class="a" data-chart="chart-data-3" width="660" height="260" style="top:230px;inset-inline-start:590px" role="img" aria-label="§BARS_A§"></svg>'
      + '<span class="grad-band" style="top:498px;inset-inline-start:15px;width:1250px;height:172px"></span>'
      + '<span class="cap" style="top:498px;inset-inline-start:0;height:172px"></span><span class="cap" style="top:498px;inset-inline-start:1265px;height:172px"></span>'
      + P('', 541, 55, 'HPU', extra='font-size:20px;line-height:25px;font-weight:700;color:#fff;white-space:nowrap')
      + P('t18', 583, 55, 'IS2', extra='color:#fff')
      + ''.join('<span class="kd" style="inset-inline-start:%dpx"></span>' % x for x in (652, 853, 1049))
      + ''.join(P('k', 520, c - 80, 'HTH2') + '<span class="ku" style="inset-inline-start:%dpx"></span>' % (c - 36)
                + '<p class="a kv" style="inset-inline-start:%dpx">%s</p>' % (c - 80, v) for c, v in ((547, '<bdi dir="ltr">90<small>%</small></bdi>'), (748, '<bdi dir="ltr">46<small>%</small></bdi>'), (945, '<bdi dir="ltr">125<small>K</small></bdi>'), (1141, '<bdi dir="ltr">300+</bdi>'))))

S8 = ('<span class="pn"></span><span class="edge"></span>' + HEAD('T8')
      + P('', 245, 36, 'HPU', extra='font-size:20px;line-height:25px;font-weight:700;white-space:nowrap')
      + P('t18', 286, 36, 'IDS', extra='white-space:nowrap')
      + '<svg class="a" data-chart="chart-data-4" width="700" height="310" style="top:340px;inset-inline-start:20px" role="img" aria-label="§LINE_A§"></svg>'
      + P('w', 124, 815, 'HPU', extra='font-size:20px;line-height:25px;font-weight:700;white-space:nowrap')
      + P('t18 w', 166, 815, 'IDS', extra='white-space:nowrap')
      + UL(213, 815, [('#469DB0', 20), ('#FFFFFF', 139)])
      + ''.join('<p class="a num" style="top:%dpx"><bdi dir="ltr">%s</bdi></p>' % (y - 28, v) + P('w', hy - 12, 981, 'HP2', extra='font-size:20px;line-height:25px;font-weight:700')
                + P('t18 w', ty - 11, 981, 'ID1', extra='white-space:nowrap') for y, v, hy, ty in ((278, '100+', 265, 332), (424, '4.5K', 409, 477), (573, '57%', 562, 629))))

# مسار الخط المتعرّج (إحداثيات محلية تبدأ من 55,340)
S9_PATH = 'M5,348 H225 Q251,348 251,322 V253 Q251,227 277,227 H645 Q671,227 671,201 V149 Q671,123 697,123 H1066 Q1092,123 1092,97 V46 Q1092,20 1118,20 H1225'
S9 = (HEAD('T9')
      + ''.join('<span class="bx" style="top:%dpx;inset-inline-start:%dpx;border-color:%s"></span>' % (t, x, c) for t, x, c in ((292, 35, '#0F222D'), (239, 455, 'var(--teal)'), (142, 874, 'var(--orange)')))
      + '<svg class="path" viewBox="0 0 1225 360" aria-hidden="true"><path d="%s" fill="none" stroke="#265C80" stroke-width="4"/></svg>' % S9_PATH
      + ''.join('<span class="dot" style="top:%dpx;inset-inline-start:%dpx;background:%s"></span>' % (y - 26, x - 26, c) + P('hh', y - 15, x + 49, 'HH', extra='color:' + c)
                for x, y, c in ((84, 341, 'var(--navy)'), (507, 291, 'var(--teal)'), (923, 190, 'var(--orange)')))
      + ''.join(bi(x, a) + P('t18', a - 8, x + 40, 'IS2') + bi(x, b) + P('t18', b - 8, x + 40, 'IS2') + bi(x, c) + P('t18', c - 7, x + 40, 'SS')
                for x, a, b, c in ((72, 404, 488, 574), (492, 348, 432, 518), (906, 245, 329, 415))))

S10 = (HEAD('T10')
       + '<span class="shd" style="top:211px;inset-inline-start:426px;background:linear-gradient(315deg, rgb(0 0 0 / .10), rgb(0 0 0 / 0) 55%)"></span>'
       + '<span class="shd" style="top:411px;inset-inline-start:626px;background:linear-gradient(135deg, rgb(0 0 0 / .10), rgb(0 0 0 / 0) 55%)"></span>'
       + '<svg class="ax" viewBox="0 0 1150 420" style="top:210px;inset-inline-start:55px;width:1150px;height:420px" aria-hidden="true"><g fill="none" stroke="#D6D6D6" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">'
         '<path d="M571,10 V410 M8,201 H1135"/><path d="M565,18 L571,10 L577,18 M565,402 L571,410 L577,402 M16,195 L8,201 L16,207 M1127,195 L1135,201 L1127,207"/></g></svg>'
       + '<p class="a al" style="top:186px;inset-inline-start:426px;width:400px;text-align:center">§SS§</p>'
       + '<p class="a al" style="top:636px;inset-inline-start:426px;width:400px;text-align:center">§SS§</p>'
       + P('al', 427, 58, 'SS') + PE('al', 427, 99, 'SS')
       + P('qh', 238, 58, 'HPU2', extra='color:var(--navy)') + UL(298, 58, [('#E28643', 20), ('#265C80', 139)])
       + PE('qh', 238, 97, 'HPU2', extra='color:var(--teal)') + UL(298, 1026, [('#7DCD84', 140), ('#469DB0', 19)])
       + P('qh', 481, 58, 'HPU2', extra='color:var(--orange)') + UL(545, 58, [('#265C80', 20), ('#E28643', 139)])
       + PE('qh', 481, 97, 'HPU2', extra='color:var(--green)') + UL(547, 1026, [('#469DB0', 140), ('#7DCD84', 19)])
       + ''.join(bi(x, y) + P('t18', y - 8, x + 40, 'IS2') for x in (276, 688) for y in (249, 333, 492, 576)))

S11 = (HEAD('T11')
       + ''.join('<span class="cd" style="inset-inline-start:%dpx"></span><span class="in" style="inset-inline-start:%dpx"></span>'
                 '<span class="a qm" style="inset-inline-start:%dpx;color:%s">%s</span>' % (x, x + 15, x + 22, c, QUOTE)
                 + P('fs', 404, x + 27, 'FB') + P('t18', 506, x + 27, 'FBT', w=290)
                 for x, c in ((35, 'var(--orange)'), (421, 'var(--green)'), (807, 'var(--teal)'))))

S12_STEPS = ((99, 424, 'var(--navy)', 1, 180, 417, 534, 609), (389, 363, 'var(--teal)', 2, 470, 356, 473, 548),
             (686, 296, 'var(--orange)', 3, 769, 288, 405, 480), (980, 230, 'var(--green)', 4, 1061, 221, 337, 413))
S12 = ('<span class="gb"></span>' + HEAD('T12', False) + '<span class="base"></span>'
       + ''.join('<span class="stem" style="top:%dpx;inset-inline-start:%dpx;height:%dpx;background:%s"></span>' % (cy + 60, cx - 2, 655 - cy - 60, c)
                 + '<span class="ring" style="top:%dpx;inset-inline-start:%dpx;border-color:%s"><b>§STEP§</b><span>%d</span></span>' % (cy - 66, cx - 66, c, n)
                 + P('', hy - 12, hx, 'HP2', extra='font-size:20px;line-height:25px;font-weight:700;color:var(--navy)')
                 + bi(cx - 24, a) + P('t18', a - 8, cx + 16, 'ID2', w=180) + bi(cx - 24, b) + P('t18', b - 7, cx + 16, 'SS', extra='white-space:nowrap')
                 for cx, cy, c, n, hx, hy, a, b in S12_STEPS))

S13 = (''.join('<span class="card" style="inset-inline-start:%dpx"><span class="rg"><i></i></span><span class="rn">%d</span></span>' % (x, i + 1) for i, x in enumerate((0, 319, 639, 959))) + HEAD('T13')
       + ''.join(P('oh', 451, x, 'HPU2') + UL(511, x, [('#E28643', 20), ('#265C80', 139)]) + bi(x + 12, 547) + P('t18 ot', 538, x + 39, 'IDS3')
                 for x in (35, 338, 640, 953)))

S14 = (HEAD('T14') + P('t20', 233, 36, 'BODY2', extra='white-space:nowrap')
       + '<span class="vd" style="inset-inline-start:221px"></span><span class="vd" style="inset-inline-start:488px"></span>'
       + ''.join('<span class="ic" style="inset-inline-start:%dpx">%s</span>' % (x, ic) for x, ic in ((36, I_BARS), (266, I_CASH), (532, I_SHOOT)))
       + ''.join(P('rh', 416, x, 'HH') + '<p class="a rv" style="top:448px;inset-inline-start:%dpx">%s</p>' % (x, v) + P('t18', 529, x, 'ID2', w=175)
                 for x, v in ((36, '<bdi dir="ltr">27%</bdi>'), (264, '<bdi dir="ltr">$141,000</bdi>'), (531, '§LEVEL§')))
       + '<span class="rp"></span><span class="st">%s</span>' % I_STAR
       + P('', 255, 882, 'HPU2', extra='font-size:20px;line-height:25px;font-weight:700;color:var(--navy)') + UL(315, 882, [('#7DCD84', 20), ('#265C80', 139)])
       + P('t18', 367, 882, 'IS2') + bi(894, 475) + P('t18', 466, 934, 'IS2') + bi(894, 566) + P('t18', 557, 934, 'IS2'))

# درجات «الخطوات التالية» (إحداثيات محلية تبدأ من 110,40): شريط مائل ملوّن + شريط فاتح متلاشٍ إلى نهاية الإطار
def stair():
    out = '<svg class="stair" viewBox="0 0 1170 620" aria-hidden="true"><defs>'
    cols = (('#265C80', '#9FC9E6'), ('#469DB0', '#B5DCE3'), ('#E28643', '#F4D3BC'), ('#7DCD84', '#C6EBCA'))
    for i, (_, l) in enumerate(cols):
        out += '<linearGradient id="nsg%d" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="%s"/><stop offset=".55" stop-color="%s" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>' % (i, l, l)
    out += '</defs>'
    for i, (c, _) in enumerate(cols):
        top = 463 - 153 * i; bot = top + 152; xb = 8 + 147 * i  # الحافة اليسرى للشريط عند القاعدة
        xt = xb + 87
        out += '<path d="M%d,%d L%d,%d L%d,%d L%d,%d Z" fill="url(#nsg%d)"/>' % (xt + 58, top, xt + 58 + 640, top, xb + 59 + 560, bot, xb + 59, bot, i)
        out += '<path d="M%d,%d L%d,%d Q%d,%d %d,%d L%d,%d L%d,%d Z" fill="%s"/>' % (xb, bot, xt - 9, top + 16, xt - 1, top, xt + 18, top, xt + 58, top, xb + 59, bot, c)
    return out + '</svg>'


S15_ST = ((147, 538, '#2E6A8F', 300, 552, '#7DCD84'), (293, 385, '#469DB0', 410, 402, '#469DB0'), (432, 233, '#E28643', 551, 247, '#E28643'), (580, 81, '#7DCD84', 697, 88, '#7DCD84'))
S15 = ('<span class="gb"></span>' + stair() + HEAD('T15') + P('t20', 208, 35, 'BODY3', w=290)
       + ''.join('<p class="a sn" style="top:%dpx;inset-inline-start:%dpx;color:%s">%d</p>' % (ny - 25, nx - 12, nc, i + 1)
                 + P('sh', hy - 13, hx, 'HPU') + UL(hy + 23, hx, [(uc, 20), ('#265C80', 139)]) + P('t18', hy + 41, hx, 'IDS', extra='white-space:nowrap')
                 for i, (nx, ny, nc, hx, hy, uc) in enumerate(S15_ST)))

S16 = ('<span class="dk"></span>'
       + ''.join('<span class="dbar" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"></span>' % b for b in ((113, 125, 10, 494), (0, 152, 30, 641), (43, 200, 49, 634), (0, 268, 55, 720), (0, 342, 61, 720)))
       + '<span class="a" style="top:-178px;inset-inline-end:-181px;width:356px;height:356px;border-radius:50%;background:var(--teal)"></span>'
       + '<span class="a" style="top:583px;inset-inline-start:-138px;width:274px;height:274px;border-radius:50%;background:var(--orange)"></span>'
       + LOGOB(59, 63, 142, 74)
       + '<p class="a qa">§QA§</p><p class="a dq">§DQ§</p>' + P('t20 w', 439, 72, 'BODY2', extra='white-space:nowrap')
       + ''.join('<p class="a qn" style="top:%dpx">0%d</p>' % (y - 12, i + 1) + P('w', y - 13, 929, 'HP', extra='font-size:20px;line-height:25px;font-weight:700;white-space:nowrap')
                 + P('t18 w', y + 27, 927, 'IS2') for i, y in enumerate((202, 383, 564)))
       + '<span class="sep" style="top:322px;inset-inline-start:929px;width:138px"></span><span class="sep" style="top:504px;inset-inline-start:929px;width:138px"></span>')

S17 = ('<span class="dk"></span>'
       + '<span class="a" style="top:-205px;inset-inline-end:-208px;width:410px;height:410px;border-radius:50%;background:var(--green)"></span>'
       + ''.join('<span class="dbar" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"></span>' % b for b in ((420, 0, 783, 78), (518, 0, 741, 54), (592, 55, 635, 48), (659, 90, 563, 28), (706, 125, 493, 14)))
       + LOGOB(52, 88, 143, 99)
       + '<h1 class="a ty"><span>§TY1§</span><b>§TY2§</b></h1>' + P('t20 w', 434, 45, 'BODY2', extra='white-space:nowrap')
       + ''.join('<span class="ci" style="top:%dpx">%s</span>' % (y - 18, ic) + P('cl', y - 13, 925, tok) + P('t18 w', ty - 11, 925, 'ID1', extra='white-space:nowrap')
                 for y, ic, tok, ty in ((272, I_MAIL, 'EMAIL', 305), (420, I_GLOBE, 'WEB', 451), (554, I_PHONE, 'CONTACT', 587)))
       + '<span class="sep" style="top:362px;inset-inline-start:833px;width:236px"></span><span class="sep" style="top:500px;inset-inline-start:838px;width:236px"></span>')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17]

STR = {
    'en': {
        'CO': 'YOUR COMPANY NAME HERE', 'LOGO': 'YOUR COMPANY<br>LOGO HERE',
        'CV_T': 'EMPLOYEE<br>PERFORMANCE<br>REVIEW', 'CV_S': 'PRESENTATION TEMPLATE', 'YEAR': 'YEAR', 'Q1': 'Q1',
        'IDS1': 'Insert your desired text here. This is a sample text.',
        'TOC_T': 'TABLE OF<br>CONTENTS', 'HS2': 'Insert your heading statement here.<br>A brief statement about your topic.',
        'HP': 'Heading Placeholder', 'HP2': 'Heading<br>Placeholder', 'HPU': 'HEADING PLACEHOLDER', 'HPU2': 'HEADING<br>PLACEHOLDER',
        'SEC_T': 'TOPIC TITLE<br>PLACEHOLER',
        'T4': '<b>EXECUTIVE SUMMARY</b> SLIDE', 'T5': '<b>PERFORMANCE EVALUATION FRAMEWORK</b> SLIDE',
        'T6': '<b>CORE COMPETENCIES &amp;<br>BEHAVIORAL METRICS</b> SLIDE', 'T7': '<b>KEY PERFORMANCE INDICATORS</b> SLIDE',
        'T8': '<b>DEPARTMENTAL &amp; INDIVIDUAL<br>PRODUCTIVITY TRENDS</b> SLIDE', 'T9': '<b>STRENGTHS &amp; CORE<br>CONTRIBUTIONS</b> SLIDE',
        'T10': '<b>AREAS FOR GROWTH &amp; SKILL DEVELOPMENT</b> SLIDE', 'T11': '<b>PEER &amp; CROSS-FUNCTIONAL<br>FEEDBACK OVERVIEW</b> SLIDE',
        'T12': '<b>EMPLOYEE DEVELOPMENT &amp;<br>UPSKILLING ROADMAP</b> SLIDE', 'T13': '<b>UPCOMING OBJECTIVES &amp;<br>STRATEGIC ALIGNMENT</b> SLIDE',
        'T14': '<b>RECOGNITION &amp; REWARDS SUMMARY</b> SLIDE', 'T15': '<b>NEXT STEPS</b> SLIDE',
        'BODY2': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'BODY3': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'IS2': 'Insert your desired text here.<br>This is a sample text.', 'IS3': 'Insert your desired text here. This is a sample text.',
        'SS': 'This is a sample text.', 'ID1': 'Insert your desired text here.', 'ID2': 'Insert your desired text here.',
        'IDS': 'Insert your desired text here. This is a sample text.', 'IDS3': 'Insert your desired text here. This is a sample text.',
        'HDH': 'Heading Here', 'ITH': 'Insert text here.', 'HH': 'HEADING HERE',
        'HTH': 'Heading Title Here', 'HTH2': 'Heading<br>Title Here',
        'FB': 'Insert your main feedback statement here.', 'FBT': 'This is a sample text. Insert your desired text here.',
        'STEP': 'STEP', 'LEVEL': 'Level 7',
        'QA': 'Q&amp;A', 'DQ': 'DO YOU HAVE ANY QUESTIONS?', 'TY1': 'Thank You', 'TY2': 'Connect With Us',
        'EMAIL': 'EMAIL', 'WEB': 'WEBSITE', 'CONTACT': 'CONTACT',
        'RADAR_A': 'Radar chart of two items across five axes', 'DONUT_A': 'Doughnut chart of three shares',
        'BARS_A': 'Clustered column chart of four items', 'LINE_A': 'Line chart of three series',
    },
    'ar': {
        'CO': 'اسم شركتك هنا', 'LOGO': 'ضع شعار<br>شركتك هنا',
        'CV_T': 'مراجعة<br>أداء<br>الموظفين', 'CV_S': 'قالب عرض تقديمي', 'YEAR': 'السنة', 'Q1': 'ر1',
        'IDS1': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'TOC_T': 'جدول<br>المحتويات', 'HS2': 'أدخل عبارة العنوان هنا.<br>عبارة موجزة عن موضوعك.',
        'HP': 'عنوان نائب', 'HP2': 'عنوان<br>نائب', 'HPU': 'عنوان نائب', 'HPU2': 'عنوان<br>نائب',
        'SEC_T': 'عنوان نائب<br>للموضوع',
        'T4': 'شريحة <b>الملخص التنفيذي</b>', 'T5': 'شريحة <b>إطار تقييم الأداء</b>',
        'T6': 'شريحة <b>الكفاءات الأساسية<br>ومقاييس السلوك</b>', 'T7': 'شريحة <b>مؤشرات الأداء الرئيسية</b>',
        'T8': 'شريحة <b>اتجاهات الإنتاجية<br>للإدارات والأفراد</b>', 'T9': 'شريحة <b>نقاط القوة<br>والإسهامات الأساسية</b>',
        'T10': 'شريحة <b>مجالات النمو وتطوير المهارات</b>', 'T11': 'شريحة <b>ملخص آراء الزملاء<br>والفرق متعددة الوظائف</b>',
        'T12': 'شريحة <b>خارطة طريق تطوير<br>الموظفين ورفع مهاراتهم</b>', 'T13': 'شريحة <b>الأهداف القادمة<br>والمواءمة الاستراتيجية</b>',
        'T14': 'شريحة <b>ملخص التقدير والمكافآت</b>', 'T15': 'شريحة <b>الخطوات التالية</b>',
        'BODY2': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'BODY3': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'IS2': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.', 'IS3': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'SS': 'هذا نص توضيحي.', 'ID1': 'أدخل النص المطلوب هنا.', 'ID2': 'أدخل النص المطلوب هنا.',
        'IDS': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'IDS3': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'HDH': 'العنوان هنا', 'ITH': 'أدخل النص هنا.', 'HH': 'العنوان هنا',
        'HTH': 'عنوان الرسم هنا', 'HTH2': 'العنوان<br>هنا',
        'FB': 'أدخل عبارة الملاحظات الرئيسية هنا.', 'FBT': 'هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'STEP': 'الخطوة', 'LEVEL': 'المستوى <bdi dir="ltr">7</bdi>',
        'QA': 'س&amp;ج', 'DQ': 'هل لديكم أي أسئلة؟', 'TY1': 'شكرًا لكم', 'TY2': 'تواصلوا معنا',
        'EMAIL': 'البريد الإلكتروني', 'WEB': 'الموقع الإلكتروني', 'CONTACT': 'التواصل',
        'RADAR_A': 'رسم عنكبوتي لبندين على خمسة محاور', 'DONUT_A': 'رسم حلقي لثلاث حصص',
        'BARS_A': 'رسم أعمدة مجمّعة لأربعة بنود', 'LINE_A': 'رسم خطي لثلاث سلاسل',
    },
}

JSON_BLOCKS = {
    # رسم عنكبوتي: المحاور بالترتيب مع عقارب الساعة من الأعلى، بلا محورين
    'chart-data': {'ar': {'axes': ['ر1', 'ر2', 'ر3', 'ر4', 'ر1'], 'max': 35, 'step': 5,
                          'series': [{'name': 'البند 1', 'color': '#265C80', 'values': [32, 32, 28, 12, 15]},
                                     {'name': 'البند 2', 'color': '#469DB0', 'values': [12, 12, 12, 21, 28]}]},
                   'en': {'axes': ['Q1', 'Q2', 'Q3', 'Q4', 'Q1'], 'max': 35, 'step': 5,
                          'series': [{'name': 'Item 1', 'color': '#265C80', 'values': [32, 32, 28, 12, 15]},
                                     {'name': 'Item 2', 'color': '#469DB0', 'values': [12, 12, 12, 21, 28]}]}},
    # حلقة: الحصص مع عقارب الساعة من الأعلى
    'chart-data-2': {'values': [62, 27, 11], 'colors': ['#265C80', '#469DB0', '#E28643']},
    # أعمدة مجمّعة
    'chart-data-3': {'ar': {'categories': ['البند 1', 'البند 2', 'البند 3', 'البند 4'], 'max': 6, 'ticks': [0, 2, 4, 6],
                            'series': [{'color': '#265C80', 'values': [4.3, 2.5, 3.5, 4.5]}, {'color': '#469DB0', 'values': [2.4, 4.4, 1.8, 2.8]}, {'color': '#E28643', 'values': [2, 2, 3, 5]}]},
                     'en': {'categories': ['Item 1', 'Item 2', 'Item 3', 'Item 4'], 'max': 6, 'ticks': [0, 2, 4, 6],
                            'series': [{'color': '#265C80', 'values': [4.3, 2.5, 3.5, 4.5]}, {'color': '#469DB0', 'values': [2.4, 4.4, 1.8, 2.8]}, {'color': '#E28643', 'values': [2, 2, 3, 5]}]}},
    # خطوط ناعمة على محور سيني عددي
    'chart-data-4': {'x': [1, 2, 3, 4], 'xMax': 4.5, 'xStep': 0.5, 'yMax': 6, 'yStep': 1,
                     'series': [{'color': '#265C80', 'values': [4.3, 2.5, 3.5, 4.5]}, {'color': '#469DB0', 'values': [2.4, 4.4, 1.8, 2.8]}, {'color': '#E28643', 'values': [2, 2, 3, 5]}]},
}

EXTRA_SCRIPT = r"""  // ----- الرسوم: كل رسم يُقرأ من كتلة JSON بمعرّفه؛ X() يعكس الإحداثيات للعربية -----
  var NS = 'http://www.w3.org/2000/svg';
  function J(id) { return JSON.parse(document.getElementById(id).textContent); }
  function E(tag, a, p) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function host(id) {
    var sv = document.querySelector('svg[data-chart="' + id + '"]'); while (sv.firstChild) sv.removeChild(sv.firstChild);
    var W = +sv.getAttribute('width'), s = E('g', { style: 'direction:ltr' }, sv); // اتجاه LTR داخل الرسم فتبقى text-anchor هندسية
    return { s: s, W: W, X: function (x) { return RTL ? W - x : x; },
      T: function (x, y, str, o) { o = o || {}; var an = o.anchor || 'middle'; if (RTL && an !== 'middle') an = an === 'start' ? 'end' : 'start';
        var t = E('text', { x: RTL ? W - x : x, y: y, 'font-size': o.size || 15, fill: o.fill || '#595959', 'text-anchor': an, 'dominant-baseline': 'central', 'font-weight': o.weight || 400 }, s); t.textContent = str; return t; } };
  }
  function num(v) { return String(v); }
  function smooth(pts) {
    var d = 'M' + pts[0][0] + ',' + pts[0][1];
    for (var i = 0; i < pts.length - 1; i++) { var p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
      d += ' C' + (p1[0] + (p2[0] - p0[0]) / 6) + ',' + (p1[1] + (p2[1] - p0[1]) / 6) + ' ' + (p2[0] - (p3[0] - p1[0]) / 6) + ',' + (p2[1] - (p3[1] - p1[1]) / 6) + ' ' + p2[0] + ',' + p2[1]; }
    return d;
  }
  // 1) رسم عنكبوتي (شريحة الكفاءات)
  (function () { var d = J('chart-data'), h = host('chart-data'), cx = 278, cy = 291, R = 240, n = d.axes.length;
    function pt(i, v) { var a = -Math.PI / 2 + i * 2 * Math.PI / n, r = v / d.max * R; return [h.X(cx + r * Math.cos(a)), cy + r * Math.sin(a)]; }
    for (var v = d.step; v <= d.max; v += d.step) { var ps = []; for (var i = 0; i < n; i++) ps.push(pt(i, v).join(',')); E('polygon', { points: ps.join(' '), fill: 'none', stroke: '#D9D9D9', 'stroke-width': 1 }, h.s); }
    for (var v2 = 0; v2 <= d.max; v2 += d.step) h.T(cx - 15, cy - v2 / d.max * R, num(v2), { anchor: 'end', size: 15 });
    d.axes.forEach(function (a, i) { var p = pt(i, d.max + 3.6); E('text', { x: p[0], y: p[1], 'font-size': 15, 'font-weight': 700, fill: '#595959', 'text-anchor': 'middle', 'dominant-baseline': 'central' }, h.s).textContent = a; });
    d.series.forEach(function (s) { var ps = s.values.map(function (v, i) { return pt(i, v); });
      E('polygon', { points: ps.map(function (p) { return p.join(','); }).join(' '), fill: 'none', stroke: s.color, 'stroke-width': 2.6, 'stroke-dasharray': '1.5 3.5', 'stroke-linecap': 'round' }, h.s);
      ps.forEach(function (p) { E('circle', { cx: p[0], cy: p[1], r: 6.5, fill: s.color }, h.s); }); });
    // وسيلة الإيضاح أسفل الرسم
    var lx = cx - 80; d.series.forEach(function (s, j) { var x = lx + j * 98, y = 540;
      E('line', { x1: h.X(x), y1: y, x2: h.X(x + 34), y2: y, stroke: s.color, 'stroke-width': 2.6, 'stroke-dasharray': '1.5 3.5', 'stroke-linecap': 'round' }, h.s);
      E('circle', { cx: h.X(x + 17), cy: y, r: 5, fill: s.color }, h.s); h.T(x + 39, y, s.name, { anchor: 'start', size: 15 }); });
  })();
  // 2) حلقة (شريحة المؤشرات)
  (function () { var d = J('chart-data-2'), h = host('chart-data-2'), cx = 154, cy = 154, r1 = 143, r0 = 94, tot = d.values.reduce(function (a, b) { return a + b; }, 0), a0 = 0;
    function P(a, r) { return [h.X(cx + r * Math.sin(a)), cy - r * Math.cos(a)]; }
    d.values.forEach(function (v, i) { var a1 = a0 + v / tot * 2 * Math.PI, big = a1 - a0 > Math.PI ? 1 : 0, sw = RTL ? 0 : 1;
      var p1 = P(a0, r1), p2 = P(a1, r1), p3 = P(a1, r0), p4 = P(a0, r0);
      E('path', { d: 'M' + p1 + ' A' + r1 + ',' + r1 + ' 0 ' + big + ' ' + sw + ' ' + p2 + ' L' + p3 + ' A' + r0 + ',' + r0 + ' 0 ' + big + ' ' + (1 - sw) + ' ' + p4 + 'Z', fill: d.colors[i] }, h.s); a0 = a1; });
    E('circle', { cx: cx, cy: cy, r: 78, fill: '#fff', stroke: '#D9D9D9', 'stroke-width': 1 }, h.s);
  })();
  // 3) أعمدة مجمّعة (شريحة المؤشرات)
  (function () { var d = J('chart-data-3'), h = host('chart-data-3'), base = 211, top = 16, k = (base - top) / d.max, x0 = 47, x1 = 642, gw = (x1 - x0) / d.categories.length;
    d.ticks.forEach(function (t) { var y = base - t * k; E('line', { x1: h.X(x0), y1: y, x2: h.X(x1), y2: y, stroke: '#D9D9D9', 'stroke-width': 1 }, h.s); h.T(32, y, num(t), { anchor: 'end' }); });
    d.categories.forEach(function (c, i) { var gc = x0 + gw * (i + .5), n = d.series.length, bw = 26, gap = 6, start = gc - (n * bw + (n - 1) * gap) / 2;
      d.series.forEach(function (s, j) { var bh = s.values[i] * k, x = start + j * (bw + gap); E('rect', { x: RTL ? h.W - x - bw : x, y: base - bh, width: bw, height: bh, fill: s.color }, h.s); });
      h.T(gc, 234, c); });
  })();
  // 4) خطوط ناعمة (شريحة الاتجاهات)
  (function () { var d = J('chart-data-4'), h = host('chart-data-4'), x0 = 48, x1 = 686, y0 = 272, y1 = 17, kx = (x1 - x0) / d.xMax, ky = (y0 - y1) / d.yMax;
    for (var v = 0; v <= d.yMax + 1e-9; v += d.yStep) { var y = y0 - v * ky; E('line', { x1: h.X(x0), y1: y, x2: h.X(x1), y2: y, stroke: '#D9D9D9', 'stroke-width': 1 }, h.s); h.T(32, y, num(v), { anchor: 'end' }); }
    for (var u = 0; u <= d.xMax + 1e-9; u += d.xStep) h.T(x0 + u * kx, 296, num(Math.round(u * 10) / 10));
    d.series.forEach(function (s) { var ps = s.values.map(function (v, i) { return [h.X(x0 + d.x[i] * kx), y0 - v * ky]; });
      E('path', { d: smooth(ps), fill: 'none', stroke: s.color, 'stroke-width': 3 }, h.s);
      ps.forEach(function (p) { E('circle', { cx: p[0], cy: p[1], r: 3.6, fill: s.color }, h.s); }); });
  })();
"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'hr', 'icon': '🧑‍💼',
    'name': 'مراجعة أداء الموظفين', 'nameEn': 'Employee Performance Review',
    'description': 'سبع عشرة شريحة لمراجعة الأداء: ملخص، إطار تقييم، كفاءات، مؤشرات واتجاهات، نقاط قوة ونمو، خطة تطوير ومكافآت',
    'descriptionEn': '17 slides: summary, evaluation framework, competencies, KPIs and trends, strengths, growth, development plan, rewards',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'فاصل القسم', 'titleEn': 'Section Divider'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'إطار تقييم الأداء', 'titleEn': 'Performance Evaluation Framework'},
        {'title': 'الكفاءات الأساسية ومقاييس السلوك', 'titleEn': 'Core Competencies & Behavioral Metrics', 'needsData': True},
        {'title': 'مؤشرات الأداء الرئيسية', 'titleEn': 'Key Performance Indicators', 'needsData': True},
        {'title': 'اتجاهات الإنتاجية', 'titleEn': 'Productivity Trends', 'needsData': True},
        {'title': 'نقاط القوة والإسهامات', 'titleEn': 'Strengths & Core Contributions'},
        {'title': 'مجالات النمو وتطوير المهارات', 'titleEn': 'Areas for Growth & Skill Development'},
        {'title': 'آراء الزملاء', 'titleEn': 'Peer & Cross-Functional Feedback'},
        {'title': 'خارطة تطوير الموظفين', 'titleEn': 'Development & Upskilling Roadmap'},
        {'title': 'الأهداف القادمة', 'titleEn': 'Upcoming Objectives & Alignment'},
        {'title': 'التقدير والمكافآت', 'titleEn': 'Recognition & Rewards Summary', 'needsData': True},
        {'title': 'الخطوات التالية', 'titleEn': 'Next Steps'},
        {'title': 'الأسئلة والأجوبة', 'titleEn': 'Q&A'},
        {'title': 'الشكر والتواصل', 'titleEn': 'Thank You'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ أرقام الرسوم (العنكبوتي والحلقة والأعمدة والخطوط) في كتل JSON بالمعرّفات chart-data وchart-data-2 وchart-data-3 وchart-data-4.',
}
