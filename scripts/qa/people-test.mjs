// Guests in the studio app (29 Dec 2026, src/people.js): switched off nothing changes; switched on a guest reaches /team/ and nothing else, answers only for their
// channels, never over the owner, and writes the very rows the owner's own answer writes. In-memory SQLite, no network. Run: node scripts/qa/people-test.mjs
import { readFileSync, readdirSync } from 'node:fs';
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('PEOPLE TEST: skipped (no node:sqlite)'); process.exit(0); }
const { default: worker, listApprovals } = await import('../../src/worker.js'), { cleanCode, CODE_MS, OWN_CODE_MS, DEVICE_MS } = await import('../../src/people.js');
const { default: PLAN } = await import('../../design/trial-plan.json', { with: { type: 'json' } });
let bad = 0, n = 0; const ok = (t, c) => { n++; if (!c) { bad++; console.log('FAIL ' + t); } };
const realNow = Date.now, START = Date.parse('2026-12-29T06:00:00Z'), t0 = realNow(); let skew = 0, tick = 0; Date.now = () => START + (realNow() - t0) + skew + (tick += 2);
const RD = globalThis.Date; globalThis.Date = class extends RD { constructor(...a) { if (a.length) super(...a); else super(RD.now()); } }; Date.now = RD.now;
// the app makes each table once per process, so a table made for one test database is made in all of them (the people tables look after themselves)
let sqlSeen = []; const dbs = [], ddl = []; const made = (q) => { if (!/^CREATE /i.test(q) || /people/.test(q)) return false; if (!ddl.includes(q)) { ddl.push(q); for (const d of dbs) d.exec(q); } return true; };
const mkDb = () => { const sql = new DatabaseSync(':memory:'); for (const q of ddl) sql.exec(q); dbs.push(sql);
  const stmt = (q) => { sqlSeen.push(q); let a = []; const o = { bind(...x) { a = x; return o; }, async run() { return made(q) ? { meta: { changes: 0 } } : { meta: { changes: Number(sql.prepare(q).run(...a).changes) } }; }, async first() { return sql.prepare(q).get(...a) || null; }, async all() { return { results: sql.prepare(q).all(...a) }; } }; return o; };
  return { sql, exec: async (q) => { sqlSeen.push(q); if (!made(q)) sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const x of l) await x.run(); } }; };
const film = (ch, day, at, more = {}) => ({ channel: ch, postOn: day, postAt: at, caption: 'Words 🍞\nmore', hashtags: ['#a'], looked: { ok: true, line: 'ok', at: '2026-12-28T00:00:00Z' }, ...more });
const caps = { 'showreel-tech-a': film('tech', '2026-12-30', '14:00', { title: 'Tech A' }), 'showreel-tech-late': film('tech', '2026-12-29', '09:00'), 'showreel-tech-hidden': film('tech', '2026-12-30', '14:00', { hidden: true }), 'showreel-tech-raw': film('tech', '2026-12-31', '14:00', { looked: undefined }),
  'showreel-web-a': film('web', '2026-12-30', '14:00'), 'showreel-ptest-trial': film('web', '2026-12-30', '13:00'), 'showreel-toggle-p1': film('toggle', '2026-12-30', '12:00'), 'showreel-toggle-p2': film('toggle', '2026-12-30', '16:00'), 'showreel-aquarii-x': film('aquarii', '2026-12-30', '18:30'), 'showreel-tech-far': film('tech', '2027-02-20', '14:00') };
PLAN.queue.length = 0; PLAN.reposts.length = 0; PLAN.queue.push({ day: '2026-12-30', reel: 'showreel-ptest-trial', kind: 'experiment', first_line: 'First?', at: '13:00' });
let up1 = Date.parse('2026-12-28T00:00:00Z'); const mkStore = () => { const gone = new Set(), obj = (k) => ({ uploaded: new Date(k.includes('tech-a') ? up1 : START - 1e8), size: 10, httpEtag: '"x"', body: 'film', key: k });
  return { gone, head: async (k) => (/^(v|c)\/showreel-/.test(k) && !gone.has(k) ? obj(k) : null), get: async (k) => (/^(v|c)\/showreel-/.test(k) ? obj(k) : null), list: async () => ({ objects: [], truncated: false }), put: async () => {}, delete: async () => {} }; };
const ASSETS = { fetch: async (r) => new Response(new URL(r.url).pathname.endsWith('captions.json') ? JSON.stringify(caps) : `asset ${new URL(r.url).pathname}`) };
const base = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', BASIC_AUTH_USER_2: 'v', BASIC_AUTH_PASS_2: 'q', ASSETS, GH_WAKE_TOKEN: 't' };
const mkEnv = (on) => ({ ...base, DB: mkDb(), REELS: mkStore(), ...(on === undefined ? {} : { PEOPLE: on }) });
let out = [], wait = []; const ctx = { waitUntil: (p) => wait.push(p) }; globalThis.fetch = async (u, o) => { out.push(String(u) + ' ' + ((o && o.body) || '')); return new Response('{}', { status: 200 }); };
const st = globalThis.setTimeout; globalThis.setTimeout = (f, ms, ...a) => st(f, ms === 700 ? 0 : ms, ...a);
const hit = (env, ck, method, path, body, more = {}) => worker.fetch(new Request('https://t' + path, { method, headers: { ...(ck ? { Cookie: ck } : {}), 'X-Requested-With': 'reel', 'Content-Type': 'application/json', ...more }, body: body && method !== 'GET' && method !== 'HEAD' ? JSON.stringify(body) : undefined }), env, ctx);
const json = async (r) => ({ status: r.status, ...(await r.json().catch(() => ({}))) });
const login = async (env, u, p) => ((await worker.fetch(new Request('https://t/login', { method: 'POST', body: new URLSearchParams({ username: u, password: p }) }), env, ctx)).headers.get('Set-Cookie') || '').split(';')[0];
const flat = (o) => (Array.isArray(o) ? o : Object.values(o)).map((x) => Object.values(x).join('|')).join('\n');

// ---- 1. off (and unset, and mistyped): no guest address answers, nothing about people is asked of the database, no table is made
for (const sw of [undefined, 'off', 'ON', '']) { const env = mkEnv(sw), o = await login(env, 'u', 'p'); sqlSeen = []; const g = 'aq_team=' + 'a'.repeat(43);
  ok(`off (${sw}): joining is refused`, (await hit(env, '', 'POST', '/team/api/join', { code: 'x' })).status === 401);
  ok(`off (${sw}): a guest's cookie is nothing`, (await hit(env, g, 'GET', '/team/api/list')).status === 401 && (await hit(env, g, 'GET', '/team/film/showreel-tech-a.mp4')).status === 401);
  ok(`off (${sw}): no people list for the owner`, (await hit(env, o, 'GET', '/api/people')).status === 404 && (await hit(env, o, 'POST', '/api/people', { act: 'invite', name: 'A', can: [], chans: ['web'] })).status === 404);
  ok(`off (${sw}): the owner approves as before`, (await json(await hit(env, o, 'POST', '/api/review', { key: 'showreel-tech-a', act: 'approve', day: '2026-12-30', time: '14:00' }))).ok === true);
  ok(`off (${sw}): the database never hears of people`, !sqlSeen.some((q) => /people/i.test(q)) && !env.DB.sql.prepare("SELECT 1 FROM sqlite_master WHERE name LIKE 'people%'").get()); }

// ---- 2. inviting and joining
const env = mkEnv('on'); let own = await login(env, 'u', 'p'); const two = await login(env, 'v', 'q'), ppl = (b, ck = own) => hit(env, ck, 'POST', '/api/people', b).then(json);
ok('on, nobody invited: an empty list and still no table', (await json(await hit(env, own, 'GET', '/api/people'))).people.length === 0 && !env.DB.sql.prepare("SELECT 1 FROM sqlite_master WHERE name LIKE 'people%'").get());
ok('the second sign-in cannot invite or look', (await ppl({ act: 'invite', name: 'X', can: [], chans: ['web'] }, two)).status === 403 && (await hit(env, two, 'GET', '/api/people')).status === 403);
{ const say = async (pw, m, p) => { const r = await hit(env, '', m, p, { code: 'AAAA-BBBB-CCCC', act: 'invite', name: 'X', can: [], chans: ['web'] }, { Authorization: 'Basic ' + btoa('u:' + pw), 'CF-Connecting-IP': '3.3.3.' + pw.length }); return r.status + (await r.text()); };
  for (const [m, p] of [['GET', '/api/people'], ['POST', '/api/people'], ['POST', '/team/api/join'], ['GET', '/team/api/list']]) ok(`a password sent with the request tells nothing: ${m} ${p}`, (await say('p', m, p)) === (await say('wrong', m, p)) && /^40[13]/.test(await say('p', m, p))); }
ok('signed out cannot invite', (await ppl({ act: 'invite', name: 'X', can: [], chans: ['web'] }, '')).status === 403);
ok('without the app\u2019s own header nothing is written', (await hit(env, own, 'POST', '/api/people', { act: 'invite', name: 'X', can: [], chans: ['web'] }, { 'X-Requested-With': '' })).status === 403);
for (const [t, b] of [['no channel', { chans: [] }], ['Aquarii', { chans: ['tech', 'aquarii'] }], ['an unknown power', { can: ['approve', 'keys'] }], ['no name', { name: '  ' }]]) ok('refused: ' + t, (await ppl({ act: 'invite', name: 'Zed', can: ['approve'], chans: ['tech'], ...b })).status === 400);
const inv = await ppl({ act: 'invite', name: 'Asha', can: ['approve'], chans: ['tech', 'toggle'] }), codeOf = (j) => j.link.split('#')[1];
ok('an invitation is a link with 128 bits after #', /^https:\/\/t\/team\/join\/#[\w-]{22}$/.test(inv.link)); ok('the same name twice is refused', (await ppl({ act: 'invite', name: 'asha', can: [], chans: ['web'] })).status === 409);
const join = (code, ip = '7.7.7.7', ck = '') => hit(env, ck, 'POST', '/team/api/join', { code }, { 'CF-Connecting-IP': ip }), cookie = (r) => (r.headers.get('Set-Cookie') || '').split(';')[0];
ok('opening the link does not use it up', /asset \/team\/join\//.test(await (await hit(env, '', 'GET', '/team/join/')).text()));
ok('the owner cannot use it up by mistake', (await join(codeOf(inv), '7.7.7.7', own)).status === 409);
const both = await Promise.all([join(codeOf(inv)), join(codeOf(inv))]), good = both.filter((r) => r.status === 200); ok('two at once: one gets in', good.length === 1);
const asha = cookie(good[0]), attrs = good[0].headers.get('Set-Cookie'); ok('their cookie: only for /team, not readable by a page', /^aq_team=[\w-]{43}$/.test(asha) && /Path=\/team;/.test(attrs) && /HttpOnly/.test(attrs) && /SameSite=Lax/.test(attrs) && /Secure/.test(attrs));
ok('used once, then dead', (await join(codeOf(inv))).status === 401);
const stored = JSON.stringify(['people', 'people_key', 'people_log'].map((t) => env.DB.sql.prepare('SELECT * FROM ' + t).all())); ok('no code and no cookie is stored', !stored.includes(codeOf(inv)) && !stored.includes(asha.slice(8)));
const someone = async (name, can, chans) => { const i = await ppl({ act: 'invite', name, can, chans }); return { id: i.id, ck: cookie(await join(codeOf(i), '8.8.8.' + name.length)) }; };
const vik = await someone('Vik', [], ['tech']), mei = await someone('Meilin', ['approve'], ['web', 'tech']);

// ---- 3. a guest's cookie against every address and method, also when sent under the main cookie's name
const src = readdirSync('src').map((f) => readFileSync('src/' + f, 'utf8')).join('\n'), paths = [...new Set([...src.matchAll(/['"`](\/(?:api|yt|reels|pub|people)[a-z0-9/_-]*)/g)].map((m) => m[1].replace(/\/$/, '')))].concat(['/', '/classic/', '/studio/', '/showreels/captions.json', '/reels/showreel-tech-a.mp4', '/api/review/showreel-tech-a', '/people/', '/lab/lab.json', '/api/anything']);
ok('the address list is really there', paths.length > 60 && paths.includes('/api/review') && paths.includes('/api/post/sign'));
const before = flat(env.DB.sql.prepare("SELECT name FROM sqlite_master").all()); let open = [];
for (const tok of [asha, asha.replace('aq_team=', 'aq_session='), asha.replace('aq_team=', 'aq_session=v3.')]) for (const p of paths) for (const m of ['GET', 'POST', 'PUT', 'PATCH', 'DELETE']) { const r = await hit(env, tok, m, p, { key: 'showreel-tech-a', act: 'approve', reel: 'showreel-tech-a' }); if (!([401, 403, 303].includes(r.status) || (p.startsWith('/pub') && r.status === 404))) open.push(`${m} ${p} ${r.status}`); }
ok('outside /team/ everything is shut: ' + open.slice(0, 5).join(', '), !open.length);
open = []; for (const p of ['/team/api/people', '/team/api/keys', '/team/api/list/x', '/team/api/post', '/team/../api/review', '/team/api/undo', '/team/film/', '/team/film/study', '/team/film/captions.json']) for (const m of ['GET', 'POST', 'PUT', 'DELETE']) { const r = await hit(env, asha, m, p, { key: 'showreel-tech-a' }); if (![401, 403, 404].includes(r.status)) open.push(`${m} ${p} ${r.status}`); }
for (const m of ['PUT', 'PATCH', 'DELETE', 'GET']) for (const p of ['/team/api/review', '/team/api/device', '/team/api/leave']) if ((await hit(env, asha, m, p, {})).status !== 403) open.push(m + ' ' + p); ok('inside /team/ only the named ones answer: ' + open.join(', '), !open.length);
ok('trying all that wrote nothing', !env.DB.sql.prepare('SELECT 1 FROM reel_review').get() && before.includes('people'));
ok('a guest cookie never signs in as the owner elsewhere', (await hit(env, asha, 'GET', '/login')).status === 200);
ok('the owner has no guest page, the pages hold no data', (await hit(env, own, 'GET', '/team/api/list')).status === 401 && (await hit(env, '', 'GET', '/team/')).status === 200);

// ---- 4. what they see
const list = async (ck) => json(await hit(env, ck, 'GET', '/team/api/list')), of = (l, k) => l.items.find((x) => x.key === k), L = await list(asha), keys = L.items.map((x) => x.key).sort();
ok('their channels only, a week ahead, no hidden film: ' + keys, JSON.stringify(keys) === JSON.stringify(['showreel-tech-a', 'showreel-tech-late', 'showreel-tech-raw', 'showreel-toggle-p1', 'showreel-toggle-p2']));
ok('a film the studio has not passed is a line, not a film', of(L, 'showreel-tech-raw').st === 'soon' && !of(L, 'showreel-tech-raw').video);
ok('nothing of other channels, no internal notes', !/web-a|aquarii|ptest|looked|concept/.test(JSON.stringify({ ...L, channels: 0 })));
const W = await list(mei.ck); ok('a trial shows once, as the trial', of(W, 'trial:2026-12-30').title === 'First?' && !of(W, 'showreel-ptest-trial'));
const flm = async (ck, f, m = 'GET') => (await hit(env, ck, m, '/team/film/' + f)).status;
ok('films: own channel plays, others do not', (await flm(asha, 'showreel-tech-a.mp4')) === 200 && (await flm(asha, 'showreel-tech-a-cover.jpg')) === 200 && (await flm(asha, 'showreel-tech-a.mp4', 'HEAD')) === 200 && (await flm(asha, 'showreel-web-a.mp4')) === 404 && (await flm(asha, 'showreel-aquarii-x.mp4')) === 404 && (await flm(asha, 'showreel-tech-hidden.mp4')) === 404 && (await flm(asha, 'showreel-tech-raw.mp4')) === 404 && (await flm('', 'showreel-tech-a.mp4')) === 401);

// ---- 5. answering
const ans = async (ck, b, e = env) => json(await hit(e, ck, 'POST', '/team/api/review', b)), row = (k, e = env) => e.DB.sql.prepare('SELECT * FROM reel_review WHERE reel = ?').get(k), sig = of(L, 'showreel-tech-a').sig, A = { key: 'showreel-tech-a', act: 'approve', day: '2026-12-30', time: '14:30', sig };
ok('someone who may only watch cannot answer', (await ans(vik.ck, A)).status === 403); ok('not their channel', (await ans(asha, { ...A, key: 'showreel-web-a' })).status === 404 && (await ans(asha, { ...A, key: 'showreel-aquarii-x' })).status === 404 && (await ans(asha, { ...A, key: 'trial:2026-12-30' })).status === 404);
ok('hidden, far away, unknown, not passed yet', (await Promise.all(['showreel-tech-hidden', 'showreel-tech-far', 'nope', 'selftest:1', 'showreel-tech-raw'].map((k) => ans(asha, { ...A, key: k })))).every((r) => r.status === 404 || r.status === 409));
ok('odd acts, days and times', (await ans(asha, { ...A, act: 'selftest' })).status === 400 && (await ans(asha, { ...A, day: '2027-06-01' })).status === 400 && (await ans(asha, { ...A, day: '2026-12-01' })).status === 400 && (await ans(asha, { ...A, time: '25:00' })).status === 400 && (await ans(asha, { ...A, act: 'undo' })).status === 409);
up1 += 5000; ok('a newer film than the one they watched', (await ans(asha, A)).error === 'newer' && !row('showreel-tech-a')); up1 -= 5000;
ok('no header, no answer', (await hit(env, asha, 'POST', '/team/api/review', A, { 'X-Requested-With': '' })).status === 403);
ok('approve', (await ans(asha, A)).ok === true && row('showreel-tech-a').state === 'approved');
const ap = (await listApprovals(env, caps)).find((x) => x.key === 'showreel-tech-a'); ok('the uploader takes it as a valid approval', ap.valid && ap.day === '2026-12-30' && ap.time === '14:30');
ok('another guest sees who, and cannot change it', of(await list(mei.ck), 'showreel-tech-a').by === 'Asha' && (await ans(mei.ck, { ...A, act: 'undo' })).status === 409 && (await ans(mei.ck, { ...A, act: 'notfit' })).status === 409);
const P = await json(await hit(env, own, 'GET', '/api/people')); ok('the owner sees the day and can undo', P.today.approve === 1 && P.today.names[0] === 'Asha' && P.log[0].undo === 'showreel-tech-a' && P.log[0].title === 'Tech A');
ok('the owner undoes it the usual way', (await json(await hit(env, own, 'POST', '/api/review', { key: 'showreel-tech-a', act: 'undo' }))).ok && !row('showreel-tech-a') && of(await list(asha), 'showreel-tech-a').st === 'review');
await hit(env, own, 'POST', '/api/review', { key: 'showreel-tech-a', act: 'rework', note: 'mine' }); ok('a guest cannot overrule the owner', (await ans(asha, A)).status === 409 && (await ans(asha, { ...A, act: 'undo' })).status === 409 && row('showreel-tech-a').note === 'mine'); ok('and does not see the owner\u2019s note', of(await list(asha), 'showreel-tech-a').note === undefined);
await hit(env, own, 'POST', '/api/review', { key: 'showreel-tech-a', act: 'undo' });
{ // the owner answers while the guest's answer is on its way: his stands, nothing is logged for the guest
  const D = env.DB, real = D.batch, logs = () => D.sql.prepare('SELECT COUNT(*) AS c FROM people_log').get().c, c0 = logs(); let once = true;
  D.batch = async (l) => { if (once) { once = false; D.sql.prepare("INSERT INTO reel_review (reel, state, day, time, sig, note, at) VALUES ('showreel-tech-a', 'rework', '2026-12-30', NULL, 'x', 'owner', 'now')").run(); } return real(l); };
  const r = await ans(asha, A); D.batch = real; ok('answered in the same moment: the owner\u2019s stands', r.status === 409 && row('showreel-tech-a').note === 'owner' && logs() === c0); D.sql.prepare('DELETE FROM reel_review').run(); }
out = []; await Promise.all(wait); await ans(asha, { ...A, act: 'notfit', note: 'secret words' }); await Promise.all(wait);
const held = env.DB.sql.prepare("SELECT name FROM sqlite_master WHERE type = 'table'").all().filter((t) => !/^(people|reel_review|review_log|sqlite)/.test(t.name)).map((t) => env.DB.sql.prepare(`SELECT * FROM "${t.name}"`).all());
await hit(env, own, 'POST', '/api/review', { key: 'showreel-tech-a', act: 'undo' }); await ans(asha, A); await Promise.all(wait);
ok('no name and no note leaves for GitHub, now or later', !/secret words|Asha/.test(out.join('\n') + JSON.stringify(held)) && /SEND BACK/.test(out.join('\n') + JSON.stringify(held)));
env.DB.sql.prepare("INSERT INTO reel_uploaded (id, at) VALUES ('showreel-tech-a', '2026-12-29T07:00:00Z')").run(); ok('once it is up, nobody can undo it', (await ans(asha, { ...A, act: 'undo' })).status === 409 && (await json(await hit(env, own, 'GET', '/api/people'))).log.every((x) => x.undo !== 'showreel-tech-a')); env.DB.sql.prepare('DELETE FROM reel_uploaded').run();

// ---- 6. the same answers through both doors write the same rows (a later change to one side fails here)
for (const [name, key, more] of [['a normal reel', 'showreel-tech-a', { day: '2026-12-30', time: '15:00' }], ['another day', 'showreel-tech-a', { day: '2026-12-31', time: '10:00' }], ['a trial', 'trial:2026-12-30', { day: '2026-12-30', time: '13:00' }], ['a queue piece', 'showreel-toggle-p1', { day: '2026-12-30', time: '12:00' }], ['a late approval', 'showreel-tech-late', { day: '2026-12-29', time: '09:00' }]])
  for (const acts of [['approve'], ['notfit'], ['approve', 'undo'], ['notfit', 'undo', 'approve']]) { const res = [];
    for (const door of ['owner', 'guest']) { const e = mkEnv('on'), o = await login(e, 'u', 'p'); let g = o; if (door === 'guest') { const i = await json(await hit(e, o, 'POST', '/api/people', { act: 'invite', name: 'G', can: ['approve'], chans: ['web', 'tech', 'toggle'] })); g = cookie(await hit(e, '', 'POST', '/team/api/join', { code: codeOf(i) })); }
      for (const act of acts) { const b = { key, act, ...(act === 'approve' ? more : act === 'notfit' ? { note: 'why' } : {}) }; if (door === 'guest') b.sig = (of(await list2(e, g), key) || {}).sig; const r = await json(await hit(e, g, 'POST', door === 'guest' ? '/team/api/review' : '/api/review', b)); if (!r.ok) res.push('refused ' + JSON.stringify(r)); }
      const strip = (l) => l.map(({ at, id, ...x }) => { void id; return { ...x, at: /^\d{4}-.*Z$/.test(at) }; }); await Promise.all(wait);
      res.push(JSON.stringify([strip(e.DB.sql.prepare('SELECT * FROM reel_review').all()), strip(e.DB.sql.prepare('SELECT * FROM review_log ORDER BY id').all()), (await listApprovals(e, caps)).map(({ at, ...x }) => { void at; return x; })])); }
    ok(`same rows, ${name}, ${acts.join(' + ')}: ${res[0] === res[1] ? '' : '\n' + res.join('\n')}`, res.length === 2 && res[0] === res[1]); }
async function list2(e, g) { return json(await hit(e, g, 'GET', '/team/api/list')); }

// ---- 7. devices, changes, leaving, removing, running out
const dev = await json(await hit(env, asha, 'POST', '/team/api/device', {})), asha2 = cookie(await join(' ' + dev.code.toLowerCase().replace(/-/g, ' ') + ' ', '6.6.6.6')); ok('a second device by typed code', /^[A-Z2-9]{4}-[A-Z2-9]{4}-[A-Z2-9]{4}$/.test(dev.code) && (await list(asha2)).status === 200);
const dev2 = await json(await hit(env, asha, 'POST', '/team/api/device', {})); skew += OWN_CODE_MS + 1000; ok('that code runs out in 10 minutes', (await join(dev2.code, '6.6.6.6')).status === 401);
await hit(env, asha2, 'POST', '/team/api/leave', {}); ok('signing out ends that device only', (await list(asha2)).status === 401 && (await list(asha)).status === 200);
await ppl({ act: 'change', id: inv.id, can: [], chans: ['toggle'] }); ok('a change counts at once', (await ans(asha, { ...A, key: 'showreel-toggle-p1' })).status === 403 && !of(await list(asha), 'showreel-tech-a') && (await flm(asha, 'showreel-tech-a.mp4')) === 404);
const rm = await ppl({ act: 'remove', id: inv.id }); ok('removed: out at once, films too', (await list(asha)).status === 401 && (await flm(asha, 'showreel-toggle-p1.mp4')) === 401); ok('and the owner is told what still goes up', rm.still.length === 1 && rm.still[0].title === 'Tech A');
ok('what they did stays on record', (await json(await hit(env, own, 'GET', '/api/people'))).log.some((x) => x.name === 'Asha' && x.act === 'approve'));
const l1 = await ppl({ act: 'link', id: vik.id }), l2 = await ppl({ act: 'link', id: vik.id }); ok('a new link ends the one before', (await join(codeOf(l1), '5.5.5.5')).status === 401 && (await join(codeOf(l2), '5.5.5.5')).status === 200);
const l3 = await ppl({ act: 'link', id: vik.id }); skew += CODE_MS + 1000; ok('a link runs out after 48 hours', (await join(codeOf(l3), '5.5.5.6')).status === 401);
skew += DEVICE_MS - 3600e3; ok('a device not used for 30 days is signed out', (await list(mei.ck)).status === 401);
const tries = []; for (let i = 0; i < 12; i++) tries.push((await join('AAAA-BBBB-CC' + String(22 + i), '4.4.4.4')).status); ok('guessing is slowed', tries.slice(0, 10).every((x) => x === 401) && tries.slice(10).every((x) => x === 429));
ok('and never slows the owner\u2019s sign-in', (await worker.fetch(new Request('https://t/login', { method: 'POST', headers: { 'CF-Connecting-IP': '4.4.4.4' }, body: new URLSearchParams({ username: 'u', password: 'p' }) }), env, ctx)).status === 303);
ok('a code is read however it is typed', cleanCode(' abcd efgh-jkmn ') === 'ABCDEFGHJKMN' && cleanCode('aB_-567890123456789012') === 'aB_-567890123456789012');
own = await login(env, 'u', 'p'); const fresh = await someone('Lee', ['approve'], ['tech']), db = env.DB; env.DB = { ...db, prepare: () => { throw new Error('D1 down'); }, batch: async () => { throw new Error('D1 down'); }, exec: async () => { throw new Error('D1 down'); } }; ok('database down: shut, and says so', (await hit(env, fresh.ck, 'GET', '/team/api/list')).status === 503 && (await ans(fresh.ck, A)).status === 503); env.DB = db;
ok('everyone out when it is switched off again', (await hit({ ...env, PEOPLE: 'off' }, fresh.ck, 'GET', '/team/api/list')).status === 401);
ok('it ships switched off', /"PEOPLE": "off"/.test(readFileSync('wrangler.jsonc', 'utf8')) || /^Approved .*approved by the client/m.test(readFileSync('design/people.md', 'utf8')));
console.log(bad ? `PEOPLE TEST: ${bad} of ${n} FAILED` : `PEOPLE TEST: PASS (${n})`); process.exit(bad ? 1 : 0);
