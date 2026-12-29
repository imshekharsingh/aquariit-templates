// Instagram collector (read-only): reads the account and every recent reel's numbers from Instagram's official API
// (Instagram API with Instagram Login) and stores them in the site's D1 database through POST /api/perf/ingest, for the /performance/ page.
// It never posts or changes anything on Instagram, and never prints the token.
//   env:  INSTAGRAM_TOKEN                        long-lived Instagram User access token (GitHub secret)
//         BASIC_AUTH_USER / BASIC_AUTH_PASS      the site sign-in (GitHub secrets, same ones the pipeline uses)
//         SITE_BASE (default https://templates.aquariit.com), IG_API_BASE (default https://graph.instagram.com)   -- overridable for tests
//   The token is kept alive by itself: a refreshed token is stored on the site (primary account only) and preferred from then on; the GitHub secret is the fallback.
// Usage: node scripts/ig-collect.mjs [--dry] [--no-refresh] [--refresh] [--limit 50] [--slot N] [--midday] [--post-check]
//   --post-check  the light run ~40 min after each posting slot (owner, 7 Nov 2026: "Why did I have to tell you I posted it?"): only the latest 5 posts,
//                 match + auto-mark at Instagram's time, a first metrics reading, no account insights / audience / token refresh / follower snapshot.
//                 Prints one POSTED / NOT POSTED line per reel of this channel due today (IST), e.g. "POSTED web: showreel-29-flash at 19:04 IST (marked)".
//   --all         every post of the account, not only the latest 50 (the morning read)
//   --recent H    only the posts of the last H hours, fresh numbers and nothing else (client yes, 26 Dec 2026: an hourly refresh of the last two days' reels). It adds
//                 no row to the history, marks nothing and leaves the time of the last full read alone.
//   --if-stale H  stop when the site's last read of this account is younger than H hours (the fallback run)
//   --midday      the later reads of the day; first the 12:30 IST run (owner, 5 Nov 2026): fresh reel numbers for the day's builds; it keeps the nightly follower snapshot of the day
//   --slot N      which account (1 = the main one, the default; 2 = the second account, its token in INSTAGRAM_TOKEN_2). Each slot keeps its own refreshed token on the site.
//   --dry         read from Instagram and print the result, but do not write to the site
//   --no-refresh  never refresh the token this run;  --refresh  refresh it now (normally: when no stored token exists or it is over 6 days old)
// Exit code 1 on any problem the owner must know about (bad token, missing permission, site refused); the message says what to do.
import { reelLengths } from './mp4-seconds.mjs';
import { appendFileSync, readFileSync } from 'node:fs';
import { matchPosts, SLOT_CHANNEL, CHANNEL_ACCOUNT, catalogue, istDay, norm } from './reel-match.mjs';

const args = process.argv.slice(2), has = (f) => args.includes(f), opt = (n, d) => { const i = args.indexOf(n); return i > -1 ? args[i + 1] : d; };
const ENV_TOKEN = process.env.INSTAGRAM_TOKEN || '', IG = (process.env.IG_API_BASE || 'https://graph.instagram.com').replace(/\/$/, ''), SITE = (process.env.SITE_BASE || 'https://templates.aquariit.com').replace(/\/$/, '');
const RECENT = has('--recent') ? Math.max(1, Math.min(72, +opt('--recent', 48) || 48)) : 0, POST_CHECK = has('--post-check') || RECENT > 0, ALL = has('--all') && !has('--post-check'), MIDDAY = has('--midday') || POST_CHECK, DRY = has('--dry'), LIMIT = Math.max(1, Math.min(100, +opt('--limit', 50))), SLOT = Math.max(1, Math.min(9, +opt('--slot', 1) || 1)), SECRET = SLOT === 1 ? 'INSTAGRAM_TOKEN' : 'INSTAGRAM_TOKEN_' + SLOT;
const out = [], say = (m) => { out.push(m); console.log(m); };
const summary = (md) => { if (process.env.GITHUB_STEP_SUMMARY) appendFileSync(process.env.GITHUB_STEP_SUMMARY, md + '\n'); };
// a failure is also posted to the site, where the app shows it as a red banner until the next good run (owner, 31 Oct 2026: GitHub issues go unseen)
let alertCookie = '';
const die = async (m) => {
  console.error('\n✗ ' + m); summary('### Instagram collector\n\n**Failed:** ' + m);
  if (alertCookie && !DRY) { const secret = /BASIC_AUTH/.test(m) ? 'BASIC_AUTH' : /D1|refused the data/.test(m) ? 'SITE' : SECRET;
    await fetch(SITE + '/api/perf/alert?slot=' + SLOT, { method: 'PUT', headers: { 'Content-Type': 'application/json', 'X-Requested-With': 'reel', Cookie: alertCookie }, body: JSON.stringify({ secret, message: m.slice(0, 400) }) }).catch(() => {}); }
  process.exit(1);
};

let TOKEN = ENV_TOKEN;
if (!ENV_TOKEN) await die('The GitHub secret ' + SECRET + ' is missing or empty. Add it under Settings → Secrets and variables → Actions (never paste the token into a chat or a file).');

// ---- Instagram calls. The token travels in the query string, so URLs are never logged and error text is scrubbed. ----
async function ig(path, params = {}) {
  const u = new URL(IG + path); for (const [k, v] of Object.entries(params)) u.searchParams.set(k, v); u.searchParams.set('access_token', TOKEN);
  let res;
  try { res = await fetch(u, { headers: { Accept: 'application/json' } }); } catch (e) { return { ok: false, status: 0, error: { message: 'network error: ' + String(e.cause?.code || e.message).replace(TOKEN, '***') } }; }
  let j = null; try { j = await res.json(); } catch { /* not json */ }
  if (!res.ok || (j && j.error)) return { ok: false, status: res.status, error: (j && j.error) || { message: 'HTTP ' + res.status } };
  return { ok: true, status: res.status, json: j };
}
const errText = (e) => `${e.message || 'unknown error'}${e.code ? ` (code ${e.code}${e.error_subcode ? '/' + e.error_subcode : ''})` : ''}`.replace(TOKEN, '***');

// 0. the site: sign in (also needed to read the stored token), then pick a working token: stored (newest) first, the GitHub secret as the fallback
const U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
let cookie = '', stored = null;
if (U && P) {
  const login = await fetch(SITE + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: U, password: P }) });
  cookie = (login.headers.getSetCookie ? login.headers.getSetCookie() : []).map((c) => c.split(';')[0]).join('; ');
  if (login.status !== 303 || !cookie) { cookie = ''; if (!DRY) await die(`The site refused the sign-in (HTTP ${login.status}). Check the BASIC_AUTH_USER / BASIC_AUTH_PASS secrets.`); }
}
alertCookie = cookie;
if (cookie) { try { const r = await fetch(SITE + '/api/perf/token?slot=' + SLOT, { headers: { Cookie: cookie } }); if (r.ok) { const j = await r.json(); if (j && j.token) stored = j; } } catch { /* the secret is the fallback */ } }
// --comments tries the GitHub secret first: a token regenerated with the comments permission goes into the secret, while the stored (auto-refreshed) one keeps its old permissions
const candidates = [...new Set((has('--comments') ? [ENV_TOKEN, stored && stored.token] : [stored && stored.token, ENV_TOKEN]).filter(Boolean))];

// 1. account
let me = null, usedStored = false;
for (const c of candidates) {
  TOKEN = c; me = await ig('/me', { fields: 'user_id,username,account_type,followers_count,follows_count,media_count' });
  if (me.ok) { usedStored = !!stored && c === stored.token; break; }
  if (!(me.error.code === 190 || me.status === 401)) break; // only a rejected token is worth retrying with the other one
}
if (!me.ok) {
  const e = me.error, bad = e.code === 190 || me.status === 401;
  await die(bad ? `Instagram rejected the token: ${errText(e)}. Generate a new one (Meta app → Instagram → API setup with Instagram Login → Generate token) and update the GitHub secret ${SECRET}.`
          : `Could not read the account: ${errText(e)}. If this mentions permissions, the token needs the “instagram_business_basic” permission.`);
}
const A = me.json;
say(`Account: @${A.username} (${A.account_type}), ${A.followers_count} followers, ${A.follows_count} following, ${A.media_count} posts`);

// MEDIA CHECK (22 Dec 2026, read-only): which video is actually live? --media-check "<caption words>" [--at 4,5.5,8.5] finds the newest post whose caption
// has the words, downloads its video, prints its length and small frames (MEDIA FRAME <t> <base64 jpg>) so a session can compare it with our renders. Nothing is posted or changed.
if (opt('--media-check')) {
  const want = opt('--media-check').toLowerCase(), at = String(opt('--at', '2,4,5.5,8.5,13.5')).split(',').map(Number).filter((x) => x >= 0);
  const ml = await ig('/me/media', { fields: 'id,caption,media_type,media_product_type,permalink,timestamp,media_url', limit: '10' });
  if (!ml.ok) { say(`MEDIA CHECK: could not list posts: ${errText(ml.error)}`); process.exit(0); }
  const m = (ml.json.data || []).find((x) => (x.caption || '').toLowerCase().includes(want));
  if (!m) { say(`MEDIA CHECK @${A.username}: no recent post has "${want}"`); process.exit(0); }
  say(`MEDIA CHECK @${A.username}: ${m.media_product_type || m.media_type} posted ${m.timestamp} ${m.permalink}`);
  if (!m.media_url) { say('MEDIA CHECK: no media_url returned'); process.exit(0); }
  const { writeFileSync: wf, readFileSync: rf } = await import('node:fs'), { spawnSync: sp } = await import('node:child_process');
  const r = await fetch(m.media_url); const buf = Buffer.from(await r.arrayBuffer()); wf('/tmp/ig-media.video', buf);
  const pr = sp('ffprobe', ['-v', 'error', '-show_entries', 'format=duration:stream=width,height', '-of', 'default=nw=1', '/tmp/ig-media.video'], { encoding: 'utf8' });
  say(`MEDIA FILE: ${buf.length} bytes; ${(pr.stdout || pr.stderr || 'no ffprobe').trim().replace(/\n/g, ', ')}`);
  for (const t of at) { const o = `/tmp/ig-f-${t}.jpg`; sp('ffmpeg', ['-v', 'error', '-y', '-ss', String(t), '-i', '/tmp/ig-media.video', '-frames:v', '1', '-vf', 'scale=270:-2', '-q:v', '5', o]);
    try { say(`MEDIA FRAME ${t} ${rf(o).toString('base64')}`); } catch { say(`MEDIA FRAME ${t} none`); } }
  process.exit(0);
}

// COMMENTS (23 Dec 2026, client asked "can you read comments on each post?"; read-only): --comments [--limit 12] prints HOW MANY comments and replies
// each of this account's latest posts has. This repository and its Actions logs are PUBLIC (25 Dec 2026): never print a comment's text or a username here.
// The text belongs in the site's private database only. Nothing is posted, hidden or deleted.
if (has('--comments')) {
  const n = Math.max(1, Math.min(150, +opt('--limit', 12) || 12));
  const ml = await ig('/me/media', { fields: 'id,caption,timestamp,comments_count,permalink', limit: String(Math.min(n, 50)) });
  if (!ml.ok) { say(`COMMENTS @${A.username}: could not list posts: ${errText(ml.error)}`); process.exit(0); }
  // older posts: follow Instagram's paging cursor until n posts (the 31 Oct number-wiggle original is ~post 60 on web)
  for (let after = ml.json.paging?.cursors?.after; after && ml.json.data.length < n && ml.json.paging?.next;) {
    const pg = await ig('/me/media', { fields: 'id,caption,timestamp,comments_count,permalink', limit: String(Math.min(n - ml.json.data.length, 50)), after });
    if (!pg.ok || !(pg.json.data || []).length) break; ml.json.data.push(...pg.json.data); ml.json.paging = pg.json.paging; after = pg.json.paging?.cursors?.after;
  }
  const one = (t) => String(t || '').replace(/\s+/g, ' ').trim();
  let total = 0, denied = null;
  for (const m of ml.json.data || []) {
    const head = `${String(m.timestamp || '').slice(0, 10)} | ${one(m.caption).slice(0, 48)}`;
    say(`POST ${head} | ${m.comments_count ?? '?'} comments | ${m.permalink || ''}`);
    // asked even at 0: the count can leave out comments Instagram filtered or restricted (23 Dec, client saw comments on the Nº wiggle reel)
    const c = await ig(`/${m.id}/comments`, { fields: 'id,username,replies{id,username}', limit: '50' });
    if (!c.ok) { denied = errText(c.error); say(`COMMENTS: could not read: ${denied}`); break; }
    if (m.comments_count && !(c.json.data || []).length) say(`COMMENTS HIDDEN: Instagram counts ${m.comments_count} but returned none; an empty list with no error usually means the Meta app is still in Development mode (unpublished), not a missing permission, which gives an error`);
    // Instagram also lists replies as top-level comments: count each once
    const ids = new Set(); let ours = 0;
    for (const x of (c.json.data || []).flatMap((q) => [q, ...((q.replies && q.replies.data) || [])])) { if (ids.has(x.id)) continue; ids.add(x.id); if (x.username === A.username) ours++; }
    if (ids.size) { total += ids.size; say(`COMMENTS ON ${head} | ${ids.size} readable, ${ours} ours`); }
  }
  if (denied) say(`COMMENTS: NO PERMISSION @${A.username}: the token needs instagram_business_manage_comments (Meta app -> Instagram -> API setup with Instagram Login -> add the permission, generate a new token, update ${SECRET}).`);
  else say(`COMMENTS @${A.username}: ${total} readable on the latest ${(ml.json.data || []).length} posts`);
  process.exit(0);
}

// a late scheduled run is only the fallback for a number read that never came (src/numbers.js starts them): with a fresh one stored there is nothing to do
if (has('--if-stale') && cookie) { const j = await fetch(SITE + '/api/perf?days=7&account=' + encodeURIComponent(A.username), { headers: { Cookie: cookie } }).then((r) => r.json()).catch(() => null), h = j && j.read_at ? (Date.now() - Date.parse(j.read_at)) / 36e5 : 1e9;
  if (h < +opt('--if-stale', 7)) { say(`Numbers of @${A.username} were read ${h.toFixed(1)} h ago: nothing to do.`); process.exit(0); } }

// 2. recent media (--all: every post, page by page; Instagram gives 50 at a time)
const BASE_FIELDS = 'id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count', first = (fields) => ig('/me/media', { fields, limit: String(RECENT ? 25 : POST_CHECK ? 5 : Math.min(LIMIT, 50)) });
let FIELDS = BASE_FIELDS + ',is_shared_to_feed', list = await first(FIELDS);
if (!list.ok) { FIELDS = BASE_FIELDS; list = await first(FIELDS); if (list.ok) say('\u26a0 Instagram refused "is it shared": numbers are read without it.'); }   // the numbers never depend on it
if (!list.ok) await die(`Could not list posts: ${errText(list.error)}`);
const items = (list.json.data || []).filter((m) => m && m.id && (!RECENT || Date.now() - Date.parse(m.timestamp) < RECENT * 36e5));
if (RECENT && !items.length) { say(`Nothing posted by @${A.username} in the last ${RECENT} h: nothing to refresh.`); process.exit(0); }
for (let pg = list, k = 0; ALL && k < 7 && pg.json.paging && pg.json.paging.next && pg.json.paging.cursors; k++) {
  pg = await ig('/me/media', { fields: FIELDS, limit: '50', after: pg.json.paging.cursors.after }); if (!pg.ok) { say('\u26a0 Older posts not read: ' + errText(pg.error).slice(0, 120)); break; }
  for (const m of pg.json.data || []) if (m && m.id && !items.some((x) => x.id === m.id)) items.push(m); }
say(`Posts read: ${items.length}`);

// 3. per-post insights. Metric names differ by media type and API version, so the first post is probed metric by metric and the supported set is reused.
// follows / profile_visits / profile_activity per reel were refused on 27 Oct 2026 (code 100); they stay in the probe (owner, 5 Nov 2026), so the day
// Instagram offers them they are read. The probe also asks the API for its own list of valid metrics (an unknown name makes the error list them)
// and tries every listed name we do not read yet; those land in "extra".
const KNOWN = ['views', 'reach', 'saved', 'shares', 'likes', 'comments', 'total_interactions', 'ig_reels_avg_watch_time', 'ig_reels_video_view_total_time', 'follows', 'profile_visits', 'profile_activity'];
// the post check asks only the reel metrics Instagram is known to give (one call per post), so it stays under a minute
const CANDIDATES = { REELS: POST_CHECK ? KNOWN.slice(0, 9) : KNOWN.slice(), OTHER: ['views', 'reach', 'saved', 'shares', 'likes', 'comments', 'total_interactions'] };
const supported = {}, unsupported = {}, firstError = {}, listed = {};
async function insightsFor(m) {
  const kind = m.media_product_type === 'REELS' ? 'REELS' : 'OTHER', got = {};
  const parse = (j) => { for (const row of j.data || []) { const v = row.values ? row.values[0] && row.values[0].value : row.total_value && row.total_value.value; if (typeof v === 'number') got[row.name] = v; } };
  if (!supported[kind]) { // probe once
    if (kind === 'REELS' && !POST_CHECK) { // what this API version lists for a reel
      const l = await ig(`/${m.id}/insights`, { metric: 'zz_list_probe' }), t = l.ok ? '' : String(l.error.message || '');
      const names = (t.split(/following values?:/i)[1] || '').split(',').map((x) => x.trim().replace(/[^a-z_]/g, '')).filter(Boolean);
      listed[kind] = names; for (const n of names) if (!CANDIDATES.REELS.includes(n)) CANDIDATES.REELS.push(n);
    }
    const want = CANDIDATES[kind];
    const all = await ig(`/${m.id}/insights`, { metric: want.join(',') });
    if (all.ok) { supported[kind] = want.slice(); parse(all.json); return got; }
    supported[kind] = []; unsupported[kind] = [];
    for (const metric of want) { const r = await ig(`/${m.id}/insights`, { metric }); if (r.ok) { supported[kind].push(metric); parse(r.json); } else { unsupported[kind].push(metric); firstError[metric] = errText(r.error).slice(0, 140); } }
    return got;
  }
  if (!supported[kind].length) return got;
  const want = CANDIDATES[kind];
  const r = await ig(`/${m.id}/insights`, { metric: supported[kind].join(',') });
  if (r.ok) parse(r.json); else for (const metric of supported[kind]) { const one = await ig(`/${m.id}/insights`, { metric }); if (one.ok) parse(one.json); } // a single post can lack some metrics
  return got;
}

// 4. match each post to its reel (owner, 5 Nov 2026): the old brand-name match pointed at the deleted templates, so every post was "unmatched".
// scripts/reel-match.mjs matches by the first caption line against captions.json and the reel configs, else by channel + IST day = postOn.
const CHANNEL = SLOT_CHANNEL[SLOT] || 'web';
const NOW = Date.parse(process.env.POSTED_CHECK_NOW || '') || Date.now();   // 'today' for the trial and the POSTED lines; the test pins it (scripts/qa/posted-watch-test.mjs)
// the daily trial reel (client, 19 Dec 2026): a past reel the client posts himself with a new first line (design/trial-plan.json). It is found by that
// first line and kept out of the reel match (else the day fallback could mark today's main reel posted), and marked on the app's trial row (/api/trial/hand)
// with its Instagram id and time, so its numbers show there.
let trialId = null, trialToday = null, repostId = null, repostToday = null;   // repost: client 22 Dec 2026, a winner reposted as an extra trial (row <day>-r)
try {
  const plan = JSON.parse(readFileSync(process.env.TRIAL_PLAN_FILE || new URL('../design/trial-plan.json', import.meta.url), 'utf8')), today = istDay(new Date(NOW).toISOString());
  trialToday = CHANNEL === (plan.channel || 'web') ? (plan.queue || []).find((q) => q && q.day === today) || null : null;
  if (trialToday) trialToday.clock = trialToday.at || plan.clock || '19:00';
  const key = trialToday ? norm(trialToday.first_line) : '';
  if (key.length >= 12) trialId = (items.find((m) => m.timestamp && istDay(m.timestamp) === today && norm(m.caption).startsWith(key)) || {}).id || null;
  repostToday = CHANNEL === (plan.channel || 'web') ? (plan.reposts || []).find((q) => q && q.day === today && q.reel) || null : null;
  if (repostToday) repostToday.clock = repostToday.at || '14:00';
  const rkey = repostToday ? norm(repostToday.first_line) : '';
  if (rkey.length >= 12) repostId = (items.find((m) => m.id !== trialId && m.timestamp && istDay(m.timestamp) === today && norm(m.caption).startsWith(rkey)) || {}).id || null;
} catch (e) { say('⚠ Trial plan not read: ' + String(e.message || e).slice(0, 120)); }
const { byPost, how } = matchPosts(items.filter((m) => m.id !== trialId && m.id !== repostId).map((m) => ({ ig_id: m.id, caption: m.caption, posted_at: m.timestamp })), CHANNEL);
const templateFor = (m) => byPost[m.id] || null;
// Reel lengths (25 Dec 2026): Instagram gives no length and the 3D reels have no config with one, so "watched x % of the reel" was blank for them. The length is read
// from the start of each recent reel's own file (scripts/mp4-seconds.mjs) and stored once per collect; a reel without one keeps its config's length.
const lengths = POST_CHECK ? {} : await reelLengths(items.filter((m) => m.media_product_type === 'REELS' && Date.now() - Date.parse(m.timestamp) < 14 * 864e5), async (id) => { const r = await ig(`/${id}`, { fields: 'media_url' }); return r.ok ? r.json.media_url : null; });
if (!POST_CHECK) say(`Reel lengths read: ${Object.keys(lengths).length}`);

const media = [];
for (const m of POST_CHECK ? items.slice().reverse() : items) {   // post check: probe on the oldest post, a minutes-old reel may not have insights yet
  const x = await insightsFor(m);
  media.push({
    ig_id: m.id, template_id: templateFor(m), trial: m.id === trialId || undefined, repost: m.id === repostId || undefined, permalink: m.permalink || null, posted_at: m.timestamp || null, caption: m.caption || null, kind: m.media_product_type || m.media_type || null, duration_s: lengths[m.id],
    shared: m.media_product_type === 'REELS' && typeof m.is_shared_to_feed === 'boolean' ? m.is_shared_to_feed : undefined,   // false = a trial only strangers see (checked 26 Dec 2026 on 30 posts)
    metrics: { views: x.views ?? null, reach: x.reach ?? null, likes: x.likes ?? m.like_count ?? null, comments: x.comments ?? m.comments_count ?? null, saves: x.saved ?? null, shares: x.shares ?? null,
      watch_avg_ms: x.ig_reels_avg_watch_time ?? null, watch_total_ms: x.ig_reels_video_view_total_time ?? null,
      follows: x.follows ?? null, profile_visits: x.profile_visits ?? null, profile_activity: x.profile_activity ?? null,
      extra: Object.fromEntries(Object.entries(x).filter(([k]) => !KNOWN.includes(k))) },
  });
  if (POST_CHECK && x.reach == null) delete media[media.length - 1].metrics;   // no reading yet: never overwrite the day's numbers with blanks
}
if (listed.REELS) say(`Reel metrics the API lists: ${listed.REELS.join(', ') || '(no list in the error text)'}; not read before 5 Nov: ${listed.REELS.filter((n) => !KNOWN.includes(n)).join(', ') || 'none'}`);
for (const k of Object.keys(supported)) say(`Insight metrics (${k}): ${supported[k].join(', ') || 'none'}${unsupported[k] && unsupported[k].length ? ` | not available: ${unsupported[k].map((n) => `${n} [${firstError[n]}]`).join('; ')}` : ''}`);
const matched = media.filter((m) => m.template_id).length;
const byHow = (k) => Object.values(how).filter((h) => h === k).length;
say(`Matched to a reel (${CHANNEL}): ${matched} matched (${byHow('caption')} by caption, ${byHow('day')} by day), ${media.length - matched} unmatched, of ${media.length}`);
// a compact per-reel table (numbers only, no secrets): this is what the advisor reads to give advice from real results
{
  const n = (v) => (v == null ? '-' : String(v)), pc = (a, b) => (b > 0 && a != null ? (100 * a / b).toFixed(1) + '%' : '-');
  say('\nReels (newest first): date | template | views | reach | shares | saves | likes | comments | avg watch s | share% | save%');
  for (const m of media.slice().sort((a, b) => String(b.posted_at).localeCompare(String(a.posted_at)))) {
    const x = m.metrics || {}; say([String(m.posted_at || '').slice(0, 10), m.template_id || 'unmatched', n(x.views), n(x.reach), n(x.shares), n(x.saves), n(x.likes), n(x.comments), x.watch_avg_ms != null ? (x.watch_avg_ms / 1000).toFixed(1) : '-', pc(x.shares, x.reach), pc(x.saves, x.reach)].join(' | '));
  }
  say('\nPosts (newest first): posted IST | reach | link | caption (first line)');
  for (const m of media.slice().sort((a, b) => String(b.posted_at).localeCompare(String(a.posted_at)))) {
    const ist = m.posted_at ? new Date(new Date(m.posted_at).getTime() + 5.5 * 3600e3).toISOString().slice(0, 16).replace('T', ' ') : '-';
    say([ist, n((m.metrics || {}).reach), m.permalink || '-', String(m.caption || '').split('\n')[0].slice(0, 110)].join(' | '));
  }
  const tot = (k) => media.reduce((a, m) => a + ((m.metrics || {})[k] || 0), 0);
  say(`Totals: ${tot('views')} views, ${tot('reach')} reach (sum), ${tot('shares')} shares, ${tot('saves')} saves, ${tot('likes')} likes, ${tot('comments')} comments\n`);
}
const audience = [], insights = [], probe = [];
if (!POST_CHECK) {
// account-level, last day (owner, 27 Oct 2026): how much reach comes from non-followers, follows vs unfollows, profile link taps. Each metric is asked on its own,
// so one Instagram does not offer just shows as unavailable. Where viewers come from (feed, Explore, Reels tab) is not offered by the API at all.
{
  const asks = [['reach', 'follow_type'], ['follows_and_unfollows', 'follow_type'], ['profile_links_taps', null], ['views', 'follow_type']];
  const rows = [];
  for (const [metric, breakdown] of asks) {
    const q = { metric, period: 'day', metric_type: 'total_value' }; if (breakdown) q.breakdown = breakdown;
    let r = await ig('/me/insights', q);
    if (!r.ok && breakdown) { delete q.breakdown; r = await ig('/me/insights', q); }
    if (!r.ok) { rows.push(`${metric}: not available [${errText(r.error).slice(0, 120)}]`); continue; }
    const row = (r.json.data || [])[0] || {}, tv = row.total_value || {};
    const parts = ((tv.breakdowns || [])[0] || {}).results || [];
    const split = parts.map((p) => `${(p.dimension_values || []).join('/') || '?'} ${p.value}`).join(', ');
    rows.push(`${metric}: ${tv.value ?? '-'}${split ? ` (${split})` : ''}`);
  }
  say('Account, last day: ' + rows.join(' | '));
}
// 4b. audience and account probe (owner, 5 Nov 2026: global audience, followers arrive at night): each metric is asked on its own and printed as
// PROBE ... SUPPORTED / NOT AVAILABLE [the API's error]; what works is stored (ig_audience, ig_insights_day). Demographics need 100+ followers.
// online_followers: the hour keys are in the zone whose midnight is the value's end_time (Pacific time in Meta's insights), so the offset is read from end_time.
{
  const P = (name, ok, note) => { probe.push(`${name}: ${ok ? 'SUPPORTED' : 'NOT AVAILABLE'}${note ? ' [' + note + ']' : ''}`); };
  const TF = ['this_month', 'this_week', 'last_30_days', 'last_90_days'];
  for (const metric of ['follower_demographics', 'engaged_audience_demographics', 'reached_audience_demographics']) {
    let tf = null, lastErr = '';
    for (const breakdown of ['country', 'city', 'age', 'gender']) {
      let r = null;
      for (const t of tf ? [tf] : TF) { r = await ig('/me/insights', { metric, period: 'lifetime', metric_type: 'total_value', timeframe: t, breakdown }); if (r.ok) { tf = t; break; } lastErr = errText(r.error).slice(0, 160); if (!/timeframe/i.test(lastErr)) break; }
      if (!r || !r.ok) { P(`${metric} (${breakdown})`, false, lastErr); continue; }
      const res = (((((r.json.data || [])[0] || {}).total_value || {}).breakdowns || [])[0] || {}).results || [];
      res.forEach((x) => { const k = (x.dimension_values || []).join('/'); if (k && typeof x.value === 'number') audience.push({ metric, breakdown, k: k.slice(0, 80), value: x.value }); });
      P(`${metric} (${breakdown}, ${tf})`, true, res.length ? `${res.length} rows` : 'empty');
    }
  }
  { const r = await ig('/me/insights', { metric: 'online_followers', period: 'lifetime' });
    if (!r.ok) P('online_followers', false, errText(r.error).slice(0, 160));
    else {
      const vals = (((r.json.data || [])[0] || {}).values || []).filter((v) => v && v.value && typeof v.value === 'object' && Object.keys(v.value).length);
      const v = vals[vals.length - 1];
      if (!v) P('online_followers', true, 'empty');
      else { const endH = new Date(v.end_time || 0).getUTCHours(); // local midnight in UTC hours, e.g. 8 for PST
        for (const [h, n] of Object.entries(v.value)) if (typeof n === 'number') audience.push({ metric: 'online_followers', breakdown: 'hour_ist', k: String(Math.floor(+h + endH + 5.5) % 24).padStart(2, '0') + ':30', value: n });
        P('online_followers', true, `hours shifted by end_time ${v.end_time} (+${endH} h to UTC, +5:30 to IST)`); }
    } }
  { const until = Math.floor(Date.now() / 1000), since = until - 29 * 86400;
    let r = await ig('/me/insights', { metric: 'follower_count', period: 'day', since: String(since), until: String(until) });
    if (!r.ok) r = await ig('/me/insights', { metric: 'follower_count', period: 'day' });
    if (!r.ok) P('follower_count (day)', false, errText(r.error).slice(0, 160));
    else { const vals = (((r.json.data || [])[0] || {}).values || []).filter((v) => typeof v.value === 'number' && v.end_time);
      vals.forEach((v) => insights.push({ day: new Date(Date.parse(v.end_time) - 12 * 3600e3).toISOString().slice(0, 10), metric: 'follower_count', value: v.value }));
      P('follower_count (day, 30 days)', true, `${vals.length} days`); } }
  const today = new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10);
  for (const metric of ['profile_views', 'accounts_engaged']) {
    const r = await ig('/me/insights', { metric, period: 'day', metric_type: 'total_value' });
    if (!r.ok) { P(`${metric} (day)`, false, errText(r.error).slice(0, 160)); continue; }
    const v = ((((r.json.data || [])[0] || {}).total_value) || {}).value;
    if (typeof v === 'number') insights.push({ day: today, metric, value: v });
    P(`${metric} (day)`, true, typeof v === 'number' ? String(v) : 'no value');
  }
  // discovery over the last 7 days (owner, 11 Nov 2026: "more data to check our progress"): reach and views split by FOLLOWER / NON_FOLLOWER and
  // follows_and_unfollows (FOLLOWER = new follows, NON_FOLLOWER = unfollows), over one since/until window so reach counts each account once.
  // Instagram gives no follower split, follows or profile visits per reel (PROBE "reel follows"), so the audit's discovery numbers are per account.
  // Stored in ig_insights_day as <metric>_wk_<split> (e.g. reach_wk_non_follower; letters only, the Worker's name check) under today's IST day; the midday run refreshes the same day.
  { const until = Math.floor(Date.now() / 1000), since = until - 7 * 86400;
    for (const metric of ['reach', 'views', 'follows_and_unfollows']) {
      const r = await ig('/me/insights', { metric, period: 'day', metric_type: 'total_value', breakdown: 'follow_type', since: String(since), until: String(until) });
      if (!r.ok) { P(`${metric} by follow_type (7 days)`, false, errText(r.error).slice(0, 160)); continue; }
      const tv = (((r.json.data || [])[0] || {}).total_value) || {}, parts = ((tv.breakdowns || [])[0] || {}).results || [], got = [];
      if (typeof tv.value === 'number') { insights.push({ day: today, metric: `${metric === 'follows_and_unfollows' ? 'follows_unfollows' : metric}_wk_total`, value: tv.value }); got.push(`total ${tv.value}`); }
      for (const p of parts) { const k = String((p.dimension_values || [])[0] || '').toLowerCase(); if (!/^[a-z_]+$/.test(k) || typeof p.value !== 'number') continue;
        const name = metric === 'follows_and_unfollows' ? (k === 'follower' ? 'follows_wk' : k === 'non_follower' ? 'unfollows_wk' : null) : `${metric}_wk_${k}`;
        if (name) { insights.push({ day: today, metric: name, value: p.value }); got.push(`${name} ${p.value}`); } }
      P(`${metric} by follow_type (7 days)`, true, got.join(', ') || 'no value');
    } }
  if (supported.REELS) for (const n of ['follows', 'profile_visits', 'profile_activity']) P(`reel ${n}`, supported.REELS.includes(n), supported.REELS.includes(n) ? '' : firstError[n]);
  if (listed.REELS) { const extra = listed.REELS.filter((n) => !KNOWN.includes(n)); for (const n of extra) P(`reel ${n} (listed by the API)`, (supported.REELS || []).includes(n), (supported.REELS || []).includes(n) ? '' : firstError[n]); }
  for (const l of probe) say(`PROBE @${A.username} ${l}`);
  const top = (metric, breakdown, n = 5) => audience.filter((a) => a.metric === metric && a.breakdown === breakdown).sort((a, b) => b.value - a.value).slice(0, n).map((a) => `${a.k} ${a.value}`).join(', ');
  for (const [m, b] of [['follower_demographics', 'country'], ['follower_demographics', 'city'], ['reached_audience_demographics', 'country'], ['reached_audience_demographics', 'city']]) { const t = top(m, b); if (t) say(`Top ${b} (${m.split('_')[0]}): ${t}`); }
  const on = top('online_followers', 'hour_ist', 6); if (on) say(`Followers online, busiest IST hours: ${on}`);
}
}
if (media.length && !Object.values(supported).some((s) => s.length)) say('⚠ No insight metric could be read. The token probably lacks the “instagram_business_manage_insights” permission (or Instagram needs App Review for it). Followers and posts were still collected.');

// 5. token health. Instagram tokens last 60 days and a refresh issues a NEW token, so the new one is stored on the site (only the primary account can read it).
// Refresh when none is stored yet or the stored one is over 6 days old. The token itself is never printed.
let tokenNote = usedStored ? 'using the stored token' : 'using the GitHub secret token';
// A new key in the GitHub secret (the stored one was rejected, or this account has none yet) replaces the stored one at once, on the light runs too: the app's
// posted check reads only the stored one, and Instagram will not refresh a key younger than 24 h (24 Dec 2026: three keys were invalidated in one evening).
if (!usedStored && cookie && !DRY && TOKEN && String(A.username).toLowerCase() === CHANNEL_ACCOUNT[SLOT_CHANNEL[SLOT]]) {   // never another account's key
  const put = await fetch(SITE + '/api/perf/token?slot=' + SLOT, { method: 'PUT', headers: { 'Content-Type': 'application/json', 'X-Requested-With': 'reel', Cookie: cookie }, body: JSON.stringify({ token: TOKEN }) }).catch(() => null);
  tokenNote += put && put.ok ? ', now stored for the app' : `; ⚠ storing it for the app failed (${put ? 'HTTP ' + put.status : 'network'})`;
}
const ageDays = stored && stored.saved_at ? (Date.now() - Date.parse(stored.saved_at)) / 864e5 : Infinity;
if (!POST_CHECK && !has('--no-refresh') && (has('--refresh') || ageDays > 6)) {
  const r = await ig('/refresh_access_token', { grant_type: 'ig_refresh_token' });
  if (r.ok && r.json.access_token) {
    const days = r.json.expires_in ? Math.round(r.json.expires_in / 86400) : '?';
    if (DRY) tokenNote += `; a refresh would give a token valid ${days} days (dry run: not stored)`;
    else if (!cookie) tokenNote += '; refreshed but no site sign-in to store it';
    else {
      const put = await fetch(SITE + '/api/perf/token?slot=' + SLOT, { method: 'PUT', headers: { 'Content-Type': 'application/json', 'X-Requested-With': 'reel', Cookie: cookie }, body: JSON.stringify({ token: r.json.access_token }) });
      tokenNote += put.ok ? `; refreshed and stored (valid ${days} days)` : `; ⚠ refreshed (valid ${days} days) but storing it failed (HTTP ${put.status}), so the new token was lost; the current one still works`;
    }
  } else tokenNote += `; refresh not possible now: ${errText(r.error || {})} (normal for a token under 24 hours old)`;
}
say(`Token: ${tokenNote}`);

// 6. send everything to the site
const day = new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10); // IST day
const body = { day, at: new Date().toISOString(), snapshot: !MIDDAY, post_check: POST_CHECK, history: !RECENT, audience, insights, slot: SLOT, account: { username: A.username, followers: A.followers_count, follows: A.follows_count, media_count: A.media_count }, media };
if (DRY) { say(`Dry run: would send ${media.length} posts for ${day}. Nothing written.`); summary('### Instagram collector (dry run)\n\n```\n' + out.join('\n') + '\n```'); process.exit(0); }
if (!U || !P || !cookie) await die('BASIC_AUTH_USER / BASIC_AUTH_PASS are not set or not accepted, so the results cannot be saved to the site.');
const post = await fetch(SITE + '/api/perf/ingest', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Requested-With': 'reel', Cookie: cookie }, body: JSON.stringify(body) });
if (post.status === 501) await die('The site has no D1 database bound, so results cannot be stored. Give the Cloudflare token Account → D1 → Edit and redeploy.');
if (!post.ok) await die(`The site refused the data (HTTP ${post.status}).`);
say(`Saved to the site for ${day}: ${media.length} posts + the account snapshot.`);
if (RECENT) process.exit(0);
// 7. auto-mark (owner, 5 Nov 2026): every matched reel is marked uploaded at its post's real Instagram time, overwriting a hand-tapped time
let markedOk = false;
{
  const ids = {};
  for (const m of media) if (m.template_id && m.posted_at) { const at = new Date(m.posted_at).toISOString(); if (!ids[m.template_id] || at < ids[m.template_id]) ids[m.template_id] = at; }
  if (Object.keys(ids).length) {
    const r = await fetch(SITE + '/api/uploaded/import', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Requested-With': 'reel', Cookie: cookie }, body: JSON.stringify({ ids, force: true }) });
    markedOk = r.ok;
    say(r.ok ? `Marked posted from Instagram: ${Object.keys(ids).length} reels (at their Instagram time)` : `⚠ Marking reels posted failed (HTTP ${r.status})`);
  }
}
const trialHit = media.find((m) => m.trial) || null;
let trialMarked = false;
if (trialHit && cookie) {
  const r = await fetch(SITE + '/api/trial/hand', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Requested-With': 'reel', Cookie: cookie },
    body: JSON.stringify({ day: istDay(trialHit.posted_at), reel: trialToday.reel, ch: CHANNEL, first_line: trialToday.first_line, kind: trialToday.kind, why: trialToday.why,
      permalink: trialHit.permalink, media_id: String(trialHit.ig_id), posted_at: trialHit.posted_at }) }).catch(() => null);
  trialMarked = !!(r && r.ok);
  if (!trialMarked) say(`⚠ Marking the trial reel posted failed (HTTP ${r ? r.status : 'network'})`);
}
const repostHit = media.find((m) => m.repost) || null;
let repostMarked = false;
if (repostHit && cookie) {
  const r = await fetch(SITE + '/api/trial/hand', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Requested-With': 'reel', Cookie: cookie },
    body: JSON.stringify({ day: istDay(repostHit.posted_at) + '-r', reel: repostToday.reel, ch: CHANNEL, first_line: repostToday.first_line, kind: repostToday.kind || 'winner', why: repostToday.why,
      permalink: repostHit.permalink, media_id: String(repostHit.ig_id), posted_at: repostHit.posted_at }) }).catch(() => null);
  repostMarked = !!(r && r.ok);
  if (!repostMarked) say(`⚠ Marking the repost posted failed (HTTP ${r ? r.status : 'network'})`);
}
// 8. today's posting state for this channel (owner, 7 Nov 2026): sessions read these lines instead of asking the owner
if (POST_CHECK) {
  const IST = 5.5 * 3600e3, today = istDay(new Date(NOW).toISOString()), hm = (iso) => new Date(Date.parse(iso) + IST).toISOString().slice(11, 16);
  const cat = catalogue(), seen = new Set(), lines = [];
  for (const m of media.filter((x) => x.posted_at && istDay(x.posted_at) === today).sort((a, b) => a.posted_at.localeCompare(b.posted_at))) {
    if (m.template_id) seen.add(m.template_id);
    if (m.trial) { seen.add(trialToday.reel);   // a new reel made for the trial (kind experiment) is not also listed as NOT POSTED
      lines.push(`POSTED trial: ${trialToday.reel} at ${hm(m.posted_at)} IST (${trialMarked ? 'marked' : 'NOT marked'})`); continue; }
    if (m.repost) { seen.add(repostToday.reel);   // a trial idea sent out in the repost slot (kind experiment) is not also listed as NOT POSTED
      lines.push(`POSTED repost: ${repostToday.reel} at ${hm(m.posted_at)} IST (${repostMarked ? 'marked' : 'NOT marked'})`); continue; }
    lines.push(`POSTED ${CHANNEL}: ${m.template_id || 'unmatched post (' + (m.permalink || m.ig_id) + ')'} at ${hm(m.posted_at)} IST (${m.template_id ? (markedOk ? 'marked' : 'NOT marked') : 'no reel matched'})`);
  }
  const left = Object.values(cat).filter((x) => x.channel === CHANNEL && x.postOn === today && !x.hidden && !seen.has(x.name)).sort((a, b) => String(a.postAt).localeCompare(String(b.postAt)));
  // up already, on another day or before the latest posts read here: the app's own mark says so (28 Dec 2026: two queued re.toggle pieces went up in the night and read as overdue)
  let marks = {}; if (left.length) try { marks = (await (await fetch(SITE + '/api/uploaded', { headers: { Cookie: cookie } })).json()).ids || {}; } catch { /* no marks: the lines below as before */ }
  // a channel in a queue (queue_gap_min in design/auto-post.json) has no set times, so nothing there is ever overdue
  const queued = ((JSON.parse(readFileSync('design/auto-post.json', 'utf8')).channels || {})[CHANNEL] || {}).queue_gap_min > 0;
  for (const r of left) {
    if (marks[r.name]) { lines.push(`POSTED ${CHANNEL}: ${r.name} at ${istDay(marks[r.name])} ${hm(marks[r.name])} IST (marked)`); continue; }
    if (queued) { lines.push(`NOT POSTED ${CHANNEL} queue: ${r.name} (goes up in its turn once approved)`); continue; }
    const late = NOW > Date.parse(`${today}T${r.postAt || '23:59'}:00+05:30`) + 30 * 60e3;
    lines.push(`NOT POSTED ${CHANNEL} ${r.postAt || '?'}: ${r.name}${late ? ' (overdue)' : ' (not due yet)'}`);
  }
  if (trialToday && !trialHit) { const late = NOW > Date.parse(`${today}T${trialToday.clock}:00+05:30`) + 30 * 60e3;
    lines.push(`NOT POSTED trial ${trialToday.clock}: ${trialToday.reel}${late ? ' (overdue)' : ' (not due yet)'}`); }
  if (repostToday && !repostHit) { const late = NOW > Date.parse(`${today}T${repostToday.clock}:00+05:30`) + 30 * 60e3;
    lines.push(`NOT POSTED repost ${repostToday.clock}: ${repostToday.reel}${late ? ' (overdue)' : ' (not due yet)'}`); }
  if (!lines.length) lines.push(`POSTED ${CHANNEL}: nothing planned or posted today (${today})`);
  for (const l of lines) say(l);
}
await fetch(SITE + '/api/perf/alert?slot=' + SLOT, { method: 'DELETE', headers: { 'X-Requested-With': 'reel', Cookie: cookie } }).catch(() => {}); // a good run clears this account's banner
summary('### Instagram collector\n\n```\n' + out.join('\n') + '\n```');
