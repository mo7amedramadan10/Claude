# -*- coding: utf-8 -*-
# نموذج «خارطة طريق استراتيجية»: شريحة واحدة بطريق متعرّج منظوري بين السحب وأربع بطاقات معلّقة بدبابيس وهدف في الأعلى.
KEY = 'sl-strategic-roadmap-slide'
TITLE = {'ar': 'خارطة طريق استراتيجية', 'en': 'Strategic Roadmap'}
COMMENT = 'نموذج «خارطة طريق استراتيجية»: طريق متعرّج يضيق نحو الأفق يُرسم بـ JS من مصفوفة نقاط (x, y, نصف العرض)، سحب SVG خفيفة، هدف بسهم، وأربع بطاقات (رأس متدرّج بأيقونة وعنوان، وتذييل رمادي) بدبابيس إلى الطريق.'
VARS = ('--ink: #333333; --ink-2: #404040; --accent: #E0661D; --bg: #FFFFFF;'
        ' --c1a: #82A2CC; --c1b: #4774B1; --c1p: #87A4CC;'
        ' --c2a: #E66C22; --c2b: #B24E14; --c2p: #E0661D;'
        ' --c3a: #648E76; --c3b: #476958; --c3p: #5D9274;'
        ' --c4a: #3466B1; --c4b: #24487F; --c4p: #3361AC;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .ttl { position: absolute; top: 40px; inset-inline-start: 64px; margin: 0; font-size: 41px; font-weight: 400; line-height: 1.2; color: var(--ink); white-space: nowrap; z-index: 3; }
  html[lang="ar"] .ttl { font-weight: 500; }
  /* الخلفية الزخرفية (سحب + طريق + هدف) مرسومة بإحداثيات الإنجليزية وتنعكس للعربية */
  .scene { position: absolute; inset: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .scene { transform: scaleX(-1); }
  .cloud { fill: url(#rm-cloud); }
  /* البطاقات */
  .card { position: absolute; width: 346px; border-radius: 9px; box-shadow: 0 3px 7px rgb(0 0 0 / .22); z-index: 2; }
  .card::after { content: ""; position: absolute; inset: 5px; border: 1.5px dashed rgb(255 255 255 / .38); border-radius: 6px; pointer-events: none; }
  .card .hd { position: relative; height: 72px; border-radius: 9px 9px 0 0; display: flex; align-items: center; color: #fff; }
  .card .ic { position: absolute; top: 16px; inset-inline-start: 24px; width: 44px; height: 44px; color: rgb(255 255 255 / .82); }
  .card .ic svg { width: 100%; height: 100%; }
  .card .tx { position: absolute; top: 12px; inset-inline-start: 86px; }
  .card h2 { margin: 0; font-size: 22px; font-weight: 700; line-height: 1.2; }
  .card .hd p { margin: 1px 0 0; font-size: 14.5px; line-height: 1.25; }
  .card .ft { height: 36px; background: #F2F2F2; border-radius: 0 0 9px 9px; display: flex; align-items: center; padding-inline-start: 86px; font-size: 14.5px; color: var(--ink-2); }
  .card .ft p { margin: 0; }
  .card .pin { position: absolute; top: 100%; inset-inline-start: 170px; width: 6px; }
  .card .pin::after { content: ""; position: absolute; bottom: -9px; inset-inline-start: -6px; width: 18px; height: 18px; border-radius: 50%; border: 5px solid currentColor; background: #fff; box-sizing: border-box; }
  .k1 { top: 237px; inset-inline-start: 84px; } .k1 .hd { background: linear-gradient(200deg, var(--c1a), var(--c1b)); } .k1 .pin { height: 80px; background: var(--c1p); color: var(--c1p); }
  .k2 { top: 155px; inset-inline-start: 641px; } .k2 .hd { background: linear-gradient(200deg, var(--c2a), var(--c2b)); } .k2 .pin { height: 17px; background: var(--c2p); color: var(--c2p); inset-inline-start: 171px; width: 4px; }
  .k2 .pin::after { width: 13px; height: 13px; border-width: 3px; bottom: -6px; inset-inline-start: -4.5px; }
  .k3 { top: 353px; inset-inline-start: 856px; } .k3 .hd { background: linear-gradient(200deg, var(--c3a), var(--c3b)); } .k3 .pin { height: 52px; background: var(--c3p); color: var(--c3p); }
  .k4 { top: 495px; inset-inline-start: 333px; } .k4 .hd { background: linear-gradient(200deg, var(--c4a), var(--c4b)); } .k4 .pin { height: 84px; background: var(--c4p); color: var(--c4p); }
  html[dir="rtl"] .k1 .hd { background: linear-gradient(160deg, var(--c1a), var(--c1b)); } html[dir="rtl"] .k2 .hd { background: linear-gradient(160deg, var(--c2a), var(--c2b)); }
  html[dir="rtl"] .k3 .hd { background: linear-gradient(160deg, var(--c3a), var(--c3b)); } html[dir="rtl"] .k4 .hd { background: linear-gradient(160deg, var(--c4a), var(--c4b)); }"""

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="rm-cloud" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#F6F8FB"/><stop offset="1" stop-color="#EBEFF6"/></linearGradient>'
               '<linearGradient id="rm-road" gradientUnits="userSpaceOnUse" x1="0" y1="250" x2="0" y2="720"><stop offset="0" stop-color="#2A3B5E"/><stop offset="1" stop-color="#151F33"/></linearGradient>'
               '<linearGradient id="rm-tgt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C2611F"/><stop offset="1" stop-color="#8A3A12"/></linearGradient>'
               '</defs>')


def cloud(cx, cy, w):
    # سحابة منتفخة: قاعدة بيضاوية ونتوءات دائرية بأحجام نسبية للعرض
    s = w / 300.0
    parts = [('ellipse', 0, 18, 150, 22), ('circle', -95, 6, 30, 0), ('circle', -45, -8, 46, 0), ('circle', 20, -16, 56, 0), ('circle', 85, -2, 40, 0), ('circle', 125, 10, 26, 0)]
    out = []
    for kind, dx, dy, a, b in parts:
        if kind == 'ellipse':
            out.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d"/>' % (cx + dx * s, cy + dy * s, a * s, b * s))
        else:
            out.append('<circle cx="%d" cy="%d" r="%d"/>' % (cx + dx * s, cy + dy * s, a * s))
    return '<g class="cloud">' + ''.join(out) + '</g>'


CLOUDS = [(430, 222, 280), (1100, 176, 230), (1085, 330, 240), (300, 440, 300), (520, 455, 140), (250, 655, 420),
          (1000, 650, 380), (980, 492, 160), (170, 548, 170), (740, 600, 120)]

TARGET = ('<g class="target">'
          '<circle cx="1078" cy="138" r="41" fill="url(#rm-tgt)"/><circle cx="1078" cy="138" r="31" fill="#fff"/>'
          '<circle cx="1078" cy="138" r="22" fill="url(#rm-tgt)"/><circle cx="1078" cy="138" r="13" fill="#fff"/><circle cx="1078" cy="138" r="7" fill="url(#rm-tgt)"/>'
          '<line x1="1078" y1="138" x2="1151" y2="72" stroke="#8C8C8C" stroke-width="4" stroke-linecap="round"/>'
          '<path d="M1141,76 L1146,60 L1156,66 Z M1146,81 L1161,77 L1155,88 Z" fill="#3A3A3A"/>'
          '<path d="M1146,70 L1150,62 L1162,68 L1156,76 Z" fill="#555"/>'
          '</g>')

SCENE = ('<svg class="scene" viewBox="0 0 1280 720" aria-hidden="true">'
         + ''.join(cloud(*c) for c in CLOUDS[:3]) + TARGET + ''.join(cloud(1110, 200, 190) for _ in [0])
         + ''.join(cloud(*c) for c in CLOUDS[3:])
         + '<g id="rm-road-g"></g></svg>')

ICONS = {
    'gears': '<svg viewBox="0 0 48 48" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M30 6h4l.7 3.4 2.4 1 2.9-2 2.8 2.8-2 2.9 1 2.4 3.4.7v4l-3.4.7-1 2.4 2 2.9-2.8 2.8-2.9-2-2.4 1L34 32h-4l-.7-3.4-2.4-1-2.9 2-2.8-2.8 2-2.9-1-2.4L18.8 20.8v-4l3.4-.7 1-2.4-2-2.9L24 8l2.9 2 2.4-1zm2 8.5a4.5 4.5 0 1 0 0 9 4.5 4.5 0 0 0 0-9z"/><path fill-rule="evenodd" d="M13 24h3.4l.6 2.8 2 .8 2.4-1.6 2.4 2.4-1.6 2.4.8 2 2.8.6v3.4l-2.8.6-.8 2 1.6 2.4-2.4 2.4-2.4-1.6-2 .8-.6 2.8H13l-.6-2.8-2-.8-2.4 1.6-2.4-2.4 1.6-2.4-.8-2L3.6 37.6v-3.4l2.8-.6.8-2-1.6-2.4L8 26.8l2.4 1.6 2-.8zm1.7 7.2a3.7 3.7 0 1 0 0 7.4 3.7 3.7 0 0 0 0-7.4z"/></svg>',
    'target': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3.4" aria-hidden="true"><circle cx="22" cy="26" r="18"/><circle cx="22" cy="26" r="11"/><circle cx="22" cy="26" r="4" fill="currentColor" stroke="none"/><path d="M22 26L40 8" stroke-linecap="round"/><path d="M36 6l5-2-1 5 5-1-3 4h-5z" fill="currentColor" stroke="none"/></svg>',
    'store': '<svg viewBox="0 0 48 48" fill="currentColor" aria-hidden="true"><path d="M5 5h38l3 12H2z"/><path d="M2 17h44c0 3.3-2.4 6-5.5 6S35 20.3 35 17c0 3.3-2.5 6-5.5 6S24 20.3 24 17c0 3.3-2.5 6-5.5 6S13 20.3 13 17c0 3.3-2.5 6-5.5 6S2 20.3 2 17z" opacity=".9"/><path fill-rule="evenodd" d="M6 25h36v20H6zm4 4v16h10V29zm15 0v10h13V29z"/></svg>',
    'hands': '<svg viewBox="0 0 48 48" fill="currentColor" aria-hidden="true"><path d="M1 14l8-3 7 17-7 3z"/><path d="M47 14l-8-3-7 17 7 3z"/><path d="M15 15l7-3c2-1 4-1 6 0l9 4 2 10-2 2-8-6-4 3c-2 1.5-4.5 1-5.5-1L19 21l-2 1z" opacity=".95"/><path d="M17 27l3-1c1.5-.5 3 .5 3 2 1.5-.5 3 .5 3 2 1.5-.5 3 .5 3 2l1-1 4 3c1 1 1 2.5 0 3.5s-2.5 1-3.5 0l-1-.8c.5 1.3-.3 2.6-1.7 2.8-1 .2-1.8-.2-2.3-.8-.2 1.3-1.4 2.2-2.8 2-1-.1-1.7-.8-2-1.6-.6.8-1.7 1.2-2.7.8C14 39 13.6 37.6 14.2 36.5L17 27z"/></svg>',
}


def card(n, icon):
    return ('<div class="card k%d"><div class="hd"><div class="ic">%s</div><div class="tx"><h2>§H§</h2><p>§SUB§</p></div></div>'
            '<div class="ft"><p>§FT§</p></div><div class="pin"></div></div>' % (n, ICONS[icon]))


SLIDES = ['\n    ' + SCENE + '\n    <h1 class="ttl">§TTL§</h1>\n    '
          + '\n    '.join(card(n, i) for n, i in ((1, 'gears'), (2, 'target'), (3, 'store'), (4, 'hands'))) + '\n  ']

# الطريق: نقاط المحور [x, y, نصف العرض] من الأفق إلى أسفل الشريحة، يرسمها JS بمنحنى ناعم
JSON_BLOCKS = {'road-data': {'points': [
    [950, 252, 6], [900, 268, 8], [840, 281, 9.5], [760, 299, 11], [680, 315, 12], [632, 326, 12.5], [622, 337, 13],
    [650, 347, 14], [720, 355, 15], [790, 366, 16], [836, 380, 17], [838, 396, 18], [800, 410, 19], [730, 426, 20],
    [650, 438, 21], [598, 452, 22], [592, 470, 23], [630, 484, 24], [720, 502, 26], [810, 528, 29], [890, 553, 32],
    [918, 575, 34], [895, 597, 37], [810, 617, 40], [700, 648, 44], [555, 688, 49], [400, 734, 54], [300, 765, 56]]}}

EXTRA_SCRIPT = """  // رسم الطريق المتعرّج: شرائح متتابعة من الأفق إلى الأمام (الأقرب يُرسم فوق الأبعد)، لكل شريحة جانب داكن وحافة فاتحة وسطح، ثم خطوط متقطعة في المنتصف
  function drawRoad() {
    var g = document.getElementById('rm-road-g'); if (!g) return;
    var P = JSON.parse(document.getElementById('road-data').textContent).points, S = [], NS = 'http://www.w3.org/2000/svg';
    function cr(a, b, c, d, t) { var t2 = t * t, t3 = t2 * t; return 0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (-a + 3 * b - 3 * c + d) * t3); }
    for (var i = 0; i < P.length - 1; i++) {
      var p0 = P[Math.max(0, i - 1)], p1 = P[i], p2 = P[i + 1], p3 = P[Math.min(P.length - 1, i + 2)];
      for (var k = 0; k < 10; k++) { var t = k / 10; S.push([cr(p0[0], p1[0], p2[0], p3[0], t), cr(p0[1], p1[1], p2[1], p3[1], t), p1[2] + (p2[2] - p1[2]) * t]); }
    }
    S.push(P[P.length - 1]);
    function el(tag, at) { var e = document.createElementNS(NS, tag); for (var a in at) e.setAttribute(a, at[a]); g.appendChild(e); return e; }
    function poly(a, b, dy) { var s = ''; for (var j = a; j <= b; j++) s += (j === a ? 'M' : 'L') + S[j][0].toFixed(1) + ',' + (S[j][1] + dy).toFixed(1); return s; }
    var STEP = 6, BACK = 4;
    for (var a = 0; a < S.length - 1; a += STEP) {
      var b = Math.min(S.length - 1, a + STEP), w = S[a][2], side = 2 + w * 0.16;
      el('path', { d: poly(a, b, side), fill: 'none', stroke: '#2B2E35', 'stroke-width': (2 * w + 2).toFixed(1), 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
      el('path', { d: poly(a, b, 0), fill: 'none', stroke: '#9FB6DE', 'stroke-width': (2 * w + 2.4).toFixed(1), 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
      el('path', { d: poly(Math.max(0, a - BACK), b, 0), fill: 'none', stroke: 'url(#rm-road)', 'stroke-width': (2 * w).toFixed(1), 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
    }
    // الخط المتقطّع: طول الشرطة وسماكتها يتناسبان مع عرض الطريق
    var acc = 0, on = true, start = 0;
    for (var j = 1; j < S.length; j++) {
      var dx = S[j][0] - S[j - 1][0], dy = S[j][1] - S[j - 1][1], len = Math.sqrt(dx * dx + dy * dy), w2 = S[j][2];
      acc += len;
      var lim = on ? w2 * 0.9 : w2 * 0.75;
      if (acc >= lim) {
        if (on && j > start) el('path', { d: poly(start, j, 0), fill: 'none', stroke: '#E9EEF6', 'stroke-width': Math.max(1, w2 * 0.075).toFixed(2), 'stroke-linecap': 'butt' });
        on = !on; acc = 0; start = j;
      }
    }
  }
  drawRoad();"""

STR = {
    'ar': {'TTL': 'قالب خارطة الطريق الاستراتيجية',
           'H': 'عنوان نائب', 'SUB': 'هذا نص توضيحي.', 'FT': 'أضف النص المطلوب هنا.'},
    'en': {'TTL': 'Strategic Roadmap PowerPoint Template',
           'H': 'Placeholder', 'SUB': 'This is a sample text.', 'FT': 'Insert your desired text here.'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🛣️',
    'name': 'خارطة طريق استراتيجية', 'nameEn': 'Strategic Roadmap',
    'description': 'شريحة واحدة: طريق متعرّج نحو الهدف بأربع محطات في بطاقات ملوّنة بأيقونات',
    'descriptionEn': 'One slide: a winding road toward the goal with four milestones in colored iconed cards',
    'sections': [
        {'title': 'الطريق ومحطاته الأربع', 'titleEn': 'Road with Four Milestones'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر نصوص البطاقات فقط؛ الطريق يُرسم من كتلة road-data ولا يُعدَّل إلا إن طُلب تغيير شكله.',
}
