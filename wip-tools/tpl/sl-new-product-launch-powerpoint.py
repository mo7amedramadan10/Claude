# -*- coding: utf-8 -*-
# نموذج «إطلاق منتج جديد»: عشر شرائح بلون عنابي داكن (#3D001F) ووردي (#F01A7A) وكريمي (#FFE4AA) على خلفية رمادية فاتحة:
# غلاف بصورة، تقديم المنتج، الميزات، الجمهور المستهدف، المشهد التنافسي بأشرطة، خطة الإطلاق بطريق متعرّج، قنوات التسويق،
# التسعير، مؤشرات الإطلاق بحلقتين، والخطوات التالية.
KEY = 'sl-new-product-launch-powerpoint'
TITLE = {'ar': 'إطلاق منتج جديد — عرض تقديمي', 'en': 'New Product Launch'}
COMMENT = 'نموذج «إطلاق منتج جديد»: 10 شرائح بعنابي داكن ووردي وكريمي، صور مقصوصة من الأصل، أشرطة مقارنة من chart-data وحلقتان من chart-data-2، وطريق متعرّج SVG. الإحداثيات مطلقة داخل إطار 1280×720 وتنعكس بالخصائص المنطقية.'
VARS = '--ink: #000000; --ink-2: #1A1A1A; --accent: #F01A7A; --bg: #E7E5E6; --maroon: #3D001F; --pink: #F01A7A; --cream: #FFE4AA; --card: #F0EEEF; --track: #DCDADB; --road: #7F7F7F; --magenta: #AD0059;'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:ital,wght@0,300;0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

A = '/templates/freeform/sl-new-product-launch-powerpoint/assets/'

STYLE = """  /* ---- أنماط مشتركة ---- */
  .ttl { position: absolute; top: 91px; inset-inline-start: 87px; margin: 0; font-size: 62px; font-weight: 400; line-height: 68px; color: var(--ink); letter-spacing: -0.6px; white-space: nowrap; }
  html[lang="ar"] .ttl { font-weight: 500; letter-spacing: 0; font-size: 60px; }
  .ttl em { font-style: normal; color: var(--pink); }
  .p { position: absolute; margin: 0; font-size: 20.5px; line-height: 29px; color: var(--ink-2); }
  html[lang="ar"] .p { font-size: 21px; }
  .w { color: #fff; }
  .arr { position: absolute; width: 72px; height: 72px; color: var(--pink); }
  .arr svg { width: 100%; height: 100%; }
  .arr.ne svg { transform: rotate(-90deg); } .arr.sw svg { transform: rotate(90deg); }
  html[dir="rtl"] .arr { transform: scaleX(-1); }   /* السهم يتجه نحو الجهة المقابلة في العربية */
  .ph { position: absolute; display: block; object-fit: cover; }
  .ic svg { width: 100%; height: 100%; display: block; }
  .dark { background: var(--maroon); }

  /* ---- 1 الغلاف ---- */
  .s1 { background: var(--maroon); }
  .s1 .logo { position: absolute; top: 93px; inset-inline-start: 61px; width: 60px; height: 66px; color: #fff; }
  .s1 .co { position: absolute; top: 106px; inset-inline-start: 161px; margin: 0; font-size: 15px; line-height: 19.5px; letter-spacing: 1.4px; color: #F7ECF1; }
  html[lang="ar"] .s1 .co { letter-spacing: 0; font-size: 16px; line-height: 21px; top: 104px; }
  .s1 .lead { top: 206px; inset-inline-start: 71px; width: 370px; font-size: 19.5px; line-height: 25.5px; color: #fff; }
  .s1 .big { position: absolute; top: 297px; inset-inline-start: 61px; margin: 0; font-size: 89px; line-height: 102px; letter-spacing: -0.5px; text-transform: uppercase; }
  .s1 .big span { display: block; white-space: nowrap; }
  .s1 .big .b1 { font-weight: 700; color: var(--cream); }
  .s1 .big .b2 { font-weight: 400; color: transparent; -webkit-text-stroke: 1.6px #fff; }
  html[lang="ar"] .s1 .big { font-size: 92px; line-height: 104px; top: 286px; letter-spacing: 0; }
  html[lang="ar"] .s1 .big .b1 { font-weight: 800; }
  html[lang="ar"] .s1 .big .b2 { font-weight: 700; -webkit-text-stroke: 1.8px #fff; }
  .s1 .pt { position: absolute; top: 624px; inset-inline-start: 62px; margin: 0; font-size: 22.5px; letter-spacing: 2.3px; color: var(--cream); white-space: nowrap; }
  html[lang="ar"] .s1 .pt { letter-spacing: 0; font-size: 26px; top: 616px; }
  .s1 .arr { top: 399px; inset-inline-start: 556px; width: 96px; height: 96px; }
  .s1 .hero { top: 61px; inset-inline-start: 732px; width: 486px; height: 594px; border-radius: 46px; }

  /* ---- 2 تقديم المنتج ---- */
  .s2 .pa { top: 61px; inset-inline-start: 62px; width: 278px; height: 375px; border-radius: 28px; }
  .s2 .pb { top: 280px; inset-inline-start: 362px; width: 278px; height: 375px; border-radius: 28px; }
  html[dir="rtl"] .s2 .pb { transform: scaleX(-1); }   /* تُعكس الصورة حتى يبقى جزء الحبة المطبوع تحت الحبة في الجهة المقابلة */
  .s2 .pill { position: absolute; top: 515px; inset-inline-start: 61px; width: 371px; height: 80px; border-radius: 40px; background: var(--pink); color: #fff; display: grid; place-items: center; margin: 0; font-size: 37px; font-weight: 700; letter-spacing: -0.3px; white-space: nowrap; }
  html[lang="ar"] .s2 .pill { font-size: 38px; letter-spacing: 0; }
  .s2 .arr { top: 77px; inset-inline-start: 749px; width: 72px; height: 72px; }
  .s2 .ttl { top: 192px; inset-inline-start: 746px; }
  .s2 .p { top: 359px; inset-inline-start: 748px; width: 410px; font-size: 19.5px; line-height: 25.5px; }
  .s2 .li { position: absolute; inset-inline-start: 748px; width: 485px; height: 50px; border-radius: 25px; background: #fff; box-shadow: 0 6px 16px rgb(0 0 0 / .07); display: flex; align-items: center; }
  .s2 .li .ic { flex: none; width: 42px; height: 42px; border-radius: 50%; margin-inline-start: 4px; background: var(--pink); color: #fff; display: grid; place-items: center; }
  .s2 .li .ic svg { width: 22px; height: 22px; }
  .s2 .li span { margin-inline-start: 38px; font-size: 21px; color: var(--ink); white-space: nowrap; }
  .s2 .li.on { background: var(--maroon); box-shadow: none; }
  .s2 .li.on .ic { background: var(--cream); color: var(--maroon); }
  .s2 .li.on span { color: #fff; }
  .s2 .l1 { top: 479px; } .s2 .l2 { top: 551px; } .s2 .l3 { top: 622px; }

  /* ---- 3 الميزات والفوائد ---- */
  .s3 .ttl { top: 92px; line-height: 66px; }
  .s3 .p { top: 254px; inset-inline-start: 88px; width: 462px; }
  .s3 .ph { top: 413px; inset-inline-start: 83px; width: 509px; height: 254px; border-radius: 20px; }
  .s3 .card { position: absolute; inset-inline-start: 658px; width: 542px; height: 133px; border-radius: 18px; background: var(--card); box-shadow: 0 4px 18px rgb(0 0 0 / .05); }
  .s3 .card .n { position: absolute; top: 0; height: 133px; inset-inline-start: 27px; display: flex; align-items: center; font-size: 56px; font-weight: 300; color: var(--ink); line-height: 1; }
  .s3 .card h2 { position: absolute; top: 24px; inset-inline-start: 147px; margin: 0; font-size: 24px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s3 .card p { position: absolute; top: 64px; inset-inline-start: 147px; width: 350px; margin: 0; font-size: 17.5px; line-height: 23px; color: var(--ink-2); }
  html[lang="ar"] .s3 .card h2 { top: 20px; }
  html[lang="ar"] .s3 .card p { top: 62px; font-size: 18px; }
  .s3 .card.on { background: var(--maroon); box-shadow: none; }
  .s3 .card.on .n { color: #FAEDF7; } .s3 .card.on h2, .s3 .card.on p { color: #fff; }
  .s3 .c1 { top: 63px; } .s3 .c2 { top: 217px; } .s3 .c3 { top: 370px; } .s3 .c4 { top: 524px; }

  /* ---- 4 الجمهور المستهدف ---- */
  .s4 .ttl { top: 92px; line-height: 68px; }
  .s4 .block { position: absolute; top: 370px; inset-inline-start: 0; width: 640px; height: 350px; background: var(--maroon); }
  .s4 .ph { top: 261px; inset-inline-start: 84px; width: 226px; height: 226px; border-radius: 50%; border: 3px solid var(--pink); }
  .s4 .nm { position: absolute; top: 441px; inset-inline-start: 315px; margin: 0; font-size: 33px; font-weight: 400; color: var(--cream); white-space: nowrap; }
  .s4 .rl { position: absolute; top: 487px; inset-inline-start: 315px; margin: 0; font-size: 19px; font-style: italic; color: #fff; white-space: nowrap; }
  html[lang="ar"] .s4 .rl { font-style: normal; }
  .s4 .p { top: 578px; inset-inline-start: 88px; width: 470px; color: #fff; }
  .s4 .row { position: absolute; inset-inline-start: 706px; width: 520px; height: 110px; }
  .s4 .row h2 { position: absolute; top: 0; inset-inline-start: 0; width: 170px; margin: 0; font-size: 31px; font-weight: 400; line-height: 39px; color: var(--maroon); }
  .s4 .row p { position: absolute; top: 11px; inset-inline-start: 184px; width: 340px; margin: 0; font-size: 18.5px; line-height: 25px; color: var(--ink-2); }
  .s4 .r1 { top: 104px; } .s4 .r2 { top: 253px; } .s4 .r3 { top: 401px; } .s4 .r4 { top: 550px; }
  .s4 .hr { position: absolute; inset-inline-start: 705px; width: 519px; height: 1.5px; background: var(--pink); }
  .s4 .h1 { top: 216px; } .s4 .h2 { top: 364px; } .s4 .h3 { top: 513px; }

  /* ---- 5 المشهد التنافسي ---- */
  .s5 .side { position: absolute; top: 216px; width: 330px; }
  .s5 .side h2 { margin: 0 0 8px; font-size: 25px; font-weight: 400; line-height: 32px; color: var(--ink); white-space: nowrap; }
  .s5 .side p { margin: 0; font-size: 17.5px; line-height: 23px; color: var(--ink-2); }
  .s5 .sa { inset-inline-start: 77px; text-align: end; }
  .s5 .sb { inset-inline-start: 873px; }
  .s5 .cir { position: absolute; top: 217px; width: 78px; height: 78px; border-radius: 50%; display: grid; place-items: center; color: #fff; }
  .s5 .cir svg { width: 38px; height: 38px; }
  .s5 .ca { inset-inline-start: 438px; background: var(--pink); }
  .s5 .cb { inset-inline-start: 764px; background: var(--maroon); }
  .s5 .vs { position: absolute; top: 214px; inset-inline-start: 598px; width: 84px; height: 84px; border-radius: 50%; background: #000; color: #fff; display: grid; place-items: center; margin: 0; font-size: 33px; font-weight: 700; letter-spacing: -0.5px; }
  html[lang="ar"] .s5 .vs { font-size: 22px; letter-spacing: 0; }
  .s5 .bar { position: absolute; width: 407px; height: 34px; border-radius: 17px; background: var(--track); }
  .s5 .bar.a { inset-inline-start: 96px; } .s5 .bar.b { inset-inline-start: 777px; }
  .s5 .bar .fill { position: absolute; top: 0; height: 34px; border-radius: 17px; }
  .s5 .bar.a .fill { inset-inline-end: 0; background: var(--pink); }
  .s5 .bar.b .fill { inset-inline-start: 0; background: var(--maroon); }
  .s5 .bar .dot { position: absolute; top: 11.5px; width: 11px; height: 11px; border-radius: 50%; background: #fff; }
  .s5 .bar.a .dot { inset-inline-start: 16px; } .s5 .bar.b .dot { inset-inline-end: 14px; }
  .s5 .bar .tag { position: absolute; top: -34px; height: 23px; padding: 0 6px; font-size: 14px; line-height: 23px; color: #fff; white-space: nowrap; }
  .s5 .bar .tag::after { content: ""; position: absolute; top: 100%; border-top: 9px solid transparent; }
  .s5 .bar.a .tag { background: var(--pink); } .s5 .bar.a .tag::after { inset-inline-end: 0; border-top-color: var(--pink); border-inline-start: 9px solid transparent; }
  .s5 .bar.b .tag { background: var(--maroon); } .s5 .bar.b .tag::after { inset-inline-start: 0; border-top-color: var(--maroon); border-inline-end: 9px solid transparent; }
  .s5 .mi { position: absolute; width: 35px; height: 35px; border-radius: 50%; display: grid; place-items: center; color: #fff; }
  .s5 .mi svg { width: 21px; height: 21px; }
  .s5 .mi.a { inset-inline-start: 515px; background: var(--pink); } .s5 .mi.b { inset-inline-start: 731px; background: var(--maroon); }
  .s5 .lab { position: absolute; inset-inline-start: 560px; width: 160px; margin: 0; text-align: center; font-size: 23px; line-height: 34px; color: var(--ink); white-space: nowrap; }
  .s5 .r1 { top: 360px; } .s5 .r2 { top: 448px; } .s5 .r3 { top: 536px; } .s5 .r4 { top: 624px; }

  /* ---- 6 خطة الإطلاق ---- */
  .s6 { background: var(--maroon); }
  .s6 .ttl { color: #fff; }
  .s6 .p { top: 186px; inset-inline-start: 88px; width: 468px; color: #fff; }
  .s6 .road { position: absolute; top: 110px; inset-inline-start: 370px; width: 870px; height: 530px; }
  html[dir="rtl"] .s6 .road { transform: scaleX(-1); }   /* الطريق يصعد نحو جهة النهاية في العربية */
  .s6 .road path { fill: none; stroke: var(--road); stroke-width: 27; stroke-linecap: round; stroke-linejoin: round; }
  .s6 .st { position: absolute; width: 100px; height: 100px; border-radius: 50%; display: grid; place-items: center; color: #fff; }
  .s6 .st svg { width: 46px; height: 46px; }
  .s6 .st1 { top: 482px; inset-inline-start: 652px; background: var(--road); }
  .s6 .st2 { top: 382px; inset-inline-start: 770px; background: var(--magenta); }
  .s6 .st3 { top: 272px; inset-inline-start: 871px; background: var(--cream); color: #1A0A10; }
  .s6 .st4 { top: 170px; inset-inline-start: 998px; background: var(--pink); }
  .s6 .tx { position: absolute; }
  .s6 .tx h2 { margin: 0 0 6px; font-size: 21.5px; font-weight: 700; line-height: 28px; white-space: nowrap; }
  .s6 .tx p { margin: 0; font-size: 16.5px; line-height: 23px; color: #fff; }
  .s6 .tx.e { text-align: end; }
  .s6 .t1 { top: 219px; inset-inline-start: 610px; width: 250px; } .s6 .t1 h2 { color: var(--cream); }
  .s6 .t2 { top: 289px; inset-inline-start: 1071px; width: 190px; } .s6 .t2 h2 { color: var(--pink); }
  .s6 .t3 { top: 411px; inset-inline-start: 402px; width: 252px; } .s6 .t3 h2 { color: #E2D2DD; }
  .s6 .t4 { top: 473px; inset-inline-start: 883px; width: 240px; } .s6 .t4 h2 { color: var(--magenta); }
  .s6 .pill { position: absolute; top: 557px; inset-inline-start: 88px; width: 299px; height: 59px; border-radius: 30px; background: var(--pink); color: #fff; display: grid; place-items: center; margin: 0; font-size: 23.5px; font-weight: 400; white-space: nowrap; }
  .s6 .arr { top: 597px; inset-inline-start: 1146px; width: 73px; height: 73px; }

  /* ---- 7 قنوات التسويق ---- */
  .s7 .p { top: 186px; inset-inline-start: 88px; width: 810px; }
  .s7 .arr { top: 157px; inset-inline-start: 1010px; width: 72px; height: 72px; }
  .s7 .ph { top: 306px; border-radius: 16px; }
  .s7 .q1 { inset-inline-start: 88px; width: 270px; height: 349px; }
  .s7 .q2 { inset-inline-start: 374px; width: 442px; height: 137px; }
  .s7 .q3 { inset-inline-start: 831px; width: 145px; height: 136px; }
  .s7 .q4 { inset-inline-start: 991px; width: 201px; height: 349px; }
  .s7 .cd { position: absolute; top: 467px; width: 292px; height: 188px; border-radius: 18px; color: #fff; }
  .s7 .cd h2 { position: absolute; top: 33px; inset-inline-start: 19px; margin: 0; font-size: 25px; font-weight: 700; white-space: nowrap; }
  .s7 .cd p { position: absolute; top: 82px; inset-inline-start: 19px; width: 262px; margin: 0; font-size: 19.5px; line-height: 25px; }
  .s7 .k1 { inset-inline-start: 374px; background: var(--maroon); }
  .s7 .k2 { inset-inline-start: 684px; background: var(--pink); }

  /* ---- 8 التسعير ---- */
  .s8 .p { top: 186px; inset-inline-start: 88px; width: 1100px; }
  .s8 .pc { position: absolute; width: 329px; height: 338px; border-radius: 16px; background: var(--pink); color: #fff; text-align: center; }
  .s8 .pc .pr { position: absolute; top: 37px; inset-inline-start: 0; width: 100%; margin: 0; font-size: 57px; font-weight: 700; line-height: 1; }
  .s8 .pc .ln { position: absolute; top: 117px; inset-inline-start: 35px; width: 259px; height: 2px; background: #fff; }
  .s8 .pc ul { position: absolute; top: 140px; inset-inline-start: 0; width: 100%; margin: 0; padding: 0; list-style: none; font-size: 19.5px; line-height: 41.7px; white-space: nowrap; }
  .s8 .pc li::before { content: "✓"; margin-inline-end: 10px; font-size: 17px; }
  .s8 .x1 { top: 338px; inset-inline-start: 88px; } .s8 .x3 { top: 338px; inset-inline-start: 863px; }
  .s8 .x2 { top: 298px; inset-inline-start: 476px; height: 339px; background: var(--bg); color: var(--ink); border: 2px solid #F4F2F3; box-shadow: 0 2px 10px rgb(0 0 0 / .22); }
  .s8 .x2 .pr { top: 33px; color: var(--maroon); } .s8 .x2 .ln { top: 109px; inset-inline-start: 33px; background: var(--maroon); }
  .s8 .x2 ul { top: 143px; inset-inline-start: -2px; }

  /* ---- 9 مؤشرات الإطلاق ---- */
  .s9 .p { top: 186px; inset-inline-start: 88px; width: 560px; }
  .s9 .k { position: absolute; inset-inline-start: 88px; width: 342px; height: 142px; border-radius: 18px; color: #fff; box-shadow: 0 6px 18px rgb(0 0 0 / .05); }
  .s9 .k .v { position: absolute; top: 24px; inset-inline-start: 21px; margin: 0; font-size: 38px; font-weight: 300; line-height: 50px; }
  .s9 .k .tri { position: absolute; top: 34px; inset-inline-start: 271px; width: 35px; height: 29px; background: var(--cream); clip-path: polygon(50% 0, 100% 100%, 0 100%); }
  .s9 .k p { position: absolute; top: 81px; inset-inline-start: 21px; width: 290px; margin: 0; font-size: 17.5px; line-height: 23px; }
  .s9 .k1 { top: 368px; background: var(--maroon); } .s9 .k2 { top: 528px; background: var(--pink); }
  .s9 .dc { position: absolute; width: 265px; border-radius: 24px; color: #fff; text-align: center; box-shadow: 0 6px 18px rgb(0 0 0 / .05); }
  .s9 .dc svg { position: absolute; width: 170px; height: 170px; }
  .s9 .dc .dv { position: absolute; width: 104px; height: 50px; line-height: 50px; margin: 0; font-size: 29px; font-weight: 400; }
  .s9 .dc h2 { position: absolute; inset-inline-start: 0; width: 100%; margin: 0; font-size: 21.5px; font-weight: 400; }
  .s9 .dc p { position: absolute; inset-inline-start: 18px; width: 229px; margin: 0; font-size: 16.5px; line-height: 22.5px; }
  .s9 .d1 { top: 297px; inset-inline-start: 472px; height: 373px; background: var(--pink); }
  .s9 .d1 svg { top: 36px; inset-inline-start: 48px; } .s9 .d1 .dv { top: 96px; inset-inline-start: 81px; }
  .s9 .d1 h2 { top: 242px; } .s9 .d1 p { top: 280px; }
  .s9 .d2 { top: 215px; inset-inline-start: 756px; height: 370px; background: var(--maroon); }
  .s9 .d2 svg { top: 31px; inset-inline-start: 43px; } .s9 .d2 .dv { top: 91px; inset-inline-start: 76px; }
  .s9 .d2 h2 { top: 234px; } .s9 .d2 p { top: 272px; }
  .s9 .big { position: absolute; top: 409px; inset-inline-start: 1048px; margin: 0; font-size: 56px; font-weight: 700; line-height: 64px; color: var(--maroon); }
  .s9 .bp { top: 485px; inset-inline-start: 1050px; width: 190px; font-size: 16.5px; line-height: 22.5px; }

  /* ---- 10 الخطوات التالية ---- */
  .s10 .ttl { top: 95px; font-size: 72px; line-height: 76px; }
  html[lang="ar"] .s10 .ttl { font-size: 68px; }
  .s10 .arr { top: 197px; inset-inline-start: 470px; width: 73px; height: 73px; }
  .s10 .ph { top: 326px; inset-inline-start: 88px; width: 401px; height: 322px; border-radius: 14px; }
  .s10 .it { position: absolute; width: 300px; height: 120px; }
  .s10 .it::before { content: ""; position: absolute; top: 0; inset-inline-start: 0; width: 48px; height: 48px; border-radius: 50%; background: var(--pink); }
  .s10 .it h2 { position: absolute; top: 11px; inset-inline-start: 18px; margin: 0; font-size: 25px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s10 .it p { position: absolute; top: 58px; inset-inline-start: 49px; width: 240px; margin: 0; font-size: 17.5px; line-height: 23px; color: var(--ink-2); }
  html[lang="ar"] .s10 .it h2 { top: 6px; }"""

# ---- الأيقونات (SVG مضمّن بلون currentColor) ----
I = {
    'arrow': '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M9 9 L86 86 M88 22 V88 H22" fill="none" stroke="currentColor" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'logo': '<svg viewBox="0 0 60 66" aria-hidden="true"><path d="M9 13 C8 7 11 5 16 5 L46 4 C53 4 55 7 55 13 L54 46 C54 53 51 56 45 57 L15 61 C9 62 6 59 6 53 Z" fill="none" stroke="currentColor" stroke-width="10" stroke-linejoin="round"/></svg>',
    'laptop': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5.5 5h13A1.5 1.5 0 0 1 20 6.5V15H4V6.5A1.5 1.5 0 0 1 5.5 5z"/><path d="M2 16h20v1.2c0 1-.8 1.8-1.8 1.8H3.8c-1 0-1.8-.8-1.8-1.8z"/></svg>',
    'gift': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 8.5h8v3.5H3zM13 8.5h8v3.5h-8zM4 13h7v8H4zM13 13h7v8h-7z"/><path d="M12 8C10 4 6.5 4 6.5 6.2 6.5 8 9.5 8 12 8zm0 0c2-4 5.5-4 5.5-1.8C17.5 8 14.5 8 12 8z"/></svg>',
    'chart': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 3h2v16h16v2H3z"/><path d="M7.5 13h3v5h-3zM12 9h3v9h-3zM16.5 6h3v12h-3z"/><path d="M6.5 11.5l4-4 3 2.5 5-5.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>',
    'wallet': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.5 5h13A2.5 2.5 0 0 1 20 7.5V9h-5a3.5 3.5 0 0 0 0 7h5v1.5a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 2 17.5v-10A2.5 2.5 0 0 1 4.5 5z"/><path d="M15 10.5h7v4h-7a2 2 0 0 1 0-4z"/></svg>',
    'car': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.5 5h11l2.5 5.5V18h-3v-2H7v2H4v-7.5zm1.3 2L6.3 10.5h11.4L16.2 7z"/><circle cx="8" cy="13" r="1.4" fill="#000" fill-opacity=".35"/><circle cx="16" cy="13" r="1.4" fill="#000" fill-opacity=".35"/></svg>',
    'paw': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="6" cy="9" r="2.3"/><circle cx="10" cy="5.5" r="2.3"/><circle cx="14" cy="5.5" r="2.3"/><circle cx="18" cy="9" r="2.3"/><path d="M12 10.5c-3.5 0-6.5 4-6.5 6.5 0 2 1.6 3 3.3 3 1.3 0 2-.8 3.2-.8s1.9.8 3.2.8c1.7 0 3.3-1 3.3-3 0-2.5-3-6.5-6.5-6.5z"/></svg>',
    'ticket': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 6h18v4a2 2 0 0 0 0 4v4H3v-4a2 2 0 0 0 0-4z"/></svg>',
    'drop': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3c-4.5 0-8 3.5-8 8s3.5 10 8 10 8-5.5 8-10-3.5-8-8-8zm0 5a3 3 0 1 1 0 6 3 3 0 0 1 0-6z"/></svg>',
    'gear': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M10.4 2h3.2l.5 2.5a7.6 7.6 0 0 1 1.9 1.1l2.4-.9 1.6 2.8-1.9 1.6a7.6 7.6 0 0 1 0 2.2l1.9 1.6-1.6 2.8-2.4-.9a7.6 7.6 0 0 1-1.9 1.1l-.5 2.6h-3.2l-.5-2.6a7.6 7.6 0 0 1-1.9-1.1l-2.4.9-1.6-2.8 1.9-1.6a7.6 7.6 0 0 1 0-2.2L3.9 7.5l1.6-2.8 2.4.9a7.6 7.6 0 0 1 1.9-1.1zM12 8.6a3.4 3.4 0 1 0 0 6.8 3.4 3.4 0 0 0 0-6.8z" transform="translate(0 1)"/></svg>',
    'rocket': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.5 3.5c-4.5-.4-8.4 1.6-10.9 5.3L6 9.2 3.5 12l3.6.6 4.3 4.3.6 3.6 2.8-2.5.4-3.6c3.7-2.5 5.7-6.4 5.3-10.9zM15.5 6.5a2 2 0 1 1 0 4 2 2 0 0 1 0-4z"/><path d="M6.5 15.5c-1.5.5-2.5 2-2.8 4.8 2.8-.3 4.3-1.3 4.8-2.8z"/></svg>',
    'tools': '<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M5 19 15 9"/><path d="M19 19 9.5 9.5"/></g><path d="M3.5 6.5 7 3l4.5 4.5L8 11z" fill="currentColor"/><path d="M16.8 3.2a4 4 0 0 0-1.6 5.6L13 11l1.2 1.2 2.2-2.2a4 4 0 0 0 5.6-1.6l-2.3.3-1.9-1.9.3-2.3z" fill="currentColor"/></svg>',
    'bars': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="4" y="13" width="4" height="8" rx=".8"/><rect x="10" y="9" width="4" height="12" rx=".8"/><rect x="16" y="4" width="4" height="17" rx=".8"/></svg>',
}


def arr(cls):
    return '<div class="arr %s">%s</div>' % (cls, I['arrow'])


# ---- الطريق المتعرّج في شريحة خطة الإطلاق: منحنى Catmull-Rom عبر نقاط مقيسة من الأصل ----
ROAD = [(385, 586.5), (600, 586.5), (632, 589), (660, 601), (690, 614), (705, 615.5), (720, 613), (735, 606), (752, 593),
        (768, 570), (776, 540), (773, 510), (764, 490), (751, 470), (742, 446), (741, 420), (748, 395), (766, 370),
        (795, 352), (825, 349.5), (855, 362), (885, 389), (915, 404), (945, 403.5), (975, 387), (996, 355), (1003, 320),
        (996, 290), (983, 266), (970, 238), (969, 205), (978, 178), (1000, 156), (1035, 139.5), (1065, 143), (1090, 158),
        (1110, 167.5), (1130, 167.5), (1208, 167.5)]


def road_path(pts, ox, oy):
    p = [(x - ox, y - oy) for x, y in pts]
    d = 'M%.1f %.1f' % p[0]
    for i in range(len(p) - 1):
        p0 = p[i - 1] if i else p[i]; p1 = p[i]; p2 = p[i + 1]; p3 = p[i + 2] if i + 2 < len(p) else p[i + 1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += ' C%.1f %.1f %.1f %.1f %.1f %.1f' % (c1 + c2 + p2)
    return d


ROAD_SVG = '<svg class="road" viewBox="0 0 870 530" aria-hidden="true"><path d="%s"/></svg>' % road_path(ROAD, 370, 110)

S1 = ('\n    <div class="logo">' + I['logo'] + '</div>'
      '\n    <p class="co">§CO1§<br>§CO2§</p>'
      '\n    <p class="p lead">§S1P§</p>'
      '\n    <h1 class="big"><span class="b1">§BIG1§</span><span class="b2">§BIG2§</span><span class="b2">§BIG3§</span></h1>'
      '\n    <p class="pt">§PT§</p>'
      '\n    ' + arr('ne') +
      '\n    <img class="ph hero" src="' + A + 'cover-case.jpg" alt="§ALT1§">\n  ')

S2 = ('\n    <img class="ph pa" src="' + A + 'intro-case.jpg" alt="§ALT2A§">'
      '\n    <img class="ph pb" src="' + A + 'intro-float.jpg" alt="§ALT2B§">'
      '\n    <p class="pill">§ETH§</p>'
      '\n    ' + arr('se') +
      '\n    <h1 class="ttl">§T2A§<br>§T2B§</h1>'
      '\n    <p class="p">§S2P§</p>'
      '\n    <div class="li l1 on"><span class="ic">' + I['laptop'] + '</span><span>§L1§</span></div>'
      '\n    <div class="li l2"><span class="ic">' + I['gift'] + '</span><span>§L2§</span></div>'
      '\n    <div class="li l3"><span class="ic">' + I['gift'] + '</span><span>§L3§</span></div>\n  ')

S3 = ('\n    <h1 class="ttl">§T3A§<br>§T3B§</h1>'
      '\n    <p class="p">§S3P§</p>'
      '\n    <img class="ph" src="' + A + 'features-woman.jpg" alt="§ALT3§">'
      + ''.join('\n    <div class="card c%d%s"><span class="n">0%d</span><h2>§ETH§</h2><p>§CARD§</p></div>' % (k, ' on' if k == 3 else '', k) for k in range(1, 5))
      + '\n  ')

S4 = ('\n    <h1 class="ttl">§T4A§<br><em>§T4B§</em></h1>'
      '\n    <div class="block"></div>'
      '\n    <img class="ph" src="' + A + 'persona.jpg" alt="§ALT4§">'
      '\n    <p class="nm">§ETH§</p><p class="rl">§ETH§</p>'
      '\n    <p class="p">§S2P§</p>'
      + ''.join('\n    <div class="row r%d"><h2>§EYT§</h2><p>§ROW§</p></div>' % k for k in range(1, 5))
      + ''.join('\n    <i class="hr h%d"></i>' % k for k in range(1, 4))
      + '\n  ')

MINI = ['car', 'paw', 'ticket', 'drop']
S5 = ('\n    <h1 class="ttl">§T5§</h1>'
      '\n    <div class="side sa"><h2>§ETH§</h2><p>§SIDE§</p></div>'
      '\n    <span class="cir ca">' + I['chart'] + '</span>'
      '\n    <p class="vs">§VS§</p>'
      '\n    <span class="cir cb">' + I['wallet'] + '</span>'
      '\n    <div class="side sb"><h2>§ETH§</h2><p>§SIDE§</p></div>'
      + ''.join(('\n    <div class="bar a r%d" data-side="left" data-i="%d"><div class="fill"><i class="dot"></i></div><span class="tag"></span></div>'
                 '<span class="mi a r%d">%s</span><p class="lab r%d">§ADD§</p><span class="mi b r%d">%s</span>'
                 '<div class="bar b r%d" data-side="right" data-i="%d"><div class="fill"><i class="dot"></i></div><span class="tag"></span></div>')
                % (k + 1, k, k + 1, I[MINI[k]], k + 1, k + 1, I[MINI[k]], k + 1, k) for k in range(4))
      + '\n  ')

S6 = ('\n    <h1 class="ttl">§T6§</h1>'
      '\n    <p class="p">§S2P§</p>'
      '\n    ' + ROAD_SVG +
      '\n    <span class="st st1">' + I['gear'] + '</span><span class="st st2">' + I['rocket'] + '</span>'
      '<span class="st st3">' + I['tools'] + '</span><span class="st st4">' + I['bars'] + '</span>'
      '\n    <div class="tx e t1"><h2>§ETH§</h2><p>§PL1§</p></div>'
      '\n    <div class="tx t2"><h2>§ETH§</h2><p>§PL2§</p></div>'
      '\n    <div class="tx e t3"><h2>§ETH§</h2><p>§PL1§</p></div>'
      '\n    <div class="tx t4"><h2>§ETH§</h2><p>§PL1§</p></div>'
      '\n    <p class="pill">§ETH§</p>'
      '\n    ' + arr('se') + '\n  ')

S7 = ('\n    <h1 class="ttl">§T7§</h1>'
      '\n    <p class="p">§S7P§</p>'
      '\n    ' + arr('sw') +
      '\n    <img class="ph q1" src="' + A + 'ch-bud.jpg" alt="§ALT7A§">'
      '\n    <img class="ph q2" src="' + A + 'ch-creator.jpg" alt="§ALT7B§">'
      '\n    <img class="ph q3" src="' + A + 'ch-phone.jpg" alt="§ALT7C§">'
      '\n    <img class="ph q4" src="' + A + 'ch-case.jpg" alt="§ALT7D§">'
      '\n    <div class="cd k1"><h2>§ETH§</h2><p>§CARD§</p></div>'
      '\n    <div class="cd k2"><h2>§ETH§</h2><p>§CARD§</p></div>\n  ')

LIST = '<ul><li>§LI1§</li><li>§LI2§</li><li>§LI3§</li><li>§LI2§</li></ul>'
S8 = ('\n    <h1 class="ttl">§T8§</h1>'
      '\n    <p class="p">§S8P§</p>'
      '\n    <div class="pc x1"><p class="pr">§PR1§</p><i class="ln"></i>' + LIST + '</div>'
      '\n    <div class="pc x2"><p class="pr">§PR2§</p><i class="ln"></i>' + LIST + '</div>'
      '\n    <div class="pc x3"><p class="pr">§PR3§</p><i class="ln"></i>' + LIST + '</div>\n  ')

S9 = ('\n    <h1 class="ttl">§T9§</h1>'
      '\n    <p class="p">§S9P§</p>'
      '\n    <div class="k k1"><p class="v">§V50§</p><i class="tri"></i><p>§KP§</p></div>'
      '\n    <div class="k k2"><p class="v">§V20§</p><i class="tri"></i><p>§KP§</p></div>'
      '\n    <div class="dc d1"><svg class="donut" data-i="0" viewBox="0 0 170 170" aria-hidden="true"></svg><p class="dv">§V20§</p><h2>§ETH§</h2><p>§CARD§</p></div>'
      '\n    <div class="dc d2"><svg class="donut" data-i="1" viewBox="0 0 170 170" aria-hidden="true"></svg><p class="dv">§V50§</p><h2>§ETH§</h2><p>§CARD§</p></div>'
      '\n    <p class="big">§V90§</p><p class="p bp">§KP§</p>\n  ')

S10 = ('\n    <h1 class="ttl">§T10§</h1>'
       '\n    ' + arr('se') +
       '\n    <img class="ph" src="' + A + 'next-buds.jpg" alt="§ALT10§">'
       + ''.join('\n    <div class="it" style="top:%dpx; inset-inline-start:%dpx"><h2>§ETH§</h2><p>§PL1§</p></div>' % (95 + round(149.7 * r), x)
                 for r in range(4) for x in (599, 942))
       + '\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10]

# ---- النصوص: الجمل التوضيحية تُترجم جملةً جملة ----
AR_SENT = {
    'This is a sample text.': 'هذا نص توضيحي.',
    'Insert your desired text here.': 'أدرج النص المطلوب هنا.',
    'You can add sample text.': 'يمكنك إضافة نص توضيحي.',
    'Insert your sample text here.': 'أدرج نصك التوضيحي هنا.',
    'Insert your text here.': 'أدرج نصك هنا.',
    'You can add text.': 'يمكنك إضافة نص.',
    'You can add sample text': 'يمكنك إضافة نص توضيحي',
}


def ar_of(en):
    out, rest = [], en
    while rest:
        for k in sorted(AR_SENT, key=len, reverse=True):
            if rest.startswith(k):
                out.append(AR_SENT[k]); rest = rest[len(k):].lstrip(); break
        else:
            raise SystemExit('جملة بلا ترجمة: ' + rest)
    return ' '.join(out)


SAMPLE = {
    'S1P': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here.',
    'S2P': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here.',
    'S3P': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text. Insert your text here.',
    'S7P': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text.',
    'S8P': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text. Insert your sample text here. You can add sample text.',
    'S9P': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
    'CARD': 'This is a sample text. Insert your desired text here. You can add sample text.',
    'ROW': 'This is a sample text. Insert your desired text here. You can add text.',
    'SIDE': 'This is a sample text. Insert your desired text here. You can add text.',
    'PL1': 'This is a sample text. Insert your desired text here.',
    'PL2': 'This is a sample text. Insert your text here.',
    'KP': 'This is a sample text. Insert your text here. You can add text.',
    'L1': 'This is a sample text.', 'L2': 'Insert your desired text here.', 'L3': 'You can add sample text',
    'LI1': 'This is a sample text.', 'LI2': 'Insert your text here.', 'LI3': 'You can add sample text.',
}

EN = dict(SAMPLE)
EN.update({
    'CO1': 'YOUR COMPANY', 'CO2': 'LOGO HERE', 'BIG1': 'NEW', 'BIG2': 'PRODUCT', 'BIG3': 'LAUNCH', 'PT': 'PRESENTATION TEMPLATE',
    'ALT1': 'Wireless earbuds in an open charging case',
    'ETH': 'Edit Text Here', 'EYT': 'Edit Your Text Here', 'ADD': 'Add Text', 'VS': 'Vs',
    'T2A': 'Product', 'T2B': 'Introduction', 'ALT2A': 'Wireless earbuds beside their charging case', 'ALT2B': 'Two floating wireless earbuds',
    'T3A': 'Key Features', 'T3B': '&amp; Benefits', 'ALT3': 'A woman working on a laptop while wearing an earbud',
    'T4A': 'Target Audience', 'T4B': 'Personas', 'ALT4': 'Portrait of a professional woman',
    'T5': 'Competitive Landscape', 'T6': 'Launch Plan', 'T7': 'Marketing Channels',
    'ALT7A': 'Close-up of a wireless earbud', 'ALT7B': 'A content creator filming with a camera and phone',
    'ALT7C': 'A hand holding a phone near earbuds', 'ALT7D': 'Earbuds in an open charging case',
    'T8': 'Pricing Slide', 'PR1': '$25', 'PR2': '$80', 'PR3': '$65',
    'T9': 'Launch Metrics', 'V50': '50%', 'V20': '20%', 'V90': '90%',
    'T10': 'Next Steps', 'ALT10': 'A pair of burgundy earbuds',
})

AR = {k: ar_of(v) for k, v in SAMPLE.items()}


def num(v):
    return '<bdi dir="ltr">%s</bdi>' % v


AR.update({
    'CO1': 'ضع شعار', 'CO2': 'شركتك هنا', 'BIG1': 'إطلاق', 'BIG2': 'المنتج', 'BIG3': 'الجديد', 'PT': 'قالب عرض تقديمي',
    'ALT1': 'سماعات لاسلكية داخل علبة شحن مفتوحة',
    'ETH': 'حرّر النص هنا', 'EYT': 'حرّر نصك هنا', 'ADD': 'أضف نصًا', 'VS': 'مقابل',
    'T2A': 'تقديم', 'T2B': 'المنتج', 'ALT2A': 'سماعات لاسلكية بجوار علبة الشحن', 'ALT2B': 'سماعتان لاسلكيتان معلّقتان',
    'T3A': 'أبرز الميزات', 'T3B': 'والفوائد', 'ALT3': 'امرأة تعمل على حاسوب محمول وهي ترتدي سماعة',
    'T4A': 'الجمهور المستهدف', 'T4B': 'الشخصيات النموذجية', 'ALT4': 'صورة شخصية لامرأة محترفة',
    'T5': 'المشهد التنافسي', 'T6': 'خطة الإطلاق', 'T7': 'قنوات التسويق',
    'ALT7A': 'لقطة قريبة لسماعة لاسلكية', 'ALT7B': 'صانع محتوى يصوّر بكاميرا وهاتف',
    'ALT7C': 'يد تمسك هاتفًا بجوار سماعات', 'ALT7D': 'سماعات داخل علبة شحن مفتوحة',
    'T8': 'شريحة التسعير', 'PR1': num('$25'), 'PR2': num('$80'), 'PR3': num('$65'),
    'T9': 'مؤشرات الإطلاق', 'V50': num('50%'), 'V20': num('20%'), 'V90': num('90%'),
    'T10': 'الخطوات التالية', 'ALT10': 'زوج من السماعات بلون عنابي',
})

STR = {'ar': AR, 'en': EN}

# بيانات الرسوم: أشرطة المقارنة (نسب الطرفين) والحلقتان (نسبة الجزء المُبرز)
JSON_BLOCKS = {
    'chart-data': {'left': [70, 20, 30, 50], 'right': [30, 80, 70, 50]},
    'chart-data-2': {'donuts': [20, 50]},
}

EXTRA_SCRIPT = """  // ----- أشرطة المقارنة: عرض الجزء الممتلئ = 52 + 3.4 × النسبة (كما في الأصل) -----
  function drawBars() {
    var d = JSON.parse(document.getElementById('chart-data').textContent);
    Array.prototype.forEach.call(document.querySelectorAll('.s5 .bar'), function (b) {
      var v = (d[b.getAttribute('data-side')] || [])[+b.getAttribute('data-i')]; if (v == null) return;
      var w = Math.min(407, 52 + 3.4 * v), left = b.getAttribute('data-side') === 'left';
      b.querySelector('.fill').style.width = w + 'px';
      var t = b.querySelector('.tag'); t.textContent = v + '%';
      if (left) t.style.insetInlineEnd = w + 'px'; else t.style.insetInlineStart = (w - 1) + 'px';
    });
  }
  // ----- الحلقتان: الجزء المُبرز يبدأ من الأعلى باتجاه القراءة -----
  function drawDonuts() {
    var d = JSON.parse(document.getElementById('chart-data-2').textContent).donuts || [];
    var cols = [['#FFE4AA', '#3D001F'], ['#FFE4AA', '#F01A7A']];
    Array.prototype.forEach.call(document.querySelectorAll('.s9 .donut'), function (svg) {
      var i = +svg.getAttribute('data-i'), v = Math.max(0, Math.min(100, d[i] || 0)), c = cols[i] || cols[0];
      var r = 68.5, cx = 85, cy = 85, a = v / 100 * 2 * Math.PI, sx = RTL ? -1 : 1;
      var x = cx + sx * r * Math.sin(a), y = cy - r * Math.cos(a);
      var arc = v >= 100 ? '<circle cx="85" cy="85" r="68.5" fill="none" stroke="' + c[1] + '" stroke-width="33"/>' :
        (v <= 0 ? '' : '<path d="M85 16.5 A68.5 68.5 0 ' + (v > 50 ? 1 : 0) + ' ' + (RTL ? 0 : 1) + ' ' + x.toFixed(2) + ' ' + y.toFixed(2) + '" fill="none" stroke="' + c[1] + '" stroke-width="33"/>');
      svg.innerHTML = '<circle cx="85" cy="85" r="68.5" fill="none" stroke="' + c[0] + '" stroke-width="33"/>' + arc;
    });
  }
  drawBars(); drawDonuts();"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'marketing', 'icon': '🚀',
    'name': 'إطلاق منتج جديد', 'nameEn': 'New Product Launch',
    'description': 'عشر شرائح لإطلاق منتج: غلاف، تقديم، ميزات، جمهور، منافسة، خطة، قنوات، تسعير، مؤشرات، وخطوات تالية',
    'descriptionEn': 'Ten launch slides: cover, intro, features, audience, competition, plan, channels, pricing, metrics, next steps',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'تقديم المنتج', 'titleEn': 'Product Introduction'},
        {'title': 'أبرز الميزات والفوائد', 'titleEn': 'Key Features & Benefits'},
        {'title': 'الجمهور المستهدف', 'titleEn': 'Target Audience Personas'},
        {'title': 'المشهد التنافسي', 'titleEn': 'Competitive Landscape', 'needsData': True},
        {'title': 'خطة الإطلاق', 'titleEn': 'Launch Plan'},
        {'title': 'قنوات التسويق', 'titleEn': 'Marketing Channels'},
        {'title': 'التسعير', 'titleEn': 'Pricing', 'needsData': True},
        {'title': 'مؤشرات الإطلاق', 'titleEn': 'Launch Metrics', 'needsData': True},
        {'title': 'الخطوات التالية', 'titleEn': 'Next Steps'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ نسب أشرطة المقارنة في كتلة chart-data ونسب الحلقتين في chart-data-2، والطريق المتعرّج رسم SVG ثابت.',
}
