/*!
 * survey-form-05 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const arCount = (n, one, two, few, many) => (n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`);

  const root = document.querySelector('.cl-survey05');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const tally = root.querySelector('[data-tally]');
  const done = root.querySelector('[data-success]');
  if (!form || !done) return;

  const rows = Array.from(form.querySelectorAll('[data-row]'));
  const fields = Array.from(form.querySelectorAll('[data-field]'));

  const check = (field) => {
    const radios = Array.from(field.querySelectorAll('input[type="radio"]'));
    const ok = radios.some((r) => r.checked);
    const out = field.querySelector('[data-error]');
    if (out) out.textContent = ok ? '' : (field.dataset.row ? `قيّم ${field.dataset.row}، أو اختر «لم أحضر».` : 'اختر «نعم» أو «ربما» أو «لا».');
    field.classList.toggle('is-error', !ok);
    radios.forEach((r) => r.setAttribute('aria-invalid', ok ? 'false' : 'true'));
    return ok;
  };

  const updateTally = () => {
    const n = rows.filter((row) => row.querySelector('input:checked')).length;
    tally.textContent = `قُيّمت ${n} من ${rows.length}`;
  };

  fields.forEach((field) => {
    field.addEventListener('change', () => {
      if (field.classList.contains('is-error')) check(field);
      updateTally();
    });
  });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = fields.filter((f) => !check(f));
    if (bad.length) {
      const missing = bad.filter((f) => f.dataset.row).length;
      live.textContent = missing
        ? `ما زالت ${arCount(missing, 'جلسة واحدة', 'جلستان', 'جلسات', 'جلسة')} بلا تقييم${bad.length > missing ? '، وسؤال العودة بلا إجابة' : ''}.`
        : 'أجب من فضلك: هل ستعود في 2027؟';
      bad[0].querySelector('input').focus();
      return;
    }
    const attended = rows.filter((row) => row.querySelector('input:checked').value !== '0').length;
    root.querySelector('[data-done-title]').textContent = attended
      ? `شكرًا لتقييمك ${arCount(attended, 'جلسة واحدة', 'جلستين', 'جلسات', 'جلسة')}`
      : 'شكرًا على ملاحظاتك';
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  updateTally();
})();

