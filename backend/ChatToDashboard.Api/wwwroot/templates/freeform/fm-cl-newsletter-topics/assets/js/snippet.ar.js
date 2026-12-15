/*!
 * newsletter-form-03 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';
  const arN = (n, one, two, few, many) => n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`;
  const TOPIC_AR = { 'Product updates': 'تحديثات المنتج', 'Design tips': 'نصائح التصميم', 'Case studies': 'دراسات الحالة', 'Events & webinars': 'الفعاليات والندوات الإلكترونية', 'Job board': 'لوحة الوظائف', 'Freebies & resources': 'موارد ومواد مجانية' };
  const topicAr = (b) => TOPIC_AR[b.value] || b.value;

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
    setError(topicsError, topicsSet, ok ? '' : 'اختر موضوعًا واحدًا على الأقل لنعرف ما نرسله.');
    topicsSet.removeAttribute('aria-invalid');
    root.classList.toggle('is-topics-error', !ok);
    return ok;
  };

  const validateEmail = () => {
    email.value = email.value.trim();
    let msg = '';
    if (email.validity.valueMissing) msg = 'أدخل البريد الإلكتروني الذي نرسل إليه.';
    else if (email.validity.typeMismatch) msg = 'تحقّق من البريد الإلكتروني، يجب أن يكون مثل alex@example.com.';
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
    if (count) count.textContent = `${n} من ${boxes.length} محدد`;
    const freq = root.querySelector('[data-freq-text]');
    if (freq) {
      const perMonth = checked().reduce((sum, b) => sum + Number(b.dataset.freq || 0), 0);
      freq.textContent = n === 0 ? 'لم تختر أي موضوع بعد.'
        : `نحو ${arN(perMonth, 'رسالة واحدة', 'رسالتين', 'رسائل', 'رسالة')} شهريًا.`;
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
        announce(all.checked ? `حُددت كل المواضيع (${boxes.length}).` : 'أُلغي تحديد كل المواضيع.');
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
      submit.textContent = 'جارٍ الحفظ…';
      window.setTimeout(() => {
        submit.disabled = false;
        submit.removeAttribute('aria-busy');
        submit.textContent = 'احفظ تفضيلاتي';
        const list = root.querySelector('[data-chosen]');
        list.textContent = '';
        checked().forEach((b) => {
          const li = document.createElement('li');
          li.textContent = topicAr(b);
          li.style.setProperty('--cl-newsletter03-tint', b.closest('label').style.getPropertyValue('--cl-newsletter03-tint'));
          list.appendChild(li);
        });
        root.querySelector('[data-echo]').textContent = email.value;
        form.hidden = true;
        success.hidden = false;
        success.focus();
        announce(`حُفظت تفضيلات ${email.value}: ${checked().map(topicAr).join('، ')}.`);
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

