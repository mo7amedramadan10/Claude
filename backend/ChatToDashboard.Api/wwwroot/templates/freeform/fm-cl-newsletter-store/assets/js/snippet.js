/*!
 * newsletter-form-04 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const dialog = document.querySelector('.cl-newsletter04');
  if (!dialog || typeof dialog.showModal !== 'function') return;

  const STORAGE_KEY = 'cl-newsletter04-dismissed';
  const form = dialog.querySelector('[data-form]');
  const panel = dialog.querySelector('[data-panel]');
  const input = dialog.querySelector('input[type="email"]');
  const errorEl = dialog.querySelector('[data-error]');
  const success = dialog.querySelector('[data-success]');
  const submit = dialog.querySelector('[data-submit]');
  const dont = dialog.querySelector('[data-dont]');
  const live = dialog.querySelector('[data-live]');
  if (!form || !input || !errorEl || !success || !submit) return;

  let opener = null;
  let touched = false;

  const announce = (msg) => {
    if (!live) return;
    live.textContent = '';
    window.setTimeout(() => { live.textContent = msg; }, 50);
  };

  const storage = {
    get() {
      try { return window.localStorage.getItem(STORAGE_KEY) === '1'; } catch (e) { return false; }
    },
    set(on) {
      try {
        if (on) window.localStorage.setItem(STORAGE_KEY, '1');
        else window.localStorage.removeItem(STORAGE_KEY);
      } catch (e) {  }
    },
  };

  const validate = () => {
    input.value = input.value.trim();
    let msg = '';
    if (input.validity.valueMissing) msg = 'Enter your email to get the code.';
    else if (input.validity.typeMismatch) msg = 'That email doesn’t look right. Try name@example.com.';
    errorEl.textContent = msg;
    errorEl.hidden = !msg;
    if (msg) input.setAttribute('aria-invalid', 'true');
    else input.removeAttribute('aria-invalid');
    return !msg;
  };

  function open(trigger) {
    if (dialog.open) return;
    opener = trigger || null;
    if (dont) dont.checked = storage.get();
    dialog.showModal();
    
    (success.hidden ? input : success).focus();
  }

  function initOpeners() {
    document.querySelectorAll('[data-open]').forEach((btn) => {
      btn.addEventListener('click', () => open(btn));
    });
  }

  function initAutoOpen() {
    
    
    const delay = Number(dialog.dataset.delay) || 20000;
    if (storage.get()) return;
    window.setTimeout(() => {
      if (!storage.get() && !dialog.open) open(null);
    }, delay);
  }

  function initClose() {
    dialog.querySelectorAll('[data-close]').forEach((btn) => {
      btn.addEventListener('click', () => dialog.close());
    });
    
    dialog.addEventListener('click', (event) => {
      if (event.target !== dialog) return;
      const r = dialog.getBoundingClientRect();
      const inside = event.clientX >= r.left && event.clientX <= r.right && event.clientY >= r.top && event.clientY <= r.bottom;
      if (!inside) dialog.close();
    });
    dialog.addEventListener('close', () => {
      if (dont && dont.checked) storage.set(true);
      const target = opener && document.contains(opener) ? opener : document.querySelector('[data-return]');
      if (target) target.focus();
      opener = null;
    });
  }

  function initDontShow() {
    if (!dont) return;
    dont.addEventListener('change', () => {
      storage.set(dont.checked);
      announce(dont.checked ? 'This offer won’t open by itself again.' : 'This offer may open again on your next visit.');
    });
  }

  function initForm() {
    input.addEventListener('blur', () => {
      if (input.value.trim()) touched = true;
      if (touched) validate();
    });
    input.addEventListener('input', () => {
      if (touched && input.hasAttribute('aria-invalid')) validate();
    });
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      touched = true;
      if (!validate()) {
        announce(errorEl.textContent);
        input.focus();
        return;
      }
      submit.disabled = true;
      submit.setAttribute('aria-busy', 'true');
      submit.textContent = 'Unlocking…';
      window.setTimeout(() => {
        submit.disabled = false;
        submit.removeAttribute('aria-busy');
        submit.textContent = 'Unlock my 15% off';
        dialog.querySelector('[data-echo]').textContent = input.value;
        if (panel) panel.hidden = true;
        success.hidden = false;
        success.focus();
        storage.set(true);
        if (dont) dont.checked = true;
        announce(`Subscribed ${input.value}. Your code is MOSS15.`);
      }, 400);
    });
  }

  initOpeners();
  initClose();
  initDontShow();
  initForm();
  initAutoOpen();
})();

