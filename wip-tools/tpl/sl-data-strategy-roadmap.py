# -*- coding: utf-8 -*-
# نموذج «خارطة طريق استراتيجية البيانات»: شريحتان بالتخطيط نفسه (فاتحة وداكنة) — شبكة أربع سنوات × ثلاثة مسارات ببطاقات بيضاء وخانات نائبة.
KEY = 'sl-data-strategy-roadmap'
TITLE = {'ar': 'خارطة طريق استراتيجية البيانات', 'en': 'Data Strategy Roadmap'}
COMMENT = 'نموذج «خارطة طريق استراتيجية البيانات»: عنوان أعلى، أربعة رؤوس أعمدة للسنوات بزوايا علوية مدوّرة، وثلاثة صفوف (التخطيط، العمليات، المراجعة) بتسمية عمودية في جهة البداية وبطاقات بيضاء فيها خانات نائبة بإطار رمادي. الشريحة الثانية النسخة الداكنة.'
VARS = '--ink: #262626; --ink-2: #404040; --accent: #6E86E0; --hd: #6E86E0; --lab: #D9D9D9; --lab-ink: #404040; --pill: #D9D9D9; --bg: #FFFFFF;'
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .rm .ttl { position: absolute; top: 40px; inset-inline-start: 65px; margin: 0; font-size: 41.5px; font-weight: 400; line-height: 56px; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .rm .ttl { font-weight: 500; }
  .rm .hd { position: absolute; top: 113px; width: 267px; height: 50px; background: var(--hd); border-start-start-radius: 8px; border-start-end-radius: 8px; color: #fff; display: grid; place-items: center; }
  .rm .hd h2 { margin: 0; font-size: 22px; font-weight: 700; line-height: 1; }
  .rm .lab { position: absolute; inset-inline-start: 65px; width: 49px; height: 161px; background: var(--lab); border-start-start-radius: 8px; border-end-start-radius: 8px; display: flex; align-items: flex-end; justify-content: center; padding-bottom: 23px; }
  .rm .lab h3 { margin: 0; writing-mode: vertical-rl; transform: rotate(180deg); font-size: 18px; font-weight: 700; letter-spacing: .6px; color: var(--lab-ink); line-height: 1; }
  .rm .card { position: absolute; width: 267px; height: 161px; background: #fff; border-radius: 6px; box-shadow: 0 2px 6px rgb(0 0 0 / .16); padding: 16px 14px 0; display: flex; flex-direction: column; gap: 6px; }
  .rm .card p { margin: 0; height: 40px; border: 1px solid var(--pill); border-radius: 8px; display: grid; place-items: center; font-size: 18px; line-height: 1; color: var(--ink-2); }
  .rm .c1 { inset-inline-start: 121px; } .rm .c2 { inset-inline-start: 397px; } .rm .c3 { inset-inline-start: 673px; } .rm .c4 { inset-inline-start: 949px; }
  .rm .r1 { top: 169px; } .rm .r2 { top: 339px; } .rm .r3 { top: 508px; }
  /* النسخة الداكنة */
  .rm.dk { --bg: #212A5C; --ink: #FFFFFF; --hd: #34438C; --lab: #34438C; --lab-ink: #FFFFFF; background: var(--bg); }
  .rm.dk .card { box-shadow: none; }"""

COUNTS = [[2, 2, 2, 1], [2, 1, 2, 2], [1, 2, 2, 2]]


def slide():
    h = ['<h1 class="ttl">§TTL§</h1>']
    for c in range(1, 5):
        h.append('<div class="hd c%d"><h2>§Y%d§</h2></div>' % (c, c))
    for r in range(1, 4):
        h.append('<div class="lab r%d"><h3>§R%d§</h3></div>' % (r, r))
        for c in range(1, 5):
            h.append('<div class="card r%d c%d">%s</div>' % (r, c, '<p>§PH§</p>' * COUNTS[r - 1][c - 1]))
    return '\n    ' + '\n    '.join(h) + '\n  '


SLIDES = [slide(), slide()]
# الصنف rm على الإطار يأتي من غلاف داخلي: نضع الشريحة كلها في div يملأ الإطار
SLIDES = ['<div class="rm" style="position:absolute;inset:0">' + SLIDES[0] + '</div>',
          '<div class="rm dk" style="position:absolute;inset:0">' + SLIDES[1] + '</div>']

STR = {
    'ar': {'TTL': 'قالب خارطة طريق استراتيجية البيانات', 'Y1': 'السنة <bdi dir="ltr">1</bdi>', 'Y2': 'السنة <bdi dir="ltr">2</bdi>',
           'Y3': 'السنة <bdi dir="ltr">3</bdi>', 'Y4': 'السنة <bdi dir="ltr">4</bdi>',
           'R1': 'التخطيط', 'R2': 'العمليات', 'R3': 'المراجعة', 'PH': 'عنوان نائب'},
    'en': {'TTL': 'Data Strategy Roadmap PowerPoint Template', 'Y1': 'YEAR 1', 'Y2': 'YEAR 2', 'Y3': 'YEAR 3', 'Y4': 'YEAR 4',
           'R1': 'PLANNING', 'R2': 'PROCESS', 'R3': 'REVIEW', 'PH': 'Placeholder'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🗺️',
    'name': 'خارطة طريق استراتيجية البيانات', 'nameEn': 'Data Strategy Roadmap',
    'description': 'شريحتان (فاتحة وداكنة) لخارطة طريق بأربع سنوات وثلاثة مسارات: التخطيط والعمليات والمراجعة',
    'descriptionEn': 'Two slides (light and dark) of a 4-year roadmap across planning, process and review tracks',
    'sections': [
        {'title': 'خارطة الطريق (فاتحة)', 'titleEn': 'Roadmap (Light)'},
        {'title': 'خارطة الطريق (داكنة)', 'titleEn': 'Roadmap (Dark)'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ الشبكة أربعة أعمدة سنوات × ثلاثة صفوف، وكل بطاقة تتسع لخانتين نائبتين أو ثلاث.',
}
