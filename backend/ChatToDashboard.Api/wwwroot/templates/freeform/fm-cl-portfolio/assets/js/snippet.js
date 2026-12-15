/*!
 * job-application-form-07 - Colorlib. No jQuery, no framework.
 * Behaviours: own-script
 */
/* The page's own script, unchanged: it never needed jQuery. */
(() => {
  'use strict';

  const root = document.querySelector('.cl-jobapp07');
  if (!root) return;
  const form = root.querySelector('[data-form]');
  const live = root.querySelector('[data-live]');
  const done = root.querySelector('[data-success]');
  if (!form || !done) return;

  const MAX_LINKS = 4;
  const MAX_FILES = 5;
  const MAX_BYTES = 25 * 1024 * 1024;
  const EXT = /\.(pdf|png|jpe?g|gif|mp4|mov|zip)$/i;
  const size = (b) => (b >= 1048576 ? `${(b / 1048576).toFixed(1)} MB` : `${Math.max(1, Math.round(b / 1024))} KB`);

  const setError = (field, msg) => {
    field.querySelector('[data-error]').textContent = msg;
    field.classList.toggle('is-error', !!msg);
    const el = field.querySelector('input');
    if (el) el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    return !msg;
  };

  const isUrl = (v) => {
    try {
      const u = new URL(v);
      return /^https?:$/.test(u.protocol) && /\.[a-z]{2,}$/i.test(u.hostname);
    } catch (e) {
      return false;
    }
  };

  
  const links = root.querySelector('[data-links]');
  const linkTpl = root.querySelector('[data-link-template]');
  const addLink = root.querySelector('[data-add-link]');
  let linkId = 0;

  const linkRows = () => Array.from(links.querySelectorAll('[data-link-row]'));
  const checkLink = (row, index) => {
    const input = row.querySelector('input');
    const v = input.value.trim();
    
    const full = v && !/^[a-z]+:\/\//i.test(v) ? `https://${v}` : v;
    let msg = '';
    if (index === 0 && !v) msg = 'Add at least one link to your work.';
    else if (v && !isUrl(full)) msg = 'Use a full link starting with https://';
    return setError(row.querySelector('[data-field]'), msg);
  };

  const renumberLinks = () => {
    const rows = linkRows();
    rows.forEach((row, i) => {
      row.querySelector('.cl-jobapp07__num').textContent = String(i + 1).padStart(2, '0');
      row.querySelector('[data-link-label]').textContent = `Portfolio link ${i + 1}${i === 0 ? ' (required)' : ''}`;
      const input = row.querySelector('input');
      input.name = `links[${i}]`;
      input.required = i === 0;
      const rm = row.querySelector('[data-remove-link]');
      rm.hidden = rows.length === 1;
      rm.setAttribute('aria-label', `Remove portfolio link ${i + 1}`);
    });
    addLink.hidden = rows.length >= MAX_LINKS;
  };

  const newLink = (focus) => {
    if (linkRows().length >= MAX_LINKS) return;
    const frag = linkTpl.content.cloneNode(true);
    const row = frag.querySelector('[data-link-row]');
    const n = ++linkId;
    const input = row.querySelector('input');
    const err = row.querySelector('[data-error]');
    input.id = `cl-jobapp07-link-${n}`;
    err.id = `${input.id}-err`;
    input.setAttribute('aria-describedby', err.id);
    row.querySelector('[data-link-label]').htmlFor = input.id;
    input.addEventListener('input', () => {
      input.dataset.dirty = '1';
      if (row.querySelector('.is-error')) checkLink(row, linkRows().indexOf(row));
    });
    input.addEventListener('blur', (e) => {
      const v = input.value.trim();
      if (v && !/^[a-z]+:\/\//i.test(v) && /\.[a-z]{2,}/i.test(v)) input.value = `https://${v}`;
      if (!input.dataset.dirty || (e.relatedTarget && e.relatedTarget.type === 'submit')) return;
      checkLink(row, linkRows().indexOf(row));
    });
    row.querySelector('[data-remove-link]').addEventListener('click', () => {
      const i = linkRows().indexOf(row);
      row.remove();
      renumberLinks();
      live.textContent = `Link ${i + 1} removed.`;
      const rows = linkRows();
      rows[Math.max(0, i - 1)].querySelector('input').focus();
    });
    links.append(frag);
    renumberLinks();
    if (focus) {
      input.focus();
      live.textContent = `Link ${linkRows().length} added.`;
    }
  };
  addLink.addEventListener('click', () => newLink(true));

  
  const fileInput = root.querySelector('[data-file]');
  const drop = root.querySelector('[data-drop]');
  const list = root.querySelector('[data-file-list]');
  const dropField = root.querySelector('[data-drop-field]');
  let files = [];

  const renderFiles = () => {
    list.textContent = '';
    files.forEach((f, i) => {
      const li = document.createElement('li');
      li.className = 'cl-jobapp07__file';
      const ext = document.createElement('span');
      ext.className = 'cl-jobapp07__ext';
      ext.setAttribute('aria-hidden', 'true');
      ext.textContent = (f.name.split('.').pop() || '').slice(0, 4);
      const name = document.createElement('span');
      name.className = 'cl-jobapp07__fname';
      name.textContent = f.name;
      const sz = document.createElement('span');
      sz.className = 'cl-jobapp07__fsize';
      sz.textContent = size(f.size);
      const rm = document.createElement('button');
      rm.type = 'button';
      rm.className = 'cl-jobapp07__x';
      rm.setAttribute('aria-label', `Remove ${f.name}`);
      rm.innerHTML = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';
      rm.addEventListener('click', () => {
        files.splice(i, 1);
        renderFiles();
        live.textContent = `${f.name} removed. ${files.length} file${files.length === 1 ? '' : 's'} attached.`;
        const next = list.querySelectorAll('button')[Math.min(i, files.length - 1)];
        (next || fileInput).focus();
      });
      li.append(ext, name, sz, rm);
      list.append(li);
    });
  };

  const addFiles = (incoming) => {
    const problems = [];
    let added = 0;
    Array.from(incoming).forEach((f) => {
      if (!EXT.test(f.name)) problems.push(`${f.name} is not a supported type`);
      else if (f.size > MAX_BYTES) problems.push(`${f.name} is over 25 MB`);
      else if (files.length >= MAX_FILES) problems.push(`${f.name} was skipped (5 files max)`);
      else if (files.some((x) => x.name === f.name && x.size === f.size)) problems.push(`${f.name} is already attached`);
      else { files.push(f); added++; }
    });
    renderFiles();
    setError(dropField, problems.length ? `${problems.join('; ')}.` : '');
    live.textContent = `${added} file${added === 1 ? '' : 's'} added, ${files.length} attached.${problems.length ? ` ${problems.length} not added.` : ''}`;
  };

  fileInput.addEventListener('change', () => {
    addFiles(fileInput.files);
    fileInput.value = '';
  });
  ['dragenter', 'dragover'].forEach((type) => drop.addEventListener(type, (e) => {
    e.preventDefault();
    drop.classList.add('is-over');
  }));
  ['dragleave', 'dragend', 'drop'].forEach((type) => drop.addEventListener(type, (e) => {
    e.preventDefault();
    if (type !== 'dragleave' || !drop.contains(e.relatedTarget)) drop.classList.remove('is-over');
  }));
  drop.addEventListener('drop', (e) => { if (e.dataTransfer && e.dataTransfer.files.length) addFiles(e.dataTransfer.files); });

  
  const simple = Array.from(form.querySelectorAll('.cl-jobapp07__pair [data-field]'));
  const checkSimple = (field) => {
    const el = field.querySelector('input');
    const v = el.value.trim();
    let msg = '';
    if (!v) msg = el.dataset.msg;
    else if (el.type === 'email' && el.validity.typeMismatch) msg = 'That email looks off. Try name@example.com.';
    return setError(field, msg);
  };
  simple.forEach((field) => {
    const el = field.querySelector('input');
    el.addEventListener('input', () => { el.dataset.dirty = '1'; if (field.classList.contains('is-error')) checkSimple(field); });
    el.addEventListener('blur', (e) => { if (el.dataset.dirty && !(e.relatedTarget && e.relatedTarget.type === 'submit')) checkSimple(field); });
  });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const badSimple = simple.filter((f) => !checkSimple(f));
    const rows = linkRows();
    const badLinks = rows.filter((row, i) => !checkLink(row, i));
    const filesOk = files.length ? setError(dropField, '') : setError(dropField, 'Attach at least one work sample.');
    const firstBad = [...badSimple, ...badLinks.map((r) => r.querySelector('[data-field]'))][0];
    const count = badSimple.length + badLinks.length + (filesOk ? 0 : 1);
    if (count) {
      live.textContent = `${count} thing${count === 1 ? '' : 's'} to fix before sending.`;
      (firstBad ? firstBad.querySelector('input') : fileInput).focus();
      return;
    }
    const n = rows.filter((r) => r.querySelector('input').value.trim()).length;
    root.querySelector('[data-done-text]').textContent = `Thanks, ${form.elements.name.value.trim().split(/\s+/)[0]}. ${n} link${n === 1 ? '' : 's'} and ${files.length} sample${files.length === 1 ? '' : 's'} received. We watch every reel and reply within two weeks.`;
    live.textContent = '';
    form.hidden = true;
    done.hidden = false;
    done.focus();
  });

  newLink(false);
})();

