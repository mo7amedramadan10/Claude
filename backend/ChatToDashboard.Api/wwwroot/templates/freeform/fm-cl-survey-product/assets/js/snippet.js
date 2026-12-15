/*!
 * survey-form-04 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-survey04');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !done) return;

  const MAX_BYTES = 5 * 1024 * 1024;
  const TYPES = ['image/png', 'image/jpeg', 'image/webp'];
  let thumbUrl = '';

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
  const checkReaction = () => setError(reactionField, form.elements.reaction.value ? '' : 'Pick the face that matches how you feel.');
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
        setError(field, `${file.name} is not a PNG, JPG or WebP image.`);
        live.textContent = 'Screenshot not attached: wrong file type.';
        return;
      }
      if (file.size > MAX_BYTES) {
        clear();
        setError(field, `${file.name} is ${(file.size / 1048576).toFixed(1)} MB. The limit is 5 MB.`);
        live.textContent = 'Screenshot not attached: file too large.';
        return;
      }
      setError(field, '');
      if (thumbUrl) URL.revokeObjectURL(thumbUrl);
      thumbUrl = URL.createObjectURL(file);
      thumb.src = thumbUrl;
      name.textContent = `${file.name} · ${Math.max(1, Math.round(file.size / 1024))} KB`;
      preview.hidden = false;
      live.textContent = `Attached ${file.name}.`;
    });

    remove.addEventListener('click', () => {
      clear();
      live.textContent = 'Screenshot removed.';
      input.focus();
    });
  };

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    if (!checkReaction()) {
      live.textContent = 'Please pick a reaction before sending.';
      form.querySelector('input[name="reaction"]').focus();
      return;
    }
    const n = form.querySelectorAll('input[name="features"]:checked').length;
    root.querySelector('[data-done-text]').textContent =
      `Thanks! You told us you ${form.elements.reaction.value === 'Love it' ? 'love' : 'feel ' + form.elements.reaction.value.toLowerCase() + ' about'} the new editor` +
      (n ? ` and tried ${n} feature${n === 1 ? '' : 's'}.` : '.') + ' The editor team reviews beta feedback every Tuesday.';
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  initUpload();
})();

