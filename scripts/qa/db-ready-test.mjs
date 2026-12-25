// A request that ends early must never block the ones after it (live 23 Dec 2026: /api/review and /api/auto answered 503 for every request, because
// the "create the tables" promise was shared between requests and the request that made it was gone). The fake database hangs on the first
// request's CREATE TABLE, as on Workers; the next request must still get its answer. Also: the source keeps no shared pending promise.
import { readFileSync } from 'node:fs';
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('DB READY TEST: skipped (no node:sqlite)'); process.exit(0); }
const worker = (await import('../../src/worker.js')).default, fails = [];
const ok = (m, c) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails.push(m); };
const src = readFileSync(new URL('../../src/worker.js', import.meta.url), 'utf8');
ok('no table promise is shared between requests', !/\b(\w+Ready) = \1 \|\|/.test(src));
const sql = new DatabaseSync(':memory:'); let hang = false;
const wait = (f) => (hang ? new Promise(() => {}) : Promise.resolve().then(f));
const stmt = (q, args = []) => { const st = { a: args, bind: (...a) => stmt(q, a), run: () => wait(() => { const r = sql.prepare(q).run(...st.a); return { meta: { changes: r.changes } }; }), first: () => wait(() => sql.prepare(q).get(...st.a) || null), all: () => wait(() => ({ results: sql.prepare(q).all(...st.a) })) }; return st; };
const DB = { exec: (q) => wait(() => { sql.exec(q); }), prepare: stmt, batch: (l) => (hang ? new Promise(() => {}) : (async () => { const o = []; for (const y of l) o.push(await y.run()); return o; })()) };
const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', DB, REELS: { head: async () => null, list: async () => ({ objects: [] }) }, ASSETS: { fetch: async () => new Response('{}') } }, ctx = { waitUntil() {} };
const lg = await worker.fetch(new Request('https://t/login', { method: 'POST', body: new URLSearchParams({ username: 'u', password: 'p' }) }), env, ctx);
const Cookie = (lg.headers.get('Set-Cookie') || '').split(';')[0], get = (p) => worker.fetch(new Request('https://t' + p, { headers: { Cookie } }), env, ctx);
const within = (pr, ms) => Promise.race([pr.then((r) => r.status, () => 'error'), new Promise((r) => setTimeout(() => r('stuck'), ms))]);
for (const p of ['/api/review', '/api/auto', '/api/uploaded', '/api/trial', '/api/lab', '/api/shorts', '/api/yt/videos']) {
  hang = true; const first = await within(get(p), 60);   // this request dies while its tables are being made
  hang = false; const next = await within(get(p), 1500);
  ok(`${p}: the request after a dead one still answers (first ${first}, next ${next})`, first === 'stuck' && next === 200); }
// the Library's YouTube list: one channel's read replaces that channel only, keeps watch time, and a fault is never an empty list
{ const post = (b, h = {}) => worker.fetch(new Request('https://t/api/yt/videos', { method: 'POST', headers: { Cookie, 'X-Requested-With': 'reel', ...h }, body: JSON.stringify(b) }), env, ctx), list = async () => (await get('/api/yt/videos')).json();
  const V = (id, more = {}) => ({ id, reel: 'showreel-a', title: 'T', publishedAt: '2026-12-24T10:00:00Z', views: 5, likes: 0, comments: null, seconds: 20, status: 'public', fault: '', ...more }), from = '2026-12-23T00:00:00Z';
  await post({ ch: 'web', subscribers: 6, from, videos: [V('aaaaaaaaaaa', { watchSeconds: 9, watchPct: 45 }), V('bbbbbbbbbbb')] }); await post({ ch: 'tech', subscribers: 0, from, videos: [V('ccccccccccc', { reel: null, publishedAt: '2026-12-25T10:00:00Z' })] });
  await new Promise((r) => setTimeout(r, 5)); await post({ ch: 'web', subscribers: 7, from, videos: [V('aaaaaaaaaaa', { views: 9 })] }); const l = await list(), a = l.videos.find((v) => v.id === 'aaaaaaaaaaa');
  ok('YouTube list: a deleted Short goes, the other channel stays, newest first', l.videos.map((v) => v.id[0]).join('') === 'ca' && l.channels.web.subscribers === 7 && l.channels.tech.subscribers === 0);
  ok('YouTube list: new views, watch time kept, a hidden count is null', a.views === 9 && a.watchSeconds === 9 && a.comments === null && a.url.endsWith(a.id) && l.videos[0].reel === null);
  ok('YouTube list: a bad or cross-site write is refused', (await post({ ch: 'x', from, videos: [] })).status === 400 && (await post({ ch: 'web', from, videos: [V('no')] })).status === 400 && (await post({ ch: 'web', from, videos: [] }, { 'X-Requested-With': '' })).status === 403 && (await list()).videos.length === 2);
  const real = env.DB; env.DB = { ...real, batch: async () => { throw new Error('D1 fault'); } }; ok('YouTube list: a store fault answers 503', (await get('/api/yt/videos')).status === 503); env.DB = real; }
console.log(fails.length ? `DB READY TEST: ${fails.length} FAILED` : 'DB READY TEST: PASS'); process.exit(fails.length ? 1 : 0);
