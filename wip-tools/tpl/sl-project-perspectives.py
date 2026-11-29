# -*- coding: utf-8 -*-
# نموذج «وجهات نظر المشروع»: خمس شرائح بالتخطيط نفسه — أربعة أسهم (النطاق، الوقت، التكلفة، الجودة) تتجه إلى حلقة رباعية في المركز.
# الشريحة الأولى تُظهر الأسهم كلها ملوّنة، وكل شريحة تالية تُبرز سهمًا واحدًا وتُبهت الباقي بالرمادي.
KEY = 'sl-project-perspectives'
TITLE = {'ar': 'وجهات نظر المشروع', 'en': 'Project Perspectives'}
COMMENT = 'نموذج «وجهات نظر المشروع»: عنوان أعلى، رسم SVG لأربعة أسهم ملوّنة متجهة إلى حلقة رباعية الأقسام حول نص مركزي، وتسمية لكل محور. الصنف on يُبرز السهم، والصنف all على الرسم يلوّن الأسهم كلها.'
VARS = ('--ink: #262626; --accent: #2E7FAE; --bg: #FFFFFF; --muted: #7F7F7F; --muted-2: #BFBFBF; --off: #F2F2F2;'
        ' --c-scope: #8CB54F; --c-time: #5EB6A2; --c-cost: #2F80AD; --c-quality: #E45A35;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .ttl { position: absolute; top: 40px; inset-inline-start: 64px; margin: 0; font-size: 41px; font-weight: 400; line-height: 1.25; color: var(--ink); }
  html[lang="ar"] .ttl { font-weight: 500; }
  /* الرسم: يُعكس أفقيًا في العربية فينتقل سهم الجودة إلى اليمين */
  .pp { position: absolute; top: 150px; inset-inline-start: 230px; width: 820px; height: 510px; }
  html[dir="rtl"] .pp { transform: scaleX(-1); }
  .pp .ar { fill: var(--off); }
  .pp .ar.on.scope, .pp.all .ar.scope { fill: var(--c-scope); }
  .pp .ar.on.time, .pp.all .ar.time { fill: var(--c-time); }
  .pp .ar.on.cost, .pp.all .ar.cost { fill: var(--c-cost); }
  .pp .ar.on.quality, .pp.all .ar.quality { fill: var(--c-quality); }
  /* تسميات المحاور */
  .ax { position: absolute; margin: 0; width: 160px; height: 34px; line-height: 34px; text-align: center; font-size: 22px; font-weight: 700; color: var(--muted-2); transform: rotate(var(--r, 0deg)); }
  html[dir="rtl"] .ax { transform: rotate(calc(var(--r, 0deg) * -1)); }
  .ax.on { color: #000; }
  .ax-scope { top: 107px; inset-inline-start: 560px; }
  .ax-cost { top: 658px; inset-inline-start: 560px; }
  .ax-quality { top: 386px; inset-inline-start: 108px; --r: -90deg; }
  .ax-time { top: 386px; inset-inline-start: 1012px; --r: 90deg; }
  /* نص وأيقونة داخل كل سهم */
  .bx { position: absolute; margin: 0; font-size: 17px; line-height: 23px; color: var(--muted); }
  .bx.on { color: #fff; }
  .ic { position: absolute; color: var(--muted); }
  .ic.on { color: #fff; }
  .ic svg { width: 100%; height: 100%; }
  .bx-scope { top: 179px; inset-inline-start: 551px; width: 240px; text-align: start; }
  .bx-cost { top: 579px; inset-inline-start: 551px; width: 240px; text-align: start; }
  .bx-quality { top: 394px; inset-inline-start: 270px; width: 180px; text-align: center; }
  .bx-time { top: 394px; inset-inline-start: 825px; width: 180px; text-align: center; }
  .ic-scope { top: 180px; inset-inline-start: 471px; width: 34px; height: 42px; }
  .ic-cost { top: 577px; inset-inline-start: 461px; width: 63px; height: 48px; }
  .ic-quality { top: 327px; inset-inline-start: 328px; width: 64px; height: 50px; }
  .ic-time { top: 326px; inset-inline-start: 897px; width: 37px; height: 50px; }
  /* الحلقة المركزية */
  .ql { position: absolute; margin: 0; width: 140px; height: 26px; line-height: 26px; text-align: center; font-size: 18px; font-weight: 700; color: #fff; transform: rotate(var(--r)); }
  html[dir="rtl"] .ql { transform: rotate(calc(var(--r) * -1)); }
  .ql1 { top: 318px; inset-inline-start: 496px; --r: -45deg; }
  .ql2 { top: 318px; inset-inline-start: 641px; --r: 45deg; }
  .ql3 { top: 463px; inset-inline-start: 502px; --r: 45deg; }
  .ql4 { top: 463px; inset-inline-start: 641px; --r: -45deg; }
  .ctr { position: absolute; top: 377px; inset-inline-start: 570px; width: 140px; margin: 0; text-align: center; font-size: 19px; line-height: 25px; font-weight: 700; color: var(--ink); }"""

ICONS = {
    'scope': '<svg viewBox="0 0 34 42" fill="none" stroke="currentColor" stroke-width="2.6" aria-hidden="true"><rect x="2" y="2" width="30" height="38" rx="1"/><path d="M15 10h11M15 17h11M15 24h11M15 31h11"/><path d="M8 10h3M8 17h3M8 24h3M8 31h3" stroke-width="3.2"/></svg>',
    'quality': '<svg viewBox="0 0 64 50" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round" aria-hidden="true"><path d="M15 3h34l12 14L32 47 3 17z"/><path d="M3 17h58M15 3l8 14 9-14 9 14 8-14M23 17l9 30 9-30"/></svg>',
    'time': '<svg viewBox="0 0 37 50" fill="currentColor" aria-hidden="true"><rect x="1" y="1" width="35" height="5" rx="1"/><rect x="1" y="44" width="35" height="5" rx="1"/><path d="M5 6h27v4c0 6-5 10-9.5 15C27 30 32 34 32 40v4H5v-4c0-6 5-10 9.5-15C10 20 5 16 5 10z M9 10c0 5 5 9 9.5 13.5C23 19 28 15 28 10z M18.5 29C14 33 9 36 9 40h19c0-4-5-7-9.5-11z" fill-rule="evenodd"/><path d="M11 40c2-3 5-5 7.5-7 2.5 2 5.5 4 7.5 7z"/></svg>',
    'cost': '<svg viewBox="0 0 64 48" fill="currentColor" aria-hidden="true"><path d="M10 13l40-11 1.5 4-40 11z"/><path d="M8 18l44-9 .8 4-44 9z"/><path fill-rule="evenodd" d="M2 20h60v27H2z M7 25v17h50V25z"/><circle cx="32" cy="33.5" r="6"/><circle cx="16" cy="33.5" r="2.6"/><circle cx="48" cy="33.5" r="2.6"/></svg>',
}

C = (640, 404)


def diagram(on):
    """الرسم كاملًا؛ on اسم السهم المُبرز أو None لتلوين الكل."""
    g = lambda n: ' on' if on == n else ''
    arrows = (
        '<polygon class="ar scope%s" points="426,157 851,157 851,235 905,235 640,404 373,235 426,235"/>' % g('scope')
        + '<polygon class="ar time%s" points="1040,274 1040,532 918,532 918,565 640,404 918,242 918,274"/>' % g('time')
        + '<polygon class="ar cost%s" points="426,650 851,650 851,573 905,573 640,404 373,573 426,573"/>' % g('cost')
        + '<polygon class="ar quality%s" points="240,274 362,274 362,242 640,404 362,565 362,532 240,532"/>' % g('quality')
    )
    # فواصل بيضاء قطرية بين رؤوس الأسهم
    seps = ('<g stroke="#fff" stroke-width="8" stroke-linecap="butt">'
            '<line x1="367" y1="238" x2="640" y2="404"/><line x1="913" y1="238" x2="640" y2="404"/>'
            '<line x1="367" y1="570" x2="640" y2="404"/><line x1="913" y1="570" x2="640" y2="404"/></g>')
    r = 146
    quarters = (
        '<path fill="#B63A1B" d="M640,404 L%d,404 A%d,%d 0 0 1 640,%d Z"/>' % (640 - r, r, r, 404 - r)
        + '<path fill="#678B38" d="M640,404 L640,%d A%d,%d 0 0 1 %d,404 Z"/>' % (404 - r, r, r, 640 + r)
        + '<path fill="#3E8F7C" d="M640,404 L%d,404 A%d,%d 0 0 1 640,%d Z"/>' % (640 + r, r, r, 404 + r)
        + '<path fill="#23607F" d="M640,404 L640,%d A%d,%d 0 0 1 %d,404 Z"/>' % (404 + r, r, r, 640 - r)
    )
    inner = ('<g fill="#fff"><rect x="636.5" y="250" width="7" height="308"/><rect x="486" y="400.5" width="308" height="7"/>'
             '<circle cx="640" cy="404" r="73"/><rect x="578" y="342" width="124" height="124" rx="3"/></g>')
    return ('<svg class="pp%s" viewBox="230 150 820 510" aria-hidden="true">' % ('' if on else ' all')
            + arrows + seps + '<circle cx="640" cy="404" r="160" fill="#fff"/>' + quarters + inner + '</svg>')


def slide(on):
    a = lambda n: ' on' if (on is None or on == n) else ''
    parts = ['<h1 class="ttl">§TTL§</h1>', diagram(on)]
    for n in ('scope', 'time', 'cost', 'quality'):
        parts.append('<p class="ax ax-%s%s">§AX_%s§</p>' % (n, a(n), n.upper()))
        parts.append('<span class="ic ic-%s%s">%s</span>' % (n, a(n), ICONS[n]))
        parts.append('<p class="bx bx-%s%s">§TX§</p>' % (n, a(n)))
    for i in range(1, 5):
        parts.append('<span class="ql ql%d">§PH§</span>' % i)
    parts.append('<p class="ctr">§CTR§</p>')
    return '\n    ' + '\n    '.join(parts) + '\n  '


SLIDES = [slide(None), slide('scope'), slide('time'), slide('cost'), slide('quality')]

STR = {
    'ar': {'TTL': 'قالب وجهات نظر المشروع',
           'AX_SCOPE': 'النطاق', 'AX_TIME': 'الوقت', 'AX_COST': 'التكلفة', 'AX_QUALITY': 'الجودة',
           'TX': 'هذا نص توضيحي. أدخل النص المطلوب هنا.', 'PH': 'عنوان نائب', 'CTR': 'وجهات نظر المشروع'},
    'en': {'TTL': 'Project Perspectives PowerPoint Template',
           'AX_SCOPE': 'Scope', 'AX_TIME': 'Time', 'AX_COST': 'Cost', 'AX_QUALITY': 'Quality',
           'TX': 'This is a sample text. Insert your desired text here.', 'PH': 'Placeholder', 'CTR': 'Project Perspectives'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'projects', 'icon': '🧭',
    'name': 'وجهات نظر المشروع', 'nameEn': 'Project Perspectives',
    'description': 'خمس شرائح لأبعاد المشروع الأربعة (النطاق، الوقت، التكلفة، الجودة): نظرة عامة ثم إبراز كل بُعد',
    'descriptionEn': 'Five slides on scope, time, cost and quality: an overview, then each perspective highlighted',
    'sections': [
        {'title': 'الأبعاد الأربعة', 'titleEn': 'All Perspectives'},
        {'title': 'النطاق', 'titleEn': 'Scope'},
        {'title': 'الوقت', 'titleEn': 'Time'},
        {'title': 'التكلفة', 'titleEn': 'Cost'},
        {'title': 'الجودة', 'titleEn': 'Quality'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ الأسهم والحلقة رسم SVG، والصنف on يحدد السهم المُبرز في كل شريحة والصنف all يلوّن الأسهم كلها في الشريحة الأولى.',
}
