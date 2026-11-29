# -*- coding: utf-8 -*-
# نموذج «اتخاذ القرار في ظل عدم اليقين»: أربع عشرة شريحة بالأزرق والأخضر — غلاف، بطاقات، دائرة متفرعة، بطاقات مرقّمة،
# إطار عملية من خمس دوائر، مصفوفة بمحورين، جداول معايير القرار، شجرة قرار، رسم خطي، رسم أعمدة مكدّسة، شرائط مبادئ، وتواصل.
KEY = 'sl-decision-making-under-uncertainty'
TITLE = {'ar': 'اتخاذ القرار في ظل عدم اليقين', 'en': 'Decision Making Under Uncertainty'}
COMMENT = 'نموذج «اتخاذ القرار في ظل عدم اليقين»: زخارف زاوية زرقاء وخضراء ثابتة، عناوين زرقاء بجزء غامق، بطاقات وجداول ورسمان من كتلتي chart-data وchart-data-2. الأشكال الزخرفية غير المتماثلة في SVG بعرض الإطار تنعكس في العربية.'
VARS = '--ink: #000000; --ink-2: #222222; --accent: #004BA8; --blue: #004BA8; --navy: #02367F; --green: #8DE96A; --green-d: #3A9A1E; --lblue: #BBD9FF; --rblue: #D6E8FF; --lgreen: #D1F6C3; --teal: #007C76; --gray: #D9D9D9; --bg: #FFFFFF;'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  /* اتجاه التدرّجات الأفقية: يبدأ اللون من جهة البداية */
  .frame { --gd: 90deg; }
  html[dir="rtl"] .frame { --gd: 270deg; }
  html[dir="rtl"] .mir, html[dir="rtl"] .flip { transform: scaleX(-1); }
  .full { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; pointer-events: none; }
  bdi { unicode-bidi: isolate; }
  /* زخارف الزوايا المشتركة */
  .cn-b { position: absolute; top: 0; inset-inline-end: 35px; width: 80px; height: 57px; background: var(--blue); border-end-start-radius: 30px; z-index: 3; }
  .cn-g { position: absolute; top: 0; inset-inline-end: 0; width: 35px; height: 57px; background: var(--green); z-index: 3; }
  .sq { position: absolute; bottom: 0; inset-inline-start: 0; width: 35px; height: 57px; background: var(--blue); z-index: 3; }
  .sq.g { background: var(--green); }
  /* الرأس والعنوان */
  .biz { position: absolute; top: 72px; inset-inline-start: 43px; margin: 0; font-size: 17px; line-height: 22px; letter-spacing: 3.3px; font-weight: 400; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .biz { letter-spacing: 0; font-size: 19px; }
  .ttl { position: absolute; top: 112px; inset-inline-start: 43px; margin: 0; font-size: 45px; line-height: 57px; font-weight: 400; color: var(--blue); letter-spacing: -0.3px; white-space: nowrap; }
  .ttl b { font-weight: 700; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-size: 44px; }
  .lead { position: absolute; margin: 0; font-size: 21.5px; line-height: 29px; color: var(--ink); }
  html[lang="ar"] .lead { font-size: 22px; }
  /* بند مرقّم: رقم أخضر + عنوان + نص */
  .nb { position: absolute; }
  .nb .n { display: block; font-size: 20px; line-height: 26px; color: #4CC72A; }
  .nb h3 { margin: 16px 0 0; padding-inline-start: 4px; font-size: 19px; line-height: 23px; font-weight: 700; color: var(--blue); }
  .nb p { margin: 0; padding-inline-start: 4px; font-size: 16.5px; line-height: 23px; color: var(--ink); }
  .rule { position: absolute; height: 1px; background: #000; }
  .ic-ar { display: inline-block; flex: none; }
  .ic-ar svg { width: 100%; height: 100%; }

  /* 1 — الغلاف */
  .s1 .c-g { position: absolute; top: 0; inset-inline-start: 0; width: 72px; height: 118px; background: var(--green); }
  .s1 .c-b { position: absolute; top: 0; inset-inline-start: 72px; width: 165px; height: 118px; background: var(--blue); border-end-end-radius: 60px; }
  .s1 .c-l { position: absolute; top: 0; inset-inline-end: 0; width: 413px; height: 210px; background: var(--lblue); border-end-start-radius: 95px; }
  .s1 .logo { position: absolute; top: 72px; inset-inline-start: 972px; width: 60px; height: 66px; color: var(--blue); }
  .logo-t { position: absolute; margin: 0; font-size: 15px; line-height: 19px; letter-spacing: 2.6px; color: var(--blue); }
  html[lang="ar"] .logo-t { letter-spacing: 0; font-size: 17px; line-height: 22px; }
  .s1 .logo-t { top: 86px; inset-inline-start: 1063px; }
  .s1 .hero { position: absolute; top: 276px; inset-inline-start: 0; width: 867px; height: 444px; background: var(--blue); border-start-end-radius: 90px; }
  .s1 .c-gb { position: absolute; bottom: 0; inset-inline-start: 0; width: 113px; height: 57px; background: var(--green); border-start-end-radius: 30px; }
  .s1 h1 { position: absolute; top: 386px; inset-inline-start: 58px; margin: 0; color: #fff; font-size: 56px; line-height: 72px; font-weight: 400; white-space: nowrap; letter-spacing: -0.5px; }
  .s1 h1 b { font-weight: 700; }
  .s1 .sub { position: absolute; top: 541px; inset-inline-start: 60px; margin: 0; color: var(--green); font-size: 30px; line-height: 40px; letter-spacing: 3px; white-space: nowrap; }
  html[lang="ar"] .s1 h1 { letter-spacing: 0; line-height: 76px; top: 378px; }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; }
  .s1 .intro { position: absolute; top: 403px; inset-inline-start: 898px; width: 320px; margin: 0; font-size: 22.5px; line-height: 29px; color: var(--ink); }
  .s1 .gl { position: absolute; top: 541px; inset-inline-start: 898px; width: 75px; height: 3px; background: var(--green); }
  .s1 .date { position: absolute; top: 590px; inset-inline-start: 898px; margin: 0; font-size: 22.5px; line-height: 30px; font-weight: 700; color: var(--blue); }

  /* 2 — بطاقات */
  .s2 .ttl { top: 112px; }
  .card { position: absolute; width: 302px; border-radius: 40px; }
  .card .ic-ar { position: absolute; top: 21px; inset-inline-start: 233px; width: 46px; height: 46px; }
  .card h3 { position: absolute; top: 65px; inset-inline-start: 22px; width: 240px; margin: 0; font-size: 22px; line-height: 28px; font-weight: 700; }
  .card p { position: absolute; top: 153px; inset-inline-start: 22px; width: 260px; margin: 0; font-size: 18px; line-height: 23px; }
  .card ul { position: absolute; top: 207px; inset-inline-start: 26px; margin: 0; padding: 0; list-style: none; }
  .card li { display: flex; align-items: center; gap: 19px; height: 37px; font-size: 15px; line-height: 20px; }
  .card li .ic-ar { position: static; width: 17px; height: 17px; }
  .s2 .k1 { top: 315px; inset-inline-start: 50px; height: 323px; background: var(--lblue); }
  .s2 .k1 h3 { color: var(--blue); } .s2 .k1 .ic-ar { color: #5C9DFF; }
  .s2 .k2 { top: 315px; inset-inline-start: 417px; height: 323px; background: var(--lgreen); }
  .s2 .k2 h3 { color: var(--green-d); } .s2 .k2 .ic-ar { color: #6FDD47; }
  .s2 .k3 { top: 118px; inset-inline-start: 795px; height: 325px; background: var(--blue); color: #fff; }
  .s2 .k3 h3 { top: 71px; font-size: 20px; line-height: 25px; } .s2 .k3 p { top: 158px; } .s2 .k3 ul { top: 214px; } .s2 .k3 > .ic-ar { color: #8FBEFF; } .s2 .k3 li .ic-ar { color: #BBD9FF; }
  .s2 .k1 li .ic-ar { color: var(--blue); } .s2 .k2 li .ic-ar { color: var(--green-d); }
  .s2 .stm { position: absolute; top: 483px; inset-inline-start: 819px; width: 400px; margin: 0; font-size: 25.5px; line-height: 32px; font-weight: 700; color: var(--ink); }
  .s2 .bar { position: absolute; top: 576px; inset-inline-start: 819px; width: 101px; height: 10px; border-radius: 5px; background: var(--blue); }

  /* 3 — تحدي عدم اليقين */
  .stat { position: absolute; width: 175px; }
  .stat b { display: block; font-size: 42px; line-height: 50px; font-weight: 700; color: var(--ink); padding-inline-start: 3px; }
  .stat i { display: block; height: 1px; background: #000; margin-top: 16px; }
  .stat p { margin: 20px 0 0; padding-inline-start: 4px; width: 165px; font-size: 16.5px; line-height: 23px; color: var(--ink); }
  .s3 .ctr { position: absolute; top: 300px; inset-inline-start: 527px; width: 236px; margin: 0; text-align: center; font-size: 27px; line-height: 39px; font-weight: 700; color: var(--blue); }
  .s3 .br { position: absolute; inset-inline-start: 966px; width: 212px; margin: 0; font-size: 16.5px; line-height: 23px; color: var(--ink); }

  /* 4 — بطاقات مرقّمة */
  .s4 .ttl b { display: block; }
  .s4 .pc { position: absolute; top: 247px; width: 327px; height: 389px; border-radius: 10px; overflow: hidden; color: #fff; text-align: center; }
  .s4 .pc h3 { position: absolute; top: 38px; inset-inline-start: 0; width: 100%; margin: 0; padding: 0 62px; font-size: 24px; line-height: 32px; font-weight: 700; }
  .s4 .pc i { position: absolute; top: 113px; inset-inline-start: 60px; width: 182px; height: 1px; background: currentColor; opacity: .9; }
  .s4 .pc p { position: absolute; top: 150px; inset-inline-start: 40px; width: 247px; margin: 0; font-size: 16.5px; line-height: 23px; }
  .s4 .pc .ring { position: absolute; top: 299px; inset-inline-start: 66px; width: 182px; height: 182px; border-radius: 50%; background: #fff; }
  .s4 .pc .ring::before { content: ''; position: absolute; inset: 12px; border-radius: 50%; background: linear-gradient(180deg, var(--rc) 0%, #fff 75%); }
  .s4 .pc .ring span { position: absolute; top: 43px; inset-inline-start: 0; width: 100%; font-size: 29px; line-height: 40px; color: var(--ink); }
  .s4 .p1 { inset-inline-start: 111px; background: var(--blue); --rc: #BDD8FE; } .s4 .p1 .ring { inset-inline-start: 66px; }
  .s4 .p2 { inset-inline-start: 477px; background: var(--teal); --rc: #7FD0DF; } .s4 .p2 .ring { inset-inline-start: 66px; }
  .s4 .p3 { inset-inline-start: 842px; background: var(--green); color: var(--ink); --rc: #CFF4C1; } .s4 .p3 .ring { inset-inline-start: 67px; }

  /* 5 — إطار عملية القرار */
  .s5 .ci { position: absolute; top: 208px; width: 264px; height: 264px; border-radius: 50%; box-shadow: 10px 16px 22px rgb(0 0 0 / .12); }
  .s5 .ci .o { position: absolute; inset: 0; border-radius: 50%; background: linear-gradient(var(--gd), var(--c1) 0%, var(--c2) 55%, #fff 100%); }
  .s5 .ci .w { position: absolute; inset: 15px; border-radius: 50%; background: #fff; }
  .s5 .ci .d { position: absolute; inset: 22px; border-radius: 50%; background: linear-gradient(var(--gd), var(--c1) 0%, #fff 100%); box-shadow: inset 0 6px 0 var(--c3); }
  .s5 .ci h3 { position: absolute; top: 0; inset-inline-start: 0; width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; text-align: center; margin: 0; padding: 0 30px; font-size: 24.5px; line-height: 32px; font-weight: 700; color: var(--blue); }
  .s5 .gr { --c1: #B9F0A2; --c2: #DDF8D2; --c3: #BDF0A9; } .s5 .bl { --c1: #B5D2FA; --c2: #D7E7FD; --c3: #B9D5FE; }
  .s5 .x1 { inset-inline-start: 48px; z-index: 5; } .s5 .x2 { inset-inline-start: 290px; z-index: 4; } .s5 .x3 { inset-inline-start: 525px; z-index: 3; } .s5 .x4 { inset-inline-start: 752px; z-index: 2; } .s5 .x5 { inset-inline-start: 973px; z-index: 1; }
  .s5 .ct { position: absolute; top: 507px; width: 160px; margin: 0; text-align: center; font-size: 16.5px; line-height: 22.5px; color: var(--ink); }

  /* 6 — المصفوفة */
  .cell { position: absolute; width: 212px; height: 111px; border-radius: 20px; text-align: center; }
  .cell h4 { margin: 0; padding-top: var(--pt, 28px); font-size: 17.5px; line-height: 24px; font-weight: 700; color: var(--ink); }
  .cell p { margin: 7px auto 0; width: 150px; font-size: 15.5px; line-height: 19.5px; color: var(--ink-2); }
  .cell.v.g { background: linear-gradient(180deg, #D7F7CB 0%, #fff 100%); }
  .cell.v.y { background: linear-gradient(180deg, #DBDBDB 0%, #fff 100%); }
  .cell.v.b { background: linear-gradient(180deg, #C3DDFE 0%, #fff 100%); }
  .cell.h.g { background: linear-gradient(var(--gd), #D7F7CB 0%, #E5FAE0 40%, #fff 100%); }
  .cell.h.b { background: linear-gradient(var(--gd), #BED9FE 0%, #D8E8FE 45%, #fff 100%); }
  .s6 .ylab { position: absolute; width: 140px; height: 20px; margin: 0; text-align: center; font-size: 15px; line-height: 20px; color: var(--ink); transform: rotate(-90deg); white-space: nowrap; }
  .s6 .yh { position: absolute; top: 377px; inset-inline-start: 412px; width: 160px; height: 46px; margin: 0; text-align: center; font-size: 18px; line-height: 23px; font-weight: 700; color: var(--ink); transform: rotate(-90deg); }
  .s6 .xl { position: absolute; top: 616px; margin: 0; font-size: 15px; line-height: 20px; color: var(--ink); white-space: nowrap; }
  .s6 .xh { position: absolute; top: 615px; inset-inline-start: 731px; width: 300px; margin: 0; text-align: center; font-size: 18px; line-height: 24px; font-weight: 700; color: var(--ink); }

  /* 7، 8، 9 — الجداول */
  .tb { position: absolute; border-collapse: collapse; table-layout: fixed; font-size: 19px; color: var(--ink); }
  .tb td, .tb th { padding: 0 10px; white-space: nowrap; font-weight: 400; text-align: start; }
  .tb th { font-weight: 700; }
  .tb .band th { background: var(--blue); color: #fff; text-align: center; height: 38px; }
  .tb .z td { background: var(--rblue); }
  .tb .cur { display: inline-block; width: 36px; }
  .s7 .tb { top: 204px; inset-inline-start: 35px; width: 832px; }
  .s7 .tb .hd th { height: 50px; }
  .s7 .tb td { height: 75.5px; }
  .s7 .tb td:not(:first-child) { padding-inline-start: 14px; }
  .s7 .pane { position: absolute; top: 57px; inset-inline-end: 0; width: 413px; height: 663px; background: var(--blue); border-start-start-radius: 90px; }
  .s7 .lead { top: 151px; inset-inline-start: 905px; width: 320px; color: #fff; }
  .s7 .nb h3, .s7 .nb p { color: #fff; } .s7 .nb h3 { font-size: 19px; }
  .s7 .rule { background: #6FDD47; }
  .s8 .tb { top: 204px; inset-inline-start: 39px; width: 1202px; font-size: 19px; }
  .s8 .tb th, .s8 .tb td { text-align: center; padding: 0; }
  .s8 .tb .c0 { text-align: end; padding-inline-end: 10px; }
  .s8 .tb .hd th { height: 39px; }
  .s8 .tb .hd .dk { background: var(--navy); color: #fff; }
  .s8 .tb .hd .gn { background: var(--green); }
  .s8 .tb td { height: 49px; }
  .s8 .tb td.last { font-weight: 700; }
  .s8 .tb .z td.last { background: var(--lgreen); }
  .s8 .tb .band .e { background: transparent; }
  .s8 .box { position: absolute; top: 511px; inset-inline-start: 35px; width: 1210px; height: 151px; background: var(--blue); }
  .s8 .lead { top: 538px; inset-inline-start: 61px; width: 330px; color: #fff; }
  .s8 .nb h3, .s8 .nb p { color: #fff; }
  .s9 .tb { top: 204px; inset-inline-start: 413px; width: 832px; }
  .s9 .tb .hd th { height: 50px; }
  .s9 .tb td { height: 75.5px; }
  .s9 .tb .r { text-align: end; }
  .s9 .rule { background: #D9D9D9; }

  /* 10 — شجرة القرار */
  .s10 .root { position: absolute; top: 374px; inset-inline-start: 65px; width: 273px; height: 106px; border-radius: 14px; background: var(--blue); color: #fff; display: flex; align-items: center; justify-content: center; text-align: center; margin: 0; padding: 0 50px; font-size: 18.5px; line-height: 25px; font-weight: 700; }
  .s10 .nd { position: absolute; width: 136px; margin: 0; text-align: center; font-size: 16.5px; line-height: 23px; color: var(--ink); }
  .s10 .bx { position: absolute; width: 245px; height: 76px; border: 3px solid var(--gray); border-radius: 12px; display: flex; align-items: center; justify-content: center; text-align: center; margin: 0; padding: 0 50px; font-size: 16.5px; line-height: 23px; color: var(--ink); }
  .s10 .bx.on { border-color: var(--blue); }
  .s10 .tw { position: absolute; inset-inline-start: 936px; width: 29px; height: 29px; color: #D3D3D3; }

  /* 11 و12 — الرسوم */
  .ch-h { position: absolute; margin: 0; font-size: 19px; line-height: 24px; font-weight: 700; color: var(--ink); }
  .ch-t { position: absolute; margin: 0; font-size: 16.5px; line-height: 22px; color: var(--ink); }
  .ch-l { position: absolute; height: 1px; background: #1A3E73; }
  .chart { direction: ltr; }
  .chart text { font-size: 14px; fill: #595959; font-family: var(--font); }
  .legend { position: absolute; display: flex; gap: 46px; justify-content: center; font-size: 14.5px; line-height: 20px; color: #595959; }
  .legend span { display: inline-flex; align-items: center; gap: 4px; }
  .legend .ln { display: inline-block; width: 30px; height: 3px; position: relative; }
  .legend .ln::after { content: ''; position: absolute; top: -2px; inset-inline-start: 12px; width: 7px; height: 7px; border-radius: 50%; background: inherit; }
  .legend .sw { display: inline-block; width: 10px; height: 10px; }
  .s11 .panel { position: absolute; top: 383px; inset-inline-start: 0; width: 489px; height: 280px; background: var(--blue); border-start-end-radius: 90px; }
  .s11 .gs { position: absolute; top: 383px; inset-inline-start: 0; width: 35px; height: 280px; background: var(--green); }
  .s11 .nb .n { font-size: 28px; line-height: 34px; }
  .s11 .nb h3 { margin-top: 14px; color: #fff; font-size: 19.5px; }
  .s11 .nb p { color: #fff; font-size: 17.5px; width: 190px; line-height: 22px; }
  .s12 .nb p { width: 170px; }
  .s12 .rule { background: #D9D9D9; }

  /* 13 — شرائط المبادئ */
  .s13 .bd { position: absolute; height: 135px; border-radius: 68px 0 0 68px; background: linear-gradient(var(--gd), var(--c) 0%, var(--c) 16%, #fff 100%); }
  html[dir="rtl"] .s13 .bd { border-radius: 0 68px 68px 0; }
  .s13 .bd.g { --c: #B9F0A4; } .s13 .bd.b { --c: #BCD9FF; }
  .s13 .bd .num { position: absolute; top: 19px; inset-inline-start: 16px; width: 97px; height: 97px; border-radius: 50%; background: #fff; display: grid; place-items: center; font-size: 30px; font-weight: 700; color: var(--ink); }
  .s13 .bd h3 { position: absolute; top: 0; inset-inline-start: 130px; width: 150px; height: 135px; display: flex; align-items: center; margin: 0; font-size: 19.5px; line-height: 25px; font-weight: 700; color: var(--ink); }
  .s13 .bd p { position: absolute; top: 0; height: 135px; display: flex; align-items: center; margin: 0; font-size: 16.5px; line-height: 23px; color: var(--ink); }

  /* 14 — التواصل */
  .s14 .ttl { top: 109px; font-size: 56px; line-height: 70px; }
  .s14 .ttl b { display: block; }
  .s14 .panel { position: absolute; top: 508px; inset-inline-start: 0; width: 417px; height: 212px; background: var(--blue); border-start-end-radius: 90px; }
  .s14 .logo { position: absolute; top: 547px; inset-inline-start: 49px; width: 60px; height: 66px; color: #fff; }
  .s14 .logo-t { top: 561px; inset-inline-start: 140px; color: #fff; }
  .s14 .st { position: absolute; }
  .s14 .st .ico { position: absolute; width: 37px; height: 37px; color: var(--blue); }
  .s14 .st h3 { position: absolute; margin: 0; font-size: 17.5px; line-height: 22px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s14 .st p { position: absolute; margin: 0; font-size: 15px; line-height: 20px; color: var(--ink); white-space: nowrap; }"""

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="stepbar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".35" stop-color="#EDEDED"/><stop offset="1" stop-color="#D6D6D6"/></linearGradient>'
               '<linearGradient id="stepsh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DADADA"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="stepshx" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".25" stop-color="#fff" stop-opacity="0"/></linearGradient>'
               '</defs>')

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="10.6"/><path d="M6.8 12h10M12.6 7.8 16.8 12l-4.2 4.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW_SM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M6.8 12h10M12.6 7.8 16.8 12l-4.2 4.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LOGO = '<svg viewBox="0 0 60 66" aria-hidden="true"><path transform="rotate(-9 30 33)" d="M9 9.5C22 3.5 42 3 53.5 8.5 57.5 24 57 42 52.5 57.5 39 63.5 19 63 7.5 57 4 42 4.5 24 9 9.5Z" fill="none" stroke="currentColor" stroke-width="10" stroke-linejoin="round"/></svg>'
ICONS = {
    'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M3 9.5 12 3l9 6.5V21H3z"/><path d="M3 9.5 12 16l9-6.5"/><path d="M6.5 11.5V5.2h11v6.3" fill="#fff"/><path d="M8.6 7.5h6.8M8.6 9.8h6.8M8.6 12h4" stroke-linecap="round"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 3.2 9 2.4l2.2 4.7-1.9 1.4c.6 2.5 2.2 4.6 4.4 6.1l1.9-1.3 4 3.2-1.4 2.2c-1 1.4-3 1.8-4.6.9-4.6-2.6-7.7-6.9-8.6-11.9-.3-1.4.3-2.3 1.6-2.5z"/><path d="M14 3.5a7 7 0 0 1 6.5 6.5M14 6.4a4.2 4.2 0 0 1 3.6 3.6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    'city': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M1.5 21V10h6v11zM8.5 21V4.5h7V21zM16.5 21V8h6v13z"/><g fill="#fff"><rect x="3" y="12" width="1.4" height="1.6"/><rect x="5" y="12" width="1.4" height="1.6"/><rect x="3" y="15" width="1.4" height="1.6"/><rect x="5" y="15" width="1.4" height="1.6"/><rect x="10" y="6.5" width="1.5" height="1.7"/><rect x="12.6" y="6.5" width="1.5" height="1.7"/><rect x="10" y="10" width="1.5" height="1.7"/><rect x="12.6" y="10" width="1.5" height="1.7"/><rect x="10" y="13.5" width="1.5" height="1.7"/><rect x="12.6" y="13.5" width="1.5" height="1.7"/><rect x="18" y="10" width="1.4" height="1.6"/><rect x="20" y="10" width="1.4" height="1.6"/><rect x="18" y="13" width="1.4" height="1.6"/><rect x="20" y="13" width="1.4" height="1.6"/><rect x="11" y="17.5" width="2" height="3.5"/></g></svg>',
    'globe': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9.6"/><ellipse cx="12" cy="12" rx="4.3" ry="9.6"/><path d="M2.4 12h19.2M12 2.4v19.2M4 7h16M4 17h16"/></svg>',
}

CHROME = '<div class="cn-b"></div><div class="cn-g"></div>'
SQ = '<div class="sq"></div>'
BIZ = '<p class="biz">§BIZ§</p>'


def head(title):
    return CHROME + SQ + BIZ + '<h1 class="ttl">' + title + '</h1>'


def nb(x, y, n, h, p, wide=None):
    # بند مرقّم: x وy موضع الرقم
    st = 'top:%dpx; inset-inline-start:%dpx;%s' % (y, x, (' width:%dpx;' % wide) if wide else '')
    return '<div class="nb" style="%s"><span class="n">%s</span><h3>%s</h3><p>%s</p></div>' % (st, n, h, p)


def rule(x, y, w):
    return '<div class="rule" style="top:%dpx; inset-inline-start:%dpx; width:%dpx;"></div>' % (y, x, w)


# ---------- 1 الغلاف ----------
S1 = ('<div class="c-g"></div><div class="c-b"></div><div class="c-l"></div>'
      '<div class="logo">' + LOGO + '</div><p class="logo-t">§LOGO1§<br>§LOGO2§</p>'
      '<div class="hero"></div><div class="c-gb"></div>'
      '<h1><b>§C1§</b><br>§C2§</h1><p class="sub">§C3§</p>'
      '<p class="intro">§INTRO§</p><div class="gl"></div><p class="date">§DATE§</p>')


# ---------- 2 بطاقات ----------
def card(k, hk, pk):
    li = ''.join('<li><span class="ic-ar flip">%s</span><span>§BUL§</span></li>' % ARROW_SM for _ in range(2))
    return '<div class="card %s"><span class="ic-ar flip">%s</span><h3>§%s§</h3><p>§%s§</p><ul>%s</ul></div>' % (k, ARROW, hk, pk, li)


S2 = (head('§T2§') + '<p class="lead" style="top:198px; inset-inline-start:48px; width:520px;">§L2§</p>'
      + card('k1', 'HTP', 'TXS') + card('k2', 'HTP', 'TXS') + card('k3', 'HTP', 'TXS')
      + '<p class="stm">§STM§</p><div class="bar"></div>')


# ---------- 3 الدائرة المتفرعة ----------
def branch_path(y, vx):
    y0, x0 = 360, 831
    if y == 360:
        return 'M%d,360 L930,360' % x0
    s = -1 if y < 360 else 1
    return ('M{x0},360 C{a},360 {vx},{b} {vx},{c} L{vx},{d} C{vx},{e} {f},{y} 930,{y}'
            .format(x0=x0, a=vx - 15, vx=vx, b=360 + s * 8, c=360 + s * 45, d=y - s * 40, e=y - s * 12, f=vx + 20, y=y))


S3_SVG = ('<svg class="full mir" viewBox="0 0 1280 720" aria-hidden="true">'
          '<circle cx="645" cy="360" r="186" fill="none" stroke="#6FDD47" stroke-width="3" stroke-dasharray="0.1 6" stroke-linecap="round"/>'
          '<circle cx="645" cy="360" r="158" fill="none" stroke="#004BA8" stroke-width="5"/>'
          + ''.join('<path d="%s" fill="none" stroke="#004BA8" stroke-width="2.6"/>' % branch_path(y, vx)
                    for y, vx in ((118, 880), (220, 897), (360, 0), (498, 897), (602, 880)))
          + '</svg>')

S3 = (head('<b>§T3A§<br>§T3B§</b>') + '<p class="lead" style="top:258px; inset-inline-start:44px; width:320px;">§LONG§</p>'
      + '<div class="stat" style="top:422px; inset-inline-start:43px;"><b><bdi dir="ltr">100+</bdi></b><i></i><p>§SM§</p></div>'
      + '<div class="stat" style="top:422px; inset-inline-start:271px;"><b><bdi dir="ltr">46%</bdi></b><i></i><p>§SM§</p></div>'
      + S3_SVG + '<p class="ctr">§HST§</p>'
      + ''.join('<p class="br" style="top:%dpx;">§BR§</p>' % (y - 23) for y in (118, 220, 360, 498, 602)))

# ---------- 4 بطاقات مرقّمة ----------
S4 = (head('<b>§T4A§</b>§T4B§')
      + ''.join('<div class="pc p%d"><h3>§HTP§</h3><i></i><p>§TXS§</p><div class="ring"><span>0%d</span></div></div>' % (i, i) for i in (1, 2, 3)))

# ---------- 5 إطار العملية ----------
S5 = (head('<b>§T5§</b>')
      + ''.join('<div class="ci %s x%d"><div class="o"></div><div class="w"></div><div class="d"></div><h3>§P5_%d§</h3></div>' % ('gr' if i % 2 else 'bl', i, i) for i in range(1, 6))
      + ''.join('<p class="ct" style="inset-inline-start:%dpx;">§SM§</p>' % (cx - 80) for cx in (168, 416, 648, 877, 1104)))

# ---------- 6 المصفوفة ----------
CELLS = [('v g', 201, 28), ('v y', 201, 28), ('v y', 201, 28),
         ('v b', 342, 32), ('v g', 342, 32), ('v y', 342, 32),
         ('h b', 482, 18), ('h b', 482, 18), ('h g', 482, 18)]
S6_SVG = ('<svg class="full mir" viewBox="0 0 1280 720" aria-hidden="true"><g fill="none" stroke="#004BA8" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
          '<path d="M527,609 L527,190 M519,200 L527,187 L535,200"/><path d="M527,609 L1232,609 M1222,601 L1236,609 L1222,617"/></g></svg>')
S6 = (head('<b>§T6A§</b> §T6B§') + '<p class="lead" style="top:198px; inset-inline-start:42px; width:320px;">§LONG§</p>'
      + nb(43, 329, '01', '§HT§', '§TX1§') + rule(40, 455, 336) + nb(43, 482, '02', '§HT§', '§TX1§')
      + S6_SVG
      + ''.join('<div class="cell %s" style="top:%dpx; inset-inline-start:%dpx; --pt:%dpx;"><h4>§HH§</h4><p>§TXD§</p></div>' % (c, t, (542, 772, 1002)[i % 3], pt) for i, (c, t, pt) in enumerate(CELLS))
      + '<p class="ylab" style="top:240px; inset-inline-start:433px;">§ITH§</p><p class="ylab" style="top:540px; inset-inline-start:433px;">§ITH§</p>'
      + '<p class="yh">§IHH2§</p>'
      + '<p class="xl" style="inset-inline-start:536px;">§ITH§</p><p class="xh">§IHH§</p><p class="xl" style="inset-inline-end:53px;">§ITH§</p>')


# ---------- 7 جدول أقصى الأدنى ----------
def money(v):
    return '<span class="cur">$</span><bdi dir="ltr">%s</bdi>' % v


ROWS7 = [('200,000', '-163,000', '10,000'), ('100,000', '-30,000', '40,000'), ('25,000', '0', '0'), ('200,000', '0', '100,000')]
S7 = (CHROME.replace('<div class="cn-b"></div>', '') + '<div class="pane"></div><div class="cn-b"></div>' + BIZ + '<h1 class="ttl"><b>§T7A§</b> §T7B§</h1>'
      + '<table class="tb"><colgroup><col style="width:200px"><col style="width:231px"><col style="width:232px"><col style="width:169px"></colgroup>'
      + '<tr class="band"><th colspan="4">§HH§</th></tr><tr class="hd">' + '<th>§HH§</th>' * 4 + '</tr>'
      + ''.join('<tr%s><td>§ITX§</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (' class="z"' if i % 2 == 0 else '', money(a), money(b), money(c)) for i, (a, b, c) in enumerate(ROWS7))
      + '</table>'
      + '<p class="lead">§LONG§</p>'
      + nb(908, 329, '01', '§HT§', '§TX1§') + rule(903, 456, 312) + nb(908, 482, '02', '§HT§', '§TX1§'))

# ---------- 8 جدول الندم ----------
ROWS8 = [('7', '6', '23', '23'), ('10', '16', '0', '16'), ('0', '23', '24', '24'), ('16', '21', '4', '21')]
S8 = (CHROME + BIZ + '<h1 class="ttl"><b>§T8A§</b> §T8B§</h1>'
      + '<table class="tb">' + '<colgroup>' + '<col style="width:240px">' * 2 + '<col style="width:241px">' * 2 + '<col style="width:240px"></colgroup>'
      + '<tr class="band"><th class="e"></th><th colspan="3">§HH§</th><th class="e"></th></tr>'
      + '<tr class="hd"><th class="c0">§HH§</th><th class="dk">§HH§</th><th class="dk">§HH§</th><th class="dk">§HH§</th><th class="gn">§HH§</th></tr>'
      + ''.join('<tr%s><td class="c0">§ITX§</td><td>%s</td><td>%s</td><td>%s</td><td class="last">%s</td></tr>' % ((' class="z"' if i % 2 == 0 else '',) + r) for i, r in enumerate(ROWS8))
      + '</table><div class="box"></div><p class="lead">§LONG§</p>'
      + nb(459, 537, '01', '§HT§', '§TX1§').replace('<h3>', '<h3 style="margin-top:16px;">') + nb(790, 537, '02', '§HT§', '§TX1§'))

# ---------- 9 القيمة النقدية المتوقعة ----------
ROWS9 = [('$ 200,000', '$ -163,000', '$ 10,000'), ('$ 100,000', '$ -30,000', '$ 40,000'), ('$ 25,000', '0', '0'), ('$ 200,000', '0', '$ 100,000')]
S9 = (head('<b>§T9§</b>') + '<p class="lead" style="top:198px; inset-inline-start:42px; width:320px;">§LONG§</p>'
      + nb(43, 320, '01', '§HT§', '§TX1§') + rule(40, 443, 346) + nb(43, 474, '02', '§HT§', '§TX1§')
      + '<table class="tb"><colgroup><col style="width:237px"><col style="width:195px"><col style="width:231px"><col style="width:169px"></colgroup>'
      + '<tr class="band"><th colspan="4">§MKT§</th></tr><tr class="hd"><th>§ALT§</th><th class="r">§FAV§</th><th class="r">§UNF§</th><th class="r">§EMV§</th></tr>'
      + ''.join('<tr%s><td>§ITX§</td><td class="r"><bdi dir="ltr">%s</bdi></td><td class="r"><bdi dir="ltr">%s</bdi></td><td class="r"><bdi dir="ltr">%s</bdi></td></tr>' % ((' class="z"' if i % 2 == 0 else '',) + r) for i, r in enumerate(ROWS9))
      + '</table>')

# ---------- 10 شجرة القرار ----------
S10_SVG = ('<svg class="full mir" viewBox="0 0 1280 720" aria-hidden="true">'
           '<g fill="none" stroke="#CFCFCF" stroke-width="1.5">'
           '<path d="M342,427 C360,427 372,418 372,400 L372,300 C372,284 382,273 402,272"/>'
           '<path d="M342,427 C360,427 372,436 372,454 L372,553 C372,569 382,580 402,581"/>'
           '<path d="M612,305 C630,305 644,296 644,280 L644,252 C644,238 656,229 676,229"/>'
           '<path d="M612,305 C630,305 644,314 644,330 L644,358 C644,372 656,381 676,381"/>'
           '<path d="M612,548 C630,548 644,539 644,523 L644,495 C644,481 656,472 676,472"/>'
           '<path d="M612,548 C630,548 644,557 644,573 L644,605 C644,619 656,628 676,628"/></g>'
           '<circle cx="509" cy="305" r="102" fill="none" stroke="#6FDD47" stroke-width="3" stroke-dasharray="0.1 5.5" stroke-linecap="round"/>'
           '<circle cx="509" cy="305" r="89" fill="#fff" stroke="#004BA8" stroke-width="5"/>'
           '<circle cx="509" cy="548" r="102" fill="none" stroke="#222" stroke-width="3" stroke-dasharray="0.1 5.5" stroke-linecap="round"/>'
           '<circle cx="509" cy="548" r="89" fill="#fff" stroke="#57DC33" stroke-width="5"/></svg>')
BOXES = [(191, True), (333, False), (438, True), (580, False)]
S10 = (head('<b>§T10A§</b> §T10B§') + '<p class="lead" style="top:198px; inset-inline-start:42px; width:320px;">§LONG§</p>'
       + S10_SVG + '<p class="root">§IYD§</p>'
       + '<p class="nd" style="top:277px; inset-inline-start:441px;">§IYD§</p><p class="nd" style="top:521px; inset-inline-start:441px;">§IYD§</p>'
       + ''.join('<p class="bx%s" style="top:%dpx; inset-inline-start:%dpx;">§IYD§</p>' % (' on' if on else '', t, x) for t, on in BOXES for x in (676, 980))
       + ''.join('<span class="tw flip" style="top:%dpx;">%s</span>' % (t + 23, ARROW) for t, _ in BOXES))

# ---------- 11 الرسم الخطي ----------
S11 = (head('<b>§T11A§</b><br>§T11B§') + '<p class="lead" style="top:259px; inset-inline-start:42px; width:410px;">§LONG§</p>'
       + '<div class="panel"></div><div class="gs"></div>'
       + nb(44, 441, '01', '§HT§', '§TXD2§') + nb(264, 441, '02', '§HT§', '§TXD2§')
       + '<p class="ch-h" style="top:127px; inset-inline-start:544px;">§HT§</p><p class="ch-t" style="top:152px; inset-inline-start:544px;">§TX1§</p>'
       + '<div class="ch-l" style="top:193px; inset-inline-start:543px; width:680px;"></div>'
       + '<svg class="full chart" id="line-chart" viewBox="0 0 1280 720" aria-hidden="true"></svg>'
       + '<div class="legend" id="line-legend" style="top:616px; inset-inline-start:567px; width:653px;"></div>')

# ---------- 12 الأعمدة المكدّسة ----------
S12 = (head('<b>§T12A§</b><br>§T12B§') + '<p class="lead" style="top:247px; inset-inline-start:42px; width:490px;">§LONG§</p>'
       + nb(43, 356, '01', '§HT§', '§TXD2§') + rule(39, 493, 217) + nb(43, 509, '02', '§HT§', '§TXD2§')
       + nb(306, 356, '03', '§HT§', '§TXD2§') + rule(302, 493, 217)
       + '<p class="ch-h" style="top:126px; inset-inline-start:642px;">§HT§</p><p class="ch-t" style="top:151px; inset-inline-start:642px;">§TX1§</p>'
       + '<div class="ch-l" style="top:192px; inset-inline-start:640px; width:583px;"></div>'
       + '<svg class="full chart" id="bar-chart" viewBox="0 0 1280 720" aria-hidden="true"></svg>'
       + '<div class="legend" id="bar-legend" style="top:636px; inset-inline-start:640px; width:581px; gap:16px;"></div>')

# ---------- 13 شرائط المبادئ ----------
BANDS = [(4, 'g', 793, 90, 291, 150), (3, 'g', 679, 236, 329, 212), (2, 'b', 489, 381, 342, 250), (1, 'b', 338, 526, 366, 250)]
S13 = (head('<b>§T13A§</b> §T13B§<br>§T13C§') + '<p class="lead" style="top:258px; inset-inline-start:48px; width:400px;">§LONG§</p>'
       + '<div class="stat" style="top:380px; inset-inline-start:43px; width:159px;"><b><bdi dir="ltr">100+</bdi></b><i style="margin-top:14px"></i><p style="margin-top:20px; width:138px;">§TXD§</p></div>'
       + '<div class="stat" style="top:380px; inset-inline-start:232px; width:159px;"><b><bdi dir="ltr">45%</bdi></b><i style="margin-top:14px"></i><p style="margin-top:20px; width:138px;">§TXD§</p></div>'
       + ''.join('<div class="bd %s" style="top:%dpx; inset-inline-start:%dpx; width:%dpx;"><span class="num">0%d</span><h3>§HTP§</h3><p style="inset-inline-start:%dpx; width:%dpx;">§TXS§</p></div>'
                 % (c, y, x, 1280 - x, n, px, pw) for n, c, x, y, px, pw in BANDS))

# ---------- 14 التواصل ----------
STEPS = [('mail', 850, 116, 884, 'EM'), ('phone', 715, 249, 748, 'PH'), ('city', 605, 402, 647, 'OF'), ('globe', 450, 549, 483, 'WB')]


def step_svg(x, y):
    return ('<path d="M%d,%d h280 a11,11 0 0 1 0,22 h-280 z" fill="url(#stepbar)"/>' % (x, y)
            + '<path d="M%d,%d L%d,%d L%d,%d L%d,%d Z" fill="url(#stepsh)"/>' % (x + 15, y + 22, x + 290, y + 22, x + 380, y + 82, x + 15, y + 82))


S14_SVG = '<svg class="full mir" viewBox="0 0 1280 720" aria-hidden="true">' + ''.join(step_svg(x, y) for _, x, y, _, _ in STEPS) + '</svg>'
S14 = (CHROME + BIZ + '<h1 class="ttl"><b>§T14A§</b>§T14B§</h1>'
       + '<p class="lead" style="top:281px; inset-inline-start:45px; width:390px;">§LONG§</p>'
       + '<div class="panel"></div><div class="sq g"></div><div class="logo">' + LOGO + '</div><p class="logo-t">§LOGO1§<br>§LOGO2§</p>'
       + S14_SVG
       + ''.join('<div class="st"><span class="ico" style="top:%dpx; inset-inline-start:%dpx;">%s</span><h3 style="top:%dpx; inset-inline-start:%dpx;">§%s§</h3><p style="top:%dpx; inset-inline-start:%dpx;">§TX1§</p></div>'
                 % (y - 49, ix, ICONS[ic], y + 52, x + 38, k, y + 74, x + 38) for ic, x, y, ix, k in STEPS))

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14]

JSON_BLOCKS = {
    'chart-data': {
        'ar': {'x': [1, 2, 3, 4], 'series': [{'name': 'عنصر 1', 'color': '#004BA8', 'values': [4.3, 2.5, 3.5, 4.5]},
                                             {'name': 'عنصر 2', 'color': '#8DE96A', 'values': [2.4, 4.4, 1.8, 2.8]},
                                             {'name': 'عنصر 3', 'color': '#007C76', 'values': [2, 2, 3, 5]}]},
        'en': {'x': [1, 2, 3, 4], 'series': [{'name': 'Item 1', 'color': '#004BA8', 'values': [4.3, 2.5, 3.5, 4.5]},
                                             {'name': 'Item 2', 'color': '#8DE96A', 'values': [2.4, 4.4, 1.8, 2.8]},
                                             {'name': 'Item 3', 'color': '#007C76', 'values': [2, 2, 3, 5]}]},
    },
    'chart-data-2': {
        'ar': {'categories': ['عنصر 1', 'عنصر 2', 'عنصر 3', 'عنصر 4'],
               'series': [{'name': 'عنوان 1', 'color': '#004BA8', 'values': [4.3, 2.5, 3.5, 4.5]},
                          {'name': 'عنوان 2', 'color': '#8DE96A', 'values': [2.4, 4.4, 1.8, 2.8]},
                          {'name': 'عنوان 3', 'color': '#007C76', 'values': [2, 2, 3, 5]}]},
        'en': {'categories': ['Item 1', 'Item 2', 'Item 3', 'Item 4'],
               'series': [{'name': 'Heading 1', 'color': '#004BA8', 'values': [4.3, 2.5, 3.5, 4.5]},
                          {'name': 'Heading 2', 'color': '#8DE96A', 'values': [2.4, 4.4, 1.8, 2.8]},
                          {'name': 'Heading 3', 'color': '#007C76', 'values': [2, 2, 3, 5]}]},
    },
}

EXTRA_SCRIPT = """  // الإحداثي الأفقي ينعكس في العربية حتى تبدأ القيم من جهة البداية
  function X(x) { return RTL ? 1280 - x : x; }
  function esc(s) { return String(s).replace(/[&<>]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]; }); }
  // رسم خطي ناعم: المحور الأفقي 0–4.5 والرأسي 0–6
  function drawLine() {
    var d = JSON.parse(document.getElementById('chart-data').textContent), svg = document.getElementById('line-chart'), out = '';
    var x0 = 567, x1 = 1220, y0 = 561, y1 = 233;
    function px(v) { return x0 + (x1 - x0) * v / 4.5; } function py(v) { return y0 - (y0 - y1) * v / 6; }
    for (var g = 0; g <= 6; g++) { out += '<line x1="' + X(540) + '" x2="' + X(1220) + '" y1="' + py(g) + '" y2="' + py(g) + '" stroke="#D9D9D9" stroke-width="1"/>';
      out += '<text x="' + X(551) + '" y="' + (py(g) + 5) + '" text-anchor="end"' + (RTL ? ' transform="translate(0 0)"' : '') + '>' + g + '</text>'; }
    for (var t = 0; t <= 9; t++) { var v = t / 2; out += '<text x="' + X(px(v)) + '" y="589" text-anchor="middle">' + v + '</text>'; }
    d.series.forEach(function (s) {
      var pts = s.values.map(function (v, i) { return [X(px(d.x[i])), py(v)]; }), p = 'M' + pts[0][0] + ',' + pts[0][1];
      for (var i = 0; i < pts.length - 1; i++) {
        var a = pts[i - 1] || pts[i], b = pts[i], c = pts[i + 1], e = pts[i + 2] || c;
        p += ' C' + (b[0] + (c[0] - a[0]) / 6).toFixed(1) + ',' + (b[1] + (c[1] - a[1]) / 6).toFixed(1) + ' ' + (c[0] - (e[0] - b[0]) / 6).toFixed(1) + ',' + (c[1] - (e[1] - b[1]) / 6).toFixed(1) + ' ' + c[0] + ',' + c[1];
      }
      out += '<path d="' + p + '" fill="none" stroke="' + s.color + '" stroke-width="3" stroke-linecap="round"/>';
      pts.forEach(function (q) { out += '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="3.3" fill="' + s.color + '"/>'; });
    });
    svg.innerHTML = out;
    if (RTL) Array.prototype.forEach.call(svg.querySelectorAll('text[text-anchor="end"]'), function (t) { t.setAttribute('text-anchor', 'start'); });
    document.getElementById('line-legend').innerHTML = d.series.map(function (s) { return '<span><i class="ln" style="background:' + s.color + '"></i>' + esc(s.name) + '</span>'; }).join('');
  }
  // أعمدة أفقية مكدّسة: المحور 0–14
  function drawBars() {
    var d = JSON.parse(document.getElementById('chart-data-2').textContent), svg = document.getElementById('bar-chart'), out = '';
    var x0 = 640, x1 = 1221, top = 218, bot = 585, n = d.categories.length, step = (bot - top) / n, bh = 36;
    function px(v) { return x0 + (x1 - x0) * v / 14; }
    for (var g = 0; g <= 14; g += 2) { out += '<line x1="' + X(px(g)) + '" x2="' + X(px(g)) + '" y1="' + top + '" y2="' + bot + '" stroke="#D9D9D9" stroke-width="1"/>';
      out += '<text x="' + X(px(g)) + '" y="612" text-anchor="middle">' + g + '</text>'; }
    for (var i = 0; i < n; i++) {
      var y = bot - step * (i + 0.5) - bh / 2, acc = 0;
      d.series.forEach(function (s) { var v = s.values[i], a = X(px(acc)), b = X(px(acc + v)); out += '<rect x="' + Math.min(a, b).toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + Math.abs(b - a).toFixed(1) + '" height="' + bh + '" fill="' + s.color + '"/>'; acc += v; });
      out += '<text x="' + X(624) + '" y="' + (y + bh / 2 + 5).toFixed(1) + '" text-anchor="' + (RTL ? 'start' : 'end') + '">' + esc(d.categories[i]) + '</text>';
    }
    svg.innerHTML = out;
    document.getElementById('bar-legend').innerHTML = d.series.map(function (s) { return '<span><i class="sw" style="background:' + s.color + '"></i>' + esc(s.name) + '</span>'; }).join('');
  }
  drawLine(); drawBars();"""

LONG_EN = 'Insert your desired text here. This is a sample text. A brief statement about your topic.'
LONG_AR = 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.'

STR = {
    'en': {
        'BIZ': 'YOUR BUSINESS NAME HERE', 'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE',
        'C1': 'DECISION MAKING', 'C2': 'UNDER UNCERTAINTY', 'C3': 'PRESENTATION TEMPLATE',
        'INTRO': LONG_EN, 'DATE': 'INSERT DATE HERE', 'LONG': LONG_EN,
        'T2': '<b>Navigating the Unknown</b>', 'L2': LONG_EN,
        'HTP': 'Heading Title Placeholder', 'TXS': 'Insert your desired text here. This is a sample text.', 'BUL': 'Insert your desired text here',
        'STM': 'Insert your heading statement here. This is a sample text.',
        'T3A': 'The Challenge of', 'T3B': 'Uncertainty', 'SM': 'Insert your desired text here. This is a sample text.',
        'HST': 'Insert your heading statement here.', 'BR': 'Insert your desired text here. This is a sample text.',
        'T4A': 'Defining Uncertainty:', 'T4B': 'Risk &amp; Ignorance',
        'T5': 'The Decision Process Framework',
        'P5_1': 'Define<br>Problem', 'P5_2': 'Identify<br>Alternatives', 'P5_3': 'List States of<br>Nature', 'P5_4': 'Select<br>Criterion', 'P5_5': 'Evaluate &amp;<br>Decide',
        'T6A': 'Criterion 1:', 'T6B': 'Maximax', 'HT': 'Heading Title', 'TX1': 'Insert your desired text here.',
        'HH': 'Heading Here', 'TXD': 'Insert your desired text here.', 'ITH': 'Insert text here', 'IHH': 'Insert heading here', 'IHH2': 'Insert<br>heading here',
        'T7A': 'Criterion 2:', 'T7B': 'Maximin', 'ITX': 'Insert text here',
        'T8A': 'Criterion 3:', 'T8B': 'Minimax Regret',
        'T9': 'Expected Monetary Value (EMV) &amp; EOL', 'MKT': 'MARKET', 'ALT': 'Alternative', 'FAV': 'Favorable', 'UNF': 'Unfavorable', 'EMV': 'EMV',
        'T10A': 'Decision Trees:', 'T10B': 'Mapping Sequential Choices', 'IYD': 'Insert your desired text here.',
        'T11A': 'Utility Theory:', 'T11B': 'Beyond the Dollars', 'TXD2': 'Insert your desired text here.',
        'T12A': 'Sensitivity Analysis and', 'T12B': 'Robustness Testing',
        'T13A': 'Conclusion:', 'T13B': 'Principles for', 'T13C': 'Effective Decision Making',
        'T14A': 'Thank You', 'T14B': 'Connect With Us',
        'EM': 'Email Address', 'PH': 'Contact Number/s', 'OF': 'Office Location', 'WB': 'Company Website',
    },
    'ar': {
        'BIZ': 'اسم شركتك هنا', 'LOGO1': 'شعار', 'LOGO2': 'شركتك هنا',
        'C1': 'اتخاذ القرار', 'C2': 'في ظل عدم اليقين', 'C3': 'قالب عرض تقديمي',
        'INTRO': LONG_AR, 'DATE': 'أدخل التاريخ هنا', 'LONG': LONG_AR,
        'T2': '<b>الإبحار في المجهول</b>', 'L2': LONG_AR,
        'HTP': 'عنوان رئيسي نائب', 'TXS': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'BUL': 'أدخل النص المطلوب هنا',
        'STM': 'أدخل عبارتك الرئيسية هنا. هذا نص توضيحي.',
        'T3A': 'تحدّي', 'T3B': 'عدم اليقين', 'SM': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'HST': 'أدخل عبارتك الرئيسية هنا.', 'BR': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'T4A': 'تعريف عدم اليقين:', 'T4B': 'المخاطرة والجهل',
        'T5': 'إطار عملية اتخاذ القرار',
        'P5_1': 'تحديد المشكلة', 'P5_2': 'تحديد البدائل', 'P5_3': 'سرد حالات الطبيعة', 'P5_4': 'اختيار المعيار', 'P5_5': 'التقييم واتخاذ القرار',
        'T6A': 'المعيار 1:', 'T6B': 'أقصى الأقصى', 'HT': 'عنوان رئيسي', 'TX1': 'أدخل النص المطلوب هنا.',
        'HH': 'العنوان هنا', 'TXD': 'أدخل النص المطلوب هنا.', 'ITH': 'أدخل النص هنا', 'IHH': 'أدخل العنوان هنا', 'IHH2': 'أدخل<br>العنوان هنا',
        'T7A': 'المعيار 2:', 'T7B': 'أقصى الأدنى', 'ITX': 'أدخل النص هنا',
        'T8A': 'المعيار 3:', 'T8B': 'أدنى الندم الأقصى',
        'T9': 'القيمة النقدية المتوقعة والخسارة المتوقعة للفرصة', 'MKT': 'السوق', 'ALT': 'البديل', 'FAV': 'مواتٍ', 'UNF': 'غير مواتٍ', 'EMV': 'القيمة المتوقعة',
        'T10A': 'أشجار القرار:', 'T10B': 'رسم الخيارات المتتابعة', 'IYD': 'أدخل النص المطلوب هنا.',
        'T11A': 'نظرية المنفعة:', 'T11B': 'أبعد من القيمة المالية', 'TXD2': 'أدخل النص المطلوب هنا.',
        'T12A': 'تحليل الحساسية', 'T12B': 'واختبار المتانة',
        'T13A': 'الخلاصة:', 'T13B': 'مبادئ', 'T13C': 'لاتخاذ قرارات فعّالة',
        'T14A': 'شكرًا لكم', 'T14B': 'تواصلوا معنا',
        'EM': 'البريد الإلكتروني', 'PH': 'رقم أو أرقام التواصل', 'OF': 'موقع المكتب', 'WB': 'الموقع الإلكتروني للشركة',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🧭',
    'name': 'اتخاذ القرار في ظل عدم اليقين', 'nameEn': 'Decision Making Under Uncertainty',
    'description': 'أربع عشرة شريحة: معايير القرار وجداولها، إطار العملية، شجرة القرار، رسمان لتحليل المنفعة والحساسية، ومبادئ',
    'descriptionEn': 'Fourteen slides: decision criteria tables, process framework, decision tree, utility and sensitivity charts, principles',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'الإبحار في المجهول', 'titleEn': 'Navigating the Unknown'},
        {'title': 'تحدّي عدم اليقين', 'titleEn': 'The Challenge of Uncertainty', 'needsData': True},
        {'title': 'تعريف عدم اليقين: المخاطرة والجهل', 'titleEn': 'Defining Uncertainty: Risk & Ignorance'},
        {'title': 'إطار عملية اتخاذ القرار', 'titleEn': 'The Decision Process Framework'},
        {'title': 'المعيار 1: أقصى الأقصى', 'titleEn': 'Criterion 1: Maximax'},
        {'title': 'المعيار 2: أقصى الأدنى', 'titleEn': 'Criterion 2: Maximin', 'needsData': True},
        {'title': 'المعيار 3: أدنى الندم الأقصى', 'titleEn': 'Criterion 3: Minimax Regret', 'needsData': True},
        {'title': 'القيمة النقدية المتوقعة', 'titleEn': 'Expected Monetary Value (EMV) & EOL', 'needsData': True},
        {'title': 'أشجار القرار', 'titleEn': 'Decision Trees: Mapping Sequential Choices'},
        {'title': 'نظرية المنفعة', 'titleEn': 'Utility Theory: Beyond the Dollars', 'needsData': True},
        {'title': 'تحليل الحساسية واختبار المتانة', 'titleEn': 'Sensitivity Analysis and Robustness Testing', 'needsData': True},
        {'title': 'الخلاصة: مبادئ القرار الفعّال', 'titleEn': 'Conclusion: Principles for Effective Decision Making', 'needsData': True},
        {'title': 'شكرًا وتواصلوا معنا', 'titleEn': 'Thank You — Connect With Us'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ أرقام الجداول في الشرائح 7–9 خلايا HTML، والرسمان في الشريحتين 11 و12 يُرسمان من كتلتي chart-data وchart-data-2 فعدّل قيمهما من query_data عند طلب بيانات.',
}
