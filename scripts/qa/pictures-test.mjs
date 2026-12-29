// Picture posts (client, 29 Dec 2026): the list and its checks, what his OK covers, and the real job (scripts/ig-publish.mjs) against the real app code and a mock
// Instagram. Nothing is posted for real. Run: node scripts/qa/pictures-test.mjs
import http from 'node:http';
import { spawn } from 'node:child_process';
import { mkdtempSync, mkdirSync, rmSync, readdirSync, copyFileSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { makeList, checkPicture, picName, jpegSize, studioKey, seal, open } from '../pictures.mjs';
import { isPics, mediaKey, reviewSig, reviewState } from '../../src/upload-core.js';
import { wantsLabel } from '../ai-label.mjs';
// the job reads the switch and the post list from its own folder: a copy with the demo row in it and the channel on
const ROOT = mkdtempSync(join(tmpdir(), 'pics-')); process.on('exit', () => rmSync(ROOT, { recursive: true, force: true }));
for (const [d, re] of [['scripts', /\.mjs$/], ['src', /\.js$/], ['design', /\.json$/], ['templates/studio', /\.json$/]]) { mkdirSync(join(ROOT, d), { recursive: true }); for (const f of readdirSync(d)) if (re.test(f)) copyFileSync(join(d, f), join(ROOT, d, f)); }
const CFG = JSON.parse(readFileSync('design/auto-post.json', 'utf8')); CFG.channels.aquarii.on = true; writeFileSync(join(ROOT, 'design/auto-post.json'), JSON.stringify(CFG));
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('PICTURES TEST: skipped (this Node has no node:sqlite)'); process.exit(0); }
const { default: worker } = await import('../../src/worker.js');
let bad = 0; const ok = (n, c, more = '') => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}${c ? '' : ' ' + more}`); };
const jpg = (seed, w = 1080, h = 1350, len = 400) => { const b = Buffer.alloc(len, seed); b.set([0xff, 0xd8, 0xff, 0xc0, 0, 17, 8, h >> 8, h & 255, w >> 8, w & 255], 0); b.set([0xff, 0xd9], len - 2); return b; };
const throws = (f) => { try { f(); return ''; } catch (e) { return e.message; } };

// ---------- the list ----------
const A = jpg(1), B = jpg(2), C = jpg(3), L = makeList([A, B, C], ['one', '', 'three']);
ok('size is read from the file', JSON.stringify(jpegSize(A)) === '{"h":1350,"w":1080}');
ok('three pictures, in order, named by their bytes', L.pictures.map((x) => x.f).join() === [A, B, C].map(picName).join() && L.pictures[2].alt === 'three');
ok('one picture or eleven: refused', /2 to 10/.test(throws(() => makeList([A]))) && /2 to 10/.test(throws(() => makeList(Array.from({ length: 11 }, (_, i) => jpg(i))))));
ok('square, small, cut off, a PNG, twice the same: refused', !!throws(() => makeList([A, jpg(2, 1080, 1080)])) && !!throws(() => makeList([A, jpg(2, 540, 675)])) && !!throws(() => makeList([A, B.subarray(0, 300)])) && !!throws(() => makeList([A, Buffer.from('89504e47'.repeat(40), 'hex')])) && !!throws(() => makeList([A, A])));
ok('over 8 MB: refused', /8 MB/.test(checkPicture(jpg(1, 1080, 1350, 8e6 + 1))));
ok('another picture under an approved name: refused', !!checkPicture(B, picName(A)) && !checkPicture(A, picName(A)));
const R = 'showreel-aquarii-post-1-demo';
{ const k = studioKey('a-made-up-key-for-the-test'), R0 = 'showreel-aquarii-post-1-demo', box = seal(R0, [A, B, C], ['one', '', 'three'], k.pub), o = open(R0, box, k.pem);
  ok('sent locked, opened the same: files, order and descriptions', JSON.stringify(o.list) === JSON.stringify(L) && o.files.every((b, i) => b.equals([A, B, C][i])));
  const no = (f) => { try { f(); return false; } catch { return true; } };
  ok('the wrong key, a changed box, another post: refused', no(() => open(R0, box, studioKey('another-made-up-key-here').pem)) && no(() => { const x = Buffer.from(box); x[200] ^= 1; open(R0, x, k.pem); }) && no(() => open('showreel-aquarii-post-2-demo', box, k.pem)));
  ok('no studio key: nothing works', no(() => studioKey('')) && no(() => studioKey(undefined))); }
ok('only -post-<n>- names are picture posts', isPics(R) && isPics('showreel-post-3-x') && !['showreel-aquarii-1-busiest-day', 'showreel-c3-post-office', 'showreel-toggle-3-postcard'].some(isPics) && mediaKey('showreel-a') === 'v/showreel-a.mp4');
ok('AI label: every picture post has it, unless it says false', wantsLabel('aquarii', { pictures: 7 }) && wantsLabel('aquarii', {}) && !wantsLabel('aquarii', { pictures: 7, igAiLabel: false }));

// ---------- the real job ----------
const DDL = ['ig_publish (reel TEXT PRIMARY KEY, ch TEXT NOT NULL, state TEXT NOT NULL, line TEXT, error TEXT, media_id TEXT, permalink TEXT, at TEXT NOT NULL, started TEXT NOT NULL)', 'ig_trial (day TEXT PRIMARY KEY, ch TEXT, reel TEXT, first_line TEXT, kind TEXT, why TEXT, state TEXT, line TEXT, error TEXT, media_id TEXT, permalink TEXT, at TEXT, started TEXT)', 'reel_uploaded (id TEXT PRIMARY KEY, at TEXT NOT NULL)', 'reel_review (reel TEXT PRIMARY KEY, state TEXT NOT NULL, day TEXT, time TEXT, sig TEXT, note TEXT, at TEXT NOT NULL)', 'auto_hold (reel TEXT PRIMARY KEY, at TEXT NOT NULL)', 'auto_switch (ch TEXT PRIMARY KEY, off INTEGER NOT NULL, at TEXT NOT NULL)', 'auto_try (reel TEXT PRIMARY KEY, n INTEGER NOT NULL, at TEXT NOT NULL, why TEXT)'];
const CAP = { channel: 'aquarii', caption: 'Five reasons a website loses customers\nWhich one is yours?', pictures: 3, postOn: '2027-01-05' };
const serve = (h) => new Promise((res) => { const s = http.createServer(h); s.listen(0, '127.0.0.1', () => res(s)); }), read = (q) => new Promise((res) => { let b = ''; q.on('data', (d) => (b += d)); q.on('end', () => res(b)); });
async function world() {
  const sql = new DatabaseSync(':memory:'), stmt = (q) => { let a = []; const o = { bind(...x) { a = x; return o; }, async run() { return { meta: { changes: Number(sql.prepare(q).run(...a).changes) } }; }, async first() { return sql.prepare(q).get(...a) || null; }, async all() { return { results: sql.prepare(q).all(...a) }; } }; return o; };
  for (const t of DDL) sql.exec('CREATE TABLE ' + t);
  const w = { posts: [], made: {}, n: 0, publishes: 0, status: [], cap: { ...CAP }, store: {}, refuse: 0, sql };
  w.put = (k, b) => { b = Buffer.from(b); w.store[k] = { b, etag: picName(b).slice(0, 20), uploaded: new Date() }; };
  w.set = (files) => { const l = makeList(files); files.forEach((b, i) => w.put('pics/' + l.pictures[i].f, b)); w.put(mediaKey(R), JSON.stringify(l)); };
  const obj = (k) => { const o = w.store[k]; return o ? { ...o, size: o.b.length, httpEtag: `"${o.etag}"`, body: o.b, json: async () => JSON.parse(o.b) } : null; };
  w.env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', DB: { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { const r = []; for (const x of l) r.push(await x.run()); return r; } },
    REELS: { head: async (k) => obj(k), get: async (k) => obj(k) },
    ASSETS: { fetch: async (r) => (/captions\.json$/.test(new URL(r.url).pathname) ? new Response(JSON.stringify({ [R]: w.cap })) : new Response('x', { status: 404 })) } };
  w.ig = await serve(async (q, s) => { const u = new URL(q.url, 'http://x'), b = new URLSearchParams(await read(q)), send = (o, k = 200) => { s.writeHead(k, { 'Content-Type': 'application/json' }); s.end(JSON.stringify(o)); };
    if (u.pathname === '/me') return send({ user_id: '1', username: 'aquariitechnologies' });
    if (u.pathname === '/me/media' && q.method === 'GET') return send({ data: w.posts });
    if (u.pathname === '/me/media') { const p = Object.fromEntries(b); delete p.access_token; if (p.image_url && ++w.asked === w.refuse) return send({ error: { message: 'bad picture', code: 2207004 } }, 400);
      if (p.image_url) { const g = await fetch(p.image_url); if (!g.ok) return send({ error: { message: 'cannot fetch', code: 2207052 } }, 400); p.bytes = picName(Buffer.from(await g.arrayBuffer())); }
      const id = 'C' + (++w.n); w.made[id] = { ...p, st: 'FINISHED' }; if (w.onMade) await w.onMade(p); return send({ id }); }
    if (u.pathname === '/me/media_publish') { const k = w.made[b.get('creation_id')]; if (!k || k.st !== 'FINISHED') return send({ error: { message: 'no', code: 9007 } }, 400);
      k.st = 'PUBLISHED'; w.publishes++; w.published = k; const id = 'M' + w.publishes; w.posts.unshift({ id, caption: k.caption, permalink: `https://www.instagram.com/p/${id}/`, timestamp: new Date().toISOString() }); return send({ id }); }
    const m = /^\/(C\d+)$/.exec(u.pathname); if (m) return send({ status_code: (w.made[m[1]] || { st: 'ERROR' }).st });
    const p = w.posts.find((y) => '/' + y.id === u.pathname); return p ? send({ permalink: p.permalink }) : send({ error: { message: 'nope' } }, 404); });
  w.site = await serve(async (q, s) => { const body = await read(q); if (q.url === '/api/post/status') w.status.push(JSON.parse(body));
    if (q.url.startsWith('/api/perf/token')) { s.writeHead(404); return s.end('{}'); }
    const r = await worker.fetch(new Request(`http://${q.headers.host}${q.url}`, { method: q.method, headers: q.headers, body: q.method === 'POST' ? body : undefined }), w.env, { waitUntil() {} });
    const h = {}; r.headers.forEach((v, k) => { h[k] = v; }); s.writeHead(r.status, h); s.end(Buffer.from(await r.arrayBuffer())); });
  w.start = (env = {}) => { w.asked = 0; w.status = []; return new Promise((res) => {
    if (!env.DRY) { w.sql.prepare("INSERT INTO ig_publish (reel, ch, state, at, started) VALUES (?1, 'aquarii', 'queued', ?2, ?2) ON CONFLICT(reel) DO UPDATE SET state = 'queued'").run(R, new Date().toISOString()); }
    const e = { PATH: process.env.PATH, REEL: R, CHANNEL: 'aquarii', BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', INSTAGRAM_TOKEN_6: 'T', SITE_BASE: `http://127.0.0.1:${w.site.address().port}`, IG_API_BASE: `http://127.0.0.1:${w.ig.address().port}`, POLL_MS: '10', ASK_MS: '10', DRY_WAIT_MS: '50', WAIT_STEP_MS: '20', ...env };
    mkdirSync(join(ROOT, 'templates/showreels'), { recursive: true }); writeFileSync(join(ROOT, 'templates/showreels/captions.json'), JSON.stringify({ [R]: w.cap }));
    const k = spawn(process.execPath, ['scripts/ig-publish.mjs'], { cwd: ROOT, env: e }); let t = ''; k.stdout.on('data', (z) => (t += z)); k.stderr.on('data', (z) => (t += z)); k.on('close', (code) => res({ code, t })); }); };
  w.end = () => { w.ig.close(); w.site.close(); }; w.set([A, B, C]); return w; }

let w = await world(), o = await w.start();
ok('a post: one carousel, the three pictures in order, once', o.code === 0 && w.publishes === 1 && w.published.media_type === 'CAROUSEL' && w.published.children.split(',').map((c) => w.made[c].bytes).join() === [A, B, C].map(picName).join(), o.t);
ok('the words are on the carousel only, no video, with the AI label', w.published.caption.startsWith('Five reasons') && !w.published.video_url && w.published.is_ai_generated === 'true' && w.published.children.split(',').every((c) => w.made[c].is_carousel_item === 'true' && !w.made[c].caption));
ok('the app has it as posted, with its link', w.status.at(-1).state === 'posted' && /instagram\.com\/p\//.test(w.status.at(-1).permalink || ''));
o = await w.start(); ok('a second job sends nothing', w.publishes === 1 && w.n === 4, o.t); w.end();

w = await world(); o = await w.start({ AUTO: '1', DRY: '1' });
ok('dry run: Instagram takes all pictures, nothing is published', o.code === 0 && /DRY RUN OK/.test(o.t) && /3 pictures/.test(o.t) && w.publishes === 0 && w.n === 4, o.t); w.end();
w = await world(); w.cap.pictures = 4; o = await w.start(); ok('one picture missing in the store: nothing is sent', o.code === 1 && w.n === 0 && /The store has 3 pictures/.test(o.t), o.t); w.end();
w = await world(); w.put('pics/' + picName(B), C); o = await w.start(); ok('another picture under an approved name: nothing is sent', o.code === 1 && w.n === 0 && /Picture 2/.test(o.t), o.t); w.end();
w = await world(); delete w.store['pics/' + picName(C)]; o = await w.start(); ok('a picture gone from the store: nothing is sent', o.code === 1 && w.n === 0 && /Picture 3/.test(o.t), o.t); w.end();
w = await world(); w.refuse = 3; o = await w.start(); ok('Instagram refuses one picture: no half post', o.code === 1 && w.publishes === 0 && /Picture 3/.test(o.t) && w.status.at(-1).state === 'failed', o.t); w.end();
w = await world(); o = await w.start({ TRIAL: 'MANUAL' }); ok('never a trial', o.code === 1 && w.n === 0); w.end();

// ---------- his OK ----------
w = await world(); const sig = () => reviewSig(w.env, R, w.cap), s0 = await sig(), row = { state: 'approved', sig: s0 };
ok('his OK holds while nothing changes, also when the same files are stored again', !!s0 && (w.set([A, B, C]), reviewState(row, await sig()) === 'approved'));
w.set([B, A, C]); ok('another order: a new OK is needed', reviewState(row, await sig()) === 'changed');
w.set([A, B, jpg(9)]); ok('one picture changed: a new OK is needed', reviewState(row, await sig()) === 'changed');
w.set([A, B]); ok('one picture less: a new OK is needed', reviewState(row, await sig()) === 'changed');
w.set([A, B, C]); w.cap = { ...CAP, caption: 'x' }; ok('other words: a new OK is needed', reviewState(row, await sig()) === 'changed');
delete w.store[mediaKey(R)]; ok('no list, nothing to approve', (await sig()) === null); w.end();

// ---------- the studio upload: approved and due ----------
{ w = await world(); const at = new Date(Date.now() + 5.5 * 3600e3 - 60e3).toISOString();
    const base = `http://127.0.0.1:${w.site.address().port}`, l = await fetch(base + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: 'username=u&password=p' }), cookie = l.headers.getSetCookie().map((c) => c.split(';')[0]).join('; ');
    const yes = () => fetch(base + '/api/review', { method: 'POST', headers: { Cookie: cookie, 'X-Requested-With': 'reel', 'Content-Type': 'application/json' }, body: JSON.stringify({ key: R, act: 'approve', day: at.slice(0, 10), time: at.slice(11, 16) }) });
    const r = await yes(); ok('the app takes his OK for a picture post', r.ok, r.status + ' ' + (await r.clone().text()));
    w.onMade = async (p) => { if (p.media_type === 'CAROUSEL') w.set([A, C, B]); }; o = await w.start({ AUTO: '1' });
    ok('a picture swapped while it gets ready: nothing is published', w.publishes === 0, o.t); w.onMade = null;
    o = await w.start({ AUTO: '1' }); ok('and not on the next try without a new OK', w.publishes === 0, o.t);
    await yes(); o = await w.start({ AUTO: '1' }); ok('after his new OK it goes up once', w.publishes === 1 && o.code === 0, o.t); w.end(); }
console.log(bad ? `PICTURES TEST: FAIL (${bad})` : 'PICTURES TEST: PASS'); process.exit(bad ? 1 : 0);
