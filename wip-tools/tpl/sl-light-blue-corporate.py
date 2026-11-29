# -*- coding: utf-8 -*-
# نموذج «شركات بالأزرق الفاتح»: اثنتا عشرة شريحة بأسلوب مؤسسي هادئ — غلاف بعنوان مفرّغ وبطاقة أرقام، نبذة، رؤية ورسالة،
# بيان المشكلة، الحل، القيمة المقترحة، الخدمات، المنهجية، فرصة السوق، دراسة حالة، الفريق، والتواصل.
KEY = 'sl-light-blue-corporate'
TITLE = {'ar': 'عرض مؤسسي بالأزرق الفاتح', 'en': 'Light Blue Corporate Presentation'}
COMMENT = 'نموذج «شركات بالأزرق الفاتح»: خلفية بيضاء بهالات خزامية باهتة، عناوين بتدرّج من الكحلي إلى الأزرق الفاتح، بطاقات بيضاء مدوّرة بظل خزامي ونقاط ثلاث، صور مكاتب بزوايا علوية مدوّرة. الصور التي تعلوها بطاقة في الأصل (الصنف fl) تُعكس في العربية حتى تبقى البطاقة فوق موضعها.'
VARS = '--ink: #111111; --tx: #1A1A1A; --accent: #2B43FF; --navy: #1E2290; --sky: #6F82F7; --dot: #A9B5FF; --div: #3645D4; --lav: #F3F3FF; --panel: #F7F7FF; --purple: #818EFF; --gd: 90deg; --bg: #FFFFFF;'

A = '/templates/freeform/sl-light-blue-corporate/assets/'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">',
         'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif", 'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif"}

STYLE = """  html[dir="rtl"] { --gd: 270deg; }
  .frame > * { position: absolute; margin: 0; }
  /* هالة خزامية باهتة في الخلفية */
  .glow { border-radius: 50%; background: radial-gradient(closest-side, #EFEFFF 0%, #F2F2FF 55%, rgb(243 243 255 / 0) 100%); }
  /* العنوان بتدرّج لكل سطر */
  .tt { font-size: 62px; font-weight: 700; line-height: 68px; letter-spacing: -0.5px; }
  .tt span { display: block; width: fit-content; background: linear-gradient(var(--gd), #1E2290 0%, #3743CC 45%, #6F82F7 100%); -webkit-background-clip: text; background-clip: text; color: transparent; padding-bottom: 4px; }
  html[lang="ar"] .tt { font-weight: 800; letter-spacing: 0; line-height: 74px; font-size: 60px; }
  .tx { font-size: 19px; line-height: 25.5px; color: var(--tx); }
  .sm { font-size: 17px; line-height: 22.5px; color: var(--tx); }
  html[lang="ar"] .tx { font-size: 19px; line-height: 27px; }
  html[lang="ar"] .sm { font-size: 17px; line-height: 23.5px; }
  .card { background: #fff; border-radius: 20px; box-shadow: 0 8px 26px rgb(90 100 255 / .2); }
  .ghost { background: var(--panel); border-radius: 44px; box-shadow: 0 8px 26px rgb(110 120 255 / .16); }
  .dots { display: flex; gap: 5px; }
  .dots i { width: 14px; height: 14px; border-radius: 50%; background: var(--dot); }
  .dots.s i { width: 11px; height: 11px; }
  .dots.f i { background: #E9EBFF; }
  .card > *, .ghost > * { position: absolute; margin: 0; }
  .h { font-size: 22px; font-weight: 700; line-height: 1.25; color: var(--ink); }
  .h2 { font-size: 25px; font-weight: 400; line-height: 1.25; color: var(--ink); }
  .lb { font-size: 17px; line-height: 1.3; color: var(--tx); }
  .big { font-size: 38px; font-weight: 700; line-height: 1.1; color: var(--accent); }
  .vl { width: 2px; background: var(--div); }
  .ic { width: 52px; height: 52px; color: var(--accent); }
  .ic svg { width: 100%; height: 100%; }
  img.ph { object-fit: cover; display: block; }
  /* صورة تعلوها بطاقة في الأصل: تُعكس في العربية لتبقى البطاقة المطبوعة تحت البطاقة المعكوسة */
  html[dir="rtl"] img.fl { transform: scaleX(-1); }
  html[dir="rtl"] .mir { transform: scaleX(-1); }

  /* 1 الغلاف */
  .s1 .logo { top: 92px; inset-inline-start: 64px; width: 74px; height: 80px; color: var(--purple); }
  .s1 .lgt { top: 108px; inset-inline-start: 172px; font-size: 17px; line-height: 26px; letter-spacing: 1.6px; color: var(--ink); }
  .s1 .big-t { top: 248px; inset-inline-start: 62px; font-size: 106px; font-weight: 600; line-height: 128px; color: transparent; -webkit-text-stroke: 1.2px #3F4BDC; letter-spacing: -1px; white-space: nowrap; }
  html[lang="ar"] .s1 .big-t { font-size: 120px; font-weight: 800; top: 222px; letter-spacing: 0; }
  .s1 .bar { top: 374px; inset-inline-start: 62px; width: 102px; height: 5px; border-radius: 3px; background: var(--accent); }
  .s1 .sub { top: 398px; inset-inline-start: 64px; font-size: 22px; letter-spacing: 2.6px; color: var(--ink); }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; font-size: 26px; top: 394px; }
  .s1 .tx { top: 510px; inset-inline-start: 64px; width: 270px; }
  .s1 .photo { top: 106px; inset-inline-start: 760px; width: 456px; height: 534px; border-radius: 52px 52px 0 0; }
  .s1 .stats { top: 493px; inset-inline-start: 400px; width: 600px; height: 112px; display: flex; align-items: center; }
  .s1 .st { position: relative; flex: 1; text-align: center; }
  .s1 .st b { display: block; font-size: 22px; font-weight: 700; line-height: 30px; color: var(--ink); }
  .s1 .st span { display: block; font-size: 17.5px; line-height: 26px; color: #3A49D6; }
  .s1 .st + .st { border-inline-start: 2px solid var(--div); }

  /* 2 نبذة عن الشركة */
  .s2 .tt { top: 182px; inset-inline-start: 83px; }
  .s2 .photo { top: 136px; inset-inline-start: 490px; width: 384px; height: 584px; border-radius: 50px 50px 0 0; }
  .s2 .card { top: 407px; inset-inline-start: 208px; width: 328px; height: 213px; }
  .s2 .card .lb { top: 28px; inset-inline-start: 24px; }
  .s2 .card .dots { top: 30px; inset-inline-end: 26px; }
  .s2 .card .big { top: 66px; inset-inline-start: 24px; }
  .s2 .card .sm { top: 125px; inset-inline-start: 24px; width: 290px; }
  .s2 .track { top: 236px; inset-inline-start: 826px; width: 279px; height: 32px; border-radius: 16px; background: #fff; box-shadow: 0 6px 18px rgb(90 100 255 / .14); }
  .s2 .fill { top: 236px; inset-inline-start: 826px; width: 238px; height: 32px; border-radius: 10px; background: var(--accent); }
  .s2 .arr { top: 244px; inset-inline-start: 1028px; width: 24px; height: 16px; color: #fff; }
  .s2 .pct { top: 279px; inset-inline-end: 227px; text-align: end; font-size: 21px; line-height: 28px; color: var(--accent); }
  .s2 .pl { top: 306px; inset-inline-end: 227px; text-align: end; font-size: 18px; line-height: 24px; color: var(--tx); }
  .s2 .p1 { top: 384px; inset-inline-start: 914px; width: 330px; }
  .s2 .p2 { top: 527px; inset-inline-start: 914px; width: 330px; }

  /* 3 الرؤية والرسالة */
  .s3 .tt { top: 156px; inset-inline-start: 88px; }
  .s3 .dots { top: 147px; inset-inline-start: 550px; }
  .s3 .tx { top: 351px; inset-inline-start: 81px; width: 530px; }
  .s3 .photo { top: 127px; inset-inline-start: 665px; width: 418px; height: 593px; border-radius: 46px 46px 0 0; }
  .s3 .ghost { top: 128px; inset-inline-start: 1141px; width: 300px; height: 640px; }
  .s3 .card { top: 455px; inset-inline-start: 88px; width: 648px; height: 227px; border-radius: 40px; }
  .s3 .card .vl { top: 32px; inset-inline-start: 327px; height: 163px; }
  .cols2 .c { position: absolute; width: 285px; }
  .cols2 .c .dots { position: static; margin-bottom: 22px; }
  .cols2 .c .h2 { margin: 0 0 10px; }
  .cols2 .c .sm { margin: 0; }
  .s3 .c1 { top: 48px; inset-inline-start: 28px; }
  .s3 .c2 { top: 48px; inset-inline-start: 351px; }

  /* 4 بيان المشكلة */
  .s4 .glow { opacity: .9; }
  .s4 .tt { top: 92px; inset-inline-start: 88px; }
  .s4 .tx { top: 281px; inset-inline-start: 88px; width: 480px; }
  .s4 .card.k { top: 431px; inset-inline-start: 88px; width: 495px; height: 212px; }
  .s4 .card.k .lb { top: 28px; inset-inline-start: 24px; }
  .s4 .card.k .dots { top: 30px; inset-inline-end: 24px; }
  .s4 .card.k .big { top: 66px; inset-inline-start: 24px; }
  .s4 .card.k .sm { top: 124px; inset-inline-start: 24px; width: 450px; }
  .s4 .trk { top: 141px; inset-inline-start: 655px; width: 20px; height: 475px; border-radius: 10px; background: #fff; box-shadow: 0 4px 14px rgb(90 100 255 / .18); }
  .s4 .thm { top: 167px; inset-inline-start: 652px; width: 27px; height: 90px; border-radius: 13px; background: var(--accent); }
  .s4 .g1 { top: 85px; inset-inline-start: 786px; width: 323px; height: 558px; }
  .s4 .g2 { top: 85px; inset-inline-start: 1167px; width: 300px; height: 558px; }
  .s4 .card.f { top: 120px; inset-inline-start: 735px; width: 302px; height: 174px; border-radius: 30px; }
  .s4 .card.f .h { top: 26px; inset-inline-start: 20px; }
  .s4 .card.f .dots { top: 33px; inset-inline-end: 40px; }
  .s4 .card.f .sm { top: 79px; inset-inline-start: 20px; width: 240px; }
  .it { width: 250px; }
  .it .h { margin: 0 0 14px; }
  .it .sm { margin: 0; }
  .s4 .i2 { top: 346px; inset-inline-start: 823px; }
  .s4 .i3 { top: 494px; inset-inline-start: 823px; }

  /* 5 الحل */
  .s5 .gt { top: -60px; inset-inline-start: 632px; width: 584px; height: 166px; border-radius: 50px; }
  .s5 .gb { top: 165px; inset-inline-start: 632px; width: 584px; height: 491px; border-radius: 40px; }
  .s5 .tt { top: 112px; inset-inline-start: 88px; font-size: 66px; line-height: 74px; }
  .s5 .dots { top: 231px; inset-inline-start: 438px; }
  .s5 .tx { top: 301px; inset-inline-start: 88px; width: 450px; }
  .s5 .photo { top: 408px; inset-inline-start: 88px; width: 466px; height: 248px; border-start-end-radius: 32px; border-start-start-radius: 0; }
  .s5 .card { top: 200px; inset-inline-start: 581px; width: 302px; height: 174px; border-radius: 30px; }
  .s5 .card .it { position: absolute; top: 34px; inset-inline-start: 27px; width: 240px; }
  .s5 .it .h { margin-bottom: 14px; }
  .s5 .i2 { top: 234px; inset-inline-start: 945px; }
  .s5 .i3 { top: 442px; inset-inline-start: 673px; }
  .s5 .i4 { top: 442px; inset-inline-start: 945px; }
  .s5 .ln { top: 599px; inset-inline-start: 680px; width: 433px; height: 2px; background: #3D49AF; }

  /* 6 القيمة المقترحة */
  .s6 .photo { top: 126px; inset-inline-start: 65px; width: 535px; height: 385px; border-radius: 34px 52px 0 0; }
  html[dir="rtl"] .s6 .photo { border-radius: 52px 34px 0 0; }
  .s6 .card { top: 510px; inset-inline-start: 44px; width: 600px; height: 112px; }
  .s6 .card .lb { top: 18px; inset-inline-start: 20px; }
  .s6 .card .big { top: 45px; inset-inline-start: 20px; font-size: 38px; }
  .s6 .card .vl { top: 27px; inset-inline-start: 295px; height: 58px; }
  .s6 .card .sm { top: 22px; inset-inline-start: 329px; width: 250px; }
  .s6 .tt { top: 158px; inset-inline-start: 681px; }
  .s6 .tx { top: 322px; inset-inline-start: 681px; width: 520px; }
  .s6 .trk { top: 441px; inset-inline-start: 733px; width: 22px; height: 223px; border-radius: 11px; background: #fff; box-shadow: 0 4px 14px rgb(90 100 255 / .2); }
  .s6 .thm { top: 442px; inset-inline-start: 731px; width: 26px; height: 90px; border-radius: 13px; background: var(--accent); }
  .s6 .it { width: 345px; }
  .s6 .i1 { top: 445px; inset-inline-start: 808px; }
  .s6 .i2 { top: 566px; inset-inline-start: 845px; }

  /* 7 الخدمات */
  .s7 .tt { top: 92px; inset-inline-start: 88px; }
  .s7 .photo { top: 64px; inset-inline-start: 751px; width: 529px; height: 592px; border-radius: 62px 0 0 0; }
  .s7 .pnl { top: 552px; inset-inline-start: 81px; width: 1118px; height: 220px; border-radius: 44px; background: rgb(247 247 255 / .92); box-shadow: 0 8px 26px rgb(110 120 255 / .14); }
  .s7 .card { top: 304px; width: 249px; height: 350px; }
  .s7 .card .ic { top: 37px; inset-inline-start: 18px; }
  .s7 .card .h { top: 132px; inset-inline-start: 17px; font-size: 24px; }
  .s7 .card .tx { top: 180px; inset-inline-start: 17px; width: 222px; }

  /* 8 المنهجية */
  .s8 .card { top: 163px; inset-inline-start: 138px; width: 659px; height: 127px; border-radius: 22px; }
  .s8 .card .tt { top: 28px; inset-inline-start: 36px; font-size: 62px; }
  .s8 .card .dots { top: 56px; inset-inline-end: 47px; }
  .s8 .p1 { top: 136px; inset-inline-start: 652px; width: 424px; height: 584px; border-radius: 54px 54px 0 0; }
  .s8 .p2 { top: 136px; inset-inline-start: 1114px; width: 166px; height: 584px; border-start-start-radius: 52px; }
  .s8 .vl { height: 308px; top: 356px; }
  .s8 .it { width: 240px; }
  .s8 .it .h { margin-bottom: 10px; }

  /* 9 فرصة السوق */
  .s9 .pa { top: 134px; inset-inline-start: 76px; width: 496px; height: 148px; border-start-start-radius: 14px; border-start-end-radius: 22px; border-end-end-radius: 44px; border-end-start-radius: 44px; }
  .s9 .pb { top: 320px; inset-inline-start: 76px; width: 496px; height: 400px; border-radius: 42px 42px 0 0; }
  .s9 .tt { top: 160px; inset-inline-start: 633px; }
  .s9 .dots { top: 193px; inset-inline-start: 1075px; }
  .s9 .card { top: 348px; inset-inline-start: 440px; width: 704px; height: 199px; border-radius: 22px; }
  .s9 .card .ic { top: 31px; width: 46px; height: 46px; }
  .s9 .card .sm { top: 96px; width: 200px; font-size: 18px; line-height: 22.5px; }
  .s9 .card .vl { top: 26px; height: 146px; }
  .s9 .tx { top: 577px; inset-inline-start: 640px; width: 520px; }

  /* 10 دراسة حالة */
  .s10 .pp { top: 0; inset-inline-start: 41px; width: 454px; height: 720px; background: var(--purple); box-shadow: -8px 0 16px rgb(0 0 0 / .06); }
  html[dir="rtl"] .s10 .pp { box-shadow: 8px 0 16px rgb(0 0 0 / .06); }
  .s10 .bez { top: 182px; inset-inline-start: 115px; width: 501px; height: 334px; border-radius: 14px 14px 0 0; background: #0E0E10; box-shadow: inset 0 0 0 2px #3A3A3E; }
  .s10 .scr { top: 199px; inset-inline-start: 124px; width: 483px; height: 309px; }
  .s10 .base { top: 512px; inset-inline-start: 82px; width: 567px; height: 20px; border-radius: 2px 2px 14px 14px; background: linear-gradient(#8A8A8E, #4A4A4E 60%, #2C2C2E); }
  .s10 .notch { top: 512px; inset-inline-start: 327px; width: 76px; height: 8px; border-radius: 0 0 8px 8px; background: #3B3B3F; }
  .s10 .tt { top: 138px; inset-inline-start: 713px; }
  .s10 .tx { top: 241px; inset-inline-start: 713px; width: 480px; }
  .s10 .card { top: 434px; inset-inline-start: 536px; width: 648px; height: 228px; border-radius: 22px; }
  .s10 .card .vl { top: 33px; inset-inline-start: 328px; height: 163px; }
  .s10 .c1 { top: 49px; inset-inline-start: 27px; }
  .s10 .c2 { top: 49px; inset-inline-start: 350px; }

  /* 11 الفريق */
  .s11 .pt { width: 136px; height: 144px; border-radius: 16px 16px 0 0; }
  .s11 .nm { width: 184px; height: 72px; border-radius: 12px; text-align: center; display: flex; flex-direction: column; justify-content: center; }
  .s11 .nm > * { position: static; }
  .s11 .nm b { font-size: 20px; line-height: 26px; color: var(--ink); }
  .s11 .nm i { font-size: 15px; line-height: 20px; color: var(--tx); }
  .s11 .tt { top: 140px; inset-inline-start: 795px; }
  .s11 .tx { top: 320px; inset-inline-start: 795px; width: 400px; }
  .s11 .btn { top: 535px; inset-inline-start: 795px; width: 274px; height: 57px; border-radius: 12px; background: var(--accent); color: #fff; font-size: 22px; font-weight: 700; display: grid; place-items: center; box-shadow: 0 8px 20px rgb(43 67 255 / .25); }

  /* 12 التواصل */
  .s12 .tt { top: 104px; inset-inline-start: 88px; }
  .s12 .tx { top: 285px; inset-inline-start: 88px; width: 520px; }
  .s12 .pnl { top: 575px; inset-inline-start: 62px; width: 592px; height: 200px; border-radius: 40px; background: var(--panel); box-shadow: 0 8px 30px rgb(110 120 255 / .24); }
  .s12 .card { top: 432px; width: 262px; height: 243px; }
  .s12 .card .ic { top: 20px; inset-inline-start: 16px; width: 54px; height: 56px; }
  .s12 .card .h { top: 92px; inset-inline-start: 20px; }
  .s12 .card .sm { top: 136px; inset-inline-start: 20px; width: 224px; font-size: 17.5px; }
  html[lang="ar"] .s12 .card .sm { font-size: 16.5px; line-height: 22.5px; }
  .s12 .photo { top: 64px; inset-inline-start: 751px; width: 529px; height: 592px; border-start-start-radius: 64px; }"""


def ic(body):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.15" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            + body + '</svg>')


# أيقونات خطية تقريبية للأيقونات الأربع في الأصل
ICONS = {
    'mask': ic('<path d="M5.5 8.6a3.6 3.6 0 0 1 7.2 0v1.6a3.6 3.6 0 0 1-7.2 0z"/><path d="M5.6 8.2c1.6.2 3.2-.4 4.3-1.6.6 1 1.6 1.6 2.8 1.7"/>'
               '<path d="M11.6 3.2h8.6v6.4a4.3 4.3 0 0 1-6.3 3.8"/><path d="M14.1 6.8h1.6M17.3 6.8h1.6M15 10.2c.9.6 2.1.6 3 0"/>'
               '<path d="M2.8 22v-3.6c0-2 1.6-3.6 3.6-4h5.4c2 .4 3.6 2 3.6 4V22"/><path d="M9.1 14.4l-.9 4.3 .9 1.5 .9-1.5-.9-4.3"/>'
               '<path d="M2 19.5v2M16.2 19.5v2"/>'),
    'loan': ic('<rect x="3.6" y="2.4" width="12.4" height="17.6" rx=".4"/><path d="M6.2 4.6h6.8M6.2 5.9h6.8" stroke-width=".9"/>'
               '<rect x="5.8" y="7.8" width="3.2" height="3.2"/><path d="M7.4 9.2v.1M6.4 11c.3-.8 1.7-.8 2 0"/><path d="M10.3 8.4h4M10.3 10.2h4M5.8 12.8h7M5.8 14.6h5.4"/>'
               '<path d="M7.4 16.6c-.4-.4-1.6-.4-1.6.4s1.6.5 1.6 1.3-1.2.8-1.6.4M6.6 16v3.4M8.6 18h2.6"/>'
               '<circle cx="16.6" cy="17.4" r="4.2" fill="#fff"/><path d="M14.7 17.4l1.4 1.4 2.6-2.8"/>'),
    'list': ic('<rect x="11.2" y="2.4" width="8.2" height="11.6" rx=".3"/><rect x="12.7" y="4.4" width="1.5" height="1.5"/><rect x="12.7" y="7.4" width="1.5" height="1.5"/>'
               '<rect x="12.7" y="10.4" width="1.5" height="1.5"/><path d="M15.4 5.2h2.6M15.4 8.2h2.6M15.4 11.2h2.6"/>'
               '<path d="M3.6 14.4l1.9-2 1.9 2V21.6H3.6z"/><circle cx="5.5" cy="15.2" r=".5"/><path d="M5.5 11.4V8.4h3.4" stroke-dasharray=".9 1"/>'
               '<circle cx="19.4" cy="17.4" r="1.1"/><path d="M19.4 14.4v1M19.4 19.4v1M16.4 17.4h1M21.4 17.4h1M17.3 15.3l.7.7M20.8 18.8l.7.7M21.5 15.3l-.7.7M18 18.8l-.7.7"/>'
               '<circle cx="19.4" cy="17.4" r="2.2"/>'),
    'shield': ic('<path d="M6.2 2.4h12.2v17.8H6.2z"/><path d="M12.3 4.2l3 1.1v2.6c0 1.9-1.3 3.1-3 3.7-1.7-.6-3-1.8-3-3.7V5.3z"/><path d="M12.3 6.1l1.6.6v1.3c0 .9-.6 1.6-1.6 2-.9-.4-1.6-1.1-1.6-2V6.7z"/>'
                 '<path d="M3 13.2h3.2v8.4H3z"/><rect x="7.6" y="13" width="2" height="2"/><rect x="7.6" y="16.4" width="2" height="2"/><path d="M8.1 14l.5.5 1.2-1.3M8.1 17.4l.5.5 1.2-1.3"/>'
                 '<path d="M11.6 21v-5.8l1.6-2.7c.5-.8 1.6-.4 1.5.5l-.4 2.4h3.6c.8 0 1.3.7 1.1 1.4l-1 3.6c-.2.4-.5.6-1 .6zM19.4 15h2.2v6h-2.2"/>'),
}

ARROW = '<svg class="arr mir" viewBox="0 0 24 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 8h19M15 2.5 21 8l-6 5.5"/></svg>'

LOGO = ('<svg class="logo" viewBox="0 0 74 80" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M17 3C34 -1 56 1 67 7c7 4 7 16 6 30-1 15-3 31-8 36-6 6-30 7-46 3C7 73 2 66 1 52 0 37 2 13 7 8c2-3 6-4 10-5z'
        'M25 16c-6 1-9 4-10 11-1 9-1 22 1 29 2 6 8 8 16 8 9 0 18-1 22-5 4-5 5-20 4-30-1-7-4-11-10-12-8-2-16-2-23-1z"/></svg>')


def glow(top, start, size):
    return '<div class="glow" style="top:%dpx; inset-inline-start:%dpx; width:%dpx; height:%dpx" aria-hidden="true"></div>' % (top, start, size, size)


def title(*keys, extra=''):
    return '<h1 class="tt"%s>%s</h1>' % (extra, ''.join('<span>§%s§</span>' % k for k in keys))


def dots(cls='', style=''):
    return '<div class="dots%s"%s aria-hidden="true"><i></i><i></i><i></i></div>' % (cls, (' style="%s"' % style) if style else '')


def img(name, cls, alt):
    return '<img class="ph %s" src="%s%s.jpg" alt="§%s§">' % (cls, A, name, alt)


def item(cls, h, p, style=''):
    return '<div class="it %s"%s><h3 class="h">§%s§</h3><p class="sm">§%s§</p></div>' % (cls, (' style="%s"' % style) if style else '', h, p)


# ---------- الشرائح ----------
S1 = ('\n    ' + glow(-500, -700, 1450)
      + LOGO + '<p class="lgt">§LOGO1§<br>§LOGO2§</p>'
      + '<h1 class="big-t">§CORP§</h1><div class="bar"></div><p class="sub">§SUB1§</p>'
      + '<p class="tx">§A§</p>'
      + img('office', 'photo fl', 'ALT_OFFICE')
      + '<div class="card stats">'
      + ''.join('<div class="st"><b>%s</b><span>§ETH§</span></div>' % n for n in ('§N1§', '§N2§', '§N3§'))
      + '</div>\n  ')

S2 = ('\n    ' + glow(-560, -620, 1250)
      + title('T2A', 'T2B')
      + img('meeting', 'photo fl', 'ALT_MEET')
      + '<div class="card"><p class="lb">§ETH§</p>' + dots() + '<p class="big">§PCT§</p><p class="sm">§B§</p></div>'
      + '<div class="track"></div><div class="fill"></div>' + ARROW
      + '<p class="pct">§PCT§</p><p class="pl">§ETH§</p>'
      + '<p class="tx p1">§D§</p><p class="tx p2">§B§</p>\n  ')

COLS2 = ('<div class="vl"></div>'
         '<div class="c c1">' + dots() + '<h3 class="h2">§ETH§</h3><p class="sm">§B§</p></div>'
         '<div class="c c2">' + dots() + '<h3 class="h2">§ETH§</h3><p class="sm">§B§</p></div>')

S3 = ('\n    ' + glow(-650, 430, 1500)
      + title('T3A', 'T3B') + dots(' f') + '<p class="tx">§C§</p>'
      + '<div class="ghost"></div>'
      + img('pointing', 'photo fl', 'ALT_POINT')
      + '<div class="card cols2">' + COLS2 + '</div>\n  ')

S4 = ('\n    ' + glow(180, -560, 1300)
      + title('T4A', 'T4B') + '<p class="tx">§E§</p>'
      + '<div class="card k"><p class="lb">§ETH§</p>' + dots() + '<p class="big">§PCT§</p><p class="sm">§D§</p></div>'
      + '<div class="trk"></div><div class="thm"></div>'
      + '<div class="ghost g1"></div><div class="ghost g2"></div>'
      + '<div class="card f"><h3 class="h">§ETH§</h3>' + dots(' s') + '<p class="sm">§A§</p></div>'
      + item('i2', 'ETH', 'A') + item('i3', 'ETH', 'A') + '\n  ')

S5 = ('\n    <div class="ghost gt"></div><div class="ghost gb"></div>'
      + title('T5A', 'T5B') + dots() + '<p class="tx">§G§</p>'
      + img('handshake', 'photo', 'ALT_HAND')
      + '<div class="card">' + item('', 'ETH', 'A') + '</div>'
      + item('i2', 'ETH', 'A') + item('i3', 'ETH', 'A') + item('i4', 'ETH', 'A')
      + '<div class="ln"></div>\n  ')

S6 = ('\n    ' + glow(-640, 560, 1400)
      + img('desk', 'photo', 'ALT_DESK')
      + '<div class="card"><p class="lb">§ETH§</p><p class="big">§MIL§</p><div class="vl"></div><p class="sm">§A§</p></div>'
      + title('T6A', 'T6B') + '<p class="tx">§D§</p>'
      + '<div class="trk"></div><div class="thm"></div>'
      + item('i1', 'ETH', 'A') + item('i2', 'ETH', 'A') + '\n  ')

S7 = ('\n    ' + glow(-700, 430, 1400)
      + title('T7A', 'T7B')
      + '<div class="pnl"></div>'
      + img('presenter', 'photo fl', 'ALT_PRES')
      + ''.join('<div class="card" style="inset-inline-start:%dpx"><div class="ic">%s</div><h3 class="h">§ETH§</h3><p class="tx">§C§</p></div>' % (x, ICONS[k])
                for x, k in ((113, 'mask'), (381, 'loan'), (650, 'list'), (918, 'shield')))
      + '\n  ')

S8 = ('\n    ' + glow(-560, -560, 1300)
      + img('analytics', 'p1 fl', 'ALT_ANA') + img('hologram', 'p2', 'ALT_HOLO')
      + '<div class="card">' + title('T8') + dots() + '</div>'
      + '<div class="vl" style="inset-inline-start:83px"></div><div class="vl" style="inset-inline-start:361px"></div>'
      + ''.join(item('', 'ETH', 'H', 'top:%dpx; inset-inline-start:%dpx' % (y, x)) for y in (368, 557) for x in (108, 384))
      + '\n  ')

S9 = ('\n    ' + glow(-560, 520, 1500)
      + img('team-walk', 'pa', 'ALT_WALK') + img('boardroom', 'pb fl', 'ALT_BOARD')
      + title('T9A', 'T9B') + dots()
      + '<div class="card">'
      + ''.join('<div class="ic" style="inset-inline-start:%dpx">%s</div><p class="sm" style="inset-inline-start:%dpx">§I§</p>' % (x, ICONS[k], x - 2)
                for x, k in ((31, 'mask'), (259, 'loan'), (486, 'list')))
      + '<div class="vl" style="inset-inline-start:234px"></div><div class="vl" style="inset-inline-start:462px"></div>'
      + '</div>'
      + '<p class="tx">§D§</p>\n  ')

S10 = ('\n    <div class="pp"></div>'
       + '<div class="bez"></div>' + img('laptop-screen', 'scr', 'ALT_CASE') + '<div class="base"></div><div class="notch"></div>'
       + title('T10', extra='') + '<p class="tx">§F§</p>'
       + '<div class="card cols2">' + COLS2 + '</div>\n  ')

S11 = ('\n    ' + glow(-300, -760, 1500)
       + ''.join(img('p%d' % (i + 1), 'pt', 'ALT_P') .replace('class="ph pt"', 'class="ph pt" style="top:%dpx; inset-inline-start:%dpx"' % (y, x + 24))
                 + '<div class="card nm" style="top:%dpx; inset-inline-start:%dpx"><b>§ETH§</b><i>§ADD§</i></div>' % (y + 144, x)
                 for i, (y, x) in enumerate([(144, 72), (144, 295), (144, 519), (407, 72), (407, 295), (407, 519)]))
       + title('T11A', 'T11B') + '<p class="tx">§F§</p>'
       + '<p class="btn">§BTN§</p>\n  ')

S12 = ('\n    ' + glow(-500, 480, 1300)
       + title('T12A', 'T12B') + '<p class="tx">§D§</p>'
       + '<div class="pnl"></div>'
       + ''.join('<div class="card" style="inset-inline-start:%dpx"><div class="ic">%s</div><h3 class="h">§ETH§</h3><p class="sm">§B§</p></div>' % (x, ICONS[k])
                 for x, k in ((91, 'mask'), (364, 'loan')))
       + img('conference', 'photo', 'ALT_CONF') + '\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

EN_A = 'This is a sample text. Insert your desired text here. You can add sample text.'
EN_C = EN_A + ' Insert your sample text here.'
EN_D = EN_C + ' This is a sample text. Insert your desired text here.'
AR_A = 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي.'
AR_C = AR_A + ' أدرج نصك التوضيحي هنا.'
AR_D = AR_C + ' هذا نص توضيحي. أدرج النص المطلوب هنا.'

STR = {
    'en': {
        'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE', 'CORP': 'CORPORATE', 'SUB1': 'PRESENTATION TEMPLATE',
        'N1': '25,000+', 'N2': '15,000+', 'N3': '100,000+', 'ETH': 'Edit Text Here', 'PCT': '98%', 'MIL': '$1.3 Million',
        'ADD': 'Add Text', 'BTN': 'Edit Your Text Here',
        'A': EN_A, 'B': EN_A + ' Insert your text here.', 'C': EN_C, 'D': EN_D,
        'E': EN_C + ' This is a sample text. Insert your text here.',
        'F': EN_D + ' This is a sample text. Insert your text here.',
        'G': 'This is a sample text. Insert your text here. You can add sample text. Insert your text here.',
        'H': 'This is a sample text. Insert your desired text here. You can add text.',
        'I': 'This is a sample text. Insert your text here. You can add text.',
        'T2A': 'Company', 'T2B': 'Overview', 'T3A': 'Vision', 'T3B': '&amp; Mission', 'T4A': 'Problem', 'T4B': 'Statement',
        'T5A': 'Our', 'T5B': 'Solution', 'T6A': 'Value', 'T6B': 'Proposition', 'T7A': 'Services', 'T7B': '&amp; Offering',
        'T8': 'Methodology', 'T9A': 'Market', 'T9B': 'Opportunity', 'T10': 'Case Study', 'T11A': 'Meet', 'T11B': 'Our Team',
        'T12A': 'Contact &amp;', 'T12B': 'Call To Action',
        'ALT_OFFICE': 'Bright open-plan office', 'ALT_MEET': 'Business meeting around a table', 'ALT_POINT': 'Hand pointing at documents',
        'ALT_HAND': 'Business handshake', 'ALT_DESK': 'Desk with a laptop in a modern office', 'ALT_PRES': 'Presenter in front of a screen',
        'ALT_ANA': 'Laptop showing an analytics dashboard', 'ALT_HOLO': 'Holographic laptop interface', 'ALT_WALK': 'Team walking in a corridor',
        'ALT_BOARD': 'Team meeting in a boardroom', 'ALT_CASE': 'Colleague reviewing documents', 'ALT_P': 'Team member portrait',
        'ALT_CONF': 'Colleagues in a conference room',
    },
    'ar': {
        'LOGO1': 'شعار شركتك', 'LOGO2': 'هنا', 'CORP': 'مؤسسي', 'SUB1': 'قالب عرض تقديمي',
        'N1': '<bdi dir="ltr">25,000+</bdi>', 'N2': '<bdi dir="ltr">15,000+</bdi>', 'N3': '<bdi dir="ltr">100,000+</bdi>',
        'ETH': 'حرّر النص هنا', 'PCT': '<bdi dir="ltr">98%</bdi>', 'MIL': '<bdi dir="ltr">$1.3</bdi> مليون',
        'ADD': 'أضف نصًا', 'BTN': 'حرّر نصك هنا',
        'A': AR_A, 'B': AR_A + ' أدرج نصك هنا.', 'C': AR_C, 'D': AR_D,
        'E': AR_C + ' هذا نص توضيحي. أدرج نصك هنا.',
        'F': AR_D + ' هذا نص توضيحي. أدرج نصك هنا.',
        'G': 'هذا نص توضيحي. أدرج نصك هنا. يمكنك إضافة نص توضيحي. أدرج نصك هنا.',
        'H': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص.',
        'I': 'هذا نص توضيحي. أدرج نصك هنا. يمكنك إضافة نص.',
        'T2A': 'نبذة عن', 'T2B': 'الشركة', 'T3A': 'الرؤية', 'T3B': 'والرسالة', 'T4A': 'بيان', 'T4B': 'المشكلة',
        'T5A': 'الحل', 'T5B': 'الذي نقدّمه', 'T6A': 'القيمة', 'T6B': 'المقترحة', 'T7A': 'الخدمات', 'T7B': 'والعروض',
        'T8': 'المنهجية', 'T9A': 'فرصة', 'T9B': 'السوق', 'T10': 'دراسة حالة', 'T11A': 'تعرّف', 'T11B': 'على فريقنا',
        'T12A': 'التواصل', 'T12B': 'ودعوة للعمل',
        'ALT_OFFICE': 'مكتب مفتوح مشرق', 'ALT_MEET': 'اجتماع عمل حول طاولة', 'ALT_POINT': 'يد تشير إلى مستندات',
        'ALT_HAND': 'مصافحة عمل', 'ALT_DESK': 'مكتب عليه حاسوب محمول في مقر حديث', 'ALT_PRES': 'مقدّمة عرض أمام شاشة',
        'ALT_ANA': 'حاسوب محمول يعرض لوحة تحليلات', 'ALT_HOLO': 'واجهة حاسوب ثلاثية الأبعاد', 'ALT_WALK': 'فريق يسير في ممر',
        'ALT_BOARD': 'اجتماع فريق في قاعة الاجتماعات', 'ALT_CASE': 'زميل يراجع مستندات', 'ALT_P': 'صورة أحد أعضاء الفريق',
        'ALT_CONF': 'زملاء في قاعة اجتماعات',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🏢',
    'name': 'عرض مؤسسي بالأزرق الفاتح', 'nameEn': 'Light Blue Corporate',
    'description': 'اثنتا عشرة شريحة مؤسسية: غلاف، نبذة، رؤية، مشكلة وحل، قيمة، خدمات، منهجية، سوق، حالة، فريق، وتواصل',
    'descriptionEn': 'Twelve corporate slides: cover, overview, vision, problem & solution, value, services, market, case, team, contact',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover', 'needsData': True},
        {'title': 'نبذة عن الشركة', 'titleEn': 'Company Overview', 'needsData': True},
        {'title': 'الرؤية والرسالة', 'titleEn': 'Vision & Mission'},
        {'title': 'بيان المشكلة', 'titleEn': 'Problem Statement', 'needsData': True},
        {'title': 'الحل الذي نقدّمه', 'titleEn': 'Our Solution'},
        {'title': 'القيمة المقترحة', 'titleEn': 'Value Proposition', 'needsData': True},
        {'title': 'الخدمات والعروض', 'titleEn': 'Services & Offering'},
        {'title': 'المنهجية', 'titleEn': 'Methodology'},
        {'title': 'فرصة السوق', 'titleEn': 'Market Opportunity'},
        {'title': 'دراسة حالة', 'titleEn': 'Case Study'},
        {'title': 'تعرّف على فريقنا', 'titleEn': 'Meet Our Team'},
        {'title': 'التواصل ودعوة للعمل', 'titleEn': 'Contact & Call To Action'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور، وغيّر النصوص والأرقام فقط (أرقام بطاقة الغلاف، والنسب، والمبلغ في شريحة القيمة).',
}
