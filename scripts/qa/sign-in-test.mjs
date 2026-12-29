// Sign-in test (25 Dec 2026): the second sign-in reads but never posts, switches or touches a key; wrong passwords are slowed, never locked.
// Runs src/worker.js on an in-memory SQLite; nothing leaves this machine. Run: node scripts/qa/sign-in-test.mjs
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('SIGN-IN TEST: skipped (no node:sqlite)'); process.exit(0); }
const { default: worker, mainOnly, TRY_FREE, TRY_GAP_MS, TRY_QUIET_MS } = await import('../../src/worker.js');
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const mkDb = () => { const sql = new DatabaseSync(':memory:'), stmt = (q) => { let a = []; const o = { bind(...x) { a = x; return o; }, async run() { return { meta: { changes: Number(sql.prepare(q).run(...a).changes) } }; },
  async first() { return sql.prepare(q).get(...a) || null; }, async all() { return { results: sql.prepare(q).all(...a) }; } }; return o; };
  return { sql, exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const x of l) await x.run(); } }; };
const ASSETS = { fetch: async () => new Response('{}') }, base = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', BASIC_AUTH_USER_2: 'v', BASIC_AUTH_PASS_2: 'q', ASSETS };
const live = mkDb(); let env = { ...base, DB: live }, out = 0; const ctx = { waitUntil() {} };
globalThis.fetch = async () => { out++; return new Response('{}'); };   // no real network
const realTimeout = globalThis.setTimeout; globalThis.setTimeout = (f, ms, ...a) => realTimeout(f, ms === 700 ? 0 : ms, ...a);
const realNow = Date.now; let skew = 0; Date.now = () => realNow() + skew;
const login = (u, p, ip = '1.1.1.1') => worker.fetch(new Request('https://t/login', { method: 'POST', headers: { 'CF-Connecting-IP': ip }, body: new URLSearchParams({ username: u, password: p }) }), env, ctx);
const ck = (r) => (r.headers.get('Set-Cookie') || '').split(';')[0];
const one = ck(await login('u', 'p')), two = ck(await login('v', 'q'));
ok('both sign-ins work', /aq_session=v1/.test(one) && /aq_session=v2/.test(two));
const call = (cookie, method, path, body, more = {}) => worker.fetch(new Request('https://t' + path, { method, headers: { ...(cookie ? { Cookie: cookie } : {}), 'X-Requested-With': 'reel', ...more }, body: body ? JSON.stringify(body) : undefined }), env, ctx);

const writes = [['POST', '/api/post', { reel: 'showreel-x' }], ['POST', '/api/post/sign', { reel: 'showreel-x' }], ['POST', '/api/post/status', { reel: 'showreel-x', state: 'posted' }], ['POST', '/api/post/claim', {}],
  ['POST', '/api/auto', { ch: 'web', off: true }], ['POST', '/api/auto', { reel: 'showreel-x', hold: true }], ['POST', '/api/trial/status', { day: '2026-12-25', state: 'posted' }], ['POST', '/api/trial/hand', {}],
  ['PUT', '/api/uploaded/showreel-x', { on: true }], ['POST', '/api/uploaded/import', { ids: {} }], ['POST', '/api/shorts', { key: 'x' }], ['POST', '/api/perf/ingest', {}], ['POST', '/api/yt/access?ch=web'], ['GET', '/yt/connect?ch=web']];
for (const [m, p, b] of writes) { const r = await call(two, m, p, b), j = await r.json().catch(() => ({}));
  ok(`second sign-in refused: ${m} ${p}${b && b.hold ? ' (hold)' : ''}`, r.status === 403 && /main sign-in/.test(j.message || '')); }
ok('a refusal starts nothing outside', out === 0);
for (const p of ['/api/auto', '/api/trial', '/api/uploaded', '/api/shorts', '/api/post']) ok(`second sign-in still reads ${p}`, (await call(two, 'GET', p)).status === 200);
ok('main sign-in switches a channel off', (await call(one, 'POST', '/api/auto', { ch: 'web', off: true })).status === 200);
ok('main sign-in switches it on again', (await call(one, 'POST', '/api/auto', { ch: 'web', off: false })).status === 200);
ok('main sign-in marks a reel', (await call(one, 'PUT', '/api/uploaded/showreel-x', { on: true })).status === 200);
ok('main sign-in reaches Post now', ![401, 403].includes((await call(one, 'POST', '/api/post', { reel: 'showreel-x' })).status));
ok('main sign-in reaches YouTube connect', (await call(one, 'GET', '/yt/connect?ch=web')).status !== 403);
ok('signed out is still refused', (await call('', 'POST', '/api/auto', { ch: 'web', off: true })).status === 401);
ok('comments: replying, deleting and drafts need the main sign-in, by any method', ['reply', 'delete', 'skip', 'drafts'].every((x) => mainOnly('POST', '/api/comments/' + x)) && mainOnly('DELETE', '/api/comments') && !mainOnly('GET', '/api/comments'));
ok('odd paths do not slip past', mainOnly('DELETE', '/api/auto') && mainOnly('PATCH', '/api/post/x') && !mainOnly('GET', '/api/auto') && !mainOnly('POST', '/api/push/subscribe'));

for (const store of ['database', 'memory (database down)']) {
  const ip = store[0] === 'd' ? '2.2.2.2' : '3.3.3.3';
  env = { ...base, DB: store[0] === 'd' ? live : { exec: async () => { throw new Error('limit'); }, prepare: () => { throw new Error('limit'); }, batch: async () => { throw new Error('limit'); } } };
  const first = []; for (let i = 0; i < TRY_FREE; i++) first.push((await login('u', 'bad' + i, ip)).status);
  ok(`${store}: ${TRY_FREE} wrong tries answer at once`, first.every((x) => x === 401));
  const w = await login('u', 'bad', ip), h = Number(w.headers.get('Retry-After'));
  ok(`${store}: the next one waits, at most ${TRY_GAP_MS / 1e3} s, and says so`, w.status === 429 && h > 0 && h <= TRY_GAP_MS / 1e3 && /Wait \d+ second/.test(await w.text()));
  ok(`${store}: another network is not slowed`, (await login('u', 'p', ip + '9')).status === 303);
  ok(`${store}: a device already signed in is not slowed`, (await call(one, 'GET', '/', null, { 'CF-Connecting-IP': ip })).status === 200);
  skew += 20e3; await login('u', 'bad', ip); skew += 11e3;
  ok(`${store}: a refused try does not lengthen the wait; the right password then works`, (await login('u', 'p', ip)).status === 303);
  if (store[0] === 'd') ok('database: the count is really kept in the database', live.sql.prepare('SELECT COUNT(*) AS c FROM sign_try').get().c === 0 && (await login('u', 'bad', '9.9.9.9')).status === 401 && live.sql.prepare('SELECT COUNT(*) AS c FROM sign_try').get().c === 1);
  ok(`${store}: signing in clears the count`, (await login('u', 'bad', ip)).status === 401);
}
env = { ...base, DB: live };
const burst = await Promise.all(Array.from({ length: 60 }, (_, i) => login('u', 'b' + i, '4.4.4.4')));
ok('60 tries at once: only the free ones are checked', burst.filter((r) => r.status === 401).length === TRY_FREE);
const hdr = (pass, ip) => call('', 'GET', '/showreels/captions.json', null, { Authorization: 'Basic ' + btoa('u:' + pass), 'CF-Connecting-IP': ip });
ok('the header way in works', (await hdr('p', '5.5.5.5')).status === 200);
const hs = []; for (let i = 0; i < TRY_FREE + 2; i++) hs.push((await hdr('no' + i, '5.5.5.5')).status);
ok('and is slowed the same way', hs.slice(0, TRY_FREE).every((x) => x === 401) && hs.slice(TRY_FREE).every((x) => x === 429));
// the sign-in page must not say whether a password in the header is right: it answers the same for both, however often it is asked
const lg = async (pass, more = {}) => { const r = await call('', 'GET', '/login', null, { Authorization: 'Basic ' + btoa('u:' + pass), 'CF-Connecting-IP': '6.6.6.6', ...more }); return r.status + (r.headers.get('Location') || '') + (await r.text()); };
ok('the sign-in page answers a right and a wrong header password alike', (await lg('p')) === (await lg('no')) && (await lg('p')).startsWith('200'));
ok('and still sends a signed-in device on', (await call(((await login('u', 'p', '6.6.6.7')).headers.get('Set-Cookie') || '').split(';')[0], 'GET', '/login')).status === 303);
for (let i = 0; i < TRY_FREE; i++) await login('u', 'z' + i, `2001:db8:1:2::${i + 1}`);
ok('one IPv6 network counts as one', (await login('u', 'z', '2001:db8:1:2::ffff')).status === 429);
skew += TRY_QUIET_MS + 1e3; ok('an hour of quiet starts over', (await login('u', 'z', '2001:db8:1:2::1')).status === 401 && env.DB.sql.prepare('SELECT MIN(n) AS n FROM sign_try').get().n === 1);
ok('no address is stored', !/2001:db8|5\.5\.5\.5/.test(JSON.stringify(env.DB.sql.prepare('SELECT * FROM sign_try').all())));
console.log(bad ? `SIGN-IN TEST: ${bad} FAILED` : 'SIGN-IN TEST: PASS'); process.exit(bad ? 1 : 0);
