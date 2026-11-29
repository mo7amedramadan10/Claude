# -*- coding: utf-8 -*-
# نموذج «استراتيجية الأعمال العالمية»: ثلاث عشرة شريحة بهوية كحلية وفيروزية: غلاف بصورة شخصية، نظرة عامة، مشهد السوق،
# الانتشار العالمي بخريطة، جدول أولويات، شرائح العملاء، التموضع التنافسي، دخول السوق، نموذج التشغيل، مبادرات النمو،
# خارطة التنفيذ، الأثر المالي برسم أعمدة أفقية، وشريحة شكر.
KEY = 'sl-global-business-strategy'
A = '/templates/freeform/%s/assets/' % KEY
TITLE = {'ar': 'استراتيجية الأعمال العالمية', 'en': 'Global Business Strategy'}
COMMENT = 'نموذج «استراتيجية الأعمال العالمية»: خلفيات كحلية (#051F50) وبيضاء، لمسات فيروزية (#22BFCC)، عناوين غامقة مع كلمة «Slide» خفيفة، شريط فيروزي قصير تحت كل عنوان، وصور فوتوغرافية مقصوصة من الأصل.'
VARS = '--ink: #08142F; --navy: #051F50; --accent: #22BFCC; --blue: #12418F; --sky: #1E9BD7; --sub: #1E4C9A; --gray: #7F7F7F; --txt: #595959; --dark: #262626; --pale: #C9D2E3; --bg: #FFFFFF;'

O = 'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
    'expand': '<path d="M3 8V3h5M16 3h5v5M21 16v5h-5M8 21H3v-5"/><path d="M3 3l6 6M21 3l-6 6M21 21l-6-6M3 21l6-6"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z"/>',
    'area': '<path d="M3 3v18h18"/><path d="M6 17l4-6 3 3 5-7v10H6z"/><path d="M6 12l4-4 3 2 5-5"/>',
    'building': '<path d="M3 21V6l9-3 9 3v15z"/><path d="M3 9h18M3 15h18M8 9v12M12 9v12M16 9v12"/>',
    'store': '<path d="M3 9l2-5h14l2 5"/><path d="M3 9c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3"/><path d="M4.5 12v9h15v-9M9.5 21v-5h5v5"/>',
    'users': '<circle cx="12" cy="8" r="3.2"/><circle cx="5.5" cy="10" r="2.2"/><circle cx="18.5" cy="10" r="2.2"/><path d="M6.5 19.5c0-3.2 2.4-5.5 5.5-5.5s5.5 2.3 5.5 5.5zM2 18.5c0-2.4 1.6-4 3.6-4M22 18.5c0-2.4-1.6-4-3.6-4"/>',
    'gearbadge': '<path d="M12 2.5l2.2 1.7 2.8-.3 1 2.6 2.6 1-.3 2.8 1.7 2.2-1.7 2.2.3 2.8-2.6 1-1 2.6-2.8-.3L12 21.5l-2.2-1.7-2.8.3-1-2.6-2.6-1 .3-2.8L2 12l1.7-2.2-.3-2.8 2.6-1 1-2.6 2.8.3z"/><circle cx="12" cy="12" r="4.2"/>',
    'shop': '<path d="M4 4h16v16H4z"/><path d="M4 9h16M4 9c0 1.4 1.1 2.5 2.7 2.5S9.4 10.4 9.4 9c0 1.4 1.1 2.5 2.6 2.5s2.6-1.1 2.6-2.5c0 1.4 1.1 2.5 2.7 2.5S20 10.4 20 9"/><path d="M9 20v-6h6v6"/>',
    'awning': '<path d="M3.5 4h17l1 5h-19z"/><path d="M7.5 4l-1 5M12 4v5M16.5 4l1 5"/><path d="M5 9v11h14V9"/><path d="M9.5 20v-5a2.5 2.5 0 0 1 5 0v5"/>',
    'voice': '<path d="M13 5.5c-3.4-1.2-7.2.6-8 4.2-.5 2.2.3 4 1.2 5.2.6.8.6 1.6.3 2.6l-.6 2h4.6c.6-1.6 1.6-2.2 2.9-2.3 1.5-.1 2-1 1.7-2.1l-.4-1.6 1.3-.7-.9-1.8c.7-2.3-.4-4.6-2.1-5.5z"/><path d="M17 9c.9 1 .9 3 0 4M19.5 7c1.8 2.3 1.8 5.7 0 8"/>',
    'tag': '<path d="M3 12.5V4a1 1 0 0 1 1-1h8.5l8.5 8.5-9.5 9.5z"/><circle cx="8" cy="8" r="1.6"/>',
    'hands': '<path d="M2.5 9.5l3.5-2 4 1.2 3-1.6 2.5.6 6 3.3"/><path d="M8.3 10.6l3.4-1.7c1.1-.5 2.1.6 1.4 1.6l-1.7 1.7 3.6 2.6c1 .8-.1 2.2-1.2 1.6l-3.1-2M2.5 14.5l3 .1 4.2 3.2c.9.6 2-.4 1.4-1.3"/><path d="M21.5 14l-3.6.6"/>',
    'triangle': '<path d="M12 3L2.5 20h19z"/><path d="M12 9.5l-4.6 8h9.2z"/>',
    'tie': '<path d="M10 3h4l-1 3 2 12-3 3-3-3 2-12z"/><path d="M10 6h4"/>',
    'flag': '<path d="M5 21V4"/><path d="M5 4h7l1 2h7v8h-7l-1-2H5"/><path d="M3 21h6M9 7v4M7 9h4"/>',
    'calendar': '<rect x="3.5" y="4.5" width="17" height="16" rx="2.5"/><path d="M3.5 9h17M8 3v3M16 3v3"/><path d="M8 12.5h.01M12 12.5h.01M16 12.5h.01M8 16h.01M12 16h.01M16 16h.01"/>',
    'pin': '<path d="M12 21s-6-5.6-6-10.5a6 6 0 0 1 12 0C18 15.4 12 21 12 21z"/><circle cx="12" cy="10.5" r="2.2"/><path d="M8 18.5c-2.6.4-4.5 1.1-4.5 1.8 0 1 3.8 1.7 8.5 1.7s8.5-.7 8.5-1.7c0-.7-1.9-1.4-4.5-1.8"/>',
}


def ic(name, w=1.6):
    return '<svg viewBox="0 0 24 24" %s aria-hidden="true">%s</svg>' % (O.replace('1.6', str(w)), ICONS[name])


# شعار عام محايد: مربع مستدير مائل بإطار سميك
LOGO = ('<svg viewBox="0 0 48 52" aria-hidden="true"><path d="M9 7C21 2 34 3 42 9c4 12 3 25-2 37-12 3-24 2-34-3C3 31 4 18 9 7z" '
        'fill="none" stroke="currentColor" stroke-width="7" stroke-linejoin="round"/></svg>')

STYLE = """  /* عناصر مشتركة */
  .bgnavy { position: absolute; inset: 0; background: var(--navy); }
  .sub { position: absolute; top: 55px; inset-inline-start: 83px; margin: 0; font-size: 20px; font-weight: 400; color: var(--sub); line-height: 1.2; white-space: nowrap; }
  .dk .sub { color: var(--accent); }
  .ttl { position: absolute; top: 86px; inset-inline-start: 82px; margin: 0; font-size: 54px; font-weight: 700; line-height: 64px; color: var(--ink); letter-spacing: -0.8px; white-space: nowrap; }
  .ttl .lt { font-weight: 300; }
  .dk .ttl { color: #fff; }
  .bar { position: absolute; top: 233px; inset-inline-start: 62px; width: 66px; height: 9px; background: var(--accent); }
  .lead { position: absolute; margin: 0; font-size: 18px; line-height: 25.5px; color: var(--gray); }
  .dk .lead { color: var(--pale); }
  .ph { position: absolute; object-fit: cover; display: block; }
  /* صور تمتد تحت كتل مجاورة: تُعكس في العربية حتى يبقى الجزء المغطّى تحت الكتلة نفسها */
  html[dir="rtl"] .ph.mir { transform: scaleX(-1); }
  .vl { position: absolute; width: 1px; }
  .circ { position: absolute; border-radius: 50%; display: grid; place-items: center; }
  .circ svg { width: 46%; height: 46%; }
  html[lang="ar"] .ttl, html[lang="ar"] .ttl .lt { letter-spacing: 0; }
  html[lang="ar"] .ttl .lt { font-weight: 400; }

  /* 1) الغلاف */
  .s1 .stripe { position: absolute; top: 0; inset-inline-start: 0; width: 82px; height: 146px; background: #1E3662; clip-path: polygon(0 0, 100% 0, 0 100%); }
  html[dir="rtl"] .s1 .stripe, html[dir="rtl"] .s13 .stripe { transform: scaleX(-1); }
  .s1 .hero { top: 0; inset-inline-end: 0; width: 480px; height: 720px; }
  html[dir="rtl"] .s1 .hero { transform: scaleX(-1); }
  .logo { position: absolute; display: flex; align-items: center; gap: 22px; color: var(--accent); }
  .logo svg { width: 44px; height: 48px; flex: none; }
  .s1 .logo { top: 58px; inset-inline-start: 98px; }
  .s1 .logo span { color: #fff; font-size: 13.5px; letter-spacing: 2.6px; line-height: 20px; }
  html[lang="ar"] .s1 .logo span { letter-spacing: 0; font-size: 15px; }
  .s1 .t1 { position: absolute; top: 226px; inset-inline-start: 90px; margin: 0; font-size: 72px; font-weight: 800; color: #fff; line-height: 82px; letter-spacing: -1px; white-space: nowrap; }
  .s1 .t2 { position: absolute; top: 300px; inset-inline-start: 88px; margin: 0; font-size: 106px; font-weight: 800; color: var(--accent); line-height: 124px; letter-spacing: -2px; white-space: nowrap; }
  .s1 .t3 { position: absolute; top: 446px; inset-inline-start: 92px; margin: 0; font-size: 34px; font-weight: 700; color: #fff; line-height: 44px; }
  html[lang="ar"] .s1 .t1, html[lang="ar"] .s1 .t2 { letter-spacing: 0; }
  .s1 .ft { position: absolute; top: 546px; width: 180px; text-align: center; color: #fff; }
  .s1 .ft .circ { position: static; margin: 0 auto 17px; width: 58px; height: 58px; border: 1px solid var(--accent); color: var(--accent); }
  .s1 .ft p { margin: 0; font-size: 20px; line-height: 25px; }
  .s1 .f1 { inset-inline-start: 67px; } .s1 .f2 { inset-inline-start: 290px; } .s1 .f3 { inset-inline-start: 513px; }
  .s1 .vl { top: 547px; height: 114px; background: rgb(255 255 255 / .18); }

  /* 2) النظرة العامة */
  .s2 .ph { top: 0; inset-inline-end: 0; width: 576px; height: 720px; }
  .s2 .bico { position: absolute; top: 335px; inset-inline-start: 72px; width: 56px; height: 56px; color: var(--accent); }
  .s2 h2 { position: absolute; top: 420px; inset-inline-start: 78px; margin: 0; font-size: 28.5px; font-weight: 700; line-height: 39px; color: #1D4596; width: 420px; }
  .s2 .lead { top: 508px; inset-inline-start: 78px; font-size: 17px; }
  .s2 .band { position: absolute; top: 582px; inset-inline-start: 0; width: 746px; height: 138px; background: linear-gradient(90deg, #02214F 0%, #0A2E6B 50%, #12428E 100%); }
  html[dir="rtl"] .s2 .band { background: linear-gradient(270deg, #02214F 0%, #0A2E6B 50%, #12428E 100%); }
  .s2 .bi { position: absolute; top: 626px; display: flex; gap: 20px; align-items: flex-start; color: #fff; }
  .s2 .bi svg { width: 32px; height: 32px; color: var(--accent); flex: none; margin-top: 2px; }
  .s2 .bi p { margin: 0; font-size: 20px; font-weight: 700; line-height: 25px; }
  .s2 .b1 { inset-inline-start: 64px; } .s2 .b2 { inset-inline-start: 293px; } .s2 .b3 { inset-inline-start: 522px; }
  .s2 .vl { top: 618px; height: 67px; background: rgb(255 255 255 / .22); }

  /* 3) مشهد السوق */
  .s3 .bgw, .s5 .bgw { position: absolute; inset: 0; background: linear-gradient(160deg, #F6F6F6 0%, #FFFFFF 45%, #FFFFFF 70%, #F7F7F7 100%); }
  .s3 .lead.r, .s5 .lead.r { top: 116px; inset-inline-start: 763px; width: 450px; }
  .s3 .cd { position: absolute; width: 384px; background: var(--navy); color: #fff; padding: 28px 35px 0; }
  .s3 .cd b { display: block; font-size: 34px; font-weight: 700; color: var(--accent); line-height: 40px; }
  .s3 .cd h3 { margin: 4px 0 0; font-size: 23px; font-weight: 700; line-height: 30px; }
  .s3 .cd p { position: absolute; bottom: 24px; margin: 0; font-size: 18px; line-height: 24px; color: var(--pale); }
  .s3 .c1 { top: 291px; inset-inline-start: 48px; height: 192px; }
  .s3 .c2 { top: 291px; inset-inline-start: 448px; height: 192px; }
  .s3 .c3 { top: 503px; inset-inline-start: 48px; height: 191px; }
  .s3 .c4 { top: 496px; inset-inline-start: 448px; height: 192px; }
  .s3 .big { position: absolute; top: 291px; inset-inline-start: 848px; width: 384px; height: 398px; background: var(--blue); color: #fff; padding: 25px 32px; }
  .s3 .big h3 { margin: 0; font-size: 24px; font-weight: 700; line-height: 32px; }
  .s3 .big b { display: block; margin-top: 6px; font-size: 82px; font-weight: 700; color: var(--accent); line-height: 92px; letter-spacing: -1px; }
  .s3 .big p { position: absolute; bottom: 26px; inset-inline-start: 32px; margin: 0; font-size: 18px; line-height: 25.5px; color: #DDE6F5; width: 330px; }

  /* 4) الانتشار العالمي */
  .s4 .map { top: 0; inset-inline-end: 0; width: 720px; height: 440px; }
  .s4 .lead { top: 278px; inset-inline-start: 83px; width: 450px; }
  .s4 .st { position: absolute; top: 466px; width: 330px; }
  .s4 .st b { display: block; font-size: 72px; font-weight: 700; color: var(--accent); line-height: 84px; letter-spacing: -1px; }
  .s4 .st h3 { margin: 12px 0 0; font-size: 23px; font-weight: 700; color: #fff; line-height: 30px; }
  .s4 .st p { margin: 8px 0 0; font-size: 19px; line-height: 26px; color: var(--pale); width: 260px; }
  .s4 .st1 { inset-inline-start: 83px; } .s4 .st2 { inset-inline-start: 505px; } .s4 .st3 { inset-inline-start: 927px; }
  .s4 .vl { top: 475px; height: 154px; background: rgb(255 255 255 / .2); }

  /* 5) أولويات السوق */
  .s5 table { position: absolute; top: 286px; inset-inline-start: 68px; width: 1143px; border-collapse: collapse; }
  .s5 th { height: 78px; background: var(--navy); color: #fff; font-size: 23px; font-weight: 700; text-align: start; padding: 0 0 0; padding-inline-start: 20px; }
  .s5 td { height: 71px; font-size: 18px; color: var(--gray); padding-inline-start: 20px; }
  .s5 tbody tr:nth-child(even) td { background: #E7EBF4; }
  .s5 td:first-child { color: var(--ink); font-weight: 700; }
  .s5 td.hi { color: #3B7BDE; font-weight: 700; } .s5 td.md { color: var(--accent); font-weight: 700; }
  .s5 col.c1 { width: 303px; } .s5 col.c2 { width: 301px; } .s5 col.c3 { width: 284px; }

  /* 6) شرائح العملاء */
  .s6 .lower { position: absolute; top: 310px; inset-inline-start: 0; width: 1280px; height: 410px; background: #F2F2F2; }
  .s6 .bar { top: 179px; }
  .s6 .sg { position: absolute; top: 218px; width: 384px; height: 452px; background: var(--navy); color: #fff; padding: 53px 30px 0 30px; }
  .s6 .sg .circ { position: static; width: 86px; height: 86px; background: var(--accent); color: var(--navy); margin-inline-start: 6px; }
  .s6 .sg .circ svg { width: 42%; height: 42%; }
  .s6 .sg h3 { margin: 50px 0 0; font-size: 30px; font-weight: 700; line-height: 39px; width: 250px; }
  .s6 .sg p { margin: 22px 0 0; font-size: 18px; line-height: 26px; color: var(--pale); width: 300px; }
  .s6 .sg i { position: absolute; bottom: 0; inset-inline-start: 0; width: 248px; height: 9px; background: var(--sky); }
  .s6 .g1 { inset-inline-start: 48px; } .s6 .g2 { inset-inline-start: 448px; } .s6 .g3 { inset-inline-start: 848px; }

  /* 7) التموضع التنافسي */
  .s7 .bgl { position: absolute; inset: 0; background: #F8F8F8; }
  .s7 .blk { position: absolute; top: 0; inset-inline-start: 0; width: 569px; height: 288px; background: var(--navy); }
  .s7 .ph { top: 0; inset-inline-end: 0; width: 711px; height: 461px; }
  .s7 h3 { margin: 0; font-size: 26px; font-weight: 700; color: var(--dark); line-height: 32px; }
  .s7 .adv { position: absolute; top: 366px; inset-inline-start: 90px; width: 360px; }
  .s7 ul { list-style: none; margin: 10px 0 0; padding: 0; }
  .s7 li { position: relative; padding-inline-start: 38px; font-size: 21px; line-height: 29px; color: var(--txt); margin-bottom: 16px; }
  .s7 li::before { content: "\\21D2"; position: absolute; inset-inline-start: 4px; top: -2px; color: var(--sub); font-size: 20px; }
  html[dir="rtl"] .s7 li::before { content: "\\21D0"; }
  .s7 .card { position: absolute; top: 358px; inset-inline-start: 711px; width: 476px; height: 306px; background: #fff; padding: 31px 41px 0; }
  .s7 .card .circ, .s10 .circ { position: static; width: 95px; height: 95px; background: var(--accent); color: var(--navy); }
  .s7 .card h3 { margin-top: 30px; }
  .s7 .card p, .s10 p.r2 { margin: 14px 0 0; font-size: 21px; line-height: 29px; color: var(--txt); }

  /* 8) دخول السوق */
  .s8 .ph { top: 0; inset-inline-start: 0; width: 682px; height: 720px; }
  .s8 .sub { inset-inline-start: 770px; }
  .s8 .ttl { inset-inline-start: 770px; }
  .s8 .bar { inset-inline-start: 750px; }
  .s8 .lead { top: 269px; inset-inline-start: 770px; width: 470px; }
  .s8 .blk { position: absolute; top: 330px; inset-inline-start: 394px; width: 886px; height: 390px; background: var(--navy); }
  .s8 .en { position: absolute; top: 390px; width: 210px; color: #fff; }
  .s8 .en .circ { position: static; width: 65px; height: 65px; background: #DCE6F7; color: var(--navy); }
  .s8 .en h3 { margin: 50px 0 0; padding-inline-start: 10px; font-size: 25px; font-weight: 700; line-height: 32px; }
  .s8 .en p { margin: 8px 0 0; padding-inline-start: 10px; font-size: 19px; line-height: 25.5px; color: var(--pale); width: 180px; }
  .s8 .e1 { inset-inline-start: 461px; } .s8 .e2 { inset-inline-start: 750px; } .s8 .e3 { inset-inline-start: 1029px; }
  .s8 .vl { top: 402px; height: 249px; background: rgb(255 255 255 / .2); }

  /* 9) نموذج التشغيل */
  .s9 .ttl, .s11 .ttl, .s12 .ttl { top: 86px; }
  .s9 .bar, .s12 .bar { top: 163px; inset-inline-start: 67px; }
  .s9 .lower { position: absolute; top: 414px; inset-inline-start: 0; width: 1280px; height: 306px; background: var(--navy); }
  .s9 .om { position: absolute; top: 215px; width: 330px; }
  .s9 .om .circ { top: 0; inset-inline-start: 0; width: 71px; height: 71px; background: var(--accent); color: var(--navy); }
  .s9 .om h3 { position: absolute; top: 3px; inset-inline-start: 97px; margin: 0; font-size: 26px; font-weight: 700; line-height: 32px; color: #1A1A1A; width: 230px; }
  .s9 .om p { position: absolute; top: 95px; inset-inline-start: 0; margin: 0; font-size: 18px; line-height: 26px; color: var(--gray); width: 290px; }
  .s9 .o1 { inset-inline-start: 83px; } .s9 .o2 { inset-inline-start: 512px; } .s9 .o3 { inset-inline-start: 941px; }
  .s9 .o3 p { width: 285px; }
  .s9 .arr { position: absolute; top: 231px; width: 50px; height: 38px; }
  .s9 .a1 { inset-inline-start: 421px; } .s9 .a2 { inset-inline-start: 850px; }
  html[dir="rtl"] .s9 .arr { transform: scaleX(-1); }
  .s9 .col { position: absolute; top: 470px; width: 260px; }
  .s9 .col b { display: block; font-size: 38px; font-weight: 700; color: var(--accent); line-height: 46px; }
  .s9 .col h3 { margin: 58px 0 0; font-size: 26px; font-weight: 700; color: #fff; line-height: 32px; white-space: nowrap; }
  .s9 .col p { margin: 6px 0 0; font-size: 18px; line-height: 26px; color: var(--pale); width: 200px; }
  html[lang="ar"] .s9 .col p { width: 230px; }
  .s9 .k1 { inset-inline-start: 83px; } .s9 .k2 { inset-inline-start: 386px; } .s9 .k3 { inset-inline-start: 689px; } .s9 .k4 { inset-inline-start: 992px; }
  .s9 .vl { top: 464px; height: 206px; background: rgb(255 255 255 / .2); }

  /* 10) مبادرات النمو */
  .s10 .blk { position: absolute; top: 0; inset-inline-start: 0; width: 516px; height: 720px; background: var(--navy); }
  .s10 .ph { top: 0; inset-inline-start: 516px; width: 347px; height: 720px; }
  .s10 .kp { position: absolute; top: 106px; inset-inline-start: 82px; margin: 0; font-size: 106px; font-weight: 700; color: var(--accent); line-height: 120px; letter-spacing: -3px; }
  .s10 .lead.l { top: 239px; inset-inline-start: 83px; width: 380px; color: var(--pale); }
  .s10 .sub { top: 446px; color: var(--accent); }
  .s10 .ttl { top: 477px; color: #fff; }
  .s10 .bar { top: 621px; }
  .s10 .r1 { position: absolute; top: 128px; inset-inline-start: 921px; width: 320px; }
  .s10 .r1 b { display: block; font-size: 36px; font-weight: 700; color: var(--accent); line-height: 44px; }
  .s10 .r1 p { margin: 4px 0 0; font-size: 18px; line-height: 26px; color: var(--gray); }
  .s10 .r2b { position: absolute; top: 333px; inset-inline-start: 911px; width: 320px; }
  .s10 .r2b h3 { margin: 30px 0 0 0; padding-inline-start: 4px; font-size: 26px; font-weight: 700; color: var(--dark); line-height: 32px; }
  .s10 .r2b p { margin: 6px 0 0; padding-inline-start: 4px; font-size: 18px; line-height: 26px; color: var(--gray); width: 310px; }

  /* 11) خارطة التنفيذ */
  .s11 .bar { top: 171px; }
  .s11 .rm { position: absolute; top: 235px; width: 230px; height: 400px; }
  .s11 .rm .vl { top: 0; inset-inline-start: 0; width: 1px; height: 298px; background: rgb(255 255 255 / .25); }
  .s11 .rm .num { position: absolute; top: 15px; inset-inline-start: 0; width: 220px; height: 180px; overflow: hidden; }
  .s11 .rm .num span { position: absolute; top: 0; inset-inline-start: -62px; font-size: 186px; font-weight: 300; line-height: 180px; color: var(--accent); letter-spacing: -6px; white-space: nowrap; }
  html[dir="rtl"] .s11 .rm .num span { inset-inline-start: 8px; letter-spacing: -2px; }
  .s11 .rm h3 { position: absolute; top: 234px; inset-inline-start: 10px; margin: 0; font-size: 26px; font-weight: 700; line-height: 32px; color: #fff; width: 225px; }
  .s11 .rm .ul { position: absolute; top: 312px; inset-inline-start: 11px; width: 37px; height: 4px; background: var(--sky); }
  .s11 .rm p { position: absolute; top: 343px; inset-inline-start: 10px; margin: 0; font-size: 18px; line-height: 26px; color: var(--pale); width: 220px; }
  .s11 .m1 { inset-inline-start: 72px; } .s11 .m2 { inset-inline-start: 373px; } .s11 .m3 { inset-inline-start: 675px; } .s11 .m4 { inset-inline-start: 976px; }

  /* 12) الأثر المالي */
  .s12 .bgl { position: absolute; top: 0; inset-inline-start: 0; width: 764px; height: 720px; background: #F8F8F8; }
  .s12 .chart { position: absolute; top: 230px; inset-inline-start: 70px; width: 640px; height: 440px; }
  .s12 .chart svg { width: 640px; height: 440px; font-family: var(--font); }
  .s12 .fi { position: absolute; inset-inline-start: 843px; width: 370px; }
  .s12 .fi b { display: block; font-size: 52px; font-weight: 700; line-height: 60px; color: var(--accent); }
  .s12 .fi b.bl { color: var(--blue); }
  .s12 .fi h3 { margin: 16px 0 0; font-size: 27px; font-weight: 700; line-height: 34px; color: var(--dark); }
  .s12 .fi p { margin: 10px 0 0; font-size: 18px; line-height: 26px; color: var(--txt); width: 360px; }
  .s12 .q1 { top: 88px; } .s12 .q2 { top: 330px; } .s12 .q3 { top: 581px; }
  .s12 .hr { position: absolute; inset-inline-start: 835px; width: 370px; height: 1px; background: #E0E0E0; }

  /* 13) الشكر */
  .s13 .stripe { position: absolute; top: 0; inset-inline-start: 0; width: 82px; height: 146px; background: #1E3662; clip-path: polygon(0 0, 100% 0, 0 100%); }
  .s13 .corner { position: absolute; bottom: 0; inset-inline-end: 0; width: 112px; height: 200px; background: linear-gradient(160deg, #2CC4D2 0%, #1B85AF 45%, #0C3273 100%); clip-path: polygon(100% 0, 100% 100%, 0 100%); }
  html[dir="rtl"] .s13 .corner { transform: scaleX(-1); }
  .s13 .logo { top: 135px; inset-inline-start: 616px; }
  .s13 h1 { position: absolute; top: 268px; inset-inline-start: 0; width: 1280px; margin: 0; text-align: center; font-size: 106px; font-weight: 800; line-height: 120px; color: #fff; letter-spacing: -3px; }
  html[lang="ar"] .s13 h1 { letter-spacing: 0; }
  .s13 .tg { position: absolute; top: 406px; inset-inline-start: 340px; width: 600px; margin: 0; text-align: center; font-size: 32px; line-height: 45px; color: var(--accent); }
  .s13 .ct { position: absolute; top: 570px; width: 240px; text-align: center; color: var(--pale); }
  .s13 .ct svg { width: 30px; height: 30px; color: var(--accent); }
  .s13 .ct p { margin: 18px 0 0; font-size: 20px; line-height: 26px; }
  .s13 .d1 { inset-inline-start: 302px; } .s13 .d2 { inset-inline-start: 736px; }"""

GLOBAL_DEFS = ('<defs><linearGradient id="arrg" x1="0" y1="0" x2="1" y2="0">'
               '<stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#8FA7D6"/><stop offset="1" stop-color="#1D4596"/>'
               '</linearGradient></defs>')

ARROW = '<svg class="arr %s" viewBox="0 0 50 38" aria-hidden="true"><path d="M0 11h30V0l20 19-20 19V27H0z" fill="url(#arrg)"/></svg>'


def head(sub, ttl, dark=False):
    return '<p class="sub">§%s§</p><h1 class="ttl">§%s§</h1><i class="bar"></i>' % (sub, ttl)


def vl(x, extra=''):
    return '<i class="vl" style="inset-inline-start:%dpx%s"></i>' % (x, extra)


S1 = ('<div class="bgnavy"></div><i class="stripe"></i>'
      '<img class="ph hero" src="%shero.jpg" alt="§ALT1§">' % A
      + '<div class="logo">%s<span>§LOGO1§<br>§LOGO2§</span></div>' % LOGO
      + '<h1 class="t1">§C1§</h1><h2 class="t2">§C2§</h2><p class="t3">§C3§</p>'
      + ''.join('<div class="ft f%d"><div class="circ">%s</div><p>§F%d§</p></div>' % (i, ic(n, 1.3), i) for i, n in ((1, 'expand'), (2, 'globe'), (3, 'area')))
      + vl(268) + vl(491))

S2 = ('<img class="ph mir" src="%soffice-team.jpg" alt="§ALT2§">' % A
      + head('SUB', 'T2')
      + '<div class="bico">%s</div>' % ic('building', 1.5)
      + '<h2>§H2§</h2><p class="lead">§P2§</p>'
      + '<div class="band"></div>'
      + ''.join('<div class="bi b%d">%s<p>§B%d§</p></div>' % (i, ic(n, 1.7), i) for i, n in ((1, 'store'), (2, 'users'), (3, 'gearbadge')))
      + vl(264, ';top:618px;height:67px') + vl(492, ';top:618px;height:67px'))


def card(n, cls):
    return '<div class="cd %s"><b>§N3_%d§</b><h3>§H3_%d§</h3><p>§P3_%d§</p></div>' % (cls, n, n, n)


S3 = ('<div class="bgw"></div>' + head('SUB', 'T3') + '<p class="lead r">§LEAD§</p>'
      + card(1, 'c1') + card(2, 'c2') + card(3, 'c3') + card(4, 'c4')
      + '<div class="big"><h3>§KMI§</h3><b>§KMV§</b><p>§KMP§</p></div>')

S4 = ('<div class="bgnavy"></div><img class="ph map" src="%sworld-map.jpg" alt="§ALT4§">' % A
      + '<div class="dk">' + head('SUB', 'T4') + '<p class="lead">§LEAD4§</p></div>'
      + ''.join('<div class="st st%d"><b>§N4_%d§</b><h3>§H4_%d§</h3><p>§P4_%d§</p></div>' % (i, i, i, i) for i in (1, 2, 3))
      + vl(406) + vl(828))

ROWS = [('R1', 'hi', 'V1'), ('R2', 'hi', 'V1'), ('R3', 'md', 'V2'), ('R4', 'hi', 'V3')]
S5 = ('<div class="bgw"></div>' + head('SUB', 'T5') + '<p class="lead r">§LEAD§</p>'
      + '<table><colgroup><col class="c1"><col class="c2"><col class="c3"><col></colgroup>'
      + '<thead><tr><th>§TH1§</th><th>§TH2§</th><th>§TH3§</th><th>§TH4§</th></tr></thead><tbody>'
      + ''.join('<tr><td>§%s§</td><td>§SMP§</td><td>§SMP§</td><td class="%s">§%s§</td></tr>' % (r, c, v) for r, c, v in ROWS)
      + '</tbody></table>')

S6 = ('<div class="lower"></div>' + head('SUB', 'T6')
      + ''.join('<div class="sg g%d"><div class="circ">%s</div><h3>§H6_%d§</h3><p>§P6§</p><i></i></div>' % (i, ic(n, 1.8), i)
                for i, n in ((1, 'users'), (2, 'shop'), (3, 'awning'))))

S7 = ('<div class="bgl"></div><div class="blk"></div><img class="ph mir" src="%srooftop.jpg" alt="§ALT7§">' % A
      + '<div class="dk">' + head('SUB', 'T7') + '</div>'
      + '<div class="adv"><h3>§AH§</h3><ul><li>§L1§</li><li>§L2§</li><li>§L3§</li><li>§L4§</li></ul></div>'
      + '<div class="card"><div class="circ">%s</div><h3>§PSH§</h3><p>§PSP§</p></div>' % ic('voice', 1.7))

S8 = ('<img class="ph mir" src="%smeeting.jpg" alt="§ALT8§">' % A + head('SUB', 'T8') + '<p class="lead">§LEAD8§</p>'
      + '<div class="blk"></div>'
      + ''.join('<div class="en e%d"><div class="circ">%s</div><h3>§H8_%d§</h3><p>§P8§</p></div>' % (i, ic(n, 1.7), i)
                for i, n in ((1, 'tag'), (2, 'hands'), (3, 'triangle')))
      + vl(695, ';top:402px;height:249px') + vl(974, ';top:402px;height:249px'))

S9 = ('<div class="lower"></div>' + head('SUB', 'T9')
      + ''.join('<div class="om o%d"><div class="circ">%s</div><h3>§H9_%d§</h3><p>§P9§</p></div>' % (i, ic(n, 1.7), i)
                for i, n in ((1, 'globe'), (2, 'tie'), (3, 'flag')))
      + ARROW % 'a1' + ARROW % 'a2'
      + ''.join('<div class="col k%d"><b>0%d</b><h3>§K9_%d§</h3><p>§Q9§</p></div>' % (i, i, i) for i in (1, 2, 3, 4))
      + vl(347) + vl(650) + vl(954))

S10 = ('<div class="blk"></div><img class="ph" src="%slaptop.jpg" alt="§ALT10§">' % A
       + '<p class="kp">§KP10§</p><p class="lead l">§LP10§</p>'
       + '<div class="dk">' + head('SUB', 'T10') + '</div>'
       + '<div class="r1"><b>§KR10§</b><p>§RP10§</p></div>'
       + '<div class="r2b"><div class="circ">%s</div><h3>§PSH§</h3><p>§RQ10§</p></div>' % ic('voice', 1.7))

S11 = ('<div class="bgnavy"></div><div class="dk">' + head('SUB', 'T11') + '</div>'
       + ''.join('<div class="rm m%d"><i class="vl"></i><div class="num"><span>0%d</span></div><h3>§H11_%d§</h3><i class="ul"></i><p>§P11§</p></div>' % (i, i, i)
                 for i in (1, 2, 3, 4)))

S12 = ('<div class="bgl"></div>' + head('SUB', 'T12')
       + '<div class="chart" id="fin-chart" role="img" aria-label="§ALT12§"></div>'
       + '<div class="fi q1"><b>§K12_1§</b><h3>§H12_1§</h3><p>§P12§</p></div><i class="hr" style="top:300px"></i>'
       + '<div class="fi q2"><b class="bl">§K12_2§</b><h3>§H12_2§</h3><p>§P12§</p></div><i class="hr" style="top:545px"></i>'
       + '<div class="fi q3"><p>§P12_3§</p></div>')

S13 = ('<div class="bgnavy"></div><i class="stripe"></i><i class="corner"></i>'
       + '<div class="logo">%s</div>' % LOGO
       + '<h1>§TY§</h1><p class="tg">§TG§</p>'
       + '<div class="ct d1">%s<p>§DT§</p></div><div class="ct d2">%s<p>§LC§</p></div>' % (ic('calendar', 1.5), ic('pin', 1.5)))

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]

AR_SMP = 'هذا نص توضيحي.'
STR = {
    'en': {
        'ALT1': 'Smiling businessman in a navy suit', 'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE',
        'C1': 'GLOBAL BUSINESS', 'C2': 'STRATEGY', 'C3': 'PRESENTATION TEMPLATE',
        'F1': 'STRATEGY<br>FOCUSED', 'F2': 'GLOBAL<br>PERSPECTIVE', 'F3': 'SUSTAINABLE<br>GROWTH',
        'SUB': 'Add sub-headline here',
        'ALT2': 'Team meeting around a table in a modern office',
        'T2': 'Global Strategy<br>Overview <span class="lt">Slide</span>',
        'H2': 'Building A Scalable<br>Global Growth Strategy.', 'P2': 'Placeholder text — replace as needed.',
        'B1': 'Market<br>Expansion', 'B2': 'Customer<br>Growth', 'B3': 'Operational<br>Excellence',
        'T3': 'Global Market<br>Landscape <span class="lt">Slide</span>',
        'LEAD': 'This is a sample text. Insert your desired text here. Add text here. This is a sample text. Add your text here. here. Add text here. This is a sample text.',
        'N3_1': '842.2M', 'H3_1': 'Economic Outlook', 'P3_1': 'Insert your desired text here.',
        'N3_2': '82.5B', 'H3_2': 'Customer Expectations', 'P3_2': 'Insert your desired text here.',
        'N3_3': '95,6%', 'H3_3': 'Technology Evolution', 'P3_3': 'Insert your desired text here.',
        'N3_4': '+12,6%', 'H3_4': 'Regulatory Environment', 'P3_4': 'Insert your desired text here.',
        'KMI': 'Key Market Insight', 'KMV': '$105T+',
        'KMP': 'Insert your desired text here.<br>Add text here. This is a sample text.<br>This is a sample text. Add text here.',
        'ALT4': 'World map with location pins',
        'T4': 'Current Global<br>Footprint',
        'LEAD4': 'This is a sample text. Insert your desired text<br>here. Add text here. This is a sample text. Add<br>your text here. Add text here. This is a sample text.',
        'N4_1': '175', 'H4_1': 'Countries Served', 'N4_2': '120+', 'H4_2': 'Strategic Partners', 'N4_3': '94%', 'H4_3': 'Customer Retention',
        'P4_1': 'Insert your desired<br>text here. Add text here.', 'P4_2': 'Insert your desired<br>text here. Add text here.', 'P4_3': 'Insert your desired<br>text here. Add text here.',
        'T5': 'Market<br>Prioritization <span class="lt">Slide</span>',
        'TH1': 'Evaluation Criteria', 'TH2': 'Key Considerations', 'TH3': 'Business Impact', 'TH4': 'Priority Focus',
        'R1': 'Market Size', 'R2': 'Growth Potential', 'R3': 'Competitive Landscape', 'R4': 'Strategic Fit',
        'SMP': 'This is a sample text.', 'V1': 'High', 'V2': 'Medium', 'V3': 'Very High',
        'T6': 'Target Customer Segments',
        'H6_1': 'Enterprise<br>Clients', 'H6_2': 'Mid-Market<br>Businesses', 'H6_3': 'Small<br>Businesses',
        'P6': 'Insert your desired text here. Add text here. This is a sample text.',
        'ALT7': 'Business people talking on a rooftop terrace',
        'T7': 'Competitive<br>Positioning',
        'AH': 'Competitive Advantages', 'L1': 'Add text here.', 'L2': 'This is a sample text. Add your desired text here.',
        'L3': 'Add your text here. Add your desired text here.', 'L4': 'Add your desired text here',
        'PSH': 'Positioning Statement', 'PSP': 'This is a sample text. Add your desired text here. This is a sample text.',
        'ALT8': 'Colleagues working with a tablet and phone at a meeting table',
        'T8': 'Market Entry<br>Strategy <span class="lt">Slide</span>', 'LEAD8': 'This is a sample text. Add your desired text here.',
        'H8_1': 'Direct<br>Sales', 'H8_2': 'Strategic<br>Partnership', 'H8_3': 'Joint<br>Venture',
        'P8': 'Insert your desired text here. Add your text here.',
        'T9': 'Global Operating Model <span class="lt">Slide</span>',
        'H9_1': 'Global<br>Headquarters', 'H9_2': 'Regional<br>Leadership', 'H9_3': 'Customer<br>Success',
        'P9': 'This is a sample text. Insert your desired text here. Add text here.',
        'K9_1': 'Governance', 'K9_2': 'Technology', 'K9_3': 'Supply Chain', 'K9_4': 'Decision Making',
        'Q9': 'Insert your desired<br>text here. Add text here.',
        'ALT10': 'Two colleagues reviewing work on a laptop',
        'KP10': '72,1%', 'LP10': 'This is a sample text. Insert desired text here. Add text here. This is a sample text.',
        'T10': 'Growth<br>Initiatives', 'KR10': '928,1M', 'RP10': 'Add text here. This is a sample<br>text. Insert your desired text here.',
        'RQ10': 'Add objective here. Add text here.<br>This is a sample text. Add objective<br>here. Add your desired text here.<br>Add your desired text here.',
        'T11': 'Implementation Roadmap <span class="lt">Slide</span>',
        'H11_1': 'Conduct Market Research', 'H11_2': 'Launch Regional Operations', 'H11_3': 'Expand Market Coverage', 'H11_4': 'Strength Market Leadership',
        'P11': 'Insert your desired your text here. Add text here.',
        'T12': 'Financial Impact <span class="lt">Slide</span>', 'ALT12': 'Horizontal bar chart of yearly figures from 2026 to 2030',
        'K12_1': '28%', 'H12_1': 'Revenue Growth', 'K12_2': '19%', 'H12_2': 'EBITDA Margin',
        'P12': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'P12_3': 'This is a sample text. Insert your desired text here. This is a sample text. This is a sample text. Insert your desired text here.',
        'TY': 'THANK YOU', 'TG': 'Together, we build sustainable<br>global growth &amp; lasting partnerships.',
        'DT': 'Add date here', 'LC': 'Add location here',
    },
    'ar': {
        'ALT1': 'رجل أعمال مبتسم ببدلة كحلية', 'LOGO1': 'شعار شركتك', 'LOGO2': 'هنا',
        'C1': 'استراتيجية الأعمال', 'C2': 'العالمية', 'C3': 'قالب عرض تقديمي',
        'F1': 'تركيز<br>استراتيجي', 'F2': 'منظور<br>عالمي', 'F3': 'نمو<br>مستدام',
        'SUB': 'أضف عنوانًا فرعيًا هنا',
        'ALT2': 'فريق يجتمع حول طاولة في مكتب حديث',
        'T2': 'نظرة عامة على<br>الاستراتيجية <span class="lt">العالمية</span>',
        'H2': 'بناء استراتيجية نمو<br>عالمية قابلة للتوسّع.', 'P2': 'نص نائب — استبدله بما يلزم.',
        'B1': 'التوسّع<br>في السوق', 'B2': 'نمو<br>العملاء', 'B3': 'التميّز<br>التشغيلي',
        'T3': 'مشهد السوق<br>العالمي',
        'LEAD': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. أضف نصك هنا. هنا. أضف نصًا هنا. هذا نص توضيحي.',
        'N3_1': '<bdi dir="ltr">842.2M</bdi>', 'H3_1': 'التوقعات الاقتصادية', 'P3_1': 'أضف النص المطلوب هنا.',
        'N3_2': '<bdi dir="ltr">82.5B</bdi>', 'H3_2': 'توقعات العملاء', 'P3_2': 'أضف النص المطلوب هنا.',
        'N3_3': '<bdi dir="ltr">95,6%</bdi>', 'H3_3': 'تطوّر التقنية', 'P3_3': 'أضف النص المطلوب هنا.',
        'N3_4': '<bdi dir="ltr">+12,6%</bdi>', 'H3_4': 'البيئة التنظيمية', 'P3_4': 'أضف النص المطلوب هنا.',
        'KMI': 'رؤية رئيسية للسوق', 'KMV': '<bdi dir="ltr">$105T+</bdi>',
        'KMP': 'أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. هذا نص توضيحي. أضف نصًا هنا.',
        'ALT4': 'خريطة العالم بعلامات المواقع',
        'T4': 'الانتشار العالمي<br>الحالي',
        'LEAD4': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي. أضف نصك هنا. أضف نصًا هنا. هذا نص توضيحي.',
        'N4_1': '<bdi dir="ltr">175</bdi>', 'H4_1': 'دولة نخدمها', 'N4_2': '<bdi dir="ltr">120+</bdi>', 'H4_2': 'شريك استراتيجي', 'N4_3': '<bdi dir="ltr">94%</bdi>', 'H4_3': 'الاحتفاظ بالعملاء',
        'P4_1': 'أضف النص المطلوب هنا. أضف نصًا هنا.', 'P4_2': 'أضف النص المطلوب هنا. أضف نصًا هنا.', 'P4_3': 'أضف النص المطلوب هنا. أضف نصًا هنا.',
        'T5': 'أولويات<br>الأسواق',
        'TH1': 'معيار التقييم', 'TH2': 'الاعتبارات الرئيسية', 'TH3': 'الأثر على الأعمال', 'TH4': 'درجة الأولوية',
        'R1': 'حجم السوق', 'R2': 'إمكانات النمو', 'R3': 'المشهد التنافسي', 'R4': 'الملاءمة الاستراتيجية',
        'SMP': AR_SMP, 'V1': 'مرتفعة', 'V2': 'متوسطة', 'V3': 'مرتفعة جدًا',
        'T6': 'شرائح العملاء المستهدفة',
        'H6_1': 'عملاء<br>المؤسسات', 'H6_2': 'الشركات<br>المتوسطة', 'H6_3': 'الشركات<br>الصغيرة',
        'P6': 'أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي.',
        'ALT7': 'رجال أعمال يتحدثون على سطح مبنى',
        'T7': 'التموضع<br>التنافسي',
        'AH': 'المزايا التنافسية', 'L1': 'أضف نصًا هنا.', 'L2': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'L3': 'أضف نصك هنا. أضف النص المطلوب هنا.', 'L4': 'أضف النص المطلوب هنا',
        'PSH': 'بيان التموضع', 'PSP': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'ALT8': 'زملاء يعملون بجهاز لوحي وهاتف على طاولة اجتماع',
        'T8': 'استراتيجية<br>دخول <span class="lt">السوق</span>', 'LEAD8': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'H8_1': 'البيع<br>المباشر', 'H8_2': 'الشراكة<br>الاستراتيجية', 'H8_3': 'المشروع<br>المشترك',
        'P8': 'أضف النص المطلوب هنا. أضف نصك هنا.',
        'T9': 'نموذج التشغيل <span class="lt">العالمي</span>',
        'H9_1': 'المقر<br>الرئيسي العالمي', 'H9_2': 'القيادة<br>الإقليمية', 'H9_3': 'نجاح<br>العملاء',
        'P9': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا.',
        'K9_1': 'الحوكمة', 'K9_2': 'التقنية', 'K9_3': 'سلسلة الإمداد', 'K9_4': 'صنع القرار',
        'Q9': 'أضف النص المطلوب هنا. أضف نصًا هنا.',
        'ALT10': 'زميلان يراجعان العمل على حاسوب محمول',
        'KP10': '<bdi dir="ltr">72,1%</bdi>', 'LP10': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصًا هنا. هذا نص توضيحي.',
        'T10': 'مبادرات<br>النمو', 'KR10': '<bdi dir="ltr">928,1M</bdi>', 'RP10': 'أضف نصًا هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'RQ10': 'أضف الهدف هنا. أضف نصًا هنا. هذا نص توضيحي. أضف الهدف هنا. أضف النص المطلوب هنا. أضف النص المطلوب هنا.',
        'T11': 'خارطة طريق <span class="lt">التنفيذ</span>',
        'H11_1': 'إجراء أبحاث السوق', 'H11_2': 'إطلاق العمليات الإقليمية', 'H11_3': 'توسيع التغطية السوقية', 'H11_4': 'تعزيز الريادة في السوق',
        'P11': 'أضف النص المطلوب هنا. أضف نصًا هنا.',
        'T12': 'الأثر <span class="lt">المالي</span>', 'ALT12': 'رسم أعمدة أفقية للأرقام السنوية من 2026 إلى 2030',
        'K12_1': '<bdi dir="ltr">28%</bdi>', 'H12_1': 'نمو الإيرادات', 'K12_2': '<bdi dir="ltr">19%</bdi>', 'H12_2': 'هامش الأرباح التشغيلية',
        'P12': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'P12_3': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'TY': 'شكرًا لكم', 'TG': 'معًا نبني نموًا عالميًا مستدامًا<br>وشراكات دائمة.',
        'DT': 'أضف التاريخ هنا', 'LC': 'أضف الموقع هنا',
    },
}

JSON_BLOCKS = {'chart-data': {
    'ar': {'categories': ['2030', '2029', '2028', '2027', '2026'], 'max': 80, 'step': 10, 'prefix': '$', 'suffix': 'M',
           'series': [{'name': 'السلسلة الأولى', 'color': '#12418F', 'values': [37, 21, 16, 12, 9]},
                      {'name': 'السلسلة الثانية', 'color': '#24C2CD', 'values': [68, 42, 32, 18, 12]}]},
    'en': {'categories': ['2030', '2029', '2028', '2027', '2026'], 'max': 80, 'step': 10, 'prefix': '$', 'suffix': 'M',
           'series': [{'name': 'Series 1', 'color': '#12418F', 'values': [37, 21, 16, 12, 9]},
                      {'name': 'Series 2', 'color': '#24C2CD', 'values': [68, 42, 32, 18, 12]}]},
}}

EXTRA_SCRIPT = """  // رسم الأعمدة الأفقية المجمّعة للأثر المالي من كتلة chart-data؛ في العربية تمتد الأعمدة من اليمين
  function drawFinChart() {
    var host = document.getElementById('fin-chart'), el = document.getElementById('chart-data');
    if (!host || !el) return;
    var d = JSON.parse(el.textContent), W = 640, H = 440, NS = 'http://www.w3.org/2000/svg';
    var X0 = 63, X1 = 613, Y0 = 11, Y1 = 390, n = d.categories.length, gh = (Y1 - Y0) / n, bh = 36.5;
    function px(v) { var x = X0 + (X1 - X0) * v / d.max; return RTL ? W - x : x; }
    function mk(t, a) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); return e; }
    var svg = mk('svg', { viewBox: '0 0 ' + W + ' ' + H, 'aria-hidden': 'true' });
    for (var g = 0; g <= d.max; g += d.step) {
      var gx = px(g);
      if (g > 0) svg.appendChild(mk('line', { x1: gx, x2: gx, y1: Y0, y2: Y1, stroke: '#D9D9D9', 'stroke-width': 1 }));
      var t = mk('text', { x: gx, y: 420, 'text-anchor': 'middle', 'font-size': 15, fill: '#595959' }); t.textContent = g; svg.appendChild(t);
    }
    svg.appendChild(mk('line', { x1: px(0), x2: px(0), y1: Y0, y2: Y1, stroke: '#BFBFBF', 'stroke-width': 1 }));
    d.categories.forEach(function (c, i) {
      var gy = Y0 + i * gh + 2;
      var lt = mk('text', { x: RTL ? W - 30 : 30, y: gy + bh + 5, 'text-anchor': 'middle', 'font-size': 15, fill: '#595959' }); lt.textContent = c; svg.appendChild(lt);
      d.series.forEach(function (s, k) {
        var v = s.values[i], y = gy + k * bh, a = px(0), b = px(v);
        svg.appendChild(mk('rect', { x: Math.min(a, b), y: y, width: Math.abs(b - a), height: bh, fill: s.color }));
        var vt = mk('text', { x: RTL ? b + 7 : b - 7, y: y + bh / 2 + 6.5, 'text-anchor': RTL ? 'start' : 'end', 'font-size': 18, 'font-weight': 700, fill: '#fff', direction: 'ltr' });
        vt.textContent = d.prefix + v + d.suffix; svg.appendChild(vt);
      });
    });
    host.appendChild(svg);
  }
  drawFinChart();"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🌍',
    'name': 'استراتيجية الأعمال العالمية', 'nameEn': 'Global Business Strategy',
    'description': '13 شريحة بهوية كحلية: نظرة عامة، السوق، الانتشار، الأولويات، العملاء، التموضع، التنفيذ والأثر المالي',
    'descriptionEn': '13 navy slides: overview, market, footprint, priorities, segments, positioning, roadmap and financial impact',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'نظرة عامة على الاستراتيجية', 'titleEn': 'Global Strategy Overview'},
        {'title': 'مشهد السوق العالمي', 'titleEn': 'Global Market Landscape', 'needsData': True},
        {'title': 'الانتشار العالمي الحالي', 'titleEn': 'Current Global Footprint', 'needsData': True},
        {'title': 'أولويات الأسواق', 'titleEn': 'Market Prioritization'},
        {'title': 'شرائح العملاء المستهدفة', 'titleEn': 'Target Customer Segments'},
        {'title': 'التموضع التنافسي', 'titleEn': 'Competitive Positioning'},
        {'title': 'استراتيجية دخول السوق', 'titleEn': 'Market Entry Strategy'},
        {'title': 'نموذج التشغيل العالمي', 'titleEn': 'Global Operating Model'},
        {'title': 'مبادرات النمو', 'titleEn': 'Growth Initiatives', 'needsData': True},
        {'title': 'خارطة طريق التنفيذ', 'titleEn': 'Implementation Roadmap'},
        {'title': 'الأثر المالي', 'titleEn': 'Financial Impact', 'needsData': True},
        {'title': 'شكرًا لكم', 'titleEn': 'Thank You'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور وغيّر النصوص والأرقام فقط؛ رسم الأثر المالي يُرسم من كتلة chart-data (الفئات والسلسلتان وقيمهما).',
}
