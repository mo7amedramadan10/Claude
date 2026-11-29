# -*- coding: utf-8 -*-
# نموذج «الهندسة الصناعية»: اثنتا عشرة شريحة بهوية كحلية/برتقالية/زرقاء فولاذية وزخارف «أشرطة ورقية» مائلة بتدرّجات تتلاشى إلى الأبيض مع ظلال ناعمة.
import math

KEY = 'sl-industrial-engineering'
TITLE = {'ar': 'الهندسة الصناعية', 'en': 'Industrial Engineering'}
COMMENT = 'نموذج «الهندسة الصناعية»: غلاف بأشرطة مائلة، جدول محتويات بصورة مستودع، تحديد التحدي (دائرتان متقاطعتان + رسم خطي chart-data)، الغايات، المنهجية، تحليل البيانات (أعمدة مكدّسة chart-data-2 وحلقة chart-data-3)، خطة التنفيذ (مخطط زمني chart-data-4)، النتائج والعائد، التحديات والمخاطر، الخلاصة، الأسئلة، والختام. الزخارف SVG خلف المحتوى وتنعكس في العربية.'
VARS = ('--ink: #111111; --navy: #0C1C5A; --orange: #EC9D38; --orange-t: #E99C3D; --steel: #4181A4; --slate: #9DAFB7; --num: #A5B5BC;'
        ' --yellow: #EED147; --light: #EAEAEA; --sep: #E9E9E9; --rule: #A8ACAF; --accent: #EC9D38; --bg: #FFFFFF;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}


def T(cap, f, L):
    """موضع أعلى صندوق السطر بحيث يقع أعلى الحروف الكبيرة عند cap (مقاييس Open Sans)."""
    return round(cap - L / 2 + 0.326 * f, 1)


# ---------- زخارف SVG: «شريط» مائل قطعه عمودي عند الطرف الباهت وتدرّجه على طول الشريط ----------
_DEFS = []


def band(x0, y0, k, h, xa, xb, stops, shadow=True, alpha=True, ramp=.5):
    """شريط حافته العليا y = y0 + k(x - x0) وارتفاعه الرأسي h؛ الطرف الباهت عند xa (على الحافة العليا) والطرف الملوّن عند xb.
    stops: [(x على خط المنتصف، اللون)] تُحوَّل إلى نسب على امتداد الشريط."""
    N = math.hypot(1, k)
    w = h / N
    nx, ny = -k / N, 1 / N                      # العمودي نحو الحافة السفلى
    yu = lambda x: y0 + k * (x - x0)
    A = (xa, yu(xa)); B = (A[0] + nx * w, A[1] + ny * w)   # قطع عمودي عند الطرف الباهت
    C = (xb, yu(xb)); D = (xb, yu(xb) + h)
    M = (A[0] + nx * w / 2, A[1] + ny * w / 2)             # منتصف الطرف الباهت
    E = (xb, M[1] + k * (xb - M[0]))                        # منتصف الطرف الملوّن
    gid = 'ieg%d' % (len(_DEFS) + 1)
    offs = [(max(0, min(1, (x - M[0]) / (E[0] - M[0]))), c) for x, c in stops]
    # alpha: الطرف الباهت شفاف (يتلاشى معه الظل) بدل الأبيض المعتم
    st = ''.join('<stop offset="%.3f" stop-color="%s"%s/>' % (o, c, (' stop-opacity="%.2f"' % min(1, o / ramp)) if alpha and o < ramp else '') for o, c in offs)
    if alpha:
        st = '<stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>' + st
    _DEFS.append('<linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f">%s</linearGradient>'
                 % (gid, M[0], M[1], E[0], E[1], st))
    pts = ' '.join('%.1f,%.1f' % p for p in (A, C, D, B))
    return '<polygon points="%s" fill="url(#%s)"%s/>' % (pts, gid, ' filter="url(#ieSh)"' if shadow else '')


def dec(*parts):
    return '<svg class="dec" viewBox="0 0 1280 720" aria-hidden="true">' + ''.join(parts) + '</svg>'


# تدرّجات الألوان (مقيسة على خط منتصف كل شريط في الأصل)
def blue_stops(x_white, x_col):
    """أزرق فولاذي يتلاشى إلى الأبيض بين x_white وx_col (أيًّا كان الاتجاه)."""
    prof = [(0, '#FFFFFF'), (.12, '#F5F6FA'), (.25, '#E8EDF1'), (.37, '#D5DFE8'), (.48, '#BDCDDD'), (.6, '#9FBACF'), (.71, '#7FA6C3'), (.82, '#5F95B9'), (.92, '#3C8AB1'), (1, '#1F82AF')]
    return [(x_white + p * (x_col - x_white), c) for p, c in prof]


def orange_stops(x_white, x_col):
    prof = [(0, '#FFFFFF'), (.12, '#FDF8F5'), (.25, '#FCEFE7'), (.38, '#F8E1D1'), (.5, '#F5D0B5'), (.62, '#F1BE93'), (.8, '#EEAA62'), (1, '#EC9D38')]
    return [(x_white + p * (x_col - x_white), c) for p, c in prof]


def gray_stops(x_white, x_col, end='#9DAFB7'):
    prof = [(0, '#FFFFFF'), (.1, '#F9F9F9'), (.2, '#F2F3F5'), (.3, '#E8ECEF'), (.42, '#DCE1E5'), (.53, '#CED6D9'), (.65, '#C0CBCF'), (.76, '#B3C0C6'), (.88, '#A7B8BF'), (1, end)]
    return [(x_white + p * (x_col - x_white), c) for p, c in prof]


TRI = '<div class="tri" aria-hidden="true"></div>'
CO = '<p class="co">§CO§</p>'

# الغلاف: أربعة أشرطة نازلة نحو اليمين (الميل 0.57) + مثلث كحلي أعلى اليمين
DEC1 = dec(
    band(700, 538, .57, 249, 520, 1300, orange_stops(480, 1010), ramp=.2),
    band(1100, 517, .57, 249, 747, 1300, blue_stops(680, 1270), ramp=.2),
    band(1100, 268, .57, 249, 757, 1300, gray_stops(720, 1290), ramp=.2),
    band(1100, 37, .57, 233, 980, 1300, [(880, '#FFFFFF'), (960, '#F7F8FA'), (1020, '#EEF2F3'), (1080, '#E4E9EC'), (1140, '#D7DFE2'), (1200, '#CED7DC'), (1260, '#C8D1D6'), (1300, '#C3CDD2')], ramp=.2),
    '<polygon points="1035,0 1280,0 1280,131" fill="#0C1C5A"/>')

# زخرفة أعلى اليمين (الشرائح 5 و7 و9): شريطان صاعدان نحو اليمين
DEC_TR = dec(
    band(1050, 20, -.59, 179, 907, 1300, blue_stops(905, 1285)),
    band(1050, -159, -.59, 179, 690, 1300, orange_stops(730, 1080)))

# زخرفة الخلاصة (الشريحة 10): النسخة الكبيرة من الشريطين
DEC10 = dec(
    band(1000, 10, -.585, 254, 649, 1300, blue_stops(720, 1270)),
    band(1000, -244, -.585, 254, 420, 1300, orange_stops(470, 960)))

# زخرفة أسفل اليسار (الشريحتان 8 و11): شريط أزرق ثم برتقالي، الطرف الملوّن عند الحافة اليسرى
DEC_BL = dec(
    band(350, 665, -.57, 250, 763, -60, orange_stops(800, 300)),
    band(350, 415, -.57, 250, 550, -60, blue_stops(560, -20)))

# زخرفة الختام (الشريحة 12): رمادي ثم أزرق ثم برتقالي
DEC12 = dec(
    band(0, 828, -.57, 187, 580, -60, orange_stops(620, 230)),
    band(0, 642, -.57, 187, 600, -60, blue_stops(460, -10)),
    band(0, 453, -.57, 187, 420, -60, gray_stops(380, -10)))

GLOBAL_DEFS = ('<defs>'
               '<filter id="ieSh" x="-5%" y="-5%" width="110%" height="115%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#2A3440" flood-opacity=".18"/></filter>'
               '<linearGradient id="ieArr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D3DDE1"/></linearGradient>'
               '<linearGradient id="ieCard" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E4E4E4"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<clipPath id="ieVenn" clipPathUnits="userSpaceOnUse"><circle cx="147.5" cy="147.5" r="147.5"/></clipPath>'
               + ''.join(_DEFS) + '</defs>')

# شعار عام محايد (شكل مربع مدوّر مائل بفتحتين)
LOGO = ('<svg class="logo" viewBox="0 0 56 63" aria-hidden="true"><path fill="#0C1C5A" fill-rule="evenodd" d="'
        'M13 2.5C25 3 40 5.5 49 8.5c5 1.5 7 5.5 7 11.5.5 10 0 20-2 25-1 4-4 6-8 7.5-11 3-26 6-36 9-6 1.5-9-1.5-9.2-7.5C0 42 0 28 1.5 15 2.5 7 7 2.3 13 2.5Z'
        'M12 10c10 .5 22 2.5 31 5.5 3 1 4.5 3.5 4.5 7.5V40c0 3-1.5 5-4.5 6-10 2.5-20 4.5-29 5-2.5 0-4-1.5-4-4L9.5 14c0-2.5 1-4 2.5-4Z"/>'
        '<path d="M10.6 11 13.4 1.6M46.4 45.6 47.6 53.6" stroke="#fff" stroke-width="1.6"/></svg>')

STYLE = """  .dec { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }
  html[dir="rtl"] .dec, html[dir="rtl"] .tri, html[dir="rtl"] .flip { transform: scaleX(-1); }
  .tri { position: absolute; top: 0; inset-inline-start: 0; width: 247px; height: 131px; background: var(--navy); clip-path: polygon(0 0, 100% 0, 0 100%); }
  .frame p, .frame h1, .frame h2, .frame h3 { margin: 0; }
  .co { position: absolute; top: §CO_T§px; inset-inline-start: 111px; font-size: 15px; line-height: 15px; letter-spacing: 2.3px; color: var(--ink); white-space: nowrap; }
  .ttl { position: absolute; top: §TTL_T§px; inset-inline-start: 110px; font-size: 53px; line-height: 65px; font-weight: 700; color: var(--navy); letter-spacing: -1.5px; white-space: nowrap; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 17px; font-weight: 500; }
  html[lang="ar"] .ttl { font-weight: 800; letter-spacing: 0; font-size: 52px; }
  .para { position: absolute; font-size: 22.5px; line-height: 29px; color: var(--ink); }
  .hd { font-weight: 700; color: var(--navy); }
  .tx { color: var(--ink); }
  .sup { font-size: .56em; vertical-align: top; position: relative; top: -.12em; margin-inline-start: 1px; }
  .logo { position: absolute; width: 56px; height: 63px; }
  .logo-t { position: absolute; font-size: 15px; line-height: 19px; letter-spacing: 1.1px; color: var(--ink); }
  html[lang="ar"] .logo-t { letter-spacing: 0; font-size: 16px; line-height: 21px; }
  .abs { position: absolute; }
  /* 1 — الغلاف */
  .s1 .logo { top: 106px; inset-inline-start: 112px; }
  .s1 .logo-t { top: §L1_T§px; inset-inline-start: 189px; }
  .s1 .big { position: absolute; top: §BIG_T§px; inset-inline-start: 113px; font-size: 68px; line-height: 86px; font-weight: 700; color: var(--navy); letter-spacing: -.3px; }
  html[lang="ar"] .s1 .big { font-weight: 800; font-size: 74px; }
  .s1 .sub { position: absolute; top: §SUB_T§px; inset-inline-start: 117px; font-size: 31px; line-height: 32px; letter-spacing: 3.1px; color: var(--orange-t); white-space: nowrap; }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; font-size: 32px; }
  /* 2 — جدول المحتويات */
  .s2 .photo { position: absolute; top: 95px; inset-inline-start: 111px; width: 718px; height: 530px; object-fit: cover; clip-path: polygon(68.52% 0, 100% 0, 100% 100%, 0 100%, 0 31.51%, 68.52% 31.51%); }
  html[dir="rtl"] .s2 .photo { transform: scaleX(-1); }
  .s2 .ttl, .s2 .co { z-index: 1; }
  .s2 .num { position: absolute; inset-inline-start: 867px; font-size: 38px; line-height: 38px; font-weight: 300; color: var(--orange); }
  .s2 .h { position: absolute; inset-inline-start: 939px; font-size: 22px; line-height: 26px; font-weight: 700; color: var(--navy); white-space: nowrap; }
  .s2 .t { position: absolute; inset-inline-start: 940px; font-size: 19.5px; line-height: 24px; color: var(--ink); white-space: nowrap; }
  .s2 .sep { position: absolute; inset-inline-start: 868px; width: 316px; height: 1.5px; background: var(--sep); }
  /* 3 — تحديد التحدي */
  .s3 .box { position: absolute; top: 345px; inset-inline-start: 0; width: 590px; height: 173px; background: #E9E9E9; }
  .s3 .stmt { position: absolute; top: §ST_T§px; inset-inline-start: 106px; width: 400px; font-size: 28.5px; line-height: 39px; color: #000; }
  .s3 .stmt b { font-weight: 700; }
  .s3 .h { position: absolute; top: §S3H_T§px; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--navy); white-space: nowrap; }
  .s3 .t { position: absolute; top: §S3T_T§px; font-size: 18px; line-height: 23px; color: #000; }
  .s3 .venn { position: absolute; top: 35px; inset-inline-start: 650px; width: 535px; height: 295px; }
  .s3 .vn { position: absolute; top: §VN_T§px; font-size: 56px; line-height: 56px; font-weight: 700; }
  .s3 .vh { position: absolute; top: §VH_T§px; font-size: 22px; line-height: 26px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s3 .vt { position: absolute; top: §VT_T§px; font-size: 20px; line-height: 24px; color: #fff; white-space: nowrap; }
  .s3 .lc { position: absolute; top: 340px; inset-inline-start: 620px; width: 580px; height: 300px; }
  .frame svg text { font-family: var(--font); }
  /* 4 — الغايات والأهداف */
  .s4 .num { position: absolute; top: §S4N_T§px; font-size: 24px; line-height: 24px; font-weight: 300; color: var(--num); }
  .s4 .h { position: absolute; top: §S4H_T§px; width: 205px; font-size: 21px; line-height: 25px; font-weight: 700; color: var(--navy); }
  .s4 .t { position: absolute; top: §S4T_T§px; width: 205px; font-size: 18px; line-height: 23px; color: #000; }
  .s4 .strip { position: absolute; top: 587px; inset-inline-start: 0; width: 1280px; height: 76px; background: var(--light); }
  .s4 .bx { position: absolute; top: 587px; height: 76px; display: grid; place-items: center; font-size: 20px; font-weight: 700; color: #fff; }
  /* 5 — المنهجية والأدوات */
  .s5 .card, .s9 .x { }
  .card { position: absolute; top: 322px; width: 257px; height: 298px; background: linear-gradient(#E9E9E9 0, #EAEAEA 55%, #F4F4F4 68%, #FFFFFF 100%); }
  .card svg { position: absolute; top: 0; inset-inline-start: 0; width: 257px; height: 298px; }
  .card h3 { position: absolute; top: §CH_T§px; inset-inline-start: 0; width: 100%; text-align: center; font-size: 23.5px; line-height: 29px; font-weight: 700; color: #fff; }
  .card p { position: absolute; top: §CP_T§px; inset-inline-start: 0; width: 100%; text-align: center; font-size: 18px; line-height: 23px; color: #000; }
  /* 6 — تحليل البيانات */
  .s6 .gbox { position: absolute; top: 0; inset-inline-start: 829px; width: 451px; height: 246px; background: #E9E9E9; }
  .s6 .gh { position: absolute; top: §GH_T§px; inset-inline-start: 847px; font-size: 20px; line-height: 24px; font-weight: 700; color: #000; white-space: nowrap; }
  .s6 .gn { position: absolute; top: §GN_T§px; inset-inline-start: 848px; font-size: 50px; line-height: 50px; font-weight: 700; color: var(--navy); }
  .s6 .gbar { position: absolute; top: 205px; inset-inline-start: 852px; width: 74px; height: 9px; background: linear-gradient(to right, var(--navy) 0 62%, var(--orange) 62% 100%); }
  html[dir="rtl"] .s6 .gbar { background: linear-gradient(to left, var(--navy) 0 62%, var(--orange) 62% 100%); }
  .s6 .gt { position: absolute; top: §GT_T§px; inset-inline-start: 954px; font-size: 18px; line-height: 23px; color: #000; white-space: nowrap; }
  .s6 .h { position: absolute; inset-inline-start: 111px; width: 230px; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--navy); }
  .s6 .t { position: absolute; inset-inline-start: 111px; width: 235px; font-size: 18px; line-height: 23px; color: #000; }
  .s6 .rule { position: absolute; top: 466px; inset-inline-start: 111px; width: 234px; height: 1.5px; background: var(--rule); }
  .s6 .tag { position: absolute; top: 268px; width: 219px; height: 56px; padding-inline-start: 18px; display: flex; align-items: center; font-size: 20px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s6 .bc { position: absolute; top: 340px; inset-inline-start: 380px; width: 440px; height: 300px; }
  .s6 .dn { position: absolute; top: 347px; inset-inline-start: 843px; width: 300px; height: 300px; }
  .s6 .dl { position: absolute; top: §DL_T§px; inset-inline-start: 843px; width: 300px; text-align: center; font-size: 60px; line-height: 60px; font-weight: 700; color: var(--navy); }
  /* 7 — خطة التنفيذ */
  .s7 .arr { position: absolute; top: 254px; inset-inline-start: 300px; width: 893px; height: 76px; }
  .s7 .stg { position: absolute; top: §STG_T§px; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--navy); white-space: nowrap; }
  .s7 .task { position: absolute; inset-inline-start: 111px; font-size: 19px; line-height: 23px; color: #000; }
  .s7 .sep { position: absolute; inset-inline-start: 111px; width: 1052px; height: 1.5px; background: var(--sep); }
  .s7 .gantt { position: absolute; top: 0; inset-inline-start: 300px; width: 893px; height: 720px; }
  .s7 .gantt i { position: absolute; height: 23px; }
  /* 8 — النتائج المتوقعة والعائد */
  .s8 .nbox { position: absolute; top: 209px; inset-inline-start: 545px; width: 735px; height: 431px; background: var(--navy); }
  .s8 .vl { position: absolute; top: 240px; width: 1.5px; height: 363px; background: #97ABD0; }
  .s8 .kv { position: absolute; top: §KV_T§px; font-size: 44px; line-height: 46px; font-weight: 700; letter-spacing: -.8px; white-space: nowrap; }
  .s8 .kt { position: absolute; top: §KT_T§px; width: 175px; font-size: 17.5px; line-height: 22.5px; color: #fff; }
  .s8 .n { position: absolute; inset-inline-start: 1018px; font-size: 22px; line-height: 22px; font-weight: 400; color: #A9B6CF; }
  .s8 .nt { position: absolute; inset-inline-start: 1018px; width: 200px; font-size: 17.5px; line-height: 22.5px; color: #fff; }
  /* 9 — التحديات والمخاطر */
  .s9 .hdr { position: absolute; top: 322px; height: 58px; display: flex; align-items: center; font-size: 22px; font-weight: 700; color: #fff; }
  .s9 .hl { inset-inline-start: 0; width: 640px; background: var(--orange); justify-content: flex-end; padding-inline-end: 42px; }
  .s9 .hr { inset-inline-start: 640px; width: 640px; background: var(--navy); padding-inline-start: 39px; }
  .s9 .cl { position: absolute; inset-inline-start: 0; width: 640px; background: linear-gradient(to right, rgb(255 255 255 / 0) 50px, #F4F4F4 260px, #E9E9E9 100%); }
  .s9 .cr { position: absolute; inset-inline-start: 640px; width: 620px; background: linear-gradient(to right, #B6C3F5 0, #D3DBF8 35%, #EEF1FC 70%, rgb(255 255 255 / 0) 100%); }
  html[dir="rtl"] .s9 .cl { background: linear-gradient(to left, rgb(255 255 255 / 0) 50px, #F4F4F4 260px, #E9E9E9 100%); }
  html[dir="rtl"] .s9 .cr { background: linear-gradient(to left, #B6C3F5 0, #D3DBF8 35%, #EEF1FC 70%, rgb(255 255 255 / 0) 100%); }
  .s9 .rt { position: absolute; font-size: 18px; line-height: 23px; color: #000; white-space: nowrap; }
  .s9 .rh { position: absolute; font-size: 20px; line-height: 25px; font-weight: 700; }
  .s9 .rh.l { inset-inline-end: 678px; text-align: end; color: #000; }
  .s9 .rh.r { inset-inline-start: 679px; color: var(--navy); }
  /* 10 — الخلاصة */
  .s10 .steps { position: absolute; inset: 0; width: 1280px; height: 720px; }
  .s10 .h { position: absolute; font-size: 22px; line-height: 29px; font-weight: 700; color: var(--navy); }
  .s10 .t { position: absolute; font-size: 18px; line-height: 23px; color: #000; white-space: nowrap; }
  /* 11 — الأسئلة */
  .s11 .qa { position: absolute; top: §QA_T§px; inset-inline-start: 110px; font-size: 128px; line-height: 130px; font-weight: 700; color: var(--navy); letter-spacing: -2px; white-space: nowrap; }
  html[lang="ar"] .s11 .qa { font-size: 92px; font-weight: 800; letter-spacing: 0; }
  .s11 .n { position: absolute; inset-inline-start: 779px; font-size: 22px; line-height: 22px; color: var(--orange-t); }
  .s11 .t { position: absolute; inset-inline-start: 779px; font-size: 18px; line-height: 23px; color: #000; white-space: nowrap; }
  .s11 .rule, .s12 .rule { position: absolute; height: 1.5px; background: var(--rule); }
  /* 12 — الختام */
  .s12 .ty { position: absolute; top: §TY_T§px; inset-inline-start: 110px; font-size: 62px; line-height: 76px; font-weight: 700; color: var(--navy); letter-spacing: -1.4px; white-space: nowrap; }
  .s12 .ty span { color: var(--orange); }
  html[lang="ar"] .s12 .ty { font-weight: 800; letter-spacing: 0; }
  .s12 .logo { top: 587px; inset-inline-start: 109px; }
  .s12 .logo-t { top: §L12_T§px; inset-inline-start: 187px; }
  .s12 .ic { position: absolute; inset-inline-start: 729px; width: 50px; height: 54px; color: var(--navy); }
  .s12 .lb { position: absolute; inset-inline-start: 808px; font-size: 22px; line-height: 26px; font-weight: 700; color: var(--orange); }
  .s12 .lt { position: absolute; inset-inline-start: 809px; font-size: 20px; line-height: 24px; color: #000; white-space: nowrap; }"""

POS = {
    'CO_T': T(143, 15, 15), 'TTL_T': T(183, 53, 65),
    'L1_T': T(123, 15, 19), 'BIG_T': T(238, 68, 86), 'SUB_T': T(450, 31, 32),
    'ST_T': T(380, 28.5, 39), 'S3H_T': T(548, 20, 24), 'S3T_T': T(586, 18, 23),
    'VN_T': T(118, 56, 56), 'VH_T': T(187, 22, 26), 'VT_T': T(226, 20, 24),
    'S4N_T': T(294, 24, 24), 'S4H_T': T(360, 21, 25), 'S4T_T': T(420, 18, 23),
    'CH_T': T(408, 23.5, 29) - 322, 'CP_T': T(544, 18, 23) - 322,
    'GH_T': T(98, 20, 24), 'GN_T': T(157, 50, 50), 'GT_T': T(155, 18, 23), 'DL_T': T(477, 60, 60),
    'STG_T': T(286, 20, 24), 'KV_T': T(321, 45, 46), 'KT_T': T(462, 17.5, 22.5),
    'QA_T': T(203, 128, 130), 'TY_T': T(184, 62, 76), 'L12_T': T(604, 15, 19),
}
for k, v in POS.items():
    STYLE = STYLE.replace('§%s§' % k, str(v))

# ---------- الشرائح ----------
S1 = (DEC1 + LOGO + '<p class="logo-t">§LOGO§</p>'
      '<h1 class="big">§BIG§</h1><p class="sub">§SUB§</p>')


def s2_items():
    out = []
    for i, dy in enumerate((0, 124, 256, 392)):
        out.append('<p class="num" style="top:%spx">0%d</p>' % (T(144 + dy, 38, 38), i + 1))
        out.append('<h2 class="h" style="top:%spx">§HH§</h2>' % T(148 + dy, 22, 26))
        out.append('<p class="t" style="top:%spx">§IT§</p>' % T(186 + dy, 19.5, 24))
    for y in (234, 370, 499):
        out.append('<i class="sep" style="top:%dpx"></i>' % y)
    return ''.join(out)


S2 = (TRI + '<img class="photo" src="/templates/freeform/sl-industrial-engineering/assets/warehouse.jpg" alt="§ALT_PHOTO§">'
      + CO + '<h1 class="ttl">§TTL2§</h1>' + s2_items())

VENN = ('<svg class="venn flip" viewBox="0 0 535 295" aria-hidden="true">'
        '<circle cx="147.5" cy="147.5" r="147.5" fill="#0C1C5A"/>'
        '<circle cx="387.5" cy="147.5" r="147.5" fill="#F0B160"/>'
        '<circle cx="387.5" cy="147.5" r="147.5" fill="#BE853F" clip-path="url(#ieVenn)"/></svg>')
S3 = (TRI + CO + '<h1 class="ttl">§TTL3§</h1>' + VENN
      + '<p class="vn" style="inset-inline-start:690px;color:var(--orange)"><bdi dir="ltr">§V1§<span class="sup">%</span></bdi></p>'
      + '<p class="vn" style="inset-inline-start:962px;color:var(--navy)"><bdi dir="ltr">§V2§<span class="sup">%</span></bdi></p>'
      + '<h2 class="vh" style="inset-inline-start:690px">§HH§</h2><h2 class="vh" style="inset-inline-start:959px">§HH§</h2>'
      + '<p class="vt" style="inset-inline-start:690px">§IT§</p><p class="vt" style="inset-inline-start:959px;color:#FFF7EC">§IT§</p>'
      + '<div class="box"></div><p class="stmt">§STMT§</p>'
      + '<h2 class="h" style="inset-inline-start:143px">§HH§</h2><h2 class="h" style="inset-inline-start:400px">§HH§</h2>'
      + '<p class="t" style="inset-inline-start:143px">§DT2§</p><p class="t" style="inset-inline-start:400px">§DT2§</p>'
      + '<svg class="lc" id="lc" viewBox="620 340 580 300" role="img" aria-label="§ALT_LC§"></svg>')

S4 = (TRI + CO + '<h1 class="ttl">§TTL4§</h1>'
      + ''.join('<p class="num" style="inset-inline-start:%dpx">0%d</p><h2 class="h" style="inset-inline-start:%dpx">§HP§</h2><p class="t" style="inset-inline-start:%dpx">§DT3§</p>'
                % (x + 1, i + 1, x, x) for i, x in enumerate((111, 343, 568, 793, 1018)))
      + '<div class="strip"></div>'
      + '<p class="bx" style="inset-inline-start:109px;width:206px;background:var(--navy)">§ITH§</p>'
      + '<p class="bx" style="inset-inline-start:337px;width:428px;background:var(--orange)">§ITH§</p>'
      + '<p class="bx" style="inset-inline-start:786px;width:429px;background:var(--steel)">§ITH§</p>')

CHEV = '<svg viewBox="0 0 257 298" aria-hidden="true"><polygon points="0,74 128.5,36 257,74 257,196 128.5,157 0,196" fill="%s"/></svg>'
S5 = (DEC_TR + TRI + CO + '<h1 class="ttl">§TTL5§</h1>'
      + '<p class="para" style="top:%spx;inset-inline-start:551px;white-space:nowrap">§PARA2§</p>' % T(216, 22.5, 29)
      + ''.join('<div class="card" style="inset-inline-start:%dpx">%s<h3>§HP§</h3><p>§DT3§</p></div>' % (x, CHEV % c)
                for x, c in ((111, '#0C1C5A'), (385, '#EC9D38'), (660, '#9DAFB7'), (935, '#4181A4'))))

S6 = (TRI + CO + '<h1 class="ttl">§TTL6§</h1>'
      + '<div class="gbox"></div><h2 class="gh">§HH§</h2><p class="gn"><bdi dir="ltr">§V3§<span class="sup">%</span></bdi></p><i class="gbar"></i><p class="gt">§DT1§</p>'
      + '<h2 class="h" style="top:%spx">§HP§</h2><p class="t" style="top:%spx">§DT4§</p>' % (T(310, 20, 24), T(370, 18, 23))
      + '<i class="rule"></i>'
      + '<h2 class="h" style="top:%spx">§HP§</h2><p class="t" style="top:%spx">§DT4§</p>' % (T(526, 20, 24), T(586, 18, 23))
      + '<p class="tag" style="inset-inline-start:383px;background:var(--orange)">§HH§</p>'
      + '<p class="tag" style="inset-inline-start:829px;background:var(--navy)">§HH§</p>'
      + '<svg class="bc" id="bc" viewBox="380 340 440 300" role="img" aria-label="§ALT_BC§"></svg>'
      + '<svg class="dn" id="dn" viewBox="0 0 300 300" role="img" aria-label="§ALT_DN§"></svg>'
      + '<p class="dl"><bdi dir="ltr">§V4§<span class="sup">%</span></bdi></p>')

ARROWS = ('<svg class="arr flip" viewBox="300 254 893 76" aria-hidden="true">'
          + ''.join('<polygon points="%d,254 %d,254 %d,292 %d,330 %d,330 %s" fill="url(#ieArr)"/>'
                    % (s, t - 24, t, t - 24, s, ('%d,292' % (s + 22)) if i else '%d,292' % s)
                    for i, (s, t) in enumerate(((300, 512), (490, 740), (718, 966), (945, 1193))))
          + '</svg>')
S7 = (DEC_TR + TRI + CO + '<h1 class="ttl">§TTL7§</h1>' + ARROWS
      + ''.join('<p class="stg" style="inset-inline-start:%dpx">§STG%d§</p>' % (x, i + 1) for i, x in enumerate((322, 545, 769, 999)))
      + ''.join('<p class="task" style="top:%spx">§TASK§</p>' % T(352 + dy, 19, 23) for dy in (0, 76, 151, 226))
      + ''.join('<i class="sep" style="top:%dpx"></i>' % y for y in (413, 483, 558))
      + '<div class="gantt" id="gantt" role="img" aria-label="§ALT_GT§"></div>')

S8 = (DEC_BL + TRI + CO + '<h1 class="ttl">§TTL8§</h1>'
      + '<p class="para" style="top:%spx;inset-inline-start:115px;width:400px">§PARA3§</p>' % T(325, 22.5, 29)
      + '<div class="nbox"></div><i class="vl" style="inset-inline-start:753px"></i><i class="vl" style="inset-inline-start:980px"></i>'
      + '<p class="kv" style="inset-inline-start:564px;color:var(--orange)">§K1§</p>'
      + '<p class="kv" style="inset-inline-start:789px;color:var(--yellow)"><bdi dir="ltr">§K2§<span class="sup">+</span></bdi></p>'
      + '<p class="kt" style="inset-inline-start:566px">§DT3§</p><p class="kt" style="inset-inline-start:789px">§DT3§</p>'
      + ''.join('<p class="n" style="top:%spx">0%d</p><p class="nt" style="top:%spx">§DT5§</p>' % (T(261 + dy, 22, 22), i + 1, T(299 + dy, 17.5, 22.5))
                for i, dy in enumerate((0, 122, 241))))


def s9_rows():
    out = []
    for top, h in ((381, 92), (479, 91), (578, 90)):
        out.append('<div class="cl" style="top:%dpx;height:%dpx"></div><div class="cr" style="top:%dpx;height:%dpx"></div>' % (top, h, top, h))
        out.append('<p class="rt" style="top:%spx;inset-inline-start:110px">§DT1§</p>' % T(top + 22, 18, 23))
        out.append('<h3 class="rh l" style="top:%spx">§HP§</h3><h3 class="rh r" style="top:%spx">§HP§</h3>' % (T(top + 21, 20, 25), T(top + 21, 20, 25)))
        out.append('<p class="rt" style="top:%spx;inset-inline-start:896px">§DT1§</p>' % T(top + 22, 18, 23))
    return ''.join(out)


S9 = (DEC_TR + TRI + CO + '<h1 class="ttl">§TTL9§</h1>'
      + '<p class="para" style="top:%spx;inset-inline-start:551px;white-space:nowrap">§PARA2§</p>' % T(216, 22.5, 29)
      + '<p class="hdr hl">§CH§</p><p class="hdr hr">§RM§</p>' + s9_rows())


def steps10():
    svg = ['<svg class="steps flip" viewBox="0 0 1280 720" aria-hidden="true">']
    out = []
    for i, (dx, dy, col) in enumerate(((0, 0, '#0C1C5A'), (340, -62, '#EC9D38'), (680, -104, '#9DAFB7'))):
        # «بطاقة» رمادية مطوية أعلى كل خطوة تتلاشى إلى الأسفل
        svg.append('<polygon points="%d,%d %d,%d %d,%d %d,%d" fill="url(#ieCard)"/>' % (118 + dx, 437 + dy, 188 + dx, 395 + dy, 375 + dx, 395 + dy, 300 + dx, 437 + dy))
        svg.append('<rect x="%d" y="%d" width="%d" height="40" fill="url(#ieCard)"/>' % (118 + dx, 437 + dy, 182))
        svg.append('<polyline points="%d,%d %d,%d %d,%d %d,%d" fill="none" stroke="%s" stroke-width="3.2"/>'
                   % (111 + dx, 630 + dy, 111 + dx, 425 + dy, 187 + dx, 383 + dy, 337 + dx, 383 + dy, col))
        out.append('<h2 class="h" style="top:%spx;inset-inline-start:%dpx">§HP§</h2>' % (T(452 + dy, 22, 29), 151 + dx))
        out.append('<p class="t" style="top:%spx;inset-inline-start:%dpx">§DT4§</p>' % (T(537 + dy, 18, 23), 151 + dx))
    svg.append('</svg>')
    return ''.join(svg) + ''.join(out)


S10 = DEC10 + TRI + CO + '<h1 class="ttl">§TTL10§</h1>' + steps10()

S11 = (DEC_BL + TRI + CO + '<h1 class="qa">§QA§</h1>'
       + ''.join('<p class="n" style="top:%spx">0%d</p><p class="t" style="top:%spx">§DT1§</p>' % (T(160 + dy, 22, 22), i + 1, T(197 + dy, 18, 23))
                 for i, dy in enumerate((0, 154, 317)))
       + ''.join('<i class="rule" style="top:%dpx;inset-inline-start:779px;width:235px"></i>' % y for y in (277, 436)))

ICONS = {
    'mail': '<svg class="ic" style="top:%dpx" viewBox="0 0 50 54" aria-hidden="true"><path d="M25 1 33 7H43V19L49 23V53H1V23L7 19V7H17Z" fill="none"/>'
            '<path d="M7 7h36v18l-18 12L7 25Z" fill="none" stroke="currentColor" stroke-width="3"/><path d="M1 23 25 6 49 23V53H1Z" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/>'
            '<path d="M2 52 20 35M48 52 30 35" stroke="currentColor" stroke-width="3"/><path d="M15 15h20M15 21h20M15 27h14" stroke="currentColor" stroke-width="3"/></svg>',
    'phone': '<svg class="ic" style="top:%dpx" viewBox="0 0 50 54" aria-hidden="true"><path d="M13 13c-3 2-6 6-4 12 3 9 10 17 19 21 5 2 9 0 11-3l-6-7c-2 2-4 3-6 1-4-3-7-7-9-11-1-2 0-4 2-5Z" fill="currentColor"/>'
             '<path d="M10 9l7 8M35 38l7 8" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>'
             '<path d="M26 18a8 8 0 0 1 7 7M28 11a15 15 0 0 1 12 12M30 4a22 22 0 0 1 17 17" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>',
    'globe': '<svg class="ic" style="top:%dpx" viewBox="0 0 50 54" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="3"><circle cx="24" cy="27" r="21.5"/>'
             '<ellipse cx="24" cy="27" rx="10" ry="21.5"/><path d="M24 5.5v43M2.5 27h43M6 16h36M6 38h36"/></g></svg>',
}
S12 = (DEC12 + TRI + CO + '<h1 class="ty">§TY§<br><span>§CW§</span></h1>'
       + '<p class="para" style="top:%spx;inset-inline-start:115px;white-space:nowrap">§PARA4§</p>' % T(364, 22.5, 29)
       + LOGO + '<p class="logo-t">§LOGO§</p>'
       + ICONS['mail'] % 222 + ICONS['phone'] % 376 + ICONS['globe'] % 534
       + ''.join('<h2 class="lb" style="top:%spx">§%s§</h2><p class="lt" style="top:%spx">§IT§</p>' % (T(230 + dy, 22, 26), k, T(267 + dy, 20, 24))
                 for k, dy in (('EM', 0), ('CT', 155), ('WB', 315)))
       + ''.join('<i class="rule" style="top:%dpx;inset-inline-start:731px;width:197px"></i>' % y for y in (330, 481)))

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

# ---------- الرسوم: خطي (chart-data)، أعمدة مكدّسة (chart-data-2)، حلقة (chart-data-3)، مخطط زمني (chart-data-4) ----------
JSON_BLOCKS = {
    'chart-data': {
        'ar': {'labels': ['السنة 1', 'السنة 2', 'السنة 3', 'السنة 4'], 'max': 6, 'step': 1,
               'series': [{'color': '#0C1C5A', 'values': [4.3, 2.5, 3.5, 4.5]}, {'color': '#EC9D38', 'values': [2.4, 4.4, 1.8, 2.8]}, {'color': '#A2AEBA', 'values': [2, 2, 3, 5]}]},
        'en': {'labels': ['YEAR 1', 'YEAR 2', 'YEAR 3', 'YEAR 4'], 'max': 6, 'step': 1,
               'series': [{'color': '#0C1C5A', 'values': [4.3, 2.5, 3.5, 4.5]}, {'color': '#EC9D38', 'values': [2.4, 4.4, 1.8, 2.8]}, {'color': '#A2AEBA', 'values': [2, 2, 3, 5]}]},
    },
    'chart-data-2': {
        'ar': {'labels': ['العنصر 1', 'العنصر 2', 'العنصر 3'], 'max': 12, 'step': 3,
               'series': [{'color': '#0C1C5A', 'values': [4.3, 2.5, 3.5]}, {'color': '#EC9D38', 'values': [2.4, 4.4, 1.8]}, {'color': '#EED147', 'values': [2, 2, 3]}]},
        'en': {'labels': ['Item 1', 'Item 2', 'Item 3'], 'max': 12, 'step': 3,
               'series': [{'color': '#0C1C5A', 'values': [4.3, 2.5, 3.5]}, {'color': '#EC9D38', 'values': [2.4, 4.4, 1.8]}, {'color': '#EED147', 'values': [2, 2, 3]}]},
    },
    'chart-data-3': {'values': [64, 25, 11], 'colors': ['#0C1C5A', '#EC9D38', '#EED147']},
    'chart-data-4': {'stages': 4, 'tasks': [
        [[0.06, 0.96, '#0C1C5A'], [0.96, 1.29, '#D3D3D3'], [2.48, 3.27, '#0C1C5A'], [3.27, 3.46, '#D3D3D3']],
        [[1.08, 1.98, '#EED147']],
        [[1.08, 3.27, '#EC9D38']],
        [[0.06, 3.72, '#4181A4']]]},
}

EXTRA_SCRIPT = r"""  // الرسوم البيانية: تُرسم من كتل JSON؛ الفئة الأولى في جهة البداية (يمين العربية)
  var NS = 'http://www.w3.org/2000/svg';
  function el(p, tag, at, txt) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); if (txt != null) e.textContent = txt; p.appendChild(e); return e; }
  function data(id) { try { return JSON.parse(document.getElementById(id).textContent); } catch (e) { return null; } }
  // خطي (الشريحة 3): المحور الصادي إلى جهة البداية
  (function () {
    var cd = data('chart-data'), svg = document.getElementById('lc'); if (!cd || !svg) return;
    var X = function (x) { return RTL ? 1820 - x : x; }, y0 = 605, ph = 253, xs = [724, 855.5, 987, 1118];
    var Y = function (v) { return y0 - v / cd.max * ph; };
    for (var v = 0; v <= cd.max; v += cd.step) {
      el(svg, 'line', { x1: X(658), x2: X(1185), y1: Y(v), y2: Y(v), stroke: '#D9D9D9', 'stroke-width': 1 });
      el(svg, 'text', { x: X(645), y: Y(v) + 4, 'text-anchor': RTL ? 'start' : 'end', 'font-size': 12, fill: '#595959' }, String(v));
    }
    cd.labels.forEach(function (l, i) { el(svg, 'text', { x: X(xs[i]), y: 629, 'text-anchor': 'middle', 'font-size': 12, fill: '#595959' }, l); });
    cd.series.forEach(function (s) {
      el(svg, 'polyline', { points: s.values.map(function (v, i) { return X(xs[i]) + ',' + Y(v); }).join(' '), fill: 'none', stroke: s.color, 'stroke-width': 3 });
      s.values.forEach(function (v, i) { el(svg, 'circle', { cx: X(xs[i]), cy: Y(v), r: 7.5, fill: s.color, stroke: s.color === '#A2AEBA' ? '#E4E4B4' : s.color, 'stroke-width': 1.5 }); });
    });
  })();
  // أعمدة مكدّسة (الشريحة 6)
  (function () {
    var cd = data('chart-data-2'), svg = document.getElementById('bc'); if (!cd || !svg) return;
    var X = function (x) { return RTL ? 1200 - x : x; }, y0 = 602, ph = 250, xs = [495, 619, 743], bw = 50;
    var Y = function (v) { return y0 - v / cd.max * ph; };
    for (var v = 0; v <= cd.max; v += cd.step) {
      el(svg, 'line', { x1: X(425), x2: X(805), y1: Y(v), y2: Y(v), stroke: '#D9D9D9', 'stroke-width': 1 });
      el(svg, 'text', { x: X(416), y: Y(v) + 5, 'text-anchor': RTL ? 'start' : 'end', 'font-size': 14, fill: '#595959' }, String(v));
    }
    cd.labels.forEach(function (l, i) {
      var acc = 0;
      cd.series.forEach(function (s) { var v = s.values[i] || 0; el(svg, 'rect', { x: X(xs[i]) - bw / 2, y: Y(acc + v), width: bw, height: v / cd.max * ph, fill: s.color }); acc += v; });
      el(svg, 'text', { x: X(xs[i]), y: 631, 'text-anchor': 'middle', 'font-size': 14, fill: '#595959' }, l);
    });
  })();
  // حلقة (الشريحة 6): تبدأ من الأعلى مع عقارب الساعة (عكسها في العربية)
  (function () {
    var cd = data('chart-data-3'), svg = document.getElementById('dn'); if (!cd || !svg) return;
    var tot = cd.values.reduce(function (a, b) { return a + b; }, 0), a0 = 0, R = 150, r = 91, c = 150;
    function pt(a, rr) { var t = a / tot * 2 * Math.PI; return [c + (RTL ? -1 : 1) * rr * Math.sin(t), c - rr * Math.cos(t)]; }
    cd.values.forEach(function (v, i) {
      var a1 = a0 + v, big = v / tot > .5 ? 1 : 0, sw = RTL ? 0 : 1;
      var p0 = pt(a0, R), p1 = pt(a1, R), q1 = pt(a1, r), q0 = pt(a0, r);
      el(svg, 'path', { d: 'M' + p0 + 'A' + R + ',' + R + ' 0 ' + big + ',' + sw + ' ' + p1 + 'L' + q1 + 'A' + r + ',' + r + ' 0 ' + big + ',' + (1 - sw) + ' ' + q0 + 'Z', fill: cd.colors[i] });
      a0 = a1;
    });
  })();
  // مخطط زمني (الشريحة 7): المواضع بوحدات المراحل وتنعكس بالخصائص المنطقية
  (function () {
    var cd = data('chart-data-4'), box = document.getElementById('gantt'); if (!cd || !box) return;
    var tops = [360, 432, 507, 582];
    cd.tasks.forEach(function (segs, r) {
      segs.forEach(function (s) {
        var i = document.createElement('i');
        i.style.top = tops[r] + 'px'; i.style.insetInlineStart = (s[0] / cd.stages * 100) + '%'; i.style.width = ((s[1] - s[0]) / cd.stages * 100) + '%'; i.style.background = s[2];
        box.appendChild(i);
      });
    });
  })();"""

DT1_EN = 'Insert your desired text here.<br>This is a sample text.'
DT1_AR = 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.'
STR = {
    'en': {
        'CO': 'YOUR COMPANY NAME HERE', 'LOGO': 'YOUR COMPANY<br>LOGO HERE',
        'BIG': 'INDUSTRIAL<br>ENGINEERING', 'SUB': 'PRESENTATION TEMPLATE',
        'TTL2': 'Table of Contents', 'HH': 'Heading Here', 'IT': 'Insert your text here', 'ALT_PHOTO': 'Warehouse loading dock',
        'TTL3': 'Identifying<br>the Challenge', 'V1': '30', 'V2': '15',
        'STMT': '<b>Insert your main problem statement here.</b> This is a sample text.',
        'DT2': 'Insert your desired<br>text here.', 'ALT_LC': 'Line chart of three series over four years',
        'TTL4': 'Project Goals &amp; Objectives', 'HP': 'Heading<br>Placeholder', 'DT3': 'Insert your desired<br>text here. This is a<br>sample text.',
        'ITH': 'Insert text here',
        'TTL5': 'Methodology<br>&amp; Tools', 'PARA2': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'TTL6': 'Data Analysis &amp; Findings', 'V3': '12', 'V4': '23', 'DT1': DT1_EN, 'DT4': 'Insert your desired text<br>here. This is a sample text.',
        'ALT_BC': 'Stacked column chart of three items', 'ALT_DN': 'Doughnut chart',
        'TTL7': 'Implementation Plan', 'STG1': 'Stage 1', 'STG2': 'Stage 2', 'STG3': 'Stage 3', 'STG4': 'Stage 4',
        'TASK': 'Task<br>Placeholder', 'ALT_GT': 'Timeline of four tasks across four stages',
        'TTL8': 'Expected<br>Results &amp; ROI', 'PARA3': 'Insert your desired text here. This is<br>a sample text. A brief statement<br>about your topic.',
        'K1': '$5.2M', 'K2': '1,200', 'DT5': 'Insert your<br>desired text here.',
        'TTL9': 'Challenges &amp;<br>Risk Mitigation', 'CH': 'Challenges', 'RM': 'Risk Mitigation',
        'TTL10': 'Conclusion &amp;<br>Summary',
        'QA': 'Q&amp;A',
        'TY': 'Thank You', 'CW': 'Connect With Us', 'PARA4': 'Insert your desired text here. This is a sample<br>text. A brief statement about your topic.',
        'EM': 'Email', 'CT': 'Contact', 'WB': 'Website',
    },
    'ar': {
        'CO': 'اسم شركتك هنا', 'LOGO': 'ضع شعار<br>شركتك هنا',
        'BIG': 'الهندسة<br>الصناعية', 'SUB': 'قالب عرض تقديمي',
        'TTL2': 'جدول المحتويات', 'HH': 'العنوان هنا', 'IT': 'أدخل النص هنا', 'ALT_PHOTO': 'رصيف تحميل في مستودع',
        'TTL3': 'تحديد<br>التحدي', 'V1': '30', 'V2': '15',
        'STMT': '<b>أدخل بيان المشكلة الرئيسية هنا.</b> هذا نص توضيحي.',
        'DT2': 'أدخل النص المطلوب<br>هنا.', 'ALT_LC': 'رسم خطي لثلاث سلاسل على مدى أربع سنوات',
        'TTL4': 'غايات المشروع وأهدافه', 'HP': 'عنوان<br>نائب', 'DT3': 'أدخل النص المطلوب<br>هنا. هذا نص<br>توضيحي.',
        'ITH': 'أدخل النص هنا',
        'TTL5': 'المنهجية<br>والأدوات', 'PARA2': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'TTL6': 'تحليل البيانات والنتائج', 'V3': '12', 'V4': '23', 'DT1': DT1_AR, 'DT4': 'أدخل النص المطلوب<br>هنا. هذا نص توضيحي.',
        'ALT_BC': 'رسم أعمدة مكدّسة لثلاثة عناصر', 'ALT_DN': 'رسم حلقي',
        'TTL7': 'خطة التنفيذ', 'STG1': 'المرحلة 1', 'STG2': 'المرحلة 2', 'STG3': 'المرحلة 3', 'STG4': 'المرحلة 4',
        'TASK': 'مهمة<br>نائبة', 'ALT_GT': 'مخطط زمني لأربع مهام عبر أربع مراحل',
        'TTL8': 'النتائج المتوقعة<br>وعائد الاستثمار', 'PARA3': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'K1': '<bdi dir="ltr">$5.2M</bdi>', 'K2': '1,200', 'DT5': 'أدخل النص<br>المطلوب هنا.',
        'TTL9': 'التحديات<br>وتخفيف المخاطر', 'CH': 'التحديات', 'RM': 'تخفيف المخاطر',
        'TTL10': 'الخاتمة<br>والملخص',
        'QA': 'أسئلة وأجوبة',
        'TY': 'شكرًا لكم', 'CW': 'تواصل معنا', 'PARA4': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'EM': 'البريد الإلكتروني', 'CT': 'الهاتف', 'WB': 'الموقع الإلكتروني',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'ops', 'icon': '🏭',
    'name': 'الهندسة الصناعية', 'nameEn': 'Industrial Engineering',
    'description': 'اثنتا عشرة شريحة لمشروع هندسي: التحدي والغايات والمنهجية وتحليل البيانات وخطة التنفيذ والعائد والمخاطر',
    'descriptionEn': 'Twelve slides for an engineering project: challenge, goals, methodology, data, plan, ROI and risks',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'تحديد التحدي', 'titleEn': 'Identifying the Challenge', 'needsData': True},
        {'title': 'غايات المشروع وأهدافه', 'titleEn': 'Project Goals & Objectives'},
        {'title': 'المنهجية والأدوات', 'titleEn': 'Methodology & Tools'},
        {'title': 'تحليل البيانات والنتائج', 'titleEn': 'Data Analysis & Findings', 'needsData': True},
        {'title': 'خطة التنفيذ', 'titleEn': 'Implementation Plan', 'needsData': True},
        {'title': 'النتائج المتوقعة وعائد الاستثمار', 'titleEn': 'Expected Results & ROI', 'needsData': True},
        {'title': 'التحديات وتخفيف المخاطر', 'titleEn': 'Challenges & Risk Mitigation'},
        {'title': 'الخاتمة والملخص', 'titleEn': 'Conclusion & Summary'},
        {'title': 'أسئلة وأجوبة', 'titleEn': 'Q&A'},
        {'title': 'شكرًا وتواصل معنا', 'titleEn': 'Thank You'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والزخارف المائلة وغيّر النصوص والأرقام فقط؛ أرقام الرسم الخطي في chart-data والأعمدة المكدّسة في chart-data-2 والحلقة في chart-data-3 والمخطط الزمني في chart-data-4.',
}
