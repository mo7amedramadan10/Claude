# -*- coding: utf-8 -*-
# نموذج «تدريب المؤسسات على الذكاء الاصطناعي»: خمس عشرة شريحة بإطار كحلي رفيع وسداسي أعلى، بألوان كحلي/برتقالي/سماوي.
# كل الأشكال في طبقة SVG واحدة لكل شريحة بإحداثيات الأصل (تنعكس كاملة في العربية)، والنصوص وسوم HTML بمواضع مطلقة.
import math

KEY = 'sl-corporate-ai-training'
TITLE = {'ar': 'تدريب المؤسسات على الذكاء الاصطناعي', 'en': 'Corporate AI Training'}
COMMENT = 'نموذج «تدريب المؤسسات على الذكاء الاصطناعي»: غلاف متدرّج سماوي/كحلي بصندوق عنوان أبيض وأشكال برتقالية، ثم شرائح محتوى داخل إطار كحلي رفيع بسداسي أعلى وحزام سميك أسفل البداية: جدول أعمال، نسب مئوية، خطوات بسداسيات، أعمدة وأسهم، بطاقات متدرّجة، منحنى تطوّر، دائرة قيادة، بطاقات قواعد، أسهم أخطاء، سير عمل، مكتبة أوامر، أسئلة، وشكر وتواصل.'
VARS = '--ink: #111111; --accent: #0F3E88; --bg: #FFFFFF; --navy: #0F3E88; --orange: #EF8328; --cyan: #2CBCDE; --dark: #0A1A33; --gray: #6B6B6B;'
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wdth,wght@75..100,300..800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

NAVY, ORANGE, CYAN, DARK = '#0F3E88', '#EF8328', '#2CBCDE', '#0A1A33'

# ---------- أصناف النص: (حجم، ارتفاع سطر، وزن، لون) ----------
T = {
    'co':    (17, 23, 400, 'var(--ink)'),      # اسم الشركة بتباعد أحرف
    'ttl':   (50, 52, 700, 'var(--navy)'),     # عنوان الشريحة
    'stm':   (25, 32, 700, '#000'),            # عبارة العنوان
    'stm26': (26, 32, 700, '#000'),
    'b18':   (18, 23, 400, 'var(--ink)'),
    'b17':   (17, 22.5, 400, 'var(--ink)'),
    'b16':   (16, 19.5, 400, 'var(--ink)'),
    'b15':   (15, 19.5, 400, 'var(--ink)'),
    'b19':   (19, 23, 400, 'var(--ink)'),
    'h22':   (22, 29, 700, 'var(--navy)'),
    'h20':   (20, 25, 700, 'var(--navy)'),
    'h24':   (24, 29, 700, 'var(--navy)'),
    'h18':   (18, 22, 700, 'var(--navy)'),
    'h19':   (19, 25, 700, '#fff'),
}


def top_of(cls, ycap):
    fs, lh = T[cls][0], T[cls][1]
    return round(ycap - (lh / 2 - 0.326 * fs), 1)


def tx(cls, x, ycap, w, key, extra='', tag='p', more=''):
    """نص بموضع مطلق: x من جهة البداية، ycap أعلى الأحرف الكبيرة للسطر الأول."""
    return '<%s class="t %s%s" style="top:%spx;inset-inline-start:%spx;width:%spx;%s">§%s§</%s>' % (
        tag, cls, (' ' + more) if more else '', top_of(cls, ycap), x, w, extra, key, tag)


def hexpts(cx, cy, w, h):
    return ' '.join('%g,%g' % p for p in [(cx - w / 2, cy), (cx - w / 4, cy - h / 2), (cx + w / 4, cy - h / 2),
                                         (cx + w / 2, cy), (cx + w / 4, cy + h / 2), (cx - w / 4, cy + h / 2)])


def poly(pts, attrs):
    return '<polygon points="%s" %s/>' % (' '.join('%g,%g' % p for p in pts), attrs)


def icon(name, x, y, s, color='#fff'):
    return '<g class="ic"><svg x="%g" y="%g" width="%g" height="%g" viewBox="0 0 24 24" style="color:%s">%s</svg></g>' % (x, y, s, s, color, ICONS[name])


def _aperture():
    d = ''
    for k in range(6):
        a = math.radians(k * 60)
        px, py = 12 + 3.7 * math.cos(a), 12 + 3.7 * math.sin(a)
        t = a + math.radians(90)
        d += 'M%.2f %.2fL%.2f %.2f' % (px, py, px + 13 * math.cos(t), py + 13 * math.sin(t))
    return ('<circle cx="12" cy="12" r="10" fill="currentColor"/><path d="%s" stroke="var(--icbg,#0F3E88)" stroke-width="1.5" fill="none"/>'
            '<circle cx="12" cy="12" r="10.6" fill="none" stroke="var(--icbg,#0F3E88)" stroke-width="1.2"/>' % d)


APERTURE = _aperture()

ICONS = {
    'video': '<rect x="2" y="4" width="20" height="16" fill="currentColor"/><rect x="3.6" y="7.2" width="16.8" height="11.2" fill="var(--icbg,#0F3E88)"/><circle cx="16" cy="5.6" r=".55" fill="var(--icbg,#0F3E88)"/><circle cx="17.7" cy="5.6" r=".55" fill="var(--icbg,#0F3E88)"/><circle cx="19.4" cy="5.6" r=".55" fill="var(--icbg,#0F3E88)"/><circle cx="9" cy="11.6" r="2" fill="currentColor"/><path d="M5.3 17.8c0-2.2 1.7-3.5 3.7-3.5s3.7 1.3 3.7 3.5z" fill="currentColor"/><path d="M13 8.8h5.6v4h-3.4l-1.4 1.3v-1.3H13z" fill="currentColor"/>',
    'aperture': APERTURE,
    'qr': '<g fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="6.5" height="6.5"/><rect x="14.5" y="3" width="6.5" height="6.5"/><rect x="3" y="14.5" width="6.5" height="6.5"/></g><g fill="currentColor"><rect x="5.2" y="5.2" width="2.1" height="2.1"/><rect x="16.7" y="5.2" width="2.1" height="2.1"/><rect x="5.2" y="16.7" width="2.1" height="2.1"/><rect x="11" y="3" width="2" height="5"/><rect x="11" y="10.5" width="5" height="2"/><rect x="18" y="11" width="3" height="2"/><rect x="11" y="14" width="2" height="7"/><rect x="14.5" y="14.5" width="2.5" height="2.5"/><rect x="18.5" y="14.5" width="2.5" height="6.5"/><rect x="14.5" y="18.5" width="2.5" height="2.5"/><rect x="3" y="11" width="5" height="2"/></g>',
    'binary': '<g fill="currentColor"><rect x="2.4" y="3.2" width="1.9" height="7.6"/><rect x="12.6" y="3.2" width="1.9" height="7.6"/><rect x="2.4" y="13.2" width="1.9" height="7.6"/><rect x="12.6" y="13.2" width="1.9" height="7.6"/></g><g fill="none" stroke="currentColor" stroke-width="1.9"><ellipse cx="8.4" cy="7" rx="2.2" ry="3.4"/><ellipse cx="18.6" cy="7" rx="2.2" ry="3.4"/><ellipse cx="8.4" cy="17" rx="2.2" ry="3.4"/><ellipse cx="18.6" cy="17" rx="2.2" ry="3.4"/></g>',
    'cubes': '<g fill="currentColor"><path d="M12 2.5l4 2.2v4.5l-4 2.2-4-2.2V4.7z"/><path d="M7 11.5l4 2.2v4.5l-4 2.3-4-2.3v-4.5z"/><path d="M17 11.5l4 2.2v4.5l-4 2.3-4-2.3v-4.5z"/></g><g fill="none" stroke="var(--icbg,#0F3E88)" stroke-width=".7"><path d="M8 4.7l4 2.2 4-2.2M12 6.9v4.5M3 13.7l4 2.2 4-2.2M7 15.9v4.6M13 13.7l4 2.2 4-2.2M17 15.9v4.6"/></g>',
    'dev': '<circle cx="12" cy="7.2" r="4" fill="currentColor"/><path d="M8.8 6.6c.6-2.4 5.8-2.4 6.4 0" fill="none" stroke="var(--icbg,#0F3E88)" stroke-width=".9"/><path d="M4.5 21c0-4.3 3.4-7.6 7.5-7.6s7.5 3.3 7.5 7.6z" fill="currentColor"/><rect x="8" y="14.8" width="8" height="5.4" rx=".6" fill="var(--icbg,#0F3E88)"/><path d="M10.6 16.4l-1.1 1.1 1.1 1.1M13.4 16.4l1.1 1.1-1.1 1.1" fill="none" stroke="currentColor" stroke-width=".8"/>',
    'layers': '<path d="M12 4l9.5 5.2L12 14.4 2.5 9.2z" fill="currentColor"/><path d="M5.3 12.4l6.7 3.7 6.7-3.7 2.8 1.6L12 19.2 2.5 14z" fill="currentColor"/>',
    'chip': '<g fill="currentColor"><rect x="6" y="6" width="12" height="12" rx="1"/><path d="M8 3h1.4v3H8zM11.3 3h1.4v3h-1.4zM14.6 3H16v3h-1.4zM8 18h1.4v3H8zM11.3 18h1.4v3h-1.4zM14.6 18H16v3h-1.4zM3 8h3v1.4H3zM3 11.3h3v1.4H3zM3 14.6h3V16H3zM18 8h3v1.4h-3zM18 11.3h3v1.4h-3zM18 14.6h3V16h-3z"/></g><rect x="9" y="9" width="6" height="6" fill="none" stroke="var(--icbg,#0F3E88)" stroke-width="1"/>',
    'wifi': '<g transform="matrix(-1 0 0 1 24 0)"><g fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round"><path d="M4 12.2a11 11 0 0 1 9.6 9.6"/><path d="M4 7.6a15.6 15.6 0 0 1 14.2 14.2"/><path d="M4 3a20.2 20.2 0 0 1 18.8 18.8"/></g><circle cx="6.2" cy="19.6" r="2.4" fill="currentColor"/></g>',
    'disc': '<circle cx="12" cy="12" r="10" fill="currentColor"/><circle cx="12" cy="12" r="3.2" fill="none" stroke="var(--icbg,#2CBCDE)" stroke-width="1.6"/><circle cx="12" cy="12" r="1.1" fill="var(--icbg,#2CBCDE)"/>',
    'check': '<circle cx="12" cy="12" r="11" fill="currentColor"/><path d="M6.8 12.4l3.4 3.4 7-7" fill="none" stroke="var(--icbg,#0F3E88)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
    'down': '<circle cx="12" cy="12" r="10.6" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M12 6.5v10M7.8 12.6l4.2 4.2 4.2-4.2" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
    'mail': '<g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"><path d="M3 10l9-7 9 7v11H3z"/><path d="M3 10l9 6.4 9-6.4M3 21l7-5.6M21 21l-7-5.6"/><path d="M6.5 12.5V6.2h11v6.3"/></g><path d="M8.6 8h6.8M8.6 10.2h6.8" stroke="currentColor" stroke-width="1.2"/>',
    'phone': '<path d="M6.6 2.8l2.6 4.1-1.8 1.8c.9 2.2 2.6 3.9 4.8 4.8l1.8-1.8 4.1 2.6-1.3 3.4c-.4.9-1.3 1.4-2.3 1.2C9 17.6 4.4 13 3.1 7.3c-.2-1 .3-1.9 1.2-2.3z" fill="currentColor"/><g fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"><path d="M13.5 7.4a3.2 3.2 0 0 1 3.1 3.1"/><path d="M13.6 4.5a6 6 0 0 1 5.9 5.9"/><path d="M13.7 1.6a8.8 8.8 0 0 1 8.7 8.7"/></g>',
    'globe': '<g fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.5 12h19M4 7h16M4 17h16"/></g>',
    'city': '<g fill="currentColor"><path d="M2 21V9h5v12zM8 21V4h7v17zM16 21V11h6v10z"/></g><g fill="var(--icbg,#1A80A8)"><rect x="3.3" y="11" width="1.2" height="1.4"/><rect x="5" y="11" width="1.2" height="1.4"/><rect x="3.3" y="14" width="1.2" height="1.4"/><rect x="5" y="14" width="1.2" height="1.4"/><rect x="3.3" y="17" width="1.2" height="1.4"/><rect x="5" y="17" width="1.2" height="1.4"/><rect x="9.5" y="6" width="1.4" height="1.6"/><rect x="12.1" y="6" width="1.4" height="1.6"/><rect x="9.5" y="9.4" width="1.4" height="1.6"/><rect x="12.1" y="9.4" width="1.4" height="1.6"/><rect x="9.5" y="12.8" width="1.4" height="1.6"/><rect x="12.1" y="12.8" width="1.4" height="1.6"/><rect x="9.5" y="16.2" width="1.4" height="1.6"/><rect x="12.1" y="16.2" width="1.4" height="1.6"/><rect x="17.4" y="13" width="1.2" height="1.4"/><rect x="19.4" y="13" width="1.2" height="1.4"/><rect x="17.4" y="16" width="1.2" height="1.4"/><rect x="19.4" y="16" width="1.2" height="1.4"/></g>',
    'logo': '<path d="M5.2 3.6c3.6-1.3 10-1.6 14.2-.2 1.9.7 2.4 2.3 2.2 4.2-.3 3.4-.4 6.9.2 10.3.3 1.9-.7 3.4-2.6 3.8-4 .9-9.4.9-13.6-.1C3.7 21 2.9 19.6 3 17.8c.3-3.6.3-7.1-.2-10.7-.3-1.6.6-3 2.4-3.5z M7.6 6.9c-1 .3-1.4.9-1.3 1.9.4 2.7.4 5.3.1 8 0 .9.4 1.4 1.3 1.6 3 .6 6.4.6 9.4 0 .9-.2 1.3-.8 1.2-1.7-.4-2.6-.3-5.3 0-8 .1-.9-.3-1.5-1.2-1.7-3.1-.7-6.5-.6-9.5-.1z" fill="currentColor" fill-rule="evenodd"/>',
}

# ---------- الإطار المشترك (شرائح المحتوى) ----------
def mini_hex(cx, cy):
    return (poly([(cx - 21, cy), (cx - 10.5, cy - 18), (cx + 10.5, cy - 18), (cx + 21, cy), (cx + 10.5, cy + 18), (cx - 10.5, cy + 18)], 'fill="#fff" stroke="%s" stroke-width="2"' % DARK)
            + '<polygon points="%s" fill="%s"/>' % (hexpts(cx, cy, 33, 28), NAVY))


CHROME = ('<path d="M430 29H17V617L77 670H1280" fill="none" stroke="%s" stroke-width="2"/>' % NAVY
          + poly([(16, 430), (31, 430), (31, 605), (105, 670), (77, 670), (16, 617)], 'fill="%s"' % NAVY)
          + mini_hex(450, 30))

CO = '<p class="t co" style="top:%spx;inset-inline-start:42px;width:560px">§CO§</p>' % top_of('co', 76)


def deco(inner, extra_cls=''):
    return '<svg class="deco%s" viewBox="0 0 1280 720" aria-hidden="true">%s</svg>' % (extra_cls, inner)


def content_slide(shapes, texts, chrome=True, before=''):
    return '\n    ' + deco(before + (CHROME if chrome else '') + shapes) + '\n    ' + CO + '\n    ' + '\n    '.join(texts) + '\n  '


def title1(key='TTL', ycap=120, w=1200):
    return tx('ttl', 36, ycap, w, key, tag='h1')


# ---------- 1) الغلاف ----------
S1_SHAPES = (
    '<rect width="1280" height="720" fill="url(#cvbg)"/>'
    + poly([(270, 0), (700, 0), (470, 330), (40, 330)], 'fill="#fff" opacity=".05"')
    + poly([(430, 0), (700, 0), (555, 205), (290, 205)], 'fill="#fff" opacity=".04"')
    + poly([(795, 507), (1280, 507), (1280, 720), (588, 720)], 'fill="url(#cvpanel)"')
    + poly([(1043, 63), (1200, 63), (1200, 260), (995, 260), (995, 111)], 'fill="%s"' % CYAN)
    + poly([(1123, 260), (1200, 183), (1200, 260)], 'fill="url(#cvtri)"')
    + poly([(0, 416), (46, 352), (620, 352), (620, 565), (550, 565), (512, 602), (305, 602), (265, 678), (62, 678), (0, 562)], 'fill="%s"' % ORANGE)
    + poly([(0, 352), (46, 352), (0, 416)], 'fill="#C1600F"')
    + poly([(512, 602), (594, 602), (693, 495), (661, 495), (590, 565), (550, 565)], 'fill="#C1600F"')
    + poly([(43, 276), (113, 206), (661, 206), (661, 493), (590, 563), (43, 563)], 'fill="#fff"')
    + icon('logo', 68, 101, 58)
)
T.update({'lg': (17, 23, 400, '#fff'), 'dm': (18, 24, 400, '#fff'), 'dy': (40, 46, 400, '#fff'),
          'cvt': (61, 78, 700, 'var(--navy)'), 'cvs': (30, 36, 400, '#111')})
# إعادة حساب المواضع بعد تعريف الأصناف
SLIDE1 = ('\n    ' + deco(S1_SHAPES) + '\n    '
          + tx('lg', 147, 120, 260, 'LOGO') + '\n    '
          + tx('dm', 1023, 146, 170, 'MONTH') + '\n    '
          + tx('dy', 1021, 177, 175, 'YEAR') + '\n    '
          + tx('cvt', 70, 290, 580, 'CVT', tag='h1') + '\n    '
          + tx('cvs', 70, 449, 580, 'CVS') + '\n    '
          + tx('b18', 836, 569, 400, 'CVB', extra='color:#fff;line-height:25px') + '\n  ')

# ---------- 2) جدول الأعمال ----------
T.update({'ag': (60, 71, 700, 'var(--navy)'), 'num': (24, 30, 400, 'var(--navy)')})


def agbox(x, y):
    return '<path d="M%g %gH%gL%g %gV%gH%gL%g %gZ" fill="#fff" stroke="%s" stroke-width="3"/>' % (
        x, y, x + 62, x + 74, y + 12, y + 75, x + 12, x, y + 63, DARK)


S2_SH = (poly([(727, 0), (905, 0), (1137, 225), (1137, 313), (1048, 313)], 'fill="%s"' % ORANGE)
         + poly([(1139, 225), (1280, 225), (1280, 363)], 'fill="%s"' % CYAN)
         + poly([(869, 317), (1048, 317), (1280, 545), (1280, 630), (1190, 630)], 'fill="%s"' % NAVY)
         + ''.join(agbox(x, y) for y in (277, 474) for x in (81, 347, 639)))
S2_TX = [tx('ag', 37, 124, 800, 'AG1', tag='h1'), tx('ag', 37, 195, 800, 'AG2', extra='color:var(--cyan)', tag='h1')]
for r, y in enumerate((277, 474)):
    for c, x in enumerate((81, 347, 639)):
        n = r * 3 + c + 1
        S2_TX.append('<p class="t num" style="top:%spx;inset-inline-start:%spx;width:75px;text-align:center">0%d</p>' % (y + 23, x, n))
        S2_TX.append(tx('h22', x + 5, y + 103, 240, 'HP2'))
SLIDE2 = content_slide(S2_SH, S2_TX)

# ---------- 3) الذكاء الاصطناعي في بيئة العمل ----------
T.update({'pct': (44, 52, 400, '#fff')})


def tick_line(y, x0=20):
    return '<path d="M%g %gH131M131 %gV%g" stroke="%s" stroke-width="1.4" fill="none"/>' % (x0, y, y - 15, y + 15, NAVY)


S3_SH = (poly([(673, 0), (876, 0), (1066, 186), (860, 186)], 'fill="%s"' % ORANGE)
         + poly([(932, 414), (1105, 414), (1280, 585), (1280, 669), (1190, 669)], 'fill="%s"' % NAVY)
         + '<rect x="629" y="186" width="303" height="228" fill="%s"/>' % NAVY
         + poly([(932, 186), (1197, 186), (1234, 223), (1234, 414), (932, 414)], 'fill="%s"' % ORANGE)
         + poly([(629, 414), (932, 414), (932, 605), (895, 642), (629, 642)], 'fill="%s"' % CYAN)
         + tick_line(383) + tick_line(472) + tick_line(565))
S3_TX = [title1(), tx('stm', 36, 203, 560, 'HS2'), tx('b18', 33, 289, 560, 'TL1'),
         tx('b18', 168, 365, 300, 'TT'), tx('b18', 168, 453, 300, 'TT'), tx('b18', 170, 546, 300, 'TT'),
         tx('pct', 645, 233, 260, 'P1'), tx('pct', 955, 233, 260, 'P2'), tx('pct', 645, 468, 260, 'P3'),
         tx('b18', 644, 307, 270, 'TT', extra='color:#fff'), tx('b18', 954, 307, 270, 'TT', extra='color:#fff'),
         tx('b18', 644, 542, 270, 'TT', extra='color:#fff')]
SLIDE3 = content_slide(S3_SH, S3_TX)

# ---------- 4) كيف يعمل الذكاء الاصطناعي ----------
S4_C = [(42, NAVY, 'gnv', 'video'), (347, ORANGE, 'gor', 'aperture'), (652, CYAN, 'gcy', 'qr'), (957, NAVY, 'gnv', 'binary')]


def chev(x):
    return ''.join('<path d="M%g 211L%g 228L%g 245" fill="none" stroke="%s" stroke-width="1.3"/>' % (x + i * 13, x + i * 13 + 13, x + i * 13, DARK) for i in range(3))


S4_SH = ''
for x0, col, grad, ic in S4_C:
    cx = x0 + 145
    S4_SH += poly([(x0, 293), (x0 + 25, 268), (x0 + 265, 268), (x0 + 290, 293), (x0 + 290, 579), (x0, 579)], 'fill="url(#%s)" stroke="%s" stroke-width="2.5"' % (grad, col))
    S4_SH += '<polygon points="%s" fill="#fff" fill-opacity=".55" stroke="%s" stroke-width="2.5"/>' % (hexpts(cx, 268, 172, 150), col)
    S4_SH += '<polygon points="%s" fill="%s"/>' % (hexpts(cx, 268, 136, 118), col)
    S4_SH += '<g style="--icbg:%s">%s</g>' % (col, icon(ic, cx - 36, 232, 72))
S4_SH += chev(318) + chev(628) + chev(928)
S4_TX = [title1()]
for i, (x0, col, g, ic) in enumerate(S4_C):
    S4_TX.append(tx('h22', x0 + 18, 394, 260, 'HP2', extra='color:%s' % col))
    S4_TX.append(tx('b18', x0 + 18, 470, 262, 'TT'))
SLIDE4 = content_slide(S4_SH, S4_TX)

# ---------- 5) إتقان الأمر المثالي ----------
T.update({'hs5': (26, 32, 700, '#37B5DD')})
S5_ROWS = (292, 390, 489, 587)
S5_SH = ('<rect x="640" y="0" width="640" height="720" fill="%s"/>' % NAVY
         + '<rect x="640" y="0" width="640" height="217" fill="url(#g5head)"/>'
         + ''.join('<rect x="148" y="%d" width="492" height="75" fill="url(#g5bar)"/>' % y for y in S5_ROWS)
         + ''.join(poly([(727, y), (1187, y), (1207, y + 37.5), (1187, y + 75), (727, y + 75)], 'fill="url(#g5arr)"') for y in S5_ROWS))
S5_TX = [tx('ttl', 36, 120, 580, 'T5', tag='h1'), tx('hs5', 671, 78, 590, 'HS2'), tx('b18', 673, 153, 590, 'TL1', extra='color:#fff'),
         tx('h22', 92, 251, 500, 'HP', extra='color:var(--orange)'), tx('h22', 679, 251, 500, 'HP', extra='color:#fff')]
for y in S5_ROWS:
    S5_TX.append(tx('b18', 175, y + 20, 400, 'TT'))
    S5_TX.append(tx('b18', 753, y + 20, 400, 'TT', extra='color:#fff'))
SLIDE5 = content_slide(S5_SH, S5_TX)

# ---------- 6) الإنتاجية اليومية ----------
T.update({'h20w': (20, 25, 700, '#fff'), 'b15w': (15, 19.5, 400, '#fff')})
S6_SH = (poly([(614, 110), (917, 110), (917, 310), (878, 349), (653, 349), (614, 310)], 'fill="url(#g6a)"')
         + poly([(932, 110), (1234, 110), (1234, 310), (1195, 349), (971, 349), (932, 310)], 'fill="url(#g6b)"')
         + poly([(653, 364), (878, 364), (917, 403), (917, 603), (614, 603), (614, 403)], 'fill="url(#g6c)"')
         + poly([(971, 364), (1195, 364), (1234, 403), (1234, 603), (932, 603), (932, 403)], 'fill="url(#g6d)"')
         + '<path d="M588 305L640 355L588 409M640 355H1210M1262 305L1210 355L1262 409" fill="none" stroke="%s" stroke-width="1.2"/>' % NAVY
         + '<path d="M20 408H132M132 393V423M31 498H132M132 483V513M31 590H132M132 575V605" stroke="%s" stroke-width="1.4" fill="none"/>' % NAVY)
S6_TX = [tx('ttl', 36, 120, 580, 'T6', tag='h1'), tx('stm', 36, 233, 560, 'HS2'), tx('b18', 33, 319, 560, 'TL1'),
         tx('b18', 169, 391, 300, 'TT'), tx('b18', 169, 479, 300, 'TT'), tx('b18', 171, 572, 300, 'TT')]
for x, yh in ((644, 168), (963, 168), (644, 438), (963, 438)):
    S6_TX.append(tx('h20w', x, yh, 250, 'HP2'))
    S6_TX.append(tx('b15w', x, yh + 70, 260, 'TT'))
SLIDE6 = content_slide(S6_SH, S6_TX)

# ---------- 7) تحليل البيانات ----------
T.update({'h16': (16, 21, 700, '#000'), 'h21': (21, 27, 700, 'var(--navy)')})
S7_HEX = [(385, NAVY, 'cubes'), (563, CYAN, 'dev'), (740, ORANGE, 'layers'), (918, '#D3D3D3', 'chip')]
S7_X = (35, 346, 657, 968)
S7_SH = ('<rect x="50" y="178" width="219" height="120" fill="#E9E9E9"/><rect x="1033" y="178" width="219" height="120" fill="#E9E9E9"/>'
         + '<path d="M269 238H1033" stroke="%s" stroke-width="1.3"/>' % NAVY)
for cx, col, ic in S7_HEX:
    S7_SH += '<polygon points="%s" fill="#fff" stroke="%s" stroke-width="3"/>' % (hexpts(cx, 238, 80, 70), DARK)
    S7_SH += '<polygon points="%s" fill="%s"/>' % (hexpts(cx, 238, 62, 54), col)
    S7_SH += '<g style="--icbg:%s">%s</g>' % (col, icon(ic, cx - 15, 223, 30))
for x0 in S7_X:
    S7_SH += poly([(x0, 385), (x0 + 40, 345), (x0 + 263, 345), (x0 + 303, 385), (x0 + 303, 592), (x0, 592)], 'fill="url(#g7card)"')
    S7_SH += '<rect x="%d" y="345" width="134" height="15" fill="%s"/>' % (x0 + 84, NAVY)
    S7_SH += '<path d="M%d 542H%d" stroke="#C9C9C9" stroke-width="1.5"/>' % (x0 + 13, x0 + 290)
S7_TX = [title1(), tx('b19', 50, 221, 219, 'BOX', extra='text-align:center'), tx('b19', 1033, 221, 219, 'BOX', extra='text-align:center')]
for cx, col, ic in S7_HEX:
    S7_TX.append(tx('h16', cx - 90, 292, 180, 'HH', extra='text-align:center'))
for x0 in S7_X:
    S7_TX.append(tx('h21', x0, 411, 303, 'HP', extra='text-align:center'))
    S7_TX.append(tx('b16', x0, 449, 303, 'TL1A', extra='text-align:center'))
    S7_TX.append(tx('b16', x0 + 23, 515, 270, 'T2'))
    S7_TX.append(tx('b16', x0 + 23, 560, 270, 'T1'))
SLIDE7 = content_slide(S7_SH, S7_TX)

# ---------- 8) تبنّي التغيير ----------
T.update({'h20': (20, 25, 700, 'var(--navy)')})


def hexicon(cx, cy, ow, oh, iw, ih, col, ic, outer, isz=48):
    return ('<polygon points="%s" fill="#fff" stroke="%s" stroke-width="3"/>' % (hexpts(cx, cy, ow, oh), outer)
            + '<polygon points="%s" fill="%s"/>' % (hexpts(cx, cy, iw, ih), col)
            + '<g style="--icbg:%s">%s</g>' % (col, icon(ic, cx - isz / 2, cy - isz / 2, isz)))


S8_ROWS = (279, 398, 517)
S8_SH = ('<path d="M31 590C110 622 262 618 395 548S588 368 625 232" fill="none" stroke="%s" stroke-width="3"/>' % NAVY
         + '<path d="M615 243L625 227L634 244" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % NAVY
         + hexicon(145, 610, 114, 99, 92, 80, NAVY, 'aperture', DARK)
         + hexicon(392, 553, 115, 100, 92, 80, CYAN, 'disc', CYAN)
         + hexicon(573, 371, 115, 100, 92, 80, ORANGE, 'wifi', ORANGE, 40))
for y in S8_ROWS:
    S8_SH += poly([(716, y), (1215, y), (1215, y + 99), (716, y + 99), (692, y + 49.5)], 'fill="url(#g8row)"')
    S8_SH += poly([(722, y + 12), (785, y + 12), (800, y + 49.5), (785, y + 87), (722, y + 87), (707, y + 49.5)], 'fill="url(#g8badge)"')
S8_TX = [title1(), tx('stm26', 37, 222, 300, 'HS3'),
         tx('h20', 86, 400, 180, 'HP2'), tx('b16', 86, 471, 160, 'TT3'),
         tx('h20', 289, 358, 180, 'HP2', extra='color:var(--cyan)'), tx('b16', 289, 428, 160, 'TT3'),
         tx('h20', 439, 181, 180, 'HP2', extra='color:var(--orange)'), tx('b16', 438, 252, 160, 'TT3'),
         tx('h22', 711, 235, 400, 'HP')]
for i, y in enumerate(S8_ROWS):
    S8_TX.append('<p class="t num" style="top:%spx;inset-inline-start:707px;width:93px;text-align:center;font-size:22px">0%d</p>' % (y + 35, i + 1))
    S8_TX.append(tx('h18', 824, y + 21, 360, 'HP'))
    S8_TX.append(tx('b15', 824, y + 53, 360, 'TT'))
SLIDE8 = content_slide(S8_SH, S8_TX)

# ---------- 9) قيادة الفرق ----------
def arc(cx, cy, r, a0, a1):
    p0 = (cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    return 'M%.1f %.1fA%g %g 0 0 1 %.1f %.1f' % (p0[0], p0[1], r, r, p1[0], p1[1])


def gap_deg(r, half):  # نصف الفجوة بالدرجات لعرض نصفه half
    return math.degrees(math.asin(half / r))


R9, CX9, CY9 = 166, 655, 378
gv, gh = gap_deg(R9, 15), gap_deg(R9, 11.5)
ring = ''.join(arc(CX9, CY9, R9, a0, a1) for a0, a1 in [(-90 + gv, -gh), (gh, 90 - gv), (90 + gv, 180 - gh), (180 + gh, 270 - gv)])
go = gap_deg(133, 12)
oring = ''.join(arc(CX9, CY9, 133, a0, a1) for a0, a1 in [(-90 + go, -go), (go, 90 - go), (90 + go, 180 - go), (180 + go, 270 - go)])
y_top = CY9 - math.sqrt(R9 ** 2 - 15 ** 2)
x_side = CX9 - math.sqrt(R9 ** 2 - 11.5 ** 2)
S9_SH = ('<path d="%s" fill="none" stroke="%s" stroke-width="2"/>' % (ring, NAVY)
         + '<path d="%s" fill="none" stroke="%s" stroke-width="2.6"/>' % (oring, ORANGE)
         + '<path d="M640 0V%.1fM670 0V%.1fM640 %.1fV669M670 %.1fV669M65 367H%.1fM65 390H%.1fM%.1f 367H1245M%.1f 390H1245" fill="none" stroke="%s" stroke-width="2"/>' % (
             y_top, y_top, 2 * CY9 - y_top, 2 * CY9 - y_top, x_side, x_side, 2 * CX9 - x_side, 2 * CX9 - x_side, NAVY)
         + ''.join('<circle cx="%d" cy="%d" r="3.5" fill="%s"/>' % (x, y, NAVY) for x in (65, 1245) for y in (367, 390)))
S9_TX = [tx('ttl', 36, 120, 560, 'T9', tag='h1'),
         tx('h22', 553, 317, 200, 'HP2', extra='text-align:center'), tx('b17', 563, 395, 180, 'TT3', extra='text-align:center'),
         tx('h22', 141, 254, 300, 'HP', extra='text-align:end;color:var(--orange)'), tx('b18', 141, 302, 300, 'TT', extra='text-align:end'),
         tx('h22', 859, 254, 330, 'HP'), tx('b18', 859, 302, 330, 'TT'),
         tx('h22', 141, 425, 300, 'HP', extra='text-align:end;color:var(--cyan)'), tx('b18', 141, 473, 300, 'TT', extra='text-align:end'),
         tx('h22', 859, 425, 330, 'HP', extra='color:var(--gray)'), tx('b18', 859, 473, 330, 'TT')]
SLIDE9 = content_slide(S9_SH, S9_TX)

# ---------- 10) الأمن والخصوصية ----------
T.update({'h24c': (24, 29, 700, '#fff')})
S10_C = [(300, 'navy'), (628, 'orange'), (955, 'cyan')]
CARD = {'navy': (NAVY, '#fff', '#3B7DE6', '#8DB7F5', '#fff', NAVY, 'g10n'),
        'orange': (ORANGE, ORANGE, ORANGE, '#F5B98A', ORANGE, '#fff', 'g10o'),
        'cyan': (CYAN, CYAN, CYAN, '#8ADBF0', CYAN, '#fff', 'g10c')}
S10_SH = ''
for x0, k in S10_C:
    col, hcol, b1, b2, chk, chkbg, g = CARD[k]
    pts = [(x0, 202), (x0 + 258, 202), (x0 + 312, 256), (x0 + 312, 641), (x0 + 54, 641), (x0, 587)]
    if k == 'navy':
        S10_SH += poly(pts, 'fill="%s"' % NAVY)
    else:
        S10_SH += poly(pts, 'fill="#fff" stroke="%s" stroke-width="2.5"' % col)
    S10_SH += poly([(x0 + 11, 214), (x0 + 250, 214), (x0 + 298, 262), (x0 + 298, 300), (x0 + 11, 300)], 'fill="url(#%s)"' % g)
    S10_SH += '<rect x="%d" y="380" width="39" height="10" fill="%s"/><rect x="%d" y="380" width="14" height="10" fill="%s"/>' % (x0 + 30, b1, x0 + 69, b2)
    for y in (435, 491, 547):
        S10_SH += '<g style="--icbg:%s">%s</g>' % (chkbg, icon('check', x0 + 33, y - 11, 22, chk))
S10_TX = [title1(), tx('stm26', 37, 246, 260, 'HS1'),
          tx('b18', 72, 350, 200, 'TB'), tx('b18', 72, 438, 200, 'TB'), tx('b18', 74, 531, 200, 'TB')]
for x0, k in S10_C:
    col, hcol, b1, b2, chk, chkbg, g = CARD[k]
    body = 'color:#fff' if k == 'navy' else ''
    S10_TX.append(tx('h24c', x0 + 30, 248, 260, 'HP2', extra='color:%s' % hcol))
    S10_TX.append(tx('b18', x0 + 30, 324, 270, 'TT', extra=body))
    for y, key in ((429, 'T1'), (485, 'T2'), (541, 'T1')):
        S10_TX.append(tx('b15', x0 + 69, y, 235, key, extra=body))
SLIDE10 = content_slide(S10_SH, S10_TX)

# ---------- 11) أخطاء الذكاء الاصطناعي ----------
T.update({'n28': (28, 34, 400, 'var(--navy)')})
S11_C = [(61, NAVY, NAVY, 'g11n'), (355, CYAN, CYAN, 'g11c'), (644, ORANGE, ORANGE, 'g11o'), (941, '#D0D0D0', '#6B6B6B', 'g11g')]
S11_SH = ''
for x0, col, tcol, g in S11_C:
    S11_SH += poly([(x0, 186), (x0 + 271, 186), (x0 + 271, 355), (x0 + 296, 398), (x0 + 271, 441), (x0 + 271, 610), (x0, 610)], 'fill="url(#%s)"' % g)
    S11_SH += '<path d="M%d 186V355L%d 398L%d 441V610" fill="none" stroke="%s" stroke-width="2.5"/>' % (x0 + 271, x0 + 296, x0 + 271, col)
    S11_SH += '<rect x="%d" y="185" width="272" height="2.5" fill="url(#%sl)"/><rect x="%d" y="608.5" width="272" height="2.5" fill="url(#%sl)" opacity=".7"/>' % (x0, g, x0, g)
    S11_SH += '<path d="M%d 510H%d" stroke="#B9C1D0" stroke-width="1.2"/>' % (x0 + 11, x0 + 255)
S11_TX = [title1()]
for i, (x0, col, tcol, g) in enumerate(S11_C):
    S11_TX.append('<p class="t n28" style="top:%spx;inset-inline-start:%dpx;width:271px;text-align:center;color:%s">0%d</p>' % (top_of('n28', 236), x0, tcol, i + 1))
    S11_TX.append(tx('h22', x0, 301, 271, 'HP2', extra='text-align:center;color:%s' % tcol))
    S11_TX.append(tx('b18', x0 + 5, 378, 261, 'TTW', extra='text-align:center'))
    S11_TX.append(tx('b15', x0 + 21, 483, 240, 'T2'))
    S11_TX.append(tx('b15', x0 + 21, 528, 240, 'T1'))
SLIDE11 = content_slide(S11_SH, S11_TX)

# ---------- 12) الإنسان + الذكاء الاصطناعي ----------
T.update({'b15r': (15, 19.5, 400, '#fff')})
S12_Y = (65, 224, 383, 542)
S12_COL = ('#fff', CYAN, ORANGE, '#7FD3F0')
S12_SH = '<rect x="640" y="0" width="640" height="720" fill="%s"/>' % NAVY
for y, c in zip(S12_Y, S12_COL):
    S12_SH += '<rect x="678" y="%d" width="492" height="114" fill="none" stroke="%s" stroke-width="2.5"/>' % (y, c)
    S12_SH += '<path d="M907 %dH1152" stroke="#8FA5C8" stroke-width="1"/>' % (y + 57)
for y in (178, 337, 496):
    S12_SH += '<rect x="1071" y="%d" width="175" height="47" fill="url(#g12)" stroke="#fff" stroke-width="2"/>' % y
    S12_SH += icon('down', 1031, y + 8, 31)
S12_TX = [tx('ttl', 36, 120, 580, 'T12', tag='h1'), tx('stm26', 37, 256, 560, 'HS4'),
          tx('b18', 126, 370, 400, 'TT'), tx('b18', 126, 466, 400, 'TT'), tx('b18', 126, 565, 400, 'TT')]
for y in S12_Y:
    S12_TX.append(tx('h19', 693, y + 32, 200, 'HP2'))
    S12_TX.append(tx('b15r', 907, y + 30, 236, 'T2', extra='text-align:end'))
    S12_TX.append(tx('b15r', 907, y + 76, 236, 'T1', extra='text-align:end'))
for y in (178, 337, 496):
    S12_TX.append(tx('h19', 1071, y + 17, 175, 'TH', extra='text-align:center'))
SLIDE12 = content_slide(S12_SH, S12_TX)

# ---------- 13) مكتبة الأوامر ----------
T.update({'h24w': (24, 29, 700, '#fff')})
S13_X = (84, 359, 633, 907)
S13_SH = ('<path d="M31 430H1280" stroke="%s" stroke-width="1.5"/>' % NAVY
          + '<rect x="0" y="473" width="1280" height="174" fill="%s"/>' % NAVY)
for x0 in S13_X:
    S13_SH += poly([(x0, 316), (x0 + 16, 300), (x0 + 220, 300), (x0 + 236, 316), (x0 + 236, 392), (x0 + 138, 392), (x0 + 118, 405), (x0 + 98, 392), (x0, 392)], 'fill="url(#g13base)"')
    S13_SH += '<rect x="%d" y="398" width="20" height="32" fill="url(#g13stem)"/>' % (x0 + 108)
    S13_SH += '<rect x="%d" y="185" width="205" height="185" fill="#fff" filter="url(#shadow)"/>' % (x0 + 16)
for cx in (75, 476, 880):
    S13_SH += '<polygon points="%s" fill="%s" stroke="#8DB7F5" stroke-width="3"/>' % (hexpts(cx, 533, 84, 74), NAVY)
    S13_SH += '<polygon points="%s" fill="url(#g13hex)"/>' % hexpts(cx, 533, 64, 56)
S13_TX = [title1()]
for x0 in S13_X:
    S13_TX.append(tx('h20', x0 + 25, 212, 190, 'HP2'))
    S13_TX.append(tx('b15', x0 + 25, 290, 190, 'TT4'))
for x, xb in ((150, 145), (551, 545), (955, 950)):
    S13_TX.append(tx('h24w', x, 502, 280, 'HP2'))
    S13_TX.append(tx('b18', xb, 579, 300, 'TT', extra='color:#fff'))
SLIDE13 = content_slide(S13_SH, S13_TX)

# ---------- 14) أسئلة وأجوبة ----------
T.update({'lgd': (18, 23, 400, '#111'), 'qa': (150, 160, 700, 'var(--navy)'), 'q28': (28, 34, 700, '#000'),
          'n28l': (28, 34, 300, '#4EA0B8'), 'h20k': (20, 25, 700, '#000')})
S14_SH = (poly([(30, 42), (565, 42), (641, 118), (641, 686), (30, 686)], 'fill="url(#g14panel)"')
          + '<path d="M30 42H565L641 118" fill="none" stroke="url(#g14line)" stroke-width="2.5"/>'
          + '<path d="M30 686H641" fill="none" stroke="url(#g14line)" stroke-width="2.5"/>'
          + '<path d="M641 117V687" stroke="%s" stroke-width="2"/>' % NAVY
          + poly([(543, 0), (617, 0), (730, 110), (655, 110)], 'fill="%s"' % NAVY)
          + poly([(637, 0), (712, 0), (753, 42), (678, 42)], 'fill="%s"' % ORANGE)
          + poly([(0, 610), (113, 720), (0, 720)], 'fill="%s"' % NAVY)
          + '<path d="M18 606L98 686" stroke="#F6CFAF" stroke-width="1.5"/>'
          + '<path d="M826 43H1238V630L1180 686H670" fill="none" stroke="%s" stroke-width="2"/>' % NAVY
          + poly([(1224, 445), (1239, 445), (1239, 630), (1180, 687), (1150, 687), (1224, 615)], 'fill="%s"' % NAVY)
          + mini_hex(805, 43)
          + '<path d="M845 283H985M845 465H985" stroke="#C8C8C8" stroke-width="1"/>'
          + icon('logo', 71, 146, 58, CYAN))
S14_TX = [tx('lgd', 157, 165, 300, 'LOGO'), tx('qa', 72, 313, 560, 'QA', tag='h1'),
          tx('q28', 84, 500, 540, 'DQ'), tx('b19', 84, 571, 540, 'TL2', extra='line-height:25px')]
for i, y in enumerate((155, 336, 517)):
    S14_TX.append('<p class="t n28l" style="top:%spx;inset-inline-start:767px;width:60px">0%d</p>' % (top_of('n28l', y + 3), i + 1))
    S14_TX.append(tx('h20k', 845, y, 360, 'HP'))
    S14_TX.append(tx('b18', 845, y + 41, 360, 'TT'))
SLIDE14 = '\n    ' + deco(S14_SH) + '\n    ' + '\n    '.join(S14_TX) + '\n  '

# ---------- 15) شكرًا وتواصل ----------
T.update({'cow': (17, 23, 400, '#fff'), 'ty': (58, 70, 700, '#fff'), 'b19w': (19, 25, 400, '#fff'),
          'lgw': (18, 23, 400, '#fff'), 'h20c': (20, 25, 700, '#fff'), 'b18w': (18, 23, 400, '#fff')})
S15_SH = ('<rect width="1280" height="720" fill="url(#g15bg)"/>'
          + poly([(0, 0), (93, 0), (0, 90)], 'fill="%s"' % ORANGE)
          + poly([(505, 0), (580, 0), (538, 42), (462, 42)], 'fill="%s"' % ORANGE)
          + poly([(600, 0), (675, 0), (563, 110), (487, 110)], 'fill="#fff"')
          + poly([(660, 43), (1280, 43), (1280, 624), (1218, 686), (580, 686), (580, 123)], 'fill="url(#g15panel)"')
          + '<path d="M580 686V123L660 43H1280" fill="none" stroke="url(#g15top)" stroke-width="2.5"/>'
          + '<path d="M580 686H1218L1280 624" fill="none" stroke="url(#g15bot)" stroke-width="2.5"/>'
          + poly([(1280, 648), (1280, 720), (1208, 720)], 'fill="#1D3F92"')
          + poly([(1280, 690), (1280, 720), (1250, 720)], 'fill="%s"' % CYAN)
          + '<path d="M630 403H866M943 403H1180" stroke="#fff" stroke-opacity=".8" stroke-width="1"/>'
          + '<g style="--icbg:#1A7FA9">' + icon('mail', 632, 226, 36) + icon('phone', 942, 228, 34) + icon('globe', 635, 455, 34) + icon('city', 941, 455, 34) + '</g>'
          + icon('logo', 48, 526, 58, CYAN))
S15_TX = ['<p class="t cow" style="top:%spx;inset-inline-start:42px;width:480px">§CO§</p>' % top_of('cow', 152),
          tx('ty', 36, 222, 520, 'TY', tag='h1'), tx('b19w', 45, 404, 520, 'TL2'),
          tx('lgw', 128, 545, 300, 'LOGO'),
          tx('h20c', 633, 288, 280, 'EM'), tx('b18w', 633, 320, 290, 'T1'),
          tx('h20c', 948, 288, 280, 'CT'), tx('b18w', 948, 320, 290, 'T1'),
          tx('h20c', 640, 518, 280, 'WB'), tx('b18w', 640, 551, 290, 'T1'),
          tx('h20c', 948, 518, 280, 'WB'), tx('b18w', 948, 551, 290, 'T1')]
SLIDE15 = '\n    ' + deco(S15_SH) + '\n    ' + '\n    '.join(S15_TX) + '\n  '

SLIDES = [SLIDE1, SLIDE2, SLIDE3, SLIDE4, SLIDE5, SLIDE6, SLIDE7, SLIDE8, SLIDE9, SLIDE10, SLIDE11, SLIDE12, SLIDE13, SLIDE14, SLIDE15]

# ---------- CSS ----------
_css = []
AR_KEEP = {'ttl', 'ag', 'cvt', 'qa', 'ty', 'pct', 'dy', 'num', 'n28', 'n28l'}   # أحجام العناوين والأرقام تُضبط يدويًا
for k, (fs, lh, fw, col) in T.items():
    _css.append('  .t.%s { font-size: %spx; line-height: %spx; font-weight: %d; color: %s; }' % (k, fs, lh, fw, col))
    if k not in AR_KEEP:   # Tajawal أصغر بصريًا من Open Sans بالحجم نفسه
        _css.append('  html[lang="ar"] .t.%s { font-size: %spx; }' % (k, round(fs * 1.1, 1)))
STYLE = ("""  .deco { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; overflow: visible; }
  html[dir="rtl"] .deco { transform: scaleX(-1); }
  /* الأيقونات تُعاد إلى اتجاهها الأصلي داخل الطبقة المعكوسة */
  html[dir="rtl"] .deco .ic { transform: scaleX(-1); transform-box: fill-box; transform-origin: center; }
  .t { position: absolute; margin: 0; }
  .t.co, .t.cow { letter-spacing: 3.6px; white-space: nowrap; }
  .t.lg, .t.lgd, .t.lgw { letter-spacing: 2.6px; text-transform: uppercase; }
  .t.dm { letter-spacing: 4px; } .t.dy { letter-spacing: 3px; }
  .t.cvs { letter-spacing: 2.4px; }
  .t.ttl, .t.ag, .t.cvt { letter-spacing: -0.2px; }
  .t.qa { letter-spacing: -2px; }
  html[lang="ar"] .t { letter-spacing: 0 !important; }
  html[lang="ar"] .t.ttl, html[lang="ar"] .t.ag, html[lang="ar"] .t.cvt, html[lang="ar"] .t.ty, html[lang="ar"] .t.qa { font-weight: 800; }
  .s1 .t.cvt, .s2 .t.ag, .t.ttl { white-space: nowrap; }
  /* Open Sans بعرض متغيّر يقترب من عرض Segoe UI في الأصل */
  html[lang="en"] .t { font-stretch: 96%; }
  html[lang="en"] .t.ttl, html[lang="en"] .t.ag { font-stretch: 84%; }
  html[lang="en"] .t.cvt, html[lang="en"] .t.qa, html[lang="en"] .t.ty, html[lang="en"] .t.stm, html[lang="en"] .t.stm26 { font-stretch: 98%; }
  html[lang="en"] .t.co, html[lang="en"] .t.cow { font-stretch: 100%; letter-spacing: 4.1px; }
  html[lang="ar"] .t.ttl { font-size: 46px; line-height: 52px; }
  html[lang="ar"] .t.cvt { font-size: 52px; line-height: 70px; }
  html[lang="ar"] .t.ag { font-size: 56px; }
"""
         + '\n'.join(_css))

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="cvbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1C99B3"/><stop offset=".45" stop-color="#1878A7"/><stop offset="1" stop-color="#0F3F88"/></linearGradient>'
               '<linearGradient id="cvpanel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B93B6"/><stop offset=".75" stop-color="#1A78AE"/><stop offset="1" stop-color="#1F5EA6"/></linearGradient>'
               '<linearGradient id="cvtri" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A9FD6"/><stop offset="1" stop-color="#1B3F9C"/></linearGradient>'
               '<linearGradient id="gnv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BED4F6"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="gor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FAE0CD"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="gcy" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D4F0F9"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="g5head" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0F3E88"/><stop offset=".45" stop-color="#0A3270"/><stop offset=".8" stop-color="#012049"/><stop offset="1" stop-color="#011B40"/></linearGradient>'
               '<linearGradient id="g5bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E5E5E5"/></linearGradient>'
               '<linearGradient id="g5arr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0F3E88"/><stop offset=".75" stop-color="#012152"/><stop offset="1" stop-color="#001C43"/></linearGradient>'
               '<linearGradient id="g6a" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D2D2D4"/><stop offset=".5" stop-color="#8A8FA3"/><stop offset="1" stop-color="#26346A"/></linearGradient>'
               '<linearGradient id="g6b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2CBCDE"/><stop offset=".55" stop-color="#1D88BE"/><stop offset="1" stop-color="#0F3E88"/></linearGradient>'
               '<linearGradient id="g6c" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0F3E88"/><stop offset=".5" stop-color="#1D88BE"/><stop offset="1" stop-color="#2CBCDE"/></linearGradient>'
               '<linearGradient id="g6d" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D2D2D4"/><stop offset=".5" stop-color="#8A8FA3"/><stop offset="1" stop-color="#1E2D64"/></linearGradient>'
               '<linearGradient id="g7card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFD5F7"/><stop offset=".55" stop-color="#E4EDFB"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="g8row" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#CDECF7"/><stop offset=".6" stop-color="#E9F7FC"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="g8badge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E2F4FB"/><stop offset="1" stop-color="#F7FCFE"/></linearGradient>'
               '<linearGradient id="g10n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3C7FE9"/><stop offset="1" stop-color="#0F3E88"/></linearGradient>'
               '<linearGradient id="g10o" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6C6A1"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="g10c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A2E0F1"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="g11n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BED4F6"/><stop offset=".75" stop-color="#F2F6FD"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="g11c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D1EFF8"/><stop offset=".75" stop-color="#F3FBFE"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="g11o" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBDEC8"/><stop offset=".75" stop-color="#FEF6F0"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="g11g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E6E6E6"/><stop offset=".75" stop-color="#F7F7F7"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="g11nl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0F3E88" stop-opacity="0"/><stop offset="1" stop-color="#0F3E88"/></linearGradient>'
               '<linearGradient id="g11cl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2CBCDE" stop-opacity="0"/><stop offset="1" stop-color="#2CBCDE"/></linearGradient>'
               '<linearGradient id="g11ol" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#EF8328" stop-opacity="0"/><stop offset="1" stop-color="#EF8328"/></linearGradient>'
               '<linearGradient id="g11gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#D0D0D0" stop-opacity="0"/><stop offset="1" stop-color="#D0D0D0"/></linearGradient>'
               '<linearGradient id="g12" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2CBCDE"/><stop offset="1" stop-color="#3B7DE6"/></linearGradient>'
               '<linearGradient id="g13base" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2CBCDE"/><stop offset=".55" stop-color="#1F86C0"/><stop offset="1" stop-color="#0F3E88"/></linearGradient>'
               '<linearGradient id="g13stem" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FD3F0"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="g13hex" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#8EDCF1"/></linearGradient>'
               '<linearGradient id="g14panel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#BFD4F7"/></linearGradient>'
               '<linearGradient id="g14line" gradientUnits="userSpaceOnUse" x1="30" y1="0" x2="641" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".45" stop-color="#F7C7A3"/><stop offset=".78" stop-color="#EF8328"/><stop offset=".88" stop-color="#7FD3F0"/><stop offset="1" stop-color="#2C78C8"/></linearGradient>'
               '<linearGradient id="g15bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1C96B1"/><stop offset=".55" stop-color="#1873A6"/><stop offset="1" stop-color="#11468F"/></linearGradient>'
               '<linearGradient id="g15panel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2CBCDE" stop-opacity="0"/><stop offset=".55" stop-color="#2CBCDE" stop-opacity=".12"/><stop offset="1" stop-color="#2CBCDE" stop-opacity=".95"/></linearGradient>'
               '<linearGradient id="g15top" gradientUnits="userSpaceOnUse" x1="580" y1="0" x2="1280" y2="0"><stop offset="0" stop-color="#2CBCDE"/><stop offset=".2" stop-color="#7FD3F0"/><stop offset=".3" stop-color="#E9A065"/><stop offset=".7" stop-color="#F3D2B5"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="g15bot" gradientUnits="userSpaceOnUse" x1="580" y1="0" x2="1280" y2="0"><stop offset="0" stop-color="#2CBCDE"/><stop offset=".4" stop-color="#E9A065"/><stop offset=".75" stop-color="#7FD3F0"/><stop offset="1" stop-color="#2CBCDE"/></linearGradient>'
               '<filter id="shadow" x="-10%" y="-10%" width="125%" height="125%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#000" flood-opacity=".22"/></filter>'
               '</defs>')

HP_EN = 'Heading Placeholder'
STR = {
    'en': {
        'CO': 'YOUR COMPANY NAME HERE', 'HP': HP_EN, 'HP2': 'Heading<br>Placeholder',
        'T1': 'Insert your desired text here.', 'T2': 'This is a sample text.',
        'TT': 'Insert your desired text here.<br>This is a sample text.',
        'TL1': 'Insert your desired text here. This is a sample text.',
        'TL1A': 'Insert your desired text here.',
        'TL2': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'TT3': 'Insert your desired<br>text here. This is a<br>sample text.',
        'TT4': 'Insert your desired text<br>here. This is a sample<br>text.',
        'TTW': 'Insert your desired text<br>here. This is a sample text.',
        'TB': 'Insert your desired<br>text here.',
        'BOX': 'Insert your desired text<br>here.',
        'HS1': 'Insert your heading<br>statement here.',
        'HS2': 'Insert your heading statement here.<br>This is a sample text.',
        'HS3': 'Insert your heading<br>statement here. This is<br>a sample text.',
        'HS4': 'Insert your heading statement here.<br>A brief statement about your topic.',
        'HH': 'HEADING HERE', 'TH': 'Text Here',
        'LOGO': 'YOUR COMPANY<br>LOGO HERE', 'MONTH': 'MONTH', 'YEAR': 'YEAR',
        'CVT': 'CORPORATE AI<br>TRAINING', 'CVS': 'PRESENTATION TEMPLATE',
        'CVB': 'Insert your desired text here.<br>This is a sample text.',
        'AG1': 'OUR AGENDA', 'AG2': 'FOR TODAY',
        'TTL': '', 'P1': '64%', 'P2': '60%', 'P3': '44%',
        'T5': 'MASTERING THE<br>PERFECT PROMPT', 'T6': 'AI FOR DAILY<br>PRODUCTIVITY &amp; TASKS',
        'T9': 'LEADING AI-DRIVEN<br>TEAMS', 'T12': 'HUMAN + AI: DESIGNING<br>THE WORKFLOW',
        'QA': 'Q&amp;A', 'DQ': 'DO YOU HAVE ANY QUESTIONS?',
        'TY': 'Thank You<br>Connect With Us', 'EM': 'EMAIL', 'CT': 'CONTACT', 'WB': 'WEBSITE',
    },
    'ar': {
        'CO': 'اسم شركتك هنا', 'HP': 'عنوان نائب', 'HP2': 'عنوان<br>نائب',
        'T1': 'أدخل النص المطلوب هنا.', 'T2': 'هذا نص توضيحي.',
        'TT': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'TL1': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'TL1A': 'أدخل النص المطلوب هنا.',
        'TL2': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'TT3': 'أدخل النص المطلوب<br>هنا. هذا نص<br>توضيحي.',
        'TT4': 'أدخل النص المطلوب<br>هنا. هذا نص<br>توضيحي.',
        'TTW': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'TB': 'أدخل النص المطلوب<br>هنا.',
        'BOX': 'أدخل النص المطلوب<br>هنا.',
        'HS1': 'أدخل عبارة العنوان<br>هنا.',
        'HS2': 'أدخل عبارة العنوان هنا.<br>هذا نص توضيحي.',
        'HS3': 'أدخل عبارة العنوان<br>هنا. هذا نص<br>توضيحي.',
        'HS4': 'أدخل عبارة العنوان هنا.<br>عبارة موجزة عن موضوعك.',
        'HH': 'العنوان هنا', 'TH': 'النص هنا',
        'LOGO': 'شعار<br>شركتك هنا', 'MONTH': 'الشهر', 'YEAR': 'السنة',
        'CVT': 'تدريب المؤسسات على<br>الذكاء الاصطناعي', 'CVS': 'قالب عرض تقديمي',
        'CVB': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'AG1': 'جدول أعمالنا', 'AG2': 'لهذا اليوم',
        'TTL': '', 'P1': '<bdi dir="ltr">64%</bdi>', 'P2': '<bdi dir="ltr">60%</bdi>', 'P3': '<bdi dir="ltr">44%</bdi>',
        'T5': 'إتقان صياغة<br>الأمر المثالي', 'T6': 'الذكاء الاصطناعي للإنتاجية<br>والمهام اليومية',
        'T9': 'قيادة الفرق المدعومة<br>بالذكاء الاصطناعي', 'T12': 'الإنسان + الذكاء الاصطناعي:<br>تصميم سير العمل',
        'QA': 'س &amp; ج', 'DQ': 'هل لديكم أي أسئلة؟',
        'TY': 'شكرًا لكم<br>تواصلوا معنا', 'EM': 'البريد الإلكتروني', 'CT': 'الهاتف', 'WB': 'الموقع الإلكتروني',
    },
}

# عناوين الشرائح ذات السطر الواحد: رمز مستقل لكل شريحة بدل TTL
ONE_LINE = {3: ('T3', 'AI IN THE WORKPLACE', 'الذكاء الاصطناعي في بيئة العمل'),
            4: ('T4', 'HOW AI WORKS', 'كيف يعمل الذكاء الاصطناعي'),
            7: ('T7', 'ANALYZING DATA WITHOUT BEING A TECH EXPERT', 'تحليل البيانات دون أن تكون خبيرًا تقنيًا'),
            8: ('T8', 'EMBRACING CHANGE AND UPSKILLING CULTURE', 'تبنّي التغيير وثقافة تطوير المهارات'),
            10: ('T10', 'AI SECURITY, PRIVACY, AND CORPORATE RULES', 'أمن الذكاء الاصطناعي والخصوصية وقواعد المؤسسة'),
            11: ('T11', 'SPOTTING AI MISTAKES AND "HALLUCINATIONS"', 'اكتشاف أخطاء الذكاء الاصطناعي و«الهلوسات»'),
            13: ('T13', 'BUILDING A COMPANY PROMPT LIBRARY', 'بناء مكتبة أوامر خاصة بالشركة')}
for n, (k, en, ar) in ONE_LINE.items():
    SLIDES[n - 1] = SLIDES[n - 1].replace('§TTL§', '§%s§' % k, 1)
    STR['en'][k] = en
    STR['ar'][k] = ar
del STR['en']['TTL'], STR['ar']['TTL']

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'hr', 'icon': '🤖',
    'name': 'تدريب المؤسسات على الذكاء الاصطناعي', 'nameEn': 'Corporate AI Training',
    'description': 'خمس عشرة شريحة لبرنامج تدريب مؤسسي على الذكاء الاصطناعي: أعمال، أوامر، إنتاجية، بيانات، قيادة، أمن، أخطاء',
    'descriptionEn': '15 slides for a corporate AI training program: agenda, prompts, productivity, data, leadership, security, Q&A',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'الذكاء الاصطناعي في بيئة العمل (نسب)', 'titleEn': 'AI in the Workplace (percentages)', 'needsData': True},
        {'title': 'كيف يعمل الذكاء الاصطناعي', 'titleEn': 'How AI Works'},
        {'title': 'إتقان صياغة الأمر المثالي', 'titleEn': 'Mastering the Perfect Prompt'},
        {'title': 'الذكاء الاصطناعي للإنتاجية والمهام اليومية', 'titleEn': 'AI for Daily Productivity & Tasks'},
        {'title': 'تحليل البيانات دون خبرة تقنية', 'titleEn': 'Analyzing Data Without Being a Tech Expert'},
        {'title': 'تبنّي التغيير وثقافة تطوير المهارات', 'titleEn': 'Embracing Change and Upskilling Culture'},
        {'title': 'قيادة الفرق المدعومة بالذكاء الاصطناعي', 'titleEn': 'Leading AI-Driven Teams'},
        {'title': 'الأمن والخصوصية وقواعد المؤسسة', 'titleEn': 'AI Security, Privacy, and Corporate Rules'},
        {'title': 'اكتشاف الأخطاء والهلوسات', 'titleEn': 'Spotting AI Mistakes and Hallucinations'},
        {'title': 'الإنسان + الذكاء الاصطناعي: سير العمل', 'titleEn': 'Human + AI: Designing the Workflow'},
        {'title': 'بناء مكتبة أوامر للشركة', 'titleEn': 'Building a Company Prompt Library'},
        {'title': 'أسئلة وأجوبة', 'titleEn': 'Q&A'},
        {'title': 'شكرًا وتواصل', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وطبقات SVG (الإطار والسداسيات والبطاقات) وغيّر النصوص والأرقام فقط؛ نسب شريحة «الذكاء الاصطناعي في بيئة العمل» نصوص تُعدَّل مباشرة.',
}
