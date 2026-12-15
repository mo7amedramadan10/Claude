/*!
 * job-application-form-04 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-jobapp04');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const list = root.querySelector('[data-list]');
  const tpl = root.querySelector('[data-template]');
  const addBtn = root.querySelector('[data-add]');
  const limit = root.querySelector('[data-limit]');
  const total = root.querySelector('[data-total]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !list || !tpl || !done) return;

  const MAX = 5;
  let uid = 0;

  const entries = () => Array.from(list.querySelectorAll('[data-entry]'));
  const say = (msg, info) => {
    live.classList.toggle('is-info', !!info);
    live.textContent = msg;
  };

  const monthsBetween = (a, b) => {
    const [y1, m1] = a.split('-').map(Number);
    const [y2, m2] = b.split('-').map(Number);
    return (y2 - y1) * 12 + (m2 - m1) + 1;
  };
  const nowMonth = () => {
    const d = new Date();
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}`;
  };

  
  const updateTotal = () => {
    const all = entries();
    let months = 0;
    all.forEach((e) => {
      const s = e.querySelector('[data-start]').value;
      const cur = e.querySelector('[data-current]').checked;
      const end = cur ? nowMonth() : e.querySelector('[data-end]').value;
      if (s && end && end >= s) months += monthsBetween(s, end);
    });
    const y = Math.floor(months / 12);
    const m = months % 12;
    const span = months ? ` · ${y ? `${y} yr${y === 1 ? '' : 's'} ` : ''}${m ? `${m} mo${m === 1 ? '' : 's'}` : ''}`.trimEnd() : '';
    total.textContent = `${all.length} role${all.length === 1 ? '' : 's'}${span}`;
  };

  const renumber = () => {
    const all = entries();
    all.forEach((e, i) => {
      const title = e.querySelector('[data-id="title"]').value.trim();
      e.querySelector('[data-legend]').textContent = `Role ${i + 1}${title ? `: ${title}` : ''}`;
      const rm = e.querySelector('[data-remove]');
      rm.hidden = all.length === 1;
      rm.setAttribute('aria-label', `Remove role ${i + 1}${title ? `, ${title}` : ''}`);
      e.querySelectorAll('[name]').forEach((el) => { el.name = `experience[${i}][${el.dataset.id || el.getAttribute('name').replace(/.*\[|\]/g, '')}]`; });
    });
    addBtn.disabled = all.length >= MAX;
    limit.hidden = all.length < MAX;
    updateTotal();
  };

  const messageFor = (el, entry) => {
    const val = el.value.trim();
    if (el.disabled) return '';
    if (el.required && !val) return el.dataset.msg || 'This field is required.';
    if (el.type === 'email' && el.validity.typeMismatch) return 'Enter an email like name@example.com.';
    if (el.validity.patternMismatch) return 'Use the format YYYY-MM, for example 2024-05.';
    if (entry && el.hasAttribute('data-start') && val > nowMonth()) return 'The start month cannot be in the future.';
    if (entry && el.hasAttribute('data-end')) {
      const s = entry.querySelector('[data-start]').value;
      if (s && val && val < s) return 'The finish month is before the start month.';
      if (val > nowMonth()) return 'The finish month cannot be in the future. Tick I work here now instead.';
    }
    return '';
  };

  const check = (field) => {
    const el = field.querySelector('input, textarea');
    const msg = messageFor(el, field.closest('[data-entry]'));
    field.querySelector('[data-error]').textContent = msg;
    field.classList.toggle('is-error', !!msg);
    el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    return !msg;
  };

  const wire = (field) => {
    
    field.addEventListener('input', () => {
      field.dataset.dirty = '1';
      if (field.dataset.touched) check(field);
    });
    field.addEventListener('focusout', (e) => {
      if (!field.dataset.dirty || (e.relatedTarget && e.relatedTarget.type === 'submit')) return;
      field.dataset.touched = '1';
      check(field);
    });
  };

  const add = (focus) => {
    if (entries().length >= MAX) return;
    const frag = tpl.content.cloneNode(true);
    const entry = frag.querySelector('[data-entry]');
    const n = ++uid;
    entry.querySelectorAll('[data-id]').forEach((el) => {
      el.id = `cl-jobapp04-${el.dataset.id}-${n}`;
      const label = entry.querySelector(`[data-for="${el.dataset.id}"]`);
      if (label) label.htmlFor = el.id;
      const err = el.parentElement.querySelector('[data-error]');
      if (err) {
        err.id = `${el.id}-err`;
        el.setAttribute('aria-describedby', err.id);
      }
    });
    const current = entry.querySelector('[data-current]');
    const end = entry.querySelector('[data-end]');
    current.id = `cl-jobapp04-current-${n}`;
    current.addEventListener('change', () => {
      end.disabled = current.checked;
      if (current.checked) end.value = '';
      check(end.closest('[data-field]'));
      updateTotal();
    });
    entry.querySelectorAll('[data-field]').forEach(wire);
    entry.querySelector('[data-id="title"]').addEventListener('input', renumber);
    entry.addEventListener('change', updateTotal);
    entry.querySelector('[data-remove]').addEventListener('click', () => remove(entry));
    list.append(frag);
    renumber();
    if (focus) {
      const idx = entries().length;
      entry.querySelector('[data-first]').focus();
      say(`Role ${idx} added.`, true);
    }
  };

  const remove = (entry) => {
    const all = entries();
    const i = all.indexOf(entry);
    if (all.length === 1) return;
    const label = entry.querySelector('[data-legend]').textContent;
    entry.remove();
    renumber();
    say(`${label} removed.`, true);
    const rest = entries();
    const target = rest[Math.min(i, rest.length - 1)];
    const next = target && target.querySelector('[data-remove]:not([hidden])');
    (next || addBtn).focus();
  };

  addBtn.addEventListener('click', () => add(true));
  form.querySelectorAll(':scope > .cl-jobapp04__row [data-field]').forEach(wire);

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = Array.from(form.querySelectorAll('[data-field]')).filter((f) => !check(f));
    if (bad.length) {
      say(`${bad.length} field${bad.length === 1 ? ' needs' : 's need'} attention.`);
      bad[0].querySelector('input, textarea').focus();
      return;
    }
    const n = entries().length;
    root.querySelector('[data-done-text]').textContent = `We saved ${n} role${n === 1 ? '' : 's'} (${total.textContent.split('·')[1] ? total.textContent.split('·')[1].trim() : 'dates recorded'}). Next: a few questions about the Operations Manager role.`;
    say('');
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  add(false);
})();

