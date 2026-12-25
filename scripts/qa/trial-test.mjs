// Daily trial reel test (client, 19 Dec 2026): nothing is posted for real. Part 1 runs src/worker.js /api/trial (claim, lock, signed links, status,
// "I posted it") on an in-memory SQLite with a mock R2. Part 2 runs scripts/trial-pick.mjs and scripts/ig-publish.mjs (TRIAL) against a mock site and
// a mock Instagram API. Run: node scripts/qa/trial-test.mjs
import http from 'node:http';
import { spawn } from 'node:child_process';
import { mkdtempSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
let DatabaseSync;
try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('TRIAL TEST: skipped (this Node has no node:sqlite)'); process.exit(0); }
const { default: worker } = await import('../../src/worker.js');
const PLAN = JSON.parse(readFileSync(new URL('../../design/trial-plan.json', import.meta.url), 'utf8'));
let bad = 0; const ok = (name, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${name}`); };

// ---------- part 1: the Worker ----------
const sql = new DatabaseSync(':memory:');
const stmt = (q) => { let a = []; const o = { bind(...x) { a = x; return o; }, async run() { const r = sql.prepare(q).run(...a); return { meta: { changes: Number(r.changes) } }; },
  async first() { return sql.prepare(q).get(...a) || null; }, async all() { return { results: sql.prepare(q).all(...a) }; } }; return o; };
const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const x of l) await x.run(); } };
const R2 = new Set(['v/showreel-19-numbers.mp4', 'c/showreel-19-numbers-cover.jpg']);
const REELS = { async head(k) { return R2.has(k) ? { size: 3 } : null; }, async get(k) { return R2.has(k) ? { body: 'VIDEO', size: 5, httpEtag: '"e"', uploaded: new Date() } : null; }, async list() { return { objects: [], truncated: false }; } };
const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', DB, REELS, ASSETS: { fetch: async () => new Response('{}') } };
const lg = await worker.fetch(new Request('https://t/login', { method: 'POST', body: new URLSearchParams({ username: 'u', password: 'p' }) }), env, { waitUntil() {} });
const cookie = (lg.headers.get('Set-Cookie') || '').split(';')[0];
const call = async (path, { method = 'GET', body, hdr = {} } = {}) => { const r = await worker.fetch(new Request('https://t' + path, { method, headers: { Cookie: cookie, 'X-Requested-With': 'reel', ...hdr }, body: body ? JSON.stringify(body) : undefined }), env, { waitUntil() {} });
  const t = await r.text(); let j = {}; try { j = JSON.parse(t); } catch { /* not json */ } return { s: r.status, j }; };
const D = '2026-12-19', D2 = '2030-01-01';
let r = await call('/api/trial'); ok('GET /api/trial: plan clock, history and rows', r.s === 200 && r.j.clock === PLAN.clock && Array.isArray(r.j.history) && Array.isArray(r.j.rows));
r = await worker.fetch(new Request('https://t/api/trial'), env, { waitUntil() {} }); ok('signed out is refused', r.status === 401);
r = await call('/api/trial/status', { method: 'POST', body: { day: D, state: 'queued', reel: 'showreel-19-numbers' }, hdr: { 'X-Requested-With': '' } }); ok('a cross-site style call is refused', r.s === 403);
r = await call('/api/trial/sign', { method: 'POST', body: { day: D } }); ok('no links before the day is claimed', r.s === 409);
r = await call('/api/trial/status', { method: 'POST', body: { day: D, state: 'queued', reel: 'showreel-19-numbers', first_line: 'New words', kind: 'winner', why: 'test' } }); ok('the picker claims the day', r.s === 200 && r.j.row.state === 'queued' && r.j.row.first_line === 'New words');
r = await call('/api/trial/status', { method: 'POST', body: { day: D, state: 'queued', reel: 'showreel-19-numbers' } }); ok('a running day is not claimed twice', r.s === 409);
r = await call('/api/trial/sign', { method: 'POST', body: { day: D } }); ok('signed links for the day\'s reel while it runs', r.s === 200 && /\/pub\/\d+\/[\w-]+\/showreel-19-numbers\.mp4$/.test(r.j.video) && /cover\.jpg$/.test(r.j.cover));
r = await call('/api/trial/status', { method: 'POST', body: { day: D, state: 'failed', error: 'Instagram said no.' } }); ok('status: failed', r.s === 200);
r = await call('/api/trial'); const row = r.j.rows.find((x) => x.day === D); ok('a failed day shows its reason', row && row.state === 'failed' && row.error === 'Instagram said no.');
r = await call('/api/trial/sign', { method: 'POST', body: { day: D } }); ok('no links for a failed day', r.s === 409);
r = await call('/api/trial/status', { method: 'POST', body: { day: D, state: 'queued', reel: 'showreel-19-numbers' } }); ok('a failed day can be tried again', r.s === 200);
r = await call('/api/trial/status', { method: 'POST', body: { day: D, state: 'posted', media_id: '999', permalink: 'https://www.instagram.com/reel/T1/' } }); ok('status: posted', r.s === 200);
r = await call('/api/trial/status', { method: 'POST', body: { day: D, state: 'queued', reel: 'showreel-19-numbers' } }); ok('a posted day is never posted again', r.s === 409 && r.j.error === 'posted');
r = await call('/api/trial/status', { method: 'POST', body: { day: '2026-12-20', state: 'queued', reel: 'showreel-gone' } }); r = await call('/api/trial/sign', { method: 'POST', body: { day: '2026-12-20' } });
ok('no links when the video is not in the store', r.s === 409 && r.j.error === 'no-video');
r = await call('/api/trial/hand', { method: 'POST', body: { day: '2026-12-20' } }); ok('"I posted it" marks the day posted by hand', r.s === 200 && r.j.row.state === 'posted' && r.j.row.line === 'Posted by hand');
r = await call('/api/trial/hand', { method: 'POST', body: { day: '2026-12-21', reel: 'showreel-19-numbers', first_line: 'New words' } }); ok('"I posted the trial" before the run creates a posted day', r.s === 200 && r.j.row.state === 'posted' && r.j.row.reel === 'showreel-19-numbers');
r = await call('/api/trial/status', { method: 'POST', body: { day: '2026-12-21', state: 'queued', reel: 'showreel-19-numbers' } }); ok('...and that day\'s 19:00 run is cancelled (claim refused)', r.s === 409 && r.j.error === 'posted');
// 22 Dec 2026 (client: two winner reposts a week beside the daily trial): the repost is its own row, <day>-r, and never touches the day's trial
r = await call('/api/trial/hand', { method: 'POST', body: { day: '2026-12-21-r', reel: 'showreel-35-list', first_line: 'Repost words', kind: 'winner' } }); ok('a repost posted by hand gets its own row (<day>-r)', r.s === 200 && r.j.row.day === '2026-12-21-r' && r.j.row.reel === 'showreel-35-list');
r = await call('/api/trial/hand', { method: 'POST', body: { day: '2026-12-21x', reel: 'showreel-35-list' } }); ok('any other day key is refused', r.s === 400);
sql.exec("UPDATE ig_trial SET line = 'Posted' WHERE day = '2026-12-21-r'"); r = await call('/api/trial/hand', { method: 'POST', body: { day: '2026-12-21-r', media_id: '17900000000000009', posted_at: '2026-12-21T08:31:00Z' } }); ok('a trial the studio posted never turns into "posted by hand" at the posted check', r.s === 200 && r.j.row.line === 'Posted');
r = await call('/api/trial'); ok('GET /api/trial: both rows of that day, and the plan\'s reposts list', r.s === 200 && ['2026-12-21', '2026-12-21-r'].every((d) => r.j.rows.some((x) => x.day === d)) && Array.isArray(r.j.reposts));

// 24 Dec 2026 (client: one previous-style and one new-look trial a day): each slot holds one trial a day, and a NEW reel in either slot counts as posted once its trial is
for (const k of ['queue', 'reposts']) { const days = (PLAN[k] || []).map((x) => x.day); ok(`plan ${k}: one trial a day`, new Set(days).size === days.length); }
const second = (PLAN.reposts || []).find((x) => x.kind === 'experiment');
if (second) { r = await call('/api/trial/hand', { method: 'POST', body: { day: second.day + '-r', reel: second.reel, first_line: second.first_line, kind: second.kind } });
  ok('a new reel in the second slot is marked posted with its trial', r.s === 200 && !!sql.prepare('SELECT 1 AS x FROM reel_uploaded WHERE id = ?').get(second.reel)); }

// ---------- part 2: the picker and the publisher against a mock site + mock Instagram ----------
const serve = (h) => new Promise((res) => { const s = http.createServer(h); s.listen(0, '127.0.0.1', () => res(s)); });
const read = (q) => new Promise((res) => { let b = ''; q.on('data', (d) => (b += d)); q.on('end', () => res(b)); });
const run = (script, env2, extra = []) => new Promise((res) => { const c = spawn(process.execPath, [script, ...extra], { env: { PATH: process.env.PATH, ...env2 } }); let t = ''; c.stdout.on('data', (d) => (t += d)); c.stderr.on('data', (d) => (t += d)); c.on('close', (code) => res({ code, t })); });
const CAPS = JSON.parse(readFileSync(new URL('../../templates/showreels/captions.json', import.meta.url), 'utf8'));
const { chOf } = await import('../reel-match.mjs');
const webReels = Object.keys(CAPS).filter((k) => /^showreel-\d/.test(k) && chOf(k, CAPS[k]) === 'web' && String(CAPS[k].caption || '').trim()).slice(0, 3);
const [A, B, C] = webReels;
const log = { status: [], created: null, trialRows: [] };
const media = [
  { ig_id: '1', template_id: A, posted_at: '2026-10-01T10:00:00+0000', views: 9000, reach: 7000 },
  { ig_id: '2', template_id: B, posted_at: '2026-10-05T10:00:00+0000', views: 20000, reach: 15000 },
  { ig_id: '3', template_id: C, posted_at: '2029-12-28T10:00:00+0000', views: 50000, reach: 40000 },   // too new
  { ig_id: '4', template_id: 'showreel-tech-x', posted_at: '2026-10-01T10:00:00+0000', views: 99999 } ];
const siteSrv = await serve(async (q, s) => {
  const u = new URL(q.url, 'http://x'), body = await read(q), send = (o, c = 200) => { s.writeHead(c, { 'Content-Type': 'application/json' }); s.end(JSON.stringify(o)); };
  if (u.pathname === '/login') { s.writeHead(303, { 'Set-Cookie': 'aq_session=abc; Path=/' }); return s.end(); }
  if (q.headers.cookie !== 'aq_session=abc') { s.writeHead(401); return s.end(); }
  if (u.pathname === '/api/trial' && q.method === 'GET') return send({ rows: log.trialRows });
  if (u.pathname === '/api/perf') return send({ media });
  if (u.pathname === '/api/perf/token') { s.writeHead(404); return s.end(); }
  if (u.pathname === '/api/trial/status') { const j = JSON.parse(body); log.status.push(j); if (j.state === 'queued' && log.busy) return send({ error: 'posted', message: 'already posted' }, 409); return send({ ok: true }); }
  if (u.pathname === '/api/post/claim') { log.claim = JSON.parse(body); return send({ ok: true, id: 'x', resume: null }); }
  if (u.pathname === '/api/trial/sign') { log.signed = JSON.parse(body); return send({ video: 'https://signed.test/v.mp4', cover: null, exp: 1 }); }
  if (u.pathname === '/api/post/sign') { log.postSign = true; return send({ error: 'not-running' }, 409); }
  if (u.pathname === `/reels/${B}.json`) return send({ caption: 'Old first line\nBody line.' });
  if (u.pathname === '/showreels/captions.json') return send({ [B]: {} });
  s.writeHead(404); s.end(); });
const igSrv = await serve(async (q, s) => {
  const u = new URL(q.url, 'http://x'), body = new URLSearchParams(await read(q)), send = (o, c = 200) => { s.writeHead(c, { 'Content-Type': 'application/json' }); s.end(JSON.stringify(o)); };
  if (u.pathname === '/me') return send({ user_id: '1', username: 'webin20sec' });
  if (u.pathname === '/me/content_publishing_limit') return send({ data: [{ quota_usage: 1, config: { quota_total: 50 } }] });
  if (u.pathname === '/me/media' && q.method === 'GET') return send({ data: log.published ? [{ id: 'M1', permalink: 'https://www.instagram.com/reel/M1/', timestamp: new Date().toISOString(), caption: 'x' }, ...(log.existing || [])] : log.existing || [] });   // a published post shows on the account (live check, 23 Dec 2026)
  if (u.pathname === '/me/media' && q.method === 'POST') { log.created = Object.fromEntries(body); return send({ id: 'C1' }); }
  if (u.pathname === '/C1') return send({ status_code: 'FINISHED' });
  if (u.pathname === '/me/media_publish') { log.published = (log.published || 0) + 1; return send({ id: 'M1' }); }
  if (u.pathname === '/M1') return send({ permalink: 'https://www.instagram.com/reel/M1/' });
  send({ error: { message: 'nope' } }, 404); });
const SITE_BASE = `http://127.0.0.1:${siteSrv.address().port}`, IG_API_BASE = `http://127.0.0.1:${igSrv.address().port}`;
const base = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', SITE_BASE, TRIAL_DAY: D2 };   // a day with no queue entry in the real plan
const outFile = () => join(mkdtempSync(join(tmpdir(), 'trial-')), 'out');
const outs = (f) => { const o = {}; const t = (() => { try { return readFileSync(f, 'utf8'); } catch { return ''; } })(); for (const m of t.matchAll(/^(\w+)<<__EOF__\n([\s\S]*?)\n__EOF__$/gm)) o[m[1]] = m[2]; return o; };

let f = outFile(), res = await run('scripts/trial-pick.mjs', { ...base, GITHUB_OUTPUT: f });
let o = outs(f);
ok('picker: no queue entry -> the most-viewed web reel old enough (not a newer or tech one)', res.code === 0 && o.reel === B && o.skip === '0' && o.posted_day === '2026-10-05' && o.ig_id === '2' && o.first_line === '');
ok('picker: claims the day in the app', log.status.at(-1).state === 'queued' && log.status.at(-1).reel === B && log.status.at(-1).day === D2);
log.trialRows = [{ day: '2029-12-01', reel: B, state: 'posted' }];
f = outFile(); res = await run('scripts/trial-pick.mjs', { ...base, GITHUB_OUTPUT: f }); o = outs(f);
ok('picker: a reel trialled lately is skipped for the next best', o.reel === A);
log.trialRows = []; log.busy = true;
f = outFile(); res = await run('scripts/trial-pick.mjs', { ...base, GITHUB_OUTPUT: f }); o = outs(f);
ok('picker: a day already posted is skipped without failing', res.code === 0 && o.skip === '1' && !o.reel);
log.busy = false;
f = outFile(); res = await run('scripts/trial-pick.mjs', { ...base, GITHUB_OUTPUT: f, REEL: A, FIRST_LINE: 'Fresh words' }); o = outs(f);
ok('picker: a hand override wins, with its first line', o.reel === A && o.first_line === 'Fresh words');
res = await run('scripts/trial-pick.mjs', base, ['--list']);
ok('picker --list: ranked candidates, claims nothing', res.code === 0 && new RegExp(`TRIAL CANDIDATE 1 \\| ${B} \\| views 20000`).test(res.t) && !/showreel-tech-x/.test(res.t));
const n = log.status.length; res = await run('scripts/trial-pick.mjs', base, ['--fail', 'Video gone.']);
ok('picker --fail: marks the day failed with the reason', log.status.length === n + 1 && log.status.at(-1).state === 'failed' && log.status.at(-1).error === 'Video gone.');

log.status = [];
res = await run('scripts/ig-publish.mjs', { ...base, IG_API_BASE, POLL_MS: '20', REEL: B, CHANNEL: 'web', TRIAL: 'MANUAL', FIRST_LINE: 'Fresh words', INSTAGRAM_TOKEN: 'TOK-WEB' });
ok('publisher: trial posts with trial_params MANUAL, no share_to_feed, the fresh first line', res.code === 0 && log.created && JSON.parse(log.created.trial_params).graduation_strategy === 'MANUAL' && !('share_to_feed' in log.created) && log.created.caption.startsWith('Fresh words\nBody line.'));
ok('publisher: trial links come from /api/trial/sign for the day, never /api/post/sign', log.signed && log.signed.day === D2 && !log.postSign);
ok('publisher: each stage is reported to the day\'s trial row', log.status.map((x) => x.state).join() === 'uploading,processing,publishing,posted' && log.status.every((x) => x.day === D2) && log.status.at(-1).media_id === 'M1');
ok('publisher: the token is never printed', !/TOK-/.test(res.t));
log.created = null; log.status = []; log.existing = [{ id: 'HAND', caption: 'Old first line\nBody line.', permalink: 'https://www.instagram.com/reel/HAND/', timestamp: new Date().toISOString() }];
res = await run('scripts/ig-publish.mjs', { ...base, IG_API_BASE, POLL_MS: '20', REEL: B, CHANNEL: 'web', TRIAL: 'MANUAL', FIRST_LINE: 'Fresh words', INSTAGRAM_TOKEN: 'TOK-WEB' });
ok('publisher: a trial already posted by hand today (its own caption) is marked posted, never posted twice', res.code === 0 && !log.created && log.status.at(-1).state === 'posted' && log.status.at(-1).media_id === 'HAND');
log.existing = []; log.created = null; log.status = [];
res = await run('scripts/ig-publish.mjs', { ...base, IG_API_BASE, REEL: 'showreel-check', CHANNEL: 'web', CHECK: '1', INSTAGRAM_TOKEN: 'TOK-WEB' });
ok('publisher CHECK=1: proves the token can publish and posts nothing', res.code === 0 && /CHECK OK: @webin20sec can publish \(1 of 50/.test(res.t) && !log.created && !log.status.length);
{ const realPrep = DB.prepare.bind(DB); DB.prepare = (q) => { if (/ig_trial/.test(q)) throw new Error('D1 down'); return realPrep(q); };
  const rr = await call('/api/trial'); DB.prepare = realPrep;
  ok('21 Dec 2026 ("Where are web trials?"): a database fault still returns the plan (today\'s trial) with rows empty and dbError said', rr.s === 200 && Array.isArray(rr.j.queue) && Array.isArray(rr.j.rows) && rr.j.rows.length === 0 && /D1 down/.test(rr.j.dbError || '')); }
siteSrv.close(); igSrv.close();

console.log(bad ? `TRIAL TEST: ${bad} FAILED` : 'TRIAL TEST: all passed'); process.exit(bad ? 1 : 0);
