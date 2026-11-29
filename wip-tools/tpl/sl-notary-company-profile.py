# -*- coding: utf-8 -*-
# نموذج «الملف التعريفي لشركة توثيق»: عشر شرائح بلونين (كحلي وأصفر ذهبي) وصور فوتوغرافية بالأبيض والأسود.
# الصور التي يعلوها في الأصل مربع أو صندوق ملوّن مطبوع داخل الصورة تُعكس أفقيًا في العربية حتى يبقى المطبوع تحت الصندوق المعكوس.
KEY = 'sl-notary-company-profile'
TITLE = {'ar': 'الملف التعريفي لشركة توثيق', 'en': 'Notary Company Profile'}
COMMENT = 'نموذج «الملف التعريفي لشركة توثيق»: غلافان، نظرة عامة، من نحن، المستشارون، الخبرات، ملف المحامي، دراسة حالة، التواصل، والشكر؛ كتل كحلية وصفراء بإحداثيات مطلقة وصور مقصوصة من الأصل.'
VARS = '--ink: #2B2B2B; --navy: #022F46; --accent: #E7A41F; --yel: #E7A41F; --bg: #FFFFFF; --muted: #595959;'

A = '/templates/freeform/sl-notary-company-profile/assets/'


def R(x, y, w=None, h=None):
    """موضع مطلق بإحداثيات الأصل الإنجليزي (البداية = اليسار في الإنجليزية)."""
    s = 'top:%dpx;inset-inline-start:%dpx;' % (y, x)
    if w is not None: s += 'width:%dpx;' % w
    if h is not None: s += 'height:%dpx;' % h
    return s


def blk(cls, x, y, w, h):
    return '<div class="b %s" style="%s"></div>' % (cls, R(x, y, w, h))


def img(name, alt, x, y, w, h, mir=False):
    return '<img class="ph%s" src="%s%s.jpg" alt="%s" style="%s">' % (' mir' if mir else '', A, name, alt, R(x, y, w, h))


def txt(tag, cls, x, y, w, body):
    return '<%s class="%s" style="%s">%s</%s>' % (tag, cls, R(x, y, w), body, tag)


ICONS = {
    # توقيع بقلم حبر
    'sign': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 18.5c1.5-3 3-4.5 3.6-3.6.6.9-1.6 3.8-.6 4 1 .2 2-2.6 3-2.3.9.3-.3 2.2.6 2.3.8.1 1.6-1.4 2.5-1.6.8-.2.9.9 1.9.8"/><path d="M13 15.5l8-8.5-1.6-1.5-8 8.5-.6 2.1z"/><path d="M18.2 4.8l1.6 1.5M21 7l1.2-1.3"/></svg>',
    # ميزان العدالة
    'scales': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="4.2" r="1"/><path d="M12 5.2V20M7.5 20.5h9M9 20.5v-1h6v1M4 6.5h16"/><path d="M5 6.5L2.3 13h5.4zM19 6.5L16.3 13h5.4z"/><path d="M2.3 13a2.7 2 0 0 0 5.4 0M16.3 13a2.7 2 0 0 0 5.4 0"/></svg>',
    # علامة صح
    'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6.5 12.5l3.6 3.4 7.4-7.6"/></svg>',
    # كتب على رف
    'books': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="4" height="17"/><rect x="7" y="5" width="4" height="15"/><rect x="11.5" y="6" width="4" height="14"/><rect x="15.5" y="7.5" width="4" height="12.5"/><path d="M2 21.5h20M4.5 6v3M8.5 8v3M13 9v6M17 10v3"/></svg>',
    'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" aria-hidden="true"><path d="M12 21s-6-6.2-6-11a6 6 0 0 1 12 0c0 4.8-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/></svg>',
    'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="6" width="18" height="12"/><path d="M3 6l9 7 9-7M3 18l7-6M21 18l-7-6"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" aria-hidden="true"><path d="M5 3.5l3.2-.5 1.8 4.4-2.2 1.6a11 11 0 0 0 7.2 7.2l1.6-2.2 4.4 1.8-.5 3.2c-.2 1-1 1.5-2 1.5C10.6 20.5 3.5 13.4 3.5 5.5c0-1 .5-1.8 1.5-2z"/></svg>',
}

STYLE = """  .b { position: absolute; }
  .yel { background: var(--yel); } .navy { background: var(--navy); }
  .ph { position: absolute; object-fit: cover; display: block; }
  /* الصور التي فيها صندوق مطبوع تُعكس في العربية لتطابق موضع الصندوق المعكوس */
  html[dir="rtl"] .ph.mir { transform: scaleX(-1); }
  .ttl, .p, .hd { position: absolute; margin: 0; }
  .ttl { font-size: 52px; font-weight: 700; line-height: 62px; color: var(--navy); letter-spacing: -0.3px; }
  .p { font-size: 17.4px; line-height: 25px; color: var(--ink); }
  .p + .p { margin-top: 0; }
  .p .gap { display: block; height: 24px; }
  .hd { font-size: 29px; font-weight: 700; line-height: 32px; color: #262626; }
  .wh { color: #FFFFFF; }
  .dots { position: absolute; background-image: radial-gradient(circle, currentColor 2.2px, transparent 2.8px); background-size: 22px 22px; }
  .ic { position: absolute; display: grid; place-items: center; color: #FFFFFF; }
  .ic svg { width: 100%; height: 100%; }
  html[lang="ar"] .ttl { font-weight: 800; letter-spacing: 0; }
  html[lang="ar"] .p { font-size: 18px; line-height: 26px; }
  html[lang="ar"] .hd { font-weight: 800; }
  /* الغلافان */
  .cv .frm { position: absolute; background: rgb(231 164 31 / .85); }
  .cv .big { position: absolute; margin: 0; font-size: 70px; font-weight: 700; line-height: 86px; color: var(--navy); letter-spacing: -0.5px; }
  .cv .big span { display: block; }
  .cv .sub { position: absolute; margin: 0; font-size: 29px; font-weight: 400; line-height: 34px; letter-spacing: 7px; color: #262626; white-space: nowrap; }
  html[lang="ar"] .cv .big { font-weight: 800; letter-spacing: 0; font-size: 76px; }
  html[lang="ar"] .cv .sub { letter-spacing: 0; word-spacing: 6px; font-size: 30px; }
  .s2 .big { color: #FFFFFF; } .s2 .big .y { color: var(--yel); } .s2 .sub { color: #FFFFFF; }
  /* صندوقا نظرة عامة */
  .s3 .card { position: absolute; display: flex; align-items: center; color: #FFFFFF; }
  .s3 .card .cir { flex: none; width: 84px; height: 84px; border-radius: 50%; display: grid; place-items: center; margin-inline-start: 24px; }
  .s3 .card .cir svg { width: 54px; height: 54px; }
  .s3 .card p { margin: 0 0 0 0; margin-inline-start: 29px; font-size: 17.4px; line-height: 25px; width: 245px; }
  html[lang="ar"] .s3 .card p { font-size: 18px; line-height: 26px; }
  /* من نحن: بندا الصح */
  .s4 .chk { position: absolute; width: 30px; height: 30px; border-radius: 50%; background: var(--navy); color: #fff; padding: 6px; }
  .s4 .p.tight { line-height: 22.5px; }
  html[lang="ar"] .s4 .p.tight { line-height: 25px; }
  /* المستشارون */
  .s5 .num { position: absolute; margin: 0; font-size: 50px; font-weight: 700; line-height: 56px; color: var(--yel); }
  .s5 .lbl { position: absolute; margin: 0; font-size: 25px; font-weight: 400; line-height: 30px; color: #FFFFFF; }
  .s5 .rule { position: absolute; height: 1px; background: #33536A; }
  /* الخبرات */
  .s6 .hy { color: var(--yel); font-size: 22.4px; line-height: 26px; }
  .s6 .rule { position: absolute; height: 1px; background: #2F5068; }
  /* ملف المحامي */
  .s7 .hs { font-size: 25.3px; line-height: 28px; }
  /* دراسة حالة */
  .s8 .bx { position: absolute; background: var(--yel); }
  .s8 .hd { font-size: 23px; line-height: 29px; }
  /* التواصل */
  .s9 .cir { position: absolute; width: 41px; height: 41px; border-radius: 50%; background: var(--navy); color: #fff; padding: 10px; }
  .s9 .hd { font-size: 23px; line-height: 28px; color: var(--navy); }
  .s9 .v { position: absolute; margin: 0; font-size: 18px; line-height: 23px; color: var(--muted); }
  .s9 .v.em { margin-top: 4px; }
  .s9 .v.tel { font-size: 20px; line-height: 26px; word-spacing: 3px; }
  html[lang="ar"] .s9 .v { line-height: 26px; }
  /* الشكر */
  .s10 .big { position: absolute; margin: 0; font-size: 84px; font-weight: 700; line-height: 104px; color: var(--navy); }
  html[lang="ar"] .s10 .big { font-weight: 800; font-size: 90px; }
  .ttl.s5t { line-height: 70px; font-size: 51px; }
  .ttl.s6t { line-height: 64px; }
  .s10 .rule { position: absolute; height: 1px; background: #C0C0C0; }"""


def dots(x, y, w, h, color):
    return '<div class="dots" style="%scolor:%s" aria-hidden="true"></div>' % (R(x, y, w, h), color)


def cover(n):
    navy = blk('navy', 821, 0, 459, 720) if n == 1 else blk('navy', 0, 0, 821, 720)
    top_dots = '#FFFFFF' if n == 1 else '#C8C8C8'
    low_dots = '#DCDCDC' if n == 1 else '#FFFFFF'
    return '<div class="cv">' + ''.join([
        navy, blk('yel', 0, 0, 104, 104),
        dots(1002, 46, 88, 88, top_dots), dots(30, 586, 44, 88, low_dots),
        '<div class="frm" style="%s"></div>' % R(562, 149, 385, 414),
        img('cover', '§ALT_COVER§', 587, 175, 600, 363, True),
        blk('yel', 1063, 409, 104, 104),
        '<h1 class="big" style="%s"><span>§CV1§</span><span>§CV2§</span><span class="y">§CV3§</span></h1>' % R(64, 192, 520),
        '<p class="sub" style="%s">§CVSUB§</p>' % R(66, 466, 600),
    ]) + '</div>'


S1 = cover(1)
S2 = cover(2)

S3 = ''.join([
    img('statue', '§ALT_STATUE§', 0, 58, 602, 604, True),
    blk('yel', 0, 0, 104, 360),
    txt('h2', 'ttl', 698, 60, 540, '§OV_T§'),
    '<div class="p" style="%s"><p style="margin:0">§P3§</p><span class="gap"></span><p style="margin:0">§P2§</p></div>' % R(698, 142, 525),
    '<div class="card" style="%sbackground:var(--yel)"><span class="cir" style="background:#B27B17">%s</span><p>§P1§</p></div>' % (R(317, 481, 430, 121), ICONS['sign']),
    '<div class="card" style="%sbackground:var(--navy)"><span class="cir" style="background:#014C73">%s</span><p>§P1§</p></div>' % (R(786, 481, 430, 121), ICONS['scales']),
])

S4 = ''.join([
    img('handshake', '§ALT_HAND§', 708, 0, 572, 345, True),
    blk('yel', 625, 241, 452, 104),
    '<div class="ic" style="%s">%s</div>' % (R(643, 260, 66, 66), ICONS['scales']),
    img('writing', '§ALT_WRITE§', 0, 375, 542, 345, True),
    blk('yel', 0, 324, 104, 104),
    txt('h2', 'ttl', 66, 56, 520, '§AB_T§'),
    '<div class="p" style="%s"><p style="margin:0">§P3§</p><span class="gap"></span><p style="margin:0">§P2§</p></div>' % R(66, 139, 495),
    txt('h3', 'hd', 625, 404, 560, '§PH§'),
    txt('p', 'p', 625, 453, 560, '§P2§'),
    '<div class="chk" style="%s">%s</div>' % (R(625, 556, 30, 30), ICONS['check']),
    txt('p', 'p tight', 694, 556, 172, '§P1§'),
    '<div class="chk" style="%s">%s</div>' % (R(943, 556, 30, 30), ICONS['check']),
    txt('p', 'p tight', 1011, 556, 172, '§P1§'),
])

S5 = ''.join([
    txt('h2', 'ttl s5t', 64, 53, 470, '§KA_T§'),
    blk('yel', 544, 190, 104, 104),
    img('signature', '§ALT_SIGN§', 648, 55, 568, 239, True),
    blk('yel', 1176, 0, 104, 104),
    txt('h3', 'hd', 64, 358, 340, '§PH§'), txt('p', 'p', 64, 408, 320, '§P2§'),
    txt('h3', 'hd', 456, 358, 340, '§PH§'), txt('p', 'p', 456, 408, 320, '§P2§'),
    blk('navy', 882, 316, 334, 404),
    txt('p', 'num', 933, 364, 250, '§NUM§'),
    txt('p', 'lbl', 933, 428, 250, '§TOT§'),
    '<div class="rule" style="%s"></div>' % R(933, 480, 222, 1),
    txt('p', 'p wh', 933, 501, 218, '§P2§'),
    blk('yel', 0, 616, 360, 104),
])


def exp_item(y):
    return txt('h3', 'hd hy', 476, y, 240, '§PH§') + txt('p', 'p wh', 476, y + 39, 235, '§P1§')


S6 = ''.join([
    blk('navy', 338, 0, 423, 720),
    img('expert', '§ALT_EXPERT§', 64, 108, 351, 505),
    exp_item(140), '<div class="rule" style="%s"></div>' % R(475, 276, 222, 1),
    exp_item(308), '<div class="rule" style="%s"></div>' % R(475, 444, 222, 1),
    exp_item(476),
    txt('h2', 'ttl s6t', 835, 47, 420, '§EX_T§'),
    '<div class="p" style="%s"><p style="margin:0">§P2§</p><span class="gap"></span><p style="margin:0">§P2§</p></div>' % R(835, 188, 332),
    blk('yel', 920, 616, 360, 104),
])

S7 = ''.join([
    blk('navy', 0, 421, 1280, 299),
    img('lawyer-1', '§ALT_L1§', 64, 72, 325, 543, True),
    img('lawyer-2', '§ALT_L2§', 415, 72, 325, 543, True),
    blk('yel', 61, 466, 299, 184), blk('yel', 415, 466, 299, 184),
    txt('h3', 'hd wh', 93, 489, 260, '§PH§'), txt('p', 'p wh', 93, 538, 245, '§P1§'),
    txt('h3', 'hd wh', 447, 489, 260, '§PH§'), txt('p', 'p wh', 447, 538, 245, '§P1§'),
    blk('yel', 1176, 0, 104, 104),
    txt('h2', 'ttl', 836, 88, 330, '§LP_T§'),
    txt('p', 'p', 835, 228, 332, '§P2§'),
    txt('h3', 'hd hs wh', 835, 467, 345, '§PH§'),
    txt('p', 'p wh', 835, 518, 332, '§P2§'),
])


def case_box(x, y, w, h, key):
    return ('<div class="bx" style="%s"></div>' % R(x, y, w, h)
            + txt('h3', 'hd wh', x + 33, y + 26, w - 50, '§%s§' % key) + txt('p', 'p wh', x + 33, y + 62, 245, '§P1§'))


S8 = ''.join([
    txt('h2', 'ttl', 64, 55, 400, '§CS_T§'),
    '<div class="p" style="%s"><p style="margin:0">§P2§</p><span class="gap"></span><p style="margin:0">§P2§</p></div>' % R(64, 133, 320),
    img('statue-2', '§ALT_STATUE§', 497, 191, 383, 355, True),
    img('stamp', '§ALT_COVER§', 897, 0, 383, 354, True),
    img('pen', '§ALT_WRITE§', 897, 366, 383, 354, True),
    case_box(406, 368, 300, 142, 'PROB'), case_box(808, 34, 299, 141, 'SOL'), case_box(808, 518, 299, 140, 'RES'),
    '<div class="b navy" style="%s"></div>' % R(64, 572, 88, 87),
    '<div class="ic" style="%s">%s</div>' % (R(84, 591, 48, 48), ICONS['books']),
    txt('p', 'p', 175, 586, 485, '§P2§'),
])


def contact(y, icon, hk, body, cls='v'):
    return ('<div class="cir" style="%s">%s</div>' % (R(753, y + 5, 41, 41), ICONS[icon])
            + txt('h3', 'hd', 811, y - 7, 300, '§%s§' % hk) + txt('p', cls, 811, y + 31, 290, body))


S9 = ''.join([
    blk('yel', 1176, 0, 104, 104),
    blk('navy', 0, 421, 511, 299), blk('yel', 0, 258, 104, 360),
    txt('h2', 'ttl', 164, 182, 420, '§GT_T§'),
    txt('p', 'p', 164, 258, 385, '§P2§'),
    contact(197, 'pin', 'ADDR', '§ADDR_V§'),
    contact(330, 'mail', 'MAIL', '§MAIL_V§', 'v em'),
    contact(456, 'phone', 'TEL', '§TEL_V§', 'v tel'),
])

S10 = ''.join([
    blk('navy', 0, 0, 375, 428),
    img('freedom', '§ALT_FREE§', 152, 125, 469, 512, True),
    blk('yel', 0, 616, 360, 104), blk('yel', 1176, 0, 104, 104),
    txt('h2', 'big', 753, 206, 480, '§TY§'),
    '<div class="rule" style="%s"></div>' % R(757, 444, 523, 1),
    txt('p', 'p', 754, 480, 380, '§P10§'),
])

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10]

_S1 = 'This is a sample text. Insert your desired text here.'
_A1 = 'هذا نص توضيحي. أضف النص المطلوب هنا.'
STR = {
    'en': {
        'CV1': 'NOTARY', 'CV2': 'COMPANY', 'CV3': 'PROFILE', 'CVSUB': 'PRESENTATION TEMPLATE',
        'P1': _S1, 'P2': _S1 + ' ' + _S1, 'P3': _S1 + ' ' + _S1 + ' ' + _S1 + ' This is a sample text.',
        'P10': _S1 + ' This is a sample text.',
        'OV_T': 'Overview', 'AB_T': 'About Us', 'PH': 'Placeholder',
        'KA_T': 'Knowledgeable<br>Legal Advisors', 'NUM': '751+', 'TOT': 'Total Clients',
        'EX_T': 'Overview of<br>Our Expertise', 'LP_T': 'Lawyer<br>Profile', 'CS_T': 'Case Study',
        'PROB': 'Problem', 'SOL': 'Solution', 'RES': 'Result',
        'GT_T': 'Get in Touch', 'ADDR': 'Address', 'MAIL': 'Email', 'TEL': 'Phone',
        'ADDR_V': 'Insert your desired text here. This is a sample text.', 'MAIL_V': 'Enter Email<br>Address Here',
        'TEL_V': '+1 (212) 999 9090<br>+1 (212) 999 0909', 'TY': 'THANK<br>YOU',
        'ALT_COVER': 'Notary stamping a document', 'ALT_STATUE': 'Statue of Lady Justice', 'ALT_HAND': 'Handshake',
        'ALT_WRITE': 'Hand signing a document', 'ALT_SIGN': 'Signing a contract', 'ALT_EXPERT': 'Notary at work',
        'ALT_L1': 'Lawyer portrait', 'ALT_L2': 'Lawyer portrait', 'ALT_FREE': 'Person raising arms to the sky',
    },
    'ar': {
        'CV1': 'شركة', 'CV2': 'التوثيق', 'CV3': 'ملف تعريفي', 'CVSUB': 'قالب عرض تقديمي',
        'P1': _A1, 'P2': _A1 + ' ' + _A1, 'P3': _A1 + ' ' + _A1 + ' ' + _A1 + ' هذا نص توضيحي.',
        'P10': _A1 + ' هذا نص توضيحي.',
        'OV_T': 'نظرة عامة', 'AB_T': 'من نحن', 'PH': 'عنوان نائب',
        'KA_T': 'مستشارون قانونيون<br>ذوو خبرة', 'NUM': '<bdi dir="ltr">751+</bdi>', 'TOT': 'إجمالي العملاء',
        'EX_T': 'نظرة عامة على<br>خبراتنا', 'LP_T': 'الملف التعريفي<br>للمحامي', 'CS_T': 'دراسة حالة',
        'PROB': 'المشكلة', 'SOL': 'الحل', 'RES': 'النتيجة',
        'GT_T': 'تواصل معنا', 'ADDR': 'العنوان', 'MAIL': 'البريد الإلكتروني', 'TEL': 'الهاتف',
        'ADDR_V': 'أضف النص المطلوب هنا. هذا نص توضيحي.', 'MAIL_V': 'أدخل عنوان البريد<br>الإلكتروني هنا',
        'TEL_V': '<bdi dir="ltr">+1 (212) 999 9090</bdi><br><bdi dir="ltr">+1 (212) 999 0909</bdi>', 'TY': 'شكرًا<br>لكم',
        'ALT_COVER': 'موثّق يختم وثيقة', 'ALT_STATUE': 'تمثال سيدة العدالة', 'ALT_HAND': 'مصافحة',
        'ALT_WRITE': 'يد توقّع وثيقة', 'ALT_SIGN': 'توقيع عقد', 'ALT_EXPERT': 'موثّق أثناء العمل',
        'ALT_L1': 'صورة محامية', 'ALT_L2': 'صورة محامٍ', 'ALT_FREE': 'شخص يرفع ذراعيه نحو السماء',
    },
}

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '⚖️',
    'name': 'الملف التعريفي لشركة توثيق', 'nameEn': 'Notary Company Profile',
    'description': 'عشر شرائح لملف شركة توثيق: غلافان، نظرة عامة، من نحن، المستشارون، الخبرات، المحامون، دراسة حالة، التواصل، الشكر',
    'descriptionEn': 'Ten slides for a notary firm: covers, overview, about, advisors, expertise, lawyers, case study, contact, thanks',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'الغلاف (خلفية داكنة)', 'titleEn': 'Cover (Dark)'},
        {'title': 'نظرة عامة', 'titleEn': 'Overview'},
        {'title': 'من نحن', 'titleEn': 'About Us'},
        {'title': 'مستشارون قانونيون ذوو خبرة', 'titleEn': 'Knowledgeable Legal Advisors', 'needsData': True},
        {'title': 'نظرة عامة على خبراتنا', 'titleEn': 'Overview of Our Expertise'},
        {'title': 'الملف التعريفي للمحامي', 'titleEn': 'Lawyer Profile'},
        {'title': 'دراسة حالة', 'titleEn': 'Case Study'},
        {'title': 'تواصل معنا', 'titleEn': 'Get in Touch'},
        {'title': 'شكرًا لكم', 'titleEn': 'Thank You'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والكتل الكحلية والصفراء والصور ومواضعها، وغيّر النصوص والأرقام فقط (مثل عدد العملاء في شريحة المستشارين).',
}
