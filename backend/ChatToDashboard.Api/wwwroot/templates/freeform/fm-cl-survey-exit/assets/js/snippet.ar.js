/*!
 * survey-form-10 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const arCount = (n, one, two, few, many) => (n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`);

  const card = document.querySelector('.cl-survey10');
  if (!card) return;
  const form = card.querySelector('[data-form]');
  const done = card.querySelector('[data-success]');
  const error = card.querySelector('[data-error]');
  const live = card.querySelector('[data-live]');
  const title = card.querySelector('.cl-survey10__title');
  const trigger = document.querySelector('[data-trigger]');
  if (!form || !done) return;

  let lastFocus = null;

  
  const open = (moveFocus) => {
    if (!card.hidden) { if (moveFocus) title.focus(); return; }
    card.hidden = false;
    if (moveFocus) {
      lastFocus = document.activeElement;
      title.focus();
    }
  };

  const close = () => {
    const hadFocus = card.contains(document.activeElement);
    card.hidden = true;
    if (hadFocus) (lastFocus && document.contains(lastFocus) ? lastFocus : trigger).focus();
  };

  const reset = () => {
    form.reset();
    setError('');
    form.hidden = false;
    done.hidden = true;
  };

  const setError = (msg) => {
    error.textContent = msg;
    card.classList.toggle('is-error', !!msg);
    form.querySelectorAll('input, textarea').forEach((c) => c.setAttribute('aria-invalid', msg ? 'true' : 'false'));
  };

  const hasAnswer = () => form.querySelector('input:checked') || form.elements.note.value.trim();

  card.querySelectorAll('[data-close]').forEach((b) => b.addEventListener('click', close));
  card.addEventListener('keydown', (e) => { if (e.key === 'Escape') { e.preventDefault(); close(); } });

  form.addEventListener('change', () => { if (card.classList.contains('is-error') && hasAnswer()) setError(''); });
  form.addEventListener('input', () => { if (card.classList.contains('is-error') && hasAnswer()) setError(''); });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    if (!hasAnswer()) {
      setError('اختر سببًا واحدًا على الأقل أو اكتب ملاحظة قصيرة.');
      live.textContent = 'اختر سببًا واحدًا على الأقل أو اكتب ملاحظة قصيرة.';
      form.querySelector('input').focus();
      return;
    }
    const n = form.querySelectorAll('input:checked').length;
    live.textContent = `سُجّلت ملاحظاتك${n ? `: ${arCount(n, 'سبب واحد', 'سببان', 'أسباب', 'سببًا')}` : ''}.`;
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  
  let armed = true;
  document.addEventListener('mouseout', (e) => {
    if (!armed || e.relatedTarget || e.clientY > 8) return;
    armed = false;
    if (card.hidden) { reset(); open(false); }
    setTimeout(() => { armed = true; }, 4000);
  });

  if (trigger) trigger.addEventListener('click', () => {
    lastFocus = trigger;
    if (card.hidden) reset();
    open(true);
  });
})();

