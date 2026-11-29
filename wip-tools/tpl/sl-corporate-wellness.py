# -*- coding: utf-8 -*-
# نموذج «برنامج العافية المؤسسية»: اثنتا عشرة شريحة بهوية كحلية وفيروزية على خلفيات بيضاء ولوحات فاتحة،
# مع موجات زرقاء متدرّجة وصور فوتوغرافية بزاوية مدوّرة واسعة.
KEY = 'sl-corporate-wellness'
TITLE = {'ar': 'برنامج العافية المؤسسية', 'en': 'Corporate Wellness Program'}
COMMENT = 'نموذج «برنامج العافية المؤسسية»: عناوين كحلية بجزء غامق وجزء رفيع، أرقام وأيقونات خطية فيروزية، لوحات فاتحة بزاوية مدوّرة، موجات زرقاء SVG تُعكس للعربية، وصور فوتوغرافية بزاوية مدوّرة واسعة.'
VARS = ('--ink: #0D0D0D; --navy: #172A4F; --accent: #5A9AA3; --teal: #5A9AA3; --panel: #E9F3F4; --gray: #7F7F7F; '
        '--line: #D5DFE0; --bg: #FFFFFF;')

A = '/templates/freeform/sl-corporate-wellness/assets/'

# ---------- الأيقونات الخطية (لون currentColor) ----------
def ic(body):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">' + body + '</svg>')

ICONS = {
    'smile': ic('<circle cx="12" cy="12" r="10"/><path d="M7.5 10.2q1.5-2 3 0M13.5 10.2q1.5-2 3 0M7.5 14q4.5 4.5 9 0"/>'),
    'hands': ic('<path d="M2 9.5h4.5l3.5-2.2h4.6l2.4 1.6h5"/><path d="M2 14.5h4.5l3.6 2.4h3.4l4-3.2"/><path d="M8.8 11.6l2.6 1.8 3.2-2.6"/><path d="M17 8.9l-2.4 1.9"/>'),
    'sad': ic('<circle cx="12" cy="12" r="10"/><path d="M7.5 9.5q1.5 1.6 3 0M13.5 9.5q1.5 1.6 3 0M9.2 16.6q2.8-2.6 5.6 0"/><path d="M7.6 12.6c-1.2 1.6-1.2 3.2 0 3.2s1.2-1.6 0-3.2z"/>'),
    'fan': ic('<circle cx="12" cy="12" r="2.4"/><path d="M11 9.8C8.6 7.6 9 3.4 12.2 2.6c3 .3 4.6 3.4 2.6 6"/><path d="M14.4 12.6c3.2-.9 6.6 1.5 5.9 4.6-1.4 2.6-4.9 2.9-6.6.5"/><path d="M10.6 14.1c-.7 3.2-4.6 5-7.1 2.9-1.6-2.6-.1-5.7 2.9-5.9"/>'),
    'hearts': ic('<circle cx="12" cy="12" r="10"/><path d="M8.6 11.4l-1.9-1.8a1 1 0 0 1 1.9-1 1 1 0 0 1 1.9 1zM15.4 11.4l-1.9-1.8a1 1 0 0 1 1.9-1 1 1 0 0 1 1.9 1z"/><path d="M7.8 14.4q4.2 4 8.4 0"/>'),
    'gear': ic('<circle cx="12" cy="12" r="10"/><path d="M12 8.6l2.9 1.7v3.4L12 15.4l-2.9-1.7v-3.4z"/><circle cx="12" cy="12" r="1"/><path d="M12 4.6v1.6M12 17.8v1.6M5.6 8.3l1.4.8M17 14.9l1.4.8M5.6 15.7l1.4-.8M17 9.1l1.4-.8"/>'),
    'peak': ic('<path d="M12 3.2c.9 0 1.6.6 2 1.3l6.4 11.2c.9 1.6-.2 3.3-2 3.3H5.6c-1.8 0-2.9-1.7-2-3.3L10 4.5c.4-.7 1.1-1.3 2-1.3z"/><path d="M4.4 19c0-2.6 1.7-4.6 3.9-4.6s3.7 2 3.7 4.6M12 19c0-2.6 1.6-4.6 3.8-4.6s3.8 2 3.8 4.6"/><path d="M8.4 12.2c.8-1.6 2-2.4 3.6-2.4s2.8.8 3.6 2.4"/>'),
    'nodes': ic('<circle cx="12" cy="12" r="10"/><path d="M12 21.6V10.6M8 20.4v-5.8l-1.4-1.4M16 20.4v-5.8l1.4-1.4"/><circle cx="12" cy="8.6" r="1.6"/><circle cx="5.6" cy="12.2" r="1.4"/><circle cx="18.4" cy="12.2" r="1.4"/>'),
    'wave': ic('<path d="M2.5 15.5c2.6 0 2.6-1.6 5-1.6s2.6 1.6 5 1.6 2.6-1.6 5-1.6 2.4 1.6 4 1.6M2.5 19.5c2.6 0 2.6-1.6 5-1.6s2.6 1.6 5 1.6 2.6-1.6 5-1.6 2.4 1.6 4 1.6"/><path d="M4.5 13.4C5 8.5 8.6 5 13 5.2c3.4.2 5.4 3 4 5.2-1.2 1.8-4 1.3-4-.6 0-1.2 1-2 2.2-1.6"/><path d="M14.5 13.4c1.8-.4 3.6-1 4.8-2.6"/>'),
    'lotus': ic('<path d="M12 2v2.6M12 17.4v1.2"/><path d="M12 4.6l1.2 1.4-1.2 1.4-1.2-1.4z"/><circle cx="12" cy="12" r="2.6"/><circle cx="7.2" cy="12" r="1.6"/><circle cx="16.8" cy="12" r="1.6"/><path d="M12 7.4v2M8.8 12h.6M14.6 12h.6M12 14.6v2.8M10.6 22l1.4-3.4 1.4 3.4z"/>'),
    'pills': ic('<rect x="3" y="3" width="18" height="18" rx="4"/><rect x="7" y="6.6" width="10" height="4.4" rx="2.2"/><rect x="7" y="13" width="10" height="4.4" rx="2.2"/><path d="M12 6.6V11M12 13v4.4"/>'),
    'wallet': ic('<path d="M3.5 9.5a2 2 0 0 1 2-2h12.5a2 2 0 0 1 2 2v1.5"/><path d="M20 15v1.5a2 2 0 0 1-2 2H5.5a2 2 0 0 1-2-2v-7"/><path d="M20 11h-3.2a2 2 0 0 0 0 4H20.5v-4z"/><path d="M6 7.5l4.4-3.6 2.4 2.4 1.4-1.4 2.6 2.6"/>'),
    'barbell': ic('<path d="M3.5 4.5v4M6 3.5v6M18 3.5v6M20.5 4.5v4M6 6.5h12M8.6 6.5V21M15.4 6.5V21M8.6 12h6.8M8.6 17h6.8M6.6 21h3.8M13.6 21h3.8"/>'),
    'head': ic('<path d="M7.4 21.5v-3.6C5 16.4 3.6 13.6 3.6 10.6 3.6 5.8 7.4 2.5 12 2.5c4.6 0 8 3.2 8.2 7.6l1.6 3.4h-1.8v3.2c0 1.2-1 2.2-2.2 2.2h-2.4v2.6"/><path d="M8 9.4c1.2-1.8 3.4-1.8 4 0 .6 1.8 2.6 1.8 3.4.2M8.2 13.2c1.2 1.2 2.6 1.2 3.6 0"/>'),
    'monitor': ic('<rect x="3" y="3.6" width="18" height="12.6" rx="3"/><path d="M12 16.2v4M8.4 20.2h7.2"/>'),
    'person': ic('<circle cx="12" cy="6.4" r="3.6"/><path d="M8.4 5.6c1.6.8 5.6.8 7.2 0"/><path d="M4.6 21.4v-3.6a5.2 5.2 0 0 1 5.2-5.2h4.4a5.2 5.2 0 0 1 5.2 5.2v3.6z"/><path d="M12 12.6v8.8M10.2 12.6l1.8 2.6 1.8-2.6M8.2 17.4v4M15.8 17.4v4"/>'),
    'globe': ic('<circle cx="13.4" cy="13.4" r="8.2"/><path d="M5.2 13.4h16.4M13.4 5.2c-3.2 3.4-3.2 13 0 16.4 3.2-3.4 3.2-13 0-16.4"/><circle cx="16.8" cy="13.4" r="1.8"/><circle cx="5.8" cy="5.8" r="2.8"/><path d="M5.8 8.6v3"/>'),
}

QUOTE = ('<svg class="qt" viewBox="0 0 34 24" fill="currentColor" aria-hidden="true">'
         '<path d="M7.6 0A7.6 7.6 0 0 0 0 7.6c0 4.1 3.2 7.4 7.2 7.6-.6 2.6-2.6 4.6-5.4 5.6L3 24c6.4-1.6 12-6.6 12.2-15.8V7.6A7.6 7.6 0 0 0 7.6 0z"/>'
         '<path transform="translate(18.6 0)" d="M7.6 0A7.6 7.6 0 0 0 0 7.6c0 4.1 3.2 7.4 7.2 7.6-.6 2.6-2.6 4.6-5.4 5.6L3 24c6.4-1.6 12-6.6 12.2-15.8V7.6A7.6 7.6 0 0 0 7.6 0z"/></svg>')

LOGO = ('<svg viewBox="0 0 56 58" aria-hidden="true"><rect x="9" y="9" width="38" height="40" rx="13" transform="rotate(-9 28 29)" '
        'fill="none" stroke="currentColor" stroke-width="9"/></svg>')

# ---------- الموجات (SVG بإحداثيات الشرائح الأصلية) ----------
GLOBAL_DEFS = ('<defs>'
    '<linearGradient id="cwBack" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A80C6"/><stop offset=".55" stop-color="#3B5C9C"/><stop offset="1" stop-color="#2F4D83"/></linearGradient>'
    '<linearGradient id="cwFront" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A5DA0"/><stop offset="1" stop-color="#2D497F"/></linearGradient>'
    '<linearGradient id="cwShade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A80C6"/><stop offset=".55" stop-color="#3A5897"/><stop offset="1" stop-color="#1E2F5A"/></linearGradient>'
    '<linearGradient id="cwDeep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E497F"/><stop offset="1" stop-color="#3D61A6"/></linearGradient>'
    '<linearGradient id="cwRise" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26406F"/><stop offset=".6" stop-color="#46699F"/><stop offset="1" stop-color="#5A80C6"/></linearGradient>'
    '<linearGradient id="cwSink" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A80C6"/><stop offset=".55" stop-color="#4A6CAE"/><stop offset="1" stop-color="#1A2850"/></linearGradient>'
    '<linearGradient id="cwFade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1F3360" stop-opacity="0"/><stop offset=".6" stop-color="#1F3360" stop-opacity=".6"/></linearGradient>'
    '<linearGradient id="cwBig" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A80C6"/><stop offset=".45" stop-color="#3A5B99"/><stop offset="1" stop-color="#2C4677"/></linearGradient>'
    '</defs>')

# الموجة السفلية المشتركة: إطار 1280×90 (الأصل y من 630 إلى 720)
WAVE_A = ('<svg class="wv wa" viewBox="0 0 1280 90" preserveAspectRatio="none" aria-hidden="true">'
          '<path fill="url(#cwBack)" d="M0,28 C80,30 150,46 224,60 C330,38 450,20 525,20 C580,20 620,25 660,30 L660,90 L0,90 Z"/>'
          '<path fill="url(#cwFront)" d="M320,90 C430,64 540,36 634,27 C680,22 720,19 755,19 C850,19 960,45 1062,60 L1280,60 L1280,90 Z"/>'
          '<path fill="url(#cwFront)" d="M0,28 C80,30 150,46 224,60 C200,70 120,80 0,84 Z" opacity=".55"/>'
          '<path fill="url(#cwShade)" d="M1062,60 C1140,48 1220,30 1280,29 L1280,82 C1220,82 1150,74 1062,60 Z"/>'
          '</svg>')
# الموجة الركنية (الأصل: شريحة 6 من x=825 إلى 1280)
WAVE_B = ('<svg class="wv wb" viewBox="825 0 455 85" preserveAspectRatio="none" aria-hidden="true">'
          '<path fill="url(#cwRise)" d="M1026,64 C1078,30 1120,12 1160,12 C1202,12 1228,33 1254,46 C1200,68 1150,84 1110,84 C1075,84 1052,77 1030,67 Z"/>'
          '<path fill="url(#cwDeep)" d="M825,0 C880,25 930,77 985,77 C1005,77 1018,72 1034,65 C1080,35 1120,17 1160,17 C1200,17 1225,38 1248,50 C1262,59 1270,65 1280,65 L1280,0 Z"/>'
          '</svg>')
# الموجة السفلية اليمنى (الأصل: شريحة 12 من x=680، y=600)
WAVE_C = ('<svg class="wv wc" viewBox="680 600 600 120" preserveAspectRatio="none" aria-hidden="true">'
          '<path fill="url(#cwSink)" d="M968,635 C1000,622 1030,615 1060,615 C1120,615 1180,635 1232,655 L1232,720 L968,720 Z"/>'
          '<path fill="url(#cwFront)" d="M700,720 C780,680 840,621 905,621 C980,621 1050,699 1125,699 C1180,699 1230,640 1280,636 L1280,720 Z"/>'
          '</svg>')

STYLE = """  .abs { position: absolute; margin: 0; }
  .panel { position: absolute; background: var(--panel); }
  .ph { position: absolute; display: block; object-fit: cover; }
  .wv { position: absolute; display: block; }
  .wa { top: 630px; inset-inline-start: 0; width: 1280px; height: 90px; }
  .wa.top { top: 0; transform: rotate(180deg); }
  html[dir="rtl"] .wa, html[dir="rtl"] .wb, html[dir="rtl"] .wc, html[dir="rtl"] .flipx { transform: scaleX(-1); }
  html[dir="rtl"] .wa.top { transform: scaleY(-1); }
  /* العناوين: جزء غامق وجزء رفيع */
  .ttl { position: absolute; top: 70px; inset-inline-start: 84px; margin: 0; font-size: 54px; line-height: 63px; font-weight: 300; color: var(--navy); letter-spacing: -1.6px; white-space: nowrap; }
  .ttl b { font-weight: 700; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-size: 50px; line-height: 70px; font-weight: 400; }
  html[lang="ar"] .ttl b { font-weight: 800; }
  .h { margin: 0; font-size: 22px; line-height: 29px; font-weight: 700; color: var(--ink); letter-spacing: -.2px; }
  .p { margin: 0; font-size: 18px; line-height: 25.5px; font-weight: 400; color: var(--gray); }
  html[lang="ar"] .h { letter-spacing: 0; font-size: 22px; line-height: 31px; }
  html[lang="ar"] .p { font-size: 17.5px; line-height: 27px; }
  .ico { position: absolute; width: 48px; height: 48px; color: var(--teal); }
  .ico svg { width: 100%; height: 100%; }
  .num { margin: 0; font-size: 34px; line-height: 40px; font-weight: 700; color: var(--navy); }
  .vl { position: absolute; width: 1px; background: var(--line); }

  /* ===== 1) الغلاف ===== */
  .s1 .ph { top: 0; inset-inline-start: 590px; width: 690px; height: 640px; }
  html[dir="rtl"] .s1 .ph { transform: scaleX(-1); }
  .s1 .cov { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  .s1 .logo { position: absolute; top: 77px; inset-inline-start: 85px; width: 56px; height: 58px; color: var(--navy); }
  .s1 .lg { top: 84px; inset-inline-start: 165px; font-size: 16px; line-height: 23px; letter-spacing: 2px; color: var(--navy); }
  html[lang="ar"] .s1 .lg { letter-spacing: 0; font-size: 17px; line-height: 24px; }
  .s1 .c { position: absolute; margin: 0; font-size: 80px; line-height: 90px; font-weight: 700; color: var(--navy); letter-spacing: -1px; white-space: nowrap; }
  .s1 .c1 { top: 206px; inset-inline-start: 106px; }
  .s1 .box { position: absolute; top: 297px; inset-inline-start: 71px; width: 542px; height: 110px; border-radius: 6px; background: #579CA3; }
  .s1 .c2 { top: 307px; inset-inline-start: 106px; color: #FFFFFF; }
  .s1 .c3 { top: 413px; inset-inline-start: 106px; }
  html[lang="ar"] .s1 .c { font-weight: 800; letter-spacing: 0; font-size: 84px; line-height: 104px; }
  html[lang="ar"] .s1 .c1 { top: 192px; } html[lang="ar"] .s1 .c2 { top: 300px; } html[lang="ar"] .s1 .c3 { top: 402px; }
  .s1 .rule { position: absolute; top: 537px; inset-inline-start: 0; width: 603px; height: 3px; background: #A3C1C9; }
  .s1 .dot { position: absolute; top: 532px; inset-inline-start: 597px; width: 13px; height: 13px; border-radius: 50%; background: #99C6CB; }
  .s1 .sub { top: 575px; inset-inline-start: 107px; font-size: 29px; line-height: 36px; letter-spacing: 5.4px; color: #579CA3; white-space: nowrap; }
  html[lang="ar"] .s1 .sub { letter-spacing: 1px; font-size: 32px; font-weight: 500; }

  /* ===== 2) الملخص التنفيذي ===== */
  .s2 .panel { top: 0; inset-inline-start: 0; width: 552px; height: 275px; }
  .s2 .ph { top: 0; inset-inline-start: 552px; width: 728px; height: 308px; border-end-start-radius: 70px; }
  .s2 .big { top: 368px; inset-inline-start: 82px; font-size: 72px; line-height: 90px; font-weight: 700; color: var(--teal); letter-spacing: -.5px; }
  .s2 .ha { top: 485px; inset-inline-start: 83px; } .s2 .pa { top: 518px; inset-inline-start: 83px; width: 400px; }
  .s2 .i2 { top: 363px; inset-inline-start: 587px; } .s2 .i3 { top: 363px; inset-inline-start: 917px; }
  .s2 .hb { top: 460px; inset-inline-start: 592px; } .s2 .pb { top: 520px; inset-inline-start: 592px; width: 245px; }
  .s2 .hc { top: 460px; inset-inline-start: 922px; } .s2 .pc { top: 520px; inset-inline-start: 922px; width: 245px; }
  html[lang="ar"] .s2 .pa, html[lang="ar"] .s2 .pb, html[lang="ar"] .s2 .pc { top: 524px; }

  /* ===== 3) لماذا تهمّ العافية ===== */
  .s3 .ttl { top: 72px; }
  .s3 .lead { top: 97px; inset-inline-start: 783px; width: 400px; }
  .s3 .panel, .s5 .panel { top: 248px; inset-inline-start: 0; width: 1280px; height: 472px; border-start-end-radius: 60px; }
  .s3 .col { position: absolute; top: 305px; width: 340px; }
  .s3 .col .ico { position: static; display: block; }
  .s3 .col .h { margin-top: 44px; }
  .s3 .col ul { list-style: none; margin: 17px 0 0; padding: 0; }
  .s3 .col li { position: relative; padding-inline-start: 29px; margin-bottom: 8px; }
  .s3 .col li::before { content: "\\2726"; position: absolute; inset-inline-start: 0; top: 0; color: var(--teal); font-size: 15px; }
  .s3 .k1 { inset-inline-start: 80px; } .s3 .k2 { inset-inline-start: 492px; } .s3 .k3 { inset-inline-start: 903px; }
  .s3 .col .h, .s3 .col ul { margin-inline-start: 4px; }
  .s3 .col ul { width: 292px; }
  html[lang="ar"] .s3 .col { width: 360px; } html[lang="ar"] .s3 .col ul { width: auto; }
  .s3 .v1 { top: 307px; height: 285px; inset-inline-start: 432px; } .s3 .v2 { top: 307px; height: 285px; inset-inline-start: 844px; }

  /* ===== 4) الاستراتيجية والرؤية ===== */
  .s4 .col { position: absolute; top: 135px; width: 330px; }
  .s4 .col .ico { position: static; display: block; }
  .s4 .col .h { margin-top: 54px; } .s4 .col .p { margin-top: 13px; width: 300px; }
  .s4 .k1 { inset-inline-start: 74px; } .s4 .k2 { inset-inline-start: 489px; } .s4 .k3 { inset-inline-start: 900px; }
  .s4 .k1 .h, .s4 .k1 .p { margin-inline-start: -2px; } .s4 .k3 .h, .s4 .k3 .p { margin-inline-start: 5px; }
  .s4 .v1 { top: 118px; height: 228px; inset-inline-start: 432px; } .s4 .v2 { top: 118px; height: 228px; inset-inline-start: 848px; }
  .s4 .panel { top: 415px; inset-inline-start: 0; width: 520px; height: 305px; }
  .s4 .ph { top: 389px; inset-inline-start: 453px; width: 827px; height: 331px; border-start-start-radius: 70px; }
  .s4 .ttl { top: 470px; font-size: 58px; line-height: 64px; letter-spacing: -1.8px; }
  html[lang="ar"] .s4 .ttl { font-size: 54px; line-height: 70px; top: 458px; }

  /* ===== 5) ركائز البرنامج ===== */
  .s5 .lead { top: 75px; inset-inline-start: 848px; width: 345px; }
  html[lang="ar"] .s5 .lead, html[lang="ar"] .s8 .lead { width: 340px; }
  .s5 .panel { top: 193px; height: 527px; }
  .s5 .col { position: absolute; top: 262px; width: 245px; }
  .s5 .col .ico { position: static; display: block; margin-top: 74px; }
  .s5 .col .h { margin-top: 42px; } .s5 .col .p { margin-top: 11px; }
  .s5 .k1 { inset-inline-start: 83px; } .s5 .k2 { inset-inline-start: 385px; } .s5 .k3 { inset-inline-start: 688px; } .s5 .k4 { inset-inline-start: 991px; }
  .s5 .k1 .ico, .s5 .k4 .ico { margin-inline-start: -4px; }
  .s5 .vl { top: 256px; height: 331px; } .s5 .v1 { inset-inline-start: 348px; } .s5 .v2 { inset-inline-start: 651px; } .s5 .v3 { inset-inline-start: 954px; }

  /* ===== 6) عروض البرنامج ===== */
  .s6 .wb { top: 0; inset-inline-start: 825px; width: 455px; height: 85px; }
  .s6 .cell { position: absolute; width: 340px; }
  .s6 .cell .ico { position: static; display: block; }
  .s6 .cell .h { margin-top: 30px; } .s6 .cell .p { margin-top: 10px; }
  .s6 .r1 { top: 205px; } .s6 .r2 { top: 420px; }
  .s6 .r2 .h { margin-top: 32px; }
  .s6 .c1 { inset-inline-start: 72px; } .s6 .c2 { inset-inline-start: 509px; } .s6 .c3 { inset-inline-start: 946px; }
  .s6 .c1 .ico, .s6 .c3 .ico { margin-inline-start: 6px; } .s6 .c2 .ico { margin-inline-start: 4px; }
  .s6 .vl { top: 205px; height: 358px; } .s6 .v1 { inset-inline-start: 430px; } .s6 .v2 { inset-inline-start: 867px; }
  .s6 .hl { position: absolute; top: 384px; inset-inline-start: 62px; width: 1113px; height: 1px; background: #E4E9EA; }
  .s6 .foot { position: absolute; top: 615px; inset-inline-start: 0; width: 1280px; height: 105px; background: var(--panel); border-start-end-radius: 22px; }
  .s6 .fp { top: 642px; inset-inline-start: 72px; width: 1140px; }
  html[lang="ar"] .s6 .fp { top: 641px; }

  /* ===== 7) رحلة العافية ===== */
  .s7 .panel { top: 312px; inset-inline-start: 0; width: 1280px; height: 408px; border-start-end-radius: 70px; }
  .s7 .ph { top: 0; inset-inline-start: 0; width: 731px; height: 330px; border-end-end-radius: 70px; }
  .s7 .ttl { top: 72px; inset-inline-start: 828px; font-size: 46px; line-height: 52px; letter-spacing: -1.4px; }
  html[lang="ar"] .s7 .ttl { font-size: 46px; line-height: 64px; top: 58px; }
  .s7 .tl { position: absolute; top: 402px; inset-inline-start: 88px; width: 1108px; height: 3px; background: var(--navy); }
  .dia { position: absolute; width: 19px; height: 19px; transform: rotate(45deg); border-radius: 3px; background: var(--navy); }
  .s7 .dia { top: 394px; }
  .s7 .d1 { inset-inline-start: 79px; } .s7 .d2 { inset-inline-start: 400px; } .s7 .d3 { inset-inline-start: 701px; } .s7 .d4 { inset-inline-start: 1001px; }
  .s7 .col { position: absolute; top: 443px; width: 240px; }
  .s7 .col .num { color: var(--teal); }
  .s7 .col .h { margin-top: 24px; } .s7 .col .p { margin-top: 7px; width: 215px; }
  .s7 .k1 { inset-inline-start: 83px; } .s7 .k2 { inset-inline-start: 386px; } .s7 .k3 { inset-inline-start: 689px; } .s7 .k4 { inset-inline-start: 992px; }

  /* ===== 8) الأثر على الأعمال ===== */
  .s8 .panel { top: 312px; inset-inline-start: 0; width: 1280px; height: 408px; }
  .s8 .big { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  .s8 .lead { top: 79px; inset-inline-start: 848px; width: 345px; }
  .s8 .card { position: absolute; top: 207px; width: 350px; height: 444px; background: #FFFFFF; border-radius: 14px; }
  .s8 .card .ph { position: static; width: 350px; height: 272px; border-radius: 14px; }
  .s8 .card .h { margin: 33px 34px 0; } .s8 .card .p { margin: 12px 34px 0; }
  .s8 .k1 { inset-inline-start: 85px; } .s8 .k2 { inset-inline-start: 465px; } .s8 .k3 { inset-inline-start: 845px; }

  /* ===== 9) مقاييس النجاح ===== */
  .s9 .side { position: absolute; top: 0; inset-inline-start: 800px; width: 480px; height: 720px; background: var(--panel); border-start-start-radius: 100px; }
  .s9 .ttl b { letter-spacing: -1.6px; }
  html[lang="ar"] .s9 .ttl { font-size: 44px; } html[lang="ar"] .s9 .ttl b { letter-spacing: 0; }
  .s9 .sub { top: 153px; inset-inline-start: 84px; width: 640px; }
  .s9 .chart { position: absolute; top: 255px; inset-inline-start: 70px; width: 640px; height: 405px; }
  .s9 .kpi { position: absolute; inset-inline-start: 883px; width: 340px; }
  .s9 .kpi .num { color: var(--teal); font-size: 36px; line-height: 40px; letter-spacing: -.8px; }
  .s9 .kpi .h { margin-top: 14px; } .s9 .kpi .p { margin-top: 10px; width: 330px; }
  .s9 .m1 { top: 82px; } .s9 .m2 { top: 295px; } .s9 .m3 { top: 508px; }

  /* ===== 10) خارطة طريق التنفيذ ===== */
  .s10 .ttl { top: 113px; }
  .s10 .panel { top: 225px; inset-inline-start: 0; width: 1280px; height: 369px; border-start-end-radius: 60px; }
  .s10 .tl { position: absolute; top: 593px; inset-inline-start: 0; width: 1280px; height: 3px; background: var(--teal); }
  .s10 .dia { top: 585px; background: var(--teal); width: 20px; height: 20px; }
  .s10 .d1 { inset-inline-start: 89px; } .s10 .d2 { inset-inline-start: 381px; } .s10 .d3 { inset-inline-start: 679px; } .s10 .d4 { inset-inline-start: 982px; }
  .s10 .col { position: absolute; top: 300px; width: 240px; }
  .s10 .col .p { margin-top: 17px; width: 215px; }
  .s10 .ph1 { position: absolute; top: 513px; margin: 0; font-size: 31px; line-height: 40px; font-weight: 700; color: var(--teal); }
  .s10 .k1 { inset-inline-start: 83px; } .s10 .k2 { inset-inline-start: 382px; } .s10 .k3 { inset-inline-start: 682px; } .s10 .k4 { inset-inline-start: 982px; }
  .s10 .fp { top: 653px; inset-inline-start: 84px; width: 1120px; }

  /* ===== 11) قصص النجاح ===== */
  .s11 .wb { top: 0; inset-inline-start: 578px; width: 702px; height: 131px; }
  .s11 .q { position: absolute; background: var(--panel); border-radius: 20px; }
  .s11 .q .qt { position: absolute; width: 33px; height: 23px; color: var(--teal); }
  html[dir="rtl"] .s11 .qt { transform: scaleX(-1); }
  .s11 .q1 { top: 187px; inset-inline-start: 73px; width: 533px; height: 481px; }
  .s11 .q1 .qt { top: 56px; inset-inline-start: 53px; }
  .s11 .q1 .big { position: absolute; top: 96px; inset-inline-start: 56px; width: 420px; margin: 0; font-size: 28px; line-height: 38.5px; color: var(--gray); }
  html[lang="ar"] .s11 .q1 .big { font-size: 27px; line-height: 42px; }
  .s11 .av { position: absolute; top: 371px; inset-inline-start: 50px; width: 76px; height: 76px; border-radius: 50%; object-fit: cover; }
  .s11 .nm { position: absolute; top: 384px; inset-inline-start: 143px; }
  .s11 .nm .p { margin-top: 3px; }
  .s11 .q2 { top: 187px; inset-inline-start: 631px; width: 576px; height: 210px; }
  .s11 .q3 { top: 417px; inset-inline-start: 631px; width: 278px; height: 251px; }
  .s11 .q4 { top: 417px; inset-inline-start: 933px; width: 274px; height: 251px; }
  .s11 .q2 .qt, .s11 .q3 .qt, .s11 .q4 .qt { top: 35px; inset-inline-start: 31px; }
  .s11 .q4 .qt { inset-inline-start: 34px; }
  .s11 .qp { position: absolute; top: 71px; inset-inline-start: 33px; margin: 0; }
  .s11 .q2 .qp { width: 490px; } .s11 .q3 .qp { width: 190px; } .s11 .q4 .qp { width: 190px; inset-inline-start: 36px; }
  .s11 .qn { position: absolute; margin: 0; font-size: 20px; line-height: 26px; font-weight: 700; color: var(--ink); }
  .s11 .q2 .qn { top: 154px; inset-inline-start: 33px; } .s11 .q3 .qn { top: 193px; inset-inline-start: 32px; } .s11 .q4 .qn { top: 193px; inset-inline-start: 34px; }

  /* ===== 12) الخطوات التالية ===== */
  .s12 .panel { top: 0; inset-inline-start: 0; width: 1280px; height: 245px; }
  .s12 .ph { top: 204px; inset-inline-start: 0; width: 640px; height: 516px; border-start-end-radius: 70px; }
  .s12 .lead { top: 86px; inset-inline-start: 711px; width: 485px; }
  .s12 .wc { top: 600px; inset-inline-start: 680px; width: 600px; height: 120px; }
  .s12 ol { position: absolute; top: 303px; inset-inline-start: 711px; width: 470px; list-style: none; margin: 0; padding: 0; }
  .s12 li { display: flex; gap: 0; margin-bottom: 23px; }
  .s12 li b { flex: none; width: 60px; font-size: 20px; line-height: 27px; font-weight: 700; color: var(--navy); }
  .s12 li:nth-child(2n) b { color: var(--teal); }
  .s12 li .p { width: 400px; }"""


def ico(name, cls=''):
    return '<div class="ico%s">%s</div>' % ((' ' + cls) if cls else '', ICONS[name])


S1 = ('\n    <img class="ph" src="' + A + 's1-stretch.jpg" alt="§ALT1§">'
      '\n    <svg class="cov flipx" viewBox="0 0 1280 720" aria-hidden="true">'
      '<path fill="#FFFFFF" d="M0,0 L606,0 C690,90 748,220 764,360 C778,480 776,600 796,668 L0,690 Z"/>'
      '<path fill="#24407A" d="M0,668 C250,690 600,694 790,664 C1000,628 1150,560 1280,503 L1280,720 L0,720 Z"/>'
      '<path fill="#30508A" d="M0,700 C400,708 720,702 880,678 C1050,650 1180,592 1280,548 L1280,720 L0,720 Z"/>'
      '</svg>'
      '\n    <div class="logo">' + LOGO + '</div><p class="abs lg">§LG1§<br>§LG2§</p>'
      '\n    <h1 class="c c1">§C1§</h1><div class="box"></div><p class="c c2">§C2§</p><p class="c c3">§C3§</p>'
      '\n    <div class="rule"></div><div class="dot"></div><p class="abs sub">§C4§</p>\n  ')

S2 = ('\n    <div class="panel"></div><img class="ph" src="' + A + 's2-team.jpg" alt="§ALT2§">'
      '\n    <h1 class="ttl">§T2§</h1>' + WAVE_A +
      '\n    <p class="abs big">§N2§</p><h2 class="abs h ha">§H2A§</h2><p class="abs p pa">§P2A§</p>'
      '\n    ' + ico('smile', 'i2') + '<h2 class="abs h hb">§H2B§</h2><p class="abs p pb">§P2B§</p>'
      '\n    ' + ico('hands', 'i3') + '<h2 class="abs h hc">§H2C§</h2><p class="abs p pc">§P2B§</p>\n  ')


def col3(k, icon, h):
    return ('<div class="col k%d">%s<h2 class="h">§%s§</h2><ul class="p"><li>§B1§</li><li>§B2§</li><li>§B3§</li><li>§B4§</li></ul></div>'
            % (k, ico(icon), h))


S3 = ('\n    <h1 class="ttl">§T3§</h1><p class="abs p lead">§P2A§</p>'
      '\n    <div class="panel"></div>' + WAVE_A +
      '\n    ' + col3(1, 'sad', 'H3A') + col3(2, 'fan', 'H3B') + col3(3, 'hearts', 'H3C') +
      '<div class="vl v1"></div><div class="vl v2"></div>\n  ')

S4 = ('\n    ' + WAVE_A.replace('class="wv wa"', 'class="wv wa top"') +
      '\n    <div class="col k1">' + ico('gear') + '<h2 class="h">§H4A§</h2><p class="p">§P4§</p></div>'
      '<div class="col k2">' + ico('peak') + '<h2 class="h">§H4B§</h2><p class="p">§P4§</p></div>'
      '<div class="col k3">' + ico('nodes') + '<h2 class="h">§H4C§</h2><p class="p">§P4§</p></div>'
      '<div class="vl v1"></div><div class="vl v2"></div>'
      '\n    <div class="panel"></div><img class="ph" src="' + A + 's4-yoga.jpg" alt="§ALT4§">'
      '\n    <h1 class="ttl">§T4§</h1>\n  ')


def col5(k, icon, n, h):
    return ('<div class="col k%d"><p class="num">%s</p>%s<h2 class="h">§%s§</h2><p class="p">§P5§</p></div>' % (k, n, ico(icon), h))


S5 = ('\n    <h1 class="ttl">§T5§</h1><p class="abs p lead">§P2B§</p>'
      '\n    <div class="panel"></div>' + WAVE_A +
      '\n    ' + col5(1, 'wave', '§N01§', 'H5A') + col5(2, 'lotus', '§N02§', 'H5B') + col5(3, 'pills', '§N03§', 'H5C') + col5(4, 'wallet', '§N04§', 'H5D') +
      '<div class="vl v1"></div><div class="vl v2"></div><div class="vl v3"></div>\n  ')


def cell6(r, c, icon, h):
    return '<div class="cell r%d c%d">%s<h2 class="h">§%s§</h2><p class="p">§B1§</p></div>' % (r, c, ico(icon), h)


S6 = ('\n    ' + WAVE_B + '<h1 class="ttl">§T6§</h1>'
      '\n    ' + cell6(1, 1, 'barbell', 'H6A') + cell6(1, 2, 'head', 'H6B') + cell6(1, 3, 'monitor', 'H6C')
      + cell6(2, 1, 'person', 'H6D') + cell6(2, 2, 'globe', 'H6E') + cell6(2, 3, 'smile', 'H6F') +
      '<div class="vl v1"></div><div class="vl v2"></div><div class="hl"></div>'
      '\n    <div class="foot"></div><p class="abs p fp">§P6F§</p>\n  ')


def col7(k, n, h):
    return '<div class="col k%d"><p class="num">%s</p><h2 class="h">§%s§</h2><p class="p">§P7§</p></div>' % (k, n, h)


S7 = ('\n    <div class="panel"></div><img class="ph" src="' + A + 's7-reception.jpg" alt="§ALT7§">'
      '\n    <h1 class="ttl">§T7§</h1>'
      '\n    <div class="tl"></div><div class="dia d1"></div><div class="dia d2"></div><div class="dia d3"></div><div class="dia d4"></div>'
      '\n    ' + col7(1, '§N01§', 'H7A') + col7(2, '§N02§', 'H7B') + col7(3, '§N03§', 'H7C') + col7(4, '§N04§', 'H7D') + '\n  ')


def card8(k, img, alt, h):
    return ('<div class="card k%d"><img class="ph" src="%s%s.jpg" alt="§%s§"><h2 class="h">§%s§</h2><p class="p">§P4§</p></div>'
            % (k, A, img, alt, h))


S8 = ('\n    <div class="panel"></div>'
      '<svg class="big flipx" viewBox="0 0 1280 720" aria-hidden="true">'
      '<path fill="url(#cwBig)" d="M0,533 C150,548 300,500 450,487 C600,478 740,503 830,516 C960,536 1110,546 1200,524 C1240,514 1262,506 1280,505 L1280,720 L0,720 Z"/>'
      '<path fill="url(#cwFade)" d="M1000,590 C1110,640 1200,692 1280,697 L1280,720 L1000,720 Z"/>'
      '</svg>'
      '\n    <h1 class="ttl">§T8§</h1><p class="abs p lead">§P2B§</p>'
      '\n    ' + card8(1, 's8-man', 'ALT8A', 'H8A') + card8(2, 's8-team', 'ALT8B', 'H8B') + card8(3, 's8-woman', 'ALT8C', 'H8C') + '\n  ')


def kpi9(m, n, h):
    return '<div class="kpi m%d"><p class="num">§%s§</p><h2 class="h">§%s§</h2><p class="p">§P9§</p></div>' % (m, n, h)


S9 = ('\n    <div class="side"></div><h1 class="ttl">§T9§</h1><p class="abs p sub">§P9§</p>'
      '\n    <svg class="chart" data-chart="chart-data" width="640" height="405" viewBox="0 0 640 405" aria-hidden="true"></svg>'
      '\n    ' + kpi9(1, 'K1', 'H9A') + kpi9(2, 'K2', 'H9B') + kpi9(3, 'K3', 'H9A') + '\n  ')


def col10(k, h, n):
    return '<div class="col k%d"><h2 class="h">§%s§</h2><p class="p">§P4§</p></div><p class="ph1 k%d">§PH%d§</p>' % (k, h, k, n)


S10 = ('\n    ' + WAVE_A.replace('class="wv wa"', 'class="wv wa top"') + '<h1 class="ttl">§T10§</h1>'
       '\n    <div class="panel"></div>'
       '\n    ' + col10(1, 'H10A', 1) + col10(2, 'H10B', 2) + col10(3, 'H10C', 3) + col10(4, 'H10D', 4) +
       '\n    <div class="tl"></div><div class="dia d1"></div><div class="dia d2"></div><div class="dia d3"></div><div class="dia d4"></div>'
       '\n    <p class="abs p fp">§P10F§</p>\n  ')

S11 = ('\n    ' + WAVE_B + '<h1 class="ttl">§T11§</h1>'
       '\n    <div class="q q1">' + QUOTE + '<p class="big">§Q1§</p><img class="av" src="' + A + 's11-avatar.jpg" alt="§ALT11§">'
       '<div class="nm"><h2 class="h">§NM1§</h2><p class="p">§ROLE1§</p></div></div>'
       '\n    <div class="q q2">' + QUOTE + '<p class="p qp">§Q2§</p><p class="qn">§NM2§</p></div>'
       '\n    <div class="q q3">' + QUOTE + '<p class="p qp">§Q3§</p><p class="qn">§NM3§</p></div>'
       '\n    <div class="q q4">' + QUOTE + '<p class="p qp">§Q3§</p><p class="qn">§NM4§</p></div>\n  ')

S12 = ('\n    <div class="panel"></div><h1 class="ttl">§T12§</h1><p class="abs p lead">§P12§</p>'
       '\n    <img class="ph" src="' + A + 's12-yoga.jpg" alt="§ALT12§">' + WAVE_C +
       '\n    <ol><li><b>§N01§</b><p class="p">§L1§</p></li><li><b>§N02§</b><p class="p">§L2§</p></li>'
       '<li><b>§N03§</b><p class="p">§L1§</p></li><li><b>§N04§</b><p class="p">§L2§</p></li></ol>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

# ---------- رسم الأعمدة من كتلة chart-data ----------
JSON_BLOCKS = {'chart-data': {
    'ar': {'labels': ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس'], 'values': [25, 61, 65, 45, 74, 80, 55, 45], 'max': 90, 'step': 10, 'color': '#172A4F'},
    'en': {'labels': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug'], 'values': [25, 61, 65, 45, 74, 80, 55, 45], 'max': 90, 'step': 10, 'color': '#172A4F'},
}}

EXTRA_SCRIPT = r"""  // ----- رسم الأعمدة: المحور الرأسي في جهة البداية، والفئة الأولى في جهة البداية (تُعكس للعربية) -----
  (function () {
    var NS = 'http://www.w3.org/2000/svg', s = document.querySelector('svg[data-chart="chart-data"]');
    var d = JSON.parse(document.getElementById('chart-data').textContent), W = 640;
    function E(t, a) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); s.appendChild(e); return e; }
    function X(x) { return RTL ? W - x : x; }
    while (s.firstChild) s.removeChild(s.firstChild);
    var y0 = 367, k = 351 / d.max, gx0 = 42, gx1 = 628;
    for (var v = 0; v <= d.max; v += d.step) {
      var y = y0 - v * k;
      E('line', { x1: X(gx0), y1: y, x2: X(gx1), y2: y, stroke: '#D9D9D9', 'stroke-width': 1 });
      var t = E('text', { x: X(29), y: y, 'font-size': 14, fill: '#595959', 'text-anchor': RTL ? 'start' : 'end', 'dominant-baseline': 'central' }); t.textContent = v;
    }
    var n = d.values.length, pitch = (gx1 - gx0) / n, bw = pitch * 0.845;
    d.values.forEach(function (val, i) {
      var cx = gx0 + pitch * (i + 0.5), h = val * k;
      E('rect', { x: X(cx) - bw / 2, y: y0 - h, width: bw, height: h, fill: d.color });
      var t = E('text', { x: X(cx), y: 388, 'font-size': 14, fill: '#595959', 'text-anchor': 'middle', 'dominant-baseline': 'central' }); t.textContent = d.labels[i];
    });
  })();
"""

SP = 'This is a sample text.'
SP_AR = 'هذا نص توضيحي.'
IN = 'Insert your desired text here.'
IN_AR = 'أدخل النص المطلوب هنا.'
AD = 'Add text here.'
AD_AR = 'أضف النص هنا.'

STR = {
    'en': {
        'ALT1': 'Smiling man stretching his arms above his head in a bright office',
        'LG1': 'YOUR COMPANY', 'LG2': 'LOGO HERE', 'C1': 'CORPORATE', 'C2': 'WELLNESS', 'C3': 'PROGRAM', 'C4': 'PRESENTATION TEMPLATE',
        'ALT2': 'Two colleagues smiling at a laptop in an open office',
        'T2': '<b>Executive<br>Summary</b> Slide', 'N2': '28,726+', 'H2A': 'Add Text Here',
        'P2A': ' '.join([SP, IN, SP, SP, IN]), 'P2B': ' '.join([SP, IN, SP]),
        'H2B': 'Improve Employee<br>Overall Wellbeing', 'H2C': 'Higher Engagement<br>Stronger Culture',
        'T3': '<b>Why Employee<br>Wellbeing Matters?</b>',
        'H3A': 'Rising Workplace Stress', 'H3B': 'Physical Inactivity', 'H3C': 'Work-life Imbalance',
        'B1': SP, 'B2': IN, 'B3': AD, 'B4': SP + ' ' + IN,
        'H4A': 'Empower Employee Growth', 'H4B': 'Build Positive Culture', 'H4C': 'Inspire Healthy Choices',
        'P4': ' '.join([SP, IN, AD]), 'ALT4': 'Group meditation class in a bright studio',
        'T4': '<b>Wellness<br>Strategy<br>&amp; Vision</b>',
        'T5': '<b>Program Pillars</b> Slide', 'N01': '01.', 'N02': '02.', 'N03': '03.', 'N04': '04.',
        'H5A': 'Physical Health', 'H5B': 'Mental Wellbeing', 'H5C': 'Nutrition', 'H5D': 'Financial Wellness',
        'P5': 'Insert your desired text here. This is a sample text. Insert your desired text.',
        'T6': '<b>Program Offerings</b> Slide',
        'H6A': 'Fitness Classes', 'H6B': 'Mindfulness Sessions', 'H6C': 'Health Screenings',
        'H6D': 'Wellness Coaching', 'H6E': 'Educational Workshops', 'H6F': 'Employee Assistance',
        'P6F': ' '.join([SP, IN, SP, SP, IN, SP, IN, SP, SP, IN]),
        'ALT7': 'Woman using a tablet at a modern reception desk',
        'T7': '<b>Employee<br>Wellness Journey</b><br>Slide',
        'H7A': 'Explore Wellness<br>Resources', 'H7B': 'Join Wellness<br>Programs', 'H7C': 'Measure Personal<br>Progress', 'H7D': 'Celebrate<br>Sustainable Success',
        'P7': ' '.join([SP, IN, AD]),
        'T8': '<b>Business Impact</b> Slide', 'H8A': 'Higher Productivity', 'H8B': 'Employee Engagement', 'H8C': 'Better Talent',
        'ALT8A': 'Man working on a laptop in an office', 'ALT8B': 'Team gathered around a laptop', 'ALT8C': 'Smiling woman in a meeting',
        'T9': '<b>Success Metrics &amp; KPIs</b>', 'P9': ' '.join([SP, IN, 'Add your text here.']),
        'K1': '92%', 'K2': '35%', 'K3': '951.28K', 'H9A': 'Employee Participation', 'H9B': 'Productivity Improvement',
        'T10': '<b>Implementation Roadmap</b> Slide',
        'H10A': 'Plan Program<br>Foundation', 'H10B': 'Launch Employee<br>Engagement', 'H10C': 'Drive Active<br>Participation', 'H10D': 'Measure<br>Program Success',
        'PH1': 'Phase 1', 'PH2': 'Phase 2', 'PH3': 'Phase 3', 'PH4': 'Phase 4',
        'P10F': 'This is a sample text. Insert your desired text here. Add your text here.&nbsp; Insert your desired text here. This is a sample text.',
        'T11': '<b>Success Stories</b> Slide',
        'Q1': 'The wellness program helped me manage stress, improve my energy levels, and achieve a healthier work-life balance.',
        'ALT11': 'Portrait of Sarah Mitchell', 'NM1': 'Sarah Mitchell', 'ROLE1': 'Marketing Manager',
        'Q2': 'This is a sample text. Insert your desired text here. Add text here. This is a sample text. Insert your text here.',
        'Q3': SP + ' ' + IN, 'NM2': 'Sophia Chen', 'NM3': 'Emily Carter', 'NM4': 'David Wilson',
        'T12': '<b>Next Steps</b> Slide', 'P12': ' '.join([SP, IN, SP, SP, IN, SP]),
        'ALT12': 'Colleagues doing yoga stretches on mats in an office lounge',
        'L1': ' '.join([SP, IN, AD, SP]), 'L2': ' '.join([IN, SP, AD, SP]),
    },
    'ar': {
        'ALT1': 'رجل مبتسم يمدّ ذراعيه فوق رأسه في مكتب مشرق',
        'LG1': 'ضع شعار', 'LG2': 'شركتك هنا', 'C1': 'برنامج', 'C2': 'العافية', 'C3': 'المؤسسية', 'C4': 'قالب عرض تقديمي',
        'ALT2': 'زميلان يبتسمان أمام حاسوب محمول في مكتب مفتوح',
        'T2': '<span>شريحة</span> <b>الملخص<br>التنفيذي</b>', 'N2': '<bdi dir="ltr">28,726+</bdi>', 'H2A': 'أضف النص هنا',
        'P2A': ' '.join([SP_AR, IN_AR, SP_AR, SP_AR, IN_AR]), 'P2B': ' '.join([SP_AR, IN_AR, SP_AR]),
        'H2B': 'تحسين العافية<br>الشاملة للموظفين', 'H2C': 'تفاعل أعلى<br>وثقافة أقوى',
        'T3': '<b>لماذا تهمّ عافية<br>الموظفين؟</b>',
        'H3A': 'تزايد ضغوط العمل', 'H3B': 'قلة النشاط البدني', 'H3C': 'اختلال التوازن بين العمل والحياة',
        'B1': SP_AR, 'B2': IN_AR, 'B3': AD_AR, 'B4': SP_AR + ' ' + IN_AR,
        'H4A': 'تمكين نموّ الموظفين', 'H4B': 'بناء ثقافة إيجابية', 'H4C': 'تحفيز الخيارات الصحية',
        'P4': ' '.join([SP_AR, IN_AR, AD_AR]), 'ALT4': 'حصة تأمل جماعية في قاعة مشرقة',
        'T4': '<b>استراتيجية<br>العافية<br>ورؤيتها</b>',
        'T5': '<span>شريحة</span> <b>ركائز البرنامج</b>',
        'N01': '<bdi dir="ltr">01.</bdi>', 'N02': '<bdi dir="ltr">02.</bdi>', 'N03': '<bdi dir="ltr">03.</bdi>', 'N04': '<bdi dir="ltr">04.</bdi>',
        'H5A': 'الصحة البدنية', 'H5B': 'العافية النفسية', 'H5C': 'التغذية', 'H5D': 'العافية المالية',
        'P5': 'أدخل النص المطلوب هنا. هذا نص توضيحي. أدخل النص المطلوب.',
        'T6': '<span>شريحة</span> <b>عروض البرنامج</b>',
        'H6A': 'حصص اللياقة البدنية', 'H6B': 'جلسات اليقظة الذهنية', 'H6C': 'الفحوصات الصحية',
        'H6D': 'التوجيه في العافية', 'H6E': 'ورش عمل تثقيفية', 'H6F': 'مساندة الموظفين',
        'P6F': ' '.join([SP_AR, IN_AR, SP_AR, SP_AR, IN_AR, SP_AR, IN_AR, SP_AR, SP_AR, IN_AR]),
        'ALT7': 'امرأة تستخدم جهازًا لوحيًا عند مكتب استقبال حديث',
        'T7': '<span>شريحة</span><br><b>رحلة عافية<br>الموظف</b>',
        'H7A': 'استكشاف موارد<br>العافية', 'H7B': 'الانضمام إلى<br>برامج العافية', 'H7C': 'قياس التقدّم<br>الشخصي', 'H7D': 'الاحتفاء<br>بالنجاح المستدام',
        'P7': ' '.join([SP_AR, IN_AR, AD_AR]),
        'T8': '<span>شريحة</span> <b>الأثر على الأعمال</b>', 'H8A': 'إنتاجية أعلى', 'H8B': 'تفاعل الموظفين', 'H8C': 'كفاءات أفضل',
        'ALT8A': 'رجل يعمل على حاسوب محمول في مكتب', 'ALT8B': 'فريق يلتف حول حاسوب محمول', 'ALT8C': 'امرأة مبتسمة في اجتماع',
        'T9': '<b>مقاييس النجاح ومؤشرات الأداء</b>', 'P9': ' '.join([SP_AR, IN_AR, 'أضف نصك هنا.']),
        'K1': '<bdi dir="ltr">92%</bdi>', 'K2': '<bdi dir="ltr">35%</bdi>', 'K3': '<bdi dir="ltr">951.28K</bdi>',
        'H9A': 'مشاركة الموظفين', 'H9B': 'تحسّن الإنتاجية',
        'T10': '<span>شريحة</span> <b>خارطة طريق التنفيذ</b>',
        'H10A': 'تخطيط أسس<br>البرنامج', 'H10B': 'إطلاق تفاعل<br>الموظفين', 'H10C': 'تعزيز المشاركة<br>الفاعلة', 'H10D': 'قياس<br>نجاح البرنامج',
        'PH1': 'المرحلة 1', 'PH2': 'المرحلة 2', 'PH3': 'المرحلة 3', 'PH4': 'المرحلة 4',
        'P10F': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف نصك هنا. أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'T11': '<span>شريحة</span> <b>قصص النجاح</b>',
        'Q1': 'ساعدني برنامج العافية على إدارة الضغوط، ورفع مستوى طاقتي، وتحقيق توازن أكثر صحة بين العمل والحياة.',
        'ALT11': 'صورة شخصية لسارة ميتشل', 'NM1': 'سارة ميتشل', 'ROLE1': 'مديرة التسويق',
        'Q2': 'هذا نص توضيحي. أدخل النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أدخل نصك هنا.',
        'Q3': SP_AR + ' ' + IN_AR, 'NM2': 'صوفيا تشين', 'NM3': 'إميلي كارتر', 'NM4': 'ديفيد ويلسون',
        'T12': '<span>شريحة</span> <b>الخطوات التالية</b>', 'P12': ' '.join([SP_AR, IN_AR, SP_AR, SP_AR, IN_AR, SP_AR]),
        'ALT12': 'زملاء يؤدون تمارين تمدد على حصائر في ردهة مكتب',
        'L1': ' '.join([SP_AR, IN_AR, AD_AR, SP_AR]), 'L2': ' '.join([IN_AR, SP_AR, AD_AR, SP_AR]),
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'hr', 'icon': '🧘',
    'name': 'برنامج العافية المؤسسية', 'nameEn': 'Corporate Wellness Program',
    'description': 'اثنتا عشرة شريحة لبرنامج عافية الموظفين: الملخص، الأسباب، الركائز، العروض، الرحلة، الأثر، المقاييس، خارطة الطريق',
    'descriptionEn': 'Twelve slides for an employee wellness program: summary, pillars, offerings, journey, impact, KPIs, roadmap',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'لماذا تهمّ عافية الموظفين؟', 'titleEn': 'Why Employee Wellbeing Matters?'},
        {'title': 'استراتيجية العافية ورؤيتها', 'titleEn': 'Wellness Strategy & Vision'},
        {'title': 'ركائز البرنامج', 'titleEn': 'Program Pillars'},
        {'title': 'عروض البرنامج', 'titleEn': 'Program Offerings'},
        {'title': 'رحلة عافية الموظف', 'titleEn': 'Employee Wellness Journey'},
        {'title': 'الأثر على الأعمال', 'titleEn': 'Business Impact'},
        {'title': 'مقاييس النجاح ومؤشرات الأداء (رسم)', 'titleEn': 'Success Metrics & KPIs (chart)', 'needsData': True},
        {'title': 'خارطة طريق التنفيذ', 'titleEn': 'Implementation Roadmap'},
        {'title': 'قصص النجاح', 'titleEn': 'Success Stories'},
        {'title': 'الخطوات التالية', 'titleEn': 'Next Steps'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والموجات والصور وغيّر النصوص والأرقام فقط؛ أرقام الرسم البياني في شريحة المقاييس في كتلة JSON بالمعرّف chart-data.',
}
