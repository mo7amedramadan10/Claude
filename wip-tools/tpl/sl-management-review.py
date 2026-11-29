# -*- coding: utf-8 -*-
# نموذج «المراجعة الإدارية»: ثلاث عشرة شريحة بهوية كحلية مخضرّة وأزرق مخضر وبرتقالي خوخي، وزخارف مثلثات متراكبة شفافة.
KEY = 'sl-management-review'
TITLE = {'ar': 'المراجعة الإدارية', 'en': 'Management Review'}
COMMENT = ('نموذج «المراجعة الإدارية»: غلاف بصورة اجتماع ومثلثات شفافة، وشرائح محتوى برأس موحّد (اسم الشركة + عنوان بجزء غامق وجزء رفيع) '
           'وزخرفة مثلثات في الزاوية: جدول أعمال، نظرة تنفيذية، أهداف استراتيجية، لوحة أداء برسمين، أداء تشغيلي، جودة وامتثال، '
           'تقييم مخاطر، فرص تحسين، قرارات إدارية، خطة عمل، ملخص ختامي، وشريحة شكر وتواصل.')
VARS = ('--ink: #122B30; --ink-2: #111111; --accent: #3F8E9F; --bg: #FFFFFF; --dark: #122B30; --teal: #3F8E9F; '
        '--teal-2: #2F6B76; --mint: #82CACA; --cyan: #B4E0E1; --ice: #D7EAF0; --orange: #DA9164; --tan: #C8936F; --gray: #E5E5E5;')
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .frame > * { position: absolute; margin: 0; }
  .frame p, .frame h1, .frame h2, .frame h3, .frame ul { margin: 0; padding: 0; }
  .frame ul { list-style: none; }
  html[dir="rtl"] .mir { transform: scaleX(-1); }
  html[lang="ar"] b, html[lang="ar"] strong { font-weight: 800; }
  .ic { display: block; flex: none; }
  /* الرأس المشترك لشرائح المحتوى */
  .co { top: 70px; inset-inline-start: 42px; font-size: 17px; line-height: 26px; letter-spacing: 4.6px; color: var(--ink-2); white-space: nowrap; }
  .ttl { top: 108px; inset-inline-start: 35px; font-size: 42px; line-height: 56px; font-weight: 400; color: var(--ink); white-space: nowrap; letter-spacing: -0.3px; }
  .ttl b { font-weight: 700; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 19px; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-weight: 400; font-size: 42px; }
  .intro { top: 184px; inset-inline-start: 37px; font-size: 22px; line-height: 29px; color: var(--ink-2); }
  .nw { white-space: nowrap; }
  /* زخرفة الزاوية العلوية */
  .corner { top: 0; inset-inline-end: 0; width: 150px; height: 110px; }
  html[dir="rtl"] .corner, html[dir="rtl"] .deco { transform: scaleX(-1); }
  /* أيقونة سهم دائري للنقاط */
  .bl { display: flex; align-items: flex-start; gap: 16px; color: var(--ink-2); }
  .bl .ic { width: 18px; height: 18px; margin-top: 2px; }

  /* 1 الغلاف */
  .s1 { background: var(--dark); }
  .s1 .tri { top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  .s1 .photo { top: 0; inset-inline-start: 581px; width: 699px; height: 720px; object-fit: cover;
    clip-path: polygon(75px 0, 699px 0, 699px 720px, 0 720px, 204px 356px); }
  html[dir="rtl"] .s1 .photo, html[dir="rtl"] .s1 .tri { transform: scaleX(-1); }
  .logo { display: flex; align-items: center; gap: 30px; color: #fff; }
  .logo svg { flex: none; width: 56px; height: 62px; }
  .logo p { font-size: 18px; line-height: 23px; letter-spacing: 3px; white-space: nowrap; }
  html[lang="ar"] .logo p { letter-spacing: 0; font-size: 19px; line-height: 25px; }
  .s1 .logo { top: 67px; inset-inline-start: 43px; }
  .s1 .cvt { top: 263px; inset-inline-start: 40px; font-size: 64.5px; line-height: 76px; font-weight: 700; color: #fff; letter-spacing: -0.5px; }
  html[lang="ar"] .s1 .cvt { font-weight: 800; letter-spacing: 0; font-size: 70px; line-height: 80px; top: 252px; }
  .s1 .cvs { top: 434px; inset-inline-start: 42px; font-size: 30px; line-height: 40px; letter-spacing: 3.2px; color: var(--tan); white-space: nowrap; }
  html[lang="ar"] .s1 .cvs { letter-spacing: 0; font-size: 32px; }
  .s1 .rule { top: 525px; inset-inline-start: 35px; width: 621px; height: 1px; background: #fff; }
  .s1 .cvp { top: 557px; font-size: 18px; line-height: 23px; color: #fff; white-space: nowrap; }
  .s1 .cvp1 { inset-inline-start: 37px; } .s1 .cvp2 { inset-inline-start: 347px; }

  /* 2 جدول الأعمال */
  .s2 .intro { width: 368px; }
  .s2 .deco { top: 320px; inset-inline-start: 0; width: 560px; height: 400px; }
  .s2 .row { inset-inline-start: 526px; width: 700px; height: 70px; }
  .s2 .num { position: absolute; top: 0; inset-inline-start: 0; width: 125px; height: 55px; background: linear-gradient(to right, var(--ice) 0%, var(--ice) 55%, #fff 100%);
    font-size: 20px; line-height: 55px; letter-spacing: 2px; padding-inline-start: 25px; color: #2A3B40; }
  html[dir="rtl"] .s2 .num { background: linear-gradient(to left, var(--ice) 0%, var(--ice) 55%, #fff 100%); }
  .s2 .tp { position: absolute; top: 3px; inset-inline-start: 159px; font-size: 25px; line-height: 32px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s2 .ds { position: absolute; top: 14px; inset-inline-start: 393px; font-size: 18px; line-height: 23px; color: var(--ink-2); white-space: nowrap; }
  .s2 .r1 { top: 181px; } .s2 .r2 { top: 292px; } .s2 .r3 { top: 405px; } .s2 .r4 { top: 533px; }
  .s2 .hr { inset-inline-start: 526px; width: 700px; height: 1px; background: #D9D9D9; }
  .s2 .h1 { top: 269px; } .s2 .h2 { top: 383px; } .s2 .h3 { top: 504px; }

  /* 3 نظرة تنفيذية */
  .s3 .side { top: 0; inset-inline-start: 867px; width: 413px; height: 720px; background: var(--dark); }
  .s3 .hs { top: 214px; inset-inline-start: 37px; width: 360px; font-size: 30px; line-height: 39px; font-weight: 700; color: var(--ink); }
  .s3 .tx { inset-inline-start: 423px; font-size: 18px; line-height: 25px; color: var(--ink-2); white-space: nowrap; }
  .s3 .tx1 { top: 217px; } .s3 .tx2 { top: 307px; }
  .s3 .card { top: 360px; width: 414px; height: 310px; color: #fff; }
  .s3 .c1 { inset-inline-start: 0; width: 398px; background: var(--dark); clip-path: polygon(0 0, 345px 0, 398px 53px, 398px 310px, 0 310px); }
  .s3 .c2 { inset-inline-start: 415px; background: var(--teal); clip-path: polygon(52px 0, 414px 0, 414px 310px, 0 310px, 0 53px); }
  html[dir="rtl"] .s3 .c1 { clip-path: polygon(0 53px, 53px 0, 398px 0, 398px 310px, 0 310px); }
  html[dir="rtl"] .s3 .c2 { clip-path: polygon(0 0, 362px 0, 414px 53px, 414px 310px, 0 310px); }
  .s3 .card h2 { position: absolute; top: 47px; inset-inline-start: 38px; font-size: 20px; line-height: 28px; font-weight: 700; }
  .s3 .card p { position: absolute; top: 96px; inset-inline-start: 38px; font-size: 18px; line-height: 25px; white-space: nowrap; }
  .s3 .card .ln { position: absolute; top: 217px; inset-inline-start: 35px; width: 159px; height: 1px; background: var(--teal); }
  .s3 .c2 .ln { inset-inline-start: 36px; width: 94px; background: var(--dark); }
  .s3 .card .up { position: absolute; top: 240px; inset-inline-start: 157px; width: 33px; height: 33px; color: var(--teal); }
  .s3 .c2 .up { inset-inline-start: 92px; color: var(--dark); }
  .s3 .card .big { position: absolute; top: 183px; inset-inline-start: 216px; font-size: 86px; line-height: 110px; font-weight: 300; color: var(--teal); white-space: nowrap; letter-spacing: -1px; }
  .s3 .c2 .big { inset-inline-start: 150px; color: #fff; font-size: 94px; }
  .s3 .card .big small { font-size: 70px; }
  .s3 .it { inset-inline-start: 905px; width: 340px; color: #fff; }
  .s3 .it .n { position: absolute; top: -6px; inset-inline-start: 0; font-size: 30px; line-height: 40px; font-weight: 300; color: var(--teal); }
  .s3 .it h3 { position: absolute; top: 0; inset-inline-start: 62px; font-size: 20px; line-height: 28px; font-weight: 700; white-space: nowrap; }
  .s3 .it p { position: absolute; top: 46px; inset-inline-start: 62px; font-size: 18px; line-height: 25px; white-space: nowrap; }
  .s3 .i1 { top: 226px; } .s3 .i2 { top: 376px; } .s3 .i3 { top: 529px; }

  /* 4 الأهداف الاستراتيجية */
  .s4 .intro { top: 218px; width: 410px; }
  .s4 .box { width: 303px; height: 0; color: #fff; }
  .s4 .box > * { position: absolute; inset-inline-start: 25px; }
  .s4 .box .v { font-size: 40px; line-height: 50px; font-weight: 700; letter-spacing: 2px; white-space: nowrap; }
  .s4 .box h3 { font-size: 22px; line-height: 30px; font-weight: 700; white-space: nowrap; }
  .s4 .box p { font-size: 18px; line-height: 23px; white-space: nowrap; }
  .s4 .b1 { top: 360px; inset-inline-start: 184px; height: 305px; background: var(--dark); }
  .s4 .b2 { top: 280px; inset-inline-start: 562px; height: 385px; background: var(--teal); }
  .s4 .b3 { top: 209px; inset-inline-start: 941px; height: 456px; background: var(--orange); }
  .s4 .b1 .v { top: 30px; } .s4 .b1 h3 { top: 115px; inset-inline-start: 22px; } .s4 .b1 p { top: 164px; inset-inline-start: 22px; }
  .s4 .b2 .v { top: 26px; } .s4 .b2 h3 { top: 102px; } .s4 .b2 p { top: 150px; }
  .s4 .b3 .v { top: 28px; } .s4 .b3 h3 { top: 97px; } .s4 .b3 p { top: 145px; }
  .s4 .vl { width: 1px; }
  .s4 .vl1 { top: 280px; inset-inline-start: 486px; height: 80px; background: #2E3437; }
  .s4 .vl2 { top: 209px; inset-inline-start: 864px; height: 71px; background: #7F8D90; }
  .s4 .vl3 { top: 133px; inset-inline-start: 1244px; height: 76px; background: var(--orange); }
  .ltr { direction: ltr; unicode-bidi: isolate; }

  /* 5 لوحة الأداء */
  .s5 .side { top: 0; inset-inline-start: 809px; width: 471px; height: 720px; background: radial-gradient(circle at 0% 0%, #3F8E9F 0%, #3A8494 28%, #26606B 62%, #122F35 100%); }
  html[dir="rtl"] .s5 .side { background: radial-gradient(circle at 100% 0%, #3F8E9F 0%, #3A8494 28%, #26606B 62%, #122F35 100%); }
  .s5 .intro { white-space: nowrap; }
  .s5 .chh { top: 279px; font-size: 20px; line-height: 28px; font-weight: 700; color: var(--ink); }
  .s5 .chh1 { inset-inline-start: 45px; } .s5 .chh2 { inset-inline-start: 435px; color: var(--orange); }
  .s5 .chart { top: 330px; width: 332px; height: 265px; }
  .s5 .ch1 { inset-inline-start: 30px; } .s5 .ch2 { inset-inline-start: 422px; }
  .s5 .cap { top: 624px; font-size: 18px; line-height: 23px; color: var(--ink-2); white-space: nowrap; }
  .s5 .cap1 { inset-inline-start: 44px; } .s5 .cap2 { inset-inline-start: 435px; }
  .s5 .kpi { color: #fff; }
  .s5 .kpi .v { position: absolute; inset-inline-start: 10px; font-weight: 700; white-space: nowrap; }
  .s5 .kpi .v sup { font-size: .55em; vertical-align: 0; position: relative; top: -.65em; margin-inline-start: 2px; }
  .s5 .kpi .h { position: absolute; inset-inline-end: 17px; bottom: 21px; font-size: 18px; line-height: 24px; letter-spacing: 3.6px; white-space: nowrap; }
  html[lang="ar"] .s5 .kpi .h { letter-spacing: 0; font-size: 19px; }
  .s5 .k1 { top: 118px; inset-inline-start: 838px; width: 223px; height: 394px; background: #fff; color: var(--ink); }
  .s5 .k1 .v { top: 155px; inset-inline-start: 20px; font-size: 62px; line-height: 80px; }
  .s5 .k1 .h { color: var(--ink-2); }
  .s5 .k2 { top: 118px; inset-inline-start: 1078px; width: 179px; height: 179px; background: #408C9C; }
  .s5 .k2 .v { top: 46px; font-size: 38px; line-height: 50px; }
  .s5 .k3 { top: 310px; inset-inline-start: 1078px; width: 179px; height: 202px; background: var(--cyan); }
  .s5 .k3 .v { top: 60px; font-size: 35px; line-height: 50px; }
  .s5 .k3 .h { color: #fff; }
  .s5 .ktx { top: 566px; inset-inline-start: 848px; font-size: 18px; line-height: 23px; color: #fff; white-space: nowrap; }

  /* 6 الأداء التشغيلي */
  .s6 .band { top: 178px; inset-inline-start: 0; width: 1280px; height: 114px; background: var(--dark); }
  .s6 .bh { top: 201px; font-size: 20px; line-height: 25px; font-weight: 700; color: #fff; }
  .s6 .sep { top: 203px; width: 1px; height: 61px; background: #8D6B50; }
  .s6 .card { top: 310px; width: 268px; height: 330px; }
  .s6 .card .pv { position: absolute; top: 0; height: 60px; font-size: 34px; line-height: 52px; white-space: nowrap; }
  .s6 .card .pv sup { font-size: .55em; vertical-align: 0; position: relative; top: -.6em; }
  .s6 .card .pa { inset-inline-start: 0; width: 133px; padding-inline-start: 24px; font-weight: 300; color: #3A4246; background: linear-gradient(to bottom, #F7F7F7 0%, #DCDCDC 100%); }
  .s6 .card .pb { inset-inline-start: 133px; width: 135px; padding-inline-start: 24px; font-weight: 700; color: var(--ink); background: linear-gradient(to bottom, #FFFFFF 0%, #A3D8E0 100%); }
  .s6 .card .bd { position: absolute; top: 60px; inset-inline-start: 0; width: 268px; height: 270px; }
  .s6 .card .bd::before { content: ''; position: absolute; inset: 0; border: 3px solid #A3D8E0; border-top-width: 3px;
    -webkit-mask-image: linear-gradient(to bottom, #000 30%, transparent 100%); mask-image: linear-gradient(to bottom, #000 30%, transparent 100%); }
  .s6 .card h3 { position: absolute; top: 32px; inset-inline-start: 24px; width: 230px; font-size: 20px; line-height: 25px; font-weight: 700; color: #000; }
  .s6 .card .dv { position: absolute; top: 106px; inset-inline-start: 24px; width: 221px; height: 1px; background: #D0D0D0; }
  .s6 .card .bl { position: absolute; inset-inline-start: 26px; font-size: 16px; line-height: 19px; }
  .s6 .card .bl1 { top: 136px; } .s6 .card .bl2 { top: 218px; }
  .s6 .bl .ic { width: 16px; height: 16px; }

  /* 7 الجودة والامتثال */
  .s7 .intro { white-space: nowrap; }
  .s7 .col { top: 247px; width: 292px; height: 420px; }
  .s7 .bar { position: absolute; top: 0; inset-inline-start: 0; width: 292px; height: 45px; background: var(--gray); }
  .s7 .bar i { position: absolute; top: 0; inset-inline-start: 0; height: 45px; display: block; }
  .s7 .bar span { position: absolute; top: 0; inset-inline-start: 10px; font-size: 24px; line-height: 45px; font-weight: 300; color: #fff; }
  .s7 .bar sup { font-size: .55em; vertical-align: 0; position: relative; top: -.6em; }
  .s7 .col h3 { position: absolute; top: 66px; inset-inline-start: 10px; font-size: 21px; line-height: 28px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s7 .col .p { position: absolute; top: 111px; inset-inline-start: 12px; font-size: 16px; line-height: 19px; color: var(--ink-2); white-space: nowrap; }
  .s7 .col .dv { position: absolute; top: 173px; inset-inline-start: 0; width: 294px; height: 1px; background: #E2E2E2; }
  .s7 .col .bl { position: absolute; inset-inline-start: 10px; font-size: 16px; line-height: 19px; gap: 15px; }
  .s7 .bl1 { top: 208px; } .s7 .bl2 { top: 288px; } .s7 .bl3 { top: 359px; }

  /* 8 تقييم المخاطر */
  .s8 .hl { top: 168px; inset-inline-start: 640px; width: 340px; height: 452px; background: linear-gradient(to bottom, #AED5DC 0%, #D8EAEE 45%, #FFFFFF 100%); }
  .s8 .th { top: 185px; height: 54px; background: var(--dark); border: 2px solid #8CCAD4; color: #fff; font-size: 20px; line-height: 50px; font-weight: 700; padding-inline-start: 10px; white-space: nowrap; }
  .s8 .th1 { inset-inline-start: 35px; width: 251px; } .s8 .th2 { inset-inline-start: 313px; width: 314px; }
  .s8 .th3 { inset-inline-start: 654px; width: 315px; background: var(--mint); border: 3px solid #fff; line-height: 48px; }
  .s8 .th4 { inset-inline-start: 996px; width: 251px; }
  .s8 .rw { inset-inline-start: 0; width: 1280px; height: 80px; }
  .s8 .rw > * { position: absolute; }
  .s8 .rn { top: 0; inset-inline-start: 35px; width: 30px; height: 34px; background: var(--teal); color: #fff; font-size: 20px; line-height: 34px; font-weight: 700; text-align: center; }
  .s8 .rt { top: -3px; inset-inline-start: 85px; font-size: 18px; line-height: 23px; color: var(--ink-2); white-space: nowrap; }
  .s8 .ul { top: -4px; font-size: 18px; line-height: 31px; color: var(--ink-2); white-space: nowrap; }
  .s8 .ul li { position: relative; padding-inline-start: 34px; }
  .s8 .ul li::before { content: ''; position: absolute; top: 13px; inset-inline-start: 6px; width: 5px; height: 5px; border-radius: 50%; background: var(--ink-2); }
  .s8 .ul1 { inset-inline-start: 313px; } .s8 .ul2 { inset-inline-start: 655px; }
  .s8 .imp { top: 10px; inset-inline-start: 996px; display: flex; gap: 9px; }
  .s8 .imp i { display: block; width: 77px; height: 22px; background: #F2F2F2; }
  .s8 .imp .y { background: #FFC000; } .s8 .imp .r { background: #C00000; } .s8 .imp .g { background: #00B050; }
  .s8 .w1 { top: 272px; } .s8 .w2 { top: 372px; } .s8 .w3 { top: 473px; } .s8 .w4 { top: 565px; }

  /* 9 فرص التحسين */
  .s9 .intro { white-space: nowrap; }
  .s9 .band { top: 247px; inset-inline-start: 0; width: 1280px; height: 160px; background: linear-gradient(to right, #0F2C30 0%, #2C6672 50%, #3F8E9F 100%); }
  html[dir="rtl"] .s9 .band { background: linear-gradient(to left, #0F2C30 0%, #2C6672 50%, #3F8E9F 100%); }
  .s9 .op { top: 247px; height: 160px; color: #fff; }
  .s9 .op h3 { position: absolute; top: 20px; inset-inline-start: 45px; font-size: 22px; line-height: 32px; font-weight: 400; white-space: nowrap; }
  .s9 .op .ar { position: absolute; top: 76px; inset-inline-start: 0; width: 28px; height: 58px; color: #7FD0C9; }
  .s9 .op .v { position: absolute; top: 63px; inset-inline-start: 45px; font-size: 50px; line-height: 70px; font-weight: 700; white-space: nowrap; }
  .s9 .op .v span { font-size: 33px; font-weight: 300; margin-inline-start: 16px; }
  .s9 .o1 { inset-inline-start: 40px; } .s9 .o2 { inset-inline-start: 387px; } .s9 .o3 { inset-inline-start: 748px; }
  .s9 .o2 .v { inset-inline-start: 46px; } .s9 .o3 .v { inset-inline-start: 51px; } .s9 .o3 h3 { inset-inline-start: 52px; } .s9 .o2 h3 { inset-inline-start: 52px; }
  .s9 .cl { top: 428px; height: 260px; }
  .s9 .cl .ln { position: absolute; top: 0; inset-inline-start: 0; height: 1px; background: #C6C6C6; }
  .s9 .cl .p { position: absolute; top: 20px; inset-inline-start: 8px; font-size: 20px; line-height: 25px; color: var(--ink-2); white-space: nowrap; }
  .s9 .cl .bl { position: absolute; inset-inline-start: 7px; font-size: 15px; line-height: 20px; gap: 14px; white-space: nowrap; }
  .s9 .cl .bl .ic { width: 16px; height: 16px; margin-top: 1px; }
  .s9 .cl .bl1 { top: 113px; } .s9 .cl .bl2 { top: 186px; }
  .s9 .c1 { inset-inline-start: 80px; } .s9 .c1 .ln { width: 256px; }
  .s9 .c2 { inset-inline-start: 436px; } .s9 .c2 .ln { width: 256px; } .s9 .c2 .p { inset-inline-start: -4px; } .s9 .c2 .bl { inset-inline-start: 0; }
  .s9 .c3 { inset-inline-start: 799px; } .s9 .c3 .ln { width: 302px; } .s9 .c3 .p { inset-inline-start: 1px; } .s9 .c3 .bl { inset-inline-start: 0; }

  /* 10 القرارات الإدارية */
  .s10 .dc { top: 186px; width: 251px; height: 461px; background: var(--dark); color: #fff; }
  .s10 .dc.alt { background: linear-gradient(to bottom, #2E6873 0%, #367A86 50%, #3F8E9F 100%); }
  .s10 .dc::after { content: ''; position: absolute; top: 189px; inset-inline-start: 0; width: 100%; height: 38px; background: #fff; }
  .s10 .dc h3 { position: absolute; top: 63px; inset-inline-start: 40px; font-size: 20px; line-height: 25px; font-weight: 700; color: var(--teal); letter-spacing: .3px; }
  .s10 .dc.alt h3 { color: #fff; inset-inline-start: 30px; }
  .s10 .hex { position: absolute; top: 166px; inset-inline-start: 89px; width: 74px; height: 88px; z-index: 1; }
  .s10 .hex > svg { position: absolute; top: 0; inset-inline-start: 0; width: 74px; height: 88px; }
  .s10 .hex polygon { fill: var(--dark); stroke: #fff; stroke-width: 2.6; }
  .s10 .dc.alt .hex polygon { fill: var(--teal); }
  .s10 .hex .ck { position: absolute; top: 28px; inset-inline-start: 23px; width: 28px; height: 28px; color: #fff; }
  .s10 .dc .bl { position: absolute; inset-inline-start: 22px; font-size: 18px; line-height: 25px; color: #fff; gap: 22px; white-space: nowrap; }
  .s10 .dc .bl .ic { width: 16px; height: 20px; margin-top: 3px; color: var(--teal); }
  .s10 .dc.alt .bl .ic { color: var(--dark); }
  .s10 .dc .bl1 { top: 291px; } .s10 .dc .bl2 { top: 371px; }
  .s10 .d1 { inset-inline-start: 0; } .s10 .d2 { inset-inline-start: 257px; } .s10 .d3 { inset-inline-start: 514px; } .s10 .d4 { inset-inline-start: 772px; } .s10 .d5 { inset-inline-start: 1029px; }
  .s10 .d2 .bl, .s10 .d4 .bl { inset-inline-start: 18px; } .s10 .d3 .bl, .s10 .d5 .bl { inset-inline-start: 18px; }

  /* 11 خطة العمل */
  .s11 .intro { white-space: nowrap; }
  .s11 .gc { width: 229px; height: 71px; }
  .s11 .gc.hd { height: 72px; background: var(--ice); color: var(--ink); font-size: 19px; line-height: 72px; font-weight: 700; text-align: center; }
  .s11 .gc.rh { width: 204px; background: var(--dark); color: #fff; font-size: 19px; line-height: 71px; font-weight: 700; text-align: center; }
  .s11 .gc.rh.hd { line-height: 72px; }
  .s11 .gc.bd { background: linear-gradient(to bottom, #FFFFFF 0%, #F2F2F2 100%); }
  .s11 .gc ul { position: absolute; top: 10px; inset-inline-start: 12px; font-size: 15px; line-height: 27px; color: var(--ink-2); white-space: nowrap; }
  .s11 .gc li { position: relative; padding-inline-start: 17px; }
  .s11 .gc li::before { content: ''; position: absolute; top: 12px; inset-inline-start: 0; width: 4px; height: 4px; border-radius: 50%; background: var(--ink-2); }

  /* 12 الملخص الختامي */
  .s12 .intro { white-space: nowrap; }
  .s12 .sc { width: 272px; }
  .s12 .sc .tp { position: absolute; top: 0; inset-inline-start: 0; width: 272px; height: 174px; background: linear-gradient(to bottom, #F0F0F0 0%, #FBFBFB 100%); }
  .s12 .sc h3 { position: absolute; top: 49px; inset-inline-start: 27px; font-size: 20px; line-height: 25px; font-weight: 700; color: #000; }
  .s12 .sc .mk { position: absolute; top: 127px; inset-inline-start: 27px; width: 55px; height: 5px; border-radius: 3px; }
  .s12 .sc .bt { position: absolute; top: 174px; inset-inline-start: 0; width: 272px; height: 156px; color: #fff; }
  .s12 .sc .bt .ic { position: absolute; top: 16px; inset-inline-start: 225px; width: 34px; height: 34px; }
  .s12 .sc .bt p { position: absolute; top: 42px; inset-inline-start: 27px; width: 210px; font-size: 18px; line-height: 22.5px; }
  .s12 .q1 { top: 331px; inset-inline-start: 35px; } .s12 .q1 .bt, .s12 .q1 .mk { background: var(--dark); }
  .s12 .q2 { top: 275px; inset-inline-start: 338px; } .s12 .q2 .bt, .s12 .q2 .mk { background: var(--teal); }
  .s12 .q3 { top: 218px; inset-inline-start: 641px; } .s12 .q3 .bt { background: var(--orange); } .s12 .q3 .mk { background: #C06530; }
  .s12 .q4 { top: 99px; inset-inline-start: 943px; } .s12 .q4 .bt, .s12 .q4 .mk { background: var(--mint); }
  .s12 .q4 .ft { position: absolute; top: 330px; inset-inline-start: 0; width: 272px; height: 70px; background: linear-gradient(to bottom, #F6F6F6 0%, #FFFFFF 100%); }

  /* 13 الشكر */
  .s13 { background: var(--dark); color: #fff; }
  .s13 .tris { top: 0; inset-inline-end: 0; width: 540px; height: 720px; }
  html[dir="rtl"] .s13 .tris, html[dir="rtl"] .s13 .deco { transform: scaleX(-1); }
  .s13 .deco { top: 590px; inset-inline-start: 0; width: 180px; height: 130px; }
  .s13 .lg { top: 48px; inset-inline-start: 1060px; width: 180px; display: flex; flex-direction: column; align-items: center; gap: 22px; }
  .s13 .lg svg { width: 60px; height: 66px; }
  .s13 .lg p { font-size: 15px; line-height: 19px; letter-spacing: 2.6px; text-align: center; white-space: nowrap; }
  html[lang="ar"] .s13 .lg p { letter-spacing: 0; font-size: 17px; line-height: 23px; }
  .s13 .bn { top: 70px; inset-inline-start: 42px; font-size: 17px; line-height: 26px; letter-spacing: 3.9px; color: var(--tan); white-space: nowrap; }
  html[lang="ar"] .s13 .bn { letter-spacing: 0; font-size: 19px; }
  .s13 .ty { top: 108px; inset-inline-start: 35px; font-size: 59px; line-height: 76px; font-weight: 700; white-space: nowrap; letter-spacing: -0.5px; }
  .s13 .cw { top: 178px; inset-inline-start: 34px; font-size: 59px; line-height: 76px; font-weight: 300; color: var(--teal); white-space: nowrap; letter-spacing: -0.3px; }
  html[lang="ar"] .s13 .ty { font-weight: 800; letter-spacing: 0; } html[lang="ar"] .s13 .cw { font-weight: 400; letter-spacing: 0; }
  .s13 .tx { top: 289px; inset-inline-start: 37px; width: 640px; font-size: 22px; line-height: 29px; }
  .s13 .ct { top: 400px; }
  .s13 .ct .ci { position: absolute; top: 0; inset-inline-start: 0; width: 68px; height: 68px; border-radius: 50%; background: #3F889B; color: #fff; display: grid; place-items: center; }
  .s13 .ct .ci svg { width: 38px; height: 38px; }
  .s13 .ct h3 { position: absolute; top: 96px; inset-inline-start: 1px; font-size: 20px; line-height: 28px; font-weight: 700; white-space: nowrap; }
  .s13 .ct p { position: absolute; top: 131px; inset-inline-start: 1px; font-size: 18px; line-height: 25px; white-space: nowrap; }
  .s13 .t1 { inset-inline-start: 36px; } .s13 .t2 { inset-inline-start: 329px; } .s13 .t3 { inset-inline-start: 643px; }
  .s13 .t2 h3, .s13 .t2 p { top: 98px; } .s13 .t2 p { top: 133px; } .s13 .t3 .ci { top: 3px; } .s13 .t3 h3 { inset-inline-start: 3px; } .s13 .t3 p { top: 133px; inset-inline-start: 3px; }"""

# ---------- أيقونات ----------
ARR = '<svg class="ic mir" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M7 12h9.5M12.5 8l4 4-4 4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARR_W = '<svg class="ic mir" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="10.5"/><path d="M6.5 12h10.5M12.8 7.6l4.4 4.4-4.4 4.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
UPC = '<svg class="up" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="10.6"/><path d="M12 18V6.5M7.6 10.8L12 6.4l4.4 4.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHEV = '<svg class="ic mir" viewBox="0 0 16 20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 2l8 8-8 8" stroke-linejoin="miter"/></svg>'
CHECK = '<svg class="ck" viewBox="0 0 28 28" fill="none" stroke="currentColor" aria-hidden="true"><rect x="3" y="3" width="22" height="22" stroke-width="2.6"/><path d="M8.5 14.5l4 4 7.5-9" stroke-width="2.8" stroke-linecap="square"/></svg>'
UPA = '<svg class="ar" viewBox="0 0 28 58" fill="none" stroke="currentColor" stroke-width="3.4" aria-hidden="true"><path d="M14 57V4M3 15L14 3l11 12" stroke-linejoin="miter"/></svg>'
MAIL = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M3 10.5v10h18v-10"/><path d="M3 10.5l9 6.5 9-6.5"/><path d="M3 20.5l7.2-5.4M21 20.5l-7.2-5.4"/>'
        '<path d="M6.3 12.8V3.6h8.9l2.5 2.5v6.7"/><path d="M15.2 3.6v2.5h2.5"/><path d="M8.5 7.3h6.5M8.5 9.6h6.5M8.5 11.9h4.5"/></svg>')
GLOBE = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">'
         '<circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.5 12h19M4 7h16M4 17h16M12 2.5v19"/></svg>')
PHONE = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
         '<path d="M6.6 3.2l2.3-.6 1.9 4.4-1.6 1.4c.9 2 2.3 3.6 4.3 4.6l1.5-1.6 4.4 1.8-.5 2.4c-.2.9-1.1 1.6-2 1.5-6.4-.6-11.4-5.6-12-12-.1-.9.6-1.8 1.7-1.9z" transform="translate(0 2)"/>'
         '<path d="M13.4 4.6a6.5 6.5 0 0 1 5.9 5.9M13.6 1.6a9.5 9.5 0 0 1 8.7 8.7M13.2 7.6a3.5 3.5 0 0 1 2.9 2.9" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>')
# شعار عام محايد: إطار مربّع مدوّر منحني الأضلاع من قطعتين
LOGO = ('<svg viewBox="0 0 66 72" fill="currentColor" aria-hidden="true">'
        '<path fill-rule="evenodd" d="M14 3c12-2 30-1 44 4 6 2 8 6 8 13 0 12-1 24-3 36-1 7-5 11-12 12-11 2-28 3-40 0-7-2-10-6-10-12C0 44 0 31 2 18 3 9 7 4 14 3zM17 13c-4 1-6 3-6 7-1 10-1 21 0 31 0 4 2 6 6 7 9 2 21 1 30 0 4-1 6-3 7-7 1-10 2-20 1-30 0-4-2-6-6-7-10-3-22-3-32-1z"/>'
        '<path d="M5 10l9 6M52 56l9 6" stroke="var(--dark)" stroke-width="3"/></svg>')


def cluster(on_dark=False):
    """تجمّع المثلثات المتراكبة (أسفل جهة البداية): المثلثات الداكنة تصير بيضاء على الخلفية الداكنة."""
    solid = '#FFFFFF' if on_dark else 'var(--dark)'
    gap = 'var(--dark)' if on_dark else '#FFFFFF'
    sw = 6 if on_dark else 5
    return ('<polygon points="430,423 541,720 179,720" fill="#3F8E9F"/>'
            '<polygon points="0,331 163,331 0,531" fill="%s"/>' % solid
            + '<polygon points="225,495 305,720 45,720" fill="#DA9164" fill-opacity=".625"/>'
            '<polygon points="0,417 200,417 265,607 0,607" fill="#3F8E9F" fill-opacity=".615"/>'
            '<polygon points="203,417 427,417 272,610" fill="%s" stroke="%s" stroke-width="%d" stroke-linejoin="miter"/>' % (solid, gap, sw))


CORNER = ('<svg class="corner" viewBox="1130 0 150 110" aria-hidden="true">'
          '<polygon points="1148,0 1236,0 1176,74" fill="#3F8E9F"/>'
          '<polygon points="1241,96 1300,96 1300,24" fill="var(--dark)"/>'
          '<polygon points="1205,0 1271,0 1229,55" fill="#DA9164" fill-opacity=".625"/>'
          '<polygon points="1214,27 1290,27 1290,74 1176,74" fill="#3F8E9F" fill-opacity=".615"/>'
          '<polygon points="1176,74 1231,74 1214,27" fill="var(--dark)" stroke="#fff" stroke-width="2.4"/>'
          '</svg>')


def head(t):
    return '\n    <p class="co">§CO§</p>\n    <h1 class="ttl">§%s§</h1>' % t


# 1 الغلاف
S1 = ('\n    <svg class="tri" viewBox="0 0 1280 720" aria-hidden="true">'
      '<polygon points="513,0 648,0 689,112 425,112" fill="#337F7F"/>'
      '<polygon points="556,112 689,112 730,225 468,225" fill="#23535D"/>'
      '<polygon points="648,0 689,112 556,112" fill="#3A8D91"/></svg>'
      '\n    <img class="photo" src="/templates/freeform/sl-management-review/assets/cover-meeting.jpg" alt="§ALT1§">'
      '\n    <div class="logo">' + LOGO + '<p>§LOGO§</p></div>'
      '\n    <h1 class="cvt">§CVT§</h1>\n    <p class="cvs">§CVS§</p>\n    <div class="rule"></div>'
      '\n    <p class="cvp cvp1">§DT§</p>\n    <p class="cvp cvp2">§DT§</p>\n  ')

# 2 جدول الأعمال
def agenda_row(i):
    return ('\n    <div class="row r%d"><div class="num"><bdi dir="ltr">0%d</bdi></div><h2 class="tp">§TOPIC§</h2><p class="ds">§DT§</p></div>' % (i, i))


S2 = (head('T2') + '\n    ' + CORNER + '\n    <p class="intro">§INTRO§</p>'
      + '\n    <svg class="deco" viewBox="0 320 560 400" aria-hidden="true">' + cluster() + '</svg>'
      + ''.join(agenda_row(i) for i in range(1, 5))
      + '\n    <div class="hr h1"></div><div class="hr h2"></div><div class="hr h3"></div>\n  ')

# 3 نظرة تنفيذية
S3 = ('\n    <div class="side"></div>' + head('T3')
      + '\n    <h2 class="hs">§HS§</h2>\n    <p class="tx tx1">§TX31§</p>\n    <p class="tx tx2">§TX32§</p>'
      + '\n    <div class="card c1"><h2>§HH§</h2><p>§DT2§</p><div class="ln"></div>' + UPC + '<p class="big"><bdi dir="ltr">60<small>%</small></bdi></p></div>'
      + '\n    <div class="card c2"><h2>§HH§</h2><p>§DT2§</p><div class="ln"></div>' + UPC + '<p class="big"><bdi dir="ltr">$4.5b</bdi></p></div>'
      + ''.join('\n    <div class="it i%d"><p class="n"><bdi dir="ltr">0%d</bdi></p><h3>§HH§</h3><p>§DT2§</p></div>' % (i, i) for i in range(1, 4))
      + '\n  ')

# 4 الأهداف الاستراتيجية
S4 = (head('T4') + '\n    ' + CORNER + '\n    <p class="intro">§INTRO§</p>'
      + '\n    <div class="vl vl1"></div><div class="vl vl2"></div><div class="vl vl3"></div>'
      + '\n    <div class="box b1"><p class="v"><bdi dir="ltr">$3.5B</bdi></p><h3>§HH§</h3><p>§DT§</p></div>'
      + '\n    <div class="box b2"><p class="v"><bdi dir="ltr">500+</bdi></p><h3>§HH§</h3><p>§DT§</p></div>'
      + '\n    <div class="box b3"><p class="v"><bdi dir="ltr">300K+</bdi></p><h3>§HH§</h3><p>§DT§</p></div>\n  ')

# 5 لوحة الأداء
S5 = ('\n    <div class="side"></div>' + head('T5') + '\n    <p class="intro">§INTRO2§</p>'
      + '\n    <h3 class="chh chh1">§HH§</h3><h3 class="chh chh2">§HH§</h3>'
      + '\n    <svg class="chart ch1" id="chart-1" viewBox="0 0 332 265" role="img" aria-label="§CHL1§"></svg>'
      + '\n    <svg class="chart ch2" id="chart-2" viewBox="0 0 332 265" role="img" aria-label="§CHL2§"></svg>'
      + '\n    <p class="cap cap1">§DT2§</p><p class="cap cap2">§DT2§</p>'
      + '\n    <div class="kpi k1"><p class="v"><bdi dir="ltr">53<sup>%</sup></bdi></p><p class="h">§HUP§</p></div>'
      + '\n    <div class="kpi k2"><p class="v"><bdi dir="ltr">3,405</bdi></p><p class="h">§HUP§</p></div>'
      + '\n    <div class="kpi k3"><p class="v"><bdi dir="ltr">1,945</bdi></p><p class="h">§HUP§</p></div>'
      + '\n    <p class="ktx">§DT2§</p>\n  ')

# 6 الأداء التشغيلي
OPS = [(43, 45, '13', '25'), (352, 356, '45', '52'), (660, 668, '65', '75'), (969, 979, '10', '18')]
S6 = (head('T6') + '\n    ' + CORNER + '\n    <div class="band"></div>'
      + ''.join('\n    <h3 class="bh" style="inset-inline-start:%dpx">§HPU§</h3>' % hx for _, hx, _, _ in OPS)
      + ''.join('\n    <div class="sep" style="inset-inline-start:%dpx"></div>' % x for x in (311, 616, 924))
      + ''.join(('\n    <div class="card" style="inset-inline-start:%dpx"><p class="pv pa"><bdi dir="ltr">%s<sup>%%</sup></bdi></p>'
                 '<p class="pv pb"><bdi dir="ltr">%s<sup>%%</sup></bdi></p><div class="bd"><h3>§HST§</h3><div class="dv"></div>'
                 '<p class="bl bl1">' + ARR + '<span>§B1§</span></p><p class="bl bl2">' + ARR + '<span>§B2§</span></p></div></div>') % (cx, a, b)
                for cx, _, a, b in OPS)
      + '\n  ')

# 7 الجودة والامتثال
QC = [(35, 83, 'var(--teal)'), (341, 72, 'var(--orange)'), (647, 63, '#78C7C4'), (953, 94, '#333333')]
S7 = (head('T7') + '\n    ' + CORNER + '\n    <p class="intro">§INTRO§</p>'
      + ''.join(('\n    <div class="col" style="inset-inline-start:%dpx"><div class="bar" role="img" aria-label="%d%%"><i style="width:%d%%;background:%s"></i>'
                 '<span><bdi dir="ltr">%d<sup>%%</sup></bdi></span></div><h3>§HH§</h3><p class="p">§DT3§</p><div class="dv"></div>'
                 '<p class="bl bl1">' + ARR + '<span>§B1§</span></p><p class="bl bl2">' + ARR + '<span>§B2§</span></p>'
                 '<p class="bl bl3">' + ARR + '<span>§B1§</span></p></div>') % (x, v, v, c, v) for x, v, c in QC)
      + '\n  ')

# 8 تقييم المخاطر
IMP = [('y', 'y', ''), ('r', 'r', 'r'), ('g', '', ''), ('y', 'y', '')]
IMP_LBL = ['IMPM', 'IMPH', 'IMPL', 'IMPM']
S8 = (head('T8') + '\n    ' + CORNER + '\n    <div class="hl"></div>'
      + '\n    <p class="th th1">§RISK§</p><p class="th th2">§DESC§</p><p class="th th3">§MITI§</p><p class="th th4">§IMPA§</p>'
      + ''.join(('\n    <div class="rw w%d"><p class="rn"><bdi dir="ltr">%d</bdi></p><p class="rt">§RT§</p>'
                 '<ul class="ul ul1"><li>§DT4A§</li><li>§DT4B§</li></ul><ul class="ul ul2"><li>§DT4A§</li><li>§DT4B§</li></ul>'
                 '<div class="imp" role="img" aria-label="§%s§">%s</div></div>') % (i + 1, i + 1, IMP_LBL[i], ''.join('<i class="%s"></i>' % c for c in IMP[i]))
                for i in range(4))
      + '\n  ')

# 9 فرص التحسين
S9 = (head('T9') + '\n    ' + CORNER + '\n    <p class="intro">§INTRO§</p>\n    <div class="band"></div>'
      + '\n    <div class="op o1"><h3>§HH§</h3>' + UPA + '<p class="v"><bdi dir="ltr">$12.5B</bdi></p></div>'
      + '\n    <div class="op o2"><h3>§HH§</h3>' + UPA + '<p class="v">§V92§</p></div>'
      + '\n    <div class="op o3"><h3>§HH§</h3>' + UPA + '<p class="v"><bdi dir="ltr">$1M-$50M</bdi></p></div>'
      + ''.join(('\n    <div class="cl c%d"><div class="ln"></div><p class="p">§DT5§</p>'
                 '<p class="bl bl1">' + ARR + '<span>§DT6§</span></p><p class="bl bl2">' + ARR + '<span>§DT6§</span></p></div>') % i for i in range(1, 4))
      + '\n  ')

# 10 القرارات الإدارية
HEX = '<svg viewBox="0 0 74 88" aria-hidden="true"><polygon points="37,2 72,22.5 72,65.5 37,86 2,65.5 2,22.5"/></svg>'
S10 = (head('T10') + '\n    ' + CORNER
       + ''.join(('\n    <div class="dc d%d%s"><h3>§HST§</h3><div class="hex">' + HEX + CHECK + '</div>'
                  '<p class="bl bl1">' + CHEV + '<span>§B1§</span></p><p class="bl bl2">' + CHEV + '<span>§B2§</span></p></div>') % (i, ' alt' if i % 2 == 0 else '')
                 for i in range(1, 6))
       + '\n  ')

# 11 خطة العمل
COLS = [260, 512, 764, 1016]
ROWS = [331, 415, 499, 583]
S11 = (head('T11') + '\n    ' + CORNER + '\n    <p class="intro">§INTRO§</p>'
       + '\n    <p class="gc rh hd" style="top:246px;inset-inline-start:35px">§HH§</p>'
       + ''.join('<p class="gc hd" style="top:246px;inset-inline-start:%dpx">§HH§</p>' % x for x in COLS)
       + ''.join('\n    <p class="gc rh" style="top:%dpx;inset-inline-start:35px">§HH§</p>' % y
                 + ''.join('<div class="gc bd" style="top:%dpx;inset-inline-start:%dpx"><ul><li>§DT7A§</li><li>§DT7B§</li></ul></div>' % (y, x) for x in COLS)
                 for y in ROWS)
       + '\n  ')

# 12 الملخص الختامي
S12 = (head('T12') + '\n    ' + CORNER + '\n    <p class="intro">§INTRO2§</p>'
       + ''.join(('\n    <div class="sc q%d"><div class="tp"></div>%s<h3>§HPL§</h3><div class="mk"></div>'
                  '<div class="bt">' + ARR_W + '<p>§DT8§</p></div></div>') % (i, '<div class="ft"></div>' if i == 4 else '') for i in range(1, 5))
       + '\n  ')

# 13 الشكر
S13 = ('\n    <svg class="tris" viewBox="740 0 540 720" aria-hidden="true">'
       '<polygon points="943,0 1377,0 1160,360" fill="#183D45"/>'
       '<polygon points="830,0 1095,0 968,228" fill="#569091"/>'
       '<polygon points="943,0 1095,0 1022,131 1003,98" fill="#5A9697"/>'
       '<polygon points="758,131 1022,131 892,360" fill="#23535D"/>'
       '<polygon points="909,131 1022,131 968,228" fill="#3E7981"/>'
       '<polygon points="1112,287 1362,720 862,720" fill="#558F90"/></svg>'
       '\n    <svg class="deco" viewBox="0 590 180 130" aria-hidden="true"><g transform="translate(-1 502) scale(0.3)">' + cluster(True) + '</g></svg>'
       '\n    <div class="lg">' + LOGO + '<p>§LOGO§</p></div>'
       '\n    <p class="bn">§BN§</p>\n    <h1 class="ty">§TY§</h1>\n    <p class="cw">§CW§</p>\n    <p class="tx">§TX13§</p>'
       '\n    <div class="ct t1"><div class="ci">' + MAIL + '</div><h3>§EM§</h3><p>§DT9§</p></div>'
       '\n    <div class="ct t2"><div class="ci">' + GLOBE + '</div><h3>§WB§</h3><p>§DT9§</p></div>'
       '\n    <div class="ct t3"><div class="ci">' + PHONE + '</div><h3>§CN§</h3><p>§DT9§</p></div>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]

JSON_BLOCKS = {'chart-data': {
    'ar': {'max': 600, 'step': 150, 'charts': [
        {'id': 'chart-1', 'items': [{'label': 'العنصر 1', 'value': 430, 'color': '#122B30'}, {'label': 'العنصر 2', 'value': 250, 'color': '#E5E5E5'}]},
        {'id': 'chart-2', 'items': [{'label': 'العنصر 1', 'value': 350, 'color': '#E5E5E5'}, {'label': 'العنصر 2', 'value': 450, 'color': '#DA9164'}]}]},
    'en': {'max': 600, 'step': 150, 'charts': [
        {'id': 'chart-1', 'items': [{'label': 'Item 1', 'value': 430, 'color': '#122B30'}, {'label': 'Item 2', 'value': 250, 'color': '#E5E5E5'}]},
        {'id': 'chart-2', 'items': [{'label': 'Item 1', 'value': 350, 'color': '#E5E5E5'}, {'label': 'Item 2', 'value': 450, 'color': '#DA9164'}]}]},
}}

EXTRA_SCRIPT = """  // رسم الأعمدة في شريحة لوحة الأداء من كتلة chart-data (الفئة الأولى في جهة البداية)
  (function drawCharts() {
    var el = document.getElementById('chart-data'); if (!el) return;
    var d = JSON.parse(el.textContent), NS = 'http://www.w3.org/2000/svg';
    var W = 332, top = 13, bot = 228, gx0 = 54, gx1 = 328, ax = 40, catY = 255, bw = 68;
    function mk(tag, at) { var n = document.createElementNS(NS, tag); for (var k in at) n.setAttribute(k, at[k]); return n; }
    function X(x) { return RTL ? W - x : x; }
    d.charts.forEach(function (c) {
      var svg = document.getElementById(c.id); if (!svg) return;
      var g = mk('g', { direction: 'ltr' }); svg.appendChild(g);
      var n = c.items.length, span = gx1 - gx0, slot = span / n;
      for (var v = 0; v <= d.max; v += d.step) {
        var y = bot - (bot - top) * v / d.max;
        g.appendChild(mk('line', { x1: X(gx0), x2: X(gx1), y1: y, y2: y, stroke: '#D9D9D9', 'stroke-width': 1 }));
        var t = mk('text', { x: X(ax), y: y + 5, 'text-anchor': RTL ? 'start' : 'end', 'font-size': 14, fill: '#595959' }); t.textContent = v; g.appendChild(t);
      }
      c.items.forEach(function (it, i) {
        var cx = gx0 + slot * (i + .5), h = (bot - top) * it.value / d.max;
        g.appendChild(mk('rect', { x: X(cx) - bw / 2, y: bot - h, width: bw, height: h, fill: it.color }));
        var t = mk('text', { x: X(cx), y: catY + 1, 'text-anchor': 'middle', 'font-size': 15, fill: '#595959' }); t.textContent = it.label; g.appendChild(t);
      });
    });
  })();
"""

DT = {'ar': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.', 'en': 'Insert desired text here.<br>This is a sample text.'}
STR = {
    'ar': {
        'ALT1': 'فريق عمل في اجتماع مراجعة إدارية أمام شاشة عرض', 'LOGO': 'شعار شركتك<br>هنا',
        'CVT': 'المراجعة<br>الإدارية', 'CVS': 'قالب عرض تقديمي', 'DT': DT['ar'],
        'CO': 'اسم شركتك هنا', 'INTRO': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'INTRO2': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'T2': '<span>شريحة</span> <b>جدول الأعمال</b>', 'TOPIC': 'عنوان<br>الموضوع',
        'T3': '<span>شريحة</span> <b>النظرة التنفيذية العامة</b>', 'HS': 'أدخل عبارة العنوان هنا حول موضوعك.',
        'TX31': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.', 'TX32': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'HH': 'العنوان هنا', 'DT2': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'T4': '<span>شريحة</span> <b>نظرة على الأهداف الاستراتيجية</b>',
        'T5': '<span>شريحة</span> <b>لوحة الأداء</b>', 'HUP': 'العنوان', 'CHL1': 'رسم أعمدة: العنصر 1 والعنصر 2', 'CHL2': 'رسم أعمدة: العنصر 1 والعنصر 2',
        'T6': '<span>شريحة</span> <b>الأداء التشغيلي</b>', 'HPU': 'عنوان<br>نائب', 'HST': 'أدخل عبارة<br>العنوان هنا.',
        'B1': 'أدخل النص المطلوب<br>هنا.', 'B2': 'هذا نص توضيحي.',
        'T7': '<span>شريحة</span> <b>مراجعة الجودة والامتثال</b>', 'DT3': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'T8': '<span>شريحة</span> <b>تقييم المخاطر</b>', 'RISK': 'الخطر', 'DESC': 'الوصف', 'MITI': 'خطة التخفيف', 'IMPA': 'التأثير',
        'RT': 'أدخل النص المطلوب<br>هنا.', 'DT4A': 'أدخل النص المطلوب هنا.', 'DT4B': 'هذا نص توضيحي.',
        'IMPL': 'التأثير: منخفض', 'IMPM': 'التأثير: متوسط', 'IMPH': 'التأثير: مرتفع',
        'T9': '<span>شريحة</span> <b>فرص التحسين</b>', 'V92': '<bdi dir="ltr">45%</bdi><span>زيادة</span>',
        'DT5': 'أدخل النص المطلوب<br>هنا. هذا نص توضيحي.', 'DT6': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'T10': '<span>شريحة</span> <b>القرارات الإدارية</b>',
        'T11': '<span>شريحة</span> <b>خطة العمل</b>', 'DT7A': 'أدخل نصك هنا.', 'DT7B': 'هذا نص توضيحي.',
        'T12': '<span>شريحة</span> <b>الملخص الختامي</b>', 'HPL': 'عنوان<br>نائب', 'DT8': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'BN': 'اسم نشاطك التجاري هنا', 'TY': 'شكرًا لكم', 'CW': 'تواصل معنا',
        'TX13': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك. هذا نص توضيحي.',
        'EM': 'البريد الإلكتروني', 'WB': 'الموقع الإلكتروني', 'CN': 'الاتصال', 'DT9': 'أدخل النص المطلوب هنا.',
    },
    'en': {
        'ALT1': 'Team in a management review meeting in front of a presentation screen', 'LOGO': 'YOUR COMPANY<br>LOGO HERE',
        'CVT': 'MANAGEMENT<br>REVIEW', 'CVS': 'PRESENTATION TEMPLATE', 'DT': DT['en'],
        'CO': 'YOUR COMPANY NAME HERE', 'INTRO': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'INTRO2': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'T2': '<b>AGENDA</b> SLIDE', 'TOPIC': 'Topic<br>Placeholder',
        'T3': '<b>EXECUTIVE OVERVIEW</b> SLIDE', 'HS': 'Insert your heading statement&nbsp; here about your topic.',
        'TX31': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.', 'TX32': 'Insert your desired text here. This is a sample text.',
        'HH': 'Heading Here', 'DT2': 'Insert your desired text here.<br>This is a sample text.',
        'T4': '<b>STRATEGIC GOALS OVERVIEW</b> SLIDE',
        'T5': '<b>PERFORMANCE DASHBOARD</b> SLIDE', 'HUP': 'HEADING', 'CHL1': 'Bar chart: Item 1 and Item 2', 'CHL2': 'Bar chart: Item 1 and Item 2',
        'T6': '<b>OPERATIONAL PERFORMANCE</b> SLIDE', 'HPU': 'HEADING<br>PLACEHOLDER', 'HST': 'Insert heading<br>statement&nbsp; here.',
        'B1': 'Insert your desired<br>text here.', 'B2': 'This is a sample text.',
        'T7': '<b>QUALITY AND COMPLIANCE REVIEW</b> SLIDE', 'DT3': 'Insert your desired text&nbsp; here.<br>This is a sample text.',
        'T8': '<b>RISK ASSESSMENT</b> SLIDE', 'RISK': 'Risk', 'DESC': 'Description', 'MITI': 'Mitigation Plan', 'IMPA': 'Impact',
        'RT': 'Insert your desired<br>text here.', 'DT4A': 'Insert your desired text here.', 'DT4B': 'This is a sample text.',
        'IMPL': 'Impact: low', 'IMPM': 'Impact: medium', 'IMPH': 'Impact: high',
        'T9': '<b>IMPROVEMENT OPPORTUNITIES</b> SLIDE', 'V92': '45%<span>increase</span>',
        'DT5': 'Insert your desired&nbsp; text<br>here. This is a sample text.', 'DT6': 'Insert your desired text&nbsp; here.<br>This is a sample text.',
        'T10': '<b>MANAGEMENT DECISIONS</b> SLIDE',
        'T11': '<b>ACTION PLAN</b> SLIDE', 'DT7A': 'Insert your text&nbsp; here.', 'DT7B': 'This is a sample text.',
        'T12': '<b>CLOSING SUMMARY</b> SLIDE', 'HPL': 'Heading<br>Placeholder', 'DT8': 'Insert your desired text here. This is a sample text.',
        'BN': 'YOUR BUSINESS NAME HERE', 'TY': 'Thank You', 'CW': 'Connect With Us',
        'TX13': 'Insert your desired text here. This is a sample text. A brief statement about your topic. This is a sample text.',
        'EM': 'EMAIL', 'WB': 'WEBSITE', 'CN': 'CONTACT', 'DT9': 'Insert your desired text here.',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🧭',
    'name': 'المراجعة الإدارية', 'nameEn': 'Management Review',
    'description': 'ثلاث عشرة شريحة لمراجعة إدارية: جدول أعمال، مؤشرات وأهداف، لوحة أداء، مخاطر، قرارات، خطة عمل وملخص',
    'descriptionEn': 'Thirteen slides for a management review: agenda, KPIs and goals, dashboard, risks, decisions, action plan, summary',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'النظرة التنفيذية العامة', 'titleEn': 'Executive Overview', 'needsData': True},
        {'title': 'نظرة على الأهداف الاستراتيجية', 'titleEn': 'Strategic Goals Overview', 'needsData': True},
        {'title': 'لوحة الأداء', 'titleEn': 'Performance Dashboard', 'needsData': True},
        {'title': 'الأداء التشغيلي', 'titleEn': 'Operational Performance', 'needsData': True},
        {'title': 'مراجعة الجودة والامتثال', 'titleEn': 'Quality and Compliance Review', 'needsData': True},
        {'title': 'تقييم المخاطر', 'titleEn': 'Risk Assessment', 'needsData': True},
        {'title': 'فرص التحسين', 'titleEn': 'Improvement Opportunities', 'needsData': True},
        {'title': 'القرارات الإدارية', 'titleEn': 'Management Decisions'},
        {'title': 'خطة العمل', 'titleEn': 'Action Plan'},
        {'title': 'الملخص الختامي', 'titleEn': 'Closing Summary'},
        {'title': 'شكرًا وتواصل معنا', 'titleEn': 'Thank You / Connect With Us'},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والزخارف وغيّر النصوص والأرقام فقط؛ '
              'أعمدة لوحة الأداء تُرسم من كتلة chart-data، وأشرطة الجودة عرضها بنسبة القيمة (width بالنسبة المئوية)، '
              'وأشرطة التأثير في تقييم المخاطر ثلاثة مقاطع ملوّنة (y متوسط، r مرتفع، g منخفض) مع وصف aria-label.'),
}
