# -*- coding: utf-8 -*-
# نموذج «نهج منهجية غريد»: شريحة واحدة تشرح تقدير درجة اليقين في الأدلة على خمس خطوات (A–E) بمخطط تدفق.
KEY = 'sl-grade-methodology-approach'
TITLE = {'ar': 'نهج منهجية غريد', 'en': 'GRADE Methodology Approach'}
COMMENT = 'نموذج «نهج منهجية غريد»: شريط خطوات A–E بدوائر زرقاء فوق لوحة رمادية، ثم مخطط تدفق: نوعا الدراسات، ودرجات اليقين الأولية بنقاط بنفسجية، وصندوقا المجالات التي تخفض الدرجة وترفعها، ثم الدرجة الناتجة.'
VARS = '--ink: #1A1A1A; --text: #262626; --accent: #448FEC; --bg: #FFFFFF; --panel: #F2F2F2; --blue: #448FEC; --line: #428DEA; --frame: #4A8AD9; --green: #4FC394; --orange: #EA9923; --purple: #7F2CC4; --purple-2: #380564;'

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .frame h1, .frame p { margin: 0; }
  .ttl { position: absolute; top: 44px; inset-inline-start: 64px; font-size: 42px; line-height: 1; font-weight: 400; color: #000; white-space: nowrap; letter-spacing: 0; }
  html[lang="ar"] .ttl { font-weight: 500; top: 38px; }
  /* شريط الخطوات A–E */
  .band { position: absolute; top: 137px; inset-inline-start: 64px; width: 1152px; height: 116px; border-radius: 14px; background: var(--panel); }
  .stp { position: absolute; top: 105px; width: 220px; text-align: center; }
  .stp b { display: block; width: 63px; height: 63px; margin: 0 auto; border-radius: 50%; background: var(--blue); color: #fff; font-size: 28px; line-height: 63px; font-weight: 700; }
  .stp span { display: block; max-width: 186px; margin: 14px auto 0; font-size: 14.5px; line-height: 17px; color: var(--text); text-transform: uppercase; }
  html[lang="ar"] .stp span { font-size: 16px; line-height: 20px; margin-top: 12px; max-width: 200px; }
  .stp.a { inset-inline-start: 82px; } .stp.b { inset-inline-start: 306px; } .stp.c { inset-inline-start: 530px; }
  .stp.d { inset-inline-start: 754px; } .stp.e { inset-inline-start: 979px; }
  /* الرسم الموجّه: الأسهم والقوس الأيمن والإطار المنقّط (يُعكس في العربية) */
  .flow { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .flow { transform: scaleX(-1); }
  .flow .ar { stroke: var(--line); stroke-width: 2.6; fill: none; } .flow .hd { fill: var(--line); }
  /* نوعا الدراسات */
  .stu { position: absolute; width: 190px; text-align: center; }
  .stu i { display: grid; place-items: center; width: 93px; height: 93px; margin: 0 auto; border-radius: 50%; color: #fff; }
  .stu i svg { width: 46px; height: 46px; }
  .stu span { display: block; max-width: 150px; margin: 12px auto 0; font-size: 14.5px; line-height: 17px; color: var(--text); text-transform: uppercase; }
  html[lang="ar"] .stu span { font-size: 16px; line-height: 20px; }
  .stu.s-r { top: 320px; inset-inline-start: 16px; } .stu.s-r i { background: var(--green); }
  .stu.s-n { top: 481px; inset-inline-start: 16px; } .stu.s-n i { background: var(--orange); }
  /* الدرجات ونقاطها */
  .pill { position: absolute; height: 40px; border-radius: 20px; background: var(--panel); text-align: center; font-size: 16px; line-height: 40px; font-weight: 700; color: var(--ink); white-space: nowrap; }
  .lv { inset-inline-start: 190px; width: 124px; }
  .dots { inset-inline-start: 334px; width: 128px; display: flex; align-items: center; gap: 10.5px; padding-inline-start: 9.5px; }
  .dots em { flex: none; width: 19px; height: 19px; border-radius: 50%; background: #D8D8D8; border: 2px solid #BEBDC3; }
  .dots em.on { background: var(--purple); border-color: var(--purple-2); }
  .r1 { top: 346px; } .r2 { top: 428px; } .r3 { top: 507px; } .r4 { top: 588px; }
  .res { inset-inline-start: 1090px; width: 126px; font-size: 18px; }
  .o1 { top: 334px; } .o2 { top: 416px; } .o3 { top: 495px; } .o4 { top: 576px; }
  html[lang="ar"] .pill { font-weight: 800; line-height: 46px; }
  html[lang="ar"] .stp b { line-height: 66px; }
  /* صندوقا المجالات */
  .box { position: absolute; top: 288px; height: 376px; border: 3px solid var(--frame); border-radius: 22px; }
  .box::before { content: ""; position: absolute; inset: 12px; border-radius: 16px; background: var(--panel); }
  .box.dn { inset-inline-start: 511px; width: 294px; } .box.up { inset-inline-start: 820px; width: 183px; }
  .dm { position: absolute; width: 150px; text-align: center; }
  .dm i { display: grid; place-items: center; width: 64px; height: 64px; margin: 0 auto; border-radius: 50%; background: var(--blue); color: #fff; }
  .dm i svg { width: 38px; height: 38px; }
  .dm span { display: block; margin-top: var(--g, 10px); font-size: 13.5px; line-height: 15px; font-weight: 700; color: var(--ink); }
  html[lang="ar"] .dm span { font-size: 15px; line-height: 18px; font-weight: 800; }
  .d1 { top: 320px; inset-inline-start: 510px; } .d2 { top: 320px; inset-inline-start: 656px; }
  .d3 { top: 433px; inset-inline-start: 510px; } .d4 { top: 433px; inset-inline-start: 656px; }
  .d5 { top: 525px; inset-inline-start: 583px; }
  .u1 { top: 317px; inset-inline-start: 835px; --g: 9px; } .u2 { top: 416px; inset-inline-start: 835px; --g: 9px; } .u3 { top: 516px; inset-inline-start: 835px; --g: 9px; }
  .u3 span { max-width: 104px; margin-inline: auto; }"""

ST = 'fill="none" stroke="currentColor" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
ICONS = {
    'dice': '<svg viewBox="0 0 24 24" %s><rect x="5" y="4" width="14" height="16" rx="2.2" stroke-width="1.3"/><g fill="currentColor" stroke="none"><circle cx="9.5" cy="8" r="1.1"/><circle cx="14.5" cy="8" r="1.1"/><circle cx="9.5" cy="12" r="1.1"/><circle cx="14.5" cy="12" r="1.1"/><circle cx="9.5" cy="16" r="1.1"/><circle cx="14.5" cy="16" r="1.1"/></g></svg>' % ST,
    'scope': '<svg viewBox="0 0 24 24" %s><path d="M3.5 12.2 16.4 7l1.4 3.4-12.9 5.2z"/><path d="M16.9 6.6 20 5.4l1.6 3.9-3.1 1.2"/><path d="M3 12.4l.9 2.3"/><path d="M10.6 13.4 7.8 20.5M11.8 13l2.6 7.5M11.2 13.6v7.2"/></svg>' % ST,
    'scale': '<svg viewBox="0 0 24 24" %s><path d="M12 4.2v14.6M8.5 19.6h7M5 7.4h14"/><path d="M5.6 7.6 3.4 12.6h4.4zM18.4 7.6l-2.2 5h4.4z"/><path d="M3.2 12.8a2.4 1.6 0 0 0 4.8 0M16 12.8a2.4 1.6 0 0 0 4.8 0"/><circle cx="12" cy="3.6" r=".7"/></svg>' % ST,
    'swap': '<svg viewBox="0 0 24 24" %s><path d="M19 9.3H5l3-3"/><path d="M5 14.7h14l-3 3"/></svg>' % ST,
    'path': '<svg viewBox="0 0 24 24" %s><circle cx="17.6" cy="6" r="1.2"/><circle cx="6" cy="18" r="1.2"/><path d="M16.3 6.3c-2.8.4-4.6 1.3-4.6 3.2 0 2.3 4.4 2.3 4.4 4.9 0 2.6-3.2 3.6-8.8 3.6" stroke-dasharray=".2 1.6"/></svg>' % ST,
    'orbit': '<svg viewBox="0 0 24 24" %s><circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="4.2"/><circle cx="12" cy="12" r="1.9"/><g fill="currentColor" stroke="none"><circle cx="6.6" cy="7.9" r="1.4"/><circle cx="12.3" cy="19" r="1.3"/><circle cx="17.4" cy="7.2" r="1.1"/></g></svg>' % ST,
    'seesaw': '<svg viewBox="0 0 24 24" %s><circle cx="7" cy="9.5" r="2.6"/><path d="M7 12.1v2"/><path d="M16.8 6.4l-2.6 4.6h5.2z"/><path d="M3.2 15.4l17.4-3.2"/><path d="M10.6 14.3 12 18.6l1.6-4.6M9.6 19h4.8"/></svg>' % ST,
    'chart': '<svg viewBox="0 0 24 24" %s><path d="M5.5 4v15.5H20"/><path d="M8 15.5l2.6-2.6 1.8 1.6 4.5-5.2"/><path d="M14.6 9.2h2.6v2.5"/></svg>' % ST,
    'large': '<svg viewBox="0 0 24 24" %s><path d="M17.5 3.5v16h-8"/><path d="M6.5 9h9M8.5 12h7"/><path d="M10.5 16.2 13 14.6l2.5 1.6-2.5 1.6z" fill="currentColor"/></svg>' % ST,
    'oppose': '<svg viewBox="0 0 24 24" %s><path d="M17.5 3.5v16h-8"/><path d="M14.5 9.6h-4.4M10.1 9.6l1.4-1.2M10.1 9.6l1.4 1.2"/><path d="M3.2 14.8 6.4 13l3.2 1.8-3.2 1.8z"/><path d="M10.6 14.8l3.2-1.8 3.2 1.8-3.2 1.8z" fill="currentColor"/></svg>' % ST,
}


def arrow(x1, x2, y):
    # سهم أفقي: خط ثم رأس مثلث
    return '<path class="ar" d="M%d,%d H%d"/><polygon class="hd" points="%d,%.1f %d,%d %d,%.1f"/>' % (x1, y, x2 - 6, x2 - 9, y - 5.5, x2, y, x2 - 9, y + 5.5)


FLOW = ('<svg class="flow" viewBox="0 0 1280 720" aria-hidden="true">'
        '<rect x="500" y="276" width="512" height="397" rx="30" fill="none" stroke="#D4D4D4" stroke-width="3" stroke-dasharray="4 4"/>'
        + arrow(163, 186, 367) + arrow(313, 333, 367) + arrow(465, 487, 367)
        + arrow(163, 186, 527) + arrow(313, 333, 527) + arrow(465, 487, 527)
        + '<path class="ar" d="M1003,475 H1056 M1056,353 V597"/>'
        + arrow(1056, 1087, 354) + arrow(1056, 1087, 436) + arrow(1056, 1087, 518) + arrow(1056, 1087, 597)
        + '</svg>')


def dots(n):
    return ''.join('<em class="on"></em>' if i < n else '<em></em>' for i in range(4))


SLIDE = ('\n    <h1 class="ttl">§TTL§</h1>\n    <div class="band"></div>'
         + ''.join('\n    <p class="stp %s"><b>%s</b><span>§S%s§</span></p>' % (k, k.upper(), k.upper()) for k in 'abcde')
         + '\n    ' + FLOW
         + '\n    <p class="stu s-r"><i>%s</i><span>§RAND§</span></p>' % ICONS['dice']
         + '\n    <p class="stu s-n"><i>%s</i><span>§NONR§</span></p>' % ICONS['scope']
         + ''.join('\n    <p class="pill lv r%d">§V%d§</p><p class="pill dots r%d" aria-label="§V%d§">%s</p>' % (i, i, i, i, dots(5 - i)) for i in range(1, 5))
         + '\n    <div class="box dn"></div><div class="box up"></div>'
         + ''.join('\n    <p class="dm %s"><i>%s</i><span>§%s§</span></p>' % (c, ICONS[ic], t)
                   for c, ic, t in (('d1', 'scale', 'DN1'), ('d2', 'swap', 'DN2'), ('d3', 'path', 'DN3'), ('d4', 'orbit', 'DN4'), ('d5', 'seesaw', 'DN5'),
                                    ('u1', 'chart', 'UP1'), ('u2', 'large', 'UP2'), ('u3', 'oppose', 'UP3')))
         + ''.join('\n    <p class="pill res o%d">§V%d§</p>' % (i, i) for i in range(1, 5))
         + '\n  ')

SLIDES = [SLIDE]

STR = {
    'en': {'TTL': 'GRADE Methodology Approach Slide Template',
           'SA': 'TYPE OF STUDIES IN THE EVIDENCE SYNTHESIS', 'SB': 'INITIAL CERTAINTY OF EVIDENCE (COE)',
           'SC': 'FIVE DOMAINS CAN DOWNGRADE THE COE', 'SD': 'THREE DOMAINS CAN UPGRADE THE COE', 'SE': 'RESULTING GRADE COE',
           'RAND': 'RANDOMIZED STUDIES', 'NONR': 'NON-RANDOMIZED STUDIES',
           'V1': 'High', 'V2': 'MODERATE', 'V3': 'LOW', 'V4': 'VERY LOW',
           'DN1': 'Risk of Bias', 'DN2': 'Inconsistency', 'DN3': 'Indirectness', 'DN4': 'Imprecision', 'DN5': 'Publication Bias',
           'UP1': 'Dose-Response', 'UP2': 'Large Effect', 'UP3': 'Opposing Residual Confounding'},
    'ar': {'TTL': 'قالب شريحة نهج منهجية «غريد»',
           'SA': 'نوع الدراسات في تجميع الأدلة', 'SB': 'اليقين الأولي في الأدلة',
           'SC': 'خمسة مجالات قد تخفض درجة اليقين', 'SD': 'ثلاثة مجالات قد ترفع درجة اليقين', 'SE': 'درجة اليقين الناتجة وفق غريد',
           'RAND': 'دراسات عشوائية', 'NONR': 'دراسات غير عشوائية',
           'V1': 'مرتفع', 'V2': 'متوسط', 'V3': 'منخفض', 'V4': 'منخفض جدًا',
           'DN1': 'خطر التحيز', 'DN2': 'عدم الاتساق', 'DN3': 'عدم المباشرة', 'DN4': 'عدم الدقة', 'DN5': 'تحيز النشر',
           'UP1': 'الجرعة والاستجابة', 'UP2': 'أثر كبير', 'UP3': 'تشويش متبقٍّ معاكس'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'ops', 'icon': '🧪',
    'name': 'نهج منهجية غريد', 'nameEn': 'GRADE Methodology Approach',
    'description': 'شريحة واحدة تشرح منهجية غريد لتقدير اليقين في الأدلة: خمس خطوات ومخطط تدفق للدرجات والمجالات',
    'descriptionEn': 'One slide explaining the GRADE certainty-of-evidence method: five steps and a flow of levels and domains',
    'sections': [
        {'title': 'نهج منهجية غريد', 'titleEn': 'GRADE Methodology Approach'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ عدد النقاط البنفسجية (الصنف on) يمثل مستوى اليقين في كل صف، والأسهم والإطار المنقّط رسم SVG.',
}
