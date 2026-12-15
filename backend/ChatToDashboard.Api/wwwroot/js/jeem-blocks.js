/* جيم — بلوكات البيانات داخل صفحات «تصميم حر» (تُحقن في المعاينة وعند النشر متى وُجدت في الصفحة):
   - رسم: <div data-jeem-chart='{"q":"q3","type":"bar","x":"المنطقة","y":"الإيراد","title":"…"}'></div>
     الأنواع: bar | line | pie | donut | funnel | treemap | scatter؛ و"y" مصفوفة أعمدة = سلاسل متعددة (bar/line، "stacked": true).
   - قيمة: <span data-jeem-value="q2.الإجمالي" data-fmt="currency|percent|number|compact" data-prefix="$" data-unit="…" data-agg="sum|avg|min|max|count" data-row="0">—</span>
   الأرقام من window.JEEM_DATA (نتائج الاستعلامات المسجَّلة) لا من الموديل، فتتحدّث مع «تحديث البيانات» والصفحة المنشورة الحيّة
   (حدث jeem:data). الرسم بمحرّك المنصة نفسه (jeem-viz.js) بألوان القالب: data-colors أو متغيّرات الصفحة (--primary/--accent…).
   - تضمين كامل: <div data-jeem-embed='{"kind":"design|dashboard",…}' data-w="1280" [data-h="720"]><div class="jeem-embed-in">…</div></div>
     تصميم آخر (إطار) أو لوحة متابعة كاملة (بلوكات) بعرض افتراضي ثابت تُصغَّر لتملأ الصندوق (fitEmbeds)؛ الصندوق بلا ارتفاع صريح
     (data-flow) يأخذ ارتفاع المحتوى المصغَّر. */
(function () {
  'use strict';
  if (window.__jeemBlocks) return; window.__jeemBlocks = true;
  var CSS = '[data-jeem-replaced]{display:none!important}[data-jeem-embed]{position:relative;overflow:hidden}[data-jeem-embed]>.jeem-embed-in{position:absolute;top:0;left:0;transform-origin:0 0;box-sizing:border-box}.jb-table{flex:1;min-height:0;overflow:auto}.jb-table table{width:100%;border-collapse:collapse;font-size:13px}.jb-table th{text-align:start;font-weight:700;padding:7px 9px;border-bottom:2px solid rgba(0,0,0,.12);position:sticky;top:0;background:inherit}.jb-table td{padding:6px 9px;border-bottom:1px solid rgba(0,0,0,.07)}.jb-table td.n{font-variant-numeric:tabular-nums;white-space:nowrap}[data-jeem-chart]{display:flex;flex-direction:column;min-height:180px;min-width:0}'
    + '[data-jeem-chart]>.jb-title{font-weight:700;font-size:.95em;margin:0 0 6px}'
    + '[data-jeem-chart]>.jb-plot{flex:1 1 auto;min-height:160px;position:relative}'
    + '[data-jeem-chart]>.jb-empty{flex:1;display:flex;align-items:center;justify-content:center;text-align:center;padding:12px;border:1.5px dashed currentColor;border-radius:10px;opacity:.55;font-size:.85em}'
    + '.viz-holder{position:relative}.viz-holder svg{display:block;overflow:visible}'
    + '.viz-tip{position:absolute;display:none;z-index:5;pointer-events:none;max-width:240px;padding:6px 10px;border-radius:8px;background:#fff;color:#1B2430;border:1px solid rgba(0,0,0,.12);box-shadow:0 6px 18px rgba(0,0,0,.14);font-size:12px;line-height:1.5;white-space:nowrap}'
    + '.viz-legend{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 12px;margin-top:6px;font-size:11px;opacity:.85}.viz-legend span{display:inline-flex;align-items:center;gap:5px}.viz-legend i{width:10px;height:10px;border-radius:3px}'
    + '@media (prefers-reduced-motion:no-preference){.viz-anim rect,.viz-anim path,.viz-anim circle{animation:jbIn .45s ease-out both}@keyframes jbIn{from{opacity:0}}}';
  function ensureCss() { if (document.getElementById('jeem-blocks-css')) return; var st = document.createElement('style'); st.id = 'jeem-blocks-css'; st.textContent = CSS; (document.head || document.documentElement).appendChild(st); }

  function data() { return window.JEEM_DATA || {}; }
  function rowsOf(q) { var d = data()[q]; return d && Array.isArray(d.rows) ? d.rows : null; }
  function toNum(v) {
    if (typeof v === 'number') return isFinite(v) ? v : 0;
    if (v == null) return 0;
    var s = String(v).replace(/[٠-٩]/g, function (c) { return c.charCodeAt(0) - 1632; }).replace(/[,٬\s%٪]/g, '');
    var n = parseFloat(s); return isFinite(n) ? n : 0;
  }
  function isNumeric(v) { return typeof v === 'number' || (typeof v === 'string' && /^\s*-?[\d٠-٩.,٬]+\s*%?\s*$/.test(v)); }
  // اسم العمود: المطلوب إن وُجد (بلا حساسية لحالة الأحرف)، وإلا أول عمود نصي للتسميات وأول عمود رقمي للقيم
  function col(rows, name, numeric) {
    var keys = rows.length ? Object.keys(rows[0]) : [];
    if (name) { for (var i = 0; i < keys.length; i++) if (keys[i].toLowerCase() === String(name).toLowerCase()) return keys[i]; }
    for (var j = 0; j < keys.length; j++) if (numeric === isNumeric(rows[0][keys[j]])) return keys[j];
    return keys[numeric ? keys.length - 1 : 0];
  }
  function fmtNum(v, f, unit) {
    var n = toNum(v), a = Math.abs(n), s;
    if (f === 'percent') return (Math.abs(n) <= 1 && n !== 0 ? n * 100 : n).toLocaleString('en-US', { maximumFractionDigits: 1 }) + '٪';
    if (f === 'compact' || f === 'currency' || a >= 100000) s = a >= 1e9 ? (n / 1e9).toLocaleString('en-US', { maximumFractionDigits: 1 }) + 'B' : a >= 1e6 ? (n / 1e6).toLocaleString('en-US', { maximumFractionDigits: 1 }) + 'M' : a >= 1e3 && f !== 'number' ? (n / 1e3).toLocaleString('en-US', { maximumFractionDigits: 1 }) + 'K' : n.toLocaleString('en-US', { maximumFractionDigits: 2 });
    else s = n.toLocaleString('en-US', { maximumFractionDigits: a < 10 ? 2 : 0 });
    return f === 'currency' ? s + ' ' + (unit || 'ر.س') : (unit ? s + ' ' + unit : s);
  }

  // ألوان الرسم من القالب: data-colors / "colors" في المواصفة، وإلا متغيّرات CSS شائعة في الصفحة، وإلا ألوان المحرّك
  var VARS = ['--chart-1', '--chart-2', '--chart-3', '--chart-4', '--primary', '--brand', '--accent', '--blue', '--navy', '--main', '--secondary', '--accent-2', '--teal', '--green', '--orange', '--purple'];
  function palette(el, cfg) {
    if (Array.isArray(cfg.colors) && cfg.colors.length) return cfg.colors;
    var cs = getComputedStyle(document.documentElement), out = [];
    VARS.forEach(function (v) { var c = cs.getPropertyValue(v).trim(); if (c && out.indexOf(c) < 0 && !/^(#fff|#ffffff|white|transparent)$/i.test(c)) out.push(c); });
    return extend(out.slice(0, 5));
  }
  // القالب بلونين أو أقل: درجات أفتح منها حتى أربعة ألوان (المحرّك يحتاج ثلاثة على الأقل وإلا عاد إلى ألوانه الافتراضية)
  function rgbOf(c) { var d = document.createElement('i'); d.style.color = c; document.body.appendChild(d); var m = getComputedStyle(d).color.match(/\d+(\.\d+)?/g); d.remove(); return m ? m.slice(0, 3).map(Number) : null; }
  function extend(list) {
    if (!list.length || list.length >= 4) return list;
    var base = list.slice(), k = 0;
    while (list.length < 4 && k < 6) {
      var rgb = rgbOf(base[k % base.length]); if (!rgb) break; var t = 0.35 + 0.25 * Math.floor(k / base.length);
      list.push('rgb(' + rgb.map(function (v) { return Math.round(v + (255 - v) * t); }).join(',') + ')'); k++;
    }
    return list;
  }
  function rgb(c) { var m = String(c || '').match(/rgba?\(([^)]+)\)/); if (!m) return [0, 0, 0, 0]; var p = m[1].split(',').map(parseFloat); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; }
  function lum(c) { var a = c.slice(0, 3).map(function (v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * a[0] + 0.7152 * a[1] + 0.0722 * a[2]; }
  function contrast(a, b) { var x = lum(a) + 0.05, y = lum(b) + 0.05; return x > y ? x / y : y / x; }
  function backOf(el) {
    // الخلفية تحت منتصف البلوك فعلًا (قد تكون لوحة ملوّنة شقيقة للبلوك لا سلفًا له، كبطاقات القوالب المطلقة)، وإلا أول خلفية من البلوك صعودًا، وإلا أبيض
    try {
      var r = el.getBoundingClientRect();
      if (r.width > 0 && document.elementsFromPoint) {
        var list = document.elementsFromPoint(r.left + r.width / 2, r.top + r.height / 2);
        for (var i = 0; i < list.length; i++) { if (el.contains(list[i])) continue; var c0 = rgb(getComputedStyle(list[i]).backgroundColor); if (c0[3] > 0.5) return c0.slice(0, 3); }
      }
    } catch (e) { /* بلا هندسة */ }
    for (var n = el; n && n.nodeType === 1; n = n.parentElement) { var c = rgb(getComputedStyle(n).backgroundColor); if (c[3] > 0.5) return c.slice(0, 3); }
    return [255, 255, 255];
  }
  function applyTheme(holder, el, cfg) {
    var pal = palette(el, cfg), cs = getComputedStyle(el), back = backOf(el);
    // لون سلسلة لا يكاد يُرى على خلفية البلوك (ألوان القالب الزرقاء على لوحة زرقاء مثلًا): يُفتَّح على الداكنة ويُغمَّق على الفاتحة حتى يُقرأ
    pal = pal.map(function (c) {
      var v = rgbOf(c); if (!v || contrast(v, back) >= 1.8) return c;
      var to = lum(back) > 0.4 ? 0 : 255, out = v;
      for (var k = 0.3; k <= 0.9 && contrast(out, back) < 1.8; k += 0.15) out = v.map(function (x) { return Math.round(x + (to - x) * k); });
      return 'rgb(' + out.join(',') + ')';
    });
    pal.forEach(function (c, i) { if (i < 4) holder.style.setProperty('--chart-' + (i + 1), c); });
    if (pal[0]) holder.style.setProperty('--brand-blue', pal[0]);
    // لون النص الموروث قد يكون لخلفية أخرى (قالب ثقة: نص فاتح لمسرح داكن والشريحة بيضاء) فلا يُعتمد إلا إن كان مقروءًا على خلفية البلوك.
    var bg = back, ink = cs.color;
    if (contrast(rgb(ink), bg) < 3) ink = lum(bg) > 0.4 ? '#1B2430' : '#F2F4F7';
    holder.style.setProperty('--ink', ink); holder.style.setProperty('--ink-3', ink); holder.style.setProperty('--font', cs.fontFamily);
    holder.style.setProperty('--line', 'rgba(127,127,127,.22)'); holder.style.setProperty('--surface', 'rgb(' + bg.join(',') + ')');
  }

  function specOf(cfg, rows) {
    var type = String(cfg.type || 'bar').toLowerCase(), limit = Math.max(1, Math.min(60, +cfg.limit || 30));
    var r = rows.slice(0, limit), x = col(rows, cfg.x, false);
    var ys = Array.isArray(cfg.y) ? cfg.y : [cfg.y]; ys = ys.map(function (y) { return col(rows, y, true); });
    if (ys.length > 1 && (type === 'bar' || type === 'line'))
      return { kind: 'multi', type: type, stacked: !!cfg.stacked, categories: r.map(function (o) { return o[x]; }), series: ys.map(function (y) { return { name: (cfg.labels && cfg.labels[y]) || y, data: r.map(function (o) { return toNum(o[y]); }) }; }) };
    var y = ys[0], labels = r.map(function (o) { return o[x]; }), values = r.map(function (o) { return toNum(o[y]); });
    if (type === 'pie' || type === 'donut') {
      if (labels.length > 8) { var rest = values.slice(7).reduce(function (a, b) { return a + b; }, 0); labels = labels.slice(0, 7).concat(['أخرى']); values = values.slice(0, 7).concat([rest]); }
      return { kind: 'pie', labels: labels, values: values, centerLabel: cfg.centerLabel || y };
    }
    if (type === 'funnel') return { kind: 'funnel', labels: labels, values: values };
    if (type === 'treemap') return { kind: 'treemap', rows: r.map(function (o) { return { label: o[x], value: toNum(o[y]) }; }) };
    if (type === 'scatter') { var y2 = col(rows, cfg.y2 || (Array.isArray(cfg.y) ? cfg.y[1] : null), true); return { kind: 'scatter', xTitle: y, yTitle: y2, rows: r.map(function (o) { return { x: toNum(o[y]), y: toNum(o[y2]), label: o[x] }; }) }; }
    return { kind: type === 'line' ? 'line' : 'bar', labels: labels, values: values, horizontal: cfg.horizontal };
  }

  // جدول من النتيجة: الأعمدة من "cols" (بالترتيب) وإلا كل أعمدة الصف الأول، حتى "limit" صفًا (30)، والأرقام منسّقة
  function tableOf(cfg, rows) {
    var cols = Array.isArray(cfg.cols) && cfg.cols.length ? cfg.cols.map(function (c) { return col(rows, c, false); }) : Object.keys(rows[0] || {});
    var names = cfg.labels || {}, limit = Math.max(1, Math.min(200, +cfg.limit || 30));
    var w = document.createElement('div'); w.className = 'jb-table';
    var t = document.createElement('table'), hr = t.createTHead().insertRow();
    cols.forEach(function (c) { var th = document.createElement('th'); th.textContent = names[c] || c; hr.appendChild(th); });
    var b = t.createTBody();
    rows.slice(0, limit).forEach(function (o) { var tr = b.insertRow(); cols.forEach(function (c) { var td = tr.insertCell(), v = o[c]; var num = typeof v === 'number' || isNumeric(v); td.textContent = v == null ? '—' : num ? fmtNum(v, cfg.fmt || 'number', cfg.unit) : String(v); if (num) td.className = 'n'; }); });
    w.appendChild(t); return w;
  }

  function renderChart(el) {
    var cfg; try { cfg = JSON.parse(el.getAttribute('data-jeem-chart') || '{}'); } catch (e) { cfg = {}; }
    if (el.getAttribute('data-colors')) cfg.colors = el.getAttribute('data-colors').split(/[,\s]+/).filter(Boolean);
    if (el.__jb) { try { el.__jb.destroy(); } catch (e) {} el.__jb = null; }
    // في شريحة مخفية لحظة الرسم لا تُعرف الخلفية تحته (فيُفترض أبيض): يُعاد رسمه مرة حين يظهر فيُضبط التباين على خلفيته الحقيقية
    if (!(el.getBoundingClientRect().width > 0) && window.ResizeObserver && !el.__jbWait) {
      try { el.__jbWait = new ResizeObserver(function () { if (el.getBoundingClientRect().width > 0) { el.__jbWait.disconnect(); renderChart(el); el.__jbWait = null; } }); el.__jbWait.observe(el); } catch (e2) { el.__jbWait = null; }
    }
    el.innerHTML = '';
    if (cfg.title) { var t = document.createElement('div'); t.className = 'jb-title'; t.textContent = cfg.title; el.appendChild(t); }
    var rows = cfg.q ? rowsOf(cfg.q) : null;
    if (!rows || !rows.length || !window.JEEM_VIZ) {
      var e = document.createElement('div'); e.className = 'jb-empty';
      e.textContent = !cfg.q ? 'رسم غير مربوط ببيانات بعد' : !rows ? 'لا توجد نتيجة للاستعلام ' + cfg.q + ' — حدّث البيانات' : 'الاستعلام بلا صفوف';
      el.appendChild(e); return;
    }
    if (String(cfg.type).toLowerCase() === 'table') { el.appendChild(tableOf(cfg, rows)); return; }
    var plot = document.createElement('div'); plot.className = 'jb-plot'; el.appendChild(plot);
    applyTheme(plot, el, cfg);
    try { el.__jb = window.JEEM_VIZ.mount(plot, specOf(cfg, rows), { fmt: function (v) { return fmtNum(v, cfg.fmt, cfg.unit); } }); }
    catch (err) { plot.textContent = 'تعذّر رسم البيانات: ' + err.message; }
  }

  function renderValue(el) {
    var ref = String(el.getAttribute('data-jeem-value') || ''), dot = ref.indexOf('.');
    var q = dot < 0 ? ref : ref.slice(0, dot), name = dot < 0 ? null : ref.slice(dot + 1), rows = rowsOf(q);
    if (!rows || !rows.length) return; // يبقى النص الحالي (آخر قيمة محفوظة أو «—»)
    var c = col(rows, name, true), agg = (el.getAttribute('data-agg') || '').toLowerCase(), v;
    if (agg === 'count') v = rows.length;
    else if (agg) { var nums = rows.map(function (o) { return toNum(o[c]); }); v = agg === 'sum' ? nums.reduce(function (a, b) { return a + b; }, 0) : agg === 'avg' ? nums.reduce(function (a, b) { return a + b; }, 0) / nums.length : agg === 'min' ? Math.min.apply(null, nums) : agg === 'max' ? Math.max.apply(null, nums) : nums[0]; }
    else { var row = rows[Math.max(0, Math.min(rows.length - 1, +(el.getAttribute('data-row') || 0)))]; v = row[c]; }
    var f = el.getAttribute('data-fmt'); el.textContent = (isNumeric(v) || typeof v === 'number') ? (el.getAttribute('data-prefix') || '') + fmtNum(v, f || 'number', el.getAttribute('data-unit')) : String(v == null ? '—' : v);
  }

  // رسمة قالب استُبدلت ببلوك داخل SVG مشترك (أكثر من رسمة في عنصر واحد بحجم الشريحة): المنطقة مسجَّلة على الـ SVG
  // data-jeem-hide='[[x,y,w,h],…]' بوحدات viewBox، وسكربت القالب يعيد رسم أشكاله عند كل تحميل، فتُخفى كل مرة ما يقع فيها.
  var hideTimer = 0;
  function hideSoon() { if (hideTimer) return; hideTimer = setTimeout(function () { hideTimer = 0; hideRegions(); }, 0); }
  function hideRegions() {
    [].forEach.call(document.querySelectorAll('svg[data-jeem-hide]'), function (v) {
      if (!v.__jbHide) {
        v.__jbHide = 1;
        try { new MutationObserver(hideSoon).observe(v, { childList: true, subtree: true }); } catch (e) { /* متصفح قديم */ }
        try { if (window.ResizeObserver) new ResizeObserver(hideRegions).observe(v); } catch (e2) { /* بلا مراقبة مقاس */ }
      }
      var list; try { list = JSON.parse(v.getAttribute('data-jeem-hide') || '[]'); } catch (e3) { return; }
      if (!list || !list.length) return;
      var vr = v.getBoundingClientRect(), m = v.getScreenCTM && v.getScreenCTM(); if (!m || !(vr.width > 0)) return; // شريحة مخفية: تُعالج عند ظهورها
      m = m.inverse();
      function pt(x, y) { var p = v.createSVGPoint(); p.x = x; p.y = y; return p.matrixTransform(m); }
      [].forEach.call(v.querySelectorAll('rect,path,circle,ellipse,polyline,line,polygon,text,image'), function (n) {
        if (n.hasAttribute('data-jeem-replaced') || n.closest('defs,clipPath,mask,pattern,symbol,foreignObject')) return;
        var r = n.getBoundingClientRect(); if (r.width + r.height <= 0) return;
        var a = pt(r.left, r.top), b = pt(r.right, r.bottom), x0 = Math.min(a.x, b.x), y0 = Math.min(a.y, b.y), w = Math.abs(b.x - a.x), h = Math.abs(b.y - a.y), cx = x0 + w / 2, cy = y0 + h / 2;
        for (var i = 0; i < list.length; i++) {
          var q = list[i];
          if (cx >= q[0] && cx <= q[0] + q[2] && cy >= q[1] && cy <= q[1] + q[3] && w <= q[2] * 1.15 + 2 && h <= q[3] * 1.15 + 2) { n.setAttribute('data-jeem-replaced', ''); break; }
        }
      });
    });
  }


  // ملاءمة الشريحة: المحتوى الذي تضيفه جيم (كروت برسوم) في قالب بإطار ثابت قد يكون أطول من الشريحة فيُقص أسفلها.
  // لكل شريحة ظاهرة فيها بلوك بيانات: يُقاس أسفل محتوى الحاوية التي تضم البلوكات، وإن تجاوز حدّ الشريحة (أو إطارها
  // المقصوص) تُصغَّر الحاوية من أعلاها بالنسبة اللازمة. التحويل في وسم مستقل بسمة مؤقتة لا تُحفظ مع الصفحة.
  var fitCss = null, fitSeq = 0, fitTimer = 0;
  function fitSoon() { if (fitTimer) clearTimeout(fitTimer); fitTimer = setTimeout(function () { fitTimer = 0; fitSlides(); }, 60); }
  function clipOf(el, stop) {
    for (var n = el.parentElement; n && n !== stop; n = n.parentElement) {
      if (n.namespaceURI !== 'http://www.w3.org/1999/xhtml') continue;
      var o = getComputedStyle(n); if (o.overflow !== 'visible' || o.overflowY !== 'visible') return n;
    }
    return stop;
  }
  function hostOf(block, clip) {
    var n = block;
    while (n.parentElement && n.parentElement !== clip) n = n.parentElement;
    if (n.namespaceURI !== 'http://www.w3.org/1999/xhtml') { // داخل SVG القالب: الحاوية هي أول عنصر HTML داخل foreignObject
      var fo = block.closest('foreignObject'); if (!fo) return null;
      n = block; while (n.parentElement && n.parentElement !== fo) n = n.parentElement;
    }
    return n;
  }
  function contentBottom(host) {
    var max = host.getBoundingClientRect().top, list = host.querySelectorAll('*'), i, e, r, cs;
    for (i = 0; i < list.length && i < 2500; i++) {
      e = list[i];
      if (e.namespaceURI !== 'http://www.w3.org/1999/xhtml' && !(e.closest('[data-jeem-chart]') === null && e.tagName.toLowerCase() === 'svg')) continue;
      var blk = e.closest('[data-jeem-chart]'); if (blk && blk !== e) continue;
      r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
      cs = getComputedStyle(e);
      if (cs.visibility === 'hidden' || ((cs.position === 'absolute' || cs.position === 'fixed') && !(e.textContent || '').trim() && !e.matches('[data-jeem-chart],[data-jeem-value]'))) continue;
      if (r.bottom > max) max = r.bottom;
    }
    return max;
  }
  function fitSlides() {
    if (!fitCss) { fitCss = document.getElementById('jeem-fit-css'); if (!fitCss) { fitCss = document.createElement('style'); fitCss.id = 'jeem-fit-css'; document.head.appendChild(fitCss); } }
    var rules = [], hosts = [];
    [].forEach.call(document.querySelectorAll('.slide,[data-slide]'), function (slide) {
      if (slide.parentElement && slide.parentElement.closest('.slide,[data-slide],#jeem-strip')) return;
      var sr = slide.getBoundingClientRect(); if (sr.width < 1 || sr.height < 1) return; // مخفية: تُعالج عند ظهورها
      [].forEach.call(slide.querySelectorAll('[data-jeem-chart],[data-jeem-value]'), function (b) {
        if (b.closest('[data-jeem-embed]')) return; // داخل تضمين: يُصغَّر بآلية التضمين
        var clip = clipOf(b, slide), host = hostOf(b, clip);
        if (!host || host === b && b.matches('[data-jeem-value]') || hosts.some(function (h) { return h.el === host; })) return;
        hosts.push({ el: host, clip: clip });
      });
    });
    [].forEach.call(document.querySelectorAll('[data-jeem-fit]'), function (x) { x.removeAttribute('data-jeem-fit'); });
    fitCss.textContent = '';
    hosts.forEach(function (h) {
      var cr = h.clip.getBoundingClientRect(), top = h.el.getBoundingClientRect().top, bottom = contentBottom(h.el);
      var room = cr.bottom - cr.height * 0.025 - top, need = bottom - top;
      if (!(room > 0) || need <= room + 1) return;
      var s = Math.max(0.2, room / need), k = 'f' + (++fitSeq), t = getComputedStyle(h.el).transform;
      h.el.setAttribute('data-jeem-fit', k);
      rules.push('[data-jeem-fit="' + k + '"]{transform:' + (t && t !== 'none' ? t + ' ' : '') + 'scale(' + s.toFixed(4) + ')!important;transform-origin:50% 0!important}');
    });
    fitCss.textContent = rules.join('\n');
  }

  // ---- التضمين الكامل: المحتوى بعرضه الافتراضي (data-w) يُصغَّر ليملأ الصندوق ويتوسّطه ----
  var embedRo = null, embedTimer = 0;
  function fitEmbedsSoon() { if (embedTimer) return; embedTimer = setTimeout(function () { embedTimer = 0; fitEmbeds(); }, 30); }
  function fitEmbeds() {
    [].forEach.call(document.querySelectorAll('[data-jeem-embed]'), function (box) {
      var inner = box.querySelector(':scope>.jeem-embed-in'); if (!inner) return;
      var W = +box.getAttribute('data-w') || 1280; inner.style.width = W + 'px';
      var H = +box.getAttribute('data-h') || inner.offsetHeight || 1;
      if (box.getAttribute('data-h')) inner.style.height = H + 'px';
      var bw = box.clientWidth; if (bw < 2) return; // مخفي: يُعاد عند ظهوره
      var flow = box.hasAttribute('data-flow'), s, bh;
      if (flow) { s = Math.min(1, bw / W); box.style.height = Math.ceil(H * s) + 'px'; bh = H * s; }
      else { bh = box.clientHeight || H; s = Math.min(bw / W, bh / H); }
      inner.style.transform = 'translate(' + Math.round((bw - W * s) / 2) + 'px,' + Math.round(Math.max(0, bh - H * s) / 2) + 'px) scale(' + s.toFixed(4) + ')';
      if (embedRo && !box.__jeemRo) { box.__jeemRo = true; embedRo.observe(box); embedRo.observe(inner); }
    });
  }
  try { embedRo = new ResizeObserver(fitEmbedsSoon); } catch (e) { embedRo = null; }

  function renderAll() {
    ensureCss(); hideRegions();
    [].forEach.call(document.querySelectorAll('[data-jeem-chart]'), function (el) { if (!el.closest('#jeem-strip')) renderChart(el); });
    [].forEach.call(document.querySelectorAll('[data-jeem-value]'), renderValue);
    fitSoon(); fitEmbeds();
  }
  window.JEEM_BLOCKS = { render: renderAll, renderChart: renderChart, renderValue: renderValue, spec: specOf, table: tableOf, format: fmtNum, fit: fitSlides, fitEmbeds: fitEmbeds, palette: function (el, cfg) { return palette(el || document.body, cfg || {}); } };
  if (document.getElementById('app-shell')) return; // داخل المنصة نفسها: الواجهة البرمجية فقط (معاينة نافذة «رسمة من بياناتي»)
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', renderAll); else renderAll();
  document.addEventListener('jeem:data', renderAll);
  window.addEventListener('jeem:slide', hideSoon);
  window.addEventListener('jeem:slide', fitSoon); document.addEventListener('jeem:slide', fitSoon);
  window.addEventListener('resize', fitSoon); window.addEventListener('resize', fitEmbedsSoon);
  window.addEventListener('jeem:slide', fitEmbedsSoon); document.addEventListener('jeem:slide', fitEmbedsSoon);
  try { new MutationObserver(fitSoon).observe(document.body, { attributes: true, subtree: true, attributeFilter: ['class'] }); } catch (e) { /* بلا مراقبة */ }
  window.addEventListener('load', function () { if (document.fonts && document.fonts.ready) document.fonts.ready.then(renderAll); });
})();
