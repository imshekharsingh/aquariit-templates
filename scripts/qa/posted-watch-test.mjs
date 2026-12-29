// Posted watch test (client, 19 Dec 2026: a reel sat posted 3.5 h unnoticed). Nothing is posted and nothing real is called.
// Part 1: postWatchDue (src/worker.js), the when-to-check plan. Part 2: the Worker's 2-minute cron reads the latest posts itself (mock Instagram, in-memory
// SQLite) only while something due today is not marked posted, and marks the reel and the trial at Instagram's time. Part 3: scripts/ig-collect.mjs --post-check against a mock Instagram and a mock site finds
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
ok('nothing runs before 08:00 IST', !postWatchDue(at(D, '07:50'), [R(false)], 0, 0).due);
ok('an early post is still looked for (19:00 trial posted at 14:51)', postWatchDue(at(D, '14:55'), [R(false, at(D, '19:00'))], at(D, '14:20'), 9).due);
ok('every 30 min away from the slot', postWatchDue(at(D, '12:05'), [R(false)], 0, 0).why === 'window' && !postWatchDue(at(D, '12:25'), [R(false)], at(D, '12:05'), 1).due);
ok('every 15 min around the slot', postWatchDue(at(D, '14:20'), [R(false)], at(D, '14:05'), 3).due);
ok('not twice inside 15 min', !postWatchDue(at(D, '14:20'), [R(false)], at(D, '14:10'), 3).due);
ok('every 30 min after slot + 2 h (Skydive case: an 18:53 post is seen by about 19:20)', postWatchDue(at(D, '19:20'), [R(false)], at(D, '18:50'), 6).due && !postWatchDue(at(D, '19:05'), [R(false)], at(D, '18:50'), 6).due);
ok('stops after 23:45 IST', !postWatchDue(at(D, '23:50'), [R(false)], 0, 2).due);
ok('daily cap', !postWatchDue(at(D, '15:00'), [R(false)], 0, POST_WATCH_MAX).due);
ok('the trial (19:00) keeps it going after the main reel is posted', postWatchDue(at(D, '19:20'), [R(true), R(false, at(D, '19:00'))], at(D, '18:40'), 5).due);

// ---------- part 2: the Worker cron ----------
const sql = new DatabaseSync(':memory:');
const stmt = (q) => { let a = []; const o = { bind(...x) { a = x; return o; }, async run() { const r = sql.prepare(q).run(...a); return { meta: { changes: Number(r.changes) } }; },
  async first() { return sql.prepare(q).get(...a) || null; }, async all() { return { results: sql.prepare(q).all(...a) }; } }; return o; };
const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const x of l) await x.run(); } };
const now = at('2026-12-10', '14:20'), today = '2026-12-10', hm = '14:00';   // a fixed clock: the test never depends on the time it runs
const CAPS = { 'showreel-tech-9-demo': { channel: 'tech', postOn: today, postAt: hm, caption: "Skydive puts a second cursor on your Mac. Here's how it sees and clicks. 🖱️\n\nmore" },
  'showreel-hid': { hidden: true, channel: 'tech', postOn: today, postAt: hm, caption: 'A hidden reel that must never be marked by anything' } };
const ASSETS = { fetch: async (r) => (/captions\.json$/.test(new URL(r.url).pathname) ? new Response(JSON.stringify(CAPS)) : new Response('APP')) };
const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', DB, ASSETS };
const igCalls = []; let igPosts = []; const realFetch = globalThis.fetch;
globalThis.fetch = async (u, init) => { const s = String(u);
  if (/graph\.instagram\.com\/me\/media\?fields=id%2Ccomments_count/.test(s)) return new Response('{"data":[]}');   // the Library's comments read (comments-test.mjs covers it), not the posted watch
  if (s.startsWith('https://graph.instagram.com/')) { const url = new URL(s); igCalls.push({ path: url.pathname, token: url.searchParams.get('access_token'), method: (init && init.method) || 'GET' }); return new Response(JSON.stringify({ data: igPosts }), { headers: { 'Content-Type': 'application/json' } }); }
  if (s.startsWith('https://api.github.com/')) throw new Error('no GitHub call expected');
  return realFetch(u, init); };
const tick = async (t) => { const w = []; await worker.scheduled({ cron: '*/2 * * * *', scheduledTime: t }, env, { waitUntil: (p) => w.push(p) }); await Promise.all(w); };
const last = () => { const r = sql.prepare('SELECT result FROM cron_log ORDER BY rowid DESC LIMIT 1').get(); return r ? JSON.parse(r.result).watch : null; };
{
  await tick(now);
  ok('no stored token: the check says so and calls nothing', igCalls.length === 0 && last() && last().checked === true && last().errors.includes('tech: no stored token'));
  sql.exec("DELETE FROM post_watch; INSERT INTO ig_tokens (slot, token, saved_at) VALUES (2, 'dummy-tech-token-0123456789', '2026-12-19T00:00:00Z')");
  igPosts = [{ id: '17900000000000900', caption: 'An older post from yesterday', permalink: 'https://www.instagram.com/reel/OLD/', timestamp: new Date(now - 30 * 3600e3).toISOString() }];
  await tick(now);
  ok('an unposted reel 20 min past its slot: the latest posts of ITS account are read (read-only GET, stored token)', igCalls.length === 1 && igCalls[0].path === '/me/media' && igCalls[0].method === 'GET' && igCalls[0].token === 'dummy-tech-token-0123456789');
  ok('not posted yet: nothing marked, the reel is still waited for', !sql.prepare('SELECT 1 FROM reel_uploaded').get() && last().waiting.includes('showreel-tech-9-demo'));
  await tick(now + 4 * 60e3);
  ok('the next tick 4 min later does not read again', igCalls.length === 1);
  const postedAt = new Date(now - 3 * 60e3).toISOString().replace(/\.\d+Z$/, '+0000');
  igPosts = [{ id: '17900000000000901', caption: 'Skydive puts a second cursor on your Mac. Here\u2019s how it sees and clicks. 🖱️\n\nOpenAI...', permalink: 'https://www.instagram.com/reel/SKY/', timestamp: postedAt }, ...igPosts];
  await tick(now + 16 * 60e3);
  const up = sql.prepare("SELECT at FROM reel_uploaded WHERE id = 'showreel-tech-9-demo'").get();
  ok('the post is found 16 min later (curly apostrophe too) and the reel is marked at its Instagram time', igCalls.length === 2 && up && up.at === new Date(postedAt.replace('+0000', 'Z')).toISOString());
  ok('a hidden reel is never marked', !sql.prepare("SELECT 1 FROM reel_uploaded WHERE id = 'showreel-hid'").get());
  ok('the post is stored with its link for the app', (sql.prepare("SELECT permalink, template_id FROM ig_media WHERE ig_id = '17900000000000901'").get() || {}).template_id === 'showreel-tech-9-demo');
  await tick(now + 40 * 60e3);
  ok('once everything is marked nothing more is read', igCalls.filter((c) => c.token === 'dummy-tech-token-0123456789').length === 2);
  ok('the cron log says what the watch did', /"watch":\{"checked":true[^}]*"marked":\["showreel-tech-9-demo \d\d:\d\d"\]/.test(sql.prepare('SELECT group_concat(result, char(10)) AS r FROM cron_log').get().r));
  const tq = ((await import('../../design/trial-plan.json', { with: { type: 'json' } })).default.queue || []).find((q) => q && q.day && q.reel && q.first_line);
  if (!tq) console.log('SKIP trial in the Worker: design/trial-plan.json has no queued trial');
  else {   // the Worker reads the real plan, so its trial day is the queue's own day, 20:00 IST
    const tnow = at(tq.day, '20:00');
    sql.exec("DELETE FROM post_watch; INSERT INTO ig_token (id, token, saved_at) VALUES (1, 'dummy-web-token-0123456789', '2026-12-19T00:00:00Z') ON CONFLICT(id) DO NOTHING");
    igPosts = [{ id: '17900000000000950', caption: tq.first_line + '\nmore', permalink: 'https://www.instagram.com/reel/TRI/', timestamp: new Date(tnow - 50 * 60e3).toISOString() }];
    await tick(tnow);
    const tr = sql.prepare('SELECT * FROM ig_trial WHERE day = ?').get(tq.day);
    ok("the trial is found by its first line on the web account and its row marked posted with id and link", tr && tr.state === 'posted' && tr.reel === tq.reel && tr.media_id === '17900000000000950' && tr.permalink === 'https://www.instagram.com/reel/TRI/');
    ok('the trial post marks no main reel', !sql.prepare("SELECT 1 FROM reel_uploaded WHERE id <> 'showreel-tech-9-demo'").get());
    // 22 Dec 2026: the client deleted the 07:12 trial post and posted it again at ~14:00; then (separately) a deleted post with no repost
    sql.exec('DELETE FROM post_watch');
    igPosts = [{ id: '17900000000000977', caption: tq.first_line + '\nmore', permalink: 'https://www.instagram.com/reel/NEW/', timestamp: new Date(tnow - 5 * 60e3).toISOString() }];
    await tick(tnow + 31 * 60e3);
    const t2 = sql.prepare('SELECT * FROM ig_trial WHERE day = ?').get(tq.day);
    ok('deleted and posted again: the trial row now points at the new post (id, link, time), still posted', t2 && t2.state === 'posted' && t2.media_id === '17900000000000977' && t2.permalink === 'https://www.instagram.com/reel/NEW/');
    sql.exec('DELETE FROM post_watch'); igPosts = [];
    await tick(tnow + 62 * 60e3);
    const t3 = sql.prepare('SELECT * FROM ig_trial WHERE day = ?').get(tq.day);
    ok('deleted with no new post: the trial is no longer Posted; it says "Deleted on Instagram" so it can be posted again', t3 && t3.state === 'failed' && t3.line === 'Deleted on Instagram' && !t3.media_id);
  }
}
globalThis.fetch = realFetch;

// ---------- part 3: the collector finds the trial ----------
const serve = (h) => new Promise((res) => { const s = http.createServer(h); s.listen(0, '127.0.0.1', () => res(s)); });
const istNow = '2026-12-10', NOW3 = at(istNow, '19:20'), ts = (minAgo) => new Date(NOW3 - minAgo * 60e3).toISOString().replace(/\.\d+Z$/, '+0000');
const posts = [
  { id: '17900000000001801', caption: 'You scroll inside a popup and the page behind it moves. Seen it? 📜\nmore', media_product_type: 'REELS', permalink: 'https://www.instagram.com/reel/TRIAL1/', timestamp: ts(5) },
  { id: '17900000000001800', caption: 'Some older post about something else entirely', media_product_type: 'REELS', permalink: 'https://www.instagram.com/reel/OLD/', timestamp: '2026-11-01T10:00:00+0000' } ];
const igSrv = await serve((q, s) => { const u = new URL(q.url, 'http://x'); s.setHeader('Content-Type', 'application/json');
  if (u.pathname === '/me') return s.end(JSON.stringify({ user_id: '1', username: 'webin20sec', account_type: 'BUSINESS', followers_count: 10, follows_count: 1, media_count: 2 }));
  if (u.pathname === '/me/media') return s.end(JSON.stringify({ data: posts }));
  s.statusCode = 400; s.end(JSON.stringify({ error: { message: 'not in this mock', code: 100 } })); });
const hits = []; let upIds = {};
const siteSrv = await serve((q, s) => { let b = ''; q.on('data', (d) => (b += d)); q.on('end', () => { const u = new URL(q.url, 'http://x'); let pb = null; try { pb = b ? JSON.parse(b) : null; } catch { /* the login form */ } hits.push({ m: q.method, p: u.pathname, b: pb });
  if (u.pathname === '/login') { s.writeHead(303, { 'Set-Cookie': 'sid=1; Path=/', Location: '/' }); return s.end(); }
  s.setHeader('Content-Type', 'application/json'); s.end(u.pathname === '/api/perf/token' ? '{}' : u.pathname === '/api/uploaded' ? JSON.stringify({ ids: upIds }) : '{"ok":true}'); }); });
const dir = mkdtempSync(join(tmpdir(), 'pw-')), planFile = join(dir, 'trial-plan.json');
writeFileSync(planFile, JSON.stringify({ channel: 'web', clock: '19:00', queue: [{ day: istNow, reel: 'showreel-18-overscroll', kind: 'winner', first_line: 'You scroll inside a popup and the page behind it moves. Seen it? 📜', why: 'test' }] }));
const run = ({ slot = '1', ...extra } = {}) => new Promise((res) => { const c = spawn(process.execPath, ['scripts/ig-collect.mjs', '--post-check', '--slot', slot], { env: { PATH: process.env.PATH, INSTAGRAM_TOKEN: 'dummy-ig-token', BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p',
  SITE_BASE: `http://127.0.0.1:${siteSrv.address().port}`, IG_API_BASE: `http://127.0.0.1:${igSrv.address().port}`, TRIAL_PLAN_FILE: planFile, POSTED_CHECK_NOW: new Date(NOW3).toISOString(), ...extra } });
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
// a channel in a queue (re.toggle, 28 Dec 2026): a piece that went up in the night is said to be up, one still waiting is never overdue; other channels keep "overdue"
{ const { catalogue } = await import('../reel-match.mjs'), of = (ch) => { const d = {}; for (const r of Object.values(catalogue())) if (r.channel === ch && r.postOn && r.postAt && !r.hidden) (d[r.postOn] = d[r.postOn] || []).push(r.name); return Object.entries(d).sort((a, b) => b[1].length - a[1].length)[0]; };
  const [day, q] = of('toggle'); upIds = { [q[0]]: new Date(at(day, '01:00')).toISOString() };
  o = await run({ slot: '5', POSTED_CHECK_NOW: new Date(at(day, '23:50')).toISOString() });
  ok('queue: up already = POSTED with its time; waiting = in the queue, never overdue', q.length > 1 && o.t.includes(`POSTED toggle: ${q[0]} at ${day} 01:00 IST (marked)`) && o.t.includes(`NOT POSTED toggle queue: ${q[1]} `) && !/overdue/.test(o.t) || console.log(o.t));
  const [wd, w] = of('tech'); upIds = {}; o = await run({ slot: '2', POSTED_CHECK_NOW: new Date(at(wd, '23:50')).toISOString() });
  ok('a channel with set times still says overdue', o.t.includes(`${w[0]} (overdue)`) || console.log(o.t)); upIds = {}; }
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
