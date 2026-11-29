# -*- coding: utf-8 -*-
# نموذج «لوحة أداء المتجر»: شريحتان بالتخطيط نفسه (فاتحة ثم داكنة): شريط تنقّل جانبي، خمس بطاقات مؤشرات،
# رسم خطي بسلسلتين، حلقة إيرادات بشرح، وجدول المتاجر بأشرطة. الرسوم كلها SVG تُرسم بجافاسكربت من كتل chart-data….
KEY = 'sl-store-dashboard'
TITLE = {'ar': 'لوحة أداء المتجر', 'en': 'Store Performance Dashboard'}
COMMENT = 'نموذج «لوحة أداء المتجر»: الصنف s1 للنسخة الفاتحة وs2 للداكنة (متغيّرات الألوان على الإطار)؛ الرسم الخطي والحلقة وأشرطة الجدول تُرسم من كتل JSON بالمعرّفات chart-data إلى chart-data-6 (الفئة الأولى في جهة البداية).'
VARS = ('--ink: #262626; --accent: #3561C0; --bg: #FFFFFF; --navy: #192F60; --blue: #3561C0; --blue-2: #8AADE7; --blue-3: #D3E2F9; '
        '--side-1: #1A428D; --side-2: #12316A; --green: #4EA72E;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

STYLE = """  /* متغيّرات السمة: فاتحة (s1) وداكنة (s2) */
  .s1 { --pg: #fff; --kc: #F2F2F2; --kic: #3561C0; --klab: #1F1F1F; --kval: #192F60; --kvs: #595959; --cd: #fff; --cdb: #D9D9D9; --h: #192F60; --tx: #262626; --ax: #595959; --ln: #D9D9D9; --ttl: #192F60; --sub: #404040; }
  .s2 { --pg: linear-gradient(180deg, #1A3061 0%, #22407F 45%, #0F254E 100%); --kc: #3660C2; --kic: #8AADE7; --klab: #fff; --kval: #fff; --kvs: #fff; --cd: #284A93; --cdb: #2E5099; --h: #fff; --tx: #fff; --ax: #fff; --ln: #4466B5; --ttl: #fff; --sub: #fff; }
  .frame { background: var(--pg); }
  /* الشريط الجانبي */
  .side { position: absolute; top: 17px; inset-inline-start: 17px; width: 131px; height: 683px; border-radius: 16px; background: linear-gradient(180deg, var(--side-1), var(--side-2)); }
  .nv { position: absolute; inset-inline-start: 17px; width: 131px; margin: 0; display: flex; flex-direction: column; align-items: center; gap: 6px; color: #fff; font-size: 16px; line-height: 20px; }
  .nv svg { width: 38px; height: 38px; }
  .nv.on::before { content: ''; position: absolute; z-index: -1; top: -23px; inset-inline-start: 9px; width: 113px; height: 107px; border-radius: 10px; background: linear-gradient(180deg, #3962C0, #2A4F9E); }
  .nv.on { z-index: 1; }
  /* العنوان */
  .ttl { position: absolute; top: 26px; inset-inline-start: 164px; margin: 0; font-size: 31px; font-weight: 800; line-height: 42px; color: var(--ttl); white-space: nowrap; }
  .sub { position: absolute; top: 69px; inset-inline-start: 165px; margin: 0; font-size: 20px; line-height: 28px; color: var(--sub); white-space: nowrap; }
  html[lang="ar"] .ttl { font-size: 32px; }
  /* بطاقات المؤشرات */
  .kc { position: absolute; top: 103px; width: 213px; height: 107px; border-radius: 8px; background: var(--kc); }
  .kc .ic { position: absolute; top: 22px; inset-inline-start: 11px; width: 50px; height: 50px; border-radius: 50%; background: var(--kic); color: #fff; display: grid; place-items: center; }
  .kc .ic svg { width: 26px; height: 26px; }
  .kc .hd { position: absolute; top: 18px; inset-inline-start: 74px; width: 134px; }
  .kc.two .hd { top: 14px; }
  .kc h3 { margin: 0; font-size: 14px; font-weight: 700; line-height: 17px; color: var(--klab); }
  .kc .v { display: block; font-size: 27px; font-weight: 700; line-height: 33px; color: var(--kval); }
  .kc .dl { position: absolute; top: 80px; inset-inline-start: 10px; margin: 0; display: flex; align-items: center; gap: 4px; font-size: 13px; line-height: 18px; color: var(--kvs); white-space: nowrap; }
  .up { color: var(--green); display: inline-flex; align-items: center; }
  .up svg { width: 16px; height: 16px; }
  .dl b, .pct b { color: var(--green); font-weight: 700; }
  html[lang="ar"] .kc h3 { font-size: 14px; } html[lang="ar"] .kc .dl { font-size: 12.5px; }
  /* البطاقات الكبيرة */
  .cd { position: absolute; color: var(--tx); background: var(--cd); border: 1px solid var(--cdb); border-radius: 10px; }
  .cd h2 { position: absolute; top: 10px; inset-inline-start: 14px; margin: 0; font-size: 19px; font-weight: 700; line-height: 26px; color: var(--h); white-space: nowrap; }
  .ch { position: absolute; top: -1px; inset-inline-start: -1px; overflow: visible; }
  .ch text { fill: var(--ax); font-family: var(--font); }
  .ch .lg { fill: var(--tx); }
  .ch .bd { fill: var(--tx); font-weight: 700; }
  /* جدول المتاجر */
  .th { position: absolute; top: 42px; height: 23px; margin: 0; border-top: 1px solid var(--ln); border-bottom: 1px solid var(--ln); font-size: 14px; font-weight: 700; line-height: 21px; color: var(--tx); padding-inline-start: 0; }
  .rw { position: absolute; margin: 0; font-size: 14px; line-height: 18px; color: var(--tx); white-space: nowrap; }
  .pct { display: flex; align-items: center; gap: 4px; font-size: 14px; }"""

# أيقونات (24×24)
I = {
    'home': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 11.5 12 3l9.5 8.5"/><path d="M5 9.5V21h5v-6h4v6h5V9.5"/></svg>',
    'gauge': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linecap="round" aria-hidden="true"><path d="M2.5 17a9.5 9.5 0 0 1 19 0"/><path d="M12 7.5v1.6M7.3 8.8l.8 1.4M16.7 8.8l-.8 1.4M4.3 12.2l1.4.8M19.7 12.2l-1.4.8M3.2 16.5h1.6M19.2 16.5h1.6"/><path d="M12.6 16.2 8.5 11.3"/><circle cx="12.8" cy="16.6" r="1"/></svg>',
    'chart': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" aria-hidden="true"><path d="M3 3v18h18"/><path d="M5.5 20.5v-5h3v5M10 20.5v-8h3v8M14.5 20.5V8h3v12.5"/><path d="m5.5 12 4-4 3 2 6-6.5M16 3.5h2.5V6"/></svg>',
    'cart': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 3h2.2l1.2 3.5"/><path d="M5.9 6.5h15l-1.4 8.5H7.3z"/><path d="M8.5 6.5 9.6 15M12 6.5V15M15.5 6.5 14.6 15M18.5 6.5 17.4 15M6.4 9.3h14.1M6.9 12.2h13.1"/><path d="M7.3 15 6.6 18h13"/><circle cx="8.5" cy="20" r="1.3"/><circle cx="17.5" cy="20" r="1.3"/></svg>',
    'users': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" aria-hidden="true"><circle cx="12" cy="11" r="2.4"/><path d="M7.5 19.5c0-2.6 2-4.4 4.5-4.4s4.5 1.8 4.5 4.4"/><circle cx="6" cy="7.5" r="2.1"/><path d="M1.8 15c0-2.3 1.8-3.9 4.2-3.9 1.1 0 2 .3 2.7.8"/><circle cx="18" cy="7.5" r="2.1"/><path d="M22.2 15c0-2.3-1.8-3.9-4.2-3.9-1.1 0-2 .3-2.7.8"/></svg>',
    'gears': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round" aria-hidden="true"><path d="M14.6 2h1.8l.3 1.4 1 .5 1.3-.6 1.2 1.3-.6 1.2.5 1.1 1.4.3v1.8l-1.4.3-.5 1 .6 1.3-1.2 1.2-1.3-.6-1 .5-.3 1.4h-1.8l-.3-1.4-1-.5-1.3.6-1.2-1.2.6-1.3-.5-1-1.4-.3V7.3l1.4-.3.5-1.1-.6-1.2 1.2-1.3 1.3.6 1-.5z"/><circle cx="15.5" cy="8.2" r="2.3"/><path d="M6.6 11.2h1.8l.3 1.4 1 .5 1.3-.6 1.2 1.3-.6 1.2.5 1.1 1.4.3v1.8l-1.4.3-.5 1 .6 1.3-1.2 1.2-1.3-.6-1 .5-.3 1.4H6.6l-.3-1.4-1-.5-1.3.6-1.2-1.2.6-1.3-.5-1-1.4-.3v-1.8l1.4-.3.5-1.1-.6-1.2 1.2-1.3 1.3.6 1-.5z"/><circle cx="7.5" cy="17.4" r="2.3"/></svg>',
    'dollar': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><path d="M16 7.5c-.6-1.6-2.1-2.5-4-2.5-2.4 0-4 1.3-4 3.2 0 4.5 8.2 2.4 8.2 7 0 2-1.8 3.3-4.3 3.3-2 0-3.7-1-4.3-2.8M12 2.5V5M12 18.5V21"/></svg>',
    'bag': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" aria-hidden="true"><path d="M5.5 7.5h13l1 14h-15z"/><path d="M9 10V6a3 3 0 0 1 6 0v4"/></svg>',
    'user': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 20c0-4 3.6-6.5 8-6.5s8 2.5 8 6.5z"/></svg>',
    'trolley': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 4h2.6l2 10.5h11.5L20.5 7H5.8"/><path d="M9.5 7v7.5M13 7v7.5M16.5 7v7.5M6.4 10.7h13.2"/><circle cx="9" cy="18.5" r="1.4" fill="currentColor"/><circle cx="17" cy="18.5" r="1.4" fill="currentColor"/></svg>',
    'tag': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M10.5 5h6.5l3.5 3.5v6.5l-8 6.5-8.5-8.5zM16.6 7.6a1.4 1.4 0 1 0 0 2.8 1.4 1.4 0 0 0 0-2.8z"/><path d="M15 6.5 11 2" stroke="currentColor" stroke-width="1.4" fill="none"/></svg>',
    'up': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21V4M5.5 10.5 12 4l6.5 6.5"/></svg>',
}

NAV = [('home', None, 46), ('gauge', 'NV1', 136), ('chart', 'NV2', 251), ('cart', 'NV3', 369), ('users', 'NV4', 486), ('gears', 'NV5', 603)]
KPIS = [(165, 'dollar', 'K1'), (384, 'bag', 'K2'), (605, 'user', 'K3'), (826, 'trolley', 'K4'), (1047, 'tag', 'K5')]
ROWS_Y = [561, 588, 614, 641, 667]


def chart(cid, w, h):
    return '<svg class="ch" data-chart="%s" width="%d" height="%d" viewBox="0 0 %d %d" aria-hidden="true"></svg>' % (cid, w, h, w, h)


def slide(c1, c2, c3):
    nav = ''.join('\n    <p class="nv%s" style="top:%dpx">%s%s</p>' % (' on' if lab == 'NV1' else '', y, I[ic], ('<span>§%s§</span>' % lab) if lab else '')
                  for ic, lab, y in NAV)
    kp = ''.join('\n    <div class="kc%s" style="inset-inline-start:%dpx"><span class="ic">%s</span><div class="hd"><h3>§%sL§</h3><b class="v"><bdi dir="ltr">§%sV§</bdi></b></div>'
                 '<p class="dl"><span class="up">%s</span><b><bdi dir="ltr">§%sD§</bdi></b> §VS§</p></div>'
                 % (' two' if k == 'K4' else '', x, I[ic], k, k, I['up'], k) for x, ic, k in KPIS)
    rows = ''.join('\n      <p class="rw" style="top:%dpx;inset-inline-start:14px">§R%dN§</p><p class="rw" style="top:%dpx;inset-inline-start:271px"><bdi dir="ltr">§R%dV§</bdi></p>'
                   '<p class="rw pct" style="top:%dpx;inset-inline-start:837px"><span class="up">%s</span><b><bdi dir="ltr">§R%dD§</bdi></b></p>'
                   % (y - 482, i, y - 482, i, y - 482, I['up'], i) for i, y in enumerate(ROWS_Y, 1))
    return ('\n    <div class="side"></div>' + nav
            + '\n    <h1 class="ttl">§TTL§</h1><p class="sub">§SUB§</p>' + kp
            + '\n    <div class="cd" style="top:221px;inset-inline-start:164px;width:610px;height:251px"><h2>§C1§</h2>' + chart(c1, 610, 251) + '</div>'
            + '\n    <div class="cd" style="top:221px;inset-inline-start:789px;width:473px;height:251px"><h2>§C2§</h2>' + chart(c2, 473, 251) + '</div>'
            + '\n    <div class="cd" style="top:482px;inset-inline-start:164px;width:1098px;height:221px"><h2>§C3§</h2>'
            + '<p class="th" style="inset-inline-start:14px;width:245px">§TH1§</p><p class="th" style="inset-inline-start:271px;width:555px">§TH2§</p><p class="th" style="inset-inline-start:837px;width:245px">§TH3§</p>'
            + chart(c3, 1098, 221) + rows + '\n    </div>\n  ')


SLIDES = [slide('chart-data', 'chart-data-2', 'chart-data-3'), slide('chart-data-4', 'chart-data-5', 'chart-data-6')]

MONTHS = {'en': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
          'ar': ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']}
CATS = {'en': ['Apparel', 'Footwear', 'Accessories', 'Home &amp; Living', 'Others'], 'ar': ['الملابس', 'الأحذية', 'الإكسسوارات', 'المنزل والمعيشة', 'أخرى']}


def both(fn):
    return {'ar': fn('ar'), 'en': fn('en')}


def line_data(dark):
    return both(lambda l: {
        'categories': MONTHS[l], 'max': 15, 'ticks': [0, 5, 10, 15],
        'series': [{'name': {'en': 'Series 1', 'ar': 'السلسلة 1'}[l], 'color': '#8AADE7', 'dashed': True,
                    'values': [4.3, 2.5, 3.5, 4.1, 11.1, 7.0, 8.0, 8.9, 9.9, 12.1, 13.0, 11.0]},
                   {'name': {'en': 'Series 2', 'ar': 'السلسلة 2'}[l], 'color': '#3D62BA',
                    'values': [6.7, 6.9, 5.3, 7.5, 13.1, 8.0, 11.2, 10.6, 11.8, 13.9, 13.4, 12.9]}]})


def pie_data():
    return both(lambda l: {'categories': [c.replace('&amp;', '&') for c in CATS[l]], 'values': [43820, 31360, 25070, 15520, 9660],
                           'colors': ['#123168', '#3561C0', '#8AADE7', '#D3E2F9', '#D6DAE3'], 'prefix': '$', 'totalLabel': {'en': 'Total', 'ar': 'الإجمالي'}[l]})


BARS = {'max': 100, 'values': [80, 60, 50, 40, 30], 'color': '#8AADE7', 'track': '#D9D9D9'}

JSON_BLOCKS = {'chart-data': line_data(False), 'chart-data-2': pie_data(), 'chart-data-3': BARS,
               'chart-data-4': line_data(True), 'chart-data-5': pie_data(), 'chart-data-6': BARS}

EXTRA_SCRIPT = r"""  // ----- محرك الرسوم: كل رسم يُقرأ من كتلة JSON بمعرّفه ويُرسم بإحداثيات بطاقته؛ X() يعكس الإحداثيات للعربية -----
  var NS = 'http://www.w3.org/2000/svg';
  function J(id) { return JSON.parse(document.getElementById(id).textContent); }
  function E(tag, a, p) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function fmt(v) { return Number(v).toLocaleString('en-US'); }
  function host(id) {
    var s = document.querySelector('svg[data-chart="' + id + '"]'); while (s.firstChild) s.removeChild(s.firstChild);
    var W = +s.getAttribute('width');
    return { s: s, X: function (x) { return RTL ? W - x : x; }, R: function (x, w) { return RTL ? W - x - w : x; },
      T: function (x, y, str, o) { o = o || {}; var an = o.anchor || 'middle'; if (o.num && RTL && an !== 'middle') an = an === 'start' ? 'end' : 'start'; // الأرقام باتجاه LTR حتى لا ينقلب ترتيبها
        var t = E('text', { x: RTL ? W - x : x, y: y, 'font-size': o.size || 13, 'text-anchor': an, 'dominant-baseline': 'central' }, s); if (o.num) t.setAttribute('direction', 'ltr');
        if (o.cls) t.setAttribute('class', o.cls); if (o.fill) t.setAttribute('style', 'fill:' + o.fill); t.textContent = str; return t; } };
  }
  function smooth(pts) {
    var d = 'M' + pts[0][0] + ',' + pts[0][1];
    for (var i = 0; i < pts.length - 1; i++) { var p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
      d += ' C' + (p1[0] + (p2[0] - p0[0]) / 6) + ',' + (p1[1] + (p2[1] - p0[1]) / 6) + ' ' + (p2[0] - (p3[0] - p1[0]) / 6) + ',' + (p2[1] - (p3[1] - p1[1]) / 6) + ' ' + p2[0] + ',' + p2[1]; }
    return d;
  }
  // 1) رسم خطي بسلسلتين (المتقطعة dashed)
  function lineChart(id) { var d = J(id), h = host(id), base = 205, top = 60, x0 = 45, step = 47.9, k = (base - top) / d.max;
    d.ticks.forEach(function (t) { h.T(29, base - t * k, String(t), { anchor: 'end' }); });
    E('line', { x1: h.X(38), y1: base, x2: h.X(574), y2: base, stroke: 'currentColor', 'stroke-opacity': .25, 'stroke-width': 1 }, h.s);
    d.categories.forEach(function (c, i) { h.T(x0 + i * step, 225, c, { size: RTL ? 12 : 13 }); });
    var leg = [353, 477];
    d.series.forEach(function (s, j) { var pts = s.values.map(function (v, i) { return [h.X(x0 + i * step), base - v * k]; });
      var a = { d: smooth(pts), fill: 'none', stroke: s.color, 'stroke-width': 3, 'stroke-linecap': 'round' }; if (s.dashed) a['stroke-dasharray'] = '14 9';
      E('path', a, h.s);
      var b = { x1: h.X(leg[j]), y1: 27, x2: h.X(leg[j] + 33), y2: 27, stroke: s.color, 'stroke-width': 3, 'stroke-linecap': 'round' }; if (s.dashed) b['stroke-dasharray'] = '12 7';
      E('line', b, h.s); h.T(leg[j] + 37, 27, s.name, { anchor: 'start', size: 15 }); });
  }
  // 2) حلقة مع شرح وإجمالي محسوب
  function donut(id) { var d = J(id), h = host(id), cx = 101, cy = 146, r1 = 86, r0 = 30, tot = d.values.reduce(function (a, b) { return a + b; }, 0), a0 = 0;
    d.values.forEach(function (v, i) { var a1 = a0 + 2 * Math.PI * v / tot, big = a1 - a0 > Math.PI ? 1 : 0, sw = RTL ? 0 : 1;
      var P = function (a, r) { return h.X(cx + r * Math.sin(a)) + ',' + (cy - r * Math.cos(a)); };
      E('path', { d: 'M' + P(a0, r1) + ' A' + r1 + ',' + r1 + ' 0 ' + big + ' ' + sw + ' ' + P(a1, r1) + ' L' + P(a1, r0) + ' A' + r0 + ',' + r0 + ' 0 ' + big + ' ' + (1 - sw) + ' ' + P(a0, r0) + 'Z', fill: d.colors[i] }, h.s);
      a0 = a1;
      var y = 62 + i * 28.7; E('circle', { cx: h.X(222), cy: y, r: 5.5, fill: d.colors[i] }, h.s);
      h.T(235, y, d.categories[i], { anchor: 'start', size: 14, cls: 'lg' });
      h.T(343, y, d.prefix + fmt(v) + ' (' + Math.round(v / tot * 100) + '%)', { anchor: 'start', size: 14, cls: 'lg', num: 1 }); });
    [200, 235].forEach(function (y) { E('line', { x1: h.X(216), y1: y, x2: h.X(459), y2: y, stroke: 'currentColor', 'stroke-opacity': .25 }, h.s); });
    h.T(216, 217, d.totalLabel, { anchor: 'start', size: 14, cls: 'bd' }); h.T(343, 217, d.prefix + fmt(tot) + ' (100%)', { anchor: 'start', size: 14, cls: 'bd', num: 1 });
  }
  // 3) أشرطة الجدول: الطول = القيمة ÷ الحد الأقصى
  function bars(id) { var d = J(id), h = host(id), x0 = 346, W = 458;
    d.values.forEach(function (v, i) { var y = 83 + i * 26.6, w = W * Math.max(0, Math.min(1, v / d.max));
      E('rect', { x: h.R(x0, W), y: y, width: W, height: 9, fill: d.track }, h.s); E('rect', { x: h.R(x0, w), y: y, width: w, height: 9, fill: d.color }, h.s); });
  }
  lineChart('chart-data'); donut('chart-data-2'); bars('chart-data-3');
  lineChart('chart-data-4'); donut('chart-data-5'); bars('chart-data-6');
"""

COMMON = {
    'en': {'NV1': 'Overview', 'NV2': 'Sales', 'NV3': 'Products', 'NV4': 'Customers', 'NV5': 'Settings',
           'TTL': 'STORE PERFORMANCE DASHBOARD', 'SUB': 'Overview of key performance metrics',
           'K1L': 'TOTAL SALES', 'K1V': '$125,000', 'K1D': '12.4%', 'K2L': 'TOTAL ODERS', 'K2V': '1,243', 'K2D': '8.7%',
           'K3L': 'CUSTOMERS', 'K3V': '982', 'K3D': '10.1%', 'K4L': 'AVERAGE ORDERS VALUE', 'K4V': '$101.02', 'K4D': '10.1%',
           'K5L': 'GROSS MARGIN', 'K5V': '38.6%', 'K5D': '2.3%', 'VS': 'vs Apr -1 Apr 30',
           'C1': 'SALES OVER TIME', 'C2': 'KEY STORE REVENUES', 'C3': 'SALES OVER TIME', 'TH1': 'STORE', 'TH2': 'TOTAL SALES', 'TH3': 'VS PREVIOUS PERIOD',
           'R1N': 'Downtown Store', 'R2N': 'Westside Store', 'R3N': 'Uptown Store', 'R4N': 'Lakeside Store', 'R5N': 'Airport Store'},
    'ar': {'NV1': 'نظرة عامة', 'NV2': 'المبيعات', 'NV3': 'المنتجات', 'NV4': 'العملاء', 'NV5': 'الإعدادات',
           'TTL': 'لوحة أداء المتجر', 'SUB': 'نظرة عامة على مؤشرات الأداء الرئيسية',
           'K1L': 'إجمالي المبيعات', 'K1V': '$125,000', 'K1D': '12.4%', 'K2L': 'إجمالي الطلبات', 'K2V': '1,243', 'K2D': '8.7%',
           'K3L': 'العملاء', 'K3V': '982', 'K3D': '10.1%', 'K4L': 'متوسط قيمة الطلبات', 'K4V': '$101.02', 'K4D': '10.1%',
           'K5L': 'هامش الربح الإجمالي', 'K5V': '38.6%', 'K5D': '2.3%', 'VS': 'مقابل 1–30 أبريل',
           'C1': 'المبيعات عبر الزمن', 'C2': 'إيرادات المتجر الرئيسية', 'C3': 'المبيعات عبر الزمن', 'TH1': 'المتجر', 'TH2': 'إجمالي المبيعات', 'TH3': 'مقارنة بالفترة السابقة',
           'R1N': 'متجر وسط المدينة', 'R2N': 'متجر الجانب الغربي', 'R3N': 'متجر شمال المدينة', 'R4N': 'متجر ضفاف البحيرة', 'R5N': 'متجر المطار'},
}
VALS = {'R1V': '$28,650', 'R1D': '15.2%', 'R2V': '$22,340', 'R2D': '11.3%', 'R3V': '$19,870', 'R3D': '8.6%', 'R4V': '$16,540', 'R4D': '6.4%', 'R5V': '$13,980', 'R5D': '3.1%'}
STR = {l: dict(COMMON[l], **VALS) for l in ('ar', 'en')}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'sales', 'icon': '🛍️',
    'name': 'لوحة أداء المتجر', 'nameEn': 'Store Performance Dashboard',
    'description': 'لوحة أداء متجر بنسختين فاتحة وداكنة: مؤشرات رئيسية، المبيعات عبر الزمن، إيرادات الفئات، وأداء المتاجر',
    'descriptionEn': 'Store dashboard in light and dark versions: KPIs, sales over time, category revenues and store performance',
    'sections': [
        {'title': 'لوحة أداء المتجر (فاتحة)', 'titleEn': 'Store Performance Dashboard (Light)', 'needsData': True},
        {'title': 'لوحة أداء المتجر (داكنة)', 'titleEn': 'Store Performance Dashboard (Dark)', 'needsData': True},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط ومحرك الرسوم، وغيّر النصوص والأرقام فقط؛ الشريحة الثانية نسخة داكنة من الأولى. قيم الرسم الخطي والحلقة وأشرطة الجدول في كتل JSON بالمعرّفات chart-data إلى chart-data-6، والمؤشرات وأسماء المتاجر وقيمها نصوص HTML.',
}
