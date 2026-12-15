/*!
 * survey-form-07 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-survey07');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const field = root.querySelector('[data-field]');
  const error = root.querySelector('[data-error]');
  const results = root.querySelector('[data-success]');
  const bars = root.querySelector('[data-bars]');
  const total = root.querySelector('[data-total]');
  const live = root.querySelector('[data-live]');
  if (!form || !results || !bars) return;

  
  const COUNTS = { calendar: 402, share: 511, voice: 213, web: 157 };
  const fmt = (n) => n.toLocaleString('en-US');
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const setError = (msg) => {
    error.textContent = msg;
    field.classList.toggle('is-error', !!msg);
    form.querySelectorAll('input[name="vote"]').forEach((r) => r.setAttribute('aria-invalid', msg ? 'true' : 'false'));
  };

  form.addEventListener('change', () => { if (field.classList.contains('is-error')) setError(''); });

  const render = (choice) => {
    const counts = Object.assign({}, COUNTS);
    counts[choice] += 1;
    const sum = Object.values(counts).reduce((a, b) => a + b, 0);
    const lead = Object.keys(counts).reduce((a, b) => (counts[b] > counts[a] ? b : a));
    bars.textContent = '';
    const fills = [];
    form.querySelectorAll('input[name="vote"]').forEach((input) => {
      const key = input.value;
      const label = input.closest('label').querySelector('.cl-survey07__opt-text').textContent;
      const pct = Math.round((counts[key] / sum) * 100);
      const li = document.createElement('li');
      li.className = 'cl-survey07__bar-row';
      li.dataset.key = key;
      if (key === lead) li.classList.add('is-lead');
      if (key === choice) li.classList.add('is-mine');
      li.innerHTML =
        '<div class="cl-survey07__row-head"><span class="cl-survey07__name"></span><span class="cl-survey07__pct"></span></div>' +
        '<div class="cl-survey07__track" aria-hidden="true"><span class="cl-survey07__fill"></span></div>' +
        '<div class="cl-survey07__votes"></div>';
      li.querySelector('.cl-survey07__name').textContent = label;
      if (key === choice) {
        const mine = document.createElement('span');
        mine.className = 'cl-survey07__mine';
        mine.textContent = 'Your vote';
        li.querySelector('.cl-survey07__name').append(mine);
      }
      li.querySelector('.cl-survey07__pct').textContent = `${pct}%`;
      li.querySelector('.cl-survey07__votes').textContent = `${fmt(counts[key])} votes`;
      const fill = li.querySelector('.cl-survey07__fill');
      fills.push([fill, pct]);
      bars.append(li);
    });
    total.textContent = `${fmt(sum)} votes · Your submission is saved securely.`;
    
    const grow = () => fills.forEach(([f, p]) => { f.style.width = `${p}%`; });
    if (reduce) grow(); else requestAnimationFrame(() => requestAnimationFrame(grow));
    return Math.round((counts[choice] / sum) * 100);
  };

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const choice = form.elements.vote.value;
    if (!choice) {
      setError('Choose one option, then vote.');
      live.textContent = 'Choose one option, then vote.';
      form.querySelector('input[name="vote"]').focus();
      return;
    }
    const pct = render(choice);
    form.hidden = true;
    results.hidden = false;
    results.focus();
    live.textContent = `Vote counted. Your choice has ${pct}% of the votes.`;
  });
})();

