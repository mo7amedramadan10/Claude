// تطبيق «جيم» داخل Zoom: يحمّل Zoom Apps SDK (المضمَّنة في المنصة)، يستقبل رابط العرض المباشر من المقدّم ويعرضه في إطار، ويبثّ
// الرابط لنسخ التطبيق عند بقية الحاضرين (sendMessage/onMessage) فيفتحون صفحة المتابعة نفسها ويتبعون شريحته.
import zoomSdk from './zoom-sdk.es.js';

// تُطابق ZoomApp.Capabilities في الخادم وما يُعلَّم في تسجيل التطبيق (Features ← Zoom App SDK)
const CAPS = ['getRunningContext', 'getUserContext', 'sendAppInvitationToAllParticipants', 'shareApp', 'onShareApp', 'sendMessage', 'onMessage'];
const $ = id => document.getElementById(id), KEY = 'jeem.zoom.link';
const S = { sdk: false, ctx: '', unsupported: [], name: '', mode: 'home', mine: null, offered: null, dismissed: '', inviting: false, beat: 0, sharing: false };

const can = api => S.sdk && !S.unsupported.includes(api);
const followPath = l => l.path + '?live=' + l.code;

// رابط صالح: من هذه المنصة نفسها، صفحة عرض منشور /p/…، وفيه رمز الجلسة live. مفتاح المقدّم اختياري بعد #.
function parse(raw) {
  let u; try { u = new URL(String(raw || '').trim(), location.origin); } catch { return { error: 'الصق الرابط كاملًا كما نسخته من جيم.' }; }
  if (!/^https?:$/.test(u.protocol) || !String(raw || '').trim()) return { error: 'الصق الرابط كاملًا كما نسخته من جيم.' };
  if (u.origin !== location.origin) return { error: 'هذا الرابط ليس من هذه المنصة (' + location.host + ').' };
  if (!/^\/p\/[^/]+/.test(u.pathname)) return { error: 'الرابط ليس رابط عرض منشور من جيم.' };
  const code = u.searchParams.get('live') || '';
  if (!/^[0-9a-f]{8,64}$/.test(code)) return { error: 'هذا رابط العرض لا رابط العرض المباشر — افتحه في المتصفح واضغط «🎥 عرض مباشر» ثم انسخ الرابط من الشريط.' };
  const pk = (u.hash.match(/pk=([0-9a-f]{32})/) || [])[1] || '';
  return { path: u.pathname, code, pk };
}
const apiOf = path => { const p = path.split('/').filter(Boolean).slice(1); return p.length >= 2 ? `/api/presentations/by/${p[0]}/${p[1]}` : `/api/presentations/${p[0]}`; };
async function sessionInfo(l) {
  const res = await fetch(`${apiOf(l.path)}/present/${l.code}`, { cache: 'no-store', headers: l.pk ? { 'X-Jeem-Present-Key': l.pk } : {} });
  return res.ok ? res.json() : null;
}

function note(msg, bad) { const n = $('note'); n.textContent = msg || ''; n.classList.toggle('hidden', !msg); n.classList.toggle('bad', !!bad); }
function send(payload) { if (can('sendMessage')) { try { zoomSdk.sendMessage({ payload }).catch(() => {}); } catch {} } }
// المقدّم يعلن رابط المتابعة (بلا مفتاحه) لنسخ التطبيق عند الحاضرين
function announce() { if (S.mine && S.mode === 'present') send({ jeem: 1, t: 'link', u: decodeURI(followPath(S.mine)), n: S.name }); }
function stopBeat() { if (S.beat) clearInterval(S.beat); S.beat = 0; S.inviting = false; }

function showHome() {
  S.mode = 'home'; stopBeat();
  $('deck').removeAttribute('src'); $('stage').classList.add('hidden'); $('home').classList.remove('hidden'); note('');
  paintOffer(); paintResume();
}
function showDeck(l, presenting) {
  S.mode = presenting ? 'present' : 'follow';
  $('home').classList.add('hidden'); $('stage').classList.remove('hidden'); note('');
  $('invite').classList.toggle('hidden', !presenting); $('share').classList.toggle('hidden', !presenting || !can('shareApp'));
  $('back').textContent = presenting ? '↩ عرض آخر' : '↩ خروج من المتابعة';
  $('deck').src = presenting ? followPath(l) + '&zoom=panel' + (l.pk ? '#pk=' + l.pk : '') : followPath(l) + '&zoom=stage';
}
function paintOffer() {
  const o = S.offered, show = !!o && S.mode === 'home';
  $('offer').classList.toggle('hidden', !show);
  if (show) $('offer-text').textContent = (o.name ? o.name + ' يعرض الآن' : 'عرض مباشر جارٍ الآن') + ' في هذا الاجتماع';
}
function paintResume() {
  let saved = ''; try { saved = localStorage.getItem(KEY) || ''; } catch {}
  const ok = !!saved && !parse(saved).error;
  $('resume').classList.toggle('hidden', !ok); $('resume').dataset.link = ok ? saved : '';
}

async function openMine(raw) {
  const l = parse(raw); $('err').textContent = l.error || ''; if (l.error) return;
  $('go').disabled = true;
  try {
    const d = await sessionInfo(l);
    if (!d) throw new Error('الرابط غير موجود أو تم حذفه.');
    if (!d.active) throw new Error('انتهى هذا العرض المباشر — ابدأ عرضًا جديدًا من جيم وانسخ رابطه.');
    try { localStorage.setItem(KEY, String(raw).trim()); } catch {}
    S.mine = l; showDeck(l, true);
    if (!d.presenting) note('لصقت رابط المتابعة: التحكم في الشرائح من نافذة المتصفح. للتحكم من هنا الصق «رابط المقدّم».');
  } catch (e) { $('err').textContent = e.message || 'تعذّر الاتصال بالمنصة.'; }
  $('go').disabled = false;
}

// رسالة من نسخة التطبيق عند مشارك آخر في الاجتماع
function onPeer(p) {
  if (!p || p.jeem !== 1) return;
  if (p.t === 'hello') { if (S.inviting) announce(); return; }
  if (p.t === 'end') {
    if (S.offered && S.offered.code === p.c) { S.offered = null; paintOffer(); }
    return;
  }
  if (p.t !== 'link' || typeof p.u !== 'string' || p.u.length > 600) return;
  const l = parse(p.u); if (l.error) return;
  l.pk = '';                                              // لا يُقبل مفتاح مقدّم من رسالة أبدًا
  if (S.mine && S.mine.code === l.code) return;
  const fresh = !S.offered || S.offered.code !== l.code;
  S.offered = Object.assign(l, { name: typeof p.n === 'string' ? p.n.slice(0, 60) : '' });
  if (S.mode === 'home' && fresh && S.dismissed !== l.code) showDeck(l, false); else paintOffer();
}

$('form').addEventListener('submit', e => { e.preventDefault(); openMine($('link').value); });
$('resume').addEventListener('click', () => { const v = $('resume').dataset.link; $('link').value = v; openMine(v); });
$('offer-join').addEventListener('click', () => { if (S.offered) showDeck(S.offered, false); });
$('back').addEventListener('click', () => {
  if (S.mode === 'follow' && S.offered) S.dismissed = S.offered.code;
  showHome();
});
$('invite').addEventListener('click', async () => {
  if (!can('sendAppInvitationToAllParticipants')) return note(S.sdk ? 'نسخة Zoom هذه لا تدعم دعوة الحاضرين — شارك رابط المتابعة في محادثة الاجتماع.' : 'هذا الزر يعمل من داخل اجتماع Zoom.', true);
  const b = $('invite'); b.disabled = true;
  try {
    await zoomSdk.sendAppInvitationToAllParticipants();
    S.inviting = true; announce(); if (!S.beat) S.beat = setInterval(announce, 6000);
    note('أُرسلت الدعوة: من يفتح «جيم» من الحاضرين يرى العرض ويتبع شريحتك. من لا يفتحه أرسل له رابط المتابعة أو شارك النافذة.');
  } catch (e) { note('تعذّر إرسال الدعوة' + (e && e.message ? ': ' + e.message : '') + '.', true); }
  b.disabled = false;
});
function paintShare() { const b = $('share'); b.setAttribute('aria-pressed', String(S.sharing)); b.textContent = S.sharing ? '⏹ أوقف مشاركة النافذة' : '🖥 شارك النافذة'; }
$('share').addEventListener('click', async () => {
  if (!can('shareApp')) return note('هذا الزر يعمل من داخل اجتماع Zoom.', true);
  try { await zoomSdk.shareApp({ action: S.sharing ? 'stop' : 'start' }); S.sharing = !S.sharing; paintShare(); }
  catch (e) { note('تعذّرت مشاركة النافذة' + (e && e.message ? ': ' + e.message : '') + '.', true); }
});
// صفحة العرض داخل الإطار (الأصل نفسه) تطلب العودة للرئيسية أو تعلن انتهاء الجلسة
window.addEventListener('message', ev => {
  const m = ev.data; if (!m || m.jeemHost !== 1 || ev.origin !== location.origin || ev.source !== $('deck').contentWindow) return;
  if (m.type === 'ended' && S.mode === 'present' && S.mine) { send({ jeem: 1, t: 'end', c: S.mine.code }); stopBeat(); try { localStorage.removeItem(KEY); } catch {} }
  if (m.type === 'home') { if (S.mode === 'present' && m.ended && S.mine) { send({ jeem: 1, t: 'end', c: S.mine.code }); try { localStorage.removeItem(KEY); } catch {} S.mine = null; } showHome(); }
});

(async () => {
  paintResume();
  try {
    const r = await Promise.race([zoomSdk.config({ capabilities: CAPS }), new Promise((_, no) => setTimeout(() => no(new Error('timeout')), 7000))]);
    S.sdk = true; S.ctx = (r && r.runningContext) || ''; S.unsupported = (r && r.unsupportedApis) || [];
  } catch { S.sdk = false; }
  const env = $('env');
  if (!S.sdk) { env.textContent = '⚠️ هذه الصفحة تعمل من داخل تطبيق Zoom: في الاجتماع اضغط «التطبيقات» واختر «جيم».'; env.classList.remove('hidden'); return; }
  if (!['inMeeting', 'inWebinar', 'inCollaborate'].includes(S.ctx)) { env.textContent = 'افتح «جيم» من داخل اجتماع (زر «التطبيقات» في شريط الاجتماع) لتعرض للحاضرين.'; env.classList.remove('hidden'); }
  if (can('getUserContext')) { try { const u = await zoomSdk.getUserContext(); S.name = String((u && u.screenName) || '').slice(0, 60); } catch {} }
  if (can('onMessage')) { try { zoomSdk.onMessage(ev => onPeer(ev && ev.payload)); } catch {} }
  if (can('onShareApp')) { try { zoomSdk.onShareApp(ev => { S.sharing = !!ev && ev.action === 'start'; paintShare(); }); } catch {} }
  send({ jeem: 1, t: 'hello' });
})();
