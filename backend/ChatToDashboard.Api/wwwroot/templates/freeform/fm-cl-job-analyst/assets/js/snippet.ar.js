/*!
 * job-application-form-03 - Colorlib. No jQuery, no framework.
 * Behaviours: select-font-settle, own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';
  const arN = (n, one, two, few, many) => n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`;

  const root = document.querySelector('.cl-jobapp03');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const panels = Array.from(root.querySelectorAll('[data-panel]'));
  const items = Array.from(root.querySelectorAll('[data-step-item]'));
  const progress = root.querySelector('[data-progress]');
  const fill = root.querySelector('[data-fill]');
  const count = root.querySelector('[data-count]');
  const back = root.querySelector('[data-back]');
  const next = root.querySelector('[data-next]');
  const submit = root.querySelector('[data-submit]');
  const live = root.querySelector('[data-live]');
  const review = root.querySelector('[data-review]');
  const done = root.querySelector('[data-success]');
  if (!form || !panels.length || !done) return;

  let current = 0;

  
  const date = form.querySelector('[data-date]');
  if (date) {
    const t = new Date();
    const pad = (n) => String(n).padStart(2, '0');
    date.min = `${t.getFullYear()}-${pad(t.getMonth() + 1)}-${pad(t.getDate())}`;
  }

  const messageFor = (field) => {
    if (field.hasAttribute('data-group')) {
      return field.querySelector('input:checked') ? '' : field.dataset.msg;
    }
    const el = field.querySelector('input, select, textarea');
    const val = el.value.trim();
    if (el.required && !val) return el.dataset.msg || 'هذا الحقل مطلوب.';
    if (!val) return '';
    if (el.validity.typeMismatch) return el.type === 'email' ? 'أدخل بريدًا مثل name@example.com.' : 'أدخل رابطًا كاملًا يبدأ بـ https://';
    if (el.validity.patternMismatch) return 'استخدم الأرقام والمسافات و+ فقط.';
    if (el.validity.rangeUnderflow) return 'اختر تاريخ اليوم أو تاريخًا لاحقًا.';
    if (el.minLength > 0 && val.length < el.minLength) return `أضف تفاصيل أكثر من فضلك: ${el.minLength} حرفًا على الأقل (بقي ${el.minLength - val.length}).`;
    return '';
  };

  const check = (field) => {
    const msg = messageFor(field);
    field.querySelector('[data-error]').textContent = msg;
    field.classList.toggle('is-error', !!msg);
    field.querySelectorAll('input, select, textarea').forEach((c) => c.setAttribute('aria-invalid', msg ? 'true' : 'false'));
    return !msg;
  };

  form.querySelectorAll('[data-field]').forEach((field) => {
    const group = field.hasAttribute('data-group');
    
    field.addEventListener('change', () => { if (group || field.querySelector('select')) check(field); });
    field.addEventListener('input', () => { if (field.dataset.touched || field.classList.contains('is-error')) check(field); });
    field.addEventListener('focusout', (e) => {
      const to = e.relatedTarget;
      if (group || field.contains(to) || (to && (to.hasAttribute('data-next') || to.type === 'submit'))) return;
      field.dataset.touched = '1';
      check(field);
    });
  });

  const valueOf = (field) => {
    if (field.hasAttribute('data-group')) {
      return Array.from(field.querySelectorAll('input:checked')).map((i) => i.value).join(', ');
    }
    const el = field.querySelector('input, select, textarea');
    if (el.type === 'date' && el.value) {
      return new Date(`${el.value}T12:00`).toLocaleDateString('ar-EG-u-nu-latn', { day: 'numeric', month: 'long', year: 'numeric' });
    }
    return el.value.trim();
  };

  const labelOf = (field) => {
    const l = field.querySelector('legend, label');
    return l.textContent.replace('اختياري', '').trim();
  };

  const buildReview = () => {
    review.textContent = '';
    panels.slice(0, -1).forEach((panel, i) => {
      const group = document.createElement('section');
      group.className = 'cl-jobapp03__group';
      group.setAttribute('aria-label', panel.dataset.name);
      const head = document.createElement('div');
      head.className = 'cl-jobapp03__group-head';
      const h = document.createElement('h3');
      h.className = 'cl-jobapp03__group-title';
      h.textContent = panel.dataset.name;
      const edit = document.createElement('button');
      edit.type = 'button';
      edit.className = 'cl-jobapp03__edit';
      edit.textContent = 'تعديل';
      edit.setAttribute('aria-label', `تعديل ${panel.dataset.name}`);
      edit.addEventListener('click', () => go(i, true));
      head.append(h, edit);
      const dl = document.createElement('dl');
      dl.className = 'cl-jobapp03__dl';
      panel.querySelectorAll('[data-field]').forEach((field) => {
        const dt = document.createElement('dt');
        const dd = document.createElement('dd');
        dt.textContent = labelOf(field);
        dd.textContent = valueOf(field) || 'لم يُذكر';
        dl.append(dt, dd);
      });
      group.append(head, dl);
      review.append(group);
    });
  };

  const go = (i, focus) => {
    current = i;
    panels.forEach((p, n) => { p.hidden = n !== i; });
    items.forEach((s, n) => {
      if (n === i) s.setAttribute('aria-current', 'step'); else s.removeAttribute('aria-current');
      s.classList.toggle('is-done', n < i);
    });
    const last = i === panels.length - 1;
    if (last) buildReview();
    back.hidden = i === 0;
    next.hidden = last;
    submit.hidden = !last;
    const pct = Math.round(((i + 1) / panels.length) * 100);
    progress.setAttribute('aria-valuenow', String(pct));
    progress.setAttribute('aria-valuetext', `الخطوة ${i + 1} من ${panels.length}: ${panels[i].dataset.name}`);
    fill.style.width = `${pct}%`;
    count.textContent = `الخطوة ${i + 1} من ${panels.length}`;
    live.textContent = '';
    if (focus) panels[i].querySelector('.cl-jobapp03__h').focus();
  };

  const validStep = () => {
    const bad = Array.from(panels[current].querySelectorAll('[data-field]')).filter((f) => !check(f));
    if (bad.length) {
      live.textContent = `${arN(bad.length, 'إجابة واحدة تحتاج', 'إجابتان تحتاجان', 'إجابات تحتاج', 'إجابة تحتاج')} إلى مراجعة في هذه الخطوة.`;
      bad[0].querySelector('input, select, textarea').focus();
    }
    return !bad.length;
  };

  next.addEventListener('click', () => { if (validStep()) go(current + 1, true); });
  back.addEventListener('click', () => go(current - 1, true));

  
  form.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && e.target.tagName === 'INPUT' && !next.hidden) {
      e.preventDefault();
      next.click();
    }
  });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    if (current !== panels.length - 1) return;
    const first = form.elements.name.value.trim().split(/\s+/)[0];
    root.querySelector('[data-done-text]').textContent = `شكرًا يا ${first}. يراجع فريق عمليات الشبكة الطلبات كل يوم اثنين، وسنراسلك على ${form.elements.email.value.trim()} في كل الأحوال.`;
    items.forEach((s) => { s.removeAttribute('aria-current'); s.classList.add('is-done'); });
    progress.setAttribute('aria-valuetext', 'أُرسل الطلب');
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  go(0, false);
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
