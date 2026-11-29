# -*- coding: utf-8 -*-
# نموذج «عرض أعمال إبداعي»: اثنتا عشرة شريحة على خلفية موجات زرقاء فاتحة (صورة مركّبة من الشرائح بلا محتوى)،
# عناوين كحلية غامقة، صناديق بتدرّج أزرق، وبطاقات رمادية فاتحة. الخلفية وصورة الغلاف تنعكسان في العربية بـ scaleX(-1)؛
# الخريطة لا تنعكس (جغرافيا) بل يتبدل موضعها فقط.
KEY = 'sl-creative-business-powerpoint'
TITLE = {'ar': 'عرض أعمال إبداعي', 'en': 'Creative Business Presentation'}
COMMENT = ('نموذج «عرض أعمال إبداعي»: غلاف برسم أعمدة صاعد، المحتويات، من نحن، المقدمة والقيم، تحديات العمل، تحليل السوق بخريطة، '
           'النهج المقترح بخمس مراحل، قيم العمل، نظرة مالية برسمين، الجدول الزمني بأربع مراحل، المخاطر المحتملة، والملخص.')
VARS = ('--ink: #262626; --ink-2: #404040; --navy: #1D2F4A; --gray: #595959; --mute: #808080; --accent: #1F66D6; '
        '--blue: #0A4FC0; --card: #F2F2F2; --rule: #D4D4D6; --bg: #FFFFFF; '
        '--grad: linear-gradient(to top right, #0A50C4 0%, #3A7AE2 55%, #559BFB 100%);')
A = '/templates/freeform/sl-creative-business-powerpoint/assets/'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}


def T(tag, cls, x, cy, F, L, tok, w=None, extra='', end=False):
    """نص بموضع مطلق: cy منتصف السطر الأول في الأصل، x بداية السطر (أو نهايته مع end)."""
    top = round(cy - L / 2 - 0.03 * F)
    st = 'top:%dpx;' % top + ('inset-inline-end:%dpx;' % x if end else 'inset-inline-start:%dpx;' % x)
    if w: st += 'width:%dpx;' % w
    st += 'font-size:%gpx;line-height:%gpx;' % (F, L) + extra
    return '<%s class="t %s" style="%s">§%s§</%s>' % (tag, cls, st, tok, tag)


def B(x, y, w, h, cls, extra='', inner=''):
    return '<div class="%s" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;%s">%s</div>' % (cls, y, x, w, h, extra, inner)


# ---------- الأيقونات (24×24) ----------
O = 'fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"'
I = {
    # خطية
    'biz': '<g %s><circle cx="10" cy="5.5" r="3.6"/><path d="M3 21v-4.5c0-2.6 2.3-4.4 7-4.4s7 1.8 7 4.4"/><path d="M8.8 12.3l1.2 1.5 1.2-1.5M10 13.8l-.9 4.2 .9 1 .9-1-.9-4.2"/><path d="M13.5 15.5h9v6h-9zM16.5 15.5v-1.3h3v1.3M17.2 18.2h1.6"/></g>' % O,
    'eye': '<g %s><path d="M1.5 12S5.5 5.5 12 5.5 22.5 12 22.5 12 18.5 18.5 12 18.5 1.5 12 1.5 12z"/><circle cx="12" cy="12" r="3.6"/><circle cx="12" cy="12" r="1.4"/></g>' % O,
    'target': '<g %s><circle cx="11" cy="13" r="9"/><circle cx="11" cy="13" r="6"/><circle cx="11" cy="13" r="3"/><path d="M11 13l9-9M17 4.5V7h2.5M20 4l2 0M20 4l0-2"/></g>' % O,
    'growth': '<g %s><path d="M2 22.5h20"/><path d="M3.5 21v-5h3.5v5zM9 21v-8h3.5v8zM15 21V6h3.5v15z"/><path d="M3 13l9-8M8.5 5H12v3.5"/></g>' % O,
    'down': '<g %s><path d="M12 3v12M7 10.5l5 5 5-5"/><path d="M2.5 15v5.5h19V15"/></g>' % O,
    'people': '<g %s><circle cx="12" cy="9.5" r="3"/><path d="M6.5 20c0-3 2.5-4.6 5.5-4.6s5.5 1.6 5.5 4.6"/><circle cx="5" cy="6.5" r="2.5"/><path d="M1 15.5c0-2.4 1.6-3.8 4-3.8 1 0 1.9.2 2.6.7"/><circle cx="19" cy="6.5" r="2.5"/><path d="M23 15.5c0-2.4-1.6-3.8-4-3.8-1 0-1.9.2-2.6.7"/></g>' % O,
    'climb': '<g %s><circle cx="5" cy="4" r="1.8"/><circle cx="10" cy="4" r="1.8"/><circle cx="15" cy="4" r="1.8"/><path d="M3.2 15V8.5c0-1.3.8-2 1.8-2s1.8.7 1.8 2V15M8.2 13V8.5c0-1.3.8-2 1.8-2s1.8.7 1.8 2V12M13.2 11V8.5c0-1.3.8-2 1.8-2s1.8.7 1.8 2V10"/><path d="M4 15v5M6 15v5M9 13v5M11 13v5"/><path d="M2 22l8-6 3 2 9-7M18.5 11H22v3.5"/></g>' % O,
    'door': '<g %s><path d="M2 21.5h20M6 21.5V2.5h12v19"/><path d="M6 2.5l7 2.5v16.5L6 21.5"/><path d="M11 12.5h.8"/></g>' % O,
    'shield': '<g %s><path d="M12 2.5l8 3v6c0 5-3.5 8.6-8 10-4.5-1.4-8-5-8-10v-6z"/><path d="M12 5l5.5 2v4.6c0 3.6-2.4 6.3-5.5 7.4-3.1-1.1-5.5-3.8-5.5-7.4V7z"/><path d="M9 12l2.2 2.2 4-4.2"/></g>' % O,
    'chat': '<g %s><path d="M2 3.5h12v8H7l-3 2.6V11.5H2z"/><path d="M14.5 8H22v8h-1.8v2.6L17 16h-6.5v-3"/></g>' % O,
    'board': '<g %s><path d="M2 4h20M3.5 4v12h17V4M12 2v2M12 16l-4 6M12 16l4 6"/><path d="M10.5 7.5v5.5l4.5-2.75z"/></g>' % O,
    'bank': '<g %s><path d="M2.5 8L12 3l9.5 5zM3 8.5h18"/><path d="M5 10.5v7M9 10.5v7M15 10.5v7M19 10.5v7M3 19.5h18M2 21.5h20"/></g>' % O,
    'coins': '<g %s><ellipse cx="9" cy="5" rx="5.5" ry="2"/><path d="M3.5 5v2.5c0 1.1 2.5 2 5.5 2s5.5-.9 5.5-2V5M3.5 7.5V10c0 1.1 2.5 2 5.5 2"/><ellipse cx="15" cy="13" rx="5.5" ry="2"/><path d="M9.5 13v2.5c0 1.1 2.5 2 5.5 2s5.5-.9 5.5-2V13M9.5 15.5V18c0 1.1 2.5 2 5.5 2s5.5-.9 5.5-2v-2.5"/><path d="M3.5 10v2.5c0 1.1 2.5 2 5.5 2"/></g>' % O,
    'person': '<g %s><circle cx="12" cy="7" r="4.5"/><path d="M3.5 21.5c0-4.6 3.8-7.2 8.5-7.2s8.5 2.6 8.5 7.2z"/></g>' % O,
    'bulb': '<g %s><path d="M9 17.5c0-2-3-3.6-3-7.5a6 6 0 0 1 12 0c0 3.9-3 5.5-3 7.5zM9.5 20h5M10.5 22.5h3"/><path d="M12 1v-1M3.5 10H2M22 10h-1.5M5.5 3.5l-1-1M18.5 3.5l1-1"/></g>' % O,
    'cash': '<g %s><path d="M2 9.5h20v11H2z"/><circle cx="12" cy="15" r="2.4"/><path d="M5 12.5v5M19 12.5v5"/><path d="M3.5 9.5L18.5 3.5l1.6 3.4M7 9.5l9.5-3.8"/></g>' % O,
    'chartup': '<g %s><path d="M2.5 2.5v19h19"/><path d="M6 18v-4.5h3V18zM11 18v-7h3v7zM16 18V6.5h3V18z"/><path d="M5.5 10.5l5-5 3 2.5 5-4.5M16 3.5h2.5V6"/></g>' % O,
    # ممتلئة
    'globe': '<g %s><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18M4.5 7.5h15M4.5 16.5h15"/></g>' % O,
    'mind': '<path d="M12.5 2C8 2 5 5.2 5 9.2c0 1.5.4 2.6 1 3.7L4.3 16.5h2.2v3.2c0 1 .8 1.8 1.8 1.8h3v-3h1.2C17 18.5 20 15 20 10.5 20 5.6 16.8 2 12.5 2z"/><circle cx="11.2" cy="11.8" r="2.1" fill="#3F7FE6"/><circle cx="14.6" cy="7.6" r="1.8" fill="#3F7FE6"/><circle cx="11.2" cy="11.8" r=".8"/><circle cx="14.6" cy="7.6" r=".7"/>',
    'team': '<circle cx="12" cy="8" r="3"/><circle cx="5.5" cy="9" r="2.3"/><circle cx="18.5" cy="9" r="2.3"/><path d="M12 12.3c-3.2 0-5.6 1.8-5.6 4.3V18h11.2v-1.4c0-2.5-2.4-4.3-5.6-4.3zM5.5 12.6c-2.2 0-4 1.2-4 3V17h3.4v-.9c0-1.3.5-2.4 1.5-3.3a5 5 0 0 0-.9-.2zM18.5 12.6a5 5 0 0 0-.9.2c1 .9 1.5 2 1.5 3.3v.9h3.4v-1.4c0-1.8-1.8-3-4-3z"/>',
    'bars': '<path d="M5 20.5V3.5h1.4v15.6H21v1.4z"/><rect x="8" y="13.5" width="2.6" height="5"/><rect x="11.7" y="10" width="2.6" height="8.5"/><rect x="15.4" y="6.5" width="2.6" height="12"/>',
    'pie': '<path d="M11 3.5a8.5 8.5 0 1 0 8.5 8.5H11z"/><path d="M13 2v8h8a8 8 0 0 0-8-8z"/>',
    'diamond': '<path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M6.5 4h11l4 5-9.5 11L2.5 9zM2.5 9h19M9.5 4L8 9l4 11 4-11-1.5-5"/>',
    'cal': '<path d="M7 2h1.8v2.5H7zM15.2 2H17v2.5h-1.8z"/><path fill-rule="evenodd" d="M3 5h18v16H3zm1.8 4.5v9.7h14.4V9.5zM6.5 11h2.5v2H6.5zm4.2 0h2.5v2h-2.5zm4.3 0h2.5v2H15zm-8.5 3.6h2.5v2H6.5zm4.2 0h2.5v2h-2.5zm4.3 0h2.5v2H15z"/>',
    'heart': '<path d="M12 21s-8.5-5.3-8.5-11.2A4.8 4.8 0 0 1 12 7a4.8 4.8 0 0 1 8.5 2.8C20.5 15.7 12 21 12 21z"/>',
    'search': '<path fill-rule="evenodd" d="M10 2.5a7.5 7.5 0 1 1 0 15 7.5 7.5 0 0 1 0-15zm0 2a5.5 5.5 0 1 0 0 11 5.5 5.5 0 0 0 0-11z"/><path d="M15.5 16.2l1.5-1.5 5.3 5.3a1 1 0 0 1 0 1.4l-.1.1a1 1 0 0 1-1.4 0z"/><path d="M7.3 9.5h1.4v4H7.3zM9.6 7.5H11v6H9.6zM11.9 10.5h1.4v3h-1.4z"/>',
    'gears': '<path d="M14.6 2h2.2l.4 1.8a5 5 0 0 1 1.3.8l1.7-.6 1.1 1.9-1.4 1.2a5 5 0 0 1 0 1.6l1.4 1.2-1.1 1.9-1.7-.6a5 5 0 0 1-1.3.8l-.4 1.8h-2.2l-.4-1.8a5 5 0 0 1-1.3-.8l-1.7.6-1.1-1.9 1.4-1.2a5 5 0 0 1 0-1.6L9.8 5.9l1.1-1.9 1.7.6a5 5 0 0 1 1.3-.8zm1.1 3.8a2 2 0 1 0 0 4 2 2 0 0 0 0-4z" fill-rule="evenodd"/><path d="M6.8 10.5h2.2l.4 1.8a5 5 0 0 1 1.3.8l1.7-.6 1.1 1.9-1.4 1.2a5 5 0 0 1 0 1.6l1.4 1.2-1.1 1.9-1.7-.6a5 5 0 0 1-1.3.8l-.4 1.8H6.8l-.4-1.8a5 5 0 0 1-1.3-.8l-1.7.6-1.1-1.9 1.4-1.2a5 5 0 0 1 0-1.6l-1.4-1.2 1.1-1.9 1.7.6a5 5 0 0 1 1.3-.8zm1.1 3.8a2 2 0 1 0 0 4 2 2 0 0 0 0-4z" fill-rule="evenodd"/>',
    'layers': '<path d="M12 3l10 5.2-10 5.2L2 8.2z"/><path d="M4.6 11.3L12 15.2l7.4-3.9 2.6 1.4-10 5.2-10-5.2z"/>',
    'tgt': '<path fill-rule="evenodd" d="M11 3a10 10 0 1 0 10 10h-2.2A7.8 7.8 0 1 1 11 5.2zm0 4.2a5.8 5.8 0 1 0 5.8 5.8h-2.2A3.6 3.6 0 1 1 11 9.4z"/><circle cx="11" cy="13" r="1.8"/><path d="M11.3 11.3l7-7 .9.9-7 7z"/><path d="M17.3 1.8l.4 3.5 3.5.4-2.6 2.6-3.5-.4-.4-3.5z"/>',
    'barup': '<path d="M3 21h18v1.5H3z"/><rect x="4" y="14" width="3.6" height="6"/><rect x="9" y="10" width="3.6" height="10"/><rect x="14" y="6" width="3.6" height="14"/><path d="M3.5 12.5l6-5.5 3 2.5 5.5-5.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M16 3h4v4z"/>',
    'check': '<circle cx="12" cy="12" r="10"/><path d="M7.2 12.2l3.2 3.2 6.4-6.6" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
    'truck': '<path d="M5 6h10v10H5z"/><path d="M15.5 9h3.6l2.9 3.6V16h-6.5z"/><circle cx="8.5" cy="17.5" r="2"/><circle cx="18" cy="17.5" r="2"/><path d="M1 8h3v1.2H1zM.5 10.8h3.5V12H.5zM1.5 13.6h2.5v1.2H1.5z"/>',
    'coinsf': '<ellipse cx="9" cy="5" rx="6" ry="2.3"/><path d="M3 6.4v1.8c0 1.3 2.7 2.3 6 2.3s6-1 6-2.3V6.4c-1.3.9-3.5 1.4-6 1.4S4.3 7.3 3 6.4zM3 9.6v1.8c0 1.3 2.7 2.3 6 2.3v-2.2c-2.5 0-4.7-.6-6-1.9z"/><ellipse cx="15" cy="13" rx="6" ry="2.3"/><path d="M9 14.4v1.8c0 1.3 2.7 2.3 6 2.3s6-1 6-2.3v-1.8c-1.3.9-3.5 1.4-6 1.4s-4.7-.5-6-1.4zM9 17.6v1.8c0 1.3 2.7 2.3 6 2.3s6-1 6-2.3v-1.8c-1.3.9-3.5 1.4-6 1.4s-4.7-.5-6-1.4z"/>',
    'doc': '<path fill-rule="evenodd" d="M5 2h9.5L19 6.5V22H5zm2 2v16h10V7.5h-4V4zM8.5 10h7v1.4h-7zm0 3h7v1.4h-7zm0 3h7v1.4h-7z"/>',
    'mega': '<path d="M3 9.5h3.5l9-5v15l-9-5H3z"/><path d="M6 14.5l1.5 5.5h2.6l-1.2-5"/><path d="M18 8.5a4 4 0 0 1 0 7" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>',
    'inbox': '<circle cx="15.5" cy="6.5" r="4.5"/><path d="M13.4 6.6l1.5 1.5 2.8-2.9" stroke="#3F7FE6" stroke-width="1.4" fill="none"/><path d="M2 12h4l2 3h8l2-3h4v8.5H2z"/><path d="M4.5 11l1.8-3.5h3.5v1.4H7.2L6.3 11z"/>',
    'rocket': '<path d="M20.5 3.5c-4.5 0-8.2 2.3-10.6 6.3L6.5 10 4 13l3.6 1 2.4 2.4 1 3.6 3-2.5.2-3.4c4-2.4 6.3-6.1 6.3-10.6zM15 7.5a1.6 1.6 0 1 1 0 3.2 1.6 1.6 0 0 1 0-3.2z" fill-rule="evenodd"/><path d="M6.2 16.2c-1.6.3-2.6 1.6-2.7 4.3 2.7-.1 4-1.1 4.3-2.7z"/>',
}


def ic(name, cls='ic'):
    return '<svg class="%s" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">%s</svg>' % (cls, I[name])


FOOT = '<p class="t foot"><b>§FT1§</b> §FT2§</p>'
RULE = '<div class="rule"></div>'
BG = '<img class="bgimg" src="%sbg.jpg" alt="">' % A


def head(kick, ttl, rule=True, ttl_cy=131):
    s = BG + (RULE if rule else '')
    if kick: s += T('p', 'kick', 64, 70, 26, 32, kick)
    s += T('h1', 'ttl', 64, ttl_cy, 59, 70, ttl)
    return s


STYLE = """  .t { position: absolute; margin: 0; }
  .bgimg { position: absolute; inset: 0; width: 1280px; height: 720px; object-fit: cover; }
  html[dir="rtl"] { --grad: linear-gradient(to top left, #0A50C4 0%, #3A7AE2 55%, #559BFB 100%); }
  html[dir="rtl"] .bgimg, html[dir="rtl"] .mir { transform: scaleX(-1); }
  .rule { position: absolute; top: 35px; inset-inline-start: 64px; width: 1152px; height: 1px; background: var(--rule); }
  .kick { color: var(--gray); font-weight: 400; white-space: nowrap; }
  .ttl { color: var(--navy); font-weight: 700; white-space: nowrap; letter-spacing: -.2px; }
  .foot { top: 662px; inset-inline-start: 64px; font-size: 17px; line-height: 22px; color: var(--mute); white-space: nowrap; }
  .foot b { color: var(--navy); font-weight: 700; }
  .body { color: var(--ink-2); font-weight: 400; }
  .gr { position: absolute; background: var(--grad); color: #fff; }
  .card { position: absolute; background: var(--card); }
  .ic { display: block; }
  .ib { position: absolute; display: grid; place-items: center; border-radius: 50%; background: var(--grad); color: #fff; }
  .ib .ic { width: 50%; height: 50%; }
  html[lang="ar"] .ttl { letter-spacing: 0; }
  /* 1: الغلاف */
  .s1 .cov { position: absolute; top: 178px; inset-inline-start: 376px; width: 856px; height: 460px; }
  .s1 .ttl { white-space: normal; color: var(--navy); }
  .s1 .sub { color: var(--ink-2); font-weight: 700; white-space: nowrap; }
  /* 2: المحتويات */
  .s2 .ag { position: absolute; inset-inline-start: 678px; width: 538px; height: 58px; border-bottom: 1px solid #CFD3D8; display: flex; align-items: center; justify-content: space-between; }
  .s2 .ag span { font-size: 22.5px; color: var(--navy); }
  .s2 .ag b { font-size: 29px; font-weight: 700; color: var(--navy); padding-inline-end: 10px; }
  /* 3: من نحن */
  .s3 .rule { width: 539px; }
  .s3 .photo { position: absolute; top: 0; inset-inline-end: 0; width: 640px; height: 520px; object-fit: cover; }
  .s3 .pc { border-radius: 22px; }
  .s3 .pc .ic { position: absolute; top: 50px; inset-inline-start: 40px; width: 104px; height: 96px; }
  .s3 .pc h2 { font-weight: 700; color: #fff; }
  .s3 .pc p { color: #fff; }
  /* 4: المقدمة */
  .s4 .card { border-radius: 24px; }
  .s4 .sq { position: absolute; top: 35px; inset-inline-start: 35px; width: 97px; height: 85px; border-radius: 10px; background: var(--grad); color: #fff; display: grid; place-items: center; }
  .s4 .sq .ic { width: 56px; height: 56px; }
  .s4 .card h2 { font-weight: 700; color: var(--ink); }
  .s4 .band { border-radius: 14px; }
  .s4 .band .t { color: #fff; }
  .s4 .band .ic { position: absolute; color: #fff; }
  .s4 .band .vl { position: absolute; top: 21px; width: 1px; height: 76px; background: rgb(255 255 255 / .55); }
  .s4 .cv { font-weight: 700; }
  .s4 .kv { font-weight: 700; }
  /* 5: تحديات العمل */
  .s5 .lb { border-radius: 16px; }
  .s5 .lb .ic { position: absolute; inset-inline-start: 60px; width: 90px; height: 90px; }
  .s5 .lb p { margin: 0; position: absolute; inset-inline-start: 0; width: 209px; text-align: center; font-size: 21px; font-weight: 700; color: #fff; }
  .s5 .pn { position: absolute; background: rgb(255 255 255 / .75); border-radius: 16px; }
  .s5 .ln { position: absolute; height: 2px; background: #4B8EEF; }
  .s5 .dt { position: absolute; width: 20px; height: 20px; border-radius: 50%; background: #fff; border: 2.5px solid #4B8EEF; }
  .s5 .de { position: absolute; width: 9px; height: 9px; border-radius: 50%; background: #4B8EEF; }
  .s5 .num { color: var(--blue); font-weight: 700; }
  .s5 .ph { color: var(--ink); font-weight: 700; }
  .s5 .tx { color: var(--ink-2); }
  /* 6: تحليل السوق */
  .s6 .sh { color: var(--ink-2); font-weight: 700; }
  .s6 .hr { position: absolute; top: 176px; inset-inline-start: 64px; width: 652px; height: 1px; background: var(--rule); }
  .s6 .map { position: absolute; top: 215px; inset-inline-start: 50px; width: 685px; height: 375px; }
  .s6 .mi { position: absolute; inset: 0; direction: ltr; }
  .s6 .map img { position: absolute; inset: 0; width: 685px; height: 375px; }
  .s6 .map .lbl { position: absolute; width: 180px; height: 32px; border-radius: 3px; background: linear-gradient(to top, #0D57CC, #5C9CF6); color: #fff; font-size: 17.5px; font-weight: 700; line-height: 32px; padding: 0 10px; white-space: nowrap; }
  html[dir="rtl"] .s6 .map .lbl { direction: rtl; }
  .s6 .map .vl { position: absolute; width: 3px; background: #4F8DEE; }
  .s6 .map .pin { position: absolute; width: 27px; height: 27px; border-radius: 50%; background: #fff; border: 3px solid #4F8DEE; }
  .s6 .sh2 { color: var(--ink); font-weight: 700; }
  .s6 .card { border-radius: 24px; }
  .s6 .it h3 { font-weight: 700; color: var(--ink); }
  .s6 .it p { color: var(--ink-2); }
  .s6 .kd { position: absolute; inset-inline-start: 767px; width: 427px; height: 51px; border-bottom: 1px solid #D5D7DA; display: flex; align-items: center; gap: 15px; font-size: 18px; color: var(--ink-2); }
  .s6 .kd.l { border-bottom: 0; }
  .s6 .kd i { flex: none; width: 36px; height: 36px; border-radius: 50%; background: var(--grad); color: #fff; display: grid; place-items: center; }
  .s6 .kd i .ic { width: 19px; height: 19px; }
  /* 7: النهج المقترح */
  .s7 .stp { position: absolute; top: 202px; width: 192px; height: 210px; }
  .s7 .arc { position: absolute; inset: 0; width: 192px; height: 210px; }
  .s7 .stp .ib { top: 20px; inset-inline-start: 20px; width: 152px; height: 152px; }
  .s7 .stp .ib .ic { width: 52px; height: 52px; }
  .s7 .chev { position: absolute; top: 333px; width: 42px; height: 90px; }
  .s7 h2 { color: var(--ink); font-weight: 700; text-align: center; height: 72px; display: flex; flex-direction: column; justify-content: flex-end; }
  .s7 .st { color: var(--ink-2); text-align: center; }
  /* 8: قيم العمل */
  .s8 .hd { border-radius: 6px; font-size: 19px; font-weight: 700; letter-spacing: .6px; display: grid; place-items: center; }
  .s8 .card { border-radius: 14px; }
  .s8 ul { position: absolute; top: 18px; inset-inline-start: 25px; margin: 0; padding: 0; list-style: none; }
  .s8 li { display: flex; align-items: center; gap: 9px; height: 36.3px; font-size: 17.5px; color: var(--ink-2); white-space: nowrap; }
  .s8 li .ic, .s10 li .ic { flex: none; width: 19px; height: 19px; color: #2A6BDB; }
  .s8 .bub { position: absolute; width: 83px; height: 83px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #FBFBFB, #DADADA); box-shadow: 0 3px 6px rgb(0 0 0 / .12); display: grid; place-items: center; color: #0E55C8; }
  .s8 .bub .ic { width: 46px; height: 46px; }
  .s8 .band { border-radius: 14px; }
  .s8 .bsq { position: absolute; top: 553px; inset-inline-start: 64px; width: 124px; height: 87px; border-start-start-radius: 14px; border-end-start-radius: 14px; display: grid; place-items: center; }
  .s8 .bsq .ic { width: 52px; height: 52px; }
  .s8 .vl { position: absolute; top: 571px; inset-inline-start: 425px; width: 1px; height: 53px; background: #BFBFBF; }
  .s8 .bi { position: absolute; color: #0E55C8; }
  .s8 .chv { position: absolute; top: 582px; width: 14px; height: 30px; color: var(--navy); }
  /* 9: نظرة مالية */
  .s9 .kc { border-radius: 14px; }
  .s9 .kc .ic { position: absolute; top: 46px; inset-inline-start: 30px; width: 50px; height: 50px; }
  .s9 .kc .t { color: #fff; white-space: nowrap; }
  .s9 .kc .v { font-weight: 700; }
  .s9 .kc .dl i { display: inline-block; width: 0; height: 0; border-inline: 9px solid transparent; border-bottom: 15px solid #8FB8F5; margin-inline-end: 7px; vertical-align: -1px; }
  .s9 .card { border-radius: 14px; }
  .s9 .ch { color: var(--ink); font-weight: 700; white-space: nowrap; }
  .s9 .hl { position: absolute; top: 334px; width: 528px; height: 1px; background: #D5D7DA; }
  .s9 svg.cht { position: absolute; top: 350px; width: 567px; height: 230px; overflow: visible; }
  .s9 .lg { position: absolute; top: 596px; display: flex; gap: 40px; font-size: 17.5px; color: var(--ink-2); }
  .s9 .lg span { display: flex; align-items: center; gap: 11px; }
  .s9 .lg i { width: 19px; height: 19px; border-radius: 50%; display: inline-block; }
  /* 10: الجدول الزمني */
  .s10 .ph { position: absolute; top: 181px; height: 79px; }
  .s10 .ph svg { position: absolute; inset: 0; width: 100%; height: 100%; }
  .s10 .ph .ib { top: 11px; inset-inline-start: 14px; width: 56px; height: 56px; }
  .s10 .ph .ib .ic { width: 28px; height: 28px; }
  .s10 .ph p { position: absolute; inset-inline-start: 88px; top: 0; height: 79px; margin: 0; display: flex; flex-direction: column; justify-content: center; font-size: 17px; line-height: 22px; color: var(--ink); }
  .s10 .ph p b { font-weight: 700; }
  .s10 .mo { color: var(--ink); }
  .s10 .card { border-radius: 22px; }
  .s10 .card .t { color: var(--ink); }
  .s10 .card .hr { position: absolute; top: 95px; inset-inline-start: 29px; width: 223px; height: 1px; background: #BFBFBF; }
  .s10 ul { position: absolute; top: 109px; inset-inline-start: 29px; margin: 0; padding: 0; list-style: none; }
  .s10 li { display: flex; align-items: center; gap: 9px; height: 36.2px; font-size: 17.5px; color: var(--ink-2); white-space: nowrap; }
  /* 11: المخاطر */
  .s11 .th { border-radius: 10px; }
  .s11 .th span { position: absolute; top: 0; height: 70px; display: grid; place-items: center; text-align: center; font-size: 17.5px; line-height: 23px; font-weight: 700; color: #fff; }
  .s11 .th i { font-style: normal; }
  .s11 .tv { position: absolute; top: 10px; width: 1px; height: 52px; background: rgb(255 255 255 / .55); }
  .s11 .row { position: absolute; inset-inline-start: 64px; width: 1033px; height: 71px; border-radius: 6px; background: #fff; }
  .s11 .row.g { background: var(--card); }
  .s11 .row .rv { position: absolute; top: 10px; width: 1px; height: 51px; background: #D9D9D9; }
  .s11 .row .k { position: absolute; top: 0; inset-inline-start: 24px; width: 220px; height: 71px; display: flex; align-items: center; font-size: 17.5px; line-height: 23px; color: var(--ink); }
  .s11 .row .m { position: absolute; top: 0; inset-inline-start: 798px; width: 200px; height: 71px; display: grid; place-items: center; text-align: center; font-size: 14.5px; line-height: 21px; color: var(--ink-2); }
  .s11 .dot { position: absolute; width: 29px; height: 29px; border-radius: 50%; }
  .s11 .lo { background: #09A3A5; } .s11 .me { background: #FFC100; } .s11 .hi { background: #FE0000; }
  .s11 .sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
  .s11 .lgb { position: absolute; inset-inline-start: 1110px; width: 106px; border-radius: 10px; background: #fff; }
  .s11 .lgb.g { background: var(--card); }
  .s11 .lgb .dot { top: 38px; inset-inline-start: 38px; }
  .s11 .lgb p { position: absolute; top: 76px; inset-inline-start: 0; width: 106px; margin: 0; text-align: center; font-size: 19px; color: var(--ink); }
  /* 12: الملخص */
  .s12 .card { border-radius: 14px; }
  .s12 .ib .ic { width: 34px; height: 34px; }
  .s12 h2 { color: var(--ink); font-weight: 700; }
  .s12 .hr { position: absolute; top: 282px; width: 304px; height: 1px; background: #C8C8C8; }
  .s12 .ri { position: absolute; width: 40px; height: 40px; color: #3366BB; }
  .s12 .rt { color: var(--ink); }
  .s12 .cta { color: var(--blue); font-weight: 700; white-space: nowrap; }"""


def para(x, cy, w, tok, F=17.5, L=25):
    return T('p', 'body', x, cy, F, L, tok, w)


# ---------- الشرائح ----------
def s1():
    return (BG + '<img class="cov mir" src="%scover-chart.jpg" alt="§ALT_COV§">' % A
            + T('h1', 'ttl', 92, 157, 74, 89, 'COV_T', 560)
            + T('p', 'sub', 93, 348, 27, 34, 'COV_S'))


AG = ['KICK1', 'KICK1B', 'KICK2', 'KICK3', 'KICK4', 'KICK5', 'KICK6', 'KICK7', 'KICK8', 'KICK9']


def s2():
    s = head('KICK0', 'TTL2') + para(64, 231, 520, 'PARA1') + para(64, 329, 520, 'PARA2')
    for i in range(10):
        s += '<div class="ag" style="top:%dpx"><span>§%s§</span><b>%02d</b></div>' % (65 + round(i * 58.1), AG[i], i + 1)
    return s + FOOT


def s3():
    return (head('KICK1', 'TTL3')
            + '<img class="photo mir" src="%sbuilding.jpg" alt="§ALT_BLD§">' % A
            + para(64, 218, 520, 'PARA1') + para(64, 317, 520, 'PARA2')
            + B(540, 422, 538, 198, 'gr pc', '', ic('biz')
                + T('h2', '', 183, 65, 25, 32, 'PH') + T('p', '', 183, 108, 17.5, 25, 'CARD3', 322))
            + FOOT)


def vm(x, icon, h, p1, p2):
    return B(x, 58, 325, 426, 'card', '', '<div class="sq">%s</div>' % ic(icon)
             + T('h2', '', 35, 159, 25, 32, h) + para(35, 203, 243, p1) + para(35, 302, 243, p2))


def s4():
    band = (T('p', 'cv', 33, 40, 28, 39, 'CORE', 120)
            + T('p', '', 159, 33, 17.5, 25, 'CORE_T', 185)
            + ic('growth').replace('class="ic"', 'class="ic" style="top:28px;inset-inline-start:366px;width:60px;height:60px"')
            + T('p', 'kv', 449, 38, 33, 40, 'K1') + T('p', '', 449, 69, 15, 18, 'KT', 150)
            + '<div class="vl" style="inset-inline-start:606px"></div>'
            + ic('down').replace('class="ic"', 'class="ic" style="top:30px;inset-inline-start:632px;width:52px;height:52px"')
            + T('p', 'kv', 714, 38, 33, 40, 'K2') + T('p', '', 714, 69, 15, 18, 'KT', 150)
            + '<div class="vl" style="inset-inline-start:876px"></div>'
            + ic('people').replace('class="ic"', 'class="ic" style="top:28px;inset-inline-start:897px;width:68px;height:60px"')
            + T('p', 'kv', 981, 38, 33, 40, 'K3') + T('p', '', 981, 69, 15, 18, 'KT', 150))
    return (head('KICK1B', 'TTL4')
            + para(64, 218, 385, 'PARA1') + para(64, 342, 385, 'PARA2')
            + vm(527, 'eye', 'VIS', 'VM1', 'VM2') + vm(891, 'target', 'MIS', 'VM1', 'VM2')
            + B(64, 515, 1152, 116, 'gr band', '', band) + FOOT)


def tl(y0):
    s = '<div class="ln" style="top:%dpx;inset-inline-start:322px;width:835px"></div>' % (y0 + 74)
    s += '<div class="de" style="top:%dpx;inset-inline-start:1153px"></div>' % (y0 + 71)
    for i, x in enumerate((314, 541, 768, 994)):
        s += '<div class="dt" style="top:%dpx;inset-inline-start:%dpx"></div>' % (y0 + 65, x - 2)
        s += T('p', 'num', x, y0 + 43, 27, 34, 'N%d' % (i + 1))
        s += T('p', 'ph', x, y0 + 108, 19, 26, 'PH')
        s += T('p', 'tx', x, y0 + 137, 17.5, 25, 'INS0', 175)
    return s


def s5():
    return (head('KICK2', 'TTL5') + para(685, 75, 505, 'PARA5')
            + '<div class="pn" style="top:193px;inset-inline-start:258px;width:958px;height:203px"></div>'
            + '<div class="pn" style="top:413px;inset-inline-start:258px;width:958px;height:203px"></div>'
            + B(64, 193, 209, 203, 'gr lb', '', ic('climb').replace('class="ic"', 'class="ic" style="top:36px;inset-inline-start:61px;width:86px;height:62px"') + '<p style="top:132px">§CHAL§</p>')
            + B(64, 413, 209, 203, 'gr lb', '', ic('door').replace('class="ic"', 'class="ic" style="top:38px;inset-inline-start:67px;width:76px;height:78px"') + '<p style="top:132px">§OPP§</p>')
            + tl(193) + tl(414) + FOOT)


def s6():
    lbls = ''
    for (lx, ly, vx, vy1, vy2, px, py) in ((202, 240, 192, 240, 371, 180, 370), (512, 312, 502, 312, 389, 490, 388),
                                            (96, 544, 284, 478, 576, 272, 451), (402, 532, 392, 465, 565, 380, 438)):
        lbls += '<div class="vl" style="left:%dpx;top:%dpx;height:%dpx"></div>' % (vx - 50, vy1 - 215, vy2 - vy1)
        lbls += '<div class="pin" style="left:%dpx;top:%dpx"></div>' % (px - 50, py - 215)
    for (lx, ly) in ((202, 240), (512, 312), (96, 544), (402, 532)):
        lbls += '<p class="t lbl" style="left:%dpx;top:%dpx">§PH§</p>' % (lx - 50, ly - 215)
    items = ''
    for (cx, cy, icn) in ((795, 178, 'globe'), (1021, 178, 'mind'), (795, 282, 'team'), (1021, 282, 'bars')):
        items += '<div class="ib" style="top:%dpx;inset-inline-start:%dpx;width:57px;height:57px">%s</div>' % (cy - 28, cx - 28, ic(icn))
        items += '<div class="it">' + T('h3', '', cx + 44, cy - 24, 15, 20, 'PH') + T('p', '', cx + 44, cy + 1, 15, 19, 'INS0', 140) + '</div>'
    kd = ''
    for i, (icn, tok) in enumerate((('pie', 'SMP'), ('diamond', 'INS'), ('cal', 'SMP'), ('heart', 'PHD'))):
        kd += '<div class="kd%s" style="top:%dpx"><i>%s</i><span>§%s§</span></div>' % (' l' if i == 3 else '', 428 + i * 51, ic(icn), tok)
    return (BG + RULE + T('h1', 'ttl', 64, 76, 57, 70, 'KICK3')
            + T('h2', 'sh', 64, 155, 21.5, 28, 'TGT') + '<div class="hr"></div>'
            + '<div class="map"><div class="mi"><img src="%sworld-map.png" alt="§ALT_MAP§">%s</div></div>' % (A, lbls)
            + T('h2', 'sh2', 746, 90, 22.5, 30, 'TRD') + B(746, 117, 468, 231, 'card') + items
            + T('h2', 'sh2', 746, 387, 22.5, 30, 'KDP') + B(746, 414, 468, 231, 'card') + kd
            + FOOT)


def arcsvg():
    # قوس رمادي أسفل الدائرة ونقطة في منتصفه
    return ('<svg class="arc" viewBox="0 0 192 210" aria-hidden="true"><path d="M2,96 A94,94 0 0 0 190,96" fill="none" stroke="#C9C9C9" stroke-width="2.5"/>'
            '<circle cx="96" cy="189" r="10" fill="#D9D9D9"/></svg>')


CHEV = ('<svg class="chev mir" viewBox="0 0 42 90" aria-hidden="true"><path d="M0,0 L42,45 L0,90 L14,45 Z" fill="url(#chg)"/></svg>')


def s7():
    s = head('KICK4', 'TTL7')
    icons = ('search', 'gears', 'layers', 'tgt', 'barup')
    toks = ('AS', 'DF', 'DS', 'EX', 'MO')
    for i in range(5):
        cx = 177 + round(i * 231.75)
        s += '<div class="stp" style="inset-inline-start:%dpx">%s<div class="ib">%s</div></div>' % (cx - 96, arcsvg(), ic(icons[i]))
        if i < 4:
            s += CHEV.replace('class="chev mir"', 'class="chev mir" style="inset-inline-start:%dpx"' % (cx + 98))
        s += T('h2', '', cx - 110, 443, 23.5, 36, toks[i], 220)
        s += T('p', 'st', cx - 105, 523, 17.5, 25, 'ST7', 210)
    return s + FOOT


def col8(x, n, bub):
    lis = ''.join('<li>%s<span>§%s§</span></li>' % (ic('check'), t) for t in ('SMP', 'INS', 'SMP', 'PHD', 'SMP'))
    return (B(x, 181, 343, 47, 'gr hd', '', '§V%d§' % n)
            + B(x, 240, 343, 263, 'card', '', '<ul>%s</ul>' % lis)
            + '<div class="bub" style="top:459px;inset-inline-start:%dpx">%s</div>' % (x + 130, ic(bub)))


def s8():
    chv = '<svg class="chv mir" style="inset-inline-start:%dpx" viewBox="0 0 14 30" aria-hidden="true"><path d="M2,2 L12,15 L2,28" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>'
    return (head('KICK5', 'TTL8') + col8(64, 1, 'bulb') + col8(468, 2, 'truck') + col8(873, 3, 'cash')
            + B(64, 553, 1152, 87, 'card band') + '<div class="gr bsq">%s</div>' % ic('growth')
            + T('p', 'body', 214, 586, 17.5, 20, 'MODEL', 200) + '<div class="vl"></div>'
            + ic('team').replace('class="ic"', 'class="ic bi" style="top:576px;inset-inline-start:454px;width:42px;height:42px"')
            + T('p', 'body', 517, 576, 17, 20, 'CVC', 150)
            + chv % 685
            + ic('truck').replace('class="ic"', 'class="ic bi" style="top:577px;inset-inline-start:727px;width:42px;height:42px"')
            + T('p', 'body', 788, 576, 17, 20, 'CVC', 150)
            + chv % 957
            + ic('coinsf').replace('class="ic"', 'class="ic bi" style="top:576px;inset-inline-start:998px;width:42px;height:42px"')
            + T('p', 'body', 1057, 576, 17, 20, 'CVC', 150)
            + FOOT)


def kc(x, lab, val, dl):
    return B(x, 133, 277, 140, 'gr kc', '', ic('growth')
             + T('p', '', 108, 32, 17.5, 24, lab) + T('p', 'v', 108, 70, 33, 40, val)
             + '<p class="t dl" style="top:96px;inset-inline-start:108px;font-size:17.5px;line-height:24px"><i></i>§%s§</p>' % dl)


def s9():
    return (BG + RULE + T('h1', 'ttl', 64, 88, 57, 70, 'KICK6')
            + kc(64, 'REV', 'KV1', 'DL1') + kc(355, 'GM', 'KV2', 'DL2') + kc(647, 'NP', 'KV3', 'DL1') + kc(938, 'REV', 'KV1', 'DL1')
            + B(64, 288, 567, 355, 'card') + B(647, 288, 567, 355, 'card')
            + T('h2', 'ch', 85, 313, 19.5, 26, 'CH1') + '<div class="hl" style="inset-inline-start:85px"></div>'
            + T('h2', 'ch', 668, 313, 19.5, 26, 'CH2') + '<div class="hl" style="inset-inline-start:668px"></div>'
            + '<svg class="cht" id="cht1" style="inset-inline-start:64px" viewBox="0 0 567 230" aria-hidden="true"></svg>'
            + '<svg class="cht" id="cht2" style="inset-inline-start:647px" viewBox="0 0 567 230" aria-hidden="true"></svg>'
            + '<div class="lg" style="inset-inline-start:86px"><span><i style="background:#0A53C6"></i>§LG1§</span><span><i style="background:#8DB4F2"></i>§LG2§</span></div>'
            + '<div class="lg" style="inset-inline-start:667px"><span><i style="background:#0A4FC0"></i>§LG3§</span><span><i style="background:#8DB4F2"></i>§LG4§</span></div>'
            + FOOT)


def phase(x, w, kind, n, icn, lines):
    # شكل السهم: first = بداية مستديرة، mid = بشق، last = نهاية مستديرة
    W, H = w, 79
    if kind == 'first':
        d = 'M12,0 H%d L%d,39.5 L%d,79 H12 A12,12 0 0 1 0,67 V12 A12,12 0 0 1 12,0 Z' % (W - 22, W, W - 22)
    elif kind == 'last':
        d = 'M0,0 H%d A12,12 0 0 1 %d,12 V67 A12,12 0 0 1 %d,79 H0 L22,39.5 Z' % (W - 12, W, W - 12)
    else:
        d = 'M0,0 H%d L%d,39.5 L%d,79 H0 L22,39.5 Z' % (W - 22, W, W - 22)
    pad = 14 if kind == 'first' else 26
    return ('<div class="ph" style="inset-inline-start:%dpx;width:%dpx"><svg class="mir" viewBox="0 0 %d 79" preserveAspectRatio="none" aria-hidden="true"><path d="%s" fill="#F2F2F2"/></svg>'
            '<div class="ib" style="inset-inline-start:%dpx">%s</div><p style="inset-inline-start:%dpx"><span>§PHASE§ %d</span>%s</p></div>'
            % (x, w, W, d, pad, ic(icn), pad + 74, n, lines))


def s10():
    s = head('KICK7', 'TTL10')
    s += phase(64, 300, 'first', 1, 'bulb', '<b>§P1§</b>')
    s += phase(357, 300, 'mid', 2, 'gears', '<b>§P2§</b>')
    s += phase(650, 298, 'mid', 3, 'chartup', '<b>§P3§</b>')
    s += phase(942, 274, 'last', 4, 'rocket', '<b>§P4§</b>')
    for i, (mx, cx) in enumerate(((68, 64), (354, 355), (644, 645), (935, 935))):
        s += T('p', 'mo', mx, 283, 17.5, 24, 'MO%d' % (i + 1))
        lis = ''.join('<li>%s<span>§%s§</span></li>' % (ic('check'), t) for t in ('SMP', 'PHD', 'SMP', 'PHD', 'SMP'))
        s += B(cx, 310, 280, 327, 'card', '', T('p', '', 29, 38, 17.5, 20, 'CARD10', 240) + '<div class="hr"></div><ul>%s</ul>' % lis)
    return s + FOOT


RISK = [('lo', 'me', 'lo'), ('lo', 'me', 'hi'), ('lo', 'lo', 'lo'), ('me', 'hi', 'lo'), ('me', 'lo', 'hi')]
LV = {'lo': 'LOW', 'me': 'MED', 'hi': 'HIGH'}


def s11():
    s = head('KICK8', 'TTL11')
    cols = ((64, 317), (317, 480), (480, 665), (665, 829), (829, 1097))
    th = ''
    for i, (a, b) in enumerate(cols):
        th += '<span style="inset-inline-start:%dpx;width:%dpx"><i>§TH%d§</i></span>' % (a - 64, b - a, i + 1)
    for v in (317, 480, 665, 829):
        th += '<div class="tv" style="inset-inline-start:%dpx"></div>' % (v - 64)
    s += B(64, 175, 1033, 70, 'gr th', '', th)
    for r in range(5):
        y = 252 + r * 77
        inner = '<div class="k">§RK%d§</div>' % (r + 1)
        for v in (317, 480, 665, 829):
            inner += '<div class="rv" style="inset-inline-start:%dpx"></div>' % (v - 64)
        for c, cx in enumerate((397, 571, 745)):
            lv = RISK[r][c]
            inner += '<span class="dot %s" style="top:21px;inset-inline-start:%dpx" title="§%s§"><span class="sr">§%s§</span></span>' % (lv, cx - 64 - 14, LV[lv], LV[lv])
        inner += '<div class="m">§MIT§</div>'
        s += '<div class="row%s" style="top:%dpx">%s</div>' % (' g' if r % 2 else '', y, inner)
    for i, (y, h, lv) in enumerate(((175, 143, 'lo'), (331, 143, 'me'), (487, 144, 'hi'))):
        s += '<div class="lgb%s" style="top:%dpx;height:%dpx"><span class="dot %s"></span><p>§%s§</p></div>' % (' g' if i == 1 else '', y, h, lv, LV[lv])
    return s + FOOT


def card12(x, icn, h, rows, two=False):
    s = B(x, 180, 352, 338, 'card')
    s += '<div class="ib" style="top:196px;inset-inline-start:%dpx;width:70px;height:70px">%s</div>' % (x + 23, ic(icn))
    s += T('h2', '', x + 112, 216 if two else 233, 23.5, 31, h, 230)
    s += '<div class="hr" style="inset-inline-start:%dpx"></div>' % (x + 24)
    for i, r in enumerate(rows):
        cy = 329 + i * 66
        s += ic(r).replace('class="ic"', 'class="ic ri" style="top:%dpx;inset-inline-start:%dpx"' % (cy - 20, x + 27))
        s += T('p', 'rt', x + 92, cy - 10, 17.5, 20, 'CARD10', 240)
    return s


def s12():
    return (BG + T('p', 'kick', 64, 70, 24.5, 32, 'KICK9') + T('h1', 'ttl', 64, 129, 57, 70, 'TTL12')
            + card12(64, 'doc', 'SUM', ('shield', 'shield', 'shield'))
            + card12(468, 'mega', 'CTA', ('people', 'chat', 'board'))
            + card12(864, 'inbox', 'REC', ('bank', 'coins', 'person'), True)
            + B(64, 540, 1151, 100, 'card')
            + '<div class="ib" style="top:555px;inset-inline-start:87px;width:70px;height:70px">%s</div>' % ic('rocket')
            + T('p', 'cta', 179, 579, 19, 25, 'MOVE') + T('p', 'rt', 179, 608, 17.5, 24, 'INS')
            + '<div class="ib" style="top:555px;inset-inline-start:588px;width:70px;height:70px">%s</div>' % ic('cal')
            + T('p', 'cta', 673, 591, 19.5, 26, 'NXT')
            + FOOT)


GLOBAL_DEFS = ('<defs><linearGradient id="chg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E9F1FD" stop-opacity=".2"/>'
               '<stop offset="1" stop-color="#9DBFF5"/></linearGradient></defs>')

SLIDES = [s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8(), s9(), s10(), s11(), s12()]

EN = {
    'FT1': 'Creative Business', 'FT2': 'Presentation Template',
    'ALT_COV': 'Rising 3D bar chart with arrow', 'ALT_BLD': 'Modern glass building', 'ALT_MAP': 'World map',
    'COV_T': 'Business<br>Presentation', 'COV_S': 'Presentation Template',
    'KICK0': 'Agenda', 'TTL2': 'Our Content',
    'KICK1': 'Executive Summary', 'KICK1B': 'Company Overview', 'KICK2': 'Problem Statement', 'KICK3': 'Market Analysis',
    'KICK4': 'Solution &amp; Strategy', 'KICK5': 'Business Model', 'KICK6': 'Financial Overview', 'KICK7': 'Implementation Plan',
    'KICK8': 'Risks &amp; Mitigation', 'KICK9': 'Next Steps',
    'PARA1': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
    'PARA2': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
    'TTL3': 'About Us', 'PH': 'Placeholder', 'CARD3': 'This is a sample text. Insert your desired text here. This is a sample text.',
    'TTL4': 'Introduction', 'VIS': 'Our Vision', 'MIS': 'Our Mission',
    'VM1': 'This is a sample text. Insert your desired text here. This is a sample text.',
    'VM2': 'This is a sample text. Insert your desired text here.',
    'CORE': 'Core Values', 'CORE_T': 'This is a sample text. Insert your desired text here.',
    'K1': '45%', 'K2': '$10.5B', 'K3': '300K+', 'KT': 'Insert your desired text here.',
    'TTL5': 'Business Challenge',
    'PARA5': ' '.join(['This is a sample text. Insert your desired text here.'] * 4 + ['This is a sample text.']),
    'CHAL': 'Challengers', 'OPP': 'Opportunity', 'N1': '01', 'N2': '02', 'N3': '03', 'N4': '04',
    'INS0': 'Insert your desired text here',
    'TGT': 'Our Targeted Market', 'TRD': 'Industry Trends', 'KDP': 'Key Data Points',
    'SMP': 'This is a sample text.', 'INS': 'Insert your desired text here.', 'PHD': 'Placeholder.',
    'TTL7': 'Proposed Approach', 'AS': 'Assess', 'DF': 'Define', 'DS': 'Design', 'EX': 'Execute', 'MO': 'Measure &amp; Optimize',
    'ST7': 'This is a sample text. Insert your desired text here.',
    'TTL8': 'Business Values', 'V1': '1. CREATE VALUE', 'V2': '2. DELIVER VALUE', 'V3': '3. MONETIZE VALUE',
    'MODEL': 'Our model is built for sustainable growth.', 'CVC': 'Create value customers care about',
    'REV': 'Revenue (FY27)', 'GM': 'Gross Margin', 'NP': 'NET PROFIT (FY27)',
    'KV1': '$24.8M', 'KV2': '42%', 'KV3': '$3.4M', 'DL1': '18% vs FY26', 'DL2': '5pp vs FY26',
    'CH1': 'Revenue Projection (USD Million)', 'CH2': 'Profitability Trend (USD Million)',
    'LG1': 'Revenue', 'LG2': 'Projected', 'LG3': 'Gross Profit', 'LG4': 'Net Profit',
    'TTL10': 'Timeline', 'PHASE': 'PHASE', 'P1': 'FOUNDATION', 'P2': 'DESIGN &amp; PLAN', 'P3': 'EXECUTE', 'P4': 'LAUNCH &amp;<br>OPTIMIZE',
    'MO1': 'Month 1-2', 'MO2': 'Month 3-4', 'MO3': 'Month 5-8', 'MO4': 'Month 9-12',
    'CARD10': 'This is a sample text. Insert your desired text here.',
    'TTL11': 'Potential Risks', 'TH1': 'Key Risks', 'TH2': 'Operational<br>Disruptions', 'TH3': 'Impact on<br>Timeline / Cost',
    'TH4': 'Probability', 'TH5': 'Mitigation Plan',
    'RK1': 'Financial Cash Flow', 'RK2': 'Resource Planning', 'RK3': 'Talent Retention', 'RK4': 'Technology and Infrastructure', 'RK5': 'Business Agility',
    'MIT': 'This is a sample text. Insert your desired text here.', 'LOW': 'Low', 'MED': 'Medium', 'HIGH': 'High',
    'TTL12': 'Summary', 'SUM': 'Summary', 'CTA': 'Call To Action', 'REC': 'Recommended Decisions',
    'MOVE': 'Let\'s move forward-together', 'NXT': 'Next Step: Approve Phase 1 to begin execution.',
}
SS = 'هذا نص توضيحي.'
IN = 'أضف النص المطلوب هنا.'
AR = {
    'FT1': 'الأعمال الإبداعية', 'FT2': 'قالب عرض تقديمي',
    'ALT_COV': 'رسم أعمدة ثلاثي الأبعاد صاعد بسهم', 'ALT_BLD': 'مبنى زجاجي حديث', 'ALT_MAP': 'خريطة العالم',
    'COV_T': 'عرض تقديمي<br>للأعمال', 'COV_S': 'قالب عرض تقديمي',
    'KICK0': 'جدول الأعمال', 'TTL2': 'المحتويات',
    'KICK1': 'الملخص التنفيذي', 'KICK1B': 'نظرة عامة على الشركة', 'KICK2': 'بيان المشكلة', 'KICK3': 'تحليل السوق',
    'KICK4': 'الحل والاستراتيجية', 'KICK5': 'نموذج العمل', 'KICK6': 'نظرة مالية', 'KICK7': 'خطة التنفيذ',
    'KICK8': 'المخاطر والتخفيف', 'KICK9': 'الخطوات التالية',
    'PARA1': ' '.join([SS, IN] * 3), 'PARA2': ' '.join([SS, IN] * 2),
    'TTL3': 'من نحن', 'PH': 'عنوان نائب', 'CARD3': ' '.join([SS, IN, SS]),
    'TTL4': 'المقدمة', 'VIS': 'رؤيتنا', 'MIS': 'رسالتنا',
    'VM1': ' '.join([SS, IN, SS]), 'VM2': ' '.join([SS, IN]),
    'CORE': 'القيم الجوهرية', 'CORE_T': ' '.join([SS, IN]),
    'K1': '<bdi dir="ltr">45%</bdi>', 'K2': '<bdi dir="ltr">$10.5B</bdi>', 'K3': '<bdi dir="ltr">300K+</bdi>', 'KT': IN,
    'TTL5': 'تحديات العمل',
    'PARA5': ' '.join([SS, IN] * 4 + [SS]),
    'CHAL': 'المنافسون', 'OPP': 'الفرصة', 'N1': '01', 'N2': '02', 'N3': '03', 'N4': '04',
    'INS0': 'أضف النص المطلوب هنا',
    'TGT': 'سوقنا المستهدفة', 'TRD': 'اتجاهات القطاع', 'KDP': 'نقاط البيانات الرئيسية',
    'SMP': SS, 'INS': IN, 'PHD': 'عنوان نائب.',
    'TTL7': 'النهج المقترح', 'AS': 'التقييم', 'DF': 'التحديد', 'DS': 'التصميم', 'EX': 'التنفيذ', 'MO': 'القياس والتحسين',
    'ST7': ' '.join([SS, IN]),
    'TTL8': 'قيم العمل', 'V1': '1. صناعة القيمة', 'V2': '2. تقديم القيمة', 'V3': '3. تحقيق العائد من القيمة',
    'MODEL': 'نموذجنا مبني على النمو المستدام.', 'CVC': 'صناعة قيمة يهتم بها العملاء',
    'REV': 'الإيرادات (FY27)', 'GM': 'هامش الربح الإجمالي', 'NP': 'صافي الربح (FY27)',
    'KV1': '<bdi dir="ltr">$24.8M</bdi>', 'KV2': '<bdi dir="ltr">42%</bdi>', 'KV3': '<bdi dir="ltr">$3.4M</bdi>',
    'DL1': '<bdi dir="ltr">18%</bdi> مقارنة بـ FY26', 'DL2': '<bdi dir="ltr">5</bdi> نقاط مئوية مقارنة بـ FY26',
    'CH1': 'توقعات الإيرادات (مليون دولار)', 'CH2': 'اتجاه الربحية (مليون دولار)',
    'LG1': 'الإيرادات', 'LG2': 'المتوقعة', 'LG3': 'إجمالي الربح', 'LG4': 'صافي الربح',
    'TTL10': 'الجدول الزمني', 'PHASE': 'المرحلة', 'P1': 'التأسيس', 'P2': 'التصميم والتخطيط', 'P3': 'التنفيذ', 'P4': 'الإطلاق<br>والتحسين',
    'MO1': 'الشهر <bdi dir="ltr">1-2</bdi>', 'MO2': 'الشهر <bdi dir="ltr">3-4</bdi>', 'MO3': 'الشهر <bdi dir="ltr">5-8</bdi>', 'MO4': 'الشهر <bdi dir="ltr">9-12</bdi>',
    'CARD10': ' '.join([SS, IN]),
    'TTL11': 'المخاطر المحتملة', 'TH1': 'المخاطر الرئيسية', 'TH2': 'تعطّل<br>العمليات', 'TH3': 'الأثر على<br>الجدول / التكلفة',
    'TH4': 'الاحتمالية', 'TH5': 'خطة التخفيف',
    'RK1': 'التدفق النقدي', 'RK2': 'تخطيط الموارد', 'RK3': 'الاحتفاظ بالكفاءات', 'RK4': 'التقنية والبنية التحتية', 'RK5': 'مرونة الأعمال',
    'MIT': ' '.join([SS, IN]), 'LOW': 'منخفض', 'MED': 'متوسط', 'HIGH': 'مرتفع',
    'TTL12': 'الملخص', 'SUM': 'الملخص', 'CTA': 'دعوة إلى العمل', 'REC': 'القرارات الموصى بها',
    'MOVE': 'لنمضِ قُدمًا معًا', 'NXT': 'الخطوة التالية: اعتماد المرحلة 1 لبدء التنفيذ.',
}
STR = {'ar': AR, 'en': EN}

JSON_BLOCKS = {
    'chart-data': {
        'en': {'max': 50, 'step': 10, 'labels': ['FY22', 'FY23', 'FY24', 'FY25', 'FY26', 'FY27', 'FY28', 'FY29'],
               'values': [10, 15, 20, 22, 26, 35, 40, 46], 'projected': [False, False, False, False, False, True, True, True],
               'colors': {'actual': '#0A53C6', 'projected': '#C5D9FA'}},
        'ar': {'max': 50, 'step': 10, 'labels': ['FY22', 'FY23', 'FY24', 'FY25', 'FY26', 'FY27', 'FY28', 'FY29'],
               'values': [10, 15, 20, 22, 26, 35, 40, 46], 'projected': [False, False, False, False, False, True, True, True],
               'colors': {'actual': '#0A53C6', 'projected': '#C5D9FA'}},
    },
    'chart-data-2': {
        'en': {'max': 60, 'step': 10, 'labels': ['FY22', 'FY23', 'FY24', 'FY25', 'FY26', 'FY27', 'FY28'],
               'series': [{'name': 'Gross Profit', 'color': '#0A4FC0', 'values': [14, 26, 37, 42, 46, 48, 54]},
                          {'name': 'Net Profit', 'color': '#8DB4F2', 'values': [4, 9, 15, 16, 18, 19, 22]}]},
        'ar': {'max': 60, 'step': 10, 'labels': ['FY22', 'FY23', 'FY24', 'FY25', 'FY26', 'FY27', 'FY28'],
               'series': [{'name': 'إجمالي الربح', 'color': '#0A4FC0', 'values': [14, 26, 37, 42, 46, 48, 54]},
                          {'name': 'صافي الربح', 'color': '#8DB4F2', 'values': [4, 9, 15, 16, 18, 19, 22]}]},
    },
}

EXTRA_SCRIPT = """  // رسما الشريحة 9 من كتلتي chart-data وchart-data-2 (الفئة الأولى في جهة البداية)
  var NS = 'http://www.w3.org/2000/svg';
  function el(tag, at, txt) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); if (txt != null) e.textContent = txt; return e; }
  function axis(svg, max, step, y0, y1, xl, xa, xb) {
    for (var v = 0; v <= max; v += step) {
      var y = y0 - (y0 - y1) * v / max;
      svg.appendChild(el('text', { x: RTL ? 567 - xl : xl, y: y + 5, 'text-anchor': RTL ? 'start' : 'end', 'font-size': 14, fill: '#595959' }, v));
    }
    svg.appendChild(el('line', { x1: xa, x2: xb, y1: y0, y2: y0, stroke: '#D9D9D9', 'stroke-width': 1 }));
  }
  function px(x) { return RTL ? 567 - x : x; }
  try {
    var d1 = JSON.parse(document.getElementById('chart-data').textContent), s1 = document.getElementById('cht1');
    var Y0 = 190, Y1 = 19;
    axis(s1, d1.max, d1.step, Y0, Y1, 42, 56, 546);
    d1.values.forEach(function (v, i) {
      var cx = px(88 + i * 61.2), h = (Y0 - Y1) * v / d1.max;
      s1.appendChild(el('rect', { x: cx - 13, y: Y0 - h, width: 26, height: h, fill: d1.projected[i] ? d1.colors.projected : d1.colors.actual }));
      s1.appendChild(el('text', { x: cx, y: Y0 + 29, 'text-anchor': 'middle', 'font-size': 14, fill: '#595959' }, d1.labels[i]));
    });
    var d2 = JSON.parse(document.getElementById('chart-data-2').textContent), s2 = document.getElementById('cht2');
    axis(s2, d2.max, d2.step, Y0, Y1, 46, 58, 550);
    d2.series.forEach(function (s) {
      var pts = s.values.map(function (v, i) { return [px(97 + i * 69.7), Y0 - (Y0 - Y1) * v / d2.max]; });
      var d = 'M' + pts[0][0] + ',' + pts[0][1];
      for (var i = 1; i < pts.length; i++) {
        var p0 = pts[Math.max(0, i - 2)], p1 = pts[i - 1], p2 = pts[i], p3 = pts[Math.min(pts.length - 1, i + 1)];
        d += ' C' + (p1[0] + (p2[0] - p0[0]) / 6) + ',' + (p1[1] + (p2[1] - p0[1]) / 6) + ' ' + (p2[0] - (p3[0] - p1[0]) / 6) + ',' + (p2[1] - (p3[1] - p1[1]) / 6) + ' ' + p2[0] + ',' + p2[1];
      }
      s2.appendChild(el('path', { d: d, fill: 'none', stroke: s.color, 'stroke-width': 3 }));
      pts.forEach(function (p) { s2.appendChild(el('circle', { cx: p[0], cy: p[1], r: 3.6, fill: '#fff', stroke: s.color, 'stroke-width': 2 })); });
    });
    d2.labels.forEach(function (l, i) { s2.appendChild(el('text', { x: px(97 + i * 69.7), y: Y0 + 27, 'text-anchor': 'middle', 'font-size': 14, fill: '#595959' }, l)); });
  } catch (e) { }"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '💼',
    'name': 'عرض أعمال إبداعي', 'nameEn': 'Creative Business Presentation',
    'description': 'اثنتا عشرة شريحة: غلاف، محتويات، من نحن، المقدمة، التحديات، السوق، النهج، القيم، المالية، الجدول الزمني، المخاطر، الملخص',
    'descriptionEn': 'Twelve slides: cover, agenda, about, intro, challenges, market, approach, values, finance, timeline, risks, summary',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'المحتويات', 'titleEn': 'Our Content'},
        {'title': 'من نحن', 'titleEn': 'About Us'},
        {'title': 'المقدمة والقيم الجوهرية', 'titleEn': 'Introduction & Core Values', 'needsData': True},
        {'title': 'تحديات العمل', 'titleEn': 'Business Challenge'},
        {'title': 'تحليل السوق', 'titleEn': 'Market Analysis'},
        {'title': 'النهج المقترح', 'titleEn': 'Proposed Approach'},
        {'title': 'قيم العمل', 'titleEn': 'Business Values'},
        {'title': 'نظرة مالية (رسمان)', 'titleEn': 'Financial Overview (charts)', 'needsData': True},
        {'title': 'الجدول الزمني', 'titleEn': 'Timeline'},
        {'title': 'المخاطر المحتملة', 'titleEn': 'Potential Risks', 'needsData': True},
        {'title': 'الملخص', 'titleEn': 'Summary'},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور وغيّر النصوص والأرقام فقط؛ '
              'أرقام رسمي النظرة المالية في كتلتي JSON بالمعرّفين chart-data وchart-data-2، ومستويات المخاطر بالأصناف lo/me/hi على نقاط الجدول.'),
}
