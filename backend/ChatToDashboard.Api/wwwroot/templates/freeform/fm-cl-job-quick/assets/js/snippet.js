/*!
 * job-application-form-06 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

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
    toggleText.textContent = open ? 'Hide quick apply' : 'Quick apply';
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
      if (!f) return 'Attach your CV.';
      if (!/\.(pdf|docx?)$/i.test(f.name)) return `${f.name} is not a PDF or Word file.`;
      if (f.size > MAX) return `${f.name} is larger than 8 MB.`;
      return '';
    }
    const val = el.value.trim();
    if (el.required && !val) return el.dataset.msg || 'This field is required.';
    if (el.type === 'email' && el.validity.typeMismatch) return 'Enter an email like name@example.com.';
    if (el.type === 'url') {
      let ok = false;
      try { const u = new URL(val); ok = /^https?:$/.test(u.protocol) && /\.[a-z]{2,}$/i.test(u.hostname) && u.pathname.length > 1; } catch (e) { ok = false; }
      if (!ok) return 'Use the full profile link, e.g. https://profiles.example.com/your-name';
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
    fileName.textContent = ok && f ? f.name : 'Attach CV';
    field.querySelector('.cl-jobapp06__file').classList.toggle('is-filled', !!(ok && f));
    if (ok && f) live.textContent = `CV attached: ${f.name}`;
  });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = fields.filter((f) => !check(f));
    if (bad.length) {
      live.textContent = `${bad.length} field${bad.length === 1 ? ' needs' : 's need'} fixing before you can apply.`;
      bad[0].querySelector('input').focus();
      return;
    }
    root.querySelector('[data-done-text]').textContent = `Sent as ${form.elements.name.value.trim()}. We will email ${form.elements.email.value.trim()} when Loomfield views it.`;
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });
})();

