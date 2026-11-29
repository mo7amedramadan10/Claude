# -*- coding: utf-8 -*-
# نموذج «تهيئة العملاء الرئيسيين»: أربع عشرة شريحة بهوية كحلية وبرتقالية (غلاف بصورة، من نحن، الفريق، خطة النجاح،
# ما يُتوقَّع أسبوعًا بأسبوع، نظرة على المنتج، قائمة البدء، دليل إعداد الحساب بنسختين، موارد التدريب، التواريخ الرئيسية،
# مقاييس النجاح برسم خطي، قنوات الدعم، الخطوات التالية).
KEY = 'sl-key-customer-onboarding'
TITLE = {'ar': 'تهيئة العملاء الرئيسيين', 'en': 'Key Customer Onboarding'}
COMMENT = ('نموذج «تهيئة العملاء الرئيسيين»: كتل كحلية وبرتقالية بزاوية علوية مقصوصة (الصنف cut يعكس القصّ للعربية)، '
           'نمط معيّنات خفيف يتلاشى في بعض الخلفيات، صور فوتوغرافية مقصوصة من الأصل، ورسم خطي بخمس سلاسل يُرسم من chart-data.')
VARS = ('--ink: #253B53; --navy: #253B53; --accent: #F39E0B; --orange: #F39E0B; --dark: #333A47; --body: #363B41; '
        '--slate: #7B8494; --pale: #D0DEEE; --on-or: #4E3D1C; --bg: #FFFFFF;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Arimo:wght@400;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Arimo', 'Liberation Sans', Arial, sans-serif"}

A = '/templates/freeform/sl-key-customer-onboarding/assets/'

STYLE = """  .frame * { margin: 0; }
  .ab { position: absolute; }
  html[lang="ar"] .frame * { letter-spacing: 0 !important; }
  /* الأصل بمسافات كلمات أوسع في النصوص العادية */
  html[lang="en"] :is(.bd, .sm, .s12 .mb, .phb, .gb, .kb, .rl, .bio, .li span, .oc span) { word-spacing: 2.5px; }
  /* القصّ القطري لزاوية الكتلة العلوية في جهة النهاية، ونسخة بالزاوية العلوية في جهة البداية */
  .cut { clip-path: polygon(0 0, calc(100% - var(--c, 30px)) 0, 100% var(--c, 30px), 100% 100%, 0 100%); }
  html[dir="rtl"] .cut { clip-path: polygon(var(--c, 30px) 0, 100% 0, 100% 100%, 0 100%, 0 var(--c, 30px)); }
  .cuts { clip-path: polygon(var(--c, 30px) 0, 100% 0, 100% 100%, 0 100%, 0 var(--c, 30px)); }
  html[dir="rtl"] .cuts { clip-path: polygon(0 0, calc(100% - var(--c, 30px)) 0, 100% var(--c, 30px), 100% 100%, 0 100%); }
  .nv { background: var(--navy); } .or { background: var(--orange); } .wh { background: #fff; }
  .ph { display: block; object-fit: cover; }
  html[dir="rtl"] .flip { transform: scaleX(-1); }
  .ic { display: grid; place-items: center; }
  .ic svg { width: var(--s, 48px); height: var(--s, 48px); }
  /* العناوين المشتركة */
  .sub { font-size: 22px; line-height: 26px; font-weight: 700; color: var(--orange); letter-spacing: .4px; white-space: nowrap; }
  .ttl { font-size: 52px; line-height: 60px; font-weight: 700; color: var(--navy); letter-spacing: -1.2px; white-space: nowrap; }
  .ctr { inset-inline-start: 0; width: 1280px; text-align: center; }
  .bd { font-size: 20px; line-height: 25px; color: var(--body); }
  .h3 { font-size: 26px; line-height: 29px; font-weight: 700; color: var(--dark); }
  .sm { font-size: 20px; line-height: 23px; color: var(--slate); }
  /* نمط المعيّنات الخفيف (يتلاشى بقناع) */
  .dia { position: absolute; display: block; }
  /* 1 الغلاف */
  .s1 .ttl1 { font-size: 70px; line-height: 91px; font-weight: 700; color: #fff; letter-spacing: -.3px; }
  html[lang="ar"] .s1 .ttl1 { font-size: 68px; }
  .s1 .pt { font-size: 28px; line-height: 34px; font-weight: 700; color: #2E3A4F; letter-spacing: 4.4px; white-space: nowrap; }
  .s1 .lg { color: #fff; font-size: 17px; line-height: 23px; letter-spacing: 2px; }
  /* 2 من نحن */
  .s2 .mh { font-size: 30px; line-height: 35px; font-weight: 700; color: var(--navy); }
  .s2 .mb { font-size: 22px; line-height: 26px; color: var(--on-or); }
  .s2 .apart { font-size: 26px; line-height: 30px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s2 .li { display: flex; gap: 0; font-size: 20px; line-height: 26px; color: var(--pale); white-space: nowrap; }
  .s2 .li b { width: 46px; flex: none; font-size: 22px; color: var(--orange); }
  /* 3 الفريق */
  .s3 .nm { font-size: 31px; line-height: 36px; font-weight: 700; color: var(--orange); text-align: center; }
  .s3 .rl { font-size: 20px; line-height: 26px; color: #D1E1F1; text-align: center; }
  .s3 .bio { font-size: 20px; line-height: 26px; color: #A7B9D1; text-align: center; }
  /* 4 و11 شريط النتيجة */
  .oc { display: flex; align-items: center; gap: 36px; padding-inline-start: 85px; }
  .oc b { font-size: 26px; color: #1E2023; }
  .oc span { font-size: 22px; color: #45361A; }
  .s4 .pl { font-size: 20px; line-height: 24px; font-weight: 700; color: #fff; }
  .s4 .pl.p1 { color: #7B88A0; }
  /* 5 الأسابيع */
  .s5 .wk { font-size: 22px; color: #fff; }
  .s5 .wh2 { font-size: 30px; line-height: 36px; font-weight: 700; color: var(--navy); white-space: nowrap; }
  .s5 .wb { font-size: 22px; line-height: 26px; color: var(--on-or); }
  .s5 .on .wh2 { color: #fff; } .s5 .on.wb { color: var(--pale); }
  /* 6 المنتج */
  .s6 .tile { background: #EAEBED; color: var(--navy); }
  .s6 .rh { font-size: 30px; line-height: 36px; font-weight: 700; color: #2E3A4F; }
  .s6 .rb { font-size: 22px; line-height: 29px; color: var(--on-or); }
  /* 7 قائمة البدء */
  .s7 .phl { font-size: 20px; line-height: 24px; font-weight: 700; color: var(--orange); }
  .s7 .phh { font-size: 26px; line-height: 30px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s7 .phb { font-size: 20px; line-height: 23px; color: var(--pale); }
  .s7 .rule { height: 1px; background: #3A5068; }
  .s7 .ttl { white-space: normal; line-height: 58px; }
  /* 8 و9 دليل الإعداد */
  .gl { background: #EBEBEB; }
  .num { font-size: 41px; font-weight: 700; color: #fff; }
  .s8 .gh, .s9 .gh { font-size: 27px; line-height: 32px; font-weight: 700; color: var(--dark); }
  .s9 .gh { line-height: 29px; }
  .s8 .gb, .s9 .gb { font-size: 20px; line-height: 25px; color: var(--slate); }
  .s9 .gb { line-height: 23px; }
  .s8 .dk .gh, .s9 .dk .gh { color: #fff; }
  .s8 .dk.gb { color: #CBDDF3; } .s9 .dk.gb { color: #7B91A9; }
  /* 10 موارد التدريب */
  .s10 .frame-bg { inset: 0; background: var(--navy); }
  .s10 .ttl { color: #fff; }
  .s10 .rh { font-size: 30px; line-height: 35px; font-weight: 700; color: var(--navy); }
  .s10 .rb { font-size: 22px; line-height: 26px; color: var(--on-or); }
  .s10 .rb.w { color: #45464A; }
  /* 11 التواريخ */
  .s11 .dt { font-size: 20px; line-height: 24px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s11 .ko { font-size: 22px; line-height: 26px; font-weight: 700; color: var(--orange); }
  .s11 .kb { font-size: 20px; line-height: 23px; color: #CDE0F1; }
  /* 12 المقاييس */
  .s12 .val { font-size: 52px; font-weight: 700; color: #fff; padding-inline-start: 46px; }
  .s12 .mh { font-size: 26px; line-height: 30px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s12 .mb { font-size: 20px; line-height: 25px; color: #D1DDF3; }
  .s12 .chart text { font-family: var(--font); }
  /* 13 الدعم */
  .s13 .bd p + p { margin-top: 25px; }
  .s13 .cl { font-size: 20px; line-height: 24px; font-weight: 700; color: var(--orange); white-space: nowrap; }
  .s13 .cv { font-size: 20px; line-height: 24px; color: #fff; white-space: nowrap; }
  /* 14 الخطوات */
  .s14 .sub { color: #fff; }
  .s14 .gh { font-size: 27px; line-height: 32px; font-weight: 700; color: var(--dark); white-space: nowrap; }
  .s14 .gb { font-size: 20px; line-height: 25.5px; color: var(--slate); }"""

S = '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>'
ICONS = {
    'logo': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M6.2 2.2C10.5 1 15.8 1.2 19.6 2.9c1.9.9 2.6 2.9 2.4 5.2-.3 3.8-1.4 8.2-3.3 11.4-1.3 2.2-3.6 3-6 2.9-3-.1-6.6-.9-9.1-2.5C1.7 18.8 1.1 17 1.4 15c.5-3.6 1.4-7.7 2.6-10.6.4-1 1.2-1.9 2.2-2.2zm1.6 3.3c2.9-.8 6.3-.6 9 .5 1 .4 1.3 1.4 1.2 2.6-.3 2.6-1 5.7-2.3 7.8-.7 1.1-1.8 1.4-3 1.4-2.1-.1-4.6-.6-6.3-1.7-.8-.5-1-1.3-.9-2.2.3-2.4.9-5.4 1.7-7.3.1-.5.3-.9.6-1.1z"/></svg>',
    'target': S % '<g fill="none" stroke="currentColor" stroke-width=".9"><circle cx="12" cy="12" r="8.2"/><circle cx="12" cy="12" r="5.6"/><circle cx="12" cy="12" r="2"/><path d="M12 1.4v6.2M12 16.4v6.2M1.4 12h6.2M16.4 12h6.2"/></g>',
    'news': S % '<g fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 4h14.5v16H5.5A2.5 2.5 0 0 1 3 17.5V8h2"/><path d="M5 8v9.5"/></g><g fill="currentColor"><rect x="7.5" y="6.5" width="9.5" height="2.2"/><rect x="7.5" y="10.3" width="4.2" height="4.2"/><rect x="13" y="10.3" width="4" height="1.3"/><rect x="13" y="13.2" width="4" height="1.3"/><rect x="7.5" y="16" width="9.5" height="1.3"/></g>',
    'bars': S % '<g fill="currentColor"><rect x="3" y="12" width="2.4" height="7"/><rect x="7" y="9" width="2.4" height="10"/><rect x="11" y="6" width="2.4" height="13"/><rect x="15" y="10" width="2.4" height="9"/><rect x="19" y="4" width="2.4" height="15"/><rect x="2" y="20.2" width="20.5" height="1.6"/></g>',
    'dots': S % '<g fill="currentColor"><circle cx="4" cy="7" r="2.2"/><circle cx="9.5" cy="7" r="2.2"/><circle cx="18.5" cy="7" r="2.2"/><circle cx="4" cy="12.5" r="2.2"/><circle cx="14" cy="12.5" r="2.4"/><circle cx="19.5" cy="12.5" r="1.3"/><circle cx="4" cy="18" r="2.2"/><circle cx="14" cy="18" r="2.2"/><circle cx="9.5" cy="12.5" r="1.2"/><circle cx="9.5" cy="18" r="1.2"/><circle cx="14" cy="7" r="1.2"/></g>',
    'net': S % '<g fill="none" stroke="currentColor" stroke-width="1.2"><circle cx="12" cy="12" r="3"/><circle cx="12" cy="3.2" r="2"/><circle cx="12" cy="20.8" r="2"/><circle cx="3.6" cy="7.6" r="2"/><circle cx="20.4" cy="7.6" r="2"/><circle cx="3.6" cy="16.4" r="2"/><circle cx="20.4" cy="16.4" r="2"/><path d="M12 5.2V9M12 15v3.8M5.4 8.6l4 2M18.6 8.6l-4 2M5.4 15.4l4-2M18.6 15.4l-4-2"/></g><g fill="currentColor"><circle cx="12" cy="11" r="1"/><path d="M10.2 13.6a1.8 1.5 0 0 1 3.6 0z"/></g>',
    'brain': S % '<path fill="currentColor" d="M9 3.2c1.3 0 2.3.6 2.9 1.5.6-.9 1.6-1.5 2.9-1.5 1.8 0 3.2 1.2 3.5 2.8 1.8.3 3.2 1.8 3.2 3.7 0 .8-.2 1.5-.6 2.1.6.6 1 1.5 1 2.4 0 1.9-1.5 3.4-3.4 3.5-.4 1.3-1.6 2.2-3 2.2h-.6v2.9h-3.8v-3.6c0-1.1-.5-1.6-1.6-1.6H7.3c-1.5 0-2.7-.9-3.1-2.2C2.4 15.2 1 13.7 1 11.9c0-.9.4-1.8 1-2.4-.4-.6-.6-1.3-.6-2C1.4 5.7 2.8 4.2 4.6 4 5.2 3.5 6 3.2 6.8 3.2z"/><g fill="none" stroke="#fff" stroke-width="1" stroke-linecap="round"><path d="M12 5v4.5c0 1.2 1 2 2.2 2H17M12 9.5c-.8 1-2 1.4-3.2 1.2M7 7.5c.6.9.7 2 .2 3M15 6.5c-.4.8-.3 1.7.3 2.4M12 13.5h-1.5c-1 0-1.6.6-1.6 1.6M14.2 11.5v2.3c0 .9.6 1.5 1.5 1.5M5 12.5h2.4"/><circle cx="17.6" cy="11.5" r=".7"/><circle cx="9" cy="15.6" r=".7"/><circle cx="16.1" cy="15.4" r=".7"/></g>',
    'agent': S % '<g fill="currentColor"><circle cx="12" cy="8.6" r="4.4"/><path d="M3.5 21.5c0-4.2 3.5-6.9 8.5-6.9s8.5 2.7 8.5 6.9z"/></g><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"><path d="M6.4 9.2V8a5.6 5.6 0 0 1 11.2 0v2.4c0 1.2-.8 2-2.2 2.2l-2.3.3"/></g><rect x="5.3" y="8" width="2" height="3.4" rx="1" fill="currentColor"/><rect x="16.7" y="8" width="2" height="3.4" rx="1" fill="currentColor"/>',
    'hands': S % ''.join('<g transform="rotate(%d 12 12)" fill="currentColor"><rect x="11" y="7.4" width="2" height="3.4" rx=".4"/><rect x="10.1" y="4.6" width="3.8" height="3.4" rx=".8"/><rect x="10.15" y="1.9" width=".86" height="3.4" rx=".43"/><rect x="11.12" y="1.2" width=".86" height="3.9" rx=".43"/><rect x="12.09" y="1.4" width=".86" height="3.7" rx=".43"/><rect x="13.06" y="2.2" width=".84" height="3.1" rx=".42"/><rect x="13.6" y="5" width=".86" height="2.8" rx=".43" transform="rotate(-40 14 6.4)"/></g>' % a for a in (0, 72, 144, 216, 288)),
    'phone': S % '<path fill="currentColor" d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/>',
}

# نمط المعيّنات: شبكة مدوّرة 45° بمعيّنات نصف قطرها 11px وتباعد 42×40
GLOBAL_DEFS = ('<defs>'
               '<pattern id="kco-dia" width="42" height="40" patternUnits="userSpaceOnUse"><g fill="#F3F3F3">'
               '<path d="M0 -11 11 0 0 11 -11 0zM42 -11 53 0 42 11 31 0zM0 29 11 40 0 51 -11 40zM42 29 53 40 42 51 31 40zM21 9 32 20 21 31 10 20z"/></g></pattern>'
               '<pattern id="kco-dia2" width="42" height="40" patternUnits="userSpaceOnUse"><g fill="#2F4A68">'
               '<path d="M0 -11 11 0 0 11 -11 0zM42 -11 53 0 42 11 31 0zM0 29 11 40 0 51 -11 40zM42 29 53 40 42 51 31 40zM21 9 32 20 21 31 10 20z"/></g></pattern>'
               '</defs>')


def pos(t, s, w=None, h=None, extra=''):
    st = 'top:%spx;inset-inline-start:%spx;' % (t, s)
    if w is not None: st += 'width:%spx;' % w
    if h is not None: st += 'height:%spx;' % h
    return st + extra


def div(cls, t, s, w=None, h=None, inner='', extra='', tag='div'):
    return '<%s class="ab %s" style="%s">%s</%s>' % (tag, cls, pos(t, s, w, h, extra), inner, tag)


def dia(t, s, w, h, mask, pat='kco-dia'):
    """رقعة معيّنات بقناع تلاشٍ؛ تُعكس للعربية لأن القناع غير متماثل."""
    m = 'mask-image:%s;-webkit-mask-image:%s;' % (mask, mask)
    return ('<svg class="dia flip" style="%s" width="%d" height="%d" aria-hidden="true"><rect width="100%%" height="100%%" fill="url(#%s)"/></svg>'
            % (pos(t, s, w, h, m), w, h, pat))


def icon(name, size=48, color='currentColor'):
    return '<span class="ic" style="--s:%dpx;color:%s;width:100%%;height:100%%">%s</span>' % (size, color, ICONS[name])


# ---------- 1 الغلاف ----------
s1 = (div('', 0, 0, 1280, 584, '<img class="ph flip" src="%scover.jpg" alt="§ALT1§" style="width:100%%;height:100%%">' % A)
      + div('or', 584, 0, 1280, 136)
      + div('nv cut', 345, 0, 771, 262, extra='--c:43px;')
      + div('ttl1', 380, 96, 650, None, '§T1§', tag='h1')
      + div('pt', 648, 96, None, None, '§T1S§', tag='p')
      + div('', 622, 965, 54, 58, icon('logo', 56, '#fff'))
      + div('lg', 629, 1045, 220, None, '§LOGO§', tag='p'))

# ---------- 2 من نحن ----------
s2 = (div('nv', 0, 714, 566, 720)
      + '<svg class="ab flip" style="%s" viewBox="714 0 566 460" aria-hidden="true">' % pos(0, 714, 566, 460)
      + '<polygon points="877,45 922,0 1280,0 1280,448" fill="#344B65"/><polygon points="1054,105 1159,0 1280,0 1280,331" fill="#435A74"/>'
      + '<polygon points="1207,88 1280,15 1280,162" fill="#7A8BA6"/><polygon points="1245,24 1281,60 1245,96 1209,60" fill="#F39E0B"/></svg>'
      + div('sub', 65, 83, None, None, '§WHO§', tag='p')
      + div('ttl', 103, 83, None, None, '§T2§', tag='h1')
      + div('bd', 191, 83, 480, None, '§B2§', tag='p')
      + div('or cut', 360, 46, 734, 360, extra='--c:35px;')
      + div('nv', 336, 73, 152, 207, icon('target', 78, '#fff'))
      + div('mh', 415, 254, 260, None, '§MS§', tag='h2')
      + div('mb', 587, 130, 525, None, '§MB§', tag='p')
      + div('apart', 418, 863, None, None, '§AP§', tag='h2')
      + ''.join(div('li', c - 13, 863, 380, None, '<b>0%d</b><span>§L%d§</span>' % (i + 1, i + 1)) for i, c in enumerate((498, 541, 584, 628))))

# ---------- 3 الفريق ----------
CARDS3 = ((65, 272, 371, 149, 245), (456, 272, 370, 540, 245), (844, 271, 371, 928, 244))
s3 = (dia(0, 0, 1280, 270, 'linear-gradient(to bottom, #000 30%, transparent 100%)')
      + div('sub ctr', 65, 0, None, None, '§OT§', tag='p')
      + div('ttl ctr', 103, 0, None, None, '§T3§', tag='h1')
      + ''.join(div('nv cut', t, s, w, 720 - t, extra='--c:40px;')
                + div('', pt, ps, 203, 253, '<img class="ph" src="%steam-%d.jpg" alt="§N%d§" style="width:100%%;height:100%%">' % (A, i + 1, i + 1))
                + div('nm', 527, s, w, None, '§N%d§' % (i + 1), tag='h2')
                + div('rl', 575, s, w, None, '§R%d§' % (i + 1), tag='p')
                + div('bio', 629, s, w, None, '§BIO§', tag='p')
                for i, (s, t, w, ps, pt) in enumerate(CARDS3)))


# ---------- شريط «النتيجة» (4 و11) ----------
def outcome():
    return div('or cut oc', 605, 0, 1219, 115, '<b>§OC§</b><span>§OCB§</span>', extra='--c:22px;')


# ---------- 4 خطة النجاح ----------
PX4 = (83, 379, 676, 973)
HX4 = (83, 381, 676, 972)
s4 = (dia(0, 500, 780, 330, 'linear-gradient(to bottom left, #000 10%, transparent 70%)')
      + div('ttl', 62, 83, None, None, '§T4§', tag='h1')
      + div('sub', 143, 83, None, None, '§SUB§', tag='p')
      + '<svg class="ab flip" style="%s" viewBox="0 0 1220 82" aria-hidden="true"><g stroke="#fff" stroke-width="3" stroke-linejoin="miter">' % pos(245, 0, 1220, 82)
      + '<polygon points="-5,0 310,0 350,41 310,82 -5,82" fill="#D1D8E2"/>'
      + '<polygon points="310,0 600,0 640,41 600,82 310,82 350,41" fill="#A6B1C3"/>'
      + '<polygon points="600,0 903,0 943,41 903,82 600,82 640,41" fill="#798AA8"/>'
      + '<polygon points="903,0 1177,0 1217,41 1177,82 903,82 943,41" fill="#263A52"/></g></svg>'
      + ''.join(div('pl%s' % (' p1' if i == 0 else ''), 274, x, None, None, '§PH%d§' % (i + 1), tag='p') for i, x in enumerate(PX4))
      + ''.join(div('h3', 356, x, 185, None, '§G%d§' % (i + 1), tag='h2') for i, x in enumerate(HX4))
      + ''.join(div('sm', 440, x, 215, None, '§S4§', tag='p') for x in HX4)
      + outcome())

# ---------- 5 ما يُتوقَّع ----------
WK = ((42, 316, 279, 70, 286, 81, 474, 534, ''), (348, 316, 278, 376, 286, 386, 474, 534, ''),
      (654, 256, 278, 681, 225, 691, 407, 481, ' on'), (959, 316, 279, 987, 286, 1000, 474, 534, ''))
s5 = (dia(0, 0, 680, 300, 'linear-gradient(to bottom right, #000 5%, transparent 65%)')
      + div('ttl ctr', 63, 0, None, None, '§T5§', tag='h1')
      + div('sub ctr', 143, 0, None, None, '§SUB§', tag='p')
      + ''.join(div(('nv' if on else 'or') + ' cut', t, s, w, 720 - t, extra='--c:27px;')
                + div(('or' if on else 'nv') + ' ic wk', bt, bs, 138, 118, '<span>§WK%d§</span>' % (i + 1))
                + '<div class="%s">' % on.strip() + div('wh2', ht, hs, None, None, '§W%d§' % (i + 1), tag='h2') + '</div>'
                + div('wb' + on, bdt, hs, 205 if on else 195, None, '§WB3§' if on else '§WB§', tag='p')
                for i, (s, t, w, bs, bt, hs, ht, bdt, on) in enumerate(WK)))

# ---------- 6 نظرة على المنتج ----------
s6 = (div('', 0, 690, 590, 449, '<img class="ph flip" src="%sproduct.jpg" alt="§ALT6§" style="width:100%%;height:100%%">' % A)
      + div('sub', 65, 83, None, None, '§SUB§', tag='p')
      + div('ttl', 103, 83, None, None, '§T6§', tag='h1')
      + div('bd', 217, 83, 480, None, '§B2§', tag='p')
      + div('or cut', 316, 635, 278, 404, extra='--c:26px;')
      + div('nv', 297, 659, 136, 132, icon('news', 56, '#fff'))
      + div('tile', 398, 83, 93, 91, icon('bars', 52))
      + div('tile', 398, 372, 94, 91, icon('dots', 50))
      + div('tile', 398, 958, 93, 91, icon('net', 56))
      + div('h3', 521, 83, 155, None, '§F1§', tag='h2')
      + div('h3', 521, 375, 230, None, '§F2§', tag='h2')
      + div('h3', 521, 960, 230, None, '§F4§', tag='h2')
      + div('rh', 478, 668, 230, None, '§F3§', tag='h2')
      + div('rb', 532, 668, 205, None, '§WB§', tag='p')
      + ''.join(div('sm', 601, x, 225, None, '§S6§', tag='p') for x in (83, 375, 960)))

# ---------- 7 قائمة البدء ----------
s7 = (div('nv cut', 0, 0, 640, 720, extra='--c:60px;')
      + ''.join(div('phl', 81 + d, 89, None, None, '§PH%d§' % (i + 1), tag='p')
                + div('phh', 130 + d, 89, None, None, '§C%d§' % (i + 1), tag='h2')
                + div('phb', 174 + d, 89, 480, None, '§B7§', tag='p')
                for i, d in enumerate((0, 197, 393)))
      + div('rule', 249, 95, 481, 1) + div('rule', 445, 95, 481, 1)
      + div('ttl', 76, 711, 420, None, '§T7§', tag='h1')
      + div('sub', 204, 711, None, None, '§SUB§', tag='p')
      + div('bd', 321, 711, 485, None, '§B7L§', tag='p', extra='line-height:25.7px;')
      + div('', 519, 950, 330, 201, extra='background:#FCEBCF;')
      + div('', 589, 1075, 205, 131, extra='background:#FADDA7;')
      + div('nv', 647, 1207, 73, 73))


# ---------- 8 و9 دليل إعداد الحساب ----------
def guide(v9):
    if v9:
        head = div('sub', 65, 83, None, None, '§SUB§', tag='p') + div('ttl', 103, 83, None, None, '§T8§', tag='h1')
        hx, ht, bt, nx2 = (183, 585, 986), ((278, 358), (508, 588)), None, 475
    else:
        head = div('ttl', 68, 83, None, None, '§T8§', tag='h1') + div('sub', 145, 83, None, None, '§SUB§', tag='p')
        hx, ht, bt, nx2 = (178, 580, 982), ((274, 355), (508, 587)), None, 476
    out = (div('', 0, 1085, 195, 161, extra='background:#EAEBED;') + div('', 0, 1130, 150, 125, extra='background:#D5D8DD;')
           + div('', 0, 1169, 111, 91, extra='background:#C5CAD2;') + div('or', 21, 1209, 44, 44) + head
           + div('gl', 270, 441, 1, 392) + div('gl', 258, 842, 1, 198) + div('gl', 457, 70, 772, 1)
           + div('nv cut', 456, 842, 396, 216, extra='--c:35px;'))
    n = 0
    for r in range(2):
        for c in range(3):
            n += 1
            nx = (74, nx2, 878)[c]; ny = (269, 503)[r] - (1 if (v9 and c == 1) else 0)
            dk = ' dk' if n == 6 else ''
            out += div('or cut ic num', ny, nx, 70, 74, '<bdi dir="ltr">0%d</bdi>' % n, extra='--c:10px;')
            out += '<div class="%s">' % dk.strip() + div('gh', ht[r][0], hx[c], 202, None, '§A%d§' % n, tag='h2') + '</div>'
            out += div('gb' + dk, ht[r][1], hx[c], 205, None, '§S8§', tag='p')
    return out


s8 = guide(False)
s9 = guide(True)

# ---------- 10 موارد التدريب ----------
s10 = (div('frame-bg', 0, 0, 1280, 720)
       + dia(0, 0, 640, 280, 'linear-gradient(to bottom right, #000 0%, transparent 60%)', 'kco-dia2')
       + div('ttl ctr', 63, 0, None, None, '§T10§', tag='h1')
       + div('sub ctr', 143, 0, None, None, '§SUB§', tag='p')
       + div('or cut', 305, 85, 354, 415, extra='--c:34px;') + div('or cut', 305, 463, 353, 415, extra='--c:34px;')
       + div('wh cut', 276, 841, 354, 444, extra='--c:34px;')
       + div('wh', 285, 113, 133, 133, icon('brain', 66, '#F39E0B'))
       + div('wh', 286, 490, 133, 133, icon('agent', 62, '#F39E0B'))
       + div('or', 251, 869, 133, 143, icon('hands', 84, '#fff'))
       + div('rh', 463, 123, 200, None, '§RS1§', tag='h2') + div('rh', 463, 500, 200, None, '§RS2§', tag='h2')
       + div('rh', 463, 879, 200, None, '§RS3§', tag='h2')
       + div('rb', 571, 123, 285, None, '§RB§', tag='p') + div('rb', 571, 500, 285, None, '§RB§', tag='p')
       + div('rb w', 571, 879, 285, None, '§RB§', tag='p'))

# ---------- 11 التواريخ ----------
DX = (83, 317, 551, 792, 1033)
s11 = (div('sub', 65, 83, None, None, '§SUB§', tag='p')
       + div('ttl', 103, 83, None, None, '§T11§', tag='h1')
       + div('nv cut', 218, 0, 1280, 502, extra='--c:48px;')
       + ''.join(div('dt', 278, x, None, None, '§D%d§' % (i + 1), tag='p') for i, x in enumerate(DX))
       + '<svg class="ab flip" style="%s" viewBox="0 330 1280 24" aria-hidden="true">' % pos(330, 0, 1280, 24)
       + '<g stroke-width="4"><path d="M112 342H316M336 342H554" stroke="#F59F0C"/><path d="M574 342H783M803 342H1021M1041 342H1179" stroke="#8C6C2F"/></g>'
       + ''.join('<path d="M%d 335 %d 342 %d 349 %d 342z" fill="#F59F0C"/>' % (x, x + 7, x, x - 7) for x in (101, 326, 564, 793, 1031))
       + '</svg>'
       + ''.join(div('ko', 391, x, None, None, '§KO§', tag='h2') + div('kb', 440, x, 175, None, '§KB§', tag='p') for x in DX)
       + outcome())

# ---------- 12 المقاييس ----------
s12 = (div('sub', 65, 83, None, None, '§SUB§', tag='p')
       + div('ttl', 103, 83, None, None, '§T12§', tag='h1')
       + '<svg class="ab chart" id="kco-chart" style="%s" viewBox="0 0 660 470" aria-label="§CHART§" role="img"></svg>' % pos(205, 50, 660, 470)
       + div('nv cuts', 0, 739, 541, 720, extra='--c:51px;')
       + div('or ic val', 81, 725, 261, 88, '<bdi dir="ltr">92%</bdi>')
       + div('or ic val', 386, 725, 261, 88, '<bdi dir="ltr">1.827</bdi>')
       + div('mh', 193, 826, None, None, '§M1§', tag='h2') + div('mb', 241, 826, 395, None, '§MB12§', tag='p')
       + div('mh', 498, 816, None, None, '§M2§', tag='h2') + div('mb', 546, 816, 395, None, '§MB12§', tag='p'))

# ---------- 13 قنوات الدعم ----------
s13 = (div('', 0, 677, 603, 720, '<img class="ph flip" src="%ssupport.jpg" alt="§ALT13§" style="width:100%%;height:100%%">' % A)
       + '<svg class="ab flip" style="%s" viewBox="612 0 41 40" aria-hidden="true"><polygon points="612,0 653,0 653,40" fill="#D3D4D2"/></svg>' % pos(0, 612, 41, 40)
       + div('sub', 65, 83, None, None, '§SUB§', tag='p')
       + div('ttl', 103, 83, None, None, '§T13§', tag='h1')
       + div('bd', 271, 83, 515, None, '<p>§P13A§</p><p>§P13B§</p>', extra='line-height:25.6px;')
       + div('nv cut', 528, 0, 766, 192, extra='--c:27px;')
       + div('or', 518, 44, 89, 133, icon('agent', 44, '#fff'))
       + div('or', 514, 406, 89, 133, icon('phone', 44, '#fff'))
       + div('cl', 582, 153, None, None, '§EM§', tag='h2') + div('cv', 618, 153, None, None, '§EMV§', tag='p')
       + div('cl', 582, 519, None, None, '§PHN§', tag='h2') + div('cv', 618, 519, None, None, '<bdi dir="ltr">+1 (234) 564-9362</bdi>', tag='p'))

# ---------- 14 الخطوات التالية ----------
s14 = (div('or cut', 0, 0, 613, 245, extra='--c:53px;')
       + div('sub', 82, 83, None, None, '§SUB§', tag='p')
       + div('ttl', 117, 83, None, None, '§T14§', tag='h1')
       + div('', 245, 0, 545, 475, '<img class="ph flip" src="%soffice.jpg" alt="§ALT14§" style="width:100%%;height:100%%">' % A)
       + div('gl', 260, 664, 568, 1) + div('gl', 461, 664, 568, 1)
       + ''.join(div('nv cut ic num', ty, 679, 70, 74, '<bdi dir="ltr">0%d</bdi>' % (i + 1), extra='--c:10px;')
                 + div('gh', ty + 5, 783, None, None, '§A1§', tag='h2')
                 + div('gb', ty + 54, 783, 420, None, '§B14§', tag='p')
                 for i, ty in enumerate((90, 291, 492))))

SLIDES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]

SAMPLE_AR = 'هذا نص توضيحي. أضف النص المطلوب هنا.'
STR = {
    'en': {
        'ALT1': 'Team members greeting a key customer with a handshake', 'T1': 'KEY CUSTOMER ONBOARDING', 'T1S': 'PRESENTATION TEMPLATE',
        'LOGO': 'YOUR COMPANY LOGO HERE',
        'WHO': 'WHO WE ARE', 'T2': 'About Our Company', 'B2': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here.',
        'MS': 'MISSION STATEMENT', 'MB': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text.',
        'AP': 'WHAT SETS US APART', 'L1': 'Customer-focused approach', 'L2': 'Dedicated success team', 'L3': 'This is a sample text', 'L4': 'Add your text here',
        'OT': 'OUR TEAM', 'T3': 'Onboarding Team', 'N1': 'Sarah Johnson', 'N2': 'Michael Chen', 'N3': 'Emma Wilson',
        'R1': 'Customer Success Manager', 'R2': 'Implementation Specialist', 'R3': 'Training Coordinator', 'BIO': 'Add short bio here',
        'T4': 'Your Success Plan', 'SUB': 'YOU CAN ADD SUBHEADING HERE',
        'PH1': 'Phase 01', 'PH2': 'Phase 02', 'PH3': 'Phase 03', 'PH4': 'Phase 04',
        'G1': 'Goal Alignment', 'G2': 'Platform Configuration', 'G3': 'User Enablement', 'G4': 'Go-Live &amp; Adoption',
        'S4': 'This is a sample text. Add your desired text here. Add text here.',
        'OC': 'Outcome', 'OCB': 'This is a sample text. Add your desired text here.',
        'T5': 'What to Expect from Onboarding', 'WK1': 'Week 1', 'WK2': 'Week 2', 'WK3': 'Week 3', 'WK4': 'Week 4',
        'W1': 'Configure', 'W2': 'Train Teams', 'W3': 'Launch', 'W4': 'Optimize',
        'WB': 'This is a sample text. Add your desired text here.',
        'WB3': 'This is a sample text. Add your desired text here. Add your text here. This is a text.',
        'ALT6': 'A team reviewing work together in a bright office', 'T6': 'Product Overview',
        'F1': 'Dashboard &amp; Analytics', 'F2': 'Workflow Automation', 'F3': 'Reporting', 'F4': 'Collaboration Tools',
        'S6': 'This is a sample text. Add your desired text.',
        'C1': 'Assign Project Owner', 'C2': 'Activate Account', 'C3': 'Import Data',
        'B7': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here.',
        'T7': 'Getting Started Checklist',
        'B7L': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here. This is a sample text. Add your desired text here. Add text here. Add your desired text here.',
        'T8': 'Account Setup Guide', 'A1': 'Receive Welcome Email', 'A2': 'Activate Account', 'A3': 'Set Password &amp; Security',
        'A4': 'Configure Preferences', 'A5': 'Invite Team Members', 'A6': 'Access Dashboard', 'S8': 'This is a sample text. Add text here.',
        'T10': 'Training Resources', 'RS1': 'Knowledge Base', 'RS2': 'Live Workshops', 'RS3': 'Best Practice Guides',
        'RB': 'This is a sample text. Add your desired text here. A sample text.',
        'T11': 'Key Dates &amp; Deadlines', 'D1': 'JUN 5', 'D2': 'JUL 1', 'D3': 'AUG 29', 'D4': 'SEP 17', 'D5': 'OTC 30',
        'KO': 'Kickoff', 'KB': 'This is a sample text. Add your desired text here. Add text here.',
        'T12': 'Metrics for Success', 'CHART': 'Line chart of five weekly series', 'M1': 'User Adoption', 'M2': 'Customer Satisfaction',
        'MB12': 'This is a sample text. Add your desired text here. This is a sample text. Add your desired text here. Add text here',
        'ALT13': 'Support specialists working at their computers', 'T13': 'Support Channels',
        'P13A': 'This is a sample text. Add your desired text here. Add text here. Add your desired text here. This is a sample text. Add your desired text here.',
        'P13B': 'Add text here. Add your desired text here. This is a sample text. Add your desired text here.',
        'EM': 'Email Support', 'EMV': 'help@company.com', 'PHN': 'Phone',
        'ALT14': 'Colleagues working in a modern office', 'T14': 'Next Steps',
        'B14': 'This is a sample text. Add your desired text here. Add text here. Add your text here. This is a sample text.',
    },
    'ar': {
        'ALT1': 'أعضاء الفريق يستقبلون عميلًا رئيسيًا بالمصافحة', 'T1': 'تهيئة العملاء الرئيسيين', 'T1S': 'قالب عرض تقديمي',
        'LOGO': 'ضع شعار شركتك هنا',
        'WHO': 'من نحن', 'T2': 'نبذة عن شركتنا', 'B2': SAMPLE_AR + ' أضف نصًا هنا. أضف النص المطلوب هنا.',
        'MS': 'بيان الرسالة', 'MB': SAMPLE_AR + ' أضف نصك هنا. هذا نص توضيحي.',
        'AP': 'ما يميّزنا', 'L1': 'نهج يتمحور حول العميل', 'L2': 'فريق نجاح متفرّغ', 'L3': 'هذا نص توضيحي', 'L4': 'أضف نصك هنا',
        'OT': 'فريقنا', 'T3': 'فريق التهيئة', 'N1': 'سارة جونسون', 'N2': 'مايكل تشين', 'N3': 'إيما ويلسون',
        'R1': 'مديرة نجاح العملاء', 'R2': 'أخصائي التنفيذ', 'R3': 'منسّقة التدريب', 'BIO': 'أضف نبذة قصيرة هنا',
        'T4': 'خطة نجاحك', 'SUB': 'يمكنك إضافة عنوان فرعي هنا',
        'PH1': 'المرحلة <bdi dir="ltr">01</bdi>', 'PH2': 'المرحلة <bdi dir="ltr">02</bdi>', 'PH3': 'المرحلة <bdi dir="ltr">03</bdi>', 'PH4': 'المرحلة <bdi dir="ltr">04</bdi>',
        'G1': 'مواءمة الأهداف', 'G2': 'تهيئة المنصّة', 'G3': 'تمكين المستخدمين', 'G4': 'الإطلاق والتبنّي',
        'S4': SAMPLE_AR + ' أضف نصًا هنا.',
        'OC': 'النتيجة', 'OCB': SAMPLE_AR,
        'T5': 'ما تتوقّعه من التهيئة', 'WK1': 'الأسبوع <bdi dir="ltr">1</bdi>', 'WK2': 'الأسبوع <bdi dir="ltr">2</bdi>', 'WK3': 'الأسبوع <bdi dir="ltr">3</bdi>', 'WK4': 'الأسبوع <bdi dir="ltr">4</bdi>',
        'W1': 'الإعداد', 'W2': 'تدريب الفرق', 'W3': 'الإطلاق', 'W4': 'التحسين',
        'WB': SAMPLE_AR,
        'WB3': SAMPLE_AR + ' أضف نصك هنا. هذا نص.',
        'ALT6': 'فريق يراجع العمل معًا في مكتب مشرق', 'T6': 'نظرة على المنتج',
        'F1': 'لوحات المتابعة والتحليلات', 'F2': 'أتمتة سير العمل', 'F3': 'التقارير', 'F4': 'أدوات التعاون',
        'S6': 'هذا نص توضيحي. أضف النص المطلوب.',
        'C1': 'تعيين مسؤول المشروع', 'C2': 'تفعيل الحساب', 'C3': 'استيراد البيانات',
        'B7': SAMPLE_AR + ' أضف نصًا هنا. أضف النص المطلوب هنا.',
        'T7': 'قائمة البدء',
        'B7L': SAMPLE_AR + ' أضف نصًا هنا. أضف النص المطلوب هنا. ' + SAMPLE_AR + ' أضف نصًا هنا. أضف النص المطلوب هنا.',
        'T8': 'دليل إعداد الحساب', 'A1': 'استلام رسالة الترحيب', 'A2': 'تفعيل الحساب', 'A3': 'ضبط كلمة المرور والأمان',
        'A4': 'تهيئة التفضيلات', 'A5': 'دعوة أعضاء الفريق', 'A6': 'الدخول إلى لوحة المتابعة', 'S8': 'هذا نص توضيحي. أضف نصًا هنا.',
        'T10': 'موارد التدريب', 'RS1': 'قاعدة المعرفة', 'RS2': 'ورش عمل مباشرة', 'RS3': 'أدلة أفضل الممارسات',
        'RB': SAMPLE_AR + ' نص توضيحي.',
        'T11': 'التواريخ والمواعيد النهائية', 'D1': '<bdi dir="ltr">5</bdi> يونيو', 'D2': '<bdi dir="ltr">1</bdi> يوليو', 'D3': '<bdi dir="ltr">29</bdi> أغسطس',
        'D4': '<bdi dir="ltr">17</bdi> سبتمبر', 'D5': '<bdi dir="ltr">30</bdi> أكتوبر',
        'KO': 'الانطلاق', 'KB': SAMPLE_AR + ' أضف نصًا هنا.',
        'T12': 'مقاييس النجاح', 'CHART': 'رسم خطي لخمس سلاسل أسبوعية', 'M1': 'تبنّي المستخدمين', 'M2': 'رضا العملاء',
        'MB12': SAMPLE_AR + ' ' + SAMPLE_AR + ' أضف نصًا هنا',
        'ALT13': 'أخصائيو دعم يعملون على حواسيبهم', 'T13': 'قنوات الدعم',
        'P13A': SAMPLE_AR + ' أضف نصًا هنا. أضف النص المطلوب هنا. ' + SAMPLE_AR,
        'P13B': 'أضف نصًا هنا. أضف النص المطلوب هنا. ' + SAMPLE_AR,
        'EM': 'الدعم عبر البريد', 'EMV': 'بريد الدعم الإلكتروني لشركتك', 'PHN': 'الهاتف',
        'ALT14': 'زملاء يعملون في مكتب حديث', 'T14': 'الخطوات التالية',
        'B14': SAMPLE_AR + ' أضف نصًا هنا. أضف نصك هنا. هذا نص توضيحي.',
    },
}

# بيانات الرسم الخطي (الشريحة 12): خمس سلاسل على ستة أسابيع، المحور من 5 إلى 105
JSON_BLOCKS = {'chart-data': {
    'ar': {'labels': ['أسبوع 1', 'أسبوع 2', 'أسبوع 3', 'أسبوع 4', 'أسبوع 5', 'أسبوع 6'], 'min': 5, 'max': 105, 'step': 10,
           'series': [{'name': 'السلسلة 1', 'color': '#F39E0B', 'values': [91.5, 99.6, 86, 82, 88.3, 95.4]},
                      {'name': 'السلسلة 2', 'color': '#F4B65A', 'values': [78.8, 87.8, 80.5, 66.5, 70.2, 90.5]},
                      {'name': 'السلسلة 3', 'color': '#F6C478', 'values': [61.9, 67.7, 73.9, 37.8, 72.2, 83.4]},
                      {'name': 'السلسلة 4', 'color': '#EFE2CD', 'values': [45.9, 34.7, 60.9, 42, 57.9, 76.1]},
                      {'name': 'السلسلة 5', 'color': '#F9D9A0', 'values': [27.8, 11.4, 64.8, 18.2, 50.1, 77.5]}]},
    'en': {'labels': ['W1', 'W2', 'W3', 'W4', 'W5', 'W6'], 'min': 5, 'max': 105, 'step': 10,
           'series': [{'name': 'Series 1', 'color': '#F39E0B', 'values': [91.5, 99.6, 86, 82, 88.3, 95.4]},
                      {'name': 'Series 2', 'color': '#F4B65A', 'values': [78.8, 87.8, 80.5, 66.5, 70.2, 90.5]},
                      {'name': 'Series 3', 'color': '#F6C478', 'values': [61.9, 67.7, 73.9, 37.8, 72.2, 83.4]},
                      {'name': 'Series 4', 'color': '#EFE2CD', 'values': [45.9, 34.7, 60.9, 42, 57.9, 76.1]},
                      {'name': 'Series 5', 'color': '#F9D9A0', 'values': [27.8, 11.4, 64.8, 18.2, 50.1, 77.5]}]},
}}

EXTRA_SCRIPT = """  // الرسم الخطي: المحور الرأسي في جهة البداية، والأسبوع الأول في جهة البداية؛ منحنيات ناعمة (Catmull-Rom)
  function drawChart() {
    var svg = document.getElementById('kco-chart'); if (!svg) return;
    var d = JSON.parse(document.getElementById('chart-data').textContent), NS = 'http://www.w3.org/2000/svg';
    var W = 660, x0 = 71, x1 = 644, yTop = 23, yBot = 431, n = d.labels.length, cw = (x1 - x0) / n;
    function X(i) { var x = x0 + cw * (i + .5); return RTL ? W - x : x; }
    function Y(v) { return yBot - (v - d.min) / (d.max - d.min) * (yBot - yTop); }
    function el(t, a, txt) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); if (txt != null) e.textContent = txt; svg.appendChild(e); return e; }
    for (var v = d.min; v <= d.max; v += d.step) {
      var y = Y(v);
      if (v > d.min) el('line', { x1: RTL ? W - x1 : x0, x2: RTL ? W - x0 : x1, y1: y, y2: y, stroke: '#F2F2F2', 'stroke-width': 1 });
      el('text', { x: RTL ? W - x0 + 12 : x0 - 12, y: y + 5, 'text-anchor': RTL ? 'start' : 'end', 'font-size': 15, fill: '#3A3F47' }, String(v));
    }
    el('line', { x1: RTL ? W - x1 : x0, x2: RTL ? W - x0 : x1, y1: yBot, y2: yBot, stroke: '#D9D9D9', 'stroke-width': 1.2 });
    for (var i = 0; i <= n; i++) { var tx = RTL ? W - (x0 + cw * i) : x0 + cw * i; el('line', { x1: tx, x2: tx, y1: yBot, y2: yBot + 5, stroke: '#D9D9D9' }); }
    d.labels.forEach(function (l, i) { el('text', { x: X(i), y: yBot + 24, 'text-anchor': 'middle', 'font-size': 15, fill: '#3A3F47' }, l); });
    d.series.slice().reverse().forEach(function (s) {
      var p = s.values.map(function (v, i) { return [X(i), Y(v)]; }), path = 'M' + p[0][0] + ' ' + p[0][1];
      for (var i = 0; i < p.length - 1; i++) {
        var a = p[i - 1] || p[i], b = p[i], c = p[i + 1], e = p[i + 2] || c, t = 6;
        path += ' C' + (b[0] + (c[0] - a[0]) / t) + ' ' + (b[1] + (c[1] - a[1]) / t) + ' ' + (c[0] - (e[0] - b[0]) / t) + ' ' + (c[1] - (e[1] - b[1]) / t) + ' ' + c[0] + ' ' + c[1];
      }
      el('path', { d: path, fill: 'none', stroke: s.color, 'stroke-width': 4.5, 'stroke-linecap': 'round' });
    });
  }
  drawChart();"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'cx', 'icon': '🤝',
    'name': 'تهيئة العملاء الرئيسيين', 'nameEn': 'Key Customer Onboarding',
    'description': 'أربع عشرة شريحة لتهيئة العملاء: من نحن، الفريق، خطة النجاح، الأسابيع، الإعداد، التدريب، المواعيد، المقاييس، الدعم',
    'descriptionEn': 'Fourteen onboarding slides: about us, team, success plan, weeks, setup, training, dates, metrics, support',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'نبذة عن شركتنا', 'titleEn': 'About Our Company'},
        {'title': 'فريق التهيئة', 'titleEn': 'Onboarding Team'},
        {'title': 'خطة نجاحك', 'titleEn': 'Your Success Plan'},
        {'title': 'ما تتوقّعه من التهيئة', 'titleEn': 'What to Expect from Onboarding'},
        {'title': 'نظرة على المنتج', 'titleEn': 'Product Overview'},
        {'title': 'قائمة البدء', 'titleEn': 'Getting Started Checklist'},
        {'title': 'دليل إعداد الحساب', 'titleEn': 'Account Setup Guide'},
        {'title': 'دليل إعداد الحساب (بديل)', 'titleEn': 'Account Setup Guide (Alt)'},
        {'title': 'موارد التدريب', 'titleEn': 'Training Resources'},
        {'title': 'التواريخ والمواعيد النهائية', 'titleEn': 'Key Dates & Deadlines', 'needsData': True},
        {'title': 'مقاييس النجاح', 'titleEn': 'Metrics for Success', 'needsData': True},
        {'title': 'قنوات الدعم', 'titleEn': 'Support Channels'},
        {'title': 'الخطوات التالية', 'titleEn': 'Next Steps'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور وغيّر النصوص والأرقام فقط؛ '
             'الرسم الخطي في الشريحة 12 يُرسم من كتلة chart-data (التسميات والسلاسل وقيمها) فعدّل أرقامه هناك.',
}
