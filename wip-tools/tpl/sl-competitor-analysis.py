# -*- coding: utf-8 -*-
# نموذج «تحليل المنافسين»: 13 شريحة (غلاف داكن، نظرة عامة، جدول أعمال داكن، ملخص، المشهد السوقي، احتياجات العملاء، المشهد التنافسي،
# ملفات المنافسين، مقارنة القيمة، نقاط القوة والضعف، الفرص والفجوات، الآثار الاستراتيجية، الخطوات التالية الداكنة).
KEY = 'sl-competitor-analysis'
A = '/templates/freeform/' + KEY + '/assets/'
TITLE = {'ar': 'تحليل المنافسين', 'en': 'Competitor Analysis'}
COMMENT = ('نموذج «تحليل المنافسين»: كحلي وبرتقالي، دوائر زخرفية بتدرّج برتقالي-وردي في الزوايا مع خطوط رفيعة، عناوين بلونين وخط فاصل، '
           'بطاقات رمادية بزوايا مدوّرة، جدول المشهد التنافسي، خريطة عالم SVG، وصور مقصوصة من الأصل.')
VARS = ('--ink: #262626; --ink-2: #333333; --accent: #E28E52; --bg: #FFFFFF; --navy: #394F80; --orange: #E28E52; --dark: #182E5D; '
        '--gray: #F2F2F2; --rule: #D8D8D8;')
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">',
         'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .frame h1, .frame h2, .frame h3, .frame p, .frame ul { margin: 0; padding: 0; }
  .frame ul { list-style: none; }
  .frame.s1, .frame.s3, .frame.s13 { background: var(--dark); color: #fff; }
  .deco { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }
  html[dir="rtl"] .deco { transform: scaleX(-1); }
  /* عنوان الشرائح الفاتحة بلونين + خط فاصل */
  .ttl { position: absolute; top: 38px; inset-inline-start: 64px; font-size: 46px; font-weight: 700; line-height: 1.3; color: var(--navy); letter-spacing: -0.4px; white-space: nowrap; }
  html[lang="ar"] .ttl { font-weight: 800; letter-spacing: 0; top: 34px; }
  .ttl .o { color: var(--orange); }
  .rule { position: absolute; top: 115px; inset-inline-start: 64px; width: 1152px; height: 1px; background: var(--rule); }
  .t { font-size: 17.8px; line-height: 23px; color: var(--ink-2); }
  html[lang="ar"] .t { line-height: 26px; }
  .h { font-size: 23px; font-weight: 700; line-height: 29px; color: var(--ink); }
  .box { position: absolute; background: var(--gray); border-radius: 22px; }
  .ph { position: absolute; display: block; object-fit: cover; }
  .ok { flex: none; width: 25px; height: 25px; border-radius: 50%; background: var(--orange); color: #fff; display: grid; place-items: center; }
  .ok svg { width: 14px; height: 14px; }
  .okn { flex: none; width: 16px; height: 16px; border-radius: 50%; background: var(--navy); color: #fff; display: grid; place-items: center; margin-top: 4px; }
  .okn svg { width: 9px; height: 9px; }
  .lst li { display: flex; gap: 18px; align-items: flex-start; }
  .lst li .ok { margin-top: 0; }
  /* 1 الغلاف */
  .s1 .cv { position: absolute; top: 70px; inset-inline-start: 64px; font-size: 70px; font-weight: 700; line-height: 85px; color: #fff; text-transform: uppercase; letter-spacing: -0.3px; }
  html[lang="ar"] .s1 .cv { font-weight: 800; line-height: 96px; top: 60px; }
  .s1 .sub { position: absolute; top: 249px; inset-inline-start: 65px; font-size: 26.5px; color: #fff; }
  .s1 .logo { position: absolute; top: 610px; inset-inline-start: 64px; display: flex; align-items: center; gap: 10px; color: #fff; font-size: 30px; font-weight: 700; letter-spacing: -0.5px; }
  .s1 .logo svg { width: 40px; height: 46px; }
  /* 2 نظرة عامة */
  .s2 .t3 { position: absolute; top: 58px; inset-inline-start: 67px; font-size: 45px; font-weight: 700; line-height: 52px; color: var(--orange); letter-spacing: -0.4px; }
  html[lang="ar"] .s2 .t3 { font-weight: 800; line-height: 58px; top: 52px; }
  .s2 .t3 .n { color: var(--navy); }
  .s2 .lead { position: absolute; top: 237px; inset-inline-start: 68px; width: 380px; font-size: 20px; line-height: 25.5px; }
  .s2 .pn { top: 368px; inset-inline-start: 68px; width: 389px; height: 290px; border-radius: 30px; }
  .s2 .pn ul { position: absolute; top: 41px; inset-inline-start: 29px; }
  .s2 .pn li { height: 82px; gap: 25px; } .s2 .pn li .ok { width: 30px; height: 30px; margin-top: 6px; } .s2 .pn li .ok svg { width: 16px; height: 16px; }
  .s2 .pn .t { width: 262px; font-size: 20px; line-height: 25px; }
  .s2 .cn { position: absolute; top: 61px; inset-inline-start: 496px; width: 341px; height: 598px; border-radius: 40px; background: var(--navy); overflow: hidden; }
  .s2 .cn .t { position: absolute; top: 64px; inset-inline: 70px; text-align: center; color: #fff; font-size: 20px; line-height: 25.5px; }
  .s2 .cn img { position: absolute; top: 220px; inset-inline-start: 0; width: 341px; height: 378px; border-radius: 40px 40px 0 0; object-fit: cover; object-position: 50% 0%; }
  .s2 .co { position: absolute; top: 61px; inset-inline-start: 876px; width: 340px; height: 598px; border-radius: 40px; background: var(--orange); overflow: hidden; }
  .s2 .co img { position: absolute; top: 0; inset-inline-start: 0; width: 340px; height: 377px; border-radius: 0 0 40px 40px; object-fit: cover; }
  .s2 .co .t { position: absolute; top: 441px; inset-inline: 70px; text-align: center; color: #fff; font-size: 20px; line-height: 25.5px; }
  /* 3 جدول الأعمال */
  .s3 .t3 { position: absolute; top: 50px; inset-inline-start: 67px; font-size: 45px; font-weight: 700; line-height: 58px; color: #fff; letter-spacing: -0.4px; }
  html[lang="ar"] .s3 .t3 { font-weight: 800; }
  .s3 .lead { position: absolute; top: 201px; inset-inline-start: 68px; width: 380px; font-size: 20px; line-height: 25.5px; color: #fff; }
  .s3 .ag { position: absolute; width: 333px; height: 98px; border-radius: 14px; background: #384D82; display: flex; align-items: center; padding-inline-start: 19px; gap: 16px; }
  .s3 .ag b { font-size: 45px; font-weight: 300; line-height: 1; color: #fff; width: 52px; flex: none; }
  .s3 .ag span { font-size: 22.5px; font-weight: 700; line-height: 29px; color: #fff; }
  html[lang="ar"] .s3 .ag span { font-size: 23px; }
  /* 4 الملخص */
  .s4 .big { position: absolute; top: 180px; width: 356px; text-align: center; font-size: 92px; font-weight: 700; line-height: 1; color: var(--orange); letter-spacing: -1px; }
  .s4 .sm { top: 291px; width: 356px; height: 128px; border-radius: 16px; display: grid; place-items: center; text-align: center; padding: 0 40px; }
  .s4 .sm .t, .s4 .pi .t { font-size: 20px; line-height: 25px; }
  .s4 .pi { top: 458px; inset-inline-start: 64px; width: 1152px; height: 178px; text-align: center; padding: 30px 150px 0; }
  .s4 .pi h2 { font-size: 30px; font-weight: 700; color: var(--navy); line-height: 1.3; }
  .s4 .pi .t { margin-top: 16px; }
  /* 5 المشهد السوقي */
  .s5 .tl { top: 151px; inset-inline-start: 68px; width: 389px; height: 514px; padding: 33px 30px 0 35px; padding-inline: 35px 30px; }
  .s5 .tl .h { font-size: 25.5px; } .s5 .tl .t { margin-top: 18px; font-size: 18.5px; line-height: 22.5px; width: 325px; }
  html[lang="ar"] .s5 .tl .t { line-height: 26px; }
  .s5 .map { position: absolute; top: 440px; inset-inline-start: 95px; width: 337px; height: 172px; }
  .s5 .tr { inset-inline-start: 544px; width: 672px; height: 156px; padding: 26px 30px 0 87px; padding-inline: 87px 30px; }
  .s5 .tr .h { font-size: 25.5px; line-height: 34px; } .s5 .tr .t { margin-top: 12px; font-size: 18.5px; line-height: 22.5px; width: 492px; }
  .s5 .r1 { top: 151px; } .s5 .r2 { top: 330px; } .s5 .r3 { top: 508px; }
  .s5 .ci { position: absolute; width: 98px; height: 98px; border-radius: 50%; background: var(--navy); color: #fff; display: grid; place-items: center; inset-inline-start: 495px; }
  .s5 .ci svg { width: 46px; height: 46px; }
  /* 6 احتياجات العملاء */
  .s6 .col { position: absolute; top: 165px; width: 268px; height: 459px; border-radius: 30px; overflow: hidden; }
  .s6 .col.nv { background: var(--navy); } .s6 .col.or { background: var(--orange); }
  .s6 .col .g { position: absolute; inset-inline: 0; background: var(--gray); border-radius: 30px; text-align: center; padding: 37px 26px 0; }
  .s6 .col.nv .g { top: 182px; bottom: 0; } .s6 .col.or .g { top: 0; height: 276px; }
  .s6 .col .t { margin-top: 13px; font-size: 18px; line-height: 22.5px; }
  .s6 .col .ic { position: absolute; inset-inline-start: 0; width: 268px; display: grid; place-items: center; color: #fff; }
  .s6 .col.nv .ic { top: 50px; height: 100px; } .s6 .col.or .ic { top: 320px; height: 100px; }
  .s6 .col .ic svg { width: 92px; height: 92px; }
  /* 7 المشهد التنافسي */
  .s7 table { position: absolute; top: 138px; inset-inline-start: 65px; width: 1151px; border-collapse: collapse; table-layout: fixed; font-size: 17.8px; color: var(--ink-2); }
  .s7 th { height: 67px; padding: 0 10px; text-align: start; font-weight: 400; color: #fff; line-height: 23px; background: var(--orange); border: 1px solid #fff; }
  .s7 th.nv { background: var(--navy); }
  .s7 td { height: 55.5px; padding: 0 10px; border: 1px solid #ECECEC; line-height: 23px; }
  .s7 td.c { text-align: center; color: var(--orange); }
  .s7 td.c svg { width: 30px; height: 30px; display: inline-block; vertical-align: middle; }
  .s7 .nt { position: absolute; top: 518px; width: 552px; }
  .s7 .nt .h { font-size: 25px; line-height: 36px; } .s7 .nt .t { margin-top: 14px; font-size: 18.5px; }
  /* 8 ملفات المنافسين */
  .s8 .st { top: 137px; width: 356px; height: 142px; border-radius: 18px; display: flex; align-items: center; gap: 30px; padding-inline-start: 31px; }
  .s8 .st .ic { width: 84px; height: 84px; color: var(--navy); flex: none; display: grid; place-items: center; }
  .s8 .st .ic svg { width: 100%; height: 100%; }
  .s8 .st b { display: block; font-size: 43px; font-weight: 700; line-height: 1.1; color: var(--navy); }
  .s8 .st .t { margin-top: 6px; width: 165px; }
  .s8 .hd { position: absolute; top: 315px; padding-bottom: 14px; border-bottom: 1px solid var(--rule); }
  .s8 .hd1 { inset-inline-start: 64px; width: 264px; } .s8 .hd2 { inset-inline-start: 366px; width: 454px; }
  .s8 .l1 { position: absolute; top: 422px; inset-inline-start: 64px; }
  .s8 .l1 li { height: 66.5px; } .s8 .l1 .t { width: 190px; }
  .s8 .sw { top: 408px; width: 219px; height: 246px; border-radius: 16px; padding: 16px 17px 0 18px; padding-inline: 18px 17px; }
  .s8 .sw h3 { font-size: 20px; font-weight: 700; color: var(--ink); padding-bottom: 6px; border-bottom: 1px solid var(--rule); }
  .s8 .sw ul { margin-top: 12px; } .s8 .sw li { display: flex; gap: 12px; height: 50.5px; }
  .s8 .sw .t { font-size: 15.8px; line-height: 19px; width: 150px; }
  html[lang="ar"] .s8 .sw .t { line-height: 22px; }
  .s8 .ca { top: 300px; inset-inline-start: 860px; width: 356px; height: 354px; border-radius: 18px; padding: 25px 20px 0 29px; padding-inline: 29px 20px; }
  .s8 .ca ul { margin-top: 26px; } .s8 .ca li { height: 76px; } .s8 .ca .t { width: 260px; }
  /* 9 مقارنة القيمة */
  .s9 .rule { width: 1037px; }
  .s9 .vc { top: 156px; width: 357px; height: 500px; padding: 0 33px 0 36px; padding-inline: 36px 33px; }
  .s9 .vc .hh { height: 102px; display: flex; align-items: flex-end; padding-bottom: 16px; border-bottom: 1px solid var(--rule); }
  .s9 .vc .h { font-size: 26px; line-height: 31px; }
  .s9 .vc .p { margin-top: 18px; width: 285px; }
  .s9 .vc ul { margin-top: 32px; } .s9 .vc li { height: 68px; } .s9 .vc li .t { width: 170px; }
  .s9 .qt { position: absolute; top: 156px; inset-inline-start: 847px; width: 369px; height: 500px; border-radius: 22px; background: var(--navy); color: #fff; padding: 36px 30px 0 37px; padding-inline: 37px 30px; }
  .s9 .qt .q { width: 40px; height: 32px; color: #fff; display: block; }
  html[dir="rtl"] .s9 .qt .q { transform: scaleX(-1); }
  .s9 .qt .t { color: #fff; margin-top: 18px; width: 280px; }
  .s9 .qt .t + .t { margin-top: 21px; }
  .s9 .qt .nm { position: absolute; top: 431px; inset-inline-start: 37px; display: flex; align-items: center; gap: 24px; font-size: 19.5px; }
  .s9 .qt .nm i { width: 87px; height: 1px; background: #fff; display: block; }
  /* 10 القوة والضعف */
  .s10 .ch { position: absolute; top: 137px; height: 58px; display: flex; align-items: flex-end; }
  .s10 .rw { inset-inline-start: 64px; width: 1152px; height: 216px; }
  .s10 .rw1 { top: 211px; } .s10 .rw2 { top: 440px; }
  .s10 .rw .nm { position: absolute; top: 28px; inset-inline-start: 25px; font-size: 20px; color: var(--ink-2); word-spacing: 4px; }
  .s10 .rw .sep { position: absolute; top: 13px; bottom: 13px; border-inline-start: 1px solid #CFCFCF; }
  .s10 .rw ul { position: absolute; top: 29px; }
  .s10 .rw li { display: flex; gap: 12px; height: 57.5px; } .s10 .rw li .t { width: 290px; }
  /* 11 الفرص والفجوات */
  .s11 .pn { position: absolute; top: 156px; inset-inline-start: 64px; width: 787px; height: 480px; border-radius: 22px; background: var(--navy); overflow: hidden; }
  .s11 .pn img { position: absolute; top: 0; inset-inline-start: 0; width: 356px; height: 480px; object-fit: cover; }
  .s11 .pn h2 { position: absolute; top: 44px; inset-inline-start: 397px; font-size: 30px; font-weight: 700; color: #fff; }
  .s11 .pn .t { position: absolute; top: 112px; inset-inline-start: 397px; width: 325px; color: #fff; font-size: 19.5px; line-height: 25.5px; }
  html[lang="ar"] .s11 .pn .t { line-height: 29px; }
  .s11 .pn .t2 { top: 240px; }
  .s11 .mo { position: absolute; top: 173px; inset-inline-start: 898px; }
  .s11 .mo ul { margin-top: 36px; } .s11 .mo li { height: 77px; } .s11 .mo .t { width: 250px; }
  /* 12 الآثار الاستراتيجية */
  .s12 .ttl .n { color: #1E2F5D; }
  .s12 .bar { top: 141px; inset-inline-start: 64px; width: 1138px; height: 141px; }
  .s12 .sq { position: absolute; top: 139px; inset-inline-start: 64px; width: 153px; height: 142px; border-radius: 18px; background: var(--navy); color: #fff; display: grid; place-items: center; }
  .s12 .sq svg { width: 72px; height: 66px; }
  .s12 .bh { position: absolute; top: 162px; inset-inline-start: 247px; width: 220px; text-align: center; font-size: 26px; font-weight: 700; line-height: 32px; color: var(--navy); }
  .s12 .bt { position: absolute; top: 185px; inset-inline-start: 507px; width: 660px; font-size: 19.5px; line-height: 25px; }
  .s12 .ring { position: absolute; top: 438px; inset-inline-start: 340px; width: 600px; height: 600px; border-radius: 50%; border: 3px solid #DADADA; }
  .s12 .ph { top: 481px; inset-inline-start: 386px; width: 508px; height: 239px; clip-path: circle(254px at 254px 255px); }
  .s12 .dot { position: absolute; width: 22px; height: 22px; border-radius: 50%; background: var(--navy); }
  .s12 .it { position: absolute; width: 236px; }
  .s12 .it .t { margin-top: 13px; }
  .s12 .e { text-align: end; }
  .s12 .i1 { top: 337px; inset-inline-end: 808px; } .s12 .i2 { top: 337px; inset-inline-start: 792px; }
  .s12 .i3 { top: 494px; inset-inline-end: 967px; } .s12 .i4 { top: 494px; inset-inline-start: 961px; }
  /* 13 الخطوات التالية */
  .s13 .t13 { position: absolute; top: 55px; inset-inline-start: 390px; width: 500px; text-align: center; font-size: 44px; font-weight: 700; line-height: 52px; color: #fff; }
  html[lang="ar"] .s13 .t13 { font-weight: 800; line-height: 58px; top: 50px; }
  .s13 .ln { position: absolute; top: 403px; inset-inline-start: 199px; width: 881px; height: 1px; background: #3A5080; }
  .s13 .q { position: absolute; top: 344px; width: 118px; height: 118px; border-radius: 50%; background: var(--navy); display: grid; place-items: center; font-size: 36px; font-weight: 700; color: #fff; }
  .s13 .qs { position: absolute; top: 504px; width: 260px; text-align: center; color: #fff; }
  .s13 .qs .h { color: #fff; } .s13 .qs .t { margin-top: 15px; color: #fff; }"""

I = {
    'ok': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    'tick': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 12.5l6 5.5L20.5 6.5"/></svg>',
    'growth': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width=".8" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="1"/><rect x="5" y="14" width="3" height="5"/><rect x="10.5" y="11" width="3" height="8"/><rect x="16" y="7" width="3" height="12"/><path d="M5 11.5L9.5 7.5l3 2L18 4.5M15.5 4.3H18.3V7"/></svg>',
    'toggle': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1" aria-hidden="true"><rect x="2" y="3.5" width="20" height="7.5" rx="3.75"/><circle cx="18" cy="7.25" r="2.4"/><rect x="2" y="13" width="20" height="7.5" rx="3.75"/><circle cx="6" cy="16.75" r="2.4"/></svg>',
    'robot': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width=".9" stroke-linejoin="round" aria-hidden="true"><path d="M3 21h9v-2.5H3z"/><path d="M5 18.5v-3h5v3"/><circle cx="7.5" cy="13.5" r="1.4"/><path d="M7 12.2l4.5-6.5 1.3.9-4.4 6.6"/><circle cx="12.3" cy="5.6" r="1.4"/><path d="M13.4 5.2l5.6 3.2-.7 1.2-5.4-3.2"/><path d="M18.4 9.3l1.2 2.6M18.9 9l2.4.8M19.6 11.9l-1 .6M21.3 9.8l.3 1.1"/></svg>',
    'speed': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width=".9" stroke-linecap="round" aria-hidden="true"><path d="M2.5 18A9.5 9.5 0 0 1 21.5 18"/><path d="M4.4 12.3l1.1.6M7.4 8.9l.6 1M12 7.5v1.2M16.6 8.9l-.6 1M19.6 12.3l-1.1.6M2.9 15.3l1.2.3M21.1 15.3l-1.2.3"/><path d="M11.2 17.3l7.2-7.8.9.8-7.3 7.7z"/><circle cx="11.6" cy="17.4" r="1.1"/></svg>',
    'layers': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width=".7" stroke-linejoin="round" aria-hidden="true"><path d="M12 4.5l10 5-10 5-10-5z"/><path d="M5.5 11.5L2 13.5l10 5 10-5-3.5-2"/></svg>',
    'gold': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width=".8" stroke-linejoin="round" aria-hidden="true"><path d="M9.4 4.5h5.2l.6 3.6H8.8z"/><path d="M6.6 8.6h5.2l.6 3.6H6z"/><path d="M12.2 8.6h5.2l.6 3.6h-6.4z"/><path d="M3.8 12.7H9l.6 3.6H3.2z"/><path d="M9.4 12.7h5.2l.6 3.6H8.8z"/><path d="M15 12.7h5.2l.6 3.6h-6.4z"/></svg>',
    'privacy': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width=".7" stroke-linejoin="round" aria-hidden="true"><path d="M12 3L22.5 21h-21z"/><path d="M9 12.5l6.5-2.2 1.2 3.2-6.4 2.3z"/><circle cx="14" cy="12.4" r=".9"/><path d="M10.3 15.8l-1.2 2.4M9 15l-.7 4.2"/></svg>',
    'money': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 9.5h20v11H2zm2 2v7h16v-7z" fill-rule="evenodd"/><circle cx="12" cy="15" r="2"/><circle cx="6.2" cy="15" r=".9"/><circle cx="17.8" cy="15" r=".9"/><path d="M5 8.6l13.5-3.2.5 2-11.6 2.7H5z"/><path d="M4.3 7.2l12.9-4.1.6 1.5L5.6 8.6H4z" opacity=".9"/></svg>',
    'people': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="5.2" cy="8.8" r="2.6"/><circle cx="18.8" cy="8.8" r="2.6"/><circle cx="12" cy="10.6" r="3"/><path d="M.5 17.5c0-2.6 2-4.3 4.7-4.3 1.2 0 2.3.3 3.1.9-1.3 1-2 2.4-2 4v.4H.5z"/><path d="M23.5 17.5c0-2.6-2-4.3-4.7-4.3-1.2 0-2.3.3-3.1.9 1.3 1 2 2.4 2 4v.4h5.8z"/><path d="M6.7 20.5c0-3 2.3-5 5.3-5s5.3 2 5.3 5z"/></svg>',
    'hand': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.22 19.85c-.18.18-.5.21-.71 0a.5.5 0 0 1 0-.71l3.39-3.39-1.41-1.41-3.39 3.39c-.19.2-.51.19-.71 0a.5.5 0 0 1 0-.71l3.39-3.39-1.41-1.41-3.39 3.39c-.18.18-.5.21-.71 0a.51.51 0 0 1 0-.71l3.39-3.39-1.42-1.41-3.39 3.39c-.18.18-.5.21-.71 0a.51.51 0 0 1 0-.71L9.52 8.4l1.87 1.86c.95.95 2.59.94 3.54 0 .98-.98.98-2.56 0-3.54l-1.86-1.86.28-.28c.78-.78 2.05-.78 2.83 0l4.24 4.24c.78.78.78 2.05 0 2.83zm9.61-6.78a4 4 0 0 0 0-5.66l-4.24-4.24a4 4 0 0 0-5.66 0l-.28.28-.28-.28a4 4 0 0 0-5.66 0L2.17 6.71a4 4 0 0 0-.4 5.19l1.45-1.45a2 2 0 0 1 .37-2.33l3.54-3.54c.78-.78 2.05-.78 2.83 0l3.56 3.56c.18.18.21.5 0 .71-.21.21-.53.18-.71 0L9.52 5.57l-5.8 5.79c-.98.97-.98 2.56 0 3.54.39.39.89.63 1.42.7a2.46 2.46 0 0 0 2.8 2.8 2.48 2.48 0 0 0 2.8 2.8c.07.54.31 1.03.7 1.42.47.47 1.1.73 1.77.73s1.3-.26 1.77-.73z"/></svg>',
    'quote': '<svg viewBox="0 0 40 32" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M2 30V16C2 8 6 3 14 1.5l1.2 2.8C10.5 5.8 8.4 8.8 8.2 13H16v17z"/><path d="M23 30V16c0-8 4-13 12-14.5l1.2 2.8C31.5 5.8 29.4 8.8 29.2 13H37v17z"/></svg>',
    'chess': '<svg viewBox="0 0 36 33" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M3 31h15v-3H3z"/><path d="M4.5 28v-3h12v3"/><path d="M6 25c0-4 3-6.5 3.5-9.5L6 17.5 3.5 14.5 9 6.5 8.5 3.5l3 1.5c5 .5 7.5 5 7 11-.3 3.5-1.5 6.5-1.5 9"/><circle cx="10" cy="9.5" r=".8" fill="currentColor"/><path d="M20 31h14v-3H20z"/><path d="M21.5 28v-3h11v3"/><path d="M23 25l1-11h8l1 11"/><path d="M22 14V6.5h2.8v2.5h2V6.5h2.4v2.5h2V6.5H34V14z"/></svg>',
    'logo': '<svg viewBox="0 0 40 46" aria-hidden="true"><path d="M8 4C17 1 28 1 35 4c3 1.5 4 4 4 8 0 9-.5 18-2 26-.8 4-3 6-7 6.5C22 45.5 13 45.5 6 44c-3.5-.7-5-3-5-6.5C1 29 1 20 2 11.5 2.5 7.5 4.5 5 8 4zM12 13c-1.5 0-2.5 1-2.5 2.5 0 4.5 0 9.5.5 14 .2 1.5 1 2.5 2.5 2.5 5 .2 10.5.2 15.5-.3 1.5-.2 2.3-1 2.5-2.5.5-4.5.5-9.5.3-14-.1-1.5-1-2.3-2.5-2.4-5.3-.2-10.8-.1-16.3.2z" fill="currentColor" fill-rule="evenodd"/></svg>',
}
I_OK = '<span class="ok">' + I['ok'] + '</span>'
I_OKN = '<span class="okn">' + I['ok'] + '</span>'



GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="gh" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#E3895A"/><stop offset="1" stop-color="#B84469"/></linearGradient>'
               '<linearGradient id="gd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E3895A"/><stop offset="1" stop-color="#B84469"/></linearGradient>'
               '<linearGradient id="gs" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2E4577"/><stop offset="1" stop-color="#1A3060"/></linearGradient>'
               '</defs>')


def deco(kind):
    """الزخارف: دوائر متدرجة وخطوط رفيعة وشريحة الضوء المائلة في الشرائح الداكنة (تُعكس في العربية)."""
    if kind == 'light':
        return ('<svg class="deco" viewBox="0 0 1280 720" aria-hidden="true">'
                '<circle cx="1222" cy="-57" r="155" fill="url(#gh)"/><path d="M1060 68L1140 0" stroke="#C8C8C8" stroke-width="1"/>'
                '<circle cx="40" cy="756" r="100" fill="url(#gh)" transform="scale(-1 1) translate(-80 0)"/><path d="M128 618L40 700" stroke="#C8C8C8" stroke-width="1"/>'
                '<path d="M74 659L5 720" stroke="#fff" stroke-opacity=".45" stroke-width="1"/><path d="M1140 0L1096 38" stroke="#fff" stroke-opacity=".45" stroke-width="1"/></svg>')
    base = '<path d="M0 375L640 570V720H0Z" fill="url(#gs)"/>'
    if kind == 'cover':
        body = ('<circle cx="1212" cy="40" r="254" fill="url(#gd)"/><circle cx="432" cy="776" r="195" fill="url(#gh)" transform="scale(-1 1) translate(-864 0)"/>'
                '<path d="M1046 332L1280 135M613 494L355 715" stroke="#8C9CC0" stroke-opacity=".75" stroke-width="1"/>')
    elif kind == 'agenda':
        body = ('<circle cx="525" cy="-110" r="200" fill="url(#gd)"/><circle cx="148" cy="748" r="105" fill="url(#gh)" transform="scale(-1 1) translate(-296 0)"/>'
                '<path d="M392 122L530 0M231 602L98 720" stroke="#8C9CC0" stroke-opacity=".75" stroke-width="1"/>')
    else:
        body = '<circle cx="640" cy="0" r="256" fill="url(#gd)"/><path d="M330 128L476 0" stroke="#F2C4A8" stroke-opacity=".8" stroke-width="1"/>'
    return '<svg class="deco" viewBox="0 0 1280 720" aria-hidden="true">' + base + body + '</svg>'


def ttl(a, b, first_orange=False):
    return '<h1 class="ttl"><span class="n">§%s§</span> <span class="o">§%s§</span></h1><span class="rule"></span>' % (a, b)


def li(items, ok=I_OK):
    return ''.join('<li>%s<p class="t">§%s§</p></li>' % (ok, k) for k in items)


# ---------- الشرائح ----------
S1 = ('\n    ' + deco('cover') + '\n    <h1 class="cv">§C1§<br>§C2§</h1>\n    <p class="sub">§C3§</p>'
      '\n    <div class="logo">' + I['logo'] + '<span>§LOGO§</span></div>\n  ')

S2 = ('\n    ' + deco('light') + '\n    <h1 class="t3">§O1§<br>§O2§ <span class="n">§AMP§</span><br><span class="n">§O3§</span></h1>'
      '\n    <p class="lead t">§P_A§</p>'
      '\n    <div class="box pn"><ul class="lst">' + li(['P_B', 'P_B', 'P_B']) + '</ul></div>'
      '\n    <div class="cn"><p class="t">§P_C§</p><img src="' + A + 'building.jpg" alt="§ALT_B§"></div>'
      '\n    <div class="co"><img src="' + A + 'writing.jpg" alt="§ALT_W§"><p class="t">§P_C§</p></div>\n  ')

AG = [(524, 51, '01', 'A1'), (524, 181, '02', 'A2'), (524, 311, '03', 'A3'), (524, 441, '04', 'A4'), (524, 571, '05', 'A5'),
      (886, 51, '06', 'A6'), (886, 181, '07', 'A7'), (886, 311, '08', 'A8'), (886, 441, '09', 'A9'), (886, 571, '10', 'A10')]
S3 = ('\n    ' + deco('agenda') + '\n    <h1 class="t3">§G1§<br>§G2§</h1>\n    <p class="lead">§P_A§</p>'
      + ''.join('\n    <div class="ag" style="top:%dpx;inset-inline-start:%dpx"><b><bdi dir="ltr">%s</bdi></b><span>§%s§</span></div>' % (y, x, n, k) for x, y, n, k in AG) + '\n  ')

S4 = ('\n    ' + deco('light') + '\n    ' + ttl('T4A', 'T4B')
      + ''.join('\n    <p class="big" style="inset-inline-start:%dpx"><bdi dir="ltr">%s</bdi></p><div class="box sm" style="inset-inline-start:%dpx"><p class="t">§P_B§</p></div>' % (x, v, x)
                for x, v in ((64, '15%'), (462, '3'), (860, '75%')))
      + '\n    <div class="box pi"><h2>§PI§</h2><p class="t">§P_D§</p></div>\n  ')

# مسار خريطة العالم مُستخرَج من صورة الأصل (عتبة لون اليابسة ثم تبسيط الحواف)
MAP_D = 'M417,583 417,588 411,593 411,595 414,595 417,592 417,590 419,589 420,586ZM195,532 190,536 193,541 193,546 188,555 191,561 196,565 196,575 195,576 194,587 192,593 192,600 193,602 196,604 201,604 199,602 199,598 203,588 204,587 207,587 214,579 217,572 223,569 225,560 228,556 228,551 217,546 211,539 209,539 205,534 198,534ZM189,523 190,524 190,527 191,526 200,526 192,525ZM238,475 238,477 240,478 243,478 246,476 244,475ZM422,472 420,471 397,470 395,468 392,468 390,465 388,464 384,464 384,468 383,469 378,469 376,467 364,467 362,464 356,464 352,462 351,464 340,465 332,468 322,467 321,466 321,463 319,464 312,464 307,468 307,472 306,473 290,472 284,469 279,469 275,471 271,475 265,478 265,486 264,487 260,487 259,486 259,483 256,483 254,484 254,486 251,488 251,490 254,490 256,492 256,498 255,499 258,501 264,501 265,502 265,506 263,508 260,508 260,509 262,510 262,514 261,515 257,515 256,513 256,517 255,518 251,518 250,517 247,517 245,520 244,532 252,541 255,540 264,540 267,541 269,548 274,548 281,554 281,559 280,560 276,560 276,565 273,567 274,575 276,578 276,582 280,582 287,579 289,576 289,573 292,571 292,566 294,564 298,564 299,565 299,572 302,572 303,571 303,568 305,565 305,559 301,562 297,562 296,561 295,550 299,545 303,542 304,538 306,537 306,530 311,527 315,520 318,518 326,517 327,518 327,523 330,523 331,522 343,523 345,526 345,531 348,531 349,532 349,539 346,540 346,541 349,544 350,549 357,554 363,554 363,551 364,550 368,550 369,551 369,555 368,556 374,556 374,554 371,553 371,547 372,546 377,546 380,548 380,550 384,552 384,557 383,558 376,558 377,562 380,566 380,570 378,572 378,575 377,576 373,576 372,575 372,568 371,567 371,574 370,575 365,575 363,576 363,582 364,583 371,583 374,579 378,579 381,582 384,582 388,587 390,587 391,588 391,591 393,592 393,587 395,586 396,583 399,580 399,576 396,568 392,565 391,562 391,558 392,557 395,557 395,555 390,549 386,547 381,547 376,545 376,543 374,542 373,532 370,526 368,528 368,533 370,534 370,538 369,539 365,539 365,540 360,544 355,544 354,543 354,539 359,533 359,526 362,522 369,521 370,510 371,509 375,509 378,511 384,509 387,506 387,501 388,500 391,500 390,498 390,491 389,490 389,484 392,482 399,483 401,488 401,492 407,487 407,483 410,481 415,481 418,479 422,479ZM243,456 242,455 237,455 234,451 219,450 214,453 212,453 211,455 205,455 200,458 199,460 196,462 194,462 194,466 193,467 188,467 187,465 179,465 176,463 169,462 168,461 159,461 157,463 151,463 149,464 145,470 141,470 140,471 117,469 110,471 110,474 108,475 109,477 109,482 111,483 111,487 116,487 118,485 121,485 123,482 126,481 134,482 141,490 143,490 147,495 147,503 149,507 152,509 155,513 156,517 157,517 160,521 163,521 165,523 165,525 169,528 175,529 177,531 180,531 181,534 185,534 185,530 181,527 181,523 180,522 177,524 173,524 172,523 172,511 175,510 171,510 170,509 170,504 175,499 175,497 180,493 184,493 190,495 193,499 196,500 197,499 205,498 206,495 211,495 211,493 209,491 209,488 202,482 202,477 204,475 209,475 213,480 217,482 223,475 226,475 228,473 235,472 235,468 238,467 239,465 239,460 243,458Z'
S5_MAP = ('<svg class="map" viewBox="95 440 337 172" aria-hidden="true"><path d="' + MAP_D + '" fill="#E6B491"/>'
          + ''.join('<circle cx="%d" cy="%d" r="%d" fill="#3A4E81" fill-opacity=".72"/>' % c for c in ((370, 568, 11), (271, 558, 10), (184, 545, 11), (326, 532, 16), (254, 509, 11), (184, 508, 15)))
          + '</svg>')
S5 = ('\n    ' + deco('light') + '\n    ' + ttl('T5A', 'T5B')
      + '\n    <div class="box tl"><h2 class="h">§TA§</h2><p class="t">§P_E§</p><p class="t" style="margin-top:23px">§P_F§</p></div>\n    ' + S5_MAP
      + ''.join('\n    <div class="box tr r%d"><h2 class="h">§M%d§</h2><p class="t">§P_G§</p></div><span class="ci" style="top:%dpx">%s</span>' % (n, n, y, I[ic])
                for n, y, ic in ((1, 180, 'growth'), (2, 359, 'toggle'), (3, 538, 'robot'))) + '\n  ')

S6 = ('\n    ' + deco('light') + '\n    ' + ttl('T6A', 'T6B')
      + ''.join('\n    <div class="col %s" style="inset-inline-start:%dpx"><span class="ic">%s</span><div class="g"><h2 class="h">§N%d§</h2><p class="t">§P_H§</p></div></div>' % (c, x, I[ic], n)
                for n, c, x, ic in ((1, 'nv', 68, 'speed'), (2, 'or', 361, 'layers'), (3, 'nv', 654, 'gold'), (4, 'or', 948, 'privacy'))) + '\n  ')

TB = [('OB', 'TX1', (1, 0, 1, 1)), ('CP1', 'TX2', (0, 1, 0, 0)), ('CP2', 'TX2', (0, 1, 1, 1)), ('CP3', 'TX3', (0, 1, 0, 1)), ('CP4', 'TX3', (0, 0, 0, 1))]
S7 = ('\n    ' + deco('light') + '\n    ' + ttl('T7A', 'T7B')
      + '\n    <table><colgroup><col style="width:236px"><col style="width:153px"><col style="width:153px"><col style="width:153px"><col style="width:153px"><col></colgroup>'
      '<thead><tr><th class="nv">§H1§</th><th>§H2§</th><th>§H3§</th><th>§H4§</th><th>§H5§</th><th class="nv">§H6§</th></tr></thead><tbody>'
      + ''.join('<tr><td>§%s§</td>%s<td>§%s§</td></tr>' % (r, ''.join('<td class="c">%s</td>' % (I['tick'] if v else '') for v in vals), tx) for r, tx, vals in TB)
      + '</tbody></table>'
      '\n    <div class="nt" style="inset-inline-start:64px"><h2 class="h">§OB§</h2><p class="t">§P_I§</p></div>'
      '\n    <div class="nt" style="inset-inline-start:669px"><h2 class="h">§CPS§</h2><p class="t">§P_I§</p></div>\n  ')

S8 = ('\n    ' + deco('light') + '\n    ' + ttl('T8A', 'T8B')
      + ''.join('\n    <div class="box st" style="inset-inline-start:%dpx"><span class="ic">%s</span><div><b><bdi dir="ltr">%s</bdi></b><p class="t">§P_J§</p></div></div>' % (x, I[ic], v)
                for x, ic, v in ((64, 'money', '$7.5B'), (462, 'people', '20K+'), (860, 'hand', '500+')))
      + '\n    <h2 class="h hd hd1">§PS1§<br>§PS2§</h2>\n    <h2 class="h hd hd2">§SW1§<br>§SW2§</h2>'
      '\n    <ul class="lst l1">' + li(['P_J', 'P_J', 'P_J']) + '</ul>'
      '\n    <div class="box sw" style="inset-inline-start:366px"><h3>§STR§</h3><ul>' + li(['P_J', 'P_J', 'P_J'], I_OKN) + '</ul></div>'
      '\n    <div class="box sw" style="inset-inline-start:599px"><h3>§WEA§</h3><ul>' + li(['P_J', 'P_J', 'P_J'], I_OKN) + '</ul></div>'
      '\n    <div class="box ca"><h2 class="h">§CA1§<br>§CA2§</h2><ul class="lst">' + li(['P_K', 'P_B', 'P_K']) + '</ul></div>\n  ')

S9 = ('\n    ' + deco('light') + '\n    ' + ttl('T9A', 'T9B')
      + '\n    <div class="box vc" style="inset-inline-start:64px"><div class="hh"><h2 class="h">§OA§</h2></div><p class="t p">§P_K§</p><ul class="lst">' + li(['P_J'] * 4) + '</ul></div>'
      '\n    <div class="box vc" style="inset-inline-start:454px"><div class="hh"><h2 class="h">§CC1§<br>§CC2§</h2></div><p class="t p">§P_K§</p><ul class="lst">' + li(['P_J'] * 4) + '</ul></div>'
      '\n    <div class="qt"><span class="q">' + I['quote'] + '</span><p class="t">§P_B2§</p><p class="t">§P_B2§</p><p class="nm">§NAME§<i></i></p></div>\n  ')

S10 = ('\n    ' + deco('light') + '\n    ' + ttl('T10A', 'T10B')
       + '\n    <h2 class="h ch" style="inset-inline-start:64px">§CPT§</h2><h2 class="h ch" style="inset-inline-start:384px">§KA§</h2><h2 class="h ch" style="inset-inline-start:816px">§SL1§<br>§SL2§</h2>'
       + ''.join('\n    <div class="box rw rw%d"><p class="nm">§CPR%d§</p><span class="sep" style="inset-inline-start:284px"></span><span class="sep" style="inset-inline-start:721px"></span>'
                 '<ul style="inset-inline-start:321px">%s</ul><ul style="inset-inline-start:752px">%s</ul></div>' % (n, n, li(['P_K', 'P_B2', 'P_K'], I_OKN), li(['P_K', 'P_B2', 'P_K'], I_OKN))
                 for n in (1, 2)) + '\n  ')

S11 = ('\n    ' + deco('light') + '\n    ' + ttl('T11A', 'T11B')
       + '\n    <div class="pn"><img src="' + A + 'building.jpg" alt="§ALT_B§"><h2>§PH§</h2><p class="t">§P_L§</p><p class="t t2">§P_B2§</p></div>'
       '\n    <div class="mo"><h2 class="h">§MO1§<br>§MO2§</h2><ul class="lst">' + li(['P_K', 'P_B', 'P_K', 'P_K', 'P_K']) + '</ul></div>\n  ')

S12 = ('\n    ' + deco('light') + '\n    ' + ttl('T12A', 'T12B')
       + '\n    <div class="box bar"></div><span class="sq">' + I['chess'] + '</span><p class="bh">§BH§</p><p class="t bt">§P_M§</p>'
       '\n    <span class="ring"></span><img class="ph" src="' + A + 'meeting.jpg" alt="§ALT_M§">'
       + ''.join('<span class="dot" style="top:%dpx;inset-inline-start:%dpx"></span>' % (y, x) for x, y in ((485, 464), (772, 464), (355, 607), (903, 607)))
       + '\n    <div class="it i1 e"><h2 class="h">§RA§</h2><p class="t">§P_B§</p></div>'
       '\n    <div class="it i2"><h2 class="h">§RM§</h2><p class="t">§P_B§</p></div>'
       '\n    <div class="it i3 e"><h2 class="h">§EA1§<br>§EA2§</h2><p class="t">§P_B§</p></div>'
       '\n    <div class="it i4"><h2 class="h">§PM1§<br>§PM2§</h2><p class="t">§P_B§</p></div>\n  ')

S13 = ('\n    ' + deco('steps') + '\n    <h1 class="t13">§NS1§<br>§NS2§</h1>\n    <span class="ln"></span>'
       + ''.join('\n    <span class="q" style="inset-inline-start:%dpx"><bdi dir="ltr">Q%d</bdi></span><div class="qs" style="inset-inline-start:%dpx"><h2 class="h">§Q%d§</h2><p class="t">§P_B§</p></div>' % (cx - 59, n, cx - 130, n)
                 for n, cx in ((1, 199), (2, 493), (3, 787), (4, 1080))) + '\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]

STR = {
    'ar': {
        'C1': 'تحليل', 'C2': 'المنافسين', 'C3': 'قالب عرض تقديمي', 'LOGO': 'الشعار',
        'O1': 'نظرة عامة على', 'O2': 'التحليل', 'AMP': '', 'O3': 'ونطاقه',
        'P_A': 'هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي.',
        'P_B': 'هذا نص توضيحي. أدخل النص المطلوب هنا.', 'P_B2': 'هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'P_C': 'هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'P_D': 'هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'P_E': 'هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'P_F': 'هذا نص توضيحي. هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'P_G': 'هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'P_H': 'هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'P_I': 'هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'P_J': 'أدخل النص المطلوب هنا.', 'P_K': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'P_L': 'هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'P_M': 'أدخل النص المطلوب هنا. هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي.',
        'ALT_B': 'مبنى معاصر بواجهات منحنية وساحة مرصوفة', 'ALT_W': 'يد تكتب في دفتر على طاولة خشبية بجانب فنجان قهوة',
        'ALT_M': 'فريق في اجتماع حول طاولة طويلة بقاعة مطلة على المدينة',
        'G1': 'جدول أعمال', 'G2': 'العرض',
        'A1': 'الملخص التنفيذي', 'A2': 'المشهد السوقي', 'A3': 'احتياجات العملاء<br>والاتجاهات', 'A4': 'المشهد<br>التنافسي', 'A5': 'ملفات المنافسين',
        'A6': 'مقارنة عرض<br>القيمة', 'A7': 'نقاط القوة<br>والضعف', 'A8': 'الفرص والفجوات', 'A9': 'الآثار<br>الاستراتيجية', 'A10': 'الخطوات التالية',
        'T4A': 'الملخص', 'T4B': 'التنفيذي', 'PI': 'الرؤية الرئيسية',
        'T5A': 'المشهد السوقي', 'T5B': 'والنمو', 'TA': 'تحليل الاتجاهات',
        'M1': 'تسارع التحول الرقمي', 'M2': 'تحوّل الأطر التنظيمية', 'M3': 'أتمتة العمليات بالذكاء الاصطناعي',
        'T6A': 'احتياجات العملاء', 'T6B': 'والاتجاهات', 'N1': 'السرعة', 'N2': 'تجربة المستخدم', 'N3': 'التكلفة', 'N4': 'الخصوصية',
        'T7A': 'المشهد', 'T7B': 'التنافسي', 'H1': 'المنافسة', 'H2': 'رائد<br>السوق', 'H3': 'المنافس<br>المتحدّي', 'H4': 'منافس<br>متخصص', 'H5': 'السوق', 'H6': 'الشرح',
        'OB': 'أعمالنا', 'CP1': 'المنافس <bdi dir="ltr">01</bdi>', 'CP2': 'المنافس <bdi dir="ltr">02</bdi>', 'CP3': 'المنافس <bdi dir="ltr">03</bdi>', 'CP4': 'المنافس <bdi dir="ltr">04</bdi>',
        'TX1': 'أدخل النص المطلوب هنا.', 'TX2': 'هذا نص توضيحي. أدخل النص المطلوب هنا', 'TX3': 'أدخل النص المطلوب هنا', 'CPS': 'المنافسون',
        'T8A': 'ملفات', 'T8B': 'المنافسين', 'PS1': 'المنتجات/الخدمات', 'PS2': 'المقدَّمة', 'SW1': 'نقاط القوة', 'SW2': 'والضعف',
        'STR': 'نقاط القوة', 'WEA': 'نقاط الضعف', 'CA1': 'الميزة', 'CA2': 'التنافسية',
        'T9A': 'مقارنة', 'T9B': 'عرض القيمة', 'OA': 'ميزتنا', 'CC1': 'السائد لدى', 'CC2': 'المنافسين', 'NAME': 'الاسم',
        'T10A': 'نقاط القوة', 'T10B': 'والضعف', 'CPT': 'المنافس', 'KA': 'المزايا الرئيسية', 'SL1': 'القيود', 'SL2': 'الاستراتيجية',
        'CPR1': 'المنافس <bdi dir="ltr">01</bdi>', 'CPR2': 'المنافس <bdi dir="ltr">02</bdi>',
        'T11A': 'فرص السوق', 'T11B': 'والفجوات', 'PH': 'عنوان نائب', 'MO1': 'فرص', 'MO2': 'السوق',
        'T12A': 'الآثار', 'T12B': 'الاستراتيجية', 'BH': 'أدخل النص<br>المطلوب<br>هنا.', 'RA': 'تخصيص الموارد', 'RM': 'إدارة المخاطر',
        'EA1': 'تعزيز', 'EA2': 'المواءمة', 'PM1': 'مراقبة', 'PM2': 'الأداء',
        'NS1': 'الخطوات', 'NS2': 'الاستراتيجية التالية', 'Q1': 'التحسين', 'Q2': 'التنفيذ', 'Q3': 'التوسع', 'Q4': 'المراجعة',
    },
    'en': {
        'C1': 'COMPETITOR', 'C2': 'ANALYSIS', 'C3': 'Presentation Template', 'LOGO': 'Logo',
        'O1': 'Analysis', 'O2': 'Overview', 'AMP': '&amp;', 'O3': 'Scope',
        'P_A': 'This is a sample text. Insert your desired text here. This is a sample text. This is a sample text.',
        'P_B': 'This is a sample text. Insert your desired text here.', 'P_B2': 'This is a sample text. Insert your desired text here.',
        'P_C': 'This is a sample text. Insert your desired text here.',
        'P_D': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text. This is a sample text. Insert your desired text here.',
        'P_E': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
        'P_F': 'This is a sample text. This is a sample text. Insert your desired text here.',
        'P_G': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
        'P_H': 'This is a sample text. Insert your desired text here.',
        'P_I': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
        'P_J': 'Insert your desired text here.', 'P_K': 'Insert your desired text here. This is a sample text.',
        'P_L': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text.',
        'P_M': 'Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text. This is a sample text.',
        'ALT_B': 'Contemporary building with curved facades and a paved plaza', 'ALT_W': 'Hand writing in a notebook on a wooden table next to a coffee cup',
        'ALT_M': 'Team meeting around a long table in a room overlooking the city',
        'G1': 'Presentation', 'G2': 'Agenda',
        'A1': 'Executive Summary', 'A2': 'Market Landscape', 'A3': 'Customer Needs<br>and Trends', 'A4': 'Competitive<br>Landscape', 'A5': 'Competitor Profiles',
        'A6': 'Value Proposition<br>Comparison', 'A7': 'Strengths and<br>Weaknesses', 'A8': 'Opportunities and<br>Gaps', 'A9': 'Strategic<br>Implications', 'A10': 'Next Steps',
        'T4A': 'Executive', 'T4B': 'Summary', 'PI': 'Primary Insight',
        'T5A': 'Market Landscape', 'T5B': '&amp; Growth', 'TA': 'Trend Analysis',
        'M1': 'Accelerated Digital Transformation', 'M2': 'Shifting Regulatory Frameworks', 'M3': 'AI-Driven Process Automation',
        'T6A': 'Customer Needs &amp;', 'T6B': 'Trends', 'N1': 'Speed', 'N2': 'UX', 'N3': 'Cost', 'N4': 'Privacy',
        'T7A': 'Competitive', 'T7B': 'Landscape', 'H1': 'Competition', 'H2': 'Market<br>Leader', 'H3': 'Challenger', 'H4': 'Niche<br>Competitor', 'H5': 'Market', 'H6': 'Explanation',
        'OB': 'Own Business', 'CP1': 'Competitor 01', 'CP2': 'Competitor 02', 'CP3': 'Competitor 03', 'CP4': 'Competitor 04',
        'TX1': 'Insert your desired text here.', 'TX2': 'This is a sample text. Insert your desired text here', 'TX3': 'Insert your desired text here', 'CPS': 'Competitors',
        'T8A': 'Competitor', 'T8B': 'Profiles', 'PS1': 'Products/Services', 'PS2': 'Offered', 'SW1': 'Strengths', 'SW2': '&amp; Weaknesses',
        'STR': 'Strengths', 'WEA': 'Weakness', 'CA1': 'Competitive', 'CA2': 'Advantage',
        'T9A': 'Value Proposition', 'T9B': 'Comparison', 'OA': 'Our Advantage', 'CC1': 'Competitor', 'CC2': 'Commonplace', 'NAME': 'Name',
        'T10A': 'Strengths and', 'T10B': 'Weaknesses', 'CPT': 'Competitor', 'KA': 'Key Advantages', 'SL1': 'Strategic', 'SL2': 'Limitations',
        'CPR1': 'Competitor 01', 'CPR2': 'Competitor 02',
        'T11A': 'Market Opportunities', 'T11B': '&amp; Gaps', 'PH': 'Placeholder', 'MO1': 'Market', 'MO2': 'Opportunities',
        'T12A': 'Strategic', 'T12B': 'Implications', 'BH': 'Insert your<br>desired text<br>here.', 'RA': 'Resource Allocation', 'RM': 'Risk Management',
        'EA1': 'Enhanced', 'EA2': 'Alignment', 'PM1': 'Performance', 'PM2': 'Monitoring',
        'NS1': 'Strategic Next', 'NS2': 'Steps', 'Q1': 'Refine', 'Q2': 'Execute', 'Q3': 'Expand', 'Q4': 'Review',
    },
}
# نصوص مختلفة قليلًا في الأصل: «Insert your desired text here. This is a sample text.» / «This is a sample text. Insert your desired text here.»
STR['en']['P_B2'] = 'This is a sample text. Insert your desired text here.'

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🎯',
    'name': 'تحليل المنافسين', 'nameEn': 'Competitor Analysis',
    'description': '13 شريحة: جدول أعمال، ملخص، السوق، احتياجات العملاء، جدول تنافسي، ملفات المنافسين، القيمة، الفرص، الخطوات',
    'descriptionEn': '13 slides: agenda, summary, market, customer needs, landscape table, profiles, value, gaps, next steps',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'نظرة عامة على التحليل ونطاقه', 'titleEn': 'Analysis Overview & Scope'},
        {'title': 'جدول أعمال العرض', 'titleEn': 'Presentation Agenda'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'المشهد السوقي والنمو', 'titleEn': 'Market Landscape & Growth'},
        {'title': 'احتياجات العملاء والاتجاهات', 'titleEn': 'Customer Needs & Trends'},
        {'title': 'المشهد التنافسي', 'titleEn': 'Competitive Landscape', 'needsData': True},
        {'title': 'ملفات المنافسين', 'titleEn': 'Competitor Profiles', 'needsData': True},
        {'title': 'مقارنة عرض القيمة', 'titleEn': 'Value Proposition Comparison'},
        {'title': 'نقاط القوة والضعف', 'titleEn': 'Strengths and Weaknesses'},
        {'title': 'فرص السوق والفجوات', 'titleEn': 'Market Opportunities & Gaps'},
        {'title': 'الآثار الاستراتيجية', 'titleEn': 'Strategic Implications'},
        {'title': 'الخطوات الاستراتيجية التالية', 'titleEn': 'Strategic Next Steps'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور والزخارف وغيّر النصوص والأرقام فقط؛ علامات الجدول التنافسي خلايا td.c، وخريطة العالم رسم SVG ثابت.',
}
