// Review before posting (client, 23 Dec 2026 20:27 IST: "I look at the reel first ... I decide the time when it needs to be uploaded"): the Worker's
// /api/review stores his approval (with a day + time) or "not fit" (note optional, keep or move the day), voids an approval when the video, cover or
// caption changes, keys trial posts by day, wakes the builder, and only the signed-in client can decide. Prints REVIEW TEST: PASS or the failures.
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
const fails = []; const ok = (m, c) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails.push(m); };
const W = await import('../../src/worker.js'), worker = W.default;
const caps = { 'showreel-88-pinchzoom': { channel: 'web', postOn: '2026-12-24', postAt: '20:00', caption: 'Button jumps when you tap it?', hashtags: ['#css'] },
  'showreel-c3-why-manhole': { channel: 'c3', postOn: '2026-12-24', postAt: '20:00', caption: 'Why are manholes round?' } };
const plan = JSON.parse(readFileSync(new URL('../../design/trial-plan.json', import.meta.url), 'utf8'));
ok('a trial key names the day\'s trial reel and its first line', (() => { const q = (plan.queue || []).find((x) => x.reel && x.first_line); if (!q) return true; const t = W.reviewTarget('trial:' + q.day, { [q.reel]: { caption: 'c' } }); return t && t.reel === q.reel && t.first === q.first_line && t.postOn === q.day; })());
ok('bad keys are refused', W.reviewTarget('../x', caps) === null && W.reviewTarget('showreel-nope', caps) === null);
ok('the caption is part of what he approved', W.capSig(caps['showreel-88-pinchzoom']) !== W.capSig({ ...caps['showreel-88-pinchzoom'], caption: 'other' }) && W.capSig(caps['showreel-88-pinchzoom'], 'A') !== W.capSig(caps['showreel-88-pinchzoom'], 'B'));
{ const pl = { queue: [{ day: '2026-12-24', reel: 'b', since: '2026-12-24T03:50:00Z' }], reposts: [{ day: '2026-12-24', reel: 'c' }] }, st = (reel, at) => W.reviewStale({ reel, at }, pl);
  ok('an approval made before another reel took the trial slot never counts', st('trial:2026-12-24', '2026-12-23T19:55:00Z') && !st('trial:2026-12-24', '2026-12-24T04:10:00Z') && !st('trial:2026-12-24-r', '2026-12-23T19:55:00Z') && !st('showreel-x', '2026-12-23T19:55:00Z')); }
{ const pl = { queue: [{ day: '2026-12-24', reel: 'a', kind: 'experiment' }], reposts: [{ day: '2026-12-25', reel: 'b', kind: 'experiment' }, { day: '2026-12-27', reel: 'w', kind: 'winner' }] }, at = Date.parse('2026-12-24T12:00:00+05:30');
  ok('a new reel with a trial slot ahead can only be approved as that trial', W.trialOnly('a', pl, at) === 'trial:2026-12-24' && W.trialOnly('b', pl, at) === 'trial:2026-12-25-r' && W.trialOnly('w', pl, at) === null && W.trialOnly('a', pl, at + 864e5) === null); }
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('REVIEW TEST: worker part skipped (no node:sqlite)'); }
if (DatabaseSync) {
  const sql = new DatabaseSync(':memory:');
  const stmt = (q) => { const st = { a: [], bind(...a) { st.a = a; return st; }, async run() { const r = sql.prepare(q).run(...st.a); return { meta: { changes: r.changes, last_row_id: Number(r.lastInsertRowid) } }; }, async first() { return sql.prepare(q).get(...st.a) || null; }, async all() { return { results: sql.prepare(q).all(...st.a) }; } }; return st; };
  const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const y of l) await y.run(); } };
  const up = { 'v/showreel-88-pinchzoom.mp4': 1000, 'c/showreel-88-pinchzoom-cover.jpg': 2000, 'v/showreel-c3-why-manhole.mp4': 3000 };
  const REELS = { head: async (k) => (up[k] ? { uploaded: new Date(up[k]) } : null) };
  const wakes = [], fetchOrig = globalThis.fetch; globalThis.fetch = async (u, o) => { wakes.push(JSON.parse(o.body).inputs); return { status: 204 }; };
  const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', GH_WAKE_TOKEN: 'k', DB, REELS, ASSETS: { fetch: async (r) => new Response(JSON.stringify(new URL(r.url).pathname === '/showreels/captions.json' ? caps : {})) } }, waits = [], ctx = { waitUntil(p) { waits.push(p); } };
  const lg = await worker.fetch(new Request('https://t/login', { method: 'POST', body: new URLSearchParams({ username: 'u', password: 'p' }) }), env, ctx);
  const cookie = (lg.headers.get('Set-Cookie') || '').split(';')[0];
  const post = async (b, c = cookie) => { const r = await worker.fetch(new Request('https://t/api/review', { method: 'POST', headers: { Cookie: c, 'Content-Type': 'application/json', 'X-Requested-With': 'reel' }, body: JSON.stringify(b) }), env, ctx); await Promise.all(waits); return { s: r.status, j: await r.json() }; };
  const one = async (k) => (await worker.fetch(new Request('https://t/api/review/' + encodeURIComponent(k), { headers: { Cookie: cookie } }), env, ctx)).json();
  const all = async () => (await worker.fetch(new Request('https://t/api/review', { headers: { Cookie: cookie } }), env, ctx)).json();
  { let reads = 0; const f = env.ASSETS.fetch, marked = { fetch: async (r) => { if (!/captions\.json/.test(r.url)) return f(r); const t = JSON.stringify(caps), x = new Response(t, { headers: { ETag: '"' + createHash('md5').update(t).digest('hex') + '"' } }), j = x.json.bind(x); x.json = () => { reads++; return j(); }; return x; } };
    env.ASSETS = marked; await all(); const n = reads; await all(); await one('showreel-88-pinchzoom'); ok('the list of reels is read once while the file is the same', n >= 1 && reads === n);
    const was = caps['showreel-88-pinchzoom'].caption; caps['showreel-88-pinchzoom'].caption += ' x'; await one('showreel-88-pinchzoom'); caps['showreel-88-pinchzoom'].caption = was; ok('a changed file is read again at once', reads === n + 1); }   // the marked file stays for the checks below: a changed caption must still void an approval
  ok('a reel nobody reviewed is waiting, not valid', (await one('showreel-88-pinchzoom')).state === 'waiting' && (await one('showreel-88-pinchzoom')).valid === false);
  ok('approve needs a time', (await post({ reel: 'showreel-88-pinchzoom', act: 'approve' })).s === 400);
  ok('approve with his time', (await post({ reel: 'showreel-88-pinchzoom', act: 'approve', day: '2026-12-24', time: '21:30' })).s === 200);
  let r = await one('showreel-88-pinchzoom'); ok('approved: valid at his day and time', r.valid && r.state === 'approved' && r.day === '2026-12-24' && r.time === '21:30');
  ok('the builder hears the approval', wakes.some((w) => w.cmd === 'verdict' && w.reel === 'showreel-88-pinchzoom' && /APPROVED for 2026-12-24 21:30/.test(w.text)));
  up['c/showreel-88-pinchzoom-cover.jpg'] = 2500; r = await one('showreel-88-pinchzoom'); ok('a new cover voids the approval (approve again)', !r.valid && r.state === 'changed' && /approve it again/.test(r.why));
  up['c/showreel-88-pinchzoom-cover.jpg'] = 2000; caps['showreel-88-pinchzoom'].caption += ' new words'; ok('a changed caption voids it too', !(await one('showreel-88-pinchzoom')).valid);
  { const auto = async (b) => { const x = await worker.fetch(new Request('https://t/api/auto', { method: b ? 'POST' : 'GET', headers: { Cookie: cookie, 'Content-Type': 'application/json', 'X-Requested-With': 'reel' }, body: b && JSON.stringify(b) }), env, ctx); return { s: x.status, j: await x.json() }; }, off = (j) => Object.values(j.channels).filter((c) => !c.app).length;
    let a = await auto({ ch: 'c3', off: true }); const t = a.j.channels.c3.since; ok('uploads: one channel paused, with the time', off(a.j) === 1 && /^20/.test(t)); await new Promise((q) => setTimeout(q, 5));
    a = await auto({ ch: 'all', off: true }); ok('uploads: all paused at once; the first keeps its time', off(a.j) === Object.keys(a.j.channels).length && a.j.channels.c3.since === t);
    a = await auto({ ch: 'all', off: false }); ok('uploads: all on again', off(a.j) === 0 && a.j.channels.c3.since === null); ok('uploads: an unknown channel changes nothing', (await auto({ ch: 'x', off: true })).s === 400);
    const H = { reel: 'showreel-88-pinchzoom', hold: true, hand: true }, row = (st, at) => sql.prepare('INSERT INTO ig_publish (reel, ch, state, line, at, started) VALUES (?, ?, ?, ?, ?, ?) ON CONFLICT(reel) DO UPDATE SET state = excluded.state, at = excluded.at').run(H.reel, 'web', st, 'x', at, at), now = new Date().toISOString();
    row('uploading', now); a = await auto(H); ok('by hand: refused while the studio is putting it up', a.s === 409 && a.j.error === 'busy' && !(await auto()).j.held.length);
    row('posted', now); a = await auto(H); ok('by hand: refused once it is up', a.s === 409 && a.j.error === 'up'); row('failed', now); a = await auto(H); ok('by hand: allowed after a failed upload, and the studio lets go of it', a.s === 200 && a.j.held.includes(H.reel));
    a = await auto({ reel: H.reel, hold: false }); ok('by hand: the studio can take it back', a.s === 200 && !a.j.held.length); sql.exec('DELETE FROM ig_publish'); }
  ok('not fit without a note, moved a day', (await post({ reel: 'showreel-c3-why-manhole', act: 'notfit', day: '2026-12-25' })).s === 200);
  r = await one('showreel-c3-why-manhole'); ok('not fit: being reworked, never valid, new day kept', r.state === 'rework' && !r.valid && r.day === '2026-12-25');
  ok('the builder hears "not fit" and the day', wakes.some((w) => w.reel === 'showreel-c3-why-manhole' && /not fit \(move to 2026-12-25\)/.test(w.text)));
  up['v/showreel-c3-why-manhole.mp4'] = 3500; r = await one('showreel-c3-why-manhole'); ok('a new upload after not fit comes back for his OK on the new day', r.state === 'back' && r.day === '2026-12-25' && !r.valid);
  ok('the app list says back too', (await all()).reviews['showreel-c3-why-manhole'].state === 'back');
  up['v/showreel-c3-why-manhole.mp4'] = 3000;
  ok('a reel with no video cannot be approved', (await post({ reel: 'showreel-c3-why-manhole', act: 'approve', time: '20:00' }).then(async (x) => { delete up['v/showreel-c3-why-manhole.mp4']; return post({ reel: 'showreel-c3-why-manhole', act: 'approve', time: '20:00' }); })).s === 409);
  ok('undo puts it back to waiting', (await post({ reel: 'showreel-c3-why-manhole', act: 'undo' })).s === 200 && (await one('showreel-c3-why-manhole')).state === 'waiting');
  const a = await all(); ok('the list and the first-time counts (web 1 of 1, Turns Out 1 approved first? no: its first decision was approve)', a.reviews['showreel-88-pinchzoom'] && a.stats.web && a.stats.web.reviewed === 1 && a.stats.web.firstTime === 1);
  { const st = await post({ act: 'selftest' }); ok('selftest writes, reads back and deletes a test row', st.s === 200 && st.j && st.j.ok && st.j.wrote && st.j.deleted); ok('selftest leaves nothing behind', !Object.keys((await all()).reviews).some((k) => /^selftest/.test(k))); }
  ok('a visitor (no sign-in) cannot decide', (await post({ reel: 'showreel-88-pinchzoom', act: 'approve', time: '20:00' }, '')).s >= 400);
  ok('reviewOf (the poster\'s read) agrees with the app', (await W.reviewOf(env, 'showreel-c3-why-manhole', caps)).state === 'waiting');
  { const l = await W.listApprovals(env, caps); ok('listApprovals lists approvals with their time', Array.isArray(l) && l.some((x) => x.key === 'showreel-88-pinchzoom' && x.time === '21:30' && x.at)); ok('reviewOf carries the approval time (at)', !!(await W.reviewOf(env, 'showreel-88-pinchzoom', caps)).at); }
  // what went out (24 Dec 2026)
  { const now = Date.parse('2026-12-24T15:00:00+05:30'), t = (h) => new Date(now - h * 36e5).toISOString(), base = { now, chOf: () => 'web', conn: { web: 'UCw', c3: 'UCt' }, ytOn: { web: true, c3: true } }, IG = 'https://www.instagram.com/reel/a/';
    const l = W.outItems({ ...base, posts: [{ reel: 'showreel-a', ch: 'web', state: 'posted', at: t(1), started: t(1), permalink: IG }, { reel: 'showreel-b', ch: 'c3', state: 'posted', at: t(.2), started: t(.3) }, { reel: 'showreel-c', ch: 'c3', state: 'posted', at: t(2), started: t(2) }, { reel: 'showreel-d', ch: 'web', state: 'failed', at: t(3), started: t(3) }, { reel: 'showreel-old', ch: 'web', state: 'posted', at: t(60), started: t(60) }],
      trials: [{ day: '2026-12-24-r', ch: 'web', reel: 'showreel-r', state: 'posted', at: t(2), started: t(2), line: 'Posted' }, { day: '2026-12-24', ch: 'web', reel: 'showreel-h', state: 'posted', at: t(1.5), started: t(1.5), line: 'Posted by hand' }], ticks: [{ id: 'showreel-a', at: t(1) }, { id: 'showreel-r', at: t(2) }, { id: 'showreel-m', at: t(4) }], shorts: { 'showreel-a': { at: t(.9), url: 'https://www.youtube.com/shorts/a' } }, once: [{ channel: 'UCw', reel: 'showreel-r', state: 'up', url: 'u', at: t(90) }], seen: ['showreel-a', 'showreel-c'] }), by = Object.fromEntries(l.map((x) => [x.key, x]));
    ok('out: each reel once, old ones gone, newest first', l.length === 7 && !by['showreel-old'] && l[0].key === 'showreel-b' && l.filter((x) => x.reel === 'showreel-r').length === 1);
    ok('out: up on both with its links; Done hides it', by['showreel-a'].ig.url === IG && by['showreel-a'].yt.st === 'up' && by['showreel-a'].seen);
    ok('out: a Short on its way, then late = failed, and Done never hides a failed one', by['showreel-b'].yt.st === 'uploading' && by['showreel-c'].yt.st === 'failed' && by['showreel-c'].bad && !by['showreel-c'].seen);
    ok('out: a failed Instagram upload is bad; a reel already on the channel says so; a hand post promises no Short', by['showreel-d'].bad && by['trial:2026-12-24-r'].yt.st === 'before' && by['trial:2026-12-24-r'].trial && by['trial:2026-12-24'].yt === null && by['showreel-m'].yt === null);
    const call = async (m, b, c = cookie) => { const r = await worker.fetch(new Request('https://t/api/out', { method: m, headers: { Cookie: c, 'Content-Type': 'application/json', 'X-Requested-With': 'reel' }, body: b ? JSON.stringify(b) : undefined }), env, ctx); return { s: r.status, j: await r.json().catch(() => null) }; };
    ok('out: the list answers with no uploads yet', (await call('GET')).s === 200); sql.exec(`INSERT INTO ig_publish (reel, ch, state, at, started) VALUES ('showreel-88-pinchzoom', 'web', 'posted', '${new Date().toISOString()}', '${new Date().toISOString()}')`);
    const dn = await call('POST', { key: 'showreel-88-pinchzoom', seen: true }), g = (await call('GET')).j.items; ok('out: Done is stored and touches no posted state', dn.s === 200 && g[0].seen && sql.prepare("SELECT state FROM ig_publish WHERE reel = 'showreel-88-pinchzoom'").get().state === 'posted' && (await call('POST', { key: 'showreel-88-pinchzoom', seen: false })).s === 200 && !(await call('GET')).j.items[0].seen);
    ok('out: a visitor cannot tick', (await call('POST', { key: 'showreel-88-pinchzoom', seen: true }, '')).s >= 400); }
  // asks in the app's "Needs you" row (24 Dec 2026)
  { const call = async (m, path, b, c = cookie) => { const r = await worker.fetch(new Request('https://t' + path, { method: m, headers: { Cookie: c, 'Content-Type': 'application/json', 'X-Requested-With': 'reel' }, body: b ? JSON.stringify(b) : undefined }), env, ctx); await Promise.all(waits); return { s: r.status, j: await r.json().catch(() => null) }; };
    const opts = [{ label: 'Voice A', audio: '/reels/study/a.mp4' }, { label: 'Voice B', audio: 'https://elsewhere.example/b.mp4' }], put = await call('PUT', '/api/asks/voice', { question: 'Pick a voice', kind: 'choice', options: opts, due: '2026-12-24T19:00+05:30', channel: 'tech', from: 'Tech thread' }), open = (await call('GET', '/api/asks')).j.asks;
    ok('ask: a choice with a time and its sounds; only our own store is played', put.s === 200 && open.length === 1 && open[0].kind === 'choice' && open[0].due === '2026-12-24T19:00+05:30' && open[0].options[0].audio === '/reels/study/a.mp4' && open[0].options[1].audio === null);
    ok('ask: a choice needs two different options', (await call('PUT', '/api/asks/bad', { question: 'x', kind: 'choice', options: [opts[0]] })).s === 400 && (await call('PUT', '/api/asks/bad', { question: 'x', kind: 'choice', options: [opts[0], opts[0]] })).s === 400);
    ok('ask: a visitor cannot answer', (await call('POST', '/api/asks/voice/answer', { answer: 'Voice A' }, '')).s >= 400);
    const an = await call('POST', '/api/asks/voice/answer', { answer: 'Voice A: warmer' }), w = wakes[wakes.length - 1]; ok('ask: the answer is stored, leaves the list and wakes the studio with the id only', an.j.stored && !(await call('GET', '/api/asks')).j.asks.length && (await call('GET', '/api/asks?answered=1')).j.asks[0].answer === 'Voice A: warmer' && w.cmd === 'ref' && w.text === 'ASK voice');
    ok('ask: clear removes it', (await call('DELETE', '/api/asks/voice')).s === 200 && !(await call('GET', '/api/asks?answered=1')).j.asks.length); }
  globalThis.fetch = fetchOrig;
}
console.log(fails.length ? `REVIEW TEST: ${fails.length} FAILED` : 'REVIEW TEST: PASS'); process.exit(fails.length ? 1 : 0);
