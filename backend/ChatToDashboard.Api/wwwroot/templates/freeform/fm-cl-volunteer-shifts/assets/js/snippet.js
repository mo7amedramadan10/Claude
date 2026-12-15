/*!
 * job-application-form-08 - Colorlib. No jQuery, no framework.
 * Behaviours: select-font-settle, own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-jobapp08');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  const tally = root.querySelector('[data-tally]');
  if (!form || !done) return;

  const slots = Array.from(form.querySelectorAll('input[name="slots"]'));
  const HOURS_PER_SLOT = 3.5;

  const messageFor = (field) => {
    if (field.hasAttribute('data-group') || field.hasAttribute('data-slots')) {
      return field.querySelector('input:checked') ? '' : field.dataset.msg;
    }
    const el = field.querySelector('input, select');
    const val = el.value.trim();
    if (el.required && !val) return el.dataset.msg;
    if (el.type === 'email' && val && el.validity.typeMismatch) return 'That email looks incomplete. Try name@example.com.';
    if (el.type === 'tel' && val && !/^[0-9 +()-]{7,20}$/.test(val)) return 'Use digits and spaces only, like 07700 900321.';
    return '';
  };

  const check = (field) => {
    const msg = messageFor(field);
    field.querySelector('[data-error]').textContent = msg;
    field.classList.toggle('is-error', !!msg);
    field.querySelectorAll('input, select').forEach((c) => c.setAttribute('aria-invalid', msg ? 'true' : 'false'));
    return !msg;
  };

  const fields = Array.from(form.querySelectorAll('[data-field]'));
  fields.forEach((field) => {
    const choice = field.hasAttribute('data-group') || field.hasAttribute('data-slots');
    field.addEventListener('input', () => {
      field.dataset.dirty = '1';
      if (!choice && field.classList.contains('is-error')) check(field);
    });
    field.addEventListener('change', () => { if (choice ? field.classList.contains('is-error') : field.querySelector('select')) check(field); });
    field.addEventListener('focusout', (e) => {
      if (choice || !field.dataset.dirty || field.contains(e.relatedTarget) || (e.relatedTarget && e.relatedTarget.type === 'submit')) return;
      check(field);
    });
  });

  
  const updateTally = () => {
    const n = slots.filter((s) => s.checked).length;
    tally.textContent = n ? `${n} slot${n === 1 ? '' : 's'} · up to ${n * HOURS_PER_SLOT} hours a week` : 'No slots yet';
  };
  slots.forEach((s) => s.addEventListener('change', updateTally));

  
  const slotField = form.querySelector('[data-slots]');
  form.querySelectorAll('[data-pick]').forEach((btn) => btn.addEventListener('click', () => {
    const pick = btn.dataset.pick;
    slots.forEach((s) => {
      if (pick === 'clear') s.checked = false;
      if (pick === 'weekday-am' && s.dataset.part === 'am' && !s.hasAttribute('data-weekend')) s.checked = true;
      if (pick === 'weekend' && s.hasAttribute('data-weekend')) s.checked = true;
    });
    updateTally();
    if (slotField.classList.contains('is-error')) check(slotField);
    live.textContent = `${btn.textContent} applied. ${tally.textContent}.`;
  }));

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = fields.filter((f) => !check(f));
    if (bad.length) {
      live.textContent = `${bad.length} ${bad.length === 1 ? 'question needs' : 'questions need'} an answer.`;
      bad[0].querySelector('input, select').focus();
      return;
    }
    const roles = Array.from(form.querySelectorAll('input[name="roles"]:checked')).map((i) => i.value.toLowerCase());
    root.querySelector('[data-done-text]').textContent =
      `Thanks, ${form.elements.name.value.trim().split(/\s+/)[0]}. You offered ${tally.textContent.replace(' · ', ', ')} for ${roles.join(' and ')}. Our volunteer coordinator will email your first shift within three days.`;
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  updateTally();
})();

(function () {
  'use strict';

  /* Re-measure selects once web fonts are in (Chrome sizes them on the fallback). */
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () {
    document.querySelectorAll('select').forEach(function (s) {
      var d = s.style.display;
      s.style.display = 'none';
      s.offsetHeight;
      s.style.display = d;
    });
  });
})();
