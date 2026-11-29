# -*- coding: utf-8 -*-
# نموذج «إدارة الخدمة الميدانية»: أربع عشرة شريحة بخلفية شبكية خفيفة وأزرق #3B4BE6 بتدرّج بنفسجي في الزاوية،
# بطاقات رمادية، دوائر متقطعة، خريطتان مقصوصتان من الأصل، ورسمان بيانيان من كتلتي chart-data وchart-data-2.
KEY = 'sl-field-service-management'
TITLE = {'ar': 'إدارة الخدمة الميدانية', 'en': 'Field Service Management'}
COMMENT = 'نموذج «إدارة الخدمة الميدانية»: غلاف برسم توضيحي، نظرة عامة بمؤشرات، التحديات، نموذج التشغيل، الجدولة والإرسال، رحلة الفني، تحسين المسارات، المخزون، الأصول وأوامر العمل، تجربة العملاء، المنظومة التقنية، لوحة المؤشرات، خارطة التحول، والختام. الأزرق #3B4BE6 والتدرّج البنفسجي في الزاوية العليا من جهة النهاية.'
VARS = ('--ink: #0D0D0D; --ink-2: #262626; --gray: #595959; --gray-2: #7F7F7F; --accent: #3B4BE6; --purple: #8E64F6; '
        '--navy: #142038; --navy-2: #1C222E; --lav: #F6F6FE; --card: #F2F2F2; --icbg: #E3E4F4; --bg: #FFFFFF;')
A = '/templates/freeform/sl-field-service-management/assets/'

STYLE = """  /* اتجاهات التدرّج: --g-te يبدأ من الزاوية العليا في جهة النهاية، --g-ts من العليا في جهة البداية، --g-s من جهة البداية، --g-bs من السفلى في جهة البداية */
  :root { --g-te: to bottom left; --g-ts: to bottom right; --g-s: to right; --g-bs: to top right; }
  html[dir="rtl"] { --g-te: to bottom right; --g-ts: to bottom left; --g-s: to left; --g-bs: to top left; }
  /* الخلفية الشبكية: خطوط كل 66px (متماثلة أفقيًا فلا تحتاج عكسًا) */
  .frame { background-color: #fff; background-image: linear-gradient(#F6F6F6 1px, transparent 1px), linear-gradient(90deg, #F6F6F6 1px, transparent 1px); background-size: 66px 66px; background-position: 46px 30px; }
  .frame > * { position: absolute; margin: 0; }
  .frame p, .frame h1, .frame h2, .frame h3, .frame ul { margin: 0; }
  .frame .grad { background: linear-gradient(var(--g-te), #9467F8 0%, #6457EE 16%, #3B4BE6 42%, #3B4BE6 100%); }
  .dots-tr { top: 0; inset-inline-end: 0; width: 310px; height: 250px; background: radial-gradient(circle, #E4E4E4 3.3px, transparent 3.9px) 0 0 / 14.6px 14.6px; -webkit-mask-image: linear-gradient(var(--g-te), #000 30%, transparent 72%); mask-image: linear-gradient(var(--g-te), #000 30%, transparent 72%); }
  .dots-bl { bottom: 0; inset-inline-start: 0; width: 290px; height: 300px; background: radial-gradient(circle, #E9E9E9 3.3px, transparent 3.9px) 0 0 / 14.6px 14.6px; -webkit-mask-image: linear-gradient(var(--g-bs), #000 25%, transparent 66%); mask-image: linear-gradient(var(--g-bs), #000 25%, transparent 66%); }
  .dots-bl.on-blue { background-image: radial-gradient(circle, rgb(255 255 255 / .09) 3.3px, transparent 3.9px); }
  /* الرأس المشترك */
  .sub { top: 40px; inset-inline-start: 68px; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--accent); white-space: nowrap; }
  .subline { top: 71px; inset-inline-start: 0; width: 325px; height: 2px; background: var(--accent); }
  .ttl { top: 103px; inset-inline-start: 68px; font-size: 46px; line-height: 57px; font-weight: 700; color: var(--ink); letter-spacing: -0.3px; white-space: nowrap; }
  html[lang="ar"] .ttl { font-weight: 800; letter-spacing: 0; }
  .p { font-size: 19.5px; line-height: 23px; color: var(--gray); }
  .p.w { color: rgb(255 255 255 / .92); }
  .ic { display: grid; place-items: center; border-radius: 50%; color: var(--accent); }
  .ic svg { width: 46%; height: 46%; fill: none; stroke: currentColor; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
  .ic.lt { background: var(--icbg); }
  .ic.wt { background: rgb(255 255 255 / .15); color: #fff; }
  .ic.solid { background: var(--accent); color: #fff; }
  .chev { display: block; }
  html[dir="rtl"] .chev { transform: scaleX(-1); }
  bdi { unicode-bidi: isolate; }
  /* الغلاف والختام */
  .logo { top: 58px; inset-inline-start: 70px; width: 56px; height: 58px; }
  .logo-t { top: 69px; inset-inline-start: 142px; font-size: 16px; line-height: 23px; letter-spacing: 2.2px; color: #1F1F2F; }
  html[lang="ar"] .logo-t { letter-spacing: 0; font-size: 17px; }
  .s1 .h1a { top: 270px; inset-inline-start: 66px; font-size: 89px; line-height: 104px; font-weight: 700; color: #4B4FE9; letter-spacing: -0.5px; white-space: nowrap; }
  .s1 .h1b { top: 368px; inset-inline-start: 64px; font-size: 96px; line-height: 104px; font-weight: 300; color: #4B4FE9; white-space: nowrap; }
  html[lang="ar"] .s1 .h1a { font-size: 84px; font-weight: 800; top: 262px; }
  html[lang="ar"] .s1 .h1b { font-size: 84px; font-weight: 400; top: 372px; }
  .s1 .band { top: 522px; inset-inline-start: 0; width: 702px; height: 83px; background: var(--navy); border-start-end-radius: 14px; border-end-end-radius: 14px; }
  .s1 .band-t { top: 541px; inset-inline-start: 68px; font-size: 32px; line-height: 44px; font-weight: 700; letter-spacing: 3.3px; color: #fff; white-space: nowrap; }
  html[lang="ar"] .s1 .band-t { letter-spacing: 0; font-size: 34px; }
  .s1 .meta { top: 666px; font-size: 20px; line-height: 28px; font-weight: 700; color: var(--gray-2); white-space: nowrap; }
  .s1 .art { top: 168px; inset-inline-start: 722px; width: 558px; height: 552px; object-fit: cover; }
  .s14 .art { top: 50px; inset-inline-start: 680px; width: 600px; height: 670px; object-fit: cover; }
  .s14 .thx { top: 213px; inset-inline-start: 68px; font-size: 20px; line-height: 28px; font-weight: 700; color: var(--navy); white-space: nowrap; }
  .s14 .big { top: 272px; inset-inline-start: 66px; font-size: 59px; line-height: 69px; font-weight: 400; color: #4B4FE9; }
  html[lang="ar"] .s14 .big { font-weight: 500; font-size: 56px; line-height: 72px; top: 266px; }
  .s14 .band { top: 538px; inset-inline-start: 0; width: 1244px; height: 83px; background: var(--navy); border-start-end-radius: 14px; border-end-end-radius: 14px; }
  .s14 .ct { top: 563px; height: 34px; display: flex; align-items: center; gap: 14px; font-size: 20px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s14 .ct svg { width: 32px; height: 32px; fill: none; stroke: #fff; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
  /* 2) نظرة عامة */
  .s2 .ttl, .s5 .ttl, .s8 .ttl, .s9 .ttl, .s11 .ttl { white-space: normal; }
  .kc { border-radius: 14px; background: var(--card); width: 292px; height: 316px; }
  .kc .ic { position: absolute; top: 40px; inset-inline-start: 41px; width: 76px; height: 76px; }
  .kc .num { position: absolute; top: 166px; inset-inline-start: 41px; font-size: 62px; line-height: 80px; font-weight: 400; color: var(--accent); white-space: nowrap; }
  .kc .lb { position: absolute; top: 254px; inset-inline-start: 42px; font-size: 20px; line-height: 28px; color: var(--ink-2); white-space: nowrap; }
  .kc.grad .num, .kc.grad .lb { color: #fff; }
  /* 3) التحديات */
  .tab { width: 252px; height: 60px; border-radius: 14px 14px 0 0; padding-inline-start: 25px; font-size: 26px; line-height: 58px; font-weight: 700; }
  .tab.g { background: var(--card); color: #404040; }
  .tab.b { color: #fff; }
  .box { width: 559px; height: 340px; border-radius: 14px; background: #fff; }
  .box.solid { border: 2px solid var(--gray-2); }
  .box.dash { border: 2px dashed #B9BDF3; background: #F4F4FE; }
  .box ul { list-style: none; margin: 0; padding: 0 23px 0 23px; }
  .box li { height: 63px; display: flex; align-items: center; padding-inline-start: 2px; font-size: 20px; color: var(--gray); border-bottom: 1px solid #E3E3E3; }
  .box li:first-child { height: 74px; padding-top: 9px; } .box li:last-child { border-bottom: 0; }
  .box.dash li { color: var(--ink-2); border-bottom-color: #DADBEC; }
  .s3 .note { top: 643px; font-size: 21px; line-height: 29px; font-weight: 700; color: #404040; }
  /* 4) نموذج التشغيل */
  .stc { width: 190px; height: 190px; border-radius: 50%; border: 2px dashed #4752DE; background: var(--lav); display: grid; place-items: center; text-align: center; font-size: 21px; line-height: 25px; font-weight: 700; color: var(--ink-2); padding: 0 18px; }
  .badge { width: 50px; height: 50px; border-radius: 50%; background: var(--accent); color: #fff; display: grid; place-items: center; font-size: 20px; font-weight: 700; }
  .s4 .band { top: 445px; inset-inline-start: 57px; width: 1165px; height: 217px; border-radius: 10px; }
  .stat { font-size: 60px; line-height: 70px; font-weight: 400; color: #fff; white-space: nowrap; }
  .stat-l { font-size: 21px; line-height: 28px; color: rgb(255 255 255 / .85); white-space: nowrap; }
  /* 5) الجدولة والإرسال */
  .s5 .band { top: 408px; inset-inline-start: 0; width: 1280px; height: 312px; border-start-end-radius: 22px; }
  .s5 .bl { top: 450px; inset-inline-start: 68px; width: 500px; list-style: none; padding: 0; }
  .s5 .bl li { position: relative; padding-inline-start: 29px; font-size: 19.5px; line-height: 22.5px; color: #fff; margin-bottom: 8px; }
  .s5 .bl li::before { content: ''; position: absolute; top: 7px; inset-inline-start: 1px; width: 7px; height: 10px; border: 1.6px solid #fff; border-radius: 50%; }
  .s5 .panel { top: 42px; inset-inline-start: 595px; width: 651px; height: 635px; border-radius: 30px; border: 2px dashed #C5C8F5; background: var(--lav); }
  .s5 .ph { top: 74px; inset-inline-start: 636px; font-size: 26px; line-height: 36px; font-weight: 700; color: var(--accent); white-space: nowrap; }
  .map { border: 4px solid var(--accent); object-fit: cover; box-sizing: content-box; }
  .s5 .map { top: 126px; inset-inline-start: 627px; width: 316px; height: 497px; border-radius: 18px; }
  .s5 .jobs { top: 129px; inset-inline-start: 965px; width: 257px; height: 499px; border-radius: 18px; background: #fff; }
  .s5 .job { position: absolute; inset-inline-start: 32px; width: 200px; }
  .s5 .job h3 { margin: 0 0 4px; font-size: 21px; line-height: 28px; font-weight: 700; }
  .s5 .job p { margin: 0; font-size: 19.5px; line-height: 23px; color: var(--gray); }
  .s5 .sep { position: absolute; inset-inline-start: 20px; width: 217px; height: 1px; background: #E3E3E3; }
  /* 6) رحلة الفني */
  .rail { width: 4px; background: var(--accent); border-radius: 2px; }
  .jc { width: 544px; height: 130px; border-radius: 14px; background: var(--card); padding: 21px 0 0 53px; padding-inline: 53px 20px; }
  .jc h3 { margin: 0 0 6px; font-size: 20.5px; line-height: 28px; font-weight: 700; color: var(--accent); }
  .jc p { margin: 0; font-size: 18.5px; line-height: 23px; color: var(--gray); }
  .jc.first { background: linear-gradient(var(--g-ts), #E9E1FD 0%, #F3EFFE 30%, rgb(255 255 255 / 0) 70%); }
  .jc.first h3 { color: #1F1F2F; }
  .jc.last { background: linear-gradient(var(--g-ts), #8E64F6 0%, #5A52EB 20%, #3B4BE6 45%); }
  .jc.last h3 { color: #fff; } .jc.last p { color: rgb(255 255 255 / .85); }
  /* 7) المسارات والقوى العاملة */
  .s7 .band { top: 338px; inset-inline-start: 0; width: 1280px; height: 382px; border-start-end-radius: 20px; }
  .s7 .map { top: 212px; inset-inline-start: 54px; width: 397px; height: 460px; border-radius: 16px; }
  .ft .ic { position: absolute; top: 0; inset-inline-start: 0; width: 68px; height: 68px; }
  .ft h3 { position: absolute; top: -6px; inset-inline-start: 95px; margin: 0; font-size: 21px; line-height: 28px; font-weight: 700; color: #fff; white-space: nowrap; }
  .ft p { position: absolute; top: 25px; inset-inline-start: 95px; width: 265px; margin: 0; font-size: 19.5px; line-height: 22.5px; color: rgb(255 255 255 / .85); }
  /* 8) المخزون */
  .nl .n { position: absolute; top: 0; inset-inline-start: 0; width: 56px; height: 56px; border-radius: 50%; background: #EBEBFA; color: var(--accent); display: grid; place-items: center; font-size: 20px; font-weight: 700; }
  .nl h3 { position: absolute; top: -3px; inset-inline-start: 78px; margin: 0; white-space: nowrap; font-size: 21px; line-height: 28px; font-weight: 700; color: var(--ink-2); }
  .nl p { position: absolute; top: 29px; inset-inline-start: 78px; width: 420px; margin: 0; font-size: 19.5px; line-height: 23px; color: var(--gray); }
  .s8 .panel { top: 34px; inset-inline-start: 654px; width: 591px; height: 652px; border-radius: 14px; overflow: hidden; }
  .s8 .panel .dots-tr { background-image: radial-gradient(circle, rgb(255 255 255 / .1) 3.3px, transparent 3.9px); width: 330px; height: 340px; }
  .s8 .pt { top: 112px; inset-inline-start: 731px; font-size: 30px; line-height: 40px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s8 .pp { top: 169px; inset-inline-start: 731px; width: 470px; }
  .s8 .wcard { top: 302px; inset-inline-start: 626px; width: 573px; height: 172px; border-radius: 12px; background: linear-gradient(var(--g-s), #EBE2FE 0%, #F4F0FE 40%, #FFFFFF 85%); box-shadow: 0 4px 18px rgb(59 75 230 / .12); }
  .s8 .big { font-size: 68px; line-height: 80px; font-weight: 400; white-space: nowrap; }
  /* 9) الأصول وأوامر العمل */
  .s9 .pct { top: 467px; inset-inline-start: 66px; font-size: 62px; line-height: 76px; font-weight: 400; color: var(--accent); white-space: nowrap; }
  .vc { border-radius: 50%; background: linear-gradient(var(--g-ts), #EEE7FE 0%, #F6F2FF 40%, #FFFFFF 80%); border: 1px solid #E2DCF8; box-shadow: 0 6px 24px rgb(120 100 230 / .08); text-align: center; }
  .vc .ic { position: absolute; top: 64px; inset-inline-start: 50%; margin-inline-start: -32px; width: 64px; height: 64px; }
  .vc .ic svg { width: 100%; height: 100%; stroke-width: 1.5; }
  .vc h3 { position: absolute; top: 155px; inset-inline-start: 95px; width: calc(100% - 190px); margin: 0; font-size: 23px; line-height: 29px; font-weight: 700; color: var(--accent); }
  .vc p { position: absolute; top: 217px; inset-inline-start: 85px; width: calc(100% - 170px); margin: 0; font-size: 19px; line-height: 23px; color: var(--gray); }
  /* 10) تجربة العملاء */
  .cc { top: 201px; width: 273px; height: 296px; border-radius: 14px; background: var(--card); }
  .cc .ic { position: absolute; top: 31px; inset-inline-start: 33px; width: 76px; height: 76px; }
  .cc h3 { position: absolute; top: 138px; inset-inline-start: 41px; margin: 0; font-size: 20.5px; line-height: 28px; font-weight: 700; color: var(--ink-2); white-space: nowrap; }
  .cc p { position: absolute; top: 177px; inset-inline-start: 41px; width: 200px; margin: 0; font-size: 19px; line-height: 22.5px; color: var(--gray); }
  .s10 .band { top: 518px; inset-inline-start: 61px; width: 1154px; height: 152px; border-radius: 14px; }
  /* 11) المنظومة التقنية */
  .s11 .pct { top: 359px; inset-inline-start: 66px; font-size: 62px; line-height: 76px; font-weight: 400; color: var(--navy-2); white-space: nowrap; }
  .s11 .lead { top: 450px; inset-inline-start: 68px; width: 420px; font-size: 24px; line-height: 31.5px; font-weight: 700; color: var(--accent); }
  .s11 .p { top: 534px; inset-inline-start: 68px; width: 420px; }
  .sat { width: 138px; height: 138px; border-radius: 50%; border: 2px dashed #4752DE; background: var(--lav); display: grid; place-items: center; text-align: center; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--ink-2); padding: 0 10px; }
  .hub-o { top: 248px; inset-inline-start: 789px; width: 220px; height: 220px; border-radius: 50%; background: #EEEEFD; }
  .hub-m { top: 263px; inset-inline-start: 804px; width: 190px; height: 190px; border-radius: 50%; background: #DCDDF8; }
  .hub { top: 278px; inset-inline-start: 819px; width: 160px; height: 160px; border-radius: 50%; display: grid; place-content: center; text-align: center; color: #fff; }
  .hub b { font-size: 30px; line-height: 36px; } .hub span { font-size: 20px; line-height: 26px; opacity: .85; }
  html[lang="ar"] .hub b { font-size: 21px; line-height: 26px; padding: 0 14px; }
  .s11 .ic.solid { width: 74px; height: 74px; }
  .s11 .ic.solid svg { width: 44%; height: 44%; }
  .s11 .rays { top: 213px; inset-inline-start: 754px; width: 290px; height: 290px; }
  /* 12) لوحة المؤشرات */
  .kp { top: 205px; width: 273px; height: 128px; border-radius: 12px; background: var(--card); }
  .kp .v { position: absolute; top: 24px; inset-inline-start: 33px; font-size: 50px; line-height: 62px; color: var(--navy-2); white-space: nowrap; }
  .kp .l { position: absolute; top: 86px; inset-inline-start: 34px; font-size: 20px; line-height: 28px; color: var(--gray-2); white-space: nowrap; }
  .kp .d { position: absolute; top: 15px; inset-inline-end: 16px; padding: 0 7px; height: 33px; border: 1px dashed #7F86EE; background: #ECEDFB; border-radius: 4px; font-size: 15.5px; line-height: 31px; color: var(--accent); }
  .s12 .band { top: 349px; inset-inline-start: 61px; width: 1159px; height: 348px; border-radius: 14px; }
  .s12 .ct { top: 373px; font-size: 20px; line-height: 28px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s12 svg.chart { top: 420px; width: 520px; height: 270px; }
  /* 13) خارطة التحول */
  .rb { top: 204px; width: 231px; height: 142px; border-radius: 14px; background: var(--card); }
  .rb .sg { position: absolute; top: 15px; inset-inline-end: 28px; font-size: 20.5px; line-height: 28px; font-weight: 700; color: var(--accent); white-space: nowrap; }
  .rb .ic { position: absolute; top: 55px; inset-inline-start: 24px; width: 64px; height: 64px; }
  .rb .ic svg { width: 100%; height: 100%; stroke-width: 1.7; }
  .rd { top: 360px; width: 231px; height: 230px; border-radius: 12px; border: 2px dashed #4F5AE6; background: var(--lav); }
  .rd h3 { position: absolute; top: 34px; inset-inline-start: 24px; width: 190px; margin: 0; font-size: 22px; line-height: 29px; font-weight: 700; color: var(--ink-2); }
  .rd p { position: absolute; top: 117px; inset-inline-start: 24px; width: 200px; margin: 0; font-size: 19px; line-height: 22.5px; color: var(--gray); }
  .s13 .note { top: 634px; inset-inline-start: 170px; width: 1035px; font-size: 19.5px; line-height: 25px; color: var(--ink-2); text-align: justify; }
  .s13 .note b { color: var(--accent); }"""

# ----- الأيقونات (خطية بلون currentColor) -----
I = {
    'shirt': '<path d="M8.5 3.5h7l4.5 2.8v3.4l-3 .8v9.5H7V10.5l-3-.8V6.3z"/><path d="M9.5 3.5 12 6.5l2.5-3"/><path d="M12 6.5l-1.3 2 1.3 6.5 1.3-6.5z"/><path d="M14.8 12h1.8"/>',
    'h24': '<circle cx="12" cy="12" r="9"/><path d="M7.4 10.2a1.9 1.9 0 0 1 3.7.4c0 1.3-3.7 3-3.7 4.8h3.8"/><path d="M15.8 15.4V8.6l-3.3 4.9h4.4"/>',
    'globe': '<circle cx="11" cy="11" r="8"/><path d="M3 11h16M11 3c2.5 2.3 3.5 5 3.5 8s-1 5.7-3.5 8M11 3C8.5 5.3 7.5 8 7.5 11s1 5.7 3.5 8"/><path d="M16 21v-4l3-2.5 3 2.5v4z" fill="currentColor"/>',
    'user': '<circle cx="12" cy="12" r="9.2"/><circle cx="12" cy="10" r="3.2"/><path d="M6.3 18.6c1.3-2.2 3.3-3.4 5.7-3.4s4.4 1.2 5.7 3.4"/>',
    'cog': '<circle cx="12" cy="12" r="8.6" stroke-dasharray="2 1.6"/><circle cx="12" cy="12" r="5.4"/><circle cx="12" cy="12" r="2.2"/>',
    'headset': '<path d="M5 14v-2a7 7 0 0 1 14 0v2"/><rect x="3.5" y="12.5" width="4" height="6" rx="1.5"/><rect x="16.5" y="12.5" width="4" height="6" rx="1.5"/><path d="M18.5 18.5c0 1.6-2.2 2.5-5 2.5"/><circle cx="12" cy="9" r="2.2"/>',
    'clock': '<path d="M20 12a8 8 0 1 1-2.4-5.7"/><path d="M18.6 3.5v3.6H15"/><path d="M12 8v4.4l2.8 1.8"/>',
    'org': '<circle cx="12" cy="5" r="2"/><circle cx="5.5" cy="18" r="2"/><circle cx="12" cy="18" r="2"/><circle cx="18.5" cy="18" r="2"/><path d="M12 7v4M5.5 16v-2.5h13V16M12 11v5"/><path d="M9.5 9.5 12 11l2.5-1.5"/>',
    'shield': '<path d="M12 3l7 2.8v5.4c0 4.6-3.2 7.7-7 9.8-3.8-2.1-7-5.2-7-9.8V5.8z"/><path d="M12 8.2l1.2 2.4 2.6.4-1.9 1.8.5 2.6-2.4-1.3-2.4 1.3.5-2.6-1.9-1.8 2.6-.4z"/>',
    'cash': '<rect x="3" y="6.5" width="18" height="11" rx="1.8"/><circle cx="12" cy="12" r="2.6"/><path d="M6.5 9.5v5M17.5 9.5v5"/>',
    'gauge': '<circle cx="12" cy="9" r="5.5"/><path d="M12 9l2.2-2.2"/><path d="M9.5 14.2V17h5v-2.8"/><path d="M8 20h8"/>',
    'tools': '<rect x="3" y="7" width="18" height="12" rx="2"/><path d="M9 7V5h6v2"/><path d="M8 11.5l2 2-2 2M16 11.5l-2 2 2 2M10 13.5h4"/>',
    'building': '<path d="M4 21V9h5V4h6v5h5v12z"/><path d="M11 6.5h2M11 9.5h2M7 12h2M15 12h2M7 15h2M15 15h2"/><path d="M10.5 21v-5h3v5"/>',
    'camera': '<rect x="3" y="10" width="12" height="9" rx="2"/><path d="M15 13l5.5-3v9l-5.5-3"/><circle cx="6.5" cy="6.5" r="2.5"/><circle cx="11.5" cy="6.5" r="2.5"/><path d="M6 15.5h3"/>',
    'funnel': '<path d="M4.5 10h15L14 16v5h-4v-5z"/><circle cx="8" cy="5" r="1.5" fill="currentColor"/><circle cx="12" cy="5" r="1.5" fill="currentColor"/><circle cx="16" cy="5" r="1.5" fill="currentColor"/><circle cx="10" cy="2" r="1" fill="currentColor"/><circle cx="14" cy="2" r="1" fill="currentColor"/>',
    'chat': '<path d="M15.5 6H5.5A2.5 2.5 0 0 0 3 8.5v5A2.5 2.5 0 0 0 5.5 16H7v3.5l4-3.5h5.5a2.5 2.5 0 0 0 2.5-2.5V10"/><circle cx="19" cy="5.5" r="2"/>',
    'bell': '<path d="M14.5 4.6A6 6 0 0 0 6 10v5l-2 2.5h16L18 15v-3.5"/><path d="M10 20.5a2.2 2.2 0 0 0 4 0"/><circle cx="18" cy="6" r="2.2"/>',
    'pins': '<path d="M8 3.5a2.8 2.8 0 0 1 2.8 2.8c0 2-2.8 5.7-2.8 5.7S5.2 8.3 5.2 6.3A2.8 2.8 0 0 1 8 3.5z"/><path d="M16 3.5a2.8 2.8 0 0 1 2.8 2.8c0 2-2.8 5.7-2.8 5.7s-2.8-3.7-2.8-5.7A2.8 2.8 0 0 1 16 3.5z"/><path d="M8 12v8.5M16 12v8.5M6.5 17.5l1.5 3 1.5-3M14.5 17.5l1.5 3 1.5-3"/>',
    'report': '<path d="M5 6l3-1.5 3 1.5 3-1.5 4 1.5v14l-4-1.5-3 1.5-3-1.5-3 1.5z"/><rect x="10" y="2.5" width="4" height="3" rx=".8"/><path d="M10.5 11.5a2 2 0 1 1 2.5 1.9c-1.6.5-2.6 2.2-1.3 3.3"/>',
    'star': '<path d="M12 2.8l2.1 2.4 3.1-.6.6 3.1 2.6 1.9-1.4 2.9 1.4 2.9-2.6 1.9-.6 3.1-3.1-.6L12 21.2l-2.1-2.4-3.1.6-.6-3.1-2.6-1.9 1.4-2.9-1.4-2.9 2.6-1.9.6-3.1 3.1.6z"/><path d="M9 11h2.2l1-2.3c.6 0 1.1.5 1 1.1L13 11h2.3c.6 0 1 .5.9 1.1l-.6 2.8c-.1.5-.5.8-1 .8H9z"/>',
    'smile': '<circle cx="12" cy="12" r="9"/><path d="M8.2 14.2a4.5 4.5 0 0 0 7.6 0"/><path d="M8.8 10.6l-1.5-1.4a.9.9 0 0 1 1.5-1 .9.9 0 0 1 1.5 1zM15.2 10.6l-1.5-1.4a.9.9 0 0 1 1.5-1 .9.9 0 0 1 1.5 1z"/>',
    'person': '<circle cx="12" cy="4.5" r="2"/><path d="M5 8.5l7 2.2 7-2.2"/><path d="M12 10.7v4.3l-3.5 5.5M12 15l3.5 5.5"/><path d="M6.5 15.5c1.5 1.5 3.5 2 5.5 2s4-.5 5.5-2"/>',
    'pent': '<path d="M12 3l9 6.5-3.4 10.5H6.4L3 9.5z"/><path d="M12 7.5l4.6 3.3-1.8 5.4H9.2l-1.8-5.4z"/><path d="M12 3v4.5M21 9.5l-4.4 1.3M17.6 20l-2.8-3.8M6.4 20l2.8-3.8M3 9.5l4.4 1.3"/>',
    'receipt': '<path d="M6 3h12v18l-2-1.4-2 1.4-2-1.4-2 1.4-2-1.4L6 21z"/><path d="M9 8h6M9 11.5h6M9 15h4"/>',
    'iot': '<rect x="9.5" y="9.5" width="5" height="5" rx="1"/><circle cx="5" cy="5" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><path d="M6.5 6.5l3 3M17.5 6.5l-3 3M6.5 17.5l3-3M17.5 17.5l-3-3"/>',
    'map': '<path d="M3 6.5l6-2.5 6 2.5 6-2.5v13.5l-6 2.5-6-2.5-6 2.5z"/><path d="M9 4v13.5M15 6.5V20"/>',
    'mobile': '<rect x="7" y="3" width="10" height="18" rx="2.2"/><path d="M10.8 17.5h2.4"/>',
    'roller': '<rect x="6" y="3" width="12" height="6" rx="2"/><path d="M18 6h1.5v5.5H12v3"/><rect x="10.5" y="14.5" width="3" height="7" rx="1.2"/><path d="M8.5 6h7"/>',
    'hand': '<path d="M3 16h3.5l5 2.2h5.8a1.7 1.7 0 0 0 0-3.4H13"/><path d="M6.5 16c1.8-1.2 3-3.6 6-4.6 1.4-.5 3.5-.3 4.8.6"/><circle cx="15.5" cy="8" r="4.5"/>',
    'share': '<circle cx="5" cy="12" r="2.2"/><circle cx="19" cy="5" r="2.2"/><circle cx="19" cy="12" r="2.2"/><circle cx="19" cy="19" r="2.2"/><path d="M7.2 12h9.6M7 11c3-1 3-6 9.8-6M7 13c3 1 3 6 9.8 6"/>',
    'mail': '<path d="M4 10.5V19a1.5 1.5 0 0 0 1.5 1.5h13A1.5 1.5 0 0 0 20 19v-8.5"/><path d="M4 11l8 5.5 8-5.5"/><circle cx="12" cy="7" r="3"/><path d="M13.3 7a1.3 1.3 0 1 1-1.3-1.3M13.3 7v.6c0 .9 1.7 1 1.7-.6a3 3 0 0 0-3-3"/>',
    'phone': '<rect x="8" y="7" width="8" height="14" rx="2"/><path d="M10 7V3"/><path d="M10.8 11h2.4M10.8 14h2.4"/><circle cx="12" cy="17.5" r=".9"/>',
}


def ic(name, cls, style=''):
    return '<div class="ic %s"%s><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></div>' % (cls, (' style="%s"' % style) if style else '', I[name])


def pos(top, start, w=None, h=None, extra=''):
    s = 'top:%spx; inset-inline-start:%spx;' % (top, start)
    if w is not None: s += ' width:%spx;' % w
    if h is not None: s += ' height:%spx;' % h
    return s + extra


def chevrons(w, h, n, colors, cls='chev', style=''):
    """سلسلة أسهم شيفرون متداخلة تشير إلى جهة النهاية (تُعكس للعربية بالصنف chev)."""
    cw = w / (n * 0.5 + 0.5)  # عرض الشيفرون الواحد مع تداخل النصف
    step = cw / 2
    th = cw * 0.52
    polys = ''
    for i in range(n):
        o = i * step
        polys += '<polygon fill="%s" points="%.1f,0 %.1f,0 %.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (
            colors[i], o, o + th, o + cw, h / 2, o + th, h, o, h, o + cw - th, h / 2)
    return '<svg class="%s" style="%s" width="%d" height="%d" viewBox="0 0 %d %d" aria-hidden="true">%s</svg>' % (cls, style, w, h, w, h, polys)


CH3 = ['#CDD0F8', '#A2A8F2', '#6E78EC']
GLOBAL_DEFS = ('<defs><linearGradient id="lg1" x1="0" y1="0" x2="1" y2="1">'
               '<stop offset="0" stop-color="#6A57F0"/><stop offset="1" stop-color="#8C63F5"/></linearGradient></defs>')
LOGO = ('<svg class="logo" viewBox="0 0 56 58" aria-hidden="true">'
        '<path fill="url(#lg1)" fill-rule="evenodd" d="M14 3 C4 5 1 12 1 22 L1 40 C1 52 8 57 20 56 L40 54 C51 53 55 47 55 37 L55 17 C55 7 49 1 38 2 Z '
        'M17 15 L37 13 C42 13 44 16 44 21 L44 36 C44 41 41 43 36 44 L20 45 C15 45 12 42 12 37 L12 21 C12 17 13 15 17 15 Z"/></svg>'
        '<p class="logo-t">§LOGO1§<br>§LOGO2§</p>')

# ----- الشرائح -----
S1 = ('<img class="art" src="' + A + 'team.jpg" alt="§ALT1§">' + LOGO +
      '<h1 class="h1a">§C_T1§</h1><h1 class="h1b">§C_T2§</h1>'
      '<div class="band"></div><p class="band-t">§C_BAND§</p>'
      '<p class="meta" style="inset-inline-start:74px">§C_PRES§</p><p class="meta" style="inset-inline-start:530px">§C_DATE§</p>')

HEAD = '<p class="sub">§SUB§</p><div class="subline"></div>'

S2 = ('<div class="dots-bl"></div>' + HEAD + '<h2 class="ttl" style="width:500px">§T2§</h2>'
      '<p class="p" style="' + pos(462, 68, 440) + ' font-size:20px; line-height:25.5px">§S2_P1§</p>'
      '<p class="p" style="' + pos(575, 68, 440) + ' font-size:20px; line-height:25.5px">§S2_P2§</p>'
      + ''.join('<div class="kc%s" style="%s">%s<p class="num"><bdi dir="ltr">%s</bdi></p><p class="lb">§S2_L%d§</p></div>' % (
          ' grad' if i == 1 else '', pos(t, s), ic(icn, 'wt' if i == 1 else 'lt'), num, i + 1)
          for i, (t, s, icn, num) in enumerate([(34, 620, 'shirt', '420+'), (34, 930, 'h24', '58K'), (369, 620, 'globe', '28+'), (369, 930, 'user', '96%')])))

S3 = ('<div class="dots-tr"></div>' + HEAD + '<h2 class="ttl">§T3§</h2>'
      '<p class="tab g" style="' + pos(209, 58) + '">§S3_TC§</p>'
      '<p class="tab b grad" style="' + pos(209, 640) + '">§S3_TI§</p>'
      '<div class="box solid" style="' + pos(263, 57) + '"><ul>' + ''.join('<li>§S3_C%d§</li>' % i for i in range(1, 6)) + '</ul></div>'
      '<div class="box dash" style="' + pos(263, 640) + '"><ul>' + ''.join('<li>§S3_I%d§</li>' % i for i in range(1, 6)) + '</ul></div>'
      '<p class="note" style="inset-inline-start:68px; width:285px">§S3_N1§</p>'
      '<p class="note" style="inset-inline-start:395px; color:var(--accent)"><bdi dir="ltr">25%–30%</bdi></p>'
      '<p class="note" style="inset-inline-start:521px">§S3_N2§</p>')

S4 = ('<div class="dots-bl"></div><div class="dots-tr"></div>' + HEAD + '<h2 class="ttl">§T4§</h2>'
      + ''.join('<div class="stc" style="%s">§S4_C%d§</div><div class="badge" style="%s">%d</div>' % (pos(226, 57 + 324 * i), i + 1, pos(205, 127 + 324 * i), i + 1) for i in range(4))
      + ''.join(chevrons(92, 50, 3, CH3, style=pos(296, 268 + 324 * i)) for i in range(3))
      + '<div class="band grad"></div>'
      '<p class="p w" style="' + pos(501, 113, 290) + ' font-size:18.5px; line-height:22.5px">§S4_P§</p>'
      + ic('cog', 'wt', pos(494, 460, 68, 68))
      + '<p class="stat" style="' + pos(497, 558) + '"><bdi dir="ltr">58K+</bdi></p><p class="stat-l" style="' + pos(579, 560) + '">§S4_L1§</p>'
      + ic('headset', 'wt', pos(494, 836, 68, 68))
      + '<p class="stat" style="' + pos(497, 933) + '"><bdi dir="ltr">95%+</bdi></p><p class="stat-l" style="' + pos(579, 935) + '">§S4_L2§</p>')

JOBS = [('#F43E4A', 182), ('#70AD47', 347), ('#3B4BE6', 512)]
S5 = ('<div class="dots-tr"></div><div class="band grad"></div>' + HEAD + '<h2 class="ttl" style="width:470px">§T5§</h2>'
      '<p class="p" style="' + pos(304, 68, 445) + '">§S5_P§</p>'
      '<ul class="bl">' + ''.join('<li>§S5_B%d§</li>' % i for i in range(1, 6)) + '</ul>'
      '<div class="panel"></div><h3 class="ph">§S5_D§</h3>'
      '<img class="map" src="' + A + 'map-dispatch.jpg" alt="§ALT5§">'
      '<div class="jobs">'
      + ''.join('<div class="job" style="top:%dpx"><h3 style="color:%s">§S5_J%d§</h3><p>§S5_JT§</p></div>' % (c - 129 - 15, col, i + 1) for i, (col, c) in enumerate(JOBS))
      + '<div class="sep" style="top:166px"></div><div class="sep" style="top:331px"></div></div>')

S6 = ('<div class="dots-tr"></div>' + HEAD + '<h2 class="ttl">§T6§</h2>'
      '<div class="rail" style="' + pos(205, 49, None, 442) + '"></div><div class="rail" style="' + pos(205, 651, None, 328) + '"></div>'
      + ''.join('<div class="jc%s" style="%s"><h3>§S6_H%d§</h3><p>§S6_P§</p></div><div class="badge" style="%s">%d</div>' % (
          ' first' if n == 1 else (' last' if n == 6 else ''), pos(t, s), n, pos(t - 22, s - 26), n)
          for n, t, s in [(1, 202, 51), (2, 367, 51), (3, 531, 51), (4, 202, 653), (5, 367, 653), (6, 531, 653)]))

FT = [('clock', 390, 522, 1), ('org', 390, 904, 2), ('shield', 557, 522, 3), ('cash', 557, 904, 4)]
S7 = ('<div class="dots-tr"></div><div class="band grad"></div><div class="dots-bl on-blue"></div>' + HEAD + '<h2 class="ttl">§T7§</h2>'
      '<p class="p" style="' + pos(211, 617, 545) + '">§S7_P§</p>'
      '<img class="map" src="' + A + 'map-routes.jpg" alt="§ALT7§">'
      + ''.join('<div class="ft" style="%s">%s<h3>§S7_H%d§</h3><p>§S7_P%d§</p></div>' % (pos(t, s, 340, 120), ic(icn, 'wt'), n, n) for icn, t, s, n in FT))

S8 = (HEAD + '<h2 class="ttl" style="width:470px">§T8§</h2>'
      + ''.join('<div class="nl" style="%s"><div class="n">%d</div><h3>§S8_H%d§</h3><p>§S8_P§</p></div>' % (pos(t, 64, 440, 56), n, n) for n, t in [(1, 330), (2, 442), (3, 554)])
      + '<div class="panel grad"><div class="dots-tr"></div></div>'
      '<p class="pt">§S8_T§</p><p class="p w pp">§S8_TP§</p>'
      '<div class="wcard"></div>'
      + ic('gauge', 'lt', pos(339, 711, 98, 98, ' background:#DCDDF6;'))
      + '<p class="big" style="' + pos(336, 848) + ' color:var(--accent)"><bdi dir="ltr">96%</bdi></p>'
      '<p class="p" style="' + pos(424, 850) + ' font-size:20px; line-height:28px; white-space:nowrap">§S8_L1§</p>'
      + ic('tools', 'wt', pos(527, 711, 98, 98))
      + '<p class="big" style="' + pos(523, 848) + ' color:#fff"><bdi dir="ltr">4,500+</bdi></p>'
      '<p class="p w" style="' + pos(611, 850) + ' font-size:20px; line-height:28px; white-space:nowrap">§S8_L2§</p>')

S9 = ('<div class="dots-tr"></div>' + HEAD + '<h2 class="ttl" style="width:520px">§T9§</h2>'
      + ic('building', 'lt', pos(360, 57, 76, 76, ' background:#E9EAF8;'))
      + '<p class="pct"><bdi dir="ltr">30%–40%</bdi></p>'
      '<p class="p" style="' + pos(556, 68, 445) + '">§S9_P§</p>'
      + ''.join('<div class="vc" style="%s">%s<h3>§S9_H%d§</h3><p>§S9_T§</p></div>' % (pos(t, s, d, d), ic(icn, ''), n)
                for n, icn, t, s, d in [(1, 'shirt', 29, 705, 354), (3, 'funnel', 301, 865, 354), (2, 'camera', 301, 577, 356)]))

CC = [('chat', 61, 1), ('bell', 355, 2), ('pins', 648, 3), ('report', 942, 4)]
S10 = ('<div class="dots-tr"></div>' + HEAD + '<h2 class="ttl">§T10§</h2>'
       + ''.join('<div class="cc" style="inset-inline-start:%dpx">%s<h3>§S10_H%d§</h3><p>§S10_P§</p></div>' % (s, ic(icn, 'lt'), n) for icn, s, n in CC)
       + '<div class="band grad"></div>'
       + ic('star', 'wt', pos(556, 101, 76, 76))
       + '<p class="stat" style="' + pos(557, 205) + ' font-size:62px; line-height:76px"><bdi dir="ltr">20%</bdi></p>'
       '<p class="p w" style="' + pos(556, 364, 780) + '">§S10_B§</p>')

# أقمار المنظومة: (المفتاح، مركز الدائرة، مركز الأيقونة، اسم الأيقونة)
SATS = [('CRM', (900, 129), (900, 51), 'smile'), ('ERP', (1074, 191), (1145, 121), 'person'), ('AN', (1120, 359), (1210, 359), 'pent'),
        ('BIL', (1074, 524), (1145, 571), 'receipt'), ('INV', (903, 582), (903, 669), 'tools'), ('IOT', (728, 524), (664, 571), 'iot'),
        ('GIS', (673, 359), (590, 359), 'map'), ('MOB', (728, 191), (664, 131), 'mobile')]


def rays():
    """أسهم مزدوجة صغيرة متجهة إلى المركز في ثمانية اتجاهات (رسم متماثل حول المركز فلا يحتاج عكسًا)."""
    import math
    out = ''
    for k in range(8):
        a = k * 45
        r = 123
        cx = 145 + r * math.cos(math.radians(a))
        cy = 145 + r * math.sin(math.radians(a))
        # الشيفرون مرسوم متجهًا يمينًا؛ يدور ليتجه نحو المركز (الزاوية a + 180)
        g = '<g transform="translate(%.1f %.1f) rotate(%d)">' % (cx, cy, a + 180)
        for j, c in enumerate(['#C5C9F7', '#7E87EE']):
            o = -14 + j * 9
            g += '<polygon fill="%s" points="%d,-13 %d,-13 %d,0 %d,13 %d,13 %d,0"/>' % (c, o, o + 9, o + 18, o + 9, o, o + 9)
        out += g + '</g>'
    return '<svg class="rays" viewBox="0 0 290 290" aria-hidden="true">' + out + '</svg>'


S11 = ('<div class="dots-bl"></div>' + HEAD + '<h2 class="ttl" style="width:500px">§T11§</h2>'
       '<p class="pct"><bdi dir="ltr">94%</bdi></p><p class="lead">§S11_L§</p><p class="p">§S11_P§</p>'
       + ''.join('<div class="sat" style="%s">§S11_%s§</div>' % (pos(c[1] - 69, c[0] - 69), k) for k, c, b, n in SATS)
       + ''.join(ic(n, 'solid', pos(b[1] - 37, b[0] - 37)) for k, c, b, n in SATS)
       + rays() + '<div class="hub-o"></div><div class="hub-m"></div><div class="hub grad"><b>§S11_F1§</b><span>§S11_F2§</span></div>')

KP = [(61, '89%', '+3.5%', 1), (355, '96%', '+6.1%', 2), (648, '82%', '+2.9%', 3), (942, '4.7/5', '+0.5', 4)]
S12 = ('<div class="dots-tr"></div>' + HEAD + '<h2 class="ttl">§T12§</h2>'
       + ''.join('<div class="kp" style="inset-inline-start:%dpx"><p class="v"><bdi dir="ltr">%s</bdi></p><p class="l">§S12_K%d§</p><p class="d"><bdi dir="ltr">%s</bdi></p></div>' % (s, v, n, d) for s, v, d, n in KP)
       + '<div class="band grad"></div>'
       '<p class="ct" style="inset-inline-start:94px">§S12_C1§</p><p class="ct" style="inset-inline-start:664px">§S12_C2§</p>'
       '<svg class="chart" data-chart="chart-data" style="inset-inline-start:90px" width="520" height="270" viewBox="0 0 520 270" aria-hidden="true"></svg>'
       '<svg class="chart" data-chart="chart-data-2" style="inset-inline-start:662px" width="520" height="270" viewBox="0 0 520 270" aria-hidden="true"></svg>')

RB = ['roller', 'hand', 'share', 'h24']
S13 = ('<div class="dots-tr"></div>' + HEAD + '<h2 class="ttl">§T13§</h2>'
       + ''.join('<div class="rb" style="inset-inline-start:%dpx"><p class="sg">§S13_ST§ %d</p>%s</div>' % (52 + 312 * i, i + 1, ic(RB[i], '')) for i in range(4))
       + ''.join(chevrons(50, 26, 3, CH3, style=pos(262, 298 + 312 * i)) for i in range(3))
       + ''.join('<div class="rd" style="inset-inline-start:%dpx"><h3>§S13_H%d§</h3><p>§S13_P§</p></div>' % (52 + 312 * i, i + 1) for i in range(4))
       + chevrons(82, 62, 2, ['#A3A8F2', '#6E78EC'], style=pos(626, 66))
       + '<p class="note">§S13_N§ <b><bdi dir="ltr">20%–30%.</bdi></b></p>')

S14 = ('<div class="dots-bl"></div><img class="art" src="' + A + 'duo.jpg" alt="§ALT14§">' + LOGO +
       '<p class="thx">§E_THX§</p><h2 class="big">§E_B1§<br>§E_B2§<br>§E_B3§</h2>'
       '<div class="band"></div>'
       '<p class="ct" style="inset-inline-start:62px"><svg viewBox="0 0 24 24" aria-hidden="true">' + I['mail'] + '</svg>§E_MAIL§</p>'
       '<p class="ct" style="inset-inline-start:347px"><svg viewBox="0 0 24 24" aria-hidden="true">' + I['phone'] + '</svg><bdi dir="ltr">+1 (234) 567890</bdi></p>')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14]

JSON_BLOCKS = {
    'chart-data': {'ar': {'categories': ['الربع 1', 'الربع 2', 'الربع 3', 'الربع 4'], 'values': [2605, 3070, 3495, 3885], 'max': 4000, 'step': 1000},
                   'en': {'categories': ['Q1', 'Q2', 'Q3', 'Q4'], 'values': [2605, 3070, 3495, 3885], 'max': 4000, 'step': 1000}},
    'chart-data-2': {'ar': {'categories': ['الربع 1', 'الربع 2', 'الربع 3', 'الربع 4'], 'values': [73, 81, 90, 92], 'max': 100, 'step': 20},
                     'en': {'categories': ['Q1', 'Q2', 'Q3', 'Q4'], 'values': [73, 81, 90, 92], 'max': 100, 'step': 20}},
}

EXTRA_SCRIPT = r"""  // ----- رسما الأعمدة في الشريحة 12: محور قيم واحد، أعمدة بيضاء وقيمة بنفسجية داخل رأس العمود؛ الفئة الأولى في جهة البداية -----
  var NS = 'http://www.w3.org/2000/svg';
  function E(tag, a, p) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function T(p, x, y, s, o) { var t = E('text', { x: x, y: y, 'font-size': o.size, fill: o.fill, 'text-anchor': o.anchor, 'dominant-baseline': 'central', 'font-weight': o.weight || 400, 'font-family': 'inherit' }, p); t.textContent = s; return t; }
  ['chart-data', 'chart-data-2'].forEach(function (id) {
    var d = JSON.parse(document.getElementById(id).textContent), s = document.querySelector('svg[data-chart="' + id + '"]');
    var W = 520, X = function (x) { return RTL ? W - x : x; }, top = 18, base = 228, x0 = 58, x1 = 516, k = (base - top) / d.max, n = d.values.length, slot = (x1 - x0) / n, bw = 75;
    for (var v = 0; v <= d.max; v += d.step) { var y = base - v * k;
      E('line', { x1: X(x0), x2: X(x1), y1: y, y2: y, stroke: v ? 'rgba(255,255,255,.28)' : 'rgba(255,255,255,.7)', 'stroke-width': 1 }, s);
      T(s, X(44), y, v.toLocaleString('en-US'), { size: 14, fill: '#fff', anchor: RTL ? 'start' : 'end' }); }
    d.values.forEach(function (v, i) { var cx = x0 + slot * (i + .5), h = v * k;
      E('rect', { x: X(cx) - bw / 2, y: base - h, width: bw, height: h, fill: '#fff' }, s);
      T(s, X(cx), base - h + 26, v.toLocaleString('en-US'), { size: 19, fill: '#9168DA', anchor: 'middle', weight: 700 });
      T(s, X(cx), base + 22, d.categories[i], { size: 14, fill: '#fff', anchor: 'middle' }); });
  });"""

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

# ----- النصوص -----
EN_S = 'This is a sample text.'
EN_D = 'Add your desired text here.'
EN_A = 'Add text here.'
AR_S = 'هذا نص توضيحي.'
AR_D = 'أضف النص المطلوب هنا.'
AR_A = 'أضف النص هنا.'
AR_Y = 'أضف نصك هنا.'

STR = {'en': {
    'ALT1': 'Field service technicians reviewing work orders', 'ALT5': 'Dispatch map with technician routes', 'ALT7': 'Route optimization map', 'ALT14': 'Technicians reviewing a tablet',
    'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE',
    'C_T1': 'FIELD SERVICE', 'C_T2': 'MANAGEMENT', 'C_BAND': 'PRESENTATION TEMPLATE', 'C_PRES': 'PRESENTER NAME', 'C_DATE': 'ADD DATE HERE',
    'SUB': 'ADD SUBHEADING&nbsp; HERE',
    'T2': 'Field Service Management Overview',
    'S2_P1': ' '.join([EN_S, EN_D, EN_S, EN_A, EN_S, EN_D, EN_S, EN_A]),
    'S2_P2': ' '.join([EN_S, EN_D, EN_S, 'Add your text here.', EN_S, 'Add desired text here.']),
    'S2_L1': 'Field Technicians', 'S2_L2': 'Annual Service', 'S2_L3': 'Service Regions', 'S2_L4': 'Customer Coverage',
    'T3': 'Field Service Challenges', 'S3_TC': 'Challenges', 'S3_TI': 'Impact',
    'S3_C1': 'Delayed Customer Appointments', 'S3_C2': 'Inefficient Technician Route Planning', 'S3_C3': 'Unproductive&nbsp; Technician Downtime',
    'S3_C4': 'Limited Real-Time&nbsp; Service Visibility', 'S3_C5': 'Missed Service Level Agreements',
    'S3_I1': EN_D + ' ' + EN_A, 'S3_I2': EN_S + ' Add your text here.', 'S3_I3': EN_D + ' ' + EN_A, 'S3_I4': EN_S + ' Add your text here.', 'S3_I5': EN_D + ' ' + EN_A,
    'S3_N1': 'Field teams can spend up to', 'S3_N2': 'of their day on non-productive activities.',
    'T4': 'Field Service Operating Model', 'S4_C1': 'Customer Request', 'S4_C2': 'Work Order Creation', 'S4_C3': 'Scheduling', 'S4_C4': 'Field Execution',
    'S4_P': ' '.join([EN_S, EN_D, EN_S, EN_A, EN_D]), 'S4_L1': 'Work Orders&nbsp; Processed', 'S4_L2': 'Service Completion&nbsp; Rate',
    'T5': 'Scheduling &amp; Dispatch Workflow', 'S5_P': ' '.join([EN_S, EN_D, EN_A, EN_S, EN_D, EN_S]),
    'S5_B1': EN_S + ' ' + EN_D + ' ' + EN_A, 'S5_B2': EN_D + ' ' + EN_A, 'S5_B3': EN_S, 'S5_B4': ' '.join([EN_S, EN_D, EN_A, EN_S]), 'S5_B5': EN_D + ' ' + EN_A,
    'S5_D': 'Dispatch Dashboard', 'S5_J1': 'Job #034', 'S5_J2': 'Job #035', 'S5_J3': 'Job #036', 'S5_JT': EN_D + ' ' + EN_A,
    'T6': 'Technician Journey', 'S6_H1': 'Receive&nbsp; Assignment', 'S6_H2': 'Navigate to Site', 'S6_H3': 'Inspect Equipment', 'S6_H4': 'Execute Service',
    'S6_H5': 'Obtain Approval', 'S6_H6': 'Close Work Order', 'S6_P': EN_D + ' ' + EN_A + '<br>' + EN_S + ' ' + EN_D,
    'T7': 'Route &amp; Workforce Optimization', 'S7_P': ' '.join([EN_S, EN_D, EN_S, EN_A, EN_S, EN_D, EN_S, EN_A]),
    'S7_H1': 'Reduce Travel&nbsp; Time', 'S7_H2': 'Technician Utilization', 'S7_H3': 'Improve Service', 'S7_H4': 'Lower Cost',
    'S7_P1': EN_D + ' ' + EN_S + ' ' + EN_A, 'S7_P2': EN_D + ' ' + EN_S + ' ' + EN_A, 'S7_P3': EN_S + ' ' + EN_D, 'S7_P4': EN_S + ' ' + EN_D,
    'T8': 'Inventory &amp; Spare Parts Management', 'S8_H1': 'Parts&nbsp; Availability', 'S8_H2': 'Inventory Accuracy', 'S8_H3': 'Cost Optimization',
    'S8_P': ' '.join([EN_S, EN_D, EN_A, EN_S]), 'S8_T': 'Add Title Here', 'S8_TP': ' '.join([EN_D, EN_S, EN_A, EN_S, EN_A]),
    'S8_L1': 'Parts Availability', 'S8_L2': 'Active Spare Parts SKUs',
    'T9': 'Asset, Maintenance &amp; Work Orders', 'S9_P': ' '.join([EN_S, EN_D, EN_A, EN_S, EN_D, EN_S]),
    'S9_H1': 'Work Order History', 'S9_H2': 'Installation Records', 'S9_H3': 'Preventive Maintenance', 'S9_T': EN_D,
    'T10': 'Customer Service Experience', 'S10_H1': 'Online Booking', 'S10_H2': 'Auto Notifications', 'S10_H3': 'Technician Tracking', 'S10_H4': 'Service Reports',
    'S10_P': ' '.join([EN_S, EN_D, EN_A]), 'S10_B': ' '.join([EN_S, EN_D, EN_A, EN_S, EN_D, EN_S, EN_S, EN_D, EN_A, EN_S, EN_D]),
    'T11': 'FSM Technology Ecosystem', 'S11_L': 'Integrating Service Operations Across Enterprise Systems', 'S11_P': ' '.join([EN_S, EN_D, EN_A, EN_S, EN_D, EN_S]),
    'S11_CRM': 'CRM', 'S11_ERP': 'ERP', 'S11_AN': 'Analytics', 'S11_BIL': 'Billing', 'S11_INV': 'Inventory', 'S11_IOT': 'IoT', 'S11_GIS': 'GIS', 'S11_MOB': 'Mobile',
    'S11_F1': 'FSM', 'S11_F2': 'Platform',
    'T12': 'Field Service KPIs &amp; Performance Dashboard', 'S12_K1': 'First-Time&nbsp; Fix Rate', 'S12_K2': 'SLA Compliance', 'S12_K3': 'Technician Utilization',
    'S12_K4': 'Customer Satisfaction', 'S12_C1': 'Jobs Completed&nbsp; Performance', 'S12_C2': 'First-Time&nbsp; Fix Performance',
    'T13': 'Field Service Transformation Roadmap', 'S13_ST': 'Stage', 'S13_H1': 'Manual<br>Operations', 'S13_H2': 'Digital<br>Service', 'S13_H3': 'Connected<br>Operations',
    'S13_H4': 'Predictive<br>&amp; AI Service', 'S13_P': EN_S + ' ' + EN_D,
    'S13_N': 'Organizations adopting advanced FSM capabilities can improve operational efficiency while delivering a better customer experience by',
    'E_THX': 'THANK YOU FOR YOUR ATTENTION.', 'E_B1': 'Building Smarter', 'E_B2': '&amp; More Connected', 'E_B3': 'Field Operations.', 'E_MAIL': 'YOUR@EMAIL.COM',
}, 'ar': {
    'ALT1': 'فنيو خدمة ميدانية يراجعون أوامر العمل', 'ALT5': 'خريطة الإرسال بمسارات الفنيين', 'ALT7': 'خريطة تحسين المسارات', 'ALT14': 'فنيان يراجعان جهازًا لوحيًا',
    'LOGO1': 'شعار شركتك', 'LOGO2': 'هنا',
    'C_T1': 'إدارة الخدمة', 'C_T2': 'الميدانية', 'C_BAND': 'قالب عرض تقديمي', 'C_PRES': 'اسم المقدّم', 'C_DATE': 'أضف التاريخ هنا',
    'SUB': 'أضف عنوانًا فرعيًا هنا',
    'T2': 'نظرة عامة على إدارة الخدمة الميدانية',
    'S2_P1': ' '.join([AR_S, AR_D, AR_S, AR_A, AR_S, AR_D, AR_S, AR_A]),
    'S2_P2': ' '.join([AR_S, AR_D, AR_S, AR_Y, AR_S, AR_D]),
    'S2_L1': 'فنيًا ميدانيًا', 'S2_L2': 'خدمة سنويًا', 'S2_L3': 'منطقة خدمة', 'S2_L4': 'تغطية العملاء',
    'T3': 'تحديات الخدمة الميدانية', 'S3_TC': 'التحديات', 'S3_TI': 'الأثر',
    'S3_C1': 'تأخر مواعيد العملاء', 'S3_C2': 'ضعف كفاءة تخطيط مسارات الفنيين', 'S3_C3': 'أوقات توقف غير منتجة للفنيين',
    'S3_C4': 'محدودية رؤية الخدمة لحظيًا', 'S3_C5': 'الإخلال باتفاقيات مستوى الخدمة',
    'S3_I1': AR_D + ' ' + AR_A, 'S3_I2': AR_S + ' ' + AR_Y, 'S3_I3': AR_D + ' ' + AR_A, 'S3_I4': AR_S + ' ' + AR_Y, 'S3_I5': AR_D + ' ' + AR_A,
    'S3_N1': 'قد تقضي الفرق الميدانية ما يصل إلى', 'S3_N2': 'من يومها في أنشطة غير منتجة.',
    'T4': 'نموذج تشغيل الخدمة الميدانية', 'S4_C1': 'طلب العميل', 'S4_C2': 'إنشاء أمر العمل', 'S4_C3': 'الجدولة', 'S4_C4': 'التنفيذ الميداني',
    'S4_P': ' '.join([AR_S, AR_D, AR_S, AR_A, AR_D]), 'S4_L1': 'أمر عمل منجز', 'S4_L2': 'معدل إتمام الخدمة',
    'T5': 'سير عمل الجدولة والإرسال', 'S5_P': ' '.join([AR_S, AR_D, AR_A, AR_S, AR_D, AR_S]),
    'S5_B1': AR_S + ' ' + AR_D + ' ' + AR_A, 'S5_B2': AR_D + ' ' + AR_A, 'S5_B3': AR_S, 'S5_B4': ' '.join([AR_S, AR_D, AR_A, AR_S]), 'S5_B5': AR_D + ' ' + AR_A,
    'S5_D': 'لوحة الإرسال', 'S5_J1': 'المهمة <bdi dir="ltr">#034</bdi>', 'S5_J2': 'المهمة <bdi dir="ltr">#035</bdi>', 'S5_J3': 'المهمة <bdi dir="ltr">#036</bdi>', 'S5_JT': AR_D + ' ' + AR_A,
    'T6': 'رحلة الفني', 'S6_H1': 'استلام المهمة', 'S6_H2': 'التوجه إلى الموقع', 'S6_H3': 'فحص المعدات', 'S6_H4': 'تنفيذ الخدمة',
    'S6_H5': 'الحصول على الاعتماد', 'S6_H6': 'إغلاق أمر العمل', 'S6_P': AR_D + ' ' + AR_A + '<br>' + AR_S + ' ' + AR_D,
    'T7': 'تحسين المسارات والقوى العاملة', 'S7_P': ' '.join([AR_S, AR_D, AR_S, AR_A, AR_S, AR_D, AR_S, AR_A]),
    'S7_H1': 'تقليل وقت التنقل', 'S7_H2': 'استغلال الفنيين', 'S7_H3': 'تحسين الخدمة', 'S7_H4': 'خفض التكلفة',
    'S7_P1': AR_D + ' ' + AR_S + ' ' + AR_A, 'S7_P2': AR_D + ' ' + AR_S + ' ' + AR_A, 'S7_P3': AR_S + ' ' + AR_D, 'S7_P4': AR_S + ' ' + AR_D,
    'T8': 'إدارة المخزون وقطع الغيار', 'S8_H1': 'توافر القطع', 'S8_H2': 'دقة المخزون', 'S8_H3': 'تحسين التكلفة',
    'S8_P': ' '.join([AR_S, AR_D, AR_A, AR_S]), 'S8_T': 'أضف العنوان هنا', 'S8_TP': ' '.join([AR_D, AR_S, AR_A, AR_S, AR_A]),
    'S8_L1': 'توافر القطع', 'S8_L2': 'صنفًا نشطًا من قطع الغيار',
    'T9': 'الأصول والصيانة وأوامر العمل', 'S9_P': ' '.join([AR_S, AR_D, AR_A, AR_S, AR_D, AR_S]),
    'S9_H1': 'سجل أوامر العمل', 'S9_H2': 'سجلات التركيب', 'S9_H3': 'الصيانة الوقائية', 'S9_T': AR_D,
    'T10': 'تجربة خدمة العملاء', 'S10_H1': 'الحجز الإلكتروني', 'S10_H2': 'الإشعارات التلقائية', 'S10_H3': 'تتبع الفنيين', 'S10_H4': 'تقارير الخدمة',
    'S10_P': ' '.join([AR_S, AR_D, AR_A]), 'S10_B': ' '.join([AR_S, AR_D, AR_A, AR_S, AR_D, AR_S, AR_S, AR_D, AR_A, AR_S, AR_D]),
    'T11': 'المنظومة التقنية لإدارة الخدمة الميدانية', 'S11_L': 'تكامل عمليات الخدمة عبر أنظمة المؤسسة', 'S11_P': ' '.join([AR_S, AR_D, AR_A, AR_S, AR_D, AR_S]),
    'S11_CRM': 'علاقات العملاء', 'S11_ERP': 'تخطيط الموارد', 'S11_AN': 'التحليلات', 'S11_BIL': 'الفوترة', 'S11_INV': 'المخزون', 'S11_IOT': 'إنترنت الأشياء',
    'S11_GIS': 'نظم المعلومات الجغرافية', 'S11_MOB': 'الجوال',
    'S11_F1': 'إدارة الخدمة الميدانية', 'S11_F2': 'المنصة',
    'T12': 'مؤشرات الأداء ولوحة متابعة الخدمة الميدانية', 'S12_K1': 'نسبة الإصلاح من أول زيارة', 'S12_K2': 'الالتزام باتفاقيات الخدمة', 'S12_K3': 'استغلال الفنيين',
    'S12_K4': 'رضا العملاء', 'S12_C1': 'أداء المهام المنجزة', 'S12_C2': 'أداء الإصلاح من أول زيارة',
    'T13': 'خارطة طريق تحوّل الخدمة الميدانية', 'S13_ST': 'المرحلة', 'S13_H1': 'العمليات اليدوية', 'S13_H2': 'الخدمة الرقمية', 'S13_H3': 'العمليات المتصلة',
    'S13_H4': 'الخدمة التنبؤية والذكاء الاصطناعي', 'S13_P': AR_S + ' ' + AR_D,
    'S13_N': 'يمكن للمؤسسات التي تتبنى قدرات متقدمة لإدارة الخدمة الميدانية أن ترفع كفاءتها التشغيلية وتقدّم في الوقت نفسه تجربة أفضل للعملاء بنسبة',
    'E_THX': 'شكرًا لحسن إصغائكم.', 'E_B1': 'نحو عمليات ميدانية', 'E_B2': 'أذكى وأكثر', 'E_B3': 'ترابطًا.', 'E_MAIL': 'البريد الإلكتروني',
}}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'ops', 'icon': '🛠️',
    'name': 'إدارة الخدمة الميدانية', 'nameEn': 'Field Service Management',
    'description': 'أربع عشرة شريحة لإدارة الخدمة الميدانية: المؤشرات، التحديات، التشغيل، الإرسال، المخزون، المنظومة، لوحة الأداء والخارطة',
    'descriptionEn': '14 field service slides: KPIs, challenges, operating model, dispatch, inventory, ecosystem, dashboard and roadmap',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'نظرة عامة بالمؤشرات', 'titleEn': 'Overview with KPIs', 'needsData': True},
        {'title': 'تحديات الخدمة الميدانية', 'titleEn': 'Field Service Challenges', 'needsData': True},
        {'title': 'نموذج التشغيل', 'titleEn': 'Operating Model', 'needsData': True},
        {'title': 'سير عمل الجدولة والإرسال', 'titleEn': 'Scheduling & Dispatch Workflow'},
        {'title': 'رحلة الفني', 'titleEn': 'Technician Journey'},
        {'title': 'تحسين المسارات والقوى العاملة', 'titleEn': 'Route & Workforce Optimization'},
        {'title': 'إدارة المخزون وقطع الغيار', 'titleEn': 'Inventory & Spare Parts Management', 'needsData': True},
        {'title': 'الأصول والصيانة وأوامر العمل', 'titleEn': 'Asset, Maintenance & Work Orders', 'needsData': True},
        {'title': 'تجربة خدمة العملاء', 'titleEn': 'Customer Service Experience', 'needsData': True},
        {'title': 'المنظومة التقنية', 'titleEn': 'FSM Technology Ecosystem', 'needsData': True},
        {'title': 'مؤشرات الأداء ولوحة المتابعة', 'titleEn': 'KPIs & Performance Dashboard', 'needsData': True},
        {'title': 'خارطة طريق التحول', 'titleEn': 'Transformation Roadmap', 'needsData': True},
        {'title': 'الختام', 'titleEn': 'Closing'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ رسما الأعمدة في شريحة لوحة المؤشرات يُقرآن من كتلتي chart-data وchart-data-2 (الفئات والقيم والحد الأعلى والخطوة) فعدّل أرقامهما هناك.',
}
