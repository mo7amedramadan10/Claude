# -*- coding: utf-8 -*-
# نموذج «نتائج الاستبيان»: غلاف برسم توضيحي ثم أربع عشرة شريحة نتائج (أعمدة، حلقات، أيقونات أشخاص، منحنيات، دوائر، أعمدة مكدسة).
# كل الرسوم SVG تُرسم من كتل chart-data* بإحداثيات الإطار الكامل 1280×720؛ X() يعكسها للعربية.
KEY = 'sl-survey'
TITLE = {'ar': 'نتائج الاستبيان', 'en': 'Survey Results'}
COMMENT = 'نموذج «نتائج الاستبيان»: خلفيات بنفسجية فاتحة، عناوين كحلية بوزنين، بطاقات بإطار بنفسجي داكن، ورسوم SVG من كتل JSON (chart-data حتى chart-data-11).'
VARS = ('--ink: #1A1A1A; --accent: #A47CF6; --bg: #FFFFFF; --navy: #3F447C; --violet: #A47CF6; --purple: #6626EF; --lav: #F1F3FF;'
        ' --lilac: #EDE5FD; --bd: #3D129F; --yellow: #FFBF44; --pink: #FFE8E8; --coral: #FF8A80; --gray: #595959; --line: #D9DCE8;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}


def at(t, s, w=None, h=None, end=False, extra=''):
    """موضع مطلق بخصائص منطقية: top + inset-inline-start/end + أبعاد اختيارية."""
    st = 'top:%spx;inset-inline-%s:%spx;' % (t, 'end' if end else 'start', s)
    if w is not None: st += 'width:%spx;' % w
    if h is not None: st += 'height:%spx;' % h
    return st + extra


STYLE = """  .frame { font-size: 20px; }
  .frame svg text { font-family: var(--font); }
  .a { position: absolute; margin: 0; }
  .cv { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }
  /* العنوان: جزء غامق وجزء خفيف */
  .ttl { position: absolute; top: 52px; inset-inline-start: 74px; margin: 0; font-size: 47px; line-height: 56px; color: var(--navy); white-space: nowrap; font-weight: 700; letter-spacing: -0.4px; }
  .ttl .l { font-weight: 300; }
  .ttl.c { inset-inline-start: 0; width: 1280px; text-align: center; }
  html[lang="ar"] .ttl { font-weight: 800; letter-spacing: 0; } html[lang="ar"] .ttl .l { font-weight: 400; }
  /* النصوص */
  .p { font-size: 20px; line-height: 25.5px; font-weight: 400; color: var(--gray); letter-spacing: -0.15px; }
  .a.p, ul.a.p { margin-top: 4px; }
  html[lang="ar"] .a.p { margin-top: 0; }
  html[lang="ar"] .p { font-size: 21px; line-height: 28px; letter-spacing: 0; }
  html[lang="ar"] .h { font-size: 24px; }
  .h { font-size: 22px; line-height: 28px; font-weight: 700; color: var(--ink); }
  .ctr { text-align: center; }
  .w { color: #fff; }
  .num { line-height: 1; white-space: nowrap; }
  ul.bl { list-style: none; padding: 0; }
  ul.bl li { position: relative; padding-inline-start: 30px; margin-bottom: 16px; }
  ul.bl li::before { content: '•'; position: absolute; inset-inline-start: 2px; top: 0; }
  /* الشعار الزخرفي أعلى الزاوية */
  .deco { position: absolute; top: 8px; inset-inline-end: 13px; width: 124px; height: 139px; color: var(--navy); opacity: .12; }
  html[dir="rtl"] .deco, html[dir="rtl"] .cv-logo { transform: scaleX(-1); }
  /* البطاقات */
  .card { position: absolute; background: #fff; border: 3px solid var(--bd); border-radius: 22px; }
  /* أيقونات الأشخاص */
  .ppl { position: absolute; display: flex; }
  .ppl svg { flex: none; fill: currentColor; }
  /* 1) الغلاف */
  .s1 { background: #ECEBFC; }
  .s1 .cbg { position: absolute; inset: 0; width: 1280px; height: 720px; object-fit: cover; }
  html[dir="rtl"] .s1 .cbg { transform: scaleX(-1); }
  .s1 .cv-logo { position: absolute; top: 76px; inset-inline-start: 75px; width: 53px; height: 60px; color: var(--navy); }
  .s1 .cl { top: 84px; inset-inline-start: 155px; font-size: 19px; line-height: 24px; letter-spacing: 1.8px; color: var(--navy); }
  .s1 .ct { top: 224px; inset-inline-start: 74px; font-size: 80px; line-height: 1; font-weight: 700; color: var(--navy); white-space: nowrap; letter-spacing: -0.5px; }
  html[lang="ar"] .s1 .ct { font-weight: 800; top: 212px; font-size: 84px; line-height: 1.2; }
  .s1 .bar { top: 322px; inset-inline-start: 73px; width: 325px; height: 8px; border-radius: 4px; background: var(--yellow); }
  .s1 .cs { top: 347px; inset-inline-start: 76px; font-size: 25px; line-height: 1.2; letter-spacing: 6.9px; color: var(--navy); white-space: nowrap; }
  html[lang="ar"] .s1 .cl, html[lang="ar"] .s1 .cs { letter-spacing: 0; } html[lang="ar"] .s1 .cs { font-size: 34px; top: 340px; }
  html[lang="ar"] .s1 .cl { font-size: 22px; line-height: 27px; top: 80px; }
  /* 2) الأعمدة والمؤشرات */
  .s2 .pnl { position: absolute; top: 28px; inset-inline-end: 0; width: 617px; height: 692px; background: var(--lav); border-start-start-radius: 110px; }
  .s2 .st { font-size: 55px; color: var(--purple); font-weight: 400; }
  .s2 .vd { position: absolute; top: 232px; inset-inline-start: 973px; width: 1px; height: 432px; background: var(--line); }
  .s2 .hd { position: absolute; top: 436px; inset-inline-start: 730px; width: 494px; height: 1px; background: var(--line); }
  /* 3) أربع بطاقات بحلقات */
  .s3 { background: var(--lav); }
  .s3 .card { width: 586px; height: 252px; }
  .s3 .card.on { background: var(--violet); border-color: var(--violet); }
  .s3 .no { position: absolute; margin: 0; top: 26px; inset-inline-start: 44px; font-size: 72px; line-height: 1; font-weight: 700; letter-spacing: -1px; color: transparent;
            background: linear-gradient(180deg, #F8C68C 0%, rgb(255 236 214 / .55) 60%, rgb(255 255 255 / 0) 100%); -webkit-background-clip: text; background-clip: text; }
  .s3 .card.on .no { background-image: linear-gradient(180deg, #F2B4A6 0%, rgb(240 190 200 / .5) 60%, rgb(164 124 246 / 0) 100%); }
  .s3 .card .h { position: absolute; margin: 0; top: 123px; inset-inline-start: 45px; }
  .s3 .card .p { position: absolute; margin: 0; top: 160px; inset-inline-start: 45px; width: 300px; }
  .s3 .card.on .h, .s3 .card.on .p { color: #fff; }
  /* 4) ثلاث لوحات متراكبة */
  .s4 .pn { position: absolute; top: 232px; inset-inline-start: 0; height: 488px; border-start-end-radius: 86px; }
  .s4 .pn3 { width: 1280px; background: var(--pink); } .s4 .pn2 { width: 887px; background: var(--lav); } .s4 .pn1 { width: 459px; background: var(--navy); }
  .s4 .big { font-size: 76px; font-weight: 700; letter-spacing: -1px; }
  .s4 .h2 { font-size: 30px; line-height: 1.2; font-weight: 700; }
  .s4 ul.bl { color: #fff; font-weight: 400; } .s4 ul.bl li { margin-bottom: 16px; }
  /* 5) حلقات البيانات */
  .s5 { background: var(--lav); }
  .s5 .card { border-radius: 14px; }
  .s5 .sq { position: absolute; top: 345px; inset-inline-start: 593px; width: 271px; height: 293px; border-radius: 22px; background: var(--violet); }
  .s5 .h3 { font-size: 24px; line-height: 1.2; font-weight: 700; color: #262A44; }
  /* 6) نسب بالأيقونات */
  .s6 .box { position: absolute; top: 177px; inset-inline-start: 95px; width: 1091px; height: 470px; border: 3px solid var(--bd); border-radius: 16px; }
  .s6 .vio { position: absolute; top: 156px; inset-inline-start: 80px; width: 560px; height: 271px; border-radius: 16px; background: var(--violet); }
  .s6 .big { font-size: 64px; font-weight: 700; letter-spacing: -1px; }
  /* 7) ثلاث حلقات */
  .s7 { background: var(--lav); }
  .s7 .wp { position: absolute; top: 172px; inset-inline-start: 66px; width: 1147px; height: 460px; border-radius: 18px; background: #fff; }
  .s7 .hl { position: absolute; top: 148px; inset-inline-start: 437px; width: 407px; height: 508px; border-radius: 22px; background: #ECE4FC; border: 3px solid var(--bd); }
  /* 9) منحنيان ومؤشرات */
  .s9 .ttl { line-height: 53px; white-space: normal; }
  .s9 .pnl { position: absolute; top: 425px; inset-inline-start: 0; width: 1280px; height: 295px; background: var(--lav); border-start-end-radius: 80px; }
  .s9 .kp { font-size: 60px; color: var(--navy); font-weight: 300; letter-spacing: -1.5px; }
  .s9 .kp b { font-weight: 700; }
  .s9 .h { color: var(--navy); }
  /* 10) حلقتان وقائمة */
  .s10 { background: var(--lav); }
  .s10 .cont { position: absolute; top: 224px; inset-inline-start: 440px; width: 770px; height: 416px; background: #fff; border: 3px solid #474C80; border-radius: 22px; }
  .s10 .dv { position: absolute; top: 224px; inset-inline-start: 813px; width: 3px; height: 416px; background: #474C80; }
  .s10 .nv { position: absolute; top: 201px; inset-inline-start: 72px; width: 394px; height: 454px; border-radius: 22px; background: var(--navy); }
  .s10 .h4 { font-size: 26px; line-height: 1.2; font-weight: 700; color: #1F1F1F; }
  .s10 ul.bl li { margin-bottom: 8px; }
  .s10 .w { color: #fff; }
  /* 11) دائرة مجزأة ولوحة كحلية */
  .s11 .ttl { inset-inline-start: 650px; }
  .s11 .nv { position: absolute; top: 316px; inset-inline-start: 560px; width: 649px; height: 318px; border-radius: 20px; background: var(--navy); }
  .s11 .card { top: 58px; inset-inline-start: 71px; width: 514px; height: 604px; border-radius: 18px; }
  .s11 .ic { position: absolute; width: 60px; height: 60px; color: #D9DBF2; }
  .s11 .big { font-size: 62px; font-weight: 700; color: var(--yellow); letter-spacing: -1px; }
  /* 12) دائرة وملاحظات */
  .s12 .pnl { position: absolute; top: 0; inset-inline-end: 0; width: 421px; height: 720px; background: var(--lav); }
  .s12 .hr { position: absolute; top: 231px; inset-inline-start: 78px; width: 462px; height: 2px; background: #D6D8E6; }
  .s12 .big { font-size: 80px; font-weight: 300; color: var(--violet); letter-spacing: -1px; }
  .s12 .em { position: absolute; width: 70px; height: 70px; border-radius: 50%; background: #E8E9F4; display: grid; place-items: center; color: var(--navy); }
  .s12 .em svg { width: 38px; height: 38px; }
  .s12 .card { top: 65px; inset-inline-start: 635px; width: 573px; height: 591px; border-radius: 40px; }
  /* 13) منحنى ولوحتان */
  .s13 .pn { position: absolute; inset-inline-start: 0; border-start-end-radius: 92px; }
  .s13 .pl { top: 494px; width: 1280px; height: 226px; background: var(--lav); }
  .s13 .pk { top: 492px; width: 712px; height: 228px; background: var(--pink); }
  .s13 .mn { font-size: 54px; color: #C00000; font-weight: 400; letter-spacing: -0.5px; }
  .s13 .lb { font-size: 22px; line-height: 28px; color: #111; font-weight: 400; }
  /* 14) توزيع الجنس */
  .s14 { background: var(--lav); }
  .s14 .wp { position: absolute; top: 190px; inset-inline-start: 0; width: 1280px; height: 530px; background: #fff; border-start-end-radius: 86px; }
  .s14 .card { top: 165px; inset-inline-start: 61px; width: 671px; height: 489px; }
  .s14 .big { font-size: 62px; font-weight: 700; letter-spacing: -1px; }
  .s14 .hr { position: absolute; height: 3px; background: #D8DDE3; }
  .s14 .sm { font-size: 17px; font-weight: 700; text-align: end; }
  /* 15) أعمدة مكدسة */
  .s15 .card { top: 163px; width: 576px; height: 504px; background: var(--lav); border-radius: 18px; }
  .s15 .yr { font-size: 29px; line-height: 1.2; font-weight: 700; color: var(--navy); }"""

# الشعار الزخرفي: قطعتان منحنيتان لمربع مائل بزوايا مدوّرة
LOGO_PATHS = ('<path d="M20,21 C22,8 30,2 45,2 C70,3 95,9 110,16 C121,21 124,30 124,45 L122,85 C121,95 116,101 108,103 L104,100 C104,85 103,60 101,50 C99,42 95,39 88,37 L20,23 Z"/>'
              '<path d="M18,24 C7,26 2,34 1,48 L0,104 C0,124 8,135 24,136 C45,136 75,128 95,121 C103,118 107,110 107,100 L104,101 C80,108 55,111 36,111 C27,111 22,106 21,98 L20,40 C20,31 19,26 18,24 Z"/>')
DECO = '<svg class="deco" viewBox="0 0 125 139" fill="currentColor" aria-hidden="true">' + LOGO_PATHS + '</svg>'

MAN = ('<svg viewBox="0 0 20 41" aria-hidden="true"><circle cx="10" cy="4" r="3.9"/>'
       '<path d="M5.2,9.2 H14.8 C16.9,9.2 18.4,10.7 18.6,12.7 L19.6,22.2 C19.7,23.4 18.4,24 17.7,23.2 L16.6,14 H16 V39.2 C16,40.4 15.1,41 14.2,41 H11.4 V25.6 H8.6 V41 H5.8 C4.9,41 4,40.4 4,39.2 V14 H3.4 L2.3,23.2 C1.6,24 .3,23.4 .4,22.2 L1.4,12.7 C1.6,10.7 3.1,9.2 5.2,9.2 Z"/></svg>')
WOMAN = ('<svg viewBox="0 0 20 41" aria-hidden="true"><circle cx="10" cy="4" r="3.9"/>'
         '<path d="M6,9.2 H14 C15.9,9.2 17.2,10.5 17.7,12.2 L19.6,20.6 C19.9,21.8 18.5,22.5 17.8,21.6 L15.6,14.2 H15.1 L18.6,28.2 H15 V41 H11.5 V28.2 H8.5 V41 H5 V28.2 H1.4 L4.9,14.2 H4.4 L2.2,21.6 C1.5,22.5 .1,21.8 .4,20.6 L2.3,12.2 C2.8,10.5 4.1,9.2 6,9.2 Z"/></svg>')


def people(t, s, icon, on, total, w, h, gap, c_on, c_off):
    svg = icon.replace('<svg ', '<svg width="%d" height="%d" ' % (w, h))
    items = ''.join(svg.replace('<svg ', '<svg style="color:%s" ' % (c_on if i < on else c_off)) for i in range(total))
    return '<div class="ppl" style="%s">%s</div>' % (at(t, s, extra='gap:%dpx;' % gap), items)


def title(tok='TTL', cls=''):
    return '<h1 class="ttl%s">§%s§</h1>' % (cls, tok)


def cv(id_):
    return '<svg class="cv" data-chart="%s" width="1280" height="720" viewBox="0 0 1280 720" direction="ltr" aria-hidden="true"></svg>' % id_


def txt(tag, cls, tok, t, s, w=None, end=False, extra=''):
    return '<%s class="a %s" style="%s">§%s§</%s>' % (tag, cls, at(t, s, w, end=end, extra=extra), tok, tag)


def bullets(cls, toks, t, s, w):
    return '<ul class="a bl %s" style="%s">%s</ul>' % (cls, at(t, s, w), ''.join('<li>§%s§</li>' % k for k in toks))


# ---------- الشرائح ----------
S1 = ('<img class="cbg" src="/templates/freeform/sl-survey/assets/cover-bg.jpg" alt="§ALT1§">'
      '<svg class="cv-logo" viewBox="0 0 125 139" fill="currentColor" aria-hidden="true">' + LOGO_PATHS + '</svg>'
      '<p class="a cl">§LOGO§</p><h1 class="a ct">§CT§</h1><div class="a bar"></div><p class="a cs">§CS§</p>')

S2 = ('<div class="pnl"></div>' + title() + txt('p', 'p', 'P2', 127, 73, 520) + cv('chart-data') + txt('p', 'p', 'P2', 609, 73, 520)
      + '<div class="vd"></div><div class="hd"></div>'
      + ''.join(txt('p', 'num st', 'N%d' % (i + 1), t, s) for i, (t, s) in enumerate([(223, 741), (223, 1019), (491, 741), (491, 1019)]))
      + ''.join(txt('h2', 'h', 'TIT', t, s) for t, s in [(302, 749), (302, 1028), (572, 749), (572, 1028)])
      + ''.join(txt('p', 'p', 'TIB', t, s, 210) for t, s in [(338, 749), (338, 1028), (609, 749), (609, 1028)]))

S3 = (title() + ''.join('<div class="card%s" style="%s"><p class="no">0%d</p><h2 class="h">§PH§</h2><p class="p">§P3§</p></div>'
                        % (' on' if i == 0 else '', at(t, s), i + 1) for i, (t, s) in enumerate([(152, 43), (152, 652), (426, 43), (426, 652)]))
      + cv('chart-data-2'))

S4 = (title() + txt('p', 'p', 'P4', 127, 73, 850) + DECO
      + '<div class="pn pn3"></div><div class="pn pn2"></div><div class="pn pn1"></div>'
      + txt('h2', 'h2 w', 'AT', 328, 74) + bullets('p', ['B4A', 'B4B', 'B4C', 'B4D'], 387, 73, 340)
      + txt('p', 'num big', 'V80', 309, 556, extra='color:var(--violet);')
      + people(410, 558, MAN, 3, 5, 28, 62, 12, '#A47DF2', '#E7DEFC')
      + txt('h2', 'h2', 'AT', 517, 558) + txt('p', 'p', 'P4B', 562, 558, 260)
      + txt('p', 'num big', 'V90', 309, 987, extra='color:var(--coral);')
      + people(410, 991, WOMAN, 4, 5, 28, 62, 12, '#FF8B85', '#FFE3E3')
      + txt('h2', 'h2', 'AT', 517, 989) + txt('p', 'p', 'P4B', 562, 989, 260))

S5 = (title() + txt('p', 'p', 'P5', 125, 73, 450)
      + txt('h2', 'h3', 'EDIT', 341, 73) + bullets('p', ['B5A', 'B5B', 'B5C'], 422, 73, 460)
      + '<div class="card" style="%s"></div>' % at(57, 708, 522, 250)
      + txt('p', 'num', 'V55', 92, 744, extra='font-size:62px;font-weight:700;color:var(--navy);letter-spacing:-1px;')
      + txt('h2', 'h', 'PH', 172, 746) + txt('p', 'p', 'P5B', 211, 746, 260)
      + '<div class="card" style="%s"></div><div class="sq"></div>' % at(322, 640, 590, 340)
      + cv('chart-data-3')
      + txt('p', 'num ctr', 'V23', 154, 999, 140, extra='font-size:42px;line-height:50px;font-weight:700;color:var(--navy);')
      + txt('p', 'ctr', 'D2', 455, 659, 140, extra='font-size:20px;line-height:26px;font-weight:700;color:#fff;')
      + txt('p', 'num ctr', 'V68', 486, 659, 140, extra='font-size:38px;line-height:44px;font-weight:700;color:var(--yellow);')
      + txt('p', 'ctr', 'D3', 455, 984, 140, extra='font-size:20px;line-height:26px;font-weight:700;color:#111;')
      + txt('p', 'num ctr', 'V57', 486, 984, 140, extra='font-size:38px;line-height:44px;font-weight:700;color:var(--navy);'))

S6 = (title() + DECO + '<div class="box"></div><div class="vio"></div>'
      + txt('p', 'num big w', 'V80', 209, 164) + people(214, 320, MAN, 3, 5, 27, 56, 10, '#FFFFFF', '#C6B2F8')
      + txt('h2', 'h w', 'ATH', 289, 166) + txt('p', 'p w', 'P6', 327, 166, 330)
      + txt('p', 'num big', 'V90', 222, 718, extra='color:var(--coral);') + people(227, 882, WOMAN, 4, 5, 27, 56, 10, '#FF8B85', '#FFE3E1')
      + txt('h2', 'h', 'ATH', 302, 720) + txt('p', 'p', 'P6', 340, 720, 330)
      + txt('p', 'num big', 'V60', 467, 164, extra='color:var(--violet);') + people(473, 323, MAN, 2, 5, 27, 56, 10, '#A47CF6', '#EDE5FD')
      + txt('p', 'p', 'P6', 544, 166, 330)
      + txt('p', 'num big', 'V40', 467, 720, extra='color:var(--coral);') + people(473, 882, WOMAN, 1, 5, 27, 56, 10, '#FF8B85', '#FFE3E1')
      + txt('p', 'p', 'P6', 544, 722, 330))

S7 = (title('TTL', ' c') + '<div class="wp"></div><div class="hl"></div>' + cv('chart-data-4')
      + ''.join(txt('h2', 'h ctr', 'PH', 479, cx - 160, 320) + txt('p', 'p ctr', 'P4B', 517, cx - 150, 300) for cx in (253, 642, 1028)))

S8 = (title() + DECO + cv('chart-data-5')
      + txt('h2', 'h', 'ATH', 513, 83, extra='font-size:24px;') + txt('p', 'p', 'P8A', 556, 83, 520)
      + txt('h2', 'h', 'ATH', 513, 680, extra='font-size:24px;') + txt('p', 'p', 'P8B', 556, 680, 520))

S9 = ('<div class="pnl"></div>' + title('TTL9') + txt('p', 'p', 'P9', 280, 73, 340) + cv('chart-data-6')
      + ''.join(txt('p', 'num kp', 'K%d' % (i + 1), 480, s) + txt('h2', 'h', 'ATH', 553, s) + txt('p', 'p', 'P6', 596, s, 340)
                for i, s in enumerate((73, 468, 863))))

S10 = (title('TTL', ' c') + txt('p', 'p ctr', 'P10', 120, 0, 1280) + DECO
       + '<div class="cont"></div><div class="dv"></div><div class="nv"></div>' + cv('chart-data-7')
       + txt('h2', 'h4 ctr w', 'ATH', 271, 72, 394) + txt('p', 'p ctr w', 'SMP', 311, 72, 394, extra='font-weight:400;')
       + txt('h2', 'h4 ctr', 'ATH', 271, 466, 347) + txt('p', 'p ctr', 'SMP', 311, 466, 347)
       + txt('h2', 'h4', 'AT', 271, 869) + bullets('p', ['B10A', 'B10B', 'B10C', 'B10D'], 311, 869, 310))

ROCKET = ('<svg class="ic" style="%s" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" aria-hidden="true">'
          '<path d="M38,6 C30,6 22,10 17,19 L13,30 L18,35 L29,31 C38,26 42,18 42,10 Z"/><circle cx="31" cy="17" r="3.6"/>'
          '<path d="M17,19 L9,19 L4,26 L13,27"/><path d="M29,31 L29,39 L22,44 L21,35"/><path d="M13,33 C9,34 7,38 6,42 C10,41 14,39 15,35"/></svg>') % at(378, 712)
PAPERS = ('<svg class="ic" style="%s" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" aria-hidden="true">'
          '<path d="M8,30 L20,45 L44,32 L32,17 Z"/><path d="M6,26 L18,41 L42,28"/><path d="M5,22 L17,37 L41,24"/><path d="M6,18 L18,33 L42,20 L30,5 Z"/></svg>') % at(376, 945)

S11 = ('<div class="nv"></div>' + title() + txt('p', 'p', 'P11', 129, 650, 450) + txt('p', 'p', 'P11', 208, 650, 450)
       + '<div class="card"></div>' + cv('chart-data-8')
       + txt('h2', 'h ctr', 'ATH', 529, 71, 514, extra='color:var(--navy);') + txt('p', 'p ctr', 'P6', 566, 113, 430)
       + ROCKET + PAPERS
       + txt('p', 'num big ctr', 'V67', 477, 667, 200) + txt('p', 'num big ctr', 'V13', 477, 911, 200)
       + txt('p', 'p ctr w', 'ATH', 550, 667, 200, extra='font-weight:400;') + txt('p', 'p ctr w', 'ATH', 550, 911, 200, extra='font-weight:400;'))

SMILE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="currentColor"/><circle cx="8" cy="9.3" r="1.6" fill="#fff"/><circle cx="16" cy="9.3" r="1.6" fill="#fff"/>'
         '<path d="M6.3,13.2 H17.7 C17.7,16.6 15.2,19 12,19 C8.8,19 6.3,16.6 6.3,13.2 Z" fill="#fff"/></svg>')
LOVE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="currentColor"/>'
        '<path d="M8,11.6 L5.4,9 C4.6,8.2 5.1,6.8 6.3,6.8 C7,6.8 7.6,7.3 8,7.9 C8.4,7.3 9,6.8 9.7,6.8 C10.9,6.8 11.4,8.2 10.6,9 Z" fill="#fff"/>'
        '<path d="M16,11.6 L13.4,9 C12.6,8.2 13.1,6.8 14.3,6.8 C15,6.8 15.6,7.3 16,7.9 C16.4,7.3 17,6.8 17.7,6.8 C18.9,6.8 19.4,8.2 18.6,9 Z" fill="#fff"/>'
        '<path d="M6.8,14 C7.8,17 9.7,18.4 12,18.4 C14.3,18.4 16.2,17 17.2,14" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></svg>')

S12 = ('<div class="pnl"></div>' + title('TTLB') + txt('p', 'p', 'P12', 129, 73, 490) + '<div class="hr"></div>'
       + txt('p', 'num big', 'V57', 333, 74) + txt('p', 'p', 'P4B', 333, 279, 260)
       + '<div class="em" style="%s">%s</div>' % (at(458, 78), SMILE) + txt('p', 'p', 'P6', 464, 177, 360)
       + '<div class="em" style="%s">%s</div>' % (at(548, 78), LOVE) + txt('p', 'p', 'P12B', 554, 177, 370)
       + '<div class="card"></div>' + cv('chart-data-9'))

S13 = (title() + DECO + cv('chart-data-10') + '<div class="pn pl"></div><div class="pn pk"></div>'
       + txt('p', 'num mn', 'M1', 557, 101) + txt('p', 'num mn', 'M2', 557, 428)
       + txt('p', 'lb', 'ATH', 633, 102) + txt('p', 'lb', 'ATH', 633, 429)
       + txt('h2', 'h', 'ATH', 569, 788) + txt('p', 'p', 'P13', 609, 788, 450))

S14 = ('<div class="wp"></div>' + title() + DECO + '<div class="card"></div>'
       + txt('p', 'num big', 'V60', 251, 124, extra='color:#4410B0;') + txt('h2', 'h', 'ATH', 333, 126) + txt('p', 'p', 'P14', 372, 126, 520)
       + '<div class="hr" style="%s"></div>' % at(464, 131, 533)
       + txt('h2', 'h', 'MALE', 501, 126) + txt('p', 'sm', 'V60', 502, 564, 100, extra='color:var(--violet);')
       + people(550, 134, MAN, 7, 10, 32, 67, 22.5, '#A47CF6', '#EDE5FD')
       + txt('p', 'num big', 'V40', 242, 805, extra='color:#FF332C;') + txt('h2', 'h', 'ATH', 333, 807) + txt('p', 'p', 'P6', 372, 807, 340)
       + '<div class="hr" style="%s"></div>' % at(464, 803, 335)
       + txt('h2', 'h', 'FEMALE', 501, 807) + txt('p', 'sm', 'V40', 502, 1056, 100, extra='color:var(--coral);')
       + people(550, 810, WOMAN, 4, 8, 32, 67, 13, '#FF8B85', '#FFE3E1'))

S15 = (title() + DECO + '<div class="card" style="%s"></div><div class="card" style="%s"></div>' % (at(163, 51), at(163, 655))
       + txt('h2', 'yr', 'Y1', 214, 112) + txt('h2', 'yr', 'Y2', 214, 711) + cv('chart-data-11')
       + txt('p', 'p', 'P13', 574, 112, 460) + txt('p', 'p', 'P13', 572, 711, 460))

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15]

# ---------- النصوص ----------
B = lambda s: '<bdi dir="ltr">%s</bdi>' % s
STR = {
    'en': {
        'TTL': '<b>SURVEY RESULTS</b> <span class="l">SLIDE</span>',
        'TTL9': '<b>SURVEY</b><br><b>RESULTS</b> <span class="l">SLIDE</span>',
        'TTLB': '<b>SURVEY RESULTS</b>',
        'ALT1': 'Survey charts and clipboard illustration',
        'LOGO': 'YOUR COMPANY<br>LOGO HERE', 'CT': 'SURVEY RESULTS', 'CS': 'PRESENTATION TEMPLATE',
        'P2': 'This is a sample text. Insert your desired text here.<br>Add text here. You can add here your text.',
        'N1': '14%', 'N2': '1.829', 'N3': '18k', 'N4': '702',
        'TIT': 'This is text', 'TIB': 'Insert your desired<br>text here. Add text',
        'PH': 'Placeholder', 'P3': 'This is a sample text.<br>Insert your desired text',
        'P4': 'This is a sample text. Insert your desired text here. Add text here. You can add here your<br>text. This is a sample text. Insert your desired text here. Add text here.',
        'AT': 'Add text', 'ATH': 'Add text here',
        'B4A': 'This is a sample text. Insert<br>your desired text here.', 'B4B': 'This is a sample text.',
        'B4C': 'Insert your desired text here.<br>This is a sample text. Insert<br>your desired text here.', 'B4D': 'This is a sample text. Insert<br>your desired text here.',
        'V80': '80%', 'V90': '90%', 'V60': '60%', 'V40': '40%', 'V55': '55%', 'V23': '23%', 'V68': '68%', 'V57': '57%', 'V67': '67%', 'V13': '+13k',
        'P4B': 'This is a sample text.<br>Insert your desired text<br>here. Add text here.',
        'P5': 'This is a sample text. Insert your desired text<br>here. Add text here. You can add your text<br>here. Insert your desired text here.',
        'EDIT': 'You can edit this text',
        'B5A': 'This is a sample text. Insert your desired<br>text here. This is a sample text.', 'B5B': 'This is a sample text.',
        'B5C': 'Insert your desired text here. This is a<br>sample text. Insert your desired text here.',
        'P5B': 'This is a sample text.<br>Insert your desired text.', 'D2': 'Data 2', 'D3': 'Data 3',
        'P6': 'This is a sample text. Insert your<br>desired text here. Add text here.',
        'P8A': 'This is a sample text. Insert your desired text here.<br>Add text here. You can add here your text. This is a<br>sample text. Insert your desired text.',
        'P8B': 'This is a sample text. Insert your desired text here.<br>Add text here. You can add here your text. This is a<br>sample text. Insert your desired text here.',
        'P9': 'This is a sample text. Insert your<br>desired text here. Add text here.<br>You can add here your text.',
        'K1': '<b>80</b>%', 'K2': '<b>29</b>K', 'K3': '<b>10</b> hours',
        'P10': 'This is a sample text. Insert your desired text here. Add text here. You can add here your',
        'SMP': 'This is a sample text',
        'B10A': 'This is a sample text.<br>Insert your desired text<br>here. This is a sample text.', 'B10B': 'This is a sample text.',
        'B10C': 'Insert your desired text<br>here. This is a sample text.', 'B10D': 'This is a sample text.<br>Insert your desired text<br>here. This is a sample text.',
        'P11': 'This is a sample text. Insert your desired text<br>here. Add text here. This is a sample text.',
        'P12': 'This is a sample text. Insert your desired text<br>here. Add text here. You can add here your text.',
        'P12B': 'Insert your desired text here. Add<br>your text here. This is a sample text.',
        'M1': '-$821.976', 'M2': '-2.095',
        'P13': 'This is a sample text. Insert your desired text<br>here. Add text here. You can add your text.',
        'P14': 'This is a sample text. Insert your desired text here.<br>Add text here. You can add text here',
        'MALE': 'Male', 'FEMALE': 'Female', 'Y1': '2035', 'Y2': '2050',
    },
    'ar': {
        'TTL': '<span class="l">شريحة</span> <b>نتائج الاستبيان</b>',
        'TTL9': '<span class="l">شريحة</span> <b>نتائج</b><br><b>الاستبيان</b>',
        'TTLB': '<b>نتائج الاستبيان</b>',
        'ALT1': 'رسم توضيحي لمخططات استبيان ولوح أوراق',
        'LOGO': 'شعار شركتك<br>هنا', 'CT': 'نتائج الاستبيان', 'CS': 'قالب عرض تقديمي',
        'P2': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا. يمكنك إضافة نصك هنا.',
        'N1': B('14%'), 'N2': B('1.829'), 'N3': B('18k'), 'N4': B('702'),
        'TIT': 'هذا نص', 'TIB': 'أدخل النص المطلوب<br>هنا. أضف نصًا',
        'PH': 'عنوان نائب', 'P3': 'هذا نص توضيحي.<br>أدخل النص المطلوب',
        'P4': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا. يمكنك إضافة نصك هنا. هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا.',
        'AT': 'أضف نصًا', 'ATH': 'أضف نصًا هنا',
        'B4A': 'هذا نص توضيحي. أدخل النص المطلوب هنا.', 'B4B': 'هذا نص توضيحي.',
        'B4C': 'أدخل النص المطلوب هنا. هذا نص توضيحي. أدخل النص المطلوب هنا.', 'B4D': 'هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'V80': B('80%'), 'V90': B('90%'), 'V60': B('60%'), 'V40': B('40%'), 'V55': B('55%'), 'V23': B('23%'), 'V68': B('68%'), 'V57': B('57%'), 'V67': B('67%'), 'V13': B('+13k'),
        'P4B': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا.',
        'P5': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا. يمكنك إضافة نصك هنا. أدخل النص المطلوب هنا.',
        'EDIT': 'يمكنك تعديل هذا النص',
        'B5A': 'هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي.', 'B5B': 'هذا نص توضيحي.',
        'B5C': 'أدخل النص المطلوب هنا. هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'P5B': 'هذا نص توضيحي.<br>أدخل النص المطلوب.', 'D2': 'بيانات 2', 'D3': 'بيانات 3',
        'P6': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا.',
        'P8A': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا. يمكنك إضافة نصك هنا. هذا نص توضيحي. أدخل النص المطلوب.',
        'P8B': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا. يمكنك إضافة نصك هنا. هذا نص توضيحي. أدخل النص المطلوب هنا.',
        'P9': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا. يمكنك إضافة نصك هنا.',
        'K1': B('<b>80</b>%'), 'K2': B('<b>29</b>K'), 'K3': '<b>10</b> ساعات',
        'P10': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا. يمكنك إضافة نصك هنا',
        'SMP': 'هذا نص توضيحي',
        'B10A': 'هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي.', 'B10B': 'هذا نص توضيحي.',
        'B10C': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'B10D': 'هذا نص توضيحي. أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'P11': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي.',
        'P12': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا. يمكنك إضافة نصك هنا.',
        'P12B': 'أدخل النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي.',
        'M1': B('-$821.976'), 'M2': B('-2.095'),
        'P13': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا. يمكنك إضافة نصك هنا.',
        'P14': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصًا هنا. يمكنك إضافة نص هنا',
        'MALE': 'ذكور', 'FEMALE': 'إناث', 'Y1': B('2035'), 'Y2': B('2050'),
    },
}

JSON_BLOCKS = {
    'chart-data': {'max': 100, 'ticks': 10, 'values': [86, 50, 70, 90], 'colors': ['#6626EF', '#A47CF6', '#6626EF', '#A47CF6']},
    'chart-data-2': {'items': [{'value': 65, 'color': '#3F447C'}, {'value': 55, 'color': '#A47CF6'}, {'value': 45, 'color': '#A47CF6'}, {'value': 80, 'color': '#A47CF6'}]},
    'chart-data-3': {'rings': [
        [{'v': 54, 'c': '#A47CF6'}, {'v': 29, 'c': '#FFFFFF'}, {'v': 17, 'c': '#FFBF44'}],
        [{'v': 67, 'c': '#3F447C'}, {'v': 26, 'c': '#FFFFFF'}, {'v': 7, 'c': '#FFBF44'}],
        [{'v': 70, 'c': '#A47CF6'}, {'v': 14, 'c': '#FFFFFF'}, {'v': 16, 'c': '#FFBF44'}]]},
    'chart-data-4': {'values': [80, 56, 34], 'color': '#A47CF6'},
    'chart-data-5': {'groups': [{'values': [68, 55, 84], 'fill': '#A47CF6', 'track': '#EDE5FD'}, {'values': [36, 87, 60], 'fill': '#3F447C', 'track': '#D4D7EA'}]},
    'chart-data-6': {'min': 75, 'max': 105, 'step': 5, 'series': [
        {'color': '#A47CF6', 'values': [82, 88, 94.3, 81, 97, 91, 103, 96, 92.6, 82]},
        {'color': '#FFC04C', 'values': [78, 84, 77, 86.7, 93, 80, 90.6, 101, 81, 97]}],
        'callouts': [{'series': 0, 'index': 6}, {'series': 1, 'index': 9}]},
    'chart-data-7': {'left': {'value': 80, 'color': '#FFBF44', 'rest': '#FFF1DE'}, 'middle': {'value': 49, 'color': '#A47CF6', 'rest': '#FFFFFF'}},
    'chart-data-8': {'values': [57, 25, 10, 8], 'colors': ['#A47CF6', '#C8B0FA', '#7E84BE', '#2F305E']},
    'chart-data-9': {'values': [57, 25, 10, 8], 'colors': ['#A47CF6', '#C8B0FA', '#7E84BE', '#2F305E']},
    'chart-data-10': {'labels': ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10'], 'min': 50, 'max': 110, 'step': 10,
                      'values': [64.4, 76.9, 88.6, 62.2, 94.7, 81.9, 106.4, 92.2, 84.4, 64.4], 'color': '#F73529',
                      'callouts': [{'index': 2, 'label': '94'}, {'index': 4, 'label': '93'}, {'index': 6, 'label': '103'}, {'index': 8, 'label': '92'}]},
    'chart-data-11': {'max': 250, 'step': 50, 'colors': ['#3F447C', '#7E84BE', '#C8B0FA'], 'charts': [
        [[82, 88, 30], [90, 70, 60], [95, 80, 45], [75, 85, 25]],
        [[30, 55, 115], [40, 50, 130], [55, 60, 105], [35, 45, 120]]]},
}

EXTRA_SCRIPT = r"""  // ----- محرك الرسوم: كل رسم SVG بحجم الإطار ويُقرأ من كتلة JSON بمعرّفه؛ X() يعكس الإحداثيات للعربية -----
  var NS = 'http://www.w3.org/2000/svg', W = 1280, TAU = Math.PI * 2;
  function J(id) { return JSON.parse(document.getElementById(id).textContent); }
  function E(t, a, p) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function X(x) { return RTL ? W - x : x; }
  function R(x, w) { return RTL ? W - x - w : x; }
  function host(id) { var s = document.querySelector('svg[data-chart="' + id + '"]'); while (s.firstChild) s.removeChild(s.firstChild); return s; }
  function T(s, x, y, str, o) { o = o || {}; var an = o.anchor || 'middle'; if (RTL && an !== 'middle') an = an === 'start' ? 'end' : 'start';
    var t = E('text', { x: X(x), y: y, 'font-size': o.size || 20, fill: o.fill || '#595959', 'text-anchor': an, 'dominant-baseline': 'central', 'font-weight': o.weight || 400, 'letter-spacing': o.ls || 0 }, s); t.textContent = str; return t; }
  function pct(v) { return Math.round(v) + '%'; }
  // نقطة على دائرة: الزاوية 0 أعلى وتزداد مع عقارب الساعة (تنعكس للعربية)
  function P(cx, cy, r, a) { return X(cx + r * Math.sin(a)).toFixed(2) + ',' + (cy - r * Math.cos(a)).toFixed(2); }
  function seg(s, cx, cy, r0, r1, a0, a1, fill, stroke) {
    var d, sw = RTL ? 0 : 1;
    if (a1 - a0 >= TAU - 1e-6) {
      d = 'M' + P(cx, cy, r1, 0) + ' A' + r1 + ',' + r1 + ' 0 1 ' + sw + ' ' + P(cx, cy, r1, Math.PI) + ' A' + r1 + ',' + r1 + ' 0 1 ' + sw + ' ' + P(cx, cy, r1, 0) + 'Z';
      if (r0 > 0) d += ' M' + P(cx, cy, r0, 0) + ' A' + r0 + ',' + r0 + ' 0 1 ' + sw + ' ' + P(cx, cy, r0, Math.PI) + ' A' + r0 + ',' + r0 + ' 0 1 ' + sw + ' ' + P(cx, cy, r0, 0) + 'Z';
    } else {
      var big = a1 - a0 > Math.PI ? 1 : 0;
      d = 'M' + P(cx, cy, r1, a0) + ' A' + r1 + ',' + r1 + ' 0 ' + big + ' ' + sw + ' ' + P(cx, cy, r1, a1);
      d += r0 > 0 ? ' L' + P(cx, cy, r0, a1) + ' A' + r0 + ',' + r0 + ' 0 ' + big + ' ' + (1 - sw) + ' ' + P(cx, cy, r0, a0) + 'Z' : ' L' + X(cx) + ',' + cy + 'Z';
    }
    return E('path', { d: d, fill: fill, 'fill-rule': 'evenodd', stroke: stroke || 'none', 'stroke-width': stroke ? 2 : 0, 'stroke-linejoin': 'round' }, s);
  }
  // حلقة من أجزاء {v (نسبة), c (لون)}؛ تعيد زاوية منتصف كل جزء
  function ring(s, cx, cy, r0, r1, parts, start, stroke) {
    var a = start || 0, mids = [];
    parts.forEach(function (p) { var a1 = a + p.v / 100 * TAU; if (p.v > 0) seg(s, cx, cy, r0, r1, a, a1, p.c, stroke); mids.push((a + a1) / 2); a = a1; });
    return mids;
  }
  function at(cx, cy, r, a) { return [cx + r * Math.sin(a), cy - r * Math.cos(a)]; }
  function smooth(pts) {
    var d = 'M' + X(pts[0][0]) + ',' + pts[0][1];
    for (var i = 0; i < pts.length - 1; i++) { var p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
      d += ' C' + X(p1[0] + (p2[0] - p0[0]) / 6) + ',' + (p1[1] + (p2[1] - p0[1]) / 6) + ' ' + X(p2[0] - (p3[0] - p1[0]) / 6) + ',' + (p2[1] - (p3[1] - p1[1]) / 6) + ' ' + X(p2[0]) + ',' + p2[1]; }
    return d;
  }
  // فقاعة قيمة فوق نقطة: مستطيل بمؤشر سفلي
  function callout(s, x, y, w, h, gap, color, str) {
    var top = y - gap - h; E('rect', { x: R(x - w / 2, w), y: top, width: w, height: h, rx: 6, fill: color }, s);
    E('path', { d: 'M' + X(x - 8) + ',' + (top + h - 1) + ' L' + X(x + 8) + ',' + (top + h - 1) + ' L' + X(x) + ',' + (top + h + 10) + 'Z', fill: color }, s);
    T(s, x, top + h / 2 + 1, str, { fill: '#fff', weight: 700, size: 20 });
  }
  var DARK = '#231C47';

  // 2) أعمدة رأسية بشبكة أفقية
  (function () { var d = J('chart-data'), s = host('chart-data'), x0 = 72, x1 = 578, top = 211, base = 587, k = (base - top) / d.max;
    for (var i = 0; i <= d.ticks; i++) { var y = base - (base - top) * i / d.ticks; E('line', { x1: X(x0), x2: X(x1), y1: y, y2: y, stroke: '#D9D9D9', 'stroke-width': 1 }, s); }
    var slot = (x1 - x0) / d.values.length, bw = slot * 0.815;
    d.values.forEach(function (v, i) { var bh = v * k, x = x0 + slot * i + (slot - bw) / 2; E('rect', { x: R(x, bw), y: base - bh, width: bw, height: bh, fill: d.colors[i % d.colors.length] }, s); });
  })();
  // 3) أربع حلقات نسب داخل البطاقات
  (function () { var d = J('chart-data-2'), s = host('chart-data-2'), C = [[494, 280], [1101, 280], [494, 554], [1101, 554]];
    d.items.forEach(function (it, i) { var c = C[i], m = ring(s, c[0], c[1], 34, 88, [{ v: it.value, c: it.color }, { v: 100 - it.value, c: '#FFFFFF' }], 0, DARK);
      var p = at(c[0], c[1], 61, m[0]); T(s, p[0], p[1], pct(it.value), { fill: '#fff', weight: 700, size: 18 }); });
  })();
  // 5) ثلاث حلقات بأجزاء ملونة
  (function () { var d = J('chart-data-3'), s = host('chart-data-3'), G = [[1069, 179, 71, 98], [729, 492, 70, 96], [1054, 492, 84, 116]];
    d.rings.forEach(function (parts, i) { var g = G[i]; ring(s, g[0], g[1], g[2], g[3], parts, 0, DARK); });
  })();
  // 7) ثلاث حلقات بنسبة وبقيتها
  (function () { var d = J('chart-data-4'), s = host('chart-data-4'), xs = [253, 642, 1028], cy = 329;
    d.values.forEach(function (v, i) { var m = ring(s, xs[i], cy, 46, 118, [{ v: v, c: d.color }, { v: 100 - v, c: '#FFFFFF' }], 0, DARK);
      var p = at(xs[i], cy, 82, m[0]), q = at(xs[i], cy, 82, m[1]);
      T(s, p[0], p[1], pct(v), { fill: '#fff', weight: 700 }); if (v < 100) T(s, q[0], q[1], pct(100 - v), { fill: '#3F447C', weight: 700 }); });
  })();
  // 8) أشرطة تقدّم أفقية
  (function () { var d = J('chart-data-5'), s = host('chart-data-5'), xs = [77, 664], ys = [163, 269, 375], w = 537, h = 98;
    d.groups.forEach(function (g, i) { g.values.forEach(function (v, j) { var fw = Math.max(h * 0.9, w * Math.min(100, v) / 100);
      E('rect', { x: R(xs[i], w), y: ys[j], width: w, height: h, rx: 13, fill: g.track }, s);
      E('rect', { x: R(xs[i], fw), y: ys[j], width: fw, height: h, rx: 13, fill: g.fill }, s);
      T(s, xs[i] + 34, ys[j] + h / 2 + 2, pct(v), { anchor: 'start', fill: '#fff', weight: 700, size: 44, ls: -1.5 }); }); });
  })();
  // 9) منحنيان ناعمان بمحور قيم واحد
  (function () { var d = J('chart-data-6'), s = host('chart-data-6'), x0 = 582, dx = 68.2, top = 88, base = 354, k = (base - top) / (d.max - d.min);
    for (var v = d.min; v <= d.max; v += d.step) { var y = base - (v - d.min) * k; E('line', { x1: X(540), x2: X(1230), y1: y, y2: y, stroke: '#EEF0F5', 'stroke-width': 1 }, s); T(s, 523, y, String(v), { anchor: 'end', fill: '#D3D7E6' }); }
    var pts = d.series.map(function (sr) { return sr.values.map(function (v, i) { return [x0 + dx * i, base - (v - d.min) * k]; }); });
    d.series.forEach(function (sr, i) { E('path', { d: smooth(pts[i]), fill: 'none', stroke: sr.color, 'stroke-width': 5, 'stroke-linecap': 'round' }, s); });
    d.callouts.forEach(function (c) { var p = pts[c.series][c.index]; callout(s, p[0], p[1], 79, 38, 16, d.series[c.series].color, String(d.series[c.series].values[c.index])); });
  })();
  // 10) حلقتان بقيمة في المنتصف
  (function () { var d = J('chart-data-7'), s = host('chart-data-7');
    ring(s, 269, 489, 72, 120, [{ v: d.left.value, c: d.left.color }, { v: 100 - d.left.value, c: d.left.rest }], 0);
    T(s, 269, 491, pct(d.left.value), { fill: d.left.color, weight: 700, size: 40 });
    ring(s, 640, 474, 73, 105, [{ v: d.middle.value, c: d.middle.color }, { v: 100 - d.middle.value, c: d.middle.rest }], 0, DARK);
    T(s, 640, 476, pct(d.middle.value), { fill: d.middle.color, weight: 700, size: 40 });
  })();
  // 11 و12) دائرتان مجزأتان
  function pie(id, cx, cy, radii, start, sizes, lr) { var d = J(id), s = host(id), a = start;
    d.values.forEach(function (v, i) { var a1 = a + v / 100 * TAU, r = radii[i] || radii[radii.length - 1]; seg(s, cx, cy, 0, r, a, a1, d.colors[i]);
      var p = at(cx, cy, r * lr, (a + a1) / 2); T(s, p[0], p[1], pct(v), { fill: '#fff', weight: 700, size: sizes[i] || 22, ls: -1.5 }); a = a1; });
  }
  pie('chart-data-8', 328, 300, [200, 186, 172, 164], 0, [40, 28, 24, 22], 0.56);
  pie('chart-data-9', 922, 357, [213, 210, 209, 207], -50 / 360 * TAU, [40, 26, 22, 22], 0.58);
  // 13) منحنى بفقاعات قيم
  (function () { var d = J('chart-data-10'), s = host('chart-data-10'), x0 = 138, dx = 111.4, top = 188, base = 404, k = (base - top) / (d.max - d.min);
    for (var v = d.min; v <= d.max; v += d.step) { var y = base - (v - d.min) * k; E('line', { x1: X(82), x2: X(1197), y1: y, y2: y, stroke: v === d.min ? '#D0D0D0' : '#EEEEEE', 'stroke-width': 1 }, s); }
    d.labels.forEach(function (l, i) { T(s, x0 + dx * i, 436, l); });
    var pts = d.values.map(function (v, i) { return [x0 + dx * i, base - (v - d.min) * k]; });
    E('path', { d: smooth(pts), fill: 'none', stroke: d.color, 'stroke-width': 4, 'stroke-linecap': 'round' }, s);
    d.callouts.forEach(function (c) { var p = pts[c.index]; callout(s, p[0], p[1], 83, 38, 23, '#3F447C', c.label || String(d.values[c.index])); });
  })();
  // 15) أعمدة أفقية مكدسة في بطاقتين
  (function () { var d = J('chart-data-11'), s = host('chart-data-11'), X0 = [101, 702], k = 469 / d.max, y0 = 291, dy = 51.5, h = 43;
    d.charts.forEach(function (rows, ci) { var x0 = X0[ci];
      for (var t = 0; t <= d.max; t += d.step) { var x = x0 + t * k; E('line', { x1: X(x), x2: X(x), y1: 285, y2: 492, stroke: t ? '#DADDEA' : '#C9CCD8', 'stroke-width': 1 }, s); T(s, x, 523, String(t)); }
      rows.forEach(function (row, ri) { var x = x0; row.forEach(function (v, j) { var w = v * k; E('rect', { x: R(x, w), y: y0 + dy * ri, width: w, height: h, fill: d.colors[j] }, s); x += w; }); });
    });
  })();
"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'cx', 'icon': '📋',
    'name': 'نتائج الاستبيان', 'nameEn': 'Survey Results',
    'description': 'خمس عشرة شريحة لعرض نتائج استبيان: غلاف، أعمدة، حلقات نسب، أيقونات أشخاص، منحنيات، دوائر، وأعمدة مكدسة',
    'descriptionEn': 'Fifteen survey-results slides: cover, bars, percentage donuts, people icons, trend lines, pies and stacked bars',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'أعمدة وأربعة أرقام رئيسية', 'titleEn': 'Bar Chart & Key Figures', 'needsData': True},
        {'title': 'أربع حلقات نسب', 'titleEn': 'Four Percentage Donuts', 'needsData': True},
        {'title': 'مقارنة بأيقونات الأشخاص', 'titleEn': 'People Icon Comparison', 'needsData': True},
        {'title': 'حلقات البيانات', 'titleEn': 'Data Rings', 'needsData': True},
        {'title': 'أربع نسب بالأيقونات', 'titleEn': 'Four Icon Percentages', 'needsData': True},
        {'title': 'ثلاث حلقات نسب', 'titleEn': 'Three Donut Charts', 'needsData': True},
        {'title': 'أشرطة التقدّم', 'titleEn': 'Progress Bars', 'needsData': True},
        {'title': 'منحنيان ومؤشرات', 'titleEn': 'Trend Lines & KPIs', 'needsData': True},
        {'title': 'حلقتان وقائمة', 'titleEn': 'Two Donuts & List', 'needsData': True},
        {'title': 'دائرة مجزأة ومؤشران', 'titleEn': 'Pie Chart & Highlights', 'needsData': True},
        {'title': 'دائرة مجزأة وملاحظات', 'titleEn': 'Pie Chart & Notes', 'needsData': True},
        {'title': 'منحنى بقيم ومؤشرات مالية', 'titleEn': 'Line Chart & Financials', 'needsData': True},
        {'title': 'التوزيع حسب الجنس', 'titleEn': 'Gender Split', 'needsData': True},
        {'title': 'أعمدة مكدسة لعامين', 'titleEn': 'Stacked Bars by Year', 'needsData': True},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ أرقام الرسوم والحلقات والأشرطة في كتل JSON بالمعرّفات chart-data حتى chart-data-11 فعدّل القيم هناك.',
}
