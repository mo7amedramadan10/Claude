// عدّة «العرض المباشر» داخل الصفحة المنشورة (تُحقن مع content?follow=1): تعلن لصفحة المشاهدة الشريحة الحالية
// {jeemPresent:1,type:'state',i,n} وتنفّذ الانتقال الذي يطلبه المقدّم {type:'go',index}. الصفحة في إطار معزول فالتواصل
// بـ postMessage فقط، والأوامر تُقبل من الصفحة الأم وحدها. تكتشف الشرائح بقاعدة المنصة نفسها (صنف slide أو data-slide،
// غير متداخلة) وتنتقل بـ goToSlide إن عرّفتها الصفحة، وإلا بصنف التفعيل، وإلا بالتمرير.
(function () {
  if (window.__jeemPresent || window.parent === window) return;
  window.__jeemPresent = true;
  var ACTIVE = /^(on|active|current|is-active|show|visible|selected)$/;
  function slides() {
    var s = [].slice.call(document.querySelectorAll('section.slide, .slide, [data-slide]')).filter(function (x) {
      return !x.closest('#jeem-strip') && !x.closest('[data-jeem-motion-embed]') && !(x.parentElement && x.parentElement.closest('section.slide, .slide, [data-slide]'));
    });
    return s.length >= 2 ? s : [];
  }
  function activeClass(list) { for (var i = 0; i < list.length; i++) { var cl = list[i].classList; for (var j = 0; j < cl.length; j++) if (ACTIVE.test(cl[j])) return cl[j]; } return null; }
  function current(list) {
    var c = activeClass(list); if (c) for (var i = 0; i < list.length; i++) if (list[i].classList.contains(c)) return i;
    var best = 0, area = 0;
    list.forEach(function (s, k) { var r = s.getBoundingClientRect(); var v = Math.max(0, Math.min(r.bottom, innerHeight) - Math.max(r.top, 0)) * Math.max(0, Math.min(r.right, innerWidth) - Math.max(r.left, 0)); if (v > area) { area = v; best = k; } });
    return best;
  }
  function go(list, i) {
    i = Math.max(0, Math.min(list.length - 1, i));
    if (typeof window.goToSlide === 'function') { try { window.goToSlide(i); return; } catch (e) {} }
    var c = activeClass(list);
    if (c) { list.forEach(function (s, k) { s.classList.toggle(c, k === i); }); try { window.dispatchEvent(new CustomEvent('jeem:slide', { detail: { index: i } })); } catch (e) {} return; }
    window.scrollTo(0, list[i].getBoundingClientRect().top + window.scrollY);
  }
  var last = -1, lastN = -1;
  function report(force) {
    var list = slides(), n = list.length, i = n ? current(list) : 0;
    if (!force && i === last && n === lastN) return;
    last = i; lastN = n;
    try { window.parent.postMessage({ jeemPresent: 1, type: 'state', i: i, n: n }, '*'); } catch (e) {}
  }
  window.addEventListener('message', function (e) {
    var m = e.data; if (!m || m.jeemPresent !== 1 || e.source !== window.parent) return;
    if (m.type === 'go') { var list = slides(); if (list.length) go(list, +m.index || 0); setTimeout(function () { report(true); }, 80); }
    else if (m.type === 'ping') report(true);
  });
  var soon = 0;
  function later() { if (soon) return; soon = setTimeout(function () { soon = 0; report(false); }, 60); }
  window.addEventListener('jeem:slide', later); document.addEventListener('jeem:slide', later);
  window.addEventListener('scroll', later, { passive: true });
  document.addEventListener('keyup', later); document.addEventListener('click', later);
  setInterval(function () { report(false); }, 400);
  if (document.readyState === 'complete') report(true); else window.addEventListener('load', function () { setTimeout(function () { report(true); }, 150); });
})();
