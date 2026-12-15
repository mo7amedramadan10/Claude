/*!
 * job-application-form-04 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';
  const arN = (n, one, two, few, many) => n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`;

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
    const span = months ? ` · ${y ? arN(y, 'سنة واحدة', 'سنتان', 'سنوات', 'سنة') : ''}${y && m ? ' و' : ''}${m ? arN(m, 'شهر واحد', 'شهران', 'أشهر', 'شهرًا') : ''}`.trimEnd() : '';
    total.textContent = `${arN(all.length, 'وظيفة واحدة', 'وظيفتان', 'وظائف', 'وظيفة')}${span}`;
  };

  const renumber = () => {
    const all = entries();
    all.forEach((e, i) => {
      const title = e.querySelector('[data-id="title"]').value.trim();
      e.querySelector('[data-legend]').textContent = `الوظيفة ${i + 1}${title ? `: ${title}` : ''}`;
      const rm = e.querySelector('[data-remove]');
      rm.hidden = all.length === 1;
      rm.setAttribute('aria-label', `إزالة الوظيفة ${i + 1}${title ? `، ${title}` : ''}`);
      e.querySelectorAll('[name]').forEach((el) => { el.name = `experience[${i}][${el.dataset.id || el.getAttribute('name').replace(/.*\[|\]/g, '')}]`; });
    });
    addBtn.disabled = all.length >= MAX;
    limit.hidden = all.length < MAX;
    updateTotal();
  };

  const messageFor = (el, entry) => {
    const val = el.value.trim();
    if (el.disabled) return '';
    if (el.required && !val) return el.dataset.msg || 'هذا الحقل مطلوب.';
    if (el.type === 'email' && el.validity.typeMismatch) return 'أدخل بريدًا مثل name@example.com.';
    if (el.validity.patternMismatch) return 'استخدم الصيغة YYYY-MM، مثل 2024-05.';
    if (entry && el.hasAttribute('data-start') && val > nowMonth()) return 'لا يمكن أن يكون شهر البداية في المستقبل.';
    if (entry && el.hasAttribute('data-end')) {
      const s = entry.querySelector('[data-start]').value;
      if (s && val && val < s) return 'شهر الانتهاء يسبق شهر البداية.';
      if (val > nowMonth()) return 'لا يمكن أن يكون شهر الانتهاء في المستقبل. حدّد «أعمل هنا حاليًا» بدلًا من ذلك.';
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
      say(`أُضيفت الوظيفة ${idx}.`, true);
    }
  };

  const remove = (entry) => {
    const all = entries();
    const i = all.indexOf(entry);
    if (all.length === 1) return;
    const label = entry.querySelector('[data-legend]').textContent;
    entry.remove();
    renumber();
    say(`أُزيلت ${label}.`, true);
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
      say(`${arN(bad.length, 'حقل واحد يحتاج', 'حقلان يحتاجان', 'حقول تحتاج', 'حقلًا يحتاج')} إلى مراجعة.`);
      bad[0].querySelector('input, textarea').focus();
      return;
    }
    const n = entries().length;
    root.querySelector('[data-done-text]').textContent = `حفظنا ${arN(n, 'وظيفة واحدة', 'وظيفتين', 'وظائف', 'وظيفة')} (${total.textContent.split('·')[1] ? total.textContent.split('·')[1].trim() : 'سُجّلت التواريخ'}). التالي: بضعة أسئلة عن وظيفة مدير العمليات.`;
    say('');
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  add(false);
})();

