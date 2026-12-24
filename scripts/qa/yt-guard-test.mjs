// One reel never goes on a YouTube channel twice (client, 24 Dec 2026). Runs the real uploader (scripts/yt-publish.mjs) against the real app code
// (src/worker.js on an in-memory database) and a made-up YouTube on this machine: nothing leaves it, nothing is posted.
import { createServer } from 'node:http';
import { spawn } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { onChannel, reelTag, mp4Seconds, isoSeconds, alike } from '../yt-guard.mjs';
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('YT GUARD TEST: skipped (no node:sqlite)'); process.exit(0); }
const worker = (await import('../../src/worker.js')).default, fails = [];
const ok = (m, c, more = '') => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || !more ? '' : '\n' + more)); if (!c) fails.push(m); };

const box = (name, body) => { const h = Buffer.alloc(8); h.writeUInt32BE(8 + body.length); h.write(name, 4); return Buffer.concat([h, body]); };
const mp4 = (seconds, salt) => { const m = Buffer.alloc(100); m.writeUInt32BE(1000, 12); m.writeUInt32BE(seconds * 1000, 16); return Buffer.concat([box('moov', box('mvhd', m)), Buffer.from(salt.repeat(400))]); };
ok('length read from the MP4 and from YouTube', mp4Seconds(mp4(21, 'a')) === 21 && isoSeconds('PT1M2S') === 62);
const T = 'Why your numbers wiggle on a timer, and the one-line CSS fix #Shorts', V = { id: 'x', title: 'Something else', tags: [], bytes: 5, seconds: 9 }, O = { reel: 'showreel-a', titles: [T], bytes: 100, seconds: 21 };
ok('found by our mark, title, file; another reel is not', onChannel(O, [{ ...V, tags: [reelTag('showreel-a')] }]).sure && onChannel(O, [{ ...V, title: T }]).sure && onChannel(O, [{ ...V, bytes: 100 }]).sure && !onChannel(O, [V]) && !onChannel(O, [{ ...V, seconds: 21 }]));
ok('a reworded title of the same length: refused, a person looks', (onChannel(O, [{ ...V, seconds: 21, title: 'Numbers wiggle on your timer? One-line CSS fix' }]) || {}).sure === false && alike(T, 'Why your animation stutters, and the one-line CSS fix') < 0.5);
ok('a [test] upload never counts; a video a person cleared does not either', !onChannel(O, [{ ...V, title: '[test] ' + T, bytes: 100 }]) && !onChannel({ ...O, not: ['x'] }, [{ ...V, title: T }]));
const all = JSON.parse(readFileSync(new URL('../../templates/studio/shorts.json', import.meta.url), 'utf8')).reels, caps = JSON.parse(readFileSync(new URL('../../templates/showreels/captions.json', import.meta.url), 'utf8')), names = Object.keys(all).filter((r) => caps[r]);
const clash = names.flatMap((a) => names.filter((b) => b < a && caps[a].channel === caps[b].channel && onChannel({ reel: a, titles: [all[a].title], seconds: 20 }, [{ id: 'y', title: all[b].title, seconds: 20 }])).map((b) => a + ' = ' + b));
ok('no two reels with Shorts words look like the same one', !clash.length, clash.join('\n'));

// the fake YouTube
let yt, fault = '';
const reset = (list = []) => { yt = { list: [...list], started: 0, sessions: {} }; fault = ''; };
const body = async (q) => { const c = []; for await (const x of q) c.push(x); return Buffer.concat(c); };
const say = (r, st, j, h = {}) => { r.writeHead(st, { 'Content-Type': 'application/json', ...h }); r.end(j === null ? '' : JSON.stringify(j)); };
const finish = (s) => { const id = ('v' + (yt.list.length + 1)).padEnd(11, '0'); yt.list.unshift({ id, ...s.meta.snippet, privacy: s.meta.status.privacyStatus, bytes: s.len, seconds: 21 }); s.done = id; };
const tube = createServer(async (q, r) => { const u = new URL(q.url, 'http://x'), b = await body(q), p = u.pathname;
  if (p === '/youtube/v3/channels') return say(r, 200, { items: [{ contentDetails: { relatedPlaylists: { uploads: 'UU1' } } }] });
  if (p === '/youtube/v3/playlistItems' && q.method === 'GET') { if (u.searchParams.get('videoId')) return say(r, 200, { items: [] });
    if (fault === 'list') return say(r, 500, {}); if (!yt.list.length) return say(r, 404, {});
    const at = Number(u.searchParams.get('pageToken') || 0); return say(r, 200, { items: yt.list.slice(at, at + 50).map((v) => ({ contentDetails: { videoId: v.id } })), ...(yt.list.length > at + 50 ? { nextPageToken: String(at + 50) } : {}) }); }
  if (p === '/youtube/v3/videos') return say(r, 200, { items: yt.list.filter((v) => u.searchParams.get('id').split(',').includes(v.id)).map((v) => ({ id: v.id, snippet: { title: v.title, tags: v.tags }, status: { privacyStatus: v.privacy, uploadStatus: 'processed' }, contentDetails: { duration: `PT${v.seconds || 0}S` }, fileDetails: { fileSize: String(v.bytes || 0) }, processingDetails: { processingStatus: 'succeeded' } })) });
  if (p === '/upload/youtube/v3/videos') { yt.started++; if (fault === 'refuse') return say(r, 400, { error: { message: 'bad title' } }); const id = String(yt.started); yt.sessions[id] = { meta: JSON.parse(b), len: Number(q.headers['x-upload-content-length']) }; return say(r, 200, {}, { Location: `http://127.0.0.1:${tube.address().port}/s/${id}` }); }
  if (p.startsWith('/s/')) { const s = yt.sessions[p.slice(3)];
    if (/^bytes \*/.test(q.headers['content-range'] || '')) return fault === 'mute' ? q.socket.destroy() : s.done ? say(r, 200, { id: s.done }) : say(r, 308, null);
    await new Promise((x) => setTimeout(x, 150)); if (fault === 'drop') { fault = ''; return q.socket.destroy(); }   // nothing arrived
    finish(s); if (fault === 'lost' || fault === 'mute') { if (fault === 'lost') fault = ''; return q.socket.destroy(); }   // it arrived, the answer did not
    return say(r, 200, { id: s.done }); }
  return say(r, 200, { items: [] }); });
// the app: the real worker; reviews, access and the store are stood in for
const sql = new DatabaseSync(':memory:');
const stmt = (q) => { const st = { a: [], bind(...a) { st.a = a.map((x) => (x === undefined ? null : x)); return st; }, run: async () => ({ meta: { changes: sql.prepare(q).run(...st.a).changes } }), first: async () => sql.prepare(q).get(...st.a) || null, all: async () => ({ results: sql.prepare(q).all(...st.a) }) }; return st; };
const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { const o = []; for (const y of l) o.push(await y.run()); return o; } };
const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', VAPID_PUBLIC_KEY: 'x', VAPID_PRIVATE_KEY: 'x', DB, ASSETS: { fetch: async () => new Response(JSON.stringify(caps)) } };
let file = {}, appFault = '', alerts = [];
const app = createServer(async (q, r) => { const u = new URL(q.url, 'http://x'), b = await body(q), p = u.pathname;
  if (appFault === 'claim' && p === '/api/shorts/claim' && !/"alert"/.test(b)) return say(r, 503, {});
  if (p.startsWith('/api/review/')) return say(r, 200, { state: 'approved', valid: true, day: 'today', time: 'now' });
  if (p === '/api/yt/access') return say(r, 200, { access_token: 't', channel: 'Test', channel_id: 'UCtest' });
  if (p.startsWith('/reels/')) { const n = p.slice(7).replace('.mp4', ''); if (!/mp4$/.test(p)) return say(r, 404, {}); r.writeHead(200); return r.end(file[n] || mp4(21, n)); }
  if (/"op":"alert"/.test(b)) alerts.push(JSON.parse(b).why);
  const a = await worker.fetch(new Request('http://127.0.0.1' + q.url, { method: q.method, headers: q.headers, ...(b.length ? { body: b } : {}), redirect: 'manual' }), env, { waitUntil() {} });
  r.writeHead(a.status, { ...Object.fromEntries(a.headers), 'set-cookie': a.headers.getSetCookie() }); r.end(Buffer.from(await a.arrayBuffer())); });
await new Promise((x) => tube.listen(0, '127.0.0.1', x)); await new Promise((x) => app.listen(0, '127.0.0.1', x));
const run = (REEL, more = {}) => new Promise((done) => { const c = spawn(process.execPath, ['scripts/yt-publish.mjs'], { env: { PATH: process.env.PATH, MODE: 'post', REEL, BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', SITE_BASE: `http://127.0.0.1:${app.address().port}`, YT_API: `http://127.0.0.1:${tube.address().port}`, WAIT_SCALE: '0.004', ...more } });
  let o = ''; c.stdout.on('data', (d) => { o += d; }); c.stderr.on('data', (d) => { o += d; }); c.on('close', (code) => done({ code, o })); });
const fresh = (list) => { reset(list); alerts = []; appFault = ''; file = {}; for (const t of ['yt_once', 'shorts_post']) try { sql.exec('DELETE FROM ' + t); } catch { /* not made yet */ } };
const A = 'showreel-19-numbers', B = 'showreel-18-overscroll', n = () => yt.list.filter((v) => /wiggle|numbers/i.test(v.title)).length; let r, r2;

fresh(); r = await run(A, { DRY: '1' }); ok('a dry run uploads nothing and leaves no lock', r.code === 0 && !yt.started && !sql.prepare('SELECT count(*) c FROM yt_once').get().c, r.o);
r = await run(A); ok('a new reel goes up once, with the studio\u2019s mark', r.code === 0 && yt.list.length === 1 && yt.list[0].tags[0] === reelTag(A) && !alerts.length, r.o);
r = await run(A); ok('the same reel again: nothing goes up', r.code === 0 && yt.started === 1, r.o);
r = await run(A, { KEY: 'trial:2026-12-28-r' }); ok('the same reel as a trial or repost row: nothing goes up', r.code === 0 && yt.started === 1, r.o);
yt.list[0].title = 'A completely new name'; sql.exec('DELETE FROM yt_once; DELETE FROM shorts_post'); r = await run(A); ok('title changed on YouTube and our record lost: still found, nothing goes up', r.code === 0 && yt.started === 1 && /mark/.test(r.o), r.o);
yt.list = []; sql.exec('DELETE FROM shorts_post'); r = await run(A); ok('on our record but not visible on the channel: nothing goes up', r.code === 0 && yt.started === 1, r.o);

fresh(); [r, r2] = await Promise.all([run(A), run(A, { KEY: 'trial:2026-12-28-r' })]); ok('two uploads of one reel at the same second: one goes up, no false alarm', yt.started === 1 && yt.list.length === 1 && !alerts.length && r.code + r2.code === 0, r.o + r2.o);
fresh(); [r, r2] = await Promise.all([run(A), run(B)]); ok('two different reels at the same second: both go up', yt.list.length === 2 && r.code + r2.code === 0, r.o + r2.o);

fresh(); fault = 'lost'; r = await run(A); ok('the video arrives but YouTube\u2019s answer is lost: found, one copy', r.code === 0 && yt.started === 1 && yt.list.length === 1, r.o);
r = await run(A); ok('... and the retry adds none', yt.started === 1, r.o);
fresh(); fault = 'drop'; r = await run(A); ok('the connection drops before the video arrives: the same upload goes on, one copy', r.code === 0 && yt.started === 1 && yt.list.length === 1, r.o);
fresh(); fault = 'mute'; r = await run(A); ok('YouTube stays silent after the video arrived: found on the channel, one copy', r.code === 0 && yt.started === 1 && n() === 1, r.o);
fresh(); fault = 'refuse'; r = await run(A, { LAST: '0' }); ok('YouTube refuses the upload: failed for certain, no alert before the last try', r.code === 1 && !alerts.length && !yt.list.length, r.o);
fault = ''; r = await run(A); ok('... so the next try may upload', r.code === 0 && yt.list.length === 1, r.o);

fresh(); r = await run(A, { DRY: '1' }); sql.prepare('INSERT INTO yt_once (channel, reel, state, run, at) VALUES (?, ?, ?, ?, ?)').run('UCtest', A, 'uploading', 'dead', new Date().toISOString());
r = await run(A); ok('an upload that died halfway: nothing goes up, one alert', r.code === 1 && !yt.started && alerts.length === 1, r.o);
fresh(); sql.exec('DELETE FROM notif_log'); fault = 'list'; r = await run(A); ok('the channel cannot be read: nothing goes up, one alert', r.code === 1 && !yt.started && alerts.length === 1, r.o);
r2 = await run(A); ok('... and a second failure that day is not a second alert', /"sent"/.test(r.o) && /already-sent/.test(r2.o), r.o + r2.o);
fresh(); appFault = 'claim'; r = await run(A); ok('the app\u2019s record cannot be read: nothing goes up, one alert', r.code === 1 && !yt.started && alerts.length === 1, r.o);

const old = { id: 'handupload0', title: 'Posted by hand under another name', tags: [], privacy: 'public', seconds: 21, bytes: mp4(21, A).length }, many = Array.from({ length: 70 }, (_, i) => ({ id: String(i).padStart(11, 'z'), title: 'Other video ' + i, tags: [], privacy: 'public', seconds: 5, bytes: 1 }));
fresh([...many, old]); r = await run(A); ok('uploaded by hand under another title, 70 videos ago: found by its file', r.code === 0 && !yt.started && /same video file/.test(r.o), r.o);
fresh([...many]); r = await run(A); ok('70 other videos: the reel goes up', r.code === 0 && yt.started === 1, r.o);
fresh(); file = { [A]: mp4(21, 'same'), [B]: mp4(21, 'same') }; await run(A); yt.list = []; r = await run(B); ok('one video file under two reel names: the second does not go up, one alert', r.code === 2 && yt.started === 1 && alerts.length === 1, r.o);
const wf = (f) => readFileSync(new URL(`../../.github/workflows/${f}.yml`, import.meta.url), 'utf8');
ok('the workflows say which try is the last', ['ig-publish', 'yt-backlog'].every((f) => /LAST=\$\(\[ \$\w = 3 \]/.test(wf(f))));
console.log(fails.length ? `YT GUARD TEST: ${fails.length} FAILED` : 'YT GUARD TEST: PASS'); process.exit(fails.length ? 1 : 0);
