# -*- coding: utf-8 -*-
# نموذج «الشحن العالمي»: اثنتا عشرة شريحة لشركة شحن وخدمات لوجستية بالأزرق المؤسسي، بصور فوتوغرافية وحواف مشطوفة.
KEY = 'sl-global-shipping'
TITLE = {'ar': 'الشحن العالمي', 'en': 'Global Shipping'}
COMMENT = 'نموذج «الشحن العالمي»: غلاف بصورة سفينة وأشرطة مائلة، ثم شرائح نبذة وشبكة مكاتب وخدمات وأسطول وسلسلة إمداد وأداء برسم أعمدة وتقنية واستدامة ودراسات حالة واستراتيجية وخاتمة بخريطة ورمز QR. الألوان: أزرق #28599E وأزرق فاتح #5B9BD5.'
VARS = '--ink: #0D0D0D; --ink-2: #1F2328; --gray: #7F7F7F; --accent: #28599E; --blue: #28599E; --sky: #5B9BD5; --pale: #9BBAE6; --navy: #0B1E45; --sub: #2F5DA0; --line: #D9D9D9; --soft: #C9D6EA; --bg: #FFFFFF;'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/sl-global-shipping/assets/'

# ---------- أدوات توليد CSS ----------
def poly(sel, w, pts, mirror=True):
    """قصّ مضلّع لعنصر عرضه w: النسخة الإنجليزية بالنقاط كما هي، والعربية مرآتها أفقيًا
    (mirror=False للصور المقلوبة بـ scaleX(-1) لأن القلب يعكس القصّ نفسه)."""
    ltr = ', '.join('%spx %spx' % (x, y) for x, y in pts)
    if not mirror:
        return '  %s { clip-path: polygon(%s); }\n' % (sel, ltr)
    rtl = ', '.join('%spx %spx' % (w - x, y) for x, y in pts)
    return '  %s { clip-path: polygon(%s); }\n  html[dir="rtl"] %s { clip-path: polygon(%s); }\n' % (sel, ltr, sel, rtl)


def box(sel, x, y, w, h, extra=''):
    return '  %s { position: absolute; top: %spx; inset-inline-start: %spx; width: %spx; height: %spx; %s}\n' % (sel, y, x, w, h, extra)


def cut_ts(sel, x, y, w, h, c, extra=''):
    """مستطيل بزاوية مشطوفة في أعلى جهة البداية."""
    return box(sel, x, y, w, h, extra) + poly(sel, w, [(0, c), (c, 0), (w, 0), (w, h), (0, h)])


# ---------- الأيقونات (خطية، بلون النص الحالي) ----------
def ic(body, vb='0 0 48 48', sw=1.6):
    return ('<svg viewBox="%s" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (vb, sw, body))

ICONS = {
    'globe': ic('<circle cx="24" cy="24" r="19"/><ellipse cx="24" cy="24" rx="8" ry="19"/><path d="M5 24h38M24 5v38M8 14h32M8 34h32"/>'),
    'bulb': ic('<path d="M17 31c0-4-6-7-6-15a13 13 0 0 1 26 0c0 8-6 11-6 15z"/><path d="M18 35h12M19 39h10M21 43h6"/>'),
    'hands': ic('<path d="M3 20l7-7 6 6-7 7z"/><path d="M45 20l-7-7-6 6 7 7z"/><path d="M16 19l6-4h6l10 9"/><path d="M28 15l-7 6a2.5 2.5 0 0 0 3.5 3.5l5-3"/><path d="M38 24l-9 9a2.2 2.2 0 0 1-3-3"/><path d="M33 29l-7 7a2.2 2.2 0 0 1-3-3"/><path d="M29 33l-4 4a2.2 2.2 0 0 1-3-3"/><path d="M10 26l5 5a2.2 2.2 0 0 0 3-3M14 30l4 4a2.2 2.2 0 0 0 3-3M18 34l3 3a2.2 2.2 0 0 0 3-3"/>'),
    'watch': ic('<circle cx="24" cy="27" r="17"/><path d="M19 5h10M24 5v5M38 12l3-3M24 16v11l6 5"/><circle cx="24" cy="14" r=".6" fill="currentColor"/><circle cx="24" cy="40" r=".6" fill="currentColor"/><circle cx="11" cy="27" r=".6" fill="currentColor"/><circle cx="37" cy="27" r=".6" fill="currentColor"/>'),
    'cargo': ic('<path d="M3 30h42l-6 8H9z"/><path d="M8 30V20h5v10M7 20h7M10.5 20v-4M9 16h3"/><path d="M15 30v-5h8v5M23 25h8v5M31 25h7v5M19 25v-5h8v5M27 20h7v5M23 20v-4h7v4"/>', sw=1.4),
    'liner': ic('<path d="M3 30h42l-5 8H8z"/><path d="M8 30v-5h31l4 5M13 25v-5h22v5M19 20v-6h6v6"/><path d="M12 34h2M17 34h2M22 34h2M27 34h2M32 34h2M16 28h1M21 28h1M26 28h1M31 28h1M18 22h1M30 22h1"/>', sw=1.4),
    'boxok': ic('<rect x="5" y="34" width="11" height="10"/><rect x="16" y="34" width="11" height="10"/><rect x="27" y="34" width="11" height="10"/><rect x="10" y="24" width="11" height="10"/><rect x="21" y="24" width="11" height="10"/><rect x="15" y="14" width="11" height="10"/><circle cx="37" cy="12" r="7"/><path d="M34 12l2 2 4-4M37 19v15"/><path d="M10 37h1M21 37h1M32 37h1M15 27h1M26 27h1M20 17h1"/>', sw=1.4),
    'cycle': ic('<circle cx="24" cy="7" r="4"/><circle cx="8" cy="33" r="4"/><circle cx="40" cy="33" r="4"/><path d="M30 9a17 17 0 0 1 9 14M37 19l2 4 3-3M33 40a17 17 0 0 1-17 1M20 38l-4 3 4 2M7 26a17 17 0 0 1 10-17M11 13l6-4-1 5"/>'),
    'crane': ic('<path d="M18 45V7h6v38M14 45h14M18 13h6M18 19h6M18 25h6M18 31h6M18 37h6M8 12h36L21 5M10 12l11-7M38 12v9"/><rect x="33" y="21" width="10" height="7"/>', sw=1.5),
    'cube': ic('<path d="M24 5l18 9v20l-18 9-18-9V14z"/><path d="M6 14l18 9 18-9M24 23v20M15 9.5l18 9v6"/><rect x="31" y="29" width="4" height="4" transform="skewY(-26) translate(0 16)"/>'),
    'ware': ic('<path d="M4 44V15L24 6l20 9v29"/><path d="M10 44V19h28v25"/><path d="M10 23h28M10 27h28M10 31h28"/><path d="M24 36h7v8h-7zM31 36h7v8h-7zM27.5 30h7v6"/>', sw=1.4),
    'doc': ic('<path d="M10 4h20l9 9v31H10z"/><path d="M30 4v9h9M16 18h12M16 23h17M16 27h17M16 31h17M16 35h17M16 39h17"/>', sw=1.4),
    'net': ic('<circle cx="24" cy="8" r="4"/><circle cx="8" cy="36" r="4"/><circle cx="40" cy="36" r="4"/><path d="M20.5 10a17 17 0 0 0-11 22M27.5 10a17 17 0 0 1 11 22M12 38.5a17 17 0 0 0 24 0"/>'),
    'truck': ic('<path d="M6 4l6 3 10 28"/><circle cx="21" cy="39" r="5"/><circle cx="21" cy="39" r="1.5"/><path d="M26 37l18-7M24 17l13-5 6 14-13 5z"/>'),
    'quill': ic('<path d="M10 6c10 0 26 10 30 26l-4-1 1 4-5-2c-8-4-16-12-22-27z"/><path d="M12 9l26 30M8 44c4-4 7 2 11-2s7 2 11-2"/>', sw=1.4),
    'openbox': ic('<path d="M10 22v16l14 7 14-7V22"/><path d="M10 22l14 7 14-7M24 29v16M10 22L3 15l14-7 7 7M38 22l7-7-14-7-7 7M24 15l-14 7M24 15l14 7M3 29l7-7M45 29l-7-7"/><rect x="29" y="35" width="4" height="3"/>', sw=1.4),
    'smile': ic('<circle cx="24" cy="24" r="19"/><circle cx="17" cy="19" r="2.2"/><circle cx="31" cy="19" r="2.2"/><path d="M14 28h20c-1 6-5 9-10 9s-9-3-10-9z"/>'),
    'bin': ic('<path d="M5 8h38M8 8l4 34h24l4-34"/><path d="M24 17l5 8M19 30h10M24 17l-5 8M27 22l2 3 3-1M17 26l2 4 2-3M30 30l-2 0"/>', sw=1.4),
    'plant': ic('<path d="M4 38c6-4 10-6 15-6h11c2 0 3 2 1 3l-9 1M23 36l14-5c3-1 5 2 2 4l-14 8c-4 2-8 2-12 1l-6-1"/><path d="M24 30V20M24 22c-6-1-9-5-9-10 5 0 9 4 9 10zM24 20c0-7 4-11 11-11 0 6-4 10-11 11z"/>', sw=1.4),
    'worker': ic('<path d="M14 17h20M16 17a8 8 0 0 1 16 0M22 9h4v4"/><path d="M16 17c0 6 3 10 8 10s8-4 8-10"/><path d="M9 45V36c0-4 4-7 9-8l6 6 6-6c5 1 9 4 9 8v9M18 28v17M30 28v17M18 38h12"/>', sw=1.4),
    'pin': ic('<path d="M12 3a7 7 0 0 1 7 7c0 5-7 13-7 13S5 15 5 10a7 7 0 0 1 7-7z"/><circle cx="12" cy="10" r="2.5"/>', vb='0 0 24 26', sw=1.3),
    'phone': ic('<path d="M5 3l4 0 2 5-3 2a11 11 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2C10 21 3 14 3 5a2 2 0 0 1 2-2z"/><path d="M14 3a7 7 0 0 1 7 7M14 7a3 3 0 0 1 3 3"/>', vb='0 0 24 24', sw=1.3),
}

# شعارات دراسات الحالة: رموز مبسّطة ملوّنة بلا نص داخل الرسم (العبارة نص HTML تحتها)
LOGOS = {
    'auto': ('<svg viewBox="0 0 80 44" aria-hidden="true"><path d="M14 30a26 26 0 0 1 52-6" fill="none" stroke="#2BA3D8" stroke-width="3"/><path d="M8 34h44v-12l-6-8H30v8H8z" fill="#122A4C"/><rect x="10" y="14" width="22" height="14" fill="#122A4C"/><path d="M30 32c2-6 8-9 16-9h6l8 6h6v5H30z" fill="#fff" stroke="#122A4C" stroke-width="1.6"/><circle cx="16" cy="35" r="3.5" fill="#122A4C"/><circle cx="38" cy="35" r="3.5" fill="#122A4C"/><circle cx="58" cy="35" r="3.5" fill="#122A4C"/></svg>'),
    'manu': ('<svg viewBox="0 0 80 44" aria-hidden="true"><path d="M18 30a20 20 0 1 1 36-12" fill="none" stroke="#122A4C" stroke-width="5" stroke-dasharray="4 3"/><path d="M22 34V20l7 4v-4l7 4v-4l7 4v10z" fill="#1E3F73"/><rect x="25" y="10" width="4" height="10" fill="#1E3F73"/><rect x="46" y="22" width="8" height="7" fill="#1FA39A"/><rect x="55" y="22" width="8" height="7" fill="#2CC0B4"/><rect x="50" y="15" width="8" height="7" fill="#2CC0B4"/><rect x="46" y="29" width="17" height="5" fill="#1FA39A"/><path d="M10 38c10-6 20 4 30-1s20-4 30 0" fill="none" stroke="#1E3F73" stroke-width="2.5"/></svg>'),
    'retail': ('<svg viewBox="0 0 80 44" aria-hidden="true"><g fill="none" stroke="#CFE2F7" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24 8h5l5 22h20l4-14H31"/><circle cx="37" cy="36" r="2.5"/><circle cx="51" cy="36" r="2.5"/><path d="M14 14h8M12 19h9M16 24h8"/></g><path d="M38 6l7-3 7 3v9l-7 3-7-3z" fill="#CFE2F7"/></svg>'),
    'project': ('<svg viewBox="0 0 80 44" aria-hidden="true"><g fill="none" stroke="#CFE2F7" stroke-width="2" stroke-linecap="round"><path d="M28 28V8l30-6M28 8l14 12M54 3v12"/><path d="M8 40c8-3 12 2 20 0s12-3 20 0 12 2 24-1"/></g><rect x="47" y="15" width="13" height="10" fill="#CFE2F7"/><path d="M10 28h58l-6 8H16z" fill="#E8F1FB"/><rect x="18" y="22" width="9" height="6" fill="#E8F1FB"/></svg>'),
}

ICON_WHITE = 'color:#fff'

STYLE = ''
STYLE += """  /* عناصر مشتركة */
  .sub { position: absolute; margin: 0; font-size: 22px; line-height: 28px; font-weight: 400; color: var(--sub); white-space: nowrap; }
  .ttl { position: absolute; margin: 0; font-size: 60px; line-height: 63px; font-weight: 700; color: #000; letter-spacing: -0.6px; white-space: nowrap; }
  html[lang="ar"] .ttl { font-weight: 800; letter-spacing: 0; font-size: 56px; }
  .gt { position: absolute; margin: 0; color: var(--gray); font-size: 18px; line-height: 26px; font-weight: 400; }
  .ico { position: absolute; color: var(--blue); } .ico svg { width: 100%; height: 100%; }
  .bold { position: absolute; margin: 0; font-weight: 700; color: var(--ink); font-size: 22px; line-height: 32px; white-space: nowrap; }
  .num { position: absolute; margin: 0; font-weight: 700; color: var(--blue); font-size: 60px; line-height: 70px; white-space: nowrap; letter-spacing: -0.5px; }
  .vl { position: absolute; width: 1px; background: var(--line); }
  .hl { position: absolute; height: 1px; background: var(--line); }
  .art { position: absolute; inset: 0; width: 1280px; height: 720px; direction: ltr; }
  .photo { position: absolute; object-fit: cover; display: block; }
  html[dir="rtl"] .flip { transform: scaleX(-1); }
  .blue { background: var(--blue); } .sky { background: var(--sky); }
  .wt { color: #fff; } .soft { color: var(--soft); }
  .deco { position: absolute; top: 0; inset-inline-start: 980px; width: 300px; height: 190px; }
  .deco path { fill: none; stroke: #D6DCE2; stroke-width: 1.2; }
  .deco .d2 { stroke: #BFC8D1; } .deco .d3 { stroke: #E4E8EC; }
  .card { position: absolute; }
  .card svg { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }
  .card path { fill: none; stroke: url(#cardfade); stroke-width: 1.4; }
  html[dir="rtl"] .card svg { transform: scaleX(-1); }
"""

# ---------- الشريحة 1: الغلاف ----------
STYLE += box('.s1 .ship', 0, 0, 885, 720) + poly('.s1 .ship', 885, [(0, 0), (885, 0), (441, 720), (0, 720)], False)
STYLE += """  .s1 .logo { position: absolute; top: 56px; inset-inline-start: 1152px; width: 58px; height: 60px; color: var(--blue); }
  .s1 .ct { position: absolute; inset-inline-start: 776px; width: 472px; margin: 0; text-align: center; white-space: nowrap; }
  .s1 .g1 { top: 220px; font-size: 100px; line-height: 104px; font-weight: 800; color: var(--navy); letter-spacing: -1px; }
  .s1 .g2 { top: 326px; font-size: 86px; line-height: 86px; font-weight: 800; color: var(--blue); letter-spacing: -1px; }
  .s1 .g3 { top: 418px; font-size: 25px; line-height: 32px; font-weight: 400; color: var(--navy); letter-spacing: 3.6px; }
  html[lang="ar"] .s1 .g1 { font-size: 96px; letter-spacing: 0; top: 214px; }
  html[lang="ar"] .s1 .g2 { font-size: 86px; letter-spacing: 0; top: 318px; }
  html[lang="ar"] .s1 .g3 { letter-spacing: 1px; font-size: 27px; }
  .s1 .rule { position: absolute; top: 466px; inset-inline-start: 776px; width: 472px; height: 1px; background: #DADFE5; }
  .s1 .g4 { top: 486px; font-size: 20px; line-height: 28px; color: var(--gray); }
  .s1 .bi { position: absolute; color: #fff; }
  .s1 .bt { position: absolute; margin: 0; color: #fff; font-size: 20px; line-height: 29px; font-weight: 400; white-space: nowrap; }
"""
STYLE += box('.s1 .i1', 666, 627, 46, 46) + box('.s1 .i2', 866, 625, 38, 52) + box('.s1 .i3', 1062, 628, 58, 44)
STYLE += box('.s1 .t1', 730, 621, 130, 58) + box('.s1 .t2', 916, 621, 130, 58) + box('.s1 .t3', 1141, 621, 130, 58)

S1 = ('\n    <div class="art flip"><img class="photo ship" src="' + A + 'ship.jpg" alt="§ALT1§">'
      '<svg class="art" viewBox="0 0 1280 720" aria-hidden="true"><polygon points="527,581 1280,581 1280,720 441,720" fill="#28599E"/>'
      '<polygon points="652,394 657,484 512,720 457,720" fill="#5B9BD5"/><polygon points="627,539 682,539 572,720 517,720" fill="#9BBAE6"/></svg></div>\n'
      '    <svg class="logo" viewBox="0 0 58 60" aria-hidden="true"><path d="M20 7c10-3 22-2 28 2 5 4 5 16 2 26-3 11-10 18-22 20-9 1-20-1-23-6-4-6-2-18 1-27C9 15 13 9 20 7z" fill="none" stroke="currentColor" stroke-width="7.5" stroke-dasharray="70 14 66 14" transform="rotate(-6 29 30)"/></svg>\n'
      '    <h1 class="ct g1">§G1§</h1><h1 class="ct g2">§G2§</h1><p class="ct g3">§G3§</p>\n'
      '    <div class="rule"></div><p class="ct g4">§G4§</p>\n'
      '    <div class="bi i1">' + ICONS['globe'] + '</div><p class="bt t1">§B1§</p>\n'
      '    <div class="bi i2">' + ICONS['bulb'] + '</div><p class="bt t2">§B2§</p>\n'
      '    <div class="bi i3">' + ICONS['hands'] + '</div><p class="bt t3">§B3§</p>\n  ')

# ---------- الشريحة 2: نبذة عن الشركة ----------
STYLE += box('.s2 .port', 0, 0, 1280, 343) + cut_ts('.s2 .pan', 592, 272, 688, 448, 58)
STYLE += box('.s2 .sub', 98, 396, 400, 28) + box('.s2 .ttl', 98, 436, 470, 126) + box('.s2 .gt', 98, 609, 392, 52)
STYLE += """  .s2 .hd { position: absolute; top: 331px; inset-inline-start: 671px; width: 580px; margin: 0; color: #fff; font-size: 36px; line-height: 46px; font-weight: 300; white-space: nowrap; }
  .s2 .pp { position: absolute; top: 467px; inset-inline-start: 671px; width: 560px; margin: 0; color: #E3EAF4; font-size: 18px; line-height: 26px; }
  .s2 .sn { position: absolute; top: 576px; margin: 0; color: #fff; font-size: 44px; line-height: 54px; font-weight: 700; white-space: nowrap; }
  .s2 .sl { position: absolute; top: 637px; margin: 0; color: #E3EAF4; font-size: 18px; line-height: 26px; white-space: nowrap; }
  .s2 .ico { color: #fff; }
"""
STYLE += box('.s2 .w1', 671, 577, 48, 54) + box('.s2 .w2', 961, 580, 50, 50)
STYLE += '  .s2 .n1, .s2 .l1 { inset-inline-start: 740px; } .s2 .n2, .s2 .l2 { inset-inline-start: 1030px; }\n'
S2 = ('\n    <img class="photo port flip" src="' + A + 'port.jpg" alt="§ALT2§">\n'
      '    <div class="pan blue"></div>\n'
      '    <p class="sub">§SUB§</p><h1 class="ttl">§T2§</h1><p class="gt">§P2A§</p>\n'
      '    <p class="hd">§H2§</p><p class="pp">§P2B§</p>\n'
      '    <div class="ico w1">' + ICONS['watch'] + '</div><p class="sn n1">§N21§</p><p class="sl l1">§L21§</p>\n'
      '    <div class="ico w2">' + ICONS['globe'] + '</div><p class="sn n2">§N22§</p><p class="sl l2">§L22§</p>\n  ')

# ---------- الشريحة 3: شبكة الشحن ----------
STYLE += box('.s3 .tower', 629, 0, 651, 411) + poly('.s3 .tower', 651, [(0, 0), (651, 0), (651, 411), (68, 411), (0, 343)])
STYLE += box('.s3 .sub', 98, 76, 400, 28) + box('.s3 .ttl', 98, 113, 520, 126) + box('.s3 .gt', 98, 263, 400, 52)
STYLE += box('.s3 .tab', 0, 359, 346, 79) + poly('.s3 .tab', 346, [(0, 0), (258, 0), (346, 79), (0, 79)])
STYLE += '  .s3 .tabt { position: absolute; top: 385px; inset-inline-start: 84px; margin: 0; color: #fff; font-size: 26px; line-height: 34px; font-weight: 700; }\n'
for i, x in enumerate((98, 393, 687, 982)):
    STYLE += box('.s3 .n%d' % (i + 1), x, 482, 250, 70) + box('.s3 .r%d' % (i + 1), x, 561, 270, 30, 'font-size: 20px; line-height: 28px; ') + box('.s3 .d%d' % (i + 1), x, 599, 250, 52)
for x in (347, 642, 937):
    STYLE += '  .s3 .v%d { top: 472px; inset-inline-start: %dpx; height: 193px; }\n' % (x, x)

S3 = ('\n    <img class="photo tower" src="' + A + 'tower.jpg" alt="§ALT3§">\n'
      '    <p class="sub">§SUB§</p><h1 class="ttl">§T3§</h1><p class="gt">§P3§</p>\n'
      '    <div class="tab blue"></div><p class="tabt">§OFF§</p>\n'
      + ''.join('    <p class="num n%d">§N3%d§</p><p class="bold r%d">§R3%d§</p><p class="gt d%d">§D3§</p>\n' % (i, i, i, i, i) for i in range(1, 5))
      + ''.join('    <div class="vl v%d"></div>' % x for x in (347, 642, 937)) + '\n  ')

# ---------- زخرفة الخطوط المائلة أعلى الشرائح ----------
DECO_A = ('<svg class="deco flip-d" viewBox="980 0 300 190" aria-hidden="true">'
          '<path d="M1001 75H1111L1156 0M1001 75L1046 0"/><path class="d2" d="M1070 178H1180L1287 0M1070 178L1177 0"/>'
          '<path class="d3" d="M1227 138H1337M1227 138L1310 0"/></svg>')
DECO_B = ('<svg class="deco flip-d" viewBox="980 0 300 190" aria-hidden="true">'
          '<path class="d3" d="M1001 75H1111L1156 0M1001 75L1046 0"/><path d="M1153 50H1263L1293 0M1153 50L1183 0"/>'
          '<path class="d3" d="M1227 138H1337M1227 138L1310 0"/></svg>')
STYLE += '  html[dir="rtl"] .flip-d { transform: scaleX(-1); }\n'


def card(cls, w, h, c=54):
    return '<div class="card %s"><svg viewBox="0 0 %d %d" preserveAspectRatio="none" aria-hidden="true"><path d="M1 %d V%d L%d 1 H%d"/></svg></div>' % (cls, w, h, h, c, c, w)

# ---------- الشريحة 4: الخدمات ----------
STYLE += box('.s4 .parcel', 0, 0, 413, 720) + poly('.s4 .parcel', 413, [(0, 0), (413, 0), (413, 360), (320, 360), (240, 440), (240, 720), (0, 720)], False)
STYLE += box('.s4 .sub', 490, 76, 400, 28) + box('.s4 .ttl', 490, 113, 500, 63) + box('.s4 .gt', 490, 211, 652, 90, 'font-size: 20px; line-height: 29px; ')
for i, x in enumerate((302, 559, 816, 1073)):
    STYLE += box('.s4 .c%d' % (i + 1), x, 430, 64, 58) + box('.s4 .b%d' % (i + 1), x, 509, 190, 64) + box('.s4 .e%d' % (i + 1), x, 585, 170, 60, 'font-size: 20px; line-height: 30px; ')
for x in (498, 760, 1016):
    STYLE += '  .s4 .v%d { top: 440px; inset-inline-start: %dpx; height: 212px; }\n' % (x, x)
S4 = ('\n    <img class="photo parcel flip" src="' + A + 'parcel.jpg" alt="§ALT4§">\n    ' + DECO_A + '\n'
      '    <p class="sub">§SUB§</p><h1 class="ttl">§T4§</h1><p class="gt">§P4§</p>\n'
      + ''.join('    <div class="ico c%d">%s</div><p class="bold b%d">§S4%d§</p><p class="gt e%d">§E4§</p>\n' % (i + 1, ICONS[k], i + 1, i + 1, i + 1) for i, k in enumerate(('cargo', 'liner', 'boxok', 'cycle')))
      + ''.join('    <div class="vl v%d"></div>' % x for x in (498, 760, 1016)) + '\n  ')

# ---------- الشريحة 5: الأسطول والعمليات ----------
STYLE += box('.s5 .sub', 98, 36, 400, 28) + box('.s5 .ttl', 98, 73, 640, 63)
for i, x in enumerate((40, 332, 622, 912)):
    STYLE += box('.s5 .k%d' % (i + 1), x, 222, 292, 293)
for i, x in enumerate((97, 384, 670, 958)):
    STYLE += box('.s5 .c%d' % (i + 1), x, 262, 64, 50) + box('.s5 .n%d' % (i + 1), x, 337, 230, 70) + box('.s5 .b%d' % (i + 1), x, 409, 250, 64)
STYLE += cut_ts('.s5 .band', 0, 515, 1280, 205, 60)
STYLE += """  .s5 .dot { position: absolute; top: 555px; width: 42px; height: 42px; border-radius: 50%; background: var(--sky); color: #fff; font-size: 16px; font-weight: 700; display: grid; place-items: center; margin: 0; }
  .s5 .arr { position: absolute; top: 571px; inset-inline-start: 0; width: 1280px; height: 14px; }
  .s5 .st { position: absolute; top: 616px; margin: 0; color: #fff; font-size: 22px; line-height: 32px; font-weight: 700; white-space: nowrap; }
  .s5 .ss { position: absolute; top: 652px; margin: 0; color: var(--soft); font-size: 18px; line-height: 26px; white-space: nowrap; }
"""
for i, (cx, tx) in enumerate(((121, 97), (404, 383), (689, 670), (978, 956))):
    STYLE += '  .s5 .p%d { inset-inline-start: %dpx; } .s5 .q%d, .s5 .u%d { inset-inline-start: %dpx; }\n' % (i + 1, cx - 21, i + 1, i + 1, tx)
ARR = ''.join('<path d="M%d 7H%d"/><path d="M%d 3l5 4-5 4"/>' % (a, b, b - 5) for a, b in ((150, 378), (433, 662), (718, 951)))
S5 = ('\n    ' + DECO_A + '\n    <p class="sub">§SUB§</p><h1 class="ttl">§T5§</h1>\n'
      + ''.join('    ' + card('k%d' % (i + 1), 292, 293) + '\n' for i in range(4))
      + ''.join('    <div class="ico c%d">%s</div><p class="num n%d">§N5%d§</p><p class="bold b%d">§B5%d§</p>\n' % (i + 1, ICONS[k], i + 1, i + 1, i + 1, i + 1) for i, k in enumerate(('cargo', 'crane', 'cube', 'globe')))
      + '    <div class="band blue"></div>\n'
      + '    <svg class="arr flip" viewBox="0 0 1280 14" aria-hidden="true"><g fill="none" stroke="url(#arrfade)" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">' + ARR + '</g></svg>\n'
      + ''.join('    <p class="dot p%d"><bdi>0%d</bdi></p><p class="st q%d">§ST5%d§</p><p class="ss u%d">§SS5§</p>\n' % (i, i, i, i, i) for i in range(1, 5)) + '  ')

# ---------- الشريحة 6: حلول سلاسل الإمداد ----------
STYLE += box('.s6 .sub', 98, 76, 400, 28) + box('.s6 .ttl', 98, 113, 760, 63) + cut_ts('.s6 .pan', 0, 240, 1280, 480, 68)
STYLE += """  .s6 .vl, .s6 .hl { background: rgb(255 255 255 / .22); }
  .s6 .ico { color: #fff; }
  .s6 .bold { color: #fff; }
  .s6 .gt { color: var(--soft); white-space: nowrap; }
"""
for r, (iy, ty, sy) in enumerate(((303, 381, 416), (526, 599, 634))):
    for c, x in enumerate((97, 392, 687, 1001)):
        n = r * 4 + c + 1
        STYLE += box('.s6 .c%d' % n, x - 2, iy, 54, 54) + box('.s6 .b%d' % n, x, ty, 260, 32) + box('.s6 .e%d' % n, x, sy, 250, 26)
for x in (333, 629, 950):
    STYLE += '  .s6 .v%d { top: 297px; inset-inline-start: %dpx; height: 371px; }\n' % (x, x)
STYLE += '  .s6 .h1 { top: 481px; inset-inline-start: 81px; width: 1119px; }\n'
S6 = ('\n    ' + DECO_A + '\n    <p class="sub">§SUB§</p><h1 class="ttl">§T6§</h1>\n    <div class="pan blue"></div>\n'
      + ''.join('    <div class="ico c%d">%s</div><p class="bold b%d">§B6%d§</p><p class="gt e%d">§SS5§</p>\n' % (i + 1, ICONS[k], i + 1, i + 1, i + 1) for i, k in enumerate(('net', 'cube', 'ware', 'doc', 'truck', 'crane', 'quill', 'openbox')))
      + ''.join('    <div class="vl v%d"></div>' % x for x in (333, 629, 950)) + '<div class="hl h1"></div>\n  ')

# ---------- الشريحة 7: الأداء ----------
STYLE += box('.s7 .sub', 98, 76, 400, 28) + box('.s7 .ttl', 98, 113, 560, 63)
STYLE += box('.s7 .chart', 80, 260, 560, 400)
STYLE += """  .s7 .chart text { font-size: 13px; fill: #595959; font-family: var(--font); }
  .s7 .kt { position: absolute; top: 57px; inset-inline-start: 1043px; width: 100px; margin: 0; text-align: center; color: #fff; font-size: 26px; line-height: 34px; font-weight: 700; white-space: nowrap; }
  html[lang="ar"] .s7 .kt { inset-inline-start: 993px; width: 200px; font-size: 24px; }
"""
STYLE += box('.s7 .tab', 957, 32, 323, 79) + poly('.s7 .tab', 323, [(0, 0), (323, 0), (323, 79), (88, 79)])
STYLE += '  .s7 .v1 { top: 130px; inset-inline-start: 984px; height: 550px; } .s7 .h1 { top: 412px; inset-inline-start: 764px; width: 472px; }\n'
for i, (x, iy, ny, ly) in enumerate(((760, 166, 241, 317), (1036, 162, 241, 317), (764, 455, 536, 612), (1044, 458, 536, 612))):
    tx = 771 if i % 2 == 0 else 1049
    STYLE += box('.s7 .c%d' % (i + 1), x, iy, 66 if i != 3 else 46, 52 if i != 3 else 46) + box('.s7 .n%d' % (i + 1), tx, ny, 230, 70) + box('.s7 .b%d' % (i + 1), tx, ly, 200, 64)
S7 = ('\n    <p class="sub">§SUB§</p><h1 class="ttl">§T7§</h1>\n'
      '    <svg class="chart" id="chart7" viewBox="80 260 560 400" role="img" aria-label="§ALT7§"></svg>\n'
      '    <div class="tab blue"></div><p class="kt">§KPI§</p>\n'
      + ''.join('    <div class="ico c%d">%s</div><p class="num n%d">§N7%d§</p><p class="bold b%d">§B7%d§</p>\n' % (i + 1, ICONS[k], i + 1, i + 1, i + 1, i + 1) for i, k in enumerate(('cargo', 'boxok', 'crane', 'smile')))
      + '    <div class="vl v1"></div><div class="hl h1"></div>\n  ')
STYLE += '  .s7 .n1, .s7 .n2, .s7 .n3, .s7 .n4 { font-size: 58px; }\n'

# ---------- الشريحة 8: التقنية والابتكار ----------
STYLE += box('.s8 .sub', 98, 76, 400, 28) + box('.s8 .ttl', 98, 113, 520, 126)
STYLE += box('.s8 .dk', 725, 0, 555, 720) + box('.s8 .team', 665, 72, 576, 511) + poly('.s8 .team', 576, [(0, 56), (58, 0), (576, 0), (576, 511), (0, 511)], False)
STYLE += cut_ts('.s8 .lt', 828, 475, 452, 245, 56)
STYLE += '  .s8 .q { position: absolute; top: 539px; inset-inline-start: 901px; width: 360px; margin: 0; color: #fff; font-size: 28px; line-height: 38.5px; font-weight: 300; white-space: nowrap; }\n'
for i, y in enumerate((292, 432, 572)):
    STYLE += box('.s8 .b%d' % (i + 1), 98, y, 500, 28, 'font-size: 20px; line-height: 28px; ') + box('.s8 .e%d' % (i + 1), 98, y + 39, 490, 52)
STYLE += '  .s8 .h1 { top: 412px; inset-inline-start: 88px; width: 528px; } .s8 .h2 { top: 547px; inset-inline-start: 88px; width: 528px; }\n'
S8 = ('\n    <div class="dk blue"></div><img class="photo team flip" src="' + A + 'team.jpg" alt="§ALT8§"><div class="lt sky"></div><p class="q">§Q8§</p>\n'
      '    <p class="sub">§SUB§</p><h1 class="ttl">§T8§</h1>\n'
      + ''.join('    <p class="bold b%d">§B8%d§</p><p class="gt e%d">§E8§</p>\n' % (i, i, i) for i in range(1, 4))
      + '    <div class="hl h1"></div><div class="hl h2"></div>\n  ')

# ---------- الشريحة 9: الاستدامة والامتثال ----------
STYLE += box('.s9 .sub', 98, 76, 400, 28) + box('.s9 .ttl', 98, 113, 560, 126) + box('.s9 .gt.pt', 719, 130, 448, 90, 'font-size: 20px; line-height: 29px; ')
for i, (x, w) in enumerate(((40, 295), (339, 291), (644, 291), (955, 291))):
    STYLE += box('.s9 .k%d' % (i + 1), x, 290, w, 342)
for i, x in enumerate((92, 400, 704, 1004)):
    STYLE += box('.s9 .c%d' % (i + 1), x, 354, 58, 58)
for i, x in enumerate((98, 402, 706, 1010)):
    STYLE += box('.s9 .b%d' % (i + 1), x, 451, 240, 64) + box('.s9 .e%d' % (i + 1), x, 525, 200, 50, 'line-height: 25px; ')
STYLE += cut_ts('.s9 .band', 0, 632, 1280, 88, 40)
STYLE += '  .s9 .bt { position: absolute; top: 664px; inset-inline-start: 98px; width: 1150px; margin: 0; color: #fff; font-size: 20px; line-height: 28px; white-space: nowrap; }\n'
S9 = ('\n    ' + DECO_B + '\n    <p class="sub">§SUB§</p><h1 class="ttl">§T9§</h1><p class="gt pt">§P9§</p>\n'
      + ''.join('    ' + card('k%d' % (i + 1), w, 342) + '\n' for i, w in enumerate((295, 291, 291, 291)))
      + ''.join('    <div class="ico c%d">%s</div><p class="bold b%d">§B9%d§</p><p class="gt e%d">§E9§</p>\n' % (i + 1, ICONS[k], i + 1, i + 1, i + 1) for i, k in enumerate(('bin', 'plant', 'globe', 'worker')))
      + '    <div class="band blue"></div><p class="bt">§BT9§</p>\n  ')

# ---------- الشريحة 10: دراسات الحالة ----------
STYLE += box('.s10 .sub', 98, 76, 400, 28) + box('.s10 .ttl', 98, 113, 500, 63) + cut_ts('.s10 .pan', 625, 150, 655, 570, 72)
STYLE += """  .s10 .lg { position: absolute; width: 96px; text-align: center; }
  .s10 .lg svg { display: block; width: 78px; height: 43px; margin: 0 auto 1px; }
  .s10 .lg b { display: block; font-size: 10.5px; line-height: 12px; font-weight: 800; color: #122A4C; letter-spacing: .4px; white-space: nowrap; }
  .s10 .lg i { display: block; font-style: normal; font-size: 6.5px; line-height: 8px; color: #2BA3D8; letter-spacing: 1.6px; white-space: nowrap; }
  .s10 .lg.on b { color: #CFE2F7; } .s10 .lg.on i { color: #CFE2F7; }
  html[lang="ar"] .s10 .lg b { font-size: 11px; letter-spacing: 0; } html[lang="ar"] .s10 .lg i { font-size: 8.5px; letter-spacing: 0; }
  .s10 .on.bold { color: #fff; } .s10 .on.gt { color: #fff; }
  .s10 .h1 { top: 469px; inset-inline-start: 75px; width: 468px; } .s10 .h2 { top: 467px; inset-inline-start: 702px; width: 500px; background: rgb(255 255 255 / .22); }
"""
for i, (lx, tx, y) in enumerate(((73, 191, 302), (73, 191, 519), (697, 829, 302), (697, 829, 519))):
    STYLE += box('.s10 .lg%d' % (i + 1), lx, y - 4, 96, 70) + box('.s10 .b%d' % (i + 1), tx, y + 2, 400, 32) + box('.s10 .e%d' % (i + 1), tx, y + 44, 330, 80, 'line-height: 25.5px; ')
S10 = ('\n    ' + DECO_B + '\n    <p class="sub">§SUB§</p><h1 class="ttl">§T10§</h1>\n    <div class="pan blue"></div>\n'
       + ''.join('    <div class="lg lg%d%s">%s<b>§LA%d§</b><i>§LB%d§</i></div><p class="bold b%d%s">§B10%d§</p><p class="gt e%d%s">§E10§</p>\n'
                 % (i + 1, ' on' if i > 1 else '', LOGOS[k], i + 1, i + 1, i + 1, ' on' if i > 1 else '', i + 1, i + 1, ' on' if i > 1 else '')
                 for i, k in enumerate(('auto', 'manu', 'retail', 'project')))
       + '    <div class="hl h1"></div><div class="hl h2"></div>\n  ')

# ---------- الشريحة 11: السوق والاستراتيجية ----------
STYLE += cut_ts('.s11 .band', 0, 240, 1280, 480, 62) + box('.s11 .vessel', 88, 0, 480, 449)
STYLE += box('.s11 .wb', 88, 449, 480, 208, 'background: #fff; ') + poly('.s11 .wb', 480, [(0, 0), (480, 0), (480, 208), (60, 208), (0, 148)])
STYLE += box('.s11 .gt', 149, 486, 364, 120, 'font-size: 20px; line-height: 28.7px; ')
STYLE += box('.s11 .sub', 619, 76, 400, 28) + box('.s11 .ttl', 619, 113, 640, 63)
STYLE += '  .s11 .dot { position: absolute; width: 44px; height: 44px; inset-inline-start: 621px; border-radius: 50%; background: var(--sky); color: #fff; font-size: 16px; font-weight: 700; display: grid; place-items: center; margin: 0; }\n'
STYLE += '  .s11 .li { position: absolute; inset-inline-start: 688px; margin: 0; color: #fff; font-size: 22px; line-height: 32px; font-weight: 700; white-space: nowrap; letter-spacing: -0.3px; }\n'
for i, y in enumerate((303, 375, 447, 518, 590)):
    STYLE += '  .s11 .p%d { top: %dpx; } .s11 .m%d { top: %dpx; }\n' % (i + 1, y - 22, i + 1, y - 16)
S11 = ('\n    <div class="band blue"></div><img class="photo vessel" src="' + A + 'vessel.jpg" alt="§ALT11§"><div class="wb"></div><p class="gt">§P11§</p>\n'
       '    <p class="sub">§SUB§</p><h1 class="ttl">§T11§</h1>\n'
       + ''.join('    <p class="dot p%d"><bdi>0%d</bdi></p><p class="li m%d">§M11%d§</p>\n' % (i, i, i, i) for i in range(1, 6)) + '  ')

# ---------- الشريحة 12: شكرًا ----------
QR = ['1111111011111011001111111', '1000001011101101101000001', '1011101000010001001011101', '1011101001110110001011101', '1011101010000001001011101', '1000001011001111101000001', '1111111010101010101111111', '0000000000100011100000000', '1000011010011001110010001', '0110000100111101110110010', '0001111011001000101100000', '1000010100001000111111000', '1001001011001101110101110', '0100010101110011000110110', '0010101100110111111101011', '1110010010110100010001111', '1011101011111110001011111', '0000000011100000011010010', '1111111000000011111000001', '1000001011101001110000111', '1011101001011101001100111', '1011101000010111111111010', '1011101000111110101101100', '1000001010011011110010101', '1111111011111111000110111']


def qr():
    d = ''
    for j, r in enumerate(QR):
        i = 0
        while i < len(r):
            if r[i] == '1':
                k = i
                while k < len(r) and r[k] == '1':
                    k += 1
                d += 'M%d,%dh%dv1h-%dz' % (i, j, k - i, k - i)
                i = k
            else:
                i += 1
    return '<svg class="qr" viewBox="0 0 25 25" aria-hidden="true" shape-rendering="crispEdges"><path d="%s" fill="#000"/></svg>' % d


STYLE += box('.s12 .map', 41, 69, 555, 462) + poly('.s12 .map', 555, [(0, 0), (481, 0), (555, 74), (555, 462), (0, 462)])
STYLE += box('.s12 .lt', 0, 474, 528, 246)
STYLE += poly('.s12 .lt', 528, [(0, 0), (472, 0), (528, 56), (528, 246), (0, 246)])
STYLE += """  .s12 .map img { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
  /* الخريطة لا تُعكس في العربية (جغرافيا حقيقية): الحاوية الداخلية باتجاه ltr والتسميات بإحداثيات فيزيائية ثابتة */
  .s12 .mapin { position: absolute; inset: 0; direction: ltr; }
  .s12 .ml { position: absolute; margin: 0; font-size: 11px; line-height: 13px; color: #3A3F45; text-align: center; white-space: nowrap; transform: rotate(var(--r, 0deg)); }
  html[dir="rtl"] .s12 .ml { direction: rtl; }
  .s12 .ml.v { transform: rotate(90deg); }
  .s12 .ml.poi { font-size: 10.5px; line-height: 12px; color: #2D3A4A; }
  .s12 .ml.co { text-align: start; color: #122A4C; }
  html[dir="rtl"] .s12 .ml.co { text-align: end; }
  .s12 .ml.co b { display: block; font-size: 13px; line-height: 15px; font-weight: 700; }
  .s12 .ml.co span { display: block; font-size: 9.5px; line-height: 11px; margin-top: 2px; }
  .s12 .q { position: absolute; top: 578px; inset-inline-start: 51px; margin: 0; color: #fff; font-size: 36px; line-height: 43px; font-weight: 300; white-space: nowrap; }
  .s12 .ty { position: absolute; top: 80px; inset-inline-start: 719px; margin: 0; font-size: 60px; line-height: 66px; font-weight: 700; color: #000; white-space: nowrap; letter-spacing: -0.6px; }
  html[lang="ar"] .s12 .ty { font-weight: 800; letter-spacing: 0; }
  .s12 .lbl { position: absolute; inset-inline-start: 719px; margin: 0; color: var(--gray); font-size: 18px; line-height: 26px; }
  .s12 .val { position: absolute; margin: 0; color: #262626; font-size: 22px; line-height: 30px; white-space: nowrap; }
  .s12 .ico { color: var(--blue); }
  .s12 .qr { position: absolute; top: 468px; inset-inline-start: 1007px; width: 206px; height: 206px; }
  html[dir="rtl"] .s12 .qr { transform: scaleX(-1); }
"""
STYLE += box('.s12 .gt', 719, 173, 400, 90, 'font-size: 20px; line-height: 29px; ')
STYLE += '  .s12 .l1 { top: 306px; } .s12 .l2 { top: 412px; }\n'
STYLE += '  html[lang="ar"] .s12 .gt { width: 450px; }\n'
STYLE += '  .s12 .v1 { top: 343px; inset-inline-start: 761px; } .s12 .v2 { top: 449px; inset-inline-start: 763px; }\n'
STYLE += box('.s12 .c1', 723, 343, 24, 28) + box('.s12 .c2', 719, 451, 28, 28)
STYLE += '  .s12 .sc { position: absolute; top: 548px; inset-inline-start: 730px; margin: 0; color: var(--gray); font-size: 20px; line-height: 28px; white-space: nowrap; }\n'
STYLE += '  .s12 .wb { position: absolute; top: 586px; inset-inline-start: 730px; margin: 0; color: #262626; font-size: 18px; line-height: 26px; white-space: nowrap; }\n'


def ml(cls, cx, cy, w, h, tok, r=None):
    st = 'top:%spx;left:%spx;width:%spx;height:%spx' % (cy - h / 2, cx - w / 2, w, h)
    if r:
        st += ';--r:%sdeg' % r
    return '<p class="ml %s" style="%s">%s</p>' % (cls, st, tok)

MAP_LABELS = ''.join([
    ml('poi', 91, 48, 110, 24, '§MU§'), ml('v', 51, 73, 110, 13, '§MHV§'), ml('', 188, 90, 120, 13, '§MOW§', 4),
    ml('v', 266, 54, 120, 13, '§MPA§'), ml('poi', 402, 65, 130, 24, '§MSS§'), ml('v', 469, 109, 100, 13, '§MDA§'),
    ml('v', 523, 112, 80, 13, '§MCR§'), ml('poi', 147, 146, 120, 24, '§MLP§'), ml('', 227, 191, 130, 13, '§MML§', 3),
    ml('v', 360, 268, 90, 13, '§MSL§'), ml('', 247, 324, 110, 13, '§MPD§', 1.5), ml('v', 59, 341, 110, 13, '§MHF§'),
    ml('poi', 329, 387, 130, 24, '§MHP§'),
    '<p class="ml co" style="top:211px;left:185px;width:200px;height:50px">§MCO§</p>',
])

S12 = ('\n    <svg class="art flip" viewBox="0 0 1280 720" aria-hidden="true"><path d="M420 29H1200L1255 84V700H420" fill="none" stroke="#DFE6EE" stroke-width="2.5"/>'
       '<polygon points="0,0 390,0 643,253 643,720 0,720" fill="#28599E"/></svg>\n'
       '    <div class="map"><div class="mapin"><img src="' + A + 'map.jpg" alt="§ALT12§">' + MAP_LABELS + '</div></div>\n'
       '    <div class="lt sky"></div><p class="q">§Q12§</p>\n'
       '    <h1 class="ty">§TY§</h1><p class="gt">§P12§</p>\n'
       '    <p class="lbl l1">§LOC§</p><div class="ico c1">' + ICONS['pin'] + '</div><p class="val v1">§LOCV§</p>\n'
       '    <p class="lbl l2">§PHO§</p><div class="ico c2">' + ICONS['phone'] + '</div><p class="val v2">§PHOV§</p>\n'
       '    <p class="sc">§SCAN§</p><p class="wb">§WEB§</p>' + qr() + '\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="cardfade" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2F62AA"/><stop offset=".55" stop-color="#7C9CCB"/><stop offset="1" stop-color="#DDE6F1"/></linearGradient>'
               '<linearGradient id="arrfade" x1="0" y1="0" x2="1280" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#5B9BD5" stop-opacity=".35"/><stop offset="1" stop-color="#5B9BD5"/></linearGradient>'
               '</defs>')

JSON_BLOCKS = {'chart-data': {
    'en': {'labels': ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Aug'], 'values': [42, 25, 35, 41, 16, 29, 26, 34], 'max': 45, 'step': 5, 'color': '#28599E'},
    'ar': {'labels': ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس'], 'values': [42, 25, 35, 41, 16, 29, 26, 34], 'max': 45, 'step': 5, 'color': '#28599E'},
}}

EXTRA_SCRIPT = """  // رسم الأعمدة في الشريحة 7 من كتلة chart-data؛ منطقة الرسم 125..625 أفقيًا و276..625 رأسيًا
  (function drawChart() {
    var d = JSON.parse(document.getElementById('chart-data').textContent);
    var svg = document.getElementById('chart7'); if (!svg) return;
    var NS = 'http://www.w3.org/2000/svg', x0 = 125, x1 = 625, yT = 276, yB = 625, n = d.values.length;
    var html = '';
    var axisX = RTL ? 637 : 113, anchor = RTL ? 'start' : 'end';
    // في العربية تُعكس منطقة الرسم: المحور الرأسي يمينًا والفئة الأولى في جهة البداية (اليمين)
    var p0 = RTL ? 95 : x0, p1 = RTL ? 595 : x1;
    if (RTL) axisX = 607;
    for (var v = 0; v <= d.max; v += d.step) {
      var y = yB - (v / d.max) * (yB - yT);
      html += '<line x1="' + p0 + '" x2="' + p1 + '" y1="' + y + '" y2="' + y + '" stroke="#E3E3E3" stroke-width="1"/>';
      html += '<text x="' + axisX + '" y="' + (y + 4.5) + '" text-anchor="' + anchor + '">' + v + '</text>';
    }
    var step = (p1 - p0) / n, bw = 54;
    d.values.forEach(function (val, i) {
      var cx = RTL ? p1 - step * (i + 0.5) : p0 + step * (i + 0.5);
      var h = (val / d.max) * (yB - yT);
      html += '<rect x="' + (cx - bw / 2) + '" y="' + (yB - h) + '" width="' + bw + '" height="' + h + '" fill="' + d.color + '"/>';
      html += '<text x="' + cx + '" y="650" text-anchor="middle">' + d.labels[i] + '</text>';
    });
    svg.innerHTML = html;
  })();"""

STR = {
    'en': {
        'ALT1': 'Container ship at sea', 'G1': 'GLOBAL', 'G2': 'SHIPPING', 'G3': 'PRESENTATION TEMPLATE',
        'G4': 'This is a sample text. Insert your desired text.',
        'B1': 'Global<br>Reach', 'B2': 'Smart<br>Solution', 'B3': 'Trusted<br>Partner',
        'SUB': 'Add subheading here',
        'ALT2': 'Aerial view of a container port', 'T2': 'About the<br>Company',
        'P2A': 'This is a sample text. Insert your desired text here. This is a sample text. This is a sample text.',
        'H2': 'We provide comprehensive<br>shipping and logistics solutions.',
        'P2B': 'This is a sample text. Insert your desired text here.&nbsp; Insert your text here. This is a sample text. Insert your desired text here.',
        'N21': '98,7%', 'L21': 'On-Time Accuracy', 'N22': '826', 'L22': 'Global Partnership',
        'ALT3': 'Ship superstructure at a container terminal', 'T3': 'Global Shipping<br>Network',
        'P3': 'This is a sample text. Insert your desired text here. This is a sample text. This is a sample text.',
        'OFF': 'OFFICES', 'N31': '38', 'N32': '56', 'N33': '81', 'N34': '27',
        'R31': 'Americas', 'R32': 'Europe', 'R33': 'Asia Pacific', 'R34': 'Middle East &amp; Africa',
        'D3': 'This is a sample text.<br>Insert your text here.',
        'ALT4': 'Parcel being handed over', 'T4': 'Services',
        'P4': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text. This is a sample text.',
        'S41': 'Ocean<br>Freight', 'S42': 'Multimodal<br>Transport', 'S43': 'Customs<br>Clearance', 'S44': 'Supply Chain<br>Solutions',
        'E4': 'This is a<br>sample text.',
        'T5': 'Fleet &amp; Operations', 'N51': '4.8M', 'N52': '68', 'N53': '95', 'N54': '120',
        'B51': 'Annual Cargo<br>Capacity', 'B52': 'Container<br>Vessels', 'B53': 'Distribution<br>Centers', 'B54': 'Active<br>Shipping Routes',
        'ST51': 'Cargo Collection', 'ST52': 'Ocean Transport', 'ST53': 'Customs Clearance', 'ST54': 'Final Delivery',
        'SS5': 'This is a sample text',
        'T6': 'Supply Chain Solutions',
        'B61': 'PO Management', 'B62': 'Cargo Collection', 'B63': 'Warehouse Ops', 'B64': 'Export Docs',
        'B65': 'Transportation', 'B66': 'Port Operations', 'B67': 'Customs Clearance', 'B68': 'Last Mile Delivery',
        'T7': 'Performance', 'ALT7': 'Monthly bar chart', 'KPI': 'KPI',
        'N71': '2.8M', 'N72': '98.2%', 'N73': '91%', 'N74': '97%',
        'B71': 'Annual<br>Shipments', 'B72': 'On-Time<br>Delivery', 'B73': 'Fleet<br>Utilization', 'B74': 'Customer<br>Satisfaction',
        'ALT8': 'Team inspecting warehouse equipment', 'T8': 'Technology<br>&amp; Innovation',
        'B81': 'AI Route Optimization', 'B82': 'Warehouse Automation', 'B83': 'Cloud Platform',
        'E8': 'This is a sample text. Insert your text here. This is a sample text. Insert your text here. This is a sample text.',
        'Q8': 'Transforming Logistics<br>Through Smart Digital<br>Solutions.',
        'T9': 'Sustainability<br>&amp; Compliance',
        'P9': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text.',
        'B91': 'Carbon Footprint<br>Reduction', 'B92': 'Clean Energy<br>Adoption', 'B93': 'International<br>Trade Compliance', 'B94': 'Operational<br>Safety Excellence',
        'E9': 'This is a sample<br>&nbsp;text. Add text here.',
        'BT9': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
        'T10': 'Case Studies',
        'LA1': 'AUTOMOTIVE', 'LB1': 'LOGISTICS', 'LA2': 'MANUFACTURING', 'LB2': 'SUPPLY CHAIN', 'LA3': 'RETAIL', 'LB3': 'DISTRIBUTION', 'LA4': 'PROJECT', 'LB4': 'CARGO',
        'B101': 'Automotive Logistics', 'B102': 'Manufacturing Supply Chain', 'B103': 'Retail Distribution', 'B104': 'Project Cargo',
        'E10': 'This is a sample text. Insert your text here. Add text here. This is a sample text. Insert your text here...',
        'ALT11': 'Container ship from above', 'T11': 'Market &amp; Strategy',
        'P11': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text.',
        'M111': 'Expand Global Market Reach Strategically', 'M112': 'Advance Smart Logistics Technology Adoption', 'M113': 'Accelerate Digital Supply Chain Innovation',
        'M114': 'Deliver End-To-End Customer Experience', 'M115': 'Improve Sustainable Operational Worldwide',
        'ALT12': 'Street map', 'Q12': 'We provide shipping<br>and logistics solutions', 'TY': 'Thank You',
        'P12': 'This is a sample text. Insert your desired text here. Insert your desired text here. This is a sample text. This is a sample text.',
        'LOC': 'Location', 'LOCV': 'Your location here', 'PHO': 'Phone', 'PHOV': 'Add phone here',
        'SCAN': 'Scan to visit our website', 'WEB': 'www.yourwebsite.com',
        'MU': 'Maritime<br>University', 'MHV': 'Haribor View Ave', 'MOW': 'Oceanic Way', 'MPA': 'Port Access Rd',
        'MSS': 'Seaside<br>Elementary School', 'MDA': 'Dockside Ave', 'MCR': 'Cargo Rd', 'MLP': 'Logistics Park<br>Singapore',
        'MML': 'Marina Link Ave', 'MSL': 'Shipping Ln', 'MPD': 'Port Drive', 'MHF': 'Harborfront Ave', 'MHP': 'Harbor Point<br>Office Tower',
        'MCO': '<b>Global Shipping<br>Solutions</b><span>125 Harbor Business Center<br>Singapore 018956</span>',
    },
    'ar': {
        'ALT1': 'سفينة حاويات في البحر', 'G1': 'الشحن', 'G2': 'العالمي', 'G3': 'قالب عرض تقديمي',
        'G4': 'هذا نص توضيحي. أدرج النص المطلوب.',
        'B1': 'انتشار<br>عالمي', 'B2': 'حل<br>ذكي', 'B3': 'شريك<br>موثوق',
        'SUB': 'أضف عنوانًا فرعيًا هنا',
        'ALT2': 'منظر جوي لميناء حاويات', 'T2': 'نبذة عن<br>الشركة',
        'P2A': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي.',
        'H2': 'نقدّم حلولًا متكاملة<br>للشحن والخدمات اللوجستية.',
        'P2B': 'هذا نص توضيحي. أدرج النص المطلوب هنا. أدرج النص هنا. هذا نص توضيحي. أدرج النص المطلوب هنا.',
        'N21': '<bdi dir="ltr">98,7%</bdi>', 'L21': 'دقة الالتزام بالمواعيد', 'N22': '<bdi dir="ltr">826</bdi>', 'L22': 'شراكة عالمية',
        'ALT3': 'بنية سفينة في محطة حاويات', 'T3': 'شبكة الشحن<br>العالمية',
        'P3': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي.',
        'OFF': 'المكاتب', 'N31': '<bdi dir="ltr">38</bdi>', 'N32': '<bdi dir="ltr">56</bdi>', 'N33': '<bdi dir="ltr">81</bdi>', 'N34': '<bdi dir="ltr">27</bdi>',
        'R31': 'الأمريكتان', 'R32': 'أوروبا', 'R33': 'آسيا والمحيط الهادئ', 'R34': 'الشرق الأوسط وأفريقيا',
        'D3': 'هذا نص توضيحي.<br>أدرج النص هنا.',
        'ALT4': 'تسليم طرد', 'T4': 'الخدمات',
        'P4': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب. هذا نص توضيحي.',
        'S41': 'الشحن<br>البحري', 'S42': 'النقل متعدد<br>الوسائط', 'S43': 'التخليص<br>الجمركي', 'S44': 'حلول سلاسل<br>الإمداد',
        'E4': 'هذا نص<br>توضيحي.',
        'T5': 'الأسطول والعمليات', 'N51': '<bdi dir="ltr">4.8M</bdi>', 'N52': '<bdi dir="ltr">68</bdi>', 'N53': '<bdi dir="ltr">95</bdi>', 'N54': '<bdi dir="ltr">120</bdi>',
        'B51': 'الطاقة السنوية<br>لنقل البضائع', 'B52': 'سفن<br>الحاويات', 'B53': 'مراكز<br>التوزيع', 'B54': 'خطوط الشحن<br>النشطة',
        'ST51': 'تجميع البضائع', 'ST52': 'النقل البحري', 'ST53': 'التخليص الجمركي', 'ST54': 'التسليم النهائي',
        'SS5': 'هذا نص توضيحي',
        'T6': 'حلول سلاسل الإمداد',
        'B61': 'إدارة أوامر الشراء', 'B62': 'تجميع البضائع', 'B63': 'عمليات المستودعات', 'B64': 'مستندات التصدير',
        'B65': 'النقل', 'B66': 'عمليات الموانئ', 'B67': 'التخليص الجمركي', 'B68': 'توصيل الميل الأخير',
        'T7': 'الأداء', 'ALT7': 'رسم أعمدة شهري', 'KPI': 'مؤشرات الأداء',
        'N71': '<bdi dir="ltr">2.8M</bdi>', 'N72': '<bdi dir="ltr">98.2%</bdi>', 'N73': '<bdi dir="ltr">91%</bdi>', 'N74': '<bdi dir="ltr">97%</bdi>',
        'B71': 'الشحنات<br>السنوية', 'B72': 'التسليم<br>في الموعد', 'B73': 'استخدام<br>الأسطول', 'B74': 'رضا<br>العملاء',
        'ALT8': 'فريق يفحص معدات المستودع', 'T8': 'التقنية<br>والابتكار',
        'B81': 'تحسين المسارات بالذكاء الاصطناعي', 'B82': 'أتمتة المستودعات', 'B83': 'المنصة السحابية',
        'E8': 'هذا نص توضيحي. أدرج النص هنا. هذا نص توضيحي. أدرج النص هنا. هذا نص توضيحي.',
        'Q8': 'نحوّل الخدمات اللوجستية<br>عبر حلول رقمية<br>ذكية.',
        'T9': 'الاستدامة<br>والامتثال',
        'P9': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
        'B91': 'خفض البصمة<br>الكربونية', 'B92': 'اعتماد الطاقة<br>النظيفة', 'B93': 'الامتثال لأنظمة<br>التجارة الدولية', 'B94': 'التميّز في<br>السلامة التشغيلية',
        'E9': 'هذا نص توضيحي.<br>أضف النص هنا.',
        'BT9': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا.',
        'T10': 'دراسات الحالة',
        'LA1': 'السيارات', 'LB1': 'لوجستيات', 'LA2': 'التصنيع', 'LB2': 'سلسلة الإمداد', 'LA3': 'التجزئة', 'LB3': 'التوزيع', 'LA4': 'المشاريع', 'LB4': 'الشحن',
        'B101': 'لوجستيات السيارات', 'B102': 'سلسلة إمداد التصنيع', 'B103': 'توزيع التجزئة', 'B104': 'شحن المشاريع',
        'E10': 'هذا نص توضيحي. أدرج النص هنا. أضف النص هنا. هذا نص توضيحي. أدرج النص هنا...',
        'ALT11': 'سفينة حاويات من الأعلى', 'T11': 'السوق والاستراتيجية',
        'P11': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب.',
        'M111': 'توسيع الانتشار في الأسواق العالمية استراتيجيًا', 'M112': 'تعزيز تبنّي تقنيات اللوجستيات الذكية', 'M113': 'تسريع الابتكار الرقمي في سلاسل الإمداد',
        'M114': 'تقديم تجربة عملاء متكاملة من البداية إلى النهاية', 'M115': 'تحسين العمليات المستدامة حول العالم',
        'ALT12': 'خريطة شوارع', 'Q12': 'نقدّم حلول الشحن<br>والخدمات اللوجستية', 'TY': 'شكرًا لكم',
        'P12': 'هذا نص توضيحي. أدرج النص المطلوب هنا. أدرج النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي.',
        'LOC': 'الموقع', 'LOCV': 'موقعكم هنا', 'PHO': 'الهاتف', 'PHOV': 'أضف رقم الهاتف هنا',
        'SCAN': 'امسح الرمز لزيارة موقعنا', 'WEB': 'عنوان موقعكم الإلكتروني',
        'MU': 'الجامعة<br>البحرية', 'MHV': 'جادة هاريبور فيو', 'MOW': 'طريق المحيط', 'MPA': 'طريق مدخل الميناء',
        'MSS': 'مدرسة الساحل<br>الابتدائية', 'MDA': 'جادة الرصيف', 'MCR': 'طريق الشحن', 'MLP': 'المجمع اللوجستي<br>سنغافورة',
        'MML': 'جادة مارينا لينك', 'MSL': 'ممر الشحن', 'MPD': 'طريق الميناء', 'MHF': 'جادة واجهة الميناء', 'MHP': 'برج هاربور بوينت<br>للمكاتب',
        'MCO': '<b>حلول الشحن<br>العالمي</b><span>مركز هاربور للأعمال <bdi dir="ltr">125</bdi><br>سنغافورة <bdi dir="ltr">018956</bdi></span>',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'ops', 'icon': '🚢',
    'name': 'الشحن العالمي', 'nameEn': 'Global Shipping',
    'description': 'اثنتا عشرة شريحة لشركة شحن: غلاف ونبذة وشبكة مكاتب وخدمات وأسطول وأداء وتقنية واستدامة ودراسات حالة وخاتمة',
    'descriptionEn': 'Twelve slides for a shipping company: cover, about, offices, services, fleet, KPIs, tech, sustainability, cases',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'نبذة عن الشركة', 'titleEn': 'About the Company', 'needsData': True},
        {'title': 'شبكة الشحن العالمية', 'titleEn': 'Global Shipping Network', 'needsData': True},
        {'title': 'الخدمات', 'titleEn': 'Services'},
        {'title': 'الأسطول والعمليات', 'titleEn': 'Fleet & Operations', 'needsData': True},
        {'title': 'حلول سلاسل الإمداد', 'titleEn': 'Supply Chain Solutions'},
        {'title': 'الأداء', 'titleEn': 'Performance', 'needsData': True},
        {'title': 'التقنية والابتكار', 'titleEn': 'Technology & Innovation'},
        {'title': 'الاستدامة والامتثال', 'titleEn': 'Sustainability & Compliance'},
        {'title': 'دراسات الحالة', 'titleEn': 'Case Studies'},
        {'title': 'السوق والاستراتيجية', 'titleEn': 'Market & Strategy'},
        {'title': 'شكرًا لكم', 'titleEn': 'Thank You'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور والحواف المشطوفة، وغيّر النصوص والأرقام فقط؛ أرقام رسم الأعمدة في شريحة الأداء تُعدَّل في كتلة chart-data (التسميات والقيم والحد الأعلى).',
}
