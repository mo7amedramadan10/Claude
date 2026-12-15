/*!
 * survey-form-09 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const arCount = (n, one, two, few, many) => (n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`);

  const root = document.querySelector('.cl-survey09');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !done) return;

  const PACE = ['بطيء جدًا', 'بطيء قليلًا', 'مناسب', 'سريع قليلًا', 'سريع جدًا'];
  const WORDS = ['ضعيف', 'ضعيف', 'دون المتوسط', 'دون المتوسط', 'مقبول', 'مقبول', 'جيد', 'جيد', 'جيد جدًا', 'ممتاز', 'استثنائي'];

  
  const describe = (kind, v) => {
    switch (kind) {
      case 'score': return [`${v}/10`, `${v} من 10، ${WORDS[v]}`];
      case 'hours': return [`${v} س`, `${arCount(v, 'ساعة واحدة', 'ساعتان', 'ساعات', 'ساعة')} أسبوعيًا`];
      case 'pace': return [PACE[v - 1], PACE[v - 1]];
      case 'pct': return [`${v}%`, `مفيد بنسبة ${v}%`];
      default: return [String(v), String(v)];
    }
  };

  const sliders = Array.from(root.querySelectorAll('[data-slider]'));
  const initSliders = () => {
    sliders.forEach((wrap) => {
      const input = wrap.querySelector('input[type="range"]');
      const out = wrap.querySelector('[data-out]');
      const update = () => {
        const v = Number(input.value);
        const [shown, spoken] = describe(wrap.dataset.kind, v);
        out.textContent = shown;
        input.setAttribute('aria-valuetext', spoken);
        const pct = ((v - Number(input.min)) / (Number(input.max) - Number(input.min))) * 100;
        input.style.setProperty('--cl-survey09-p', `${pct}%`);
      };
      input.addEventListener('input', update);
      update();
    });
  };

  const check = (field) => {
    const el = field.querySelector('textarea');
    let msg = '';
    const len = el.value.trim().length;
    if (el.required && !len) msg = 'أخبرنا من فضلك بما أفادك أكثر.';
    else if (el.minLength > 0 && len && len < el.minLength) msg = `أضف قليلًا: يلزم ${arCount(el.minLength - len, 'حرف واحد', 'حرفان', 'أحرف', 'حرفًا')} إضافية.`;
    const out = field.querySelector('[data-error]');
    if (out) out.textContent = msg;
    field.classList.toggle('is-error', !!msg);
    if (el.required) el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    return !msg;
  };

  const fields = Array.from(form.querySelectorAll('[data-field]'));
  fields.forEach((field) => {
    field.addEventListener('focusout', (e) => {
      if (e.relatedTarget && e.relatedTarget.type === 'submit') return;
      field.dataset.touched = '1';
      check(field);
    });
    field.addEventListener('input', () => { if (field.dataset.touched) check(field); });
  });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = fields.filter((f) => !check(f));
    if (bad.length) {
      live.textContent = bad[0].querySelector('[data-error]').textContent;
      bad[0].querySelector('textarea').focus();
      return;
    }
    const recap = root.querySelector('[data-recap]');
    recap.textContent = '';
    sliders.forEach((wrap) => {
      const dt = document.createElement('dt');
      const dd = document.createElement('dd');
      dt.textContent = wrap.querySelector('label').textContent;
      dd.textContent = wrap.querySelector('[data-out]').textContent;
      recap.append(dt, dd);
    });
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  initSliders();
})();

