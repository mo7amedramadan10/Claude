/*!
 * newsletter-form-05 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const box = document.querySelector('.cl-newsletter05');
  if (!box) return;

  const STORAGE_KEY = 'cl-newsletter05-dismissed';
  const threshold = Math.min(Math.max(Number(box.dataset.threshold) || 0.5, 0), 1);
  const form = box.querySelector('[data-form]');
  const input = box.querySelector('input[type="email"]');
  const errorEl = box.querySelector('[data-error]');
  const success = box.querySelector('[data-success]');
  const submit = box.querySelector('[data-submit]');
  const live = box.querySelector('[data-live]');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');

  let shown = false;
  let touched = false;
  let onScroll = null;

  const announce = (msg) => {
    if (!live) return;
    live.textContent = '';
    window.setTimeout(() => { live.textContent = msg; }, 50);
  };

  const wasDismissed = () => {
    try { return window.sessionStorage.getItem(STORAGE_KEY) === '1'; } catch (e) { return false; }
  };
  const rememberDismissed = () => {
    try { window.sessionStorage.setItem(STORAGE_KEY, '1'); } catch (e) {  }
  };

  function show() {
    if (shown) return;
    shown = true;
    box.hidden = false;
    
    window.requestAnimationFrame(() => window.requestAnimationFrame(() => box.classList.add('is-in')));
    if (onScroll) window.removeEventListener('scroll', onScroll);
  }

  function hide() {
    const hadFocus = box.contains(document.activeElement);
    box.classList.remove('is-in');
    rememberDismissed();
    const done = () => { box.hidden = true; };
    if (reduced.matches) done();
    else window.setTimeout(done, 350);
    if (hadFocus) {
      const target = document.querySelector('[data-return]');
      if (target) target.focus({ preventScroll: true });
    }
  }

  function initReveal() {
    if (wasDismissed()) return;
    let ticking = false;
    const check = () => {
      ticking = false;
      const max = document.documentElement.scrollHeight - window.innerHeight;
      if (max <= 0 || window.scrollY / max >= threshold) show();
    };
    onScroll = () => {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(check);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    check();
  }

  function initDismiss() {
    const close = box.querySelector('[data-close]');
    if (close) close.addEventListener('click', hide);
    box.addEventListener('keydown', (event) => {
      if (event.key === 'Escape') {
        event.preventDefault();
        hide();
      }
    });
  }

  const validate = () => {
    input.value = input.value.trim();
    let msg = '';
    if (input.validity.valueMissing) msg = 'Add your email to subscribe.';
    else if (input.validity.typeMismatch) msg = 'Check your email, e.g. you@example.com.';
    errorEl.textContent = msg;
    errorEl.hidden = !msg;
    if (msg) input.setAttribute('aria-invalid', 'true');
    else input.removeAttribute('aria-invalid');
    return !msg;
  };

  function initForm() {
    if (!form || !input || !errorEl || !success || !submit) return;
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
      submit.textContent = 'Sending…';
      window.setTimeout(() => {
        submit.disabled = false;
        submit.removeAttribute('aria-busy');
        submit.textContent = 'Subscribe';
        box.querySelector('[data-echo]').textContent = input.value;
        form.hidden = true;
        success.hidden = false;
        success.focus();
        rememberDismissed();
        announce(`Subscribed ${input.value} to The Kiln Letter.`);
      }, 400);
    });
  }

  initDismiss();
  initForm();
  initReveal();
})();

