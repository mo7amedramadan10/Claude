# -*- coding: utf-8 -*-
# نموذج «Corporate Pro»: اثنتا عشرة شريحة بهوية زرقاء مؤسسية: غلاف بصورة على أشكال منحنية، لمحة عن الشركة، الرؤية والرسالة،
# نظرة على السوق (دائري ثلاثي الأبعاد من chart-data)، بيان المشكلة، الحل والقيمة، المنتجات والخدمات، آلية العمل، المحطات،
# خارطة الطريق، الفريق، والختام.
KEY = 'sl-corporate-pro'
TITLE = {'ar': 'العرض المؤسسي الاحترافي', 'en': 'Corporate Pro'}
COMMENT = 'نموذج «Corporate Pro»: عناوين زرقاء بكلمة غامقة وكلمة رفيعة، بطاقات زرقاء وفاتحة، صور مقصوصة بزوايا مدوّرة، صور أشخاص على أشكال منحنية (تنعكس في العربية)، دائري ثلاثي الأبعاد من chart-data، ومسار منحنٍ بأربع محطات.'
VARS = '--ink: #000000; --ink-2: #262626; --ink-3: #404040; --accent: #0441C8; --blue: #0441C8; --blue-2: #0B63CE; --sky: #C2D5FF; --pale: #E8F3FD; --chip: #EDEDED; --bg: #FFFFFF;'
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:ital,wght@0,300;0,400;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .t { position: absolute; margin: 0; }
  /* العنوان المشترك: كلمة غامقة + كلمة رفيعة */
  .ttl { position: absolute; top: 97px; inset-inline-start: 73px; margin: 0; font-size: 53px; line-height: 57px; font-weight: 300; color: var(--blue); letter-spacing: -.6px; white-space: nowrap; }
  .ttl b { font-weight: 700; }
  html[lang="ar"] .ttl { font-size: 52px; letter-spacing: 0; line-height: 62px; top: 92px; }
  html[lang="ar"] .ttl b { font-weight: 800; }
  .p { font-size: 20.5px; line-height: 25.7px; color: var(--ink); }
  .lead { font-size: 22.5px; line-height: 29px; color: var(--ink); }
  html[lang="en"] .p, html[lang="en"] .lead { letter-spacing: -.3px; }
  .h { font-weight: 700; color: var(--ink); }
  .photo { position: absolute; object-fit: cover; display: block; }
  .flip { position: absolute; }
  html[dir="rtl"] .flip { transform: scaleX(-1); }
  .ico { display: grid; place-items: center; }
  .ico svg { width: 60%; height: 60%; }
  .sq { position: absolute; border-radius: 6px; background: var(--blue); color: #fff; }
  .bubble { position: absolute; display: flex; align-items: center; gap: 17px; background: var(--chip); border-radius: 10px; }
  .bubble .sq { position: static; flex: none; width: 41px; height: 41px; }
  .bubble p { margin: 0; max-width: 236px; font-size: 17px; line-height: 23px; color: var(--ink); letter-spacing: -.2px; }
  .chk { position: absolute; display: flex; align-items: center; gap: 28px; }
  .chk i { flex: none; width: 40px; height: 40px; border-radius: 8px; background: #fff; box-shadow: 0 6px 14px rgb(0 0 0 / .12); color: var(--blue); display: grid; place-items: center; }
  .chk i svg { width: 18px; height: 18px; }
  .chk span { font-size: 18.5px; color: var(--ink-3); white-space: nowrap; }
  /* 1) الغلاف */
  .s1 .logo { position: absolute; top: 59px; inset-inline-start: 63px; width: 75px; height: 82px; color: var(--blue); }
  .s1 .logot { top: 74px; inset-inline-start: 164px; font-size: 17px; line-height: 26px; letter-spacing: 1.6px; color: var(--ink); }
  .s1 .hero { top: 60px; inset-inline-end: 0; width: 665px; height: 660px; }
  .s1 .big { top: 342px; inset-inline-start: 63px; font-size: 86px; line-height: 86px; font-weight: 700; color: var(--blue); letter-spacing: -1px; white-space: nowrap; }
  .s1 .big b { font-weight: 800; }
  .s1 .big .ol { color: #fff; -webkit-text-stroke: 2.2px var(--blue); font-weight: 600; }
  html[lang="ar"] .s1 .big { font-size: 84px; line-height: 100px; top: 326px; letter-spacing: 0; }
  .s1 .sub { top: 455px; inset-inline-start: 63px; font-size: 30px; line-height: 38px; letter-spacing: 2.6px; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; font-size: 32px; }
  .s1 .srch { position: absolute; top: 518px; inset-inline-start: 63px; width: 459px; height: 46px; border-radius: 23px; background: var(--chip); }
  .s1 .srch .mg { position: absolute; top: 12px; inset-inline-start: 18px; width: 22px; height: 22px; color: var(--blue); }
  .s1 .srch .q { position: absolute; top: 8px; inset-inline-start: 58px; font-size: 22px; line-height: 30px; color: #333; white-space: nowrap; }
  .s1 .srch .go { position: absolute; top: 0; inset-inline-end: 0; width: 172px; height: 46px; border-radius: 23px; background: var(--blue-2); color: #fff; font-size: 18px; display: grid; place-items: center; }
  .s1 .p { top: 596px; inset-inline-start: 63px; width: 520px; }
  /* 2) لمحة عن الشركة */
  .s2 .lead { top: 249px; inset-inline-start: 73px; width: 465px; line-height: 25.7px; font-size: 20.5px; }
  .s2 .blob { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  .s2 .wsq { position: absolute; top: 462px; inset-inline-start: 73px; width: 52px; height: 51px; border-radius: 7px; background: #fff; color: var(--blue); }
  .s2 .bh { top: 538px; inset-inline-start: 73px; font-size: 25px; line-height: 34px; color: #fff; }
  .s2 .bp { top: 582px; inset-inline-start: 73px; width: 330px; color: #fff; }
  .s2 .ph1 { top: 226px; inset-inline-start: 650px; width: 258px; height: 394px; border-radius: 14px; }
  .s2 .ph2 { top: 100px; inset-inline-start: 925px; width: 257px; height: 394px; border-radius: 14px; }
  .s2 .b1 { top: 124px; inset-inline-start: 650px; width: 315px; height: 69px; padding-inline-end: 14px; flex-direction: row-reverse; text-align: end; }
  .s2 .b2 { top: 517px; inset-inline-start: 856px; width: 326px; height: 69px; padding-inline-start: 15px; }
  /* 3) الرؤية والرسالة */
  .s3 .lead { top: 199px; inset-inline-start: 73px; width: 1140px; }
  .s3 .line { position: absolute; top: 344px; inset-inline-start: 0; width: 460px; height: 3px; background: var(--blue); }
  .s3 .c1 { position: absolute; top: 313px; inset-inline-start: 73px; width: 64px; height: 64px; border-radius: 50%; border: 3px solid var(--blue); background: #fff; color: var(--blue); }
  .s3 .c2 { position: absolute; top: 314px; inset-inline-start: 455px; width: 62px; height: 62px; border-radius: 50%; background: var(--blue); color: #fff; }
  .s3 .card { position: absolute; top: 407px; width: 370px; height: 253px; border-radius: 10px; padding: 52px 23px 0; }
  .s3 .cv { inset-inline-start: 73px; background: #fff; box-shadow: 0 10px 30px rgb(0 0 0 / .10); }
  .s3 .cm { inset-inline-start: 455px; background: var(--blue); color: #fff; }
  .s3 .card h2 { margin: 0 0 32px; font-size: 29px; line-height: 36px; font-weight: 700; color: var(--blue); }
  .s3 .card.cm h2, .s3 .card.cm p { color: #fff; }
  .s3 .card p { margin: 0; font-size: 19px; line-height: 25.5px; color: var(--ink); width: 320px; }
  .s3 .man { top: 270px; inset-inline-end: 0; width: 454px; height: 450px; }
  /* 4) نظرة على السوق */
  .s4 .lead { top: 242px; inset-inline-start: 73px; width: 450px; }
  .s4 .eh { top: 414px; inset-inline-start: 73px; font-size: 28px; line-height: 40px; font-weight: 700; color: var(--blue); white-space: nowrap; }
  .s4 .pie { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; pointer-events: none; }
  .s4 .cn { position: absolute; margin: 0; font-size: 34px; line-height: 40px; font-weight: 700; white-space: nowrap; }
  .s4 .cl { position: absolute; margin: 0; font-size: 16.5px; line-height: 22px; color: var(--ink); white-space: nowrap; }
  .s4 .lg { position: absolute; top: 650px; inset-inline-start: 754px; display: flex; gap: 20px; margin: 0; padding: 0; list-style: none; font-size: 16.5px; color: var(--ink-3); }
  .s4 .lg li { display: flex; align-items: center; gap: 12px; white-space: nowrap; }
  .s4 .lg i { width: 9px; height: 9px; display: block; }
  /* 5) بيان المشكلة */
  .s5 .lead { top: 242px; inset-inline-start: 73px; width: 450px; }
  .s5 .man { top: 340px; inset-inline-start: 0; width: 505px; height: 380px; }
  .s5 .b1 { top: 434px; inset-inline-start: 308px; width: 326px; height: 69px; padding-inline-start: 15px; }
  .s5 .b1 .sq { width: 40px; height: 40px; }
  .s5 .top { position: absolute; top: 69px; inset-inline-start: 678px; width: 640px; height: 197px; background: var(--blue); border-radius: 10px; box-shadow: 0 22px 30px rgb(0 0 0 / .10); }
  .s5 .no { font-size: 36px; line-height: 44px; font-weight: 700; color: var(--blue); }
  .s5 .hh { font-size: 25px; line-height: 34px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s5 .pp { font-size: 18.5px; line-height: 24px; color: var(--ink); white-space: nowrap; }
  .s5 .w { color: #fff; }
  /* 6) الحل والقيمة */
  .s6 .lead { top: 252px; inset-inline-start: 73px; width: 490px; }
  .s6 .ph { top: 100px; inset-inline-start: 640px; width: 566px; height: 297px; border-radius: 18px; }
  .s6 .card { position: absolute; top: 440px; width: 370px; height: 233px; border-radius: 10px; background: var(--sky); color: var(--ink); padding-top: 26px; }
  .s6 .k1 { inset-inline-start: 73px; background: var(--blue-2); color: #fff; padding-inline-start: 41px; }
  .s6 .k2 { inset-inline-start: 455px; padding-inline-start: 32px; }
  .s6 .k3 { inset-inline-start: 836px; padding-inline-start: 45px; }
  .s6 .card .a { margin: 0; font-size: 19.5px; line-height: 26px; }
  .s6 .card h2 { margin: 6px 0 0; font-size: 24.5px; line-height: 34px; font-weight: 700; white-space: nowrap; }
  .s6 .card hr { width: 290px; margin: 14px 0 22px; border: 0; height: 3px; background: #0B3FB0; }
  .s6 .k1 hr { background: #fff; }
  .s6 .card p { margin: 0; width: 300px; font-size: 16.5px; line-height: 22.5px; letter-spacing: -.2px; }
  /* 7) المنتجات والخدمات */
  .s7 .lead, .s8 .lead, .s11 .lead { top: 187px; inset-inline-start: 73px; width: 1140px; }
  .s7 .ph { top: 272px; width: 258px; height: 286px; border-radius: 14px; }
  .s7 .cd { position: absolute; top: 573px; width: 257px; height: 107px; border-radius: 8px; background: var(--pale); box-shadow: 0 8px 18px rgb(0 0 0 / .06); text-align: center; padding-top: 16px; }
  .s7 .cd h2 { margin: 0; font-size: 22px; line-height: 30px; font-weight: 700; color: var(--ink); }
  .s7 .cd p { margin: 6px auto 0; width: 230px; font-size: 15px; line-height: 20px; color: var(--ink); }
  .s7 .ar { position: absolute; top: 552px; width: 38px; height: 38px; border-radius: 7px; background: #F3F8FE; padding: 3px; }
  .s7 .ar span { display: grid; place-items: center; width: 32px; height: 32px; border-radius: 4px; background: var(--blue); color: #fff; }
  .s7 .ar svg { width: 16px; height: 16px; }
  html[dir="rtl"] .s7 .ar svg { transform: scaleX(-1); }
  .s7 .sv { top: 282px; inset-inline-start: 947px; font-size: 28px; line-height: 40px; font-weight: 700; color: var(--blue); }
  .s7 .chk { gap: 34px; } .s7 .chk i { width: 36px; height: 36px; } .s7 .chk span { font-size: 17px; }
  /* 8) آلية العمل */
  .s8 .col { position: absolute; top: 300px; width: 262px; }
  .s8 .col .n { position: relative; top: -10px; margin: 0 0 0 -6px; font-size: 128px; line-height: 150px; font-weight: 400; color: var(--blue); letter-spacing: -5px; }
  html[dir="rtl"] .s8 .col .n { margin: 0 -6px 0 0; }
  .s8 .col h2 { margin: 6px 0 0; font-size: 24.5px; line-height: 34px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s8 .col p { margin: 2px 0 0; font-size: 18.3px; line-height: 22.5px; color: var(--ink); letter-spacing: -.2px; }
  .s8 .vr { position: absolute; top: 292px; width: 3px; height: 312px; background: var(--blue); }
  .s8 .br { position: absolute; top: 640px; inset-inline-start: 195px; width: 893px; height: 33px; border: 1.5px solid #2F55B0; border-top: 0; }
  .s8 .dot { position: absolute; top: 636px; width: 8px; height: 8px; border-radius: 50%; background: var(--blue); }
  /* 9) المحطات */
  .s9 .lead { top: 187px; inset-inline-start: 73px; width: 440px; }
  .s9 .road { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  .s9 .ms { position: absolute; width: 124px; height: 124px; border-radius: 50%; border: 7px solid #fff; color: #fff; }
  .s9 .ms svg { width: 48px; height: 48px; }
  .s9 .it h2 { margin: 0; font-size: 24.5px; line-height: 34px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s9 .it p { margin: 2px 0 0; font-size: 19.5px; line-height: 25px; color: var(--ink); width: 270px; }
  .s9 .tag { position: absolute; top: 586px; inset-inline-start: 73px; width: 270px; height: 62px; background: var(--blue-2); color: #fff; clip-path: polygon(0 0, 88% 0, 100% 50%, 88% 100%, 0 100%); display: flex; align-items: center; justify-content: center; padding-inline-end: 22px; font-size: 22px; font-weight: 700; }
  html[dir="rtl"] .s9 .tag { clip-path: polygon(12% 0, 100% 0, 100% 100%, 12% 100%, 0 50%); }
  /* 10) خارطة الطريق */
  .s10 .lead { top: 187px; inset-inline-start: 73px; width: 590px; }
  .s10 .vl { position: absolute; width: 2px; background: #111; }
  .s10 .dt { position: absolute; width: 17px; height: 17px; border-radius: 50%; background: var(--blue); }
  .s10 .yr h2 { margin: 0; font-size: 30px; line-height: 40px; font-weight: 700; color: var(--blue); }
  .s10 .yr p { margin: 6px 0 0; width: 345px; font-size: 19.5px; line-height: 25.5px; color: var(--ink); }
  /* 11) فريقنا */
  .s11 .blob { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  .s11 .ph { top: 311px; width: 221px; height: 237px; border-radius: 10px; }
  .s11 .mb { position: absolute; top: 576px; width: 245px; text-align: center; }
  .s11 .mb h2 { margin: 0; font-size: 22px; line-height: 32px; font-weight: 700; color: var(--ink); }
  .s11 .mb .r { margin: 0; font-size: 17px; line-height: 26px; font-style: italic; color: var(--ink); }
  .s11 .mb p { margin: 3px 0 0; font-size: 17px; line-height: 23px; color: var(--ink); }
  html[lang="ar"] .s11 .mb .r { font-style: normal; color: var(--ink-3); }
  /* 12) الختام */
  .s12 .card { position: absolute; top: 249px; inset-inline-start: 76px; width: 1111px; height: 381px; border-radius: 24px; background: #fff; box-shadow: 0 0 40px rgb(60 120 255 / .16); }
  .s12 .ph { top: 129px; inset-inline-start: 140px; width: 348px; height: 542px; border-radius: 24px; }
  .s12 .ttl { top: 146px; inset-inline-start: 536px; font-size: 64px; line-height: 70px; }
  html[lang="ar"] .s12 .ttl { font-size: 62px; line-height: 74px; top: 140px; }
  .s12 .lead { top: 298px; inset-inline-start: 536px; width: 600px; line-height: 25.7px; font-size: 20.5px; }
  .s12 .ct { position: absolute; display: flex; align-items: center; gap: 17px; font-size: 18.5px; color: var(--ink); white-space: nowrap; }
  .s12 .ct .sq { position: static; flex: none; width: 50px; height: 50px; border-radius: 8px; box-shadow: 0 8px 16px rgb(4 65 200 / .18); }
  .s12 .ct .sq svg { width: 32px; height: 32px; }"""

ICONS = {
    'bars': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="3" y="4" width="3.4" height="16"/><rect x="8.2" y="8" width="3.4" height="12"/><rect x="13.4" y="11.5" width="3.4" height="8.5"/><rect x="18.6" y="14.5" width="3.4" height="5.5"/></svg>',
    'laptop': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.5 5h15a1 1 0 0 1 1 1v10h-17V6a1 1 0 0 1 1-1zm1 1.8v7.4h13V6.8z"/><path d="M1.5 17.2h21v1.3a1 1 0 0 1-1 1h-19a1 1 0 0 1-1-1z"/></svg>',
    'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5"/></svg>',
    'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18L18 6M8 6h10v10"/></svg>',
    'search': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="M15.5 15.5L21 21"/></svg>',
    'pin': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.6A2.6 2.6 0 1 1 12 6.4a2.6 2.6 0 0 1 0 5.2z"/></svg>',
    'mail': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 6.5A1.5 1.5 0 0 1 4.5 5h15A1.5 1.5 0 0 1 21 6.5v.4l-9 5.6-9-5.6z"/><path d="M3 9.2l9 5.6 9-5.6v8.3a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 17.5z"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 4c-4.2 0-8 1.4-9.5 3.2-.5.6-.4 1.4.1 1.9l1.5 1.4c.5.5 1.3.5 1.8.1l1.6-1.2c.4-.3.6-.8.5-1.3l-.2-.9C9.4 6.7 10.7 6.5 12 6.5s2.6.2 4.2.7l-.2.9c-.1.5.1 1 .5 1.3l1.6 1.2c.5.4 1.3.4 1.8-.1l1.5-1.4c.5-.5.6-1.3.1-1.9C20 5.4 16.2 4 12 4z"/><path d="M6 12.5h12l1.5 6.5a1 1 0 0 1-1 1.2H5.5a1 1 0 0 1-1-1.2zM12 13.8a2.6 2.6 0 1 0 0 5.2 2.6 2.6 0 0 0 0-5.2z"/></svg>',
    'bulb': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-4.2 12.6c.7.6 1.2 1.4 1.2 2.4h6c0-1 .5-1.8 1.2-2.4A7 7 0 0 0 12 2zm-.9 13v-3.3L9.4 10l1-1 1.6 1.6 1.6-1.6 1 1-1.7 1.7V15z"/><path d="M9 18.2h6V20a2 2 0 0 1-2 2h-2a2 2 0 0 1-2-2z"/></svg>',
    'chat': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5c5.2 0 9.5 3.9 9.5 8.8S17.2 20 12 20c-1 0-2-.1-2.9-.4L4 22l1.2-4.6A8.5 8.5 0 0 1 2.5 11.3C2.5 6.4 6.8 2.5 12 2.5zM7.5 11.5c.4 2.3 2.2 3.9 4.5 3.9s4.1-1.6 4.5-3.9z"/></svg>',
    'chip': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 5h10a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zm2.5 4.5v5h5v-5z"/><path d="M8 2h1.6v3H8zm3.2 0h1.6v3h-1.6zm3.2 0H16v3h-1.6zM8 19h1.6v3H8zm3.2 0h1.6v3h-1.6zm3.2 0H16v3h-1.6zM2 8h3v1.6H2zm0 3.2h3v1.6H2zm0 3.2h3V16H2zM19 8h3v1.6h-3zm0 3.2h3v1.6h-3zm0 3.2h3V16h-3z"/></svg>',
    'plane': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.5 2.5L2.5 10.2l7.3 3 1.2 8.3z"/></svg>',
    'cloud': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 19a5 5 0 0 1-.6-10A6 6 0 0 1 17.6 8.4 5.3 5.3 0 0 1 17.5 19zm3.2-2.4h7.2a2.9 2.9 0 0 0 .2-5.8 3.6 3.6 0 0 0-7.1-.6A3.2 3.2 0 0 0 10.2 16.6z"/></svg>',
}
I = ICONS


def ttl(tok, cls='ttl'):
    return '<h1 class="%s">§%s§</h1>' % (cls, tok)


def bubble(cls, tok):
    return '<div class="bubble %s"><span class="sq ico">%s</span><p>§%s§</p></div>' % (cls, I['bars'], tok)


def chk(top, left, tok):
    return '<div class="chk" style="top:%dpx;inset-inline-start:%dpx"><i>%s</i><span>§%s§</span></div>' % (top, left, I['check'], tok)


def img(cls, name, alt, extra=''):
    return '<img class="photo %s" src="/templates/freeform/%s/assets/%s.jpg" alt="%s"%s>' % (cls, KEY, name, alt, extra)


S1 = ('\n    <svg class="logo" viewBox="0 0 75 82" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M14 3C32-1 60 4 70 11c6 4 5 44-3 60-6 10-40 13-56 8C2 76 0 60 1 40 2 22 4 6 14 3zM24 17c-6 2-8 10-8 22 0 13 2 24 6 25 11 3 29 1 33-5 5-9 6-36 2-40-7-5-26-5-33-2z"/></svg>'
      '\n    <p class="t logot">§LOGO§</p>'
      '\n    ' + img('flip hero', 'hero', 'رجل أعمال يبتسم ويحمل هاتفًا') +
      '\n    <h1 class="t big">§BIG§</h1>'
      '\n    <p class="t sub">§SUB§</p>'
      '\n    <div class="srch"><span class="mg">' + I['search'] + '</span><span class="q">§SRCH§</span><span class="go">§BTN§</span></div>'
      '\n    <p class="t p">§P1§</p>\n  ')

S2 = ('\n    ' + ttl('T2') +
      '\n    <p class="t lead">§L2§</p>'
      '\n    <svg class="blob flip" viewBox="0 0 1280 720" aria-hidden="true" style="top:0"><path fill="#0441C8" d="M0,478 C70,420 160,392 250,393 C420,395 520,520 527,720 L0,720 Z"/></svg>'
      '\n    <span class="wsq ico">' + I['bars'] + '</span>'
      '\n    <h2 class="t h bh">§BH2§</h2>'
      '\n    <p class="t p bp">§BP2§</p>'
      '\n    ' + img('flip ph1', 'meeting', 'فريق في اجتماع عمل') + '\n    ' + img('flip ph2', 'executive', 'مدير تنفيذي') +
      '\n    ' + bubble('b1', 'C21') + '\n    ' + bubble('b2', 'C22') + '\n  ')

S3 = ('\n    ' + ttl('T3') +
      '\n    <p class="t lead">§L3§</p>'
      '\n    ' + img('flip man', 'vision-man', 'رجل أعمال مبتسم') +
      '\n    <span class="line"></span><span class="c1 ico">' + I['bars'] + '</span><span class="c2 ico">' + I['laptop'] + '</span>'
      '\n    <div class="card cv"><h2>§VH§</h2><p>§VP§</p></div>'
      '\n    <div class="card cm"><h2>§MH§</h2><p>§MP§</p></div>\n  ')


def callout(i, num_style, lab_style, color):
    return ('<p class="cn" id="pv%d" style="%s;color:%s">§PV%d§</p><p class="cl" style="%s">§PL%d§</p>'
            % (i, num_style, color, i, lab_style, i))


S4 = ('\n    ' + ttl('T4') +
      '\n    <p class="t lead">§L4§</p>'
      '\n    <h2 class="t eh">§EH4§</h2>'
      '\n    ' + chk(483, 73, 'K41') + chk(546, 73, 'K42') + chk(608, 73, 'K43') +
      '\n    <svg class="pie" id="pie" viewBox="0 0 1280 720" aria-hidden="true"></svg>'
      '\n    ' + callout(1, 'top:221px;inset-inline-end:528px;text-align:end', 'top:269px;inset-inline-end:527px;text-align:end', '#1269CE') +
      callout(2, 'top:203px;inset-inline-start:966px', 'top:248px;inset-inline-start:966px', '#1A8AD6') +
      callout(3, 'top:327px;inset-inline-end:553px;text-align:end', 'top:376px;inset-inline-end:552px;text-align:end', '#0B48C0') +
      callout(4, 'top:285px;inset-inline-start:1088px', 'top:330px;inset-inline-start:1088px', '#22A0DC') +
      '\n    <ul class="lg"><li><i style="background:#0B48C0"></i>§D1§</li><li><i style="background:#EDEDED"></i>§D2§</li><li><i style="background:#BCBCBC"></i>§D3§</li><li><i style="background:#D9D9D9"></i>§D4§</li></ul>\n  ')

S5 = ('\n    ' + ttl('T5') +
      '\n    <p class="t lead">§L5§</p>'
      '\n    ' + img('flip man', 'problem-man', 'رجل أعمال مبتسم مكتوف اليدين') +
      '\n    ' + bubble('b1', 'C5') +
      '\n    <div class="top"></div>'
      '\n    <p class="t no w" style="top:96px;inset-inline-start:725px"><bdi dir="ltr">01.</bdi></p><h2 class="t hh w" style="top:146px;inset-inline-start:725px">§H51§</h2><p class="t pp w" style="top:191px;inset-inline-start:725px">§P51§</p>'
      '\n    <p class="t no" style="top:308px;inset-inline-start:764px"><bdi dir="ltr">02.</bdi></p><h2 class="t hh" style="top:359px;inset-inline-start:764px">§H52§</h2><p class="t pp" style="top:403px;inset-inline-start:764px">§P52§</p>'
      '\n    <p class="t no" style="top:488px;inset-inline-start:764px"><bdi dir="ltr">03.</bdi></p><h2 class="t hh" style="top:539px;inset-inline-start:764px">§H53§</h2><p class="t pp" style="top:583px;inset-inline-start:764px">§P53§</p>\n  ')


def k6(n):
    return '<div class="card k%d"><p class="a">§A6%d§</p><h2>§H6%d§</h2><hr><p>§P6%d§</p></div>' % (n, n, n, n)


S6 = ('\n    ' + ttl('T6') +
      '\n    <p class="t lead">§L6§</p>'
      '\n    ' + img('ph', 'solution-team', 'فريق عمل حول طاولة اجتماعات') +
      '\n    ' + k6(1) + k6(2) + k6(3) + '\n  ')


def s7col(n, x):
    return ('\n    ' + img('flip ph', 'service-%d' % n, 'صورة الخدمة %d' % n, ' style="inset-inline-start:%dpx"' % x) +
            '<div class="cd" style="inset-inline-start:%dpx"><h2>§H7%d§</h2><p>§P7%d§</p></div>' % (x, n, n) +
            '<span class="ar ico" style="inset-inline-start:%dpx"><span>%s</span></span>' % (x + 224, I['arrow']))


S7 = ('\n    ' + ttl('T7') +
      '\n    <p class="t lead">§L7§</p>' + s7col(1, 73) + s7col(2, 360) + s7col(3, 647) +
      '\n    <h2 class="t sv">§SV§</h2>'
      '\n    ' + ''.join(chk(351 + 51 * i, 947, 'S7%d' % (i + 1)) for i in range(5)) + '\n  ')


def s8col(n, x):
    return '<div class="col" style="inset-inline-start:%dpx"><p class="n">0%d</p><h2>§H8%d§</h2><p>§P8%d§</p></div>' % (x, n, n, n)


S8 = ('\n    ' + ttl('T8') +
      '\n    <p class="t lead">§L8§</p>'
      '\n    ' + s8col(1, 66) + s8col(2, 362) + s8col(3, 660) + s8col(4, 957) +
      '\n    <span class="vr" style="inset-inline-start:342px"></span><span class="vr" style="inset-inline-start:639px"></span><span class="vr" style="inset-inline-start:936px"></span>'
      '\n    <span class="br"></span><span class="dot" style="inset-inline-start:191px"></span><span class="dot" style="inset-inline-start:1083px"></span>\n  ')


def ms(cx, cy, grad, icon):
    return '<span class="ms ico" style="top:%dpx;inset-inline-start:%dpx;background:%s">%s</span>' % (cy - 62, cx - 62, grad, I[icon])


def s9it(n, x, y):
    return '<div class="t it" style="top:%dpx;inset-inline-start:%dpx"><h2>§H9%d§</h2><p>§P9%d§</p></div>' % (y, x, n, n)


S9 = ('\n    ' + ttl('T9') +
      '\n    <p class="t lead">§L9§</p>'
      '\n    <svg class="road flip" viewBox="0 0 1280 720" aria-hidden="true" style="top:0"><path fill="none" stroke="#D9D9D9" stroke-width="27" stroke-linecap="round" d="M330,617 H520 C560,617 565,652 603,652 C655,652 690,612 690,560 C690,512 648,498 648,445 C648,390 690,348 737,348 C790,348 800,390 820,404 C845,420 860,418 880,418 C935,418 968,385 968,330 C968,278 925,262 925,208 C925,152 965,113 1013,113 C1060,113 1068,146 1100,146 H1218"/></svg>'
      '\n    ' + ms(601, 560, 'linear-gradient(135deg,#0A49CD,#0636B8)', 'chat') + ms(737, 444, 'linear-gradient(135deg,#0E66D2,#0A4EC2)', 'chip') +
      ms(879, 330, 'linear-gradient(135deg,#1690DE,#0D77D3)', 'plane') + ms(1013, 207, 'linear-gradient(135deg,#22A8E2,#1B9CDC)', 'cloud') +
      '\n    ' + s9it(1, 646, 94) + s9it(2, 361, 368) + s9it(3, 992, 368) + s9it(4, 737, 574) +
      '\n    <p class="tag">§TAG9§</p>\n  ')


def yr(n, x, y):
    return '<div class="t yr" style="top:%dpx;inset-inline-start:%dpx"><h2>%d</h2><p>§Y%d§</p></div>' % (y, x, 2025 + n, n)


S10 = ('\n    ' + ttl('T10') +
       '\n    <p class="t lead">§L10§</p>'
       '\n    <span class="vl" style="top:317px;height:403px;inset-inline-start:313px"></span><span class="vl" style="top:110px;height:610px;inset-inline-start:822px"></span>'
       '\n    ' + ''.join('<span class="dt" style="top:%dpx;inset-inline-start:%dpx"></span>' % (y - 8, x - 8) for x, y in ((314, 317), (314, 521), (823, 110), (823, 316), (823, 521))) +
       '\n    ' + yr(1, 364, 297) + yr(2, 364, 502) + yr(3, 873, 91) + yr(4, 873, 297) + yr(5, 873, 502) + '\n  ')


def mb(n, x):
    return ('\n    ' + img('ph', 'team-%d' % n, 'صورة عضو الفريق %d' % n, ' style="inset-inline-start:%dpx"' % x) +
            '<div class="mb" style="inset-inline-start:%dpx"><h2>§N11%d§</h2><p class="r">§R11%d§</p><p>§P11%d§</p></div>' % (x - 12, n, n, n))


S11 = ('\n    ' + ttl('T11') +
       '\n    <p class="t lead">§L11§</p>'
       '\n    <svg class="blob flip" viewBox="0 0 1280 720" aria-hidden="true" style="top:0"><path fill="#0160CA" d="M160,545 C110,530 100,470 120,430 C150,370 230,330 330,312 C420,296 520,298 590,320 C640,338 650,380 660,420 C668,450 700,462 760,458 C800,455 840,440 870,430 L1060,352 C1110,330 1165,350 1173,400 C1180,450 1150,505 1080,535 C1000,560 900,556 800,552 L300,550 Z"/></svg>'
       + mb(1, 151) + mb(2, 395) + mb(3, 640) + mb(4, 885) + '\n  ')

S12 = ('\n    <div class="card"></div>'
       '\n    ' + img('ph', 'office', 'مكتب زجاجي حديث') +
       '\n    ' + ttl('T12') +
       '\n    <p class="t lead">§L12§</p>'
       '\n    <div class="ct" style="top:436px;inset-inline-start:536px"><span class="sq ico">' + I['pin'] + '</span><span>§ADDR§</span></div>'
       '<div class="ct" style="top:436px;inset-inline-start:876px"><span class="sq ico">' + I['mail'] + '</span><span>§MAIL§</span></div>'
       '<div class="ct" style="top:535px;inset-inline-start:536px"><span class="sq ico">' + I['phone'] + '</span><span>§TEL§</span></div>'
       '<div class="ct" style="top:535px;inset-inline-start:876px"><span class="sq ico">' + I['bulb'] + '</span><span>§WEB§</span></div>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

# ----- النصوص: جمل نموذجية تُركّب بالترتيب نفسه في اللغتين -----
EN_S = {'A': 'This is a sample text.', 'B': 'Insert your desired text here.', 'C': 'You can add sample text.', 'D': 'Insert your sample text here.',
        'E': 'Insert your text here.', 'F': 'You can add text.'}
AR_S = {'A': 'هذا نص توضيحي.', 'B': 'أضف النص المطلوب هنا.', 'C': 'يمكنك إضافة نص توضيحي.', 'D': 'أدرج نصك التوضيحي هنا.',
        'E': 'أدرج نصك هنا.', 'F': 'يمكنك إضافة نص.'}


def seq(lang, s, br=None):
    d = EN_S if lang == 'en' else AR_S
    parts = [d[c] for c in s]
    if br:  # br: مواضع فواصل الأسطر (بعد الجملة رقم n)
        out = ''
        for i, p in enumerate(parts):
            out += p + ('<br>' if (i + 1) in br else (' ' if i < len(parts) - 1 else ''))
        return out
    return ' '.join(parts)


def texts(lang):
    en = lang == 'en'
    L = lambda s, br=None: seq(lang, s, br)
    EDIT = 'Edit Text Here' if en else 'حرّر النص هنا'
    ADD = 'Add Text' if en else 'أضف نصًا'
    SL = '<span class="lt">SLIDE</span>' if en else '<span class="lt">شريحة</span>'

    def T(enb, arb, slide=True):
        if en:
            return '<b>%s</b>%s' % (enb, (' ' + SL) if slide else '')
        return ('%s <b>%s</b>' % (SL, arb)) if slide else '<b>%s</b>' % arb
    s = {
        'LOGO': 'YOUR COMPANY<br>LOGO HERE' if en else 'ضع شعار<br>شركتك هنا',
        'BIG': '<b>CORPORATE</b> <span class="ol">PRO</span>' if en else '<b>مؤسسي</b> <span class="ol">احترافي</span>',
        'SUB': 'PRESENTATION TEMPLATE' if en else 'قالب عرض تقديمي',
        'SRCH': EDIT, 'BTN': ADD,
        'P1': L('ABCD'),
        'T2': T('COMPANY<br>SNAPSHOT', 'لمحة<br>عن الشركة'),
        'L2': L('ABCDABC'),
        'BH2': EDIT, 'BP2': L('ABCE'),
        'C21': L('AB'), 'C22': L('AB'),
        'T3': T('VISION &amp; MISSION', 'الرؤية والرسالة'),
        'L3': L('ABCDCDAB', {4}),
        'VH': 'Vision' if en else 'الرؤية', 'MH': 'Mission' if en else 'الرسالة',
        'VP': L('ABCEC'), 'MP': L('ABCEC'),
        'T4': T('MARKET<br>OVERVIEW', 'نظرة عامة<br>على السوق'),
        'L4': L('ABCDF'),
        'EH4': 'Edit Your Text Here' if en else 'حرّر نصك هنا',
        'K41': L('AE'), 'K42': L('CE'), 'K43': L('AE'),
        'PV1': '10%', 'PV2': '10%', 'PV3': '25%', 'PV4': '55%',
        'D1': 'Data 1' if en else 'بيانات 1', 'D2': 'Data 2' if en else 'بيانات 2', 'D3': 'Data 3' if en else 'بيانات 3', 'D4': 'Data 4' if en else 'بيانات 4',
        'T5': T('PROBLEM<br>STATEMENT', 'بيان<br>المشكلة'),
        'L5': L('ABCDF'), 'C5': L('AB'),
        'T6': T('SOLUTION &amp;<br>VALUE PROPOSITION', 'الحل<br>والقيمة المقترحة', slide=False),
        'L6': L('ABCDABC'),
        'T7': T('PRODUCTS &amp; SERVICES', 'المنتجات والخدمات'),
        'L7': L('ABCDCDAB', {4}),
        'SV': 'Services' if en else 'الخدمات',
        'T8': T('HOW IT WORKS', 'آلية العمل'),
        'L8': L('ABCDCDAB', {4}),
        'T9': T('MILESTONES', 'المحطات'),
        'L9': L('ABCDCE'),
        'TAG9': 'Your Text Here' if en else 'نصك هنا',
        'T10': T('ROADMAP', 'خارطة الطريق'),
        'L10': L('ABCD'),
        'T11': T('OUR TEAM', 'فريقنا'),
        'L11': L('ABCDCDAB', {4}),
        'T12': T('CONCLUSION', 'الختام'),
        'L12': L('ABCDCDA'),
        'ADDR': '123 Anywhere St., Any City' if en else '<bdi dir="ltr">123</bdi> شارع أي مكان، أي مدينة',
        'MAIL': 'Enter email address here' if en else 'أدخل البريد الإلكتروني هنا',
        'TEL': '+1 (212) 123-4567' if en else '<bdi dir="ltr">+1 (212) 123-4567</bdi>',
        'WEB': 'Enter your website here' if en else 'أدخل موقعك الإلكتروني هنا',
    }
    for i in range(1, 5):
        s['PL%d' % i] = 'This is a sample text' if en else 'هذا نص توضيحي'
    for i in (1, 2, 3):
        s['H5%d' % i] = EDIT; s['P5%d' % i] = L('ABCE', {2})
        s['A6%d' % i] = ADD; s['H6%d' % i] = EDIT; s['P6%d' % i] = L('ABCD')
        s['H7%d' % i] = EDIT; s['P7%d' % i] = L('AEF')
    for i, c in enumerate(['A', 'C', 'E', 'A', 'C']):
        s['S7%d' % (i + 1)] = L(c)
    for i in range(1, 5):
        s['H8%d' % i] = EDIT; s['P8%d' % i] = L('ABCDFE')
        s['H9%d' % i] = EDIT; s['P9%d' % i] = L('AB')
        s['N11%d' % i] = EDIT; s['R11%d' % i] = ADD; s['P11%d' % i] = L('AB')
    for i in range(1, 6):
        s['Y%d' % i] = L('ABFD')
    return s


STR = {'ar': texts('ar'), 'en': texts('en')}

JSON_BLOCKS = {'chart-data': {
    'ar': {'labels': ['بيانات 1', 'بيانات 2', 'بيانات 3', 'بيانات 4'], 'values': [55, 25, 10, 10], 'unit': '%'},
    'en': {'labels': ['Data 1', 'Data 2', 'Data 3', 'Data 4'], 'values': [55, 25, 10, 10], 'unit': '%'},
}}

EXTRA_SCRIPT = """  // ----- دائري ثلاثي الأبعاد (الشريحة 4) من chart-data؛ الإحداثيات بالإنجليزية وتنعكس للعربية -----
  (function drawPie() {
    var svg = document.getElementById('pie'); if (!svg) return; svg.innerHTML = '';  // إفراغ أي رسم سابق محفوظ مع الصفحة
    var d = JSON.parse(document.getElementById('chart-data').textContent), vals = d.values, total = vals.reduce(function (a, b) { return a + b; }, 0);
    var NS = 'http://www.w3.org/2000/svg', cx = 930, cy = 472, rx = 213, ry = 100, dep = 50;
    function X(x) { return RTL ? 1280 - x : x; }
    function pt(a, dy) { var r = a * Math.PI / 180; return [X(cx + rx * Math.sin(r)), cy - ry * Math.cos(r) + (dy || 0)]; }
    var sw = RTL ? 0 : 1;
    function el(tag, at) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); svg.appendChild(e); return e; }
    // التدرّجات (تنعكس مع الاتجاه)
    var defs = el('defs', {});
    defs.innerHTML = '<linearGradient id="pgTop" gradientUnits="userSpaceOnUse" x1="' + X(820) + '" y1="560" x2="' + X(1120) + '" y2="390"><stop offset="0" stop-color="#0038C0"/><stop offset=".55" stop-color="#0A55CC"/><stop offset="1" stop-color="#2BAAE0"/></linearGradient>'
      + '<linearGradient id="pgSide" gradientUnits="userSpaceOnUse" x1="' + X(800) + '" y1="0" x2="' + X(1143) + '" y2="0"><stop offset="0" stop-color="#0838A8"/><stop offset="1" stop-color="#001640"/></linearGradient>'
      + '<linearGradient id="pgSideG" gradientUnits="userSpaceOnUse" x1="' + X(717) + '" y1="0" x2="' + X(810) + '" y2="0"><stop offset="0" stop-color="#C8C8C8"/><stop offset="1" stop-color="#B0B0B0"/></linearGradient>';
    var tops = ['url(#pgTop)', '#EFEFEF', '#BCBCBC', '#D9D9D9'], sides = ['url(#pgSide)', 'url(#pgSideG)', '#9C9C9C', '#B8B8B8'];
    var a = 0, segs = [];
    vals.forEach(function (v, i) { var a1 = a + v / total * 360; segs.push([a, a1]); a = a1; });
    // الجوانب (النصف الأمامي فقط)
    segs.forEach(function (s, i) {
      var s0 = Math.max(s[0], 90), s1 = Math.min(s[1], 270); if (s1 <= s0) return;
      var p0 = pt(s0), p1 = pt(s1), q1 = pt(s1, dep), q0 = pt(s0, dep);
      el('path', { d: 'M' + p0 + ' A' + rx + ',' + ry + ' 0 0 ' + sw + ' ' + p1 + ' L' + q1 + ' A' + rx + ',' + ry + ' 0 0 ' + (1 - sw) + ' ' + q0 + ' Z', fill: sides[i % 4] });
    });
    // الوجوه العليا
    segs.forEach(function (s, i) {
      var p0 = pt(s[0]), p1 = pt(s[1]), big = (s[1] - s[0]) > 180 ? 1 : 0;
      el('path', { d: 'M' + X(cx) + ',' + cy + ' L' + p0 + ' A' + rx + ',' + ry + ' 0 ' + big + ' ' + sw + ' ' + p1 + ' Z', fill: tops[i % 4], stroke: '#fff', 'stroke-width': 1.2, 'stroke-linejoin': 'round' });
    });
    // خطوط الإشارة: من مركز الشريحة عموديًا ثم أفقيًا إلى رقمها
    var ends = [[1075, 305], [740, 347], [770, 240], [952, 223]];  // ترتيب الشرائح: بيانات 1..4
    var ids = ['pv4', 'pv3', 'pv1', 'pv2'];
    segs.forEach(function (s, i) {
      var m = (s[0] + s[1]) / 2, r = m * Math.PI / 180, ax = cx + rx * 0.6 * Math.sin(r), ay = cy - ry * 0.6 * Math.cos(r), e = ends[i];
      if (!e) return;
      el('polyline', { points: X(ax) + ',' + ay + ' ' + X(ax) + ',' + e[1] + ' ' + X(e[0]) + ',' + e[1], fill: 'none', stroke: '#A6A6A6', 'stroke-width': 1.2, 'stroke-dasharray': '3 3' });
      var dir = e[0] > ax ? 1 : -1, hx = e[0];
      el('path', { d: 'M' + X(hx) + ',' + e[1] + ' L' + X(hx - dir * 7) + ',' + (e[1] - 4) + ' L' + X(hx - dir * 7) + ',' + (e[1] + 4) + ' Z', fill: '#A6A6A6' });
      var lab = document.getElementById(ids[i]); if (lab) lab.textContent = vals[i] + (d.unit || '');
    });
  })();
"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🏢',
    'name': 'العرض المؤسسي الاحترافي', 'nameEn': 'Corporate Pro',
    'description': 'اثنتا عشرة شريحة مؤسسية زرقاء: غلاف، لمحة، رؤية ورسالة، السوق، المشكلة والحل، الخدمات، المحطات، الفريق، الختام',
    'descriptionEn': 'Twelve blue corporate slides: cover, snapshot, vision, market, problem & solution, services, milestones, team, close',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'لمحة عن الشركة', 'titleEn': 'Company Snapshot'},
        {'title': 'الرؤية والرسالة', 'titleEn': 'Vision & Mission'},
        {'title': 'نظرة عامة على السوق (رسم دائري)', 'titleEn': 'Market Overview (pie chart)', 'needsData': True},
        {'title': 'بيان المشكلة', 'titleEn': 'Problem Statement'},
        {'title': 'الحل والقيمة المقترحة', 'titleEn': 'Solution & Value Proposition'},
        {'title': 'المنتجات والخدمات', 'titleEn': 'Products & Services'},
        {'title': 'آلية العمل', 'titleEn': 'How It Works'},
        {'title': 'المحطات الرئيسية', 'titleEn': 'Milestones'},
        {'title': 'خارطة الطريق', 'titleEn': 'Roadmap', 'needsData': True},
        {'title': 'فريقنا', 'titleEn': 'Our Team'},
        {'title': 'الختام وبيانات التواصل', 'titleEn': 'Conclusion & Contacts'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور وغيّر النصوص والأرقام فقط؛ قيم الدائري في كتلة chart-data (القيم والوحدة) وتُحدَّث النسب المعروضة منها تلقائيًا.',
}
