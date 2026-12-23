// YouTube Shorts uploader for every channel (client, 23 Dec 2026 20:36 IST: "each reel starting today uploads on their Instagram as well as Shorts
// channel"; web main + web trials share one Shorts channel). The access token comes from the app (POST /api/yt/access?ch=<ch>; the refresh token never
// leaves the app's database) and is never printed.
//   MODE=test  REEL=<a reel of that channel>  uploads it UNLISTED, then reads back its status: if Google forced it to private (the lock on uploads from
//              unaudited API projects), prints YT LOCKED, else YT OPEN. The test video stays unlisted (delete it in YouTube Studio if you like).
//   MODE=post  REEL=<reel>                    a public Short, released ONLY by his approval in the app (GET /api/review/<key>, valid) or by an "ok" line
//              in templates/studio/shorts.json (catch-ups he asked for by name), and only when design/auto-post.json youtube.channels.<ch>.on. Never twice: same
//              title in the channel's last 50 uploads, or the app already marks the key uploaded. After the upload it marks the key in the app (/api/shorts).
//   KEY (optional): the app key (reel name, or trial:YYYY-MM-DD); default = templates/studio/shorts.json reels.<reel>.key, else the reel name.
//   CHAIN=1 (the Instagram post job, right after an approved reel went up): a channel whose Shorts switch is off is a quiet skip, not a failure.
//   DRY=1: everything up to the upload (sign-in, access, words, the double check), then stops.
//   env: BASIC_AUTH_USER / BASIC_AUTH_PASS, SITE_BASE (default https://templates.aquariit.com), YT_API (default https://www.googleapis.com)
import { readFileSync, existsSync } from 'node:fs';
import { loadCfg, loadCaps } from './auto-post-gate.mjs';
import { ytWords, sameShort } from './yt-words.mjs';
const MODE = String(process.env.MODE || '').trim(), REEL = String(process.env.REEL || '').trim(), DRY = process.env.DRY === '1', CHAIN = process.env.CHAIN === '1';
const SITE = (process.env.SITE_BASE || 'https://templates.aquariit.com').replace(/\/$/, ''), API = (process.env.YT_API || 'https://www.googleapis.com').replace(/\/$/, '');
const die = (m) => { console.error('✗ ' + m); process.exit(1); };
if (!['test', 'post'].includes(MODE)) die('MODE is test or post.');
if (!/^showreel-[a-z0-9-]{1,60}$/.test(REEL)) die('REEL is a showreel name. Nothing was uploaded.');
const cfg = loadCfg(), yt = cfg.youtube || {}, caps = loadCaps(), m = caps[REEL];
const SH = existsSync(new URL('../templates/studio/shorts.json', import.meta.url)) ? JSON.parse(readFileSync(new URL('../templates/studio/shorts.json', import.meta.url), 'utf8')).reels || {} : {};
const words = SH[REEL] || {}, KEY = String(process.env.KEY || '').trim() || words.key || REEL;
if (!m) die(`${REEL} is not in captions.json. Nothing was uploaded.`);
const CH = m.channel, ycfg = (yt.channels || {})[CH];
if (!ycfg) die(`Channel "${CH}" has no Shorts channel in design/auto-post.json (youtube.channels). Nothing was uploaded.`);
if (!/^(showreel-[a-z0-9-]{1,60}|trial:\d{4}-\d{2}-\d{2}(?:-r)?)$/.test(KEY)) die(`KEY "${KEY}" is not an app key. Nothing was uploaded.`);
if (/^trial:/.test(KEY) && CH !== 'web') die('Trial keys are web only. Nothing was uploaded.');
if (MODE === 'post' && !ycfg.on && CHAIN) { console.log(`SKIP: Shorts for ${CH} are not switched on yet. ${KEY} needs a catch-up once they are.`); process.exit(0); }
if (MODE === 'post' && !ycfg.on) die(`Shorts uploads for ${CH} are switched off in design/auto-post.json (youtube.channels.${CH}.on). Nothing was uploaded.`);
if (MODE === 'post' && m.hidden && !/^trial:/.test(KEY)) die('This reel is not released (hidden). Nothing was uploaded.');

// words: scripts/yt-words.mjs (templates/studio/shorts.json first, else the caption)
const base = ytWords(m, words), title = (MODE === 'test' ? '[test] ' : '') + base.title, description = base.description;
if (!base.title) die('No caption, so no title. Nothing was uploaded.');

const U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
if (!U || !P) die('BASIC_AUTH_USER / BASIC_AUTH_PASS are missing.');
const l = await fetch(SITE + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: U, password: P }) });
const cookie = (l.headers.getSetCookie ? l.headers.getSetCookie() : []).map((c) => c.split(';')[0]).join('; ');
if (l.status !== 303 || !cookie) die(`The site refused the sign-in (HTTP ${l.status}).`);
const site = (path, init = {}) => fetch(SITE + path, { ...init, headers: { Cookie: cookie, 'X-Requested-With': 'reel', ...(init.headers || {}) } });

// a read we decide on: a real 200 answer, asked up to 5 times; a fault is never read as "not approved" or "not uploaded yet"
const read = async (path, init) => { let why = ''; for (let i = 0; i < 5; i++) { if (i) await new Promise((r) => setTimeout(r, 6e3));
  try { const r = await site(path, init); if (r.ok) return await r.json(); why = 'HTTP ' + r.status; if (r.status === 409) { const j = await r.json().catch(() => ({})); die(j.message || why); } } catch (e) { why = String(e.message || e); } }
  die(`The app did not answer ${path.split('?')[0]} (${why}). Nothing was uploaded.`); };

// release: his approval in the app, or a catch-up he asked for by name (shorts.json ok)
if (MODE === 'post') {
  const rv = await read('/api/review/' + encodeURIComponent(KEY));
  const approved = rv.state === 'approved' && rv.valid === true;
  if (!approved && !words.ok) die(`No approval in the app for ${KEY} (state ${rv.state || '?'}${rv.why ? ', ' + rv.why : ''}) and no catch-up line in templates/studio/shorts.json. Nothing was uploaded.`);
  console.log(`Released by: ${approved ? `his approval in the app (${rv.day} ${rv.time})` : words.ok}`);
  const sh = await read('/api/shorts');
  const done = sh.posted && sh.posted[KEY];
  if (done) { console.log(`YT ALREADY: the app marks ${KEY} uploaded${done.url ? ' (' + done.url + ')' : ''}; nothing uploaded.`); process.exit(0); }
}

const acc = await read('/api/yt/access?ch=' + CH, { method: 'POST' });
if (!acc.access_token) die(acc.message || `The app gave no YouTube access for ${CH} (is that channel connected?).`);
const auth = { Authorization: 'Bearer ' + acc.access_token };
console.log(`Channel: ${acc.channel} (${acc.channel_id}) for ${CH}`);
const api = async (path, init = {}) => { const r = await fetch(API + path, { ...init, headers: { ...auth, Accept: 'application/json', ...(init.headers || {}) } }); const j = await r.json().catch(() => ({})); return { ok: r.ok && !j.error, status: r.status, j }; };

const mark = async (url) => { let st = 0; for (let i = 0; i < 5; i++) { if (i) await new Promise((r) => setTimeout(r, 6e3));
  try { const r = await site('/api/shorts', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ key: KEY, url }) }); st = r.status; if (r.ok) { console.log(`Marked ${KEY} uploaded in the app.`); return; } } catch { /* again */ } }
  console.log(`Could not mark ${KEY} in the app (HTTP ${st || '?'}): mark it by hand.`); };

// never twice: the channel's last 50 uploads, same Short (sameShort: also a hand upload with a longer title) = done
const chj = await api(`/youtube/v3/channels?part=contentDetails&mine=true`);
const up = chj.ok && chj.j.items && chj.j.items[0] ? chj.j.items[0].contentDetails.relatedPlaylists.uploads : null;
const pl = up ? await api(`/youtube/v3/playlistItems?part=snippet,status&maxResults=50&playlistId=${up}`) : { ok: false };
// a channel with no upload yet answers 404 for its uploads list: that is an empty channel, not a fault
const items = pl.ok ? pl.j.items || [] : up && pl.status === 404 ? [] : null;
if (items) { console.log(`On the channel (newest ${Math.min(5, items.length)}): ${items.slice(0, 5).map((x) => `"${x.snippet.title}" (${(x.status && x.status.privacyStatus) || '?'})`).join(', ') || 'nothing yet'}`);
  const hit = items.find((x) => x.snippet && (MODE === 'test' ? x.snippet.title === title : sameShort(x.snippet.title, title)));
  if (hit) { const url = `https://youtube.com/shorts/${hit.snippet.resourceId.videoId}`, priv = (hit.status && hit.status.privacyStatus) || '?';
    console.log(`YT ALREADY: "${hit.snippet.title}" is already on the channel (${url}, ${priv}); nothing uploaded.`);
    if (MODE === 'post' && !DRY && priv === 'public') await mark(url);
    process.exit(0); } }
else if (MODE === 'post') die('Could not read the channel\'s uploads to make sure this is not a double. Nothing was uploaded.');

console.log(`Title: ${title}\nDescription (${description.length} chars): ${description.split('\n')[0]} ...`);
if (DRY) { console.log('DRY: stopped before the upload.'); process.exit(0); }

// the video, from the app's store
const v = await fetch(`${SITE}/reels/${REEL}.mp4`, { headers: { Cookie: cookie } });
if (!v.ok) die(`The video is not in the store (HTTP ${v.status}). Nothing was uploaded.`);
const bytes = new Uint8Array(await v.arrayBuffer());
console.log(`Video: ${(bytes.length / 1e6).toFixed(1)} MB`);
const privacy = MODE === 'test' ? 'unlisted' : 'public';
const meta = { snippet: { title, description, categoryId: CH === 'c3' ? '27' : '28', defaultLanguage: 'en' }, status: { privacyStatus: privacy, selfDeclaredMadeForKids: false, containsSyntheticMedia: m.aiLabel === true } };
const start = await fetch(`${API}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status`, { method: 'POST', headers: { ...auth, 'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': String(bytes.length) }, body: JSON.stringify(meta) });
const loc = start.headers.get('location');
if (!start.ok || !loc) { const j = await start.json().catch(() => ({})); die(`YouTube would not start the upload: ${String((j.error && j.error.message) || start.status).slice(0, 200)}`); }
const put = await fetch(loc, { method: 'PUT', headers: { 'Content-Type': 'video/mp4', 'Content-Length': String(bytes.length) }, body: bytes });
const vj = await put.json().catch(() => ({}));
if (!put.ok || !vj.id) die(`The upload failed: ${String((vj.error && vj.error.message) || put.status).slice(0, 200)}`);
const link = `https://youtube.com/shorts/${vj.id}`;
console.log(`Uploaded: ${link} (asked ${privacy})`);

// read back: is it what we asked for, or did Google lock it to private?
let st = null;
for (let i = 0; i < 6; i++) { if (i) await new Promise((r) => setTimeout(r, 10e3));
  const r = await api(`/youtube/v3/videos?part=status,processingDetails&id=${vj.id}`); st = r.ok && r.j.items && r.j.items[0] ? r.j.items[0] : st;
  if (st && st.status && st.status.uploadStatus !== 'uploaded') break; }
const s = (st && st.status) || {};
console.log(`STATUS: privacy=${s.privacyStatus} upload=${s.uploadStatus} rejection=${s.rejectionReason || '-'} failure=${s.failureReason || '-'} processing=${(st && st.processingDetails && st.processingDetails.processingStatus) || '-'}`);
if (s.privacyStatus && s.privacyStatus !== privacy) { console.log(`YT LOCKED: asked ${privacy}, Google set ${s.privacyStatus}. Public Shorts from the studio need Google's API audit; until then upload by hand.`); process.exit(2); }
if (s.uploadStatus === 'rejected' || s.uploadStatus === 'failed') die(`YouTube ${s.uploadStatus} it: ${s.rejectionReason || s.failureReason}`);
if (MODE === 'test') { console.log(`YT OPEN: the test kept "${privacy}" (no private lock).`); process.exit(0); }
await mark(link);
console.log(`YT POSTED: ${link}`);
