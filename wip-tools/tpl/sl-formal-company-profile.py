# -*- coding: utf-8 -*-
# نموذج «ملف تعريفي رسمي للشركة»: ثلاث عشرة شريحة بلون أخضر مزرق (تيل) وصور معمارية بالأبيض والأسود:
# غلافان (فاتح وداكن)، من نحن، نمو الإيرادات، أفكارنا، الرئيس التنفيذي، الفريق، الاستراتيجية، سوات، معرض المشاريع،
# المعرض المصوّر، التواصل، والختام. التذييل ورقم الصفحة مشتركان بين شرائح المحتوى.
KEY = 'sl-formal-company-profile'
TITLE = {'ar': 'ملف تعريفي رسمي للشركة', 'en': 'Formal Company Profile'}
COMMENT = 'نموذج «ملف تعريفي رسمي للشركة»: خلفية بيضاء أو تيل (#3B9792) مع كتل مربعة بالتيل الداكن (#2C716E) والفاتح (#D4EEED)، شبكات نقاط زخرفية، وصور معمارية رمادية؛ العناوين بخط عريض بلون التيل، والنص الرمادي الداكن، وتذييل «Formal Company Profile» ورقم صفحة فوق مربع فاتح.'
VARS = '--ink: #262626; --ink-2: #333333; --accent: #3B9792; --teal: #3B9792; --teal-d: #2C716E; --teal-l: #D4EEED; --teal-m: #A9DDD9; --gray: #F2F2F2; --muted: #8A8A8A; --bg: #FFFFFF;'

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}


def tp(cap, s, lh):
    """أعلى صندوق السطر حتى يقع أعلى الحروف الكبيرة عند cap (مقاييس Open Sans)."""
    return round(cap - lh / 2 + 0.326 * s, 1)


def box(x, y, w, h):
    return 'top:%spx; inset-inline-start:%spx; width:%spx; height:%spx;' % (y, x, w, h)


A = '/templates/freeform/sl-formal-company-profile/assets/'

STYLE = """  .frame > * { position: absolute; margin: 0; }
  .blk { background: var(--teal); } .blk.d { background: var(--teal-d); } .blk.l { background: var(--teal-l); } .blk.g { background: var(--gray); }
  .ph { object-fit: cover; display: block; }
  /* النصوص المشتركة */
  .h { font-weight: 700; color: var(--teal); letter-spacing: -0.6px; }
  html[lang="ar"] .h { font-weight: 800; letter-spacing: 0; }
  .bd { font-size: 17.5px; line-height: 24.7px; color: var(--ink-2); }
  html[lang="ar"] .bd { font-size: 18px; }
  .bd p { margin: 0; } .bd p + p { margin-top: 24.7px; }
  .wt { color: #fff; }
  /* التذييل ورقم الصفحة */
  .ft { top: %(ft)spx; inset-inline-start: 64px; font-size: 18px; line-height: 24px; color: var(--muted); white-space: nowrap; }
  .ft b { font-weight: 700; }
  .pgb { top: 655px; inset-inline-start: 1207px; width: 23px; height: 37px; background: var(--teal-m); }
  .pg { top: %(pg)spx; inset-inline-end: 63px; font-size: 36px; line-height: 40px; font-weight: 700; color: var(--teal); letter-spacing: -1px; }
  /* الشعار */
  .logo { display: flex; align-items: center; gap: 14px; }
  .logo svg { width: 54px; height: 58px; flex: none; }
  .logo span { font-size: 14px; line-height: 19px; letter-spacing: 1.9px; color: var(--teal); }
  html[lang="ar"] .logo span { letter-spacing: 0; font-size: 15px; }
  .lg-a { fill: var(--teal); } .lg-b { fill: var(--teal-d); }
  /* شبكات النقاط */
  .dots { display: grid; gap: 28px; }
  .dots i { width: 6px; height: 6px; border-radius: 50%%; background: var(--teal); }
  .dots.w i { background: #fff; }
  /* علامة الاقتباس (شكل غير متماثل يُعكس في العربية) */
  .qm { width: 49px; height: 38px; color: #fff; }
  html[dir="rtl"] .qm { transform: scaleX(-1); }

  /* 1–2 الغلاف */
  .cv-logo { top: 45px; inset-inline-start: 30px; }
  .cv-d1 { top: 76px; inset-inline-start: 869px; grid-template-columns: repeat(4, 6px); }
  .cv-d2 { top: 571px; inset-inline-start: 23px; grid-template-columns: repeat(3, 6px); }
  .cv-blk { %(cvblk)s }
  .cv-ph { %(cvph)s }
  .cv-ttl { top: %(cvt)spx; inset-inline-start: 104px; font-size: 82px; line-height: 87px; letter-spacing: -1.5px; white-space: nowrap; }
  .cv-ttl span { display: block; }
  .cv-ttl .t1 { font-weight: 400; color: #404040; }
  .cv-ttl .t2 { font-weight: 700; color: var(--teal); letter-spacing: -3px; }
  html[lang="ar"] .cv-ttl { font-size: 76px; letter-spacing: 0; }
  html[lang="ar"] .cv-ttl .t2 { font-weight: 800; letter-spacing: 0; }
  .cv-sub { top: %(cvs)spx; inset-inline-start: 106px; font-size: 19.5px; line-height: 26px; color: #424242; letter-spacing: -0.8px; }
  html[lang="ar"] .cv-sub { letter-spacing: 0; font-size: 22px; }
  .s2 { background: var(--teal); }
  .s2 .cv-blk { background: var(--teal-d); }
  .s2 .cv-ttl .t1 { color: #3C4544; } .s2 .cv-ttl .t2, .s2 .cv-sub, .s2 .logo span { color: #fff; }
  .s2 .lg-a { fill: #fff; }

  /* 3 من نحن */
  .s3 .ph1 { %(s3ph)s }
  .s3 .sq { %(s3sq)s }
  .s3 .ttl { top: %(s3t)spx; inset-inline-start: 62px; font-size: 80px; line-height: 87px; width: 460px; text-transform: none; }
  .s3 .p1 { top: %(s3p)spx; inset-inline-start: 64px; width: 462px; }
  .s3 .bar { %(s3bar)s }
  .s3 .p2 { top: %(s3p)spx; inset-inline-start: 658px; width: 556px; }

  /* 4 نمو الإيرادات */
  .s4 .k { top: %(s4k)spx; font-size: 67px; line-height: 70px; font-weight: 700; color: #fff; letter-spacing: -1.5px; }
  .s4 .k1 { inset-inline-start: 62px; } .s4 .k2 { inset-inline-start: 387px; }
  .s4 .kl { top: %(s4l)spx; font-size: 25px; line-height: 32px; font-weight: 700; color: #fff; letter-spacing: -0.4px; }
  .s4 .kl1 { inset-inline-start: 64px; } .s4 .kl2 { inset-inline-start: 389px; }
  .s4 .p1 { top: %(s4p)spx; inset-inline-start: 64px; width: 600px; }
  .s4 .ttl { top: %(s4t)spx; inset-inline-start: 790px; font-size: 46px; line-height: 51.5px; width: 300px; }
  .s4 .p2 { top: %(s4p2)spx; inset-inline-start: 790px; width: 382px; }

  /* عنوان جانبي ونص للشرائح 5–8 */
  :is(.s5,.s6,.s7,.s8) .ttl { top: %(st)spx; inset-inline-start: 63px; font-size: 46px; line-height: 52px; width: 330px; }
  :is(.s5,.s6,.s7,.s8) .lead { inset-inline-start: 64px; }

  /* 5 أفكارنا */
  .s5 .ttl, .s8 .ttl { width: 240px; }
  html[lang="ar"] :is(.s6,.s7) .ttl { width: 440px; }
  .s5 .lead { top: %(s5p)spx; width: 275px; }
  .s5 .qb { top: 135px; inset-inline-start: 641px; width: 240px; height: 423px; }
  .s5 .qm { top: 183px; inset-inline-start: 675px; }
  .s5 .qt { top: %(s5q)spx; inset-inline-start: 675px; width: 170px; }
  .s5 .ph-h { top: %(s5h)spx; inset-inline-start: 932px; font-size: 31px; line-height: 40px; font-weight: 700; color: var(--ink); letter-spacing: -0.5px; }
  .s5 .p2 { top: %(s5p2)spx; inset-inline-start: 932px; width: 285px; }

  /* 6 الرئيس التنفيذي */
  .s6 .lead, .s7 .lead { top: %(s6p)spx; width: 382px; }
  .s6 .ceo { %(ceo)s }
  html[dir="rtl"] .s6 .ceo { transform: scaleX(-1); }
  .s6 .qb { top: 67px; inset-inline-start: 545px; width: 311px; height: 181px; }
  .s6 .qm { top: 99px; inset-inline-start: 579px; }
  .s6 .qt { top: %(s6q)spx; inset-inline-start: 579px; width: 240px; }
  .s6 .nb { top: 483px; inset-inline-start: 746px; width: 260px; height: 53px; }
  .s6 .nm { top: %(s6n)spx; inset-inline-start: 761px; font-size: 26px; line-height: 30px; font-weight: 700; color: #fff; letter-spacing: -0.3px; }

  /* 7 الفريق */
  .s7 .tm { top: 80px; width: 327px; height: 478px; }
  .s7 .tm1 { inset-inline-start: 524px; } .s7 .tm2 { inset-inline-start: 889px; }
  .s7 .nb { top: 485px; width: 327px; height: 53px; display: grid; place-items: center; font-size: 26px; font-weight: 700; color: #fff; letter-spacing: -0.3px; }
  .s7 .nb1 { inset-inline-start: 524px; } .s7 .nb2 { inset-inline-start: 889px; }

  /* 8 الاستراتيجية */
  .s8 .lead { top: %(s5p)spx; width: 275px; }
  .s8 .cd { top: 133px; width: 273px; height: 425px; }
  .s8 .cd1 { inset-inline-start: 395px; } .s8 .cd2 { inset-inline-start: 669px; } .s8 .cd3 { inset-inline-start: 943px; }
  .s8 .ic { top: 185px; width: 60px; height: 56px; color: var(--teal-d); }
  .s8 .ic svg { width: 100%%; height: 100%%; }
  .s8 .sh { top: %(s8h)spx; font-size: 23.5px; line-height: 30px; font-weight: 700; color: var(--ink); letter-spacing: -0.3px; }
  .s8 .sp { top: %(s8p)spx; width: 200px; line-height: 22.7px; }
  .s8 .c1 { inset-inline-start: 433px; } .s8 .c2 { inset-inline-start: 707px; } .s8 .c3 { inset-inline-start: 980px; }
  .s8 .sh.c1, .s8 .sp.c1 { color: #fff; }

  /* 9 سوات */
  .s9 .bn { top: 73px; inset-inline-start: 64px; width: 1152px; height: 97px; display: grid; place-items: center; font-size: 48px; font-weight: 700; color: #fff; letter-spacing: -0.5px; }
  html[lang="ar"] .s9 .bn { font-weight: 800; }
  .s9 .gb { top: 232px; width: 235px; height: 113px; }
  .s9 .lt { top: %(s9l)spx; font-size: 104px; line-height: 110px; font-weight: 700; color: var(--teal-m); }
  .s9 .sq { top: 304px; width: 84px; height: 84px; display: grid; place-items: center; color: #fff; }
  .s9 .sq svg { width: 40px; height: 40px; }
  .s9 .wh { top: %(s9h)spx; width: 235px; text-align: center; font-size: 23px; line-height: 28px; font-weight: 700; color: var(--ink); }
  .s9 .wp { top: %(s9p)spx; width: 235px; padding: 0 14px; text-align: center; line-height: 22.7px; }
  %(s9cols)s

  /* 10 محفظة المشاريع */
  .s10 .ttl { top: %(s10t)spx; inset-inline-start: 63px; font-size: 46px; line-height: 51px; width: 300px; }
  .s10 .lead { top: %(s10p)spx; inset-inline-start: 64px; width: 525px; }
  .s10 .qb { top: 330px; inset-inline-start: 64px; width: 250px; height: 252px; }
  .s10 .qm { top: 371px; inset-inline-start: 104px; }
  .s10 .qt { top: %(s10q)spx; inset-inline-start: 104px; width: 178px; }
  .s10 .nbx { top: 405px; inset-inline-start: 640px; width: 234px; height: 177px; }
  .s10 .num { top: %(s10n)spx; inset-inline-end: 439px; font-size: 48px; line-height: 52px; font-weight: 700; color: #fff; }
  .s10 .nt { top: %(s10nt)spx; inset-inline-end: 439px; width: 175px; text-align: end; }

  /* 11 المعرض */
  .s11 .ttl { top: %(s11t)spx; inset-inline-start: 63px; font-size: 46px; line-height: 52px; white-space: nowrap; }

  /* 12 التواصل */
  .s12 .ph1 { %(s12ph)s }
  .s12 .sq { top: 0; inset-inline-start: 587px; width: 178px; height: 163px; }
  .s12 .ttl { top: %(s12t)spx; inset-inline-start: 62px; font-size: 63px; line-height: 66px; white-space: nowrap; letter-spacing: -0.2px; }
  .s12 .lead { top: %(s12p)spx; inset-inline-start: 64px; width: 345px; }
  .s12 .ci { inset-inline-start: 64px; width: 40px; height: 40px; border-radius: 50%%; background: var(--teal); color: #fff; display: grid; place-items: center; }
  .s12 .ci svg { width: 20px; height: 20px; }
  .s12 .ch { font-size: 23px; line-height: 30px; font-weight: 700; color: var(--ink); }
  .s12 .ct { width: 260px; }

  /* 13 الختام */
  .s13 { background: #fff; }
  .s13 .top { top: 0; inset-inline-start: 0; width: 1280px; height: 564px; }
  .s13 .dk { top: 564px; inset-inline-start: 1003px; width: 277px; height: 156px; }
  .s13 .ty { top: %(s13t)spx; inset-inline-start: 282px; font-size: 80px; line-height: 88px; color: #fff; letter-spacing: -1px; white-space: nowrap; }
  .s13 .tp { top: %(s13p)spx; inset-inline-start: 285px; width: 462px; color: #fff; }
  .s13 .d1 { top: 68px; inset-inline-start: 1100px; grid-template-columns: repeat(4, 6px); }
  .s13 .d2 { top: 390px; inset-inline-start: 15px; grid-template-columns: repeat(4, 6px); }
  .s13 .logo { top: 613px; inset-inline-start: 84px; }""" % {
    'ft': tp(667, 18, 24), 'pg': tp(662, 36, 40),
    'cvblk': box(1064, 0, 216, 329), 'cvph': box(673, 224, 607, 330), 'cvt': tp(242, 82, 87), 'cvs': tp(519, 20, 26),
    's3ph': box(580, 103, 700, 234), 's3sq': box(1052, 0, 178, 163), 's3t': tp(177, 80, 87), 's3p': tp(389, 17.5, 24.7),
    's3bar': box(580, 386, 22, 144),
    's4k': tp(234, 67, 70), 's4l': tp(309, 25, 32), 's4p': tp(382, 17.5, 24.7), 's4t': tp(189, 46, 51.5), 's4p2': tp(389, 17.5, 24.7),
    'st': tp(141, 46, 52), 's5p': tp(322, 17.5, 24.7), 's5q': tp(253, 17.5, 24.7), 's5h': tp(140, 31, 40), 's5p2': tp(197, 17.5, 24.7),
    's6p': tp(281, 17.5, 24.7), 'ceo': box(823, 0, 393, 559), 's6q': tp(162, 17.5, 24.7), 's6n': tp(501, 26, 30),
    's8h': tp(265, 23.5, 30), 's8p': tp(313, 17.5, 22.7),
    's9l': tp(256, 104, 110), 's9h': tp(431, 23, 28), 's9p': tp(473, 17.5, 22.7),
    's9cols': '\n  '.join('.s9 .k%d { inset-inline-start: %dpx; } .s9 .lt.k%d { inset-inline-start: %dpx; } .s9 .sq.k%d { inset-inline-start: %dpx; }'
                          % (i + 1, x, i + 1, x + 20, i + 1, x + 76) for i, x in enumerate((131, 383, 635, 888))),
    's10t': tp(83, 46, 51), 's10p': tp(203, 17.5, 24.7), 's10q': tp(441, 17.5, 24.7), 's10n': tp(447, 48, 52), 's10nt': tp(502, 17.5, 24.7),
    's11t': tp(81, 46, 52),
    's12ph': box(489, 88, 791, 537), 's12t': tp(152, 63, 66), 's12p': tp(232, 17.5, 24.7),
    's13t': tp(204, 80, 88), 's13p': tp(303, 17.5, 24.7),
}

LOGO = ('<div class="logo %s"><svg viewBox="0 0 54 58" aria-hidden="true">'
        '<path class="lg-a" fill-rule="evenodd" d="M10 6C24 1 40 3 50 9c4 15 4 30 0 41-14 7-30 8-44 2C2 38 2 22 10 6zM16 14c10-3 21-2 29 2 2 11 2 20 0 28-11 5-22 5-32 2-3-11-3-21 3-32z"/>'
        '<path class="lg-b" clip-path="url(#fcp-lgc)" fill-rule="evenodd" d="M10 6C24 1 40 3 50 9c4 15 4 30 0 41-14 7-30 8-44 2C2 38 2 22 10 6zM16 14c10-3 21-2 29 2 2 11 2 20 0 28-11 5-22 5-32 2-3-11-3-21 3-32z"/>'
        '</svg><span>§LG1§<br>§LG2§</span></div>')
GLOBAL_DEFS = '<defs><clipPath id="fcp-lgc"><polygon points="18,0 60,0 60,46 44,48 44,14 18,12"/></clipPath></defs>'


def dots(cls, n, white=False):
    return '<div class="dots %s%s" aria-hidden="true">%s</div>' % (cls, ' w' if white else '', '<i></i>' * n)


QM = '<svg class="qm" viewBox="0 0 49 38" fill="currentColor" aria-hidden="true"><path d="M21 0C9 3 1 11 1 23v15h19V20h-9c0-7 4-12 11-14zM48 0C36 3 28 11 28 23v15h19V20h-9c0-7 4-12 11-14z"/></svg>'
FOOT = '<p class="ft">§FT1§ <b>§FT2§</b> §FT3§</p><div class="pgb"></div><p class="pg">%d</p>'

IC = {
    'gears': '<svg viewBox="0 0 60 56" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M27 0h6l1 5 4 2 4-3 4 4-3 4 2 4 5 1v6l-5 1-2 4 3 4-4 4-4-3-4 2-1 5h-6l-1-5-4-2-4 3-4-4 3-4-2-4-5-1v-6l5-1 2-4-3-4 4-4 4 3 4-2zm3 9a6 6 0 1 0 0 12 6 6 0 0 0 0-12z" transform="translate(4 0) scale(.7)"/><path fill-rule="evenodd" d="M27 0h6l1 5 4 2 4-3 4 4-3 4 2 4 5 1v6l-5 1-2 4 3 4-4 4-4-3-4 2-1 5h-6l-1-5-4-2-4 3-4-4 3-4-2-4-5-1v-6l5-1 2-4-3-4 4-4 4 3 4-2zm3 9a6 6 0 1 0 0 12 6 6 0 0 0 0-12z" transform="translate(-10 22) scale(.72)"/></svg>',
    'team': '<svg viewBox="0 0 60 40" fill="currentColor" aria-hidden="true"><circle cx="12" cy="9" r="6"/><circle cx="48" cy="9" r="6"/><circle cx="30" cy="17" r="6"/><path d="M1 30c0-8 5-12 11-12 4 0 7 1 9 4-4 2-6 5-7 8z"/><path d="M59 30c0-8-5-12-11-12-4 0-7 1-9 4 4 2 6 5 7 8z"/><path d="M16 40c0-9 6-14 14-14s14 5 14 14z"/></svg>',
    'growth': '<svg viewBox="0 0 60 50" fill="currentColor" aria-hidden="true"><circle cx="10" cy="5" r="4"/><circle cx="22" cy="5" r="4"/><circle cx="34" cy="5" r="4"/><path d="M5 10h10l2 14h-4l-1 10H8L7 24H3zM17 10h10l2 14h-4l-1 10h-4l-1-10h-4zM29 10h10l2 14h-4l-1 10h-4l-1-10h-4z"/><path d="M2 49l-2-3 19-17 9 7 21-19-4-2 13-3-3 13-3-3-24 22-9-7z"/></svg>',
    'users': '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><circle cx="20" cy="17" r="4"/><circle cx="9" cy="12" r="3.5"/><circle cx="31" cy="12" r="3.5"/><path d="M11 30c0-5 4-8 9-8s9 3 9 8z"/><path d="M2 24c0-4 3-7 7-7 3 0 5 1 6 3M38 24c0-4-3-7-7-7-3 0-5 1-6 3"/></svg>',
    'chair': '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><rect x="14" y="3" width="12" height="15" rx="4"/><path d="M11 18v4h18v-4M9 15v6M31 15v6M20 22v8M12 33l8-3 8 3M12 33v2M28 33v2M20 30v5"/><circle cx="12" cy="36" r="1.2"/><circle cx="28" cy="36" r="1.2"/><circle cx="20" cy="36.5" r="1.2"/></svg>',
    'door': '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M4 37h32M10 37V3h20v34"/><path d="M10 3l12 4v33l-12-3"/><circle cx="19" cy="21" r="1"/></svg>',
    'chart': '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M3 4v33h34"/><rect x="7" y="8" width="7" height="28"/><rect x="18" y="16" width="7" height="20"/><rect x="29" y="25" width="6" height="11"/><path d="M9 4l14 9 8 1 6 6M37 15v5h-5"/></svg>',
    'pin': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1" aria-hidden="true"><path d="M10 19s-6-7-6-11a6 6 0 0 1 12 0c0 4-6 11-6 11z"/><circle cx="10" cy="8" r="2.2"/></svg>',
    'mail': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1" aria-hidden="true"><rect x="1.5" y="4" width="17" height="12"/><path d="M1.5 4l8.5 7 8.5-7M1.5 16l6-6M18.5 16l-6-6"/></svg>',
    'phone': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1" aria-hidden="true"><path d="M4 2l3 0 2 4-2 2c1 2 3 4 5 5l2-2 4 2v3c0 1-1 2-2 2C9 18 2 11 2 4c0-1 1-2 2-2z"/></svg>',
}


def img(cls, name, alt_key):
    return '<img class="ph %s" src="%s%s.jpg" alt="§%s§">' % (cls, A, name, alt_key)


def cover():
    return ('\n    ' + LOGO % 'cv-logo' + dots('cv-d1', 12) + dots('cv-d2', 12)
            + '\n    ' + img('cv-ph', 'cover', 'ALT_BLD') + '<div class="blk cv-blk"></div>'
            + '\n    <h1 class="cv-ttl"><span class="t1">§CV1§</span><span class="t2">§CV2§</span><span class="t2">§CV3§</span></h1>'
            + '<p class="cv-sub">§CVS§</p>\n  ')


def cover2():
    s = cover().replace('dots cv-d1', 'dots cv-d1 w').replace('dots cv-d2', 'dots cv-d2 w')
    return s


SLIDES = [
    cover(),
    cover2(),
    # 3 من نحن
    ('\n    ' + img('ph1', 'who', 'ALT_BLD') + '<div class="blk sq"></div>'
     + '\n    <h1 class="h ttl">§S3T§</h1>'
     + '<div class="bd p1"><p>§S3P1§</p></div><div class="blk bar"></div>'
     + '<div class="bd p2"><p>§S3P2§</p><p>§S3P3§</p></div>\n    ' + FOOT % 3 + '\n  '),
    # 4 نمو الإيرادات
    ('\n    <div class="blk l" style="top:0;inset-inline-start:469px;width:179px;height:133px"></div>'
     + '<div class="blk" style="top:133px;inset-inline-start:0;width:722px;height:385px"></div>'
     + '<div class="blk l" style="top:640px;inset-inline-start:790px;width:179px;height:80px"></div>'
     + '\n    <p class="k k1"><bdi dir="ltr">§K1§</bdi></p><p class="k k2"><bdi dir="ltr">§K2§</bdi></p>'
     + '<p class="kl kl1">§PH§</p><p class="kl kl2">§PH§</p>'
     + '<div class="bd wt p1"><p>§S4P1§</p></div>'
     + '\n    <h1 class="h ttl">§S4T§</h1><div class="bd p2"><p>§S4P2§</p></div>\n    ' + FOOT % 4 + '\n  '),
    # 5 أفكارنا
    ('\n    <h1 class="h ttl">§S5T§</h1><div class="bd lead"><p>§S5P1§</p></div>'
     + '\n    ' + img('', 'room', 'ALT_ROOM').replace('class="ph "', 'class="ph" style="top:135px;inset-inline-start:399px;width:242px;height:211px"')
     + img('', 'meeting', 'ALT_MEET').replace('class="ph "', 'class="ph" style="top:347px;inset-inline-start:399px;width:242px;height:212px"')
     + '<div class="blk qb"></div>' + QM + '<div class="bd wt qt"><p>§S5Q§</p></div>'
     + '\n    <h2 class="ph-h">§PH§</h2><div class="bd p2"><p>§S5P2§</p><p>§S5P3§</p></div>\n    ' + FOOT % 5 + '\n  '),
    # 6 الرئيس التنفيذي
    ('\n    <h1 class="h ttl">§S6T§</h1><div class="bd lead"><p>§S67P1§</p><p>§S67P2§</p></div>'
     + '\n    ' + img('ceo', 'ceo', 'ALT_CEO') + '<div class="blk qb"></div>' + QM + '<div class="bd wt qt"><p>§S6Q§</p></div>'
     + '<div class="blk nb"></div><p class="nm">§CEO§</p>\n    ' + FOOT % 6 + '\n  '),
    # 7 الفريق
    ('\n    <h1 class="h ttl">§S7T§</h1><div class="bd lead"><p>§S67P1§</p><p>§S67P2§</p></div>'
     + '\n    ' + img('tm tm1', 'team-1', 'ALT_M1') + img('tm tm2', 'team-2', 'ALT_M2')
     + '<p class="blk nb nb1">§M1§</p><p class="blk nb nb2">§M2§</p>\n    ' + FOOT % 7 + '\n  '),
    # 8 الاستراتيجية
    ('\n    <h1 class="h ttl">§S8T§</h1><div class="bd lead"><p>§S5P1§</p></div>'
     + '\n    <div class="blk cd cd1"></div><div class="blk l cd cd3"></div>'
     + ''.join('<div class="ic c%d">%s</div><h2 class="sh c%d">§ST%d§</h2><div class="bd sp c%d"><p>§S8P§</p></div>'
               % (i, IC[k], i, i, i) for i, k in ((1, 'gears'), (2, 'team'), (3, 'growth')))
     + '\n    ' + FOOT % 8 + '\n  '),
    # 9 سوات
    ('\n    <h1 class="blk bn">§SWOT§</h1>\n    '
     + ''.join('<div class="blk g gb k%d"></div><span class="lt k%d" aria-hidden="true">§L%d§</span><div class="blk sq k%d">%s</div>'
               '<h2 class="wh k%d">§W%d§</h2><div class="bd wp k%d"><p>§S9P§</p></div>\n    '
               % (i, i, i, i, IC[k], i, i, i) for i, k in ((1, 'users'), (2, 'chair'), (3, 'door'), (4, 'chart')))
     + FOOT % 9 + '\n  '),
    # 10 محفظة المشاريع
    ('\n    <h1 class="h ttl">§S10T§</h1><div class="bd lead"><p>§S10P§</p></div>'
     + '\n    <div class="blk qb"></div>' + QM + '<div class="bd wt qt"><p>§S10Q§</p></div>'
     + img('', 'portfolio-1', 'ALT_BLD').replace('class="ph "', 'class="ph" style="top:330px;inset-inline-start:330px;width:295px;height:252px"')
     + img('', 'portfolio-2', 'ALT_BLD').replace('class="ph "', 'class="ph" style="top:91px;inset-inline-start:640px;width:234px;height:298px"')
     + img('', 'portfolio-3', 'ALT_BLD').replace('class="ph "', 'class="ph" style="top:91px;inset-inline-start:890px;width:326px;height:491px"')
     + '<div class="blk nbx"></div><p class="num"><bdi dir="ltr">50+</bdi></p><div class="bd wt nt"><p>§S10N§</p></div>'
     + '\n    ' + FOOT % 10 + '\n  '),
    # 11 المعرض
    ('\n    <h1 class="h ttl">§S11T§</h1>\n    '
     + ''.join(img('', 'gallery-%d' % n, 'ALT_BLD').replace('class="ph "', 'class="ph" style="%s"' % box(*b))
               for n, b in ((1, (64, 164, 374, 453)), (2, (453, 164, 763, 220)), (3, (453, 398, 374, 219)), (4, (841, 398, 375, 219))))
     + '\n    ' + FOOT % 11 + '\n  '),
    # 12 التواصل
    ('\n    ' + img('ph1', 'contact', 'ALT_BLD') + '<div class="blk sq"></div>'
     + '\n    <h1 class="h ttl">§S12T§</h1><div class="bd lead"><p>§S12P§</p></div>'
     + '\n    <div class="ci" style="top:330px">%s</div><h2 class="ch" style="top:%spx;inset-inline-start:123px">§ADR§</h2>'
       '<div class="bd ct" style="top:%spx;inset-inline-start:123px;width:222px"><p>§ADRT§</p></div>' % (IC['pin'], tp(325, 23, 30), tp(362, 17.5, 24.7))
     + '\n    <div class="ci" style="top:432px">%s</div><h2 class="ch" style="top:%spx;inset-inline-start:123px">§EML§</h2>'
       '<div class="bd ct" style="top:%spx;inset-inline-start:123px;width:300px"><p>§EMLT§</p></div>' % (IC['mail'], tp(433, 23, 30), tp(466, 17.5, 24.7))
     + '\n    <div class="ci" style="top:535px">%s</div><h2 class="ch" style="top:%spx;inset-inline-start:125px">§PHN§</h2>'
       '<div class="bd ct" style="top:%spx;inset-inline-start:125px;line-height:23px;letter-spacing:-0.4px"><p><bdi dir="ltr">+1 (212) 123 4567</bdi><br><bdi dir="ltr">+1 (212) 234 5678</bdi></p></div>'
       % (IC['phone'], tp(533, 23, 30), tp(568, 17.5, 23))
     + '\n    ' + FOOT % 12 + '\n  '),
    # 13 الختام
    ('\n    <div class="blk top"></div><div class="blk d dk"></div>' + dots('d1', 20, True) + dots('d2', 16, True)
     + '\n    <h1 class="h ty">§TY§</h1><div class="bd tp"><p>§S13P§</p></div>\n    ' + LOGO % '' + '\n  '),
]

SAMPLE = 'This is a sample text. Insert your desired text here.'
SA = 'هذا نص توضيحي. أضف النص المطلوب هنا.'

STR = {
    'en': {
        'LG1': 'YOUR COMPANY', 'LG2': 'LOGO HERE', 'CV1': 'FORMAL', 'CV2': 'COMPANY', 'CV3': 'PROFILE', 'CVS': 'PRESENTATION TEMPLATE',
        'FT1': 'Formal', 'FT2': 'Company', 'FT3': 'Profile',
        'ALT_BLD': 'Building facade', 'ALT_ROOM': 'Meeting room', 'ALT_MEET': 'Team meeting', 'ALT_CEO': 'Company CEO',
        'ALT_M1': 'Team member', 'ALT_M2': 'Team member',
        'S3T': 'WHO WE ARE?', 'S3P1': SAMPLE + ' ' + SAMPLE + ' ' + SAMPLE + ' This is a sample text.',
        'S3P2': SAMPLE + ' ' + SAMPLE + ' ' + SAMPLE + ' This is a sample text.', 'S3P3': SAMPLE + ' This is a sample text. Insert your desired text here.',
        'K1': '$1,39m', 'K2': '$6,72m', 'PH': 'Placeholder',
        'S4P1': SAMPLE + ' This is a sample text. Insert your desired text here. This is a sample text.',
        'S4T': 'Business Revenue Growth', 'S4P2': SAMPLE + ' ' + SAMPLE + ' ' + SAMPLE + ' This is a sample text.',
        'S5T': 'Our Business Ideas', 'S5P1': SAMPLE, 'S5Q': SAMPLE + ' ' + SAMPLE + ' This is a sample text.',
        'S5P2': SAMPLE + ' ' + SAMPLE + ' This is a sample text.', 'S5P3': 'Insert your desired text here. This is a sample text.',
        'S6T': 'Meet Our Company CEO', 'S67P1': SAMPLE + ' ' + SAMPLE + ' ' + SAMPLE + ' This is a sample text.',
        'S67P2': SAMPLE + ' ' + SAMPLE, 'S6Q': SAMPLE, 'CEO': 'JANE DOE',
        'S7T': 'Meet Our Great Team', 'M1': 'JONE DOE', 'M2': 'EMMA OLIVIA',
        'S8T': 'Our Company Strategy', 'ST1': 'Strategy 01', 'ST2': 'Strategy 02', 'ST3': 'Strategy 03', 'S8P': SAMPLE + ' This is a sample text.',
        'SWOT': 'SWOT ANALYSIS', 'L1': 'S', 'L2': 'W', 'L3': 'O', 'L4': 'T',
        'W1': 'STRENGTHS', 'W2': 'WEAKNESSES', 'W3': 'OPPORTUNITIES', 'W4': 'THREATS', 'S9P': SAMPLE,
        'S10T': 'Our Project Portfolio', 'S10P': SAMPLE + ' ' + SAMPLE + ' ' + SAMPLE + ' This is a sample text.',
        'S10Q': SAMPLE + ' This is a sample text.', 'S10N': 'Insert your desired text here.',
        'S11T': 'Our Project Gallery',
        'S12T': 'Get In Touch', 'S12P': SAMPLE + ' This is a sample text.',
        'ADR': 'Address', 'ADRT': 'Insert your desired text here. This is a sample text.',
        'EML': 'Email', 'EMLT': 'Enter email address here', 'PHN': 'Phone',
        'TY': 'THANK YOU', 'S13P': SAMPLE + ' ' + SAMPLE + ' ' + SAMPLE + ' This is a sample text.',
    },
    'ar': {
        'LG1': 'شعار شركتك', 'LG2': 'يوضع هنا', 'CV1': 'الملف', 'CV2': 'التعريفي', 'CV3': 'الرسمي للشركة', 'CVS': 'قالب عرض تقديمي',
        'FT1': 'الملف', 'FT2': 'التعريفي', 'FT3': 'الرسمي للشركة',
        'ALT_BLD': 'واجهة مبنى', 'ALT_ROOM': 'قاعة اجتماعات', 'ALT_MEET': 'اجتماع فريق العمل', 'ALT_CEO': 'الرئيس التنفيذي للشركة',
        'ALT_M1': 'عضو في الفريق', 'ALT_M2': 'عضوة في الفريق',
        'S3T': 'من نحن؟', 'S3P1': SA + ' ' + SA + ' ' + SA + ' هذا نص توضيحي.',
        'S3P2': SA + ' ' + SA + ' ' + SA + ' هذا نص توضيحي.', 'S3P3': SA + ' هذا نص توضيحي. أضف النص المطلوب هنا.',
        'K1': '$1,39m', 'K2': '$6,72m', 'PH': 'عنوان نائب',
        'S4P1': SA + ' هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'S4T': 'نمو إيرادات الأعمال', 'S4P2': SA + ' ' + SA + ' ' + SA + ' هذا نص توضيحي.',
        'S5T': 'أفكار أعمالنا', 'S5P1': SA, 'S5Q': SA + ' ' + SA + ' هذا نص توضيحي.',
        'S5P2': SA + ' ' + SA + ' هذا نص توضيحي.', 'S5P3': 'أضف النص المطلوب هنا. هذا نص توضيحي.',
        'S6T': 'تعرّف على الرئيس التنفيذي', 'S67P1': SA + ' ' + SA + ' ' + SA + ' هذا نص توضيحي.',
        'S67P2': SA + ' ' + SA, 'S6Q': SA, 'CEO': 'جين دو',
        'S7T': 'تعرّف على فريقنا المتميز', 'M1': 'جون دو', 'M2': 'إيما أوليفيا',
        'S8T': 'استراتيجية شركتنا', 'ST1': 'الاستراتيجية 01', 'ST2': 'الاستراتيجية 02', 'ST3': 'الاستراتيجية 03', 'S8P': SA + ' هذا نص توضيحي.',
        'SWOT': 'تحليل سوات', 'L1': 'ق', 'L2': 'ض', 'L3': 'ف', 'L4': 'ت',
        'W1': 'نقاط القوة', 'W2': 'نقاط الضعف', 'W3': 'الفرص', 'W4': 'التهديدات', 'S9P': SA,
        'S10T': 'محفظة مشاريعنا', 'S10P': SA + ' ' + SA + ' ' + SA + ' هذا نص توضيحي.',
        'S10Q': SA + ' هذا نص توضيحي.', 'S10N': 'أضف النص المطلوب هنا.',
        'S11T': 'معرض مشاريعنا',
        'S12T': 'تواصل معنا', 'S12P': SA + ' هذا نص توضيحي.',
        'ADR': 'العنوان', 'ADRT': 'أضف النص المطلوب هنا. هذا نص توضيحي.',
        'EML': 'البريد الإلكتروني', 'EMLT': 'أدخل عنوان البريد الإلكتروني هنا', 'PHN': 'الهاتف',
        'TY': 'شكرًا لكم', 'S13P': SA + ' ' + SA + ' ' + SA + ' هذا نص توضيحي.',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🏢',
    'name': 'ملف تعريفي رسمي للشركة', 'nameEn': 'Formal Company Profile',
    'description': 'ثلاث عشرة شريحة بلون التيل وصور معمارية: من نحن، الإيرادات، القيادة، الفريق، الاستراتيجية، سوات، المشاريع، التواصل',
    'descriptionEn': '13 teal slides with architectural photos: about us, revenue, CEO, team, strategy, SWOT, projects, contact',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'الغلاف (خلفية داكنة)', 'titleEn': 'Cover (Dark)'},
        {'title': 'من نحن؟', 'titleEn': 'Who We Are?'},
        {'title': 'نمو إيرادات الأعمال', 'titleEn': 'Business Revenue Growth', 'needsData': True},
        {'title': 'أفكار أعمالنا', 'titleEn': 'Our Business Ideas'},
        {'title': 'تعرّف على الرئيس التنفيذي', 'titleEn': 'Meet Our Company CEO'},
        {'title': 'تعرّف على فريقنا المتميز', 'titleEn': 'Meet Our Great Team'},
        {'title': 'استراتيجية شركتنا', 'titleEn': 'Our Company Strategy'},
        {'title': 'تحليل سوات', 'titleEn': 'SWOT Analysis'},
        {'title': 'محفظة مشاريعنا', 'titleEn': 'Our Project Portfolio', 'needsData': True},
        {'title': 'معرض مشاريعنا', 'titleEn': 'Our Project Gallery'},
        {'title': 'تواصل معنا', 'titleEn': 'Get In Touch'},
        {'title': 'شكرًا لكم', 'titleEn': 'Thank You'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والمواضع والصور، وغيّر النصوص والأرقام فقط (مثل مبالغ نمو الإيرادات ورقم 50+ في محفظة المشاريع).',
}
