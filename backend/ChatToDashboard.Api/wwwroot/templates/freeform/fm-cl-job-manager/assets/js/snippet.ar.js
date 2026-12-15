/*!
 * job-application-form-10 - Colorlib. No jQuery, no framework.
 * Behaviours: select-font-settle, own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';
  const arN = (n, one, two, few, many) => n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`;

  const root = document.querySelector('.cl-jobapp10');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  const status = root.querySelector('[data-status]');
  const statusText = root.querySelector('[data-status-text]');
  const restored = root.querySelector('[data-restored]');
  const restoredText = root.querySelector('[data-restored-text]');
  if (!form || !done) return;

  const KEY = 'cl-jobapp10-draft';
  const SYMBOL = { EUR: '€', GBP: '£', USD: '$', CHF: 'CHF ' };
  const time = (d) => d.toLocaleTimeString('ar-EG-u-nu-latn', { hour: '2-digit', minute: '2-digit' });
  const day = (d) => d.toLocaleDateString('ar-EG-u-nu-latn', { day: 'numeric', month: 'short' });

  
  const store = {
    get() { try { return JSON.parse(window.localStorage.getItem(KEY) || 'null'); } catch (e) { return null; } },
    set(v) { try { window.localStorage.setItem(KEY, JSON.stringify(v)); return true; } catch (e) { return false; } },
    clear() { try { window.localStorage.removeItem(KEY); } catch (e) {  } },
  };

  const setStatus = (text, state) => {
    statusText.textContent = text;
    status.classList.toggle('is-saved', state === 'saved');
    status.classList.toggle('is-dirty', state === 'dirty');
  };

  const serialize = () => {
    const data = {};
    Array.from(form.elements).forEach((el) => {
      if (!el.name) return;
      if (el.type === 'radio') { if (el.checked) data[el.name] = el.value; } else data[el.name] = el.value;
    });
    return data;
  };

  const fill = (data) => {
    Object.keys(data).forEach((name) => {
      const els = form.querySelectorAll(`[name="${name}"]`);
      els.forEach((el) => {
        if (el.type === 'radio') el.checked = el.value === data[name];
        else el.value = data[name];
      });
    });
    updateNotes();
    updateSalaryHint();
  };

  
  const amountOf = (v) => Number(String(v).replace(/[^\d]/g, ''));

  const messageFor = (field) => {
    if (field.hasAttribute('data-group')) return field.querySelector('input:checked') ? '' : field.dataset.msg;
    if (field.hasAttribute('data-salary')) {
      const raw = field.querySelector('[data-amount]').value.trim();
      if (!raw) return field.dataset.msg;
      if (/[^\d,.\s]/.test(raw)) return 'استخدم الأرقام فقط، مثل 95,000.';
      const n = amountOf(raw);
      if (n < 10000 || n > 1000000) return 'أدخل مبلغًا سنويًا بين 10,000 و1,000,000.';
      return '';
    }
    const el = field.querySelector('input, select');
    const val = el.value.trim();
    if (el.required && !val) return el.dataset.msg;
    if (el.type === 'email' && val && el.validity.typeMismatch) return 'أدخل بريدًا مثل name@example.com.';
    return '';
  };

  const check = (field) => {
    const msg = messageFor(field);
    field.querySelector('[data-error]').textContent = msg;
    field.classList.toggle('is-error', !!msg);
    field.querySelectorAll('input:not([type="hidden"])').forEach((c) => c.setAttribute('aria-invalid', msg ? 'true' : 'false'));
    const sel = field.querySelector('select[required]');
    if (sel) sel.setAttribute('aria-invalid', msg ? 'true' : 'false');
    return !msg;
  };

  const fields = Array.from(form.querySelectorAll('[data-field]'));
  fields.forEach((field) => {
    const choice = field.hasAttribute('data-group');
    field.addEventListener('input', (e) => {
      field.dataset.dirty = '1';
      if (!choice && e.target.tagName !== 'SELECT' && field.classList.contains('is-error')) check(field);
    });
    field.addEventListener('change', (e) => { if (choice || e.target.tagName === 'SELECT') { if (field.classList.contains('is-error') || e.target.required) check(field); } });
    field.addEventListener('focusout', (e) => {
      const to = e.relatedTarget;
      if (choice || !field.dataset.dirty || field.contains(to) || (to && (to.type === 'submit' || to.hasAttribute('data-save')))) return;
      check(field);
    });
  });

  
  const updateNotes = () => {
    const note = form.querySelector('[data-note="years5"]');
    note.hidden = !(form.elements.years5.value === 'No');
  };
  form.querySelectorAll('input[name="years5"]').forEach((r) => r.addEventListener('change', updateNotes));

  
  const amount = form.querySelector('[data-amount]');
  const currency = form.querySelector('[data-currency]');
  const hint = form.querySelector('[data-salary-hint]');
  const updateSalaryHint = () => {
    const sym = SYMBOL[currency.value] || '';
    const n = amountOf(amount.value);
    if (currency.value === 'EUR') hint.textContent = `النطاق المعلن €92,000–€110,000${n ? ` · أدخلت €${n.toLocaleString('en-GB')}` : ''}.`;
    else hint.textContent = n ? `أدخلت ${sym}${n.toLocaleString('en-GB')} سنويًا.` : `أدخل المبلغ بعملة ${currency.value}. النطاق المعلن باليورو.`;
  };
  amount.addEventListener('blur', () => {
    const n = amountOf(amount.value);
    if (n && !/[^\d,.\s]/.test(amount.value)) amount.value = n.toLocaleString('en-GB');
    updateSalaryHint();
  });
  amount.addEventListener('input', updateSalaryHint);
  currency.addEventListener('change', updateSalaryHint);

  
  form.addEventListener('input', () => setStatus('تغييرات غير محفوظة', 'dirty'));
  form.addEventListener('change', () => setStatus('تغييرات غير محفوظة', 'dirty'));

  const saveBtn = form.querySelector('[data-save]');
  saveBtn.addEventListener('click', () => {
    const now = new Date();
    if (store.set({ v: 1, savedAt: now.toISOString(), data: serialize() })) {
      setStatus(`حُفظت المسودة في ${time(now)}`, 'saved');
      live.textContent = '';
    } else {
      setStatus('تعذّر الحفظ', 'dirty');
      live.textContent = 'منع متصفحك حفظ المسودة. إجاباتك ما زالت في الصفحة.';
    }
  });

  root.querySelector('[data-discard]').addEventListener('click', () => {
    store.clear();
    form.reset();
    fields.forEach((f) => { f.classList.remove('is-error'); const out = f.querySelector('[data-error]'); if (out) out.textContent = ''; });
    updateNotes();
    updateSalaryHint();
    restored.hidden = true;
    setStatus('حُذفت المسودة', null);
    form.elements.name.focus();
  });

  const draft = store.get();
  if (draft && draft.data) {
    fill(draft.data);
    const at = new Date(draft.savedAt);
    const when = Number.isNaN(at.getTime()) ? 'وقت سابق' : `${day(at)} الساعة ${time(at)}`;
    restoredText.textContent = `استعدنا إجاباتك المحفوظة في ${when} كما تركتها.`;
    restored.hidden = false;
    setStatus(`حُفظت المسودة في ${Number.isNaN(at.getTime()) ? '' : time(at)}`.trim(), 'saved');
  }

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = fields.filter((f) => !check(f));
    if (bad.length) {
      live.textContent = `${arN(bad.length, 'إجابة واحدة تحتاج', 'إجابتان تحتاجان', 'إجابات تحتاج', 'إجابة تحتاج')} إلى مراجعة. مسودتك ما زالت محفوظة.`;
      bad[0].querySelector('input, select').focus();
      return;
    }
    store.clear();
    const sym = SYMBOL[currency.value] || '';
    root.querySelector('[data-done-text]').textContent =
      `شكرًا يا ${form.elements.name.value.trim().split(/\s+/)[0]}. سجّلنا الراتب المتوقع ${sym}${amountOf(amount.value).toLocaleString('en-GB')} ومدة الإشعار: ${form.elements.notice.value.toLowerCase()}. حُذفت مسودتك المحفوظة من هذا المتصفح.`;
    setStatus('أُرسل الطلب', 'saved');
    restored.hidden = true;
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });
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
