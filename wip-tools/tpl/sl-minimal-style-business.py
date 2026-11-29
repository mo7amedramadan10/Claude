# -*- coding: utf-8 -*-
# نموذج «أعمال بأسلوب بسيط»: اثنتا عشرة شريحة بيضاء بلمسات زرقاء هادئة — غلاف بصورة مكتب مدوّرة وشبكة خطوط متدرّجة،
# جدول محتويات، لمحة عن الشركة، تعريف المشكلة، عرض القيمة، المنتجات والخدمات، آلية العمل، استراتيجية الدخول إلى السوق
# (قمم بقيم من chart-data)، المقاييس الرئيسية، دراسة حالة، خارطة طريق، ودعوة إلى اتخاذ إجراء.
KEY = 'sl-minimal-style-business'
TITLE = {'ar': 'عرض أعمال بأسلوب بسيط', 'en': 'Minimal Style Business Presentation'}
COMMENT = 'نموذج «أعمال بأسلوب بسيط»: خلفيات بيضاء وكتل زرقاء فاتحة (#D0DCEA)، عناوين بخط عريض يليه خط رفيع، صور مكتبية مقصوصة من الأصل، أيقونات خطية زرقاء، ورسم قمم استراتيجية الدخول إلى السوق من كتلة chart-data. الزخارف غير المتماثلة تنعكس في العربية بالصنف dec.'
VARS = ('--ink: #0D0D0D; --accent: #5981B4; --navy: #37557B; --light: #97B0CF; --pale: #D0DCEA; --gray: #D9D9D9; '
        '--acc-tx: #7593BD; --line: #44546A; --bg: #FFFFFF;')

A = '/templates/freeform/sl-minimal-style-business/assets/'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}


# ---------- أدوات التموضع ----------
def top_of(cap, size, lh):
    """أعلى صندوق النص بحيث يقع أعلى الحروف الكبيرة في السطر الأول عند cap (مقاييس Open Sans)."""
    return round(cap - (lh / 2 - 0.326 * size))


def T(cls, x, cap, w, key, size, lh, tag='p', extra=''):
    """صندوق نص مطلق: x بداية السطر في النسخة الإنجليزية (ينعكس تلقائيًا في العربية)."""
    return ('<%s class="%s" style="top:%dpx; inset-inline-start:%dpx; width:%dpx;%s">§%s§</%s>'
            % (tag, cls, top_of(cap, size, lh), x, w, extra, key, tag))


def body(x, cap, w, key):  # نص أساسي 20px
    return T('tx', x, cap, w, key, 20, 25.5)


def small(x, cap, w, key, extra=''):  # نص صغير 17.5px
    return T('sm', x, cap, w, key, 17.5, 22.5, extra=extra)


def hd(x, cap, w, key, cls='hk', extra=''):  # عنوان عنصر: hk أسود، hl أزرق رفيع
    return T(cls, x, cap, w, key, 24, 30, tag='h3', extra=extra)


def title(cap, size, lh, key, x=78, w=700, extra=''):
    return ('<h1 class="ttl" style="top:%dpx; inset-inline-start:%dpx; width:%dpx; font-size:%dpx; line-height:%spx;%s">§%s§</h1>'
            % (top_of(cap, size, lh), x, w, size, lh, extra, key))


def img(name, x, y, w, h, alt, extra=''):
    return ('<img class="ph" src="%s%s.jpg" alt="§%s§" style="top:%dpx; inset-inline-start:%dpx; width:%dpx; height:%dpx;%s">'
            % (A, name, alt, y, x, w, h, extra))


def box(x, y, w, h, extra):
    return '<div class="bx" style="top:%dpx; inset-inline-start:%dpx; width:%dpx; height:%dpx;%s"></div>' % (y, x, w, h, extra)


STYLE = """  .frame { color: var(--ink); }
  .frame p, .frame h1, .frame h2, .frame h3 { margin: 0; }
  .tx, .sm, .hk, .hl, .ttl, .bx, .ph, .ic, .dec { position: absolute; }
  .tx { font-size: 20px; line-height: 25.5px; }
  .sm { font-size: 17.5px; line-height: 22.5px; }
  .hk { font-size: 24px; line-height: 30px; font-weight: 400; }
  .hl { font-size: 24px; line-height: 30px; font-weight: 400; color: var(--acc-tx); letter-spacing: -0.2px; }
  /* خط Tajawal أصغر بصريًا من Open Sans فتُكبَّر النصوص العربية قليلًا */
  html[lang="ar"] .tx { font-size: 21.5px; } html[lang="ar"] .sm { font-size: 19px; }
  html[lang="ar"] .hk, html[lang="ar"] .hl { font-size: 25px !important; letter-spacing: 0; }
  /* خط Tajawal يرفع خط الأساس عن Open Sans، فتُنزَل العناوين والأرقام الكبيرة قليلًا لتطابق مواضع الأصل */
  html[lang="ar"] .ttl { transform: translateY(8px); }
  html[lang="ar"] .s5 .stat, html[lang="ar"] .s7 .num, html[lang="ar"] .s10 .num, html[lang="ar"] .s11 .yr, html[lang="ar"] .s12 .big { transform: translateY(10px); }
  html[lang="ar"] .s9 .pct { transform: translateY(5px); }
  .ttl { font-weight: 300; color: #000; }
  .ttl b { font-weight: 700; letter-spacing: -0.5px; }
  html[lang="ar"] .ttl b { font-weight: 800; letter-spacing: 0; }
  html[lang="ar"] .ttl { font-weight: 400; }
  .ph { object-fit: cover; display: block; }
  .ic svg { width: 100%; height: 100%; }
  html[dir="rtl"] .dec, html[dir="rtl"] .flip { transform: scaleX(-1); }
  .hr { position: absolute; height: 0; border-top: 1px solid #000; }
  .vl { position: absolute; width: 0; border-inline-start: 1px solid #000; }
  /* الغلاف */
  .s1 .logo { position: absolute; top: 58px; inset-inline-start: 77px; width: 73px; height: 79px; color: var(--accent); }
  .s1 .lgt { position: absolute; top: 76px; inset-inline-start: 181px; font-size: 17px; line-height: 23px; letter-spacing: 1.5px; }
  html[lang="ar"] .s1 .lgt { letter-spacing: 0; font-size: 18px; }
  .s1 .k1 { position: absolute; top: 342px; inset-inline-start: 78px; font-size: 52px; line-height: 60px; font-weight: 700; color: var(--gray); white-space: nowrap; }
  .s1 .k2 { position: absolute; top: 404px; inset-inline-start: 79px; font-size: 69px; line-height: 76px; font-weight: 700; color: var(--accent); white-space: nowrap; }
  .s1 .k3 { position: absolute; top: 496px; inset-inline-start: 78px; font-size: 33px; line-height: 40px; letter-spacing: 1.2px; white-space: nowrap; }
  html[lang="ar"] .s1 .k1, html[lang="ar"] .s1 .k2 { font-weight: 800; }
  html[lang="ar"] .s1 .k3 { letter-spacing: 0; }
  .s1 .grid { position: absolute; top: 262px; inset-inline-start: 826px; width: 454px; height: 458px; }
  .s1 .go { position: absolute; top: 537px; inset-inline-start: 588px; width: 100px; height: 47px; border-radius: 24px; background: #000; color: #fff; }
  .s1 .go svg { position: absolute; top: 12px; inset-inline-start: 58px; width: 23px; height: 23px; }
  /* جدول المحتويات */
  .s2 .toc { position: absolute; top: 348px; margin: 0; padding: 0; list-style: none; }
  .s2 .toc li { display: flex; justify-content: space-between; align-items: baseline; height: 55.25px; font-size: 20px; line-height: 26px; }
  .s2 .toc .n { font-size: 17px; }
  /* عرض القيمة */
  .s5 .ib { position: absolute; width: 56px; height: 56px; border: 1px solid var(--line); border-radius: 7px; background: #F6F8FB; color: var(--accent); padding: 9px; }
  .s5 .ttl span { display: block; }
  .s5 .stat { position: absolute; top: 538px; font-size: 41px; line-height: 48px; font-weight: 700; color: var(--accent); }
  .s5 .back { position: absolute; top: 568px; inset-inline-start: 698px; width: 42px; height: 42px; border-radius: 50%; border: 1px solid var(--line); background: var(--pale); padding: 9px; }
  /* آلية العمل */
  .s7 .num { position: absolute; top: 416px; font-size: 45px; line-height: 54px; font-weight: 300; color: var(--accent); text-align: end; }
  .s7 .vl { top: 415px; height: 240px; border-color: var(--line); }
  .s7 .arr { position: absolute; top: 425px; width: 36px; height: 36px; color: var(--accent); }
  /* استراتيجية الدخول إلى السوق */
  .s8 #gtm { position: absolute; top: 190px; inset-inline-start: 0; width: 1280px; height: 260px; }
  .s8 #gtm text { font-family: var(--font); font-weight: 700; font-size: 22px; fill: #000; }
  .s8 .flow { position: absolute; top: 500px; inset-inline-start: 0; width: 1280px; height: 32px; }
  .s8 .hk, .s8 .sm { text-align: center; }
  /* المقاييس */
  .s9 .pill { position: absolute; width: 173px; height: 37px; border: 1px solid var(--line); border-radius: 19px; font-size: 17px; line-height: 35px; text-align: center; }
  .s9 .pct { position: absolute; width: 120px; font-size: 30px; line-height: 36px; color: #3B5A86; text-align: end; }
  .s9 .bar { position: absolute; width: 231px; border-radius: 18px; }
  .s9 .val { position: absolute; width: 140px; font-size: 23px; line-height: 30px; text-align: center; }
  /* دراسة الحالة */
  .s10 .num { position: absolute; font-size: 56px; line-height: 60px; font-weight: 300; color: var(--navy); }
  /* خارطة الطريق */
  .s11 .axis { position: absolute; top: 366px; inset-inline-start: 146px; width: 1009px; height: 0; border-top: 1.5px solid #5A7090; }
  .s11 .end { position: absolute; top: 361px; inset-inline-start: 1149px; width: 12px; height: 12px; border-radius: 50%; background: var(--accent); }
  .s11 .cir { position: absolute; top: 333px; width: 68px; height: 68px; border-radius: 50%; color: #fff; padding: 17px; }
  .s11 .yr { position: absolute; top: 311px; font-size: 36px; line-height: 44px; font-weight: 700; color: var(--accent); }
  .s11 .li { position: absolute; width: 228px; display: flex; justify-content: space-between; align-items: center; font-size: 17.5px; line-height: 22.5px; }
  .s11 .li svg { flex: none; width: 15px; height: 15px; color: #4F6283; }
  html[dir="rtl"] .s11 .li svg.h { transform: scaleX(-1); }
  /* الدعوة إلى إجراء */
  .s12 .tl { position: absolute; top: 293px; inset-inline-start: 83px; width: 0; height: 351px; border-inline-start: 1px solid #A9B8CB; }
  .s12 .dot { position: absolute; inset-inline-start: 77px; width: 12px; height: 12px; border-radius: 50%; background: var(--light); }
  .s12 .big { position: absolute; top: 178px; inset-inline-start: 834px; font-size: 62px; line-height: 70px; font-weight: 300; }"""

# ---------- الأيقونات ----------
SV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
ICONS = {
    'news': SV + '<rect x="3.5" y="3" width="14" height="18" rx="1"/><path d="M17.5 7h3v12.5a1.5 1.5 0 0 1-3 0"/><rect x="6" y="6" width="4" height="4" fill="currentColor"/><path d="M11.5 6.5h3.5M11.5 9.5h3.5M6 13h9M6 16h4M12 15.5h3v3h-3z"/><path d="M6 18.5h4"/></svg>',
    'calc': SV + '<rect x="3.5" y="3.5" width="17" height="17" rx="1.5"/><path d="M12 3.5v17M3.5 12h17M7.8 5.8v4M5.8 7.8h4M14.3 7.8h4M6.2 14.4l3.2 3.2M9.4 14.4l-3.2 3.2M14.3 15h4M14.3 17.3h4"/></svg>',
    'plant': SV + '<path d="M2.5 15.5h3.2l3.2 1.6h4.2a1.2 1.2 0 0 1 0 2.4H9.5" /><path d="M5.7 15.5v5.3M5.7 20.4h4.5l7.5-3.3c1-.5 2.6-.9 3.3-1.9.4-.6-.2-1.4-1-1.1l-5.5 2.1"/><path d="M12.5 13.5V8.5" /><path d="M12.5 9.5c0-3 2-4.8 5.5-4.8 0 3.2-2 4.8-5.5 4.8z" fill="currentColor"/><path d="M12.5 10.3c0-2.6-1.7-4-4.6-4 0 2.6 1.6 4 4.6 4z" fill="currentColor"/></svg>',
    'people': SV + '<circle cx="11" cy="9.5" r="3.3"/><path d="M13.4 11.9 16 14.5" stroke-width="2.2"/><circle cx="5.2" cy="7" r="2" fill="currentColor"/><circle cx="18.8" cy="7" r="2" fill="currentColor"/><path d="M1.8 13.5c.4-2.2 1.8-3.4 3.4-3.4 1 0 1.8.4 2.4 1M22.2 13.5c-.4-2.2-1.8-3.4-3.4-3.4" /><path d="M5 20.5c.4-2.8 3-4.3 6-4.3s5.6 1.5 6 4.3z" fill="currentColor"/></svg>',
    'arrow_dr': '<svg viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M3 3 32 32M32 14v18H14"/></svg>',
    'chev': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5l6.5 7L5 19M12.5 5l6.5 7-6.5 7"/></svg>',
    'left': '<svg viewBox="0 0 24 24" fill="none" stroke="#000" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12H4M10 5.5 3.5 12l6.5 6.5"/></svg>',
    'ufo': SV + '<ellipse cx="12" cy="13" rx="9" ry="3.2"/><path d="M7.2 11.2C7.6 8 9.5 6.5 12 6.5s4.4 1.5 4.8 4.7"/><path d="M8 18.3 7 20.5M12 18.8v2.2M16 18.3l1 2.2"/><circle cx="8" cy="13.2" r=".6" fill="currentColor"/><circle cx="12" cy="13.8" r=".6" fill="currentColor"/><circle cx="16" cy="13.2" r=".6" fill="currentColor"/></svg>',
    'flower': SV + '<circle cx="12" cy="12" r="2.4"/><circle cx="12" cy="6" r="2.6"/><circle cx="12" cy="18" r="2.6"/><circle cx="6" cy="12" r="2.6"/><circle cx="18" cy="12" r="2.6"/><circle cx="7.8" cy="7.8" r="2.4"/><circle cx="16.2" cy="7.8" r="2.4"/><circle cx="7.8" cy="16.2" r="2.4"/><circle cx="16.2" cy="16.2" r="2.4"/></svg>',
    'folder': SV + '<path d="M13 19.5H3.5v-14h6l2 2.3h9v4.7"/><rect x="14.5" y="15" width="6.5" height="5" rx=".8"/><path d="M16 15v-1.6a1.75 1.75 0 0 1 3.5 0V15"/></svg>',
    'squares': SV + '<rect x="3" y="3" width="11" height="11"/><rect x="10" y="10" width="11" height="11"/><path d="M10 14l4-4M10 12l2-2M12 14l2-2M3 8l5-5M3 12l9-9M7 14l7-7M14 17l3-3M14 21l7-7M18 21l3-3"/></svg>',
    'up': '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 14.5V1.8M2.8 7 8 1.8 13.2 7"/></svg>',
    'lft': '<svg class="h" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.5 8H1.8M7 2.8 1.8 8 7 13.2"/></svg>',
    'rgt': '<svg class="h" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M1.5 8h12.7M9 2.8 14.2 8 9 13.2"/></svg>',
}

GLOBAL_DEFS = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
               '<linearGradient id="msb-grid" gradientUnits="userSpaceOnUse" x1="60" y1="0" x2="454" y2="458">'
               '<stop offset="0" stop-color="#F7F9FC"/><stop offset=".55" stop-color="#D6DFEA"/><stop offset="1" stop-color="#AFBFD4"/></linearGradient>'
               '</defs></svg>')

# شعار عام: مربع مدوّر مفرَّغ بزوايا غير منتظمة (كما في الأصل)
LOGO = ('<svg class="logo dec" viewBox="0 0 73 79" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="'
        'M11 5C30-1 58 1 67 9c7 16 7 43 0 59C52 79 22 80 9 73 2 58 0 26 3 13c1-4 4-7 8-8z'
        'M19 18c14-4 32-3 38 1 3 13 3 30-1 40-11 7-29 7-39 2-4-11-4-31-2-39 0-2 2-3 4-4z"/></svg>')


def grid():
    lines = ''.join('<rect x="%d" y="0" width="6" height="458"/>' % x for x in (0, 144, 288, 432))
    lines += ''.join('<rect x="0" y="%d" width="454" height="6"/>' % y for y in (0, 144, 288, 432))
    return '<svg class="grid dec" viewBox="0 0 454 458" aria-hidden="true"><g fill="url(#msb-grid)">' + lines + '</g></svg>'


def toc(x, w, ids):
    return ('<ol class="toc" style="inset-inline-start:%dpx; width:%dpx">' % (x, w)
            + ''.join('<li><span>§C%d§</span><span class="n">§N%d§</span></li>' % (i, i) for i in ids) + '</ol>')


def iconbox(x, y, name):
    return '<div class="ib" style="top:%dpx; inset-inline-start:%dpx">%s</div>' % (y, x, ICONS[name])


def s7col(i, x, num_end):
    return ('<div class="vl" style="inset-inline-start:%dpx"></div>' % x
            + '<div class="arr dec" style="inset-inline-start:%dpx">%s</div>' % (x + 31, ICONS['arrow_dr'])
            + '<p class="num" style="inset-inline-start:%dpx; width:%dpx">0%d</p>' % (x + 31, num_end - x - 31, i)
            + hd(x + 31, 512, 140, 'PH', extra=' font-size:22.5px;')
            + body(x + 31, 588, 322, 'PB4'))


def s9item(y, k):  # y: أعلى الحبة
    return ('<p class="pill" style="top:%dpx; inset-inline-start:77px">§EDIT§</p>' % y
            + '<p class="pct" style="top:%dpx; inset-inline-start:288px">§PCT%d§</p>' % (y, k)
            + body(77, y + 57, 342, 'PB2'))


def s11col(x, cx, color, icon, yr):
    return ('<div class="cir" style="inset-inline-start:%dpx; background:%s">%s</div>' % (cx - 34, color, ICONS[icon])
            + '<p class="yr" style="inset-inline-start:%dpx">§%s§</p>' % (cx + 50, yr)
            + hd(x, 435, 240, 'EDIT')
            + small(x, 484, 232, 'PB3')
            + ''.join('<p class="li" style="top:%dpx; inset-inline-start:%dpx"><span>§L%d§</span>%s</p>'
                      % (top_of(cap, 17.5, 22.5), x, n, ICONS[ic]) for n, (cap, ic) in enumerate(((571, 'up'), (604, 'lft'), (638, 'rgt')), 1)))


SLIDES = [
    # 1) الغلاف
    '\n    ' + grid()
    + '\n    ' + img('office', 726, 137, 439, 513, 'ALT1', ' border-radius: 24px;')
    + '\n    ' + LOGO + '<p class="lgt">§LOGO§</p>'
    + '\n    <p class="k1">§K1§</p><h1 class="k2">§K2§</h1><p class="k3">§K3§</p>'
    + '\n    ' + body(77, 561, 520, 'SUB')
    + '\n    <div class="go"><span class="dec" style="position:absolute; inset:0">' + ICONS['chev'] + '</span></div>\n  ',
    # 2) جدول المحتويات
    '\n    ' + img('team-laptop', 450, 74, 766, 646, 'ALT2').replace('class="ph"', 'class="ph flip"')
    + '\n    ' + box(159, 171, 864, 478, ' background: var(--pale);')
    + '\n    ' + title(238, 45, 56, 'T2', x=222, w=760)
    + '\n    ' + toc(222, 346, range(1, 6)) + toc(622, 350, range(6, 11)) + '\n  ',
    # 3) لمحة عن الشركة
    '\n    ' + box(658, 0, 175, 720, ' background: var(--pale);')
    + '\n    ' + img('meeting', 350, 76, 390, 480, 'ALT3')
    + '\n    ' + hd(65, 191, 140, 'EDIT2', cls='hl', extra=' line-height:32px;')
    + '\n    ' + body(65, 272, 260, 'PB1')
    + ''.join('\n    ' + hd(871, 102 + 143 * i, 340, 'EDIT', cls='hl') + body(871, 148 + 143 * i, 338, 'PB2') for i in range(4))
    + '\n    ' + title(605, 45, 56, 'T3', x=65, w=600) + '\n  ',
    # 4) تعريف المشكلة
    '\n    ' + title(106, 57, 77, 'T4')
    + '\n    ' + body(77, 306, 482, 'PB5')
    + '\n    ' + img('desk', 658, 101, 550, 277, 'ALT4', ' border-radius: 16px;')
    + '\n    <div class="hr" style="top:441px; inset-inline-start:77px; width:1118px"></div>'
    + ''.join('\n    ' + hd(x, 510, 260, 'EDIT', cls='hl') + small(x, 555, 234, 'PB3') for x in (77, 367, 658, 948)) + '\n  ',
    # 5) عرض القيمة
    ''.join('\n    ' + iconbox(x, y, ic) + hd(x, y + 87, 260, 'EDIT') + small(x, y + 132, 234, 'PB3')
            for (x, y, ic) in ((88, 145, 'news'), (386, 145, 'calc'), (88, 424, 'plant'), (386, 424, 'people')))
    + '\n    <h1 class="ttl" style="top:107px; inset-inline-start:690px; width:560px"><b style="display:block; font-size:66px; line-height:76px">§T5A§</b>'
      '<span style="display:block; font-size:57px; line-height:69px; margin-top:4px">§T5B§</span></h1>'
    + '\n    ' + body(690, 421, 508, 'PB8')
    + '\n    <div class="back dec">' + ICONS['left'] + '</div>'
    + '\n    <p class="stat" style="inset-inline-start:817px">§ST1§</p><p class="stat" style="inset-inline-start:1021px">§ST2§</p>'
    + '\n    ' + body(818, 595, 176, 'STX') + body(1022, 595, 176, 'STX') + '\n  ',
    # 6) المنتجات والخدمات
    '\n    ' + box(0, 0, 762, 720, ' background: var(--pale);')
    + '\n    ' + title(108, 60, 69, 'T6')
    + '\n    ' + img('p1', 77, 313, 191, 133, 'ALT5') + img('p2', 650, 313, 192, 133, 'ALT5')
    + img('p3', 77, 516, 191, 134, 'ALT5') + img('p4', 650, 516, 192, 134, 'ALT5')
    + ''.join('\n    ' + hd(x, cap, 260, 'EDIT') + body(x, cap + 46, 266, 'PB3') for x in (324, 898) for cap in (323, 527)) + '\n  ',
    # 7) آلية العمل
    '\n    ' + title(110, 60, 80, 'T7')
    + '\n    ' + T('hk', 787, 123, 420, 'EYT', 21.5, 26, tag='h3', extra=' font-size:21.5px; line-height:26px;') + small(787, 165, 422, 'PB4')
    + '\n    <div class="hr" style="top:233px; inset-inline-start:787px; width:380px"></div>'
    + '\n    ' + T('hk', 787, 265, 420, 'EYT', 21.5, 26, tag='h3', extra=' font-size:21.5px; line-height:26px;') + small(787, 307, 422, 'PB4')
    + ''.join('\n    ' + s7col(i, x, e) for i, (x, e) in enumerate(((77, 397), (453, 785), (830, 1160)), 1))
    + '\n    <div class="vl" style="inset-inline-start:1200px"></div>\n  ',
    # 8) استراتيجية الدخول إلى السوق
    '\n    ' + title(107, 56, 70, 'T8', w=1000)
    + '\n    <svg id="gtm" viewBox="0 0 1280 260" aria-label="§ALT6§"></svg>'
    + '\n    <svg class="flow dec" viewBox="0 0 1280 32" aria-hidden="true"><g stroke="#000" stroke-width="1.2" stroke-dasharray="3 3" fill="none">'
      '<path d="M183 16H472M509 16H784M821 16H1096"/></g><g fill="#000"><path d="M480 16l-8-4v8zM792 16l-8-4v8zM1104 16l-8-4v8z"/></g>'
      '<g fill="#97B0CF"><circle cx="167" cy="16" r="13.5"/><circle cx="493" cy="16" r="13.5"/><circle cx="805" cy="16" r="13.5"/><circle cx="1117" cy="16" r="13.5"/></g></svg>'
    + ''.join('\n    ' + hd(c - 130, 557, 260, 'EDIT') + small(c - 120, 593, 240, 'PB3') for c in (168, 493, 805, 1118)) + '\n  ',
    # 9) المقاييس الرئيسية والأداء
    '\n    ' + title(109, 60, 68, 'T9')
    + '\n    ' + s9item(390, 1) + '\n    ' + s9item(562, 2)
    + '\n    <div class="bar" style="top:582px; inset-inline-start:506px; height:110px; background:var(--light)"></div>'
      '<div class="bar" style="top:445px; inset-inline-start:754px; height:247px; background:var(--gray)"></div>'
      '<div class="bar" style="top:320px; inset-inline-start:1003px; height:372px; background:var(--light)"></div>'
    + '\n    <p class="val" style="top:621px; inset-inline-start:570px">§V1§</p><p class="val" style="top:488px; inset-inline-start:806px">§V2§</p>'
      '<p class="val" style="top:375px; inset-inline-start:1063px">§V3§</p>'
    + '\n    <div class="vl" style="top:503px; inset-inline-start:698px; height:140px"></div><div class="vl" style="top:373px; inset-inline-start:942px; height:143px"></div>'
      '<div class="vl" style="top:262px; inset-inline-start:1189px; height:146px"></div>'
    + '\n    ' + small(532, 528, 110, 'EYT2') + small(779, 387, 110, 'EYT2') + small(1033, 268, 110, 'EYT2') + '\n  ',
    # 10) دراسة حالة
    '\n    ' + box(546, 70, 667, 650, ' background: var(--pale);')
    + '\n    ' + title(177, 60, 70, 'T10', w=460)
    + '\n    ' + body(611, 143, 560, 'PB6')
    + '\n    ' + img('case-team', 66, 360, 574, 290, 'ALT7')
    + '\n    <p class="num" style="top:393px; inset-inline-start:692px">§NUM1§</p><p class="num" style="top:550px; inset-inline-start:692px">§NUM2§</p>'
    + '\n    ' + hd(787, 385, 390, 'EDIT') + body(787, 427, 386, 'PB7')
    + '\n    <div class="hr" style="top:505px; inset-inline-start:787px; width:380px"></div>'
    + '\n    ' + hd(787, 542, 390, 'EDIT') + body(787, 585, 386, 'PB7') + '\n  ',
    # 11) خارطة الطريق
    '\n    ' + title(108, 60, 69, 'T11')
    + '\n    <div class="axis"></div><div class="end"></div>'
    + ''.join('\n    ' + s11col(x, cx, col, ic, 'Y%d' % n) for n, (x, cx, col, ic) in enumerate(
        ((77, 112, '#2A405D', 'ufo'), (364, 397, '#385778', 'flower'), (648, 683, '#7697C2', 'folder'), (934, 968, '#A3BAD7', 'squares')), 1)) + '\n  ',
    # 12) دعوة إلى اتخاذ إجراء
    '\n    ' + box(736, 0, 544, 720, ' background: var(--pale);')
    + '\n    ' + title(108, 60, 69, 'T12')
    + '\n    <div class="tl"></div>' + ''.join('<div class="dot" style="top:%dpx"></div>' % (y - 6) for y in (342, 466, 590))
    + ''.join('\n    ' + hd(142, cap, 400, 'EDIT') + body(142, cap + 43, 392, 'PB7') for cap in (301, 425, 549))
    + '\n    <p class="big">§BIG§</p>' + body(835, 270, 388, 'PB7')
    + '\n    ' + img('woman-laptop', 640, 360, 576, 290, 'ALT8') + '\n  ',
]

JSON_BLOCKS = {'chart-data': {
    'labels': ['1', '2', '3', '4'],
    'values': [80, 80, 85, 50],
    'centers': [336, 544, 743, 943],
    'colors': ['#37557B', '#5981B4', '#97B0CF', '#D0DCEA'],
    'unit': '%',
}}

EXTRA_SCRIPT = """  // رسم قمم استراتيجية الدخول إلى السوق من كتلة chart-data، وارتفاع القمة يتبع القيمة، والفئة الأولى في جهة البداية.
  function drawPeaks() {
    var svg = document.getElementById('gtm'); if (!svg) return;
    var d = JSON.parse(document.getElementById('chart-data').textContent);
    var NS = 'http://www.w3.org/2000/svg', base = 253, half = 195, out = '';
    var X = function (x) { return RTL ? 1280 - x : x; };
    var shapes = [], labels = [];
    for (var i = 0; i < d.values.length; i++) {
      var v = d.values[i], c = d.centers[i], h = 50 + 1.48 * v, top = base - h;
      var p = 'M' + X(c - half) + ',' + base
        + ' C' + X(c - 110) + ',' + (base - 8) + ' ' + X(c - 28) + ',' + (top + 62) + ' ' + X(c - 6) + ',' + (top + 7)
        + ' Q' + X(c) + ',' + (top - 4) + ' ' + X(c + 6) + ',' + (top + 7)
        + ' C' + X(c + 28) + ',' + (top + 62) + ' ' + X(c + 110) + ',' + (base - 8) + ' ' + X(c + half) + ',' + base + ' Z';
      shapes.push('<path d="' + p + '" fill="' + d.colors[i] + '"/>');
      labels.push('<text x="' + X(c) + '" y="' + (top - 35) + '" text-anchor="middle">' + v + d.unit + '</text>');
    }
    // القمم الأولى فوق التالية كما في الأصل، لذلك تُرسم بالعكس
    out = shapes.reverse().join('') + '<rect x="96" y="' + (base - 1) + '" width="1088" height="2" fill="#000"/>' + labels.join('');
    svg.innerHTML = out;
  }
  drawPeaks();"""

LOREM_AR = 'هذا نص توضيحي. أضف النص المطلوب هنا.'
STR = {
    'ar': {
        'LOGO': 'ضع شعار<br>شركتك هنا', 'K1': 'الأسلوب البسيط', 'K2': 'للأعمال', 'K3': 'قالب عرض تقديمي', 'SUB': LOREM_AR,
        'T2': '<b>جدول المحتويات</b> شريحة',
        'C1': '<bdi dir="ltr">01.</bdi> هذا نص توضيحي', 'C2': '<bdi dir="ltr">02.</bdi> أضف النص المطلوب هنا', 'C3': '<bdi dir="ltr">03.</bdi> يمكنك إضافة نص توضيحي',
        'C4': '<bdi dir="ltr">04.</bdi> هذا نص توضيحي', 'C5': '<bdi dir="ltr">05.</bdi> أضف نصك هنا', 'C6': '<bdi dir="ltr">06.</bdi> أضف نصك هنا',
        'C7': '<bdi dir="ltr">07.</bdi> يمكنك إضافة نص توضيحي', 'C8': '<bdi dir="ltr">08.</bdi> أضف النص المطلوب هنا', 'C9': '<bdi dir="ltr">09.</bdi> هذا نص توضيحي',
        'C10': '<bdi dir="ltr">10.</bdi> يمكنك إضافة نص توضيحي',
        'N1': '3', 'N2': '11', 'N3': '15', 'N4': '20', 'N5': '20', 'N6': '24', 'N7': '33', 'N8': '34', 'N9': '35', 'N10': '35',
        'EDIT': 'حرّر النص هنا', 'EDIT2': 'حرّر نصك<br>هنا', 'EYT': 'حرّر نصك هنا', 'EYT2': 'حرّر نصك<br>هنا', 'PH': 'حرّر نصك<br>هنا',
        'PB1': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا.',
        'PB2': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص.',
        'PB3': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'PB4': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
        'PB5': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي.',
        'PB8': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي.',
        'PB6': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي. هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'PB7': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'T3': '<b>لمحة عن الشركة</b> شريحة',
        'T4': '<b>تعريف المشكلة</b><br>شريحة عرض تقديمي',
        'T5A': 'عرض<br>القيمة', 'T5B': 'شريحة عرض تقديمي',
        'ST1': '<bdi dir="ltr">23+</bdi>', 'ST2': '<bdi dir="ltr">10+</bdi>', 'STX': 'أضف النص المطلوب هنا.',
        'T6': '<b>المنتجات والخدمات</b><br>شريحة عرض تقديمي',
        'T7': '<b>آلية عملنا</b><br>شريحة عرض تقديمي',
        'T8': '<b>استراتيجية الدخول إلى السوق</b> شريحة',
        'T9': '<b>المقاييس الرئيسية</b><br><b>والأداء</b> شريحة',
        'PCT1': '<bdi dir="ltr">40%</bdi>', 'PCT2': '<bdi dir="ltr">60%</bdi>',
        'V1': '<bdi dir="ltr">$2B</bdi>', 'V2': '<bdi dir="ltr">$15B</bdi>', 'V3': '<bdi dir="ltr">$70B</bdi>',
        'T10': '<b>دراسة حالة</b><br>شريحة', 'NUM1': '01', 'NUM2': '02',
        'T11': '<b>خارطة الطريق</b><br>أو الجدول الزمني',
        'Y1': '2030', 'Y2': '2031', 'Y3': '2032', 'Y4': '2033',
        'L1': 'هذا نص توضيحي', 'L2': 'أضف نصك هنا', 'L3': 'يمكنك إضافة نص توضيحي',
        'T12': '<b>دعوة إلى اتخاذ إجراء</b><br>شريحة عرض تقديمي', 'BIG': '<bdi dir="ltr">20%</bdi>',
        'ALT1': 'مكتب حديث بتصميم بسيط', 'ALT2': 'فريق عمل يناقش أمام حاسوب محمول', 'ALT3': 'اجتماع فريق حول طاولة',
        'ALT4': 'حاسوب محمول ودفتر وكوب قهوة على مكتب', 'ALT5': 'صورة منتج أو خدمة', 'ALT6': 'رسم قمم بنسب مراحل الدخول إلى السوق',
        'ALT7': 'فريق يراجع مستندات دراسة الحالة', 'ALT8': 'موظفة تعمل على حاسوب محمول',
    },
    'en': {
        'LOGO': 'YOUR COMPANY<br>LOGO HERE', 'K1': 'MINIMAL STYLE', 'K2': 'BUSINESS', 'K3': 'PRESENTATION TEMPLATE',
        'SUB': 'This is a sample text. Insert your desired text here.',
        'T2': '<b>Table of Contents</b> Slide',
        'C1': '01. This is a sample text', 'C2': '02. Insert your desired text here', 'C3': '03. You can add sample text',
        'C4': '04. This is a sample text', 'C5': '05. Insert your text here', 'C6': '06. Insert your text here',
        'C7': '07. You can add sample text', 'C8': '08. Insert your desired text here', 'C9': '09. This is a sample text',
        'C10': '10. You can add sample text',
        'N1': '3', 'N2': '11', 'N3': '15', 'N4': '20', 'N5': '20', 'N6': '24', 'N7': '33', 'N8': '34', 'N9': '35', 'N10': '35',
        'EDIT': 'Edit Text Here', 'EDIT2': 'Edit Your<br>Text Here', 'EYT': 'Edit Your Text Here', 'EYT2': 'Edit Your<br>Text Here', 'PH': 'Edit Your<br>Text Here',
        'PB1': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here.',
        'PB2': 'This is a sample text. Insert your desired text here. You can add text.',
        'PB3': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'PB4': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
        'PB5': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text..',
        'PB8': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text.',
        'PB6': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text. This is a sample text. Insert your desired text here. You can add sample text.',
        'PB7': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'T3': '<b>Company Snapshot</b> Slide',
        'T4': '<b>Problem Definition</b><br>Presentation Slide',
        'T5A': 'Value<br>Proposition', 'T5B': 'Presentation Slide',
        'ST1': '23+', 'ST2': '10+', 'STX': 'Insert your desired text here.',
        'T6': '<b>Products &amp; Services</b><br>Presentation Slide',
        'T7': '<b>Our Process</b><br>Presentation Slide',
        'T8': '<b>Go-to-Market Strategy</b> Slide',
        'T9': '<b>Key Metrics &amp;</b><br><b>Performance</b> Slide',
        'PCT1': '40%', 'PCT2': '60%',
        'V1': '$2B', 'V2': '$15B', 'V3': '$70B',
        'T10': '<b>Case Study</b><br>Slide', 'NUM1': '01', 'NUM2': '02',
        'T11': '<b>Roadmap</b><br>or Timeline',
        'Y1': '2030', 'Y2': '2031', 'Y3': '2032', 'Y4': '2033',
        'L1': 'This is a sample text', 'L2': 'Insert your text here', 'L3': 'You can add sample text',
        'T12': '<b>Call to Action</b><br>Presentation Slide', 'BIG': '20%',
        'ALT1': 'Modern minimal office', 'ALT2': 'Team discussing around a laptop', 'ALT3': 'Team meeting around a table',
        'ALT4': 'Laptop, notebook and coffee cup on a desk', 'ALT5': 'Product or service photo', 'ALT6': 'Peaks chart of go-to-market stage percentages',
        'ALT7': 'Team reviewing case study documents', 'ALT8': 'Professional working on a laptop',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '💼',
    'name': 'أعمال بأسلوب بسيط', 'nameEn': 'Minimal Style Business',
    'description': 'اثنتا عشرة شريحة أعمال بسيطة: غلاف، محتويات، لمحة، مشكلة، قيمة، خدمات، آلية، سوق، مقاييس، حالة، خارطة، ودعوة',
    'descriptionEn': 'Twelve minimal business slides: cover, contents, snapshot, problem, value, services, process, GTM, metrics, roadmap, CTA',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'لمحة عن الشركة', 'titleEn': 'Company Snapshot'},
        {'title': 'تعريف المشكلة', 'titleEn': 'Problem Definition'},
        {'title': 'عرض القيمة', 'titleEn': 'Value Proposition', 'needsData': True},
        {'title': 'المنتجات والخدمات', 'titleEn': 'Products & Services'},
        {'title': 'آلية عملنا', 'titleEn': 'Our Process'},
        {'title': 'استراتيجية الدخول إلى السوق', 'titleEn': 'Go-to-Market Strategy', 'needsData': True},
        {'title': 'المقاييس الرئيسية والأداء', 'titleEn': 'Key Metrics & Performance', 'needsData': True},
        {'title': 'دراسة حالة', 'titleEn': 'Case Study'},
        {'title': 'خارطة الطريق أو الجدول الزمني', 'titleEn': 'Roadmap or Timeline'},
        {'title': 'دعوة إلى اتخاذ إجراء', 'titleEn': 'Call to Action', 'needsData': True},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والمواضع وغيّر النصوص والأرقام فقط؛ قمم شريحة استراتيجية الدخول إلى السوق تُرسم من كتلة chart-data (values بالنسب) فعدّل القيم هناك.',
}
