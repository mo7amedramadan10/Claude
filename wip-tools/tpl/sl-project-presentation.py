# -*- coding: utf-8 -*-
# نموذج «عرض مشروع»: خمس عشرة شريحة بالأزرق الداكن والبرتقالي والأخضر — غلاف بشرائط مائلة، جدول أعمال بصورة،
# نظرة عامة، خلفية وسياق، أهداف بدوائر متداخلة، نطاق، أصحاب مصلحة، نهج، جدول زمني، مخرجات، موارد، مخاطر، حالة، خطوات، ختام.
KEY = 'sl-project-presentation'
TITLE = {'ar': 'عرض المشروع', 'en': 'Project Presentation'}
COMMENT = ('نموذج «عرض مشروع»: شريط علوي أزرق/برتقالي، عنوان كبير بالأزرق الداكن وسطر اسم الشركة فوقه، '
           'وكتل لونية ثابتة بإحداثيات مطلقة. الأرقام في الشرائح نصوص قابلة للتعديل، والدوائر والمؤشرات بنسبها من CSS.')
VARS = ('--ink: #111111; --navy: #234865; --navy-2: #1A364C; --steel: #3F7192; --accent: #E8A14E; '
        '--green: #83C144; --pale: #DEE7EE; --rule: #C9D3DC; --bg: #FFFFFF;')
A = '/templates/freeform/sl-project-presentation/assets/'


def P(top, start, w, key, cls='', tag='p', extra=''):
    """نص بموضع مطلق: top وبداية السطر والعرض بالبكسل."""
    ws = ('width:%dpx;' % w) if w else ''
    return '<%s class="a %s" style="top:%spx;inset-inline-start:%spx;%s%s">§%s§</%s>' % (tag, cls, top, start, ws, extra, key, tag)


def BOX(top, start, w, h, cls='', extra=''):
    return '<div class="a %s" style="top:%spx;inset-inline-start:%spx;width:%spx;height:%spx;%s"></div>' % (cls, top, start, w, h, extra)


ARR = ('<svg class="ic arr" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/>'
       '<path d="M7 12h9M12.5 8l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')
SEND = ('<svg class="send" viewBox="0 0 48 48" aria-hidden="true"><path d="M43 6 5 20l16 6 6 16z M21 26 43 6" fill="none" stroke="currentColor" '
        'stroke-width="3" stroke-linejoin="round"/></svg>')
STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 16.9l-5.2 2.8 1-5.9L3.5 9.7l5.9-.8z"/></svg>'
LOGO = ('<svg class="logo %s" viewBox="0 0 60 66" aria-hidden="true"><path fill="var(--navy)" fill-rule="evenodd" d="M10 3C24 -1 40 0 52 5c6 3 8 7 8 14v26c0 9-3 14-10 17'
        'C36 67 22 67 10 63 3 61 0 56 0 47V18C0 9 3 5 10 3zM17 14c-4 1-6 3-6 8v21c0 5 2 8 6 9 9 3 18 3 26 0 4-1 6-4 6-9V22c0-5-2-7-6-8-9-3-18-3-26 0z"/></svg>')
ICON = {
    'mail': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M3 10l9-7 9 7v11H3zm2 1.6V19h14v-7.4l-7 5zM7 8h10v5.5l-5 3.4-5-3.4zM9 9.5v1h6v-1zm0 2v1h6v-1z"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" d="M6.5 3.5l3 3-1.6 2.2a11 11 0 0 0 5.4 5.4l2.2-1.6 3 3-2 2.5C10.8 18 4.9 12 3.9 6.3z"/><path fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" d="M14 6.5a4 4 0 0 1 3.5 3.5M14 3.3a7 7 0 0 1 6.7 6.7"/></svg>',
    'bldg': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M2 21V9h5V5h6v4h4V2h5v19zM4 11v2h1v-2zm0 4v2h1v-2zm5-8v2h1V7zm0 4v2h1v-2zm0 4v2h1v-2zm2-8v2h1V7zm0 4v2h1v-2zm0 4v2h1v-2zm8-11v2h1V4zm0 4v2h1V8zm0 4v2h1v-2zm0 4v2h1v-2zm-3-4v2h1v-2zm0 4v2h1v-2z"/></svg>',
    'globe': '<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18M4.5 7.5h15M4.5 16.5h15"/></g></svg>',
}

HEAD = '\n    <div class="bar"></div><p class="a co">§CO§</p>'

# ---------- 1) الغلاف ----------
S1 = ('\n    <div class="a tri"></div>'
      '\n    <svg class="a cover-art" viewBox="0 0 1280 720" aria-hidden="true">'
      '<polygon points="470,0 510,0 757,247 743,262" fill="#000" opacity=".1" filter="url(#blur)"/>'
      '<polygon points="470,720 510,720 757,473 743,458" fill="#000" opacity=".1" filter="url(#blur)"/>'
      '<polygon points="757,252 1040,0 1280,0 875,358" fill="url(#gNavy)"/>'
      '<polygon points="757,468 875,362 1280,720 1040,720" fill="url(#gOrange)"/>'
      '<polygon points="753,255 874,360 753,465" fill="#E8A14E" stroke="#fff" stroke-width="2.5"/>'
      '</svg>'
      '\n    ' + LOGO % 'lg1' +
      '\n    ' + P(338, 1050, 0, 'LOGO', 'lgt') +
      '\n    ' + P(247, 41, 640, 'C_T', 'c-t', 'h1') +
      '\n    ' + P(440, 43, 0, 'C_S', 'c-s') +
      '\n    ' + P(554, 43, 260, 'C_BY', 'c-lb') + P(595, 42, 280, 'C_BYV', 'c-v') +
      '\n    ' + P(554, 343, 260, 'C_DT', 'c-lb') + P(595, 342, 280, 'C_DTV', 'c-v') + '\n  ')

# ---------- 2) جدول الأعمال ----------
rows2 = ''.join('\n    ' + P(304 + i * 75.5, 446, 50, 'AG_N%d' % (i + 1), 'ag-n')
                + P(299 + i * 75.5, 513, 420, 'AG_T%d' % (i + 1), 'ag-t')
                + P(298 + i * 75.5, 974, 290, 'AG_D', 'sm')
                + (BOX(358 + i * 75.5, 436, 809, 1, 'rule') if i < 4 else '') for i in range(5))
S2 = ('\n    <p class="a co" style="top:74px">§CO§</p>'
      '\n    ' + P(117, 35, 0, 'AG_TTL', 'ttl', 'h1') +
      '\n    <img class="a" src="' + A + 'agenda.jpg" alt="§AG_ALT§" style="top:0;inset-inline-start:421px;width:859px;height:266px;object-fit:cover">'
      '\n    ' + BOX(266, 0, 421, 454, 'navy') +
      '\n    ' + P(302, 37, 330, 'BODY', 'bd w') + rows2 + '\n  ')

# ---------- 3) نظرة عامة ----------
def bul(top, start, w, key, cls=''):
    return '<div class="a bl %s" style="top:%spx;inset-inline-start:%spx;width:%spx">%s<p>§%s§</p></div>' % (cls, top, start, w, ARR, key)


S3 = (HEAD + '\n    ' + P(116, 36, 0, 'OV_TTL', 'ttl', 'h1') +
      '\n    ' + P(198, 37, 680, 'BODY', 'bd') +
      '\n    ' + BOX(287, 0, 390, 433, 'navy') + BOX(287, 390, 388, 433, 'orange') +
      '\n    ' + P(345, 41, 330, 'OV_PN', 'cap-h') + BOX(377, 35, 333, 1, 'wline') +
      P(398, 41, 320, 'OV_PNV', 'pn-v') +
      bul(484, 46, 320, 'SM2', 'w o') + bul(560, 46, 320, 'SM2', 'w o') +
      '\n    ' + P(345, 416, 330, 'OV_PS', 'cap-h') + BOX(377, 410, 333, 1, 'wline') +
      '<div class="a sp" style="top:402px;inset-inline-start:419px;width:320px">' + ARR + '<h3>§HH§</h3><p>§SM2§</p></div>'
      '<div class="a sp" style="top:519px;inset-inline-start:419px;width:320px">' + ARR + '<h3>§HH§</h3><p>§SM2§</p></div>'
      '\n    ' + P(147, 848, 400, 'OV_WHY', 'why', 'h2') +
      '\n    ' + P(203, 850, 400, 'BODY2', 'bd') + BOX(285, 851, 379, 1, 'nline') +
      ''.join('\n    <div class="a num" style="top:%dpx;inset-inline-start:849px;width:400px"><span>%d</span><h3>§HH§</h3><p>§SM2§</p></div>' % (306 + i * 139, i + 1) for i in range(3))
      + '\n  ')

# ---------- 4) الخلفية والسياق ----------
S4 = (HEAD + '\n    ' + P(116, 36, 0, 'BG_TTL', 'ttl', 'h1') +
      '\n    ' + P(198, 37, 680, 'BODY', 'bd') +
      '\n    ' + BOX(294, 35, 14, 76, 'navy') + P(301, 79, 520, 'BG_ST', 'stmt') +
      ''.join('\n    ' + P(t, 77, 210, 'BG_K%d' % (i + 1), 'kpi-o') + P(t + 3, 293, 200, 'BG_KT', 'kt') for i, t in enumerate((399, 491, 584)))
      + BOX(473, 74, 468, 1, 'nline') + BOX(572, 74, 468, 1, 'nline') +
      '\n    ' + BOX(202, 723, 15, 454, 'steel') +
      ''.join('\n    <div class="a gcard" style="top:%dpx;inset-inline-start:738px"><h3>§HH§</h3><p>§SM2§</p></div>' % t for t in (202, 361, 520))
      + '\n  ')

# ---------- 5) الأهداف ومعايير النجاح ----------
def numitems(tops):
    return ''.join('\n    <div class="a num n2" style="top:%dpx;inset-inline-start:38px;width:380px"><span>%d</span><h3>§HH§</h3><p>§SM2§</p></div>' % (t, i + 1) for i, t in enumerate(tops))


circ = ''
for i, (cx, cy, r, c, top) in enumerate(((636, 290, 124, 'o', 152), (866, 290, 158, 'g', 113), (1092, 290, 124, 'n', 150))):
    circ += ('\n    <div class="a circ %s" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"><p>§OB_V%d§</p></div>' % (c, cy - r, cx - r, 2 * r, 2 * r, i + 1)
             + '<span class="a badge %s" style="top:%dpx;inset-inline-start:%dpx">%d</span>' % (c, top - 3, cx - 25, i + 1)
             + BOX(cy + r, cx - 0.5, 1, 498 - cy - r, 'stem') + BOX(494, cx - 4, 8, 8, 'dot')
             + '<div class="a ob" style="top:526px;inset-inline-start:%dpx"><h3>§HH§</h3><p>§OB_T§</p></div>' % (cx - 120))
S5 = (HEAD + '\n    ' + P(116, 36, 470, 'OB_TTL', 'ttl two', 'h1') +
      '\n    ' + P(263, 37, 430, 'BODY', 'bd') + numitems((382, 522)) + circ + '\n  ')

# ---------- 6) تحديد النطاق ----------
sc = ''
for t in (223, 370, 526):
    sc += ('\n    <div class="a sbox" style="top:%dpx;inset-inline-start:433px"><p>§SM2§</p></div>' % t
           + '<div class="a sbox out" style="top:%dpx;inset-inline-start:845px"><p>§SM2§</p></div>' % t
           + '<span class="a tab g" style="top:%dpx;inset-inline-start:462px;width:166px">§SC_IN§</span>' % (t - 19)
           + '<span class="a tab n" style="top:%dpx;inset-inline-start:877px;width:212px">§SC_OUT§</span>' % (t - 19))
S6 = (HEAD + '\n    ' + P(116, 36, 0, 'SC_TTL', 'ttl', 'h1') +
      '\n    ' + P(198, 37, 330, 'BODY', 'bd') + numitems((382, 522)) + sc + '\n  ')

# ---------- 7) أصحاب المصلحة ----------
def stake(top, start, cls):
    return ('<div class="a stk %s" style="top:%dpx;inset-inline-start:%dpx"><h3>§KS_H§</h3><p>§SM2§</p><i></i>%s%s</div>'
            % (cls, top, start, bul(0, 0, 330, 'KS_B', 'w'), bul(0, 0, 330, 'KS_B', 'w')))


S7 = ('\n    <div class="bar"></div>' + BOX(21, 819, 461, 315, 'orange') + '<p class="a co">§CO§</p>'
      '\n    ' + P(116, 36, 0, 'KS_TTL', 'ttl', 'h1') +
      '\n    ' + P(198, 37, 680, 'BODY', 'bd') +
      '\n    ' + BOX(337, 0, 400, 318, 'navy') + BOX(337, 400, 419, 318, 'navy2') +
      '\n    ' + stake(84, 869, '') + stake(382, 44, '') + stake(382, 456, '') +
      '\n    <div class="a kpi" style="top:384px;inset-inline-start:876px"><p class="kv">§KS_K1§<span class="dn" aria-label="§DOWN§">▼</span></p><i></i><p class="kl">§KS_KL§</p></div>'
      '\n    <div class="a kpi" style="top:513px;inset-inline-start:875px"><p class="kv">§KS_K2§<span class="dn" aria-label="§DOWN§">▼</span></p><i></i><p class="kl">§KS_KL§</p></div>'
      + '\n  ')

# ---------- 8) نهجنا ----------
cols8 = ''
for i, (x, c) in enumerate(((281, 'navy'), (591, 'orange'), (902, 'steel'))):
    cols8 += ('\n    <div class="a acol" style="top:205px;inset-inline-start:%dpx"></div>' % x
              + '<p class="a ahd %s" style="top:217px;inset-inline-start:%dpx">§HH§</p>' % (c, x + 9)
              + P(286, x + 12, 270, 'HP', 'ah')
              + P(347, x + 12, 270, 'SM2', 'sm')
              + P(433, x + 12, 270, 'SM2', 'sm')
              + P(538, x + 12, 270, 'SM2', 'sm'))
S8 = (HEAD + '\n    ' + P(116, 36, 0, 'AP_TTL', 'ttl', 'h1') +
      '\n    ' + BOX(407, 37, 1243, 1, 'lrule') + BOX(505, 37, 1243, 1, 'lrule') + cols8 +
      ''.join('\n    ' + P(t, 42, 220, 'AP_R', 'rl') for t in (312, 436, 541)) + '\n  ')

# ---------- 9) الجدول الزمني ----------
tl = ''
for i, x in enumerate((58, 303, 549, 795, 1041)):
    tl += ('\n    ' + BOX(374, x, 1, 281, 'vline') + BOX(343, x, 30, 30, 'sq')
           + '<div class="a tlc" style="top:398px;inset-inline-start:%dpx"><p class="yr">§TL_Y%d§</p><h3>§HP§</h3><p>§TL_T§</p></div>' % (x + 20, i + 1))
for i, x in enumerate((239, 672, 1006)):
    tl += ('\n    ' + BOX(215, x - 1, 2, 128, 'gstem') + '<span class="a ms" style="top:340px;inset-inline-start:%dpx">%s</span>' % (x - 20, STAR)
           + '<div class="a mst" style="top:211px;inset-inline-start:%dpx"><h3>§TL_M%d§</h3><p>§TL_MT§</p></div>' % (x + 21, i + 1))
S9 = (HEAD + '\n    ' + P(116, 36, 0, 'TL_TTL', 'ttl', 'h1') + '\n    ' + BOX(356, 0, 1280, 5, 'navy') + tl + '\n  ')

# ---------- 10) المخرجات ----------
trs = ''.join('<tr><td class="i">%d</td><td class="b">§DL_P%d§</td><td class="b">§DL_D%d§</td><td>§SM2§</td><td>§DL_C§</td><td>§DL_R§</td></tr>' % (i + 1, i + 1, i + 1) for i in range(5))
S10 = (HEAD + '\n    ' + P(116, 36, 0, 'DL_TTL', 'ttl', 'h1') +
       '\n    <table class="a dl" style="top:191px;inset-inline-start:35px"><colgroup><col style="width:53px"><col style="width:189px"><col style="width:189px"><col style="width:264px"><col style="width:295px"><col style="width:220px"></colgroup>'
       '<thead><tr><th colspan="2">§DL_H1§</th><th>§DL_H2§</th><th>§DL_H3§</th><th>§DL_H4§</th><th>§DL_H5§</th></tr></thead><tbody>' + trs + '</tbody></table>\n  ')

# ---------- 11) الموارد والمسؤوليات ----------
cards11 = ''
for x, c in ((35, 'n'), (443, 'o'), (858, 'g')):
    cards11 += ('\n    ' + BOX(241, x + 14, 355, 418, 'rsh ' + c) +
                '<div class="a rcard %s" style="top:223px;inset-inline-start:%dpx"><h3>§HP§</h3><p class="rt">§SM2§</p>%s%s</div>'
                % (c, x, bul(0, 0, 300, 'RS_B1', 'gr'), bul(0, 0, 300, 'RS_B2', 'gr'))
                + '<span class="a tab %s" style="top:204px;inset-inline-start:%dpx;width:167px">§RS_ROLE§</span>' % (c, x + 30))
S11 = HEAD + '\n    ' + P(116, 36, 0, 'RS_TTL', 'ttl', 'h1') + cards11 + '\n  '

# ---------- 12) المخاطر والافتراضات ----------
rk = ''
for i, t in enumerate((285, 399, 515)):
    rk += ('\n    <div class="a rkh" style="top:%dpx;inset-inline-start:120px"><p class="rn">%s</p><h3>§RK_H§</h3><p>§RK_T§</p></div>' % (t, '§RK_N%d§' % (i + 1))
           + bul(t + 20, 480, 330, 'RK_B1', 'pale') + bul(t + 60, 480, 330, 'RK_B2', 'pale')
           + bul(t + 20, 848, 330, 'RK_B1', 'gr') + bul(t + 60, 848, 330, 'RK_B2', 'gr'))
S12 = (HEAD + '\n    ' + P(116, 36, 0, 'RK_TTL', 'ttl', 'h1') +
       '\n    <div class="a rkshadow"></div>' +
       ''.join('<p class="a rkc %s" style="inset-inline-start:%dpx">§RK_C%d§</p>' % (c, x, i + 1) for i, (x, c) in enumerate(((111, 'navy'), (478, 'orange'), (845, 'green')))) +
       BOX(384, 112, 1054, 1, 'rule') + BOX(505, 112, 1054, 1, 'rule') + rk + '\n  ')

# ---------- 13) الوضع الحالي ----------
st = ''
for i, (pos, c) in enumerate(((861, 'o'), (974, 'g'), (927, 'g'), (950, 'g'), (822, 'n'))):
    t = 209 + i * 85.5
    st += ('\n    <div class="a sbar" style="top:%spx"><p>§ST_B§</p></div>' % t
           + '<div class="a trk" style="top:%spx"><i></i><i></i><i></i></div>' % (t + 29)
           + '<span class="a knob %s" style="top:%spx;inset-inline-start:%dpx"></span>' % (c, t + 21, pos - 17)
           + P(t + 21, 1035, 230, 'ST_D', 'sm'))
S13 = (HEAD + '\n    ' + P(116, 36, 0, 'ST_TTL', 'ttl', 'h1') +
       '\n    <div class="a info" style="top:222px;inset-inline-start:35px">'
       '<div class="r"><b>§ST_L1§</b><span>§ST_V1§</span></div>'
       '<div class="r sh"><b>§ST_L2§</b><span>§SM_BOTH§</span></div>'
       '<div class="r"><b>§ST_L3§</b><span class="og">§ST_V3§</span></div></div>'
       '\n    ' + P(465, 37, 460, 'BODY', 'bd') +
       '\n    ' + P(177, 780, 230, 'ST_H1', 'sth') + P(177, 1035, 230, 'ST_H2', 'sth') + st + '\n  ')

# ---------- 14) الخطوات التالية ----------
cards14 = ''
for i, x in enumerate((35, 449, 864)):
    cls = 'dk' if i == 0 else 'lt'
    cards14 += ('\n    <div class="a ns %s" style="inset-inline-start:%dpx"><span class="sq">%s</span><p class="nn">%02d</p><h3>§NS_H§</h3><p>§SM2§</p><div class="pb"><i></i></div></div>'
                % (cls, x, SEND, i + 1))
S14 = HEAD + '\n    ' + P(116, 36, 0, 'NS_TTL', 'ttl', 'h1') + cards14 + '\n  '

# ---------- 15) الختام ----------
ct = ''
for i, (t, ic) in enumerate(((183, 'mail'), (290, 'phone'), (409, 'bldg'), (526, 'globe'))):
    ct += ('\n    <span class="a ctile" style="top:%dpx">%s</span>' % (t, ICON[ic])
           + '<div class="a ctx" style="top:%dpx"><h3>§TY_C%d§</h3><p>§SM1§</p></div>' % (t + 13, i + 1))
S15 = ('\n    <p class="a co">§CO§</p>'
       '\n    ' + BOX(0, 640, 98, 720, 'steel') + BOX(0, 738, 542, 720, 'navy') +
       '\n    ' + P(116, 34, 600, 'TY_T', 'ty', 'h1') + P(184, 34, 600, 'TY_S', 'ty2', 'h2') +
       '\n    ' + P(288, 37, 460, 'BODY', 'bd') +
       '\n    ' + LOGO % 'lg15' + P(540, 143, 0, 'LOGO', 'lgt sm2') + ct + '\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15]

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="gNavy" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#46779A"/><stop offset=".35" stop-color="#2F5878"/><stop offset="1" stop-color="#1C3A52"/></linearGradient>'
               '<linearGradient id="gOrange" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C97B2A"/><stop offset=".3" stop-color="#D98B37"/><stop offset="1" stop-color="#E8A14E"/></linearGradient>'
               '<filter id="blur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter>'
               '</defs>')

STYLE = """  .a { position: absolute; margin: 0; }
  .bar { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 11px; background: linear-gradient(to right, var(--navy) 0 778px, var(--accent) 778px); }
  html[dir="rtl"] .bar { background: linear-gradient(to left, var(--navy) 0 778px, var(--accent) 778px); }
  .navy { background: var(--navy); } .navy2 { background: var(--navy-2); } .orange { background: var(--accent); } .steel { background: var(--steel); }
  .rule { background: var(--rule); } .lrule { background: #E3E7EB; } .nline { background: var(--navy); } .wline { background: rgb(255 255 255 / .85); }
  .co { top: 74px; inset-inline-start: 42px; font-size: 18px; letter-spacing: 3.3px; line-height: 1; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 20px; font-weight: 500; top: 70px; }
  .ttl { font-size: 45px; font-weight: 700; line-height: 1; letter-spacing: -0.3px; color: var(--navy); white-space: nowrap; }
  .ttl .lt { font-weight: 400; }
  .ttl.two { white-space: normal; line-height: 57px; top: 110px !important; }
  html[lang="ar"] .ttl { font-size: 46px; font-weight: 800; letter-spacing: 0; }
  .bd { font-size: 22px; line-height: 29px; color: var(--ink); }
  .sm, .bl p, .num p, .gcard p, .sp p, .ob p, .sbox p, .stk > p, .rcard p, .rkh p, .ns > p, .ctx p, .tlc p, .mst p { font-size: 17.3px; line-height: 23px; margin: 0; }
  .w { color: #fff; }
  html[lang="ar"] .bd { line-height: 34px; } html[lang="ar"] .sm, html[lang="ar"] :is(.bl, .num, .gcard, .sp, .ob, .sbox, .stk, .rcard, .rkh, .ns, .ctx, .tlc, .mst) p { line-height: 1.35; }
  h3 { margin: 0; }
  .ic { width: 20px; height: 20px; flex: none; }
  html[dir="rtl"] .arr, html[dir="rtl"] .send { transform: scaleX(-1); }
  /* 1 — الغلاف */
  .s1 .tri { top: 0; inset-inline-start: 0; width: 118px; height: 118px; background: var(--navy); clip-path: polygon(0 0, 100% 0, 0 100%); }
  html[dir="rtl"] .s1 .tri { clip-path: polygon(0 0, 100% 0, 100% 100%); }
  .cover-art { top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .cover-art { transform: scaleX(-1); }
  .logo { position: absolute; width: 58px; height: 64px; }
  .lg1 { top: 328px; inset-inline-start: 960px; } .lg15 { top: 526px; inset-inline-start: 53px; }
  .lgt { font-size: 17px; letter-spacing: 3px; line-height: 23px; color: var(--navy); white-space: nowrap; }
  .lgt.sm2 { font-size: 14.2px; line-height: 19px; color: var(--ink); }
  html[lang="ar"] .lgt { letter-spacing: 0; }
  .c-t { font-size: 67px; font-weight: 700; line-height: 86px; color: var(--accent); letter-spacing: -0.6px; }
  html[lang="ar"] .c-t { font-size: 78px; font-weight: 800; line-height: 92px; }
  .c-s { font-size: 28px; letter-spacing: 3.2px; line-height: 1; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .c-s { letter-spacing: 0; font-size: 34px; }
  .c-lb { font-size: 20px; font-weight: 700; line-height: 1; letter-spacing: .3px; color: var(--ink); }
  .c-v { font-size: 17.3px; line-height: 23px; color: var(--ink); }
  /* 2 — جدول الأعمال */
  .ag-n { font-size: 22px; line-height: 1; color: var(--accent); font-weight: 300; }
  .ag-t { font-size: 30px; line-height: 1.2; color: var(--navy); }
  /* 3 — نظرة عامة */
  .cap-h { font-size: 20px; font-weight: 700; line-height: 1; color: #fff; letter-spacing: .2px; }
  .pn-v { font-size: 20px; font-weight: 700; line-height: 25px; color: #fff; }
  .bl { display: flex; gap: 19px; align-items: flex-start; } .bl .ic { margin-top: 2px; } .bl.o .ic { color: var(--accent); }
  .bl.gr .ic { color: var(--green); } .bl.pale .ic { color: #D5DEE8; } .bl.w .ic { color: #fff; }
  .sp { display: grid; grid-template-columns: 20px 1fr; column-gap: 22px; color: #fff; }
  .sp h3 { font-size: 18px; font-weight: 700; line-height: 22px; } .sp p { grid-column: 2; margin-top: 15px !important; }
  .why { font-size: 35px; font-weight: 700; line-height: 1; color: var(--accent); }
  .num { display: grid; grid-template-columns: 43px 1fr; } .num span { grid-row: span 2; font-size: 42px; font-weight: 300; line-height: 1; color: var(--steel); }
  .num h3 { font-size: 23px; font-weight: 700; line-height: 1.2; color: var(--ink); } .num p { margin-top: 12px !important; color: var(--ink); }
  .num.n2 { grid-template-columns: 58px 1fr; }
  /* 4 — الخلفية */
  .stmt { font-size: 25.6px; font-weight: 700; line-height: 33px; color: var(--ink); }
  .kpi-o { font-size: 44.5px; font-weight: 300; line-height: 1; color: var(--accent); }
  .kt { font-size: 19.5px; line-height: 25px; color: var(--ink); }
  .gcard { width: 436px; height: 135px; padding: 30px 40px 0 83px; background: linear-gradient(to right, #ADCBE3 0, #C7DCEC 35%, #FFFFFF 100%); }
  html[dir="rtl"] .gcard { background: linear-gradient(to left, #ADCBE3 0, #C7DCEC 35%, #FFFFFF 100%); padding: 30px 83px 0 40px; }
  .gcard h3 { font-size: 23px; font-weight: 700; line-height: 1.2; color: var(--ink); } .gcard p { margin-top: 10px !important; }
  /* 5 — الأهداف */
  .circ { border-radius: 50%; display: grid; place-items: center; }
  .circ p { position: relative; z-index: 3; color: #fff; font-size: 58px; font-weight: 300; line-height: 1; }
  .circ sup { font-size: .5em; vertical-align: .8em; }
  .circ.o { background: rgb(232 161 78 / .68); } .circ.g { background: rgb(131 193 68 / .72); } .circ.n { background: rgb(35 72 101 / .7); }
  .badge { width: 50px; height: 50px; border-radius: 50%; border: 4px solid #fff; color: #fff; font-weight: 700; font-size: 20px; display: grid; place-items: center; z-index: 2; }
  .badge.o { background: var(--accent); } .badge.g { background: var(--green); } .badge.n { background: var(--navy); }
  .stem { background: var(--navy); } .dot { background: var(--navy); border-radius: 50%; }
  .ob { width: 240px; text-align: center; } .ob h3 { font-size: 23px; font-weight: 700; line-height: 1.2; color: var(--ink); } .ob p { margin-top: 10px !important; font-size: 18.3px; }
  /* 6 — النطاق */
  .sbox { width: 396px; height: 107px; border: 1px solid var(--navy); background: #fff; padding: 36px 34px 0; }
  .sbox.out { background: var(--pale); }
  .tab { height: 37px; color: #fff; font-size: 17px; letter-spacing: 4px; display: grid; place-items: center; line-height: 1; white-space: nowrap; }
  html[lang="ar"] .tab { letter-spacing: 0; font-size: 19px; font-weight: 500; }
  .tab.g { background: var(--green); } .tab.n { background: var(--navy); } .tab.o { background: var(--accent); }
  /* 7 — أصحاب المصلحة */
  .stk { width: 340px; color: #fff; } .stk h3 { font-size: 21px; font-weight: 700; line-height: 1.2; }
  .stk > p { margin-top: 15px !important; } .stk > i { display: block; width: 91px; height: 1px; background: #fff; margin: 20px 0 22px; }
  .stk .bl { position: static; margin-bottom: 32px; gap: 8px; } .stk .bl p { font-size: 14.7px; line-height: 21px; } .stk .bl .ic { width: 17px; height: 17px; margin-top: 2px; }
  .kpi .kv { font-size: 33px; font-weight: 700; line-height: 1; color: var(--navy); margin: 0; }
  .kpi .kv small { font-size: .7em; }
  .kpi .dn { color: #FF8184; font-size: 18px; margin-inline-start: 10px; vertical-align: .25em; }
  .kpi i { display: block; width: 68px; height: 3px; background: #436026; margin: 15px 0 13px; }
  .kpi .kl { font-size: 17.5px; line-height: 1.2; color: var(--ink); margin: 0; }
  /* 8 — النهج */
  .acol { width: 290px; height: 430px; border: 3px solid; border-bottom: 0; border-image: linear-gradient(to bottom, #E6A55A 0, #9CB9D4 20%, #C8D9E8 65%, rgb(255 255 255 / 0) 100%) 1; }
  .ahd { width: 270px; height: 36px; color: #fff; font-size: 20px; font-weight: 700; line-height: 36px; padding-inline-start: 8px; }
  .ah { font-size: 20px; font-weight: 700; line-height: 25px; color: var(--ink); }
  .rl { font-size: 20px; font-weight: 700; line-height: 25px; color: var(--ink); }
  /* 9 — الجدول الزمني */
  .vline { background: var(--navy); } .sq { border: 5px solid var(--navy); background: #fff; }
  .gstem { background: #7CC144; }
  .ms { width: 40px; height: 40px; border-radius: 50%; background: #8DBC54; border: 3px solid #1F3A4F; box-shadow: inset 0 0 0 3px #fff; color: #fff; display: grid; place-items: center; }
  .ms svg { width: 18px; height: 18px; }
  .tlc { width: 200px; } .tlc .yr { font-size: 23px; line-height: 1; color: var(--accent); }
  .tlc h3 { font-size: 20px; font-weight: 700; line-height: 25px; color: var(--ink); margin-top: 26px; } .tlc p:last-child { font-size: 15px; line-height: 19px; margin-top: 34px; width: 145px; }
  .mst { width: 160px; } .mst h3 { font-size: 18px; font-weight: 700; line-height: 1.2; color: #7CC144; } .mst p { font-size: 15px; line-height: 19px; margin-top: 7px; }
  /* 10 — المخرجات */
  .dl { width: 1210px; border-collapse: collapse; table-layout: fixed; }
  .dl th { background: var(--navy); color: #fff; font-size: 20px; font-weight: 700; height: 76px; text-align: start; padding: 0 10px; border-bottom: 1px solid #fff; }
  .dl td { height: 75.5px; font-size: 17.3px; line-height: 23px; color: var(--ink); padding: 0 10px; }
  .dl td.i { padding-inline-start: 10px; } .dl td.b { font-weight: 700; }
  .dl tbody tr:nth-child(even) td { background: var(--pale); }
  /* 11 — الموارد */
  .rsh.n { background: var(--navy); } .rsh.o { background: var(--accent); } .rsh.g { background: var(--green); }
  .rcard { width: 355px; height: 418px; background: #fff; border: 1px solid; padding: 54px 30px 0 35px; }
  .rcard.n { border-color: var(--navy); } .rcard.o { border-color: var(--accent); } .rcard.g { border-color: var(--green); }
  .rcard h3 { font-size: 26px; font-weight: 700; line-height: 32px; color: var(--ink); width: 200px; }
  .rcard .rt { font-size: 19.5px; line-height: 25px; margin-top: 18px; }
  .rcard .bl { position: static; margin-top: 44px; gap: 8px; } .rcard .bl + .bl { margin-top: 34px; } .rcard .bl .ic { width: 16px; height: 16px; margin-top: 3px; }
  /* 12 — المخاطر */
  .rkshadow { top: 250px; inset-inline-start: 35px; width: 1210px; height: 10px; background: radial-gradient(ellipse at 50% 0, rgb(0 0 0 / .4), rgb(0 0 0 / 0) 70%); }
  .rkc { top: 198px; width: 324px; height: 56px; color: #fff; font-size: 21px; font-weight: 700; display: grid; place-items: center; }
  .rkc.navy { background: var(--navy); } .rkc.orange { background: var(--accent); } .rkc.green { background: var(--green); }
  .rkh { width: 330px; } .rkh .rn { font-size: 25px; font-style: italic; color: var(--accent); font-weight: 300; line-height: 1; }
  .rkh h3 { font-size: 21px; font-weight: 700; color: var(--navy); line-height: 1.2; margin-top: 4px; } .rkh p:last-child { margin-top: 2px; }
  .s12 .bl { gap: 8px; } .s12 .bl .ic { width: 16px; height: 16px; margin-top: 3px; }
  /* 13 — الحالة */
  .info { width: 476px; } .info .r { display: grid; grid-template-columns: 181px 1fr; align-items: center; padding-inline-start: 10px; min-height: 55px; }
  .info .r.sh { background: var(--pale); min-height: 75px; border-top: 2px solid #A9BDD0; border-bottom: 2px solid #A9BDD0; }
  .info b { font-size: 20px; color: var(--navy); } .info span { font-size: 18px; line-height: 25px; color: var(--ink); } .info .og { color: var(--accent); font-weight: 700; }
  .sth { font-size: 18px; font-weight: 700; line-height: 1; color: var(--ink); }
  .sbar { inset-inline-start: 534px; width: 235px; height: 75px; background: linear-gradient(to right, var(--steel) 0 40px, var(--navy) 40px); padding: 14px 10px 0 65px; }
  html[dir="rtl"] .sbar { background: linear-gradient(to left, var(--steel) 0 40px, var(--navy) 40px); padding: 14px 65px 0 10px; }
  .sbar p { color: #fff; font-size: 17px; line-height: 23px; margin: 0; }
  .trk { inset-inline-start: 785px; width: 227px; height: 18px; background: linear-gradient(#B9C9D6, #B9C9D6) 0 9px / 100% 1px no-repeat; }
  .trk i { position: absolute; top: 0; width: 1px; height: 18px; background: #B9C9D6; } .trk i:nth-child(1) { inset-inline-start: 0; } .trk i:nth-child(2) { inset-inline-start: 112px; } .trk i:nth-child(3) { inset-inline-end: 0; }
  .knob { width: 34px; height: 34px; border-radius: 50%; border: 3px solid; background: #fff; }
  .knob::after { content: ""; position: absolute; inset: 5px; border-radius: 50%; background: currentColor; }
  .knob.o { color: var(--accent); } .knob.g { color: var(--green); } .knob.n { color: var(--navy); }
  /* 14 — الخطوات التالية */
  .ns { top: 198px; width: 356px; height: 442px; padding: 62px 30px 0 26px; }
  .ns.dk { background: var(--navy); color: #fff; } .ns.lt { background: var(--pale); color: var(--ink); }
  .ns .sq { position: absolute; top: 0; inset-inline-end: 0; width: 83px; height: 79px; background: var(--accent); display: grid; place-items: center; }
  .ns .send { width: 44px; height: 44px; } .ns.dk .send { color: var(--navy); } .ns.lt .send { color: #F6CA9A; }
  .ns .nn { font-size: 36px; font-weight: 300; line-height: 1; margin: 0 4px; } .ns.dk .nn { color: var(--accent); } .ns.lt .nn { color: var(--navy); }
  .ns h3 { font-size: 22.7px; font-weight: 700; line-height: 29px; margin-top: 46px; width: 220px; } .ns.lt h3 { color: var(--navy); }
  .ns > p:not(.nn) { font-size: 19.5px !important; line-height: 25px !important; margin-top: 30px !important; }
  .ns .pb { position: absolute; top: 352px; inset-inline-start: 23px; width: 290px; height: 23px; }
  .ns.dk .pb { background: var(--navy-2); } .ns.lt .pb { background: #BFCFDE; }
  .ns .pb i { position: absolute; inset-block: 0; inset-inline-start: 0; width: 60px; } .ns.dk .pb i { background: var(--accent); } .ns.lt .pb i { background: #90AECA; }
  /* 15 — الختام */
  .ty { font-size: 56px; font-weight: 700; line-height: 1; color: var(--navy); letter-spacing: -0.5px; }
  .ty2 { font-size: 55px; font-weight: 300; line-height: 1; color: var(--accent); }
  html[lang="ar"] .ty, html[lang="ar"] .ty2 { font-size: 62px; }
  .ctile { inset-inline-start: 655px; width: 83px; height: 62px; color: #fff; display: grid; place-items: center; background: linear-gradient(to right, rgb(255 255 255 / 0), rgb(35 72 101 / .55)); }
  html[dir="rtl"] .ctile { background: linear-gradient(to left, rgb(255 255 255 / 0), rgb(35 72 101 / .55)); }
  .ctile svg { width: 38px; height: 38px; }
  .ctx { inset-inline-start: 774px; width: 470px; color: #fff; } .ctx h3 { font-size: 21px; font-weight: 700; line-height: 1.2; } .ctx p { margin-top: 2px !important; }"""

BOTH = 'Insert your desired text here.<br>This is a sample text.'
BOTH_AR = 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.'
STR = {
    'en': {
        'CO': 'YOUR COMPANY NAME HERE', 'LOGO': 'YOUR COMPANY<br>LOGO HERE',
        'C_T': 'PROJECT<br>PRESENTATION', 'C_S': 'PRESENTATION TEMPLATE', 'C_BY': 'PRESENTED BY', 'C_BYV': 'You can add your name here.',
        'C_DT': 'DATE', 'C_DTV': 'Enter date here.',
        'BODY': 'Insert your desired text here. This is a sample text. A brief statement about your topic. This is a sample text.',
        'BODY2': 'Insert your desired text here.<br>This is a sample text.',
        'SM1': 'Insert your desired text here.', 'SM2': BOTH, 'SM_BOTH': BOTH, 'HH': 'Heading Here', 'HP': 'Heading<br>Placeholder', 'DOWN': 'Decrease',
        'AG_TTL': 'AGENDA <span class="lt">SLIDE</span>', 'AG_ALT': 'Two colleagues discussing a plan at a whiteboard',
        'AG_N1': '01', 'AG_N2': '02', 'AG_N3': '03', 'AG_N4': '04', 'AG_N5': '05',
        'AG_T1': 'Section Title 01', 'AG_T2': 'Section Title 02', 'AG_T3': 'Section Title 03', 'AG_T4': 'Section Title 04', 'AG_T5': 'Section Title 05',
        'AG_D': BOTH,
        'OV_TTL': 'PROJECT OVERVIEW', 'OV_PN': 'PROJECT NAME', 'OV_PNV': 'Insert your project name here.<br>This is a sample text.',
        'OV_PS': 'PROJECT SPONSOR/S', 'OV_WHY': 'WHY IT MATTERS',
        'BG_TTL': 'BACKGROUND &amp; CONTEXT <span class="lt">SLIDE</span>', 'BG_ST': 'Insert your heading statement here.<br>This is a sample text.',
        'BG_K1': '$525M', 'BG_K2': '100+', 'BG_K3': '4.2K+', 'BG_KT': 'Insert your desired<br>text here.',
        'OB_TTL': 'OBJECTIVES &amp;<br>SUCCESS CRITERIA', 'OB_V1': '$3.5<sup>B</sup>', 'OB_V2': '87<sup>%</sup>', 'OB_V3': '300<sup>+</sup>',
        'OB_T': 'Insert your desired<br>text here.',
        'SC_TTL': 'SCOPE DEFINITION', 'SC_IN': 'IN SCOPE', 'SC_OUT': 'OUT OF SCOPE',
        'KS_TTL': 'KEY STAKEHOLDERS', 'KS_H': 'Heading Placeholder', 'KS_B': 'Insert your desired text here.',
        'KS_K1': '45<small>%</small>', 'KS_K2': '$14<small>M</small>', 'KS_KL': 'Heading Title Placeholder',
        'AP_TTL': 'OUR APPROACH <span class="lt">SLIDE</span>', 'AP_R': 'Insert your<br>desired text here.',
        'TL_TTL': 'TIMELINE &amp; MILESTONES <span class="lt">SLIDE</span>',
        'TL_Y1': 'M1 YEAR', 'TL_Y2': 'M2 YEAR', 'TL_Y3': 'M3 YEAR', 'TL_Y4': 'M4 YEAR', 'TL_Y5': 'M5 YEAR',
        'TL_T': 'Insert your desired text here. This is a sample text.',
        'TL_M1': 'Milestone 1', 'TL_M2': 'Milestone 2', 'TL_M3': 'Milestone 3', 'TL_MT': 'Insert your desired<br>text here.',
        'DL_TTL': 'DELIVERABLES', 'DL_H1': 'Project Phase', 'DL_H2': 'Deliverable', 'DL_H3': 'Description', 'DL_H4': 'Criteria&nbsp; for Acceptance', 'DL_H5': 'Party Responsible',
        'DL_P1': 'Phase 1', 'DL_P2': 'Phase 2', 'DL_P3': 'Phase 3', 'DL_P4': 'Phase 4', 'DL_P5': 'Phase 5',
        'DL_D1': 'Deliverable 1', 'DL_D2': 'Deliverable 2', 'DL_D3': 'Deliverable 3', 'DL_D4': 'Deliverable 4', 'DL_D5': 'Deliverable 5',
        'DL_C': 'Insert your desired text here.', 'DL_R': 'Insert your text here.',
        'RS_TTL': 'RESOURCES &amp; RESPONSIBILITIES', 'RS_ROLE': 'ROLE HERE', 'RS_B1': 'Insert your desired text here.', 'RS_B2': 'This is a sample text.',
        'RK_TTL': 'RISKS &amp; ASSUMPTIONS <span class="lt">SLIDE</span>', 'RK_C1': 'Risk Category', 'RK_C2': 'Identified Risks', 'RK_C3': 'Mitigation Strategy',
        'RK_N1': '01', 'RK_N2': '02', 'RK_N3': '03', 'RK_H': 'Heading Title', 'RK_T': 'Insert your desired text here.', 'RK_B1': 'Insert your desired text here.', 'RK_B2': 'This is a sample text.',
        'ST_TTL': 'CURRENT STATUS <span class="lt">SLIDE</span>', 'ST_L1': 'Project Name:', 'ST_V1': 'Project Name Placeholder', 'ST_L2': 'Project PoC:',
        'ST_L3': 'Current Status:', 'ST_V3': 'Ongoing', 'ST_H1': 'EDIT HERE', 'ST_H2': 'DESCRIPTION', 'ST_B': 'Insert your<br>desired text here.',
        'ST_D': 'Insert your desired text here. A sample text here.',
        'NS_TTL': 'NEXT STEPS &amp; DECISIONS <span class="lt">SLIDE</span>', 'NS_H': 'Insert heading statement here.',
        'TY_T': 'THANK YOU', 'TY_S': 'Connect With Us',
        'TY_C1': 'Email Address', 'TY_C2': 'Contact Phone Number', 'TY_C3': 'Office Location', 'TY_C4': 'Company Website',
    },
    'ar': {
        'CO': 'اسم شركتك هنا', 'LOGO': 'ضع شعار<br>شركتك هنا',
        'C_T': 'عرض<br>المشروع', 'C_S': 'قالب عرض تقديمي', 'C_BY': 'مقدَّم من', 'C_BYV': 'يمكنك إضافة اسمك هنا.',
        'C_DT': 'التاريخ', 'C_DTV': 'أدخل التاريخ هنا.',
        'BODY': 'أدخل النص المطلوب هنا. هذا نص توضيحي. بيان موجز عن موضوعك. هذا نص توضيحي.',
        'BODY2': BOTH_AR, 'SM1': 'أدخل النص المطلوب هنا.', 'SM2': BOTH_AR, 'SM_BOTH': BOTH_AR, 'HH': 'عنوان هنا', 'HP': 'عنوان<br>نائب', 'DOWN': 'انخفاض',
        'AG_TTL': 'جدول الأعمال', 'AG_ALT': 'زميلان يناقشان خطة أمام لوح أبيض',
        'AG_N1': '01', 'AG_N2': '02', 'AG_N3': '03', 'AG_N4': '04', 'AG_N5': '05',
        'AG_T1': 'عنوان القسم 01', 'AG_T2': 'عنوان القسم 02', 'AG_T3': 'عنوان القسم 03', 'AG_T4': 'عنوان القسم 04', 'AG_T5': 'عنوان القسم 05',
        'AG_D': BOTH_AR,
        'OV_TTL': 'نظرة عامة على المشروع', 'OV_PN': 'اسم المشروع', 'OV_PNV': 'أدخل اسم مشروعك هنا.<br>هذا نص توضيحي.',
        'OV_PS': 'راعي المشروع / رعاته', 'OV_WHY': 'لماذا يهمّ؟',
        'BG_TTL': 'الخلفية والسياق', 'BG_ST': 'أدخل العبارة الرئيسية هنا.<br>هذا نص توضيحي.',
        'BG_K1': '<bdi dir="ltr">$525M</bdi>', 'BG_K2': '<bdi dir="ltr">100+</bdi>', 'BG_K3': '<bdi dir="ltr">4.2K+</bdi>', 'BG_KT': 'أدخل النص<br>المطلوب هنا.',
        'OB_TTL': 'الأهداف<br>ومعايير النجاح', 'OB_V1': '<bdi dir="ltr">$3.5<sup>B</sup></bdi>', 'OB_V2': '<bdi dir="ltr">87<sup>%</sup></bdi>',
        'OB_V3': '<bdi dir="ltr">300<sup>+</sup></bdi>', 'OB_T': 'أدخل النص<br>المطلوب هنا.',
        'SC_TTL': 'تحديد النطاق', 'SC_IN': 'ضمن النطاق', 'SC_OUT': 'خارج النطاق',
        'KS_TTL': 'أصحاب المصلحة الرئيسيون', 'KS_H': 'عنوان نائب', 'KS_B': 'أدخل النص المطلوب هنا.',
        'KS_K1': '<bdi dir="ltr">45<small>%</small></bdi>', 'KS_K2': '<bdi dir="ltr">$14<small>M</small></bdi>', 'KS_KL': 'عنوان المؤشر النائب',
        'AP_TTL': 'نهجنا', 'AP_R': 'أدخل النص<br>المطلوب هنا.',
        'TL_TTL': 'الجدول الزمني والمعالم',
        'TL_Y1': 'السنة 1', 'TL_Y2': 'السنة 2', 'TL_Y3': 'السنة 3', 'TL_Y4': 'السنة 4', 'TL_Y5': 'السنة 5',
        'TL_T': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'TL_M1': 'المَعلم 1', 'TL_M2': 'المَعلم 2', 'TL_M3': 'المَعلم 3', 'TL_MT': 'أدخل النص<br>المطلوب هنا.',
        'DL_TTL': 'المخرجات', 'DL_H1': 'مرحلة المشروع', 'DL_H2': 'المُخرَج', 'DL_H3': 'الوصف', 'DL_H4': 'معايير القبول', 'DL_H5': 'الجهة المسؤولة',
        'DL_P1': 'المرحلة 1', 'DL_P2': 'المرحلة 2', 'DL_P3': 'المرحلة 3', 'DL_P4': 'المرحلة 4', 'DL_P5': 'المرحلة 5',
        'DL_D1': 'المُخرَج 1', 'DL_D2': 'المُخرَج 2', 'DL_D3': 'المُخرَج 3', 'DL_D4': 'المُخرَج 4', 'DL_D5': 'المُخرَج 5',
        'DL_C': 'أدخل النص المطلوب هنا.', 'DL_R': 'أدخل نصك هنا.',
        'RS_TTL': 'الموارد والمسؤوليات', 'RS_ROLE': 'الدور هنا', 'RS_B1': 'أدخل النص المطلوب هنا.', 'RS_B2': 'هذا نص توضيحي.',
        'RK_TTL': 'المخاطر والافتراضات', 'RK_C1': 'فئة المخاطر', 'RK_C2': 'المخاطر المحددة', 'RK_C3': 'استراتيجية التخفيف',
        'RK_N1': '01', 'RK_N2': '02', 'RK_N3': '03', 'RK_H': 'عنوان رئيسي', 'RK_T': 'أدخل النص المطلوب هنا.', 'RK_B1': 'أدخل النص المطلوب هنا.', 'RK_B2': 'هذا نص توضيحي.',
        'ST_TTL': 'الوضع الحالي', 'ST_L1': 'اسم المشروع:', 'ST_V1': 'اسم المشروع النائب', 'ST_L2': 'مسؤول التواصل:',
        'ST_L3': 'الحالة الحالية:', 'ST_V3': 'قيد التنفيذ', 'ST_H1': 'عدّل هنا', 'ST_H2': 'الوصف', 'ST_B': 'أدخل النص<br>المطلوب هنا.',
        'ST_D': 'أدخل النص المطلوب هنا. نص توضيحي هنا.',
        'NS_TTL': 'الخطوات التالية والقرارات', 'NS_H': 'أدخل العبارة الرئيسية هنا.',
        'TY_T': 'شكرًا لكم', 'TY_S': 'تواصلوا معنا',
        'TY_C1': 'البريد الإلكتروني', 'TY_C2': 'رقم هاتف التواصل', 'TY_C3': 'موقع المكتب', 'TY_C4': 'الموقع الإلكتروني للشركة',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'projects', 'icon': '📋',
    'name': 'عرض المشروع', 'nameEn': 'Project Presentation',
    'description': '15 شريحة لعرض مشروع: الأعمال، النظرة العامة، الأهداف، النطاق، الجدول الزمني، المخرجات، المخاطر والحالة',
    'descriptionEn': '15 project slides: agenda, overview, objectives, scope, timeline, deliverables, risks and status',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'نظرة عامة على المشروع', 'titleEn': 'Project Overview'},
        {'title': 'الخلفية والسياق (مؤشرات)', 'titleEn': 'Background & Context (KPIs)', 'needsData': True},
        {'title': 'الأهداف ومعايير النجاح (أرقام)', 'titleEn': 'Objectives & Success Criteria (figures)', 'needsData': True},
        {'title': 'تحديد النطاق', 'titleEn': 'Scope Definition'},
        {'title': 'أصحاب المصلحة الرئيسيون (مؤشران)', 'titleEn': 'Key Stakeholders (two KPIs)', 'needsData': True},
        {'title': 'نهجنا', 'titleEn': 'Our Approach'},
        {'title': 'الجدول الزمني والمعالم', 'titleEn': 'Timeline & Milestones'},
        {'title': 'المخرجات (جدول)', 'titleEn': 'Deliverables (table)'},
        {'title': 'الموارد والمسؤوليات', 'titleEn': 'Resources & Responsibilities'},
        {'title': 'المخاطر والافتراضات', 'titleEn': 'Risks & Assumptions'},
        {'title': 'الوضع الحالي (مؤشرات التقدّم)', 'titleEn': 'Current Status (progress)', 'needsData': True},
        {'title': 'الخطوات التالية والقرارات', 'titleEn': 'Next Steps & Decisions'},
        {'title': 'الختام والتواصل', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والإحداثيات وغيّر النصوص والأرقام فقط؛ '
              'مؤشرات الشرائح (القيم في الدوائر والمؤشرات وصفوف الجدول) نصوص قابلة للتعديل، وموضع مؤشر الحالة في الشريحة 13 يُضبط بـ inset-inline-start داخل المسار.'),
}
