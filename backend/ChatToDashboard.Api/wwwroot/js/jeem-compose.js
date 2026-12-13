// مُركِّب الشرائح الحتمي (المرحلة 2 من «تحويل اللوحة إلى شرائح»): يحمّل صفحة نموذج شرائح جاهز في إطار مخفي من الأصل نفسه، ويقيس كل شريحة
// (رسومها، أرقامها الكبيرة، جداولها، عنوانها)، ثم يبني العرض من نسخ شرائح النموذج نفسه: الغلاف بعنوان اللوحة، شرائح مؤشرات تُربط أرقامها
// ببيانات العناصر (data-jeem-value)، وشرائح رسوم توضع بلوكات العناصر (data-jeem-chart) مكان رسوم القالب بمواضعها ومقاساتها وألوانها،
// وشريحة الختام. لا موديل في التركيب، وما يحمل أرقام القالب الزائفة يُفرَّغ أو يُخفى (لا تلفيق).
// المرحلة 3 (اختيارية بـ opts.rewrite): تُجمع خانات النص الباقية من القالب (العناوين والنصوص الوصفية) بأطوالها وتُرسل لمن يكتبها
// (الموديل على الخادم، من بيانات اللوحة وحدها)، ثم تُطبَّق في أماكنها ويُفحص فيض كل نص عن مكانه فيُصغَّر خطه أو يُختصر.
// الواجهة: JEEM_COMPOSE.compose({ html, items, title, subtitle, lang, rewrite? }) → { html, placed, slides, notes, texts, fixed }
(function () {
  'use strict';
  var SLIDE = '.slide,[data-slide]';
  var NUM = /^[^\d٠-٩]{0,3}[\d٠-٩][\d٠-٩.,٬٫]*\s*[%٪KMBkmbألفمليونر.س$]{0,6}[+]?$/;
  var CHCLS = /\b(chart|charts|graph|donut|doughnut|pie|gauge|bars|bar-chart|barchart|spark|sparkline|histogram|plot)\b/i;
  var LEGEND = /(^|[\s_-])(legend|legends|lg|key|keys)([\s_-]|$)/i;
  var COUNTER_ATTRS = ['data-count', 'data-target', 'data-value', 'data-to', 'data-num', 'data-val', 'data-countup', 'data-counter', 'data-number'];
  var GENERIC_ACTIVE = ['active', 'current', 'on', 'is-active', 'show', 'visible'];

  function numText(t) {
    t = (t || '').replace(/\s+/g, ' ').trim(); if (!t || t.length > 14 || !NUM.test(t)) return false;
    if (/^(19|20)\d\d$/.test(t)) return false;
    var digits = t.replace(/[^\d٠-٩]/g, '');
    var unit = /[%٪KMBkmbألفمليونر.س$+]|[.,٬٫]\d/.test(t.replace(/^[\d٠-٩]+\.$/, ''));
    return unit || digits.length >= 3;
  }
  function anyNum(t) { t = (t || '').trim(); return !!t && t.length <= 16 && /[\d٠-٩]/.test(t) && /^[^A-Za-zء-ي]*$/.test(t.replace(/(ألف|مليون|مليار|ر\.?\s?س|ريال|SAR|K|M|B)/g, '')); }
  function topSlides(doc) { return [].filter.call(doc.querySelectorAll(SLIDE), function (s) { return !(s.parentElement && s.parentElement.closest(SLIDE + ',#jeem-strip')) && !s.closest('#jeem-strip'); }); }
  function isHtml(e) { return e && e.namespaceURI === 'http://www.w3.org/1999/xhtml'; }
  // ورقة نصية: عنصر HTML نصه مباشر وأبناؤه سطور/تنسيق فقط
  function leaf(e) {
    if (!isHtml(e)) return false;
    for (var i = 0; i < e.children.length; i++) if (!/^(BR|B|STRONG|I|EM|SMALL|SUP|SUB|U|MARK)$/.test(e.children[i].tagName)) return false;
    return !!(e.textContent || '').trim();
  }
  function pathOf(root, el) { var p = []; for (var e = el; e && e !== root; e = e.parentNode) { p.unshift([].indexOf.call(e.parentNode.children, e)); } return p; }
  function at(root, p) {
    if (!p) return null;
    // النسخة تُفهرس مرة عند إنشائها (قبل أي تعديل): إدراج بلوك يزيح ترتيب الإخوة فتشير المسارات التالية إلى عناصر خاطئة
    if (root.__idx) return root.__idx[p.join('.')] || null;
    var e = root; for (var i = 0; i < p.length && e; i++) e = e.children[p[i]]; return e || null;
  }
  function index(root) { var m = {}; (function walk(e, pre) { for (var i = 0; i < e.children.length; i++) { var k = pre ? pre + '.' + i : '' + i; m[k] = e.children[i]; walk(e.children[i], k); } })(root, ''); root.__idx = m; return root; }
  function hex(c) { var m = /rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)/.exec(c || ''); if (!m || m[4] === '0') return ''; return '#' + [m[1], m[2], m[3]].map(function (v) { return (+v).toString(16).padStart(2, '0'); }).join(''); }
  function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  // يكتب النص في أول قطعة تحمله (فيبقى تنسيقها: حجم الخط ولونه في قطع PowerPoint مثلًا) ويفرّغ الباقي
  function setText(el, t) {
    if (!el) return;
    if (!t && EMPTIED) EMPTIED.add(el);
    var nodes = [], w = el.ownerDocument.createTreeWalker(el, 4); for (var n; (n = w.nextNode());) if (n.nodeValue.trim()) nodes.push(n);
    if (!nodes.length) { if (t) el.textContent = t; return; }
    // نص القالب على أسطر يفصلها <br>: النص الجديد يُوزَّع على العدد نفسه من الأسطر بالكلمات
    var lines = el.querySelector && el.querySelector('br') && nodes.length > 1 ? splitLines(t, nodes.length) : [t];
    for (var i = 0; i < nodes.length; i++) nodes[i].nodeValue = lines[i] || '';
  }
  function splitLines(t, n) {
    var w = t.split(/\s+/).filter(Boolean); if (w.length < 2) return [t];
    n = Math.min(n, w.length); var out = [], per = t.length / n, cur = '';
    w.forEach(function (x) { if (cur && (cur + ' ' + x).length > per * 1.15 && out.length < n - 1) { out.push(cur); cur = x; } else cur = cur ? cur + ' ' + x : x; });
    out.push(cur); return out;
  }
  function longest(t) { return t.split('\n').reduce(function (a, x) { return Math.max(a, x.trim().length); }, 0); }

  // عناقيد أشكال SVG كبير بالتقارب المكاني (منقول من clustersOf في عدّة التصميم)
  function clustersOf(win, v) {
    var vr = v.getBoundingClientRect(), va = vr.width * vr.height, gap = Math.max(18, vr.width * 0.035), it = [];
    [].forEach.call(v.querySelectorAll('rect,path,circle,ellipse,polyline,line,polygon,text,image'), function (n) {
      if (n.closest('defs,clipPath,mask,pattern,symbol,foreignObject,[data-jeem-chartable]') || n.hasAttribute('data-jeem-replaced')) return;
      var r = n.getBoundingClientRect(); if (r.width + r.height <= 0 || r.width * r.height > va * 0.7) return; it.push({ n: n, r: r, p: it.length });
    });
    function find(i) { while (it[i].p !== i) { it[i].p = it[it[i].p].p; i = it[i].p; } return i; }
    for (var i = 0; i < it.length; i++) for (var j = i + 1; j < it.length; j++) {
      var a = it[i].r, b = it[j].r;
      if (a.left - gap <= b.right && b.left - gap <= a.right && a.top - gap <= b.bottom && b.top - gap <= a.bottom) { var x = find(i), y = find(j); if (x !== y) it[y].p = x; }
    }
    var g = {}; it.forEach(function (o, k) { var f = find(k); (g[f] = g[f] || []).push(o); });
    return Object.keys(g).map(function (k) {
      var els = g[k], l = Infinity, t = Infinity, r = -Infinity, b = -Infinity;
      els.forEach(function (o) { l = Math.min(l, o.r.left); t = Math.min(t, o.r.top); r = Math.max(r, o.r.right); b = Math.max(b, o.r.bottom); });
      return { els: els.map(function (o) { return o.n; }), left: l, top: t, width: r - l, height: b - t };
    });
  }
  // العناصر الثابتة (الموجودة في ملف النموذج قبل أن تعمل سكربتاته): ما تنشئه السكربتات يُحذف عند التسلسل لأنها تعيد إنشاءه عند كل تحميل —
  // ولو بقي لرسمت فوقه ثانية (تكرار، أو خطأ يوقف بقية سكربت الصفحة ومعه التنقّل بين الشرائح)
  var MARK = '<script id="jc-mark">(function(){var S=new WeakSet();document.querySelectorAll("body *").forEach(function(e){S.add(e)});window.__jeemStatic=S;})()<\/script>';
  function withMark(html) {
    var b = /<body[^>]*>/i.exec(html); if (!b) return html;
    var i = html.toLowerCase().indexOf('<script', b.index + b[0].length); if (i < 0) return html;
    // محتوى حقيقي بعد أول سكربت في الملف: لا يُعرف الثابت منه فتُترك الآلية (أمانًا)
    var rest = html.slice(i).replace(/<script[\s\S]*?<\/script\s*>/gi, '').replace(/<(style|noscript|template)\b[\s\S]*?<\/\1\s*>/gi, '').replace(/<link\b[^>]*>/gi, '').replace(/<!--[\s\S]*?-->/g, '').replace(/<\/(body|html)\s*>/gi, '');
    if (/<[a-z]/i.test(rest)) return html;
    return html.slice(0, i) + MARK + html.slice(i);
  }
  var STATIC = null, OURS = null, LOCK = null, EMPTIED = null;
  // نص وضعه المُركِّب من بيانات اللوحة (تسمية مؤشر أو رسمة، عنوان الغلاف): لا يُرسل لكاتب النصوص
  function lock(e) { if (LOCK && e) LOCK.add(e); return e; }
  // عنوان عنصر اللوحة الموضوع في كل قيمة/بلوك: يُعطى لكاتب النصوص «أقربَ عنصر» لكل خانة (تسمية بطاقة لم يتعرّف عليها القياس مثلًا)
  var ITEM = null;
  function isStatic(e) { return !STATIC || STATIC.has(e) || OURS.has(e) || /^(SCRIPT|STYLE|LINK|NOSCRIPT|TEMPLATE)$/.test(e.tagName); }
  function ours(e) { if (OURS && e) { OURS.add(e); [].forEach.call(e.querySelectorAll ? e.querySelectorAll('*') : [], function (x) { OURS.add(x); }); } return e; }
  // رسمة أنشأها سكربت القالب داخل حاوية ثابتة بمقاسها تقريبًا: الحاوية هي «الرسمة» (تُخفى هي فلا يظهر ما يعيد السكربت رسمه فيها)
  function staticChart(e, frame, s, A) {
    if (!STATIC || isStatic(e)) return e;
    for (var a = e.parentElement; a && a !== frame && a !== s; a = a.parentElement) {
      if (!isStatic(a)) continue;
      var r = a.getBoundingClientRect(); return r.width * r.height / A <= 0.7 ? a : e;
    }
    return e;
  }
  // ---- قياس شريحة ظاهرة في الإطار ----
  function inspect(win, s) {
    var doc = s.ownerDocument, frame = s.querySelector(':scope > .frame') || s;
    var R = frame.getBoundingClientRect(), A = R.width * R.height || 1;
    function vis(e) { var r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return null; var cs = win.getComputedStyle(e); if (cs.visibility === 'hidden' || +cs.opacity === 0) return null; if (r.right < R.left || r.left > R.right || r.bottom < R.top || r.top > R.bottom) return null; return r; }
    function scaleOf(e) { var a = e; while (a && !(a.offsetWidth > 0)) a = a.parentElement; return a ? (a.getBoundingClientRect().width / a.offsetWidth) || 1 : 1; }
    var cands = [], bigSvgs = [];
    [].forEach.call(frame.querySelectorAll('canvas,svg,[data-jeem-chartable],[class]'), function (e) {
      if (e.closest('#jeem-strip,[data-jeem-replaced]')) return;
      var tag = e.tagName.toLowerCase(), ok = false;
      if (tag === 'canvas' || e.hasAttribute('data-jeem-chartable')) ok = true;
      else if (tag === 'svg') {
        if (e.parentElement && e.parentElement.closest('svg')) return;
        var shapes = e.querySelectorAll('rect,path,circle,polyline,line,polygon').length;
        var nums = [].filter.call(e.querySelectorAll('text,tspan'), function (t) { return !t.querySelector('tspan') && numText(t.textContent); }).length;
        ok = shapes >= 3 && (nums >= 2 || CHCLS.test(e.getAttribute('class') || '') || CHCLS.test(e.id || ''));
      } else if (isHtml(e) && CHCLS.test(typeof e.className === 'string' ? e.className : '')) ok = true;
      if (!ok) return;
      var r = vis(e); if (!r) return;
      var a = r.width * r.height / A; if (a < 0.02) return;
      if (a <= 0.7) { var se = staticChart(e, frame, s, A); if (se !== e) { e = se; r = e.getBoundingClientRect(); a = r.width * r.height / A; } }
      // أكبر من 70٪ = لوحة رسم بحجم الشريحة يرسم فيها سكربت القالب أكثر من رسمة: تُقسَّم عناقيد أشكال (كما في «ربط ببياناتك»)
      if (a > 0.7) { if (tag === 'svg' && !e.querySelector('[data-jeem-chartable]') && !/(^|\s)(deco|dec)(\s|$)/.test(e.getAttribute('class') || '')) bigSvgs.push(e); return; }
      cands.push({ e: e, r: r, a: a });
    });
    var charts = cands.filter(function (c) { return !cands.some(function (o) { return o !== c && o.e.contains(c.e); }); });
    bigSvgs.forEach(function (v) {
      if (charts.some(function (c) { return c.e.contains(v) || v.contains(c.e); })) return;
      clustersOf(win, v).forEach(function (cl) {
        var shapes = cl.els.filter(function (n) { return /^(rect|path|circle|ellipse|polyline|line|polygon)$/i.test(n.tagName); });
        var arcs = shapes.filter(function (n) { return n.tagName.toLowerCase() === 'path' && /[Aa]/.test(n.getAttribute('d') || ''); }).length;
        var nums = cl.els.filter(function (n) { return n.tagName.toLowerCase() === 'text' && numText(n.textContent); }).length;
        var a = cl.width * cl.height / A; if (a < 0.02 || a > 0.6) return;
        if (!(shapes.length >= 3 && (nums >= 1 || arcs >= 2 || shapes.length >= 4)) && !(arcs >= 2)) return;
        charts.push({ e: v, r: { left: cl.left, top: cl.top, right: cl.left + cl.width, bottom: cl.top + cl.height, width: cl.width, height: cl.height }, a: a, region: cl });
      });
    });
    function inChart(e) { return charts.some(function (c) { return c.region ? c.region.els.indexOf(e) >= 0 : c.e.contains(e); }); }
    var INLINE = /^(SPAN|B|STRONG|I|EM|SMALL|BR|A|FONT|SUP|SUB|U|MARK)$/;
    function inlineBox(p) { return p && isHtml(p) && [].every.call(p.children, function (c) { return INLINE.test(c.tagName); }); }
    // رقم جزء من جملة (جاره نص بخط مماثل في الفقرة نفسها): ليس مؤشرًا
    function inSentence(e) {
      var p = e.parentElement; if (!inlineBox(p)) return false;
      var f = parseFloat(win.getComputedStyle(e).fontSize);
      return [].some.call(p.childNodes, function (n) {
        if (n === e) return false;
        var t = (n.textContent || '').replace(/[\s\d٠-٩.,%٪]/g, ''); if (t.length < 2) return false;
        var nf = n.nodeType === 1 ? parseFloat(win.getComputedStyle(n).fontSize) : f;
        return nf >= f * 0.8;
      });
    }
    function inRect(e, r) { var b = e.getBoundingClientRect(), cx = b.left + b.width / 2, cy = b.top + b.height / 2; return cx >= r.left && cx <= r.right && cy >= r.top && cy <= r.bottom; }
    var bigFont = R.height * 0.045, kpis = [], overlays = charts.map(function () { return []; });
    [].forEach.call(frame.querySelectorAll('*'), function (e) {
      if (!isHtml(e) || e.closest('#jeem-strip') || inChart(e) || !leaf(e) || !vis(e)) return;
      // نص فوق رسمة (رقم المنتصف، تسمية مطلقة): يُفرَّغ مع استبدال الرسمة
      for (var j = 0; j < charts.length; j++) if (inRect(e, charts[j].r)) { overlays[j].push(e); return; }
      if (e.children.length || inSentence(e)) return;
      var fs = parseFloat(win.getComputedStyle(e).fontSize), tx = (e.textContent || '').trim();
      // رقم مؤشر، أو رقم قصير بخط ضخم (مثل «7» وبجواره «%» في قطعة مستقلة)
      if (!(numText(tx) && fs >= bigFont) && !(/^[\d٠-٩]{1,3}$/.test(tx) && fs >= bigFont * 1.6)) return;
      kpis.push(e);
    });
    var tables = [].filter.call(frame.querySelectorAll('table'), function (t) { return vis(t) && t.rows.length >= 3 && !inChart(t); });
    var text = (frame.innerText || frame.textContent || '').replace(/\s+/g, ' ').trim(), words = text ? text.split(' ').length : 0;
    // العنوان: أكبر نص ظاهر غير رقمي (مرجَّح لأعلى الشريحة)
    var titles = [];
    [].forEach.call(frame.querySelectorAll('h1,h2,h3,h4,h5,p,div,span,strong,b'), function (e) {
      if (!leaf(e) || e.closest('#jeem-strip') || inChart(e)) return;
      var r = vis(e), t = (e.textContent || '').replace(/\s+/g, ' ').trim();
      if (!r || t.length < 2 || t.length > 120 || anyNum(t)) return;
      titles.push({ e: e, f: parseFloat(win.getComputedStyle(e).fontSize) * (r.top < R.top + R.height * 0.4 ? 1.2 : 1), t: t });
    });
    titles.sort(function (a, b) { return b.f - a.f; });
    // عنوان مقسوم على قطع تنسيق (span لكل جزء، كصفحات PowerPoint): يُستبدل نص الفقرة كلها لا قطعة منها
    function whole(e) {
      for (var i = 0; i < 3; i++) {
        var p = e.parentElement; if (!p || p === frame || p === s || !inlineBox(p) || !/^(H[1-6]|P|DIV|SPAN|A|LI)$/.test(p.tagName)) break;
        if ((p.textContent || '').trim().length > 160 || kpis.some(function (k) { return p.contains(k); })) break;
        e = p;
      }
      return e;
    }
    titles.forEach(function (x) { x.e = whole(x.e); });
    var photo = 0;
    [].forEach.call(frame.querySelectorAll('img,image,.photo-ph,[data-jeem-photo]'), function (e) { var r = vis(e); if (r) photo = Math.max(photo, r.width * r.height / A); });
    // لكل رسمة: حاويتها ومكانها ومقاسها بوحدات CSS الأصلية وألوانها
    var chartInfo = charts.map(function (c, ci) {
      var e = c.e, info = { path: pathOf(s, e), svgChart: e.hasAttribute('data-jeem-chartable'), over: overlays[ci].map(function (x) { return pathOf(s, x); }) };
      if (c.region) {
        var v = e, host = v.parentElement, hr = host.getBoundingClientRect(), k = scaleOf(host), m = v.getScreenCTM && v.getScreenCTM();
        info.region = { els: c.region.els.map(function (n) { return pathOf(s, n); }) };
        info.box = { left: Math.round((c.r.left - hr.left) / k), top: Math.round((c.r.top - hr.top) / k), width: Math.round(c.r.width / k), height: Math.round(c.r.height / k) };
        info.hostStatic = win.getComputedStyle(host).position === 'static';
        if (m) { m = m.inverse(); var pt = function (x, y) { var p = v.createSVGPoint(); p.x = x; p.y = y; return p.matrixTransform(m); }; var a1 = pt(c.r.left, c.r.top), b1 = pt(c.r.right, c.r.bottom); info.region.vb = [Math.min(a1.x, b1.x), Math.min(a1.y, b1.y), Math.abs(b1.x - a1.x), Math.abs(b1.y - a1.y)].map(function (x) { return Math.round(x * 10) / 10; }); }
        var cols = [], seen = {};
        c.region.els.forEach(function (n) { if (cols.length >= 4 || !/^(rect|path|circle|polygon)$/i.test(n.tagName)) return; var h = hex(win.getComputedStyle(n).fill); if (!h || seen[h]) return; var vv = parseInt(h.slice(1), 16), rr = vv >> 16, g = (vv >> 8) & 255, b = vv & 255; if (Math.max(rr, g, b) - Math.min(rr, g, b) < 30) return; seen[h] = 1; cols.push(h); });
        info.colors = cols;
        // التسمية: أقرب نص غير رقمي فوق المنطقة مباشرة
        var best = null, bd = 1e9;
        [].forEach.call(frame.querySelectorAll('*'), function (x) {
          if (!leaf(x) || !vis(x)) return; var t = x.textContent.trim(); if (anyNum(t) || t.length > 60 || t.replace(/[^A-Za-z\u0621-\u064A]/g, '').length < 3) return;
          var r = x.getBoundingClientRect(), cx = r.left + r.width / 2; if (cx < c.r.left || cx > c.r.right) return;
          var d = c.r.top - r.bottom; if (d < -r.height * 0.5 || d > c.r.height * 0.25 + 20) return;
          if (d < bd) { bd = d; best = x; }
        });
        info.label = best ? pathOf(s, best) : null;
        return info;
      }
      var cols = [], seen = {};
      [].forEach.call(e.querySelectorAll('rect,path,circle,polygon'), function (n) { if (cols.length >= 4) return; var h = hex(win.getComputedStyle(n).fill); if (!h || seen[h]) return; var v = parseInt(h.slice(1), 16), rr = v >> 16, g = (v >> 8) & 255, b = v & 255; if (Math.max(rr, g, b) - Math.min(rr, g, b) < 30) return; seen[h] = 1; cols.push(h); });
      info.colors = cols;
      if (!info.svgChart && e.parentElement) {
        var host = e.parentElement, hr = host.getBoundingClientRect(), k = scaleOf(host);
        info.box = { left: Math.round((c.r.left - hr.left) / k), top: Math.round((c.r.top - hr.top) / k), width: Math.round(c.r.width / k), height: Math.round(c.r.height / k) };
        info.hostStatic = win.getComputedStyle(host).position === 'static';
      }
      // البطاقة: أعلى سلف يضم هذه الرسمة وحدها وأصغر من 60٪ من الشريحة؛ عنوانها أكبر نص غير رقمي فيها خارج الرسمة
      var card = null;
      for (var a = e.parentElement; a && a !== frame && a !== s; a = a.parentElement) {
        var ar = a.getBoundingClientRect(); if (ar.width * ar.height / A > 0.6) break;
        if (charts.some(function (o) { return o !== c && a.contains(o.e); })) break;
        card = a;
      }
      if (card) {
        info.card = pathOf(s, card);
        var lv = [].filter.call(card.querySelectorAll('*'), function (x) { return leaf(x) && !e.contains(x) && vis(x); });
        var best = null, bf = 0;
        lv.forEach(function (x) { var t = x.textContent.trim(); if (anyNum(t) || t.length > 70) return; var f = parseFloat(win.getComputedStyle(x).fontSize); if (f > bf) { bf = f; best = x; } });
        info.label = best ? pathOf(s, best) : null;
        info.clear = lv.filter(function (x) { return x !== best && (anyNum(x.textContent) || (x.textContent.trim().length <= 14 && parseFloat(win.getComputedStyle(x).fontSize) <= bf * 0.85)); }).map(function (x) { return pathOf(s, x); });
        info.legends = [].filter.call(card.querySelectorAll('*'), function (x) { return !e.contains(x) && x !== best && !x.contains(best) && (LEGEND.test(typeof x.className === 'string' ? x.className : (x.getAttribute && x.getAttribute('class')) || '') || (/^(UL|OL)$/.test(x.tagName) && x.children.length >= 2)); }).map(function (x) { return pathOf(s, x); });
      }
      return info;
    });
    var titles0 = titles[0] ? titles[0].e : null;
    // لكل رقم كبير: بلاطته وتسميته والنصوص التي تُفرَّغ
    var kpiInfo = kpis.map(function (n) {
      var tile = null;
      for (var a = n.parentElement; a && a !== frame && a !== s; a = a.parentElement) {
        var ar = a.getBoundingClientRect(); if (ar.width * ar.height / A > 0.45) break;
        if (kpis.some(function (o) { return o !== n && a.contains(o); }) || charts.some(function (c) { return a.contains(c.e); })) break;
        tile = a;
      }
      var nf = parseFloat(win.getComputedStyle(n).fontSize), nw = n.parentElement ? n.parentElement.getBoundingClientRect().width / scaleOf(n.parentElement) : 0;
      // القيمة المختصرة حتى ~5 محارف مكان رقم القالب: الخط يُصغَّر بنسبة عرض الرقم الأصلي (حتى النصف) أو عرض صندوقه الضيق
      var w0 = n.getBoundingClientRect().width / scaleOf(n), need = nf * 0.58 * 5, fit = nf;
      if (w0 && w0 < need) fit = Math.min(fit, Math.max(nf * 0.5, nf * w0 / need));
      if (nw && nw < need) fit = Math.min(fit, Math.max(10, nw / (0.58 * 5)));
      var info = { path: pathOf(s, n), tile: tile ? pathOf(s, tile) : null, label: null, clear: [], fit: fit < nf - 0.5 ? Math.floor(fit) : 0 };
      if (!tile || !tile.querySelector) tile = null;
      if (tile) {
        var lv = [].filter.call(tile.querySelectorAll('*'), function (x) { return x !== n && !x.contains(n) && !n.contains(x) && leaf(x) && vis(x); }), label = null;
        lv.forEach(function (x) { var t = x.textContent.trim(); if (!label && !anyNum(t) && t.length <= 60) label = x; });
        info.label = label ? pathOf(s, label) : null;
        info.clear = lv.filter(function (x) { return x !== label; }).map(function (x) { return pathOf(s, x); });
      }
      if (!info.label) {
        var nr = n.getBoundingClientRect(), best = null, bd = 1e9, lim = Math.max(60, nr.height * 1.6);
        [].forEach.call(frame.querySelectorAll('*'), function (x) {
          if (x === n || !leaf(x) || inChart(x) || x.contains(n) || n.contains(x) || kpis.indexOf(x) >= 0) return;
          var t = (x.textContent || '').trim(); if (anyNum(t) || t.length > 40 || t.replace(/[^A-Za-z\u0621-\u064A]/g, '').length < 3 || (titles0 && titles0.contains(x))) return;
          var r = vis(x); if (!r) return;
          var cx = r.left + r.width / 2; if (cx < nr.left - nr.width * 0.6 || cx > nr.right + nr.width * 0.6) return;
          var below = r.top + r.height / 2 >= nr.top + nr.height / 2, d = below ? r.top - nr.bottom : nr.top - r.bottom; if (d < -nr.height * 0.4 || d > lim) return; d = Math.abs(d);
          if (parseFloat(win.getComputedStyle(x).fontSize) > parseFloat(win.getComputedStyle(n).fontSize) * 1.05) return;
          if (d < bd) { bd = d; best = x; }
        });
        if (best && !(titles0 && titles0.contains(best))) info.label = pathOf(s, best);
      }
      return info;
    });
    // أرقام القالب الأخرى خارج الرسوم (نسب صغيرة، مبالغ بخط عادي): تُفرَّغ في شرائح البيانات حتى لا تبقى أرقام زائفة
    var stray = [].filter.call(frame.querySelectorAll('*'), function (e) {
      if (!leaf(e) || e.children.length || inChart(e) || kpis.indexOf(e) >= 0 || overlays.some(function (o) { return o.indexOf(e) >= 0; }) || !vis(e)) return false;
      var t = (e.textContent || '').trim(); return numText(t) || /^[\d٠-٩]{1,3}\s*[%٪]$/.test(t) || /^[%٪]$/.test(t);
    });
    var titleEl = titles[0] ? titles[0].e : null;
    var titleBottom = titleEl ? Math.max(0, Math.min(1, (titleEl.getBoundingClientRect().bottom - R.top) / R.height)) : 0;
    var subEl = titles.filter(function (x) { return x.e !== titleEl && !(titleEl && (titleEl.contains(x.e) || x.e.contains(titleEl))); })[0];
    var tFont = titleEl ? win.getComputedStyle(titleEl) : null;
    return {
      charts: chartInfo, kpis: kpiInfo,
      tables: tables.map(function (t) { var r = t.getBoundingClientRect(), host = t.parentElement, hr = host.getBoundingClientRect(), k = scaleOf(host); return { path: pathOf(s, t), box: { left: Math.round((r.left - hr.left) / k), top: Math.round((r.top - hr.top) / k), width: Math.round(r.width / k), height: Math.round(r.height / k) }, hostStatic: win.getComputedStyle(host).position === 'static' }; }),
      title: titleEl ? pathOf(s, titleEl) : null, titleBottom: titleBottom, stray: stray.map(function (x) { return pathOf(s, x); }), titleText: titles[0] ? titles[0].t : '', sub: subEl ? pathOf(s, subEl.e) : null,
      titleStyle: tFont ? { size: tFont.fontSize, family: tFont.fontFamily, color: tFont.color, weight: tFont.fontWeight, len: longest(titles[0].e.innerText || titles[0].e.textContent || ''), px: parseFloat(tFont.fontSize) } : null,
      frame: frame === s ? null : pathOf(s, frame), size: { w: frame.offsetWidth || Math.round(R.width), h: frame.offsetHeight || Math.round(R.height) },
      words: words, photo: photo
    };
  }
  function roleOf(x, i, n) {
    var t = x.titleText + ' ';
    if (i === 0) return 'cover';
    if (i === n - 1 && /شكر|thank|أسئلة|question|تواصل|contact/i.test(t + (x.words < 40 ? 'x' : ''))) return 'closing';
    if (x.tables.length) return 'table';
    if (x.charts.length) return 'chart';
    if (x.kpis.length >= 2) return 'kpi';
    if (i === n - 1 && x.words <= 25) return 'closing';
    if (x.photo >= 0.35 && x.words <= 40) return 'image';
    return 'text';
  }

  // ---- البلوكات ----
  function chartBlock(doc, item, info) {
    var cfg = JSON.parse(JSON.stringify(item.cfg || {}));
    if (info && info.colors && info.colors.length >= 2 && !cfg.colors) cfg.colors = info.colors;
    var b = doc.createElement('div'); b.setAttribute('data-jeem-chart', JSON.stringify(cfg)); b.style.boxSizing = 'border-box'; if (ITEM) ITEM.set(b, item.title);
    return ours(b);
  }
  // نص أطول من نص القالب في المكان نفسه: يُصغَّر خطه بنسبة الطول (حتى 60٪) فلا يُقص في صندوق القالب
  function setTitle(el, t, st) {
    setText(el, t); if (!el || !st || !st.len || !st.px) return;
    var k = st.len / Math.max(1, longest(el.innerText || el.textContent || t)); if (k >= 0.85) return;
    el.style.fontSize = Math.round(st.px * Math.max(0.55, k)) + 'px';
  }
  function hide(e) { if (e) { e.setAttribute('data-jeem-replaced', ''); e.style.setProperty('display', 'none', 'important'); } }
  function ghost(e) { if (e) e.style.setProperty('visibility', 'hidden', 'important'); }
  // يضع البلوك مكان رسمة/جدول القالب في نسخة الشريحة
  function placeAt(clone, doc, info, block) {
    var el = at(clone, info.path); if (!el) return false;
    if (info.region) {
      var hostR = el.parentElement; if (!hostR) return false;
      if (info.hostStatic) hostR.style.position = 'relative';
      block.setAttribute('data-jeem-free', '');
      block.style.cssText += ';position:absolute;z-index:5;left:' + info.box.left + 'px;top:' + info.box.top + 'px;width:' + info.box.width + 'px;height:' + info.box.height + 'px';
      hostR.appendChild(block);
      info.region.els.forEach(function (p) { hide(at(clone, p)); });
      // سكربت القالب يعيد رسم أشكاله عند كل تحميل: المنطقة تُسجَّل على الـ SVG فيخفيها jeem-blocks.js كل مرة
      if (info.region.vb) { var list = []; try { list = JSON.parse(el.getAttribute('data-jeem-hide') || '[]'); } catch (e1) { list = []; } list.push(info.region.vb); el.setAttribute('data-jeem-hide', JSON.stringify(list)); }
      return true;
    }
    if (info.svgChart) {
      var fo = doc.createElementNS('http://www.w3.org/2000/svg', 'foreignObject');
      fo.setAttribute('x', '0'); fo.setAttribute('y', '0'); fo.setAttribute('width', el.getAttribute('data-w') || '400'); fo.setAttribute('height', el.getAttribute('data-h') || '300');
      if (el.getAttribute('transform')) fo.setAttribute('transform', el.getAttribute('transform'));
      fo.setAttribute('data-jeem-chart-fo', ''); block.style.width = '100%'; block.style.height = '100%'; ours(fo);
      fo.appendChild(block); el.parentNode.insertBefore(fo, el.nextSibling);
    } else {
      var host = el.parentElement; if (!host || !info.box) return false;
      if (info.hostStatic) host.style.position = 'relative';
      block.setAttribute('data-jeem-free', '');
      block.style.cssText += ';position:absolute;z-index:5;left:' + info.box.left + 'px;top:' + info.box.top + 'px;width:' + info.box.width + 'px;height:' + info.box.height + 'px';
      host.appendChild(block);
    }
    hide(el); return true;
  }
  function bindValue(clone, info, item) {
    var n = at(clone, info.path); if (!n) return;
    ITEM.set(n, item.title); n.setAttribute('data-jeem-value', item.valueRef); n.setAttribute('data-fmt', 'compact'); n.textContent = ''; n.style.whiteSpace = 'nowrap'; if (info.fit) n.style.fontSize = info.fit + 'px';
    for (var a = n; a; a = a.parentElement) { COUNTER_ATTRS.forEach(function (x) { a.removeAttribute(x); }); if (info.tile && a === at(clone, info.tile)) break; }
    if (info.label) { var lb = at(clone, info.label); setText(lb, item.title); lock(lb); }
    info.clear.forEach(function (p) { setText(at(clone, p), ''); });
  }
  function dropKpi(clone, info) { var t = info.tile ? at(clone, info.tile) : at(clone, info.path); ghost(t); }

  // ---- المرحلة 3: نصوص الشرائح ----
  var INLINE_T = /^(SPAN|B|STRONG|I|EM|SMALL|BR|A|FONT|SUP|SUB|U|MARK|tspan)$/;
  var LETTERS = /[A-Za-zء-ي]{2}/;
  function hiddenInline(e, root) {
    for (var a = e; a && a !== root.parentNode; a = a.parentElement) {
      if (a.hasAttribute && a.hasAttribute('data-jeem-replaced')) return true;
      var st = a.style; if (st && (st.display === 'none' || st.visibility === 'hidden')) return true;
      if (a.hidden) return true;
    }
    return false;
  }
  // نص العنصر كما يُقرأ: فاصل الأسطر <br> مسافة (textContent يلصق الكلمتين)
  function textOf(e) { var t = ''; (function walk(n) { for (var k = n.firstChild; k; k = k.nextSibling) { if (k.nodeType === 3) t += k.nodeValue; else if (k.nodeType === 1) { if (k.tagName === 'BR') t += ' '; else walk(k); } } })(e); return t.replace(/\s+/g, ' ').trim(); }
  function directText(e) { var t = ''; for (var n = e.firstChild; n; n = n.nextSibling) if (n.nodeType === 3) t += n.nodeValue; return t; }
  // خانات النص في الشرائح المركّبة: عناصر نصها كله «سطري» (بلا كتل داخلها) وفيه حروف، غير مخفية، وليست مما وضعه المُركِّب من البيانات
  function collectSlots(out) {
    var slots = [];
    out.forEach(function (c, j) {
      var taken = [];
      [].forEach.call(c.querySelectorAll('*'), function (e) {
        if (slots.length >= 160) return;
        if (taken.some(function (x) { return x.contains(e); })) return;
        if (/^(SCRIPT|STYLE|BUTTON|INPUT|SELECT|TEXTAREA|OPTION|LABEL|NOSCRIPT|TEMPLATE)$/i.test(e.tagName)) return;
        if (e.closest('[data-jeem-chart],[data-jeem-compose],[data-jeem-value],[data-jeem-chart-fo]') || e.querySelector('[data-jeem-chart],[data-jeem-value]')) return;
        var svgText = /^text$/i.test(e.tagName);
        if (!svgText && ![].every.call(e.children, function (k) { return INLINE_T.test(k.tagName); })) return;
        if (!svgText && !LETTERS.test(directText(e)) && !(e.children.length && LETTERS.test(e.textContent))) return;
        var t = textOf(e);
        if (!LETTERS.test(t) || t.length > 400) return;
        taken.push(e);
        if (LOCK.has(e) || [].some.call(e.querySelectorAll('*'), function (x) { return LOCK.has(x); })) return;
        for (var a = e.parentElement; a && a !== c; a = a.parentElement) if (LOCK.has(a)) return;
        if (hiddenInline(e, c)) return;
        var isTitle = c.__t && (c.__t === e || c.__t.contains(e) || e.contains(c.__t));
        var words = t.split(' ').length;
        var kind = isTitle ? 'title' : (t.length <= 24 && words <= 3 ? 'label' : 'body');
        // تسمية قصيرة داخل بطاقة رسمة استُبدلت (شرح ألوان أو فئات القالب): بيانات القالب لا نص يُكتب — تُخفى
        if (kind === 'label' && (c.__cards || []).some(function (k) { return k.contains(e); })) { ghost(e); return; }
        var max = kind === 'title' ? Math.min(90, Math.max(28, t.length)) : kind === 'label' ? Math.max(12, Math.round(t.length * 1.15)) : Math.max(20, Math.round(t.length * 1.1));
        slots.push({ el: e, id: 's' + (slots.length + 1), slide: j + 1, kind: kind, text: t, max: max });
      });
    });
    return slots;
  }
  // صندوق من القالب (إطار أو خلفية) فرغ كل نصه بعد التركيب أو كتابة النصوص — رقم زائف فُرِّغ وتسميته أُخفيت — يُخفى حتى لا يبقى مستطيل فارغ.
  // الصناديق الزخرفية التي لم يكن فيها نص أصلًا لا تُمس (لا أبناء نصية فيها).
  var BOXTXT = /^(B|STRONG|SPAN|P|H[1-6]|EM|I|SMALL|LABEL|DIV)$/;
  function emptyBoxes(win, out, activeCls) {
    var n = 0;
    function shown(x) { var cs = win.getComputedStyle(x); return cs.display !== 'none' && cs.visibility !== 'hidden' && +cs.opacity !== 0; }
    function boxed(cs) { var bw = ['Top', 'Right', 'Bottom', 'Left'].some(function (k) { return parseFloat(cs['border' + k + 'Width']) > 0 && cs['border' + k + 'Style'] !== 'none'; }); return bw || !!hex(cs.backgroundColor) || (cs.backgroundImage && cs.backgroundImage !== 'none'); }
    for (var j = 0; j < out.length; j++) {
      if (!showOnly(win, out, j, activeCls)) continue;
      out.forEach(function (c, k) { if (k !== j && c.__saved) { if (c.__saved.st == null) c.removeAttribute('style'); else c.setAttribute('style', c.__saved.st); } });
      var c = out[j], frame = c.querySelector('.frame') || c, F = frame.getBoundingClientRect(), A = Math.max(1, F.width * F.height);
      [].forEach.call(frame.querySelectorAll('*'), function (e) {
        if (!isHtml(e) || e === frame || (LOCK && LOCK.has(e)) || !shown(e)) return;
        if (e.closest('[data-jeem-chart],[data-jeem-value],[data-jeem-parked]') || e.querySelector('[data-jeem-chart],[data-jeem-value],[data-jeem-motion-embed]')) return;
        var r = e.getBoundingClientRect(); if (r.width < 8 || r.height < 8 || r.width * r.height > A * 0.35) return;
        var kids = [].filter.call(e.querySelectorAll('*'), function (x) { return isHtml(x) && BOXTXT.test(x.tagName); });
        // كان فيه نص أصلًا: نص باقٍ (مخفي) أو عنصر فرّغه المُركِّب — وإلا فهو زخرفة (شريط تقدّم، خط) لا تُمس
        if (!kids.length || !((e.textContent || '').trim() || kids.some(function (x) { return EMPTIED.has(x); }))) return;
        var tw = e.ownerDocument.createTreeWalker(e, 4), live = false;
        for (var tn; !live && (tn = tw.nextNode());) if (tn.nodeValue.trim() && shown(tn.parentElement)) live = true;
        if (live) return;
        if ([].some.call(e.querySelectorAll('img,svg,canvas,video,iframe,picture'), function (x) { return shown(x) && x.getBoundingClientRect().width > 4; })) return;
        if (!boxed(win.getComputedStyle(e))) return;
        ghost(e); n++;
      });
    }
    restoreSlides(out);
    return n;
  }
  // إظهار شريحة واحدة من المركّبة للقياس (أصناف التفعيل، وإلغاء إخفاء مضمّن مؤقتًا)؛ restore يعيد الأصناف والأنماط كما كانت
  function showOnly(win, out, j, activeCls) {
    out.forEach(function (c, k) {
      if (c.__saved === undefined) c.__saved = { cls: c.getAttribute('class'), st: c.getAttribute('style') };
      (activeCls.length ? activeCls : ['active']).forEach(function (x) { c.classList.toggle(x, k === j); });
    });
    var c = out[j], cs = win.getComputedStyle(c);
    if (cs.display === 'none') c.style.setProperty('display', 'block', 'important');
    if (cs.visibility === 'hidden') c.style.setProperty('visibility', 'visible', 'important');
    if (+cs.opacity === 0) c.style.setProperty('opacity', '1', 'important');
    return c.getBoundingClientRect().width > 2;
  }
  function restoreSlides(out) {
    out.forEach(function (c) {
      if (!c.__saved) return;
      if (c.__saved.cls == null) c.removeAttribute('class'); else c.setAttribute('class', c.__saved.cls);
      if (c.__saved.st == null) c.removeAttribute('style'); else c.setAttribute('style', c.__saved.st);
      c.__saved = undefined;
    });
  }
  function measureAll(win, out, slots, activeCls, fn) {
    for (var j = 0; j < out.length; j++) {
      var list = slots.filter(function (x) { return x.slide === j + 1; }); if (!list.length) continue;
      if (!showOnly(win, out, j, activeCls)) continue;
      // إعادة ضبط الإظهار المؤقت لبقية الشرائح
      out.forEach(function (c, k) { if (k !== j && c.__saved) { if (c.__saved.st == null) c.removeAttribute('style'); else c.setAttribute('style', c.__saved.st); } });
      list.forEach(function (x) { fn(x, out[j]); });
    }
    restoreSlides(out);
  }
  function clipBox(win, e, slide) {
    for (var a = e.parentElement; a; a = a.parentElement) {
      var cs = win.getComputedStyle(a);
      if (a === slide || cs.overflowX !== 'visible' || cs.overflowY !== 'visible') return a.getBoundingClientRect();
      if (a === slide.parentElement) break;
    }
    return slide.getBoundingClientRect();
  }
  // مستطيل النص نفسه (لا صندوق العنصر): نص قصير في صندوق عريض لا «يصطدم» بما حوله
  function textRect(e) {
    try { var rg = e.ownerDocument.createRange(); rg.selectNodeContents(e); var r = rg.getBoundingClientRect(); if (r.width > 0 && r.height > 0) return r; } catch (er) { /* */ }
    return e.getBoundingClientRect();
  }
  function hits(a, b, pad) { return a.left < b.right - pad && a.right > b.left + pad && a.top < b.bottom - pad && a.bottom > b.top + pad; }
  // عناصر الشريحة الظاهرة التي قد يصطدم بها نص طال: نصوص وصور ورسوم وبلوكات وصناديق ملوّنة (للقياس فقط)
  function obstaclesOf(win, slide) {
    var list = [];
    [].forEach.call(slide.querySelectorAll('*'), function (e) {
      var r = e.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
      var tag = e.tagName.toUpperCase(), solid = /^(IMG|SVG|CANVAS|VIDEO|TABLE)$/.test(tag) || e.hasAttribute('data-jeem-chart') || e.hasAttribute('data-jeem-value');
      if (!solid && isHtml(e)) {
        var cs = win.getComputedStyle(e); if (cs.visibility === 'hidden' || +cs.opacity === 0) return;
        var bg = cs.backgroundColor, img = cs.backgroundImage;
        solid = (bg && !/rgba?\(\s*0,\s*0,\s*0,\s*0\)|transparent/.test(bg)) || (img && img !== 'none') || (!e.children.length && (e.textContent || '').trim());
        if (solid && r.width * r.height > slide.getBoundingClientRect().width * slide.getBoundingClientRect().height * 0.6) solid = false;
      } else if (!isHtml(e) && tag !== 'SVG') solid = solid || (tag === 'TEXT' && (e.textContent || '').trim());
      if (solid) list.push({ e: e, r: r });
    });
    return list;
  }
  function overflowing(win, x, slide) {
    var e = x.el, r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false;
    if (slide.__obs) {
      var tr = textRect(e);
      for (var i = 0; i < slide.__obs.length; i++) {
        var o = slide.__obs[i];
        if (o.e === e || o.e.contains(e) || e.contains(o.e) || (x.ign && x.ign.has(o.e))) continue;
        if (hits(tr, o.e.getBoundingClientRect(), 4)) return true;
      }
    }
    var b = clipBox(win, e, slide), tol = 2;
    if (r.bottom > b.bottom + tol || r.top < b.top - tol || r.right > b.right + tol || r.left < b.left - tol) return true;
    if (x.h0 && r.height > x.h0 * 1.6 + 6) return true;
    if (x.svg && x.w0 && r.width > x.w0 * 1.35 + 6) return true;
    // نص لا يلتف (nowrap) أو صندوق بارتفاع ثابت: المحتوى يفيض عن الصندوق نفسه وإن بقي الصندوق في مكانه
    if (!x.svg && e.clientWidth > 0 && (e.scrollWidth - e.clientWidth > (x.ox0 || 0) + 3 || e.scrollHeight - e.clientHeight > (x.oy0 || 0) + 3)) return true;
    return false;
  }
  async function rewriteTexts(win, doc, out, activeCls, opts, L) {
    var notes = [], slots = collectSlots(out);
    if (!slots.length) return { texts: 0, fixed: 0, notes: notes };
    // القيم المربوطة فارغة هنا (لا بيانات في إطار التركيب): رقم تقريبي بطولها المعتاد مؤقتًا حتى يُحسب الاصطدام بها
    var vals = []; out.forEach(function (c) { [].forEach.call(c.querySelectorAll('[data-jeem-value]'), function (v) { if (!v.textContent) { v.textContent = '88.8K'; vals.push(v); } }); });
    try { return await rewriteInner(win, doc, out, activeCls, opts, L, notes, slots); }
    finally { vals.forEach(function (v) { v.textContent = ''; }); }
  }
  async function rewriteInner(win, doc, out, activeCls, opts, L, notes, slots) {
    measureAll(win, out, slots, activeCls, function (x, slide) {
      var e = x.el, r = e.getBoundingClientRect(); x.h0 = r.height; x.w0 = r.width; x.svg = !isHtml(e);
      if (!x.svg) { x.ox0 = Math.max(0, e.scrollWidth - e.clientWidth); x.oy0 = Math.max(0, e.scrollHeight - e.clientHeight); }
      // ما يتقاطع مع النص الأصلي (خلفية، شكل تحته) لا يُعدّ اصطدامًا لاحقًا
      if (!slide.__obs) slide.__obs = obstaclesOf(win, slide);
      var tr = textRect(e); x.ign = new Set(); slide.__obs.forEach(function (o) { if (hits(tr, o.r, 1)) x.ign.add(o.e); });
      // أقرب عنصر من اللوحة إلى الخانة (بمركزيهما، ضمن ربع عرض الشريحة)
      var sr = slide.getBoundingClientRect(), best = null, bd = sr.width * 0.25, cx = tr.left + tr.width / 2, cy = tr.top + tr.height / 2;
      [].forEach.call(slide.querySelectorAll('[data-jeem-value],[data-jeem-chart]'), function (v) {
        var t = ITEM.get(v); if (!t) return; var r2 = v.getBoundingClientRect(); if (r2.width < 1) return;
        var dx = Math.max(r2.left - cx, 0, cx - r2.right), dy = Math.max(r2.top - cy, 0, cy - r2.bottom), d = Math.sqrt(dx * dx + dy * dy);
        if (d < bd) { bd = d; best = t; }
      });
      if (best && x.kind !== 'title') x.near = best;
    });
    out.forEach(function (c) { c.__obs = null; });
    var res;
    try {
      res = await opts.rewrite({
        slides: out.map(function (c, j) { return { n: j + 1, role: c.__role || 'text', title: c.__t ? (c.__t.textContent || '').replace(/\s+/g, ' ').trim() : null, widgets: c.__w || [] }; }),
        slots: slots.map(function (x) { return { id: x.id, slide: x.slide, kind: x.kind, text: x.text, max: x.max, near: x.near || null }; })
      });
    } catch (e) {
      notes.push(L('تعذّر على الموديل كتابة نصوص الشرائح (' + (e && e.message || e) + ') — بقيت نصوص النموذج.', 'The model could not write the slide texts (' + (e && e.message || e) + ') — template texts were kept.'));
      return { texts: 0, fixed: 0, notes: notes };
    }
    var map = (res && res.texts) || {}, done = 0, hidden = 0;
    slots.forEach(function (x) {
      if (!Object.prototype.hasOwnProperty.call(map, x.id)) return;
      var t = String(map[x.id] || '').trim();
      if (!t) { ghost(x.el); x.gone = true; hidden++; return; }
      setText(x.el, t);
      x.done = true; done++;
    });
    var rejected = (res && res.rejected) || [];
    if (rejected.length) notes.push(L('رُفضت نصوص من الموديل فيها أرقام ليست في بيانات اللوحة، وبقي نص القالب مكانها: ' + rejected.length, rejected.length + ' model texts were rejected for numbers not in the dashboard data — the template text was kept.'));
    // فحص الفيض: نص خرج عن صندوقه أو طال كثيرًا عن نص القالب → يُصغَّر خطه حتى 70٪ ثم يُختصر بالكلمات
    var fixed = 0;
    measureAll(win, out, slots.filter(function (x) { return x.done; }), activeCls, function (x, slide) {
      if (!slide.__obs) slide.__obs = obstaclesOf(win, slide);
      if (!overflowing(win, x, slide)) return;
      var e = x.el, base = parseFloat(win.getComputedStyle(e).fontSize) || 16, f = 1;
      while (f > 0.72 && overflowing(win, x, slide)) { f -= 0.06; e.style.fontSize = (base * f).toFixed(1) + 'px'; }
      if (overflowing(win, x, slide)) {
        var words = (e.textContent || '').replace(/\s+/g, ' ').trim().split(' ');
        while (words.length > 3 && overflowing(win, x, slide)) { words.pop(); setText(e, words.join(' ').replace(/[،,.:؛-]+$/, '') + '…'); }
      }
      fixed++;
    });
    if (fixed) notes.push(L('نصوص صُغِّر خطها أو اختُصرت لتبقى داخل أماكنها في القالب: ' + fixed, fixed + ' texts were shrunk or shortened to stay inside their template space.'));
    if (hidden) notes.push(L('نصوص من القالب لا تخص اللوحة (أسماء، بيانات تواصل…) أُخفيت: ' + hidden, hidden + ' template texts unrelated to the dashboard (names, contact details…) were hidden.'));
    return { texts: done, fixed: fixed, notes: notes };
  }

  // ---- التركيب ----
  async function compose(opts) {
    var items = opts.items || [], en = opts.lang === 'en';
    var L = function (ar, e) { return en ? e : ar; };
    var f = document.createElement('iframe'); f.setAttribute('sandbox', 'allow-scripts allow-same-origin'); f.setAttribute('aria-hidden', 'true'); f.tabIndex = -1;
    f.style.cssText = 'position:fixed;left:-20000px;top:0;width:1280px;height:760px;border:0;visibility:hidden;pointer-events:none';
    var loaded = new Promise(function (res, rej) { f.addEventListener('load', res); setTimeout(function () { rej(new Error(L('انتهت مهلة تحميل النموذج', 'Template load timed out'))); }, 20000); });
    f.srcdoc = withMark(opts.html); document.body.appendChild(f);
    try {
      await loaded; await wait(700);
      var win = f.contentWindow, doc = f.contentDocument;
      STATIC = win.__jeemStatic || null; OURS = new WeakSet(); LOCK = new WeakSet(); EMPTIED = new WeakSet(); ITEM = new WeakMap();
      try { await doc.fonts.ready; } catch (e) { /* */ }
      var kill = doc.createElement('style'); kill.id = 'jc-style';
      kill.textContent = '#jeem-strip{display:none!important}html{--jeem-strip-w:0px!important;--jeem-strip-h:0px!important}*,*::before,*::after{transition:none!important;animation:none!important}';
      doc.head.appendChild(kill);
      var slides = topSlides(doc), n = slides.length;
      if (n < 2) throw new Error(L('صفحة النموذج ليست شرائح', 'The template page is not slides'));
      // حالة التحميل: صنف الشريحة الظاهرة وأنماطها المضمّنة (لإعادتها على النسخ)
      var loadCls = slides.map(function (s) { return [].slice.call(s.classList); }), loadStyle = slides.map(function (s) { return s.getAttribute('style'); });
      var activeCls = loadCls[0].filter(function (c) { return loadCls[1].indexOf(c) < 0; });
      if (!activeCls.length) activeCls = GENERIC_ACTIVE.filter(function (c) { return loadCls[0].indexOf(c) >= 0; });
      var meta = [];
      for (var i = 0; i < n; i++) {
        if (typeof win.goToSlide === 'function') { try { win.goToSlide(i); } catch (e) { /* */ } }
        else slides.forEach(function (s, k) { (activeCls.length ? activeCls : ['active']).forEach(function (c) { s.classList.toggle(c, k === i); }); });
        await wait(120);
        var m = inspect(win, slides[i]); m.role = roleOf(m, i, n); m.index = i; meta.push(m);
      }
      var kpiItems = items.filter(function (x) { return x.kind === 'kpi'; }), others = items.filter(function (x) { return x.kind !== 'kpi'; });
      var kpiTpls = meta.filter(function (m) { return m.role === 'kpi'; }).sort(function (a, b) { return Math.abs(4 - a.kpis.length) - Math.abs(4 - b.kpis.length); });
      var chartTpls = meta.filter(function (m) { return m.role === 'chart'; });
      var tableTpls = meta.filter(function (m) { return m.role === 'table'; });
      var blankTpl = meta.filter(function (m) { return m.role === 'text' && m.title; })[0] || chartTpls[0] || meta.filter(function (m) { return m.index > 0 && m.title; })[0] || meta[1];
      var closing = meta[n - 1].role === 'closing' ? meta[n - 1] : null;
      var out = [], notes = [], placed = 0, kpiCursor = 0;
      function clone(m) {
        var o = slides[m.index], c = o.cloneNode(true);
        if (STATIC) (function mark(a, b) { if (STATIC.has(a)) OURS.add(b); for (var i = 0; i < a.children.length; i++) mark(a.children[i], b.children[i]); })(o, c);
        index(c); c.__src = m.index; return c;
      }
      function clearStray(c, m) { (m.stray || []).forEach(function (p) { var e = at(c, p); if (e && !e.hasAttribute('data-jeem-value')) setText(e, ''); }); }
      function nextKpi() { if (!kpiItems.length) return null; var x = kpiItems[kpiCursor % kpiItems.length]; kpiCursor++; return x; }
      function titleOf(list) { var pages = list.map(function (x) { return x.page || ''; }); return pages[0] && pages.every(function (p) { return p === pages[0]; }) ? pages[0] : opts.title; }
      // شريحة عامة من شريحة النموذج: تُفرَّغ من محتواها عدا الزخارف ويوضع العنوان وشبكة البلوكات
      function blankPage(list, kind) {
        var m = blankTpl, c = clone(m), fr = m.frame ? at(c, m.frame) : c, tEl = m.title ? at(c, m.title) : null;
        [].slice.call(fr.children).forEach(function (ch) {
          if (tEl && ch.contains(tEl)) return;
          var cls = (ch.getAttribute('class') || '') + ' ' + (ch.id || '');
          if (/(^|[\s_-])(deco|bg|shape|logo|lg|brand|mir|foot|footer|pn|num|page-?num|bar|stripe|band|line|blob|circle|dots|pattern)([\s_-]|$)/i.test(cls) && !(ch.textContent || '').trim()) return;
          if (/^(IMG|SVG|svg)$/.test(ch.tagName) && !(ch.textContent || '').trim()) return;
          hide(ch);
        });
        var pageTitle = kind === 'kpi' ? L('المؤشرات الرئيسية', 'Key indicators') : titleOf(list);
        c.__role = kind; c.__w = list.map(function (x) { return x.title; });
        if (tEl) { setTitle(tEl, pageTitle, m.titleStyle); c.__t = tEl; } else {
          var h = doc.createElement('h2'); h.textContent = pageTitle; c.__t = h;
          var ts = blankTpl.titleStyle || {}; h.style.cssText = 'position:absolute;top:6%;inset-inline:6%;margin:0;font-size:' + (ts.size || '40px') + ';font-weight:' + (ts.weight || 700) + ';color:' + (ts.color || 'inherit');
          fr.appendChild(ours(h));
        }
        if (win.getComputedStyle(slides[m.index].querySelector(':scope > .frame') || slides[m.index]).position === 'static') fr.style.position = 'relative';
        var cols = kind === 'kpi' ? Math.min(4, list.length) : Math.min(2, list.length);
        var grid = doc.createElement('div'); grid.setAttribute('data-jeem-compose', 'grid');
        grid.style.cssText = 'position:absolute;top:' + Math.round(Math.max(24, (m.titleBottom || 0) * 100 + 5)) + '%;bottom:9%;inset-inline:6%;display:grid;gap:3%;grid-template-columns:repeat(' + cols + ',minmax(0,1fr));align-items:' + (kind === 'kpi' ? 'center' : 'stretch');
        list.forEach(function (it) {
          var cell = doc.createElement('div'); cell.style.cssText = 'min-width:0;min-height:0;display:flex;flex-direction:column;gap:8px';
          if (kind === 'kpi') {
            cell.style.textAlign = 'center';
            cell.innerHTML = '<div style="font-size:52px;font-weight:800;line-height:1.1"><span data-jeem-value="" data-fmt="compact"></span></div><div style="font-size:20px;opacity:.85"></div>';
            cell.querySelector('[data-jeem-value]').setAttribute('data-jeem-value', it.valueRef); cell.lastChild.textContent = it.title;
          } else {
            var cap = doc.createElement('div'); cap.style.cssText = 'font-size:20px;font-weight:700'; cap.textContent = it.title;
            var b = chartBlock(doc, it, null); b.style.cssText += ';flex:1;min-height:0';
            cell.appendChild(cap); cell.appendChild(b);
          }
          grid.appendChild(cell); placed++;
        });
        ours(grid); fr.appendChild(grid); return c;
      }
      // الغلاف
      var cover = clone(meta[0]);
      if (meta[0].title) setText(lock(at(cover, meta[0].title)), opts.title);
      if (meta[0].sub && opts.subtitle) setText(lock(at(cover, meta[0].sub)), opts.subtitle);
      cover.__role = 'cover'; out.push(cover);
      // المؤشرات
      if (kpiItems.length) {
        if (kpiTpls.length) {
          var t = kpiTpls[0], cap = Math.max(1, Math.min(t.kpis.length, 8)), per = Math.ceil(kpiItems.length / Math.ceil(kpiItems.length / cap));
          for (var k = 0; k < kpiItems.length && out.length < 40; k += per) {
            var chunk = kpiItems.slice(k, k + per), c = clone(t);
            t.kpis.forEach(function (ki, j) { if (j < chunk.length) { bindValue(c, ki, chunk[j]); placed++; } else dropKpi(c, ki); });
            if (t.title) { c.__t = at(c, t.title); setTitle(c.__t, L('المؤشرات الرئيسية', 'Key indicators'), t.titleStyle); }
            c.__role = 'kpi'; c.__w = chunk.map(function (x) { return x.title; });
            clearStray(c, t);
            out.push(c);
          }
          kpiCursor = 0;
        } else {
          notes.push(L('النموذج بلا شريحة مؤشرات — وُضعت المؤشرات على شريحة من تصميمه بلا أرقامه.', 'The template has no KPI slide — KPIs were placed on one of its slides.'));
          var per2 = Math.ceil(kpiItems.length / Math.ceil(kpiItems.length / 4));
          for (var k2 = 0; k2 < kpiItems.length && out.length < 40; k2 += per2) out.push(blankPage(kpiItems.slice(k2, k2 + per2), 'kpi'));
        }
      }
      // الرسوم والجداول بترتيب اللوحة
      var rr = 0, queue = others.slice();
      if (!chartTpls.length && queue.length) notes.push(L('النموذج بلا شريحة رسوم — وُضعت الرسوم على شرائح من تصميمه.', 'The template has no chart slide — charts were placed on its slides.'));
      while (queue.length && out.length < 40) {
        var first = queue[0];
        if (first.kind === 'table' && tableTpls.length) {
          var tt = tableTpls[0], tc = clone(tt), ti = tt.tables[0]; queue.shift();
          placeAt(tc, doc, { path: ti.path, box: ti.box, hostStatic: ti.hostStatic }, chartBlock(doc, first, null)); placed++;
          tt.tables.slice(1).forEach(function (x) { ghost(at(tc, x.path)); });
          if (tt.title) { tc.__t = at(tc, tt.title); setTitle(tc.__t, first.title, tt.titleStyle); }
          tc.__role = 'table'; tc.__w = [first.title];
          out.push(tc); continue;
        }
        if (!chartTpls.length) { out.push(blankPage(queue.splice(0, 2), 'chart')); continue; }
        // شريحة رسوم بعدد أماكن يساوي الباقي إن وُجدت، وإلا التالية بالدور
        var tpl = chartTpls.filter(function (m) { return m.charts.length === queue.length; })[0] || chartTpls[rr++ % chartTpls.length];
        var slots = tpl.charts.length, take = queue.splice(0, slots), cc = clone(tpl), labeled = 0;
        tpl.charts.forEach(function (ci, j) {
          if (j >= take.length) { ghost(ci.card ? at(cc, ci.card) : at(cc, ci.path)); (ci.over || []).forEach(function (p) { ghost(at(cc, p)); }); return; }
          var it = take[j], blk = chartBlock(doc, it, ci);
          if (ci.label) { var cl = at(cc, ci.label); setText(cl, it.title); lock(cl); labeled++; }
          else if (slots > 1) { var cfg = JSON.parse(blk.getAttribute('data-jeem-chart')); cfg.title = it.title; blk.setAttribute('data-jeem-chart', JSON.stringify(cfg)); }
          (ci.clear || []).concat(ci.over || []).forEach(function (p) { setText(at(cc, p), ''); });
          (ci.legends || []).forEach(function (p) { hide(at(cc, p)); });
          if (placeAt(cc, doc, ci, blk)) placed++;
          if (ci.card) (cc.__cards = cc.__cards || []).push(at(cc, ci.card));
        });
        // أرقام القالب الكبيرة على شريحة الرسوم: تُربط بمؤشرات اللوحة (بالدور) أو تُخفى — لا تبقى أرقام القالب الزائفة
        tpl.kpis.forEach(function (ki) { var x = nextKpi(); if (x) bindValue(cc, ki, x); else dropKpi(cc, ki); });
        if (tpl.title) { cc.__t = at(cc, tpl.title); setTitle(cc.__t, take.length === 1 && !labeled ? take[0].title : titleOf(take), tpl.titleStyle); }
        cc.__role = 'chart'; cc.__w = take.map(function (x) { return x.title; });
        clearStray(cc, tpl);
        out.push(cc);
      }
      if (queue.length) notes.push(L('بلغ العرض 40 شريحة — لم يُنقل ' + queue.length + ' عنصرًا.', 'The deck reached 40 slides — ' + queue.length + ' widgets were not moved.'));
      if (closing) { var cl2 = clone(closing); cl2.__role = 'closing'; out.push(cl2); }
      // الشرائح الأصلية تُستبدل بالمركّبة في مكانها، وحالة «الظاهرة» تُعاد كما عند التحميل: الأولى ظاهرة والباقي لا
      var parent = slides[0].parentNode, anchor = slides[0];
      out.forEach(function (c, j) {
        var src = c.__src, cls = loadCls[src].filter(function (x) { return activeCls.indexOf(x) < 0; });
        if (j === 0) cls = cls.concat(activeCls);
        c.setAttribute('class', cls.join(' '));
        var st = j === 0 ? loadStyle[0] : (src === 0 ? loadStyle[1] : loadStyle[src]);
        if (st == null) c.removeAttribute('style'); else c.setAttribute('style', st);
        parent.insertBefore(c, anchor);
      });
      var park = ours(doc.createElement('div')); park.setAttribute('data-jeem-parked', ''); park.hidden = true; park.style.display = 'none';
      slides.forEach(function (s) {
        s.classList.remove('slide'); s.removeAttribute('data-slide');
        [].forEach.call(s.querySelectorAll('.slide,[data-slide]'), function (x) { x.classList.remove('slide'); x.removeAttribute('data-slide'); });
        park.appendChild(s);
      });
      parent.appendChild(park);
      // المرحلة 3: نصوص القالب الباقية يكتبها opts.rewrite ثم يُفحص فيضها
      var texts = 0, fixed = 0;
      if (typeof opts.rewrite === 'function') {
        var r3 = await rewriteTexts(win, doc, out, activeCls, opts, L);
        texts = r3.texts; fixed = r3.fixed; r3.notes.forEach(function (x) { notes.push(x); });
      }
      try { emptyBoxes(win, out, activeCls); } catch (e) { /* فحص تجميلي: فشله لا يوقف التحويل */ }
      // تسلسل الصفحة بلا آثار المُركِّب وعُدّة المصغّرات وملاءمة الشرائح، وبلا ما أنشأته سكربتات القالب (تعيد إنشاءه عند التحميل)
      if (STATIC) [].slice.call(doc.body.querySelectorAll('*')).reverse().forEach(function (e) { if (!isStatic(e) && e.parentNode && !(e.closest && e.closest('[data-jeem-chart]'))) e.remove(); });
      var mk = doc.getElementById('jc-mark'); if (mk) mk.remove();
      var root = doc.documentElement.cloneNode(true);
      ['#jc-style', '#jeem-strip', '#jeem-strip-style', '#jeem-fit-css', '#jeem-blocks-css'].forEach(function (sel) { var x = root.querySelector(sel); if (x) x.remove(); });
      [].forEach.call(root.querySelectorAll('[data-jeem-fit]'), function (x) { x.removeAttribute('data-jeem-fit'); });
      [].forEach.call(root.querySelectorAll('[data-jeem-chart]'), function (x) { x.innerHTML = ''; });
      root.style.removeProperty('--jeem-strip-w'); root.style.removeProperty('--jeem-strip-h'); if (!root.getAttribute('style')) root.removeAttribute('style');
      var dt = doc.doctype ? '<!DOCTYPE ' + doc.doctype.name + '>\n' : '<!DOCTYPE html>\n';
      return { html: dt + root.outerHTML, placed: placed, slides: out.length, notes: notes, texts: texts, fixed: fixed };
    } finally { try { f.remove(); } catch (e) { /* */ } }
  }
  window.JEEM_COMPOSE = { compose: compose, inspect: inspect, numText: numText };
})();
