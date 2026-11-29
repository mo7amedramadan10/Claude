# -*- coding: utf-8 -*-
# نموذج «تسلسل البيانات»: شريحة واحدة — قائمة بأربعة بنود بمثلثات وفواصل، وكتلة داكنة بعنوان «الأسئلة والنقاش» ومربعات زخرفية.
KEY = 'sl-data-lineage'
TITLE = {'ar': 'تسلسل البيانات', 'en': 'Data Lineage'}
COMMENT = 'نموذج «تسلسل البيانات»: أربعة بنود (مثلث فيروزي + عنوان غامق + نص رمادي) تفصلها خطوط رفيعة في جهة البداية، وكتلة كحلية بعنوان كبير أعلى جهة النهاية، وتحتها تركيب زخرفي من مربعات (أزرق رمادي، داكن، برتقالي) وخطوط أفقية فيروزية.'
VARS = '--ink: #253551; --ink-2: #7B8190; --accent: #4A9EAD; --navy: #243450; --slate: #44546C; --dark: #333D50; --orange: #EC7C30; --rule: #DCDFE4; --bg: #FFFFFF;'
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .s1 .it { position: absolute; inset-inline-start: 45px; width: 640px; height: 162px; padding-top: 75px; padding-inline-start: 49px; }
  .s1 .it + .it { border-top: 1px solid var(--rule); }
  .s1 .it1 { top: 41px; } .s1 .it2 { top: 203px; } .s1 .it3 { top: 365px; } .s1 .it4 { top: 527px; }
  .s1 .it .tri { position: absolute; top: 41px; inset-inline-start: 17px; width: 15px; height: 13px; color: var(--accent); }
  .s1 .it .tri svg { width: 100%; height: 100%; }
  .s1 .it h2 { position: absolute; top: 30px; inset-inline-start: 49px; margin: 0; font-size: 28px; font-weight: 700; line-height: 1.2; color: var(--ink); white-space: nowrap; }
  .s1 .it p { margin: 0; font-size: 19px; line-height: 25px; color: var(--ink-2); }
  .s1 .hero { position: absolute; top: 0; inset-inline-start: 703px; width: 577px; height: 298px; background: var(--navy); }
  .s1 .hero h1 { position: absolute; top: 54px; inset-inline-start: 79px; margin: 0; font-size: 72px; font-weight: 400; line-height: 85px; color: #fff; letter-spacing: -0.5px; }
  html[lang="ar"] .s1 .hero h1 { font-weight: 500; letter-spacing: 0; }
  html[lang="ar"] .s1 .it h2 { font-weight: 800; }
  .s1 .sq { position: absolute; }
  .s1 .sq2 { top: 481px; inset-inline-start: 914px; width: 180px; height: 180px; background: var(--dark); }
  .s1 .sq1 { top: 388px; inset-inline-start: 828px; width: 180px; height: 180px; background: var(--slate); }
  .s1 .sq3 { top: 567px; inset-inline-start: 769px; width: 60px; height: 60px; background: var(--orange); }
  .s1 .lines { top: 435px; inset-inline-start: 1055px; width: 180px; height: 184px; background: repeating-linear-gradient(to bottom, var(--accent) 0 1.5px, transparent 1.5px 8.4px); }"""

TRI = '<span class="tri"><svg viewBox="0 0 15 13" fill="currentColor" aria-hidden="true"><polygon points="0,0 15,0 7.5,13"/></svg></span>'


def item(n):
    return '<div class="it it%d">%s<h2>§H%d§</h2><p>§P§<br>§Q§</p></div>' % (n, TRI, n)


SLIDES = ['\n    ' + '\n    '.join(item(n) for n in range(1, 5)) + '\n    <div class="hero"><h1>§T1§<br>§T2§</h1></div>'
          '\n    <div class="sq sq2"></div><div class="sq sq1"></div><div class="sq sq3"></div><div class="sq lines"></div>\n  ']

STR = {
    'ar': {'T1': 'الأسئلة', 'T2': 'والنقاش',
           'H1': 'استكمال جرد البيانات', 'H2': 'التحقق من ملكية البيانات', 'H3': 'توثيق تسلسل البيانات', 'H4': 'تعزيز نموذج الحوكمة',
           'P': 'أدخل النص المطلوب هنا. أضف نصًا.', 'Q': 'هذا نص بسيط. أدخل النص المطلوب هنا.'},
    'en': {'T1': 'Question', 'T2': '&amp; Discussion',
           'H1': 'Finalize Data Inventory', 'H2': 'Validate Data Ownership', 'H3': 'Document Data Lineage', 'H4': 'Strengthen Governance Model',
           'P': 'Insert your desired text here. Add text.', 'Q': 'This is a simple text. Insert your desired text here.'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'ops', 'icon': '🔗',
    'name': 'تسلسل البيانات', 'nameEn': 'Data Lineage',
    'description': 'شريحة ختامية للأسئلة والنقاش بأربع خطوات لتسلسل البيانات وحوكمتها',
    'descriptionEn': 'A question & discussion closing slide with four data lineage and governance steps',
    'sections': [
        {'title': 'الأسئلة والنقاش', 'titleEn': 'Question & Discussion'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ البنود الأربعة بمثلثاتها وفواصلها والكتلة الكحلية والمربعات الزخرفية ثابتة المواضع.',
}
