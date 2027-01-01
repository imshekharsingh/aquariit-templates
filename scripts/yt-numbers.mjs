// YouTube's half of the morning numbers (client, 25 Dec 2026: "Are we auditing YouTube?"). Runs right after scripts/audit-numbers.mjs in "Instagram collect";
// read-only on YouTube, Instagram and the app. Prints, for the daily run:
//   AUDIT_YT <ch>: subscribers, how many studio Shorts and their median views, against the same reels on Instagram
//   YT <ch> <reel>: age | views, likes, comments | the same reel's Instagram views when IT was that old | anything wrong (not public, not processed, blocked)
//   YT_WATCH <ch>: watch time and the share still there at 3 s, for every channel whose sign-in Google accepts (all five, 25 Dec) and with YouTube's Analytics API
//   switched on in Google Cloud (YouTube fills these 2-3 days late); otherwise one line saying which of the two is missing.
//   Then it hands each channel's list to the app (POST /api/yt/videos), which the Library shows. A channel that could not be read in full is not sent.
//   --recent H: only the Shorts of the last H hours, views, likes and comments only, straight to the app (the hourly refresh, 26 Dec 2026)
//   YT_CURVE <ch> <reel>: the share still watching at every second (percent; over 100 = watched again), locked like YT_WATCH
//   YT_WATCH with numbers, YT_CURVE and YT_SHARES come from YouTube Analytics, which only the channel's owner may see (YouTube API developer policies III.E.3.b), and this
//   repository's run logs are public: those lines are printed LOCKED (YT_LOCK ...). Read them: node scripts/yt-numbers.mjs open <saved log> <key.pem>
//   (the key of scripts/app-copy.mjs, project files app-copy/key.pem): prints the log with those lines in plain words.
//   env: BASIC_AUTH_USER / BASIC_AUTH_PASS, SITE_BASE, YT_FROM (default 2026-12-23, the first studio Shorts)
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { reelTag, isoSeconds } from './yt-guard.mjs';
const RECENT = process.argv.includes('--recent') ? Math.max(1, Math.min(72, +process.argv[process.argv.indexOf('--recent') + 1] || 48)) : 0;
import { lock, unlock } from './private-view.mjs';
import { KEY } from './app-copy.mjs';
const HOUR = 36e5, FROM = process.env.YT_FROM || '2026-12-23';
const SITE = (process.env.SITE_BASE || 'https://templates.aquariit.com').replace(/\/$/, ''), API = 'https://www.googleapis.com/youtube/v3', AN = 'https://youtubeanalytics.googleapis.com/v2/reports';
const json = (f) => JSON.parse(readFileSync(new URL('../' + f, import.meta.url), 'utf8'));
export const med = (a) => { const v = a.filter((x) => x != null).sort((x, y) => x - y), h = v.length >> 1; return !v.length ? null : v.length % 2 ? v[h] : Math.round((v[h - 1] + v[h]) / 2); };
export const ageOf = (h) => (h < 1 ? Math.round(h * 60) + ' min' : h < 48 ? Math.round(h) + ' h' : Math.round(h / 24) + ' d');

// which reel is this video? The studio's own mark first, then the link the app keeps (keys: a reel name, or trial:<day>[-r] looked up in the plan).
export function reelOf(v, marks, links) { return (v.tags || []).map((t) => marks.get(t)).find(Boolean) || links.get(v.id) || null; }

// only our Shorts are compared and the first went up on FROM (its Instagram post at most 3 days earlier): older Instagram readings are database rows read for nothing (25 Dec 2026). Never past the old 60 days.
export const igDays = (now) => Math.min(60, Math.max(7, Math.ceil((now - Date.parse(FROM + 'T00:00:00Z')) / 864e5) + 4));

// the same reel on Instagram when it was as old as the Short is now: the saved reading nearest in age, and only one within 40% (or 1 h) of it.
// A reel posted twice (deleted and put up again) counts from its newest post near the Short's day.
export function igAtAge(reel, bornMs, hours, { media = [], runs = [] }) {
  const m = media.filter((x) => x.template_id === reel && Math.abs(Date.parse(x.posted_at) - bornMs) < 3 * 24 * HOUR).sort((a, b) => Date.parse(b.posted_at) - Date.parse(a.posted_at))[0];
  if (!m) return null;
  const t0 = Date.parse(m.posted_at), best = runs.filter((r) => r.ig_id === m.ig_id && r.views != null).map((r) => ({ h: (Date.parse(r.at) - t0) / HOUR, views: r.views, reach: r.reach })).filter((r) => r.h > 0)
    .sort((a, b) => Math.abs(a.h - hours) - Math.abs(b.h - hours))[0];
  return best && Math.abs(best.h - hours) <= Math.max(1, 0.4 * hours) ? best : null;
}
// what is wrong with a video, in words; '' = nothing
export function faultOf(v) {
  const s = v.status || {}, p = v.processing, r = v.region || {};
  return [s.privacyStatus !== 'public' && `not public (${s.privacyStatus})`, s.uploadStatus !== 'processed' && `upload state ${s.uploadStatus}${s.failureReason || s.rejectionReason ? ' ' + (s.failureReason || s.rejectionReason) : ''}`,
    p && p !== 'succeeded' && p !== 'terminated' && `still being processed (${p})`, (r.blocked || r.allowed) && 'blocked in some countries', v.ageLimit && 'age limited'].filter(Boolean).join(', ');
}
// the share of viewers still there at 3 s, from YouTube's retention curve (100 points, elapsed share of the video -> share watching)
export function at3s(rows, seconds) { if (!rows || !rows.length || !seconds) return null; const want = Math.min(1, 3 / seconds); return rows.reduce((a, b) => (Math.abs(b[0] - want) < Math.abs(a[0] - want) ? b : a))[1]; }

// the whole curve, one share per second of the film: shows at which second people leave (31 Dec 2026). YouTube already sent it for the 3 s share, so this reads nothing extra.
export const curveOf = (rows, seconds) => (rows && rows.length && seconds ? Array.from({ length: Math.floor(seconds) }, (_, i) => Math.round(100 * rows.reduce((a, b) => (Math.abs(b[0] - (i + 1) / seconds) < Math.abs(a[0] - (i + 1) / seconds) ? b : a))[1])).join(' ') : null);

// one private line -> what a public log may show, and back
export const lockLine = (line, pub = KEY) => 'YT_LOCK ' + lock(line, pub).toString('base64');
export const openLines = (log, pem) => log.replace(/YT_LOCK ([A-Za-z0-9+/=]+)/g, (_, b) => unlock(Buffer.from(b, 'base64'), pem));

async function main() {
  const { BASIC_AUTH_USER: u, BASIC_AUTH_PASS: p } = process.env; if (!u || !p) { console.log('YT not read: no sign-in'); return; }
  const login = await fetch(SITE + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: u, password: p }) });
  const Cookie = (login.headers.getSetCookie?.() || []).map((c) => c.split(';')[0]).join('; '), H = { Cookie, 'X-Requested-With': 'reel' };
  const site = async (path, init = {}) => { const r = await fetch(SITE + path, { ...init, headers: H }); return r.json().catch(() => ({ error: 'HTTP ' + r.status })); };
  const cfg = json('design/auto-post.json'), caps = json('templates/showreels/captions.json'), plan = json('design/trial-plan.json'), marks = new Map(Object.keys(caps).map((k) => [reelTag(k), k]));
  const day = new Map([...(plan.history || []), ...(plan.queue || [])].map((e) => ['trial:' + e.day, e.reel]).concat((plan.reposts || []).map((e) => [`trial:${e.day}-r`, e.reel]))), links = new Map();
  for (const [key, s] of Object.entries((await site('/api/shorts')).posted || {})) { const id = (/(?:shorts\/|v=|youtu\.be\/)([\w-]{11})/.exec((s && s.url) || '') || [])[1]; if (id) links.set(id, day.get(key) || key); }
  const now = Date.now(), since = RECENT ? new Date(now - RECENT * HOUR).toISOString().replace(/\.\d+/, '') : FROM, today = new Date(now).toISOString().slice(0, 10), pct = (x) => (x == null ? '?' : Math.round(100 * x) + '%');
  for (const ch of Object.keys(cfg.youtube.channels)) {
    const acc = await site('/api/yt/access?ch=' + ch, { method: 'POST' }); if (!acc.access_token) { console.log(`AUDIT_YT ${ch}: not read (${String(acc.message || acc.error).slice(0, 120)})`); continue; }
    const get = async (url) => { const r = await fetch(url, { headers: { Authorization: 'Bearer ' + acc.access_token } }); return { ok: r.ok, status: r.status, j: await r.json().catch(() => ({})) }; };
    const c = await get(`${API}/channels?part=statistics,contentDetails&mine=true`), me = c.ok && (c.j.items || [])[0]; if (!me) { console.log(`AUDIT_YT ${ch}: not read (YouTube answered ${c.status})`); continue; }
    const ids = []; let page = '', whole = true;
    for (let i = 0; i < 40; i++) { const l = await get(`${API}/playlistItems?part=contentDetails&maxResults=50&playlistId=${me.contentDetails.relatedPlaylists.uploads}${page && '&pageToken=' + page}`), it = l.j.items || []; if (!l.ok && l.status !== 404) whole = false;   // 404 = nothing uploaded yet
      ids.push(...it.filter((x) => (x.contentDetails.videoPublishedAt || '9') >= since).map((x) => x.contentDetails.videoId)); page = l.j.nextPageToken; if (!page || !it.length || (it.at(-1).contentDetails.videoPublishedAt || '9') < since) break; }
    const vids = [];
    for (let i = 0; i < ids.length; i += 50) { const v = await get(`${API}/videos?part=snippet,statistics,status,contentDetails,processingDetails&id=${ids.slice(i, i + 50).join(',')}`); if (!v.ok) whole = false;
      for (const x of v.j.items || []) vids.push({ id: x.id, title: x.snippet.title, tags: x.snippet.tags, born: Date.parse(x.snippet.publishedAt), st: x.statistics || {}, status: x.status, processing: (x.processingDetails || {}).processingStatus,
        region: (x.contentDetails || {}).regionRestriction, ageLimit: ((x.contentDetails || {}).contentRating || {}).ytRating === 'ytAgeRestricted', seconds: isoSeconds(x.contentDetails.duration) }); }
    if (RECENT) { const l = vids.filter((v) => !/^\s*\[test\]/i.test(v.title) && v.born >= Date.parse(since)), n = (x) => (x == null ? null : +x);
      if (!whole) { console.log(`YT_SAVE ${ch}: not sent, YouTube did not answer everything`); continue; } if (!l.length) { console.log(`YT_SAVE ${ch}: nothing new in ${RECENT} h`); continue; }
      const r = await fetch(SITE + '/api/yt/videos', { method: 'POST', headers: { ...H, 'Content-Type': 'application/json' }, body: JSON.stringify({ ch, partial: true, subscribers: me.statistics.hiddenSubscriberCount ? null : n(me.statistics.subscriberCount), from: since,
        videos: l.map((v) => ({ id: v.id, reel: reelOf(v, marks, links), title: v.title, publishedAt: new Date(v.born).toISOString(), views: n(v.st.viewCount), likes: n(v.st.likeCount), comments: n(v.st.commentCount), seconds: v.seconds, status: v.status.privacyStatus, fault: faultOf(v) })) }) });
      console.log(`YT_SAVE ${ch}: ${r.ok ? l.length + ' recent Shorts in the app' : 'the app answered ' + r.status}`); continue; }
    const ig = await site(`/api/perf?days=${igDays(now)}&extra=1&account=${encodeURIComponent((cfg.channels[ch] || {}).account || '')}`);
    const rows = vids.filter((v) => !/^\s*\[test\]/i.test(v.title)).map((v) => { const reel = reelOf(v, marks, links), h = (now - v.born) / HOUR, x = reel && igAtAge(reel, v.born, h, ig); return { ...v, reel, h, x, n: v.st.viewCount == null ? null : +v.st.viewCount }; });
    const ours = rows.filter((r) => r.reel), pairs = ours.filter((r) => r.x && r.n != null);
    console.log(`AUDIT_YT ${ch}: ${me.statistics.hiddenSubscriberCount ? 'subscribers hidden' : me.statistics.subscriberCount + ' subscribers'}; ${ours.length} Shorts since ${FROM}${rows.length > ours.length ? ` (+${rows.length - ours.length} not from the studio)` : ''}, median ${med(ours.map((r) => r.n)) ?? '-'} views`
      + (pairs.length ? `; same ${pairs.length} reels at the same age: YouTube ${med(pairs.map((r) => r.n))}, Instagram ${med(pairs.map((r) => r.x.views))}` : ''));
    for (const r of rows) console.log(`YT ${ch} ${r.reel || '"' + r.title.slice(0, 60) + '"'}: ${ageOf(r.h)} old | ${r.n ?? '?'} views, ${r.st.likeCount ?? '?'} likes, ${r.st.commentCount ?? '?'} comments | `
      + (r.x ? `Instagram at ${ageOf(r.x.h)}: ${r.x.views} views` : 'no Instagram reading at that age') + ` | ${r.id}${faultOf(r) ? ' | WRONG: ' + faultOf(r) : ''}`);
    const watch = new Map(), num = (x) => (x == null ? null : +x), send = async () => {
      if (!whole) { console.log(`YT_SAVE ${ch}: not sent, YouTube did not answer everything`); return; }
      const r = await fetch(SITE + '/api/yt/videos', { method: 'POST', headers: { ...H, 'Content-Type': 'application/json' }, body: JSON.stringify({ ch, subscribers: me.statistics.hiddenSubscriberCount ? null : num(me.statistics.subscriberCount), from: FROM + 'T00:00:00Z',
        videos: rows.map((r) => ({ id: r.id, reel: r.reel, title: r.title, publishedAt: new Date(r.born).toISOString(), views: r.n, likes: num(r.st.likeCount), comments: num(r.st.commentCount), seconds: r.seconds, status: r.status.privacyStatus, fault: faultOf(r), ...(watch.get(r.id) || {}) })) }) });
      console.log(`YT_SAVE ${ch}: ${r.ok ? rows.length + ' Shorts in the app' : 'the app answered ' + r.status}`); };
    const q = (o) => get(`${AN}?${new URLSearchParams({ ids: 'channel==MINE', startDate: FROM, endDate: today, ...o })}`);
    const w = await q({ metrics: 'engagedViews,views,averageViewDuration,averageViewPercentage,subscribersGained', dimensions: 'video', sort: '-views', maxResults: '50' });
    if (!w.ok) { const why = JSON.stringify(w.j.error || {}); console.log(`YT_WATCH ${ch}: ${/accessNotConfigured|SERVICE_DISABLED|has not been used/.test(why) ? 'YouTube Analytics API is switched off in Google Cloud' : /insufficient|SCOPE/i.test(why) ? 'the sign-in has no analytics permission' : `not read (${w.status} ${String((w.j.error || {}).message || '').slice(0, 120)})`}`); await send(); continue; }
    if (!(w.j.rows || []).length) console.log(`YT_WATCH ${ch}: allowed, no numbers yet (YouTube fills them 2-3 days late)`);
    for (const [id, eng, views, sec, share, subs] of w.j.rows || []) { const r = rows.find((x) => x.id === id); if (!r) continue; watch.set(id, { watchSeconds: sec, watchPct: share });
      const k = await q({ metrics: 'audienceWatchRatio', dimensions: 'elapsedVideoTimeRatio', filters: 'video==' + id });
      console.log(lockLine(`YT_WATCH ${ch} ${r.reel || id}: ${sec} of ${Math.round(r.seconds)} s watched (${Math.round(share)}%) | there at 3 s: ${pct(at3s(k.ok && k.j.rows, r.seconds))} | ${eng} of ${views} views stayed past the first moment | +${subs} subscribers`));
      const c = curveOf(k.ok && k.j.rows, r.seconds); if (c) console.log(lockLine(`YT_CURVE ${ch} ${r.reel || id}: ${c}`)); }
    await send();
    // shares, for the channel marks (review Mon 4 Jan). Its own request, so a refusal never costs the watch numbers, and after they are saved
    const sh = await q({ metrics: 'views,shares', dimensions: 'video', sort: '-views', maxResults: '50' }).catch(() => ({ ok: false, status: 'no answer' })), mine = ((sh.ok && sh.j.rows) || []).filter((x) => ours.some((r) => r.id === x[0]));
    console.log(mine.length ? lockLine(`YT_SHARES ${ch}: ${mine.reduce((a, x) => a + x[2], 0)} of ${mine.reduce((a, x) => a + x[1], 0)} counted views, ${mine.length} Shorts`) : `YT_SHARES ${ch}: no numbers (${sh.ok ? 'none yet' : sh.status})`);
  }
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [cmd, log, pem] = process.argv.slice(2);
  if (cmd === 'open') process.stdout.write(openLines(readFileSync(log, 'utf8'), readFileSync(pem, 'utf8'))); else await main();
}
