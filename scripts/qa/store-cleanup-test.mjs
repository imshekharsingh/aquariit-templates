// The store clean-up's rules: what may go and what must stay (scripts/store-cleanup.mjs), and the locked copy of the app's data (scripts/app-copy.mjs).
import assert from 'node:assert/strict';
import { choose, reelOf } from '../store-cleanup.mjs';
import { collect, pack, unpack, rebuild, COPY, NEVER } from '../app-copy.mjs';
import { newKey } from '../private-view.mjs';
const D = 864e5, now = 100 * D, f = (key, ago) => ({ key, size: 1e6, at: now - ago * D });
const files = [f('v/showreel-a.mp4', 5), f('v/ver/showreel-a-v1.mp4', 9), f('v/ver/showreel-a-v2.mp4', 5), f('v/ver/showreel-a-blender.mp4', 6), f('v/ver/showreel-a-sound.flac', 6), f('v/study/showreel-a-preview.mp4', 2), f('drafts/showreel-a-d1.mp4', 8),
  f('drafts/showreel-a-d2.mp4', 8), f('drafts/showreel-a-d1.grade.json', 8), f('v/ver/showreel-p-v1.mp4', 9), f('v/ver/showreel-p-blender.mp4', 9), f('v/study/showreel-p-old-open.mp4', 9), f('v/ver/showreel-w-v1.mp4', 9), f('v/study/showreel-zz-test.mp4', 9),
  f('c/keep/showreel-p.mp4', 30), f('refs/1.mp4', 30), f('c/showreel-a-cover.jpg', 30), f('looks/showreel-a-1.jpg', 30), f('v/showreel-p.mp4', 14), f('v/ver/showreel-new-v1.mp4', 9), f('v/showreel-new.mp4', 9)];
const x = { reels: new Set(['showreel-a', 'showreel-p', 'showreel-w', 'showreel-new']), posted: { 'showreel-p': now - 5 * D, 'showreel-new': now - 1 * D }, approvals: [{ reel: 'showreel-a', video: now - 5 * D }], good: new Set(['showreel-a-d2']), text: '"src":"study/showreel-p-old-open"' };
const r = Object.fromEntries(choose(files, x, now).map((q) => [q.key, q]));
assert.deepEqual(Object.values(r).filter((q) => q.go).map((q) => q.key).sort(), ['drafts/showreel-a-d1.mp4', 'v/ver/showreel-a-v1.mp4', 'v/ver/showreel-new-v1.mp4', 'v/ver/showreel-p-blender.mp4', 'v/ver/showreel-p-v1.mp4']);
for (const k of ['v/showreel-a.mp4', 'v/showreel-p.mp4', 'c/keep/showreel-p.mp4', 'refs/1.mp4', 'c/showreel-a-cover.jpg', 'looks/showreel-a-1.jpg', 'drafts/showreel-a-d1.grade.json']) assert.equal(r[k], undefined, k + ' is never looked at');
assert.match(r['v/ver/showreel-a-v2.mp4'].why, /approved/); assert.match(r['v/ver/showreel-a-blender.mp4'].why, /scene or sound/); assert.match(r['v/ver/showreel-w-v1.mp4'].why, /no newer finished film/);
assert.match(r['v/study/showreel-p-old-open.mp4'].why, /named/); assert.match(r['v/study/showreel-zz-test.mp4'].why, /not known/); assert.match(r['v/study/showreel-a-preview.mp4'].why, /newer than/);
assert.equal(reelOf('showreel-tech-x-v2-v1', new Set(['showreel-tech-x', 'showreel-tech-x-v2'])), 'showreel-tech-x-v2');

const T = { reel_review: [{ reel: 'a', day: null }], reel_uploaded: [{ id: 'a', at: 't' }], ig_media: [{ ig_id: '1', caption: 'héllo' }], yt_conn: [{ ch: 'web', refresh: 'x' }], ig_tokens: [{ slot: 2 }], ig_comments: [{ text: 'hi' }] };
const sql = { reel_review: 'CREATE TABLE reel_review (reel TEXT PRIMARY KEY, day TEXT)', reel_uploaded: 'CREATE TABLE reel_uploaded (id TEXT PRIMARY KEY, at TEXT)', ig_media: 'CREATE TABLE ig_media (ig_id TEXT PRIMARY KEY, caption TEXT)' };
const q = async (s) => (/sqlite_master/.test(s) ? Object.keys(T).map((name) => ({ name, sql: sql[name] || '' })) : T[/FROM "(\w+)"/.exec(s)[1]]);
const d = await collect(q, 'now'); assert.deepEqual(Object.keys(d.tables), ['reel_review', 'reel_uploaded', 'ig_media']); assert.deepEqual(d.left, ['yt_conn', 'ig_tokens', 'ig_comments']);
assert.ok(!COPY.some((t) => NEVER.test(t))); const k = newKey(), back = unpack(pack(d, k.pub), k.pem), b = await rebuild(back); assert.ok(b.out.every((t) => t.ok) && b.out.length === 3);
assert.throws(() => unpack(pack(d, k.pub), newKey().pem)); back.tables.ig_media.rows[0].caption = 'changed'; assert.ok((await rebuild(back)).out.some((t) => !t.ok), 'a changed copy is caught');
T.ig_media[0].caption = 'IG' + 'A'.repeat(60); await assert.rejects(collect(q, 'now'), /looks like a key/); T.ig_media = []; await assert.rejects(collect(q, 'now'), /empty/);
console.log('store clean-up and data copy: rules hold');
const { month, judge, cards } = await import('../cf-limits.mjs');
const days = Object.fromEntries(Array.from({ length: 24 }, (_, i) => [`2026-12-${String(i + 1).padStart(2, '0')}`, 5])), m = month(days, Date.parse('2026-12-25T04:00:00Z'), 12);
assert.ok(Math.abs(m.sofar - (24 * 5 + 12) / 25) < 1e-9 && Math.abs(m.end - (24 * 5 + 7 * 12) / 31) < 1e-9);
const j = judge({ requests: 71000, rowsRead: 1e6, rowsWritten: 10, storeGB: 12, month: m, opsA: 1, opsB: 1 }); assert.deepEqual(j.filter((r) => r.p >= 70).map((r) => r.p), [71]);
assert.deepEqual(cards(j).map((c) => [c.id, c.level]), [['limit-requests', 70]]); assert.deepEqual(cards(judge({ requests: 1, rowsRead: 4.6e6, rowsWritten: 10, storeGB: 1, month: { end: 1 }, opsA: 1, opsB: 1 })).map((c) => [c.id, c.level]), [['limit-rows-read', 90]]);
console.log('free limits: maths holds');
