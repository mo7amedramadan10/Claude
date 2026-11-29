# -*- coding: utf-8 -*-
# نموذج «المراجعة الإدارية الربعية»: أربع عشرة شريحة بهوية كحلية وأشكال ربع دائرية (برتقالي، أزرق، أخضر).
KEY = 'sl-quarterly-management-review'
TITLE = {'ar': 'المراجعة الإدارية الربعية', 'en': 'Quarterly Management Review'}
COMMENT = 'نموذج «المراجعة الإدارية الربعية»: غلاف وختام بأشكال ربع دائرية، وشرائح محتوى برأس موحّد (اسم الشركة + عنوان بجزء غامق وجزء رفيع) وزخرفة ربع دائرية في الزاوية، وبطاقات بحدود متدرّجة، ورسوم خطية وأعمدة ومكدّسة ومقاييس نصف دائرية تُرسم من كتلة chart-data.'
VARS = ('--ink: #000000; --ink-2: #404040; --accent: #241FAD; --bg: #FFFFFF; --navy: #151074; --blue: #241FAD; --blue-2: #2A22A8; '
        '--orange: #EC6F2D; --green: #82D273; --green-t: #5DBB4F; --steel: #7FA6C0; --mist: #C3D4E0; --lav: #CCC9FF;')
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .frame > * { position: absolute; margin: 0; }
  .frame p, .frame h1, .frame h2, .frame h3 { margin: 0; }
  html[dir="rtl"] .mir, html[dir="rtl"] .flip { transform: scaleX(-1); }
  .full { top: 0; inset-inline-start: 0; width: 1280px; height: 720px; pointer-events: none; }
  .ic { display: block; }
  html[lang="ar"] b, html[lang="ar"] strong { font-weight: 800; }
  /* الرأس المشترك */
  .co { top: 71px; inset-inline-start: 42px; font-size: 18px; line-height: 24px; letter-spacing: 4.1px; color: #111; white-space: nowrap; }
  .ttl { top: 111px; inset-inline-start: 36px; font-size: 42px; line-height: 50px; font-weight: 300; color: var(--navy); white-space: nowrap; letter-spacing: -0.4px; }
  .ttl b { font-weight: 800; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 19px; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-weight: 400; }
  .intro { top: 186px; inset-inline-start: 37px; font-size: 22px; line-height: 29px; color: #111; white-space: nowrap; }
  /* بطاقة بحدّ متدرّج يختفي تدريجيًا */
  .gc::before { content: ''; position: absolute; inset: 0; border: 3px solid var(--bc); border-radius: inherit; pointer-events: none;
    -webkit-mask-image: linear-gradient(to bottom, #000 18%, transparent 96%); mask-image: linear-gradient(to bottom, #000 18%, transparent 96%); }
  .gc.up::before { -webkit-mask-image: linear-gradient(to bottom, transparent 4%, #000 70%); mask-image: linear-gradient(to bottom, transparent 4%, #000 70%); }
  .gc > * { position: absolute; margin: 0; }
  .num { font-weight: 300; color: var(--blue-2); line-height: 1; }
  .lab { font-size: 18px; line-height: 24px; color: #111; white-space: nowrap; }
  .ai { display: flex; align-items: center; gap: 12px; font-size: 19px; line-height: 24px; color: #111; white-space: nowrap; }
  .ai .ic { flex: none; width: 23px; height: 23px; color: #111; }
  /* الشعار */
  .logo { display: flex; align-items: center; gap: 25px; }
  .logo svg { flex: none; width: 56px; height: 60px; }
  .logo p { font-size: 18px; line-height: 23px; letter-spacing: 2.6px; white-space: nowrap; }
  html[lang="ar"] .logo p { letter-spacing: 0; font-size: 20px; line-height: 26px; }
  .qy { font-size: 44px; line-height: 60px; white-space: nowrap; }
  .qy span { font-weight: 300; } .qy b { font-weight: 800; }
  /* الرسوم */
  .ch { top: 0; inset-inline-start: 0; width: 1280px; height: 720px; pointer-events: none; }
  .ch svg { position: absolute; top: 0; inset-inline-start: 0; }
  .lg { display: flex; gap: 14px; font-size: 16px; line-height: 20px; color: #404040; white-space: nowrap; }
  .lg span { display: inline-flex; align-items: center; gap: 4px; }
  .lg i { display: inline-block; width: 10px; height: 10px; }

  /* 1 الغلاف */
  .s1 { background: var(--navy); }
  .s1 .cvt { top: 190px; inset-inline-start: 40px; font-size: 63px; line-height: 77px; font-weight: 700; color: #fff; letter-spacing: -0.3px; }
  .s1 .cvs { top: 436px; inset-inline-start: 42px; font-size: 30.5px; line-height: 40px; letter-spacing: 2.4px; color: var(--orange); white-space: nowrap; }
  html[lang="ar"] .s1 .cvt { font-weight: 800; font-size: 60px; letter-spacing: 0; }
  html[lang="ar"] .s1 .cvs { letter-spacing: 0; font-size: 31px; }
  .s1 .logo { top: 76px; inset-inline-start: 964px; color: var(--navy); }
  .s1 .logo p { color: #111; }
  .s1 .qy { top: 490px; inset-inline-start: 900px; }
  .s1 .qy span { color: var(--orange); } .s1 .qy b { color: var(--navy); }

  /* 2 جدول الأعمال */
  .s2 .ag { width: 278px; border-start-start-radius: 4px; border-start-end-radius: 100px; --bc: var(--blue-2); }
  .s2 .ag1 { top: 315px; inset-inline-start: 35px; height: 310px; background: linear-gradient(to bottom, #BDB9F3 0%, #E6E5FB 50%, #FFFFFF 98%); }
  .s2 .ag2 { top: 382px; inset-inline-start: 335px; height: 313px; } .s2 .ag3 { top: 382px; inset-inline-start: 636px; height: 313px; } .s2 .ag4 { top: 382px; inset-inline-start: 937px; height: 313px; }
  .s2 .ag .num { top: 56px; inset-inline-start: 28px; font-size: 38px; }
  .s2 .ag h3 { top: 117px; inset-inline-start: 25px; width: 200px; font-size: 22px; line-height: 29px; font-weight: 700; color: #111; }
  .s2 .ag .ln { top: 188px; inset-inline-start: 23px; width: 227px; height: 1px; background: var(--navy); }
  .s2 .ag p { top: 201px; inset-inline-start: 25px; width: 240px; font-size: 18px; line-height: 23px; color: #111; }
  .s2 .ag1 .num { top: 60px; } .s2 .ag1 h3 { top: 117px; } .s2 .ag1 .ln { top: 188px; } .s2 .ag1 p { top: 201px; }
  .s2 .ag:not(.ag1) .num { top: 37px; } .s2 .ag:not(.ag1) h3 { top: 96px; } .s2 .ag:not(.ag1) .ln { top: 166px; } .s2 .ag:not(.ag1) p { top: 179px; }

  /* 3 الملخص التنفيذي */
  .s3 .pn { top: 0; inset-inline-start: 640px; width: 640px; height: 720px; background: var(--navy); border-end-start-radius: 160px; }
  .s3 .bub { top: 273px; inset-inline-start: 124px; width: 106px; height: 106px; border-radius: 50%; background: #E6EDF3; display: grid; place-items: center; font-size: 23px; color: var(--navy); }
  .s3 .hh { top: 148px; font-size: 17px; line-height: 24px; letter-spacing: 5.2px; color: #fff; white-space: nowrap; }
  html[lang="ar"] .s3 .hh { letter-spacing: 0; font-size: 19px; }
  .s3 .big { top: 183px; font-size: 50px; line-height: 64px; font-weight: 700; white-space: nowrap; }
  .s3 .st { top: 256px; font-size: 18px; line-height: 23px; color: #fff; width: 230px; }
  .s3 .k1 { inset-inline-start: 708px; } .s3 .k2 { inset-inline-start: 995px; }
  .s3 .big.k1 { color: var(--green); } .s3 .big.k2 { color: var(--orange); }
  .s3 .dv { top: 347px; inset-inline-start: 698px; width: 524px; height: 1px; background: #fff; }
  .s3 .n3 { inset-inline-start: 708px; font-size: 34px; font-weight: 300; color: #BDBBE6; line-height: 44px; }
  .s3 .h3 { inset-inline-start: 805px; font-size: 20px; line-height: 28px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s3 .p3 { inset-inline-start: 805px; width: 305px; font-size: 18px; line-height: 25px; color: #fff; }
  .s3 .r1.n3 { top: 377px; } .s3 .r1.h3 { top: 377px; } .s3 .r1.p3 { top: 418px; }
  .s3 .r2.n3 { top: 519px; } .s3 .r2.h3 { top: 520px; } .s3 .r2.p3 { top: 561px; }

  /* 4 نظرة عامة على الأعمال */
  .s4 .cd { width: 374px; border-radius: 28px; }
  .s4 .ca { top: 207px; inset-inline-start: 43px; height: 400px; --bc: var(--navy); background: linear-gradient(to bottom, #DFDFF9 0%, #ECEBFB 45%, #FFFFFF 96%); }
  .s4 .cb { top: 207px; inset-inline-start: 453px; height: 400px; --bc: var(--orange); background: linear-gradient(to bottom, #FCEEE6 0%, #FDF5F1 45%, #FFFFFF 96%); }
  .s4 .cc { top: 125px; inset-inline-start: 864px; height: 420px; --bc: var(--green); background: linear-gradient(to bottom, #D2F1CC 0%, #E8F7E5 45%, #FFFFFF 96%); }
  .s4 .cd h2 { top: 28px; inset-inline-start: 23px; font-size: 21px; line-height: 26px; font-weight: 700; white-space: nowrap; }
  .s4 .ca h2 { color: var(--navy); } .s4 .cb h2 { color: var(--orange); }
  .s4 .cc h2 { top: 22px; inset-inline-start: 33px; width: 200px; line-height: 25px; color: var(--green-t); white-space: normal; }
  .s4 .cd .bi { top: 23px; inset-inline-start: 322px; width: 36px; height: 36px; }
  .s4 .cc .bi { top: 20px; inset-inline-start: 319px; }
  .s4 .cd > p.st { top: 66px; inset-inline-start: 23px; font-size: 18px; line-height: 23px; color: #111; width: 320px; }
  .s4 .cc > p.st { top: 85px; inset-inline-start: 33px; }
  .s4 .cd .bar { top: 133px; inset-inline-start: 22px; width: 212px; height: 7px; }
  .s4 .ca .bar { background: var(--navy); } .s4 .cb .bar { background: var(--orange); } .s4 .cc .bar { top: 153px; inset-inline-start: 33px; background: var(--green); }
  .s4 .kv { inset-inline-start: 23px; font-size: 38px; line-height: 46px; font-weight: 300; color: var(--navy); white-space: nowrap; }
  .s4 .kt { font-size: 16px; line-height: 19px; color: #111; width: 160px; }
  .s4 .ca .kt { inset-inline-start: 178px; }
  .s4 .cb .kt, .s4 .cc .kt { width: 300px; white-space: nowrap; }
  .s4 .cb .kt { inset-inline-start: 79px; } .s4 .cc .kt { inset-inline-start: 83px; }
  .s4 .mi { inset-inline-start: 22px; width: 30px; height: 30px; }
  .s4 .pl { inset-inline-start: 28px; width: 31px; height: 30px; color: var(--green); }

  /* 5 تقدّم الأهداف الاستراتيجية */
  .s5 .pq { top: 188px; width: 409px; height: 45px; border-radius: 23px; display: grid; place-items: center; color: #fff; font-size: 20px; letter-spacing: 3.4px; white-space: nowrap; }
  html[lang="ar"] .s5 .pq { letter-spacing: 0; font-size: 21px; }
  .s5 .pq1 { inset-inline-start: 387px; background: var(--navy); } .s5 .pq2 { inset-inline-start: 829px; background: var(--orange); }
  .s5 .n5 { inset-inline-start: 45px; font-size: 34px; }
  .s5 .t5 { inset-inline-start: 111px; width: 260px; font-size: 18px; line-height: 25px; color: #111; }
  .s5 .rl { inset-inline-start: 35px; width: 1187px; height: 1px; background: var(--mist); }
  .s5 .q1 { inset-inline-start: 405px; } .s5 .q2 { inset-inline-start: 854px; }

  /* 6 لوحة مؤشرات الأداء */
  .s6 .tl { border-radius: 18px; }
  .s6 .tl > * { position: absolute; margin: 0; white-space: nowrap; }
  .s6 .tl h3 { font-size: 21px; line-height: 26px; font-weight: 700; }
  .s6 .tl .v { font-size: 30px; line-height: 36px; font-weight: 300; }
  .s6 .tl .t { font-size: 16px; line-height: 20px; }
  .s6 .tl .d { height: 1px; }
  .s6 .to { top: 178px; inset-inline-start: 35px; width: 250px; height: 250px; background: var(--orange); color: #fff; }
  .s6 .tn { top: 435px; inset-inline-start: 35px; width: 250px; height: 250px; background: var(--navy); color: #fff; }
  .s6 .to > *, .s6 .tn > * { inset-inline-start: 19px; }
  .s6 .to .d, .s6 .tn .d { inset-inline-start: 15px; width: 220px; background: #fff; }
  .s6 .to h3 { top: 24px; } .s6 .to .v1 { top: 70px; } .s6 .to .t1 { top: 107px; } .s6 .to .d { top: 144px; } .s6 .to .v2 { top: 164px; } .s6 .to .t2 { top: 201px; }
  .s6 .tn h3 { top: 28px; } .s6 .tn .v1 { top: 74px; } .s6 .tn .t1 { top: 111px; } .s6 .tn .d { top: 148px; } .s6 .tn .v2 { top: 168px; } .s6 .tn .t2 { top: 205px; }
  .s6 .tg { top: 178px; inset-inline-start: 300px; width: 309px; height: 144px; background: var(--green); }
  .s6 .tw { top: 334px; inset-inline-start: 300px; width: 309px; height: 351px; background: #F2F2F4; }
  .s6 .tg > *, .s6 .tw > * { inset-inline-start: 25px; color: #111; }
  .s6 .tg h3, .s6 .tw h3, .s6 .tg .v, .s6 .tw .v { color: var(--navy); }
  .s6 .tg h3 { top: 24px; } .s6 .tg .v1 { top: 70px; } .s6 .tg .t1 { top: 107px; }
  .s6 .tw h3 { top: 34px; } .s6 .tw .v1 { top: 83px; } .s6 .tw .t1 { top: 120px; }
  .s6 .tw .d { top: 162px; inset-inline-start: 22px; width: 265px; background: var(--navy); }
  .s6 .tl .bi { top: 16px; inset-inline-start: 256px; width: 36px; height: 34px; }
  .s6 .tw .bi { top: 28px; inset-inline-start: 258px; width: 32px; height: 32px; }
  .s6 .gv { top: 582px; inset-inline-start: 346px; width: 200px; text-align: center; font-size: 30px; line-height: 36px; font-weight: 300; color: var(--navy); }
  .s6 .gt { top: 623px; inset-inline-start: 346px; width: 200px; text-align: center; font-size: 16px; line-height: 20px; color: #111; }
  .s6 .lg { top: 414px; inset-inline-start: 838px; }
  .s6 .ch6 { top: 446px; inset-inline-start: 665px; font-size: 21px; line-height: 26px; font-weight: 700; color: var(--navy); white-space: nowrap; }

  /* 7 النتائج المالية */
  .s7 .pn { top: 298px; inset-inline-start: 0; width: 610px; height: 422px; background: var(--navy); border-start-end-radius: 120px; }
  .s7 .fh { font-size: 20px; line-height: 26px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s7 .fv { font-size: 42px; line-height: 50px; font-weight: 300; color: #fff; white-space: nowrap; }
  .s7 .fa { width: 28px; height: 28px; }
  .s7 .fa.up { color: var(--green); } .s7 .fa.dn { color: var(--orange); }
  .s7 .fd { top: 479px; width: 230px; height: 1px; background: #fff; }
  .s7 .c1 { inset-inline-start: 36px; } .s7 .c2 { inset-inline-start: 338px; }
  .s7 .fa.c1 { inset-inline-start: 222px; } .s7 .fa.c2 { inset-inline-start: 524px; }
  .s7 .fd.c1 { inset-inline-start: 25px; } .s7 .fd.c2 { inset-inline-start: 327px; }
  .s7 .r1.fh { top: 343px; } .s7 .r1.fv { top: 393px; } .s7 .r1.fa { top: 412px; }
  .s7 .r2.fh { top: 518px; } .s7 .r2.fv { top: 567px; } .s7 .r2.fa { top: 584px; }
  .s7 .hs { top: 181px; inset-inline-start: 640px; font-size: 24px; line-height: 33px; font-weight: 700; color: #111; white-space: nowrap; }
  .s7 .hp { top: 270px; inset-inline-start: 640px; font-size: 17px; line-height: 22px; color: #111; white-space: nowrap; }
  .s7 .call { top: 332px; inset-inline-start: 749px; width: 259px; height: 78px; border: 2px solid var(--navy); border-radius: 12px; background: #fff; }
  .s7 .call .cv { position: absolute; top: 17px; inset-inline-start: 14px; font-size: 34px; line-height: 40px; font-weight: 300; color: var(--blue-2); white-space: nowrap; }
  .s7 .call .ct { position: absolute; top: 16px; inset-inline-start: 124px; width: 120px; font-size: 15px; line-height: 20px; color: #111; }

  /* 8 الأداء التشغيلي */
  .s8 .cd { top: 186px; inset-inline-start: 40px; width: 367px; height: 470px; border-radius: 22px; --bc: #A29DE8; }
  .s8 .cd::before { -webkit-mask-image: linear-gradient(to bottom, #000 30%, transparent 100%); mask-image: linear-gradient(to bottom, #000 30%, transparent 100%); }
  .s8 .x { inset-inline-start: 61px; white-space: nowrap; }
  .s8 .hn { font-size: 20px; line-height: 26px; font-weight: 700; color: var(--navy); }
  .s8 .hk { font-size: 19px; line-height: 26px; font-weight: 700; color: #111; }
  .s8 .hr { font-size: 18px; line-height: 24px; color: #111; }
  .s8 .vv { font-size: 30px; line-height: 38px; font-weight: 300; color: var(--blue-2); }
  .s8 .vb { font-size: 40px; line-height: 48px; font-weight: 300; color: var(--navy); }
  .s8 .x2 { inset-inline-start: 226px; }
  .s8 .tx { top: 264px; inset-inline-start: 195px; width: 150px; font-size: 18px; line-height: 24px; color: #111; }
  .s8 .dv { inset-inline-start: 61px; width: 325px; height: 1px; background: #D9D9D9; }
  .s8 .hb { top: 186px; width: 368px; height: 81px; border-radius: 14px; overflow: hidden; }
  .s8 .hb .ib { position: absolute; top: 0; inset-inline-start: 0; width: 108px; height: 81px; display: grid; place-items: center; color: #fff; }
  .s8 .hb .ib svg { width: 48px; height: 44px; }
  .s8 .hb h3 { position: absolute; top: 28px; inset-inline-start: 127px; font-size: 21px; line-height: 26px; font-weight: 700; white-space: nowrap; }
  .s8 .hb1 { inset-inline-start: 432px; background: var(--lav); } .s8 .hb1 .ib { background: var(--blue); } .s8 .hb1 h3 { color: var(--blue-2); }
  .s8 .hb2 { inset-inline-start: 845px; background: #E6F5E3; } .s8 .hb2 .ib { background: var(--green); } .s8 .hb2 h3 { color: var(--green); }
  .s8 .bl { top: 557px; width: 368px; height: 1px; background: #111; }
  .s8 .bl1 { inset-inline-start: 438px; } .s8 .bl2 { inset-inline-start: 848px; }
  .s8 .ai { gap: 21px; } .s8 .ai .ic { width: 14px; height: 20px; color: var(--navy); }
  .s8 .b1 { inset-inline-start: 437px; } .s8 .b2 { inset-inline-start: 861px; }
  .s8 .gv { top: 415px; inset-inline-start: 937px; width: 200px; text-align: center; font-size: 30px; line-height: 36px; font-weight: 300; color: var(--green); }
  .s8 .gt { top: 463px; inset-inline-start: 937px; width: 200px; text-align: center; font-size: 15px; line-height: 20px; color: #111; }

  /* 9 أداء الإدارات */
  .s9 .big { top: 178px; inset-inline-start: 35px; width: 536px; height: 489px; border: 1px solid var(--navy); border-radius: 40px; }
  .s9 .hn { top: 219px; inset-inline-start: 61px; font-size: 20px; line-height: 26px; font-weight: 700; color: var(--navy); white-space: nowrap; }
  .s9 .tr { inset-inline-start: 58px; width: 378px; height: 37px; border-radius: 19px; background: #F2F2F2; overflow: hidden; }
  .s9 .tr i { position: absolute; top: 0; height: 37px; border-radius: 19px; }
  .s9 .pv { inset-inline-start: 459px; font-size: 38px; line-height: 46px; font-weight: 300; white-space: nowrap; }
  .s9 .pt { inset-inline-start: 67px; font-size: 18px; line-height: 24px; color: #111; white-space: nowrap; }
  .s9 .dv { inset-inline-start: 58px; width: 484px; height: 1px; background: var(--navy); }
  .s9 .tile { width: 301px; height: 235px; border-radius: 36px; overflow: hidden; text-align: center; }
  .s9 .tile > * { position: absolute; inset-inline-start: 0; width: 100%; white-space: nowrap; }
  .s9 .tile h3 { top: 25px; font-size: 20px; line-height: 26px; font-weight: 700; }
  .s9 .tile .v { top: 76px; font-size: 38px; line-height: 46px; font-weight: 300; color: var(--green); }
  .s9 .tile .t { top: 141px; font-size: 15px; line-height: 20px; }
  .s9 .tile .tab { top: 181px; inset-inline-start: 36px; width: 230px; height: 54px; border-radius: 28px 28px 0 0; color: #fff; font-size: 20px; font-weight: 700; display: grid; place-items: center; padding-bottom: 6px; }
  .s9 .tile.w { background: #fff; border: 1px solid var(--navy); } .s9 .tile.w h3 { color: var(--blue-2); } .s9 .tile.w .t { color: #111; }
  .s9 .tile.w .tab { top: 180px; inset-inline-start: 35px; }
  .s9 .tile.b { background: var(--blue); } .s9 .tile.n { background: var(--navy); }
  .s9 .tile.b h3, .s9 .tile.n h3, .s9 .tile.b .t, .s9 .tile.n .t { color: #fff; }
  .s9 .tile .tab { background: var(--navy); } .s9 .tile.n .tab { background: var(--blue); }
  .s9 .t1 { top: 178px; inset-inline-start: 598px; } .s9 .t2 { top: 178px; inset-inline-start: 921px; }
  .s9 .t3 { top: 432px; inset-inline-start: 598px; } .s9 .t4 { top: 432px; inset-inline-start: 921px; }

  /* 10 المخاطر والقضايا */
  .s10 .rw { height: 107px; }
  .s10 .rl { inset-inline-start: 42px; width: 418px; background: linear-gradient(to right, #FFFFFF 0%, #E8F7E5 40%, #CDEFC8 100%); }
  .s10 .rr { inset-inline-start: 469px; width: 486px; background: linear-gradient(to right, #E4E3FB 0%, #F1F0FD 55%, #FFFFFF 100%); }
  html[dir="rtl"] .s10 .rl { background: linear-gradient(to left, #FFFFFF 0%, #E8F7E5 40%, #CDEFC8 100%); }
  html[dir="rtl"] .s10 .rr { background: linear-gradient(to left, #E4E3FB 0%, #F1F0FD 55%, #FFFFFF 100%); }
  .s10 .pill { width: 62px; height: 36px; border-radius: 18px; border: 3px solid; display: grid; place-items: center; font-size: 20px; line-height: 1; background: #fff; }
  .s10 .pg { inset-inline-start: 41px; border-color: var(--green); color: #6BBF5E; }
  .s10 .pb { inset-inline-start: 799px; border-color: var(--blue-2); color: var(--blue-2); }
  .s10 .rh { font-size: 20px; line-height: 26px; font-weight: 700; white-space: nowrap; }
  .s10 .rh.g { inset-inline-start: 125px; color: var(--green-t); } .s10 .rh.b { inset-inline-start: 525px; color: var(--navy); }
  .s10 .rt { font-size: 18px; line-height: 23px; color: #111; width: 260px; }
  .s10 .rt.g { inset-inline-start: 125px; } .s10 .rt.b { inset-inline-start: 525px; }
  .s10 .chv { width: 32px; height: 22px; }
  .s10 .chv.g { inset-inline-start: 416px; color: #A9D8A0; } .s10 .chv.b { inset-inline-start: 478px; color: #8E8AD8; }
  .s10 .ss { top: 201px; inset-inline-start: 972px; width: 275px; font-size: 26px; line-height: 32px; font-weight: 700; color: #111; }
  .s10 .sb { top: 331px; inset-inline-start: 970px; width: 191px; height: 7px; background: var(--blue); }
  .s10 .sv { inset-inline-start: 972px; font-size: 42px; line-height: 50px; font-weight: 700; color: #111; white-space: nowrap; }
  .s10 .st { inset-inline-start: 971px; font-size: 18px; line-height: 24px; color: #111; white-space: nowrap; }

  /* 11 الإجراءات الإدارية */
  .s11 .tb { top: 174px; height: 44px; border-start-start-radius: 12px; border-start-end-radius: 12px; display: grid; place-items: center; color: #fff; font-size: 20px; font-weight: 700; white-space: nowrap; }
  .s11 .tb1 { inset-inline-start: 65px; width: 378px; background: var(--navy); } .s11 .tb2 { inset-inline-start: 532px; width: 296px; background: var(--orange); } .s11 .tb3 { inset-inline-start: 907px; width: 296px; background: var(--green); }
  .s11 .ul { top: 216px; height: 2px; }
  .s11 .ul1 { inset-inline-start: 35px; width: 455px; background: var(--navy); } .s11 .ul2 { inset-inline-start: 508px; width: 356px; background: var(--orange); } .s11 .ul3 { inset-inline-start: 884px; width: 356px; background: var(--green); }
  .s11 .band { inset-inline-start: 0; width: 1280px; height: 140px; background: linear-gradient(to bottom, #E1EAF1 0%, #EEF3F7 50%, #FFFFFF 100%); }
  .s11 .n11 { inset-inline-start: 73px; font-size: 30px; }
  .s11 .h11 { inset-inline-start: 141px; font-size: 22px; line-height: 30px; font-weight: 700; color: #111; white-space: nowrap; }
  .s11 .t11 { inset-inline-start: 141px; font-size: 18px; line-height: 25px; color: #111; white-space: nowrap; }
  .s11 .ai { inset-inline-start: 532px; }
  .s11 .pb { inset-inline-start: 907px; width: 296px; height: 8px; border-radius: 4px; background: var(--mist); overflow: hidden; }
  .s11 .pb i { position: absolute; top: 0; inset-inline-start: 0; height: 8px; border-radius: 4px; }
  .s11 .pb.g i { width: 156px; background: var(--green); } .s11 .pb.o i { width: 111px; background: #F9C3A8; }

  /* 12 أولويات الربع القادم */
  .s12 .fc { width: 288px; height: 309px; border-radius: 18px; }
  .s12 .fc h3 { top: 5px; inset-inline-start: 25px; font-size: 20px; line-height: 26px; font-weight: 700; white-space: nowrap; }
  .s12 .fc .p1 { top: 49px; inset-inline-start: 25px; width: 250px; font-size: 18px; line-height: 25px; color: #111; }
  .s12 .fc .ai { inset-inline-start: 25px; align-items: flex-start; gap: 13px; font-size: 15px; line-height: 19px; white-space: normal; width: 230px; }
  .s12 .fc .ai .ic { width: 22px; height: 22px; margin-top: -1.5px; }
  .s12 .fc .a1 { top: 134px; } .s12 .fc .a2 { top: 213px; }
  .s12 .f1 { top: 318px; inset-inline-start: 35px; --bc: var(--blue-2); } .s12 .f1 h3 { color: var(--navy); }
  .s12 .f2 { top: 318px; inset-inline-start: 345px; --bc: var(--orange); } .s12 .f2 h3 { color: var(--orange); }
  .s12 .f3 { top: 315px; inset-inline-start: 655px; --bc: var(--green); } .s12 .f3 h3 { color: var(--green); }
  .s12 .f4 { top: 315px; inset-inline-start: 965px; --bc: var(--steel); } .s12 .f4 h3 { color: var(--steel); }

  /* 13 الأسئلة */
  .s13 .qa { top: 228px; inset-inline-start: 34px; font-size: 150px; line-height: 180px; font-weight: 800; color: var(--navy); letter-spacing: -2px; white-space: nowrap; }
  html[lang="ar"] .s13 .qa { letter-spacing: 0; font-size: 140px; top: 214px; }
  .s13 .qq { top: 444px; inset-inline-start: 38px; font-size: 33px; line-height: 44px; font-weight: 700; color: var(--orange); white-space: nowrap; }
  .s13 .qt { top: 514px; inset-inline-start: 38px; font-size: 22px; line-height: 29px; color: #111; white-space: nowrap; }
  .s13 .logo { top: 58px; inset-inline-start: 964px; color: #fff; }
  .s13 .logo p { color: #fff; }
  .s13 .qy { top: 458px; inset-inline-start: 840px; color: #fff; }

  /* 14 الختام */
  .s14 .ty { top: 111px; inset-inline-start: 35px; font-size: 55px; line-height: 70px; font-weight: 800; color: var(--navy); white-space: nowrap; letter-spacing: -0.5px; }
  .s14 .ty span { color: var(--green); }
  html[lang="ar"] .s14 .ty { letter-spacing: 0; }
  .s14 .cic { inset-inline-start: 38px; width: 36px; height: 36px; color: var(--blue-2); }
  .s14 .ch { inset-inline-start: 127px; font-size: 20px; line-height: 26px; font-weight: 700; color: #111; white-space: nowrap; }
  .s14 .cp { inset-inline-start: 127px; font-size: 18px; line-height: 24px; color: #111; white-space: nowrap; }
  .s14 .wt { top: 313px; inset-inline-start: 543px; font-size: 22px; line-height: 29px; color: #fff; white-space: nowrap; }
  .s14 .logo { top: 510px; inset-inline-start: 945px; color: #fff; }
  .s14 .logo p { color: #fff; }"""

# ---------------- الأيقونات (SVG مضمّن) ----------------
I = {
    'arrowc': '<svg class="ic flip" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M7 12h10M13 7.8l4.2 4.2-4.2 4.2"/></svg>',
    'star': '<svg class="ic bi" viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="18" fill="#151074"/><path d="M18 7.5l3.1 6.6 7.2.8-5.4 4.9 1.5 7.1L18 23.3l-6.4 3.6 1.5-7.1-5.4-4.9 7.2-.8z" fill="#fff"/></svg>',
    'xc': '<svg class="ic bi" viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="18" fill="#EC6F2D"/><path d="M12 12l12 12M24 12L12 24" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>',
    'okc': '<svg class="ic bi" viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="18" fill="#82D273"/><path d="M10.5 18.5l5 5 10-10.5" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'okg': '<svg class="ic bi" viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="18" fill="#D2D2D4"/><path d="M10.5 18.5l5 5 10-10.5" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'minus': '<svg class="ic" viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="15" fill="#EC6F2D"/><path d="M9 15h12" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>',
    'plane': '<svg class="ic flip" viewBox="0 0 31 30" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M2 3l27 7.5L13 14.5 9.5 28z"/><path d="M13 14.5L29 10.5"/></svg>',
    'warnx': '<svg class="ic bi" viewBox="0 0 36 34" aria-hidden="true"><path d="M18 2L35 32H1z" fill="#151074" stroke="#151074" stroke-width="2" stroke-linejoin="round"/><path d="M14.5 17.5l7 7M21.5 17.5l-7 7" stroke="#82D273" stroke-width="2.6" stroke-linecap="round"/></svg>',
    'warn': '<svg viewBox="0 0 48 44" aria-hidden="true"><path d="M24 3L46 41H2z" fill="#fff" stroke="#fff" stroke-width="3" stroke-linejoin="round"/><path d="M24 15v13" stroke="#241FAD" stroke-width="4" stroke-linecap="round"/><circle cx="24" cy="34" r="2.6" fill="#241FAD"/></svg>',
    'hand': '<svg viewBox="0 0 48 44" fill="#fff" aria-hidden="true"><path d="M2 14l9-4 3 2-6 13-4 1z"/><path d="M46 14l-9-4-3 2 6 13 4 1z"/><path d="M14.5 13.5l6-3.5c2-1 4-1 6 0l7.5 3 5 11.5-1.5 1.5-8-6.5-3 1.5c-1.6.8-3.5.7-4.8-.5l-.7-.7 7-3.2-1.4-.8-6.6 2.6c-1.3.5-2.6-.6-2.4-2z"/><path d="M10 26.5l2.6 2.5 1.6-1.6 2.3 2.3 1.6-1.5 2.6 2.4 1.6-1.4 2.7 2.4c1 .9 2.5.9 3.5 0l.4-.4c.7-.7.7-1.8 0-2.5l-7.5-6.2-3.1 1.2c-2 .8-4.2.3-5.6-1.2z"/></svg>',
    'up': '<svg class="ic fa" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="14" cy="14" r="12.5"/><path d="M14 20V8M9 13l5-5 5 5"/></svg>',
    'down': '<svg class="ic fa" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="14" cy="14" r="12.5"/><path d="M14 8v12M9 15l5 5 5-5"/></svg>',
    'chev': '<svg class="ic flip" viewBox="0 0 14 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 2l8 8-8 8"/></svg>',
    'chl': '<svg class="ic flip" viewBox="0 0 32 22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 2L2 11l8 9M19 2l-8 9 8 9M28 2l-8 9 8 9"/></svg>',
    'chr': '<svg class="ic flip" viewBox="0 0 32 22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 2l8 9-8 9M13 2l8 9-8 9M22 2l8 9-8 9"/></svg>',
    'mail': '<svg class="ic" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" aria-hidden="true"><path d="M3 14l15-11 15 11v19H3z"/><path d="M3 14l15 11 15-11"/><path d="M9 18V8h18v10" /><path d="M13 12h10M13 16h10" stroke-linecap="round"/></svg>',
    'phone': '<svg class="ic flip" viewBox="0 0 36 36" fill="currentColor" aria-hidden="true"><path d="M9.5 4.5l4.2 6.3-2.6 3.1c1.8 4 5 7.2 9 9l3.1-2.6 6.3 4.2-2 4.5c-.6 1.3-2 2-3.4 1.7C13.6 28.4 7.6 22.4 5.3 11.9c-.3-1.4.4-2.8 1.7-3.4z"/><path d="M20 4.5a11.5 11.5 0 0 1 11.5 11.5M20 9a7 7 0 0 1 7 7M20 13.3a2.7 2.7 0 0 1 2.7 2.7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
    'globe': '<svg class="ic" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="18" cy="18" r="16"/><ellipse cx="18" cy="18" rx="7" ry="16"/><path d="M2 18h32M4.5 10h27M4.5 26h27"/></svg>',
}
LOGO = ('<svg viewBox="0 0 56 60" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" transform="rotate(-8 28 30)" d="M10 8C22 3 38 3 49 9c4 13 4 29 0 42-11 5-28 6-40 0C4 37 4 22 10 8zm7.5 8.5c-3 9-3 18 0 27 8 3.5 15 3.5 22.5 0 2.5-9 2.5-18 0-27-7.5-3.5-15-3.5-22.5 0z"/></svg>')


def arc(cx, cy, r, quad):
    """ربع دائرة مملوء: quad = tl/tr/bl/br (الربع المرسوم بالنسبة للمركز)."""
    pts = {'tr': ((cx, cy - r), (cx + r, cy), 1), 'br': ((cx + r, cy), (cx, cy + r), 1),
           'bl': ((cx, cy + r), (cx - r, cy), 1), 'tl': ((cx - r, cy), (cx, cy - r), 1)}[quad]
    (x1, y1), (x2, y2), sw = pts
    return 'M%g,%g L%g,%g A%g,%g 0 0 %d %g,%g Z' % (cx, cy, x1, y1, r, r, sw, x2, y2)


def P(d, fill):
    return '<path d="%s" fill="%s"/>' % (d, fill)


NAVY, BLUE, OR, GR, WH = '#151074', '#241FAD', '#EC6F2D', '#82D273', '#FFFFFF'


def svg(body):
    return '<svg class="full mir" viewBox="0 0 1280 720" aria-hidden="true">' + body + '</svg>'


# زخرفة الزاوية القياسية (الشرائح 3–12) والكبيرة (الشريحة 2)
DECO = svg(P(arc(1124, 0, 70, 'br'), GR) + P(arc(1124, 70, 31, 'bl'), OR) + P(arc(1280, 0, 87, 'bl'), BLUE))
DECO2 = svg(P(arc(1023, 0, 116, 'br'), GR) + P(arc(1023, 116, 50, 'bl'), OR) + P(arc(1280, 0, 141, 'bl'), BLUE))

S1_BG = svg('<rect x="867" y="0" width="413" height="720" fill="#fff"/>'
            + P(arc(867, 0, 175, 'bl'), OR)
            + P(arc(867, 342, 164, 'tr'), NAVY)
            + P('M867,560 A160,160 0 0 0 1027,720 L867,720 Z', NAVY)
            + P(arc(1029, 467, 125, 'tr'), BLUE) + P(arc(1280, 467, 126, 'bl'), OR)
            + P(arc(1027, 720, 124, 'tr'), BLUE) + P(arc(1280, 720, 126, 'tl'), GR)
            + P(arc(0, 720, 130, 'tr'), BLUE) + P(arc(258, 720, 128, 'tl'), GR) + P(arc(257, 591, 46, 'tr'), OR))

S13_BG = svg(P(arc(0, 0, 129, 'br'), BLUE) + P(arc(232, 0, 103, 'bl'), GR) + P(arc(232, 104, 46, 'br'), OR)
             + P('M634,0 L807,0 L807,96 A204,204 0 0 1 634,0 Z', OR)
             + P('M807,96 L1280,96 L1280,720 L990,720 A183,183 0 0 1 807,540 Z', NAVY)
             + P('M807,0 L1280,0 L1280,100 L807,100 Z', NAVY)
             + P(arc(807, 286, 188, 'tr'), WH)
             + P(arc(992, 432, 145, 'tr'), BLUE) + P(arc(1280, 432, 145, 'bl'), OR)
             + P(arc(988, 720, 145, 'tr'), WH) + P(arc(1280, 720, 145, 'tl'), GR))

S14_BG = svg(P('M452,428 A185,185 0 0 1 637,245 L1280,245 L1280,720 L452,720 Z', NAVY)
             + P(arc(884, 245, 192, 'br'), WH) + P(arc(452, 428, 145, 'br'), WH)
             + P(arc(741, 432, 145, 'br'), BLUE) + P(arc(451, 720, 145, 'tr'), GR) + P(arc(743, 720, 145, 'tl'), OR)
             + P(arc(886, 131, 132, 'tl'), OR) + P(arc(885, 247, 115, 'tr'), BLUE) + P(arc(1280, 245, 204, 'tl'), OR))

S5_LINE = svg('<path d="M62,246 A38,38 0 0 1 100,208 L387,208 M796,208 L829,208 M1237,208 L1280,208" fill="none" stroke="#151074" stroke-width="1.3"/>')


def head(n):
    return '<p class="co">§CO§</p><h1 class="ttl">§TT%d§</h1>' % n


def at(cls, top, inner, tag='p'):
    return '<%s class="%s" style="top:%gpx">%s</%s>' % (tag, cls, top, inner, tag)


def ai(cls, top, icon, txt):
    return '<div class="ai %s" style="top:%gpx">%s<span>%s</span></div>' % (cls, top, I[icon], txt)


# ---------------- الشرائح ----------------
s1 = (S1_BG + '<h1 class="cvt">§CV1§<br>§CV2§<br>§CV3§</h1><p class="cvs">§CVS§</p>'
      + '<div class="logo">' + LOGO + '<p>§LG1§<br>§LG2§</p></div>'
      + '<p class="qy"><span>§Q1§</span> <b>§YR§</b></p>')

s2 = (DECO2 + head(2) + '<p class="intro">§IN1§<br>§IN2§</p>'
      + ''.join('<div class="gc ag ag%d"><p class="num">§N%d§</p><h3>§HP§</h3><span class="ln"></span><p>§TX§</p></div>' % (i, i) for i in range(1, 5)))

s3 = ('<div class="pn"></div>' + DECO + head(3) + '<p class="intro">§IN1§<br>§IN2§</p>'
      + '<div class="ch" data-c="exec"></div><p class="bub">§E_BUB§</p>'
      + '<p class="hh k1">§HH§</p><p class="hh k2">§HH§</p>'
      + '<p class="big k1">§E_V1§</p><p class="big k2">§E_V2§</p>'
      + '<p class="st k1">§E_ST§</p><p class="st k2">§E_ST§</p><span class="dv"></span>'
      + '<p class="n3 r1">§N1§</p><h3 class="h3 r1">§HP§</h3><p class="p3 r1">§TX§</p>'
      + '<p class="n3 r2">§N2§</p><h3 class="h3 r2">§HP§</h3><p class="p3 r2">§TX§</p>')

def kvrow(top_v, top_t, v):
    return at('kv', top_v, '§%s§' % v) + at('kt', top_t, '§DS2§')

def mrow(top_i, top_t):
    return '<span class="mi" style="top:%gpx">%s</span>' % (top_i, I['minus']) + at('kt', top_t, '§DS§<br>§SMP§')

def prow(top_i, top_t):
    return '<span class="pl" style="top:%gpx">%s</span>' % (top_i, I['plane']) + at('kt', top_t, '§DS§<br>§SMP§')

s4 = (DECO + head(4)
      + '<div class="gc cd ca"><h2>§HH§</h2>' + I['star'] + '<p class="st">§DS§<br>§SMP§</p><span class="bar"></span>'
      + kvrow(172, 172.5, 'B_V1') + kvrow(270, 271.5, 'B_V2') + kvrow(375, 376.5, 'B_V3') + '</div>'
      + '<div class="gc cd cb"><h2>§HH§</h2>' + I['xc'] + '<p class="st">§DS§<br>§SMP§</p><span class="bar"></span>'
      + mrow(165, 166.5) + mrow(270, 271.5) + mrow(376, 377.5) + '</div>'
      + '<div class="gc cd cc"><h2>§HPU§</h2>' + I['okc'] + '<p class="st">§DS§<br>§SMP§</p><span class="bar"></span>'
      + prow(192, 190.5) + prow(310, 308.5) + prow(428, 426.5) + '</div>')

s5 = (DECO + head(5) + S5_LINE + '<p class="pq pq1">§PQ1§</p><p class="pq pq2">§PQ2§</p>'
      + '<span class="rl" style="top:375px"></span><span class="rl" style="top:514px"></span>')
for n, (tn, tt, a1, a2) in enumerate([(254, 258.5, 268, 316), (393, 397.5, 407, 455), (527, 531.5, 541, 589)], 1):
    s5 += at('num n5', tn, '§N%d§' % n) + at('t5', tt, '§IDT§<br>§SMP§')
    s5 += ai('q1', a1, 'arrowc', '§IDT§') + ai('q1', a2, 'arrowc', '§IDT§') + ai('q2', a1, 'arrowc', '§IDT§') + ai('q2', a2, 'arrowc', '§IDT§')

s6 = (DECO + head(6)
      + '<div class="tl to"><h3>§HHc§</h3><p class="v v1">§K_A1§</p><p class="t t1">§ITH§</p><span class="d"></span><p class="v v2">§K_A2§</p><p class="t t2">§ITH§</p></div>'
      + '<div class="tl tn"><h3>§HHc§</h3><p class="v v1">§K_B1§</p><p class="t t1">§ITH§</p><span class="d"></span><p class="v v2">§K_B2§</p><p class="t t2">§ITH§</p></div>'
      + '<div class="tl tg"><h3>§HHc§</h3>' + I['warnx'] + '<p class="v v1">§K_C§</p><p class="t t1">§ITH§</p></div>'
      + '<div class="tl tw"><h3>§HHc§</h3>' + I['okg'] + '<p class="v v1">§K_C§</p><p class="t t1">§ITH§</p><span class="d"></span></div>'
      + '<div class="ch" data-c="kpiBar"></div><div class="ch" data-c="kpiLine"></div><div class="ch" data-c="gauge1"></div>'
      + '<p class="gv">§K_C§</p><p class="gt">§ITH§</p>'
      + '<p class="lg"><span><i style="background:#151074"></i>§SR1§</span><span><i style="background:#241FAD"></i>§SR2§</span><span><i style="background:#EC6F2D"></i>§SR3§</span></p>'
      + '<h3 class="ch6">§HHc§</h3>')

s7 = (DECO + head(7) + '<p class="intro">§IN1§<br>§IN2§</p><div class="pn"></div>')
for r, cells in ((1, (('F_V1', 'up'), ('F_V2', 'up'))), (2, (('F_V3', 'down'), ('F_V4', 'up')))):
    for c, (v, icn) in enumerate(cells, 1):
        s7 += '<h3 class="fh r%d c%d">§HHc§</h3><p class="fv r%d c%d">§%s§</p>' % (r, c, r, c, v)
        s7 += I[icn].replace('class="ic fa"', 'class="ic fa %s r%d c%d"' % ('up' if icn == 'up' else 'dn', r, c))
s7 += '<span class="fd c1"></span><span class="fd c2"></span>'
s7 += ('<h2 class="hs">§HS1§<br>§SMP§</h2><p class="hp">§IN1§</p><div class="ch" data-c="fin"></div>'
       '<div class="call"><p class="cv">§F_CALL§</p><p class="ct">§IDTX§</p></div>')

s8 = (DECO + head(8) + '<div class="gc cd"></div>'
      + at('x hn', 219, '§HHc§', 'h3') + at('x vb', 266, '§O_V1§ <span>↑</span>') + '<p class="tx">§IYD§</p>'
      + '<span class="dv" style="top:337px"></span>'
      + at('x hr', 354, '§HHc§') + at('x x2 hr', 354, '§HHc§') + at('x vv', 391, '§O_V2§') + at('x x2 vv', 391, '§O_V3§')
      + '<span class="dv" style="top:443px"></span>' + at('x hk', 461, '§HHc§', 'h3')
      + '<div class="ch" data-c="opBar"></div><div class="ch" data-c="opLine"></div><div class="ch" data-c="gauge2"></div>'
      + '<div class="hb hb1"><span class="ib">' + I['warn'] + '</span><h3>§HHc§</h3></div>'
      + '<div class="hb hb2"><span class="ib">' + I['hand'] + '</span><h3>§HHc§</h3></div>'
      + '<span class="bl bl1"></span><span class="bl bl2"></span>'
      + ai('b1', 586, 'chev', '§IDT§') + ai('b1', 628, 'chev', '§SMP§') + ai('b2', 586, 'chev', '§IDT§') + ai('b2', 628, 'chev', '§SMP§')
      + '<p class="gv">§K_C§</p><p class="gt">§ITH§</p>')

s9 = (DECO + head(9) + '<div class="big"></div><h3 class="hn">§HHc§</h3>'
      + '<div class="tr" style="top:280px"><i style="inset-inline-start:0;width:339px;background:#82D273"></i></div>'
      + '<div class="tr" style="top:399px"><i style="inset-inline-start:269px;width:109px;background:#EC6F2D"></i></div>'
      + '<div class="tr" style="top:515px"><i style="inset-inline-start:159px;width:219px;background:#241FAD"></i></div>'
      + at('pv', 276, '§D_V1§').replace('class="pv"', 'class="pv" ') .replace('style="', 'style="color:#82D273;')
      + at('pv', 396, '§D_V2§').replace('style="', 'style="color:#EC6F2D;')
      + at('pv', 512, '§D_V3§').replace('style="', 'style="color:#151074;')
      + at('pt', 330, '§IDT§') + at('pt', 450, '§IDT§') + at('pt', 565, '§IDT§')
      + '<span class="dv" style="top:370px"></span><span class="dv" style="top:491px"></span>')
for i, (cls, v, pct) in enumerate((('b', 'D_T1', 'D_P1'), ('w', 'D_T2', 'D_P2'), ('w', 'D_T3', 'D_P3'), ('n', 'D_T4', 'D_P4')), 1):
    s9 += '<div class="tile %s t%d"><h3>§HHc§</h3><p class="v">§%s§</p><p class="t">§IDT§</p><p class="tab">§%s§</p></div>' % (cls, i, v, pct)

s10 = DECO + head(10)
for i, top in enumerate((190, 312, 434, 558), 1):
    s10 += '<div class="rw rl" style="top:%dpx"></div><div class="rw rr" style="top:%dpx"></div>' % (top, top)
    s10 += at('pill pg', top + 18, '§N%d§' % i) + at('pill pb', top + 18, '§N%d§' % i)
    s10 += at('rh g', top + 19, '§HHc§', 'h3') + at('rh b', top + 19, '§HHc§', 'h3')
    s10 += at('rt g', top + 52, '§IDT§<br>§SMP§') + at('rt b', top + 52, '§IDT§<br>§SMP§')
    s10 += '<span class="chv g" style="top:%dpx">%s</span><span class="chv b" style="top:%dpx">%s</span>' % (top + 42, I['chl'], top + 42, I['chr'])
s10 += ('<p class="ss">§RS§</p><span class="sb"></span>' + at('sv', 378, '§R_V1§') + at('st', 444, '§IDH§')
        + at('sv', 530, '§R_V2§') + at('st', 596, '§IDH§'))

s11 = (DECO + head(11) + '<p class="tb tb1">§HHc§</p><p class="tb tb2">§HHc§</p><p class="tb tb3">§HHc§</p>'
       + ''.join('<div class="band" style="top:%dpx"></div>' % t for t in (218, 360, 500))
       + '<span class="ul ul1"></span><span class="ul ul2"></span><span class="ul ul3"></span>')
for n, (tn, th, tt, a1, a2) in enumerate([(242, 237, 276.5, 261, 323), (378, 375, 412.5, 398, 460), (526, 522, 559.5, 545, 607)], 1):
    s11 += at('num n11', tn, '§N%d§' % n) + at('h11', th, '§HP§', 'h3') + at('t11', tt, '§IDT§<br>§SMP§')
    s11 += ai('', a1 - 12, 'arrowc', '§IDT§') + ai('', a2 - 12, 'arrowc', '§SMP§')
    s11 += '<span class="pb g" style="top:%dpx"><i></i></span><span class="pb o" style="top:%dpx"><i></i></span>' % (a1 - 4, a2 - 4)

s12 = DECO + head(12) + '<p class="intro">§IN1§<br>§IN2§</p>'
for i in range(1, 5):
    s12 += ('<div class="gc up fc f%d"><h3>§HP§</h3><p class="p1">§IDT§<br>§SMP§</p>' % i
            + ai('a1', 0, 'arrowc', '§IDT§').replace(' style="top:0px"', '') + ai('a2', 0, 'arrowc', '§SMP§').replace(' style="top:0px"', '') + '</div>')

s13 = (S13_BG + '<h1 class="qa">§QA§</h1><h2 class="qq">§QQ§</h2><p class="qt">§IN1§<br>§IN2§</p>'
       + '<div class="logo">' + LOGO + '<p>§LG1§<br>§LG2§</p></div><p class="qy"><span>§Q1§</span> <b>§YR§</b></p>')

s14 = (S14_BG + '<p class="co">§CO§</p><h1 class="ty">§TY1§<br><span>§TY2§</span></h1>'
       + '<span class="cic" style="top:325px">' + I['mail'] + '</span>' + at('ch', 317, '§EM§', 'h3') + at('cp', 351, '§IDT§')
       + '<span class="cic" style="top:455px">' + I['phone'] + '</span>' + at('ch', 448, '§CT§', 'h3') + at('cp', 483, '§IDT§')
       + '<span class="cic" style="top:592px">' + I['globe'] + '</span>' + at('ch', 579, '§WB§', 'h3') + at('cp', 614, '§IDT§')
       + '<p class="wt">§IDT§<br>§SMP§</p><div class="logo">' + LOGO + '<p>§LG1§<br>§LG2§</p></div>')

SLIDES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]


def nb(v):  # رقم داخل bdi للعربية
    return '<bdi dir="ltr">%s</bdi>' % v


NUMS = {'N1': '01', 'N2': '02', 'N3': '03', 'N4': '04', 'E_BUB': '+5.4%', 'E_V1': '$200M', 'E_V2': '300+',
        'B_V1': '7.3%', 'B_V2': '$5.3m', 'B_V3': '300+', 'K_A1': '125', 'K_A2': '17.6K', 'K_B1': '4,500', 'K_B2': '750K', 'K_C': '125',
        'F_V1': '$3.5B', 'F_V2': '$3.2M', 'F_V3': '$1.1M', 'F_V4': '$920k', 'F_CALL': '8.6%', 'O_V1': '72%', 'O_V2': '89%', 'O_V3': '72%',
        'D_V1': '876', 'D_V2': '25', 'D_V3': '185', 'D_T1': '876', 'D_T2': '180', 'D_T3': '55', 'D_T4': '1.3K',
        'D_P1': '64%', 'D_P2': '28%', 'D_P3': '7%', 'D_P4': '10%', 'R_V1': '3.5B$', 'R_V2': '300+'}

STR = {
    'en': dict(NUMS, **{
        'CO': 'YOUR COMPANY NAME HERE',
        'TT2': '<b>AGENDA</b> SLIDE', 'TT3': '<b>EXECUTIVE SUMMARY</b> SLIDE', 'TT4': '<b>QUARTERLY BUSINESS OVERVIEW</b> SLIDE',
        'TT5': '<b>STRATEGIC OBJECTIVES PROGRESS</b> SLIDE', 'TT6': '<b>KPI DASHBOARD</b> SLIDE', 'TT7': '<b>FINANCIAL RESULTS</b> SLIDE',
        'TT8': '<b>OPERATIONAL PERFORMANCE</b> SLIDE', 'TT9': '<b>DEPARTMENT PERFORMANCE</b> SLIDE', 'TT10': '<b>RISK AND ISSUES</b> SLIDE',
        'TT11': '<b>MANAGEMENT ACTIONS</b> SLIDE', 'TT12': '<b>NEXT QUARTER FOCUS</b> SLIDE',
        'CV1': 'QUARTERLY', 'CV2': 'MANAGEMENT', 'CV3': 'REVIEW', 'CVS': 'PRESENTATION TEMPLATE',
        'LG1': 'YOUR COMPANY', 'LG2': 'LOGO HERE', 'Q1': 'Q1', 'YR': 'YEAR',
        'IN1': 'Insert your desired text here. This is a sample text.', 'IN2': 'A brief statement about your topic.',
        'HP': 'Heading Placeholder', 'HPU': 'HEADING PLACEHOLDER', 'TX': 'Insert your desired text here. This is a sample text.',
        'HH': 'HEADING HERE', 'HHc': 'Heading Here', 'E_ST': 'Insert your desired statement here.',
        'DS': 'Insert your desired statement here.', 'DS2': 'Insert your desired statement here.', 'SMP': 'This is a sample text.',
        'PQ1': 'Q1 YEAR', 'PQ2': 'Q2 YEAR', 'IDT': 'Insert your desired text here.',
        'ITH': 'Insert text here', 'SR1': 'Series 1', 'SR2': 'Series 2', 'SR3': 'Series 3',
        'HS1': 'Insert your heading statement here.', 'IDTX': 'Insert desired text here.', 'IYD': 'Insert your desired text here.',
        'RS': 'Insert your desired statement here. This is a sample text.', 'IDH': 'Insert desired text here',
        'QA': 'Q&amp;A', 'QQ': 'DO YOU HAVE ANY QUESTIONS?',
        'TY1': 'Thank You', 'TY2': 'Connect With Us', 'EM': 'EMAIL', 'CT': 'CONTACT', 'WB': 'WEBSITE',
    }),
    'ar': dict({k: nb(v) for k, v in NUMS.items()}, **{
        'CO': 'اسم شركتك هنا',
        'TT2': 'شريحة <b>جدول الأعمال</b>', 'TT3': 'شريحة <b>الملخص التنفيذي</b>', 'TT4': 'شريحة <b>نظرة عامة على الأعمال الربعية</b>',
        'TT5': 'شريحة <b>تقدّم الأهداف الاستراتيجية</b>', 'TT6': 'شريحة <b>لوحة مؤشرات الأداء</b>', 'TT7': 'شريحة <b>النتائج المالية</b>',
        'TT8': 'شريحة <b>الأداء التشغيلي</b>', 'TT9': 'شريحة <b>أداء الإدارات</b>', 'TT10': 'شريحة <b>المخاطر والقضايا</b>',
        'TT11': 'شريحة <b>الإجراءات الإدارية</b>', 'TT12': 'شريحة <b>أولويات الربع القادم</b>',
        'CV1': 'المراجعة', 'CV2': 'الإدارية', 'CV3': 'الربعية', 'CVS': 'قالب عرض تقديمي',
        'LG1': 'شعار', 'LG2': 'شركتك هنا', 'Q1': 'الربع <bdi dir="ltr">1</bdi>', 'YR': 'للعام',
        'IN1': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'IN2': 'عبارة موجزة عن موضوعك.',
        'HP': 'عنوان نائب', 'HPU': 'عنوان نائب', 'TX': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'HH': 'العنوان هنا', 'HHc': 'العنوان هنا', 'E_ST': 'أدخل العبارة المطلوبة هنا.',
        'DS': 'أدخل العبارة المطلوبة هنا.', 'DS2': 'أدخل العبارة المطلوبة هنا.', 'SMP': 'هذا نص توضيحي.',
        'PQ1': 'الربع الأول للعام', 'PQ2': 'الربع الثاني للعام', 'IDT': 'أدخل النص المطلوب هنا.',
        'ITH': 'أدخل النص هنا', 'SR1': 'السلسلة <bdi dir="ltr">1</bdi>', 'SR2': 'السلسلة <bdi dir="ltr">2</bdi>', 'SR3': 'السلسلة <bdi dir="ltr">3</bdi>',
        'HS1': 'أدخل عبارة العنوان هنا.', 'IDTX': 'أدخل النص المطلوب هنا.', 'IYD': 'أدخل النص المطلوب هنا.',
        'RS': 'أدخل العبارة المطلوبة هنا. هذا نص توضيحي.', 'IDH': 'أدخل النص المطلوب هنا',
        'QA': 'س&amp;ج', 'QQ': 'هل لديكم أي أسئلة؟',
        'TY1': 'شكرًا لكم', 'TY2': 'تواصل معنا', 'EM': 'البريد الإلكتروني', 'CT': 'الاتصال', 'WB': 'الموقع الإلكتروني',
    }),
}

# ---------------- بيانات الرسوم ----------------
S1V, S2V, S3V = [4.3, 2.5, 3.5, 4.5], [2.4, 4.4, 1.8, 2.8], [2, 2, 3, 5]
M = {'en': ['M1', 'M2', 'M3', 'M4'], 'ar': ['الشهر 1', 'الشهر 2', 'الشهر 3', 'الشهر 4']}
Q = {'en': ['Q1 YEAR', 'Q2 YEAR', 'Q3 YEAR', 'Q4 YEAR'], 'ar': ['الربع 1', 'الربع 2', 'الربع 3', 'الربع 4']}
SN = {'en': ['Series 1', 'Series 2', 'Series 3'], 'ar': ['السلسلة 1', 'السلسلة 2', 'السلسلة 3']}


def charts(lang):
    m, q, sn = M[lang], Q[lang], SN[lang]
    return {
        'exec': {'t': 'line', 'ticks': [0, 2, 4, 6], 'y0': 559, 'y1': 339, 'gx': [68, 605], 'ax': 48, 'cx': [135, 269, 403, 537], 'cy': 582, 'cats': m,
                 'grid': '#D5E0E8', 'mr': 6.5, 'lw': 3,
                 'series': [{'n': sn[1], 'f': '#C3D4E0', 'v': S1V}, {'n': sn[0], 'f': '#2A22A8', 'v': S2V}]},
        'kpiBar': {'t': 'col', 'ticks': [0, 2, 4, 6], 'y0': 369, 'y1': 214, 'gx': [678, 1238], 'ax': 666, 'cx': [757, 895, 1032, 1169], 'cy': 392, 'cats': q,
                   'grid': '#D9D9D9', 'bar': 24, 'off': 30.5,
                   'series': [{'n': sn[0], 'f': '#151074', 'v': S1V}, {'n': sn[1], 'f': '#241FAD', 'v': S2V}, {'n': sn[2], 'f': '#EC6F2D', 'v': S3V}]},
        'kpiLine': {'t': 'line', 'ticks': [0, 2, 4, 6], 'y0': 643, 'y1': 498, 'gx': [678, 1238], 'ax': 666, 'cx': [757, 895, 1032, 1169], 'cy': 666, 'cats': m,
                    'grid': '#D9D9D9', 'mr': 6.5, 'lw': 3,
                    'series': [{'n': sn[0], 'f': '#151074', 'v': S1V}, {'n': sn[1], 'f': '#241FAD', 'v': S2V}]},
        'fin': {'t': 'stack', 'ticks': [0, 4, 8, 12, 16], 'y0': 620, 'y1': 354, 'gx': [668, 1268], 'ax': 650, 'cx': [748, 896, 1045, 1193], 'cy': 643, 'cats': m,
                'grid': '#D9D9D9', 'bar': 77,
                'series': [{'n': sn[0], 'f': '#151074', 'v': S1V}, {'n': sn[1], 'f': '#EC6F2D', 'v': S2V}, {'n': sn[2], 'f': '#C3D4E0', 'v': S3V}]},
        'opBar': {'t': 'col', 'ticks': [0, 2, 4, 6], 'y0': 639, 'y1': 507, 'gx': [82, 383], 'ax': 64, 'cx': [121, 195, 270, 345], 'cy': 662, 'cats': m,
                  'grid': '#D9D9D9', 'bar': 21, 'off': 21,
                  'series': [{'n': sn[0], 'f': '#151074', 'v': S1V}, {'n': sn[1], 'f': '#241FAD', 'v': S2V}]},
        'opLine': {'t': 'line', 'ticks': [0, 2, 4, 6], 'y0': 493, 'y1': 294, 'gx': [464, 802], 'ax': 445, 'cx': [506, 591, 675, 759], 'cy': 517, 'cats': m,
                   'grid': '#D9D9D9', 'mr': 6.5, 'lw': 3,
                   'series': [{'n': sn[0], 'f': '#151074', 'v': S1V}, {'n': sn[1], 'f': '#241FAD', 'v': S2V}]},
        'gauge1': {'t': 'gauge', 'pct': 57, 'cx': 446, 'cy': 645, 'r': 125, 'ir': 90, 'fill': '#82D273', 'bg': '#FFFFFF', 'needle': '#151074', 'n0': 72, 'n1': 138},
        'gauge2': {'t': 'gauge', 'pct': 56, 'cx': 1037, 'cy': 496, 'r': 179, 'ir': 130, 'fill': '#82D273', 'bg': '#F0F0F0', 'needle': '#151074', 'n0': 106, 'n1': 192},
    }


JSON_BLOCKS = {'chart-data': {'ar': charts('ar'), 'en': charts('en')}}

EXTRA_SCRIPT = r"""  // ----- الرسوم: كل حاوية .ch[data-c] تُرسم من كتلة chart-data بإحداثيات الإطار؛ X() يعكس للعربية -----
  var NS = 'http://www.w3.org/2000/svg', CD = JSON.parse(document.getElementById('chart-data').textContent);
  function E(tag, a, p) { var e = document.createElementNS(NS, tag); for (var k in a) if (a[k] != null) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function X(x) { return RTL ? 1280 - x : x; }
  Array.prototype.forEach.call(document.querySelectorAll('.ch[data-c]'), function (host) {
    var c = CD[host.getAttribute('data-c')]; if (!c) return;
    var s = E('svg', { viewBox: '0 0 1280 720', width: 1280, height: 720, 'aria-hidden': 'true' }, host);
    if (c.t === 'gauge') {
      var a = Math.PI * (1 - c.pct / 100);
      function PX(an, r) { return X(c.cx + r * Math.cos(an)); } function PY(an, r) { return c.cy - r * Math.sin(an); }
      function band(a0, a1, f) { var sw = RTL ? 0 : 1, big = 0;
        E('path', { d: 'M' + PX(a0, c.r) + ',' + PY(a0, c.r) + ' A' + c.r + ',' + c.r + ' 0 ' + big + ' ' + sw + ' ' + PX(a1, c.r) + ',' + PY(a1, c.r)
          + ' L' + PX(a1, c.ir) + ',' + PY(a1, c.ir) + ' A' + c.ir + ',' + c.ir + ' 0 ' + big + ' ' + (1 - sw) + ' ' + PX(a0, c.ir) + ',' + PY(a0, c.ir) + ' Z', fill: f }, s); }
      band(Math.PI, 0, c.bg); band(Math.PI, a, c.fill);
      E('line', { x1: PX(a, c.n0), y1: PY(a, c.n0), x2: PX(a, c.n1), y2: PY(a, c.n1), stroke: c.needle, 'stroke-width': 1.5 }, s);
      return;
    }
    var t0 = c.ticks[0], t1 = c.ticks[c.ticks.length - 1];
    function Y(v) { return c.y0 - (v - t0) / (t1 - t0) * (c.y0 - c.y1); }
    function T(x, y, str) { var t = E('text', { x: X(x), y: y, 'text-anchor': 'middle', 'dominant-baseline': 'central', 'font-size': 15, fill: '#404040' }, s); t.textContent = str; }
    c.ticks.forEach(function (v) { var y = Y(v); E('line', { x1: X(c.gx[0]), y1: y, x2: X(c.gx[1]), y2: y, stroke: c.grid, 'stroke-width': 1 }, s); T(c.ax, y, String(v)); });
    c.cats.forEach(function (lb, i) { T(c.cx[i], c.cy, lb); });
    if (c.t === 'col') {
      var n = c.series.length;
      c.series.forEach(function (sr, j) { sr.v.forEach(function (v, i) { var cx = c.cx[i] + (j - (n - 1) / 2) * c.off, y = Y(v);
        E('rect', { x: X(cx) - c.bar / 2, y: y, width: c.bar, height: Y(t0) - y, fill: sr.f }, s); }); });
    } else if (c.t === 'stack') {
      c.cats.forEach(function (_, i) { var acc = t0;
        c.series.forEach(function (sr) { var y1 = Y(acc), y2 = Y(acc + sr.v[i]); E('rect', { x: X(c.cx[i]) - c.bar / 2, y: y2, width: c.bar, height: y1 - y2, fill: sr.f }, s); acc += sr.v[i]; }); });
    } else if (c.t === 'line') {
      c.series.forEach(function (sr) {
        E('polyline', { points: sr.v.map(function (v, i) { return X(c.cx[i]) + ',' + Y(v); }).join(' '), fill: 'none', stroke: sr.f, 'stroke-width': c.lw, 'stroke-linejoin': 'round' }, s);
        sr.v.forEach(function (v, i) { E('circle', { cx: X(c.cx[i]), cy: Y(v), r: c.mr, fill: sr.f }, s); }); });
    }
  });"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '📊',
    'name': 'المراجعة الإدارية الربعية', 'nameEn': 'Quarterly Management Review',
    'description': 'أربع عشرة شريحة: غلاف، جدول أعمال، ملخص، مؤشرات، نتائج مالية، أداء، مخاطر، إجراءات، أولويات، أسئلة وختام',
    'descriptionEn': '14 slides: cover, agenda, summary, KPIs, financials, performance, risks, actions, focus, Q&A, thanks',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'الملخص التنفيذي (رسم خطي)', 'titleEn': 'Executive Summary (line chart)', 'needsData': True},
        {'title': 'نظرة عامة على الأعمال الربعية', 'titleEn': 'Quarterly Business Overview', 'needsData': True},
        {'title': 'تقدّم الأهداف الاستراتيجية', 'titleEn': 'Strategic Objectives Progress'},
        {'title': 'لوحة مؤشرات الأداء (رسوم)', 'titleEn': 'KPI Dashboard (charts)', 'needsData': True},
        {'title': 'النتائج المالية (أعمدة مكدّسة)', 'titleEn': 'Financial Results (stacked bars)', 'needsData': True},
        {'title': 'الأداء التشغيلي (رسوم ومقياس)', 'titleEn': 'Operational Performance (charts & gauge)', 'needsData': True},
        {'title': 'أداء الإدارات', 'titleEn': 'Department Performance', 'needsData': True},
        {'title': 'المخاطر والقضايا', 'titleEn': 'Risk and Issues', 'needsData': True},
        {'title': 'الإجراءات الإدارية', 'titleEn': 'Management Actions'},
        {'title': 'أولويات الربع القادم', 'titleEn': 'Next Quarter Focus'},
        {'title': 'الأسئلة والأجوبة', 'titleEn': 'Q&A'},
        {'title': 'الشكر والتواصل', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ أرقام الرسوم (الخطية والأعمدة والمكدّسة ونسب المقياسين) في كتلة JSON بالمعرّف chart-data.',
}
