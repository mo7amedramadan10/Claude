/*!
 * newsletter-form-06 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';
  const arN = (n, one, two, few, many) => n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`;

  const root = document.querySelector('.cl-newsletter06');
  if (!root) return;

  const $ = (sel) => root.querySelector(sel);
  const form = $('[data-form]');
  const email = $('#cl-newsletter06-email');
  const name = $('#cl-newsletter06-name');
  const error = $('[data-error]');
  const submit = $('[data-submit]');
  const submitLabel = $('[data-submit-label]');
  const live = $('[data-live]');
  const formView = $('[data-view="form"]');
  const checkView = $('[data-view="check"]');
  const heading = $('[data-check-heading]');
  const echo = $('[data-echo-email]');
  const resend = $('[data-resend]');
  const resendLabel = $('[data-resend-label]');
  const change = $('[data-change]');
  if (!form || !email || !formView || !checkView || !resend) return;

  const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  let touched = false;
  let timer = null;
  let remaining = 0;
  let current = '';

  const announce = (msg) => { if (live) live.textContent = msg; };
  const clock = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
  const cooldown = () => Math.max(1, parseInt(root.dataset.cooldown, 10) || 30);

  
  const messageFor = () => {
    const v = email.value.trim();
    if (email.validity.valueMissing || !v) return 'أدخل بريدك الإلكتروني لنرسل إليك رابط التأكيد.';
    if (email.validity.typeMismatch || !EMAIL_RE.test(v)) return 'يبدو البريد ناقصًا. جرّب شيئًا مثل name@example.com.';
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

  
  const setStep = (n) => {
    root.querySelectorAll('[data-step]').forEach((li) => {
      const step = Number(li.dataset.step);
      li.classList.toggle('is-current', step === n);
      li.classList.toggle('is-done', step < n);
      if (step === n) li.setAttribute('aria-current', 'step');
      else li.removeAttribute('aria-current');
    });
  };

  
  const setResendReady = (ready) => {
    resend.setAttribute('aria-disabled', String(!ready));
    resend.classList.toggle('is-waiting', !ready);
    resendLabel.textContent = ready ? 'أعد إرسال الرسالة' : `إعادة الإرسال بعد ${clock(remaining)}`;
  };

  const stopCooldown = () => { clearInterval(timer); timer = null; };

  const startCooldown = () => {
    stopCooldown();
    remaining = cooldown();
    setResendReady(false);
    timer = setInterval(() => {
      remaining -= 1;
      if (remaining <= 0) {
        stopCooldown();
        setResendReady(true);
        announce('يمكنك الآن إعادة إرسال رسالة التأكيد.');
      } else {
        resendLabel.textContent = `إعادة الإرسال بعد ${clock(remaining)}`;
      }
    }, 1000);
  };

  const initResend = () => {
    resend.addEventListener('click', () => {
      if (resend.getAttribute('aria-disabled') === 'true') return;
      startCooldown();
      announce(`أُعيد إرسال رسالة التأكيد إلى ${current}. يمكنك إعادة إرسالها مجددًا بعد ${arN(cooldown(), 'ثانية واحدة', 'ثانيتين', 'ثوانٍ', 'ثانية')}.`);
    });
  };

  
  const showCheck = () => {
    echo.textContent = current;
    formView.hidden = true;
    checkView.hidden = false;
    setStep(2);
    startCooldown();
    heading.focus();
    announce(`أُرسلت رسالة التأكيد إلى ${current}. يمكنك إعادة إرسالها بعد ${arN(cooldown(), 'ثانية واحدة', 'ثانيتين', 'ثوانٍ', 'ثانية')}.`);
  };

  const showForm = () => {
    stopCooldown();
    checkView.hidden = true;
    formView.hidden = false;
    setStep(1);
    email.value = current;
    email.focus();
    email.select();
    announce('عدّل بريدك الإلكتروني، ثم اشترك مجددًا.');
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
      current = email.value.trim();
      submit.setAttribute('aria-busy', 'true');
      submit.disabled = true;
      submitLabel.textContent = 'جارٍ الإرسال…';
      setTimeout(() => {
        submit.removeAttribute('aria-busy');
        submit.disabled = false;
        submitLabel.textContent = 'اشترك';
        showCheck();
      }, 450);
    });
    if (change) change.addEventListener('click', showForm);
  };

  initValidation();
  initResend();
  initSubmit();
  if (name) name.addEventListener('change', () => { name.value = name.value.trim(); });
})();

