// Upload watch test (24 Dec 2026): a refused key is caught an hour before an approved reel with ONE alert; anything else stays quiet. No network.
// Run: node scripts/qa/upload-watch-test.mjs
import { watchList, askAgain, uploadWatch, checkInstagram, checkYouTube, alertFor } from '../../src/upload-watch.js';
import { accessWatch, queueTick, reviewSig } from '../../src/worker.js';
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const MIN = 60e3, due = Date.parse('2026-12-24T20:00:00+05:30'), cfg = { youtube: { channels: { web: { on: true }, tech: { on: false } } } }, W = { ch: 'web', act: 'wait', due };
ok('an hour before: Instagram and YouTube are both asked', watchList(due - 59 * MIN, [W], cfg).map((x) => x.site).join() === 'ig,yt');
ok('Shorts off for a channel: Instagram only', watchList(due - 59 * MIN, [{ ...W, ch: 'tech' }], cfg).map((x) => x.site).join() === 'ig');
ok('too early, too late, held or already posted: nothing', [[61, 'wait'], [2, 'wait'], [-5, 'wait'], [30, 'skip'], [30, 'warn']].every(([m, act]) => !watchList(due - m * MIN, [{ ...W, act }], cfg).length));
ok('two reels at one time on one channel: asked once', watchList(due - 30 * MIN, [W, W], cfg).length === 2);
const rw = (state, n, ago) => ({ state, bad: n, last: new Date(due - ago * MIN).toISOString() });
ok('good: again after 30 min; refused once: next tick; no answer: 4 min', askAgain(due, rw('ok', 0, 30)) && !askAgain(due, rw('ok', 0, 20)) && askAgain(due, rw('bad', 1, 2)) && !askAgain(due, rw('bad', 2, 2)) && !askAgain(due, rw('unsure', 0, 2)) && askAgain(due, rw('unsure', 0, 4)));
const run = async (answers, chs = ['web']) => { const mem = {}, sent = []; let i = 0;
  for (let t = due - 60 * MIN; t < due; t += 2 * MIN) { const s = answers[Math.min(i++, answers.length - 1)];
    await uploadWatch(t, watchList(t, chs.map((ch) => ({ ...W, ch })), { youtube: {} }), { check: async () => ({ state: s, why: '' }), send: async (key, p) => { sent.push({ key, ...p, t }); }, store: { get: async (k) => mem[k], put: async (k, r) => { mem[k] = r; } } }); }
  return sent; };
// the render queue's heartbeat (24 Dec 2026): once in every 10 minutes of the 2-minute timer, and nothing without a key
{ let n = 0; const f = async (u, o) => { if (/render-queue\.yml\/dispatches$/.test(u) && JSON.parse(o.body).inputs.cmd === 'tick') n++; return { status: 204 }; };
  for (let t = due; t < due + 60 * MIN; t += 2 * MIN) await queueTick({ GH_WAKE_TOKEN: 'x' }, t, f); ok('render queue: woken 6 times an hour', n === 6);
  ok('render queue: no key, no call', await queueTick({}, due, f) === false && n === 6); }
let s = await run(['bad']);
ok('refused all hour: exactly one alert, within 5 min of the first check', s.length === 1 && s[0].t <= due - 55 * MIN);
ok('refused once, then fine: no alert', (await run(['bad', 'ok'])).length === 0);
ok('no answer all hour: no alert', (await run(['unsure'])).length === 0);
s = await run(['bad'], ['web', 'tech', 'c3']);
ok('three channels down: one alert naming all three', s.length === 1 && s[0].title === 'Instagram access stopped: Web, Tech, Turns Out' && /8:00.PM reels may not go out/.test(s[0].body) && /don't make a new token yet/.test(s[0].body));
ok('one YouTube channel: says Instagram still posts', /Instagram still posts/.test(alertFor('yt', [{ id: 'a', ch: 'web', due }]).payload.body));

const real = globalThis.fetch; let calls = [];
const net = (f) => { calls = []; globalThis.fetch = async (u, i = {}) => { calls.push((i.method || 'GET') + ' ' + new URL(u).pathname); const r = f(new URL(u)); if (!r) throw new Error('down'); return new Response(JSON.stringify(r[1]), { status: r[0] }); }; };
const me = { user_id: '1', username: 'webin20sec' }, igNet = (lim, m = [200, me]) => net((u) => (/limit/.test(u.pathname) ? lim : m));
igNet([200, { data: [{ quota_usage: 1 }] }]); ok('Instagram good', (await checkInstagram('k', 'webin20sec')).state === 'ok');
ok('Instagram is only read (GET), never published to', calls.length === 2 && calls.every((c) => /^GET \/me(\/content_publishing_limit)?$/.test(c)));
ok('Instagram: another account = bad', (await checkInstagram('k', 'techin20sec')).state === 'bad');
igNet(null, [400, { error: { code: 190 } }]); ok('Instagram 190 (cancelled key) = bad', (await checkInstagram('k', 'webin20sec')).state === 'bad');
igNet(null, [401, {}]); ok('Instagram 401 = bad', (await checkInstagram('k', 'webin20sec')).state === 'bad');
igNet([403, { error: { code: 10 } }]); ok('Instagram: publish permission gone = bad', (await checkInstagram('k', 'webin20sec')).state === 'bad');
igNet(null, [400, { error: { code: 4 } }]); ok('Instagram limit = unsure', (await checkInstagram('k', 'webin20sec')).state === 'unsure');
igNet(null, [503, {}]); ok('Instagram 503 = unsure', (await checkInstagram('k', 'webin20sec')).state === 'unsure');
net(() => null); ok('no network = unsure', (await checkInstagram('k', 'webin20sec')).state === 'unsure' && (await checkYouTube('r', 'i', 's')).state === 'unsure');
ok('no saved key = bad', (await checkInstagram('', 'x')).state === 'bad' && (await checkYouTube('', 'i', 's')).state === 'bad');
net((u) => (/token/.test(u.pathname) ? [400, { error: 'invalid_grant' }] : null)); ok('YouTube invalid_grant = bad', (await checkYouTube('r', 'i', 's')).state === 'bad');
net((u) => (/token/.test(u.pathname) ? [200, { access_token: 'a' }] : [200, { items: [{ id: 'UC1' }] }]));
ok('YouTube good; another channel = bad', (await checkYouTube('r', 'i', 's', 'UC1')).state === 'ok' && (await checkYouTube('r', 'i', 's', 'UC2')).state === 'bad');

// through the Worker with a stored approval: outside the hour nothing is asked; inside it a cancelled key is recorded and nothing is written to Instagram or YouTube
const RL = 'showreel-c3-x', cp = { [RL]: { channel: 'c3', caption: 'Why x?\nbody', hashtags: [] } }, head = async () => ({ uploaded: new Date('2026-12-23T10:00:00Z') });
const sig = await reviewSig({ REELS: { head } }, RL, cp[RL]), rows = {}, pushes = [];
const stmt = (q) => { let a = []; return { bind(...x) { a = x; return this; }, all: async () => ({ results: /FROM reel_review/.test(q) ? [{ reel: RL, state: 'approved', day: '2026-12-24', time: '20:00', sig, at: '2026-12-23T15:00:00Z' }] : /FROM ig_tokens/.test(q) ? [{ slot: 3, token: 'dead' }] : /FROM yt_conn/.test(q) ? [{ ch: 'c3', refresh: 'r', channel_id: 'UC3' }] : [] }),
  first: async () => (/FROM upload_watch/.test(q) ? rows[a[0]] || null : null),
  run: async () => { if (/INTO upload_watch/.test(q)) rows[a[0]] = { state: a[1], why: a[2], bad: a[3], last: a[4] }; if (/INTO notif_log/.test(q)) pushes.push(a[0]); return { meta: { changes: 1 } }; } }; };
const env = { DB: { prepare: stmt, batch: async () => [], exec: async () => ({}) }, REELS: { head }, ASSETS: { fetch: async () => new Response(JSON.stringify(cp)) }, YT_CLIENT_ID: 'i', YT_CLIENT_SECRET: 's', VAPID_PUBLIC_KEY: 'x', VAPID_PRIVATE_KEY: 'x' };
net((u) => (/instagram/.test(u.hostname) ? [400, { error: { code: 190 } }] : /token/.test(u.pathname) ? [200, { access_token: 'a' }] : [200, { items: [{ id: 'UC3' }] }]));
ok('Worker: two hours before, nothing is asked', (await accessWatch(env, due - 120 * MIN)) === null && !calls.length);
await accessWatch(env, due - 60 * MIN); ok('Worker: first refusal, no alert yet', !pushes.length && rows[`ig:c3:${due}`].bad === 1 && rows[`yt:c3:${due}`].state === 'ok');
await accessWatch(env, due - 58 * MIN); ok('Worker: second refusal, one alert claimed', pushes.length === 1 && /^access:ig:c3/.test(pushes[0]));
ok('Worker: the only calls are reads and the key swap', calls.every((c) => /^GET \/(me|youtube\/v3\/channels)|^POST \/token$/.test(c)));
globalThis.fetch = real;
console.log(bad ? `upload-watch-test: ${bad} failed` : 'upload-watch-test: all passed'); process.exit(bad ? 1 : 0);
