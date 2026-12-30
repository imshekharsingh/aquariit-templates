// Approvals posted long ago are not asked about in the store again (settledOf, 29 Dec 2026); everything he can still act on is. Run: node scripts/qa/settled-test.mjs
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('SETTLED TEST: skipped (no node:sqlite)'); process.exit(0); }
import assert from 'node:assert/strict';
import NO_OK from '../../design/no-ok.json' with { type: 'json' }; NO_OK.on = false;   // the live marks stay out of this test (scripts/qa/no-ok-test.mjs has them)
const W = await import('../../src/worker.js'), U = await import('../../src/upload-core.js'), sql = new DatabaseSync(':memory:');
const stmt = (q, a = []) => ({ bind: (...b) => stmt(q, b), run: async () => ({ meta: { changes: Number(sql.prepare(q).run(...a).changes) } }), first: async () => sql.prepare(q).get(...a) || null, all: async () => ({ results: sql.prepare(q).all(...a) }) });
const DB = { prepare: (q) => stmt(q), exec: async (q) => sql.exec(q), batch: async (l) => { const o = []; for (const s of l) o.push(await s.run()); return o; } };
const asked = [], when = {}, REELS = { head: async (k) => { asked.push(k); return { uploaded: new Date(when[k] || 5e11) }; }, get: async () => null, put: async () => ({}), delete: async () => {}, list: async () => ({ objects: [] }) };
const now = Date.now(), day = (n) => new Date(now + 5.5 * 36e5 - n * 864e5).toISOString().slice(0, 10), caps = {}, K = { oldUp: [9, 1], oldUpChanged: [9, 1], oldNotUp: [9, 0], oldNotUpChanged: [9, 0], newUpChanged: [1, 1], soon: [-1, 0], soonChanged: [-1, 0] };
for (const k in K) caps['showreel-web-' + k.toLowerCase()] = { channel: 'web', postOn: day(K[k][0]), postAt: '14:00', caption: k };
const env = { DB, REELS, ASSETS: { fetch: async () => new Response(JSON.stringify(caps)) }, BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p' };
await W.listApprovals(env, caps); await W.autoPost(env, now).catch(() => {});   // makes the tables
sql.exec('CREATE TABLE IF NOT EXISTS reel_uploaded (id TEXT PRIMARY KEY, at TEXT)');
for (const k in K) { const r = 'showreel-web-' + k.toLowerCase(); sql.prepare("INSERT INTO reel_review (reel, state, day, time, sig, note, at) VALUES (?, 'approved', ?, '14:00', ?, NULL, ?)").run(r, day(K[k][0]), await U.reviewSig(env, r, caps[r]), new Date(now - 12 * 864e5).toISOString());
  if (K[k][1]) sql.prepare('INSERT INTO reel_uploaded (id, at) VALUES (?, ?)').run(r, 'x'); if (/Changed/.test(k)) when['v/' + r + '.mp4'] = 6e11; }
const heads = () => new Set(asked.map((k) => k.replace(/^[vc]\/showreel-web-|-cover\.jpg$|\.mp4$/g, ''))), want = { oldup: true, oldupchanged: true, oldnotup: true, oldnotupchanged: false, newupchanged: false, soon: true, soonchanged: false };
asked.length = 0; const l = await W.listApprovals(env, caps); assert.deepEqual(Object.fromEntries(l.map((a) => [a.key.slice(13), a.valid])), want, 'only what is posted and long past is taken as he approved it');
assert.ok(!heads().has('oldup') && !heads().has('oldupchanged') && heads().size === 5, 'the store is not asked about those two');
asked.length = 0; const r = await (await W.default.fetch(new Request('https://x.test/api/review', { headers: { Authorization: 'Basic ' + btoa('u:p') } }), env, { waitUntil() {} })).json();
assert.deepEqual(Object.fromEntries(Object.entries(r.reviews).map(([k, v]) => [k.slice(13), v.valid])), want, 'the app\u2019s list says the same'); assert.equal(heads().size, 5);
{ const t = 'trial:' + day(6); const row = { reel: t, state: 'approved', day: day(6), time: '13:00', sig: 's' }, set = async () => [...await W.settledOf(env, DB, [row])]; assert.deepEqual(await set(), []); sql.prepare("INSERT INTO ig_trial (day, ch, reel, state, at, started) VALUES (?, 'web', 'x', 'posted', 'x', 'x')").run(day(6)); assert.deepEqual(await set(), [t], 'a trial counts once it is posted'); }
sql.exec('DROP TABLE reel_uploaded'); asked.length = 0; await assert.rejects(W.listApprovals(env, caps), 'the poster\u2019s list: no posted marks = a fault, never a guess');
console.log('SETTLED TEST: PASS');
