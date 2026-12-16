/* حفظ النماذج في جيم — يُضمَّن بعد jeem-page.js في صفحة فيها نموذج إدخال:
   <form data-jeem-form="طلبات_التواصل"> … </form>
   <script src="/js/jeem-page.js"></script><script src="/js/jeem-forms.js"></script>
   عند الإرسال يمنع الإرسال العادي، يتحقق من الحقول، ثم يحفظ الإرسال سجلًا مستقلًا بـ jeem.records(<المجموعة>).add({…})
   (يصير جدولًا في «المصادر» تُبنى عليه لوحة متابعة)، والملفات تُرفع بـ jeem.files(<المجموعة>) ويُحفظ اسمها في السجل.
   اسم كل حقل في السجل = نص تسميته الظاهر (أو السمة data-jeem-field ثم data-field إن وُجدت)، والقيمة = النص الظاهر للخيار المختار لا قيمته
   الداخلية، والأرقام أرقام. سمات اختيارية على النموذج: data-success (رسالة النجاح)، data-keep (لا يُفرَّغ بعد الإرسال).
   حقل باسم يبدأ بـ «_» أو عليه data-jeem-skip لا يُحفظ.
   وضع المراقبة (data-jeem-mode="observe") لنموذج له سكربته الخاص في التحقق وشاشة النجاح: لا يُمنع الإرسال ولا يُتحقق،
   بل تُلتقط القيم لحظة الإرسال ثم تُحفظ حين تظهر شاشة النجاح (data-jeem-success، افتراضيًا [data-success]) أو يختفي النموذج. */
(function () {
  'use strict';
  if (window.jeemForms) return;
  const AR = () => !/^en/i.test(document.documentElement.lang || '');
  const T = (ar, en) => AR() ? ar : en;
  const MSG = {
    sign_in_required: () => T('سجّل الدخول إلى جيم لإرسال هذا النموذج.', 'Sign in to Jeem to submit this form.'),
    forbidden: () => T('ليست لديك صلاحية الإرسال في هذا النموذج.', 'You are not allowed to submit this form.'),
    rate_limited: () => T('أرسلت كثيرًا في وقت قصير — حاول بعد قليل.', 'Too many submissions — please try again shortly.'),
    too_large: () => T('حجم الملف يتجاوز 25 ميجابايت.', 'The file is larger than 25 MB.'),
    bad_type: () => T('نوع الملف غير مسموح.', 'This file type is not allowed.'),
    limit: () => T('بلغ النموذج الحد الأقصى من الإدخالات.', 'This form has reached its submission limit.'),
  };

  function css() {
    if (document.getElementById('jeem-forms-css')) return;
    const s = document.createElement('style'); s.id = 'jeem-forms-css';
    s.textContent = '.jeem-form-status{display:flex;gap:.5rem;align-items:flex-start;margin-top:.875rem;padding:.75rem .875rem;border-radius:8px;font-size:.875rem;line-height:1.5;border:1px solid}'
      + '.jeem-form-status[hidden]{display:none}.jeem-form-status.ok{background:#ecfdf3;border-color:#a6e9c0;color:#0f6b35}'
      + '.jeem-form-status.err{background:#fef2f2;border-color:#f6c4c4;color:#a1281f}.jeem-form-status.busy{background:#f3f6fa;border-color:#d6dee8;color:#3a4a5c}'
      + '.jeem-form-status b{flex:none;font-weight:700}.jeem-form-status button{all:unset;cursor:pointer;text-decoration:underline;margin-inline-start:.5rem}';
    (document.head || document.documentElement).appendChild(s);
  }

  const clean = t => String(t || '').replace(/\s+/g, ' ').replace(/[\s*:：]+$/, '').replace(/(?:\s+|\s*[(（])(optional|اختياري|اختيارية)[)）]?\s*$/i, '').replace(/[\s*:：]+$/, '').trim().slice(0, 100);
  const textOf = el => {
    if (!el) return '';
    const c = el.cloneNode(true);
    c.querySelectorAll('input,select,textarea,button').forEach(x => x.remove());
    return clean(c.textContent);
  };
  const skip = el => el.disabled || el.type === 'hidden' || el.type === 'submit' || el.type === 'button' || el.type === 'reset'
    || el.hasAttribute('data-jeem-skip') || /^_/.test(el.name || '') || el.getAttribute('aria-hidden') === 'true';

  // تسمية حقل مفرد: data-field ← label[for] ← التسمية المحيطة ← placeholder ← الاسم
  function labelOf(form, el) {
    if (el.dataset.jeemField) return clean(el.dataset.jeemField);
    if (el.dataset.field) return clean(el.dataset.field);
    if (el.id) { const l = form.querySelector('label[for="' + CSS.escape(el.id) + '"]'); if (l && textOf(l)) return textOf(l); }
    const wrap = el.closest('label'); if (wrap && textOf(wrap)) return textOf(wrap);
    return clean(el.getAttribute('aria-label') || el.placeholder || el.name || T('حقل', 'Field'));
  }
  // تسمية مجموعة خيارات: data-field على الحاوية ← legend أو أول تسمية في fieldset ← أقرب تسمية سابقة ليست خيارًا
  function groupLabel(form, el) {
    const box = el.closest('[data-field]:not([data-field=""])'); if (box) return clean(box.dataset.field);
    const fs = el.closest('fieldset');
    if (fs) {
      const lg = fs.querySelector(':scope > legend'); if (lg && textOf(lg)) return textOf(lg);
      const first = [...fs.querySelectorAll('label')].find(l => !l.htmlFor && !l.querySelector('input'));
      if (first && textOf(first)) return textOf(first);
    }
    // نصعد من الخيار حتى أربعة مستويات ونبحث في الإخوة السابقين عن نص سؤال لا يحوي حقولًا
    const forOk = n => { if (!n.htmlFor) return true; const t = document.getElementById(n.htmlFor); return !t || t.type === 'radio' || t.type === 'checkbox'; };
    const isQ = n => !n.querySelector('input,select,textarea,button') && forOk(n)
      && (/^(LABEL|LEGEND|H[2-6])$/.test(n.tagName) || (/^(P|SPAN|DIV)$/.test(n.tagName) && textOf(n).length > 1 && textOf(n).length <= 120));
    let node = el.closest('.options,.scale,.check,.rating,.stars') || el.closest('label') || el;
    for (let up = 0; node && node !== form && up < 5; up++, node = node.parentElement) {
      for (let n = node.previousElementSibling; n; n = n.previousElementSibling) if (isQ(n) && textOf(n)) return textOf(n);
    }
    return clean(el.name || T('اختيار', 'Choice'));
  }
  const optionText = (form, el) => {
    const l = (el.id && form.querySelector('label[for="' + CSS.escape(el.id) + '"]')) || el.closest('label');
    return textOf(l) || clean(el.value);
  };
  const num = v => { const s = String(v).replace(/[٠-٩]/g, d => '٠١٢٣٤٥٦٧٨٩'.indexOf(d)).replace(/[,،\s]/g, ''); return /^-?\d+(\.\d+)?$/.test(s) ? +s : null; };
  const unique = (data, key) => { let k = key, i = 2; while (Object.prototype.hasOwnProperty.call(data, k)) k = key.slice(0, 96) + ' (' + (i++) + ')'; return k; };

  // يجمع السجل بترتيب الحقول في الصفحة؛ والملفات تُعاد منفصلة لترفع قبل الحفظ
  function collect(form) {
    const data = {}, files = [], seen = new Set();
    for (const el of form.elements) {
      if (!/^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName) || !el.name && !el.id || skip(el)) continue; // fieldset/output/button ليست حقولًا
      if (el.type === 'radio' || el.type === 'checkbox') {
        const peers = el.name ? [...form.querySelectorAll('input[type="' + el.type + '"][name="' + CSS.escape(el.name) + '"]')] : [el];
        const gid = el.type + ':' + (el.name || el.id); if (seen.has(gid)) continue; seen.add(gid);
        if (el.type === 'checkbox' && peers.length === 1) { // موافقة مفردة
          const key = el.dataset.jeemField ? clean(el.dataset.jeemField) : el.dataset.field ? clean(el.dataset.field) : (peers[0].closest('fieldset,[data-field]:not([data-field=""])') ? groupLabel(form, el) : labelOf(form, el));
          data[unique(data, key)] = el.checked ? T('نعم', 'Yes') : T('لا', 'No'); continue;
        }
        const picked = peers.filter(p => p.checked).map(p => optionText(form, p));
        let v = el.type === 'radio' ? (picked[0] || '') : picked.join(AR() ? '، ' : ', ');
        if (el.type === 'radio' && picked[0] != null && num(picked[0]) != null) v = num(picked[0]);
        data[unique(data, groupLabel(form, el))] = v; continue;
      }
      const key = unique(data, labelOf(form, el));
      if (el.type === 'file') {
        // بعض النماذج ذات السكربت الخاص تفرّغ الحقل فور الاختيار وتحفظ الملفات في قائمتها؛ فنأخذ ما احتفظنا به عند الاختيار
        const list = el.files && el.files.length ? [...el.files] : (el.__jeemKept || []);
        if (list.length) files.push({ key, list }); data[key] = ''; continue;
      }
      if (el.tagName === 'SELECT') {
        const opts = [...el.selectedOptions].filter(o => o.value !== '');
        data[key] = opts.map(o => clean(o.textContent)).join(AR() ? '، ' : ', '); continue;
      }
      const v = el.value.trim();
      data[key] = (el.type === 'number' || el.type === 'range') && v !== '' && num(v) != null ? num(v) : v;
    }
    return { data, files };
  }

  function statusBox(form) {
    let s = form.querySelector(':scope > .jeem-form-status');
    if (!s) {
      s = document.createElement('div'); s.className = 'jeem-form-status'; s.setAttribute('role', 'status'); s.setAttribute('aria-live', 'polite'); s.hidden = true;
      form.appendChild(s);
    }
    return s;
  }
  function show(form, kind, text, again) {
    const s = statusBox(form);
    s.className = 'jeem-form-status ' + kind; s.hidden = false;
    s.innerHTML = '<b aria-hidden="true">' + (kind === 'ok' ? '✓' : kind === 'err' ? '!' : '…') + '</b><span></span>';
    s.querySelector('span').textContent = text;
    if (again) {
      const b = document.createElement('button'); b.type = 'button'; b.textContent = T('إرسال آخر', 'Submit another');
      b.addEventListener('click', () => { s.hidden = true; const f = form.querySelector('input:not([type=hidden]),select,textarea'); if (f) f.focus(); });
      s.querySelector('span').appendChild(b);
    }
  }

  async function submit(form, ev) {
    ev.preventDefault(); ev.stopImmediatePropagation();
    if (document.body.classList.contains('ff-edit-on')) return; // وضع التعديل في المحرر: لا إرسال
    if (form.__jeemBusy) return;
    if (!form.reportValidity()) return;
    if (!window.jeem || !window.jeem.records) { show(form, 'err', T('تعذّر الاتصال بجيم: الملف /js/jeem-page.js غير محمَّل.', 'Cannot reach Jeem: /js/jeem-page.js is not loaded.')); return; }
    const col = form.dataset.jeemForm;
    const btns = [...form.querySelectorAll('button[type=submit],button:not([type]),input[type=submit]')];
    form.__jeemBusy = true; btns.forEach(b => { b.disabled = true; b.setAttribute('aria-busy', 'true'); });
    show(form, 'busy', T('جارٍ الإرسال…', 'Sending…'));
    try {
      const { data, files } = collect(form);
      for (const f of files) {
        const names = [];
        for (const file of f.list) { const up = await window.jeem.files(col).upload(file, { [T('الحقل', 'Field')]: f.key }); names.push(up && up.name || file.name); }
        data[f.key] = names.join(AR() ? '، ' : ', ');
      }
      await window.jeem.records(col).add(data);
      show(form, 'ok', form.dataset.success || T('تم الإرسال بنجاح. شكرًا لك!', 'Submitted successfully. Thank you!'), true);
      if (!form.hasAttribute('data-keep')) form.reset();
      form.dispatchEvent(new CustomEvent('jeem:submitted', { bubbles: true, detail: { collection: col, data } }));
    } catch (e) {
      show(form, 'err', (MSG[e && e.code] ? MSG[e.code]() : (e && e.message)) || T('تعذّر الإرسال، حاول مرة أخرى.', 'Could not submit — please try again.'));
    } finally {
      form.__jeemBusy = false; btns.forEach(b => { b.disabled = false; b.removeAttribute('aria-busy'); });
    }
  }

  const shown = el => !!el && el.isConnected && !el.closest('[hidden]') && el.getClientRects().length > 0;

  // يحفظ لقطة القيم بعد أن يعلن سكربت النموذج نجاحه؛ الخطأ يظهر في شاشة النجاح أو بعد النموذج
  async function save(form, snap, where) {
    const col = form.dataset.jeemForm;
    const box = where || form;
    try {
      if (!window.jeem || !window.jeem.records) throw new Error(T('تعذّر الاتصال بجيم: الملف /js/jeem-page.js غير محمَّل.', 'Cannot reach Jeem: /js/jeem-page.js is not loaded.'));
      const { data, files } = snap;
      for (const f of files) {
        const names = [];
        for (const file of f.list) { const up = await window.jeem.files(col).upload(file, { [T('الحقل', 'Field')]: f.key }); names.push(up && up.name || file.name); }
        data[f.key] = names.join(AR() ? '، ' : ', ');
      }
      await window.jeem.records(col).add(data);
      forgetKept(form);
      const old = box.querySelector(':scope > .jeem-form-status'); if (old) old.hidden = true;
      form.dispatchEvent(new CustomEvent('jeem:submitted', { bubbles: true, detail: { collection: col, data } }));
    } catch (e) {
      show(box, 'err', (MSG[e && e.code] ? MSG[e.code]() : (e && e.message)) || T('تعذّر حفظ الإرسال، حاول مرة أخرى.', 'Could not save the submission — please try again.'));
    }
  }
  // الملفات المختارة تُحفظ لحظة الاختيار (قبل أن يفرّغ سكربت النموذج الحقل)؛ بالحقل أو بالسحب والإفلات
  const fileInputs = form => [...form.querySelectorAll('input[type=file]')];
  function keep(el, incoming) {
    if (!el || !incoming || !incoming.length) return;
    const kept = el.__jeemKept || (el.__jeemKept = []);
    for (const f of incoming) if (!kept.some(k => k.name === f.name && k.size === f.size)) kept.push(f);
  }
  function forgetKept(form) { fileInputs(form).forEach(el => { el.__jeemKept = []; }); }
  function trackFiles(form) {
    form.addEventListener('change', e => { const el = e.target; if (el && el.type === 'file') keep(el, el.files); }, true);
    form.addEventListener('drop', e => {
      const fl = e.dataTransfer && e.dataTransfer.files; if (!fl || !fl.length) return;
      const inputs = fileInputs(form); if (!inputs.length) return;
      // أقرب حقل ملف إلى منطقة الإفلات
      let el = null; for (let n = e.target; n && n !== form.parentNode && !el; n = n.parentNode) el = n.querySelector && n.querySelector('input[type=file]');
      keep(el || inputs[0], fl);
    }, true);
    form.addEventListener('reset', () => forgetKept(form));
  }
  function observe(form) {
    trackFiles(form);
    const sel = form.dataset.jeemSuccess || '[data-success]';
    const root = form.closest('section,main,body') || document.body;
    form.addEventListener('submit', () => {
      if (document.body.classList.contains('ff-edit-on')) return;
      const snap = collect(form), id = (form.__jeemTry = (form.__jeemTry || 0) + 1), t0 = Date.now();
      const tick = () => {
        if (form.__jeemTry !== id) return; // إرسال أحدث يحل محله (نماذج متعددة الخطوات)
        const ok = [...root.querySelectorAll(sel)].find(shown);
        if (ok || !shown(form)) { form.__jeemTry = 0; save(form, snap, ok || form.parentElement); return; }
        if (Date.now() - t0 < 6000) setTimeout(tick, 120);
      };
      setTimeout(tick, 60);
    }, true);
  }

  function bind(form) {
    if (!form || form.__jeemBound || !form.dataset.jeemForm) return;
    form.__jeemBound = true; css();
    if (form.dataset.jeemMode === 'observe') { observe(form); return; }
    form.removeAttribute('action'); form.setAttribute('novalidate', ''); // التحقق بـ reportValidity عند الإرسال
    form.addEventListener('submit', ev => submit(form, ev));
  }
  function bindAll() { document.querySelectorAll('form[data-jeem-form]').forEach(bind); }

  window.jeemForms = { bind, bindAll, collect };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bindAll); else bindAll();
})();
