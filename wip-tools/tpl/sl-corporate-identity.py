# -*- coding: utf-8 -*-
# نموذج «هوية الشركة»: خمس عشرة شريحة بهوية برتقالية وفيروزية (غلاف، كلمة الترحيب، من نحن، الهدف، الخدمات، ما نقدّمه، الرسالة،
# الرؤية، الفريق، المنتجات، تحليل المنافسين، المشكلة، حجم السوق، الحصة السوقية العالمية، تواصل معنا).
import math

KEY = 'sl-corporate-identity'
TITLE = {'ar': 'هوية الشركة', 'en': 'Corporate Identity'}
COMMENT = ('نموذج «هوية الشركة»: شارة رقم الشريحة بتدرّج برتقالي، عناوين بكلمة برتقالية وأخرى داكنة، وإطارات معيّنية مدوّرة بحلقتين '
           'متدرّجتين (برتقالي/خوخي/فيروزي) تحيط بالصور. الزخارف والصور داخل طبقة .lay بإحداثيات فيزيائية (direction:ltr) تُعكس كاملة للعربية.')
VARS = ('--ink: #262626; --accent: #F07D4F; --orange: #E45A35; --navy: #153451; --teal: #4FB2B4; --peach: #FDD7AE; '
        '--card: #F2F2F2; --text: #404040; --muted: #A6A6A6; --bg: #FFFFFF;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/sl-corporate-identity/assets/'
KK = 0.41421356
SQ2 = math.sqrt(2)


# ---------- هندسة المعيّنات والمربعات المدوّرة ----------
def rpath(pts, r):
    """مضلّع بزوايا قائمة مدوّرة بنصف قطر r (مماس الزاوية القائمة = r)."""
    n = len(pts); d = ''
    rs = r if isinstance(r, list) else [r] * n
    for i in range(n):
        p, a, b = pts[i], pts[i - 1], pts[(i + 1) % n]
        def toward(q, t):
            dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy)
            return (p[0] + dx / L * t, p[1] + dy / L * t)
        pi, po = toward(a, rs[i]), toward(b, rs[i])
        d += '%s%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f ' % ('M' if i == 0 else 'L', pi[0], pi[1], rs[i], rs[i], po[0], po[1])
    return d + 'Z'


def dia(cx, cy, Dp, r):
    return rpath([(cx, cy - Dp), (cx + Dp, cy), (cx, cy + Dp), (cx - Dp, cy)], r)


def sq(cx, cy, h, r):
    return rpath([(cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h)], r)


def ring_geo(d, t):
    R = 0.4 * d; Dp = d + KK * R
    Dpm = Dp - t * SQ2; Dpi = Dp - 2 * t * SQ2; ri = 0.2827 * Dpi
    return (Dp, R), (Dpm, (R + ri) / 2), (Dpi, ri)


def ring(cx, cy, d, t, ga='gA', gb='gB'):
    """حلقتان متدرّجتان حول معيّن مدوّر: d بُعد الطرف الخارجي عن المركز، t سماكة كل حلقة."""
    (Dp, R), (Dpm, rm), (Dpi, ri) = ring_geo(d, t)
    return ('<path fill-rule="evenodd" fill="url(#%s)" d="%s %s"/><path fill-rule="evenodd" fill="url(#%s)" d="%s %s"/>'
            % (ga, dia(cx, cy, Dp, R), dia(cx, cy, Dpm, rm), gb, dia(cx, cy, Dpm, rm), dia(cx, cy, Dpi, ri)))


def dphoto(cx, cy, d, t, name, alt, crop):
    """صورة مقصوصة على المعيّن الداخلي؛ crop مستطيل القصّ (x, y, w, h) بإحداثيات الشريحة."""
    (_, _), (_, _), (Dpi, ri) = ring_geo(d, t)
    x, y, w, h = crop
    path = dia(cx - x, cy - y, Dpi + 3, ri)
    return ('<img class="ph" src="%s%s.jpg" alt="§%s§" style="top:%dpx; inset-inline-start:%dpx; width:%dpx; height:%dpx; clip-path:path(\'%s\')">'
            % (A, name, alt, y, x, w, h, path))


def lay(inner, photos=''):
    return '<div class="lay">%s<svg class="fl" viewBox="0 0 1280 720" aria-hidden="true">%s</svg></div>' % (photos, inner)


def ic(body, sw=1.3):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (sw, body))


I = {
    'chart': ic('<path d="M3.5 3.5v17h17"/><path d="M7 17v-4h2.6v4M11.2 17v-6.5h2.6V17M15.4 17V8h2.6v9"/><path d="M6.5 10.5l4-4 3 2.5 5.5-5.5M16.5 3.5h3v3"/>'),
    'gem': ic('<path d="M7 4.5h10l4 5L12 20 3 9.5z"/><path d="M3 9.5h18M9.5 4.5 7.8 9.5 12 20l4.2-10.5-1.7-5"/>'),
    'shield': ic('<path d="M12 3l7.5 2.8v5.7c0 4.6-3.2 7.9-7.5 9.5-4.3-1.6-7.5-4.9-7.5-9.5V5.8z"/><path d="M8.6 12.2l2.4 2.4 4.4-4.6"/>'),
    'rocket': ic('<path d="M13.5 15.5l-5-5C10.6 6.4 14.6 3.6 20.5 3.5c-.1 5.9-2.9 9.9-7 12z"/><circle cx="15.3" cy="8.7" r="1.6"/><path d="M8.5 10.5H5l-2 2.6 4.1.6M13.5 15.5V19l-2.6 2-.6-4.1M7.2 15.3C5.4 16 4.5 17.8 4.3 19.7c1.9-.2 3.7-1.1 4.4-2.9"/>'),
    'layers': ic('<path d="M12 5l8.5 4.6L12 14.2 3.5 9.6z"/><path d="M3.5 13.4L12 18l8.5-4.6"/>'),
    'server': ic('<rect x="6" y="3" width="12" height="4"/><rect x="6" y="8" width="12" height="4"/><rect x="6" y="13" width="12" height="4"/><path d="M12 17v3M7 20h10M8.5 5h.01M10.5 5h.01M8.5 10h.01M10.5 10h.01M8.5 15h.01M10.5 15h.01"/>'),
    'code': ic('<rect x="3" y="4.5" width="18" height="15"/><path d="M3 8h18M5 6.2h.01M7 6.2h.01M10.5 11l-2.5 2.6 2.5 2.6M13.5 11l2.5 2.6-2.5 2.6"/>'),
    'cloud': ic('<path d="M7 18.5a4 4 0 0 1-.6-8 6 6 0 0 1 11.5-1.2A4.6 4.6 0 0 1 17.5 18.5z"/><path d="M10 13.5a2.4 2.4 0 0 1 4.2-1.3M14.2 12.2V11M14 15.3a2.4 2.4 0 0 1-4.2 1.3M9.8 16.6v1.2"/>'),
    'users': ic('<circle cx="12" cy="9" r="2.6"/><circle cx="6" cy="10.2" r="2"/><circle cx="18" cy="10.2" r="2"/><path d="M7.6 17.5c0-2.5 2-4.3 4.4-4.3s4.4 1.8 4.4 4.3M2.6 16.8c0-1.9 1.5-3.4 3.4-3.4M21.4 16.8c0-1.9-1.5-3.4-3.4-3.4"/>'),
    'mobile': ic('<rect x="7" y="2.5" width="10" height="19" rx="1.4"/><path d="M11 19h2"/>'),
    'desktop': ic('<rect x="2.5" y="5" width="12.5" height="9.5" rx=".8"/><path d="M8.7 14.5v3.3M5.8 18h5.8"/><rect x="16.8" y="5" width="4.7" height="13" rx=".7"/><path d="M18.3 8h1.7M18.3 10h1.7"/>'),
    'headset': ic('<circle cx="12" cy="10.5" r="4"/><path d="M5 21c.6-3.6 3.5-5.6 7-5.6s6.4 2 7 5.6M6.6 11V9.5a5.4 5.4 0 0 1 10.8 0V11M17.4 11v1.8a1.8 1.8 0 0 1-1.8 1.8H13"/>'),
    'stairs': ic('<path d="M3 19.5h4v-3.5h4v-3.5h4V9"/><path d="M12.5 10.5l7-7M15.5 3.5h4v4"/>'),
    'target': ic('<circle cx="11" cy="13" r="7.5"/><circle cx="11" cy="13" r="4.3"/><circle cx="11" cy="13" r="1.3"/><path d="M11 13l8.5-8.5M16.5 4.5h3v3"/>'),
    'mountain': ic('<path d="M2 19l6.8-10.5 3.8 5.6 2.8-3.6L22 19z"/><path d="M6.5 12l1.6 1.2 1.6-1.4"/>'),
    'bank': ic('<path d="M3 9.3L12 4.5l9 4.8z"/><path d="M5.5 9.3v7.7M9.2 9.3v7.7M14.8 9.3v7.7M18.5 9.3v7.7M3.5 17.5h17M2.5 20h19"/>'),
    'eye': ic('<path d="M2 12s3.6-6 10-6 10 6 10 6-3.6 6-10 6S2 12 2 12z"/><circle cx="12" cy="12" r="3.2"/>'),
    'idea': ic('<path d="M7.5 13.8a5 5 0 1 1 6.5 0c-.7.6-.9 1.3-.9 2.2H8.4c0-.9-.2-1.6-.9-2.2z"/><path d="M8.6 18.3h4.2M9.4 20.5h2.6M14.5 11.5l3.5-1.6 3 1M17.6 9.8l.6 2.7"/>'),
    'bulb': ic('<path d="M8.3 14.4a5.4 5.4 0 1 1 7.4 0c-.8.7-1.1 1.6-1.1 2.6H9.4c0-1-.3-1.9-1.1-2.6z"/><path d="M9.4 19.3h5.2M10.4 21.5h3.2M12 1.8v1.4M3.8 5.5l1 1M20.2 5.5l-1 1M2 11h1.5M20.5 11H22M5 17l1-1M19 17l-1-1"/>', 1.2),
    'ship': ic('<path d="M3 14.5h18l-2.2 4H5.2z"/><path d="M5.5 14.5v-3.2h13v3.2M8 11.3V8.5h4v2.8M13 11.3V9.5h3.5v1.8M9 8.5V6M2.5 21c1.6 0 1.6-.9 3.2-.9s1.6.9 3.2.9 1.6-.9 3.2-.9 1.6.9 3.2.9 1.6-.9 3.2-.9 1.6.9 3.2.9"/>'),
    'plane': ic('<path d="M12 2.8c.7 0 1.2.8 1.2 1.7v5l7.3 4.3v1.7l-7.3-2.2v4.4l2.1 1.6v1.4L12 20l-3.3.9v-1.4l2.1-1.6v-4.4l-7.3 2.2v-1.7l7.3-4.3v-5c0-.9.5-1.7 1.2-1.7z"/>'),
    'board': ic('<rect x="3" y="5.5" width="18" height="9"/><path d="M8 14.5V21M16 14.5V21M6 5.5V3.5M18 5.5V3.5M3 14.5l1.8 1.4 1.8-1.4 1.8 1.4 1.8-1.4 1.8 1.4 1.8-1.4 1.8 1.4 1.8-1.4 1.8 1.4 1.8-1.4"/>'),
    'gears': ic('<circle cx="14.5" cy="8.5" r="2"/><path d="M14.5 3.5v1.6M14.5 11.9v1.6M9.5 8.5h1.6M17.9 8.5h1.6M11 5l1.1 1.1M16.9 10.9 18 12M11 12l1.1-1.1M16.9 6.1 18 5"/><circle cx="8" cy="16" r="1.6"/><path d="M8 12.2v1.3M8 18.5v1.3M4.2 16h1.3M10.5 16h1.3M5.3 13.3l.9.9M9.8 17.8l.9.9M5.3 18.7l.9-.9M9.8 14.2l.9-.9"/>'),
    'phone': ic('<path d="M5.5 4h3l1.8 4.5-2.3 1.4a10.5 10.5 0 0 0 6.1 6.1l1.4-2.3 4.5 1.8v3a2 2 0 0 1-2 2A15.5 15.5 0 0 1 3.5 6a2 2 0 0 1 2-2z"/>'),
    'pin': ic('<path d="M12 21s-6.2-6.2-6.2-11a6.2 6.2 0 0 1 12.4 0c0 4.8-6.2 11-6.2 11z"/><circle cx="12" cy="10" r="2.1"/>'),
    'mail': ic('<rect x="3" y="5.5" width="18" height="13" rx=".8"/><path d="M3 6.5l9 6.8 9-6.8M3 17.5l6.6-5.7M21 17.5l-6.6-5.7"/>'),
    'up': '<svg viewBox="0 0 24 34" aria-hidden="true"><path d="M12 0 24 13H16.5V34H7.5V13H0z" fill="#4FB2B4"/></svg>',
}
LOGO = ('<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="var(--navy)" fill-rule="evenodd" d="M14 3c10-2 24 1 29 5 4 3 3 24 0 29-3 5-19 9-30 8-6-1-9-5-10-11C2 25 3 13 6 8c2-3 5-4 8-5zm4 9c7-1 14 1 17 3 2 2 2 14 0 17-2 3-12 5-18 4-3 0-5-2-5-6-1-5 0-12 1-15 1-2 3-3 5-3z"/></svg>')

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="gA" x1=".3" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#F07A4C"/><stop offset=".28" stop-color="#F49D72"/><stop offset=".46" stop-color="#FDD9B5"/><stop offset=".64" stop-color="#9ACCC4"/><stop offset=".85" stop-color="#4FB0B3"/></linearGradient>'
               '<linearGradient id="gB" x1=".3" y1="0" x2=".7" y2="1"><stop offset=".12" stop-color="#4FB2B4"/><stop offset=".32" stop-color="#A8D2C9"/><stop offset=".5" stop-color="#FDDDBA"/><stop offset=".68" stop-color="#F5A177"/><stop offset=".88" stop-color="#F07A4C"/></linearGradient>'
               '<linearGradient id="gC" x1="0" y1=".15" x2="1" y2=".85"><stop offset="0" stop-color="#F07A4C"/><stop offset=".35" stop-color="#F7B288"/><stop offset=".55" stop-color="#FDE1C2"/><stop offset=".8" stop-color="#8CC6C0"/><stop offset="1" stop-color="#4FB0B3"/></linearGradient>'
               '<linearGradient id="gD" x1="0" y1=".15" x2="1" y2=".85"><stop offset="0" stop-color="#F28A5E"/><stop offset=".25" stop-color="#4FB2B4"/><stop offset=".5" stop-color="#FDDDBA"/><stop offset=".75" stop-color="#F07A4C"/><stop offset="1" stop-color="#4FB2B4"/></linearGradient>'
               '<linearGradient id="gE" x1=".2" y1="0" x2=".8" y2="1"><stop offset="0" stop-color="#4FB2B4"/><stop offset=".3" stop-color="#FDE3C6"/><stop offset=".55" stop-color="#F7B58C"/><stop offset=".8" stop-color="#F07A4C"/><stop offset="1" stop-color="#4FB2B4"/></linearGradient>'
               '<linearGradient id="gF" x1=".2" y1="0" x2=".8" y2="1"><stop offset="0" stop-color="#F28A5E"/><stop offset=".3" stop-color="#4FB2B4"/><stop offset=".55" stop-color="#FDE3C6"/><stop offset=".8" stop-color="#4FB2B4"/><stop offset="1" stop-color="#F07A4C"/></linearGradient>'
               '<linearGradient id="gG" gradientUnits="userSpaceOnUse" x1="1000" y1="720" x2="1280" y2="350"><stop offset="0" stop-color="#E9E3CD"/><stop offset=".4" stop-color="#FCD9B6"/><stop offset=".75" stop-color="#F6A67D"/><stop offset="1" stop-color="#6CBBB8"/></linearGradient>'
               '<linearGradient id="gH" gradientUnits="userSpaceOnUse" x1="1000" y1="720" x2="1280" y2="350"><stop offset="0" stop-color="#F8A57A"/><stop offset=".45" stop-color="#F07D4F"/><stop offset=".8" stop-color="#58B3B4"/></linearGradient>'
               '<linearGradient id="gPin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6A985"/><stop offset="1" stop-color="#E8653D"/></linearGradient>'
               '<linearGradient id="gSt" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FDD3AA"/><stop offset="1" stop-color="#F07A4C"/></linearGradient>'
               '<linearGradient id="gTl" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#CDE9E8"/><stop offset="1" stop-color="#8FCBCD"/></linearGradient>'
               '</defs>')

STYLE = """  .frame { color: var(--text); }
  .abs { position: absolute; margin: 0; }
  /* طبقة الزخارف والصور: إحداثيات فيزيائية تُعكس كاملة للعربية */
  .lay { position: absolute; inset: 0; direction: ltr; pointer-events: none; }
  html[dir="rtl"] .lay { transform: scaleX(-1); }
  .lay .fl { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; overflow: visible; }
  .ph { position: absolute; display: block; object-fit: cover; }
  /* شارة رقم الشريحة */
  .badge { position: absolute; top: 42px; inset-inline-start: 0; width: 149px; height: 55px; background: linear-gradient(90deg, #FDCB93, #F49A6C 55%, #F07D4F);
           clip-path: polygon(0 0, 137px 0, 149px 27.5px, 137px 55px, 0 55px); color: #FFF; font-size: 30px; font-weight: 700; line-height: 55px; padding-inline-start: 64px; }
  html[dir="rtl"] .badge { background: linear-gradient(270deg, #FDCB93, #F49A6C 55%, #F07D4F); clip-path: polygon(149px 0, 12px 0, 0 27.5px, 12px 55px, 149px 55px); }
  /* العناوين والنصوص */
  .ttl { position: absolute; margin: 0; font-size: 47px; line-height: 54px; font-weight: 700; color: var(--ink); letter-spacing: -0.4px; white-space: nowrap; }
  .ttl .o { color: var(--orange); }
  html[lang="ar"] .ttl { font-size: 46px; line-height: 58px; letter-spacing: 0; font-weight: 800; }
  .p { position: absolute; margin: 0; font-size: 20px; line-height: 28.4px; color: var(--text); }
  html[lang="ar"] .p { font-size: 19.5px; line-height: 30px; }
  .sm { position: absolute; margin: 0; font-size: 18px; line-height: 23px; color: var(--text); }
  html[lang="ar"] .sm { font-size: 17.5px; line-height: 25px; }
  .ft { position: absolute; top: 663px; inset-inline-start: 65px; margin: 0; font-size: 19.5px; line-height: 26px; color: var(--muted); }
  .card { position: absolute; background: var(--card); border-radius: 24px; }
  .h { margin: 0; font-size: 25px; line-height: 32px; font-weight: 700; color: var(--ink); }
  .ctr { text-align: center; }
  .ico { display: grid; place-items: center; }
  .ico svg { width: 100%; height: 100%; }

  /* ===== 1) الغلاف ===== */
  .s1 .bg { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; object-fit: cover; }
  html[dir="rtl"] .s1 .bg { transform: scaleX(-1); }
  .s1 .logo { position: absolute; top: 47px; inset-inline-start: 75px; display: flex; align-items: center; gap: 17px; }
  .s1 .logo svg { width: 47px; height: 49px; flex: none; }
  .s1 .logo p { margin: 0; font-size: 18.5px; line-height: 23px; letter-spacing: 1.6px; color: #1A1A1A; }
  html[lang="ar"] .s1 .logo p { letter-spacing: 0; font-size: 19px; line-height: 25px; }
  .s1 .t1 { top: 281px; inset-inline-start: 61px; font-size: 94px; line-height: 99px; font-weight: 700; color: #14394A; letter-spacing: -0.5px; white-space: nowrap; }
  .s1 .t1 span { display: block; }
  html[lang="ar"] .s1 .t1 { font-size: 96px; line-height: 108px; top: 270px; font-weight: 800; letter-spacing: 0; }
  .s1 .t2 { top: 501px; inset-inline-start: 78px; font-size: 28px; line-height: 38px; letter-spacing: 7.2px; color: #111; white-space: nowrap; }
  html[lang="ar"] .s1 .t2 { letter-spacing: 0; font-size: 28px; top: 508px; }
  .s1 .thumb { position: absolute; border-radius: 22px; background: linear-gradient(135deg, #A9DAD8, #D7EEEC 60%, #EAF5F3); box-shadow: 0 10px 22px rgb(60 90 95 / .18); }
  .s1 .mini { position: absolute; overflow: hidden; background: #FFF; direction: ltr; }
  .s1 .mini > .mframe { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; overflow: hidden; background: var(--bg); color: var(--text); transform-origin: 0 0; }
  html[dir="rtl"] .s1 .mini > .mframe { transform-origin: 100% 0; }
  .s1 .th1 { top: 97px; inset-inline-start: 649px; width: 259px; height: 159px; } .s1 .th1 .mini { top: 16px; inset-inline-start: 16px; width: 224px; height: 126px; }
  .s1 .th2 { top: 179px; inset-inline-start: 917px; width: 303px; height: 186px; } .s1 .th2 .mini { top: 20px; inset-inline-start: 20px; width: 262px; height: 147px; }
  .s1 .th3 { top: 372px; inset-inline-start: 731px; width: 408px; height: 251px; } .s1 .th3 .mini { top: 26px; inset-inline-start: 26px; width: 355px; height: 200px; }

  /* ===== 2) كلمة الترحيب ===== */
  .s2 .vl { position: absolute; top: 120px; inset-inline-start: 64px; width: 2px; height: 196px; background: #D9D9D9; }
  .s2 .qt { fill: none; stroke: #EFEFEF; stroke-width: 7; }
  .s2 .t2a { top: 343px; inset-inline-start: 64px; line-height: 52px; }
  .s2 .ceo { top: 304px; inset-inline-start: 932px; font-size: 38px; line-height: 50px; font-weight: 700; color: #FFF; }
  .s2 .tag { position: absolute; top: 359px; inset-inline-start: 906px; width: 291px; height: 63px; background: linear-gradient(90deg, #FBC59C, #F49768 45%, #F07D4F);
             clip-path: polygon(14px 0, 279px 0, 291px 31.5px, 279px 63px, 14px 63px, 0 31.5px); filter: drop-shadow(0 6px 6px rgb(0 0 0 / .15));
             color: #FFF; font-size: 28px; font-weight: 700; line-height: 63px; padding-inline-start: 32px; }
  html[dir="rtl"] .s2 .tag { background: linear-gradient(270deg, #FBC59C, #F49768 45%, #F07D4F); }
  html[lang="ar"] .s2 .ceo { inset-inline-start: 800px; width: 213px; text-align: end; font-size: 29px; top: 310px; }
  .s2 .tx { top: 446px; inset-inline-start: 1048px; width: 152px; }

  /* ===== 3) من نحن ===== */
  .s3 .c1 { top: 276px; inset-inline-start: 557px; width: 403px; height: 120px; }
  .s3 .c2 { top: 456px; inset-inline-start: 330px; width: 532px; height: 120px; }
  .s3 .ttl .n { color: var(--navy); }

  /* ===== 4) الهدف ===== */
  .s4 .ob { position: absolute; width: 305px; height: 270px; border-radius: 46px; background: linear-gradient(45deg, #FFE2C5 0%, #F6E2CD 35%, #DCE2D6 60%, #BBDFE2 100%); }
  html[dir="rtl"] .s4 .ob { background: linear-gradient(-45deg, #FFE2C5 0%, #F6E2CD 35%, #DCE2D6 60%, #BBDFE2 100%); }
  .s4 .ob .ico { position: absolute; top: 45px; inset-inline-start: 120px; width: 64px; height: 64px; color: #222; }
  .s4 .ob .h { position: absolute; top: 125px; inset-inline-start: 0; width: 100%; text-align: center; }
  .s4 .ob .sm { top: 166px; inset-inline-start: 40px; width: 225px; text-align: center; }

  /* ===== 5) الخدمات ===== */
  .s5 .sv { position: absolute; top: 376px; width: 274px; height: 251px; border-radius: 40px; background: var(--card); }
  .dmd { position: absolute; display: grid; place-items: center; color: #FFF; }
  .dmd::before { content: ""; position: absolute; inset: 15%; border-radius: 22%; background: linear-gradient(135deg, #FDC690, #F49A6C 50%, #E9673F); transform: rotate(45deg); }
  .dmd svg { position: relative; width: 38%; height: 38%; }
  .s5 .dmd { top: 307px; width: 140px; height: 140px; }
  .s5 .sv .h { position: absolute; top: 96px; inset-inline-start: 0; width: 100%; text-align: center; }
  .s5 .sv .sm { top: 140px; inset-inline-start: 30px; width: 214px; text-align: center; }

  /* ===== 6) ما نقدّمه ===== */
  .s6 .dmd { width: 100px; height: 100px; }
  .s6 .b { position: absolute; margin: 0; width: 180px; font-size: 20px; line-height: 25px; font-weight: 700; color: var(--ink); }
  .s6 .sm { width: 335px; }

  /* ===== 7 و8) الرسالة والرؤية ===== */
  .mv { position: absolute; top: 307px; width: 238px; height: 333px; border-radius: 30px; background: var(--card); }
  .mv .ci { position: absolute; top: 36px; inset-inline-start: 71px; width: 97px; height: 97px; border-radius: 50%; background: linear-gradient(225deg, #F8C2AE, #F39A7B 45%, #EE7B55); color: #FFF; display: grid; place-items: center; }
  .mv .ci svg { width: 50%; height: 50%; }
  .mv .h { position: absolute; top: 165px; inset-inline-start: 0; width: 100%; text-align: center; }
  .mv .sm { top: 211px; inset-inline-start: 22px; width: 194px; text-align: center; }

  /* ===== 9) الفريق ===== */
  .s9 .tc { position: absolute; width: 271px; height: 199px; border-radius: 24px; background: var(--card); }
  .s9 .tc .nm { position: absolute; top: 108px; inset-inline-start: 0; width: 100%; text-align: center; margin: 0; }
  .s9 .tc .nm b { display: block; font-size: 22px; line-height: 30px; color: var(--ink); }
  .s9 .tc .nm span { display: block; font-size: 18px; line-height: 27px; color: var(--text); }
  .s9 .tw { position: absolute; filter: drop-shadow(0 10px 8px rgb(0 0 0 / .22)); }
  .s9 .tw img { position: absolute; top: 0; inset-inline-start: 0; width: 190px; height: 190px; object-fit: cover; }

  /* ===== 10) المنتجات ===== */
  .s10 .pr { position: absolute; border-radius: 32px; object-fit: cover; }
  .s10 .pt { position: absolute; margin: 0; font-size: 24px; line-height: 32px; font-weight: 700; color: var(--ink); }
  .s10 .sm { width: 205px; }

  /* ===== 11) تحليل المنافسين ===== */
  .s11 .q { position: absolute; width: 261px; height: 261px; border-radius: 42px; background: var(--card); }
  .s11 .ax { stroke: #D9D9D9; stroke-width: 3; fill: none; } .s11 .axh { fill: #D9D9D9; }
  .s11 .al { position: absolute; margin: 0; font-size: 18px; line-height: 24px; color: var(--ink); }
  .s11 .vt { transform: rotate(-90deg); transform-origin: center; width: 120px; text-align: center; }
  .s11 .bub { position: absolute; width: 145px; height: 145px; border-radius: 50%; display: grid; place-items: center; text-align: center; color: #FFF; font-size: 18px; line-height: 21px; font-weight: 700; }
  .s11 .bt { background: linear-gradient(225deg, #8FD0D0, #5AB5B7 55%, #4BABAE); }
  .s11 .bo { background: linear-gradient(225deg, #EE9278, #E86A48 55%, #E0532F); }
  .s11 .adv { top: 374px; inset-inline-start: 65px; width: 507px; height: 88px; border-radius: 20px; }
  .s11 .ab { position: absolute; top: 18px; inset-inline-start: 24px; margin: 0; width: 140px; font-size: 20px; line-height: 25px; font-weight: 700; color: var(--ink); }
  .s11 .pc { top: 485px; width: 247px; height: 151px; border-radius: 22px; }
  .s11 .pc .b2 { position: absolute; top: 24px; inset-inline-start: 24px; margin: 0; font-size: 20px; line-height: 28px; font-weight: 700; color: var(--ink); }
  .s11 .pc .sm { top: 64px; inset-inline-start: 24px; width: 205px; font-size: 16px; line-height: 20px; }
  html[lang="ar"] .s11 .pc .sm { font-size: 16px; line-height: 22px; }

  /* ===== 12) المشكلة ===== */
  .s12 .sol { top: 411px; inset-inline-start: 65px; width: 507px; height: 199px; border-radius: 24px; }
  .s12 .bulb { position: absolute; top: 34px; inset-inline-start: 38px; width: 72px; height: 72px; color: #333; }
  .s12 .sh { position: absolute; top: 25px; inset-inline-start: 138px; margin: 0; font-size: 24px; line-height: 34px; font-weight: 700; color: var(--ink); }
  .s12 .sm { top: 65px; inset-inline-start: 138px; width: 340px; }

  /* ===== 13) حجم السوق ===== */
  .s13 .cc { position: absolute; border-radius: 50%; }
  .s13 .cv { position: absolute; inset-inline-start: 529px; width: 200px; margin: 0; text-align: center; font-size: 28px; line-height: 36px; font-weight: 700; color: #FFF; }
  .s13 .mi { position: absolute; width: 94px; height: 94px; border-radius: 50%; display: grid; place-items: center; color: #FFF; }
  .s13 .mi svg { width: 46%; height: 46%; }
  .s13 .mb { position: absolute; margin: 0; font-size: 20px; line-height: 28px; font-weight: 700; color: var(--ink); }
  .s13 .sm { width: 190px; }

  /* ===== 14) الحصة السوقية العالمية ===== */
  .s14 .map { fill: #D9D9D9; }
  .s14 .pinb { fill: url(#gPin); } .s14 .pinw { fill: #FFF; opacity: .85; }
  .s14 .gc { width: 368px; height: 151px; inset-inline-start: 65px; }
  .s14 .gc .ico { position: absolute; top: 30px; inset-inline-start: 32px; width: 60px; height: 60px; color: #222; }
  .s14 .gc .b2 { position: absolute; top: 27px; inset-inline-start: 113px; margin: 0; font-size: 22px; line-height: 30px; font-weight: 700; color: var(--ink); }
  .s14 .gc .sm { top: 68px; inset-inline-start: 113px; width: 235px; }
  .s14 .up { position: absolute; top: 166px; inset-inline-start: 831px; width: 24px; height: 40px; }
  .s14 .big { top: 100px; inset-inline-start: 860px; font-size: 104px; line-height: 124px; font-weight: 700; color: var(--orange); letter-spacing: -2px; }

  /* ===== 15) تواصل معنا ===== */
  .frame.s15 { background: linear-gradient(160deg, #E35B39 0%, #E66B4B 35%, #EB8366 70%, #EE9A84 100%); color: #FFF; }
  .s15 .ttl { color: #FFF; }
  .s15 .p, .s15 .sm { color: #FFF; }
  .s15 .ph { filter: drop-shadow(0 0 0 transparent); }
  .s15 .shadow { position: absolute; top: 0; inset-inline-start: 0; }
  .s15 .ci { position: absolute; width: 41px; height: 41px; border-radius: 50%; background: rgb(255 255 255 / .3); color: #FFF; display: grid; place-items: center; }
  .s15 .ci svg { width: 52%; height: 52%; }
  .s15 .lb { position: absolute; margin: 0; font-size: 22px; line-height: 30px; font-weight: 700; color: #FFF; }"""


def badge(n):
    return '<span class="badge"><bdi dir="ltr">%d</bdi></span>' % n


FT = '<p class="ft">§FT§</p>'

# ---------- 1) الغلاف ----------
S1 = ('\n    <img class="bg" src="' + A + 'cover.jpg" alt="§ALT1§">'
      '\n    <div class="logo">' + LOGO + '<p>§LOGO1§<br>§LOGO2§</p></div>'
      '\n    <h1 class="abs t1"><span>§C1§</span><span>§C2§</span></h1><p class="abs t2">§KICK§</p>'
      '\n    <div class="thumb th1"><div class="mini" data-src="3" data-w="224"></div></div>'
      '<div class="thumb th2"><div class="mini" data-src="2" data-w="262"></div></div>'
      '<div class="thumb th3"><div class="mini" data-src="9" data-w="355"></div></div>\n  ')

# ---------- 2) كلمة الترحيب ----------
QUOTES = ('<path class="qt" d="M287 47H232C200 47 184 66 184 100V252H287V145H250C250 118 260 105 287 103Z"/>'
          '<path class="qt" d="M449 47H394C362 47 346 66 346 100V252H449V145H412C412 118 422 105 449 103Z"/>')
S2 = ('\n    ' + lay(QUOTES + ring(806.5, 230, 376.5, 39.3)
              + '<polygon fill="url(#gSt)" points="1062,720 1280,502 1280,548 1108,720"/><polygon fill="url(#gTl)" points="1112,720 1280,552 1280,720"/>',
              dphoto(806.5, 230, 376.5, 39.3, 'p2', 'ALT2', (513, 0, 587, 524))) +
      '\n    ' + badge(2) + '<i class="vl"></i>'
      '\n    <h1 class="ttl t2a"><span class="o">§T2A§</span><br>§T2B§</h1>'
      '\n    <p class="p" style="top:475px; inset-inline-start:65px; width:420px">§P4§</p>'
      '\n    <p class="abs ceo">§CEO§</p><span class="tag">§NAME§</span><p class="sm tx">§TXT2§</p>'
      '\n    ' + FT + '\n  ')

# ---------- 3) من نحن ----------
S3 = ('\n    <div class="card c1"></div><div class="card c2"></div>'
      '\n    ' + lay(ring(1170, 300, 276, 30.8) + ring(34, 605, 375, 41),
                     dphoto(1170, 300, 276, 30.8, 'p3a', 'ALT3', (958, 88, 322, 424)) + dphoto(34, 605, 375, 41, 'p3b', 'ALT3B', (0, 317, 322, 403))) +
      '\n    ' + badge(3) +
      '\n    <h1 class="ttl" style="top:46px; inset-inline-start:184px"><span class="o">§T3A§</span> <span class="n">§T3B§</span></h1>'
      '\n    <p class="p" style="top:116px; inset-inline-start:184px; width:430px">§P4§</p>'
      '\n    <p class="sm" style="top:303px; inset-inline-start:593px; width:250px">§TXT3§</p>'
      '<p class="sm" style="top:483px; inset-inline-start:442px; width:385px">§TXT3B§</p>'
      '\n    <p class="ft" style="inset-inline-start:422px">§FT§</p>\n  ')

# ---------- 4) الهدف ----------
OB = [(571, 75, 'chart'), (910, 75, 'gem'), (571, 375, 'shield'), (910, 375, 'rocket')]
S4 = ('\n    ' + lay(ring(230, 845, 420, 40)) +
      '\n    ' + badge(4) +
      '\n    <h1 class="ttl" style="top:112px; inset-inline-start:64px"><span class="o">§T4A§</span> §T4B§</h1>'
      '\n    <p class="p" style="top:184px; inset-inline-start:65px; width:430px">§P4§</p>' +
      ''.join('\n    <div class="ob" style="top:%dpx; inset-inline-start:%dpx"><span class="ico">%s</span><h2 class="h">§PH§</h2><p class="sm">§TXT4§</p></div>' % (y, x, I[i]) for x, y, i in OB) +
      '\n    ' + FT + '\n  ')

# ---------- 5) الخدمات ----------
SV = [(64, 'layers'), (357, 'server'), (650, 'code'), (942, 'cloud')]
S5 = ('\n    ' + lay(ring(928, -162, 420, 40)) +
      '\n    ' + badge(5) +
      '\n    <h1 class="ttl" style="top:112px; inset-inline-start:64px"><span class="o">§T5A§</span> §T5B§</h1>'
      '\n    <p class="p" style="top:184px; inset-inline-start:65px; width:625px">§P3§</p>' +
      ''.join('\n    <div class="sv" style="inset-inline-start:%dpx"><h2 class="h">§PH§</h2><p class="sm">§TXT4§</p></div><span class="dmd" style="inset-inline-start:%dpx">%s</span>' % (x, x + 72, I[i]) for x, i in SV) +
      '\n    ' + FT + '\n  ')

# ---------- 6) ما نقدّمه ----------
ROWS6 = [(267, 'users'), (379, 'mobile'), (491, 'desktop'), (603, 'headset')]
S6 = ('\n    ' + lay(ring(231, 384, 271, 30.8), dphoto(231, 384, 271, 30.8, 'p6', 'ALT6', (25, 178, 412, 412))) +
      '\n    ' + badge(6) +
      '\n    <h1 class="ttl" style="top:61px; inset-inline-start:541px"><span class="o">§T6A§</span> §T6B§</h1>'
      '\n    <p class="p" style="top:134px; inset-inline-start:542px; width:690px">§P2§</p>' +
      ''.join('\n    <span class="dmd" style="top:%dpx; inset-inline-start:540px">%s</span><p class="b" style="top:%dpx; inset-inline-start:668px">§B6§</p><p class="sm" style="top:%dpx; inset-inline-start:888px">§TXT6§</p>' % (y - 50, I[i], y - 26, y - 23) for y, i in ROWS6) +
      '\n    ' + FT + '\n  ')

# ---------- 7 و8) الرسالة والرؤية ----------
def mv_slide(n, ta, tb, icons, photo, alt):
    return ('\n    ' + lay(ring(1071, 220, 311, 35.4), dphoto(1071, 220, 311, 35.4, photo, alt, (835, 0, 445, 456))) +
            '\n    ' + badge(n) +
            '\n    <h1 class="ttl" style="top:112px; inset-inline-start:64px"><span class="o">§%s§</span> §%s§</h1>' % (ta, tb) +
            '\n    <p class="p" style="top:184px; inset-inline-start:65px; width:625px">§P3§</p>' +
            ''.join('\n    <div class="mv" style="inset-inline-start:%dpx"><span class="ci">%s</span><h2 class="h">§PH§</h2><p class="sm">§TXT7§</p></div>' % (x, I[i]) for x, i in zip([64, 317, 569], icons)) +
            '\n    ' + FT + '\n  ')


S7 = mv_slide(7, 'T7A', 'T7B', ['stairs', 'target', 'mountain'], 'p7', 'ALT7')
S8 = mv_slide(8, 'T8A', 'T8B', ['bank', 'eye', 'idea'], 'p8', 'ALT8')

# ---------- 9) الفريق ----------
TEAM = [(508, 143), (794, 143), (1081, 143), (508, 462), (794, 462), (1081, 462)]
def team_photo(k, cx, cy):
    path = dia(95, 95, 93 + KK * 28, 28)
    return ('<div class="tw" style="top:%dpx; inset-inline-start:%dpx; width:190px; height:190px"><img src="%steam%d.jpg" alt="§ALT9§" style="clip-path:path(\'%s\')"></div>'
            % (cy - 95, cx - 95, A, k + 1, path))


S9 = ('\n    ' + lay(ring(-155, 497, 300, 37)) +
      ''.join('\n    <div class="tc" style="top:%dpx; inset-inline-start:%dpx"><p class="nm"><b>§PH§</b><span>§ST§</span></p></div>' % (cy + 1, cx - 136) for cx, cy in TEAM) +
      '\n    <div class="lay">' + ''.join(team_photo(k, cx, cy) for k, (cx, cy) in enumerate(TEAM)) + '</div>'
      '\n    ' + badge(9) +
      '\n    <h1 class="ttl" style="top:116px; inset-inline-start:64px; line-height:52px"><span class="o">§T9A§</span><br>§T9B§</h1>'
      '\n    <p class="p" style="top:236px; inset-inline-start:65px; width:285px">§P9§</p>'
      '\n    ' + FT + '\n  ')

# ---------- 10) المنتجات ----------
S10 = ('\n    ' + lay(ring(1372, 650, 300, 37, 'gE', 'gF')) +
       '\n    <img class="pr" src="' + A + 'prod1.jpg" alt="§ALT10§" style="top:59px; inset-inline-start:952px; width:264px; height:288px">'
       '<img class="pr" src="' + A + 'prod2.jpg" alt="§ALT10§" style="top:359px; inset-inline-start:392px; width:264px; height:287px">'
       '<img class="pr" src="' + A + 'prod3.jpg" alt="§ALT10§" style="top:359px; inset-inline-start:672px; width:264px; height:287px">'
       '\n    ' + badge(10) +
       '\n    <h1 class="ttl" style="top:125px; inset-inline-start:64px; line-height:52px"><span class="o">§T10A§</span><br>§T10B§</h1>'
       '\n    <p class="p" style="top:462px; inset-inline-start:65px; width:285px">§P10§</p>'
       '\n    <h2 class="pt" style="top:86px; inset-inline-start:414px"><bdi>§PR1§</bdi></h2><p class="sm" style="top:136px; inset-inline-start:415px">§PRT§</p>'
       '\n    <h2 class="pt" style="top:86px; inset-inline-start:694px"><bdi>§PR2§</bdi></h2><p class="sm" style="top:136px; inset-inline-start:695px">§PRT§</p>'
       '\n    <h2 class="pt" style="top:395px; inset-inline-start:974px"><bdi>§PR3§</bdi></h2><p class="sm" style="top:445px; inset-inline-start:975px">§PRT§</p>'
       '\n    ' + FT + '\n  ')

# ---------- 11) تحليل المنافسين ----------
S11 = ('\n    ' + lay(ring(484, -255, 420, 37) +
               '<path class="ax" d="M650 92V637H1206"/><path class="axh" d="M643 96L650 82L657 96Z"/><path class="axh" d="M1201 630L1215 637L1201 644Z"/>') +
       '\n    <div class="q" style="top:83px; inset-inline-start:676px"></div><div class="q" style="top:83px; inset-inline-start:954px"></div>'
       '<div class="q" style="top:357px; inset-inline-start:676px"></div><div class="q" style="top:357px; inset-inline-start:954px"></div>'
       '\n    <p class="al vt" style="top:201px; inset-inline-start:565px">§AX1§</p><p class="al vt" style="top:473px; inset-inline-start:565px">§AX2§</p>'
       '<p class="al" style="top:645px; inset-inline-start:763px; width:100px; text-align:center">§AX3§</p><p class="al" style="top:645px; inset-inline-start:1021px; width:100px; text-align:center">§AX4§</p>'
       '\n    <span class="bub bt" style="top:163px; inset-inline-start:734px"><span>§CP2§</span></span><span class="bub bt" style="top:395px; inset-inline-start:896px"><span>§CP1§</span></span>'
       '<span class="bub bo" style="top:101px; inset-inline-start:1018px"><span>§YC§</span></span>'
       '\n    ' + badge(11) +
       '\n    <h1 class="ttl" style="top:124px; inset-inline-start:64px; line-height:52px"><span class="o">§T11A§</span><br>§T11B§</h1>'
       '\n    <p class="p" style="top:254px; inset-inline-start:65px; width:385px">§P11§</p>'
       '\n    <div class="card adv"><p class="ab">§ADV§</p><p class="sm" style="top:20px; inset-inline-start:221px; width:260px">§TXT11§</p></div>'
       '\n    <div class="card pc" style="inset-inline-start:65px"><p class="b2">§PH§</p><p class="sm">§TXT11§</p></div>'
       '<div class="card pc" style="inset-inline-start:326px"><p class="b2">§PH§</p><p class="sm">§TXT11§</p></div>'
       '\n    ' + FT + '\n  ')

# ---------- 12) المشكلة ----------
def sqring(cx, cy, h, t, R, ri, ga='gC', gb='gD'):
    rm = (R + ri) / 2
    return ('<path fill-rule="evenodd" fill="url(#%s)" d="%s %s"/><path fill-rule="evenodd" fill="url(#%s)" d="%s %s"/>'
            % (ga, sq(cx, cy, h, R), sq(cx, cy, h - t, rm), gb, sq(cx, cy, h - t, rm), sq(cx, cy, h - 2 * t, ri)))


P12 = sq(912.5 - 688, 359.5 - 136, 222, 58)
S12 = ('\n    ' + lay('<rect x="1205" y="443" width="80" height="31" fill="#FBC59F"/><rect x="1205" y="475" width="80" height="31" fill="#6CBDBC"/>'
                    '<rect x="953" y="652" width="32" height="70" fill="#FBC59F"/><rect x="986" y="652" width="32" height="70" fill="#FCE0C3"/>'
                    + sqring(912.5, 359.5, 300.5, 40, 140, 58),
                    '<img class="ph" src="' + A + 'p12.jpg" alt="§ALT12§" style="top:136px; inset-inline-start:688px; width:448px; height:448px; clip-path:path(\'' + P12 + '\')">') +
       '\n    ' + badge(12) +
       '\n    <h1 class="ttl" style="top:112px; inset-inline-start:64px"><span class="o">§T12A§</span> §T12B§</h1>'
       '\n    <p class="p" style="top:184px; inset-inline-start:65px; width:430px">§P4§</p>'
       '\n    <p class="p" style="top:325px; inset-inline-start:65px; width:430px">§P12B§</p>'
       '\n    <div class="card sol"><span class="bulb ico">' + I['bulb'] + '</span><h2 class="sh">§SOL§</h2><p class="sm">§TXT12§</p></div>'
       '\n    ' + FT + '\n  ')

# ---------- 13) حجم السوق ----------
CIRC = [(224, '#F8DCD6'), (182, '#F5BEAF'), (141, '#EE9E88'), (100, '#E45A35')]
MI = [(65, 291, '#F8DCD6', 'gem', '#E45A35'), (65, 526, '#EE9E88', 'gears', '#FFF'), (918, 291, '#F5BEAF', 'board', '#FFF'), (918, 526, '#E45A35', 'users', '#FFF')]
S13 = ('\n    ' + lay(ring(985, -265, 420, 37)) +
       ''.join('\n    <span class="cc" style="top:%dpx; inset-inline-start:%dpx; width:%dpx; height:%dpx; background:%s"></span>' % (670 - 2 * r, 629 - r, 2 * r, 2 * r, c) for r, c in CIRC) +
       '\n    <p class="cv" style="top:248px"><bdi dir="ltr">§M1§</bdi></p><p class="cv" style="top:335px"><bdi dir="ltr">§M2§</bdi></p>'
       '<p class="cv" style="top:419px"><bdi dir="ltr">§M3§</bdi></p><p class="cv" style="top:557px"><bdi dir="ltr">§M4§</bdi></p>' +
       ''.join('\n    <span class="mi" style="top:%dpx; inset-inline-start:%dpx; background:%s; color:%s">%s</span><p class="mb" style="top:%dpx; inset-inline-start:%dpx">§PH§</p><p class="sm" style="top:%dpx; inset-inline-start:%dpx">§TXT4§</p>'
               % (y, x, bgc, fg, I[i], y + 1, x + 115, y + 42, x + 115) for x, y, bgc, i, fg in MI) +
       '\n    ' + badge(13) +
       '\n    <h1 class="ttl" style="top:46px; inset-inline-start:184px"><span class="o">§T13A§</span> §T13B§</h1>'
       '\n    <p class="sm" style="top:124px; inset-inline-start:65px; width:660px; font-size:18.5px; line-height:25px">§P13§</p>'
       '\n    ' + FT + '\n  ')

# ---------- 14) الحصة السوقية العالمية ----------
# خريطة العالم: مسار متتبَّع من صورة الشريحة الأصلية (رمادي فاتح)
MAP_D = 'M1127 586 1121 587 1122 591 1124 591ZM1180 586 1178 585 1165 596 1165 598 1171 599 1178 592ZM1180 572 1181 579 1179 582 1182 582 1182 586 1184 586 1188 578 1185 578ZM928 517 926 517 923 523 917 527 916 541 918 548 921 548 923 546 929 527ZM1140 557 1132 540 1132 536 1124 533 1123 527 1116 515 1114 517 1115 525 1112 530 1103 523 1104 517 1095 516 1094 518 1092 517 1088 523 1082 521 1079 526 1073 526 1074 533 1072 535 1063 536 1055 544 1063 563 1062 567 1060 568 1063 572 1071 569 1078 570 1081 563 1088 563 1093 561 1101 567 1100 570 1102 570 1105 566 1111 573 1112 578 1116 580 1124 580 1130 577 1133 569 1140 562ZM1083 507 1081 506 1078 511ZM1050 504 1052 507 1059 507 1056 504ZM1070 489 1068 495 1072 494 1077 499 1076 495 1073 492 1077 490ZM1093 489 1093 491 1097 492 1096 497 1099 496 1100 498 1105 499 1109 503 1107 507 1111 507 1113 511 1115 511 1121 505 1127 512 1130 513 1129 509 1118 496 1109 491 1100 491 1095 488ZM1080 484 1071 485 1071 487 1076 487ZM1083 470 1082 466 1074 468 1079 472ZM991 465 989 467 989 474 991 474 992 472ZM1048 464 1045 465 1040 473 1030 477 1029 479 1020 474 1028 484 1031 496 1037 499 1043 505 1048 505 1047 503 1044 503 1040 500 1044 486 1046 486 1052 494 1058 496 1062 496 1062 491 1066 486 1064 479 1066 475 1064 471ZM1074 460 1074 463 1078 463 1076 460ZM1074 443 1071 447 1062 448 1060 450 1069 451 1073 455 1071 457 1072 458 1074 455 1078 454 1072 452 1075 447ZM657 433 664 434 663 432ZM1073 428 1070 430 1070 433 1072 432ZM852 395 855 399 858 399 856 395ZM1123 383 1115 379 1111 384 1109 396 1101 402 1094 402 1089 406 1090 410 1092 411 1094 407 1098 408 1100 405 1103 406 1106 403 1110 402 1114 393 1112 387ZM709 367 708 372 719 373 717 368ZM777 329 778 332 783 334 784 336 797 334 797 332 792 329ZM620 312 624 313 626 317 630 315 629 311ZM640 311 637 310 634 313 639 313ZM616 305 616 309 619 306 623 306 624 308 628 307 627 304ZM491 321 492 324 496 324 501 328 499 330 496 328 488 329 488 331 492 333 500 331 501 332 500 335 492 337 491 340 494 344 498 342 500 346 503 345 508 347 495 356 507 354 511 350 516 351 518 349 516 346 519 341 521 342 520 344 527 344 530 340 548 345 552 351 557 353 558 360 561 361 561 355 567 362 568 368 574 371 576 377 575 388 580 402 586 404 589 407 592 415 594 416 609 408 612 411 614 429 618 441 622 444 623 448 629 448 631 450 636 448 641 453 650 456 652 462 658 467 664 469 664 467 667 466 670 469 670 481 663 488 663 501 667 505 672 521 682 528 685 532 685 555 683 556 682 566 678 576 678 592 675 595 676 600 674 605 676 606 677 614 683 619 694 619 687 613 687 609 693 603 693 600 691 600 690 598 697 590 694 585 700 585 700 582 702 580 709 580 711 573 708 570 708 566 710 566 711 570 716 571 720 567 722 561 728 555 728 549 732 545 743 541 747 532 747 521 754 512 756 502 746 494 740 494 732 489 729 490 727 487 722 490 720 488 726 483 719 474 716 472 711 473 708 469 689 460 661 466 657 460 658 451 656 449 650 450 648 448 650 436 644 436 642 442 635 443 629 436 630 424 626 421 633 419 636 414 637 416 645 417 646 415 654 414 655 416 657 415 659 417 659 421 662 426 664 426 662 412 673 402 672 396 675 396 677 389 685 388 684 383 691 379 693 380 693 383 705 379 704 376 701 377 700 374 697 375 696 370 686 372 685 370 688 367 697 366 700 369 703 365 708 365 709 363 712 365 714 360 708 354 704 354 696 342 691 347 689 347 685 344 686 341 678 338 670 338 669 346 672 349 672 352 668 355 666 353 668 362 664 363 659 353 651 353 645 350 640 350 637 346 637 340 645 333 650 333 651 330 653 332 653 335 657 333 664 335 658 330 654 330 652 328 662 326 663 324 660 322 668 318 673 322 671 326 674 326 676 323 680 324 674 330 669 330 669 333 674 332 687 337 696 337 691 329 692 328 699 331 703 327 699 327 694 323 692 324 689 318 677 315 671 311 657 311 653 315 652 310 646 311 644 313 646 318 655 320 650 325 648 324 648 321 644 322 638 315 635 315 637 323 633 326 631 324 631 320 629 320 628 325 614 325 613 323 615 321 622 320 622 318 617 317 615 315 615 311 611 310 613 308 613 305 609 305 607 303 580 304 573 312 550 322 541 320 538 317 512 317 509 315 505 318ZM1191 322 1188 320 1174 319 1172 322 1164 319 1152 320 1145 316 1134 317 1128 313 1119 313 1114 310 1116 308 1119 308 1119 306 1117 305 1105 305 1105 307 1111 308 1111 312 1108 315 1094 316 1091 318 1088 315 1088 310 1078 310 1072 313 1068 311 1057 311 1056 309 1058 305 1053 303 1043 304 1041 302 1033 302 1029 305 1024 305 1020 302 1016 306 1008 306 999 311 991 311 998 318 996 320 988 313 984 313 981 318 978 314 978 321 984 319 987 323 984 325 980 323 974 329 971 328 975 323 975 314 969 311 963 316 963 318 967 322 966 323 952 320 948 323 932 323 929 325 923 325 921 327 921 323 917 322 916 329 910 329 908 333 900 333 898 331 899 328 908 328 911 325 907 322 897 322 881 315 872 315 860 321 853 329 843 333 840 337 828 336 821 338 818 341 818 346 834 348 840 347 845 349 849 345 852 353 857 353 861 351 862 347 865 344 865 342 862 340 863 337 869 335 872 329 879 330 871 336 872 342 875 343 878 341 885 341 887 344 882 346 875 346 876 349 870 350 868 357 850 357 848 351 845 351 845 358 840 359 836 363 818 355 816 360 815 378 808 395 810 398 813 398 815 400 822 399 827 395 826 392 833 388 835 383 841 384 846 381 851 387 857 389 862 396 862 389 858 387 852 380 854 378 866 388 869 393 870 401 876 397 876 394 874 392 878 389 881 391 881 396 886 400 899 399 900 405 898 410 895 413 889 412 885 414 884 411 877 411 872 409 868 415 865 415 847 405 851 403 849 398 833 398 822 403 816 403 810 407 808 416 798 423 794 434 796 444 793 450 793 458 803 465 806 473 811 477 816 474 825 474 829 470 834 470 840 477 845 475 849 478 846 490 852 497 854 510 856 513 852 520 851 526 855 537 860 543 859 552 863 558 865 569 869 570 874 567 883 566 893 555 893 547 899 544 898 535 909 522 909 511 905 503 906 498 912 489 923 479 930 464 930 459 927 459 920 463 914 462 912 454 901 441 900 431 896 422 897 419 901 421 907 437 912 442 916 456 920 456 928 451 939 447 944 442 948 434 943 429 944 427 959 427 961 425 965 428 968 425 978 421 981 428 981 435 977 443 976 450 983 464 983 468 985 469 990 460 990 449 1004 435 1009 435 1012 433 1018 442 1046 447 1055 437 1064 431 1074 420 1074 411 1069 404 1074 400 1074 398 1069 398 1066 394 1073 388 1074 393 1079 390 1081 393 1080 396 1084 398 1083 404 1085 405 1089 401 1089 397 1086 392 1093 384 1099 384 1110 373 1114 362 1115 374 1117 376 1117 371 1119 369 1117 363 1118 360 1112 358 1107 359 1102 356 1112 349 1115 345 1132 344 1139 346 1148 338 1151 338 1152 341 1156 340 1157 341 1147 347 1142 353 1144 360 1143 365 1145 365 1156 354 1157 345 1159 343 1173 342 1181 338 1190 337 1188 333 1191 331ZM966 302 961 304 945 305 934 312 932 315 938 318 942 318 942 311 952 306 962 307 966 304ZM631 300 646 308 664 308 662 306 644 306 637 301ZM614 297 615 299 625 301 625 299 621 296ZM790 285 785 284 777 289 771 281 770 275 755 277 754 276 758 274 752 272 736 273 729 276 725 281 721 279 721 283 717 286 712 284 701 286 699 290 694 291 693 295 681 301 683 301 687 305 689 305 691 302 692 304 701 304 709 307 712 313 712 317 714 318 714 322 717 323 715 327 720 336 726 341 734 343 735 337 738 336 739 331 750 329 753 324 761 324 768 321 764 316 765 314 767 314 770 319 773 318 771 310 778 310 780 304 778 298 785 290 790 287Z'
PINS = [(576, 280), (612, 374), (687, 426), (814, 322), (932, 373), (980, 381), (1043, 429)]


def pin(x, y):
    return ('<path class="pinb" d="M%d %d L%.1f %d A20 20 0 1 1 %.1f %d Z"/><circle class="pinw" cx="%d" cy="%d" r="7.5"/>'
            % (x, y + 62, x - 17.3, y + 30, x + 17.3, y + 30, x, y + 20))


GC = [(312, 'ship'), (486, 'plane')]
S14 = ('\n    <div class="card gc" style="top:312px"></div><div class="card gc" style="top:486px"></div>'
       '\n    ' + lay(ring(-205, 530, 300, 37) + '<path class="map" d="' + MAP_D + '"/>' + ''.join(pin(x, y) for x, y in PINS)) +
       ''.join('\n    <div class="card gc" style="top:%dpx; background:transparent"><span class="ico">%s</span><p class="b2">§PH§</p><p class="sm">§TXT14§</p></div>' % (y, I[i]) for y, i in GC) +
       '\n    ' + badge(14) +
       '\n    <h1 class="ttl" style="top:46px; inset-inline-start:184px"><span class="o">§T14A§</span> §T14B§</h1>'
       '\n    <p class="sm" style="top:123px; inset-inline-start:65px; width:350px; font-size:17.5px; line-height:24.5px">§P14A§</p>'
       '\n    <p class="sm" style="top:222px; inset-inline-start:65px; width:350px; font-size:17.5px; line-height:24.5px">§P14B§</p>'
       '\n    <span class="up">' + I['up'] + '</span><p class="abs big"><bdi dir="ltr">§KPI14§</bdi></p>'
       '\n    <p class="sm" style="top:131px; inset-inline-start:1095px; width:130px">§TXT14K§</p>'
       '\n    ' + FT + '\n  ')

# ---------- 15) تواصل معنا ----------
SH15 = '<path d="%s" fill="#8A3418" opacity=".28" filter="url(#blur15)" transform="translate(6 26)"/>' % dia(787.5, 207.5, 375.5 + KK * 150, 150)
S15 = ('\n    ' + lay(SH15 + ring(-110, -10, 300, 30, 'gE', 'gF') + ring(787.5, 207.5, 375.5, 41, 'gE', 'gF')
                    + sqring(1390, 752, 400, 35, 150, 90, 'gG', 'gH'),
                    dphoto(787.5, 207.5, 375.5, 41, 'p15', 'ALT15', (499, 0, 577, 496))) +
       '\n    <h1 class="ttl" style="top:184px; inset-inline-start:64px">§T15§</h1>'
       '\n    <p class="p" style="top:253px; inset-inline-start:65px; width:320px">§P15§</p>'
       '\n    <span class="ci" style="top:354px; inset-inline-start:68px">' + I['phone'] + '</span><p class="lb" style="top:345px; inset-inline-start:127px">§PHONE§</p>'
       '<p class="sm" style="top:384px; inset-inline-start:128px"><bdi dir="ltr">§TEL1§</bdi><br><bdi dir="ltr">§TEL2§</bdi></p>'
       '\n    <span class="ci" style="top:467px; inset-inline-start:68px">' + I['pin'] + '</span><p class="lb" style="top:457px; inset-inline-start:126px">§ADDR§</p>'
       '<p class="sm" style="top:496px; inset-inline-start:126px; width:290px">§ADDRT§</p>'
       '\n    <span class="ci" style="top:575px; inset-inline-start:68px">' + I['mail'] + '</span><p class="lb" style="top:569px; inset-inline-start:126px">§EMAIL§</p>'
       '<p class="sm" style="top:604px; inset-inline-start:126px; width:135px">§EMAILT§</p>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15]

GLOBAL_DEFS = GLOBAL_DEFS.replace('</defs>', '<filter id="blur15" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="16"/></filter></defs>')

# ---------- النصوص ----------
EN = {
    'FT': 'Business Presentation Template', 'PH': 'Placeholder',
    'ALT1': 'Escalator in a modern glass building', 'ALT2': 'Portrait of the chief executive', 'ALT3': 'Glass office tower', 'ALT3B': 'Curved modern building',
    'ALT6': 'Office tower seen from below', 'ALT7': 'Office towers against the sky', 'ALT8': 'Curved modern architecture', 'ALT9': 'Team member portrait',
    'ALT10': 'Product photo', 'ALT12': 'Modern building plaza', 'ALT15': 'Office tower tinted orange',
    'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE', 'C1': 'CORPORATE', 'C2': 'IDENTITY', 'KICK': 'PRESENTATION TEMPLATE',
    'P4': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text.',
    'P3': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text.',
    'P2': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text.',
    'T2A': 'Welcome', 'T2B': 'Message', 'CEO': 'CEO', 'NAME': 'Jane Doe', 'TXT2': 'Insert your desired text here.',
    'T3A': 'About', 'T3B': 'Us', 'TXT3': 'This is a sample text. Insert your desired text here. This is a sample text.',
    'TXT3B': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text.',
    'T4A': 'Our', 'T4B': 'Objective', 'TXT4': 'This is a sample text. Insert your desired text here.',
    'T5A': 'Our', 'T5B': 'Services',
    'T6A': 'What', 'T6B': 'We Offer', 'B6': 'Insert your desired text here.', 'TXT6': 'This is a sample text. Insert your desired text here. This is a sample text.',
    'T7A': 'Our', 'T7B': 'Mission', 'T8A': 'Our', 'T8B': 'Vision', 'TXT7': 'This is a sample text. Insert your desired text here.',
    'T9A': 'Our', 'T9B': 'Team', 'ST': 'Sample Text',
    'P9': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
    'T10A': 'Our', 'T10B': 'Products', 'PR1': 'Product 01', 'PR2': 'Product 02', 'PR3': 'Product 03',
    'P10': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text.',
    'PRT': 'This is a sample text. Insert your desired text here.<br><br>This is a sample text. Insert your desired text here.',
    'T11A': 'Competitor', 'T11B': 'Analysis', 'P11': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
    'ADV': 'Our Advantage', 'TXT11': 'This is a sample text. Insert your desired text here.',
    'AX1': 'Complex', 'AX2': 'Simple', 'AX3': 'Fast', 'AX4': 'Slow', 'CP1': 'Competitor<br>01', 'CP2': 'Competitor<br>02', 'YC': 'Your<br>Company',
    'T12A': 'The', 'T12B': 'Problem', 'P12B': 'This is a sample text. Insert your desired text here. This is a sample text.',
    'SOL': 'Solution', 'TXT12': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
    'T13A': 'Market', 'T13B': 'Size', 'P13': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text.',
    'M1': '9.5m', 'M2': '3.5m', 'M3': '2.5m', 'M4': '10%',
    'T14A': 'Global', 'T14B': 'Market Share',
    'P14A': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here. This is a sample text.',
    'P14B': 'This is a sample text. Insert your desired text here. This is a sample text.',
    'TXT14': 'This is a sample text. Insert your desired text here.', 'KPI14': '43%', 'TXT14K': 'Insert your desired text here.',
    'T15': 'Contact Us', 'P15': 'This is a sample text. Insert your desired text here.',
    'PHONE': 'Phone', 'TEL1': '+1 (212) 999 9090', 'TEL2': '+1 (212) 999 0909', 'ADDR': 'Address', 'ADDRT': 'Insert your desired text here. This is a sample text.',
    'EMAIL': 'Email', 'EMAILT': 'Enter Email Address Here',
}
AR = {
    'FT': 'نموذج عرض تقديمي للأعمال', 'PH': 'عنوان نائب',
    'ALT1': 'سلّم متحرك في مبنى زجاجي حديث', 'ALT2': 'صورة الرئيس التنفيذي', 'ALT3': 'برج مكاتب زجاجي', 'ALT3B': 'مبنى حديث بواجهات منحنية',
    'ALT6': 'برج مكاتب من الأسفل', 'ALT7': 'أبراج مكاتب في السماء', 'ALT8': 'عمارة حديثة منحنية', 'ALT9': 'صورة أحد أعضاء الفريق',
    'ALT10': 'صورة المنتج', 'ALT12': 'ساحة مبنى حديث', 'ALT15': 'برج مكاتب بلون برتقالي',
    'LOGO1': 'شعار شركتك', 'LOGO2': 'هنا', 'C1': 'هوية', 'C2': 'الشركة', 'KICK': 'نموذج عرض تقديمي',
    'P4': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'P3': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'P2': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'T2A': 'كلمة', 'T2B': 'الترحيب', 'CEO': 'الرئيس التنفيذي', 'NAME': 'اسم الشخص', 'TXT2': 'أدرج النص المطلوب هنا.',
    'T3A': 'من', 'T3B': 'نحن', 'TXT3': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'TXT3B': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'T4A': 'هدف', 'T4B': 'الشركة', 'TXT4': 'هذا نص توضيحي. أدرج النص المطلوب هنا.',
    'T5A': 'خدمات', 'T5B': 'الشركة',
    'T6A': 'ما', 'T6B': 'نقدّمه', 'B6': 'أدرج النص المطلوب هنا.', 'TXT6': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'T7A': 'رسالة', 'T7B': 'الشركة', 'T8A': 'رؤية', 'T8B': 'الشركة', 'TXT7': 'هذا نص توضيحي. أدرج النص المطلوب هنا.',
    'T9A': 'فريق', 'T9B': 'العمل', 'ST': 'نص توضيحي',
    'P9': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا.',
    'T10A': 'منتجات', 'T10B': 'الشركة', 'PR1': 'المنتج <bdi dir="ltr">01</bdi>', 'PR2': 'المنتج <bdi dir="ltr">02</bdi>', 'PR3': 'المنتج <bdi dir="ltr">03</bdi>',
    'P10': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'PRT': 'هذا نص توضيحي. أدرج النص المطلوب هنا.<br><br>هذا نص توضيحي. أدرج النص المطلوب هنا.',
    'T11A': 'تحليل', 'T11B': 'المنافسين', 'P11': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا.',
    'ADV': 'ميزتنا التنافسية', 'TXT11': 'هذا نص توضيحي. أدرج النص المطلوب هنا.',
    'AX1': 'معقّد', 'AX2': 'بسيط', 'AX3': 'سريع', 'AX4': 'بطيء', 'CP1': 'المنافس<br><bdi dir="ltr">01</bdi>', 'CP2': 'المنافس<br><bdi dir="ltr">02</bdi>', 'YC': 'شركتك',
    'T12A': 'بيان', 'T12B': 'المشكلة', 'P12B': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'SOL': 'الحل', 'TXT12': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا.',
    'T13A': 'حجم', 'T13B': 'السوق', 'P13': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'M1': '9.5m', 'M2': '3.5m', 'M3': '2.5m', 'M4': '10%',
    'T14A': 'الحصة', 'T14B': 'السوقية العالمية',
    'P14A': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'P14B': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'TXT14': 'هذا نص توضيحي. أدرج النص المطلوب هنا.', 'KPI14': '43%', 'TXT14K': 'أدرج النص المطلوب هنا.',
    'T15': 'تواصل معنا', 'P15': 'هذا نص توضيحي. أدرج النص المطلوب هنا.',
    'PHONE': 'الهاتف', 'TEL1': '+1 (212) 999 9090', 'TEL2': '+1 (212) 999 0909', 'ADDR': 'العنوان', 'ADDRT': 'أدرج النص المطلوب هنا. هذا نص توضيحي.',
    'EMAIL': 'البريد الإلكتروني', 'EMAILT': 'أدخل عنوان البريد الإلكتروني هنا',
}
STR = {'ar': AR, 'en': EN}

EXTRA_SCRIPT = r"""  // مصغّرات الغلاف: نسخ حيّة من شرائح العرض نفسه بمقياس مصغّر فتتبع اللغة والتعديلات تلقائيًا
  (function () {
    var frames = document.querySelectorAll('#deck > .slide > .frame');
    Array.prototype.forEach.call(document.querySelectorAll('.s1 .mini'), function (m) {
      var src = frames[+m.getAttribute('data-src') - 1]; if (!src) return;
      m.innerHTML = '';
      var c = src.cloneNode(true);
      Array.prototype.forEach.call(c.querySelectorAll('[id]'), function (e) { e.removeAttribute('id'); });
      c.style.direction = RTL ? 'rtl' : 'ltr';
      c.style.transform = 'scale(' + (+m.getAttribute('data-w') / 1280) + ')';
      c.classList.remove('frame'); c.classList.add('mframe'); c.setAttribute('aria-hidden', 'true');
      m.appendChild(c);
    });
  })();"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🏛️',
    'name': 'هوية الشركة', 'nameEn': 'Corporate Identity',
    'description': 'خمس عشرة شريحة للتعريف بالشركة: الترحيب، من نحن، الأهداف، الخدمات، الرسالة والرؤية، الفريق، المنتجات والسوق',
    'descriptionEn': '15 company profile slides: welcome, about, objectives, services, mission, vision, team, products, market',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'كلمة الترحيب', 'titleEn': 'Welcome Message'},
        {'title': 'من نحن', 'titleEn': 'About Us'},
        {'title': 'هدفنا', 'titleEn': 'Our Objective'},
        {'title': 'خدماتنا', 'titleEn': 'Our Services'},
        {'title': 'ما نقدّمه', 'titleEn': 'What We Offer'},
        {'title': 'رسالتنا', 'titleEn': 'Our Mission'},
        {'title': 'رؤيتنا', 'titleEn': 'Our Vision'},
        {'title': 'فريق العمل', 'titleEn': 'Our Team'},
        {'title': 'منتجاتنا', 'titleEn': 'Our Products'},
        {'title': 'تحليل المنافسين', 'titleEn': 'Competitor Analysis'},
        {'title': 'المشكلة والحل', 'titleEn': 'The Problem'},
        {'title': 'حجم السوق', 'titleEn': 'Market Size', 'needsData': True},
        {'title': 'الحصة السوقية العالمية', 'titleEn': 'Global Market Share', 'needsData': True},
        {'title': 'تواصل معنا', 'titleEn': 'Contact Us'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ الحلقات والصور داخل طبقات .lay، ومصغّرات الغلاف نسخ حيّة من الشرائح 3 و2 و9.',
}
