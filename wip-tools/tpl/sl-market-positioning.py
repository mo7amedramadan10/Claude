# -*- coding: utf-8 -*-
# نموذج «التموضع في السوق»: أربع عشرة شريحة بهوية زرقاء-خضراء: غلاف بأعمدة كبسولية متدرّجة، جدول أعمال متدرّج،
# ملخص تنفيذي ببطاقات، حجم السوق (الكلي/المتاح/الممكن)، ملف الجمهور، بيان المشكلة، الحل، المنافسون، عرض القيمة،
# خريطة التموضع، الرسائل الجوهرية، الدخول إلى السوق، الخلاصة، والختام.
KEY = 'sl-market-positioning'
TITLE = {'ar': 'التموضع في السوق', 'en': 'Market Positioning'}
COMMENT = 'نموذج «التموضع في السوق»: أعمدة كبسولية بتدرّج سماوي-أخضر، عناوين زرقاء غامقة مع كلمة «شريحة» خفيفة، بطاقات بيضاء بحدود متدرّجة وظل ناعم. الأشكال غير المتماثلة رسم SVG بإحداثيات الإطار يُعكس في العربية.'
VARS = ('--ink: #111111; --ink-2: #3F3F3F; --accent: #087BA7; --bg: #FFFFFF; --navy: #087BA7; --deep: #075D7E; --cyan: #05B2DC; '
        '--mint: #42DC93; --leaf: #57A773; --forest: #177044; --night: #2B3046; --gl: #D6D6D6; --sky: #B4E4F5; --co: #5CA678; '
        '--grad: linear-gradient(#08B1DE, #42DC93); --to: to right; --tr: to top right; --sx: 1;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  /* اتجاه التدرّجات والظلال ينعكس في العربية */
  html[dir="rtl"] { --to: to left; --tr: to top left; --sx: -1; }
  html[lang="ar"] .frame * { letter-spacing: 0 !important; }
  .frame p, .frame h1, .frame h2, .frame h3, .frame ul { margin: 0; }
  .abs { position: absolute; }
  .co { position: absolute; top: 109px; inset-inline-start: 111px; font-size: 13px; line-height: 18px; letter-spacing: 3.5px; color: var(--co); }
  html[lang="ar"] .co { font-size: 15px; font-weight: 500; top: 106px; }
  .ttl { position: absolute; top: 139px; inset-inline-start: 113px; font-size: 45px; line-height: 57px; font-weight: 700; color: var(--navy); letter-spacing: -0.6px; white-space: nowrap; }
  .ttl .lt { font-weight: 400; }
  html[lang="ar"] .ttl { font-size: 46px; line-height: 60px; top: 136px; font-weight: 800; }
  html[lang="ar"] .ttl .lt { font-weight: 300; }
  .tx { font-size: 20px; line-height: 25.5px; color: var(--ink); }
  html[lang="ar"] .tx { font-size: 20px; line-height: 28px; }
  /* أحجام عناوين الشرائح كما في الأصل */
  .s2 .ttl { font-size: 52px; } .s4 .ttl, .s10 .ttl { font-size: 47.5px; } .s7 .ttl, .s12 .ttl { font-size: 46px; }
  html[lang="ar"] .s2 .ttl { font-size: 50px; }
  .hd { font-size: 25px; line-height: 32px; font-weight: 700; color: var(--navy); letter-spacing: -0.3px; }
  html[lang="ar"] .hd { font-size: 26px; font-weight: 800; }
  .wt { color: #fff !important; }
  /* الكبسولات الزخرفية: pl متدرّجة، op رمادية مفرغة، os سماوية مفرغة؛ fd تتلاشى لأسفل وfu لأعلى */
  .pl, .op, .os, .dt, .mk { position: absolute; width: 76px; border-radius: 38px; }
  .pl { background: var(--grad); }
  .op { border: 3px solid #D3D3D3; }
  .os { border: 3px solid var(--sky); }
  .fd { -webkit-mask-image: linear-gradient(#000 35%, transparent); mask-image: linear-gradient(#000 35%, transparent); }
  .fu { -webkit-mask-image: linear-gradient(transparent, #000 60%); mask-image: linear-gradient(transparent, #000 60%); }
  .dt { border-radius: 50%; }
  .dt.c { background: #05B0DB; } .dt.g { background: #41DB92; }
  .mk { width: 26px; height: 52px; border-radius: 13px; background: var(--grad); }
  .mk.h { width: 53px; height: 26px; background: linear-gradient(var(--to), #42DC93, #08B1DE); }
  .layer { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }
  html[dir="rtl"] .mir { transform: scaleX(-1); }
  /* البطاقة البيضاء بحد متدرّج وظل ناعم */
  .card { position: absolute; border: 3px solid transparent; border-radius: 26px;
    background: linear-gradient(#fff, #fff) padding-box, linear-gradient(var(--tr), #DDF2F6 0%, #A9ECD0 35%, #A6EBCF 70%, #8CD8F6 100%) border-box;
    box-shadow: calc(var(--sx) * -12px) 18px 22px rgb(0 0 0 / .12); }
  .ring { position: absolute; border-radius: 50%; background: linear-gradient(calc(var(--sx) * 225deg), #74CFF8 0%, #8CE6BE 28%, #A9EDD2 55%, #E4F8F0 100%); display: grid; place-items: center; }
  .ring .in { width: 76%; height: 76%; border-radius: 50%; background: #fff; display: grid; place-items: center; color: var(--navy); }
  .ring svg { width: 48%; height: 48%; }
  .ico { display: block; }
  .chk { width: 28px; height: 28px; color: var(--leaf); }

  /* 1: الغلاف */
  .s1 .big { position: absolute; top: 222px; inset-inline-start: 116px; font-size: 59px; line-height: 71px; font-weight: 700; color: var(--navy); letter-spacing: -0.8px; }
  html[lang="ar"] .s1 .big { font-size: 66px; line-height: 80px; top: 196px; font-weight: 800; }
  .s1 .sub, .s14 .sub { position: absolute; top: 380px; inset-inline-start: 117px; font-size: 30px; line-height: 40px; letter-spacing: 2.4px; color: #585858; }
  html[lang="ar"] .s1 .sub { font-size: 32px; top: 372px; }
  .logo { position: absolute; top: 541px; inset-inline-start: 110px; display: flex; align-items: center; gap: 33px; }
  .logo svg { width: 58px; height: 64px; color: #0DB0DC; flex: none; }
  .logo p { font-size: 14px; line-height: 20px; letter-spacing: 3.2px; color: #222; }
  html[lang="ar"] .logo p { font-size: 16px; line-height: 23px; }

  /* 2: جدول الأعمال */
  .s2 .ln { position: absolute; width: 1.5px; background: linear-gradient(#9FD9EE, rgb(159 217 238 / .15)); }
  .s2 .num { position: absolute; font-size: 29px; line-height: 36px; font-weight: 300; color: #0FB4E2; }
  .s2 .hd { position: absolute; width: 190px; }
  .s2 .tx { position: absolute; width: 190px; }

  /* 3: الملخص التنفيذي */
  .s3 .tx.intro, .s11 .tx.intro { position: absolute; top: 229px; inset-inline-start: 114px; width: 490px; }
  .s3 .card { top: 330px; width: 324px; height: 229px; }
  .s3 .pct { position: absolute; font-size: 50px; line-height: 60px; font-weight: 700; color: var(--leaf); letter-spacing: -1px; }
  .s3 .hd, .s3 .tx { position: absolute; width: 260px; }

  /* 4: حجم السوق */
  .s4 .disc { position: absolute; }
  .s4 .tam { top: 224px; inset-inline-start: 111px; width: 211px; height: 422px; background: var(--navy); border-start-start-radius: 211px; border-end-start-radius: 211px; }
  .s4 .sam { top: 339px; inset-inline-start: 168px; width: 154px; height: 307px; background: #0AAFD8; border-start-start-radius: 154px; border-end-start-radius: 154px; box-shadow: calc(var(--sx) * -4px) -2px 8px rgb(0 0 0 / .18); }
  .s4 .som { top: 464px; inset-inline-start: 231px; width: 91px; height: 182px; background: #9DC9B0; border-start-start-radius: 91px; border-end-start-radius: 91px; box-shadow: calc(var(--sx) * -4px) -2px 8px rgb(0 0 0 / .18); }
  .s4 .lb { position: absolute; width: 90px; text-align: end; font-size: 22px; line-height: 30px; font-weight: 700; color: #fff; }
  .s4 .tbl { position: absolute; top: 224px; inset-inline-start: 322px; width: 862px; height: 422px; border-start-end-radius: 30px; border-end-end-radius: 30px; overflow: hidden; }
  .s4 .row { position: absolute; inset-inline-start: 0; width: 100%; }
  .s4 .r1 { top: 0; height: 115px; background: linear-gradient(var(--to), #BEEBFE, #CFEDF8 35%, #E7F0F5 65%, #F2F2F2); }
  .s4 .r2 { top: 115px; height: 125px; background: linear-gradient(var(--to), #81D8F6, #A7DFF6 35%, #DAEBF3 65%, #F2F2F2); }
  .s4 .r3 { top: 240px; height: 182px; background: linear-gradient(var(--to), #BBDCC7, #CCE3D3 35%, #E5EBE7 65%, #F2F2F2); }
  .s4 .cl { position: absolute; width: 240px; font-size: 17.5px; line-height: 23px; }
  html[lang="ar"] .s4 .cl { font-size: 18px; line-height: 25px; }
  .s4 .dv { position: absolute; width: 1.5px; height: 76px; background: #7FD0EE; }
  .s4 .dv.g { background: #9EC6B1; }

  /* 5: ملف الجمهور المستهدف */
  .s5 .pc { position: absolute; top: 229px; inset-inline-start: 114px; width: 224px; height: 418px; background: var(--navy); border-end-start-radius: 36px; border-end-end-radius: 36px; overflow: hidden; }
  .s5 .pc::before { content: ""; position: absolute; inset: 0 0 auto; height: 57px; background: var(--deep); }
  .s5 .av { position: absolute; top: 245px; inset-inline-start: 125px; width: 82px; height: 82px; border-radius: 50%; background: #3EC1F3; overflow: hidden; color: #fff; }
  .s5 .av svg { width: 82px; height: 82px; }
  .s5 .nm { position: absolute; top: 343px; inset-inline-start: 134px; font-size: 22px; line-height: 29px; font-weight: 700; color: #fff; }
  .s5 .bar { position: absolute; height: 3px; background: #05B2DC; }
  .s5 .pc-t { position: absolute; top: 461px; inset-inline-start: 133px; width: 190px; font-size: 18px; line-height: 22.5px; color: #fff; }
  .s5 .hb { position: absolute; top: 229px; inset-inline-start: 345px; width: 597px; height: 113px; background: var(--deep); border-start-end-radius: 36px; }
  .s5 .hb-t { position: absolute; top: 258px; inset-inline-start: 371px; width: 540px; font-size: 17.5px; line-height: 23.5px; color: #fff; }
  .s5 .col { position: absolute; top: 342px; width: 299px; height: 300px; }
  .s5 .ca { inset-inline-start: 345px; background: linear-gradient(#C1ECFC, #E4F7FE 50%, #fff); }
  .s5 .cb { inset-inline-start: 643px; background: linear-gradient(#8EE5FB, #D4F4FF 50%, #fff); }
  .s5 .h20 { position: absolute; font-size: 20px; line-height: 27px; font-weight: 700; color: var(--navy); }
  html[lang="ar"] .s5 .h20 { font-size: 21px; font-weight: 800; }
  .s5 .t17 { position: absolute; width: 240px; font-size: 17.5px; line-height: 23.5px; color: var(--ink); }
  .s5 ul { position: absolute; width: 230px; padding: 0; list-style: none; font-size: 17.5px; line-height: 23.5px; color: var(--ink); }
  .s5 li { position: relative; padding-inline-start: 20px; margin-bottom: 10px; }
  .s5 li::before { content: ""; position: absolute; top: 10px; inset-inline-start: 2px; width: 5px; height: 5px; border-radius: 50%; background: var(--ink); }
  .s5 .rp { position: absolute; top: 229px; inset-inline-start: 953px; width: 287px; height: 410px; border-start-start-radius: 36px; border-start-end-radius: 36px; background: linear-gradient(#D6D6D6, #EFEFEF 55%, #fff); }
  .s5 .tg { position: absolute; height: 38px; border-radius: 19px; font-size: 18px; line-height: 38px; color: #fff; padding-inline-start: 15px; white-space: nowrap; }

  /* 6: بيان المشكلة */
  .s6 .ttl, .s9 .ttl, .s13 .ttl { white-space: normal; }
  .s6 .side { position: absolute; inset-inline-start: 118px; width: 200px; }
  .s6 .h24, .s10 .h24, .s12 .h24 { font-size: 24.5px; line-height: 32px; font-weight: 700; color: var(--navy); letter-spacing: -0.3px; }
  html[lang="ar"] .s6 .h24, html[lang="ar"] .s10 .h24, html[lang="ar"] .s12 .h24 { font-weight: 800; }
  .s6 .tx, .s10 .tx, .s12 .side .tx { margin-top: 15px; }
  .s6 .sep, .s10 .sep, .s12 .sep { position: absolute; height: 1px; background: #D9D9D9; }
  .s6 .qt { position: absolute; top: 288px; inset-inline-start: 632px; width: 530px; font-size: 30px; line-height: 39px; font-weight: 300; color: #fff; }
  html[lang="ar"] .s6 .qt { font-size: 31px; line-height: 44px; font-weight: 400; }

  /* 7: حلّنا */
  .s7 .pn { position: absolute; }
  .s7 .pn .tx { font-size: 18.5px; line-height: 23.5px; }
  html[lang="ar"] .s7 .pn .tx { font-size: 19px; line-height: 27px; }
  .s7 .h26 { font-size: 26px; line-height: 34px; font-weight: 700; letter-spacing: -0.3px; }
  html[lang="ar"] .s7 .h26 { font-weight: 800; }
  .s7 ul { padding: 0; list-style: none; margin-top: 26px; }
  .s7 li { position: relative; padding-inline-start: 30px; margin-bottom: 10px; }
  .s7 li::before { content: ""; position: absolute; top: 11px; inset-inline-start: 3px; width: 5px; height: 5px; border-radius: 50%; background: var(--ink); }
  .s7 .st { position: absolute; top: 404px; width: 150px; }
  .s7 .st b { display: block; margin-top: 18px; font-size: 24px; line-height: 32px; font-weight: 700; color: var(--leaf); }
  .s7 .st p { margin-top: 10px; font-size: 15px; line-height: 19px; color: var(--ink); }
  html[lang="ar"] .s7 .st p { font-size: 16px; line-height: 21px; }

  /* 8: المنافسون */
  .s8 .grid { position: absolute; top: 224px; inset-inline-start: 113px; display: grid; grid-template-columns: 261px repeat(5, 168px); grid-auto-rows: 72px; }
  .s8 .grid > div { display: flex; align-items: center; justify-content: center; }
  .s8 .hcell { height: 67px; font-size: 20px; font-weight: 700; color: #fff; letter-spacing: .2px; }
  html[lang="ar"] .s8 .hcell { font-size: 21px; font-weight: 800; }
  .s8 .h0 { background: linear-gradient(#18B6D8, #42DC93); } .s8 .hn { background: var(--navy); } .s8 .hc { background: #05B2DC; }
  .s8 .grid > .lbl { justify-content: flex-start; padding-inline-start: 4px; padding-bottom: 6px; font-size: 17.5px; color: var(--ink); }
  .s8 .z { background: #F2F2F2; }
  .s8 .grid .ck svg { width: 30px; height: 30px; color: var(--leaf); }

  /* 9: عرض القيمة الفريد */
  .s9 .intro { top: 279px; }
  .s13 .intro { top: 266px; }
  .s9 .intro, .s13 .intro { position: absolute; inset-inline-start: 114px; width: 345px; }
  .s9 .trk { position: absolute; width: 26px; border-radius: 13px; background: #C1EBFB; }
  .s9 .it { position: absolute; width: 230px; }
  .s9 .it .tx { margin-top: 21px; }
  .s9 .blk { position: absolute; top: 449px; inset-inline-start: 731px; width: 549px; height: 271px; background: var(--navy); border-start-start-radius: 100px; }
  .s9 .kv { position: absolute; top: 508px; width: 200px; }
  .s9 .kv b { display: block; font-size: 33px; line-height: 44px; font-weight: 700; color: #5BDBFE; }
  .s9 .kv p { margin-top: 18px; }

  /* 10: خريطة التموضع */
  .s10 .blk { position: absolute; top: 231px; inset-inline-start: 0; width: 406px; height: 489px; background: var(--navy); border-start-start-radius: 88px; border-start-end-radius: 22px; }
  .s10 .side, .s12 .side { position: absolute; width: 210px; }
  .s10 .al { position: absolute; font-size: 15px; line-height: 20px; color: var(--ink); white-space: nowrap; }
  .s10 .bub { position: absolute; border-radius: 50%; display: grid; place-items: center; color: #fff; font-weight: 400; }

  /* 11: الرسائل الجوهرية */
  .s11 .cr { position: absolute; width: 268px; height: 268px; border-radius: 50%; }
  .s11 .cr.o { border: 3px solid #D9D9D9; }
  .s11 .cr .ct { position: absolute; top: 63px; inset-inline-start: 50px; width: 190px; }
  .s11 .cr .hd { color: #fff; font-size: 26px; }
  .s11 .cr .tx { color: #fff; margin-top: 21px; }

  /* 12: الدخول إلى السوق */
  .s12 .card { width: 262px; }
  .s12 .ct { position: absolute; width: 215px; }
  .s12 .ct .tx { margin-top: 10px; }
  .s12 .blk { position: absolute; top: 231px; inset-inline-start: 874px; width: 406px; height: 489px; background: var(--navy); border-start-start-radius: 96px; border-start-end-radius: 26px; }
  .s12 .side .h24 { color: #fff; }
  .s12 .side .tx { color: #fff; }

  /* 13: الخلاصة */
  .s13 .card { width: 324px; height: 230px; }
  .s13 .ct { position: absolute; width: 240px; }
  .s13 .ct .tx { margin-top: 20px; }

  /* 14: الختام */
  .s14 .ty { position: absolute; top: 140px; inset-inline-start: 113px; font-size: 56px; line-height: 70px; font-weight: 700; color: var(--navy); letter-spacing: -0.6px; }
  .s14 .cw { position: absolute; top: 212px; inset-inline-start: 113px; font-size: 57px; line-height: 70px; font-weight: 400; color: var(--leaf); letter-spacing: -0.4px; }
  html[lang="ar"] .s14 .ty { font-weight: 800; top: 134px; }
  html[lang="ar"] .s14 .cw { top: 210px; }
  .s14 .intro { position: absolute; top: 304px; inset-inline-start: 114px; width: 290px; }
  .s14 .cn { position: absolute; inset-inline-start: 786px; width: 300px; }
  .s14 .cn svg { position: absolute; top: 0; inset-inline-start: 0; width: 36px; height: 36px; color: var(--navy); }
  .s14 .cn b { display: block; padding-inline-start: 69px; font-size: 20px; line-height: 27px; font-weight: 700; color: var(--navy); }
  .s14 .cn p { padding-inline-start: 69px; margin-top: 9px; font-size: 18px; line-height: 24px; color: #3F3F3F; }
  html[lang="ar"] .s14 .cn b { font-size: 21px; font-weight: 800; }
  .s14 .cs { position: absolute; inset-inline-start: 785px; width: 197px; height: 1px; background: #5DA3A9; }"""

# ---------- أيقونات (24×24، currentColor) ----------
I = {
    'logo': ('<svg viewBox="0 0 58 64" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M13 4C27 1 43 3 54 8c4 15 4 31 0 47-14 6-31 8-47 5C2 45 1 27 4 11zM16 17c-2 10-2 21 0 31 11 2 22 1 32-2 2-10 2-20 0-29-10-3-22-3-32 0z"/>'
             '<path d="M2 25 18 13M40 51l17-12" stroke="#fff" stroke-width="3.2"/></svg>'),
    'user': '<svg viewBox="0 0 82 82" fill="currentColor" aria-hidden="true"><circle cx="41" cy="35" r="15"/><path d="M12 84c0-17 13-28 29-28s29 11 29 28z"/></svg>',
    'check': '<svg class="ico chk" viewBox="0 0 28 28" aria-hidden="true"><circle cx="14" cy="14" r="13.5" fill="currentColor"/><path d="M8 14.5l4 4 8-9" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'tick': '<svg viewBox="0 0 30 30" aria-hidden="true"><path d="M4 16l7 7L26 8" fill="none" stroke="currentColor" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'bars': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="2" y="15" width="4" height="7"/><rect x="7.5" y="11" width="4" height="11"/><rect x="13" y="6.5" width="4" height="15.5"/><rect x="18.5" y="2" width="4" height="20"/></svg>',
    'pie': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M11 2.6A9.6 9.6 0 1 0 21.4 13H11z"/><path d="M12.6 1v10.4H23A10.4 10.4 0 0 0 12.6 1z"/><path d="M12.6 12.9h9.8a9.6 9.6 0 0 1-2.6 6.4z"/></svg>',
    'growth': ('<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="currentColor"><circle cx="5" cy="3.3" r="1.6"/><circle cx="10" cy="3.3" r="1.6"/><circle cx="15" cy="3.3" r="1.6"/>'
               '<path d="M3.2 5.5h3.6l.8 5.5H6v4H4v-4H2.4zM8.2 5.5h3.6l.6 5.5h-1.4v4h-2v-4H7.6zM13.2 5.5h3.6l.6 5h-1.4v3h-2v-3h-1.4z"/></g>'
               '<path d="M2.5 21.5l6-6 3.5 3 8.5-8.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M17 9.5h4.5V14z" fill="currentColor"/></svg>'),
    'inbox': ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 11h6l1.5 3h5L16 11h6v11H2z"/><path d="M3.6 9.4 5 5.6h4.2v1.6H6.1L5.3 9.4z"/>'
              '<circle cx="17" cy="5.6" r="5"/><path d="M14.5 5.7l1.8 1.8 3.4-3.6" fill="none" stroke="#fff" stroke-width="1.6"/></svg>'),
    'idea': ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 1.2a4 4 0 0 0-2.4 7.2v1.2h4.8V8.4A4 4 0 0 0 12 1.2zm0 1.4a2.6 2.6 0 0 1 1.6 4.7l-.4.3v.6h-2.4v-.6l-.4-.3A2.6 2.6 0 0 1 12 2.6z"/>'
             '<path d="M10 10.4h4v1.2h-4z"/><path d="M12.4 3.4 10.9 5.9h1.3l-.6 2 1.6-2.6h-1.3z"/><circle cx="12" cy="14.2" r="2.2"/><circle cx="5.4" cy="15.6" r="1.9"/><circle cx="18.6" cy="15.6" r="1.9"/>'
             '<path d="M7.6 22c0-3 2-4.8 4.4-4.8s4.4 1.8 4.4 4.8z"/><path d="M1.5 22c0-2.6 1.6-4 3.9-4 1 0 1.8.3 2.5.8a6 6 0 0 0-1.3 3.2z"/><path d="M22.5 22c0-2.6-1.6-4-3.9-4-1 0-1.8.3-2.5.8a6 6 0 0 1 1.3 3.2z"/></svg>'),
    'mail': ('<svg viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" aria-hidden="true"><path d="M3 15 18 4l15 11v17H3z"/><path d="M3 15l15 11 15-11"/><path d="M3 32l11-9M33 32l-11-9"/>'
             '<path d="M9 19V8h18v11" fill="#fff"/><path d="M12.5 12h11M12.5 15.5h11" stroke-width="2"/></svg>'),
    'phone': ('<svg viewBox="0 0 36 36" aria-hidden="true"><path fill="currentColor" d="M9.6 4.6l4 5.4c.6.8.5 1.9-.3 2.6l-2 1.6c1.6 3.6 4.4 6.6 8 8.4l1.7-1.9c.7-.8 1.8-.9 2.6-.3l5.3 4c.8.6 1 1.8.3 2.6l-2.6 3c-1 1.1-2.6 1.5-4 1C13.7 28.3 7.6 22 4.8 13.1c-.5-1.4 0-3 1.1-4L8.4 5c.4-.6.8-.7 1.2-.4z"/>'
              '<g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M21 9.5a6 6 0 0 1 5.5 5.5"/><path d="M21.5 5a10.5 10.5 0 0 1 9.5 9.5"/><path d="M22 1a14.5 14.5 0 0 1 13 13"/></g></svg>'),
    'globe': ('<svg viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><circle cx="18" cy="18" r="14.5"/><ellipse cx="18" cy="18" rx="6.5" ry="14.5"/>'
              '<path d="M3.5 18h29M6 10.5h24M6 25.5h24"/></svg>'),
}


def pill(x, y, h, k='pl', w=76, cls=''):
    """كبسولة زخرفية بإحداثيات الإطار (x من جهة البداية)."""
    return '<div class="%s%s" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"></div>' % (k, (' ' + cls) if cls else '', y, x, w, h)


def dot(cx, cy, d, c):
    return '<div class="dt %s" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"></div>' % (c, cy - d // 2, cx - d // 2, d, d)


def at(x, y, w=None):
    return 'top:%gpx;inset-inline-start:%gpx%s' % (y, x, (';width:%gpx' % w) if w else '')


HEAD = '<p class="co">§CO§</p>'


def ttl(tok):
    return HEAD + '<h1 class="ttl">§%s§</h1>' % tok


# ---------- 1: الغلاف ----------
s1 = (''.join(pill(*a, k='op') for a in [(596, -100, 251), (694, -100, 357), (986, -100, 217), (1084, -100, 417), (1182, -100, 228), (791, 515, 300), (889, 606, 200)])
      + ''.join(pill(*a) for a in [(596, 180, 332), (694, 270, 372), (791, 130, 371), (889, 179, 408), (986, 130, 371), (1084, 330, 470), (1182, 142, 408)])
      + dot(633, 552, 44, 'c') + dot(633, 619, 60, 'c') + dot(926, 67, 44, 'c') + dot(926, 134, 60, 'c')
      + dot(1024, 554, 60, 'g') + dot(1024, 621, 44, 'g') + dot(1219, 593, 44, 'g') + dot(1219, 659, 60, 'g')
      + '<h1 class="big">§CV1§<br>§CV2§</h1><p class="sub">§CVS§</p>'
      + '<div class="logo">' + I['logo'] + '<p>§LG1§<br>§LG2§</p></div>')

# ---------- 2: جدول الأعمال ----------
s2 = ttl('T2')
for i, (x, m) in enumerate([(97, 388), (325, 344), (553, 286), (778, 208), (1005, 133)], 1):
    s2 += ('<div class="ln" style="top:%dpx;inset-inline-start:%gpx;height:%dpx"></div>' % (m + 52, x + 12.25, 640 - m - 52)
           + '<div class="mk" style="%s"></div>' % at(x, m)
           + '<p class="num" style="%s">0%d</p>' % (at(x + 36, m + 7), i)
           + '<h2 class="hd" style="%s">§AGH§</h2>' % at(x + 36, m + 65)
           + '<p class="tx" style="%s">§AGT§</p>' % at(x + 36, m + 149 + [0, 3, 4, 1, 8][i - 1]))

# ---------- 3: الملخص التنفيذي ----------
s3 = (pill(1069, -160, 368) + pill(1069, 227, 200, 'os', cls='fd') + pill(1167, -100, 363, 'os', cls='fu') + pill(1167, 285, 373)
      + ttl('T3') + '<p class="tx intro">§INTRO§</p>')
for x, mk in [(113, 368), (470, 413), (826, 361)]:
    s3 += '<div class="card" style="inset-inline-start:%dpx"></div><div class="mk" style="%s"></div>' % (x, at(x + 311, mk))
s3 += ('<p class="pct" style="%s"><bdi dir="ltr">97%%</bdi></p><p class="tx" style="%s">§S3T1§</p>' % (at(140, 380, 220), at(140, 474, 220))
       + ''.join('<h2 class="hd" style="%s">§AGH§</h2><p class="tx" style="%s">§S3T2§</p>' % (at(x, 377), at(x, 474)) for x in (501, 855)))

# ---------- 4: حجم السوق ----------
s4 = (pill(117, 380, 217, 'os', cls='fu') + pill(19, 286, 255) + pill(19, 561, 200, 'os', cls='fd') + pill(117, 619, 180)
      + ttl('T4')
      + '<div class="tbl"><div class="row r1"></div><div class="row r2"></div><div class="row r3"></div></div>'
      + '<div class="disc tam"></div><div class="disc sam"></div><div class="disc som"></div>'
      + '<p class="lb" style="%s">§TAM§</p><p class="lb" style="%s">§SAM§</p><p class="lb" style="%s">§SOM§</p>' % (at(220, 268), at(220, 395), at(220, 533)))
for cy, dy, g in [(280, 243, ''), (399, 363, ''), (549, 513, ' g')]:
    s4 += ''.join('<p class="tx cl" style="%s">§CELL§</p>' % at(x, cy - 24) for x in (348, 632, 933))
    s4 += ''.join('<div class="dv%s" style="%s"></div>' % (g, at(x, dy)) for x in (603, 906))

# ---------- 5: ملف الجمهور ----------
s5 = (ttl('T5') + '<div class="pc"></div><div class="av">' + I['user'] + '</div><p class="nm">§NAME§</p>'
      + '<div class="bar" style="%s"></div><p class="pc-t">§S5P§</p>' % at(133, 427, 182)
      + '<div class="hb"></div><p class="hb-t">§S5HB§</p><div class="col ca"></div><div class="col cb"></div>')
for x in (371, 676):
    s5 += ('<h2 class="h20" style="%s">§HH§</h2><div class="bar" style="%s"></div>' % (at(x, 381), at(x, 427, 118))
           + '<p class="t17" style="%s">§S3T2§</p>' % at(x, 450)
           + '<ul style="%s"><li>§B1§</li><li>§B2§</li></ul>' % at(x, 528))
s5 += ('<div class="rp"></div><h2 class="h20" style="%s">§HH§</h2><div class="bar" style="%s"></div>' % (at(968, 267), at(968, 311, 118))
       + '<p class="tg" style="%s;background:#087BA7">§TG§</p>' % at(968, 342, 210)
       + '<p class="tg" style="%s;background:#9CC9AD;color:#EAF6EF">§TG§</p>' % at(968, 394, 177)
       + '<p class="tg" style="%s;background:#05B2DC">§TG§</p>' % at(968, 445, 240)
       + '<p class="tg" style="%s;background:#177044">§TG2§</p>' % at(968, 497, 141))

# ---------- 6: بيان المشكلة ----------
BLOB = ('<svg class="layer mir" viewBox="0 0 1280 720" aria-hidden="true">'
        '<g fill="url(#mpg)">'
        '<rect x="494" y="180" width="180" height="451" rx="90"/><rect x="674" y="101" width="180" height="452" rx="90"/>'
        '<rect x="854" y="149" width="180" height="451" rx="90"/><rect x="1034" y="102" width="181" height="452" rx="90"/>'
        '<rect x="584" y="270" width="541" height="194"/></g>'
        '<g fill="none" stroke="#fff" stroke-width="3"><rect x="628" y="-100" width="78" height="377" rx="39"/><rect x="995" y="-100" width="77" height="365" rx="38.5"/>'
        '<rect x="999" y="425" width="77" height="400" rx="38.5"/></g>'
        '<path fill="#fff" d="M545 288V272c0-12 5-20 17-23l2.5 6c-5 2-7.5 5-7.5 10h8v23zM573 288V272c0-12 5-20 17-23l2.5 6c-5 2-7.5 5-7.5 10h8v23z"/>'
        '</svg>')
s6 = (ttl('T6') + BLOB + '<p class="qt">§QT§</p>'
      + '<div class="side" style="top:318px"><h2 class="h24">§HH§</h2><p class="tx">§S6T§</p></div>'
      + '<div class="sep" style="%s"></div>' % at(117, 458, 178)
      + '<div class="side" style="top:502px"><h2 class="h24">§HH§</h2><p class="tx">§S6T§</p></div>')

# ---------- 7: حلّنا ----------
ARW = '<circle cx="{0}" cy="396" r="23.5" fill="#fff" stroke="#C9EEF8" stroke-width="5"/><circle cx="{0}" cy="396" r="12.5" fill="none" stroke="#10A9D6" stroke-width="2"/><path d="M{1} 396h12M{2} 390l6 6-6 6" fill="none" stroke="#10A9D6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
PANELS = ('<svg class="layer mir" viewBox="0 0 1280 720" aria-hidden="true">'
          '<polygon points="113,267 430,267 430,547 113,547 65,407" fill="#fff" stroke="url(#mp1)" stroke-width="4"/>'
          '<polygon points="410,248 760,248 760,562 410,562 360,397" fill="#fff" stroke="url(#mp2)" stroke-width="4" filter="url(#mpsh)"/>'
          '<polygon points="752,210 1300,210 1300,585 752,585 692,396" fill="#fff" stroke="url(#mp3)" stroke-width="4" filter="url(#mpsh)"/>'
          + ARW.format(358, 352, 358) + ARW.format(692, 686, 692) + '</svg>')
s7 = (pill(1055, -130, 264) + pill(1153, -100, 173, 'os') + pill(1055, 152, 150, 'os') + pill(1153, 96, 200)
      + ttl('T7') + PANELS
      + '<div class="pn" style="%s"><h2 class="h26" style="color:#646464">§PRB§</h2><p class="tx" style="margin-top:29px">§S7P1§</p></div>' % at(118, 296, 200)
      + '<div class="pn" style="%s"><h2 class="h26" style="color:var(--navy)">§SOL§</h2><p class="tx" style="margin-top:29px">§S7T§</p>'
        '<ul class="tx"><li>§B1§</li><li>§B2§</li></ul></div>' % at(421, 296, 260)
      + '<div class="pn" style="%s"><h2 class="h26" style="color:var(--leaf)">§BEN§</h2><p class="tx" style="margin-top:27px">§S7T§</p></div>' % at(769, 269, 300))
for x, cx, v in [(764, 783, '97%'), (926, 947, '300+'), (1088, 1106, '2.35K')]:
    s7 += '<div class="st" style="inset-inline-start:%dpx"><div style="margin-inline-start:%dpx">%s</div><b style="margin-inline-start:4px"><bdi dir="ltr">%s</bdi></b><p>§S7S§</p></div>' % (x, cx - 14 - x, I['check'], v)

# ---------- 8: المنافسون ----------
MATRIX = [[1, 0, 1, 0, 1], [1, 1, 0, 1, 0], [1, 0, 1, 1, 1], [1, 1, 0, 1, 1], [1, 1, 1, 0, 0]]
s8 = ttl('T8') + '<div class="grid"><div class="hcell"></div><div class="hcell h0">§OUR§</div>'
s8 += ''.join('<div class="hcell %s">§CMP§ %d</div>' % ('hn' if i % 2 else 'hc', i) for i in range(1, 5))
for r, row in enumerate(MATRIX):
    z = ' z' if r % 2 == 0 else ''
    s8 += '<div class="lbl%s">§ROW§</div>' % z + ''.join('<div class="ck%s">%s</div>' % (z, I['tick'] if c else '') for c in row)
s8 += '</div>'

# ---------- 9: عرض القيمة ----------
s9 = (ttl('T9') + '<p class="tx intro">§S9I§</p>'
      + '<div class="blk"></div>'
      + '<div class="kv" style="inset-inline-start:784px"><b><bdi dir="ltr">97%</bdi></b><p class="tx wt">§S6T§</p></div>'
      + '<div class="kv" style="inset-inline-start:1009px"><b><bdi dir="ltr">300+</bdi></b><p class="tx wt">§S6T§</p></div>')
for x, ty, iy, hy in [(113, 426, 451, 482), (454, 330, 385, 387), (801, 160, 246, 248)]:
    s9 += ('<div class="trk" style="%s;height:%dpx"></div><div class="mk" style="%s;height:77px;border-radius:13px"></div>' % (at(x, ty), 206 if x == 113 else 257, at(x, iy))
           + '<div class="it" style="%s"><h2 class="hd">§HH§</h2><p class="tx">§S6T§</p></div>' % at(x + 67, hy))

# ---------- 10: خريطة التموضع ----------
AXES = ('<svg class="layer mir" viewBox="0 0 1280 720" aria-hidden="true"><g stroke="#BFBFBF" stroke-width="3" fill="#BFBFBF">'
        '<path d="M535 437H1167M851 240V634"/><path d="M527 437l14-7v14zM1175 437l-14-7v14zM851 229l-7 14h14zM851 645l-7-14h14z" stroke="none"/></g></svg>')
s10 = ('<div class="blk"></div>' + HEAD + '<h1 class="ttl">§T10§</h1>'
       + '<div class="side" style="top:311px;inset-inline-start:117px"><h2 class="h24 wt">§HH§</h2><p class="tx wt">§S6T§</p></div>'
       + '<div class="sep" style="%s;background:#fff"></div>' % at(117, 452, 178)
       + '<div class="side" style="top:495px;inset-inline-start:117px"><h2 class="h24 wt">§HH§</h2><p class="tx wt">§S6T§</p></div>'
       + AXES + '<p class="al" style="%s">§AXL§</p><p class="al" style="%s">§AXL§</p>' % (at(745, 188), at(525, 403))
       + '<div class="bubs"></div>')

# ---------- 11: الرسائل الجوهرية ----------
def circ(x, y, cls, inner=''):
    return '<div class="cr %s" style="%s">%s</div>' % (cls, at(x, y), inner)


CT11 = '<div class="ct"><h2 class="hd">§AGH§</h2><p class="tx">§S6T§</p></div>'
s11 = (''.join(circ(x, y, 'o') for x, y in [(616, -153), (893, -56), (616, 441), (338, 624), (898, 542)])
       + '<div class="cr" style="%s;background:#2B3046"></div>' % at(-216, 337)
       + '<div class="cr" style="%s;background:#2B3046"></div>' % at(1190, 245)
       + '<div class="cr" style="%s;background:#05B2DC">%s</div>' % (at(53, 337), CT11)
       + '<div class="cr" style="%s;background:#087BA7">%s</div>' % (at(337, 337), CT11)
       + '<div class="cr" style="%s;background:#05B2DC">%s</div>' % (at(616, 145), CT11)
       + '<div class="cr" style="%s;background:#57A773">%s</div>' % (at(897, 244), CT11.replace('class="ct"', 'class="ct" style="inset-inline-start:43px"'))
       + ttl('T11') + '<p class="tx intro">§INTRO§</p>')

# ---------- 12: الدخول إلى السوق ----------
ARC = ('<svg class="layer mir" viewBox="0 0 1280 720" aria-hidden="true"><path d="M-10 569C60 572 180 571 380 547S700 430 780 386 900 260 940 200 970 70 952 -4" fill="none" stroke="url(#mpa)" stroke-width="4.5"/></svg>')
s12 = (pill(1088, -120, 275) + pill(1186, -100, 157, 'os') + pill(1088, 174, 120, 'os') + pill(1186, 80, 200)
       + ARC + ttl('T12')
       + '<div class="card" style="%s;height:301px"></div>' % at(113, 340)
       + '<div class="card" style="%s;height:302px"></div>' % at(489, 271)
       + '<div class="ring" style="%s;width:138px;height:138px"><div class="in">%s</div></div>' % (at(208, 272), I['bars'])
       + '<div class="ring" style="%s;width:138px;height:138px"><div class="in">%s</div></div>' % (at(586, 209), I['pie'])
       + '<div class="ct" style="%s"><h2 class="h24">§HH§</h2><p class="tx">§S6T§</p></div>' % at(141, 457)
       + '<div class="ct" style="%s"><h2 class="h24">§HH§</h2><p class="tx">§S6T§</p></div>' % at(518, 407)
       + '<div class="blk"></div>'
       + '<div class="side" style="top:311px;inset-inline-start:992px"><h2 class="h24">§HH§</h2><p class="tx">§S6T§</p></div>'
       + '<div class="sep" style="%s;background:#fff"></div>' % at(992, 452, 177)
       + '<div class="side" style="top:495px;inset-inline-start:992px"><h2 class="h24">§HH§</h2><p class="tx">§S6T§</p></div>')

# ---------- 13: الخلاصة ----------
s13 = (pill(932, 300, 289) + pill(1031, 300, 148, 'os') + pill(1031, 467, 300) + pill(932, 607, 150, 'os', cls='fd')
       + ttl('T13') + '<p class="tx intro">§S9I§</p>')
for (x, y), (rx, ry), ico, mk in [((113, 425), (300, 367), 'growth', 'v'), ((501, 278), (688, 220), 'inbox', 'v'), ((886, 134), (1072, 76), 'idea', 'h')]:
    s13 += '<div class="card" style="%s"></div>' % at(x, y)
    s13 += ('<div class="mk" style="%s"></div>' % at(x + 311, y + 125 if x != 501 else y + 156)) if mk == 'v' else '<div class="mk h" style="%s"></div>' % at(1126, 347)
    s13 += '<div class="ring" style="%s;width:172px;height:172px"><div class="in">%s</div></div>' % (at(rx, ry), I[ico])
    s13 += '<div class="ct" style="%s"><h2 class="hd">§AGH§</h2><p class="tx">§S13T§</p></div>' % at(x + 35, y + 46)

# ---------- 14: الختام ----------
s14 = (pill(426, 316, 256) + pill(426, 590, 150, 'os', cls='fd') + pill(523, 250, 181, 'os', cls='fu') + pill(523, 450, 320)
       + pill(621, 40, 179, 'os', cls='fu') + pill(621, 250, 372)
       + HEAD + '<h1 class="ty">§TY§</h1><p class="cw">§CW§</p><p class="tx intro">§S14I§</p>'
       + '<div class="logo">' + I['logo'] + '<p>§LG1§<br>§LG2§</p></div>')
for y, ico, tok in [(266, 'mail', 'EM'), (381, 'phone', 'CT'), (498, 'globe', 'WB')]:
    s14 += '<div class="cn" style="top:%dpx">%s<b>§%s§</b><p>§YT§</p></div>' % (y, I[ico], tok)
s14 += '<div class="cs" style="top:357px"></div><div class="cs" style="top:475px"></div>'

SLIDES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="mpg" gradientUnits="userSpaceOnUse" x1="0" y1="100" x2="0" y2="632"><stop offset="0" stop-color="#08B1DE"/><stop offset="1" stop-color="#42DC93"/></linearGradient>'
               '<linearGradient id="mp1" gradientUnits="userSpaceOnUse" x1="65" y1="0" x2="430" y2="0"><stop offset="0" stop-color="#D3D3D3"/><stop offset=".55" stop-color="#E1E1E1"/><stop offset="1" stop-color="#F4F4F4"/></linearGradient>'
               '<linearGradient id="mp2" gradientUnits="userSpaceOnUse" x1="360" y1="0" x2="760" y2="0"><stop offset="0" stop-color="#7FD4F7"/><stop offset=".55" stop-color="#9ADCF6"/><stop offset="1" stop-color="#E8F6FB"/></linearGradient>'
               '<linearGradient id="mp3" gradientUnits="userSpaceOnUse" x1="692" y1="0" x2="1280" y2="0"><stop offset="0" stop-color="#8EE3C4"/><stop offset=".45" stop-color="#C5EDDC"/><stop offset="1" stop-color="#F7FCFA"/></linearGradient>'
               '<linearGradient id="mpa" gradientUnits="userSpaceOnUse" x1="0" y1="600" x2="0" y2="0"><stop offset="0" stop-color="#8ED8F5"/><stop offset=".5" stop-color="#A3DFF6"/><stop offset="1" stop-color="#EAF7FC"/></linearGradient>'
               '<filter id="mpsh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="-6" dy="14" stdDeviation="9" flood-color="#000" flood-opacity=".12"/></filter>'
               '</defs>')

JSON_BLOCKS = {'chart-data': {'note': 'positioning map bubbles: x,y = center in frame px (LTR), d = diameter',
                              'bubbles': [{'label': 'A', 'x': 993, 'y': 298, 'd': 134, 'color': '#087BA7'},
                                          {'label': 'B', 'x': 765, 'y': 500, 'd': 102, 'color': '#05B2DC'},
                                          {'label': 'C', 'x': 616, 'y': 315, 'd': 77, 'color': '#177044'},
                                          {'label': 'D', 'x': 1058, 'y': 538, 'd': 94, 'color': '#57A773'},
                                          {'label': 'E', 'x': 597, 'y': 572, 'd': 62, 'color': '#2C303C'}]}}

EXTRA_SCRIPT = """  // فقاعات خريطة التموضع من كتلة chart-data؛ تُعكس أفقيًا في العربية مع المحاور
  (function () {
    var host = document.querySelector('.s10 .bubs'); if (!host) return;
    var data = JSON.parse(document.getElementById('chart-data').textContent);
    (data.bubbles || []).forEach(function (b) {
      var el = document.createElement('div'), x = RTL ? 1280 - b.x : b.x;
      el.className = 'bub'; el.textContent = b.label;
      el.style.cssText = 'left:' + (x - b.d / 2) + 'px;top:' + (b.y - b.d / 2) + 'px;width:' + b.d + 'px;height:' + b.d + 'px;background:' + b.color + ';font-size:' + Math.round(14 + b.d * 0.13) + 'px';
      host.appendChild(el);
    });
  })();"""

STR = {
    'en': {
        'CO': 'YOUR COMPANY NAME HERE', 'CV1': 'MARKET', 'CV2': 'POSITIONING', 'CVS': 'PRESENTATION TEMPLATE', 'LG1': 'YOUR COMPANY', 'LG2': 'LOGO HERE',
        'T2': '<b>Agenda</b> <span class="lt">Slide</span>', 'AGH': 'Heading<br>Here', 'AGT': 'Insert your<br>desired text here.',
        'T3': '<b>Executive Summary</b> <span class="lt">Slide</span>',
        'INTRO': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'S3T1': 'Insert your desired<br>text here.', 'S3T2': 'Insert your desired text<br>here. This is a sample text.',
        'T4': '<b>TAM-SAM-SOM Market Size</b> <span class="lt">Slide</span>', 'TAM': 'TAM', 'SAM': 'SAM', 'SOM': 'SOM',
        'CELL': 'Insert your desired text<br>here. This is a sample text.',
        'T5': '<b>Target Audience Profile</b> <span class="lt">Slide</span>', 'NAME': 'NAME<br>HERE',
        'S5P': 'Insert your desired text here. This is a sample text.',
        'S5HB': 'Insert your desired text here. This is a sample text.<br>Insert your desired text here.',
        'HH': 'Heading Here', 'B1': 'Insert your desired<br>text here.', 'B2': 'This is a sample text.',
        'TG': 'Insert text here', 'TG2': 'Text here',
        'T6': '<b>Core Problem<br>Statement</b> <span class="lt">Slide</span>', 'S6T': 'Insert your desired<br>text here.',
        'QT': 'Insert your problem statement here.<br>This is a sample text. A brief<br>statement about your topic.',
        'T7': '<b>Our Solution</b> <span class="lt">Slide</span>', 'PRB': 'Problem', 'SOL': 'Solution', 'BEN': 'Benefits',
        'S7P1': 'Insert your desired text here. This is a sample text.', 'S7T': 'Insert your desired text here.<br>This is a sample text.', 'S7S': 'Insert your<br>desired text here.',
        'T8': '<b>Key Competitors</b> <span class="lt">Slide</span>', 'OUR': 'Our Company', 'CMP': 'Company', 'ROW': 'Insert desired text here',
        'T9': '<b>Unique Value<br>Proposition</b> <span class="lt">Slide</span>',
        'S9I': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'T10': 'Visual Positioning Map', 'AXL': 'Insert your desired text here.',
        'T11': '<b>Core Messaging</b> <span class="lt">Slide</span>',
        'T12': '<b>Go-To-Market Overview</b> <span class="lt">Slide</span>',
        'T13': '<b>Conclusion &amp;<br>Next Steps</b> <span class="lt">Slide</span>', 'S13T': 'Insert your desired text here. A sample text.',
        'TY': 'Thank You', 'CW': 'Connect With Us', 'S14I': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'EM': 'Email', 'CT': 'Contact', 'WB': 'Website', 'YT': 'Insert your text here',
    },
    'ar': {
        'CO': 'اسم شركتك هنا', 'CV1': 'التموضع', 'CV2': 'في السوق', 'CVS': 'قالب عرض تقديمي', 'LG1': 'شعار شركتك', 'LG2': 'هنا',
        'T2': '<span class="lt">شريحة</span> <b>جدول الأعمال</b>', 'AGH': 'عنوان<br>هنا', 'AGT': 'أدخل النص<br>المطلوب هنا.',
        'T3': '<span class="lt">شريحة</span> <b>الملخص التنفيذي</b>',
        'INTRO': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'S3T1': 'أدخل النص المطلوب<br>هنا.', 'S3T2': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'T4': '<span class="lt">شريحة</span> <b>حجم السوق: الكلي والمتاح والممكن</b>', 'TAM': 'الكلي', 'SAM': 'المتاح', 'SOM': 'الممكن',
        'CELL': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'T5': '<span class="lt">شريحة</span> <b>ملف الجمهور المستهدف</b>', 'NAME': 'الاسم<br>هنا',
        'S5P': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'S5HB': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>أدخل النص المطلوب هنا.',
        'HH': 'عنوان هنا', 'B1': 'أدخل النص المطلوب<br>هنا.', 'B2': 'هذا نص توضيحي.',
        'TG': 'أدخل النص هنا', 'TG2': 'نص هنا',
        'T6': '<span class="lt">شريحة</span> <b>بيان المشكلة<br>الجوهرية</b>', 'S6T': 'أدخل النص المطلوب<br>هنا.',
        'QT': 'أدخل بيان المشكلة هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'T7': '<span class="lt">شريحة</span> <b>حلّنا</b>', 'PRB': 'المشكلة', 'SOL': 'الحل', 'BEN': 'الفوائد',
        'S7P1': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'S7T': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.', 'S7S': 'أدخل النص<br>المطلوب هنا.',
        'T8': '<span class="lt">شريحة</span> <b>أبرز المنافسين</b>', 'OUR': 'شركتنا', 'CMP': 'الشركة', 'ROW': 'أدخل النص المطلوب هنا',
        'T9': '<span class="lt">شريحة</span> <b>عرض القيمة<br>الفريد</b>',
        'S9I': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'T10': 'خريطة التموضع المرئية', 'AXL': 'أدخل النص المطلوب هنا.',
        'T11': '<span class="lt">شريحة</span> <b>الرسائل الجوهرية</b>',
        'T12': '<span class="lt">شريحة</span> <b>نظرة عامة على الدخول إلى السوق</b>',
        'T13': '<span class="lt">شريحة</span> <b>الخلاصة<br>والخطوات التالية</b>', 'S13T': 'أدخل النص المطلوب هنا. نص توضيحي.',
        'TY': 'شكرًا لكم', 'CW': 'تواصلوا معنا', 'S14I': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'EM': 'البريد الإلكتروني', 'CT': 'الهاتف', 'WB': 'الموقع الإلكتروني', 'YT': 'أدخل النص هنا',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'marketing', 'icon': '🎯',
    'name': 'التموضع في السوق', 'nameEn': 'Market Positioning',
    'description': 'أربع عشرة شريحة للتموضع: جدول أعمال، ملخص، حجم السوق، الجمهور، المشكلة والحل، المنافسون، خريطة التموضع والخلاصة',
    'descriptionEn': 'Fourteen positioning slides: agenda, summary, market size, audience, problem, solution, competitors, map, next steps',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'حجم السوق: الكلي والمتاح والممكن', 'titleEn': 'TAM-SAM-SOM Market Size'},
        {'title': 'ملف الجمهور المستهدف', 'titleEn': 'Target Audience Profile'},
        {'title': 'بيان المشكلة الجوهرية', 'titleEn': 'Core Problem Statement'},
        {'title': 'حلّنا', 'titleEn': 'Our Solution', 'needsData': True},
        {'title': 'أبرز المنافسين', 'titleEn': 'Key Competitors'},
        {'title': 'عرض القيمة الفريد', 'titleEn': 'Unique Value Proposition', 'needsData': True},
        {'title': 'خريطة التموضع المرئية', 'titleEn': 'Visual Positioning Map', 'needsData': True},
        {'title': 'الرسائل الجوهرية', 'titleEn': 'Core Messaging'},
        {'title': 'نظرة عامة على الدخول إلى السوق', 'titleEn': 'Go-To-Market Overview'},
        {'title': 'الخلاصة والخطوات التالية', 'titleEn': 'Conclusion & Next Steps'},
        {'title': 'شكرًا لكم وتواصلوا معنا', 'titleEn': 'Thank You'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ فقاعات خريطة التموضع تُقرأ من كتلة chart-data (الموضع والقطر واللون)، وعلامات جدول المنافسين خلايا ثابتة.',
}
