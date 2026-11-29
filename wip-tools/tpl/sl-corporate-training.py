# -*- coding: utf-8 -*-
# نموذج «التدريب المؤسسي»: عشر شرائح بهوية عنابية داكنة وبرتقالية — غلاف داكن بلوح برتقالي وصورة متدرّبة،
# مقدمة الدورة بصورة اجتماع مركّبة وبطاقتين، مخطط الوحدات ببطاقات مرقّمة، نظرة على النظرية بأربعة أعمدة،
# تعمّق بثلاث صور، شريحة نشاط بخط زمني، تحقق من المعرفة بخمسة أعمدة، دراسة حالة، ملخص، وموارد وشهادة.
KEY = 'sl-corporate-training'
TITLE = {'ar': 'التدريب المؤسسي', 'en': 'Corporate Training'}
COMMENT = 'نموذج «التدريب المؤسسي»: عشر شرائح بخلفية بيضاء (عدا الغلاف الداكن)، عنابي داكن #360D1B وبرتقالي #F06F4F ونبيذي #7B2435، بطاقات بزوايا مدوّرة، دوائر مرقّمة، مربعات تأشير بظل، وشبكات نقاط زخرفية. الصور الفوتوغرافية مقصوصة من الأصل في assets.'
VARS = '--ink: #000000; --accent: #F06F4F; --bg: #FFFFFF; --dark: #1A060C; --maroon: #360D1B; --wine: #7B2435; --wine-2: #722837; --orange: #F06F4F; --salmon: #F6B5A5; --text: #2B2B2B; --muted: #4A4A4A; --gray: #7F7F7F; --check: #9A4E36;'

FONTS = {
    'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&family=Montserrat:wght@900&display=swap" rel="stylesheet">',
    'en': '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Montserrat:wght@900&display=swap" rel="stylesheet">',
}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Inter', 'Segoe UI', Tahoma, Arial, sans-serif"}

STYLE = """  /* أنماط مشتركة */
  .frame h1, .frame h2, .frame p { margin: 0; }
  .abs { position: absolute; }
  .ttl { position: absolute; top: 96px; inset-inline-start: 73px; font-size: 51px; font-weight: 700; line-height: 57px; color: var(--ink); letter-spacing: -0.3px; }
  html[lang="ar"] .ttl { font-weight: 800; font-size: 50px; line-height: 64px; letter-spacing: 0; top: 90px; }
  .kick { position: absolute; top: 84px; inset-inline-start: 73px; font-size: 17.7px; letter-spacing: 3.4px; color: var(--gray); text-transform: uppercase; }
  html[lang="ar"] .kick { letter-spacing: 0; font-size: 19px; top: 80px; }
  .lead { position: absolute; font-size: 22px; line-height: 29px; color: #111; }
  .p20 { font-size: 19.6px; line-height: 25.7px; }
  html[lang="ar"] .lead { line-height: 32px; font-size: 21px; }
  html[lang="ar"] .p20 { line-height: 28px; font-size: 19px; }
  .dots { position: absolute; background-image: radial-gradient(circle, var(--maroon) 3.2px, transparent 3.8px); }
  /* مربع تأشير أبيض بظل */
  .chk { position: absolute; inset-inline-start: 73px; width: 42px; height: 42px; border-radius: 9px; background: #fff; box-shadow: 0 7px 14px rgb(60 20 30 / .13), 0 1px 3px rgb(0 0 0 / .06); color: var(--check); display: grid; place-items: center; }
  .chk svg { width: 20px; height: 20px; }
  .chk-t { position: absolute; inset-inline-start: 143px; font-size: 20.5px; line-height: 25px; color: var(--text); font-size: 19.6px; }
  html[lang="ar"] .chk-t { font-size: 19px; line-height: 26px; }
  /* قائمة مرقّمة بعنصر نشط في شريط عنابي (الشريحتان 5 و10) */
  .nl { position: absolute; inset-inline-start: 73px; width: 368px; height: 58px; border-radius: 29px; display: flex; align-items: center; gap: 22px; padding-inline-start: 17px; color: #3A1421; font-size: 19.8px; }
  .nl b { font-size: 22px; font-weight: 700; color: var(--maroon); }
  .nl.on { background: var(--maroon); color: #fff; }
  .nl.on b { color: #fff; }
  html[lang="ar"] .nl { font-size: 19px; }
  .h24 { position: absolute; inset-inline-start: 73px; font-size: 26px; font-weight: 700; color: #000; line-height: 1.2; }
  .ph { position: absolute; display: block; object-fit: cover; }

  /* 1) الغلاف */
  .s1 { background: var(--dark); }
  .s1 .panel { position: absolute; top: 0; inset-inline-end: 0; width: 300px; height: 720px; background: var(--orange); }
  .s1 .trainee { top: 228px; inset-inline-start: 600px; width: 525px; height: 492px; }
  html[dir="rtl"] .s1 .trainee, html[dir="rtl"] .s2 .meet, html[dir="rtl"] .s10 .phone { transform: scaleX(-1); }
  .s1 .logo { position: absolute; top: 52px; inset-inline-start: 63px; width: 74px; height: 82px; color: #fff; }
  .s1 .logo-t { position: absolute; top: 66px; inset-inline-start: 164px; color: #fff; font-size: 17.1px; line-height: 26px; letter-spacing: 1.6px; text-transform: uppercase; }
  html[lang="ar"] .s1 .logo-t { letter-spacing: 0; font-size: 19px; line-height: 28px; top: 64px; }
  .s1 .m1 { position: absolute; top: 64px; inset-inline-start: 755px; width: 72px; text-align: center; color: #fff; font-size: 17.2px; }
  .s1 .m2 { position: absolute; top: 64px; inset-inline-start: 900px; width: 62px; text-align: center; color: #fff; font-size: 17.2px; }
  .s1 .home { position: absolute; top: 60px; inset-inline-start: 1016px; width: 111px; height: 33px; border-radius: 17px; background: #fff; color: var(--dark); font-size: 17.4px; font-weight: 700; display: grid; place-items: center; }
  .s1 .burger { position: absolute; top: 68px; inset-inline-start: 1184px; width: 25px; height: 17px; border-top: 2.5px solid #fff; border-bottom: 2.5px solid #fff; }
  .s1 .burger::after { content: ''; position: absolute; inset-inline: 0; top: 5px; border-top: 2.5px solid #fff; }
  .s1 .c1 { position: absolute; top: 255px; inset-inline-start: 62px; color: #fff; font-size: 68px; font-weight: 700; line-height: 77px; text-transform: uppercase; }
  html[lang="ar"] .s1 .c1 { font-size: 76px; line-height: 92px; font-weight: 800; letter-spacing: 0; top: 236px; }
  .s1 .c2 { position: absolute; top: 430px; inset-inline-start: 63px; color: #fff; font-size: 22.8px; letter-spacing: 3.3px; text-transform: uppercase; }
  html[lang="ar"] .s1 .c2 { letter-spacing: 0; font-size: 28px; top: 424px; }
  .s1 .btn { position: absolute; top: 482px; inset-inline-start: 63px; width: 254px; height: 50px; border-radius: 25px; background: var(--wine); color: #fff; font-size: 21px; font-weight: 700; display: grid; place-items: center; }
  .s1 .go { position: absolute; top: 482px; inset-inline-start: 327px; width: 50px; height: 50px; border-radius: 50%; background: var(--orange); color: var(--dark); display: grid; place-items: center; }
  .s1 .go svg, .s9 .arr svg { width: 28px; height: 28px; }
  html[dir="rtl"] .s1 .go svg, html[dir="rtl"] .s9 .arr svg { transform: scaleX(-1); }
  .s1 .c3 { position: absolute; top: 568px; inset-inline-start: 63px; color: #fff; font-size: 19.5px; }
  .s1 .dots { top: 286px; inset-inline-end: 89px; width: 168px; height: 80px; background-size: 33.6px 20px; background-image: radial-gradient(circle, #341125 3.3px, transparent 3.9px); }

  /* 2) مقدمة الدورة */
  .s2 .meet { top: 80px; inset-inline-start: 48px; width: 540px; height: 578px; clip-path: path('M28,0 H302 A28,28 0 0 1 330,28 V65 H512 A28,28 0 0 1 540,93 V550 A28,28 0 0 1 512,578 H238 A28,28 0 0 1 210,550 V515 H28 A28,28 0 0 1 0,487 V28 A28,28 0 0 1 28,0 Z'); }
  .s2 .dots { top: 577px; inset-inline-start: 152px; width: 130px; height: 72px; background-size: 26px 24px; }
  .s2 .ttl { top: 100px; inset-inline-start: 682px; }
  html[lang="ar"] .s2 .ttl { top: 92px; }
  .s2 .lead { top: 243px; inset-inline-start: 682px; width: 500px; }
  .card { position: absolute; border-radius: 22px; color: #fff; }
  .card .ib { position: absolute; top: 19px; inset-inline-end: 15px; width: 52px; height: 52px; border-radius: 9px; background: #fff; color: var(--maroon); display: grid; place-items: center; }
  .card .ib svg { width: 32px; height: 32px; }
  .card h2 { position: absolute; top: 79px; inset-inline-start: 23px; font-size: 26px; font-weight: 700; line-height: 1.2; }
  .card p { position: absolute; top: 121px; inset-inline-start: 23px; width: 290px; font-size: 17.2px; line-height: 22.6px; }
  html[lang="ar"] .card p { font-size: 17px; line-height: 25px; }
  .s2 .k1 { top: 419px; inset-inline-start: 532px; width: 320px; height: 223px; background: var(--maroon); }
  .s2 .k2 { top: 419px; inset-inline-start: 881px; width: 321px; height: 223px; background: var(--orange); }

  /* 3) مخطط الوحدات */
  .s3 .lead { top: 249px; inset-inline-start: 73px; width: 452px; }
  .s3 .chk-t { width: 470px; }
  .s3 .row { position: absolute; inset-inline-start: 683px; width: 500px; height: 159px; border-radius: 22px; background: var(--orange); }
  .s3 .num { position: absolute; inset-inline-start: 640px; width: 92px; height: 92px; border-radius: 50%; background: var(--maroon); color: #fff; font-size: 45px; font-weight: 300; display: grid; place-items: center; }
  html[lang="ar"] .s3 .num { font-weight: 500; font-size: 38px; }
  .s3 .row h2 { position: absolute; top: 31px; inset-inline-start: 90px; color: #fff; font-size: 26px; font-weight: 700; }
  .s3 .row p { position: absolute; top: 76px; inset-inline-start: 90px; width: 390px; color: #fff; font-size: 19.6px; line-height: 25px; }
  html[lang="ar"] .s3 .row p { font-size: 18.5px; line-height: 27px; top: 74px; }
  .s3 .dots { top: 663px; inset-inline-start: 1149px; width: 132px; height: 60px; background-size: 33px 20px; }

  /* 4) نظرة على النظرية */
  .s4 .ttl { top: 112px; } html[lang="ar"] .s4 .ttl { top: 104px; }
  .s4 .lead { top: 198px; inset-inline-start: 73px; width: 510px; }
  .s4 .trainer { top: 86px; inset-inline-start: 663px; width: 575px; height: 294px; border-radius: 16px; }
  .s4 .col { position: absolute; top: 429px; width: 305px; height: 259px; border-radius: 12px; }
  .s4 .col .n { position: absolute; top: 34px; inset-inline-start: 0; font-size: 37.5px; font-weight: 700; line-height: 1.2; }
  .s4 .col h2 { position: absolute; top: 92px; inset-inline-start: 0; font-size: 26px; font-weight: 700; line-height: 1.2; }
  .s4 .col p { position: absolute; top: 147px; inset-inline-start: 0; width: 240px; font-size: 19.8px; line-height: 25.5px; color: var(--muted); }
  html[lang="ar"] .s4 .col p { font-size: 18.5px; line-height: 27px; }
  .s4 .c1 { inset-inline-start: 73px; color: var(--maroon); }
  .s4 .c2 { inset-inline-start: 347px; background: var(--maroon); color: #fff; }
  .s4 .c2 .n, .s4 .c2 h2, .s4 .c2 p { inset-inline-start: 31px; } .s4 .c2 .n { top: 30px; } .s4 .c2 h2 { top: 89px; } .s4 .c2 p { top: 144px; color: #fff; }
  .s4 .c3 { inset-inline-start: 688px; color: var(--orange); }
  .s4 .c4 { inset-inline-start: 966px; color: var(--wine-2); }

  /* 5) تعمّق */
  .s5 .ttl { top: 112px; } html[lang="ar"] .s5 .ttl { top: 104px; }
  .s5 .lead { top: 198px; inset-inline-start: 73px; width: 835px; }
  .s5 .h24 { top: 311px; }
  .s5 .sub { position: absolute; top: 356px; inset-inline-start: 73px; width: 390px; color: #111; }
  .s5 .w1 { top: 460px; inset-inline-start: 463px; width: 240px; height: 188px; border-radius: 16px; }
  .s5 .w2 { top: 352px; inset-inline-start: 714px; width: 239px; height: 296px; border-radius: 16px; }
  .s5 .w3 { top: 260px; inset-inline-start: 968px; width: 240px; height: 394px; border-radius: 16px; }
  .s5 .ov { position: absolute; top: 567px; inset-inline-start: 984px; width: 210px; color: #fff; font-size: 17.2px; line-height: 22.6px; }
  html[lang="ar"] .s5 .ov { font-size: 17px; line-height: 25px; top: 556px; }

  /* 6) النشاط */
  .s6 .ttl { top: 100px; } html[lang="ar"] .s6 .ttl { top: 94px; }
  .s6 .lead, .s7 .lead { top: 198px; inset-inline-start: 73px; width: 1130px; }
  .s6 .line { position: absolute; top: 345px; inset-inline-start: 104px; width: 1176px; border-top: 3px solid var(--maroon); }
  .s6 .st { position: absolute; top: 315px; width: 63px; height: 63px; border-radius: 50%; display: grid; place-items: center; font-size: 25px; font-weight: 700; }
  .s6 .st1 { inset-inline-start: 73px; background: #fff; border: 3px solid var(--maroon); color: var(--maroon); }
  .s6 .st2 { inset-inline-start: 455px; background: var(--maroon); color: #fff; }
  .s6 .st3 { inset-inline-start: 837px; background: var(--orange); color: #fff; }
  .s6 .box { position: absolute; top: 407px; width: 370px; height: 253px; border-radius: 12px; box-shadow: 0 14px 30px rgb(0 0 0 / .08); }
  .s6 .box h2 { position: absolute; top: 72px; inset-inline-start: 23px; font-size: 26px; font-weight: 700; line-height: 1.2; }
  .s6 .box p { position: absolute; top: 135px; inset-inline-start: 23px; width: 325px; font-size: 17.2px; line-height: 22.4px; }
  html[lang="ar"] .s6 .box p { font-size: 17px; line-height: 25px; top: 128px; }
  .s6 .b1 { inset-inline-start: 73px; background: #fff; color: #3A1421; } .s6 .b1 p { color: #111; }
  .s6 .b2 { inset-inline-start: 455px; background: var(--maroon); color: #fff; }
  .s6 .b3 { inset-inline-start: 837px; background: var(--orange); color: #fff; } .s6 .b3 p { color: #FFF3EE; }

  /* 7) التحقق من المعرفة */
  .s7 .ttl { top: 100px; } html[lang="ar"] .s7 .ttl { top: 94px; }
  .s7 .q { position: absolute; top: 350px; width: 230px; height: 312px; border-inline-start: 1.3px solid #3A1421; }
  .s7 .q::before { content: ''; position: absolute; top: -6px; inset-inline-start: -7px; width: 12px; height: 12px; border-radius: 50%; background: #3A1421; }
  .s7 .q h2 { position: absolute; top: 56px; inset-inline-start: 14px; font-size: 23px; font-weight: 700; color: #000; line-height: 1.2; }
  .s7 .q p { position: absolute; top: 101px; inset-inline-start: 14px; width: 205px; font-size: 17.3px; line-height: 22.5px; color: #111; }
  html[lang="ar"] .s7 .q p { font-size: 17px; line-height: 25px; }
  .s7 .q .big { position: absolute; bottom: -17px; inset-inline-start: 9px; font-family: 'Montserrat', sans-serif; font-weight: 900; font-size: 110px; line-height: 1; color: var(--salmon); }

  /* 8) دراسة حالة وتطبيق */
  .s8 .lead { top: 256px; inset-inline-start: 73px; width: 410px; }
  .s8 .chk-t { font-size: 17.2px; line-height: 23px; width: 290px; }
  html[lang="ar"] .s8 .chk-t { font-size: 17px; line-height: 25px; }
  .s8 .dot { position: absolute; inset-inline-start: 583px; width: 51px; height: 51px; border-radius: 50%; color: #fff; font-size: 19px; font-weight: 700; display: grid; place-items: center; }
  .s8 .dot.d { background: var(--maroon); } .s8 .dot.o { background: var(--orange); }
  .s8 .h { position: absolute; inset-inline-start: 583px; font-size: 23px; font-weight: 700; color: #000; }
  .s8 .t { position: absolute; inset-inline-start: 583px; width: 270px; font-size: 19.7px; line-height: 25.5px; color: #111; }
  html[lang="ar"] .s8 .t { font-size: 19px; line-height: 27px; }
  .s8 .ph { inset-inline-start: 960px; width: 251px; height: 175px; border-radius: 10px; }

  /* 9) الملخص */
  .s9 .ttl b { font-weight: 700; } .s9 .ttl span { font-weight: 300; }
  html[lang="ar"] .s9 .ttl span { font-weight: 400; }
  .s9 .lead { top: 193px; inset-inline-start: 73px; width: 1090px; }
  .s9 .it { position: absolute; inset-inline-start: 73px; width: 519px; border-bottom: 2px solid #3A1421; }
  .s9 .it p { font-size: 19.6px; line-height: 25.5px; color: #3A1421; width: 420px; }
  html[lang="ar"] .s9 .it p { font-size: 19px; line-height: 27px; }
  .s9 .arr { position: absolute; inset-inline-end: 10px; width: 45px; height: 45px; border-radius: 50%; display: grid; place-items: center; }
  .s9 .arr svg { width: 22px; height: 22px; }
  .s9 .arr.d { background: var(--maroon); color: #fff; } .s9 .arr.o { border: 1.5px solid var(--orange); color: var(--orange); }
  .s9 .office { top: 298px; inset-inline-start: 705px; width: 453px; height: 199px; border-start-start-radius: 22px; border-start-end-radius: 22px; }
  .s9 .o2 { top: 507px; inset-inline-start: 705px; width: 221px; height: 152px; border-end-start-radius: 22px; }
  .s9 .n2 { top: 507px; inset-inline-start: 937px; width: 221px; height: 152px; border-end-end-radius: 22px; }

  /* 10) الموارد والشهادة */
  .s10 .lead { top: 256px; inset-inline-start: 73px; width: 425px; }
  .s10 .h24 { top: 381px; }
  .s10 .sub { position: absolute; top: 425px; inset-inline-start: 73px; width: 520px; color: #111; }
  .s10 .phone { top: 112px; inset-inline-start: 660px; width: 265px; height: 550px; }
  .s10 .badge { position: absolute; top: 149px; inset-inline-start: 644px; width: 55px; height: 55px; border-radius: 10px; background: linear-gradient(135deg, #B23F60, #8A2846); color: #fff; display: grid; place-items: center; }
  .s10 .badge svg { width: 34px; height: 34px; }
  .s10 .card { inset-inline-start: 884px; width: 323px; height: 176px; border-radius: 14px; box-shadow: 0 12px 28px rgb(0 0 0 / .14); }
  .s10 .card .ic { position: absolute; top: 20px; inset-inline-end: 16px; width: 38px; height: 38px; color: #fff; }
  .s10 .card h2 { top: 40px; inset-inline-start: 18px; font-size: 23px; }
  .s10 .card p { top: 82px; inset-inline-start: 18px; width: 280px; font-size: 17.2px; line-height: 22.6px; }
  html[lang="ar"] .s10 .card p { font-size: 17px; line-height: 25px; top: 78px; }
  .s10 .q1 { top: 226px; background: var(--maroon); }
  .s10 .q2 { top: 428px; background: var(--orange); }
"""

# أيقونات SVG
SV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
ICON = {
    'check': SV % ('2.6', '<path d="M5 12.5l4.5 4.5L19 7.5"/>'),
    'arrow': SV % ('1.8', '<path d="M5 19L19 5M9 5h10v10"/>'),
    'arrow-dn': SV % ('2.6', '<path d="M7 7l10 10M17 9v8H9"/>'),
    'arrow-up': SV % ('2', '<path d="M7 17L17 7M9 7h8v8"/>'),
    'bars': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="3" y="3" width="3.6" height="17" rx=".4"/><rect x="8.6" y="7" width="3.6" height="13" rx=".4"/><rect x="14.2" y="10" width="3.6" height="10" rx=".4"/><rect x="19.4" y="13.5" width="2.4" height="6.5" rx=".4"/><rect x="2" y="20.6" width="20" height="1.4"/></svg>',
    'laptop': SV % ('2', '<rect x="4" y="4.5" width="16" height="11" rx="1.2"/><path d="M2 19h20"/>'),
    'web': SV % ('1.6', '<rect x="2.5" y="3.5" width="19" height="16" rx="3"/><path d="M2.5 8h19M9 8v11.5"/><path d="M19 15.5a3 3 0 1 1-1-2.2M18.6 11.6v1.9h-1.9"/>'),
    'pen': SV % ('1.6', '<rect x="2.5" y="4" width="16" height="12" rx="2.5"/><path d="M8 20h7M11.5 16v4"/><path d="M20.5 3.5l-6.5 6.5-1 3 3-1 6.5-6.5a1.4 1.4 0 0 0-2-2z" fill="var(--orange)"/>'),
    'cert': SV % ('2.2', '<path d="M5 9a5 5 0 0 1 4-4" stroke-dasharray="0.1 3.2"/><path d="M5 13a5 5 0 0 0 4 4M13 5a5 5 0 0 1 4 4" stroke-dasharray="0.1 3.2"/><path d="M12 12h7v7h-7z" stroke="none"/><path d="M19 13v4a2 2 0 0 1-2 2h-4"/><path d="M14 15.5h-2.5V13"/><path d="M11.5 15.5l4-4"/>'),
}
LOGO = '<svg class="logo" viewBox="0 0 74 82" aria-hidden="true"><path d="M14,6 C32,1 52,0 64,2 C72,4 74,12 73,30 C72,50 71,64 67,70 C62,77 40,80 18,81 C6,82 1,77 1,62 C0,44 0,26 3,16 C5,10 8,8 14,6 Z M23,20 C33,17 47,16 54,17 C59,18 60,22 59,34 C58,47 58,55 55,58 C51,62 38,63 26,64 C19,65 16,62 16,54 C15,44 15,34 16,27 C17,23 19,21 23,20 Z" fill="currentColor" fill-rule="evenodd"/></svg>'


def img(cls, name, alt):
    return '<img class="ph %s" src="/templates/freeform/sl-corporate-training/assets/%s.jpg" alt="%s">' % (cls, name, alt)


S1 = ('\n    <div class="panel"></div>'
      + img('trainee', 'trainee', '§ALT1§') + '<div class="dots"></div>'
      + LOGO + '<p class="logo-t">§LOGO1§<br>§LOGO2§</p>'
      + '<span class="m1">§NAV1§</span><span class="m2">§NAV2§</span><span class="home">§NAV3§</span><span class="burger" aria-hidden="true"></span>'
      + '<h1 class="c1">§C1A§<br>§C1B§</h1><p class="c2">§C2§</p>'
      + '<span class="btn">§BTN§</span><span class="go">' + ICON['arrow'] + '</span>'
      + '<p class="c3">§C3§</p>\n  ')

S2 = ('\n    ' + img('meet', 'meeting', '§ALT2§') + '<div class="dots"></div>'
      + '<h1 class="ttl">§T2A§<br>§T2B§</h1><p class="lead p20">§L2§</p>'
      + '<div class="card k1"><span class="ib">' + ICON['bars'] + '</span><h2>§H§</h2><p>§CP§</p></div>'
      + '<div class="card k2"><span class="ib">' + ICON['laptop'] + '</span><h2>§H§</h2><p>§CP§</p></div>\n  ')

S3 = ('\n    <h1 class="ttl">§T3A§<br>§T3B§</h1><p class="lead p20">§L3§</p>'
      + ''.join('<span class="chk" style="top:%dpx">%s</span><p class="chk-t" style="top:%dpx">§K%d§</p>' % (t, ICON['check'], t + 8, i % 2 + 1) for i, t in enumerate((413, 476, 538, 600)))
      + ''.join('<div class="row" style="top:%dpx"><h2>§H§</h2><p>§RP§</p></div><span class="num" style="top:%dpx">0%d</span>' % (t, t + 33, i + 1) for i, t in enumerate((86, 280, 474)))
      + '<div class="dots"></div>\n  ')

S4 = ('\n    <p class="kick">§KICK§</p><h1 class="ttl">§T4§</h1><p class="lead">§L4§</p>'
      + img('trainer', 'trainer', '§ALT4§')
      + ''.join('<div class="col c%d"><span class="n">0%d.</span><h2>§H§</h2><p>§CP4§</p></div>' % (i, i) for i in range(1, 5)) + '\n  ')

S5 = ('\n    <p class="kick">§KICK§</p><h1 class="ttl">§T5§</h1><p class="lead">§L5§</p>'
      + '<h2 class="h24">§H§</h2><p class="sub p20">§SUB§</p>'
      + '<div class="nl" style="top:454px"><b>01</b><span>§N1§</span></div>'
      + '<div class="nl on" style="top:524px"><b>02</b><span>§N2§</span></div>'
      + '<div class="nl" style="top:588px"><b>03</b><span>§N3§</span></div>'
      + img('w1', 'workshop-1', '§ALT5A§') + img('w2', 'workshop-2', '§ALT5B§') + img('w3', 'workshop-3', '§ALT5C§')
      + '<p class="ov">§OV§</p>\n  ')

S6 = ('\n    <h1 class="ttl">§T6§</h1><p class="lead">§L6§</p><div class="line"></div>'
      + ''.join('<span class="st st%d">%d</span>' % (i, i) for i in (1, 2, 3))
      + ''.join('<div class="box b%d"><h2>§A%d§</h2><p>§AP§</p></div>' % (i, i) for i in (1, 2, 3)) + '\n  ')

S7 = ('\n    <h1 class="ttl">§T7§</h1><p class="lead">§L6§</p>'
      + ''.join('<div class="q" style="inset-inline-start:%dpx"><h2>§H§</h2><p>§CP4§</p><span class="big" aria-hidden="true">%d</span></div>' % (x, i + 1) for i, x in enumerate((72, 304, 536, 768, 999))) + '\n  ')

S8 = ('\n    <h1 class="ttl">§T8A§<br>§T8B§</h1><p class="lead">§L8§</p>'
      + ''.join('<span class="chk" style="top:%dpx">%s</span><p class="chk-t" style="top:%dpx">§K8§</p>' % (t, ICON['check'], t - 1) for t in (447, 526, 604))
      + ''.join('<span class="dot %s" style="top:%dpx">0%d</span><h2 class="h" style="top:%dpx">§H§</h2><p class="t" style="top:%dpx">§T8P§</p>' % (c, t, i + 1, t + o, t + o + 39) for i, (c, t, o) in enumerate((('d', 77, 74), ('o', 286, 67), ('o', 489, 67))))
      + img('', 'desk', '§ALT8A§').replace('class="ph "', 'class="ph" style="top:71px"')
      + img('', 'laptop', '§ALT8B§').replace('class="ph "', 'class="ph" style="top:276px"')
      + img('', 'notes', '§ALT8C§').replace('class="ph "', 'class="ph" style="top:480px"') + '\n  ')

S9 = ('\n    <h1 class="ttl"><b>§T9A§</b> <span>§T9B§</span></h1><p class="lead">§L9§</p>'
      + '<div class="it" style="top:338px;height:126px"><p style="width:365px">§S9A§</p><span class="arr d" style="top:16px">' + ICON['arrow-dn'] + '</span></div>'
      + '<div class="it" style="top:497px;height:66px"><p>§S9B§</p><span class="arr o" style="top:-6px">' + ICON['arrow-up'] + '</span></div>'
      + '<div class="it" style="top:597px;height:63px"><p>§S9B§</p><span class="arr o" style="top:-9px">' + ICON['arrow-up'] + '</span></div>'
      + img('office', 'office', '§ALT9A§') + img('o2', 'office-2', '§ALT9B§') + img('n2', 'notes-2', '§ALT9C§') + '\n  ')

S10 = ('\n    <h1 class="ttl">§T10A§<br>§T10B§</h1><p class="lead">§L10§</p>'
       + '<h2 class="h24">§H§</h2><p class="sub p20">§SUB10§</p>'
       + '<div class="nl" style="top:473px;padding-inline-start:29px"><b>01</b><span>§N1§</span></div>'
       + '<div class="nl on" style="top:543px"><b>02</b><span>§N2§</span></div>'
       + '<div class="nl" style="top:607px;padding-inline-start:29px"><b>03</b><span>§N3§</span></div>'
       + img('phone', 'phone', '§ALT10§') + '<span class="badge">' + ICON['cert'] + '</span>'
       + '<div class="card q1"><span class="ic">' + ICON['web'] + '</span><h2>§H§</h2><p>§CP10§</p></div>'
       + '<div class="card q2"><span class="ic">' + ICON['pen'] + '</span><h2>§H§</h2><p>§CP10§</p></div>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10]

STR = {
    'en': {
        'ALT1': 'Smiling trainee holding a laptop', 'ALT2': 'Trainer presenting to a team in a meeting room',
        'ALT4': 'Trainer explaining a diagram on a screen', 'ALT5A': 'Trainer presenting a chart', 'ALT5B': 'Team working with sticky notes',
        'ALT5C': 'Online quiz on a laptop', 'ALT8A': 'Office desk with documents', 'ALT8B': 'Person taking an online quiz',
        'ALT8C': 'Notebook with key points', 'ALT9A': 'Organized office desk', 'ALT9B': 'Desk with books and laptop',
        'ALT9C': 'Key points notebook and coffee', 'ALT10': 'Certificate displayed on a phone',
        'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE', 'NAV1': 'Contact', 'NAV2': 'About', 'NAV3': 'Home',
        'C1A': 'CORPORATE', 'C1B': 'TRAINING', 'C2': 'PRESENTATION TEMPLATE', 'BTN': 'Edit Text Here',
        'C3': 'This is a sample text. You can edit this text.',
        'H': 'Edit Text Here',
        'T2A': 'Course', 'T2B': 'Introduction',
        'L2': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
        'CP': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your text here.',
        'T3A': 'Module', 'T3B': 'Outline Slide',
        'L3': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your desired text here. You can add sample text.',
        'K1': 'This is a sample text. Insert your text here.', 'K2': 'You can add sample text. Insert your text here.',
        'RP': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'KICK': 'CONTENT SLIDE', 'T4': 'Theory Overview',
        'L4': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your desired text here. You can add sample text.',
        'CP4': 'This is a sample text. Insert your desired text here. You can add text.',
        'T5': 'Deep Dive',
        'L5': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your desired text here.',
        'SUB': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'N1': 'This is a sample text', 'N2': 'Insert your desired text here', 'N3': 'You can add sample text',
        'OV': 'This is a sample text. Insert your desired text here. You can add text.',
        'T6': 'Activity Slide',
        'L6': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your desired text here.',
        'A1': 'Activity Training #1', 'A2': 'Activity Training #2', 'A3': 'Activity Training #3',
        'AP': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your text here. You can add sample text. Insert your text here.',
        'T7': 'Knowledge Check',
        'T8A': 'Case Study', 'T8B': '&amp; Application',
        'L8': 'This is a sample text. Insert your text here. You can add sample text. Insert your sample text here. You can add sample text. Insert your text here.',
        'K8': 'This is a sample text. Insert your text here. You can add sample text.',
        'T8P': 'This is a sample text. Insert your desired text here.',
        'T9A': 'Summary', 'T9B': 'Slide',
        'L9': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your text here.',
        'S9A': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here.',
        'S9B': 'This is a sample text. Insert your text here.',
        'T10A': 'Resources', 'T10B': '&amp; Certificate',
        'L10': 'This is a sample text. Insert your text here. You can add sample text. Insert your text here. You can add sample text.',
        'SUB10': 'This is a sample text. Insert your desired text here.',
        'CP10': 'This is a sample text. Insert your text here. You can add sample text. Insert your sample text here.',
    },
    'ar': {
        'ALT1': 'متدرّبة مبتسمة تحمل حاسوبًا محمولًا', 'ALT2': 'مدرّب يقدّم عرضًا لفريق في قاعة اجتماعات',
        'ALT4': 'مدرّب يشرح مخططًا على الشاشة', 'ALT5A': 'مدرّب يعرض رسمًا بيانيًا', 'ALT5B': 'فريق يعمل بالملاحظات اللاصقة',
        'ALT5C': 'اختبار إلكتروني على حاسوب محمول', 'ALT8A': 'مكتب عليه مستندات', 'ALT8B': 'شخص يؤدي اختبارًا إلكترونيًا',
        'ALT8C': 'دفتر بالنقاط الرئيسية', 'ALT9A': 'مكتب منظّم', 'ALT9B': 'مكتب عليه كتب وحاسوب',
        'ALT9C': 'دفتر النقاط الرئيسية وفنجان قهوة', 'ALT10': 'شهادة معروضة على هاتف',
        'LOGO1': 'شعار شركتك', 'LOGO2': 'هنا', 'NAV1': 'تواصل', 'NAV2': 'من نحن', 'NAV3': 'الرئيسية',
        'C1A': 'التدريب', 'C1B': 'المؤسسي', 'C2': 'قالب عرض تقديمي', 'BTN': 'عدّل النص هنا',
        'C3': 'هذا نص توضيحي. يمكنك تعديل هذا النص.',
        'H': 'عدّل النص هنا',
        'T2A': 'مقدمة', 'T2B': 'الدورة',
        'L2': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
        'CP': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك هنا.',
        'T3A': 'مخطط', 'T3B': 'الوحدات التدريبية',
        'L3': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'K1': 'هذا نص توضيحي. أدرج نصك هنا.', 'K2': 'يمكنك إضافة نص توضيحي. أدرج نصك هنا.',
        'RP': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'KICK': 'شريحة محتوى', 'T4': 'نظرة على النظرية',
        'L4': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'CP4': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص.',
        'T5': 'التعمّق',
        'L5': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'SUB': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'N1': 'هذا نص توضيحي', 'N2': 'أضف النص المطلوب هنا', 'N3': 'يمكنك إضافة نص توضيحي',
        'OV': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص.',
        'T6': 'شريحة النشاط',
        'L6': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'A1': 'النشاط التدريبي رقم 1', 'A2': 'النشاط التدريبي رقم 2', 'A3': 'النشاط التدريبي رقم 3',
        'AP': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك هنا. يمكنك إضافة نص توضيحي. أدرج نصك هنا.',
        'T7': 'التحقق من المعرفة',
        'T8A': 'دراسة حالة', 'T8B': 'وتطبيق',
        'L8': 'هذا نص توضيحي. أدرج نصك هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. يمكنك إضافة نص توضيحي. أدرج نصك هنا.',
        'K8': 'هذا نص توضيحي. أدرج نصك هنا. يمكنك إضافة نص توضيحي.',
        'T8P': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'T9A': 'شريحة', 'T9B': 'الملخص',
        'L9': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي. أدرج نصك هنا.',
        'S9A': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا.',
        'S9B': 'هذا نص توضيحي. أدرج نصك هنا.',
        'T10A': 'الموارد', 'T10B': 'والشهادة',
        'L10': 'هذا نص توضيحي. أدرج نصك هنا. يمكنك إضافة نص توضيحي. أدرج نصك هنا. يمكنك إضافة نص توضيحي.',
        'SUB10': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'CP10': 'هذا نص توضيحي. أدرج نصك هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا.',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'hr', 'icon': '🎓',
    'name': 'التدريب المؤسسي', 'nameEn': 'Corporate Training',
    'description': 'عشر شرائح لدورة تدريبية: غلاف، مقدمة، مخطط الوحدات، النظرية، تعمّق، نشاط، تحقق، دراسة حالة، ملخص، وشهادة',
    'descriptionEn': 'Ten training slides: cover, intro, module outline, theory, deep dive, activity, quiz, case study, summary, certificate',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'مقدمة الدورة', 'titleEn': 'Course Introduction'},
        {'title': 'مخطط الوحدات', 'titleEn': 'Module Outline'},
        {'title': 'نظرة على النظرية', 'titleEn': 'Theory Overview'},
        {'title': 'التعمّق', 'titleEn': 'Deep Dive'},
        {'title': 'شريحة النشاط', 'titleEn': 'Activity Slide'},
        {'title': 'التحقق من المعرفة', 'titleEn': 'Knowledge Check'},
        {'title': 'دراسة حالة وتطبيق', 'titleEn': 'Case Study & Application'},
        {'title': 'الملخص', 'titleEn': 'Summary'},
        {'title': 'الموارد والشهادة', 'titleEn': 'Resources & Certificate'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور وغيّر النصوص فقط؛ العنصر المُبرز في القوائم المرقّمة يحمل الصنف on.',
}
