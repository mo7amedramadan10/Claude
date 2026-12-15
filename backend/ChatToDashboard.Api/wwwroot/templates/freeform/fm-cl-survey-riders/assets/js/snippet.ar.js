/*!
 * survey-form-03 - Colorlib. No jQuery, no framework.
 * Behaviours: select-font-settle, own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const arCount = (n, one, two, few, many) => (n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`);

  const root = document.querySelector('.cl-survey03');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const pages = Array.from(root.querySelectorAll('[data-page]'));
  const stepItems = Array.from(root.querySelectorAll('[data-step-item]'));
  const progress = root.querySelector('[data-progress]');
  const fill = root.querySelector('[data-fill]');
  const count = root.querySelector('[data-count]');
  const back = root.querySelector('[data-back]');
  const next = root.querySelector('[data-next]');
  const submit = root.querySelector('[data-submit]');
  const live = root.querySelector('[data-live]');
  const review = root.querySelector('[data-review]');
  const done = root.querySelector('[data-success]');
  if (!form || !pages.length || !done) return;

  const TITLES = ['رحلاتك', 'تجربتك', 'عنك', 'المراجعة'];
  let current = 0;

  const messageFor = (field, el) => {
    if (field.dataset.group) return 'اختر خطًا واحدًا على الأقل.';
    const v = el.validity;
    if (v.valueMissing) return el.tagName === 'SELECT' || el.type === 'radio' ? 'اختر خيارًا من فضلك.' : 'هذا الحقل مطلوب.';
    if (v.typeMismatch) return 'أدخل بريدًا مثل name@example.com، أو اتركه فارغًا.';
    if (v.patternMismatch) return 'اكتب الجزء الأول من الرمز البريدي، مثل GW4 أو N12.';
    return el.validationMessage;
  };

  
  const check = (field) => {
    const controls = Array.from(field.querySelectorAll('input, select, textarea'));
    let bad = null;
    if (field.dataset.group) {
      if (!controls.some((c) => c.checked)) bad = controls[0];
    } else {
      bad = controls.find((c) => !c.checkValidity()) || null;
    }
    const out = field.querySelector('[data-error]');
    if (out) out.textContent = bad ? messageFor(field, bad) : '';
    field.classList.toggle('is-error', !!bad);
    controls.forEach((c) => {
      if (c.tagName !== 'TEXTAREA') c.setAttribute('aria-invalid', bad ? 'true' : 'false');
    });
    return !bad;
  };

  const valueOf = (name) => {
    const els = Array.from(form.querySelectorAll(`[name="${name}"]`));
    if (els[0] && (els[0].type === 'checkbox' || els[0].type === 'radio')) {
      return els.filter((e) => e.checked).map((e) => e.value).join('، ');
    }
    return els[0] ? els[0].value.trim() : '';
  };

  const buildReview = () => {
    review.textContent = '';
    pages.slice(0, -1).forEach((page, i) => {
      page.querySelectorAll('[data-field]').forEach((field) => {
        const name = field.querySelector('[name]').name;
        const row = document.createElement('div');
        const dt = document.createElement('dt');
        const dd = document.createElement('dd');
        const val = document.createElement('span');
        const edit = document.createElement('button');
        dt.textContent = field.dataset.label;
        val.textContent = valueOf(name) || 'تم تخطيه';
        edit.type = 'button';
        edit.className = 'cl-survey03__edit';
        edit.textContent = 'تعديل';
        edit.setAttribute('aria-label', `تعديل ${field.dataset.label}`);
        edit.addEventListener('click', () => {
          go(i);
          const target = field.querySelector('input:checked, input, select, textarea');
          if (target) target.focus();
        });
        dd.append(val, edit);
        row.append(dt, dd);
        review.append(row);
      });
    });
  };

  const go = (i, focusHeading) => {
    current = i;
    pages.forEach((p, n) => { p.hidden = n !== i; });
    stepItems.forEach((s, n) => {
      if (n === i) s.setAttribute('aria-current', 'step'); else s.removeAttribute('aria-current');
      s.classList.toggle('is-done', n < i);
    });
    const last = i === pages.length - 1;
    back.hidden = i === 0;
    next.hidden = last;
    submit.hidden = !last;
    if (last) buildReview();
    progress.setAttribute('aria-valuenow', String(i + 1));
    progress.setAttribute('aria-valuetext', `الصفحة ${i + 1} من ${pages.length}: ${TITLES[i]}`);
    fill.style.width = `${((i + 1) / pages.length) * 100}%`;
    count.textContent = `الصفحة ${i + 1} من ${pages.length}`;
    live.textContent = '';
    if (focusHeading) pages[i].querySelector('.cl-survey03__h').focus();
  };

  const validatePage = () => {
    const fields = Array.from(pages[current].querySelectorAll('[data-field]'));
    const bad = fields.filter((f) => !check(f));
    if (bad.length) {
      live.textContent = bad.length === 1 ? 'إجابة واحدة في هذه الصفحة تحتاج إلى مراجعة.' : `${arCount(bad.length, 'إجابة واحدة', 'إجابتان', 'إجابات', 'إجابة')} في هذه الصفحة تحتاج إلى مراجعة.`;
      const first = bad[0].querySelector('input, select, textarea');
      if (first) first.focus();
    }
    return !bad.length;
  };

  
  form.querySelectorAll('[data-field]').forEach((field) => {
    field.addEventListener('focusin', () => { field.dataset.touched = '1'; });
    field.addEventListener('change', () => { if (field.querySelector('select, [type="radio"], [type="checkbox"]')) check(field); });
    field.addEventListener('input', () => { if (field.classList.contains('is-error')) check(field); });
    field.addEventListener('focusout', (e) => {
      const to = e.relatedTarget;
      if (field.contains(to) || (to && to.hasAttribute('data-next')) || !field.dataset.touched) return;
      if (field.querySelector('[type="radio"], [type="checkbox"]')) return;
      check(field);
    });
  });

  next.addEventListener('click', () => { if (validatePage()) go(current + 1, true); });
  back.addEventListener('click', () => go(current - 1, true));

  form.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && e.target.tagName === 'INPUT' && submit.hidden) {
      e.preventDefault();
      next.click();
    }
  });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    if (current !== pages.length - 1) return;
    form.hidden = true;
    stepItems.forEach((s) => { s.removeAttribute('aria-current'); s.classList.add('is-done'); });
    progress.setAttribute('aria-valuenow', '4');
    progress.setAttribute('aria-valuetext', 'اكتمل الاستبيان');
    count.textContent = 'مكتمل';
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
