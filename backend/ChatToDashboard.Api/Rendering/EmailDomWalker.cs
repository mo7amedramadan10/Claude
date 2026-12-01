namespace ChatToDashboard.Api.Rendering;

/// <summary>قارئ الصفحة لنسخة البريد النصية: سكربت يعمل داخل متصفح التصوير، يمشي على عناصر الصفحة الظاهرة ويعيد **شجرة
/// بيانات** (لا HTML): فقرات وعناوين وقوائم وجداول وصناديق وصفوف متجاورة بأنماطها المحسوبة، وكل ما لا يصلح نصًّا في البريد
/// (SVG، رسوم البيانات، الصور، الخلفيات المصوّرة، العناصر المدوَّرة) يُسجَّل «لقطة» بمستطيلها لتُصوَّر. الخادم هو من يبني
/// HTML من الشجرة (<see cref="Email.EmailRichRenderer"/>) بتهريب وقوائم سماح — فلا يثق بأي نص تكتبه الصفحة.</summary>
public static class EmailDomWalker
{
    public const string Script = @"() => {
  var shots = [], count = 0, textLen = 0, LIMIT = 5000, MAXSHOTS = 40;
  var SKIP = /^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE|LINK|META|HEAD|TITLE|BUTTON|INPUT|SELECT|TEXTAREA|NAV|DIALOG|AUDIO|OBJECT|EMBED)$/;
  var SHOT = /^(svg|IMG|CANVAS|VIDEO|IFRAME|PICTURE|MATH)$/;
  function hex(v) {
    var m = /rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)(?:\s*[,\/]\s*([\d.]+%?))?\s*\)/.exec(v || ''); if (!m) return null;
    var a = m[4] == null ? 1 : (/%$/.test(m[4]) ? parseFloat(m[4]) / 100 : parseFloat(m[4])); if (a < 0.06) return null;
    function ch(x) { var n = Math.round(parseFloat(x) * a + 255 * (1 - a)); n = Math.max(0, Math.min(255, n)); return (n < 16 ? '0' : '') + n.toString(16); }
    return '#' + ch(m[1]) + ch(m[2]) + ch(m[3]);
  }
  function px(v) { var n = parseFloat(v); return isFinite(n) ? Math.round(n * 10) / 10 : 0; }
  function visible(el, cs) { return cs.display !== 'none' && cs.visibility !== 'hidden' && parseFloat(cs.opacity) > 0.05 && el.getClientRects().length > 0; }
  function align(cs) { var t = cs.textAlign, rtl = cs.direction === 'rtl'; if (t === 'center' || t === 'left' || t === 'right') return t; if (t === 'end') return rtl ? 'left' : 'right'; return rtl ? 'right' : 'left'; }
  function bgOf(cs) { var c = hex(cs.backgroundColor); if (c) return c; var g = cs.backgroundImage || ''; if (g.indexOf('gradient') >= 0) { var m = /rgba?\([^)]*\)/.exec(g); if (m) return hex(m[0]); } return null; }
  function textStyle(cs) {
    var fs = px(cs.fontSize), lh = parseFloat(cs.lineHeight);
    var s = { c: hex(cs.color), fs: fs, fw: parseInt(cs.fontWeight, 10) >= 600 ? 700 : 400, ta: align(cs), ff: (cs.fontFamily || '').split(',')[0].replace(/[\x22']/g, '').trim() };
    if (cs.fontStyle === 'italic') s.it = 1;
    if ((cs.textDecorationLine || '').indexOf('underline') >= 0) s.u = 1;
    if (isFinite(lh) && fs > 0) s.lh = Math.round(lh / fs * 100) / 100;
    return s;
  }
  function boxStyle(cs, s) {
    var bg = bgOf(cs); if (bg) s.bg = bg;
    var pd = [px(cs.paddingTop), px(cs.paddingRight), px(cs.paddingBottom), px(cs.paddingLeft)]; if (pd[0] || pd[1] || pd[2] || pd[3]) s.pd = pd;
    var sides = ['Top', 'Right', 'Bottom', 'Left'], bd = [], any = false;
    sides.forEach(function (k) { var w = cs['border' + k + 'Style'] === 'none' ? 0 : px(cs['border' + k + 'Width']), c = w ? hex(cs['border' + k + 'Color']) : null; if (w && c) any = true; bd.push(w && c ? [w, c] : null); });
    if (any) s.bd = bd;
    var r = px(cs.borderTopLeftRadius); if (r) s.rad = r;
    return s;
  }
  function style(cs) { return boxStyle(cs, textStyle(cs)); }
  function shot(el, inline) {
    if (shots.length >= MAXSHOTS) return null;
    var r = el.getBoundingClientRect(); if (r.width < 6 || r.height < 6) return null;
    var h = Math.min(r.height, 2400);
    shots.push([r.left + window.scrollX, r.top + window.scrollY, r.width, h]);
    var n = { t: 'img', shot: shots.length - 1, w: Math.round(r.width), h: Math.round(h), alt: (el.getAttribute('alt') || el.getAttribute('aria-label') || el.getAttribute('title') || '').slice(0, 200) };
    if (inline) n.inl = 1; return n;
  }
  function rotated(cs) { var m = /matrix\(([^)]+)\)/.exec(cs.transform || ''); if (!m) return false; var p = m[1].split(',').map(parseFloat); return Math.abs(p[1]) > 0.02 || Math.abs(p[2]) > 0.02; }
  function isShot(el, cs) {
    if (SHOT.test(el.tagName)) return true;
    if (el.hasAttribute('data-jeem-chart') || el.hasAttribute('data-jeem-motion-embed') || el.hasAttribute('data-jeem-motion')) return true;
    if ((cs.backgroundImage || '').indexOf('url(') >= 0) return true;
    if (rotated(cs) || (cs.clipPath && cs.clipPath !== 'none') || (cs.writingMode && cs.writingMode.indexOf('vertical') >= 0)) return true;
    // عنصر صغير فيه أبناء موضوعون فوقه (زخرفة أو شارة مركّبة): يُصوَّر كله. الحاويات الكبيرة تُكمل نصًّا وتُهمل الزخرفة.
    var r = el.getBoundingClientRect();
    if (r.height <= 420 && (el.innerText || '').length < 260) for (var i = 0; i < el.children.length; i++) {
      var k = el.children[i], ks = getComputedStyle(k); if ((ks.position === 'absolute') && visible(k, ks)) { var kr = k.getBoundingClientRect(); if (kr.width > 14 && kr.height > 14) return true; }
    }
    return false;
  }
  function inlineOnly(el) {
    for (var i = 0; i < el.children.length; i++) {
      var k = el.children[i]; if (k.tagName === 'BR' || k.tagName === 'INPUT') continue; var ks = getComputedStyle(k);
      if (ks.display === 'none') continue;
      if (SHOT.test(k.tagName)) { if (ks.display.indexOf('inline') !== 0) return false; continue; }
      if (ks.display.indexOf('inline') !== 0 && ks.display !== 'contents') return false;
      if (ks.display !== 'inline' && ks.display !== 'contents' && (k.getBoundingClientRect().height > 60 || bgOf(ks) && k.children.length)) return false;
      if (!inlineOnly(k)) return false;
    }
    return true;
  }
  function runs(el, base) {
    var out = [];
    for (var i = 0; i < el.childNodes.length; i++) {
      var n = el.childNodes[i];
      if (n.nodeType === 3) { var v = n.nodeValue.replace(/\s+/g, ' '); if (v) { out.push({ x: v }); textLen += v.length; } continue; }
      if (n.nodeType !== 1) continue;
      if (n.tagName === 'BR') { out.push({ br: 1 }); continue; }
      if (n.tagName === 'INPUT' && (n.type === 'checkbox' || n.type === 'radio')) { out.push({ x: n.checked ? '\u2611 ' : '\u2610 ' }); continue; }
      if (n.tagName === 'IMG' && n.complete && !n.naturalWidth) continue;
      var cs = getComputedStyle(n); if (SKIP.test(n.tagName) || !visible(n, cs)) continue;
      if (isShot(n, cs)) { var im = shot(n, true); if (im) out.push(im); continue; }
      var kids = runs(n, cs); if (!kids.length) continue;
      var r = { k: kids }, ts = textStyle(cs), bs = textStyle(base);
      if (ts.c && ts.c !== bs.c) r.c = ts.c; if (ts.fw !== bs.fw) r.fw = ts.fw; if (ts.it !== bs.it) r.it = ts.it || 0; if (ts.u && !bs.u) r.u = 1; if (ts.fs && Math.abs(ts.fs - bs.fs) > 0.6) r.fs = ts.fs;
      var bg = cs.display !== 'inline' || n.tagName === 'MARK' || n.tagName === 'SPAN' ? hex(cs.backgroundColor) : null; if (bg) r.bg = bg;
      if (n.tagName === 'A') { var h = n.href || ''; if (/^(https?:|mailto:)/i.test(h)) r.href = h.slice(0, 600); }
      out.push(r);
    }
    return out;
  }
  function hasContent(rs) { return rs.some(function (r) { return r.img || r.t === 'img' || (r.x && r.x.trim()) || (r.k && hasContent(r.k)); }); }
  function table(el, cs) {
    var rows = [], list = el.rows || [];
    for (var i = 0; i < list.length && i < 250; i++) {
      var tr = list[i], cells = [];
      for (var j = 0; j < tr.cells.length && j < 30; j++) {
        var td = tr.cells[j], ts = getComputedStyle(td); if (ts.display === 'none') continue;
        var rs = inlineOnly(td) ? runs(td, ts) : [{ x: (td.innerText || '').replace(/\s+/g, ' ').trim() }];
        var c = { s: style(ts), r: rs }; if (td.tagName === 'TH') c.th = 1; if (td.colSpan > 1) c.cs = td.colSpan; if (td.rowSpan > 1) c.rs = td.rowSpan;
        cells.push(c);
      }
      if (cells.length) rows.push(cells);
    }
    return rows.length ? { t: 'table', rows: rows, s: boxStyle(cs, {}) } : null;
  }
  function node(el) {
    if (++count > LIMIT) return null;
    var cs = getComputedStyle(el), tag = el.tagName;
    if (SKIP.test(tag) || el.id === 'jeem-strip' || !visible(el, cs)) return null;
    if (tag === 'LABEL' && el.querySelector('select,textarea,input:not([type=checkbox]):not([type=radio])')) return null; // حقول النماذج لا تعمل في البريد
    if (tag === 'IMG' && el.complete && !el.naturalWidth) return null;
    if (cs.position === 'fixed') return null;
    var out;
    if (isShot(el, cs)) out = shot(el);
    else if (tag === 'TABLE') out = table(el, cs);
    else if (tag === 'HR') out = { t: 'hr', c: hex(cs.borderTopColor) || hex(cs.backgroundColor) || '#d9dfe6' };
    else if (tag === 'UL' || tag === 'OL') {
      var items = []; for (var i = 0; i < el.children.length; i++) { var li = node(el.children[i]); if (li) items.push(li); }
      out = items.length ? { t: 'list', ord: tag === 'OL' && cs.listStyleType !== 'none' ? 1 : 0, plain: cs.listStyleType === 'none' ? 1 : 0, s: style(cs), k: items } : null;
    }
    else if (inlineOnly(el)) {
      var rs = runs(el, cs), st = style(cs);
      if (!hasContent(rs)) { var rr = el.getBoundingClientRect(); out = st.bg && rr.height >= 2 && rr.height <= 24 && rr.width > 24 ? { t: 'bar', bg: st.bg, h: Math.round(rr.height), wp: 0 } : null; if (out) out.pw = Math.round(rr.width); }
      else { out = { t: 'p', s: st, r: rs }; var hm = /^H([1-6])$/.exec(tag); if (hm) out.h = +hm[1]; if (tag === 'BLOCKQUOTE') out.q = 1; }
    }
    else {
      var kids = [];
      for (var c = 0; c < el.childNodes.length; c++) {
        var n = el.childNodes[c], k = null, r = null;
        if (n.nodeType === 3) { var v = n.nodeValue.replace(/\s+/g, ' '); if (!v.trim()) continue; textLen += v.length; var rg = document.createRange(); rg.selectNode(n); r = rg.getBoundingClientRect(); k = { t: 'p', s: textStyle(cs), r: [{ x: v }] }; }
        else if (n.nodeType === 1) { var ns = getComputedStyle(n); if (ns.position === 'absolute' || ns.position === 'fixed') continue; k = node(n); if (k) r = n.getBoundingClientRect(); }
        if (k && r) { k._r = r; kids.push(k); }
      }
      var st2 = style(cs);
      if (!kids.length) out = null;
      else {
        // أبناء متجاورون أفقيًّا (flex/grid/inline-block) يصيرون صفًّا من خلايا بنسب عرضهم
        var groups = [], cur = null;
        kids.forEach(function (k) {
          var r = k._r;
          if (cur && r.top < cur.bottom - Math.min(8, r.height / 2) && Math.abs(r.left - cur.lastLeft) > 4) { cur.items.push(k); cur.bottom = Math.max(cur.bottom, r.bottom); cur.top = Math.min(cur.top, r.top); cur.lastLeft = r.left; }
          else { cur = { items: [k], top: r.top, bottom: r.bottom, lastLeft: r.left }; groups.push(cur); }
        });
        var er = el.getBoundingClientRect(), inner = Math.max(1, er.width - px(cs.paddingLeft) - px(cs.paddingRight)), prev = null, flow = [];
        groups.forEach(function (g) {
          var mt = prev == null ? 0 : Math.max(0, Math.min(36, Math.round(g.top - prev))), item;
          if (g.items.length === 1) item = g.items[0];
          else {
            var sorted = g.items.slice().sort(function (a, b) { return cs.direction === 'rtl' ? b._r.right - a._r.right : a._r.left - b._r.left; });
            var gap = 0; if (sorted.length > 1) { var a0 = sorted[0]._r, a1 = sorted[1]._r; gap = Math.max(0, Math.min(28, Math.round(cs.direction === 'rtl' ? a0.left - a1.right : a1.left - a0.right))); }
            item = { t: 'row', gap: gap, cells: sorted.map(function (k) { return { w: Math.round(k._r.width / inner * 1000) / 10, n: k }; }) };
          }
          item.mt = mt; flow.push(item); prev = g.bottom;
        });
        kids.forEach(function (k) { delete k._r; });
        out = { t: 'box', s: st2, k: flow };
      }
    }
    if (out && tag === 'LI') out.li = 1;
    return out;
  }
  var root = document.body, tree = null, err = null;
  try { tree = node(root); } catch (e) { err = String(e && e.message || e); }
  var rb = hex(getComputedStyle(document.documentElement).backgroundColor);
  return JSON.stringify({ tree: tree, shots: shots, textLen: textLen, dir: getComputedStyle(root).direction === 'rtl' ? 'rtl' : 'ltr', rootBg: rb, error: err, truncated: count > LIMIT || shots.length >= MAXSHOTS });
}";
}
