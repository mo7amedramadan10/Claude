/*!
 * job-application-form-02 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-jobapp02');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !done) return;

  const MAX = 5 * 1024 * 1024;

  const messageFor = (el) => {
    if (el.type === 'file') {
      const f = el.files && el.files[0];
      if (!f) return 'Attach your CV as a PDF.';
      if (!/\.pdf$/i.test(f.name)) return `${f.name} is not a PDF.`;
      if (f.size > MAX) return `${f.name} is over 5 MB. Try exporting a smaller PDF.`;
      return '';
    }
    const val = el.value.trim();
    if (el.required && !val) return el.dataset.msg || 'This field is required.';
    if (el.type === 'email' && el.validity.typeMismatch) return 'Enter an email like name@example.com.';
    
    const full = el.type === 'url' && val && !/^[a-z]+:\/\//i.test(val) ? `https://${val}` : val;
    if (el.type === 'url' && val && !/^https?:\/\/[^\s.]+\.[^\s]{2,}$/i.test(full)) return 'Enter a full link that starts with https://';
    return '';
  };

  const check = (field) => {
    const el = field.querySelector('input, textarea');
    const msg = messageFor(el);
    const out = field.querySelector('[data-error]');
    if (out) out.textContent = msg;
    field.classList.toggle('is-error', !!msg);
    if (out) el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    return !msg;
  };

  const fields = Array.from(form.querySelectorAll('[data-field]')).filter((f) => f.querySelector('[data-error]'));
  fields.forEach((field) => {
    const el = field.querySelector('input');
    el.addEventListener('blur', (e) => {
      if (e.relatedTarget && e.relatedTarget.type === 'submit') return;
      if (el.type === 'file') return;
      field.dataset.touched = '1';
      check(field);
    });
    el.addEventListener('input', () => { if (field.dataset.touched) check(field); });
    el.addEventListener('change', () => { if (el.type === 'file') check(field); });
  });

  
  const url = form.querySelector('input[type="url"]');
  url.addEventListener('focusout', () => {
    const v = url.value.trim();
    if (v && !/^[a-z]+:\/\//i.test(v)) {
      url.value = `https://${v}`;
      check(url.closest('[data-field]'));
    }
  });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = fields.filter((f) => !check(f));
    if (bad.length) {
      live.textContent = `${bad.length} field${bad.length === 1 ? ' needs' : 's need'} attention before you can send.`;
      bad[0].querySelector('input').focus();
      return;
    }
    root.querySelector('[data-done-name]').textContent = form.elements.name.value.trim().split(/\s+/)[0];
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });
})();

