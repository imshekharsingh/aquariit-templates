// The app's timer looks only at the approvals it can act on now (timerApprovals, 29 Dec 2026). It must decide exactly what the full list would: same starts, same warnings, same
// reminders left out, at every moment of several days; and it asks the store about each file once a run. Real captions, a made-up store and approvals. Run: node scripts/qa/timer-light-test.mjs
import { readFileSync } from 'node:fs';
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('TIMER LIGHT TEST: skipped (no node:sqlite)'); process.exit(0); }
const W = await import('../../src/worker.js'), U = await import('../../src/upload-core.js'), CFG = JSON.parse(readFileSync('design/auto-post.json', 'utf8'));
const sql = new DatabaseSync(':memory:'), stmt = (q, a = []) => ({ bind: (...b) => stmt(q, b), run: async () => ({ meta: { changes: Number(sql.prepare(q).run(...a).changes) } }), first: async () => sql.prepare(q).get(...a) || null, all: async () => ({ results: sql.prepare(q).all(...a) }) });
const DB = { prepare: (q) => stmt(q), exec: async (q) => sql.exec(q), batch: async (l) => { const o = []; for (const s of l) o.push(await s.run()); return o; } };
let bad = 0, n = 0, heads = 0; const ok = (t, c) => { n++; if (!c) { bad++; console.log('FAIL ' + t); } };
const T0 = Date.parse('2026-12-29T00:00:00Z'), MIN = 60e3, day = (d) => new Date(T0 + d * 864e5).toISOString().slice(0, 10);
const gone = new Set(['v/showreel-web-n3.mp4']), REELS = { head: async (k) => { heads++; return gone.has(k) ? null : { uploaded: new Date(5e11) }; }, get: async () => null, list: async () => ({ objects: [] }), put: async () => ({}), delete: async () => {} };
const caps = {}, rows = []; let seed = 7; const rnd = (k) => (seed = (seed * 16807) % 2147483647) % k, clock = () => `${String(rnd(24)).padStart(2, '0')}:${['00', '05', '30', '59'][rnd(4)]}`;
for (const ch of ['web', 'tech', 'c3', 'story', 'toggle', 'aquarii']) for (let i = 0; i < 24; i++) { const k = `showreel-${ch}-n${i}`, d = rnd(16) - 8; caps[k] = { channel: ch, postOn: day(d), postAt: clock(), caption: 'c' + i, ...(i % 11 === 5 ? { hidden: true } : {}), ...(ch === 'toggle' ? { queueNo: i + 1 } : {}) }; rows.push([k, day(rnd(5) ? d : rnd(16) - 8), clock(), i]); }
caps['showreel-web-n1'].standsInFor = 'showreel-web-n2'; rows.find((r) => r[0] === 'showreel-web-n1')[1] = rows.find((r) => r[0] === 'showreel-web-n2')[1];
const env = { DB, REELS, ASSETS: { fetch: async () => new Response(JSON.stringify(caps)) } }; await W.listApprovals(env, caps, T0);   // makes the tables
await W.autoPost({ ...env }, T0).catch(() => {});
for (const [k, d, t, i] of rows) { const sig = i % 7 === 3 ? 'old' : await U.reviewSig(env, k, caps[k]); sql.prepare('INSERT INTO reel_review (reel, state, day, time, sig, note, at) VALUES (?, ?, ?, ?, ?, NULL, ?)').run(k, i % 9 === 4 ? 'rework' : 'approved', d, t, sig || 'none', new Date(Date.parse(`${d}T${t}:00+05:30`) + (rnd(60) - 50) * 36e5).toISOString());
  if (i % 4 === 0) sql.prepare('INSERT OR IGNORE INTO reel_uploaded (id, at) VALUES (?, ?)').run(k, new Date(Date.parse(`${d}T${t}:00+05:30`)).toISOString()); }
sql.prepare('DELETE FROM auto_try').run(); sql.prepare('DELETE FROM ig_publish').run(); sql.prepare("INSERT INTO auto_try (reel, n, at) SELECT 'showreel-tech-n9', 2, 'x' WHERE 1").run();
const planOf = async (l, now) => { const es = U.autoEntries(l, caps), st = await U.uploadState(env, DB, es.map((e) => e.reel), l); return JSON.stringify(U.autoPostPlan(now, CFG, caps, st).sort((a, b) => (a.key < b.key ? -1 : 1))); };
const today = (l, now) => { const d = new Date(now + 5.5 * 36e5).toISOString().slice(0, 10); return U.autoEntries(l, caps).filter((e) => !e.trial && caps[e.reel].postOn === d).map((e) => e.reel).sort().join(); };
const soon = (l, now) => U.autoEntries(l, caps).filter((e) => { const x = U.autoDue(e) - now; return x > 0 && x <= U.AUTO_PRE_MS; }).map((e) => e.key + e.postAt).sort().join();
const late = (l, now) => l.filter((a) => { const d = Date.parse(`${a.day}T${a.time}:00+05:30`); return d > now - 26 * MIN && d <= now + 60 * MIN; }).map((a) => a.key + a.valid).sort().join();
let acts = 0, few = 0, full = 0;
for (let now = T0 - 3 * 864e5 + 28e3; now < T0 + 5 * 864e5; now += 26 * MIN) { const a = await W.listApprovals(env, caps, now), b = await W.timerApprovals(env, caps, now), p = await planOf(a, now), q = await planOf(b, now), at = new Date(now).toISOString(); acts += JSON.parse(p).filter((x) => x.act === 'post').length; full += a.length; few += b.length;
  ok(`${at}: the same plan\n  full ${p}\n  timer ${q}`, p === q); ok(`${at}: the same reels are the studio's today`, today(a, now) === today(b, now)); ok(`${at}: the same keys to check for the next hour`, soon(a, now) === soon(b, now)); ok(`${at}: the same missed ones`, late(a, now) === late(b, now)); }
ok(`the days really hold starts (${acts})`, acts > 50); ok(`far fewer looked at (${few} of ${full})`, few < full * 0.5);
heads = 0; const once = W.storeOnce(REELS); await Promise.all([once.head('v/a'), once.head('v/a'), once.head('c/a')]); await once.head('v/a'); ok('one question per file a run', heads === 2); await once.put('v/a'); await once.head('v/a'); ok('asked again after a write', heads === 3);
let fail = true; const sick = W.storeOnce({ head: async () => { if (fail) throw new Error('store'); return { ok: 1 }; } }); ok('a fault is thrown, not remembered', await sick.head('x').then(() => false, () => true)); fail = false; ok('and asked again', (await sick.head('x')).ok === 1);
console.log(bad ? `TIMER LIGHT TEST: ${bad} of ${n} FAILED` : `TIMER LIGHT TEST: PASS (${n})`); process.exit(bad ? 1 : 0);
