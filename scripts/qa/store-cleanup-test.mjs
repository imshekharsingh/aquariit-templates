// The store clean-up's rules: what may go and what must stay (scripts/store-cleanup.mjs), and the locked copy of the app's data (scripts/app-copy.mjs).
import assert from 'node:assert/strict';
import { choose, chooseAll, summary, chooseFilms, aheadOf, oldFilms, reelOf } from '../store-cleanup.mjs';
import { collect, pack, unpack, rebuild, COPY, NEVER } from '../app-copy.mjs';
import { newKey } from '../private-view.mjs';
const D = 864e5, now = 100 * D, f = (key, ago) => ({ key, size: 1e6, at: now - ago * D });
const files = [f('v/showreel-a.mp4', 5), f('v/ver/showreel-a-v1.mp4', 9), f('v/ver/showreel-a-v2.mp4', 5), f('v/ver/showreel-a-blender.mp4', 6), f('v/ver/showreel-a-sound.flac', 6), f('v/study/showreel-a-preview.mp4', 0.9), f('drafts/showreel-a-d1.mp4', 8),
  f('drafts/showreel-a-d2.mp4', 8), f('drafts/showreel-a-d1.grade.json', 8), f('v/ver/showreel-p-v1.mp4', 9), f('v/ver/showreel-p-blender.mp4', 9), f('v/study/showreel-p-old-open.mp4', 9), f('v/ver/showreel-w-v1.mp4', 9), f('v/study/showreel-zz-test.mp4', 9),
  f('c/keep/showreel-p.mp4', 30), f('refs/1.mp4', 30), f('c/showreel-a-cover.jpg', 30), f('looks/showreel-a-1.jpg', 30), f('v/showreel-p.mp4', 14), f('v/ver/showreel-new-v1.mp4', 9), f('v/showreel-new.mp4', 9)];
const x = { reels: new Set(['showreel-a', 'showreel-p', 'showreel-w', 'showreel-new']), posted: { 'showreel-p': now - 5 * D, 'showreel-new': now - 1 * D }, approvals: [{ reel: 'showreel-a', video: now - 5 * D }], good: new Set(['showreel-a-d2']), text: '"src":"study/showreel-p-old-open"' };
const r = Object.fromEntries(choose(files, x, now).map((q) => [q.key, q]));
assert.deepEqual(Object.values(r).filter((q) => q.go).map((q) => q.key).sort(), ['v/ver/showreel-a-v1.mp4', 'v/ver/showreel-new-v1.mp4', 'v/ver/showreel-p-blender.mp4', 'v/ver/showreel-p-v1.mp4']);
for (const k of ['v/showreel-a.mp4', 'v/showreel-p.mp4', 'c/keep/showreel-p.mp4', 'refs/1.mp4', 'c/showreel-a-cover.jpg', 'looks/showreel-a-1.jpg', 'drafts/showreel-a-d1.grade.json']) assert.equal(r[k], undefined, k + ' is never looked at');
assert.match(r['v/ver/showreel-a-v2.mp4'].why, /approved/); assert.match(r['v/ver/showreel-a-blender.mp4'].why, /scene or sound/); assert.match(r['v/ver/showreel-w-v1.mp4'].why, /no newer finished film/);
assert.match(r['v/study/showreel-p-old-open.mp4'].why, /named/); assert.match(r['v/study/showreel-zz-test.mp4'].why, /not known/); assert.match(r['v/study/showreel-a-preview.mp4'].why, /newer than/);
assert.equal(reelOf('showreel-tech-x-v2-v1', new Set(['showreel-tech-x', 'showreel-tech-x-v2'])), 'showreel-tech-x-v2');

// finished films: gone at 15 days only when posted with nothing ahead; whatever goes is always something the old age rule would have deleted
const films = [f('v/showreel-a.mp4', 20), f('v/showreel-p.mp4', 20), f('v/showreel-p-review.png', 20), f('v/techreel/x.mp4', 20), f('v/showreel-new.mp4', 20), f('v/showreel-old.mp4', 50), f('v/showreel-re.mp4', 30), f('v/showreel-p2.mp4', 14), f('v/ver/showreel-a-v1.mp4', 20), f('c/keep/showreel-p.mp4', 90), f('refs/1.mp4', 90), f('c/showreel-p-cover.jpg', 90)];
const fx = { ...x, posted: { ...x.posted, 'showreel-re': now - 25 * D, 'showreel-p2': now - 9 * D }, ahead: new Set(['showreel-re']) }, fr = chooseFilms(films, fx, now), why = Object.fromEntries(fr.map((q) => [q.key, q.why]));
assert.deepEqual(fr.filter((q) => q.go).map((q) => q.key).sort(), ['v/showreel-p-review.png', 'v/showreel-p.mp4', 'v/techreel/x.mp4']);
assert.ok(fr.filter((q) => q.go).every((q) => q.key.startsWith('v/') && now - films.find((g) => g.key === q.key).at > 15 * D), 'nothing goes that the old rule would have kept');
assert.match(why['v/showreel-a.mp4'], /no post planned/); assert.match(why['v/showreel-re.mp4'], /post ahead/); assert.match(why['v/showreel-new.mp4'], /last 3 days/); assert.deepEqual(oldFilms(fr), ['showreel-re'], 'a film with a post ahead is named from 22 days');
assert.deepEqual([...aheadOf({ caps: { c1: { postOn: '2026-12-26' }, c2: { postOn: '2026-12-25' }, c3: {} }, plan: { queue: [{ day: '2027-01-02', reel: 't1' }, { day: '2026-12-20', reel: 't0' }], reposts: [{ day: '2027-01-03', reel: 'r1' }] }, backlog: ['b1'],
  approvals: [{ reel: 'm1', day: '2027-01-08' }, { reel: 'm0', day: '2026-12-24' }, { reel: 'trial:2027-01-03-r', day: '2027-01-03' }] }, '2026-12-26')].sort(), ['b1', 'c1', 'm1', 'r1', 't1']);
const sh = (await import('node:fs')).readFileSync(new URL('../r2.sh', import.meta.url), 'utf8');
assert.ok(/--expire-days 30/.test(sh) && !/--expire-days 15/.test(sh) && sh.indexOf('lifecycle add') < sh.indexOf('lifecycle remove'), 'the old age rule goes only after the new one is there');

const T = { reel_review: [{ reel: 'a', day: null }], reel_uploaded: [{ id: 'a', at: 't' }], ig_media: [{ ig_id: '1', caption: 'héllo' }], yt_conn: [{ ch: 'web', refresh: 'x' }], ig_tokens: [{ slot: 2 }], ig_comments: [{ text: 'hi' }] };
const sql = { reel_review: 'CREATE TABLE reel_review (reel TEXT PRIMARY KEY, day TEXT)', reel_uploaded: 'CREATE TABLE reel_uploaded (id TEXT PRIMARY KEY, at TEXT)', ig_media: 'CREATE TABLE ig_media (ig_id TEXT PRIMARY KEY, caption TEXT)' };
const q = async (s) => (/sqlite_master/.test(s) ? Object.keys(T).map((name) => ({ name, sql: sql[name] || '' })) : T[/FROM "(\w+)"/.exec(s)[1]]);
const d = await collect(q, 'now'); assert.deepEqual(Object.keys(d.tables), ['reel_review', 'reel_uploaded', 'ig_media']); assert.deepEqual(d.left, ['yt_conn', 'ig_tokens', 'ig_comments']);
assert.ok(!COPY.some((t) => NEVER.test(t))); const k = newKey(), back = unpack(pack(d, k.pub), k.pem), b = await rebuild(back); assert.ok(b.out.every((t) => t.ok) && b.out.length === 3);
assert.throws(() => unpack(pack(d, k.pub), newKey().pem)); back.tables.ig_media.rows[0].caption = 'changed'; assert.ok((await rebuild(back)).out.some((t) => !t.ok), 'a changed copy is caught');
T.ig_media[0].caption = 'IG' + 'A'.repeat(60); await assert.rejects(collect(q, 'now'), /looks like a key/); T.ig_media = []; await assert.rejects(collect(q, 'now'), /empty/);
// one rule per kind (26 Dec 2026): a film stored twice goes at once, a posted reel's pieces after a day, drafts at 15 days, working copies at 7
const g = (key, ago, size, etag) => ({ key, size, at: now - ago * D, etag }), two = [g('v/showreel-a.mp4', 0.5, 5e6, 'e1'), g('v/ver/showreel-a-v1.mp4', 0.5, 5e6, 'e1'), g('v/study/showreel-a-final.mp4', 0.51, 5e6 + 40, 'e2'), g('v/study/showreel-a-preview.mp4', 0.5, 5e6, 'e3'),
  g('v/showreel-n.mp4', 0.01, 5e6, 'e4'), g('v/ver/showreel-n-v1.mp4', 0.01, 5e6, 'e4'), g('v/ver/showreel-a-blender.mp4', 20, 5e6, 'e5'), g('v/ver/showreel-p-blender.mp4', 6, 5e6, 'e6'), g('v/ver/showreel-ah-blender.mp4', 6, 5e6, 'e6'), g('drafts/showreel-a-d1.mp4', 14, 5e6, 'e7'), g('drafts/showreel-a-d2.mp4', 16, 5e6, 'e8'), g('c/refs/ref-1/x.mp4', 8, 5e6, 'e9'), g('c/refs/ref-1/y.mp4', 6, 5e6, 'e9'), g('c/refs/ref-2/x.mp4', 60, 5e6, 'e9'), g('refs/1.mp4', 90, 5e6, 'e9'), g('c/keep/showreel-p.mp4', 90, 5e6, 'e9')];
const zx = { ...x, reels: new Set(['showreel-a', 'showreel-p', 'showreel-ah', 'showreel-n']), posted: { 'showreel-p': now - 1.5 * D, 'showreel-ah': now - 9 * D }, ahead: new Set(['showreel-ah', 'showreel-a']), text: '', approvals: [], good: new Set(), states: { 'showreel-a': 'approved' } };
assert.deepEqual(chooseAll(two, zx, now).filter((q) => q.go).map((q) => q.key).sort(), ['c/refs/ref-1/x.mp4', 'drafts/showreel-a-d2.mp4', 'v/study/showreel-a-final.mp4', 'v/ver/showreel-a-v1.mp4', 'v/ver/showreel-p-blender.mp4']);
const sm = summary(two, zx, now); assert.deepEqual([sm.films.approved, sm.films.nodate, sm.files, sm.kinds.reduce((n, k) => n + k.files, 0)], [1, 1, 16, 16], 'every file is in one kind'); assert.ok(sm.next.files > 5);
// references: only studied ones, a day after, once; the recording is only overwritten by a copy that passed
const { pick, good } = await import('../ref-copies.mjs'), rf = [{ key: 'refs/1.mp4', size: 9, etag: 'a' }, { key: 'refs/2.mp4', size: 99, etag: 'b' }, { key: 'refs/3.mp4', size: 9, etag: 'c' }, { key: 'refs/4.mov', size: 9, etag: 'd' }, { key: 'refs/5.mp4', size: 9, etag: 'e' }, { key: 'refs/1-still-1.jpg', size: 9, etag: 'f' }], day = (n) => new Date(now - n * D).toISOString();
assert.deepEqual(pick(rf, [{ id: 1, state: 'studied', done_at: day(3) }, { id: 2, state: 'used', done_at: day(2) }, { id: 3, state: 'new', done_at: null }, { id: 4, state: 'studied', done_at: day(5) }, { id: 5, state: 'studied', done_at: day(0.5) }], { 4: 'd' }, now).map((q) => q.key), ['refs/2.mp4', 'refs/1.mp4']);
const A = { dur: 50, w: 1206, h: 2622, sound: true, size: 9e7 }, B = { dur: 50.03, w: 1080, h: 2348, sound: true, size: 6e6 }; assert.ok(good(A, B)); for (const bad of [{ dur: 48 }, { sound: false }, { w: 720 }, { h: 1920 }, { size: 10 }]) assert.ok(!good(A, { ...B, ...bad }), JSON.stringify(bad));
const rs = (await import('node:fs')).readFileSync(new URL('../ref-copies.mjs', import.meta.url), 'utf8'), po = ['copy(src, dst)', '!good(a, b)', 'stored(spare)', 'stored(f.key)', 'c.del(spare)'].map((t) => rs.lastIndexOf(t)); assert.ok(po.every((n, k) => n > 0 && (!k || n > po[k - 1])), 'made, checked, stored beside it, and only then in its place');
console.log('store clean-up and data copy: rules hold');
const { month, judge, cards, everything, extras } = await import('../cf-limits.mjs');
const days = Object.fromEntries(Array.from({ length: 24 }, (_, i) => [`2026-12-${String(i + 1).padStart(2, '0')}`, 5])), m = month(days, Date.parse('2026-12-25T04:00:00Z'), 12);
assert.ok(Math.abs(m.sofar - (24 * 5 + 12) / 25) < 1e-9 && Math.abs(m.end - (24 * 5 + 7 * 12) / 31) < 1e-9);
const j = judge({ requests: 71000, rowsRead: 1e6, rowsWritten: 10, storeGB: 12, month: m, opsA: 1, opsB: 1 }); assert.deepEqual(j.filter((r) => r.p >= 70).map((r) => r.p), [71]);
assert.deepEqual(cards(j).map((c) => [c.id, c.level]), [['limit-requests', 70]]); assert.deepEqual(cards(judge({ requests: 1, rowsRead: 4.6e6, rowsWritten: 10, storeGB: 1, month: { end: 1 }, opsA: 1, opsB: 1 })).map((c) => [c.id, c.level]), [['limit-rows-read', 90]]);
const ex = extras({ ms: [60, 200, 70], jobs: [[0, 6e5], [0, 3e5]] }), ev = everything(j, ex);
assert.deepEqual([ev.length, ev[0].id, ev.slice(-2).map((x) => [x.id, x.p])], [8, 'limit-requests', [['limit-timer', null], ['limit-renders', null]]], 'every limit is listed, worst first');
assert.ok(ex[0].text.includes('70 ms typical, 200 ms highest') && ex[1].text.includes('15 machine minutes') && extras({ ms: [], jobs: null }).length === 0, 'what could not be read is left out');
const { cutCard } = await import('../cf-limits.mjs'), cn = Date.parse('2026-12-26T10:00:00Z'), cr = (n, h) => Array.from({ length: n }, () => ({ status: 'exceededResources', datetime: new Date(cn - h * 36e5).toISOString() }));
assert.deepEqual([null, cr(2, 1), cr(3, 1), cr(10, 1), cr(10, 4)].map((l) => (cutCard(l, cn)[0] || {}).level), [undefined, undefined, 70, 90, undefined]);
const { storeCard } = await import('../cf-limits.mjs'); assert.deepEqual([0, 8.9, 9, 10.2].map((g) => (storeCard(g)[0] || {}).level), [undefined, undefined, undefined, 90]);
const { held } = await import('../store-hold.mjs'), hx = { caps: { 'showreel-a': { postOn: '2026-12-30' }, 'showreel-late': { postOn: '2026-12-24' }, 'showreel-old': { postOn: '2026-12-01' }, 'showreel-t': { postOn: '2026-12-01' } }, plan: { queue: [{ day: '2026-12-28', reel: 'showreel-t' }] } }, hn = Date.parse('2026-12-26T06:00:00Z');
for (const k of ['v/study/showreel-a-preview.mp4', 'v/study/showreel-late-preview.mp4', 'v/study/showreel-new-one-preview.mp4', 'v/study/showreel-t-preview.mp4', 'v/study/showreel-old-final.mp4', 'v/showreel-old.mp4', 'v/ver/showreel-old-v2.mp4', 'c/study/x.txt']) assert.equal(held(k, hx, hn), false, k + ' must go through');
for (const k of ['v/study/showreel-old-n1.mp4', 'v/study/showreel-old-preview-stills.png', 'v/study/speed-test.mp4']) assert.equal(held(k, hx, hn), true, k + ' waits');
console.log('free limits: maths holds');
