/*!
 * newsletter-form-08 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-newsletter08');
  if (!root) return;

  const $ = (sel) => root.querySelector(sel);
  const form = $('[data-form]');
  const formView = $('[data-view="form"]');
  const done = $('[data-view="done"]');
  const heading = $('[data-done-heading]');
  const summary = $('[data-summary]');
  const submit = $('[data-submit]');
  const live = $('[data-live]');
  const group = $('[data-group]');
  const back = $('[data-back]');
  if (!form || !formView || !done || !group) return;

  const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const fields = Array.from(form.querySelectorAll('[data-validate]'));
  const radios = Array.from(group.querySelectorAll('input[type="radio"]'));
  const touched = new Set();

  const announce = (msg) => { if (live) live.textContent = msg; };
  const errorFor = (id) => root.querySelector(`[data-error-for="${id}"]`);

  
  const messageFor = (el) => {
    const v = el.value.trim();
    if (el.type === 'email') {
      if (!v) return 'Enter your email address.';
      if (el.validity.typeMismatch || !EMAIL_RE.test(v)) return 'Enter a full email address, like ada@example.com.';
      return '';
    }
    if (!v) return 'Tell us what to call you.';
    if (v.length < Number(el.minLength || 2)) return 'Use at least 2 characters.';
    return '';
  };

  const setError = (el, target, msg) => {
    const err = errorFor(target.id);
    if (err) { err.textContent = msg; err.hidden = !msg; }
    target.classList.toggle('is-error', !!msg);
    if (msg) el.setAttribute('aria-invalid', 'true');
    else el.removeAttribute('aria-invalid');
  };

  const checkField = (el) => { const msg = messageFor(el); setError(el, el, msg); return msg; };

  const checkGroup = () => {
    const ok = radios.some((r) => r.checked);
    const msg = ok ? '' : 'Pick how often you would like to hear from us.';
    setError(radios[0], group, msg);
    radios.forEach((r) => { if (msg) r.setAttribute('aria-invalid', 'true'); else r.removeAttribute('aria-invalid'); });
    return msg;
  };

  const initValidation = () => {
    fields.forEach((el) => {
      el.addEventListener('input', () => {
        touched.add(el);
        if (el.classList.contains('is-error')) checkField(el);
      });
      el.addEventListener('blur', () => { if (touched.has(el)) checkField(el); });
    });
    radios.forEach((r) => r.addEventListener('change', () => {
      if (group.classList.contains('is-error')) checkGroup();
    }));
  };

  
  const values = () => {
    const data = new FormData(form);
    return {
      name: String(data.get('first_name') || '').trim(),
      email: String(data.get('email') || '').trim(),
      frequency: String(data.get('frequency') || ''),
      format: String(data.get('format') || 'HTML'),
    };
  };

  const describeFrequency = (f) => ({
    Daily: 'Daily, weekdays at 7am',
    Weekly: 'Weekly, the Sunday digest',
    Monthly: 'Monthly, first Friday',
  }[f] || f);

  const showDone = (v) => {
    root.querySelector('[data-echo="name"]').textContent = v.name;
    root.querySelector('[data-echo="email"]').textContent = v.email;
    root.querySelector('[data-echo="frequency"]').textContent = describeFrequency(v.frequency);
    root.querySelector('[data-echo="format"]').textContent = v.format;
    formView.hidden = true;
    done.hidden = false;
    heading.focus();
    announce(`Subscribed, ${v.name}. ${v.frequency} issues will go to ${v.email}.`);
  };

  const initSubmit = () => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      if (submit.getAttribute('aria-busy') === 'true') return;
      fields.forEach((el) => touched.add(el));
      const bad = [];
      fields.forEach((el) => { if (checkField(el)) bad.push(el); });
      if (checkGroup()) bad.push(radios[0]);
      if (bad.length) {
        const n = bad.length;
        summary.textContent = `Please fix ${n} ${n === 1 ? 'thing' : 'things'} before subscribing.`;
        summary.hidden = false;
        bad[0].focus();
        return;
      }
      summary.hidden = true;
      summary.textContent = '';
      submit.setAttribute('aria-busy', 'true');
      submit.disabled = true;
      submit.textContent = 'Saving your choices…';
      setTimeout(() => {
        submit.removeAttribute('aria-busy');
        submit.disabled = false;
        submit.textContent = 'Start my subscription';
        showDone(values());
      }, 450);
    });
  };

  const initBack = () => {
    if (!back) return;
    back.addEventListener('click', () => {
      done.hidden = true;
      formView.hidden = false;
      const checked = radios.find((r) => r.checked) || radios[0];
      checked.focus();
      announce('Your details are still filled in. Change anything and subscribe again.');
    });
  };

  initValidation();
  initSubmit();
  initBack();
})();

