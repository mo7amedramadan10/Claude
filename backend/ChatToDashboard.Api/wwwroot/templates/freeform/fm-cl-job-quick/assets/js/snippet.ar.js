/*!
 * job-application-form-06 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';
  const arN = (n, one, two, few, many) => n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`;

  const root = document.querySelector('.cl-jobapp06');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const panel = root.querySelector('[data-panel]');
  const toggle = root.querySelector('[data-toggle]');
  const toggleText = root.querySelector('[data-toggle-text]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !panel || !done) return;

  const MAX = 8 * 1024 * 1024;

  
  const setOpen = (open) => {
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    panel.hidden = !open;
    toggleText.textContent = open ? 'إخفاء التقديم السريع' : 'تقديم سريع';
  };
  toggle.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') !== 'true';
    setOpen(open);
    if (open) {
      const first = panel.querySelector('input:not([type="file"])');
      if (first && !form.hidden) first.focus();
    }
  });

  const messageFor = (el) => {
    if (el.type === 'file') {
      const f = el.files && el.files[0];
      if (!f) return 'أرفق سيرتك الذاتية.';
      if (!/\.(pdf|docx?)$/i.test(f.name)) return `الملف ${f.name} ليس بصيغة PDF أو Word.`;
      if (f.size > MAX) return `حجم ${f.name} أكبر من 8 MB.`;
      return '';
    }
    const val = el.value.trim();
    if (el.required && !val) return el.dataset.msg || 'هذا الحقل مطلوب.';
    if (el.type === 'email' && el.validity.typeMismatch) return 'أدخل بريدًا مثل name@example.com.';
    if (el.type === 'url') {
      let ok = false;
      try { const u = new URL(val); ok = /^https?:$/.test(u.protocol) && /\.[a-z]{2,}$/i.test(u.hostname) && u.pathname.length > 1; } catch (e) { ok = false; }
      if (!ok) return 'استخدم رابط الملف الشخصي كاملًا، مثل https://profiles.example.com/your-name';
    }
    return '';
  };

  const check = (field) => {
    const el = field.querySelector('input');
    const msg = messageFor(el);
    field.querySelector('[data-error]').textContent = msg;
    field.classList.toggle('is-error', !!msg);
    el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    return !msg;
  };

  const fields = Array.from(form.querySelectorAll('[data-field]'));
  fields.forEach((field) => {
    const el = field.querySelector('input');
    el.addEventListener('input', () => {
      field.dataset.dirty = '1';
      if (el.type !== 'file' && (field.dataset.touched || field.classList.contains('is-error'))) check(field);
    });
    el.addEventListener('blur', (e) => {
      if (el.type === 'file' || !field.dataset.dirty || (e.relatedTarget && e.relatedTarget.type === 'submit')) return;
      field.dataset.touched = '1';
      check(field);
    });
  });

  
  const file = form.querySelector('[data-file]');
  const fileName = form.querySelector('[data-file-name]');
  file.addEventListener('change', () => {
    const field = file.closest('[data-field]');
    const ok = check(field);
    const f = file.files && file.files[0];
    if (!ok) file.value = '';
    fileName.textContent = ok && f ? f.name : 'أرفق السيرة الذاتية';
    field.querySelector('.cl-jobapp06__file').classList.toggle('is-filled', !!(ok && f));
    if (ok && f) live.textContent = `أُرفقت السيرة الذاتية: ${f.name}`;
  });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = fields.filter((f) => !check(f));
    if (bad.length) {
      live.textContent = `${arN(bad.length, 'حقل واحد يحتاج', 'حقلان يحتاجان', 'حقول تحتاج', 'حقلًا يحتاج')} إلى تصحيح قبل التقديم.`;
      bad[0].querySelector('input').focus();
      return;
    }
    root.querySelector('[data-done-text]').textContent = `أُرسل باسم ${form.elements.name.value.trim()}. سنراسلك على ${form.elements.email.value.trim()} عندما تطّلع عليه Loomfield.`;
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });
})();

