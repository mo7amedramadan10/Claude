/*!
 * survey-form-04 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const arCount = (n, one, two, few, many) => (n === 1 ? one : n === 2 ? two : (n % 100 >= 3 && n % 100 <= 10) ? `${n} ${few}` : `${n} ${many}`);

  const root = document.querySelector('.cl-survey04');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !done) return;

  const MAX_BYTES = 5 * 1024 * 1024;
  const TYPES = ['image/png', 'image/jpeg', 'image/webp'];
  let thumbUrl = '';
  const FEEL = { 'Frustrated': 'تشعر بالإحباط من', 'Unhappy': 'غير راضٍ عن', 'Neutral': 'محايد تجاه', 'Happy': 'راضٍ عن', 'Love it': 'تحب',
    'محبط': 'تشعر بالإحباط من', 'غير راضٍ': 'غير راضٍ عن', 'محايد': 'محايد تجاه', 'راضٍ': 'راضٍ عن', 'أحببته': 'تحب' };

  const setError = (field, msg) => {
    const out = field.querySelector('[data-error]');
    if (out) out.textContent = msg;
    field.classList.toggle('is-error', !!msg);
    field.querySelectorAll('input[required], input[type="file"], input[type="radio"]').forEach((c) => {
      c.setAttribute('aria-invalid', msg ? 'true' : 'false');
    });
    return !msg;
  };

  
  const reactionField = form.querySelector('input[name="reaction"]').closest('[data-field]');
  const checkReaction = () => setError(reactionField, form.elements.reaction.value ? '' : 'اختر الوجه الذي يعبّر عن شعورك.');
  reactionField.addEventListener('change', checkReaction);

  
  const initUpload = () => {
    const input = form.querySelector('[data-file]');
    const field = input.closest('[data-field]');
    const preview = field.querySelector('[data-preview]');
    const thumb = field.querySelector('[data-thumb]');
    const name = field.querySelector('[data-file-name]');
    const remove = field.querySelector('[data-remove]');

    const clear = () => {
      input.value = '';
      preview.hidden = true;
      if (thumbUrl) URL.revokeObjectURL(thumbUrl);
      thumbUrl = '';
    };

    input.addEventListener('change', () => {
      const file = input.files && input.files[0];
      if (!file) { clear(); setError(field, ''); return; }
      if (!TYPES.includes(file.type)) {
        clear();
        setError(field, `الملف ${file.name} ليس صورة PNG أو JPG أو WebP.`);
        live.textContent = 'لم تُرفق لقطة الشاشة: نوع الملف غير مدعوم.';
        return;
      }
      if (file.size > MAX_BYTES) {
        clear();
        setError(field, `حجم الملف ${file.name} هو ${(file.size / 1048576).toFixed(1)} MB، والحد الأقصى 5 MB.`);
        live.textContent = 'لم تُرفق لقطة الشاشة: الملف كبير جدًا.';
        return;
      }
      setError(field, '');
      if (thumbUrl) URL.revokeObjectURL(thumbUrl);
      thumbUrl = URL.createObjectURL(file);
      thumb.src = thumbUrl;
      name.textContent = `${file.name} · ${Math.max(1, Math.round(file.size / 1024))} KB`;
      preview.hidden = false;
      live.textContent = `أُرفق الملف ${file.name}.`;
    });

    remove.addEventListener('click', () => {
      clear();
      live.textContent = 'أُزيلت لقطة الشاشة.';
      input.focus();
    });
  };

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    if (!checkReaction()) {
      live.textContent = 'اختر انطباعك من فضلك قبل الإرسال.';
      form.querySelector('input[name="reaction"]').focus();
      return;
    }
    const n = form.querySelectorAll('input[name="features"]:checked').length;
    root.querySelector('[data-done-text]').textContent =
      `شكرًا! أخبرتنا أنك ${FEEL[form.elements.reaction.value] || 'تشعر بـ«' + form.elements.reaction.value + '» تجاه'} المحرر الجديد` +
      (n ? ` وجرّبت ${arCount(n, 'ميزة واحدة', 'ميزتين', 'ميزات', 'ميزة')}.` : '.') + ' يراجع فريق المحرر ملاحظات النسخة التجريبية كل ثلاثاء.';
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  initUpload();
})();

