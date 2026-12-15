/*!
 * job-application-form-01 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-jobapp01');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !done) return;

  const MAX_MB = 5;
  const EXT = /\.(pdf|docx?)$/i;

  const nameOf = (field) => {
    const label = field.querySelector('label');
    return label ? label.textContent.replace('*', '').replace(/Optional/, '').trim() : 'This field';
  };

  
  const messageFor = (el) => {
    if (el.type === 'file') {
      const file = el.files && el.files[0];
      if (!file) return 'Please attach your CV.';
      if (!EXT.test(file.name)) return `${file.name} is not a PDF, DOC or DOCX file.`;
      if (file.size > MAX_MB * 1024 * 1024) return `${file.name} is ${(file.size / 1048576).toFixed(1)} MB. The limit is ${MAX_MB} MB.`;
      return '';
    }
    if (el.type === 'checkbox') return el.checked ? '' : 'Please confirm you agree before submitting.';
    const v = el.validity;
    const len = el.value.trim().length;
    if (el.required && !len) return el.dataset.msg || 'This field is required.';
    if (v.typeMismatch) return 'Enter an email address like name@example.com.';
    if (v.patternMismatch) return 'Use digits, spaces and + only, like 07700 900123.';
    if (el.minLength > 0 && len < el.minLength) return `Write at least ${el.minLength} characters (${el.minLength - len} to go).`;
    return '';
  };

  const check = (field) => {
    const el = field.querySelector('input, textarea');
    const msg = messageFor(el);
    field.querySelector('[data-error]').textContent = msg;
    field.classList.toggle('is-error', !!msg);
    el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    return !msg;
  };

  const fields = Array.from(form.querySelectorAll('[data-field]'));
  fields.forEach((field) => {
    field.addEventListener('focusout', (e) => {
      if (field.contains(e.relatedTarget) || (e.relatedTarget && e.relatedTarget.type === 'submit')) return;
      if (field.hasAttribute('data-file-field')) return;
      field.dataset.touched = '1';
      check(field);
    });
    field.addEventListener('input', () => { if (field.dataset.touched || field.classList.contains('is-error')) check(field); });
    field.addEventListener('change', () => { if (field.querySelector('[type="checkbox"]')) check(field); });
  });

  
  const initFile = () => {
    const input = form.querySelector('[data-file]');
    const field = input.closest('[data-field]');
    const box = field.querySelector('[data-file-box]');
    const status = field.querySelector('[data-file-status]');
    const remove = field.querySelector('[data-file-remove]');
    const btn = box.querySelector('.cl-jobapp01__file-btn');
    const hint = status.textContent;

    const show = () => {
      const ok = check(field);
      const file = input.files && input.files[0];
      if (ok && file) {
        status.textContent = `${file.name} · ${Math.max(1, Math.round(file.size / 1024))} KB`;
        box.classList.add('is-filled');
        btn.textContent = 'Replace';
        remove.hidden = false;
        live.textContent = `CV attached: ${file.name}`;
      } else {
        if (!ok) input.value = '';
        status.textContent = hint;
        box.classList.remove('is-filled');
        btn.textContent = 'Choose file';
        remove.hidden = true;
      }
    };
    input.addEventListener('change', show);
    remove.addEventListener('click', () => {
      input.value = '';
      status.textContent = hint;
      box.classList.remove('is-filled');
      btn.textContent = 'Choose file';
      remove.hidden = true;
      live.textContent = 'CV removed.';
      input.focus();
    });
  };

  const initCounter = () => {
    const area = form.querySelector('textarea[maxlength]');
    const count = form.querySelector('[data-count]');
    if (!area || !count) return;
    const max = area.maxLength.toLocaleString('en-GB');
    const update = () => { count.textContent = `${area.value.length.toLocaleString('en-GB')} / ${max}`; };
    area.addEventListener('input', update);
    update();
  };

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = fields.filter((f) => !check(f));
    live.textContent = '';
    if (bad.length) {
      const p = document.createElement('p');
      p.textContent = `Please fix ${bad.length} field${bad.length === 1 ? '' : 's'}: ${bad.map(nameOf).join(', ')}.`;
      live.append(p);
      bad[0].querySelector('input, textarea').focus();
      return;
    }
    const first = form.elements.first.value.trim();
    root.querySelector('[data-done-text]').textContent =
      `Thanks, ${first}. We have your CV and cover letter, and will confirm by email to ${form.elements.email.value.trim()}. We reply to every applicant within 10 working days.`;
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  initFile();
  initCounter();
})();

