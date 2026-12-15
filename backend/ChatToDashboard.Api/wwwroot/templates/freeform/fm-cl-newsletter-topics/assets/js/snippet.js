/*!
 * newsletter-form-03 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-newsletter03');
  if (!root) return;

  const form = root.querySelector('[data-form]');
  const email = root.querySelector('input[type="email"]');
  const all = root.querySelector('[data-all]');
  const boxes = Array.from(root.querySelectorAll('input[name="topics"]'));
  const topicsSet = root.querySelector('[data-topics]');
  const topicsError = root.querySelector('[data-topics-error]');
  const emailError = root.querySelector('[data-email-error]');
  const success = root.querySelector('[data-success]');
  const submit = root.querySelector('[data-submit]');
  const live = root.querySelector('[data-live]');
  if (!form || !email || !boxes.length || !success || !submit) return;

  let touched = false;
  let submitted = false;

  const announce = (msg) => {
    if (!live) return;
    live.textContent = '';
    window.setTimeout(() => { live.textContent = msg; }, 50);
  };
  const checked = () => boxes.filter((b) => b.checked);

  const setError = (el, field, msg) => {
    el.textContent = msg;
    el.hidden = !msg;
    if (msg) field.setAttribute('aria-invalid', 'true');
    else field.removeAttribute('aria-invalid');
  };

  const validateTopics = () => {
    const ok = checked().length > 0;
    setError(topicsError, topicsSet, ok ? '' : 'Choose at least one topic so we know what to send.');
    topicsSet.removeAttribute('aria-invalid');
    root.classList.toggle('is-topics-error', !ok);
    return ok;
  };

  const validateEmail = () => {
    email.value = email.value.trim();
    let msg = '';
    if (email.validity.valueMissing) msg = 'Enter the email address to send these to.';
    else if (email.validity.typeMismatch) msg = 'Check the email address, it should look like alex@example.com.';
    setError(emailError, email, msg);
    return !msg;
  };

  function syncTiles() {
    const n = checked().length;
    boxes.forEach((b) => b.closest('label').classList.toggle('is-selected', b.checked));
    if (all) {
      all.checked = n === boxes.length;
      all.indeterminate = n > 0 && n < boxes.length;
    }
    const count = root.querySelector('[data-count]');
    if (count) count.textContent = `${n} of ${boxes.length} selected`;
    const freq = root.querySelector('[data-freq-text]');
    if (freq) {
      const perMonth = checked().reduce((sum, b) => sum + Number(b.dataset.freq || 0), 0);
      freq.textContent = n === 0 ? 'No topics picked yet.'
        : `About ${perMonth} ${perMonth === 1 ? 'email' : 'emails'} a month.`;
    }
  }

  function initTopics() {
    boxes.forEach((b) => b.addEventListener('change', () => {
      syncTiles();
      if (submitted) validateTopics();
    }));
    if (all) {
      all.addEventListener('change', () => {
        boxes.forEach((b) => { b.checked = all.checked; });
        syncTiles();
        if (submitted) validateTopics();
        announce(all.checked ? `All ${boxes.length} topics selected.` : 'All topics cleared.');
      });
    }
    syncTiles();
  }

  function initEmail() {
    email.addEventListener('blur', () => {
      if (email.value.trim()) touched = true;
      if (touched) validateEmail();
    });
    email.addEventListener('input', () => {
      if (touched && email.hasAttribute('aria-invalid')) validateEmail();
    });
  }

  function initSubmit() {
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      submitted = true;
      touched = true;
      const topicsOk = validateTopics();
      const emailOk = validateEmail();
      if (!topicsOk || !emailOk) {
        const msgs = [];
        if (!topicsOk) msgs.push(topicsError.textContent);
        if (!emailOk) msgs.push(emailError.textContent);
        announce(msgs.join(' '));
        (topicsOk ? email : boxes[0]).focus();
        return;
      }
      submit.disabled = true;
      submit.setAttribute('aria-busy', 'true');
      submit.textContent = 'Saving…';
      window.setTimeout(() => {
        submit.disabled = false;
        submit.removeAttribute('aria-busy');
        submit.textContent = 'Save my preferences';
        const list = root.querySelector('[data-chosen]');
        list.textContent = '';
        checked().forEach((b) => {
          const li = document.createElement('li');
          li.textContent = b.value;
          li.style.setProperty('--cl-newsletter03-tint', b.closest('label').style.getPropertyValue('--cl-newsletter03-tint'));
          list.appendChild(li);
        });
        root.querySelector('[data-echo]').textContent = email.value;
        form.hidden = true;
        success.hidden = false;
        success.focus();
        announce(`Preferences saved for ${email.value}: ${checked().map((b) => b.value).join(', ')}.`);
      }, 450);
    });
  }

  function initBack() {
    const back = root.querySelector('[data-back]');
    if (!back) return;
    back.addEventListener('click', () => {
      success.hidden = true;
      form.hidden = false;
      boxes[0].focus();
    });
  }

  initTopics();
  initEmail();
  initSubmit();
  initBack();
})();

