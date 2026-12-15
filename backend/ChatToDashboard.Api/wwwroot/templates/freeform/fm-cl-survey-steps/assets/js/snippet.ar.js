/*!
 * survey-form-08 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-survey08');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const steps = Array.from(root.querySelectorAll('[data-step]'));
  const progress = root.querySelector('[data-progress]');
  const fill = root.querySelector('[data-fill]');
  const okBtn = root.querySelector('[data-next]');
  const submitBtn = root.querySelector('[data-submit]');
  const prev = root.querySelector('[data-prev]');
  const nextArrow = root.querySelector('[data-next-arrow]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !steps.length || !done) return;

  let current = 0;

  const MESSAGES = {
    text: 'املأ هذا الحقل من فضلك للمتابعة.',
    single: 'اختر خيارًا واحدًا للمتابعة.',
    multi: 'اختر خيارًا واحدًا على الأقل.',
  };

  const setError = (step, msg) => {
    const out = step.querySelector('[data-error]');
    if (out) out.textContent = msg;
    step.classList.toggle('is-error', !!msg);
    step.querySelectorAll('input').forEach((c) => c.setAttribute('aria-invalid', msg ? 'true' : 'false'));
    return !msg;
  };

  const validate = (step) => {
    const kind = step.dataset.kind;
    if (kind === 'long') return true;
    if (kind === 'text') {
      const input = step.querySelector('input');
      input.value = input.value.trim() ? input.value : '';
      return setError(step, input.checkValidity() ? '' : MESSAGES.text);
    }
    return setError(step, step.querySelector('input:checked') ? '' : MESSAGES[kind]);
  };

  const focusStep = (step) => {
    const target = step.querySelector('input:checked') || step.querySelector('input, textarea');
    if (target) target.focus({ preventScroll: true });
  };

  const go = (i) => {
    current = i;
    steps.forEach((s, n) => { s.hidden = n !== i; });
    const last = i === steps.length - 1;
    okBtn.hidden = last;
    submitBtn.hidden = !last;
    prev.disabled = i === 0;
    nextArrow.disabled = last;
    progress.setAttribute('aria-valuenow', String(i));
    progress.setAttribute('aria-valuetext', `أُجيب عن ${i} من ${steps.length}`);
    fill.style.width = `${(i / steps.length) * 100}%`;
    live.textContent = `السؤال ${i + 1} من ${steps.length}`;
    focusStep(steps[i]);
  };

  const next = () => {
    const step = steps[current];
    if (!validate(step)) {
      live.textContent = step.querySelector('[data-error]').textContent;
      focusStep(step);
      return;
    }
    if (current === 0) {
      const name = form.elements.name.value.trim();
      root.querySelector('[data-greet]').textContent = `سعدنا بالتعرّف إليك يا ${name}.`;
    }
    if (current < steps.length - 1) go(current + 1);
    else form.requestSubmit(submitBtn);
  };

  okBtn.addEventListener('click', next);
  nextArrow.addEventListener('click', next);
  prev.addEventListener('click', () => { if (current > 0) go(current - 1); });

  
  form.addEventListener('change', (e) => {
    const step = e.target.closest('[data-step]');
    if (step && step.classList.contains('is-error')) validate(step);
  });
  form.addEventListener('input', (e) => {
    const step = e.target.closest('[data-step]');
    if (step && step.classList.contains('is-error') && e.target.value.trim()) setError(step, '');
  });

  
  form.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') {
      if (e.target.tagName === 'BUTTON') return;
      if (e.target.tagName === 'TEXTAREA' && e.shiftKey) return;
      e.preventDefault();
      next();
      return;
    }
    if (e.ctrlKey || e.metaKey || e.altKey || e.key.length !== 1) return;
    if (e.target.matches('input[type="text"], textarea')) return;
    const key = e.key.toUpperCase();
    const input = steps[current].querySelector(`input[aria-keyshortcuts="${key}"]`);
    if (!input) return;
    e.preventDefault();
    if (input.type === 'radio') input.checked = true;
    else input.checked = !input.checked;
    input.dispatchEvent(new Event('change', { bubbles: true }));
    input.focus({ preventScroll: true });
  });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    if (current !== steps.length - 1) { next(); return; }
    const name = form.elements.name.value.trim();
    root.querySelector('[data-done-title]').textContent = `شكرًا لك يا ${name}.`;
    progress.setAttribute('aria-valuenow', String(steps.length));
    progress.setAttribute('aria-valuetext', 'أُجيب عن جميع الأسئلة');
    fill.style.width = '100%';
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  
  steps.forEach((s, n) => { s.hidden = n !== 0; });
  prev.disabled = true;
})();

