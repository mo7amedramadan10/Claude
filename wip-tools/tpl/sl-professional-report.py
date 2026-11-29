# -*- coding: utf-8 -*-
# نموذج «تقرير احترافي»: عشر شرائح بالأزرق المؤسسي والبرتقالي (غلاف، جدول أعمال، ملخص تنفيذي، رسالة ترحيب، أهداف،
# أداء مالي، تحديات، مستهدفات، توقعات، تواصل). الرسوم SVG من كتل chart-data وتنعكس للعربية بـ scaleX(-1).
KEY = 'sl-professional-report'
TITLE = {'ar': 'تقرير احترافي', 'en': 'Professional Report'}
COMMENT = 'نموذج «تقرير احترافي»: كتل مستطيلة زرقاء ورمادية، شبكات نقاط زخرفية، لمسات برتقالية، ورسوم أعمدة وحلقات من كتل البيانات.'
VARS = ('--ink: #000000; --ink-2: #222222; --ink-3: #595959; --accent: #0036BD; --blue: #0036BD; --blue-2: #0F4AE4; '
        '--blue-3: #4075FF; --blue-4: #80A3FF; --navy: #001A5F; --navy-2: #072B8B; --orange: #FA7A33; --gray: #E9E9E9; '
        '--line: #DCDCDC; --dark: #3A3A3A; --dark-2: #4F4F4F; --deep: #0E2841; --pale: #E4EAFA; --soft: #C9D5F5; --bg: #FFFFFF;')

STYLE = """  /* عناصر مشتركة */
  .bx { position: absolute; }
  .dots { position: absolute; background-image: radial-gradient(circle, currentColor 1.5px, transparent 1.9px); background-size: 14px 15.3px; background-position: -0px -0px; }
  .dots.w { color: #FFFFFF; } .dots.b { color: var(--blue); }
  .logo { position: absolute; width: 54px; height: 58px; }
  .lgt { position: absolute; margin: 0; font-size: 17px; line-height: 23px; letter-spacing: 2.5px; color: var(--soft); text-transform: uppercase; }
  html[lang="ar"] .lgt { letter-spacing: 0; font-size: 18px; }
  .co { position: absolute; top: 63px; inset-inline-start: 98px; margin: 0; font-size: 18px; line-height: 22px; color: var(--ink-3); text-transform: uppercase; letter-spacing: .2px; }
  .ttl { position: absolute; margin: 0; font-size: 54px; line-height: 61px; font-weight: 800; letter-spacing: -1px; color: var(--ink); }
  html[lang="ar"] .ttl { letter-spacing: 0; font-weight: 800; }
  .sub { position: absolute; margin: 0; font-size: 23px; line-height: 28px; color: #333333; }
  .tx { margin: 0; font-size: 19px; line-height: 25.5px; color: var(--ink-3); }
  .ab { position: absolute; }
  .ic { display: grid; place-items: center; color: #FFFFFF; }
  .ic svg { width: 46%; height: 46%; }
  ul.sq { list-style: none; margin: 0; padding: 0; }
  ul.sq li { position: relative; padding-inline-start: 28px; font-size: 19px; line-height: 25.5px; color: var(--ink-3); }
  ul.sq li::before { content: ""; position: absolute; inset-inline-start: 2px; top: 9px; width: 8px; height: 8px; background: var(--blue); }
  .kv { margin: 0; font-size: 46px; line-height: 52px; font-weight: 800; color: #FFFFFF; letter-spacing: -.5px; }
  .kt { margin: 0; font-size: 19px; line-height: 26px; color: #FFFFFF; }
  html[dir="rtl"] .flip { transform: scaleX(-1); }
  /* العناوين في الأصل بخط مكثّف: Inter Tight للإنجليزية */
  html[lang="en"] :is(.ttl, .s1 .t, .s4 .wt, .s10 .big, .kv, .fv, .s6 .dl b) { font-family: 'Inter Tight', var(--font); }

  /* 1 الغلاف */
  .s1 { background: var(--blue); }
  .s1 .t { position: absolute; top: 255px; inset-inline-start: 104px; margin: 0; font-size: 83px; line-height: 97px; font-weight: 800; color: #FFFFFF; letter-spacing: -.8px; text-transform: uppercase; }
  html[lang="ar"] .s1 .t { letter-spacing: 0; line-height: 106px; top: 240px; }
  .s1 .bar { position: absolute; top: 466px; inset-inline-start: 109px; width: 117px; height: 4px; background: var(--orange); }
  .s1 .tag { position: absolute; top: 497px; inset-inline-start: 109px; height: 61px; padding: 0 25px; display: flex; align-items: center; background: var(--orange); margin: 0; font-size: 24px; font-weight: 800; letter-spacing: 3.6px; color: #FFFFFF; text-transform: uppercase; }
  html[lang="ar"] .s1 .tag { letter-spacing: 0; font-size: 26px; }
  .s1 .date { position: absolute; top: 636px; inset-inline-start: 109px; display: flex; align-items: center; gap: 14px; margin: 0; font-size: 19px; line-height: 26px; color: var(--soft); }
  .s1 .date svg { width: 24px; height: 24px; color: #FFFFFF; }

  /* 2 جدول الأعمال */
  .s2 .ag { position: absolute; width: 330px; }
  .s2 .ag .n { margin: 0; font-size: 40px; line-height: 46px; font-weight: 800; color: var(--blue); }
  .s2 .ag h2 { margin: 12px 0 0; font-size: 28px; line-height: 34px; font-weight: 700; color: var(--ink-2); }
  .s2 .ag p { margin: 6px 0 0; font-size: 21px; line-height: 26px; color: var(--ink-3); }
  .s2 .ag.on .n, .s2 .ag.on h2 { color: #FFFFFF; } .s2 .ag.on p { color: var(--soft); }
  .s2 .vl { position: absolute; width: 2px; background: var(--line); } .s2 .hl { position: absolute; height: 2px; background: var(--line); }

  /* 3 الملخص التنفيذي */
  .s3 .lb { margin: 0; font-size: 21px; line-height: 26px; font-weight: 800; color: var(--blue); text-transform: uppercase; }
  .s3 .lb + .tx { margin-top: 17px; }
  .s3 .fin { position: absolute; top: 83px; inset-inline-start: 856px; margin: 0; font-size: 23px; line-height: 28px; font-weight: 800; color: #FFFFFF; text-transform: uppercase; }

  /* 4 رسالة الترحيب */
  .s4 .photo { position: absolute; top: 0; inset-inline-start: 0; width: 500px; height: 507px; object-fit: cover; }
  .s4 .nm { margin: 0; font-size: 38px; line-height: 44px; font-weight: 800; color: #FFFFFF; text-transform: uppercase; }
  .s4 .ph { margin: 8px 0 0; font-size: 21px; line-height: 26px; color: #FFFFFF; text-transform: uppercase; }
  .s4 .rl { margin: 27px 0 0; font-size: 21px; line-height: 26px; color: #FFFFFF; }
  .s4 .wt { position: absolute; top: 102px; inset-inline-start: 642px; margin: 0; font-size: 56px; line-height: 70px; font-weight: 800; letter-spacing: -.6px; color: var(--ink); }
  html[lang="ar"] .s4 .wt { letter-spacing: 0; }
  .s4 .wt span { display: block; color: var(--blue); }
  .s4 .msg { position: absolute; top: 338px; inset-inline-start: 650px; width: 545px; }
  .s4 .msg p { margin: 0 0 30px; font-size: 21px; line-height: 28.5px; color: #333333; }
  .s4 .msg p.g { font-weight: 700; color: var(--ink-2); margin-bottom: 30px; }
  .s4 .q { position: absolute; top: 118px; inset-inline-start: 483px; width: 61px; height: 49px; color: var(--orange); }

  /* 5 الأهداف الاستراتيجية */
  .s5 { background: var(--gray); }
  .s5 .card { position: absolute; top: 236px; width: 373px; height: 484px; background: #FFFFFF; }
  .s5 .card.on { background: var(--blue); }
  .s5 .badge { position: absolute; top: 219px; width: 76px; height: 76px; background: var(--orange); display: grid; place-items: center; margin: 0; font-size: 21px; font-weight: 800; color: #FFFFFF; }
  .s5 .hd { position: absolute; top: 344px; margin: 0; font-size: 29px; line-height: 34px; font-weight: 700; color: #111111; }
  .s5 .hd.w { color: #FFFFFF; }
  .s5 .tx + .tx { margin-top: 25.5px; }
  .s5 ul.sq li + li { margin-top: 8.5px; }

  /* 6 الأداء المالي */
  .s6 .dk { position: absolute; top: 0; inset-inline-start: 704px; width: 576px; height: 720px; background: var(--dark); }
  .s6 .bl { position: absolute; top: 344px; inset-inline-start: 0; width: 1207px; height: 376px; background: var(--blue); }
  .s6 .kv { font-size: 42px; line-height: 48px; }
  .s6 .ct { position: absolute; top: 398px; inset-inline-start: 98px; margin: 0; font-size: 23px; line-height: 28px; font-weight: 800; color: #FFFFFF; text-transform: uppercase; letter-spacing: -.3px; }
  .s6 .dv { position: absolute; top: 457px; inset-inline-start: 533px; width: 1px; height: 196px; background: rgb(255 255 255 / .22); }
  .s6 .dl { position: absolute; top: 503px; width: 160px; text-align: center; }
  .s6 .dl b { display: block; font-size: 34px; line-height: 40px; font-weight: 800; color: #FFFFFF; }
  .s6 .dl span { display: block; margin-top: 12px; font-size: 18px; line-height: 22px; color: #FFFFFF; }

  /* 7 التحديات والمخاطر */
  .s7 .gr { position: absolute; top: 0; inset-inline-start: 553px; width: 727px; height: 720px; background: var(--gray); }
  .s7 .row { position: absolute; inset-inline-start: 640px; width: 640px; height: 141px; background: #FFFFFF; }
  .s7 .row.on { inset-inline-start: 606px; width: 674px; height: 178px; background: var(--blue); }
  .s7 .rn { position: absolute; margin: 0; font-size: 24px; line-height: 28px; font-weight: 800; color: #C8D1F0; }
  .s7 .row.on .rn { color: #93ACFF; }
  .s7 .rh { position: absolute; inset-inline-start: 104px; margin: 0; font-size: 28px; line-height: 34px; font-weight: 700; color: var(--ink-2); }
  .s7 .rs { position: absolute; inset-inline-start: 104px; margin: 0; font-size: 21px; line-height: 26px; color: var(--ink-3); }
  .s7 .row.on .rh { color: #FFFFFF; } .s7 .row.on .rs { color: var(--soft); }
  .s7 .row.on .rh, .s7 .row.on .rs { inset-inline-start: 138px; }
  .s7 .fi { position: absolute; top: 450px; height: 54px; color: #FAB28A; }
  .s7 .fv { position: absolute; top: 529px; margin: 0; font-size: 46px; line-height: 52px; font-weight: 800; color: var(--orange); letter-spacing: -.5px; }
  .s7 .ft { position: absolute; top: 585px; width: 125px; }

  /* 8 المستهدفات العامة */
  .s8 table { position: absolute; top: 204px; inset-inline-start: 88px; width: 1104px; border-collapse: collapse; table-layout: fixed; }
  .s8 th, .s8 td { width: 276px; font-size: 19px; text-align: center; padding: 0 12px; }
  .s8 th { height: 56px; background: var(--blue); color: #FFFFFF; font-weight: 700; border-inline-start: 1px solid #5B7FDA; }
  .s8 td { height: 58px; color: var(--ink-3); border-bottom: 1px solid #D9D9D9; border-inline-start: 1px solid #D9D9D9; }
  .s8 tr:last-child td { border-bottom: 0; }
  .s8 th:first-child, .s8 td:first-child { text-align: start; padding-inline-start: 30px; border-inline-start: 0; }
  .s8 td:first-child { color: var(--ink); font-weight: 700; }
  .s8 td b { color: var(--ink-3); }
  .s8 td .mk { display: inline-flex; vertical-align: middle; margin-inline-start: 8px; width: 24px; height: 24px; color: var(--ink-3); }
  .s8 td .mk svg { width: 24px; height: 24px; }
  .s8 .foot { position: absolute; top: 593px; inset-inline-start: 0; width: 1280px; height: 127px; background: var(--gray); }
  .s8 .foot .tx { position: absolute; top: 51px; inset-inline-start: 97px; width: 1100px; }

  /* 9 التوقعات والتوصيات */
  .s9 .top { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 307px; background: var(--gray); }
  .s9 .cols { position: absolute; top: 307px; inset-inline-start: 0; width: 1280px; height: 413px; }
  .s9 .ob { position: absolute; top: 302px; width: 67px; height: 9px; background: var(--orange); }
  .s9 .on9 { position: absolute; top: 349px; margin: 0; font-size: 36px; line-height: 42px; font-weight: 800; color: var(--orange); }
  .s9 .hd { position: absolute; top: 455px; width: 240px; margin: 0; font-size: 28px; line-height: 34px; font-weight: 700; color: var(--ink-2); }
  .s9 .tx9 { position: absolute; top: 545px; width: 300px; }
  .s9 .w { color: #FFFFFF; } .s9 .tx.w { color: var(--soft); }

  /* 10 تواصل معنا */
  .s10 { background: var(--blue); }
  .s10 .big { position: absolute; top: 250px; inset-inline-start: 96px; margin: 0; font-size: 82px; line-height: 90px; font-weight: 800; letter-spacing: -.8px; color: #FFFFFF; }
  html[lang="ar"] .s10 .big { letter-spacing: 0; }
  .s10 .fm { position: absolute; top: 359px; inset-inline-start: 98px; margin: 0; font-size: 28px; line-height: 34px; color: #FFFFFF; letter-spacing: -.4px; }
  .s10 .ci { position: absolute; display: flex; align-items: center; gap: 20px; margin: 0; font-size: 22px; line-height: 28px; color: #FFFFFF; }
  .s10 .ci .ic { width: 56px; height: 56px; background: #273041; color: var(--orange); flex: none; }
  .s10 .ci .ic svg { width: 30px; height: 30px; }"""

# ---------- أيقونات SVG مضمّنة ----------
I = {
    'cal': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 1.5h2v2.2h8V1.5h2v2.2h3.5V23h-19V3.7H6zM4.5 8v13h15V8zm1.8 1.8h2.6v2.4H6.3zm4.4 0h2.6v2.4h-2.6zm4.4 0h2.6v2.4h-2.6zm-8.8 3.8h2.6V16H6.3zm4.4 0h2.6V16h-2.6zm4.4 0h2.6V16h-2.6zm-8.8 3.8h2.6v2.4H6.3zm4.4 0h2.6v2.4h-2.6zm4.4 0h2.6v2.4h-2.6z"/></svg>',
    'target': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true"><circle cx="11" cy="13" r="9"/><circle cx="11" cy="13" r="5.3"/><circle cx="11" cy="13" r="1.8" fill="currentColor"/><path d="M11 13l9-9M17 4l3-.2-.2 3M20 4l-3 .2"/></svg>',
    'trend': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 2.5V21h18.5"/><path d="M7 13c1.5 3.5 4.5 4.6 7 2.2 2-2 3.2-5.3 6-9.2"/><path d="M16.6 5.6L20.3 5.4 20.5 9"/></svg>',
    'coins': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><ellipse cx="9" cy="6" rx="6.5" ry="2.6"/><path d="M2.5 7.4c1 1.6 3.7 2.5 6.5 2.5s5.5-.9 6.5-2.5v2.2c-1 1.6-3.7 2.5-6.5 2.5s-5.5-.9-6.5-2.5z"/><path d="M2.5 11.3c1 1.6 3.7 2.5 6.5 2.5h.4v2.4H9c-2.8 0-5.5-.9-6.5-2.5z"/><ellipse cx="15.5" cy="13" rx="6.2" ry="2.5"/><path d="M9.3 14.4c1 1.5 3.5 2.4 6.2 2.4s5.2-.9 6.2-2.4v2.2c-1 1.5-3.5 2.4-6.2 2.4s-5.2-.9-6.2-2.4z"/><path d="M9.3 18.2c1 1.5 3.5 2.4 6.2 2.4s5.2-.9 6.2-2.4v2.2c-1 1.5-3.5 2.4-6.2 2.4s-5.2-.9-6.2-2.4z"/></svg>',
    'hero': '<svg viewBox="0 0 60 54" fill="currentColor" aria-hidden="true"><circle cx="38" cy="7" r="5"/><path d="M33 4l-6-1 5 5z"/><path d="M55 2c2-.5 3 1.5 1.6 2.8L45 14l-3 13-6 6 4 12c.6 2-1.8 3.4-3 1.6L31 36l-6 6 1 10c.1 2.2-3 2.6-3.4.4L20.5 39c-.2-1 .2-2 1-2.6L28 31l-2-10c-1-3 1-5.5 4-6.5l10-1.5z"/><path d="M27 17L0 26c6 3 12 6 18 9l8-6z" opacity=".95"/></svg>',
    'women': '<svg viewBox="0 0 54 54" fill="currentColor" aria-hidden="true"><g id="wm"><circle cx="9" cy="5" r="4.2"/><path d="M5 11h8l4 18h-4.5v24h-3V36h-1v17h-3V29H1z"/></g><use href="#wm" x="18"/><use href="#wm" x="36"/></svg>',
    'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="2.5" width="19" height="19" rx="3"/><path d="M7 12.3l3.4 3.4L17.5 8"/></svg>',
    'cross': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" aria-hidden="true"><path d="M4.5 4.5l15 15M19.5 4.5l-15 15"/></svg>',
    'user': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="7" r="5"/><path d="M2.5 22c0-5.3 4.2-9 9.5-9s9.5 3.7 9.5 9z"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 1.8l3 4.4c.5.7.3 1.6-.3 2.1l-1.9 1.4c1.2 2.6 3.2 4.8 5.8 6.3l1.5-1.8c.5-.6 1.4-.8 2.1-.3l4.3 3c.7.5.9 1.5.4 2.2l-1.6 2.3c-.7 1-2 1.5-3.2 1.1C9.2 20.2 3.4 14.3 1.1 6.8.8 5.6 1.2 4.4 2.2 3.7l2.2-1.6c.7-.5 1.7-.3 2.2.4z"/><path d="M14 2a8 8 0 0 1 8 8h-2a6 6 0 0 0-6-6zm0 4a4 4 0 0 1 4 4h-2a2 2 0 0 0-2-2z"/></svg>',
    'mail': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13 2h6v4h-4.5v5H13z"/><path d="M7 7h9.5c2.8 0 5 2.2 5 5v8H2v-8c0-2.8 2.2-5 5-5zm0 2c-1.7 0-3 1.3-3 3v6h6v-6c0-1.7-1.3-3-3-3zm5 0c.6.9 1 1.9 1 3v6h6.5v-6c0-1.7-1.3-3-3-3z"/><path d="M5 12h4v1.6H5z"/></svg>',
}
LOGO = '<svg class="logo" viewBox="0 0 54 58" aria-hidden="true" style="top:%dpx; inset-inline-start:%dpx"><path fill="#fff" fill-rule="evenodd" d="M10 2 C24 -1 44 1 50 5 C55 9 55 40 51 48 C47 55 24 58 9 55 C2 53 0 44 1 30 C2 14 3 4 10 2 Z M17 13 C14 14 13 18 13 28 C13 38 14 42 17 44 C22 46 36 45 39 42 C42 39 42 20 40 15 C38 11 22 11 17 13 Z" transform="rotate(-6 27 29)"/></svg>'
QUOTE = '<svg class="q flip" viewBox="0 0 61 49" fill="currentColor" aria-hidden="true"><path d="M0 0h25v20h-9c0 9 3 16 9 20v9C10 45 0 33 0 18z"/><path d="M36 0h25v20h-9c0 9 3 16 9 20v9C46 45 36 33 36 18z"/></svg>'


def box(x, y, w, h, color):
    return '<div class="bx" style="top:%dpx; inset-inline-start:%dpx; width:%dpx; height:%dpx; background:%s"></div>' % (y, x, w, h, color)


def dots(x, y, cls, cols=5, rows=4):
    # (x,y) مركز أول نقطة في الأصل؛ المسافة 14×15.3
    return '<div class="dots %s" aria-hidden="true" style="top:%dpx; inset-inline-start:%dpx; width:%dpx; height:%dpx"></div>' % (cls, y - 7, x - 7, cols * 14, round(rows * 15.3))


def ic(x, y, size, bg, icon):
    return '<div class="ab ic" style="top:%dpx; inset-inline-start:%dpx; width:%dpx; height:%dpx; background:%s">%s</div>' % (y, x, size, size, bg, I[icon])


def P(x, y, w, inner, cls='tx', extra=''):
    return '<p class="ab %s" style="top:%spx; inset-inline-start:%dpx; width:%dpx%s">%s</p>' % (cls, y, x, w, extra, inner)


# ---------- 1 الغلاف ----------
S1 = ('\n    ' + box(1003, 0, 277, 720, 'var(--blue-2)') + box(904, 99, 342, 621, 'var(--blue-3)') + box(860, 567, 188, 153, 'var(--blue-4)')
      + dots(808, 111, 'w') + dots(1090, 632, 'w')
      + LOGO % (92, 110) + '<p class="lgt" style="top:102px; inset-inline-start:188px">§LOGO1§<br>§LOGO2§</p>'
      + '\n    <h1 class="t">§C_T1§<br>§C_T2§</h1><div class="bar"></div><p class="tag">§C_TAG§</p>'
      + '\n    <p class="date">' + I['cal'] + '<span>§C_DATE§</span></p>\n  ')

# ---------- 2 جدول الأعمال ----------
def ag(n, x, y, on=False):
    return ('<div class="ag%s" style="top:%dpx; inset-inline-start:%dpx"><p class="n">0%d</p><h2>§AG_H§</h2><p>§AG_P§</p></div>'
            % (' on' if on else '', y, x, n))


S2 = ('\n    ' + box(0, 0, 1280, 239, 'var(--gray)') + dots(1193, 30, 'b')
      + '<h1 class="ttl" style="top:57px; inset-inline-start:97px">§AG_T§</h1>'
      + '<p class="sub" style="top:136px; inset-inline-start:98px">§SUB_A§</p>'
      + '\n    ' + box(66, 210, 340, 265, 'var(--blue)')
      + '<div class="vl" style="top:302px; inset-inline-start:814px; height:358px"></div>'
      + '<div class="vl" style="top:475px; inset-inline-start:405px; height:185px"></div>'
      + '<div class="hl" style="top:474px; inset-inline-start:406px; width:807px"></div>'
      + '\n    ' + ag(1, 100, 306, True) + ag(2, 498, 306) + ag(3, 897, 306)
      + '\n    ' + ag(4, 98, 520) + ag(5, 498, 520) + ag(6, 897, 520) + '\n  ')

# ---------- 3 الملخص التنفيذي ----------
S3 = ('\n    ' + box(0, 0, 1280, 209, 'var(--gray)') + box(802, 36, 478, 684, 'var(--blue)')
      + '<h1 class="ttl" style="top:57px; inset-inline-start:97px">§EX_T§</h1>'
      + '<p class="sub" style="top:127px; inset-inline-start:98px">§SUB_A§</p>'
      + '\n    <div class="ab" style="top:260px; inset-inline-start:98px; width:300px"><p class="lb">§VIS§</p><p class="tx">§SAMP_ADD§</p></div>'
      + '<div class="ab" style="top:260px; inset-inline-start:455px; width:265px"><p class="lb">§MIS§</p><p class="tx">§SAMP_ADD§</p></div>'
      + '\n    ' + box(0, 415, 735, 103, 'var(--pale)') + ic(95, 436, 59, 'var(--blue)', 'target')
      + P(182, 440.5, 490, '§GOAL§', 'tx', '; color:#333333')
      + '\n    <ul class="sq ab" style="top:563px; inset-inline-start:98px; width:520px"><li>§SAMP_ADD§</li><li style="margin-top:8px">§ADD_SAMP§</li><li style="margin-top:8px">§SAMP_ADD§</li></ul>'
      + '\n    <p class="fin">§FIN§</p>'
      + '<svg id="ex-chart" class="ab flip" style="top:136px; inset-inline-start:860px; width:361px; height:222px" viewBox="0 0 361 222" aria-hidden="true"></svg>'
      + '\n    ' + ic(845, 423, 95, 'var(--navy-2)', 'trend') + ic(845, 557, 95, 'var(--navy-2)', 'coins')
      + '<div class="ab" style="top:433px; inset-inline-start:979px"><p class="kv"><bdi dir="ltr">§EX_V1§</bdi></p><p class="kt" style="margin-top:5px">§SAMP§</p></div>'
      + '<div class="ab" style="top:567px; inset-inline-start:979px"><p class="kv"><bdi dir="ltr">§EX_V2§</bdi></p><p class="kt" style="margin-top:5px">§SAMP§</p></div>\n  ')

# ---------- 4 رسالة الترحيب ----------
S4 = ('\n    <img class="photo" src="/templates/freeform/sl-professional-report/assets/executive.jpg" alt="§ALT_EXEC§">'
      + box(0, 507, 554, 213, 'var(--blue)') + QUOTE + dots(1193, 30, 'b') + dots(641, 613, 'b')
      + '\n    <div class="ab" style="top:552px; inset-inline-start:91px"><p class="nm">§NAME§</p><p class="ph">§PH§</p><p class="rl">§ROLE§</p></div>'
      + '\n    <p class="co" style="inset-inline-start:650px">§CO§</p>'
      + '<h1 class="wt">§WM1§<span>§WM2§</span></h1>'
      + '\n    <div class="msg"><p class="g">§GREET§</p><p>§WM_P1§</p><p>§WM_P2§</p></div>\n  ')

# ---------- 5 الأهداف ----------
S5 = ('\n    ' + dots(1193, 30, 'b') + '<p class="co">§CO§</p>'
      + '<h1 class="ttl" style="top:104px; inset-inline-start:97px">§GO_T§</h1>'
      + '\n    <div class="card" style="inset-inline-start:68px"></div><div class="card" style="inset-inline-start:454px"></div><div class="card on" style="inset-inline-start:839px"></div>'
      + '<p class="badge" style="inset-inline-start:104px">01</p><p class="badge" style="inset-inline-start:490px">02</p><p class="badge" style="inset-inline-start:875px">03</p>'
      + '\n    <h2 class="hd" style="inset-inline-start:109px">§ADD_T§</h2><h2 class="hd" style="inset-inline-start:495px">§ADD_T§</h2><h2 class="hd w" style="inset-inline-start:885px">§ADD_T§</h2>'
      + '\n    <div class="ab" style="top:414.5px; inset-inline-start:109px; width:290px"><p class="tx">§GO_P1§</p><p class="tx">§SAMP_ADD§</p></div>'
      + '<ul class="sq ab" style="top:414.5px; inset-inline-start:497px; width:285px"><li>§SAMP_ADD§</li><li>§ADD_DES§</li><li>§SAMP_ADD§</li></ul>'
      + '\n    <div class="ab" style="top:410px; inset-inline-start:881px"><p class="kv"><bdi dir="ltr">§GO_V1§</bdi></p><p class="kt" style="margin-top:6px">§SAMP§</p></div>'
      + '<div class="ab" style="top:520px; inset-inline-start:881px"><p class="kv"><bdi dir="ltr">§GO_V2§</bdi></p><p class="kt" style="margin-top:6px">§SAMP§</p></div>\n  ')

# ---------- 6 الأداء المالي ----------
S6 = ('\n    <div class="dk"></div><div class="bl"></div>'
      + '<p class="co">§CO§</p><h1 class="ttl" style="top:104.5px; inset-inline-start:97px">§FP1§<br>§FP2§</h1>'
      + P(98, 240.5, 490, '§FP_P§')
      + '\n    ' + ic(772, 119, 86, 'var(--dark-2)', 'trend')
      + '<div class="ab" style="top:122px; inset-inline-start:892px"><p class="kv"><bdi dir="ltr">§FP_V§</bdi></p><p class="kt" style="margin-top:3px">§SAMP§</p></div>'
      + P(769, 240.5, 410, '§FP_Q§', 'tx', '; color:#DDDDDD')
      + '\n    <p class="ct">§CHT§</p><div class="dv"></div>'
      + '<svg id="fp-bars" class="ab flip" style="top:452px; inset-inline-start:88px; width:450px; height:206px" viewBox="0 0 450 206" aria-hidden="true"></svg>'
      + '\n    <svg id="fp-d1" class="ab flip" style="top:403px; inset-inline-start:596px; width:260px; height:260px" viewBox="0 0 260 260" aria-hidden="true"></svg>'
      + '<svg id="fp-d2" class="ab flip" style="top:403px; inset-inline-start:881px; width:260px; height:260px" viewBox="0 0 260 260" aria-hidden="true"></svg>'
      + '<div class="dl" style="inset-inline-start:646px"><b><bdi dir="ltr">§D1V§</bdi></b><span>2035</span></div>'
      + '<div class="dl" style="inset-inline-start:931px"><b><bdi dir="ltr">§D2V§</bdi></b><span>2040</span></div>\n  ')

# ---------- 7 التحديات ----------
def row(n, top, hc, on=False):
    # hc: مركز سطر العنوان في الأصل
    r = 'top:%dpx' % top
    nt = (280 if on else hc - 4) - top - 14
    nx = 52 if on else 31
    return ('<div class="row%s" style="%s"><p class="rn" style="top:%dpx; inset-inline-start:%dpx">0%d</p><h2 class="rh" style="top:%dpx">§CR_H§</h2><p class="rs" style="top:%dpx">§CR_S§</p></div>'
            % (' on' if on else '', r, nt, nx, n, hc - 17 - top, hc + 20 - top))


S7 = ('\n    <div class="gr"></div><p class="co">§CO§</p><h1 class="ttl" style="top:104.5px; inset-inline-start:97px">§CH1§<br>§CH2§</h1>'
      + P(98, 257.5, 375, '§CH_P§')
      + '\n    <div class="fi" style="inset-inline-start:98px; width:60px">' + I['hero'] + '</div><div class="fi" style="inset-inline-start:308px; width:54px">' + I['women'] + '</div>'
      + '<p class="fv" style="inset-inline-start:97px"><bdi dir="ltr">§CH_V1§</bdi></p><p class="fv" style="inset-inline-start:313px"><bdi dir="ltr">§CH_V2§</bdi></p>'
      + '<p class="tx ft" style="inset-inline-start:98px">§SAMP_BR§</p><p class="tx ft" style="inset-inline-start:314px">§SAMP_BR§</p>'
      + '\n    ' + row(1, 53, 117) + row(2, 201, 283, True) + row(3, 386, 450) + row(4, 534, 598) + '\n  ')

# ---------- 8 المستهدفات ----------
MK = {'c': '<span class="mk">' + I['check'] + '</span>', 'x': '<span class="mk">' + I['cross'] + '</span>'}
ROWS = [('1', True, 'c'), ('2', True, 'c'), ('3', False, 'x'), ('4', True, 'c'), ('5', True, 'x')]


def trow(i, bold, mk):
    q1 = ('<b>§Q1_%s§</b>' if bold else '§Q1_%s§') % i
    return '<tr><td>§PR_%s§</td><td>%s%s</td><td>§Q2_%s§</td><td>§Q3_%s§</td></tr>' % (i, q1, MK[mk], i, i)


S8 = ('\n    ' + dots(1193, 30, 'b') + '<p class="co">§CO§</p><h1 class="ttl" style="top:104px; inset-inline-start:97px">§GT_T§</h1>'
      + '\n    <table><thead><tr><th>§TH0§</th><th>§TH1§</th><th>§TH2§</th><th>§TH3§</th></tr></thead><tbody>'
      + ''.join(trow(*r) for r in ROWS) + '</tbody></table>'
      + '\n    <div class="foot"><p class="tx">§GT_F§</p></div>\n  ')

# ---------- 9 التوقعات ----------
def col9(n, xo, xt, w=False):
    c = ' w' if w else ''
    return ('<div class="ob" style="inset-inline-start:%dpx"></div><p class="on9" style="inset-inline-start:%dpx">0%d</p>'
            '<h2 class="hd%s" style="inset-inline-start:%dpx">§OR_H§</h2><p class="tx tx9%s" style="inset-inline-start:%dpx">§OR_P§</p>'
            % (xo, xt, n, c, xt, c, xt))


S9 = ('\n    <div class="top"></div>' + dots(1178, 218, 'b')
      + '<p class="co">§CO§</p><h1 class="ttl" style="top:104px; inset-inline-start:97px">§OR_T§</h1>'
      + P(98, 179.5, 760, '§OR_D§')
      + '\n    <svg class="cols flip" viewBox="0 307 1280 413" aria-hidden="true">'
      + '<polygon points="849,307 1280,307 1280,720 849,720 849,409 886,371 849,333" fill="var(--blue)"/>'
      + '<polyline points="435.5,307 435.5,336 471,371 435.5,406 435.5,720" fill="none" stroke="var(--gray)" stroke-width="9"/>'
      + '<polyline points="844.5,307 844.5,336 880,371 844.5,406 844.5,720" fill="none" stroke="var(--gray)" stroke-width="9"/></svg>'
      + '\n    ' + col9(1, 87, 98) + col9(2, 488, 498) + col9(3, 916, 925, True) + '\n  ')

# ---------- 10 تواصل ----------
def ci(x, y, icon, txt, ltr=False):
    t = '<span dir="ltr">%s</span>' % txt if ltr else '<span>%s</span>' % txt
    return '<p class="ci" style="top:%dpx; inset-inline-start:%dpx"><span class="ic">%s</span>%s</p>' % (y, x, I[icon], t)


S10 = ('\n    ' + box(811, 99, 469, 621, 'var(--blue-3)') + box(878, 567, 188, 153, 'var(--blue-4)')
       + dots(775, 138, 'w') + dots(1090, 632, 'w')
       + LOGO % (59, 108) + '<p class="lgt" style="top:64px; inset-inline-start:186px">§LOGO1§<br>§LOGO2§</p>'
       + '\n    <h1 class="big">§CU§</h1><p class="fm">§CU_M§</p>'
       + box(0, 460, 941, 260, 'var(--deep)')
       + '\n    ' + ci(88, 510, 'user', '§CU_N§') + ci(88, 599, 'phone', '§CU_PH§', True) + ci(453, 599, 'mail', '§CU_E§') + '\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10]

JSON_BLOCKS = {
    # الملخص التنفيذي: أعمدة مجمّعة لسلسلتين (أبيض/برتقالي) لكل فئة؛ max أعلى خط شبكة و grid عدد الخطوط
    'chart-data': {'max': 5, 'grid': 5, 'colors': ['#FFFFFF', '#FA7A33'], 'series': [[4.3, 2.5, 3.5], [2.4, 4.4, 1.8]]},
    # الأداء المالي: أشرطة أفقية من الأعلى إلى الأسفل لكل فئة سلسلتان (برتقالي ثم أبيض)، وحلقتان بنسب الشرائح من أعلى الحلقة
    'chart-data-2': {'max': 5, 'colors': ['#FA7A33', '#FFFFFF'], 'series': [[1.8, 4.4, 2.4], [3.5, 2.5, 4.3]],
                     'donuts': [[41, 19, 40], [30, 10, 60]], 'donutColors': ['#FFFFFF', '#FA7A33', '#001A5F']},
}

EXTRA_SCRIPT = r"""  // ----- الرسوم: إحداثيات إنجليزية والعكس للعربية بصنف flip على عنصر SVG -----
  var NS = 'http://www.w3.org/2000/svg';
  function J(id) { return JSON.parse(document.getElementById(id).textContent); }
  function E(tag, a, p) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  (function () { // أعمدة الملخص التنفيذي
    var d = J('chart-data'), s = document.getElementById('ex-chart'), base = 220, top = 5, h = base - top;
    for (var g = 0; g <= d.grid; g++) E('line', { x1: 0, x2: 361, y1: top + g * h / d.grid, y2: top + g * h / d.grid, stroke: 'rgb(255 255 255 / .2)', 'stroke-width': 1 }, s);
    d.series[0].forEach(function (_, i) {
      d.series.forEach(function (ser, k) {
        var bh = ser[i] / d.max * h;
        E('rect', { x: 8 + i * 120 + k * 53, y: base - bh, width: 53, height: bh, fill: d.colors[k] }, s);
      });
    });
  })();
  (function () { // أشرطة الأداء المالي الأفقية والحلقتان
    var d = J('chart-data-2'), s = document.getElementById('fp-bars'), x0 = 5, unit = 88 * 5 / d.max;
    for (var g = 0; g <= 4; g++) E('line', { x1: x0 + g * 88, x2: x0 + g * 88, y1: 5, y2: 201, stroke: 'rgb(255 255 255 / .22)', 'stroke-width': 1 }, s);
    d.series[0].forEach(function (_, i) {
      d.series.forEach(function (ser, k) {
        E('rect', { x: x0, y: 9 + i * 65 + k * 28.5, width: ser[i] * unit, height: 28.5, fill: d.colors[k] }, s);
      });
    });
    var r = 109.5, C = 2 * Math.PI * r;
    d.donuts.forEach(function (parts, j) {
      var svg = document.getElementById('fp-d' + (j + 1)), off = 0, tot = parts.reduce(function (a, b) { return a + b; }, 0);
      parts.forEach(function (v, k) {
        var len = v / tot * C;
        E('circle', { cx: 130, cy: 130, r: r, fill: 'none', stroke: d.donutColors[k], 'stroke-width': 39, 'stroke-dasharray': len + ' ' + (C - len), 'stroke-dashoffset': -off, transform: 'rotate(-90 130 130)' }, svg);
        off += len;
      });
    });
  })();"""

STR = {
    'ar': {
        'LOGO1': 'شعار شركتك', 'LOGO2': 'هنا', 'C_T1': 'التقرير', 'C_T2': 'الاحترافي', 'C_TAG': 'قالب عرض تقديمي', 'C_DATE': 'أضف التاريخ هنا',
        'AG_T': 'جدول أعمال اليوم', 'SUB_A': 'هذا نص توضيحي. أضف النص المطلوب هنا', 'AG_H': 'أضف بند الجدول هنا', 'AG_P': 'هذا نص توضيحي',
        'EX_T': 'الملخص التنفيذي', 'VIS': 'الرؤية', 'MIS': 'الرسالة', 'SAMP_ADD': 'هذا نص توضيحي. أضف النص المطلوب هنا',
        'ADD_SAMP': 'أضف النص المطلوب هنا. هذا نص توضيحي', 'GOAL': 'هدفنا هو... هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'FIN': 'المالية', 'EX_V1': '56%', 'EX_V2': '$13.2B', 'SAMP': 'هذا نص توضيحي',
        'ALT_EXEC': 'صورة شخصية لمديرة تنفيذية', 'NAME': 'الاسم', 'PH': 'عنوان نائب', 'ROLE': 'وصف الدور هنا', 'CO': 'اسم شركتك هنا',
        'WM1': 'رسالة ترحيب', 'WM2': 'من الرئيس التنفيذي', 'GREET': 'تحية طيبة!',
        'WM_P1': 'أدرج رسالة الترحيب من رئيسك التنفيذي هنا. أدرج النص المطلوب هنا.',
        'WM_P2': 'هذا نص توضيحي. أدرج النص المطلوب هنا. أدرج النص المطلوب هنا. هذا نص توضيحي.',
        'GO_T': 'الأهداف الاستراتيجية المستقبلية', 'ADD_T': 'أضف النص هنا',
        'GO_P1': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.', 'ADD_DES': 'أضف النص المطلوب.',
        'GO_V1': '75K', 'GO_V2': '+82%',
        'FP1': 'الأداء', 'FP2': 'المالي', 'FP_P': 'هذا نص توضيحي. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص المطلوب هنا.',
        'FP_V': '56%', 'FP_Q': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص المطلوب هنا.', 'CHT': 'عنوان الرسم', 'D1V': '$1.4B', 'D2V': '$3.2B',
        'CH1': 'التحديات', 'CH2': 'والمخاطر', 'CH_P': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'CH_V1': '32K', 'CH_V2': '54%', 'SAMP_BR': 'هذا نص<br>توضيحي', 'CR_H': 'هذا نص توضيحي', 'CR_S': 'أدرج النص المطلوب هنا.',
        'GT_T': 'المستهدفات العامة', 'TH0': 'البنود', 'TH1': 'مستهدف الربع الأول', 'TH2': 'مستهدف الربع الثاني', 'TH3': 'مستهدف الربع الثالث',
        'PR_1': 'المنتج <bdi dir="ltr">01</bdi>', 'PR_2': 'المنتج <bdi dir="ltr">02</bdi>', 'PR_3': 'المنتج <bdi dir="ltr">03</bdi>',
        'PR_4': 'المنتج <bdi dir="ltr">04</bdi>', 'PR_5': 'المنتج <bdi dir="ltr">05</bdi>',
        'Q1_1': '<bdi dir="ltr">300</bdi> وحدة مبيعة', 'Q2_1': '<bdi dir="ltr">400</bdi> وحدة مبيعة', 'Q3_1': '<bdi dir="ltr">500</bdi> وحدة مبيعة',
        'Q1_2': '<bdi dir="ltr">200</bdi> وحدة مبيعة', 'Q2_2': '<bdi dir="ltr">250</bdi> وحدة مبيعة', 'Q3_2': '<bdi dir="ltr">300</bdi> وحدة مبيعة',
        'Q1_3': '<bdi dir="ltr">100</bdi> وحدة مبيعة', 'Q2_3': '<bdi dir="ltr">150</bdi> وحدة مبيعة', 'Q3_3': '<bdi dir="ltr">200</bdi> وحدة مبيعة',
        'Q1_4': '<bdi dir="ltr">50</bdi> وحدة مبيعة', 'Q2_4': '<bdi dir="ltr">100</bdi> وحدة مبيعة', 'Q3_4': '<bdi dir="ltr">150</bdi> وحدة مبيعة',
        'Q1_5': '<bdi dir="ltr">300</bdi> وحدة مبيعة', 'Q2_5': '<bdi dir="ltr">350</bdi> وحدة مبيعة', 'Q3_5': '<bdi dir="ltr">400</bdi> وحدة مبيعة',
        'GT_F': 'هذا نص توضيحي. هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص المطلوب هنا.',
        'OR_T': 'التوقعات والتوصيات', 'OR_D': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا',
        'OR_H': 'هذا نص<br>توضيحي', 'OR_P': 'أدرج النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'CU': 'تواصل معنا', 'CU_M': 'لمزيد من المعلومات', 'CU_N': 'اسمك هنا', 'CU_PH': '+1 (123) 456-7890', 'CU_E': 'عنوان البريد الإلكتروني هنا',
    },
    'en': {
        'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE', 'C_T1': 'PROFESSIONAL', 'C_T2': 'REPORT', 'C_TAG': 'PRESENTATION TEMPLATE', 'C_DATE': 'Add date here',
        'AG_T': 'Today’s Agenda', 'SUB_A': 'This is a sample text. Add your desired text here', 'AG_H': 'Add agenda here', 'AG_P': 'This is a sample text',
        'EX_T': 'Executive Summary', 'VIS': 'VISION', 'MIS': 'MISSION', 'SAMP_ADD': 'This is a sample text. Add your desired text here',
        'ADD_SAMP': 'Add your desired text here. This is a sample text', 'GOAL': 'Our goal is... this is a sample text. Add your desired text here. This is a sample text.',
        'FIN': 'FINANCIAL', 'EX_V1': '56%', 'EX_V2': '$13.2B', 'SAMP': 'This is a sample text',
        'ALT_EXEC': 'Portrait of a female executive', 'NAME': 'NAME', 'PH': 'PLACEHOLDER', 'ROLE': 'Role description here', 'CO': 'YOUR COMPANY NAME HERE',
        'WM1': 'Welcome Message', 'WM2': 'From Executive', 'GREET': 'Greetings!',
        'WM_P1': 'Insert your welcome message here from your executive. Insert your desired text here.',
        'WM_P2': 'This is a sample text. Insert desired text here. Insert desired text here. This is a sample text.',
        'GO_T': 'Future Strategic Goals', 'ADD_T': 'Add text here',
        'GO_P1': 'This is a sample text. Add your desired text here. This is a sample text. Add your desired text here.', 'ADD_DES': 'Add your desired text.',
        'GO_V1': '75K', 'GO_V2': '+82%',
        'FP1': 'Financial', 'FP2': 'Performance', 'FP_P': 'This is a sample text. This is a sample text. Add your desired text here. Add your desired text here.',
        'FP_V': '56%', 'FP_Q': 'This is a sample text. Add your desired text here. Add your desired text here.', 'CHT': 'CHART TITLE', 'D1V': '$1.4B', 'D2V': '$3.2B',
        'CH1': 'Challenges', 'CH2': '&amp; Risks', 'CH_P': 'This is a sample text. Add your desired text here. This is a sample text. Add your desired text here.',
        'CH_V1': '32K', 'CH_V2': '54%', 'SAMP_BR': 'This is a<br>sample text', 'CR_H': 'This is a sample text', 'CR_S': 'Insert your desired text here.',
        'GT_T': 'General Targets', 'TH0': 'Items', 'TH1': 'Target Q1', 'TH2': 'Target Q2', 'TH3': 'Target Q3',
        'PR_1': 'Product 01', 'PR_2': 'Product 02', 'PR_3': 'Product 03', 'PR_4': 'Product 04', 'PR_5': 'Product 05',
        'Q1_1': '300 units sold', 'Q2_1': '400 units sold', 'Q3_1': '500 units sold',
        'Q1_2': '200 units sold', 'Q2_2': '250 units sold', 'Q3_2': '300 units sold',
        'Q1_3': '100 units sold', 'Q2_3': '150 units sold', 'Q3_3': '200 units sold',
        'Q1_4': '50 units sold', 'Q2_4': '100 units sold', 'Q3_4': '150 units sold',
        'Q1_5': '300 units sold', 'Q2_5': '350 units sold', 'Q3_5': '400 units sold',
        'GT_F': 'This is a sample text. This is a sample text. Add your desired text here. Add your desired text here.',
        'OR_T': 'Outlook &amp; Recommendations', 'OR_D': 'This is a sample text. Add your desired text here. This is a sample text.<br>Add your desired text here. This is a sample text. Add your desired text here',
        'OR_H': 'This is a<br>sample text', 'OR_P': 'Insert your desired text here. This is a sample text. Add your desired text here.',
        'CU': 'Contact us', 'CU_M': 'For more information', 'CU_N': 'Your Name Here', 'CU_PH': '+1 (123) 456-7890', 'CU_E': 'Email Address Here',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '📘',
    'name': 'تقرير احترافي', 'nameEn': 'Professional Report',
    'description': 'عشر شرائح لتقرير مؤسسي: غلاف، جدول أعمال، ملخص تنفيذي، أهداف، أداء مالي، مخاطر، مستهدفات، توصيات وتواصل',
    'descriptionEn': 'Ten corporate report slides: cover, agenda, summary, goals, financials, risks, targets, outlook, contact',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول أعمال اليوم', 'titleEn': 'Today’s Agenda'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'رسالة ترحيب من الرئيس التنفيذي', 'titleEn': 'Welcome Message From Executive'},
        {'title': 'الأهداف الاستراتيجية المستقبلية', 'titleEn': 'Future Strategic Goals', 'needsData': True},
        {'title': 'الأداء المالي', 'titleEn': 'Financial Performance', 'needsData': True},
        {'title': 'التحديات والمخاطر', 'titleEn': 'Challenges & Risks', 'needsData': True},
        {'title': 'المستهدفات العامة', 'titleEn': 'General Targets', 'needsData': True},
        {'title': 'التوقعات والتوصيات', 'titleEn': 'Outlook & Recommendations'},
        {'title': 'تواصل معنا', 'titleEn': 'Contact Us'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ أرقام رسم الأعمدة في كتلة chart-data، والأشرطة الأفقية ونسب الحلقتين في chart-data-2.',
}

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Inter+Tight:wght@700;800&display=swap" rel="stylesheet">'}
