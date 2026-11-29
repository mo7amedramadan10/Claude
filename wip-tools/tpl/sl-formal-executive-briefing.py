# -*- coding: utf-8 -*-
# نموذج «إحاطة تنفيذية رسمية»: شريحة واحدة للأسئلة والأجوبة — خلفية كحلية داكنة، عنوان كبير ونص ووسائل تواصل في جهة البداية،
# وبطاقة عاجية مدوّرة الزوايا في جهة النهاية فيها قائمة أكورديون بخمسة بنود، أحدها مفتوح بعلامة ناقص برتقالية.
KEY = 'sl-formal-executive-briefing'
TITLE = {'ar': 'إحاطة تنفيذية رسمية', 'en': 'Formal Executive Briefing'}
COMMENT = 'نموذج «إحاطة تنفيذية رسمية»: خلفية كحلية (#00223D)، عنوان «Q&A Slide» أبيض بجزء عريض وجزء عادي، نص فاتح، «Get in touch» برتقالي (#BB4B1B) مع هاتف وبريد، وبطاقة عاجية (#F5F1E6) بزوايا 26px فيها خمسة بنود مفصولة بخطوط رمادية؛ البند المفتوح عنوانه أسود عريض ونصه رمادي وعلامته ناقص برتقالية، والبقية بعلامة زائد.'
VARS = '--ink: #45566A; --accent: #BB4B1B; --bg: #00223D; --card: #F5F1E6; --line: #B9B6AD; --muted: #7A766E; --soft: #CDD5E0;'

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'IBM Plex Sans Arabic', 'Segoe UI', Tahoma, sans-serif", 'en': "'Public Sans', 'Segoe UI', Arial, sans-serif"}


def tp(cap, s, lh):
    """أعلى صندوق السطر حتى يقع أعلى الحروف الكبيرة عند cap (مقاييس Public Sans التقريبية)."""
    return round(cap - lh / 2 + 0.37 * s, 1)


ITEMS = [(126, 179), (375, 430), (466, 522), (558, None)]  # (أعلى العنوان، موضع الخط الفاصل تحته) للبنود المغلقة

STYLE = """  .frame > * { position: absolute; margin: 0; }
  .ttl { top: %(t)spx; inset-inline-start: 84px; font-size: 78px; line-height: 90px; font-weight: 400; color: #fff; white-space: nowrap; letter-spacing: -0.5px; }
  .ttl b { font-weight: 700; }
  html[lang="ar"] .ttl { font-size: 72px; letter-spacing: 0; }
  .lead { top: %(lp)spx; inset-inline-start: 83px; width: 352px; font-size: 19.4px; line-height: 25.5px; color: var(--soft); }
  .git { top: %(g)spx; inset-inline-start: 83px; font-size: 23.5px; line-height: 30px; font-weight: 700; color: var(--accent); }
  .ct { inset-inline-start: 83px; font-size: 22px; line-height: 28px; color: #fff; }
  .ct1 { top: %(c1)spx; } .ct2 { top: %(c2)spx; font-size: 21px; }
  .card { top: 83px; inset-inline-start: 530px; width: 707px; height: 546px; background: var(--card); border-radius: 26px; }
  .it { inset-inline-start: 593px; width: 540px; font-size: 23.5px; line-height: 30px; font-weight: 400; color: var(--ink); white-space: nowrap; }
  .it.on { font-weight: 700; font-size: 24px; color: #000; }
  .ans { top: %(a)spx; inset-inline-start: 593px; width: 560px; font-size: 22px; line-height: 29px; color: var(--muted); }
  .dv { inset-inline-start: 593px; width: 583px; height: 1px; background: var(--line); }
  .pl { inset-inline-start: 1158px; width: 17px; height: 17px; color: var(--ink); }
  .mn { top: 225px; inset-inline-start: 1152px; width: 25px; height: 3px; background: var(--accent); }""" % {
    't': tp(131, 79, 90), 'lp': tp(242, 19.4, 25.5), 'g': tp(480, 23.5, 30), 'c1': tp(553, 22, 28), 'c2': tp(597, 22, 28), 'a': tp(257, 22, 29),
}

PLUS = '<svg class="pl" style="top:%dpx" viewBox="0 0 17 17" aria-hidden="true"><path d="M8.5 0v17M0 8.5h17" stroke="currentColor" stroke-width="2.4"/></svg>'

SLIDES = [
    ('\n    <h1 class="ttl"><b>§T1§</b> §T2§</h1><p class="lead">§LEAD§</p>'
     + '\n    <h2 class="git">§GIT§</h2><p class="ct ct1"><bdi dir="ltr">+1 (123) 456-7890</bdi></p><p class="ct ct2">§MAIL§</p>'
     + '\n    <div class="card"></div>'
     + '\n    <h3 class="it" style="top:%spx">§I1§</h3>' % tp(126, 23.5, 30) + PLUS % 127 + '<div class="dv" style="top:179px"></div>'
     + '\n    <h3 class="it on" style="top:%spx">§I2§</h3><div class="mn"></div><p class="ans">§ANS§</p><div class="dv" style="top:339px"></div>' % tp(215, 24, 30)
     + '\n    <h3 class="it" style="top:%spx">§I3§</h3>' % tp(375, 23.5, 30) + PLUS % 376 + '<div class="dv" style="top:430px"></div>'
     + '\n    <h3 class="it" style="top:%spx">§I4§</h3>' % tp(466, 23.5, 30) + PLUS % 467 + '<div class="dv" style="top:522px"></div>'
     + '\n    <h3 class="it" style="top:%spx">§I5§</h3>' % tp(558, 23.5, 30) + PLUS % 559 + '\n  '),
]

STR = {
    'en': {'T1': 'Q&amp;A', 'T2': 'Slide',
           'LEAD': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
           'GIT': 'Get in touch', 'MAIL': 'Add your email here',
           'I1': 'Assessment &amp; Planning', 'I2': 'Strategic Recommendations',
           'ANS': 'This is a sample text. Insert your text here. Insert your desired text here. Don’t forget add your text.',
           'I3': 'Action Plan', 'I4': 'Open Discussion', 'I5': 'Risk Considerations'},
    'ar': {'T1': 'الأسئلة', 'T2': 'والأجوبة',
           'LEAD': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
           'GIT': 'تواصل معنا', 'MAIL': 'أضف بريدك الإلكتروني هنا',
           'I1': 'التقييم والتخطيط', 'I2': 'التوصيات الاستراتيجية',
           'ANS': 'هذا نص توضيحي. أضف نصك هنا. أضف النص المطلوب هنا. لا تنسَ إضافة نصك.',
           'I3': 'خطة العمل', 'I4': 'نقاش مفتوح', 'I5': 'اعتبارات المخاطر'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '❓',
    'name': 'إحاطة تنفيذية رسمية', 'nameEn': 'Formal Executive Briefing',
    'description': 'شريحة أسئلة وأجوبة كحلية: عنوان ووسائل تواصل، وبطاقة بخمسة محاور أحدها مفتوح بإجابته',
    'descriptionEn': 'Navy Q&A slide: title and contact details beside a card of five topics with one expanded answer',
    'sections': [
        {'title': 'شريحة الأسئلة والأجوبة', 'titleEn': 'Q&A Slide'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والمواضع، وغيّر النصوص فقط (العنوان، النص، وسائل التواصل، وعناوين البنود الخمسة وإجابة البند المفتوح).',
}
