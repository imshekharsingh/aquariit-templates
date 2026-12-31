// The small upload timer (src/uploads.js) against the app's own (autoPost in src/worker.js), on one real SQLite database, 26 Dec 2026. Nothing real is called.
// Run: node scripts/qa/uploads-test.mjs
import { DatabaseSync } from 'node:sqlite';
import { readFileSync } from 'node:fs';
import { uploadTick } from '../../src/uploads.js';
import { reviewSig, UPLOAD_DDL, mustStandIn, beat, STARTING } from '../../src/upload-core.js';
import { cut } from '../upload-list.mjs';
import CFG from '../../design/auto-post.json' with { type: 'json' };
delete CFG.channels.toggle.queue_at; delete CFG.channels.toggle.queue_slots;   // these cases are for a queue without a daily time; one a day has its own in queue-test.mjs (the timers read this same object)
const { autoPost } = await import('../../src/worker.js');
const TP = JSON.parse(readFileSync(new URL('../../design/trial-plan.json', import.meta.url), 'utf8'));
let bad = 0; const ok = (name, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${name}`); };
const DUE = Date.parse('2027-02-01T14:00:00+05:30'), MIN = 60e3, K = 'showreel-c3-cut', REL = 'r1';

// a world: one database, one store, the app's list and the small timer's files. Every database call is a step that can be made to hang (a run cut off) or fail
async function world({ key = K, reel = K, first = '', m = { channel: 'c3', caption: 'Why x?\nbody', hashtags: ['#a'], concept: 'big text the timer never needs' }, day = '2027-02-01', time = '14:00', approve = true } = {}) {
  const sql = new DatabaseSync(':memory:'), w = { sql, sent: [], caps: { [reel]: { ...m } }, small: { [reel]: { ...m } }, up: new Date('2027-01-20T10:00:00Z'), hold: null, fail: null, blank: null, late: 0, steps: 0, github: 204 };
  const st = (q, a = []) => { const go = (f) => async () => { w.steps++; if (w.hold && w.hold(q, w.steps)) await new Promise(() => {}); if (w.fail && w.fail(q)) throw new Error('D1 fault'); if (w.blank && w.blank(q)) return {}; return f(); };
    const v = () => { const n = Math.max(0, ...[...q.matchAll(/\?(\d+)/g)].map((x) => +x[1])); return a.slice(0, n); }, r = { bind: (...b) => st(q, b) };
    r._all = () => ({ results: sql.prepare(q).all(...v()).map((x) => ({ ...x })), meta: {} }); r._run = () => ({ meta: { changes: Number(sql.prepare(q).run(...v()).changes) } });
    r.all = go(r._all); r.run = go(r._run); r.first = go(() => sql.prepare(q).get(...v()) || null); r._go = go; r._q = q; return r; };
  w.DB = { prepare: (q) => st(q), exec: async (q) => sql.exec(q), batch: async (l) => { await l[0]._go(() => 0)(); sql.exec('BEGIN'); try { const o = l.map((x) => (/^\s*SELECT/.test(x._q) ? x._all() : x._run())); sql.exec('COMMIT'); return o; } catch (e) { sql.exec('ROLLBACK'); throw e; } } };
  for (const q of [...UPLOAD_DDL, 'CREATE TABLE reel_review (reel TEXT PRIMARY KEY, state TEXT NOT NULL, day TEXT, time TEXT, sig TEXT, note TEXT, at TEXT NOT NULL)', 'CREATE TABLE auto_hold (reel TEXT PRIMARY KEY, at TEXT NOT NULL)',
    'CREATE TABLE auto_switch (ch TEXT PRIMARY KEY, off INTEGER NOT NULL, at TEXT NOT NULL)', 'CREATE TABLE auto_try (reel TEXT PRIMARY KEY, n INTEGER NOT NULL, at TEXT NOT NULL, why TEXT)', 'CREATE TABLE reel_uploaded (id TEXT PRIMARY KEY, at TEXT NOT NULL)',
    'CREATE TABLE ig_publish (reel TEXT PRIMARY KEY, ch TEXT NOT NULL, state TEXT NOT NULL, line TEXT, error TEXT, media_id TEXT, permalink TEXT, at TEXT NOT NULL, started TEXT NOT NULL)',
    'CREATE TABLE ig_trial (day TEXT PRIMARY KEY, ch TEXT NOT NULL, reel TEXT NOT NULL, first_line TEXT, kind TEXT, why TEXT, state TEXT NOT NULL, line TEXT, error TEXT, media_id TEXT, permalink TEXT, at TEXT NOT NULL, started TEXT NOT NULL)']) sql.exec(q);
  const REELS = { head: async () => (w.up ? { uploaded: w.up } : null), get: async () => null, put: async () => ({}) }, base = { GH_WAKE_TOKEN: 'x', DB: w.DB, REELS, RELEASE: REL };
  w.app = { ...base, ASSETS: { fetch: async () => new Response(JSON.stringify(w.caps)) } };
  w.env = { ...base, MODE: 'live', ASSETS: { fetch: async (r) => { const n = new URL(r.url).pathname.slice(1, -5); if (n === 'queue') return w.noQueue ? new Response('', { status: 404 }) : new Response(JSON.stringify(Object.fromEntries(Object.entries(w.small).filter(([, x]) => x.channel === 'toggle').map(([k, x]) => [k, cut(x)])))); return w.small[n] ? new Response(JSON.stringify(cut(w.small[n]))) : new Response('', { status: 404 }); } } };
  const sig = await reviewSig({ REELS }, reel, m, first);
  if (approve) sql.prepare("INSERT INTO reel_review (reel, state, day, time, sig, at) VALUES (?1, 'approved', ?2, ?3, ?4, '2027-01-31T10:00:00Z')").run(key, day, time, sig);
  w.due = Date.parse(`${day}T${time}:00+05:30`); await beat(w.DB, 'app', REL, 'live', w.due - 60 * MIN); w.steps = 0;
  w.post = async (u, o) => { if (w.badKey && o.headers.Authorization === 'Bearer bad') return { status: 401, ok: false }; w.sent.push(JSON.parse(o.body).inputs); if (w.github === 'hang') return new Promise(() => {}); return { status: w.github, ok: w.github === 204 }; };
  globalThis.fetch = w.post; const run = (f) => Promise.race([f().then((x) => x || 'ran', (e) => 'threw: ' + e.message), new Promise((r) => setTimeout(r, 120, 'cut off'))]);
  // a real job reports within a minute of its start; w.stuck = GitHub took it and never ran it
  const word = (now) => { if (!w.stuck) sql.prepare("UPDATE ig_publish SET state = 'uploading', line = 'Uploading' WHERE state = 'queued' AND line = 'Started (studio)' AND started <= ?1").run(new Date(now - MIN).toISOString()); };
  w.tickSmall = (min) => (word(w.due + min * MIN), run(() => uploadTick(w.env, w.due + min * MIN, { fetchFn: w.post, clock: () => w.due + (min + w.late) * MIN }))); w.tickApp = (min) => (word(w.due + min * MIN), run(() => autoPost(w.app, w.due + min * MIN, () => w.due + (min + w.late) * MIN)));
  w.row = () => sql.prepare('SELECT * FROM ig_publish').get(); w.tries = () => (sql.prepare('SELECT n FROM auto_try').get() || { n: 0 }).n; w.beat = () => sql.prepare("SELECT * FROM upload_beat WHERE id = 'uploads'").get(); return w;
}
let w = await world();
// ---------- the normal day ----------
await w.tickSmall(-61); ok('nothing before its time, and a sign of life is left', w.sent.length === 0 && w.beat().mode === 'live');
await w.tickSmall(-11); await w.tickApp(-10.5); ok('11 min before: neither starts it', w.sent.length === 0);
await w.tickApp(-10); ok('the app\'s timer leaves a due reel to a living small one', w.sent.length === 0 && !w.row());
await w.tickSmall(-9); ok('the small one starts it, 9 min before: one job, one counted try', w.sent.length === 1 && w.sent[0].reel === K && w.sent[0].channel === 'c3' && w.sent[0].auto === '1' && w.tries() === 1 && w.row().line === 'Started (studio)');
for (const t of [-8, -6, -4, 0, 2]) { await w.tickApp(t); await w.tickSmall(t + 1); } ok('neither starts it again while the job runs', w.sent.length === 1);
w.sql.exec("UPDATE ig_publish SET state = 'posted'"); await w.tickSmall(5); await w.tickApp(40); ok('posted: never again', w.sent.length === 1);
// ---------- both in the same second ----------
for (const [name, a] of [['a dead small timer that wakes up', null], ['two small runs and two app runs', 4]]) { w = await world(); const t = -9; await Promise.all(a ? [w.tickSmall(t), w.tickApp(t), w.tickSmall(t), w.tickApp(t)] : [w.tickSmall(t), w.tickApp(t)]); ok('same second, ' + name + ': one job', w.sent.length === 1 && w.tries() === 1); }
w = await world(); w.sql.prepare("INSERT INTO ig_publish (reel, ch, state, line, at, started) VALUES (?1, 'c3', 'queued', ?2, ?3, ?3)").run(K, STARTING, new Date(w.due - 14 * MIN).toISOString());
await Promise.all([w.tickSmall(-9), w.tickApp(-9), w.tickSmall(-9)]); ok('same second, both find a cut-off claim: one job', w.sent.length === 1 && w.tries() === 1);
// ---------- cut off at every single step of a run ----------
{ w = await world(); await w.tickSmall(-9); const N = w.steps; let lost = [], twice = [], late = [];
  for (let i = 1; i <= N; i++) { const v = await world(); v.hold = (q, s) => s === i; await v.tickSmall(-9); v.hold = null; const first = v.sent.length; const at = [];
    for (let t = -8; t <= 1; t++) { const b = v.sent.length; await (t % 2 ? v.tickSmall(t) : v.tickApp(t)); if (v.sent.length > b) at.push(t); }
    if (!v.sent.length) lost.push(i); if (v.sent.length > 1) twice.push(i); if (!first && !(at[0] <= -4)) late.push(i + '@' + at[0]); }
  ok(`cut off at each of its ${N} database steps: never lost, started again at least 4 min before his time (${late.join(' ') || 'all'})`, N >= 10 && !lost.length && !late.length);
  // the only step after GitHub's yes is saving it: there a second job can start, and ig_once in the job lets one post through (post-once-test.mjs)
  ok('a second job is possible only when saving GitHub\'s yes was cut off', twice.length === 1); }
w = await world(); w.github = 'hang'; await w.tickSmall(-9); ok('cut off while asking GitHub: the row says Starting, no try counted', w.row().line === STARTING && w.tries() === 0);
w.github = 204; await w.tickSmall(-7); ok('2 min later it is left alone', w.sent.length === 1); await w.tickSmall(-4); ok('5 min later it starts, one counted try', w.sent.length === 2 && w.tries() === 1 && w.row().line === 'Started (studio)');
// ---------- GitHub took the job but never ran it (29 Dec 2026) ----------
for (const [name, tick] of [['the small timer', 'tickSmall'], ['the app', 'tickApp']]) { w = await world(); w.stuck = true; if (tick === 'tickSmall') await w.tickSmall(-9); else await w.tickApp(-10); const s = tick === 'tickSmall' ? -9 : -10;
  await w[tick](s + 2); await w[tick](s + 4); ok(`stuck job, ${name}: left alone for 5 min`, w.sent.length === 1); await w[tick](s + 6); ok('... then started once more, before his time, on the second try', w.sent.length === 2 && w.tries() === 2);
  for (let t = s + 8; t < s + 30; t += 2) await w[tick](t); ok('... a second silent one is not started again within 30 min', w.sent.length === 2); }
w = await world(); w.stuck = true; await w.tickSmall(-9); await Promise.all([w.tickSmall(-3), w.tickApp(-3), w.tickSmall(-3)]); ok('stuck job, both timers in the same second: one new start', w.sent.length === 2 && w.tries() === 2);
w = await world(); await w.tickSmall(-9); w.sql.exec("UPDATE ig_publish SET state = 'processing', line = 'Processing'"); for (const t of [-3, 1, 5]) { await w.tickSmall(t); await w.tickApp(t + 1); } ok('a job that has reported anything is never started again', w.sent.length === 1);
{ const q = TP.queue.find((x) => x && x.day && x.reel && x.first_line && x.day >= '2026-12-29') || TP.queue.filter((x) => x && x.day && x.reel && x.first_line).pop();
  w = await world({ key: 'trial:' + q.day, reel: q.reel, first: q.first_line, m: { channel: 'web', caption: 'x\ny' }, day: q.day }); await w.tickSmall(-9); await w.tickSmall(-3);
  ok('stuck trial: started again, still as a trial', w.sent.length === 2 && w.sent.every((x) => x.trial && x.trial_day === q.day && x.reel === q.reel)); }
// ---------- the stand-in ----------
w = await world(); await w.tickApp(-9); ok('no small timer at all: the app starts it', w.sent.length === 1);
w = await world(); await w.tickSmall(-15); await w.tickApp(-10); ok('silent for 5 min: the app starts it, 10 min before', w.sent.length === 1);
ok('stands in for: none, dry, other release, no release, old sign; not for a fresh one', mustStandIn(null, 'a', 0) && mustStandIn({ mode: 'dry', release: 'a', at: new Date(0).toISOString() }, 'a', 0) && mustStandIn({ mode: 'live', release: 'b', at: new Date(0).toISOString() }, 'a', 0)
  && mustStandIn({ mode: 'live', release: '', at: new Date(0).toISOString() }, '', 0) && mustStandIn({ mode: 'live', release: 'a', at: new Date(0).toISOString() }, 'a', 5 * MIN) && !mustStandIn({ mode: 'live', release: 'a', at: new Date(0).toISOString() }, 'a', 5 * MIN - 1));
w = await world(); w.env.RELEASE = 'r2'; await w.tickSmall(-9); ok('its release differs from the app\'s: starts nothing, leaves no sign of life', w.sent.length === 0 && !w.beat()); await w.tickApp(-8); ok('... and the app starts it', w.sent.length === 1);
w = await world(); w.app.RELEASE = w.env.RELEASE = 'r2'; await w.tickApp(-60); await w.tickSmall(-9); ok('a new release of both: the app says so, the small one goes on', w.sent.length === 1 && w.beat().release === 'r2');
// ---------- the re.toggle queue (27 Dec 2026): both timers work out the same times from the channel's last upload ----------
{ const A = 'showreel-toggle-a', B = 'showreel-toggle-b', C = 'showreel-toggle-old', m = { channel: 'toggle', caption: 'A\nx' };
  const q = async (last = -120, o = {}) => { const v = await world({ key: A, reel: A, m }); for (const n of [B, C]) { v.caps[n] = { ...m }; v.small[n] = { ...m }; }
    v.sql.prepare("INSERT INTO reel_review (reel, state, day, time, sig, at) SELECT ?1, state, '2027-02-04', '09:00', sig, '2027-01-31T11:00:00Z' FROM reel_review").run(B);   // its stored day is three days off: only the queue counts
    if (last !== null) v.sql.prepare("INSERT INTO ig_publish (reel, ch, state, at, started) VALUES (?1, 'toggle', 'posted', ?2, ?2)").run(C, new Date(v.due + last * MIN).toISOString()); Object.assign(v, o); return v; };
  for (const who of ['tickSmall', 'tickApp']) { const t = who === 'tickApp' ? 'app' : 'small timer';
    let v = await q(); await v[who](-11); const early = v.sent.length; await v[who](-9); ok(`re.toggle queue, two hours after the last one: the first approved starts 10 min before (${t})`, early === 0 && v.sent.length === 1 && v.sent[0].reel === A);
    v.sql.prepare("UPDATE ig_publish SET state = 'posted', at = ?1 WHERE reel = ?2").run(new Date(v.due).toISOString(), A); await v[who](100); const wait = v.sent.length; await v[who](111); ok(`... the next one two hours later, whatever day was stored (${t})`, wait === 1 && v.sent.length === 2 && v.sent[1].reel === B);
    v = await q(-30); await v[who](60); const w30 = v.sent.length; await v[who](81); ok(`... the last upload was late: the gap holds (${t})`, w30 === 0 && v.sent.length === 1);
    v = await q(); v.sql.exec(`INSERT INTO auto_hold VALUES ('${A}', 'x')`); await v[who](-9); ok(`... the first is held: the next takes its place (${t})`, v.sent.length === 1 && v.sent[0].reel === B);
    v = await q(); await v[who](-9); const up = v.sent[0].reel; v.sql.prepare("UPDATE ig_publish SET state = 'posted', at = ?1 WHERE reel = ?2").run(new Date(v.due).toISOString(), up); v.caps[up] = v.small[up] = { ...m, caption: 'changed after it went up' }; await v[who](30); ok(`... its words changed after it went up: nothing beside it (${t})`, v.sent.length === 1); }
  const v = await q(); v.sql.prepare("INSERT INTO reel_uploaded VALUES (?1, ?2)").run(C, new Date(v.due - 120 * MIN).toISOString()); v.sql.exec(`INSERT INTO reel_review (reel, state, day, time, sig, at) VALUES ('${C}', 'approved', '2027-01-31', '09:00', 'x', '2027-01-30T00:00:00Z')`); await v.tickSmall(-9); ok('... a piece marked posted is not looked at again', v.sent.length === 1 && v.sent[0].reel === A);
  { const z = await q(-120, { noQueue: true }), r = await z.tickSmall(-30); ok('... in its two hours of rest the list is not even read', Array.isArray(r) || r === 'ran'); const b = await q(-120); await b.tickSmall(-14); const c = b.sent.length; await b.tickSmall(-9); ok('... and the rest never delays the next one', c === 0 && b.sent.length === 1); }
  const n = await q(-120, { noQueue: true }); const r = await n.tickSmall(-15); await n.tickApp(-9); ok('... no queue file: the small timer says nothing, the app starts it', /no queue file/.test(r) && !n.beat() && n.sent.length === 1); }
// ---------- no approval, changed files, holds ----------
const none = async (name, f, o = {}) => { const v = await world(o); await f(v); await v.tickSmall(-9); const s = v.sent.length, b = !!v.beat(); await v.tickApp(-8); ok(name + ': nothing starts, from either', s === 0 && b && v.sent.length === 0); };
await none('no approval', () => {}, { approve: false });
await none('sent back', (v) => v.sql.exec("UPDATE reel_review SET state = 'rework'"));
await none('the film was replaced', (v) => { v.up = new Date('2027-01-31T11:00:00Z'); });
await none('the film is gone', (v) => { v.up = null; });
await none('the caption changed', (v) => { v.caps[K].caption = v.small[K].caption = 'Other'; });
await none('hidden', (v) => { v.caps[K].hidden = v.small[K].hidden = true; });
await none('held in the app', (v) => v.sql.exec(`INSERT INTO auto_hold VALUES ('${K}', 'x')`));
await none('channel switched off in the app', (v) => v.sql.exec("INSERT INTO auto_switch VALUES ('c3', 1, 'x')"));
await none('already marked posted', (v) => v.sql.exec(`INSERT INTO reel_uploaded VALUES ('${K}', 'x')`));
// ---------- anything unreadable ----------
for (const t of ['reel_review', 'reel_uploaded', 'ig_publish', 'ig_trial', 'auto_hold', 'auto_switch', 'auto_try', 'upload_beat']) { w = await world(); w.fail = (q) => new RegExp('SELECT .*FROM ' + t + '\\b').test(q); await w.tickSmall(-9); await w.tickApp(-8.5); const s = w.sent.length, b = w.beat(); w.fail = null; await w.tickSmall(-7);
  ok(`${t} not readable: nothing starts, no sign of life, the next run does it`, s === 0 && !b && w.sent.length === 1); }
w = await world(); w.small = {}; await w.tickSmall(-9); ok('no file for an approved reel: never "no caption", no sign of life', w.sent.length === 0 && !w.beat()); await w.tickApp(-8); ok('... and the app starts it from the full list', w.sent.length === 1);
for (const t of ['reel_review', 'reel_uploaded', 'ig_publish', 'ig_trial', 'auto_hold', 'auto_switch', 'auto_try', 'upload_beat']) { w = await world(); w.blank = (q) => new RegExp('SELECT .*FROM ' + t + '\\b').test(q); await w.tickSmall(-9); await w.tickApp(-8.5);
  ok(`${t} answers without a list: nothing starts, from either, and no sign of life`, w.sent.length === 0 && !w.beat()); }
// ---------- GitHub does not take the start ----------
w = await world(); w.badKey = true; w.env.GH_WAKE_TOKEN = 'bad'; await w.tickSmall(-9);
ok('a bad key in the small timer: claim let go, no try counted, no push, and it says so', !w.row() && w.tries() === 0 && w.beat().mode === 'failed'); await w.tickApp(-8);
ok('... the app starts it 1 min later, 8 min before his time', w.sent.length === 1 && w.tries() === 1 && w.row().line === 'Started (studio)'); for (const t of [-7, -5, -1, 3]) { await w.tickSmall(t); await w.tickApp(t + 1); } ok('... once', w.sent.length === 1);
w = await world(); w.badKey = true; w.env.GH_WAKE_TOKEN = w.app.GH_WAKE_TOKEN = 'bad'; for (let t = -9; t <= 10; t++) await (t % 2 ? w.tickSmall(t) : w.tickApp(t)); ok('both keys bad: failed, and only the app\'s own starts are counted', w.row().state === 'failed' && w.tries() === 2);
w = await world(); w.github = 500; await w.tickApp(-10); ok('the app\'s own refused start: failed, one try counted', w.row().state === 'failed' && w.tries() === 1); w.github = 204; await w.tickSmall(-5); ok('... waits 10 min', w.sent.length === 1); await w.tickSmall(1); ok('... then tries again', w.sent.length === 2 && w.row().line === 'Started (studio)');
// ---------- a run that starts late ----------
for (const [a, b] of [['tickSmall', 'tickApp'], ['tickApp', 'tickSmall']]) { w = await world(); w.github = 'hang'; w.late = 5; await w[a](a === 'tickSmall' ? -9 : -10); w.late = 0; w.github = 204; await w[b](-4); await w[b](-3); ok(`${a} 5 min late and still waiting on GitHub: the other timer leaves it alone`, w.sent.length === 1 && w.tries() === 0); }
// ---------- trials ----------
const real = JSON.parse(readFileSync(new URL('../../templates/showreels/captions.json', import.meta.url), 'utf8'));
const q = (TP.queue || []).filter((x) => x.reel && x.first_line && real[x.reel] && !(TP.reposts || []).some((y) => y.reel === x.reel)).at(-1);
if (q) { const o = { key: 'trial:' + q.day, reel: q.reel, first: q.first_line, m: real[q.reel], day: q.day, time: '18:00' }; w = await world(o); await Promise.all([w.tickSmall(-9), w.tickApp(-9)]);
  ok('a trial starts once, as a trial, with its first line', w.sent.length === 1 && w.sent[0].trial_day === q.day && w.sent[0].first_line === q.first_line && w.sent[0].trial && !w.row()); }
// ---------- dry ----------
w = await world(); w.env.MODE = 'dry'; await w.tickApp(-10); await w.tickSmall(-9); await w.tickSmall(-7);
{ const l = w.sql.prepare('SELECT who, act FROM upload_log ORDER BY who').all().map((x) => x.who + ' ' + x.act).join(', ');
  ok('dry: only the app starts it; the small one writes once that it would have', w.sent.length === 1 && l === 'app start, uploads would start'); }
w = await world(); w.env.MODE = 'dry'; await w.tickSmall(-9); ok('dry on its own starts nothing and claims nothing', w.sent.length === 0 && !w.row() && w.tries() === 0 && w.beat().mode === 'dry');
// ---------- it stays small ----------
{ const src = ['uploads', 'upload-core', 'post-once', 'pics'].map((f) => readFileSync(new URL(`../../src/${f}.js`, import.meta.url), 'utf8')).join('\n'), imports = [...src.matchAll(/^import .* from '([^']+)'/gm)].map((x) => x[1]);
  ok('it loads only its own rules and its settings files, and makes no tables', imports.every((x) => ['./upload-core.js', './post-once.js', './pics.js', './no-ok.js', '../design/no-ok.json', './slot-times.js', '../design/slot-times.json', '../design/auto-post.json', '../design/trial-plan.json'].includes(x)) && !/CREATE TABLE|UPLOAD_DDL/.test(readFileSync(new URL('../../src/uploads.js', import.meta.url), 'utf8')));
  // the version number that ties the two timers together is made from every file the small one is built of (pipeline.yml)
  const line = readFileSync(new URL('../../.github/workflows/pipeline.yml', import.meta.url), 'utf8').split('\n').find((x) => /echo "release=/.test(x)) || '', files = ['src/uploads.js', ...imports.map((x) => (x.startsWith('./') ? 'src/' + x.slice(2) : x.slice(3)))];
  ok('the release number covers every file it loads', files.every((x) => line.includes(' ' + x)));
  const c = JSON.parse(readFileSync(new URL('../../wrangler.uploads.jsonc', import.meta.url), 'utf8').replace(/^\s*\/\/.*$/gm, '')); ok('it has no web address', c.workers_dev === false && c.preview_urls === false && !c.routes); }
console.log(bad ? `UPLOADS TEST: ${bad} FAILED` : 'UPLOADS TEST: PASS'); process.exit(bad ? 1 : 0);
