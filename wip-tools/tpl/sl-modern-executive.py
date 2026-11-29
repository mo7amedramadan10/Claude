# -*- coding: utf-8 -*-
# نموذج «العرض التنفيذي الحديث»: 12 شريحة بخلفية بيضاء ودرجات الأزرق المخضرّ، صور فوتوغرافية مقصوصة من الأصل بأشكال
# (معيّنات مدوّرة، دوائر، مثلثات، مستطيلات مدوّرة)، أيقونات SVG مضمّنة، وأشكال زخرفية SVG تنعكس في النسخة العربية.
import math

KEY = 'sl-modern-executive'
TITLE = {'ar': 'العرض التنفيذي الحديث', 'en': 'Modern Executive'}
COMMENT = 'نموذج «العرض التنفيذي الحديث»: غلاف بصورة معيّنة ودائرة، ملخص تنفيذي، سياق الأعمال بأرقام، الأهداف، التحديات، الأولويات الاستراتيجية، الحل المقترح، البيانات والرؤى، جدول زمني، الأثر والفوائد، المخاطر، والقرار والخطوات التالية. الأشكال الزخرفية SVG تنعكس بـ scaleX(-1) في العربية، والصور غير المتماثلة القصّ تنعكس كذلك.'
VARS = ('--ink: #000000; --ink-2: #1E1E1E; --gray: #595959; --accent: #01838F; --teal: #01838F; --mid: #30A2AD; '
        '--light: #D2F0F2; --cyan: #ADF4FA; --dark: #014249; --line: #D9D9D9; --bg: #FFFFFF;')
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/' + KEY + '/assets/'


def rpath(pts, r, ox, oy):
    """مسار clip-path بزوايا مدوّرة لمضلّع (إحداثيات الإطار) نسبةً إلى صندوق العنصر (ox, oy)."""
    n = len(pts); out = []
    for i in range(n):
        p, a, b = pts[i], pts[i - 1], pts[(i + 1) % n]
        def toward(q):
            dx, dy = q[0] - p[0], q[1] - p[1]; d = math.hypot(dx, dy); k = min(r, d / 2) / d
            return (p[0] + dx * k - ox, p[1] + dy * k - oy)
        s, e = toward(a), toward(b)
        out.append(('M' if i == 0 else 'L') + '%.1f %.1f Q%.1f %.1f %.1f %.1f' % (s[0], s[1], p[0] - ox, p[1] - oy, e[0], e[1]))
    return "path('" + ' '.join(out) + " Z')"


def photo(name, x, y, w, h, alt, clip=None, cls=''):
    st = 'top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;' % (y, x, w, h)
    if clip: st += 'clip-path:%s;' % clip
    return '<img class="ph%s" src="%s%s.jpg" alt="§%s§" style="%s">' % (' ' + cls if cls else '', A, name, alt, st)


S = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
F = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">%s</svg>'
ICONS = {
    'logo': '<svg viewBox="0 0 72 80" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M22 6C34 3 52 8 64 13c6 2 8 6 7 13l-2 26c-1 8-4 12-11 15C45 73 30 78 18 79 9 80 4 77 3 68L1 32c0-12 5-18 13-22zM19 21c11-2 27 0 38 4 3 1 4 4 3 8l-2 23c0 4-2 6-6 7-10 2-22 5-30 6-4 0-6-2-6-6L15 29c0-5 1-7 4-8z"/><path d="M13.5 22.5 22 4.5M59.5 61 69 70.5" stroke="#fff" stroke-width="1.6"/></svg>',
    'idea': S % ('<circle cx="7" cy="11" r="2.4"/><path d="M4.6 10.4c.6-1.6 2.6-2.2 4.4-1.4"/><path d="M2 22v-3.6c0-1.9 1.6-3.3 3.6-3.3h2.8c1.3 0 2.3.6 3 1.5l1.4 1.9"/><path d="M5 22v-3.5"/>'
                 '<path d="M14.6 8.7a3.2 3.2 0 1 1 3.4 0c-.4.3-.6.8-.6 1.3v.9h-2.2V10c0-.5-.2-1-.6-1.3z"/><path d="M15.3 12.2h2M16.3 2v1M12.2 3.8l.7.7M20.4 3.8l-.7.7M11 7.6h1M20.6 7.6h1"/>'
                 '<circle cx="17.6" cy="18" r="1.5"/><path d="M17.6 14.6v1.3M17.6 20.1v1.3M14.2 18h1.3M19.7 18H21M15.2 15.6l.9.9M19.1 19.5l.9.9M15.2 20.4l.9-.9M19.1 16.5l.9-.9"/>'),
    'plane': S % '<path d="M21.5 2.8 2.6 11.6l6 2.2 1.6 6.2 3-4.2 4.7 3.4z"/><path d="M21.5 2.8 8.6 13.8M10.2 20l2.3-6"/>',
    'plane2': S % '<path d="M21.5 3 6.5 9.4l4.6 1.8 1.4 5.2 2.4-3.4 3.9 2.7z"/><path d="M21.5 3l-10.4 8.2M12.5 16.4l1.7-5.1M2.5 21l5-4M2.8 17.6l3-2.4M6.4 21.4l2.6-2.2"/>',
    'rocket': S % ('<path d="M14.8 4.6c2.2-1.6 4.3-1.9 5.6-1.8.1 1.3-.2 3.4-1.8 5.6l-6 6-3.8-3.8z"/><circle cx="15.8" cy="7.6" r="1.4"/>'
                   '<path d="M8.9 10.5 6 10.2l-2.4 2.4 3.6 1M13.1 14.7l.3 2.9-2.4 2.4-1-3.6M7.7 16.2c-1.6.4-2.6 1.8-3 3.6 1.8-.4 3.2-1.4 3.6-3"/>'),
    'shield': S % ('<circle cx="12" cy="4.4" r="1.5"/><path d="M8.6 7.6c1.2-.6 2.2-.9 3.4-.9s2.2.3 3.4.9v4.6c0 2.6-1.4 4.4-3.4 5.4-2-1-3.4-2.8-3.4-5.4z"/>'
                   '<path d="M10.9 17.2v4.6M13.1 17.2v4.6M6.2 7.5C4.5 9.2 4 12.4 5.6 15M17.8 7.5c1.7 1.7 2.2 4.9.6 7.5M3.4 6.2l1.2-.8M20.6 6.2l-1.2-.8"/>'),
    'transfer': S % ('<circle cx="8.2" cy="6.4" r="2.6"/><circle cx="16.6" cy="6.8" r="2.3"/><path d="M3.6 15.8c0-3 2-4.6 4.6-4.6 1.3 0 2.4.4 3.2 1.1M14 11.2c.8-.5 1.6-.7 2.6-.7 2.4 0 4 1.5 4 4.2v1.2"/>'
                     '<path d="M6.4 15.6c-.6-.4-1.5-.6-2.1-.3-.7.3-.6 1.2.1 1.5l1.4.5c.7.3.8 1.2.1 1.5-.6.3-1.5.1-2.1-.3M5.2 14.4v.9M5.2 18.9v.9M9.6 16.6h8.6l-1.8-1.6M9.6 18.4h8.6l-1.8 1.6"/>'),
    'buoy': S % '<circle cx="12" cy="12" r="8.6"/><circle cx="12" cy="12" r="4.2"/><path d="m5.9 5.9 3.1 3.1M15 15l3.1 3.1M18.1 5.9 15 9M9 15l-3.1 3.1"/>',
    'brand': S % ('<path d="M8.8 11.6V8.3c0-2 1.4-3.3 3.3-3.3h2.4c1.8 0 3 1.1 3 2.7 0 1.4-.8 2.2-2.1 2.6L8.8 12.4c-1.2.4-1.8 1.1-1.8 2.3"/>'
                  '<path d="M5 13.6V9.6c0-3.4 2.4-5.8 5.8-5.8"/><path d="M11.6 19.6v-5.4M14.8 19.6v-6.8M18 19.6v-8.4" stroke-width="2.2"/>'),
    'gear': S % ('<path d="M10.6 2.6h2.8l.4 2.4a7.2 7.2 0 0 1 1.9 1.1l2.3-.9 1.4 2.4-1.9 1.6a7.2 7.2 0 0 1 0 2.2l1.9 1.6-1.4 2.4-2.3-.9a7.2 7.2 0 0 1-1.9 1.1l-.4 2.4h-2.8l-.4-2.4a7.2 7.2 0 0 1-1.9-1.1l-2.3.9-1.4-2.4 1.9-1.6a7.2 7.2 0 0 1 0-2.2L4.6 7.6 6 5.2l2.3.9a7.2 7.2 0 0 1 1.9-1.1z" transform="translate(0 1)"/>'
                 '<circle cx="12" cy="12" r="3.3"/><circle cx="12" cy="12" r="1.6"/>'),
    'bulb': S % '<path d="M8.4 14.2a6 6 0 1 1 7.2 0c-.7.6-1.1 1.4-1.1 2.3v.7h-5v-.7c0-.9-.4-1.7-1.1-2.3z"/><path d="M9.6 19.2h4.8M10.2 21.2h3.6M9.2 9.2a3 3 0 0 1 2.8-2.6"/>',
    'bulbf': F % '<path d="M12 2.6a6.4 6.4 0 0 0-3.9 11.5c.8.6 1.2 1.4 1.2 2.4v.6h5.4v-.6c0-1 .4-1.8 1.2-2.4A6.4 6.4 0 0 0 12 2.6z"/><path d="M9.4 18.2h5.2v1.2H9.4zM10 20.2h4v1.4h-4z"/><path d="M11 9.4h2v7.4h-2z" fill="#fff" opacity=".9"/>',
    'search': S % '<circle cx="10.2" cy="10.2" r="6.4" stroke-width="2"/><path d="m15 15 5.2 5.2" stroke-width="3"/>',
    'bars': F % '<path d="M3 20.2h18v1.2H3zM4.2 13h2.6v6.6H4.2zM8.2 11.8h2.6v7.8H8.2zM12.2 12.6h2.6v7h-2.6zM16.2 10.2h2.6v9.4h-2.6z"/><path d="M5.5 10.8 9.5 9l4 1.4 4.2-3.4" fill="none" stroke="currentColor" stroke-width="1"/><circle cx="17.7" cy="7" r=".9"/><circle cx="5.5" cy="10.8" r=".8"/><circle cx="9.5" cy="9" r=".8"/><circle cx="13.5" cy="10.4" r=".8"/>',
    'target': S % '<circle cx="11.4" cy="12.6" r="8.4" stroke-width="2.2"/><circle cx="11.4" cy="12.6" r="4.8" stroke-width="2.2"/><circle cx="11.4" cy="12.6" r="1.4" fill="currentColor"/><path d="m11.4 12.6 8.4-8.4M17.2 3.6l-.3 3.4 3.4-.3M16.7 7.2l3.6-3.6" stroke-width="1.8"/>',
    'sign': F % '<path d="M10.6 2.4h2.8v2.4h-2.8zM10.6 12.2h2.8v9.4h-2.8z"/><path d="M4.4 5.4h12.8l4 3.3-4 3.3H4.4zm2 1.9v2.8h10.1l1.7-1.4-1.7-1.4z"/>',
    'shake': F % ('<path d="M9.8 6.6 14.4 3c.6-.4 1.4-.4 1.9.1l3.1 2.9-5.8 6.4c-.6.6-1.5.6-2.1 0l-.4-.4 2.7-3.1-1.2-1.1-3.4 3.4-2.2-2.1c-.5-.5-.5-1.3 0-1.8z"/>'
                  '<path d="M19.6 2.8 22 5.2l-1.6 1.6L18 4.4zM4.4 11.4l2.6 2.4 1.3-1.4 1 1-1.3 1.4 1 1 1.4-1.3 1 1-1.4 1.3 1 1 1.5-1.4.9.9-2.7 2.5c-.5.5-1.4.5-1.9 0l-6.3-6z"/>'
                  '<circle cx="5.2" cy="16.4" r=".9"/><circle cx="7" cy="18.2" r=".9"/><circle cx="3.6" cy="14.6" r=".9"/><path d="M1.6 12.4 3 11l.8.8-1.4 1.4z"/>'),
    'cross': S % '<circle cx="12" cy="12" r="7.4" stroke-width="2"/><path d="M12 1.6v5.2M12 17.2v5.2M1.6 12h5.2M17.2 12h5.2" stroke-width="2"/><path d="M8 9.4c.6-.9 1.4-1.4 2.4-1.7" stroke-width="1.2"/>',
    'board': F % '<path d="M2 3.4h20v1.8H2z"/><path d="M3.4 5.2h17.2v11.6H3.4zm2 2v7.6h13.2V7.2z"/><path d="M6.4 8.2h4.6v5.6H6.4zM12 8.6h5.4v1.2H12zM12 10.4h5.4v1.2H12zM12 12.2h5.4v1.2H12z"/><path d="M11 16.6h2v2.2h-2zM10.8 18.2l-4.6 3.6-1-1.2 4.4-3.4zM13.2 18.2l4.6 3.6 1-1.2-4.4-3.4z"/>',
    'piggy': S % ('<circle cx="11.6" cy="5.6" r="3.2"/><path d="M12.6 4.4c-.4-.4-1-.5-1.5-.3-.6.3-.5 1 .1 1.2l.9.3c.6.2.7 1 .1 1.2-.5.2-1.1.1-1.5-.3M11.6 3.2v.5M11.6 7.5V8"/>'
                  '<path d="M15.6 7.4c.4-.6 1.2-1 2-.9 1.8.2 3.4 1.6 3.6 3.4.2 1.2-.3 2.3-1.1 3"/><path d="M2.4 13.8h3.2v7.6H2.4z"/><path d="M5.6 14.6h3.4c.8 0 1.6.4 2 1h2.6c.8 0 1.2.8.8 1.4"/>'
                  '<path d="M5.6 19.8l3.6.8c.8.2 1.6.1 2.3-.3l7.6-4.6c.7-.4.8-1.4.1-1.8-.5-.3-1.1-.3-1.6 0l-4 2.3"/>'),
    'handcoin': S % ('<path d="M2.6 9.6c1.6-1.6 3.6-2.6 6-2.6h6c1 0 1.6.8 1.2 1.6-.3.5-.8.8-1.4.8h-3.2"/><path d="M8.4 7.6c-.6 1-1.4 1.8-3.2 2.4h0M2.6 12.6c1.6.4 3.2.4 4.8 0l2.4-.6"/>'
                     '<circle cx="15.4" cy="14.8" r="4.6"/><circle cx="15.4" cy="14.8" r="3.2"/><path d="M16.4 13.4c-.3-.4-.8-.5-1.3-.3-.6.3-.5 1 .1 1.2l.8.3c.6.2.7 1 .1 1.2-.5.2-1 .1-1.4-.3M15.4 12.4v.5M15.4 16.6v.6"/>'),
    'plant': S % ('<path d="M2.4 13.8h3.2v7.6H2.4z"/><path d="M5.6 14.6h3.4c.8 0 1.6.4 2 1h2.6c.8 0 1.2.8.8 1.4"/><path d="M5.6 19.8l3.6.8c.8.2 1.6.1 2.3-.3l7.6-4.6c.7-.4.8-1.4.1-1.8-.5-.3-1.1-.3-1.6 0l-4 2.3"/>'
                  '<path d="M11.6 15.2V8.6h3v6.6M11.6 10.8h3M11.6 13h3M13.1 8.6V5.4"/><path d="M13.1 5.4c-1.4 0-2.4-.9-2.4-2.2 1.4 0 2.4.9 2.4 2.2zM13.1 5.4c1.4 0 2.4-.9 2.4-2.2-1.4 0-2.4.9-2.4 2.2zM13.1 4.2V1.8"/>'
                  '<circle cx="18.4" cy="11.4" r="1.9"/>'),
    'turn': S % '<path d="M6.5 20v-7c0-1.5 1.2-2.7 2.7-2.7H19M15 5.8l4.2 4.5-4.2 4.5" stroke-width="2.8" stroke-linecap="butt" stroke-linejoin="miter"/>',
    'chev': S % '<path d="m6 6 6 6-6 6M12 6l6 6-6 6" stroke-width="2"/>',
    'check': S % '<path d="m6.6 12.4 3.6 3.4 7.2-7.6" stroke-width="2"/>',
}


def ic(name, cls=''):
    return '<span class="ic%s">%s</span>' % (' ' + cls if cls else '', ICONS[name])


STYLE = """  /* ---- مشترك ---- */
  .frame p, .frame h1 { margin: 0; }
  html[dir="rtl"] .dec, html[dir="rtl"] .flip { transform: scaleX(-1); }
  .dec { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }
  .ph { position: absolute; display: block; object-fit: cover; }
  .ic { display: grid; place-items: center; }
  .ic svg { width: 100%; height: 100%; }
  .t { position: absolute; margin: 0; }
  .ttl { position: absolute; top: 100px; inset-inline-start: 73px; margin: 0; font-size: 51px; font-weight: 700; line-height: 57px; color: var(--ink); letter-spacing: -0.6px; white-space: nowrap; }
  .ttl .lt { font-weight: 400; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-size: 52px; font-weight: 800; }
  html[lang="ar"] .ttl .lt { font-weight: 400; }
  .bd { position: absolute; margin: 0; font-size: 19.5px; line-height: 25.5px; color: var(--ink-2); }
  .h { position: absolute; margin: 0; font-size: 21px; line-height: 29px; font-weight: 700; color: var(--ink); }
  .p { position: absolute; margin: 0; font-size: 17.5px; line-height: 22.5px; color: var(--ink-2); }
  html[lang="ar"] .bd { font-size: 20.5px; }
  html[lang="ar"] .p { font-size: 18.5px; }
  html[lang="ar"] .h { font-size: 22px; }
  .shd { box-shadow: 0 7px 16px rgb(0 0 0 / .15); }
  .circ { position: absolute; border-radius: 50%; background: #fff; }

  /* ---- 1: الغلاف ---- */
  .s1 .logo { position: absolute; top: 79px; inset-inline-start: 77px; width: 73px; height: 81px; color: #000; }
  .s1 .logo-t { top: 98px; inset-inline-start: 181px; font-size: 17px; line-height: 23px; letter-spacing: 1.2px; color: #111; width: 200px; }
  html[lang="ar"] .s1 .logo-t { letter-spacing: 0; font-size: 18px; }
  .s1 .big { position: absolute; inset-inline-start: 76px; margin: 0; font-size: 88px; line-height: 92px; font-weight: 700; letter-spacing: -1px; white-space: nowrap; }
  .s1 .b1 { top: 244px; color: #000; } .s1 .b2 { top: 337px; color: var(--teal); }
  html[lang="ar"] .s1 .big { letter-spacing: 0; font-weight: 800; font-size: 92px; }
  .s1 .sub { top: 442px; inset-inline-start: 77px; font-size: 33px; line-height: 40px; letter-spacing: 3.6px; color: #111; white-space: nowrap; }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; font-size: 34px; }
  .s1 .bd { top: 508px; inset-inline-start: 77px; width: 560px; font-size: 19.5px; line-height: 25px; }
  .s1 .dots { position: absolute; top: 626px; inset-inline-start: 76px; display: flex; gap: 6px; }
  .s1 .dots i { width: 18px; height: 18px; border-radius: 50%; border: 1.5px solid #CDECEF; }
  .s1 .dots i.on { background: var(--teal); border-color: var(--teal); }
  .s1 .edit { top: 623px; inset-inline-start: 160px; font-size: 17.5px; line-height: 24px; letter-spacing: 3.4px; color: #222; }
  html[lang="ar"] .s1 .edit { letter-spacing: 0; font-size: 19px; }
  .s1 .ring { position: absolute; top: 233px; inset-inline-start: 910px; width: 189px; height: 189px; border-radius: 50%; background: var(--teal); box-shadow: 0 8px 18px rgb(0 40 50 / .25); }
  .s1 .ring::after { content: ""; position: absolute; inset: 20px; border-radius: 50%; background: #fff; }
  .s1 .ring img { position: absolute; inset: 33px; width: 123px; height: 123px; border-radius: 50%; object-fit: cover; z-index: 1; }

  /* ---- 2: الملخص التنفيذي ---- */
  .s2 .sub { top: 234px; inset-inline-start: 73px; font-size: 28px; line-height: 36px; font-weight: 700; color: var(--teal); }
  .s2 .bd { top: 294px; inset-inline-start: 73px; width: 400px; }
  .s2 .i1 { position: absolute; top: 426px; inset-inline-start: 74px; width: 64px; height: 66px; color: var(--teal); }
  .s2 .i2 { position: absolute; top: 436px; inset-inline-start: 322px; width: 54px; height: 54px; color: var(--teal); }
  .s2 .h { top: 519px; } .s2 .p { top: 564px; width: 205px; }
  .s2 .c1 { inset-inline-start: 78px; } .s2 .c2 { inset-inline-start: 325px; }

  /* ---- 3: سياق الأعمال ---- */
  .s3 .bd { top: 257px; inset-inline-start: 73px; width: 600px; }
  .s3 .lab { top: 449px; font-size: 19px; line-height: 26px; color: #111; }
  .s3 .num { top: 478px; font-size: 62px; line-height: 74px; font-weight: 700; color: var(--teal); letter-spacing: -0.5px; }
  .s3 .p { top: 579px; width: 285px; color: var(--gray); }
  .s3 .c1 { inset-inline-start: 73px; } .s3 .c2 { inset-inline-start: 381px; }
  html[lang="ar"] .s3 .lab { font-size: 20px; }

  /* ---- 4: الأهداف ---- */
  .s4 .bd { top: 257px; inset-inline-start: 75px; width: 560px; }
  .s4 .box { position: absolute; top: 376px; inset-inline-start: 73px; width: 535px; height: 141px; background: var(--teal); }
  .s4 .box .oc { position: absolute; top: 25px; inset-inline-start: 30px; width: 90px; height: 90px; border-radius: 50%; border: 2px solid #fff; color: #fff; padding: 20px; }
  .s4 .box .lab { top: 28px; inset-inline-start: 150px; font-size: 18.5px; line-height: 26px; font-weight: 700; color: #fff; }
  .s4 .box .num { top: 54px; inset-inline-start: 149px; font-size: 44px; line-height: 60px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s4 .wc { top: 554px; inset-inline-start: 76px; width: 88px; height: 88px; color: var(--teal); padding: 20px; }
  .s4 .h { top: 554px; inset-inline-start: 210px; } .s4 .bd2 { top: 592px; inset-inline-start: 210px; width: 400px; }
  .s4 .pc { position: absolute; top: 218px; inset-inline-start: 787px; width: 350px; height: 350px; border-radius: 50%; object-fit: cover; }

  /* ---- 5: التحديات ---- */
  .s5 .bd { top: 257px; inset-inline-start: 75px; width: 560px; }
  .s5 .col { position: absolute; top: 418px; width: 340px; height: 260px; }
  .s5 .col1 { inset-inline-start: 73px; } .s5 .col2 { inset-inline-start: 465px; } .s5 .col3 { inset-inline-start: 857px; }
  .s5 .dot { position: absolute; top: 2px; inset-inline-start: 0; width: 41px; height: 41px; border-radius: 50%; background: var(--light); color: var(--teal); padding: 5px; }
  .s5 .col1 .dot { background: var(--teal); color: #fff; }
  html[dir="rtl"] .s5 .dot svg { transform: scaleX(-1); }
  .s5 .h { top: 0; inset-inline-start: 77px; width: 260px; line-height: 29px; }
  .s5 .p { top: 68px; inset-inline-start: 77px; width: 285px; }
  .s5 .ck { position: absolute; inset-inline-start: 77px; display: flex; align-items: center; gap: 22px; font-size: 19.5px; line-height: 28px; color: #333; white-space: nowrap; }
  .s5 .ck i { flex: none; width: 28px; height: 28px; border-radius: 5px; background: var(--light); color: var(--teal); padding: 4px; box-shadow: 0 6px 10px rgb(0 0 0 / .12); }
  .s5 .ck1 { top: 170px; } .s5 .ck2 { top: 216px; }

  /* ---- 6: الأولويات الاستراتيجية ---- */
  .s6 .wc { width: 90px; height: 90px; inset-inline-start: 71px; color: #111; padding: 22px; }
  .s6 .w1 { top: 240px; } .s6 .w2 { top: 396px; } .s6 .w3 { top: 544px; }
  .s6 .sep { position: absolute; inset-inline-start: 66px; width: 564px; height: 1px; background: var(--line); }
  .s6 .h { inset-inline-start: 198px; font-size: 23px; line-height: 30px; } .s6 .p { inset-inline-start: 198px; width: 460px; }
  .s6 .r1h { top: 244px; } .s6 .r1p { top: 282px; } .s6 .r2h { top: 400px; } .s6 .r2p { top: 438px; }
  .s6 .r3h { top: 548px; color: #fff; } .s6 .r3p { top: 586px; color: #fff; }
  .s6 .badge { position: absolute; top: 79px; inset-inline-start: 984px; width: 134px; height: 134px; border-radius: 50%; background: #E4F0FC; box-shadow: 0 6px 16px rgb(0 0 0 / .2); }
  .s6 .badge .ic { position: absolute; inset: 12px; border-radius: 50%; background: var(--teal); color: #fff; padding: 22px; }

  /* ---- 7: الحل المقترح ---- */
  .s7 .bd { top: 194px; inset-inline-start: 73px; width: 600px; }
  .s7 .bar { position: absolute; top: 286px; inset-inline-start: 0; width: 554px; height: 3px; background: var(--line); }
  .s7 .bar::before { content: ""; position: absolute; inset-block: 0; inset-inline-start: 0; width: 175px; background: var(--teal); }
  .s7 .wc { width: 73px; height: 73px; inset-inline-start: 73px; padding: 17px; }
  .s7 .w1 { top: 345px; border: 1.5px solid #D4D4D4; color: #111; } .s7 .w2 { top: 466px; color: var(--teal); } .s7 .w3 { top: 587px; background: var(--teal); color: #fff; }
  .s7 .h { inset-inline-start: 181px; } .s7 .p { inset-inline-start: 181px; width: 460px; }
  .s7 .r1h { top: 341px; } .s7 .r1p { top: 377px; } .s7 .r2h { top: 462px; } .s7 .r2p { top: 497px; } .s7 .r3h { top: 582px; } .s7 .r3p { top: 618px; }
  .s7 .dash { position: absolute; inset-inline-start: 181px; width: 41px; height: 3px; background: #C4C4C4; }

  /* ---- 8: البيانات والرؤى ---- */
  .s8 .bd { top: 194px; inset-inline-start: 73px; width: 600px; }
  .s8 .gry { position: absolute; top: 176px; inset-inline-start: 781px; width: 499px; height: 544px; background: #F2F2F2; }
  .s8 .card { position: absolute; }
  .s8 .ca { top: 318px; inset-inline-start: 73px; width: 311px; height: 224px; background: var(--teal); color: #fff; }
  .s8 .cb { top: 318px; inset-inline-start: 392px; width: 326px; height: 123px; border: 1.3px solid var(--teal); background: #fff; }
  .s8 .cc { top: 549px; inset-inline-start: 73px; width: 311px; height: 122px; background: var(--light); }
  .s8 .cd { top: 448px; inset-inline-start: 392px; width: 326px; height: 223px; background: var(--mid); color: #fff; }
  .s8 .lab { font-size: 19px; line-height: 26px; font-weight: 700; }
  .s8 .chev { position: absolute; width: 22px; height: 22px; }
  .s8 .val { font-size: 39px; line-height: 50px; font-weight: 700; white-space: nowrap; }
  .s8 .big { font-size: 46px; line-height: 56px; font-weight: 700; color: var(--teal); white-space: nowrap; }
  .s8 .p { font-size: 17.5px; width: 280px; color: #fff; }
  .s8 .ca .lab { top: 30px; inset-inline-start: 19px; } .s8 .ca .chev { top: 63px; inset-inline-start: 17px; } .s8 .ca .val { top: 105px; inset-inline-start: 19px; } .s8 .ca .p { top: 157px; inset-inline-start: 19px; }
  .s8 .cb .lab { top: 19px; inset-inline-start: 23px; } .s8 .cb .big { top: 47px; inset-inline-start: 26px; }
  .s8 .cc .lab { top: 20px; inset-inline-start: 19px; } .s8 .cc .big { top: 49px; inset-inline-start: 22px; }
  .s8 .cd .lab { top: 30px; inset-inline-start: 23px; } .s8 .cd .chev { top: 62px; inset-inline-start: 21px; } .s8 .cd .val { top: 105px; inset-inline-start: 23px; } .s8 .cd .p { top: 157px; inset-inline-start: 23px; }
  html[dir="rtl"] .s8 .chev svg { transform: scaleX(-1); }

  /* ---- 9: الجدول الزمني ---- */
  .s9 .bd { top: 193px; inset-inline-start: 73px; width: 1110px; }
  .s9 .pin { position: absolute; top: 331px; width: 54px; height: 54px; color: var(--teal); }
  .s9 .yr { position: absolute; top: 386px; font-size: 33px; line-height: 44px; font-weight: 700; color: #000; }
  .s9 .p { top: 477px; width: 178px; font-size: 17.5px; }

  /* ---- 10: الأثر والفوائد ---- */
  .s10 .bd { top: 135px; inset-inline-start: 511px; width: 610px; }
  .s10 .col { position: absolute; width: 282px; bottom: 0; text-align: center; }
  .s10 .k1 { top: 422px; inset-inline-start: 73px; background: #fff; box-shadow: 0 0 14px rgb(0 0 0 / .1); clip-path: inset(-20px -20px 0 -20px); }
  .s10 .k2 { top: 331px; inset-inline-start: 355px; background: var(--mid); color: #fff; }
  .s10 .k3 { top: 374px; inset-inline-start: 637px; background: var(--teal); color: #fff; }
  .s10 .k4 { top: 276px; inset-inline-start: 919px; background: var(--dark); color: #fff; }
  .s10 .cc { position: absolute; width: 134px; height: 134px; border-radius: 50%; background: #EFEFEF; padding: 30px; }
  .s10 .cc::before { content: ""; position: absolute; inset: 7px; border-radius: 50%; border: 2px solid #fff; }
  .s10 .h { position: static; margin: 0; font-size: 25px; line-height: 32px; color: inherit; }
  .s10 .p { position: static; margin: 12px auto 0; width: 240px; font-size: 17.5px; line-height: 22.5px; color: inherit; }
  .s10 .tx { position: absolute; inset-inline: 0; }
  .s10 .k1 .tx { top: 111px; } .s10 .k2 .tx { top: 115px; } .s10 .k3 .tx { top: 117px; } .s10 .k4 .tx { top: 119px; }

  /* ---- 11: المخاطر ---- */
  .s11 .bd { top: 255px; inset-inline-start: 73px; width: 560px; }
  .s11 .tl { position: absolute; top: 333px; inset-inline-start: 911px; width: 369px; height: 387px; background: var(--mid); }
  .s11 .dt { position: absolute; top: 597px; inset-inline-start: 1140px; width: 62px; height: 62px; border-radius: 50%; background: #66BDC5; }
  .s11 .card { position: absolute; top: 443px; width: 311px; height: 216px; background: #F2F2F2; border-inline-start: 5px solid var(--teal); border-start-end-radius: 10px; border-end-end-radius: 10px; }
  .s11 .q1 { inset-inline-start: 73px; } .s11 .q2 { inset-inline-start: 413px; } .s11 .q3 { inset-inline-start: 753px; width: 309px; }
  .s11 .n { position: absolute; top: 22px; inset-inline-end: 29px; font-size: 28px; line-height: 36px; font-weight: 700; color: #000; }
  .s11 .h { top: 67px; inset-inline-start: 21px; font-size: 25px; line-height: 34px; }
  .s11 .bd2 { top: 116px; inset-inline-start: 21px; width: 265px; height: 77px; overflow: hidden; }

  /* ---- 12: القرار ---- */
  .s12 .bd { top: 255px; inset-inline-start: 73px; width: 400px; }
  .s12 .tl { position: absolute; top: 467px; inset-inline-start: 0; width: 135px; height: 253px; background: var(--mid); }
  .s12 .bc { width: 166px; height: 166px; inset-inline-start: 584px; color: var(--teal); padding: 42px; box-shadow: 0 4px 22px rgb(0 0 0 / .08); }
  .s12 .b1 { top: 157px; } .s12 .b3 { top: 467px; }
  .s12 .b2 { top: 308px; inset-inline-start: 577px; width: 178px; height: 178px; background: var(--teal); color: #fff; padding: 44px; box-shadow: 0 8px 22px rgb(0 0 0 / .22); }
  .s12 .ln { position: absolute; top: 396px; inset-inline-start: 755px; width: 81px; height: 2px; background: var(--teal); }
  .s12 .card { position: absolute; top: 323px; inset-inline-start: 836px; width: 392px; height: 145px; background: #fff; border-inline-start: 5px solid var(--teal); box-shadow: 6px 8px 18px rgb(0 0 0 / .16); }
  .s12 .rg { position: absolute; top: 445px; inset-inline-start: 1212px; width: 33px; height: 33px; border-radius: 50%; border: 3px solid var(--teal); background: #fff; }
  .s12 .h { inset-inline-start: 866px; font-size: 23px; line-height: 30px; } .s12 .bd2 { inset-inline-start: 866px; width: 350px; }
  .s12 .r1h { top: 186px; } .s12 .r1p { top: 234px; } .s12 .r2h { top: 348px; } .s12 .r2p { top: 396px; } .s12 .r3h { top: 511px; } .s12 .r3p { top: 558px; }"""

# ---- الشرائح ----
def svg(inner, cls='dec'):
    return '<svg class="%s" viewBox="0 0 1280 720" aria-hidden="true">%s</svg>' % (cls, inner)


def rrect_dia(cx, cy, half, r, fill):  # معيّن مدوّر الزوايا (مربع مدار 45°)
    s = half * math.sqrt(2)
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" fill="%s" transform="rotate(45 %.1f %.1f)"/>' % (cx - s / 2, cy - s / 2, s, s, r, fill, cx, cy)


dots = ''.join('<rect x="%.1f" y="%.1f" width="4" height="4" fill="#fff"/>' % (1118 + c * 16.8, 520 + r * 16.75) for r in range(11) for c in range(7))
S1 = ('\n    ' + svg('<polygon points="763,452 763,662 869,556" fill="#ADF4FA"/>'
                     + '<polygon points="705,517 763,459 763,575" fill="#D2F0F2"/>'
                     + rrect_dia(1223, 205, 710, 22, '#30A2AD')
                     + '<polygon points="703,720 864,559 1025,720" fill="#D2F0F2"/>')
      + '\n    ' + photo('corridor', 438, 0, 842, 473, 'ALT1', rpath([(438.5, 46.5), (866, -378), (1290, 46), (864.5, 472.5)], 34, 438, 0), 'flip')
      + '\n    <div class="ring">' + '<img src="' + A + 'meeting.jpg" alt="§ALT1B§"></div>'
      + '\n    ' + svg(rrect_dia(1110, 356, 12.5, 3, '#fff') + rrect_dia(1146, 445, 31, 5, '#fff') + rrect_dia(1041, 497, 9.5, 2, '#fff') + dots)
      + '\n    <div class="logo" aria-hidden="true">' + ICONS['logo'] + '</div><p class="t logo-t">§LOGO§</p>'
      + '\n    <h1 class="big b1">§C1§</h1><h1 class="big b2">§C2§</h1><p class="t sub">§C3§</p>'
      + '\n    <p class="bd">§C4§</p>'
      + '\n    <div class="dots" aria-hidden="true"><i></i><i class="on"></i><i></i></div><p class="t edit">§C5§</p>\n  ')

S2 = ('\n    ' + svg('<rect x="1028" y="0" width="252" height="408" fill="#D2F0F2"/>'
                     + '<rect x="971.5" y="32.5" width="84" height="240" fill="#fff" stroke="#01838F" stroke-width="1.2"/>'
                     + rrect_dia(1198, 700, 219, 18, '#D2F0F2'))
      + '\n    ' + photo('two-men', 585, 248, 607, 384, 'ALT2', 'inset(0 round 22px)')
      + '\n    <h1 class="ttl">§T2§</h1><p class="t sub">§ESUB§</p><p class="bd">§B2§</p>'
      + '\n    ' + ic('idea', 'i1') + ic('plane', 'i2')
      + '\n    <p class="h c1">§E§</p><p class="p c1">§P2§</p><p class="h c2">§E§</p><p class="p c2">§P2§</p>\n  ')

S3 = ('\n    ' + svg('<rect x="887" y="0" width="393" height="400" fill="#D2F0F2"/><rect x="769" y="210" width="236" height="225" rx="22" fill="#01838F"/>'
                     + '<path d="M0 395.5H262" stroke="#000" stroke-width="1.3"/><path d="M258 392l8 3.5-8 3.5z" fill="#000"/>')
      + '\n    ' + photo('ceo', 697, 141, 583, 579, 'ALT3', rpath([(1092, 141), (1487, 536), (1092, 931), (697, 536)], 46, 697, 141), 'flip')
      + '\n    <h1 class="ttl">§T3§</h1><p class="bd">§B3§</p>'
      + '\n    <p class="t lab c1">§E2§</p><p class="t num c1"><bdi>$300M</bdi></p><p class="p c1">§P3§</p>'
      + '\n    <p class="t lab c2">§E2§</p><p class="t num c2"><bdi>5.6M</bdi></p><p class="p c2">§P3§</p>\n  ')

S4 = ('\n    ' + svg('<circle cx="1180" cy="0" r="148" fill="#D2F0F2"/><circle cx="1180" cy="0" r="172" fill="none" stroke="#2A929B" stroke-width="2.6" stroke-dasharray="10 7"/>'
                     + '<clipPath id="s4c"><polygon points="1019,150 1260,150 1260,640 965,640"/></clipPath>'
                     + '<circle cx="961.5" cy="393.5" r="229.5" fill="#97CDD3"/><circle cx="961.5" cy="393.5" r="229.5" fill="#C7E5E8" clip-path="url(#s4c)"/>')
      + '\n    <img class="ph pc" src="' + A + 'laptop-man.jpg" alt="§ALT4§">'
      + '\n    <h1 class="ttl">§T4§</h1><p class="bd">§B4§</p>'
      + '\n    <div class="box"><span class="ic oc">' + ICONS['rocket'] + '</span><p class="t lab">§E2§</p><p class="t num"><bdi>§BIL§</bdi></p></div>'
      + '\n    <span class="ic circ shd wc">' + ICONS['plane2'] + '</span><p class="h">§E2§</p><p class="bd bd2">§P4§</p>\n  ')


def s5col(n):
    return ('<div class="col col%d"><span class="ic dot">%s</span><p class="h">§H5§</p><p class="p">§P5§</p>'
            '<p class="ck ck1"><i class="ic">%s</i>§K1§</p><p class="ck ck2"><i class="ic">%s</i>§K2§</p></div>' % (n, ICONS['turn'], ICONS['check'], ICONS['check']))


S5 = ('\n    ' + photo('team-table', 658, 0, 622, 424, 'ALT5', rpath([(658, 126), (956, -351), (1433, -53), (1135, 424)], 34, 658, 0), 'flip')
      + '\n    <h1 class="ttl">§T5§</h1><p class="bd">§B4§</p>'
      + '\n    ' + s5col(1) + '\n    ' + s5col(2) + '\n    ' + s5col(3) + '\n  ')

S6 = ('\n    ' + photo('dark-office', 693, 83, 587, 637, 'ALT6', 'polygon(%.1fpx 0, 587px %.1fpx, 587px 637px, 0 637px)' % (1062 - 693, 458 - 83), 'flip')
      + '\n    ' + svg('<polygon points="671,0 1110,0 889,381" fill="#77D2DA"/><polygon points="810,240 726,381 890,381" fill="#30A2AD"/><polygon points="777,381 889,381 833,478" fill="#01838F"/>'
                     + '<polygon points="0,520 757,520 673,657 0,657" fill="#01838F"/>')
      + '\n    <span class="badge">' + ic('brand') + '</span>'
      + '\n    <h1 class="ttl">§T6§</h1>'
      + '\n    <span class="ic circ shd wc w1">' + ICONS['shield'] + '</span><span class="ic circ shd wc w2">' + ICONS['transfer'] + '</span><span class="ic circ wc w3">' + ICONS['buoy'] + '</span>'
      + '\n    <span class="sep" style="top:363px"></span><span class="sep" style="top:503px"></span>'
      + '\n    <p class="h r1h">§E2§</p><p class="p r1p">§P6§</p><p class="h r2h">§E2§</p><p class="p r2p">§P6§</p><p class="h r3h">§E2§</p><p class="p r3p">§P6§</p>\n  ')

S7 = ('\n    ' + svg('<polygon points="991,0 1305,314 1084,738 789,312" fill="#01838F"/><polygon points="991,0 654,358 904,722 1078,722 789,312" fill="#30A2AD"/>')
      + '\n    ' + photo('meeting-room', 789, 117, 491, 523, 'ALT7', 'polygon(%dpx 0, 491px 0, 491px 523px, %dpx 523px, 0 %dpx)' % (915 - 789, 1016 - 789, 312 - 117), 'flip')
      + '\n    <h1 class="ttl">§T7§</h1><p class="bd">§B3§</p><span class="bar"></span>'
      + '\n    <span class="ic circ wc w1">' + ICONS['plane'] + '</span><span class="ic circ shd wc w2">' + ICONS['gear'] + '</span><span class="ic circ wc w3">' + ICONS['bulb'] + '</span>'
      + '\n    <span class="dash" style="top:440px"></span><span class="dash" style="top:561px"></span>'
      + '\n    <p class="h r1h">§E2§</p><p class="p r1p">§P6§</p><p class="h r2h">§E2§</p><p class="p r2p">§P6§</p><p class="h r3h">§E2§</p><p class="p r3p">§P6§</p>\n  ')

S8 = ('\n    <span class="gry"></span>' + photo('dashboard-laptop', 810, 88, 372, 455, 'ALT8')
      + '\n    <h1 class="ttl">§T8§</h1><p class="bd">§B3§</p>'
      + '\n    <div class="card ca"><p class="t lab">§E2§</p>' + ic('chev', 'chev') + '<p class="t val"><bdi>$57.5</bdi></p><p class="p">§P8§</p></div>'
      + '\n    <div class="card cb"><p class="t lab">§E2§</p><p class="t big"><bdi>+85.5%</bdi></p></div>'
      + '\n    <div class="card cc"><p class="t lab">§E2§</p><p class="t big"><bdi>+7.15M</bdi></p></div>'
      + '\n    <div class="card cd"><p class="t lab">§E2§</p>' + ic('chev', 'chev') + '<p class="t val"><bdi>$12.5</bdi></p><p class="p">§P8§</p></div>\n  ')


def s9():
    sh = []; html = []
    for i, (icon, yr) in enumerate([('bulbf', '2027'), ('search', '2028'), ('bars', '2029'), ('target', '2030')]):
        dx = round(i * 281.3, 1)
        X = lambda x: x + dx
        sh.append('<polygon points="%.1f,480 %.1f,480 %.1f,628 %.1f,628" fill="#01838F" stroke="#01838F" stroke-width="16" stroke-linejoin="round"/>' % (X(84), X(305), X(366), X(145)))
        sh.append('<polygon points="%.1f,448 %.1f,448 %.1f,596 %.1f,596" fill="#D2F0F2" stroke="#D2F0F2" stroke-width="16" stroke-linejoin="round"/>' % (X(97), X(316), X(377), X(158)))
        sh.append('<path d="M%.1f 448 L%.1f 386 A45 45 0 1 1 %.1f 386 Z" fill="#01838F"/><circle cx="%.1f" cy="358" r="37" fill="#fff"/>' % (X(167), X(131), X(203), X(167)))
        html.append('<span class="ic pin" style="inset-inline-start:%.1fpx">%s</span><p class="yr" style="inset-inline-start:%.1fpx"><bdi>%s</bdi></p><p class="p" style="inset-inline-start:%.1fpx">§P9§</p>'
                    % (X(140), ICONS[icon], X(221), yr, X(148)))
    return ('\n    ' + svg(''.join(sh)) + '\n    <h1 class="ttl">§T9§</h1><p class="bd">§B9§</p>\n    ' + '\n    '.join(html) + '\n  ')


S9 = s9()


def s10col(n, icon, color, cx, cy):
    return ('<div class="col k%d"><div class="tx"><p class="h">§E2§</p><p class="p">§P10§</p></div></div>'
            '<span class="ic cc" style="top:%dpx;inset-inline-start:%dpx;color:%s">%s</span>' % (n, cy - 67, cx - 67, color, ICONS[icon]))


S10 = ('\n    <h1 class="ttl">§T10§</h1><p class="bd">§B10§</p>'
       + '\n    ' + s10col(1, 'sign', '#000', 214, 423) + '\n    ' + s10col(2, 'shake', '#30A2AD', 496, 331)
       + '\n    ' + s10col(3, 'cross', '#01838F', 778, 375) + '\n    ' + s10col(4, 'board', '#014249', 1060, 276) + '\n  ')

S11 = ('\n    <span class="tl"></span><span class="dt"></span>' + photo('advisor', 756, 76, 448, 331, 'ALT11', 'inset(0 round 18px)')
       + '\n    <h1 class="ttl">§T11§</h1><p class="bd">§B11§</p>'
       + ''.join('\n    <div class="card q%d"><p class="n"><bdi>0%d</bdi></p><p class="h">§E2§</p><p class="bd bd2">§P11§</p></div>' % (i, i) for i in (1, 2, 3)) + '\n  ')

S12 = ('\n    <span class="tl"></span>' + photo('thinker', 73, 380, 416, 283, 'ALT12', 'inset(0 round 18px)')
       + '\n    <h1 class="ttl">§T12§</h1><p class="bd">§B12§</p>'
       + '\n    <span class="ln"></span><span class="ic circ bc b1">' + ICONS['piggy'] + '</span><span class="ic circ bc b3">' + ICONS['plant'] + '</span><span class="ic circ b2">' + ICONS['handcoin'] + '</span>'
       + '\n    <span class="card"></span><span class="rg"></span>'
       + '\n    <p class="h r1h">§E2§</p><p class="bd bd2 r1p">§P12§</p><p class="h r2h">§E2§</p><p class="bd bd2 r2p">§P12§</p><p class="h r3h">§E2§</p><p class="bd bd2 r3p">§P12§</p>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

STR = {
    'en': {
        'LOGO': 'YOUR COMPANY<br>LOGO HERE', 'C1': 'MODERN', 'C2': 'EXECUTIVE', 'C3': 'PRESENTATION TEMPLATE',
        'C4': 'This is a sample text. Insert your desired text here.<br>You can add sample text. This is a sample text.', 'C5': 'Edit Text Here',
        'T2': 'Executive Summary<br><span class="lt">Presentation Slide</span>', 'ESUB': 'Edit Your Text Here',
        'B2': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here.',
        'E': 'Edit Text Here', 'E2': 'Edit Text Here', 'P2': 'This is a sample text. Insert your desired text here. You can add text.',
        'T3': 'Business Context<br><span class="lt">Presentation Slide</span>',
        'B3': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here.',
        'P3': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your text here.',
        'T4': 'Objectives &amp;<br>Success Criteria <span class="lt">Slide</span>',
        'B4': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
        'BIL': '$300 Billion', 'P4': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'T5': 'Key Challenges<br><span class="lt">Presentation Slide</span>', 'H5': 'Edit Your<br>Text Here',
        'P5': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
        'K1': 'This is a sample text.', 'K2': 'You can add sample text.',
        'T6': 'Strategic Priorities', 'P6': 'This is a sample text. Insert your desired text here.<br>You can add sample text. This is a sample text.',
        'T7': 'Proposed Solution',
        'T8': 'Data &amp; Insights <span class="lt">Slide</span>', 'P8': 'This is a sample text. Insert your text here. You can add text.',
        'T9': 'Timeline <span class="lt">Slide</span>',
        'B9': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your desired text here. You can add sample text.',
        'P9': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'T10': 'Impact &amp;<br>Benefits <span class="lt">Slide</span>',
        'B10': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your desired text here.',
        'P10': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
        'T11': 'Risks &amp;<br>Mitigation <span class="lt">Slide</span>',
        'B11': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your desired text here. You can add sample text.',
        'P11': 'This is a sample text. Insert your desired text here. You can add sample text. This',
        'T12': 'Decision &amp;<br>Next Steps <span class="lt">Slide</span>',
        'B12': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your desired text here.',
        'P12': 'This is a sample text. Insert your desired text here. You can add text.',
        'ALT1': 'Modern office corridor', 'ALT1B': 'Meeting room', 'ALT2': 'Two executives reviewing a document', 'ALT3': 'Executive at a meeting table',
        'ALT4': 'Businessman working on a laptop', 'ALT5': 'Team around a meeting table', 'ALT6': 'Team working on laptops', 'ALT7': 'Team meeting in a conference room',
        'ALT8': 'Laptop showing a dashboard', 'ALT11': 'Analysts reviewing data on a laptop', 'ALT12': 'Executive looking out of a window',
    },
    'ar': {
        'LOGO': 'شعار شركتك<br>هنا', 'C1': 'العرض', 'C2': 'التنفيذي', 'C3': 'نموذج عرض تقديمي حديث',
        'C4': 'هذا نص توضيحي. أدرج النص المطلوب هنا.<br>يمكنك إضافة نص توضيحي. هذا نص توضيحي.', 'C5': 'حرّر النص هنا',
        'T2': 'الملخص التنفيذي<br><span class="lt">شريحة عرض تقديمي</span>', 'ESUB': 'حرّر نصك هنا',
        'B2': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك التوضيحي هنا.',
        'E': 'حرّر النص هنا', 'E2': 'حرّر النص هنا', 'P2': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص.',
        'T3': 'سياق الأعمال<br><span class="lt">شريحة عرض تقديمي</span>',
        'B3': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك التوضيحي هنا.',
        'P3': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. أدرج نصك هنا.',
        'T4': '<span class="lt">شريحة</span> الأهداف<br>ومعايير النجاح',
        'B4': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
        'BIL': '300 مليار دولار', 'P4': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'T5': 'التحديات الرئيسية<br><span class="lt">شريحة عرض تقديمي</span>', 'H5': 'حرّر<br>نصك هنا',
        'P5': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
        'K1': 'هذا نص توضيحي.', 'K2': 'يمكنك إضافة نص توضيحي.',
        'T6': 'الأولويات الاستراتيجية', 'P6': 'هذا نص توضيحي. أدرج النص المطلوب هنا.<br>يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
        'T7': 'الحل المقترح',
        'T8': '<span class="lt">شريحة</span> البيانات والرؤى', 'P8': 'هذا نص توضيحي. أدرج نصك هنا. يمكنك إضافة نص.',
        'T9': '<span class="lt">شريحة</span> الجدول الزمني',
        'B9': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'P9': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'T10': '<span class="lt">شريحة</span> الأثر<br>والفوائد',
        'B10': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج النص المطلوب هنا.',
        'P10': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
        'T11': '<span class="lt">شريحة</span> المخاطر<br>وسبل التخفيف',
        'B11': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'P11': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا',
        'T12': '<span class="lt">شريحة</span> القرار<br>والخطوات التالية',
        'B12': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج النص المطلوب هنا.',
        'P12': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص.',
        'ALT1': 'ممر مكتب حديث', 'ALT1B': 'قاعة اجتماعات', 'ALT2': 'مديران يراجعان مستندًا', 'ALT3': 'مدير على طاولة اجتماعات',
        'ALT4': 'رجل أعمال يعمل على حاسوب محمول', 'ALT5': 'فريق حول طاولة اجتماعات', 'ALT6': 'فريق يعمل على حواسيب محمولة', 'ALT7': 'اجتماع فريق في قاعة مؤتمرات',
        'ALT8': 'حاسوب محمول يعرض لوحة بيانات', 'ALT11': 'محللان يراجعان بيانات على حاسوب محمول', 'ALT12': 'مدير ينظر من النافذة',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '💼',
    'name': 'العرض التنفيذي الحديث', 'nameEn': 'Modern Executive',
    'description': 'اثنتا عشرة شريحة تنفيذية: ملخص، سياق بأرقام، أهداف، تحديات، أولويات، حل، بيانات، جدول زمني، أثر، مخاطر، وقرار',
    'descriptionEn': 'Twelve executive slides: summary, context, objectives, challenges, priorities, solution, data, timeline, risks, decision',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary'},
        {'title': 'سياق الأعمال', 'titleEn': 'Business Context', 'needsData': True},
        {'title': 'الأهداف ومعايير النجاح', 'titleEn': 'Objectives & Success Criteria', 'needsData': True},
        {'title': 'التحديات الرئيسية', 'titleEn': 'Key Challenges'},
        {'title': 'الأولويات الاستراتيجية', 'titleEn': 'Strategic Priorities'},
        {'title': 'الحل المقترح', 'titleEn': 'Proposed Solution'},
        {'title': 'البيانات والرؤى', 'titleEn': 'Data & Insights', 'needsData': True},
        {'title': 'الجدول الزمني', 'titleEn': 'Timeline'},
        {'title': 'الأثر والفوائد', 'titleEn': 'Impact & Benefits'},
        {'title': 'المخاطر وسبل التخفيف', 'titleEn': 'Risks & Mitigation'},
        {'title': 'القرار والخطوات التالية', 'titleEn': 'Decision & Next Steps'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور والأشكال، وغيّر النصوص والأرقام فقط (المبالغ والنسب في شرائح سياق الأعمال والأهداف والبيانات من query_data عند طلب بيانات حقيقية).',
}
