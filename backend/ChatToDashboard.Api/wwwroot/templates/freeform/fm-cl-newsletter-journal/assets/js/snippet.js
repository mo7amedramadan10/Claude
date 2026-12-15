/*!
 * newsletter-form-07 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-newsletter07 [data-widget]');
  if (!root) return;

  const $ = (sel) => root.querySelector(sel);
  const form = $('[data-form]');
  const email = $('#cl-newsletter07-email');
  const error = $('[data-error]');
  const submit = $('[data-submit]');
  const live = $('[data-live]');
  const formView = $('[data-view="form"]');
  const done = $('[data-view="done"]');
  const echo = $('[data-echo]');
  const count = $('[data-count]');
  const again = $('[data-again]');
  if (!form || !email || !error || !formView || !done) return;

  const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const nf = new Intl.NumberFormat('en-US');
  let touched = false;

  const announce = (msg) => { if (live) live.textContent = msg; };

  const messageFor = () => {
    const v = email.value.trim();
    if (email.validity.valueMissing || !v) return 'Please enter your email address.';
    if (email.validity.typeMismatch || !EMAIL_RE.test(v)) return 'That address is missing something. Check for a typo.';
    return '';
  };

  const showError = (msg) => {
    error.textContent = msg;
    error.hidden = !msg;
    email.classList.toggle('is-error', !!msg);
    if (msg) email.setAttribute('aria-invalid', 'true');
    else email.removeAttribute('aria-invalid');
  };

  const initValidation = () => {
    email.addEventListener('input', () => {
      touched = true;
      if (!error.hidden) showError(messageFor());
    });
    email.addEventListener('blur', () => { if (touched) showError(messageFor()); });
  };

  const bumpCount = () => {
    if (!count) return 0;
    const next = (Number(count.dataset.value) || 0) + 1;
    count.dataset.value = String(next);
    count.textContent = nf.format(next);
    return next;
  };

  const showDone = (address) => {
    echo.textContent = address;
    const total = bumpCount();
    formView.hidden = true;
    done.hidden = false;
    done.focus();
    announce(`Subscribed. The Sunday Almanac will go to ${address}. You are reader number ${nf.format(total)}.`);
  };

  const initSubmit = () => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      if (submit.getAttribute('aria-busy') === 'true') return;
      touched = true;
      const msg = messageFor();
      showError(msg);
      if (msg) {
        email.focus();
        announce(msg);
        return;
      }
      submit.setAttribute('aria-busy', 'true');
      submit.disabled = true;
      submit.textContent = 'Subscribing…';
      setTimeout(() => {
        submit.removeAttribute('aria-busy');
        submit.disabled = false;
        submit.textContent = 'Subscribe';
        showDone(email.value.trim());
      }, 400);
    });
  };

  const initAgain = () => {
    if (!again) return;
    again.addEventListener('click', () => {
      done.hidden = true;
      formView.hidden = false;
      email.value = '';
      touched = false;
      showError('');
      email.focus();
    });
  };

  initValidation();
  initSubmit();
  initAgain();
})();

