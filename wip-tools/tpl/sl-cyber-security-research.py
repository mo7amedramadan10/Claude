# -*- coding: utf-8 -*-
# نموذج «بحث الأمن السيبراني»: 12 شريحة بلونين (بنفسجي #7B61FF وداكن #252525) وخط Franklin:
# غلاف برسم توضيحي، ملخص تنفيذي ببطاقات، أهداف ونطاق بصورة، مشهد التهديدات بنسب، منهجية ومسار هجوم
# بخط زمني، جدولا تقييم، بطاقات ثغرات، مصفوفة مخاطر مخططة، توصيات، وأهم الخلاصات.
KEY = 'sl-cyber-security-research'
TITLE = {'ar': 'بحث الأمن السيبراني', 'en': 'Cyber Security Research'}
COMMENT = 'نموذج «بحث الأمن السيبراني»: 12 شريحة بنفسجية/داكنة بعناوين خفيفة كبيرة، بطاقات مدوّرة، خطوط زمنية مرقّمة، جداول مخاطر بألوان الحالة ونصها، ومصفوفة مخاطر بخلايا مخططة. خلفية النقاط زخرفة CSS.'
VARS = '--ink: #333333; --ink-2: #222222; --muted: #666666; --accent: #7B61FF; --lav: #E3DEFF; --dark: #252525; --card: #333333; --bg: #FFFFFF; --hi: #EDB91E; --md: #2DAE76; --cr: #E3343F;'

FONTS = {
    'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800;900&display=swap" rel="stylesheet">',
    'en': '<link href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">',
}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Libre Franklin', 'Franklin Gothic Book', 'Segoe UI', Arial, sans-serif"}

STYLE = """  /* مشترك */
  .frame > * { position: absolute; margin: 0; }
  .ttl { top: 63px; inset-inline-start: 82px; font-size: 60px; font-weight: 300; line-height: 65px; color: var(--ink); letter-spacing: -0.4px; }
  html[lang="ar"] .ttl { font-weight: 400; letter-spacing: 0; line-height: 72px; top: 58px; }
  .sub { inset-inline-start: 83px; font-size: 24px; font-weight: 600; line-height: 29px; color: var(--accent); letter-spacing: -0.3px; }
  html[lang="ar"] .sub { font-weight: 700; letter-spacing: 0; }
  .txt { font-size: 21px; line-height: 29px; color: #555; }
  .s2, .s5, .s8, .s9, .s11, .s12 { background: var(--dark); }
  .s2 .ttl, .s8 .ttl, .s12 .ttl { color: #fff; }
  .ic { display: block; color: var(--accent); }
  .ic svg { width: 100%; height: 100%; display: block; }
  .wcard { top: 17px; inset-inline-start: 15px; width: 1250px; height: 607px; background: #fff; border-radius: 18px; overflow: hidden; }
  /* زخرفة النقاط الموجية */
  .dots { pointer-events: none; background-image: radial-gradient(circle, rgb(123 97 255 / .5) 1.1px, transparent 1.7px); background-size: 7px 7px; }
  .dots.tl { -webkit-mask-image: radial-gradient(ellipse 60% 70% at 0% 15%, #000 0%, rgb(0 0 0 / .35) 45%, transparent 75%); mask-image: radial-gradient(ellipse 60% 70% at 0% 15%, #000 0%, rgb(0 0 0 / .35) 45%, transparent 75%); opacity: .55; }
  .dots.tr { -webkit-mask-image: radial-gradient(ellipse 70% 75% at 100% 10%, #000 0%, rgb(0 0 0 / .35) 45%, transparent 78%); mask-image: radial-gradient(ellipse 70% 75% at 100% 10%, #000 0%, rgb(0 0 0 / .35) 45%, transparent 78%); opacity: .6; }
  html[dir="rtl"] .dots { transform: scaleX(-1); }
  /* شريط الاقتباس */
  .band { top: 601px; inset-inline-start: 65px; width: 1150px; height: 94px; border-radius: 10px; background: var(--accent); }
  .band.dk { background: var(--dark); }
  .band p { position: absolute; top: 0; inset-inline-start: 71px; height: 94px; display: flex; align-items: center; margin: 0; font-size: 19px; color: #fff; }
  .quote { top: 630px; inset-inline-start: 55px; width: 50px; height: 38px; color: #fff; }
  html[dir="rtl"] .quote { transform: scaleX(-1); }
  /* الخط الزمني (5، 9، 11) */
  .num { top: 243px; font-size: 48px; font-weight: 800; line-height: 58px; color: var(--accent); letter-spacing: -0.5px; }
  .num.lt { color: var(--lav); }
  .ln { top: 325px; height: 5px; background: var(--accent); border-radius: 3px; }
  .ln.dash { background: repeating-linear-gradient(90deg, var(--lav) 0 14px, transparent 14px 22px); }
  .dot { width: 22px; height: 22px; margin-top: -11px; margin-inline-start: -11px; top: 327px; border-radius: 50%; background: var(--accent); border: 3px solid #F1EEFF; }
  .dot.big { width: 32px; height: 32px; margin-top: -16px; margin-inline-start: -16px; border-width: 2px; }
  .dot.lt { background: var(--lav); border-color: #F6F4FF; }
  .st-ic { top: 366px; width: 48px; height: 48px; }
  .st-h { top: 436px; font-size: 21px; font-weight: 600; line-height: 26px; color: var(--ink-2); letter-spacing: -0.3px; }
  .st-p { top: 474px; width: 205px; font-size: 19px; line-height: 25px; color: var(--muted); }
  html[lang="ar"] .st-h { font-weight: 700; letter-spacing: 0; }

  /* 1) الغلاف */
  .s1 .logo { top: 55px; inset-inline-start: 84px; width: 66px; height: 72px; }
  .s1 .big { inset-inline-start: 84px; font-size: 104px; font-weight: 900; line-height: 103px; color: var(--ink-2); letter-spacing: -1px; }
  .s1 .b1 { top: 168px; } .s1 .b2 { top: 271px; }
  html[lang="ar"] .s1 .big { font-weight: 800; letter-spacing: 0; }
  html[lang="ar"] .s1 .b1 { top: 160px; } html[lang="ar"] .s1 .b2 { top: 268px; }
  .s1 .pill { top: 395px; inset-inline-start: 45px; width: 623px; height: 136px; border-radius: 22px; background: var(--accent); }
  .s1 .pill span { position: absolute; inset-block: 0; inset-inline-start: 43px; display: flex; align-items: center; font-size: 112px; font-weight: 800; line-height: 1; color: #fff; white-space: nowrap; }
  html[lang="ar"] .s1 .pill span { padding-top: 6px; }
  /* خط الأصل أضيق من Libre Franklin: تضييق أفقي للنسخة الإنجليزية فقط */
  html[lang="en"] .s1 .big { transform: scaleX(.87); transform-origin: 0 50%; white-space: nowrap; }
  html[lang="en"] .s1 .pill span { transform: scaleX(.83); transform-origin: 0 50%; }
  .s1 .pt { top: 545px; inset-inline-start: 80px; font-size: 33px; font-weight: 600; line-height: 40px; color: var(--accent); letter-spacing: 4.4px; }
  html[lang="ar"] .s1 .pt { letter-spacing: 0; font-weight: 700; }
  .s1 .rule { top: 622px; inset-inline-start: 0; width: 720px; height: 1px; background: linear-gradient(90deg, #B9AEFF, rgb(185 174 255 / 0)); }
  html[dir="rtl"] .s1 .rule { transform: scaleX(-1); }
  .s1 .note { top: 656px; inset-inline-start: 83px; font-size: 19px; font-weight: 500; color: var(--ink-2); }
  .s1 .hero { top: 20px; inset-inline-start: 725px; width: 555px; height: 690px; object-fit: cover; }

  /* 2) الملخص التنفيذي */
  .s2 .ttl { width: 330px; }
  .s2 .sub { top: 205px; }
  .s2 .txt { top: 544px; inset-inline-start: 86px; width: 300px; color: #C9C9C9; }
  .s2 .cd { background: var(--card); border-radius: 22px; }
  .s2 .cd > * { position: absolute; margin: 0; }
  .s2 .ca { top: 48px; inset-inline-start: 479px; width: 399px; height: 294px; }
  .s2 .cb { top: 367px; inset-inline-start: 479px; width: 399px; height: 304px; }
  .s2 .cd .ic { width: 56px; height: 56px; }
  .s2 .ca .ic { top: 32px; inset-inline-start: 42px; } .s2 .cb .ic { top: 52px; inset-inline-start: 36px; }
  .s2 .cd h2 { inset-inline-start: 42px; font-size: 23px; font-weight: 600; line-height: 28px; color: #fff; letter-spacing: -0.3px; }
  .s2 .cd p { inset-inline-start: 42px; width: 250px; font-size: 19px; line-height: 25px; color: #BDBDBD; }
  .s2 .ca h2 { top: 126px; } .s2 .ca p { top: 168px; }
  .s2 .cb h2 { top: 143px; } .s2 .cb p { top: 184px; }
  .s2 .kp { inset-inline-start: 899px; width: 354px; height: 193px; }
  .s2 .k1 { top: 48px; background: var(--accent); } .s2 .k2 { top: 263px; } .s2 .k3 { top: 478px; }
  .s2 .kp h2 { top: 46px; inset-inline-start: 47px; font-size: 44px; font-weight: 400; line-height: 52px; color: #fff; letter-spacing: -0.5px; }
  .s2 .kp p { top: 113px; inset-inline-start: 47px; font-size: 21px; line-height: 26px; color: #D4D4D4; }
  .s2 .k1 p { color: #E4DEFF; }
  html[lang="ar"] .s2 .kp h2 { font-weight: 500; letter-spacing: 0; }

  /* 3) الأهداف والنطاق */
  .s3 .ttl { width: 330px; }
  .s3 .sub { top: 282px; }
  .s3 .photo { top: 26px; inset-inline-start: 489px; width: 739px; height: 305px; border-radius: 22px; object-fit: cover; }
  html[dir="rtl"] .s3 .photo { transform: scaleX(-1); }
  .s3 .panel { top: 368px; inset-inline-start: 55px; width: 1170px; height: 305px; border-radius: 24px; background: #F8F8F8; }
  .s3 .pc { top: 301px; inset-inline-start: 898px; width: 308px; height: 397px; border-radius: 22px; background: var(--accent); }
  .s3 .oc { width: 240px; } .s3 .oc > * { position: absolute; margin: 0; }
  .s3 .oc .ic { top: 428px; width: 46px; height: 46px; }
  .s3 .oc h2 { top: 527px; font-size: 21px; font-weight: 600; line-height: 26px; color: var(--ink-2); letter-spacing: -0.3px; white-space: nowrap; }
  .s3 .oc p { top: 566px; width: 205px; font-size: 19px; line-height: 25px; color: var(--muted); }
  .s3 .o1 { inset-inline-start: 85px; } .s3 .o2 { inset-inline-start: 375px; } .s3 .o3 { inset-inline-start: 665px; } .s3 .o4 { inset-inline-start: 955px; }
  .s3 .o4 .ic, .s3 .o4 h2 { color: #fff; } .s3 .o4 p { color: #ECE8FF; }
  html[lang="ar"] .s3 .oc h2 { font-weight: 700; letter-spacing: 0; }

  /* 4) مشهد التهديدات */
  .s4 .dots { top: 0; inset-inline-start: 0; width: 640px; height: 720px; }
  .s4 .ttl { width: 330px; }
  .s4 .sub { top: 282px; }
  .s4 .txt { top: 546px; inset-inline-start: 83px; width: 345px; }
  .s4 .row { inset-inline-start: 562px; width: 686px; height: 148px; border-radius: 18px; background: #F8F8F8; }
  .s4 .row > * { position: absolute; margin: 0; }
  .s4 .r1 { top: 34px; } .s4 .r2 { top: 201px; background: var(--dark); } .s4 .r3 { top: 370px; } .s4 .r4 { top: 539px; }
  .s4 .row .pct { top: 31px; inset-inline-start: 46px; font-size: 72px; font-weight: 300; line-height: 72px; color: var(--accent); letter-spacing: -1px; }
  html[lang="ar"] .s4 .pct { font-weight: 400; letter-spacing: 0; }
  .s4 .row h2 { top: 33px; inset-inline-start: 228px; font-size: 24px; font-weight: 500; line-height: 29px; color: var(--ink-2); letter-spacing: -0.3px; }
  .s4 .row p { top: 73px; inset-inline-start: 228px; width: 410px; font-size: 19px; line-height: 25px; color: var(--muted); }
  .s4 .r2 h2 { color: #fff; } .s4 .r2 p { color: #D0D0D0; }
  html[lang="ar"] .s4 .row h2 { font-weight: 700; letter-spacing: 0; }

  /* 5) و9) المنهجية وسلسلة الهجوم */
  .s5 .ttl, .s9 .ttl, .s11 .ttl { color: var(--ink-2); }
  .s5 .sub, .s9 .sub, .s11 .sub { top: 144px; }
  .s9 .dots { top: 17px; inset-inline-start: 560px; width: 705px; height: 607px; }
  .s9 .wcard, .s11 .wcard { background: #fff; }
  .c1 { inset-inline-start: 90px; } .c2 { inset-inline-start: 383px; } .c3 { inset-inline-start: 685px; } .c4 { inset-inline-start: 977px; }

  /* 6) سطح الهجوم */
  .s6 .dots { top: 0; inset-inline-start: 0; width: 640px; height: 720px; }
  .s6 .ttl { width: 470px; }
  .s6 .sub { top: 208px; }
  .s6 .txt { top: 539px; inset-inline-start: 83px; width: 425px; }
  .s6 .panel { top: 44px; inset-inline-start: 578px; width: 628px; height: 629px; border-radius: 40px; background: #F8F8F8; }
  .s6 table { top: 81px; inset-inline-start: 617px; width: 552px; border-collapse: collapse; }
  .s6 th, .s6 td { padding: 0; padding-inline-start: 19px; text-align: start; }
  .s6 th { height: 67px; background: var(--accent); color: #fff; font-size: 21px; font-weight: 600; letter-spacing: -0.3px; }
  .s6 td { height: 53.6px; font-size: 19px; color: #555; border-bottom: 1px solid #A3A3A3; letter-spacing: 0.1px; }
  .s6 tr:last-child td { border-bottom: 0; }
  .s6 tbody tr:nth-child(even) td { background: #F1EFFB; }
  .s6 th:first-child, .s6 td:first-child { width: 330px; }
  html[lang="ar"] .s6 th { font-weight: 700; letter-spacing: 0; }
  .rk { font-weight: 500; }
  .rk.hi { color: var(--hi); } .rk.md { color: var(--md); } .rk.cr { color: var(--cr); }

  /* 7) الجهات المهددة */
  .s7 .sub { top: 146px; }
  .s7 table { top: 240px; inset-inline-start: 73px; width: 1138px; border-collapse: collapse; }
  .s7 th, .s7 td { padding: 0; padding-inline-start: 20px; text-align: start; width: 33.33%; }
  .s7 th { height: 80px; background: var(--accent); color: #fff; font-size: 23px; font-weight: 600; letter-spacing: -0.3px; }
  .s7 td { height: 61px; font-size: 21px; color: #555; border-bottom: 1px solid #ABABAB; }
  .s7 tr:last-child td { border-bottom: 0; }
  .s7 tbody tr:nth-child(even) td { background: #F7F6FF; }
  .s7 .rk.hi { color: var(--cr); }
  html[lang="ar"] .s7 th { font-weight: 700; letter-spacing: 0; }

  /* 8) تقييم الثغرات */
  .s8 .sub { top: 146px; }
  .s8 .txt { top: 209px; inset-inline-start: 83px; width: 440px; color: #C9C9C9; }
  .s8 .vc { top: 323px; width: 273px; height: 350px; border-radius: 20px; background: var(--card); }
  .s8 .vc > * { position: absolute; margin: 0; }
  .s8 .v1 { inset-inline-start: 58px; } .s8 .v2 { inset-inline-start: 355px; } .s8 .v3 { inset-inline-start: 652px; } .s8 .v4 { inset-inline-start: 949px; }
  .s8 .vc .ic { top: 32px; inset-inline-start: 34px; width: 54px; height: 54px; }
  .s8 .vc h2 { top: 152px; inset-inline-start: 34px; width: 190px; font-size: 24px; font-weight: 600; line-height: 32px; color: #fff; letter-spacing: -0.3px; }
  .s8 .vc p { top: 237px; inset-inline-start: 34px; width: 222px; font-size: 19px; line-height: 25px; color: #B5B5B5; }
  html[lang="ar"] .s8 .vc h2 { font-weight: 700; letter-spacing: 0; }

  /* 10) مصفوفة المخاطر */
  .s10 .dots { top: 0; inset-inline-start: 620px; width: 660px; height: 720px; }
  .s10 .ttl { inset-inline-start: 696px; width: 520px; }
  .s10 .sub { top: 204px; inset-inline-start: 697px; }
  .s10 .cell { width: 99px; height: 100px; display: grid; place-items: center; font-size: 44px; font-weight: 500; color: var(--ink); --c: #F2C94C;
    background: repeating-linear-gradient(45deg, var(--c) 0 1px, transparent 1px 4.5px), repeating-linear-gradient(-45deg, var(--c) 0 1px, transparent 1px 4.5px), #fff; }
  .s10 .y { --c: #F2CB55; } .s10 .r { --c: #C8405A; } .s10 .g { --c: #A9CF72; }
  .s10 .ax { font-size: 19px; color: #ABABAB; font-weight: 500; text-align: center; width: 99px; }
  .s10 .ay { width: 100px; height: 24px; margin-inline-start: -50px; font-size: 19px; color: #ABABAB; text-align: center; transform: rotate(-90deg); inset-inline-start: 64px; line-height: 24px; }
  html[dir="rtl"] .s10 .ay { transform: rotate(90deg); }
  .s10 .lg { width: 22px; height: 22px; inset-inline-start: 83px; }
  .s10 .lt { inset-inline-start: 124px; font-size: 19px; line-height: 24px; color: var(--muted); white-space: nowrap; }
  .s10 .lt b { font-size: 21px; font-weight: 600; color: var(--ink-2); margin-inline-end: 6px; letter-spacing: -0.3px; }
  .s10 .it > * { position: absolute; margin: 0; }
  .s10 .it .n { inset-inline-start: 697px; font-size: 30px; font-weight: 500; line-height: 36px; color: var(--accent); }
  .s10 .it h2 { white-space: nowrap; inset-inline-start: 777px; font-size: 25px; font-weight: 500; line-height: 30px; color: var(--ink-2); letter-spacing: -0.3px; }
  .s10 .it p { inset-inline-start: 777px; font-size: 19px; line-height: 25px; color: var(--muted); white-space: nowrap; }
  html[lang="ar"] .s10 .it h2 { font-weight: 700; letter-spacing: 0; }
  .s10 .sep { top: 416px; inset-inline-start: 704px; width: 503px; height: 1px; background: #D6D6D6; }
  .s10 .dk { top: 537px; inset-inline-start: 667px; width: 553px; height: 121px; border-radius: 14px; background: var(--dark); }
  .s10 .i3 h2 { color: #fff; } .s10 .i3 p { color: #D0D0D0; }

  /* 11) التوصيات */
  .s11 .wcard { height: 686px; }
  .s11 .dots { top: 17px; inset-inline-start: 520px; width: 745px; height: 686px; }
  .s11 .d1 { inset-inline-start: 90px; } .s11 .d2 { inset-inline-start: 483px; } .s11 .d3 { inset-inline-start: 880px; }
  .s11 .h1 { inset-inline-start: 91px; } .s11 .h2 { inset-inline-start: 489px; } .s11 .h3 { inset-inline-start: 887px; }
  .s11 .h1.st-ic { inset-inline-start: 90px; } .s11 .h2.st-ic { inset-inline-start: 478px; } .s11 .h3.st-ic { inset-inline-start: 875px; }
  .bl { list-style: none; padding: 0; }
  .bl li { position: relative; padding-inline-start: 29px; }
  .bl li svg { position: absolute; inset-inline-start: 0; width: 17px; height: 17px; color: #8A8A8A; }
  .s11 .bl { top: 478px; width: 300px; font-size: 19px; line-height: 25px; color: var(--muted); }
  .s11 .bl li { margin-bottom: 8px; } .s11 .bl li svg { top: 3px; }

  /* 12) أهم الخلاصات */
  .s12 .sub { top: 94px; }
  .s12 .ttl { top: 133px; width: 440px; }
  html[lang="ar"] .s12 .ttl { top: 130px; }
  .s12 .qr { top: 332px; inset-inline-start: 88px; width: 80px; height: 80px; }
  .s12 .big { top: 445px; inset-inline-start: 80px; font-size: 104px; font-weight: 300; line-height: 104px; color: var(--accent); letter-spacing: -2px; }
  html[lang="ar"] .s12 .big { font-weight: 400; letter-spacing: 0; }
  .s12 .txt { top: 571px; inset-inline-start: 83px; width: 425px; color: #C9C9C9; }
  .s12 .panel { top: 36px; inset-inline-start: 600px; width: 615px; height: 613px; border-radius: 36px; background: var(--card); }
  .s12 .ph { top: 85px; inset-inline-start: 650px; font-size: 33px; font-weight: 400; line-height: 40px; color: var(--accent); }
  html[lang="ar"] .s12 .ph { font-weight: 500; }
  .s12 .pp { top: 167px; inset-inline-start: 650px; width: 520px; font-size: 21px; line-height: 29px; color: #C2C2C2; }
  .s12 .bl { top: 383px; inset-inline-start: 650px; width: 520px; font-size: 21px; line-height: 29px; color: #C2C2C2; }
  .s12 .bl li { margin-bottom: 8px; padding-inline-start: 30px; } .s12 .bl li svg { top: 4px; color: #9A9A9A; width: 19px; height: 19px; }"""

ICONS = {
    'puzzle': '<svg viewBox="0 0 56 56" fill="currentColor" aria-hidden="true"><path d="M2 14h9a4 4 0 1 1 8 0h7v8a4 4 0 1 0 0 8v8h-8a4 4 0 1 1-8 0H2z"/><path d="M2 40h8a4 4 0 1 0 8 0h8v14H2z" opacity=".9"/><path d="M28 34h8a4 4 0 1 1 8 0h0v18H28z" opacity=".9"/><path d="M30 6.5l8.5-4.6 3.5 6.6a3.6 3.6 0 1 1 6.3 3.3l3.6 6.6-8.6 4.7-2-3.7a3.6 3.6 0 1 0-6.4 3.4l2 3.7-.6.3z"/></svg>',
    'audience': '<svg viewBox="0 0 58 48" fill="currentColor" aria-hidden="true"><rect x="0" y="0" width="58" height="30" rx="1"/><circle cx="12" cy="34" r="4.5" fill="#333"/><circle cx="12" cy="34" r="3.6"/><circle cx="29" cy="34" r="4.5" fill="#333"/><circle cx="29" cy="34" r="3.6"/><circle cx="46" cy="34" r="4.5" fill="#333"/><circle cx="46" cy="34" r="3.6"/><path d="M3 48c0-5 4-8 9-8s9 3 9 8zM20 48c0-5 4-8 9-8s9 3 9 8zM37 48c0-5 4-8 9-8s9 3 9 8z"/></svg>',
    'qr': '<svg viewBox="0 0 44 44" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M0 0h14v14H0zm4 4v6h6V4zM30 0h14v14H30zm4 4v6h6V4zM0 30h14v14H0zm4 4v6h6v-6z"/><path d="M18 0h4v8h-4zM18 12h8v4h-4v6h-4zM0 18h10v4H0zM14 18h4v4h-4zM26 18h8v4h-4v4h-4zM38 18h6v8h-4v-4h-2zM18 26h4v4h4v4h-8zM30 30h4v4h-4zM38 30h6v4h-2v10h-4zM18 38h4v6h-4zM26 38h8v6h-8z"/></svg>',
    'mouse': '<svg viewBox="0 0 46 46" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M23 1c-8 0-14 6-14 14v16c0 8 6 14 14 14s14-6 14-14V15C37 7 31 1 23 1zm-1.3 6h2.6v5.3a3 3 0 0 1 1.7 2.7v4a3 3 0 0 1-1.7 2.7V27h-2.6v-5.3a3 3 0 0 1-1.7-2.7v-4a3 3 0 0 1 1.7-2.7z"/></svg>',
    'phone': '<svg viewBox="0 0 46 52" fill="currentColor" aria-hidden="true"><path d="M20 1h2v4h-2zM14 3l1.7-1 2 3.4-1.7 1zM26 2.4l1.7 1-2 3.4-1.7-1z"/><path fill-rule="evenodd" d="M6 8h22a3 3 0 0 1 3 3v36a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V11a3 3 0 0 1 3-3zm1 5v31h20V13z"/><circle cx="17" cy="23" r="4.5"/><path d="M8.5 37c0-5 4-8 8.5-8s8.5 3 8.5 8z"/><path d="M31 26l5 3c3 2 5 5 5 9v11h-9v-5l-5-4v-6l4 2z"/></svg>',
    'cloudnet': '<svg viewBox="0 0 58 52" fill="none" stroke="currentColor" stroke-width="2.6" aria-hidden="true"><path d="M18 34h22a7 7 0 0 0 0-14 10 10 0 0 0-19-2 8 8 0 0 0-3 16z" fill="currentColor" stroke="none"/><path d="M29 18V6M22 20l-5-8H10M36 20l5-8h7M14 28H4M44 28h10M20 34v8l-6 5M29 34v12M38 34v8l6 5"/><g fill="currentColor" stroke="none"><circle cx="29" cy="5" r="3"/><circle cx="9" cy="12" r="3"/><circle cx="49" cy="12" r="3"/><circle cx="3" cy="28" r="3"/><circle cx="55" cy="28" r="3"/><circle cx="13" cy="48" r="3"/><circle cx="29" cy="48" r="3"/><circle cx="45" cy="48" r="3"/></g></svg>',
    'search': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" aria-hidden="true"><circle cx="19" cy="19" r="14" stroke-width="4"/><path d="M29.5 29.5L44 44" stroke-width="7" stroke-linecap="round"/></svg>',
    'checklist': '<svg viewBox="0 0 40 48" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><rect x="3" y="3" width="34" height="42" rx="2"/><path d="M9 13l2.5 2.5L16 11M9 23l2.5 2.5L16 21M9 33l2.5 2.5L16 31M20 13h12M20 23h12M20 33h12"/></svg>',
    'doc': '<svg viewBox="0 0 40 48" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M3 3h22l12 12v30H3z"/><path d="M25 3v12h12"/><path d="M9 21h22M9 26h22M9 31h22M9 36h22M9 16h10" stroke-width="2.4"/></svg>',
    'finger': '<svg viewBox="0 0 48 54" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M9 10a22 22 0 0 1 30 0M5 22a20 20 0 0 1 38 0M24 14c-9 0-15 6-15 15 0 7 2 13 5 18M24 14c9 0 15 6 15 15v4M33 44c3-4 4-9 4-15a13 13 0 0 0-26 0c0 6 2 11 4 15M24 22c-4 0-7 3-7 7 0 8 3 14 7 19M24 22c4 0 7 3 7 7 0 6-1 11-3 15M24 30c0 7 2 13 6 18"/></svg>',
    'paws': '<svg viewBox="0 0 64 56" fill="currentColor" aria-hidden="true"><ellipse cx="7" cy="12" rx="3.4" ry="4.4"/><ellipse cx="14" cy="5" rx="3.4" ry="4.4"/><ellipse cx="23" cy="6" rx="3.4" ry="4.4"/><ellipse cx="28" cy="14" rx="3.4" ry="4.4"/><path d="M17 13c-6 0-10 9-7 12 2 2 4 0 7 0s5 2 7 0c3-3-1-12-7-12z"/><ellipse cx="35" cy="33" rx="3.4" ry="4.4"/><ellipse cx="42" cy="26" rx="3.4" ry="4.4"/><ellipse cx="51" cy="27" rx="3.4" ry="4.4"/><ellipse cx="57" cy="35" rx="3.4" ry="4.4"/><path d="M46 34c-6 0-10 9-7 12 2 2 4 0 7 0s5 2 7 0c3-3-1-12-7-12z"/></svg>',
    'heart': '<svg viewBox="0 0 50 46" fill="currentColor" aria-hidden="true"><path d="M25 45L5 25C-1 19 0 8 8 4c6-3 13-1 17 5 4-6 11-8 17-5 8 4 9 15 3 21z"/></svg>',
    'tree': '<svg viewBox="0 0 60 60" fill="currentColor" aria-hidden="true"><circle cx="20" cy="16" r="9"/><circle cx="34" cy="10" r="9"/><circle cx="46" cy="20" r="10"/><circle cx="13" cy="28" r="10"/><circle cx="29" cy="24" r="12"/><circle cx="47" cy="32" r="9"/><circle cx="34" cy="34" r="8"/><path d="M27 36h5v22h-5z"/><path d="M28 46l-9-8 2-2 8 7zM31 44l9-9 2 2-10 10z"/></svg>',
    'hands': '<svg viewBox="0 0 60 56" fill="currentColor" aria-hidden="true"><g id="hd"><path d="M30 26l-4-12c-.5-1.5.4-2.4 1.6-2l.8 3-2-9c-.3-1.5 1.5-2 2-.6l2 7-1.5-9c-.2-1.6 1.8-1.8 2.1-.3l1.6 8.6.4-7.8c.1-1.5 2-1.4 2 .1l-.3 8.8 1.8-5.5c.5-1.4 2.3-.8 1.9.6l-3.4 11.3z"/></g><use href="#hd" transform="rotate(72 30 30)"/><use href="#hd" transform="rotate(144 30 30)"/><use href="#hd" transform="rotate(216 30 30)"/><use href="#hd" transform="rotate(288 30 30)"/></svg>',
    'walk': '<svg viewBox="0 0 40 50" fill="currentColor" aria-hidden="true"><circle cx="22" cy="5" r="4.5"/><path d="M18 11l7 1 6 9-3 2-4.5-6-2 9 5 6 3 14h-4l-3-12-5-5-3 10-7 7-3-3 6-6 4-17-3 2-2 7-3-1 3-9z"/></svg>',
    'lock': '<svg viewBox="0 0 36 44" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M9 18v-6a9 9 0 0 1 18 0v6h3a3 3 0 0 1 3 3v19a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V21a3 3 0 0 1 3-3zm4.5-6v6h9v-6a4.5 4.5 0 0 0-9 0zM18 26a3.4 3.4 0 0 0-1.6 6.4V36h3.2v-3.6A3.4 3.4 0 0 0 18 26z"/></svg>',
    'star': '<svg viewBox="0 0 44 42" fill="currentColor" aria-hidden="true"><path d="M22 0l5.2 15.8H44L30.4 25.6 35.6 42 22 32 8.4 42l5.2-16.4L0 15.8h16.8z"/></svg>',
    'fire': '<svg viewBox="0 0 40 54" fill="currentColor" aria-hidden="true"><path d="M21 0c2 9 15 16 15 31 0 12-8 21-17 21S2 46 3 34c1-8 6-12 6-12 0 5 2 9 5 10-3-14 6-22 7-32z"/></svg>',
    'brain': '<svg viewBox="0 0 56 48" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M27 6c-3-4-10-4-12 0-5-1-9 3-8 7-5 2-6 8-3 12-3 4 0 10 5 10 1 4 6 6 10 4 2 3 6 3 8 1V6zM29 6c3-4 10-4 12 0 5-1 9 3 8 7 5 2 6 8 3 12 3 4 0 10-5 10-1 4-6 6-10 4-2 3-6 3-8 1V6z" fill="currentColor"/><path d="M28 47V36M24 46h8M14 15c3 0 5 2 5 5M10 26c3-1 6 0 8 3M39 13c-2 2-3 4-2 7M45 26c-3-1-6 0-8 3M20 33c2 0 4-1 5-3M33 31c1 2 3 3 5 3" stroke="#fff" stroke-width="2.2"/></svg>',
    'crown': '<svg viewBox="0 0 56 46" fill="currentColor" aria-hidden="true"><path d="M8 20l11 9 9-17 9 17 11-9-4 19H12z"/><rect x="12" y="41" width="32" height="5" rx="1"/><circle cx="28" cy="6" r="3.5"/><path d="M3 8l3 6M53 8l-3 6M2 15l5 2M54 15l-5 2" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>',
    'spark': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M10 1c.8 5 3.6 8.2 9 9-5.4.8-8.2 4-9 9-.8-5-3.6-8.2-9-9 5.4-.8 8.2-4 9-9z"/></svg>',
    'quote': '<svg viewBox="0 0 50 38" fill="currentColor" aria-hidden="true"><path d="M0 38V20C0 9 5 2 15 0l2 5c-5 2-7 5-7 10h10v23zM27 38V20c0-11 5-18 15-20l2 5c-5 2-7 5-7 10h10v23z"/></svg>',
    'logo': '<svg viewBox="0 0 66 72" fill="none" aria-hidden="true"><path d="M12 16C14 8 20 6 30 6l18 2c8 1 12 6 11 15l-2 28c-1 10-7 15-17 14l-22-2C9 62 5 57 6 48z" stroke="#D9D2FF" stroke-width="10" stroke-linejoin="round"/></svg>',
}
SP = ICONS['spark']


def ic(name, cls=''):
    return '<span class="ic%s">%s</span>' % ((' ' + cls) if cls else '', ICONS[name])


def h1(k='T'):
    return '<h1 class="ttl">§%s§</h1>' % k


# ---------- 1 الغلاف ----------
S1 = ('\n    ' + '<span class="logo">' + ICONS['logo'] + '</span>'
      + '\n    <h1 class="big b1">§S1A§</h1><p class="big b2">§S1B§</p>'
      + '\n    <div class="pill"><span>§S1C§</span></div>'
      + '\n    <p class="pt">§S1D§</p><div class="rule"></div><p class="note">§S1E§</p>'
      + '\n    <img class="hero" src="/templates/freeform/sl-cyber-security-research/assets/hero.jpg" alt="§S1ALT§">\n  ')

# ---------- 2 الملخص التنفيذي ----------
S2 = ('\n    <h1 class="ttl">§S2T§</h1><p class="sub">§SUB§</p><p class="txt">§S2X§</p>'
      + '\n    <div class="cd ca">' + ic('puzzle') + '<h2>§S2H1§</h2><p>§SMP1§</p></div>'
      + '\n    <div class="cd cb">' + ic('audience') + '<h2>§S2H2§</h2><p>§SMP1§</p></div>'
      + '\n    <div class="cd kp k1"><h2>§S2K1§</h2><p>§S2L1§</p></div>'
      + '\n    <div class="cd kp k2"><h2>§S2K2§</h2><p>§S2L2§</p></div>'
      + '\n    <div class="cd kp k3"><h2>§S2K3§</h2><p>§S2L3§</p></div>\n  ')

# ---------- 3 الأهداف والنطاق ----------
S3 = ('\n    <h1 class="ttl">§S3T§</h1><p class="sub">§SUB§</p>'
      + '\n    <img class="photo" src="/templates/freeform/sl-cyber-security-research/assets/facade.jpg" alt="§S3ALT§">'
      + '\n    <div class="panel"></div><div class="pc"></div>'
      + ''.join('\n    <div class="oc o%d">%s<h2>§S3H%d§</h2><p>§SMP2§</p></div>' % (i, ic(n), i)
                for i, n in enumerate(['qr', 'mouse', 'phone', 'cloudnet'], 1)) + '\n  ')
# الأعمدة الأربعة بإحداثيات مطلقة داخل الإطار (العنصر الأب بلا ارتفاع)
S3 = S3.replace('<div class="oc ', '<div style="top:0;height:0" class="oc ')

# ---------- 4 مشهد التهديدات ----------
S4 = ('\n    <div class="dots tl"></div><h1 class="ttl">§S4T§</h1><p class="sub">§SUB§</p><p class="txt">§S4X§</p>'
      + ''.join('\n    <div class="row r%d"><p class="pct"><bdi dir="ltr">§S4P%d§</bdi></p><h2>§S4H%d§</h2><p>§SMP3§</p></div>' % (i, i, i) for i in range(1, 5)) + '\n  ')


def steps(prefix, icons, cols, light=()):
    h = ''
    for i, (n, c) in enumerate(zip(icons, cols), 1):
        h += ('\n    <p class="num %s%s">§N%d§</p>' % (c, ' lt' if i in light else '', i)
              + '<span class="ic st-ic %s">%s</span>' % (c, ICONS[n])
              + '<h2 class="st-h %s">§%sH%d§</h2><p class="st-p %s">§SMP2§</p>' % (c, prefix, i, c))
    return h


# ---------- 5 المنهجية ----------
S5 = ('\n    <div class="wcard"></div>' + h1('S5T') + '<p class="sub">§SUB§</p>'
      + '\n    <div class="ln" style="inset-inline-start:101px;width:596px"></div><div class="ln dash" style="inset-inline-start:712px;width:476px;height:4px;top:325.5px"></div>'
      + '\n    <span class="dot" style="inset-inline-start:101px"></span><span class="dot" style="inset-inline-start:394px"></span><span class="dot big" style="inset-inline-start:697px"></span><span class="dot lt" style="inset-inline-start:990px"></span>'
      + steps('S5', ['puzzle', 'search', 'checklist', 'doc'], ['c1', 'c2', 'c3', 'c4'], light=(1, 2, 4))
      + '\n    ' + '<span class="quote">' + ICONS['quote'] + '</span>'
      + '<div class="band"><p>§SMP1§</p></div>\n  ')
# ترتيب الطبقات: الشريط تحت علامة الاقتباس
S5 = S5.replace('<span class="quote">' + ICONS['quote'] + '</span><div class="band"><p>§SMP1§</p></div>',
                '<div class="band"><p>§SMP1§</p></div><span class="quote">' + ICONS['quote'] + '</span>')

# ---------- 6 سطح الهجوم ----------
ROWS6 = [('hi', 'HI'), ('md', 'MD'), ('hi', 'HI'), ('md', 'MD'), ('cr', 'CR'), ('hi', 'HI'), ('hi', 'HI'), ('cr', 'CR'), ('hi', 'HI')]
S6 = ('\n    <div class="dots tl"></div>' + h1('S6T') + '<p class="sub">§SUB§</p><p class="txt">§S4X§</p>'
      + '\n    <div class="panel"></div>'
      + '\n    <table><thead><tr><th>§S6C1§</th><th>§S6C2§</th></tr></thead><tbody>'
      + ''.join('<tr><td>§S6R%d§</td><td class="rk %s">§%s§</td></tr>' % (i, c, k) for i, (c, k) in enumerate(ROWS6, 1))
      + '</tbody></table>\n  ')

# ---------- 7 الجهات المهددة ----------
ROWS7 = [('hi', 'HI'), ('md', 'MD'), ('hi', 'HI'), ('md', 'MD')]
S7 = ('\n    ' + h1('S7T') + '<p class="sub">§SUB§</p>'
      + '\n    <table><thead><tr><th>§S7C1§</th><th>§S7C2§</th><th>§S7C3§</th></tr></thead><tbody>'
      + ''.join('<tr><td>§S7A%d§</td><td>§S7M%d§</td><td class="rk %s">§%s§</td></tr>' % (i, i, c, k) for i, (c, k) in enumerate(ROWS7, 1))
      + '</tbody></table>'
      + '\n    <div class="band dk"><p>§SMP1§</p></div>\n  ')

# ---------- 8 تقييم الثغرات ----------
S8 = ('\n    ' + h1('S8T') + '<p class="sub">§SUB§</p><p class="txt">§S8X§</p>'
      + ''.join('\n    <div class="vc v%d">%s<h2>§S8H%d§</h2><p>§SMP4§</p></div>' % (i, ic(n), i)
                for i, n in enumerate(['finger', 'paws', 'heart', 'tree'], 1)) + '\n  ')

# ---------- 9 سلسلة الهجوم ----------
S9 = ('\n    <div class="wcard"></div><div class="dots tr"></div>' + h1('S9T') + '<p class="sub">§SUB§</p>'
      + '\n    <div class="ln" style="inset-inline-start:101px;width:1094px"></div>'
      + ''.join('<span class="dot" style="inset-inline-start:%dpx"></span>' % x for x in (101, 394, 697, 990))
      + steps('S9', ['hands', 'walk', 'lock', 'star'], ['c1', 'c2', 'c3', 'c4'])
      + '\n    <div class="band"><p>§SMP1§</p></div><span class="quote">' + ICONS['quote'] + '</span>\n  ')

# ---------- 10 مصفوفة المخاطر ----------
GRID = ['yrrr', 'gyrr', 'gyyy', 'gggy']
NUMS = {(0, 1): '01', (1, 2): '02', (2, 1): '03', (3, 2): '04'}
XS, YS = (93, 202, 311, 420), (47, 157, 268, 379)
cells = ''
for r, row in enumerate(GRID):
    for c, col in enumerate(row):
        n = NUMS.get((r, c), '')
        cells += '<span class="cell %s" style="top:%dpx;inset-inline-start:%dpx">%s</span>' % (col, YS[r], XS[c], ('<bdi dir="ltr">%s</bdi>' % n) if n else '')
axes = ''.join('<span class="ay" style="top:%dpx">§AY%d§</span>' % (YS[i] + 38, i + 1) for i in range(4))
axes += ''.join('<span class="ax" style="top:492px;inset-inline-start:%dpx">§AX%d§</span>' % (XS[i], i + 1) for i in range(4))
legend = ''.join('<span class="cell lg %s" style="top:%dpx"></span><p class="lt" style="top:%dpx"><b>§LG%d§</b>§LGT§</p>' % (c, t, t - 2, i)
                 for i, (c, t) in enumerate([('g', 562), ('y', 600), ('r', 637)], 1))
ITEMS10 = [(325, 327, 368, ''), (442, 443, 484, ''), (561, 562, 603, ' i3')]
items = ''.join('<div class="it%s" style="top:0;inset-inline-start:0"><p class="n" style="top:%dpx"><bdi dir="ltr">0%d.</bdi></p><h2 style="top:%dpx">§S9H%d§</h2><p style="top:%dpx">§SMP5§</p></div>'
                % (cls, a, i, b, i, c) for i, (a, b, c, cls) in enumerate(ITEMS10, 1))
S10 = ('\n    <div class="dots tr"></div>' + cells + '\n    ' + axes + '\n    ' + legend
       + '\n    <h1 class="ttl">§S10T§</h1><p class="sub">§SUB§</p>'
       + '\n    <div class="sep"></div><div class="dk"></div>\n    ' + items + '\n  ')

# ---------- 11 التوصيات ----------
BUL = ''.join('<li>%s§B%d§</li>' % (SP, i) for i in range(1, 4))
S11 = ('\n    <div class="wcard"></div><div class="dots tr"></div>' + h1('S11T') + '<p class="sub">§SUB§</p>'
       + '\n    <div class="ln" style="inset-inline-start:101px;width:1094px"></div>'
       + ''.join('<span class="dot" style="inset-inline-start:%dpx"></span>' % x for x in (101, 498, 895))
       + ''.join('\n    <p class="num d%d">§N%d§</p><span class="ic st-ic h%d">%s</span><h2 class="st-h h%d">§S11H%d§</h2><ul class="bl h%d">%s</ul>'
                 % (i, i, i, ICONS[n], i, i, i, BUL) for i, n in enumerate(['fire', 'brain', 'crown'], 1)) + '\n  ')

# ---------- 12 أهم الخلاصات ----------
S12 = ('\n    <p class="sub">§SUB§</p>' + h1('S12T')
       + '\n    <span class="ic qr">' + ICONS['qr'] + '</span><p class="big"><bdi dir="ltr">92.58%</bdi></p><p class="txt">§SMP1§</p>'
       + '\n    <div class="panel"></div><h2 class="ph">§S12H§</h2><p class="pp">§S12P§</p>'
       + '\n    <ul class="bl">' + ''.join('<li>%s§C%d§</li>' % (SP, i) for i in range(1, 5)) + '</ul>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

STR = {
    'en': {
        'SUB': 'Add subheading here',
        'SMP1': 'This is a sample text. Insert your desired text here.',
        'SMP2': 'This is a sample text. Insert your text here.',
        'SMP3': 'This is a sample text. Insert your desired text here. Add text here. This is a sample text.',
        'SMP4': 'This is a sample text. Insert your desired text here. Add text here',
        'SMP5': 'This is a sample text. Insert your text here.',
        'S1A': 'CYBER', 'S1B': 'SECURITY', 'S1C': 'RESEARCH', 'S1D': 'PRESENTATION TEMPLATE', 'S1E': 'Add text here',
        'S1ALT': 'Illustration of a security analyst working at a desk with monitors and security icons',
        'S2T': 'Executive Summary', 'S2X': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'S2H1': 'Overview', 'S2H2': 'Business Impact',
        'S2K1': '8 Weeks', 'S2L1': 'Research Period', 'S2K2': '124 Systems', 'S2L2': 'Assets Reviewed',
        'S2K3': '18 Identified', 'S2L3': 'Critical Vulnerabilities',
        'S3T': 'Research Objectives &amp; Scope', 'S3ALT': 'Geometric building facade',
        'S3H1': 'Infrastructure', 'S3H2': 'Applications', 'S3H3': 'Identity', 'S3H4': 'Cloud',
        'S4T': 'Threat Landscape Overview', 'S4X': 'This is a sample text. Insert your desired text here. Add text here. This is a sample text.',
        'S4P1': '34%', 'S4P2': '26%', 'S4P3': '18%', 'S4P4': '11%',
        'S4H1': 'Ransomware', 'S4H2': 'Phishing', 'S4H3': 'Malware', 'S4H4': 'DDoS',
        'S5T': 'Research Methodology Slide', 'N1': '01', 'N2': '02', 'N3': '03', 'N4': '04',
        'S5H1': 'Data Collection', 'S5H2': 'Analysis', 'S5H3': 'Validation', 'S5H4': 'Reporting',
        'S6T': 'Attack Surface Assessment', 'S6C1': 'Asset Category', 'S6C2': 'Risk Level',
        'S6R1': 'Public Web Applications', 'S6R2': 'Internal Application Servers', 'S6R3': 'Cloud Resources',
        'S6R4': 'Employee Endpoints', 'S6R5': 'Database Servers', 'S6R6': 'Email Infrastructure',
        'S6R7': 'VPN Gateways', 'S6R8': 'Active Directory Services', 'S6R9': 'Third-Party Integrations',
        'HI': 'High', 'MD': 'Medium', 'CR': 'Critical',
        'S7T': 'Threat Actor Analysis Slide', 'S7C1': 'Threat Actor', 'S7C2': 'Motivation', 'S7C3': 'Capability',
        'S7A1': 'Cyber Criminals', 'S7A2': 'Insider Threats', 'S7A3': 'Nation-State Groups', 'S7A4': 'Hacktivists',
        'S7M1': 'Financial Gain', 'S7M2': 'Data Theft', 'S7M3': 'Espionage', 'S7M4': 'Reputation Damage',
        'S8T': 'Vulnerability Assessment', 'S8X': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'S8H1': 'Weak Authentication', 'S8H2': 'Outdated Software', 'S8H3': 'Excessive User Privileges', 'S8H4': 'Inconsistent Security',
        'S9T': 'Attack Chain Analysis', 'S9H1': 'Initial Access', 'S9H2': 'Execution', 'S9H3': 'Persistence', 'S9H4': 'Impact',
        'S10T': 'Risk Assessment Matrix Slide',
        'AY1': 'High', 'AY2': 'Med', 'AY3': 'Med', 'AY4': 'Low', 'AX1': 'Low', 'AX2': 'Med', 'AX3': 'Med', 'AX4': 'High',
        'LG1': 'Low:', 'LG2': 'Med:', 'LG3': 'High:', 'LGT': 'This is a sample text. Insert text here.',
        'S11T': 'Recommendations Slide', 'S11H1': 'Immediate Actions', 'S11H2': 'Mid-Term Improvements', 'S11H3': 'Long-Term Strategy',
        'B1': 'This is a sample text. Insert your text here.', 'B2': 'This is a sample text.', 'B3': 'Add text here. This is a sample text. Insert your text.',
        'S12T': 'Key Takeaways Slide', 'S12H': 'Immediate Actions',
        'S12P': 'This is a sample text. This is a sample text. Add your text here. This is a sample text. Insert your desired text here. Add text here. This is a sample text. Insert your desired text here. This is a sample text. This is a sample text. Add your text here.',
        'C1': 'This is a sample text. Insert your text here.', 'C2': 'This is a sample text. Add your text here.',
        'C3': 'Add text here. This is a sample text. Insert your text here. Add text here. Add your text.',
        'C4': 'Add text here. This is a sample text. Insert your text here.',
    },
    'ar': {
        'SUB': 'أضف عنوانًا فرعيًا هنا',
        'SMP1': 'هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'SMP2': 'هذا نص توضيحي. أدخل نصك هنا.',
        'SMP3': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي.',
        'SMP4': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف النص هنا',
        'SMP5': 'هذا نص توضيحي. أدخل نصك هنا.',
        'S1A': 'الأمن', 'S1B': 'السيبراني', 'S1C': 'أبحاث', 'S1D': 'قالب عرض تقديمي', 'S1E': 'أضف النص هنا',
        'S1ALT': 'رسم توضيحي لمحلل أمني يعمل على مكتب أمامه شاشات وأيقونات حماية',
        'S2T': 'الملخص التنفيذي', 'S2X': 'هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'S2H1': 'نظرة عامة', 'S2H2': 'الأثر على الأعمال',
        'S2K1': '<bdi dir="ltr">8</bdi> أسابيع', 'S2L1': 'مدة البحث', 'S2K2': '<bdi dir="ltr">124</bdi> نظامًا', 'S2L2': 'الأصول التي رُوجعت',
        'S2K3': '<bdi dir="ltr">18</bdi> مكتشفة', 'S2L3': 'الثغرات الحرجة',
        'S3T': 'أهداف البحث ونطاقه', 'S3ALT': 'واجهة مبنى بنقوش هندسية',
        'S3H1': 'البنية التحتية', 'S3H2': 'التطبيقات', 'S3H3': 'الهوية', 'S3H4': 'السحابة',
        'S4T': 'نظرة عامة على مشهد التهديدات', 'S4X': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي.',
        'S4P1': '34%', 'S4P2': '26%', 'S4P3': '18%', 'S4P4': '11%',
        'S4H1': 'برمجيات الفدية', 'S4H2': 'التصيّد الاحتيالي', 'S4H3': 'البرمجيات الخبيثة', 'S4H4': 'حجب الخدمة الموزّع',
        'S5T': 'منهجية البحث', 'N1': '01', 'N2': '02', 'N3': '03', 'N4': '04',
        'S5H1': 'جمع البيانات', 'S5H2': 'التحليل', 'S5H3': 'التحقق', 'S5H4': 'إعداد التقارير',
        'S6T': 'تقييم سطح الهجوم', 'S6C1': 'فئة الأصول', 'S6C2': 'مستوى الخطورة',
        'S6R1': 'تطبيقات الويب العامة', 'S6R2': 'خوادم التطبيقات الداخلية', 'S6R3': 'الموارد السحابية',
        'S6R4': 'أجهزة الموظفين الطرفية', 'S6R5': 'خوادم قواعد البيانات', 'S6R6': 'البنية التحتية للبريد',
        'S6R7': 'بوابات الشبكة الافتراضية الخاصة', 'S6R8': 'خدمات الدليل النشط', 'S6R9': 'تكاملات الأطراف الثالثة',
        'HI': 'مرتفع', 'MD': 'متوسط', 'CR': 'حرج',
        'S7T': 'تحليل الجهات المهدِّدة', 'S7C1': 'الجهة المهدِّدة', 'S7C2': 'الدافع', 'S7C3': 'القدرة',
        'S7A1': 'المجرمون الإلكترونيون', 'S7A2': 'التهديدات الداخلية', 'S7A3': 'مجموعات تابعة لدول', 'S7A4': 'الناشطون المخترقون',
        'S7M1': 'المكسب المالي', 'S7M2': 'سرقة البيانات', 'S7M3': 'التجسس', 'S7M4': 'الإضرار بالسمعة',
        'S8T': 'تقييم الثغرات', 'S8X': 'هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'S8H1': 'ضعف المصادقة', 'S8H2': 'برمجيات قديمة', 'S8H3': 'صلاحيات مفرطة للمستخدمين', 'S8H4': 'أمن غير متّسق',
        'S9T': 'تحليل سلسلة الهجوم', 'S9H1': 'الوصول الأولي', 'S9H2': 'التنفيذ', 'S9H3': 'الاستمرار', 'S9H4': 'الأثر',
        'S10T': 'مصفوفة تقييم المخاطر',
        'AY1': 'مرتفع', 'AY2': 'متوسط', 'AY3': 'متوسط', 'AY4': 'منخفض', 'AX1': 'منخفض', 'AX2': 'متوسط', 'AX3': 'متوسط', 'AX4': 'مرتفع',
        'LG1': 'منخفض:', 'LG2': 'متوسط:', 'LG3': 'مرتفع:', 'LGT': 'هذا نص توضيحي. أدخل النص هنا.',
        'S11T': 'التوصيات', 'S11H1': 'إجراءات فورية', 'S11H2': 'تحسينات متوسطة المدى', 'S11H3': 'استراتيجية طويلة المدى',
        'B1': 'هذا نص توضيحي. أدخل نصك هنا.', 'B2': 'هذا نص توضيحي.', 'B3': 'أضف النص هنا. هذا نص توضيحي. أدخل نصك.',
        'S12T': 'أهم الخلاصات', 'S12H': 'إجراءات فورية',
        'S12P': 'هذا نص توضيحي. هذا نص توضيحي. أضف نصك هنا. هذا نص توضيحي. أدخل النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي. أضف نصك هنا.',
        'C1': 'هذا نص توضيحي. أدخل نصك هنا.', 'C2': 'هذا نص توضيحي. أضف نصك هنا.',
        'C3': 'أضف النص هنا. هذا نص توضيحي. أدخل نصك هنا. أضف النص هنا. أضف نصك.',
        'C4': 'أضف النص هنا. هذا نص توضيحي. أدخل نصك هنا.',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'ops', 'icon': '🛡️',
    'name': 'بحث الأمن السيبراني', 'nameEn': 'Cyber Security Research',
    'description': '12 شريحة: غلاف، ملخص تنفيذي، أهداف، تهديدات، منهجية، جدولا مخاطر، ثغرات، مصفوفة مخاطر، توصيات، خلاصات',
    'descriptionEn': '12 slides: cover, summary, objectives, threats, methodology, risk tables, vulnerabilities, matrix, takeaways',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'الملخص التنفيذي (مؤشرات)', 'titleEn': 'Executive Summary (KPIs)', 'needsData': True},
        {'title': 'أهداف البحث ونطاقه', 'titleEn': 'Research Objectives & Scope'},
        {'title': 'مشهد التهديدات (نسب)', 'titleEn': 'Threat Landscape (shares)', 'needsData': True},
        {'title': 'منهجية البحث', 'titleEn': 'Research Methodology'},
        {'title': 'تقييم سطح الهجوم (جدول)', 'titleEn': 'Attack Surface Assessment (table)', 'needsData': True},
        {'title': 'تحليل الجهات المهدِّدة (جدول)', 'titleEn': 'Threat Actor Analysis (table)', 'needsData': True},
        {'title': 'تقييم الثغرات', 'titleEn': 'Vulnerability Assessment'},
        {'title': 'تحليل سلسلة الهجوم', 'titleEn': 'Attack Chain Analysis'},
        {'title': 'مصفوفة تقييم المخاطر', 'titleEn': 'Risk Assessment Matrix', 'needsData': True},
        {'title': 'التوصيات', 'titleEn': 'Recommendations'},
        {'title': 'أهم الخلاصات (مؤشر)', 'titleEn': 'Key Takeaways (KPI)', 'needsData': True},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ مستويات الخطورة في الجداول أصناف hi/md/cr بلونها ونصها معًا، وخلايا مصفوفة المخاطر أصناف g/y/r.',
}
