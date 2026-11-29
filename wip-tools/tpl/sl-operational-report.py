# -*- coding: utf-8 -*-
# نموذج «التقرير التشغيلي»: ثلاث عشرة شريحة بهوية زرقاء داكنة وأرباع دوائر متدرّجة، ولوحات مؤشرات ورسوم بيانية.
KEY = 'sl-operational-report'
TITLE = {'ar': 'التقرير التشغيلي', 'en': 'Operational Report'}
COMMENT = 'نموذج «التقرير التشغيلي»: غلاف وختام داكنان بأرباع دوائر متدرّجة، وشرائح بيضاء بعنوان غامق/خفيف وزخرفة نصف دائرية أعلى جهة النهاية؛ الرسوم من كتل chart-data وتنعكس في العربية.'
VARS = '--ink: #0A1442; --navy: #0A1442; --accent: #1B2CC0; --peri: #7692FF; --sky: #ABD2FB; --lav: #C8D3FF; --yellow: #FFBE45; --line: #D9D9D9; --text: #111111; --bg: #FFFFFF; --to-end: to right; --to-start: to left;'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  html[dir="rtl"] { --to-end: to left; --to-start: to right; }
  html[dir="rtl"] .mir { transform: scaleX(-1); }
  .frame p, .frame h1, .frame h2, .frame h3 { margin: 0; }
  .abs { position: absolute; }
  .layer { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }
  /* الترويسة المشتركة: اسم الشركة + عنوان غامق/خفيف + زخرفة نصف دائرية */
  .co { position: absolute; top: 72px; inset-inline-start: 42px; font-size: 18px; line-height: 22px; letter-spacing: 3.9px; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 19px; font-weight: 500; }
  .ttl { position: absolute; top: 108px; inset-inline-start: 36px; font-size: 42px; line-height: 1.2; color: var(--ink); white-space: nowrap; font-weight: 700; }
  .ttl .lt { font-weight: 300; }
  html[lang="ar"] .ttl { font-size: 42px; } html[lang="ar"] .ttl .lt { font-weight: 400; }
  .deco { position: absolute; top: 0; inset-inline-end: 0; width: 75px; height: 145px; }
  /* نصوص عامة */
  .tx { position: absolute; font-size: 18px; line-height: 23px; color: var(--text); }
  .desc { position: absolute; font-size: 23px; line-height: 29.5px; color: var(--text); }
  .hd { position: absolute; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--ink); }
  .num { position: absolute; font-weight: 300; color: var(--ink); white-space: nowrap; }
  .bar { position: absolute; background: var(--navy); color: #fff; }
  .bar p { position: absolute; top: 33px; inset-inline-start: 37px; width: 560px; font-size: 30px; line-height: 39px; font-weight: 700; }
  .hr { position: absolute; height: 1px; background: var(--line); }
  .ic { position: absolute; display: grid; place-items: center; }
  .ic svg { width: 100%; height: 100%; }
  .chev { position: absolute; width: 16px; height: 16px; color: var(--ink); }
  .chev svg { width: 100%; height: 100%; }
  html[dir="rtl"] .chev svg, html[dir="rtl"] .flip svg { transform: scaleX(-1); }
  /* حدّ متلاشٍ: عنصر زائف بحدود ملوّنة يختفي تدريجيًا */
  .fb::before { content: ''; position: absolute; inset: 0; border: 2.5px solid var(--bc, var(--ink)); border-radius: inherit; -webkit-mask-image: var(--fm, linear-gradient(to bottom, #000 40%, transparent 96%)); mask-image: var(--fm, linear-gradient(to bottom, #000 40%, transparent 96%)); pointer-events: none; }
  /* 1 — الغلاف */
  .frame.s1, .frame.s13 { background: var(--navy); }
  .s1 .logo, .s13 .logo { position: absolute; width: 58px; height: 62px; color: #fff; }
  .s1 .logo { top: 67px; inset-inline-start: 42px; }
  .s1 .lg { position: absolute; top: 77px; inset-inline-start: 130px; font-size: 18px; line-height: 23px; letter-spacing: 2.7px; color: #fff; }
  html[lang="ar"] .s1 .lg, html[lang="ar"] .s13 .lg { letter-spacing: 0; }
  .s1 .ct { position: absolute; top: 266px; inset-inline-start: 40px; font-size: 63px; line-height: 77px; font-weight: 700; color: #fff; }
  .s1 .sub { position: absolute; top: 434px; inset-inline-start: 42px; font-size: 31px; line-height: 38px; letter-spacing: 2.2px; color: #9EC3F7; }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; }
  .s1 .hr { top: 525px; inset-inline-start: 35px; width: 620px; background: #fff; }
  .s1 .tx { top: 558px; width: 280px; color: #fff; }
  /* 2 — جدول الأعمال */
  .s2 .desc { top: 186px; inset-inline-start: 37px; width: 380px; }
  .ag { position: absolute; width: 296px; }
  .ag .n { position: absolute; top: 0; inset-inline-start: 9px; font-size: 20px; line-height: 24px; letter-spacing: 3px; color: var(--peri); font-weight: 400; }
  .ag h2 { position: absolute; top: 38px; inset-inline-start: 9px; font-size: 26px; line-height: 32px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .ag p { position: absolute; top: 78px; inset-inline-start: 9px; font-size: 18px; line-height: 23px; color: var(--text); white-space: nowrap; }
  .s2 .hr { width: 296px; }
  /* 3 — الملخص التنفيذي */
  .s3 .bar { top: 179px; inset-inline-start: 0; width: 651px; height: 142px; border-start-end-radius: 22px; border-end-end-radius: 22px; }
  .st { position: absolute; inset-inline-start: 40px; width: 150px; text-align: end; font-size: 44px; line-height: 52px; font-weight: 400; color: #2230AD; white-space: nowrap; }
  .s3 .tx { inset-inline-start: 236px; width: 330px; }
  .s3 .hr { inset-inline-start: 43px; width: 515px; }
  .msbox { position: absolute; top: -10px; inset-inline-start: 758px; width: 600px; height: 390px; border: 1.3px solid var(--navy); border-top: 0; border-inline-end: 0; border-end-start-radius: 50px; }
  .pill { position: absolute; height: 67px; border-start-start-radius: 30px; border-start-end-radius: 34px; border-end-end-radius: 34px; color: #fff; }
  .pill h2 { position: absolute; top: 21px; font-size: 20px; line-height: 24px; font-weight: 700; color: #fff; white-space: nowrap; }
  .tab { position: absolute; width: 22px; border-end-start-radius: 9px; }
  .s3 .pill { top: 65px; inset-inline-start: 736px; width: 363px; background: var(--peri); } .s3 .pill h2 { inset-inline-start: 59px; }
  .s3 .tab { top: 132px; inset-inline-start: 736px; height: 38px; background: #0127BA; }
  .star { position: absolute; width: 27px; height: 27px; inset-inline-start: 795px; color: #FFBE45; }
  .s3 .ms { inset-inline-start: 847px; width: 380px; }
  .s3 .chh { top: 400px; inset-inline-start: 791px; }
  /* 4 — نظرة عامة على العمليات */
  .s4 .desc { top: 186px; inset-inline-start: 37px; width: 600px; }
  .s4 .bar { top: 271px; inset-inline-start: 0; width: 651px; height: 141px; border-start-end-radius: 22px; border-end-end-radius: 22px; }
  .s4 .n2 { font-size: 28px; line-height: 34px; top: 470px; }
  .s4 .hd { top: 516px; } .s4 .tx { top: 562px; line-height: 25px; width: 260px; color: #1A2350; }
  .qc { position: absolute; width: 250px; height: 250px; border-start-end-radius: 250px 250px; background: linear-gradient(var(--to-end), rgb(255 255 255 / 0) 0%, #D5E7FD 55%, #AAD0FB 100%); }
  .qc .v { position: absolute; top: 98px; inset-inline-start: 32px; font-size: 34px; line-height: 40px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .qc .ln { position: absolute; top: 148px; inset-inline-start: 32px; width: 138px; height: 1.3px; background: var(--ink); }
  .qc p { position: absolute; top: 156px; inset-inline-start: 32px; width: 150px; font-size: 18px; line-height: 23px; color: #1A2350; }
  .qc .ic { top: 204px; inset-inline-start: 198px; width: 31px; height: 31px; color: #395585; }
  /* 5 — لوحة مؤشرات الأداء */
  .kc { position: absolute; border-radius: 18px; }
  .kc .hd { inset-inline-start: 19px; }
  .kc .num { inset-inline-start: 19px; font-size: 30px; line-height: 36px; }
  .kc .sm { position: absolute; inset-inline-start: 20px; font-size: 15px; line-height: 18px; color: var(--text); white-space: nowrap; }
  .kc .kl { position: absolute; height: 1px; inset-inline-start: 15px; width: 220px; background: var(--ink); }
  .kc.dk { background: var(--navy); } .kc.dk .hd, .kc.dk .num, .kc.dk .sm { color: #fff; } .kc.dk .kl { background: #fff; }
  .s5 .lgd { position: absolute; top: 413px; inset-inline-start: 363px; width: 549px; display: flex; justify-content: center; gap: 18px; font-size: 16px; line-height: 22px; color: #404040; }
  .lgd span { display: inline-flex; align-items: center; gap: 6px; } .lgd i { width: 11px; height: 11px; display: inline-block; }
  .gtxt { position: absolute; text-align: center; }
  /* 6 — المخرجات */
  .oc { position: absolute; top: 178px; width: 282px; height: 405px; border-radius: 22px; --bc: #2A2F4F; --fm: linear-gradient(to bottom, #000 35%, transparent 92%); }
  .oc .hd { top: 25px; inset-inline-start: 18px; line-height: 25px; width: 230px; }
  .oc .ol { position: absolute; inset-inline-start: 92px; font-size: 18px; line-height: 22px; color: var(--ink); white-space: nowrap; }
  .oc .num { inset-inline-start: 92px; font-size: 30px; line-height: 36px; }
  .oc .ic { width: 42px; height: 42px; inset-inline-start: 22px; }
  .oc .kl { position: absolute; height: 1px; inset-inline-start: 22px; width: 242px; background: var(--ink); }
  .oc.c2 .num, .oc.c2 .ic { color: var(--peri); }
  .oc.c4 { background: var(--yellow); height: 405px; top: 180px; --fm: linear-gradient(to bottom, #000 0, transparent 9%); }
  .chk { position: absolute; width: 26px; height: 26px; color: var(--navy); }
  .oc.c4 .tx { inset-inline-start: 69px; width: 190px; line-height: 25px; color: var(--ink); }
  .s6 .bl { position: absolute; inset-inline-start: 714px; font-size: 16px; line-height: 20px; color: var(--ink); white-space: nowrap; }
  /* 7 — كفاءة العمليات */
  .s7 .desc { top: 186px; inset-inline-start: 37px; width: 1200px; white-space: nowrap; }
  .pc { position: absolute; top: 268px; width: 377px; height: 320px; border-radius: 40px; --fm: linear-gradient(to bottom, #000 30%, transparent 98%); }
  .pcirc { position: absolute; top: 232px; width: 76px; height: 76px; border-radius: 50%; color: #fff; display: grid; place-items: center; }
  .pcirc svg { width: 38px; height: 38px; }
  .s7 .pill { top: 323px; width: 363px; }
  .s7 .pill h2 { inset-inline-start: 48px; }
  .s7 .tab { top: 390px; height: 36px; width: 24px; }
  .s7 .tx { line-height: 25px; width: 280px; }
  /* 8 — استغلال الموارد */
  .rc { position: absolute; border-radius: 22px; }
  .rc .num { font-size: 42px; line-height: 50px; }
  .up { color: var(--peri); font-weight: 300; }
  .rc .lb { position: absolute; font-size: 18px; line-height: 22px; color: var(--ink); white-space: nowrap; }
  .rc .lb.b { color: #2B37B0; text-align: center; width: 140px; }
  .rc .pv { position: absolute; font-size: 28px; line-height: 34px; font-weight: 300; color: var(--ink); white-space: nowrap; }
  .rc .pv.c { text-align: center; width: 140px; }
  .rc .vl { position: absolute; width: 1px; background: var(--line); }
  .rc .vl.d { background: var(--ink); }
  .rc .bt { position: absolute; inset-inline-start: 552px; font-size: 18px; line-height: 33px; color: var(--text); white-space: nowrap; }
  .rc .bt li { list-style: none; position: relative; } .rc .bt li::before { content: '•'; position: absolute; inset-inline-start: -26px; }
  .rc .bt ul { margin: 0; padding: 0; }
  /* 9 — أداء الجودة */
  .qt { position: absolute; top: 186px; height: 81px; width: 369px; border-radius: 14px; }
  .qt .sq { position: absolute; top: 0; inset-inline-start: 0; width: 108px; height: 81px; border-radius: 14px; display: grid; place-items: center; color: #fff; }
  .qt .sq svg { width: 40px; height: 40px; }
  .qt h2 { position: absolute; top: 27px; inset-inline-start: 127px; font-size: 22px; line-height: 27px; font-weight: 700; white-space: nowrap; }
  .s9 .hr { top: 557px; height: 1.5px; background: var(--ink); width: 369px; }
  .s9 .tx { white-space: nowrap; }
  /* 10 — التحديات التشغيلية */
  .seg { position: absolute; top: 192px; height: 64px; width: 302px; }
  .seg h2 { position: absolute; top: 18px; inset-inline-start: 22px; font-size: 20px; line-height: 24px; font-weight: 700; color: #fff; white-space: nowrap; }
  .seg.a { inset-inline-start: 38px; background: linear-gradient(#0D1F5F 0 34%, #0A1441 34%); border-start-start-radius: 32px; border-end-start-radius: 32px; }
  .seg.b { inset-inline-start: 340px; background: linear-gradient(#496FFE 0 34%, #7692FD 34%); }
  .seg.c { inset-inline-start: 641px; background: linear-gradient(#14239A 0 34%, #192DC0 34%); }
  .seg.d { inset-inline-start: 943px; background: linear-gradient(#F5A50E 0 34%, #FFBE44 34%); border-start-end-radius: 32px; border-end-end-radius: 32px; }
  .seg.d h2 { color: var(--ink); }
  .cb { position: absolute; top: 276px; inset-inline-start: 40px; width: 1206px; height: 300px; border-radius: 22px; --bc: #8FA5E8; --fm: linear-gradient(to bottom, #000 45%, transparent 95%); }
  .mn { position: absolute; top: 359px; width: 31px; height: 31px; color: #000; }
  .s10 .hd2 { position: absolute; top: 415px; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .s10 .tx { top: 462px; line-height: 25px; width: 270px; color: var(--ink); }
  .s10 .sf { position: absolute; top: 594px; inset-inline-start: 53px; }
  .s10 .sft { position: absolute; top: 594px; inset-inline-start: 268px; font-size: 18px; line-height: 24px; color: var(--ink); white-space: nowrap; }
  /* 11 — مبادرات التحسين */
  .ic11 { position: absolute; top: 178px; width: 370px; height: 372px; border-radius: 26px; border: 2.5px solid var(--ink); background: #fff; }
  .ic11 h2 { position: absolute; top: 24px; inset-inline-start: 16px; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .ic11 .ul { position: absolute; top: 67px; inset-inline-start: 13px; width: 326px; height: 1.3px; background: var(--ink); }
  .ic11 .chev { inset-inline-start: 25px; }
  .ic11 .tx { inset-inline-start: 60px; width: 290px; line-height: 25px; }
  .ic11.b { border-color: var(--peri); } .ic11.b h2, .ic11.b .chev { color: var(--peri); } .ic11.b .ul { background: #9FB0E8; }
  .ic11.c { border-color: var(--yellow); background: var(--yellow); }
  .ic11.c .chk { inset-inline-start: 25px; } .ic11.c .tx { inset-inline-start: 75px; width: 280px; }
  .tl { position: absolute; top: 358px; inset-inline-start: 0; width: 1280px; height: 2px; background: #E8E8E8; }
  .dot { position: absolute; top: 350px; width: 18px; height: 18px; border-radius: 50%; }
  .mo { position: absolute; top: 564px; inset-inline-start: 35px; width: 1195px; height: 113px; border-radius: 22px; background: var(--navy); color: #fff; }
  .mo .hd { top: 29px; inset-inline-start: 19px; color: #fff; line-height: 25px; width: 170px; }
  .mo .it { position: absolute; top: 24px; width: 230px; }
  .mo .it .ic { position: static; width: 30px; height: 28px; color: #fff; }
  .mo .it p { font-size: 18px; line-height: 22px; color: #fff; white-space: nowrap; margin-top: 2px; }
  /* 12 — خطة الفترة القادمة */
  .s12 .ttl { top: 111px; line-height: 50px; }
  .s12 .desc { top: 242px; inset-inline-start: 37px; width: 440px; font-size: 20px; line-height: 25px; }
  .s12 .tx { line-height: 25px; width: 260px; }
  .sn { position: absolute; font-size: 28px; line-height: 34px; font-weight: 300; color: #fff; }
  .big { position: absolute; top: 488px; inset-inline-end: 96px; font-size: 84px; line-height: 100px; font-weight: 300; color: #FFC34D; white-space: nowrap; }
  .big small { font-size: 56px; }
  .s12 .rt { position: absolute; top: 597px; inset-inline-end: 98px; width: 300px; text-align: end; font-size: 18px; line-height: 25px; color: #fff; }
  /* 13 — الختام */
  .s13 .co { color: #A9B6F5; }
  .s13 .ty { position: absolute; top: 113px; inset-inline-start: 36px; font-size: 55px; line-height: 70px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s13 .cw { position: absolute; top: 183px; inset-inline-start: 36px; font-size: 55px; line-height: 70px; font-weight: 400; color: var(--peri); white-space: nowrap; }
  .s13 .desc { top: 291px; inset-inline-start: 37px; width: 640px; color: #fff; }
  .s13 .ci { position: absolute; width: 68px; height: 68px; border-radius: 50%; background: var(--peri); color: #fff; display: grid; place-items: center; }
  .s13 .ci svg { width: 36px; height: 36px; }
  .s13 .hd { color: #fff; top: 500px; }
  .s13 .tx { top: 534px; color: #fff; white-space: nowrap; }
  .s13 .logo { top: 183px; inset-inline-start: 1048px; }
  .s13 .lg { position: absolute; top: 266px; inset-inline-start: 947px; width: 260px; text-align: center; font-size: 15px; line-height: 20px; letter-spacing: 2.5px; color: #fff; }"""

# ----- أيقونات SVG مضمّنة (24×24) -----
def sv(body, fill=True, sw=2):
    if fill:
        return '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">' + body + '</svg>'
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' % sw + body + '</svg>'

GEARS = '<path d="M9.2 2.5h2.6l.4 2a6 6 0 0 1 1.5.9l1.9-.7 1.3 2.3-1.5 1.3a6 6 0 0 1 0 1.8l1.5 1.3-1.3 2.3-1.9-.7a6 6 0 0 1-1.5.9l-.4 2H9.2l-.4-2a6 6 0 0 1-1.5-.9l-1.9.7-1.3-2.3 1.5-1.3a6 6 0 0 1 0-1.8L4.1 7l1.3-2.3 1.9.7a6 6 0 0 1 1.5-.9zm1.3 4.3a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5z" transform="translate(5 -1) scale(.85)"/><path d="M16.3 13.6h1.9l.3 1.4a4 4 0 0 1 1 .6l1.4-.5.9 1.6-1.1 1a4 4 0 0 1 0 1.2l1.1 1-.9 1.6-1.4-.5a4 4 0 0 1-1 .6l-.3 1.4h-1.9l-.3-1.4a4 4 0 0 1-1-.6l-1.4.5-.9-1.6 1.1-1a4 4 0 0 1 0-1.2l-1.1-1 .9-1.6 1.4.5a4 4 0 0 1 1-.6zm1 3.1a1.7 1.7 0 1 0 0 3.4 1.7 1.7 0 0 0 0-3.4z" transform="translate(-10 -4) scale(1.15)"/>'
IC = {
    'logo': '<svg viewBox="0 0 58 62" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M14 3C30 0 46 1 52 6c5 5 6 20 4 34-2 14-8 19-22 21-15 2-27 0-31-5C-1 50-1 33 2 19 4 9 7 4 14 3zm4 11c-5 1-7 3-8 8-1 7-1 15 1 20 2 4 9 6 18 5 9-1 13-4 14-12 1-8 0-14-3-17-4-4-13-6-22-4z"/></svg>',
    'star': sv('<circle cx="12" cy="12" r="12"/><path fill="#fff" d="M12 5.2l1.9 4.2 4.5.4-3.4 3 1 4.5L12 15l-4 2.3 1-4.5-3.4-3 4.5-.4z"/>'),
    'upc': sv('<circle cx="12" cy="12" r="10.5"/><path d="M12 17V7.5M8 11l4-4 4 4"/>', False, 1.8),
    'tri': sv('<path d="M12 2.5L23 21.5H1z"/><path d="M9.3 11.6l5.4 5.4M14.7 11.6l-5.4 5.4" stroke="#fff" stroke-width="2" stroke-linecap="round"/>'),
    'chk': sv('<circle cx="12" cy="12" r="12"/><path d="M6.8 12.4l3.5 3.4 6.9-7.3" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'),
    'chkn': sv('<circle cx="12" cy="12" r="12"/><path d="M6.8 12.4l3.5 3.4 6.9-7.3" fill="none" stroke="#FFBE45" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'),
    'chkw': sv('<circle cx="12" cy="12" r="12"/><path d="M6.8 12.4l3.5 3.4 6.9-7.3" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'),
    'brief': sv('<path d="M8.5 6V4.6C8.5 3.7 9.2 3 10.1 3h3.8c.9 0 1.6.7 1.6 1.6V6H21c.6 0 1 .4 1 1v4.3H2V7c0-.6.4-1 1-1zm1.8 0h3.4V4.8h-3.4zM2 12.8h8.5v1.6h3v-1.6H22V20c0 .6-.4 1-1 1H3c-.6 0-1-.4-1-1z"/>'),
    'bars': sv('<rect x="3" y="12" width="2.6" height="8"/><rect x="7.2" y="8" width="2.6" height="12"/><rect x="11.4" y="10" width="2.6" height="10"/><rect x="15.6" y="5" width="2.6" height="15"/><rect x="19.4" y="3" width="1.6" height="18"/><rect x="2" y="20" width="19" height="1.6"/>'),
    'gears': sv(GEARS),
    'watch': sv('<circle cx="12" cy="13.5" r="7.8" fill="none" stroke="currentColor" stroke-width="2.2"/><rect x="9.6" y="1.8" width="4.8" height="2.4" rx=".8"/><rect x="11" y="3.6" width="2" height="2.6"/><path d="M12 13.5V9.2" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><path d="M18.4 5.6l1.6 1.6" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>'),
    'mega': sv('<circle cx="5.5" cy="5.5" r="2.6"/><path d="M3 9.5h4.6l2.4 2.6V22H5.2v-6.4H3.6c-.9 0-1.6-.7-1.6-1.6v-3c0-.8.5-1.5 1-1.5z"/><path d="M10 7.5l9.5-4v14l-9.5-4z"/><rect x="20.3" y="7.5" width="2" height="6" rx="1"/>'),
    'inbox': sv('<circle cx="16.5" cy="6" r="5"/><path d="M14.3 6.2l1.6 1.5 3-3.2" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M2 12h5.2l1.6 3h6.4l1.6-3H22v8.5c0 .6-.4 1-1 1H3c-.6 0-1-.4-1-1z"/><path d="M4.2 7.5h4.3v1.8H5.4L3.6 11H2z"/>'),
    'chev': sv('<path d="M8 3.5l8.5 8.5L8 20.5"/>', False, 2.2),
    'gantt': sv('<path d="M3 2.5v19h18.5" stroke="currentColor" stroke-width="2" fill="none"/><rect x="5.5" y="5" width="5" height="2.2"/><rect x="9" y="9" width="5" height="2.2"/><rect x="12.5" y="13" width="5" height="2.2"/><rect x="15" y="17" width="5" height="2.2"/>'),
    'warn': sv('<path d="M12 2.5L23 21.5H1z"/><rect x="10.8" y="8.5" width="2.4" height="7.5" rx="1" fill="#7692FF"/><circle cx="12" cy="18.4" r="1.4" fill="#7692FF"/>'),
    'hand': sv('<path d="M1 7.5l3.5-1.6 2.1 5.4-3.4 1.4zM23 7.5l-3.5-1.6-2.1 5.4 3.4 1.4z"/><path d="M7.4 7.6c1.9-.9 3.7-1.5 5.6-1.3l-3.2 2.6c-.6.5-.6 1.3 0 1.8.5.4 1.2.4 1.7 0l2.3-1.8 4.6 4.2.3.3c.6.6.5 1.4-.1 1.8-.5.3-1.1.2-1.5-.2l-.9-.8.6.9c.4.6.2 1.3-.4 1.6-.5.3-1.1.1-1.4-.3l-.6-.8.3.7c.3.6 0 1.2-.6 1.4-.5.2-1-.1-1.3-.5l-.5-.6c.1.6-.2 1.1-.8 1.2-.5.1-.9-.1-1.3-.5L7.7 13.6z"/><path d="M16.6 7.5c-1-.4-2.1-.7-3.1-.8l4.5 4.5z"/>'),
    'minus': sv('<circle cx="12" cy="12" r="12"/><rect x="6" y="10.8" width="12" height="2.4" rx="1" fill="#fff"/>'),
    'money': sv('<path d="M2.5 9.5h19v10h-19z" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="14.5" r="2.5"/><path d="M5 6.5l15-3 .7 3.2" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="5.5" cy="14.5" r="1"/><circle cx="18.5" cy="14.5" r="1"/>'),
    'cbox': sv('<path d="M3 2.5h18v19H3z" fill="none" stroke="currentColor" stroke-width="1.8"/><rect x="6" y="12" width="2.4" height="7"/><rect x="10" y="9" width="2.4" height="10"/><rect x="14" y="6" width="2.4" height="13"/><path d="M5 9.5l4-3 3 1.5 5-4" fill="none" stroke="currentColor" stroke-width="1.5"/>'),
    'stars': sv('<path d="M4.5 8l1.2 2.6 2.8.3-2.1 1.9.6 2.8-2.5-1.4L2 15.6l.6-2.8L.5 10.9l2.8-.3zM12 8l1.2 2.6 2.8.3-2.1 1.9.6 2.8L12 14.2l-2.5 1.4.6-2.8-2.1-1.9 2.8-.3zM19.5 8l1.2 2.6 2.8.3-2.1 1.9.6 2.8-2.5-1.4-2.5 1.4.6-2.8-2.1-1.9 2.8-.3z"/>'),
    'ffwd': sv('<path d="M2 4.5l10 7.5-10 7.5zM12 4.5l10 7.5-10 7.5z"/>'),
    'mail': sv('<path d="M3 9.5l9-6.5 9 6.5v11H3z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M5.5 7.5h13v6l-6.5 4-6.5-4z"/><path d="M7.5 9.5h9M7.5 11.5h9M7.5 13.5h6" stroke="#7692FF" stroke-width="1.1"/><path d="M3 9.5l9 6 9-6" fill="none" stroke="currentColor" stroke-width="1.7"/>'),
    'globe': sv('<circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4" ry="9.5"/><path d="M2.5 12h19M4 7h16M4 17h16M12 2.5v19"/>', False, 1.6),
    'phone': sv('<path d="M6.6 2.8l2.6 4.2c.3.5.2 1.1-.2 1.5L7.4 10c1.2 2.7 3.6 5.1 6.4 6.4l1.5-1.6c.4-.4 1-.5 1.5-.2l4.2 2.6c.5.3.7 1 .4 1.5l-1.3 2.4c-.4.7-1.2 1.1-2 .9C10.6 20.2 3.8 13.4 2 5.9c-.2-.8.2-1.6.9-2l2.4-1.3c.5-.3 1.1-.1 1.3.2z"/><path d="M14 2.8a7.5 7.5 0 0 1 7.2 7.2M14 6a4.4 4.4 0 0 1 4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>'),
}


def ic(name, cls, style):
    return '<div class="%s" style="%s">%s</div>' % (cls, style, IC[name])


# ----- الأشكال الزخرفية: أرباع دوائر متدرّجة (SVG بإحداثيات الإطار، تنعكس كلها في العربية) -----
def qd(cx, cy, r, q, fill):
    """ربع قرص: q = tr/tl/br/bl بالنسبة إلى المركز، والنقاط بترتيب عقارب الساعة."""
    p = {'tr': ((cx, cy - r), (cx + r, cy)), 'tl': ((cx - r, cy), (cx, cy - r)),
         'br': ((cx + r, cy), (cx, cy + r)), 'bl': ((cx, cy + r), (cx - r, cy))}[q]
    return '<path d="M%g,%g L%g,%g A%g,%g 0 0 1 %g,%g Z" fill="url(#%s)"/>' % (cx, cy, p[0][0], p[0][1], r, r, p[1][0], p[1][1], fill)


GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="op-db"><stop offset="0" stop-color="#0A1541"/><stop offset=".35" stop-color="#0E1B5E"/><stop offset="1" stop-color="#1E2FCB"/></linearGradient>'
               '<linearGradient id="op-bd"><stop offset="0" stop-color="#1E2FCB"/><stop offset=".65" stop-color="#0E1B5E"/><stop offset="1" stop-color="#0A1541"/></linearGradient>'
               '<linearGradient id="op-wb"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#B9BBE2"/><stop offset="1" stop-color="#2230C4"/></linearGradient>'
               '<linearGradient id="op-bw"><stop offset="0" stop-color="#2230C4"/><stop offset=".5" stop-color="#B9BBE2"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="op-vwb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="1" stop-color="#2934C4"/></linearGradient>'
               '<linearGradient id="op-vbw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2934C4"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="op-t1"><stop offset="0" stop-color="#0B1A53"/><stop offset="1" stop-color="#1D4AFF"/></linearGradient>'
               '<linearGradient id="op-r1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1D4AFF"/><stop offset="1" stop-color="#0E1F6A"/></linearGradient>'
               '<linearGradient id="op-t2"><stop offset="0" stop-color="#1D4AFF"/><stop offset="1" stop-color="#7894FF"/></linearGradient>'
               '<linearGradient id="op-r2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1D4AFF"/><stop offset="1" stop-color="#7894FF"/></linearGradient>'
               '<linearGradient id="op-t3"><stop offset="0" stop-color="#0B1749"/><stop offset="1" stop-color="#1D4AFF"/></linearGradient>'
               '<linearGradient id="op-arr"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#C6CFF8"/><stop offset="1" stop-color="#8AA0EC"/></linearGradient>'
               '</defs>')

DECO = ('<svg class="deco mir" viewBox="1205 0 75 145" aria-hidden="true">'
        + '<path d="M1285,0 L1213,0 A72,72 0 0 0 1285,72 Z" fill="url(#op-vwb)"/>'
        + '<path d="M1285,72 A72,72 0 0 0 1213,144 L1285,144 Z" fill="url(#op-vbw)"/>'
        + '<circle cx="1231" cy="72" r="6" fill="#7692FF"/></svg>')

COVER_SHAPES = ('<svg class="layer mir" viewBox="0 0 1280 720" aria-hidden="true">'
                + qd(860, 222, 222, 'tr', 'op-db') + qd(690, 333, 196, 'tr', 'op-db') + qd(886, 526, 197, 'tr', 'op-db')
                + qd(1280, 526, 197, 'tl', 'op-bd') + qd(1083, 526, 197, 'bl', 'op-bd') + qd(1280, 720, 197, 'tl', 'op-bd') + '</svg>')

END_SHAPES = ('<svg class="layer mir" viewBox="0 0 1280 720" aria-hidden="true">'
              + qd(785, 192, 197, 'tr', 'op-db') + qd(690, 333, 196, 'tr', 'op-db') + qd(886, 526, 197, 'tr', 'op-db')
              + qd(1280, 526, 197, 'tl', 'op-bd') + qd(1110, 526, 197, 'bl', 'op-bd') + qd(1280, 720, 197, 'tl', 'op-bd')
              + qd(0, 720, 138, 'tr', 'op-db') + qd(276, 720, 136, 'tl', 'op-bd') + '</svg>')

LOTUS = ('<svg class="layer mir" viewBox="0 0 1280 720" aria-hidden="true">'
         + qd(0, 720, 198, 'tr', 'op-wb') + qd(0, 540, 198, 'tr', 'op-wb') + qd(396, 540, 198, 'tl', 'op-bw')
         + qd(460, 720, 262, 'tl', 'op-bw') + '</svg>')

# الدرج في الشريحة 12: منطقة بيضاء بدرجات + أربع درجات على شكل L (مداس ثم قائم صاعد)
STAIRS = ('<svg class="layer mir" viewBox="0 0 1280 720" aria-hidden="true">'
          '<rect width="1280" height="720" fill="#0A1441"/>'
          '<path d="M0,0 H1092 V187 H881 V325 H669 V463 H458 V600 H0 Z" fill="#fff"/>'
          '<rect x="458" y="517" width="54" height="170" fill="#0C1A55" opacity=".7"/><rect x="669" y="379" width="54" height="300" fill="#0D1B57" opacity=".7"/><rect x="881" y="241" width="54" height="170" fill="#0D1B57" opacity=".7"/>'
          '<path d="M458,463 H512 V630 Q512,655 487,655 H458 Z" fill="url(#op-r1)"/>'
          '<path d="M0,600 H458 V655 H0 Z" fill="url(#op-t1)"/>'
          '<path d="M669,379 H722 V492 Q722,517 697,517 H669 Z" fill="url(#op-r2)"/>'
          '<path d="M483,463 H669 V517 H458 V488 Q458,463 483,463 Z" fill="url(#op-t2)"/>'
          '<path d="M881,241 H935 V354 Q935,379 910,379 H881 Z" fill="url(#op-r1)"/>'
          '<path d="M694,325 H881 V379 H669 V350 Q669,325 694,325 Z" fill="url(#op-t3)"/>'
          '<path d="M1092,0 H1147 V216 Q1147,241 1122,241 H1092 Z" fill="url(#op-r2)"/>'
          '<path d="M906,187 H1092 V241 H881 V212 Q881,187 906,187 Z" fill="url(#op-t2)"/>'
          '</svg>')

ARROW = ('<svg class="layer mir" viewBox="0 0 1280 720" aria-hidden="true">'
         '<path d="M40,564 H1212 L1234,605.5 L1212,647 H40 Z" fill="url(#op-arr)"/>'
         '<path d="M1222,571 H1243 L1262,605.5 L1243,640 H1222 L1241,605.5 Z" fill="#2B37DB"/></svg>')


def head(n):
    return ('<p class="co">§CO§</p><h1 class="ttl"><span class="lt">§PRE§</span>§T%d§<span class="lt">§POST§</span></h1>' % n) + DECO


def chev(x, y, color=''):
    return '<div class="chev" style="top:%dpx;inset-inline-start:%dpx;%s">%s</div>' % (y, x, color, IC['chev'])


# ----- الشرائح -----
S1 = (COVER_SHAPES
      + ic('logo', 'logo', '') + '<p class="lg">§LOGO1§<br>§LOGO2§</p>'
      + '<h1 class="ct">§C1§<br>§C2§</h1><p class="sub">§C3§</p><div class="hr"></div>'
      + '<p class="tx" style="inset-inline-start:37px">§CT1§<br>§CT2§</p><p class="tx" style="inset-inline-start:347px">§CT1§<br>§CT2§</p>')


def ag(n, x, y):
    return '<div class="ag" style="top:%dpx;inset-inline-start:%dpx"><p class="n">0%d</p><h2>§TOPIC§</h2><p>§IDT§</p></div>' % (y, x, n)


S2 = (head(2) + LOTUS + '<p class="desc">§D2§</p>'
      + ag(1, 561, 148) + ag(2, 561, 318) + ag(3, 561, 501) + ag(4, 932, 148) + ag(5, 932, 318) + ag(6, 932, 501)
      + ''.join('<div class="hr" style="top:%dpx;inset-inline-start:%dpx"></div>' % (y, x) for x in (561, 932) for y in (284, 466)))

S3 = (head(3) + '<div class="msbox"></div>'
      + '<div class="bar"><p>§HS§</p></div>'
      + ''.join('<p class="st" style="top:%dpx">%s</p><p class="tx" style="top:%dpx">§IDT2§<br>§SMP§</p>' % (t, v, t2) for t, v, t2 in ((374, '§N31§', 378), (483, '§N32§', 486), (587, '§N33§', 590)))
      + '<div class="hr" style="top:458px"></div><div class="hr" style="top:564px"></div>'
      + '<div class="tab"></div><div class="pill"><h2>§KM§</h2></div>'
      + ''.join(ic('star', 'star', 'top:%dpx' % (y - 13)) + '<p class="tx ms" style="top:%dpx">§IDT2§</p>' % (y - 12) for y in (180, 242, 307))
      + '<p class="hd chh">§HPH§</p><svg class="layer" id="c3" viewBox="0 0 1280 720" aria-hidden="true"></svg>')


def qc(x, y, v):
    return '<div class="qc" style="top:%dpx;inset-inline-start:%dpx"><p class="v">%s</p><div class="ln"></div><p>§IDT1§<br>§IDT1B§</p>%s</div>' % (y, x, v, ic('upc', 'ic', ''))


S4 = (head(4) + '<p class="desc">§D4§</p><div class="bar"><p>§HS§</p></div>'
      + '<p class="num n2" style="inset-inline-start:44px">01</p><p class="num n2" style="inset-inline-start:353px">02</p>'
      + '<p class="hd" style="inset-inline-start:45px">§HH§</p><p class="hd" style="inset-inline-start:354px">§HH§</p>'
      + '<p class="tx" style="inset-inline-start:45px">§IDT2§<br>§SMP§</p><p class="tx" style="inset-inline-start:354px">§IDT2§<br>§SMP§</p>'
      + qc(720, 91, '§N41§') + qc(985, 91, '§N42§') + qc(720, 397, '§N43§') + qc(985, 397, '§N44§'))


def kc(x, y, w, h, cls, body):
    return '<div class="kc %s" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx">%s</div>' % (cls, y, x, w, h, body)


S5 = (head(5)
      + kc(35, 178, 250, 250, '" style="background:var(--sky)', '')  # يُستبدل أدناه
      )
S5 = (head(5)
      + '<div class="kc" style="top:178px;inset-inline-start:35px;width:250px;height:250px;background:var(--sky)">'
      + '<p class="hd" style="top:25px">§HH§</p><p class="num" style="top:70px">125</p><p class="sm" style="top:108px">§ITH§</p><div class="kl" style="top:144px"></div>'
      + '<p class="num" style="top:164px">17.6K</p><p class="sm" style="top:202px">§ITH§</p></div>'
      + '<div class="kc dk" style="top:435px;inset-inline-start:35px;width:250px;height:250px">'
      + '<p class="hd" style="top:29px">§HH§</p><p class="num" style="top:74px">4,500</p><p class="sm" style="top:112px">§ITH§</p><div class="kl" style="top:148px"></div>'
      + '<p class="num" style="top:168px">750K</p><p class="sm" style="top:206px">§ITH§</p></div>'
      + '<div class="kc" style="top:178px;inset-inline-start:936px;width:309px;height:143px;background:var(--sky);border-radius:12px">'
      + '<p class="hd" style="top:25px;inset-inline-start:24px">§HH§</p>' + ic('tri', 'ic', 'top:17px;inset-inline-start:257px;width:34px;height:34px;color:var(--navy)')
      + '<p class="num" style="top:70px;inset-inline-start:24px">125</p><p class="sm" style="top:108px;inset-inline-start:25px">§ITH§</p></div>'
      + '<div class="kc" style="top:334px;inset-inline-start:936px;width:309px;height:351px;background:#F2F2F2;border-radius:12px">'
      + '<p class="hd" style="top:35px;inset-inline-start:24px">§HH§</p>' + ic('chkw', 'ic', 'top:28px;inset-inline-start:258px;width:32px;height:32px;color:#FFBE45')
      + '<p class="num" style="top:83px;inset-inline-start:24px">125</p><p class="sm" style="top:121px;inset-inline-start:25px">§ITH§</p>'
      + '<div class="kl" style="top:162px;inset-inline-start:22px;width:265px"></div>'
      + '<p class="num gtxt" style="top:248px;inset-inline-start:54px;width:200px">125</p><p class="sm gtxt" style="top:281px;inset-inline-start:54px;width:200px">§ITH§</p></div>'
      + '<div class="lgd"><span><i style="background:#0A1442"></i>§SER1§</span><span><i style="background:#7692FF"></i>§SER2§</span><span><i style="background:#AED1FB"></i>§SER3§</span></div>'
      + '<p class="hd" style="top:447px;inset-inline-start:340px">§HH§</p>'
      + '<svg class="layer" id="c5" viewBox="0 0 1280 720" aria-hidden="true"></svg>')


def orow(y, icon, label, val):
    return (ic(icon, 'ic', 'top:%dpx' % (y + 15)) + '<p class="ol" style="top:%dpx">%s</p><p class="num" style="top:%dpx">%s</p>' % (y, label, y + 26, val))


S6 = (head(6)
      + '<div class="oc fb" style="inset-inline-start:36px;background:linear-gradient(#DAE0FA,#EEF0FA 55%,rgb(255 255 255 / 0) 98%)"><p class="hd">§HP1§<br>§HP2§</p>'
      + orow(109, 'brief', '§ITH§', '1.35M') + '<div class="kl" style="top:190px"></div>' + orow(212, 'bars', '§ITH§', '5.5%') + '<div class="kl" style="top:298px"></div>' + orow(317, 'gears', '§ITH§', '§U350§') + '</div>'
      + '<div class="oc c2 fb" style="inset-inline-start:346px;background:linear-gradient(#C8D3FF,#E3E8FF 55%,rgb(255 255 255 / 0) 98%)"><p class="hd">§HP1§<br>§HP2§</p>'
      + orow(109, 'watch', '§ITH§', '§MINS§') + '<div class="kl" style="top:190px"></div>' + orow(212, 'mega', '§ITH§', '50K') + '<div class="kl" style="top:298px"></div>' + orow(317, 'inbox', '§ITH§', '82%') + '</div>'
      + '<div class="oc fb" style="inset-inline-start:655px;background:linear-gradient(#ACD2F7,#E6F0FC 70%,rgb(255 255 255 / 0) 98%)"><p class="hd">§HP1§<br>§HP2§</p></div>'
      + '<div class="oc c4 fb" style="inset-inline-start:965px"><p class="hd">§HP1§<br>§HP2§</p>'
      + ''.join(ic('chkn', 'chk', 'top:%dpx;inset-inline-start:18px' % y) + '<p class="tx" style="top:%dpx">§IDT3§<br>§IDT3B§</p>' % (y - 1) for y in (104, 200, 294)) + '</div>'
      + '<svg class="layer" id="c6" viewBox="0 0 1280 720" aria-hidden="true"></svg>'
      + chev(679, 589) + '<p class="bl" style="top:587px">§IDT2§</p>' + chev(679, 631) + '<p class="bl" style="top:629px">§IDT2§</p>')


def pcard(x, color, tabc, pillx, icon, chx, txx):
    return ('<div class="pc fb" style="inset-inline-start:%dpx;--bc:%s"></div>' % (x, color)
            + '<div class="pcirc" style="inset-inline-start:%dpx;background:%s">%s</div>' % (x + 150, color, IC[icon])
            + '<div class="tab" style="inset-inline-start:%dpx;background:%s"></div>' % (pillx, tabc)
            + '<div class="pill" style="inset-inline-start:%dpx;background:%s"><h2>§HH§</h2></div>' % (pillx, color)
            + ''.join(chev(chx, y - 8) + '<p class="tx" style="top:%dpx;inset-inline-start:%dpx">§IDT2§<br>§SMP§</p>' % (y - 13, txx) for y in (429, 519, 617)))


S7 = (head(7) + '<p class="desc">§D7§</p>'
      + pcard(36, '#0A1442', '#091441', 12, 'watch', 61, 98)
      + pcard(451, '#7692FF', '#0127BA', 427, 'gears', 484, 521)
      + pcard(862, '#1B2CC0', '#162093', 838, 'gantt', 897, 933))
S7 = S7.replace('<div class="pill" style="inset-inline-start:12px;background:#0A1442">', '<div class="pill" style="inset-inline-start:12px;background:linear-gradient(var(--to-end),#0A1442,#132A72)">')


def util(y, title_key, color, fade):
    return ('<div class="rc fb" style="top:%dpx;inset-inline-start:423px;width:830px;height:%dpx;--bc:%s;--fm:linear-gradient(var(--to-end),#000 55%%,transparent 98%%)">' % (y, fade, color)
            + '<p class="hd" style="top:33px;inset-inline-start:22px">§%s§</p>' % title_key
            + '<p class="num" style="top:79px;inset-inline-start:21px">72% <span class="up">↑</span></p>'
            + '<p class="lb" style="top:139px;inset-inline-start:22px;line-height:25px">§IY1§<br>§IY2§</p>'
            + '<div class="vl" style="top:74px;height:122px;inset-inline-start:209px"></div>'
            + '<p class="lb b" style="top:104px;inset-inline-start:217px">§PLN§</p><p class="pv c" style="top:144px;inset-inline-start:217px">89%</p>'
            + '<div class="vl d" style="top:106px;height:78px;inset-inline-start:364px"></div>'
            + '<p class="lb b" style="top:104px;inset-inline-start:367px">§UPL§</p><p class="pv c" style="top:144px;inset-inline-start:367px">72%</p>'
            + '<div class="vl" style="top:74px;height:122px;inset-inline-start:527px"></div>'
            + '<div class="bt" style="top:101px"><ul><li>§IDT2§</li><li>§SMP§</li></ul></div></div>')


S8 = (head(8)
      + '<div class="rc fb" style="top:186px;inset-inline-start:40px;width:367px;height:510px;--bc:#8BA0EE;--fm:linear-gradient(to bottom,#000 50%,transparent 98%)">'
      + '<p class="hd" style="top:33px;inset-inline-start:20px">§WU§</p>'
      + '<p class="num" style="top:79px;inset-inline-start:19px">72% <span class="up">↑</span></p>'
      + '<p class="lb" style="top:78px;inset-inline-start:155px;line-height:24px">§IY1§<br>§IY2§</p>'
      + '<div class="hr" style="top:151px;inset-inline-start:21px;width:325px"></div>'
      + '<p class="lb" style="top:168px;inset-inline-start:21px">§PLN§</p><p class="lb" style="top:168px;inset-inline-start:186px">§WRK§</p>'
      + '<p class="pv" style="top:207px;inset-inline-start:20px">89%</p><p class="pv" style="top:207px;inset-inline-start:185px">72%</p>'
      + '<div class="hr" style="top:257px;inset-inline-start:21px;width:325px"></div>'
      + '<p class="hd" style="top:276px;inset-inline-start:21px;font-size:18px">§HH§</p></div>'
      + util(186, 'EU', '#2A35B5', 234) + util(433, 'IU', '#F5C04B', 230)
      + '<svg class="layer" id="c8" viewBox="0 0 1280 720" aria-hidden="true"></svg>')
S8 = S8.replace('util-placeholder', '')


def qtile(x, sq, bg, hc, icon):
    return ('<div class="qt" style="inset-inline-start:%dpx;background:%s"><div class="sq" style="background:%s">%s</div><h2 style="color:%s">§HH§</h2></div>' % (x, bg, sq, IC[icon], hc))


S9 = (head(9)
      + qtile(35, '#0A1442', '#DCE1FA', '#0A1442', 'gears') + qtile(448, '#7692FF', '#E2E7FF', '#7692FF', 'warn') + qtile(862, '#1B2CC0', '#CDD3F8', '#1B2CC0', 'hand')
      + '<svg class="layer" id="c9" viewBox="0 0 1280 720" aria-hidden="true"></svg>'
      + '<p class="num gtxt" style="top:415px;inset-inline-start:953px;width:200px;font-size:30px;line-height:36px">125</p><p class="sm gtxt" style="top:463px;inset-inline-start:953px;width:200px;font-size:15px;line-height:18px;position:absolute;color:var(--text)">§ITH§</p>'
      + ''.join('<div class="hr" style="inset-inline-start:%dpx"></div>' % x for x in (35, 455, 864))
      + ''.join(chev(x, 590) + '<p class="tx" style="top:587px;inset-inline-start:%dpx">§IDT2§</p>' % (x + 28) + chev(x, 632) + '<p class="tx" style="top:629px;inset-inline-start:%dpx">§SMP§</p>' % (x + 28) for x in (36, 453, 876)))

S10 = (head(10)
       + '<div class="seg a"><h2>§HH§</h2></div><div class="seg b"><h2>§HH§</h2></div><div class="seg c"><h2>§HH§</h2></div><div class="seg d"><h2>§HH§</h2></div>'
       + '<div class="cb fb"></div><p class="hd" style="top:306px;inset-inline-start:54px">§CPI§</p>'
       + ''.join(ic('minus', 'mn', 'inset-inline-start:%dpx' % x) + '<p class="hd2" style="inset-inline-start:%dpx">§HH§</p><p class="tx" style="inset-inline-start:%dpx">§IDT2§<br>§SMP§</p>' % (x, x) for x in (54, 361, 669, 977))
       + ARROW + '<p class="hd sf">§SF§</p><p class="sft">§SFT§</p>')


def card11(x, cls, title, marks):
    rows = ''
    for y in (276, 366, 464):
        if marks == 'chk':
            rows += ic('chkw', 'chk', 'top:%dpx;color:var(--navy)' % (y - 178 + 0)) + '<p class="tx" style="top:%dpx">§IDT2§<br>§SMP§</p>' % (y - 178)
        else:
            rows += '<div class="chev" style="top:%dpx">%s</div><p class="tx" style="top:%dpx">§IDT2§<br>§SMP§</p>' % (y - 178 + 4, IC['chev'], y - 178)
    return '<div class="ic11 %s" style="inset-inline-start:%dpx"><h2>§%s§</h2><div class="ul"></div>%s</div>' % (cls, x, title, rows)


S11 = (head(11) + '<div class="tl"></div>'
       + '<div class="dot" style="inset-inline-start:417px;background:var(--navy)"></div><div class="dot" style="inset-inline-start:829px;background:var(--peri)"></div><div class="dot" style="inset-inline-start:1243px;background:var(--yellow)"></div>'
       + card11(36, 'a', 'KFA', 'chev') + card11(448, 'b', 'OO', 'chev') + card11(862, 'c', 'II', 'chk')
       + '<div class="mo"><p class="hd">§MO1§<br>§MO2§</p>'
       + ''.join('<div class="it" style="inset-inline-start:%dpx">%s<p>§IYT§</p></div>' % (x - 35, '<div class="ic%s">' % (' flip' if i == 'ffwd' else '') + IC[i] + '</div>') for x, i in ((211, 'money'), (454, 'cbox'), (697, 'stars'), (940, 'ffwd')))
       + '</div>')
S11 = S11.replace('class="mo"><p class="hd">', 'class="mo"><p class="hd">')

S12 = (STAIRS + '<p class="co">§CO§</p><h1 class="ttl">§NP1§<br><span class="lt">§NP2§</span></h1>' + '<p class="desc">§D12§</p>'
       + ''.join('<p class="hd" style="top:%dpx;inset-inline-start:%dpx">§HH§</p><p class="tx" style="top:%dpx;inset-inline-start:%dpx">§IDT2§<br>§SMP§</p>' % (hy, x, hy + 46, x) for x, hy in ((168, 485), (393, 346), (619, 206), (825, 70)))
       + ''.join('<p class="sn" style="top:%dpx;inset-inline-start:%dpx">%s</p>' % (y, x, n) for x, y, n in ((410, 611, '01'), (620, 472, '02'), (830, 335, '03'), (1043, 198, '04')))
       + '<p class="hd" style="top:444px;inset-inline-start:837px;color:#fff">§HH§</p>'
       + '<p class="big"><bdi dir="ltr">+17.8<small>%</small></bdi></p><p class="rt">§IDT2§<br>§SMP§</p>')

S13 = (END_SHAPES + '<p class="co">§BN§</p><h1 class="ty">§TY§</h1><p class="cw">§CWU§</p><p class="desc">§D13§</p>'
       + ''.join('<div class="ci" style="top:%dpx;inset-inline-start:%dpx">%s</div>' % (y - 34, x - 34, IC[i]) for x, y, i in ((70, 434, 'mail'), (364, 434, 'globe'), (677, 437, 'phone')))
       + ''.join('<p class="hd" style="inset-inline-start:%dpx">§%s§</p><p class="tx" style="inset-inline-start:%dpx">§IDT2§</p>' % (x, k, x) for x, k in ((37, 'EM'), (335, 'WS'), (646, 'CT')))
       + ic('logo', 'logo', '') + '<p class="lg">§LOGO1§<br>§LOGO2§</p>')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]
# الأرقام الحرفية داخل <bdi dir="ltr"> حتى لا ينقلب ترتيبها في العربية
import re as _re
SLIDES = [_re.sub(r'>(\+?\d[\d.,]*(?:%|K|M)?)( ?)<', r'><bdi dir="ltr">\1</bdi>\2<', h) for h in SLIDES]

# ----- الرسوم البيانية: SVG بإحداثيات الإطار، تُعكس أفقيًا للعربية (الفئة الأولى في جهة البداية) -----
B2 = [{'color': '#0A1442', 'values': [4.3, 2.5, 3.5, 4.5]}, {'color': '#7692FF', 'values': [2.4, 4.4, 1.8, 2.8]}]
M = {'ar': ['ش1', 'ش2', 'ش3', 'ش4'], 'en': ['M1', 'M2', 'M3', 'M4']}
JSON_BLOCKS = {
    'chart-data': {l: {'labels': M[l], 'max': 6, 'step': 2, 'series': [{'color': '#0A1442', 'values': [4.3, 2.5, 3.5, 4.5]}, {'color': '#C8D3FF', 'values': [2.4, 4.4, 1.8, 2.8]}]} for l in ('ar', 'en')},
    'chart-data-2': {l: {'labels': {'ar': ['الربع 1', 'الربع 2', 'الربع 3', 'الربع 4'], 'en': ['Q1 YEAR', 'Q2 YEAR', 'Q3 YEAR', 'Q4 YEAR']}[l], 'max': 6, 'step': 2,
                         'series': [{'color': '#0A1442', 'values': [4.3, 2.5, 3.5, 4.5]}, {'color': '#7692FF', 'values': [2.4, 4.4, 1.8, 2.8]}, {'color': '#AED1FB', 'values': [2, 2, 3, 5]}]} for l in ('ar', 'en')},
    'chart-data-3': {l: {'labels': M[l], 'max': 6, 'step': 2, 'series': B2} for l in ('ar', 'en')},
    'chart-data-4': {'value': 125, 'max': 220, 'color': '#FFBE45', 'track': '#FFFFFF'},
    'chart-data-5': {l: {'labels': {'ar': ['البند 1', 'البند 2'], 'en': ['Item 1', 'Item 2']}[l], 'max': 600, 'step': 150, 'colors': ['#C7D9F1', '#1B2CC0'], 'values': [350, 450]} for l in ('ar', 'en')},
    'chart-data-6': {l: {'labels': M[l], 'max': 6, 'step': 2, 'series': B2} for l in ('ar', 'en')},
    'chart-data-7': {l: {'labels': M[l], 'max': 6, 'step': 2, 'series': B2} for l in ('ar', 'en')},
    'chart-data-8': {l: {'labels': M[l], 'max': 6, 'step': 2, 'series': B2} for l in ('ar', 'en')},
    'chart-data-9': {'value': 125, 'max': 220, 'color': '#FFBE45', 'track': '#F2F2F2'},
}

EXTRA_SCRIPT = r"""  // ----- الرسوم: أعمدة مجمّعة، خطوط، مقياس نصف دائري. X() يعكس الإحداثي الأفقي للعربية -----
  var NS = 'http://www.w3.org/2000/svg';
  function J(id) { return JSON.parse(document.getElementById(id).textContent); }
  function E(tag, a, p) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function X(x) { return RTL ? 1280 - x : x; }
  function T(s, x, y, txt, anchor, o) { var t = E('text', { x: x, y: y, 'text-anchor': anchor, 'dominant-baseline': 'central', 'font-size': o.fs || 15, fill: o.lc || '#595959', 'font-family': 'inherit' }, s); t.textContent = txt; }
  // محور واحد: خطوط الشبكة وقيمها وأسماء الفئات
  function axis(s, d, o) {
    for (var v = 0; v <= d.max + 1e-9; v += d.step) {
      var y = o.yb - v / d.max * (o.yb - o.yt);
      E('line', { x1: X(o.x0), x2: X(o.x1), y1: y, y2: y, stroke: o.grid || '#D9D9D9', 'stroke-width': 1 }, s);
      T(s, X(o.x0 - (o.lg || 14)), y, String(v), RTL ? 'start' : 'end', o);
    }
    var n = d.labels.length, cw = (o.x1 - o.x0) / n, c = [];
    d.labels.forEach(function (lb, i) { c.push(o.x0 + (i + .5) * cw); T(s, X(c[i]), o.cy, lb, 'middle', o); });
    return c;
  }
  function Y(d, o, v) { return o.yb - v / d.max * (o.yb - o.yt); }
  function bars(id, sid, o) {
    var d = J(id), s = document.getElementById(sid), c = axis(s, d, o), ser = d.series || [{ values: d.values, colors: d.colors }];
    var ns = ser.length, tw = ns * o.bw + (ns - 1) * (o.gap || 0);
    c.forEach(function (cx, i) {
      ser.forEach(function (sr, k) {
        var xl = cx - tw / 2 + k * (o.bw + (o.gap || 0)), v = sr.values[i];
        E('rect', { x: RTL ? 1280 - xl - o.bw : xl, y: Y(d, o, v), width: o.bw, height: Y(d, o, 0) - Y(d, o, v), fill: sr.color || sr.colors[i] }, s);
      });
    });
  }
  function lines(id, sid, o) {
    var d = J(id), s = document.getElementById(sid), c = axis(s, d, o);
    d.series.forEach(function (sr) {
      var pts = c.map(function (cx, i) { return X(cx) + ',' + Y(d, o, sr.values[i]); });
      E('polyline', { points: pts.join(' '), fill: 'none', stroke: sr.color, 'stroke-width': 2.6, 'stroke-linejoin': 'round' }, s);
      c.forEach(function (cx, i) { E('circle', { cx: X(cx), cy: Y(d, o, sr.values[i]), r: o.r || 6, fill: sr.color }, s); });
    });
  }
  // مقياس نصف دائري: الامتلاء يبدأ من جهة البداية
  function gauge(id, sid, o) {
    var d = J(id), s = document.getElementById(sid), f = Math.max(0, Math.min(1, d.value / d.max));
    function P(a, r) { return [X(o.cx + r * Math.cos(a)), o.cy - r * Math.sin(a)]; }
    function ring(a0, a1, fill) {
      var sw = RTL ? 0 : 1, p0 = P(a0, o.R), p1 = P(a1, o.R), p2 = P(a1, o.r), p3 = P(a0, o.r);
      E('path', { d: 'M' + p0 + ' A' + o.R + ',' + o.R + ' 0 0 ' + sw + ' ' + p1 + ' L' + p2 + ' A' + o.r + ',' + o.r + ' 0 0 ' + (1 - sw) + ' ' + p3 + ' Z', fill: fill }, s);
    }
    var av = Math.PI * (1 - f);
    ring(Math.PI, 0, d.track); ring(Math.PI, av, d.color);
    var n0 = P(av, o.r - 4), n1 = P(av, o.R + 12);
    E('line', { x1: n0[0], y1: n0[1], x2: n1[0], y2: n1[1], stroke: '#0A1442', 'stroke-width': 1.4 }, s);
  }
  bars('chart-data', 'c3', { x0: 823, x1: 1230, yt: 446, yb: 645, cy: 669, bw: 29, lg: 16 });
  bars('chart-data-2', 'c5', { x0: 363, x1: 912, yt: 214, yb: 369, cy: 392, bw: 23, gap: 8, lg: 16 });
  lines('chart-data-3', 'c5', { x0: 363, x1: 912, yt: 497, yb: 643, cy: 666, lg: 16 });
  gauge('chart-data-4', 'c5', { cx: 1083, cy: 645, R: 125, r: 77 });
  bars('chart-data-5', 'c6', { x0: 720, x1: 906, yt: 297, yb: 512, cy: 536, bw: 45, grid: '#FFFFFF', lg: 16 });
  bars('chart-data-6', 'c8', { x0: 83, x1: 383, yt: 507, yb: 639, cy: 662, bw: 21, lg: 14 });
  bars('chart-data-7', 'c9', { x0: 64, x1: 402, yt: 294, yb: 493, cy: 517, bw: 24, lg: 16 });
  lines('chart-data-8', 'c9', { x0: 480, x1: 819, yt: 294, yb: 493, cy: 517, lg: 16 });
  gauge('chart-data-9', 'c9', { cx: 1053, cy: 496, R: 180, r: 130 });
"""

STR = {
    'ar': {
        'CO': 'اسم شركتك هنا', 'PRE': 'شريحة ', 'POST': '',
        'LOGO1': 'شعار', 'LOGO2': 'شركتك هنا',
        'C1': 'التقرير', 'C2': 'التشغيلي', 'C3': 'قالب عرض تقديمي', 'CT1': 'أدخل النص المطلوب هنا.', 'CT2': 'هذا نص توضيحي.',
        'T2': '<b>جدول الأعمال</b>', 'D2': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'TOPIC': 'موضوع نائب', 'IDT': 'أدخل النص المطلوب هنا.',
        'T3': '<b>الملخص التنفيذي</b>', 'HS': 'أدخل عبارة العنوان هنا حول موضوعك.',
        'N31': '<bdi dir="ltr">25+</bdi>', 'N32': '<bdi dir="ltr">560K+</bdi>', 'N33': '<bdi dir="ltr">$4.5B</bdi>',
        'IDT2': 'أدخل النص المطلوب هنا.', 'SMP': 'هذا نص توضيحي.', 'KM': 'المعالم الرئيسية', 'HPH': 'عنوان نائب',
        'T4': '<b>نظرة عامة على العمليات</b>', 'D4': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.', 'HH': 'العنوان هنا',
        'N41': '<bdi dir="ltr">77%</bdi>', 'N42': '<bdi dir="ltr">8.5/10</bdi>', 'N43': '<bdi dir="ltr">88%</bdi>', 'N44': '<bdi dir="ltr">300+</bdi>',
        'IDT1': 'أدخل النص', 'IDT1B': 'المطلوب هنا.',
        'T5': '<b>لوحة مؤشرات الأداء التشغيلي</b>', 'ITH': 'أدخل النص هنا', 'SER1': 'السلسلة 1', 'SER2': 'السلسلة 2', 'SER3': 'السلسلة 3',
        'T6': '<b>مخرجات الإنتاج أو الخدمة</b>', 'HP1': 'عنوان', 'HP2': 'نائب', 'U350': '<bdi dir="ltr">350K</bdi> وحدة', 'MINS': '15 دقيقة',
        'IDT3': 'أدخل النص', 'IDT3B': 'المطلوب هنا.',
        'T7': '<b>كفاءة العمليات</b>', 'D7': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'T8': '<b>استغلال الموارد</b>', 'WU': 'استغلال القوى العاملة', 'EU': 'استغلال المعدات', 'IU': 'استغلال البنية التحتية',
        'IY1': 'أدخل النص', 'IY2': 'المطلوب هنا.', 'PLN': 'المخطط', 'WRK': 'المُنجَز', 'UPL': 'غير المخطط',
        'T9': '<b>أداء الجودة</b>',
        'T10': '<b>التحديات التشغيلية</b>', 'CPI': 'مشكلات الأداء الشائعة', 'SF': 'التركيز الاستراتيجي:',
        'SFT': 'أدخل النص المطلوب هنا. | هذا نص توضيحي. | هذا نص توضيحي. | أدخل النص المطلوب هنا.',
        'T11': '<b>مبادرات تحسين العمليات</b>', 'KFA': 'مجالات التركيز الرئيسية', 'OO': 'التحسين التشغيلي', 'II': 'التحسينات المنفّذة',
        'MO1': 'نتائج', 'MO2': 'قابلة للقياس', 'IYT': 'أدخل النص هنا.',
        'NP1': 'الخطة التشغيلية', 'NP2': 'للفترة القادمة', 'D12': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'BN': 'اسم نشاطك التجاري هنا', 'TY': 'شكرًا لكم', 'CWU': 'تواصل معنا',
        'D13': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك. هذا نص توضيحي.',
        'EM': 'البريد الإلكتروني', 'WS': 'الموقع الإلكتروني', 'CT': 'الاتصال',
    },
    'en': {
        'CO': 'YOUR COMPANY NAME HERE', 'PRE': '', 'POST': ' SLIDE',
        'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE',
        'C1': 'OPERATIONAL', 'C2': 'REPORT', 'C3': 'PRESENTATION TEMPLATE', 'CT1': 'Insert desired text here.', 'CT2': 'This is a sample text.',
        'T2': 'AGENDA', 'D2': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'TOPIC': 'Topic Placeholder', 'IDT': 'Insert desired text here.',
        'T3': 'EXECUTIVE SUMMARY', 'HS': 'Insert your heading statement here about your topic.',
        'N31': '25+', 'N32': '560K+', 'N33': '$4.5B',
        'IDT2': 'Insert your desired text here.', 'SMP': 'This is a sample text.', 'KM': 'Key Milestones', 'HPH': 'Heading Placeholder',
        'T4': 'OPERATIONS OVERVIEW', 'D4': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.', 'HH': 'Heading Here',
        'N41': '77%', 'N42': '8.5/10', 'N43': '88%', 'N44': '300+',
        'IDT1': 'Insert desired', 'IDT1B': 'text here.',
        'T5': 'OPERATIONAL KPI DASHBOARD', 'ITH': 'Insert text here', 'SER1': 'Series 1', 'SER2': 'Series 2', 'SER3': 'Series 3',
        'T6': 'PRODUCTION OR SERVICE OUTPUT', 'HP1': 'Heading', 'HP2': 'Placeholder', 'U350': '350K Units', 'MINS': '15 mins',
        'IDT3': 'Insert your desired', 'IDT3B': 'text here.',
        'T7': 'PROCESS EFFICIENCY', 'D7': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'T8': 'RESOURCE UTILIZATION', 'WU': 'Workforce  Utilization', 'EU': 'Equipment Utilization', 'IU': 'Infrastructure  Utilization',
        'IY1': 'Insert your', 'IY2': 'desired text here.', 'PLN': 'Planned', 'WRK': 'Worked', 'UPL': 'Unplanned',
        'T9': 'QUALITY PERFORMANCE',
        'T10': 'OPERATIONAL CHALLENGES', 'CPI': 'Common Performance Issues', 'SF': 'Strategic  Focus:',
        'SFT': 'Insert your desired text here.| This is a sample text. | This is a sample text. | Insert your desired text here.',
        'T11': 'PROCESS IMPROVEMENT INITIATIVES', 'KFA': 'Key Focus Areas', 'OO': 'Operational  Optimization', 'II': 'Implemented  Improvements',
        'MO1': 'Measurable', 'MO2': 'Outcomes', 'IYT': 'Insert your text here.',
        'NP1': 'NEXT PERIOD', 'NP2': 'OPERATIONAL PLAN', 'D12': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'BN': 'YOUR BUSINESS NAME HERE', 'TY': 'Thank You', 'CWU': 'Connect With Us',
        'D13': 'Insert your desired text here. This is a sample text. A brief statement about your topic. This is a sample text.',
        'EM': 'EMAIL', 'WS': 'WEBSITE', 'CT': 'CONTACT',
    },
}
# في الإنجليزية: الجزء الغامق من العنوان داخل <b> كما في العربية
for k in ('T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8', 'T9', 'T10', 'T11'):
    STR['en'][k] = '<b>' + STR['en'][k] + '</b>'

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'ops', 'icon': '🏭',
    'name': 'التقرير التشغيلي', 'nameEn': 'Operational Report',
    'description': 'ثلاث عشرة شريحة: غلاف، جدول أعمال، ملخص، مؤشرات تشغيلية ورسوم، كفاءة وموارد وجودة، تحديات، خطة، ختام',
    'descriptionEn': '13 slides: cover, agenda, summary, KPI dashboards and charts, efficiency, resources, quality, challenges, plan',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'نظرة عامة على العمليات', 'titleEn': 'Operations Overview', 'needsData': True},
        {'title': 'لوحة مؤشرات الأداء التشغيلي', 'titleEn': 'Operational KPI Dashboard', 'needsData': True},
        {'title': 'مخرجات الإنتاج أو الخدمة', 'titleEn': 'Production or Service Output', 'needsData': True},
        {'title': 'كفاءة العمليات', 'titleEn': 'Process Efficiency'},
        {'title': 'استغلال الموارد', 'titleEn': 'Resource Utilization', 'needsData': True},
        {'title': 'أداء الجودة', 'titleEn': 'Quality Performance', 'needsData': True},
        {'title': 'التحديات التشغيلية', 'titleEn': 'Operational Challenges'},
        {'title': 'مبادرات تحسين العمليات', 'titleEn': 'Process Improvement Initiatives'},
        {'title': 'الخطة التشغيلية للفترة القادمة', 'titleEn': 'Next Period Operational Plan', 'needsData': True},
        {'title': 'الختام والتواصل', 'titleEn': 'Thank You / Contact'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والأشكال الزخرفية وغيّر النصوص والأرقام فقط؛ أرقام الرسوم والمقاييس في كتل JSON بالمعرّفات chart-data وchart-data-2 حتى chart-data-9.',
}
