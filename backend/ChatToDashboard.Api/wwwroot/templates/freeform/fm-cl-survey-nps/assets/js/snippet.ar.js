/*!
 * survey-form-02 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-survey02');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const follow = root.querySelector('[data-follow]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !follow || !done) return;

  
  const TONES = {
    low: {
      tag: 'منتقد · 0–6',
      question: 'يؤسفنا ذلك. ما أكبر خطأ وقعنا فيه؟',
      placeholder: 'مثلًا: الربط مع البنك ينقطع باستمرار',
      title: 'شكرًا على صراحتك',
      text: 'يطّلع مسؤول المنتج على كل تقييم منخفض. إن تركت بريدك فتوقّع ردًا خلال يومي عمل.',
    },
    mid: {
      tag: 'محايد · 7–8',
      question: 'ما التغيير الواحد الذي يجعل تقييمك 10؟',
      placeholder: 'مثلًا: قوالب فواتير أسرع',
      title: 'شكرًا، سجّلنا ذلك',
      text: 'اقتراحات مثل اقتراحك تشكّل خطة التطوير التي ننشرها كل ربع سنة.',
    },
    high: {
      tag: 'مروّج · 9–10',
      question: 'يسعدنا ذلك! ما أكثر ما تقدّره في Northwind Ledger؟',
      placeholder: 'مثلًا: إقفال نهاية الشهر صار يستغرق ساعة',
      title: 'شكرًا، أسعدتنا كثيرًا',
      text: 'سننقل هذا إلى الفريق. سيظهر لك هذا الاستبيان مجددًا بعد نحو ثلاثة أشهر.',
    },
  };
  const toneOf = (n) => (n <= 6 ? 'low' : n <= 8 ? 'mid' : 'high');

  const check = (field) => {
    const controls = Array.from(field.querySelectorAll('input, textarea'));
    const bad = controls.find((c) => !c.checkValidity());
    let msg = '';
    if (bad) msg = bad.name === 'score' ? 'اختر درجة من 0 إلى 10.' : 'أدخل بريدًا مثل name@company.com، أو اتركه فارغًا.';
    const out = field.querySelector('[data-error]');
    if (out) out.textContent = msg;
    field.classList.toggle('is-error', !!bad);
    controls.forEach((c) => { if (c.type !== 'textarea' && c.tagName !== 'TEXTAREA') c.setAttribute('aria-invalid', bad ? 'true' : 'false'); });
    return !bad;
  };

  const setTone = (score) => {
    const key = toneOf(score);
    const t = TONES[key];
    const changed = root.dataset.tone !== key;
    root.dataset.tone = key;
    follow.querySelector('[data-tag]').textContent = t.tag;
    follow.querySelector('[data-question]').textContent = t.question;
    follow.querySelector('[data-answer]').placeholder = t.placeholder;
    const opening = follow.hidden;
    follow.hidden = false;
    if (opening || changed) live.textContent = `سؤال المتابعة: ${t.question}`;
  };

  const fields = Array.from(form.querySelectorAll('[data-field]'));
  fields.forEach((field) => {
    field.addEventListener('focusin', () => { field.dataset.touched = '1'; });
    field.addEventListener('focusout', (e) => {
      if (!field.contains(e.relatedTarget) && !(e.relatedTarget && e.relatedTarget.type === 'submit') && field.dataset.touched && !field.querySelector('[type="radio"]')) check(field);
    });
  });

  form.addEventListener('change', (e) => {
    if (e.target.name === 'score') {
      check(e.target.closest('[data-field]'));
      setTone(Number(e.target.value));
    }
  });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = fields.filter((f) => !f.closest('[hidden]') && !check(f));
    if (bad.length) {
      live.textContent = bad[0].querySelector('[data-error]').textContent;
      const first = bad[0].querySelector('input, textarea');
      if (first) first.focus();
      return;
    }
    const score = Number(form.elements.score.value);
    const t = TONES[toneOf(score)];
    root.querySelector('[data-done-score]').textContent = String(score);
    root.querySelector('[data-done-title]').textContent = t.title;
    root.querySelector('[data-done-text]').textContent = t.text;
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });
})();

