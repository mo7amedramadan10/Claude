# -*- coding: utf-8 -*-
# نموذج «تحليل إخفاق المشروع» (Post-mortem): ثلاث عشرة شريحة بهوية حمراء/صفراء على خلفية كريمية،
# بزوايا حمراء مائلة متدرّجة (SVG)، وصورتين فوتوغرافيتين بالأبيض والأسود.
KEY = 'sl-failed-project-post-mortem'
TITLE = {'ar': 'تحليل إخفاق المشروع', 'en': 'Failed Project Post-mortem'}
COMMENT = 'نموذج «تحليل إخفاق المشروع»: غلاف بشكل أحمر مائل، خلفية المشروع، الأهداف، ما حدث فعلًا، مواضع الانحراف، الخط الزمني، عوامل الإخفاق، تحليل الأسباب الجذرية، الأثر، إشارات التحذير، الدروس، الإجراءات التصحيحية، والختام. الأشكال الحمراء الزاوية مثلثات SVG بتدرّجات تنعكس في العربية.'
VARS = ('--ink: #2C3537; --body: #595959; --accent: #E71E24; --red: #E71E24; --red-d: #8C1014; --yellow: #FDDB3B;'
        ' --gold: #E9B90B; --cream: #FFF9F1; --pink: #F7B6B1; --dash: #A6A6A6; --bg: #FFFFFF;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  /* عناصر مشتركة */
  .pan { position: absolute; background: var(--cream); }
  .h1 { position: absolute; top: 59px; inset-inline-start: 83px; margin: 0; font-size: 60px; line-height: 68px; font-weight: 700; letter-spacing: -1.6px; color: var(--ink); }
  html[lang="ar"] .h1 { letter-spacing: 0; font-weight: 800; line-height: 76px; }
  .sub { position: absolute; top: 150px; inset-inline-start: 83px; margin: 0; font-size: 20px; line-height: 28px; color: var(--body); }
  .tx { margin: 0; font-size: 18px; line-height: 25.5px; color: var(--body); }
  .lead { position: absolute; margin: 0; font-size: 20px; line-height: 29px; color: var(--body); }
  .ab { position: absolute; }
  .ttl-b { margin: 0 0 8px; font-size: 25px; line-height: 32px; font-weight: 700; color: var(--ink); letter-spacing: -.4px; }
  html[lang="ar"] .ttl-b, html[lang="ar"] .h1 { letter-spacing: 0; }
  .ic { position: absolute; display: block; }
  .ic svg { width: 100%; height: 100%; }
  .vd { position: absolute; width: 0; border-inline-start: 1.5px dashed var(--dash); }
  .hd { position: absolute; height: 0; border-top: 1.5px dashed var(--dash); }
  .badge { position: absolute; display: grid; place-items: center; background: var(--yellow); color: var(--red); font-weight: 700; font-size: 22px; margin: 0; }
  /* الزوايا الحمراء: مثلث قائم أعلى جهة النهاية، يُقلب رأسيًا للزاوية السفلية ويُعكس في العربية */
  .cor { position: absolute; inset-inline-end: 0; }
  .cor.bot { transform: scaleY(-1); }
  html[dir="rtl"] .cor { transform: scaleX(-1); }
  html[dir="rtl"] .cor.bot { transform: scale(-1, -1); }
  /* الشعار */
  .logo { position: absolute; top: 82px; display: flex; gap: 20px; align-items: center; color: #111; }
  .logo svg { width: 42px; height: 48px; flex: none; }
  .logo p { margin: 0; font-size: 16px; line-height: 23px; letter-spacing: 2.4px; text-transform: uppercase; }
  html[lang="ar"] .logo p { letter-spacing: 0; font-size: 17px; }
  mark { background: none; color: inherit; }

  /* 1 الغلاف */
  .s1 { background: linear-gradient(135deg, #FFFFFF 0%, #FFFCF8 30%, #FFF8EF 55%, #FFFFFF 100%); }
  html[dir="rtl"] .s1 { background: linear-gradient(225deg, #FFFFFF 0%, #FFFCF8 30%, #FFF8EF 55%, #FFFFFF 100%); }
  .s1 .logo { inset-inline-start: 86px; }
  .s1 .big { position: absolute; top: 262px; inset-inline-start: 80px; margin: 0; font-size: 104px; line-height: 106px; font-weight: 700; letter-spacing: -5.5px; color: var(--ink); }
  html[lang="ar"] .s1 .big { font-size: 104px; line-height: 128px; letter-spacing: 0; font-weight: 800; top: 238px; }
  .s1 .big mark { background: linear-gradient(transparent 31%, var(--yellow) 31%, var(--yellow) 101%, transparent 101%); padding-inline: 18px 2px; margin-inline-start: -18px; }
  html[lang="ar"] .s1 .big mark { background: linear-gradient(transparent 34%, var(--yellow) 34%, var(--yellow) 86%, transparent 86%); padding-inline: 12px; margin-inline-start: -12px; }
  .s1 .kick { position: absolute; top: 522px; inset-inline-start: 80px; margin: 0; font-size: 40px; line-height: 50px; font-weight: 400; letter-spacing: 6.6px; color: var(--ink); }
  html[lang="ar"] .s1 .kick { letter-spacing: 0; word-spacing: 8px; font-size: 40px; }
  .s1 .ptl { position: absolute; top: 628px; inset-inline-start: 82px; display: flex; align-items: center; gap: 20px; margin: 0; font-size: 20px; font-weight: 700; color: var(--ink); }
  .s1 .ptl::before { content: ""; width: 35px; height: 2px; background: var(--ink); }

  /* 2 خلفية المشروع */
  .s2 .pan { top: 0; inset-inline-start: 575px; width: 705px; height: 720px; }
  .s2 .h1 { width: 470px; }
  .s2 .sub { top: 229px; }
  .s2 .star { top: 448px; inset-inline-start: 81px; width: 70px; height: 70px; color: var(--red); }
  .s2 .lead { top: 543px; inset-inline-start: 87px; width: 385px; }
  .s2 .it { position: absolute; inset-inline-start: 648px; width: 300px; }
  .s2 .it h2 { margin: 0 0 9px; font-size: 25px; line-height: 32px; font-weight: 700; color: #000; }
  .s2 .it1 { top: 82px; } .s2 .it2 { top: 305px; }
  .s2 .b1 { top: 84px; inset-inline-start: 1029px; width: 185px; height: 47px; }
  .s2 .b2 { top: 312px; inset-inline-start: 1032px; width: 185px; height: 47px; }
  .s2 .hd { top: 255px; inset-inline-start: 640px; width: 598px; }
  .s2 .bud { position: absolute; top: 493px; inset-inline-start: 560px; width: 670px; height: 194px; background: var(--red); }
  .s2 .bud .yb { position: absolute; top: 0; inset-inline-start: 63px; width: 197px; height: 167px; background: var(--yellow); display: grid; place-items: center; padding-top: 50px; margin: 0; font-size: 46px; font-weight: 700; color: var(--ink); letter-spacing: -1px; }
  .s2 .bud .bt { position: absolute; top: 22px; inset-inline-start: 300px; width: 300px; }
  .s2 .bud h2 { margin: 0 0 9px; font-size: 26px; line-height: 34px; font-weight: 400; color: #fff; }
  .s2 .bud .tx { color: rgb(255 255 255 / .86); }

  /* 3 الأهداف ومعايير النجاح */
  .s3 .pan { top: 0; inset-inline-start: 0; width: 1280px; height: 425px; }
  .s3 .ln { position: absolute; top: 229px; height: 4px; }
  .s3 .ln1 { inset-inline-start: 73px; width: 346px; background: var(--red); }
  .s3 .ln2 { inset-inline-start: 520px; width: 687px; background: var(--ink); }
  .s3 .t1 { position: absolute; top: 254px; inset-inline-start: 83px; width: 300px; }
  .s3 .t2 { position: absolute; top: 254px; inset-inline-start: 529px; width: 650px; }
  .s3 .rb { position: absolute; top: 360px; inset-inline-start: 73px; width: 347px; height: 340px; background: var(--red); }
  .s3 .kp { position: absolute; top: 455px; width: 300px; }
  .s3 .kp .v { margin: 0 0 18px; font-size: 82px; line-height: 104px; font-weight: 700; letter-spacing: -3px; color: var(--red); }
  .s3 .kp .tx { width: 290px; }
  .s3 .k1 { inset-inline-start: 121px; width: 250px; } .s3 .k1 .v { color: var(--yellow); } .s3 .k1 .ttl-b { color: #fff; } .s3 .k1 .tx { color: #fff; width: 240px; }
  .s3 .k2 { inset-inline-start: 529px; } .s3 .k3 { inset-inline-start: 895px; }

  /* 4 ما الذي حدث فعلًا */
  .s4 .pan { top: 232px; inset-inline-start: 0; width: 1280px; height: 488px; }
  .s4 .ln { position: absolute; top: 230px; height: 4px; width: 346px; }
  .s4 .ln1 { inset-inline-start: 73px; background: var(--red); } .s4 .ln2 { inset-inline-start: 466px; background: var(--red); } .s4 .ln3 { inset-inline-start: 859px; background: var(--yellow); }
  .s4 .vd { top: 295px; height: 282px; } .s4 .vd1 { inset-inline-start: 443px; } .s4 .vd2 { inset-inline-start: 836px; }
  .s4 .col { position: absolute; top: 298px; width: 300px; }
  .s4 .c1 { inset-inline-start: 72px; } .s4 .c2 { inset-inline-start: 497px; } .s4 .c3 { inset-inline-start: 893px; }
  .s4 .dl { display: flex; align-items: center; gap: 6px; margin: 0; font-size: 24px; line-height: 34px; font-weight: 700; color: var(--ink); }
  .s4 .dl svg { width: 21px; height: 21px; color: var(--red); }
  .s4 .c3 .dl svg { color: var(--gold); }
  .s4 .v { margin: 2px 0 20px; font-size: 90px; line-height: 104px; font-weight: 700; letter-spacing: -3px; color: var(--red); }
  .s4 .c3 .v { color: var(--gold); }

  /* 5 أين انحرف المشروع */
  .s5 .pan { top: 369px; inset-inline-start: 0; width: 1280px; height: 351px; }
  .s5 .ph { position: absolute; top: 0; inset-inline-start: 694px; width: 586px; height: 369px; object-fit: cover; }
  .s5 .h1 { width: 580px; }
  .s5 .lead { top: 245px; inset-inline-start: 83px; width: 490px; }
  .s5 .rb { position: absolute; top: 332px; inset-inline-start: 655px; width: 305px; height: 366px; background: var(--red); }
  .s5 .vd { top: 465px; inset-inline-start: 349px; height: 183px; }
  .s5 .it { position: absolute; top: 427px; width: 200px; }
  .s5 .it .ttl-b { width: 170px; }
  .s5 .it .ic { position: static; width: 46px; height: 46px; margin-bottom: 38px; color: var(--pink); }
  .s5 .i1 { inset-inline-start: 87px; } .s5 .i2 { inset-inline-start: 388px; } .s5 .i3 { inset-inline-start: 698px; } .s5 .i4 { inset-inline-start: 1004px; }
  .s5 .i3 .ic { color: var(--yellow); } .s5 .i3 .ttl-b, .s5 .i3 .tx { color: #fff; }

  /* 6 الخط الزمني */
  .s6 .pan { top: 270px; inset-inline-start: 0; width: 1280px; height: 355px; }
  .s6 .tl { position: absolute; top: 266px; inset-inline-start: 82px; width: 946px; height: 4px; background: var(--red); }
  .s6 .tld { position: absolute; top: 266px; inset-inline-start: 1028px; width: 172px; height: 4px; background: repeating-linear-gradient(90deg, var(--red) 0 15px, transparent 15px 24px); }
  .s6 .st { position: absolute; top: 250px; width: 36px; height: 36px; color: #000; background: var(--bg); }
  .s6 .ev { position: absolute; top: 313px; width: 210px; }
  .s6 .ev .badge { position: static; display: inline-grid; min-width: 69px; padding: 0 10px; height: 38px; font-size: 18px; }
  .s6 .ev h2 { width: 165px; margin: 40px 0 15px; margin-inline-start: 10px; font-size: 25px; line-height: 32px; font-weight: 700; color: #000; }
  .s6 .ev .tx { margin-inline-start: 10px; width: 200px; }
  .s6 .e1 { inset-inline-start: 63px; } .s6 .e2 { inset-inline-start: 372px; } .s6 .e3 { inset-inline-start: 682px; } .s6 .e4 { inset-inline-start: 991px; }
  .s6 .ft { position: absolute; top: 625px; inset-inline-start: 0; width: 1280px; height: 95px; background: var(--red); }
  .s6 .ft .ic { top: 30px; inset-inline-start: 64px; width: 48px; height: 40px; color: var(--yellow); }
  .s6 .ft .tx { position: absolute; top: 22px; inset-inline-start: 136px; width: 1040px; color: #fff; }

  /* 7 عوامل الإخفاق */
  .s7 .pan { top: 0; inset-inline-start: 0; width: 492px; height: 720px; }
  .s7 .h1 { width: 380px; }
  .s7 .sub { top: 225px; }
  .s7 .dia { top: 376px; inset-inline-start: 80px; width: 52px; height: 52px; color: var(--yellow); }
  .s7 .big { position: absolute; top: 452px; inset-inline-start: 83px; width: 340px; margin: 0; font-size: 29.5px; line-height: 38.6px; font-weight: 400; color: var(--body); }
  html[lang="ar"] .s7 .big { font-weight: 400; font-size: 29px; line-height: 44px; }
  .s7 .row { position: absolute; inset-inline-start: 558px; width: 660px; height: 180px; }
  .s7 .r1 { top: 0; } .s7 .r2 { top: 180px; } .s7 .r3 { top: 360px; } .s7 .r4 { top: 540px; }
  .s7 .num { position: absolute; top: 38px; inset-inline-start: 0; margin: 0; font-size: 88px; line-height: 104px; font-weight: 700; letter-spacing: -3px; color: var(--ink); }
  .s7 .bd { position: absolute; top: 48px; inset-inline-start: 121px; width: 390px; }
  .s7 .bd .ttl-b { margin-bottom: 6px; }
  .s7 .chv { top: 55px; inset-inline-start: 572px; width: 75px; height: 70px; }
  .s7 .hd { top: 180px; inset-inline-start: -18px; width: 675px; }

  /* 8 تحليل الأسباب الجذرية */
  .s8 .pan { top: 351px; inset-inline-start: 511px; width: 769px; height: 369px; }
  .s8 .ph { position: absolute; top: 0; inset-inline-start: 511px; width: 769px; height: 351px; object-fit: cover; }
  .s8 .rb { position: absolute; top: 55px; inset-inline-start: 34px; width: 519px; height: 276px; background: var(--red); }
  .s8 .rb .ic { top: 40px; inset-inline-start: 46px; width: 48px; height: 40px; color: var(--yellow); }
  .s8 .rb .bt { position: absolute; top: 113px; inset-inline-start: 49px; width: 418px; }
  .s8 .rb .ttl-b, .s8 .rb .tx { color: #fff; }
  .s8 .rb .ttl-b { margin-bottom: 5px; }
  .s8 .sub { top: 440px; }
  .s8 .h1 { top: 494px; width: 420px; }
  .s8 .vd { top: 395px; inset-inline-start: 891px; height: 283px; }
  .s8 .it { position: absolute; top: 434px; width: 300px; }
  .s8 .it .ic { position: static; width: 52px; height: 52px; margin-bottom: 30px; color: var(--pink); }
  .s8 .i1 { inset-inline-start: 563px; } .s8 .i2 { inset-inline-start: 952px; }
  .s8 .i2 .ic { width: 46px; height: 46px; margin-bottom: 36px; }

  /* 9 أثر الإخفاق */
  .s9 .pan { top: 218px; inset-inline-start: 0; width: 1280px; height: 502px; }
  .s9 .vd { top: 272px; height: 401px; } .s9 .vd1 { inset-inline-start: 431px; } .s9 .vd2 { inset-inline-start: 864px; }
  .s9 .hd { top: 473px; inset-inline-start: 55px; width: 1172px; }
  .s9 .cell { position: absolute; width: 330px; }
  .s9 .r1 { top: 275px; } .s9 .r2 { top: 519px; }
  .s9 .x1 { inset-inline-start: 83px; } .s9 .x2 { inset-inline-start: 515px; } .s9 .x3 { inset-inline-start: 947px; }
  .s9 .top { display: flex; align-items: center; gap: 28px; height: 78px; }
  .s9 .v { flex: none; white-space: nowrap; margin: 0; font-size: 66px; line-height: 78px; font-weight: 700; letter-spacing: -2.5px; color: var(--red); }
  .s9 .bg { flex: none; display: flex; align-items: center; justify-content: center; gap: 4px; width: 87px; height: 36px; background: var(--yellow); margin: 0; font-size: 18px; font-weight: 700; color: var(--ink); letter-spacing: -.5px; }
  .s9 .bg svg { width: 15px; height: 15px; color: var(--red); }
  .s9 .cell .ttl-b { margin: 2px 0 8px; }

  /* 10 إشارات التحذير */
  .s10 .pan { top: 343px; inset-inline-start: 0; width: 1280px; height: 377px; }
  .s10 .lead { top: 219px; inset-inline-start: 83px; width: 490px; }
  .s10 .ws { position: absolute; width: 490px; height: 140px; }
  .s10 .w1 { top: 381px; inset-inline-start: 80px; } .s10 .w2 { top: 381px; inset-inline-start: 712px; }
  .s10 .w3 { top: 556px; inset-inline-start: 80px; } .s10 .w4 { top: 556px; inset-inline-start: 712px; }
  .s10 .ws .ic { top: 6px; inset-inline-start: 2px; width: 22px; height: 22px; color: var(--red); }
  .s10 .ws .bt { position: absolute; top: 0; inset-inline-start: 38px; width: 300px; }
  .s10 .ws .ttl-b { font-size: 23px; line-height: 29px; margin-bottom: 11px; }
  .s10 .ws .badge { top: 0; inset-inline-start: 356px; width: 130px; height: 36px; font-size: 18px; color: var(--ink); }

  /* 11 الدروس المستفادة */
  .s11 .pan { top: 250px; inset-inline-start: 0; width: 1280px; height: 470px; }
  .s11 .rb { position: absolute; top: 185px; inset-inline-start: 718px; width: 514px; height: 535px; background: var(--red); }
  .s11 .rb .ic { top: 77px; inset-inline-start: 50px; width: 74px; height: 62px; color: var(--yellow); }
  .s11 .rb .q { position: absolute; top: 184px; inset-inline-start: 53px; width: 372px; margin: 0; font-size: 46px; line-height: 63px; font-weight: 400; color: #fff; }
  html[lang="ar"] .s11 .rb .q { font-weight: 400; font-size: 44px; line-height: 70px; }
  .s11 .ls { position: absolute; inset-inline-start: 72px; width: 600px; height: 150px; }
  .s11 .l1 { top: 296px; } .s11 .l2 { top: 446px; } .s11 .l3 { top: 596px; }
  .s11 .ls .n { position: absolute; top: 4px; inset-inline-start: 22px; margin: 0; font-size: 31px; line-height: 40px; font-weight: 700; color: var(--red); }
  .s11 .ls .bt { position: absolute; top: 0; inset-inline-start: 82px; width: 400px; }
  .s11 .ls h2 { margin: 0 0 4px; font-size: 20px; line-height: 27px; font-weight: 700; color: var(--ink); letter-spacing: .2px; }
  .s11 .ls .tx { line-height: 23px; }
  .s11 .hd { inset-inline-start: 72px; width: 600px; } .s11 .hd1 { top: 411px; } .s11 .hd2 { top: 562px; }

  /* 12 الإجراءات التصحيحية */
  .s12 .pan { top: 0; inset-inline-start: 0; width: 1280px; height: 318px; }
  .s12 table { position: absolute; top: 235px; inset-inline-start: 73px; width: 1147px; border-collapse: collapse; font-size: 18px; }
  .s12 th { height: 80px; background: var(--red); color: #fff; font-size: 22px; font-weight: 700; text-align: start; padding: 0 20px; }
  .s12 td { height: 70px; padding: 0 20px; color: var(--body); border-bottom: 1.5px solid #D9D9D9; background: #fff; }
  .s12 td:first-child { font-weight: 700; color: var(--ink); }
  .s12 .c1 { width: 440px; } .s12 .c2 { width: 403px; }

  /* 13 الختام */
  .s13 .logo { inset-inline-start: 100px; }
  .s13 .q { position: absolute; top: 254px; inset-inline-start: 110px; width: 920px; margin: 0; font-size: 74px; line-height: 96px; font-weight: 400; letter-spacing: -1.5px; color: var(--ink); }
  html[lang="ar"] .s13 .q { font-weight: 400; font-size: 68px; line-height: 104px; letter-spacing: 0; top: 240px; width: 880px; }
  .s13 .q mark { background: linear-gradient(transparent 8%, var(--yellow) 8%, var(--yellow) 90%, transparent 90%); padding-inline: 8px; margin-inline: -8px; -webkit-box-decoration-break: clone; box-decoration-break: clone; }
  .s13 .ct { position: absolute; top: 630px; display: flex; align-items: center; gap: 20px; margin: 0; font-size: 20px; color: var(--ink); }
  .s13 .ct::before { content: ""; width: 35px; height: 2px; background: var(--red); }
  .s13 .ct1 { inset-inline-start: 133px; } .s13 .ct2 { inset-inline-start: 515px; }"""

ICONS = {
    # شعار عام محايد: حلقة مربعة مدوّرة
    'logo': '<svg viewBox="0 0 42 48" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M8 4c9-3 20-3 28 1 5 3 5 12 4 22-1 9-3 16-9 18-8 2-18 2-25-1C1 41 1 31 2 22 3 13 3 6 8 4zm4 6c-3 1-4 6-4 13s0 13 3 15c5 2 12 2 17 1 4-1 5-7 5-13s0-12-3-14c-5-3-13-3-18-2z"/></svg>',
    'star': '<svg viewBox="0 0 70 70" aria-hidden="true"><path fill="currentColor" d="M35 0c1.4 20 5 31.6 35 35-30 3.4-33.6 15-35 35-1.4-20-5-31.6-35-35 30-3.4 33.6-15 35-35z"/></svg>',
    'diamond': '<svg viewBox="0 0 52 52" aria-hidden="true"><path fill="currentColor" d="M26 2c2 3 3 6 6 9s8 8 15 13c1.5 1 1.5 3 0 4-7 5-12 10-15 13s-4 6-6 9c-1 1.4-2.6 1.4-3.6 0-2-3-3-6-6-9S8.6 33 2 28c-1.5-1-1.5-3 0-4 6.6-5 11.4-10 14.4-13s4-6 6-9c1-1.4 2.6-1.4 3.6 0z"/></svg>',
    'blob1': '<svg viewBox="0 0 46 46" aria-hidden="true"><path fill="currentColor" d="M30 2c8-2 14 4 14 13 0 6-2 13-6 19-4 7-10 11-18 11C10 45 2 41 1 34c-1-6 3-9 7-10-5-3-6-9-2-13 3-3 8-3 12 0 1-5 6-8 12-9z"/></svg>',
    'blob2': '<svg viewBox="0 0 46 46" aria-hidden="true"><path fill="currentColor" d="M36 2c6 1 9 7 8 14-1 8-6 15-13 21-7 6-15 8-22 7-6-1-9-6-8-11 1-6 7-10 14-12 7-2 11-5 13-10 2-6 3-10 8-9z"/></svg>',
    'swirl': '<svg viewBox="0 0 48 40" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="7.4" stroke-linecap="round" stroke-linejoin="round" d="M5 30C10 22 16 11 15 6c-1-4-7-1-8 7-1 9-1 20 5 21 5 1 9-5 13-9 4-4 9-12 14-10 5 2 0 10-9 11-3 6 3 10 9 7 2-1 4-3 5-4"/></svg>',
    'dd': '<svg viewBox="0 0 20 20" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="3.6" stroke-linejoin="miter" d="M2 2.5l8 7 8-7M2 10l8 7 8-7"/></svg>',
    'du': '<svg viewBox="0 0 20 20" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="3.6" stroke-linejoin="miter" d="M2 10l8-7 8 7M2 17.5l8-7 8 7"/></svg>',
    'ast': '<svg viewBox="0 0 36 36" aria-hidden="true"><g stroke="currentColor" stroke-width="6.5"><path d="M18 1v34M3.3 9.5l29.4 17M3.3 26.5l29.4-17"/></g></svg>',
    'chev': '<svg viewBox="0 0 75 70" aria-hidden="true"><g fill="none" stroke-width="17" stroke-linejoin="round" stroke-linecap="butt"><path d="M8 4l29.5 28L67 4" stroke="#F29CA0" opacity=".85"/><path d="M8 16l29.5 28L67 16" stroke="#EC6268" opacity=".9"/><path d="M8 28l29.5 28L67 28" stroke="url(#chg)"/></g></svg>',
}


def corner(cls, size, top=None):
    """زاوية حمراء: مثلث قائم ضلعاه size عند جهة النهاية؛ top لتحديد موضعه الرأسي."""
    y = 'top:%dpx;' % (0 if top is None else top)
    return ('<svg class="cor%s" style="%swidth:%dpx;height:%dpx" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">'
            '<polygon points="0,0 100,0 100,100" fill="url(#cr0)"/>'
            '<polygon points="0,0 38,0 100,62 100,100" fill="url(#cr1)"/>'
            '<polygon points="62,0 100,0 100,38" fill="url(#cr2)"/></svg>') % (cls, y, size, size)


GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="cr0" x1="0" y1="0" x2="1" y2="0.6"><stop offset="0" stop-color="#E71E24"/><stop offset=".55" stop-color="#E71E24"/><stop offset="1" stop-color="#B5151A"/></linearGradient>'
               '<linearGradient id="cr1" x1="0.1" y1="0" x2="0.9" y2="1"><stop offset="0" stop-color="#E71E24"/><stop offset=".45" stop-color="#C9191F"/><stop offset="1" stop-color="#7E0D10"/></linearGradient>'
               '<linearGradient id="cr2" x1="0.6" y1="0.4" x2="1" y2="0"><stop offset="0" stop-color="#E71E24"/><stop offset="1" stop-color="#8A1014"/></linearGradient>'
               '<linearGradient id="chg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E71E24"/><stop offset="1" stop-color="#A30F16"/></linearGradient>'
               '</defs>')


def ic(name, cls=''):
    return '<span class="ic%s">%s</span>' % ((' ' + cls) if cls else '', ICONS[name])


def logo():
    return '<div class="logo">%s<p>§LOGO§</p></div>' % ICONS['logo']


J = lambda parts: '\n    ' + '\n    '.join(parts) + '\n  '

S1 = J([corner('', 483), corner(' bot', 315, 405), logo(),
        '<h1 class="big">§COV1§<br>§COV2§</h1>', '<p class="kick">§COV_K§</p>', '<p class="ptl">§COV_P§</p>'])

S2 = J(['<div class="pan"></div>', '<h1 class="h1">§T2§</h1>', '<p class="sub">§SUB§</p>', ic('star', 'star'),
        '<p class="lead">§L2§</p>',
        '<div class="it it1"><h2>§DUR_H§</h2><p class="tx">§DUR_B§</p></div>', '<p class="badge b1">§DUR_V§</p>',
        '<div class="hd"></div>',
        '<div class="it it2"><h2>§TEAM_H§</h2><p class="tx">§DUR_B§</p></div>', '<p class="badge b2">§TEAM_V§</p>',
        '<div class="bud"><p class="yb">§BUD_V§</p><div class="bt"><h2>§BUD_H§</h2><p class="tx">§BUD_B§</p></div></div>'])

S3 = J(['<div class="pan"></div>', '<h1 class="h1">§T3§</h1>', '<p class="sub">§SUB§</p>',
        '<div class="ln ln1"></div>', '<div class="ln ln2"></div>',
        '<p class="tx t1">§G_L§</p>', '<p class="tx t2">§G_R§</p>', '<div class="rb"></div>',
        '<div class="kp k1"><p class="v">§G1_V§</p><h2 class="ttl-b">§G1_H§</h2><p class="tx">§G1_B§</p></div>',
        '<div class="kp k2"><p class="v">§G2_V§</p><h2 class="ttl-b">§G2_H§</h2><p class="tx">§G23_B§</p></div>',
        '<div class="kp k3"><p class="v">§G3_V§</p><h2 class="ttl-b">§G3_H§</h2><p class="tx">§G23_B§</p></div>'])

S4 = J([corner('', 177), '<div class="pan"></div>', '<h1 class="h1">§T4§</h1>', '<p class="sub">§SUB§</p>',
        '<div class="ln ln1"></div>', '<div class="ln ln2"></div>', '<div class="ln ln3"></div>',
        '<div class="vd vd1"></div>', '<div class="vd vd2"></div>']
       + ['<div class="col c%d"><p class="dl">%s<bdi dir="ltr">§A%d_D§</bdi></p><p class="v"><bdi dir="ltr">§A%d_V§</bdi></p><h2 class="ttl-b">§A%d_H§</h2><p class="tx">§A_B§</p></div>'
          % (i, ICONS['du' if i == 3 else 'dd'], i, i, i) for i in (1, 2, 3)])

S5 = J(['<div class="pan"></div>', '<img class="ph" src="/templates/freeform/%s/assets/team-meeting.jpg" alt="§ALT1§">' % KEY,
        '<h1 class="h1">§T5§</h1>', '<p class="lead">§L5§</p>', '<div class="rb"></div>', '<div class="vd"></div>']
       + ['<div class="it i%d">%s<h2 class="ttl-b">§O%d_H§</h2><p class="tx">§O_B§</p></div>' % (i, ic(n), i)
          for i, n in ((1, 'blob1'), (2, 'diamond'), (3, 'swirl'), (4, 'blob2'))])

S6 = J([corner('', 233), '<div class="pan"></div>', '<h1 class="h1">§T6§</h1>', '<p class="sub">§SUB§</p>',
        '<div class="tl"></div>', '<div class="tld"></div>']
       + ['<span class="ic st" style="inset-inline-start:%dpx">%s</span>' % (x, ICONS['ast']) for x in (64, 373, 682, 992)]
       + ['<div class="ev e%d"><p class="badge">§M%d§</p><h2>§E%d_H§</h2><p class="tx">§E_B§</p></div>' % (i, i, i) for i in (1, 2, 3, 4)]
       + ['<div class="ft">%s<p class="tx">§FOOT§</p></div>' % ic('swirl')])

S7 = J(['<div class="pan"></div>', '<h1 class="h1">§T7§</h1>', '<p class="sub">§SUB§</p>', ic('diamond', 'dia'),
        '<p class="big">§F_BIG§</p>']
       + ['<div class="row r%d"><p class="num">%d.</p><div class="bd"><h2 class="ttl-b">§F%d_H§</h2><p class="tx">§F_B§</p></div>%s%s</div>'
          % (i, i, i, ic('chev', 'chv'), '<div class="hd"></div>' if i < 4 else '') for i in (1, 2, 3, 4)])

S8 = J(['<div class="pan"></div>', '<img class="ph" src="/templates/freeform/%s/assets/boardroom.jpg" alt="§ALT2§">' % KEY,
        '<div class="rb">%s<div class="bt"><h2 class="ttl-b">§R_H§</h2><p class="tx">§R_B§</p></div></div>' % ic('swirl'),
        '<p class="sub">§SUB§</p>', '<h1 class="h1">§T8§</h1>', '<div class="vd"></div>',
        '<div class="it i1">%s<h2 class="ttl-b">§RC1_H§</h2><p class="tx">§A_B§</p></div>' % ic('diamond'),
        '<div class="it i2">%s<h2 class="ttl-b">§RC2_H§</h2><p class="tx">§A_B§</p></div>' % ic('blob2')])

S9 = J([corner('', 190), '<div class="pan"></div>', '<h1 class="h1">§T9§</h1>', '<p class="sub">§SUB§</p>',
        '<div class="vd vd1"></div>', '<div class="vd vd2"></div>', '<div class="hd"></div>']
       + ['<div class="cell r%d x%d"><div class="top"><p class="v">§I%d_V§</p><p class="bg">%s<bdi dir="ltr">§I%d_D§</bdi></p></div><h2 class="ttl-b">§I_H§</h2><p class="tx">§I_B§</p></div>'
          % (1 if k < 3 else 2, k % 3 + 1, k + 1, ICONS['dd'], k + 1) for k in range(6)])

S10 = J([corner('', 265), corner(' bot', 250, 93), '<div class="pan"></div>', '<h1 class="h1">§T10§</h1>', '<p class="sub">§SUB§</p>',
         '<p class="lead">§L10§</p>']
        + ['<div class="ws w%d">%s<div class="bt"><h2 class="ttl-b">§W%d_H§</h2><p class="tx">§W_B§</p></div><p class="badge">§W%d_T§</p></div>'
           % (i, ic('ast'), i, i) for i in (1, 2, 3, 4)])

S11 = J(['<div class="pan"></div>', '<h1 class="h1">§T11§</h1>', '<p class="sub">§SUB§</p>',
         '<div class="hd hd1"></div>', '<div class="hd hd2"></div>']
        + ['<div class="ls l%d"><p class="n">%d.</p><div class="bt"><h2>§K%d_H§</h2><p class="tx">§K%d_B§</p></div></div>' % (i, i, i, i) for i in (1, 2, 3)]
        + ['<div class="rb">%s<p class="q">§QUOTE§</p></div>' % ic('swirl')])

S12 = J(['<div class="pan"></div>', '<h1 class="h1">§T12§</h1>', '<p class="sub">§SUB§</p>',
         '<table><thead><tr><th class="c1">§TH1§</th><th class="c2">§TH2§</th><th>§TH3§</th></tr></thead><tbody>'
         + ''.join('<tr><td>§C%d_A§</td><td>§C%d_O§</td><td>§C%d_T§</td></tr>' % (i, i, i) for i in range(1, 6))
         + '</tbody></table>'])

S13 = J([corner('', 128), corner(' bot', 270, 450), logo(), '<p class="q">§END§</p>',
         '<p class="ct ct1">§EMAIL§</p>', '<p class="ct ct2"><bdi dir="ltr">+1 (234) 567 8901</bdi></p>'])

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]

EN = {
    'LOGO': 'Your Company<br>Logo Here', 'SUB': 'Add a subheading here',
    'COV1': '<mark>Failed</mark> Project', 'COV2': 'Post-mortem', 'COV_K': 'PRESENTATION TEMPLATE', 'COV_P': 'Project title here',
    'T2': 'Our Project Background', 'L2': 'This is a sample text. Add your desired text here. Add your text here. Add your desired text here.',
    'DUR_H': 'Project Duration', 'DUR_B': 'This is a sample text. Add your desired text here. This is a sample text. Add your text here.', 'DUR_V': '8 MONTHS',
    'TEAM_H': 'Core Team', 'TEAM_V': '12 MEMBERS',
    'BUD_V': '$240K', 'BUD_H': 'Initial Budget', 'BUD_B': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text.',
    'T3': 'Goals &amp; Success Criteria', 'G_L': 'This is a sample text. Add your desired text here. Add text here.',
    'G_R': 'This is a sample text. Add your desired text here. Add your text here. Add your desired text here. This is a sample text. Add your desired text here.',
    'G1_V': '90%', 'G1_H': 'Adoption Goal', 'G1_B': 'This is a sample text. Add your desired text here.',
    'G2_V': '6 mo.', 'G2_H': 'Delivery Target', 'G3_V': '20%', 'G3_H': 'Efficiency Gain',
    'G23_B': 'This is a sample text. Add your desired text here. Add text here.',
    'T4': 'What Actually Happened?', 'A1_D': '65%', 'A2_D': '3.2%', 'A3_D': '65%', 'A1_V': '$31M', 'A2_V': '16%', 'A3_V': '42%',
    'A1_H': 'Budget', 'A2_H': 'User adoption', 'A3_H': 'Efficiency gain',
    'A_B': 'This is a sample text. Add your desired text here. Add text here. This is a sample text.',
    'T5': 'Where the Project Went Off Track?', 'L5': 'This is a sample text. Add your desired text here. Add your text here. Add your desired text here.',
    'ALT1': 'Team meeting around a table', 'O1_H': 'Testing Shortcuts', 'O2_H': 'Rushed Launch', 'O3_H': 'Scope Expansion', 'O4_H': 'Delayed Decisions',
    'O_B': 'This is a sample text. Add your text here.',
    'T6': 'Timeline of Critical Events', 'M1': 'JAN', 'M2': 'FEB', 'M3': 'MAY', 'M4': 'AUG',
    'E1_H': 'Project Kickoff', 'E2_H': 'Scope Expansion', 'E3_H': 'Testing Delays', 'E4_H': 'Launch Postponed',
    'E_B': 'This is a sample text. Add your desired text here. This is a sample text. Add text here.',
    'FOOT': 'This is a sample text. Add your desired text here. Add your text here. Add your desired text here. This is a sample text. Add your desired text here. This is a sample text. Add your desired text here. Add your text here.',
    'T7': 'Failure Factors', 'F_BIG': "Multiple weaknesses affected the project's ability to respond to problems and maintain a consistent direction.",
    'F1_H': 'Uncontrolled Scope', 'F2_H': 'Fragmented Ownership', 'F3_H': 'Unrealistic Scheduling', 'F4_H': 'Insufficient Testing',
    'F_B': 'This is a sample text. Add your desired text here. Add text here. This is a sample text.',
    'ALT2': 'Meeting in a glass-walled boardroom', 'R_H': 'Weak Project Governance',
    'R_B': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. This is a sample text. Add your desired text here.',
    'T8': 'Root Cause Analysis', 'RC1_H': 'Process Gaps', 'RC2_H': 'Leadership Gaps',
    'T9': 'Impact of the Failure', 'I1_V': '+29%', 'I2_V': '+2 mo.', 'I3_V': '42%', 'I4_V': '14 pts', 'I5_V': '32%', 'I6_V': '3',
    'I1_D': '11%', 'I2_D': '1.2%', 'I3_D': '2.6%', 'I4_D': '2%', 'I5_D': '1.6%', 'I6_D': '0.6%',
    'I_H': 'Budget Overrun', 'I_B': 'This is a sample text.',
    'T10': 'Warning Signs We Missed', 'L10': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text.',
    'W1_H': 'Repeated<br>Milestone Slippage', 'W2_H': 'Growing<br>Defect Backlog', 'W3_H': 'Declining Stakeholder Confidence', 'W4_H': 'Unclear Resource Allocation',
    'W1_T': 'High Risk', 'W2_T': 'Escalating', 'W3_T': 'Overlooked', 'W4_T': 'High Risk',
    'W_B': 'This is a sample text. Add your desired text here. Add text here.',
    'T11': 'Key Lessons Learned',
    'K1_H': 'Control Change Early', 'K1_B': 'Every new requirement needs a documented impact assessment and approval.',
    'K2_H': 'Escalate Risks Quickly', 'K2_B': 'Teams must be able to raise concerns before deadlines become unrecoverable.',
    'K3_H': 'Protect Quality Standards', 'K3_B': 'Testing and user validation should remain essential release requirements.',
    'QUOTE': 'Failure Becomes Valuable When It Changes How We Work.',
    'T12': 'Corrective Actions', 'TH1': 'Action', 'TH2': 'Owner', 'TH3': 'Target',
    'C1_A': 'Establish change control', 'C1_O': 'Project Manager', 'C1_T': 'Week 2',
    'C2_A': 'Assign decision owners', 'C2_O': 'Department Leads', 'C2_T': 'Week 2',
    'C3_A': 'Introduce risk reviews', 'C3_O': 'PMO', 'C3_T': 'Week 4',
    'C4_A': 'Strengthen release testing', 'C4_O': 'QA Lead', 'C4_T': 'Week 6',
    'C5_A': 'Validate user adoption', 'C5_O': 'Product Lead', 'C5_T': 'Week 8',
    'END': 'Every setback helps us make <mark>better decisions</mark> and <mark>deliver stronger</mark> results.',
    'EMAIL': 'Insert your email here',
}

AR = {
    'LOGO': 'شعار شركتك<br>هنا', 'SUB': 'أضف عنوانًا فرعيًا هنا',
    'COV1': 'تحليل <mark>إخفاق</mark>', 'COV2': 'المشروع', 'COV_K': 'قالب عرض تقديمي', 'COV_P': 'عنوان المشروع هنا',
    'T2': 'خلفية مشروعنا', 'L2': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. أضف النص المطلوب هنا.',
    'DUR_H': 'مدة المشروع', 'DUR_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف نصك هنا.', 'DUR_V': '8 أشهر',
    'TEAM_H': 'الفريق الأساسي', 'TEAM_V': '12 عضوًا',
    'BUD_V': '<bdi dir="ltr">$240K</bdi>', 'BUD_H': 'الميزانية الأولية', 'BUD_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي.',
    'T3': 'الأهداف ومعايير النجاح', 'G_L': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.',
    'G_R': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
    'G1_V': '<bdi dir="ltr">90%</bdi>', 'G1_H': 'هدف التبنّي', 'G1_B': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
    'G2_V': '6 أشهر', 'G2_H': 'موعد التسليم المستهدف', 'G3_V': '<bdi dir="ltr">20%</bdi>', 'G3_H': 'مكاسب الكفاءة',
    'G23_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.',
    'T4': 'ما الذي حدث فعلًا؟', 'A1_D': '65%', 'A2_D': '3.2%', 'A3_D': '65%', 'A1_V': '$31M', 'A2_V': '16%', 'A3_V': '42%',
    'A1_H': 'الميزانية', 'A2_H': 'تبنّي المستخدمين', 'A3_H': 'مكاسب الكفاءة',
    'A_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي.',
    'T5': 'أين انحرف المشروع عن مساره؟', 'L5': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. أضف النص المطلوب هنا.',
    'ALT1': 'اجتماع فريق حول طاولة', 'O1_H': 'اختصارات في الاختبار', 'O2_H': 'إطلاق متعجّل', 'O3_H': 'توسّع النطاق', 'O4_H': 'تأخّر القرارات',
    'O_B': 'هذا نص توضيحي. أضف نصك هنا.',
    'T6': 'الخط الزمني للأحداث الحرجة', 'M1': 'يناير', 'M2': 'فبراير', 'M3': 'مايو', 'M4': 'أغسطس',
    'E1_H': 'انطلاق المشروع', 'E2_H': 'توسّع النطاق', 'E3_H': 'تأخّر الاختبارات', 'E4_H': 'تأجيل الإطلاق',
    'E_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف نصًا هنا.',
    'FOOT': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا.',
    'T7': 'عوامل الإخفاق', 'F_BIG': 'أثّرت نقاط ضعف متعددة في قدرة المشروع على الاستجابة للمشكلات والحفاظ على اتجاه ثابت.',
    'F1_H': 'نطاق غير منضبط', 'F2_H': 'ملكية مجزّأة', 'F3_H': 'جدولة غير واقعية', 'F4_H': 'اختبار غير كافٍ',
    'F_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي.',
    'ALT2': 'اجتماع في قاعة اجتماعات بجدران زجاجية', 'R_H': 'ضعف حوكمة المشروع',
    'R_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. هذا نص توضيحي. أضف النص المطلوب هنا.',
    'T8': 'تحليل الأسباب الجذرية', 'RC1_H': 'فجوات العمليات', 'RC2_H': 'فجوات القيادة',
    'T9': 'أثر الإخفاق', 'I1_V': '<bdi dir="ltr">+29%</bdi>', 'I2_V': '<bdi dir="ltr">+2</bdi> شهر', 'I3_V': '<bdi dir="ltr">42%</bdi>', 'I4_V': '<bdi dir="ltr">14</bdi> نقطة', 'I5_V': '<bdi dir="ltr">32%</bdi>', 'I6_V': '<bdi dir="ltr">3</bdi>',
    'I1_D': '11%', 'I2_D': '1.2%', 'I3_D': '2.6%', 'I4_D': '2%', 'I5_D': '1.6%', 'I6_D': '0.6%',
    'I_H': 'تجاوز الميزانية', 'I_B': 'هذا نص توضيحي.',
    'T10': 'إشارات تحذير أغفلناها', 'L10': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي.',
    'W1_H': 'تكرار تأخّر<br>المراحل الرئيسية', 'W2_H': 'تراكم متزايد<br>للعيوب', 'W3_H': 'تراجع ثقة أصحاب المصلحة', 'W4_H': 'غموض توزيع الموارد',
    'W1_T': 'خطر مرتفع', 'W2_T': 'في تصاعد', 'W3_T': 'مُغفَل', 'W4_T': 'خطر مرتفع',
    'W_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.',
    'T11': 'أهم الدروس المستفادة',
    'K1_H': 'ضبط التغيير مبكرًا', 'K1_B': 'كل متطلب جديد يحتاج إلى تقييم أثر موثّق وموافقة.',
    'K2_H': 'تصعيد المخاطر بسرعة', 'K2_B': 'يجب أن يتمكّن الفريق من إثارة المخاوف قبل أن تصبح المواعيد غير قابلة للتدارك.',
    'K3_H': 'حماية معايير الجودة', 'K3_B': 'ينبغي أن يبقى الاختبار والتحقق مع المستخدمين شرطين أساسيين للإصدار.',
    'QUOTE': 'يصبح الإخفاق قيّمًا حين يغيّر طريقة عملنا.',
    'T12': 'الإجراءات التصحيحية', 'TH1': 'الإجراء', 'TH2': 'المسؤول', 'TH3': 'الموعد المستهدف',
    'C1_A': 'إرساء ضبط التغيير', 'C1_O': 'مدير المشروع', 'C1_T': 'الأسبوع 2',
    'C2_A': 'تعيين مالكي القرارات', 'C2_O': 'رؤساء الإدارات', 'C2_T': 'الأسبوع 2',
    'C3_A': 'إدخال مراجعات المخاطر', 'C3_O': 'مكتب إدارة المشاريع', 'C3_T': 'الأسبوع 4',
    'C4_A': 'تعزيز اختبارات الإصدار', 'C4_O': 'قائد ضمان الجودة', 'C4_T': 'الأسبوع 6',
    'C5_A': 'التحقق من تبنّي المستخدمين', 'C5_O': 'قائد المنتج', 'C5_T': 'الأسبوع 8',
    'END': 'كل انتكاسة تساعدنا على <mark>اتخاذ قرارات أفضل</mark> و<mark>تحقيق نتائج</mark> أقوى.',
    'EMAIL': 'أدخل بريدك الإلكتروني هنا',
}

STR = {'ar': AR, 'en': EN}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'projects', 'icon': '🧯',
    'name': 'تحليل إخفاق المشروع', 'nameEn': 'Failed Project Post-mortem',
    'description': 'ثلاث عشرة شريحة لمراجعة مشروع متعثّر: الخلفية، الأهداف، ما حدث، الأسباب، الأثر، الدروس والإجراءات',
    'descriptionEn': 'Thirteen slides reviewing a failed project: background, goals, outcomes, causes, impact, lessons, actions',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'خلفية المشروع', 'titleEn': 'Project Background', 'needsData': True},
        {'title': 'الأهداف ومعايير النجاح', 'titleEn': 'Goals & Success Criteria', 'needsData': True},
        {'title': 'ما الذي حدث فعلًا', 'titleEn': 'What Actually Happened', 'needsData': True},
        {'title': 'أين انحرف المشروع', 'titleEn': 'Where the Project Went Off Track'},
        {'title': 'الخط الزمني للأحداث الحرجة', 'titleEn': 'Timeline of Critical Events'},
        {'title': 'عوامل الإخفاق', 'titleEn': 'Failure Factors'},
        {'title': 'تحليل الأسباب الجذرية', 'titleEn': 'Root Cause Analysis'},
        {'title': 'أثر الإخفاق', 'titleEn': 'Impact of the Failure', 'needsData': True},
        {'title': 'إشارات التحذير', 'titleEn': 'Warning Signs We Missed'},
        {'title': 'الدروس المستفادة', 'titleEn': 'Key Lessons Learned'},
        {'title': 'الإجراءات التصحيحية', 'titleEn': 'Corrective Actions'},
        {'title': 'الختام', 'titleEn': 'Closing'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والزوايا الحمراء والصور، وغيّر النصوص والأرقام فقط (المؤشرات وشارات التغيّر والجدول).',
}
