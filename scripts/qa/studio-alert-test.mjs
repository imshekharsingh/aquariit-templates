// Studio alert test (27 Dec 2026): what wakes the uploads thread, and what does not. Part 1: the rules. Part 2: the real script against a stand-in GitHub.
// Part 3: the app's look for missed reels, the real Worker code on an in-memory database. Nothing is posted. Run: node scripts/qa/studio-alert-test.mjs
import http from 'node:http';
import { readFileSync } from 'node:fs';
import { spawn } from 'node:child_process';
import { readRun, readNote, isRepeat, TEST_REEL } from '../studio-alert.mjs';
import { lateRows, lateNotes } from '../../src/upload-late.js';
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const IG = 'Instagram publish', T = (x) => 'Instagram publish · AUTO web showreel-a ' + x, F = (l) => `2026-12-27T08:00:00.1Z ${l}`;
const run = (o, log = '', jobs = [{ name: 'publish', conclusion: 'failure' }]) => readRun({ name: IG, title: T(''), result: 'failure', ...o }, log, jobs);
let a = run({}, [F('AUTO GATE: PASS'), F('✗ Instagram could not download the video. Try again.'), F('##[error]Process completed with exit code 1.')].join('\n'));
ok('a failed upload: told, with the reel and the reason', /An upload did not go up: AUTO web showreel-a/.test(a.text) && /could not download the video/.test(a.text));
ok('it ended without a reason (killed, no machine): told all the same', /ended as "timed out"|ended as "timed_out"/.test(run({ result: 'timed_out' }).text));
ok('a good upload: quiet', run({ result: 'success' }, F('ONCE ON THE ACCOUNT: yes')) === null);
ok('the same reel up twice: told although the job is green', /on the account twice/.test(run({ result: 'success' }, F('POSTED TWICE: a and b')).text));
ok('the job\'s own printed script is not a result', run({ result: 'success' }, F('\u001b[36;1mecho "POSTED TWICE: x"\u001b[0m')) === null);
for (const w of ['sent back for rework in the app', 'held in the app', 'studio upload is switched off for this channel in the app', 'he moved it to a later time', 'not reviewed in the app yet']) ok(`he stopped it himself (${w}): quiet`, run({}, F('✗ STOPPED BEFORE PUBLISHING: ' + w + '. Nothing was sent.')) === null);
const G = (x) => F('✗ AUTO GATE: FAIL') + '\n  ' + x + '\n' + F('✗ Not posted by the studio: ' + x);
ok('not fit, or approval taken back, just as its job starts: quiet', !run({}, G('he marked it not fit')) && !run({}, G('he has not approved it yet')));
ok('the first look finds anything else, also next to that: told', !!run({}, G('no captions.json entry; he has not approved it yet')) && !!run({}, G('the video, cover or caption changed after his approval: it needs his approval again')));
ok('it will be tried again: told, and says not to upload by hand', /starts it again by itself/.test(run({}, F('✗ TRY AGAIN LATER: Instagram is busy.')).text));
ok('the daily older Short fails: told as a Short', /A Short did not go up/.test(readRun({ name: 'YouTube backlog', title: 'YouTube backlog', result: 'failure' }, F('✗ the video is not in the store')).text));
ok('it stopped because its words changed: told', !!run({}, F('✗ STOPPED BEFORE PUBLISHING: the video, cover or caption changed after it was approved: approve it again. Nothing was sent.')));
ok('a dry run or a key check that fails: quiet', run({ title: 'Instagram publish · DRY RUN tech showreel-a ' }) === null && run({ title: 'Instagram publish · AUTO TOKEN CHECK web showreel-check ' }) === null);
ok('the forced test failure: told, and says it is a test', /TEST, nothing is wrong/.test(run({ title: `Instagram publish · DRY RUN tech ${TEST_REEL} ` }, F('✗ AUTO GATE: FAIL')).text));
ok('only the Short failed: says the reel is up', /A Short did not go up/.test(run({}, F('::error::The Short for x did not go up.'), [{ name: 'publish', conclusion: 'success' }, { name: 'short', conclusion: 'failure' }]).text));
const P = { name: 'Template pipeline', title: 'x' };
ok('a branch that fails its checks: quiet', run(P, '', [{ name: 'checks', conclusion: 'failure' }, { name: 'deploy', conclusion: 'skipped' }]) === null);
ok('a release that fails: told, with the step', /Smoke test live site/.test(run(P, '', [{ name: 'deploy', conclusion: 'failure', steps: [{ name: 'x', conclusion: 'success' }, { name: 'Smoke test live site', conclusion: 'failure' }] }]).text));
ok('no @ reaches GitHub (it would notify a stranger)', !run({}, F('✗ not on @webin20sec')).text.includes('@'));
ok('notes: only our two shapes', readNote('LATE showreel-a 14:00') && readNote('LAPSED trial:2026-12-28-r 12:00') && !readNote('LATE x 14:00') && !readNote('hello'));
{ const y = readFileSync(new URL('../../.github/workflows/studio-alert.yml', import.meta.url), 'utf8'); ok('the workflow asks for the workflow\'s name, not the run\'s title', !/github\.event\.workflow_run\.name/.test(y) && /github\.event\.workflow\.name == 'Instagram publish'/.test(y) && /RUN_NAME: \$\{\{ github\.event\.workflow\.name \}\}/.test(y)); }
const NOW = Date.now(), c = (k, m) => ({ body: `x <!-- alert: ${k} -->`, created_at: new Date(NOW - m * 60e3).toISOString() });
ok('the same alert again within two hours: a repeat, later or another one: not', isRepeat([c('a', 60)], 'a', NOW) && !isRepeat([c('a', 130)], 'a', NOW) && !isRepeat([c('b', 1)], 'a', NOW));

// ---------- part 2 ----------
const made = []; const gh = http.createServer((q, s) => { let b = ''; q.on('data', (d) => (b += d)); q.on('end', () => { const u = q.url, send = (o, k = 200) => { s.writeHead(k); s.end(typeof o === 'string' ? o : JSON.stringify(o)); };
  if (/\/pulls\?/.test(u)) return send([{ number: 7, html_url: 'u' }]); if (/\/jobs\?/.test(u)) return send({ jobs: [{ id: 1, name: 'publish', conclusion: 'failure' }] });
  if (/\/jobs\/1\/logs/.test(u)) return send('\ufeff' + F('✗ Instagram said: something (code 1).')); if (q.method === 'POST' && /issues\/7\/comments/.test(u)) { made.push({ body: JSON.parse(b).body, created_at: new Date().toISOString() }); return send({}, 201); }
  if (/issues\/7\/comments/.test(u)) return send(made); if (/issues\/7$/.test(u)) return send({ comments: made.length }); send({}, 404); }); }); await new Promise((r) => gh.listen(0, '127.0.0.1', r));
const go = (args, env = {}) => new Promise((res) => { const k = spawn(process.execPath, ['scripts/studio-alert.mjs', ...args], { env: { PATH: process.env.PATH, GH_TOKEN: 't', GITHUB_REPOSITORY: 'o/r', GH_API: `http://127.0.0.1:${gh.address().port}`, ...env } }); let t = ''; k.stdout.on('data', (d) => (t += d)); k.stderr.on('data', (d) => (t += d)); k.on('close', (code) => res({ code, t })); });
const R = { RUN_ID: '5', RUN_NAME: IG, RUN_TITLE: T(''), RUN_RESULT: 'failure', RUN_URL: 'https://x' };
await go(['run'], R); ok('the real script writes one comment on the uploads inbox', made.length === 1 && /something \(code 1\)/.test(made[0].body) && /https:\/\/x/.test(made[0].body));
await go(['run'], R); ok('the retry that fails the same way: no second comment', made.length === 1);
await go(['note', 'LATE showreel-b 14:00']); await go(['note', 'LATE showreel-b 14:00']); ok('a missed reel, told twice by the timer: one comment', made.length === 2 && /Past its time and not up: showreel-b/.test(made[1].body));
ok('a note we do not know fails loudly', (await go(['note', 'x'])).code === 1); gh.close();

// ---------- part 3 ----------
const D = Date.parse('2027-02-01T14:00:00+05:30'), M = 60e3, row = { reel: 'showreel-a', state: 'approved', day: '2027-02-01', time: '14:00' }, near = (m) => lateRows([row], D + m * M).length === 1;
ok('looked at from an hour before, and from 6 to 26 min after', !near(-61) && near(-60) && near(-1) && !near(0) && !near(5) && near(6) && near(25) && !near(26));
const ap = { key: 'showreel-a', reel: 'showreel-a', day: row.day, time: row.time, valid: true }, n = (m, act, why = '', o = {}) => lateNotes(D + m * M, [{ ...ap, ...o }], act ? [{ key: 'showreel-a', act, why }] : []).join();
ok('past its time and still to be started, or refused by the plan: LATE', n(8, 'post') === 'LATE showreel-a 14:00' && n(8, 'warn') === 'LATE showreel-a 14:00');
ok('held, paused, or waiting for its retry: quiet', n(8, 'skip', 'held in the app') === '' && n(8, 'wait', 'waiting to try again') === '');
ok('a job still busy: quiet at 8 min, told at 18', n(8, 'wait', 'posting now (processing)') === '' && n(18, 'wait', 'posting now (processing)') !== '');
ok('approval lapsed, half an hour to go: LAPSED', n(-30, null, '', { valid: false }) === 'LAPSED showreel-a 14:00'); ok('all well before its time: quiet', n(-30, 'wait', 'all set') === '');
ok('already up: quiet', lateNotes(D + 8 * M, [{ ...ap, valid: false }], [], () => true).length === 0);
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { /* an old Node */ }
const app = DatabaseSync ? await import('../../src/worker.js') : {};
if (app.lateTick) {
  const { lateTick, reviewSig } = app, sql = new DatabaseSync(':memory:'), K = 'showreel-c3-late', cp = { [K]: { channel: 'c3', caption: 'Why x?\nbody', hashtags: [] } }, head = async () => ({ uploaded: new Date('2027-01-20T10:00:00Z') });
  const st = (q) => { let v = []; const o = { bind(...x) { v = x; return o; }, async run() { return { meta: { changes: Number(sql.prepare(q).run(...v).changes) } }; }, async first() { return sql.prepare(q).get(...v) || null; }, async all() { return { results: sql.prepare(q).all(...v) }; } }; return o; };
  const sent = [], env = { GH_WAKE_TOKEN: 'x', DB: { exec: async (q) => { sql.exec(q); }, prepare: st, batch: async (l) => { for (const x of l) await x.run(); } }, REELS: { head }, ASSETS: { fetch: async () => new Response(JSON.stringify(cp)) } };
  const f = async (u, o) => { sent.push(JSON.parse(o.body).inputs.text); return { status: 204 }; }, look = async (m) => { sent.length = 0; await lateTick(env, D + m * M, f); return sent.join(); };
  await lateTick(env, D + 14 * M, f);   // makes the tables
  sql.prepare("INSERT INTO reel_review (reel, state, day, time, sig, at) VALUES (?1, 'approved', '2027-02-01', '14:00', ?2, '2027-01-31T10:00:00Z')").run(K, await reviewSig(env, K, cp[K]));
  ok('real app: all well before its time', await look(-36) === ''); ok('real app: its time passed and no job ran: told', await look(14) === `LATE ${K} 14:00`); ok('real app: looked at every 10 minutes only', await look(16) === '');
  sql.prepare('INSERT INTO auto_hold VALUES (?1, ?2)').run(K, 'x'); ok('real app: held by him: quiet', await look(14) === ''); sql.exec('DELETE FROM auto_hold');
  sql.prepare('INSERT INTO reel_uploaded VALUES (?1, ?2)').run(K, 'x'); ok('real app: marked posted: quiet', await look(14) === ''); sql.exec('DELETE FROM reel_uploaded');
  sql.prepare("UPDATE reel_review SET sig = 'other'").run(); ok('real app: a release changed its words, 36 min to go: told', await look(-36) === `LAPSED ${K} 14:00`);
  for (const [x, want, why] of [[{ hidden: true, postOn: '2027-02-09' }, '', 'hidden and moved to a later day: quiet (106-headshake, 30 Dec 2026)'], [{ hidden: true, postOn: '2027-02-01' }, `LAPSED ${K} 14:00`, 'hidden by mistake on its own day: told'], [{ postOn: '2027-02-09' }, `LAPSED ${K} 14:00`, 'another day but still shown: told']]) { Object.assign(cp[K], { hidden: false }, x); const g = await look(-36); ok('real app: changed, ' + why, g === want, g); } Object.assign(cp[K], { hidden: false });
  sql.prepare('UPDATE reel_review SET sig = ?1').run(await reviewSig(env, K, cp[K])); for (const [x, want, why] of [[{ hidden: true, postOn: null }, '', 'set aside without a day: quiet (toggle-9-lock, 1 Jan 2027)'], [{ hidden: true, postOn: '2027-02-01' }, `LATE ${K} 14:00`, 'hidden by mistake on its own day: told'], [{ hidden: false, postOn: null }, `LATE ${K} 14:00`, 'no day but still shown: told']]) { Object.assign(cp[K], x); const g = await look(14); ok('real app: his OK still good, ' + why, g === want, g); } Object.assign(cp[K], { hidden: false }); sql.prepare("UPDATE reel_review SET sig = 'other'").run();
  ok('real app: nothing was started or changed', sql.prepare('SELECT COUNT(*) AS n FROM ig_publish').get().n === 0);
}
console.log(bad ? `STUDIO ALERT TEST: ${bad} FAILED` : 'STUDIO ALERT TEST: PASS'); process.exit(bad ? 1 : 0);
