// src/numbers.js: the four number reads a day are started once per slot, started again when they don't arrive, never outside a slot.
// Then the site: a full read is remembered (last read time), a post check is not. Nothing real is called. Run: node scripts/qa/numbers-test.mjs
let DatabaseSync;
try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('NUMBERS TEST: skipped (this Node has no node:sqlite)'); process.exit(0); }
const { readSlot, readDue, numbersTick, backlogTick, READ_SLOTS } = await import('../../src/numbers.js');
const bad = [], ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) bad.push(m); };
const at = (hm, d = '2026-12-27') => Date.parse(`${d}T${hm}:00+05:30`), M = 6e4;
const sql = new DatabaseSync(':memory:');
const stmt = (q, v = []) => ({ bind: (...a) => stmt(q, a), first: async () => sql.prepare(q).get(...v) || null, all: async () => ({ results: sql.prepare(q).all(...v) }), run: async () => ({ meta: { changes: Number(sql.prepare(q).run(...v).changes) } }) });
const db = { prepare: (q) => stmt(q), batch: async (l) => { for (const s of l) await s.run(); } };
const calls = []; let status = 204; const f = async (u, o) => { calls.push([u, JSON.parse(o.body)]); return { status }; };
const tick = (t) => numbersTick(db, 'k', 'a/b', t, f), read = (t) => sql.prepare('INSERT OR REPLACE INTO ig_reads (username, at, posts) VALUES (?, ?, 1)').run('w', new Date(t).toISOString());

ok(READ_SLOTS.length === 4 && readSlot(at('05:44')) === null && readSlot(at('05:46')).kind === 'full' && readSlot(at('12:01')).kind === 'numbers' && readSlot(at('15:00')) === null && readSlot(at('23:59')).key === '2026-12-27 23:00', 'the slots: 5:45, 12, 6 and 11 PM India time');
ok((await tick(at('12:05', '2026-12-25'))) === null, 'no read before Sat 26 Dec');
ok(!readDue(at('12:10'), readSlot(at('12:10')), null, at('12:05')), 'a read that already came in is not started again');
await tick(at('05:46')); await tick(at('05:48')); await tick(at('05:50'));
ok(calls.length === 1 && /ig-collect\.yml\/dispatches$/.test(calls[0][0]) && calls[0][1].inputs.read === 'full', 'the morning slot starts one full read');
await tick(at('06:03')); ok(calls.length === 2, 'not arrived after 15 minutes: started again');
read(at('06:06')); await tick(at('06:20')); await tick(at('07:00')); ok(calls.length === 2, 'arrived: left alone');
status = 500; await tick(at('12:00')); status = 204; await tick(at('12:02')); await tick(at('12:04')); ok(calls.length === 4 && calls[3][1].inputs.read === 'numbers', 'GitHub refused: the next tick tries again, once it is in it waits');
for (let t = at('18:00'); t < at('20:30'); t += 2 * M) await tick(t); ok(calls.length === 7, 'never more than three starts for one slot');
await Promise.all([tick(at('23:00')), tick(at('23:00'))]); ok(calls.length === 8, 'two timers at once start it once');

{ const B = { on: true, from: '2026-12-25', reels: ['a', 'b'] }, n = () => calls.length, n0 = n(), go2 = (t, b = B) => backlogTick(db, 'k', 'a/b', b, t, f), up = (k, t) => sql.prepare('INSERT OR REPLACE INTO shorts_post (key, at) VALUES (?, ?)').run(k, new Date(t).toISOString()), d = '2026-12-26';
  await go2(at('09:05', d)); await go2(at('09:08', d), { ...B, on: false }); await go2(at('11:32', d)); ok(n() === n0, 'older Shorts: nothing before 9:07, after 11:30 or when switched off');
  await go2(at('09:08', d)); await go2(at('09:10', d)); ok(n() === n0 + 1 && /yt-backlog\.yml/.test(calls[n0][0]) && calls[n0][1].inputs.dry === '0', 'older Shorts: started once at 9:07');
  await go2(at('09:30', d)); await go2(at('09:52', d)); await go2(at('10:20', d)); ok(n() === n0 + 3, 'older Shorts: tried again while nothing is up, 3 starts at most');
  up('a', at('09:12', '2026-12-28')); await go2(at('09:14', '2026-12-28')); ok(n() === n0 + 3, 'older Shorts: one is up today, nothing more'); await go2(at('09:08', '2026-12-29')); ok(n() === n0 + 4, 'older Shorts: the next morning goes on');
  up('b', at('09:12', '2026-12-29')); await go2(at('09:08', '2026-12-30')); ok(n() === n0 + 4, 'older Shorts: all up, it stops'); }

// the site remembers a read, and gives its time with the numbers
const { default: worker } = await import('../../src/worker.js');
const env = { DB: { prepare: (q) => stmt(q), batch: db.batch, exec: async (q) => sql.exec(q) }, BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'pw-test', ASSETS: { fetch: async () => new Response('', { status: 404 }) } };
const go = (p, o = {}) => worker.fetch(new Request('https://x.test' + p, { redirect: 'manual', ...o }), env, { waitUntil() {}, passThroughOnException() {} });
const login = await go('/login', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: 'u', password: 'pw-test' }) });
const Cookie = (login.headers.get('set-cookie') || '').split(';')[0], H = { 'Content-Type': 'application/json', 'X-Requested-With': 'reel', Cookie };
const send = (t, x = {}) => go('/api/perf/ingest', { method: 'POST', headers: H, body: JSON.stringify({ day: '2026-12-25', at: new Date(t).toISOString(), slot: 1, account: { username: 'webin20sec', followers: 1 }, media: [{ ig_id: '12345678', posted_at: '2026-12-24T08:30:00Z', caption: 'a', metrics: { views: 5, reach: 4 } }], ...x }) });
const got = async () => (await (await go('/api/perf?account=webin20sec', { headers: { Cookie } })).json()).read_at;
ok((await send(at('12:03'))).status === 200 && (await got()) === new Date(at('12:03')).toISOString(), 'a read is remembered and sent with the numbers');
await send(at('14:05'), { post_check: true }); ok((await got()) === new Date(at('12:03')).toISOString(), 'a post check of the latest five does not count as a read');
console.log('NUMBERS TEST: ' + (bad.length ? 'FAIL' : 'PASS')); process.exit(bad.length ? 1 : 0);
