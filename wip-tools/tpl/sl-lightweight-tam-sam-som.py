# -*- coding: utf-8 -*-
# نموذج «السوق الكلي والمتاح والممكن»: أربع شرائح بالتخطيط نفسه — ثلاث دوائر متداخلة متماسة من الأسفل
# (الكلي ⊃ المتاح ⊃ الممكن) وثلاث بطاقات أرقام بأسهم منقّطة. الشريحة الأولى تُبرز الكل، والبقية تُبرز مستوى واحدًا
# (الصنف on على المستوى المُبرز؛ غير المُبرز دائرة بيضاء بحد رفيع ونص رمادي وبطاقة باهتة).
KEY = 'sl-lightweight-tam-sam-som'
TITLE = {'ar': 'السوق الكلي والمتاح والممكن', 'en': 'TAM SAM SOM'}
COMMENT = 'نموذج «السوق الكلي والمتاح والممكن»: عنوان أعلى، ثلاث دوائر متداخلة بتدرّجات زرقاء (SVG) بنصوص HTML فوقها، وثلاث بطاقات رمادية بأيقونة دائرية ورقم ووصف وملاحظتين وركن ملوّن. الصنف on يُبرز المستوى في كل شريحة.'
VARS = '--ink: #0D0D0D; --ink-2: #7F7F7F; --accent: #0B8CBF; --bg: #FFFFFF; --c1: #0B8CBF; --c2: #21B3F2; --c3: #61CAF3; --card: #F2F2F2; --dim: #D4D4D4; --dim-2: #E8E8E8; --ring: #1A8DBE;'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="g-tam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#55C6F3"/><stop offset=".5" stop-color="#0C8ABC"/><stop offset="1" stop-color="#0A6C96"/></linearGradient>'
               '<linearGradient id="g-sam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#72D2F7"/><stop offset=".45" stop-color="#1FB3ED"/><stop offset="1" stop-color="#0A76A1"/></linearGradient>'
               '<linearGradient id="g-som" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9DDFF8"/><stop offset=".55" stop-color="#5CC8F2"/><stop offset="1" stop-color="#11B0ED"/></linearGradient>'
               '</defs>')

ICONS = {
    'network': '<svg viewBox="0 0 56 50" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M28 24.5L28 13M28 24.5L15.5 18M28 24.5L40.5 18M28 24.5L18 38M28 24.5L38 38"/><g fill="var(--icbg, transparent)"><circle cx="28" cy="25" r="5.6"/><circle cx="28" cy="7.5" r="4.4"/><circle cx="11" cy="16" r="4.4"/><circle cx="45" cy="16" r="4.4"/><circle cx="14" cy="42" r="4.4"/><circle cx="42" cy="42" r="4.4"/></g><g stroke-width="1.3"><circle cx="28" cy="23.4" r="1.6"/><path d="M25 28.6c.5-2 1.6-2.8 3-2.8s2.5.8 3 2.8"/><circle cx="28" cy="6.4" r="1.2"/><path d="M25.8 10.4c.4-1.5 1.2-2.1 2.2-2.1s1.8.6 2.2 2.1"/><circle cx="11" cy="14.9" r="1.2"/><path d="M8.8 18.9c.4-1.5 1.2-2.1 2.2-2.1s1.8.6 2.2 2.1"/><circle cx="45" cy="14.9" r="1.2"/><path d="M42.8 18.9c.4-1.5 1.2-2.1 2.2-2.1s1.8.6 2.2 2.1"/><circle cx="14" cy="40.9" r="1.2"/><path d="M11.8 44.9c.4-1.5 1.2-2.1 2.2-2.1s1.8.6 2.2 2.1"/><circle cx="42" cy="40.9" r="1.2"/><path d="M39.8 44.9c.4-1.5 1.2-2.1 2.2-2.1s1.8.6 2.2 2.1"/></g></svg>',
    'people': '<svg viewBox="0 0 58 34" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="13" cy="7.5" r="5.2"/><path d="M2 25c0-6 4.6-9.6 11-9.6 3 0 5.6.8 7.4 2.3"/><circle cx="45" cy="7.5" r="5.2"/><path d="M56 25c0-6-4.6-9.6-11-9.6-3 0-5.6.8-7.4 2.3"/><circle cx="29" cy="15.5" r="5.2"/><path d="M18 33c0-6 4.6-9.6 11-9.6S40 27 40 33"/></svg>',
    'person': '<svg viewBox="0 0 46 46" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="23" cy="12" r="9.5"/><path d="M2.5 45v-5.5c0-8.5 8-13.5 20.5-13.5s20.5 5 20.5 13.5V45z"/></svg>',
    'globe': '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="20" cy="20" r="18"/><ellipse cx="20" cy="20" rx="8" ry="18"/><path d="M2 20h36M20 2v36M5 11h30M5 29h30"/></svg>',
}

STYLE = """  .ttl { position: absolute; top: 40px; inset-inline-start: 64px; margin: 0; font-size: 42.5px; line-height: 56px; font-weight: 400; color: #000; white-space: nowrap; letter-spacing: -.3px; }
  html[lang="ar"] .ttl { font-weight: 500; letter-spacing: 0; }
  .rings { position: absolute; top: 140px; inset-inline-start: 76px; width: 524px; height: 524px; }
  .rings circle { fill: #fff; stroke: var(--ring); stroke-width: 1.2; }
  .rings .r1.on circle { fill: url(#g-tam); stroke: none; } .rings .r2.on circle { fill: url(#g-sam); stroke: none; } .rings .r3.on circle { fill: url(#g-som); stroke: none; }
  /* تسميات الدوائر */
  .lv { position: absolute; color: var(--ink-2); }
  .lv.on { color: #fff; }
  .lv b { position: absolute; margin: 0; font-size: 30px; line-height: 40px; font-weight: 700; white-space: nowrap; }
  .lv .dv { position: absolute; height: 1px; background: #C6C6C6; }
  .lv.on .dv { background: rgb(255 255 255 / .45); }
  .lv .ic { position: absolute; display: block; }
  .lv .ic svg { width: 100%; height: 100%; display: block; }
  .lv p { position: absolute; margin: 0; font-size: 18.4px; line-height: 23px; }
  .lv1 b, .lv2 b { top: 0; inset-inline-start: 0; width: 228px; text-align: center; }
  .lv1 { top: 168px; inset-inline-start: 224px; width: 228px; } .lv2 { top: 302px; inset-inline-start: 224px; width: 228px; }
  .lv1 .dv, .lv2 .dv { top: 41px; inset-inline-start: 0; width: 228px; }
  .lv1 .ic { top: 47px; inset-inline-start: 1px; width: 56px; height: 50px; }
  .lv2 .ic { top: 54px; inset-inline-start: 0; width: 58px; height: 34px; }
  .lv1 p, .lv2 p { top: 50px; inset-inline-start: 78px; width: 200px; }
  .lv3 { top: 452px; inset-inline-start: 248px; width: 180px; text-align: center; }
  .lv3 .ic { position: static; margin: 0 auto; width: 46px; height: 46px; }
  .lv3 b { top: 52px; inset-inline-start: 0; width: 180px; }
  .lv3 .dv { top: 96px; inset-inline-start: 3px; width: 174px; }
  .lv3 p { top: 106px; inset-inline-start: 0; width: 180px; }
  /* الأسهم المنقّطة */
  .ar { position: absolute; height: 0; border-top: 2.5px dotted var(--ink-2); }
  .ar::after { content: ""; position: absolute; top: -7.5px; inset-inline-end: -8px; border-block: 6.5px solid transparent; border-inline-start: 9px solid var(--ink-2); }
  .ar1 { top: 225px; inset-inline-start: 541px; width: 57px; } .ar2 { top: 401px; inset-inline-start: 527px; width: 71px; } .ar3 { top: 577px; inset-inline-start: 461px; width: 137px; }
  .ar1.on { border-color: var(--c1); } .ar1.on::after { border-inline-start-color: var(--c1); }
  .ar2.on { border-color: var(--c2); } .ar2.on::after { border-inline-start-color: var(--c2); }
  .ar3.on { border-color: var(--c3); } .ar3.on::after { border-inline-start-color: var(--c3); }
  /* البطاقات */
  .cd { position: absolute; inset-inline-start: 624px; width: 572px; height: 154px; border-radius: 18px; background: var(--card); overflow: hidden; color: var(--dim); }
  .cd1 { top: 148px; } .cd2 { top: 325px; } .cd3 { top: 501px; }
  .cd .cn { position: absolute; top: 0; inset-inline-end: 0; width: 43px; height: 42px; border-end-start-radius: 43px; background: var(--dim-2); }
  .cd .ci { position: absolute; top: 27px; inset-inline-start: 23px; width: 84px; height: 84px; border-radius: 50%; background: var(--dim-2); color: #BDBDBD; display: grid; place-items: center; }
  .cd .ci svg { width: 46px; height: 42px; }
  .cd b { position: absolute; top: 18px; inset-inline-start: 124px; font-size: 48px; line-height: 60px; font-weight: 700; white-space: nowrap; }
  .cd .d { position: absolute; top: 81px; inset-inline-start: 126px; margin: 0; width: 200px; font-size: 18.4px; line-height: 23px; }
  .cd .n { position: absolute; inset-inline-start: 334px; margin: 0; width: 225px; font-size: 14.4px; line-height: 18px; }
  .cd .n1 { top: 34px; } .cd .n2 { top: 84px; }
  .cd.on { color: var(--ink); }
  .cd.on .ci { color: #fff; }
  .cd1.on .ci, .cd1.on .cn { background: var(--c1); } .cd1.on b { color: var(--c1); }
  .cd2.on .ci, .cd2.on .cn { background: var(--c2); } .cd2.on b { color: var(--c2); }
  .cd3.on .ci, .cd3.on .cn { background: var(--c3); } .cd3.on b { color: var(--c3); }
  html[lang="ar"] .lv p, html[lang="ar"] .cd .d { font-size: 19px; line-height: 25px; }
  html[lang="ar"] .cd .n { font-size: 15.5px; line-height: 20px; }
  html[lang="ar"] .lv b { font-size: 28px; }"""


def slide(on):  # on: مجموعة المستويات المُبرزة من {1,2,3}
    o = lambda n: ' on' if n in on else ''
    rings = ('<svg class="rings" viewBox="76 140 524 524" aria-hidden="true">'
             '<g class="r1%s"><circle cx="337.5" cy="402.5" r="253.5"/></g>'
             '<g class="r2%s"><circle cx="337.5" cy="468.5" r="187.5"/></g>'
             '<g class="r3%s"><circle cx="338" cy="536" r="120"/></g></svg>') % (o(1), o(2), o(3))
    labels = (('<div class="lv lv1%s"><b>§L1§</b><i class="dv"></i><span class="ic">%s</span><p>§S1§</p></div>' % (o(1), ICONS['network']))
              + ('<div class="lv lv2%s"><b>§L2§</b><i class="dv"></i><span class="ic">%s</span><p>§S2§</p></div>' % (o(2), ICONS['people']))
              + ('<div class="lv lv3%s"><span class="ic">%s</span><b>§L3§</b><i class="dv"></i><p>§S3§</p></div>' % (o(3), ICONS['person'])))
    arrows = ''.join('<i class="ar ar%d%s"></i>' % (n, o(n)) for n in (1, 2, 3))
    cards = ''.join(('<div class="cd cd%d%s"><i class="cn"></i><span class="ci">%s</span><b>§V%d§</b><p class="d">§D%d§</p>'
                     '<p class="n n1">§NA%d§</p><p class="n n2">§NB%d§</p></div>') % (n, o(n), ICONS[ic], n, n, n, n)
                    for n, ic in ((1, 'globe'), (2, 'people'), (3, 'person')))
    return '\n    <h1 class="ttl">§TTL§</h1>\n    ' + rings + '\n    ' + labels + '\n    ' + arrows + '\n    ' + cards + '\n  '


SLIDES = [slide({1, 2, 3}), slide({1}), slide({2}), slide({3})]

STR = {
    'en': {'TTL': 'TAM SAM SOM Slide PowerPoint Template',
           'L1': 'TAM', 'S1': 'Total Addressable Market', 'L2': 'SAM', 'S2': 'Serviceable Available Market', 'L3': 'SOM', 'S3': 'Serviceable<br>Obtainable<br>Market',
           'V1': '$100B', 'D1': 'Total market demand for your solution.', 'NA1': 'Represents 100% of the total<br>market opportunity.', 'NB1': 'All potential customers<br>without any constraints.',
           'V2': '$25B', 'D2': 'Market you can serve with your solution.', 'NA2': 'Portion of TAM that fits your<br>target market.', 'NB2': 'Based on your geography,<br>target segments, etc.',
           'V3': '$5B', 'D3': 'Market you can realistically capture.', 'NA3': 'Achievable market share in the<br>near term.', 'NB3': 'Based on your resources, reach,<br>and go-to-market strategy.'},
    'ar': {'TTL': 'قالب شريحة السوق الكلي والمتاح والممكن',
           'L1': 'الكلي', 'S1': 'إجمالي السوق المستهدف', 'L2': 'المتاح', 'S2': 'السوق المتاح القابل للخدمة', 'L3': 'الممكن', 'S3': 'السوق<br>القابل<br>للاستحواذ',
           'V1': '<bdi dir="ltr">$100B</bdi>', 'D1': 'إجمالي الطلب في السوق على حلّك.', 'NA1': 'يمثل <bdi dir="ltr">100%</bdi> من إجمالي فرصة السوق.', 'NB1': 'جميع العملاء المحتملين دون أي قيود.',
           'V2': '<bdi dir="ltr">$25B</bdi>', 'D2': 'السوق الذي يمكنك خدمته بحلّك.', 'NA2': 'جزء من السوق الكلي يناسب سوقك المستهدف.', 'NB2': 'بحسب نطاقك الجغرافي وشرائحك المستهدفة وغيرها.',
           'V3': '<bdi dir="ltr">$5B</bdi>', 'D3': 'السوق الذي يمكنك الاستحواذ عليه واقعيًا.', 'NA3': 'حصة سوقية قابلة للتحقيق على المدى القريب.', 'NB3': 'بحسب مواردك ومدى انتشارك واستراتيجية دخولك السوق.'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'marketing', 'icon': '🎯',
    'name': 'السوق الكلي والمتاح والممكن', 'nameEn': 'Lightweight TAM SAM SOM',
    'description': 'أربع شرائح لتقدير حجم السوق بدوائر متداخلة وبطاقات أرقام: نظرة عامة ثم إبراز كل مستوى',
    'descriptionEn': 'Four market-sizing slides with nested circles and value cards: overview, then each level highlighted',
    'sections': [
        {'title': 'المستويات الثلاثة', 'titleEn': 'All Three Levels', 'needsData': True},
        {'title': 'السوق الكلي', 'titleEn': 'TAM', 'needsData': True},
        {'title': 'السوق المتاح', 'titleEn': 'SAM', 'needsData': True},
        {'title': 'السوق الممكن', 'titleEn': 'SOM', 'needsData': True},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ الدوائر رسم SVG، والصنف on يحدد المستوى المُبرز (الدائرة والتسمية والسهم والبطاقة) في كل شريحة، وأرقام البطاقات الثلاث متطابقة في الشرائح الأربع.',
}
