/*!
 * job-application-form-05 - Colorlib. No jQuery, no framework.
 * Behaviours: select-font-settle, own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';
  const arN = (n, one, two, few, many) => n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`;
  const TEAM_AR = { 'Product design': 'تصميم المنتجات', Engineering: 'الهندسة', Data: 'البيانات', Marketing: 'التسويق' };

  const root = document.querySelector('.cl-jobapp05');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !done) return;

  const words = (s) => (s.trim() ? s.trim().split(/\s+/).length : 0);

  
  const parseUrl = (v) => {
    try {
      const u = new URL(v);
      if (!/^https?:$/.test(u.protocol) || !/\.[a-z]{2,}$/i.test(u.hostname)) return null;
      return u;
    } catch (e) {
      return null;
    }
  };

  const messageFor = (field) => {
    if (field.hasAttribute('data-group')) return field.querySelector('input:checked') ? '' : field.dataset.msg;
    const el = field.querySelector('input, select, textarea');
    const val = el.value.trim();
    if (el.required && !val) return el.dataset.msg || 'هذا الحقل مطلوب.';
    if (!val) return '';
    if (el.type === 'email' && el.validity.typeMismatch) return 'أدخل بريدًا مثل name@example.com.';
    if (el.hasAttribute('data-url') && !parseUrl(/^[a-z]+:\/\//i.test(val) ? val : `https://${val}`)) return 'أدخل الرابط كاملًا بادئًا بـ https:// (مثل https://yourname.dev).';
    if (el.dataset.words && words(val) > Number(el.dataset.words)) return `لا تتجاوز ${el.dataset.words} كلمة من فضلك. كتبت ${words(val)}.`;
    return '';
  };

  const check = (field) => {
    const msg = messageFor(field);
    field.querySelector('[data-error]').textContent = msg;
    field.classList.toggle('is-error', !!msg);
    field.querySelectorAll('input, select, textarea').forEach((c) => c.setAttribute('aria-invalid', msg ? 'true' : 'false'));
    return !msg;
  };

  const fields = Array.from(form.querySelectorAll('[data-field]'));
  fields.forEach((field) => {
    const group = field.hasAttribute('data-group');
    field.addEventListener('input', () => {
      field.dataset.dirty = '1';
      if (field.dataset.touched || field.classList.contains('is-error')) check(field);
    });
    field.addEventListener('change', () => { if (group || field.querySelector('select')) check(field); });
    field.addEventListener('focusout', (e) => {
      if (group || !field.dataset.dirty || field.contains(e.relatedTarget) || (e.relatedTarget && e.relatedTarget.type === 'submit')) return;
      field.dataset.touched = '1';
      check(field);
    });
  });

  
  const url = form.querySelector('[data-url]');
  const hint = form.querySelector('[data-url-hint]');
  const hintText = hint.textContent;
  const updateHint = () => {
    const u = parseUrl(url.value.trim());
    hint.classList.toggle('is-ok', !!u);
    hint.textContent = u ? `✓ يشير إلى ${u.hostname}${u.pathname !== '/' ? u.pathname : ''}` : hintText;
  };
  url.addEventListener('input', updateHint);
  url.addEventListener('focusout', () => {
    const v = url.value.trim();
    if (v && !/^[a-z]+:\/\//i.test(v) && /\.[a-z]{2,}/i.test(v)) {
      url.value = `https://${v}`;
      updateHint();
      check(url.closest('[data-field]'));
    }
  });

  
  const pitch = form.querySelector('[data-words]');
  const counter = form.querySelector('[data-word-count]');
  const max = Number(pitch.dataset.words);
  pitch.addEventListener('input', () => {
    const n = words(pitch.value);
    counter.textContent = `${n} من ${max} كلمة`;
    counter.style.color = n > max ? '#b42318' : '';
  });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = fields.filter((f) => !check(f));
    if (bad.length) {
      live.textContent = `اقتربت: ${arN(bad.length, 'إجابة واحدة تحتاج', 'إجابتان تحتاجان', 'إجابات تحتاج', 'إجابة تحتاج')} إلى مراجعة.`;
      bad[0].querySelector('input, select, textarea').focus();
      return;
    }
    const first = form.elements.name.value.trim().split(/\s+/)[0];
    const team = form.querySelector('input[name="team"]:checked').value;
    const teamAr = TEAM_AR[team] || team;
    root.querySelector('[data-done-text]').textContent = `شكرًا يا ${first}! يراجع فريق ${teamAr} طلبات التدريب في الأسبوع الأول من ديسمبر، ويتلقى كل متقدم ردًا قبل 18 ديسمبر.`;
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
