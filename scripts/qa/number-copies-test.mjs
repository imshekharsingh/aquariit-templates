// The ready-made number answers (client, 26 Dec 2026): served from the private store, and never old. Runs the real worker on a small database.
// Checks: the second ask reads one row and gives the same bytes; a save makes the next answer new, for that account only; a save that lands while an
// answer is being built never leaves an old copy behind; half a save changes nothing; a new day, a store fault and an unknown span build it fresh.
// Run: node scripts/qa/number-copies-test.mjs
let DatabaseSync;
try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('NUMBER COPIES TEST: skipped (this Node has no node:sqlite)'); process.exit(0); }
const { default: worker } = await import('../../src/worker.js');
const bad = [], ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) bad.push(m); };
const sql = new DatabaseSync(':memory:'); let asked = [], meanwhile = null, failAt = 0, batches = 0;
const stmt = (q, v = []) => { const go = (f) => { asked.push(q); if (meanwhile && /FROM ig_media m LEFT JOIN/.test(q)) { const m = meanwhile; meanwhile = null; const r = f(); m(); return r; } return f(); };
  return { q, bind: (...a) => stmt(q, a), first: async () => go(() => sql.prepare(q).get(...v) || null), all: async () => go(() => ({ results: sql.prepare(q).all(...v) })), run: async () => ({ meta: { changes: Number(sql.prepare(q).run(...v).changes) } }) }; };
const DB = { prepare: (q) => stmt(q), exec: async (q) => sql.exec(q), batch: async (l) => { if (/^INSERT|^UPDATE/.test(l[0].q) && ++batches === failAt) throw new Error('store fault'); sql.exec('BEGIN'); try { for (const s of l) await s.run(); sql.exec('COMMIT'); } catch (e) { sql.exec('ROLLBACK'); throw e; } } };
const box = new Map(); let broken = false;
const REELS = { get: async (k) => { if (broken) throw new Error('store fault'); return box.get(k) || null; }, put: async (k, t, o) => { if (broken) throw new Error('store fault'); box.set(k, { text: async () => t, customMetadata: { ...o.customMetadata } }); }, head: async () => null, delete: async (k) => { box.delete(k); }, list: async () => ({ objects: [], truncated: false }) };
const env = { DB, REELS, BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'pw-test', ASSETS: { fetch: async () => new Response('', { status: 404 }) } };
const go = (p, o = {}) => worker.fetch(new Request('https://x.test' + p, { redirect: 'manual', ...o }), env, { waitUntil() {}, passThroughOnException() {} });
const login = await go('/login', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: 'u', password: 'pw-test' }) });
const Cookie = (login.headers.get('set-cookie') || '').split(';')[0], H = { Cookie, 'X-Requested-With': 'reel', 'Content-Type': 'application/json' };
const get = async (p) => { asked = []; const r = await go(p, { headers: { Cookie } }); return { status: r.status, text: await r.text(), n: asked.filter((q) => /ig_|yt_|num_/.test(q)).length }; };
const views = (r, id) => JSON.parse(r.text).media.find((m) => m.ig_id === id)?.views;
const post = (i, v) => ({ ig_id: String(10000 + i), posted_at: `2026-12-${10 + (i % 15)}T08:00:00Z`, metrics: { views: v, reach: v, likes: 1, comments: 0, saves: 1, shares: 1, extra: { reels_skip_rate: 0.4 } } });
const save = async (username, media, o = {}) => (await go('/api/perf/ingest', { method: 'POST', headers: H, body: JSON.stringify({ day: '2026-12-26', slot: 1, account: { username, followers: 5 }, media, ...o }) }).catch(() => ({ status: 500 }))).status;
await get('/api/perf?account=web&days=90');   // tables
await save('web', [post(1, 100), post(2, 200)]); await save('tech', [post(3, 300)]);
const W = '/api/perf?account=web&days=90', T = '/api/perf?account=tech&days=90';
const a = await get(W), b = await get(W); await get(T);
ok(a.status === 200 && views(a, '10001') === 100 && a.n > 4, 'the first ask builds the answer from the database (' + a.n + ' questions)');
ok(b.n === 1 && b.text === a.text, 'the next ask gives the same answer with one database question');
await save('web', [post(1, 150)]); const c = await get(W), t = await get(T);
ok(views(c, '10001') === 150 && c.n > 4, 'after a save the next answer has the new number');
ok(t.n === 1, 'a save for one account leaves the others\' answers alone');
await save('web', [post(1, 160)], { snapshot: false, post_check: true }); ok(views(await get(W), '10001') === 160, 'a post check counts as a save too');
const x1 = await get(W + '&extra=1'), x2 = await get(W + '&extra=1'); ok(JSON.parse(x1.text).runs.length > 0 && x2.n === 1 && x2.text === x1.text && !JSON.parse((await get(W)).text).runs, 'the audit\'s longer answer has its own copy');
// a save that lands while the answer is being built
await save('web', [post(1, 170)]); let landed; meanwhile = () => { landed = 1; sql.exec("UPDATE ig_metrics SET views = 999 WHERE ig_id = '10001'"); sql.exec("UPDATE num_stamp SET n = n + 1 WHERE k = 'ig:web'"); };
const early = await get(W), late = await get(W); ok(landed && views(early, '10001') === 170 && views(late, '10001') === 999, 'a save during a build: the copy made just before it is never served again');
// half a save: 40 posts = 2 batches, the second one fails
batches = 0; failAt = 2; const st = await save('web', Array.from({ length: 40 }, (_, i) => post(i + 50, 7))).valueOf(); failAt = 0; const half = await get(W);
ok(st !== 200 && half.n === 1 && half.text === late.text, 'half a save keeps the last complete answer (save answered ' + st + ')');
await save('web', Array.from({ length: 40 }, (_, i) => post(i + 50, 7))); ok(JSON.parse((await get(W)).text).media.length === 42, 'the repeated save shows everything');
// another day, a store fault, a span nobody uses, an odd name
const key = 'cache/perf-web-90.json', k = box.get(key); k.customMetadata.stamp = k.customMetadata.stamp.replace(/\/.*/, '/2026-01-01'); ok((await get(W)).n > 4, 'a copy from another day is built again');
broken = true; const f = await get(W); broken = false; ok(f.status === 200 && f.n > 4 && JSON.parse(f.text).media.length === 42, 'if the private store fails, the answer still comes from the database');
const before = box.size; await get('/api/perf?account=web&days=33'); await get('/api/perf?account=' + encodeURIComponent('../v/x') + '&days=90'); ok(box.size === before, 'an unusual span or name makes no file');
ok([...box.keys()].every((q) => /^cache\/(perf-[\w.]+-\d+(-extra)?|yt-videos)\.json$/.test(q)), 'copies stay under cache/');
ok((await go(W, {})).status === 401, 'signed out: refused');
// trials (26 Dec 2026): shared with everyone or not, as Instagram says, and the views after one full day (the first reading 22 to 40 hours after posting)
{ const t0 = Date.now() - 5 * 864e5, at = (h) => new Date(t0 + h * 36e5).toISOString(), tr = (v, x = {}) => ({ ig_id: '77777', posted_at: at(0).slice(0, 19) + '+0000', metrics: { views: v, reach: v }, ...x }), one = async () => JSON.parse((await get(W)).text).media.find((m) => m.ig_id === '77777');
  await save('web', [tr(50, { shared: false })], { at: at(12) }); const e = await one(); await save('web', [tr(90)], { at: at(25) }); await save('web', [tr(400)], { at: at(31) }); await save('web', [tr(900)], { at: at(90) }); const l = await one();
  ok(e.shared === 0 && e.day1 === null && l.day1 === 90 && l.views === 900 && l.shared === 0, 'a trial: not shared, no day number before a full day, then the first reading after it (' + JSON.stringify([e.day1, l.day1, l.shared]) + ')');
  await save('web', [tr(950, { shared: true })], { at: at(96) }); ok((await one()).shared === 1, 'a trial shared on Instagram is known at the next read'); }
// YouTube
const yt = (v) => go('/api/yt/videos', { method: 'POST', headers: H, body: JSON.stringify({ ch: 'web', subscribers: 6, from: '2026-12-20T00:00:00Z', videos: [{ id: 'abcdefghijk', publishedAt: '2026-12-24T08:00:00Z', views: v }] }) });
await yt(10); const y1 = await get('/api/yt/videos'), y2 = await get('/api/yt/videos'); await yt(20); const y3 = await get('/api/yt/videos');
ok(y1.text === y2.text && y2.n === 1 && JSON.parse(y1.text).videos[0].views === 10 && JSON.parse(y3.text).videos[0].views === 20, 'YouTube numbers: one question when nothing changed, new after a save');
console.log('NUMBER COPIES TEST: ' + (bad.length ? 'FAIL' : 'PASS')); process.exit(bad.length ? 1 : 0);
