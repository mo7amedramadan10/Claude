/*!
 * newsletter-form-10 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-newsletter10');
  if (!root) return;

  const $ = (sel) => root.querySelector(sel);
  const form = $('[data-form]');
  const email = $('#cl-newsletter10-email');
  const line = $('[data-line]');
  const error = $('[data-error]');
  const submit = $('[data-submit]');
  const live = $('[data-live]');
  const done = $('[data-done]');
  const echo = $('[data-echo]');
  const sunday = $('[data-sunday]');
  const undo = $('[data-undo]');
  if (!form || !email || !error || !done) return;

  const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  let touched = false;

  const announce = (msg) => { if (live) live.textContent = msg; };

  
  const nextSunday = () => {
    const d = new Date();
    d.setDate(d.getDate() + ((7 - d.getDay()) % 7 || 7));
    return d.toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' });
  };

  const messageFor = () => {
    const v = email.value.trim();
    if (email.validity.valueMissing || !v) return 'An email address, please.';
    if (email.validity.typeMismatch || !EMAIL_RE.test(v)) return 'That address seems incomplete. Please check it.';
    return '';
  };

  const showError = (msg) => {
    error.textContent = msg;
    error.hidden = !msg;
    if (line) line.classList.toggle('is-error', !!msg);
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

  const showDone = (address) => {
    const when = nextSunday();
    if (sunday) sunday.textContent = when;
    echo.textContent = address;
    form.hidden = true;
    done.hidden = false;
    done.focus();
    announce(`You're on the list. Issue number 48 arrives ${when}, sent to ${address}.`);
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
      setTimeout(() => {
        submit.removeAttribute('aria-busy');
        showDone(email.value.trim());
      }, 350);
    });
  };

  const initUndo = () => {
    if (!undo) return;
    undo.addEventListener('click', () => {
      done.hidden = true;
      form.hidden = false;
      email.select();
      email.focus();
    });
  };

  initValidation();
  initSubmit();
  initUndo();
})();

