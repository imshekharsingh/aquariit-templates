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
const stmt = (q) => { const st = { a: [], bind(...a) { st.a = a; return st; }, run: () => wait(() => { const r = sql.prepare(q).run(...st.a); return { meta: { changes: r.changes } }; }), first: () => wait(() => sql.prepare(q).get(...st.a) || null), all: () => wait(() => ({ results: sql.prepare(q).all(...st.a) })) }; return st; };
const DB = { exec: (q) => wait(() => { sql.exec(q); }), prepare: stmt, batch: (l) => (hang ? new Promise(() => {}) : (async () => { const o = []; for (const y of l) o.push(await y.run()); return o; })()) };
const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', DB, REELS: { head: async () => null, list: async () => ({ objects: [] }) }, ASSETS: { fetch: async () => new Response('{}') } }, ctx = { waitUntil() {} };
const lg = await worker.fetch(new Request('https://t/login', { method: 'POST', body: new URLSearchParams({ username: 'u', password: 'p' }) }), env, ctx);
const Cookie = (lg.headers.get('Set-Cookie') || '').split(';')[0], get = (p) => worker.fetch(new Request('https://t' + p, { headers: { Cookie } }), env, ctx);
const within = (pr, ms) => Promise.race([pr.then((r) => r.status, () => 'error'), new Promise((r) => setTimeout(() => r('stuck'), ms))]);
for (const p of ['/api/review', '/api/auto', '/api/uploaded', '/api/trial', '/api/lab', '/api/shorts']) {
  hang = true; const first = await within(get(p), 60);   // this request dies while its tables are being made
  hang = false; const next = await within(get(p), 1500);
  ok(`${p}: the request after a dead one still answers (first ${first}, next ${next})`, first === 'stuck' && next === 200); }
console.log(fails.length ? `DB READY TEST: ${fails.length} FAILED` : 'DB READY TEST: PASS'); process.exit(fails.length ? 1 : 0);
