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
      tag: 'Detractor · 0–6',
      question: 'Sorry to hear that. What is the biggest thing we got wrong?',
      placeholder: 'e.g. bank feeds keep disconnecting',
      title: 'Thank you for being honest',
      text: 'A product lead reads every low score. If you left your email, expect a reply within two working days.',
    },
    mid: {
      tag: 'Passive · 7–8',
      question: 'What one change would turn this into a 10?',
      placeholder: 'e.g. faster invoice templates',
      title: 'Thanks, noted',
      text: 'Suggestions like yours shape the roadmap we publish every quarter.',
    },
    high: {
      tag: 'Promoter · 9–10',
      question: 'Great to hear! What do you value most about Northwind Ledger?',
      placeholder: 'e.g. month-end close takes an hour now',
      title: 'Thank you, that made our day',
      text: 'We will pass this on to the team. You will see this survey again in about three months.',
    },
  };
  const toneOf = (n) => (n <= 6 ? 'low' : n <= 8 ? 'mid' : 'high');

  const check = (field) => {
    const controls = Array.from(field.querySelectorAll('input, textarea'));
    const bad = controls.find((c) => !c.checkValidity());
    let msg = '';
    if (bad) msg = bad.name === 'score' ? 'Choose a score from 0 to 10.' : 'Enter an email like name@company.com, or leave it empty.';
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
    if (opening || changed) live.textContent = `Follow-up question: ${t.question}`;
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

