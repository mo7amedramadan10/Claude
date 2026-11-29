# -*- coding: utf-8 -*-
# نموذج «عرض استثماري عالي المخاطر»: 19 شريحة بهوية كحلية/بنفسجية فاتحة مع لمسات خضراء وسماوية،
# ومربعات زخرفية متراكبة، وشرائح غلاف وفهرس وفاصلين، وجداول ومقارنة منافسين، ورسم أعمدة مكدّسة من chart-data.
KEY = 'sl-high-stakes-pitch-deck'
TITLE = {'ar': 'عرض استثماري عالي المخاطر', 'en': 'High-Stakes Investor Pitch Deck'}
COMMENT = ('نموذج «عرض استثماري عالي المخاطر»: 19 شريحة بإحداثيات مطلقة منطقية تنعكس في العربية. المربعات الزخرفية كتل CSS، '
           'والأشرطة المشطوفة والمثلثات طبقات خلفية تُعكس بـ scaleX(-1) في العربية، والأيقونات SVG مضمّنة، '
           'والرسم البياني في شريحة التوقعات المالية يُرسم من كتلة chart-data.')
VARS = ('--ink: #111111; --ink-2: #222222; --accent: #6779CB; --bg: #FFFFFF; --navy: #263054; --peri: #6779CB; '
        '--green: #36FF8B; --green-2: #00E861; --cyan: #51D6FF; --cyan-2: #00C1FC; --royal: #3A4FAC; --tblue: #1F4A7D; '
        '--line: #D3D3D3; --deep: #1D223F;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">',
         'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif", 'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif"}

STYLE = r"""  .frame > * { position: absolute; margin: 0; }
  .frame h1, .frame h2, .frame h3, .frame p { margin: 0; }
  .b { position: absolute; }
  .sec > * { position: absolute; margin: 0; }
  /* تباعد الأحرف يفكّ اتصال الحروف العربية، فيُلغى في العربية كلها */
  html[lang="ar"] .frame * { letter-spacing: 0 !important; }
  .nv { background: var(--navy); } .pe { background: var(--peri); } .gr { background: var(--green); } .cy { background: var(--cyan); } .wh { background: #fff; }
  .flip { transform-origin: center; }
  html[dir="rtl"] .flip { transform: scaleX(-1); }
  /* شعار عام محايد ونص «شعار شركتك» */
  .lg { display: flex; align-items: center; gap: 22px; }
  .lg svg { width: 56px; height: 60px; flex: none; color: #4ED4F9; }
  .lg p { font-size: 17px; letter-spacing: 2.6px; line-height: 23px; color: var(--ink); }
  html[lang="ar"] .lg p { letter-spacing: 0; font-size: 18px; line-height: 25px; }
  /* اسم الشركة وعنوان الشريحة المشتركان */
  .co { top: 72px; inset-inline-start: 42px; font-size: 17px; letter-spacing: 3.3px; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 19px; top: 70px; }
  .st { top: 108px; inset-inline-start: 36px; font-size: 40px; line-height: 56px; color: var(--tblue); white-space: nowrap; font-weight: 300; letter-spacing: -0.3px; }
  .st b { font-weight: 700; }
  html[lang="ar"] .st { font-size: 40px; }
  /* زخرفة أعلى النهاية (الشرائح 8–16) */
  .dtr1 { top: 0; inset-inline-start: 1051px; width: 61px; height: 60px; }
  .dtr2 { top: 0; inset-inline-start: 1173px; width: 107px; height: 60px; }
  .dtr3 { top: 60px; inset-inline-start: 1112px; width: 168px; height: 71px; }
  /* أيقونة السهم الدائري للنقاط */
  .bl { display: flex; gap: 18px; align-items: flex-start; font-size: 18px; line-height: 23px; color: var(--ink); }
  .bl svg { width: 22px; height: 22px; flex: none; margin-top: 1px; }
  html[dir="rtl"] .bl svg { transform: scaleX(-1); }
  .num-l { font-weight: 300; }

  /* 1 — الغلاف */
  .s1 .lg { top: 87px; inset-inline-start: 72px; }
  .s1 .tt { top: 190px; inset-inline-start: 70px; width: 600px; font-size: 71px; line-height: 86px; font-weight: 700; color: var(--navy); letter-spacing: -0.5px; }
  html[lang="ar"] .s1 .tt { font-size: 68px; line-height: 86px; font-weight: 800; }
  .s1 .pt { top: 462px; inset-inline-start: 70px; font-size: 31px; font-weight: 400; letter-spacing: 4.4px; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .s1 .pt { letter-spacing: 0; font-size: 32px; }
  .s1 .tx { top: 586px; inset-inline-start: 70px; font-size: 18px; color: var(--ink); }

  /* 2 — الفهرس */
  .s2 .co2 { top: 152px; inset-inline-start: 63px; font-size: 17px; letter-spacing: 3.6px; color: var(--peri); white-space: nowrap; }
  html[lang="ar"] .s2 .co2 { letter-spacing: 0; font-size: 19px; }
  .s2 .tt { top: 196px; inset-inline-start: 57px; font-size: 64px; line-height: 76px; font-weight: 700; color: var(--navy); width: 520px; }
  html[lang="ar"] .s2 .tt { font-weight: 800; }
  .s2 .tx { top: 374px; inset-inline-start: 67px; font-size: 22px; line-height: 29px; color: var(--ink); }
  .s2 .row { inset-inline-start: 700px; width: 485px; height: 3px; }
  .s2 .row i { position: absolute; top: 0; height: 3px; }
  .s2 .row i:first-child { inset-inline-start: 0; width: 62px; background: var(--peri); }
  .s2 .row i:last-child { inset-inline-start: 62px; width: 423px; background: var(--navy); }
  .s2 .n { inset-inline-start: 698px; font-size: 40px; font-weight: 300; color: var(--peri); line-height: 50px; }
  .s2 .h { inset-inline-start: 819px; font-size: 25px; font-weight: 700; color: var(--navy); line-height: 34px; letter-spacing: -0.3px; }

  /* 3، 12 — فاصل الأقسام */
  .sec .lg { top: 145px; inset-inline-start: 972px; }
  .sec .tt { top: 250px; inset-inline-start: 70px; font-size: 56px; line-height: 69px; font-weight: 700; color: var(--navy); width: 420px; }
  html[lang="ar"] .sec .tt { font-weight: 800; }
  .sec .tx { top: 442px; inset-inline-start: 71px; font-size: 25px; line-height: 32px; font-weight: 700; color: var(--ink); letter-spacing: -0.3px; }
  .sec .big { top: 386px; inset-inline-end: 56px; font-family: Arial, 'Helvetica Neue', sans-serif; font-weight: 700; font-size: 272px; line-height: 300px; color: transparent; -webkit-text-stroke: 3px #fff; letter-spacing: -16px; }

  /* 4 — الملخص التنفيذي */
  .s4 .ic { top: 246px; width: 50px; height: 50px; color: var(--peri); }
  .s4 .ds { top: 312px; width: 61px; height: 4px; background: var(--navy); }
  .s4 .h { top: 352px; font-size: 20px; line-height: 25px; font-weight: 700; color: var(--navy); }
  .s4 .tx { top: 428px; font-size: 18px; line-height: 23px; color: var(--ink); width: 240px; }
  .s4 .bl { width: 240px; }
  .s4 .c1 { inset-inline-start: 36px; } .s4 .c2 { inset-inline-start: 322px; } .s4 .c3 { inset-inline-start: 611px; }
  .s4 .pn { top: 0; inset-inline-start: 862px; width: 418px; height: 720px; }
  .s4 .ph { top: 184px; inset-inline-start: 897px; font-size: 20px; font-weight: 700; color: var(--peri); }
  .s4 .kl { inset-inline-start: 897px; font-size: 18px; color: #fff; }
  .s4 .kv { inset-inline-start: 1137px; font-size: 37px; font-weight: 300; color: var(--green); line-height: 44px; }
  .s4 .kd { inset-inline-start: 897px; width: 352px; height: 1px; background: #A6AFD8; }

  /* 5 — المشكلة */
  .s5 .hs { top: 229px; inset-inline-start: 34px; width: 360px; font-size: 26px; line-height: 32px; font-weight: 700; color: var(--peri); letter-spacing: -0.2px; }
  .s5 .tx { top: 366px; inset-inline-start: 34px; width: 336px; font-size: 19.5px; line-height: 26px; color: var(--ink); }
  .s5 .bv { top: 252px; font-size: 56px; font-weight: 300; color: #fff; line-height: 66px; }
  .s5 .bv sup { font-size: 30px; vertical-align: 25px; line-height: 0; margin-inline-start: 2px; }
  .s5 .bt { top: 357px; font-size: 18px; line-height: 23px; color: #fff; width: 240px; }
  .s5 .band { top: 486px; inset-inline-start: 0; width: 1280px; height: 234px; background: linear-gradient(180deg, #CFE6F6 0%, #D7EAF6 30%, #F2F8FD 75%, #FFFFFF 100%); }
  .s5 .stp { top: 518px; font-size: 18px; font-weight: 700; letter-spacing: 4.3px; color: var(--ink); }
  html[lang="ar"] .s5 .stp { letter-spacing: 0; font-size: 19px; }
  .s5 .sl { top: 549px; width: 229px; height: 1px; background: #203344; }
  .s5 .sh { top: 567px; font-size: 18px; font-weight: 700; color: var(--navy); }
  .s5 .sx { top: 601px; font-size: 18px; line-height: 23px; color: var(--ink); width: 210px; }

  /* 6 — الحل */
  .s6 .hs { top: 260px; inset-inline-start: 45px; width: 330px; font-size: 26px; line-height: 32px; font-weight: 700; color: #fff; letter-spacing: -0.2px; }
  .s6 .tx { top: 396px; inset-inline-start: 43px; width: 300px; font-size: 17.5px; line-height: 23px; color: #fff; }
  .s6 .n { top: 266px; font-size: 48px; font-weight: 300; color: var(--green); line-height: 60px; }
  .s6 .ds { top: 337px; width: 62px; height: 5px; background: #fff; }
  .s6 .h { top: 397px; font-size: 20px; line-height: 25px; font-weight: 700; color: #fff; }
  .s6 .t { top: 472px; font-size: 18px; line-height: 23px; color: #fff; width: 240px; }

  /* 7 — كيف يعمل */
  .s7 .cd { top: 215px; width: 281px; height: 381px; border: 3px solid var(--line); }
  .s7 .n { top: 241px; font-size: 48px; font-weight: 300; color: var(--peri); line-height: 60px; }
  .s7 .ds { top: 312px; width: 62px; height: 5px; background: var(--navy); }
  .s7 .h { top: 353px; font-size: 20px; line-height: 25px; font-weight: 700; color: #000; }
  .s7 .t { top: 428px; font-size: 18px; line-height: 23px; color: var(--ink); width: 235px; }
  .s7 .on { color: #fff; } .s7 .n.on { color: var(--green); } .s7 .ds.on { background: var(--peri); }

  /* 8 — فرصة السوق */
  .s8 .pn { top: 232px; inset-inline-start: 0; width: 716px; height: 415px; }
  .s8 .hs { top: 281px; inset-inline-start: 37px; width: 480px; font-size: 30px; line-height: 39px; font-weight: 700; color: var(--green); letter-spacing: -0.2px; }
  .s8 .tx { top: 396px; inset-inline-start: 36px; width: 440px; font-size: 17.5px; line-height: 23px; color: #fff; }
  .s8 .bd { position: absolute; height: 158px; inset-inline-end: 38px; }
  .s8 .bd .bg { position: absolute; inset: 0; clip-path: polygon(28px 0, 100% 0, 100% 100%, 0 100%, 0 28px); }
  .s8 .bd .sd { position: absolute; top: 0; inset-inline-start: 100%; width: 38px; height: 100%; }
  .s8 .bd .v { position: absolute; top: 34px; inset-inline-start: 39px; font-size: 54px; font-weight: 300; line-height: 66px; letter-spacing: -1px; }
  .s8 .bd .v small { font-size: 34px; margin-inline-end: 2px; }
  .s8 .bd .h { position: absolute; top: 110px; inset-inline-start: 39px; font-size: 20px; font-weight: 700; }
  .s8 .bd .t { position: absolute; top: 56px; inset-inline-start: calc(100% - 246px); width: 230px; font-size: 18px; line-height: 23px; }
  .s8 .b1 { top: 172px; width: 526px; } .s8 .b1 .bg { background: var(--cyan); } .s8 .b1 .sd { background: var(--cyan-2); }
  .s8 .b2 { top: 331px; width: 640px; } .s8 .b2 .bg { background: var(--green); } .s8 .b2 .sd { background: var(--green-2); }
  .s8 .b3 { top: 489px; width: 768px; } .s8 .b3 .bg { background: var(--peri); } .s8 .b3 .sd { background: var(--royal); }
  .s8 .b1, .s8 .b2 { color: #000; } .s8 .b3 { color: #fff; }

  /* 9 — نموذج العمل */
  .s9 .cd { top: 185px; width: 335px; height: 351px; border: 3px solid var(--line); background: #fff; }
  .s9 .cn { top: 292px; width: 61px; height: 138px; background: linear-gradient(180deg, #CFE6F6, rgba(255,255,255,0)); }
  .s9 .cv { top: 345px; width: 37px; height: 28px; color: var(--peri); }
  html[dir="rtl"] .s9 .cv { transform: scaleX(-1); }
  .s9 .h { top: 222px; font-size: 24px; font-weight: 700; color: var(--navy); letter-spacing: -0.2px; }
  .s9 .tab { top: 263px; width: 220px; height: 29px; background: var(--green); font-size: 15px; line-height: 29px; padding-inline-start: 24px; color: var(--ink); }
  .s9 .t { top: 305px; font-size: 18px; line-height: 23px; color: var(--ink); width: 260px; }
  .s9 .bl { width: 240px; }
  .s9 .bar { top: 557px; inset-inline-start: 0; width: 1280px; height: 113px; }
  .s9 .kv { top: 572px; width: 300px; text-align: center; font-size: 35px; font-weight: 300; color: var(--cyan); line-height: 44px; }
  .s9 .kl { top: 627px; width: 300px; text-align: center; font-size: 17px; letter-spacing: 3.6px; color: #fff; }
  html[lang="ar"] .s9 .kl { letter-spacing: 0; font-size: 19px; }

  /* 10 — الإنجازات والمحطات */
  .s10 .r1 { top: 323px; inset-inline-start: 0; width: 1280px; height: 166px; background: #DBEDF9; }
  .s10 .r2 { top: 489px; inset-inline-start: 0; width: 1280px; height: 167px; background: #F1F4FB; }
  .s10 .ch { top: 186px; width: 255px; height: 220px; }
  .s10 .ca { background: linear-gradient(180deg, #CFE6F6 0%, #DCEDF8 50%, rgba(220,237,249,.6) 72%, rgba(220,237,249,0) 100%); }
  .s10 .cb { background: linear-gradient(180deg, #C4CAEA 0%, #D1D6EF 40%, #E8EAF6 62%, rgba(220,237,249,.55) 78%, rgba(220,237,249,0) 100%); }
  .s10 .sg { top: 236px; font-size: 17px; letter-spacing: 3.6px; color: var(--peri); }
  html[lang="ar"] .s10 .sg { letter-spacing: 0; font-size: 19px; }
  .s10 .h { top: 263px; font-size: 20px; font-weight: 700; color: var(--navy); }
  .s10 .bl { width: 235px; }
  .s10 .vl { width: 166px; height: 40px; text-align: center; font-size: 17px; line-height: 40px; font-weight: 700; transform: rotate(-90deg); white-space: nowrap; }
  html[dir="rtl"] .s10 .vl { transform: rotate(90deg); }

  /* 11 — المشهد التنافسي */
  .s11 .rw { inset-inline-start: 0; width: 1280px; }
  .s11 .ra { background: #F1F9FC; } .s11 .rb { background: #DBEDF9; }
  .s11 .ca, .s11 .cc { top: 178px; width: 247px; height: 245px; background: linear-gradient(180deg, #D0E7F5 0%, #D3E8F5 30%, rgba(225,240,250,.7) 60%, rgba(225,240,250,0) 100%); border-start-start-radius: 3px; border-start-end-radius: 3px; }
  .s11 .ca { inset-inline-start: 519px; } .s11 .cc { inset-inline-start: 1009px; }
  .s11 .yb { top: 178px; inset-inline-start: 307px; width: 199px; height: 473px; background: linear-gradient(180deg, #161D37 0, #1A2142 80px, #4A5679 81px, #4D5A80 35%, #5B73A0 50%, #50608C 62%, #4F5E8A 75%, #5C74A0 88%, #57689A 100%); }
  .s11 .hd { top: 178px; height: 80px; display: flex; align-items: center; justify-content: center; font-size: 20px; font-weight: 700; color: var(--navy); text-align: center; }
  .s11 .hd.y { color: #fff; }
  .s11 .h0 { top: 178px; inset-inline-start: 39px; height: 80px; display: flex; align-items: center; font-size: 20px; font-weight: 700; color: #000; }
  .s11 .q { inset-inline-start: 39px; font-size: 18px; line-height: 23px; color: var(--ink); width: 210px; }
  .s11 .mk { width: 32px; height: 32px; }

  /* 13 — استراتيجية الدخول للسوق */
  .s13 .st { line-height: 52px; white-space: normal; width: 360px; }
  html[lang="ar"] .s13 .st { width: 330px; }
  .s13 .sp { width: 266px; }
  .s13 .sp .hd { position: absolute; top: 0; inset-inline-start: 0; width: 100%; height: 165px; background: linear-gradient(180deg, rgba(255,255,255,0) 0%, #EAF4FB 40%, #D0E7F5 100%); }
  .s13 .sp .bd { position: absolute; top: 165px; inset-inline-start: 0; width: 100%; height: 249px; clip-path: polygon(0 0, 100% 0, 100% calc(100% - 42px), calc(100% - 42px) 100%, 0 100%); }
  .s13 .sp h2 { position: absolute; top: 52px; inset-inline-start: 26px; width: 200px; font-size: 19px; line-height: 25.5px; font-weight: 700; color: #000; }
  .s13 .sp .bl { position: absolute; inset-inline-start: 24px; width: 220px; }
  .s13 .p1 { top: 266px; inset-inline-start: 73px; } .s13 .p1 .bd { background: var(--navy); } .s13 .p1 .bl { color: #fff; }
  .s13 .p2 { top: 210px; inset-inline-start: 362px; } .s13 .p2 .bd { background: var(--royal); } .s13 .p2 .bl { color: #fff; }
  .s13 .p3 { top: 165px; inset-inline-start: 651px; } .s13 .p3 .bd { background: var(--green); }
  .s13 .p4 { top: 115px; inset-inline-start: 941px; } .s13 .p4 .bd { background: var(--cyan); }

  /* 14 — فريق القيادة */
  .s14 .nm { top: 202px; font-size: 23px; font-weight: 700; letter-spacing: -0.2px; }
  .s14 .rl { top: 239px; font-size: 17.5px; color: var(--ink); }
  .s14 .ds { top: 282px; width: 62px; height: 8px; }
  .s14 .ph { top: 298px; width: 209px; height: 264px; object-fit: cover; }
  .s14 .sq { top: 562px; width: 57px; height: 65px; }
  .s14 .t { top: 590px; width: 186px; font-size: 18px; line-height: 22.5px; color: var(--ink); }

  /* 15 — التوقعات المالية */
  .s15 .h { top: 249px; font-size: 20px; line-height: 25px; font-weight: 700; color: var(--navy); width: 220px; }
  .s15 .t { top: 310px; font-size: 18px; line-height: 23px; color: var(--ink); width: 240px; }
  .s15 .dv { top: 224px; inset-inline-start: 302px; width: 1px; height: 145px; background: #8FC0D1; }
  .s15 .pn { top: 413px; inset-inline-start: 0; width: 640px; height: 212px; }
  .s15 .kv { top: 446px; font-size: 40px; font-weight: 700; line-height: 54px; letter-spacing: -0.5px; }
  .s15 .kv sup { font-size: 24px; vertical-align: 16px; line-height: 0; }
  .s15 .kt { top: 516px; font-size: 18px; line-height: 23px; color: #fff; width: 160px; }
  .s15 .ch { top: 210px; inset-inline-start: 688px; font-size: 20px; font-weight: 700; color: #000; }
  .s15 .cs { top: 262px; inset-inline-start: 660px; width: 580px; height: 380px; }
  .s15 .cs text { font-family: var(--font); font-size: 14px; fill: #595959; }

  /* 16 — استخدام الأموال */
  .s16 .hd { position: absolute; }
  .s16 .bar { position: absolute; height: 22px; }
  .s16 .bdy { position: absolute; }
  .s16 .v { font-size: 46px; font-weight: 300; line-height: 56px; letter-spacing: -0.5px; }
  .s16 .v small { font-size: 28px; margin-inline-end: 3px; }
  .s16 .t { top: 373px; font-size: 20px; line-height: 25.5px; color: var(--ink); width: 300px; }
  .s16 .bl { font-size: 18px; width: 220px; gap: 19px; }

  /* 17 — الطلبات الرئيسية */
  .s17 .pn { top: 0; inset-inline-start: 646px; width: 599px; height: 720px; }
  .s17 .ps { top: 0; inset-inline-start: 1245px; width: 35px; height: 720px; }
  .s17 .hs { font-size: 23px; line-height: 29px; font-weight: 700; width: 450px; }
  .s17 .n { inset-inline-start: 34px; font-size: 48px; font-weight: 300; color: var(--peri); line-height: 60px; }
  .s17 .ds { inset-inline-start: 35px; width: 62px; height: 4px; background: var(--navy); }
  .s17 .h { inset-inline-start: 164px; font-size: 20px; line-height: 25px; font-weight: 700; color: #000; }
  .s17 .t { inset-inline-start: 164px; font-size: 18px; line-height: 23px; color: var(--ink); width: 260px; }
  .s17 .ck { inset-inline-start: 697px; width: 38px; height: 38px; color: var(--green); }
  .s17 .ct { inset-inline-start: 765px; font-size: 18px; color: #fff; white-space: nowrap; }

  /* 18 — الأسئلة */
  .s18 .bgd { top: 0; inset-inline-start: 0; width: 1280px; height: 720px; background: var(--navy); }
  .s18 .lg { top: 64px; inset-inline-start: 58px; }
  .s18 .lg svg { color: var(--green); }
  .s18 .lg p { color: #fff; }
  .s18 .qa { top: 160px; inset-inline-start: 58px; font-size: 156px; line-height: 200px; font-weight: 800; color: #fff; letter-spacing: -4px; }
  html[lang="ar"] .s18 .qa { letter-spacing: 0; font-size: 140px; }
  .s18 .dq { top: 369px; inset-inline-start: 72px; font-size: 28.5px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s18 .tx { top: 439px; inset-inline-start: 72px; font-size: 19.5px; line-height: 25px; color: #fff; width: 500px; }
  .s18 .n { inset-inline-start: 689px; font-size: 29px; font-weight: 300; color: var(--green); }
  .s18 .h { inset-inline-start: 768px; font-size: 20px; font-weight: 700; color: #fff; }
  .s18 .t { inset-inline-start: 768px; font-size: 18px; color: #fff; white-space: nowrap; }
  .s18 .ln { inset-inline-start: 768px; width: 140px; height: 1px; background: var(--peri); }

  /* 19 — الشكر */
  .s19 .bgl { top: 0; inset-inline-start: 0; width: 670px; height: 479px; background: linear-gradient(135deg, #6779CB 0%, #5A6CB8 30%, #46559A 60%, #2E3B7C 100%); }
  .s19 .bgr { top: 0; inset-inline-start: 670px; width: 610px; height: 479px; }
  .s19 .bgb { top: 655px; inset-inline-start: 0; width: 1280px; height: 65px; }
  .s19 .wb { top: 479px; inset-inline-start: 35px; width: 1245px; height: 176px; }
  .s19 .dk { top: 479px; inset-inline-start: 0; width: 35px; height: 176px; background: var(--deep); }
  .s19 .ty { top: 172px; inset-inline-start: 34px; font-size: 68px; line-height: 88px; font-weight: 700; letter-spacing: -0.5px; }
  .s19 .ty span { display: block; } .s19 .ty .g { color: var(--green); } .s19 .ty .w { color: #fff; }
  html[lang="ar"] .s19 .ty { font-weight: 800; font-size: 66px; }
  .s19 .lg { top: 88px; inset-inline-start: 936px; gap: 38px; }
  .s19 .lg svg { color: var(--green); }
  .s19 .lg p { color: #fff; }
  .s19 .tx { top: 288px; inset-inline-start: 740px; width: 480px; font-size: 19.5px; line-height: 25px; color: #fff; }
  .s19 .ib { top: 415px; width: 73px; height: 64px; background: #fff; display: grid; place-items: center; color: var(--navy); }
  .s19 .ib svg { width: 40px; height: 40px; }
  .s19 .tri { top: 415px; width: 67px; height: 64px; background: linear-gradient(225deg, #6779CB 0%, #4B5A9F 45%, #2A3366 100%); clip-path: polygon(0 0, 100% 100%, 0 100%); }
  .s19 .ds { top: 511px; width: 62px; height: 4px; background: var(--navy); }
  .s19 .h { top: 539px; font-size: 20px; font-weight: 700; color: var(--navy); }
  html[lang="ar"] .s19 .h { font-size: 21px; }
  .s19 .t { top: 572px; font-size: 18px; color: #333; }"""

# ---------- الأيقونات ----------
LOGO = ('<svg viewBox="0 0 56 60" aria-hidden="true"><path d="M14 6 C 26 3 40 6 49 11 C 53 22 52 40 47 51 C 36 56 22 56 9 53 C 4 42 4 26 7 13 C 8 9 10 7 14 6 Z" '
        'fill="none" stroke="currentColor" stroke-width="9" stroke-linejoin="round"/></svg>')
ARR = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true">'
       '<circle cx="12" cy="12" r="9.6"/><path d="M7.2 12h9.2m-3.8-3.8 3.8 3.8-3.8 3.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')
TARGET = ('<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3.6" aria-hidden="true"><circle cx="22" cy="26" r="19"/><circle cx="22" cy="26" r="12"/>'
          '<circle cx="22" cy="26" r="4.5" fill="currentColor"/><path d="M22 26 40 8" stroke-linecap="round"/><path d="M35 4v8h8" fill="currentColor" stroke-linejoin="round"/></svg>')
BULB = ('<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3.2" aria-hidden="true"><path d="M24 4a13 13 0 0 0-8 23.3c1.8 1.5 2.6 3.4 2.6 5.7h10.8c0-2.3.8-4.2 2.6-5.7A13 13 0 0 0 24 4z" stroke-linejoin="round"/>'
        '<path d="M18.5 37.5h11M19.5 42h9M21.5 46h5" stroke-linecap="round"/></svg>')
GROW = ('<svg viewBox="0 0 48 48" fill="currentColor" aria-hidden="true"><path d="M3 4v41h43v-3.4H6.4V4z"/><rect x="10" y="30" width="6.5" height="10"/><rect x="19.5" y="23" width="6.5" height="17"/>'
        '<rect x="29" y="25" width="6.5" height="15"/><rect x="38.5" y="13" width="6.5" height="27"/><path d="M9 25 19 15l9 6 11-12" fill="none" stroke="currentColor" stroke-width="2.6"/><path d="M34 7h7v7z"/></svg>')
CHEV = ('<svg viewBox="0 0 37 28" fill="currentColor" aria-hidden="true"><path d="M1 1h6l9 13-9 13H1l9-13z"/><path d="M11 1h6l9 13-9 13h-6l9-13z"/><path d="M21 1h6l9 13-9 13h-6l9-13z"/></svg>')
STAR = ('<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15.5" fill="#36FF8B"/>'
        '<path d="M16 6.6l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L16 21l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z" fill="#245E61"/></svg>')
MINUS = ('<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15.5" fill="#A9D3EE"/><rect x="9" y="14.6" width="14" height="2.8" rx="1.4" fill="#E9F4FB"/></svg>')
CHECK = ('<svg viewBox="0 0 38 38" fill="none" stroke="currentColor" aria-hidden="true"><rect x="2" y="2" width="34" height="34" stroke-width="3.4"/>'
         '<path d="M10 19.5l6.5 6.5L28.5 12" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
MAIL = ('<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" aria-hidden="true"><path d="M3 16 20 4l17 12v21H3z"/>'
        '<path d="M3 16l17 12 17-12"/><path d="M3 37l13-11m21 11L24 26"/><path d="M9 20V9h22v11" fill="#fff"/><path d="M13 13h14M13 17h14" stroke-linecap="round"/></svg>')
GLOBE = ('<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="20" cy="20" r="16"/><ellipse cx="20" cy="20" rx="7" ry="16"/>'
         '<path d="M4 20h32M6.5 12h27M6.5 28h27"/></svg>')
PHONE = ('<svg viewBox="0 0 40 40" fill="currentColor" aria-hidden="true"><path d="M11.5 6.5l4.2 6.2-2.7 3.4c1.5 3.6 4.4 6.6 8 8.3l3.3-2.7 6.3 4.1-2.7 5.4c-.6 1.1-1.9 1.6-3 1.2C14.8 29 9.3 23.5 6.6 13.4c-.3-1.2.2-2.4 1.3-3z"/>'
         '<path d="M23 9.5a8 8 0 0 1 7.5 7.5M23 4.6a13 13 0 0 1 12.4 12.4M23 14a3.5 3.5 0 0 1 3 3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>')


def css(**kw):
    return ' style="%s"' % '; '.join('%s: %s' % (k.replace('_', '-'), (v if isinstance(v, str) else '%gpx' % v)) for k, v in kw.items())


def B(cls, x, y, w, h):
    """كتلة لونية بإحداثيات منطقية."""
    return '<div class="b %s"%s></div>' % (cls, css(top=y, inset_inline_start=x, width=w, height=h))


def logo():
    return '<div class="lg">%s<p>§LOGO§</p></div>' % LOGO


def head(n):
    return '<p class="co">§CO§</p><h1 class="st">§T%dA§<b>§T%d§</b>§T%dB§</h1>' % (n, n, n)


def bullet(x, y, token='BUL', cls=''):
    return '<div class="bl%s"%s>%s<p>§%s§</p></div>' % ((' ' + cls) if cls else '', css(top=y, inset_inline_start=x), ARR, token)


DTR = B('gr dtr1', 1051, 0, 61, 60) + B('pe dtr2', 1173, 0, 107, 60) + B('pe dtr3', 1112, 60, 168, 71)

# ---------- الشرائح ----------


def s1():
    return (B('pe', 682, 0, 299, 229) + B('pe', 682, 229, 162, 131) + B('nv', 981, 229, 136, 131) + B('gr', 844, 360, 137, 131)
            + B('nv', 1117, 360, 163, 131) + B('nv', 981, 491, 299, 229)
            + '<div class="lg" style="top: 87px; inset-inline-start: 72px">%s<p>§LOGO§</p></div>' % LOGO
            + '<h1 class="tt">§CTT§</h1><h2 class="pt">§CPT§</h2><p class="tx">§TXW§</p>')


def s2():
    s = (B('pe', 168, 459, 168, 71) + B('pe', 229, 530, 107, 60) + B('gr', 107, 530, 61, 60) + B('nv', 168, 590, 61, 60)
         + B('nv', 0, 590, 107, 60) + B('nv', 0, 650, 168, 70)
         + '<p class="co2">§CO§</p><h1 class="tt">§TOC§</h1><p class="tx">§STMT2§</p>')
    for i in range(5):
        y = 132 + i * 111
        s += '<p class="n"%s>0%d</p><h2 class="h"%s>§HP§</h2>' % (css(top=y), i + 1, css(top=y + 8))
        if i < 4:
            s += '<div class="row"%s><i></i><i></i></div>' % css(top=200 + i * 114 - (1 if i == 0 else 0))
    return s


def sec(n):
    return (B('pe', 491, 0, 298, 229) + B('pe', 491, 229, 162, 131) + B('nv', 789, 229, 137, 131) + B('gr', 653, 360, 136, 131)
            + B('nv', 926, 360, 354, 131) + B('nv', 789, 491, 491, 229)
            + logo() + '<h1 class="tt">§TOPIC§</h1><p class="tx">§STMT§</p><div class="big" aria-hidden="true"><bdi dir="ltr">0%d</bdi></div>' % n)


def s4():
    s = head(4)
    for i, (x, ic) in enumerate([(36, TARGET), (322, BULB), (611, GROW)]):
        c = ' c%d' % (i + 1)
        s += ('<div class="ic%s">%s</div><div class="ds%s"></div><h2 class="h%s">§E%dH§</h2><p class="tx%s">§TXS§</p>'
              % (c, ic, c, c, i + 1, c))
        s += bullet(x, 507, 'BUL') + bullet(x, 584, 'BUL')
    s += '<div class="pn nv"></div><h2 class="ph">§HHU§</h2>'
    for i, (y, v) in enumerate([(258, 'K1'), (355, 'K2'), (453, 'K3'), (562, 'K4')]):
        s += '<p class="kl"%s>§ITX§</p><p class="kv"%s>§%s§</p>' % (css(top=y), css(top=y - 10), v)
    for y in (320, 421, 519):
        s += '<div class="kd"%s></div>' % css(top=y)
    return s


def s5():
    s = (head(5) + '<p class="hs">§HS5§</p><p class="tx">§TXL§</p>'
         + B('pe', 719, 141, 73, 61) + B('nv', 1094, 141, 73, 61)
         + B('nv', 416, 202, 303, 284) + B('pe', 792, 202, 302, 284) + B('gr', 1167, 202, 113, 284)
         + '<p class="bv"%s><bdi dir="ltr">84<sup>%%</sup></bdi></p><p class="bt"%s>§TXS§</p>' % (css(inset_inline_start=449), css(inset_inline_start=449))
         + '<p class="bv"%s><bdi dir="ltr">3.2<sup>§XS§</sup></bdi></p><p class="bt"%s>§TXS§</p>' % (css(inset_inline_start=822), css(inset_inline_start=822))
         + '<div class="band"></div>')
    for i, x in enumerate([34, 341, 646, 952]):
        s += ('<p class="stp"%s>§STEP§ %d</p><div class="sl"%s></div><h2 class="sh"%s>§HHU§</h2><p class="sx"%s>§TXD§</p>'
              % (css(inset_inline_start=x), i + 1, css(inset_inline_start=x), css(inset_inline_start=x), css(inset_inline_start=x)))
    return s


def s6():
    s = (head(6) + B('pe', 1132, 75, 73, 67) + B('pe', 1207, 143, 73, 66)
         + B('nv', 0, 209, 418, 317) + B('nv', 73, 526, 345, 61) + B('pe', 418, 209, 862, 378)
         + B('gr', 73, 587, 73, 66) + B('gr', 148, 654, 73, 66)
         + '<p class="hs">§STS§</p><p class="tx">§TXL§</p>')
    for i, x in enumerate([450, 735, 1020]):
        s += ('<p class="n"%s>0%d</p><div class="ds"%s></div><h2 class="h"%s>§HPU§</h2><p class="t"%s>§TXS§</p>'
              % (css(inset_inline_start=x), i + 1, css(inset_inline_start=x), css(inset_inline_start=x), css(inset_inline_start=x)))
    return s


def s7():
    s = head(7) + B('nv', 646, 0, 278, 720)
    for i, x in enumerate([34, 340, 669, 951]):
        on = ' on' if i == 2 else ''
        if i != 2:
            s += '<div class="cd"%s></div>' % css(inset_inline_start=x, top=215 if i < 3 else 217)
        tx = x + 23 if i != 2 else x
        dy = 0
        s += ('<p class="n%s"%s>0%d</p><div class="ds%s"%s></div><h2 class="h%s"%s>§HPU§</h2><p class="t%s"%s>§TXS§</p>'
              % (on, css(inset_inline_start=tx, top=241 + dy), i + 1, on, css(inset_inline_start=tx, top=312 + dy),
                 on, css(inset_inline_start=tx, top=353 + dy), on, css(inset_inline_start=tx, top=428 + dy)))
    return s


def s8():
    s = head(8) + DTR + '<div class="pn nv"></div><p class="hs">§STS§</p><p class="tx">§TXL3§</p>'
    for i, v in enumerate(['700', '300', '100']):
        s += ('<div class="bd b%d"><div class="bg flip"></div><div class="sd"></div>'
              '<p class="v"><bdi dir="ltr"><small>$</small>%sM</bdi></p><h2 class="h">§HHU§</h2><p class="t">§TXS§</p></div>' % (i + 1, v))
    return s


def s9():
    s = head(9) + DTR
    for i, x in enumerate([67, 462, 858]):
        s += '<div class="cd"%s></div>' % css(inset_inline_start=x)
        if i < 2:
            s += '<div class="cn"%s></div><div class="cv"%s>%s</div>' % (css(inset_inline_start=x + 335), css(inset_inline_start=x + 349), CHEV)
        s += ('<h2 class="h"%s>§HHU§</h2><p class="tab"%s>§ITU§</p><p class="t"%s>§TXS§</p>'
              % (css(inset_inline_start=x + 23), css(inset_inline_start=x + 1), css(inset_inline_start=x + 23)))
        s += bullet(x + 25, 380) + bullet(x + 25, 458)
    s += '<div class="bar nv"></div>'
    for x, v in [(79, '85%'), (474, '3.2x'), (870, '120%')]:
        vv = '<bdi dir="ltr">%s</bdi>' % v if v != '3.2x' else '§X32§'
        s += '<p class="kv"%s>%s</p><p class="kl"%s>§HHU§</p>' % (css(inset_inline_start=x), vv, css(inset_inline_start=x))
    return s


def s10():
    s = head(10) + DTR + '<div class="r1"></div><div class="r2"></div>'
    for i, x in enumerate([133, 413, 692, 970]):
        s += '<div class="ch %s"%s></div>' % ('ca' if i % 2 == 0 else 'cb', css(inset_inline_start=x))
        s += '<p class="sg"%s>§STAGE§ %d</p><h2 class="h"%s>§HHU§</h2>' % (css(inset_inline_start=x + 17), i + 1, css(inset_inline_start=x + 17))
        for y in (341, 419, 508, 585):
            s += bullet(x + 22, y)
    s += '<h2 class="vl"%s>§HHT§</h2>' % css(top=386, inset_inline_start=-31, color='#2A78AE')
    s += '<h2 class="vl"%s>§HHT§</h2>' % css(top=552, inset_inline_start=-31, color='#6774B8')
    return s


def s11():
    s = head(11) + DTR
    rows = [(258, 98, 'ra'), (356, 99, 'rb'), (455, 98, 'ra'), (553, 98, 'rb')]
    for y, h, c in rows:
        s += '<div class="rw %s"%s></div>' % (c, css(top=y, height=h))
    s += '<div class="ca"></div><div class="cc"></div><div class="yb"></div>'
    s += '<h2 class="h0">§HHT§</h2>'
    for x, w, t, y in [(307, 199, 'YB', ' y'), (519, 247, 'CA', ''), (766, 243, 'CB', ''), (1009, 247, 'CC', '')]:
        s += '<h2 class="hd%s"%s>§%s§</h2>' % (y, css(inset_inline_start=x, width=w), t)
    marks = [[1, 1, 0, 0], [1, 1, 0, 1], [1, 0, 1, 1], [1, 0, 1, 0]]
    for r, (y, h, c) in enumerate(rows):
        s += '<p class="q"%s>§STD§</p>' % css(top=y + h / 2 - 23)
        for k, cx in enumerate([406, 640, 886, 1133]):
            s += '<div class="mk"%s>%s</div>' % (css(top=y + h / 2 - 16 + 1, inset_inline_start=cx - 16), STAR if marks[r][k] else MINUS)
    return s


def s13():
    s = '<p class="co">§CO§</p><h1 class="st">§T13A§<b>§T13§</b>§T13B§</h1>' + DTR
    for i in range(4):
        s += ('<div class="sp p%d"><div class="hd"></div><div class="bd flip"></div><h2>§STH§</h2>'
              '<div class="bl" style="top: 199px">%s<p>§BUL§</p></div><div class="bl" style="top: 283px">%s<p>§BUL§</p></div></div>' % (i + 1, ARR, ARR))
    return s


def s14():
    s = head(14) + DTR
    cols = [(70, 72, '#263054', 'leader-1', '#263054'), (379, 374, '#6779CB', 'leader-2', '#6779CB'),
            (679, 677, '#51D6FF', 'leader-3', '#00C1FC'), (977, 979, '#263054', 'leader-1', '#263054')]
    for i, (tx, px, col, img, sq) in enumerate(cols):
        dc = '#51D6FF' if i == 2 else col
        s += ('<h2 class="nm"%s>§NAME§</h2><p class="rl"%s>§ROLE§</p><div class="ds"%s></div>'
              '<img class="ph" src="/templates/freeform/sl-high-stakes-pitch-deck/assets/%s.jpg" alt="§ALT§"%s>'
              '<div class="sq"%s></div><p class="t"%s>§TXS§</p>'
              % (css(inset_inline_start=tx, color=col), css(inset_inline_start=tx), css(inset_inline_start=px, background=dc),
                 img, css(inset_inline_start=px), css(inset_inline_start=px + 209, background=sq), css(inset_inline_start=px)))
    return s


def s15():
    s = head(15) + DTR
    for x in (42, 345):
        s += '<h2 class="h"%s>§HP2§</h2><p class="t"%s>§TXS§</p>' % (css(inset_inline_start=x), css(inset_inline_start=x))
    s += '<div class="dv"></div><div class="pn nv"></div>'
    for x, v, c in [(41, '800<sup>+</sup>', '#6779CB'), (236, '$5.4<sup>B</sup>', '#36FF8B'), (435, '75<sup>%</sup>', '#51D6FF')]:
        s += '<p class="kv"%s><bdi dir="ltr">%s</bdi></p><p class="kt"%s>§TXD2§</p>' % (css(inset_inline_start=x, color=c), v, css(inset_inline_start=x))
    s += '<h2 class="ch">§HHT§</h2><svg class="cs" id="fin-chart" viewBox="0 0 580 380" aria-hidden="true"></svg>'
    return s


def s16():
    s = head(16) + DTR
    cols = [(0, 466, 232, 97, '#97A4D1', '#A6B0D8', '#263054', '#BCC1DF', 190, '#111', 36),
            (466, 366, 178, 129, '#C5CBEB', '#D1D7EF', '#6779CB', '#DDE0F3', 160, '#6779CB', 27),
            (832, 448, 131, 154, '#B3FFD2', '#CCFFE0', '#00E861', '#E6FEEE', 125, '#0BA04B', 27)]
    for i, (x, w, y, hh, c1, c2, bar, c3, fade, vc, vx) in enumerate(cols):
        by = y + hh
        s += '<div class="hd"%s></div>' % css(top=y, inset_inline_start=x, width=w, height=hh, background='linear-gradient(180deg, %s, %s)' % (c1, c2))
        s += '<div class="bar"%s></div>' % css(top=by, inset_inline_start=x, width=w, background=bar)
        s += '<div class="bdy"%s></div>' % css(top=by + 22, inset_inline_start=x, width=w, height=fade, background='linear-gradient(180deg, %s 0%%, rgba(255,255,255,0) 100%%)' % c3)
        v = ['700', '300', '400'][i]
        s += '<p class="v"%s><bdi dir="ltr"><small>$</small>%sM</bdi></p>' % (css(top=by - 72, inset_inline_start=x + vx, color=vc), v)
        tx = [42, 503, 868][i]
        s += '<p class="t"%s>§TXS2§</p>' % css(inset_inline_start=tx)
        s += bullet(tx + 4, 462) + bullet(tx + 4, 546)
    return s


def s17():
    s = head(17) + '<div class="pn nv"></div><div class="ps pe"></div>'
    s += '<p class="hs"%s>§STS2§</p>' % css(top=220, inset_inline_start=39, color='#000')
    for k, y in enumerate([330, 504]):
        s += ('<p class="n"%s>0%d</p><div class="ds"%s></div><h2 class="h"%s>§HPU§</h2><p class="t"%s>§TXS2§</p>'
              % (css(top=y), k + 1, css(top=y + 71), css(top=y + 6), css(top=y + 79)))
    s += '<p class="hs"%s>§STS2§</p>' % css(top=217, inset_inline_start=697, color='#fff')
    for y in (332, 421, 508, 597):
        s += '<div class="ck"%s>%s</div><p class="ct"%s>§TXW§</p>' % (css(top=y), CHECK, css(top=y + 6))
    return s


def s18():
    s = ('<div class="bgd"></div>' + B('cy', 1117, 0, 163, 76) + B('cy', 1162, 76, 118, 42) + B('gr', 1071, 76, 45, 43)
         + B('pe', 1017, 119, 54, 43) + B('pe', 1017, 162, 99, 76) + B('gr', 0, 656, 66, 64) + B('wh', 66, 656, 67, 64)
         + logo() + '<h1 class="qa">§QA§</h1><h2 class="dq">§DQ§</h2><p class="tx">§TXL2§</p>')
    for i, y in enumerate([288, 424, 572]):
        s += ('<p class="n"%s>0%d</p><h2 class="h"%s>§HP§</h2><p class="t"%s>§TXW§</p>'
              % (css(top=y), i + 1, css(top=y - 1), css(top=y + 39)))
    for y in (384, 524):
        s += '<div class="ln"%s></div>' % css(top=y)
    return s


def s19():
    s = ('<div class="bgl flip"></div><div class="bgr nv"></div><div class="bgb nv"></div><div class="wb wh"></div><div class="dk"></div>'
         + '<h1 class="ty"><span class="g">§TY§</span><span class="w">§CW§</span></h1>' + logo() + '<p class="tx">§TXL2§</p>')
    for i, (x, ic, k) in enumerate([(108, MAIL, 'EM'), (531, GLOBE, 'WB'), (961, PHONE, 'CT')]):
        s += '<div class="tri flip"%s></div>' % css(inset_inline_start=x + 73)
        s += '<div class="ib"%s>%s</div>' % (css(inset_inline_start=x), ic)
        tx = [127, 549, 976][i]
        s += ('<div class="ds"%s></div><h2 class="h"%s>§%s§</h2><p class="t"%s>§TXD3§</p>'
              % (css(inset_inline_start=tx), css(inset_inline_start=tx + 1), k, css(inset_inline_start=tx + 1)))
    return s


SLIDES = [s1(), s2(), sec(1), s4(), s5(), s6(), s7(), s8(), s9(), s10(), s11(), sec(2), s13(), s14(), s15(), s16(), s17(), s18(), s19()]
# صنف مشترك لشريحتي الفاصل (3 و12)
SLIDES[2] = '<div class="sec" style="position:absolute; inset:0">' + SLIDES[2] + '</div>'
SLIDES[11] = '<div class="sec" style="position:absolute; inset:0">' + SLIDES[11] + '</div>'

# ---------- الرسم البياني ----------
JSON_BLOCKS = {'chart-data': {
    'ar': {'labels': ['البند 1', 'البند 2', 'البند 3'], 'max': 12, 'step': 3,
           'series': [{'name': 'السلسلة 1', 'color': '#263054', 'values': [4.3, 2.5, 3.5]},
                      {'name': 'السلسلة 2', 'color': '#6779CB', 'values': [2.4, 4.4, 1.8]},
                      {'name': 'السلسلة 3', 'color': '#36FF8B', 'values': [2, 2, 3]}]},
    'en': {'labels': ['Item 1', 'Item 2', 'Item 3'], 'max': 12, 'step': 3,
           'series': [{'name': 'Series 1', 'color': '#263054', 'values': [4.3, 2.5, 3.5]},
                      {'name': 'Series 2', 'color': '#6779CB', 'values': [2.4, 4.4, 1.8]},
                      {'name': 'Series 3', 'color': '#36FF8B', 'values': [2, 2, 3]}]}}}

EXTRA_SCRIPT = r"""  // رسم أعمدة مكدّسة (الشريحة 15) من كتلة chart-data؛ الفئة الأولى في جهة البداية
  (function () {
    var d = JSON.parse(document.getElementById('chart-data').textContent), svg = document.getElementById('fin-chart');
    var W = 580, px0 = 60, px1 = 562, y0 = 337, y1 = 23, bw = 66, s = '', n = d.labels.length;
    function fx(x) { return RTL ? W - x : x; }
    var unit = (y0 - y1) / d.max, step = (px1 - px0) / n;
    for (var v = 0; v <= d.max; v += d.step) {
      var y = y0 - v * unit;
      s += '<line x1="' + fx(px0) + '" x2="' + fx(px1) + '" y1="' + y + '" y2="' + y + '" stroke="#D9D9D9" stroke-width="1"/>';
      s += '<text x="' + fx(px0 - 16) + '" y="' + (y + 5) + '" text-anchor="' + (RTL ? 'start' : 'end') + '">' + v + '</text>';
    }
    for (var i = 0; i < n; i++) {
      var cx = fx(px0 + step * (i + .5) - 3), acc = 0;
      d.series.forEach(function (sr) {
        var val = sr.values[i], top = y0 - (acc + val) * unit;
        s += '<rect x="' + (cx - bw / 2) + '" y="' + top + '" width="' + bw + '" height="' + (val * unit) + '" fill="' + sr.color + '"/>';
        acc += val;
      });
      s += '<text x="' + cx + '" y="' + (y0 + 28) + '" text-anchor="middle">' + d.labels[i] + '</text>';
    }
    svg.innerHTML = s;
  })();"""

# ---------- النصوص ----------
STR = {
    'ar': {
        'LOGO': 'شعار شركتك<br>هنا', 'CO': 'اسم شركتك هنا',
        'CTT': 'عرض استثماري<br>عالي المخاطر<br>للمستثمرين', 'CPT': 'نموذج عرض تقديمي',
        'TXS': 'أدرج النص المطلوب هنا.<br>هذا نص توضيحي.', 'TXW': 'أدرج النص المطلوب هنا. هذا نص توضيحي.',
        'HS5': 'أدرج عبارتك الرئيسية هنا. عبارة موجزة عن موضوعك.', 'TXL3': 'أدرج النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'TOC': 'جدول<br>المحتويات', 'STMT2': 'أدرج عبارتك الرئيسية هنا.<br>عبارة موجزة عن موضوعك.',
        'HP': 'عنوان نائب', 'HP2': 'عنوان<br>نائب', 'HPU': 'عنوان<br>نائب',
        'TOPIC': 'عنوان الموضوع<br>النائب', 'STMT': 'أدرج عبارتك الرئيسية هنا.<br>عبارة موجزة عن موضوعك.',
        'T4A': '', 'T4': 'الملخص التنفيذي', 'T4B': '',
        'E1H': 'الفرصة<br>المتاحة', 'E2H': 'الحل<br>المقترح', 'E3H': 'استراتيجية<br>النمو',
        'BUL': 'أدرج النص المطلوب هنا.', 'HHU': 'العنوان هنا', 'ITX': 'أدرج نصك هنا',
        'K1': '<bdi dir="ltr">3.2x</bdi>', 'K2': '<bdi dir="ltr">$4.2M</bdi>', 'K3': '<bdi dir="ltr">98%</bdi>', 'K4': '<bdi dir="ltr">86%</bdi>',
        'T5A': '', 'T5': 'المشكلة', 'T5B': '',
        'TXL': 'أدرج النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'XS': '×', 'STEP': 'الخطوة', 'TXD': 'أدرج النص المطلوب هنا.',
        'T6A': '', 'T6': 'الحل', 'T6B': '', 'STS': 'أدرج عبارتك الرئيسية هنا. هذا نص توضيحي.',
        'T7A': '', 'T7': 'آلية العمل', 'T7B': '',
        'T8A': '', 'T8': 'فرصة السوق', 'T8B': '',
        'T9A': '', 'T9': 'نموذج العمل', 'T9B': '', 'ITU': 'أدرج النص هنا', 'X32': '<bdi dir="ltr">3.2x</bdi>',
        'T10A': '', 'T10': 'الإنجازات والمحطات', 'T10B': '', 'STAGE': 'المرحلة', 'HHT': 'العنوان هنا',
        'T11A': '', 'T11': 'المشهد التنافسي', 'T11B': '',
        'YB': 'نشاطك التجاري', 'CA': 'الشركة أ', 'CB': 'الشركة ب', 'CC': 'الشركة ج', 'STD': 'أدرج العبارة المطلوبة هنا.',
        'T13A': '', 'T13': 'استراتيجية الدخول إلى السوق', 'T13B': '', 'STH': 'أدرج عبارتك<br>الرئيسية هنا.',
        'T14A': '', 'T14': 'فريق القيادة', 'T14B': '', 'NAME': 'الاسم هنا', 'ROLE': 'المنصب هنا', 'ALT': 'صورة عضو في فريق القيادة',
        'T15A': '', 'T15': 'التوقعات المالية', 'T15B': '', 'TXD2': 'أدرج النص<br>المطلوب هنا.',
        'T16A': '', 'T16': 'استخدام الأموال', 'T16B': '', 'TXS2': 'أدرج النص المطلوب هنا.<br>هذا نص توضيحي.',
        'T17A': '', 'T17': 'الطلبات الرئيسية', 'T17B': '', 'STS2': 'أدرج عبارتك الرئيسية هنا.<br>هذا نص توضيحي.',
        'QA': 'س و ج', 'DQ': 'هل لديكم أي أسئلة؟', 'TXL2': 'أدرج النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'TY': 'شكرًا لكم', 'CW': 'تواصلوا معنا', 'EM': 'البريد الإلكتروني', 'WB': 'الموقع الإلكتروني', 'CT': 'التواصل',
        'TXD3': 'أدرج النص المطلوب هنا.',
    },
    'en': {
        'LOGO': 'YOUR COMPANY<br>LOGO HERE', 'CO': 'YOUR COMPANY NAME HERE',
        'CTT': 'HIGH-STAKES<br>INVESTOR<br>PITCH DECK', 'CPT': 'PRESENTATION TEMPLATE',
        'TXS': 'Insert your desired text here. This is a sample text.', 'TXW': 'Insert your desired text here. This is a sample text.',
        'HS5': 'Insert your heading statement here. A brief statement about your topic.', 'TXL3': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'TOC': 'TABLE OF<br>CONTENTS', 'STMT2': 'Insert your heading statement here.<br>A brief statement about your topic.',
        'HP': 'Heading Placeholder', 'HP2': 'Heading<br>Placeholder', 'HPU': 'HEADING<br>PLACEHOLDER',
        'TOPIC': 'TOPIC TITLE<br>PLACEHOLER', 'STMT': 'Insert your heading statement here.<br>A brief statement about your topic.',
        'T4A': '', 'T4': 'EXECUTIVE SUMMARY', 'T4B': ' SLIDE',
        'E1H': 'THE<br>OPPORTUNITY', 'E2H': 'THE<br>SOLUTION', 'E3H': 'GROWTH<br>STRATEGY',
        'BUL': 'Insert your desired<br>text here.', 'HHU': 'HEADING HERE', 'ITX': 'Insert your text here',
        'K1': '3.2x', 'K2': '$4.2M', 'K3': '98%', 'K4': '86%',
        'T5A': '', 'T5': 'THE PROBLEM', 'T5B': ' SLIDE',
        'TXL': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'XS': 'X', 'STEP': 'STEP', 'TXD': 'Insert your desired<br>text here.',
        'T6A': '', 'T6': 'THE SOLUTION', 'T6B': ' SLIDE', 'STS': 'Insert your heading statement here. This is a sample text.',
        'T7A': '', 'T7': 'HOW IT WORKS', 'T7B': ' SLIDE',
        'T8A': '', 'T8': 'MARKET OPPORTUNITY', 'T8B': ' SLIDE',
        'T9A': '', 'T9': 'BUSINESS MODEL', 'T9B': ' SLIDE', 'ITU': 'INSERT TEXT HERE', 'X32': '3.2x',
        'T10A': '', 'T10': 'TRACTION &amp; MILESTONES', 'T10B': ' SLIDE', 'STAGE': 'STAGE', 'HHT': 'Heading Here',
        'T11A': '', 'T11': 'COMPETITIVE LANDSCAPE', 'T11B': ' SLIDE',
        'YB': 'YOUR BUSINESS', 'CA': 'COMPANY A', 'CB': 'COMPANY B', 'CC': 'COMPANY C', 'STD': 'Insert your desired<br>statement here.',
        'T13A': '', 'T13': 'GO-TO-MARKET STRATEGY', 'T13B': ' SLIDE', 'STH': 'Insert your<br>heading<br>statement&nbsp; here.',
        'T14A': '', 'T14': 'OUR LEADERSHIP TEAM', 'T14B': ' SLIDE', 'NAME': 'NAME HERE', 'ROLE': 'ROLE HERE', 'ALT': 'Leadership team member photo',
        'T15A': '', 'T15': 'FINANCIAL PROJECTIONS', 'T15B': ' SLIDE', 'TXD2': 'Insert your<br>desired text here.',
        'T16A': '', 'T16': 'USE OF FUNDS', 'T16B': ' SLIDE', 'TXS2': 'Insert your desired text here.<br>This is a sample text.',
        'T17A': '', 'T17': 'KEY ASKS', 'T17B': ' SLIDE', 'STS2': 'Insert your heading statement here.<br>This is a sample text.',
        'QA': 'Q&amp;A', 'DQ': 'DO YOU HAVE ANY QUESTIONS?', 'TXL2': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'TY': 'Thank You', 'CW': 'Connect With Us', 'EM': 'EMAIL', 'WB': 'WEBSITE', 'CT': 'CONTACT',
        'TXD3': 'Insert your desired text here.',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'finance', 'icon': '💼',
    'name': 'عرض استثماري عالي المخاطر', 'nameEn': 'High-Stakes Investor Pitch Deck',
    'description': '19 شريحة لعرض المستثمرين: المشكلة والحل والسوق ونموذج العمل والمنافسون والفريق والتوقعات المالية والتمويل',
    'descriptionEn': '19 investor pitch slides: problem, solution, market, business model, competitors, team, financials and funds',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'فاصل القسم الأول', 'titleEn': 'Section Divider 01'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'المشكلة', 'titleEn': 'The Problem', 'needsData': True},
        {'title': 'الحل', 'titleEn': 'The Solution'},
        {'title': 'آلية العمل', 'titleEn': 'How It Works'},
        {'title': 'فرصة السوق', 'titleEn': 'Market Opportunity', 'needsData': True},
        {'title': 'نموذج العمل', 'titleEn': 'Business Model', 'needsData': True},
        {'title': 'الإنجازات والمحطات', 'titleEn': 'Traction & Milestones'},
        {'title': 'المشهد التنافسي', 'titleEn': 'Competitive Landscape'},
        {'title': 'فاصل القسم الثاني', 'titleEn': 'Section Divider 02'},
        {'title': 'استراتيجية الدخول إلى السوق', 'titleEn': 'Go-to-Market Strategy'},
        {'title': 'فريق القيادة', 'titleEn': 'Our Leadership Team'},
        {'title': 'التوقعات المالية', 'titleEn': 'Financial Projections', 'needsData': True},
        {'title': 'استخدام الأموال', 'titleEn': 'Use of Funds', 'needsData': True},
        {'title': 'الطلبات الرئيسية', 'titleEn': 'Key Asks'},
        {'title': 'الأسئلة والأجوبة', 'titleEn': 'Q&A'},
        {'title': 'شكرًا وتواصل معنا', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والمربعات الزخرفية، وغيّر النصوص والأرقام فقط؛ '
              'أرقام الرسم المكدّس في شريحة التوقعات المالية تُعدَّل في كتلة chart-data (الفئات والسلاسل الثلاث وألوانها).'),
}
