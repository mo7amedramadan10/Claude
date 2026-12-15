/*!
 * newsletter-form-08 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';
  const arN = (n, one, two, few, many) => n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`;
  const FREQ_AR = { Daily: 'اليومية', Weekly: 'الأسبوعية', Monthly: 'الشهرية' };
  const FORMAT_AR = { HTML: 'HTML', 'Plain text': 'نص عادي' };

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
      if (!v) return 'أدخل بريدك الإلكتروني.';
      if (el.validity.typeMismatch || !EMAIL_RE.test(v)) return 'أدخل بريدًا إلكترونيًا كاملًا، مثل ada@example.com.';
      return '';
    }
    if (!v) return 'أخبرنا بالاسم الذي نناديك به.';
    if (v.length < Number(el.minLength || 2)) return 'استخدم حرفين على الأقل.';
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
    const msg = ok ? '' : 'اختر عدد مرات وصول رسائلنا إليك.';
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
    Daily: 'يوميًا، أيام العمل الساعة 7 صباحًا',
    Weekly: 'أسبوعيًا، ملخص يوم الأحد',
    Monthly: 'شهريًا، أول جمعة من الشهر',
  }[f] || f);

  const showDone = (v) => {
    root.querySelector('[data-echo="name"]').textContent = v.name;
    root.querySelector('[data-echo="email"]').textContent = v.email;
    root.querySelector('[data-echo="frequency"]').textContent = describeFrequency(v.frequency);
    root.querySelector('[data-echo="format"]').textContent = FORMAT_AR[v.format] || v.format;
    formView.hidden = true;
    done.hidden = false;
    heading.focus();
    announce(`تم الاشتراك يا ${v.name}. سترسل الأعداد ${FREQ_AR[v.frequency] || v.frequency} إلى ${v.email}.`);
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
        summary.textContent = `يُرجى تصحيح ${arN(n, 'أمر واحد', 'أمرين', 'أمور', 'أمرًا')} قبل الاشتراك.`;
        summary.hidden = false;
        bad[0].focus();
        return;
      }
      summary.hidden = true;
      summary.textContent = '';
      submit.setAttribute('aria-busy', 'true');
      submit.disabled = true;
      submit.textContent = 'جارٍ حفظ اختياراتك…';
      setTimeout(() => {
        submit.removeAttribute('aria-busy');
        submit.disabled = false;
        submit.textContent = 'ابدأ اشتراكي';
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
      announce('بياناتك ما زالت معبأة. غيّر ما تشاء واشترك مجددًا.');
    });
  };

  initValidation();
  initSubmit();
  initBack();
})();

