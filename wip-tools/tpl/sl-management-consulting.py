# -*- coding: utf-8 -*-
# نموذج «الاستشارات الإدارية»: 19 شريحة بالأخضر الداكن والنعناعي على أبيض (غلاف، جدول الأعمال، الملخص التنفيذي، نظرة على الشركة،
# بيان المشكلة، أهداف المشروع، المنهجية، تحليل السوق، التحليل الداخلي، سوات بأربع شرائح، النتائج، التوصيات، خارطة التنفيذ،
# الأثر المالي، المخاطر، الخطوات التالية).
import math

KEY = 'sl-management-consulting'
A = '/templates/freeform/' + KEY + '/assets/'
TITLE = {'ar': 'الاستشارات الإدارية', 'en': 'Management Consulting'}
COMMENT = ('نموذج «الاستشارات الإدارية»: عناوين سوداء غامقة أعلى البداية مع كلمة «شريحة» بوزن خفيف، كتل خضراء داكنة وتدرّجات إلى الأخضر الزاهي، '
           'بطاقات بيضاء بظل ناعم، خطوط كنتورية رمادية زخرفية، صور فوتوغرافية مقصوصة من الأصل، ورسمان (خطي وحلقي) من كتلتي chart-data وchart-data-2.')
VARS = ('--ink: #000000; --ink-2: #1A1A1A; --accent: #22BF8A; --dk: #093224; --mid: #14694C; --br: #22BF8A; --gr: #1A8F66; '
        '--mint: #D8F8ED; --mint-2: #A4EAD2; --mint-3: #40DDA6; --gray: #F2F2F2; --bg: #FFFFFF; --shadow: 0 10px 30px rgb(0 0 0 / .10);')
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:ital,wght@0,300;0,400;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">',
         'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}


def pos(x, y, w=None, h=None, extra=''):
    s = 'top:%spx;inset-inline-start:%spx;' % (y, x)
    if w is not None: s += 'width:%spx;' % w
    if h is not None: s += 'height:%spx;' % h
    return ' style="%s%s"' % (s, extra)


def topo(cls, w, h, cx, cy, n, r0, step, sx=1.0, amp=0.12, seed=1.0, col='#D6D6D6'):
    """خطوط كنتورية زخرفية: حلقات متحدة المركز متموّجة قليلًا (تقريب لخلفية الأصل)."""
    paths = []
    for k in range(n):
        r = r0 + k * step
        pts = []
        for i in range(96):
            t = 2 * math.pi * i / 96
            rr = r * (1 + amp * math.sin(2 * t + seed + k * 0.09) + amp * 0.55 * math.sin(3 * t + seed * 2.1 - k * 0.06))
            pts.append('%.1f %.1f' % (cx + rr * math.cos(t) * sx, cy + rr * math.sin(t)))
        paths.append('<path d="M' + ' L'.join(pts) + 'Z"/>')
    return ('<svg class="topo %s" viewBox="0 0 %d %d" aria-hidden="true"><g fill="none" stroke="%s" stroke-width="1">%s</g></svg>'
            % (cls, w, h, col, ''.join(paths)))


def ic(name, cls='ico'):
    return '<span class="%s" aria-hidden="true">%s</span>' % (cls, ICONS[name])


S = 'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
    'team': '<svg viewBox="0 0 24 24" %s><circle cx="12" cy="5.2" r="2.2"/><circle cx="5.4" cy="6.4" r="1.9"/><circle cx="18.6" cy="6.4" r="1.9"/><path d="M8.6 10.2h6.8v5.3a3.4 3.4 0 0 1-6.8 0z"/><path d="M12 10.2v3"/><path d="M8.6 11.4H4.2a2 2 0 0 0-2 2v1.8a3.3 3.3 0 0 0 3.3 3.3h3.6"/><path d="M15.4 11.4h4.4a2 2 0 0 1 2 2v1.8a3.3 3.3 0 0 1-3.3 3.3h-3.6"/></svg>' % S,
    'typewriter': '<svg viewBox="0 0 24 24" %s><path d="M7 11V3.5A1.5 1.5 0 0 1 8.5 2h7A1.5 1.5 0 0 1 17 3.5V11"/><path d="M9.7 5.3h4.6M9.7 8h4.6"/><rect x="2.5" y="11" width="19" height="10" rx="2.2"/><path d="M6.5 14.5h.01M9.5 14.5h.01M12.5 14.5h.01M15.5 14.5h.01M17.5 14.5h.01M8 17.8h8"/></svg>' % S,
    'mega': '<svg viewBox="0 0 24 24" %s><path d="M2.8 9.3h3.8l10-5.3v16l-10-5.3H2.8z"/><path d="M6.6 14.7l1.7 5.6h2.7l-1.3-5"/><path d="M19.3 9.4a3.2 3.2 0 0 1 0 5.2"/></svg>' % S,
    'duo': '<svg viewBox="0 0 24 24" %s><circle cx="6.8" cy="6.3" r="2.4"/><circle cx="17.2" cy="6.3" r="2.4"/><rect x="2" y="11.3" width="9.6" height="8.4" rx="1.8"/><rect x="12.4" y="11.3" width="9.6" height="8.4" rx="1.8"/><path d="M6.8 15.5h.01M17.2 15.5h.01"/></svg>' % S,
    'cash': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M5.5 4h16A1.5 1.5 0 0 1 23 5.5v9a1.5 1.5 0 0 1-1.5 1.5H21V6.2a.7.7 0 0 0-.7-.7H4V5.5A1.5 1.5 0 0 1 5.5 4z"/><path d="M2.5 7.5h16A1.5 1.5 0 0 1 20 9v9a1.5 1.5 0 0 1-1.5 1.5h-16A1.5 1.5 0 0 1 1 18V9a1.5 1.5 0 0 1 1.5-1.5zm1 2v7h14v-7zm7 .9a2.6 2.6 0 1 1 0 5.2 2.6 2.6 0 0 1 0-5.2z"/></svg>',
    'register': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 2h10a1 1 0 0 1 1 1v6H6V3a1 1 0 0 1 1-1zm1.5 2v3h7V4z"/><path d="M5 10h14l2.5 6.5H2.5z"/><path d="M2.5 17.5h19V21a1 1 0 0 1-1 1h-17a1 1 0 0 1-1-1z"/><g fill="#fff"><circle cx="8" cy="12.2" r=".9"/><circle cx="11" cy="12.2" r=".9"/><circle cx="14" cy="12.2" r=".9"/><circle cx="7.4" cy="14.5" r=".9"/><circle cx="10.4" cy="14.5" r=".9"/><circle cx="13.4" cy="14.5" r=".9"/><circle cx="16.4" cy="14.5" r=".9"/></g></svg>',
    'flame': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.2 1.5c.4 3.6-1.4 5.3-3.3 7.5-1.7 2-3.4 4.1-3.4 7.2A6.5 6.5 0 0 0 13 22.5a6 6 0 0 0 5.9-6.1c0-2.3-1-4-2.1-5.3.1 1.7-.4 3.1-1.6 3.8.5-3.8-.4-9.2-2-13.4zM12.3 22c-1.9-.3-3.2-1.9-3.2-3.9 0-2.3 1.6-3.6 2.9-5.4.3 2 1.3 3.1 2.4 3.9-.3 1.8-1.3 3.2-2.1 5.4z"/></svg>',
    'bulb': '<svg viewBox="0 0 24 24" %s><path d="M8.3 15.2a7 7 0 1 1 7.4 0c-.6.4-.9 1-.9 1.7v.6H9.2v-.6c0-.7-.3-1.3-.9-1.7z"/><path d="M9.2 19.6h5.6M10 21.8h4"/></svg>' % S.replace('1.7', '1.5'),
    'puzzle': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M10.2 2.3a2.4 2.4 0 0 1 3.7 2.6l-.3 1 3.4 3.4.9-.4a2.4 2.4 0 1 1 1.3 4.5l-.9.2-.4 1.4 3 3-6.1 6.1-3-3-1.1.4-.1.9a2.4 2.4 0 1 1-4.6-1.2l.4-1L3 16.9l3-3 1.3.3.4-.9a2.4 2.4 0 1 1 4.6-.9l-.2.9 1.5 1.5 2.9-2.9-1.4-1.5-1 .3a2.4 2.4 0 0 1-2.9-3.9l.9-.4L8.9 3.6z"/></svg>',
    'people': '<svg viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="8.6" r="2.7"/><circle cx="5.3" cy="6.8" r="2.2"/><circle cx="18.7" cy="6.8" r="2.2"/><path d="M6.8 17.5c0-2.6 2.3-4.4 5.2-4.4s5.2 1.8 5.2 4.4v1.4H6.8z"/><path d="M5.3 9.8c-2.2 0-4.2 1.4-4.2 3.5v1.4h4.6c.3-1.6 1.2-2.9 2.5-3.8a4.6 4.6 0 0 0-2.9-1.1z"/><path d="M18.7 9.8a4.6 4.6 0 0 0-2.9 1.1c1.3.9 2.2 2.2 2.5 3.8h4.6v-1.4c0-2.1-2-3.5-4.2-3.5z"/></svg>',
    'runner': '<svg viewBox="0 0 24 24" fill="currentColor"><circle cx="18.6" cy="5.3" r="2.3"/><path d="M5.5 8.2h6.8a2 2 0 0 1 1.6.8l2.2 3.1 2.4-.9.8 2-3.3 1.4a1.4 1.4 0 0 1-1.6-.5l-1-1.3-2.2 3.1 2.6 2.4V22h-2.4v-3.2l-3-2.6-2.2 3.4-2-1.3 4.6-7.6H6.3l-2 2.6-1.7-1.4 2.2-3.2a.9.9 0 0 1 .7-.5z"/><path d="M1.5 21h4.5v1.5H1.5z"/></svg>',
    'chat': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M2.5 3h11A1.5 1.5 0 0 1 15 4.5v7a1.5 1.5 0 0 1-1.5 1.5H7.2L4 15.8V13H2.5A1.5 1.5 0 0 1 1 11.5v-7A1.5 1.5 0 0 1 2.5 3z"/><path d="M16.5 7.5h5A1.5 1.5 0 0 1 23 9v7a1.5 1.5 0 0 1-1.5 1.5H20v2.8l-3.2-2.8h-6.3A1.5 1.5 0 0 1 9 16v-1.5h4.5a3 3 0 0 0 3-3z"/></svg>',
    'target': '<svg viewBox="0 0 24 24" %s><circle cx="11" cy="13" r="8.5"/><circle cx="11" cy="13" r="5"/><circle cx="11" cy="13" r="1.6"/><path d="M11 13l8.5-8.5M17 3.5v3.5h3.5M19.5 4.5L22 2"/></svg>' % S.replace('1.7', '2.2'),
    'coins': '<svg viewBox="0 0 24 24" %s><ellipse cx="9" cy="5.5" rx="6.5" ry="2.5"/><path d="M2.5 5.5v3c0 1.4 2.9 2.5 6.5 2.5s6.5-1.1 6.5-2.5v-3"/><path d="M2.5 8.5v3c0 1.4 2.9 2.5 6.5 2.5"/><path d="M2.5 11.5v3c0 1.4 2.9 2.5 6.5 2.5"/><ellipse cx="15" cy="15" rx="6.5" ry="2.5"/><path d="M8.5 15v3c0 1.4 2.9 2.5 6.5 2.5s6.5-1.1 6.5-2.5v-3"/></svg>' % S,
    'head': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M11 1.8c5 0 8.8 3.6 8.8 8.4 0 1.4.4 2.4 1.5 3.9.4.6.2 1.3-.5 1.5l-1.3.4v2.6a1.8 1.8 0 0 1-1.8 1.8H15.6v2.6H6.4v-4.5C3.9 17 2.3 14.3 2.3 11 2.3 5.9 6.1 1.8 11 1.8z"/><g fill="#fff"><path d="M12.6 4.6h1.6l.3 1.2.9.4 1.1-.6 1.1 1.1-.6 1.1.4.9 1.2.3v1.6l-1.2.3-.4.9.6 1.1-1.1 1.1-1.1-.6-.9.4-.3 1.2h-1.6l-.3-1.2-.9-.4-1.1.6-1.1-1.1.6-1.1-.4-.9-1.2-.3V8.4l1.2-.3.4-.9-.6-1.1 1.1-1.1 1.1.6.9-.4zm.8 3a1.6 1.6 0 1 0 0 3.2 1.6 1.6 0 0 0 0-3.2z"/><path d="M7.4 10.6h1.2l.2.9.6.3.8-.5.9.9-.5.8.3.6.9.2v1.2l-.9.2-.3.6.5.8-.9.9-.8-.5-.6.3-.2.9H7.4l-.2-.9-.6-.3-.8.5-.9-.9.5-.8-.3-.6-.9-.2v-1.2l.9-.2.3-.6-.5-.8.9-.9.8.5.6-.3zm.6 2.4a1.1 1.1 0 1 0 0 2.2 1.1 1.1 0 0 0 0-2.2z"/></g></svg>',
    'doc': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M4.5 1h10l5 5v16.5a.5.5 0 0 1-.5.5H4.5a.5.5 0 0 1-.5-.5v-21a.5.5 0 0 1 .5-.5zm9.5 1.5V6.5h4z"/><path d="M6.5 11h1.3v8h9.7v1.3h-11z" fill="#fff"/><path d="M8.6 17.6l3-3.4 2.1 1.7 2.6-3.4" fill="none" stroke="#fff" stroke-width="1.2"/><path d="M15.2 12.3h1.9v1.9" fill="none" stroke="#fff" stroke-width="1.2"/></svg>',
    'pie': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M10.6 3.2v10.2h10.2A10.2 10.2 0 1 1 10.6 3.2z"/><path d="M12.6 1.2a10.2 10.2 0 0 1 10.2 10.2H12.6z"/></svg>',
    'bars': '<svg viewBox="0 0 24 24" fill="currentColor"><rect x="2" y="10" width="5.6" height="12" rx=".5"/><rect x="9.2" y="6" width="5.6" height="16" rx=".5"/><rect x="16.4" y="2" width="5.6" height="20" rx=".5"/></svg>',
    'boss': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M9 1.5c2 0 3.4 1.6 3.4 3.8S11 9.6 9 9.6 5.6 7.5 5.6 5.3 7 1.5 9 1.5z"/><path d="M2 21v-5.3c0-2.6 2-4.6 4.6-4.9L9 16.2l2.4-5.4c1 .1 1.9.5 2.6 1.1V21z"/><path d="M8.3 11h1.4l.4 1.3-.6 3.6H8.5l-.6-3.6z" fill="#fff"/><rect x="15" y="15.5" width="2.2" height="5.5"/><rect x="18" y="12.5" width="2.2" height="8.5"/><path d="M14.5 13l4.5-4.6 1.5 1.4.8-4.3-4.3.8 1.4 1.4-4.5 4.6z"/></svg>',
    'mail': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 1.6l4.6 3.4H19a1 1 0 0 1 1 1v3.4l2.3 1.7V21a1.5 1.5 0 0 1-1.5 1.5H3.2A1.5 1.5 0 0 1 1.7 21V11.1L4 9.4V6a1 1 0 0 1 1-1h2.4z"/><path d="M6 6.8h12v6.9l-6 3.6-6-3.6z" fill="#fff"/><path d="M8.2 9.2h7.6v1.6H8.2zm0 2.9h7.6v1.6H8.2z"/></svg>',
    'search': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><circle cx="10" cy="10" r="7"/><path d="M15.2 15.2l6 6"/></svg>',
    'bell': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5a1.4 1.4 0 0 1 1.4 1.4v.6A6.3 6.3 0 0 1 18.3 11v4.4l2 2.6v1H3.7v-1l2-2.6V11A6.3 6.3 0 0 1 10.6 4.5v-.6A1.4 1.4 0 0 1 12 2.5z"/><path d="M9.6 20.2h4.8a2.4 2.4 0 0 1-4.8 0z"/></svg>',
    'menu': '<svg viewBox="0 0 30 20" fill="currentColor"><rect x="14" y="0" width="16" height="3" rx="1.5"/><rect x="7" y="8.5" width="23" height="3" rx="1.5"/><rect x="0" y="17" width="30" height="3" rx="1.5"/></svg>',
    'quote': '<svg viewBox="0 0 52 38" fill="currentColor"><path d="M2 2h20v18c0 9-6 15.5-15 17l-1.5-4.6c4.6-1.3 7.3-4.6 7.6-9.3H2z"/><path d="M30 2h20v18c0 9-6 15.5-15 17l-1.5-4.6c4.6-1.3 7.3-4.6 7.6-9.3H30z"/></svg>',
    'logo': '<svg viewBox="0 0 60 64" fill="none" stroke="currentColor" stroke-width="9" stroke-linejoin="round"><path d="M14 6.5c12-3 26-2.5 37 1 2.6 15.5 2.6 31.5-1 48-12 3-25 3-37-1C9.5 39 10 22 14 6.5z"/></svg>',
    'diamonds': '<svg viewBox="0 0 56 40" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M18 2l16 18-16 18L2 20z"/><path d="M38 2l16 18-16 18-16-18z"/></svg>',
    'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h13M12.5 6l6 6-6 6"/></svg>',
    'bigidea': ('<svg viewBox="0 0 164 168" fill="currentColor"><path d="M82 2a28 28 0 0 1 16.5 50.7c-2.4 1.8-3.8 4.4-3.8 7.4v2.4H69.3v-2.4c0-3-1.4-5.6-3.8-7.4A28 28 0 0 1 82 2zm0 8a20 20 0 0 0-11.7 36.2c4.3 3.2 6.6 7.6 6.9 12.3h9.6c.3-4.7 2.6-9.1 6.9-12.3A20 20 0 0 0 82 10z"/>'
                '<path d="M85.5 14L72 35h9.5l-4 17 14.5-23h-9.5z"/><rect x="69.3" y="64" width="25.4" height="5" rx="2.5"/><rect x="72.3" y="71.5" width="19.4" height="5" rx="2.5"/>'
                '<circle cx="82" cy="104" r="17.5"/><circle cx="31" cy="94" r="17.5"/><circle cx="133" cy="94" r="17.5"/>'
                '<path d="M47 166v-20c0-13 15-21 35-21s35 8 35 21v20z"/><path d="M0 151v-14c0-12 13-19 31-19 9 0 16 1.6 21.6 4.6C44.6 128 40 135 40 143.5V151z"/><path d="M164 151v-14c0-12-13-19-31-19-9 0-16 1.6-21.6 4.6 8 5.4 12.6 12.4 12.6 20.9V151z"/></svg>'),
}

STYLE = """  /* عناصر مشتركة */
  .frame h1, .frame h2, .frame h3, .frame p, .frame ul { margin: 0; padding: 0; }
  .a { position: absolute; }
  .topo { position: absolute; pointer-events: none; }
  .ico { display: block; } .ico svg { display: block; width: 100%; height: 100%; }
  .ttl { position: absolute; top: 103px; inset-inline-start: 72px; font-size: 46px; line-height: 52px; font-weight: 700; color: var(--ink); letter-spacing: -0.3px; white-space: nowrap; }
  .ttl .lt { font-weight: 300; }
  html[lang="ar"] .ttl { font-weight: 800; letter-spacing: 0; font-size: 46px; line-height: 56px; margin-top: -6px; }
  html[lang="ar"] .ttl .lt { font-weight: 300; }
  .lead { position: absolute; top: 190px; inset-inline-start: 73px; width: 1040px; font-size: 20px; line-height: 25px; color: var(--ink-2); }
  html[lang="ar"] .lead { font-size: 20.5px; line-height: 28px; margin-top: -4px; }
  .h { font-size: 20px; line-height: 24px; font-weight: 700; color: var(--ink); }
  .t { font-size: 17.5px; line-height: 22.5px; color: var(--ink-2); }
  html[lang="ar"] .t { font-size: 18.5px; line-height: 24px; }
  html[lang="ar"] .h { font-size: 21px; }
  .w, .w .h, .w .t { color: #fff; }
  .ph { position: absolute; display: block; object-fit: cover; }
  html[dir="rtl"] .ph { transform: scaleX(-1); }
  .ctr { text-align: center; }
  /* بند مرقّم: رقم أخضر + عنوان + نص */
  .num { position: absolute; }
  .num .n { position: absolute; top: 0; inset-inline-start: 0; font-size: 30px; line-height: 34px; font-weight: 700; color: var(--mid); }
  .num .h { position: absolute; top: 12px; inset-inline-start: 59px; white-space: nowrap; }
  .num .t { position: absolute; top: 43px; inset-inline-start: 0; width: 470px; }
  .num.sm .n { font-size: 26px; top: 2px; } .num.sm .h { inset-inline-start: 57px; font-size: 22.3px; line-height: 27px; top: 7px; } .num.sm .t { top: 45px; }
  html[lang="ar"] .num .t { top: 41px; }
  .card { position: absolute; background: #fff; border-radius: 4px; box-shadow: var(--shadow); }
  .sq { position: absolute; display: grid; place-items: center; border-radius: 8px; background: #E4F9F1; color: var(--dk); }
  .sq .ico { width: 30px; height: 30px; }
  ul.chk { list-style: none; }
  ul.chk li { position: relative; padding-inline-start: 18px; }
  ul.chk li::before { content: '✓'; position: absolute; inset-inline-start: 0; top: 2px; font-size: 12px; color: var(--dk); }
  /* 1 الغلاف */
  .frame.s1 { background: var(--dk); color: #fff; }
  .s1 .cover { top: 0; inset-inline-start: 0; width: 560px; height: 720px; }
  .s1 .hill { position: absolute; top: 557px; inset-inline-start: 540px; width: 160px; height: 163px; background: linear-gradient(180deg, #14694C, #0E563E); clip-path: polygon(0 0, 152px 163px, 0 163px); }
  html[dir="rtl"] .s1 .hill { transform: scaleX(-1); }
  .s1 .big { position: absolute; top: 138px; inset-inline-start: 565px; font-size: 79px; line-height: 86px; text-transform: uppercase; letter-spacing: 0; }
  .s1 .big span { display: block; width: fit-content; background: linear-gradient(90deg, #1E9E70 0%, #7FD6B6 45%, #E9FFF7 100%); -webkit-background-clip: text; background-clip: text; color: transparent; }
  html[dir="rtl"] .s1 .big span { background-image: linear-gradient(270deg, #1E9E70 0%, #7FD6B6 45%, #E9FFF7 100%); }
  .s1 .big .b1 { font-weight: 700; } .s1 .big .b2 { font-weight: 300; }
  html[lang="ar"] .s1 .big { top: 118px; font-size: 92px; line-height: 104px; letter-spacing: 0; }
  html[lang="ar"] .s1 .big .b1 { font-weight: 800; } html[lang="ar"] .s1 .big .b2 { font-weight: 300; }
  .s1 .q { position: absolute; top: 333px; inset-inline-start: 565px; width: 52px; height: 38px; color: var(--mint-2); }
  html[dir="rtl"] .s1 .q { transform: scaleX(-1); }
  .s1 .rule { position: absolute; top: 336px; inset-inline-start: 668px; width: 612px; height: 2px; background: var(--mint-2); }
  .s1 .pt { position: absolute; top: 369px; inset-inline-start: 668px; font-size: 19px; line-height: 23px; letter-spacing: 3.3px; color: #fff; }
  html[lang="ar"] .s1 .pt { letter-spacing: 0; font-size: 22px; top: 364px; font-weight: 500; }
  .s1 .pd { position: absolute; top: 404px; inset-inline-start: 668px; width: 565px; font-size: 20px; line-height: 26px; color: #fff; }
  html[lang="ar"] .s1 .pd { font-size: 20.5px; line-height: 28px; top: 402px; }
  .s1 .stv { position: absolute; top: 531px; inset-inline-start: 600px; width: 218px; text-align: end; font-size: 34px; line-height: 40px; font-weight: 700; }
  .s1 .stl { position: absolute; top: 582px; inset-inline-start: 600px; width: 218px; text-align: end; font-size: 19px; line-height: 24px; font-weight: 700; }
  .s1 .lg { position: absolute; top: 540px; inset-inline-start: 873px; width: 59px; height: 63px; color: #fff; }
  .s1 .lgt { position: absolute; top: 552px; inset-inline-start: 964px; font-size: 13.5px; line-height: 19px; letter-spacing: 1.6px; color: #fff; }
  html[lang="ar"] .s1 .lgt { letter-spacing: 0; font-size: 15px; line-height: 20px; top: 551px; }
  .s1 .tb { position: absolute; color: var(--mint-2); }
  .s1 .tb1 { top: 56px; inset-inline-start: 1076px; width: 38px; height: 38px; }
  .s1 .tb2 { top: 58px; inset-inline-start: 1149px; width: 32px; height: 32px; }
  .s1 .tb2::after { content: ''; position: absolute; top: 1px; inset-inline-end: 1px; width: 9px; height: 9px; border-radius: 50%; background: #0C9869; }
  .s1 .tb3 { top: 62px; inset-inline-start: 1212px; width: 38px; height: 25px; }
  html[dir="rtl"] .s1 .tb3, html[dir="rtl"] .s1 .tb1 { transform: scaleX(-1); }
  .s1 .dm { position: absolute; top: 648px; inset-inline-start: 1190px; width: 56px; height: 40px; color: var(--mint-2); opacity: .8; }
  /* 2 جدول الأعمال */
  .s2 .band { position: absolute; top: 0; inset-inline-start: 766px; width: 321px; height: 720px; background: linear-gradient(168deg, var(--dk) 0%, var(--dk) 52%, #1A9068 100%); }
  html[dir="rtl"] .s2 .band { background: linear-gradient(192deg, var(--dk) 0%, var(--dk) 52%, #1A9068 100%); }
  .s2 .topo { top: 340px; inset-inline-start: 1000px; width: 300px; height: 380px; }
  .s2 .lead { width: 610px; }
  .s2 .p1 { top: 77px; inset-inline-start: 871px; width: 356px; height: 323px; border-radius: 12px; }
  .s2 .p2 { top: 434px; inset-inline-start: 583px; width: 321px; height: 286px; border-radius: 12px 12px 0 0; }
  /* 3 الملخص التنفيذي */
  .s3 .strip { position: absolute; top: 0; inset-inline-start: 37px; width: 80px; height: 720px; background: var(--dk); }
  .s3 .vl { position: absolute; top: 620px; inset-inline-start: 80px; width: 1px; height: 100px; background: #fff; }
  .s3 .p { top: 0; inset-inline-start: 117px; width: 470px; height: 720px; }
  .s3 .topo { top: 120px; inset-inline-start: 840px; width: 440px; height: 600px; }
  .s3 .kick { position: absolute; top: 116px; inset-inline-start: 640px; font-size: 20px; line-height: 24px; font-style: italic; }
  .s3 .ttl { top: 153px; inset-inline-start: 639px; }
  .s3 .lead { top: 289px; inset-inline-start: 640px; width: 600px; }
  .s3 .c1 { top: 403px; inset-inline-start: 639px; width: 292px; height: 267px; }
  .s3 .ci { position: absolute; width: 68px; height: 68px; border-radius: 50%; background: #D9F7EC; color: var(--dk); display: grid; place-items: center; }
  .s3 .ci .ico { width: 42px; height: 42px; }
  .s3 .hh { position: absolute; font-size: 25px; line-height: 30px; font-weight: 700; color: var(--mid); white-space: nowrap; }
  .s3 .tt { position: absolute; width: 262px; }
  /* 4 نظرة على الشركة */
  .s4 .band { position: absolute; top: 298px; inset-inline-start: 0; width: 1280px; height: 382px; background: linear-gradient(100deg, #1C9A6C 0%, #13684B 18%, #0B3A2A 36%, var(--dk) 50%); }
  html[dir="rtl"] .s4 .band { background: linear-gradient(260deg, #1C9A6C 0%, #13684B 18%, #0B3A2A 36%, var(--dk) 50%); }
  .s4 .topo { top: 298px; inset-inline-start: 830px; width: 450px; height: 382px; opacity: .45; }
  .s4 .foot { position: absolute; top: 689px; inset-inline-start: 46px; font-size: 18px; line-height: 24px; letter-spacing: 3.1px; color: var(--dk); }
  html[lang="ar"] .s4 .foot { letter-spacing: 1px; font-size: 19px; font-weight: 500; top: 686px; }
  .s4 .cd { top: 15px; inset-inline-start: 84px; width: 341px; height: 597px; border-radius: 0; box-shadow: 0 10px 40px rgb(0 0 0 / .10); }
  .s4 .big { position: absolute; top: 178px; inset-inline-start: 110px; width: 163px; height: 167px; color: var(--dk); }
  .s4 .ch { position: absolute; top: 411px; inset-inline-start: 107px; font-size: 25px; line-height: 30px; }
  .s4 .ct { position: absolute; top: 456px; inset-inline-start: 107px; width: 290px; font-size: 20px; line-height: 26px; }
  .s4 .ttl { top: 118px; inset-inline-start: 473px; }
  .s4 .lead { top: 209px; inset-inline-start: 474px; width: 740px; }
  .s4 .col { position: absolute; top: 376px; width: 240px; color: #fff; }
  .s4 .col .nn { font-size: 64px; line-height: 70px; font-weight: 700; }
  .s4 .col .h { color: #fff; font-size: 25px; line-height: 30px; margin-top: 35px; }
  .s4 .col .t { color: #fff; font-size: 20px; line-height: 26px; margin-top: 16px; width: 230px; }
  html[lang="ar"] .s4 .col .t { line-height: 28px; margin-top: 14px; }
  /* 5 بيان المشكلة */
  .s5 .topo { top: 300px; inset-inline-start: 960px; width: 320px; height: 420px; }
  .s5 .lead { top: 232px; width: 415px; line-height: 26px; }
  .s5 .qb { position: absolute; top: 411px; inset-inline-start: 0; width: 479px; height: 216px; background: var(--mint); border-start-end-radius: 16px; border-end-end-radius: 16px; }
  .s5 .q { position: absolute; top: 448px; inset-inline-start: 73px; width: 52px; height: 38px; color: var(--dk); }
  html[dir="rtl"] .s5 .q { transform: scaleX(-1); }
  .s5 .qt { position: absolute; top: 512px; inset-inline-start: 95px; width: 365px; font-size: 20px; line-height: 25.5px; }
  .s5 .mint { position: absolute; top: 215px; inset-inline-start: 760px; width: 287px; height: 288px; background: #ECFBF6; }
  .s5 .bx { position: absolute; width: 287px; height: 257px; border-radius: 16px; background: var(--dk); color: #fff; }
  .s5 .bx.g { background: var(--br); box-shadow: 0 12px 26px rgb(0 0 0 / .22); }
  .s5 .bx .ico { position: absolute; top: 34px; inset-inline-start: 26px; width: 50px; height: 50px; color: #F2FFFA; }
  .s5 .bx .h { position: absolute; top: 96px; inset-inline-start: 24px; font-size: 25px; line-height: 30px; color: #fff; white-space: nowrap; }
  .s5 .bx .t { position: absolute; top: 147px; inset-inline-start: 24px; width: 245px; color: #fff; }
  .s5 .bx.g .t { color: #EAFFF7; }
  /* 6 أهداف المشروع */
  .s6 .topo1 { top: 0; inset-inline-start: 740px; width: 540px; height: 330px; }
  .s6 .topo2 { top: 470px; inset-inline-start: 0; width: 420px; height: 250px; }
  .s6 .zz { position: absolute; top: 315px; inset-inline-start: 80px; width: 1121px; height: 325px; }
  html[dir="rtl"] .s6 .zz { transform: scaleX(-1); }
  .s6 .ic6 { position: absolute; display: block; } .s6 .ic6 svg { width: 100%; height: 100%; }
  .s6 .blk { position: absolute; width: 280px; text-align: center; }
  .s6 .blk .h { font-size: 25px; line-height: 30px; }
  .s6 .blk .t { margin: 21px auto 0; width: 240px; }
  html[lang="ar"] .s6 .blk .t { margin-top: 16px; }
  /* 7 المنهجية */
  .s7 .topo { top: 330px; inset-inline-start: 880px; width: 400px; height: 390px; }
  .s7 .lead { width: 480px; }
  .s7 .eh { position: absolute; top: 545px; inset-inline-start: 73px; font-size: 25px; line-height: 30px; }
  .s7 .et { position: absolute; top: 587px; inset-inline-start: 73px; width: 305px; line-height: 23px; }
  .s7 .sq { top: 556px; inset-inline-start: 398px; width: 74px; height: 66px; border-radius: 10px; background: #D5F6EB; }
  .s7 .sq .ico { width: 44px; height: 44px; }
  .s7 .stv { position: absolute; top: 557px; inset-inline-start: 497px; font-size: 30px; line-height: 34px; }
  .s7 .stl { position: absolute; top: 596px; inset-inline-start: 497px; font-size: 20px; line-height: 24px; white-space: nowrap; }
  .s7 .dc { position: absolute; width: 234px; border-radius: 14px; background: var(--dk); color: #fff; }
  .s7 .dc .sq { top: 31px; inset-inline-start: 18px; width: 51px; height: 48px; background: rgb(255 255 255 / .2); color: #fff; }
  .s7 .dc .h { position: absolute; inset-inline-start: 18px; color: #fff; font-size: 22.4px; line-height: 27px; white-space: nowrap; }
  .s7 .dc .t { position: absolute; inset-inline-start: 18px; width: 205px; color: #fff; }
  .s7 .p1 { top: 83px; inset-inline-start: 973px; width: 234px; height: 277px; border-radius: 14px; }
  .s7 .p2 { top: 360px; inset-inline-start: 715px; width: 234px; height: 277px; border-radius: 14px; }
  /* 8 السوق والقطاع */
  .s8 .mk { top: 0; inset-inline-start: 608px; width: 672px; height: 342px; object-fit: fill; clip-path: polygon(0 0, 672px 0, 672px 300px, 427px 468px); }
  .s8 .topo { top: 330px; inset-inline-start: 1000px; width: 280px; height: 390px; }
  .s8 .lead { top: 243px; width: 600px; }
  .s8 .cw { position: absolute; top: 342px; height: 320px; border-radius: 14px; background: #fff; box-shadow: 0 14px 36px rgb(0 0 0 / .12); }
  .s8 .cl { inset-inline-start: 64px; width: 600px; }
  .s8 .cr { inset-inline-start: 690px; width: 525px; }
  .s8 .cl svg, .s8 .dn { position: absolute; top: 0; inset-inline-start: 0; }
  .s8 .cl svg text { font-size: 15px; fill: #595959; font-family: var(--font); }
  .s8 .bb { position: absolute; height: 49px; border-radius: 25px; color: #fff; font-size: 19px; font-weight: 700; display: grid; place-items: center; }
  .s8 .bb::after { content: ''; position: absolute; bottom: -7px; inset-inline-start: calc(50% - 7px); border: 7px solid transparent; border-bottom: 0; border-top-color: inherit; }
  .s8 .bb1 { top: 72px; inset-inline-start: 57px; width: 126px; background: var(--br); border-top-color: var(--br); }
  .s8 .bb2 { top: 22px; inset-inline-start: 363px; width: 125px; background: var(--dk); border-top-color: var(--dk); }
  .s8 .dh { position: absolute; top: 25px; inset-inline-start: 28px; font-size: 19px; line-height: 24px; font-weight: 700; color: #404040; }
  .s8 .dn { width: 525px; height: 320px; }
  .s8 .pc { position: absolute; top: 140px; inset-inline-start: 95px; width: 100px; text-align: center; font-size: 37px; line-height: 44px; font-weight: 700; color: #44516C; }
  .s8 .cr ul { position: absolute; top: 99px; inset-inline-start: 285px; font-size: 17.5px; line-height: 33.6px; color: #262626; white-space: nowrap; }
  .s8 .lgd { position: absolute; top: 283px; inset-inline-start: 27px; display: flex; gap: 22px; font-size: 13.5px; line-height: 18px; color: #262626; white-space: nowrap; }
  .s8 .lgd i { display: inline-block; width: 13px; height: 13px; border-radius: 50%; margin-inline-end: 7px; vertical-align: -2px; }
  /* 9 التحليل الداخلي */
  .s9 .topo { top: 150px; inset-inline-start: -120px; width: 620px; height: 570px; }
  .s9 .axis { position: absolute; top: 474px; inset-inline-start: 73px; width: 1164px; height: 6px; background: #000; }
  .s9 .dot { position: absolute; top: 467px; width: 20px; height: 20px; border-radius: 50%; background: #000; }
  .s9 .stem { position: absolute; width: 3px; background: #000; }
  .s9 .cc { position: absolute; width: 86px; height: 86px; border-radius: 50%; background: linear-gradient(90deg, #6AA48F, #0E6B4C); color: #fff; display: grid; place-items: center; }
  html[dir="rtl"] .s9 .cc { background: linear-gradient(270deg, #6AA48F, #0E6B4C); }
  .s9 .cc .ico { width: 42px; height: 42px; }
  .s9 .blk { position: absolute; width: 260px; text-align: center; }
  .s9 .blk .h { font-size: 25px; line-height: 30px; }
  .s9 .blk .t { font-size: 20px; line-height: 25.5px; margin: 11px auto 0; width: 232px; }
  html[lang="ar"] .s9 .blk .t { font-size: 20px; line-height: 27px; margin-top: 8px; }
  /* 10-13 سوات */
  .sw .topo { top: 0; inset-inline-start: 740px; width: 540px; height: 340px; }
  .sw .lead { width: 565px; }
  .sw .sh { position: absolute; top: 310px; inset-inline-start: 73px; font-size: 25px; line-height: 30px; font-weight: 700; }
  .sw ul.chk { position: absolute; top: 353px; inset-inline-start: 73px; font-size: 17.5px; line-height: 33.5px; white-space: nowrap; }
  .sw .sq { top: 520px; width: 51px; height: 47px; background: #EAFAF4; }
  .sw .ih { position: absolute; top: 520px; font-size: 25px; line-height: 30px; font-weight: 700; white-space: nowrap; }
  .sw .it { position: absolute; top: 565px; width: 290px; }
  .sw .card { top: 92px; inset-inline-start: 903px; width: 296px; height: 536px; border-radius: 0 0 18px 18px; overflow: hidden; background: linear-gradient(150deg, var(--dk) 50%, #1C8E66 100%); box-shadow: none; }
  html[dir="rtl"] .sw .card { background: linear-gradient(210deg, var(--dk) 50%, #1C8E66 100%); }
  .sw .card .ph { top: 0; inset-inline-start: 0; width: 296px; height: 282px; }
  .sw .card .tp { position: absolute; top: 282px; inset-inline-start: 0; width: 296px; height: 254px; opacity: .25; }
  .sw .corner { position: absolute; top: 0; inset-inline-end: 0; width: 56px; height: 61px; background: linear-gradient(180deg, #0D4632, var(--dk)); border-end-start-radius: 14px; }
  .sw .let { position: absolute; top: 300px; inset-inline-start: 0; width: 296px; text-align: center; font-size: 212px; line-height: 240px; font-weight: 300; color: #fff; }
  /* 14 النتائج والرؤى */
  .s14 .topo { top: 0; inset-inline-start: 560px; width: 720px; height: 470px; }
  .s14 .lead { top: 243px; width: 480px; }
  .s14 .vn { position: absolute; top: 110px; inset-inline-start: 600px; width: 620px; height: 590px; filter: drop-shadow(0 18px 30px rgb(0 0 0 / .12)); }
  html[dir="rtl"] .s14 .vn { transform: scaleX(-1); }
  .s14 .pc { position: absolute; width: 120px; height: 120px; border-radius: 50%; background: #fff; display: grid; place-items: center; font-size: 40px; font-weight: 700; box-shadow: 0 6px 16px rgb(0 0 0 / .18); }
  .s14 .pc small { font-size: 24px; }
  .s14 .at { position: absolute; font-size: 20px; line-height: 24px; font-weight: 700; color: #fff; white-space: nowrap; }
  .s14 .st { position: absolute; width: 200px; text-align: center; font-size: 20px; line-height: 25px; color: #fff; }
  .s14 .hd { position: absolute; top: 394px; inset-inline-start: 886px; width: 58px; height: 68px; color: #000; }
  html[dir="rtl"] .s14 .hd { transform: scaleX(-1); }
  /* 15 التوصيات */
  .s15 .topo { top: -40px; inset-inline-start: -60px; width: 900px; height: 760px; }
  .s15 .lead { top: 231px; width: 480px; }
  .s15 .sq { width: 51px; height: 47px; background: #DDF6EE; }
  .s15 .rh { position: absolute; font-size: 22.4px; line-height: 27px; font-weight: 700; white-space: nowrap; }
  .s15 .rt { position: absolute; width: 345px; font-size: 17.8px; line-height: 24px; }
  .s15 .pil { position: absolute; top: 354px; inset-inline-start: 558px; width: 155px; height: 282px; border-radius: 16px; background: linear-gradient(140deg, var(--dk) 55%, #18865F 100%); color: #fff; text-align: center; }
  html[dir="rtl"] .s15 .pil { background: linear-gradient(220deg, var(--dk) 55%, #18865F 100%); }
  .s15 .pil b { position: absolute; inset-inline-start: 0; width: 155px; font-size: 30px; line-height: 34px; font-weight: 400; }
  .s15 .pil span { position: absolute; inset-inline-start: 0; width: 155px; font-size: 17.5px; line-height: 22px; }
  .s15 .p1 { top: 53px; inset-inline-start: 938px; width: 296px; height: 282px; border-radius: 14px; }
  .s15 .p2 { top: 385px; inset-inline-start: 938px; width: 296px; height: 282px; border-radius: 14px; }
  .s15 .gc { position: absolute; inset-inline-start: 803px; width: 287px; height: 162px; border-radius: 12px; background: linear-gradient(120deg, var(--dk) 45%, #1A8A62 100%); color: #fff; }
  html[dir="rtl"] .s15 .gc { background: linear-gradient(240deg, var(--dk) 45%, #1A8A62 100%); }
  .s15 .gc .h { position: absolute; top: 26px; inset-inline-start: 23px; color: #fff; font-size: 22.4px; line-height: 27px; white-space: nowrap; }
  .s15 .gc .t { position: absolute; top: 67px; inset-inline-start: 23px; width: 245px; color: #fff; }
  /* 16 خارطة التنفيذ */
  .s16 .topo { top: 0; inset-inline-start: 760px; width: 520px; height: 330px; }
  .s16 .rm { position: absolute; top: 280px; inset-inline-start: 72px; width: 1136px; height: 390px; }
  html[dir="rtl"] .s16 .rm { transform: scaleX(-1); }
  .s16 .cir { position: absolute; top: 297px; width: 142px; height: 142px; border-radius: 50%; background: var(--gray); border: 7px solid #fff; box-shadow: 0 10px 24px rgb(0 0 0 / .14); display: grid; place-items: center; }
  .s16 .cir .ico { width: 64px; height: 64px; }
  .s16 .rt { position: absolute; top: 473px; width: 220px; text-align: center; }
  .s16 .rh { position: absolute; top: 615px; width: 233px; text-align: end; font-size: 22.4px; line-height: 27px; font-weight: 700; white-space: nowrap; }
  /* 17 الأثر المالي */
  .s17 .topo { top: -60px; inset-inline-start: 300px; width: 1000px; height: 800px; }
  .s17 .lead { top: 240px; width: 480px; line-height: 25.5px; }
  .s17 .ring { position: absolute; top: 180px; inset-inline-start: 440px; width: 520px; height: 520px; }
  html[dir="rtl"] .s17 .ring { transform: scaleX(-1); }
  .s17 .env { position: absolute; top: 386px; inset-inline-start: 653px; width: 95px; height: 95px; color: var(--dk); }
  .s17 .fl { position: absolute; width: 240px; }
  .s17 .fl .h { font-size: 20px; line-height: 24px; }
  .s17 .fl .v { font-size: 30px; line-height: 36px; font-weight: 700; margin-top: 10px; }
  .s17 .fl .t { margin-top: 19px; width: 235px; line-height: 23.5px; }
  .s17 .fl.e { text-align: end; }
  .s17 .fl.e .t { margin-inline-start: auto; }
  /* 18 المخاطر */
  .s18 .topo { top: 0; inset-inline-start: -100px; width: 640px; height: 720px; }
  .s18 .ttl { top: 101px; }
  .s18 .lead { top: 243px; inset-inline-start: 78px; width: 385px; }
  .s18 .p { top: 69px; inset-inline-start: 511px; width: 341px; height: 582px; border-radius: 14px; }
  .s18 .hl { position: absolute; top: 266px; inset-inline-start: 740px; width: 486px; height: 166px; border-radius: 30px; background: var(--dk); box-shadow: 0 30px 50px rgb(0 0 0 / .22); }
  .s18 .hl .ci { position: absolute; top: 37px; inset-inline-start: 45px; width: 92px; height: 92px; border-radius: 50%; background: #D6F6EB; color: var(--dk); display: grid; place-items: center; }
  .s18 .hl .ci .ico { width: 52px; height: 52px; }
  .s18 .hl p { position: absolute; top: 45px; inset-inline-start: 191px; width: 262px; font-size: 20px; line-height: 25.5px; color: #fff; }
  .s18 .gi { position: absolute; inset-inline-start: 887px; width: 76px; height: 76px; border-radius: 50%; background: linear-gradient(120deg, var(--dk) 40%, #1F9A6E 100%); color: #fff; display: grid; place-items: center; }
  .s18 .gi .ico { width: 40px; height: 40px; }
  .s18 .gt { position: absolute; inset-inline-start: 998px; width: 235px; font-size: 20px; line-height: 25.5px; color: #4A4A4A; }
  /* 19 الخطوات التالية */
  .s19 .p { top: 0; inset-inline-start: 814px; width: 466px; height: 720px; }
  .s19 .bb { position: absolute; top: 570px; inset-inline-start: 0; width: 814px; height: 150px; background: linear-gradient(100deg, var(--dk) 50%, #1A8E66 100%); }
  html[dir="rtl"] .s19 .bb { background: linear-gradient(260deg, var(--dk) 50%, #1A8E66 100%); }
  .s19 .lead { top: 184px; width: 610px; }
  .s19 .nc { position: absolute; width: 375px; height: 164px; border-radius: 14px; background: #fff; box-shadow: 0 6px 22px rgb(0 0 0 / .10); }
  .s19 .nc .nn { position: absolute; top: 18px; inset-inline-end: 20px; font-size: 25px; line-height: 30px; font-weight: 700; color: var(--mid); }
  .s19 .nc .h { position: absolute; top: 38px; inset-inline-start: 19px; font-size: 22.4px; line-height: 27px; white-space: nowrap; }
  .s19 .nc .t { position: absolute; top: 81px; inset-inline-start: 19px; width: 300px; }
  .s19 .bd { position: absolute; top: 123px; inset-inline-start: 759px; width: 112px; height: 112px; border-radius: 50%; background: linear-gradient(140deg, #082A1E 30%, #1A8E66 100%); color: #fff; text-align: center; }
  .s19 .bd .ico { position: absolute; top: 20px; inset-inline-start: 36px; width: 40px; height: 40px; }
  .s19 .bd span { position: absolute; top: 67px; inset-inline-start: 0; width: 112px; font-size: 16.5px; line-height: 22px; }"""

GLOBAL_DEFS = ('<defs>'
               '<clipPath id="mc-cT"><circle cx="311" cy="190" r="181"/></clipPath>'
               '<clipPath id="mc-cL"><circle cx="196" cy="390" r="180"/></clipPath>'
               '</defs>')

def ttl(tok, cls='ttl'):
    return '<h1 class="%s">§%s§</h1>' % (cls, tok)


# ---------------- الشرائح ----------------
def s1():
    return ('<img class="ph cover" src="%scover.jpg" alt="§ALT_COVER§">' % A
            + '<div class="hill"></div>'
            + '<h1 class="big"><span class="b1">§S1_B1§</span><span class="b2">§S1_B2§</span></h1>'
            + ic('quote', 'q') + '<div class="rule"></div>'
            + '<p class="pt">§S1_PT§</p><p class="pd">§S1_PD§</p>'
            + '<p class="stv">§S1_STAT§</p><p class="stl">§EDIT§</p>'
            + ic('logo', 'lg') + '<p class="lgt">§S1_LOGO§</p>'
            + ic('search', 'tb tb1') + ic('bell', 'tb tb2') + ic('menu', 'tb tb3') + ic('diamonds', 'dm'))


def s2():
    items = ''.join('<div class="num"%s><span class="n">§N%d§</span><h2 class="h">§EDIT§</h2><p class="t">§SHORT§</p></div>'
                    % (pos(73, y), i + 1) for i, y in enumerate((289, 389.5, 490, 591)))
    return (topo('', 300, 380, 250, 230, 16, 26, 13, sx=0.92, amp=0.06, seed=0.4)
            + '<div class="band"></div>' + ttl('S2_T')
            + '<p class="lead">§LEAD_A§</p>' + items
            + '<img class="ph p1" src="%sagenda-1.jpg" alt="§ALT_OFFICE§">' % A
            + '<img class="ph p2" src="%sagenda-2.jpg" alt="§ALT_OFFICE§">' % A)


def s3():
    return ('<div class="strip"></div><div class="vl"></div>'
            + '<img class="ph p" src="%ssummary.jpg" alt="§ALT_OFFICE§">' % A
            + topo('', 440, 600, 330, 330, 18, 30, 16, sx=0.8, amp=0.14, seed=2.0)
            + '<p class="kick">§EDIT§</p>' + ttl('S3_T') + '<p class="lead">§LEAD_A§</p>'
            + '<div class="card c1"></div>'
            + '<div class="ci"%s>%s</div>' % (pos(659, 430), ic('team'))
            + '<div class="ci"%s>%s</div>' % (pos(963, 430), ic('typewriter'))
            + '<h2 class="hh"%s>§EDIT§</h2><h2 class="hh"%s>§EDIT§</h2>' % (pos(659, 533), pos(963, 533))
            + '<p class="t tt"%s>§S3_C1§</p><p class="t tt"%s>§S3_C2§</p>' % (pos(659, 584), pos(963, 584)))


def s4():
    cols = ''.join('<div class="col"%s><div class="nn">0%d</div><h2 class="h">§EDIT§</h2><p class="t">§S4_COL§</p></div>'
                   % (pos(x, 375), i + 1) for i, x in enumerate((474, 739, 1005)))
    return ('<div class="band"></div>' + topo('', 450, 382, 260, 150, 14, 40, 18, sx=0.7, amp=0.16, seed=3.0, col='#2B5A49')
            + '<p class="foot">§S4_FOOT§</p>'
            + '<div class="card cd"></div>' + ic('bigidea', 'big')
            + '<h2 class="h ch">§EDIT§</h2><p class="t ct">§S4_CT§</p>'
            + ttl('S4_T') + '<p class="lead">§S4_LEAD§</p>' + cols)


def s5():
    def bx(x, y, icon, g=False):
        return ('<div class="bx%s"%s>%s<h2 class="h">§EDIT§</h2><p class="t">§S5_BX§</p></div>'
                % (' g' if g else '', pos(x, y), ic(icon)))
    return (topo('', 320, 420, 330, 300, 16, 30, 15, sx=0.9, amp=0.12, seed=4.0)
            + ttl('S5_T') + '<p class="lead">§S5_LEAD§</p>'
            + '<div class="qb"></div>' + ic('quote', 'q') + '<p class="qt">§S5_Q§</p>'
            + '<div class="mint"></div>'
            + bx(601, 85, 'team') + bx(920, 85, 'typewriter', True) + bx(569, 378, 'mega') + bx(888, 378, 'duo'))


def s6():
    zz = ('<svg class="zz" viewBox="80 315 1121 325" aria-hidden="true">'
          '<polygon fill="#093224" points="90,470 237,323 384,470 347,470 237,360 127,470"/>'
          '<polygon fill="#A0EFD5" points="358,484 396,484 506,594 616,484 654,484 506,632"/>'
          '<polygon fill="#093224" points="627,470 774,323 921,470 884,470 774,360 664,470"/>'
          '<polygon fill="#A0EFD5" points="895,484 933,484 1043,594 1153,484 1191,484 1043,632"/></svg>')
    vb = lambda name, box: ICONS[name].replace('viewBox="0 0 24 24"', 'viewBox="%s" preserveAspectRatio="none"' % box, 1)
    icons = ('<span class="ic6"%s>%s</span>' % (pos(207, 410, 60, 86, 'color:var(--dk);'), vb('flame', '6.4 1.4 12.6 21.2'))
             + '<span class="ic6"%s>%s</span>' % (pos(480, 468, 52, 84, 'color:#A0EFD5;'), vb('bulb', '4.4 1.3 15.2 21.4'))
             + '<span class="ic6"%s>%s</span>' % (pos(735, 410, 78, 80, 'color:var(--dk);'), vb('puzzle', '2.9 1.6 19.7 20.8'))
             + '<span class="ic6"%s>%s</span>' % (pos(1000, 483, 86, 54, 'color:#A0EFD5;'), vb('people', '1 4.5 22 14.5')))
    blk = lambda cx, y: '<div class="blk"%s><h2 class="h">§EDIT§</h2><p class="t">§S6_TX§</p></div>' % pos(cx - 140, y)
    return (topo('topo1', 540, 330, 330, 60, 16, 40, 17, sx=1.3, amp=0.15, seed=5.0)
            + topo('topo2', 420, 250, 140, 250, 12, 40, 16, sx=1.4, amp=0.15, seed=1.5)
            + ttl('S6_T') + '<p class="lead">§LEAD_B§</p>' + zz + icons
            + blk(237, 534) + blk(506, 324) + blk(774, 534) + blk(1043, 324))


def s7():
    items = ''.join('<div class="num"%s><span class="n">§N%d§</span><h2 class="h">§EDIT§</h2><p class="t">§SHORT§</p></div>'
                    % (pos(73, y), i + 1) for i, y in enumerate((312, 412)))
    dc = lambda x, y, h, hy, ty: ('<div class="dc"%s><div class="sq">%s</div><h2 class="h" style="top:%dpx">§EDIT§</h2><p class="t" style="top:%dpx">§S7_DC§</p></div>'
                                  % (pos(x, y, None, h), ic('cash'), hy, ty))
    return (topo('', 400, 390, 300, 330, 16, 30, 15, sx=1.0, amp=0.14, seed=6.0)
            + ttl('S7_T') + '<p class="lead">§S7_LEAD§</p>' + items
            + '<h2 class="h eh">§EDIT§</h2><p class="t et">§S7_ET§</p>'
            + '<div class="sq">%s</div>' % ic('cash') + '<p class="stv">29.2+</p><p class="stl">§EDIT§</p>'
            + dc(715, 83, 255, 112, 152) + dc(973, 379, 258, 120, 161)
            + '<img class="ph p1" src="%smethod-1.jpg" alt="§ALT_MEET§">' % A
            + '<img class="ph p2" src="%smethod-2.jpg" alt="§ALT_MEET§">' % A)


def s8():
    return ('<img class="ph mk" src="%smarket.jpg" alt="§ALT_MEET§">' % A
            + topo('', 280, 390, 260, 230, 16, 30, 13, sx=0.9, amp=0.08, seed=0.8)
            + ttl('S8_T') + '<p class="lead">§LEAD_A§</p>'
            + '<div class="cw cl"><svg id="mc-line" width="600" height="320" viewBox="0 0 600 320" aria-hidden="true"></svg>'
            + '<div class="bb bb1">§S8_V1§</div><div class="bb bb2">§S8_V2§</div></div>'
            + '<div class="cw cr"><h2 class="dh">§S8_DH§</h2><svg class="dn" id="mc-donut" viewBox="0 0 525 320" aria-hidden="true"></svg>'
            + '<div class="pc">§S8_PC§</div>'
            + '<ul class="chk"><li>§S8_L1§</li><li>§S8_L2§</li><li>§S8_L3§</li><li>§S8_L4§</li></ul>'
            + '<div class="lgd"><span><i style="background:#14694C"></i>§S8_G1§</span><span><i style="background:#093224"></i>§S8_G2§</span><span><i style="background:#22BF8A"></i>§S8_G3§</span></div></div>')


def s9():
    cc = lambda cx, cy, icon: '<div class="cc"%s>%s</div>' % (pos(cx - 43, cy - 43), ic(icon))
    stem = lambda cx, y, h: '<div class="stem"%s></div>' % pos(cx - 1.5, y, None, h)
    blk = lambda cx, y: '<div class="blk"%s><h2 class="h">§EDIT§</h2><p class="t">§S9_TX§</p></div>' % pos(cx - 130, y)
    return (topo('', 620, 570, 260, 330, 20, 25, 14, sx=0.85, amp=0.2, seed=7.0)
            + ttl('S9_T') + '<p class="lead">§LEAD_B§</p>'
            + '<div class="axis"></div><div class="dot"%s></div><div class="dot"%s></div>' % (pos(64, 467), pos(1227, 467))
            + stem(309, 370, 106) + stem(774, 370, 106) + stem(541, 478, 108) + stem(1006, 478, 108)
            + cc(309, 328, 'runner') + cc(774, 328, 'target') + cc(541, 627, 'chat') + cc(1006, 627, 'coins')
            + blk(541, 327) + blk(1006, 324) + blk(309, 532) + blk(774, 532))


def swot(letter, photo, tok):
    return (topo('', 540, 340, 380, 120, 18, 30, 15, sx=1.2, amp=0.14, seed=8.0)
            + ttl('SW_T') + '<p class="lead">§SW_LEAD§</p>'
            + '<h2 class="sh">§%s§</h2>' % tok
            + '<ul class="chk"><li>§SW_L1§</li><li>§SW_L2§</li><li>§SW_L3§</li></ul>'
            + '<div class="sq"%s>%s</div><div class="sq"%s>%s</div>' % (pos(81, 520), ic('cash'), pos(475, 520), ic('register'))
            + '<h2 class="ih"%s>§EDIT§</h2><h2 class="ih"%s>§EDIT§</h2>' % (pos(157, 519), pos(552, 519))
            + '<p class="t it"%s>§SW_IT§</p><p class="t it"%s>§SW_IT§</p>' % (pos(157, 565), pos(552, 565))
            + '<div class="card"><img class="ph" src="%s%s.jpg" alt="§ALT_MEET§">' % (A, photo)
            + topo('tp', 296, 254, 150, 130, 10, 30, 14, sx=1.0, amp=0.15, seed=2.5, col='#3F7C66')
            + '<div class="corner"></div><div class="let">%s</div></div>' % letter)


def s14():
    vn = ('<svg class="vn" viewBox="600 110 620 590" aria-hidden="true">'
          '<circle cx="1026" cy="500" r="181" fill="#22BF8A"/>'
          '<circle cx="911" cy="300" r="181" fill="#093224"/>'
          '<circle cx="796" cy="500" r="180" fill="#14694C"/>'
          '<g transform="translate(600 110)"><circle cx="426" cy="390" r="181" fill="#22BF8A" clip-path="url(#mc-cT)"/><circle cx="311" cy="190" r="181" fill="#093224" clip-path="url(#mc-cL)"/></g>'
          '<polygon points="911,300 796,500 1026,500" fill="#fff"/></svg>')
    pc = lambda cx, cy, col: '<div class="pc"%s><span>70<small>%%</small></span></div>' % pos(cx - 60, cy - 60, None, None, 'color:%s;' % col)
    return (topo('', 720, 470, 440, 150, 20, 30, 15, sx=1.3, amp=0.14, seed=9.0)
            + ttl('S14_T') + '<p class="lead">§S14_LEAD§</p>'
            + ''.join('<div class="num sm"%s><span class="n">§N%d§</span><h2 class="h">§EDIT§</h2><p class="t" style="width:420px">§S14_IT§</p></div>'
                      % (pos(73, y), i + 1) for i, y in enumerate((329, 449, 569)))
            + vn + ic('head', 'hd')
            + pc(911, 302, '#093224') + pc(796, 500, '#14694C') + pc(1026, 500, '#0D0D0D')
            + '<p class="at"%s>§ADD§</p><p class="at"%s>§ADD§</p><p class="at"%s>§ADD§</p>' % (pos(752, 253), pos(629, 486), pos(1097, 486))
            + '<p class="st"%s>§S14_ST§</p><p class="st"%s>§S14_ST§</p><p class="st"%s>§S14_ST§</p>' % (pos(811, 155), pos(696, 587), pos(926, 587)))


def s15():
    return (topo('', 900, 760, 380, 330, 26, 30, 15, sx=1.25, amp=0.16, seed=10.0)
            + ttl('S15_T') + '<p class="lead">§S14_LEAD§</p>'
            + '<div class="sq"%s>%s</div><div class="sq"%s>%s</div>' % (pos(88, 388), ic('cash'), pos(88, 536), ic('register'))
            + '<h2 class="rh"%s>§EDIT§</h2><h2 class="rh"%s>§EDIT§</h2>' % (pos(163, 382), pos(163, 531))
            + '<p class="t rt"%s>§S15_RT§</p><p class="t rt"%s>§S15_RT§</p>' % (pos(163, 426), pos(163, 574))
            + '<div class="pil"><b style="top:47px">292+</b><span style="top:93px">§EDIT§</span><b style="top:174px">873+</b><span style="top:220px">§EDIT§</span></div>'
            + '<img class="ph p1" src="%srec-1.jpg" alt="§ALT_MEET§">' % A
            + '<img class="ph p2" src="%srec-2.jpg" alt="§ALT_MEET§">' % A
            + '<div class="gc"%s><h2 class="h">§EDIT§</h2><p class="t">§S15_GC§</p></div>' % pos(803, 165, None, 161)
            + '<div class="gc"%s><h2 class="h">§EDIT§</h2><p class="t">§S15_GC§</p></div>' % pos(803, 490, None, 162))


def s16():
    cols = ['#093224', '#105840', '#189269', '#40DDA6']
    xs = [80, 356, 633, 909]
    parts = []
    for x, c in zip(xs, cols):
        parts.append('<polygon fill="%s" points="%d,326 %d,326 %d,368 %d,410 %d,410 %d,368"/>' % (c, x, x + 263, x + 290, x + 263, x, x + 27))
        sx = x + 248
        parts.append('<rect fill="%s" x="%d" y="409" width="13" height="118"/>' % (c, sx - 7))
        parts.append('<path d="M%d 527 V629 Q%d 655 %d 655 H%d" fill="none" stroke="#093224" stroke-width="2"/>' % (sx, sx, sx - 26, x + 42))
        parts.append('<circle cx="%d" cy="655" r="4" fill="#093224"/>' % (x + 42))
    rm = '<svg class="rm" viewBox="72 280 1136 390" aria-hidden="true">' + ''.join(parts) + '</svg>'
    icons = ['doc', 'pie', 'bars', 'boss']
    cir = ''.join('<div class="cir"%s>%s</div>' % (pos(x + 124 - 71, 297, None, None, 'color:%s;' % c), ic(i)) for x, c, i in zip(xs, cols, icons))
    txt = ''.join('<p class="t rt"%s>§S16_T2§</p><h2 class="rh"%s>§EDIT§</h2>' % (pos(x + 14, 473), pos(x + 1, 615)) for x in xs)
    return (topo('', 520, 330, 330, 60, 16, 40, 16, sx=1.3, amp=0.15, seed=11.0)
            + ttl('S16_T') + '<p class="lead">§LEAD_B§</p>' + rm + cir + txt)


def s17():
    cx, cy, r = 260, 260, 200   # إحداثيات داخل لوحة الحلقة (أعلاها 180 وبدايتها 440)

    def P(a, rr=r):
        t = math.radians(a)
        return cx + rr * math.sin(t), cy - rr * math.cos(t)

    def arc(a0, a1, col):
        x0, y0 = P(a0); x1, y1 = P(a1)
        return '<path d="M%.1f %.1f A%d %d 0 0 1 %.1f %.1f" fill="none" stroke="%s" stroke-width="22"/>' % (x0, y0, r, r, x1, y1, col)

    def knob(a, col, rot):
        x, y = P(a)
        return ('<circle cx="%.1f" cy="%.1f" r="27" fill="%s"/><g transform="translate(%.1f %.1f) rotate(%d) translate(-14 -14) scale(1.17)">%s</g>'
                % (x, y, col, x, y, rot, ICONS['arrow'].replace('<svg viewBox="0 0 24 24" ', '<svg width="24" height="24" viewBox="0 0 24 24" ')))
    ring = ('<svg class="ring" viewBox="0 0 520 520" aria-hidden="true">'
            '<circle cx="260" cy="260" r="250" fill="#fff" style="filter:drop-shadow(0 6px 18px rgb(0 0 0 / .08))"/>'
            + arc(15.4, 103.5, '#093224') + arc(103.5, 194.6, '#189269') + arc(194.6, 286.8, '#40DDA6')
            + knob(15.4, '#093224', 30) + knob(103.5, '#189269', 120) + knob(194.6, '#40DDA6', 200) + knob(286.8, '#40DDA6', 290)
            + '</svg>')
    lines = ('<div class="a"%s></div><div class="a"%s></div>' % (pos(849, 235, 116, 2, 'background:#093224;'), pos(959, 231, 10, 10, 'background:#093224;border-radius:50%;'))
             + '<div class="a"%s></div><div class="a"%s></div>' % (pos(935, 521, 30, 2, 'background:#189269;'), pos(959, 517, 10, 10, 'background:#189269;border-radius:50%;'))
             + '<div class="a"%s></div><div class="a"%s></div>' % (pos(434, 521, 31, 2, 'background:#189269;'), pos(429, 517, 10, 10, 'background:#189269;border-radius:50%;')))
    fl = lambda x, y, val, col, cls='': ('<div class="fl%s"%s><h2 class="h">§EDIT§</h2><div class="v" style="color:%s">%s</div><p class="t">§S17_TX§</p></div>'
                                         % (cls, pos(x, y), col, val))
    return (topo('', 1000, 800, 650, 330, 26, 40, 17, sx=1.1, amp=0.15, seed=12.0)
            + ring + ttl('S17_T') + '<p class="lead">§S17_LEAD§</p>' + ic('mail', 'env') + lines
            + fl(1000, 225, '§S17_V1§', '#093224') + fl(1000, 508, '§S17_V2§', '#189269') + fl(163, 508, '§S17_V3§', '#40DDA6', ' e'))


def s18():
    return (topo('', 640, 720, 220, 380, 24, 30, 16, sx=0.8, amp=0.17, seed=13.0)
            + ttl('S18_T') + '<p class="lead">§S18_LEAD§</p>'
            + ''.join('<div class="num sm"%s><span class="n">§N%d§</span><h2 class="h">§EDIT§</h2><p class="t" style="width:340px">§S18_IT§</p></div>'
                      % (pos(73, y), i + 1) for i, y in enumerate((384, 527)))
            + '<img class="ph p" src="%srisk.jpg" alt="§ALT_MEET§">' % A
            + '<div class="hl"><div class="ci">%s</div><p>§S18_HL§</p></div>' % ic('mega')
            + '<div class="gi"%s>%s</div><div class="gi"%s>%s</div>' % (pos(887, 137), ic('team'), pos(887, 511), ic('duo'))
            + '<p class="gt"%s>§S18_GT§</p><p class="gt"%s>§S18_GT§</p>' % (pos(998, 138), pos(998, 512)))


def s19():
    nc = lambda x, y, n: ('<div class="nc"%s><span class="nn">0%d</span><h2 class="h">§EDIT§</h2><p class="t">§S19_TX§</p></div>' % (pos(x, y), n))
    return ('<img class="ph p" src="%snext.jpg" alt="§ALT_OFFICE§">' % A
            + '<div class="bb"></div>' + ttl('S19_T') + '<p class="lead">§LEAD_A§</p>'
            + nc(84, 290, 1) + nc(493, 292, 2) + nc(85, 486, 3) + nc(494, 486, 4)
            + '<div class="bd">%s<span>§ADD§</span></div>' % ic('chat'))


SLIDES = [s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8(), s9(),
          '<div class="sw">' + swot('S', 'swot-s', 'SW_S') + '</div>',
          '<div class="sw">' + swot('W', 'swot-w', 'SW_W') + '</div>',
          '<div class="sw">' + swot('O', 'swot-o', 'SW_O') + '</div>',
          '<div class="sw">' + swot('T', 'swot-t', 'SW_T4') + '</div>',
          s14(), s15(), s16(), s17(), s18(), s19()]

EN_SAMPLE = 'This is a sample text. Insert your desired text here.'
STR = {
    'en': {
        'EDIT': 'Edit Text Here', 'ADD': 'Add Text', 'SHORT': EN_SAMPLE,
        'N1': '01.', 'N2': '02.', 'N3': '03.', 'N4': '04.',
        'LEAD_A': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here.',
        'LEAD_B': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text. Insert your text here. This is a sample text. Insert your desired text here.',
        'ALT_COVER': 'Smiling consultant with crossed arms', 'ALT_OFFICE': 'Modern office overlooking the city', 'ALT_MEET': 'Business team meeting',
        'S1_B1': 'Management', 'S1_B2': 'Consulting', 'S1_PT': 'PRESENTATION TEMPLATE',
        'S1_PD': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your text here.',
        'S1_STAT': '2.5k', 'S1_LOGO': 'YOUR COMPANY<br>LOGO HERE',
        'S2_T': 'Agenda',
        'S3_T': 'Executive<br>Summary <span class="lt">Slide</span>',
        'S3_C1': 'This is a sample text. Insert your desired text here. You can add text. This is a sample text.',
        'S3_C2': 'This is a sample text. Insert your desired text here. You can add text. This is a sample',
        'S4_FOOT': 'MANAGEMENT CONSULTING PRESENTATION TEMPLATE', 'S4_T': 'Company Overview',
        'S4_LEAD': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text.',
        'S4_CT': 'This is a sample text. Insert your desired text here. You can add text. This is a sample text. Insert your text here.',
        'S4_COL': 'This is a sample text. Insert your desired text here. You can add text.',
        'S5_T': 'Problem<br>Statement',
        'S5_LEAD': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text. Insert your text here.',
        'S5_Q': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your',
        'S5_BX': 'This is a sample text. Insert your text here. You can add text. This is a sample text.',
        'S6_T': 'Project Objectives <span class="lt">Slide</span>',
        'S6_T_': '', 'S6_T2': '',
        'S7_T': 'Methodology <span class="lt">Slide</span>',
        'S7_LEAD': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text.',
        'S7_ET': 'This is a sample text. Insert your desired text here. You can add text.',
        'S7_DC': 'This is a sample text. Insert your desired text here. You can add text.',
        'S8_T': 'Market &amp;<br>Industry Analysis', 'S8_V1': '$45', 'S8_V2': '$98', 'S8_DH': 'Edti Text Here', 'S8_PC': '87%',
        'S8_L1': 'This is a sample text', 'S8_L2': 'Insert your text here', 'S8_L3': 'You can add sample text', 'S8_L4': 'Insert your text here.',
        'S8_G1': 'Paid Ads', 'S8_G2': 'Social Media', 'S8_G3': 'SEO',
        'S9_T': 'Internal Analysis <span class="lt">Slide</span>',
        'S9_TT': '',
        'SW_T': 'SWOT Analysis <span class="lt">Slide</span>',
        'SW_LEAD': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text. Insert your text here.',
        'SW_S': 'Strengths', 'SW_W': 'Weaknesses', 'SW_O': 'Opportunities', 'SW_T4': 'Threats',
        'SW_L1': 'This is a sample text. Insert your desired text here', 'SW_L2': 'Insert your desired text here. You can add sample text', 'SW_L3': 'Insert your sample text here. This is a sample text',
        'SW_IT': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
        'S14_T': 'Key Findings<br>&amp; Insights <span class="lt">Slide</span>',
        'S14_LEAD': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
        'S14_IT': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
        'S14_ST': 'This is a<br>sample text.',
        'S15_T': 'Strategic<br>Recommendations',
        'S15_RT': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'S15_GC': 'This is a sample text. Insert your desired text here. You can add text.',
        'S16_T': 'Implementation Roadmap <span class="lt">Slide</span>',
        'S16_TX': '',
        'S17_T': 'Financial Impact<br>&amp; ROI <span class="lt">Slide</span>',
        'S17_LEAD': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your sample text here. This is a sample text.',
        'S17_T_': '', 'S17_V1': '$890,000', 'S17_V2': '$415,000', 'S17_V3': '$770,000',
        'S18_T': 'Risk Assessment<br>&amp; Mitigation',
        'S18_LEAD': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text. Insert your text here.',
        'S18_IT': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'S18_HL': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'S18_GT': 'This is a sample text. Insert your desired text here. You can add text.',
        'S19_T': 'Next Steps <span class="lt">Slide</span>',
        'S19_T_': '',
    },
}
# نصوص مشتركة بين عدة شرائح
STR['en'].update({
    'S6_T_': 'This is a sample text. Insert your text here. You can add text. This is a sample text.',
    'S9_TT': 'This is a sample text. Insert your desired text here. You can add text.',
    'S16_TX': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
    'S17_T_': 'This is a sample text. Insert your desired text here.',
    'S19_T_': 'This is a sample text. Insert your desired text here. You can add sample text. This is a sample text.',
})

AR_SAMPLE = 'هذا نص توضيحي. أدرج النص المطلوب هنا.'
STR['ar'] = {
    'EDIT': 'حرّر النص هنا', 'ADD': 'أضف نصًا', 'SHORT': AR_SAMPLE,
    'N1': '01.', 'N2': '02.', 'N3': '03.', 'N4': '04.',
    'LEAD_A': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك التوضيحي هنا.',
    'LEAD_B': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي. أدرج نصك هنا. هذا نص توضيحي. أدرج النص المطلوب هنا.',
    'ALT_COVER': 'مستشار مبتسم يعقد ذراعيه', 'ALT_OFFICE': 'مكتب حديث يطل على المدينة', 'ALT_MEET': 'اجتماع فريق عمل',
    'S1_B1': 'الاستشارات', 'S1_B2': 'الإدارية', 'S1_PT': 'قالب عرض تقديمي',
    'S1_PD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك هنا.',
    'S1_STAT': '<bdi dir="ltr">2.5k</bdi>', 'S1_LOGO': 'شعار شركتك<br>هنا',
    'S2_T': 'جدول الأعمال',
    'S3_T': '<span class="lt">شريحة</span> الملخص<br>التنفيذي',
    'S3_C1': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص. هذا نص توضيحي.',
    'S3_C2': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص. هذا نص',
    'S4_FOOT': 'قالب عرض تقديمي للاستشارات الإدارية', 'S4_T': 'نظرة عامة على الشركة',
    'S4_LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي.',
    'S4_CT': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص. هذا نص توضيحي. أدرج نصك هنا.',
    'S4_COL': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص.',
    'S5_T': 'بيان<br>المشكلة',
    'S5_LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي. أدرج نصك هنا.',
    'S5_Q': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج',
    'S5_BX': 'هذا نص توضيحي. أدرج نصك هنا. يمكنك إضافة نص. هذا نص توضيحي.',
    'S6_T': '<span class="lt">شريحة</span> أهداف المشروع',
    'S6_T_': 'هذا نص توضيحي. أدرج نصك هنا. يمكنك إضافة نص. هذا نص توضيحي.', 'S6_T2': '',
    'S7_T': '<span class="lt">شريحة</span> المنهجية',
    'S7_LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي.',
    'S7_ET': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص.',
    'S7_DC': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص.',
    'S8_T': 'تحليل السوق<br>والقطاع', 'S8_V1': '<bdi dir="ltr">$45</bdi>', 'S8_V2': '<bdi dir="ltr">$98</bdi>', 'S8_DH': 'حرّر النص هنا',
    'S8_PC': '<bdi dir="ltr">87%</bdi>',
    'S8_L1': 'هذا نص توضيحي', 'S8_L2': 'أدرج نصك هنا', 'S8_L3': 'يمكنك إضافة نص توضيحي', 'S8_L4': 'أدرج نصك هنا.',
    'S8_G1': 'الإعلانات المدفوعة', 'S8_G2': 'وسائل التواصل', 'S8_G3': 'تحسين البحث',
    'S9_T': '<span class="lt">شريحة</span> التحليل الداخلي',
    'S9_TT': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص.',
    'SW_T': '<span class="lt">شريحة</span> تحليل سوات',
    'SW_LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي. أدرج نصك هنا.',
    'SW_S': 'نقاط القوة', 'SW_W': 'نقاط الضعف', 'SW_O': 'الفرص', 'SW_T4': 'التهديدات',
    'SW_L1': 'هذا نص توضيحي. أدرج النص المطلوب هنا', 'SW_L2': 'أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي', 'SW_L3': 'أدرج نصك التوضيحي هنا. هذا نص توضيحي',
    'SW_IT': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
    'S14_T': '<span class="lt">شريحة</span> أبرز النتائج<br>والرؤى',
    'S14_LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
    'S14_IT': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
    'S14_ST': 'هذا نص<br>توضيحي.',
    'S15_T': 'التوصيات<br>الاستراتيجية',
    'S15_RT': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
    'S15_GC': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص.',
    'S16_T': '<span class="lt">شريحة</span> خارطة طريق التنفيذ',
    'S16_TX': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
    'S17_T': 'الأثر المالي<br>والعائد على الاستثمار',
    'S17_LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك التوضيحي هنا. هذا نص توضيحي.',
    'S17_T_': AR_SAMPLE, 'S17_V1': '<bdi dir="ltr">$890,000</bdi>', 'S17_V2': '<bdi dir="ltr">$415,000</bdi>', 'S17_V3': '<bdi dir="ltr">$770,000</bdi>',
    'S18_T': 'تقييم المخاطر<br>والحد منها',
    'S18_LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي. أدرج نصك هنا.',
    'S18_IT': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
    'S18_HL': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
    'S18_GT': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص.',
    'S19_T': '<span class="lt">شريحة</span> الخطوات التالية',
    'S19_T_': 'هذا نص توضيحي. أدرج النص المطلوب هنا. يمكنك إضافة نص توضيحي. هذا نص توضيحي.',
}

# ربط أسماء الرموز المستخدمة في الشرائح بالنصوص المشتركة
for lang in ('en', 'ar'):
    d = STR[lang]
    d['S6_T'], d['S6_TX'] = d['S6_T'], d['S6_T_']
    d['S9_TX'] = d['S9_TT']
    d['S16_T2'] = d['S16_TX']
    d['S17_TX'] = d['S17_T_']
    d['S19_TX'] = d['S19_T_']

JSON_BLOCKS = {
    'chart-data': {
        'xMax': 12, 'yMax': 120, 'ticks': [0, 2, 4, 6, 8, 10, 12],
        'series': [
            {'name': 'A', 'color': '#22BF8A', 'points': [[1, 31], [2, 71], [3.5, 20], [5, 41], [7, 40], [9, 50], [10, 61], [11, 36], [12, 31]]},
            {'name': 'B', 'color': '#093224', 'points': [[1, 11], [4, 52], [5, 20], [6, 51], [7, 31], [7.7, 25], [9, 100], [10.2, 17], [12, 41]]},
        ],
    },
    'chart-data-2': {
        'value': 87, 'start': 343,
        'segments': [
            {'name': 'Social Media', 'value': 32, 'color': '#093224', 'explode': 7},
            {'name': 'SEO', 'value': 15, 'color': '#22BF8A'},
            {'name': 'Other', 'value': 15, 'color': '#D7EBD0'},
            {'name': 'Paid Ads', 'value': 38, 'color': '#14694C'},
        ],
    },
}

EXTRA_SCRIPT = """  // رسما شريحة تحليل السوق: خطّان من chart-data وحلقة من chart-data-2؛ الفئة الأولى في جهة البداية
  (function () {
    var NS = 'http://www.w3.org/2000/svg';
    function el(t, a, p) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
    var d = JSON.parse(document.getElementById('chart-data').textContent), svg = document.getElementById('mc-line');
    if (svg) {
      var x0 = 31, x1 = 557, y0 = 266, y1 = 66;   // إحداثيات داخل البطاقة (أعلاها 342 وبدايتها 64)
      var X = function (v) { var x = x0 + (x1 - x0) * v / d.xMax; return RTL ? 600 - x : x; };
      var Y = function (v) { return y0 - (y0 - y1) * v / d.yMax; };
      for (var g = 1; g <= 6; g++) el('line', { x1: x0, x2: x1, y1: Y(g * 20), y2: Y(g * 20), stroke: '#EDEDED', 'stroke-width': 1, transform: RTL ? 'translate(12 0)' : '' }, svg);
      el('line', { x1: x0, x2: x1, y1: y0, y2: y0, stroke: '#D0D0D0', 'stroke-width': 1, transform: RTL ? 'translate(12 0)' : '' }, svg);
      d.ticks.forEach(function (t) {
        el('line', { x1: X(t), x2: X(t), y1: y0, y2: y0 + 5, stroke: '#D0D0D0' }, svg);
        var tx = el('text', { x: X(t), y: y0 + 30, 'text-anchor': 'middle' }, svg); tx.textContent = t;
      });
      d.series.forEach(function (s) {
        var pts = s.points.map(function (p) { return X(p[0]) + ',' + Y(p[1]); }).join(' ');
        el('polyline', { points: pts, fill: 'none', stroke: s.color, 'stroke-width': 3, 'stroke-linejoin': 'round' }, svg);
        s.points.forEach(function (p) { el('circle', { cx: X(p[0]), cy: Y(p[1]), r: 4.5, fill: s.color }, svg); });
      });
    }
    var dn = JSON.parse(document.getElementById('chart-data-2').textContent), ds = document.getElementById('mc-donut');
    if (ds) {
      var cx = RTL ? 525 - 145 : 145, cy = 163, ro = 101, ri = 62, tot = 0, a = dn.start;
      dn.segments.forEach(function (s) { tot += s.value; });
      function pt(ang, r, ox, oy) { var t = (RTL ? -ang : ang) * Math.PI / 180; return [cx + ox + r * Math.sin(t), cy + oy - r * Math.cos(t)]; }
      dn.segments.forEach(function (s) {
        var sw = s.value / tot * 360, mid = a + sw / 2, e = s.explode || 0;
        var tm = (RTL ? -mid : mid) * Math.PI / 180, ox = e * Math.sin(tm), oy = -e * Math.cos(tm);
        var p0 = pt(a, ro, ox, oy), p1 = pt(a + sw, ro, ox, oy), p2 = pt(a + sw, ri, ox, oy), p3 = pt(a, ri, ox, oy), lg = sw > 180 ? 1 : 0, f = RTL ? 0 : 1;
        el('path', { d: 'M' + p0 + ' A' + ro + ',' + ro + ' 0 ' + lg + ' ' + f + ' ' + p1 + ' L' + p2 + ' A' + ri + ',' + ri + ' 0 ' + lg + ' ' + (1 - f) + ' ' + p3 + 'Z', fill: s.color }, ds);
        a += sw;
      });
    }
  })();"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '💼',
    'name': 'الاستشارات الإدارية', 'nameEn': 'Management Consulting',
    'description': '19 شريحة استشارية: الملخص، الشركة، المشكلة، الأهداف، المنهجية، السوق، سوات، التوصيات، الخارطة، الأثر المالي، المخاطر',
    'descriptionEn': '19 consulting slides: summary, company, problem, goals, method, market, SWOT, recommendations, roadmap, ROI, risks',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover', 'needsData': True},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary'},
        {'title': 'نظرة عامة على الشركة', 'titleEn': 'Company Overview'},
        {'title': 'بيان المشكلة', 'titleEn': 'Problem Statement'},
        {'title': 'أهداف المشروع', 'titleEn': 'Project Objectives'},
        {'title': 'المنهجية', 'titleEn': 'Methodology', 'needsData': True},
        {'title': 'تحليل السوق والقطاع', 'titleEn': 'Market & Industry Analysis', 'needsData': True},
        {'title': 'التحليل الداخلي', 'titleEn': 'Internal Analysis'},
        {'title': 'سوات: نقاط القوة', 'titleEn': 'SWOT: Strengths'},
        {'title': 'سوات: نقاط الضعف', 'titleEn': 'SWOT: Weaknesses'},
        {'title': 'سوات: الفرص', 'titleEn': 'SWOT: Opportunities'},
        {'title': 'سوات: التهديدات', 'titleEn': 'SWOT: Threats'},
        {'title': 'أبرز النتائج والرؤى', 'titleEn': 'Key Findings & Insights', 'needsData': True},
        {'title': 'التوصيات الاستراتيجية', 'titleEn': 'Strategic Recommendations', 'needsData': True},
        {'title': 'خارطة طريق التنفيذ', 'titleEn': 'Implementation Roadmap'},
        {'title': 'الأثر المالي والعائد على الاستثمار', 'titleEn': 'Financial Impact & ROI', 'needsData': True},
        {'title': 'تقييم المخاطر والحد منها', 'titleEn': 'Risk Assessment & Mitigation'},
        {'title': 'الخطوات التالية', 'titleEn': 'Next Steps'},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور وغيّر النصوص والأرقام فقط؛ '
              'رسم الخطين في شريحة تحليل السوق من كتلة chart-data والحلقة من chart-data-2، فعدّل القيم فيهما لا في الرسم.'),
}
