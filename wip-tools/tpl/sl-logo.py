# -*- coding: utf-8 -*-
# نموذج «عرض الشعار»: عشر شرائح لهوية العلامة (غلاف، محتويات، فكرة الشعار، الرسالة، أشكال الشعار،
# لوحة الألوان، نماذج تطبيق الشعار، الورق الرسمي، قواعد الاستخدام، وشريحة ختامية).
# الزخرفة الأساسية «كبسولات» مائلة بزاوية 10.8° تُرسم عناصر CSS، والشعار شكل مجرد يُرسم SVG.
import math

KEY = 'sl-logo'
TITLE = {'ar': 'عرض الشعار', 'en': 'Logo Presentation'}
COMMENT = ('نموذج «عرض الشعار»: كبسولات مائلة (الصنف pl) بألوان الهوية، وشعار مجرد SVG (الصنف lg) لا يُعكس في العربية، '
           'وترويسة مشتركة (اسم الشركة + عنوان بكلمة غامقة وكلمة عادية) في الشرائح 2–9.')
VARS = ('--navy: #0C1C5A; --steel: #4181A4; --yellow: #F0D047; --orange: #EC9D38; --gray: #EAEAEA; --gblue: #9DAFB6; '
        '--ink: #111111; --line: #D9D9D9; --accent: #EC9D38; --bg: #FFFFFF;')

FONTS = {
    'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">',
    'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">',
}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

STYLE = """  /* الكبسولات المائلة: الزاوية ثابتة وتنعكس في العربية */
  .pl { position: absolute; display: block; border-radius: 999px; transform: rotate(10.8deg); }
  html[dir="rtl"] .pl { transform: rotate(-10.8deg); }
  .c-navy { background: var(--navy); } .c-steel { background: var(--steel); } .c-yellow { background: var(--yellow); }
  .c-orange { background: var(--orange); } .c-gray { background: var(--gray); } .c-gblue { background: var(--gblue); } .c-white { background: #fff; }
  .c-grad { background: linear-gradient(to right, var(--yellow) 30%, #EC9C38 100%); }
  html[dir="rtl"] .c-grad { background: linear-gradient(to left, var(--yellow) 30%, #EC9C38 100%); }
  .c-oy { background: transparent; border: 2.5px solid #E9C649; } .c-ob { background: transparent; border: 2.5px solid #8FA3AE; }
  /* الشعار المجرد: لونه من color */
  .lg { position: absolute; fill: currentColor; color: var(--navy); }
  .lg.w { color: #fff; }
  /* نصوص بأحرف متباعدة؛ التباعد يُلغى في العربية حتى لا تنفصل الحروف */
  .sp { text-transform: uppercase; }
  html[lang="ar"] .sp { letter-spacing: 0 !important; }
  /* الترويسة المشتركة */
  .co { position: absolute; top: 139px; inset-inline-start: 111px; margin: 0; font-size: 15px; line-height: 20px; letter-spacing: 2.4px; color: var(--ink); }
  .ttl { position: absolute; top: 168px; inset-inline-start: 110px; margin: 0; font-size: 60px; line-height: 71px; font-weight: 400; color: var(--navy); white-space: nowrap; }
  .ttl b { font-weight: 700; }
  html[lang="ar"] .ttl { font-size: 58px; } html[lang="ar"] .ttl b { font-weight: 800; }
  .body { position: absolute; inset-inline-start: 110px; margin: 0; width: 385px; font-size: 23px; line-height: 29px; color: var(--ink); }
  html[lang="ar"] .body { font-size: 22px; }
  /* 1) الغلاف */
  .s1 .t1 { position: absolute; top: 219px; inset-inline-start: 110px; margin: 0; font-size: 80px; line-height: 80px; font-weight: 700; color: var(--navy); }
  .s1 .t2 { position: absolute; top: 314px; inset-inline-start: 110px; margin: 0; font-size: 62px; line-height: 64px; font-weight: 700; color: var(--navy); white-space: nowrap; }
  .s1 .t3 { position: absolute; top: 421px; inset-inline-start: 110px; margin: 0; font-size: 30px; line-height: 36px; font-weight: 400; letter-spacing: 2px; color: var(--orange); white-space: nowrap; }
  html[lang="ar"] .s1 .t1 { font-size: 84px; } html[lang="ar"] .s1 .t2 { font-size: 66px; }
  .lgtx { position: absolute; margin: 0; font-size: 20px; line-height: 25px; letter-spacing: 2.6px; color: var(--ink); }
  .s1 .lgtx { top: 554px; inset-inline-start: 229px; }
  /* 2) المحتويات */
  .s2 .toc { position: absolute; top: 284px; inset-inline-start: 114px; width: 525px; margin: 0; padding: 0; list-style: none; }
  .s2 .toc li { display: flex; align-items: center; height: 58.5px; border-bottom: 1px solid var(--line); font-size: 23px; color: var(--ink); }
  .s2 .toc li:last-child { border-bottom: 0; }
  .s2 .toc .tx { flex: 1; } .s2 .toc .pg { width: 76px; }
  .s2 .ph { position: absolute; top: 0; inset-inline-end: 0; width: 565px; height: 345px; object-fit: cover; }
  .s2 .pan { position: absolute; top: 345px; inset-inline-end: 0; width: 565px; height: 375px; background: var(--navy); }
  .s2 .pt { position: absolute; top: 399px; inset-inline-start: 808px; width: 315px; margin: 0; font-size: 23px; line-height: 29px; color: #fff; }
  html[lang="ar"] .s2 .pt { font-size: 22px; }
  /* 3) فكرة الشعار */
  .s3 .blk { position: absolute; top: 134px; height: 223px; }
  .s3 .bn { inset-inline-start: 564px; width: 357px; background: var(--navy); border-start-start-radius: 46px; border-end-start-radius: 46px; }
  .s3 .bo { inset-inline-start: 920px; width: 360px; background: var(--orange); }
  .s3 .lgtx { top: 220px; inset-inline-start: 710px; font-size: 18px; line-height: 23px; letter-spacing: 2.6px; color: #fff; }
  .yl { position: absolute; margin: 0; text-align: center; font-size: 18px; line-height: 23px; letter-spacing: 2.6px; }
  .s3 .yl { top: 291px; inset-inline-start: 920px; width: 334px; color: #fff; }
  .s3 .insp { position: absolute; top: 382px; inset-inline-start: 601px; margin: 0; font-size: 24px; line-height: 30px; font-weight: 700; color: var(--navy); }
  .bar { position: absolute; width: 83px; height: 4px; border-radius: 2px; background: var(--navy); }
  .s3 .insp-bar { top: 434px; inset-inline-start: 598px; }
  .s3 .cir { position: absolute; top: 454px; width: 113px; height: 113px; border-radius: 50%; border: 3px solid #E6E6E6; }
  .s3 .plus { position: absolute; top: 495px; width: 31px; height: 31px; border-radius: 50%; border: 1.5px solid var(--orange); }
  .s3 .plus::before, .s3 .plus::after { content: ""; position: absolute; top: 50%; inset-inline-start: 50%; width: 15px; height: 1.5px; background: var(--orange); transform: translate(-50%, -50%); }
  html[dir="rtl"] .s3 .plus::before, html[dir="rtl"] .s3 .plus::after { transform: translate(50%, -50%); }
  .s3 .plus::after { width: 1.5px; height: 15px; }
  .s3 .el { position: absolute; top: 594px; width: 160px; margin: 0; text-align: center; font-size: 18px; line-height: 24px; color: var(--ink); }
  /* 4) رسالة العلامة */
  .s4 .band { position: absolute; inset: 0; background: var(--navy); clip-path: polygon(617px 0, 787px 0, 651px 720px, 481px 720px); }
  html[dir="rtl"] .s4 .band { transform: scaleX(-1); }
  .s4 .card { position: absolute; width: 477px; height: 99px; border-radius: 22px; background: #fff; box-shadow: 0 0 16px rgb(140 155 200 / .45); display: flex; align-items: center; }
  .s4 .card .n { flex: none; width: 84px; padding-inline-start: 25px; font-size: 37px; line-height: 1; color: var(--navy); }
  .s4 .card p { margin: 0; font-size: 20px; line-height: 25px; color: var(--ink); }
  html[lang="ar"] .s4 .card p { font-size: 19px; }
  /* 5) أشكال الشعار */
  .s5 .vc { position: absolute; top: 278px; width: 325px; height: 314px; border-radius: 40px 40px 0 0; background: linear-gradient(#EAEAEA 0%, #F2F2F2 45%, #FFFFFF 100%); }
  .s5 .vc h2 { position: absolute; top: 32px; inset-inline-start: 0; width: 100%; margin: 0; text-align: center; font-size: 20px; line-height: 26px; font-weight: 700; color: #000; }
  .s5 .vc .bar { top: 81px; inset-inline-start: 121px; }
  .s5 .lgtx { top: 431px; inset-inline-start: 309px; font-size: 15.5px; line-height: 19px; letter-spacing: 2.4px; }
  .s5 .yl { top: 523px; inset-inline-start: 950px; width: 204px; font-size: 15.5px; line-height: 20px; letter-spacing: 2.4px; color: var(--ink); }
  /* 6) لوحة الألوان */
  .s6 .lbl { position: absolute; top: 265px; margin: 0; font-size: 20px; line-height: 26px; font-weight: 700; color: #000; }
  .s6 .lbl-bar { top: 301px; }
  .s6 .sw { position: absolute; top: 331px; width: 233px; height: 271px; border-radius: 40px; color: #fff; }
  .s6 .sw.dk { color: var(--ink); }
  .s6 .sw p { position: absolute; inset-inline-start: 24px; margin: 0; }
  .s6 .sw .nm { top: 29px; font-size: 21px; line-height: 26px; }
  .s6 .sw .hx { top: 87px; font-size: 18px; line-height: 22px; }
  .s6 .sw .tn { top: 158px; font-size: 18px; line-height: 22.5px; }
  /* 7) نماذج الشعار */
  .s7 .pan { position: absolute; top: 307px; inset-inline-start: 111px; width: 226px; height: 317px; background: var(--navy); }
  .s7 .app { position: absolute; top: 400px; inset-inline-start: 171px; width: 101px; height: 101px; border-radius: 17px; background: #fff; }
  .s7 .bdg { position: absolute; top: 391px; inset-inline-start: 251px; width: 31px; height: 31px; border-radius: 50%; border: 3px solid var(--navy); background: var(--orange); color: #222; font-size: 17px; line-height: 25px; text-align: center; }
  .s7 .yl { top: 517px; inset-inline-start: 111px; width: 226px; font-size: 15.5px; line-height: 20px; letter-spacing: 2.4px; color: #fff; }
  .s7 .ph { position: absolute; object-fit: cover; }
  /* 8) الورق الرسمي */
  .s8 .ltr { position: absolute; top: 134px; inset-inline-start: 489px; width: 333px; height: 492px; border: 1px solid #C8C8C8; background: #fff; }
  .s8 .ltr p { position: absolute; inset-inline-start: 27px; width: 262px; margin: 0; font-size: 15px; line-height: 19px; color: var(--ink); }
  .s8 .ltr b { font-weight: 700; }
  .s8 .ltr .lgtx { position: absolute; top: 403px; inset-inline-start: 85px; width: auto; font-size: 12.5px; line-height: 16px; letter-spacing: 2.6px; }
  .s8 .gold { position: absolute; top: 134px; inset-inline-start: 836px; width: 333px; height: 491px;
    background: radial-gradient(circle at 37% 31%, rgb(205 128 22 / .75) 0, rgb(222 150 40 / .35) 55px, rgb(236 160 56 / 0) 110px), linear-gradient(to top right, #EC9D38 0%, #EFB548 50%, #F0D047 100%); }
  html[dir="rtl"] .s8 .gold { background: radial-gradient(circle at 63% 31%, rgb(205 128 22 / .75) 0, rgb(222 150 40 / .35) 55px, rgb(236 160 56 / 0) 110px), linear-gradient(to top left, #EC9D38 0%, #EFB548 50%, #F0D047 100%); }
  .s8 .yl { top: 408px; inset-inline-start: 836px; width: 333px; color: #fff; }
  /* 9) استخدام الشعار */
  .s9 .cap { position: absolute; margin: 0; width: 200px; text-align: center; font-size: 18px; line-height: 23px; letter-spacing: 3px; color: var(--orange); }
  .s9 .db { position: absolute; border: 1px dashed #93AAB1; }
  .s9 .ln { position: absolute; background: #C9D0D3; }
  .s9 .lgtx { top: 235px; inset-inline-start: 706px; font-size: 18px; line-height: 23px; letter-spacing: 2.8px; }
  .s9 .yl { top: 557px; inset-inline-start: 635px; width: 227px; color: var(--ink); }
  .s9 .nt { position: absolute; inset-inline-start: 1014px; width: 150px; margin: 0; font-size: 18px; line-height: 23px; color: var(--ink); }
  /* 10) الشريحة الختامية */
  .frame.s10 { background: var(--navy); }
  .s10 .rings { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .s10 .rings { transform: scaleX(-1); }
  /* تكبير النصوص العربية الصغيرة لأن ارتفاع حروف تجوّل أقل */
  html[lang="ar"] .co { font-size: 17px; } html[lang="ar"] .s1 .t3 { font-size: 34px; }
  html[lang="ar"] .s1 .lgtx { font-size: 23px; } html[lang="ar"] .s3 .lgtx, html[lang="ar"] .s9 .lgtx { font-size: 21px; }
  html[lang="ar"] .s5 .lgtx, html[lang="ar"] .s5 .yl, html[lang="ar"] .s7 .yl { font-size: 18px; }
  html[lang="ar"] .s3 .yl, html[lang="ar"] .s8 .yl, html[lang="ar"] .s9 .yl, html[lang="ar"] .s9 .cap { font-size: 21px; }
  html[lang="ar"] .s8 .ltr .lgtx { font-size: 15px; } html[lang="ar"] .s8 .ltr p { font-size: 16px; }
  html[lang="ar"] .s3 .el, html[lang="ar"] .s9 .nt { font-size: 20px; } html[lang="ar"] .s5 .vc h2, html[lang="ar"] .s6 .lbl { font-size: 22px; }
  html[lang="ar"] .s10 .lgtx { font-size: 27px; word-spacing: 0; }
  .s10 .lgtx { top: 312px; inset-inline-start: 607px; font-size: 24px; line-height: 29px; letter-spacing: 4.6px; word-spacing: 6px; color: #fff; }"""

SLOPE = math.tan(math.radians(10.8))


def pill(top, bot, w, cls):
    """كبسولة بين مركزي طرفيها (بإحداثيات النسخة الإنجليزية) بعرض w؛ None في y تعني امتدادًا خارج الإطار."""
    (xt, yt), (xb, yb) = top, bot
    if xt is None: xt = xb + (yb - yt) * SLOPE
    if xb is None: xb = xt - (yb - yt) * SLOPE
    cx, cy = (xt + xb) / 2, (yt + yb) / 2
    L = math.hypot(xt - xb, yt - yb) + w
    return ('<i class="pl c-%s" style="inset-inline-start:%.0fpx; top:%.0fpx; width:%.0fpx; height:%.0fpx"></i>'
            % (cls, cx - w / 2, cy - L / 2, w, L))


def pills(lst):
    return ''.join(pill(*p) for p in lst)


# زخرفة الزاوية السفلية (الشرائح 3، 4، 5، 8، 9)
CORNER = pills([((7, 553), (-8, 633), 55, 'gray'), ((75, 539), (51, 662), 55, 'orange'),
                ((146, 506), (None, 850), 55, 'navy'), ((196, 571), (181, 650), 55, 'gblue')])

LOGO_PATH = ('<path d="M106,103 C102,52 128,24 178,24 C250,26 340,48 410,74 C455,90 470,118 468,170 L462,320 C460,355 446,372 414,378 '
             'L408,250 C405,190 398,160 362,143 C290,112 190,100 106,103 Z"/>'
             '<path d="M100,105 C60,108 37,135 36,200 L39,420 C43,492 80,518 135,515 C220,505 300,488 350,470 C395,454 410,436 411,404 '
             'L413,381 C330,400 250,413 168,414 C125,414 106,400 102,350 L93,190 C92,140 95,118 100,105 Z"/>')


def logo(x, y, w, h, white=False):
    return ('<svg class="lg%s" viewBox="33 27 438 486" preserveAspectRatio="none" style="inset-inline-start:%dpx; top:%dpx; width:%dpx; height:%dpx" aria-hidden="true">%s</svg>'
            % (' w' if white else '', x, y, w, h, LOGO_PATH))


def head(a, b, two_lines=False):
    return ('<p class="co sp">§CO§</p><h1 class="ttl"><b>§%s§</b>%s§%s§</h1>' % (a, '<br>' if two_lines else ' ', b))


IMG = '/templates/freeform/sl-logo/assets/'

S1 = ('\n    ' + pills([((None, -150), (716, 161), 98, 'navy'), ((None, -150), (1049, 193), 98, 'steel'),
                     ((694, 278), (668, 419), 98, 'yellow'), ((814, 251), (773, 468), 98, 'steel'),
                     ((939, 193), (875, 526), 98, 'navy'), ((1027, 307), (1001, 447), 98, 'orange'),
                     ((1167, 164), (1090, 565), 98, 'gray'), ((1263, 251), (1222, 468), 98, 'navy'),
                     ((752, 579), (None, 900), 100, 'gray')])
      + '\n    <h1 class="t1">§C_T1§</h1><p class="t2">§C_T2§</p><p class="t3 sp">§C_T3§</p>'
      + '\n    ' + logo(109, 538, 84, 92) + '<p class="lgtx sp">§YCL1§<br>§YCL2§</p>\n  ')

TOC = ''.join('<li><span class="tx">§TOC§</span><span class="pg">%s</span></li>' % n for n in (3, 5, 7, 9, 11, 15))
S2 = ('\n    ' + head('CON', 'EMPTY').replace('<b>§CON§</b> §EMPTY§', '<b>§CON§</b>')
      + '\n    <ol class="toc">' + TOC + '</ol>'
      + '\n    <img class="ph" src="' + IMG + 'rings.jpg" alt="§ALT_RINGS§">'
      + '<div class="pan"></div><p class="pt">§BODY§</p>'
      + '\n    ' + pills([((1086, 549), (1071, 628), 55, 'gray'), ((1154, 533), (1131, 656), 55, 'orange'),
                         ((1225, 501), (None, 900), 56, 'white'), ((1277, 566), (1262, 644), 55, 'gblue')]) + '\n  ')

S3 = ('\n    ' + head('T3A', 'T3B', True) + '<p class="body" style="top:361px">§BODY§</p>'
      + '\n    <div class="blk bn"></div><div class="blk bo"></div>'
      + logo(596, 199, 96, 103, True) + '<p class="lgtx sp">§YCL1§<br>§YCL2§</p>'
      + logo(1052, 189, 73, 79, True) + '<p class="yl sp">§YLH§</p>'
      + '\n    <h2 class="insp">§INSP§</h2><i class="bar insp-bar"></i>'
      + ''.join('<i class="cir" style="inset-inline-start:%dpx"></i>' % x for x in (597, 812, 1027))
      + ''.join('<i class="plus" style="inset-inline-start:%dpx"></i>' % x for x in (745, 960))
      + ''.join('<p class="el" style="inset-inline-start:%dpx">§EL%d§</p>' % (x - 80, i + 1) for i, x in enumerate((652, 868, 1079)))
      + '\n    ' + CORNER + '\n  ')

S4 = ('\n    <div class="band"></div>'
      + '\n    ' + head('T4A', 'T4B') + '<p class="body" style="top:296px">§BODY§</p>'
      + ''.join('\n    <div class="card" style="inset-inline-start:%dpx; top:%dpx"><span class="n">0%d</span><p>§MS1§<br>§MS2§</p></div>' % (x, y, i + 1)
                for i, (x, y) in enumerate(((617, 163), (589, 297), (559, 431))))
      + '\n    ' + CORNER + '\n  ')

S5 = ('\n    ' + head('T5A', 'T5B')
      + ''.join('\n    <div class="vc" style="inset-inline-start:%dpx"><h2 class="sp">§V%d§</h2><i class="bar"></i></div>' % (x, i + 1)
                for i, x in enumerate((192, 541, 890)))
      + '\n    ' + logo(223, 416, 68, 74) + '<p class="lgtx sp">§YCL1§<br>§YCL2§</p>'
      + logo(639, 407, 119, 130) + logo(1009, 411, 73, 79) + '<p class="yl sp">§YLH§</p>'
      + '\n    ' + CORNER + '\n  ')

SW = ''.join('\n    <div class="sw%s" style="inset-inline-start:%dpx; background:var(--%s)"><p class="nm">§CN§</p><p class="hx"><bdi dir="ltr">#000000</bdi></p><p class="tn">100<br>200<br>300</p></div>'
             % (' dk' if c == 'yellow' else '', x, c) for x, c in ((111, 'navy'), (373, 'orange'), (632, 'yellow'), (891, 'gblue')))
S6 = ('\n    ' + pills([((None, -150), (1027, 81), 56, 'gray'), ((None, -150), (1082, 134), 56, 'orange'),
                     ((None, -150), (1127, 233), 56, 'navy'), ((None, -150), (1216, 98), 56, 'gblue')])
      + '\n    ' + head('T6A', 'T6B')
      + '\n    <h2 class="lbl sp" style="inset-inline-start:115px">§PRI§</h2><i class="bar lbl-bar" style="inset-inline-start:114px"></i>'
      + '<h2 class="lbl sp" style="inset-inline-start:635px">§SEC§</h2><i class="bar lbl-bar" style="inset-inline-start:635px"></i>'
      + SW + '\n  ')

S7 = ('\n    ' + head('T7A', 'T7B')
      + '\n    <div class="pan"></div><div class="app"></div>' + logo(192, 420, 58, 63) + '<span class="bdg">1</span><p class="yl sp">§APP§</p>'
      + '\n    <img class="ph" src="' + IMG + 'card.jpg" alt="§ALT_CARD§" style="inset-inline-start:337px; top:307px; width:355px; height:317px">'
      + '\n    <img class="ph" src="' + IMG + 'letterhead.jpg" alt="§ALT_LH§" style="inset-inline-start:692px; top:100px; width:478px; height:528px">'
      + '\n    ' + pills([((None, -150), (1053, 56), 56, 'gray'), ((None, -150), (1112, 83), 56, 'orange'),
                         ((None, -150), (1158, 181), 56, 'navy'), ((None, -150), (1241, 72), 56, 'gblue')]) + '\n  ')

S8 = ('\n    ' + head('T8A', 'T8B', True) + '<p class="body" style="top:358px; width:322px">§BODY§</p>'
      + '\n    <div class="ltr"><p style="top:80px"><b>§LN§</b><br>§LR§</p><p style="top:168px">§BODY§</p>'
      + '<p style="top:244px">§MS12§</p><p style="top:302px">§LS§<br>§LT§</p>'
      + logo(21, 396, 43, 47) + '<p class="lgtx sp">§LF1§<br>§LF2§</p></div>'
      + '\n    <div class="gold"></div>' + logo(966, 299, 72, 79, True) + '<p class="yl sp">§YLH§</p>'
      + '\n    ' + CORNER + '\n  ')

S9 = ('\n    ' + head('T9A', 'T9B') + '<p class="body" style="top:296px">§BODY§</p>'
      + '\n    <p class="cap sp" style="top:129px; inset-inline-start:660px">§U1§</p>'
      + ''.join('<i class="db" style="inset-inline-start:%dpx; top:%dpx; width:%dpx; height:%dpx"></i>' % b for b in
                ((605, 167, 296, 41), (560, 213, 40, 92), (605, 213, 296, 92), (907, 213, 40, 92), (605, 311, 296, 40)))
      + logo(620, 221, 67, 74) + '<p class="lgtx sp">§YCL1§<br>§YCL2§</p>'
      + '<i class="ln" style="inset-inline-start:912px; top:167px; width:93px; height:1.5px"></i><i class="ln" style="inset-inline-start:912px; top:350px; width:93px; height:1.5px"></i><i class="ln" style="inset-inline-start:980px; top:167px; width:1.5px; height:184px"></i>'
      + '<p class="nt" style="top:230px">§NT§</p>'
      + '\n    <p class="cap sp" style="top:392px; inset-inline-start:660px">§U2§</p>'
      + ''.join('<i class="db" style="inset-inline-start:%dpx; top:434px; width:%dpx; height:161px"></i>' % b for b in ((577, 53), (635, 227), (867, 53)))
      + logo(712, 460, 73, 79) + '<p class="yl sp">§YLH§</p>'
      + '<i class="ln" style="inset-inline-start:935px; top:434px; width:70px; height:1.5px"></i><i class="ln" style="inset-inline-start:935px; top:594px; width:70px; height:1.5px"></i><i class="ln" style="inset-inline-start:980px; top:434px; width:1.5px; height:161px"></i>'
      + '<p class="nt" style="top:491px">§NT§</p>'
      + '\n    ' + CORNER + '\n  ')

RINGS = ('<svg class="rings" viewBox="0 0 1280 720" aria-hidden="true">'
         '<circle cx="661" cy="321" r="301" fill="none" stroke="url(#rgA)" stroke-width="3"/>'
         '<circle cx="609" cy="375" r="300" fill="none" stroke="url(#rgB)" stroke-width="2.5"/></svg>')
S10 = ('\n    ' + RINGS
       + '\n    ' + pills([((None, -150), (250, 155), 98, 'grad'), ((None, -150), (339, 272), 98, 'grad'),
                          ((141, 113), (114, 254), 98, 'grad'), ((228, 266), (203, 396), 98, 'grad'),
                          ((1151, 301), (1125, 441), 98, 'grad'), ((1034, 334), (None, 900), 98, 'grad'),
                          ((894, 476), (867, 617), 98, 'grad'), ((770, 558), (None, 900), 98, 'grad'),
                          ((1194, 125), (1183, 179), 100, 'ob'), ((86, 366), (76, 421), 100, 'ob'),
                          ((None, -150), (1060, 211), 100, 'oy'), ((319, 390), (282, 580), 100, 'oy')])
       + '\n    ' + logo(426, 259, 147, 162, True) + '<p class="lgtx sp">§YCL1§<br>§YCL2§</p>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10]

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="rgA" x1="0" y1="0" x2="1" y2="0.7"><stop offset="0" stop-color="#20368F"/><stop offset=".55" stop-color="#3F59C4"/><stop offset="1" stop-color="#9AAAF0"/></linearGradient>'
               '<linearGradient id="rgB" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0C1C5A"/><stop offset=".5" stop-color="#22398F"/><stop offset="1" stop-color="#5068CC"/></linearGradient>'
               '</defs>')

STR = {
    'ar': {
        'C_T1': 'الشعار', 'C_T2': 'عرض تقديمي', 'C_T3': 'قالب عرض تقديمي',
        'YCL1': 'شعار شركتك', 'YCL2': 'هنا', 'YLH': 'شعارك هنا', 'CO': 'اسم شركتك هنا',
        'CON': 'المحتويات', 'EMPTY': '', 'TOC': 'أدخل النص هنا',
        'BODY': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'ALT_RINGS': 'صورة تجريدية لحلقات دائرية ملوّنة',
        'T3A': 'فكرة', 'T3B': 'الشعار', 'INSP': 'مصادر الإلهام', 'EL1': 'العنصر 1', 'EL2': 'العنصر 2', 'EL3': 'العنصر 3',
        'T4A': 'رسالة', 'T4B': 'العلامة', 'MS1': 'أدخل النص المطلوب هنا.', 'MS2': 'هذا نص توضيحي.', 'MS12': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'T5A': 'أشكال', 'T5B': 'الشعار', 'V1': 'الشعار الأساسي', 'V2': 'الرمز', 'V3': 'الشعار العمودي',
        'T6A': 'لوحة', 'T6B': 'الألوان', 'PRI': 'الأساسية', 'SEC': 'الثانوية', 'CN': 'اسم اللون',
        'T7A': 'نموذج', 'T7B': 'الشعار', 'APP': 'تطبيقك هنا',
        'ALT_CARD': 'بطاقة أعمال عليها الشعار', 'ALT_LH': 'ورقة رسمية عليها الشعار',
        'T8A': 'نموذج', 'T8B': 'الورق الرسمي', 'LN': 'أدخل الاسم هنا', 'LR': 'المنصب هنا', 'LS': 'مع خالص التحية،', 'LT': 'النص هنا',
        'LF1': 'شعارك', 'LF2': 'هنا',
        'T9A': 'استخدام', 'T9B': 'الشعار', 'U1': 'الأساسي', 'U2': 'العمودي', 'NT': 'أدخل النص المطلوب هنا.',
    },
    'en': {
        'C_T1': 'LOGO', 'C_T2': 'PRESENTATION', 'C_T3': 'PRESENTATION TEMPLATE',
        'YCL1': 'YOUR COMPANY', 'YCL2': 'LOGO HERE', 'YLH': 'YOUR LOGO HERE', 'CO': 'YOUR COMPANY NAME HERE',
        'CON': 'Contents', 'EMPTY': '', 'TOC': 'Insert text here',
        'BODY': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'ALT_RINGS': 'Abstract image of colorful concentric rings',
        'T3A': 'Logo', 'T3B': 'Rationale', 'INSP': 'Inspiration', 'EL1': 'Element 1', 'EL2': 'Element 2', 'EL3': 'Element 3',
        'T4A': 'Brand', 'T4B': 'Mission', 'MS1': 'Insert your desired text here.', 'MS2': 'This is a sample text.', 'MS12': 'Insert your desired text here. This is a sample text.',
        'T5A': 'Variation', 'T5B': 'Logo', 'V1': 'PRIMARY LOGO', 'V2': 'LOGOGRAM', 'V3': 'VERTICAL LOGO',
        'T6A': 'Color', 'T6B': 'Palette', 'PRI': 'PRIMARY', 'SEC': 'SECONDARY', 'CN': 'Color Name',
        'T7A': 'Logo', 'T7B': 'Mockup', 'APP': 'YOUR APP HERE',
        'ALT_CARD': 'Business card with the logo', 'ALT_LH': 'Letterhead sheet with the logo',
        'T8A': 'Letterhead', 'T8B': 'Mockup', 'LN': 'Insert name here', 'LR': 'Role here', 'LS': 'Sincerely,', 'LT': 'Text here',
        'LF1': 'YOUR', 'LF2': 'LOGO HERE',
        'T9A': 'Logo', 'T9B': 'Usage', 'U1': 'PRIMARY', 'U2': 'VERTICAL', 'NT': 'Insert your desired text here.',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'marketing', 'icon': '🎨',
    'name': 'عرض الشعار', 'nameEn': 'Logo Presentation',
    'description': 'عشر شرائح لهوية العلامة: فكرة الشعار وأشكاله والألوان ونماذج التطبيق والورق الرسمي وقواعد الاستخدام',
    'descriptionEn': 'Ten brand identity slides: logo rationale, variations, colors, mockups, letterhead and usage rules',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'المحتويات', 'titleEn': 'Contents'},
        {'title': 'فكرة الشعار', 'titleEn': 'Logo Rationale'},
        {'title': 'رسالة العلامة', 'titleEn': 'Brand Mission'},
        {'title': 'أشكال الشعار', 'titleEn': 'Variation Logo'},
        {'title': 'لوحة الألوان', 'titleEn': 'Color Palette'},
        {'title': 'نموذج الشعار', 'titleEn': 'Logo Mockup'},
        {'title': 'نموذج الورق الرسمي', 'titleEn': 'Letterhead Mockup'},
        {'title': 'استخدام الشعار', 'titleEn': 'Logo Usage'},
        {'title': 'الشريحة الختامية', 'titleEn': 'Closing Logo Slide'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ الشعار المجرد رسم SVG بالصنف lg يُستبدل بشعار الجهة عند الحاجة، والكبسولات المائلة زخرفة ثابتة.',
}
