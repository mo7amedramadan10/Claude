# -*- coding: utf-8 -*-
# نموذج «عرض التفاوض»: غلاف وخاتمة داكنان برسم توضيحي لفريق عمل، وثلاث عشرة شريحة بيضاء بخلفية متعرجة باهتة وهوية برتقالية.
import math

KEY = 'sl-negotiation'
TITLE = {'ar': 'عرض التفاوض', 'en': 'Negotiation Presentation Template'}
COMMENT = 'نموذج «عرض التفاوض»: خمس عشرة شريحة — غلاف داكن، جدول أعمال، مقدمة، أهداف بأرقام، أنواع، مراحل دائرية، استراتيجيات متدرجة، أساليب التحضير، مهارات التواصل، ما يجب وما لا يجب، دراسة حالة، تحديات، أدوات بنصف دائرة، خلاصة، وشكر بمعلومات التواصل.'
VARS = '--ink: #0A0A0A; --ink-2: #1C1C1C; --accent: #D9640D; --o1: #D9640D; --o2: #F08A38; --o3: #F5AB72; --dark: #0D0F1B; --bg: #FFFFFF;'

IMG = '/templates/freeform/' + KEY + '/assets/'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

# ---------- الأيقونات ----------
def gear_path(cx, cy, ro, ri, teeth, hole):
    """مسار ترس بأسنان مستطيلة تقريبية حول (cx, cy) وثقب دائري في وسطه."""
    pts = []
    n = teeth * 4
    for k in range(n):
        a = 2 * math.pi * k / n - math.pi / 2
        r = ro if (k % 4) in (0, 1) else ri
        a += (math.pi / n) * (0.35 if (k % 4) in (1, 3) else -0.35)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d = 'M' + ' L'.join('%.2f %.2f' % p for p in pts) + ' Z'
    d += ' M%.2f %.2f a%.2f %.2f 0 1 0 %.2f 0 a%.2f %.2f 0 1 0 %.2f 0 Z' % (cx - hole, cy, hole, hole, 2 * hole, hole, hole, -2 * hole)
    return d


def star_path(cx, cy, ro, ri, pts_n, hole):
    """نجمة بأطراف مدببة (شكل شمس) مع ثقب دائري."""
    pts = []
    for k in range(pts_n * 2):
        a = math.pi * k / pts_n - math.pi / 2
        r = ro if k % 2 == 0 else ri
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d = 'M' + ' L'.join('%.2f %.2f' % p for p in pts) + ' Z'
    d += ' M%.2f %.2f a%.2f %.2f 0 1 0 %.2f 0 a%.2f %.2f 0 1 0 %.2f 0 Z' % (cx - hole, cy, hole, hole, 2 * hole, hole, hole, -2 * hole)
    return d


SV = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
SVS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
ICON = {
    'play': SV + '<path d="M9 6.8l8.2 5.2L9 17.2z"/></svg>',
    'people': SV + '<circle cx="12" cy="7.6" r="3.4"/><circle cx="4.9" cy="9" r="2.5"/><circle cx="19.1" cy="9" r="2.5"/>'
              '<path d="M5.8 19.6c0-3.6 2.8-6.3 6.2-6.3s6.2 2.7 6.2 6.3c0 .8-.6 1.4-1.4 1.4H7.2c-.8 0-1.4-.6-1.4-1.4z"/>'
              '<path d="M4.3 17.9H1.6c-.6 0-1-.5-1-1 0-2.5 1.8-4.4 4.2-4.4.8 0 1.5.2 2.1.6-1.5 1.2-2.5 2.9-2.6 4.8z"/>'
              '<path d="M19.7 17.9h2.7c.6 0 1-.5 1-1 0-2.5-1.8-4.4-4.2-4.4-.8 0-1.5.2-2.1.6 1.5 1.2 2.5 2.9 2.6 4.8z"/></svg>',
    'bars': SV + '<rect x="1.5" y="3" width="14" height="4.6" rx="2.3"/><rect x="1.5" y="9.7" width="21" height="4.6" rx="2.3"/><rect x="1.5" y="16.4" width="10" height="4.6" rx="2.3"/></svg>',
    'gear': SV + '<path fill-rule="evenodd" d="' + gear_path(12, 12, 11, 8, 8, 3.4) + '"/></svg>',
    'sun': SV + '<path fill-rule="evenodd" d="' + star_path(12, 12, 11.5, 8.2, 8, 4.6) + '"/><circle cx="12" cy="12" r="2.8"/></svg>',
    'building': SV + '<path fill-rule="evenodd" d="M6 2.5h10.5v19H13v-3.6h-3.5v3.6H6zM8.4 5v2.2h2V5zm3.7 0v2.2h2V5zM8.4 9v2.2h2V9zm3.7 0v2.2h2V9zm-3.7 4v2.2h2V13zm3.7 0v2.2h2V13z"/></svg>',
    'head': SV + '<path d="M10.5 2.2c4.6 0 8 3.2 8 7.6 0 1.6-.5 3-1.3 4.2v7.8H9.6v-2.6H7.2c-1.1 0-2-.9-2-2v-2.4l-1.8-.6c-.4-.2-.6-.6-.4-1l1.8-3.4C5.1 5.5 7.2 2.2 10.5 2.2z"/>'
            '<path fill="#F5AB72" fill-rule="evenodd" d="' + gear_path(12.2, 7.6, 3.1, 2.2, 6, 1) + '"/><path fill="#F5AB72" fill-rule="evenodd" d="' + gear_path(14.6, 11.8, 2.5, 1.8, 6, .8) + '"/></svg>',
    'chart': SV + '<rect x="3" y="4" width="3" height="17" rx=".6"/><rect x="8" y="8" width="3" height="13" rx=".6"/><rect x="13" y="11" width="3" height="10" rx=".6"/><rect x="18" y="9.5" width="3" height="11.5" rx=".6"/></svg>',
    'target': SV + '<path fill-rule="evenodd" d="M12 3.2a8.8 8.8 0 1 1 0 17.6 8.8 8.8 0 0 1 0-17.6zm0 2.4a6.4 6.4 0 1 0 0 12.8 6.4 6.4 0 0 0 0-12.8z"/><circle cx="12" cy="12" r="3.2"/>'
              '<rect x="10.9" y="0.5" width="2.2" height="4.4" rx="1"/><rect x="10.9" y="19.1" width="2.2" height="4.4" rx="1"/><rect x="0.5" y="10.9" width="4.4" height="2.2" rx="1"/><rect x="19.1" y="10.9" width="4.4" height="2.2" rx="1"/></svg>',
    'house': SV + '<path fill-rule="evenodd" d="M12 2.5l10.5 9.2-1.4 1.6-1.6-1.4V21.5H4.5V11.9l-1.6 1.4-1.4-1.6zM7 10v9.2h3.6v-4.4h4.6v4.4H17V10l-5-4.4z"/><rect x="12" y="15.8" width="2.2" height="2.4"/></svg>',
    'aim': SV + '<circle cx="5.6" cy="5.4" r="2.9"/><path d="M1 21c0-4.6 1.6-11 4.6-11 1.2 0 2.2.9 2.9 2.4L6.3 21H1z"/><path d="M6.6 21l1.6-8.2c.6 1.6 1 3.4 1 5.2V21z"/>'
           '<path fill-rule="evenodd" d="M16 5.8a7 7 0 1 1 0 14 7 7 0 0 1 0-14zm0 2a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 2.2a2.8 2.8 0 1 1 0 5.6 2.8 2.8 0 0 1 0-5.6z"/><path d="M16.4 12.4l5.6-5.6.9 1.9 1.1-1.1-.9-1.9-1.9-.9-1.1 1.1 1.9.9-5.6 5.6z"/></svg>',
    'person': SV + '<path fill-rule="evenodd" d="M12 1.5a10.5 10.5 0 1 1 0 21 10.5 10.5 0 0 1 0-21zm0 3.8a3.6 3.6 0 1 0 0 7.2 3.6 3.6 0 0 0 0-7.2zM5.9 18.2a8 8 0 0 0 12.2 0c-1.1-2.3-3.4-3.8-6.1-3.8s-5 1.5-6.1 3.8z"/></svg>',
    'gears': SV + '<path fill-rule="evenodd" d="' + gear_path(15.2, 14.6, 8.4, 6.2, 8, 2.8) + '"/><path fill-rule="evenodd" d="' + gear_path(5.6, 5.4, 4.6, 3.3, 7, 1.5) + '"/></svg>',
    'scan1': SVS + '<path d="M3 8V5a2 2 0 0 1 2-2h3M16 3h3a2 2 0 0 1 2 2v3M21 16v3a2 2 0 0 1-2 2h-3M8 21H5a2 2 0 0 1-2-2v-3"/><path d="M7 11h10M8 11v3a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1v-3M8 11V9a1 1 0 0 1 1-1h6a1 1 0 0 1 1 1v2"/></svg>',
    'scan2': SVS + '<path d="M9 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3M15 3h3a2 2 0 0 1 2 2v3M20 16v3a2 2 0 0 1-2 2h-3M12 2v20"/></svg>',
    'scan3': SVS + '<path d="M3 8V5a2 2 0 0 1 2-2h3M16 3h3a2 2 0 0 1 2 2v3M21 16v3a2 2 0 0 1-2 2h-3M8 21H5a2 2 0 0 1-2-2v-3M9 9v6M12 7v10M15 9v6"/></svg>',
    'phone': SVS + '<path d="M5 3.5h3l1.6 4.2-2 1.4a11 11 0 0 0 5.3 5.3l1.4-2 4.2 1.6v3a2 2 0 0 1-2.2 2C10 18.4 4.6 13 3 5.7a2 2 0 0 1 2-2.2z"/><path d="M14.5 3.5a6 6 0 0 1 6 6M14.5 6.6a3 3 0 0 1 2.9 2.9"/></svg>',
    'mail': SVS + '<rect x="2.5" y="5" width="19" height="14" rx="1"/><path d="M2.8 5.4l9.2 7.4 9.2-7.4"/></svg>',
    'globe': SVS + '<circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c2.6 2.6 3.9 5.8 3.9 9.5s-1.3 6.9-3.9 9.5M12 2.5C9.4 5.1 8.1 8.3 8.1 12s1.3 6.9 3.9 9.5M4 7h16M4 17h16"/></svg>',
    'chev': SV + '<path d="M3 5h7l7 7-7 7H3l7-7z"/></svg>',
}

LOGO = ('<svg class="logo" viewBox="0 0 62 64" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" '
        'd="M6 12Q5 3 15 3Q31 0 47 1Q59 1 59 13Q61 33 57 52Q55 60 46 60Q31 62 16 62Q6 63 5 52Q1 32 6 12Z'
        'M19 15Q31 12 45 11Q54 11 54 19Q55 32 51 41Q49 47 42 48Q31 50 23 50Q16 50 15 44Q13 29 19 15Z"/></svg>')

# ---------- الخلفية المتعرجة الباهتة (نمطان) ----------
BG_A = ('<svg class="bg" viewBox="0 0 1280 720" aria-hidden="true">'
        '<path d="M-60 500 L600 -40 L672 455 L1052 212 L995 495 L1340 255" stroke-width="122"/></svg>')
BG_B = ('<svg class="bg" viewBox="0 0 1280 720" aria-hidden="true">'
        '<path d="M232 -40 L50 262 L420 600" stroke-width="140"/><path d="M455 640 L770 120" stroke-width="118"/>'
        '<path d="M1340 352 L968 78 L955 560" stroke-width="128"/></svg>')

GLOBAL_DEFS = ('<defs><linearGradient id="ngFade" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="700">'
               '<stop offset="0" stop-color="#FCF2E9"/><stop offset=".55" stop-color="#FEF8F3"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient></defs>')


def ic(name, cls=''):
    if name == 'bars':
        cls += ' flipx'  # أيقونة أسطر محاذاة للبداية: تُعكس في العربية
    return '<span class="ic %s">%s</span>' % (cls, ICON[name])


def img(name, cls, alt):
    return '<img class="%s" src="%s%s.jpg" alt="§%s§">' % (cls, IMG, name, alt)


STYLE = """  /* عام */
  .bg { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }
  .bg path { fill: none; stroke: url(#ngFade); stroke-linejoin: round; stroke-linecap: butt; }
  html[dir="rtl"] .bg, html[dir="rtl"] .flipx { transform: scaleX(-1); }
  .ic { display: inline-grid; place-items: center; } .ic svg { width: 100%; height: 100%; }
  .ttl { position: absolute; top: 96px; inset-inline-start: 73px; margin: 0; font-size: 47px; font-weight: 700; line-height: 53px; color: #000; letter-spacing: -.4px; }
  .ttl em { font-style: normal; color: var(--o1); }
  html[lang="ar"] .ttl { font-weight: 800; letter-spacing: 0; }
  .lead { position: absolute; margin: 0; font-size: 20px; line-height: 25.5px; color: var(--ink-2); }
  .h { margin: 0; font-size: 23px; font-weight: 700; line-height: 1.25; color: #000; }
  .d { margin: 0; font-size: 18.5px; line-height: 23.5px; color: var(--ink-2); }
  .ab { position: absolute; }
  .photo { position: absolute; object-fit: cover; display: block; }
  .logo { position: absolute; top: 52px; inset-inline-start: 73px; width: 60px; height: 62px; color: #F08A38; }
  .brand { position: absolute; top: 64px; inset-inline-start: 158px; margin: 0; font-size: 14px; line-height: 19.5px; letter-spacing: 1.2px; color: #E58436; text-transform: uppercase; }
  html[lang="ar"] .brand { letter-spacing: 0; font-size: 15px; }

  /* 1 — الغلاف */
  .frame.s1, .frame.s15 { background: var(--dark); color: #fff; }
  .frame.s15 { background: #01030F; }
  .cover-img { position: absolute; top: 0; inset-inline-end: 0; height: 720px; object-fit: cover;
    -webkit-mask-image: linear-gradient(to right, transparent 0, #000 130px); mask-image: linear-gradient(to right, transparent 0, #000 130px); }
  html[dir="rtl"] .cover-img { -webkit-mask-image: linear-gradient(to left, transparent 0, #000 130px); mask-image: linear-gradient(to left, transparent 0, #000 130px); }
  .s1 .cover-img { width: 670px; } .s15 .cover-img { width: 725px; }
  .s1 .vline { position: absolute; top: 0; inset-inline-start: 322px; width: 3px; height: 108px; background: #575761; }
  .s1 .curve { position: absolute; top: 382px; inset-inline-start: 0; width: 312px; height: 34px; }
  .s1 h1 { position: absolute; top: 208px; inset-inline-start: 64px; margin: 0; font-size: 80px; font-weight: 700; line-height: 100px; letter-spacing: .5px; color: #fff; }
  html[lang="ar"] .s1 h1 { font-weight: 800; letter-spacing: 0; top: 200px; }
  .s1 .sub { position: absolute; top: 310px; inset-inline-start: 67px; margin: 0; font-size: 21px; line-height: 28px; letter-spacing: 2.6px; color: #EDEDF2; }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; font-size: 23px; }
  .s1 .txt { position: absolute; top: 462px; inset-inline-start: 67px; width: 500px; margin: 0; font-size: 20px; line-height: 25.5px; color: #fff; }
  .s1 .dash { position: absolute; top: 540px; inset-inline-start: 67px; width: 50px; height: 3px; background: #fff; }
  .s1 .pill { position: absolute; top: 571px; inset-inline-start: 67px; height: 31px; padding: 0 14px; border-radius: 16px; background: #F08A38; color: #fff; font-size: 18px; line-height: 31px; margin: 0; }

  /* 2 — جدول الأعمال */
  .s2 .lead, .s9 .lead { top: 186px; inset-inline-start: 73px; width: 1062px; }
  .s2 .box { position: absolute; top: 276px; inset-inline-start: 73px; width: 523px; height: 402px; border-radius: 10px; background: var(--o1); }
  .agi { position: absolute; width: 446px; height: 60px; }
  .agi .ic { position: absolute; top: 2px; inset-inline-start: 0; width: 26px; height: 26px; border-radius: 50%; background: var(--o1); color: #fff; padding: 4px; }
  .agi .h, .agi .n { position: absolute; top: -1px; inset-inline-start: 49px; font-size: 22px; }
  .agi .n { inset-inline-start: auto; inset-inline-end: 0; margin: 0; font-weight: 700; line-height: 1.25; }
  .agi .d { position: absolute; top: 34px; inset-inline-start: 49px; white-space: nowrap; font-size: 18.5px; }
  .agi.in .ic { background: #fff; color: var(--o1); }
  .agi.in .h, .agi.in .n { color: #fff; } .agi.in .d { color: #FBE1CD; }
  html[dir="rtl"] .agi .ic svg { transform: scaleX(-1); }

  /* 3 — المقدمة */
  .s3 .ttl, .s4 .ttl, .s5 .ttl, .s8 .ttl, .s12 .ttl, .s14 .ttl, .s10 .ttl { width: 560px; }
  .s3 .ttl { top: 140px; }
  .s3 .lead { top: 273px; inset-inline-start: 73px; width: 535px; }
  .s3 .photo { top: 85px; inset-inline-start: 742px; width: 450px; height: 575px; border-radius: 22px; }
  .s3 .card { position: absolute; top: 421px; inset-inline-start: 73px; width: 958px; height: 200px; border-radius: 18px; background: #fff; box-shadow: 0 8px 34px rgb(0 0 0 / .11); }
  .s3 .col { position: absolute; top: 33px; width: 270px; }
  .num { display: grid; place-items: center; border-radius: 50%; color: #fff; font-weight: 700; box-shadow: 0 6px 14px rgb(0 0 0 / .16); }
  .s3 .num { position: absolute; top: 0; inset-inline-start: 0; width: 48px; height: 48px; font-size: 19px; }
  .s3 .col .h { position: absolute; top: 9px; inset-inline-start: 68px; white-space: nowrap; }
  .s3 .col .d { position: absolute; top: 66px; inset-inline-start: 7px; width: 240px; }
  .bg1 { background: var(--o1); } .bg2 { background: var(--o2); } .bg3 { background: var(--o3); }

  /* 4 — الأهداف */
  .s4 .lead, .s5 .lead, .s8 .lead { top: 251px; inset-inline-start: 73px; width: 395px; }
  .s4 .photo { top: 52px; inset-inline-start: 506px; width: 341px; height: 616px; border-radius: 26px; }
  .obj { position: absolute; inset-inline-start: 73px; width: 390px; height: 100px; }
  .obj .num { position: absolute; top: 0; inset-inline-start: 0; width: 48px; height: 48px; font-size: 16px; background: var(--o1); }
  .obj .h { position: absolute; top: -2px; inset-inline-start: 74px; }
  .obj .d { position: absolute; top: 36px; inset-inline-start: 74px; width: 322px; }
  .s4 .sep { position: absolute; top: 517px; inset-inline-start: 73px; width: 384px; border-top: 2px dashed #E9CDC4; }
  .stat { position: absolute; inset-inline-start: 882px; width: 360px; height: 100px; }
  .stat .big { position: absolute; top: -6px; inset-inline-start: 0; margin: 0; font-size: 50px; font-weight: 700; line-height: 1.2; color: var(--o1); }
  .stat .lb { position: absolute; top: 60px; inset-inline-start: 0; margin: 0; font-size: 19px; line-height: 1.25; color: #444; white-space: nowrap; }
  .stat .d { position: absolute; top: 0; inset-inline-start: 149px; width: 172px; font-size: 19.5px; line-height: 25.5px; color: #444; }
  .s4 .hl { position: absolute; top: 277px; inset-inline-start: 755px; width: 486px; height: 165px; border-radius: 18px; background: var(--o1); box-shadow: 0 10px 34px rgb(0 0 0 / .14); }
  .s4 .hl .stat { inset-inline-start: 29px; top: 43px; }
  .s4 .hl .big, .s4 .hl .lb { color: #fff; } .s4 .hl .d { color: #fff; inset-inline-start: 172px; width: 268px; top: 2px; }

  /* 5 — الأنواع */
  .s5 .photo { top: 377px; inset-inline-start: 0; width: 509px; height: 247px; border-start-end-radius: 12px; border-end-end-radius: 12px; }
  .s5 .play { position: absolute; top: 406px; inset-inline-start: 483px; width: 52px; height: 52px; border-radius: 50%; background: var(--o1); color: #fff; padding: 13px 12px 13px 15px; }
  /* الصورة تُعكس في العربية لأن عناصر متراكبة مقصوصة معها، فتُضبط الزوايا قبل العكس لتظهر في جهة النهاية */
  html[dir="rtl"] .s5 .photo { border-radius: 0 12px 12px 0; }
  .tc { position: absolute; width: 243px; height: 248px; border: 3px solid var(--o1); border-radius: 14px; background: #fff; }
  .tc .h { position: absolute; inset-inline-start: 16px; font-size: 22px; }
  .tc .d { position: absolute; inset-inline-start: 16px; width: 210px; font-size: 18.5px; }
  .tc .bn { position: absolute; inset-inline-end: 14px; margin: 0; font-size: 56px; font-weight: 700; line-height: 1; color: #F2F2F2; }
  .tc.top .h { top: 37px; } .tc.top .d { top: 79px; } .tc.top .bn { bottom: 16px; }
  .tc.btm .h { top: 110px; } .tc.btm .d { top: 152px; } .tc.btm .bn { top: 21px; }
  .tc.fill { background: var(--o1); box-shadow: 0 10px 26px rgb(0 0 0 / .14); }
  .tc.fill .h { color: #fff; } .tc.fill .d { color: #FCE3D0; } .tc.fill .bn { color: rgb(255 255 255 / .2); }

  /* 6 — المراحل */
  .s6 .hub { position: absolute; top: 190px; inset-inline-start: 415px; width: 450px; height: 500px; }
  .s6 .hn { position: absolute; width: 80px; margin: 0; text-align: center; font-size: 29px; font-weight: 700; line-height: 40px; color: var(--o1); }
  .st { position: absolute; width: 262px; }
  .st .h { font-size: 24px; margin-bottom: 9px; } .st .d { font-size: 19.5px; line-height: 25px; }
  .st.l { inset-inline-start: 83px; text-align: end; } .st.r { inset-inline-start: 936px; }

  /* 7 — الاستراتيجيات */
  .s7 .bar { position: absolute; display: grid; place-items: center; margin: 0; color: #fff; font-size: 21px; line-height: 1.2; }
  .s7 .b1 { top: 327px; inset-inline-start: 71px; width: 705px; height: 78px; background: var(--o1); }
  .s7 .b2 { top: 405px; inset-inline-start: 504px; width: 272px; height: 78px; background: var(--o2); font-size: 24px; font-weight: 700; }
  .s7 .b3 { top: 483px; inset-inline-start: 504px; width: 705px; height: 78px; background: var(--o3); color: #FFF7F0; }
  .s7 .an { position: absolute; }
  .s7 .an .h { font-size: 24px; } .s7 .an .d { font-size: 19.5px; line-height: 25px; }
  .arr { position: absolute; color: #000; }
  .s7 .a1 { top: 200px; inset-inline-start: 71px; } .s7 .a1 .d, .s7 .a2 .d { margin-top: 12px; margin-inline-start: 35px; width: 262px; }
  .s7 .a2 { top: 200px; inset-inline-start: 764px; }
  .s7 .a3 { top: 349px; inset-inline-start: 840px; width: 395px; text-align: end; } .s7 .a3 .d { margin-top: 12px; }
  .s7 .a4 { top: 509px; inset-inline-start: 45px; width: 395px; } .s7 .a4 .d { margin-top: 12px; }
  .s7 .a5 { top: 651px; inset-inline-start: 394px; width: 240px; text-align: center; }
  .s7 .a6d { top: 598px; inset-inline-start: 791px; width: 395px; text-align: end; }
  .s7 .a6h { top: 661px; inset-inline-start: 900px; width: 319px; text-align: end; }

  /* 8 — أساليب التحضير */
  .s8 .photo { top: 96px; inset-inline-start: 711px; width: 505px; height: 528px; border-radius: 12px; }
  .pc { position: absolute; top: 397px; height: 183px; border-radius: 11px; }
  .pc .ic { position: absolute; }
  .pc .h { position: absolute; top: 31px; font-size: 25px; } .pc .d { position: absolute; top: 74px; width: 275px; font-size: 20px; line-height: 25.5px; }
  .s8 .p1 { inset-inline-start: 64px; width: 459px; background: var(--o1); box-shadow: 0 12px 30px rgb(0 0 0 / .13); }
  .s8 .p1 .ic { top: 64px; inset-inline-start: 36px; width: 66px; height: 56px; color: #fff; }
  .s8 .p1 .h, .s8 .p1 .d { inset-inline-start: 138px; color: #fff; } .s8 .p1 .d { color: #FCE0CB; }
  .s8 .p2 { inset-inline-start: 557px; width: 460px; background: #fff; border: 3px solid var(--o2); }
  .s8 .p2 .ic { top: 54px; inset-inline-start: 38px; width: 66px; height: 66px; color: var(--o1); }
  .s8 .p2 .h, .s8 .p2 .d { inset-inline-start: 135px; } .s8 .p2 .h { top: 28px; } .s8 .p2 .d { top: 71px; }

  /* 9 — مهارات التواصل */
  .s9 .line { position: absolute; top: 483px; inset-inline-start: 222px; width: 835px; height: 2px; background: #000; }
  .tile { position: absolute; top: 422px; width: 124px; height: 124px; border-radius: 18px; background: #fff; box-shadow: 0 6px 20px rgb(0 0 0 / .13); padding: 12px; }
  .tile span { display: grid; place-items: center; width: 100px; height: 100px; border-radius: 14px; color: #fff; }
  .tile svg { width: 46px; height: 46px; }
  .sk { position: absolute; width: 300px; text-align: center; }
  .sk .h { font-size: 23px; margin-bottom: 12px; } .sk .d { font-size: 19.5px; line-height: 25px; width: 264px; margin-inline: auto; }
  .sk.up { top: 290px; } .sk.dn { top: 587px; }

  /* 10 — ما يجب وما لا يجب */
  .s10 .photo { top: 96px; inset-inline-start: 64px; width: 474px; height: 624px; border-start-start-radius: 14px; border-start-end-radius: 14px; }
  .s10 .ttl { inset-inline-start: 615px; }
  .s10 .lead { top: 251px; inset-inline-start: 615px; width: 570px; }
  .dc { position: absolute; top: 390px; width: 481px; height: 231px; border: 3px solid var(--o2); border-radius: 14px; background: #fff; }
  .dc .h { position: absolute; top: 28px; inset-inline-start: 31px; font-size: 24px; color: var(--o1); }
  .dc ul { position: absolute; top: 80px; inset-inline-start: 31px; margin: 0; padding: 0; list-style: none; width: 400px; }
  .dc li { position: relative; padding-inline-start: 24px; margin-bottom: 13px; font-size: 18.5px; line-height: 23px; color: var(--ink-2); }
  .dc li .ic { position: absolute; top: 6px; inset-inline-start: 0; width: 13px; height: 13px; color: var(--o1); }
  html[dir="rtl"] .dc li .ic svg { transform: scaleX(-1); }
  .s10 .do { inset-inline-start: 233px; } .s10 .dont { inset-inline-start: 735px; }

  /* 11 — دراسة حالة */
  .s11 .lead { top: 196px; inset-inline-start: 73px; width: 445px; }
  .cs { position: absolute; inset-inline-start: 41px; width: 518px; height: 150px; border-radius: 10px; }
  .cs .bn { position: absolute; top: 48px; inset-inline-start: 31px; margin: 0; font-size: 46px; font-weight: 700; line-height: 1.2; color: var(--o1); }
  .cs .h { position: absolute; top: 25px; inset-inline-start: 137px; } .cs .d { position: absolute; top: 62px; inset-inline-start: 137px; width: 350px; font-size: 19.5px; line-height: 25px; }
  .s11 .c1 { top: 322px; } .s11 .c2 { top: 471px; background: var(--o1); box-shadow: 0 10px 26px rgb(0 0 0 / .14); }
  .s11 .c2 .bn, .s11 .c2 .h { color: #fff; } .s11 .c2 .d { color: #FCE3D0; }
  .cr { position: absolute; inset-inline-start: 709px; width: 470px; height: 120px; }
  .cr .ic { position: absolute; top: 15px; inset-inline-start: 19px; width: 58px; height: 58px; color: var(--o1); }
  .cr .h { position: absolute; top: 0; inset-inline-start: 122px; } .cr .d { position: absolute; top: 37px; inset-inline-start: 122px; width: 350px; font-size: 19.5px; line-height: 25px; }
  .s11 .dl { position: absolute; inset-inline-start: 709px; width: 470px; border-top: 2px dashed #222; }

  /* 12 — التحديات */
  .s12 .ttl { width: 520px; }
  .s12 .lead, .s14 .lead { top: 242px; inset-inline-start: 73px; width: 445px; }
  .s12 .photo { top: 103px; inset-inline-start: 653px; width: 581px; height: 216px; border-radius: 14px; }
  .ch { position: absolute; top: 401px; width: 290px; height: 240px; }
  .ch .ic { position: absolute; top: 2px; inset-inline-start: 2px; width: 60px; height: 60px; color: var(--o1); }
  .ch .h { position: absolute; top: 102px; inset-inline-start: 0; font-size: 24px; } .ch .d { position: absolute; top: 146px; inset-inline-start: 0; width: 260px; font-size: 20px; line-height: 25.5px; }
  .s12 .vl { position: absolute; top: 401px; width: 2px; height: 240px; background: #111; }

  /* 13 — الأدوات والأطر */
  .s13 .arc { position: absolute; top: 425px; inset-inline-start: 344px; width: 592px; height: 295px; }
  .s13 .si { position: absolute; width: 60px; height: 60px; color: #fff; }
  .bd { position: absolute; width: 92px; height: 92px; border-radius: 50%; background: #fff; box-shadow: 0 4px 16px rgb(0 0 0 / .16); padding: 8px; }
  .bd span { display: grid; place-items: center; width: 76px; height: 76px; border-radius: 50%; color: #fff; font-size: 25px; line-height: 1; }
  .tf { position: absolute; width: 260px; text-align: center; }
  .tf .h { font-size: 23px; margin-bottom: 13px; } .tf .d { font-size: 18.5px; line-height: 23.5px; }

  /* 14 — الخلاصة */
  .s14 .photo { top: 103px; inset-inline-start: 582px; width: 625px; height: 233px; border-radius: 14px; }
  .kt { position: absolute; top: 388px; width: 353px; height: 285px; border-radius: 14px; color: #fff; }
  .kt .h { position: absolute; top: 44px; inset-inline-start: 30px; font-size: 30px; color: #fff; }
  .kt .ic { position: absolute; top: 40px; inset-inline-end: 32px; width: 48px; height: 48px; }
  .kt .d { position: absolute; top: 132px; inset-inline-start: 29px; width: 270px; font-size: 20px; line-height: 25.5px; color: #FFF1E6; }

  /* 15 — الشكر */
  .s15 h1 { position: absolute; top: 152px; inset-inline-start: 70px; margin: 0; font-size: 77px; font-weight: 700; line-height: 96px; color: #fff; letter-spacing: -.5px; }
  html[lang="ar"] .s15 h1 { font-weight: 800; letter-spacing: 0; }
  .s15 .txt { position: absolute; top: 244px; inset-inline-start: 73px; width: 500px; margin: 0; font-size: 20px; line-height: 25.5px; color: #fff; }
  .s15 .frameline { position: absolute; top: 330px; inset-inline-start: 0; width: 388px; height: 390px; }
  .s15 .panel { position: absolute; top: 378px; inset-inline-start: 350px; width: 67px; height: 312px; border-radius: 10px; background: rgb(255 255 255 / .045); }
  .s15 .loc { position: absolute; top: 377px; inset-inline-start: 73px; margin: 0; font-size: 23px; font-weight: 700; line-height: 1.25; color: #fff; }
  .s15 .addr { position: absolute; top: 420px; inset-inline-start: 73px; width: 360px; margin: 0; font-size: 18.5px; line-height: 23.5px; color: #EDEDF1; }
  .ct { position: absolute; inset-inline-start: 73px; height: 30px; display: flex; align-items: center; }
  .ct .ic { width: 27px; height: 27px; color: #fff; }
  .ct p { position: absolute; inset-inline-start: 65px; top: -1px; margin: 0; font-size: 23.5px; line-height: 30px; color: #fff; white-space: nowrap; }"""


# ---------- الشرائح ----------
def ag(n, x, y, inn=False):
    return ('<div class="agi%s" style="top:%dpx;inset-inline-start:%dpx">%s<h2 class="h">§AG_H§</h2><p class="n">%02d</p><p class="d">§AG_D§</p></div>'
            % (' in' if inn else '', y, x, ic('play'), n))


S1 = ('<img class="cover-img" src="' + IMG + 'cover-team.jpg" alt="§ALT1§">' + LOGO + '<p class="brand">§BRAND1§<br>§BRAND2§</p>'
      '<span class="vline"></span>'
      '<svg class="curve flipx" viewBox="0 0 312 34" aria-hidden="true"><path d="M0 32.5 H252 Q285 32.5 310 2" fill="none" stroke="#575761" stroke-width="3"/></svg>'
      '<h1>§C_TTL§</h1><p class="sub">§C_SUB§</p><p class="txt">§C_TXT§</p><span class="dash"></span><p class="pill">§EDIT§</p>')

S2 = (BG_A + '<h1 class="ttl">§T2§</h1><p class="lead">§LEAD_W§</p><div class="box"></div>'
      + ''.join(ag(i + 1, 111, 311 + 90 * i, True) for i in range(4)) + ''.join(ag(i + 5, 669, 311 + 90 * i) for i in range(4)))


def col3(n, x, cls):
    return ('<div class="col" style="inset-inline-start:%dpx"><span class="num %s">%02d</span><h2 class="h">§EDIT§</h2><p class="d">§D3_%d§</p></div>' % (x, cls, n, n))


S3 = (BG_A + '<h1 class="ttl">§T3A§<br>§T3B§ <em>§T3C§</em></h1><p class="lead">§LEAD_M§</p>'
      + img('intro-meeting', 'photo flipx', 'ALT3')
      + '<div class="card">' + col3(1, 34, 'bg1') + col3(2, 360, 'bg2') + col3(3, 686, 'bg3') + '</div>')


def stat(y, big, cls=''):
    return '<div class="stat %s" style="top:%dpx"><p class="big">%s</p><p class="lb">§EDIT§</p><p class="d">§STAT_D§</p></div>' % (cls, y, big)


S4 = (BG_B + '<h1 class="ttl">§T4A§<br><em>§NEG§</em></h1><p class="lead">§LEAD_S§</p>'
      + '<div class="obj" style="top:406px"><span class="num">01</span><h2 class="h">§EDIT§</h2><p class="d">§OBJ_D§</p></div>'
      + '<span class="sep"></span>'
      + '<div class="obj" style="top:547px"><span class="num">02</span><h2 class="h">§EDIT§</h2><p class="d">§OBJ_D§</p></div>'
      + img('signing', 'photo flipx', 'ALT4')
      + stat(139, '<bdi dir="ltr">15+</bdi>') + '<div class="hl"><div class="stat" style="top:43px"><p class="big"><bdi dir="ltr">450+</bdi></p><p class="lb">§EDIT§</p><p class="d">§HL_D§</p></div></div>'
      + stat(509, '<bdi dir="ltr">10+</bdi>'))


def tcard(n, x, y, pos, fill=False):
    return ('<div class="tc %s%s" style="top:%dpx;inset-inline-start:%dpx"><h2 class="h">§EDIT§</h2><p class="d">§TC_D§</p><p class="bn">%02d</p></div>'
            % (pos, ' fill' if fill else '', y, x, n))


S5 = (BG_A + '<h1 class="ttl">§T5A§<br><em>§NEG§</em></h1><p class="lead">§LEAD_S§</p>'
      + img('handshake', 'photo flipx', 'ALT5') + '<span class="play">' + ICON['play'] + '</span>'
      + tcard(1, 678, 96, 'top') + tcard(2, 679, 377, 'btm') + tcard(3, 958, 96, 'btm') + tcard(4, 958, 377, 'top', True))


def hub():
    cx, cy = 640, 437
    nodes = [(640, 262, '#D9640D'), (795, 350, '#F08A38'), (795, 525, '#F5AB72'), (640, 613, '#D9640D'), (486, 525, '#F08A38'), (486, 350, '#F5AB72')]
    s = '<svg class="hub flipx" viewBox="415 190 450 500" aria-hidden="true"><defs><filter id="ngSh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-opacity=".18"/></filter></defs>'
    for x, y, c in nodes:
        s += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="30"/>' % (cx, cy, x, y, c)
    for x, y, c in nodes:
        s += '<circle cx="%d" cy="%d" r="65" fill="%s"/><circle cx="%d" cy="%d" r="51" fill="#fff" filter="url(#ngSh)"/>' % (x, y, c, x, y)
    s += '<circle cx="640" cy="437" r="64" fill="#fff" stroke="#E6E6E6" stroke-width="2" filter="url(#ngSh)"/><circle cx="640" cy="437" r="55" fill="#D9640D"/></svg>'
    for i, (x, y, c) in enumerate(nodes):
        s += '<p class="hn" style="top:%dpx;inset-inline-start:%dpx">%02d</p>' % (y - 20, x - 40, i + 1)
    return s


def st6(side, y):
    return '<div class="st %s" style="top:%dpx"><h2 class="h">§EDIT§</h2><p class="d">§ST_D§</p></div>' % (side, y)


S6 = (BG_B + '<h1 class="ttl">§T6A§ <em>§NEG§</em></h1>' + hub()
      + st6('l', 225) + st6('l', 388) + st6('l', 551) + st6('r', 225) + st6('r', 388) + st6('r', 551))


def varrow(x, y, h, up=False):
    """سهم رأسي (لا يحتاج عكسًا)."""
    if up:
        body = '<path d="M7 %d V10" stroke="currentColor" stroke-width="2"/><path d="M1 14 L7 2 L13 14Z" fill="currentColor"/>' % h
    else:
        body = '<path d="M7 0 V%d" stroke="currentColor" stroke-width="2"/><path d="M1 %d L7 %d L13 %dZ" fill="currentColor"/>' % (h - 10, h - 14, h - 2, h - 14)
    return ('<svg class="arr" style="top:%dpx;inset-inline-start:%dpx;width:14px;height:%dpx" viewBox="0 0 14 %d" aria-hidden="true">%s</svg>'
            % (y, x - 7, h, h, body))


def harrow(x, y, w, to_end=True):
    """سهم أفقي يشير إلى نهاية السطر (أو بدايته) وينعكس في العربية."""
    if to_end:
        p = '<path d="M0 7 H%d" stroke="currentColor" stroke-width="2"/><path d="M%d 1 L%d 7 L%d 13Z" fill="currentColor"/>' % (w - 8, w - 13, w - 1, w - 13)
    else:
        p = '<path d="M8 7 H%d" stroke="currentColor" stroke-width="2"/><path d="M13 1 L1 7 L13 13Z" fill="currentColor"/>' % w
    return ('<svg class="arr flipx" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:14px" viewBox="0 0 %d 14" aria-hidden="true">%s</svg>'
            % (y - 7, x, w, w, p))


S7 = (BG_A + '<h1 class="ttl">§T7§</h1>'
      + '<p class="bar b1">§LONG_S§</p><p class="bar b2">§EDIT§</p><p class="bar b3">§LONG_S§</p>'
      + '<div class="an a1"><h2 class="h">§EDIT§</h2><p class="d">§SHORT_D§</p></div>' + varrow(83, 247, 70)
      + '<div class="an a2"><h2 class="h">§EDIT§</h2><p class="d">§SHORT_D§</p></div>' + varrow(774, 247, 70)
      + harrow(777, 365, 268) + '<div class="an a3"><h2 class="h">§EDIT§</h2><p class="d">§MED_D§</p></div>'
      + harrow(244, 525, 260, False) + '<div class="an a4"><h2 class="h">§EDIT§</h2><p class="d">§MED_D§</p></div>'
      + varrow(514, 574, 70, True) + '<div class="an a5"><h2 class="h">§EDIT§</h2></div>'
      + varrow(1209, 574, 70, True) + '<p class="an a6d d">§MED_D§</p><div class="an a6h"><h2 class="h">§EDIT§</h2></div>')

S8 = (BG_B + '<h1 class="ttl">§T8A§<br>§T8B§</h1><p class="lead">§LEAD_S§</p>' + img('team-smiling', 'photo flipx', 'ALT8')
      + '<div class="pc p1">' + ic('people') + '<h2 class="h">§EDIT§</h2><p class="d">§PC_D§</p></div>'
      + '<div class="pc p2">' + ic('bars') + '<h2 class="h">§EDIT§</h2><p class="d">§PC_D§</p></div>')


def tile(x, icon, cls):
    return '<div class="tile" style="inset-inline-start:%dpx"><span class="%s">%s</span></div>' % (x - 62, cls, ICON[icon])


def sk(x, cls):
    return '<div class="sk %s" style="inset-inline-start:%dpx"><h2 class="h">§EDIT§</h2><p class="d">§ST_D§</p></div>' % (cls, x - 150)


S9 = (BG_A + '<h1 class="ttl">§T9§</h1><p class="lead">§LEAD_W§</p><span class="line"></span>'
      + tile(222, 'sun', 'bg1') + tile(431, 'building', 'bg2') + tile(640, 'head', 'bg3') + tile(848, 'chart', 'bg2') + tile(1057, 'target', 'bg1')
      + sk(222, 'up') + sk(640, 'up') + sk(1057, 'up') + sk(431, 'dn') + sk(848, 'dn'))


def dcard(cls, head):
    li = '<li>' + ic('chev') + '§DC_D§</li>'
    return '<div class="dc %s"><h2 class="h">§%s§</h2><ul>%s%s</ul></div>' % (cls, head, li, li)


S10 = (BG_B + img('partners', 'photo flipx', 'ALT10')
       + '<h1 class="ttl">§NEG_W§<br><em>§DOS§</em> §AMP§ <em>§DONTS§</em></h1><p class="lead">§LEAD_10§</p>'
       + dcard('do', 'DO_H') + dcard('dont', 'DONT_H'))


def cr(y, icon):
    return '<div class="cr" style="top:%dpx">%s<h2 class="h">§EDIT§</h2><p class="d">§CR_D§</p></div>' % (y, ic(icon))


S11 = (BG_A + '<h1 class="ttl">§T11§</h1><p class="lead">§LEAD_11§</p>'
       + '<div class="cs c1"><p class="bn">01</p><h2 class="h">§EDIT§</h2><p class="d">§CR_D§</p></div>'
       + '<div class="cs c2"><p class="bn">02</p><h2 class="h">§EDIT§</h2><p class="d">§CR_D§</p></div>'
       + cr(125, 'gear') + '<span class="dl" style="top:264px"></span>' + cr(318, 'people') + '<span class="dl" style="top:457px"></span>' + cr(511, 'bars'))


def ch(x, icon):
    return '<div class="ch" style="inset-inline-start:%dpx">%s<h2 class="h">§EDIT§</h2><p class="d">§CH_D§</p></div>' % (x, ic(icon))


S12 = (BG_B + '<h1 class="ttl">§T12A§<br>§T12B§ <em>§NEG§</em></h1><p class="lead">§LEAD_11§</p>' + img('contract', 'photo', 'ALT12')
       + ch(75, 'gear') + '<span class="vl" style="inset-inline-start:411px"></span>' + ch(471, 'people')
       + '<span class="vl" style="inset-inline-start:807px"></span>' + ch(867, 'bars'))


def arc13():
    cx, cy, ro, ri = 640, 720, 291, 147
    cols = ['#D9640D', '#F08A38', '#F5AB72', '#F08A38', '#D9640D']
    s = '<svg class="arc" viewBox="344 425 592 295" aria-hidden="true">'
    for k in range(5):
        a1, a2 = math.radians(180 - 36 * k), math.radians(180 - 36 * (k + 1))
        g_o, g_i = 3.2 / ro, 3.2 / ri  # نصف عرض الفاصل الأبيض بالراديان
        p = lambda r, a: (cx + r * math.cos(a), cy - r * math.sin(a))
        o1, o2 = p(ro, a1 - g_o), p(ro, a2 + g_o)
        i2, i1 = p(ri, a2 + g_i), p(ri, a1 - g_i)
        s += ('<path fill="%s" d="M%.1f %.1f A%d %d 0 0 1 %.1f %.1f L%.1f %.1f A%d %d 0 0 0 %.1f %.1fZ"/>'
              % (cols[k], o1[0], o1[1], ro, ro, o2[0], o2[1], i2[0], i2[1], ri, ri, i1[0], i1[1]))
    return s + '</svg>'


def s13():
    out = arc13()
    icons = ['house', 'aim', 'target', 'person', 'gears']
    for k in range(5):
        a = math.radians(162 - 36 * k)
        x, y = 640 + 219 * math.cos(a), 720 - 219 * math.sin(a)
        out += '<span class="ic si" style="top:%dpx;inset-inline-start:%dpx">%s</span>' % (round(y - 30), round(x - 30), ICON[icons[k]])
    badges = [(307, 637, 'bg1'), (425, 455, 'bg2'), (638, 379, 'bg3'), (849, 455, 'bg2'), (966, 637, 'bg1')]
    for k, (x, y, c) in enumerate(badges):
        out += '<div class="bd" style="top:%dpx;inset-inline-start:%dpx"><span class="%s">%02d</span></div>' % (y - 46, x - 46, c, k + 1)
    texts = [(170, 494), (286, 314), (639, 214), (993, 314), (1110, 494)]
    for x, y in texts:
        out += '<div class="tf" style="top:%dpx;inset-inline-start:%dpx"><h2 class="h">§EDIT§</h2><p class="d">§ST_D§</p></div>' % (y, x - 130)
    return out


S13 = BG_A + '<h1 class="ttl">§T13§</h1>' + s13()


def kt(x, cls, icon):
    return '<div class="kt %s" style="inset-inline-start:%dpx"><h2 class="h">§EDIT§</h2>%s<p class="d">§KT_D§</p></div>' % (cls, x, ic(icon))


S14 = (BG_B + '<h1 class="ttl">§T14A§<br><em>§T14B§</em></h1><p class="lead">§LEAD_11§</p>' + img('tablet', 'photo', 'ALT14')
       + kt(73, 'bg1', 'scan1') + kt(464, 'bg2', 'scan2') + kt(854, 'bg3', 'scan3'))

S15 = ('<img class="cover-img" src="' + IMG + 'thanks-team.jpg" alt="§ALT15§">' + LOGO + '<p class="brand">§BRAND1§<br>§BRAND2§</p>'
       + '<h1>§TY§</h1><p class="txt">§C_TXT§</p>'
       + '<svg class="frameline flipx" viewBox="0 0 388 390" aria-hidden="true"><path d="M0 2 H352 Q385 2 385 35 V390" fill="none" stroke="#4C4E5A" stroke-width="3"/></svg>'
       + '<span class="panel"></span><p class="loc">§LOC§</p><p class="addr">§ADDR§<br>§ADDR2§</p>'
       + '<div class="ct" style="top:512px">' + ic('phone') + '<p><bdi dir="ltr">+1 (212) 123-4567</bdi></p></div>'
       + '<div class="ct" style="top:566px">' + ic('mail') + '<p>§MAIL§</p></div>'
       + '<div class="ct" style="top:620px">' + ic('globe') + '<p>§WEB§</p></div>')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15]


SAMPLE_EN = 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.'
STR = {
    'en': {
        'BRAND1': 'Your Company', 'BRAND2': 'Logo Here', 'ALT1': 'Illustration of a business team negotiating around a table',
        'C_TTL': 'NEGOTIATION', 'C_SUB': 'PRESENTATION TEMPLATE', 'C_TXT': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
        'EDIT': 'Edit Text Here',
        'T2': 'Agenda', 'LEAD_W': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your text here. You can add sample text. This is a sample text. Insert your desired text here. You can add sample text.',
        'AG_H': 'Edit Text Here', 'AG_D': 'This is a sample text. Insert your text here.',
        'T3A': 'Introduction', 'T3B': 'To', 'T3C': 'Negotiation',
        'LEAD_M': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your text here. You can add sample text. This is a sample text.',
        'ALT3': 'Two businessmen negotiating across a table', 'D3_1': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'D3_2': 'This is a sample text. Insert your text here. You can add sample text.', 'D3_3': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'T4A': 'Objectives of', 'NEG': 'Negotiation', 'LEAD_S': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your text here.',
        'OBJ_D': 'This is a sample text. Insert your desired text here. You can add text.', 'ALT4': 'Two partners smiling while signing an agreement',
        'STAT_D': 'This is a sample text. Insert your desired text here.', 'HL_D': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'T5A': 'Types of', 'ALT5': 'Business handshake over a desk', 'TC_D': 'This is a sample text. Insert your desired text here. You can add text.',
        'T6A': 'Stages of', 'ST_D': 'This is a sample text. Insert your desired text here.',
        'T7': 'Key Negotiation Strategies', 'LONG_S': 'This is a sample text. Insert your desired text here.',
        'SHORT_D': 'This is a sample text. Insert your desired text here.', 'MED_D': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'T8A': 'Preparation', 'T8B': 'Techniques', 'ALT8': 'Smiling colleagues greeting each other in an office', 'PC_D': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'T9': 'Effective Communication Skills',
        'ALT10': 'Two smiling business partners at a table', 'NEG_W': 'Negotiation', 'DOS': 'Do’s', 'AMP': '&amp;', 'DONTS': 'Don’ts', 'DO_H': 'Do’s', 'DONT_H': 'Don’ts',
        'LEAD_10': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your text here.',
        'DC_D': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'T11': 'Case Study', 'LEAD_11': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your text here. You can add text.',
        'CR_D': 'This is a sample text. Insert your text here. You can add sample text.',
        'T12A': 'Common Challenges', 'T12B': 'In', 'ALT12': 'Hands signing contract papers on a desk', 'CH_D': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'T13': 'Tools &amp; Frameworks',
        'T14A': 'Conclusion &amp;', 'T14B': 'Key Takeaways', 'ALT14': 'Two colleagues discussing over a tablet outdoors',
        'KT_D': 'This is a sample text. Insert your text here. You can add text. This is a sample text. Insert your text here.',
        'ALT15': 'Illustration of three business professionals seated', 'TY': 'Thank You', 'LOC': 'Location',
        'ADDR': '123 Anywhere St., Any City, ST 12345', 'ADDR2': 'This is a sample text. Edit text here.',
        'MAIL': 'Enter your email address here', 'WEB': 'Enter your website here',
    },
    'ar': {
        'BRAND1': 'شعار شركتك', 'BRAND2': 'يوضع هنا', 'ALT1': 'رسم توضيحي لفريق عمل يتفاوض حول طاولة',
        'C_TTL': 'التفاوض', 'C_SUB': 'قالب عرض تقديمي', 'C_TXT': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
        'EDIT': 'عدّل النص هنا',
        'T2': 'جدول الأعمال', 'LEAD_W': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أضف نصك هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'AG_H': 'عدّل النص هنا', 'AG_D': 'هذا نص توضيحي. أضف نصك هنا.',
        'T3A': 'مقدمة', 'T3B': 'إلى', 'T3C': 'التفاوض',
        'LEAD_M': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أضف نصك هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
        'ALT3': 'رجلا أعمال يتفاوضان على طاولة', 'D3_1': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'D3_2': 'هذا نص توضيحي. أضف نصك هنا. يمكنك إضافة نص توضيحي.', 'D3_3': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'T4A': 'أهداف', 'NEG': 'التفاوض', 'LEAD_S': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أضف نصك هنا.',
        'OBJ_D': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص.', 'ALT4': 'شريكان يبتسمان أثناء توقيع اتفاقية',
        'STAT_D': 'هذا نص توضيحي. أضف النص المطلوب هنا.', 'HL_D': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'T5A': 'أنواع', 'ALT5': 'مصافحة عمل فوق مكتب', 'TC_D': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص.',
        'T6A': 'مراحل', 'ST_D': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'T7': 'استراتيجيات التفاوض الرئيسة', 'LONG_S': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'SHORT_D': 'هذا نص توضيحي. أضف النص المطلوب هنا.', 'MED_D': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'T8A': 'أساليب', 'T8B': 'التحضير', 'ALT8': 'زملاء مبتسمون يتبادلون التحية في المكتب', 'PC_D': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'T9': 'مهارات التواصل الفعّال',
        'ALT10': 'شريكا عمل مبتسمان على طاولة', 'NEG_W': 'التفاوض', 'DOS': 'ما يجب', 'AMP': 'وما', 'DONTS': 'لا يجب', 'DO_H': 'ما يجب فعله', 'DONT_H': 'ما يجب تجنّبه',
        'LEAD_10': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أضف نصك هنا.',
        'DC_D': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'T11': 'دراسة حالة', 'LEAD_11': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أضف نصك هنا. يمكنك إضافة نص.',
        'CR_D': 'هذا نص توضيحي. أضف نصك هنا. يمكنك إضافة نص توضيحي.',
        'T12A': 'التحديات الشائعة', 'T12B': 'في', 'ALT12': 'أيدٍ توقّع أوراق عقد على مكتب', 'CH_D': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'T13': 'الأدوات والأطر',
        'T14A': 'الخلاصة', 'T14B': 'والنقاط الرئيسة', 'ALT14': 'زميلان يتناقشان حول جهاز لوحي في الهواء الطلق',
        'KT_D': 'هذا نص توضيحي. أضف نصك هنا. يمكنك إضافة نص. هذا نص توضيحي. أضف نصك هنا.',
        'ALT15': 'رسم توضيحي لثلاثة مهنيين جالسين', 'TY': 'شكرًا لكم', 'LOC': 'الموقع',
        'ADDR': 'شارع أي مكان <bdi dir="ltr">123</bdi>، أي مدينة، الرمز <bdi dir="ltr">12345</bdi>', 'ADDR2': 'هذا نص توضيحي. عدّل النص هنا.',
        'MAIL': 'أدخل بريدك الإلكتروني هنا', 'WEB': 'أدخل موقعك الإلكتروني هنا',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🤝',
    'name': 'عرض التفاوض', 'nameEn': 'Negotiation Presentation',
    'description': 'خمس عشرة شريحة عن التفاوض: أهداف بأرقام، أنواع، مراحل، استراتيجيات، تحضير، تواصل، دراسة حالة، أدوات، وخلاصة',
    'descriptionEn': '15 negotiation slides: objectives with figures, types, stages, strategies, prep, communication, case study, tools',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'مقدمة إلى التفاوض', 'titleEn': 'Introduction to Negotiation'},
        {'title': 'أهداف التفاوض', 'titleEn': 'Objectives of Negotiation', 'needsData': True},
        {'title': 'أنواع التفاوض', 'titleEn': 'Types of Negotiation'},
        {'title': 'مراحل التفاوض', 'titleEn': 'Stages of Negotiation'},
        {'title': 'استراتيجيات التفاوض الرئيسة', 'titleEn': 'Key Negotiation Strategies'},
        {'title': 'أساليب التحضير', 'titleEn': 'Preparation Techniques'},
        {'title': 'مهارات التواصل الفعّال', 'titleEn': 'Effective Communication Skills'},
        {'title': 'ما يجب وما لا يجب في التفاوض', 'titleEn': 'Negotiation Do’s & Don’ts'},
        {'title': 'دراسة حالة', 'titleEn': 'Case Study'},
        {'title': 'التحديات الشائعة في التفاوض', 'titleEn': 'Common Challenges in Negotiation'},
        {'title': 'الأدوات والأطر', 'titleEn': 'Tools & Frameworks'},
        {'title': 'الخلاصة والنقاط الرئيسة', 'titleEn': 'Conclusion & Key Takeaways'},
        {'title': 'شكرًا لكم', 'titleEn': 'Thank You'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور والخلفية المتعرجة، وغيّر النصوص والأرقام فقط (مثل 15+ و450+ و10+ في شريحة الأهداف).',
}
