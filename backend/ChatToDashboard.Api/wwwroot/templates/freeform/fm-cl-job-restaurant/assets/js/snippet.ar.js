/*!
 * job-application-form-09 - Colorlib. No jQuery, no framework.
 * Behaviours: select-font-settle, own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';
  const arN = (n, one, two, few, many) => n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`;
  const SHIFT_AR = { brunch: 'الفطور المتأخر', lunch: 'الغداء', dinner: 'العشاء', 'late close': 'الإغلاق المتأخر' };

  const root = document.querySelector('.cl-jobapp09');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !done) return;

  
  const date = form.querySelector('[data-date]');
  const today = new Date();
  const iso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  if (date) date.min = iso(today);

  const messageFor = (field) => {
    if (field.hasAttribute('data-group')) return field.querySelector('input:checked') ? '' : field.dataset.msg;
    const el = field.querySelector('input, select');
    const val = el.value.trim();
    if (el.required && !val) return el.dataset.msg;
    if (!val) return '';
    if (el.type === 'email' && el.validity.typeMismatch) return 'يبدو البريد ناقصًا، أكمله أو اتركه فارغًا.';
    if (el.type === 'tel' && val.replace(/\D/g, '').length < 10) return 'أدخل رقم هاتف من 10 أرقام، مثل (555) 014-2280.';
    if (el.type === 'date' && val < el.min) return 'اختر تاريخ اليوم أو تاريخًا لاحقًا.';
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
    const choice = field.hasAttribute('data-group') || !!field.querySelector('select');
    field.addEventListener('input', () => {
      field.dataset.dirty = '1';
      if (!choice && field.classList.contains('is-error')) check(field);
    });
    field.addEventListener('change', () => { if (choice && (field.classList.contains('is-error') || field.querySelector('select'))) check(field); });
    field.addEventListener('focusout', (e) => {
      if (choice || !field.dataset.dirty || field.contains(e.relatedTarget) || (e.relatedTarget && e.relatedTarget.type === 'submit')) return;
      check(field);
    });
  });

  
  const phone = form.elements.phone;
  phone.addEventListener('input', (e) => {
    if (e.inputType && e.inputType.startsWith('delete')) return;
    const d = phone.value.replace(/\D/g, '').slice(0, 10);
    if (d.length < 4) return;
    phone.value = d.length < 7 ? `(${d.slice(0, 3)}) ${d.slice(3)}` : `(${d.slice(0, 3)}) ${d.slice(3, 6)}-${d.slice(6)}`;
  });

  
  const note = form.querySelector('[data-rtw-note]');
  form.querySelectorAll('input[name="rtw"]').forEach((r) => r.addEventListener('change', () => {
    note.hidden = form.elements.rtw.value !== 'No';
  }));

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = fields.filter((f) => !check(f));
    if (bad.length) {
      live.textContent = `${arN(bad.length, 'إجابة واحدة ناقصة', 'إجابتان ناقصتان', 'إجابات ناقصة', 'إجابة ناقصة')}. راجع الحقول المعلَّمة بالأحمر.`;
      bad[0].querySelector('input, select').focus();
      return;
    }
    const shifts = Array.from(form.querySelectorAll('input[name="shifts"]:checked')).map((i) => SHIFT_AR[i.value.toLowerCase()] || i.value.toLowerCase());
    const list = shifts.length > 1 ? `${shifts.slice(0, -1).join('، ')} و${shifts.slice(-1)}` : shifts[0];
    const start = new Date(`${form.elements.start.value}T12:00`).toLocaleDateString('ar-EG-u-nu-latn', { month: 'long', day: 'numeric' });
    root.querySelector('[data-done-text]').textContent =
      `شكرًا يا ${form.elements.name.value.trim().split(/\s+/)[0]}. تقدّمت لوظيفة ${form.elements.position.value.toLowerCase()} في نوبات ${list}، ابتداءً من ${start}. سيتصل مدير الصالة، Dee، بالرقم ${form.elements.phone.value} خلال يومين لحجز نوبة تجريبية مدفوعة.`;
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });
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
