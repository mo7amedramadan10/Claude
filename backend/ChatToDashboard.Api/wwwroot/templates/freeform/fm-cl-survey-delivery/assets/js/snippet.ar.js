/*!
 * survey-form-01 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const arCount = (n, one, two, few, many) => (n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`);

  const root = document.querySelector('.cl-survey01');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !done) return;

  const WORDS = ['اختر نجمة', 'ضعيف', 'مقبول', 'جيد', 'رائع', 'ممتاز'];
  const MESSAGES = {
    rating: 'اختر تقييمًا من 1 إلى 5 نجوم.',
    nps: 'اختر رقمًا من 0 إلى 10.',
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
        live.textContent = bad.length === 1 ? 'ما زال سؤال واحد بلا إجابة.' : `ما زال ${arCount(bad.length, 'سؤال واحد', 'سؤالان', 'أسئلة', 'سؤالًا')} بلا إجابة.`;
        const first = bad[0].querySelector('input:checked, input, textarea');
        if (first) first.focus();
        return;
      }
      live.textContent = '';
      const rating = form.elements.rating.value;
      root.querySelector('[data-summary]').textContent = arCount(Number(rating), 'نجمة واحدة', 'نجمتان', 'نجوم', 'نجمة');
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

