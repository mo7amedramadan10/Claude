# -*- coding: utf-8 -*-
# نموذج «الاجتماع السنوي للشركة»: عشر شرائح بهوية داكنة وصفراء على خلفية كريمية (غلاف داكن، نظرة على العام، الأداء المالي،
# لوحة المؤشرات، توقعات السوق، الفريق والقيادة، المشاريع الكبرى، أبرز العمليات، الاستراتيجية المستقبلية، الختام).
KEY = 'sl-corporate-annual-meeting'
TITLE = {'ar': 'الاجتماع السنوي للشركة', 'en': 'Corporate Annual Meeting'}
COMMENT = 'نموذج «الاجتماع السنوي للشركة»: شريط جانبي رفيع بخطين وأيقونة، حرف M مفرّغ باهت في الزاوية، عناوين بجزء غامق وجزء رفيع، دوائر وبطاقات صفراء وداكنة، ورسوم SVG من كتل chart-data.'
VARS = '--ink: #160B05; --accent: #FFCB00; --yellow: #FFCB00; --cream: #FEF7EC; --gray: #B5ADA2; --text: #1A1A1A; --bg: #FEF7EC;'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/sl-corporate-annual-meeting/assets/'


def ic(body, fill=False, sw=1.7):
    if fill:
        return '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">%s</svg>' % body
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (sw, body))


I = {
    'helmet': ic('<path d="M13 19.5H9.2A5.2 5.2 0 0 1 4 14.3a8 8 0 0 1 16-.3v.6h2.6"/><path d="M13 19.5c2.2 0 4-1.4 4-3.4v-1.5"/><circle cx="8.6" cy="14.8" r="1.5"/>', sw=1.5),
    'ufo': ic('<path d="M7.2 10.4a4.8 4.8 0 0 1 9.6 0"/><ellipse cx="12" cy="12.2" rx="9" ry="2.9"/><path d="M3.3 13.2c.9 1.6 4.4 2.7 8.7 2.7s7.8-1.1 8.7-2.7"/><path d="M8.2 17.8l-.6 2M12 18.1v2M15.8 17.8l.6 2"/>', sw=1.6),
    'flower': ic('<circle cx="12" cy="12" r="2.2"/><circle cx="12" cy="6.6" r="2.7"/><circle cx="12" cy="17.4" r="2.7"/><circle cx="7.3" cy="9.3" r="2.7"/><circle cx="16.7" cy="9.3" r="2.7"/><circle cx="7.3" cy="14.7" r="2.7"/><circle cx="16.7" cy="14.7" r="2.7"/>', sw=1.5),
    'folder': ic('<path d="M13 19H4.5A1.5 1.5 0 0 1 3 17.5v-11A1.5 1.5 0 0 1 4.5 5h4.2l2 2.2h8.8A1.5 1.5 0 0 1 21 8.7V12"/><path d="M3 9.5h18"/><rect x="14.5" y="15" width="7" height="5" rx=".8"/><path d="M16.2 15v-1.4a1.8 1.8 0 0 1 3.6 0V15"/>', sw=1.5),
    'squares': ic('<rect x="3.5" y="3.5" width="11" height="11"/><rect x="9.5" y="9.5" width="11" height="11"/><path d="M9.5 3.5l-6 6M14.5 4.5l-5 5M14.5 9.5l-5 5M9.5 14.5l-5 0M20.5 14.5l-6 6M20.5 10.5l-1 -1M15.5 20.5l-1-1"/>', sw=1.4),
    'up': ic('<path d="M12 19V5M6 11l6-6 6 6"/>', sw=1.8),
    'left': ic('<path d="M19 12H5M11 6l-6 6 6 6"/>', sw=1.8),
    'right': ic('<path d="M5 12h14M13 6l6 6-6 6"/>', sw=1.8),
    'ne': ic('<path d="M7 17L17 7M8.5 7H17v8.5"/>', sw=1.8),
    'hands': ic('<circle cx="12" cy="5" r="2"/><path d="M12 8.2c-1.4 0-2.6 1.2-2.6 2.6 0 1.6 1.4 2.4 2.6 3.6 1.2-1.2 2.6-2 2.6-3.6 0-1.4-1.2-2.6-2.6-2.6z"/><path d="M3 8.5v6.2c0 1.2.6 2.2 1.6 2.9L8.4 20H11v-3.8c0-1-.5-1.9-1.3-2.4L6.6 12a1.1 1.1 0 0 0-1.4 1.6l1.6 1.9-.6.5-1.7-2V8.5a.75.75 0 0 0-1.5 0zM21 8.5v6.2c0 1.2-.6 2.2-1.6 2.9L15.6 20H13v-3.8c0-1 .5-1.9 1.3-2.4l3.1-1.8a1.1 1.1 0 0 1 1.4 1.6l-1.6 1.9.6.5 1.7-2V8.5a.75.75 0 0 1 1.5 0z"/>', True),
    'cap': ic('<path d="M12 4 1.5 9 12 14l8.5-4.1V15H22V9z"/><path d="M6 12.6v3.6c0 1.6 2.7 2.9 6 2.9s6-1.3 6-2.9v-3.6L12 15.5z"/>', True),
    'chat': ic('<path d="M10 3a7 7 0 0 0-6 10.6L3 17l3.6-1A7 7 0 1 0 10 3z"/><path d="M17.6 9.2a7 7 0 0 1-6.9 9.7 5.6 5.6 0 0 0 7.6 1.8L21 21.6l-.9-2.8a5.6 5.6 0 0 0-2.5-9.6z"/>', True),
    'cart': ic('<path d="M2 3.5h3l2.4 10.3a1.5 1.5 0 0 0 1.5 1.2h9.3a1.5 1.5 0 0 0 1.4-1.1L21.8 7H6.3"/><circle cx="9" cy="19" r="1.8"/><circle cx="18" cy="19" r="1.8"/><path d="M6.5 7h15.3l-2 7H8.2z"/>', True),
    'mega': ic('<path d="M3 9.5h4l7-4.5v14l-7-4.5H5.5L7 19H4.6l-1.5-4.5H3a1 1 0 0 1-1-1v-3a1 1 0 0 1 1-1z"/><path d="M17 9.5l3-1.5M17 14.5l3 1.5M17.5 12h3.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>', True),
    'rocket': ic('<path d="M21 3c-4.6 0-8.4 2.2-11 6.2L6.6 9.6 3 13.2l4 .6 3.2 3.2.6 4 3.6-3.6.4-3.4C18.8 11.4 21 7.6 21 3zm-5 6.5a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3z"/><path d="M6.4 15.2c-1.6.6-2.6 2.4-2.9 5.3 2.9-.3 4.7-1.3 5.3-2.9z"/>', True),
    'case': ic('<path d="M9 4.5h6A1.5 1.5 0 0 1 16.5 6v1.5H21a1 1 0 0 1 1 1V12a6 6 0 0 0-9.6 6.5H3a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1h4.5V6A1.5 1.5 0 0 1 9 4.5zm.5 1.8v1.2h5V6.3z"/><path d="M18 12.5a4.5 4.5 0 1 0 0 9 4.5 4.5 0 0 0 0-9zm-.7 1.8h1.3v2.6l1.9 1.1-.6 1.1-2.6-1.5z"/>', True),
}
LOGO = ('<svg class="logo-mk" viewBox="0 0 92 98" aria-hidden="true"><path fill="#FFFFFF" fill-rule="evenodd" d="M24 4C44-2 74 6 84 14c8 6 7 52 1 62-6 9-44 21-66 17C6 91 2 82 2 70 1 52 2 26 8 15c3-5 8-9 16-11zm8 20c16-3 32 2 40 8 5 4 4 32 0 38-5 6-29 12-40 10-6-1-8-5-8-12 0-12 0-30 3-38 1-3 3-5 5-6z"/></svg>')

# حرف M مفرّغ باهت: مضلّع واحد بحدّ متدرّج يتلاشى للأسفل
M_PTS = '0,300 0,0 83,0 158,145 233,0 316,0 316,300 261,300 261,53 158,252 55,53 55,300'


def mletter(cls, grad):
    return '<svg class="M %s" viewBox="0 0 228 230" aria-hidden="true"><polygon points="%s" fill="none" stroke="url(#%s)" stroke-width="3"/></svg>' % (cls, M_PTS, grad)


GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="mg1" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="215"><stop offset="0" stop-color="#5E4A0E"/><stop offset=".55" stop-color="#4A3A0A"/><stop offset="1" stop-color="#2A1F06" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="mg2" gradientUnits="userSpaceOnUse" x1="0" y1="95" x2="0" y2="235"><stop offset="0" stop-color="#DCD6CB"/><stop offset="1" stop-color="#F2ECE1" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E8B897"/><stop offset=".55" stop-color="#F0CDB4"/><stop offset="1" stop-color="#FDF3E6"/></linearGradient>'
               '</defs>')


def chrome(dark=False):
    # الشريط الجانبي: خط رأسي وخطان أفقيان وأيقونة
    return '<i class="side"></i><i class="hl hl1"></i><i class="hl hl2"></i><span class="mark">%s</span>' % I['helmet']


STYLE = """  .frame { color: var(--text); }
  .abs { position: absolute; margin: 0; }
  .side { position: absolute; top: 0; inset-inline-start: 61px; width: 1.4px; height: 720px; background: var(--ink); }
  .hl { position: absolute; inset-inline-start: 0; width: 62px; height: 1.4px; background: var(--ink); }
  .hl1 { top: 61px; } .hl2 { top: 655px; }
  .mark { position: absolute; top: 15px; inset-inline-start: 16px; width: 30px; height: 30px; color: var(--ink); }
  .mark svg { width: 100%; height: 100%; }
  html[dir="rtl"] .mark svg { transform: scaleX(-1); }
  .M { position: absolute; inset-inline-start: 1052px; width: 228px; height: 230px; overflow: visible; }
  html[dir="rtl"] .M, html[dir="rtl"] .full:not(.nf) { transform: scaleX(-1); }
  .M.top { top: -95px; }
  .full { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  /* العنوان: جزء غامق وجزء رفيع */
  .ttl { position: absolute; top: 94px; inset-inline-start: 110px; margin: 0; font-size: 52px; line-height: 70px; font-weight: 300; color: #000; letter-spacing: -0.6px; white-space: nowrap; }
  .ttl b { font-weight: 700; }
  html[lang="ar"] .ttl { font-size: 50px; letter-spacing: 0; top: 92px; }
  html[lang="ar"] .ttl b { font-weight: 800; }
  .lead { position: absolute; top: 185px; inset-inline-start: 110px; width: 1028px; margin: 0; font-size: 22px; line-height: 29.5px; color: #111; }
  html[lang="ar"] .lead { font-size: 21px; line-height: 31px; top: 184px; }
  .h3 { margin: 0; font-size: 25px; line-height: 32px; font-weight: 700; color: #000; }
  .p { margin: 0; font-size: 17.5px; line-height: 22.5px; color: #111; }
  html[lang="ar"] .p { font-size: 17px; line-height: 24px; }
  .ico { display: grid; place-items: center; border-radius: 50%; }
  .ico svg { width: 56%; height: 56%; }

  /* ===== 1) الغلاف الداكن ===== */
  .frame.s1 { background: var(--ink); color: #FFF; }
  .s1 .side, .s1 .hl { background: #C9A227; }
  .s1 .mark { color: var(--yellow); }
  .s1 .M { top: 507px; }
  .s1 .dash { fill: none; stroke: #C9A227; stroke-width: 1.4; stroke-dasharray: 6 5; }
  .s1 .photo { position: absolute; top: 61px; inset-inline-start: 130px; width: 294px; height: 426px; border-radius: 40px; object-fit: cover; }
  html[dir="rtl"] .flip { transform: scaleX(-1); }
  .s1 .dot { position: absolute; border-radius: 50%; background: var(--yellow); color: var(--ink); }
  .s1 .d1 { top: 247px; inset-inline-start: 490px; width: 57px; height: 57px; }
  .s1 .d2 { top: 522px; inset-inline-start: 176px; width: 57px; height: 57px; }
  .s1 .card { position: absolute; top: 377px; inset-inline-start: 315px; width: 251px; height: 280px; border-radius: 26px; background: var(--yellow); color: var(--ink); }
  .s1 .card .ico { position: absolute; top: 30px; inset-inline-start: 18px; width: 58px; height: 58px; }
  .s1 .card .ico svg { width: 100%; height: 100%; }
  .s1 .card p { position: absolute; top: 100px; inset-inline-start: 21px; width: 213px; margin: 0; font-size: 20px; line-height: 25.7px; color: #1A1206; }
  html[lang="ar"] .s1 .card p { font-size: 19px; line-height: 27px; top: 99px; }
  .s1 .t1 { top: 95px; inset-inline-start: 659px; font-size: 80px; line-height: 104px; font-weight: 700; color: var(--yellow); letter-spacing: -1px; white-space: nowrap; }
  .s1 .t2 { top: 178px; inset-inline-start: 661px; font-size: 62px; line-height: 84px; font-weight: 400; color: transparent; -webkit-text-stroke: 1.5px #FFFFFF; letter-spacing: -0.5px; white-space: nowrap; }
  html[lang="ar"] .s1 .t1 { font-size: 84px; font-weight: 800; top: 82px; line-height: 120px; letter-spacing: 0; }
  html[lang="ar"] .s1 .t2 { font-size: 64px; font-weight: 700; top: 186px; letter-spacing: 0; }
  .s1 .logo { position: absolute; top: 281px; inset-inline-start: 663px; display: flex; align-items: center; gap: 36px; }
  .s1 .logo-mk { width: 90px; height: 96px; flex: none; }
  .s1 .logo p { margin: 0; font-size: 20px; line-height: 25px; letter-spacing: 1.6px; color: #FFF; }
  html[lang="ar"] .s1 .logo p { letter-spacing: 0; font-size: 21px; line-height: 28px; }
  .s1 .kick { top: 537px; inset-inline-start: 664px; font-size: 19px; line-height: 26px; letter-spacing: 3.6px; color: #F7EBCB; }
  html[lang="ar"] .s1 .kick { letter-spacing: 0; font-size: 21px; }
  .s1 .sub { top: 579px; inset-inline-start: 664px; width: 530px; font-size: 19.5px; line-height: 25.7px; color: #FFF; }
  html[lang="ar"] .s1 .sub { font-size: 19px; line-height: 28px; }

  /* ===== 2) نظرة على العام ===== */
  .s2 .tline { position: absolute; top: 366.5px; inset-inline-start: 145px; width: 1043px; height: 1.4px; background: var(--ink); }
  .s2 .tend { position: absolute; top: 361px; inset-inline-start: 1182px; width: 12px; height: 12px; border-radius: 50%; background: var(--ink); }
  .s2 .col { position: absolute; top: 0; width: 250px; height: 720px; }
  .s2 .col .ico { position: absolute; top: 333px; inset-inline-start: 0; width: 69px; height: 69px; background: var(--ink); color: #FFF; }
  .s2 .col.on .ico { background: var(--yellow); color: var(--ink); }
  .s2 .yr { position: absolute; top: 309px; inset-inline-start: 83px; margin: 0; font-size: 35px; line-height: 48px; font-weight: 700; color: var(--gray); }
  .s2 .h3 { position: absolute; top: 427px; inset-inline-start: 0; white-space: nowrap; }
  .s2 .p { position: absolute; top: 480px; inset-inline-start: 0; width: 232px; }
  .s2 ul { position: absolute; top: 565px; inset-inline-start: 0; width: 232px; margin: 0; padding: 0; list-style: none; }
  .s2 li { display: flex; align-items: center; justify-content: space-between; height: 33px; font-size: 17.5px; color: #111; }
  .s2 li svg { width: 18px; height: 18px; color: #F2C200; flex: none; }
  html[dir="rtl"] .s2 li .hz { transform: scaleX(-1); }

  /* ===== 3) الأداء المالي ===== */
  .s3 .lead { width: 800px; }
  .s3 #c3 text { font-family: var(--font); font-size: 19px; fill: #222; }
  .s3 .big { top: 452px; inset-inline-end: 44px; font-size: 104px; line-height: 120px; font-weight: 300; color: #262626; letter-spacing: -2px; }
  .s3 .bh { top: 578px; inset-inline-end: 54px; font-size: 25px; line-height: 32px; font-weight: 700; color: #7A4300; }
  .s3 .bp { top: 618px; inset-inline-end: 54px; width: 625px; text-align: end; font-size: 17.5px; line-height: 23px; color: #111; }
  html[lang="ar"] .s3 .bp { font-size: 17px; line-height: 25px; top: 616px; }

  /* ===== 4) لوحة المؤشرات ===== */
  .s4 .lead { width: 560px; }
  .s4 .lc { position: absolute; top: 278px; inset-inline-start: 110px; width: 524px; height: 269px; border-radius: 14px; border: 2px solid transparent;
            background: linear-gradient(#FDF7EC, #FDF7EC) padding-box, linear-gradient(90deg, #160B05 0%, #3A2A08 45%, #E8B800 80%, #FFCB00 100%) border-box; box-shadow: 0 0 22px rgb(255 203 0 / .18); }
  html[dir="rtl"] .s4 .lc { background: linear-gradient(#FDF7EC, #FDF7EC) padding-box, linear-gradient(270deg, #160B05 0%, #3A2A08 45%, #E8B800 80%, #FFCB00 100%) border-box; }
  .s4 .lbar { position: absolute; top: 276px; inset-inline-start: 405px; width: 216px; height: 5px; border-radius: 3px; background: linear-gradient(90deg, rgb(22 11 5 / 0) 0%, #160B05 42%, #FFCB00 58%, rgb(255 203 0 / 0) 100%); }
  html[dir="rtl"] .s4 .lbar { transform: scaleX(-1); }
  .s4 .knob { position: absolute; top: 259px; inset-inline-start: 493px; width: 40px; height: 40px; background: linear-gradient(90deg, #2A1A04, #C99A00 70%, #E8B800); color: #FFF; }
  html[dir="rtl"] .s4 .knob { background: linear-gradient(270deg, #2A1A04, #C99A00 70%, #E8B800); }
  .s4 .knob svg { width: 60%; height: 60%; }
  .s4 #c4a { position: absolute; top: 278px; inset-inline-start: 110px; }
  .s4 #c4a text, .s4 #c4b text { font-family: var(--font); fill: #111; font-size: 15px; }
  .s4 #c4b text.cat { font-size: 18px; fill: #555; }
  .s4 #c4b text.ax { font-size: 17px; fill: #555; }
  .s4 .bc { position: absolute; top: 95px; inset-inline-start: 711px; width: 512px; height: 306px; border-radius: 18px; background: #FBF6EE; box-shadow: 0 2px 18px rgb(120 90 40 / .08); }
  .s4 #c4b { position: absolute; top: 95px; inset-inline-start: 711px; }
  .s4 .kp { position: absolute; top: 430px; width: 160px; }
  .s4 .kp b { display: block; font-size: 34px; line-height: 50px; font-weight: 400; color: #F2C200; }
  .s4 .kp span { display: block; font-size: 17.5px; line-height: 23px; color: #111; }
  .s4 .k1 { inset-inline-start: 724px; } .s4 .k2 { inset-inline-start: 893px; } .s4 .k3 { inset-inline-start: 1061px; }
  .s4 .rule { position: absolute; top: 540px; inset-inline-start: 724px; width: 482px; height: 1px; background: #BDB6AC; }
  .s4 .pill { position: absolute; top: 563px; inset-inline-start: 724px; width: 124px; height: 39px; border-radius: 20px; background: var(--ink); color: #FFF; display: grid; place-items: center; font-size: 17.5px; }
  .s4 .gp { top: 625px; inset-inline-start: 729px; width: 480px; font-size: 17.5px; line-height: 23px; color: #8D8780; }
  .s4 .kb { top: 592px; inset-inline-start: 110px; font-size: 56px; line-height: 80px; font-weight: 300; color: #F2C200; letter-spacing: -1px; }
  .s4 .kh { top: 603px; inset-inline-start: 285px; font-size: 21.5px; line-height: 30px; font-weight: 700; color: #000; }
  .s4 .kt { top: 638px; inset-inline-start: 285px; font-size: 17.5px; line-height: 24px; color: #111; }

  /* ===== 5) توقعات السوق ===== */
  .s5 .photo { position: absolute; top: 80px; inset-inline-start: 100px; width: 508px; height: 560px; border-radius: 32px; object-fit: cover; }
  .s5 .stat { position: absolute; width: 258px; height: 82px; border-radius: 18px; display: flex; align-items: center; gap: 0; }
  .s5 .stat b { width: 133px; padding-inline-start: 20px; font-size: 35px; font-weight: 700; flex: none; }
  .s5 .stat span { font-size: 17.5px; line-height: 23px; }
  .s5 .st1 { top: 177px; inset-inline-start: 130px; background: var(--yellow); color: var(--ink); }
  .s5 .st2 { top: 319px; inset-inline-start: 229px; background: var(--ink); color: #FFF; }
  .s5 .st3 { top: 461px; inset-inline-start: 328px; background: var(--ink); color: #FFF; }
  .s5 .ttl { inset-inline-start: 673px; }
  .s5 .lead { inset-inline-start: 673px; width: 535px; top: 182px; }
  .s5 .row { position: absolute; inset-inline-start: 673px; width: 508px; height: 77px; display: flex; align-items: center; font-size: 22.5px; color: #111; border-bottom: 1px solid #C9C2B8; }
  .s5 .row.last { border-bottom: 0; }
  .s5 .row .n { width: 73px; flex: none; }
  .s5 .row .tx { flex: 1; }
  .s5 .row svg { width: 27px; height: 27px; color: #F2C200; flex: none; margin-inline-end: 3px; }
  html[dir="rtl"] .s5 .row svg { transform: scaleX(-1); }
  .s5 .r1 { top: 351px; } .s5 .r2 { top: 428px; } .s5 .r3 { top: 505px; } .s5 .r4 { top: 581px; }

  /* ===== 6) الفريق والقيادة ===== */
  .s6 .ring { position: absolute; border-radius: 50%; background: radial-gradient(circle, #FCEAAE 62%, #FEDF78 100%); display: grid; place-items: center; }
  .s6 .ring img { border-radius: 50%; object-fit: cover; display: block; }
  .s6 .rb { top: 389px; inset-inline-start: 109px; width: 174px; height: 174px; } .s6 .rb img { width: 124px; height: 124px; }
  .s6 .rs { width: 108px; height: 108px; } .s6 .rs img { width: 76px; height: 76px; }
  .s6 .ln { fill: none; stroke: #111; stroke-width: 1.3; }
  .s6 .nm { position: absolute; margin: 0; text-align: center; }
  .s6 .nm b { display: block; font-size: 22.5px; line-height: 26px; font-weight: 700; color: #000; }
  .s6 .nm i { display: block; font-size: 17.5px; line-height: 25px; }
  .s6 .nm span { display: block; font-size: 17px; line-height: 30px; margin-top: 2px; }
  .s6 .nl { text-align: start; }

  /* ===== 7) المشاريع الكبرى ===== */
  .s7 .wk { position: absolute; top: 207px; margin: 0; font-size: 21.5px; line-height: 32px; font-weight: 700; color: #000; }
  .s7 .vl { position: absolute; top: 267px; width: 1.3px; height: 403px; background: #3A3028; }
  .s7 .dy { position: absolute; top: 276px; margin: 0; font-size: 18px; line-height: 26px; font-weight: 700; color: #111; }
  .s7 .bar { position: absolute; width: 340px; height: 64px; border-radius: 32px; background: var(--ink); color: #FFF; display: flex; align-items: center; font-size: 18px; }
  .s7 .bar .ico { width: 38px; height: 38px; margin-inline-start: 10px; margin-inline-end: 24px; background: var(--yellow); color: #FFF; flex: none; }
  .s7 .bar.y { background: var(--yellow); color: #111; } .s7 .bar.y .ico { background: var(--ink); color: #FFF; }
  html[dir="rtl"] .s7 .bar .ico svg { transform: scaleX(-1); }

  /* ===== 8) أبرز العمليات ===== */
  .s8 .cd { position: absolute; top: 300px; width: 270px; height: 365px; border-radius: 24px; background: var(--ink); color: #FFF; }
  .s8 .cd.y { background: var(--yellow); color: #111; }
  .s8 .cd .num { position: absolute; top: 13px; inset-inline-end: 14px; width: 42px; height: 42px; border-radius: 50%; background: var(--yellow); color: #111; display: grid; place-items: center; font-size: 17px; font-weight: 700; }
  .s8 .cd.y .num { background: var(--ink); color: #FFF; }
  .s8 .cd .ad { position: absolute; top: 47px; inset-inline-start: 18px; margin: 0; font-size: 17px; line-height: 26px; color: #7C7068; }
  .s8 .cd.y .ad { color: #9C7B00; }
  .s8 .cd .h3 { position: absolute; top: 82px; inset-inline-start: 18px; color: inherit; font-size: 25px; }
  .s8 .cd .bd { position: absolute; top: 135px; inset-inline-start: 18px; width: 232px; margin: 0; font-size: 19.5px; line-height: 25.6px; }
  html[lang="ar"] .s8 .cd .bd { font-size: 19px; line-height: 28px; }

  /* ===== 9) الاستراتيجية المستقبلية ===== */
  .s9 .ttl { top: 100px; inset-inline-start: 114px; }
  .s9 .rk { position: absolute; top: 368px; inset-inline-start: 574px; width: 132px; height: 132px; border-radius: 50%; background: var(--yellow); color: var(--ink); display: grid; place-items: center; }
  .s9 .rk svg { width: 52px; height: 52px; }
  html[dir="rtl"] .s9 .rk svg { transform: scaleX(-1); }
  .s9 .pc { position: absolute; margin: 0; font-size: 52px; line-height: 64px; font-weight: 700; color: #000; letter-spacing: -1px; }
  .s9 .pc small { font-size: 24px; font-weight: 700; letter-spacing: 0; }
  .s9 .pt { position: absolute; margin: 0; width: 330px; font-size: 19.5px; line-height: 25px; color: #111; }
  .s9 .e { text-align: end; }
  .s9 .lnk { stroke: #111; stroke-width: 1.3; } .s9 .lnd { fill: #111; }

  /* ===== 10) الختام ===== */
  .s10 .rail { position: absolute; top: 489px; inset-inline-start: 110px; width: 1081px; height: 17px; border-radius: 9px; background: var(--ink); }
  .s10 .endc { position: absolute; top: 469px; inset-inline-start: 1163px; width: 56px; height: 56px; background: var(--yellow); color: var(--ink); }
  .s10 .endc svg { width: 30px; height: 30px; }
  .s10 .dsh { stroke: #111; stroke-width: 1.6; stroke-dasharray: 5 4; }
  .s10 .tk { position: absolute; width: 291px; height: 88px; border: 2px solid #9C9C9C; border-radius: 7px; background: #FFF; box-shadow: 0 8px 18px rgb(80 60 30 / .10); display: flex; align-items: center; }
  .s10 .tk::before { content: ""; position: absolute; top: 25px; inset-inline-start: -17px; width: 34px; height: 34px; border-radius: 50%; background: var(--bg); border: 2px solid #9C9C9C; clip-path: inset(0 0 0 50%); }
  html[dir="rtl"] .s10 .tk::before { clip-path: inset(0 50% 0 0); }
  .s10 .tk::after { content: ""; position: absolute; top: 29px; inset-inline-start: -14px; width: 26px; height: 26px; border-radius: 50%; background: var(--ink); }
  .s10 .tk b { width: 92px; flex: none; padding-inline-start: 36px; font-size: 34px; font-weight: 400; color: #111; }
  .s10 .tk span { font-size: 17.5px; line-height: 23px; color: #111; }
  html[lang="ar"] .s10 .tk span { font-size: 17px; line-height: 24px; }"""


def ttl(t):
    return '<h1 class="ttl">§%s§</h1>' % t


def lead(t, cls=''):
    return '<p class="lead%s">§%s§</p>' % (cls, t)


# ---------- 1) الغلاف ----------
S1 = ('\n    ' + chrome() + mletter('', 'mg1') +
      '\n    <svg class="full" viewBox="0 0 1280 720" aria-hidden="true"><circle class="dash" cx="447" cy="222" r="90"/><circle class="dash" cx="290" cy="505" r="95"/></svg>'
      '\n    <img class="photo flip" src="' + A + 'meeting.jpg" alt="§ALT1§">'
      '\n    <span class="dot d1 ico">' + I['flower'] + '</span><span class="dot d2"></span>'
      '\n    <div class="card"><span class="ico">' + I['ufo'] + '</span><p>§C_CARD§</p></div>'
      '\n    <h1 class="abs t1">§C1§</h1><p class="abs t2">§C2§</p>'
      '\n    <div class="logo">' + LOGO + '<p>§LOGO1§<br>§LOGO2§</p></div>'
      '\n    <p class="abs kick">§KICK§</p><p class="abs sub">§C_SUB§</p>\n  ')

# ---------- 2) نظرة على العام ----------
def col2(i, x, icon, on):
    rows = ''.join('<li><span>§L%d§</span>%s</li>' % (k + 1, I[a] if a == 'up' else I[a].replace('<svg ', '<svg class="hz" ', 1))
                   for k, a in enumerate(['up', 'left', 'right']))
    return ('\n    <div class="col%s" style="inset-inline-start:%dpx"><span class="ico">%s</span><p class="yr">§Y%d§</p>'
            '<h2 class="h3">§EDIT§</h2><p class="p">§P3L§</p><ul>%s</ul></div>' % (' on' if on else '', x, I[icon], i, rows))


S2 = ('\n    ' + chrome() + mletter('top', 'mg2') + '\n    ' + ttl('T2') + '\n    ' + lead('LEAD2') +
      '\n    <i class="tline"></i><i class="tend"></i>' +
      col2(1, 110, 'ufo', True) + col2(2, 383, 'flower', False) + col2(3, 656, 'folder', False) + col2(4, 930, 'squares', False) + '\n  ')

# ---------- 3) الأداء المالي ----------
S3 = ('\n    ' + chrome() + mletter('top', 'mg2') + '\n    ' + ttl('T3') + '\n    ' + lead('LEAD3') +
      '\n    <svg class="full nf" id="c3" viewBox="0 0 1280 720" aria-hidden="true"></svg>'
      '\n    <p class="abs big"><bdi dir="ltr">§BIG3§</bdi></p><h2 class="abs bh">§EDIT§</h2><p class="abs bp">§BP3§</p>\n  ')

# ---------- 4) لوحة المؤشرات ----------
S4 = ('\n    ' + chrome() + '\n    ' + ttl('T4') + '\n    ' + lead('LEAD4') +
      '\n    <div class="lc"></div><svg id="c4a" width="524" height="269" viewBox="0 0 524 269" aria-hidden="true"></svg>'
      '<i class="lbar"></i><span class="knob ico">' + I['hands'] + '</span>'
      '\n    <div class="bc"></div><svg id="c4b" width="512" height="306" viewBox="0 0 512 306" aria-hidden="true"></svg>'
      '\n    <div class="kp k1"><b><bdi dir="ltr">§K1§</bdi></b><span>§KPT§</span></div>'
      '<div class="kp k2"><b><bdi dir="ltr">§K2§</bdi></b><span>§KPT§</span></div>'
      '<div class="kp k3"><b><bdi dir="ltr">§K3§</bdi></b><span>§KPT§</span></div><i class="rule"></i>'
      '\n    <span class="pill">§ADD§</span><p class="abs gp">§GP4§</p>'
      '\n    <p class="abs kb"><bdi dir="ltr">§KB§</bdi></p><h2 class="abs kh">§EDIT§</h2><p class="abs kt">§KT4§</p>\n  ')

# ---------- 5) توقعات السوق ----------
S5 = ('\n    ' + chrome() +
      '\n    <img class="photo flip" src="' + A + 'outlook.jpg" alt="§ALT5§">'
      '\n    <div class="stat st1"><b><bdi dir="ltr">§S1§</bdi></b><span>§EYT§</span></div>'
      '<div class="stat st2"><b><bdi dir="ltr">§S2§</bdi></b><span>§EYT§</span></div>'
      '<div class="stat st3"><b><bdi dir="ltr">§S3§</bdi></b><span>§EYT§</span></div>'
      '\n    ' + ttl('T5') + '\n    ' + lead('LEAD5') +
      ''.join('\n    <div class="row r%d%s"><span class="n">§N%d§</span><span class="tx">§R%d§</span>%s</div>' % (k, ' last' if k == 4 else '', k, k, I['ne']) for k in range(1, 5)) + '\n  ')

# ---------- 6) الفريق والقيادة ----------
SMALL = [(567, 335), (872, 335), (872, 475), (567, 562), (872, 615)]
S6 = ('\n    ' + chrome() + '\n    ' + ttl('T6') + '\n    ' + lead('LEAD6') +
      '\n    <svg class="full" viewBox="0 0 1280 720" aria-hidden="true"><path class="ln" d="M282 475H398M398 335V562M398 335H514M398 562H514M621 335H819M873 389V421M621 562H720V615H819"/></svg>'
      '\n    <div class="ring rb"><img src="' + A + 'lead.jpg" alt="§ALT6§"></div>' +
      ''.join('<div class="ring rs" style="top:%dpx; inset-inline-start:%dpx"><img src="%steam%d.jpg" alt="§ALT6§"></div>' % (y - 54, x - 54, A, k + 1) for k, (x, y) in enumerate(SMALL)) +
      '\n    <p class="nm" style="top:587px; inset-inline-start:76px; width:240px"><b>§EDIT§</b><i>§ADD§</i><span>§SAMPLE§</span></p>'
      '\n    <p class="nm" style="top:405px; inset-inline-start:447px; width:240px"><b>§EDIT§</b><i>§ADD§</i></p>'
      '<p class="nm" style="top:633px; inset-inline-start:447px; width:240px"><b>§EDIT§</b><i>§ADD§</i></p>' +
      ''.join('<p class="nm nl" style="top:%dpx; inset-inline-start:962px; width:240px"><b>§EDIT§</b><i>§ADD§</i></p>' % t for t in (310, 450, 591)) + '\n  ')

# ---------- 7) المشاريع الكبرى ----------
VX = [110, 266, 422, 578, 734, 890, 1046]
BARS = [(110, 345, 'cap', ''), (370, 419, 'chat', ''), (624, 494, 'cart', ' y'), (878, 568, 'mega', '')]
S7 = ('\n    ' + chrome() + mletter('top', 'mg2') + '\n    ' + ttl('T7') +
      ''.join('\n    <p class="wk" style="inset-inline-start:%dpx%s">§W%d§</p>' % (x, '; top:204px' if k == 0 else '', k + 1) for k, x in enumerate([110, 428, 746, 1064])) +
      ''.join('\n    <i class="vl" style="inset-inline-start:%dpx"></i><p class="dy" style="inset-inline-start:%dpx">§D%d§</p>' % (x, x + 13, k + 1) for k, x in enumerate(VX)) +
      ''.join('\n    <div class="bar%s" style="top:%dpx; inset-inline-start:%dpx"><span class="ico">%s</span><span>§B%d§</span></div>' % (c, y, x, I[ic_], k + 1) for k, (x, y, ic_, c) in enumerate(BARS)) + '\n  ')

# ---------- 8) أبرز العمليات ----------
S8 = ('\n    ' + chrome() + '\n    ' + ttl('T8') + '\n    ' + lead('LEAD8') +
      ''.join('\n    <div class="cd%s" style="inset-inline-start:%dpx"><span class="num">0%d</span><p class="ad">§ADD§</p><h2 class="h3">§EDIT§</h2><p class="bd">§CD8§</p></div>'
              % (' y' if k % 2 else '', x, k + 1) for k, x in enumerate([110, 388, 665, 943])) + '\n  ')

# ---------- 9) الاستراتيجية المستقبلية ----------
S9 = ('\n    ' + chrome() + '\n    ' + ttl('T9') +
      '\n    <svg class="full nf" id="c9" viewBox="0 0 1280 720" aria-hidden="true"></svg><span class="rk">' + I['rocket'] + '</span>'
      '\n    <svg class="full" viewBox="0 0 1280 720" aria-hidden="true"><path class="lnk" d="M113 290H540M113 527H484M797 371H1208M749 578H1208"/>'
      '<circle class="lnd" cx="540" cy="290" r="4"/><circle class="lnd" cx="484" cy="527" r="4"/><circle class="lnd" cx="797" cy="371" r="4"/><circle class="lnd" cx="749" cy="578" r="4"/></svg>'
      '\n    <p class="pc" style="top:212px; inset-inline-start:113px"><bdi dir="ltr">§P1§<small>%</small></bdi></p><p class="pt" style="top:300px; inset-inline-start:113px">§PT9§</p>'
      '\n    <p class="pc" style="top:449px; inset-inline-start:113px"><bdi dir="ltr">§P3§<small>%</small></bdi></p><p class="pt" style="top:537px; inset-inline-start:113px">§PT9§</p>'
      '\n    <p class="pc e" style="top:294px; inset-inline-end:71px"><bdi dir="ltr">§P2§<small>%</small></bdi></p><p class="pt e" style="top:382px; inset-inline-end:72px">§PT9§</p>'
      '\n    <p class="pc e" style="top:501px; inset-inline-end:71px"><bdi dir="ltr">§P4§<small>%</small></bdi></p><p class="pt e" style="top:589px; inset-inline-end:72px">§PT9§</p>\n  ')

# ---------- 10) الختام ----------
TK = [(119, 353, 1), (312, 565, 2), (496, 353, 3), (690, 565, 4), (874, 353, 5)]
S10 = ('\n    ' + chrome() + mletter('top', 'mg2') + '\n    ' + ttl('T10') + '\n    ' + lead('LEAD10') +
       '\n    <svg class="full" viewBox="0 0 1280 720" aria-hidden="true"><path class="dsh" d="M247 441V489M624 441V489M1002 441V489M440 506V565M818 506V565"/></svg>'
       '\n    <i class="rail"></i><span class="endc ico">' + I['case'] + '</span>' +
       ''.join('\n    <div class="tk" style="top:%dpx; inset-inline-start:%dpx"><b>0%d</b><span>§TK§</span></div>' % (y, x, n) for x, y, n in TK) + '\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10]

# ---------- النصوص ----------
EN = {
    'ALT1': 'Colleagues reviewing documents in a meeting room', 'ALT5': 'Executives in a boardroom meeting', 'ALT6': 'Team member portrait',
    'C_CARD': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here.',
    'C1': 'CORPORATE', 'C2': 'ANNUAL MEETING', 'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE', 'KICK': 'PRESENTATION TEMPLATE',
    'C_SUB': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here.',
    'LEADL': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text. Insert your desired text here. You can add text.',
    'T2': '<b>Year Overview</b> Slide', 'Y1': '2025', 'Y2': '2026', 'Y3': '2027', 'Y4': '2028', 'EDIT': 'Edit Text Here',
    'P3L': 'This is a sample text. Insert your desired text here. You can add sample text.',
    'L1': 'This is a sample text', 'L2': 'Insert your text here', 'L3': 'You can add sample text',
    'T3': '<b>Financial Performance</b>',
    'LEAD3': 'This is a sample text. Insert your desired text here. You can add sample text. You can add sample text. Insert your sample text here. This is a sample text.',
    'BIG3': '87.6%', 'BP3': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text.',
    'T4': '<b>KPIs Dashboard</b>', 'LEAD4': 'This is a sample text. Insert your desired text here.',
    'K1': '26%', 'K2': '53%', 'K3': '48%', 'KPT': 'This is a<br>sample text.', 'ADD': 'Add Text',
    'GP4': 'This is a sample text. Insert your text here. You can add sample text. This is a sample text. Insert your text here.',
    'KB': '56.1K', 'KT4': 'This is a sample text. Insert your text here.',
    'S1': '340+', 'S2': '59%', 'S3': '20M', 'EYT': 'Edit Your<br>Text Here',
    'T5': '<b>Market Outlook</b> Slide', 'LEAD5': 'This is a sample text. Insert your desired text here. You can add sample text. You can add sample text.',
    'N1': '01.', 'N2': '02.', 'N3': '03.', 'N4': '04.',
    'R1': 'This is a sample text', 'R2': 'Insert your desired text here', 'R3': 'You can add sample text', 'R4': 'You can add your desired text here',
    'T6': '<b>Team &amp; Leadership</b> Slide', 'SAMPLE': 'This is a sample text.',
    'T7': '<b>Major Projects</b> Slide', 'W1': 'Week-1', 'W2': 'Week-2', 'W3': 'Week-3', 'W4': 'Week-4',
    'D1': 'Sunday', 'D2': 'Monday', 'D3': 'Tuesday', 'D4': 'Wednesday', 'D5': 'Thursday', 'D6': 'Friday', 'D7': 'Saturday',
    'B1': 'Insert your desired text here.', 'B2': 'You can add sample text.', 'B3': 'This is a sample text.', 'B4': 'Insert your desired text here.',
    'T8': '<b>Operational Highlights</b> Slide',
    'CD8': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here.',
    'T9': '<b>Future Strategy</b> Slide', 'P1': '19', 'P2': '38', 'P3': '24', 'P4': '19',
    'PT9': 'This is a sample text. Insert your desired text here. You can add text.',
    'T10': '<b>Closing</b> Slide', 'TK': 'This is a sample text.<br>Insert your text here',
}
for k in ('LEAD2', 'LEAD6', 'LEAD8', 'LEAD10'):
    EN[k] = EN['LEADL']

AR = {
    'ALT1': 'زملاء يراجعون مستندات في قاعة اجتماعات', 'ALT5': 'مديرون تنفيذيون في اجتماع مجلس الإدارة', 'ALT6': 'صورة أحد أعضاء الفريق',
    'C_CARD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا.',
    'C1': 'الاجتماع السنوي', 'C2': 'للشركة', 'LOGO1': 'شعار شركتك', 'LOGO2': 'هنا', 'KICK': 'نموذج عرض تقديمي',
    'C_SUB': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا.',
    'LEADL': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص.',
    'T2': 'شريحة <b>نظرة عامة على العام</b>', 'Y1': '<bdi dir="ltr">2025</bdi>', 'Y2': '<bdi dir="ltr">2026</bdi>', 'Y3': '<bdi dir="ltr">2027</bdi>', 'Y4': '<bdi dir="ltr">2028</bdi>', 'EDIT': 'عدّل النص هنا',
    'P3L': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
    'L1': 'هذا نص توضيحي', 'L2': 'أدرج نصك هنا', 'L3': 'يمكنك إضافة نص توضيحي',
    'T3': '<b>الأداء المالي</b>',
    'LEAD3': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. يمكنك إضافة نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي.',
    'BIG3': '87.6%', 'BP3': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي.',
    'T4': '<b>لوحة مؤشرات الأداء</b>', 'LEAD4': 'هذا نص توضيحي. أدرج النص المطلوب هنا.',
    'K1': '26%', 'K2': '53%', 'K3': '48%', 'KPT': 'هذا نص<br>توضيحي.', 'ADD': 'أضف نصًا',
    'GP4': 'هذا نص توضيحي. أدرج نصك هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك هنا.',
    'KB': '56.1K', 'KT4': 'هذا نص توضيحي. أدرج نصك هنا.',
    'S1': '340+', 'S2': '59%', 'S3': '20M', 'EYT': 'عدّل نصك<br>هنا',
    'T5': 'شريحة <b>توقعات السوق</b>', 'LEAD5': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. يمكنك إضافة نص توضيحي.',
    'N1': '01.', 'N2': '02.', 'N3': '03.', 'N4': '04.',
    'R1': 'هذا نص توضيحي', 'R2': 'أدرج النص المطلوب هنا', 'R3': 'يمكنك إضافة نص توضيحي', 'R4': 'يمكنك إضافة النص المطلوب هنا',
    'T6': 'شريحة <b>الفريق والقيادة</b>', 'SAMPLE': 'هذا نص توضيحي.',
    'T7': 'شريحة <b>المشاريع الكبرى</b>', 'W1': 'الأسبوع 1', 'W2': 'الأسبوع 2', 'W3': 'الأسبوع 3', 'W4': 'الأسبوع 4',
    'D1': 'الأحد', 'D2': 'الاثنين', 'D3': 'الثلاثاء', 'D4': 'الأربعاء', 'D5': 'الخميس', 'D6': 'الجمعة', 'D7': 'السبت',
    'B1': 'أدرج النص المطلوب هنا.', 'B2': 'يمكنك إضافة نص توضيحي.', 'B3': 'هذا نص توضيحي.', 'B4': 'أدرج النص المطلوب هنا.',
    'T8': 'شريحة <b>أبرز العمليات</b>',
    'CD8': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك التوضيحي هنا.',
    'T9': 'شريحة <b>الاستراتيجية المستقبلية</b>', 'P1': '19', 'P2': '38', 'P3': '24', 'P4': '19',
    'PT9': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص.',
    'T10': 'شريحة <b>الختام</b>', 'TK': 'هذا نص توضيحي.<br>أدرج نصك هنا',
}
for k in ('LEAD2', 'LEAD6', 'LEAD8', 'LEAD10'):
    AR[k] = AR['LEADL']

STR = {'ar': AR, 'en': EN}

JSON_BLOCKS = {
    # الأداء المالي: منحنى مساحي بقيم النقاط (من اليسار في الإنجليزية ومن اليمين في العربية)
    'chart-data': {'values': [65, 50, 30, 50, 32, 60, 70, 100], 'min': 30, 'max': 100},
    # لوحة المؤشرات: خط سنوي (0–100)
    'chart-data-2': {'labels': ['2020', '2021', '2022', '2023', '2024'], 'values': [30, 50, 60, 80, 40], 'max': 100},
    # لوحة المؤشرات: أشرطة أفقية مجمّعة بثلاث سلاسل لكل فئة (0–5)
    'chart-data-3': {'labels': ['V1', 'V2', 'V3', 'V4'], 'max': 5,
                     'series': [{'color': '#FFCB00', 'values': [4, 2, 4, 3.8]}, {'color': '#160B05', 'values': [3.4, 4.4, 4.6, 2.8]}, {'color': '#160B05', 'values': [4.5, 2.5, 5, 3.5]}]},
    # الاستراتيجية المستقبلية: حلقة بأربع حصص بدءًا من الأعلى (نفسها في البطاقات الأربع)
    'chart-data-4': {'values': [38, 19, 24, 19], 'colors': ['#D2783A', '#B3B3B3', '#C4C4C4', '#D9D9D9']},
}

EXTRA_SCRIPT = r"""  function J(id) { return JSON.parse(document.getElementById(id).textContent); }
  // 3) منحنى مساحي ناعم (Catmull-Rom) على عرض الإطار؛ fx يعكس للعربية
  (function () {
    var d = J('chart-data'), svg = document.getElementById('c3'), W = 1280;
    var fx = function (x) { return RTL ? W - x : x; };
    var y = function (v) { return 491 - (v - d.min) * (263 / (d.max - d.min)); };
    var n = d.values.length, step = (1148 - 210) / (n - 1), pts = [[64, 455]], i;
    for (i = 0; i < n; i++) pts.push([210 + step * i, y(d.values[i])]);
    pts.push([1280, 322]);
    var path = 'M' + fx(pts[0][0]) + ',' + pts[0][1];
    for (i = 0; i < pts.length - 1; i++) {
      var p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
      var c1x = p1[0] + (p2[0] - p0[0]) / 6, c1y = p1[1] + (p2[1] - p0[1]) / 6, c2x = p2[0] - (p3[0] - p1[0]) / 6, c2y = p2[1] - (p3[1] - p1[1]) / 6;
      path += ' C' + fx(c1x) + ',' + c1y + ' ' + fx(c2x) + ',' + c2y + ' ' + fx(p2[0]) + ',' + p2[1];
    }
    var s = '<path d="' + path + ' L' + fx(1280) + ',720 L' + fx(64) + ',720 Z" fill="url(#area)"/>';
    s += '<path d="' + path + '" fill="none" stroke="#111" stroke-width="1.6"/>';
    for (i = 0; i < n; i++) s += '<text x="' + fx(210 + step * i) + '" y="' + (y(d.values[i]) - 27) + '" text-anchor="middle">' + d.values[i] + '</text>';
    svg.innerHTML = s;
  })();
  // 4) خط سنوي داخل البطاقة
  (function () {
    var d = J('chart-data-2'), svg = document.getElementById('c4a'), W = 524, s = '', i;
    var fx = function (x) { return RTL ? W - x : x; };
    var x0 = 80, x1 = 442, yb = 203, yt = 37, n = d.values.length;
    [0, 0.5, 1].forEach(function (t) { var yy = yb - (yb - yt) * t; s += '<line x1="' + fx(35) + '" x2="' + fx(487) + '" y1="' + yy + '" y2="' + yy + '" stroke="#E6D6CB" stroke-width="1"/>'; });
    var pts = d.values.map(function (v, k) { return [fx(x0 + (x1 - x0) * k / (n - 1)), yb - (yb - yt) * v / d.max]; });
    s += '<polyline points="' + pts.map(function (p) { return p.join(','); }).join(' ') + '" fill="none" stroke="#111" stroke-width="1.6"/>';
    pts.forEach(function (p, k) { s += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="5" fill="#111"/><text x="' + p[0] + '" y="232" text-anchor="middle">' + d.labels[k] + '</text>'; });
    svg.innerHTML = s;
  })();
  // 4) أشرطة أفقية مجمّعة: الفئة الأولى في الأسفل، والصفر في جهة البداية
  (function () {
    var d = J('chart-data-3'), svg = document.getElementById('c4b'), W = 512, s = '', i, k;
    var fx = function (x) { return RTL ? W - x : x; };
    var x0 = 61, x1 = 468, unit = (x1 - x0) / d.max;
    for (i = 0; i <= d.max; i++) {
      var gx = fx(x0 + unit * i);
      s += '<line x1="' + gx + '" x2="' + gx + '" y1="25" y2="250" stroke="#E8DFD3" stroke-width="1"/>';
      s += '<text class="ax" x="' + gx + '" y="273" text-anchor="middle">' + i + '</text>';
    }
    var n = d.labels.length;
    for (i = 0; i < n; i++) {
      var gy = 217 - i * 55;
      for (k = 0; k < d.series.length; k++) {
        var v = d.series[k].values[i], w = v * unit, by = gy - 15 + k * 11.3;
        s += '<rect x="' + (RTL ? W - x0 - w : x0) + '" y="' + by + '" width="' + w + '" height="5.6" fill="' + d.series[k].color + '"/>';
      }
      s += '<text class="cat" x="' + fx(33) + '" y="' + (gy + 7) + '" text-anchor="middle">' + d.labels[i] + '</text>';
    }
    svg.innerHTML = s;
  })();
  // 9) حلقة الحصص: تبدأ من الأعلى باتجاه القراءة
  (function () {
    var d = J('chart-data-4'), svg = document.getElementById('c9'), cx = 640, cy = 434, R = 202, r = 148, s = '', a = 0;
    var tot = d.values.reduce(function (x, y) { return x + y; }, 0);
    function pt(ang, rad) { var t = (ang - 90) * Math.PI / 180, sx = RTL ? -1 : 1; return [cx + sx * rad * Math.cos(t), cy + rad * Math.sin(t)]; }
    d.values.forEach(function (v, i) {
      var b = a + v / tot * 360, big = b - a > 180 ? 1 : 0, sw = RTL ? 0 : 1, sw2 = RTL ? 1 : 0;
      var p1 = pt(a, R), p2 = pt(b, R), p3 = pt(b, r), p4 = pt(a, r);
      s += '<path d="M' + p1 + ' A' + R + ',' + R + ' 0 ' + big + ' ' + sw + ' ' + p2 + ' L' + p3 + ' A' + r + ',' + r + ' 0 ' + big + ' ' + sw2 + ' ' + p4 + 'Z" fill="' + d.colors[i % d.colors.length] + '"/>';
      a = b;
    });
    s += '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="#FFFFFF"/>';
    svg.innerHTML = s;
  })();"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🏢',
    'name': 'الاجتماع السنوي للشركة', 'nameEn': 'Corporate Annual Meeting',
    'description': 'عشر شرائح للاجتماع السنوي: نظرة على العام، الأداء المالي، المؤشرات، السوق، الفريق، المشاريع والاستراتيجية',
    'descriptionEn': '10 slides for an annual meeting: year overview, financials, KPIs, market, team, projects and strategy',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'نظرة عامة على العام', 'titleEn': 'Year Overview'},
        {'title': 'الأداء المالي (رسم)', 'titleEn': 'Financial Performance (chart)', 'needsData': True},
        {'title': 'لوحة مؤشرات الأداء', 'titleEn': 'KPIs Dashboard', 'needsData': True},
        {'title': 'توقعات السوق', 'titleEn': 'Market Outlook', 'needsData': True},
        {'title': 'الفريق والقيادة', 'titleEn': 'Team & Leadership'},
        {'title': 'المشاريع الكبرى', 'titleEn': 'Major Projects'},
        {'title': 'أبرز العمليات', 'titleEn': 'Operational Highlights'},
        {'title': 'الاستراتيجية المستقبلية (حصص)', 'titleEn': 'Future Strategy (shares)', 'needsData': True},
        {'title': 'الختام', 'titleEn': 'Closing'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ أرقام الرسوم في كتل JSON بالمعرّفات chart-data (المنحنى المالي) وchart-data-2 (الخط السنوي) وchart-data-3 (الأشرطة) وchart-data-4 (الحلقة).',
}
