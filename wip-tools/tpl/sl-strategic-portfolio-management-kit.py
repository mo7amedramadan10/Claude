# -*- coding: utf-8 -*-
# نموذج «حقيبة الإدارة الاستراتيجية للمحافظ»: اثنتا عشرة شريحة داكنة بلمسات خضراء وزرقاء — غلاف، ركائز، تسلسل، تخصيص رأس المال، مصفوفة، مؤشرات، جدول قرارات، أرباع، تبنٍّ، رسم خطي، حوكمة، ختام.
KEY = 'sl-strategic-portfolio-management-kit'
TITLE = {'ar': 'حقيبة الإدارة الاستراتيجية للمحافظ', 'en': 'Strategic Portfolio Management Kit'}
COMMENT = 'نموذج «حقيبة الإدارة الاستراتيجية للمحافظ»: خلفية كحلية داكنة، بطاقات كحلية مدوّرة، خط أخضر متلاشٍ فوق العناوين، أرقام زرقاء سماوية، رسم حلقي (chart-data) ورسم خطي (chart-data-2) يُرسمان بـ JS، وثلاث صور مقصوصة من الأصل.'
VARS = ('--ink: #FFFFFF; --ink-2: #B9C1CB; --accent: #38BEF8; --bg: #0A1624;'
        ' --card: #102238; --green: #4FDB82; --green-2: #B9F1CC; --teal: #13C28C; --blue: #38BEF8; --navy: #030367; --rule: #2A3A50;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/' + 'sl-strategic-portfolio-management-kit' + '/assets/'

STYLE = """  .frame { color: var(--ink); }
  /* عناصر مشتركة */
  .gl { position: absolute; width: 94px; height: 5px; border-radius: 3px; background: linear-gradient(to right, var(--teal), rgb(19 194 140 / 0)); }
  html[dir="rtl"] .gl { background: linear-gradient(to left, var(--teal), rgb(19 194 140 / 0)); }
  .h { position: absolute; margin: 0; font-size: 47px; font-weight: 400; line-height: 64px; color: #fff; white-space: nowrap; }
  .h b { font-weight: 700; }
  html[lang="ar"] .h { font-size: 46px; line-height: 66px; }
  .pg { position: absolute; margin: 0; font-size: 17.5px; line-height: 25.6px; color: var(--ink-2); }
  html[lang="ar"] .pg { font-size: 18px; line-height: 27px; }
  .card { position: absolute; background: var(--card); }
  .ico { color: var(--blue); } .ico svg { width: 100%; height: 100%; display: block; }
  .logo { position: absolute; display: flex; align-items: center; gap: 18px; }
  .logo svg { width: 38px; height: 42px; flex: none; }
  .logo span { font-size: 16px; line-height: 20px; letter-spacing: 2.2px; color: #fff; }
  html[lang="ar"] .logo span { letter-spacing: 0; font-size: 17px; line-height: 22px; }
  .decor { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .decor { transform: scaleX(-1); }
  /* 1 الغلاف */
  .s1 .logo { top: 62px; inset-inline-start: 93px; }
  .s1 .gl { top: 198px; inset-inline-start: 87px; width: 224px; }
  .s1 .h { top: 310px; inset-inline-start: 82px; font-size: 66px; line-height: 86px; font-weight: 700; }
  html[lang="ar"] .s1 .h { font-size: 62px; line-height: 88px; top: 304px; }
  .s1 .pill { position: absolute; top: 506px; inset-inline-start: 80px; width: 498px; height: 61px; border-radius: 9px; background: linear-gradient(to right, #0D8565, #064B55 45%, #060C46); display: flex; align-items: center; padding-inline-start: 23px; font-size: 29px; letter-spacing: 4.6px; color: #fff; }
  html[dir="rtl"] .s1 .pill { background: linear-gradient(to left, #0D8565, #064B55 45%, #060C46); letter-spacing: 0; font-size: 30px; }
  .s1 .pg { top: 601px; inset-inline-start: 83px; width: 640px; }
  /* 2 الركائز الخمس */
  .s2 .photo { position: absolute; top: 40px; inset-inline-start: 0; width: 375px; height: 358px; object-fit: cover; border-radius: 0 24px 24px 0; }
  /* الصورة تنعكس في العربية حتى يبقى جزؤها المغطّى بالبطاقة الأولى تحت البطاقة */
  html[dir="rtl"] .s2 .photo { transform: scaleX(-1); }
  .s2 .card { width: 288px; height: 265px; border-radius: 30px; }
  .s2 .num { position: absolute; top: 4px; inset-inline-start: 38px; font-size: 82px; font-weight: 700; line-height: 100px; color: #1C2C43; }
  .s2 .ibox { position: absolute; top: 20px; inset-inline-end: 30px; width: 59px; height: 54px; border: 1.5px solid #3AACDF; border-radius: 7px; padding: 13px 16px; }
  .s2 .card h2 { position: absolute; top: 95px; inset-inline-start: 48px; margin: 0; font-size: 19.5px; font-weight: 700; line-height: 25px; }
  .s2 .card p { position: absolute; top: 156px; inset-inline-start: 48px; margin: 0; font-size: 17.5px; line-height: 26px; color: var(--ink-2); }
  .s2 .k1 { top: 82px; inset-inline-start: 297px; } .s2 .k2 { top: 82px; inset-inline-start: 608px; } .s2 .k3 { top: 84px; inset-inline-start: 920px; }
  .s2 .k4 { top: 378px; inset-inline-start: 611px; } .s2 .k5 { top: 378px; inset-inline-start: 923px; }
  .s2 .gl { top: 445px; inset-inline-start: 82px; }
  .s2 .h { top: 478px; inset-inline-start: 82px; }
  /* 3 التسلسل */
  .s3 .card { top: 55px; inset-inline-start: 76px; width: 677px; height: 610px; border-radius: 50px; }
  .s3 .it { position: absolute; inset-inline-start: 142px; width: 560px; }
  .s3 .it .ico { position: absolute; top: 4px; inset-inline-start: 0; width: 38px; height: 38px; }
  .s3 .it h2 { margin: 0 0 6px; padding-inline-start: 65px; font-size: 21.5px; font-weight: 700; line-height: 30px; }
  .s3 .it p { margin: 0; padding-inline-start: 65px; font-size: 17.5px; line-height: 26px; color: var(--ink-2); }
  .s3 .i1 { top: 122px; } .s3 .i2 { top: 311px; } .s3 .i3 { top: 500px; }
  .s3 .sep { position: absolute; inset-inline-start: 138px; width: 553px; height: 1px; background: var(--rule); }
  .s3 .gl { top: 69px; inset-inline-start: 838px; }
  .s3 .h { top: 104px; inset-inline-start: 836px; font-size: 52px; line-height: 63px; font-weight: 300; }
  html[lang="ar"] .s3 .h { font-size: 48px; font-weight: 400; }
  .s3 .pg { top: 366px; inset-inline-start: 834px; width: 320px; }
  /* 4 تخصيص رأس المال */
  .gl.top { top: 45px; inset-inline-start: 82px; }
  .h.top { top: 80px; inset-inline-start: 82px; }
  .s4 .donut { position: absolute; top: 210px; inset-inline-start: 60px; width: 464px; height: 464px; }
  .s4 .ctr { position: absolute; top: 406px; inset-inline-start: 192px; width: 200px; text-align: center; }
  .s4 .ctr b { display: block; font-size: 34px; line-height: 42px; font-weight: 700; }
  .s4 .ctr span { display: block; margin-top: 4px; font-size: 18px; color: var(--ink-2); }
  .s4 .pg { top: 203px; inset-inline-start: 539px; width: 665px; }
  .s4 .hz { position: absolute; inset-inline-start: 578px; width: 640px; }
  .s4 .hz .tag { display: inline-block; height: 36px; padding: 0 13px; border-radius: 6px; font-size: 18.5px; font-weight: 700; line-height: 36px; color: #0F1722; vertical-align: middle; }
  .s4 .hz h2 { display: inline; margin: 0; margin-inline-start: 8px; font-size: 20.5px; font-weight: 700; vertical-align: middle; }
  .s4 .hz p { margin: 6px 0 0; padding-inline-start: 24px; font-size: 17.5px; line-height: 25px; color: var(--ink-2); }
  .s4 .z1 { top: 342px; } .s4 .z2 { top: 454px; } .s4 .z3 { top: 566px; }
  .s4 .z1 .tag { background: var(--green); } .s4 .z2 .tag { background: var(--green-2); } .s4 .z3 .tag { background: #fff; }
  /* 5 مصفوفة المفاضلة */
  .s5 .hd { position: absolute; width: 470px; }
  .s5 .hd .ico { position: absolute; top: 0; inset-inline-start: -48px; width: 34px; height: 24px; }
  .s5 .hd h2 { margin: 0; font-size: 21.5px; font-weight: 700; line-height: 30px; }
  .s5 .hd p { margin: 4px 0 0; font-size: 17.5px; line-height: 26px; color: var(--ink-2); }
  .s5 .hd1 { top: 203px; inset-inline-start: 126px; } .s5 .hd2 { top: 206px; inset-inline-start: 735px; }
  .s5 .hd2 .ico { color: var(--teal); }
  html[dir="rtl"] .s5 .hd .ico svg { transform: scaleX(-1); }
  .s5 .card { top: 337px; width: 579px; height: 347px; border-radius: 30px; }
  .s5 .c1 { inset-inline-start: 46px; } .s5 .c2 { inset-inline-start: 655px; }
  .s5 ul { position: absolute; top: 50px; inset-inline-start: 61px; width: 470px; margin: 0; padding: 0; list-style: none; }
  .s5 li { position: relative; padding-inline-start: 24px; margin-bottom: 32px; font-size: 19.5px; line-height: 29px; }
  .s5 li .ico { position: absolute; top: 6px; inset-inline-start: 0; width: 17px; height: 17px; }
  .s5 .c2 li .ico { color: #2BD088; }
  /* 6 المؤشرات الحيوية */
  .s6 .h { top: 80px; inset-inline-start: 82px; }
  .s6 .p1 { top: 456px; inset-inline-start: 83px; width: 380px; } .s6 .p2 { top: 558px; inset-inline-start: 83px; width: 380px; }
  .s6 .card { width: 337px; height: 283px; border-radius: 22px; }
  .s6 .k1 { top: 62px; inset-inline-start: 529px; } .s6 .k2 { top: 62px; inset-inline-start: 884px; } .s6 .k3 { top: 360px; inset-inline-start: 529px; } .s6 .k4 { top: 360px; inset-inline-start: 884px; }
  .s6 .big { position: absolute; top: 40px; inset-inline-start: 36px; font-size: 72px; font-weight: 700; line-height: 96px; color: var(--blue); letter-spacing: -1px; }
  .s6 .card h2 { position: absolute; top: 144px; inset-inline-start: 37px; margin: 0; font-size: 19.5px; font-weight: 700; line-height: 30px; }
  .s6 .card p { position: absolute; top: 193px; inset-inline-start: 39px; width: 270px; margin: 0; font-size: 17.5px; line-height: 26px; color: var(--ink-2); }
  /* 7 جدول القرارات */
  .s7 .band { position: absolute; top: 437px; inset-inline-start: 0; width: 1280px; height: 283px; background: var(--card); }
  .s7 table { position: absolute; top: 208px; inset-inline-start: 73px; width: 1143px; border-collapse: collapse; table-layout: fixed; }
  .s7 th, .s7 td { height: 81px; padding: 0; font-size: 18px; line-height: 26px; text-align: start; }
  .s7 th { background: var(--navy); font-size: 19.5px; font-weight: 700; }
  .s7 td { background: var(--bg); }
  .s7 .t1 { padding-inline-start: 29px; } .s7 .t4, .s7 .t5 { padding-inline-start: 13px; } .s7 .t2, .s7 .t3 { text-align: center; }
  .s7 .st { display: inline-block; width: 99px; height: 38px; border-radius: 19px; border: 1.3px solid; font-size: 17px; line-height: 35px; text-align: center; color: #E6E6E6; }
  .s7 .ok { border-color: #2FA88A; background: #0F2E2C; } .s7 .warn { border-color: #D59A2B; background: #2A240E; } .s7 .bad { border-color: #B0262E; background: #2B1720; }
  .s7 .pg { top: 635px; inset-inline-start: 89px; width: 1080px; }
  /* 8 أرباع السنة */
  .s8 .decor .base { fill: url(#pk-bg8); }
  .s8 .q { position: absolute; top: 288px; width: 230px; }
  .s8 .q .ico { width: 54px; height: 52px; margin-inline-start: 4px; color: var(--green); }
  .s8 .q .qn { margin: 30px 0 0; font-size: 72px; font-weight: 700; line-height: 86px; color: var(--blue); letter-spacing: -1px; }
  html[lang="ar"] .s8 .q .qn { font-size: 60px; letter-spacing: 0; }
  .s8 .q h2 { margin: 33px 0 2px; font-size: 19.5px; font-weight: 700; line-height: 26px; }
  .s8 .q p { margin: 0; width: 182px; font-size: 17.5px; line-height: 25.5px; color: var(--ink-2); }
  .s8 .q1 { inset-inline-start: 77px; } .s8 .q2 { inset-inline-start: 405px; } .s8 .q3 { inset-inline-start: 735px; } .s8 .q4 { inset-inline-start: 1041px; }
  /* 9 التبنّي */
  .s9 .photo { position: absolute; top: 47px; inset-inline-start: 41px; width: 1198px; height: 365px; object-fit: cover; border-radius: 18px 18px 0 0; }
  .s9 .gl { top: 484px; inset-inline-start: 82px; }
  .s9 .h { top: 518px; inset-inline-start: 82px; }
  .s9 .p1 { top: 489px; inset-inline-start: 674px; width: 520px; } .s9 .p2 { top: 591px; inset-inline-start: 674px; width: 520px; }
  /* 10 الرسم الخطي */
  .s10 .pg { top: 190px; inset-inline-start: 83px; width: 1080px; }
  .s10 .chart { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  /* 11 الحوكمة */
  .s11 .photo { position: absolute; top: 0; inset-inline-end: 0; width: 551px; height: 720px; object-fit: cover; border-start-start-radius: 34px; border-end-start-radius: 34px; }
  .s11 .h { top: 80px; inset-inline-start: 82px; }
  .s11 .p1 { top: 268px; inset-inline-start: 83px; width: 480px; } .s11 .p2 { top: 370px; inset-inline-start: 83px; width: 480px; }
  .s11 .ft { position: absolute; top: 512px; width: 290px; }
  .s11 .ft .ico { width: 42px; height: 30px; }
  .s11 .ft h2 { margin: 16px 0 4px; font-size: 19.5px; font-weight: 700; line-height: 26px; }
  .s11 .ft p { margin: 0; font-size: 17.5px; line-height: 25px; color: var(--ink-2); }
  .s11 .f1 { inset-inline-start: 83px; } .s11 .f2 { inset-inline-start: 376px; }
  /* 12 الختام */
  .s12 .logo { top: 76px; inset-inline-start: 527px; }
  .s12 .pill { position: absolute; top: 235px; inset-inline-start: 534px; width: 236px; height: 51px; border-radius: 26px; background: linear-gradient(to right, #060C6A, #0A5A80 55%, #0DBE88); display: grid; place-items: center; font-size: 25px; letter-spacing: 4px; color: #fff; }
  html[dir="rtl"] .s12 .pill { background: linear-gradient(to left, #060C6A, #0A5A80 55%, #0DBE88); letter-spacing: 0; }
  .s12 .h { top: 312px; inset-inline-start: 0; width: 1280px; text-align: center; font-size: 72px; line-height: 88px; font-weight: 300; }
  html[lang="ar"] .s12 .h { font-size: 64px; font-weight: 400; }
  .s12 .ct { position: absolute; top: 600px; display: flex; align-items: center; gap: 18px; font-size: 18px; color: var(--ink-2); }
  .s12 .ct .ico { width: 30px; height: 26px; color: var(--teal); }
  .s12 .e { inset-inline-start: 381px; } .s12 .t { inset-inline-start: 691px; }"""

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="pk-g1" x1="0" y1=".15" x2="1" y2=".85"><stop offset="0" stop-color="#12BE88"/><stop offset=".3" stop-color="#0C7E60"/><stop offset=".62" stop-color="#0A1624" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="pk-b1" x1="1" y1=".8" x2=".1" y2=".2"><stop offset="0" stop-color="#0B7DBA"/><stop offset=".3" stop-color="#0A4C76"/><stop offset=".62" stop-color="#0A1624" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="pk-g2" x1=".55" y1="0" x2=".8" y2=".6"><stop offset="0" stop-color="#15D89C"/><stop offset=".4" stop-color="#0E8F6C"/><stop offset="1" stop-color="#0A1624" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="pk-b2" x1=".25" y1="1" x2=".1" y2=".5"><stop offset="0" stop-color="#0A86C8"/><stop offset=".45" stop-color="#0A4F7A"/><stop offset="1" stop-color="#0A1624" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="pk-bg8" gradientUnits="userSpaceOnUse" x1="0" y1="200" x2="0" y2="720"><stop offset="0" stop-color="#0A1624"/><stop offset=".45" stop-color="#112238"/><stop offset="1" stop-color="#284C7C"/></linearGradient>'
               '<linearGradient id="pk-a1" gradientUnits="userSpaceOnUse" x1="0" y1="200" x2="0" y2="720"><stop offset="0" stop-color="#0A1624"/><stop offset=".5" stop-color="#0F2638"/><stop offset="1" stop-color="#13394F"/></linearGradient>'
               '<linearGradient id="pk-a2" gradientUnits="userSpaceOnUse" x1="0" y1="200" x2="0" y2="720"><stop offset="0" stop-color="#0A1624"/><stop offset=".5" stop-color="#112C41"/><stop offset="1" stop-color="#184966"/></linearGradient>'
               '<linearGradient id="pk-a3" gradientUnits="userSpaceOnUse" x1="0" y1="200" x2="0" y2="720"><stop offset="0" stop-color="#0A1624"/><stop offset=".5" stop-color="#11304A"/><stop offset="1" stop-color="#1D5A7B"/></linearGradient>'
               '<linearGradient id="pk-edge" gradientUnits="userSpaceOnUse" x1="0" y1="150" x2="0" y2="720"><stop offset="0" stop-color="#3EA6E0" stop-opacity="0"/><stop offset=".45" stop-color="#3EA6E0" stop-opacity=".75"/><stop offset="1" stop-color="#3EA6E0" stop-opacity=".25"/></linearGradient>'
               '<linearGradient id="pk-area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#20497A"/><stop offset="1" stop-color="#0A1624" stop-opacity=".2"/></linearGradient>'
               '</defs>')

LOGO = ('<svg viewBox="0 0 38 42" aria-hidden="true"><path fill="#fff" fill-rule="evenodd" d="M7 3C16 0 29 1 35 5c3 9 3 22-1 32-9 4-22 5-30 1C1 29 1 15 7 3zm6 8c-2 7-2 15 0 21 6 2 13 2 18 0 1-7 1-14-1-20-6-3-12-3-17-1z"/></svg>')

B = 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
    'target': '<svg viewBox="0 0 24 24" ' + B + '><circle cx="12" cy="12" r="7.5"/><circle cx="12" cy="12" r="3.5"/><path d="M12 1.5v5M12 17.5v5M1.5 12h5M17.5 12h5"/></svg>',
    'scale': '<svg viewBox="0 0 24 24" ' + B + '><path d="M12 3v17M7 21h10M4 7h16M12 5.5"/><path d="M4 7l-3 7a3 3 0 0 0 6 0zM20 7l-3 7a3 3 0 0 0 6 0z"/><circle cx="12" cy="4" r="1.2" fill="currentColor"/></svg>',
    'gavel': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 2.5l6 6-2.2 2.2-6-6z"/><path d="M10.2 5.8l6 6-2.6 2.6-6-6z" opacity=".9"/><path d="M6.6 9.4l6 6-2.2 2.2-6-6z"/><path d="M12.5 13.5l2-2 7 7-2 2z"/><rect x="2" y="20" width="10" height="2.4" rx=".6"/></svg>',
    'hub': '<svg viewBox="0 0 24 24" ' + B + '><circle cx="12" cy="12" r="2.6"/><circle cx="12" cy="3.2" r="1.6"/><circle cx="20.5" cy="9" r="1.6"/><circle cx="17.5" cy="20" r="1.6"/><circle cx="6.5" cy="20" r="1.6"/><circle cx="3.5" cy="9" r="1.6"/><path d="M12 4.8v4.6M19 9.6l-4.6 1.6M16.5 18.6l-3.1-4.3M7.5 18.6l3.1-4.3M5 9.6l4.6 1.6"/></svg>',
    'barbox': '<svg viewBox="0 0 24 24" ' + B + '><path d="M3 3v18h18"/><path d="M7.5 17v-5M11.5 17V8M15.5 17v-7M19.5 17V5"/></svg>',
    'growth': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M2 2h1.8v18.2H22V22H2z"/><rect x="6" y="13" width="3.2" height="5.5"/><rect x="11" y="10" width="3.2" height="8.5"/><rect x="16" y="7" width="3.2" height="11.5"/><path d="M5.5 11l5-5 3 3 5.5-5.5-1.8-.3 1.6-1.6 3.6 0 0 3.6-1.6 1.6-.3-1.8-7 7-3-3-3.6 3.6z"/></svg>',
    'idcard': '<svg viewBox="0 0 24 24" fill="currentColor"><path fill-rule="evenodd" d="M2 5h7V3h6v2h7v16H2zm2 3v11h16V8zm6-4v2h4V4z"/><circle cx="8" cy="12" r="2.2"/><path d="M4.5 18c.4-2.3 1.8-3.4 3.5-3.4s3.1 1.1 3.5 3.4z"/><rect x="13" y="11" width="5.5" height="1.6"/><rect x="13" y="14.5" width="5.5" height="1.6"/></svg>',
    'pulse': '<svg viewBox="0 0 24 24" ' + B + '><path d="M1 13h4l2-4 3 9 3-13 3 11 2-3h5"/></svg>',
    'chev': '<svg viewBox="0 0 34 24" fill="currentColor"><path d="M0 2h5l8 10-8 10H0l8-10z"/><path d="M10 2h5l8 10-8 10h-5l8-10z"/><path d="M20 2h5l8 10-8 10h-5l8-10z"/></svg>',
    'chevb': '<svg viewBox="0 0 34 24" fill="currentColor"><path d="M34 2h-5l-8 10 8 10h5l-8-10z"/><path d="M24 2h-5l-8 10 8 10h5l-8-10z"/><path d="M14 2H9L1 12l8 10h5L6 12z"/></svg>',
    'burst': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 2v6M12 16v6M2 12h6M16 12h6M4.9 4.9l4.2 4.2M14.9 14.9l4.2 4.2M19.1 4.9l-4.2 4.2M9.1 14.9l-4.2 4.2M7.8 2.8l1.6 3.8M14.6 17.4l1.6 3.8M21.2 7.8l-3.8 1.6M6.6 14.6l-3.8 1.6M16.2 2.8l-1.6 3.8M9.4 17.4l-1.6 3.8M21.2 16.2l-3.8-1.6M6.6 9.4L2.8 7.8"/></svg>',
    'board': '<svg viewBox="0 0 26 24" ' + B + '><path d="M1.5 2h23M3 2v13h20V2M13 15v3M13 18l-5 5M13 18l5 5"/><circle cx="13" cy="8.5" r="4" fill="currentColor" stroke="none"/><path d="M13 4.5v4h4" stroke="#0E2234" stroke-width="1.4"/></svg>',
    'notes': '<svg viewBox="0 0 26 24" ' + B + '><path d="M3 6l9-2 2 9-9 2z"/><path d="M8 9l11-1 1 10-4 4-8 .5z"/><path d="M16 22l.5-4 3.5-.2"/><path d="M17 7.5l4.5-4.5M19.5 1.5l5 5-2 .5-3 3-1.5-1.5 3-3z" fill="currentColor"/></svg>',
    'check': '<svg viewBox="0 0 26 24" ' + B + '><path d="M1.5 2h23M3 2v13h20V2M13 15v3M13 18l-5 5M13 18l5 5"/><path d="M6.5 6h5M6.5 10h5M14.5 6l1.5 1.5 3-3M14.5 10.5l1.5 1.5 3-3"/></svg>',
    'coins': '<svg viewBox="0 0 26 24" fill="none" stroke="currentColor" stroke-width="1.8"><ellipse cx="9" cy="4.5" rx="7" ry="2.8" fill="currentColor"/><path d="M2 4.5v8c0 1.5 3.1 2.8 7 2.8M16 4.5v3"/><path d="M2 8.5c0 1.5 3.1 2.8 7 2.8"/><ellipse cx="17" cy="13" rx="7" ry="2.8" fill="currentColor"/><path d="M10 13v6c0 1.5 3.1 2.8 7 2.8s7-1.3 7-2.8v-6M10 16.2c0 1.5 3.1 2.8 7 2.8s7-1.3 7-2.8"/></svg>',
    'eye': '<svg viewBox="0 0 34 24" fill="none" stroke="currentColor" stroke-width="2.6"><path d="M1.5 12C5 5.5 10.5 2.5 17 2.5S29 5.5 32.5 12C29 18.5 23.5 21.5 17 21.5S5 18.5 1.5 12z"/><circle cx="17" cy="12" r="5.5" fill="currentColor"/><circle cx="15" cy="10" r="1.6" fill="#0A1624" stroke="none"/></svg>',
    'books': '<svg viewBox="0 0 34 30" fill="currentColor"><rect x="1" y="1" width="6" height="22"/><rect x="9" y="5" width="6" height="18"/><rect x="17" y="3" width="6" height="20"/><rect x="25" y="7" width="7" height="16"/><rect x="1" y="25" width="31" height="3"/><path d="M3 5h2M3 8h2M11 9h2M19 7h2M27 11h3" stroke="#0A1624" stroke-width="1.2"/></svg>',
    'mail': '<svg viewBox="0 0 30 22" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="1" y="1" width="28" height="20"/><path d="M1 1l14 12L29 1M1 21l10-10M29 21L19 11"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.6 1.5l3.2 4.6-2 2.2c1.2 2.9 3.6 5.6 6.9 7.6l2.3-1.9 4.5 3.5-1.6 3.6c-.4.7-1.3 1.1-2.1.9C9.8 20.2 3.8 13.9 2.2 6.4c-.2-.9.3-1.8 1-2.2z"/></svg>',
}


def ico(name, cls=''):
    return '<div class="ico%s">%s</div>' % ((' ' + cls) if cls else '', ICONS[name])


# ----- 1 الغلاف -----
GRID = ('<g mask="url(#pk-gridmask)" stroke="#C9D3DE" stroke-width="1.2">'
        + ''.join('<line x1="%d" y1="0" x2="%d" y2="565"/>' % (x, x) for x in (810, 910, 1012, 1106, 1206))
        + ''.join('<line x1="700" y1="%d" x2="1280" y2="%d"/>' % (y, y) for y in (75, 172, 270, 365, 465)) + '</g>')
S1 = ('\n    <svg class="decor" viewBox="0 0 1280 720" aria-hidden="true"><defs><radialGradient id="pk-gridfade" cx="1012" cy="270" r="400" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#fff" stop-opacity=".45"/><stop offset=".75" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      '<mask id="pk-gridmask" maskUnits="userSpaceOnUse" x="0" y="0" width="1280" height="720"><rect width="1280" height="720" fill="url(#pk-gridfade)"/></mask></defs><circle cx="910" cy="240" r="129" fill="url(#pk-g1)"/>'
      + GRID + '<circle cx="1183" cy="608" r="72" fill="url(#pk-b1)"/></svg>'
      '\n    <div class="logo">' + LOGO + '<span>§LOGO§</span></div>'
      '\n    <div class="gl"></div>'
      '\n    <h1 class="h">§S1T§</h1>'
      '\n    <div class="pill">§S1PILL§</div>'
      '\n    <p class="pg">§S1P§</p>\n  ')

# ----- 2 الركائز -----
S2 = ('\n    <img class="photo" src="' + A + 'man-blueprints.jpg" alt="§S2ALT§">\n    '
      + '\n    '.join('<div class="card k%d"><div class="num"><bdi dir="ltr">%d</bdi></div><div class="ibox ico">%s</div><h2>§S2H%d§</h2><p>§S2P§</p></div>'
                      % (n, n, ICONS[i], n) for n, i in zip(range(1, 6), ('target', 'scale', 'gavel', 'hub', 'barbox')))
      + '\n    <div class="gl"></div>\n    <h1 class="h">§S2T§</h1>\n  ')

# ----- 3 التسلسل -----
S3 = ('\n    <div class="card"></div>\n    '
      + '\n    '.join('<div class="it i%d">%s<h2>§S3H%d§</h2><p>§S3P%d§</p></div>' % (n, ico(i), n, n) for n, i in zip((1, 2, 3), ('growth', 'idcard', 'pulse')))
      + '\n    <div class="sep" style="top:266px"></div><div class="sep" style="top:454px"></div>'
      '\n    <div class="gl"></div>\n    <h1 class="h">§S3T§</h1>\n    <p class="pg">§S3R§</p>\n  ')

# ----- 4 تخصيص رأس المال -----
S4 = ('\n    <div class="gl top"></div>\n    <h1 class="h top">§S4T§</h1>'
      '\n    <svg class="donut" id="pk-donut" viewBox="0 0 464 464" aria-hidden="true"></svg>'
      '\n    <div class="ctr"><b><bdi dir="ltr">$48.5M</bdi></b><span>§S4TOT§</span></div>'
      '\n    <p class="pg">§S4P§</p>\n    '
      + '\n    '.join('<div class="hz z%d"><span class="tag">§S4Z%d§</span><h2>§S4ZH%d§</h2><p>§S4ZP§</p></div>' % (n, n, n) for n in (1, 2, 3)) + '\n  ')

# ----- 5 المصفوفة -----
def bullets(card):
    return ''.join('<li>%s§S5B%d§</li>' % (ico('burst'), n) for n in (1, 2, 3))
S5 = ('\n    <div class="gl top"></div>\n    <h1 class="h top">§S5T§</h1>'
      '\n    <div class="hd hd1">' + ico('chev') + '<h2>§S5H1§</h2><p>§S5HP§</p></div>'
      '\n    <div class="hd hd2">' + ico('chevb') + '<h2>§S5H2§</h2><p>§S5HP§</p></div>'
      '\n    <div class="card c1"><ul>' + bullets(1) + '</ul></div>'
      '\n    <div class="card c2"><ul>' + bullets(2) + '</ul></div>\n  ')

# ----- 6 المؤشرات -----
S6 = ('\n    <div class="gl top"></div>\n    <h1 class="h">§S6T§</h1>'
      '\n    <p class="pg p1">§S6P1§</p>\n    <p class="pg p2">§S6P2§</p>\n    '
      + '\n    '.join('<div class="card k%d"><div class="big"><bdi dir="ltr">%s</bdi></div><h2>§S6H%d§</h2><p>§S6CP§</p></div>' % (n, v, n)
                      for n, v in zip((1, 2, 3, 4), ('89%', '-3.4%', '92%', '14'))) + '\n  ')

# ----- 7 الجدول -----
ROWS = [('ok', 'GRN', '+$120k (1.2%)'), ('warn', 'AMB', '-$450k (6.5%)'), ('ok', 'GRN', '-$80k (0.8%)'), ('bad', 'RED', '-$620k (12.1%)')]
S7 = ('\n    <div class="band"></div>\n    <div class="gl top"></div>\n    <h1 class="h top">§S7T§</h1>'
      '\n    <table><colgroup><col style="width:227px"><col style="width:197px"><col style="width:216px"><col style="width:264px"><col style="width:239px"></colgroup>'
      '<thead><tr>' + ''.join('<th class="t%d">§S7C%d§</th>' % (n, n) for n in range(1, 6)) + '</tr></thead><tbody>'
      + ''.join('<tr><td class="t1">§S7R%d§</td><td class="t2"><span class="st %s">§S7%s§</span></td><td class="t3"><bdi dir="ltr">%s</bdi></td><td class="t4">§S7ADD§</td><td class="t5">§S7ADD§</td></tr>'
                % (n, c, k, v) for n, (c, k, v) in enumerate(ROWS, 1))
      + '</tbody></table>\n    <p class="pg">§S7P§</p>\n  ')

# ----- 8 الأرباع -----
ARCS = ('<svg class="decor" viewBox="0 0 1280 720" aria-hidden="true"><rect class="base" width="1280" height="720"/>'
        + ''.join('<circle cx="%d" cy="395" r="479" fill="url(#pk-a%d)"/>' % (cx, k) for cx, k in ((509, 3), (191, 2), (-127, 1)))
        + ''.join('<path d="M%d,-84 A479,479 0 0 1 %d,874" fill="none" stroke="url(#pk-edge)" stroke-width="1.6"/>' % (cx, cx) for cx in (509, 191, -127))
        + '</svg>')
S8 = ('\n    ' + ARCS + '\n    <div class="gl top"></div>\n    <h1 class="h top">§S8T§</h1>\n    '
      + '\n    '.join('<div class="q q%d">%s<p class="qn">§S8Q%d§</p><h2>§S8H§</h2><p>§S8P§</p></div>' % (n, ico(i), n)
                      for n, i in zip((1, 2, 3, 4), ('board', 'notes', 'check', 'coins'))) + '\n  ')

# ----- 9 التبنّي -----
S9 = ('\n    <img class="photo" src="' + A + 'team-window.jpg" alt="§S9ALT§">'
      '\n    <div class="gl"></div>\n    <h1 class="h">§S9T§</h1>'
      '\n    <p class="pg p1">§S9P1§</p>\n    <p class="pg p2">§S9P2§</p>\n  ')

# ----- 10 الرسم الخطي -----
S10 = ('\n    <div class="gl top"></div>\n    <h1 class="h top">§S8T§</h1>\n    <p class="pg">§S10P§</p>'
       '\n    <svg class="chart" id="pk-line" viewBox="0 0 1280 720" aria-hidden="true"></svg>\n  ')

# ----- 11 الحوكمة -----
S11 = ('\n    <img class="photo" src="' + A + 'meeting-table.jpg" alt="§S11ALT§">'
       '\n    <div class="gl top"></div>\n    <h1 class="h">§S11T§</h1>'
       '\n    <p class="pg p1">§S11P1§</p>\n    <p class="pg p2">§S11P2§</p>'
       '\n    <div class="ft f1">' + ico('eye') + '<h2>§S11H1§</h2><p>§S11S1§</p></div>'
       '\n    <div class="ft f2">' + ico('books') + '<h2>§S11H2§</h2><p>§S11S2§</p></div>\n  ')

# ----- 12 الختام -----
S12 = ('\n    <svg class="decor" viewBox="0 0 1280 720" aria-hidden="true"><circle cx="-12" cy="215" r="138" fill="url(#pk-g2)"/><circle cx="1295" cy="36" r="92" fill="url(#pk-b2)"/></svg>'
       '\n    <div class="logo">' + LOGO + '<span>§LOGO§</span></div>'
       '\n    <div class="pill">§S12PILL§</div>'
       '\n    <h1 class="h">§S12T§</h1>'
       '\n    <div class="ct e">' + ico('mail') + '<span>§S12E§</span></div>'
       '\n    <div class="ct t">' + ico('phone') + '<span dir="ltr">+1 (234) 567 8901</span></div>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

JSON_BLOCKS = {
    'chart-data': {'ar': {'slices': [{'label': '55%', 'value': 55, 'color': '#4FDB82'}, {'label': '30%', 'value': 30, 'color': '#B9F1CC'}, {'label': '15%', 'value': 15, 'color': '#FFFFFF'}]},
                   'en': {'slices': [{'label': '55%', 'value': 55, 'color': '#4FDB82'}, {'label': '30%', 'value': 30, 'color': '#B9F1CC'}, {'label': '15%', 'value': 15, 'color': '#FFFFFF'}]}},
    'chart-data-2': {'ar': {'categories': ['أساس 2024', 'النصف الأول 2025', 'النصف الثاني 2025', 'مستهدف 2026', 'متوقع 2027'], 'values': [1.4, 5.1, 13.4, 20, 25.4], 'max': 30, 'step': 5, 'prefix': '$', 'suffix': 'M'},
                     'en': {'categories': ['2024 Base', '2025 H1', '2025 H2', '2026 Target', '2027 Projected'], 'values': [1.4, 5.1, 13.4, 20, 25.4], 'max': 30, 'step': 5, 'prefix': '$', 'suffix': 'M'}},
}

EXTRA_SCRIPT = """  var NS = 'http://www.w3.org/2000/svg';
  function mk(p, tag, at, txt) { var e = document.createElementNS(NS, tag); for (var a in at) e.setAttribute(a, at[a]); if (txt != null) e.textContent = txt; p.appendChild(e); return e; }
  // الرسم الحلقي: يبدأ من أعلى ويدور مع اتجاه القراءة (مع عقارب الساعة للإنجليزية، وعكسها للعربية)
  function drawDonut() {
    var svg = document.getElementById('pk-donut'); if (!svg) return;
    var d = JSON.parse(document.getElementById('chart-data').textContent), cx = 232, cy = 232, R = 228, r = 103;
    var tot = d.slices.reduce(function (s, x) { return s + x.value; }, 0), a0 = 0, dir = RTL ? -1 : 1;
    function pt(rad, a) { return [cx + dir * rad * Math.sin(a), cy - rad * Math.cos(a)]; }
    d.slices.forEach(function (s) {
      var a1 = a0 + s.value / tot * 2 * Math.PI, big = (a1 - a0) > Math.PI ? 1 : 0, sw = RTL ? 0 : 1;
      var p1 = pt(R, a0), p2 = pt(R, a1), p3 = pt(r, a1), p4 = pt(r, a0);
      mk(svg, 'path', { d: 'M' + p1 + ' A' + R + ',' + R + ' 0 ' + big + ' ' + sw + ' ' + p2 + ' L' + p3 + ' A' + r + ',' + r + ' 0 ' + big + ' ' + (1 - sw) + ' ' + p4 + ' Z', fill: s.color, stroke: '#0A1624', 'stroke-width': 0.8 });
      var m = pt((R + r) / 2, (a0 + a1) / 2);
      mk(svg, 'text', { x: m[0], y: m[1] + 8, 'text-anchor': 'middle', 'font-size': 23, 'font-weight': 700, fill: '#0F1722', direction: 'ltr' }, s.label);
      a0 = a1;
    });
  }
  // الرسم الخطي بمساحة مظلّلة: محور قيم واحد، والفئة الأولى في جهة البداية
  function drawLine() {
    var svg = document.getElementById('pk-line'); if (!svg) return;
    var d = JSON.parse(document.getElementById('chart-data-2').textContent), n = d.values.length;
    var x0 = 134, x1 = 1177, yb = 652, yt = 280;
    function X(i) { var x = x0 + (x1 - x0) * i / (n - 1); return RTL ? 1280 - x : x; }
    function Y(v) { return yb - (yb - yt) * v / d.max; }
    for (var t = 0; t <= d.max; t += d.step) {
      if (t > 0) mk(svg, 'line', { x1: RTL ? 1280 - 1177 : 134, x2: RTL ? 1280 - 134 : 1177, y1: Y(t), y2: Y(t), stroke: '#1D2B3D', 'stroke-dasharray': '6 5' });
      mk(svg, 'text', { x: RTL ? 1161 : 119, y: Y(t) + 5, 'text-anchor': RTL ? 'start' : 'end', 'font-size': 14, fill: '#E6EAF0', direction: 'ltr' }, d.prefix + t + d.suffix);
    }
    for (var i = 0; i < n; i++) mk(svg, 'line', { x1: X(i), x2: X(i), y1: yt, y2: yb, stroke: '#1D2B3D', 'stroke-dasharray': '6 5' });
    mk(svg, 'line', { x1: RTL ? 1280 - 1177 : 134, x2: RTL ? 1280 - 134 : 1177, y1: yb + 2, y2: yb + 2, stroke: '#C9D0D8', 'stroke-width': 1 });
    var pts = d.values.map(function (v, i) { return X(i).toFixed(1) + ',' + Y(v).toFixed(1); });
    mk(svg, 'path', { d: 'M' + pts.join(' L') + ' L' + X(n - 1) + ',' + yb + ' L' + X(0) + ',' + yb + ' Z', fill: 'url(#pk-area)' });
    mk(svg, 'path', { d: 'M' + pts.join(' L'), fill: 'none', stroke: '#38BEF8', 'stroke-width': 6, 'stroke-linejoin': 'round' });
    d.values.forEach(function (v, i) {
      mk(svg, 'circle', { cx: X(i), cy: Y(v), r: 7.5, fill: '#0A1660', stroke: '#4FDB82', 'stroke-width': 3.5 });
      mk(svg, 'text', { x: X(i), y: 679, 'text-anchor': 'middle', 'font-size': 14, fill: '#E6EAF0' }, d.categories[i]);
    });
  }
  drawDonut(); drawLine();"""

T = 'هذا نص توضيحي.'
ADD = 'أضف النص المطلوب هنا.'
STR = {
    'ar': {
        'LOGO': 'شعار<br>شركتك هنا',
        'S1T': 'حقيبة الإدارة<br>الاستراتيجية للمحافظ', 'S1PILL': 'قالب عرض تقديمي',
        'S1P': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا.',
        'S2ALT': 'رجل أعمال يحمل مخططات في شارع بين مبانٍ زجاجية',
        'S2H1': 'المواءمة<br>الاستراتيجية', 'S2H2': 'ترتيب الأولويات<br>بالمفاضلة', 'S2H3': 'الحوكمة<br>التنفيذية', 'S2H4': 'التسليم<br>والطاقة الاستيعابية', 'S2H5': 'القيمة<br>والتبنّي',
        'S2P': 'هذا نص توضيحي.<br>أضف النص هنا.', 'S2T': '<b>الركائز الخمس</b><br>لنموذج التشغيل',
        'S3H1': 'الأولويات الاستراتيجية للمؤسسة', 'S3H2': 'مسارات القيمة والمحافظ', 'S3H3': 'مخرجات تنفيذ التسليم',
        'S3P1': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص هنا.',
        'S3P2': 'أضف النص هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. أضف النص هنا. هذا نص توضيحي.',
        'S3P3': 'أضف النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي. أضف النص هنا. أضف النص هنا.',
        'S3T': 'من الاستراتيجية<br>إلى التنفيذ<br><b>تسلسل الترابط</b>',
        'S3R': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. أضف نصك هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي.',
        'S4T': '<b>الآفاق الثلاثة</b> لتخصيص رأس المال', 'S4TOT': 'إجمالي الميزانية',
        'S4P': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا.',
        'S4Z1': 'الأفق 1', 'S4Z2': 'الأفق 2', 'S4Z3': 'الأفق 3',
        'S4ZH1': ': الأساس والتشغيل <bdi dir="ltr">(55% / $26.7M)</bdi>', 'S4ZH2': ': النمو والتوسّع <bdi dir="ltr">(30% / $14.5M)</bdi>', 'S4ZH3': ': التحوّل والابتكار <bdi dir="ltr">(15% / $7.3M)</bdi>',
        'S4ZP': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا.',
        'S5T': '<b>ترتيب الأولويات</b> ومصفوفة المفاضلة', 'S5H1': 'التسريع والتمويل', 'S5H2': 'خفض الأولوية والإيقاف',
        'S5HP': 'هذا نص توضيحي. أضف النص المطلوب هنا.<br>أضف النص هنا. هذا نص توضيحي.',
        'S5B1': 'أضف النقاط هنا', 'S5B2': 'هذه نقطة توضيحية. أضف النص المطلوب هنا.', 'S5B3': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'S6T': '<b>المؤشرات الحيوية</b><br>للمحفظة',
        'S6P1': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'S6P2': 'أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا.',
        'S6H1': 'المعالم المحققة في موعدها', 'S6H2': 'انحراف الميزانية', 'S6H3': 'استغلال الطاقة', 'S6H4': 'القرارات الرئيسية المحسومة',
        'S6CP': 'هذا نص توضيحي. أضف النص هنا. أضف النص هنا.',
        'S7T': '<b>مصفوفة قرارات</b> الشركة',
        'S7C1': 'اسم المبادرة', 'S7C2': 'الحالة', 'S7C3': 'الانحراف', 'S7C4': 'عنق الزجاجة الاستراتيجي', 'S7C5': 'القرار المطلوب',
        'S7R1': 'الترحيل السحابي<br>المرحلة 2', 'S7R2': 'تحديث فوترة<br>نظام الموارد', 'S7R3': 'تطبيق جوال<br>متعدد القنوات', 'S7R4': 'هوية المؤسسة<br>وإدارة الوصول',
        'S7GRN': 'أخضر', 'S7AMB': 'كهرماني', 'S7RED': 'أحمر', 'S7ADD': 'أضف النص هنا',
        'S7P': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي.',
        'S8T': 'خارطة طريق <b>التسليم الهجين</b>', 'S8Q1': 'الربع 1', 'S8Q2': 'الربع 2', 'S8Q3': 'الربع 3', 'S8Q4': 'الربع 4',
        'S8H': 'أضف النص هنا', 'S8P': 'هذا نص توضيحي. أضف النص هنا. أضف النص هنا.',
        'S9ALT': 'فريق عمل يتحاور أمام نافذة تطل على المدينة', 'S9T': '<b>التغيير</b><br>وتبنّي المستخدمين',
        'S9P1': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا.',
        'S9P2': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'S10P': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي.',
        'S11ALT': 'ثلاثة زملاء يتناقشون حول طاولة في مكتب مشمس', 'S11T': '<b>الحوكمة</b><br>وبنود العمل',
        'S11P1': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا.',
        'S11P2': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي.',
        'S11H1': 'المراجعة القادمة للشركة', 'S11S1': 'كل أسبوعين يوم الخميس', 'S11H2': 'المستودع', 'S11S2': 'بوابة إدارة المحافظ للمؤسسة',
        'S12PILL': 'شكرًا لكم', 'S12T': 'تحويل رؤى المحفظة<br>إلى عمل استراتيجي', 'S12E': 'أضف بريدك الإلكتروني هنا',
    },
    'en': {
        'LOGO': 'YOUR COMPANY<br>LOGO HERE',
        'S1T': 'Strategic Portfolio<br>Management Kit', 'S1PILL': 'PRESENTATION TEMPLATE',
        'S1P': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here. Add your text here.',
        'S2ALT': 'Businessman carrying blueprints on a street between glass buildings',
        'S2H1': 'Strategic<br>Alignment', 'S2H2': 'Trade-Off<br>Prioritization', 'S2H3': 'Executive<br>Governance', 'S2H4': 'Delivery<br>&amp; Capacity', 'S2H5': 'Value &amp;<br>Adoption',
        'S2P': 'This is a sample text.<br>Add text here.', 'S2T': '<b>5-Pillar</b><br>Operating Model',
        'S3H1': 'Enterprise Strategic Priorities', 'S3H2': 'Value Streams &amp; Portfolios', 'S3H3': 'Delivery Execution Artifacts',
        'S3P1': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add text here.',
        'S3P2': 'Add text here. This is a sample text. Add your desired text here. Add text here. Add text here. This is a sample text.',
        'S3P3': 'Add your desired text here. This is a sample text. This is a sample text. Add text here. Add text here.',
        'S3T': 'Strategy-to-<br>Execution<br><b>Lineage</b>',
        'S3R': 'This is a sample text. Add your desired text here. Add text here. Add your text here. This is a sample text. Add your desired text here. Add text here. This is a sample text.',
        'S4T': '<b>3-Horizon</b> Capital Allocation', 'S4TOT': 'Total Budget',
        'S4P': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here. This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here. Add text here.',
        'S4Z1': 'Horizon 1', 'S4Z2': 'Horizon 2', 'S4Z3': 'Horizon 3',
        'S4ZH1': ': Core &amp; Run (55% / $26.7M)-', 'S4ZH2': ': Growth &amp; Expand (30% / $14.5M)-', 'S4ZH3': ': Transform &amp; Innovate (15% / $7.3M)-',
        'S4ZP': 'This is a sample text. Add your desired text here. Add text here.',
        'S5T': '<b>Prioritization</b> &amp; Trade-Off Matrix', 'S5H1': 'Accelerate &amp; Fund', 'S5H2': 'De-prioritize &amp; Paus',
        'S5HP': 'This is a sample text. Add your desired text here.<br>Add text here. This is a sample text.',
        'S5B1': 'Add bullet points here', 'S5B2': 'This is sample bullet point. Add your desired text here.', 'S5B3': 'This is a sample text. Add your desired text here. This is a sample text.',
        'S6T': '<b>Portfolio</b><br>Vital Signs',
        'S6P1': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here.',
        'S6P2': 'Add your desired text here. Add text here. This is a sample text. Add your desired text here. Add text here.',
        'S6H1': 'On-Target Milestones', 'S6H2': 'Budget Variance', 'S6H3': 'Capacity Utilization', 'S6H4': 'Key Decisions Resolved',
        'S6CP': 'This is a sample text. Add text here. Add text here.',
        'S7T': '<b>Company</b> Decision Matrix Slide',
        'S7C1': 'Initiative Name', 'S7C2': 'Status', 'S7C3': 'Variance', 'S7C4': 'Strategic Bottleneck', 'S7C5': 'Decision Required',
        'S7R1': 'Cloud Migration<br>Ph. 2', 'S7R2': 'ERP Billing<br>Modernization', 'S7R3': 'Omni-Channel<br>Mobile App', 'S7R4': 'Enterprise<br>Identity &amp; IAM',
        'S7GRN': 'GREEN', 'S7AMB': 'AMBER', 'S7RED': 'RED', 'S7ADD': 'Add text here',
        'S7P': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here. This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here. Add text here. This is a sample text.',
        'S8T': '<b>Hybrid</b> Delivery Roadmap', 'S8Q1': 'Q1', 'S8Q2': 'Q2', 'S8Q3': 'Q3', 'S8Q4': 'Q4',
        'S8H': 'Add text here', 'S8P': 'This is a sample text. Add text here.  Add text here.',
        'S9ALT': 'Business team talking in front of a window overlooking the city', 'S9T': '<b>Change</b><br>&amp; User Adoption',
        'S9P1': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here. This is a sample text. Add your desired text here. Add text here.',
        'S9P2': 'This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here.',
        'S10P': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here. This is a sample text. Add your desired text here. Add text here. This is a sample text. Add your desired text here. Add text here. This is a sample text.',
        'S11ALT': 'Three colleagues discussing around a table in a sunny office', 'S11T': '<b>Governance</b><br>&amp; Action Item',
        'S11P1': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here. This is a sample text. Add your desired text here. Add text here.',
        'S11P2': 'This is a sample text. Add your desired text here. Add text here. This is a sample text.',
        'S11H1': 'Next Company Review', 'S11S1': 'Bi-Weekly Thursday', 'S11H2': 'Repository', 'S11S2': 'Enterprise SPM Portal',
        'S12PILL': 'THANK YOU', 'S12T': 'Turning Portfolio Insight<br>Into Strategic Action', 'S12E': 'Add your email here',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🗂️',
    'name': 'حقيبة الإدارة الاستراتيجية للمحافظ', 'nameEn': 'Strategic Portfolio Management Kit',
    'description': 'اثنتا عشرة شريحة داكنة: غلاف، ركائز التشغيل، تخصيص رأس المال، مؤشرات، جدول قرارات، رسم نمو، حوكمة، وختام',
    'descriptionEn': 'Twelve dark slides: cover, operating pillars, capital allocation, KPIs, decision table, growth chart, governance, close',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'نموذج التشغيل بخمس ركائز', 'titleEn': '5-Pillar Operating Model'},
        {'title': 'تسلسل الاستراتيجية إلى التنفيذ', 'titleEn': 'Strategy-to-Execution Lineage'},
        {'title': 'تخصيص رأس المال على ثلاثة آفاق (رسم حلقي)', 'titleEn': '3-Horizon Capital Allocation (donut)', 'needsData': True},
        {'title': 'مصفوفة الأولويات والمفاضلة', 'titleEn': 'Prioritization & Trade-Off Matrix'},
        {'title': 'المؤشرات الحيوية للمحفظة', 'titleEn': 'Portfolio Vital Signs', 'needsData': True},
        {'title': 'مصفوفة قرارات الشركة', 'titleEn': 'Company Decision Matrix', 'needsData': True},
        {'title': 'خارطة التسليم الهجين بالأرباع', 'titleEn': 'Hybrid Delivery Roadmap (Quarters)'},
        {'title': 'التغيير وتبنّي المستخدمين', 'titleEn': 'Change & User Adoption'},
        {'title': 'خارطة التسليم الهجين (رسم خطي)', 'titleEn': 'Hybrid Delivery Roadmap (line chart)', 'needsData': True},
        {'title': 'الحوكمة وبنود العمل', 'titleEn': 'Governance & Action Items'},
        {'title': 'الختام والتواصل', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ نِسب الرسم الحلقي في كتلة chart-data وقيم الرسم الخطي وفئاته في chart-data-2، وألوان حالات الجدول (أخضر/كهرماني/أحمر) تبقى مقرونة باسم الحالة.',
}
