// Posted watch test (client, 19 Dec 2026: a reel sat posted 3.5 h unnoticed). Nothing is posted and nothing real is called.
// Part 1: postWatchDue (src/worker.js), the when-to-check plan. Part 2: the Worker's 2-minute cron dispatches the read-only post check (mock GitHub, in-memory
// SQLite) only while something due today is not marked posted. Part 3: scripts/ig-collect.mjs --post-check against a mock Instagram and a mock site finds
// today's trial reel by its first line, keeps it off the reel match and marks the trial row. Run: node scripts/qa/posted-watch-test.mjs
import http from 'node:http';
import { spawn } from 'node:child_process';
import { writeFileSync, mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
let DatabaseSync;
try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('POSTED WATCH TEST: skipped (this Node has no node:sqlite)'); process.exit(0); }
const { default: worker, postWatchDue, POST_WATCH_MAX } = await import('../../src/worker.js');
let bad = 0; const ok = (name, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${name}`); };
const IST = 5.5 * 3600e3, at = (day, hm) => Date.parse(`${day}T${hm}:00+05:30`), D = '2026-12-19';

// ---------- part 1: the plan ----------
const slot = at(D, '14:00'), R = (posted, due = slot) => ({ due, posted });
ok('nothing runs when everything due today is posted', !postWatchDue(at(D, '14:30'), [R(true)], 0, 0).due);
ok('nothing runs more than 2 h before the first slot', !postWatchDue(at(D, '11:30'), [R(false)], 0, 0).due);
ok('hourly before the slot window (2 h before)', postWatchDue(at(D, '12:05'), [R(false)], 0, 0).why === 'hourly');
ok('every 30 min around the slot', postWatchDue(at(D, '14:20'), [R(false)], at(D, '13:50'), 3).due);
ok('not twice inside 30 min', !postWatchDue(at(D, '14:20'), [R(false)], at(D, '14:00'), 3).due);
ok('hourly after slot + 2 h (Skydive case: 18:53 post seen by 19:00-ish)', postWatchDue(at(D, '18:55'), [R(false)], at(D, '17:54'), 6).due && !postWatchDue(at(D, '18:30'), [R(false)], at(D, '17:54'), 6).due);
ok('stops after 23:45 IST', !postWatchDue(at(D, '23:50'), [R(false)], 0, 2).due);
ok('daily cap', !postWatchDue(at(D, '15:00'), [R(false)], 0, POST_WATCH_MAX).due);
ok('the trial (19:00) keeps it going after the main reel is posted', postWatchDue(at(D, '19:20'), [R(true), R(false, at(D, '19:00'))], at(D, '18:40'), 5).due);

// ---------- part 2: the Worker cron ----------
const sql = new DatabaseSync(':memory:');
const stmt = (q) => { let a = []; const o = { bind(...x) { a = x; return o; }, async run() { const r = sql.prepare(q).run(...a); return { meta: { changes: Number(r.changes) } }; },
  async first() { return sql.prepare(q).get(...a) || null; }, async all() { return { results: sql.prepare(q).all(...a) }; } }; return o; };
const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const x of l) await x.run(); } };
const now = Date.now(), today = new Date(now + IST).toISOString().slice(0, 10), hm = new Date(now + IST - 20 * 60e3).toISOString().slice(11, 16);
const CAPS = { 'showreel-tech-9-demo': { channel: 'tech', postOn: today, postAt: hm }, 'showreel-hid': { hidden: true, postOn: today, postAt: hm } };
const ASSETS = { fetch: async (r) => (/captions\.json$/.test(new URL(r.url).pathname) ? new Response(JSON.stringify(CAPS)) : new Response('APP')) };
const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', DB, ASSETS, GH_DISPATCH_TOKEN: 'dummy-dispatch-token' };
const gh = []; const realFetch = globalThis.fetch;
globalThis.fetch = async (u, init) => { if (String(u).startsWith('https://api.github.com/')) { gh.push({ u: String(u), body: JSON.parse(init.body || '{}') }); return new Response(null, { status: 204 }); } return realFetch(u, init); };
const tick = async (t) => { const w = []; await worker.scheduled({ cron: '*/2 * * * *', scheduledTime: t }, env, { waitUntil: (p) => w.push(p) }); await Promise.all(w); };
const mins = (new Date(now + IST).getUTCHours() * 60 + new Date(now + IST).getUTCMinutes());
if (mins < 30 || mins > 23 * 60 + 40) console.log('SKIP part 2: the test clock is too close to IST midnight');
else {
  await tick(now);
  ok('an unposted reel 20 min past its slot starts the post check', gh.length === 1 && /ig-collect\.yml\/dispatches$/.test(gh[0].u) && gh[0].body.inputs.post_check === true && gh[0].body.ref === 'main');
  await tick(now + 4 * 60e3);
  ok('the next tick 4 min later does not start another', gh.length === 1);
  sql.prepare('INSERT INTO reel_uploaded (id, at) VALUES (?, ?)').run('showreel-tech-9-demo', new Date().toISOString());
  await tick(now + 61 * 60e3);
  const last = () => JSON.parse(sql.prepare('SELECT result FROM cron_log ORDER BY rowid DESC LIMIT 1').get().result).watch;
  const w1 = last();
  ok('once the reel is marked posted it is no longer watched', w1 && (w1.why === 'all posted' || !(w1.waiting || []).includes('showreel-tech-9-demo')) && !(w1.waiting || []).includes('showreel-hid'));
  const log = sql.prepare('SELECT result FROM cron_log ORDER BY at').all().map((r) => r.result).join('\n');
  ok('the cron log says what the watch did', /"watch":\{"dispatched":true/.test(log));
  gh.length = 0; sql.prepare('DELETE FROM post_watch').run(); sql.prepare('DELETE FROM reel_uploaded').run();
  const e2 = { ...env, GH_DISPATCH_TOKEN: '' }; const w = []; await worker.scheduled({ cron: '*/2 * * * *', scheduledTime: now }, e2, { waitUntil: (p) => w.push(p) }); await Promise.all(w);
  ok('without the dispatch key nothing is called and the log says why', gh.length === 0 && last().why === 'no dispatch key');
}
globalThis.fetch = realFetch;

// ---------- part 3: the collector finds the trial ----------
const serve = (h) => new Promise((res) => { const s = http.createServer(h); s.listen(0, '127.0.0.1', () => res(s)); });
const istNow = new Date(Date.now() + IST).toISOString().slice(0, 10), ts = (minAgo) => new Date(Date.now() - minAgo * 60e3).toISOString().replace(/\.\d+Z$/, '+0000');
const posts = [
  { id: '17900000000001801', caption: 'You scroll inside a popup and the page behind it moves. Seen it? 📜\nmore', media_product_type: 'REELS', permalink: 'https://www.instagram.com/reel/TRIAL1/', timestamp: ts(5) },
  { id: '17900000000001800', caption: 'Some older post about something else entirely', media_product_type: 'REELS', permalink: 'https://www.instagram.com/reel/OLD/', timestamp: '2026-11-01T10:00:00+0000' } ];
const igSrv = await serve((q, s) => { const u = new URL(q.url, 'http://x'); s.setHeader('Content-Type', 'application/json');
  if (u.pathname === '/me') return s.end(JSON.stringify({ user_id: '1', username: 'webin20sec', account_type: 'BUSINESS', followers_count: 10, follows_count: 1, media_count: 2 }));
  if (u.pathname === '/me/media') return s.end(JSON.stringify({ data: posts }));
  s.statusCode = 400; s.end(JSON.stringify({ error: { message: 'not in this mock', code: 100 } })); });
const hits = [];
const siteSrv = await serve((q, s) => { let b = ''; q.on('data', (d) => (b += d)); q.on('end', () => { const u = new URL(q.url, 'http://x'); let pb = null; try { pb = b ? JSON.parse(b) : null; } catch { /* the login form */ } hits.push({ m: q.method, p: u.pathname, b: pb });
  if (u.pathname === '/login') { s.writeHead(303, { 'Set-Cookie': 'sid=1; Path=/', Location: '/' }); return s.end(); }
  s.setHeader('Content-Type', 'application/json'); s.end(u.pathname === '/api/perf/token' ? '{}' : '{"ok":true}'); }); });
const dir = mkdtempSync(join(tmpdir(), 'pw-')), planFile = join(dir, 'trial-plan.json');
writeFileSync(planFile, JSON.stringify({ channel: 'web', clock: '19:00', queue: [{ day: istNow, reel: 'showreel-18-overscroll', kind: 'winner', first_line: 'You scroll inside a popup and the page behind it moves. Seen it? 📜', why: 'test' }] }));
const run = (extra = {}) => new Promise((res) => { const c = spawn(process.execPath, ['scripts/ig-collect.mjs', '--post-check'], { env: { PATH: process.env.PATH, INSTAGRAM_TOKEN: 'dummy-ig-token', BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p',
  SITE_BASE: `http://127.0.0.1:${siteSrv.address().port}`, IG_API_BASE: `http://127.0.0.1:${igSrv.address().port}`, TRIAL_PLAN_FILE: planFile, ...extra } });
  let t = ''; c.stdout.on('data', (d) => (t += d)); c.stderr.on('data', (d) => (t += d)); c.on('close', (code) => res({ code, t })); });
let o = await run();
const hand = hits.find((h) => h.p === '/api/trial/hand'), ingest = hits.find((h) => h.p === '/api/perf/ingest'), imp = hits.find((h) => h.p === '/api/uploaded/import');
ok('the collector exits cleanly', o.code === 0 || console.log(o.t));
ok('the trial post is marked on the trial row with its id, link and Instagram time', hand && hand.b.reel === 'showreel-18-overscroll' && hand.b.media_id === '17900000000001801' && hand.b.permalink === 'https://www.instagram.com/reel/TRIAL1/' && hand.b.day === istNow && !!hand.b.posted_at);
const tp = ingest && ingest.b.media.find((m) => m.ig_id === '17900000000001801');
ok('the trial post is never matched to a reel (no reel marked posted by it)', tp && tp.template_id === null && !(imp && Object.values(imp.b.ids).includes(new Date(tp.posted_at).toISOString())));
ok('it prints POSTED trial ... (marked)', /POSTED trial: showreel-18-overscroll at \d\d:\d\d IST \(marked\)/.test(o.t));
posts.shift(); hits.length = 0; o = await run();
ok('without the trial post: NOT POSTED trial line, nothing marked', /NOT POSTED trial 19:00: showreel-18-overscroll/.test(o.t) && !hits.some((h) => h.p === '/api/trial/hand'));
igSrv.close(); siteSrv.close();

// ---------- part 4: the Worker's /api/trial/hand keeps the id and the Instagram time ----------
const lg = await worker.fetch(new Request('https://t/login', { method: 'POST', body: new URLSearchParams({ username: 'u', password: 'p' }) }), env, { waitUntil() {} });
const cookie = (lg.headers.get('Set-Cookie') || '').split(';')[0];
const post = async (body) => (await worker.fetch(new Request('https://t/api/trial/hand', { method: 'POST', headers: { Cookie: cookie, 'X-Requested-With': 'reel' }, body: JSON.stringify(body) }), env, { waitUntil() {} })).json();
let j = await post({ day: '2026-12-01', reel: 'showreel-18-overscroll', ch: 'web', media_id: '17900000000001801', permalink: 'https://www.instagram.com/reel/TRIAL1/', posted_at: '2026-12-01T07:40:00Z' });
ok('a new trial row from the check carries the id, link and Instagram time', j.row && j.row.state === 'posted' && j.row.media_id === '17900000000001801' && j.row.permalink && j.row.at === '2026-12-01T07:40:00.000Z');
sql.prepare("INSERT INTO ig_trial (day, ch, reel, state, at, started) VALUES ('2026-12-02', 'web', 'showreel-29-flash', 'posted', '2026-12-02T13:00:00.000Z', '2026-12-02T13:00:00.000Z')").run();
j = await post({ day: '2026-12-02', reel: 'showreel-29-flash' });
ok('a hand tap on a posted day keeps its time', j.row && j.row.at === '2026-12-02T13:00:00.000Z');
j = await post({ day: '2026-12-02', reel: 'showreel-29-flash', media_id: '17900000000001900', posted_at: '2026-12-02T12:31:00Z' });
ok('the check then sets the id and the real Instagram time', j.row && j.row.media_id === '17900000000001900' && j.row.at === '2026-12-02T12:31:00.000Z');

console.log(bad ? `POSTED WATCH TEST: ${bad} FAILED` : 'POSTED WATCH TEST: all passed');
process.exit(bad ? 1 : 0);
