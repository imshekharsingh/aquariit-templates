// Probe feedback test (11 Dec 2026): GET /api/probe-feedback gives the NEW client feedback to the scheduled probe, STAGE_KEY only, read-only.
// Run: node scripts/qa/probe-feedback-test.mjs
let DatabaseSync;
try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('PROBE FEEDBACK TEST: skipped (no node:sqlite)'); process.exit(0); }
const { default: worker } = await import('../../src/worker.js');
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const sql = new DatabaseSync(':memory:');
const stmt = (q) => { let x = []; const o = { bind(...v) { x = v; return o; }, async run() { const r = sql.prepare(q).run(...x); return { meta: { changes: Number(r.changes) } }; },
  async first() { return sql.prepare(q).get(...x) || null; }, async all() { return { results: sql.prepare(q).all(...x) }; } }; return o; };
const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const y of l) await y.run(); } };
const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', STAGE_KEY: 'test-key', DB, ASSETS: { fetch: async () => new Response('{}') } };
const ctx = { waitUntil() {} };
const get = async (h, method = 'GET') => { const r = await worker.fetch(new Request('https://t/api/probe-feedback', { method, headers: h }), env, ctx); return { s: r.status, j: await r.json().catch(() => ({})) }; };
let r = await get({});
ok('without the key it is refused', r.s === 401);
r = await get({ 'X-Stage-Key': 'wrong' });
ok('a wrong key is refused', r.s === 401);
r = await get({ 'X-Stage-Key': 'test-key' });
ok('empty app: 200 and no items', r.s === 200 && Array.isArray(r.j.items) && r.j.items.length === 0);
const ins = (c, ch, b, st, fl, pr) => sql.prepare('INSERT INTO owner_feedback (created, channel, body, state, flag, priority, note) VALUES (?,?,?,?,?,?,?)').run(c, ch, b, st, fl, pr, 'secret note');
ins('2026-12-11T08:00:00Z', 'tech', 'DRAFT showreel-tech-x #2: Not yet: the number is too small', 'new', null, null);
ins('2026-12-11T09:00:00Z', null, 'old and done', 'done', 'done', null);
ins('2026-12-11T10:00:00Z', 'web', 'fix this now', 'new', null, '1');
ins('2026-12-11T11:00:00Z', 'web', 'closed one', 'new', 'closed', null);
r = await get({ 'X-Stage-Key': 'test-key' });
ok('only new, not-closed items, oldest first', r.j.items.length === 2 && r.j.items[0].text.startsWith('DRAFT showreel-tech-x #2') && r.j.items[1].text === 'fix this now');
ok('item fields: id, created, channel, text, priority', r.j.items[0].id > 0 && r.j.items[0].created === '2026-12-11T08:00:00Z' && r.j.items[0].channel === 'tech' && r.j.items[0].priority === false && r.j.items[1].priority === true);
ok('no notes or other columns leak', Object.keys(r.j.items[0]).sort().join() === 'channel,created,id,priority,text' && !JSON.stringify(r.j).includes('secret'));
r = await get({ 'Authorization': 'Bearer test-key' });
ok('the session proxy form (Authorization: Bearer) works too', r.s === 200 && r.j.items.length === 2);
r = await get({ 'X-Stage-Key': 'test-key' }, 'POST');
ok('read-only: POST is refused and changes nothing', r.s === 405 && sql.prepare("SELECT COUNT(*) c FROM owner_feedback WHERE state='new'").get().c === 3);
console.log(bad ? `PROBE FEEDBACK TEST: ${bad} FAILED` : 'PROBE FEEDBACK TEST: all passed'); process.exit(bad ? 1 : 0);
