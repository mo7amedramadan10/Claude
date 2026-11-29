# -*- coding: utf-8 -*-
# نموذج «خطة حملة تمويل جماعي»: خمس عشرة شريحة بهوية فيروزية وبرتقالية (غلاف، أهداف الحملة، اختيار المنصة، الجمهور،
# هيكل المكافآت، حسابات التمويل، خارطة ما قبل الإطلاق، خطة أسبوع الإطلاق، إيقاع الحملة، تقويم المحتوى، ميزانية التسويق،
# الفريق، أدوات العمل، سجل المخاطر، لوحة المؤشرات).
KEY = 'sl-crowdfunding-campaign-plan'
TITLE = {'ar': 'خطة حملة تمويل جماعي', 'en': 'Crowdfunding Campaign Plan'}
COMMENT = ('نموذج «خطة حملة تمويل جماعي»: خلفيات فيروزية أو فاتحة بزخارف حلقية باهتة من شكل الشعار، بطاقات بيضاء مدوّرة بإطار فيروزي، '
           'شارات وأشرطة برتقالية، أرقام كحلية كبيرة، صور فوتوغرافية بزوايا مدوّرة، ورسم خطي من كتلة chart-data.')
VARS = ('--ink: #12211C; --teal: #048C80; --teal-d: #026A61; --teal-x: #0D4238; --accent: #048C80; --orange: #FC913B; '
        '--navy: #0F2843; --night: #11182B; --slate: #273444; --gray: #5E5E5E; --mint: #E6F2F1; --pale: #F6FAF9; '
        '--steel: #536579; --bg: #FFFFFF;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/sl-crowdfunding-campaign-plan/assets/'

# ---------- الأيقونات (24×24 بلون currentColor) ----------
ICONS = {
    'coins': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><ellipse cx="9" cy="5.6" rx="6" ry="2.5"/><path d="M3 7.4c0 1.4 2.7 2.5 6 2.5s6-1.1 6-2.5v2.1c0 1.4-2.7 2.5-6 2.5S3 10.9 3 9.5z"/><path d="M3 11.3c0 1.4 2.7 2.5 6 2.5.6 0 1.1 0 1.6-.1v2.1c-.5.1-1 .1-1.6.1-3.3 0-6-1.1-6-2.5z"/><ellipse cx="15.6" cy="13.4" rx="5.6" ry="2.3"/><path d="M10 15.2c0 1.3 2.5 2.3 5.6 2.3s5.6-1 5.6-2.3v1.9c0 1.3-2.5 2.3-5.6 2.3S10 18.4 10 17.1z"/><path d="M10 18.7c0 1.3 2.5 2.3 5.6 2.3s5.6-1 5.6-2.3v1.9c0 1.3-2.5 2.3-5.6 2.3S10 21.9 10 20.6z"/></svg>',
    'cash': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.5 8.2 16.8 4.6l1.1 2.6L7.4 8.2z"/><path fill-rule="evenodd" d="M2 9.2h20v10.6H2zm2 2v6.6h16v-6.6z"/><circle cx="12" cy="14.5" r="1.9"/><circle cx="6.3" cy="14.5" r=".9"/><circle cx="17.7" cy="14.5" r=".9"/></svg>',
    'crowd': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="5.6" r="2.2"/><circle cx="5.6" cy="7.4" r="1.9"/><circle cx="18.4" cy="7.4" r="1.9"/><path d="M8.8 11.6c.4-1.9 1.7-3 3.2-3s2.8 1.1 3.2 3z"/><path d="M2.6 12.8c.3-1.8 1.5-2.9 3-2.9 1 0 1.8.4 2.4 1.2l-.6 1.7z"/><path d="M21.4 12.8c-.3-1.8-1.5-2.9-3-2.9-1 0-1.8.4-2.4 1.2l.6 1.7z"/><path d="M2 19.5c0-4.3 4.5-6.6 10-6.6s10 2.3 10 6.6z"/></svg>',
    'globe': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.5 12h19M12 2.5v19"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="6.5" y="1.8" width="11" height="20.4" rx="1.6"/><path d="M10.5 4.6h3M10.8 19.4h2.4"/></svg>',
    'wings': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" transform="rotate(-38 12 12)" d="M8.6 4.6h6.8v14.8H8.6zm1.6 1.6v11.6h3.6V6.2zM12 10.3a1.7 1.7 0 1 1 0 3.4 1.7 1.7 0 0 1 0-3.4z"/><path d="M8.2 8.6C6 5.8 3.6 5 1.2 5.6c1.2.7 2 1.5 2.3 2.5-1 .2-1.7.6-2.2 1.3 1.6-.1 3.2.4 4.6 1.6z"/><path d="M15.8 15.4c2.2 2.8 4.6 3.6 7 3-1.2-.7-2-1.5-2.3-2.5 1-.2 1.7-.6 2.2-1.3-1.6.1-3.2-.4-4.6-1.6z"/></svg>',
    'gauge': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 16.5A10 10 0 0 1 5 9.4l1.5 1.5a7.9 7.9 0 0 0-2.4 5.6zM6.4 8a10 10 0 0 1 4.6-2V8.2a7.9 7.9 0 0 0-3.1 1.3zM13 6a10 10 0 0 1 4.6 2l-1.5 1.5A7.9 7.9 0 0 0 13 8.2zM19 9.4a10 10 0 0 1 3 7.1h-2.1a7.9 7.9 0 0 0-2.4-5.6z"/><path d="m11.1 17.4 1-8.2 1 8.2a1 1 0 0 1-2 0z"/></svg>',
    'users': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="9.6" r="2.6"/><circle cx="5.4" cy="6.4" r="2.4"/><circle cx="18.6" cy="6.4" r="2.4"/><path d="M6.6 19.8c0-3.2 2.4-5.4 5.4-5.4s5.4 2.2 5.4 5.4z"/><path d="M.8 15.4c0-2.9 2-4.8 4.6-4.8 1.3 0 2.4.5 3.2 1.3a6.6 6.6 0 0 0-2.4 3.5z"/><path d="M23.2 15.4c0-2.9-2-4.8-4.6-4.8-1.3 0-2.4.5-3.2 1.3a6.6 6.6 0 0 1 2.4 3.5z"/></svg>',
    'person': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7.6 7.2C7.6 4.4 9.5 2.6 12 2.6c2.6 0 4.4 1.7 4.4 4.3 0 .5 0 1-.2 1.4-1.4-1.3-3.6-1.6-5.4-1.1-1 .3-2 .8-2.8 1.5-.3-.4-.4-1-.4-1.5z"/><path d="M8.2 9.4c1.9-1.5 5.2-1.8 7.7-.3a4.1 4.1 0 0 1-7.7.3z"/><path d="M3.8 21.4c0-4.4 3.5-7.2 8.2-7.2s8.2 2.8 8.2 7.2z"/></svg>',
    'chest': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 7.5c0-1.7 1.3-3 3-3h12c1.7 0 3 1.3 3 3v1.6H3z"/><circle cx="8" cy="9.4" r="1.6" opacity=".55"/><circle cx="11" cy="8.8" r="1.6" opacity=".55"/><circle cx="14.2" cy="9.2" r="1.6" opacity=".55"/><path fill-rule="evenodd" d="M2.5 10.6h19v9.4h-19zm2 2v5.4h15v-5.4z"/><rect x="10.5" y="11.4" width="3" height="3.6" rx=".6"/></svg>',
    'pie': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M10.8 3.2v9.6l7.6 5.8A9.6 9.6 0 1 1 10.8 3.2z"/><path d="M12.8 1.6a9.6 9.6 0 0 1 9 9.6h-9z"/><path d="M13.6 13.2h8.2a9.6 9.6 0 0 1-2.2 5.6z"/></svg>',
    'search': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="5" cy="8.2" r="2.1"/><circle cx="19" cy="8.2" r="2.1"/><path d="M1 15c0-2.5 1.7-4.1 4-4.1.9 0 1.6.2 2.2.7a7 7 0 0 0-.9 3.4z"/><path d="M23 15c0-2.5-1.7-4.1-4-4.1-.9 0-1.6.2-2.2.7.6 1 .9 2.2.9 3.4z"/><path fill-rule="evenodd" d="M12 4.6a5.4 5.4 0 1 1 0 10.8 5.4 5.4 0 0 1 0-10.8zm0 2a3.4 3.4 0 1 0 0 6.8 3.4 3.4 0 0 0 0-6.8z"/><path d="m15.4 14.4 1.5-1.4 4.3 4.3-1.5 1.5z"/><path d="M6.6 18.6c.3-2 1.6-3.4 3.4-4 .6.4 1.3.7 2 .8l-.9 3.2z"/></svg>',
}

# الحلقة الزخرفية المأخوذة من شكل الشعار (تُستخدم بأحجام وألوان مختلفة)
GLOBAL_DEFS = ('<defs><symbol id="cf-ring" viewBox="0 0 100 100">'
               '<rect x="8" y="8" width="84" height="84" rx="30" fill="none" stroke="currentColor" stroke-width="14" transform="rotate(-5 50 50)"/>'
               '</symbol></defs>')


def deco(x, y, size, color):
    return ('<svg class="dc" viewBox="0 0 100 100" aria-hidden="true" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;color:%s">'
            '<use href="#cf-ring"/></svg>' % (y, x, size, size, color))


LOGO_SVG = ('<svg viewBox="0 0 62 66" aria-hidden="true" fill="none" stroke-linecap="butt">'
            '<path d="M12 15C8 25 8 42 10 52C12 60 18 59 25 58L51 52" stroke="currentColor" stroke-width="9"/>'
            '<path d="M14 9C30 5 45 8 52 12C56 15 55 21 54 30L52 51" stroke="#fff" stroke-width="12"/>'
            '<path d="M14 9C30 5 45 8 52 12C56 15 55 21 54 30L52 51" stroke="currentColor" stroke-width="9"/></svg>')

STYLE = """  .frame { background: var(--bg); }
  .dc { position: absolute; pointer-events: none; }
  html[dir="rtl"] .dc { transform: scaleX(-1); }
  .ab { position: absolute; margin: 0; }
  .ttl { position: absolute; margin: 0; top: 61px; inset-inline-start: 98px; font-size: 58px; font-weight: 700; line-height: 63px; color: var(--ink); letter-spacing: -0.6px; white-space: nowrap; }
  .ttl.c, .sub.c { inset-inline-start: 0; width: 1280px; text-align: center; }
  .sub { position: absolute; margin: 0; top: 140px; inset-inline-start: 98px; font-size: 22px; line-height: 30px; color: var(--teal); white-space: nowrap; }
  .wt { color: #fff !important; }
  .ic svg { width: 100%; height: 100%; display: block; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-weight: 800; margin-top: 6px; }
  html[lang="ar"] .sub { margin-top: 4px; }
  .star { color: var(--orange); font-size: 15px; display: inline-block; width: 30px; }
  /* 1) الغلاف */
  .s1 .grid { position: absolute; inset: 0; background-color: #fff; background-image: linear-gradient(rgb(20 40 110 / .028) 1px, transparent 1px), linear-gradient(90deg, rgb(20 40 110 / .028) 1px, transparent 1px); background-size: 8px 8px; }
  .s1 .logo { position: absolute; top: 88px; inset-inline-start: 95px; display: flex; align-items: center; gap: 26px; color: #4A6A94; }
  .s1 .logo svg { width: 62px; height: 66px; flex: none; margin: -4px -5px 0; }
  .s1 .logo span { font-size: 18px; line-height: 24px; letter-spacing: 2.4px; color: #4E6383; max-width: 200px; }
  html[lang="ar"] .s1 .logo span { letter-spacing: 0; font-size: 20px; }
  /* الصورة تُعكس في العربية لأن الشريط الفيروزي يغطي طرفها؛ الزاوية المدوّرة فيزيائية قبل العكس فتصير يمنى بعده */
  .s1 .cover { position: absolute; top: 0; inset-inline-start: 615px; width: 665px; height: 437px; object-fit: cover; border-top-left-radius: 100px; }
  html[dir="rtl"] .s1 .cover { transform: scaleX(-1); }
  .s1 .band { position: absolute; top: 437px; inset-inline-start: 0; width: 1280px; height: 283px; background: var(--teal-d); border-start-end-radius: 28px; }
  .s1 .panel { position: absolute; top: 360px; inset-inline-start: 0; width: 968px; height: 320px; background: var(--teal); border-start-end-radius: 30px; border-end-end-radius: 30px; color: #fff; }
  .s1 .panel h1 { position: absolute; margin: 0; top: 51px; inset-inline-start: 90px; font-size: 70px; line-height: 1; font-weight: 700; letter-spacing: -0.5px; white-space: nowrap; }
  .s1 .panel .l2 { position: absolute; margin: 0; top: 146px; inset-inline-start: 91px; font-size: 50px; line-height: 1; font-weight: 400; letter-spacing: 4px; white-space: nowrap; }
  .s1 .panel .l3 { position: absolute; margin: 0; top: 230px; inset-inline-start: 91px; font-size: 24px; line-height: 1; letter-spacing: 2.6px; white-space: nowrap; }
  html[lang="ar"] .s1 .panel h1 { font-weight: 800; letter-spacing: 0; top: 40px; }
  html[lang="ar"] .s1 .panel .l2 { letter-spacing: 1px; top: 140px; }
  html[lang="ar"] .s1 .panel .l3 { letter-spacing: 0; top: 226px; }
  .s1 .launch { position: absolute; top: 465px; inset-inline-start: 873px; width: 420px; height: 156px; background: var(--orange); border-start-start-radius: 16px; border-end-start-radius: 16px; color: #fff; }
  .s1 .launch p { position: absolute; margin: 0; inset-inline-start: 55px; line-height: 1; font-weight: 700; white-space: nowrap; }
  .s1 .launch .a { top: 36px; font-size: 26px; } .s1 .launch .b { top: 80px; font-size: 44px; letter-spacing: -1.2px; }
  /* 2) أهداف الحملة */
  .s2 { background: var(--teal) !important; }
  .s2 .card { position: absolute; top: 269px; inset-inline-start: 45px; width: 1190px; height: 480px; background: #fff; border-radius: 22px; }
  .gc { position: absolute; width: 300px; height: 720px; text-align: center; }
  .gc > * { position: absolute; margin: 0; inset-inline-start: 0; width: 300px; }
  .s2 .num { top: 234px; inset-inline-start: 112px; width: 76px; height: 76px; border-radius: 50%; background: var(--orange); color: #fff; font-size: 22px; font-weight: 700; line-height: 76px; }
  .s2 .ic { top: 341px; inset-inline-start: 88px; width: 124px; height: 124px; border-radius: 50%; background: #E8F2F2; color: var(--teal); padding: 31px; }
  .s2 .v { top: 495px; font-size: 50px; line-height: 1; font-weight: 700; color: var(--teal); }
  .s2 .h { top: 561px; font-size: 26px; line-height: 32px; font-weight: 700; color: var(--ink); }
  .s2 .p { top: 604px; inset-inline-start: 5px; width: 290px; font-size: 20px; line-height: 25px; color: var(--gray); }
  /* 3) اختيار المنصة */
  .s3 .tb { position: absolute; background: #fff; top: 258px; inset-inline-start: 43px; width: 1194px; height: 480px; border: 2px solid var(--teal); border-bottom: 0; border-radius: 22px 22px 0 0; }
  .s3 .hl { position: absolute; top: 337px; inset-inline-start: 43px; width: 1194px; height: 2px; background: var(--teal); }
  .s3 .vl { position: absolute; top: 258px; inset-inline-start: 978px; width: 2px; height: 462px; background: var(--teal); }
  .s3 .pa { position: absolute; top: 221px; inset-inline-start: 437px; width: 286px; height: 520px; background: var(--teal); border-radius: 16px 16px 0 0; }
  .s3 .pa::after { content: ""; position: absolute; top: 115px; inset-inline-start: 0; width: 100%; height: 2px; background: #fff; }
  .fade { position: absolute; width: 8px; height: 230px; top: 490px; background: linear-gradient(rgb(255 255 255 / 0), #fff 92%); }
  .s3 .th { position: absolute; top: 284px; font-size: 26px; line-height: 32px; font-weight: 700; color: var(--ink); text-align: center; white-space: nowrap; }
  .s3 .td { position: absolute; font-size: 22px; line-height: 30px; color: var(--gray); text-align: center; white-space: nowrap; }
  .s3 .td.a { color: #fff; font-weight: 700; }
  .s3 .crit { position: absolute; inset-inline-start: 84px; display: flex; align-items: center; gap: 22px; font-size: 22px; line-height: 30px; color: var(--gray); white-space: nowrap; }
  .s3 .crit .ic { width: 46px; height: 46px; color: var(--teal); flex: none; }
  /* 4) الجمهور والشخصيات */
  .s4, .s5, .s10, .s11, .s14 { background: var(--pale) !important; }
  .s4 .ttl { white-space: normal; width: 300px; }
  html[lang="ar"] .s4 .ttl { width: 420px; }
  .s4 .sub { top: 207px; font-size: 24px; }
  .s4 .body { position: absolute; margin: 0; top: 474px; inset-inline-start: 98px; width: 350px; font-size: 20px; line-height: 25.7px; color: var(--gray); }
  .pc { position: absolute; inset-inline-start: 565px; width: 760px; height: 272px; background: #fff; border: 2px solid var(--teal); border-start-start-radius: 26px; border-end-start-radius: 26px; }
  .pc > * { position: absolute; margin: 0; }
  .pc .ic { top: 50px; inset-inline-start: 47px; width: 80px; height: 80px; border-radius: 50%; background: #E2EFEE; color: var(--teal); padding: 19px; }
  .pc .nm { top: 148px; inset-inline-start: 47px; width: 160px; font-size: 26px; line-height: 32px; font-weight: 700; color: #0F1A2E; }
  .pc .dv { top: 50px; inset-inline-start: 210px; width: 2px; height: 169px; background: #A9D6D2; }
  .pc .lb { top: 51px; font-size: 20px; line-height: 24px; color: var(--gray); white-space: nowrap; }
  .pc .vv { top: 84px; font-size: 30px; line-height: 36px; font-weight: 700; color: var(--teal-x); white-space: nowrap; }
  .pc .ds { top: 159px; inset-inline-start: 253px; width: 390px; font-size: 20px; line-height: 25px; color: var(--gray); }
  /* 5) هيكل المكافآت */
  .s5 .tb { position: absolute; top: 242px; inset-inline-start: 33px; width: 1214px; height: 500px; background: #fff; border: 1.5px solid var(--teal); border-bottom: 0; border-radius: 22px 22px 0 0; }
  .s5 .vl { position: absolute; top: 243px; inset-inline-start: 336px; width: 1.5px; height: 477px; background: var(--teal); }
  .s5 .hi { position: absolute; top: 221px; inset-inline-start: 640px; width: 303px; height: 520px; background: var(--teal); border-radius: 16px 16px 0 0; }
  .s5 .fade { background: linear-gradient(rgb(255 255 255 / 0), #fff 85%); height: 260px; top: 460px; }
  .s5 .pr { top: 329px; font-size: 90px; line-height: 1; font-weight: 700; color: var(--navy); letter-spacing: -1px; }
  .s5 .pl { top: 470px; inset-inline-start: 26px; width: 248px; height: 51px; border-radius: 26px; background: var(--teal); color: #fff; font-size: 20px; line-height: 51px; font-weight: 700; }
  .s5 .ds { top: 548px; inset-inline-start: 25px; width: 250px; font-size: 20px; line-height: 25.5px; color: var(--gray); }
  .s5 .on .pr, .s5 .on .ds { color: #fff; } .s5 .on .pl { background: var(--orange); }
  /* 6) حسابات التمويل */
  .s6 .top { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 368px; background: var(--teal); overflow: hidden; }
  .s6 .rule { position: absolute; top: 368px; inset-inline-start: 0; width: 1280px; height: 3px; background: var(--navy); }
  .s6 .para { position: absolute; margin: 0; top: 172px; inset-inline-start: 98px; width: 1065px; font-size: 19.8px; line-height: 25px; color: #fff; }
  .s6 .r1 { position: absolute; top: 371px; inset-inline-start: 88px; width: 1104px; height: 71px; background: var(--mint); }
  .s6 .r3 { position: absolute; top: 519px; inset-inline-start: 67px; width: 1146px; height: 73px; background: var(--orange); border-radius: 12px; }
  .s6 .cl { position: absolute; width: 1px; }
  .s6 .r3 { z-index: 1; }
  .s6 .cell { position: absolute; z-index: 2; font-size: 22px; line-height: 30px; color: var(--gray); white-space: nowrap; }
  .s6 .cell.h { font-size: 24px; font-weight: 700; color: #fff; }
  .s6 .cell.o { font-weight: 700; color: #fff; }
  /* 7) خارطة ما قبل الإطلاق */
  .s7 .box { position: absolute; top: 204px; inset-inline-start: 33px; width: 1214px; height: 481px; background: var(--teal); border-radius: 22px; }
  .s7 .big { top: 280px; font-size: 105px; line-height: 1; font-weight: 800; letter-spacing: -2px; background: linear-gradient(rgb(255 255 255 / .78), rgb(255 255 255 / .06) 92%); -webkit-background-clip: text; background-clip: text; color: transparent; }
  .s7 .pill { top: 375px; inset-inline-start: 46px; width: 208px; height: 66px; border-radius: 33px; color: #fff; font-size: 20px; font-weight: 700; line-height: 66px; text-transform: uppercase; }
  .s7 .p1 { background: #fff; color: var(--teal-x); } .s7 .p2, .s7 .p3 { background: var(--orange); } .s7 .p4 { background: #10182A; }
  .s7 .q { top: 464px; font-size: 26px; line-height: 32px; font-weight: 700; color: #fff; }
  .s7 .d { top: 510px; inset-inline-start: 60px; width: 180px; font-size: 20px; line-height: 25.5px; color: #fff; }
  .s7 .arr { position: absolute; top: 401px; height: 14px; color: #fff; }
  html[dir="rtl"] .s7 .arr { transform: scaleX(-1); }
  /* 8) خطة أسبوع الإطلاق */
  .s8 .tl { position: absolute; top: 0; inset-inline-start: 0; width: 508px; height: 470px; background: var(--teal); border-start-end-radius: 60px; }
  .s8 .or { position: absolute; top: 430px; inset-inline-start: 0; width: 542px; height: 290px; background: var(--orange); border-start-end-radius: 40px; }
  .s8 .ttl { white-space: normal; width: 380px; }
  .s8 .sub { top: 202px; font-size: 24px; line-height: 32px; white-space: normal; width: 230px; color: #fff; }
  .s8 .oh { position: absolute; margin: 0; top: 495px; inset-inline-start: 98px; font-size: 28px; line-height: 36px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s8 .op { position: absolute; margin: 0; top: 556px; inset-inline-start: 98px; width: 330px; font-size: 20px; line-height: 25.5px; color: #fff; }
  .s8 .line { position: absolute; top: 0; inset-inline-start: 701px; width: 3px; height: 720px; background: linear-gradient(#E6F2F1 0 165px, #13857A 165px); }
  .s8 .dot { position: absolute; inset-inline-start: 693px; width: 20px; height: 20px; border-radius: 50%; background: var(--teal); }
  .s8 .hd { position: absolute; top: 84px; font-size: 18px; line-height: 24px; font-weight: 700; color: #D2D5DC; text-transform: uppercase; white-space: nowrap; }
  .s8 .day { position: absolute; inset-inline-start: 616px; font-size: 34px; line-height: 40px; font-weight: 700; color: var(--steel); }
  .s8 .amt { position: absolute; inset-inline-start: 746px; font-size: 36px; line-height: 42px; font-weight: 700; color: var(--teal); white-space: nowrap; }
  .s8 .cum { position: absolute; inset-inline-start: 747px; font-size: 20px; line-height: 26px; font-weight: 700; color: #0F1A2E; white-space: nowrap; }
  .s8 .bl { position: absolute; inset-inline-start: 747px; margin: 0; padding: 0; list-style: none; font-size: 20px; line-height: 28px; color: var(--gray); white-space: nowrap; }
  /* 9) إيقاع الحملة */
  .s9 { background: var(--teal) !important; }
  .s9 .sub { top: 141px; color: #fff; }
  .cc { position: absolute; width: 390px; height: 560px; background: #fff; border-radius: 22px; }
  .cc .tag { position: absolute; top: -28px; inset-inline-start: 70px; width: 250px; height: 57px; border-radius: 8px; background: var(--orange); color: #fff; font-size: 20px; line-height: 57px; font-weight: 700; text-align: center; letter-spacing: .3px; }
  .s9 .gc { width: 390px; } .s9 .gc > * { width: 390px; }
  .s9 .nm { top: 352px; font-size: 26px; line-height: 32px; font-weight: 700; color: var(--teal); }
  .s9 .dy { top: 392px; font-size: 20px; line-height: 26px; color: var(--steel); }
  .s9 .vv { top: 450px; font-size: 84px; line-height: 1; font-weight: 700; color: var(--navy); letter-spacing: -2px; }
  .s9 .ds { top: 568px; inset-inline-start: 50px; width: 290px; font-size: 20px; line-height: 25.5px; color: var(--gray); }
  /* 10) تقويم المحتوى */
  .s10 .cal { position: absolute; top: 204px; inset-inline-start: 36px; width: 1208px; height: 540px; background: #fff; border: 2px solid var(--teal); border-bottom: 0; border-radius: 22px 22px 0 0; }
  .s10 .h, .s10 .v { position: absolute; background: var(--teal); }
  .s10 .h { inset-inline-start: 36px; width: 1208px; height: 2px; } .s10 .v { top: 204px; width: 2px; height: 516px; }
  .s10 .fd { position: absolute; top: 560px; inset-inline-start: 30px; width: 1220px; height: 160px; background: linear-gradient(rgb(255 255 255 / 0), rgb(255 255 255 / .55) 45%, #fff 100%); }
  .s10 .dn { position: absolute; font-size: 20px; line-height: 24px; color: #1E6B61; text-align: end; }
  .s10 .bar { position: absolute; height: 55px; border-radius: 28px; color: #fff; font-size: 20px; font-weight: 700; line-height: 55px; text-align: center; white-space: nowrap; }
  /* 11) ميزانية التسويق */
  .s11 .gc { width: 280px; } .s11 .gc > * { width: 280px; }
  .s11 .ic { top: 195px; inset-inline-start: 88px; width: 104px; height: 104px; border-radius: 50%; background: #E2EEEE; color: #0F1A2E; padding: 24px; }
  .s11 .lb { top: 328px; font-size: 20px; line-height: 26px; color: var(--gray); white-space: nowrap; }
  .s11 .vv { top: 370px; font-size: 34px; line-height: 40px; font-weight: 700; color: #05473B; }
  .s11 .dv { position: absolute; top: 317px; width: 1.5px; height: 104px; background: #93CBC5; }
  .s11 .pn { position: absolute; top: 499px; inset-inline-start: 80px; width: 1120px; height: 260px; background: var(--teal); border-radius: 22px; }
  .s11 .hb { position: absolute; top: 477px; width: 403px; height: 69px; border-radius: 10px; background: var(--navy); color: #fff; font-size: 30px; line-height: 69px; font-weight: 700; text-align: center; white-space: nowrap; }
  .s11 .wl { position: absolute; top: 519px; inset-inline-start: 640px; width: 1.5px; height: 161px; background: rgb(255 255 255 / .85); }
  .s11 .bv { position: absolute; width: 200px; text-align: center; color: #fff; }
  .s11 .bv span { display: block; font-size: 20px; line-height: 26px; color: #E3F3F1; }
  .s11 .bv b { display: block; margin-top: 15px; font-size: 30px; line-height: 36px; }
  /* 12) الفريق والأدوار */
  .s12 { background: #0E2841 !important; }
  .tm { position: absolute; top: 179px; width: 363px; height: 475px; background: var(--teal); border-radius: 12px; }
  .tm > * { position: absolute; margin: 0; }
  .tm img { top: 0; inset-inline-start: 0; width: 316px; height: 279px; object-fit: cover; border-radius: 12px; }
  .tm .tag { top: 239px; inset-inline-start: 22px; height: 57px; padding: 0 20px; border-radius: 8px; background: var(--orange); color: #fff; font-size: 20px; line-height: 57px; font-weight: 700; text-transform: uppercase; white-space: nowrap; }
  .tm .nm { top: 315px; inset-inline-start: 32px; font-size: 30px; line-height: 38px; font-weight: 700; color: #fff; white-space: nowrap; }
  .tm .ds { top: 362px; inset-inline-start: 32px; width: 300px; font-size: 20px; line-height: 25px; color: #D4EEEA; }
  /* 13) أدوات العمل */
  .s13 .ph { position: absolute; top: 0; inset-inline-start: 546px; width: 734px; height: 430px; object-fit: cover; border-top-left-radius: 62px; }
  html[dir="rtl"] .s13 .ph { transform: scaleX(-1); }
  .s13 .pn { position: absolute; top: 382px; inset-inline-start: 0; width: 1280px; height: 338px; background: #F8F9FB; border-start-end-radius: 52px; }
  .s13 .ttl { white-space: normal; width: 300px; }
  .s13 .sub { top: 205px; font-size: 24px; }
  .s13 .n { position: absolute; top: 331px; width: 96px; height: 96px; border-radius: 50%; background: var(--teal); color: #fff; font-size: 26px; line-height: 96px; font-weight: 700; text-align: center; }
  .s13 .col { position: absolute; top: 450px; width: 340px; }
  .s13 .col h2 { margin: 0; font-size: 32px; line-height: 44px; font-weight: 700; color: #13253D; }
  .s13 .col p { margin: 11px 0 0; width: 270px; font-size: 20px; line-height: 25px; color: #3A3A3A; }
  .s13 .col ul { margin: 20px 0 0; padding: 0; list-style: none; font-size: 20px; line-height: 33px; color: #3A3A3A; white-space: nowrap; }
  /* 14) سجل المخاطر */
  .s14 .sub { top: 147px; font-size: 18px; line-height: 26px; color: var(--gray); }
  .s14 .th { position: absolute; top: 225px; font-size: 26px; line-height: 32px; font-weight: 700; color: var(--teal); white-space: nowrap; }
  .s14 .pn { position: absolute; top: 277px; inset-inline-start: 0; width: 1283px; height: 450px; background: #fff; border: 2px solid var(--teal); border-bottom: 0; border-start-end-radius: 52px; }
  .s14 .sep { position: absolute; inset-inline-start: 88px; width: 1104px; height: 2px; background: #CCD5DC; }
  .s14 .td { position: absolute; font-size: 20px; line-height: 28px; color: var(--gray); white-space: nowrap; }
  .s14 .td.b { font-weight: 700; } .s14 .hi { color: var(--orange); } .s14 .md { color: #536A85; } .s14 .lo { color: var(--teal); }
  .s14 .ob { position: absolute; top: 569px; inset-inline-start: 0; width: 1237px; height: 151px; background: var(--orange); border-start-end-radius: 40px; }
  .s14 .tg { position: absolute; top: 552px; inset-inline-start: 72px; width: 318px; height: 57px; border-radius: 8px; background: var(--navy); color: #fff; font-size: 22px; line-height: 57px; font-weight: 700; padding-inline-start: 26px; white-space: nowrap; }
  .s14 .op { position: absolute; margin: 0; top: 633px; inset-inline-start: 98px; width: 1120px; font-size: 22px; line-height: 30px; color: #fff; }
  /* 15) لوحة المؤشرات */
  .s15 { background: var(--night) !important; }
  .s15 .low { position: absolute; top: 270px; inset-inline-start: 0; width: 1280px; height: 450px; background: var(--slate); border-start-end-radius: 50px; }
  .s15 .ds { position: absolute; margin: 0; top: 147px; inset-inline-start: 98px; width: 440px; font-size: 18px; line-height: 26px; color: #C8D0DA; }
  .s15 .k { position: absolute; width: 270px; }
  .s15 .k > * { display: block; margin: 0; white-space: nowrap; }
  .s15 .k .l { font-size: 22px; line-height: 30px; font-weight: 700; color: #CAD3DE; }
  .s15 .k .v { margin-top: 15px; font-size: 36px; line-height: 40px; font-weight: 700; color: #25AF9F; }
  .s15 .k .s { margin-top: 10px; font-size: 17px; line-height: 22px; color: #15887C; }
  .s15 .crd { position: absolute; top: 54px; inset-inline-start: 675px; width: 551px; height: 612px; background: var(--teal); border-radius: 20px; }
  .s15 .ct { position: absolute; margin: 0; top: 86px; inset-inline-start: 740px; font-size: 24px; line-height: 32px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s15 .cap { position: absolute; margin: 0; top: 567px; inset-inline-start: 740px; width: 420px; font-size: 20px; line-height: 25px; color: #fff; }
  .s15 .chart { position: absolute; top: 154px; inset-inline-start: 735px; width: 450px; height: 362px; overflow: visible; }
  .s15 .chart text { font-family: var(--font); font-size: 18px; fill: #fff; }
  .s15 .bdg { position: absolute; top: 74px; inset-inline-start: 1077px; width: 160px; height: 186px; border-radius: 10px; background: var(--orange); color: #fff; text-align: center; }
  .s15 .bdg i { position: absolute; top: 38px; inset-inline-start: 68px; width: 24px; height: 20px; background: #fff; clip-path: polygon(50% 0, 100% 100%, 0 100%); }
  .s15 .bdg b { position: absolute; top: 86px; inset-inline-start: 0; width: 160px; font-size: 46px; line-height: 50px; }
  .s15 .bdg span { position: absolute; top: 137px; inset-inline-start: 0; width: 160px; font-size: 18px; line-height: 24px; font-weight: 700; }"""


# ---------- الشرائح ----------
S1 = ('\n    <div class="grid"></div>'
      '\n    <div class="logo">' + LOGO_SVG + '<span>§S1_LOGO§</span></div>'
      '\n    <img class="cover" src="' + A + 'cover.jpg" alt="§S1_ALT§">'
      '\n    <div class="band"></div>'
      '\n    <div class="panel"><h1>§S1_T1§</h1><p class="l2">§S1_T2§</p><p class="l3">§S1_T3§</p></div>'
      '\n    <div class="launch"><p class="a">§S1_LA§</p><p class="b">§S1_LB§</p></div>\n  ')


def goal(n, cx, dy, icon):
    return ('\n    <div class="gc" style="top:%dpx;inset-inline-start:%dpx">'
            '<span class="num" style="top:%dpx">0%d</span><div class="ic">%s</div><p class="v">§S2_V%d§</p><h2 class="h">§S2_H%d§</h2><p class="p">§S2_P§</p></div>'
            % (dy, cx - 150, 234 - dy, n, ICONS[icon], n, n))


S2 = (deco(-230, 150, 430, 'rgb(255 255 255 / .07)') + deco(1025, -330, 650, 'rgb(255 255 255 / .07)')
      + '\n    <h1 class="ttl c wt">§S2_T§</h1><p class="sub c wt">§SUB§</p>'
      + '\n    <div class="card"></div>'
      + goal(1, 297, 0, 'coins') + goal(2, 640, -8, 'cash') + goal(3, 982, -17, 'crowd') + '\n  ')


def s3_rows():
    out = ''
    icons = ['globe', 'phone', 'wings', 'gauge']
    for i, y in enumerate([399, 479, 559, 639]):
        n = i + 1
        out += ('\n    <div class="crit" style="top:%dpx"><span class="ic">%s</span><span>§S3_C%d§</span></div>' % (y - 23, ICONS[icons[i]], n))
        out += '<span class="td a" style="top:%dpx;inset-inline-start:437px;width:286px">§S3_A%d§</span>' % (y - 15, n)
        out += '<span class="td" style="top:%dpx;inset-inline-start:723px;width:256px">§S3_B%d§</span>' % (y - 15, n)
        out += '<span class="td" style="top:%dpx;inset-inline-start:979px;width:258px">§S3_X%d§</span>' % (y - 15, n)
    return out


S3 = (deco(-330, -330, 480, '#EFF4F3') + deco(1075, 110, 500, '#EFF4F3')
      + '\n    <h1 class="ttl c">§S3_T§</h1><p class="sub c">§SUB§</p>'
      + '\n    <div class="tb"></div><div class="hl"></div><div class="vl"></div><div class="pa"></div>'
      + '<div class="fade" style="inset-inline-start:39px"></div><div class="fade" style="inset-inline-start:1233px"></div><div class="fade" style="inset-inline-start:975px"></div>'
      + '\n    <span class="th" style="inset-inline-start:88px">§S3_H0§</span>'
      + '<span class="th wt" style="inset-inline-start:437px;width:286px">§S3_H1§</span>'
      + '<span class="th" style="inset-inline-start:723px;width:256px">§S3_H2§</span>'
      + '<span class="th" style="inset-inline-start:979px;width:258px">§S3_H3§</span>'
      + s3_rows() + '\n  ')


def persona(n, top, icon):
    cols = ''
    for j, x in enumerate([255, 397, 554]):
        cols += '<span class="lb" style="inset-inline-start:%dpx">§S4_L%d§</span><span class="vv" style="inset-inline-start:%dpx">§S4_V%d%d§</span>' % (x, j + 1, x - 1, n, j + 1)
    return ('\n    <div class="pc" style="top:%dpx"><span class="ic">%s</span><h2 class="nm">§S4_N%d§</h2><span class="dv"></span>%s<p class="ds">§S4_D§</p></div>'
            % (top, ICONS[icon], n, cols))


S4 = (deco(-330, -330, 480, '#E6F1EF') + deco(240, 425, 560, '#E8F3F1')
      + '\n    <h1 class="ttl">§S4_T§</h1><p class="sub">§SUB§</p><p class="body">§S4_BODY§</p>'
      + persona(1, 69, 'users') + persona(2, 361, 'person') + '\n  ')


def tier(n, cx, on=False):
    return ('\n    <div class="gc%s" style="top:0;inset-inline-start:%dpx"><p class="pr">§S5_P%d§</p><span class="pl">§S5_N%d§</span><p class="ds">§S5_D§</p></div>'
            % (' on' if on else '', cx - 150, n, n))


S5 = (deco(1060, -260, 520, '#E9F3F2') + deco(-470, 400, 500, '#E9F3F2')
      + '\n    <h1 class="ttl c">§S5_T§</h1><p class="sub c">§SUB§</p>'
      + '\n    <div class="tb"></div><div class="vl"></div><div class="hi"></div>'
      + '<div class="fade" style="inset-inline-start:29px"></div><div class="fade" style="inset-inline-start:1243px"></div><div class="fade" style="inset-inline-start:332px"></div>'
      + tier(1, 185) + tier(2, 488) + tier(3, 792, True) + tier(4, 1095) + '\n  ')


def s6_table():
    xs = [108, 383, 613, 907]
    out = ''
    for x in [362, 593, 887]:
        out += '<span class="cl" style="top:297px;height:71px;inset-inline-start:%dpx;background:rgb(255 255 255 / .45)"></span>' % x
        out += '<span class="cl" style="top:371px;height:294px;inset-inline-start:%dpx;background:#D3DADF"></span>' % x
    for j, x in enumerate(xs):
        out += '<span class="cell h" style="top:317px;inset-inline-start:%dpx">§S6_H%d§</span>' % (x, j + 1)
    for i, y in enumerate([407, 481, 556, 629]):
        for j, x in enumerate(xs):
            cls = 'cell o' if i == 2 else 'cell'
            dx = 2 if (i == 2 and j in (0, 1, 3)) else 0
            out += '<span class="%s" style="top:%dpx;inset-inline-start:%dpx">§S6_%d%d§</span>' % (cls, y - 15, x + dx, i + 1, j + 1)
    return out


S6 = ('\n    <div class="top">' + deco(790, -330, 600, 'rgb(255 255 255 / .07)') + '</div><div class="rule"></div>'
      + '\n    <h1 class="ttl wt">§S6_T§</h1><p class="para">§S6_P§</p>'
      + '\n    <div class="r1"></div><div class="r3"></div>' + s6_table() + '\n  ')


def step(n, cx):
    return ('\n    <div class="gc" style="top:0;inset-inline-start:%dpx"><span class="big">0%d</span><span class="pill p%d">§S7_N%d§</span>'
            '<span class="q">§S7_Q%d§</span><p class="d">§S7_D§</p></div>' % (cx - 150, n, n, n, n))


def arrow(x1, x2):
    w = x2 - x1
    return ('<svg class="arr" style="inset-inline-start:%dpx;width:%dpx" viewBox="0 0 %d 14" aria-hidden="true">'
            '<path d="M0 7H%d" stroke="currentColor" stroke-width="2"/><path d="M%d 1.5 %d 7 %d 12.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
            % (x1, w, w, w - 2, w - 7, w - 1, w - 7))


S7 = (deco(965, -100, 600, '#F1FAF9') + deco(1250, 320, 300, '#F1FAF9')
      + '\n    <h1 class="ttl">§S7_T§</h1><p class="sub">§SUB§</p>'
      + '\n    <div class="box"></div>'
      + step(1, 197) + step(2, 488) + step(3, 790) + step(4, 1082)
      + '\n    ' + arrow(303, 384) + arrow(594, 686) + arrow(896, 978) + '\n  ')


def wk(n, y, bullets):
    li = ''.join('<li><span class="star">✦</span>§S8_B%d%d§</li>' % (n, k + 1) for k in range(bullets))
    return ('\n    <span class="dot" style="top:%dpx"></span><span class="day" style="top:%dpx">§S8_D%d§</span>'
            '<span class="amt" style="top:%dpx">§S8_A%d§</span><span class="cum" style="top:%dpx">§S8_C%d§</span>'
            '<ul class="bl" style="top:%dpx">%s</ul>' % (y - 10, y - 20, n, y - 21, n, y + 30, n, y + 66, li))


S8 = (deco(760, -550, 600, '#EEF7F6') + deco(1095, 360, 500, '#EEF7F6')
      + '\n    <div class="tl"></div><div class="or"></div>'
      + '\n    <h1 class="ttl wt">§S8_T§</h1><p class="sub">§S8_SUB§</p>'
      + '\n    <h2 class="oh">§S8_OH§</h2><p class="op">§S8_OP§</p>'
      + '\n    <div class="line"></div>'
      + '<span class="hd" style="inset-inline-start:617px">§S8_HD§</span><span class="hd" style="inset-inline-start:747px">§S8_HF§</span>'
      + wk(1, 166, 2) + wk(2, 371, 1) + wk(3, 546, 1) + '\n  ')


def phase(n, x, top, cx):
    return ('\n    <div class="cc" style="top:%dpx;inset-inline-start:%dpx"><span class="tag">§S9_PH%d§</span></div>'
            '<div class="gc" style="top:0;inset-inline-start:%dpx"><h2 class="nm">§S9_N%d§</h2><span class="dy">§S9_DY%d§</span>'
            '<p class="vv">§S9_V%d§</p><p class="ds">§S9_D§</p></div>' % (top, x, n, cx - 195, n, n, n))


S9 = (deco(-330, -330, 480, 'rgb(255 255 255 / .06)') + deco(1160, 110, 400, 'rgb(255 255 255 / .06)')
      + '\n    <h1 class="ttl wt">§S9_T§</h1><p class="sub">§SUB§</p>'
      + phase(1, 45, 290, 240) + phase(2, 445, 237, 640) + phase(3, 845, 176, 1040) + '\n  ')


def s10_cal():
    cols = [36, 197, 363, 536, 715, 898, 1072, 1244]
    rows = [204, 335, 458, 590]
    out = ''.join('<span class="h" style="top:%dpx"></span>' % y for y in rows[1:])
    out += ''.join('<span class="v" style="inset-inline-start:%dpx"></span>' % (x - 1) for x in cols[1:-1])
    out += '<div class="fd"></div>'
    centers = [230, 357, 482, 614]
    d = 1
    for r in range(4):
        for c in range(7):
            out += '<span class="dn" style="top:%dpx;inset-inline-start:%dpx;width:%dpx">%02d</span>' % (centers[r] - 12, cols[c], cols[c + 1] - cols[c] - 11, d)
            d += 1
    bars = [(581, 264, 611, 'var(--teal)', '#fff', 1), (107, 393, 889, 'var(--orange)', '#fff', 2), (106, 512, 225, '#10182A', '#fff', 3), (448, 648, 361, '#C9D3DF', '#1E2A3C', 4)]
    for x, y, w, bg, fg, n in bars:
        out += '<span class="bar" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;background:%s;color:%s">§S10_B%d§</span>' % (y, x, w, bg, fg, n)
    return out


S10 = (deco(-330, -330, 480, '#E9F3F2')
       + '\n    <h1 class="ttl c">§S10_T§</h1><p class="sub c">§SUB§</p>'
       + '\n    <div class="cal"></div>' + s10_cal() + '\n  ')


def kpi(n, cx, icon):
    return ('\n    <div class="gc" style="top:0;inset-inline-start:%dpx"><span class="ic">%s</span><span class="lb">§S11_L%d§</span><span class="vv">§S11_V%d§</span></div>'
            % (cx - 140, ICONS[icon], n, n))


def bv(cx, lab, val):
    return '<div class="bv" style="top:582px;inset-inline-start:%dpx"><span>%s</span><b>%s</b></div>' % (cx - 100, lab, val)


S11 = (deco(-330, -330, 480, '#E9F3F2') + deco(1000, -500, 600, '#E9F3F2')
       + '\n    <h1 class="ttl c">§S11_T§</h1>'
       + kpi(1, 220, 'wings') + kpi(2, 500, 'chest') + kpi(3, 780, 'pie') + kpi(4, 1060, 'search')
       + '<span class="dv" style="inset-inline-start:360px"></span><span class="dv" style="inset-inline-start:640px"></span><span class="dv" style="inset-inline-start:920px"></span>'
       + '\n    <div class="pn"></div><div class="wl"></div>'
       + '<span class="hb" style="inset-inline-start:158px">§S11_HA§</span><span class="hb" style="inset-inline-start:719px">§S11_HB§</span>'
       + bv(193, '§S11_BL§', '<bdi dir="ltr">45%</bdi>') + bv(359, '§S11_BL§', '<bdi dir="ltr">55%</bdi>') + bv(526, '§S11_BL§', '<bdi dir="ltr">100,000</bdi>')
       + bv(794, '§S11_BR§', '<bdi dir="ltr">$500,000</bdi>') + bv(1044, '§S11_BR§', '<bdi dir="ltr">$400,000</bdi>') + '\n  ')


def member(n, x):
    return ('\n    <div class="tm" style="inset-inline-start:%dpx"><img src="%steam-%d.jpg" alt="§S12_ALT§"><span class="tag">§S12_R%d§</span>'
            '<h2 class="nm">§S12_N%d§</h2><p class="ds">§S12_D§</p></div>' % (x, A, n, n, n))


S12 = (deco(-300, 135, 470, '#1A324A') + deco(1165, 625, 400, '#1A324A')
       + '\n    <h1 class="ttl c wt">§S12_T§</h1>'
       + member(1, 83) + member(2, 467) + member(3, 850) + '\n  ')


def tool(n, x, cx):
    return ('\n    <span class="n" style="inset-inline-start:%dpx">0%d</span><div class="col" style="inset-inline-start:%dpx"><h2>§S13_H%d§</h2><p>§S13_P§</p>'
            '<ul><li><span class="star">✦</span>§S13_B§</li><li><span class="star">✦</span>§S13_B§</li></ul></div>' % (cx - 48, n, x, n))


S13 = ('\n    <img class="ph" src="' + A + 'tooling.jpg" alt="§S13_ALT§"><div class="pn"></div>'
       + '\n    <h1 class="ttl">§S13_T§</h1><p class="sub">§S13_SUB§</p>'
       + tool(1, 98, 147) + tool(2, 501, 546) + tool(3, 893, 938) + '\n  ')


def s14_rows():
    out = ''.join('<span class="sep" style="top:%dpx"></span>' % y for y in (348, 407, 466))
    lv = [('hi', 'md'), ('md', 'md'), ('hi', 'lo'), ('lo', 'md')]
    for i, y in enumerate([321, 380, 439, 498]):
        n = i + 1
        out += '<span class="td" style="top:%dpx;inset-inline-start:98px">§S14_R%d§</span>' % (y - 14, n)
        out += '<span class="td b %s" style="top:%dpx;inset-inline-start:437px">§S14_%s§</span>' % (lv[i][0], y - 14, lv[i][0].upper())
        out += '<span class="td b %s" style="top:%dpx;inset-inline-start:623px">§S14_%s§</span>' % (lv[i][1], y - 14, lv[i][1].upper())
        out += '<span class="td" style="top:%dpx;inset-inline-start:850px">§S14_M%d§</span>' % (y - 14, n)
    return out


S14 = (deco(960, -330, 600, '#E9F3F2')
       + '\n    <h1 class="ttl">§S14_T§</h1><p class="sub">§S14_SUB§</p>'
       + '\n    <span class="th" style="inset-inline-start:98px">§S14_H1§</span><span class="th" style="inset-inline-start:437px">§S14_H2§</span>'
       + '<span class="th" style="inset-inline-start:621px">§S14_H3§</span><span class="th" style="inset-inline-start:848px">§S14_H4§</span>'
       + '\n    <div class="pn"></div>' + s14_rows()
       + '\n    <div class="ob"></div><span class="tg">§S14_TG§</span><p class="op">§S14_OP§</p>\n  ')


def k15(n, x, y):
    return ('<div class="k" style="top:%dpx;inset-inline-start:%dpx"><span class="l">§S15_L%d§</span><span class="v">§S15_V%d§</span><span class="s">§S15_S%d§</span></div>'
            % (y, x, n, n, n))


S15 = ('\n    <div class="low"></div>'
       + '\n    <h1 class="ttl wt">§S15_T§</h1><p class="ds">§S15_D§</p>'
       + '\n    ' + k15(1, 98, 329) + k15(2, 380, 329) + k15(3, 98, 501) + k15(4, 382, 501)
       + '\n    <div class="crd"></div><h2 class="ct">§S15_CT§</h2><svg class="chart" id="cf-chart" viewBox="0 0 450 362" aria-hidden="true"></svg>'
       + '<p class="cap">§S15_CAP§</p>'
       + '\n    <div class="bdg"><i></i><b>86%</b><span>§S15_GR§</span></div>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15]

# ---------- الرسم الخطي ----------
JSON_BLOCKS = {'chart-data': {
    'ar': {'labels': ['نص هنا', 'نص هنا', 'نص هنا', 'نص هنا'], 'max': 300, 'grid': [100, 200, 300],
           'series': [{'name': 'السلسلة 1', 'color': '#FFFFFF', 'values': [280, 100, 190, 305]},
                      {'name': 'السلسلة 2', 'color': '#FC913B', 'values': [90, 290, 25, 129]},
                      {'name': 'السلسلة 3', 'color': '#11182B', 'values': [50, 48, 150, 61]}]},
    'en': {'labels': ['Text here', 'Text here', 'Text here', 'Text here'], 'max': 300, 'grid': [100, 200, 300],
           'series': [{'name': 'Series 1', 'color': '#FFFFFF', 'values': [280, 100, 190, 305]},
                      {'name': 'Series 2', 'color': '#FC913B', 'values': [90, 290, 25, 129]},
                      {'name': 'Series 3', 'color': '#11182B', 'values': [50, 48, 150, 61]}]},
}}

EXTRA_SCRIPT = """  // رسم خطي ناعم من كتلة chart-data؛ الفئة الأولى في جهة البداية، والقيم على مقياس 0..max
  function drawChart() {
    var svg = document.getElementById('cf-chart'); if (!svg) return;
    var d = JSON.parse(document.getElementById('chart-data').textContent);
    var W = 450, x0 = 8, x1 = 443, base = 318, H = 300, n = d.labels.length;
    var step = (x1 - x0) / n, ns = 'http://www.w3.org/2000/svg';
    function X(i) { var x = x0 + step * (i + .5); return RTL ? W - x : x; }
    function Y(v) { return base - v / d.max * H; }
    function el(t, a) { var e = document.createElementNS(ns, t); for (var k in a) e.setAttribute(k, a[k]); svg.appendChild(e); return e; }
    d.grid.forEach(function (g) { el('line', { x1: x0, x2: x1, y1: Y(g), y2: Y(g), stroke: 'rgba(255,255,255,.75)', 'stroke-width': 1.2, 'stroke-dasharray': '4 3' }); });
    el('line', { x1: x0, x2: x1, y1: base, y2: base, stroke: '#CFE6E3', 'stroke-width': 2.5 });
    d.labels.forEach(function (l, i) { var t = el('text', { x: X(i), y: base + 33, 'text-anchor': 'middle' }); t.textContent = l; });
    d.series.forEach(function (s) {
      var p = s.values.map(function (v, i) { return [X(i), Y(v)]; }), path = 'M' + p[0][0] + ' ' + p[0][1];
      for (var i = 0; i < p.length - 1; i++) {
        var a = p[i - 1] || p[i], b = p[i], c = p[i + 1], e = p[i + 2] || c;
        path += ' C' + (b[0] + (c[0] - a[0]) / 6) + ' ' + (b[1] + (c[1] - a[1]) / 6) + ' ' + (c[0] - (e[0] - b[0]) / 6) + ' ' + (c[1] - (e[1] - b[1]) / 6) + ' ' + c[0] + ' ' + c[1];
      }
      el('path', { d: path, fill: 'none', stroke: s.color, 'stroke-width': 5, 'stroke-linecap': 'round' });
    });
  }
  drawChart();"""

SAMPLE_EN = 'This is a sample text. Insert your desired text here.'
SAMPLE_AR = 'هذا نص توضيحي. أضف النص المطلوب هنا.'

STR = {
    'en': {
        'SUB': 'You can add a subheading here',
        'S1_LOGO': 'YOUR COMPANY LOGO HERE', 'S1_ALT': 'A group of young people looking at a phone together',
        'S1_T1': 'CROWDFUNDING', 'S1_T2': 'CAMPAIGN PLAN', 'S1_T3': 'PRESENTATION TEMPLATE',
        'S1_LA': 'TARGET LAUNCH', 'S1_LB': 'OCT 15, 2035',
        'S2_T': 'Campaign Goals', 'S2_V1': '$100K', 'S2_V2': '$250K', 'S2_V3': '5,000',
        'S2_H1': 'Funding Goal', 'S2_H2': 'Stretch Goal', 'S2_H3': 'Target Backers', 'S2_P': SAMPLE_EN,
        'S3_T': 'Platform Selection', 'S3_H0': 'Criteria', 'S3_H1': 'Platform A', 'S3_H2': 'Platform B', 'S3_H3': 'Platform C',
        'S3_C1': 'Traffic', 'S3_C2': 'Hardware Audience', 'S3_C3': 'Equity Option', 'S3_C4': 'International Reach',
        'S3_A1': 'High', 'S3_A2': 'Medium', 'S3_A3': 'High', 'S3_A4': 'High',
        'S3_B1': 'Low', 'S3_B2': 'Low', 'S3_B3': 'Medium', 'S3_B4': 'High',
        'S3_X1': 'Add your text', 'S3_X2': 'Add your text', 'S3_X3': 'Add your text', 'S3_X4': 'Add your text',
        'S4_T': 'Audience & Persona',
        'S4_BODY': 'This is a sample text. Insert your desired text here. Add your text. This is a sample text. Insert your desired text here. This is a sample text.',
        'S4_N1': 'Early Adopter', 'S4_N2': 'Executive Innovator', 'S4_L1': 'Age', 'S4_L2': 'Income', 'S4_L3': 'Location',
        'S4_V11': '28–40', 'S4_V12': '$80K+', 'S4_V13': 'US', 'S4_V21': '35–55', 'S4_V22': '$100K+', 'S4_V23': 'UK',
        'S4_D': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'S5_T': 'Reward Architecture', 'S5_P1': '$25', 'S5_P2': '$99', 'S5_P3': '$129', 'S5_P4': '$199',
        'S5_N1': 'EARLY BIRD TIER', 'S5_N2': 'STANDARD TIER', 'S5_N3': 'PREMIUM BUNDLE', 'S5_N4': 'LIMITED EDITION',
        'S5_D': 'This is a sample text. Insert your desired text here. Add your text',
        'S6_T': 'Funding Math',
        'S6_P': 'This is a sample text. Insert your desired text here. This is a sample text. Add your text here. This is a sample text. Insert your desired text here. This is a sample text. Add your text here. This is a sample text.',
        'S6_H1': 'Tier', 'S6_H2': 'Price', 'S6_H3': 'Expected Sales', 'S6_H4': 'Revenue',
        'S6_11': 'Supporter', 'S6_12': '$10', 'S6_13': '500', 'S6_14': 'Add your text',
        'S6_21': 'Early Bird', 'S6_22': '$99', 'S6_23': '2,000', 'S6_24': 'Add your text',
        'S6_31': 'Standard', 'S6_32': '$129', 'S6_33': '1,200', 'S6_34': 'Add your text',
        'S6_41': 'Duo Pack', 'S6_42': '$239', 'S6_43': '400', 'S6_44': 'Add your text',
        'S7_T': 'Pre-Launch Roadmap', 'S7_N1': 'PRE-LAUNCH', 'S7_N2': 'LAUNCH', 'S7_N3': 'FUNDING', 'S7_N4': 'PRODUCTION',
        'S7_Q1': 'Q1 2035', 'S7_Q2': 'Q2 2035', 'S7_Q3': 'Q3 2035', 'S7_Q4': 'Q2 2036', 'S7_D': 'This is a sample text. Insert your desired text here.',
        'S8_T': 'Launch Week Plan', 'S8_SUB': 'You can add a subheading here', 'S8_OH': 'This is a sample text.',
        'S8_OP': 'This is a sample text. Insert your desired text here. This is a sample text. Add your text here.',
        'S8_HD': 'DAY', 'S8_HF': 'FUNDING TARGET', 'S8_D1': '01', 'S8_D2': '03', 'S8_D3': '07',
        'S8_A1': '$25,000', 'S8_A2': '$40,000', 'S8_A3': '$75,000',
        'S8_C1': '30% Cumulative Funding', 'S8_C2': '45% Cumulative Funding', 'S8_C3': '50% Cumulative Funding',
        'S8_B11': 'Add key activities here', 'S8_B12': 'This is a sample text for key activities', 'S8_B21': 'Add key activities here', 'S8_B31': 'Add key activities here',
        'S9_T': 'Live Campaign Cadence', 'S9_PH1': 'PHASE 1', 'S9_PH2': 'PHASE 2', 'S9_PH3': 'PHASE 3',
        'S9_N1': 'Launch Week', 'S9_N2': 'Growth', 'S9_N3': 'Final Push', 'S9_DY1': 'Day 1-7', 'S9_DY2': 'Day 8-20', 'S9_DY3': 'Day 21-30',
        'S9_V1': '$350K', 'S9_V2': '$100K', 'S9_V3': '$50K', 'S9_D': 'This is a sample text. Insert your desired text here. This is a sample text. Add text here',
        'S10_T': 'Content Calendar', 'S10_B1': 'Weekly Themes', 'S10_B2': 'Social Posts', 'S10_B3': 'Newsletter', 'S10_B4': 'Video Updates',
        'S11_T': 'Marketing Budget', 'S11_L1': 'Total Budget', 'S11_L2': 'Expected Revenue', 'S11_L3': 'Target Leads', 'S11_L4': 'Target ROAS',
        'S11_V1': '$100,000', 'S11_V2': '$500,000', 'S11_V3': '20,000', 'S11_V4': '5.0x',
        'S11_HA': 'Budget Allocation', 'S11_HB': 'Revenue Forecast', 'S11_BL': 'Add text', 'S11_BR': 'Add text here',
        'S12_T': 'Team & Roles', 'S12_ALT': 'Team member portrait', 'S12_R1': 'EXECUTIVE', 'S12_R2': 'MARKETING', 'S12_R3': 'OPERATIONS',
        'S12_N1': 'Michael Carter', 'S12_N2': 'Sarah Mitchell', 'S12_N3': 'Olivia Lee', 'S12_D': SAMPLE_EN,
        'S13_T': 'Tooling Stack', 'S13_SUB': 'Add subheading here', 'S13_ALT': 'Two colleagues reviewing charts on printed reports',
        'S13_H1': 'Marketing', 'S13_H2': 'Analytics', 'S13_H3': 'Community', 'S13_P': SAMPLE_EN, 'S13_B': 'This is a sample text',
        'S14_T': 'Risk Register', 'S14_SUB': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'S14_H1': 'Risk', 'S14_H2': 'Impact', 'S14_H3': 'Probability', 'S14_H4': 'Mitigation',
        'S14_R1': 'Ad costs increase', 'S14_R2': 'Video delay', 'S14_R3': 'Manufacturing issue', 'S14_R4': 'Low launch momentum',
        'S14_HI': 'High', 'S14_MD': 'Medium', 'S14_LO': 'Low',
        'S14_M1': 'This is a sample text', 'S14_M2': 'Add your desired text here', 'S14_M3': 'This is a sample text. Add text', 'S14_M4': 'Add your desired text here',
        'S14_TG': 'Critical Risk Threshold', 'S14_OP': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
        'S15_T': 'KPI Dashboard', 'S15_D': 'This is a sample text. Add text here. Insert your desired text here. This is a sample text.',
        'S15_L1': 'Total Funds Raised', 'S15_V1': '$145,200', 'S15_S1': '58% of $250k goal',
        'S15_L2': 'Total Backers', 'S15_V2': '1,320', 'S15_S2': 'Avg. Pledge: $100/backer',
        'S15_L3': 'Total Page Views', 'S15_V3': '48,500', 'S15_S3': '2.7% Conversion rate',
        'S15_L4': 'Time Remaining', 'S15_V4': '14 days left', 'S15_S4': 'Ends on 28 May',
        'S15_CT': 'Chart title', 'S15_CAP': 'This is a space for chart caption or description. Insert your desired text here.', 'S15_GR': 'GROWTH',
    },
    'ar': {
        'SUB': 'يمكنك إضافة عنوان فرعي هنا',
        'S1_LOGO': 'ضع شعار شركتك هنا', 'S1_ALT': 'مجموعة من الشباب ينظرون معًا إلى هاتف',
        'S1_T1': 'التمويل الجماعي', 'S1_T2': 'خطة الحملة', 'S1_T3': 'قالب عرض تقديمي',
        'S1_LA': 'الإطلاق المستهدف', 'S1_LB': '15 أكتوبر 2035',
        'S2_T': 'أهداف الحملة', 'S2_V1': '<bdi dir="ltr">$100K</bdi>', 'S2_V2': '<bdi dir="ltr">$250K</bdi>', 'S2_V3': '<bdi dir="ltr">5,000</bdi>',
        'S2_H1': 'هدف التمويل', 'S2_H2': 'الهدف الإضافي', 'S2_H3': 'الداعمون المستهدفون', 'S2_P': SAMPLE_AR,
        'S3_T': 'اختيار المنصة', 'S3_H0': 'المعيار', 'S3_H1': 'المنصة أ', 'S3_H2': 'المنصة ب', 'S3_H3': 'المنصة ج',
        'S3_C1': 'حجم الزيارات', 'S3_C2': 'جمهور الأجهزة', 'S3_C3': 'خيار الحصص', 'S3_C4': 'الانتشار الدولي',
        'S3_A1': 'مرتفع', 'S3_A2': 'متوسط', 'S3_A3': 'مرتفع', 'S3_A4': 'مرتفع',
        'S3_B1': 'منخفض', 'S3_B2': 'منخفض', 'S3_B3': 'متوسط', 'S3_B4': 'مرتفع',
        'S3_X1': 'أضف نصك', 'S3_X2': 'أضف نصك', 'S3_X3': 'أضف نصك', 'S3_X4': 'أضف نصك',
        'S4_T': 'الجمهور والشخصيات',
        'S4_BODY': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك. هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'S4_N1': 'المتبنّي المبكر', 'S4_N2': 'المبتكر التنفيذي', 'S4_L1': 'العمر', 'S4_L2': 'الدخل', 'S4_L3': 'الموقع',
        'S4_V11': '<bdi dir="ltr">28–40</bdi>', 'S4_V12': '<bdi dir="ltr">$80K+</bdi>', 'S4_V13': 'أمريكا',
        'S4_V21': '<bdi dir="ltr">35–55</bdi>', 'S4_V22': '<bdi dir="ltr">$100K+</bdi>', 'S4_V23': 'بريطانيا',
        'S4_D': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'S5_T': 'هيكل المكافآت', 'S5_P1': '<bdi dir="ltr">$25</bdi>', 'S5_P2': '<bdi dir="ltr">$99</bdi>', 'S5_P3': '<bdi dir="ltr">$129</bdi>', 'S5_P4': '<bdi dir="ltr">$199</bdi>',
        'S5_N1': 'فئة الحجز المبكر', 'S5_N2': 'الفئة القياسية', 'S5_N3': 'الباقة المميزة', 'S5_N4': 'الإصدار المحدود',
        'S5_D': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك',
        'S6_T': 'حسابات التمويل',
        'S6_P': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف نصك هنا. هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف نصك هنا. هذا نص توضيحي.',
        'S6_H1': 'الفئة', 'S6_H2': 'السعر', 'S6_H3': 'المبيعات المتوقعة', 'S6_H4': 'الإيراد',
        'S6_11': 'داعم', 'S6_12': '<bdi dir="ltr">$10</bdi>', 'S6_13': '500', 'S6_14': 'أضف نصك',
        'S6_21': 'حجز مبكر', 'S6_22': '<bdi dir="ltr">$99</bdi>', 'S6_23': '<bdi dir="ltr">2,000</bdi>', 'S6_24': 'أضف نصك',
        'S6_31': 'قياسية', 'S6_32': '<bdi dir="ltr">$129</bdi>', 'S6_33': '<bdi dir="ltr">1,200</bdi>', 'S6_34': 'أضف نصك',
        'S6_41': 'باقة مزدوجة', 'S6_42': '<bdi dir="ltr">$239</bdi>', 'S6_43': '400', 'S6_44': 'أضف نصك',
        'S7_T': 'خارطة ما قبل الإطلاق', 'S7_N1': 'ما قبل الإطلاق', 'S7_N2': 'الإطلاق', 'S7_N3': 'التمويل', 'S7_N4': 'الإنتاج',
        'S7_Q1': 'الربع 1 <bdi dir="ltr">2035</bdi>', 'S7_Q2': 'الربع 2 <bdi dir="ltr">2035</bdi>', 'S7_Q3': 'الربع 3 <bdi dir="ltr">2035</bdi>', 'S7_Q4': 'الربع 2 <bdi dir="ltr">2036</bdi>',
        'S7_D': SAMPLE_AR,
        'S8_T': 'خطة أسبوع الإطلاق', 'S8_SUB': 'يمكنك إضافة عنوان فرعي هنا', 'S8_OH': 'هذا نص توضيحي.',
        'S8_OP': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف نصك هنا.',
        'S8_HD': 'اليوم', 'S8_HF': 'هدف التمويل', 'S8_D1': '01', 'S8_D2': '03', 'S8_D3': '07',
        'S8_A1': '<bdi dir="ltr">$25,000</bdi>', 'S8_A2': '<bdi dir="ltr">$40,000</bdi>', 'S8_A3': '<bdi dir="ltr">$75,000</bdi>',
        'S8_C1': 'تمويل تراكمي <bdi dir="ltr">30%</bdi>', 'S8_C2': 'تمويل تراكمي <bdi dir="ltr">45%</bdi>', 'S8_C3': 'تمويل تراكمي <bdi dir="ltr">50%</bdi>',
        'S8_B11': 'أضف الأنشطة الرئيسية هنا', 'S8_B12': 'هذا نص توضيحي للأنشطة الرئيسية', 'S8_B21': 'أضف الأنشطة الرئيسية هنا', 'S8_B31': 'أضف الأنشطة الرئيسية هنا',
        'S9_T': 'إيقاع الحملة المباشرة', 'S9_PH1': 'المرحلة 1', 'S9_PH2': 'المرحلة 2', 'S9_PH3': 'المرحلة 3',
        'S9_N1': 'أسبوع الإطلاق', 'S9_N2': 'النمو', 'S9_N3': 'الدفعة الأخيرة', 'S9_DY1': 'اليوم <bdi dir="ltr">1-7</bdi>', 'S9_DY2': 'اليوم <bdi dir="ltr">8-20</bdi>', 'S9_DY3': 'اليوم <bdi dir="ltr">21-30</bdi>',
        'S9_V1': '<bdi dir="ltr">$350K</bdi>', 'S9_V2': '<bdi dir="ltr">$100K</bdi>', 'S9_V3': '<bdi dir="ltr">$50K</bdi>',
        'S9_D': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف نصًا هنا',
        'S10_T': 'تقويم المحتوى', 'S10_B1': 'المحاور الأسبوعية', 'S10_B2': 'منشورات التواصل الاجتماعي', 'S10_B3': 'النشرة البريدية', 'S10_B4': 'تحديثات الفيديو',
        'S11_T': 'ميزانية التسويق', 'S11_L1': 'إجمالي الميزانية', 'S11_L2': 'الإيراد المتوقع', 'S11_L3': 'العملاء المستهدفون', 'S11_L4': 'العائد الإعلاني المستهدف',
        'S11_V1': '<bdi dir="ltr">$100,000</bdi>', 'S11_V2': '<bdi dir="ltr">$500,000</bdi>', 'S11_V3': '<bdi dir="ltr">20,000</bdi>', 'S11_V4': '<bdi dir="ltr">5.0x</bdi>',
        'S11_HA': 'توزيع الميزانية', 'S11_HB': 'توقعات الإيراد', 'S11_BL': 'أضف نصًا', 'S11_BR': 'أضف نصًا هنا',
        'S12_T': 'الفريق والأدوار', 'S12_ALT': 'صورة شخصية لعضو الفريق', 'S12_R1': 'الإدارة التنفيذية', 'S12_R2': 'التسويق', 'S12_R3': 'العمليات',
        'S12_N1': 'مايكل كارتر', 'S12_N2': 'سارة ميتشل', 'S12_N3': 'أوليفيا لي', 'S12_D': SAMPLE_AR,
        'S13_T': 'منظومة الأدوات', 'S13_SUB': 'أضف عنوانًا فرعيًا هنا', 'S13_ALT': 'زميلان يراجعان رسومًا بيانية في تقارير مطبوعة',
        'S13_H1': 'التسويق', 'S13_H2': 'التحليلات', 'S13_H3': 'المجتمع', 'S13_P': SAMPLE_AR, 'S13_B': 'هذا نص توضيحي',
        'S14_T': 'سجل المخاطر', 'S14_SUB': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'S14_H1': 'الخطر', 'S14_H2': 'الأثر', 'S14_H3': 'الاحتمالية', 'S14_H4': 'المعالجة',
        'S14_R1': 'ارتفاع تكاليف الإعلانات', 'S14_R2': 'تأخر الفيديو', 'S14_R3': 'مشكلة في التصنيع', 'S14_R4': 'ضعف زخم الإطلاق',
        'S14_HI': 'مرتفع', 'S14_MD': 'متوسط', 'S14_LO': 'منخفض',
        'S14_M1': 'هذا نص توضيحي', 'S14_M2': 'أضف النص المطلوب هنا', 'S14_M3': 'هذا نص توضيحي. أضف نصًا', 'S14_M4': 'أضف النص المطلوب هنا',
        'S14_TG': 'حدّ المخاطر الحرجة', 'S14_OP': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'S15_T': 'لوحة مؤشرات الأداء', 'S15_D': 'هذا نص توضيحي. أضف نصًا هنا. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'S15_L1': 'إجمالي الأموال المجمّعة', 'S15_V1': '<bdi dir="ltr">$145,200</bdi>', 'S15_S1': '<bdi dir="ltr">58%</bdi> من هدف <bdi dir="ltr">$250k</bdi>',
        'S15_L2': 'إجمالي الداعمين', 'S15_V2': '<bdi dir="ltr">1,320</bdi>', 'S15_S2': 'متوسط التعهد: <bdi dir="ltr">$100</bdi> لكل داعم',
        'S15_L3': 'إجمالي مشاهدات الصفحة', 'S15_V3': '<bdi dir="ltr">48,500</bdi>', 'S15_S3': 'معدل التحويل <bdi dir="ltr">2.7%</bdi>',
        'S15_L4': 'الوقت المتبقي', 'S15_V4': 'بقي 14 يومًا', 'S15_S4': 'تنتهي في 28 مايو',
        'S15_CT': 'عنوان الرسم', 'S15_CAP': 'هذه مساحة لتعليق الرسم أو وصفه. أضف النص المطلوب هنا.', 'S15_GR': 'نمو',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'marketing', 'icon': '🚀',
    'name': 'خطة حملة تمويل جماعي', 'nameEn': 'Crowdfunding Campaign Plan',
    'description': 'خمس عشرة شريحة لحملة تمويل جماعي: الأهداف، المنصة، الجمهور، المكافآت، الخطط، الميزانية، المخاطر والمؤشرات',
    'descriptionEn': '15 slides for a crowdfunding campaign: goals, platform, audience, rewards, plans, budget, risks and KPIs',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'أهداف الحملة', 'titleEn': 'Campaign Goals', 'needsData': True},
        {'title': 'اختيار المنصة', 'titleEn': 'Platform Selection'},
        {'title': 'الجمهور والشخصيات', 'titleEn': 'Audience & Persona', 'needsData': True},
        {'title': 'هيكل المكافآت', 'titleEn': 'Reward Architecture', 'needsData': True},
        {'title': 'حسابات التمويل', 'titleEn': 'Funding Math', 'needsData': True},
        {'title': 'خارطة ما قبل الإطلاق', 'titleEn': 'Pre-Launch Roadmap'},
        {'title': 'خطة أسبوع الإطلاق', 'titleEn': 'Launch Week Plan', 'needsData': True},
        {'title': 'إيقاع الحملة المباشرة', 'titleEn': 'Live Campaign Cadence', 'needsData': True},
        {'title': 'تقويم المحتوى', 'titleEn': 'Content Calendar'},
        {'title': 'ميزانية التسويق', 'titleEn': 'Marketing Budget', 'needsData': True},
        {'title': 'الفريق والأدوار', 'titleEn': 'Team & Roles'},
        {'title': 'منظومة الأدوات', 'titleEn': 'Tooling Stack'},
        {'title': 'سجل المخاطر', 'titleEn': 'Risk Register'},
        {'title': 'لوحة مؤشرات الأداء', 'titleEn': 'KPI Dashboard', 'needsData': True},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ قيم الرسم الخطي في شريحة لوحة المؤشرات تُعدَّل في كتلة JSON بالمعرّف chart-data.',
}
