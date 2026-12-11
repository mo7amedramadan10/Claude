// يصنّف شرائح كل نموذج شرائح جاهز (أدوار: غلاف، فهرس، فاصل، مؤشرات، رسم، جدول، صورة، نص، ختام) ويقيس صلاحيته لتحويل لوحة متابعة.
// التشغيل: node tools/slide-roles/classify.js  (يحتاج playwright). الناتج: wwwroot/templates/freeform/slide-roles.json
// أعِد تشغيله بعد إضافة نماذج شرائح جديدة؛ النموذج الغائب عن الملف يُعامَل «لم يُفحص» ولا يُعلَّم مناسبًا.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const WWW = path.resolve(__dirname, '../../backend/ChatToDashboard.Api/wwwroot');
const ROOT = path.join(WWW, 'templates/freeform');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.gif': 'image/gif', '.woff2': 'font/woff2', '.ttf': 'font/ttf' };
const only = process.argv[2] || '';

function templates() {
  const list = [];
  for (const d of fs.readdirSync(ROOT).sort()) {
    const tj = path.join(ROOT, d, 'template.json');
    if (!fs.existsSync(tj)) continue;
    const m = JSON.parse(fs.readFileSync(tj, 'utf8'));
    if (m.kind === 'slides') list.push({ key: m.key, page: `/templates/freeform/${d}/ar.html` });
  }
  if (fs.existsSync(path.join(ROOT, 'corporate-blue.html'))) list.unshift({ key: 'sl-corporate-blue', page: '/templates/freeform/corporate-blue.html' });
  return list.filter(t => !only || t.key.includes(only));
}

// يعمل داخل الصفحة: يصنّف الشريحة الظاهرة رقم i
function classify(i) {
  const isHtml = e => e.namespaceURI === 'http://www.w3.org/1999/xhtml';
  const slides = [...document.querySelectorAll('.slide,[data-slide]')].filter(s => !s.parentElement.closest('.slide,[data-slide],#jeem-strip') && !s.closest('#jeem-strip'));
  const s = slides[i]; if (!s) return null;
  const frame = s.querySelector(':scope > .frame') || s;
  const R = frame.getBoundingClientRect(); const A = R.width * R.height || 1;
  const vis = e => { const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return null; const cs = getComputedStyle(e); if (cs.visibility === 'hidden' || +cs.opacity === 0) return null; if (r.right < R.left || r.left > R.right || r.bottom < R.top || r.top > R.bottom) return null; return r; };
  const NUM = /^[^\d٠-٩]{0,3}[\d٠-٩][\d٠-٩.,٬٫]*\s*[%٪KMBkmbألفمليونر.س$]{0,6}[+]?$/;
  // رقم «مؤشر»: فيه وحدة أو كسر أو فاصل، أو عدد صحيح ≥100 — لا أرقام الخطوات والترقيم (1، 02.) ولا السنوات
  const numText = t => {
    t = t.replace(/\s+/g, ' ').trim(); if (t.length > 14 || !NUM.test(t)) return false;
    const digits = t.replace(/[^\d\u0660-\u0669]/g, '');
    if (/^(19|20)\d\d$/.test(t)) return false;
    const unit = /[%٪KMBkmbألفمليونر.س$+]|[.,٬٫]\d/.test(t.replace(/^[\d\u0660-\u0669]+\.$/, ''));
    return unit || digits.length >= 3;
  };
  const CHCLS = /\b(chart|charts|graph|donut|doughnut|pie|gauge|bars|bar-chart|barchart|spark|sparkline|histogram|plot)\b/i;
  // الرسوم: canvas، أو svg فيه أشكال ونصوص رقمية، أو عنصر بصنف رسم، أو رسم PowerPoint معلَّم
  const cands = [];
  frame.querySelectorAll('canvas,svg,[data-jeem-chartable],[class]').forEach(e => {
    if (e.closest('#jeem-strip')) return;
    const tag = e.tagName.toLowerCase(); let ok = false;
    if (tag === 'canvas') ok = true;
    else if (e.hasAttribute('data-jeem-chartable')) ok = true;
    else if (tag === 'svg') {
      if (e.parentElement && e.parentElement.closest('svg')) return;
      const shapes = e.querySelectorAll('rect,path,circle,polyline,line,polygon').length;
      const nums = [...e.querySelectorAll('text,tspan')].filter(t => !t.querySelector('tspan') && numText(t.textContent)).length;
      ok = shapes >= 3 && (nums >= 2 || CHCLS.test(e.getAttribute('class') || '') || CHCLS.test(e.id || ''));
    } else if (isHtml(e) && CHCLS.test(typeof e.className === 'string' ? e.className : '')) ok = true;
    if (!ok) return;
    const r = vis(e); if (!r) return;
    const a = r.width * r.height / A; if (a < 0.02) return;
    cands.push({ e, r, a });
  });
  const charts = cands.filter(c => !cands.some(o => o !== c && o.e.contains(c.e)));
  const inChart = e => charts.some(c => c.e.contains(e));
  // الأرقام الرئيسية: نص ورقة رقمي بخط كبير خارج الرسوم
  let kpis = 0; const bigFont = R.height * 0.045;
  frame.querySelectorAll('*').forEach(e => {
    if (!isHtml(e) || e.children.length || inChart(e) || e.closest('#jeem-strip')) return;
    if (!numText(e.textContent || '')) return;
    if (parseFloat(getComputedStyle(e).fontSize) < bigFont) return;
    if (vis(e)) kpis++;
  });
  frame.querySelectorAll('svg text').forEach(t => { if (!inChart(t) && !t.querySelector('tspan') && numText(t.textContent) && t.getBoundingClientRect().height >= bigFont * 0.9) kpis++; });
  const tables = [...frame.querySelectorAll('table')].filter(t => vis(t) && t.rows.length >= 3).length;
  let photo = 0;
  frame.querySelectorAll('img,image,.photo-ph,[data-jeem-photo],[style*="url("]').forEach(e => { const r = vis(e); if (r) photo = Math.max(photo, r.width * r.height / A); });
  const text = (frame.innerText || frame.textContent || '').replace(/\s+/g, ' ').trim();
  const words = text ? text.split(' ').length : 0;
  // العنوان: أكبر نص ظاهر (عنصر نصي بلا أبناء كتلية) لا رقمي
  let title = ''; let best = 0;
  frame.querySelectorAll('h1,h2,h3,h4,p,div,span').forEach(e => {
    if (!isHtml(e) || e.closest('#jeem-strip') || inChart(e) || e.querySelector('div,p,h1,h2,h3,h4,ul,table')) return;
    const r = vis(e); const t = (e.innerText || e.textContent || '').replace(/\s+/g, ' ').trim();
    if (!r || t.length < 3 || t.length > 90 || numText(t)) return;
    const f = parseFloat(getComputedStyle(e).fontSize) * (r.top < R.top + R.height * 0.4 ? 1.2 : 1);
    if (f > best) { best = f; title = t; }
  });
  return { charts: charts.length, kpis, tables, photo: +photo.toFixed(2), words, title };
}

function roleOf(x, i, n) {
  const t = x.title + ' ';
  if (i === 0) return 'cover';
  if (i === n - 1 && /شكر|thank|أسئلة|question|تواصل|contact/i.test(t + (x.words < 40 ? 'x' : ''))) return 'closing';
  if (x.tables) return 'table';
  if (x.charts) return 'chart';
  if (x.kpis >= 2) return 'kpi';
  if (/المحتويات|الفهرس|جدول الأعمال|agenda|contents/i.test(t)) return 'agenda';
  if (i === n - 1 && x.words <= 25) return 'closing';
  if (x.words <= 14) return 'divider';
  if (x.photo >= 0.35 && x.words <= 40) return 'image';
  return 'text';
}

function fitOf(slides) {
  const c = r => slides.filter(s => s.role === r).length;
  const chart = c('chart'), kpi = c('kpi'), table = c('table');
  const slots = slides.filter(s => s.role === 'chart').reduce((a, s) => a + s.charts, 0);
  let level, reason;
  if (chart >= 2 && (kpi >= 1 || chart >= 3 || table >= 1)) { level = 'good'; reason = `فيه ${chart} شريحة رسوم${kpi ? ` و${kpi} شريحة مؤشرات` : ''}${table ? ` و${table} جدول` : ''} تتسع لعناصر اللوحة`; }
  else if (chart + kpi + table >= 1) { level = 'partial'; reason = `فيه ${chart + kpi + table} شريحة بيانات فقط؛ باقي عناصر اللوحة ستوضع على شرائح نصية منه`; }
  else { level = 'none'; reason = 'لا شريحة رسوم أو مؤشرات أو جداول فيه: مخطط أو نصوص ثابتة لا تتسع لعناصر لوحة'; }
  return { level, reason, chartSlides: chart, chartSlots: slots, kpiSlides: kpi, tableSlides: table, slides: slides.length };
}

(async () => {
  const server = http.createServer((req, res) => {
    const p = path.join(WWW, decodeURIComponent(req.url.split('?')[0]));
    if (!p.startsWith(WWW) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'Content-Type': TYPES[path.extname(p).toLowerCase()] || 'application/octet-stream' }); fs.createReadStream(p).pipe(res);
  }).listen(0);
  const base = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 760 }, reducedMotion: 'reduce' });
  // الطلبات الخارجية (خطوط Google) لا تُنتظر
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  const outFile = path.join(ROOT, 'slide-roles.json');
  const out = only && fs.existsSync(outFile) ? JSON.parse(fs.readFileSync(outFile, 'utf8')) : { templates: {} };
  // أربعة نماذج بالتوازي
  const queue = templates();
  async function worker() { for (let t; (t = queue.shift());) await one(t); }
  async function one(t) {
    const page = await ctx.newPage();
    try {
      await page.goto(base + t.page, { waitUntil: 'load', timeout: 30000 });
      await page.addStyleTag({ content: '#jeem-strip{display:none!important}html{--jeem-strip-w:0px!important;--jeem-strip-h:0px!important}*{transition:none!important;animation:none!important}' });
      const n = await page.evaluate(() => [...document.querySelectorAll('.slide,[data-slide]')].filter(s => !s.parentElement.closest('.slide,[data-slide],#jeem-strip') && !s.closest('#jeem-strip')).length);
      const slides = [];
      for (let i = 0; i < n; i++) {
        await page.evaluate(i => { const ss = [...document.querySelectorAll('.slide,[data-slide]')].filter(s => !s.parentElement.closest('.slide,[data-slide],#jeem-strip') && !s.closest('#jeem-strip')); if (typeof window.goToSlide === 'function') { try { window.goToSlide(i); } catch (e) {} } else { ss.forEach((s, k) => s.classList.toggle('active', k === i)); } }, i);
        await page.waitForTimeout(250);
        const x = await page.evaluate(classify, i);
        if (!x) continue;
        slides.push({ role: roleOf(x, i, n), charts: x.charts, kpis: x.kpis, tables: x.tables, title: x.title.slice(0, 60) });
      }
      out.templates[t.key] = { slides, fit: fitOf(slides) };
      console.log(t.key.padEnd(48), out.templates[t.key].fit.level.padEnd(8), slides.map(s => ({ cover: 'C', agenda: 'A', divider: 'd', kpi: 'k', chart: 'c', table: 'T', image: 'i', text: 't', closing: 'E' })[s.role] + (s.role === 'chart' ? s.charts : s.role === 'kpi' ? s.kpis : '')).join(' '));
    } catch (e) { console.log(t.key, 'ERROR', e.message); }
    await page.close();
  }
  await Promise.all([1, 2, 3, 4].map(worker));
  out.version = 1; out.generatedAt = new Date().toISOString().slice(0, 10);
  const keys = Object.keys(out.templates).sort(); const sorted = {}; keys.forEach(k => sorted[k] = out.templates[k]); out.templates = sorted;
  fs.writeFileSync(outFile, JSON.stringify(out, null, 1));
  await browser.close(); server.close();
})();
