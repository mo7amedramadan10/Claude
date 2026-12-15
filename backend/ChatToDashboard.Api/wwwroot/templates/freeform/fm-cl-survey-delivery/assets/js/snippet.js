/*!
 * survey-form-01 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-survey01');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !done) return;

  const WORDS = ['Tap a star', 'Poor', 'Fair', 'Good', 'Great', 'Excellent'];
  const MESSAGES = {
    rating: 'Choose a star rating from 1 to 5.',
    nps: 'Pick a number from 0 to 10.',
  };

  
  const check = (field) => {
    const controls = Array.from(field.querySelectorAll('input, textarea'));
    const bad = controls.find((c) => !c.checkValidity());
    const msg = bad ? (MESSAGES[bad.name] || bad.validationMessage) : '';
    const out = field.querySelector('[data-error]');
    if (out) out.textContent = msg;
    field.classList.toggle('is-error', !!bad);
    controls.forEach((c) => {
      if (c.type === 'radio' || c.required) c.setAttribute('aria-invalid', bad ? 'true' : 'false');
    });
    return !bad;
  };

  const initStars = () => {
    const stars = root.querySelector('[data-stars]');
    const word = root.querySelector('[data-rating-word]');
    if (!stars) return;
    stars.addEventListener('change', (e) => {
      stars.dataset.value = e.target.value;
      if (word) word.textContent = WORDS[Number(e.target.value)];
    });
  };

  const initCounter = () => {
    const area = root.querySelector('textarea[maxlength]');
    const count = root.querySelector('[data-count]');
    if (!area || !count) return;
    const update = () => { count.textContent = `${area.value.length} / ${area.maxLength}`; };
    area.addEventListener('input', update);
    update();
  };

  const initValidation = () => {
    const fields = Array.from(form.querySelectorAll('[data-field]'));
    fields.forEach((field) => {
      field.addEventListener('change', () => check(field));
      field.addEventListener('focusout', (e) => {
        if (!field.contains(e.relatedTarget) && !(e.relatedTarget && e.relatedTarget.type === 'submit') && field.dataset.touched) check(field);
      });
      field.addEventListener('focusin', () => { field.dataset.touched = '1'; });
    });

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const bad = fields.filter((f) => !check(f));
      if (bad.length) {
        live.textContent = bad.length === 1 ? 'One question still needs an answer.' : `${bad.length} questions still need an answer.`;
        const first = bad[0].querySelector('input:checked, input, textarea');
        if (first) first.focus();
        return;
      }
      live.textContent = '';
      const rating = form.elements.rating.value;
      root.querySelector('[data-summary]').textContent = `${rating} star${rating === '1' ? '' : 's'}`;
      form.hidden = true;
      done.hidden = false;
      done.focus();
    });

    const again = root.querySelector('[data-reset]');
    if (again) again.addEventListener('click', () => {
      done.hidden = true;
      form.hidden = false;
      const first = form.querySelector('input:checked') || form.querySelector('input');
      if (first) first.focus();
    });
  };

  initStars();
  initCounter();
  initValidation();
})();

