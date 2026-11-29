# -*- coding: utf-8 -*-
# نموذج «خارطة طريق تحسين الأداء»: ثماني عشرة شريحة بهوية داكنة/كحلية/بنفسجية مع لمسات ليمونية،
# شرائح داكنة بمضلّع مائل (الغلاف، المحتويات، الأقسام، الأسئلة، الختام) وشرائح بيضاء بشريط زخرفي علوي.
KEY = 'sl-performance-improvement'
TITLE = {'ar': 'خارطة طريق تحسين الأداء', 'en': 'Performance Improvement Roadmap'}
COMMENT = 'نموذج «خارطة طريق تحسين الأداء»: غلاف ومحتويات وفواصل أقسام داكنة بمضلّع مائل، ملخص تنفيذي بصورة ومؤشرات، الوضع الحالي والمستقبلي، عظم السمكة للأسباب الجذرية، الأهداف والمؤشرات، نموذج التشغيل، خارطة مرحلية، المبادرات، الموارد والميزانية (حلقة chart-data)، إدارة التغيير، المخاطر، وتيرة القياس، الخطوات التالية، الأسئلة، والختام. الزخارف SVG خلف المحتوى وتنعكس في العربية.'
VARS = ('--ink: #15191A; --dark: #15191A; --navy: #20246D; --violet: #4F56CB; --lime: #C2FC52; --olive: #7DAA1E; '
        '--title: #1E497C; --steel: #A4BCC8; --cyan: #ACDCE6; --gray: #D5D5D5; --txt: #151515; --accent: #4F56CB; --bg: #FFFFFF;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700;900&family=Inter:wght@600&display=swap" rel="stylesheet">',
         'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&family=Inter:wght@600&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Lato', 'Segoe UI', Arial, sans-serif"}


def P(cls, x, cy, lh, tok, w=None, end=False, extra='', tag='p'):
    """نص مطلق: x من جهة البداية (أو النهاية إن end)، وcy مركز السطر الأول بإحداثيات الصورة."""
    side = 'inset-inline-end' if end else 'inset-inline-start'
    st = 'top:%gpx;%s:%gpx;' % (round(cy - lh / 2, 1), side, x)
    if w: st += 'width:%gpx;' % w
    return '<%s class="a %s" style="%s%s">§%s§</%s>' % (tag, cls, st, extra, tok, tag)


def box(x, y, w, h, extra='', cls=''):
    return '<div class="a %s" style="top:%gpx;inset-inline-start:%gpx;width:%gpx;height:%gpx;%s"></div>' % (cls, y, x, w, h, extra)


ICON = {
    # شعار عام محايد: مربع مدوّر مائل قليلًا بإطار سميك
    'logo': '<svg viewBox="0 0 56 58" aria-hidden="true"><path d="M13 6 Q5 6 5 14 L6 45 Q6 53 14 53 L43 51 Q51 50 51 42 L49 13 Q48 5 40 5 Z" fill="none" stroke="currentColor" stroke-width="8.5" stroke-linejoin="round" transform="rotate(-4 28 29)"/></svg>',
    'arr': '<svg class="ico-arr" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M6.8 12h9.6M12.6 8.1l3.9 3.9-3.9 3.9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'person': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="6.2" r="5.2"/><path d="M1 24v-4.6C1 16 5.5 13.6 12 13.6S23 16 23 19.4V24z"/></svg>',
    'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 9.5 12 3l9.5 6.5V21h-19z"/><path d="M2.5 9.5 12 16l9.5-6.5"/><path d="M2.5 21l7-6M21.5 21l-7-6"/><path d="M6.5 11.5V6.5h11v5" /><path d="M9 8.5h6M9 10.5h6"/></svg>',
    'globe': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4.3" ry="10"/><path d="M2 12h20M3.6 6.5h16.8M3.6 17.5h16.8"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 3.2 9 6.8c.4.6.3 1.3-.2 1.8L7.4 9.9c.9 2.3 3.6 5.2 6 6.4l1.4-1.4c.5-.5 1.2-.6 1.8-.2l3.5 2.5c.6.4.8 1.3.3 1.9l-1.5 2c-.6.8-1.6 1.1-2.6.8C9.6 20 4.1 14.4 2.4 7.6c-.2-1 .1-2 .9-2.6l1.9-1.6c.5-.5 1.3-.4 1.4-.2z"/><path d="M14 3.5a7 7 0 0 1 6.5 6.5M14 6.8a3.8 3.8 0 0 1 3.3 3.3" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
}


def logo(x, y, color, tok='LOGO', tx=None, tcy=None):
    tx = tx if tx is not None else x + 93
    tcy = tcy if tcy is not None else y + 23
    return ('<div class="a logo" style="top:%dpx;inset-inline-start:%dpx;color:%s">%s</div>' % (y, x, color, ICON['logo'])
            + P('logotx', tx, tcy, 23, tok))


def icon(name, cx, cy, size, color, cls=''):
    return ('<span class="a ic %s" style="top:%gpx;inset-inline-start:%gpx;width:%dpx;height:%dpx;color:%s">%s</span>'
            % (cls, cy - size / 2, cx - size / 2, size, size, color, ICON[name]))


GLOBAL_DEFS = ('<defs>'
    '<linearGradient id="pBand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F236C"/><stop offset="1" stop-color="#121434"/></linearGradient>'
    '<linearGradient id="pUnder" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#20246D"/><stop offset="1" stop-color="#0E0F22"/></linearGradient>'
    '<linearGradient id="pFold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#A8EC22"/><stop offset=".55" stop-color="#8CCB14"/><stop offset="1" stop-color="#1A1E3E"/></linearGradient>'
    '<linearGradient id="pStrip" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0D0E1C"/><stop offset=".75" stop-color="#20246D"/><stop offset="1" stop-color="#20246D"/></linearGradient>'
    '<linearGradient id="pTopL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#121430"/><stop offset="1" stop-color="#262A7E"/></linearGradient>'
    '<linearGradient id="pRow" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#101225"/><stop offset=".25" stop-color="#121430" stop-opacity=".9"/><stop offset=".7" stop-color="#20246D" stop-opacity="0"/></linearGradient>'
    '<radialGradient id="pGlow" cx=".75" cy=".2" r=".7"><stop offset="0" stop-color="#2E33A6"/><stop offset="1" stop-color="#20246D" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="pVig" cx="1" cy="1" r=".6"><stop offset="0" stop-color="#0C0D18" stop-opacity=".85"/><stop offset="1" stop-color="#0C0D18" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="pDeco" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#BDBDBD"/></linearGradient>'
    '<linearGradient id="pViolH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4F56CB"/><stop offset="1" stop-color="#2D3190"/></linearGradient>'
    '<linearGradient id="pNavyV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3238A2"/><stop offset="1" stop-color="#23266F"/></linearGradient>'
    '<linearGradient id="pGrayH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#BFCED8"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
    '<linearGradient id="pDiag" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22256F"/><stop offset="1" stop-color="#4F56CB"/></linearGradient>'
    '<linearGradient id="pVioV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#23256F"/><stop offset="1" stop-color="#4F56CB"/></linearGradient>'
    '<linearGradient id="pBone" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="1" stop-color="#D9D9D9"/></linearGradient>'
    '<linearGradient id="pSteelH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".3" stop-color="#E8EEF1"/><stop offset="1" stop-color="#A4BCC8"/></linearGradient>'
    '<linearGradient id="pArrR" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7C9CAE"/><stop offset="1" stop-color="#CFDCE3"/></linearGradient>'
    '<linearGradient id="pSteelV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A4BCC8"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
    '<linearGradient id="pSteelV2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C8D7DE"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
    '<linearGradient id="pGrayV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D6D6D6"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
    '<linearGradient id="pViolBand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4F56CB"/><stop offset=".22" stop-color="#4F56CB"/><stop offset="1" stop-color="#22246F"/></linearGradient>'
    + ''.join('<linearGradient id="pRoof%d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="%s"/></linearGradient>' % (i, c)
              for i, c in enumerate(['#BDBDBD', '#B4B6EA', '#DCF7A6', '#D2ECF2']))
    + '<linearGradient id="pDarkBand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#101123"/><stop offset="1" stop-color="#22256F"/></linearGradient>'
    + '</defs>')

DECO = ('<svg class="a bg deco" viewBox="0 0 1280 23" style="top:0;inset-inline-start:0;width:1280px;height:23px" aria-hidden="true">'
        '<polygon points="440,0 871,0 877,23 440,23" fill="url(#pDeco)"/>'
        '<polygon points="871,0 918,0 923,23 877,23" fill="#15191A"/>'
        '<polygon points="929,0 1021,0 1027,23 934,23" fill="#C2FC52"/>'
        '<polygon points="1034,0 1280,0 1280,23 1039,23" fill="#4F56CB"/></svg>')


def head(tok):  # اسم الشركة + عنوان الشريحة في الشرائح البيضاء
    return DECO + P('co', 42, 83, 22, 'CO') + P('ttl', 36, 136, 51, tok)


def bg(inner):
    return '<svg class="a bg" viewBox="0 0 1280 720" style="top:0;inset-inline-start:0;width:1280px;height:720px" aria-hidden="true">' + inner + '</svg>'


DARK_A = '<polygon points="0,0 633,0 813,716 695,716 666,602 0,602" fill="#15191A"/>'
DARK_B = '<polygon points="0,115 667,115 695,0 813,0 633,720 0,720" fill="#15191A"/>'
BG_B = ('<rect width="1280" height="720" fill="#20246D"/><rect width="1280" height="720" fill="url(#pGlow)"/>'
        '<polygon points="0,0 700,0 670,115 0,115" fill="url(#pTopL)"/>'
        '<polygon points="790,0 1280,0 1280,116 760,116" fill="url(#pStrip)"/><rect width="1280" height="720" fill="url(#pVig)"/>')

# ---------- 1) الغلاف ----------
S1 = (bg('<rect width="1280" height="720" fill="#20246D"/>'
         '<polygon points="948,0 1180,0 1243,285 1018,285" fill="url(#pBand)"/>'
         '<polygon points="1175,472 1280,472 1280,602 1205,602" fill="url(#pUnder)"/>'
         '<polygon points="998,472 1176,472 1190,546" fill="url(#pFold)"/>'
         '<polygon points="955,285 1280,285 1280,472 998,472" fill="#C2FC52"/>'
         '<polygon points="785,602 1280,602 1280,720 815,720" fill="url(#pStrip)"/>' + DARK_A)
      + logo(73, 59, 'var(--lime)', tx=166, tcy=83)
      + P('cov', 72, 279, 85, 'COV', tag='h1')
      + P('covs', 72, 528, 36, 'COVS'))

# ---------- 2) المحتويات ----------
ROWS = [(140, 233), (253, 347), (370, 462), (476, 569), (590, 683)]
S2 = (bg(BG_B.replace('url(#pTopL)', '#20246D') + ''.join('<rect x="600" y="%d" width="680" height="%d" fill="url(#pRow)"/>' % (a, b - a) for a, b in ROWS) + DARK_B)
      + P('co lim', 63, 195, 22, 'CO')
      + P('toc', 58, 260, 72, 'TOC', tag='h1')
      + P('stm w', 67, 427, 32, 'STM')
      + ''.join(P('tnum', x, cy, 50, 'N%d' % (i + 1)) + P('tnh', 792, cy, 30, 'HPT')
                for i, (x, cy) in enumerate([(698, 190), (672, 300), (643, 411), (613, 521), (583, 632)])))


# ---------- 3/12) فاصل القسم ----------
def section(num):
    return (bg(BG_B + DARK_B)
            + logo(973, 28, 'var(--violet)', tx=1050, tcy=51)
            + P('topic', 70, 271, 51, 'TOPIC', tag='h1')
            + P('stm w', 71, 413, 32, 'STM')
            + P('t18 w', 70, 505, 24, 'TSS', extra='white-space:nowrap;')
            + '<p class="a bignum bn%s">%s</p>' % (num, num))


S3 = section('01')
S12 = section('02')

# ---------- 4) الملخص التنفيذي ----------
KPI4 = ''.join(P('h23 c', x, 429, 30, 'HH', w=214) + P('kv4 c', x, 486, 56, v, w=214, extra='', tag='p')
               + box(x, 541, 214, 1, 'background:#3A3A3A') + P('t18 c', x + 22, 567, 25, 'TD2', w=170)
               for x, v in [(482, 'V41'), (750, 'V42'), (1018, 'V43')])
S4 = (head('TT4')
      + '<img class="a ph4" src="/templates/freeform/%s/assets/meeting.jpg" alt="§ALT4§" style="top:258px;inset-inline-start:0;width:452px;height:230px">' % KEY
      + bg('<polygon points="0,203 315,203 330,258 0,258" fill="url(#pViolH)"/>'
           '<polygon points="312,182 445,182 463,257 330,257" fill="#C2FC52"/>'
           '<polygon points="332,258 392,258 427,395 367,395" fill="url(#pNavyV)"/>'
           '<polygon points="120,642 430,642 430,720 165,720" fill="url(#pGrayH)"/>'
           '<polygon points="0,488 88,488 165,720 75,720" fill="#4F56CB"/>')
      + P('stm v', 492, 236, 32, 'STM')
      + P('t20', 492, 330, 25, 'TAB4', w=520)
      + KPI4)

# ---------- 5) الوضع الحالي والمستقبلي ----------
ROW5 = [(323, 346, 413), (451, 474, 549), (581, 604, None)]
S5 = (bg('<rect x="0" y="275" width="625" height="90" fill="url(#pGrayV)"/>'
         '<rect x="625" y="0" width="655" height="720" fill="url(#pDiag)"/>'
         '<rect x="625" y="275" width="655" height="445" fill="#FFFFFF" opacity=".04"/>'
         '<line x1="36" y1="413.5" x2="610" y2="413.5" stroke="#222" stroke-width="1"/><line x1="36" y1="549.5" x2="610" y2="549.5" stroke="#222" stroke-width="1"/>'
         '<line x1="663" y1="413.5" x2="1238" y2="413.5" stroke="#FFFFFF" stroke-opacity=".8" stroke-width="1"/><line x1="663" y1="549.5" x2="1238" y2="549.5" stroke="#FFFFFF" stroke-opacity=".8" stroke-width="1"/>'
         + ''.join('<line x1="610" y1="%d" x2="640" y2="%d" stroke="#4F56CB" stroke-width="3"/><line x1="625" y1="%d" x2="640" y2="%d" stroke="#C2FC52" stroke-width="3"/>'
                   '<polygon points="603,%d 609,%d 615,%d 609,%d" fill="#4F56CB"/><polygon points="634,%d 640,%d 646,%d 640,%d" fill="#C2FC52"/>'
                   % (v, v, v, v, v, v - 6, v, v + 6, v, v - 6, v, v + 6) for _, v, _ in ROW5))
      + P('co', 42, 83, 22, 'CO') + P('ttl', 36, 136, 51, 'TT5')
      + P('state v', 38, 249, 28, 'CUR') + P('state w', 38, 249, 28, 'FUT', end=True)
      + ''.join(P('h19', 36, h, 25, 'HP') + P('t18', 36, h + 37, 23, 'TSS', w=290)
                + P('kv5 v', 693, v, 54, 'V5%d' % (i + 1), w=200, end=True, extra='text-align:end;')
                + P('kv5 lim', 670, v, 54, 'V5%d' % (i + 4), w=200)
                + P('h19 w', 44, h, 25, 'HP', end=True, extra='text-align:end;')
                + P('t18 w', 44, h + 37, 23, 'TSS', w=290, end=True, extra='text-align:end;')
                for i, (h, v, _) in enumerate(ROW5)))

# ---------- 6) تحليل الأسباب الجذرية (عظم السمكة) ----------
TOP6 = [(218, 103), (521, 389), (838, 702)]
BOT6 = [(287, 56), (589, 332), (906, 642)]
S6 = (head('TT6')
      + bg('<polygon points="225,216 295,216 340,396 238,396" fill="url(#pBone)"/><polygon points="528,216 598,216 643,396 541,396" fill="url(#pBone)"/>'
           '<polygon points="845,216 915,216 960,396 858,396" fill="url(#pBone)"/><polygon points="480,396 589,396 545,577 468,577" fill="url(#pBone)"/>'
           '<polygon points="0,323 63,396 0,469" fill="#15191A"/>'
           '<line x1="0" y1="396" x2="985" y2="396" stroke="#15191A" stroke-width="3.5"/>'
           + ''.join('<polyline points="%d,216 %d,216 %d,396" fill="none" stroke="#15191A" stroke-width="3"/>' % (x, x + 77, x + 122) for x, _ in TOP6)
           + ''.join('<polyline points="%d,396 %d,577 %d,577" fill="none" stroke="#15191A" stroke-width="3"/>' % (x, x - 45, x - 122) for x, _ in BOT6)
           + '<circle cx="1117" cy="396" r="137" fill="url(#pDiag)"/>')
      + ''.join(P('h21 v', tx, 258, 25, 'HP', w=200) + P('t18', tx, 322, 23, 'TD2', w=175) for _, tx in TOP6)
      + ''.join(P('h21 v', tx, 444, 25, 'HP', w=200) + P('t18', tx, 508, 23, 'TD2', w=152) for _, tx in BOT6)
      + P('circ', 1017, 379, 26, 'TSS', w=200))

# ---------- 7) الأهداف الاستراتيجية ومؤشرات الأداء ----------
COL7 = [(466, '#15191A', 'lim', 'w', 491), (738, '#4F56CB', 'lim', 'w', 764), (1011, '#D5D5D5', 'dk', 'dk', 1040)]
S7 = (head('TT7').replace(DECO, '')
      + P('t20', 35, 248, 25.5, 'TAB', w=385)
      + bg(''.join('<rect x="%d" y="0" width="%d" height="720" fill="%s"/>' % (x, 269 if x != 738 else 270, c) for x, c, _, _, _ in COL7)
           + '<rect x="243" y="458" width="223" height="42" fill="url(#pDarkBand)"/>'
           '<polygon points="0,500 232,500 243,458 285,458 275,500 220,720 0,720" fill="#15191A"/>')
      + ''.join(P('kv7 ' + vc, hx, 432, 54, 'V7%d' % (i + 1)) + P('h21 ' + hc, hx, 517, 25, 'HP', w=230)
                + P('t18 ' + hc, hx - 2, 581, 23, 'TSS', w=225)
                for i, (x, c, vc, hc, hx) in enumerate(COL7)))

# ---------- 8) نموذج التشغيل المستهدف ----------
X8 = [35, 341, 646, 951]
S8 = (head('TT8')
      + bg('<rect x="0" y="178" width="1280" height="106" fill="url(#pViolBand)"/>'
           + ''.join('<rect x="%d" y="201" width="279" height="83" fill="#FFFFFF"/><circle cx="%d" cy="242" r="23" fill="#D9D9D9"/>' % (x - (1 if x == 341 else 0), x + 38) for x in X8)
           + '<rect x="0" y="323" width="1280" height="98" fill="#15191A"/><rect x="488" y="309" width="289" height="30" fill="#FFFFFF"/>'
           '<line x1="35" y1="453.5" x2="488" y2="453.5" stroke="#222" stroke-width="1"/><line x1="777" y1="453.5" x2="1230" y2="453.5" stroke="#222" stroke-width="1"/>'
           '<line x1="35" y1="579.5" x2="488" y2="579.5" stroke="#222" stroke-width="1"/><line x1="777" y1="579.5" x2="1230" y2="579.5" stroke="#222" stroke-width="1"/>')
      + ''.join(P('h21 v', x + 76, 231, 25, 'HP', w=190) for x in X8)
      + ''.join(P('h18 c', 488, cy, 26, 'HP', w=289) for cy in (323, 454, 580))
      + ''.join(P('t18' + (' w' if cy == 365 else ''), x, cy, 23, 'TT2', w=290) for cy in (365, 496, 622) for x in X8))

# ---------- 9) نظرة على خارطة الطريق المرحلية ----------
S9 = (head('TT9')
      + box(35, 261, 188, 45, 'background:#15191A', 'tab') + box(443, 179, 188, 45, 'background:#4F56CB', 'tab') + box(867, 95, 187, 45, 'background:#C2FC52', 'tab')
      + box(0, 306, 427, 83, 'background:#15191A') + box(427, 224, 426, 82, 'background:#4F56CB') + box(853, 140, 427, 83, 'background:#C2FC52')
      + box(0, 389, 427, 300, 'background:linear-gradient(#C1CBCB,#FFFFFF)') + box(427, 306, 426, 290, 'background:linear-gradient(#B7B9EB,#FFFFFF)')
      + box(853, 223, 427, 320, 'background:linear-gradient(#E5FBC6,#FFFFFF)')
      + P('tab17 w', 49, 287, 24, 'ITH') + P('tab17 w', 457, 204, 24, 'ITH') + P('tab17 dk', 881, 121, 24, 'ITH')
      + P('h21 w', 53, 348, 28, 'HP') + P('h21 w', 459, 265, 28, 'HP') + P('h21 dk', 882, 178, 28, 'HP')
      + P('t18', 53, 428, 23, 'TT2', w=320) + P('t18', 459, 345, 23, 'TT2', w=320) + P('t18', 882, 259, 23, 'TT2', w=320)
      + ''.join(icon('arr', 67, cy, 24, '#15191A') + P('t18', 101, cy, 23, 'TT2', w=300) for cy in (516, 608))
      + ''.join(icon('arr', 472, cy, 24, '#4F56CB') + P('t18', 506, cy, 23, 'TT2', w=300) for cy in (429, 522, 608))
      + ''.join(icon('arr', 898, cy, 24, '#7DAA1E') + P('t18', 932, cy, 23, 'TT2', w=300) for cy in (338, 429, 522, 608)))

# ---------- 10) المبادرات الرئيسية ----------
COL10 = [(87, '#15191A', 'w', 15), (392, '#4F56CB', 'w', 20), (698, '#C2FC52', 'dk', 18), (1003, '#ACDCE6', 'dk', 18)]
S10 = (head('TT10')
       + bg('<rect x="0" y="328" width="87" height="392" fill="url(#pVioV)"/>'
            + ''.join('<polygon points="%d,180 %d,180 %d,237 %d,237" fill="url(#pRoof%d)"/><rect x="%d" y="237" width="277" height="91" fill="%s"/>'
                      '<rect x="%d" y="328" width="277" height="312" fill="url(#pGrayV)"/><rect x="%d" y="413" width="60" height="4" fill="#15191A"/>'
                      % (x - 42, x + 231, x + 277, x, i, x, c, x, x + o) for i, (x, c, _, o) in enumerate(COL10)))
       + P('n10', 30, 463, 30, 'N1', w=52) + P('n10', 30, 555, 30, 'N2', w=52)
       + ''.join(P('h20 ' + tc, x + o, 273, 24, 'HP', w=200) + P('b18', x + o, 362, 23, 'TSS', w=225)
                 + P('t18', x + o, 463, 23, 'BS', w=225) + P('t18', x + o, 555, 23, 'TSS', w=225)
                 for x, c, tc, o in COL10))

# ---------- 11) الموارد والميزانية ----------
S11 = (head('TT11')
       + box(0, 178, 1280, 317, 'background:#15191A')
       + '<svg class="a donut" id="donut" viewBox="0 0 256 256" style="top:213px;inset-inline-start:44px;width:256px;height:256px" aria-hidden="true"></svg>'
       + P('kv11 c', 72, 315, 54, 'V111', w=200) + P('h19 lim c', 112, 363, 23, 'HPT', w=120, extra='white-space:normal;')
       + P('t18 w', 342, 303, 23, 'TSS', w=175)
       + ''.join(P('h21 ' + hc, x, 221, 25, 'HP', w=200) + P('kv11b', x + 1, 312, 42, v) + box(x + 3, 357, 62, 4, 'background:#FFFFFF')
                 + P('t18 w', x - 1, 397, 23, 'TSS', w=225)
                 for x, hc, v in [(592, 'lim', 'V112'), (943, 'v', 'V113')])
       + ''.join(P('n11', x, 549, 28, 'N%d' % (i + 1)) + P('t18', x, 586, 23, 'BSS', w=205) for i, x in enumerate([47, 348, 649, 950])))

# ---------- 13) إدارة التغيير والتواصل ----------
ROW13 = [(184, 141, 213, '#15191A', '#3A3E40'), (349, 140, 378, '#4F56CB', '#2A2E8F'), (513, 142, 542, '#C2FC52', '#6A9F02')]
LINE13 = ['#15191A', '#4F56CB', '#C2FC52']
S13 = (head('TT13')
       + bg('<rect x="38" y="184" width="156" height="471" fill="url(#pSteelH)"/>'
            + ''.join('<rect x="194" y="%d" width="411" height="%d" fill="#E9EEF1"/>' % (y, h) for y, h, _, _, _ in ROW13)
            + ''.join('<polygon points="164,%d 288,%d 314,%d 164,%d" fill="%s"/><polygon points="164,%d 194,%d 194,%d" fill="%s"/>'
                      % (iy, iy, iy + 83, iy + 83, c, iy + 83, iy + 83, iy + 113, fc) for _, _, iy, c, fc in ROW13)
            + ''.join('<polyline points="194,%d 1194,%d 1226,%d" fill="none" stroke="%s" stroke-width="3"/>' % (b, b, t, c)
                      for (b, t), c in zip([(326, 195), (489, 357), (655, 522)], LINE13)))
       + ''.join(icon('person', 261, iy + 46, 58, '#FFFFFF') for _, _, iy, _, _ in ROW13)
       + '<p class="a vert" style="top:403px;inset-inline-start:-116px;width:400px">§HP§</p>'
       + ''.join(P('h20 dk', 364, cy, 25, 'HP', w=220) for cy in (242, 407, 571))
       + ''.join(icon('arr', ix, cy + 1, 24, '#222') + P('t18', ix + 34, cy, 23, 'TSS', w=172) for cy in (227, 393, 558) for ix in (649, 927)))

# ---------- 14) خطة تخفيف المخاطر ----------
CH = lambda x, y, dx: ' '.join('%d,%d' % (x + dx * a, y + b) for a, b in [(0, 0), (8, 0), (20, 17), (8, 34), (0, 34), (12, 17)])
S14 = (head('TT14')
       + bg('<polygon points="360,209 742,209 820,287 820,720 360,720" fill="url(#pSteelH)"/>'
            '<polygon points="820,287 896,209 1280,209 1280,720 820,720" fill="url(#pVioV)"/>'
            '<polygon points="820,360 925,360 955,405 925,450 820,450" fill="url(#pArrR)"/>'
            '<polygon points="683,496 712,451 820,451 820,541 712,541" fill="#3E44B5"/>'
            + ''.join('<polygon points="%s" fill="#FFFFFF"/>' % CH(862 + 23 * k, 388, 1) for k in range(3))
            + ''.join('<polygon points="%s" fill="#C2FC52"/>' % CH(782 - 23 * k, 479, -1) for k in range(3))
            + ''.join('<rect x="372" y="%d" width="7" height="45" fill="#9FB9C6"/><rect x="1243" y="%d" width="7" height="45" fill="#C2FC52"/>' % (c - 22, c - 22)
                      for c in (341, 430, 515, 605)))
       + P('stm26', 40, 267, 32, 'STM14', w=262) + P('t18', 39, 424, 23, 'TT2', w=270)
       + P('h23 dk', 372, 267, 30, 'HPU') + P('h23 w', 30, 267, 30, 'HPU', end=True, extra='text-align:end;')
       + ''.join(P('t18', 414, c - 11, 23, 'TT2', w=290) + P('t18 w', 68, c - 11, 23, 'TT2', w=290, end=True, extra='text-align:end;') for c in (341, 430, 515, 605)))

# ---------- 15) وتيرة القياس وإعداد التقارير ----------
HD15 = [(0, 305, '#15191A', 'w', 'url(#pSteelV)', 0, 322), (324, 635, '#4F56CB', 'w', 'url(#pSteelV2)', 342, 310), (647, 958, '#C2FC52', 'dk', 'url(#pSteelV)', 665, 310), (970, 1280, '#ACDCE6', 'dk', 'url(#pSteelV2)', 988, 292)]
TX15 = [33, 364, 682, 1008]
BAR15 = ['#15191A', '#4F56CB', '#C2FC52', '#ACDCE6']
S15 = (head('TT15')
       + bg(''.join('<rect x="%d" y="284" width="%d" height="190" fill="%s"/>' % (bx, bw, bf) for _, _, _, _, bf, bx, bw in HD15)
            + ''.join('<polygon points="%d,214 %d,214 %d,284 %d,284" fill="%s"/>' % (a, b, min(b + 17, 1280), a + (17 if a else 0), c) for a, b, c, _, _, _, _ in HD15)
            + ''.join('<polygon points="%d,230 %d,249 %d,268" fill="%s" stroke="#FFFFFF" stroke-width="3" stroke-linejoin="miter"/>' % (b + 4, b + 28, b + 10, c) for a, b, c, _, _, _, _ in HD15[:3])
            + ''.join('<rect x="%d" y="395" width="90" height="4" fill="%s"/>' % (x, c) for x, c in zip(TX15, BAR15))
            + ''.join('<rect x="%d" y="%d" width="7" height="45" fill="#A1B8C8"/>' % (x + 3, c - 22) for x in TX15 for c in (449, 538)))
       + ''.join(P('h22 ' + tc, x, 248, 28, 'HHU') for x, (_, _, _, tc, _, _, _) in zip(TX15, HD15))
       + ''.join(P('b18', x, 330, 23, 'TSS', w=232) + P('t18', x + 29, 438, 23, 'TSS', w=225) + P('t18', x + 29, 527, 23, 'TSS', w=225) for x in TX15))

# ---------- 16) الخطوات التالية ----------
S16 = (head('TT16')
       + P('stm26', 35, 204, 32, 'STM') + P('t18', 34, 286, 24, 'TAB', extra='white-space:nowrap;')
       + bg('<polygon points="0,381 398,381 413,453 0,453" fill="#C2FC52"/><polygon points="383,327 882,327 897,399 398,399" fill="#4F56CB"/>'
            '<polygon points="867,273 1280,273 1280,345 882,345" fill="#15191A"/>')
       + P('h22 dk', 33, 418, 28, 'HPU') + P('h22 w', 442, 360, 28, 'HPU') + P('h22 w', 925, 309, 28, 'HPU')
       + P('t18', 33, 487, 23, 'TT2', w=330) + icon('arr', 47, 568, 24, '#222') + P('t18', 82, 568, 23, 'TT2', w=300)
       + P('t18', 442, 436, 23, 'TT2', w=330) + icon('arr', 456, 517, 24, '#222') + P('t18', 491, 517, 23, 'TT2', w=300)
       + P('t18', 925, 383, 23, 'TT2', w=330) + icon('arr', 940, 464, 24, '#222') + P('t18', 974, 464, 23, 'TT2', w=290))

# ---------- 17) الأسئلة ----------
S17 = (bg('<rect width="1280" height="720" fill="#20246D"/><rect width="1280" height="720" fill="url(#pGlow)"/>'
          '<polygon points="785,600 1280,600 1280,720 815,720" fill="url(#pStrip)"/><rect width="1280" height="720" fill="url(#pVig)"/>' + DARK_A
          + '<line x1="931" y1="216.5" x2="1069" y2="216.5" stroke="#4F56CB"/><line x1="931" y1="398.5" x2="1069" y2="398.5" stroke="#4F56CB"/>')
       + logo(59, 49, '#FFFFFF', tx=142, tcy=72)
       + P('qa', 62, 260, 160, 'QA', tag='h1') + P('qq', 72, 387, 34, 'QQ') + P('t20 w', 72, 452, 25, 'TAB4')
       + ''.join(P('n17', 852, cy + 5, 34, 'N%d' % (i + 1)) + P('h19 w', 931, cy, 25, 'HPT', extra='font-size:22.5px;') + P('t18 w', 931, cy + 38, 23, 'TT2', w=300)
                 for i, cy in enumerate((98, 279, 460))))

# ---------- 18) الختام ----------
S18 = (bg(BG_B + DARK_B + '<line x1="825" y1="362.5" x2="1061" y2="362.5" stroke="#FFFFFF" stroke-opacity=".85"/><line x1="830" y1="499.5" x2="1066" y2="499.5" stroke="#FFFFFF" stroke-opacity=".85"/>')
       + P('thx', 36, 285, 75, 'THX', tag='h1') + P('t20 w', 46, 447, 25, 'TAB4')
       + logo(52, 578, 'var(--lime)', tx=143, tcy=602)
       + ''.join(icon(ic, ix, iy, 36, 'var(--lime)') + P('h20 w', 917, ly, 26, lt) + P('t18 w', 917, ly + 33, 24, 'TD2', extra='white-space:nowrap;')
                 for ic, ix, iy, ly, lt in [('mail', 844, 274, 272, 'EM'), ('globe', 846, 420, 417, 'WEB'), ('phone', 846, 555, 552, 'CON')]))

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18]

STYLE = """  .a { position: absolute; margin: 0; }
  .frame { color: var(--txt); }
  /* الشعار العام ونصه */
  .logo { width: 56px; height: 58px; } .logo svg { width: 100%; height: 100%; }
  .logotx { font-size: 17px; line-height: 23px; letter-spacing: 3px; color: #FFFFFF; white-space: nowrap; }
  /* الزخارف SVG تنعكس في العربية */
  html[dir="rtl"] .bg { transform: scaleX(-1); }
  html[dir="rtl"] .ico-arr { transform: scaleX(-1); }
  .ic svg { width: 100%; height: 100%; display: block; }
  /* اسم الشركة والعنوان في الشرائح البيضاء */
  .co { font-size: 17px; line-height: 22px; letter-spacing: 4.5px; color: #111; white-space: nowrap; }
  .co.lim { color: var(--lime); letter-spacing: 4.6px; }
  .ttl { font-size: 42.5px; line-height: 51px; font-weight: 300; color: var(--title); white-space: nowrap; }
  .ttl b { font-weight: 700; }
  /* أنماط النص المشتركة */
  .t18 { font-size: 18.5px; line-height: 23px; color: var(--txt); }
  .t20 { font-size: 21.5px; line-height: 25px; color: var(--txt); }
  .b18 { font-size: 18.5px; line-height: 23px; font-weight: 700; color: var(--txt); }
  .h18 { font-size: 18px; line-height: 26px; font-weight: 700; color: var(--txt); }
  .h19 { font-size: 21px; line-height: 25px; font-weight: 700; color: var(--txt); white-space: nowrap; }
  .h20 { font-size: 20px; line-height: 24px; font-weight: 700; }
  .h21 { font-size: 21px; line-height: 25px; font-weight: 700; }
  .h22 { font-size: 23.5px; line-height: 28px; font-weight: 700; white-space: nowrap; }
  .h23 { font-size: 23px; line-height: 30px; font-weight: 700; color: var(--txt); white-space: nowrap; }
  .stm { font-size: 27.5px; line-height: 32px; font-weight: 700; white-space: nowrap; }
  .stm26 { font-size: 28.5px; line-height: 32px; font-weight: 700; color: #111; }
  .w { color: #FFFFFF; } .v { color: var(--violet); } .lim { color: var(--lime); } .dk { color: #111; }
  .c { text-align: center; }
  /* الغلاف */
  .cov { font-size: 73px; line-height: 85px; font-weight: 700; color: #FFFFFF; white-space: nowrap; }
  .covs { font-size: 30.5px; line-height: 36px; letter-spacing: 2.4px; color: var(--lime); white-space: nowrap; }
  /* المحتويات */
  .toc { font-size: 61px; line-height: 72px; font-weight: 700; color: #FFFFFF; white-space: nowrap; }
  .tnum { font-size: 46px; line-height: 50px; font-weight: 300; color: var(--lime); }
  .tnh { font-size: 28px; line-height: 30px; font-weight: 700; color: #FFFFFF; white-space: nowrap; }
  /* فاصل القسم */
  .topic { font-size: 43px; line-height: 51px; font-weight: 700; color: var(--violet); white-space: nowrap; }
  .bignum { font-size: 373px; line-height: 400px; letter-spacing: -25px; font-weight: 400; color: transparent; -webkit-text-stroke: 1.2px var(--lime); font-family: 'Inter', Arial, sans-serif; font-weight: 600; top: 341px; white-space: nowrap; }
  .bn01 { inset-inline-end: 73px; } .bn02 { inset-inline-end: -1px; }
  html[dir="rtl"] .bn01 { inset-inline-end: 29px; } html[dir="rtl"] .bn02 { inset-inline-end: -8px; }
  /* الملخص التنفيذي */
  .ph4 { object-fit: cover; clip-path: polygon(0 0, 392px 0, 100% 100%, 0 100%); }
  html[dir="rtl"] .ph4 { clip-path: polygon(60px 0, 100% 0, 100% 100%, 0 100%); }
  .h23.c { font-size: 25.5px; }
  .kv4 { font-size: 46px; line-height: 56px; font-weight: 300; color: var(--violet); }
  /* الوضع الحالي والمستقبلي */
  .state { font-size: 22px; line-height: 28px; font-weight: 700; letter-spacing: 5.5px; white-space: nowrap; }
  .kv5 { font-size: 45px; line-height: 54px; font-weight: 300; white-space: nowrap; }
  /* عظم السمكة */
  .circ { font-size: 21px; line-height: 26px; font-weight: 700; color: var(--lime); text-align: center; }
  /* الأهداف */
  .kv7 { font-size: 45px; line-height: 54px; font-weight: 300; white-space: nowrap; }
  /* المرحلية: لسان بزاوية مطوية */
  .tab { clip-path: polygon(0 0, calc(100% - 13px) 0, 100% 13px, 100% 100%, 0 100%); }
  html[dir="rtl"] .tab { clip-path: polygon(13px 0, 100% 0, 100% 100%, 0 100%, 0 13px); }
  .tab17 { font-size: 17.5px; line-height: 24px; white-space: nowrap; }
  /* المبادرات */
  .n10 { font-size: 24px; line-height: 30px; font-weight: 300; color: var(--lime); text-align: center; }
  /* الموارد والميزانية */
  .kv11 { font-size: 46px; line-height: 54px; font-weight: 300; color: #FFFFFF; }
  .kv11b { font-size: 36px; line-height: 42px; font-weight: 700; color: #FFFFFF; white-space: nowrap; }
  .n11 { font-size: 24px; line-height: 28px; font-weight: 300; color: var(--violet); }
  /* إدارة التغيير: عنوان عمودي */
  .vert { font-size: 20px; line-height: 30px; font-weight: 700; letter-spacing: 5px; color: #111; text-align: center; transform: rotate(-90deg); white-space: nowrap; }
  html[dir="rtl"] .vert { transform: rotate(90deg); }
  /* الأسئلة والختام */
  .qa { font-size: 158px; line-height: 160px; font-weight: 700; color: #FFFFFF; white-space: nowrap; }
  .qq { font-size: 32px; line-height: 34px; font-weight: 700; color: #FFFFFF; white-space: nowrap; }
  .n17 { font-size: 28px; line-height: 34px; font-weight: 300; color: var(--lime); }
  .thx { font-size: 66px; line-height: 75px; font-weight: 700; color: #FFFFFF; white-space: nowrap; }
  /* العربية: أوزان الخط وتباعد الأحرف */
  html[lang="ar"] .co, html[lang="ar"] .logotx, html[lang="ar"] .covs, html[lang="ar"] .state, html[lang="ar"] .vert { letter-spacing: 0; }
  html[lang="ar"] .ttl { font-weight: 400; }
  html[lang="ar"] .co { font-size: 19px; } html[lang="ar"] .logotx { font-size: 18px; }
  html[lang="ar"] .ttl b { font-weight: 800; }
  html[lang="ar"] .vert { font-size: 24px; }"""

JSON_BLOCKS = {'chart-data': {'value': 58, 'max': 100, 'track': '#EEEEEE', 'color': '#C2FC52'}}

EXTRA_SCRIPT = """  // تحميل خط الأرقام الكبيرة مبكرًا لأن شرائح الأقسام مخفية عند الفتح
  if (document.fonts && document.fonts.load) ['600 40px Inter', '300 40px Lato', '700 40px Lato', '400 40px Lato'].forEach(function (f) { document.fonts.load(f); });
  // حلقة الميزانية (الشريحة 11) من كتلة chart-data، والقوس يبدأ من الأعلى باتجاه عقارب الساعة (عكسها في العربية)
  (function () {
    var cd = JSON.parse(document.getElementById('chart-data').textContent);
    var svg = document.getElementById('donut'); if (!svg) return;
    var ns = 'http://www.w3.org/2000/svg', r = 112, c = 2 * Math.PI * r, f = Math.max(0, Math.min(1, cd.value / cd.max));
    function ring(color, len) { var e = document.createElementNS(ns, 'circle'); e.setAttribute('cx', 128); e.setAttribute('cy', 128); e.setAttribute('r', r);
      e.setAttribute('fill', 'none'); e.setAttribute('stroke', color); e.setAttribute('stroke-width', 32);
      if (len != null) { e.setAttribute('stroke-dasharray', len + ' ' + c); e.setAttribute('transform', 'rotate(-90 128 128)' + (RTL ? ' translate(0 256) scale(1 -1)' : '')); }
      svg.appendChild(e); }
    ring(cd.track); ring(cd.color, f * c);
  })();"""

TT = lambda en_b, en_l='SLIDE': '<b>%s</b> %s' % (en_b, en_l)
TA = lambda ar_b: '<span>شريحة</span> <b>%s</b>' % ar_b

STR = {
    'en': {
        'LOGO': 'YOUR COMPANY<br>LOGO HERE', 'CO': 'YOUR COMPANY NAME HERE',
        'COV': 'PERFORMANCE<br>IMPROVEMENT<br>ROADMAP', 'COVS': 'PRESENTATION TEMPLATE',
        'TOC': 'TABLE OF<br>CONTENTS', 'STM': 'Insert your heading statement here.<br>A brief statement about your topic.',
        'N1': '01', 'N2': '02', 'N3': '03', 'N4': '04', 'N5': '05',
        'HPT': 'Heading Placeholder', 'HP': 'HEADING PLACEHOLDER', 'HPU': 'HEADING PLACEHOLDER', 'HH': 'Heading Here', 'HHU': 'HEADING HERE',
        'TOPIC': 'TOPIC TITLE<br>PLACEHOLER', 'TSS': 'Insert your desired text here. This is a sample text.',
        'TD2': 'Insert your desired text here.', 'TT2': 'Insert your desired text here.<br>This is a sample text.',
        'BS': 'A brief statement about your topic.', 'BSS': 'A brief statement about your topic. This is a sample text.',
        'TAB': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'TAB4': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'ITH': 'INSERT TEXT HERE', 'ALT4': 'Team meeting around a table',
        'TT4': TT('EXECUTIVE SUMMARY'), 'TT5': '<b>CURRENT STATE</b><br><b>ASSESSMENT</b> SLIDE',
        'TT6': TT('ROOT CAUSE ANALYSIS'), 'TT7': '<b>STRATEGIC GOALS</b><br><b>&amp; KPIs</b> SLIDE',
        'TT8': TT('TARGET OPERATING MODEL'), 'TT9': '<b>PHASED ROADMAP</b><br><b>OVERVIEW</b> SLIDE',
        'TT10': TT('KEY INITIATIVES (WORKSTREAMS)'), 'TT11': TT('RESOURCES &amp; BUDGET REQUIREMENTS'),
        'TT13': TT('CHANGE MANAGEMENT &amp; COMMUNICATION'), 'TT14': TT('RISK MITIGATION PLAN'),
        'TT15': TT('MEASUREMENT &amp; REPORTING CADENCE'), 'TT16': TT('NEXT STEPS'),
        'V41': '<bdi dir="ltr">$3.5B</bdi>', 'V42': '<bdi dir="ltr">500+</bdi>', 'V43': '<bdi dir="ltr">4.7%</bdi>',
        'CUR': 'CURRENT STATE', 'FUT': 'FUTURE STATE',
        'V51': '<bdi dir="ltr">$3.5B</bdi>', 'V52': '<bdi dir="ltr">34%</bdi>', 'V53': '<bdi dir="ltr">100+</bdi>',
        'V54': '<bdi dir="ltr">$25B</bdi>', 'V55': '<bdi dir="ltr">89%</bdi>', 'V56': '<bdi dir="ltr">500+</bdi>',
        'V71': '<bdi dir="ltr">89%</bdi>', 'V72': '<bdi dir="ltr">$4.5B</bdi>', 'V73': '<bdi dir="ltr">700+</bdi>',
        'V111': '<bdi dir="ltr">$4.3B</bdi>', 'V112': '<bdi dir="ltr">$45.3M</bdi>', 'V113': '<bdi dir="ltr">500+</bdi>',
        'STM14': 'Insert your heading statement here. A brief statement about your topic.',
        'QA': 'Q&amp;A', 'QQ': 'DO YOU HAVE ANY QUESTIONS?',
        'THX': 'Thank You<br>Connect With Us', 'EM': 'EMAIL', 'WEB': 'WEBSITE', 'CON': 'CONTACT',
    },
    'ar': {
        'LOGO': 'شعار شركتك<br>هنا', 'CO': 'اسم شركتك هنا',
        'COV': 'خارطة طريق<br>تحسين<br>الأداء', 'COVS': 'قالب عرض تقديمي',
        'TOC': 'جدول<br>المحتويات', 'STM': 'أدخل عبارتك الرئيسية هنا.<br>عبارة موجزة عن موضوعك.',
        'N1': '01', 'N2': '02', 'N3': '03', 'N4': '04', 'N5': '05',
        'HPT': 'عنوان نائب', 'HP': 'عنوان نائب', 'HPU': 'عنوان نائب', 'HH': 'العنوان هنا', 'HHU': 'العنوان هنا',
        'TOPIC': 'عنوان الموضوع<br>النائب', 'TSS': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'TD2': 'أدخل النص المطلوب هنا.', 'TT2': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'BS': 'عبارة موجزة عن موضوعك.', 'BSS': 'عبارة موجزة عن موضوعك. هذا نص توضيحي.',
        'TAB': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'TAB4': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'ITH': 'أدخل النص هنا', 'ALT4': 'اجتماع فريق حول طاولة',
        'TT4': TA('الملخص التنفيذي'), 'TT5': '<span>شريحة</span> <b>تقييم</b><br><b>الوضع الحالي</b>',
        'TT6': TA('تحليل الأسباب الجذرية'), 'TT7': '<span>شريحة</span> <b>الأهداف</b><br><b>ومؤشرات الأداء</b>',
        'TT8': TA('نموذج التشغيل المستهدف'), 'TT9': '<span>شريحة</span> <b>خارطة الطريق</b><br><b>المرحلية</b>',
        'TT10': TA('المبادرات الرئيسية (مسارات العمل)'), 'TT11': TA('متطلبات الموارد والميزانية'),
        'TT13': TA('إدارة التغيير والتواصل'), 'TT14': TA('خطة تخفيف المخاطر'),
        'TT15': TA('وتيرة القياس وإعداد التقارير'), 'TT16': TA('الخطوات التالية'),
        'V41': '<bdi dir="ltr">$3.5B</bdi>', 'V42': '<bdi dir="ltr">500+</bdi>', 'V43': '<bdi dir="ltr">4.7%</bdi>',
        'CUR': 'الوضع الحالي', 'FUT': 'الوضع المستقبلي',
        'V51': '<bdi dir="ltr">$3.5B</bdi>', 'V52': '<bdi dir="ltr">34%</bdi>', 'V53': '<bdi dir="ltr">100+</bdi>',
        'V54': '<bdi dir="ltr">$25B</bdi>', 'V55': '<bdi dir="ltr">89%</bdi>', 'V56': '<bdi dir="ltr">500+</bdi>',
        'V71': '<bdi dir="ltr">89%</bdi>', 'V72': '<bdi dir="ltr">$4.5B</bdi>', 'V73': '<bdi dir="ltr">700+</bdi>',
        'V111': '<bdi dir="ltr">$4.3B</bdi>', 'V112': '<bdi dir="ltr">$45.3M</bdi>', 'V113': '<bdi dir="ltr">500+</bdi>',
        'STM14': 'أدخل عبارتك الرئيسية هنا. عبارة موجزة عن موضوعك.',
        'QA': 'س و ج', 'QQ': 'هل لديكم أي أسئلة؟',
        'THX': 'شكرًا لكم<br>تواصلوا معنا', 'EM': 'البريد الإلكتروني', 'WEB': 'الموقع الإلكتروني', 'CON': 'التواصل',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '📈',
    'name': 'خارطة طريق تحسين الأداء', 'nameEn': 'Performance Improvement Roadmap',
    'description': 'ثماني عشرة شريحة: الوضع الحالي، الأسباب الجذرية، الأهداف والمؤشرات، الخارطة المرحلية، الميزانية، المخاطر',
    'descriptionEn': '18 slides: current state, root causes, goals & KPIs, phased roadmap, budget, risks, next steps',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'فاصل القسم الأول', 'titleEn': 'Section Divider 01'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'تقييم الوضع الحالي والمستقبلي', 'titleEn': 'Current State Assessment', 'needsData': True},
        {'title': 'تحليل الأسباب الجذرية', 'titleEn': 'Root Cause Analysis'},
        {'title': 'الأهداف الاستراتيجية ومؤشرات الأداء', 'titleEn': 'Strategic Goals & KPIs', 'needsData': True},
        {'title': 'نموذج التشغيل المستهدف', 'titleEn': 'Target Operating Model'},
        {'title': 'خارطة الطريق المرحلية', 'titleEn': 'Phased Roadmap Overview'},
        {'title': 'المبادرات الرئيسية', 'titleEn': 'Key Initiatives (Workstreams)'},
        {'title': 'متطلبات الموارد والميزانية', 'titleEn': 'Resources & Budget Requirements', 'needsData': True},
        {'title': 'فاصل القسم الثاني', 'titleEn': 'Section Divider 02'},
        {'title': 'إدارة التغيير والتواصل', 'titleEn': 'Change Management & Communication'},
        {'title': 'خطة تخفيف المخاطر', 'titleEn': 'Risk Mitigation Plan'},
        {'title': 'وتيرة القياس وإعداد التقارير', 'titleEn': 'Measurement & Reporting Cadence'},
        {'title': 'الخطوات التالية', 'titleEn': 'Next Steps'},
        {'title': 'الأسئلة والأجوبة', 'titleEn': 'Q&A'},
        {'title': 'الشكر والتواصل', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والزخارف وغيّر النصوص والأرقام فقط؛ نسبة حلقة الميزانية في الشريحة 11 في كتلة chart-data (value وmax).',
}
