// Notification test (25 Nov 2026; one policy, task 6, 27 Nov 2026): the plan in src/notify.js (what is sent when, from design/notify-policy.json),
// the slot-test plan (design/slots.json "tests"), today's plan in words, and the per-type switches in the Worker (GET/PUT /api/push/prefs).
// Run: node scripts/qa/notify-test.mjs
import { plan, planToday, testOf, fill, checkWords, NOTIFY_TYPES } from '../../src/notify.js';
let bad = 0; const ok = (name, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${name}`); };
const at = (hhmm, day = '2026-11-25') => Date.parse(`${day}T${hhmm}:00+05:30`);
const reel = (o = {}) => ({ name: 'showreel-x', ch: 'web', day: '2026-11-25', due: at('15:00'), ready: true, posted: false, ...o });
const types = (now, rs, tests) => plan(now, rs, tests).map((x) => x.type).join(',');
// regular plan
ok('2 minutes before the slot: ready', types(at('14:58'), [reel()]) === 'ready');
ok('10 minutes after the slot: still ready (the timer may be late)', types(at('15:10'), [reel()]) === 'ready');
ok('3 minutes before: nothing yet', types(at('14:57'), [reel()]) === '');
ok('15 minutes after: one nudge', types(at('15:15'), [reel()]) === 'nudge' && types(at('15:45'), [reel()]) === 'nudge');
ok('two hours after: no second nudge', types(at('17:30'), [reel()]) === '');
ok('20:30: one last call, no nudge', types(at('20:30'), [reel({ due: at('19:00') })]) === 'last');
ok('20:30 last call even when the slot was 17:00', types(at('20:40'), [reel({ due: at('17:00') })]) === 'last');
ok('21:40: nothing more', types(at('21:40'), [reel({ due: at('19:00') })]) === '');
ok('posted reel (no test): nothing', types(at('15:00'), [reel({ posted: true, postedAt: at('15:01') })]) === '' && types(at('20:30'), [reel({ posted: true })]) === '');
ok('a reel not cleared by the second look: no push', types(at('15:00'), [reel({ ready: false })]) === '');
ok("yesterday's reel: nothing", types(at('15:00'), [reel({ day: '2026-11-24' })]) === '');
ok('09:00: the morning check, looked at again every 15 minutes until 10:00', types(at('09:00'), []) === 'check' && types(at('09:46'), []) === 'check' && ['08:58', '09:06', '10:00'].every((t) => types(at(t), []) === ''));
ok('one key a day, so it is sent once', plan(at('09:00'), [])[0].key === plan(at('09:15'), [])[0].key);
ok('nothing waits: no words, no notification', checkWords([], '2027-01-02') === null && checkWords([{ ch: 'Web', day: '2027-01-04' }], '2027-01-02') === null);
ok('the words: how many and for which day', JSON.stringify(checkWords([{ ch: 'Web', day: '2027-01-03' }, { ch: 'Tech', day: '2027-01-03' }], '2027-01-02')) === JSON.stringify({ title: '2 films to check for tomorrow', body: 'Tomorrow: Web, Tech.' })
  && checkWords([{ ch: 'Web', day: '2027-01-02' }], '2027-01-02').title === '1 film to check for today' && checkWords([{ ch: 'Web', day: '2027-01-02' }, { ch: 'Tech', day: '2027-01-03' }], '2027-01-02').body === 'Today: Web. Tomorrow: Tech.');
const keys = new Set(); for (const m of ['14:58', '15:00', '15:10', '15:16', '15:45', '16:00', '20:30', '20:40']) for (const x of plan(at(m), [reel({ due: at('15:00') })])) keys.add(x.key);
ok('a reel has one key per type, however often the timer runs', ['ready', 'nudge', 'last'].every((t) => [...keys].filter((k) => k.startsWith(t + ':')).length === 1));
// slot test plan
const tests = { web: { from: '2026-11-24', until: '2026-11-30', slot: '19:00' } };
const tr = (o = {}) => reel({ due: at('19:00'), ...o });
ok('test day number', JSON.stringify(testOf('web', '2026-11-25', tests)) === JSON.stringify({ n: 2, days: 7, slot: '19:00', until: '2026-11-30' }));
ok('outside the test days: no test', testOf('web', '2026-12-01', tests) === null && testOf('tech', '2026-11-25', tests) === null);
ok('test: ready 2 min before, says the test day', (() => { const x = plan(at('18:58'), [tr()], tests); return x.length === 1 && x[0].type === 'ready' && x[0].test.n === 2; })());
ok('test: nudge at 10 min', types(at('19:10'), [tr()], tests) === 'nudge' && types(at('19:09'), [tr()], tests) === 'ready');
ok('test: late at 30 min, once', types(at('19:30'), [tr()], tests) === 'late' && types(at('19:50'), [tr()], tests) === 'late' && types(at('20:31'), [tr()], tests) === 'last');
ok('test: logged once posted, on time within 30 min', (() => { const x = plan(at('19:20'), [tr({ posted: true, postedAt: at('19:05') })], tests); return x.length === 1 && x[0].type === 'logged' && x[0].onTime === true; })());
ok('test: posted 40 min late is logged as late', plan(at('19:42'), [tr({ posted: true, postedAt: at('19:40') })], tests)[0].onTime === false);
ok('test: the other channel keeps the regular plan', types(at('19:10'), [tr({ ch: 'c3' })], tests) === 'ready');
// words
ok('fill puts the values in', fill('Slot test day {n} of {days}: post {ch} at {slot}', { n: 2, days: 7, ch: 'Web', slot: '19:00' }) === 'Slot test day 2 of 7: post Web at 19:00');
const lines = planToday('2026-11-27', { c3: '14:00', web: '19:00', tech: '20:30' }, { c3: { from: '2026-11-26', until: '2026-12-02' }, web: { from: '2026-11-26', until: '2026-12-02' } });
ok('today in words: test channels', lines[0].startsWith('Turns Out: ready 13:58, nudge 14:10, late 14:30') && lines[0].includes('day 2 of 7') && lines[1].startsWith('Web: ready 18:58, nudge 19:10'));
ok('today in words: a nudge after the last call is not promised', lines[2].startsWith('Tech: ready 20:28, no nudge'));
ok('every type has a switch', ['ready', 'nudge', 'late', 'logged', 'last', 'posted', 'failed', 'check'].every((t) => NOTIFY_TYPES.includes(t)));

let DatabaseSync;
try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('NOTIFY TEST: switches skipped (no node:sqlite)'); process.exit(bad ? 1 : 0); }
const { default: worker } = await import('../../src/worker.js');
const sql = new DatabaseSync(':memory:');
const stmt = (q) => { let a = []; const o = { bind(...x) { a = x; return o; }, async run() { const r = sql.prepare(q).run(...a); return { meta: { changes: Number(r.changes) } }; },
  async first() { return sql.prepare(q).get(...a) || null; }, async all() { return { results: sql.prepare(q).all(...a) }; } }; return o; };
const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const x of l) await x.run(); } };
const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', DB, ASSETS: { fetch: async () => new Response('{}') } };
const lg = await worker.fetch(new Request('https://t/login', { method: 'POST', body: new URLSearchParams({ username: 'u', password: 'p' }) }), env, { waitUntil() {} });
const cookie = (lg.headers.get('Set-Cookie') || '').split(';')[0];
const call = async (method, body, path = '/api/push/prefs') => { const r = await worker.fetch(new Request('https://t' + path, { method, headers: { Cookie: cookie, 'X-Requested-With': 'reel', 'Content-Type': 'application/json' }, body: body && JSON.stringify(body) }), env, { waitUntil() {} }); return { s: r.status, j: await r.json() }; };
let r = await call('GET');
ok('every type is on by default except the draft and look asks (20 Dec 2026 posting plan: the studio decides)', r.s === 200 && Object.values(r.j.prefs).length === NOTIFY_TYPES.length && Object.entries(r.j.prefs).every(([k, v]) => v === !['draft', 'look'].includes(k)));
r = await call('PUT', { type: 'nudge', on: false });
ok('a switch turns one type off', r.s === 200 && r.j.prefs.nudge === false && r.j.prefs.ready === true);
r = await call('PUT', { type: 'nudge', on: true });
ok('and back on', r.j.prefs.nudge === true);
r = await call('PUT', { type: 'bogus', on: true });
ok('an unknown type is refused', r.s === 400);
r = await call('GET', null, '/api/push/plan');
ok("today's plan in words is served", r.s === 200 && Array.isArray(r.j.lines) && r.j.lines.some((l) => l.startsWith('Last call')));
// 18 Dec 2026 (client): every push is one short line, channel and reel first, then the state; no caption, no instructions
{ const W = await import('../../src/worker.js'), P = JSON.parse((await import('node:fs')).readFileSync(new URL('../../design/notify-policy.json', import.meta.url), 'utf8'));
  ok('who: "Web · Anchor flip", "Tech · Azure outage", "Turns Out · Lift buttons"', W.pushWho('showreel-80-anchor-flip', {}) === 'Web · Anchor flip' && W.pushWho('showreel-tech-azure-outage', {}) === 'Tech · Azure outage' && W.pushWho('showreel-c3-lift-buttons', {}) === 'Turns Out · Lift buttons');
  const pp = W.postPayload('showreel-80-anchor-flip', {}, 'Menu cut off at the edge?');
  ok('ready: "Web · Anchor flip: ready to post", no body text', pp.title === 'Web · Anchor flip: ready to post' && pp.body === '');
  ok('every policy title starts with {who}; bodies are empty (logged keeps on time / late)', ['regular', 'test'].every((k) => Object.entries(P[k]).every(([t, l]) => typeof l !== 'object' || !('title' in l) || (/^\{who\}: /.test(l.title) && (l.body === '' || t === 'logged')))));
  const src = (await import('node:fs')).readFileSync(new URL('../../src/worker.js', import.meta.url), 'utf8');
  ok('draft, look, clip and posted pushes lead with pushWho and carry no body', /pushWho\(r, caps\[r\]\)\}: draft #\$\{n\} waiting`, body: ''/.test(src) && /: looks to pick`, body: ''/.test(src) && /: 5 s clip waiting`, body: ''/.test(src) && /: posted ✓`, body: ''/.test(src)); }
// the morning check's list, by the app's own rules (31 Dec 2026)
{ const { filmsToCheck } = await import('../../src/worker.js'), now = Date.parse('2027-01-02T09:00:00+05:30'), c = (channel, postOn, o = {}) => ({ channel, postOn, postAt: '13:00', caption: 'x', ...o });
  const caps = { 'showreel-1-a': c('web', '2027-01-03'), 'showreel-tech-b': c('tech', '2027-01-03', { hidden: true }), 'showreel-c3-new': c('c3', '2027-01-03'), 'showreel-c3-old': c('c3', '2027-01-03', { standsInFor: 'showreel-c3-new' }),
    'showreel-story-new': c('story', '2027-01-03', { hidden: true }), 'showreel-story-old': c('story', '2027-01-03', { standsInFor: 'showreel-story-new' }), 'showreel-aquarii-late': c('aquarii', '2027-01-02', { postAt: '08:00' }), 'showreel-tech-today': c('tech', '2027-01-02'),
    'showreel-2-far': c('web', '2027-01-05'), 'showreel-3-t': c('web', '2027-01-03'), 'showreel-4-r': c('web', '2027-01-03') };
  const plan = { queue: [{ day: '2027-01-03', reel: 'showreel-3-t', kind: 'experiment' }], reposts: [{ day: '2027-01-03', reel: 'showreel-4-r', kind: 'experiment', standsIn: true }] };
  const e = { ...env, REELS: { head: async () => ({ uploaded: new Date(1000) }) } }, keys = async () => (await filmsToCheck(e, DB, caps, now, plan)).map((x) => x.key).join();
  const all = 'showreel-tech-today,trial:2027-01-03,showreel-1-a,showreel-c3-new,showreel-story-old'; let k = await keys();
  ok('waiting for tomorrow and later today; not hidden, past, further ahead, or a stand-in for a film in the app', k === all); if (k !== all) console.log(k);
  const put = (reel, state) => sql.prepare('INSERT OR REPLACE INTO reel_review (reel, state, day, time, sig, note, at) VALUES (?, ?, ?, ?, ?, NULL, ?)').run(reel, state, '2027-01-03', '13:00', 'gone', '2027-01-01T00:00:00Z');
  put('showreel-c3-new', 'rework'); sql.prepare('INSERT INTO auto_hold (reel, at) VALUES (?, ?)').run('showreel-1-a', 'x'); sql.prepare("INSERT INTO ig_trial (day, reel, ch, state, at, started) VALUES ('2027-01-03', 'x', 'web', 'posted', 'x', 'x')").run();
  k = await keys(); ok('an OK the film no longer matches, or a new version of a sent-back one, asks again', k.includes('showreel-c3-new')); ok('a held film and a posted trial do not ask', !k.includes('showreel-1-a') && !k.includes('trial:2027-01-03,'));
  const { reviewSig } = await import('../../src/worker.js'); const real = await reviewSig(e, 'showreel-c3-new', caps['showreel-c3-new'], '');
  sql.prepare('UPDATE reel_review SET sig = ? WHERE reel = ?').run(real, 'showreel-c3-new'); k = await keys(); ok('sent back: its stand-in asks instead', !k.includes('c3-new') && k.includes('showreel-c3-old'));
  put('showreel-c3-old', 'approved'); sql.prepare('UPDATE reel_review SET sig = ? WHERE reel = ?').run(await reviewSig(e, 'showreel-c3-old', caps['showreel-c3-old'], ''), 'showreel-c3-old'); ok('approved: silent', !(await keys()).includes('c3')); }
console.log(bad ? `NOTIFY TEST: ${bad} FAILED` : 'NOTIFY TEST: all passed'); process.exit(bad ? 1 : 0);
