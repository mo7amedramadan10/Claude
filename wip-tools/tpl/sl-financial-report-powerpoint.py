# -*- coding: utf-8 -*-
# نموذج «التقرير المالي»: 11 شريحة بهوية بنفسجية (كحلي #271F48 → برقوقي #6B3164 → أرجواني #B41265 → وردي #E7D0D6)
# على خلفيات رمادية #F2F2F2: غلاف بصورة مدينة، ملخص تنفيذي، توزيع الإيرادات (رسم حلقي من chart-data)،
# تحليل المصروفات، قائمة الأرباح والخسائر، ملخص الميزانية (شريط مكدّس من chart-data-2)، التدفق النقدي،
# النسب المالية، المقارنة السنوية، التوقعات المالية، وشريحة ختام.

KEY = 'sl-financial-report-powerpoint'
TITLE = {'ar': 'التقرير المالي', 'en': 'Financial Report'}
COMMENT = 'نموذج «التقرير المالي»: كتل بتدرّج كحلي/برقوقي بزوايا مقصوصة (الأصناف cut-*) وأشرطة عناوين بتدرّج برقوقي/أرجواني؛ كل الإحداثيات مطلقة 1280×720 بخصائص منطقية فتنعكس العربية تلقائيًا؛ الرسم الحلقي والشريط المكدّس يُرسمان من كتلتي chart-data وchart-data-2.'
VARS = '--ink: #000000; --ink-2: #404040; --ink-3: #595959; --accent: #B41265; --navy: #271F48; --plum: #6B3164; --mag: #B41265; --pink: #E7D0D6; --gray: #F2F2F2; --line: #D9D9D9; --green: #6AA84F; --bg: #FFFFFF;'
FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/sl-financial-report-powerpoint/assets/'


def pos(top, start, w=None, h=None, extra=''):
    s = 'top:%spx; inset-inline-start:%spx;' % (top, start)
    if w is not None: s += ' width:%spx;' % w
    if h is not None: s += ' height:%spx;' % h
    return ' style="%s%s"' % (s, (' ' + extra) if extra else '')


def box(cls, top, start, w, h, extra=''):
    return '<div class="%s"%s></div>' % (cls, pos(top, start, w, h, extra))


def txt(tag, cls, key, top, start, w=None, extra=''):
    return '<%s class="a %s"%s>§%s§</%s>' % (tag, cls, pos(top, start, w, None, extra), key, tag)


STYLE = """  .frame h1, .frame h2, .frame h3, .frame p, .frame ul { margin: 0; padding: 0; }
  .a { position: absolute; }
  .b { position: absolute; }
  html[dir="rtl"] .dec { transform: scaleX(-1); }
  bdi { unicode-bidi: isolate; }
  /* الألوان والتدرّجات (تنعكس جهتها في العربية) */
  .gray { background: var(--gray); }
  .band { background: linear-gradient(90deg, var(--plum), var(--mag)); }
  html[dir="rtl"] .band { background: linear-gradient(270deg, var(--plum), var(--mag)); }
  .gd-tl-p { background: linear-gradient(to bottom right, var(--plum), var(--navy)); }
  html[dir="rtl"] .gd-tl-p { background: linear-gradient(to bottom left, var(--plum), var(--navy)); }
  .gd-tl-n { background: linear-gradient(to bottom right, var(--navy), var(--plum)); }
  html[dir="rtl"] .gd-tl-n { background: linear-gradient(to bottom left, var(--navy), var(--plum)); }
  .gd-tr-p { background: linear-gradient(to bottom left, var(--plum), var(--navy)); }
  html[dir="rtl"] .gd-tr-p { background: linear-gradient(to bottom right, var(--plum), var(--navy)); }
  .gd-tr-n { background: linear-gradient(to bottom left, var(--navy), var(--plum)); }
  html[dir="rtl"] .gd-tr-n { background: linear-gradient(to bottom right, var(--navy), var(--plum)); }
  .gd-h { background: linear-gradient(90deg, var(--navy), var(--plum)); }
  html[dir="rtl"] .gd-h { background: linear-gradient(270deg, var(--navy), var(--plum)); }
  /* الزوايا المقصوصة: --c طول القصّ */
  .cut-br { clip-path: polygon(0 0, 100% 0, 100% calc(100% - var(--c)), calc(100% - var(--c)) 100%, 0 100%); }
  html[dir="rtl"] .cut-br { clip-path: polygon(0 0, 100% 0, 100% 100%, var(--c) 100%, 0 calc(100% - var(--c))); }
  .cut-tr { clip-path: polygon(0 0, calc(100% - var(--c)) 0, 100% var(--c), 100% 100%, 0 100%); }
  html[dir="rtl"] .cut-tr { clip-path: polygon(var(--c) 0, 100% 0, 100% 100%, 0 100%, 0 var(--c)); }
  .cut-tl { clip-path: polygon(var(--c) 0, 100% 0, 100% 100%, 0 100%, 0 var(--c)); }
  html[dir="rtl"] .cut-tl { clip-path: polygon(0 0, calc(100% - var(--c)) 0, 100% var(--c), 100% 100%, 0 100%); }
  .tri-br { clip-path: polygon(100% 0, 100% 100%, 0 100%); }
  html[dir="rtl"] .tri-br { clip-path: polygon(0 0, 100% 100%, 0 100%); }
  .tri-tr { clip-path: polygon(0 0, 100% 0, 100% 100%); }
  html[dir="rtl"] .tri-tr { clip-path: polygon(0 0, 100% 0, 0 100%); }
  /* النصوص المشتركة */
  .ttl { font-size: 50px; font-weight: 700; line-height: 60px; color: var(--ink); white-space: nowrap; letter-spacing: -.3px; }
  .sub { font-size: 22px; font-weight: 700; line-height: 28px; color: var(--mag); white-space: nowrap; }
  .bt { font-size: 20px; line-height: 29px; color: var(--ink-3); }
  .frame .bnd { position: absolute; margin: 0; display: block; line-height: 63px; padding-inline-start: 29px; color: #fff; font-size: 23px; font-weight: 700; white-space: nowrap; }
  .bul li { list-style: none; position: relative; padding-inline-start: 30px; font-size: 20px; line-height: 34.5px; color: var(--ink-3); white-space: nowrap; }
  .bul li::before { content: ""; position: absolute; inset-inline-start: 3px; top: 13px; width: 8px; height: 8px; background: var(--mag); transform: rotate(45deg); }
  .ic { position: absolute; display: block; }
  /* شبكة النقاط المثلثية */
  .dots { position: absolute; width: 94px; height: 94px; }
  .dots i { position: absolute; width: 8px; height: 8px; border-radius: 50%; }
  .slash { position: absolute; top: 56px; inset-inline-start: 1168px; width: 42px; height: 66px; color: #BFBFBF; }
  .photo { position: absolute; display: block; object-fit: cover; }
  html[dir="rtl"] .photo { transform: scaleX(-1); }"""

# ---------- الأيقونات ----------
ICONS = {
    'bills': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.2 6.6 18.6 4l.4 2.1L4.6 8.7z"/><path d="M2 8.5h20v10H2zm1.8 1.8v6.4h16.4v-6.4z"/><ellipse cx="12" cy="13.5" rx="2.4" ry="2"/><circle cx="6" cy="13.5" r=".9"/><circle cx="18" cy="13.5" r=".9"/></svg>',
    'chartup': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 2h1.8v18.2H22V22H2z"/><path d="M5.5 14h3v5h-3zm4.5-3h3v8h-3zm4.5-4h3v12h-3zm4.5-3h3v15h-3z"/><path d="m5.3 11.6 4.2-4.2 2.6 2.4 3.7-4.3-1.3-1.1h4.3v4.2l-1.2-1.3-5.4 6.1-2.6-2.4-3 3z"/></svg>',
    'safe': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 2h18v18h-1.5v2h-3v-2h-9v2h-3v-2H3zm1.8 1.8v14.4h14.4V3.8z"/><path d="M6.5 5.5h11v11h-11zm1.5 1.5v8h8V7z"/><circle cx="12" cy="11" r="2.2"/><path d="M11.4 10.4h1.2v3.4h-1.2z" fill="#fff" opacity=".5"/></svg>',
    'flymoney': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m9.6 2.5 7.8 4.5-5.9 10.2-7.8-4.5zm-.2 3.5-1 1.7.9.5-1.4 2.4-.9-.5-1 1.7 4.8 2.8 1-1.7.9.5 1.4-2.4-.9-.5 1-1.7z"/><circle cx="10.6" cy="9.8" r="1.6"/><path d="M15.5 13.6c1.6-.2 3.4.5 4.6 1.8-1.3.1-2.4.6-3.2 1.5 1.2.1 2.3.6 3.1 1.5-1.6.5-3.4.1-4.6-.9l-1.6-.7zM5 12.6c-1.6.3-3 1.5-3.4 3.2 1-.4 2.2-.4 3.2 0-1 .6-1.6 1.6-1.8 2.8 1.4-.5 2.6-1.6 3-3z"/></svg>',
    'cart': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M1 3h3.6l.8 3H23l-2 9.5H7.6l.5 2H20v1.8H6.7L3.2 4.8H1zm5 4.8 1.4 5.9h12.1l1.2-5.9zm3 1.4h1.4v3.4H9zm3.4 0h1.4v3.4h-1.4zm3.4 0h1.4v3.4h-1.4z"/><circle cx="8.6" cy="21" r="1.6"/><circle cx="18.4" cy="21" r="1.6"/></svg>',
    'people': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="7.4" r="3.1"/><circle cx="5.2" cy="8.6" r="2.5"/><circle cx="18.8" cy="8.6" r="2.5"/><path d="M12 11.6c-3.3 0-6 1.9-6 4.6V19h12v-2.8c0-2.7-2.7-4.6-6-4.6z"/><path d="M5.2 11.9C2.9 11.9 1 13.3 1 15.3V18h3.6v-1.8c0-1.6.7-3 1.9-4.1a5 5 0 0 0-1.3-.2zm13.6 0a5 5 0 0 0-1.3.2c1.2 1.1 1.9 2.5 1.9 4.1V18H23v-2.7c0-2-1.9-3.4-4.2-3.4z"/></svg>',
    'doc': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4 1h10.6L20 6.4V23H4zm1.8 1.8v18.4h12.4V7.2h-4.4V2.8z"/><path d="M7.5 9.5h9v1.5h-9zm0 3h9V14h-9zm0 3h9V17h-9zm0 3h6V20h-6z"/></svg>',
    'gear': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M10.3 1.5h3.4l.6 2.9c.8.3 1.5.7 2.2 1.2l2.8-1 1.7 3-2.2 1.9a8 8 0 0 1 0 2.5l2.2 1.9-1.7 3-2.8-1c-.7.5-1.4.9-2.2 1.2l-.6 2.9h-3.4l-.6-2.9c-.8-.3-1.5-.7-2.2-1.2l-2.8 1-1.7-3L5 13.5a8 8 0 0 1 0-2.5L2.8 9.1l1.7-3 2.8 1c.7-.5 1.4-.9 2.2-1.2zM12 8.5a3.7 3.7 0 1 0 0 7.4 3.7 3.7 0 0 0 0-7.4z"/></svg>',
    'pc': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M1 4h15.5v12H10v2.2h2.8V20H4.7v-1.8h2.8V16H1zm1.8 1.8v8.4h11.9V5.8z"/><path d="M17.8 4H23v16h-5.2zm1.3 2.2v1.2h2.6V6.2zm0 2.6V10h2.6V8.8zm1.3 7a.9.9 0 1 0 0 1.8.9.9 0 0 0 0-1.8z"/></svg>',
    'bars': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M1 21h22v1.6H1z"/><path d="M2 14.5h3v5H2zm4.5-4h3v9h-3zm4.5-5h3v14h-3zm4.5 3h3v11h-3z"/><path d="M20 1h1.8v20H20z"/></svg>',
    'ticket': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m8.5 1.5 6.3 1.7-4.6 17.4-2.9-2.3-3.4 1.4z"/><path d="M8.9 4.2 7 11.5l1.6.4 1.9-7.3zm2.1 4.3a1.6 1.6 0 1 0 .8 3.1 1.6 1.6 0 0 0-.8-3.1z" fill="#fff" opacity=".45"/><path d="m15.8 5.3 3 1.6-5.2 14.6-2.2-1.6z" opacity=".8"/></svg>',
    'coins': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><ellipse cx="8" cy="6.2" rx="6.5" ry="2.6"/><path d="M1.5 7.4c0 1.5 2.9 2.7 6.5 2.7s6.5-1.2 6.5-2.7v2.6c0 1.5-2.9 2.7-6.5 2.7S1.5 11.5 1.5 10z" opacity=".85"/><path d="M1.5 11.4c0 1.5 2.9 2.7 6.5 2.7 1.1 0 2.2-.1 3.1-.3V17c-.9.2-2 .3-3.1.3-3.6 0-6.5-1.2-6.5-2.7z" opacity=".85"/><ellipse cx="16" cy="13.4" rx="6.5" ry="2.6"/><path d="M9.5 14.6c0 1.5 2.9 2.7 6.5 2.7s6.5-1.2 6.5-2.7v2.6c0 1.5-2.9 2.7-6.5 2.7s-6.5-1.2-6.5-2.7zm0 3.8c0 1.5 2.9 2.7 6.5 2.7s6.5-1.2 6.5-2.7V21c0 1.5-2.9 2.7-6.5 2.7S9.5 22.5 9.5 21z" opacity=".85"/></svg>',
    'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><rect x="1.5" y="4.5" width="21" height="15" rx="1.5"/><path d="m2 5.5 10 8 10-8M2 19l7.5-7M22 19l-7.5-7"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" aria-hidden="true"><path d="M6.5 2.5 3.2 4.2c-.8 2.6.2 6.6 3.6 10.6 3.6 4.2 8 6.5 11 6.3l2-3.1-4.2-3.4-2.4 1.6c-1.6-.9-3.8-3.2-4.8-5l1.6-2.6z"/></svg>',
    'quote': '<svg viewBox="0 0 52 40" fill="currentColor" aria-hidden="true"><path d="M0 40V22C0 9 6 2 18 0l2 5c-6 2-9 6-9 12h9v23zm30 0V22c0-13 6-20 18-22l2 5c-6 2-9 6-9 12h9v23z"/></svg>',
    'arrow': '<svg viewBox="0 0 64 12" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M0 6h62M56 1l6 5-6 5"/></svg>',
}

LOGO = '<svg viewBox="0 0 54 56" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M12 3C24 1 37 1 46 6c6 4 7 14 6 26-1 12-5 21-14 22-11 2-24 1-32-3C0 47 0 37 1 25 2 12 3 5 12 3zm4 10c-5 1-6 5-6 13 0 9 1 15 5 17 5 2 13 2 19 1 6-1 8-5 9-13 1-8 0-13-4-16-5-3-15-3-23-2z"/></svg>'

SLASH = '<svg class="slash dec" viewBox="0 0 42 66" aria-hidden="true"><path d="M30 0 2 62M42 0 14 66" stroke="currentColor" stroke-width="1.6"/></svg>'

DOT_COLS = ['#271F48', '#3F2552', '#552B5B', '#6B3164']


def dots(top, start, white=False, step=28.7):
    """شبكة النقاط المثلثية 4×4: الصف الأول عمودان، الثاني ثلاثة، ثم أربعة."""
    out = []
    for r in range(4):
        for c in range(4):
            if c < 2 - r: continue
            col = '#fff' if white else DOT_COLS[c]
            out.append('<i style="top:%.0fpx; inset-inline-start:%.0fpx; background:%s"></i>' % (r * step, c * step, col))
    return '<div class="dots"%s>%s</div>' % (pos(top, start), ''.join(out))


def ic(name, top, start, size, color, extra=''):
    return '<span class="ic"%s>%s</span>' % (pos(top, start, size, size, 'color:%s;%s' % (color, extra)), ICONS[name].replace('<svg ', '<svg width="%d" height="%d" ' % (size, size), 1))


def head(n, sub='SUB'):
    return txt('h1', 'ttl', 'T%d' % n, 56, 84) + txt('p', 'sub', sub, 136, 84)


# ---------- الشريحة 1: الغلاف ----------
STYLE += """
  .s1 .city { top: 36px; inset-inline-start: 40px; width: 1200px; height: 364px; clip-path: polygon(142px 0, 100% 0, 100% 223px, 1058px 100%, 0 100%, 0 142px); }
  .s1 .logo { position: absolute; top: 36px; inset-inline-start: 40px; width: 53px; height: 55px; color: var(--plum); }
  html[dir="rtl"] .s1 .logo { transform: scaleX(-1); }
  .s1 .pt { position: absolute; top: 365px; inset-inline-start: 24px; width: 565px; height: 85px; padding-inline-start: 46px; line-height: 85px; font-size: 30px; font-weight: 400; letter-spacing: 3.2px; }
  html[lang="ar"] .s1 .pt { letter-spacing: 0; font-size: 32px; font-weight: 500; }
  .s1 .big { font-size: 100px; font-weight: 700; line-height: 100px; white-space: nowrap; letter-spacing: -1.5px; }
  .s1 .fin { color: #000; }
  .s1 .rep { background: linear-gradient(90deg, var(--navy), var(--plum)); -webkit-background-clip: text; background-clip: text; color: transparent; }
  html[dir="rtl"] .s1 .rep { background-image: linear-gradient(270deg, var(--navy), var(--plum)); }
  html[lang="ar"] .s1 .big { font-size: 96px; letter-spacing: 0; line-height: 104px; }
  .s1 .sl2 { position: absolute; top: 488px; inset-inline-start: 588px; width: 82px; height: 172px; color: #A6A6A6; }
  .s1 .k { font-size: 20px; font-weight: 700; color: var(--mag); line-height: 26px; white-space: nowrap; }
  .s1 .v { font-size: 18px; color: var(--ink-3); line-height: 24px; white-space: nowrap; }
  .s1 .pk { --c: 54px; }
  .s1 .pkl { position: absolute; top: 512px; inset-inline-start: 1053px; width: 162px; height: 2px; background: #fff; }
  .s1 .pb { font-size: 20px; font-weight: 700; color: #fff; line-height: 26px; white-space: nowrap; }
  .s1 .pbv { font-size: 18px; color: #fff; line-height: 27px; white-space: nowrap; }"""

S1 = ('\n    <img class="photo city" src="%scity.jpg" alt="§ALT1§">' % A
      + '\n    <span class="logo">' + LOGO + '</span>'
      + '\n    ' + dots(305, 1146)
      + '\n    <p class="bnd band pt">§PT§</p>'
      + '\n    ' + txt('h1', 'big fin', 'FIN', 478, 58)
      + '\n    ' + txt('p', 'big rep', 'REP', 576, 58)
      + '\n    <svg class="sl2 dec" viewBox="0 0 82 172" aria-hidden="true"><path d="M62 2 2 170M80 2 18 170" stroke="currentColor" stroke-width="1.6"/></svg>'
      + '\n    ' + txt('p', 'k', 'CO', 497, 702) + txt('p', 'v', 'COV', 529, 702)
      + '\n    ' + txt('p', 'k', 'RP', 595, 702) + txt('p', 'v', 'RPV', 627, 702)
      + '\n    ' + box('b pkt tri-br', 612, 1189, 42, 42, 'background:#CF78A8;')
      + '\n    ' + box('b gd-h cut-br pk', 485, 1028, 212, 178)
      + '\n    <div class="pkl"></div>'
      + '\n    ' + txt('p', 'pb', 'PB', 547, 1060) + txt('p', 'pbv', 'PBV', 578, 1060)
      + '\n  ')

# ---------- الشريحة 2: الملخص التنفيذي ----------
STYLE += """
  .kv { font-size: 46px; font-weight: 700; line-height: 56px; color: #fff; white-space: nowrap; letter-spacing: -1px; }
  html[lang="ar"] .kv { letter-spacing: 0; }
  .kl { font-size: 18px; line-height: 24px; color: #D9C9DA; white-space: nowrap; }
  .s2 .mg { background: linear-gradient(172deg, #B8106A, #6E3063); }
  html[dir="rtl"] .s2 .mg { background: linear-gradient(188deg, #B8106A, #6E3063); }
  .s2 .kt { font-size: 30px; font-weight: 700; color: #2A2350; line-height: 36px; white-space: nowrap; }
  .s2 .q { color: #D9D9D9; width: 52px; height: 40px; }
  html[dir="rtl"] .s2 .q { transform: scaleX(-1); }
  .s2 .qt { font-size: 22px; font-weight: 700; color: var(--mag); line-height: 29px; width: 370px; }"""

S2 = ('\n    ' + head(2, 'S2') + '\n    ' + dots(66, 1038) + SLASH
      + '\n    ' + box('b gd-tl-p', 243, 0, 741, 477) + box('b gray', 243, 741, 539, 477) + box('b mg', 212, 373, 285, 259)
      + '\n    ' + ic('bills', 284, 89, 56, '#B9A2BA')
      + txt('p', 'kv', 'K1V', 352, 82) + txt('p', 'kl', 'K1L', 418, 84)
      + '\n    ' + ic('chartup', 258, 424, 64, '#fff')
      + txt('p', 'kv', 'K2V', 352, 425) + txt('p', 'kl', 'K2L', 418, 425)
      + '\n    ' + ic('safe', 514, 89, 46, '#B9A2BA')
      + txt('p', 'kv', 'K3V', 578, 82) + txt('p', 'kl', 'K3L', 645, 84)
      + '\n    ' + ic('flymoney', 512, 422, 56, '#B9A2BA')
      + txt('p', 'kv', 'K4V', 578, 424) + txt('p', 'kl', 'K4L', 645, 424)
      + '\n    ' + txt('h2', 'kt', 'KT', 299, 825)
      + '\n    <ul class="a bul"%s><li>§B1§</li><li>§B2§</li><li>§B3§</li><li>§B4§</li></ul>' % pos(362, 825)
      + '\n    <span class="ic q"%s>%s</span>' % (pos(548, 797), ICONS['quote'])
      + '\n    ' + txt('p', 'qt', 'Q', 604, 825)
      + '\n  ')

# ---------- الشريحة 3: توزيع الإيرادات ----------
STYLE += """
  .s3 .ttl2 { white-space: normal; line-height: 57px; }
  .s3 .bandp { clip-path: polygon(0 88px, 699px 88px, 787px 0, 100% 100%, 0 100%); }
  html[dir="rtl"] .s3 .bandp { clip-path: polygon(100% 88px, 88px 88px, 0 0, 0 100%, 100% 100%); }
  .s3 .donut { position: absolute; top: 140px; inset-inline-start: 547px; width: 352px; height: 352px; }
  .s3 .donut text { font-family: var(--font); font-size: 22px; font-weight: 500; }
  .s3 .lg { position: absolute; inset-inline-start: 964px; width: 300px; height: 56px; }
  .s3 .lg i { position: absolute; top: 0; inset-inline-start: 0; width: 13px; height: 56px; }
  .s3 .lg b { position: absolute; top: 2px; inset-inline-start: 33px; font-size: 20px; font-weight: 400; color: #222; line-height: 26px; white-space: nowrap; }
  .s3 .lg span { position: absolute; top: 30px; inset-inline-start: 33px; font-size: 18px; color: #7F7F7F; line-height: 24px; }
  .s3 .wd { position: absolute; top: 591px; inset-inline-start: 527px; width: 96px; height: 40px; }
  .s3 .wd i { position: absolute; width: 3px; height: 3px; border-radius: 50%; background: #fff; }
  .s3 .tr { font-size: 22px; color: #fff; line-height: 30px; white-space: nowrap; }
  .s3 .trv { font-size: 30px; font-weight: 700; color: #fff; line-height: 36px; white-space: nowrap; letter-spacing: -.5px; }"""


def wdots():
    return '<div class="wd">' + ''.join('<i style="top:%dpx; inset-inline-start:%dpx"></i>' % (r * 18, c * 18) for r in range(3) for c in range(6)) + '</div>'


def legend(n, top, color):
    return '<div class="lg"%s><i style="background:%s"></i><b>§L%d§</b><span>§LV%d§</span></div>' % (pos(top, 964), color, n, n)


S3 = ('\n    ' + box('b gray', 0, 493, 787, 553) + box('b gd-tl-p bandp', 465, 493, 787, 255)
      + '\n    ' + txt('h1', 'ttl ttl2', 'T3', 62, 84, 400) + txt('p', 'sub', 'SUB', 199, 84)
      + '\n    ' + txt('p', 'bt', 'P3', 291, 84, 330)
      + '\n    <ul class="a bul"%s><li>§BL1§</li><li>§BL2§</li><li>§BL3§</li></ul>' % pos(567, 84)
      + '\n    <svg class="donut" viewBox="0 0 352 352" aria-hidden="true"></svg>'
      + '\n    ' + legend(1, 145, 'var(--navy)') + legend(2, 241, 'var(--plum)') + legend(3, 337, 'var(--mag)') + legend(4, 433, 'var(--pink)')
      + '\n    ' + wdots() + txt('p', 'tr', 'TR', 595, 650) + txt('p', 'trv', 'TRV', 592, 962)
      + '\n  ')

# ---------- الشريحة 4: تحليل المصروفات ----------
STYLE += """
  .s4 .ttl2 { white-space: normal; line-height: 57px; }
  .s4 .at { font-size: 20px; font-weight: 700; color: var(--mag); line-height: 28px; white-space: nowrap; }
  .cell { position: absolute; }
  .cell .ic { inset-inline-start: 50%; transform: translateX(-50%); }
  html[dir="rtl"] .cell .ic { transform: translateX(50%); }
  .cell .cv { position: absolute; inset-inline-start: 0; width: 100%; text-align: center; font-size: 36px; font-weight: 700; line-height: 44px; letter-spacing: -1px; }
  html[lang="ar"] .cell .cv { letter-spacing: 0; }
  .cell .cl { position: absolute; inset-inline-start: 0; width: 100%; text-align: center; font-size: 18px; line-height: 26px; }
  .cell.dk { color: #fff; } .cell.dk .cl { color: #fff; }
  .cell.lt { color: #262626; } .cell.lt .cl { color: var(--plum); } .cell.lt .ic { color: var(--navy); }
  .r1 .ic { top: 78px; } .r1 .cv { top: 186px; } .r1 .cl { top: 232px; }
  .r2 .ic { top: 70px; } .r2 .cv { top: 168px; } .r2 .cl { top: 217px; }"""


def cell(n, top, start, w, h, cls, icon, size, extra=''):
    return ('<div class="cell %s"%s>' % (cls, pos(top, start, w, h, extra))
            + ic(icon, 0, 0, size, 'currentColor').replace('style="top:0px; inset-inline-start:0px; ', 'style="') + '<p class="cv">§C%dV§</p><p class="cl">§C%dL§</p></div>' % (n, n))


S4 = ('\n    ' + txt('h1', 'ttl ttl2', 'T4', 62, 84, 420) + txt('p', 'sub', 'SUB', 199, 84)
      + '\n    <ul class="a bul"%s><li>§BL1§</li><li>§BL2§</li><li>§BL3§</li></ul>' % pos(305, 84)
      + '\n    ' + txt('p', 'at', 'AT', 484, 84) + txt('p', 'bt', 'P4', 520, 84, 345)
      + '\n    ' + cell(1, 22, 509, 250, 337, 'dk r1 gd-tr-p', 'cart', 58)
      + '\n    ' + cell(2, 22, 759, 249, 337, 'lt r1 gray', 'people', 72)
      + '\n    ' + cell(3, 22, 1008, 249, 337, 'dk r1 gd-tl-n cut-br', 'chartup', 52, '--c: 41px;')
      + '\n    ' + cell(4, 359, 509, 250, 333, 'lt r2 gray', 'doc', 48)
      + '\n    ' + cell(5, 359, 759, 249, 333, 'dk r2 gd-tl-n cut-br', 'gear', 52, '--c: 42px;')
      + '\n    ' + cell(6, 359, 1008, 249, 333, 'lt r2 gray cut-br', 'pc', 76, '--c: 53px;')
      + '\n  ')

# ---------- الشريحة 5: قائمة الأرباح والخسائر ----------
STYLE += """
  .s5 .meet { top: 79px; inset-inline-start: 794px; width: 407px; height: 161px; }
  .s5 .meetw { --c: 57px; position: absolute; top: 79px; inset-inline-start: 794px; width: 407px; height: 161px; overflow: hidden; }
  .s5 .meetw .photo { top: 0; inset-inline-start: 0; width: 100%; height: 100%; }
  .pl { position: absolute; top: 242px; inset-inline-start: 79px; width: 714px; border-collapse: collapse; table-layout: fixed; }
  .pl th { height: 55px; color: #fff; font-size: 21px; font-weight: 700; text-align: center; border-inline-end: 1px solid #fff; padding: 0; }
  .pl th:first-child { text-align: start; padding-inline-start: 14px; }
  .pl td { height: 57.3px; font-size: 19px; text-align: center; padding: 0; border-inline-end: 1px solid #DCDCDC; color: #595959; }
  .pl td:last-child, .pl th:last-child { border-inline-end: 0; }
  .pl td:first-child { text-align: start; padding-inline-start: 14px; font-weight: 700; }
  .pl td.g { color: var(--green); font-weight: 700; }
  .pl tr:nth-child(even) td { background: var(--gray); }
  .s5 .nm { font-size: 30px; font-weight: 500; color: #fff; line-height: 38px; white-space: nowrap; }
  .s5 .nml { font-size: 20px; color: #fff; line-height: 26px; white-space: nowrap; }
  .s5 .ki { font-size: 20px; font-weight: 700; color: #000; line-height: 26px; }
  .s5 .kip { font-size: 18px; line-height: 25.6px; color: var(--ink-3); width: 290px; }"""


def plrow(n):
    return '<tr><td>§PL%d§</td><td class="g">§PA%d§</td><td>§PB%d§</td></tr>' % (n, n, n)


S5 = ('\n    ' + head(5) + SLASH
      + '\n    <div class="meetw cut-tr"><img class="photo" src="%smeeting.jpg" alt="§ALT5§"></div>' % A
      + '\n    <table class="pl"><thead><tr><th class="gd-h">§H51§</th><th class="gd-h">§H52§</th><th class="gd-h">§H53§</th></tr></thead><tbody>'
      + ''.join(plrow(i) for i in range(1, 7)) + '</tbody></table>'
      + '\n    ' + box('b gd-tl-p', 242, 794, 407, 182) + box('b gray', 424, 794, 407, 221)
      + '\n    ' + ic('bars', 294, 845, 70, '#fff')
      + txt('p', 'nm', 'NM', 299, 948) + txt('p', 'nml', 'NML', 340, 948)
      + '\n    ' + txt('p', 'ki', 'KI', 462, 856) + txt('p', 'kip', 'KIP', 499, 856)
      + '\n  ')

# ---------- الشريحة 6: ملخص الميزانية ----------
STYLE += """
  .rows { position: absolute; }
  .rows .rw { position: absolute; inset-inline-start: 0; width: 100%; display: flex; align-items: center; height: 30px; }
  .rows .rl { font-size: 20px; color: #1A1A1A; white-space: nowrap; }
  .rows .ln { height: 2px; background: var(--navy); flex: 1; }
  .rows .rv { font-size: 20px; font-weight: 700; color: var(--plum); white-space: nowrap; text-align: end; }
  .s6 .ln { margin-inline: 20px 24px; }
  .s6 .stack { position: absolute; top: 498px; inset-inline-start: 55px; width: 1170px; height: 170px; overflow: visible; }
  .s6 .stack text { font-family: var(--font); }"""


def bsrow(n, top):
    return '<div class="rw" style="top:%dpx"><span class="rl">§BS%d§</span><span class="ln"></span><span class="rv">§BV%d§</span></div>' % (top, n, n)


S6 = ('\n    ' + box('b gray cut-br', 0, 0, 1280, 418, '--c: 66px;') + box('b tri-br', 359, 1219, 45, 43, 'background:#CF78A8;')
      + '\n    ' + head(6, 'S6') + dots(64, 1104)
      + '\n    <div class="rows"%s>' % pos(0, 84, 1113, 400) + bsrow(1, 218) + bsrow(2, 272) + bsrow(3, 325) + '</div>'
      + '\n    <p class="bnd band"%s>§AC§</p>' % pos(402, 55, 353, 63)
      + '\n    <svg class="stack" viewBox="0 0 1170 170" aria-hidden="true"></svg>'
      + '\n  ')

# ---------- الشريحة 7: التدفق النقدي ----------
STYLE += """
  .s7 .rows .ln { flex: none; position: absolute; inset-inline-start: 229px; width: 756px; }
  .s7 .rows .rv { position: absolute; inset-inline-end: 0; }
  .s7 .rows .rv.up { color: var(--green); } .s7 .rows .rv.dn { color: var(--mag); }
  .s7 .cl { font-size: 18px; color: #fff; line-height: 24px; white-space: nowrap; }
  .s7 .cv { font-size: 36px; font-weight: 700; color: #fff; line-height: 44px; white-space: nowrap; letter-spacing: -1px; }
  html[lang="ar"] .s7 .cv { letter-spacing: 0; }
  .s7 .arw { position: absolute; width: 64px; height: 12px; color: #C9B6CE; }
  html[dir="rtl"] .s7 .arw { transform: scaleX(-1); }
  .s7 .vl { position: absolute; top: 544px; inset-inline-start: 803px; width: 1.5px; height: 135px; background: #D8C9DD; }
  .s7 .ki { font-size: 18px; font-weight: 700; color: #fff; line-height: 24px; }
  .s7 .kip { font-size: 18px; line-height: 25.5px; color: #D9C9DE; width: 300px; }"""


def cfrow(n, top, cls):
    return '<div class="rw" style="top:%dpx"><span class="rl">§CF%d§</span><span class="ln"></span><span class="rv %s">§CV%d§</span></div>' % (top, n, cls, n)


S7 = ('\n    ' + box('b gray cut-br', 207, 0, 1280, 443, '--c: 22px;') + box('b tri-br', 158, 1143, 56, 60, 'background:var(--mag);')
      + '\n    ' + head(7) + SLASH
      + '\n    <div class="rows"%s>' % pos(0, 84, 1113, 460) + cfrow(1, 252, 'up') + cfrow(2, 306, 'dn') + cfrow(3, 361, 'dn') + cfrow(4, 415, 'up') + '</div>'
      + '\n    ' + box('b gd-tr-n cut-br', 502, 0, 1258, 218, '--c: 35px;')
      + '\n    <p class="bnd band"%s>§CP§</p>' % pos(490, 55, 353, 63)
      + '\n    ' + txt('p', 'cl', 'CL1', 595, 84) + txt('p', 'cv', 'PC1', 627, 82)
      + '<span class="arw"%s>%s</span>' % (pos(602, 250), ICONS['arrow'])
      + '\n    ' + txt('p', 'cl', 'CL2', 595, 347) + txt('p', 'cv', 'PC2', 627, 346)
      + '<span class="arw"%s>%s</span>' % (pos(602, 512), ICONS['arrow'])
      + '\n    ' + txt('p', 'cl', 'CL3', 595, 610) + txt('p', 'cv', 'PC3', 627, 609)
      + '\n    <div class="vl"></div>' + txt('p', 'ki', 'KI', 551, 860) + txt('p', 'kip', 'KIP7', 594, 860)
      + '\n  ')

# ---------- الشريحة 8: النسب المالية ----------
STYLE += """
  .kp { position: absolute; border-collapse: collapse; table-layout: fixed; }
  .kp th { white-space: nowrap; font-size: 22px; font-weight: 700; color: var(--plum); text-align: start; padding: 0; border-bottom: 3px solid var(--plum); }
  .kp td { font-size: 22px; color: #262626; text-align: start; padding: 0; border-bottom: 1px solid #D9D9D9; }
  .kp th + th, .kp td + td { border-inline-start: 1px solid #D9D9D9; }
  .kp tr:last-child td { border-bottom: 3px solid var(--plum); }
  .s8 .kp { top: 241px; inset-inline-start: 84px; width: 676px; }
  .s8 .kp th { height: 57px; } .s8 .kp td { height: 65px; }
  .s8 .kp th:nth-child(n+2), .s8 .kp td:nth-child(n+2) { padding-inline-start: 39px; }
  html[lang="ar"] .s8 .kp th:nth-child(n+2), html[lang="ar"] .s8 .kp td:nth-child(n+2) { padding-inline-start: 18px; }
  .s8 .ktk { font-size: 18px; font-weight: 700; color: #262626; line-height: 24px; }
  .s8 .ktp { font-size: 18px; color: var(--ink-3); line-height: 24px; white-space: nowrap; }
  .s8 .panel { --c: 69px; }
  .s8 .slashw { color: #fff; }
  .s8 .ph { font-size: 22px; font-weight: 700; color: #fff; line-height: 29px; }
  .s8 .pt { position: absolute; width: 31px; height: 32px; background: var(--pink); }
  .s8 .pv { font-size: 40px; font-weight: 700; color: #fff; line-height: 48px; white-space: nowrap; letter-spacing: -1px; }
  html[lang="ar"] .s8 .pv { letter-spacing: 0; }
  .s8 .pl2 { font-size: 18px; color: #D9C9DE; line-height: 24px; white-space: nowrap; }"""


def kprow(n):
    return '<tr><td>§KR%d§</td><td>§KA%d§</td><td>§KC%d§</td></tr>' % (n, n, n)


def pitem(n, top):
    return ('<span class="pt tri-tr"%s></span>' % pos(top - 12, 870)
            + txt('p', 'pv', 'PV%d' % n, top - 24, 926) + txt('p', 'pl2', 'PL2%d' % n, top + 24, 926))


S8 = ('\n    ' + box('b gray cut-tl', 197, 0, 1280, 523, '--c: 48px;')
      + '\n    ' + head(8)
      + '\n    <table class="kp"><colgroup><col style="width:317px"><col style="width:194px"><col></colgroup><thead><tr><th>§KH1§</th><th>§KH2§</th><th>§KH3§</th></tr></thead><tbody>'
      + ''.join(kprow(i) for i in range(1, 5)) + '</tbody></table>'
      + '\n    ' + txt('p', 'ktk', 'KTK', 614, 84) + txt('p', 'ktp', 'KTP', 650, 84)
      + '\n    ' + box('b gd-tr-n cut-br panel', 59, 814, 430, 531)
      + '<span class="slashw">' + SLASH + '</span>'
      + '\n    ' + txt('h2', 'ph', 'PH', 135, 865)
      + '\n    ' + pitem(1, 272) + pitem(2, 379) + pitem(3, 486)
      + '\n  ')

# ---------- الشريحة 9: المقارنة السنوية ----------
STYLE += """
  .s9 .kp { top: 227px; inset-inline-start: 84px; width: 1104px; }
  .s9 .kp th { height: 52px; } .s9 .kp td { height: 60px; font-size: 20px; }
  .s9 .kp th:nth-child(n+2) { text-align: center; }
  .s9 .kp td:nth-child(2), .s9 .kp td:nth-child(3) { text-align: end; padding-inline-end: 38px; }
  .s9 .kp td:nth-child(4) { text-align: end; padding-inline-end: 21px; color: var(--green); font-weight: 700; }
  .s9 .kp tr:last-child td { border-bottom: 0; }
  .s9 .bot { clip-path: polygon(0 0, 1232px 0, 100% 48px, 100% 100%, 0 100%); }
  html[dir="rtl"] .s9 .bot { clip-path: polygon(48px 0, 100% 0, 100% 100%, 0 100%, 0 48px); }
  .s9 .num { font-size: 44px; font-weight: 700; color: #A58EAE; line-height: 50px; letter-spacing: -1px; }
  .s9 .dl { font-size: 20px; font-weight: 700; color: #fff; line-height: 25px; white-space: nowrap; }
  .s9 .dp { font-size: 18px; color: #D9C9DE; line-height: 26px; width: 300px; }"""


def yyrow(n):
    return '<tr><td>§YR%d§</td><td>§YA%d§</td><td>§YB%d§</td><td>§YC%d§</td></tr>' % (n, n, n, n)


S9 = ('\n    ' + box('b gray cut-tr', 197, 0, 1280, 360, '--c: 62px;')
      + '\n    ' + head(9)
      + '\n    <table class="kp"><colgroup><col style="width:570px"><col style="width:194px"><col style="width:194px"><col></colgroup><thead><tr><th>§YH1§</th><th>§YH2§</th><th>§YH3§</th><th>§YH4§</th></tr></thead><tbody>'
      + ''.join(yyrow(i) for i in range(1, 5)) + '</tbody></table>'
      + '\n    ' + box('b gd-tl-p bot', 557, 0, 1280, 163)
      + '\n    <p class="bnd band"%s>§KPD§</p>' % pos(545, 55, 386, 63)
      + '\n    ' + txt('p', 'num', 'N1', 635, 82) + txt('p', 'dl', 'D1', 633, 150)
      + '\n    ' + txt('p', 'num', 'N2', 635, 336) + txt('p', 'dl', 'D2', 633, 403)
      + '\n    ' + txt('p', 'num', 'N3', 635, 650) + txt('p', 'dl', 'D3', 633, 717)
      + '\n    ' + txt('p', 'dp', 'DP', 632, 907)
      + '\n  ')

# ---------- الشريحة 10: التوقعات المالية ----------
STYLE += """
  .s10 .tv { font-size: 40px; font-weight: 700; color: #fff; line-height: 48px; white-space: nowrap; letter-spacing: -.8px; }
  html[lang="ar"] .s10 .tv { letter-spacing: 0; }
  .s10 .tl { font-size: 18px; color: #D9C9DE; line-height: 24px; white-space: nowrap; }
  .s10 .pn { font-size: 60px; font-weight: 700; color: #D9D9DE; line-height: 64px; letter-spacing: -2px; }
  .s10 .pt { font-size: 22px; font-weight: 700; color: #2A2350; line-height: 28px; white-space: nowrap; }
  .s10 .pp { font-size: 18px; color: var(--ink-3); line-height: 24px; white-space: nowrap; }"""


def target(n, top, icon, size):
    return (ic(icon, top - 26, 86, size, '#B9A2BA')
            + txt('p', 'tv', 'TV%d' % n, top - 24, 184) + txt('p', 'tl', 'TL%d' % n, top + 22, 184))


def prio(n, top):
    return (txt('p', 'pn', 'PN%d' % n, top - 15, 658) + txt('h3', 'pt', 'PT%d' % n, top - 14, 746)
            + txt('p', 'pp', 'PP%d' % n, top + 20, 746))


S10 = ('\n    ' + box('b gray cut-tr', 243, 0, 1280, 477, '--c: 55px;')
      + '\n    ' + head(10) + dots(68, 1116)
      + '\n    ' + box('b gd-tr-n cut-br', 210, 31, 554, 476, '--c: 76px;')
      + '\n    <p class="bnd band"%s>§TG§</p>' % pos(210, 55, 267, 63)
      + '\n    ' + target(1, 343, 'flymoney', 64) + target(2, 461, 'ticket', 54) + target(3, 579, 'coins', 58)
      + '\n    <p class="bnd band"%s>§NP§</p>' % pos(210, 650, 387, 63)
      + '\n    ' + prio(1, 329) + prio(2, 426) + prio(3, 522) + prio(4, 619)
      + '\n  ')

# ---------- الشريحة 11: الختام ----------
STYLE += """
  .s11 .lg11 { position: absolute; top: 75px; inset-inline-start: 112px; width: 43px; height: 47px; color: #fff; }
  html[dir="rtl"] .s11 .lg11 { transform: scaleX(-1); }
  .s11 .lt { font-size: 16px; color: #fff; line-height: 24px; letter-spacing: 2.2px; white-space: nowrap; }
  html[lang="ar"] .s11 .lt { letter-spacing: 0; font-size: 17px; }
  .s11 .big { font-size: 66px; font-weight: 700; color: #fff; line-height: 77px; white-space: nowrap; letter-spacing: -1px; }
  html[lang="ar"] .s11 .big { letter-spacing: 0; font-size: 64px; line-height: 80px; }
  .s11 .hl { position: absolute; top: 507px; inset-inline-start: 121px; width: 895px; height: 3px; background: var(--mag); }
  .s11 .ct { font-size: 20px; color: #fff; line-height: 28px; white-space: nowrap; }"""

S11 = ('\n    ' + box('b gd-tr-n cut-br', 0, 0, 1243, 683, '--c: 110px;')
      + box('b tri-tr', 19, 1164, 60, 55, 'background:var(--pink);') + box('b tri-br', 563, 1125, 97, 98, 'background:var(--mag);')
      + '\n    <span class="lg11">' + LOGO + '</span>' + txt('p', 'lt', 'LOGO', 77, 173)
      + '\n    ' + txt('h1', 'big', 'END', 228, 116)
      + '\n    <div class="hl"></div>' + dots(225, 1038, True)
      + '\n    ' + ic('mail', 560, 123, 40, '#fff') + txt('p', 'ct', 'MAIL', 565, 186)
      + '\n    ' + ic('phone', 563, 514, 32, '#fff') + '<p class="a ct" dir="ltr"%s>§PHONE§</p>' % pos(565, 560)
      + '\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11]

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="dn1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2A2152"/><stop offset="1" stop-color="#1E1839"/></linearGradient>'
               '<linearGradient id="dn2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#47264F"/><stop offset="1" stop-color="#6B3164"/></linearGradient>'
               '<linearGradient id="dn3" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7E0C4A"/><stop offset="1" stop-color="#B41265"/></linearGradient>'
               '<linearGradient id="dn4" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E7D0D6"/><stop offset="1" stop-color="#E9D3D9"/></linearGradient>'
               '</defs>')

JSON_BLOCKS = {
    'chart-data': {'values': [41, 30, 19, 10], 'fills': ['dn1', 'dn2', 'dn3', 'dn4'], 'ink': ['#fff', '#fff', '#fff', '#1A1A1A']},
    'chart-data-2': {
        'ar': {'items': [{'label': 'النقد وما يعادله', 'amount': '$32.8M', 'pct': 18}, {'label': 'الذمم المدينة', 'amount': '$41.6M', 'pct': 22},
                         {'label': 'الممتلكات والمعدات', 'amount': '$68.2M', 'pct': 37}, {'label': 'أصول أخرى', 'amount': '$43.8M', 'pct': 23}],
               'colors': ['#271F48', '#6B3164', '#B41265', '#E7D0D6'], 'ink': ['#fff', '#fff', '#fff', '#6B3164']},
        'en': {'items': [{'label': 'Cash & Equivalents', 'amount': '$32.8M', 'pct': 18}, {'label': 'Receivables', 'amount': '$41.6M', 'pct': 22},
                         {'label': 'Property & Equipment', 'amount': '$68.2M', 'pct': 37}, {'label': 'Other Assets', 'amount': '$43.8M', 'pct': 23}],
               'colors': ['#271F48', '#6B3164', '#B41265', '#E7D0D6'], 'ink': ['#fff', '#fff', '#fff', '#6B3164']},
    },
}

EXTRA_SCRIPT = """  var NS = 'http://www.w3.org/2000/svg';
  function el(tag, at, txt) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); if (txt != null) e.textContent = txt; return e; }
  // رسم حلقي: يبدأ من الأعلى باتجاه عقارب الساعة (عكسها في العربية)
  function drawDonut() {
    var d = JSON.parse(document.getElementById('chart-data').textContent), svg = document.querySelector('.s3 .donut');
    var cx = 176, cy = 176, R = 169, r = 75, lr = 121, m = RTL ? -1 : 1, a0 = 0;
    var tot = d.values.reduce(function (a, b) { return a + b; }, 0);
    function pt(rad, a) { a = a * Math.PI / 180; return [cx + m * rad * Math.sin(a), cy - rad * Math.cos(a)]; }
    d.values.forEach(function (v, i) {
      var sw = v / tot * 360, a1 = a0 + sw, big = sw > 180 ? 1 : 0, s = RTL ? 0 : 1, rs = RTL ? 1 : 0;
      var p1 = pt(R, a0), p2 = pt(R, a1), p3 = pt(r, a1), p4 = pt(r, a0);
      svg.appendChild(el('path', { d: 'M' + p1 + ' A' + R + ',' + R + ' 0 ' + big + ' ' + s + ' ' + p2 + ' L' + p3 + ' A' + r + ',' + r + ' 0 ' + big + ' ' + rs + ' ' + p4 + ' Z', fill: 'url(#' + d.fills[i] + ')' }));
      var c = pt(lr, a0 + sw / 2);
      svg.appendChild(el('text', { x: c[0], y: c[1] + 8, 'text-anchor': 'middle', fill: d.ink[i], direction: 'ltr' }, v + '%'));
      a0 = a1;
    });
  }
  // شريط مكدّس لتركيب الأصول: القيمة فوق، النسبة داخل، التسمية تحت؛ الفئة الأولى في جهة البداية
  function drawStack() {
    var d = JSON.parse(document.getElementById('chart-data-2').textContent), svg = document.querySelector('.s6 .stack');
    var W = 1170, x = 0, tot = d.items.reduce(function (a, b) { return a + b.pct; }, 0);
    d.items.forEach(function (it, i) {
      var w = it.pct / tot * W, sx = RTL ? W - x - w : x, tx = RTL ? sx + w - 16 : sx + 16, anc = RTL ? 'end' : 'start';
      svg.appendChild(el('rect', { x: sx, y: 58, width: w, height: 66, fill: d.colors[i] }));
      svg.appendChild(el('text', { x: tx, y: 37, 'text-anchor': anc, fill: '#6B3164', 'font-size': 28, 'font-weight': 700, direction: 'ltr', 'letter-spacing': -0.6 }, it.amount));
      svg.appendChild(el('text', { x: tx, y: 98, 'text-anchor': anc, fill: d.ink[i], 'font-size': 20, 'font-weight': 700, direction: 'ltr' }, it.pct + '%'));
      svg.appendChild(el('text', { x: tx, y: 157, 'text-anchor': 'start', fill: '#1A1A1A', 'font-size': 18, direction: RTL ? 'rtl' : 'ltr' }, it.label));
      x += w;
    });
  }
  drawDonut(); drawStack();"""

AR_SAMPLE = 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.'
EN_SAMPLE = 'This is a sample text. Add your desired text here. This is a sample text. Add your desired text here.'


def n(s):  # رقم أو مبلغ داخل العربية
    return '<bdi dir="ltr">%s</bdi>' % s


STR = {
    'en': {
        'SUB': 'ADD A SUBHEADING HERE', 'BL1': 'Add your bullet point here', 'BL2': 'This is a sample text', 'BL3': 'Add your desired text here',
        'ALT1': 'Black and white skyscrapers in a financial district', 'PT': 'PRESENTATION TEMPLATE', 'FIN': 'FINANCIAL', 'REP': 'REPORT',
        'CO': 'Company Name', 'COV': 'FY 2037 Financial Performance', 'RP': 'Reporting Period', 'RPV': 'Jan — Dec 2037',
        'PB': 'Prepared by', 'PBV': 'Finance &amp;<br>Strategy Team',
        'T2': 'Executive Summary Slide', 'S2': 'FY 2037 AT A GLANCE',
        'K1V': '$128.6M', 'K1L': '2037 Revenue', 'K2V': '+14.8%', 'K2L': 'Revenue  Growth', 'K3V': '$51.4M', 'K3L': 'Gross Profit', 'K4V': '$18.6M', 'K4L': 'Net Income',
        'KT': 'KEY TAKEAWAYS', 'B1': 'Revenue increased 14.8% YoY', 'B2': 'Gross margin reached 40.0%', 'B3': 'This is a sample text', 'B4': 'Add your desired text here',
        'Q': 'This is a sample text, add your desired text here',
        'T3': 'Revenue<br>Breakdown', 'P3': 'This is a sample text, add your desired text here. This is a sample text, add your desired text here. This is a sample text.',
        'L1': 'Enterprise  Solutions', 'LV1': '$52.4M', 'L2': 'Consumer Products', 'LV2': '$38.7M', 'L3': 'Digital Services', 'LV3': '$24.6M', 'L4': 'Advisory &amp; Other', 'LV4': '$12.9M',
        'TR': 'Total revenue', 'TRV': '$128.6M',
        'T4': 'Expense<br>Analysis Slide', 'AT': 'Add text here', 'P4': EN_SAMPLE,
        'C1V': '$77.2M', 'C1L': 'Cost of Goods Sold', 'C2V': '$12.8M', 'C2L': 'Personnel', 'C3V': '$6.4M', 'C3L': 'Sales &amp; Marketing',
        'C4V': '$3.3M', 'C4L': 'General &amp;<br>Administrative', 'C5V': '$4.1M', 'C5L': 'Technology', 'C6V': '$103.8M', 'C6L': 'Total Operating<br>Expenses',
        'T5': 'Profit &amp; Loss Statement', 'ALT5': 'Business team meeting reviewing financial results', 'H51': 'Metric', 'H52': 'FY 2037', 'H53': 'FY 2036',
        'PL1': 'Revenue', 'PA1': '$128.6M', 'PB1': '$112.0M', 'PL2': 'COGS', 'PA2': '$77.2M', 'PB2': '$69.8M', 'PL3': 'Gross Profit', 'PA3': '$51.4M', 'PB3': '$42.2M',
        'PL4': 'Operating  Expenses', 'PA4': '$26.6M', 'PB4': '$24.7M', 'PL5': 'Operating  Profit', 'PA5': '$24.8M', 'PB5': '$17.5M', 'PL6': 'Net Income', 'PA6': '$18.6M', 'PB6': '$12.9M',
        'NM': '14.5% 3.0 pts', 'NML': 'Net Margin', 'KI': 'Key Insight',
        'KIP': 'This is a sample text. Add your desired text here. This is a sample text. Add your desired text here. This is a sample text.',
        'T6': 'Balance Sheet Summary Slide', 'S6': 'AS OF DECEMBER 31, 2037',
        'BS1': 'Total Assets', 'BV1': '$186.4M', 'BS2': 'Total Liabilities', 'BV2': '$92.7M', 'BS3': 'Shareholder’s  Equity', 'BV3': '$93.7M', 'AC': 'ASSET COMPOSITION',
        'T7': 'Cash Flow Overview Slide', 'CF1': 'Operating  Activities', 'CV1': '+$28.4M', 'CF2': 'Investing Activities', 'CV2': '-$14.7M',
        'CF3': 'Financing Activities', 'CV3': '-$6.2M', 'CF4': 'Net Cash Movement', 'CV4': '+$7.5M', 'CP': 'CASH POSITION',
        'PC1': '$25.3M', 'PC2': '+$7.5M', 'PC3': '$32.8M', 'CL1': 'Beginning Cash', 'CL2': 'Net Movement', 'CL3': 'Ending Cash', 'KIP7': EN_SAMPLE,
        'T8': 'Financial Ratios &amp; KPIs', 'KH1': 'KPI', 'KH2': 'FY 2037', 'KH3': 'Change',
        'KR1': 'Gross Margin', 'KA1': '40.0%', 'KC1': '+2.3pts', 'KR2': 'Net Margin', 'KA2': '14.5%', 'KC2': '+3.0pts',
        'KR3': 'Return on Investment', 'KA3': '18.2%', 'KC3': '+2.1pts', 'KR4': 'Debt-to-Equity', 'KA4': '0.99x', 'KC4': '-0.12x',
        'KTK': 'Key Takeaway', 'KTP': EN_SAMPLE, 'PH': 'PERFORMANCE<br>HIGHLIGHT',
        'PV1': '$25.3M', 'PL21': 'Return  on Investment', 'PV2': '40.0%', 'PL22': 'Gross Margin', 'PV3': '14.5%', 'PL23': 'Net Margin',
        'T9': 'Year-over-Year Comparison Slide', 'YH1': 'KPI', 'YH2': 'FY 2036', 'YH3': 'FY 2037', 'YH4': 'Change',
        'YR1': 'Gross Margin', 'YA1': '$112.0M', 'YB1': '$128.6M', 'YC1': '+14.8%', 'YR2': 'Net Margin', 'YA2': '$42.2M', 'YB2': '$51.4M', 'YC2': '+21.8%',
        'YR3': 'Return on Investment', 'YA3': '$17.5M', 'YB3': '$24.8M', 'YC3': '+41.7%', 'YR4': 'Debt-to-Equity', 'YA4': '$12.9M', 'YB4': '$18.6M', 'YC4': '+44.2%',
        'KPD': 'KEY PERFORMANCE DRIVERS', 'N1': '01', 'D1': 'Revenue<br>Growth', 'N2': '02', 'D2': 'Margin<br>Improvement', 'N3': '03', 'D3': 'Cost<br>Discipline',
        'DP': 'This is a sample text. Add your desired text here. Add text here',
        'T10': 'Financial Outlook Slide', 'TG': '2038 TARGETS', 'TV1': '$145M', 'TL1': 'Revenue  Target', 'TV2': '42%', 'TL2': 'Gross Margin Target', 'TV3': '$22M', 'TL3': 'Net Income  Target',
        'NP': 'NEXT YEAR PRIORITIES',
        'PN1': '01', 'PT1': 'Accelerate Revenue Growth', 'PP1': 'This is a sample text. Add your desired text here.',
        'PN2': '02', 'PT2': 'Protect Margins', 'PP2': 'Add your desired text here. This is a sample text.',
        'PN3': '03', 'PT3': 'Invest for Scale', 'PP3': 'This is a sample text. Add your desired text here.',
        'PN4': '04', 'PT4': 'Strengthen Cash Generation', 'PP4': 'Add your desired text here. This is a sample text.',
        'LOGO': 'YOUR COMPANY<br>LOGO HERE', 'END': 'Building Stronger<br>Financial Performance<br>for Sustainable Growth',
        'MAIL': 'Add your email here', 'PHONE': '+1 (234) 567 8901',
    },
    'ar': {
        'SUB': 'أضف عنوانًا فرعيًا هنا', 'BL1': 'أضف نقطتك هنا', 'BL2': 'هذا نص توضيحي', 'BL3': 'أضف النص المطلوب هنا',
        'ALT1': 'ناطحات سحاب بالأبيض والأسود في حي مالي', 'PT': 'قالب عرض تقديمي', 'FIN': 'التقرير', 'REP': 'المالي',
        'CO': 'اسم الشركة', 'COV': 'الأداء المالي للسنة المالية ' + n('2037'), 'RP': 'فترة التقرير', 'RPV': 'يناير — ديسمبر ' + n('2037'),
        'PB': 'إعداد', 'PBV': 'فريق المالية<br>والاستراتيجية',
        'T2': 'شريحة الملخص التنفيذي', 'S2': 'السنة المالية ' + n('2037') + ' في لمحة',
        'K1V': n('$128.6M'), 'K1L': 'إيرادات ' + n('2037'), 'K2V': n('+14.8%'), 'K2L': 'نمو الإيرادات', 'K3V': n('$51.4M'), 'K3L': 'إجمالي الربح', 'K4V': n('$18.6M'), 'K4L': 'صافي الدخل',
        'KT': 'أبرز الخلاصات', 'B1': 'ارتفعت الإيرادات ' + n('14.8%') + ' على أساس سنوي', 'B2': 'بلغ هامش الربح الإجمالي ' + n('40.0%'),
        'B3': 'هذا نص توضيحي', 'B4': 'أضف النص المطلوب هنا', 'Q': 'هذا نص توضيحي، أضف النص المطلوب هنا',
        'T3': 'توزيع<br>الإيرادات', 'P3': 'هذا نص توضيحي، أضف النص المطلوب هنا. هذا نص توضيحي، أضف النص المطلوب هنا. هذا نص توضيحي.',
        'L1': 'حلول المؤسسات', 'LV1': n('$52.4M'), 'L2': 'المنتجات الاستهلاكية', 'LV2': n('$38.7M'), 'L3': 'الخدمات الرقمية', 'LV3': n('$24.6M'), 'L4': 'الاستشارات وغيرها', 'LV4': n('$12.9M'),
        'TR': 'إجمالي الإيرادات', 'TRV': n('$128.6M'),
        'T4': 'شريحة<br>تحليل المصروفات', 'AT': 'أضف نصًا هنا', 'P4': AR_SAMPLE,
        'C1V': n('$77.2M'), 'C1L': 'تكلفة البضاعة المباعة', 'C2V': n('$12.8M'), 'C2L': 'الموظفون', 'C3V': n('$6.4M'), 'C3L': 'المبيعات والتسويق',
        'C4V': n('$3.3M'), 'C4L': 'المصروفات العمومية<br>والإدارية', 'C5V': n('$4.1M'), 'C5L': 'التقنية', 'C6V': n('$103.8M'), 'C6L': 'إجمالي المصروفات<br>التشغيلية',
        'T5': 'قائمة الأرباح والخسائر', 'ALT5': 'اجتماع فريق عمل لمراجعة النتائج المالية', 'H51': 'المؤشر', 'H52': 'السنة المالية ' + n('2037'), 'H53': 'السنة المالية ' + n('2036'),
        'PL1': 'الإيرادات', 'PA1': n('$128.6M'), 'PB1': n('$112.0M'), 'PL2': 'تكلفة البضاعة المباعة', 'PA2': n('$77.2M'), 'PB2': n('$69.8M'),
        'PL3': 'إجمالي الربح', 'PA3': n('$51.4M'), 'PB3': n('$42.2M'), 'PL4': 'المصروفات التشغيلية', 'PA4': n('$26.6M'), 'PB4': n('$24.7M'),
        'PL5': 'الربح التشغيلي', 'PA5': n('$24.8M'), 'PB5': n('$17.5M'), 'PL6': 'صافي الدخل', 'PA6': n('$18.6M'), 'PB6': n('$12.9M'),
        'NM': n('14.5%') + ' ' + n('3.0') + ' نقاط', 'NML': 'هامش صافي الربح', 'KI': 'رؤية رئيسية',
        'KIP': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'T6': 'شريحة ملخص الميزانية العمومية', 'S6': 'كما في ' + n('31') + ' ديسمبر ' + n('2037'),
        'BS1': 'إجمالي الأصول', 'BV1': n('$186.4M'), 'BS2': 'إجمالي الخصوم', 'BV2': n('$92.7M'), 'BS3': 'حقوق المساهمين', 'BV3': n('$93.7M'), 'AC': 'تركيب الأصول',
        'T7': 'شريحة نظرة عامة على التدفق النقدي', 'CF1': 'الأنشطة التشغيلية', 'CV1': n('+$28.4M'), 'CF2': 'الأنشطة الاستثمارية', 'CV2': n('-$14.7M'),
        'CF3': 'الأنشطة التمويلية', 'CV3': n('-$6.2M'), 'CF4': 'صافي حركة النقد', 'CV4': n('+$7.5M'), 'CP': 'المركز النقدي',
        'PC1': n('$25.3M'), 'PC2': n('+$7.5M'), 'PC3': n('$32.8M'), 'CL1': 'النقد أول الفترة', 'CL2': 'صافي الحركة', 'CL3': 'النقد آخر الفترة', 'KIP7': AR_SAMPLE,
        'T8': 'النسب المالية ومؤشرات الأداء', 'KH1': 'المؤشر', 'KH2': 'السنة المالية ' + n('2037'), 'KH3': 'التغيّر',
        'KR1': 'هامش الربح الإجمالي', 'KA1': n('40.0%'), 'KC1': n('+2.3') + ' نقطة', 'KR2': 'هامش صافي الربح', 'KA2': n('14.5%'), 'KC2': n('+3.0') + ' نقاط',
        'KR3': 'العائد على الاستثمار', 'KA3': n('18.2%'), 'KC3': n('+2.1') + ' نقطة', 'KR4': 'نسبة الدين إلى حقوق الملكية', 'KA4': n('0.99x'), 'KC4': n('-0.12x'),
        'KTK': 'الخلاصة الرئيسية', 'KTP': AR_SAMPLE, 'PH': 'أبرز<br>مؤشرات الأداء',
        'PV1': n('$25.3M'), 'PL21': 'العائد على الاستثمار', 'PV2': n('40.0%'), 'PL22': 'هامش الربح الإجمالي', 'PV3': n('14.5%'), 'PL23': 'هامش صافي الربح',
        'T9': 'شريحة المقارنة السنوية', 'YH1': 'المؤشر', 'YH2': 'السنة المالية ' + n('2036'), 'YH3': 'السنة المالية ' + n('2037'), 'YH4': 'التغيّر',
        'YR1': 'هامش الربح الإجمالي', 'YA1': n('$112.0M'), 'YB1': n('$128.6M'), 'YC1': n('+14.8%'), 'YR2': 'هامش صافي الربح', 'YA2': n('$42.2M'), 'YB2': n('$51.4M'), 'YC2': n('+21.8%'),
        'YR3': 'العائد على الاستثمار', 'YA3': n('$17.5M'), 'YB3': n('$24.8M'), 'YC3': n('+41.7%'), 'YR4': 'نسبة الدين إلى حقوق الملكية', 'YA4': n('$12.9M'), 'YB4': n('$18.6M'), 'YC4': n('+44.2%'),
        'KPD': 'محرّكات الأداء الرئيسية', 'N1': '01', 'D1': 'نمو<br>الإيرادات', 'N2': '02', 'D2': 'تحسين<br>الهوامش', 'N3': '03', 'D3': 'الانضباط<br>في التكاليف',
        'DP': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا',
        'T10': 'شريحة التوقعات المالية', 'TG': 'مستهدفات ' + n('2038'), 'TV1': n('$145M'), 'TL1': 'مستهدف الإيرادات', 'TV2': n('42%'), 'TL2': 'مستهدف هامش الربح الإجمالي',
        'TV3': n('$22M'), 'TL3': 'مستهدف صافي الدخل', 'NP': 'أولويات العام المقبل',
        'PN1': '01', 'PT1': 'تسريع نمو الإيرادات', 'PP1': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'PN2': '02', 'PT2': 'حماية الهوامش', 'PP2': 'أضف النص المطلوب هنا. هذا نص توضيحي.',
        'PN3': '03', 'PT3': 'الاستثمار في التوسّع', 'PP3': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'PN4': '04', 'PT4': 'تعزيز توليد النقد', 'PP4': 'أضف النص المطلوب هنا. هذا نص توضيحي.',
        'LOGO': 'شعار<br>شركتك هنا', 'END': 'بناء أداء مالي<br>أقوى من أجل<br>نمو مستدام',
        'MAIL': 'أضف بريدك الإلكتروني هنا', 'PHONE': '+1 (234) 567 8901',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'finance', 'icon': '📊',
    'name': 'التقرير المالي', 'nameEn': 'Financial Report',
    'description': '11 شريحة: غلاف، ملخص تنفيذي، الإيرادات، المصروفات، الأرباح والخسائر، الميزانية، التدفق النقدي، النسب، المقارنة، التوقعات',
    'descriptionEn': '11 slides: cover, summary, revenue, expenses, P&L, balance sheet, cash flow, ratios, YoY, outlook, closing',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'توزيع الإيرادات (رسم حلقي)', 'titleEn': 'Revenue Breakdown (donut)', 'needsData': True},
        {'title': 'تحليل المصروفات', 'titleEn': 'Expense Analysis', 'needsData': True},
        {'title': 'قائمة الأرباح والخسائر', 'titleEn': 'Profit & Loss Statement', 'needsData': True},
        {'title': 'ملخص الميزانية العمومية (شريط مكدّس)', 'titleEn': 'Balance Sheet Summary (stacked bar)', 'needsData': True},
        {'title': 'نظرة عامة على التدفق النقدي', 'titleEn': 'Cash Flow Overview', 'needsData': True},
        {'title': 'النسب المالية ومؤشرات الأداء', 'titleEn': 'Financial Ratios & KPIs', 'needsData': True},
        {'title': 'المقارنة السنوية', 'titleEn': 'Year-over-Year Comparison', 'needsData': True},
        {'title': 'التوقعات المالية', 'titleEn': 'Financial Outlook', 'needsData': True},
        {'title': 'الختام والتواصل', 'titleEn': 'Closing & Contact'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ نسب الرسم الحلقي في كتلة chart-data ومبالغ تركيب الأصول ونسبها وتسمياتها في chart-data-2.',
}
