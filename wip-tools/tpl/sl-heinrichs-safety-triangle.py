# -*- coding: utf-8 -*-
# نموذج «مثلث هاينريش للسلامة»: ست شرائح بالتخطيط نفسه — هرم من خمس طبقات بين شريطين مائلين
# (المؤشرات المتأخرة والاستباقية) مع تعليق لكل طبقة؛ الشريحة الأولى تُبرز الكل، والبقية تُبرز طبقة واحدة من القمة إلى القاعدة.
KEY = 'sl-heinrichs-safety-triangle'
TITLE = {'ar': 'مثلث هاينريش للسلامة', 'en': "Heinrich's Safety Triangle"}
COMMENT = 'نموذج «مثلث هاينريش للسلامة»: عنوان أعلى، هرم SVG بخمس طبقات مدوّرة الزوايا، شريطان مائلان بتدرّج ونص مُدار، وتعليقات بخط واصل. الصنف on على الطبقة يلوّنها ويُظهر تعليقها.'
VARS = ('--ink: #262626; --ink-2: #404040; --accent: #E45A35; --bg: #FFFFFF; --off: #F2F2F2; --line: #F3CFC5;'
        ' --c1: #E45A35; --c2: #EDB247; --c3: #8CB74C; --c4: #5FB7A1; --c5: #558ED5;')

# هندسة الطبقات: (أعلى، أسفل، مركز الارتفاع، نصف العرض عند المركز، نصف قطر التدوير، مركز النص)
CX, SLOPE = 639.5, 0.575
LAYERS = [
    (130, 256, 190, 42.5, 14, 220),
    (261, 359, 300, 103.5, 10, 311),
    (363, 462, 414, 166.5, 10, 414),
    (466, 565, 516, 221.5, 10, 517),
    (568, 668, 618, 277.5, 10, 619),
]
SEC = (1 + SLOPE * SLOPE) ** 0.5


def layer_points(i):
    """نقاط المضلّع الداخلي؛ التدوير يأتي من حدّ بعرض 2r ووصلات مستديرة."""
    yt, yb, yc, hw, r, _ = LAYERS[i]
    hw_at = lambda y: hw + SLOPE * (y - yc) - r * SEC
    b = yb - r
    if i == 0:  # المثلث العلوي
        y0 = yc - (hw - r * SEC) / SLOPE
        pts = [(CX, y0), (CX + hw_at(b), b), (CX - hw_at(b), b)]
    else:
        t = yt + r
        pts = [(CX - hw_at(t), t), (CX + hw_at(t), t), (CX + hw_at(b), b), (CX - hw_at(b), b)]
    return ' '.join('%.1f,%.1f' % p for p in pts), r


def pyramid():
    out = ['<svg class="pyr" viewBox="0 0 1280 720" aria-hidden="true">']
    for i in range(5):
        pts, r = layer_points(i)
        out.append('<polygon class="ly ly%d" points="%s" stroke-width="%d"/>' % (i + 1, pts, 2 * r))
    out.append('</svg>')
    return ''.join(out)


# الشريطان المائلان وخطوط التعليقات (غير متماثلة فتُعكس في العربية)
DECO = ('<svg class="deco" viewBox="0 0 1280 720" aria-hidden="true">'
        '<polygon fill="url(#hg-lag)" points="562,109 591,102 597,129 297,669 263,650"/>'
        '<polygon fill="url(#hg-lead)" points="677,112 709,94 1008,631 1000,658 974,651"/>'
        '<line class="ln ln1" x1="693" y1="186" x2="808" y2="186"/>'
        '<line class="ln ln2" x1="415" y1="311" x2="530" y2="311"/>'
        '<line class="ln ln3" x1="805" y1="412" x2="922" y2="412"/>'
        '<line class="ln ln4" x1="318" y1="516" x2="420" y2="516"/>'
        '<line class="ln ln5" x1="918" y1="619" x2="1010" y2="619"/>'
        '</svg>')

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="hg-lag" gradientUnits="userSpaceOnUse" x1="0" y1="105" x2="0" y2="650"><stop offset="0" stop-color="#F3BBAB"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
               '<linearGradient id="hg-lead" gradientUnits="userSpaceOnUse" x1="0" y1="100" x2="0" y2="460"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#BAD2EE"/></linearGradient>'
               '</defs>')

STYLE = """  .ttl { position: absolute; top: 38px; inset-inline-start: 64px; margin: 0; font-size: 41px; font-weight: 400; line-height: 1.3; color: var(--ink); white-space: nowrap; }
  .deco, .pyr { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .deco { transform: scaleX(-1); }
  .ln { stroke: var(--line); stroke-width: 2.5; display: none; }
  .ly { fill: var(--off); stroke: var(--off); stroke-linejoin: round; }
  .ly1.on { fill: var(--c1); stroke: var(--c1); } .ly2.on { fill: var(--c2); stroke: var(--c2); } .ly3.on { fill: var(--c3); stroke: var(--c3); }
  .ly4.on { fill: var(--c4); stroke: var(--c4); } .ly5.on { fill: var(--c5); stroke: var(--c5); }
  /* نص الشريطين: يُدار بزاوية الشريط، وتنعكس الزاوية في العربية مع انعكاس الموضع */
  .rib { position: absolute; width: 440px; height: 26px; margin: 0; line-height: 26px; text-align: center; font-size: 20px; font-weight: 400; color: #111; white-space: nowrap; letter-spacing: .1px; }
  .rib-lag { top: 349px; inset-inline-start: 225px; transform: rotate(-61deg); }
  .rib-lead { top: 373px; inset-inline-start: 631px; transform: rotate(61deg); }
  html[dir="rtl"] .rib-lag { transform: rotate(61deg); } html[dir="rtl"] .rib-lead { transform: rotate(-61deg); }
  html[lang="ar"] .rib { font-size: 19px; font-weight: 500; padding-top: 3px; }
  /* تسميات الطبقات */
  .lab { position: absolute; inset-inline-start: 490px; width: 300px; margin: 0; text-align: center; font-size: 22px; font-weight: 700; line-height: 29px; color: var(--ink-2); }
  .lab.on { color: #fff; }
  .lab1 { top: 205px; } .lab2 { top: 282px; } .lab3 { top: 399px; } .lab4 { top: 502px; } .lab5 { top: 604px; }
  html[lang="ar"] .lab { font-size: 23px; padding-top: 4px; }
  /* التعليقات */
  .co { position: absolute; margin: 0; font-size: 17.5px; line-height: 23px; color: var(--ink-2); white-space: nowrap; display: none; }
  .co.on, .ln.on { display: block; }
  .co1 { top: 167px; inset-inline-start: 825px; } .co3 { top: 391px; inset-inline-start: 944px; } .co5 { top: 593px; inset-inline-start: 1034px; }
  .co2 { top: 288px; inset-inline-end: 897px; text-align: end; } .co4 { top: 488px; inset-inline-end: 991px; text-align: end; }
  html[lang="ar"] .co { font-size: 18px; line-height: 24px; }"""


def slide(on):  # on: مجموعة أرقام الطبقات المُبرزة (1 القمة)
    g = lambda n: ' on' if n in on else ''
    pyr = pyramid()
    for n in range(1, 6):
        pyr = pyr.replace('class="ly ly%d"' % n, 'class="ly ly%d%s"' % (n, g(n)))
    deco = DECO
    for n in range(1, 6):
        deco = deco.replace('class="ln ln%d"' % n, 'class="ln ln%d%s"' % (n, g(n)))
    h = ['\n    <h1 class="ttl">§TTL§</h1>', deco, pyr,
         '<p class="rib rib-lag">§LAG§</p>', '<p class="rib rib-lead">§LEAD§</p>']
    for n in range(1, 6):
        h.append('<p class="lab lab%d%s">§L%d§</p>' % (n, g(n), n))
    for n in range(1, 6):
        h.append('<p class="co co%d%s">§C%d§</p>' % (n, g(n), n))
    return '\n    '.join(h) + '\n  '


SLIDES = [slide({1, 2, 3, 4, 5})] + [slide({n}) for n in range(1, 6)]

CO_R = 'You can edit this text.<br>This text can be edited.'
CO_L = 'You can edit this text. This<br>text can be edited.'
CO_AR = 'يمكنك تعديل هذا النص.<br>هذا النص قابل للتعديل.'
STR = {
    'en': {'TTL': "Heinrich's Safety Triangle PowerPoint Template",
           'LAG': 'LAGGING INDICATORS OF SAFETY RISKS', 'LEAD': 'LEADING INDICATORS OF SAFETY RISK',
           'L1': 'Fatality', 'L2': 'Lost Time/<br>Serious Injury', 'L3': 'Minor Injury', 'L4': 'Near Miss', 'L5': 'Unsafe Acts',
           'C1': CO_R, 'C2': CO_L, 'C3': CO_R, 'C4': CO_L, 'C5': CO_R},
    'ar': {'TTL': 'قالب مثلث هاينريش للسلامة',
           'LAG': 'المؤشرات المتأخرة لمخاطر السلامة', 'LEAD': 'المؤشرات الاستباقية لمخاطر السلامة',
           'L1': 'وفاة', 'L2': 'انقطاع عن العمل/<br>إصابة جسيمة', 'L3': 'إصابة طفيفة', 'L4': 'حادث وشيك', 'L5': 'تصرفات غير آمنة',
           'C1': CO_AR, 'C2': CO_AR, 'C3': CO_AR, 'C4': CO_AR, 'C5': CO_AR},
}

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'ops', 'icon': '⚠️',
    'name': 'مثلث هاينريش للسلامة', 'nameEn': "Heinrich's Safety Triangle",
    'description': 'ست شرائح لهرم هاينريش للسلامة بخمس طبقات ومؤشرات متأخرة واستباقية: نظرة عامة ثم إبراز كل طبقة',
    'descriptionEn': "Six slides of Heinrich's 5-level safety pyramid with lagging/leading indicators: overview, then each level",
    'sections': [
        {'title': 'المثلث كاملًا', 'titleEn': 'Full Triangle', 'needsData': False},
        {'title': 'وفاة', 'titleEn': 'Fatality', 'needsData': False},
        {'title': 'انقطاع عن العمل / إصابة جسيمة', 'titleEn': 'Lost Time / Serious Injury', 'needsData': False},
        {'title': 'إصابة طفيفة', 'titleEn': 'Minor Injury', 'needsData': False},
        {'title': 'حادث وشيك', 'titleEn': 'Near Miss', 'needsData': False},
        {'title': 'تصرفات غير آمنة', 'titleEn': 'Unsafe Acts', 'needsData': False},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ الهرم والشريطان رسوم SVG، والصنف on يحدد الطبقة المُبرزة وتعليقها وخطها في كل شريحة.',
}
