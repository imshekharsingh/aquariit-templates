// Double-post guard test (client, 24 Dec 2026: one reel never goes up twice). Nothing is posted for real.
// Part 1: src/post-once.js on an in-memory SQLite. Part 2: the Worker's plan. Part 3: scripts/ig-publish.mjs, two and more real runs of it, against the
// real Worker code (same SQLite) and a mock Instagram that counts what it published. Run: node scripts/qa/post-once-test.mjs
import http from 'node:http';
import { spawn } from 'node:child_process';
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('POST ONCE TEST: skipped (this Node has no node:sqlite)'); process.exit(0); }
const { default: worker, autoPostPlan } = await import('../../src/worker.js'), { onceClaim, onceMark } = await import('../../src/post-once.js');
let bad = 0; const ok = (name, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${name}`); };
const mkDb = () => { const sql = new DatabaseSync(':memory:');
  const stmt = (q) => { let a = []; const o = { bind(...x) { a = x; return o; }, async run() { const p = sql.prepare(q); return { meta: { changes: Number(p.run(...a).changes) } }; },
    async first() { return sql.prepare(q).get(...a) || null; }, async all() { return { results: sql.prepare(q).all(...a) }; } }; return o; };
  sql.exec("CREATE TABLE reel_uploaded (id TEXT PRIMARY KEY, at TEXT NOT NULL); CREATE TABLE ig_publish (reel TEXT PRIMARY KEY, ch TEXT NOT NULL, state TEXT NOT NULL, line TEXT, error TEXT, media_id TEXT, permalink TEXT, at TEXT NOT NULL, started TEXT NOT NULL); CREATE TABLE ig_trial (day TEXT PRIMARY KEY, ch TEXT, reel TEXT, first_line TEXT, kind TEXT, why TEXT, state TEXT, line TEXT, error TEXT, media_id TEXT, permalink TEXT, at TEXT, started TEXT)");
  return { sql, DB: { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const x of l) await x.run(); } } }; };

// ---------- part 1: the row ----------
const NOW = Date.parse('2027-01-05T14:00:00+05:30'), H = 3600e3, iso = (t) => new Date(t).toISOString();
const plan = { queue: [{ day: '2027-01-05', reel: 'showreel-new', kind: 'experiment' }, { day: '2027-01-06', reel: 'showreel-new', kind: 'experiment' }],
  reposts: [{ day: '2027-01-05', reel: 'showreel-old', kind: 'winner' }, { day: '2027-01-12', reel: 'showreel-old', kind: 'winner' }, { day: '2027-01-06', reel: 'showreel-old', kind: 'winner' }] };
const x = (o = {}) => ({ ch: 'web', reel: 'showreel-main', tday: null, video: 'e-main', container: 'C', run: 'r1', plan, now: NOW, ...o });
const T = (o = {}) => x({ reel: 'showreel-new', tday: '2027-01-05', video: 'e-new', ...o }), O = (o = {}) => x({ reel: 'showreel-old', tday: '2027-01-05-r', video: 'e-old', ...o });
let { sql, DB } = mkDb(), c;
ok('a first upload gets the row', (await onceClaim(DB, x())).ok);
ok('the same job asking again (lost answer) still holds it', (await onceClaim(DB, x())).ok);
ok('a second job while the first is uploading: refused', (await onceClaim(DB, x({ run: 'r2' }))).code === 'running');
ok('the same video file under another reel name: refused', (await onceClaim(DB, x({ reel: 'showreel-copy', run: 'r3' }))).code === 'twice');
ok('the same reel on another channel is its own upload', (await onceClaim(DB, x({ ch: 'tech', run: 'r4' }))).ok);
await onceMark(DB, { id: 'web|showreel-main', run: 'r1', act: 'unsure', now: NOW });
c = await onceClaim(DB, x({ run: 'r5', container: 'C2' })); ok('after an unclear answer the next job gets the row AND the first upload to ask about', c.ok && c.resume === 'C');
await onceMark(DB, { id: 'web|showreel-main', run: 'r5', act: 'posted', media_id: 'M', permalink: 'p', now: NOW });
c = await onceClaim(DB, x({ run: 'r6' })); ok('once posted: never again, and it says where it is', !c.ok && c.code === 'already' && c.media_id === 'M');
ok('a posted row cannot be released', !(await onceMark(DB, { id: 'web|showreel-main', run: 'r5', act: 'release', now: NOW })) && !(await onceClaim(DB, x({ run: 'r7' }))).ok);
ok('a year later: still refused', !(await onceClaim(DB, x({ run: 'r8', now: NOW + 365 * 24 * H }))).ok);
({ sql, DB } = mkDb());
ok('a reel in the trial plan as a normal post: refused', (await onceClaim(DB, T({ tday: null }))).code === 'trial-only');
ok('a trial slot that holds another reel: refused', (await onceClaim(DB, x({ tday: '2027-01-05' }))).code === 'not-planned');
ok('the trial itself goes', (await onceClaim(DB, T())).ok);
ok('the same new reel in a second trial slot: refused', (await onceClaim(DB, T({ tday: '2027-01-06', run: 'r2' }))).code === 'twice');
({ sql, DB } = mkDb());
sql.prepare('INSERT INTO reel_uploaded VALUES (?, ?)').run('showreel-main', iso(NOW - 40 * 24 * H)); sql.prepare('INSERT INTO reel_uploaded VALUES (?, ?)').run('showreel-old', iso(NOW - 40 * 24 * H));
ok('marked posted weeks ago (by hand): refused', (await onceClaim(DB, x())).code === 'twice');
ok('a planned repost of an old winner goes', (await onceClaim(DB, O())).ok);
ok('dry question after it: refused, and it takes nothing', !(await onceClaim(DB, O({ run: 'r2', dry: true }))).ok);
await onceMark(DB, { id: 'web|showreel-old|repost|2027-01-05', run: 'r1', act: 'posted', media_id: 'M', now: NOW });
ok('the repost a second time on its date: refused', !(await onceClaim(DB, O({ run: 'r2', now: NOW + 2 * H }))).ok);
ok('the repost in the next day\'s slot, under 36 h later: refused', !(await onceClaim(DB, O({ run: 'r2', tday: '2027-01-06-r', now: NOW + 24 * H }))).ok);
ok('the planned repost a week later goes', (await onceClaim(DB, O({ run: 'r3', tday: '2027-01-12-r', now: NOW + 7 * 24 * H }))).ok);
({ sql, DB } = mkDb());
sql.prepare("INSERT INTO ig_publish (reel, ch, state, at, started) VALUES ('showreel-new', 'web', 'processing', ?1, ?1)").run(iso(NOW - 60e3));
ok('a normal post of the trial\'s reel is running: the trial is refused', !(await onceClaim(DB, T())).ok);
({ sql, DB } = mkDb());
{ const rs = await Promise.all(Array.from({ length: 20 }, (_, i) => onceClaim(DB, x({ run: 'p' + i })))); ok('20 jobs in the same instant: exactly one gets the row', rs.filter((r) => r.ok).length === 1); }
ok('a database fault throws (the job then posts nothing)', await onceClaim({ prepare() { throw new Error('D1'); } }, x()).then(() => false, () => true));

// he deleted a repost and asked for it again: only that entry, only once, and only while the row still holds the deleted post's link
({ sql, DB } = mkDb());
{ const again = [{ key: 'trial:2027-01-05-r', reel: 'showreel-old', gone: 'p1', before: iso(NOW + H / 2) }], id = 'web|showreel-old|repost|2027-01-05';
  await onceClaim(DB, O()); await onceMark(DB, { id, run: 'r1', act: 'posted', media_id: 'M1', now: NOW });
  ok('again: without the exception it stays refused', (await onceClaim(DB, O({ run: 'r2' }))).code === 'already');
  c = await onceClaim(DB, O({ run: 'r2', again, dry: true })); ok('again: the dry look names the deleted post to ask Instagram about', c.ok && c.deleted === 'M1');
  const rs = await Promise.all(['a', 'b', 'c'].map((run) => onceClaim(DB, O({ run, again })))); ok('again: three jobs at once, one gets it', rs.filter((r) => r.ok).length === 1);
  await onceMark(DB, { id, run: ['a', 'b', 'c'][rs.findIndex((r) => r.ok)], act: 'posted', media_id: 'M2', permalink: 'p2', now: NOW + H });
  ok('again: never a third time', (await onceClaim(DB, O({ run: 'z', again, now: NOW + 2 * H }))).code === 'already');
  await onceClaim(DB, x({ run: 'm' })); await onceMark(DB, { id: 'web|showreel-main', run: 'm', act: 'posted', media_id: 'M3', permalink: 'p1', now: NOW });
  ok('again: no other reel gets through', (await onceClaim(DB, x({ run: 'n', again }))).code === 'already');
  const cfg = { trials: true, late_hours: 24, max_attempts: 2, channels: { web: { on: true } }, again }, caps = { 'showreel-old': { channel: 'web', caption: 'x' } };
  const go = (permalink, at = NOW, o = {}) => autoPostPlan(NOW + H, cfg, caps, { approvals: [{ key: 'trial:2027-01-05-r', reel: 'showreel-old', state: 'approved', valid: true, day: '2027-01-05', time: '14:00', at: iso(NOW - H) }], plan, uploaded: new Set(['showreel-old']), holds: new Set(), off: new Set(), rows: {}, tries: { 'trial:2027-01-05-r': 3 }, trials: { '2027-01-05-r': { reel: 'showreel-old', state: 'posted', permalink, at: iso(at) } }, video: { 'showreel-old': true }, ...o })[0].act;
  ok('again: the Worker starts it once, and not after the new post', go('p1') === 'post' && go(null) === 'post' && go('p2') === 'skip' && go(null, NOW + 0.9 * H) === 'skip'); }

// ---------- part 2: the Worker's plan ----------
{ const cfg = { trials: true, late_hours: 24, max_attempts: 2, channels: { web: { on: true } } }, cap = { channel: 'web', caption: 'x' }, caps = { 'showreel-new': cap, 'showreel-old': cap, 'showreel-main': cap };
  const ap = (key, reel) => ({ key, reel, state: 'approved', valid: true, day: '2027-01-05', time: '14:00', at: iso(NOW - 5 * H) });
  const go = (approvals, st = {}) => autoPostPlan(NOW + 60e3, cfg, caps, { approvals, plan, uploaded: new Set(), holds: new Set(), off: new Set(), rows: {}, trials: {}, tries: {}, video: { 'showreel-new': true, 'showreel-old': true, 'showreel-main': true }, ...st }).map((p) => p.key + ' ' + p.act);
  ok('one reel approved as a main reel and as a trial: only the trial starts', go([ap('showreel-new', 'showreel-new'), ap('trial:2027-01-05', 'showreel-new')]).join() === 'showreel-new warn,trial:2027-01-05 post');
  ok('one reel approved in both trial slots: one starts', go([ap('trial:2027-01-05', 'showreel-new'), ap('trial:2027-01-06', 'showreel-new')]).filter((k) => / post$/.test(k)).length === 1);
  ok('a planned winner repost starts although the reel is posted', go([ap('trial:2027-01-05-r', 'showreel-old')], { uploaded: new Set(['showreel-old']) }).join() === 'trial:2027-01-05-r post');
  ok('a new trial reel that is already posted does not', go([ap('trial:2027-01-05', 'showreel-new')], { uploaded: new Set(['showreel-new']) }).join() === 'trial:2027-01-05 skip');
  ok('a reel the guard refused is not tried again and pushes nothing more', go([ap('showreel-main', 'showreel-main')], { tries: { 'showreel-main': 99 } }).join() === 'showreel-main skip'); }

// ---------- part 3: the real job, several times over ----------
const R = 'showreel-tech-once-demo', CAP = 'Is a wireless charger worth the money?\nThe whole answer in one short body line.';
const serve = (h) => new Promise((res) => { const s = http.createServer(h); s.listen(0, '127.0.0.1', () => res(s)); }), read = (q) => new Promise((res) => { let b = ''; q.on('data', (d) => (b += d)); q.on('end', () => res(b)); });
async function world() {
  const d = mkDb(), w = { sql: d.sql, posts: [], containers: {}, publishes: 0, status: [], mode: {}, n: 0 };
  const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', DB: d.DB, REELS: { head: async (k) => (k === `v/${R}.mp4` ? { size: 3, etag: 'E1', uploaded: new Date() } : null) },
    ASSETS: { fetch: async (r) => (/captions\.json$/.test(new URL(r.url).pathname) ? new Response(JSON.stringify({ [R]: { channel: 'tech', caption: CAP } })) : new Response('x', { status: 404 })) } };
  const row = () => d.sql.prepare("INSERT INTO ig_publish (reel, ch, state, at, started) VALUES (?1, 'tech', 'queued', ?2, ?2) ON CONFLICT(reel) DO UPDATE SET state = 'queued'").run(R, new Date().toISOString());
  w.ig = await serve(async (q, s) => { const u = new URL(q.url, 'http://x'), b = new URLSearchParams(await read(q)), send = (o, k = 200) => { s.writeHead(k, { 'Content-Type': 'application/json' }); s.end(JSON.stringify(o)); };
    if (u.pathname === '/me') return send({ user_id: '1', username: 'techin20sec' });
    if (u.pathname === '/me/media' && q.method === 'GET') return w.mode.listDown ? send({ error: { message: 'down', code: 2 } }, 500) : send({ data: w.mode.hideNew ? [] : w.posts });
    if (u.pathname === '/me/media') { const id = 'C' + (++w.n); w.containers[id] = { st: 'FINISHED', caption: b.get('caption') }; return send({ id }); }
    if (u.pathname === '/me/media_publish') { const k = w.containers[b.get('creation_id')];
      if (w.mode.dropBefore) { w.mode.dropBefore = false; return q.socket.destroy(); }   // the request is lost: nothing published
      if (!k || k.st !== 'FINISHED') return send({ error: { message: 'already published', code: 9007 } }, 400);
      if (w.mode.clearNo) { w.mode.clearNo = false; return send({ error: { message: 'no', code: 10 } }, 403); }
      k.st = 'PUBLISHED'; w.publishes++; const id = 'M' + w.publishes; w.posts.unshift({ id, caption: k.caption, permalink: 'https://www.instagram.com/reel/' + id + '/', timestamp: new Date().toISOString() });
      if (w.mode.dropAfter) { w.mode.dropAfter = false; return q.socket.destroy(); }   // published, but the answer is lost
      return send({ id }); }
    const m = /^\/(C\d+)$/.exec(u.pathname); if (m) return w.mode.statusDown ? send({ error: { message: 'down' } }, 500) : send({ status_code: (w.containers[m[1]] || { st: 'ERROR' }).st });
    const p = w.posts.find((y) => '/' + y.id === u.pathname); return p ? send({ permalink: p.permalink }) : send({ error: { message: 'nope' } }, 404); });
  w.site = await serve(async (q, s) => { const body = await read(q);
    if (w.mode.claimDown && q.url === '/api/post/claim') { s.writeHead(503); return s.end('{}'); }
    if (q.url === '/api/post/status') w.status.push(JSON.parse(body));
    if (w.mode.dieAt && q.url === '/api/post/status' && JSON.parse(body).state === w.mode.dieAt) { w.mode.dieAt = null; w.child.kill('SIGKILL'); }
    if (q.url.startsWith('/api/perf/token')) { s.writeHead(404); return s.end('{}'); }
    const r = await worker.fetch(new Request('https://t' + q.url, { method: q.method, headers: q.headers, body: q.method === 'POST' ? body : undefined }), env, { waitUntil() {} });
    const h = {}; r.headers.forEach((v, k) => { h[k] = v; }); s.writeHead(r.status, h); s.end(Buffer.from(await r.arrayBuffer())); });
  w.start = () => new Promise((res) => { row(); const e = { PATH: process.env.PATH, REEL: R, CHANNEL: 'tech', BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', INSTAGRAM_TOKEN_2: 'T', SITE_BASE: `http://127.0.0.1:${w.site.address().port}`, IG_API_BASE: `http://127.0.0.1:${w.ig.address().port}`, POLL_MS: '10', ASK_MS: '10' };
    const k = spawn(process.execPath, ['scripts/ig-publish.mjs'], { env: e }); w.child = k; let t = ''; k.stdout.on('data', (z) => (t += z)); k.stderr.on('data', (z) => (t += z)); k.on('close', (code) => res({ code, t })); });
  w.last = () => w.status.at(-1) || {}; w.end = () => { w.ig.close(); w.site.close(); }; return w; }
let w = await world(), o = await w.start();
ok('job: a normal upload publishes once, and the row keeps its link', o.code === 0 && w.publishes === 1 && w.last().state === 'posted' && /reel\/M1/.test(w.sql.prepare('SELECT permalink FROM ig_once').get().permalink));
o = await w.start(); ok('job: started again after it posted: still one post', w.publishes === 1 && o.code === 0);
w.mode.hideNew = true; o = await w.start(); ok('job: again, with the account not showing the post: still one post, told as posted', w.publishes === 1 && w.last().state === 'posted'); w.end();
w = await world(); await Promise.all([w.start(), w.start(), w.start()]); ok('job: three jobs in the same second: one post', w.publishes === 1); w.end();
w = await world(); w.mode.dropAfter = true; o = await w.start(); ok('job: published but the answer was lost: found, not posted again', w.publishes === 1 && w.last().state === 'posted' && o.code === 0); w.end();
w = await world(); w.mode.dropAfter = true; w.mode.hideNew = true; o = await w.start(); ok('job: answer lost and the account does not show it: stops for good', w.publishes === 1 && w.last().stop === true);
w.mode.hideNew = false; o = await w.start(); ok('job: and a retry never posts a second one', w.publishes === 1); w.end();
w = await world(); w.mode.dropAfter = true; w.mode.statusDown = false; { const p = w.start(); w.mode.lateDown = 1; o = await p; } ok('job: timeout, then a full retry: one post', (await w.start(), w.publishes === 1)); w.end();
w = await world(); w.mode.dropBefore = true; o = await w.start(); ok('job: the request was lost before Instagram: reported, nothing out', w.publishes === 0 && w.last().state === 'failed' && !w.last().stop);
o = await w.start(); ok('job: its retry publishes the first upload, once', w.publishes === 1 && w.containers.C1.st === 'PUBLISHED' && w.last().state === 'posted'); w.end();
w = await world(); w.mode.clearNo = true; o = await w.start(); ok('job: a clear no from Instagram frees the row', w.publishes === 0 && w.last().state === 'failed'); o = await w.start(); ok('job: and the retry posts once', w.publishes === 1); w.end();
w = await world(); w.mode.listDown = true; o = await w.start(); ok('job: the account cannot be read: nothing is posted', w.publishes === 0 && w.last().state === 'failed'); w.end();
w = await world(); w.mode.claimDown = true; o = await w.start(); ok('job: our own record cannot be read: nothing is posted', w.publishes === 0 && w.last().state === 'failed'); w.end();
w = await world(); w.posts.push({ id: 'OLD', caption: 'Edited opening\nThe whole answer in one short body line.', permalink: 'https://www.instagram.com/reel/OLD/', timestamp: iso(Date.now() - 20 * 24 * H) }); o = await w.start();
ok('job: the same reel on the account three weeks ago: refused for good, with one alert', w.publishes === 0 && w.last().stop === true && w.sql.prepare('SELECT n FROM auto_try WHERE reel = ?').get(R).n === 99); w.end();
w = await world(); w.mode.dieAt = 'publishing'; await w.start(); o = await w.start(); ok('job: killed right before publishing, a new job inside 25 min waits', w.publishes === 0);
w.sql.prepare('UPDATE ig_once SET at = ?').run(iso(Date.now() - 40 * 60e3)); o = await w.start(); ok('job: 40 min later it goes up, once', w.publishes === 1); w.end();

// ---------- part 4: ready early, published at his time (24 Dec 2026) ----------
// the real job (AUTO) against the real Worker: a reel of the repo that can go up, his approval in the same SQLite, a changed file = another upload date
const { readFileSync } = await import('node:fs'), { reviewSig } = await import('../../src/worker.js'), CAPS = JSON.parse(readFileSync('templates/showreels/captions.json', 'utf8')), TP = JSON.parse(readFileSync('design/trial-plan.json', 'utf8'));
const planned = new Set([...(TP.queue || []), ...(TP.reposts || [])].map((q) => q.reel)), MAIN = Object.keys(CAPS).find((k) => /^showreel-c3-/.test(k) && CAPS[k].channel === 'c3' && CAPS[k].caption && !CAPS[k].hidden && !CAPS[k].sample && !planned.has(k));
const ist = (t) => { const z = new Date(t + 5.5 * H).toISOString(); return [z.slice(0, 10), z.slice(11, 16)]; }, MIN = 60e3;
const TQ = (TP.queue || []).filter((q) => q.reel && CAPS[q.reel] && q.first_line).at(-1) || null;
async function studio({ mins = 1, during = null, extra = {}, trial = null, hand = null } = {}) {
  const AR = trial ? trial.reel : MAIN, KEY = trial ? 'trial:' + trial.day : AR, first = trial ? trial.first_line : '';
  const d = mkDb(), files = { up: new Date('2026-12-20T10:00:00Z') }, w = { sql: d.sql, posts: [], publishes: [], status: [], asks: 0, sent: 0 };
  const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', DB: d.DB, REELS: { head: async (k) => (k === `v/${AR}.mp4` ? { size: 3, etag: 'E1', uploaded: files.up } : null) },
    ASSETS: { fetch: async (r) => (/captions\.json$/.test(new URL(r.url).pathname) ? new Response(JSON.stringify(CAPS)) : new Response('x', { status: 404 })) } };
  // the clock: his time is a whole minute, so the approval is written for a minute boundary and the Worker's clock is moved to `gap` ms before it
  const at = Math.ceil(Date.now() / MIN) * MIN + mins * MIN, real = Date.now; let skew = 0; const gap = extra.gap ?? 700; skew = extra.flat ? 0 : at - gap - real();
  Date.now = () => real() + skew;
  d.sql.exec('CREATE TABLE IF NOT EXISTS reel_review (reel TEXT PRIMARY KEY, state TEXT NOT NULL, day TEXT, time TEXT, sig TEXT, note TEXT, at TEXT NOT NULL); CREATE TABLE IF NOT EXISTS auto_hold (reel TEXT PRIMARY KEY, at TEXT NOT NULL); CREATE TABLE IF NOT EXISTS auto_switch (ch TEXT PRIMARY KEY, off INTEGER NOT NULL, at TEXT NOT NULL); CREATE TABLE IF NOT EXISTS auto_try (reel TEXT PRIMARY KEY, n INTEGER NOT NULL, at TEXT NOT NULL, why TEXT)');
  w.approve = async (t) => { const [day, time] = ist(t); d.sql.prepare("INSERT INTO reel_review (reel, state, day, time, sig, at) VALUES (?1, 'approved', ?2, ?3, ?4, ?5) ON CONFLICT(reel) DO UPDATE SET state = 'approved', day = ?2, time = ?3, sig = ?4").run(KEY, day, time, await reviewSig(env, AR, CAPS[AR], first), iso(real())); };
  await w.approve(at); w.at = at; w.now = () => Date.now(); w.skewBy = (ms) => { skew += ms; }; w.files = files;
  if (trial) d.sql.prepare("INSERT INTO ig_trial (day, ch, reel, first_line, state, line, at, started) VALUES (?1, 'web', ?2, ?3, 'queued', 'Starting (studio)', ?4, ?4)").run(trial.day, AR, first, iso(Date.now()));
  else d.sql.prepare("INSERT INTO ig_publish (reel, ch, state, line, at, started) VALUES (?1, 'c3', 'queued', 'Starting (studio)', ?2, ?2)").run(AR, iso(Date.now()));
  d.sql.prepare("INSERT INTO auto_try (reel, n, at) VALUES (?1, 1, 'x')").run(KEY);
  if (hand) w.posts.push({ id: 'H1', caption: hand(CAPS[AR].caption, first), permalink: 'https://www.instagram.com/reel/H1/', timestamp: new Date(real() - 60e3).toISOString() });
  const ig = await serve(async (q, s) => { const u = new URL(q.url, 'http://x'); const b = new URLSearchParams(await read(q)); const send = (o, k = 200) => { s.writeHead(k, { 'Content-Type': 'application/json' }); s.end(JSON.stringify(o)); };
    if (u.pathname === '/me') return send({ user_id: '1', username: trial ? 'webin20sec' : 'itturns.out' });
    if (u.pathname === '/me/media' && q.method === 'GET') return send({ data: w.posts });
    if (u.pathname === '/me/media') { w.sent++; w.form = b; return send({ id: 'C1' }); }
    if (u.pathname === '/me/media_publish') { w.publishes.push(Date.now()); w.posts.unshift({ id: 'M1', caption: CAPS[AR].caption, permalink: 'https://www.instagram.com/reel/M1/', timestamp: new Date(real()).toISOString() }); return send({ id: 'M1' }); }
    return u.pathname === '/C1' ? send({ status_code: 'FINISHED' }) : send({ error: { message: 'nope' } }, 404); });
  const site = await serve(async (q, s) => { const body = await read(q), J = body && q.url.startsWith('/api/post/') ? JSON.parse(body) : {};
    if (q.url.startsWith('/api/perf/token')) { s.writeHead(404); return s.end('{}'); }
    if (extra.down && q.url === '/api/post/claim' && J.act === extra.down && !J.dry && (J.act === 'claim' || w.asks >= 1)) { w.asks++; s.writeHead(503); return s.end('{}'); }
    if (q.url === '/api/post/claim' && J.act === 'ready' && ++w.asks === 2 && during) await during(w);
    if (q.url === '/api/post/claim' && J.act === 'claim' && !J.dry && extra.atClaim) await extra.atClaim(w);
    if (q.url === '/api/post/status') w.status.push(J);
    const r = await worker.fetch(new Request('https://t' + q.url, { method: q.method, headers: q.headers, body: q.method === 'POST' ? body : undefined }), env, { waitUntil() {} });
    const h = {}; r.headers.forEach((v, k) => { h[k] = v; }); s.writeHead(r.status, h); s.end(Buffer.from(await r.arrayBuffer())); });
  const e = { PATH: process.env.PATH, AUTO: '1', REEL: AR, CHANNEL: trial ? 'web' : 'c3', ...(trial ? { TRIAL: 'MANUAL', TRIAL_DAY: trial.day, FIRST_LINE: first, INSTAGRAM_TOKEN: 'T' } : {}), BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', INSTAGRAM_TOKEN_3: 'T', SITE_BASE: `http://127.0.0.1:${site.address().port}`, IG_API_BASE: `http://127.0.0.1:${ig.address().port}`, POLL_MS: '10', ASK_MS: '10', WAIT_STEP_MS: '60', ...(extra.env || {}) };
  await new Promise((res) => { const k = spawn(process.execPath, ['scripts/ig-publish.mjs'], { env: e }); let t = ''; k.stdout.on('data', (z) => (t += z)); k.stderr.on('data', (z) => (t += z)); k.on('close', (code) => { w.code = code; w.t = t; res(); }); });
  ig.close(); site.close(); Date.now = real; w.row = trial ? d.sql.prepare('SELECT state, line FROM ig_trial WHERE day = ?').get(trial.day) : d.sql.prepare('SELECT state, line FROM ig_publish WHERE reel = ?').get(AR); w.tries = d.sql.prepare('SELECT n FROM auto_try WHERE reel = ?').get(KEY).n; w.pushes = (() => { try { return d.sql.prepare('SELECT COUNT(*) AS n FROM notif_log').get().n; } catch { return 0; } })(); return w; }
ok('early: the test has a reel to use', !!MAIN && !!TQ);
w = await studio({ extra: { gap: 2500 } });
ok('early: ready before his time, published at it, never before, once', w.code === 0 && w.publishes.length === 1 && w.publishes[0] >= w.at && w.publishes[0] < w.at + 2000 && w.asks > 3 && w.row.state === 'posted');
ok('early: while it waits the app reads "Ready, waiting for his time"', w.status.some((y) => y.state === 'processing' && y.line === 'Ready, waiting for his time'));
w = await studio({ extra: { gap: -5000 } }); ok('early: his time already passed (late approval): no waiting', w.publishes.length === 1 && w.asks === 1);
const stopped = (y) => y.publishes.length === 0 && y.sent === 1 && y.code === 1 && !y.row && y.tries === 0 && y.pushes === 0;   // nothing out, no Short after it, no failed mark, no try used, no push
const away = (y) => y.sql.prepare("UPDATE reel_review SET state = 'rework'").run();
w = await studio({ during: away, extra: { gap: 60000 } }); ok('early: Not fit while it waits: stops at once, nothing goes out', stopped(w));
w = await studio({ extra: { gap: 600, atClaim: away } }); ok('early: Not fit in the last second, after the wait: still nothing goes out', stopped(w) && w.sql.prepare('SELECT COUNT(*) AS n FROM ig_once').get().n === 0);
w = await studio({ during: (y) => y.sql.prepare('DELETE FROM reel_review').run(), extra: { gap: 60000 } }); ok('early: approval undone while it waits: stops', stopped(w));
w = await studio({ during: (y) => y.sql.prepare("INSERT INTO auto_hold VALUES (?, 'x')").run(MAIN), extra: { gap: 60000 } }); ok('early: held in the app: stops', stopped(w));
w = await studio({ during: (y) => y.sql.prepare("INSERT INTO auto_switch VALUES ('c3', 1, 'x')").run(), extra: { gap: 60000 } }); ok('early: channel switched off in the app: stops', stopped(w));
w = await studio({ during: async (y) => { y.files.up = new Date('2026-12-21T10:00:00Z'); await y.approve(y.at); }, extra: { gap: 60000 } }); ok('early: a new video, approved again: the old one never goes out', stopped(w));
w = await studio({ during: (y) => y.approve(y.at + 120 * MIN), extra: { gap: 60000 } }); ok('early: moved to two hours later: stops, to start again near the new time', stopped(w));
w = await studio({ mins: 5, during: (y) => y.approve(y.at - 5 * MIN), extra: { gap: 5 * MIN - 100 } }); ok('early: moved to now: goes up at once', w.publishes.length === 1 && w.publishes[0] < w.at - 4 * MIN);
w = await studio({ extra: { flat: true, env: { DRY: '1', DRY_WAIT_MS: '300' } } }); ok('early: a dry run waits too and publishes nothing', w.code === 0 && w.publishes.length === 0 && /HIS TIME: waited/.test(w.t) && /DRY RUN OK/.test(w.t));
const silent = (y) => y.publishes.length === 0 && y.code === 1 && y.row.state === 'failed' && y.tries === 0;   // nothing out, tried again by itself, no try used
w = await studio({ extra: { gap: 3000, down: 'ready' } }); ok('early: the app stops answering while it waits: nothing goes out, it tries again later', silent(w));
w = await studio({ extra: { gap: 600, down: 'claim' } }); ok('early: the app does not answer the last question: nothing goes out, it tries again later', silent(w));
w = await studio({ trial: TQ, extra: { gap: 2500 } }); ok('early: a trial waits for its time too and goes up once, as a trial', w.publishes.length === 1 && w.publishes[0] >= w.at && /graduation_strategy/.test(w.form.get('trial_params') || '') && w.row.state === 'posted');
w = await studio({ trial: TQ, during: away, extra: { gap: 60000 } }); ok('early: Not fit on a waiting trial: stops, nothing goes out', stopped(w));

// ---------- part 5: uploads first in the timer (26 Dec 2026): posted by hand, not marked yet, the job is started all the same ----------
const handOk = (y) => y.publishes.length === 0 && y.sent === 0 && y.code === 0 && y.row.state === 'posted';   // nothing sent, the app learns it is up
w = await studio({ hand: (c) => c }); ok('by hand, not marked: the job finds it on the account and sends nothing', handOk(w));
w = await studio({ hand: (c) => 'My own first line\n' + c.split('\n').slice(1).join('\n') + '\n\nkeyword · words\n\n#tag #two' }); ok('by hand with another first line: found by the words below it', handOk(w));
w = await studio({ trial: TQ, hand: (c, f) => [f, ...c.split('\n').slice(1)].join('\n') }); ok('a trial by hand, not marked: found, nothing sent', handOk(w));
// ---------- part 6: a timer run cut off between its claim and the start of the job ----------
{ const { autoPost } = await import('../../src/worker.js'), d = mkDb(), due = Date.parse('2027-02-01T14:00:00+05:30'), cp = { 'showreel-c3-cut': { channel: 'c3', caption: 'Why x?\nbody', hashtags: [] } }, K = 'showreel-c3-cut', head = async () => ({ uploaded: new Date('2027-01-20T10:00:00Z') });
  d.sql.exec('CREATE TABLE IF NOT EXISTS reel_review (reel TEXT PRIMARY KEY, state TEXT NOT NULL, day TEXT, time TEXT, sig TEXT, note TEXT, at TEXT NOT NULL); CREATE TABLE IF NOT EXISTS auto_hold (reel TEXT PRIMARY KEY, at TEXT NOT NULL); CREATE TABLE IF NOT EXISTS auto_switch (ch TEXT PRIMARY KEY, off INTEGER NOT NULL, at TEXT NOT NULL); CREATE TABLE IF NOT EXISTS auto_try (reel TEXT PRIMARY KEY, n INTEGER NOT NULL, at TEXT NOT NULL, why TEXT)');
  d.sql.prepare("INSERT INTO reel_review (reel, state, day, time, sig, at) VALUES (?1, 'approved', '2027-02-01', '14:00', ?2, '2027-01-31T10:00:00Z')").run(K, await reviewSig({ REELS: { head } }, K, cp[K]));
  const env = { GH_WAKE_TOKEN: 'x', DB: d.DB, REELS: { head }, ASSETS: { fetch: async () => new Response(JSON.stringify(cp)) } }, real = globalThis.fetch, row = () => d.sql.prepare('SELECT state, line FROM ig_publish').get(), n = () => d.sql.prepare('SELECT n FROM auto_try').get().n;
  let sent = 0, cut = true; globalThis.fetch = () => { if (cut) return new Promise(() => {}); sent++; return Promise.resolve({ status: 204, ok: true }); };
  const tick = (m) => Promise.race([autoPost(env, due + m * 60e3), new Promise((res) => setTimeout(res, 150))]);
  await tick(-10); ok('cut off after the claim: no job, the row says Starting', sent === 0 && row().line === 'Starting (studio)'); cut = false;
  await tick(-8); ok('2 min later: another run leaves it alone', sent === 0);
  await tick(-5); ok('5 min later: started, still before his time, one try, no failed mark', sent === 1 && row().line === 'Started (studio)' && row().state === 'queued' && n() === 1);
  await tick(-3); await tick(0); ok('a job GitHub accepted is left alone for 5 min while it waits for a machine', sent === 1);
  await Promise.all([tick(2), tick(2)]); ok('no word from it after that (29 Dec 2026): started once more, by one of two timers in the same second', sent === 2 && n() === 2);
  await tick(10); await tick(25); ok('... and not a third time within 30 min; if both jobs run, the claim above lets one post through', sent === 2); globalThis.fetch = real; }
console.log(bad ? `POST ONCE TEST: ${bad} FAILED` : 'POST ONCE TEST: all passed'); process.exit(bad ? 1 : 0);
