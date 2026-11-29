# -*- coding: utf-8 -*-
# نموذج «سلّم الاستدلال»: ست شرائح بالتخطيط نفسه — سلّم من خمس منصّات وأشرطة مائلة «الخطوة 01…05» ينتهي بسهم صاعد،
# بين شريطين أفقيين (السياقات والافتراضات والقيم أعلى، والبيانات المتاحة أسفل). الأولى تُلوّن الخطوات كلها، والبقية تُبرز خطوة واحدة.
KEY = 'sl-ladder-of-inference-model'
TITLE = {'ar': 'قالب نموذج سلّم الاستدلال', 'en': 'Ladder of Inference Model'}
COMMENT = 'نموذج «سلّم الاستدلال»: عنوان، شريطان رماديان أعلى وأسفل، وسلّم SVG من خمس منصّات وأشرطة مائلة وسهم أخير، مع أسهم نزول رمادية وتسميات الخطوات وأيقوناتها. الصنف on يُبرز الخطوة بلونها وأيقونتها.'
VARS = '--ink: #262626; --accent: #006DEC; --bg: #FFFFFF; --gray-ic: #BBBBBB;'

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .ttl { position: absolute; top: 40px; inset-inline-start: 64px; margin: 0; font-size: 41.5px; font-weight: 400; line-height: 1.2; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .ttl { font-weight: 500; top: 38px; }
  /* الشريطان الأفقيان: تدرّج من الأغمق في جهة البداية */
  .bar { position: absolute; inset-inline-start: 33px; width: 1214px; border-radius: 8px; background: linear-gradient(90deg, #D9D9D9, #F2F2F2); display: grid; place-items: center; margin: 0; font-size: 20px; font-weight: 700; color: var(--ink); word-spacing: 4px; }
  html[dir="rtl"] .bar { background: linear-gradient(270deg, #D9D9D9, #F2F2F2); word-spacing: 6px; font-size: 20px; }
  .bar.top { top: 116px; height: 44px; } .bar.bot { top: 632px; height: 45px; }
  /* السلّم كاملًا في SVG واحد بحجم الإطار؛ يُعكس أفقيًا في العربية */
  .lad { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }
  html[dir="rtl"] .lad { transform: scaleX(-1); }
  .lad .dn { stroke: #BFBFBF; stroke-width: 3; fill: none; } .lad .hd { fill: #BFBFBF; }
  .lad .pf { fill: url(#lpf); } .lad .sd { fill: #000; opacity: .055; }
  .lad .rb { fill: url(#lrg); } .lad .fd { fill: #848484; }
  .lad .st1.on .rb { fill: url(#lr1); } .lad .st1.on .fd { fill: #002142; }
  .lad .st2.on .rb { fill: url(#lr2); } .lad .st2.on .fd { fill: #003777; }
  .lad .st3.on .rb { fill: url(#lr3); } .lad .st3.on .fd { fill: #004FA2; }
  .lad .st4.on .rb { fill: url(#lr4); } .lad .st4.on .fd { fill: #1A63CD; }
  .lad .st5.on .rb { fill: url(#lr5); } .lad .st5.on .fd { fill: #0080AE; }
  /* تسميات الأشرطة المائلة: صندوق ثابت يُدار حول مركزه، والزاوية تنعكس في العربية */
  .stp { position: absolute; width: 140px; height: 24px; margin: 0; text-align: center; color: #fff; font-size: 18px; font-weight: 400; line-height: 24px; letter-spacing: .6px; white-space: nowrap; transform: rotate(-66.1deg); }
  html[dir="rtl"] .stp { transform: rotate(66.1deg); letter-spacing: 0; font-size: 17px; font-weight: 500; }
  .stp1 { top: 500px; inset-inline-start: 204px; } .stp2 { top: 436px; inset-inline-start: 428px; } .stp3 { top: 366px; inset-inline-start: 655px; }
  .stp4 { top: 295px; inset-inline-start: 874px; } .stp5 { top: 238px; inset-inline-start: 1088px; }
  /* تسميات الخطوات */
  .lb { position: absolute; width: 200px; margin: 0; text-align: center; font-size: 17.5px; font-weight: 700; line-height: 20px; color: var(--ink); }
  html[lang="ar"] .lb { font-size: 19px; line-height: 21px; }
  .lb1 { top: 450px; inset-inline-start: 44px; } .lb2 { top: 367px; inset-inline-start: 310px; } .lb3 { top: 286px; inset-inline-start: 540px; }
  .lb4 { top: 210px; inset-inline-start: 768px; } .lb5 { top: 353px; inset-inline-start: 927px; } .lb6 { top: 460px; inset-inline-start: 1136px; width: 120px; }
  /* الأيقونات: رمادية، وبلونها الأصلي عند الإبراز */
  .ic { position: absolute; color: var(--gray-ic); }
  .ic svg { width: 100%; height: 100%; display: block; }
  .ic1 { top: 530px; inset-inline-start: 108px; width: 67px; height: 48px; } .ic1.on { color: #EFD15C; }
  .ic2 { top: 445px; inset-inline-start: 350px; width: 67px; height: 67px; } .ic2.on { color: #EBA9B3; }
  .ic3 { top: 377px; inset-inline-start: 577px; width: 68px; height: 68px; } .ic3.on { color: #A870A4; }
  .ic4 { top: 312px; inset-inline-start: 804px; width: 64px; height: 64px; } .ic4.on { color: #8CB8DC; }
  .ic5 { top: 245px; inset-inline-start: 1020px; width: 70px; height: 68px; } .ic5.on { color: #BFD8D0; }"""

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="lpf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3F3F3"/><stop offset="1" stop-color="#D8D8D8"/></linearGradient>'
               '<linearGradient id="lrg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C1C1C1"/><stop offset="1" stop-color="#BABABA"/></linearGradient>'
               '<linearGradient id="lr1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#003E79"/><stop offset="1" stop-color="#002E5C"/></linearGradient>'
               '<linearGradient id="lr2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0053A3"/><stop offset="1" stop-color="#004C94"/></linearGradient>'
               '<linearGradient id="lr3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#006DEC"/><stop offset="1" stop-color="#0052B5"/></linearGradient>'
               '<linearGradient id="lr4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B96FF"/><stop offset="1" stop-color="#036FED"/></linearGradient>'
               '<linearGradient id="lr5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#01B0F1"/><stop offset="1" stop-color="#029ED7"/></linearGradient>'
               '</defs>')

# هندسة السلّم (إحداثيات الأصل 1280×720): ميل الأشرطة k = Δx/Δy، عرضها W
K, W = 0.443, 44
RIB = [(411, 296.5, 621), (345, 522, 553), (274.5, 749, 487), (204, 967.5, 416), (160, 1176, 346)]  # (أعلى، يسار الحافة عند الأعلى، أسفل)
PLAT = [(498, 608), (426, 537), (361, 471), (290, 400), (220, 330)]  # (أعلى، أسفل) لكل منصّة


def xl(i, y):  # الحافة اليسرى للشريط i عند الارتفاع y
    t, l, _ = RIB[i]
    return l - K * (y - t)


def pts(*p):
    return ' '.join('%.1f,%.1f' % q for q in p)


def platforms():
    out = []
    for i, (t, b) in enumerate(PLAT):
        rc = lambda y: xl(i, y) + W / 2  # المنصّة تنتهي عند منتصف شريطها
        if i == 0:
            left = [(72, t), (33, b)]
        else:
            left = [(xl(i - 1, t) + W / 2, t), (xl(i - 1, b) + W / 2, b)]
        out.append('<polygon class="pf" points="%s"/>' % pts(left[0], (rc(t), t), (rc(b), b), left[1]))
        # شريطا ظل رفيعان عند طرفي المنصّة بجوار الأشرطة
        if i > 0:
            a, c = xl(i - 1, t) + W, xl(i - 1, b) + W
            out.append('<polygon class="sd" points="%s"/>' % pts((a, t), (a + 12, t), (c + 12, b), (c, b)))
        a, c = xl(i, t), xl(i, b)
        out.append('<polygon class="sd" points="%s"/>' % pts((a - 14, t), (a, t), (c, b), (c - 14, b)))
    return ''.join(out)


def ribbon(i):
    t, l, b = RIB[i]
    bl = xl(i, b)
    s = '<g class="st st%d§ON%d§">' % (i + 1, i + 1)
    if i < 4:
        s += '<polygon class="rb" points="%s"/>' % pts((l, t), (l + W, t), (bl + W, b), (bl, b))
        s += '<polygon class="fd" points="%s"/>' % pts((l + W, t), (l + W + 11, t + 14), (l + W - K * 14, t + 14))
    else:  # السهم الأخير
        s += '<polygon class="rb" points="%s"/>' % pts((l, t), (1157, t), (1219, 97), (1247, t), (l + W, t), (bl + W, b), (bl, b))
    s += '<polygon class="fd" points="%s"/>' % pts((bl - 10, b - 15), (bl + K * 15, b - 15), (bl, b))
    return s + '</g>'


def downs():
    s = ''
    for x, y2 in [(316, 363), (547, 294), (769, 233)]:
        s += '<line class="dn" x1="%d" y1="170" x2="%d" y2="%d"/>' % (x, x, y2 - 12)
        s += '<polygon class="hd" points="%s"/>' % pts((x - 7, y2 - 14), (x + 7, y2 - 14), (x, y2))
    s += '<line class="dn" x1="1194" y1="278" x2="1194" y2="446"/><line class="dn" x1="1194" y1="512" x2="1194" y2="605"/>'
    s += '<polygon class="hd" points="%s"/>' % pts((1187, 603), (1201, 603), (1194, 617))
    return s


LADDER = ('<svg class="lad" viewBox="0 0 1280 720" aria-hidden="true">' + downs() + platforms()
          + ''.join(ribbon(i) for i in range(5)) + '</svg>')

ICONS = [
    # جدول بيانات
    '<svg viewBox="0 0 67 48" fill="none" stroke="currentColor" stroke-width="3.6" aria-hidden="true"><rect x="2" y="2" width="63" height="44" rx="1.5"/><path d="M2 13h63M2 24.5h63M2 35.5h63M23 2v44M44 2v44"/></svg>',
    # عدسة مكبّرة فوق نبض
    '<svg viewBox="0 0 67 67" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="25" cy="25" r="21" stroke-width="4.2"/><path d="M10 26h7l3.5-9 5 17 4-12 2.5 4h7" stroke-width="3"/><path d="M41 41l20 20" stroke-width="9"/></svg>',
    # حافظة وقلم
    '<svg viewBox="0 0 68 68" fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round" aria-hidden="true"><path d="M17 8H5v57h44V44"/><path d="M37 8h12v12"/><rect x="17" y="3" width="20" height="10" rx="2" fill="currentColor"/><path d="M12 25h26M12 35h20M12 45h12M12 55h10" stroke-linecap="round"/><path d="M27 55l4-11 26-26 8 8-26 26z" fill="currentColor" stroke-width="2"/><path d="M31 44l8 8" stroke="#fff" stroke-width="2"/></svg>',
    # لوح عرض بأعمدة
    '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" aria-hidden="true"><path d="M2 4h60"/><rect x="6" y="4" width="52" height="38"/><path d="M32 42v20M32 42L14 62M32 42l18 20"/><rect x="18" y="26" width="6" height="10" fill="currentColor" stroke="none"/><rect x="29" y="20" width="6" height="16" fill="currentColor" stroke="none"/><rect x="40" y="13" width="6" height="23" fill="currentColor" stroke="none"/></svg>',
    # سهم متفرّع (قرار)
    '<svg viewBox="0 0 70 68" fill="none" stroke="currentColor" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M35 66V38c0-10-8-17-18-17H5"/><path d="M35 38c0-10 8-17 18-17h12"/><path d="M14 10L4 21l10 11M56 10l10 11-10 11"/></svg>',
]


def slide(on):  # on: مجموعة الخطوات المُبرزة
    s = '\n    <h1 class="ttl">§TTL§</h1>\n    <p class="bar top">§TOP§</p>\n    <p class="bar bot">§BOT§</p>\n    '
    lad = LADDER
    for n in range(1, 6):
        lad = lad.replace('§ON%d§' % n, ' on' if n in on else '')
    s += lad + '\n    '
    s += ''.join('<p class="stp stp%d">§S%d§</p>' % (n, n) for n in range(1, 6)) + '\n    '
    s += ''.join('<div class="ic ic%d%s">%s</div>' % (n, ' on' if n in on else '', ICONS[n - 1]) for n in range(1, 6)) + '\n    '
    s += ''.join('<p class="lb lb%d">§L%d§</p>' % (n, n) for n in range(1, 7)) + '\n  '
    return s


SLIDES = [slide({1, 2, 3, 4, 5}), slide({1}), slide({2}), slide({3}), slide({4}), slide({5})]

STR = {
    'ar': {'TTL': 'قالب نموذج سلّم الاستدلال', 'TOP': 'السياقات  الافتراضات  القيم', 'BOT': 'البيانات المتاحة',
           'S1': 'الخطوة <bdi dir="ltr">01</bdi>', 'S2': 'الخطوة <bdi dir="ltr">02</bdi>', 'S3': 'الخطوة <bdi dir="ltr">03</bdi>',
           'S4': 'الخطوة <bdi dir="ltr">04</bdi>', 'S5': 'الخطوة <bdi dir="ltr">05</bdi>',
           'L1': 'اختيار البيانات', 'L2': 'تحليل<br>البيانات', 'L3': 'تسمية ما<br>يحدث', 'L4': 'تفسير<br>ما الذي<br>يحدث',
           'L5': 'تقرير ما<br>يجب فعله', 'L6': 'اتخاذ<br>الإجراء'},
    'en': {'TTL': 'Ladder of Inference Model PowerPoint Template', 'TOP': 'CONTEXTS  ASSUMPTIONS  VALUES', 'BOT': 'AVAILABLE DATA',
           'S1': 'STEP 01', 'S2': 'STEP 02', 'S3': 'STEP 03', 'S4': 'STEP 04', 'S5': 'STEP 05',
           'L1': 'SELECT DATA', 'L2': 'ANALYZE<br>DATA', 'L3': 'NAME WHAT<br>IS HAPPENING', 'L4': 'EXPLAIN<br>WHAT IS<br>HAPPENING',
           'L5': 'DECIDE WHAT<br>TO DO', 'L6': 'TAKE<br>ACTION'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🪜',
    'name': 'نموذج سلّم الاستدلال', 'nameEn': 'Ladder of Inference Model',
    'description': 'ست شرائح لسلّم الاستدلال بخمس خطوات: نظرة عامة ملوّنة ثم إبراز كل خطوة على حدة',
    'descriptionEn': 'Six slides of a 5-step ladder of inference: colored overview, then each step highlighted',
    'sections': [
        {'title': 'السلّم كاملًا', 'titleEn': 'Full Ladder'},
        {'title': 'الخطوة 01: اختيار البيانات', 'titleEn': 'Step 01: Select Data'},
        {'title': 'الخطوة 02: تحليل البيانات', 'titleEn': 'Step 02: Analyze Data'},
        {'title': 'الخطوة 03: تسمية ما يحدث', 'titleEn': 'Step 03: Name What Is Happening'},
        {'title': 'الخطوة 04: تفسير ما يحدث', 'titleEn': 'Step 04: Explain What Is Happening'},
        {'title': 'الخطوة 05: تقرير ما يجب فعله', 'titleEn': 'Step 05: Decide What To Do'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ السلّم رسم SVG واحد، والصنف on على مجموعة الشريط والأيقونة يحدد الخطوة المُبرزة في كل شريحة.',
}
