# -*- coding: utf-8 -*-
# نموذج «نانوتك — الملف التعريفي للشركة»: ثلاث عشرة شريحة بأسلوب السداسيات المتدرّجة (بنفسجي #5733C7، سماوي #5EC5E6، وردي #EC729B، أرجواني #7C2A8E).
# الأشكال الزخرفية مرسومة SVG بإحداثيات الأصل الإنجليزي داخل طبقة .full بحجم الإطار، وتنعكس كاملة في العربية بـ scaleX(-1)؛
# النصوص كلها HTML بخصائص منطقية فتنعكس تلقائيًا. الرسم البياني يُرسم بـ JS من كتلة chart-data.
KEY = 'sl-nanotech-company-profile'
TITLE = {'ar': 'نانوتك — الملف التعريفي للشركة', 'en': 'Nanotech Company Profile'}
COMMENT = ('نموذج «نانوتك — الملف التعريفي للشركة»: غلاف بشبكة سداسيات ونقاط ملوّنة، جدول المحتويات، من نحن (الرؤية والرسالة)، '
           'فرص تقنية النانو، التقنية والابتكار، المنتجات والتطبيقات، البحث والتطوير، الميزة التنافسية، فريق الخبراء، '
           'الشراكات الاستراتيجية، البيانات المالية والتوقعات (رسم أعمدة مكدّسة)، النمو والمحطات، وشكرًا وتواصل.')
VARS = ('--ink: #111111; --pur: #5733C7; --accent: #5733C7; --cyan: #5EC5E6; --pink: #EC729B; --plum: #7C2A8E; '
        '--lpur: #9984E1; --gray: #C8C8C8; --bg: #FFFFFF;')
A = '/templates/freeform/sl-nanotech-company-profile/assets/'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}


# ---------- أدوات النص ----------
def off(F, L):
    """إزاحة خط الأساس عن أعلى صندوق السطر لخط Open Sans (صعود 1.069 ونزول 0.293)."""
    return (L - 1.362 * F) / 2 + 1.069 * F


def T(tag, cls, x, base, F, L, tok, w=None, al='s', extra='', ltr=False):
    """نص بموضع مطلق محسوب من خط الأساس في الأصل.
    al: s = يبدأ عند x، c = متوسّط حول x (يلزم w)، e = ينتهي عند x."""
    top = round(base - off(F, L))
    st = 'top:%dpx;' % top
    if al == 'c':
        st += 'inset-inline-start:%dpx;width:%dpx;text-align:center;' % (round(x - w / 2), w)
    elif al == 'e':
        st += 'inset-inline-end:%dpx;text-align:end;' % (1280 - x) + ('width:%dpx;' % w if w else '')
    else:
        st += 'inset-inline-start:%dpx;' % x + ('width:%dpx;' % w if w else '')
    st += 'font-size:%gpx;line-height:%gpx;' % (F, L) + extra
    inner = '§%s§' % tok
    if ltr:
        inner = '<bdi dir="ltr">%s</bdi>' % inner  # الأرقام تبقى بترتيبها في العربية
    return '<%s class="t %s" style="%s">%s</%s>' % (tag, cls, st, inner, tag)


def KPI(cls, x, base, F, tok, al='s', w=None, color=''):
    """رقم كبير بعلامة علوية صغيرة (B أو % أو +)."""
    top = round(base - off(F, F * 1.2))
    st = 'top:%dpx;font-size:%gpx;line-height:%gpx;' % (top, F, F * 1.2)
    if al == 'e':
        st += 'inset-inline-end:%dpx;text-align:end;' % (1280 - x)
    else:
        st += 'inset-inline-start:%dpx;' % x
    return '<p class="t kpi %s" style="%s"><bdi dir="ltr">§%s§<sup>§%sS§</sup></bdi></p>' % (cls, st, tok, tok)


def BOX(cls, x, y, w, h, extra=''):
    return '<div class="%s" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;%s"></div>' % (cls, y, x, w, h, extra)


# ---------- أدوات الأشكال ----------
def rpath(pts, d):
    """مضلّع بزوايا مدوّرة: لكل رأس منحنى تربيعي من نقطة على الضلع السابق إلى نقطة على اللاحق."""
    n = len(pts)

    def tw(a, b, dd):
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = (dx * dx + dy * dy) ** .5
        return (a[0] + dx * dd / L, a[1] + dy * dd / L)
    segs = []
    for i in range(n):
        V = pts[i]
        segs.append((tw(V, pts[i - 1], d), V, tw(V, pts[(i + 1) % n], d)))
    s = 'M%.1f,%.1f' % segs[0][0]
    for i, (a, v, b) in enumerate(segs):
        if i:
            s += ' L%.1f,%.1f' % a
        s += ' Q%.1f,%.1f %.1f,%.1f' % (v[0], v[1], b[0], b[1])
    return s + ' Z'


def hexP(cx, cy, R, d):
    """سداسي برأس علوي (ضلعان رأسيان) نصف قطره R."""
    w = 3 ** .5 * R / 2
    return rpath([(cx, cy - R), (cx + w, cy - R / 2), (cx + w, cy + R / 2), (cx, cy + R), (cx - w, cy + R / 2), (cx - w, cy - R / 2)], d)


def hexF(cx, cy, w, h, d):
    """سداسي مسطّح القمة (رأسان يمينًا ويسارًا) بعرض w وارتفاع h."""
    return rpath([(cx - w / 2, cy), (cx - w / 4, cy - h / 2), (cx + w / 4, cy - h / 2), (cx + w / 2, cy), (cx + w / 4, cy + h / 2), (cx - w / 4, cy + h / 2)], d)


def P(d, attrs):
    return '<path d="%s" %s/>' % (d, attrs)


def OUT(cx, cy, R, grad='gCL', sw=3.5, d=None):
    """سداسي مفرّغ بحدّ متدرّج."""
    return P(hexP(cx, cy, R, d or R * .2), 'fill="none" stroke="url(#%s)" stroke-width="%g" stroke-linejoin="round"' % (grad, sw))


def SOLID(cx, cy, R, grad, d=None, ring=0):
    """سداسي مملوء بتدرّج؛ ring = عرض الفجوة البيضاء حوله (تقطع ما تحته)."""
    a = 'fill="url(#%s)"' % grad
    if ring:
        a += ' stroke="#fff" stroke-width="%d" stroke-linejoin="round" paint-order="stroke"' % (2 * ring)
    return P(hexP(cx, cy, R, d or R * .24), a)


def full(inner):
    return '<svg class="full" viewBox="0 0 1280 720" aria-hidden="true">' + inner + '</svg>'


def clusterBL(dx=0, dy=0):
    """مجموعة السداسيات أسفل اليسار (الشرائح 3 و4 و9)."""
    return (SOLID(72 + dx, 666 + dy, 230, 'gBigBL', d=55)
            + SOLID(262 + dx, 497 + dy, 101, 'gPurCy', ring=18)
            + OUT(419 + dx, 517 + dy, 56.6) + OUT(361 + dx, 636 + dy, 75.6))


def clusterTR():
    """مجموعة السداسيات أعلى اليمين (الشرائح 5 و6 و10)."""
    return (SOLID(1262, -11, 229, 'gBigTR', d=55)
            + SOLID(1067, 135, 100, 'gCyPur', ring=18)
            + OUT(968, -3, 75, 'gLC') + OUT(911, 117, 56, 'gLC'))


def lines3(dx=0, dy=0):
    """الخطوط القطرية الثلاثة (الغلاف والختام)."""
    L = [(722, 412, 885, 321, '#5733C7', 3), (705, 445, 867, 352, '#5EC5E6', 7), (692, 473, 853, 383, '#5733C7', 3)]
    return ''.join('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="%d" stroke-linecap="round"/>' % (a + dx, b + dy, c + dx, e + dy, col, w) for a, b, c, e, col, w in L)


# ---------- الأيقونات ----------
I = {
    'bin': ('<g fill="none" stroke="currentColor" stroke-width="1.9"><path d="M5 3.2v7M15 3.2v7M9.3 13.8v7M19.3 13.8v7"/>'
            '<rect x="8" y="3.2" width="3.6" height="7" rx="1.6"/><rect x="18" y="3.2" width="3.6" height="7" rx="1.6"/>'
            '<rect x="2.6" y="13.8" width="3.6" height="7" rx="1.6"/><rect x="12.6" y="13.8" width="3.6" height="7" rx="1.6"/></g>'),
    'bottle': ('<rect x="7" y="1.5" width="9" height="3.6" rx=".8"/><path d="M6.5 6.2h10a1 1 0 0 1 1 1V20a2 2 0 0 1-2 2h-8a2 2 0 0 1-2-2V7.2a1 1 0 0 1 1-1z"/>'
               '<rect x="6.5" y="10" width="6" height="2" fill="#fff"/><rect x="6.5" y="13.6" width="6" height="2" fill="#fff"/>'
               '<rect x="13.2" y="17.2" width="9.6" height="5" rx="2.5" fill="#fff"/><rect x="14.2" y="18.2" width="7.6" height="3" rx="1.5"/><path d="M18 18.2v3" stroke="#fff" stroke-width=".9"/>'),
    'battery': ('<rect x="2" y="6.5" width="17.5" height="11" rx="2" fill="none" stroke="currentColor" stroke-width="1.9"/><rect x="20" y="9.8" width="2.4" height="4.4" rx=".8"/>'
                '<path d="M11.8 7.5L7.8 12.6h3.4l-1.4 4 4.4-5.4h-3.4z"/>'),
    'atom': ('<g fill="none" stroke="currentColor" stroke-width="1.4"><ellipse cx="12" cy="12" rx="10" ry="4"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(60 12 12)"/>'
             '<ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(120 12 12)"/></g><circle cx="12" cy="12" r="1.9"/>'),
    'robot': ('<path d="M4 18.5h9.5V22H4z"/><path d="M6.2 13.5h5v5h-5z"/><circle cx="8.7" cy="12.3" r="2.2"/>'
              '<path d="M8.7 12.3L14.6 5.6" stroke="currentColor" stroke-width="2.6" fill="none" stroke-linecap="round"/><circle cx="15" cy="5.2" r="2"/>'
              '<path d="M15 5.2l4.3 3.2" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"/>'
              '<path d="M18.6 8.6l2.8.2-.2 2.8M19.6 8l1.8-1.9" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linecap="round"/>'),
    'search': ('<g fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="10" cy="10" r="7.5"/>'
               '<path d="M15.5 15.5l6 6"/><path d="M4.8 10.5h2.6l1.4-3 2.2 6 1.6-3.6h2.6"/></g>'),
    'gem': ('<g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M6.5 3.5h11l4 5.5-9.5 12-9.5-12z"/>'
            '<path d="M2.5 9h19M9.5 3.5L8 9l4 12 4-12-1.5-5.5M8 9l2.5-5.5M16 9l-2.5-5.5"/></g>'),
    'star': '<path d="M12 2.6l2.8 6 6.6.7-4.9 4.5 1.4 6.5L12 17l-5.9 3.3 1.4-6.5-4.9-4.5 6.6-.7z"/>',
    'mail': ('<g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M2.5 10l9.5-7 9.5 7v11h-19z"/>'
             '<path d="M2.5 10l9.5 7 9.5-7"/><path d="M6 12.6V5.5h12v7.1"/><path d="M9 8h6M9 10.6h6"/></g>'),
    'phone': ('<path d="M6.3 3.2c.6-.3 1.3-.1 1.6.5l1.7 3.3c.3.6.2 1.2-.3 1.6l-1.5 1.2c.9 2.3 2.6 4.1 4.9 5.2l1.3-1.5c.4-.5 1.1-.6 1.6-.3l3.2 1.8c.6.3.8 1 .5 1.6l-.9 1.9c-.4.8-1.3 1.3-2.2 1.2C9.6 19.1 4.5 14 3.9 7.4c-.1-.9.4-1.8 1.2-2.2z"/>'
              '<g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M13.5 6.5a4 4 0 0 1 4 4"/><path d="M13.8 3a7.5 7.5 0 0 1 7.2 7.2"/><path d="M13.3 9.6a1.2 1.2 0 0 1 1.1 1.1"/></g>'),
    'globe': '<g fill="none" stroke="currentColor" stroke-width="1.7"><circle cx="12" cy="12" r="9.3"/><ellipse cx="12" cy="12" rx="4" ry="9.3"/><path d="M2.7 12h18.6M12 2.7v18.6"/></g>',
}


def icon(name, cls, x, y, s, color=''):
    """أيقونة SVG بموضع مطلق (x,y أعلى البداية) وحجم s."""
    return ('<svg class="ico %s" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;%s">%s</svg>'
            % (cls, y, x, s, s, ('color:%s;' % color) if color else '', I[name]))


def logo(x, y, color, gap):
    """شعار عام محايد: مربع مستدير مائل كحلقة مفتوحة الزاويتين."""
    return ('<svg class="logo" viewBox="0 0 60 64" aria-hidden="true" style="top:%dpx;inset-inline-start:%dpx;color:%s">'
            '<path fill-rule="evenodd" fill="currentColor" d="M9 8.5Q31 -1 54 7.5Q61 33 54.5 56Q32 65 7.5 57.5Q-1 33 9 8.5Z M17.5 19Q32 13.5 45.5 18.5Q50 33 45.5 45.5Q32 50.5 17.5 46Q13 32.5 17.5 19Z"/>'
            '<path d="M3 21L20 14M41 50L58 43" stroke="%s" stroke-width="4"/></svg>' % (y, x, color, gap))


def G(gid, x1, y1, x2, y2, stops):
    return ('<linearGradient id="%s" x1="%g" y1="%g" x2="%g" y2="%g">' % (gid, x1, y1, x2, y2)
            + ''.join('<stop offset="%g" stop-color="%s"%s/>' % (o, c, (' stop-opacity="%g"' % op) if op is not None else '') for o, c, op in [(s + (None,))[:3] for s in stops])
            + '</linearGradient>')


GLOBAL_DEFS = ('<defs>'
    + G('gCL', 0, 0, 0, 1, [(0, '#62C1E3'), (1, '#C4B8EB')])            # حدّ: سماوي أعلى ← لافندر أسفل
    + G('gLC', 0, 0, 0, 1, [(0, '#C9BEEC'), (1, '#62BEE0')])            # حدّ: لافندر أعلى ← سماوي أسفل
    + G('gHexDn', 0, 0, 0, 1, [(0, '#ECE9F8'), (1, '#B4A6E5')])         # شبكة الغلاف: فاتح أعلى ← أغمق أسفل
    + G('gHexUp', 0, 0, 0, 1, [(0, '#B4A6E5'), (1, '#ECE9F8')])
    + G('gHexUR', 1, 0, 0, 1, [(0, '#ECE9F8'), (1, '#B4A6E5')])
    + G('gBigTL', 0, 1, 1, 0, [(0, '#5EC5E6'), (.5, '#5CB3E2'), (1, '#5636C8')])   # الشريحة 2: سماوي أسفل اليسار ← بنفسجي أعلى اليمين
    + G('gCyPur', 0, 0, 1, 1, [(0, '#5EC5E6'), (.45, '#5BA8DF'), (1, '#5733C7')])  # سماوي أعلى اليسار ← بنفسجي أسفل اليمين
    + G('gPurCy', 0, 0, 1, 1, [(0, '#5733C7'), (.55, '#5BA8DF'), (1, '#5EC5E6')])  # بنفسجي أعلى اليسار ← سماوي أسفل اليمين
    + G('gCyPurU', 0, 1, 1, 0, [(0, '#5EC5E6'), (.45, '#5BA8DF'), (1, '#5733C7')]) # سماوي أسفل اليسار ← بنفسجي أعلى اليمين
    + G('gBigBL', 1, 0, 0, 1, [(0, '#5EC5E6'), (.5, '#5CB5E2'), (1, '#5A6CD0')])   # سماوي أعلى اليمين ← أزرق أسفل اليسار
    + G('gBigBR', 0, 0, 1, 1, [(0, '#5EC5E6'), (.5, '#5CB5E2'), (1, '#5A6CD0')])   # سماوي أعلى اليسار ← أزرق أسفل اليمين
    + G('gBigTR', 0, 1, 1, 0, [(0, '#5EC5E6'), (.55, '#5CB6E2'), (1, '#5A8AD6')])
    + G('gVis', 0, 0, 0, 1, [(0, '#E4749A'), (.5, '#C8A2DC'), (1, '#CEC5EC')])
    + G('gMis', 0, 0, 1, 1, [(.1, '#5EC5E6'), (.3, '#E4749A'), (.7, '#EC8DB0'), (1, '#F6DCE7')])
    + G('gChev', .7, 0, .3, 1, [(0, '#5733C7'), (.45, '#5A6ED1'), (1, '#5EC5E6')])
    + G('gH7', 0, 0, 1, 0, [(0, '#CCC0EB'), (1, '#5EC5E6')])
    + G('gH7f', 0, 1, 1, 0, [(0, '#69BEE7'), (1, '#B5A2E7')])
    + G('gCA', 0, 0, 1, 1, [(0, '#5EC5E6'), (.5, '#5B95DA'), (1, '#5638C8')])
    + G('gTY', 1, 0, 0, 1, [(0, '#5EC5E6'), (.5, '#6C6CB5'), (1, '#7C2A8E')])
    + G('gTR13', 0, 1, 1, 0, [(0, '#5733C7'), (1, '#5BA6DD')])
    + G('gLine13', 0, 0, 0, 1, [(0, '#5EC5E6'), (1, '#8AB4E6')])
    + G('gBand1', 0, 0, 1, 0, [(0, '#DBD4F2'), (.6, '#F1EFFB'), (1, '#FFFFFF', 0)])
    + G('gBand2', 0, 0, 1, 0, [(0, '#BFE6F3'), (.6, '#EAF7FB'), (1, '#FFFFFF', 0)])
    + G('gBand3', 0, 0, 1, 0, [(0, '#DCAEE5'), (.55, '#F3E3F5'), (1, '#FFFFFF', 0)])
    + '<radialGradient id="gSph" cx=".42" cy=".4" r=".62"><stop offset="0" stop-color="#F6FCFE"/><stop offset=".6" stop-color="#E7F2FB"/><stop offset="1" stop-color="#D2D8F4"/></radialGradient>'
    + '<filter id="fSh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="-3" dy="7" stdDeviation="7" flood-color="#2A1460" flood-opacity=".28"/></filter>'
    + '</defs>')


# ---------- الشرائح ----------
S = []

# 1) الغلاف
S.append(full(
    '<path d="M0,470 Q55,449 110,451 C230,460 400,540 503,720 L0,720 Z" fill="#5733C7"/>'
    + OUT(894, 54, 110.3, 'gHexDn', 4, 22) + OUT(788, 241, 110.3, 'gHexUp', 4, 22) + OUT(1000, 241, 110.3, 'gHexDn', 4, 22)
    + OUT(1107, 425, 110.3, 'gHexUR', 4, 22) + OUT(894, 519, 110.3, 'gHexUp', 4, 22)
    + lines3()
    + ''.join('<circle cx="%d" cy="%d" r="29" fill="%s" stroke="#fff" stroke-width="10" paint-order="stroke"/>' % c
              for c in [(987, 60, '#F7AE2D'), (704, 188, '#EC729B'), (1010, 352, '#5EC5E6'), (1157, 507, '#5733C7')]))
    + T('h1', 'c1a', 97, 272, 88, 96, 'C1A')
    + T('p', 'c1b', 97, 343, 52, 60, 'C1B')
    + T('p', 'c1c', 97, 410, 30, 38, 'C1C')
    + logo(96, 589, '#fff', '#5733C7')
    + T('p', 'lgt w', 186, 619, 14.5, 19.5, 'LOGO'))

HEAD = (T('p', 'lab', 111, 125, 14.5, 20, 'CO'))


def title(tok, cls='', w=560):
    return T('h1', 'ttl ' + cls, 111, 185, 45.5, 57, tok, w=w)


# 2) جدول المحتويات
items2 = ''
for i, x in enumerate([118, 301, 484, 667, 850, 1033]):
    items2 += ('<div class="num2" style="inset-inline-start:%dpx"><bdi>%d</bdi></div>' % ([118, 297, 476, 664, 847, 1025][i], i + 1)
               + T('h2', 'hd', x, 540, 18, 24, 'HH')
               + T('p', 'bd', x, 579, 17.5, 23, 'IT2', w=150))
S.append(full(SOLID(1063, 137, 229, 'gBigTL', d=55) + SOLID(873, 303, 100, 'gCyPur', ring=18)
              + OUT(775, 168, 74.5, 'gLC') + OUT(717, 287, 55.4, 'gLC'))
         + HEAD + title('T2') + T('p', 'bdy', 115, 258.5, 22.5, 29.5, 'B3L', w=410)
         + BOX('rule2', 0, 472, 1280, 2) + items2)

# 3) من نحن
S.append(full(clusterBL()
              + P(hexP(700, 241, 158.2, 30), 'fill="none" stroke="url(#gVis)" stroke-width="4.5"')
              + P(hexP(1031, 311, 158.8, 30), 'fill="none" stroke="url(#gMis)" stroke-width="4.5"')
              + '<line x1="583" y1="330" x2="583" y2="511" stroke="#8E7BDA" stroke-width="2.4"/>'
              + '<line x1="918" y1="400" x2="918" y2="583" stroke="#E68AAD" stroke-width="2.4"/>'
              + ''.join('<circle cx="%d" cy="%d" r="9.5" fill="%s"/>' % c for c in [(583, 421, '#5733C7'), (583, 511, '#5733C7'), (918, 493, '#EC729B'), (918, 583, '#EC729B')]))
         + HEAD + title('T3') + T('p', 'bdy', 115, 239, 22.5, 29.5, 'B3L', w=330)
         + '<p class="t vm" style="top:%dpx;inset-inline-start:594px;font-size:37px;line-height:46px">§VA§ <b class="pur">§VB§</b></p>' % round(253 - off(37, 46))
         + '<p class="t vm" style="top:%dpx;inset-inline-start:921px;font-size:37px;line-height:46px">§MA§ <b class="pnk">§MB§</b></p>' % round(322 - off(37, 46))
         + T('p', 'bd', 618, 431, 17.5, 23, 'IT2S', w=215) + T('p', 'bd', 618, 509, 17.5, 23, 'IT2S', w=215)
         + T('p', 'bd', 945, 503, 17.5, 23, 'IT2S', w=215) + T('p', 'bd', 945, 581, 17.5, 23, 'IT2S', w=215))

# 4) فرص تقنية النانو — أشكال «>» و«<» بشريط متدرّج
CHEV = ('M0,0 L92,0 Q104,0 111,10 L166,88 Q171,98 166,108 L111,186 Q104,196 92,196 L0,196 Z '
        'M0,186 L82,186 Q90,186 94,178 L128,106 Q131,98 128,90 L94,18 Q90,10 82,10 L0,10 Z')


def chev(x, y, flip=False):
    tr = 'translate(%d %d)' % (x, y) + (' translate(171 0) scale(-1 1)' if flip else '')
    return '<path d="%s" fill="url(#gChev)" fill-rule="evenodd" transform="%s"/>' % (CHEV, tr)


S.append(full(clusterBL(38, 92)
              + '<g fill="none" stroke="#CDC3EC" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
              + '<path d="M897,122 L962,122 Q975,122 982,133 L1027,212" opacity=".55"/>'
              + '<path d="M833,273 L860,307 Q867,317 879,318"/>'
              + '<path d="M896,428 L930,428 Q938,428 943,436 L951,451" opacity=".6"/>'
              + '<path d="M765,519 L765,540 Q765,548 769,555 L803,612 Q810,625 824,625 L913,625"/></g>'
              + chev(752, 77) + chev(878, 214, True) + chev(726, 323) + chev(876, 446, True))
         + HEAD + title('T4') + T('p', 'bdy', 115, 297, 22.5, 29.5, 'B2L', w=330)
         + KPI('pur', 119, 425, 42, 'K1') + KPI('pur', 375, 425, 42, 'K2')
         + T('p', 'bd', 118, 462, 17.5, 23, 'IT2', w=175) + T('p', 'bd', 374, 462, 17.5, 23, 'IT2', w=175)
         + T('h2', 'hd', 828, 151, 18, 24, 'HH', al='e') + T('p', 'bd', 828, 190, 17.5, 23, 'IT2', w=175, al='e')
         + T('h2', 'hd', 973, 285, 18, 24, 'HH') + T('p', 'bd', 973, 324, 17.5, 23, 'IT2', w=175)
         + T('h2', 'hd', 798, 395, 18, 24, 'HH', al='e') + T('p', 'bd', 798, 434, 17.5, 23, 'IT2', w=175, al='e')
         + T('h2', 'hd', 973, 530, 18, 24, 'HH') + T('p', 'bd', 973, 569, 17.5, 23, 'IT2', w=175))

# 5) التقنية والابتكار
hx5 = [(262, 454, 250), (513, 448, 514), (765, 440, 767), (1018, 432, 1024)]
S.append(full(clusterTR() + ''.join(P(hexP(cx, cy, 174.4, 34), 'fill="none" stroke="url(#gCL)" stroke-width="4.5"') for cx, cy, _ in hx5))
         + HEAD + T('h1', 'ttl', 111, 185, 45.5, 57, 'T5A', w=560) + T('p', 'ttl2', 111, 242, 45.5, 57, 'T5B', w=560)
         + ''.join(T('h2', 'hd', tx, 430, 20, 26, 'HH', w=200, al='c') + T('p', 'bd', tx, 470, 17.5, 23, 'IT2', w=175, al='c') for _, _, tx in hx5))

# 6) المنتجات والتطبيقات — كرات بحلقة منقّطة
C6 = [(211, 406, 'bin', 370, 426, 562), (522, 486, 'bottle', 455, 511, 633), (764, 258, 'battery', 229, 286, 420), (1033, 413, 'atom', 379, 428, 565)]
conn6 = ''.join('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#D3DAF5" stroke-opacity=".7" stroke-width="36"/>' % (C6[i][0], C6[i][1], C6[i + 1][0], C6[i + 1][1]) for i in range(3))
sph6 = ''.join('<circle cx="%d" cy="%d" r="101" fill="url(#gSph)"/><circle cx="%d" cy="%d" r="119" fill="none" stroke="#5EC5E6" stroke-width="3.6" stroke-linecap="round" stroke-dasharray="0 9.35"/>' % (cx, cy, cx, cy) for cx, cy, *_ in C6)
S.append(full(clusterTR() + conn6 + sph6)
         + HEAD + title('T6')
         + ''.join(icon(ic, 'pur', cx - 18, iy - 18, 36) + T('h2', 'hd', cx, hb, 20, 26, 'HH', w=200, al='c') + T('p', 'bd', cx, bb, 17.5, 23, 'IT2', w=175, al='c')
                   for cx, cy, ic, iy, hb, bb in C6))

# 7) البحث والتطوير — سداسيات مسطّحة القمة
S.append(full(P(hexF(316, 526, 336, 300, 30), 'fill="none" stroke="url(#gH7)" stroke-width="4.5"')
              + P(hexF(930, 185, 336, 304, 30), 'fill="none" stroke="url(#gH7)" stroke-width="4.5"')
              + P(hexF(928, 545, 337, 306, 30), 'fill="none" stroke="url(#gH7)" stroke-width="4.5"')
              + P(hexF(627, 367, 337, 306, 30), 'fill="url(#gH7f)" stroke="url(#gH7)" stroke-width="4.5"'))
         + HEAD + title('T7') + T('p', 'bdy', 115, 297, 22.5, 29.5, 'B2L', w=330)
         + T('h2', 'hd', 309, 498, 23, 28, 'HH', w=260, al='c') + T('p', 'bd', 309, 549, 17.5, 23, 'IT2L', w=255, al='c')
         + T('h2', 'hd w', 625, 346, 23, 28, 'HH', w=260, al='c') + T('p', 'bd w9', 625, 397, 17.5, 23, 'IT2L', w=255, al='c')
         + T('h2', 'hd', 923, 176, 23, 28, 'HH', w=260, al='c') + T('p', 'bd', 923, 226, 17.5, 23, 'IT2L', w=255, al='c')
         + T('h2', 'hd', 929, 517, 23, 28, 'HH', w=260, al='c') + T('p', 'bd', 929, 568, 17.5, 23, 'IT2L', w=255, al='c')
         + BOX('bar7 bp', 1074, 290, 104, 4) + KPI('pur', 1071, 349, 42, 'K3') + T('p', 'bd', 1070, 385, 17.5, 23, 'IT2', w=150)
         + BOX('bar7 bc', 605, 544, 104, 4) + KPI('cy', 709, 603, 42, 'K2', al='e') + T('p', 'bd', 710, 640, 17.5, 23, 'IT2', w=175, al='e'))

# 8) الميزة التنافسية
B8 = [(657, 139, '#7C2A8E', 'robot', 742, 149), (612, 359, '#EC729B', 'search', 700, 371), (369, 520, '#5EC5E6', 'gem', 444, 535)]
S.append(full(SOLID(290, 121, 425, 'gCA', d=90)
              + OUT(61, 632, 166, 'gCL', 3.5, 40)
              + SOLID(1214, 702, 230, 'gBigBR', d=55) + SOLID(1025, 538, 100, 'gCyPurU', ring=18)
              + OUT(868, 558, 56) + OUT(927, 679, 75.5)
              + ''.join(P(hexP(cx, cy, 57.7, 14), 'fill="%s" stroke="#fff" stroke-width="6" stroke-linejoin="round"' % col) for cx, cy, col, *_ in B8))
         + T('p', 'lab w', 111, 125, 14.5, 20, 'CO') + T('h1', 'ttl w', 111, 185, 45.5, 57, 'T8', w=470)
         + T('p', 'bdy w', 115, 312, 22.5, 29.5, 'B3L', w=330)
         + ''.join(icon(ic, 'w', cx - 21, cy - 21, 42) + T('h2', 'hd', tx, hb, 23, 28, 'HH') + T('p', 'bd', tx, hb + 52, 17.5, 23, 'IT2L', w=255)
                   for cx, cy, col, ic, tx, hb in B8))

# 9) فريق الخبراء — الصور مقصوصة من الأصل
CARDS = [(552, 204, 136, 381, 'p1', '#BDB0EA', 'pur', 571), (771, 205, 134, 377, 'p2', '#C1E7F4', 'cyd', 794), (992, 206, 134, 377, 'p3', '#F5C4D6', 'pnk', 1015)]
team = ''
for i, (x, w, y0, y1, img, bg, col, tx) in enumerate(CARDS):
    team += ('<img class="ph" src="%s%s.jpg" alt="§ALT%d§" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx">' % (A, img, i + 1, y0, x, w, y1 - y0)
             + '<div class="card9" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;--c:%s"></div>' % (y1, x, w, 566 - y1, bg)
             + T('p', 'nm', tx, 425, 25, 32, 'NM') + T('p', 'sn ' + col, tx, 457, 24, 32, 'SN')
             + BOX('bar9 ' + col, tx - 4, 485, 60, 4) + T('p', 'bd', tx, 527, 17.8, 23, 'RD'))
S.append(full(clusterBL()) + HEAD + title('T9') + T('p', 'bdy', 115, 312, 22.5, 29.5, 'B3L', w=330) + team)

# 10) الشراكات الاستراتيجية — دوائر متراكبة وأشرطة متلاشية
S.append(full(clusterTR()
              + '<rect x="303" y="519" width="770" height="115" fill="url(#gBand3)"/>'
              + '<circle cx="303" cy="438" r="195" fill="#7C2A8E" filter="url(#fSh)"/>'
              + '<rect x="303" y="405" width="760" height="114" fill="url(#gBand2)"/>'
              + '<circle cx="303" cy="373" r="146" fill="#5EC5E6" filter="url(#fSh)"/>'
              + '<rect x="296" y="223" width="740" height="182" fill="url(#gBand1)"/>'
              + '<circle cx="296" cy="314" r="90" fill="#5733C7" filter="url(#fSh)"/>')
         + HEAD + title('T10', w=620)
         + T('h2', 'hd w', 296, 333, 20, 26, 'HH', w=180, al='c') + T('h2', 'hd w', 304, 475, 20, 26, 'HH', w=180, al='c') + T('h2', 'hd w', 304, 596, 20, 26, 'HH', w=180, al='c')
         + T('p', 'bd sp', 428, 305, 19.8, 25, 'IT2L', w=285) + T('p', 'bd sp', 475, 452, 19.8, 25, 'IT2L', w=285) + T('p', 'bd sp', 517, 569, 19.8, 25, 'IT2L', w=285)
         + ''.join('<ul class="t ul10" style="top:%dpx;inset-inline-start:838px"><li>§IT§</li><li>§SAM§</li></ul>' % round(b - off(19, 33)) for b in (303, 450, 567)))

# 11) البيانات المالية والتوقعات — مربعات مؤشرات ورسم أعمدة مكدّسة
S.append(HEAD + title('T11')
         + BOX('blk bp', 0, 282, 330, 199) + BOX('blk bc', 330, 282, 289, 199) + BOX('blk bk', 0, 481, 330, 239)
         + KPI('w', 113, 366, 42, 'K1') + T('p', 'bd w', 113, 403, 17.5, 23, 'IT2', w=175)
         + KPI('w', 369, 366, 42, 'K2') + T('p', 'bd w', 369, 403, 17.5, 23, 'IT2', w=175)
         + KPI('w', 113, 553, 42, 'K4') + T('p', 'bd w', 113, 590, 17.5, 23, 'IT2', w=175)
         + T('p', 'bd', 363, 548, 20, 25, 'IT2L', w=255)
         + T('h2', 'ch11', 687, 124, 20, 24, 'HP')
         + '<svg class="chart" id="chart11" aria-label="§HP§" role="img"></svg>'
         + T('h2', 'hd', 687, 554, 18, 24, 'HH') + T('p', 'bd', 687, 592, 17.5, 23, 'IT2', w=175)
         + T('h2', 'hd', 922, 554, 18, 24, 'HH') + T('p', 'bd', 922, 592, 17.5, 23, 'IT2', w=175))

# 12) النمو والمحطات — خط زمني بستة مقاطع
seg = ''.join(BOX('seg ' + ('bp' if i % 2 == 0 else 'bl'), 111 + round(i * 176.3), 360, 177, 23) for i in range(6))
vl = ''.join(BOX('vl', x, 227, 1, 125) for x in (287, 640, 990)) + ''.join(BOX('vl', x, 395, 1, 125) for x in (464, 816))
top12 = ''.join(T('h2', 'hd', x, 278, 18, 24, 'HH') + T('p', 'bd', x, 316, 17.5, 23, 'IT2', w=150) for x in (296, 650, 1000))
bot12 = ''.join(T('h2', 'hd', x, 431, 18, 24, 'HH') + T('p', 'bd', x, 470, 17.5, 23, 'IT2', w=150) for x in (118, 473, 824))
yr12 = ''.join(T('p', 'yr', x, 341, 26, 32, 'YR') for x in (118, 473, 824)) + ''.join(T('p', 'yr', x, 430, 26, 32, 'YR') for x in (296, 650, 1000))
ms12 = ''.join('<div class="st12" style="inset-inline-start:%dpx;color:%s">%s</div>' % (cx - 15, col, '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">%s</svg>' % I['star'])
               + T('p', 'ms w', cx + 31, 575, 17.7, 24, 'MS%d' % (i + 1)) + T('p', 'bd w', cx + 31, 614, 17.5, 23, 'IT2', w=175)
               for i, (cx, col) in enumerate([(129, '#5733C7'), (460, '#5964CF'), (814, '#5CA6DE')]))
S.append(HEAD + title('T12', w=700) + seg + vl + top12 + bot12 + yr12 + BOX('band12', 0, 534, 1280, 138) + ms12)

# 13) شكرًا وتواصل
S.append(full(SOLID(290, 121, 425, 'gTY', d=90)
              + SOLID(1215, 33, 184, 'gTR13', d=45)
              + '<path d="M-10,434 L205,558 Q265,593 265,660 L265,730" fill="none" stroke="url(#gLine13)" stroke-width="4"/>'
              + lines3(-232, 69)
              + ''.join(OUT(775, cy, 54.5, 'gCL', 3, 13) for cy in (215, 373, 531)))
         + T('p', 'lab w', 111, 125, 14.5, 20, 'CO')
         + T('h1', 'ttl w', 111, 192, 49, 60, 'T13A', w=520) + T('p', 'ttl2 w lt', 111, 257, 52, 60, 'T13B', w=520)
         + T('p', 'bdy w', 115, 316, 22.5, 29.5, 'B3L', w=410)
         + logo(338, 569, '#5733C7', '#fff') + T('p', 'lgt', 428, 597, 14.5, 19.5, 'LOGO')
         + ''.join(icon(ic, 'pur', 757, cy - 18, 36) + T('h2', 'ct', 872, hb, 22.5, 27, tok) + T('p', 'bd', 872, hb + 38, 19.7, 25, 'ITX')
                   for ic, cy, hb, tok in [('mail', 215, 207, 'EM'), ('phone', 373, 364, 'CT'), ('globe', 531, 521, 'WB')])
         + BOX('sep13', 866, 292, 114, 1) + BOX('sep13', 866, 458, 114, 1))

SLIDES = ['\n    ' + s + '\n  ' for s in S]

STYLE = """  .full { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .full { transform: scaleX(-1); }
  .t { position: absolute; margin: 0; color: var(--ink); }
  .t sup { font-size: .58em; vertical-align: 0; position: relative; top: -.72em; margin-inline-start: 2px; }
  .w { color: #fff !important; } .w9 { color: rgb(255 255 255 / .92) !important; }
  .pur { color: var(--pur); } .pnk { color: var(--pink); } .cyd { color: #33A9D2; } .cy { color: var(--cyan); }
  .lab { color: #262626; letter-spacing: 3.3px; white-space: nowrap; }
  html[lang="ar"] .lab { letter-spacing: 0; font-size: 17px !important; }
  .ttl { font-weight: 700; color: var(--pur); }
  .ttl2 { font-weight: 400; color: var(--pur); }
  .lt { font-weight: 300; }
  html[lang="ar"] .lt { font-weight: 400; }
  .bdy { color: #111; }
  .hd { font-weight: 700; color: var(--pur); }
  .bd { color: #111; }
  .kpi { margin: 0; font-weight: 700; white-space: nowrap; }
  .ico { position: absolute; display: block; }
  .logo { position: absolute; width: 58px; height: 63px; display: block; }
  .lgt { letter-spacing: 1.8px; text-transform: uppercase; }
  html[lang="ar"] .lgt { letter-spacing: 0; font-size: 15.5px !important; }
  /* 1 */
  .c1a { font-weight: 700; color: var(--pur); letter-spacing: -2px; white-space: nowrap; }
  .c1b { font-weight: 700; color: var(--pur); letter-spacing: -.5px; white-space: nowrap; }
  .c1c { font-weight: 400; color: var(--cyan); letter-spacing: 2.8px; white-space: nowrap; }
  html[lang="ar"] .c1a, html[lang="ar"] .c1b, html[lang="ar"] .c1c { letter-spacing: 0; }
  html[lang="ar"] .c1a { font-weight: 800; }
  /* 2 */
  .rule2 { position: absolute; background: #E8E8EA; }
  .num2 { position: absolute; top: 444px; width: 53px; height: 53px; margin-inline-start: -1px; border-radius: 50%; background: var(--pur); color: #fff; display: grid; place-items: center; font-size: 22px; }
  /* 3 */
  .vm { white-space: nowrap; font-weight: 400; color: #111; }
  .vm b { font-weight: 700; }
  /* 7 و12 */
  .bar7, .seg, .vl, .blk, .band12, .sep13, .bar9 { position: absolute; }
  .bp { background: var(--pur); } .bc { background: var(--cyan); } .bk { background: var(--pink); } .bl { background: var(--lpur); }
  /* 9 */
  .ph { position: absolute; object-fit: cover; display: block; }
  .card9 { position: absolute; background: linear-gradient(to bottom, var(--c), #FFFFFF); }
  .nm { font-weight: 700; color: #111; white-space: nowrap; }
  .sn { white-space: nowrap; }
  .bar9.pur { background: var(--pur); } .bar9.cyd { background: var(--cyan); } .bar9.pnk { background: var(--pink); }
  /* 10 */
  .ul10 { margin: 0; padding: 0; list-style: none; font-size: 17.5px; line-height: 33px; color: #111; }
  .ul10 li { position: relative; padding-inline-start: 26px; white-space: nowrap; }
  .ul10 li::before { content: ""; position: absolute; inset-inline-start: 2px; top: 15px; width: 5px; height: 5px; border-radius: 50%; background: #111; }
  /* 11 */
  .ch11 { font-weight: 700; color: #111; }
  .chart { position: absolute; top: 150px; inset-inline-start: 670px; width: 510px; height: 350px; overflow: visible; }
  .chart text { font-family: var(--font); font-size: 15px; fill: #595959; }
  /* 12 */
  .vl { background: #CFCFCF; }
  .yr { color: var(--gray); letter-spacing: 4.5px; font-weight: 400; white-space: nowrap; }
  html[lang="ar"] .yr { letter-spacing: 0; }
  .band12 { background: linear-gradient(to right, #5733C7, #5EC5E6); }
  html[dir="rtl"] .band12 { background: linear-gradient(to left, #5733C7, #5EC5E6); }
  .st12 { position: absolute; top: 555px; width: 30px; height: 30px; border-radius: 50%; background: #fff; display: grid; place-items: center; }
  .st12 svg { width: 21px; height: 21px; }
  .ms { font-weight: 700; white-space: nowrap; }
  /* 13 */
  .ct { font-weight: 700; color: var(--cyan); }
  .sep13 { background: #CFCFCF; }"""

JSON_BLOCKS = {'chart-data': {
    'en': {'title': 'Heading Placeholder', 'max': 15, 'step': 3, 'items': ['Item 1', 'Item 2', 'Item 3', 'Item 4'],
           'series': [{'name': 'Series 1', 'color': '#5733C7', 'values': [4.3, 2.5, 3.5, 4.5]},
                      {'name': 'Series 2', 'color': '#5EC5E6', 'values': [2.4, 4.4, 1.8, 2.8]},
                      {'name': 'Series 3', 'color': '#EC729B', 'values': [2, 2, 3, 5]}]},
    'ar': {'title': 'عنوان نائب', 'max': 15, 'step': 3, 'items': ['البند 1', 'البند 2', 'البند 3', 'البند 4'],
           'series': [{'name': 'السلسلة 1', 'color': '#5733C7', 'values': [4.3, 2.5, 3.5, 4.5]},
                      {'name': 'السلسلة 2', 'color': '#5EC5E6', 'values': [2.4, 4.4, 1.8, 2.8]},
                      {'name': 'السلسلة 3', 'color': '#EC729B', 'values': [2, 2, 3, 5]}]}}}

EXTRA_SCRIPT = """  // رسم الأعمدة المكدّسة (الشريحة 11) من كتلة chart-data؛ الإحداثيات بإحداثيات الإطار، وتنعكس أفقيًا في العربية
  function drawChart() {
    var el = document.getElementById('chart11'), d = JSON.parse(document.getElementById('chart-data').textContent);
    var NS = 'http://www.w3.org/2000/svg', X = function (x) { return RTL ? 1280 - x : x; };
    el.setAttribute('viewBox', (RTL ? 100 : 670) + ' 150 510 350');
    var x0 = 719, x1 = 1162, y0 = 456, yT = 173, n = d.items.length, bw = 44, band = (x1 - x0) / n;
    var sy = function (v) { return y0 - (y0 - yT) * v / d.max; };
    function add(tag, at, txt) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); if (txt != null) e.textContent = txt; el.appendChild(e); return e; }
    for (var v = 0; v <= d.max; v += d.step) {
      add('line', { x1: X(x0), x2: X(x1), y1: sy(v), y2: sy(v), stroke: '#D9D9D9', 'stroke-width': 1 });
      add('text', { x: X(704), y: sy(v) + 5, 'text-anchor': RTL ? 'start' : 'end' }, String(v));
    }
    d.items.forEach(function (it, i) {
      var cx = x0 + band * (i + .5), acc = 0;
      d.series.forEach(function (s) {
        var v = s.values[i] || 0, ya = sy(acc), yb = sy(acc + v);
        add('rect', { x: X(cx) - bw / 2, y: yb, width: bw, height: ya - yb, fill: s.color }).appendChild(document.createElementNS(NS, 'title')).textContent = s.name + ': ' + v;
        acc += v;
      });
      add('text', { x: X(cx), y: 485, 'text-anchor': 'middle' }, it);
    });
  }
  drawChart();"""

STR = {
    'en': {
        'C1A': 'NANOTECH', 'C1B': 'COMPANY PROFILE', 'C1C': 'PRESENTATION TEMPLATE', 'LOGO': 'Your Company<br>Logo Here',
        'CO': 'YOUR COMPANY NAME HERE', 'HH': 'Heading Here', 'IT2': 'Insert your desired text here.',
        'IT2L': 'Insert your desired text here. This is a sample text.', 'IT2S': 'Insert your desired text here. This is a sample text.',
        'B3L': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'B2L': 'Insert your desired text here. This is a sample text.',
        'T2': 'Table of Contents', 'T3': 'About Us', 'VA': 'Our', 'VB': 'Vision', 'MA': 'Our', 'MB': 'Mission',
        'T4': 'Nanotechnology<br>Opportunity', 'K1': '$5.4', 'K1S': 'B', 'K2': '75', 'K2S': '%', 'K3': '95', 'K3S': '%', 'K4': '800', 'K4S': '+',
        'T5A': 'Our Technology', 'T5B': 'Core Innovation', 'T6': 'Products &amp;<br>Applications', 'T7': 'Research &amp;<br>Development',
        'T8': 'Competitive<br>Advantage', 'T9': 'Our Nanotech<br>Team of Experts', 'NM': 'Name', 'SN': 'Surname', 'RD': 'Role Description',
        'ALT1': 'Photo of a team member', 'ALT2': 'Photo of a team member', 'ALT3': 'Photo of a team member',
        'T10': 'Strategic Partnerships', 'IT': 'Insert your desired text here.', 'SAM': 'This is a sample text.',
        'T11': 'Financials &amp;<br>Projections', 'HP': 'Heading Placeholder',
        'T12': 'Our Growth &amp; Milestones', 'YR': 'YEAR', 'MS1': 'Milestone 1', 'MS2': 'Milestone 2', 'MS3': 'Milestone 3',
        'T13A': 'Thank You', 'T13B': 'Connect With Us', 'EM': 'Email', 'CT': 'Contact', 'WB': 'Website', 'ITX': 'Insert your text here',
    },
    'ar': {
        'C1A': 'نانوتك', 'C1B': 'الملف التعريفي للشركة', 'C1C': 'قالب عرض تقديمي', 'LOGO': 'ضع شعار<br>شركتك هنا',
        'CO': 'اسم شركتك هنا', 'HH': 'العنوان هنا', 'IT2': 'أدخل النص المطلوب هنا.',
        'IT2L': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'IT2S': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'B3L': 'أدخل النص المطلوب هنا. هذا نص توضيحي. بيان موجز عن موضوعك.',
        'B2L': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'T2': 'جدول المحتويات', 'T3': 'من نحن', 'VA': '', 'VB': 'رؤيتنا', 'MA': '', 'MB': 'رسالتنا',
        'T4': 'فرص تقنية النانو', 'K1': '$5.4', 'K1S': 'B', 'K2': '75', 'K2S': '%', 'K3': '95', 'K3S': '%', 'K4': '800', 'K4S': '+',
        'T5A': 'تقنيتنا', 'T5B': 'الابتكار الجوهري', 'T6': 'المنتجات والتطبيقات', 'T7': 'البحث والتطوير',
        'T8': 'الميزة التنافسية', 'T9': 'فريق خبرائنا<br>في تقنية النانو', 'NM': 'الاسم', 'SN': 'اسم العائلة', 'RD': 'وصف الدور',
        'ALT1': 'صورة عضو في الفريق', 'ALT2': 'صورة عضو في الفريق', 'ALT3': 'صورة عضو في الفريق',
        'T10': 'الشراكات الاستراتيجية', 'IT': 'أدخل النص المطلوب هنا.', 'SAM': 'هذا نص توضيحي.',
        'T11': 'البيانات المالية<br>والتوقعات', 'HP': 'عنوان نائب',
        'T12': 'نموّنا ومحطاتنا', 'YR': 'السنة', 'MS1': 'المحطة 1', 'MS2': 'المحطة 2', 'MS3': 'المحطة 3',
        'T13A': 'شكرًا لكم', 'T13B': 'تواصل معنا', 'EM': 'البريد الإلكتروني', 'CT': 'الهاتف', 'WB': 'الموقع الإلكتروني', 'ITX': 'أدخل النص هنا',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🔬',
    'name': 'نانوتك — الملف التعريفي للشركة', 'nameEn': 'Nanotech Company Profile',
    'description': 'ثلاث عشرة شريحة بسداسيات متدرّجة: من نحن، التقنية، المنتجات، البحث، الفريق، الشراكات، المالية، المحطات',
    'descriptionEn': '13 hexagon-styled slides: about, technology, products, R&D, team, partnerships, financials, milestones',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'من نحن: الرؤية والرسالة', 'titleEn': 'About Us: Vision & Mission'},
        {'title': 'فرص تقنية النانو', 'titleEn': 'Nanotechnology Opportunity', 'needsData': True},
        {'title': 'التقنية والابتكار', 'titleEn': 'Our Technology'},
        {'title': 'المنتجات والتطبيقات', 'titleEn': 'Products & Applications'},
        {'title': 'البحث والتطوير', 'titleEn': 'Research & Development', 'needsData': True},
        {'title': 'الميزة التنافسية', 'titleEn': 'Competitive Advantage'},
        {'title': 'فريق الخبراء', 'titleEn': 'Team of Experts'},
        {'title': 'الشراكات الاستراتيجية', 'titleEn': 'Strategic Partnerships'},
        {'title': 'البيانات المالية والتوقعات', 'titleEn': 'Financials & Projections', 'needsData': True},
        {'title': 'النمو والمحطات', 'titleEn': 'Growth & Milestones'},
        {'title': 'شكرًا وتواصل', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والسداسيات وغيّر النصوص والأرقام فقط؛ '
              'أرقام الرسم البياني في الشريحة 11 تُعدَّل في كتلة chart-data (البنود والسلاسل وقيمها).'),
}
