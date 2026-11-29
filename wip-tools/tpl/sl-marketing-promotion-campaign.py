# -*- coding: utf-8 -*-
# نموذج «حملة ترويجية تسويقية»: ثماني عشرة شريحة بهوية زرقاء وخضراء وأشكال «قطرة» مدوّرة الزوايا،
# من الغلاف إلى الشكر، مرورًا بالمحتويات والجمهور والقنوات والميزانية والمؤشرات والنتائج.
KEY = 'sl-marketing-promotion-campaign'
TITLE = {'ar': 'حملة ترويجية تسويقية', 'en': 'Marketing Promotion Campaign'}
COMMENT = 'نموذج «حملة ترويجية تسويقية»: 18 شريحة بأشكال قطرة زرقاء وخضراء، عنوان أزرق غامق تحت «اسم شركتك»، ورسوم حلقية وأعمدة مكدّسة من كتلة chart-data.'
VARS = ('--ink: #111111; --ink-2: #262626; --accent: #336799; --navy: #336799; --dark: #2E4857; --light: #85BBD7;'
        ' --pale: #D0E4EF; --green: #9EE393; --gray: #C3C3C3; --mid: #4497C3; --bg: #FFFFFF;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wdth,wght@75..100,300..800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

# ---------- أدوات توليد HTML ----------
RAD = {'tl': 'start-start', 'tr': 'start-end', 'br': 'end-end', 'bl': 'end-start'}


def sh(x, y, w, h, bg, cls='', extra='', **r):
    """شكل مطلق بزوايا منطقية (tl/tr/br/bl بحسب الإنجليزية، فتنعكس في العربية تلقائيًا)."""
    rr = ''.join('border-%s-radius:%s;' % (RAD[k], v if isinstance(v, str) else '%dpx' % v) for k, v in r.items())
    return ('<div class="shp %s" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;background:%s;%s%s"></div>'
            % (cls, y, x, w, h, bg, rr, extra))


def T(tok, x, y, w=None, cls='', tag='p', style=''):
    """نص مطلق: x,y زاوية البداية العليا للصندوق."""
    ws = 'width:%dpx;' % w if w else ''
    return '<%s class="a %s" style="top:%dpx;inset-inline-start:%dpx;%s%s">§%s§</%s>' % (tag, cls, y, x, ws, style, tok, tag)


def C(tok, cx, y, w, cls='', tag='p', style=''):
    """نص موسّط حول المحور cx."""
    return T(tok, cx - w // 2, y, w, cls + ' c', tag, style)


def N(tok):
    return '<bdi dir="ltr">§%s§</bdi>' % tok


HEAD = '<p class="co">§CO§</p>'


def ttl(tok, two=False):
    return '<h1 class="ttl">§%s§</h1>' % tok


# ---------- الأيقونات ----------
I = {
    'growth': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="5" cy="3.2" r="1.6"/><circle cx="9.3" cy="3.2" r="1.6"/><circle cx="13.6" cy="3.2" r="1.6"/><path d="M3.2 5.4h3.6l.9 5.4H6.3V15H3.7v-4.2H2.3z"/><path d="M7.9 5.4h2.8v5.6H8.8z"/><path d="M12.2 5.4h2.8l.4 3.8-1.3 1.3H12.2z"/><path d="M2 20.5l5.3-6 3.4 3 6.4-7.1-1.9-1.6H21v5.5l-1.7-1.8-8.5 9.3-3.4-3-3.9 4.3z"/></svg>',
    'inbox': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="17.2" cy="6.2" r="4.6"/><path d="M15 6.3l1.5 1.5 3-3.1" fill="none" stroke="#fff" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M2 11.5l2.4-3.3h6.2a6.5 6.5 0 0 0 3.6 4.8V12H22v9H2zm2.6 1.8v.1h4.2a3.2 3.2 0 0 0 6.4 0h4.2v-.1H15.4l-.7 1.6H9.3l-.7-1.6z"/></svg>',
    'team': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 1.2a3.6 3.6 0 0 0-2.2 6.5v1.2h4.4V7.7A3.6 3.6 0 0 0 12 1.2zm.6 1.8-1.9 2.6h1.3l-.6 2.2 1.9-2.7h-1.3z" fill-rule="evenodd"/><rect x="10.2" y="9.4" width="3.6" height="1" rx=".4"/><circle cx="12" cy="13.3" r="2.3"/><circle cx="5.4" cy="12.6" r="2"/><circle cx="18.6" cy="12.6" r="2"/><path d="M12 16.2c-3 0-4.8 1.6-4.8 3.6v1.5h9.6v-1.5c0-2-1.8-3.6-4.8-3.6z"/><path d="M5.4 15.1c-2.4 0-4 1.4-4 3.1v1.5h4.6v-.6c0-1.6.7-2.9 1.9-3.6a5.8 5.8 0 0 0-2.5-.4zm13.2 0a5.8 5.8 0 0 0-2.5.4c1.2.7 1.9 2 1.9 3.6v.6h4.6v-1.5c0-1.7-1.6-3.1-4-3.1z"/></svg>',
    'case': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M9 3h6a1.5 1.5 0 0 1 1.5 1.5V6H21a1.5 1.5 0 0 1 1.5 1.5V12H14v-1.2h-4V12H1.5V7.5A1.5 1.5 0 0 1 3 6h4.5V4.5A1.5 1.5 0 0 1 9 3zm.3 1.6V6h5.4V4.6z" fill-rule="evenodd"/><path d="M1.5 13.4H10v1.2h4v-1.2h8.5v6.1A1.5 1.5 0 0 1 21 21H3a1.5 1.5 0 0 1-1.5-1.5z"/></svg>',
    'board': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 1.5h18v9.5H13l-1 1.3-1-1.3H3zm3 2.5v1.2h12V4zm0 2.8V8h8V6.8z" fill-rule="evenodd"/><circle cx="12" cy="15.3" r="2.1"/><circle cx="6" cy="16" r="1.8"/><circle cx="18" cy="16" r="1.8"/><path d="M12 18c-2.6 0-4.1 1.3-4.1 3v1.4h8.2V21c0-1.7-1.5-3-4.1-3zM6 18.6c-2.1 0-3.5 1.1-3.5 2.6v1.2h4v-.9c0-1 .3-1.9.9-2.6a5 5 0 0 0-1.4-.3zm12 0a5 5 0 0 0-1.4.3c.6.7.9 1.6.9 2.6v.9h4v-1.2c0-1.5-1.4-2.6-3.5-2.6z"/></svg>',
    'chart': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 2h1.6v18.4H22V22H2z"/><rect x="6" y="13" width="3" height="6" rx=".3"/><rect x="11" y="10" width="3" height="9" rx=".3"/><rect x="16" y="7" width="3" height="12" rx=".3"/><path d="M5.5 11.5l5-4.5 3 2.5 6-6" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M17.5 2.5h3.5V6z"/></svg>',
    'arrowc': '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10.2"/><path d="M6.6 12h10.4M12.6 7.4 17.2 12l-4.6 4.6"/></svg>',
    'dotc': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="2.6" fill="currentColor"/></svg>',
    'mail': '<svg viewBox="0 0 40 42" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M3 17 20 4l17 13v22H3z"/><path d="M9 22V9h22v13"/><path d="M13 13.5h14M13 17.5h14M13 21.5h9"/><path d="M3 17l17 13 17-13M3 39l13-11M37 39 24 28"/></svg>',
    'phone': '<svg viewBox="0 0 40 40" aria-hidden="true" fill="currentColor"><path d="M9 9.5c1.6-1.6 3.4-1.4 4.4.4l2.3 4c.8 1.4.4 2.8-.8 3.8l-1.6 1.3c1.4 3.4 4.2 6.3 7.6 7.8l1.4-1.6c1-1.2 2.4-1.5 3.8-.7l4 2.4c1.7 1 1.9 2.8.3 4.4l-2 2c-2.6 2.6-8.6.9-14.2-4.7C8.7 23 7 17 9.6 14.4z"/><path d="M22 4.5a14 14 0 0 1 13.5 13.5M22 9.5a9 9 0 0 1 8.5 8.5M22 14.2a4.3 4.3 0 0 1 3.8 3.8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
    'globe': '<svg viewBox="0 0 40 40" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="20" cy="20" r="16.5"/><ellipse cx="20" cy="20" rx="7.5" ry="16.5"/><path d="M3.5 20h33M6 11.5h28M6 28.5h28M20 3.5v33"/></svg>',
    'quote': '<svg viewBox="0 0 40 30" aria-hidden="true" fill="currentColor"><path d="M2 14C2 6.5 6 2 13 1v4.6C9.6 6.5 8.2 8.8 8 12h6v17H2zm22 0c0-7.5 4-12 11-13v4.6c-3.4.9-4.8 3.2-5 6.4h6v17H24z"/></svg>',
    'quoteR': '<svg viewBox="0 0 40 32" aria-hidden="true" fill="currentColor"><path d="M1 1h14v14.5C15 24 11 29.5 2 31v-6c3.6-.9 5.4-3.1 5.6-7.1H1zm22 0h16v14.5C39 24 35 29.5 26 31v-6c3.6-.9 5.4-3.1 5.6-7.1H23z"/></svg>',
    'person': '<svg viewBox="0 0 190 175" aria-hidden="true" fill="#fff"><circle cx="93" cy="73" r="31"/><path d="M31 167v-24c0-18 26-32 62-32s62 14 62 32v24z"/></svg>',
}

# النجمة داخل دائرة خضراء (تقييم العميل)؛ لون النجمة من currentColor
STAR = '<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="#9EE393"/><path d="M10 3.6l1.9 4.1 4.4.4-3.3 3 1 4.4L10 13.2l-3.9 2.3 1-4.4-3.3-3 4.4-.4z" fill="currentColor"/></svg>'
STARW = '<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="#9EE393"/><path d="M10 3.6l1.9 4.1 4.4.4-3.3 3 1 4.4L10 13.2l-3.9 2.3 1-4.4-3.3-3 4.4-.4z" fill="#fff" opacity=".85"/></svg>'

# الشعار العام المحايد (مربع مدوّر مائل بفتحتين)
LOGO = ('<svg viewBox="0 0 100 100" aria-hidden="true" fill="currentColor"><path fill-rule="evenodd" d="M28 6C52 0 78 4 91 13c7 17 7 47 1 66-21 11-50 16-72 10C8 72 5 41 11 22 15 12 20 8 28 6zM29 24c-4 13-4 33 0 47 16 4 37 2 52-4 3-12 3-29 0-41-15-6-36-7-52-2z"/>'
        '<path d="M8 23 33 14M68 85 93 77" stroke="#fff" stroke-width="4" fill="none"/></svg>')

# ---------- الأنماط ----------
STYLE = """  .frame p, .frame h1, .frame h2, .frame h3 { margin: 0; }
  .a, .shp { position: absolute; margin: 0; }
  .c { text-align: center; }
  .frame svg.ico { display: block; }
  .co { position: absolute; top: 124px; inset-inline-start: 109px; margin: 0; font-size: 18px; font-weight: 400; letter-spacing: 4.9px; line-height: 1; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .co { letter-spacing: 0; word-spacing: 4px; font-size: 19px; font-weight: 500; top: 121px; }
  .ttl { position: absolute; top: 170px; inset-inline-start: 109px; margin: 0; font-size: 48px; font-weight: 700; line-height: 57px; color: var(--navy); letter-spacing: -0.4px; }
  html[lang="ar"] .ttl { font-size: 46px; font-weight: 800; letter-spacing: 0; line-height: 60px; top: 168px; }
  /* خط الأصل (Segoe UI) أضيق من Open Sans؛ نضيّق العناوين الغامقة بمحور العرض */
  html[lang="en"] .ttl, html[lang="en"] .h26, html[lang="en"] .sub36 { font-stretch: 95%; }
  .h20 { font-size: 20px; font-weight: 700; line-height: 25px; color: var(--ink); }
  .h26 { font-size: 26px; font-weight: 700; line-height: 32px; color: var(--navy); }
  .p17 { font-size: 17px; line-height: 23px; color: var(--ink-2); }
  .p18 { font-size: 18px; line-height: 23px; color: var(--ink-2); }
  .p20 { font-size: 20px; line-height: 25px; color: var(--ink-2); }
  .p15 { font-size: 15px; line-height: 20px; color: var(--ink-2); }
  .sub36 { font-size: 36px; font-weight: 700; line-height: 45px; color: var(--light); }
  .bar-g { position: absolute; width: 91px; height: 15px; border-radius: 8px; background: var(--green); }
  html[lang="ar"] .h20, html[lang="ar"] .h26 { font-weight: 800; }
  html[lang="ar"] .p17, html[lang="ar"] .p18, html[lang="ar"] .p20, html[lang="ar"] .p15 { font-weight: 500; }
  .frame .w { color: #fff; }
  .ic { position: absolute; display: grid; place-items: center; }
  .ic svg { width: 100%; height: 100%; display: block; }
  /* معكوسات الأشكال غير المتماثلة في العربية */
  html[dir="rtl"] .mir { transform: scaleX(-1); }

  /* 1 الغلاف */
  .s1 .logo { position: absolute; top: 84px; inset-inline-start: 113px; width: 74px; height: 76px; color: var(--navy); }
  .s1 .logo svg { width: 100%; height: 100%; }
  .s1 .lg-t { top: 102px; inset-inline-start: 211px; width: 190px; font-size: 17px; letter-spacing: 2.2px; line-height: 23px; color: var(--ink); }
  html[lang="ar"] .s1 .lg-t { letter-spacing: 0; font-size: 19px; font-weight: 500; line-height: 26px; }
  .s1 .t1 { top: 407px; inset-inline-start: 113px; font-size: 86px; font-weight: 700; line-height: 1; color: var(--navy); letter-spacing: -1px; }
  .s1 .t2 { top: 499px; inset-inline-start: 115px; font-size: 47px; font-weight: 700; line-height: 1; color: var(--navy); letter-spacing: -0.5px; white-space: nowrap; }
  .s1 .t3 { top: 569px; inset-inline-start: 114px; font-size: 32px; font-weight: 400; line-height: 1; color: #595959; letter-spacing: 3.6px; white-space: nowrap; }
  html[lang="en"] .s1 .t1 { font-stretch: 94%; }
  html[lang="en"] .s1 .t2 { font-stretch: 90%; }
  html[lang="en"] .s1 .t3 { letter-spacing: 1.5px; }
  html[lang="ar"] .s1 .t1 { font-size: 92px; font-weight: 800; top: 392px; letter-spacing: 0; }
  html[lang="ar"] .s1 .t2 { font-size: 50px; font-weight: 800; top: 492px; letter-spacing: 0; }
  html[lang="ar"] .s1 .t3 { letter-spacing: 0; font-size: 34px; top: 566px; }

  /* 2 المحتويات */
  .s2 .pin { position: absolute; width: 26px; height: 52px; border-radius: 13px; background: linear-gradient(#85BBD7, #6893AF); }
  .s2 .vl { position: absolute; width: 1.5px; background: linear-gradient(#AFC8D9, #E6EEF4); }
  .s2 .num { font-size: 33px; font-weight: 300; line-height: 1; color: var(--light); }
  .s2 .h26 { width: 150px; }

  /* 3 نظرة عامة */
  .s3 .card { position: absolute; background: #fff; border: 3px solid #C5D3DF; border-radius: 26px; box-shadow: -14px 16px 22px rgb(40 60 80 / .13); }
  html[dir="rtl"] .s3 .card { box-shadow: 14px 16px 22px rgb(40 60 80 / .13); }
  .s3 .ring { position: absolute; width: 174px; height: 174px; border-radius: 50%; background: linear-gradient(225deg, #9DBCE3 0%, #E2EAF1 45%, #DCE6EE 60%, #A8BBCB 100%); display: grid; place-items: center; }
  .s3 .ring > div { width: 134px; height: 134px; border-radius: 50%; background: #fff; display: grid; place-items: center; color: var(--navy); }
  .s3 .ring svg { width: 66px; height: 66px; }
  .s3 .cap { position: absolute; width: 25px; height: 53px; border-radius: 13px; background: linear-gradient(#85BBD7, #6893AF); }
  .s3 .cap.hz { width: 53px; height: 26px; background: linear-gradient(90deg, #6893AF, #85BBD7); }
  html[dir="rtl"] .s3 .cap.hz { background: linear-gradient(270deg, #6893AF, #85BBD7); }
  .s3 .h26 { width: 150px; }

  /* 4 الجمهور المستهدف */
  .s4 .side { position: absolute; top: 0; inset-inline-end: 0; width: 418px; height: 720px; background: linear-gradient(#A7C4E2, #FAFBFD); }
  .s4 .avatar { position: absolute; top: 253px; inset-inline-start: 64px; width: 190px; height: 175px; border-radius: 28px; background: linear-gradient(#A9C5E2, #F7FAFD); overflow: hidden; }
  .s4 .avatar svg { width: 100%; height: 100%; display: block; }
  .s4 .fld { position: absolute; inset-inline-start: 318px; width: 258px; height: 66px; font-size: 18px; line-height: 23px; color: var(--ink-2); }
  .s4 .fld b { display: block; font-weight: 700; color: var(--ink); }
  .s4 .fld.ln { border-bottom: 1.5px solid #4E9A9C; }
  .s4 .sec { font-size: 22px; font-weight: 700; line-height: 1; color: var(--navy); }
  .s4 .ul { position: absolute; width: 59px; height: 3px; background: var(--navy); }
  .s4 .goal { position: absolute; inset-inline-start: 627px; display: flex; gap: 12px; align-items: flex-start; width: 210px; font-size: 18px; line-height: 23px; color: var(--ink-2); }
  .s4 .goal .ico { flex: none; width: 20px; height: 20px; margin-top: 1px; color: var(--light); }
  html[dir="rtl"] .s4 .goal .ico { transform: scaleX(-1); }
  .s4 .lbl { position: absolute; inset-inline-start: 888px; width: 301px; display: flex; justify-content: space-between; font-size: 15px; line-height: 1; color: var(--ink-2); }
  .s4 .trk { position: absolute; inset-inline-start: 888px; width: 301px; height: 11px; }
  .s4 .knob { position: absolute; top: -6px; width: 24px; height: 24px; margin-inline-start: -12px; border-radius: 50%; background: var(--green); }
  html[lang="ar"] .s4 .sec { font-weight: 800; }

  /* 5 عرض القيمة */
  .s5 .vc { position: absolute; top: 309px; width: 252px; height: 323px; border-radius: 30px; background: #F2F7FA; }
  .s5 .vc .ic { top: 50px; inset-inline-start: 18px; width: 34px; height: 32px; color: var(--light); }
  .s5 .vc .h20 { top: 109px; inset-inline-start: 18px; width: 200px; }
  .s5 .vc .ln { position: absolute; top: 180px; inset-inline-start: 18px; width: 84px; height: 6px; border-radius: 3px; background: var(--navy); }
  .s5 .vc .p18 { top: 206px; inset-inline-start: 18px; width: 220px; }

  /* 6 فرصة السوق */
  .s6 .row-l { position: absolute; inset-inline-start: 679px; width: 515px; height: 1px; background: rgb(255 255 255 / .45); }
  .s6 .val { font-size: 58px; font-weight: 700; line-height: 1; color: var(--light); inset-inline-end: 96px; letter-spacing: -0.5px; }

  /* 7 قنوات التسويق */
  .s7 .box { position: absolute; top: 290px; width: 360px; height: 373px; border: 1px solid #CFCFCF; border-radius: 22px; background: #fff; }
  .s7 .pill { position: absolute; top: 250px; width: 340px; height: 76px; border-radius: 38px; display: flex; align-items: center; }
  .s7 .pill .nb { flex: none; width: 68px; height: 60px; margin-inline-start: 8px; border-start-start-radius: 30px; border-end-start-radius: 30px; display: grid; place-items: center; font-size: 30px; font-weight: 300; }
  .s7 .pill .h20 { position: static; margin-inline-start: 22px; width: 170px; }
  .s7 .p1 { background: var(--navy); } .s7 .p1 .nb { background: var(--light); color: #fff; } .s7 .p1 .h20 { color: #fff; }
  .s7 .p2 { background: var(--light); } .s7 .p2 .nb { background: var(--pale); color: var(--navy); } .s7 .p2 .h20 { color: #fff; }
  .s7 .p3 { background: var(--green); } .s7 .p3 .nb { background: #C4F0BC; color: #5BCF4A; } .s7 .p3 .h20 { color: var(--ink); }
  .s7 .h20.in { width: 170px; }

  /* 8 المفاهيم الإبداعية */
  .s8 .stairs { position: absolute; top: 287px; inset-inline-start: 512px; width: 430px; height: 433px; object-fit: cover; clip-path: circle(224px at 224px 224px); }
  html[dir="rtl"] .s8 .stairs { transform: scaleX(-1); }
  .s8 .ph { position: absolute; object-fit: cover; }

  /* 9 الجدول الزمني */
  .s9 .big { font-size: 48px; font-weight: 300; line-height: 1; color: var(--light); }
  .s9 .gantt { position: absolute; top: 287px; inset-inline-start: 413px; width: 794px; height: 359px; display: grid; grid-template-columns: repeat(6, 1fr); grid-template-rows: 38px 1fr; }
  .s9 .gh { display: grid; place-items: center; font-size: 17px; color: #fff; background: var(--navy); }
  .s9 .gh:nth-child(even) { background: var(--light); }
  .s9 .gc { background: #E8F1F8; grid-row: 2; }
  .s9 .gc:nth-of-type(even) { background: #D0E4F0; }
  .s9 .sep { position: absolute; inset-inline-start: 103px; width: 1104px; height: 1px; background: #C9CFD5; }
  .s9 .gbar { position: absolute; height: 30px; background: rgb(51 103 153 / .45); clip-path: polygon(0 0, calc(100% - 14px) 0, 100% 50%, calc(100% - 14px) 100%, 0 100%); }
  html[dir="rtl"] .s9 .gbar { clip-path: polygon(14px 0, 100% 0, 100% 100%, 14px 100%, 0 50%); }
  .s9 .star { position: absolute; width: 32px; height: 32px; }

  /* 10 الميزانية */
  .s10 .kc { position: absolute; inset-inline-start: 108px; width: 548px; height: 152px; border-radius: 22px; color: #fff; }
  .s10 .kc .hd { position: absolute; top: 22px; inset-inline-start: 30px; font-size: 20px; font-weight: 700; line-height: 1; }
  .s10 .kc .num { position: absolute; top: 63px; inset-inline-start: 31px; font-size: 52px; font-weight: 700; line-height: 1; }
  .s10 .kc .num sup { font-size: 30px; vertical-align: 0; position: relative; top: -22px; margin-inline-start: 2px; }
  .s10 .kc .p17 { top: 69px; inset-inline-start: 247px; width: 250px; color: #fff; }
  .s10 .dn { position: absolute; top: 32px; inset-inline-start: 704px; width: 656px; height: 656px; }
  .s10 .pc { font-size: 22px; font-weight: 700; line-height: 1; }
  .s10 .lt { font-size: 19px; line-height: 25px; }
  .s10 .tot { font-size: 60px; font-weight: 700; line-height: 1; color: var(--navy); }

  /* 11 المؤشرات */
  .s11 .band { position: absolute; top: 240px; inset-inline-start: 0; width: 1280px; height: 97px; background: var(--navy); }
  .s11 .band2 { position: absolute; top: 337px; inset-inline-start: 0; width: 1280px; height: 23px; background: #2A527B; }
  .s11 .vd { position: absolute; top: 262px; width: 1px; height: 65px; background: #9EE393; }
  .s11 .kh { font-size: 20px; line-height: 1; color: #DCE8F3; }
  .s11 .kv { font-size: 25px; font-weight: 700; line-height: 1; color: #fff; }
  .s11 .col { position: absolute; top: 360px; height: 340px; background: linear-gradient(#D0E4EF, rgb(255 255 255 / 0)); }
  .s11 .tb { position: absolute; display: flex; width: 239px; height: 45px; align-items: center; font-size: 15px; color: var(--ink-2); }
  .s11 .tb span:first-child { width: 159px; padding-inline-start: 10px; }
  .s11 .tb.ln { border-bottom: 1.5px solid #A9C5D8; }
  .s11 .rc { position: absolute; width: 118px; height: 118px; border-radius: 50%; border: 1px solid; }
  .s11 .rc .pc { position: absolute; top: 27px; width: 100%; text-align: center; font-size: 24px; font-weight: 700; line-height: 1; }
  .s11 .rc .p15 { position: absolute; top: 56px; width: 100%; padding: 0 22px; text-align: center; font-size: 15px; line-height: 19px; }
  .s11 .dk { position: absolute; width: 146px; height: 146px; }
  .s11 .dk svg { width: 100%; height: 100%; }
  .s11 .dk .pc { position: absolute; top: 59px; width: 100%; text-align: center; font-size: 24px; font-weight: 700; line-height: 1; color: var(--ink); }

  /* 12 القياس */
  .s12 .bars { position: absolute; top: 320px; inset-inline-start: 100px; width: 510px; height: 300px; }
  .s12 .dn { position: absolute; top: 323px; inset-inline-start: 637px; width: 294px; height: 294px; }
  .s12 .lg { position: absolute; inset-inline-start: 953px; width: 274px; height: 61px; display: flex; align-items: center; }
  .s12 .lg.ln { border-bottom: 1.5px solid #BFBFBF; }
  .s12 .lg .ico { width: 14px; height: 14px; margin-inline-start: 10px; }
  .s12 .lg b { flex: none; width: 61px; margin-inline-start: 18px; font-size: 18px; color: var(--ink); }
  html[lang="ar"] .s12 .lg b { width: 70px; }
  .s12 .lg span { font-size: 15px; color: var(--ink-2); }

  /* 13 المخاطر */
  .s13 .rw { position: absolute; inset-inline-start: 564px; width: 716px; height: 76px; display: flex; }
  .s13 .rw .k { width: 227px; display: flex; align-items: center; padding-inline-start: 23px; font-size: 18px; font-weight: 700; color: #fff; border-start-start-radius: 10px; border-end-start-radius: 10px; }
  .s13 .rw .ar { width: 76px; display: grid; place-items: center; color: #fff; }
  .s13 .rw .ar svg { width: 32px; height: 32px; }
  html[dir="rtl"] .s13 .rw .ar svg { transform: scaleX(-1); }
  .s13 .rw .t { flex: 1; display: flex; align-items: center; padding-inline-start: 25px; font-size: 18px; line-height: 23px; color: var(--ink-2); background: #E7E7E7; }
  .s13 .rw .t span { width: 280px; }
  .s13 .r3 .k, .s13 .r5 .k { color: var(--ink); }
  html[lang="ar"] .s13 .rw .k { font-weight: 800; }

  html[lang="ar"] .s13 .ttl { font-size: 40px; line-height: 56px; }
  /* 14 الخطوات التالية */
  .s14 .cl { position: absolute; top: 284px; height: 346px; }
  .s14 .bd { position: absolute; top: 258px; min-width: 77px; height: 60px; padding: 0 12px; border-radius: 9px; background: var(--navy); color: #fff; display: grid; place-items: center; font-size: 24px; font-weight: 700; }
  .s14 .br { position: absolute; height: 50px; border-radius: 10px; display: flex; align-items: center; padding-inline-start: 13px; font-size: 18px; color: #fff; }

  /* 15 النتائج */
  .s15 .ttl span { font-weight: 400; }
  html[lang="ar"] .s15 .ttl { display: inline-flex; flex-direction: row-reverse; gap: 12px; }
  html[lang="en"] .s15 .ttl span { margin-inline-start: 12px; }
  .s15 .dn { position: absolute; top: 311px; inset-inline-start: 78px; width: 360px; height: 360px; }
  .s15 .ctr { font-size: 42px; font-weight: 700; line-height: 1; color: var(--navy); }
  .s15 .ctr sup, .s15 .st sup { font-size: .5em; vertical-align: 0; position: relative; top: -.75em; }
  .s15 .st { font-size: 32px; font-weight: 700; line-height: 1; }
  .s15 .hl { position: absolute; inset-inline-start: 440px; width: 272px; height: 1px; background: var(--navy); }
  .s15 .tc { position: absolute; border-radius: 28px; box-shadow: 10px 12px 14px rgb(30 50 70 / .16); }
  html[dir="rtl"] .s15 .tc { box-shadow: -10px 12px 14px rgb(30 50 70 / .16); }
  .s15 .tc .q { position: absolute; top: 22px; inset-inline-start: 21px; width: 38px; height: 29px; }
  .s15 .tc .q svg { width: 100%; height: 100%; }
  .s15 .tc .vl { position: absolute; top: 56px; inset-inline-start: 36px; width: 1.5px; height: 108px; }
  .s15 .tc .nm { position: absolute; top: 28px; inset-inline-start: 76px; font-size: 17px; font-weight: 700; line-height: 1; color: var(--dark); }
  .s15 .tc .p18 { top: 85px; inset-inline-start: 76px; }

  /* 16 الخاتمة */
  .s16 .nc { position: absolute; width: 309px; height: 310px; }
  .s16 .nc svg { width: 100%; height: 100%; }
  .s16 .nc.tr { transform: scaleX(-1); } html[dir="rtl"] .s16 .nc.tr { transform: none; }
  html[dir="rtl"] .s16 .nc.tl { transform: scaleX(-1); }
  .s16 .nc.br { transform: rotate(180deg); } html[dir="rtl"] .s16 .nc.br { transform: scaleY(-1); }
  .s16 .dot { position: absolute; border-radius: 50%; }
  .s16 .gl { position: absolute; width: 51px; height: 4px; border-radius: 2px; background: #5BCF4A; }

  /* 17 آراء العملاء */
  .s17 .tm { position: absolute; width: 244px; }
  .s17 .tm .top { height: 143px; border-start-start-radius: 50px; border-start-end-radius: 50px; position: relative; }
  .s17 .tm .mid { height: 144px; position: relative; }
  .s17 .tm .bot { position: relative; background: linear-gradient(#DADADA, rgb(255 255 255 / 0) 170px); border-inline-start: 1px solid #4E9A9C; }
  .s17 .stars { position: absolute; top: 90px; inset-inline-start: 21px; display: flex; gap: 4px; }
  .s17 .stars svg { width: 20px; height: 20px; }
  .s17 .tm .nm { position: absolute; top: 46px; inset-inline-start: 21px; font-size: 17px; font-weight: 700; line-height: 22px; color: #fff; }
  .s17 .tm .rl { position: absolute; top: 69px; inset-inline-start: 21px; font-size: 17px; line-height: 22px; color: #DCE6F0; }
  .s17 .tm .qq { position: absolute; top: 95px; inset-inline-start: 189px; width: 40px; height: 32px; color: #fff; }
  .s17 .tm .qq svg { width: 100%; height: 100%; }
  html[dir="rtl"] .s17 .tm .qq svg { transform: scaleX(-1); }
  .s17 .tm .p19 { position: absolute; top: 22px; inset-inline-start: 20px; width: 185px; font-size: 19px; line-height: 24px; color: var(--ink-2); }
  html[lang="ar"] .s17 .tm .p19 { font-weight: 500; }

  /* 18 الشكر */
  .s18 .ty { font-size: 62px; font-weight: 700; line-height: 1; color: var(--navy); letter-spacing: -0.8px; }
  .s18 .cw { font-size: 62px; font-weight: 300; line-height: 1; color: var(--light); letter-spacing: -0.5px; }
  html[lang="en"] .s18 .cw { font-stretch: 92%; }
  html[lang="en"] .s6 .val { font-stretch: 95%; }
  html[lang="ar"] .s18 .ty, html[lang="ar"] .s18 .cw { letter-spacing: 0; }
  html[lang="ar"] .s18 .ty { font-weight: 800; }
  .s18 .grad { background: linear-gradient(90deg, #85BBD7 35%, #4497C3); }
  html[dir="rtl"] .s18 .grad { background: linear-gradient(270deg, #85BBD7 35%, #4497C3); }
  .s18 .logo { position: absolute; top: 404px; inset-inline-start: 724px; width: 96px; height: 102px; color: #fff; }
  .s18 .logo svg { width: 100%; height: 100%; }
  .s18 .ci { position: absolute; width: 40px; height: 40px; color: var(--light); }
  .s18 .hr { position: absolute; inset-inline-start: 978px; width: 197px; height: 1px; background: var(--light); }"""

# ---------- الشرائح ----------
NAVY, DARK, LIGHT, PALE, GREEN = 'var(--navy)', 'var(--dark)', 'var(--light)', 'var(--pale)', 'var(--green)'

# 1 الغلاف
S1 = ''.join([
    sh(577, 110, 322, 322, NAVY, tl=161, tr=161, bl=161),
    sh(911, 0, 243, 232, DARK, br=92),
    sh(914, 248, 240, 184, PALE, tr=92, br=92),
    sh(1002, 278, 124, 124, GREEN, extra='border-radius:50%;'),
    sh(1159, 248, 160, 184, LIGHT, tl=92, bl=92),
    sh(699, 448, 200, 199, GREEN, tl=100, br=100, bl=100),
    sh(911, 448, 400, 199, LIGHT, tl=100, bl=28),
    '<div class="logo">' + LOGO + '</div>',
    '<p class="a lg-t">§LOGO§</p>',
    '<h1 class="a t1">§C1§</h1>', '<h2 class="a t2">§C2§</h2>', '<p class="a t3">§C3§</p>',
])

# 2 المحتويات
# (x, y للكبسولة، ثم تصحيح الرقم والعنوان والنص بحسب الأصل)
PINS = [(97, 388, 1, 1, 1), (325, 344, 0, -1, 4), (553, 287, -4, 1, 4), (778, 208, -1, 4, 2), (1005, 133, -1, 4, 10)]
S2 = HEAD + ttl('TOC') + ''.join(
    '<div class="vl" style="top:%dpx;inset-inline-start:%dpx;height:%dpx"></div>' % (py + 52, px + 12, 640 - py - 52)
    + '<div class="pin" style="top:%dpx;inset-inline-start:%dpx"></div>' % (py, px)
    + T('NUM%d' % (i + 1), px + 36, py + 11 + dn, cls='num', style='')
    + T('HH', px + 36, py + 64 + dh, cls='h26', tag='h2')
    + T('IYS', px + 36, py + 149 + dt, 175, cls='p20')
    for i, (px, py, dn, dh, dt) in enumerate(PINS))

# 3 نظرة عامة على الحملة


def card3(x, y, icon, capx, capy, hz=False):
    return ('<div class="card" style="top:%dpx;inset-inline-start:%dpx;width:324px;height:230px"></div>' % (y, x)
            + '<div class="cap%s" style="top:%dpx;inset-inline-start:%dpx"></div>' % (' hz' if hz else '', capy, capx)
            + '<div class="ring" style="top:%dpx;inset-inline-start:%dpx"><div>%s</div></div>' % (y + 28 - 87, x + 273 - 87, I[icon])
            + T('HH', x + 36, y + 47, cls='h26', tag='h2')
            + T('IYA', x + 36, y + 132, 250, cls='p20'))


S3 = (sh(958, 180, 340, 315, NAVY, tl=160, bl=160) + sh(1080, 512, 220, 200, GREEN, tl=100, bl=100)
      + HEAD + ttl('OVR')
      + card3(113, 425, 'growth', 425, 550) + card3(502, 279, 'inbox', 811, 434) + card3(886, 134, 'team', 1126, 347, True))

# 4 الجمهور المستهدف
S4 = ''.join([
    '<div class="side"></div>',
    sh(0, 360, 285, 360, NAVY, tr=70),
    '<div class="avatar">' + I['person'] + '</div>',
    HEAD, ttl('AUD'),
    T('IHH', 80, 455, 165, cls='h20 w', tag='h2', style='font-size:22px;line-height:29px'),
    T('IYD', 80, 538, 190, cls='p18 w'),
    ''.join('<p class="fld%s" style="top:%dpx"><b>§F%d§</b>§IDT§</p>' % (' ln' if i < 4 else '', 356 + i * 66, i + 1) for i in range(5)),
    T('GOALS', 628, 369, cls='sec', tag='h2'), '<div class="ul" style="top:408px;inset-inline-start:628px"></div>',
    ''.join('<p class="goal" style="top:%dpx"><span class="ico">%s</span><span>§IYD§</span></p>' % (y, I['arrowc']) for y in (433, 498, 570)),
    T('PERS', 888, 101, cls='sec', tag='h2'), '<div class="ul" style="top:139px;inset-inline-start:888px"></div>',
    ''.join('<p class="lbl" style="top:%dpx"><span>§ITH§</span><span>§ITH§</span></p>' % y
            + '<div class="trk" style="top:%dpx;background:#76A2CF"><div style="width:%dpx;height:100%%;background:var(--dark)"></div></div>' % (by, w)
            for y, by, w in ((161, 184, 216), (229, 252, 185), (299, 322, 185))),
    T('PLAT', 888, 389, cls='sec', tag='h2'), '<div class="ul" style="top:428px;inset-inline-start:888px"></div>',
    ''.join('<p class="lbl" style="top:%dpx"><span>§ITH§</span></p>' % y
            + '<div class="trk" style="top:%dpx;background:#D0E4EF"><div style="width:%dpx;height:100%%;background:#87BAD9"></div><div class="knob" style="inset-inline-start:%dpx"></div></div>' % (by, w, w)
            for y, by, w in ((464, 487, 150), (535, 558, 211), (608, 631, 124))),
])

# 5 عرض القيمة
S5 = ''.join([
    sh(888, 0, 420, 179, LIGHT, bl='175px 179px'),
    sh(1080, 194, 230, 200, GREEN, tl=100, bl=100),
    # دائرة زرقاء مقصوصة عند x=564 (الغلاف يقص الجهة الأخرى)
    '<div class="a" style="top:238px;inset-inline-start:-35px;width:599px;height:482px;overflow:hidden">'
    '<div class="a" style="top:0;inset-inline-start:0;width:620px;height:620px;border-radius:50%;background:var(--navy)"></div></div>',
    HEAD, ttl('VAL'),
    T('IHS', 115, 319, 290, cls='sub36 w', tag='h2'),
    '<div class="bar-g" style="top:471px;inset-inline-start:111px"></div>',
    T('IYB', 111, 515, 300, cls='p20 w'),
    ''.join('<div class="vc" style="inset-inline-start:%dpx"><span class="ic">%s</span><h3 class="a h20">§HP§</h3><div class="ln"></div><p class="a p18">§IYC§</p></div>'
            % (x, I[ic]) for x, ic in ((429, 'case'), (695, 'board'), (961, 'chart'))),
])

# 6 فرصة السوق
S6 = ''.join([
    sh(640, 0, 640, 720, NAVY, tl=80),
    HEAD, ttl('MKT'),
    T('IHS', 111, 293, 380, cls='sub36', tag='h2'),
    '<div class="bar-g" style="top:431px;inset-inline-start:111px"></div>',
    T('IYB', 111, 477, 440, cls='p20'),
    ''.join('<div class="row-l" style="top:%dpx"></div>' % y for y in (209, 360, 509)),
    ''.join(T('HP', 679, y, 140, cls='p20 w') for y in (227, 378, 529)),
    '<p class="a val" style="top:220px">' + N('M1V') + '</p>',
    '<p class="a val" style="top:371px">' + N('M2V') + '</p>',
    '<p class="a val" style="top:521px">' + N('M3V') + '</p>',
])

# 7 قنوات التسويق


def ch7(i, x):
    cx = x + 30
    return ('<div class="box" style="inset-inline-start:%dpx"></div>' % x
            + '<div class="pill p%d" style="inset-inline-start:%dpx"><span class="nb">%d</span><h2 class="h20">§HP§</h2></div>' % (i, x + 10, i)
            + T('HP', cx, 347, 170, cls='h20 in', tag='h3') + T('IYE', cx, 414, 250, cls='p18')
            + T('HP', cx, 502, 170, cls='h20 in', tag='h3') + T('IYE', cx, 568, 250, cls='p18'))


S7 = (sh(1019, -60, 290, 262, NAVY, tl=131, bl=131) + sh(1125, 215, 180, 160, LIGHT, tl=80, bl=80)
      + HEAD + ttl('CHN') + ch7(1, 112) + ch7(2, 482) + ch7(3, 853))

# 8 المفاهيم الإبداعية
A = '/templates/freeform/%s/assets/' % KEY
S8 = ''.join([
    HEAD, ttl('CRE'),
    T('IHS', 111, 293, 380, cls='sub36', tag='h2'),
    '<div class="bar-g" style="top:431px;inset-inline-start:111px"></div>',
    T('IYB', 111, 477, 330, cls='p20'),
    sh(724, 0, 218, 720, NAVY, tl=40),
    T('IYF', 747, 130, 175, cls='p18 w'),
    '<img class="stairs" src="%sstairs.jpg" alt="§ALT1§">' % A,
    '<img class="ph" src="%slaptop.jpg" alt="§ALT2§" style="top:0;inset-inline-start:942px;width:338px;height:286px">' % A,
    sh(942, 286, 338, 219, LIGHT),
    '<img class="ph" src="%sbuilding.jpg" alt="§ALT3§" style="top:505px;inset-inline-start:942px;width:338px;height:215px">' % A,
    T('IYF', 970, 368, 235, cls='p18 w'),
    T('IYF', 583, 530, 170, cls='p18 w'),
])

# 9 الجدول الزمني والمراحل
BARS9 = [(15, 302, 0), (151, 302, 1), (151, 416, 2), (76, 558, 3), (151, 559, 4)]
S9 = ''.join([
    HEAD, ttl('TML'),
    '<p class="a big" style="top:104px;inset-inline-start:650px">' + N('S1V') + '</p>',
    '<p class="a big" style="top:104px;inset-inline-start:944px">' + N('S2V') + '</p>',
    T('HH', 650, 164, cls='h20', tag='h2'), T('HH', 944, 164, cls='h20', tag='h2'),
    T('IYE', 650, 201, 240, cls='p18'), T('IYE', 944, 201, 240, cls='p18'),
    '<div class="gantt">' + ''.join('<div class="gh">§MO%d§</div>' % (i + 1) for i in range(6))
    + ''.join('<div class="gc"></div>' for _ in range(6)) + '</div>',
    ''.join('<div class="sep" style="top:%dpx"></div>' % y for y in (390, 454, 518, 583)),
    ''.join(T('IDT', 113, y, 290, cls='p18') for y in (346, 410, 474, 539, 603)),
    ''.join('<div class="gbar" style="top:%dpx;inset-inline-start:%dpx;width:%dpx"></div>' % (342 + r * 64.3, 413 + x, w) for x, w, r in BARS9),
    '<span class="star" style="top:340px;inset-inline-start:742px">' + STARW + '</span>',
    '<span class="star" style="top:470px;inset-inline-start:992px">' + STARW + '</span>',
])

# 10 الميزانية وتوزيع الموارد
S10 = ''.join([
    HEAD, ttl('BUD'),
    '<div class="kc" style="top:327px;background:var(--navy)"><p class="hd">§HHU§</p><p class="num"><bdi dir="ltr">§B1V§<sup>+</sup></bdi></p><p class="a p17">§IYG§</p></div>',
    '<div class="kc" style="top:503px;background:var(--light)"><p class="hd">§HHU§</p><p class="num"><bdi dir="ltr">§B2V§<sup>%</sup></bdi></p><p class="a p17">§IYG§</p></div>',
    '<svg class="dn mir" data-donut="budget" data-ro="328" data-ri="183" viewBox="0 0 656 656" aria-hidden="true"></svg>',
    '<p class="a pc c" style="top:71px;inset-inline-start:1032px;width:100px">' + N('P1') + '</p>',
    C('ITH', 1081, 110, 130, cls='lt'),
    '<p class="a pc c w" style="top:156px;inset-inline-start:810px;width:100px">' + N('P2') + '</p>',
    C('ITH', 815, 205, 130, cls='lt w'),
    '<p class="a pc c w" style="top:418px;inset-inline-start:742px;width:100px">' + N('P3') + '</p>',
    C('ITH', 793, 467, 130, cls='lt w'),
    '<p class="a tot c" style="top:303px;inset-inline-start:888px;width:280px">' + N('TOT') + '</p>',
    C('IYS', 1027, 377, 210, cls='p20'),
])

# 11 المؤشرات والنتائج المتوقعة
KCOL = [227, 509, 785, 1075]
S11 = ''.join([
    sh(900, 0, 420, 121, LIGHT, bl='170px 121px'),
    sh(1080, 137, 230, 140, GREEN, tl=100),
    HEAD, ttl('KPI'),
    '<div class="band"></div><div class="band2"></div>',
    ''.join('<div class="vd" style="inset-inline-start:%dpx"></div>' % x for x in (375, 655, 920)),
    ''.join(C('HH', cx, 259, 240, cls='kh') + '<p class="a kv c" style="top:293px;inset-inline-start:%dpx;width:260px">%s</p>' % (cx - 130, N('K%dV' % (i + 1)))
            for i, cx in enumerate(KCOL)),
    '<div class="col" style="inset-inline-start:111px;width:264px"></div>',
    '<div class="col" style="inset-inline-start:655px;width:265px"></div>',
    ''.join(C('HH', cx, 375, 250, cls='h20', tag='h3') for cx in KCOL),
    ''.join('<p class="tb%s" style="top:%dpx;inset-inline-start:120px"><span>§ITH§</span><span>%s</span></p>' % (' ln' if i < 2 else '', 424 + i * 45, N('T%dV' % (i + 1))) for i in range(3)),
    ''.join('<p class="tb%s" style="top:%dpx;inset-inline-start:398px"><span>§ITH§</span><span>%s</span></p>' % (' ln', 424 + i * 45, N('T%dV' % (i + 1))) for i in range(2)),
    '<div class="rc" style="top:528px;inset-inline-start:386px;border-color:var(--light)"><p class="pc" style="color:var(--light)">' + N('R1V') + '</p><p class="p15">§HH§</p></div>',
    '<div class="rc" style="top:528px;inset-inline-start:522px;border-color:var(--navy)"><p class="pc" style="color:var(--navy)">' + N('R2V') + '</p><p class="p15">§HH§</p></div>',
    '<div class="dk" style="top:421px;inset-inline-start:714px"><svg class="mir" data-donut="kpiA" data-ro="72" data-ri="43" viewBox="0 0 146 146" aria-hidden="true"></svg><p class="pc">' + N('D1V') + '</p></div>',
    '<div class="dk" style="top:421px;inset-inline-start:999px"><svg class="mir" data-donut="kpiB" data-ro="72" data-ri="43" viewBox="0 0 146 146" aria-hidden="true"></svg><p class="pc">' + N('D2V') + '</p></div>',
    C('IYS2', 788, 584, 200, cls='p15'), C('IYS2', 1073, 584, 200, cls='p15'),
])

# 12 خطة القياس
LG12 = [('var(--navy)', 'L1'), ('var(--light)', 'L2'), ('#C3C3C3', 'L3'), ('var(--dark)', 'L4')]
S12 = ''.join([
    sh(1087, 0, 193, 134, NAVY, br='60px 50px'),
    sh(1087, 148, 161, 161, GREEN, tr=80, br=80, bl=80),
    HEAD, ttl('MEA'),
    T('HP', 650, 178, cls='h20', tag='h2'),
    T('IYB', 650, 226, 430, cls='p18'),
    '<svg class="bars" data-bars="bars" viewBox="0 0 510 300" aria-hidden="true"></svg>',
    '<svg class="dn mir" data-donut="plan" data-ro="147" data-ri="97" viewBox="0 0 294 294" aria-hidden="true"></svg>',
    C('HP', 784, 448, 160, cls='h20', tag='h3'),
    ''.join('<p class="lg%s" style="top:%dpx"><span class="ico" style="color:%s">%s</span><b>%s</b><span>§ITH2§</span></p>' % (' ln' if i < 3 else '', 335 + i * 61, c, I['dotc'], N(t))
            for i, (c, t) in enumerate(LG12)),
])

# 13 المخاطر واستراتيجيات التخفيف
RW = [('#336799', '#264D74'), ('#85BBD7', '#4497C3'), ('#9EE393', '#5BD149'), ('#2E4857', '#243642'), ('#C3C3C3', '#929292')]
S13 = ''.join([
    sh(0, 316, 201, 200, GREEN, tl=100, tr=100, br=100),
    sh(0, 532, 323, 260, NAVY, tr=160),
    HEAD, ttl('RSK'),
    T('IYB', 227, 365, 285, cls='p20'),
    ''.join('<div class="rw r%d" style="top:%dpx"><h2 class="k" style="background:%s">§HH§</h2><span class="ar" style="background:%s">%s</span><p class="t"><span>§IYE§</span></p></div>'
            % (i + 1, 163 + round(i * 86.5), a, b, I['arrowc']) for i, (a, b) in enumerate(RW)),
])

# 14 الخطوات التالية وخطة الإطلاق
S14 = ''.join([
    ''.join('<div class="cl" style="inset-inline-start:%dpx;width:%dpx;background:linear-gradient(%s, rgb(255 255 255 / 0))"></div>' % (x, w, c)
            for x, w, c in ((110, 277, '#E8F1F9'), (387, 276, '#D4E6F0'), (663, 277, '#E8F1F9'), (940, 276, '#D4E6F0'))),
    sh(-2, 402, 161, 161, GREEN, tl=80, tr=80, br=80),
    sh(0, 576, 257, 200, NAVY, tr=128),
    HEAD, ttl('NXT'),
    ''.join('<div class="bd" style="inset-inline-start:%dpx">§MO%d§</div>' % (x, i + 1) for i, x in enumerate((109, 387, 664, 940))),
    ''.join('<p class="br" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;background:%s;color:%s">§IYA§</p>' % (y, x, w, bg, fg)
            for y, x, w, bg, fg in ((345, 135, 779, '#85BBD7', '#fff'), (406, 246, 621, '#9EE393', '#111'),
                                    (467, 379, 715, '#2E4857', '#fff'), (528, 528, 682, '#4497C3', '#fff'))),
])

# 15 نتائج الحملة


def tc15(x, y, w, h, bg, qc, nc, tc, tw):
    return ('<div class="tc" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;background:%s">' % (y, x, w, h, bg)
            + '<span class="q" style="color:%s">%s</span><span class="vl" style="background:%s"></span>' % (qc, I['quote'], qc)
            + '<p class="nm" style="color:%s">§NMP§</p><p class="a p18" style="width:%dpx;color:%s">§IYT§</p></div>' % (nc, tw, tc))


S15 = ''.join([
    sh(1156, 258, 140, 197, GREEN, tl=30, bl=30),
    HEAD, '<h1 class="ttl">§RES1§<span>§RES2§</span></h1>',
    T('IYB', 111, 255, 475, cls='p20'),
    '<svg class="dn mir" data-donut="results" data-ro="160" data-ri="88" viewBox="0 0 360 360" aria-hidden="true"></svg>',
    '<p class="a ctr c" style="top:471px;inset-inline-start:138px;width:240px"><bdi dir="ltr"><sup>$</sup>§CTV§</bdi></p>',
    '<p class="a st" style="top:354px;inset-inline-start:440px;color:var(--navy)"><bdi dir="ltr"><sup>$</sup>§V1§</bdi></p>',
    '<p class="a st" style="top:458px;inset-inline-start:440px;color:var(--light)">' + N('V2') + '</p>',
    '<p class="a st" style="top:560px;inset-inline-start:440px;color:var(--green)">' + N('V3') + '</p>',
    '<div class="hl" style="top:436px"></div><div class="hl" style="top:535px"></div>',
    ''.join(T('IYH', 545, y, 155, cls='p18') for y in (352, 456, 556)),
    tc15(799, 36, 452, 195, '#D0E4EF', '#336799', 'var(--dark)', 'var(--ink-2)', 345),
    tc15(722, 258, 399, 197, '#DAF3D6', '#5BCF4A', 'var(--dark)', 'var(--ink-2)', 270),
    tc15(795, 483, 454, 197, '#6B94B0', '#A9C4D6', '#fff', '#fff', 345),
])

# 16 الخاتمة
# الحافة المقطوعة: قوس دائرة نصف قطرها 90 مركزها داخل البطاقة قرب الزاوية (كما في الأصل)
NOTCH = ('<svg viewBox="0 0 309 310" aria-hidden="true"><path d="M127 1.5H307.5V308.5H1.5V108A90 90 0 0 0 127 1.5Z" fill="#fff" stroke="#E5E5E5" stroke-width="2.6"/></svg>')


def nc16(x, y, cls):
    return '<div class="nc %s" style="top:%dpx;inset-inline-start:%dpx">%s</div>' % (cls, y - 2, x - 2, NOTCH)


def dot(cx, cy, r, bg):
    return '<span class="dot" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;background:%s"></span>' % (cy - r, cx - r, 2 * r, 2 * r, bg)


S16 = ''.join([
    sh(-120, 238, 339, 337, NAVY, tl=170, tr=170, bl=170),
    sh(28, 586, 191, 200, GREEN, tl=110),
    HEAD, ttl('CON'),
    dot(601, 71, 85, '#E4F7E1'),
    nc16(233, 267, 'tl'), nc16(568, 49, 'tl'), nc16(904, 162, 'tr'), nc16(568, 382, 'br'),
    dot(635, 162, 34, 'rgb(158 227 147 / .8)'), dot(300, 380, 35, '#5983AD'), dot(1140, 275, 34, '#AEC5D3'),
    dot(838, 663, 85, '#7094B8'), dot(768, 602, 34, 'rgb(150 200 226 / .82)'),
    T('HP', 380, 324, 150, cls='h20', tag='h2'), '<div class="gl" style="top:394px;inset-inline-start:380px"></div>', T('IYE', 275, 461, 235, cls='p18'),
    T('HP', 716, 107, 150, cls='h20', tag='h2'), '<div class="gl" style="top:175px;inset-inline-start:716px"></div>', T('IYE', 611, 242, 235, cls='p18'),
    T('HP', 928, 219, 150, cls='h20', tag='h2'), '<div class="gl" style="top:288px;inset-inline-start:928px"></div>', T('IYE', 928, 356, 235, cls='p18'),
    T('IYE', 596, 447, 235, cls='p18'), T('HP', 596, 577, 150, cls='h20', tag='h2'), '<div class="gl" style="top:647px;inset-inline-start:596px"></div>',
])

# 17 آراء العملاء


def tm17(x, y, bot, c1, c2, c3, tt=22):
    return ('<div class="tm" style="top:%dpx;inset-inline-start:%dpx">' % (y, x)
            + '<div class="top" style="background:%s"><span class="stars" style="color:%s">%s</span></div>' % (c1, c1, STAR * 5)
            + '<div class="mid" style="background:linear-gradient(%s, %s)"><p class="nm">§NMH§</p><p class="rl">§ROLE§</p><span class="qq">%s</span></div>' % (c2, c3, I['quoteR'])
            + '<div class="bot" style="height:%dpx"><p class="p19" style="top:%dpx">§IYR§</p></div></div>' % (bot - y - 287, tt))


S17 = ''.join([
    sh(0, 398, 168, 165, GREEN, tl=83, tr=83, br=83),
    sh(0, 577, 269, 200, NAVY, tr=135),
    HEAD, ttl('CUS'),
    T('IYB', 111, 317, 285, cls='p20'),
    tm17(471, 111, 580, '#336799', '#264D74', '#336799'),
    tm17(722, 163, 620, '#4497C3', '#2D698B', '#4497C3', 14),
    tm17(972, 111, 620, '#2E4857', '#243843', '#2E4857'),
])

# 18 الشكر
S18 = ''.join([
    sh(537, 0, 337, 338, NAVY, tl=168, tr=168, bl=168),
    sh(660, 354, 214, 213, GREEN, tl=107, br=107, bl=107),
    sh(546, 559, 215, 240, DARK, tl=107, tr=107),
    sh(0, 381, 648, 186, LIGHT, tr=93, br=93),
    sh(0, 404, 628, 143, '', cls='grad', tr=72, br=72),
    '<div class="logo">' + LOGO + '</div>',
    HEAD,
    '<h1 class="a ty" style="top:177px;inset-inline-start:110px">§TY§</h1>',
    '<p class="a cw" style="top:251px;inset-inline-start:110px">§CWU§</p>',
    T('IHS', 111, 422, 420, cls='sub36 w', tag='h2'),
    '<span class="ci" style="top:236px;inset-inline-start:904px">' + I['mail'] + '</span>',
    '<span class="ci" style="top:357px;inset-inline-start:904px">' + I['phone'] + '</span>',
    '<span class="ci" style="top:466px;inset-inline-start:904px">' + I['globe'] + '</span>',
    T('EML', 979, 232, cls='h20', tag='h2'), T('IYT2', 979, 269, 220, cls='p18'),
    '<div class="hr" style="top:320px"></div>',
    T('CNT', 983, 347, cls='h20', tag='h2'), T('IYT2', 983, 385, 220, cls='p18'),
    '<div class="hr" style="top:438px"></div>',
    T('WEB', 983, 464, cls='h20', tag='h2'), T('IYT2', 983, 502, 220, cls='p18'),
])

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18]
SLIDES = ['\n    ' + s + '\n  ' for s in SLIDES]

# ---------- النصوص ----------
STR = {
    'en': {
        'CO': 'YOUR COMPANY NAME', 'LOGO': 'YOUR COMPANY LOGO HERE',
        'C1': 'MARKETING', 'C2': 'PROMOTION CAMPAIGN', 'C3': 'PRESENTATION TEMPLATE',
        'TOC': 'Table of Contents', 'HH': 'Heading Here', 'HHU': 'HEADING HERE', 'HP': 'Heading Placeholder',
        'NUM1': '01', 'NUM2': '02', 'NUM3': '03', 'NUM4': '04', 'NUM5': '05',
        'IYS': 'Insert your desired text here.', 'IYS2': 'Insert your desired text here. This is a sample text.',
        'OVR': 'Campaign Overview<br>&amp; Objectives', 'IYA': 'Insert your desired text here. A sample text.',
        'AUD': 'Target Audience Profile', 'IHH': 'Insert heading here', 'IYD': 'Insert your desired text here.',
        'F1': 'Age:', 'F2': 'Occupation:', 'F3': 'Education:', 'F4': 'Personality:', 'F5': 'Status:',
        'IDT': 'Insert desired text here', 'GOALS': 'Goals', 'PERS': 'Personality', 'PLAT': 'Platforms', 'ITH': 'Insert text here',
        'VAL': 'Our Value Proposition', 'IHS': 'Insert your heading statement here.',
        'IYB': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'IYC': 'Insert your desired text here. This is a sample text.',
        'MKT': 'Market Opportunity', 'M1V': '$650K', 'M2V': '70%', 'M3V': '$350K',
        'CHN': 'Marketing Channels', 'IYE': 'Insert your desired text here. This is a sample text.',
        'CRE': 'Creative Concepts', 'IYF': 'Insert your desired text here. This is a sample text.',
        'ALT1': 'Aerial view of a spiral wooden staircase', 'ALT2': 'Laptops and a coffee cup on a meeting table', 'ALT3': 'Modern building facade from below',
        'TML': 'Timeline &amp; Phases', 'S1V': '95+', 'S2V': '203+',
        'MO1': 'M1', 'MO2': 'M2', 'MO3': 'M3', 'MO4': 'M4', 'MO5': 'M5', 'MO6': 'M6',
        'BUD': 'Budget &amp; Resource<br>Allocation', 'B1V': '120', 'B2V': '91', 'IYG': 'Insert your desired text here. This is a sample text.',
        'P1': '14.3%', 'P2': '24.3%', 'P3': '44.3%', 'TOT': '$5.3B',
        'KPI': 'KPIs and Expected Results', 'K1V': '$ 15,230,000', 'K2V': '$ 7,640,000', 'K3V': '48%', 'K4V': '$ 103,040.91',
        'T1V': '43%', 'T2V': '$31,000', 'T3V': '129,323', 'R1V': '52%', 'R2V': '48%', 'D1V': '68%', 'D2V': '32%',
        'MEA': 'Measurement &amp;<br>Reporting Plan', 'L1': '15%', 'L2': '23%', 'L3': '45%', 'L4': '15%', 'ITH2': 'Insert text Here',
        'RSK': 'Risk &amp; Mitigation<br>Strategies',
        'NXT': 'Next Steps &amp; Launch Plan',
        'RES1': 'Campaign Results', 'RES2': 'Slide', 'CTV': '4.5B', 'V1': '4.5B', 'V2': '700+', 'V3': '350K',
        'IYH': 'Insert your desired text here.', 'NMP': 'Name Placeholder',
        'IYT': 'Insert your desired text here. This is a sample text. Your client testimonial here.',
        'CON': 'Conclusion',
        'CUS': 'What Our<br>Customer Says', 'NMH': 'Name Here', 'ROLE': 'Company/Role',
        'IYR': 'Insert your desired text here. This is a sample text. Add your customer testimonial here.',
        'TY': 'Thank You', 'CWU': 'Connect With Us', 'EML': 'Email', 'CNT': 'Contact', 'WEB': 'Website', 'IYT2': 'Insert your text here',
    },
    'ar': {
        'CO': 'اسم شركتك', 'LOGO': 'شعار شركتك هنا',
        'C1': 'التسويق', 'C2': 'الحملة الترويجية', 'C3': 'قالب عرض تقديمي',
        'TOC': 'جدول المحتويات', 'HH': 'عنوان هنا', 'HHU': 'عنوان هنا', 'HP': 'عنوان نائب',
        'NUM1': '01', 'NUM2': '02', 'NUM3': '03', 'NUM4': '04', 'NUM5': '05',
        'IYS': 'أدخل النص المطلوب هنا.', 'IYS2': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'OVR': 'نظرة عامة على الحملة<br>وأهدافها', 'IYA': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'AUD': 'ملف الجمهور المستهدف', 'IHH': 'أدخل العنوان هنا', 'IYD': 'أدخل النص المطلوب هنا.',
        'F1': 'العمر:', 'F2': 'المهنة:', 'F3': 'التعليم:', 'F4': 'الشخصية:', 'F5': 'الحالة:',
        'IDT': 'أدخل النص المطلوب هنا', 'GOALS': 'الأهداف', 'PERS': 'الشخصية', 'PLAT': 'المنصات', 'ITH': 'أدخل النص هنا',
        'VAL': 'عرض القيمة لدينا', 'IHS': 'أدخل عبارة العنوان هنا.',
        'IYB': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'IYC': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'MKT': 'فرصة السوق', 'M1V': '$650K', 'M2V': '70%', 'M3V': '$350K',
        'CHN': 'قنوات التسويق', 'IYE': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'CRE': 'المفاهيم الإبداعية', 'IYF': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'ALT1': 'منظر علوي لدرج خشبي حلزوني', 'ALT2': 'حواسيب محمولة وكوب قهوة على طاولة اجتماع', 'ALT3': 'واجهة مبنى حديث من الأسفل',
        'TML': 'الجدول الزمني والمراحل', 'S1V': '95+', 'S2V': '203+',
        'MO1': 'الشهر 1', 'MO2': 'الشهر 2', 'MO3': 'الشهر 3', 'MO4': 'الشهر 4', 'MO5': 'الشهر 5', 'MO6': 'الشهر 6',
        'BUD': 'الميزانية وتوزيع<br>الموارد', 'B1V': '120', 'B2V': '91', 'IYG': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'P1': '14.3%', 'P2': '24.3%', 'P3': '44.3%', 'TOT': '$5.3B',
        'KPI': 'مؤشرات الأداء والنتائج المتوقعة', 'K1V': '$ 15,230,000', 'K2V': '$ 7,640,000', 'K3V': '48%', 'K4V': '$ 103,040.91',
        'T1V': '43%', 'T2V': '$31,000', 'T3V': '129,323', 'R1V': '52%', 'R2V': '48%', 'D1V': '68%', 'D2V': '32%',
        'MEA': 'خطة القياس<br>وإعداد التقارير', 'L1': '15%', 'L2': '23%', 'L3': '45%', 'L4': '15%', 'ITH2': 'أدخل النص هنا',
        'RSK': 'المخاطر<br>واستراتيجيات التخفيف',
        'NXT': 'الخطوات التالية وخطة الإطلاق',
        'RES1': 'نتائج الحملة', 'RES2': 'شريحة', 'CTV': '4.5B', 'V1': '4.5B', 'V2': '700+', 'V3': '350K',
        'IYH': 'أدخل النص المطلوب هنا.', 'NMP': 'اسم نائب',
        'IYT': 'أدخل النص المطلوب هنا. هذا نص توضيحي. شهادة عميلك هنا.',
        'CON': 'الخاتمة',
        'CUS': 'ماذا يقول<br>عملاؤنا', 'NMH': 'الاسم هنا', 'ROLE': 'الشركة/المنصب',
        'IYR': 'أدخل النص المطلوب هنا. هذا نص توضيحي. أضف شهادة عميلك هنا.',
        'TY': 'شكرًا لكم', 'CWU': 'تواصل معنا', 'EML': 'البريد الإلكتروني', 'CNT': 'الاتصال', 'WEB': 'الموقع الإلكتروني', 'IYT2': 'أدخل النص هنا',
    },
}

# ---------- الرسوم البيانية ----------
_CHARTS = {
    # الحلقة: البداية بالدرجات من الأعلى باتجاه عقارب الساعة؛ القيم حصص الشرائح كما تظهر في الأصل
    'budget': {'start': -5.5, 'segments': [{'value': 10, 'color': '#9EE393'}, {'value': 8.5, 'color': '#2E4857'},
                                           {'value': 58.6, 'color': '#336799'}, {'value': 22.9, 'color': '#85BBD7'}]},
    'kpiA': {'start': 0, 'segments': [{'value': 71, 'color': '#336799'}, {'value': 29, 'color': '#D0E0EC'}]},
    'kpiB': {'start': -50, 'segments': [{'value': 27.8, 'color': '#6F98B8'}, {'value': 72.2, 'color': '#D2DEE8'}]},
    'plan': {'start': 0, 'segments': [{'value': 58.3, 'color': '#336799'}, {'value': 23.1, 'color': '#85BBD7'},
                                      {'value': 10, 'color': '#C3C3C3'}, {'value': 8.6, 'color': '#2E4857'}]},
    'results': {'start': 0, 'segments': [{'value': 58.3, 'color': '#336799'}, {'value': 23.2, 'color': '#85BBD7'},
                                         {'value': 9.5, 'color': '#9EE393', 'explode': 12}, {'value': 9.1, 'color': '#C3C3C3'}]},
}


def _bars(cats):
    return {'max': 16, 'step': 4, 'categories': cats,
            'series': [{'color': '#336799', 'values': [4.3, 2.4, 3.5, 4.5]},
                       {'color': '#85BBD7', 'values': [2.4, 4.4, 1.8, 2.8]},
                       {'color': '#2E4857', 'values': [2.0, 2.0, 3.0, 5.0]}]}


JSON_BLOCKS = {'chart-data': {
    'en': dict(_CHARTS, bars=_bars(['M1', 'M2', 'M3', 'M4'])),
    'ar': dict(_CHARTS, bars=_bars(['الشهر 1', 'الشهر 2', 'الشهر 3', 'الشهر 4'])),
}}

EXTRA_SCRIPT = """  // ----- الرسوم من كتلة chart-data -----
  var CD = JSON.parse(document.getElementById('chart-data').textContent), NS = 'http://www.w3.org/2000/svg';
  function P(cx, cy, r, a) { a = a * Math.PI / 180; return [(cx + r * Math.sin(a)).toFixed(2), (cy - r * Math.cos(a)).toFixed(2)]; }
  function seg(cx, cy, ro, ri, a0, a1) {
    var l = (a1 - a0) > 180 ? 1 : 0, A = P(cx, cy, ro, a0), B = P(cx, cy, ro, a1), C = P(cx, cy, ri, a1), D = P(cx, cy, ri, a0);
    return 'M' + A + ' A' + ro + ' ' + ro + ' 0 ' + l + ' 1 ' + B + ' L' + C + ' A' + ri + ' ' + ri + ' 0 ' + l + ' 0 ' + D + ' Z';
  }
  // الحلقات: تُرسم باتجاه عقارب الساعة، والعربية تعكسها بصنف mir
  document.querySelectorAll('svg[data-donut]').forEach(function (svg) {
    var d = CD[svg.getAttribute('data-donut')]; if (!d) return;
    var vb = svg.viewBox.baseVal, cx = vb.width / 2, cy = vb.height / 2, ro = +svg.getAttribute('data-ro'), ri = +svg.getAttribute('data-ri');
    var tot = d.segments.reduce(function (s, g) { return s + g.value; }, 0), a = d.start || 0, out = '';
    d.segments.forEach(function (g) {
      var sw = g.value / tot * 360, dx = 0, dy = 0;
      if (sw >= 359.99) sw = 359.99;
      if (g.explode) { var m = P(0, 0, g.explode, a + sw / 2); dx = +m[0]; dy = +m[1]; }
      out += '<path d="' + seg(cx + dx, cy + dy, ro, ri, a, a + sw) + '" fill="' + g.color + '"/>';
      a += sw;
    });
    svg.innerHTML = out;
  });
  // الأعمدة المكدّسة: الفئة الأولى في جهة البداية، والمحور في جهة البداية
  document.querySelectorAll('svg[data-bars]').forEach(function (svg) {
    var d = CD[svg.getAttribute('data-bars')], W = 510, y0 = 255, k = (y0 - 12) / d.max, out = '';
    function X(x) { return RTL ? W - x : x; }
    for (var v = 0; v <= d.max; v += d.step) {
      var y = y0 - v * k;
      out += '<line x1="' + X(42) + '" x2="' + X(502) + '" y1="' + y + '" y2="' + y + '" stroke="#D9D9D9" stroke-width="1"/>';
      out += '<text x="' + X(28) + '" y="' + (y + 5.5) + '" text-anchor="' + (RTL ? 'start' : 'end') + '" font-size="15" fill="#595959">' + v + '</text>';
    }
    var cxs = [100, 214, 329, 443];
    d.categories.forEach(function (c, i) {
      var base = y0, cx = X(cxs[i] !== undefined ? cxs[i] : 100 + i * 114.3);
      d.series.forEach(function (s) { var h = s.values[i] * k; out += '<rect x="' + (cx - 30) + '" y="' + (base - h) + '" width="60" height="' + h + '" fill="' + s.color + '"/>'; base -= h; });
      out += '<text x="' + cx + '" y="' + (y0 + 30) + '" text-anchor="middle" font-size="16" fill="#595959">' + c + '</text>';
    });
    svg.innerHTML = out;
  });"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'marketing', 'icon': '📣',
    'name': 'حملة ترويجية تسويقية', 'nameEn': 'Marketing Promotion Campaign',
    'description': '18 شريحة لخطة حملة ترويجية: الجمهور والقنوات والجدول الزمني والميزانية والمؤشرات والنتائج',
    'descriptionEn': '18 slides for a promotion campaign plan: audience, channels, timeline, budget, KPIs and results',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'نظرة عامة على الحملة وأهدافها', 'titleEn': 'Campaign Overview & Objectives'},
        {'title': 'ملف الجمهور المستهدف', 'titleEn': 'Target Audience Profile'},
        {'title': 'عرض القيمة لدينا', 'titleEn': 'Our Value Proposition'},
        {'title': 'فرصة السوق', 'titleEn': 'Market Opportunity', 'needsData': True},
        {'title': 'قنوات التسويق', 'titleEn': 'Marketing Channels'},
        {'title': 'المفاهيم الإبداعية', 'titleEn': 'Creative Concepts'},
        {'title': 'الجدول الزمني والمراحل', 'titleEn': 'Timeline & Phases', 'needsData': True},
        {'title': 'الميزانية وتوزيع الموارد', 'titleEn': 'Budget & Resource Allocation', 'needsData': True},
        {'title': 'مؤشرات الأداء والنتائج المتوقعة', 'titleEn': 'KPIs and Expected Results', 'needsData': True},
        {'title': 'خطة القياس وإعداد التقارير', 'titleEn': 'Measurement & Reporting Plan', 'needsData': True},
        {'title': 'المخاطر واستراتيجيات التخفيف', 'titleEn': 'Risk & Mitigation Strategies'},
        {'title': 'الخطوات التالية وخطة الإطلاق', 'titleEn': 'Next Steps & Launch Plan'},
        {'title': 'نتائج الحملة', 'titleEn': 'Campaign Results', 'needsData': True},
        {'title': 'الخاتمة', 'titleEn': 'Conclusion'},
        {'title': 'ماذا يقول عملاؤنا', 'titleEn': 'What Our Customer Says'},
        {'title': 'شكرًا لكم وتواصل معنا', 'titleEn': 'Thank You'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والأشكال وغيّر النصوص والأرقام فقط؛ الرسوم الحلقية والأعمدة المكدّسة تُرسم من كتلة chart-data فعدّل قيمها هناك (ومن query_data عند طلب بيانات حقيقية).',
}
