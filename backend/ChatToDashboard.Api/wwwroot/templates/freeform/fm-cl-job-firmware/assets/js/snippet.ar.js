/*!
 * job-application-form-01 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';
  const arN = (n, one, two, few, many) => n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`;

  const root = document.querySelector('.cl-jobapp01');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !done) return;

  const MAX_MB = 5;
  const EXT = /\.(pdf|docx?)$/i;

  const nameOf = (field) => {
    const label = field.querySelector('label');
    return label ? label.textContent.replace('*', '').replace(/اختياري/, '').trim() : 'هذا الحقل';
  };

  
  const messageFor = (el) => {
    if (el.type === 'file') {
      const file = el.files && el.files[0];
      if (!file) return 'يُرجى إرفاق سيرتك الذاتية.';
      if (!EXT.test(file.name)) return `الملف ${file.name} ليس بصيغة PDF أو DOC أو DOCX.`;
      if (file.size > MAX_MB * 1024 * 1024) return `حجم ${file.name} هو ${(file.size / 1048576).toFixed(1)} MB، والحد الأقصى ${MAX_MB} MB.`;
      return '';
    }
    if (el.type === 'checkbox') return el.checked ? '' : 'يُرجى تأكيد موافقتك قبل الإرسال.';
    const v = el.validity;
    const len = el.value.trim().length;
    if (el.required && !len) return el.dataset.msg || 'هذا الحقل مطلوب.';
    if (v.typeMismatch) return 'أدخل بريدًا إلكترونيًا مثل name@example.com.';
    if (v.patternMismatch) return 'استخدم الأرقام والمسافات و+ فقط، مثل 07700 900123.';
    if (el.minLength > 0 && len < el.minLength) return `اكتب ${el.minLength} حرفًا على الأقل (بقي ${el.minLength - len}).`;
    return '';
  };

  const check = (field) => {
    const el = field.querySelector('input, textarea');
    const msg = messageFor(el);
    field.querySelector('[data-error]').textContent = msg;
    field.classList.toggle('is-error', !!msg);
    el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    return !msg;
  };

  const fields = Array.from(form.querySelectorAll('[data-field]'));
  fields.forEach((field) => {
    field.addEventListener('focusout', (e) => {
      if (field.contains(e.relatedTarget) || (e.relatedTarget && e.relatedTarget.type === 'submit')) return;
      if (field.hasAttribute('data-file-field')) return;
      field.dataset.touched = '1';
      check(field);
    });
    field.addEventListener('input', () => { if (field.dataset.touched || field.classList.contains('is-error')) check(field); });
    field.addEventListener('change', () => { if (field.querySelector('[type="checkbox"]')) check(field); });
  });

  
  const initFile = () => {
    const input = form.querySelector('[data-file]');
    const field = input.closest('[data-field]');
    const box = field.querySelector('[data-file-box]');
    const status = field.querySelector('[data-file-status]');
    const remove = field.querySelector('[data-file-remove]');
    const btn = box.querySelector('.cl-jobapp01__file-btn');
    const hint = status.textContent;

    const show = () => {
      const ok = check(field);
      const file = input.files && input.files[0];
      if (ok && file) {
        status.textContent = `${file.name} · ${Math.max(1, Math.round(file.size / 1024))} KB`;
        box.classList.add('is-filled');
        btn.textContent = 'استبدال';
        remove.hidden = false;
        live.textContent = `أُرفقت السيرة الذاتية: ${file.name}`;
      } else {
        if (!ok) input.value = '';
        status.textContent = hint;
        box.classList.remove('is-filled');
        btn.textContent = 'اختر ملفًا';
        remove.hidden = true;
      }
    };
    input.addEventListener('change', show);
    remove.addEventListener('click', () => {
      input.value = '';
      status.textContent = hint;
      box.classList.remove('is-filled');
      btn.textContent = 'اختر ملفًا';
      remove.hidden = true;
      live.textContent = 'أُزيلت السيرة الذاتية.';
      input.focus();
    });
  };

  const initCounter = () => {
    const area = form.querySelector('textarea[maxlength]');
    const count = form.querySelector('[data-count]');
    if (!area || !count) return;
    const max = area.maxLength.toLocaleString('en-GB');
    const update = () => { count.textContent = `${area.value.length.toLocaleString('en-GB')} / ${max}`; };
    area.addEventListener('input', update);
    update();
  };

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = fields.filter((f) => !check(f));
    live.textContent = '';
    if (bad.length) {
      const p = document.createElement('p');
      p.textContent = `يُرجى تصحيح ${arN(bad.length, 'حقل واحد', 'حقلين', 'حقول', 'حقلًا')}: ${bad.map(nameOf).join('، ')}.`;
      live.append(p);
      bad[0].querySelector('input, textarea').focus();
      return;
    }
    const first = form.elements.first.value.trim();
    root.querySelector('[data-done-text]').textContent =
      `شكرًا يا ${first}. وصلتنا سيرتك الذاتية وخطاب التقديم، وسنؤكد ذلك برسالة إلى ${form.elements.email.value.trim()}. نرد على كل متقدم خلال 10 أيام عمل.`;
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  initFile();
  initCounter();
})();

