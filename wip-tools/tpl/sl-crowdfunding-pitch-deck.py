# -*- coding: utf-8 -*-
# نموذج «عرض التمويل الجماعي»: خمس عشرة شريحة بهوية خضراء مزرقّة (غلاف، المشكلة، المنتج، لماذا الآن، عرض حي، الداعم المستهدف،
# حجم السوق، المشهد التنافسي، الاستراتيجية، مستويات المكافآت، خطة التسويق، الفريق، الميزانية، المخاطر، المطلوب).
KEY = 'sl-crowdfunding-pitch-deck'
TITLE = {'ar': 'عرض التمويل الجماعي', 'en': 'Crowdfunding Pitch Deck'}
COMMENT = ('نموذج «عرض التمويل الجماعي»: خلفية فاتحة بزخارف حلقية باهتة، لوحات خضراء مزرقّة بزوايا مدوّرة، بطاقات بيضاء بحدود '
           'تتلاشى للأسفل، أرقام كبيرة متدرّجة، شبكات نقاط صغيرة، صور فوتوغرافية مقصوصة، وحلقة ميزانية SVG من كتلة chart-data.')
VARS = ('--ink: #10231D; --accent: #038D80; --teal: #038D80; --teal-2: #13B8A7; --deep: #01473F; --navy: #0F172A; '
        '--orange: #FB923C; --gray: #595959; --ice: #E5F2F1; --blob: #EAF4F3; --bg: #F7FBFA;')

A = '/templates/freeform/sl-crowdfunding-pitch-deck/assets/'


def S(x, y, w=None, h=None, extra=''):
    """موضع مطلق بإحداثيات الأصل (x من جهة البداية)."""
    st = 'top:%spx;inset-inline-start:%spx;' % (y, x)
    if w is not None: st += 'width:%spx;' % w
    if h is not None: st += 'height:%spx;' % h
    return ' style="%s%s"' % (st, extra)


# ---------- الشكل الحلقي (شعار مجرد وزخرفة الخلفية) ----------
def rr(x, y, w, h, r):
    return ('M%g,%g H%g A%g,%g 0 0 1 %g,%g V%g A%g,%g 0 0 1 %g,%g H%g A%g,%g 0 0 1 %g,%g V%g A%g,%g 0 0 1 %g,%g Z'
            % (x + r, y, x + w - r, r, r, x + w, y + r, y + h - r, r, r, x + w - r, y + h, x + r, r, r, x, y + h - r, y + r, r, r, x + r, y))


RING_D = rr(4, 6, 92, 88, 34) + ' ' + rr(23, 24, 54, 52, 18)


def ring(cls, x, y, w, h, rot=0):
    """زخرفة حلقية باهتة: svg بموضع مطلق، تُعكس في العربية."""
    return ('<svg class="deco %s" viewBox="0 0 100 100" preserveAspectRatio="none"%s aria-hidden="true"><path fill-rule="evenodd" d="%s" transform="rotate(%g 50 50)"/></svg>'
            % (cls, S(x, y, w, h), RING_D, rot))


LOGO = '<svg viewBox="0 0 100 100" aria-hidden="true"><path fill-rule="evenodd" fill="currentColor" d="%s" transform="rotate(-8 50 50)"/></svg>' % (rr(6, 4, 88, 92, 30) + ' ' + rr(24, 24, 52, 52, 16))


def dots(x, y, cols=3, rows=3, cls=''):
    return '<div class="dots %s"%s aria-hidden="true">%s</div>' % (cls, S(x, y, extra='grid-template-columns:repeat(%d,13px);' % cols), '<i></i>' * (cols * rows))


# ---------- الأيقونات (24×24) ----------
def I(body, stroke=False):
    if stroke:
        return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % body
    return '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">%s</svg>' % body


ICONS = {
    'sad': I('<circle cx="12" cy="12" r="9.5"/><path d="M6.8 9.6c.9.9 2.2.9 3 0M14.2 9.6c.9.9 2.2.9 3 0"/><path d="M8.2 17.6c.4-2.4 1.8-3.6 3.8-3.6s3.4 1.2 3.8 3.6z" fill="currentColor"/>', True),
    'gantt': I('<path d="M3 3v18h18" stroke-width="2"/><path d="M6.5 6.5h5M10 10h5M13 13.5h5M15.5 17h5" stroke-width="2"/>', True),
    'eyescan': I('<path d="M2.5 7V4.5H6M18 4.5h3.5V7M21.5 17v2.5H18M6 19.5H2.5V17" stroke-width="1.8"/><path d="M1.5 12h21" stroke-width="1.6"/><path d="M5 12c2-3.2 4.3-4.6 7-4.6s5 1.4 7 4.6c-2 3.2-4.3 4.6-7 4.6S7 15.2 5 12z" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="2.6" fill="#fff" stroke="none"/><circle cx="12" cy="12" r="1.3" fill="currentColor" stroke="none"/>', True),
    'inboxx': I('<path d="M2 12h5.5l1.5 2.5h6l1.5-2.5H22v8H2z"/><path d="M4 12l2-5h6v2H7.4L6.2 12zM20 12l-.9-2.4 1.8-.7L22 12z"/><circle cx="18" cy="5.5" r="4.3"/><path d="M16.3 3.8l3.4 3.4M19.7 3.8l-3.4 3.4" stroke="#E5F2F1" stroke-width="1.4" stroke-linecap="round"/>'),
    'present': I('<path d="M2.5 4h19M4 4v11.5h16V4M12 15.5V19M12 19l-4 3.5M12 19l4 3.5M12 1.5V4" stroke-width="1.8"/><path d="M10 7.2v5.6l4.6-2.8z" fill="currentColor"/>', True),
    'notes': I('<path d="M3 7.5l9-1.6 1.4 8.4-4.8 3.8-3.6.6z"/><path d="M7.5 8.5l8.6-.4.4 9.3-4.3 4.2-4.3.2z" fill="#fff"/><path d="M12.2 21.8l.1-4.3 4.2-.1"/><path d="M15.5 4.5l3.5 3.5M17.2 6.2l-3.2 3.2M17.3 2.8l3.9 3.9-1.8.8-2.9-2.9z" stroke-width="1.8"/>', True),
    'smile': I('<circle cx="12" cy="12" r="9.5"/><circle cx="8.8" cy="9.6" r="1"/><circle cx="15.2" cy="9.6" r="1"/><path d="M7.8 14c1 1.8 2.4 2.6 4.2 2.6s3.2-.8 4.2-2.6"/>', True),
    'masks': I('<path d="M10 2.5c2.6 1.4 5.8 1.6 8.5 1 .9 4.8-.3 9-3.6 10.6C11.6 13 9.4 9 10 2.5z"/><path d="M2.5 9.5c2.6-.6 5.6-1.7 7.6-3.6 2.9 3.6 3.3 8 .8 10.6-3.3 1.9-6.9-.8-8.4-7z"/><circle cx="12.7" cy="6.4" r=".9" fill="#038D80"/><circle cx="16.1" cy="6.1" r=".9" fill="#038D80"/><path d="M12.8 9.4c1.1.8 2.4.8 3.4-.2" stroke="#038D80" stroke-width="1" fill="none"/><circle cx="5.3" cy="10.6" r=".9" fill="#038D80"/><circle cx="8.3" cy="9.2" r=".9" fill="#038D80"/><path d="M6 14.3c.8-1.3 2-1.8 3.3-1.4" stroke="#038D80" stroke-width="1" fill="none"/>'),
    'batter': I('<circle cx="11.5" cy="4.6" r="1.9"/><path d="M15.5 1.5l-3.2 5.3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><path d="M10 7.2h3l.8 6.4-1.6.3 1.3 8.4h-1.8l-1.6-7.2-1.1 7.2H7.2l1.6-8.8-1.6.4z"/>'),
    'heartc': I('<circle cx="12" cy="12" r="10.5"/><path d="M12 17.3l-4.3-4.1C6.2 11.8 6.3 9.4 8 8.5c1.4-.7 2.9-.2 4 1.2 1.1-1.4 2.6-1.9 4-1.2 1.7.9 1.8 3.3.3 4.7z" fill="#038D80"/>'),
    'swim': I('<circle cx="17.5" cy="8.6" r="2"/><path d="M6.5 11.3l5-3.4 4.6 4.7-2.9 1.7-2-2-3.3 2.2z"/><path d="M1.5 16.5c1.5 0 2-.9 3.5-.9s2 .9 3.5.9 2-.9 3.5-.9 2 .9 3.5.9 2-.9 3.5-.9 2 .9 3.5.9" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M1.5 19.5c1.5 0 2-.9 3.5-.9s2 .9 3.5.9 2-.9 3.5-.9 2 .9 3.5.9 2-.9 3.5-.9 2 .9 3.5.9" fill="none" stroke="currentColor" stroke-width="1.4"/>'),
    'coins': I('<ellipse cx="9" cy="6" rx="6" ry="2.4"/><path d="M3 6v2.6c0 1.3 2.7 2.4 6 2.4s6-1.1 6-2.4V6M3 8.6v2.6C3 12.5 5.7 13.6 9 13.6"/><ellipse cx="15" cy="13.6" rx="6" ry="2.4"/><path d="M9 13.6v2.6c0 1.3 2.7 2.4 6 2.4s6-1.1 6-2.4v-2.6M9 16.2v2.6c0 1.3 2.7 2.4 6 2.4s6-1.1 6-2.4v-2.6"/>', True),
    'calendar': I('<rect x="3" y="4.5" width="18" height="16.5" rx="1.5"/><path d="M3 9h18M7.5 2.5v4M16.5 2.5v4M3 13h18M3 17h18M9 9v12M15 9v12" stroke-width="1.5"/>', True),
    'target': I('<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4.4"/><circle cx="12" cy="12" r="1.3" fill="currentColor"/><path d="M12 1.5v5M12 17.5v5M1.5 12h5M17.5 12h5"/>', True),
    'code': I('<rect x="2.5" y="3.5" width="19" height="17" rx="1.2"/><path d="M2.5 7.5h19M15.5 5.5h.01M17.5 5.5h.01M19.3 5.5h.01M9.2 11l-2.6 2.6 2.6 2.6M14.8 11l2.6 2.6-2.6 2.6M12.9 10.2l-1.8 7"/>', True),
    'boxopen': I('<path d="M12 9.5l-8-3.2L12 3l8 3.3z"/><path d="M3.3 7.2l8.2 3.3v10.7l-8.2-3.6z"/><path d="M20.7 7.2l-8.2 3.3v10.7l8.2-3.6z"/><path d="M3.8 6.4L1 9.4l8.3 3.4 2.2-2.6zM20.2 6.4l2.8 3-8.3 3.4-2.2-2.6z" opacity=".75"/><path d="M15 16.5h2.5v2H15z" fill="#E5F2F1"/>'),
    'atom': I('<ellipse cx="12" cy="12" rx="10" ry="4"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(120 12 12)"/><circle cx="12" cy="12" r="1.8" fill="currentColor"/>', True),
    'flask': I('<path d="M9.5 9.5h5V12l4.6 7.4c.6 1-.1 2.1-1.2 2.1H6.1c-1.1 0-1.8-1.1-1.2-2.1L9.5 12z"/><rect x="9" y="8" width="6" height="1.8" rx=".4"/><circle cx="11.5" cy="5.6" r="1"/><circle cx="13.4" cy="3.1" r=".8"/><circle cx="10.6" cy="2" r=".6"/><path d="M7.4 16.3h9.2" stroke="#1E9A8D" stroke-width="1.2"/>'),
    'cube': I('<path d="M12 2.5l9 4.6-9 4.6-9-4.6z"/><path d="M2.6 8.2l8.8 4.5v9.8L2.6 18z"/><path d="M21.4 8.2l-8.8 4.5v9.8l8.8-4.5z" opacity=".8"/><path d="M7.2 4.8l9 4.6v3.2" fill="none" stroke="#E5F2F1" stroke-width="1.1"/>'),
    'feet': I('<path d="M7.2 3c2.1 0 3 2.3 2.8 5.2-.1 2.1-.7 3.4-.9 4.8H5.3C5 11.3 4.4 9.5 4.4 7.6 4.4 4.9 5.4 3 7.2 3z"/><path d="M5.4 14.4h3.6c.2 1.2.1 2.8-1.6 3.1-1.7.3-2.1-1.6-2-3.1z"/><path d="M16.8 6.8c-2.1 0-3 2.3-2.8 5.2.1 2.1.7 3.4.9 4.8h3.8c.3-1.7.9-3.5.9-5.4 0-2.7-1-4.6-2.8-4.6z"/><path d="M18.6 18.2H15c-.2 1.2-.1 2.8 1.6 3.1 1.7.3 2.1-1.6 2-3.1z"/>'),
    'userplus': I('<circle cx="10" cy="7" r="4.2"/><path d="M2 20.5c0-4.4 3.6-7.6 8-7.6 1.6 0 3 .4 4.2 1.1A5.6 5.6 0 0 0 13 20.5z"/><circle cx="18.2" cy="18" r="4.6" fill="#fff" stroke="currentColor" stroke-width="1.2"/><path d="M18.2 15.6v4.8M15.8 18h4.8" stroke="#038D80" stroke-width="1.6" stroke-linecap="round"/>'),
    'warn': I('<path d="M12 2.5l10.5 18.5H1.5z"/><path d="M12 9v6" stroke="#E5F2F1" stroke-width="2.2" stroke-linecap="round"/><circle cx="12" cy="18.2" r="1.3" fill="#E5F2F1"/>'),
    'nohand': I('<path d="M8 21c-2-1-3.6-3.4-4.3-6.4l-1-3.5c-.3-1 .9-1.6 1.6-.8l2 2.4V5.3c0-.9 1.4-.9 1.4 0V11h.6V3.6c0-.9 1.4-.9 1.4 0V11h.6V4.3c0-.9 1.4-.9 1.4 0V11h.6V6c0-.9 1.4-.9 1.4 0v8c0 4.3-2 6.4-4.8 7z"/><path d="M3 21L19.5 4.5" stroke="#E5F2F1" stroke-width="3.2"/><path d="M3 21L19.5 4.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>'),
    'trix': I('<path d="M12 2.5l10.5 18.5H1.5z"/><path d="M9.5 12.4l5 5M14.5 12.4l-5 5" stroke="#E5F2F1" stroke-width="1.8" stroke-linecap="round"/>'),
    'route': I('<path d="M17.5 2.2a3.3 3.3 0 0 1 3.3 3.3c0 2.2-3.3 5.5-3.3 5.5s-3.3-3.3-3.3-5.5a3.3 3.3 0 0 1 3.3-3.3z"/><circle cx="17.5" cy="5.5" r="1.1" fill="#2BA095"/><path d="M5.5 11a3 3 0 0 1 3 3c0 2-3 5-3 5s-3-3-3-5a3 3 0 0 1 3-3z"/><circle cx="5.5" cy="14" r="1" fill="#2BA095"/><path d="M17.5 12.5c-.8 1-3.2.9-4.4 1.6-1.6 1 0 2.4-.6 3.7-.6 1.4-2.6 2-4.6 2.2" fill="none" stroke="currentColor" stroke-width="1.4" stroke-dasharray="1.3 1.6" stroke-linecap="round"/>'),
    'compass': I('<circle cx="12" cy="12" r="9.5" stroke-width="2"/><path d="M15.8 8.2l-2 5.6-5.6 2 2-5.6z" fill="currentColor"/>', True),
    'puzzle': I('<path d="M4 7.5h4.2c-.6-.8-.8-1.4-.8-2a2.6 2.6 0 0 1 5.2 0c0 .6-.2 1.2-.8 2H16v4.2c.8-.6 1.4-.8 2-.8a2.6 2.6 0 0 1 0 5.2c-.6 0-1.2-.2-2-.8V20H11.8c.6-.8.8-1.4.8-2a2.6 2.6 0 0 0-5.2 0c0 .6.2 1.2.8 2H4v-4.2c.8.6 1.4.8 2 .8a2.6 2.6 0 0 0 0-5.2c-.6 0-1.2.2-2 .8z" transform="rotate(-20 12 12)"/>'),
    'rocket': I('<path d="M20.8 3.2c-4.6-.2-8.4 1.6-11 5.4L6.4 8.4 3 11.8l3.6.9 4.7 4.7.9 3.6 3.4-3.4-.2-3.4c3.8-2.6 5.6-6.4 5.4-11z"/><circle cx="15.6" cy="8.4" r="1.7" fill="#E08A4A"/><path d="M5.6 15.2c-1.4.6-2.3 2.2-2.4 5.2 3-.1 4.6-1 5.2-2.4z"/>'),
    'heartbeat': I('<path d="M12 20.5l-7.6-7.3C1.8 10.7 2 6.6 5 5c2.4-1.3 5.1-.5 7 2 1.9-2.5 4.6-3.3 7-2 3 1.6 3.2 5.7.6 8.2z"/><path d="M4 12.2h4.3l1.4-2.6 2 5 1.8-3.6 1 1.2H20" fill="none" stroke="#2BA095" stroke-width="1.5" stroke-linejoin="round"/>'),
    'yoga': I('<circle cx="12" cy="4.2" r="2.2"/><path d="M9.2 7.6h5.6l3.8 5.2-1.3 1-3.1-3.2v3.8l3.6 1.3c1.6.6 1.3 2.5-.4 2.5H6.6c-1.7 0-2-1.9-.4-2.5l3.6-1.3v-3.8l-3.1 3.2-1.3-1z"/><path d="M3 19.5c3 1.4 6 2 9 2s6-.6 9-2" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/>'),
}


def ic(name, cls='icn', x=None, y=None):
    pos = S(x, y) if x is not None else ''
    return '<div class="%s"%s>%s</div>' % (cls, pos, ICONS[name])


STYLE = """  /* الأساس: خلفية فاتحة؛ كل كتلة بموضع مطلق بإحداثيات الأصل */
  .frame > * { position: absolute; margin: 0; }
  .frame p, .frame h1, .frame h2 { margin: 0; }
  .deco { position: absolute; fill: var(--blob); }
  .deco.w { fill: rgb(255 255 255 / .09); } .deco.nv { fill: #1A2333; } .deco.lt { fill: rgb(255 255 255 / .07); }
  html[dir="rtl"] .deco { transform: scaleX(-1); }
  .dots { display: grid; gap: 7px; } .dots i { width: 13px; height: 13px; border: 1.6px solid #7FC9BF; border-radius: 4px; }
  .dots.w i { border-color: rgb(255 255 255 / .55); }
  .kick { top: 56px; inset-inline-start: 98px; font-size: 20px; line-height: 24px; font-weight: 700; color: var(--teal); text-transform: uppercase; letter-spacing: .1px; }
  .ttl { top: 58px; inset-inline-start: 98px; font-size: 62px; line-height: 74px; font-weight: 700; color: var(--ink); letter-spacing: -1.6px; white-space: nowrap; }
  .sub { top: 137px; inset-inline-start: 98px; font-size: 23px; line-height: 30px; font-weight: 400; color: var(--teal); white-space: nowrap; }
  .p { font-size: 19.5px; line-height: 25.5px; color: var(--gray); font-weight: 400; }
  .h { font-size: 24px; line-height: 30px; font-weight: 700; color: var(--ink); }
  .wt { color: #fff !important; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-weight: 800; font-size: 58px; }
  html[lang="ar"] .p { font-size: 19px; line-height: 27px; }
  html[lang="ar"] .kick { letter-spacing: 0; }
  .icn svg { width: 100%; height: 100%; display: block; }
  .circ { border-radius: 50%; background: var(--ice); color: var(--teal); display: grid; place-items: center; }
  .circ svg { width: 50%; height: 50%; }
  .circ.wt { background: rgb(255 255 255 / .12); }
  /* أرقام كبيرة بتدرّج يتلاشى للأسفل */
  .gnum { font-size: 92px; line-height: 92px; font-weight: 800; letter-spacing: -2px; background: linear-gradient(180deg, #86CDC4 8%, rgb(255 255 255 / 0) 88%); -webkit-background-clip: text; background-clip: text; color: transparent; }
  .gnum.on { background-image: linear-gradient(180deg, rgb(255 255 255 / .55) 8%, rgb(255 255 255 / 0) 88%); }
  /* بطاقة بيضاء بحد أخضر يتلاشى للأسفل */
  .fb { background: #fff; border-radius: 16px; }
  .fb::before { content: ''; position: absolute; inset: 0; border: 2px solid var(--teal); border-radius: inherit; pointer-events: none;
    -webkit-mask-image: linear-gradient(180deg, #000 var(--f1, 30%), transparent var(--f2, 100%)); mask-image: linear-gradient(180deg, #000 var(--f1, 30%), transparent var(--f2, 100%)); }
  .ph { display: block; object-fit: cover; }

  /* ===== 1) الغلاف ===== */
  .s1 { background: var(--teal); }
  .s1 .photo { top: 53px; inset-inline-start: 640px; width: 640px; height: 667px; }
  html[dir="rtl"] .s1 .photo { transform: scaleX(-1); }
  .s1 .panel { top: 333px; inset-inline-start: 0; width: 820px; height: 387px; background: var(--deep); }
  .logo { display: flex; align-items: center; gap: 26px; color: #fff; }
  .logo .lg { width: 64px; height: 72px; flex: none; } .logo .lg svg { width: 100%; height: 100%; }
  .logo p { margin: 0; font-size: 19.5px; line-height: 25px; letter-spacing: 2.2px; font-weight: 400; text-transform: uppercase; }
  html[lang="ar"] .logo p { letter-spacing: 0; font-size: 20px; line-height: 27px; }
  .s1 .logo { top: 72px; inset-inline-start: 96px; }
  .s1 .t1 { top: 410px; inset-inline-start: 108px; font-size: 75px; line-height: 90px; font-weight: 800; color: #fff; letter-spacing: -1px; }
  .s1 .t2 { top: 497px; inset-inline-start: 110px; font-size: 49px; line-height: 60px; font-weight: 400; color: #fff; letter-spacing: .5px; }
  html[lang="ar"] .s1 .t1 { font-size: 76px; letter-spacing: 0; } html[lang="ar"] .s1 .t2 { font-size: 46px; letter-spacing: 0; }
  .s1 .fn { top: 612px; font-size: 22px; line-height: 30px; font-weight: 700; color: #CFE3DF; text-transform: uppercase; }
  .s1 .sep { top: 608px; inset-inline-start: 377px; width: 2px; height: 39px; background: var(--teal); }

  /* ===== 2) المشكلة ===== */
  .s2 { background: var(--bg); }
  .s2 .pc { top: 218px; height: 502px; border-start-end-radius: 52px; }
  .s2 .pc.c1 { inset-inline-start: 0; width: 462px; background: var(--teal); z-index: 3; }
  .s2 .pc.c2 { inset-inline-start: 380px; width: 463px; z-index: 2; border-radius: 0; border-start-end-radius: 52px; }
  .s2 .pc.c3 { inset-inline-start: 760px; width: 470px; z-index: 1; border-radius: 0; border-start-end-radius: 52px; }
  .s2 .pc.fb::before { border-inline-start: 0; border-bottom: 0; --f1: 15%; }
  .s2 .in { position: absolute; z-index: 4; }
  .s2 .stat { font-size: 50px; line-height: 56px; font-weight: 700; color: #fff; }

  /* ===== 3) المنتج ===== */
  .s3, .s4, .s5, .s6, .s9, .s10, .s11, .s12, .s14 { background: var(--bg); }
  .s3 .panel { top: 303px; inset-inline-start: 0; width: 790px; height: 417px; background: var(--teal); border-start-start-radius: 56px; }
  .ttl.two { line-height: 64px; top: 98px; }
  html[lang="ar"] .ttl.two { line-height: 72px; top: 92px; }
  .s3 .phone, .s5 .phone { width: 491px; height: 676px; top: 44px; }

  /* ===== 4) لماذا الآن ===== */
  .s4 .kick, .s4 .ttl { inset-inline-start: 0; width: 1280px; text-align: center; }
  .s4 .ttl { top: 92px; font-size: 60px; }
  .s4 .box { top: 261px; inset-inline-start: 44px; width: 1192px; height: 480px; border-radius: 22px; --f1: 40%; }
  .s4 .num { width: 76px; height: 76px; border-radius: 50%; background: var(--teal); color: #fff; font-size: 22px; font-weight: 700; display: grid; place-items: center; }
  .s4 .col { width: 320px; text-align: center; }
  .s4 .col .h { font-size: 25px; } .s4 .col .p { margin: 10px auto 0; width: 262px; }

  /* ===== 5) عرض حي ===== */
  .s5 .band { top: 320px; inset-inline-start: 520px; width: 702px; height: 400px; background: var(--teal); border-start-end-radius: 56px; }
  .s5 .ttl { inset-inline-start: 690px; top: 74px; }
  .s5 .sub { inset-inline-start: 690px; top: 153px; }
  .s5 .ft .h { font-size: 24px; color: #fff; text-transform: uppercase; }
  .s5 .ft .p { color: #fff; margin-top: 4px; }

  /* ===== 6) الداعم المستهدف ===== */
  .s6 .card { top: 48px; inset-inline-start: 654px; width: 566px; height: 690px; background: var(--teal); border-radius: 28px; }
  .s6 .av { top: 103px; inset-inline-start: 731px; width: 96px; height: 96px; background: #fff; color: var(--teal); }
  .s6 .av svg { width: 54%; height: 54%; }
  .s6 .lab { font-size: 23px; line-height: 30px; font-weight: 700; color: #fff; text-transform: uppercase; }
  .s6 .hr { top: 406px; inset-inline-start: 723px; width: 429px; height: 2px; background: rgb(255 255 255 / .28); }
  .s6 .int { display: flex; align-items: center; gap: 20px; color: #fff; font-size: 21px; line-height: 28px; }
  .s6 .int .icn { width: 46px; height: 46px; flex: none; }

  /* ===== 7) حجم السوق ===== */
  .s7 { background: #fff; }
  .s7 .lh { top: 0; inset-inline-start: 0; width: 667px; height: 720px; background: var(--bg); }
  .s7 .panel { top: 331px; inset-inline-start: 0; width: 705px; height: 389px; background: var(--teal); border-start-end-radius: 50px; }
  .s7 .big { top: 392px; inset-inline-start: 98px; font-size: 168px; line-height: 180px; font-weight: 700; color: #fff; letter-spacing: -6px; }
  .s7 .gm { top: 584px; inset-inline-start: 98px; font-size: 35px; line-height: 44px; font-weight: 700; color: #fff; }
  .s7 .comp { top: 199px; inset-inline-start: 835px; width: 330px; font-size: 34px; line-height: 45px; font-weight: 700; color: var(--deep); }
  .s7 .pl { inset-inline-start: 836px; font-size: 21px; line-height: 26px; font-weight: 700; color: var(--deep); text-transform: uppercase; }
  .s7 .rs { inset-inline-start: 835px; font-size: 50px; line-height: 60px; font-weight: 700; color: var(--teal); white-space: nowrap; letter-spacing: -.5px; }

  /* ===== 8) المشهد التنافسي ===== */
  .s8 { background: #fff; }
  .s8 .top { top: 0; inset-inline-start: 0; width: 1280px; height: 260px; background: var(--bg); }
  .s8 .hl { top: 204px; inset-inline-start: 360px; width: 280px; height: 420px; background: var(--ice); border-radius: 14px; }
  .s8 .thead { top: 224px; inset-inline-start: 64px; width: 1152px; height: 87px; background: var(--teal); border-radius: 14px; display: grid; grid-template-columns: 298px 278px 278px 278px; align-items: stretch; }
  .s8 .thead span { display: flex; align-items: center; justify-content: center; color: #fff; font-size: 22px; font-weight: 700; border-inline-start: 1px solid rgb(255 255 255 / .55); }
  .s8 .thead span:first-child { justify-content: flex-start; padding-inline-start: 39px; border: 0; }
  .s8 .tb { top: 313px; inset-inline-start: 85px; width: 1111px; border-collapse: collapse; table-layout: fixed; }
  .s8 .tb td { height: 56.6px; padding: 0; font-size: 20px; color: var(--gray); text-align: center; border-bottom: 1.5px solid #DFE4E3; }
  .s8 .tb tr:last-child td { border-bottom: 0; }
  .s8 .tb td:first-child { text-align: start; padding-inline-start: 18px; width: 277px; }
  .s8 .tb td:nth-child(2) { font-weight: 700; color: #575757; }
  .s8 .tb td:nth-child(4) { border-inline-start: 1.5px solid #DFE4E3; }
  .s8 .cap { top: 650px; inset-inline-start: 98px; }

  /* ===== 9) الاستراتيجية ===== */
  .s9 .inf { display: flex; align-items: center; gap: 27px; }
  .s9 .inf .circ { width: 80px; height: 80px; flex: none; color: #11695F; }
  .s9 .inf .circ svg { width: 48%; height: 48%; }
  .s9 .inf b { display: block; font-size: 20px; line-height: 26px; color: #12332D; }
  .s9 .inf span { display: block; font-size: 23px; line-height: 32px; color: var(--gray); }
  .s9 .box { top: 359px; inset-inline-start: 33px; width: 1214px; height: 380px; border-radius: 26px; --f1: 45%; }
  .s9 .gnum { width: 220px; text-align: center; font-size: 88px; background-image: linear-gradient(180deg, #BFE3DF 5%, rgb(255 255 255 / 0) 85%); }
  .s9 .pill { width: 209px; height: 67px; border-radius: 34px; background: var(--teal); color: #fff; font-size: 20px; font-weight: 700; display: grid; place-items: center; text-transform: uppercase; }
  .s9 .arw { height: 12px; color: var(--teal); }
  html[dir="rtl"] .s9 .arw { transform: scaleX(-1); }
  .s9 .ds { width: 190px; text-align: center; }

  /* ===== 10) مستويات المكافآت ===== */
  .s10 .tier { top: 242px; width: 295px; height: 500px; border-radius: 16px; --f1: 35%; text-align: center; }
  .s10 .tier.on { top: 171px; height: 560px; background: var(--teal); }
  .s10 .tier.on::before { display: none; }
  .s10 .pr { position: absolute; top: 47px; inset-inline-start: 0; width: 100%; font-size: 62px; line-height: 76px; font-weight: 700; color: var(--deep); letter-spacing: -1px; }
  .s10 .tier .circ { position: absolute; top: 164px; inset-inline-start: 94px; width: 108px; height: 108px; color: #0D5D53; }
  .s10 .tier .circ svg { width: 48%; height: 48%; }
  .s10 .nm { position: absolute; top: 310px; inset-inline-start: 0; width: 100%; font-size: 26px; line-height: 34px; font-weight: 700; color: var(--deep); letter-spacing: -.3px; }
  .s10 .tier .p { position: absolute; top: 349px; inset-inline-start: 30px; width: 235px; }
  .s10 .tier.on .pr { top: 118px; } .s10 .tier.on .circ { top: 235px; } .s10 .tier.on .nm { top: 381px; } .s10 .tier.on .p { top: 420px; }
  .s10 .tier.on .pr, .s10 .tier.on .nm, .s10 .tier.on .p { color: #fff; }

  /* ===== 11) خطة التسويق ===== */
  .s11 .mc { top: 204px; width: 352px; height: 356px; border-radius: 16px; --f1: 100%; }
  .s11 .mc .gnum { position: absolute; top: 50px; inset-inline-start: 50px; font-size: 92px; }
  .s11 .mc .h { position: absolute; top: 175px; inset-inline-start: 50px; font-size: 26px; color: var(--deep); }
  .s11 .mc .p { position: absolute; top: 215px; inset-inline-start: 50px; width: 260px; }
  .s11 .bar { top: 538px; inset-inline-start: 64px; width: 1152px; height: 88px; background: var(--teal); border-radius: 12px; display: flex; align-items: center; padding-inline-start: 74px; color: #fff; font-size: 25px; z-index: 2; }
  .s11 .bar b { margin-inline-end: 6px; }

  /* ===== 12) الفريق ===== */
  .s12 .panel { top: 81px; inset-inline-start: 640px; width: 640px; height: 639px; background: var(--teal); border-start-start-radius: 100px; overflow: hidden; }
  .s12 .team { top: 220px; inset-inline-start: 0; width: 742px; height: 500px; border-start-end-radius: 96px; }
  .s12 .stt { display: flex; align-items: flex-start; gap: 28px; color: #fff; }
  .s12 .stt .circ { width: 106px; height: 106px; flex: none; color: #fff; }
  .s12 .stt .circ svg { width: 46%; height: 46%; }
  .s12 .stt b { display: block; font-size: 60px; line-height: 64px; font-weight: 700; letter-spacing: -1px; }
  .s12 .stt span { display: block; font-size: 20px; line-height: 26px; margin-top: 8px; }

  /* ===== 13) الميزانية ===== */
  .s13 { background: var(--bg); }
  .s13 .wh { top: 0; inset-inline-start: 0; width: 596px; height: 720px; background: #fff; border-start-end-radius: 70px; }
  .s13 .donut { top: 167px; left: 80px; width: 436px; height: 436px; direction: ltr; overflow: visible; }
  html[dir="rtl"] .s13 .donut { left: auto; right: 80px; }
  .s13 .donut text { font-family: var(--font); font-size: 22px; font-weight: 700; }
  .s13 .ctr { top: 320px; inset-inline-start: 158px; width: 280px; text-align: center; }
  .s13 .ctr b { display: block; font-size: 25px; line-height: 34px; color: var(--navy); }
  .s13 .ctr span { display: block; font-size: 62px; line-height: 72px; font-weight: 700; color: var(--teal-2); letter-spacing: -1px; }
  .s13 .ttl { inset-inline-start: 690px; top: 70px; font-size: 66px; line-height: 84px; }
  html[lang="ar"] .s13 .ttl { font-size: 58px; line-height: 80px; }
  .s13 .sub { inset-inline-start: 690px; top: 253px; }
  .s13 .lg { display: flex; align-items: center; inset-inline-start: 691px; height: 40px; }
  .s13 .lg i { width: 32px; height: 32px; border-radius: 50%; flex: none; }
  .s13 .lg b { width: 101px; padding-inline-start: 24px; font-size: 29px; font-weight: 700; color: var(--navy); }
  .s13 .lg span { font-size: 23px; color: var(--gray); }

  /* ===== 14) المخاطر ===== */
  .s14 .rb { top: 245px; width: 541px; height: 334px; border-radius: 16px; }
  .s14 .rb.r { inset-inline-start: 88px; background: #fff; border: 2px solid var(--teal); }
  .s14 .rb.m { inset-inline-start: 651px; height: 335px; background: var(--teal); }
  .s14 .tab { top: 215px; height: 62px; border-radius: 31px; border-end-start-radius: 0; display: grid; place-items: center; color: #fff; font-size: 25px; font-weight: 700; text-transform: uppercase; }
  .s14 .tab.r { inset-inline-start: 88px; width: 158px; background: var(--teal); }
  .s14 .tab.m { inset-inline-start: 652px; width: 263px; background: var(--deep); }
  .s14 .ri { display: flex; align-items: center; gap: 18px; font-size: 23px; color: var(--gray); }
  .s14 .ri .circ { width: 74px; height: 74px; flex: none; color: #0F5C52; }
  .s14 .ri .circ svg { width: 50%; height: 50%; }
  .s14 .ri.w { color: #fff; } .s14 .ri.w .circ { color: #fff; }

  /* ===== 15) المطلوب ===== */
  .s15 { background: var(--teal); }
  .s15 .logo { top: 62px; inset-inline-start: 97px; gap: 26px; color: rgb(255 255 255 / .62); }
  .s15 .logo .lg { width: 52px; height: 58px; }
  .s15 .logo p { font-size: 18px; line-height: 24px; letter-spacing: 2.6px; }
  .s15 .ask { top: 190px; inset-inline-start: 97px; font-size: 66px; line-height: 80px; font-weight: 700; color: #fff; letter-spacing: -1px; }
  .s15 .join { top: 280px; inset-inline-start: 98px; font-size: 20px; line-height: 28px; color: #fff; }
  .s15 .kv b { display: block; font-size: 46px; line-height: 56px; font-weight: 700; color: #fff; letter-spacing: -.5px; }
  .s15 .kv span { display: block; font-size: 20px; line-height: 26px; color: #fff; margin-top: 4px; }
  .s15 .vl { top: 365px; inset-inline-start: 301px; width: 2px; height: 105px; background: rgb(255 255 255 / .4); }
  .s15 .bot { top: 519px; inset-inline-start: 26px; width: 680px; height: 220px; background: #076A5E; border-radius: 26px; }
  .s15 .lnk { display: flex; align-items: center; gap: 18px; inset-inline-start: 77px; font-size: 23px; line-height: 30px; color: #fff; }
  .s15 .lnk svg { width: 44px; height: 10px; flex: none; color: rgb(255 255 255 / .8); }
  html[dir="rtl"] .s15 .lnk svg { transform: scaleX(-1); }
  .s15 .nv { top: 86px; inset-inline-start: 653px; width: 640px; height: 650px; background: var(--navy); border-start-start-radius: 72px; overflow: hidden; }
  .s15 .wlf { top: 196px; inset-inline-start: 743px; font-size: 40px; line-height: 50px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: -.3px; }
  .s15 .li { display: flex; gap: 22px; inset-inline-start: 743px; font-size: 30px; line-height: 40px; color: #D5DBE4; }
  .s15 .li b { color: var(--teal-2); width: 34px; }
  .s15 .launch { top: 519px; inset-inline-start: 621px; width: 599px; height: 147px; background: var(--orange); border-radius: 12px; display: flex; align-items: center; gap: 28px; padding-inline-start: 32px; color: var(--navy); }
  .s15 .launch .circ { width: 92px; height: 92px; background: #E08A4A; color: #fff; flex: none; }
  .s15 .launch .circ svg { width: 48%; height: 48%; }
  .s15 .launch b { display: block; font-size: 26px; line-height: 32px; } .s15 .launch strong { display: block; font-size: 36px; line-height: 44px; letter-spacing: -.3px; }"""


def gnum(n, x, y, on=False, extra=''):
    return '<p class="gnum%s"%s>0%d</p>' % (' on' if on else '', S(x, y, extra=extra), n)


ARROW = '<svg viewBox="0 0 44 10" aria-hidden="true"><path d="M0 5h42M37 1l5 4-5 4" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'

# ---------- الشرائح ----------
s1 = ('<img class="ph photo" src="' + A + 'cover.jpg" alt="§ALT1§">'
      + ring('w', -150, -330, 640, 640, -8)
      + '<div class="panel"></div>'
      + '<div class="logo"><div class="lg">' + LOGO + '</div><p>§LOGO1§<br>§LOGO2§</p></div>'
      + '<h1 class="t1">§T1§</h1><p class="t2">§T2§</p>'
      + '<p class="fn"' + S(110, 612) + '>§FOUNDER§</p><div class="sep"></div><p class="fn"' + S(445, 612) + '>§PROJECT§</p>')


def pcol(n, x, icon, on=False):
    col = '#fff' if on else 'var(--teal)'
    out = '<div class="icn in"%s>%s</div>' % (S(x + 6, 270, 60, 60, 'color:%s;' % col), ICONS[icon])
    out += '<p class="gnum in%s"%s>0%d</p>' % (' on' if on else '', S(x, 352), n)
    if on:
        out += '<p class="stat in"' + S(x, 474) + '>§STAT2§</p><p class="h in wt"' + S(x, 538, 300, extra='font-size:19.5px;line-height:26px;') + '>§ATH§</p>'
        out += '<p class="p in wt"' + S(x, 574, 280) + '>§B2A§</p>'
    else:
        out += '<p class="h in"' + S(x, 476) + '>§ATH§</p><p class="p in"' + S(x, 520, 265) + '>§B2B§</p>'
    return out


s2 = (ring('', 560, 40, 540, 330, 12) + '<div class="bk" style="top:218px;inset-inline-start:0;width:1280px;height:502px;background:var(--bg)"></div>'
      + '<h1 class="ttl">§TTL2§</h1><p class="sub">§SUB§</p>'
      + '<div class="pc c1"></div><div class="pc c2 fb"></div><div class="pc c3 fb"></div>'
      + pcol(1, 98, 'sad', True) + pcol(2, 524, 'gantt') + pcol(3, 906, 'eyescan'))

s3 = (ring('', -120, -170, 470, 400, -6)
      + '<p class="kick">§KICK3§</p><h1 class="ttl two">§TTL3§</h1>'
      + '<div class="panel"></div>'
      + '<p class="h wt"' + S(98, 391, extra='font-size:28px;line-height:36px;') + '>§ATX§</p>'
      + '<p class="p wt"' + S(98, 452, 550, extra='font-size:23.5px;line-height:32px;') + '>§B3§</p>'
      + dots(38, 628, cls='w')
      + '<img class="ph phone" src="' + A + 'phone.jpg" alt="§ALTP§"' + S(747, 44) + '>')


def s4col(n, x, icon):
    cx = x
    return ('<div class="num"' + S(cx - 38, 224) + '>0%d</div>' % n
            + '<div class="circ"' + S(cx - 59, 337, 118, 118) + '>' + ICONS[icon] + '</div>'
            + '<div class="col"' + S(cx - 160, 476) + '><p class="h">§ATH§</p><p class="p">§B4§</p></div>')


s4 = (ring('', -60, 210, 320, 300, -14) + ring('', 1100, -150, 300, 300, -14)
      + '<p class="kick">§KICK4§</p><h1 class="ttl">§TTL4§</h1>'
      + '<div class="box fb"></div>'
      + '<div style="top:261px;inset-inline-start:200px;width:880px;height:2px;background:var(--teal)"></div>'
      + s4col(1, 281, 'inboxx') + s4col(2, 640, 'present') + s4col(3, 999, 'notes'))


def feat(y, icon, h, p):
    return ('<div class="circ wt"' + S(626, y, 88, 88) + '>' + ICONS[icon] + '</div>'
            + '<div class="ft"' + S(745, y + 2, 372) + '><p class="h">' + h + '</p><p class="p">' + p + '</p></div>')


s5 = (ring('', 1125, -150, 420, 400, -6)
      + '<div class="band"></div>'
      + '<img class="ph phone" src="' + A + 'phone.jpg" alt="§ALTP§"' + S(76, 44) + '>'
      + '<h1 class="ttl">§TTL5§</h1><p class="sub">§SUB§</p>'
      + '<p class="p"' + S(690, 208, 480) + '>§B5§</p>'
      + feat(387, 'heartbeat', '§FA§', '§BF§') + feat(531, 'yoga', '§FB§', '§BF§'))


def interest(x, y, icon):
    return '<div class="int"' + S(x, y) + '><span class="icn">' + ICONS[icon] + '</span><span>§ADDT§</span></div>'


s6 = (ring('', 520, 40, 700, 600, 8) + ring('', -300, 360, 480, 420, 8)
      + '<p class="kick">§KICK6§</p><h1 class="ttl two">§TTL6§</h1>'
      + '<p class="p"' + S(98, 424, 368) + '>§B6§</p><p class="p"' + S(98, 526, 368) + '>§B6§</p>'
      + '<div class="card"></div>'
      + '<div class="circ av">' + ICONS['smile'] + '</div>'
      + '<p class="lab"' + S(727, 244) + '>§PA§</p><p class="p wt"' + S(727, 285, 270) + '>§B6B§</p>'
      + '<p class="lab"' + S(1076, 244) + '>§AGE§</p><p class="p wt"' + S(1076, 285) + '>§AGEV§</p>'
      + '<div class="hr"></div><p class="lab"' + S(730, 455) + '>§INT§</p>'
      + interest(735, 515, 'masks') + interest(968, 515, 'batter') + interest(735, 584, 'heartc') + interest(968, 584, 'swim'))

s7 = ('<div class="lh"></div>' + ring('', -60, -330, 380, 460, 0) + ring('', 1170, -140, 330, 360, -6)
      + '<h1 class="ttl">§TTL7§</h1><p class="sub">§SUB§</p>'
      + '<p class="p"' + S(98, 208, 500) + '>§B5§</p>'
      + '<div class="panel"></div><p class="big">§BIG7§</p><p class="gm">§GM§</p>' + dots(592, 623, cls='w')
      + '<div class="circ"' + S(815, 55, 117, 117, 'color:#0C4A42;') + '>' + ICONS['coins'] + '</div>'
      + '<p class="comp">§COMP§</p>'
      + '<p class="pl"' + S(836, 397) + '>§PJA§</p><p class="rs"' + S(835, 433) + '>§RA§</p>'
      + '<p class="pl"' + S(836, 532) + '>§PJB§</p><p class="rs"' + S(835, 568) + '>§RB§</p>')

ROWS8 = ''.join('<tr><td>§R%dC1§</td><td>§R%dC2§</td><td>§R%dC3§</td><td>§R%dC4§</td></tr>' % (i, i, i, i) for i in range(1, 6))
s8 = ('<div class="top" style="overflow:hidden">' + ring('', 972, -300, 760, 760, 0) + '</div>'
      + '<h1 class="ttl">§TTL8§</h1><p class="sub">§SUB§</p>'
      + '<div class="hl"></div>'
      + '<div class="thead"><span>§TH1§</span><span>§TH2§</span><span>§TH3§</span><span>§TH4§</span></div>'
      + '<table class="tb"><colgroup><col style="width:277px"><col style="width:278px"><col style="width:278px"><col style="width:278px"></colgroup><tbody>' + ROWS8 + '</tbody></table>'
      + '<p class="p cap">§CAP8§</p>')


def info(x, icon, t, v):
    return '<div class="inf"' + S(x, 222) + '><div class="circ">' + ICONS[icon] + '</div><div><b>' + t + '</b><span>' + v + '</span></div></div>'


def step(n, x):
    cx = x + 104
    return (gnum(n, cx - 110, 408) + '<div class="pill"' + S(x, 502) + '>§PL%d§</div>' % n
            + '<p class="p ds"' + S(cx - 95, 589) + '>§INS§</p>')


def arw(x, w):
    return '<svg class="arw" viewBox="0 0 %d 12" preserveAspectRatio="none"%s aria-hidden="true"><path d="M0 6H%d" stroke="currentColor" stroke-width="2"/><path d="M%d 1.5l7 4.5-7 4.5z" fill="currentColor"/></svg>' % (w, S(x, 529, w), w - 2, w - 7)


s9 = (ring('', 1040, -260, 560, 520, 0)
      + '<h1 class="ttl">§TTL9§</h1><p class="sub">§SUB§</p>'
      + info(92, 'calendar', '§PF§', '§ATX§') + info(479, 'target', '§FG§', '§FGV§') + info(867, 'code', '§CD§', '§CDV§')
      + '<div class="box fb"></div>'
      + step(1, 93) + step(2, 384) + step(3, 686) + step(4, 978)
      + arw(302, 82) + arw(593, 93) + arw(895, 83))


def tier(n, x, icon, on=False):
    return ('<div class="tier fb%s"%s><p class="pr">§PR%d§</p><div class="circ%s">%s</div><p class="nm">§NM%d§</p><p class="p">§B10§</p></div>'
            % (' on' if on else '', S(x, 242 if not on else 171), n, ' wt' if on else '', ICONS[icon].replace('currentColor', '#fff') if on else ICONS[icon], n))


s10 = (ring('', -40, -300, 400, 540, 8) + ring('', 1085, 150, 420, 380, -6)
       + '<h1 class="ttl">§TTL10§</h1><p class="sub">§SUB§</p>' + dots(1192, 54)
       + tier(1, 33, 'boxopen') + tier(2, 340, 'atom') + tier(3, 645, 'flask', True) + tier(4, 952, 'cube'))


def mcard(n, x, gx, name):
    return ('<div class="mc fb"' + S(x, 204) + '>' + '<p class="gnum">0%d</p><p class="h">%s</p><p class="p">§B11§</p></div>' % (n, name))


s11 = (ring('', 1045, -270, 520, 560, 0) + ring('', -200, 375, 520, 470, 0)
       + '<h1 class="ttl">§TTL11§</h1><p class="sub">§SUB§</p>' + dots(903, 163, 3, 2)
       + mcard(1, 88, 138, '§MC1§') + mcard(2, 461, 513, '§MC2§') + mcard(3, 835, 897, '§MC3§')
       + '<div class="bar"><span><b>§KM§</b> §B11§</span></div>')


def stat(y, icon, v, l):
    return '<div class="stt"' + S(809, y) + '><div class="circ wt">' + ICONS[icon].replace('stroke="#038D80"', 'stroke="#2BA095"') + '</div><div style="padding-top:2px"><b>' + v + '</b><span>' + l + '</span></div></div>'


s12 = ('<h1 class="ttl">§TTL12§</h1><p class="sub">§SUB§</p>'
       + '<div class="panel">' + ring('lt', 410, 365, 420, 400, 0) + '</div>'
       + '<img class="ph team" src="' + A + 'team.jpg" alt="§ALTT§">'
       + '<p class="lab wt"' + S(838, 158, extra='font-size:24px;line-height:32px;font-weight:700;text-transform:uppercase;') + '>§ADDU§</p>'
       + '<p class="p wt"' + S(838, 214, 340) + '>§B12§</p>'
       + stat(393, 'feet', '§K1§', '§L1§') + stat(541, 'userplus', '§K2§', '§L2§') + dots(1172, 577, cls='w'))

LEG = [('#038D80', '35%', '§LG1§'), ('#13B8A7', '25%', '§LG2§'), ('#0F172A', '20%', '§LG3§'), ('#CCD6E2', '10%', '§LG4§'), ('#FB923C', '10%', '§LG5§')]
s13 = ('<div class="wh"></div>' + ring('', -150, -250, 420, 440, 12) + ring('', 1030, 480, 420, 400, 0)
       + dots(563, 85)
       + '<svg class="donut" viewBox="0 0 436 436" aria-hidden="true"></svg>'
       + '<div class="ctr"><b>§TB§</b><span>§TBV§</span></div>'
       + '<h1 class="ttl two">§TTL13§</h1><p class="sub">§SUB§</p>'
       + ''.join('<div class="lg"%s><i style="background:%s"></i><b><bdi dir="ltr">%s</bdi></b><span>%s</span></div>' % (S(691, 365 + 56 * i), c, v, t) for i, (c, v, t) in enumerate(LEG)))


def ritem(x, y, icon, white=False):
    return '<div class="ri%s"%s><div class="circ%s">%s</div><span>§ATX§</span></div>' % (' w' if white else '', S(x, y), ' wt' if white else '', ICONS[icon])


s14 = (ring('', 922, -260, 1000, 1100, 0) + ring('', -240, 395, 330, 330, 0)
       + '<h1 class="ttl">§TTL14§</h1><p class="sub">§SUB§</p>' + dots(1143, 82)
       + '<div class="rb r"></div><div class="rb m"></div>'
       + '<div class="tab r">§RISK§</div><div class="tab m">§MIT§</div>'
       + ritem(127, 305, 'warn') + ritem(127, 388, 'nohand') + ritem(127, 472, 'trix')
       + ritem(704, 304, 'route', True) + ritem(704, 388, 'compass', True) + ritem(704, 472, 'puzzle', True)
       + '<p class="p"' + S(98, 610) + '>§B14§</p>')

s15 = (ring('lt', -330, 330, 640, 520, 0)
       + '<div class="logo"><div class="lg">' + LOGO + '</div><p>§LOGO1§<br>§LOGO2§</p></div>'
       + '<h1 class="ask">§ASK§</h1><p class="join">§JOIN§</p>'
       + '<div class="kv"' + S(98, 372) + '><b>§K15A§</b><span>§FG§</span></div><div class="vl"></div>'
       + '<div class="kv"' + S(357, 372) + '><b>§K15B§</b><span>§TBK§</span></div>'
       + '<div class="bot"></div>'
       + '<p class="lnk"' + S(77, 576) + '>' + ARROW + '<span>§WEB§</span></p><p class="lnk"' + S(77, 625) + '>' + ARROW + '<span>§MAIL§</span></p>'
       + dots(540, 608, cls='w')
       + '<div class="nv">' + ring('nv', 360, 160, 620, 640, 0) + '</div>'
       + '<p class="wlf">§WLF§</p>'
       + ''.join('<p class="li"%s><b>0%d</b><span>§LI%d§</span></p>' % (S(743, 286 + 63 * i), i + 1, i + 1) for i in range(3))
       + '<div class="launch"><div class="circ">' + ICONS['rocket'] + '</div><div><b>§EL§</b><strong>§ELV§</strong></div></div>')

SLIDES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15]

EXTRA_SCRIPT = """  // ----- حلقة الميزانية: تُرسم من chart-data؛ القطاع الأول يبدأ أعلى الحلقة ويدور مع اتجاه القراءة -----
  (function drawDonut() {
    var d = JSON.parse(document.getElementById('chart-data').textContent);
    var cx = 218, cy = 218, R = 218, r = 140, m = RTL ? -1 : 1, tot = d.values.reduce(function (a, b) { return a + b; }, 0), a0 = 0, out = '';
    function pt(rad, a) { a = a * Math.PI / 180; return [(cx + m * rad * Math.sin(a)).toFixed(1), (cy - rad * Math.cos(a)).toFixed(1)]; }
    d.values.forEach(function (v, i) {
      var sw = v / tot * 360, a1 = a0 + sw, big = sw > 180 ? 1 : 0, s = RTL ? 0 : 1, s2 = RTL ? 1 : 0;
      var p1 = pt(R, a0), p2 = pt(R, a1), p3 = pt(r, a1), p4 = pt(r, a0);
      out += '<path d="M' + p1 + ' A' + R + ',' + R + ' 0 ' + big + ' ' + s + ' ' + p2 + ' L' + p3 + ' A' + r + ',' + r + ' 0 ' + big + ' ' + s2 + ' ' + p4 + ' Z" fill="' + d.colors[i] + '" stroke="#fff" stroke-width="2.5"/>';
      var mid = pt((R + r) / 2, a0 + sw / 2);
      out += '<text x="' + mid[0] + '" y="' + (+mid[1] + 8) + '" text-anchor="middle" fill="' + d.labelColors[i] + '">' + v + '%</text>';
      a0 = a1;
    });
    document.querySelector('.s13 .donut').innerHTML = out;
  })();
"""

JSON_BLOCKS = {'chart-data': {'labels': ['Manufacturing', 'Product Development', 'Marketing', 'Logistic', 'Operation'],
                              'values': [35, 25, 20, 10, 10],
                              'colors': ['#038D80', '#13B8A7', '#0F172A', '#CCD6E2', '#FB923C'],
                              'labelColors': ['#FFFFFF', '#FFFFFF', '#FFFFFF', '#1E293B', '#FFFFFF']}}
JSON_BLOCKS['chart-data'] = {'ar': dict(JSON_BLOCKS['chart-data'], labels=['التصنيع', 'تطوير المنتج', 'التسويق', 'الخدمات اللوجستية', 'التشغيل']),
                             'en': JSON_BLOCKS['chart-data']}

L = lambda s: '<bdi dir="ltr">%s</bdi>' % s

STR = {
    'en': {
        'ALT1': 'Two founders counting cash in an office', 'ALTP': 'Phone showing the crowdfunding campaign page', 'ALTT': 'Team gathered around a laptop',
        'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE', 'T1': 'CROWDFUNDING', 'T2': 'PRESENTATION TEMPLATE',
        'FOUNDER': 'FOUNDER NAME', 'PROJECT': 'PROJECT NAME',
        'SUB': 'You can add a subheading here', 'ATH': 'Add title here', 'ATX': 'Add text here', 'ADDT': 'Add text',
        'TTL2': 'The Problem', 'STAT2': '85%',
        'B2A': 'This is a sample text. Insert your desired text here.',
        'B2B': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
        'KICK3': 'THE PRODUCT', 'TTL3': 'Meet Our<br>Product Name',
        'B3': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text.',
        'KICK4': 'WHY NOW', 'TTL4': 'Why This Matter Today', 'B4': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'TTL5': 'Live Demo', 'B5': 'This is a sample text. Insert your desired text here. Insert your desired text here. This is a sample text.',
        'FA': 'FEATURE A', 'FB': 'FEATURE B', 'BF': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'KICK6': 'TARGET BACKER', 'TTL6': 'Who Will<br>Support this<br>Project?',
        'B6': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
        'PA': 'PRIMARY AUDIENCE', 'B6B': 'This is a sample text. Insert your desired text here. This is a sample text.', 'AGE': 'AGE', 'AGEV': '24-35', 'INT': 'INTERESTS',
        'TTL7': 'Market Size', 'BIG7': '$25b', 'GM': 'Global Market', 'COMP': 'Comparable Crowdfunding Successes',
        'PJA': 'PROJECT A', 'RA': '$1.2m Raised', 'PJB': 'PROJECT B', 'RB': '$2.5m Raised',
        'TTL8': 'Competitive Landscape', 'TH1': 'Feature', 'TH2': 'Our Product', 'TH3': 'Competitor A', 'TH4': 'Competitor C',
        'R1C1': 'Feature A', 'R1C2': '80% Growth', 'R1C3': '20% Growth', 'R1C4': '45% Growth',
        'R2C1': 'Feature B', 'R2C2': 'Add text here', 'R2C3': 'Add text here', 'R2C4': 'Add text here',
        'R3C1': 'Feature C', 'R3C2': '+150%', 'R3C3': '46%', 'R3C4': '-2%',
        'R4C1': 'Feature D', 'R4C2': '$3.4B', 'R4C3': '$1.2B', 'R4C4': '$1.5B',
        'R5C1': 'Feature E', 'R5C2': 'High', 'R5C3': 'Medium', 'R5C4': 'Low',
        'CAP8': 'This is a sample text for table caption. Insert your desired text here. This is a sample text.',
        'TTL9': 'Crowdfunding Strategy', 'PF': 'Platform', 'FG': 'Funding Goal', 'FGV': '$100,000', 'CD': 'Campaign Duration', 'CDV': '30 days',
        'PL1': 'PRE-LAUNCH', 'PL2': 'LAUNCH', 'PL3': 'FUNDING', 'PL4': 'PRODUCTION', 'INS': 'Insert your desired text here.',
        'TTL10': 'Reward Tiers', 'PR1': '$25', 'PR2': '$99', 'PR3': '$129', 'PR4': '$199',
        'NM1': 'Early Supporter', 'NM2': 'Earlybird Device', 'NM3': 'Standard Package', 'NM4': 'Bundle Pack',
        'B10': 'This is a sample text. Insert your text here.',
        'TTL11': 'Marketing Plan', 'MC1': 'Acquisition', 'MC2': 'Activation', 'MC3': 'Retention',
        'B11': 'This is a sample text. Insert your desired text here. This is a sample text.', 'KM': 'Key Metric:',
        'TTL12': 'Meet the Team', 'ADDU': 'ADD TEXT HERE',
        'B12': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text.',
        'K1': '50K', 'L1': 'Community followers', 'K2': '430+', 'L2': 'Beta users',
        'TTL13': 'Budget and<br>Use of Funds', 'TB': 'Total Budget', 'TBV': '$1,3M',
        'LG1': 'Manufacturing', 'LG2': 'Product Development', 'LG3': 'Marketing', 'LG4': 'Logistic', 'LG5': 'Operation',
        'TTL14': 'Risk &amp; Mitigations', 'RISK': 'RISK', 'MIT': 'MITIGATION', 'B14': 'This is a sample text. Insert your text here.',
        'ASK': 'The Ask', 'JOIN': 'Join us before launch', 'K15A': '$100K', 'K15B': '5,000', 'TBK': 'Target Backers',
        'WEB': 'Add website address', 'MAIL': 'Add your email', 'WLF': 'WE’RE LOOKING FOR',
        'LI1': 'Early supporters', 'LI2': 'Beta testers', 'LI3': 'Add text here',
        'EL': 'Expected Launch', 'ELV': 'September 2035',
    },
    'ar': {
        'ALT1': 'مؤسسان يعدّان أوراقًا نقدية في مكتب', 'ALTP': 'هاتف يعرض صفحة حملة التمويل الجماعي', 'ALTT': 'فريق يتجمّع حول حاسوب محمول',
        'LOGO1': 'شعار شركتك', 'LOGO2': 'هنا', 'T1': 'التمويل الجماعي', 'T2': 'قالب عرض تقديمي',
        'FOUNDER': 'اسم المؤسس', 'PROJECT': 'اسم المشروع',
        'SUB': 'يمكنك إضافة عنوان فرعي هنا', 'ATH': 'أضف العنوان هنا', 'ATX': 'أضف النص هنا', 'ADDT': 'أضف نصًا',
        'TTL2': 'المشكلة', 'STAT2': L('85%'),
        'B2A': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'B2B': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'KICK3': 'المنتج', 'TTL3': 'تعرّف على<br>اسم منتجنا',
        'B3': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'KICK4': 'لماذا الآن', 'TTL4': 'لماذا يهمّ هذا اليوم', 'B4': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'TTL5': 'عرض حي', 'B5': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'FA': 'الميزة أ', 'FB': 'الميزة ب', 'BF': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'KICK6': 'الداعم المستهدف', 'TTL6': 'من سيدعم<br>هذا المشروع؟',
        'B6': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'PA': 'الجمهور الأساسي', 'B6B': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.', 'AGE': 'العمر', 'AGEV': L('24-35'), 'INT': 'الاهتمامات',
        'TTL7': 'حجم السوق', 'BIG7': L('$25b'), 'GM': 'السوق العالمية', 'COMP': 'نجاحات مماثلة في التمويل الجماعي',
        'PJA': 'المشروع أ', 'RA': 'جُمع ' + L('$1.2m'), 'PJB': 'المشروع ب', 'RB': 'جُمع ' + L('$2.5m'),
        'TTL8': 'المشهد التنافسي', 'TH1': 'الميزة', 'TH2': 'منتجنا', 'TH3': 'المنافس أ', 'TH4': 'المنافس ج',
        'R1C1': 'الميزة أ', 'R1C2': 'نمو ' + L('80%'), 'R1C3': 'نمو ' + L('20%'), 'R1C4': 'نمو ' + L('45%'),
        'R2C1': 'الميزة ب', 'R2C2': 'أضف النص هنا', 'R2C3': 'أضف النص هنا', 'R2C4': 'أضف النص هنا',
        'R3C1': 'الميزة ج', 'R3C2': L('+150%'), 'R3C3': L('46%'), 'R3C4': L('-2%'),
        'R4C1': 'الميزة د', 'R4C2': L('$3.4B'), 'R4C3': L('$1.2B'), 'R4C4': L('$1.5B'),
        'R5C1': 'الميزة هـ', 'R5C2': 'مرتفع', 'R5C3': 'متوسط', 'R5C4': 'منخفض',
        'CAP8': 'هذا نص توضيحي لتعليق الجدول. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'TTL9': 'استراتيجية التمويل الجماعي', 'PF': 'المنصة', 'FG': 'هدف التمويل', 'FGV': L('$100,000'), 'CD': 'مدة الحملة', 'CDV': L('30') + ' يومًا',
        'PL1': 'ما قبل الإطلاق', 'PL2': 'الإطلاق', 'PL3': 'التمويل', 'PL4': 'الإنتاج', 'INS': 'أضف النص المطلوب هنا.',
        'TTL10': 'مستويات المكافآت', 'PR1': L('$25'), 'PR2': L('$99'), 'PR3': L('$129'), 'PR4': L('$199'),
        'NM1': 'الداعم المبكر', 'NM2': 'جهاز الحجز المبكر', 'NM3': 'الباقة القياسية', 'NM4': 'الحزمة المجمّعة',
        'B10': 'هذا نص توضيحي. أضف نصك هنا.',
        'TTL11': 'خطة التسويق', 'MC1': 'الاستقطاب', 'MC2': 'التفعيل', 'MC3': 'الاحتفاظ',
        'B11': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.', 'KM': 'المؤشر الرئيسي:',
        'TTL12': 'تعرّف على الفريق', 'ADDU': 'أضف النص هنا',
        'B12': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'K1': L('50K'), 'L1': 'متابع في المجتمع', 'K2': L('430+'), 'L2': 'مستخدم تجريبي',
        'TTL13': 'الميزانية<br>واستخدام الأموال', 'TB': 'إجمالي الميزانية', 'TBV': L('$1,3M'),
        'LG1': 'التصنيع', 'LG2': 'تطوير المنتج', 'LG3': 'التسويق', 'LG4': 'الخدمات اللوجستية', 'LG5': 'التشغيل',
        'TTL14': 'المخاطر وسبل التخفيف', 'RISK': 'المخاطر', 'MIT': 'التخفيف', 'B14': 'هذا نص توضيحي. أضف نصك هنا.',
        'ASK': 'المطلوب', 'JOIN': 'انضم إلينا قبل الإطلاق', 'K15A': L('$100K'), 'K15B': L('5,000'), 'TBK': 'الداعمون المستهدفون',
        'WEB': 'أضف عنوان الموقع الإلكتروني', 'MAIL': 'أضف بريدك الإلكتروني', 'WLF': 'نبحث عن',
        'LI1': 'داعمين مبكرين', 'LI2': 'مختبرين تجريبيين', 'LI3': 'أضف النص هنا',
        'EL': 'الإطلاق المتوقع', 'ELV': 'سبتمبر ' + L('2035'),
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'finance', 'icon': '💸',
    'name': 'عرض التمويل الجماعي', 'nameEn': 'Crowdfunding Pitch Deck',
    'description': 'خمس عشرة شريحة لعرض حملة تمويل جماعي: المشكلة والمنتج والسوق والمنافسة والمكافآت والميزانية والمطلوب',
    'descriptionEn': 'Fifteen slides to pitch a crowdfunding campaign: problem, product, market, competition, rewards, budget, ask',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'المشكلة', 'titleEn': 'The Problem', 'needsData': True},
        {'title': 'تعرّف على المنتج', 'titleEn': 'Meet the Product'},
        {'title': 'لماذا الآن', 'titleEn': 'Why Now'},
        {'title': 'عرض حي', 'titleEn': 'Live Demo'},
        {'title': 'الداعم المستهدف', 'titleEn': 'Target Backer'},
        {'title': 'حجم السوق', 'titleEn': 'Market Size', 'needsData': True},
        {'title': 'المشهد التنافسي', 'titleEn': 'Competitive Landscape', 'needsData': True},
        {'title': 'استراتيجية التمويل الجماعي', 'titleEn': 'Crowdfunding Strategy', 'needsData': True},
        {'title': 'مستويات المكافآت', 'titleEn': 'Reward Tiers', 'needsData': True},
        {'title': 'خطة التسويق', 'titleEn': 'Marketing Plan'},
        {'title': 'تعرّف على الفريق', 'titleEn': 'Meet the Team', 'needsData': True},
        {'title': 'الميزانية واستخدام الأموال (رسم)', 'titleEn': 'Budget and Use of Funds (chart)', 'needsData': True},
        {'title': 'المخاطر وسبل التخفيف', 'titleEn': 'Risk & Mitigations'},
        {'title': 'المطلوب', 'titleEn': 'The Ask', 'needsData': True},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ '
              'حلقة الميزانية تُرسم من كتلة chart-data (القيم والألوان)، فعدّل قيمها هناك وحدّث نسب وسيلة الإيضاح المجاورة لتطابقها.'),
}
