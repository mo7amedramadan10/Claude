# -*- coding: utf-8 -*-
# نموذج «عرض المستثمرين»: 21 شريحة بهوية زرقاء/سماوية، أرباع دوائر متدرّجة وحلقات رفيعة زخرفية،
# بطاقات مدوّرة، رسوم حلقية وأعمدة مكدّسة من كتلة chart-data، وصور فريق القيادة.
KEY = 'sl-investor-presentation'
TITLE = {'ar': 'عرض المستثمرين', 'en': 'Investor Presentation'}
COMMENT = ('نموذج «عرض المستثمرين»: الزخارف (أرباع دوائر متدرّجة من السماوي إلى الأزرق وحلقات رفيعة) في svg.deco بإحداثيات الإطار '
           'وتنعكس كاملة للعربية؛ النصوص والبطاقات بخصائص منطقية؛ الرسوم الحلقية والأعمدة تُرسم من كتلة chart-data.')
VARS = ('--ink: #0F2C4A; --navy: #0F2C4A; --accent: #285BEB; --blue: #285BEB; --cyan: #1BB5D0; --lcyan: #69D8EC; '
        '--card: #D3D7E2; --panel: #F2F2F2; --tx: #111111; --line: #D9D9D9; --bg: #FFFFFF; '
        '--g135: 135deg; --g45: 45deg; --to-end: to right;')
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}


def top(cap, f, lh):
    """يحسب top لصندوق نص من موضع قمة الحرف الكبير المقيس في الصورة (مقاييس Open Sans)."""
    return round(cap - lh / 2 + 0.326 * f, 1)


def at(x, cap, f, lh):
    return 'top:%spx; inset-inline-start:%spx; font-size:%spx; line-height:%spx;' % (top(cap, f, lh), x, f, lh)


# ---------- أدوات الزخرفة (SVG بإحداثيات الإطار 1280×720) ----------
def quad(cx, cy, rx, ry, q, fill):
    s, e = {'tl': ((cx - rx, cy), (cx, cy - ry)), 'tr': ((cx, cy - ry), (cx + rx, cy)),
            'br': ((cx + rx, cy), (cx, cy + ry)), 'bl': ((cx, cy + ry), (cx - rx, cy))}[q]
    return '<path d="M%s,%s L%s,%s A%s,%s 0 0 1 %s,%s Z" fill="url(#%s)"/>' % (cx, cy, s[0], s[1], rx, ry, e[0], e[1], fill)


def rings(cx, cy, radii, stroke='#DCDCDC', w=1.2):
    return ''.join('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (cx, cy, r, stroke, w) for r in radii)


def deco(*parts, cls=''):
    return '<svg class="deco%s" viewBox="0 0 1280 720" aria-hidden="true">%s</svg>' % (cls, ''.join(parts))


GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="gBT" x1="0" y1="1" x2="1" y2="0"><stop offset=".15" stop-color="#1BB5D0"/><stop offset="1" stop-color="#285BEB"/></linearGradient>'
               '<linearGradient id="gTB" x1="1" y1="0" x2="0" y2="1"><stop offset=".15" stop-color="#1BB5D0"/><stop offset="1" stop-color="#285BEB"/></linearGradient>'
               '<linearGradient id="gTL" x1="0" y1="0" x2="1" y2="1"><stop offset=".15" stop-color="#1BB5D0"/><stop offset="1" stop-color="#285BEB"/></linearGradient>'
               '<linearGradient id="gH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#285BEB"/><stop offset="1" stop-color="#1BB5D0"/></linearGradient>'
               '<linearGradient id="gCol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".12" stop-color="#F4F8FD"/><stop offset="1" stop-color="#AACBEF"/></linearGradient>'
               '<linearGradient id="gRing" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1BB5D0"/><stop offset="1" stop-color="#285BEB"/></linearGradient>'
               '<linearGradient id="gNodeO" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6FD2F2"/><stop offset="1" stop-color="#2D6BE8"/></linearGradient>'
               '<linearGradient id="gNodeI" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B5FE6"/><stop offset="1" stop-color="#6CCDF2"/></linearGradient>'
               '<linearGradient id="gFadeV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9CDEA" stop-opacity="0"/><stop offset=".6" stop-color="#B9CDEA"/></linearGradient>'
               '<linearGradient id="gFadeVr" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#B9CDEA" stop-opacity="0"/><stop offset=".6" stop-color="#B9CDEA"/></linearGradient>'
               '<linearGradient id="gFadeH" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#B9CDEA"/><stop offset="1" stop-color="#B9CDEA" stop-opacity="0"/></linearGradient>'
               '<linearGradient id="gFadeHr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#B9CDEA"/><stop offset="1" stop-color="#B9CDEA" stop-opacity="0"/></linearGradient>'
               '</defs>')

# ---------- الأيقونات ----------
LOGO = ('<svg class="logo" viewBox="0 0 60 64" aria-hidden="true"><g fill="none" stroke="#285BEB" stroke-width="10" stroke-linecap="butt">'
        '<path d="M14,8 Q32,3 48,9 Q56,12 55.5,24 L55,40"/>'
        '<path d="M54.5,46 Q54,56 44,58 Q26,62 13,59 Q5,57 5,47 L5.5,21 Q6,13 11,10"/></g></svg>')
UP = '<svg class="ar-ic" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8.6" fill="none" stroke="#92D050" stroke-width="1.6"/><path d="M10 14.8V5.6M6.4 9.1 10 5.4l3.6 3.7" fill="none" stroke="#92D050" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
DOWN = '<svg class="ar-ic" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8.6" fill="none" stroke="#C00000" stroke-width="1.6"/><path d="M10 5.2v9.2M6.4 10.9 10 14.6l3.6-3.7" fill="none" stroke="#C00000" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
QUOTE = ('<svg class="qg" viewBox="0 0 50 40" aria-hidden="true" fill="#285BEB">'
         '<path d="M0,0 A20,20 0 0 1 20,20 V40 H0 V20 H12 A12,12 0 0 0 0,8 Z"/><path d="M30,0 A20,20 0 0 1 50,20 V40 H30 V20 H42 A12,12 0 0 0 30,8 Z"/></svg>')
PERSON = ('<svg viewBox="0 0 58 58" aria-hidden="true"><circle cx="29" cy="29" r="29" fill="#FFFFFF"/>'
          '<circle cx="29" cy="23" r="9" fill="#BCC2CE"/><path d="M12,49 C14,40 21,35.5 29,35.5 C37,35.5 44,40 46,49 A29,29 0 0 1 12,49 Z" fill="#BCC2CE"/></svg>')
ICONS = {
    'pie': '<svg viewBox="0 0 40 40" fill="#D3D7E2" aria-hidden="true"><path d="M18,3 A17,17 0 1 0 37,22 H18 Z"/><path d="M21,0 V19 H40 A19,19 0 0 0 21,0 Z"/></svg>',
    'bars': '<svg viewBox="0 0 40 40" fill="none" stroke="#D3D7E2" stroke-width="2.4" aria-hidden="true"><path d="M3,3 V37 H37"/><rect x="9" y="22" width="5" height="11" fill="#D3D7E2"/><rect x="18" y="15" width="5" height="18" fill="#D3D7E2"/><rect x="27" y="6" width="5" height="27" fill="#D3D7E2"/><path d="M8,19 L19,10 L24,13 L31,5"/></svg>',
    'umbrella': '<svg viewBox="0 0 40 40" fill="#D3D7E2" aria-hidden="true"><path d="M20,2 C9,2 1,10 1,20 C3,17.5 6,17 8.5,19 C11,17 14,17 16.5,19 L19,19 L19,20 H21 L21,19 L23.5,19 C26,17 29,17 31.5,19 C34,17 37,17.5 39,20 C39,10 31,2 20,2 Z"/><path d="M19,20 V34 C19,37 15,37 15,34" fill="none" stroke="#D3D7E2" stroke-width="2.4" stroke-linecap="round"/></svg>',
    'bank': '<svg viewBox="0 0 40 40" fill="#D3D7E2" aria-hidden="true"><path d="M20,1 L38,10 V13 H2 V10 Z"/><rect x="5" y="15" width="4" height="16"/><rect x="13" y="15" width="4" height="16"/><rect x="23" y="15" width="4" height="16"/><rect x="31" y="15" width="4" height="16"/><rect x="2" y="33" width="36" height="5"/></svg>',
    'boxes': '<svg viewBox="0 0 44 40" fill="none" stroke="#D3D7E2" stroke-width="2.2" aria-hidden="true"><rect x="16" y="3" width="12" height="10"/><rect x="9" y="15" width="12" height="10"/><rect x="23" y="15" width="12" height="10"/><rect x="2" y="27" width="12" height="10"/><rect x="16" y="27" width="12" height="10"/><rect x="30" y="27" width="12" height="10"/></svg>',
    'mail': '<svg viewBox="0 0 34 34" fill="none" stroke="#285BEB" stroke-width="1.9" stroke-linejoin="round" aria-hidden="true"><path d="M2,14 L17,3 L32,14 V32 H2 Z"/><path d="M2,32 L14,21 M32,32 L20,21 M2,14 L14,23 H20 L32,14"/><path d="M8,18 V7 H26 V18"/><path d="M12,11 H22 M12,14.5 H22"/></svg>',
    'phone': '<svg viewBox="0 0 34 34" aria-hidden="true"><path d="M8,6 L12,11 C13,12.5 12.5,14 11,15 C12.5,19 15,21.5 19,23 C20,21.5 21.5,21 23,22 L28,26 C29,27.5 28.5,29 27,30 C24,32 20,32 15,28 C9,23.5 4,17 3.5,12 C3,9 4.5,7 6.5,5.5 C7.2,5.1 7.6,5.4 8,6 Z" fill="#285BEB"/><path d="M19,9 A7,7 0 0 1 25,15 M19,4.5 A11.5,11.5 0 0 1 29.5,15 M19,0.5 A15.5,15.5 0 0 1 33.5,15" fill="none" stroke="#285BEB" stroke-width="1.8" stroke-linecap="round"/></svg>',
    'globe': '<svg viewBox="0 0 34 34" fill="none" stroke="#285BEB" stroke-width="1.9" aria-hidden="true"><circle cx="17" cy="17" r="15"/><ellipse cx="17" cy="17" rx="6.5" ry="15"/><path d="M2,17 H32 M4.5,9 H29.5 M4.5,25 H29.5"/></svg>',
}

# ---------- الأنماط ----------
STYLE = """  .frame { color: var(--tx); }
  .deco { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .deco { transform: scaleX(-1); }
  html[dir="rtl"] { --g135: 225deg; --g45: -45deg; --to-end: to left; }
  .frame h1, .frame h2, .frame h3, .frame p { margin: 0; }
  .a { position: absolute; margin: 0; }
  .ttl { position: absolute; margin: 0; top: %(TTLT)spx; inset-inline-start: 117px; font-size: 45px; line-height: 57px; font-weight: 700; color: var(--navy); letter-spacing: -0.2px; white-space: nowrap; }
  html[lang="ar"] .ttl { font-weight: 800; letter-spacing: 0; }
  .b { font-weight: 700; }
  .nv { color: var(--navy); } .bl { color: var(--blue); } .cy { color: var(--cyan); } .wh { color: #fff; } .k { color: #111; }
  .num { font-weight: 700; white-space: nowrap; letter-spacing: -0.5px; }
  .num sup { font-size: .55em; vertical-align: .62em; line-height: 0; margin-inline-start: 1px; }
  .num small { font-size: .62em; }
  html[lang="ar"] .num { letter-spacing: 0; }
  .card { position: absolute; }
  .card > * { position: absolute; margin: 0; }
  .frame.frame .grad135 { background: linear-gradient(var(--g135), #1BB5D0 12%%, #285BEB 100%%); }
  .frame.frame .gradH { background: linear-gradient(var(--to-end), #285BEB 0%%, #4D93EC 35%%, #69D8EC 100%%); }
  .dv { position: absolute; height: 1px; background: var(--line); }
  .logo { position: absolute; }
  .lgt { position: absolute; margin: 0; font-size: 15px; line-height: 19.5px; letter-spacing: 2.6px; color: #222; text-transform: uppercase; }
  html[lang="ar"] .lgt { letter-spacing: 0; font-size: 16px; line-height: 21px; }
  .ar-ic { width: 19px; height: 19px; }

  /* 1) الغلاف */
  .s1 .t1 { %(S1T1)s font-weight: 700; color: var(--blue); white-space: nowrap; letter-spacing: -0.3px; }
  html[lang="ar"] .s1 .t1 { font-weight: 800; letter-spacing: 0; }
  .s1 .st { %(S1ST)s color: #595959; letter-spacing: 2.6px; white-space: nowrap; }
  html[lang="ar"] .s1 .st { letter-spacing: 0; font-size: 32px; }
  .s1 .logo { top: 542px; inset-inline-start: 60px; width: 60px; height: 64px; }
  .s1 .lgt { top: %(S1LG)spx; inset-inline-start: 151px; }
  .s1 .fn { %(S1FN)s font-weight: 700; color: var(--navy); }
  .s1 .ft { %(S1FT)s width: 200px; }
  .s1 .cn { %(S1CN)s font-weight: 700; color: var(--navy); }
  .s1 .ct { %(S1CT)s width: 200px; }

  /* 2) جدول المحتويات + 17) الجدول الزمني (أعمدة متكررة) */
  .col { position: absolute; width: 200px; }
  .col > * { position: absolute; margin: 0; inset-inline-start: 0; width: 200px; }
  .s2 .col .h { top: %(S2H)spx; font-size: 26px; line-height: 32px; font-weight: 700; color: var(--blue); }
  .s2 .col .p { top: %(S2P)spx; font-size: 20px; line-height: 24px; }
  .s2 .col .ln { top: 470px; width: 70px; height: 1px; background: #222; }
  .s2 .col .n { top: %(S2N)spx; font-size: 73px; line-height: 80px; font-weight: 300; color: var(--card); }

  /* 3) المقدمة والملخص التنفيذي */
  .s3 .pa { %(S3PA)s width: 490px; }
  .stat .h { font-size: 20px; line-height: 24px; font-weight: 700; color: var(--navy); }
  .s3 .sh { top: %(S3SH)spx; } .s3 .sn { top: %(S3SN)spx; font-size: 50px; line-height: 60px; } .s3 .sp { top: %(S3SP)spx; font-size: 18px; line-height: 23px; width: 200px; }
  .s3 .card { width: 272px; height: 257px; border-radius: 40px; background: var(--card); }
  .s3 .card .h { top: %(S3CH)spx; inset-inline-start: 30px; font-size: 26px; line-height: 32px; font-weight: 700; color: var(--blue); width: 220px; }
  .s3 .card .p { top: %(S3CP)spx; inset-inline-start: 30px; font-size: 20px; line-height: 25px; width: 220px; }
  .s3 .card.grad135 .h, .s3 .card.grad135 .p { color: #fff; }

  /* 4) عن الشركة + 8) نظرة على المحفظة (بطاقات أفقية بثلاثة أجزاء) */
  .s4 .stm { %(S4ST)s font-weight: 700; color: var(--blue); width: 460px; }
  .s4 .pa { %(S4PA)s width: 440px; }
  .hc { position: absolute; width: 548px; height: 151px; border-radius: 26px; background: var(--panel); }
  .hc > * { position: absolute; margin: 0; }
  .hc .h { top: %(HCH)spx; inset-inline-start: 30px; font-size: 20px; line-height: 24px; font-weight: 700; color: #222; text-transform: uppercase; }
  .hc .n { top: %(HCN)spx; inset-inline-start: 30px; font-size: 50px; line-height: 56px; color: var(--blue); }
  .hc .p { top: %(HCP)spx; inset-inline-start: 247px; font-size: 18px; line-height: 23px; width: 290px; }
  .hc.gradH .h, .hc.gradH .n, .hc.gradH .p { color: #fff; }

  /* 5) أبرز السجل */
  .s5 .pa { %(S5PA)s width: 490px; }
  .s5 .hh { font-size: 24px; line-height: 32px; font-weight: 700; color: var(--blue); white-space: nowrap; }
  .s5 .tp { font-size: 20px; line-height: 25px; width: 320px; }
  .bar5 { position: absolute; inset-inline-end: 0; }
  .bar5 > * { position: absolute; margin: 0; color: #fff; }
  .bar5 .n { font-size: 52px; line-height: 58px; }
  .bar5 .p { font-size: 20px; line-height: 25px; width: 360px; }
  .s5 .r1 { top: 50px; inset-inline-start: 648px; height: 197px; background: var(--navy); border-start-start-radius: 32px; border-end-start-radius: 32px; }
  .s5 .r2 { top: 258px; inset-inline-start: 723px; height: 197px; background: var(--cyan); border-start-start-radius: 32px; }
  .s5 .r3 { top: 467px; inset-inline-start: 806px; height: 195px; background: var(--blue); border-start-start-radius: 32px; border-end-start-radius: 32px; }
  .s5 .gap { position: absolute; top: 455px; inset-inline-start: 755px; width: 51px; height: 265px; background: #fff; }

  /* 6) فريق القيادة */
  .s6 .card { top: 175px; width: 290px; height: 470px; border-radius: 36px; background: var(--card); }
  .s6 .card img { top: 15px; inset-inline-start: 16px; width: 257px; height: 276px; border-radius: 30px; object-fit: cover; }
  .s6 .card .h { top: %(S6H)spx; inset-inline-start: 20px; font-size: 22px; line-height: 29px; font-weight: 700; color: var(--blue); width: 250px; }
  .s6 .card .p { top: %(S6P)spx; inset-inline-start: 20px; font-size: 18px; line-height: 23px; width: 250px; }
  .s6 .card.grad135 .h, .s6 .card.grad135 .p { color: #fff; }

  /* 7) المؤشرات الرئيسية */
  .s7 .pa { %(S7PA)s width: 490px; }
  .s7 .kb { position: absolute; inset-inline-start: 0; width: 580px; height: 166px; border-start-end-radius: 24px; border-end-end-radius: 24px; color: #fff; }
  .s7 .kb > * { position: absolute; margin: 0; }
  .s7 .kb .h { top: %(S7H)spx; inset-inline-start: 113px; font-size: 20px; line-height: 24px; font-weight: 700; }
  .s7 .kb .n { top: %(S7N)spx; inset-inline-start: 113px; font-size: 50px; line-height: 56px; }
  .s7 .kb .ch { top: 123px; inset-inline-start: 116px; display: flex; align-items: center; gap: 12px; font-size: 17px; line-height: 20px; color: #DDDDDD; }
  .s7 .kb .sl { top: 48px; inset-inline-start: 268px; width: 1px; height: 88px; background: rgb(255 255 255 / .8); transform: rotate(19deg); }
  .s7 .kb .p { top: %(S7P)spx; inset-inline-start: 302px; font-size: 18px; line-height: 23px; width: 270px; }
  .s7 .q { position: absolute; width: 200px; height: 160px; }
  .s7 .q > * { position: absolute; margin: 0; inset-inline-start: 0; }
  .s7 .q .h { top: %(S7QH)spx; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--navy); white-space: nowrap; }
  .s7 .q .n { top: %(S7QN)spx; font-size: 48px; line-height: 56px; color: #000; }
  .s7 .q .ch { top: %(S7QC)spx; inset-inline-start: 123px; display: flex; align-items: center; gap: 11px; font-size: 18px; line-height: 20px; color: #D3D7E2; }
  .s7 .q .p { top: %(S7QP)spx; font-size: 18px; line-height: 23px; width: 175px; }

  /* 8) نظرة على المحفظة */
  .s8 .pa { %(S8PA)s width: 490px; }
  .dl { position: absolute; text-align: center; margin: 0; }
  .s8 .dv1 { font-size: 22px; line-height: 28px; font-weight: 700; }
  .s8 .dt { font-size: 20px; line-height: 25px; }
  .s8 .big { font-size: 60px; line-height: 66px; color: var(--blue); }

  /* 9) زخم المحفظة */
  .s9 .pa { %(S9PA)s width: 490px; }
  .s9 .n { font-size: 56px; line-height: 64px; }
  .s9 .sp { font-size: 18px; line-height: 23px; }
  .s9 .h { font-size: 22px; line-height: 28px; font-weight: 700; color: var(--navy); white-space: pre; }
  .s9 .p { font-size: 18px; line-height: 23px; width: 260px; }

  /* 10) فلسفة الاستثمار */
  .s10 .pa { %(S10PA)s width: 490px; }
  .s10 .n { %(S10N)s color: #fff; }
  .s10 .np { %(S10NP)s color: #fff; width: 190px; }
  .s10 .ic { position: absolute; top: 403px; width: 40px; height: 40px; }
  .s10 .ic svg { width: 40px; height: 40px; }
  .s10 .h { top: %(S10H)spx; font-size: 24px; line-height: 29px; font-weight: 700; color: var(--blue); width: 190px; }
  .s10 .p { top: %(S10P)spx; font-size: 18px; line-height: 22.5px; width: 180px; }

  /* 11) آلية الاستثمار */
  .s11 .pill { position: absolute; height: 46px; border-radius: 23px; color: #fff; font-size: 20px; line-height: 46px; text-align: center; box-shadow: 0 0 0 2px #D3D7E2, 0 0 0 12px #fff; }
  .s11 .pt { top: 186px; inset-inline-start: 436px; width: 432px; background: var(--navy); }
  .s11 .pb { top: 566px; inset-inline-start: 425px; width: 431px; background: var(--blue); }
  .s11 .sn { %(S11SN)s font-weight: 700; color: var(--blue); background: #fff; padding: 0 3px; }
  .s11 .h { top: %(S11H)spx; font-size: 22px; line-height: 29px; font-weight: 700; color: var(--navy); width: 180px; }
  .s11 .p { top: %(S11P)spx; font-size: 18px; line-height: 22.5px; width: 180px; }

  /* 12) القيمة المقترحة */
  .s12 .pa { %(S12PA)s width: 330px; }
  .s12 .vb { position: absolute; bottom: 0; border-start-start-radius: 40px; color: #fff; }
  .s12 .vb > * { position: absolute; margin: 0; inset-inline-start: 37px; }
  .s12 .vb .h { font-size: 26px; line-height: 32px; font-weight: 700; width: 210px; }
  .s12 .vb .p { font-size: 18px; line-height: 22.5px; width: 190px; }

  /* 13) الدروس والتطور */
  .s13 .pa { %(S13PA)s width: 300px; }
  .s13 .band { position: absolute; }
  .s13 .b1 { top: 0; inset-inline-start: 490px; width: 790px; height: 240px; background: linear-gradient(var(--to-end), #FFFFFF 18%%, #D1D8E2 100%%); }
  .s13 .b2 { top: 240px; inset-inline-start: 480px; width: 800px; height: 240px; background: linear-gradient(var(--to-end), #FFFFFF 2%%, #9FE0EB 60%%, #74D2E2 100%%); }
  .s13 .b3 { top: 480px; inset-inline-start: 400px; width: 880px; height: 240px; background: linear-gradient(var(--to-end), #F5F7FE 0%%, #D6E0FB 45%%, #AEC1F8 100%%); }
  .s13 .n { font-size: 48px; line-height: 54px; color: #fff; }
  .s13 .np { font-size: 18px; line-height: 23px; color: #fff; }
  .s13 .h { font-size: 22px; line-height: 29px; font-weight: 700; color: var(--navy); width: 220px; }
  .s13 .p { font-size: 18px; line-height: 22.5px; width: 320px; }

  /* 14) نظرة على الصندوق */
  .s14 .pa { %(S14PA)s width: 490px; }
  .s14 .gp { position: absolute; top: 0; inset-inline-start: 829px; width: 451px; height: 246px; background: var(--card); }
  .s14 .gp > * { position: absolute; margin: 0; }
  .s14 .pr { top: 205px; inset-inline-start: 23px; width: 74px; height: 9px; background: #fff; }
  .s14 .pr i { position: absolute; inset-block: 0; inset-inline-start: 0; width: 46px; background: var(--navy); }
  .s14 .hb { position: absolute; top: 282px; width: 219px; height: 57px; background: var(--navy); color: #fff; font-size: 20px; line-height: 57px; font-weight: 700; padding-inline-start: 17px; }
  .s14 .h { font-size: 20px; line-height: 25px; font-weight: 700; color: var(--navy); width: 220px; }
  .s14 .p { font-size: 18px; line-height: 23px; width: 240px; }
  .s14 .cdv { position: absolute; top: 480px; inset-inline-start: 111px; width: 234px; height: 1px; background: var(--cyan); }
  .s14 .bars { position: absolute; top: 350px; inset-inline-start: 392px; width: 420px; height: 305px; }

  /* 15) استراتيجية توزيع رأس المال */
  .s15 .ttl { inset-inline-start: 111px; }
  .s15 .n { font-size: 50px; line-height: 56px; }
  .s15 .np { font-size: 20px; line-height: 25px; width: 200px; }
  .s15 .card { top: 251px; width: 272px; height: 378px; border-radius: 32px; color: #fff; }
  .s15 .card .p { top: %(S15P)spx; inset-inline-start: 22px; width: 235px; font-size: 18px; line-height: 22.5px; }
  .s15 .card .ul { top: 272px; inset-inline-start: 22px; width: 114px; height: 3px; background: #fff; }
  .s15 .card .h { top: %(S15H)spx; inset-inline-start: 22px; font-size: 22px; line-height: 28px; font-weight: 700; }
  .s15 .c1 { background: var(--card); color: #243447; } .s15 .c1 .ul { background: var(--blue); } .s15 .c1 .h { color: var(--blue); }

  /* 16) تركيز الخطوات التالية */
  .s16 .ttl, .s17 .ttl, .s18 .ttl, .s20 .ttl { inset-inline-start: 111px; }
  .s16 .h { font-size: 26px; line-height: 32px; font-weight: 700; color: var(--blue); width: 200px; }
  .s16 .p { font-size: 20px; line-height: 25px; width: 200px; }

  /* 17) الجدول الزمني */
  .s17 .q { %(S17Q)s position: absolute; margin: 0; font-weight: 400; color: var(--card); white-space: nowrap; }
  html[lang="ar"] .s17 .q { font-size: 46px; }
  .s17 .yr { position: absolute; top: 298px; width: 151px; height: 52px; border-radius: 26px; color: #fff; font-size: 22px; line-height: 52px; text-align: center; letter-spacing: 4px; }
  html[lang="ar"] .s17 .yr { letter-spacing: 0; }
  .s17 .h { top: %(S17H)spx; font-size: 26px; line-height: 32px; font-weight: 700; color: var(--blue); width: 200px; }
  .s17 .p { top: %(S17P)spx; font-size: 20px; line-height: 25px; width: 200px; }

  /* 18) دراسة حالة */
  .s18 .pa { %(S18PA)s width: 490px; }
  .s18 .kp { position: absolute; top: 0; inset-inline-start: 855px; width: 405px; height: 663px; background: linear-gradient(var(--g45), #1BB5D0 10%%, #285BEB 100%%); border-start-end-radius: 40px; border-end-end-radius: 16px; border-end-start-radius: 120px; color: #fff; }
  .s18 .np { position: absolute; top: 263px; inset-inline-start: 437px; width: 406px; height: 457px; background: var(--navy); border-start-start-radius: 80px; border-start-end-radius: 16px; color: #fff; }
  .s18 .gp { position: absolute; top: 336px; inset-inline-start: 20px; width: 406px; height: 384px; background: var(--card); border-start-start-radius: 80px; border-start-end-radius: 40px; }
  .s18 .kp > *, .s18 .np > *, .s18 .gp > * { position: absolute; margin: 0; }
  .s18 .h26 { font-size: 26px; line-height: 32px; font-weight: 700; }
  .s18 .h22 { font-size: 22px; line-height: 28px; font-weight: 700; }
  .s18 .p20 { font-size: 20px; line-height: 25px; width: 260px; }
  .s18 .n { font-size: 50px; line-height: 56px; }

  /* 19) قصص النجاح */
  .s19 .card { width: 297px; height: 356px; border-radius: 26px; background: var(--card); }
  .s19 .card .qb { top: -30px; inset-inline-start: 191px; width: 107px; height: 100px; border-radius: 20px; background: #fff; border: 3px solid #D3D7E2; display: grid; place-items: center; }
  .s19 .qg { width: 50px; height: 40px; }
  html[dir="rtl"] .s19 .qg { transform: scaleX(-1); }
  .s19 .card .p { top: %(S19P)spx; inset-inline-start: 25px; width: 255px; font-size: 20px; line-height: 25.5px; }
  .s19 .card .av { top: 247px; inset-inline-start: 25px; width: 58px; height: 58px; }
  .s19 .card .av svg { width: 58px; height: 58px; }
  .s19 .card .nm { top: %(S19N)spx; inset-inline-start: 106px; font-size: 20px; line-height: 25px; font-weight: 700; color: var(--blue); }
  .s19 .card .rl { top: %(S19R)spx; inset-inline-start: 106px; font-size: 18px; line-height: 23px; }
  .s19 .card.grad135 { color: #fff; } .s19 .card.grad135 .nm { color: #fff; }

  /* 20) إخلاء المسؤولية */
  .s20 .pa { %(S20PA)s width: 660px; }
  .s20 .li { position: absolute; width: 330px; }
  .s20 .li b { position: absolute; top: 12px; inset-inline-start: 0; width: 12px; text-align: center; font-size: 18px; line-height: 23px; color: var(--cyan); }
  .s20 .li p { position: absolute; top: 0; inset-inline-start: 40px; width: 290px; font-size: 18px; line-height: 23px; }

  /* 21) الختام */
  .s21 .ty { %(S21TY)s font-weight: 700; color: var(--navy); white-space: nowrap; }
  .s21 .ty span { color: var(--blue); }
  html[lang="ar"] .s21 .ty { font-weight: 800; }
  .s21 .pa { %(S21PA)s width: 300px; color: #fff; }
  .s21 .logo { top: 95px; inset-inline-start: 930px; width: 58px; height: 63px; }
  .s21 .lgt { top: %(S21LG)spx; inset-inline-start: 1020px; }
  .s21 .ci { position: absolute; inset-inline-start: 583px; width: 34px; height: 34px; }
  .s21 .ci svg { width: 34px; height: 34px; }
  .s21 .cl { font-size: 20px; line-height: 25px; font-weight: 700; color: #000; }
  .s21 .cv { font-size: 18px; line-height: 23px; }""" % {
    'TTLT': top(116, 45, 57),
    'S1T1': at(65, 240, 57, 72), 'S1ST': at(65, 398, 29, 36), 'S1LG': top(558, 15, 19.5),
    'S1FN': at(829, 382, 20, 26), 'S1FT': at(829, 415, 18, 23), 'S1CN': at(829, 526, 20, 26), 'S1CT': at(829, 559, 18, 23),
    'S2H': top(297, 26, 32), 'S2P': top(382, 20, 24), 'S2N': top(524, 73, 80),
    'S3PA': at(113, 263, 20, 25), 'S3SH': top(401, 20, 24), 'S3SN': top(443, 50, 60), 'S3SP': top(505, 18, 23),
    'S3CH': top(72, 26, 32), 'S3CP': top(157, 20, 25),
    'S4ST': at(117, 296, 40, 51), 'S4PA': at(117, 443, 20, 25),
    'HCH': top(27, 20, 24), 'HCN': top(72, 50, 56), 'HCP': top(73, 18, 23),
    'S5PA': at(120, 263, 20, 25),
    'S6H': top(492 - 175, 22, 29), 'S6P': top(560 - 175, 18, 23),
    'S7PA': at(113, 212, 20, 25), 'S7H': top(299 - 277, 20, 24), 'S7N': top(343 - 277, 50, 56), 'S7P': top(344 - 277, 18, 23),
    'S7QH': top(177 - 150, 20, 24), 'S7QN': top(220 - 150, 48, 56), 'S7QC': 226 - 150, 'S7QP': top(281 - 150, 18, 23),
    'S8PA': at(113, 222, 20, 25), 'S9PA': at(113, 222, 20, 25),
    'S10PA': at(117, 263, 20, 25), 'S10N': at(949, 160, 58, 64), 'S10NP': at(949, 234, 18, 23),
    'S10H': top(476, 24, 29), 'S10P': top(543, 18, 22.5),
    'S11SN': at(0, 377, 58, 60), 'S11H': top(332, 22, 29), 'S11P': top(400, 18, 22.5),
    'S12PA': at(115, 344, 26, 32),
    'S13PA': at(113, 263, 20, 26), 'S14PA': at(111, 202, 20, 25),
    'S15P': top(322 - 251, 18, 22.5), 'S15H': top(563 - 251, 22, 28),
    'S17Q': at(0, 237, 58, 64), 'S17H': top(392, 26, 32), 'S17P': top(477, 20, 25),
    'S18PA': at(113, 200, 20, 25),
    'S19P': top(104, 20, 25.5), 'S19N': top(252, 20, 25), 'S19R': top(289, 18, 23),
    'S20PA': at(113, 214, 20, 25.5),
    'S21TY': at(65, 117, 50, 64), 'S21PA': at(211, 473, 20, 25.5), 'S21LG': top(112, 15, 19.5),
}


def A(x, cap, f, lh, cls, txt, tag='p', extra=''):
    """عنصر نصي مطلق بإحداثيات الإطار."""
    return '<%s class="a %s" style="top:%spx; inset-inline-start:%spx;%s">%s</%s>' % (tag, cls, top(cap, f, lh), x, extra, txt, tag)


def num(v):
    return '<bdi dir="ltr">%s</bdi>' % v


# ---------- الشرائح ----------
S1 = (deco(quad(795, 0, 327, 340, 'br', 'gBT'), quad(795, 720, 365, 380, 'tl', 'gTB'), quad(795, 720, 93, 97, 'tr', 'gH'),
           rings(1272, 374, [129, 178, 227], '#DCDCDC', 1))
      + '<h1 class="a t1">§T1§</h1><p class="a st">§ST§</p>' + LOGO + '<p class="lgt">§LG§</p>'
      + '<h2 class="a fn">§FN§</h2><p class="a ft">§FT§</p><h2 class="a cn">§CN§</h2><p class="a ct">§FT§</p>')

TR_DECO = lambda cx: deco(quad(cx, 0, 250, 250, 'br', 'gBT'), rings(cx, 0, [113, 155, 195], '#DCDCDC', 1))
S2 = (TR_DECO(1081) + '<h1 class="ttl" style="inset-inline-start:111px">§TOC§</h1>'
      + ''.join('<div class="col" style="top:0; inset-inline-start:%dpx"><h2 class="h">§HH2§</h2><p class="p">§IY2§</p><i class="ln"></i><span class="n">0%d</span></div>' % (x, i + 1)
                for i, x in enumerate([110, 334, 557, 781, 1004])))

CARD3 = lambda x, y, g: '<div class="card%s" style="top:%dpx; inset-inline-start:%dpx"><h2 class="h">§HH2§</h2><p class="p">§IYD§</p></div>' % (g, y, x)
S3 = ('<h1 class="ttl">§T3§</h1><p class="a pa">§PA§</p>'
      + '<div class="stat"><h3 class="a h sh" style="inset-inline-start:117px">§HH§</h3><p class="a num sn cy" style="inset-inline-start:117px">' + num('11<sup>%</sup>') + '</p><p class="a sp" style="inset-inline-start:117px">§IYD§</p></div>'
      + '<div class="stat"><h3 class="a h sh" style="inset-inline-start:375px">§HH§</h3><p class="a num sn bl" style="inset-inline-start:375px">' + num('11<sup>%</sup>') + '</p><p class="a sp" style="inset-inline-start:375px">§IYD§</p></div>'
      + CARD3(640, 95, '') + CARD3(931, 95, '') + CARD3(636, 380, '') + CARD3(927, 380, ' grad135'))

HC = lambda x, y, g, n: '<div class="hc%s" style="top:%dpx; inset-inline-start:%dpx"><h3 class="h">§HU§</h3><p class="n num">%s</p><p class="p">§IYS§</p></div>' % (g, y, x, num(n))
BL_DECO = deco(quad(98, 720, 248, 248, 'tl', 'gTB'), rings(98, 720, [114, 157, 195], '#DCDCDC', 1))
S4 = (BL_DECO + '<h1 class="ttl">§T4§</h1><h2 class="a stm">§STM§</h2><i class="dv" style="top:411px; inset-inline-start:117px; width:153px"></i><p class="a pa">§PA4§</p>'
      + HC(640, 111, '', '120<sup>+</sup>') + HC(640, 286, ' gradH', '91<sup>%</sup>') + HC(640, 462, '', '$4.5M'))


def bar5(cls, n, ncap, x0, pcap):
    """شريط أفقي ممتد إلى حافة الإطار: الرقم والنص بإحداثيات نسبية."""
    y = {'r1': 50, 'r2': 258, 'r3': 467}[cls]
    left = {'r1': 648, 'r2': 723, 'r3': 806}[cls]
    return ('<div class="bar5 %s"><p class="n num" style="top:%spx; inset-inline-start:%dpx">%s</p><p class="p" style="top:%spx; inset-inline-start:%dpx">§IYS§</p></div>'
            % (cls, top(ncap - y, 52, 58), x0 - left, num(n), top(pcap - y, 20, 25), x0 - left))


S5 = (deco(quad(755, 720, 290, 290, 'tl', 'gTB'), rings(755, 720, [130, 183, 232], '#DCDCDC', 1))
      + '<i class="gap"></i><h1 class="ttl">§T5§</h1><p class="a pa">§PA§</p>'
      + A(117, 371, 24, 32, 'hh', '§HP§') + A(117, 414, 20, 25, 'tp', '§IYS§') + '<i class="dv" style="top:496px; inset-inline-start:117px; width:153px"></i>'
      + A(121, 536, 24, 32, 'hh', '§HP§') + A(121, 578, 20, 25, 'tp', '§IYS§')
      + bar5('r1', '<sup>+</sup>$50<small>M</small>', 93, 733, 167) + bar5('r2', '25K<sup>+</sup>', 296, 807, 370) + bar5('r3', '95<sup>%</sup>', 498, 888, 573))
S5 = S5.replace('class="bar5 r1"', 'class="bar5 r1" style="width:632px; top:50px; height:197px"').replace(
    'class="bar5 r2"', 'class="bar5 r2" style="width:557px; top:258px; height:197px"').replace(
    'class="bar5 r3"', 'class="bar5 r3" style="width:474px; top:467px; height:195px"')

S6 = (deco(quad(995, 720, 273, 275, 'tr', 'gTL'), rings(995, 720, [125, 172, 220], '#DCDCDC', 1))
      + '<h1 class="ttl">§T6§</h1>'
      + ''.join('<div class="card%s" style="inset-inline-start:%dpx"><img src="/templates/freeform/sl-investor-presentation/assets/leader-%d.jpg" alt="§ALT§"><h2 class="h">§NP§</h2><p class="p">§RD§</p></div>'
                % (' grad135' if i == 0 else '', x, i + 1) for i, x in enumerate([116, 442, 769])))


def cross():
    """الحدود المتقاطعة بين أرباع المؤشرات: أربعة أشكال L بزوايا مدوّرة تتلاشى أطرافها."""
    out = ''
    for (xv, xe, dx, sy, ey, sgn) in [(928, 760, -1, 145, 350, 1), (954, 1125, 1, 145, 350, 1), (928, 760, -1, 585, 374, -1), (954, 1125, 1, 585, 374, -1)]:
        r = 30
        cy = ey - sgn * r
        vg = 'gFadeV' if sgn == 1 else 'gFadeVr'
        hg = 'gFadeH' if dx == -1 else 'gFadeHr'
        out += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="url(#%s)" stroke-width="2.4"/>' % (xv, sy, xv + 0.01, cy, vg)
        out += '<path d="M%d,%d Q%d,%d %d,%d" fill="none" stroke="#B9CDEA" stroke-width="2.4"/>' % (xv, cy, xv, ey, xv + dx * r, ey)
        out += '<line x1="%d" y1="%d" x2="%d" y2="%s" stroke="url(#%s)" stroke-width="2.4"/>' % (xv + dx * r, ey, xe, ey + 0.01, hg)
    return out


def kb(y, bg, icon):
    sl_top = 48
    return ('<div class="kb" style="top:%dpx; background:%s"><h3 class="h">§HH§</h3><p class="n num">%s</p><p class="ch">%s<span>%s</span></p><i class="sl"></i><p class="p">§IYS§</p></div>'
            % (y, bg, num('91<sup>%</sup>'), icon, num('3%')))


def q7(x, y, n, icon, pdy=0):
    # pdy: إزاحة النص في الصف السفلي (في الأصل أبعد قليلًا عن الرقم)
    return ('<div class="q" style="top:%dpx; inset-inline-start:%dpx"><h3 class="h">§HH§</h3><p class="n num">%s</p><p class="ch">%s<span>%s</span></p><p class="p" style="margin-top:%dpx">§IYD§</p></div>'
            % (y, x, num(n + '<sup>%</sup>'), icon, num('3%'), pdy))


S7 = (deco(cross()) + '<h1 class="ttl">§T7§</h1><p class="a pa">§PA§</p>' + kb(277, 'var(--navy)', UP) + kb(462, 'var(--cyan)', DOWN)
      + q7(707, 150, '11', UP) + q7(996, 150, '39', DOWN) + q7(707, 411, '22', UP, 9) + q7(996, 411, '27', DOWN, 9))


def dl(cx, cap, f, lh, w, cls, txt):
    return '<p class="dl %s" style="top:%spx; inset-inline-start:%spx; width:%dpx">%s</p>' % (cls, top(cap, f, lh), cx - w // 2, w, txt)


S8 = ('<svg class="deco" id="donut-portfolio" viewBox="0 0 1280 720" aria-hidden="true"></svg>'
      + '<h1 class="ttl">§T8§</h1><p class="a pa">§PA§</p>'
      + HC(108, 327, '', '120<sup>+</sup>') + HC(108, 503, ' gradH', '91<sup>%</sup>')
      + dl(1100, 236, 22, 28, 120, 'dv1 bl', num('14.3%')) + dl(1098, 277, 20, 25, 160, 'dt k', '§ITH§')
      + dl(877, 321, 22, 28, 120, 'dv1 wh', num('24.3%')) + dl(832, 372, 20, 25, 160, 'dt wh', '§ITH§')
      + dl(810, 583, 22, 28, 120, 'dv1 wh', num('44.3%')) + dl(810, 634, 20, 25, 160, 'dt wh', '§ITH§')
      + dl(1046, 472, 60, 66, 260, 'big num', num('$5.3B')) + dl(1045, 545, 20, 25, 260, 'dt k', '§IYD§'))
S8 = S8.replace('<div class="hc"', '<div class="hc s8c"', 1)

NODE = lambda cx, cy: '<circle cx="%d" cy="%d" r="23" fill="url(#gNodeO)"/><circle cx="%d" cy="%d" r="17" fill="url(#gNodeI)"/>' % (cx, cy, cx, cy)
S9 = (deco('<path d="M0,585 H490 C503,585 514,580 521,571 L925,0" fill="none" stroke="#DCDCDC" stroke-width="1.6"/>',
           NODE(803, 173), NODE(698, 321), NODE(594, 469),
           '<polygon points="113,342 143,342 128,317" fill="#1BB5D0"/><polygon points="109,475 139,475 124,450" fill="#1BB5D0"/>',
           '<circle cx="1062" cy="712" r="220" fill="none" stroke="#3A62E0" stroke-width="1.2"/><circle cx="1062" cy="712" r="175" fill="none" stroke="#1BB5D0" stroke-width="1.2"/><circle cx="1062" cy="712" r="127" fill="none" stroke="#DCDCDC" stroke-width="1.2"/>')
      + '<h1 class="ttl">§T9§</h1><p class="a pa">§PA§</p>'
      + A(176, 313, 56, 64, 'n num bl', num('97.45<sup>%</sup>')) + A(175, 382, 18, 23, 'sp', '§IYH§')
      + A(172, 447, 56, 64, 'n num cy', num('$3.5B')) + A(171, 516, 18, 23, 'sp', '§IYH§')
      + A(826, 214, 22, 28, 'h', '§IH2§', 'h2') + A(826, 253, 18, 23, 'p', '§IYS§')
      + A(725, 372, 22, 28, 'h', '§IH2§', 'h2') + A(725, 411, 18, 23, 'p', '§IYS§')
      + A(617, 528, 22, 28, 'h', '§IH2§', 'h2') + A(617, 567, 18, 23, 'p', '§IYS§'))

BLOB10 = ('<path d="M940,38 H1075 C1118,38 1140,22 1168,0 H1280 V14 C1228,30 1190,70 1181,128 L1173,272 C1173,318 1140,352 1093,352 H940 '
          'C894,352 860,318 860,272 V118 C860,72 894,38 940,38 Z" fill="url(#gTL)"/>'
          '<polygon points="888,188 917,188 902.5,165" fill="#6FD8EC"/>')
S10 = (deco(BLOB10) + '<h1 class="ttl">§T10§</h1><p class="a pa">§PA§</p>'
       + '<p class="a n num">' + num('97.45<sup>%</sup>') + '</p><p class="a np">§IYD§</p>'
       + '<i class="dv" style="top:375px; inset-inline-start:117px; width:1053px"></i>'
       + ''.join('<span class="ic" style="inset-inline-start:%dpx">%s</span><h2 class="a h" style="inset-inline-start:%dpx">§IH3§</h2><p class="a p" style="inset-inline-start:%dpx">§IYS2§</p>'
                 % (ix, ICONS[ic], x, x) for ix, ic, x in [(116, 'pie', 118), (342, 'bars', 339), (555, 'umbrella', 559), (780, 'bank', 780), (1003, 'boxes', 1000)]))

CHEV = lambda x, y, c, d: ''.join('<polyline points="%d,%d %d,%d %d,%d" fill="none" stroke="%s" stroke-width="5"/>' % (x + i * 15, y, x + i * 15 + d * 12, y + 13, x + i * 15, y + 26, c) for i in range(3))
ARR = lambda cx: '<circle cx="%d" cy="398" r="13.5" fill="none" stroke="#1BB5D0" stroke-width="1.8"/><path d="M%d,398 H%d M%d,392.5 L%d,398 L%d,403.5" fill="none" stroke="#1BB5D0" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>' % (cx, cx - 7, cx + 6, cx + 1, cx + 6.5, cx + 1)
S11 = (deco('<rect x="116" y="209" width="1054" height="379" rx="45" fill="none" stroke="#D3D7E2" stroke-width="2.5"/>',
            '<rect x="910" y="195" width="80" height="30" fill="#fff"/>' + CHEV(930, 197, '#0F2C4A', 1),
            '<rect x="323" y="574" width="74" height="30" fill="#fff"/>' + CHEV(370, 575, '#285BEB', -1),
            '<circle cx="287" cy="397" r="128" fill="none" stroke="#E6E6E6" stroke-width="4"/><circle cx="643" cy="397" r="128" fill="none" stroke="#E6E6E6" stroke-width="4"/><circle cx="997" cy="394" r="128" fill="none" stroke="#E6E6E6" stroke-width="4"/>',
            ARR(455), ARR(817))
       + '<h1 class="ttl">§T11§</h1><p class="pill pt">§ITX§</p><p class="pill pb">§ITX§</p>'
       + ''.join('<span class="a sn" style="inset-inline-start:%dpx">%d</span><h2 class="a h" style="inset-inline-start:%dpx">§IH3§</h2><p class="a p" style="inset-inline-start:%dpx">§IYS2§</p>'
                 % (nx, i + 1, x, x) for i, (nx, x) in enumerate([(142, 219), (496, 565), (859, 918)])))
S11 = S11.replace('class="a sn" style="', 'class="a sn" style="top:%spx; font-size:58px; line-height:60px; ' % top(377, 58, 60))


def vb(x, y, w, bg, hcap):
    return ('<div class="vb" style="top:%dpx; inset-inline-start:%dpx; width:%dpx; background:%s"><h2 class="h" style="top:%spx">§IH3§</h2><p class="p" style="top:%spx">§IYS2§</p></div>'
            % (y, x, w, bg, top(hcap - y, 26, 32), top(555 - y, 18, 22.5)))


S12 = (BL_DECO + '<h1 class="ttl">§T12§</h1><p class="a pa">§PA12§</p>'
       + vb(459, 284, 252, 'var(--navy)', 381) + vb(711, 209, 253, 'var(--cyan)', 328) + vb(964, 133, 316, 'var(--blue)', 261))
S12 = S12.replace('<div class="vb" style="top:284px', '<div class="vb" style="height:436px; top:284px').replace(
    '<div class="vb" style="top:209px', '<div class="vb" style="height:511px; top:209px').replace(
    '<div class="vb" style="top:133px', '<div class="vb" style="height:587px; top:133px')

BLOB13 = ('<path d="M0,412 C18,382 50,361 100,361 H403 Q443,361 443,401 V598 C443,668 398,720 318,720 H0 Z" fill="url(#gTL)"/>')
S13 = ('<i class="band b1"></i><i class="band b2"></i><i class="band b3"></i>' + deco(BLOB13)
       + '<h1 class="ttl">§T13§</h1><p class="a pa">§PA13§</p>'
       + A(117, 397, 48, 54, 'n num', num('300<sup>+</sup>')) + A(116, 461, 18, 23, 'np', '§IYH§')
       + A(117, 538, 48, 54, 'n num', num('2.5K<sup>+</sup>')) + A(116, 602, 18, 23, 'np', '§IYH§')
       + ''.join(A(565, hc, 22, 29, 'h', '§IYH2§', 'h2') + A(818, pc, 18, 22.5, 'p', '§KP§') for hc, pc in [(135, 139), (349, 352), (535, 537)]))

S14 = ('<i class="gp"></i>'
       + '<h1 class="ttl">§T14§</h1><p class="a pa">§PA§</p>'
       + '<div class="gp"><h3 style="top:%spx; inset-inline-start:17px; font-size:20px; line-height:24px; font-weight:700; color:#111">§HH§</h3>' % top(99, 20, 24)
       + '<p class="num nv" style="top:%spx; inset-inline-start:20px; font-size:48px; line-height:54px">%s</p><i class="pr"><i></i></i>' % (top(154, 48, 54), num('12<sup>%</sup>'))
       + '<p style="top:%spx; inset-inline-start:125px; font-size:18px; line-height:23px; width:300px">§IYS§</p></div>' % top(153, 18, 23)
       + A(111, 325, 20, 25, 'h', '§HP2§', 'h2') + A(111, 384, 18, 23, 'p', '§IYS3§') + '<i class="cdv"></i>'
       + A(111, 541, 20, 25, 'h', '§HP2§', 'h2') + A(111, 600, 18, 23, 'p', '§IYS3§')
       + '<p class="hb" style="inset-inline-start:392px">§HH§</p><p class="hb" style="inset-inline-start:829px">§HH§</p>'
       + '<svg class="bars" id="bars-fund" viewBox="0 0 420 305" aria-hidden="true"></svg>'
       + '<svg class="deco" id="donut-fund" viewBox="0 0 1280 720" aria-hidden="true"></svg>'
       + dl(993, 495, 48, 54, 200, 'num nv', num('23<sup>%</sup>')))
S14 = S14.replace('<i class="gp"></i>', '', 1)
S14 = S14.replace('<p class="dl num nv"', '<p class="dl num nv" style2', 1).replace('style2 style="', 'style="font-size:48px; line-height:54px; ')

S15 = (TR_DECO(1035) + '<h1 class="ttl">§T15§</h1>'
       + A(111, 273, 50, 56, 'n num bl', num('97%')) + A(111, 362, 20, 25, 'np', '§IYD§')
       + A(111, 477, 50, 56, 'n num cy', num('$3.5B')) + A(111, 567, 20, 25, 'np', '§IYD§')
       + ''.join('<div class="card %s" style="inset-inline-start:%dpx%s"><p class="p">§PA15§</p><i class="ul"></i><h2 class="h">§HH§</h2></div>' % (c, x, bg)
                 for c, x, bg in [('c1', 341, ''), ('c2', 629, '; background:var(--cyan)'), ('c3', 917, '; background:var(--blue)')]))

S16 = (deco('<rect x="141" y="395" width="266" height="325" fill="url(#gCol)"/><rect x="673" y="395" width="267" height="325" fill="url(#gCol)"/>',
            '<path d="M141,376 V720 M407,297 V505 M673,322 V720 M940,284 V490" stroke="#D9D9D9" stroke-width="1.2"/>',
            '<path d="M0,349 C60,351 100,355 141,353 C195,342 290,276 407,274 C480,270 540,322 600,320 C635,319 655,310 673,299 C722,270 772,232 830,232 '
            'C880,232 905,255 943,261 C982,267 1010,268 1045,248 C1125,200 1200,130 1280,60" fill="none" stroke="#D3D7E2" stroke-width="3"/>',
            ''.join('<circle cx="%d" cy="%d" r="23" fill="url(#gRing)"/><circle cx="%d" cy="%d" r="11" fill="#fff"/>' % (x, y, x, y) for x, y in [(141, 353), (407, 274), (673, 299), (943, 261)]))
       + '<h1 class="ttl">§T16§</h1>'
       + ''.join(A(x, hc, 26, 32, 'h', '§HH2§', 'h2') + A(x, pc, 20, 25, 'p', '§IY2§') for x, hc, pc in [(165, 438, 522), (437, 365, 449), (703, 365, 449), (970, 313, 396)]))

S17 = (TR_DECO(1081) + deco('<line x1="0" y1="329.5" x2="1280" y2="329.5" stroke="#D9D9D9" stroke-width="1"/>') + '<h1 class="ttl">§T17§</h1>'
       + ''.join('<p class="q" style="inset-inline-start:%dpx">§Q%d§</p><p class="yr gradH" style="inset-inline-start:%dpx">§YR§</p><h2 class="a h" style="inset-inline-start:%dpx">§HH2§</h2><p class="a p" style="inset-inline-start:%dpx">§IY2§</p>'
                 % (qx, i, px, hx, hx) for i, (qx, px, hx) in enumerate([(119, 120, 120), (389, 389, 389), (662, 658, 660), (934, 927, 932)])))

S18 = ('<h1 class="ttl">§T18§</h1><p class="a pa">§PA§</p>'
       + '<div class="kp"><h2 class="h26" style="top:%spx; inset-inline-start:65px">§KB§</h2>' % top(162, 26, 32)
       + '<p class="n num" style="top:%spx; inset-inline-start:65px">%s</p>' % (top(233, 50, 56), num('97%'))
       + '<p class="p20" style="top:%spx; inset-inline-start:65px">§IYD§</p>' % top(320, 20, 25)
       + '<p class="n num" style="top:%spx; inset-inline-start:65px">%s</p>' % (top(438, 50, 56), num('$3.5B'))
       + '<p class="p20" style="top:%spx; inset-inline-start:65px">§IYD§</p></div>' % top(525, 20, 25)
       + '<div class="np"><h2 class="h26" style="top:%spx; inset-inline-start:71px; color:var(--cyan)">§PS§</h2>' % top(330 - 263, 26, 32)
       + '<h3 class="h22" style="top:%spx; inset-inline-start:72px">§HH§</h3>' % top(400 - 263, 22, 28)
       + '<p class="p20" style="top:%spx; inset-inline-start:72px">§IYD§</p>' % top(437 - 263, 20, 25)
       + '<h3 class="h22" style="top:%spx; inset-inline-start:72px">§HH§</h3>' % top(535 - 263, 22, 28)
       + '<p class="p20" style="top:%spx; inset-inline-start:72px">§IYD§</p></div>' % top(573 - 263, 20, 25)
       + '<div class="gp"><h2 class="h26" style="top:%spx; inset-inline-start:96px; color:var(--navy); width:240px">§PST§</h2>' % top(389 - 336, 26, 32)
       + '<p style="top:%spx; inset-inline-start:96px; font-size:22px; line-height:29px; width:240px">§IYS2§</p></div>' % top(492 - 336, 22, 29))


def card19(x, y, g):
    return ('<div class="card%s" style="top:%dpx; inset-inline-start:%dpx"><span class="qb">%s</span><p class="p">§TST§</p><span class="av">%s</span><h3 class="nm">§NH§</h3><p class="rl">§RC§</p></div>'
            % (g, y, x, QUOTE, PERSON))


S19 = (deco(quad(1035, 720, 245, 265, 'tr', 'gTL'), rings(1035, 720, [128, 175, 220], '#DCDCDC', 1))
       + '<h1 class="ttl">§T19§</h1>' + card19(111, 303, ' grad135') + card19(486, 232, '') + card19(858, 126, ''))

S20 = (deco(quad(1034, 0, 283, 283, 'br', 'gBT'), rings(1034, 0, [128, 176, 219], '#DCDCDC', 1),
            quad(1034, 472, 180, 186, 'tl', 'gTB'), quad(1034, 472, 238, 248, 'br', 'gTL'))
       + '<h1 class="ttl">§T20§</h1><p class="a pa">§PA20§</p>'
       + ''.join('<div class="li" style="top:%spx; inset-inline-start:%dpx"><b>%d</b><p>§IYS§</p></div>' % (top(cap, 18, 23), x, i + 1)
                 for i, (x, cap) in enumerate([(113, 334), (113, 410), (113, 485), (113, 561), (506, 334), (506, 410), (506, 485), (506, 561)])))

S21 = (deco(quad(539, 0, 238, 248, 'br', 'gBT'), quad(539, 720, 454, 472, 'tl', 'gTB'), quad(1169, 720, 284, 284, 'tr', 'gTL'),
            rings(1169, 720, [128, 175, 220], '#DCDCDC', 1))
       + '<h1 class="a ty">§TY1§<br><span>§TY2§</span></h1><p class="a pa">§PA13§</p>'
       + LOGO + '<p class="lgt">§LG§</p>'
       + ''.join('<span class="ci" style="top:%dpx">%s</span>' % (y, ICONS[ic]) for y, ic in [(298, 'mail'), (412, 'phone'), (529, 'globe')])
       + ''.join(A(650, lc, 20, 25, 'cl', '§%s§' % k, 'h2') + A(650, vc, 18, 23, 'cv', '§YT§') for k, lc, vc in [('EM', 307, 344), ('CO', 422, 459), ('WB', 540, 577)])
       + '<i class="dv" style="top:389px; inset-inline-start:580px; width:197px"></i><i class="dv" style="top:506px; inset-inline-start:580px; width:197px"></i>')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21]

# ---------- الرسوم من chart-data ----------
JSON_BLOCKS = {'chart-data': {
    'en': {'portfolio': {'start': -6, 'values': [10, 8.9, 57.2, 23.9], 'colors': ['#D3D7E2', '#1BB5D0', '#0F2C4A', '#285BEB']},
           'fund': {'start': 0, 'values': [64.1, 25, 10.9], 'colors': ['#0F2C4A', '#1BB5D0', '#D3D7E2']},
           'bars': {'max': 12, 'step': 3, 'labels': ['Item 1', 'Item 2', 'Item 3'],
                    'series': [{'color': '#0F2C4A', 'values': [4.3, 2.5, 3.5]}, {'color': '#1BB5D0', 'values': [2.4, 4.4, 1.8]}, {'color': '#D3D7E2', 'values': [2.0, 2.0, 3.0]}]}},
    'ar': {'portfolio': {'start': -6, 'values': [10, 8.9, 57.2, 23.9], 'colors': ['#D3D7E2', '#1BB5D0', '#0F2C4A', '#285BEB']},
           'fund': {'start': 0, 'values': [64.1, 25, 10.9], 'colors': ['#0F2C4A', '#1BB5D0', '#D3D7E2']},
           'bars': {'max': 12, 'step': 3, 'labels': ['العنصر 1', 'العنصر 2', 'العنصر 3'],
                    'series': [{'color': '#0F2C4A', 'values': [4.3, 2.5, 3.5]}, {'color': '#1BB5D0', 'values': [2.4, 4.4, 1.8]}, {'color': '#D3D7E2', 'values': [2.0, 2.0, 3.0]}]}},
}}

EXTRA_SCRIPT = """  // الرسوم: حلقتان (تنعكسان مع svg.deco) وأعمدة مكدّسة تُرسم بإحداثيات منعكسة للعربية
  var CD = JSON.parse(document.getElementById('chart-data').textContent), NS = 'http://www.w3.org/2000/svg';
  function el(tag, attrs, parent) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); parent.appendChild(e); return e; }
  function donut(id, d, cx, cy, R, r) {
    var svg = document.getElementById(id); if (!svg) return; svg.innerHTML = '';
    var tot = d.values.reduce(function (a, b) { return a + b; }, 0), a0 = d.start;
    function pt(a, rad) { var t = (a - 90) * Math.PI / 180; return (cx + rad * Math.cos(t)).toFixed(2) + ',' + (cy + rad * Math.sin(t)).toFixed(2); }
    d.values.forEach(function (v, i) {
      var a1 = a0 + v / tot * 360, big = (a1 - a0) > 180 ? 1 : 0;
      el('path', { d: 'M' + pt(a0, R) + ' A' + R + ',' + R + ' 0 ' + big + ' 1 ' + pt(a1, R) + ' L' + pt(a1, r) + ' A' + r + ',' + r + ' 0 ' + big + ' 0 ' + pt(a0, r) + ' Z', fill: d.colors[i] }, svg);
      a0 = a1;
    });
  }
  donut('donut-portfolio', CD.portfolio, 1050, 521, 328, 184);
  donut('donut-fund', CD.fund, 993, 511, 150, 91);
  (function bars() {
    var svg = document.getElementById('bars-fund'), d = CD.bars; if (!svg) return; svg.innerHTML = '';
    var W = 420, X = function (x) { return RTL ? W - x : x; }, base = 266, k = 250 / d.max;
    for (var v = 0; v <= d.max; v += d.step) {
      var y = base - v * k;
      el('line', { x1: X(40), x2: X(414), y1: y, y2: y, stroke: '#D9D9D9', 'stroke-width': 1 }, svg);
      var t = el('text', { x: X(24), y: y + 5, 'text-anchor': RTL ? 'start' : 'end', 'font-size': 15, fill: '#595959' }, svg); t.textContent = v;
    }
    d.labels.forEach(function (lab, i) {
      var cx = 103 + i * 124, acc = 0;
      d.series.forEach(function (s) {
        var h = s.values[i] * k; el('rect', { x: X(cx) - 25, y: base - (acc + s.values[i]) * k, width: 50, height: h, fill: s.color }, svg); acc += s.values[i];
      });
      var t = el('text', { x: X(cx), y: base + 29, 'text-anchor': 'middle', 'font-size': 15, fill: '#595959' }, svg); t.textContent = lab;
    });
  })();"""

STR = {
    'en': {
        'T1': 'INVESTOR<br>PRESENTATION', 'ST': 'PRESENTATION TEMPLATE', 'LG': 'YOUR COMPANY<br>LOGO HERE',
        'FN': 'Fund Name', 'FT': 'Insert your desired<br>text here.', 'CN': 'Confidential Note',
        'TOC': 'Table of Contents', 'HH2': 'Heading<br>Here', 'IY2': 'Insert your<br>desired text here.',
        'T3': 'Introduction &amp;<br>Executive Summary', 'PA': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'HH': 'Heading Here', 'IYD': 'Insert your desired<br>text here.',
        'PA4': 'Insert your desired text here. This is a sample<br>text. A brief statement about your topic.', 'IYS3': 'Insert your desired text<br>here. This is a sample text.',
        'T4': 'About<br>Our Company', 'STM': 'Insert your heading<br>statement here.', 'HU': 'Heading Here',
        'IYS': 'Insert your desired text here.<br>This is a sample text.',
        'T5': 'Track Record<br>Highlights', 'HP': 'Heading Placeholder',
        'T6': 'Our Leadership Team', 'NP': 'Name<br>Placeholder', 'RD': 'Role description here', 'ALT': 'Leadership team member photo',
        'T7': 'Key Metrics', 'T8': 'Portfolio Overview', 'ITH': 'Insert text<br>here',
        'T9': 'Portfolio Traction', 'IYH': 'Insert your desired text here.', 'IH2': 'Insert  heading here',
        'T10': 'Investment<br>Philosophy', 'IH3': 'Insert<br>heading here', 'IYS2': 'Insert your desired<br>text here. This is a<br>sample text.',
        'T11': 'Investment Process', 'ITX': 'Insert text here',
        'T12': 'Value Proposition', 'PA12': 'Insert your desired text<br>here. This is a sample text.<br>A brief statement about<br>your topic.',
        'T13': 'Learnings &amp;<br>Evolution', 'PA13': 'Insert your desired text here.<br>This is a sample text. A brief<br>statement about your topic.',
        'IYH2': 'Insert your<br>heading here', 'KP': 'Insert your desired text here. This is<br>a sample text. A brief statement<br>about your key point.',
        'T14': 'Fund Overview', 'HP2': 'Heading<br>Placeholder',
        'T15': 'Capital Allocation Strategy', 'PA15': 'Insert your desired text<br>here. This is a sample text.<br>A brief statement about<br>your topic.',
        'T16': 'Next Steps Focus', 'T17': 'Investment Timeline', 'Q0': 'Q4', 'Q1': 'Q1', 'Q2': 'Q2', 'Q3': 'Q3', 'YR': 'YEAR',
        'T18': 'Case Study Sample', 'KB': 'Key Benefits', 'PS': 'Proposed Solutions', 'PST': 'Problem<br>Statement',
        'T19': 'Our Success Story<br>from Our Clients', 'TST': 'Insert your client<br>testimonial here. Insert<br>desired text here. This is<br>a sample text.',
        'NH': 'Name Here', 'RC': 'Role/Company',
        'T20': 'Legal Disclaimer',
        'PA20': 'Insert your desired text here. This is a sample text. A brief<br>statement about your topic. Insert your desired text here. This is a<br>sample text. A brief statement about your topic.',
        'TY1': 'Thank You', 'TY2': 'Connect With Us', 'EM': 'Email', 'CO': 'Contact', 'WB': 'Website', 'YT': 'Insert your text here',
    },
    'ar': {
        'T1': 'عرض<br>المستثمرين', 'ST': 'قالب عرض تقديمي', 'LG': 'شعار شركتك<br>هنا',
        'FN': 'اسم الصندوق', 'FT': 'أدخل النص المطلوب<br>هنا.', 'CN': 'ملاحظة سرية',
        'TOC': 'جدول المحتويات', 'HH2': 'عنوان<br>هنا', 'IY2': 'أدخل النص<br>المطلوب هنا.',
        'T3': 'المقدمة<br>والملخص التنفيذي', 'PA': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'HH': 'عنوان هنا', 'IYD': 'أدخل النص المطلوب<br>هنا.',
        'PA4': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.', 'IYS3': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'T4': 'نبذة<br>عن شركتنا', 'STM': 'أدخل عبارة العنوان<br>هنا.', 'HU': 'عنوان هنا',
        'IYS': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'T5': 'أبرز إنجازات<br>السجل', 'HP': 'عنوان نائب',
        'T6': 'فريق القيادة', 'NP': 'اسم<br>نائب', 'RD': 'وصف الدور هنا', 'ALT': 'صورة عضو فريق القيادة',
        'T7': 'المؤشرات الرئيسية', 'T8': 'نظرة عامة على المحفظة', 'ITH': 'أدخل النص<br>هنا',
        'T9': 'زخم المحفظة', 'IYH': 'أدخل النص المطلوب هنا.', 'IH2': 'أدخل العنوان هنا',
        'T10': 'فلسفة<br>الاستثمار', 'IH3': 'أدخل<br>العنوان هنا', 'IYS2': 'أدخل النص المطلوب<br>هنا. هذا نص<br>توضيحي.',
        'T11': 'آلية الاستثمار', 'ITX': 'أدخل النص هنا',
        'T12': 'القيمة المقترحة', 'PA12': 'أدخل النص المطلوب<br>هنا. هذا نص توضيحي.<br>عبارة موجزة عن<br>موضوعك.',
        'T13': 'الدروس<br>والتطور', 'PA13': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي. عبارة<br>موجزة عن موضوعك.',
        'IYH2': 'أدخل<br>عنوانك هنا', 'KP': 'أدخل النص المطلوب هنا. هذا<br>نص توضيحي. عبارة موجزة<br>عن فكرتك الرئيسية.',
        'T14': 'نظرة عامة على الصندوق', 'HP2': 'عنوان<br>نائب',
        'T15': 'استراتيجية توزيع رأس المال', 'PA15': 'أدخل النص المطلوب<br>هنا. هذا نص توضيحي.<br>عبارة موجزة عن<br>موضوعك.',
        'T16': 'محاور الخطوات التالية', 'T17': 'الجدول الزمني للاستثمار', 'Q0': 'الربع 4', 'Q1': 'الربع 1', 'Q2': 'الربع 2', 'Q3': 'الربع 3', 'YR': 'السنة',
        'T18': 'نموذج دراسة حالة', 'KB': 'الفوائد الرئيسية', 'PS': 'الحلول المقترحة', 'PST': 'بيان<br>المشكلة',
        'T19': 'قصة نجاحنا<br>من عملائنا', 'TST': 'أدخل شهادة عميلك<br>هنا. أدخل النص<br>المطلوب هنا. هذا<br>نص توضيحي.',
        'NH': 'الاسم هنا', 'RC': 'الدور/الشركة',
        'T20': 'إخلاء المسؤولية القانونية',
        'PA20': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة<br>عن موضوعك. أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'TY1': 'شكرًا لكم', 'TY2': 'تواصلوا معنا', 'EM': 'البريد الإلكتروني', 'CO': 'الهاتف', 'WB': 'الموقع الإلكتروني', 'YT': 'أدخل نصك هنا',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'finance', 'icon': '💼',
    'name': 'عرض المستثمرين', 'nameEn': 'Investor Presentation',
    'description': '21 شريحة لعرض المستثمرين: الشركة والسجل والفريق والمؤشرات والمحفظة والصندوق ودراسة حالة وإخلاء مسؤولية',
    'descriptionEn': '21 investor slides: company, track record, team, metrics, portfolio, fund, case study and disclaimer',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'المقدمة والملخص التنفيذي', 'titleEn': 'Introduction & Executive Summary', 'needsData': True},
        {'title': 'نبذة عن شركتنا', 'titleEn': 'About Our Company', 'needsData': True},
        {'title': 'أبرز إنجازات السجل', 'titleEn': 'Track Record Highlights', 'needsData': True},
        {'title': 'فريق القيادة', 'titleEn': 'Our Leadership Team'},
        {'title': 'المؤشرات الرئيسية', 'titleEn': 'Key Metrics', 'needsData': True},
        {'title': 'نظرة عامة على المحفظة', 'titleEn': 'Portfolio Overview', 'needsData': True},
        {'title': 'زخم المحفظة', 'titleEn': 'Portfolio Traction', 'needsData': True},
        {'title': 'فلسفة الاستثمار', 'titleEn': 'Investment Philosophy', 'needsData': True},
        {'title': 'آلية الاستثمار', 'titleEn': 'Investment Process'},
        {'title': 'القيمة المقترحة', 'titleEn': 'Value Proposition'},
        {'title': 'الدروس والتطور', 'titleEn': 'Learnings & Evolution', 'needsData': True},
        {'title': 'نظرة عامة على الصندوق', 'titleEn': 'Fund Overview', 'needsData': True},
        {'title': 'استراتيجية توزيع رأس المال', 'titleEn': 'Capital Allocation Strategy', 'needsData': True},
        {'title': 'محاور الخطوات التالية', 'titleEn': 'Next Steps Focus'},
        {'title': 'الجدول الزمني للاستثمار', 'titleEn': 'Investment Timeline'},
        {'title': 'نموذج دراسة حالة', 'titleEn': 'Case Study Sample', 'needsData': True},
        {'title': 'قصة نجاحنا من عملائنا', 'titleEn': 'Our Success Story from Our Clients'},
        {'title': 'إخلاء المسؤولية القانونية', 'titleEn': 'Legal Disclaimer'},
        {'title': 'شكرًا وتواصلوا معنا', 'titleEn': 'Thank You – Connect With Us'},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والزخارف وغيّر النصوص والأرقام فقط؛ '
              'الحلقتان في شريحتي المحفظة والصندوق والأعمدة المكدّسة تُرسم من كتلة chart-data (portfolio وfund وbars) فعدّل قيمها هناك مع النسب المكتوبة بجوارها.'),
}
