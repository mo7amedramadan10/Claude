# -*- coding: utf-8 -*-
# نموذج «مقترح بطولة غولف»: تسع شرائح بالأخضر الداكن والبيج مع لمسات صفراء وصور فوتوغرافية مقصوصة من الأصل.
KEY = 'sl-golf-tournament-proposal'
TITLE = {'ar': 'مقترح بطولة غولف', 'en': 'Golf Tournament Proposal'}
COMMENT = 'نموذج «مقترح بطولة غولف»: غلاف بصورة مائلة الحافة، ونظرة عامة ببطاقات صور، وجدول زمني، وخريطة الملعب، وباقات الرعاية، وفئات الجوائز، والتسجيل، والميزانية، وشريحة شكر. الألوان: أخضر داكن وأخضر متوسط وبيج وأصفر.'
VARS = '--ink: #262626; --accent: #365E29; --bg: #FFFFFF; --green: #365E29; --green-2: #4A7D38; --beige: #F3EBE0; --yellow: #F6FF1F; --gray: #7F7F7F; --gray-2: #5E5E5E; --soft: #E3E8DC;'

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/sl-golf-tournament-proposal/assets/'

STYLE = """  /* عناصر مشتركة: العنوان الفرعي والعنوان الرئيسي والفقرة الرمادية */
  .frame h1, .frame h2, .frame h3, .frame p { margin: 0; }
  .sub { position: absolute; font-size: 22.5px; line-height: 1; color: var(--gray); white-space: nowrap; }
  .ttl { position: absolute; font-size: 56px; line-height: 61px; font-weight: 700; color: var(--green); letter-spacing: -0.5px; }
  .para { position: absolute; font-size: 20px; line-height: 25.5px; color: var(--gray); }
  html[lang="ar"] .ttl { letter-spacing: 0; font-weight: 800; }
  html[lang="ar"] .para { font-size: 20px; line-height: 27px; }
  .band { position: absolute; inset-inline-start: 0; width: 1280px; background: var(--beige); }
  .ph { position: absolute; display: block; object-fit: cover; }
  .ic svg { display: block; width: 100%; height: 100%; }

  /* 1) الغلاف */
  .s1 .ph1 { top: 0; inset-inline-start: 0; width: 545px; height: 720px; clip-path: polygon(0 0, 539px 0, 410px 720px, 0 720px); }
  /* في العربية تُعكس الصورة نفسها فتنعكس حافتها المائلة معها */
  html[dir="rtl"] .s1 .ph1 { transform: scaleX(-1); }
  .s1 .deco { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .s1 .deco { transform: scaleX(-1); }
  .s1 .logo { position: absolute; top: 38px; inset-inline-end: 53px; width: 75px; height: 80px; color: var(--green-2); }
  .s1 .t1, .s1 .t3 { position: absolute; inset-inline-start: 570px; font-weight: 700; line-height: 1; color: var(--ink); white-space: nowrap; letter-spacing: -4.5px; }
  .s1 .t1 { top: 155px; font-size: 150px; }
  .s1 .t3 { top: 448px; font-size: 104px; letter-spacing: -3.6px; }
  .s1 .t2 { position: absolute; top: 324px; inset-inline-start: 554px; width: 560px; height: 101px; border-radius: 10px; background: var(--green-2); color: #fff; font-size: 76px; font-weight: 700; line-height: 101px; text-align: center; letter-spacing: -2.5px; white-space: nowrap; }
  .s1 .t4 { position: absolute; top: 572px; inset-inline-start: 572px; font-size: 31px; line-height: 1; letter-spacing: 6.3px; color: #6E8F62; white-space: nowrap; }
  .s1 .tab { position: absolute; bottom: 0; inset-inline-end: 0; width: 253px; height: 69px; background: var(--green-2); border-start-start-radius: 36px; color: var(--yellow); font-size: 22px; line-height: 69px; padding-inline-start: 69px; white-space: nowrap; }
  html[lang="ar"] .s1 .t1, html[lang="ar"] .s1 .t3 { letter-spacing: 0; font-weight: 800; }
  html[lang="ar"] .s1 .t1 { top: 130px; font-size: 150px; }
  html[lang="ar"] .s1 .t3 { top: 432px; font-size: 120px; }
  html[lang="ar"] .s1 .t2 { letter-spacing: 0; font-weight: 800; font-size: 80px; line-height: 124px; }
  html[lang="ar"] .s1 .t4 { letter-spacing: 0; font-size: 34px; top: 568px; }

  /* 2) نظرة عامة على الفعالية */
  .s2 .band { top: 0; height: 340px; }
  .s2 .sub { top: 84px; inset-inline-start: 76px; }
  .s2 .ttl { top: 127px; inset-inline-start: 74px; width: 300px; }
  html[lang="ar"] .s2 .ttl { width: 320px; top: 122px; }
  .s2 .meta { position: absolute; inset-inline-start: 73px; display: flex; align-items: center; gap: 14px; font-size: 20px; color: var(--green); white-space: nowrap; }
  .s2 .meta .ic { width: 25px; height: 25px; color: var(--green-2); }
  .s2 .m1 { top: 431px; } .s2 .m2 { top: 475px; }
  .s2 .para { top: 537px; inset-inline-start: 76px; width: 292px; }
  .s2 .card { position: absolute; top: 79px; width: 270px; height: 570px; border-radius: 22px; background: var(--green); }
  .s2 .c1 { inset-inline-start: 407px; } .s2 .c2 { inset-inline-start: 689px; } .s2 .c3 { inset-inline-start: 970px; }
  .s2 .card img { position: absolute; top: 13px; inset-inline-start: 15px; width: 240px; height: 403px; border-radius: 18px; object-fit: cover; }
  .s2 .card h3 { position: absolute; top: 451px; inset-inline-start: 29px; font-size: 20px; line-height: 1; font-weight: 700; color: var(--yellow); white-space: nowrap; }
  .s2 .card p { position: absolute; top: 487px; inset-inline-start: 29px; width: 225px; font-size: 20px; line-height: 25px; color: var(--soft); }

  /* 3) جدول الفعالية */
  .s3 .band { top: 455px; height: 265px; }
  .s3 .sub, .s4 .sub, .s7 .sub { top: 84px; inset-inline-start: 76px; }
  .s3 .ttl, .s4 .ttl, .s7 .ttl { top: 127px; inset-inline-start: 74px; white-space: nowrap; }
  .s3 .para { top: 222px; inset-inline-start: 76px; width: 490px; }
  .s3 .ph3 { top: 367px; inset-inline-start: 71px; width: 510px; height: 287px; border-radius: 22px; }
  .s3 .tm { position: absolute; width: 270px; height: 287px; border-radius: 25px; background: var(--green); }
  .s3 .q1 { top: 62px; inset-inline-start: 686px; } .s3 .q2 { top: 62px; inset-inline-start: 967px; }
  .s3 .q3 { top: 367px; inset-inline-start: 686px; } .s3 .q4 { top: 367px; inset-inline-start: 967px; }
  .s3 .tm .hr { position: absolute; top: 48px; inset-inline-start: 28px; font-size: 30px; line-height: 1; font-weight: 700; color: var(--yellow); white-space: nowrap; }
  .s3 .tm h3 { position: absolute; top: 146px; inset-inline-start: 28px; font-size: 25px; line-height: 1; font-weight: 700; color: #fff; white-space: nowrap; }
  .s3 .tm p { position: absolute; top: 189px; inset-inline-start: 28px; width: 225px; font-size: 20px; line-height: 25px; color: var(--soft); }

  /* 4) خريطة الملعب */
  .s4 .ph4 { top: 0; inset-inline-start: 624px; width: 656px; height: 720px; border-start-start-radius: 55px; }
  /* تُعكس الصورة في العربية حتى تقع حوافها المغطّاة تحت اللوحة المعكوسة؛ والزوايا تُبدَّل لأن الانعكاس يقلبها */
  html[dir="rtl"] .s4 .ph4 { transform: scaleX(-1); border-start-start-radius: 0; border-start-end-radius: 55px; }
  .s4 .panel { position: absolute; top: 273px; inset-inline-start: 0; width: 676px; height: 447px; background: var(--beige); border-start-end-radius: 62px; }
  .s4 .it { position: absolute; inset-inline-start: 0; width: 640px; height: 90px; }
  .s4 .i1 { top: 350px; } .s4 .i2 { top: 471px; } .s4 .i3 { top: 591px; }
  .s4 .it .ic { position: absolute; top: 2px; inset-inline-start: 68px; width: 58px; height: 58px; color: var(--green-2); }
  .s4 .it h3 { position: absolute; top: 0; inset-inline-start: 174px; font-size: 30px; line-height: 1; font-weight: 700; color: var(--ink); white-space: nowrap; letter-spacing: -0.3px; }
  .s4 .it p { position: absolute; top: 50px; inset-inline-start: 174px; font-size: 20px; line-height: 1; color: var(--gray-2); white-space: nowrap; }
  html[lang="ar"] .s4 .it h3 { letter-spacing: 0; }

  /* 5) باقات الرعاية */
  .s5 { background: var(--green); }
  .s5 .sub { top: 58px; inset-inline-start: 0; width: 1280px; text-align: center; color: #fff; }
  .s5 .ttl { top: 95px; inset-inline-start: 0; width: 1280px; text-align: center; color: var(--yellow); font-size: 56px; }
  .s5 .pk { position: absolute; top: 203px; width: 363px; height: 449px; border-radius: 22px; background: var(--beige); text-align: center; }
  .s5 .k1 { inset-inline-start: 77px; } .s5 .k2 { inset-inline-start: 459px; } .s5 .k3 { inset-inline-start: 840px; }
  .s5 .pk::before { content: ""; position: absolute; top: 33px; inset-inline-start: 156px; width: 51px; height: 7px; border-radius: 4px; background: var(--green); }
  .s5 .pk .pr { position: absolute; top: 72px; inset-inline-start: 0; width: 100%; font-size: 62px; line-height: 1; font-weight: 700; color: var(--green-2); letter-spacing: -2px; }
  .s5 .pk h3 { position: absolute; top: 155px; inset-inline-start: 0; width: 100%; font-size: 22px; line-height: 1; font-weight: 700; color: var(--green); }
  .s5 .pk ul { position: absolute; top: 204px; inset-inline-start: 52px; width: 260px; margin: 0; padding: 0; list-style: none; }
  .s5 .pk li { height: 54px; line-height: 54px; font-size: 20px; color: #4D4D4D; border-bottom: 1px solid #D3D0C7; white-space: nowrap; }
  .s5 .pk li:last-child { border-bottom: 0; }
  html[lang="ar"] .s5 .pk .pr { letter-spacing: 0; }

  /* 6) فئات الجوائز */
  .s6 .band { top: 0; height: 588px; }
  .s6 .sub { top: 63px; inset-inline-start: 0; width: 1280px; text-align: center; }
  .s6 .ttl { top: 97px; inset-inline-start: 0; width: 1280px; text-align: center; }
  .s6 .pz { position: absolute; bottom: 91px; width: 231px; border-radius: 22px; background: var(--green); color: #fff; text-align: center; }
  .s6 .z1 { inset-inline-start: 46px; height: 309px; } .s6 .z2 { inset-inline-start: 285px; height: 364px; }
  .s6 .z3 { inset-inline-start: 524px; height: 411px; } .s6 .z4 { inset-inline-start: 764px; height: 364px; }
  .s6 .z5 { inset-inline-start: 1003px; height: 309px; }
  .s6 .pin { position: absolute; top: -33px; inset-inline-start: 81px; width: 70px; height: 86px; }
  .s6 .pin svg { position: absolute; inset: 0; width: 70px; height: 86px; }
  .s6 .pin b { position: absolute; top: 21px; inset-inline-start: 0; width: 70px; font-size: 20px; line-height: 24px; font-weight: 700; color: #5A7E14; }
  .s6 .pz .ic { position: absolute; top: var(--it, 84px); inset-inline-start: 87px; width: 57px; height: 57px; }
  .s6 .pz h3 { position: absolute; top: var(--ht, 180px); inset-inline-start: 0; width: 100%; font-size: 26px; line-height: 1; font-weight: 700; }
  .s6 .pz p { position: absolute; top: calc(var(--ht, 180px) + 38px); inset-inline-start: calc(50% - var(--pw, 170px) / 2); width: var(--pw, 170px); font-size: 20px; line-height: 25.5px; color: var(--soft); }
  .s6 .z1, .s6 .z5 { --it: 84px; --ht: 182px; --pw: 120px; }
  .s6 .z2, .s6 .z4 { --it: 87px; --ht: 186px; }
  .s6 .z3 { --it: 84px; --ht: 172px; }
  .s6 .foot { position: absolute; top: 673px; inset-inline-start: 0; width: 1280px; text-align: center; font-size: 20px; line-height: 1; color: var(--gray); white-space: nowrap; }

  /* 7) التسجيل */
  .s7 .band { top: 335px; height: 385px; }
  .s7 .para.p1 { top: 234px; inset-inline-start: 76px; width: 440px; }
  .s7 .ph7 { top: 0; inset-inline-start: 628px; width: 652px; height: 408px; border-start-start-radius: 50px; border-end-end-radius: 50px; }
  html[dir="rtl"] .s7 .ph7 { transform: scaleX(-1); border-start-start-radius: 0; border-end-end-radius: 0; border-start-end-radius: 50px; border-end-start-radius: 50px; }
  .s7 .price { position: absolute; top: 386px; inset-inline-start: 74px; font-size: 112px; line-height: 1; font-weight: 700; color: var(--green-2); letter-spacing: -4px; }
  .s7 .per { position: absolute; top: 510px; inset-inline-start: 76px; font-size: 30px; line-height: 1; color: var(--ink); }
  .s7 .para.p2 { top: 577px; inset-inline-start: 76px; width: 390px; }
  .s7 .rg { position: absolute; width: 346px; height: 168px; border-radius: 14px; background: var(--green); }
  .s7 .r1 { top: 313px; inset-inline-start: 540px; } .s7 .r2 { top: 313px; inset-inline-start: 896px; }
  .s7 .r3 { top: 491px; inset-inline-start: 540px; } .s7 .r4 { top: 491px; inset-inline-start: 896px; }
  .s7 .rg::before { content: ""; position: absolute; top: -4px; inset-inline-start: 31px; width: 84px; height: 8px; border-radius: 4px; background: var(--yellow); }
  .s7 .rg h3 { position: absolute; top: 40px; inset-inline-start: 31px; font-size: 22px; line-height: 1; font-weight: 700; color: #fff; white-space: nowrap; }
  .s7 .rg p { position: absolute; top: 79px; inset-inline-start: 31px; width: 283px; font-size: 20px; line-height: 25px; color: var(--soft); }
  html[lang="ar"] .s7 .price { letter-spacing: 0; }

  /* 8) الميزانية */
  .s8 { background: var(--green); }
  .s8 .sub { top: 64px; inset-inline-start: 83px; color: #fff; }
  .s8 .ttl { top: 92px; inset-inline-start: 82px; color: var(--yellow); }
  .s8 .para { top: 78px; inset-inline-start: 873px; width: 300px; color: #DCE3D4; }
  .s8 .tbl { position: absolute; top: 213px; inset-inline-start: 75px; width: 1130px; height: 449px; border-radius: 22px; background: var(--beige); }
  .s8 .tbl ul { position: absolute; top: 21px; inset-inline-start: 45px; width: 1039px; margin: 0; padding: 0; list-style: none; }
  .s8 .tbl li { display: flex; justify-content: space-between; align-items: center; height: 58px; padding-inline: 10px; border-bottom: 1.5px solid #C9C8BE; font-size: 20px; color: #5E5E5E; }
  .s8 .tbl li b { font-weight: 400; color: #333; }
  .s8 .tbl li.last { border-bottom: 2px solid var(--green-2); }
  .s8 .tbl li.tot { border-bottom: 0; font-size: 26px; font-weight: 700; color: var(--green-2); }
  .s8 .tbl li.tot b { font-weight: 700; color: var(--green-2); }

  /* 9) شكرًا */
  .s9 { background: var(--beige); }
  .s9 .logo { position: absolute; top: 72px; inset-inline-start: 483px; width: 55px; height: 60px; color: var(--green-2); }
  .s9 .co { position: absolute; top: 81px; inset-inline-start: 563px; font-size: 18px; line-height: 23px; letter-spacing: 2px; color: #5A6170; white-space: nowrap; }
  html[lang="ar"] .s9 .co { letter-spacing: 0; }
  .s9 .ty { position: absolute; top: 246px; inset-inline-start: 0; width: 1280px; text-align: center; font-size: 179px; line-height: 1; font-weight: 700; color: var(--green); letter-spacing: -6.5px; white-space: nowrap; }
  html[lang="ar"] .s9 .ty { letter-spacing: 0; font-weight: 800; top: 218px; font-size: 180px; }
  .s9 .pill { position: absolute; top: 493px; inset-inline-start: 185px; width: 910px; height: 78px; border-radius: 39px; background: var(--green); color: #fff; font-size: 22px; font-weight: 700; line-height: 78px; text-align: center; }
  .s9 .ct { position: absolute; top: 636px; display: flex; align-items: center; gap: 12px; font-size: 21px; line-height: 26px; color: var(--gray); white-space: nowrap; }
  .s9 .ct .ic { width: 28px; height: 28px; color: var(--green-2); flex: none; }
  .s9 .t1 { inset-inline-start: 73px; } .s9 .t2 { inset-inline-start: 378px; } .s9 .t3 { inset-inline-start: 679px; } .s9 .t4 { inset-inline-start: 980px; }"""

ICONS = {
    'logo': '<svg viewBox="0 0 80 84" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M24 6C40 2 62 6 72 12c6 4 7 40 3 58-2 8-30 12-52 12C10 82 5 74 4 50 3 26 6 10 24 6zm2 14c-6 2-8 8-8 28 0 14 2 18 8 19 14 2 32 1 37-3 3-8 4-34 1-38-8-5-27-8-38-6z"/><path d="M17 16 27 5" stroke="#fff" stroke-width="3.5"/><path d="M63 79 73 68" stroke="#fff" stroke-width="3.5"/></svg>',
    'clock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="10.2"/><path d="M12 6.2V12l3.6 2.6" stroke-linecap="round"/></svg>',
    'pin': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 1.8a7 7 0 0 0-7 7c0 5.2 7 13.4 7 13.4s7-8.2 7-13.4a7 7 0 0 0-7-7zm0 9.6a2.6 2.6 0 1 1 0-5.2 2.6 2.6 0 0 1 0 5.2z"/></svg>',
    'award': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M12 1.2l1.7 1.2 2-.2.8 1.9 1.8 1-.2 2 1.2 1.7-1.2 1.7.2 2-1.8 1-.8 1.9-2-.2L12 16.3l-1.7-1.1-2 .2-.8-1.9-1.8-1 .2-2L4.7 8.8l1.2-1.7-.2-2 1.8-1 .8-1.9 2 .2zM12 4.6a4.2 4.2 0 1 0 0 8.4 4.2 4.2 0 0 0 0-8.4z"/><path d="M8 15.3 5.8 21.5l2.9-.6 1.6 2.1 1.9-5.6zM16 15.3l2.2 6.2-2.9-.6-1.6 2.1-1.9-5.6z"/></svg>',
    'dine': '<svg viewBox="0 0 26 18" fill="currentColor" aria-hidden="true"><circle cx="13" cy="9" r="7.6" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="13" cy="9" r="5.4"/><path d="M1 1.5v4.3c0 .9.5 1.5 1.1 1.8V17h1.3V7.6c.6-.3 1.1-.9 1.1-1.8V1.5h-.8v3.8h-.6V1.5h-.7v3.8h-.6V1.5z"/><path d="M24.8 1.2c-1.5.7-2.3 2.6-2.3 5V10h1v7h1.3z"/></svg>',
    'tree': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 1.5c-2 0-3.7 1.2-4.3 3A3.9 3.9 0 0 0 3.5 8.4c0 .9.3 1.7.8 2.4A3.7 3.7 0 0 0 7.6 17c1.1 0 2.1-.4 2.9-1.1l.3 2.2-3 3.4h1.9l1.9-2 .2 2.9h1.6l.2-2.9 1.9 2h1.9l-3-3.4.3-2.2c.8.7 1.8 1.1 2.9 1.1a3.7 3.7 0 0 0 3.3-6.2c.5-.7.8-1.5.8-2.4a3.9 3.9 0 0 0-4.2-3.9c-.6-1.8-2.3-3-4.3-3z"/></svg>',
    'car': '<svg viewBox="0 0 32 18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M3 13.5h-.5A1.5 1.5 0 0 1 1 12V9.6c0-.9.6-1.6 1.5-1.8l4.3-.9 3.6-4c.6-.6 1.4-1 2.3-1h7.1c1 0 1.9.4 2.5 1.2l2.8 3.6 3.9.8c.9.2 1.6 1 1.6 1.9V12a1.5 1.5 0 0 1-1.5 1.5H29"/><path d="M10.5 13.5h11"/><path d="M9.5 6.9 12 4h4.5v2.9zM18.5 4h2.2l2.2 2.9h-4.4z" fill="currentColor" stroke="none"/><circle cx="6.8" cy="13.5" r="2.7"/><circle cx="25.2" cy="13.5" r="2.7"/></svg>',
    'thumb': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M1.5 10h4.3v11H1.5z"/><path d="M7.3 10.3 11.6 3c1.2-.4 2.6.5 2.5 1.9L13.6 9h6.2c1.4 0 2.4 1.2 2.1 2.5l-1.6 7.4A2.6 2.6 0 0 1 17.8 21H7.3z"/><path d="M14.5 12.6h7M14.5 15.6h6.4M14.5 18.4h5.6" stroke="#365E29" stroke-width="1.1"/></svg>',
    'team': '<svg viewBox="0 0 30 20" fill="currentColor" aria-hidden="true"><circle cx="15" cy="5" r="3.6"/><circle cx="6.5" cy="6.5" r="2.8"/><circle cx="23.5" cy="6.5" r="2.8"/><path d="M8.5 19.5v-2.3c0-3.4 2.9-6.4 6.5-6.4s6.5 3 6.5 6.4v2.3z"/><path d="M1 18v-1.6c0-2.6 2.3-4.8 5.3-4.8 1 0 1.9.2 2.6.7a8 8 0 0 0-2 5.7z"/><path d="M29 18v-1.6c0-2.6-2.3-4.8-5.3-4.8-1 0-1.9.2-2.6.7a8 8 0 0 1 2 5.7z"/></svg>',
    'map': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M12.5 7.6 9 6.2 2.2 8.8v13l6.8-2.6 6.4 2.6 6.4-2.6V12"/><path d="M9 6.2v13M15.4 12.4v9.4"/><path d="M17.5 1.6a3.4 3.4 0 0 0-3.4 3.4c0 2.6 3.4 6.4 3.4 6.4s3.4-3.8 3.4-6.4a3.4 3.4 0 0 0-3.4-3.4zm0 4.7a1.3 1.3 0 1 1 0-2.6 1.3 1.3 0 0 1 0 2.6z" fill="currentColor" stroke="none"/></svg>',
    'send': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" aria-hidden="true"><path d="M22.5 2 1.5 10.4l6.4 2.6L22.5 2zM22.5 2 16 21.5l-8.1-8.5M7.9 13v7.3l3.4-3.8"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5.6 1.8 8.7 5c.5.5.5 1.3 0 1.8L7 8.5a14 14 0 0 0 8.5 8.5l1.7-1.7c.5-.5 1.3-.5 1.8 0l3.2 3.1c.5.5.5 1.3 0 1.8l-2 2c-.8.8-2 1-3 .6C10.6 20.4 3.6 13.4 1.2 6.8c-.4-1-.2-2.2.6-3l2-2c.5-.5 1.3-.5 1.8 0z"/></svg>',
}


def ic(name):
    return '<span class="ic">%s</span>' % ICONS[name]


def img(cls, name, alt):
    return '<img class="ph %s" src="%s%s.jpg" alt="§%s§">' % (cls, A, name, alt)


S1 = ('\n    ' + img('ph1', 'clubs', 'ALT1')
      + '\n    <svg class="deco" viewBox="0 0 1280 720" aria-hidden="true"><polygon points="0,0 45,0 0,245" fill="#4A7D38"/><line x1="555" y1="0" x2="427" y2="720" stroke="#4A7D38" stroke-width="2.2"/></svg>'
      + '\n    <span class="logo ic">' + ICONS['logo'] + '</span>'
      + '\n    <h1 class="t1">§C1§</h1><p class="t2">§C2§</p><p class="t3">§C3§</p>'
      + '\n    <p class="t4">§C4§</p>\n    <p class="tab">§C5§</p>\n  ')

S2 = ('\n    <div class="band"></div>\n    <p class="sub">§SUB§</p>\n    <h1 class="ttl">§T2§</h1>'
      + '\n    <p class="meta m1">' + ic('clock') + '<span>§DATE§</span></p>'
      + '\n    <p class="meta m2">' + ic('pin') + '<span>§PLACE§</span></p>'
      + '\n    <p class="para">§P2§</p>'
      + ''.join('\n    <div class="card c%d">%s<h3>§O%dH§</h3><p>§SHORT§</p></div>' % (i, '<img src="%s%s.jpg" alt="§O%dA§">' % (A, n, i), i)
                for i, n in ((1, 'handshake'), (2, 'booths'), (3, 'lounge')))
      + '\n  ')

S3 = ('\n    <div class="band"></div>\n    <p class="sub">§SUB§</p>\n    <h1 class="ttl">§T3§</h1>\n    <p class="para">§P3§</p>'
      + '\n    ' + img('ph3', 'course', 'ALT3')
      + ''.join('\n    <div class="tm q%d"><p class="hr">§Q%dT§</p><h3>§Q%dH§</h3><p>§SHORT§</p></div>' % (i, i, i) for i in range(1, 5))
      + '\n  ')

S4 = ('\n    <p class="sub">§SUB§</p>\n    <h1 class="ttl">§T4§</h1>\n    ' + img('ph4', 'aerial', 'ALT4')
      + '\n    <div class="panel"></div>'
      + ''.join('\n    <div class="it i%d">%s<h3>§M%dH§</h3><p>§SHORT§</p></div>' % (i, ic(n), i) for i, n in ((1, 'award'), (2, 'dine'), (3, 'tree')))
      + '\n  ')

S5 = ('\n    <p class="sub">§SUB§</p>\n    <h1 class="ttl">§T5§</h1>'
      + ''.join('\n    <div class="pk k%d"><p class="pr">§K%dP§</p><h3>§K%dN§</h3><ul><li>§K%dA§</li><li>§K%dB§</li><li>§K%dC§</li><li>§SAMPLE§</li></ul></div>' % (i, i, i, i, i, i) for i in range(1, 4))
      + '\n  ')

PIN = '<svg viewBox="0 0 70 86" aria-hidden="true"><path d="M35 82 14.6 57.4A30 30 0 1 1 55.4 57.4z" fill="#F6FF1F" stroke="#F3EBE0" stroke-width="5" stroke-linejoin="round"/></svg>'
S6 = ('\n    <div class="band"></div>\n    <p class="sub">§SUB§</p>\n    <h1 class="ttl">§T6§</h1>'
      + ''.join('\n    <div class="pz z%d"><span class="pin">%s<b>%s</b></span>%s<h3>§Z%dH§</h3><p>§Z%dP§</p></div>' % (i, PIN, num, ic(n), i, i)
                for i, num, n in ((1, '04', 'car'), (2, '02', 'thumb'), (3, '01', 'award'), (4, '03', 'team'), (5, '05', 'map')))
      + '\n    <p class="foot">§F6§</p>\n  ')

S7 = ('\n    <div class="band"></div>\n    <p class="sub">§SUB§</p>\n    <h1 class="ttl">§T7§</h1>\n    <p class="para p1">§P3§</p>'
      + '\n    ' + img('ph7', 'cart', 'ALT7')
      + '\n    <p class="price">§PRICE§</p>\n    <p class="per">§PER§</p>\n    <p class="para p2">§P7§</p>'
      + ''.join('\n    <div class="rg r%d"><h3>§R%dH§</h3><p>§R7§</p></div>' % (i, i) for i in range(1, 5))
      + '\n  ')

S8 = ('\n    <p class="sub">§SUB§</p>\n    <h1 class="ttl">§T8§</h1>\n    <p class="para">§P2§</p>'
      + '\n    <div class="tbl"><ul>'
      + ''.join('<li%s><span>§B%dL§</span><b>§B%dV§</b></li>' % (' class="last"' if i == 6 else '', i, i) for i in range(1, 7))
      + '<li class="tot"><span>§BTL§</span><b>§BTV§</b></li></ul></div>\n  ')

S9 = ('\n    <span class="logo ic">' + ICONS['logo'] + '</span><p class="co">§CO1§<br>§CO2§</p>'
      + '\n    <h1 class="ty">§TY§</h1>\n    <p class="pill">§READY§</p>'
      + '\n    <p class="ct t1">' + ic('pin') + '<span>§PLACE§</span></p>'
      + '<p class="ct t2">' + ic('clock') + '<span>§DATE§</span></p>'
      + '<p class="ct t3">' + ic('send') + '<span>§MAIL§</span></p>'
      + '<p class="ct t4">' + ic('phone') + '<span>§TEL§</span></p>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9]

B = lambda s: '<bdi dir="ltr">%s</bdi>' % s

STR = {
    'en': {
        'ALT1': 'Golf clubs on the grass', 'C1': 'GOLF', 'C2': 'TOURNAMENT', 'C3': 'PROPOSAL', 'C4': 'PRESENTATION TEMPLATE', 'C5': 'Add text here',
        'SUB': 'Add subheading here', 'T2': 'Event Overview', 'DATE': 'Add date here', 'PLACE': 'Add place here',
        'P2': 'This is a sample text. Insert your desired text here. This is a sample text. Add text here.',
        'SHORT': 'This is a sample text. Insert your text here.',
        'O1H': 'Friendly Competition', 'O2H': 'Brand Exposure', 'O3H': 'Exclusive Benefits',
        'O1A': 'Two golfers shaking hands', 'O2A': 'Sponsor booths on the course', 'O3A': 'VIP lounge overlooking the course',
        'T3': 'Event Schedule', 'P3': 'This is a sample text. Insert your desired text here. Insert your desired text here.', 'ALT3': 'Golf course with a lake',
        'Q1T': '08:00 am', 'Q2T': '09:00 am', 'Q3T': '12:00 pm', 'Q4T': '03:00 pm',
        'Q1H': 'Rules Briefing', 'Q2H': 'Event Start', 'Q3H': 'Lunch Break', 'Q4H': 'Ceremony',
        'T4': 'Course Map', 'ALT4': 'Aerial view of the golf course',
        'M1H': '18 championship holes', 'M2H': 'Food &amp; beverage stations', 'M3H': 'Parking and shuttle area',
        'T5': 'Sponsorship Packages', 'SAMPLE': 'This is a sample text',
        'K1P': '$5,000', 'K2P': '$10,000', 'K3P': '$15,000', 'K1N': 'SILVER SPONSOR', 'K2N': 'GOLD SPONSOR', 'K3N': 'PLATINUM SPONSOR',
        'K1A': 'Logo placement', 'K1B': 'Social promotion', 'K1C': 'Event recognition',
        'K2A': 'Event branding', 'K2B': 'Exhibition space', 'K2C': 'Marketing exposure',
        'K3A': 'Title branding', 'K3B': 'Premium booth', 'K3C': 'VIP invitations',
        'T6': 'Prize Categories', 'Z1H': 'Drive', 'Z2H': 'Runner-Up', 'Z3H': 'Champion', 'Z4H': 'Third Place', 'Z5H': 'Longest',
        'Z1P': 'This is a sample text.', 'Z2P': 'This is a sample text. Insert your text here.', 'Z3P': 'This is a sample text. Insert your text here.',
        'Z4P': 'This is a sample text. Insert your text here.', 'Z5P': 'This is a sample text.',
        'F6': 'This is a sample text. Insert your desired text here. Insert your desired text here. This is a sample text. Insert your text here.',
        'T7': 'Registration', 'ALT7': 'Golf cart between stone walls', 'PRICE': '$250', 'PER': '/participant',
        'P7': 'Insert your desired text here. Insert your desired text here. This is a sample text.',
        'R1H': 'Green Fee', 'R2H': 'Tournament Kit', 'R3H': 'Lunch &amp; Refreshments', 'R4H': 'Award Ceremony',
        'R7': 'This is a sample text. Insert your text here. Add text here.',
        'T8': 'Budget',
        'B1L': 'Golf Course Rental', 'B2L': 'Tournament Operations Team', 'B3L': 'Food &amp; Beverage Services', 'B4L': 'Marketing &amp; Promotion',
        'B5L': 'Awards &amp; Prizes', 'B6L': 'Event Contingency Fund', 'BTL': 'Total Estimated Budget',
        'B1V': '$12,000', 'B2V': '$8,500', 'B3V': '$6,000', 'B4V': '$3,500', 'B5V': '$7,000', 'B6V': '$3,000', 'BTV': '$40,000',
        'CO1': 'YOUR COMPANY', 'CO2': 'LOGO HERE', 'TY': 'Thank you!', 'READY': 'Ready to Join the Tournament?',
        'MAIL': 'Add email here', 'TEL': '+1 (234) 567890',
    },
    'ar': {
        'ALT1': 'مضارب غولف على العشب', 'C1': 'مقترح', 'C2': 'بطولة', 'C3': 'الغولف', 'C4': 'قالب عرض تقديمي', 'C5': 'أضف النص هنا',
        'SUB': 'أضف عنوانًا فرعيًا هنا', 'T2': 'نظرة عامة على الفعالية', 'DATE': 'أضف التاريخ هنا', 'PLACE': 'أضف المكان هنا',
        'P2': 'هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي. أضف النص هنا.',
        'SHORT': 'هذا نص توضيحي. أدخل النص هنا.',
        'O1H': 'منافسة ودية', 'O2H': 'انتشار العلامة التجارية', 'O3H': 'مزايا حصرية',
        'O1A': 'لاعبا غولف يتصافحان', 'O2A': 'أجنحة الرعاة في الملعب', 'O3A': 'صالة كبار الشخصيات المطلة على الملعب',
        'T3': 'جدول الفعالية', 'P3': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أدخل النص المطلوب هنا.', 'ALT3': 'ملعب غولف وبحيرة',
        'Q1T': B('08:00') + ' ص', 'Q2T': B('09:00') + ' ص', 'Q3T': B('12:00') + ' م', 'Q4T': B('03:00') + ' م',
        'Q1H': 'شرح القواعد', 'Q2H': 'بدء الفعالية', 'Q3H': 'استراحة الغداء', 'Q4H': 'الحفل الختامي',
        'T4': 'خريطة الملعب', 'ALT4': 'منظر جوي لملعب الغولف',
        'M1H': B('18') + ' حفرة بمواصفات البطولات', 'M2H': 'محطات الطعام والمشروبات', 'M3H': 'منطقة المواقف والنقل الترددي',
        'T5': 'باقات الرعاية', 'SAMPLE': 'هذا نص توضيحي',
        'K1P': B('$5,000'), 'K2P': B('$10,000'), 'K3P': B('$15,000'), 'K1N': 'الراعي الفضي', 'K2N': 'الراعي الذهبي', 'K3N': 'الراعي البلاتيني',
        'K1A': 'وضع الشعار', 'K1B': 'ترويج عبر وسائل التواصل', 'K1C': 'إشادة خلال الفعالية',
        'K2A': 'هوية الفعالية', 'K2B': 'مساحة عرض', 'K2C': 'ظهور تسويقي',
        'K3A': 'اسم الراعي في عنوان البطولة', 'K3B': 'جناح مميز', 'K3C': 'دعوات كبار الشخصيات',
        'T6': 'فئات الجوائز', 'Z1H': 'ضربة البداية', 'Z2H': 'الوصيف', 'Z3H': 'البطل', 'Z4H': 'المركز الثالث', 'Z5H': 'الأطول',
        'Z1P': 'هذا نص توضيحي.', 'Z2P': 'هذا نص توضيحي. أدخل النص هنا.', 'Z3P': 'هذا نص توضيحي. أدخل النص هنا.',
        'Z4P': 'هذا نص توضيحي. أدخل النص هنا.', 'Z5P': 'هذا نص توضيحي.',
        'F6': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أدخل النص المطلوب هنا. هذا نص توضيحي. أدخل النص هنا.',
        'T7': 'التسجيل', 'ALT7': 'عربة غولف بين جدارين حجريين', 'PRICE': B('$250'), 'PER': '/ لكل مشارك',
        'P7': 'أدخل النص المطلوب هنا. أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'R1H': 'رسوم الملعب', 'R2H': 'حقيبة البطولة', 'R3H': 'الغداء والمرطبات', 'R4H': 'حفل توزيع الجوائز',
        'R7': 'هذا نص توضيحي. أدخل النص هنا. أضف النص هنا.',
        'T8': 'الميزانية',
        'B1L': 'استئجار ملعب الغولف', 'B2L': 'فريق تشغيل البطولة', 'B3L': 'خدمات الطعام والمشروبات', 'B4L': 'التسويق والترويج',
        'B5L': 'الجوائز والمكافآت', 'B6L': 'صندوق الطوارئ للفعالية', 'BTL': 'إجمالي الميزانية التقديرية',
        'B1V': B('$12,000'), 'B2V': B('$8,500'), 'B3V': B('$6,000'), 'B4V': B('$3,500'), 'B5V': B('$7,000'), 'B6V': B('$3,000'), 'BTV': B('$40,000'),
        'CO1': 'شعار', 'CO2': 'شركتك هنا', 'TY': 'شكرًا لكم!', 'READY': 'هل أنت مستعد للانضمام إلى البطولة؟',
        'MAIL': 'أضف البريد الإلكتروني هنا', 'TEL': B('+1 (234) 567890'),
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'marketing', 'icon': '⛳',
    'name': 'مقترح بطولة غولف', 'nameEn': 'Golf Tournament Proposal',
    'description': 'تسع شرائح لمقترح بطولة غولف: الغلاف والنظرة العامة والجدول والملعب والرعاية والجوائز والتسجيل والميزانية والشكر',
    'descriptionEn': 'Nine slides for a golf tournament proposal: cover, overview, schedule, course, sponsors, prizes, registration, budget',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'نظرة عامة على الفعالية', 'titleEn': 'Event Overview'},
        {'title': 'جدول الفعالية', 'titleEn': 'Event Schedule', 'needsData': True},
        {'title': 'خريطة الملعب', 'titleEn': 'Course Map', 'needsData': True},
        {'title': 'باقات الرعاية', 'titleEn': 'Sponsorship Packages', 'needsData': True},
        {'title': 'فئات الجوائز', 'titleEn': 'Prize Categories'},
        {'title': 'التسجيل', 'titleEn': 'Registration', 'needsData': True},
        {'title': 'الميزانية', 'titleEn': 'Budget', 'needsData': True},
        {'title': 'شكرًا', 'titleEn': 'Thank You'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور وغيّر النصوص والأرقام فقط (الأوقات والأسعار وبنود الميزانية وإجماليها).',
}
