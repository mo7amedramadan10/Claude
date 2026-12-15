/*!
 * newsletter-form-09 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-newsletter09');
  if (!root) return;

  const $ = (sel) => root.querySelector(sel);
  const form = $('[data-form]');
  const email = $('#cl-newsletter09-email');
  const row = $('.cl-newsletter09__row');
  const error = $('[data-error]');
  const submit = $('[data-submit]');
  const submitLabel = $('[data-submit-label]');
  const live = $('[data-live]');
  const formView = $('[data-view="form"]');
  const done = $('[data-view="done"]');
  const heading = $('[data-done-heading]');
  const echo = $('[data-echo]');
  const again = $('[data-again]');
  if (!form || !email || !error || !formView || !done) return;

  const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  let touched = false;

  const announce = (msg) => { if (live) live.textContent = msg; };

  const messageFor = () => {
    const v = email.value.trim();
    if (email.validity.valueMissing || !v) return 'نحتاج بريدًا نرسل إليه الوجبات الخفيفة.';
    if (email.validity.typeMismatch || !EMAIL_RE.test(v)) return 'يبدو البريد غير مستقر قليلًا. تحقّق من وجود خطأ في الكتابة.';
    return '';
  };

  const showError = (msg) => {
    error.textContent = msg;
    error.hidden = !msg;
    if (row) row.classList.toggle('is-error', !!msg);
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
    echo.textContent = address;
    root.classList.add('is-sent');
    formView.hidden = true;
    done.hidden = false;
    heading.focus();
    announce(`أنت مشترك الآن. ستصل Snack Lab إلى ${address} كل يوم ثلاثاء.`);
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
      submitLabel.textContent = 'جارٍ التحضير…';
      setTimeout(() => {
        submit.removeAttribute('aria-busy');
        submit.disabled = false;
        submitLabel.textContent = 'أرسلوا لي الوجبات الخفيفة';
        showDone(email.value.trim());
      }, 350);
    });
  };

  const initAgain = () => {
    if (!again) return;
    again.addEventListener('click', () => {
      root.classList.remove('is-sent');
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

