/*
 * النوافذ المنبثقة في صفحات «التصاميم»: عنصر في الصفحة يحمل data-jeem-open="<المعرّف>" يفتح عند النقر نافذة منبثقة
 * <section data-jeem-popup id="<المعرّف>"> فوق الصفحة (الصفحة تبقى خلفها)، وتُغلق بـ ✕ أو Esc أو النقر خارجها.
 * محتوى النافذة جزء من الصفحة نفسها فيأخذ خطوطها وألوانها؛ والنافذة المبنية من شريحة (data-w/data-h) تُصغَّر لتلائم الشاشة
 * كما تُصغَّر الشرائح. في وضع التعديل (body.ff-edit-on) النقر على العنصر يحدده ولا يفتح شيئًا؛ المحرر يفتحها بـ JEEM_POPUP.open.
 */
(function () {
  if (window.JEEM_POPUP) return;
  var CSS = '[data-jeem-popup]{display:none}' +
    '#jeem-popup-backdrop{position:fixed;inset:0;z-index:2147483200;background:rgba(15,23,42,.55);display:flex;align-items:center;justify-content:center;padding:24px;box-sizing:border-box}' +
    '#jeem-popup-backdrop.jp-in{animation:jpFade .18s ease-out}' +
    '@keyframes jpFade{from{opacity:0}to{opacity:1}}@keyframes jpRise{from{opacity:0;transform:translateY(12px) scale(.98)}to{opacity:1;transform:none}}' +
    '.jp-card{position:relative;max-width:min(1100px,100%);max-height:100%;overflow:auto;border-radius:14px;box-shadow:0 24px 64px rgba(0,0,0,.35);background:#fff;box-sizing:border-box}' +
    '#jeem-popup-backdrop.jp-in .jp-card{animation:jpRise .22s ease-out}' +
    '.jp-card>[data-jeem-popup]{display:block!important}' +
    '.jp-card>[data-jeem-popup].jp-stage{position:absolute!important;left:0;top:0;margin:0!important;overflow:hidden;transform-origin:top left}' +
    '.jp-close{position:absolute;top:10px;inset-inline-end:10px;z-index:5;width:40px;height:40px;border-radius:50%;border:0;background:rgba(15,23,42,.72);color:#fff;font:600 20px/40px system-ui,sans-serif;cursor:pointer;display:flex;align-items:center;justify-content:center}' +
    '.jp-close:hover{background:rgba(15,23,42,.9)}.jp-close:focus-visible{outline:3px solid #2A78D6;outline-offset:2px}' +
    'body:not(.ff-edit-on) [data-jeem-open]{cursor:pointer}' +
    'body:not(.ff-edit-on) [data-jeem-open]:focus-visible{outline:3px solid #2A78D6;outline-offset:3px}' +
    'body:not(.ff-edit-on) [data-jeem-hotspot][data-jeem-open]:hover{box-shadow:0 0 0 2px rgba(42,120,214,.6);background-image:linear-gradient(rgba(42,120,214,.08),rgba(42,120,214,.08))!important}' +
    'body.ff-edit-on [data-jeem-open]{outline:2px dashed rgba(124,58,237,.55);outline-offset:3px}' +
    '@media (prefers-reduced-motion: reduce){#jeem-popup-backdrop.jp-in,#jeem-popup-backdrop.jp-in .jp-card{animation:none}}' +
    'body.jp-open #jeem-strip,body.jp-open #jm-controls{opacity:0!important;pointer-events:none!important}' +
    '@media print{#jeem-popup-backdrop{display:none!important}}';
  var cur = null; // { pop, back, card, home, next, trigger, ro }
  function lang() { return (document.documentElement.getAttribute('lang') || '').slice(0, 2) === 'en' ? 'en' : 'ar'; }
  function ensureCss() {
    if (document.getElementById('jeem-popup-css')) return;
    var s = document.createElement('style'); s.id = 'jeem-popup-css'; s.textContent = CSS; (document.head || document.documentElement).appendChild(s);
  }
  function editing() { return document.body && document.body.classList.contains('ff-edit-on'); }
  // النافذة المبنية من شريحة بإطار ثابت: تُصغَّر لتلائم الشاشة (عرضًا وارتفاعًا) كما تُصغَّر الشرائح
  function fit() {
    if (!cur) return; var p = cur.pop, w = +p.getAttribute('data-w') || 0, h = +p.getAttribute('data-h') || 0;
    if (!w || !h) return;
    var bw = Math.min(cur.back.clientWidth - 48, 1180), bh = cur.back.clientHeight - 48, k = Math.min(1, bw / w, bh / h); cur.card.style.maxWidth = 'none';
    p.style.width = w + 'px'; p.style.height = h + 'px'; p.style.transform = 'scale(' + k + ')';
    cur.card.style.width = Math.round(w * k) + 'px'; cur.card.style.height = Math.round(h * k) + 'px'; cur.card.style.overflow = 'hidden';
  }
  function focusables(root) {
    return [].filter.call(root.querySelectorAll('a[href],button:not([disabled]),input:not([disabled]),select,textarea,[tabindex]:not([tabindex="-1"]),[contenteditable="true"]'),
      function (e) { return e.offsetWidth + e.offsetHeight > 0; });
  }
  function onKey(e) {
    if (!cur) return;
    var tg = e.target, typingNow = tg && (tg.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(tg.tagName));
    if (e.key === 'Escape') { if (editing()) return; /* في وضع التعديل Esc ينهي كتابة النص ويلغي التحديد؛ النافذة تُغلق بزرها أو بالنقر خارجها */ e.preventDefault(); e.stopPropagation(); close(); return; }
    if (e.key === 'Tab') {
      var f = focusables(cur.card); if (!f.length) { e.preventDefault(); return; }
      var a = f[0], z = f[f.length - 1];
      if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
      else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
      return;
    }
    // مفاتيح التنقّل بين الشرائح لا تصل إلى الصفحة خلف النافذة (إلا داخل حقل أو نص يُكتب)
    var t = e.target, typing = t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName));
    if (!typing && /^(Arrow|PageUp|PageDown|Home|End| $|Enter$)/.test(e.key) && !(t && t.closest && t.closest('.jp-card button,.jp-card a'))) e.stopPropagation();
  }
  function open(id, opts) {
    opts = opts || {};
    var pop = typeof id === 'string' ? document.getElementById(id) : id;
    if (!pop || !pop.hasAttribute('data-jeem-popup')) return false;
    if (cur) close(true);
    ensureCss();
    var back = document.createElement('div'); back.id = 'jeem-popup-backdrop';
    if (!opts.instant && !matchMedia('(prefers-reduced-motion: reduce)').matches) back.className = 'jp-in';
    var card = document.createElement('div'); card.className = 'jp-card'; card.setAttribute('role', 'dialog'); card.setAttribute('aria-modal', 'true');
    var head = pop.querySelector('h1,h2,h3'); var lbl = pop.getAttribute('aria-label') || (head && head.textContent.trim()) || (lang() === 'en' ? 'Details' : 'تفاصيل');
    card.setAttribute('aria-label', lbl);
    var x = document.createElement('button'); x.type = 'button'; x.className = 'jp-close'; x.setAttribute('aria-label', lang() === 'en' ? 'Close' : 'إغلاق'); x.textContent = '✕';
    x.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); close(); });
    // خلفية النافذة: خلفية محتواها إن وُجدت (النافذة المبنية من شريحة تحملها)، وإلا أبيض البطاقة
    var home = pop.parentNode, next = pop.nextSibling;
    card.appendChild(x); card.appendChild(pop); back.appendChild(card); document.body.appendChild(back);
    back.addEventListener('pointerdown', function (e) { if (e.target === back) { e.preventDefault(); close(); } });
    document.body.classList.add('jp-open');
    cur = { pop: pop, back: back, card: card, home: home, next: next, trigger: opts.trigger || (document.activeElement !== document.body ? document.activeElement : null) };
    if (pop.hasAttribute('data-w') && pop.hasAttribute('data-h')) pop.classList.add('jp-stage');
    fit();
    if (window.ResizeObserver) { cur.ro = new ResizeObserver(fit); cur.ro.observe(back); }
    document.addEventListener('keydown', onKey, true);
    if (!editing()) x.focus({ preventScroll: true });
    // الرسوم داخل النافذة كانت مخفية: راسم البلوكات يعيد رسمها حين تظهر
    setTimeout(function () { try { window.dispatchEvent(new Event('resize')); document.dispatchEvent(new CustomEvent('jeem:popup', { detail: { id: pop.id, open: true } })); } catch (e1) { /* بلا حدث */ } }, 30);
    return true;
  }
  function close(silent) {
    if (!cur) return; var c = cur; cur = null;
    if (c.ro) c.ro.disconnect(); document.body.classList.remove('jp-open');
    document.removeEventListener('keydown', onKey, true);
    c.pop.classList.remove('jp-stage'); c.pop.style.removeProperty('transform'); c.pop.style.removeProperty('width'); c.pop.style.removeProperty('height');
    if (c.home) c.home.insertBefore(c.pop, c.next && c.next.parentNode === c.home ? c.next : null); else document.body.appendChild(c.pop);
    if (c.back.parentNode) c.back.parentNode.removeChild(c.back);
    if (!silent && c.trigger && c.trigger.focus && document.contains(c.trigger)) c.trigger.focus({ preventScroll: true });
    try { document.dispatchEvent(new CustomEvent('jeem:popup', { detail: { id: c.pop.id, open: false } })); } catch (e1) { /* بلا حدث */ }
  }
  function triggerOf(t) { var tr = t && t.closest ? t.closest('[data-jeem-open]') : null; return tr && !tr.closest('#jeem-strip') ? tr : null; } // نسخ شريط المصغّرات ليست أزرارًا
  document.addEventListener('click', function (e) {
    if (editing()) return; var tr = triggerOf(e.target); if (!tr) return;
    if (tr.closest('.jp-card') && tr.getAttribute('data-jeem-open') === (cur && cur.pop.id)) return;
    if (open(tr.getAttribute('data-jeem-open'), { trigger: tr })) { e.preventDefault(); e.stopPropagation(); }
  }, true);
  document.addEventListener('keydown', function (e) {
    if (editing() || cur || (e.key !== 'Enter' && e.key !== ' ')) return; var tr = triggerOf(e.target); if (!tr || tr !== e.target) return;
    if (/^(BUTTON|A|INPUT|SELECT|TEXTAREA)$/.test(tr.tagName)) return; // تعمل بالنقر أصلًا
    e.preventDefault(); open(tr.getAttribute('data-jeem-open'), { trigger: tr });
  }, true);
  // العنصر المرتبط يصل إليه لوحة المفاتيح ويُقرأ كزر (سمات وقت التشغيل لا تُحفظ مع الصفحة: data-jp-rt)
  function a11y() {
    if (editing()) return;
    [].forEach.call(document.querySelectorAll('[data-jeem-open]'), function (tr) {
      if (tr.closest('#jeem-strip') || tr.hasAttribute('data-jp-rt') || /^(BUTTON|A|INPUT|SELECT|TEXTAREA)$/.test(tr.tagName)) return;
      tr.setAttribute('data-jp-rt', ''); if (!tr.hasAttribute('tabindex')) { tr.setAttribute('tabindex', '0'); tr.setAttribute('data-jp-tab', ''); }
      if (!tr.hasAttribute('role')) { tr.setAttribute('role', 'button'); tr.setAttribute('data-jp-role', ''); }
      tr.setAttribute('aria-haspopup', 'dialog');
    });
  }
  function boot() { ensureCss(); a11y(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
  window.JEEM_POPUP = { open: open, close: close, current: function () { return cur ? cur.pop.id : null; }, refresh: a11y, fit: fit };
})();
