/*!
 * survey-form-06 - Colorlib. No jQuery, no framework.
 * Behaviours: select-font-settle, own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const arCount = (n, one, two, few, many) => (n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`);

  const root = document.querySelector('.cl-survey06');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  const answered = root.querySelector('[data-answered]');
  if (!form || !done) return;

  const items = Array.from(form.querySelectorAll('.cl-survey06__item'));

  const setError = (field, msg) => {
    const out = field.querySelector('[data-error]');
    if (out) out.textContent = msg;
    field.classList.toggle('is-error', !!msg);
    field.querySelectorAll('input, select').forEach((c) => c.setAttribute('aria-invalid', msg ? 'true' : 'false'));
    return !msg;
  };

  const checkItem = (item) => setError(item, item.querySelector('input:checked') ? '' : 'اختر نقطة على المقياس، من «لا أوافق بشدة» إلى «أوافق بشدة».');
  const checkWho = (field) => {
    const el = field.querySelector('[data-who-input]');
    if (!el.required || el.value.trim()) return setError(field, '');
    return setError(field, el.tagName === 'SELECT' ? 'اختر فريقك، أو أعد تفعيل الإجابة دون اسم.' : 'أدخل اسمك، أو أعد تفعيل الإجابة دون اسم.');
  };

  const updateCount = () => {
    const n = items.filter((i) => i.querySelector('input:checked')).length;
    answered.textContent = `أُجيب عن ${n} من ${items.length}`;
  };

  
  const initSwitch = () => {
    const sw = root.querySelector('[data-anon]');
    const who = root.querySelector('[data-who]');
    const note = root.querySelector('[data-anon-note]');
    if (!sw || !who) return;
    sw.addEventListener('click', () => {
      const on = sw.getAttribute('aria-checked') !== 'true';
      sw.setAttribute('aria-checked', on ? 'true' : 'false');
      who.hidden = on;
      note.textContent = on ? 'لا يُسجَّل اسمك ولا فريقك.' : 'سيظهر اسمك وفريقك لقائد فريقك.';
      who.querySelectorAll('[data-who-input]').forEach((el) => {
        el.required = !on;
        if (on) setError(el.closest('[data-field]'), '');
      });
    });
    who.querySelectorAll('[data-field]').forEach((field) => {
      field.addEventListener('focusout', (e) => {
        if (e.relatedTarget && e.relatedTarget.type === 'submit') return;
        field.dataset.touched = '1';
        checkWho(field);
      });
      field.addEventListener('input', () => { if (field.dataset.touched) checkWho(field); });
    });
  };

  items.forEach((item) => item.addEventListener('change', () => {
    if (item.classList.contains('is-error')) checkItem(item);
    updateCount();
  }));

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const whoFields = Array.from(form.querySelectorAll('[data-who] [data-field]')).filter((f) => !f.closest('[hidden]'));
    const bad = [...whoFields.filter((f) => !checkWho(f)), ...items.filter((i) => !checkItem(i))];
    if (bad.length) {
      const n = items.filter((i) => i.classList.contains('is-error')).length;
      live.textContent = n
        ? `ما زالت ${arCount(n, 'عبارة واحدة', 'عبارتان', 'عبارات', 'عبارة')} بلا إجابة.`
        : 'أضف اسمك وفريقك، أو أجب دون ذكر اسمك.';
      bad[0].querySelector('input, select').focus();
      return;
    }
    const anon = root.querySelector('[data-anon]').getAttribute('aria-checked') === 'true';
    root.querySelector('[data-done-text]').textContent = anon
      ? 'شكرًا. سُجّلت إجاباتك دون اسم.'
      : `شكرًا يا ${form.elements.name.value.trim()}. سُجّلت إجاباتك باسمك ضمن فريق ${form.elements.team.value}.`;
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  initSwitch();
  updateCount();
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
