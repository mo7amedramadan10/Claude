/*!
 * newsletter-form-01 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-newsletter01');
  if (!root) return;

  const form = root.querySelector('[data-form]');
  const input = form && form.querySelector('input[type="email"]');
  const errorEl = root.querySelector('[data-error]');
  const success = root.querySelector('[data-success]');
  const live = root.querySelector('[data-live]');
  const submit = root.querySelector('[data-submit]');
  if (!form || !input || !errorEl || !success) return;

  let touched = false;

  const announce = (msg) => {
    if (!live) return;
    live.textContent = '';
    window.setTimeout(() => { live.textContent = msg; }, 50);
  };

  const messageFor = (el) => {
    if (el.validity.valueMissing) return 'Enter your email address to subscribe.';
    if (el.validity.typeMismatch) return 'That email looks incomplete. Try something like name@example.com.';
    return '';
  };

  const showError = (msg) => {
    errorEl.textContent = msg;
    errorEl.hidden = !msg;
    root.classList.toggle('is-error', Boolean(msg));
    if (msg) input.setAttribute('aria-invalid', 'true');
    else input.removeAttribute('aria-invalid');
  };

  const validate = () => {
    input.value = input.value.trim();
    const msg = messageFor(input);
    showError(msg);
    return !msg;
  };

  function initValidation() {
    input.addEventListener('blur', () => {
      if (input.value.trim()) touched = true;
      if (touched) validate();
    });
    input.addEventListener('input', () => {
      if (touched && root.classList.contains('is-error')) validate();
    });
  }

  function initSubmit() {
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
      const label = submit.querySelector('[data-submit-label]');
      const original = label.textContent;
      label.textContent = 'Subscribing…';
      window.setTimeout(() => {
        submit.disabled = false;
        submit.removeAttribute('aria-busy');
        label.textContent = original;
        root.querySelector('[data-echo]').textContent = input.value;
        form.hidden = true;
        success.hidden = false;
        success.focus();
        announce(`Subscribed ${input.value} to The Friday Build.`);
      }, 450);
    });
  }

  function initReset() {
    const again = root.querySelector('[data-again]');
    if (!again) return;
    again.addEventListener('click', () => {
      success.hidden = true;
      form.hidden = false;
      form.reset();
      touched = false;
      showError('');
      input.focus();
    });
  }

  initValidation();
  initSubmit();
  initReset();
})();

