# -*- coding: utf-8 -*-
# نموذج «مقترح مختبر الابتكار المؤسسي»: تسع عشرة شريحة بهوية زرقاء نيلية (غلاف، المحتويات، فاصل قسم، الملخص التنفيذي،
# فرصة السوق، بيان المشكلة، الرؤية والرسالة، الأهداف الاستراتيجية، نموذج التشغيل، هيكل الحوكمة، المنهجية، المنظومة والشراكات،
# متطلبات الموارد، توزيع الميزانية، المؤشرات، خارطة التنفيذ، الخطوات التالية، الأسئلة، الشكر والتواصل).
KEY = 'sl-corporate-innovation-lab-proposal'
TITLE = {'ar': 'مقترح مختبر الابتكار المؤسسي', 'en': 'Corporate Innovation Lab Proposal'}
COMMENT = ('نموذج «مقترح مختبر الابتكار المؤسسي»: شرائح بيضاء بعنوان نيلي غامق وكلمة «شريحة» خفيفة، وشرائح غلاف/فاصل/ختام بخلفية نيلية '
           'وأشرطة منحنية SVG (تُعكس للعربية)، وبطاقات بتدرّجات أزرق سماوي وبنفسجي فاتح، ورسوم SVG تُرسم من كتل chart-data.')
VARS = ('--ink: #111111; --navy: #160578; --accent: #3843B7; --royal: #3843B7; --sky: #77C0E0; --mid: #439DD1; --hblue: #4299CF; '
        '--deep: #100F51; --lav: #A7A7EF; --ice: #E4F3FA; --bg: #FFFFFF;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}


def st(top, start=None, w=None, h=None, end=None, extra=''):
    s = 'top:%spx;' % top
    if start is not None: s += 'inset-inline-start:%spx;' % start
    if end is not None: s += 'inset-inline-end:%spx;' % end
    if w is not None: s += 'width:%spx;' % w
    if h is not None: s += 'height:%spx;' % h
    return ' style="%s%s"' % (s, extra)


def T(tag, cls, top, start, w, tok, extra=''):
    return '<%s class="abs %s"%s>%s</%s>' % (tag, cls, st(top, start, w, extra=extra), tok, tag)


LOGO_SVG = ('<svg class="lg-i" viewBox="0 0 56 60" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M9 7C21 1 39 1 51 8C56 20 56 39 51 51C39 58 20 59 7 53C2 40 2 20 9 7ZM17 17C26 13 35 13 43 17C45 26 45 35 42 43C33 46 24 47 15 43C13 34 13 25 17 17Z"/>'
            '<path fill="#fff" opacity=".18" d="M9 7C21 1 39 1 51 8L43 17C35 13 26 13 17 17Z"/></svg>')


def logo(top, start, cls=''):
    return '<div class="logo %s"%s>%s<p class="lg-t">§LOGO§</p></div>' % (cls, st(top, start), LOGO_SVG)


HEAD = '<p class="co">§CO§</p>'


def ttl(tok, w=None, top=112):
    return '<h1 class="ttl"%s>§PRE§<b>§%s§</b>§POST§</h1>' % (st(top, 36, w), tok)


ARW = '<svg class="arw" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M7.5 12h8.5M12.5 8.5l3.5 3.5-3.5 3.5"/></svg>'


def bul(top, start, tok, w=260):
    return '<p class="abs bl"%s>%s<span>§%s§</span></p>' % (st(top, start, w), ARW, tok)


ICON = {
    'eye': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 5C6.5 5 2.5 9.5 1.5 12c1 2.5 5 7 10.5 7s9.5-4.5 10.5-7C21.5 9.5 17.5 5 12 5zm0 2.2c2.7 0 4.8 2.1 4.8 4.8s-2.1 4.8-4.8 4.8-4.8-2.1-4.8-4.8 2.1-4.8 4.8-4.8z"/><circle cx="12" cy="12" r="2.7"/></svg>',
    'target': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1.3" fill="currentColor"/><path d="M12 1.5v5M12 17.5v5M1.5 12h5M17.5 12h5"/></svg>',
    'goal': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="11" cy="13" r="8"/><circle cx="11" cy="13" r="4.4"/><circle cx="11" cy="13" r="1.2" fill="currentColor"/><path d="M11 13l9-9M16.5 4h3.5v3.5"/></svg>',
    'minus': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="currentColor"/><rect x="6.5" y="10.6" width="11" height="2.8" rx="1.2" fill="#fff"/></svg>',
    'check': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="currentColor"/><path d="M6.8 12.4l3.4 3.4 7-7.2" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M3 10l9-7 9 7v11H3z"/><path d="M3 10l9 6 9-6"/><path d="M6.5 12V6h11v6"/><path d="M9 8.5h6M9 10.8h6"/></svg>',
    'globe': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.5 12h19M4 7h16M4 17h16"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 3.5l3.2 3.6-2 2.4c1.3 2.9 3.5 5.1 6.4 6.4l2.4-2 3.6 3.2-1.8 2.6c-7.4-.6-13.4-6.6-14-14z"/><path d="M14 2.5a8 8 0 0 1 7.5 7.5M14 6a4.5 4.5 0 0 1 4 4"/></svg>',
}

# ---------------------------------------------------------------- الأنماط
STYLE = """  .abs { position: absolute; margin: 0; }
  .frame p, .frame h1, .frame h2, .frame ul { margin: 0; }
  .bgsvg { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .mir { transform: scaleX(-1); }
  .dark { background: linear-gradient(135deg, #100F51 0%, #1F2373 38%, #3843B7 100%); color: #fff; }
  /* خطوط رأسية رفيعة باهتة */
  .vl { position: absolute; background: repeating-linear-gradient(90deg, rgb(160 160 255 / .42) 0 1px, transparent 1px 75.6px); }
  .vl.fd { -webkit-mask-image: linear-gradient(180deg, #000, transparent); mask-image: linear-gradient(180deg, #000, transparent); }
  .vl.fu { -webkit-mask-image: linear-gradient(0deg, #000 40%, transparent); mask-image: linear-gradient(0deg, #000 40%, transparent); }
  /* رأس الشرائح البيضاء */
  .co { position: absolute; top: 71px; inset-inline-start: 42px; margin: 0; font-size: 17px; line-height: 24px; letter-spacing: 3.3px; color: #111; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 19px; font-weight: 500; }
  .ttl { position: absolute; margin: 0; font-size: 41px; line-height: 50px; font-weight: 700; color: var(--navy); text-transform: uppercase; letter-spacing: -.4px; }
  .ttl .lt { font-weight: 300; }
  html[lang="ar"] .ttl { font-size: 43px; font-weight: 800; letter-spacing: 0; }
  html[lang="ar"] .ttl .lt { font-weight: 300; }
  /* الشعار */
  .logo { position: absolute; display: flex; align-items: center; gap: 26px; color: #4A9FD8; }
  .logo .lg-i { width: 54px; height: 58px; flex: none; transform: rotate(-6deg); }
  .lg-t { margin: 0; font-size: 16.5px; line-height: 23px; letter-spacing: 2.2px; color: #fff; }
  html[lang="ar"] .lg-t { letter-spacing: 0; font-size: 18px; line-height: 25px; }
  /* نصوص عامة */
  .p { font-size: 17.5px; line-height: 23px; color: var(--ink); }
  .p20 { font-size: 20px; line-height: 25px; color: var(--ink); }
  .ps { font-size: 15px; line-height: 20px; color: var(--ink); }
  .stm { font-size: 22.5px; line-height: 29px; font-weight: 700; color: #000; }
  .hh { font-size: 19.5px; line-height: 25px; font-weight: 700; color: var(--navy); text-transform: uppercase; }
  .num { font-weight: 300; }
  html[lang="ar"] .p { font-size: 18px; line-height: 25px; }
  html[lang="ar"] .ps { font-size: 15.5px; line-height: 21px; }
  html[lang="ar"] .stm { font-weight: 800; line-height: 31px; }
  html[lang="ar"] .hh { font-weight: 800; }
  .bl { display: flex; align-items: center; gap: 13px; font-size: 15px; line-height: 20px; color: var(--ink); }
  .bl .arw { width: 19px; height: 19px; flex: none; color: #333; }
  html[dir="rtl"] .bl .arw { transform: scaleX(-1); }
  html[lang="ar"] .bl { font-size: 15.5px; }
  .ul { list-style: none; padding: 0; }
  .ul li { border-bottom: 1px solid #D9D9D9; }
  .ul li:last-child { border-bottom: 0; }

  /* 1) الغلاف */
  .gt { background: linear-gradient(180deg, #86C8EC 0%, #FFFFFF 92%) 0 0 / 100% var(--lh) repeat-y; -webkit-background-clip: text; background-clip: text; color: transparent; }
  .s1 .cv { font-size: 68px; line-height: 84px; font-weight: 700; --lh: 84px; letter-spacing: -.5px; text-transform: uppercase; }
  html[lang="ar"] .s1 .cv { font-weight: 800; letter-spacing: 0; font-size: 70px; }
  .s1 .rule { position: absolute; top: 435px; inset-inline-start: 72px; width: 122px; height: 3px; background: #7EBBE7; }
  .s1 .sub { font-size: 29.5px; line-height: 40px; letter-spacing: 3.6px; color: #fff; }
  .s1 .date { font-size: 19px; line-height: 26px; letter-spacing: 5.2px; font-weight: 700; color: #7EBBE7; }
  html[lang="ar"] .s1 .sub, html[lang="ar"] .s1 .date { letter-spacing: 0; }
  html[lang="ar"] .s1 .sub { font-size: 31px; }
  html[lang="ar"] .s1 .date { font-size: 21px; }

  /* 2) المحتويات */
  .s2 .col { position: absolute; top: 160px; width: 256px; height: 560px; background: linear-gradient(205deg, #CDE7F4 0%, #FFFFFF 42%, #FFFFFF 66%, #E7F3FA 100%); }
  .s2 .band { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 312px; }
  .s2 .ttl2 { font-size: 60px; line-height: 76px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: -.5px; }
  html[lang="ar"] .s2 .ttl2 { font-weight: 800; letter-spacing: 0; }
  .s2 .co { top: 96px; inset-inline-start: 63px; }
  .s2 .n { font-size: 32px; line-height: 40px; font-weight: 300; color: var(--mid); }
  .s2 .h { font-size: 25px; line-height: 32px; font-weight: 700; color: var(--navy); }
  html[lang="ar"] .s2 .h { font-weight: 800; }

  /* 3) فاصل القسم */
  .s3 .big { font-size: 205px; line-height: 1; font-weight: 700; color: transparent; -webkit-text-stroke: 3px #fff; font-family: Arial, Helvetica, sans-serif; letter-spacing: -6px; }
  .s3 .cv { font-size: 68px; line-height: 85px; font-weight: 700; --lh: 85px; text-transform: uppercase; letter-spacing: -.5px; }
  html[lang="ar"] .s3 .cv { font-weight: 800; letter-spacing: 0; }
  .wp { font-size: 23.5px; line-height: 32px; color: #fff; }

  /* بطاقة متدرّجة زرقاء مشتركة */
  .gcard { position: absolute; background: linear-gradient(20deg, #4251BE 0%, #6A9FD8 55%, #7AC3E2 100%); }
  /* 4) الملخص */
  .s4 .gcard { top: 387px; inset-inline-start: 0; width: 738px; height: 245px; border-start-end-radius: 14px; border-end-end-radius: 62px; }
  .s4 .sep { position: absolute; top: 418px; width: 1px; height: 184px; background: rgb(255 255 255 / .85); }
  .kh { font-size: 17px; line-height: 22px; font-weight: 700; color: #fff; text-transform: uppercase; }
  .kv { font-size: 39px; line-height: 48px; font-weight: 300; color: #fff; }
  .kt { font-size: 17.5px; line-height: 23px; color: #fff; }
  html[lang="ar"] .kh { font-weight: 800; }
  html[lang="ar"] .kt { font-size: 18px; line-height: 25px; }
  .chart { position: absolute; overflow: visible; }
  .chart text { font-family: var(--font); font-size: 14px; fill: #595959; }

  /* 5) فرصة السوق */
  .s5 .gry { position: absolute; background: linear-gradient(180deg, #FFFFFF 18%, #E9E9E9 78%, #D9D9D9 100%); border-end-start-radius: 20px; border-end-end-radius: 20px; }
  .s5 .glow { position: absolute; height: 112px; background: linear-gradient(180deg, #BFE2F2 0%, #FFFFFF 100%); border-start-start-radius: 20px; border-start-end-radius: 20px; }
  .s5 .pill { position: absolute; height: 86px; border-radius: 12px; border: 2px solid #fff; display: flex; align-items: center; padding-inline: 14px 12px; color: #fff; box-shadow: 0 2px 6px rgb(30 60 140 / .18); }
  .s5 .pill .yr { font-size: 17px; letter-spacing: 3.6px; width: 96px; }
  html[lang="ar"] .s5 .pill .yr { letter-spacing: 0; font-size: 19px; }
  .s5 .pill .v { font-size: 39px; font-weight: 300; flex: 1; }
  .s5 .pill svg { width: 26px; height: 26px; }
  .s5 .mh { font-size: 19.5px; line-height: 25px; font-weight: 700; color: #000; }
  html[lang="ar"] .s5 .mh { font-weight: 800; }
  .s5 .mv { font-size: 39px; line-height: 46px; font-weight: 300; color: var(--sky); }

  /* 6) بيان المشكلة */
  .s6 .nv { position: absolute; top: 180px; inset-inline-end: 0; width: 220px; height: 153px; background: var(--navy); }
  .s6 .gcard { top: 180px; inset-inline-start: 0; width: 1132px; height: 153px; border-start-end-radius: 16px; border-end-end-radius: 46px; }
  .s6 .bh { font-size: 25.5px; line-height: 32px; font-weight: 700; color: #fff; }
  html[lang="ar"] .s6 .bh { font-weight: 800; }
  .s6 .bt { font-size: 22.5px; line-height: 29px; font-weight: 400; color: #fff; }
  .s6 .mi { position: absolute; top: 353px; width: 23px; height: 23px; color: var(--royal); }
  .s6 .ph { font-size: 20.5px; line-height: 25px; font-weight: 700; color: var(--hblue); }
  html[lang="ar"] .s6 .ph { font-weight: 800; }
  .s6 .hr { position: absolute; top: 464px; inset-inline-start: 36px; width: 1244px; height: 1px; background: #7EBBE7; }

  /* 7) الرؤية والرسالة */
  .s7 .vc { position: absolute; top: 205px; inset-inline-start: 35px; width: 238px; height: 141px; border-end-start-radius: 22px; background: linear-gradient(30deg, #77C0E0 0%, #CFE8F5 42%, #FFFFFF 75%); }
  .s7 .mc { position: absolute; top: 272px; inset-inline-start: 448px; width: 236px; height: 145px; border-start-end-radius: 22px; background: linear-gradient(215deg, #C2B6FB 0%, #E8E3FE 40%, #FFFFFF 72%); }
  .s7 .ic { position: absolute; width: 48px; height: 48px; }
  .s7 .our { font-size: 24px; line-height: 30px; font-weight: 400; }
  .s7 .our b { font-weight: 700; }
  html[lang="ar"] .s7 .our b { font-weight: 800; }
  .s7 .val { position: absolute; top: 62px; inset-inline-end: 0; width: 499px; height: 596px; border-start-start-radius: 62px; border-end-start-radius: 62px; background: linear-gradient(215deg, #3B46BB 0%, #2A3095 45%, #110F55 100%); }
  .s7 .vn { font-size: 39px; line-height: 44px; font-weight: 300; color: #8E7EF2; }
  .s7 .vh { font-size: 19px; line-height: 24px; font-weight: 700; color: #fff; text-transform: uppercase; }
  html[lang="ar"] .s7 .vh { font-weight: 800; }
  .s7 .vt { font-size: 18.5px; line-height: 23px; color: #fff; }
  html[lang="ar"] .s7 .vt { line-height: 25px; }

  /* 8) الأهداف */
  .s8 .box { position: absolute; top: 299px; width: 220px; height: 366px; border-top: 2px solid var(--royal); border-inline-end: 2px solid var(--royal); border-start-end-radius: 30px; background: linear-gradient(215deg, #D0E8F5 0%, #FFFFFF 40%); }
  .s8 .pn { position: absolute; top: 281px; width: 77px; height: 38px; border: 2px solid #2D4A5A; border-radius: 19px; background: #fff; display: grid; place-items: center; font-size: 19px; color: var(--royal); }
  .s8 .oh { font-size: 19.5px; line-height: 25px; font-weight: 700; color: var(--navy); text-transform: uppercase; }
  html[lang="ar"] .s8 .oh { font-weight: 800; }
  .s8 .ul li { font-size: 15px; line-height: 20px; padding: 12px 0 11px; padding-inline-start: 10px; }
  html[lang="ar"] .s8 .ul li { font-size: 15.5px; }

  /* 9) نموذج التشغيل */
  .s9 .chev { position: absolute; top: 199px; width: 296px; height: 130px; }
  .s9 .chh { font-size: 19.5px; line-height: 25px; font-weight: 700; text-transform: uppercase; }
  html[lang="ar"] .s9 .chh { font-weight: 800; }
  .s9 .strip { position: absolute; top: 337px; inset-inline-start: 0; width: 1280px; height: 91px; background: #E3F2FA; }
  .s9 .ul li { font-size: 17.5px; line-height: 23px; padding: 13px 10px 13px; }
  html[lang="ar"] .s9 .ul li { font-size: 18px; }

  /* 10) الحوكمة */
  .s10 .top { position: absolute; top: 143px; inset-inline-start: 542px; width: 296px; height: 85px; border-radius: 13px; background: linear-gradient(90deg, #C3BAFC, #A6A6EE); display: grid; place-items: center; font-size: 19px; font-weight: 700; color: var(--navy); }
  html[dir="rtl"] .s10 .top { background: linear-gradient(270deg, #C3BAFC, #A6A6EE); }
  .s10 .l2 { position: absolute; top: 285px; width: 296px; height: 84px; border-radius: 13px; border: 2px solid #D4EAF5; background: linear-gradient(90deg, #B1DBF0 0%, #E3F2FA 45%, #E6F3FA 100%); display: grid; place-items: center; font-size: 20px; font-weight: 700; color: var(--hblue); }
  html[dir="rtl"] .s10 .l2 { background: linear-gradient(270deg, #B1DBF0 0%, #E3F2FA 45%, #E6F3FA 100%); }
  .s10 .l3 { position: absolute; width: 299px; height: 62px; border-radius: 11px; border: 2px solid #A8D5EC; border-top-color: #D8EDF7; border-inline-start-color: #D8EDF7; background: #fff; display: grid; place-items: center; font-size: 18.5px; font-weight: 700; color: var(--hblue); }
  html[lang="ar"] .s10 .top, html[lang="ar"] .s10 .l2, html[lang="ar"] .s10 .l3 { font-weight: 800; }
  .s10 .tree { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }

  /* 11) المنهجية */
  .s11 .card { position: absolute; top: 232px; width: 240px; height: 326px; border-radius: 15px; border: 3px solid #C5BDF6; background: #fff; box-shadow: 0 6px 14px rgb(40 60 120 / .10); }
  .s11 .card.b { border-color: #CDE8F3; }
  .s11 .mh { font-size: 18.5px; line-height: 24px; font-weight: 700; color: var(--navy); text-transform: uppercase; }
  .s11 .card.b .mh { color: var(--hblue); }
  html[lang="ar"] .s11 .mh { font-weight: 800; }
  .s11 .ms { font-size: 18.5px; line-height: 23px; color: var(--ink); }
  .s11 .ul li { font-size: 15px; line-height: 20px; padding: 12px 9px 12px; }
  html[lang="ar"] .s11 .ul li { font-size: 15.5px; }
  .s11 .foot { position: absolute; top: 606px; inset-inline-start: 340px; width: 600px; text-align: center; font-size: 18.5px; font-weight: 700; color: var(--navy); }

  /* 12) المنظومة */
  .s12 .lb { position: absolute; text-align: center; font-size: 20px; line-height: 26px; font-weight: 700; text-transform: uppercase; inset-inline-start: 340px; width: 600px; }
  html[lang="ar"] .s12 .lb { font-weight: 800; }
  .s12 .dot { position: absolute; width: 30px; height: 30px; border-radius: 50%; background: #fff; border: 3px solid #2C4A5C; display: grid; place-items: center; }
  .s12 .dot::after { content: ""; width: 14px; height: 14px; border-radius: 50%; background: var(--c, var(--sky)); }
  .s12 .w { color: #fff; }

  /* 13) الموارد */
  .s13 .tc { position: absolute; top: 185px; width: 282px; height: 146px; border-end-start-radius: 24px; background: linear-gradient(28deg, #74BEDF 0%, #C7E4F3 38%, #FFFFFF 66%); }
  .s13 .lc { position: absolute; top: 330px; width: 262px; height: 112px; border-start-end-radius: 24px; background: linear-gradient(212deg, #C2B6FB 0%, #EAE6FE 38%, #FFFFFF 70%); }
  .s13 .rn { font-size: 30px; line-height: 36px; font-weight: 300; color: #222; }
  .s13 .ul li { font-size: 17.5px; line-height: 23px; padding: 13px 10px 13px; }
  html[lang="ar"] .s13 .ul li { font-size: 18px; }

  /* 14) الميزانية */
  .s14 .pan { position: absolute; top: 58px; inset-inline-end: 0; width: 375px; height: 605px; border-start-start-radius: 62px; border-end-start-radius: 62px; background: var(--ice); }
  .s14 .bv { font-size: 44px; line-height: 50px; font-weight: 300; }
  .s14 .bh { font-size: 19.5px; line-height: 25px; font-weight: 700; color: #000; text-transform: uppercase; }
  html[lang="ar"] .s14 .bh { font-weight: 800; }
  .s14 .in { font-size: 30px; line-height: 36px; font-weight: 300; color: #222; }
  .s14 .vb { position: absolute; width: 1.5px; height: 54px; background: #7EBBE7; }
  .s14 .ctr { position: absolute; top: 412px; inset-inline-start: 595px; width: 200px; text-align: center; font-size: 44px; line-height: 52px; font-weight: 300; color: #111; }

  /* 15) المؤشرات */
  .s15 .bx { position: absolute; top: 212px; height: 445px; border-radius: 24px; border: 3px solid var(--sky); }
  .s15 .bx.n { border-color: var(--navy); border-radius: 28px; }
  .s15 .tb td { padding: 0; height: 46px; border-bottom: 1px solid #D9D9D9; font-size: 17.5px; }
  .s15 .tb tr:last-child td { border-bottom: 0; }
  .s15 .tb td:first-child { width: 74px; text-align: end; padding-inline-end: 9px; font-weight: 700; border-inline-end: 1px solid #D9D9D9; }
  .s15 .tb td:last-child { padding-inline-start: 10px; }
  .s15 .pct { position: absolute; width: 150px; text-align: center; font-size: 30px; line-height: 36px; font-weight: 300; color: #111; }
  .s15 .ring { position: absolute; width: 150px; height: 150px; }

  /* 16) خارطة التنفيذ */
  .s16 .m { position: absolute; top: 330px; width: 116px; height: 130px; border-radius: 16px; border: 3px solid var(--c); background: linear-gradient(180deg, #FFFFFF 0%, var(--t) 100%); }
  .s16 .m span { position: absolute; top: 24px; inset-inline-start: 0; width: 100%; text-align: center; font-size: 18px; font-weight: 700; color: var(--k); }
  .s16 .ph { position: absolute; top: 402px; height: 35px; background: var(--c); color: #fff; font-size: 18px; line-height: 35px; font-weight: 700; letter-spacing: 5px; text-align: center; }
  html[lang="ar"] .s16 .ph { letter-spacing: 0; font-weight: 800; font-size: 19px; }
  .s16 .ln { position: absolute; width: 1.5px; background: var(--c); }
  .s16 .ln::after { content: ""; position: absolute; inset-inline-start: -3.5px; width: 8px; height: 8px; border-radius: 50%; background: var(--c); }
  .s16 .ln.up::after { top: -4px; } .s16 .ln.dn::after { bottom: -4px; }

  /* 17) الخطوات التالية */
  .s17 .g { position: absolute; width: 354px; height: 216px; border-end-start-radius: 30px; border-start-start-radius: 4px; background: linear-gradient(196deg, #FFFFFF 0%, #FFFFFF 24%, #E8E8E8 66%, #D2D2D2 100%); }
  .s17 .b { position: absolute; width: 354px; height: 214px; border-start-end-radius: 34px; background: linear-gradient(210deg, #B2DBEE 0%, #E0F0F8 30%, #FFFFFF 64%); }
  .s17 .ck { position: absolute; width: 38px; height: 38px; color: var(--mid); }
  .s17 .gs { font-size: 20px; line-height: 25.5px; color: var(--ink); }

  /* 18) الأسئلة */
  .s18 .qa { font-size: 150px; line-height: 150px; font-weight: 800; color: #fff; letter-spacing: -3px; }
  html[lang="ar"] .s18 .qa { font-size: 120px; letter-spacing: 0; }
  .s18 .q { font-size: 23.5px; line-height: 30px; font-weight: 700; color: #fff; text-transform: uppercase; }
  html[lang="ar"] .s18 .q { font-weight: 800; }
  .s18 .logo { color: var(--royal); }
  .s18 .lg-t { color: #222; }
  .s18 .qn { font-size: 30px; line-height: 36px; font-weight: 300; color: #222; }
  .s18 .qh { font-size: 19.5px; line-height: 25px; font-weight: 700; color: #000; }
  html[lang="ar"] .s18 .qh { font-weight: 800; }
  .s18 .sp { position: absolute; width: 334px; height: 6px; border-bottom: 1px solid var(--royal); }
  .s18 .sp::before { content: ""; position: absolute; inset-inline-start: 0; top: 0; width: 90px; height: 6px; background: var(--royal); }

  /* 19) الشكر */
  .s19 .ty { font-size: 58px; line-height: 76px; font-weight: 700; }
  html[lang="ar"] .s19 .ty { font-weight: 800; }
  .s19 .ci { position: absolute; width: 36px; height: 36px; color: #fff; }
  .s19 .sp { position: absolute; width: 295px; height: 5px; border-bottom: 1px solid #fff; }
  .s19 .sp::before { content: ""; position: absolute; inset-inline-start: 0; top: 0; width: 90px; height: 5px; background: var(--mid); }
  .s19 .lab { font-size: 19.5px; line-height: 25px; font-weight: 700; color: #fff; text-transform: uppercase; }
  html[lang="ar"] .s19 .lab { font-weight: 800; }"""

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="cl-a" gradientUnits="userSpaceOnUse" x1="0" y1="640" x2="1040" y2="60"><stop offset="0" stop-color="#3443A6"/><stop offset=".45" stop-color="#3A4BB0"/><stop offset=".72" stop-color="#4D71C4"/><stop offset="1" stop-color="#6CB0DE"/></linearGradient>'
               '<linearGradient id="cl-band" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1B1F68"/><stop offset=".55" stop-color="#2A3193"/><stop offset="1" stop-color="#3944B8"/></linearGradient>'
               '<linearGradient id="cl-a3" gradientUnits="userSpaceOnUse" x1="0" y1="90" x2="1060" y2="530"><stop offset="0" stop-color="#3A46B4"/><stop offset=".55" stop-color="#3B4AAE"/><stop offset="1" stop-color="#5A8EC0"/></linearGradient>'
               '<linearGradient id="cl-b3" gradientUnits="userSpaceOnUse" x1="0" y1="200" x2="1060" y2="700"><stop offset="0" stop-color="#21257D"/><stop offset=".5" stop-color="#252C88"/><stop offset="1" stop-color="#4C6EB8"/></linearGradient>'
               '<linearGradient id="cl-s3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3843B7"/><stop offset=".55" stop-color="#2B328E"/><stop offset="1" stop-color="#030428"/></linearGradient>'
               '<linearGradient id="cl-chn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".35" stop-color="#E7E5F4"/><stop offset="1" stop-color="#3843B7"/></linearGradient>'
               '<linearGradient id="cl-chs" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".4" stop-color="#C9E5F3"/><stop offset="1" stop-color="#77C0E0"/></linearGradient>'
               '<linearGradient id="cl-sl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#A5A3EF"/><stop offset="1" stop-color="#C9C7F8"/></linearGradient>'
               '<linearGradient id="cl-sr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#A6D3EA"/><stop offset="1" stop-color="#6DBBDF"/></linearGradient>'
               '<linearGradient id="cl-loop" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3843B7"/><stop offset="1" stop-color="#4AA2D6"/></linearGradient>'
               '<linearGradient id="cl-e1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CBE7F4"/><stop offset="1" stop-color="#74BEDF"/></linearGradient>'
               '<linearGradient id="cl-e2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ABA7F0"/><stop offset=".5" stop-color="#7B7BDF"/><stop offset="1" stop-color="#3843B7"/></linearGradient>'
               '<linearGradient id="cl-tl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B318F"/><stop offset="1" stop-color="#3843B7"/></linearGradient>'
               '<linearGradient id="cl-q1" gradientUnits="userSpaceOnUse" x1="420" y1="400" x2="800" y2="0"><stop offset="0" stop-color="#3F52BC"/><stop offset=".5" stop-color="#4D6DC4"/><stop offset="1" stop-color="#5C8BCF"/></linearGradient>'
               '<linearGradient id="cl-q2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C3C6EC"/><stop offset=".25" stop-color="#9CA1DB"/><stop offset=".6" stop-color="#7B84D1"/><stop offset="1" stop-color="#3843B7"/></linearGradient>'
               '<linearGradient id="cl-q3" gradientUnits="userSpaceOnUse" x1="500" y1="600" x2="1000" y2="0"><stop offset="0" stop-color="#4F6FC6"/><stop offset=".5" stop-color="#5F90D1"/><stop offset="1" stop-color="#6EADD9"/></linearGradient>'
               '<linearGradient id="cl-ty" gradientUnits="userSpaceOnUse" x1="420" y1="150" x2="1000" y2="720"><stop offset="0" stop-color="#4157BD"/><stop offset=".45" stop-color="#4D6DC4"/><stop offset=".7" stop-color="#6193D0"/><stop offset="1" stop-color="#72B3DC"/></linearGradient>'
               '<linearGradient id="cl-tyd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A1866"/><stop offset="1" stop-color="#0D0D4A"/></linearGradient>'
               '</defs>')

# ---------------------------------------------------------------- الشرائح
S1 = ('<div class="bgsvg dark"></div>'
      '<svg class="bgsvg mir" viewBox="0 0 1280 720" aria-hidden="true">'
      '<path d="M-20 458H560Q690 458 740 370L940 -10H1010L736 516Q706 570 600 570H-20Z" fill="#161A5C" fill-opacity=".55"/>'
      '<path d="M-20 570H600Q706 570 736 516L985 60Q1045 -52 1105 45L1300 265V545L1110 330Q1060 256 1015 330L840 600Q790 680 700 680H-20Z" fill="url(#cl-a)"/>'
      '</svg>'
      '<div class="vl fd" style="top:0;inset-inline-start:36px;width:460px;height:170px"></div>'
      '<div class="vl fu" style="top:390px;inset-inline-start:716px;width:540px;height:330px"></div>'
      + T('h1', 'cv gt', 147, 72, 760, '§CV§')
      + '<div class="rule"></div>'
      + T('p', 'sub', 482, 72, 700, '§CVSUB§')
      + T('p', 'date', 606, 72, 600, '§DATE§')
      + logo(523, 936))

COLX = [0, 256, 512, 768, 1024]
TXT2 = [57, 283, 537, 790, 1047]
S2 = (''.join('<div class="col" style="inset-inline-start:%dpx"></div>' % x for x in COLX)
      + '<div class="abs" style="top:160px;inset-inline-end:0;width:210px;height:152px;background:#D3EAF6"></div>'
      + '<svg class="band mir" viewBox="0 0 1280 312" aria-hidden="true"><path d="M0 138H700C780 138 810 110 850 64C895 14 925 0 980 0H1280V190C1235 230 1215 260 1185 285C1165 303 1140 312 1100 312H0Z" fill="url(#cl-band)"/></svg>'
      + '<div class="vl" style="top:120px;inset-inline-start:716px;width:460px;height:192px;opacity:.55"></div>'
      + HEAD
      + T('h1', 'ttl2', 143, 58, 600, '§TOC§')
      + logo(72, 946)
      + ''.join(T('p', 'n', 365, x, 200, '0%d' % (i + 1)) + T('h2', 'h', 436, x, 190, '§TOCH§') + T('p', 'p', 548, x, 185, '§TOCT§')
                for i, x in enumerate(TXT2)))

S3 = ('<div class="bgsvg" style="background:radial-gradient(420px 360px at 1120px 210px,#232A78 0%,rgb(35 42 120 / 0) 100%),linear-gradient(165deg,#3843B7 0%,#333CA3 38%,#262D80 66%,#0A0C38 100%)"></div>'
      '<svg class="bgsvg mir" viewBox="0 0 1280 720" aria-hidden="true">'
      '<path d="M-20 200H580Q720 200 780 291L964 570Q1015 642 1090 589L1420 311" fill="none" stroke="url(#cl-b3)" stroke-width="110"/>'
      '<path d="M-20 90H600Q728 90 816 200L992 420Q1059 504 1123 430L1420 88" fill="none" stroke="url(#cl-a3)" stroke-width="110"/>'
      '</svg>'
      '<div class="vl fd" style="top:0;inset-inline-start:803px;width:420px;height:220px"></div>'
      + logo(62, 62)
      + T('p', 'big', 125, 945, 230, '01', ';text-align:center')
      + T('h1', 'cv gt', 313, 72, 700, '§TOPIC§')
      + T('p', 'wp', 536, 72, 560, '§HS§<br>§BS§'))

# -------- 4) الملخص التنفيذي
S4 = (HEAD + ttl('T4')
      + T('p', 'stm', 210, 38, 480, '§HS§<br>§BS§')
      + T('p', 'p20', 305, 38, 600, '§IDS§ §ST§')
      + '<div class="gcard"></div><div class="sep" style="inset-inline-start:237px"></div><div class="sep" style="inset-inline-start:468px"></div>'
      + ''.join(T('p', 'kh', 429, x, 200, '§HH§') + T('p', 'kv', 482, x, 200, v) + T('p', 'kt', 545, x, 180, '§IDT2§')
                for x, v in [(45, '§V17M§'), (272, '<bdi dir="ltr">500+</bdi>'), (497, '<bdi dir="ltr">300K+</bdi>')])
      + T('h2', 'hh', 212, 787, 440, '§HH§') + T('p', 'p', 247, 787, 440, '§IDT§ §ST§')
      + '<svg class="chart stk" data-src="chart-data" data-ytop="16" data-ybot="290" data-lab="313" width="460" height="330" viewBox="0 0 460 330" style="top:300px;inset-inline-start:780px" aria-hidden="true"></svg>')

# -------- 5) فرصة السوق
def mcell(x, ytop, v, pv):
    return (T('p', 'mh', ytop, x + 39, 300, '§HH§') + T('p', 'mv', ytop + 33, x + 39, 300, v) + T('p', 'p', ytop + 97, x + 39, 300, '§IDT§'))


def pill(x, y, v):
    return ('<div class="glow"%s></div><div class="pill gcard"%s><span class="yr">§YEAR§</span><span class="v">%s</span>%s</div>'
            % (st(y - 15, x - 24, 324), st(y, x, 286), v, ICON['goal']))


S5 = (HEAD + ttl('T5', 440)
      + T('p', 'stm', 276, 38, 440, '§HS§<br>§BS§')
      + T('p', 'p20', 371, 38, 400, '§IDS§<br>§ST§')
      + '<div class="gry"%s></div>' % st(90, 505, 710, 196)
      + '<div class="gry"%s></div><div class="gry"%s></div>' % (st(395, 505, 324, 171), st(395, 891, 324, 171))
      + pill(529, 300, '§V25M§') + pill(906, 300, '<bdi dir="ltr">700+</bdi>') + pill(529, 583, '§V45B§') + pill(906, 583, '<bdi dir="ltr">300+</bdi>')
      + mcell(505, 117, '§V17M§', 0) + mcell(889, 117, '<bdi dir="ltr">500+</bdi>', 0) + mcell(505, 410, '§V173B§', 0) + mcell(889, 410, '<bdi dir="ltr">45+</bdi>', 0))

# -------- 6) بيان المشكلة
X6 = [41, 345, 655, 959]
S6 = (HEAD + ttl('T6')
      + '<div class="nv"></div><div class="gcard"></div>'
      + T('p', 'bh', 222, 45, 600, '§MPS§<br>§BS§') + T('p', 'bt', 224, 699, 330, '§IDS§ §ST§')
      + '<div class="hr"></div>'
      + ''.join('<div class="mi"%s>%s</div>' % (st(353, x - 1, 23, 23), ICON['minus'])
                + T('p', 'ph', 390, x, 240, '§IHS§') + T('p', 'p', 486, x, 234, '§IDT§ §ST§')
                + bul(558, x, 'IDT', 280) + bul(608, x, 'ST', 280) for x in X6))

# -------- 7) الرؤية والرسالة
S7 = (HEAD + ttl('T7')
      + '<div class="vc"></div><div class="ic" style="position:absolute;top:216px;inset-inline-start:54px;width:48px;height:48px;color:#439DD1">%s</div>' % ICON['eye']
      + T('p', 'our', 278, 53, 260, '§OURV§', ';color:#439DD1')
      + T('p', 'p', 369, 53, 300, '§IDT§<br>§ST§') + bul(441, 53, 'IDT') + bul(491, 53, 'ST')
      + '<div class="mc"></div><div style="position:absolute;top:294px;inset-inline-start:454px;width:48px;height:48px;color:#3843B7">%s</div>' % ICON['target']
      + T('p', 'our', 357, 453, 260, '§OURM§', ';color:#160578')
      + T('p', 'p', 439, 453, 300, '§IDT§<br>§ST§') + bul(512, 453, 'IDT') + bul(561, 453, 'ST')
      + '<div class="val"></div>' + T('p', 'our', 135, 836, 300, '§OURVAL§', ';color:#fff')
      + ''.join(T('p', 'vn', y, 836, 70, n) + T('p', 'vh', y + 6, 915, 320, '§HH§') + T('p', 'vt', y + 44, 915, 320, '§IDS§<br>§ST§')
                for n, y in [('01', 202), ('02', 346), ('03', 508)]))

# -------- 8) الأهداف
X8 = [75, 377, 679, 980]
S8 = (HEAD + ttl('T8')
      + ''.join('<div class="box"%s></div>' % st(299, x + 20, 220) + '<div class="pn"%s>0%d</div>' % (st(281, x - 18), i + 1)
                + T('p', 'oh', 207, x, 165, '§HPU§')
                + T('p', 'p', 341, x, 225, '§IDT§ §ST§')
                + '<ul class="abs ul"%s><li>§ITH§</li><li>§ST§</li><li>§IDT§</li></ul>' % st(434, x - 8, 222)
                for i, x in enumerate(X8)))

# -------- 9) نموذج التشغيل
def chev(x, dark):
    g = 'cl-chn' if dark else 'cl-chs'
    c = '#3843B7' if dark else '#8FC9E6'
    k = '#160578' if dark else '#4299CF'
    shp = 'M0 2H{a}Q{b} 2 {c} 14L{d} 54Q{e} 65 {d} 76L{c} 116Q{b} 128 {a} 128H0Z'
    f = shp.format(a=212, b=228, c=240, d=274, e=283)
    o = 'M250 2Q262 2 272 14L306 54Q315 65 306 76L272 116Q262 128 250 128'
    return ('<svg class="chev mir"%s viewBox="0 0 320 130" aria-hidden="true"><path d="%s" fill="url(#%s)"/>'
            '<path d="M218 1.5H258Q270 1.5 280 13.5L314 53.5Q323 65 314 76.5L280 116.5Q270 128.5 258 128.5H218" fill="none" stroke="%s" stroke-width="1.5"/></svg>'
            % (st(199, x, 320), f, g, c)
            + T('p', 'chh', 237, x + 17, 170, '§HPU§', ';color:%s' % k))


X9 = [38, 344, 657, 963]
XT9 = [55, 360, 673, 979]
XL9 = [46, 359, 674, 978]
S9 = (HEAD + ttl('T9')
      + '<div class="strip"></div>'
      + ''.join(chev(x, i % 2 == 0) for i, x in enumerate(X9))
      + ''.join(T('p', 'p', 356, x, 225, '§IDT§ §ST§') for x in XT9)
      + ''.join('<ul class="abs ul"%s><li>§ITH§</li><li>§ST§</li><li>§IDTE§</li><li>§ST§</li></ul>' % st(441, x, 262) for x in XL9))

# -------- 10) الحوكمة
S10 = (HEAD + ttl('T10', 380)
       + '<svg class="tree mir" viewBox="0 0 1280 720" aria-hidden="true" fill="none" stroke="#3843B7" stroke-width="1.2">'
       '<path d="M682 227V285M682 227Q682 256 652 256H312Q282 256 282 286M682 227Q682 256 712 256H1053Q1083 256 1083 286"/>'
       '<path d="M682 368V420M682 480V500M682 561V581M1080 368V420M1080 480V500M1080 561V581"/></svg>'
       + '<div class="top">§HH§</div>'
       + ''.join('<div class="l2"%s>§HH§</div>' % st(285, x, 296) for x in [131, 532, 931])
       + ''.join('<div class="l3"%s>§HH§</div>' % st(y, x) for x in [532, 931] for y in [419, 500, 581])
       + T('p', 'stm', 424, 38, 330, '§HS§ §BS§')
       + T('p', 'p20', 546, 38, 360, '§IDS§<br>§ST§'))

# -------- 11) المنهجية
X11 = [133, 390, 646, 902]
S11 = (HEAD + ttl('T11')
       + '<svg class="bgsvg mir" viewBox="0 0 1280 720" aria-hidden="true">'
       '<path d="M136 287H92Q78 287 68 297L42 345Q36 360 42 375L68 423Q78 432 92 432H136Z" fill="url(#cl-sl)"/>'
       '<path d="M1140 287H1186Q1200 287 1210 297L1238 345Q1244 360 1238 375L1210 423Q1200 432 1186 432H1140Z" fill="url(#cl-sr)"/>'
       '<path d="M97 364V548Q97 588 137 588H1145Q1185 588 1185 548V364" fill="none" stroke="url(#cl-loop)" stroke-width="2"/>'
       '<path d="M90 374L97 362L104 374M1178 374L1185 362L1192 374" fill="none" stroke-width="1.8" stroke="#3843B7"/>'
       '</svg>'
       + ''.join('<div class="card%s"%s></div>' % ('' if i < 2 else ' b', st(232, x))
                 + T('p', 'mh', 271, x + 15, 215, '§HH§') + T('p', 'ms', 310, x + 15, 215, '§IDS2§')
                 + '<ul class="abs ul"%s><li>§ITH§</li><li>§ST§</li><li>§IDT§</li></ul>' % st(377, x + 9, 222)
                 for i, x in enumerate(X11))
       + '<p class="foot">§HH§</p>')

# -------- 12) المنظومة
def dot(cx, cy, c):
    return '<span class="dot"%s></span>' % st(cy - 15, cx - 15, extra='--c:%s' % c)


S12 = (HEAD + ttl('T12')
       + '<svg class="bgsvg" viewBox="0 0 1280 720" aria-hidden="true"><ellipse cx="640" cy="428" rx="549" ry="234" fill="url(#cl-e1)"/>'
       '<ellipse cx="640" cy="428" rx="426" ry="170" fill="url(#cl-e2)"/><ellipse cx="641" cy="431" rx="284" ry="101" fill="#fff"/></svg>'
       + '<p class="lb" style="top:214px;color:#160578">§HH§</p><p class="lb" style="top:285px;color:#fff">§HH§</p><p class="lb" style="top:365px;color:#4299CF">§HH§</p>'
       + ''.join(dot(x, y, c) for x, y, c in [(213, 280, '#77C0E0'), (967, 238, '#77C0E0'), (268, 598, '#77C0E0'), (1080, 563, '#77C0E0'),
                                                (282, 338, '#8C66F2'), (949, 310, '#8C66F2'), (226, 466, '#8C66F2'), (1017, 502, '#8C66F2'), (640, 592, '#8C66F2'),
                                                (425, 444, '#439DD1'), (710, 444, '#439DD1')])
       + T('p', 'p', 229, 77, 105, '§STA§') + T('p', 'p', 179, 1006, 105, '§STA§')
       + T('p', 'p', 581, 105, 105, '§STA§') + T('p', 'p', 588, 1104, 105, '§STA§')
       + T('p', 'ps w', 325, 320, 110, '§STA§') + T('p', 'ps w', 321, 860, 110, '§STA§')
       + T('p', 'ps w', 450, 261, 110, '§STA§') + T('p', 'ps w', 435, 949, 110, '§STA§')
       + T('p', 'ps', 619, 440, 400, '§ST§', ';text-align:center')
       + T('p', 'p', 443, 463, 112, '§STA§', ';font-size:18.5px') + T('p', 'p', 443, 748, 112, '§STA§', ';font-size:18.5px'))

# -------- 13) الموارد
X13 = [36, 344, 640, 948]
S13 = (HEAD + ttl('T13')
       + ''.join('<div class="tc"%s></div><div class="lc"%s></div>' % (st(185, x), st(330, x + 20))
                 + T('p', 'rn', 211, x + 18, 200, '0%d' % (i + 1)) + T('p', 'hh', 266, x + 18, 250, '§HH§')
                 + T('p', 'p', 353, x + 20, 225, '§IDS§ §ST§')
                 + '<ul class="abs ul"%s><li>§ITH§</li><li>§ST§</li><li>§IDTE§</li><li>§ST§</li></ul>' % st(452, x + 10, 262)
                 for i, x in enumerate(X13)))

# -------- 14) الميزانية
S14 = (HEAD + ttl('T14')
       + T('p', 'stm', 210, 38, 480, '§HS§<br>§BS§')
       + T('p', 'p20', 304, 38, 400, '§IDS§<br>§ST§')
       + T('p', 'in', 437, 35, 50, '01') + '<div class="vb" style="top:437px;inset-inline-start:81px"></div>' + T('p', 'p', 439, 105, 300, '§IDT§<br>§ST§')
       + T('p', 'in', 537, 35, 50, '02') + '<div class="vb" style="top:538px;inset-inline-start:81px"></div>' + T('p', 'p', 540, 105, 300, '§IDT§<br>§ST§')
       + '<svg class="chart donut mir" data-src="chart-data-2" width="520" height="520" viewBox="-260 -260 520 520" style="top:178px;inset-inline-start:435px" aria-hidden="true"></svg>'
       + '<p class="ctr">§V43M§</p>'
       + '<div class="pan"></div>'
       + ''.join(T('p', 'bv', y, 965, 260, v, ';color:%s' % c) + T('p', 'bh', y + 47, 965, 280, '§HH§') + T('p', 'p', y + 80, 965, 280, '§IDT§<br>§ST§')
                 for y, v, c in [(92, '§V17M§', '#77C0E0'), (293, '§V15M§', '#160578'), (492, '§V11M§', '#3843B7')]))

# -------- 15) المؤشرات
S15 = (HEAD + ttl('T15')
       + '<div class="bx"%s></div><div class="bx n"%s></div>' % (st(212, 30, 331), st(212, 380, 867))
       + T('p', 'hh', 243, 30, 331, '§HH§', ';text-align:center;color:#77C0E0')
       + T('p', 'num', 296, 30, 331, '<bdi dir="ltr">500+</bdi>', ';text-align:center;font-size:48px;line-height:58px;color:#77C0E0')
       + '<table class="abs tb"%s>%s</table>' % (st(397, 50, 288, extra='border-collapse:collapse'),
                                                ''.join('<tr><td><bdi dir="ltr">%s</bdi></td><td>§ITXT§</td></tr>' % v for v in ['15%', '25%', '20%', '15%', '25%']))
       + '<svg class="ring chart mir" data-src="chart-data-3" data-i="0" viewBox="0 0 150 150" style="top:243px;inset-inline-start:396px" aria-hidden="true"></svg>'
       + '<svg class="ring chart mir" data-src="chart-data-3" data-i="1" viewBox="0 0 150 150" style="top:459px;inset-inline-start:396px" aria-hidden="true"></svg>'
       + T('p', 'pct', 300, 396, 150, '§P67§') + T('p', 'pct', 516, 396, 150, '§P42§')
       + T('p', 'p', 284, 575, 165, '§IDT§ §ST§') + T('p', 'p', 500, 575, 165, '§IDT§ §ST§')
       + '<div class="abs" style="top:428px;inset-inline-start:398px;width:356px;height:1px;background:#C8C8C8"></div>'
       + T('h2', 'hh', 243, 787, 400, '§HH§')
       + '<svg class="chart stk" data-src="chart-data-4" data-ytop="16" data-ybot="222" data-lab="245" width="460" height="260" viewBox="0 0 460 260" style="top:305px;inset-inline-start:780px" aria-hidden="true"></svg>'
       + T('p', 'p', 586, 787, 440, '§IDT§ §ST§'))

# -------- 16) خارطة التنفيذ
PH = [('#77C0E0', '#DDEFF8', '#77C0E0'), ('#160578', '#C6C0FA', '#160578'), ('#3843B7', '#D7DAF2', '#160578')]
MX = [30, 166, 302, 439, 575, 711, 854, 991, 1127]
S16 = (HEAD + ttl('T16')
       + ''.join('<div class="m"%s><span>M%d</span></div>' % (st(330, x, extra='--c:%s;--t:%s;--k:%s' % PH[i // 3]), i + 1) for i, x in enumerate(MX))
       + ''.join('<div class="ph"%s>§PHASE§ %d</div>' % (st(402, x, w, extra='--c:%s' % PH[i][0]), i + 1) for i, (x, w) in enumerate([(30, 387), (439, 388), (854, 389)]))
       + ''.join('<div class="ln up"%s></div>' % st(190, x, h=120, extra='--c:%s' % c) + T('p', 'p', 181, x + 28, 190, '§IDT3§')
                 for x, c in [(166, '#77C0E0'), (439, '#160578'), (711, '#160578'), (994, '#3843B7')])
       + ''.join('<div class="ln dn"%s></div>' % st(478, x, h=120, extra='--c:%s' % c) + T('p', 'p', 525, x + 28, 190, '§IDT3§')
                 for x, c in [(30, '#77C0E0'), (302, '#77C0E0'), (575, '#160578'), (854, '#3843B7')])
       + '<div class="ln dn"%s></div>' % st(478, 1127, h=120, extra='--c:#3843B7')
       + T('p', 'p', 502, 1154, 124, '§IDT3§'))

# -------- 17) الخطوات التالية
def step(x, y):
    return ('<div class="g"%s></div><div class="b"%s></div>' % (st(y, x), st(y + 216, x + 1))
            + T('p', 'gs', y + 71, x + 41, 222, '§IDS§ §ST§')
            + '<div class="ck"%s>%s</div>' % (st(y + 250, x + 39), ICON['check'])
            + T('p', 'hh', y + 308, x + 39, 300, '§HH§') + T('p', 'p', y + 352, x + 39, 300, '§IDT§<br>§ST§'))


S17 = HEAD + ttl('T17') + step(36, 222) + step(434, 172) + step(832, 122)

# -------- 18) الأسئلة
S18 = ('<svg class="bgsvg mir" viewBox="0 0 1280 720" aria-hidden="true">'
       '<path d="M0 0H1200C1010 12 870 110 804 200L480 720H0Z" fill="url(#cl-q3)"/>'
       '<path d="M0 0H812L431 720H0Z" fill="url(#cl-q1)"/>'
       '<path d="M0 0H600L440 250L415 720H0Z" fill="#3843B7"/>'
       '<path d="M480 0H600L440 250L330 430L215 415Z" fill="url(#cl-q2)"/>'
       '<path d="M0 0H450L292 258Q228 330 164 258L0 62Z" fill="#fff"/>'
       '</svg>'
       + logo(55, 78)
       + T('p', 'qa', 290, 62, 420, '§QA§')
       + T('p', 'q', 473, 72, 460, '§QQ§')
       + T('p', 'wp', 541, 72, 345, '§IDT§ §ST§ §BS§', ';font-size:20px;line-height:25.5px')
       + ''.join(T('p', 'qn', y + 1, 872, 70, n) + T('p', 'qh', y - 7, 950, 280, '§HP§') + T('p', 'p', y + 28, 950, 280, '§IDT§<br>§ST§')
                 for n, y in [('01', 175), ('02', 360), ('03', 549)])
       + '<div class="sp"%s></div><div class="sp"%s></div>' % (st(306, 860), st(491, 860)))

# -------- 19) الشكر
S19 = ('<div class="bgsvg" style="background:linear-gradient(180deg,#150077 0%,#140179 30%,#100F51 100%)"></div>'
       '<svg class="bgsvg mir" viewBox="0 0 1280 720" aria-hidden="true">'
       '<path d="M380 0H500L820 520Q900 690 1290 724V740H560Z" fill="url(#cl-ty)"/>'
       '<path d="M0 0H420L600 360L580 720H0Z" fill="#3843B7"/>'
       '<path d="M0 0H110L0 120Z" fill="#3F4CBC" opacity=".6"/>'
       '<path d="M60 720L180 475Q228 410 276 475L450 720Z" fill="url(#cl-tyd)"/>'
       '<path d="M450 720L276 475Q330 520 500 720Z" fill="#14146A" opacity=".5"/>'
       '</svg>'
       '<div class="vl fu" style="top:470px;inset-inline-start:74px;width:460px;height:250px;opacity:.8"></div>'
       '<div class="vl fd" style="top:0;inset-inline-start:557px;width:240px;height:230px;opacity:.7"></div>'
       + T('h1', 'ty', 176, 36, 640, '<span style="color:#439DD1">§TY§</span><br><span style="color:#fff">§CWU§</span>')
       + T('p', 'wp', 363, 45, 520, '§IDT§ §ST§<br>§BS§', ';font-size:20px;line-height:25px')
       + logo(555, 88)
       + ''.join('<div class="ci"%s>%s</div>' % (st(y - 18, 852), ICON[ic]) + '<div class="sp"%s></div>' % st(y - 2, 905)
                 + T('p', 'lab', y + 34, lx, 280, '§%s§' % lab) + T('p', 'p', y + 68, lx, 300, '§IDT§', ';color:#fff')
                 for y, ic, lab, lx in [(110, 'mail', 'EMAIL', 911), (292, 'globe', 'WEB', 911), (468, 'phone', 'CONTACT', 904)]))

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19]

# ---------------------------------------------------------------- الرسوم
JSON_BLOCKS = {
    'chart-data': {
        'ar': {'max': 12, 'step': 3, 'categories': ['البند 1', 'البند 2', 'البند 3'],
               'series': [{'name': 'السلسلة 1', 'color': '#77C0E0', 'values': [4.3, 2.5, 3.5]},
                          {'name': 'السلسلة 2', 'color': '#439DD1', 'values': [2.4, 4.4, 1.8]},
                          {'name': 'السلسلة 3', 'color': '#160578', 'values': [2.0, 2.0, 3.0]}]},
        'en': {'max': 12, 'step': 3, 'categories': ['Item 1', 'Item 2', 'Item 3'],
               'series': [{'name': 'Series 1', 'color': '#77C0E0', 'values': [4.3, 2.5, 3.5]},
                          {'name': 'Series 2', 'color': '#439DD1', 'values': [2.4, 4.4, 1.8]},
                          {'name': 'Series 3', 'color': '#160578', 'values': [2.0, 2.0, 3.0]}]}},
    'chart-data-2': {
        'ar': {'unit': 'مليون دولار', 'segments': [{'name': 'البند 1', 'value': 17, 'color': '#77C0E0'}, {'name': 'البند 2', 'value': 15, 'color': '#160578'}, {'name': 'البند 3', 'value': 11, 'color': '#110F55'}]},
        'en': {'unit': '$M', 'segments': [{'name': 'Item 1', 'value': 17, 'color': '#77C0E0'}, {'name': 'Item 2', 'value': 15, 'color': '#160578'}, {'name': 'Item 3', 'value': 11, 'color': '#110F55'}]}},
    'chart-data-3': {'rings': [{'value': 67, 'color': '#439DD1'}, {'value': 42, 'color': '#3843B7'}]},
    'chart-data-4': {
        'ar': {'max': 12, 'step': 3, 'categories': ['البند 1', 'البند 2', 'البند 3'],
               'series': [{'name': 'السلسلة 1', 'color': '#77C0E0', 'values': [4.3, 2.5, 3.5]},
                          {'name': 'السلسلة 2', 'color': '#439DD1', 'values': [2.4, 4.4, 1.8]},
                          {'name': 'السلسلة 3', 'color': '#160578', 'values': [2.0, 2.0, 3.0]}]},
        'en': {'max': 12, 'step': 3, 'categories': ['Item 1', 'Item 2', 'Item 3'],
               'series': [{'name': 'Series 1', 'color': '#77C0E0', 'values': [4.3, 2.5, 3.5]},
                          {'name': 'Series 2', 'color': '#439DD1', 'values': [2.4, 4.4, 1.8]},
                          {'name': 'Series 3', 'color': '#160578', 'values': [2.0, 2.0, 3.0]}]}},
}

EXTRA_SCRIPT = """  // ----- الرسوم: أعمدة مكدّسة، حلقات الميزانية، حلقات النِّسب -----
  var NS = 'http://www.w3.org/2000/svg';
  function el(n, a, p) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function jd(id) { try { return JSON.parse(document.getElementById(id).textContent); } catch (e) { return null; } }
  // أعمدة مكدّسة بمحور واحد؛ الفئة الأولى في جهة البداية
  Array.prototype.forEach.call(document.querySelectorAll('svg.stk'), function (svg) {
    var d = jd(svg.getAttribute('data-src')); if (!d) return;
    var W = +svg.getAttribute('width'), y0 = +svg.getAttribute('data-ytop'), y1 = +svg.getAttribute('data-ybot'), yl = +svg.getAttribute('data-lab');
    var px0 = 42, px1 = W - 10, n = d.categories.length, bw = (px1 - px0) / n;
    function X(x) { return RTL ? W - x : x; }
    for (var t = 0; t <= d.max; t += d.step) {
      var y = y1 - (y1 - y0) * t / d.max;
      el('line', { x1: X(px0), x2: X(px1), y1: y, y2: y, stroke: '#D9D9D9', 'stroke-width': 1 }, svg);
      var tx = el('text', { x: X(18), y: y + 5, 'text-anchor': 'middle' }, svg); tx.textContent = t;
    }
    d.categories.forEach(function (c, i) {
      var cx = px0 + bw * (i + .5), acc = 0;
      d.series.forEach(function (s) {
        var v = +s.values[i] || 0, h = (y1 - y0) * v / d.max;
        el('rect', { x: X(cx) - 27, y: y1 - (y1 - y0) * acc / d.max - h, width: 54, height: h, fill: s.color }, svg);
        acc += v;
      });
      var lt = el('text', { x: X(cx), y: yl, 'text-anchor': 'middle' }, svg); lt.textContent = c;
    });
  });
  // حلقات الميزانية: ثلاث حلقات متحدة المركز؛ زاوية كل قوس تتناسب مع قيمته (الأكبر 200°)
  function arc(r0, r1, a0, a1) {
    var f = function (r, a) { a = (a - 90) * Math.PI / 180; return (r * Math.cos(a)).toFixed(1) + ' ' + (r * Math.sin(a)).toFixed(1); };
    var big = Math.abs(a1 - a0) > 180 ? 1 : 0, sw = a1 > a0 ? 1 : 0;
    return 'M' + f(r1, a0) + 'A' + r1 + ' ' + r1 + ' 0 ' + big + ' ' + sw + ' ' + f(r1, a1) + 'L' + f(r0, a1) + 'A' + r0 + ' ' + r0 + ' 0 ' + big + ' ' + (1 - sw) + ' ' + f(r0, a0) + 'Z';
  }
  Array.prototype.forEach.call(document.querySelectorAll('svg.donut'), function (svg) {
    var d = jd(svg.getAttribute('data-src')); if (!d) return;
    var geo = [[128, 162, 1, 1], [172, 247, 4, -1], [78, 117, 0, -1]];
    var mx = Math.max.apply(null, d.segments.map(function (s) { return +s.value || 0; })) || 1;
    d.segments.slice(0, 3).forEach(function (s, i) {
      var g = geo[i], sweep = 200 * (+s.value || 0) / mx;
      el('path', { d: arc(g[0], g[1], g[2], g[2] + g[3] * sweep), fill: s.color }, svg);
    });
  });
  // حلقات النسبة المئوية
  Array.prototype.forEach.call(document.querySelectorAll('svg.ring'), function (svg) {
    var d = jd(svg.getAttribute('data-src')); if (!d) return;
    var r = d.rings[+svg.getAttribute('data-i')] || { value: 0 }, R = 70, C = 2 * Math.PI * R;
    el('circle', { cx: 75, cy: 75, r: R, fill: 'none', stroke: '#BFBFBF', 'stroke-width': 3 }, svg);
    el('circle', { cx: 75, cy: 75, r: R, fill: 'none', stroke: r.color, 'stroke-width': 7, 'stroke-linecap': 'round',
      'stroke-dasharray': (C * r.value / 100).toFixed(1) + ' ' + C.toFixed(1), transform: 'rotate(-90 75 75)' }, svg);
  });"""

# ---------------------------------------------------------------- النصوص
EN = {
    'CO': 'YOUR COMPANY NAME HERE', 'LOGO': 'YOUR COMPANY<br>LOGO HERE',
    'PRE': '', 'POST': ' <span class="lt">SLIDE</span>',
    'CV': 'Corporate<br>Innovation Lab<br>Proposal', 'CVSUB': 'PRESENTATION TEMPLATE', 'DATE': 'INSERT DATE HERE',
    'TOC': 'Table of<br>Contents', 'TOCH': 'Heading Placeholder', 'TOCT': 'Insert your desired text here.',
    'TOPIC': 'Topic Title<br>Placeholer',
    'HS': 'Insert your heading statement here.', 'BS': 'A brief statement about your topic.',
    'IDS': 'Insert your desired statement here.', 'IDS2': 'Insert your desired statement here.',
    'IDT': 'Insert your desired text here.', 'IDT2': 'Insert your desired text here.', 'IDTE': 'Insert your desired text here.',
    'IDT3': 'Insert your desired text here. This is a sample text.',
    'ST': 'This is a sample text.', 'STA': 'This is a sample text.', 'ITH': 'Insert your text here.', 'ITXT': 'Insert text here',
    'HH': 'HEADING HERE', 'HPU': 'HEADING PLACEHOLDER', 'HP': 'Heading Placeholder',
    'V17M': '$17M', 'V25M': '$25M', 'V45B': '$45B', 'V173B': '$17.3B', 'V43M': '$43M', 'V15M': '$15M', 'V11M': '$11M',
    'P67': '67%', 'P42': '42%', 'YEAR': 'YEAR',
    'T4': 'Executive Summary', 'T5': 'Market Opportunity', 'T6': 'Problem Statement', 'T7': 'Vision &amp; Mission',
    'T8': 'Strategic Objectives', 'T9': 'Operating Model', 'T10': 'Governance Structure', 'T11': 'Our Methodology',
    'T12': 'Ecosystem &amp; Partnerships', 'T13': 'Resource Requirements', 'T14': 'Budget Allocation',
    'T15': 'KPI<span style="text-transform:none">s</span> &amp; Success Metrics', 'T16': 'Implementation Roadmap', 'T17': 'Our Next Steps',
    'MPS': 'Insert your main problem statement here.', 'IHS': 'Insert your heading statement&nbsp;&nbsp;here.',
    'OURV': 'OUR <b>VISION</b>', 'OURM': 'OUR <b>MISSION</b>', 'OURVAL': 'OUR <b>VALUES</b>',
    'PHASE': 'PHASE', 'QA': 'Q&amp;A', 'QQ': 'Do you have any questions?',
    'TY': 'Thank You', 'CWU': 'Connect With Us', 'EMAIL': 'EMAIL', 'WEB': 'WEBSITE', 'CONTACT': 'CONTACT',
}
AR = {
    'CO': 'اسم شركتك هنا', 'LOGO': 'شعار شركتك<br>هنا',
    'PRE': '<span class="lt">شريحة</span> ', 'POST': '',
    'CV': 'مقترح<br>مختبر الابتكار<br>المؤسسي', 'CVSUB': 'قالب عرض تقديمي', 'DATE': 'أدرج التاريخ هنا',
    'TOC': 'جدول<br>المحتويات', 'TOCH': 'عنوان نائب', 'TOCT': 'أدرج النص المطلوب هنا.',
    'TOPIC': 'عنوان<br>الموضوع النائب',
    'HS': 'أدرج العبارة الرئيسية هنا.', 'BS': 'عبارة موجزة عن موضوعك.',
    'IDS': 'أدرج العبارة المطلوبة هنا.', 'IDS2': 'أدرج العبارة المطلوبة هنا.',
    'IDT': 'أدرج النص المطلوب هنا.', 'IDT2': 'أدرج النص المطلوب هنا.', 'IDTE': 'أدرج النص المطلوب هنا.',
    'IDT3': 'أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'ST': 'هذا نص توضيحي.', 'STA': 'هذا نص توضيحي.', 'ITH': 'أدرج نصك هنا.', 'ITXT': 'أدرج النص هنا',
    'HH': 'عنوان هنا', 'HPU': 'عنوان نائب', 'HP': 'عنوان نائب',
    'V17M': '<bdi dir="ltr">$17M</bdi>', 'V25M': '<bdi dir="ltr">$25M</bdi>', 'V45B': '<bdi dir="ltr">$45B</bdi>',
    'V173B': '<bdi dir="ltr">$17.3B</bdi>', 'V43M': '<bdi dir="ltr">$43M</bdi>', 'V15M': '<bdi dir="ltr">$15M</bdi>', 'V11M': '<bdi dir="ltr">$11M</bdi>',
    'P67': '<bdi dir="ltr">67%</bdi>', 'P42': '<bdi dir="ltr">42%</bdi>', 'YEAR': 'السنة',
    'T4': 'الملخص التنفيذي', 'T5': 'فرصة السوق', 'T6': 'بيان المشكلة', 'T7': 'الرؤية والرسالة',
    'T8': 'الأهداف الاستراتيجية', 'T9': 'نموذج التشغيل', 'T10': 'هيكل الحوكمة', 'T11': 'منهجيتنا',
    'T12': 'المنظومة والشراكات', 'T13': 'متطلبات الموارد', 'T14': 'توزيع الميزانية',
    'T15': 'المؤشرات ومقاييس النجاح', 'T16': 'خارطة التنفيذ', 'T17': 'خطواتنا التالية',
    'MPS': 'أدرج بيان المشكلة الرئيسية هنا.', 'IHS': 'أدرج العبارة الرئيسية هنا.',
    'OURV': '<b>رؤيتنا</b>', 'OURM': '<b>رسالتنا</b>', 'OURVAL': '<b>قيمنا</b>',
    'PHASE': 'المرحلة', 'QA': 'أسئلة', 'QQ': 'هل لديكم أي أسئلة؟',
    'TY': 'شكرًا لكم', 'CWU': 'تواصلوا معنا', 'EMAIL': 'البريد الإلكتروني', 'WEB': 'الموقع الإلكتروني', 'CONTACT': 'الهاتف',
}
STR = {'ar': AR, 'en': EN}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🧪',
    'name': 'مقترح مختبر الابتكار المؤسسي', 'nameEn': 'Corporate Innovation Lab Proposal',
    'description': 'تسع عشرة شريحة لمقترح مختبر ابتكار: المشكلة والرؤية والأهداف والحوكمة والميزانية والمؤشرات وخارطة التنفيذ',
    'descriptionEn': '19 slides for an innovation lab proposal: problem, vision, objectives, governance, budget, KPIs and roadmap',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'فاصل قسم', 'titleEn': 'Section Divider'},
        {'title': 'الملخص التنفيذي (مؤشرات ورسم)', 'titleEn': 'Executive Summary (KPIs and chart)', 'needsData': True},
        {'title': 'فرصة السوق', 'titleEn': 'Market Opportunity', 'needsData': True},
        {'title': 'بيان المشكلة', 'titleEn': 'Problem Statement'},
        {'title': 'الرؤية والرسالة والقيم', 'titleEn': 'Vision, Mission and Values'},
        {'title': 'الأهداف الاستراتيجية', 'titleEn': 'Strategic Objectives'},
        {'title': 'نموذج التشغيل', 'titleEn': 'Operating Model'},
        {'title': 'هيكل الحوكمة', 'titleEn': 'Governance Structure'},
        {'title': 'منهجيتنا', 'titleEn': 'Our Methodology'},
        {'title': 'المنظومة والشراكات', 'titleEn': 'Ecosystem & Partnerships'},
        {'title': 'متطلبات الموارد', 'titleEn': 'Resource Requirements'},
        {'title': 'توزيع الميزانية (رسم)', 'titleEn': 'Budget Allocation (chart)', 'needsData': True},
        {'title': 'المؤشرات ومقاييس النجاح (رسم)', 'titleEn': 'KPIs & Success Metrics (chart)', 'needsData': True},
        {'title': 'خارطة التنفيذ', 'titleEn': 'Implementation Roadmap'},
        {'title': 'خطواتنا التالية', 'titleEn': 'Our Next Steps'},
        {'title': 'الأسئلة', 'titleEn': 'Q&A'},
        {'title': 'الشكر والتواصل', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والأشرطة المنحنية وغيّر النصوص والأرقام فقط؛ '
              'الرسم المكدّس في الملخص والمؤشرات من كتلتي chart-data وchart-data-4، وحلقات الميزانية من chart-data-2، وحلقتا النسبة من chart-data-3 '
              '(حدّث الأرقام الظاهرة بجوارها لتطابقها).'),
}
