# -*- coding: utf-8 -*-
# نموذج «إطار التخطيط الضريبي للشركات»: أربع عشرة شريحة بهوية كحلية/زرقاء/خضراء وأشرطة مائلة (34°) مدوّرة الأطراف.
import math

KEY = 'sl-corporate-tax-planning'
TITLE = {'ar': 'إطار التخطيط الضريبي للشركات', 'en': 'Corporate Tax Planning Framework'}
COMMENT = 'نموذج «إطار التخطيط الضريبي للشركات»: غلاف متدرّج، جدول أعمال، نظرة تنفيذية بمؤشرات، إطار التخطيط (مخطط صناديق)، المشهد الضريبي، تحليل الموقف، الخصومات والأرصدة، الاعتبارات الدولية، تسعير التحويل، تقويم الامتثال، فرص التحسين، خطة العمل، الأسئلة، والختام. الزخارف أشرطة SVG مائلة خلف المحتوى وتنعكس في العربية.'
VARS = '--ink: #111111; --ink-2: #2A2A2A; --navy: #12256A; --blue: #2554EA; --blue-t: #2D57D9; --green: #44D58A; --sky: #75D4FF; --teal: #6BB9C5; --teal-l: #B4DBE2; --gray: #D5D5D5; --line: #DDE0E6; --accent: #2554EA; --bg: #FFFFFF;'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

# ---------- الأشرطة المائلة: مستطيل مدوّر الزوايا مدوَّر 34° ----------
A = math.radians(34)
CA, SA = math.cos(A), math.sin(A)
_DEFS = []


def grad(c1, c2, o1=1, o2=1, x2=0, y2=1):
    """تدرّج خطي في إحداثيات الشكل المحلية (افتراضيًا عبر عرض الشريط: الحافة العليا ← السفلى)."""
    gid = 'g%d' % (len(_DEFS) + 1)
    _DEFS.append('<linearGradient id="%s" x1="0" y1="0" x2="%s" y2="%s"><stop offset="0" stop-color="%s" stop-opacity="%s"/><stop offset="1" stop-color="%s" stop-opacity="%s"/></linearGradient>' % (gid, x2, y2, c1, o1, c2, o2))
    return 'url(#%s)' % gid


def rr(tl, L, W, r=(0, 0, 0, 0), fill='#000'):
    """شريط: tl = الزاوية البعيدة العليا على الشاشة، L الطول باتجاه 34° للأسفل يمينًا، W العرض. r = (بعيدة عليا، قريبة عليا، قريبة سفلى، بعيدة سفلى)."""
    a, b, c, d = r
    p = 'M%g 0H%g' % (a, L - b)
    if b: p += 'A%g %g 0 0 1 %g %g' % (b, b, L, b)
    p += 'V%g' % (W - c)
    if c: p += 'A%g %g 0 0 1 %g %g' % (c, c, L - c, W)
    p += 'H%g' % d
    if d: p += 'A%g %g 0 0 1 0 %g' % (d, d, W - d)
    p += 'V%g' % a
    if a: p += 'A%g %g 0 0 1 %g 0' % (a, a, a)
    return '<path transform="translate(%.1f %.1f) rotate(34)" d="%sZ" fill="%s"/>' % (tl[0], tl[1], p, fill)


def from_tr(tr, L):  # الزاوية القريبة العليا ← البعيدة العليا
    return (tr[0] - L * CA, tr[1] - L * SA)


def from_bl(bl, W):  # الزاوية البعيدة السفلى ← البعيدة العليا
    return (bl[0] + W * SA, bl[1] - W * CA)


def from_br(br, L, W):  # الزاوية القريبة السفلى ← البعيدة العليا
    return (br[0] - L * CA + W * SA, br[1] - L * SA - W * CA)


def dec(*parts, cls='dec'):
    return '<svg class="%s" viewBox="0 0 1280 720" aria-hidden="true">' % cls + ''.join(parts) + '</svg>'


NAVY, BLUE, GREEN = '#12256A', '#2554EA', '#44D58A'
CORNER = '<svg class="crn" viewBox="0 0 120 80" aria-hidden="true"><polygon points="0,3 116,81 0,81" fill="#44D58A"/><polygon points="0,34 70,81 0,81" fill="#12256A"/></svg>'

# الأشكال المتكررة: الشريط الأخضر (الغلاف والأسئلة) والشريطان السفليان
GREEN_TOP = rr(from_tr((855, 231), 700), 700, 136, (0, 12, 57, 0), GREEN)


def bottom_pair(right_fill):
    return (rr(from_bl((1025, 630), 168), 520, 168, (100, 0, 0, 0), right_fill)
            + rr((751, 445), 331, 420, (162, 0, 0, 0), grad('#0F2462', '#2554EA')))


ICON = {
    'minus': '<svg viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="15" fill="currentColor"/><path d="M9 15h12" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>',
    'plus': '<svg viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="15" fill="currentColor"/><path d="M9 15h12M15 9v12" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>',
    'chev': '<svg viewBox="0 0 26 26" aria-hidden="true"><circle cx="13" cy="13" r="11.6" fill="#fff" stroke="currentColor" stroke-width="1.6"/><path d="M11 8.5l4.5 4.5-4.5 4.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'arrow': '<svg viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="9.6" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M6.5 11h8.5M11.5 7.2l3.8 3.8-3.8 3.8" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'mail': '<svg viewBox="0 0 34 34" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M2 14L17 3l15 11v18H2z"/><path d="M2 14l15 10 15-10"/><path d="M8 18V8h18v10" /><path d="M12 11.5h10M12 15h10" stroke-linecap="round"/></svg>',
    'phone': '<svg viewBox="0 0 34 34" aria-hidden="true" fill="currentColor"><path d="M9.5 3.5l4 6.2c.4.7.3 1.5-.3 2l-2.4 2c1.6 3.6 4.1 6.3 7.6 8.1l2.1-2.3c.5-.6 1.4-.7 2-.3l6.2 3.9c.7.4.9 1.3.5 2l-2.3 3.6c-.6 1-1.9 1.5-3 1.1C14.5 28.7 6.1 20.4 3.1 10.8c-.3-1.1.1-2.3 1.1-3l3.4-2.5c.6-.5 1.5-.4 1.9.2z"/><path d="M19.5 9.5a6.5 6.5 0 0 1 5 5M20 4.5a11 11 0 0 1 9.5 9.5M19 14a2.3 2.3 0 0 1 1.5 1.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    'globe': '<svg viewBox="0 0 34 34" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="17" cy="17" r="15"/><ellipse cx="17" cy="17" rx="6.5" ry="15"/><path d="M2 17h30M4.5 9h25M4.5 25h25"/></svg>',
}
LOGO = '<svg class="lg" viewBox="0 0 54 58" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M7 7.5C18 2.5 37 0.5 47 4.5c5 9 5.5 33 2.5 44.5C39 54.5 18 57.5 6 52.5 1 42 0.5 18 7 7.5zM15.5 16c7.5-3 19-4 24.5-1.5 2.5 6 2.8 18 1.2 25-6.5 3-18.5 4.5-25.5 1.8-2.5-6.5-2.5-18 -0.2-25.3z"/></svg>'

STYLE = """  /* عناصر مشتركة */
  .dec, .crn, .lines { position: absolute; pointer-events: none; }
  .dec { inset: 0; width: 1280px; height: 720px; }
  .crn { bottom: 0; inset-inline-start: 0; width: 120px; height: 80px; }
  html[dir="rtl"] .dec, html[dir="rtl"] .crn, html[dir="rtl"] .lines { transform: scaleX(-1); }
  .co { position: absolute; top: 73px; inset-inline-start: 42px; margin: 0; font-size: 17.5px; line-height: 1; letter-spacing: 4.5px; color: #1A1A1A; white-space: nowrap; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 19px; top: 71px; }
  .ttl { position: absolute; top: 113px; inset-inline-start: 35px; margin: 0; font-size: 44px; line-height: 1; color: var(--navy); display: flex; gap: .26em; white-space: nowrap; }
  .ttl b { font-weight: 700; } .ttl span { font-weight: 400; }
  html[lang="ar"] .ttl { top: 106px; font-size: 42px; line-height: 1.3; } html[lang="ar"] .ttl span { order: -1; font-weight: 400; } html[lang="ar"] .ttl b { font-weight: 800; }
  .sub { position: absolute; top: 185px; inset-inline-start: 37px; margin: 0; font-size: 22.4px; line-height: 29px; color: var(--ink); }
  html[lang="ar"] .sub { line-height: 32px; top: 180px; }
  .lg { display: block; }
  bdi { unicode-bidi: isolate; }
  /* تكبير طفيف للنصوص الصغيرة في العربية (خط تجوال أصغر بصريًا من اللاتيني بالحجم نفسه) */
  html[lang="ar"] .ob, html[lang="ar"] .tp .d, html[lang="ar"] .tp li, html[lang="ar"] .op .li, html[lang="ar"] .op .ft,
  html[lang="ar"] .ph .d, html[lang="ar"] .ph li, html[lang="ar"] .cal p, html[lang="ar"] .s10 .bl, html[lang="ar"] .sx p { font-size: 16px; }
  html[lang="ar"] .dr .it, html[lang="ar"] .dh p, html[lang="ar"] .ls .row span, html[lang="ar"] .pc p, html[lang="ar"] .ic8 p, html[lang="ar"] .st3 p:not(.v) { font-size: 18.5px; }
  html[lang="ar"] .bx, html[lang="ar"] .s4 .main p { font-size: 19px; }
  /* 1 — الغلاف */
  .frame.s1 { background: linear-gradient(180deg, #12256A 0%, #1C3BB0 55%, #2554EA 100%); color: #fff; }
  .s1 .logo { position: absolute; top: 82px; inset-inline-start: 40px; display: flex; align-items: center; gap: 25px; color: #fff; }
  .s1 .logo .lg { width: 53px; height: 57px; }
  .logo p { margin: 0; font-size: 18px; line-height: 23px; letter-spacing: 3.3px; }
  html[lang="ar"] .logo p { letter-spacing: 0; font-size: 18px; line-height: 25px; }
  .s1 h1 { position: absolute; top: 267px; inset-inline-start: 38px; margin: 0; font-size: 63px; line-height: 77px; font-weight: 400; white-space: nowrap; }
  .s1 h1 b { display: block; font-weight: 700; }
  html[lang="ar"] .s1 h1 { font-size: 64px; line-height: 82px; top: 258px; } html[lang="ar"] .s1 h1 b { font-weight: 800; }
  .s1 .tag { position: absolute; top: 440px; inset-inline-start: 42px; margin: 0; font-size: 28px; line-height: 1; letter-spacing: 4.2px; color: var(--green); white-space: nowrap; }
  html[lang="ar"] .s1 .tag { letter-spacing: 0; font-size: 30px; top: 436px; }
  .s1 .bar { position: absolute; top: 526px; inset-inline-start: 41px; width: 363px; height: 7px; border-radius: 4px; background: #fff; }
  .s1 .txt { position: absolute; top: 577px; inset-inline-start: 43px; margin: 0; font-size: 22.4px; line-height: 29px; }
  html[lang="ar"] .s1 .txt { line-height: 32px; top: 572px; }
  /* 2 — جدول الأعمال */
  .ag { position: absolute; width: 251px; border-bottom: 1px solid #555; height: 141px; }
  .ag .n { margin: 0; font-size: 35px; line-height: 1; font-weight: 300; color: var(--blue-t); position: absolute; top: -6px; inset-inline-start: 4px; }
  .ag h3 { margin: 0; position: absolute; top: 56px; inset-inline-start: 3px; font-size: 22px; line-height: 29px; font-weight: 700; color: #000; }
  html[lang="ar"] .ag h3 { font-weight: 800; line-height: 31px; }
  /* 3 — نظرة تنفيذية */
  .s3 .card { position: absolute; top: 256px; inset-inline-start: 35px; width: 1210px; height: 394px; background: #fff; border-radius: 32px; box-shadow: 0 6px 22px rgb(0 0 0 / .16); }
  .kp { position: absolute; }
  .kp .v { margin: 0; font-size: 46px; line-height: 1; font-weight: 300; color: var(--blue-t); white-space: nowrap; }
  .kp h3 { margin: 18px 0 0; font-size: 20px; line-height: 25px; font-weight: 700; color: #000; }
  .kp p { margin: 37px 0 0; font-size: 20px; line-height: 25px; color: var(--ink); }
  html[lang="ar"] .kp h3 { font-weight: 800; line-height: 28px; } html[lang="ar"] .kp p:not(.v) { line-height: 28px; }
  .s3 .vl { position: absolute; top: 347px; inset-inline-start: 375px; width: 1px; height: 233px; background: #444; }
  .s3 .hl { position: absolute; top: 466px; inset-inline-start: 784px; width: 427px; height: 1px; background: var(--navy); }
  .st3 { position: absolute; inset-inline-start: 787px; display: flex; align-items: flex-start; }
  .st3 .v { margin: 0; width: 160px; font-size: 46px; line-height: 1; font-weight: 300; color: var(--blue-t); white-space: nowrap; }
  .st3 p { margin: 2px 0 0; font-size: 17.5px; line-height: 23px; color: var(--ink); width: 265px; }
  /* 4 — إطار التخطيط */
  .s4 .main { position: absolute; top: 286px; inset-inline-start: 45px; width: 223px; height: 256px; border-radius: 22px; border: 3px solid #fff; background: linear-gradient(225deg, #2554EA 0%, #1E43C0 45%, #12276A 100%); box-shadow: 0 10px 22px rgb(0 0 0 / .28); color: #fff; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; padding: 0 5px; gap: 23px; }
  html[dir="rtl"] .s4 .main { background: linear-gradient(135deg, #2554EA 0%, #1E43C0 45%, #12276A 100%); }
  .s4 .main h3 { margin: 0; font-size: 20px; line-height: 25px; font-weight: 700; }
  .s4 .main p { margin: 0; font-size: 18.8px; line-height: 23px; }
  .s4 .lines { inset: 0; width: 1280px; height: 720px; }
  .bx { position: absolute; width: 204px; height: 106px; border-radius: 16px; display: grid; place-items: center; text-align: center; color: #fff; font-size: 18.5px; line-height: 23px; padding: 0 18px; }
  .ob { position: absolute; width: 303px; height: 61px; border-radius: 12px; border: 1.3px solid var(--navy); background: #fff; display: grid; place-items: center; text-align: center; font-size: 15px; color: #111; }
  .ob.b { border-color: var(--blue); } .ob.g { border-color: var(--green); }
  /* 5 — المشهد الضريبي */
  .ls { position: absolute; top: 210px; width: 485px; height: 446px; }
  .ls .bk { position: absolute; top: 18px; inset-inline-start: -17px; width: 484px; height: 428px; border-radius: 38px; background: var(--navy); }
  .ls .fr { position: absolute; inset-inline-start: 0; top: 0; width: 484px; height: 430px; border-radius: 36px; border: 2.5px solid var(--navy); background: #fff; }
  .ls h3 { position: absolute; top: -13px; inset-inline-start: 36px; margin: 0; padding: 0 27px 0 10px; background: #fff; font-size: 23px; line-height: 28px; font-weight: 700; color: var(--navy); white-space: nowrap; }
  html[dir="rtl"] .ls h3 { padding: 0 10px 0 27px; }
  .ls .in { position: absolute; top: 37px; inset-inline-start: 43px; margin: 0; font-size: 20px; line-height: 25px; color: var(--ink); }
  .ls .hr { position: absolute; top: 119px; inset-inline-start: 38px; width: 423px; height: 1px; background: var(--navy); }
  .ls .row { position: absolute; inset-inline-start: 30px; width: 431px; height: 87px; display: flex; align-items: center; border-bottom: 1px solid #DCDCDC; }
  .ls .row:last-of-type { border-bottom: 0; }
  .ls .row b { width: 154px; padding-inline-start: 10px; font-size: 18px; line-height: 23px; font-weight: 700; color: #000; }
  .ls .row span { flex: 1; font-size: 18px; line-height: 23px; color: var(--ink); }
  html[lang="ar"] .ls .row b, html[lang="ar"] .ls .row span { line-height: 26px; } html[lang="ar"] .ls .row b { font-weight: 800; }
  .ls.b .in { inset-inline-start: 50px; } .ls.b .bk { background: var(--blue); inset-inline-start: -16px; } .ls.b .fr { border-color: var(--blue); } .ls.b h3 { color: var(--blue); } .ls.b .hr { background: var(--blue); }
  /* 6 — تحليل الموقف */
  .s6 .sub { width: 320px; }
  .sx { position: absolute; inset-inline-start: 35px; width: 303px; height: 98px; display: flex; align-items: center; }
  .sx + .sx { border-top: 1px solid var(--navy); }
  .sx .v { width: 131px; font-size: 34px; font-weight: 300; color: var(--navy); white-space: nowrap; padding-inline-start: 2px; }
  .sx .v small { font-size: 24px; }
  .sx .v { position: relative; top: -9px; } .sx p { position: relative; top: -5px; }
  .sx p { margin: 0; font-size: 15px; line-height: 19.5px; color: var(--ink); }
  .pc { position: absolute; width: 410px; height: 235px; }
  .pc .bk { position: absolute; width: 392px; height: 219px; border-radius: 26px; }
  .pc .fr { position: absolute; width: 394px; height: 219px; border-radius: 24px; border: 2px solid; background: #fff; overflow: hidden; }
  .pc .tab { position: absolute; width: 69px; height: 69px; }
  .pc h3 { position: absolute; top: 37px; margin: 0; font-size: 20px; line-height: 25px; font-weight: 700; color: #000; }
  .pc p { position: absolute; top: 118px; margin: 0; font-size: 18px; line-height: 23px; color: var(--ink); }
  html[lang="ar"] .pc h3 { font-weight: 800; line-height: 28px; } html[lang="ar"] .pc p { line-height: 26px; }
  .pc.st h3, .pc.st p { inset-inline-start: 27px; } .pc.en h3, .pc.en p { inset-inline-end: 35px; text-align: end; }
  .pc.d h3 { top: 40px; } .pc.d p { top: 123px; } .sx.l .v { top: -3px; }
  .pc.t .bk { top: 0; } .pc.t .fr { top: 17px; } .pc.d .bk { top: 16px; } .pc.d .fr { top: 0; }
  .pc.st .bk { inset-inline-start: 0; } .pc.st .fr { inset-inline-start: 15px; } .pc.en .bk { inset-inline-start: 15px; } .pc.en .fr { inset-inline-start: 0; }
  .pc.t .tab { bottom: -2px; } .pc.d .tab { top: -2px; }
  .pc.st .tab { inset-inline-end: -2px; } .pc.en .tab { inset-inline-start: -2px; }
  .pc.st.t .tab { border-start-start-radius: 24px; } .pc.en.t .tab { border-start-end-radius: 24px; }
  .pc.st.d .tab { border-end-start-radius: 24px; } .pc.en.d .tab { border-end-end-radius: 24px; }
  .pc.c1 .bk, .pc.c1 .tab { background: var(--navy); } .pc.c1 .fr { border-color: var(--navy); }
  .pc.c2 .bk, .pc.c2 .tab { background: var(--blue); } .pc.c2 .fr { border-color: var(--blue); }
  .pc.c3 .bk, .pc.c3 .tab { background: var(--sky); } .pc.c3 .fr { border-color: var(--sky); }
  .pc.c4 .bk, .pc.c4 .tab { background: var(--teal-l); } .pc.c4 .fr { border-color: var(--teal-l); }
  /* 7 — الخصومات والأرصدة */
  .dh { position: absolute; top: 215px; height: 66px; display: flex; align-items: center; border-bottom: 1px solid var(--gray); }
  .dh b { height: 66px; display: flex; align-items: center; padding-inline-start: 11px; font-size: 18px; font-weight: 700; color: #000; background: var(--gray); }
  html[lang="ar"] .dh b { font-weight: 800; font-size: 19px; }
  .dh.g b { background: var(--green); }
  .dh p { margin: 0; padding-inline-start: 9px; font-size: 18px; line-height: 23px; color: var(--ink); }
  .dr { position: absolute; inset-inline-start: 37px; width: 1133px; height: 75px; border-bottom: 1px solid var(--gray); }
  .dr:last-child { border-bottom: 0; }
  .dr .it { position: absolute; top: 0; bottom: 0; display: flex; align-items: center; font-size: 17.6px; color: var(--ink); }
  .dr .it svg { width: 30px; height: 30px; flex: none; margin-inline-end: 34px; }
  .dr .m { inset-inline-start: 3px; color: #D6D6D6; } .dr .p { inset-inline-start: 609px; color: var(--green); } .dr .p svg { margin-inline-end: 42px; }
  .dr .it span { color: var(--ink); }
  /* 8 — الاعتبارات الدولية */
  .s8 .rail { position: absolute; inset-inline-start: 0; width: 1280px; height: 3px; background: var(--navy); }
  .s8 .rail.b { background: var(--blue-t); }
  .ic8 { position: absolute; width: 342px; }
  .ic8 .bx8 { height: 92px; border: 3px solid var(--navy); border-radius: 18px; background: #fff; display: grid; place-items: center; font-size: 20px; font-weight: 700; color: var(--navy); position: relative; }
  html[lang="ar"] .ic8 .bx8 { font-weight: 800; }
  .ic8 .n { position: absolute; top: -17px; inset-inline-start: 25px; padding: 0 8px; background: #fff; font-size: 24px; line-height: 30px; font-weight: 300; color: var(--blue-t); }
  .ic8 p { margin: 25px auto 0; width: 320px; text-align: center; font-size: 17.5px; line-height: 23px; color: var(--ink); }
  .ic8.b .bx8 { border-color: var(--blue-t); color: var(--blue-t); } .ic8.b .n { color: var(--navy); }
  /* 9 — تسعير التحويل */
  .tp { position: absolute; top: 259px; width: 289px; height: 300px; border-radius: 32px 32px 0 0; text-align: center; }
  .tp h3 { margin: 45px 0 0; font-size: 20px; line-height: 25px; font-weight: 700; color: #000; }
  html[lang="ar"] .tp h3 { font-weight: 800; }
  .tp .d { margin: 25px auto 0; width: 260px; font-size: 15px; line-height: 19px; color: var(--ink); }
  .tp ul { list-style: none; margin: 35px 0 0; padding: 0 4px; }
  .tp li { height: 45px; display: grid; place-items: center; font-size: 15px; color: var(--ink); border-bottom: 1px solid #E2E5EC; }
  .tp li:last-child { border-bottom: 0; }
  .tp.c1 { background: linear-gradient(180deg, #BBC8F3 0%, #C8D2F5 30%, #EFF2FC 70%, #FFFFFF 100%); }
  .tp.c2 { background: linear-gradient(180deg, #A7B9F6 0%, #B9C7F7 30%, #EEF1FD 70%, #FFFFFF 100%); }
  .tp.c3 { background: linear-gradient(180deg, #B4EED1 0%, #C6F1DB 30%, #EFFBF4 70%, #FFFFFF 100%); }
  .tp.c4 { background: linear-gradient(180deg, #C8EEFF 0%, #D5F2FF 30%, #F1FAFF 70%, #FFFFFF 100%); }
  /* 10 — تقويم الامتثال */
  .cal { position: absolute; display: flex; gap: 23px; }
  .cal .dt { flex: none; width: 106px; height: 106px; border-radius: 19px; padding: 7px; }
  .cal .dt div { width: 100%; height: 100%; border-radius: 13px; background: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center; }
  .cal .dt span { font-size: 18px; line-height: 22px; font-weight: 300; color: #8A8A8A; }
  html[lang="ar"] .cal .dt span { font-size: 16px; font-weight: 400; }
  .cal .dt b { font-size: 25px; line-height: 30px; font-weight: 400; }
  .cal h3 { margin: 25px 0 0; width: 160px; font-size: 20px; line-height: 25px; font-weight: 700; color: #000; }
  html[lang="ar"] .cal h3 { font-weight: 800; line-height: 28px; }
  .cal p { margin: 32px 0 0; width: 150px; font-size: 15px; line-height: 19px; color: var(--ink); }
  .cal.c1 .dt { background: linear-gradient(180deg, #2554EA, #8AA6F5); } .cal.c1 b { color: var(--blue-t); }
  .cal.c2 .dt { background: linear-gradient(180deg, #44D58A, #A9EBC8); } .cal.c2 b { color: var(--green); }
  .cal.c3 .dt { background: linear-gradient(180deg, #B4DBE2, #D3EBEF); } .cal.c3 b { color: #9FCBD4; } .cal.c3 h3 { margin-top: 14px; } .cal.c3 p { margin-top: 23px; }
  .cal.c4 .dt { background: linear-gradient(180deg, #12256A, #3D5FD8); } .cal.c4 b { color: var(--navy); }
  .cal.c5 .dt { background: linear-gradient(180deg, #75D4FF, #BCEBFF); } .cal.c5 b { color: var(--sky); }
  .s10 .nb { position: absolute; top: 402px; inset-inline-start: 655px; width: 625px; height: 260px; background: var(--navy); border-start-start-radius: 30px; border-end-start-radius: 30px; color: #fff; }
  .s10 .nb > p { position: absolute; top: 53px; inset-inline-start: 40px; margin: 0; font-size: 20px; line-height: 25px; }
  .s10 .bl { position: absolute; top: 138px; display: flex; gap: 14px; font-size: 14.6px; line-height: 19px; width: 240px; }
  .s10 .bl svg { flex: none; width: 21px; height: 21px; color: var(--green); margin-top: 1px; }
  html[lang="ar"] .s10 .nb > p { line-height: 29px; top: 49px; } html[lang="ar"] .s10 .bl { line-height: 22px; }
  /* 11 — فرص التحسين */
  .s11 .band { position: absolute; top: 502px; inset-inline-start: 0; width: 1280px; height: 160px; background: linear-gradient(90deg, #2554EA 0%, #1A3BB0 55%, #101C4C 100%); }
  html[dir="rtl"] .s11 .band { background: linear-gradient(270deg, #2554EA 0%, #1A3BB0 55%, #101C4C 100%); }
  .op { position: absolute; top: 182px; width: 261px; }
  .op .hd { height: 75px; border-radius: 12px 12px 0 0; padding: 10px 17px 0; color: #fff; font-size: 20px; line-height: 25px; font-weight: 700; }
  html[lang="ar"] .op .hd { font-weight: 800; line-height: 27px; padding-top: 9px; }
  .op .bd { height: 245px; background: linear-gradient(180deg, #F2F2F2, #FFFFFF); border-inline-start: 1.5px solid; padding-top: 26px; }
  .op .li { position: relative; height: 70px; }
  .op .li + .li + .li { margin-top: 6px; }
  .op .li { padding-inline-start: 32px; font-size: 14.8px; line-height: 19px; color: var(--ink); }
  .op .li svg { position: absolute; top: 0; inset-inline-start: -13.5px; width: 25px; height: 25px; }
  html[dir="rtl"] .op .li svg { transform: scaleX(-1); }
  .op .dot { position: absolute; top: 304px; inset-inline-start: -16px; width: 32px; height: 32px; border-radius: 50%; background: #fff; display: grid; place-items: center; }
  .op .dot i { width: 16px; height: 16px; border-radius: 50%; }
  .op .pill { position: absolute; top: 345px; inset-inline-start: -2px; width: 263px; height: 42px; border-radius: 21px; background: #fff; display: grid; place-items: center; font-size: 18px; font-weight: 700; letter-spacing: 4.6px; color: #111; }
  html[lang="ar"] .op .pill { letter-spacing: 0; font-size: 19px; font-weight: 800; }
  .op .ft { position: absolute; top: 414px; inset-inline-start: 0; width: 261px; margin: 0; text-align: center; font-size: 14.6px; line-height: 19px; color: #fff; }
  .op.c1 .hd, .op.c1 .dot i { background: var(--navy); } .op.c1 .bd { border-color: var(--navy); } .op.c1 .li { --c: var(--navy); }
  .op.c2 .hd, .op.c2 .dot i { background: var(--blue); } .op.c2 .bd { border-color: var(--blue); }
  .op.c3 .hd, .op.c3 .dot i { background: var(--green); } .op.c3 .bd { border-color: var(--green); }
  .op.c4 .hd, .op.c4 .dot i { background: var(--teal); } .op.c4 .bd { border-color: #A9D4DB; }
  .op.c1 .li svg { color: var(--navy); } .op.c2 .li svg { color: var(--blue); } .op.c3 .li svg { color: var(--green); } .op.c4 .li svg { color: var(--teal); }
  /* 12 — خطة العمل */
  .s12 .rail { position: absolute; top: 333px; inset-inline-start: 0; width: 1280px; height: 14px; background: var(--navy); }
  .ph { position: absolute; top: 276px; width: 280px; text-align: center; }
  .ph .lb { margin: 0; font-size: 18px; line-height: 22px; letter-spacing: 5.4px; color: #111; }
  html[lang="ar"] .ph .lb { letter-spacing: 0; font-size: 19px; }
  .ph .gap { position: absolute; top: 34px; inset-inline-start: 110px; width: 60px; height: 60px; border-radius: 50%; background: #fff; display: grid; place-items: center; }
  .ph .gap i { width: 31px; height: 31px; border-radius: 50%; }
  .ph h3 { margin: 79px 0 0; font-size: 20px; line-height: 26px; font-weight: 700; color: #000; }
  html[lang="ar"] .ph h3 { font-weight: 800; }
  .ph .d { margin: 27px auto 0; font-size: 15px; line-height: 19px; color: var(--ink); }
  .ph ul { list-style: none; margin: 34px 0 0; padding: 0; }
  .ph li { height: 45px; display: grid; place-items: center; font-size: 15px; color: var(--ink); border-bottom: 1px solid #DDDDDD; }
  .ph li:last-child { border-bottom: 0; }
  /* 13 — الأسئلة */
  .s13 .qa { position: absolute; top: 216px; inset-inline-start: 32px; margin: 0; font-size: 156px; line-height: 1.2; font-weight: 700; color: var(--navy); white-space: nowrap; }
  html[lang="ar"] .s13 .qa { font-size: 140px; font-weight: 800; top: 205px; }
  .s13 .q { position: absolute; top: 446px; inset-inline-start: 38px; margin: 0; font-size: 36px; line-height: 1; font-weight: 700; color: var(--green); white-space: nowrap; }
  html[lang="ar"] .s13 .q { font-weight: 800; top: 440px; }
  .s13 .txt { position: absolute; top: 510px; inset-inline-start: 38px; margin: 0; font-size: 22px; line-height: 29px; color: var(--ink); }
  html[lang="ar"] .s13 .txt { line-height: 32px; top: 506px; }
  .s13 .logo { position: absolute; top: 363px; inset-inline-start: 838px; width: 200px; text-align: center; color: var(--navy); }
  .s13 .logo .lg { width: 53px; height: 57px; margin: 0 auto 33px; }
  .s13 .logo p { color: #1A1A1A; }
  /* 14 — الختام */
  .frame.s14 { background: linear-gradient(35deg, #2554EC 0%, #1F46CC 40%, #1A3BA8 65%, #142B7A 100%); color: #fff; }
  html[dir="rtl"] .frame.s14 { background: linear-gradient(-35deg, #2554EC 0%, #1F46CC 40%, #1A3BA8 65%, #142B7A 100%); }
  .s14 .co { color: #fff; }
  .s14 h1 { position: absolute; top: 114px; inset-inline-start: 35px; margin: 0; font-size: 55px; line-height: 71px; font-weight: 700; white-space: nowrap; }
  .s14 h1 span { display: block; font-weight: 400; color: var(--green); font-size: 56px; }
  html[lang="ar"] .s14 h1 { font-weight: 800; line-height: 76px; top: 104px; }
  .ct { position: absolute; inset-inline-start: 37px; width: 513px; height: 128px; }
  .ct + .ct { border-top: 1px solid rgb(255 255 255 / .85); }
  .ct svg { position: absolute; top: 37px; inset-inline-start: 1px; width: 37px; height: 37px; color: #fff; }
  .ct h3 { position: absolute; top: 29px; inset-inline-start: 90px; margin: 0; font-size: 20px; line-height: 26px; font-weight: 700; }
  html[lang="ar"] .ct h3 { font-weight: 800; }
  .ct p { position: absolute; top: 62px; inset-inline-start: 90px; margin: 0; font-size: 18px; line-height: 24px; }
  .s14 .logo { position: absolute; top: 358px; inset-inline-start: 958px; display: flex; align-items: center; gap: 24px; color: #fff; }
  .s14 .logo .lg { width: 53px; height: 57px; }"""

# ---------- الشرائح ----------
S = []

# 1 — الغلاف
S.append(dec(rr(from_br((918, 121), 700, 200), 700, 200, (0, 0, 60, 0), '#FFFFFF'),
             rr((928, 104), 700, 340, (100, 0, 0, 0), grad('#0F2160', '#2554EA', .9, 0)),
             GREEN_TOP,
             bottom_pair(grad('#2554EA', '#0F2462', 1, 1)))
         + '<div class="logo">' + LOGO + '<p>§LOGO1§<br>§LOGO2§</p></div>'
         + '<h1><b>§CV1§</b>§CV2§</h1><p class="tag">§CV3§</p><i class="bar"></i><p class="txt">§CVT§</p>')

HEAD = lambda t: '<p class="co">§CO§</p><h1 class="ttl"><b>§%s§</b><span>§SLD§</span></h1>' % t

# 2 — جدول الأعمال
s2 = dec(rr((326, 354), 760, 128, (55, 0, 0, 0), GREEN),
         rr(from_tr((408, 566), 900), 900, 109, (0, 12, 57, 0), BLUE),
         rr(from_tr((344, 672), 900), 900, 132, (0, 65, 0, 0), NAVY))
s2 += HEAD('T2') + '<p class="sub">§SUB2§</p>'
for i in range(6):
    col, row = divmod(i, 3)
    s2 += '<div class="ag" style="top:%dpx;inset-inline-start:%dpx"><p class="n"><bdi>0%d</bdi></p><h3>§HPB§</h3></div>' % (112 + 174 * row, 701 + 289 * col, i + 1)
S.append(s2)

# 3 — نظرة تنفيذية
s3 = dec(rr(from_bl((489 - 200 * 1.48, -200), 180), 1500, 180, (0, 0, 0, 0), BLUE),
         rr((1116, 50), 600, 128, (65, 0, 0, 0), GREEN)) + CORNER
s3 += HEAD('T3') + '<p class="sub">§SUB1§</p><div class="card"></div><i class="vl"></i><i class="hl"></i>'
s3 += '<div class="kp" style="top:356px;inset-inline-start:83px"><p class="v"><bdi>§K1§</bdi></p><h3>§HPB§</h3><p>§T2L§</p></div>'
s3 += '<div class="kp" style="top:356px;inset-inline-start:433px"><p class="v"><bdi>§K2§</bdi></p><h3>§HPB§</h3><p>§T2L§</p></div>'
s3 += '<div class="st3" style="top:362px"><p class="v"><bdi>§K3§</bdi></p><p>§T2M§</p></div>'
s3 += '<div class="st3" style="top:506px"><p class="v"><bdi>§K4§</bdi></p><p>§T2M§</p></div>'
S.append(s3)

# 4 — إطار التخطيط
LN = ('<svg class="lines" viewBox="0 0 1280 720" aria-hidden="true" fill="none" stroke="#555" stroke-width="1.2">'
      '<path d="M157 286V232H360M157 542V596H360M564 232H610M564 413H610M564 595H610"/>'
      + ''.join('<path d="M814 %dH852M852 %dV%dM852 %dH890M852 %dH888"/>' % (m, a, b, a, b) for m, a, b in ((232, 179, 269), (413, 360, 451), (595, 543, 634)))
      + '</svg>')
s4 = LN + HEAD('T4') + '<div class="main"><h3>§HPB§</h3><p>§T3L§</p></div>'
for y, col in ((178, 'var(--navy)'), (360, 'var(--blue)'), (542, 'var(--green)')):
    for x in (360, 610):
        s4 += '<div class="bx" style="top:%dpx;inset-inline-start:%dpx;background:%s">§INSB§</div>' % (y, x, col)
for (y1, y2), c in (((148, 238), ''), ((329, 420), ' b'), ((512, 603), ' g')):
    s4 += '<div class="ob%s" style="top:%dpx;inset-inline-start:890px">§INS§</div><div class="ob%s" style="top:%dpx;inset-inline-start:888px;height:62px">§INS§</div>' % (c, y1, c, y2)
S.append(s4)

# 5 — المشهد الضريبي
s5 = dec(rr(from_br((1267, 419), 900, 180), 900, 180, (0, 0, 57, 0), BLUE),
         rr(from_bl((346, -300), 129), 1400, 129, (0, 0, 0, 0), NAVY)) + CORNER


def ls_card(cls, x):
    rows = ''.join('<div class="row" style="top:%dpx"><b>§HPB§</b><span>§T2S§</span></div>' % y for y in (145, 232, 319))
    return ('<div class="ls%s" style="inset-inline-start:%dpx"><div class="bk"></div><div class="fr"></div><h3>§HP§</h3><p class="in">§T2S§</p><i class="hr"></i>%s</div>' % (cls, x, rows))


s5 += HEAD('T5') + ls_card('', 52) + ls_card(' b', 573)
S.append(s5)

# 6 — تحليل الموقف
s6 = CORNER + HEAD('T6') + '<p class="sub">§SUB3§</p>'
for y, v in ((338, '§S1§'), (436, '§S2§'), (534, '§S3§')):
    s6 += '<div class="sx%s" style="top:%dpx"><span class="v"><bdi>%s</bdi></span><p>§STM§</p></div>' % (' l' if y == 534 else '', y, v)
for (x, y, cls) in ((383, 186, 'c1 st t'), (830, 186, 'c2 en t'), (383, 446, 'c3 st d'), (830, 446, 'c4 en d')):
    s6 += '<div class="pc %s" style="top:%dpx;inset-inline-start:%dpx"><div class="bk"></div><div class="fr"><i class="tab"></i><h3>§HPB§</h3><p>§T2S§</p></div></div>' % (cls, y, x)
S.append(s6)

# 7 — الخصومات والأرصدة
s7 = CORNER + HEAD('T7')
s7 += '<div class="dh" style="inset-inline-start:37px;width:475px"><b style="width:192px">§DED§</b><p>§T2S§</p></div>'
s7 += '<div class="dh g" style="inset-inline-start:640px;width:530px"><b style="width:245px">§CRD§</b><p>§T2S§</p></div>'
# الصفوف بمواضع مطلقة (فواصل عند 361، 436، 511، 587)
for top, h in ((287, 74), (361, 75), (436, 75), (511, 76), (587, 70)):
    s7 += ('<div class="dr" style="top:%dpx;height:%dpx"><div class="it m">%s<span>§STA§</span></div><div class="it p">%s<span>§STA§</span></div></div>'
           % (top, h, ICON['minus'], ICON['plus']))
S.append(s7)

# 8 — الاعتبارات الدولية
s8 = CORNER + HEAD('T8') + '<i class="rail" style="top:274px"></i><i class="rail b" style="top:496px"></i>'
for i in range(6):
    row, col = divmod(i, 3)
    s8 += ('<div class="ic8%s" style="top:%dpx;inset-inline-start:%dpx"><div class="bx8"><span class="n"><bdi>0%d</bdi></span>§HP§</div><p>§T2W§</p></div>'
           % (' b' if row else '', 229 + 223 * row, 58 + 401 * col, i + 1))
S.append(s8)

# 9 — تسعير التحويل
s9 = CORNER + HEAD('T9') + '<p class="sub">§SUB4§</p>'
for i, x in enumerate((35, 339, 644, 949)):
    s9 += '<div class="tp c%d" style="inset-inline-start:%dpx"><h3>§HP§</h3><p class="d">§T2C§</p><ul><li>§INS§</li><li>§SMP§</li><li>§INS§</li></ul></div>' % (i + 1, x)
S.append(s9)

# 10 — تقويم الامتثال
s10 = dec(rr(from_br((1192, 392), 1000, 180), 1000, 180, (0, 0, 57, 0), BLUE),
          rr(from_br((1291, 362), 1100, 129), 1100, 129, (0, 0, 50, 0), NAVY)) + CORNER
s10 += HEAD('T10')
for i, (x, y, m, d) in enumerate(((35, 212, 'M1', '15'), (364, 212, 'M2', '22'), (692, 212, 'M3', '22'), (35, 436, 'M4', '26'), (364, 436, 'M5', '05'))):
    s10 += ('<div class="cal c%d" style="top:%dpx;inset-inline-start:%dpx"><div class="dt"><div><span>§%s§</span><b><bdi>%s</bdi></b></div></div><div><h3>§HPB§</h3><p>§T2D§</p></div></div>'
            % (i + 1, y, x, m, d))
s10 += ('<div class="nb"><p>§T2N§</p><div class="bl" style="inset-inline-start:40px">%s<span>§T2B§</span></div><div class="bl" style="inset-inline-start:317px">%s<span>§T2B§</span></div></div>' % (ICON['arrow'], ICON['arrow']))
S.append(s10)

# 11 — فرص التحسين
s11 = HEAD('T11') + '<i class="band"></i>'
for i, x in enumerate((35, 349, 667, 984)):
    s11 += ('<div class="op c%d" style="inset-inline-start:%dpx"><div class="hd">§HPB§</div><div class="bd">%s</div><span class="dot"><i></i></span><div class="pill">§HH§</div><p class="ft">§T2S§</p></div>'
            % (i + 1, x, ''.join('<div class="li">%s§T2S§</div>' % ICON['chev'] for _ in range(3))))
s11 += CORNER
S.append(s11)

# 12 — خطة العمل
s12 = CORNER + HEAD('T12') + '<p class="sub">§SUB4§</p><i class="rail"></i>'
for i, c in enumerate(('var(--navy)', 'var(--blue)', 'var(--sky)', 'var(--green)')):
    s12 += ('<div class="ph" style="inset-inline-start:%dpx"><p class="lb">§PH§ <bdi>%d</bdi></p><span class="gap"><i style="background:%s"></i></span><h3>§HP§</h3><p class="d">§T2C§</p><ul><li>§INS§</li><li>§SMP§</li><li>§INS§</li></ul></div>'
            % (31 + 300 * i, i + 1, c))
S.append(s12)

# 13 — الأسئلة
S.append(dec(GREEN_TOP, rr((968, 67), 700, 197, (72, 0, 0, 0), NAVY), bottom_pair(BLUE))
         + '<p class="qa">§QA§</p><p class="q">§QQ§</p><p class="txt">§CVT§</p>'
         + '<div class="logo">' + LOGO + '<p>§LOGO1§<br>§LOGO2§</p></div>')

# 14 — الختام
s14 = dec(rr((753, -35), 300, 390, (110, 40, 110, 0), grad('#13256A', '#2554EA', .95, .95)),
          rr((1142, -9), 320, 168, (80, 0, 60, 0), '#2554EC'),
          rr((831, 393), 900, 560, (168, 0, 0, 0), GREEN))
s14 += '<p class="co">§CO§</p><h1>§TY§<span>§CU§</span></h1>'
for i, (ic, h, p) in enumerate((('mail', 'EM', 'EMV'), ('phone', 'CN', 'CNV'), ('globe', 'WB', 'WBV'))):
    s14 += '<div class="ct" style="top:%dpx"><div style="position:absolute;inset:0;top:%dpx">%s<h3>§%s§</h3><p>§%s§</p></div></div>' % (288 + 127 * i, 4 * i, ICON[ic], h, p)
s14 += '<div class="logo">' + LOGO + '<p>§LOGO1§<br>§LOGO2§</p></div>'
S.append(s14)

SLIDES = S
GLOBAL_DEFS = '<defs>' + ''.join(_DEFS) + '</defs>'

STR = {
    'ar': {
        'CO': 'اسم شركتك هنا', 'SLD': 'شريحة', 'LOGO1': 'ضع شعار', 'LOGO2': 'شركتك هنا',
        'CV1': 'إطار التخطيط', 'CV2': 'الضريبي للشركات', 'CV3': 'قالب عرض تقديمي',
        'CVT': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'T2': 'جدول الأعمال', 'T3': 'نظرة تنفيذية عامة', 'T4': 'إطار التخطيط الضريبي', 'T5': 'المشهد الضريبي للشركات',
        'T6': 'تحليل الموقف الضريبي', 'T7': 'فرص الخصومات والأرصدة الضريبية', 'T8': 'اعتبارات الضرائب الدولية',
        'T9': 'نظرة عامة على تسعير التحويل', 'T10': 'تقويم الامتثال الضريبي', 'T11': 'فرص التحسين الضريبي', 'T12': 'خطة العمل',
        'SUB1': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'SUB2': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'SUB3': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'SUB4': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'HP': 'عنوان نائب', 'HPB': 'عنوان<br>نائب', 'HH': 'العنوان هنا',
        'INS': 'أدخل النص المطلوب هنا.', 'INSB': 'أدخل النص المطلوب<br>هنا.', 'SMP': 'هذا نص توضيحي.',
        'T2L': 'أدخل النص المطلوب<br>هنا. هذا نص توضيحي.', 'T2M': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'T3L': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'T2S': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'T2W': 'أدخل النص المطلوب هنا. هذا نص<br>توضيحي.', 'T2C': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'T2D': 'أدخل النص المطلوب<br>هنا.', 'T2N': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'T2B': 'أدخل النص المطلوب<br>هنا. هذا نص توضيحي.', 'STM': 'أدخل العبارة<br>المطلوبة هنا.', 'STA': 'أدخل العبارة المطلوبة هنا.',
        'K1': '$13.5B', 'K2': '$300M', 'K3': '68.5%', 'K4': '300+',
        'S1': '7.3<small>%</small>', 'S2': '$5.3m', 'S3': '300+',
        'DED': 'الخصومات:', 'CRD': 'فرص الأرصدة الضريبية:',
        'M1': 'يناير', 'M2': 'فبراير', 'M3': 'مايو', 'M4': 'مارس', 'M5': 'أبريل',
        'PH': 'المرحلة',
        'QA': 'أسئلة؟', 'QQ': 'هل لديكم أي أسئلة؟',
        'TY': 'شكرًا لكم', 'CU': 'تواصلوا معنا',
        'EM': 'البريد الإلكتروني', 'EMV': 'أدخل عنوان بريدك الإلكتروني', 'CN': 'الاتصال', 'CNV': 'أدخل بيانات الاتصال هنا',
        'WB': 'الموقع الإلكتروني', 'WBV': 'أدخل عنوان موقعك الإلكتروني',
    },
    'en': {
        'CO': 'YOUR COMPANY NAME HERE', 'SLD': 'SLIDE', 'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE',
        'CV1': 'CORPORATE TAX', 'CV2': 'PLANNING FRAMEWORK', 'CV3': 'PRESENTATION TEMPLATE',
        'CVT': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'T2': 'AGENDA', 'T3': 'EXECUTIVE OVERVIEW', 'T4': 'TAX PLANNING FRAMEWORK', 'T5': 'CORPORATE TAX LANDSCAPE',
        'T6': 'TAX POSITION ANALYSIS', 'T7': 'DEDUCTION AND CREDIT OPPORTUNITIES', 'T8': 'INTERNATIONAL TAX CONSIDERATIONS',
        'T9': 'TRANSFER PRICING OVERVIEW', 'T10': 'TAX COMPLIANCE CALENDAR', 'T11': 'TAX OPTIMIZATION OPPORTUNITIES', 'T12': 'ACTION PLAN',
        'SUB1': 'Insert your desired text here. This is a sample text.',
        'SUB2': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'SUB3': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'SUB4': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'HP': 'Heading Placeholder', 'HPB': 'Heading<br>Placeholder', 'HH': 'HEADING HERE',
        'INS': 'Insert your desired text here.', 'INSB': 'Insert your desired<br>text here.', 'SMP': 'This is a sample text.',
        'T2L': 'Insert your desired text<br>here. This is a sample text.', 'T2M': 'Insert your desired text here.<br>This is a sample text.',
        'T3L': 'Insert your desired text<br>here. This is a sample<br>text.', 'T2S': 'Insert your desired text here.<br>This is a sample text.',
        'T2W': 'Insert your desired text here. This is a<br>sample text.', 'T2C': 'Insert your desired text here.<br>This is a sample text.',
        'T2D': 'Insert your desired<br>text here.', 'T2N': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'T2B': 'Insert your desired text<br>here. This is a sample text.', 'STM': 'Insert your desired<br>statement here.', 'STA': 'Insert your desired statement here.',
        'K1': '$13.5B', 'K2': '$300M', 'K3': '68.5%', 'K4': '300+',
        'S1': '7.3<small>%</small>', 'S2': '$5.3m', 'S3': '300+',
        'DED': 'DEDUCTIONS:', 'CRD': 'CREDIT OPPORTUNITIES:',
        'M1': 'JAN', 'M2': 'FEB', 'M3': 'MAY', 'M4': 'MAR', 'M5': 'APR',
        'PH': 'PHASE',
        'QA': 'Q&amp;A', 'QQ': 'DO YOU HAVE ANY QUESTIONS?',
        'TY': 'Thank You', 'CU': 'Contact Us',
        'EM': 'EMAIL', 'EMV': 'Insert your email address', 'CN': 'CONTACT', 'CNV': 'Insert your contact info here',
        'WB': 'WEBSITE', 'WBV': 'Insert your website address',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'finance', 'icon': '🧾',
    'name': 'إطار التخطيط الضريبي للشركات', 'nameEn': 'Corporate Tax Planning Framework',
    'description': '14 شريحة: غلاف، جدول أعمال، مؤشرات تنفيذية، إطار التخطيط، الخصومات، الاعتبارات الدولية، التقويم، خطة العمل والختام',
    'descriptionEn': '14 slides: cover, agenda, executive KPIs, planning framework, deductions, international, calendar, action plan, close',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'نظرة تنفيذية عامة (مؤشرات)', 'titleEn': 'Executive Overview (KPIs)', 'needsData': True},
        {'title': 'إطار التخطيط الضريبي', 'titleEn': 'Tax Planning Framework'},
        {'title': 'المشهد الضريبي للشركات', 'titleEn': 'Corporate Tax Landscape'},
        {'title': 'تحليل الموقف الضريبي', 'titleEn': 'Tax Position Analysis', 'needsData': True},
        {'title': 'فرص الخصومات والأرصدة', 'titleEn': 'Deduction and Credit Opportunities'},
        {'title': 'اعتبارات الضرائب الدولية', 'titleEn': 'International Tax Considerations'},
        {'title': 'نظرة عامة على تسعير التحويل', 'titleEn': 'Transfer Pricing Overview'},
        {'title': 'تقويم الامتثال الضريبي', 'titleEn': 'Tax Compliance Calendar'},
        {'title': 'فرص التحسين الضريبي', 'titleEn': 'Tax Optimization Opportunities'},
        {'title': 'خطة العمل', 'titleEn': 'Action Plan'},
        {'title': 'الأسئلة', 'titleEn': 'Q&A'},
        {'title': 'شكرًا وتواصل', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والأشرطة المائلة وغيّر النصوص والأرقام فقط (مؤشرات النظرة التنفيذية وتحليل الموقف أرقام نصية تُحدَّث في مكانها).',
}
