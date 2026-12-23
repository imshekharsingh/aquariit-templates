// YouTube Shorts uploader for Turns Out (client, 23 Dec 2026: "let's do it for both, Turns Out Instagram and YouTube"). Turns Out ONLY: any other channel
// is refused. The access token comes from the app (POST /api/yt/access, the refresh token never leaves the app's database) and is never printed.
//   MODE=test  REEL=<an old Turns Out reel>   uploads it UNLISTED, then reads back its status: if Google forced it to private (the lock on uploads from
//              unaudited API projects), prints YT LOCKED, else YT OPEN. The test video stays unlisted (delete it in YouTube Studio if you like).
//   MODE=post  REEL=<reel>                    a public Short (only when design/auto-post.json youtube.on), never twice (same title in the last 30 uploads)
//   env: BASIC_AUTH_USER / BASIC_AUTH_PASS, SITE_BASE (default https://templates.aquariit.com), YT_API (default https://www.googleapis.com)
import { readFileSync } from 'node:fs';
import { loadCfg, loadCaps } from './auto-post-gate.mjs';
const MODE = String(process.env.MODE || '').trim(), REEL = String(process.env.REEL || '').trim();
const SITE = (process.env.SITE_BASE || 'https://templates.aquariit.com').replace(/\/$/, ''), API = (process.env.YT_API || 'https://www.googleapis.com').replace(/\/$/, '');
const die = (m) => { console.error('✗ ' + m); process.exit(1); };
if (!['test', 'post'].includes(MODE)) die('MODE is test or post.');
if (!/^showreel-c3-[a-z0-9-]{1,56}$/.test(REEL)) die('Turns Out reels only (showreel-c3-...). Nothing was uploaded.');
const cfg = loadCfg(), yt = cfg.youtube || {}, caps = loadCaps(), m = caps[REEL];
if (!m || m.channel !== 'c3') die(`${REEL} is not a Turns Out reel in captions.json. Nothing was uploaded.`);
if (MODE === 'post' && !yt.on) die('YouTube uploads are switched off in design/auto-post.json (youtube.on). Nothing was uploaded.');
if (MODE === 'post' && m.hidden) die('This reel is not released (hidden). Nothing was uploaded.');

const U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
if (!U || !P) die('BASIC_AUTH_USER / BASIC_AUTH_PASS are missing.');
const l = await fetch(SITE + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: U, password: P }) });
const cookie = (l.headers.getSetCookie ? l.headers.getSetCookie() : []).map((c) => c.split(';')[0]).join('; ');
if (l.status !== 303 || !cookie) die(`The site refused the sign-in (HTTP ${l.status}).`);
const acc = await fetch(SITE + '/api/yt/access', { method: 'POST', headers: { Cookie: cookie, 'X-Requested-With': 'reel' } }).then((r) => r.json()).catch(() => ({}));
if (!acc.access_token) die(acc.message || 'The app gave no YouTube access (is YouTube connected?).');
const TOKEN = acc.access_token, auth = { Authorization: 'Bearer ' + TOKEN };
console.log(`Channel: ${acc.channel} (${acc.channel_id})`);
if (!new RegExp(yt.match || 'turns ?out|itturns', 'i').test(acc.channel || '')) die(`The connected channel "${acc.channel}" is not Turns Out. Nothing was uploaded.`);
const api = async (path, init = {}) => { const r = await fetch(API + path, { ...init, headers: { ...auth, Accept: 'application/json', ...(init.headers || {}) } }); const j = await r.json().catch(() => ({})); return { ok: r.ok && !j.error, status: r.status, j }; };

// words: title = the caption's first line (YouTube max 100), description = the caption + hashtags + #Shorts
const first = String(m.caption || '').split('\n')[0].trim(), title = (MODE === 'test' ? '[test] ' : '') + (first.length > 100 ? first.slice(0, 97) + '...' : first);
const tags = (m.hashtags || []).slice(0, 5).join(' ');
const description = [String(m.caption || '').trim(), tags, '#Shorts'].filter(Boolean).join('\n\n').slice(0, 4900);
if (!first) die('No caption, so no title. Nothing was uploaded.');

// never twice: the channel's last 30 uploads, same title = done
const chj = await api(`/youtube/v3/channels?part=contentDetails&mine=true`);
const up = chj.ok && chj.j.items && chj.j.items[0] ? chj.j.items[0].contentDetails.relatedPlaylists.uploads : null;
if (up) { const pl = await api(`/youtube/v3/playlistItems?part=snippet&maxResults=30&playlistId=${up}`);
  const hit = pl.ok ? (pl.j.items || []).find((x) => x.snippet && x.snippet.title === title) : null;
  if (hit) { console.log(`YT ALREADY: "${title}" is already on the channel (https://youtube.com/shorts/${hit.snippet.resourceId.videoId}); nothing uploaded.`); process.exit(0); } }
else if (MODE === 'post') die('Could not read the channel\'s uploads to make sure this is not a double. Nothing was uploaded.');

// the video, from the app's store
const v = await fetch(`${SITE}/reels/${REEL}.mp4`, { headers: { Cookie: cookie } });
if (!v.ok) die(`The video is not in the store (HTTP ${v.status}). Nothing was uploaded.`);
const bytes = new Uint8Array(await v.arrayBuffer());
console.log(`Video: ${(bytes.length / 1e6).toFixed(1)} MB`);
const privacy = MODE === 'test' ? 'unlisted' : 'public';
const meta = { snippet: { title, description, categoryId: '27', defaultLanguage: 'en' }, status: { privacyStatus: privacy, selfDeclaredMadeForKids: false, containsSyntheticMedia: m.aiLabel === true } };
const start = await fetch(`${API}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status`, { method: 'POST', headers: { ...auth, 'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': String(bytes.length) }, body: JSON.stringify(meta) });
const loc = start.headers.get('location');
if (!start.ok || !loc) { const j = await start.json().catch(() => ({})); die(`YouTube would not start the upload: ${String((j.error && j.error.message) || start.status).slice(0, 200)}`); }
const put = await fetch(loc, { method: 'PUT', headers: { 'Content-Type': 'video/mp4', 'Content-Length': String(bytes.length) }, body: bytes });
const vj = await put.json().catch(() => ({}));
if (!put.ok || !vj.id) die(`The upload failed: ${String((vj.error && vj.error.message) || put.status).slice(0, 200)}`);
console.log(`Uploaded: https://youtube.com/shorts/${vj.id} (asked ${privacy})`);

// read back: is it what we asked for, or did Google lock it to private?
let st = null;
for (let i = 0; i < 6; i++) { if (i) await new Promise((r) => setTimeout(r, 10e3));
  const r = await api(`/youtube/v3/videos?part=status,processingDetails&id=${vj.id}`); st = r.ok && r.j.items && r.j.items[0] ? r.j.items[0] : st;
  if (st && st.status && st.status.uploadStatus !== 'uploaded') break; }
const s = (st && st.status) || {};
console.log(`STATUS: privacy=${s.privacyStatus} upload=${s.uploadStatus} rejection=${s.rejectionReason || '-'} failure=${s.failureReason || '-'} processing=${(st && st.processingDetails && st.processingDetails.processingStatus) || '-'}`);
if (s.privacyStatus && s.privacyStatus !== privacy) { console.log(`YT LOCKED: asked ${privacy}, Google set ${s.privacyStatus}. Public Shorts from the studio need Google's API audit; until then upload by hand.`); process.exit(2); }
if (s.uploadStatus === 'rejected' || s.uploadStatus === 'failed') die(`YouTube ${s.uploadStatus} it: ${s.rejectionReason || s.failureReason}`);
console.log(MODE === 'test' ? `YT OPEN: the test kept "${privacy}" (no private lock).` : `YT POSTED: https://youtube.com/shorts/${vj.id}`);
