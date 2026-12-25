// The daily trial reel picker (client, 19 Dec 2026: "a trial reel on a daily basis on the web channel so that it goes to non-followers ... schedule it").
// Run by .github/workflows/trial-daily.yml at 19:00 IST. Picks today's (IST) trial reel and claims the day in the app (POST /api/trial/status queued):
//   1. design/trial-plan.json "queue" entry for today (reel + a fresh first line), if that reel has post text and was not trialled in repeatAfterDays;
//   2. else the web reel with the most views (the app's Instagram numbers, /api/perf) that was first posted minAgeDays+ ago, was not trialled in
//      repeatAfterDays (app rows + plan history) and has post text; it posts with its own caption.
// Writes reel, first_line, kind, why, posted_day (UTC day of the first post, for the Instagram-copy restore) to $GITHUB_OUTPUT.
//   node scripts/trial-pick.mjs                 pick + claim (exit 0 with skip=1 when today is already posted or running)
//   node scripts/trial-pick.mjs --list          print the ranked candidates and the queue ahead; claims nothing (a session reads this to write first lines)
//   node scripts/trial-pick.mjs --fail "<why>"  mark today's trial failed (the video could not be found), so the app shows "Post it by hand"
//   env: BASIC_AUTH_USER / BASIC_AUTH_PASS, SITE_BASE (default https://templates.aquariit.com), TRIAL_DAY (default today IST), REEL / FIRST_LINE (override)
import { readFileSync, appendFileSync } from 'node:fs';
import { chOf, CHANNEL_ACCOUNT } from './reel-match.mjs';

const args = process.argv.slice(2), has = (n) => args.includes(n), opt = (n, d) => { const i = args.indexOf(n); return i > -1 ? args[i + 1] : d; };
const SITE = (process.env.SITE_BASE || 'https://templates.aquariit.com').replace(/\/$/, '');
const DAY = String(process.env.TRIAL_DAY || '').trim() || new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10);
const PLAN = JSON.parse(readFileSync(new URL('../design/trial-plan.json', import.meta.url), 'utf8'));
const CAPS = JSON.parse(readFileSync(new URL('../templates/showreels/captions.json', import.meta.url), 'utf8'));
const CH = PLAN.channel || 'web', MIN_AGE = +(PLAN.minAgeDays ?? 14), REPEAT = +(PLAN.repeatAfterDays ?? 45);
const out = (k, v) => { if (process.env.GITHUB_OUTPUT) appendFileSync(process.env.GITHUB_OUTPUT, `${k}<<__EOF__\n${String(v ?? '')}\n__EOF__\n`); };
const daysBetween = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / 864e5);

let cookie = '';
const site = (path, init = {}) => fetch(SITE + path, { ...init, headers: { 'X-Requested-With': 'reel', Cookie: cookie, ...(init.body ? { 'Content-Type': 'application/json' } : {}) } });
const U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
if (!U || !P) { console.error('✗ BASIC_AUTH_USER / BASIC_AUTH_PASS are missing.'); process.exit(1); }
{ const l = await fetch(SITE + '/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: U, password: P }) });
  cookie = (l.headers.getSetCookie ? l.headers.getSetCookie() : []).map((c) => c.split(';')[0]).join('; ');
  if (l.status !== 303 || !cookie) { console.error(`✗ The site refused the sign-in (HTTP ${l.status}).`); process.exit(1); } }

if (has('--fail')) {
  const r = await site('/api/trial/status', { method: 'POST', body: JSON.stringify({ day: DAY, state: 'failed', error: String(opt('--fail', '') || 'Something went wrong.').slice(0, 400) }) });
  console.log(`[trial failed] ${opt('--fail', '')} (app HTTP ${r.status})`); process.exit(0);
}

// what was trialled lately: the app's rows + the plan's history (trials posted by hand before the slot)
let rows = [];
let appSays = 'no answer';
try { const r = await site('/api/trial'); appSays = 'HTTP ' + r.status; if (r.ok) { const j = await r.json(); rows = j.rows || []; appSays += ` · ${rows.length} rows · ${(j.queue || []).length} lined up`; } } catch { /* the plan history still counts */ }
const tried = [...rows.filter((r) => r.state === 'posted' || r.day === DAY), ...(PLAN.history || [])].map((r) => ({ reel: r.reel, day: r.day }));
const recentlyTried = (reel) => tried.some((t) => t.reel === reel && t.day !== DAY && daysBetween(t.day, DAY) < REPEAT);

// the app's Instagram numbers for this channel's account: per reel its first post day and best views
const perf = await site(`/api/perf?account=${encodeURIComponent(CHANNEL_ACCOUNT[CH])}&days=365`).then((r) => (r.ok ? r.json() : null)).catch(() => null);
const best = new Map();
for (const m of (perf && perf.media) || []) {
  const reel = m.template_id; if (!reel || !CAPS[reel] || chOf(reel, CAPS[reel]) !== CH) continue;
  const b = best.get(reel) || { reel, first: m.posted_at, id: m.ig_id, views: 0, reach: 0, watch: null, dur: m.duration_s };
  if (m.posted_at && (!b.first || m.posted_at <= b.first)) { b.first = m.posted_at; b.id = m.ig_id; }
  if ((m.views || 0) > b.views) Object.assign(b, { views: m.views || 0, reach: m.reach || 0, watch: m.watch_avg_ms, dur: m.duration_s });
  best.set(reel, b);
}
const captioned = (reel) => !!(CAPS[reel] && String(CAPS[reel].caption || '').trim()) && !(PLAN.unavailable && PLAN.unavailable[reel]);   // a reel whose video can't be fetched back is never picked
const ranked = [...best.values()].filter((b) => b.first && daysBetween(b.first.slice(0, 10), DAY) >= MIN_AGE && captioned(b.reel)).sort((a, b) => b.views - a.views);
const queue = (PLAN.queue || []).filter((q) => q && q.day >= DAY);

// --ahead N: the reels lined up for today and the next N days, one "AHEAD <reel> <ig_id> <first post day>" line each, so the morning run
// (trial-daily.yml mode=prepare) puts their videos back in the store and the client can watch each one in the app before it goes out
if (has('--ahead')) {
  const n = Math.max(0, Math.min(10, +opt('--ahead', '2') || 2)), last = new Date(Date.parse(DAY + 'T12:00:00Z') + n * 864e5).toISOString().slice(0, 10);
  // 22 Dec 2026 (client: two winner reposts a week from Thu 24, beside the daily trial): the reposts lined up in the window get their videos too
  const reposts = (PLAN.reposts || []).filter((q) => q && q.reel && q.day >= DAY && q.day <= last);
  for (const q of [...queue.filter((x) => x.day <= last), ...reposts]) { const b = best.get(q.reel); console.log(`AHEAD ${q.reel} ${(b && b.id) || '-'} ${b && b.first ? String(b.first).slice(0, 10) : '-'}`); }
  process.exit(0);
}
if (has('--list')) {
  console.log(`APP /api/trial: ${appSays}`);
  console.log(`TRIAL DAY ${DAY} · channel ${CH} · ${best.size} reels with numbers · min age ${MIN_AGE} d · no repeat within ${REPEAT} d`);
  for (const q of queue) console.log(`TRIAL QUEUE ${q.day} | ${q.reel} | ${q.kind || ''} | ${q.first_line || '(own caption)'}`);
  for (const q of (PLAN.reposts || []).filter((x) => x && x.day >= DAY)) console.log(`TRIAL REPOST ${q.day} ${q.at || ''} | ${q.reel} | ${q.first_line || '(own caption)'}`);
  ranked.slice(0, 30).forEach((b, i) => console.log(`TRIAL CANDIDATE ${i + 1} | ${b.reel} | views ${b.views} | reach ${b.reach} | watch ${b.watch ? (b.watch / 1000).toFixed(1) + ' s' : '?'} of ${b.dur ? (+b.dur).toFixed(1) + ' s' : '?'} | first ${String(b.first).slice(0, 10)} id ${b.id} | ${recentlyTried(b.reel) ? 'TRIED LATELY' : 'free'} | ${String(CAPS[b.reel].caption).split('\n')[0].slice(0, 90)}`));
  process.exit(0);
}

let pick = null;
const over = String(process.env.REEL || '').trim();
if (over) pick = { reel: over, first_line: String(process.env.FIRST_LINE || '').trim(), kind: 'winner', why: 'Picked by hand for today' };
const q = !pick && queue.find((x) => x.day === DAY);
if (q) { if (!captioned(q.reel)) console.log(`::warning::queue reel ${q.reel} has no post text; using the best free reel instead`);
  else if (recentlyTried(q.reel)) console.log(`::warning::queue reel ${q.reel} was trialled in the last ${REPEAT} days; using the best free reel instead`);
  else pick = { reel: q.reel, first_line: q.first_line || '', kind: q.kind || 'winner', why: q.why || '' }; }
if (!pick) { const b = ranked.find((x) => !recentlyTried(x.reel));
  if (b) pick = { reel: b.reel, first_line: '', kind: 'winner', why: `Best free web reel by views (${b.views.toLocaleString('en-US')} views, first posted ${String(b.first).slice(0, 10)}); no queue entry for today, so its own caption` }; }
if (!pick) { console.error('✗ No reel to trial today: the queue is empty and no web reel is old enough, captioned and free.');
  process.exit(1); }
if (!/^showreel-[a-z0-9-]{1,60}$/.test(pick.reel)) { console.error('✗ Bad reel name ' + pick.reel); process.exit(1); }

const b = best.get(pick.reel);
const claim = await site('/api/trial/status', { method: 'POST', body: JSON.stringify({ day: DAY, state: 'queued', reel: pick.reel, ch: CH, first_line: pick.first_line, kind: pick.kind, why: pick.why }) });
if (claim.status === 409) { const j = await claim.json().catch(() => ({})); console.log(`SKIP: ${j.message || 'today is already taken'}`); out('skip', '1'); process.exit(0); }
if (!claim.ok) { console.error(`✗ The app would not take today's trial (HTTP ${claim.status}).`); process.exit(1); }
console.log(`TRIAL PICK ${DAY}: ${pick.reel} (${pick.kind}) · ${pick.first_line ? 'first line: ' + pick.first_line : 'own caption'} · ${pick.why}`);
out('skip', '0'); out('reel', pick.reel); out('first_line', pick.first_line); out('kind', pick.kind); out('posted_day', b && b.first ? String(b.first).slice(0, 10) : ''); out('ig_id', b && b.id ? b.id : '');
