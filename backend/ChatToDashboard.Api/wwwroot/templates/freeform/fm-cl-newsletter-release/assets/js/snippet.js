/*!
 * newsletter-form-02 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-newsletter02');
  if (!root) return;

  const form = root.querySelector('[data-form]');
  const input = form && form.querySelector('input[type="email"]');
  const errorEl = root.querySelector('[data-error]');
  const success = root.querySelector('[data-success]');
  const submit = root.querySelector('[data-submit]');
  const live = root.querySelector('[data-live]');
  if (!form || !input || !errorEl || !success || !submit) return;

  let touched = false;

  const announce = (msg) => {
    if (!live) return;
    live.textContent = '';
    window.setTimeout(() => { live.textContent = msg; }, 50);
  };

  const check = () => {
    input.value = input.value.trim();
    let msg = '';
    if (input.validity.valueMissing) msg = 'Please enter your email address.';
    else if (input.validity.typeMismatch) msg = 'Please enter a valid email, like dev@yourcompany.io.';
    errorEl.textContent = msg;
    errorEl.hidden = !msg;
    if (msg) input.setAttribute('aria-invalid', 'true');
    else input.removeAttribute('aria-invalid');
    return !msg;
  };

  function initYear() {
    const year = root.querySelector('[data-year]');
    if (year) year.textContent = String(new Date().getFullYear());
  }

  function initValidation() {
    input.addEventListener('blur', () => {
      if (input.value.trim()) touched = true;
      if (touched) check();
    });
    input.addEventListener('input', () => {
      if (touched && input.hasAttribute('aria-invalid')) check();
    });
  }

  function initSubmit() {
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      touched = true;
      if (!check()) {
        announce(errorEl.textContent);
        input.focus();
        return;
      }
      submit.disabled = true;
      submit.setAttribute('aria-busy', 'true');
      submit.textContent = 'Subscribing…';
      window.setTimeout(() => {
        submit.disabled = false;
        submit.removeAttribute('aria-busy');
        submit.textContent = 'Subscribe';
        root.querySelector('[data-echo]').textContent = input.value;
        form.hidden = true;
        success.hidden = false;
        success.focus();
        announce(`Subscribed ${input.value} to The Quarry Dispatch.`);
      }, 400);
    });
  }

  function initReset() {
    const again = root.querySelector('[data-again]');
    if (!again) return;
    again.addEventListener('click', () => {
      form.reset();
      touched = false;
      input.removeAttribute('aria-invalid');
      errorEl.textContent = '';
      errorEl.hidden = true;
      success.hidden = true;
      form.hidden = false;
      input.focus();
    });
  }

  initYear();
  initValidation();
  initSubmit();
  initReset();
})();

