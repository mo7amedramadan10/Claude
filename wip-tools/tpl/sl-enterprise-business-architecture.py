# -*- coding: utf-8 -*-
# نموذج «هندسة أعمال المؤسسة»: شريحة واحدة بثلاث طبقات كحلية (التطبيقات، أساس البيانات، مدخلات المصادر)
# بعنوان رأسي لكل طبقة وصندوق أبيض داخلي بأيقونات وتسميات، وثلاث لوحات رمادية يمينًا للأدوار بأيقونة ونقاط.
KEY = 'sl-enterprise-business-architecture'
TITLE = {'ar': 'هندسة أعمال المؤسسة', 'en': 'Enterprise Business Architecture'}
COMMENT = ('نموذج «هندسة أعمال المؤسسة»: كل الكتل مستطيلات CSS مدوّرة بإحداثيات مطلقة منطقية فتنعكس في العربية؛ '
           'العناوين الرأسية بـ writing-mode، والأيقونات SVG مصمتة بلون الكحلي أو الرمادي الداكن.')
VARS = '--ink: #1A1A1A; --accent: #1C4259; --bg: #FFFFFF; --navy: #1C4259; --mid: #466A80; --gray: #A6A6A6; --txt: #595959;'
FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

F = 'fill="currentColor"'
ICONS = {
    'pie': '<svg viewBox="0 0 48 48" aria-hidden="true"><path %s d="M22 4A20 20 0 1 0 42 26H22z"/><path %s d="M26 2v20h20A20 20 0 0 0 26 2z"/><path %s d="M27 26h16.5a20 20 0 0 1-5.5 12z"/></svg>' % (F, F, F),
    'doc': '<svg viewBox="0 0 48 48" aria-hidden="true"><path %s fill-rule="evenodd" d="M8 2h22l12 12v32H8zm3 3v38h28V16H28V5zm20 1v8h8z"/><path %s d="M15 20h20v2.4H15zm0 5h20v2.4H15zm0 5h20v2.4H15zm0 5h20v2.4H15zm0 5h14v2.4H15zM15 15h10v2.4H15z"/></svg>' % (F, F),
    'code': '<svg viewBox="0 0 48 48" aria-hidden="true"><path %s fill-rule="evenodd" d="M2 5h44v38H2zm3 9v26h38V14z"/><path %s d="M35 8h2v2h-2zm4 0h2v2h-2z" fill="#fff"/><path d="M19 21l-6 6 6 6M29 21l6 6-6 6M26 19l-4 16" fill="none" stroke="currentColor" stroke-width="2.4"/></svg>' % (F, F),
    'hub': '<svg viewBox="0 0 48 48" aria-hidden="true"><g stroke="currentColor" stroke-width="2.2"><path d="M24 24L24 6M24 24L40 15M24 24L40 34M24 24L24 42M24 24L8 34M24 24L8 15"/></g><circle %s cx="24" cy="24" r="6"/><circle %s cx="24" cy="5" r="4"/><circle %s cx="41" cy="14" r="4"/><circle %s cx="41" cy="34" r="4"/><circle %s cx="24" cy="43" r="4"/><circle %s cx="7" cy="34" r="4"/><circle %s cx="7" cy="14" r="4"/></svg>' % ((F,) * 7),
    'server': '<svg viewBox="0 0 48 48" aria-hidden="true"><path %s d="M5 2h38v10H5zm0 12h38v10H5zm0 12h38v10H5zM22 36h4v4h-4zM4 40h40v3H4z"/><path fill="#fff" d="M30 6h3v2h-3zm5 0h3v2h-3zm-5 12h3v2h-3zm5 0h3v2h-3zm-5 12h3v2h-3zm5 0h3v2h-3z"/></svg>' % F,
    'news': '<svg viewBox="0 0 48 48" aria-hidden="true"><path %s fill-rule="evenodd" d="M8 4h38v38a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4V12h6zm3 3v35a4 4 0 0 1-.6 1.6H42a1 1 0 0 0 1-1V7zM5 15v27a1.5 1.5 0 0 0 3 0V15z"/><path %s d="M15 11h24v3H15zm0 7h11v10H15zm14 0h10v2.4H29zm0 5h10v2.4H29zm-14 9h24v2.4H15zm0 5h24v2.4H15z"/></svg>' % (F, F),
    'check': '<svg viewBox="0 0 48 48" aria-hidden="true"><path %s fill-rule="evenodd" d="M6 2h36v44H6zm3 3v38h30V5z"/><path d="M13 12l2.5 2.5L20 10M13 22l2.5 2.5L20 20M13 32l2.5 2.5L20 30" fill="none" stroke="currentColor" stroke-width="2"/><path %s d="M24 11h12v2.4H24zm0 10h12v2.4H24zm0 10h12v2.4H24zM13 39h23v2H13z"/></svg>' % (F, F),
    'globe': '<svg viewBox="0 0 48 48" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.6"><circle cx="24" cy="24" r="21"/><ellipse cx="24" cy="24" rx="9" ry="21"/><path d="M3 24h42M7 13h34M7 35h34"/></g></svg>',
    'gear': '<svg viewBox="0 0 48 48" aria-hidden="true"><path %s fill-rule="evenodd" d="M20 2h8l1.2 6.2 4 1.7 5.2-3.6 5.6 5.6-3.6 5.2 1.7 4 6.2 1.2v8l-6.2 1.2-1.7 4 3.6 5.2-5.6 5.6-5.2-3.6-4 1.7L28 46h-8l-1.2-6.2-4-1.7-5.2 3.6-5.6-5.6 3.6-5.2-1.7-4L-.1 28v-8l6.2-1.2 1.7-4-3.6-5.2 5.6-5.6 5.2 3.6 4-1.7zm4 14a8 8 0 1 0 0 16 8 8 0 0 0 0-16z"/></svg>' % F,
    'flow': '<svg viewBox="0 0 48 48" aria-hidden="true"><path %s d="M16 1h16v9H16zM18 32h12v8H18zM2 34h12v8H2zm32 0h12v8H34zM24 13l6 6-6 6-6-6z"/><path d="M24 10v3M24 25v7M18 19H8v15M30 19h10v15" fill="none" stroke="currentColor" stroke-width="2"/></svg>' % F,
    'pin': '<svg viewBox="0 0 48 48" aria-hidden="true"><path %s fill-rule="evenodd" d="M24 2c-8.8 0-15 6.6-15 15 0 11 15 29 15 29s15-18 15-29C39 8.6 32.8 2 24 2zm0 9a6 6 0 1 0 0 12 6 6 0 0 0 0-12z"/></svg>' % F,
    'meet': '<svg viewBox="0 0 74 60" aria-hidden="true"><g %s><ellipse cx="37" cy="28" rx="20" ry="11"/><rect x="30" y="38" width="14" height="8" rx="2"/><rect x="28" y="50" width="18" height="6" rx="3"/>'
            '<rect x="30" y="2" width="6" height="9" rx="2"/><rect x="39" y="2" width="6" height="9" rx="2"/><rect x="21" y="5" width="6" height="9" rx="2" transform="rotate(-25 24 9)"/><rect x="47" y="5" width="6" height="9" rx="2" transform="rotate(25 50 9)"/>'
            '<path d="M3 26h9l3 12H6zm0 14h12v4H3zM71 26h-9l-3 12h9zm0 14H59v4h12z"/><path d="M5 44h2v10H5zm62 0h2v10h-2z"/><path d="M12 14h6l2 9h-7zm44 0h6l-1 9h-7z"/></g></svg>' % F,
    'dev': '<svg viewBox="0 0 54 68" aria-hidden="true"><path %s fill-rule="evenodd" d="M27 2c-9 0-15 7-15 16v14h7.5a12 12 0 0 0 15 0H42V18C42 9 36 2 27 2zm0 6c5.5 0 9 3.5 9.5 9-4-1-8-3.5-10-6.5-1.5 3-5 5.5-9 6.5.5-5.5 4-9 9.5-9zM17 22c0 6 4.5 11 10 11s10-5 10-11z"/>'
           '<path %s d="M2 66c0-11 7-19 16-21l9 6 9-6c9 2 16 10 16 21z"/><rect x="11" y="44" width="32" height="20" rx="2" fill="#fff"/><rect x="13" y="46" width="28" height="16" rx="1" %s/><path d="M24 50l-3 4 3 4M30 50l3 4-3 4M28.5 49.5l-3 9" fill="none" stroke="#fff" stroke-width="1.4"/></svg>' % (F, F, F),
    'ops': '<svg viewBox="0 0 66 66" aria-hidden="true"><path %s d="M38 6a9 9 0 0 1 17 4 8 8 0 0 1 1 16H34a7 7 0 0 1 0-14 9 9 0 0 1 4-6z" fill="none" stroke="currentColor" stroke-width="2.6"/>'
           '<path %s fill-rule="evenodd" d="M2 34h30v22H2zm3 3v16h24V37zM13 56h8v4h5v3H8v-3h5z"/><path d="M12 28a12 12 0 0 1 12-12" fill="none" stroke="currentColor" stroke-width="2.6"/><path %s d="M7 26l5 5 5-5z"/><path d="M54 36a12 12 0 0 1-12 12" fill="none" stroke="currentColor" stroke-width="2.6"/><path %s d="M58 38l-4-5-5 5z"/></svg>' % ('', F, F, F),
}

STYLE = """  .ttl { position: absolute; top: 37px; inset-inline-start: 65px; margin: 0; font-size: 41px; line-height: 56px; font-weight: 400; color: #000; white-space: nowrap; }
  html[lang="ar"] .ttl { font-size: 44px; font-weight: 500; }
  .lay { position: absolute; inset-inline-start: 60px; width: 913px; background: var(--navy); border-radius: 18px; }
  .lay .vt { position: absolute; top: 0; inset-inline-start: 0; width: 60px; height: 100%; display: flex; align-items: center; justify-content: center; margin: 0;
             font-size: 18px; letter-spacing: 0.4px; color: #fff; white-space: nowrap; }
  /* النص الرأسي في وسم داخلي حتى تبقى إزاحات الصندوق المنطقية بالاتجاه الأفقي */
  .vt span, .tile.v span { writing-mode: vertical-rl; transform: rotate(180deg); }
  .lay .in { position: absolute; top: 12px; inset-inline-start: 60px; width: 842px; background: #fff; border-radius: 12px; }
  .l1 { top: 111px; height: 165px; } .l1 .in { height: 140px; }
  .l2 { top: 291px; height: 230px; } .l2 .in { top: 14px; height: 202px; background: var(--mid); }
  .l3 { top: 535px; height: 164px; } .l3 .in { top: 14px; height: 139px; }
  .ap { position: absolute; top: 28px; width: 190px; text-align: center; color: var(--navy); }
  .ap .ic { display: block; width: 46px; height: 46px; margin: 0 auto; }
  .ap p { margin: 22px 0 0; font-size: 18px; line-height: 24px; color: var(--ink); white-space: nowrap; }
  .ic svg { display: block; width: 100%; height: 100%; }
  .bx { position: absolute; top: 19px; height: 165px; background: #fff; border-radius: 6px; }
  .bx1 { inset-inline-start: 20px; width: 380px; } .bx2 { inset-inline-start: 413px; width: 408px; }
  .cyl { position: absolute; top: 26px; width: 85px; height: 85px; }
  .cyl svg { position: absolute; inset: 0; width: 85px; height: 85px; }
  .cyl b { position: relative; display: block; padding-top: 30px; text-align: center; font-size: 18px; font-weight: 400; color: #fff; }
  .ds { position: absolute; top: 130px; inset-inline-start: 0; width: 380px; margin: 0; text-align: center; font-size: 17px; line-height: 22px; color: var(--ink); }
  .tile { position: absolute; background: var(--navy); color: #fff; display: flex; align-items: center; justify-content: center; text-align: center; margin: 0; font-size: 14.5px; line-height: 18px; letter-spacing: 0.2px; }
  html[lang="ar"] .tile { font-size: 16px; letter-spacing: 0; }
  .src { position: absolute; top: 17px; width: 130px; text-align: center; color: var(--navy); }
  .src .ic { display: block; width: 44px; height: 44px; margin: 0 auto; }
  .src p { margin: 17px 0 0; font-size: 18px; line-height: 23px; color: var(--ink); }
  html[lang="ar"] .ap p, html[lang="ar"] .src p { font-size: 17px; line-height: 21px; }
  .rp { position: absolute; inset-inline-start: 993px; width: 251px; height: 178px; background: var(--gray); border-radius: 18px; }
  .rp h3 { margin: 0; height: 48px; display: flex; align-items: center; justify-content: center; font-size: 18px; font-weight: 400; color: #fff; white-space: nowrap; }
  .rp .in { position: absolute; top: 49px; inset-inline-start: 7px; width: 238px; height: 122px; background: #fff; border-radius: 10px; }
  .rp .ic { position: absolute; top: 31px; inset-inline-start: 14px; width: 76px; height: 64px; color: #262626; }
  .rp ul { position: absolute; top: 28px; inset-inline-start: 104px; width: 132px; margin: 0; padding: 0; padding-inline-start: 26px; font-size: 17.5px; line-height: 22.5px; color: var(--txt); }
  .r1 { top: 115px; } .r2 { top: 318px; } .r3 { top: 521px; }
  .r3 ul { top: 15px; }"""


def icon(k):
    return '<span class="ic">%s</span>' % ICONS[k]


CYL = ('<svg viewBox="0 0 85 85" aria-hidden="true"><path fill="var(--navy)" d="M1 12v61c0 6.6 18.6 11 41.5 11S84 79.6 84 73V12z"/>'
       '<ellipse cx="42.5" cy="12" rx="41.5" ry="11" fill="#768D9B" stroke="var(--navy)" stroke-width="1.5"/></svg>')

L1 = ('<div class="lay l1"><p class="vt"><span>§APP§</span></p><div class="in">'
      + ''.join('<div class="ap" style="inset-inline-start:%dpx">%s<p>§A%d§</p></div>' % (x - 120 - 95, icon(k), i)
                for i, (x, k) in enumerate(((256, 'pie'), (449, 'doc'), (640, 'code'), (833, 'hub'))))
      + '</div></div>')
L2 = ('<div class="lay l2"><p class="vt"><span>§DF§</span></p><div class="in">'
      '<div class="bx bx1">'
      + ''.join('<div class="cyl" style="inset-inline-start:%dpx">%s<b>§CY%d§</b></div>' % (x - 140 - 42, CYL, i) for i, x in enumerate((229, 335, 440)))
      + '<p class="ds">§DS§</p></div>'
      '<div class="bx bx2">'
      '<p class="tile v" style="top:13px; inset-inline-start:24px; width:65px; height:139px"><span>§INT§</span></p>'
      '<p class="tile" style="top:14px; inset-inline-start:97px; width:160px; height:65px">§DA§</p>'
      '<p class="tile" style="top:86px; inset-inline-start:97px; width:160px; height:66px">§DM§</p>'
      '<p class="tile v" style="top:13px; inset-inline-start:264px; width:45px; height:139px"><span>§SEC§</span></p>'
      '<p class="tile v" style="top:13px; inset-inline-start:316px; width:46px; height:139px"><span>§OPS§</span></p>'
      '</div></div></div>')
L3 = ('<div class="lay l3"><p class="vt"><span>§SI§</span></p><div class="in">'
      + ''.join('<div class="src" style="inset-inline-start:%dpx">%s<p>§S%d§</p></div>' % (x - 120 - 65, icon(k), i)
                for i, (x, k) in enumerate(((200, 'server'), (311, 'news'), (428, 'check'), (542, 'globe'), (661, 'gear'), (782, 'flow'), (900, 'pin'))))
      + '</div></div>')
RP = ''.join('<div class="rp r%d"><h3>§R%d§</h3><div class="in">%s<ul><li>§R%dA§</li><li>§R%dB§</li><li>§R%dC§</li></ul></div></div>'
             % (i, i, icon(k), i, i, i) for i, k in ((1, 'meet'), (2, 'dev'), (3, 'ops')))

SLIDES = ['\n    <h1 class="ttl">§TTL§</h1>\n    ' + L1 + '\n    ' + L2 + '\n    ' + L3 + '\n    ' + RP + '\n  ']

STR = {
    'en': {'TTL': 'Enterprise Business Architecture PowerPoint Template',
           'APP': 'APPLICATION', 'DF': 'DATA FOUNDATION', 'SI': 'SOURCE INPUT',
           'A0': 'ANALYSIS', 'A1': 'HOC ANALYSIS', 'A2': 'INTERACTIVE WEB', 'A3': 'ENTERPRISE APP',
           'CY0': 'RDBMS', 'CY1': 'OLTP', 'CY2': 'Cloud', 'DS': 'DATA STORE',
           'INT': 'INTEGRATION', 'DA': 'DATA ACCESS', 'DM': 'DATA<br>MANAGEMENT', 'SEC': 'SECURITY', 'OPS': 'OPERATIONS',
           'S0': 'CRM<br>Systems', 'S1': 'Web<br>Logs', 'S2': 'Docs', 'S3': 'Social<br>Networks', 'S4': 'AI<br>generated',
           'S5': 'Sensor<br>Data', 'S6': 'Location<br>Data',
           'R1': 'EXECUTIVE TEAM', 'R1A': 'VISION', 'R1B': 'STRATEGY', 'R1C': 'BUDGET',
           'R2': 'PRODUCT ENGINEERING', 'R2A': 'BUILD', 'R2B': 'TEST', 'R2C': 'DEPLOY',
           'R3': 'IT OPERATIONS', 'R3A': 'PROVISION', 'R3B': 'MONITOR', 'R3C': 'INCIDENT RESPONSE'},
    'ar': {'TTL': 'قالب هندسة أعمال المؤسسة',
           'APP': 'التطبيقات', 'DF': 'أساس البيانات', 'SI': 'مدخلات المصادر',
           'A0': 'التحليل', 'A1': 'التحليل المخصص', 'A2': 'الويب التفاعلي', 'A3': 'تطبيق المؤسسة',
           'CY0': 'علائقية', 'CY1': 'المعاملات', 'CY2': 'السحابة', 'DS': 'مخزن البيانات',
           'INT': 'التكامل', 'DA': 'الوصول إلى البيانات', 'DM': 'إدارة<br>البيانات', 'SEC': 'الأمن', 'OPS': 'العمليات',
           'S0': 'أنظمة<br>العملاء', 'S1': 'سجلات<br>الويب', 'S2': 'المستندات', 'S3': 'الشبكات<br>الاجتماعية', 'S4': 'الذكاء<br>الاصطناعي',
           'S5': 'بيانات<br>المستشعرات', 'S6': 'بيانات<br>الموقع',
           'R1': 'الفريق التنفيذي', 'R1A': 'الرؤية', 'R1B': 'الاستراتيجية', 'R1C': 'الميزانية',
           'R2': 'هندسة المنتج', 'R2A': 'البناء', 'R2B': 'الاختبار', 'R2C': 'النشر',
           'R3': 'عمليات تقنية المعلومات', 'R3A': 'التجهيز', 'R3B': 'المراقبة', 'R3C': 'الاستجابة للحوادث'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🏛️',
    'name': 'هندسة أعمال المؤسسة', 'nameEn': 'Enterprise Business Architecture',
    'description': 'شريحة لطبقات هندسة المؤسسة: التطبيقات وأساس البيانات ومدخلات المصادر، مع أدوار الفرق الثلاثة',
    'descriptionEn': 'One slide of enterprise architecture layers (application, data foundation, source input) with three team roles',
    'sections': [{'title': 'طبقات هندسة أعمال المؤسسة', 'titleEn': 'Enterprise Architecture Layers'}],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والطبقات والأيقونات والألوان، وغيّر النصوص فقط.',
}
