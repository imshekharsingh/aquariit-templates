// YouTube Shorts uploader for every channel (client, 23 Dec 2026 20:36 IST: "each reel starting today uploads on their Instagram as well as Shorts
// channel"; web main + web trials share one Shorts channel). The access token comes from the app (POST /api/yt/access?ch=<ch>; the refresh token never
// leaves the app's database) and is never printed.
//   MODE=test  REEL=<a reel of that channel>  uploads it UNLISTED, then reads back its status: if Google forced it to private (the lock on uploads from
//              unaudited API projects), prints YT LOCKED, else YT OPEN. The test video stays unlisted (delete it in YouTube Studio if you like).
//   MODE=post  REEL=<reel>                    a public Short, released ONLY by his approval in the app (GET /api/review/<key>, valid) or by an "ok" line
//              in templates/studio/shorts.json (catch-ups he asked for by name), and only when design/auto-post.json youtube.channels.<ch>.on. Never twice
//              (scripts/yt-guard.mjs): it reads every video on the channel (the studio's mark, title, file size, length) and takes the reel's one row in the app
//              (POST /api/shorts/claim) before the upload. If either cannot be read, nothing goes up and he gets one alert. Then it marks the key (/api/shorts).
//   MODE=dress REEL=<reel> [VIDEO=<id>]      no upload: puts the reel's cover on a Short already up (VIDEO, else the link the app keeps) and adds it to the
//              channel's playlist (design/auto-post.json youtube.channels.<ch>.playlist). A post does the same by itself after the upload.
//   MODE=retitle REEL=<reel> VIDEO=<id>      no upload: gives a Short already up the title written in templates/studio/shorts.json and changes nothing else.
//              Prints the old title first. Only with the client's yes: it changes what is public.
//   MODE=check REEL=<web|tech|c3|story|toggle|aquarii>     no upload, no change: names the connected channel, its newest 50 uploads with their views, whether its playlist exists and the permissions given. For a new channel
//              that has no reel yet.
//   KEY (optional): the app key (reel name, or trial:YYYY-MM-DD); default = templates/studio/shorts.json reels.<reel>.key, else the reel name.
//   CHAIN=1 (the Instagram post job, right after an approved reel went up): a channel whose Shorts switch is off is a quiet skip, not a failure.
//   LAST=0: another try follows, so a failure sends no alert yet. RUN: names this run on the upload lock.
//   DRY=1: everything up to the upload (sign-in, access, words, the double check), then stops.
//   env: BASIC_AUTH_USER / BASIC_AUTH_PASS, SITE_BASE (default https://templates.aquariit.com), YT_API (default https://www.googleapis.com)
import { readFileSync, existsSync } from 'node:fs';
import { loadCfg, loadCaps } from './auto-post-gate.mjs';
import { createHash } from 'node:crypto';
import { ytWords } from './yt-words.mjs';
import { onChannel, reelTag, mp4Seconds, isoSeconds } from './yt-guard.mjs';
import { isPics } from '../src/upload-core.js';
const MODE = String(process.env.MODE || '').trim(), REEL = String(process.env.REEL || '').trim(), DRY = process.env.DRY === '1', CHAIN = process.env.CHAIN === '1', VIDEO = String(process.env.VIDEO || '').trim();
const SITE = (process.env.SITE_BASE || 'https://templates.aquariit.com').replace(/\/$/, ''), API = (process.env.YT_API || 'https://www.googleapis.com').replace(/\/$/, '');
const RUN = `${String(process.env.RUN || '').trim() || 'hand'}-${process.pid}-${Date.now()}`, LAST = process.env.LAST !== '0', wait = (ms) => new Promise((r) => setTimeout(r, ms * Number(process.env.WAIT_SCALE || 1)));
const die = (m) => { console.error('✗ ' + m); process.exit(1); };
const CHECK = MODE === 'check';
if (!['test', 'post', 'dress', 'retitle', 'check'].includes(MODE)) die('MODE is test, post, dress, retitle or check.');
if (VIDEO && !/^[\w-]{11}$/.test(VIDEO)) die('VIDEO is an 11-letter YouTube id.');
if (!CHECK && !/^showreel-[a-z0-9-]{1,60}$/.test(REEL)) die('REEL is a showreel name. Nothing was uploaded.');
const cfg = loadCfg(), yt = cfg.youtube || {}, caps = loadCaps(), m = CHECK ? { channel: REEL } : caps[REEL];
const SH = existsSync(new URL('../templates/studio/shorts.json', import.meta.url)) ? JSON.parse(readFileSync(new URL('../templates/studio/shorts.json', import.meta.url), 'utf8')).reels || {} : {};
const words = SH[REEL] || {}, KEY = String(process.env.KEY || '').trim() || words.key || REEL;
if (!m) die(`${REEL} is not in captions.json. Nothing was uploaded.`);
const CH = m.channel, ycfg = (yt.channels || {})[CH];
if (!ycfg) die(`Channel "${CH}" has no Shorts channel in design/auto-post.json (youtube.channels). Nothing was uploaded.`);
if (!CHECK && !/^(showreel-[a-z0-9-]{1,60}|trial:\d{4}-\d{2}-\d{2}(?:-r)?)$/.test(KEY)) die(`KEY "${KEY}" is not an app key. Nothing was uploaded.`);
if (/^trial:/.test(KEY) && CH !== 'web') die('Trial keys are web only. Nothing was uploaded.');
if (isPics(REEL)) { if (MODE === 'post' && CHAIN) { console.log(`SKIP: ${KEY} is a picture post, so it has no Short.`); process.exit(0); } die('This is a picture post, so it has no Short. Nothing was uploaded.'); }
if (MODE === 'post' && !ycfg.on && CHAIN) { console.log(`SKIP: Shorts for ${CH} are not switched on yet. ${KEY} needs a catch-up once they are.`); process.exit(0); }
if (MODE === 'post' && !ycfg.on) die(`Shorts uploads for ${CH} are switched off in design/auto-post.json (youtube.channels.${CH}.on). Nothing was uploaded.`);
if (MODE === 'post' && m.hidden && !/^trial:/.test(KEY)) die('This reel is not released (hidden). Nothing was uploaded.');

// words: scripts/yt-words.mjs (templates/studio/shorts.json first, else the caption)
const base = ytWords(m, words), title = (MODE === 'test' ? '[test] ' : '') + base.title, description = base.description;
if (!CHECK && !base.title) die('No caption, so no title. Nothing was uploaded.');

const U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
if (!U || !P) die('BASIC_AUTH_USER / BASIC_AUTH_PASS are missing.');
const l = await fetch(SITE + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: U, password: P }) });
const cookie = (l.headers.getSetCookie ? l.headers.getSetCookie() : []).map((c) => c.split(';')[0]).join('; ');
if (l.status !== 303 || !cookie) die(`The site refused the sign-in (HTTP ${l.status}).`);
const site = (path, init = {}) => fetch(SITE + path, { ...init, headers: { Cookie: cookie, 'X-Requested-With': 'reel', ...(init.headers || {}) } });

// a post that does not go up: said in the log and, on the last try, to him once (one alert per reel and day). code 2 = another try cannot help
let CHAN = null;
const halt = async (m, code = 1) => { console.error('\u2717 ' + m);
  if (MODE === 'post' && !DRY && (LAST || code === 2)) { const r = await site('/api/shorts/claim', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ op: 'alert', channel: CHAN || 'UCunknown', reel: REEL, why: m }) }).then((x) => x.json(), () => null); console.log('ALERT: ' + JSON.stringify((r && (r.push || r.error)) || 'the app did not take it')); }
  process.exit(code); };

// a read we decide on: a real 200 answer, asked up to 5 times; a fault is never read as "not approved" or "not uploaded yet"
const read = async (path, init) => { let why = ''; for (let i = 0; i < 5; i++) { if (i) await wait(6e3);
  try { const r = await site(path, init); if (r.ok) return await r.json(); why = 'HTTP ' + r.status; if (r.status === 409) { const j = await r.json().catch(() => ({})); await halt(j.message || why); } } catch (e) { why = String(e.message || e); } }
  await halt(`The app did not answer ${path.split('?')[0]} (${why}). Nothing was uploaded.`); };

// release: his approval in the app, or a catch-up he asked for by name (shorts.json ok)
if (MODE === 'post') {
  const rv = await read('/api/review/' + encodeURIComponent(KEY));
  const approved = rv.state === 'approved' && rv.valid === true;
  if (!approved && !words.ok) await halt(`No approval in the app for ${KEY} (state ${rv.state || '?'}${rv.why ? ', ' + rv.why : ''}) and no catch-up line in templates/studio/shorts.json. Nothing was uploaded.`);
  console.log(`Released by: ${approved ? `${rv.pass ? 'the studio, without his OK (design/no-ok.json)' : 'his approval in the app'} (${rv.day} ${rv.time})` : words.ok}`);
  const sh = await read('/api/shorts');
  const done = sh.posted && sh.posted[KEY];
  if (done) { console.log(`YT ALREADY: the app marks ${KEY} uploaded${done.url ? ' (' + done.url + ')' : ''}; nothing uploaded.`); process.exit(0); }
}

const acc = await read('/api/yt/access?ch=' + CH, { method: 'POST' });
if (!acc.access_token) await halt(acc.message || `The app gave no YouTube access for ${CH} (is that channel connected?).`);
const auth = { Authorization: 'Bearer ' + acc.access_token };
CHAN = acc.channel_id; console.log(`Channel: ${acc.channel} (${CHAN}) for ${CH}`);
const api = async (path, init = {}) => { const r = await fetch(API + path, { ...init, headers: { ...auth, Accept: 'application/json', ...(init.headers || {}) } }).catch(() => null); if (!r) return { ok: false, status: 0, j: {} }; const j = await r.json().catch(() => ({})); return { ok: r.ok && !j.error, status: r.status, j }; };

const mark = async (url) => { let st = 0; for (let i = 0; i < 5; i++) { if (i) await wait(6e3);
  try { const r = await site('/api/shorts', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ key: KEY, url }) }); st = r.status; if (r.ok) { console.log(`Marked ${KEY} uploaded in the app.`); return; } } catch { /* again */ } }
  console.log(`Could not mark ${KEY} in the app (HTTP ${st || '?'}): mark it by hand.`); };

// cover + playlist. Neither ever fails the upload: a problem is one printed line, starting COVER: or PLAYLIST:
const dress = async (id) => {
  try { // thumbnails.set takes Shorts since 3 Nov 2026, only once the video is processed; the cover is the reel's approved Instagram cover
    let done = false; for (let i = 0; i < 12 && !done; i++) { if (i) await wait(10e3); const r = await api(`/youtube/v3/videos?part=processingDetails&id=${id}`); done = !!(r.ok && r.j.items && r.j.items[0] && (r.j.items[0].processingDetails || {}).processingStatus === 'succeeded'); }
    const c = await fetch(`${SITE}/reels/${REEL}-cover.jpg`, { headers: { Cookie: cookie } });
    if (!c.ok) console.log(`COVER: no cover in the store (HTTP ${c.status}); YouTube keeps its own frame.`);
    else if (!done) console.log('COVER: not set, YouTube was still processing the video.');
    else { const r = await fetch(`${API}/upload/youtube/v3/thumbnails/set?videoId=${id}&uploadType=media`, { method: 'POST', headers: { ...auth, 'Content-Type': 'image/jpeg' }, body: new Uint8Array(await c.arrayBuffer()) }), j = await r.json().catch(() => ({}));
      console.log(r.ok ? `COVER: set (${((j.items || [])[0] && Object.entries(j.items[0]).map(([k, v]) => `${k} ${v.width || '?'}x${v.height || '?'}`).join(', ')) || 'ok'}).` : `COVER: YouTube refused it (HTTP ${r.status}): ${String((j.error && j.error.message) || '').replace(/<[^>]*>/g, '').slice(0, 200)}`); }
  } catch (e) { console.log('COVER: ' + String(e.message || e).slice(0, 160)); }
  if (!ycfg.playlist) return;
  try { const want = ycfg.playlist.trim().toLowerCase(), pls = await api('/youtube/v3/playlists?part=snippet,status&mine=true&maxResults=50');
    const hit = pls.ok ? (pls.j.items || []).find((x) => x.snippet.title.trim().toLowerCase() === want) : null;
    if (!pls.ok) { console.log(`PLAYLIST: could not read the playlists (HTTP ${pls.status}).`); return; }
    if (!hit) { console.log(`PLAYLIST: none called "${ycfg.playlist}" on the channel (there: ${(pls.j.items || []).filter((x) => x.status && x.status.privacyStatus === 'public').map((x) => '"' + x.snippet.title + '"').join(', ') || 'none'}).`); return; }
    const there = await api(`/youtube/v3/playlistItems?part=id&playlistId=${hit.id}&videoId=${id}`);
    if (there.ok && (there.j.items || []).length) { console.log(`PLAYLIST: already in "${hit.snippet.title}".`); return; }
    const put = () => api('/youtube/v3/playlistItems?part=snippet', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ snippet: { playlistId: hit.id, resourceId: { kind: 'youtube#video', videoId: id } } }) });
    // two Shorts on one channel can reach the playlist at the same moment; YouTube then answers 409 (or 5xx) to one of them, so it tries again
    let add = await put(); for (let i = 0; i < 4 && !add.ok && (add.status === 409 || add.status >= 500); i++) { await wait(4e3 + Math.random() * 6e3); add = await put(); }
    console.log(add.ok ? `PLAYLIST: added to "${hit.snippet.title}".` : add.status === 403 ? 'PLAYLIST: not allowed yet; the channel must be connected again (the first connect did not ask for playlists).' : `PLAYLIST: YouTube refused it (HTTP ${add.status}).`);
  } catch (e) { console.log('PLAYLIST: ' + String(e.message || e).slice(0, 160)); }
};
if (CHECK) {
  const c = await api('/youtube/v3/channels?part=contentDetails&mine=true'), u = c.ok && c.j.items && c.j.items[0] ? c.j.items[0].contentDetails.relatedPlaylists.uploads : null;
  if (!u) await halt(`Could not read the channel (HTTP ${c.status}).`);
  const l5 = await api(`/youtube/v3/playlistItems?part=snippet,status&maxResults=50&playlistId=${u}`), up5 = (l5.ok && l5.j.items) || [];
  const st5 = up5.length ? await api(`/youtube/v3/videos?part=statistics&id=${up5.map((x) => x.snippet.resourceId.videoId).join(',')}`) : null, by = Object.fromEntries(((st5 && st5.ok && st5.j.items) || []).map((x) => [x.id, x.statistics || {}]));
  if (!up5.length) console.log(`On the channel: ${l5.ok || l5.status === 404 ? 'nothing yet' : `could not read (HTTP ${l5.status})`}`);
  // run logs are public: a private or unlisted video, or a playlist that isn't public, is counted and never named (29 Dec 2026)
  const open = (x) => !!x.status && x.status.privacyStatus === 'public', shut = up5.filter((x) => !open(x)).length;
  for (const x of up5.filter(open)) { const id = x.snippet.resourceId.videoId, v = by[id] || {}; console.log(`On the channel: ${x.snippet.publishedAt.slice(0, 16)} ${id} views ${v.viewCount ?? '?'} likes ${v.likeCount ?? '?'} comments ${v.commentCount ?? '?'} "${x.snippet.title}" (${(x.status && x.status.privacyStatus) || '?'})`); }
  const pls = await api('/youtube/v3/playlists?part=snippet,status&mine=true&maxResults=50');
  if (shut) console.log(`On the channel: ${shut} more, not public`);
  const lists = (pls.ok && pls.j.items) || [];
  console.log(`PLAYLIST: ${pls.ok ? lists.filter(open).map((x) => `"${x.snippet.title}" (${(x.status && x.status.privacyStatus) || '?'})`).join(', ') || 'none public' : `could not read the playlists (HTTP ${pls.status})`}${lists.some((x) => !open(x)) ? `, ${lists.filter((x) => !open(x)).length} more not public` : ''}. Set for uploads: ${ycfg.playlist ? `"${ycfg.playlist}"` : 'none'}.`);
  const ti = await fetch('https://oauth2.googleapis.com/tokeninfo', { method: 'POST', body: new URLSearchParams({ access_token: acc.access_token }) }).then((x) => x.json(), () => null);   // names only; the key is never printed
  console.log(`PERMISSIONS: ${ti && ti.scope ? ti.scope.split(' ').map((x) => x.split('/').pop()).join(', ') : 'could not read'}`);
  process.exit(0);
}
if (MODE === 'retitle') {
  if (!VIDEO || !words.title) await halt('retitle needs VIDEO and a title for the reel in templates/studio/shorts.json. Nothing was changed.');
  const get = async () => { const g = await api(`/youtube/v3/videos?part=snippet&id=${VIDEO}`); return g.ok && g.j.items && g.j.items[0] ? g.j.items[0].snippet : null; }, was = await get();
  if (!was || was.channelId !== acc.channel_id) await halt(`${VIDEO} is not on ${acc.channel}. Nothing was changed.`);
  console.log(`OLD TITLE: ${was.title}`); console.log(`NEW TITLE: ${title}`);
  if (DRY || was.title === title) { console.log(DRY ? 'DRY: stopped before any change.' : 'Already has that title.'); process.exit(0); }
  // videos.update clears every writable snippet field that is left out, so all of them go back as they were
  const snippet = { title, categoryId: was.categoryId }; for (const k of ['description', 'tags', 'defaultLanguage', 'defaultAudioLanguage']) if (was[k] !== undefined) snippet[k] = was[k];
  const up = await api('/youtube/v3/videos?part=snippet', { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ id: VIDEO, snippet }) });
  if (!up.ok) await halt(`YouTube refused the new title (HTTP ${up.status}): ${String((up.j.error && up.j.error.message) || '').replace(/<[^>]*>/g, '').slice(0, 200)}`);
  const now = await get(), same = now && ['description', 'categoryId', 'tags', 'defaultLanguage', 'defaultAudioLanguage'].every((k) => JSON.stringify(now[k]) === JSON.stringify(was[k]));
  console.log(`RETITLED: ${now ? now.title : 'could not read it back'} | everything else ${same ? 'unchanged' : 'NOT the same, look at it'}`); process.exit(now && now.title === title && same ? 0 : 1);
}
if (MODE === 'dress') {
  const sh = await read('/api/shorts'), rec = sh.posted && sh.posted[KEY], id = VIDEO || (/(?:shorts\/|v=|youtu\.be\/)([\w-]{11})/.exec((rec && rec.url) || '') || [])[1];
  if (!id) await halt(`No Short on record for ${KEY}; give VIDEO.`);
  const own = await api(`/youtube/v3/videos?part=snippet&id=${id}`), v0 = own.ok && own.j.items && own.j.items[0];
  if (!v0 || v0.snippet.channelId !== acc.channel_id) await halt(`${id} is not on ${acc.channel}. Nothing was changed.`);
  console.log(`Title: ${v0.snippet.title}`);
  if (DRY) { console.log('DRY: stopped before any change.'); process.exit(0); }
  await dress(id); process.exit(0);
}

// the video, from the app's store
const v = await site(`/reels/${REEL}.mp4`).catch(() => ({ ok: false, status: 'no answer' }));
if (!v.ok) await halt(`The video is not in the store (HTTP ${v.status}). Nothing was uploaded.`);
const bytes = new Uint8Array(await v.arrayBuffer()), sha = createHash('sha256').update(bytes).digest('hex');
console.log(`Video: ${(bytes.length / 1e6).toFixed(1)} MB, ${mp4Seconds(bytes).toFixed(1)} s`);

// never twice, 1: every video on the channel (null = could not be read, so nothing goes up)
const channelVideos = async () => {
  const c = await api('/youtube/v3/channels?part=contentDetails&mine=true'), up = c.ok && c.j.items && c.j.items[0] ? c.j.items[0].contentDetails.relatedPlaylists.uploads : null, out = [];
  if (!up) return null;
  for (let page = '', n = 0; n < 200; n++) {
    const p = await api(`/youtube/v3/playlistItems?part=contentDetails&maxResults=50&playlistId=${up}${page ? '&pageToken=' + page : ''}`);
    if (!p.ok) return p.status === 404 && !page ? [] : null;   // a channel with no upload yet answers 404: that is an empty channel, not a fault
    const ids = (p.j.items || []).map((x) => x.contentDetails.videoId);
    if (ids.length) { const get = (part) => api(`/youtube/v3/videos?part=${part}&maxResults=50&id=${ids.join(',')}`);
      let d = await get('snippet,status,contentDetails,fileDetails'); if (!d.ok) d = await get('snippet,status,contentDetails'); if (!d.ok) return null;   // file sizes are extra; the rest is a must
      for (const x of d.j.items || []) out.push({ id: x.id, title: x.snippet.title, tags: x.snippet.tags || [], privacy: (x.status || {}).privacyStatus || '?', bytes: Number((x.fileDetails || {}).fileSize) || 0, seconds: Number((x.fileDetails || {}).durationMs) / 1e3 || isoSeconds((x.contentDetails || {}).duration) }); }
    page = p.j.nextPageToken; if (!page) return out; }
  return null; };   // more than 10,000 videos: not read to the end, so not known
const claim = async (op, more = {}) => { let why = ''; for (let i = 0; i < 5; i++) { if (i) await wait(6e3);
  try { const r = await site('/api/shorts/claim', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ op, channel: CHAN, reel: REEL, run: RUN, sha, ...more }) }); if (r.ok) return await r.json(); why = 'HTTP ' + r.status; } catch (e) { why = String(e.message || e); } }
  return { error: why }; };
const ours = { reel: REEL, bytes: bytes.length, seconds: mp4Seconds(bytes), titles: [title, ytWords(m).title, ...(words.titles || [])], not: words.notSame || [] };
const shortUrl = (id) => `https://youtube.com/shorts/${id}`;
// already there: write it down, so the app and the next run know; nothing is uploaded
const already = async (hit) => { console.log(`YT ALREADY: "${hit.title}" is already on the channel (${shortUrl(hit.id)}, ${hit.privacy}): ${hit.why}. Nothing uploaded.`);
  if (hit.sure && !DRY) { await claim('up', { url: shortUrl(hit.id) }); if (hit.privacy === 'public') await mark(shortUrl(hit.id)); }
  if (!hit.sure) await halt(`It looks like "${hit.title}", which is already on the channel. Nothing was uploaded.`, 2);
  if (hit.privacy !== 'public') await halt(`It is already on the channel but not public (${hit.privacy}). Nothing was uploaded.`, 2);
  process.exit(0); };
if (MODE === 'post') {
  const list = await channelVideos();
  if (!list) await halt('Could not read the channel to make sure this is not a double. Nothing was uploaded.');
  console.log(`On the channel: ${list.length} videos read${list.length && list[0].privacy === 'public' ? ', newest "' + list[0].title + '"' : ''}`);
  const hit = onChannel(ours, list); if (hit) await already(hit);
}

console.log(`Title: ${title}\nDescription (${description.length} chars): ${description.split('\n')[0]} ...`);
// never twice, 2: the reel's one row in the app. Taken = another run is uploading it, or has
const held = async (c) => { const r = c.row || {};
  if (r.state === 'up') { console.log(`YT ALREADY: on record as uploaded${r.url ? ' (' + r.url + ')' : ''}${r.reel && r.reel !== REEL ? ', the same video file as ' + r.reel : ''}; nothing uploaded.`);
    if (r.reel && r.reel !== REEL) await halt(`This is the same video as ${r.reel}, which is already on the channel. Nothing was uploaded.`, 2);
    if (!DRY && r.url) await mark(r.url); process.exit(0); }
  await halt(`Another upload of this reel started at ${r.at || '?'} and its end is not known yet. Nothing was uploaded.`); };
if (MODE === 'post') { const c = await claim(DRY ? 'look' : 'take');
  if (c.error) await halt(`Could not take this reel's upload lock in the app (${c.error}). Nothing was uploaded.`);
  if (DRY ? c.row : !c.ok && (c.row || {}).run !== RUN) {   // another run has it: give it a few minutes to finish, so its success is not told as a failure
    let o = c; for (let i = 0; i < 12 && !DRY && (o.row || {}).state === 'uploading'; i++) { await wait(15e3); const n = await claim('look'); if (!n.error) o = n; }
    await held(o.row ? o : c); }
  console.log(DRY ? 'GUARD: not on the channel, not on record, no upload running.' : 'GUARD: not on the channel; upload lock taken.'); }
if (DRY) { console.log('DRY: stopped before the upload.'); process.exit(0); }

const privacy = MODE === 'test' ? 'unlisted' : 'public';
const meta = { snippet: { title, description, ...(MODE === 'post' ? { tags: [reelTag(REEL)] } : {}), categoryId: { c3: '27', story: '24', toggle: '24' }[CH] || '28', defaultLanguage: 'en' }, status: { privacyStatus: privacy, selfDeclaredMadeForKids: false, containsSyntheticMedia: m.aiLabel === true } };
const free = async (msg) => { if (MODE === 'post') await claim('free'); await halt(msg); };   // only when it is certain that nothing went up
const start = await fetch(`${API}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status`, { method: 'POST', headers: { ...auth, 'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': String(bytes.length) }, body: JSON.stringify(meta) }).catch((e) => ({ ok: false, status: String(e.message || e), headers: new Headers(), json: async () => ({}) }));
const loc = start.headers.get('location');
if (!start.ok || !loc) { const j = await start.json().catch(() => ({})); await free(`YouTube would not start the upload: ${String((j.error && j.error.message) || start.status).slice(0, 200)}`); }
// send it. No clear answer (a timeout, a 5xx) is never read as "failed": the same upload is asked how far it got (308 = send the rest, 200 = it is up)
let vj = {}, from = 0;
for (let i = 0; i < 6 && !vj.id; i++) {
  if (i) { await wait(8e3); const q = await fetch(loc, { method: 'PUT', headers: { 'Content-Range': `bytes */${bytes.length}` } }).catch(() => null);
    if (!q) continue;
    if (q.ok) { vj = await q.json().catch(() => ({})); break; }
    if (q.status !== 308) { if (q.status >= 500) continue; break; }
    from = Number((/-(\d+)$/.exec(q.headers.get('range') || '') || [])[1] ?? -1) + 1; }
  const p = await fetch(loc, { method: 'PUT', headers: { 'Content-Type': 'video/mp4', ...(from ? { 'Content-Range': `bytes ${from}-${bytes.length - 1}/${bytes.length}` } : {}) }, body: bytes.subarray(from) }).catch((e) => { console.log(`No clear answer from YouTube (${String(e.message || e).slice(0, 80)}); asking the same upload how far it got.`); return null; });
  if (!p) continue;
  const j = await p.json().catch(() => ({}));
  if (p.ok) { vj = j; break; }
  console.log(`YouTube answered HTTP ${p.status} to the upload.`);
  if (i === 0 && p.status < 500 && p.status !== 308 && p.status !== 408 && p.status !== 429) await free(`The upload failed: ${String((j.error && j.error.message) || p.status).slice(0, 200)}`); }
if (!vj.id && MODE === 'post') for (let i = 0; i < 3 && !vj.id; i++) { await wait(10e3); const hit = onChannel(ours, (await channelVideos()) || []); if (hit && hit.sure) vj = { id: hit.id }; }   // the last word is the channel itself
if (!vj.id) await halt('YouTube never said whether the upload arrived. The upload lock stays on, so it cannot go up twice.');
const link = shortUrl(vj.id);
if (MODE === 'post') { const c = await claim('up', { url: link }); if (c.error) console.log(`Could not write the upload on record (${c.error}); the lock and the mark on the video still stop a double.`); }
console.log(`Uploaded: ${link} (asked ${privacy})`);

// read back: is it what we asked for, or did Google lock it to private?
let st = null;
for (let i = 0; i < 6; i++) { if (i) await wait(10e3);
  const r = await api(`/youtube/v3/videos?part=status,processingDetails&id=${vj.id}`); st = r.ok && r.j.items && r.j.items[0] ? r.j.items[0] : st;
  if (st && st.status && st.status.uploadStatus !== 'uploaded') break; }
const s = (st && st.status) || {};
console.log(`STATUS: privacy=${s.privacyStatus} upload=${s.uploadStatus} rejection=${s.rejectionReason || '-'} failure=${s.failureReason || '-'} processing=${(st && st.processingDetails && st.processingDetails.processingStatus) || '-'}`);
if (s.privacyStatus && s.privacyStatus !== privacy) { if (MODE === 'post') await halt(`Google set the Short to ${s.privacyStatus}: it is on the channel but nobody can see it.`, 2); console.log(`YT LOCKED: asked ${privacy}, Google set ${s.privacyStatus}. Public Shorts from the studio need Google's API audit; until then upload by hand.`); process.exit(2); }
if (s.uploadStatus === 'rejected' || s.uploadStatus === 'failed') await halt(`YouTube ${s.uploadStatus} it: ${s.rejectionReason || s.failureReason}`);
if (MODE === 'test') { console.log(`YT OPEN: the test kept "${privacy}" (no private lock).`); process.exit(0); }
await mark(link);
await dress(vj.id);
console.log(`YT POSTED: ${link}`);
