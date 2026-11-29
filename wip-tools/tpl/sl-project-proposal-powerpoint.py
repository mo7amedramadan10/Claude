# -*- coding: utf-8 -*-
# نموذج «مقترح مشروع»: أربع عشرة شريحة بهوية صفراء وداكنة على خلفية بيضاء/كريمية، مع شبكة خطوط باهتة وأشكال عضوية صفراء.
import re
KEY = 'sl-project-proposal-powerpoint'
TITLE = {'ar': 'مقترح مشروع', 'en': 'Project Proposal'}
COMMENT = 'نموذج «مقترح مشروع»: غلاف، ملخص تنفيذي، المشكلة والفرصة، الأهداف، الحل المقترح، اقتباس، النطاق، المنهجية، الجدول الزمني، الفريق، الميزانية، الفوائد، المخاطر والاعتماد، وشريحة ختام. الأشكال الزخرفية (.deco و.grid و.ib::before و.flip) تنعكس في العربية.'
VARS = ('--ink: #2A3336; --dark: #2C3638; --accent: #FED231; --yellow: #FED231; --cream: #F9F8F3; --gold: #D9A91A; '
        '--grey: #757575; --grey-2: #555555; --bg: #FFFFFF; --gl: rgb(0 0 0 / .2); --up: #52A934; --down: #FB362E;')

FONTS = {
    'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">',
    'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">',
}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

STYLE = """  /* عناصر مشتركة */
  .abs { position: absolute; margin: 0; }
  .ttl { position: absolute; top: 53px; inset-inline-start: 91px; margin: 0; font-size: 56px; font-weight: 700; line-height: 63px; color: var(--ink); white-space: nowrap; }
  .sub { position: absolute; top: 124px; inset-inline-start: 91px; margin: 0; font-size: 21px; line-height: 26px; color: var(--gold); white-space: nowrap; }
  .txt { margin: 0; font-size: 18.5px; line-height: 25.5px; color: var(--grey); }
  .pill { position: absolute; display: flex; align-items: center; justify-content: center; margin: 0; border-radius: 999px; font-size: 18px; font-weight: 700; white-space: nowrap; }
  .card { position: absolute; border-radius: 14px; }
  .deco { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; fill: var(--yellow); pointer-events: none; }
  .grid { position: absolute; pointer-events: none;
    background-image: linear-gradient(to right, var(--gl) 1px, transparent 1px), linear-gradient(to bottom, var(--gl) 1px, transparent 1px);
    background-size: var(--c) var(--c); background-position: var(--ox) var(--oy); }
  .ib { position: absolute; display: grid; place-items: center; color: #000; }
  .ib::before { content: ''; position: absolute; inset: 0; background: var(--yellow); border-radius: 52% 48% 46% 54% / 46% 56% 44% 54%; }
  .ib.dk::before { background: #111; } .ib.dk { color: #fff; }
  .ib svg { position: relative; }
  .ico { position: absolute; color: var(--yellow); }
  html[dir="rtl"] .deco, html[dir="rtl"] .grid, html[dir="rtl"] .ib::before, html[dir="rtl"] .flip { transform: scaleX(-1); }
  .ul, .ol { list-style: none; margin: 0; padding: 0; }
  .ul li, .ol li { position: relative; padding-inline-start: 30px; }
  .ul li::before { content: '\\2726'; position: absolute; inset-inline-start: 0; color: var(--yellow); font-size: 17px; }
  .ol { counter-reset: n; } .ol li { counter-increment: n; }
  .ol li::before { content: counter(n) '.'; position: absolute; inset-inline-start: 0; }
  .txt p { margin: 0; }
  .bar { position: absolute; top: 586px; inset-inline-start: 70px; width: 1140px; height: 98px; border-radius: 49px; background: var(--yellow); }
  .bar .in { position: absolute; top: 16px; inset-inline-start: 19px; height: 66px; border-radius: 33px; background: var(--cream); display: flex; align-items: center; justify-content: center; font-size: 22px; font-weight: 700; color: var(--ink); margin: 0; }
  .bar .st { position: absolute; top: 0; height: 98px; display: flex; align-items: center; margin: 0; color: var(--ink); white-space: nowrap; }
  .logo { position: absolute; top: 62px; display: flex; gap: 19px; align-items: center; }
  .logo svg { width: 44px; height: 48px; }
  .logo p { margin: 0; font-size: 16px; line-height: 23px; letter-spacing: 2.4px; color: #111; }
  html[lang="ar"] .logo p { letter-spacing: 0; font-size: 17px; }
  .meta h3 { margin: 0; font-size: 17.5px; line-height: 22px; font-weight: 700; color: var(--ink); }
  .meta p { margin: 12px 0 0; font-size: 18px; line-height: 22px; color: var(--grey); }
  .meta { position: absolute; top: 600px; }

  /* 1 الغلاف */
  .s1 .logo { inset-inline-start: 103px; }
  .s1 .cv-t { position: absolute; top: 203px; inset-inline-start: 93px; margin: 0; font-size: 130px; line-height: 123px; font-weight: 700; color: var(--ink); letter-spacing: -2px; white-space: nowrap; }
  html[lang="ar"] .s1 .cv-t { font-size: 128px; line-height: 132px; top: 196px; letter-spacing: 0; font-weight: 800; }
  .s1 .cv-s { position: absolute; top: 470px; inset-inline-start: 100px; margin: 0; font-size: 31px; line-height: 40px; letter-spacing: 5.6px; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .s1 .cv-s { letter-spacing: 1px; font-size: 32px; }
  .s1 .m1 { inset-inline-start: 104px; } .s1 .m2 { inset-inline-start: 367px; }
  .s1 .date { position: absolute; top: 634px; inset-inline-end: 104px; margin: 0; font-size: 18px; line-height: 22px; color: var(--grey); }

  /* 2 الملخص التنفيذي */
  .s2 { background: var(--cream); }
  .s2 .band { position: absolute; top: 550px; inset-inline-start: 0; width: 1280px; height: 170px; background: var(--dark); }
  .s2 .card { top: 190px; width: 373px; height: 328px; border-radius: 12px; }
  .s2 .c1 { inset-inline-start: 64px; background: #fff; } .s2 .c2 { inset-inline-start: 453px; background: var(--yellow); } .s2 .c3 { inset-inline-start: 843px; background: var(--dark); }
  .s2 .pill { top: 44px; inset-inline-start: 20px; height: 42px; }
  .s2 .c1 .pill { width: 202px; background: #000; color: #fff; }
  .s2 .c2 .pill { width: 243px; background: #000; color: var(--yellow); }
  .s2 .c3 .pill { width: 234px; inset-inline-start: 22px; background: var(--yellow); color: var(--ink); }
  .s2 .cb { position: absolute; top: 109px; inset-inline-start: 45px; font-size: 18.5px; line-height: 25.5px; }
  .s2 .c1 .cb { width: 290px; color: var(--grey-2); } .s2 .c1 .cb p { margin: 0 0 16.5px; }
  .s2 .c2 .cb { color: var(--ink); width: 300px; } .s2 .c2 .ol li { margin-bottom: 4px; padding-inline-start: 30px; } .s2 .c2 .cb p { margin: 29px 0 0; }
  .s2 .c2 .ol li { width: 285px; }
  .s2 .c3 .cb { color: #fff; width: 290px; } .s2 .c3 .ul li { margin-bottom: 4.5px; width: 282px; }
  .s2 .stat .ib { top: 590px; width: 84px; height: 90px; }
  .s2 .stat .ib svg { width: 42px; height: 42px; }
  .s2 .v { position: absolute; top: 590px; margin: 0; font-size: 45px; line-height: 50px; font-weight: 700; letter-spacing: -3.2px; color: var(--yellow); white-space: nowrap; }
  html[lang="ar"] .s2 .v { letter-spacing: -1px; }
  .s2 .l { position: absolute; top: 648px; margin: 0; font-size: 20px; line-height: 26px; color: #fff; white-space: nowrap; }
  .s2 .st1 .ib { inset-inline-start: 74px; } .s2 .st1 .v, .s2 .st1 .l { inset-inline-start: 179px; }
  .s2 .st2 .ib { inset-inline-start: 471px; width: 80px; } .s2 .st2 .v, .s2 .st2 .l { inset-inline-start: 574px; }
  .s2 .st3 .ib { inset-inline-start: 853px; width: 89px; height: 84px; top: 594px; } .s2 .st3 .v, .s2 .st3 .l { inset-inline-start: 969px; }

  /* 3 المشكلة أو الفرصة */
  .s3 .top { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 293px; background: var(--cream); }
  .s3 .sub { top: 197px; }
  .s3 .big { position: absolute; top: 73px; inset-inline-start: 690px; margin: 0; font-size: 109px; line-height: 109px; font-weight: 700; letter-spacing: -2px; color: #000; }
  .s3 .ico { top: 93px; inset-inline-start: 963px; width: 35px; height: 35px; }
  .s3 .bt { position: absolute; top: 143px; inset-inline-start: 962px; margin: 0; font-size: 20px; line-height: 26px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s3 .bp { position: absolute; top: 198px; inset-inline-start: 692px; white-space: nowrap; }
  .s3 .pill { top: 349px; height: 56px; background: #000; color: var(--yellow); font-weight: 400; font-size: 21px; }
  .s3 .p1 { inset-inline-start: 209px; width: 255px; } .s3 .p2 { inset-inline-start: 569px; width: 232px; } .s3 .p3 { inset-inline-start: 930px; width: 218px; }
  .s3 .cp { position: absolute; top: 437px; width: 272px; }
  .s3 .cp1 { inset-inline-start: 218px; } .s3 .cp2 { inset-inline-start: 579px; } .s3 .cp3 { inset-inline-start: 940px; }
  .s3 .dv { position: absolute; top: 349px; width: 1px; height: 218px; background: #D6D6D6; }
  .s3 .bar .in { width: 202px; }
  .s3 .bar .st { inset-inline-start: 267px; font-size: 21px; }

  /* 4 أهداف المشروع */
  .s4 .rp { position: absolute; top: 0; inset-inline-start: 762px; width: 518px; height: 720px; background: var(--cream); }
  .s4 .panel { position: absolute; top: 211px; inset-inline-start: 61px; width: 748px; height: 428px; border-radius: 14px; background: #000; }
  .s4 .wc { position: absolute; top: 237px; inset-inline-start: 427px; width: 357px; height: 375px; border-radius: 14px; background: #fff; }
  .s4 .pill { top: 265px; height: 42px; font-size: 17px; }
  .s4 .pa { inset-inline-start: 105px; width: 152px; background: #fff; color: #000; }
  .s4 .pb { inset-inline-start: 459px; width: 244px; background: #000; color: var(--yellow); }
  .s4 .ck { position: absolute; top: 339.5px; }
  .s4 .ck li { height: 51px; display: flex; align-items: center; gap: 12px; font-size: 19px; white-space: nowrap; padding: 0; }
  .s4 .ck li::before { content: none; }
  .s4 .ck svg { width: 23px; height: 23px; flex: none; }
  .s4 .ka { inset-inline-start: 105px; color: #fff; } .s4 .ka svg { color: #8A8A8A; --ck: #000; }
  .s4 .kb { inset-inline-start: 461px; color: #222; } .s4 .kb svg { color: var(--yellow); --ck: #fff; }
  .s4 .big { position: absolute; top: 242px; inset-inline-start: 849px; margin: 0; font-size: 113px; line-height: 113px; font-weight: 700; letter-spacing: -2px; color: #000; }
  .s4 .ico { top: 267px; inset-inline-start: 1093px; width: 35px; height: 35px; }
  .s4 .bp { position: absolute; top: 381px; inset-inline-start: 853px; width: 372px; }
  .s4 .bp p + p { margin-top: 25.5px; }

  /* 5 الحل المقترح */
  .s5 .bot { position: absolute; top: 462px; inset-inline-start: 0; width: 1280px; height: 258px; background: var(--cream); }
  .s5 .ph { position: absolute; top: 0; inset-inline-start: 1004px; width: 276px; height: 493px; object-fit: cover; border-end-start-radius: 46px; }
  .s5 .ib { width: 75px; height: 66px; } .s5 .ib svg { width: 32px; height: 32px; }
  .s5 .ib1 { top: 89px; inset-inline-start: 41px; } .s5 .ib2 { top: 86px; inset-inline-start: 371px; } .s5 .ib3 { top: 89px; inset-inline-start: 705px; height: 72px; }
  .s5 .ct { position: absolute; top: 179px; margin: 0; font-size: 23px; line-height: 29px; font-weight: 700; color: #000; }
  .s5 .cp { position: absolute; top: 255px; width: 200px; }
  .s5 .k1 { inset-inline-start: 64px; } .s5 .k2 { inset-inline-start: 397px; } .s5 .k3 { inset-inline-start: 731px; }
  .s5 .cp.k2, .s5 .cp.k3 { top: 259px; }
  .s5 .dv { position: absolute; top: 73px; width: 1px; height: 325px; background: #D0D0D0; }
  .s5 .ttl { top: 533px; } .s5 .sub { top: 604px; }
  .s5 .bp { position: absolute; top: 549px; inset-inline-start: 771px; width: 472px; }

  /* 6 الاقتباس */
  .s6 { background: var(--cream); }
  .s6 .ql { position: absolute; top: 64px; inset-inline-start: 91px; margin: 0; font-size: 19px; line-height: 24px; color: var(--gold); }
  .s6 .q { position: absolute; top: 191px; inset-inline-start: 91px; width: 740px; margin: 0; font-size: 56px; line-height: 70px; font-weight: 400; color: var(--ink); letter-spacing: -0.2px; }
  html[lang="ar"] .s6 .q { font-size: 54px; line-height: 78px; top: 186px; letter-spacing: 0; width: 640px; }
  .s6 .nm { position: absolute; top: 566px; inset-inline-start: 90px; margin: 0; font-size: 29px; line-height: 36px; font-weight: 700; color: #000; }
  .s6 .rl { position: absolute; top: 616px; inset-inline-start: 90px; margin: 0; font-size: 21px; line-height: 26px; color: #444; }
  .s6 .ph { position: absolute; top: 0; inset-inline-start: 772px; width: 508px; height: 720px; object-fit: cover; }

  /* 7 نطاق المشروع */
  .s7 .bot { position: absolute; top: 502px; inset-inline-start: 0; width: 1280px; height: 218px; background: var(--cream); }
  .s7 .card { top: 215px; width: 508px; height: 348px; }
  .s7 .ca { inset-inline-start: 80px; background: var(--yellow); color: var(--ink); } .s7 .cb2 { inset-inline-start: 606px; background: var(--dark); color: #fff; }
  .s7 .pill { top: 39px; inset-inline-start: 52px; width: 186px; height: 42px; }
  .s7 .ca .pill { background: var(--dark); color: var(--yellow); } .s7 .cb2 .pill { background: var(--yellow); color: var(--ink); }
  .s7 .cx { position: absolute; top: 104px; inset-inline-start: 58px; width: 420px; font-size: 19px; line-height: 25.5px; }
  .s7 .cx p { margin: 0 0 11.5px; } .s7 .ca .ul li::before { color: var(--ink); } .s7 .cx li { margin-bottom: 3.5px; padding-inline-start: 29px; }
  .s7 .ib { top: 616px; inset-inline-start: 86px; width: 42px; height: 44px; }
  .s7 .ar { position: absolute; top: 626px; inset-inline-start: 96px; width: 36px; height: 36px; color: var(--dark); }
  .s7 .bp { position: absolute; top: 619px; inset-inline-start: 157px; width: 1028px; }

  /* 8 النهج والمنهجية */
  .s8 .bot { position: absolute; top: 360px; inset-inline-start: 0; width: 1280px; height: 360px; background: var(--dark); }
  .s8 .card { top: 230px; width: 266px; height: 325px; border-radius: 12px; background: var(--cream); }
  .s8 .n { position: absolute; top: 32px; inset-inline-start: 38px; margin: 0; font-size: 21px; line-height: 26px; color: #000; }
  .s8 .ct { position: absolute; top: 59px; inset-inline-start: 38px; margin: 0; font-size: 23px; line-height: 29px; font-weight: 700; color: #000; }
  .s8 .cp { position: absolute; top: 176px; inset-inline-start: 38px; width: 202px; }
  .s8 .bar .in { width: 256px; font-size: 21px; }
  .s8 .bar .st { inset-inline-start: 322px; font-size: 32px; }

  /* 9 الجدول الزمني */
  .s9 { background: var(--cream); }
  .s9 .wc { position: absolute; top: 196px; inset-inline-start: 28px; width: 780px; height: 476px; border-radius: 18px; background: #fff; }
  .s9 table { position: absolute; top: 230px; inset-inline-start: 53px; width: 728px; border-collapse: collapse; table-layout: fixed; }
  .s9 th, .s9 td { height: 84px; padding-block: 0; padding-inline: 20px 8px; text-align: start; vertical-align: middle; font-size: 18.5px; line-height: 25.5px; }
  .s9 th { background: var(--yellow); font-size: 20px; font-weight: 700; color: #222; }
  .s9 td { color: var(--grey-2); border-bottom: 1px solid #DCDCDC; }
  .s9 tr:last-child td { border-bottom: 0; }
  .s9 .dc { position: absolute; top: 196px; inset-inline-start: 836px; width: 416px; height: 476px; border-radius: 18px; background: var(--dark); }
  .s9 .pill { top: 38px; inset-inline-start: 32px; width: 143px; height: 42px; background: var(--yellow); color: var(--ink); }
  .s9 .ms { position: absolute; inset-inline-start: 42px; width: 336px; }
  .s9 .ms h3 { margin: 0; font-size: 18px; line-height: 22px; font-weight: 700; color: #fff; }
  .s9 .ms p { margin: 11px 0 0; font-size: 18.5px; line-height: 25.5px; color: #E2E2E2; }
  .s9 .m1 { top: 111px; } .s9 .m2 { top: 232px; } .s9 .m3 { top: 353px; }

  /* 10 الفريق */
  .s10 .lp { position: absolute; top: 0; inset-inline-start: 0; width: 431px; height: 720px; background: var(--dark); }
  .s10 .ib { top: 200px; inset-inline-start: 57px; width: 72px; height: 64px; } .s10 .ib svg { width: 32px; height: 32px; }
  .s10 .gt { position: absolute; top: 285px; inset-inline-start: 60px; margin: 0; font-size: 36px; line-height: 45px; font-weight: 700; color: #fff; }
  .s10 .gb { position: absolute; top: 396px; inset-inline-start: 60px; width: 335px; font-size: 18.5px; line-height: 25.5px; color: #E0E0E0; }
  .s10 .gb > p { margin: 0; } .s10 .gb .ol { margin-top: 16.5px; } .s10 .gb .ol li { margin-bottom: 4.5px; } .s10 .gb .ol + p { margin-top: 29px; }
  .s10 .ttl, .s10 .sub { inset-inline-start: 502px; } .s10 .sub { top: 190px; }
  .s10 .ph { position: absolute; top: 261px; width: 333px; height: 320px; object-fit: cover; border-radius: 22px; }
  .s10 .f1 { inset-inline-start: 492px; } .s10 .f2 { inset-inline-start: 852px; }
  .s10 .nm { position: absolute; top: 614px; margin: 0; font-size: 26px; line-height: 32px; font-weight: 700; color: #000; white-space: nowrap; }
  .s10 .rl { position: absolute; top: 655px; margin: 0; font-size: 19px; line-height: 24px; color: var(--grey); white-space: nowrap; }
  .s10 .x1 { inset-inline-start: 502px; } .s10 .x2 { inset-inline-start: 862px; }

  /* 11 الميزانية والموارد */
  .s11 { background: var(--cream); }
  .s11 .bot { position: absolute; top: 357px; inset-inline-start: 0; width: 1280px; height: 363px; background: var(--dark); border-radius: 46px 46px 0 0; }
  .s11 .h2 { position: absolute; top: 200px; inset-inline-start: 91px; margin: 0; font-size: 22px; line-height: 28px; font-weight: 700; color: #000; }
  .s11 .card { top: 255px; width: 277px; height: 153px; border-radius: 6px; background: #fff; box-shadow: 0 2px 8px rgb(0 0 0 / .06); }
  .s11 .k1 { inset-inline-start: 60px; } .s11 .k2 { inset-inline-start: 354px; } .s11 .k3 { inset-inline-start: 649px; } .s11 .k4 { inset-inline-start: 943px; }
  .s11 .v { position: absolute; top: 25px; inset-inline-start: 32px; margin: 0; font-size: 52px; line-height: 60px; font-weight: 700; letter-spacing: -1px; color: var(--ink); }
  .s11 .dl { position: absolute; top: 55px; inset-inline-start: 159px; margin: 0; display: flex; align-items: center; gap: 4px; font-size: 17px; line-height: 22px; color: var(--grey); }
  .s11 .dl svg { width: 24px; height: 20px; }
  .s11 .dl.up svg { color: var(--up); } .s11 .dl.dn svg { color: var(--down); }
  .s11 .lb { position: absolute; top: 100px; inset-inline-start: 32px; margin: 0; font-size: 19px; line-height: 24px; color: var(--grey); white-space: nowrap; }
  .s11 .hh { position: absolute; top: 454px; margin: 0; font-size: 22px; line-height: 28px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s11 .hh1 { inset-inline-start: 98px; } .s11 .hh2 { inset-inline-start: 769px; }
  .s11 .ico { top: 461px; width: 17px; height: 17px; } .s11 .i1 { inset-inline-start: 65px; } .s11 .i2 { inset-inline-start: 736px; }
  .s11 .rl { position: absolute; top: 508px; inset-inline-start: 99px; width: 600px; font-size: 18.5px; line-height: 25.5px; color: #DADADA; }
  .s11 .rl li { margin-bottom: 16px; white-space: nowrap; }
  .s11 .rl li::before, .s11 .rl b { font-weight: 700; color: #E8E8E8; }
  .s11 .ip { position: absolute; top: 504px; inset-inline-start: 769px; width: 445px; color: #DADADA; }
  .s11 .ip p + p { margin-top: 25.5px; }

  /* 12 الفوائد المتوقعة */
  .s12 .ph { position: absolute; top: 0; inset-inline-start: 773px; width: 507px; height: 720px; object-fit: cover; }
  .s12 .sub { top: 193px; }
  .s12 .ib { width: 83px; height: 72px; } .s12 .ib svg { width: 36px; height: 36px; }
  .s12 .ib1 { top: 252px; inset-inline-start: 66px; } .s12 .ib2 { top: 399px; inset-inline-start: 70px; width: 80px; height: 81px; } .s12 .ib3 { top: 558px; inset-inline-start: 70px; }
  .s12 .bh { position: absolute; inset-inline-start: 179px; margin: 0; font-size: 23px; line-height: 29px; font-weight: 700; color: #000; white-space: nowrap; }
  .s12 .bp { position: absolute; inset-inline-start: 179px; width: 472px; }
  .s12 .h1 { top: 267px; } .s12 .b1 { top: 310px; } .s12 .h2 { top: 420px; } .s12 .b2 { top: 462px; } .s12 .h3 { top: 573px; } .s12 .b3 { top: 615px; }

  /* 13 المخاطر والاعتماد */
  .s13 .bot { position: absolute; top: 405px; inset-inline-start: 0; width: 1280px; height: 315px; background: var(--cream); }
  .s13 .yc { position: absolute; top: 67px; inset-inline-start: 61px; width: 717px; height: 409px; border-radius: 18px; background: var(--yellow); }
  .s13 table { position: absolute; top: 93px; inset-inline-start: 91px; width: 657px; border-collapse: collapse; table-layout: fixed; }
  .s13 th, .s13 td { height: 73.5px; padding: 0; padding-inline-start: 20px; text-align: start; vertical-align: middle; font-size: 18.5px; line-height: 24px; color: #222; }
  .s13 th { font-size: 23px; font-weight: 700; color: var(--ink); }
  .s13 tr + tr td, .s13 thead + tbody td { border-top: 1.5px solid rgb(255 255 255 / .75); }
  .s13 .dc { position: absolute; top: 67px; inset-inline-start: 803px; width: 416px; height: 409px; border-radius: 18px; background: var(--dark); }
  .s13 .pill { top: 38px; inset-inline-start: 29px; width: 317px; height: 42px; background: var(--yellow); color: var(--ink); font-size: 17px; }
  .s13 .dx { position: absolute; top: 104px; inset-inline-start: 35px; width: 345px; font-size: 18.5px; line-height: 25.5px; color: #fff; }
  .s13 .dx p { margin: 0 0 14.5px; width: 328px; } .s13 .dx .ul { width: 345px; } .s13 .dx li { margin-bottom: 4px; padding-inline-start: 29px; }
  .s13 .ttl { top: 533px; } .s13 .sub { top: 604px; }

  /* 14 الختام */
  .s14 .logo { inset-inline-start: 96px; }
  .s14 .ct { position: absolute; top: 180px; inset-inline-start: 90px; margin: 0; font-size: 116px; line-height: 110px; font-weight: 700; letter-spacing: -1.5px; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .s14 .ct { font-size: 112px; line-height: 116px; top: 170px; letter-spacing: 0; font-weight: 800; }
  .s14 .pill { top: 468px; inset-inline-start: 876px; width: 169px; height: 42px; background: var(--yellow); color: var(--ink); }
  .s14 .m1 { inset-inline-start: 104px; } .s14 .m2 { inset-inline-start: 367px; }"""

# ---------- أيقونات (24×24، currentColor) ----------
ICONS = {
    'logo': '<svg viewBox="0 0 44 48" aria-hidden="true"><path d="M9 5.5C19 2.5 31 3 39.5 7.5c2.5 11 2 23.5-1.5 35-11 3.5-22.5 3.5-33 0C3 31 3.5 17 9 5.5z" fill="none" stroke="#000" stroke-width="6.5" stroke-linejoin="round"/></svg>',
    'coins': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><ellipse cx="9" cy="7.5" rx="5.6" ry="2.4"/><path d="M3.4 7.5v3c0 1.3 2.5 2.4 5.6 2.4"/><path d="M3.4 10.5v3c0 1.3 2.5 2.4 5.6 2.4"/><ellipse cx="15" cy="12.5" rx="5.6" ry="2.4"/><path d="M9.4 12.5v3c0 1.3 2.5 2.4 5.6 2.4s5.6-1.1 5.6-2.4v-3"/><path d="M9.4 15.5v2.6c0 1.3 2.5 2.4 5.6 2.4s5.6-1.1 5.6-2.4v-2.6"/></svg>',
    'calendar': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="7" y="2.5" width="1.8" height="4" rx=".9"/><rect x="15.2" y="2.5" width="1.8" height="4" rx=".9"/><path d="M4.5 5h15A1.5 1.5 0 0 1 21 6.5v13a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 19.5v-13A1.5 1.5 0 0 1 4.5 5zm.3 4.6v9.6h14.4V9.6z"/><path d="M6.3 11h2.6v2.2H6.3zm4.4 0h2.6v2.2h-2.6zm4.4 0h2.6v2.2h-2.6zM6.3 14.8h2.6V17H6.3zm4.4 0h2.6V17h-2.6zm4.4 0h2.6V17h-2.6z"/></svg>',
    'target': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true"><circle cx="11" cy="13" r="8.3"/><circle cx="11" cy="13" r="4.6"/><circle cx="11" cy="13" r="1.2" fill="currentColor"/><path d="M11 13l8.5-8.5"/><path d="M17 3.5l.4 3.1 3.1.4" stroke-linejoin="round"/></svg>',
    'arrow': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 3h15v15h-4.6V10.8L6.3 20.9 3.1 17.7 13.2 7.6H6z"/></svg>',
    'badge': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 1.6l2.6 1.9 3.2-.1 1 3 2.6 1.9-1 3.1 1 3.1-2.6 1.9-1 3-3.2-.1L12 22.4l-2.6-1.9-3.2.1-1-3-2.6-1.9 1-3.1-1-3.1 2.6-1.9 1-3 3.2.1z"/><path d="M7.6 12.2l3 3 5.8-6" fill="none" stroke="var(--ck)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'camera': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 6.8h3.3L8.9 4.5h6.2l1.6 2.3H20a1.6 1.6 0 0 1 1.6 1.6v10.1A1.6 1.6 0 0 1 20 20.1H4a1.6 1.6 0 0 1-1.6-1.6V8.4A1.6 1.6 0 0 1 4 6.8z"/><circle cx="12" cy="13.3" r="4.3" fill="var(--yellow)"/><circle cx="12" cy="13.3" r="2.6" fill="currentColor"/><rect x="4.2" y="8.6" width="2.4" height="1.4" rx=".5" fill="var(--yellow)"/></svg>',
    'brain': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M9 3.2c1.3 0 2.3.6 3 1.5.7-.9 1.7-1.5 3-1.5 2 0 3.6 1.5 3.8 3.4 1.6.6 2.7 2.1 2.7 3.9 0 1-.3 1.9-.9 2.6.5.6.8 1.4.8 2.3 0 2.1-1.7 3.8-3.8 3.8h-.3c-.5 1.4-1.8 2.3-3.3 2.3-1 0-1.8-.4-2.4-1v-.3l-.4-.2c-.6.6-1.4 1-2.4 1-1.5 0-2.8-.9-3.3-2.3H5.2c-2.1 0-3.8-1.7-3.8-3.8 0-.9.3-1.7.8-2.3-.6-.7-.9-1.6-.9-2.6 0-1.8 1.1-3.3 2.7-3.9C4.2 4.7 6 3.2 9 3.2z"/><path d="M12 5v15M8 8.2c1.2 0 2 .8 2 2M16 8.2c-1.2 0-2 .8-2 2M5.5 12.5c1.5 0 2.5 1 2.5 2.4M18.5 12.5c-1.5 0-2.5 1-2.5 2.4M9.5 16.5h-2M14.5 16.5h2" fill="none" stroke="var(--yellow)" stroke-width="1.4" stroke-linecap="round"/></svg>',
    'agent': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="9" r="4.2"/><path d="M6.6 9a5.4 5.4 0 0 1 10.8 0h-1.5a3.9 3.9 0 0 0-7.8 0z"/><rect x="5.4" y="8" width="2.4" height="4" rx="1"/><rect x="16.2" y="8" width="2.4" height="4" rx="1"/><path d="M17.4 11.5c0 2-1.4 3.2-3.6 3.5" fill="none" stroke="currentColor" stroke-width="1.2"/><path d="M4.5 21.5c0-4 3.3-6.3 7.5-6.3s7.5 2.3 7.5 6.3z"/></svg>',
    'dots': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="5" cy="5" r="2.6"/><circle cx="12" cy="5" r="2.6"/><circle cx="19" cy="5" r="2.6"/><circle cx="5" cy="12" r="2.6"/><circle cx="12" cy="12" r="2.6"/><circle cx="19" cy="12" r="2.6"/><circle cx="5" cy="19" r="2.6"/><circle cx="12" cy="19" r="2.6"/><circle cx="19" cy="19" r="2.6"/></svg>',
    'chevrons': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M1.5 5.5h3.6l5.4 6.5-5.4 6.5H1.5L6.9 12z"/><path d="M8 5.5h3.6l5.4 6.5-5.4 6.5H8l5.4-6.5z"/><path d="M14.5 5.5h3.6l5.4 6.5-5.4 6.5h-3.6l5.4-6.5z"/></svg>',
    'masks': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M10.5 3.5l11.2 1.9c.4 3.6-.1 6.8-1.6 9.4-1.2 2-3 3.2-4.9 3.1-2-.1-3.7-1.5-4.6-3.6-1-2.4-1.1-5.5-.1-10.8z"/><path d="M12.5 8.3l2.3.4M17.3 9.1l2.3.4" stroke="var(--yellow)" stroke-width="1.5" stroke-linecap="round"/><path d="M13.3 12.3c1.6.9 3.3 1.2 5 .8" fill="none" stroke="var(--yellow)" stroke-width="1.5" stroke-linecap="round"/><path fill="currentColor" d="M2.2 8.6l7.6-1.5c.3 2.4.9 4.7 2 6.6-.2 3.6-1.8 6.6-4.6 7.2-2 .4-3.8-.9-4.6-3.3-.7-2.3-.9-5.2-.4-9z"/><path d="M4.4 11.4l2-.4M8.3 10.6l1.6-.3" stroke="var(--yellow)" stroke-width="1.5" stroke-linecap="round"/><path d="M5.3 17.3c1.2-1.2 2.6-1.6 4.1-1.4" fill="none" stroke="var(--yellow)" stroke-width="1.5" stroke-linecap="round"/></svg>',
    'handshake': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M.8 8.6l3.6-2.2 2.9 7.8-3.3 1.6z"/><path d="M23.2 8.6l-3.6-2.2-2.9 7.8 3.3 1.6z"/><path d="M5.4 7.4c1.6-.6 3.3-.7 4.9-.3l2.2-.6c-.9.9-1.9 2.2-2.4 3.4.9.6 2 .4 2.9-.4l1.6-1.4 3.9 6.2-.9 1-1.3-1.2-.9.8 1.4 1.3-1 .9-1.4-1.3-.9.8 1.3 1.3-1 .8-1.3-1.2-.9.8 1 1c-.7.6-1.7.6-2.3-.1L7.4 15z"/><path d="M14.1 6.4c1.5-.2 3 0 4.4.7l-1.9 6.2-3.8-5.6c-.9.8-2 1.2-3 .8.9-1.1 2.6-1.8 4.3-2.1z"/></svg>',
}


def ic(name, cls='', style=''):
    svg = ICONS[name]
    attrs = (' class="%s"' % cls if cls else '') + (' style="%s"' % style if style else '')
    return svg.replace('<svg ', '<svg%s ' % attrs, 1) if attrs else svg


def grid(x, y, w, h, cell, ox, oy, mask, op=1, line=None):
    """شبكة خطوط باهتة: صندوق بإحداثيات الأصل، الخطوط عند x+ox+k*cell، والتلاشي بقناع شعاعي (ينعكس مع الصندوق في العربية)."""
    st = 'top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;--c:%dpx;--ox:%dpx;--oy:%dpx;opacity:%s;-webkit-mask-image:%s;mask-image:%s' % (
        y, x, w, h, cell, ox, oy, op, mask, mask)
    if line:
        st += ';--gl:' + line
    return '<div class="grid" style="%s"></div>' % st


def deco(body):
    return '<svg class="deco" viewBox="0 0 1280 720" aria-hidden="true">%s</svg>' % body


def ib(cls, icon, extra=''):
    return '<div class="ib %s"%s>%s</div>' % (cls, extra, ICONS[icon])


def meta(cls, h, p):
    return '<div class="meta %s"><h3>§%s§</h3><p>§%s§</p></div>' % (cls, h, p)


LOGO = '<div class="logo">%s<p>§LOGO1§<br>§LOGO2§</p></div>' % ICONS['logo']

# ---------- الشرائح ----------
S1 = ('\n    ' + deco('<path d="M893,0 C925,95 1010,215 1100,300 C1160,355 1215,372 1250,368 C1265,366 1275,362 1280,358 L1280,0Z"/><circle cx="0" cy="716" r="44"/>')
      + '\n    ' + grid(600, 0, 680, 600, 98, 90, 103, 'radial-gradient(ellipse 58% 52% at 58% 50%, #000 45%, transparent 100%)')
      + '\n    ' + LOGO
      + '\n    <h1 class="cv-t">§CV1§<br>§CV2§</h1>\n    <p class="cv-s">§CVSUB§</p>'
      + '\n    ' + meta('m1', 'PREP', 'PREPV') + meta('m2', 'PRES', 'PRESV')
      + '\n    <p class="date">§DATE§</p>\n  ')

S2 = ('\n    <h1 class="ttl">§T2§</h1><p class="sub">§SUBH§</p>'
      + '\n    <div class="card c1"><p class="pill">§S2C1§</p><div class="cb"><p>§S2P1§</p><p>§S2P1§</p></div></div>'
      + '\n    <div class="card c2"><p class="pill">§S2C2§</p><div class="cb"><ol class="ol"><li>§S2L1§</li><li>§S2L2§</li><li>§S2L3§</li></ol><p>§S2L3§</p></div></div>'
      + '\n    <div class="card c3"><p class="pill">§S2C3§</p><div class="cb"><ul class="ul"><li>§S2B1§</li><li>§S2L1§</li><li>§ADDTXT§</li><li>§SAMPLE§</li></ul></div></div>'
      + '\n    <div class="band"></div>'
      + '\n    ' + grid(0, 560, 170, 160, 86, 30, 35, 'radial-gradient(ellipse 80% 80% at 30% 50%, #000 40%, transparent 100%)', 1, 'rgb(255 255 255 / .16)')
      + '\n    <div class="stat st1">' + ib('dk', 'coins') + '<p class="v">§V1§</p><p class="l">§L1§</p></div>'
      + '\n    <div class="stat st2">' + ib('dk', 'calendar') + '<p class="v">§V2§</p><p class="l">§L2§</p></div>'
      + '\n    <div class="stat st3">' + ib('dk', 'target') + '<p class="v">§V3§</p><p class="l">§L3§</p></div>\n  ')

S3 = ('\n    <div class="top"></div>' + deco('<circle cx="1245" cy="-40" r="105"/>')
      + '\n    ' + grid(0, 315, 260, 405, 80, 2, 7, 'linear-gradient(to right, #000 55%, transparent 100%)')
      + '\n    <h1 class="ttl">§T3A§<br>§T3B§</h1><p class="sub">§SUBH§</p>'
      + '\n    <p class="big">§BIG3§</p>' + ic('arrow', 'ico flip') + '<p class="bt">§ADDTXT§</p><p class="txt bp">§S3BP§</p>'
      + '\n    <p class="pill p1">§S3K1§</p><p class="pill p2">§S3K2§</p><p class="pill p3">§S3K3§</p>'
      + '\n    <div class="dv" style="inset-inline-start:533px"></div><div class="dv" style="inset-inline-start:894px"></div>'
      + '\n    <p class="txt cp cp1">§S3CP§</p><p class="txt cp cp2">§S3CP§</p><p class="txt cp cp3">§S3CP§</p>'
      + '\n    <div class="bar"><p class="in">§OPP§</p><p class="st">§OPPST§</p></div>\n  ')


def checks(cls, keys):
    return '<ul class="ul ck %s">%s</ul>' % (cls, ''.join('<li>%s<span>§%s§</span></li>' % (ICONS['badge'], k) for k in keys))


S4 = ('\n    <div class="rp"></div>' + deco('<circle cx="35" cy="675" r="152"/>')
      + '\n    ' + grid(940, 0, 340, 200, 86, 95, 25, 'radial-gradient(ellipse 70% 80% at 70% 20%, #000 35%, transparent 100%)', .55)
      + '\n    <h1 class="ttl">§T4§</h1><p class="sub">§SUBH§</p>'
      + '\n    <div class="panel"></div><div class="wc"></div>'
      + '\n    <p class="pill pa">§S4PA§</p><p class="pill pb">§S4PB§</p>'
      + '\n    ' + checks('ka', ['S4A1', 'S4A2', 'S4A3', 'SAMPLE', 'S4A5'])
      + '\n    ' + checks('kb', ['S4B1', 'S4B2', 'S4B3', 'ADDTXT', 'SAMPLE'])
      + '\n    <p class="big">§BIG4§</p>' + ic('arrow', 'ico flip')
      + '\n    <div class="txt bp"><p>§S4P1§</p><p>§S4P2§</p></div>\n  ')

S5 = ('\n    <div class="bot"></div>'
      + '\n    <img class="ph" src="/templates/freeform/sl-project-proposal-powerpoint/assets/presenter.jpg" alt="§ALT5§">'
      + '\n    ' + ib('ib1', 'camera') + ib('ib2', 'brain') + ib('ib3', 'agent')
      + '\n    <div class="dv" style="inset-inline-start:332px"></div><div class="dv" style="inset-inline-start:665px"></div>'
      + '\n    <h2 class="ct k1">§S5H1§</h2><h2 class="ct k2">§S5H2§</h2><h2 class="ct k3">§S5H3§</h2>'
      + '\n    <p class="txt cp k1">§S5P§</p><p class="txt cp k2">§S5P§</p><p class="txt cp k3">§S5P§</p>'
      + '\n    <h1 class="ttl">§T5§</h1><p class="sub">§SUBH§</p><p class="txt bp">§S5BP§</p>\n  ')

S6 = ('\n    ' + deco('<path d="M125,548 C162,546 182,572 177,606 C172,642 140,672 100,673 C68,674 52,650 57,620 C62,584 90,550 125,548Z"/>')
      + '\n    <p class="ql">§S6QL§</p><p class="q">§S6Q§</p>'
      + '\n    <p class="nm">§S6N§</p><p class="rl">§S6R§</p>'
      + '\n    <img class="ph" src="/templates/freeform/sl-project-proposal-powerpoint/assets/quote.jpg" alt="§ALT6§">\n  ')

S7 = ('\n    <div class="bot"></div>' + deco('<ellipse cx="1300" cy="300" rx="97" ry="108"/>')
      + '\n    ' + grid(695, 0, 510, 215, 83, 88, 46, 'radial-gradient(ellipse 55% 70% at 50% 25%, #000 45%, transparent 100%)', .6)
      + '\n    <h1 class="ttl">§T7§</h1><p class="sub">§SUBH§</p>'
      + '\n    <div class="card ca"><p class="pill">§S7IN§</p><div class="cx"><p>§S7P§</p><ul class="ul"><li>§S7B1§</li><li>§S7B2§</li></ul></div></div>'
      + '\n    <div class="card cb2"><p class="pill">§S7OUT§</p><div class="cx"><p>§S7P§</p><ul class="ul"><li>§S7B1§</li><li>§S7B2§</li></ul></div></div>'
      + '\n    ' + ib('', 'dots').replace(ICONS['dots'], '') + ic('arrow', 'ar flip')
      + '\n    <p class="txt bp">§S7BP§</p>\n  ')


def step(n, x):
    return ('<div class="card" style="inset-inline-start:%dpx"><p class="n"><bdi dir="ltr">0%d.</bdi></p><h2 class="ct">§S8H%d§</h2><p class="txt cp">§S8P§</p></div>' % (x, n, n))


S8 = ('\n    <div class="bot"></div>' + deco('<ellipse cx="1290" cy="22" rx="108" ry="116"/>')
      + '\n    ' + grid(600, 150, 400, 210, 98, 63, 122, 'radial-gradient(ellipse 60% 70% at 50% 70%, #000 35%, transparent 100%)', .5)
      + '\n    <h1 class="ttl">§T8§</h1><p class="sub">§SUBH§</p>'
      + '\n    ' + step(1, 71) + step(2, 362) + step(3, 652) + step(4, 943)
      + '\n    <div class="bar"><p class="in">§S8MP§</p><p class="st">§S8MS§</p></div>\n  ')


def row(cells):
    return '<tr>%s</tr>' % ''.join('<td>§%s§</td>' % c for c in cells)


S9 = ('\n    ' + deco('<circle cx="830" cy="822" r="222"/>')
      + '\n    ' + grid(1100, 0, 180, 250, 76, 80, 72, 'radial-gradient(ellipse 80% 70% at 70% 30%, #000 30%, transparent 100%)', .55)
      + '\n    <h1 class="ttl">§T9§</h1><p class="sub">§SUBH§</p>'
      + '\n    <div class="wc"></div>'
      + '\n    <table><colgroup><col style="width:212px"><col style="width:273px"><col></colgroup>'
      + '<thead><tr><th>§S9H1§</th><th>§S9H2§</th><th>§S9H3§</th></tr></thead><tbody>'
      + row(['S9W1', 'S9S1', 'ADDTXT']) + row(['S9W2', 'S9S2', 'SAMPLEP']) + row(['S9W3', 'S9S3', 'S9K3']) + row(['S9W4', 'S9S4', 'S9K4'])
      + '</tbody></table>'
      + '\n    <div class="dc"><p class="pill">§S9WK§</p>'
      + ''.join('<div class="ms m%d"><h3>§S9M%d§</h3><p>§S9MP§</p></div>' % (i, i) for i in (1, 2, 3))
      + '</div>\n  ')

S10 = ('\n    <div class="lp"></div>'
       + '\n    ' + grid(960, 0, 320, 185, 83, 85, 18, 'radial-gradient(ellipse 70% 80% at 60% 20%, #000 35%, transparent 100%)', .55)
       + '\n    ' + ib('', 'dots') + '<h2 class="gt">§S10G1§<br>§S10G2§</h2>'
       + '\n    <div class="gb"><p>§S10P§</p><ol class="ol"><li>§S2L1§</li><li>§S2L2§</li><li>§S2L3§</li></ol><p>§S2L3§</p></div>'
       + '\n    <h1 class="ttl">§T10A§<br>§T10B§</h1><p class="sub">§SUBH§</p>'
       + '\n    <img class="ph f1" src="/templates/freeform/sl-project-proposal-powerpoint/assets/member-1.jpg" alt="§N1§">'
       + '<img class="ph f2" src="/templates/freeform/sl-project-proposal-powerpoint/assets/member-2.jpg" alt="§N2§">'
       + '\n    <p class="nm x1">§N1§</p><p class="rl x1">§R1§</p><p class="nm x2">§N2§</p><p class="rl x2">§R2§</p>\n  ')

UP = '<svg viewBox="0 0 24 20" fill="currentColor" aria-hidden="true"><path d="M12 1l11 18H1z"/></svg>'
DN = '<svg viewBox="0 0 24 20" fill="currentColor" aria-hidden="true"><path d="M12 19L1 1h22z"/></svg>'


def kcard(n, up):
    return ('<div class="card k%d"><p class="v">§S11V%d§</p><p class="dl %s">%s<span>§S11D%d§</span></p><p class="lb">§S11L%d§</p></div>'
            % (n, n, 'up' if up else 'dn', UP if up else DN, n, n))


S11 = ('\n    ' + deco('<path d="M925,370 C962,262 1062,170 1200,136 C1238,127 1264,124 1280,123 L1280,370Z"/>')
       + '\n    ' + grid(840, 150, 200, 120, 79, 20, 18, 'radial-gradient(ellipse 60% 60% at 50% 50%, #000 30%, transparent 100%)', .55)
       + '\n    <h1 class="ttl">§T11§</h1><p class="sub">§SUBH§</p><p class="h2">§S11H§</p>'
       + '\n    <div class="bot"></div>'
       + '\n    ' + kcard(1, True) + kcard(2, True) + kcard(3, True) + kcard(4, False)
       + '\n    ' + ic('arrow', 'ico flip i1') + '<p class="hh hh1">§S11RR§</p>' + ic('arrow', 'ico flip i2') + '<p class="hh hh2">§S11IP§</p>'
       + '\n    <ol class="ol rl">' + ''.join('<li><b>§S11R%dB§</b> §S11R%d§</li>' % (i, i) for i in (1, 2, 3, 4)) + '</ol>'
       + '\n    <div class="txt ip"><p>§S11P1§</p><p>§S11P2§</p></div>\n  ')

S12 = ('\n    ' + grid(600, 60, 173, 660, 85, 63, 40, 'linear-gradient(to right, transparent 0%, #000 60%)', .45)
       + '\n    <img class="ph" src="/templates/freeform/sl-project-proposal-powerpoint/assets/team.jpg" alt="§ALT12§">'
       + deco('<circle cx="818" cy="-40" r="122"/>')
       + '\n    <h1 class="ttl">§T12A§<br>§T12B§</h1><p class="sub">§SUBH§</p>'
       + '\n    ' + ib('ib1', 'chevrons').replace('<svg ', '<svg class="flip" ', 1) + ib('ib2', 'masks') + ib('ib3', 'handshake')
       + '\n    <h2 class="bh h1">§S12H1§</h2><p class="txt bp b1">§S12P§</p>'
       + '\n    <h2 class="bh h2">§S12H2§</h2><p class="txt bp b2">§S12P§</p>'
       + '\n    <h2 class="bh h3">§S12H3§</h2><p class="txt bp b3">§S12P§</p>\n  ')

S13 = ('\n    <div class="bot"></div>' + deco('<ellipse cx="1240" cy="800" rx="272" ry="215"/>')
       + '\n    ' + grid(900, 0, 380, 560, 84, 75, 22, 'radial-gradient(ellipse 70% 60% at 75% 45%, #000 35%, transparent 100%)', .5)
       + '\n    <div class="yc"></div>'
       + '\n    <table><colgroup><col style="width:297px"><col></colgroup><thead><tr><th>§S13H1§</th><th>§S13H2§</th></tr></thead><tbody>'
       + row(['S13R1', 'S13M1']) + row(['S13R2', 'S13M2']) + row(['S13R3', 'S13M3']) + row(['S13R4', 'SAMPLEP'])
       + '</tbody></table>'
       + '\n    <div class="dc"><p class="pill">§S13A§</p><div class="dx"><p>§S13P§</p><ul class="ul"><li>§S7B1§</li><li>§S13B2§</li><li>§S13B3§</li></ul></div></div>'
       + '\n    <h1 class="ttl">§T13§</h1><p class="sub">§SUBH§</p>\n  ')

S14 = ('\n    ' + deco('<path d="M128,412 C170,408 192,440 184,478 C176,516 140,542 104,540 C76,538 64,512 72,482 C80,446 100,414 128,412Z"/><ellipse cx="1338" cy="705" rx="138" ry="178"/>')
       + '\n    ' + grid(960, 0, 320, 600, 97, 100, 103, 'radial-gradient(ellipse 65% 55% at 65% 50%, #000 40%, transparent 100%)')
       + '\n    ' + LOGO
       + '\n    <h1 class="ct">§E1§<br>§E2§<br>§E3§</h1>'
       + '\n    <p class="pill">§THX§</p>'
       + '\n    ' + meta('m1', 'EM', 'EMV') + meta('m2', 'PH', 'PHV') + '\n  ')

# بطاقة السهم في الشريحة 7: شكل أصفر صغير بلا أيقونة
S7 = S7.replace('<div class="ib "></div>', '<div class="ib"></div>')

SLIDES = [re.sub(r'(<p class="pill[^"]*">)(§\w+§)</p>', r'\1<span>\2</span></p>', x) for x in (S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14)]

N = '<bdi dir="ltr">%s</bdi>'
SAMPLE_AR = 'هذا نص توضيحي.'
STR = {
    'en': {
        'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE',
        'CV1': 'PROJECT', 'CV2': 'PROPOSAL', 'CVSUB': 'PRESENTATION TEMPLATE',
        'PREP': 'Prepared for', 'PREPV': 'Company name here', 'PRES': 'Presented by', 'PRESV': 'Strategic Solutions Team', 'DATE': 'October 2040',
        'SUBH': 'Add subheading here', 'ADDTXT': 'Add text here.', 'SAMPLE': 'This is a sample text', 'SAMPLEP': 'This is a sample text.',
        'T2': 'EXECUTIVE SUMMARY', 'S2C1': 'THE CHALLENGE', 'S2C2': 'PROPOSED SOLUTION', 'S2C3': 'EXPECTED OUTCOME',
        'S2P1': 'This is a sample text. Add your desire text here. This is a sample text. Add your desire text here.',
        'S2L1': 'This is a sample text. Add your desire text here.', 'S2L2': 'Add proposed solution here.', 'S2L3': 'This is a sample text.',
        'S2B1': 'Add expected outcome.',
        'V1': '$120.000', 'L1': 'Proposed Investment', 'V2': '6 Months', 'L2': 'Duration', 'V3': '25%', 'L3': 'Target Efficiency',
        'T3A': 'PROBLEM OR', 'T3B': 'OPPORTUNITY', 'BIG3': '70%', 'S3BP': 'This is a sample text. Add your desired text here.',
        'S3K1': 'Disconnected System', 'S3K2': 'Manual Workflows', 'S3K3': 'Delayed Decisions',
        'S3CP': 'This is a sample text. Add your desired text here. This is a sample text. Add your desired text here. Add text here.',
        'OPP': 'Opportunity', 'OPPST': 'Add opportunity statement here. This is a sample text. Add your desired text here.',
        'T4': 'PROJECT OBJECTIVES', 'S4PA': 'OBJECTIVE', 'S4PB': 'SUCCESS INDICATOR',
        'S4A1': 'Accelerate Service Delivery', 'S4A2': 'Improve Process Visibility', 'S4A3': 'Enable Better Decisions', 'S4A5': 'Add your desired text here',
        'S4B1': 'Faster request turnaround', 'S4B2': 'Clear ownership across', 'S4B3': 'More consistent service', 'BIG4': '30%',
        'S4P1': 'Add your desired text here. Add text here. This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here.',
        'S4P2': 'Add text here. Add text here. This is a sample text. Add your desired text here. Add text here. This is a sample text.',
        'ALT5': 'Presenter beside a screen', 'S5H1': 'Request<br>Capture', 'S5H2': 'Smart<br>Routing', 'S5H3': 'Service<br>Resolution',
        'S5P': 'This is a sample text. Add your desire text here. Add text here.', 'T5': 'PROPOSED SOLUTION',
        'S5BP': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here. Add text here.',
        'S6QL': 'Quote Slide', 'S6Q': '“This project will simplify service and strengthen accountability across teams.”',
        'S6N': 'Octov Ole', 'S6R': 'Chief Executive Officer', 'ALT6': 'Portrait of the quoted executive',
        'T7': 'PROJECT SCOPE', 'S7IN': 'IN SCOPE', 'S7OUT': 'OUT OF SCOPE',
        'S7P': 'This is a sample text. Add your desire text here. Add text here. This is a sample text. Add your desire text here.',
        'S7B1': 'This is a sample text. Add your desire text here. Add text here.', 'S7B2': 'Add text here. This is a sample text. Add your desired text here.',
        'S7BP': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here. This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here.',
        'T8': 'PROJECT APPROACH &amp; METHODOLOGY', 'S8H1': 'Requirements<br>Analysis', 'S8H2': 'Development &amp;<br>Configuration',
        'S8H3': 'Testing &amp;<br>Validation', 'S8H4': 'Implementation<br>&amp; Review',
        'S8P': 'This is a sample text. Add your desired text here. This is a sample text. Add text here.',
        'S8MP': 'Method Principle', 'S8MS': 'Start focused. Validate early. Scale what works.',
        'T9': 'PROJECT TIMELINE &amp; MILESTONES', 'S9H1': 'Timing', 'S9H2': 'Stage', 'S9H3': 'Key Milestone',
        'S9W1': 'Weeks 1–2', 'S9W2': 'Weeks 5–7', 'S9W3': 'Weeks 8–9', 'S9W4': 'Weeks 10–12',
        'S9S1': 'Discovery &amp; Assessment', 'S9S2': 'Build &amp; Preparation', 'S9S3': 'Pilot &amp; Validation', 'S9S4': 'Launch &amp; Adoption',
        'S9K3': 'Add your desired text here. Add text here.', 'S9K4': 'This is a sample text. Add text here.',
        'S9WK': '12 WEEKS', 'S9M1': 'MILESTONE 01', 'S9M2': 'MILESTONE 02', 'S9M3': 'MILESTONE 03',
        'S9MP': 'This is a sample text. Add your desire text here. Add text here.',
        'S10G1': 'GOVERNANCE', 'S10G2': 'RHYTHM', 'S10P': 'This is a sample text. Add your desire text here. Add text here. This is a sample text.',
        'T10A': 'PROJECT TEAM &amp;', 'T10B': 'RESPONSIBILITIES', 'N1': 'Daniel Brooksman', 'R1': 'Manager', 'N2': 'Sofia Martinez', 'R2': 'Head of Digital Marketing',
        'T11': 'BUDGET &amp; RESOURCE REQUIREMENTS', 'S11H': 'Investment Aligned To The Work Required',
        'S11V1': '30%', 'S11D1': '+1.2%', 'S11L1': 'Design &amp; Consulting', 'S11V2': '25%', 'S11D2': '+1.1%', 'S11L2': 'Tech Configuration',
        'S11V3': '20%', 'S11D3': '+0.8%', 'S11L3': 'Change Enablement', 'S11V4': '15%', 'S11D4': '-0.2%', 'S11L4': 'Implementation',
        'S11RR': 'Resource Requirements', 'S11IP': 'Investment Principle',
        'S11R1B': 'Project Lead,', 'S11R1': 'add your desire text here. This is a sample text.',
        'S11R2B': 'Process Owner,', 'S11R2': 'this is a sample text. Add your desire text here.',
        'S11R3B': 'Technology Lead,', 'S11R3': 'add text here. This is a sample text.',
        'S11R4B': 'Business Sponsor,', 'S11R4': 'add your desire text here. Add text here.',
        'S11P1': 'Add your desired text here. Add text here. This is a sample text. Add your desired text here. Add text here. This is a sample text.',
        'S11P2': 'This is a sample text. Add your desired text here. Add text here. This is a sample text.',
        'T12A': 'EXPECTED BENEFITS', 'T12B': '&amp; BUSINESS IMPACT', 'ALT12': 'Team working together around a table',
        'S12H1': 'Faster Operations', 'S12H2': 'Better Customer Experience', 'S12H3': 'Stronger Management Visibility',
        'S12P': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. This is a sample text.',
        'S13H1': 'Key Risk', 'S13H2': 'Mitigation', 'S13R1': 'Low user adoption', 'S13R2': 'Scope expansion', 'S13R3': 'Technical dependencies', 'S13R4': 'Timeline pressure',
        'S13M1': 'Add text here. This is a sample text.', 'S13M2': 'This is a sample text. Add text here.', 'S13M3': 'Add your desired text here.',
        'S13A': 'NEXT 3 ACTIONS &amp; APPROVAL',
        'S13P': 'This is a sample text. Add your desire text here. Add text here. This is a sample text. Add text here.',
        'S13B2': 'Add text here. This is a sample text.', 'S13B3': 'Add your desired text here. This is a sample text. Add your desire text here. Add text here.',
        'T13': 'RISKS, NEXT STEPS &amp; APPROVAL',
        'E1': 'Building Better', 'E2': 'Operations', 'E3': 'Together.', 'THX': 'THANK YOU',
        'EM': 'Email', 'EMV': 'Insert your email here', 'PH': 'Phone', 'PHV': '<span dir="ltr">+1 (234) 567 8901</span>',
    },
    'ar': {
        'LOGO1': 'ضع شعار', 'LOGO2': 'شركتك هنا',
        'CV1': 'مقترح', 'CV2': 'المشروع', 'CVSUB': 'قالب عرض تقديمي',
        'PREP': 'أُعدّ لـ', 'PREPV': 'اسم الشركة هنا', 'PRES': 'مقدَّم من', 'PRESV': 'فريق الحلول الاستراتيجية', 'DATE': 'أكتوبر ' + N % '2040',
        'SUBH': 'أضف عنوانًا فرعيًا هنا', 'ADDTXT': 'أضف نصًا هنا.', 'SAMPLE': 'هذا نص توضيحي', 'SAMPLEP': SAMPLE_AR,
        'T2': 'الملخص التنفيذي', 'S2C1': 'التحدي', 'S2C2': 'الحل المقترح', 'S2C3': 'النتيجة المتوقعة',
        'S2P1': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'S2L1': 'هذا نص توضيحي. أضف النص المطلوب هنا.', 'S2L2': 'أضف الحل المقترح هنا.', 'S2L3': SAMPLE_AR,
        'S2B1': 'أضف النتيجة المتوقعة.',
        'V1': N % '$120.000', 'L1': 'الاستثمار المقترح', 'V2': N % '6' + ' أشهر', 'L2': 'المدة', 'V3': N % '25%', 'L3': 'الكفاءة المستهدفة',
        'T3A': 'المشكلة', 'T3B': 'أو الفرصة', 'BIG3': N % '70%', 'S3BP': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'S3K1': 'أنظمة غير مترابطة', 'S3K2': 'إجراءات عمل يدوية', 'S3K3': 'قرارات متأخرة',
        'S3CP': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.',
        'OPP': 'الفرصة', 'OPPST': 'أضف بيان الفرصة هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'T4': 'أهداف المشروع', 'S4PA': 'الهدف', 'S4PB': 'مؤشر النجاح',
        'S4A1': 'تسريع تقديم الخدمة', 'S4A2': 'تحسين وضوح الإجراءات', 'S4A3': 'تمكين قرارات أفضل', 'S4A5': 'أضف النص المطلوب هنا',
        'S4B1': 'إنجاز أسرع للطلبات', 'S4B2': 'وضوح المسؤوليات عبر الفرق', 'S4B3': 'خدمة أكثر اتساقًا', 'BIG4': N % '30%',
        'S4P1': 'أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'S4P2': 'أضف نصًا هنا. أضف نصًا هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي.',
        'ALT5': 'مقدِّمة عرض بجوار شاشة', 'S5H1': 'استقبال<br>الطلبات', 'S5H2': 'التوجيه<br>الذكي', 'S5H3': 'إنجاز<br>الخدمة',
        'S5P': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.', 'T5': 'الحل المقترح',
        'S5BP': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. أضف النص المطلوب هنا. أضف نصًا هنا.',
        'S6QL': 'شريحة اقتباس', 'S6Q': '«سيُبسّط هذا المشروع الخدمة ويعزّز المساءلة بين الفرق.»',
        'S6N': 'أوكتوف أولي', 'S6R': 'الرئيس التنفيذي', 'ALT6': 'صورة شخصية لصاحبة الاقتباس',
        'T7': 'نطاق المشروع', 'S7IN': 'ضمن النطاق', 'S7OUT': 'خارج النطاق',
        'S7P': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'S7B1': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.', 'S7B2': 'أضف نصًا هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'S7BP': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'T8': 'نهج المشروع ومنهجيته', 'S8H1': 'تحليل<br>المتطلبات', 'S8H2': 'التطوير<br>والتهيئة',
        'S8H3': 'الاختبار<br>والتحقق', 'S8H4': 'التنفيذ<br>والمراجعة',
        'S8P': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف نصًا هنا.',
        'S8MP': 'مبدأ المنهجية', 'S8MS': 'ابدأ بتركيز. تحقّق مبكرًا. وسّع ما ينجح.',
        'T9': 'الجدول الزمني للمشروع ومحطاته', 'S9H1': 'التوقيت', 'S9H2': 'المرحلة', 'S9H3': 'المحطة الرئيسية',
        'S9W1': 'الأسابيع ' + N % '1–2', 'S9W2': 'الأسابيع ' + N % '5–7', 'S9W3': 'الأسابيع ' + N % '8–9', 'S9W4': 'الأسابيع ' + N % '10–12',
        'S9S1': 'الاستكشاف والتقييم', 'S9S2': 'البناء والتحضير', 'S9S3': 'التجربة والتحقق', 'S9S4': 'الإطلاق والتبنّي',
        'S9K3': 'أضف النص المطلوب هنا. أضف نصًا هنا.', 'S9K4': 'هذا نص توضيحي. أضف نصًا هنا.',
        'S9WK': N % '12' + ' أسبوعًا', 'S9M1': 'المحطة ' + N % '01', 'S9M2': 'المحطة ' + N % '02', 'S9M3': 'المحطة ' + N % '03',
        'S9MP': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.',
        'S10G1': 'إيقاع', 'S10G2': 'الحوكمة', 'S10P': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي.',
        'T10A': 'فريق المشروع', 'T10B': 'والمسؤوليات', 'N1': 'دانيال بروكسمان', 'R1': 'مدير', 'N2': 'صوفيا مارتينيز', 'R2': 'رئيسة التسويق الرقمي',
        'T11': 'الميزانية ومتطلبات الموارد', 'S11H': 'استثمار متوافق مع العمل المطلوب',
        'S11V1': N % '30%', 'S11D1': N % '+1.2%', 'S11L1': 'التصميم والاستشارات', 'S11V2': N % '25%', 'S11D2': N % '+1.1%', 'S11L2': 'التهيئة التقنية',
        'S11V3': N % '20%', 'S11D3': N % '+0.8%', 'S11L3': 'تمكين التغيير', 'S11V4': N % '15%', 'S11D4': N % '-0.2%', 'S11L4': 'التنفيذ',
        'S11RR': 'متطلبات الموارد', 'S11IP': 'مبدأ الاستثمار',
        'S11R1B': 'قائد المشروع،', 'S11R1': 'أضف النص المطلوب هنا. هذا نص توضيحي.',
        'S11R2B': 'مالك الإجراء،', 'S11R2': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'S11R3B': 'القائد التقني،', 'S11R3': 'أضف نصًا هنا. هذا نص توضيحي.',
        'S11R4B': 'راعي الأعمال،', 'S11R4': 'أضف النص المطلوب هنا. أضف نصًا هنا.',
        'S11P1': 'أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي.',
        'S11P2': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي.',
        'T12A': 'الفوائد المتوقعة', 'T12B': 'والأثر على الأعمال', 'ALT12': 'فريق يعمل معًا حول طاولة',
        'S12H1': 'عمليات أسرع', 'S12H2': 'تجربة عملاء أفضل', 'S12H3': 'رؤية إدارية أوضح',
        'S12P': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. هذا نص توضيحي.',
        'S13H1': 'الخطر الرئيسي', 'S13H2': 'المعالجة', 'S13R1': 'ضعف تبنّي المستخدمين', 'S13R2': 'توسّع النطاق', 'S13R3': 'الاعتماديات التقنية', 'S13R4': 'ضغط الجدول الزمني',
        'S13M1': 'أضف نصًا هنا. هذا نص توضيحي.', 'S13M2': 'هذا نص توضيحي. أضف نصًا هنا.', 'S13M3': 'أضف النص المطلوب هنا.',
        'S13A': 'الإجراءات الثلاثة التالية والاعتماد',
        'S13P': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. أضف نصًا هنا.',
        'S13B2': 'أضف نصًا هنا. هذا نص توضيحي.', 'S13B3': 'أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.',
        'T13': 'المخاطر والخطوات التالية والاعتماد',
        'E1': 'نبني معًا', 'E2': 'عمليات', 'E3': 'أفضل.', 'THX': 'شكرًا لكم',
        'EM': 'البريد الإلكتروني', 'EMV': 'أدخل بريدك الإلكتروني هنا', 'PH': 'الهاتف', 'PHV': '<span dir="ltr">+1 (234) 567 8901</span>',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'projects', 'icon': '📋',
    'name': 'مقترح مشروع', 'nameEn': 'Project Proposal',
    'description': 'أربع عشرة شريحة لمقترح مشروع: الملخص والمشكلة والأهداف والحل والنطاق والمنهجية والجدول والفريق والميزانية والمخاطر',
    'descriptionEn': '14 slides: summary, problem, objectives, solution, scope, method, timeline, team, budget, benefits, risks',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'المشكلة أو الفرصة', 'titleEn': 'Problem or Opportunity', 'needsData': True},
        {'title': 'أهداف المشروع', 'titleEn': 'Project Objectives', 'needsData': True},
        {'title': 'الحل المقترح', 'titleEn': 'Proposed Solution'},
        {'title': 'اقتباس', 'titleEn': 'Quote'},
        {'title': 'نطاق المشروع', 'titleEn': 'Project Scope'},
        {'title': 'نهج المشروع ومنهجيته', 'titleEn': 'Project Approach & Methodology'},
        {'title': 'الجدول الزمني والمحطات', 'titleEn': 'Project Timeline & Milestones', 'needsData': True},
        {'title': 'فريق المشروع والمسؤوليات', 'titleEn': 'Project Team & Responsibilities'},
        {'title': 'الميزانية ومتطلبات الموارد', 'titleEn': 'Budget & Resource Requirements', 'needsData': True},
        {'title': 'الفوائد المتوقعة والأثر', 'titleEn': 'Expected Benefits & Business Impact'},
        {'title': 'المخاطر والخطوات التالية والاعتماد', 'titleEn': 'Risks, Next Steps & Approval'},
        {'title': 'الختام', 'titleEn': 'Closing'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والأشكال الصفراء وشبكة الخطوط، وغيّر النصوص والأرقام فقط (المؤشرات والنسب وجدول الجدول الزمني ومؤشرات الميزانية بلون الحالة مع سهم).',
}
