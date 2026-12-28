// Sign-in gate in front of the static assets (PWA-friendly: a login page + signed session cookie, no browser Basic-auth popup).
// Credentials live ONLY in Worker secrets, never in the repo: BASIC_AUTH_USER / BASIC_AUTH_PASS, plus an optional second account
// BASIC_AUTH_USER_2 / BASIC_AUTH_PASS_2 (either account can sign in). Fails closed if no account is configured.
// HTTP Basic headers are still accepted so scripts/CI can authenticate with curl --user.
import { sendPush, PUSH_HOST } from './push.js';
import { messages } from './messages.js';
import { onceClaim, onceMark, plannedTrial, isRepost, againFor } from './post-once.js';
import { uploadWatch, watchList, checkInstagram, checkYouTube } from './upload-watch.js';
import { numbersTick, recentTick, backlogTick, READS_SQL } from './numbers.js';
import { journeyApi, versionsOf, verLabel } from './journey.js';
import { lateTurn, lateRows, lateNotes, sendNotes } from './upload-late.js';
import { plan, NOTIFY_TYPES, istParts, fill, planToday } from './notify.js';
import SLOT_CONFIG from '../design/slots.json' with { type: 'json' };
import NOTIFY_POLICY from '../design/notify-policy.json' with { type: 'json' };
import APP_STATUS from '../design/app-status.json' with { type: 'json' };   // the 'Studio app' card on Today (client 18 Dec 2026): bugs, limits, go-aheads, the 30-day plan
import TOOL_POCS from '../design/tool-pocs.json' with { type: 'json' };
import AUTO_CONFIG from '../design/auto-post.json' with { type: 'json' };   // studio upload (client 23 Dec 2026: his approval releases each reel); design/auto-post.json
import SHORTS_WORDS from '../templates/studio/shorts.json' with { type: 'json' };   // only its backlog: the older web reels, one a day
import TRIAL_PLAN from '../design/trial-plan.json' with { type: 'json' };   // the daily trial reel (client 19 Dec 2026): Today > Trial reel, /api/trial   // "Tools we tried" (client 17 Dec 2026): one entry per outside tool or skill trial, kept by the kit thread   // the one notification plan (task 6)
import { comments } from './comments.js';
import { readComments } from './comments-read.js';
import { criticalList, setCritical, readItems, phones, triesCritical, keyCritical, dbBlocked, limitsTick, cleanupTick, storeApi, limitsApi, saveLimits } from './critical.js';

const COOKIE = 'aq_session', TTL = 60 * 60 * 24 * 30; // 30 days
// /tips/ (owner, 27 Oct 2026) is the one public page: the reels' fixes with live demos, static only (no data, no API calls)
const PUBLIC = (p) => p === '/login' || p === '/logout' || p === '/manifest.webmanifest' || p === '/sw.js' || p.startsWith('/icons/') || p === '/tips' || p === '/tips/' || p === '/tips/index.html' || p === '/privacy' || p === '/privacy/' || p === '/privacy/index.html' || /^\/(terms|data-deletion)(\/|\/index\.html)?$/.test(p);   // /privacy: the YouTube sign-in app's public privacy page (Google needs one to publish the app, 23 Dec 2026); /terms and /data-deletion: Meta asks for both before the Instagram app can go Live (24 Dec 2026)
const enc = new TextEncoder();

const b64u = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const unb64u = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/') + '='.repeat((4 - (s.length % 4)) % 4)), (c) => c.charCodeAt(0));

async function safeEqual(a, b) {
  const [x, y] = await Promise.all([crypto.subtle.digest('SHA-256', enc.encode(a)), crypto.subtle.digest('SHA-256', enc.encode(b))]);
  const A = new Uint8Array(x), B = new Uint8Array(y);
  let d = 0;
  for (let i = 0; i < A.length; i++) d |= A[i] ^ B[i];
  return d === 0;
}
// Accounts: index 0 = primary, 1 = optional second. Each session cookie remembers which account signed in, and is signed with a key
// derived from THAT account's credentials, so changing one account's password signs out only that account.
const accounts = (env) => [[env.BASIC_AUTH_USER, env.BASIC_AUTH_PASS], [env.BASIC_AUTH_USER_2, env.BASIC_AUTH_PASS_2]]
  .map(([u, p], i) => ({ i, u, p })).filter((a) => a.u && a.p);
// username is case-insensitive (phones love capital letters), the password is exact. Every account is always compared (no early exit).
async function matchAccount(user, pass, env) {
  let hit = -1;
  for (const a of accounts(env)) {
    const ok = ((await safeEqual(String(user).trim().toLowerCase(), a.u.trim().toLowerCase())) & (await safeEqual(String(pass), a.p))) === 1;
    if (ok && hit < 0) hit = a.i;
  }
  return hit;
}
async function sessionKey(env, idx) {
  const a = accounts(env).find((x) => x.i === idx);
  if (!a) return null;
  const raw = await crypto.subtle.digest('SHA-256', enc.encode(`${a.u}\n${a.p}\naquarii-session-v1`));
  return crypto.subtle.importKey('raw', raw, { name: 'HMAC', hash: 'SHA-256' }, false, ['sign', 'verify']);
}
async function makeSession(env, idx) {
  const exp = Math.floor(Date.now() / 1000) + TTL, msg = idx === 0 ? String(exp) : `${idx}.${exp}`;
  const sig = b64u(await crypto.subtle.sign('HMAC', await sessionKey(env, idx), enc.encode(msg)));
  return idx === 0 ? `v1.${exp}.${sig}` : `v2.${idx}.${exp}.${sig}`; // v1 = primary account (the format already issued), v2 = other accounts
}
async function validSession(env, value) {
  const m = /^v1\.(\d+)\.([\w-]+)$/.exec(value || '') || /^v2\.(\d+)\.(\d+)\.([\w-]+)$/.exec(value || '');
  if (!m) return false;
  const v2 = value.startsWith('v2.'), idx = v2 ? +m[1] : 0, exp = v2 ? +m[2] : +m[1], sig = v2 ? m[3] : m[2];
  if (exp < Date.now() / 1000) return false;
  try { const k = await sessionKey(env, idx); return !!k && (await crypto.subtle.verify('HMAC', k, unb64u(sig), enc.encode(v2 ? `${idx}.${exp}` : String(exp)))); } catch { return false; }
}
function cookieOf(request) {
  const m = new RegExp(`(?:^|;\\s*)${COOKIE}=([^;]+)`).exec(request.headers.get('Cookie') || '');
  return m ? m[1] : '';
}
function basicOf(request) {
  const m = /^Basic\s+(.+)$/i.exec(request.headers.get('Authorization') || '');
  if (!m) return null;
  try {
    const text = new TextDecoder().decode(Uint8Array.from(atob(m[1]), (c) => c.charCodeAt(0)));
    const i = text.indexOf(':');
    return i < 0 ? null : { user: text.slice(0, i), pass: text.slice(i + 1) };
  } catch { return null; }
}
// Only the primary account (BASIC_AUTH_USER): used for the one thing that must not be visible to the optional second account, the stored Instagram token.
async function isPrimary(request, env) {
  const c = cookieOf(request);
  if (c.startsWith('v1.') && (await validSession(env, c))) return true; // v1 sessions are the primary account's
  const b = basicOf(request);
  return !!b && (await matchAccount(b.user, b.pass, env)) === 0;
}
async function authed(request, env) {
  if (await validSession(env, cookieOf(request))) return true;
  const b = basicOf(request);
  return !!b && (await matchAccount(b.user, b.pass, env)) >= 0;
}

// Everything that posts, stops a post, or touches the Instagram / YouTube keys needs the main sign-in (25 Dec 2026). Reading stays open to the second one.
export const mainOnly = (method, p) => p === '/yt/connect' || p === '/yt/callback' || (method !== 'GET' && method !== 'HEAD' && /^\/api\/(post|auto|trial|uploaded|shorts|perf|yt|comments|messages)(\/|$)/.test(p));

// Wrong passwords are slowed per network, never locked (25 Dec 2026): TRY_FREE tries, then one every TRY_GAP_MS until a right one or an hour of quiet.
// A try is counted before the password is checked, so a burst of parallel tries cannot slip through; a try that is refused does not lengthen the wait.
// Signed-in devices never come here. If the database is unavailable the same count is kept in this Worker's memory.
export const TRY_FREE = 10, TRY_GAP_MS = 30e3, TRY_QUIET_MS = 3600e3;
let tryReady = false; const tryMem = new Map();
async function tryKey(request) {
  const ip = request.headers.get('CF-Connecting-IP') || 'none', v6 = ip.includes(':') ? ip.split(':').slice(0, 4).join(':') : ip;   // one home or phone network = one /64
  return b64u(await crypto.subtle.digest('SHA-256', enc.encode('aquarii-try-v1\n' + v6))).slice(0, 22);   // the address itself is not stored
}
function tryMemory(k, now) {
  if (tryMem.size > 5000) tryMem.clear();
  const r = tryMem.get(k), n = r && now - r.at < TRY_QUIET_MS ? r.n : 0;
  if (n >= TRY_FREE && now - r.at < TRY_GAP_MS) return Math.ceil((TRY_GAP_MS - (now - r.at)) / 1e3);
  tryMem.set(k, { n: n + 1, at: now }); return 0;
}
// 0 = go ahead (counted), else the seconds to wait
async function tryTake(env, k, now = Date.now()) {
  if (!env.DB) return tryMemory(k, now);
  try {
    if (!tryReady) { await env.DB.prepare('CREATE TABLE IF NOT EXISTS sign_try (k TEXT PRIMARY KEY, n INTEGER NOT NULL, at INTEGER NOT NULL)').run(); tryReady = true; }
    const r = await env.DB.prepare('INSERT INTO sign_try (k, n, at) VALUES (?1, 1, ?2) ON CONFLICT(k) DO UPDATE SET n = CASE WHEN sign_try.at < ?3 THEN 1 ELSE sign_try.n + 1 END, at = ?2 WHERE sign_try.n < ?4 OR sign_try.at <= ?5')
      .bind(k, now, now - TRY_QUIET_MS, TRY_FREE, now - TRY_GAP_MS).run();
    if (r && r.meta && r.meta.changes) return 0;
    const row = await env.DB.prepare('SELECT at FROM sign_try WHERE k = ?1').bind(k).first();
    return Math.max(1, Math.ceil((TRY_GAP_MS - (now - (row ? row.at : now))) / 1e3));
  } catch { tryReady = false; return tryMemory(k, now); }
}
async function tryClear(env, k, now = Date.now()) {
  tryMem.delete(k);
  try { if (env.DB) await env.DB.prepare('DELETE FROM sign_try WHERE k = ?1 OR at < ?2').bind(k, now - TRY_QUIET_MS).run(); } catch { /* it runs out by itself */ }
}
const tryWait = (s) => `Too many wrong tries. Wait ${s} second${s === 1 ? '' : 's'}, then try again.`;

// the read-only reel key: constant-time compare, fails closed when the secret is unset or empty
async function readKeyOk(request, env) {
  const key = typeof env.REELS_READ_KEY === 'string' ? env.REELS_READ_KEY.trim() : '';
  const m = /^Bearer\s+(\S+)\s*$/i.exec(request.headers.get('Authorization') || '');
  if (!key || !m) return false;
  return safeEqual(m[1], key);
}

const safeNext = (n) => (typeof n === 'string' && n.startsWith('/') && !n.startsWith('//') && !n.startsWith('/login') && !n.startsWith('/logout') && !/[\\\r\n]/.test(n) ? n : '/');
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const noStore = { 'Cache-Control': 'no-store' };

function loginPage(next, error) {
  return `<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Sign in · Aquarii Templates</title>
<meta name="theme-color" content="#0b2a3a"><meta name="robots" content="noindex">
<link rel="manifest" href="/manifest.webmanifest"><link rel="icon" href="/icons/icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<style>
:root{--bg:#0b2a3a;--bg2:#05131b;--ink:#eee8da;--mute:#9db3bd;--accent:#2ee6c5;--err:#ff8a7a;--field:#10384c}
*{box-sizing:border-box}
body{margin:0;min-height:100vh;min-height:100dvh;display:grid;place-items:center;padding:max(24px,env(safe-area-inset-top)) 22px max(24px,env(safe-area-inset-bottom));
 background:radial-gradient(circle at 50% 0,#14566b,var(--bg) 45%,var(--bg2));color:var(--ink);font:400 17px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
main{width:min(400px,100%)}
.logo{width:64px;height:64px;border-radius:18px;margin:0 auto 18px;display:block}
h1{font:700 1.7rem/1.1 "Iowan Old Style","Palatino Linotype",Georgia,serif;text-align:center;margin:0 0 6px;letter-spacing:-.02em}
p.s{text-align:center;color:var(--mute);margin:0 0 24px;font-size:.95rem}
form{display:grid;gap:14px}
label{display:grid;gap:6px;font:700 .72rem ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
input{font:400 17px system-ui;min-height:52px;padding:0 16px;border-radius:14px;border:1.5px solid #24526a;background:var(--field);color:var(--ink);width:100%}
input:focus{outline:3px solid var(--accent);outline-offset:1px;border-color:var(--accent)}
button{min-height:54px;margin-top:6px;border:0;border-radius:16px;background:linear-gradient(90deg,#2ee6c5,#c6ff3d);color:#042;font:800 1.05rem system-ui;cursor:pointer}
button:active{transform:translateY(1px)}
.err{background:rgba(255,138,122,.14);border:1px solid var(--err);color:var(--err);padding:10px 14px;border-radius:12px;font-size:.92rem;text-align:center}
small{display:block;text-align:center;color:var(--mute);margin-top:18px;font-size:.82rem}
</style></head><body><main>
<img class="logo" src="/icons/icon.svg" alt="">
<h1>Aquarii Templates</h1><p class="s">Sign in to continue</p>
<form method="post" action="/login">
${error ? `<div class="err" role="alert">${esc(error)}</div>` : ''}
<input type="hidden" name="next" value="${esc(next)}">
<label>Username<input name="username" type="text" autocomplete="username" autocapitalize="none" autocorrect="off" spellcheck="false" enterkeyhint="next" required autofocus></label>
<label>Password<input name="password" type="password" autocomplete="current-password" enterkeyhint="go" required></label>
<button type="submit">Sign in</button>
</form>
<small>You'll stay signed in on this device for 30 days.</small>
</main></body></html>`;
}

const html = (body, status = 200) => new Response(body, { status, headers: { 'Content-Type': 'text/html; charset=utf-8', ...noStore } });
const go = (location, extra = {}) => new Response(null, { status: 303, headers: { Location: location, ...noStore, ...extra } });

// ---- Instagram performance in D1 (same "DB" binding): daily account snapshots and per-reel metrics. Written once a day by the collector
// (it signs in like any client and POSTs /api/perf/ingest), read by /performance/. Without the binding the API answers 501. ----
// "are the tables there" flags (perfReady, reviewReady, ...): a plain true once a request has finished creating them, never a shared pending promise.
// On Workers a promise belongs to the request that made it: when that request ended early, every later request awaiting it failed (live 23 Dec 2026:
// /api/review, /api/auto answered 503 "db-unavailable"). CREATE ... IF NOT EXISTS is safe to run twice. Test: scripts/qa/db-ready-test.mjs
let perfReady = false;
async function perfDb(env) {
  if (!env.DB) return null;
  if (!perfReady) { await env.DB.batch([
    env.DB.prepare('CREATE TABLE IF NOT EXISTS ig_account (day TEXT PRIMARY KEY, username TEXT, followers INTEGER, follows INTEGER, media_count INTEGER)'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS ig_media (ig_id TEXT PRIMARY KEY, template_id TEXT, permalink TEXT, posted_at TEXT, caption TEXT, kind TEXT, duration_s REAL)'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS ig_metrics (ig_id TEXT NOT NULL, day TEXT NOT NULL, views INTEGER, reach INTEGER, likes INTEGER, comments INTEGER, saves INTEGER, shares INTEGER, watch_avg_ms INTEGER, watch_total_ms INTEGER, PRIMARY KEY (ig_id, day))'),
    env.DB.prepare('CREATE INDEX IF NOT EXISTS ig_metrics_day ON ig_metrics (day)'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS ig_token (id INTEGER PRIMARY KEY CHECK (id = 1), token TEXT NOT NULL, saved_at TEXT NOT NULL)'),
    // more than one account (owner, 21 Oct 2026: a second account for the audit): per-account snapshots and token slots 2+; slot 1 stays in ig_token
    env.DB.prepare('CREATE TABLE IF NOT EXISTS ig_accounts (day TEXT NOT NULL, username TEXT NOT NULL, followers INTEGER, follows INTEGER, media_count INTEGER, PRIMARY KEY (day, username))'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS ig_tokens (slot INTEGER PRIMARY KEY CHECK (slot BETWEEN 2 AND 9), token TEXT NOT NULL, saved_at TEXT NOT NULL)'),
    // collector failures shown as a banner in the app (owner, 31 Oct 2026: GitHub issues go unseen); one row per account slot, cleared on the next good run
    env.DB.prepare('CREATE TABLE IF NOT EXISTS ig_alerts (slot INTEGER PRIMARY KEY CHECK (slot BETWEEN 1 AND 9), secret TEXT NOT NULL, message TEXT NOT NULL, at TEXT NOT NULL)'),
    // audience and early signals (owner, 5 Nov 2026): one row per reel per collect run (nightly + 12:30 IST), audience breakdowns and daily account insights
    env.DB.prepare('CREATE TABLE IF NOT EXISTS ig_media_runs (ig_id TEXT NOT NULL, at TEXT NOT NULL, views INTEGER, reach INTEGER, saves INTEGER, shares INTEGER, watch_avg_ms INTEGER, follows INTEGER, profile_visits INTEGER, profile_activity INTEGER, extra TEXT, PRIMARY KEY (ig_id, at))'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS ig_audience (day TEXT NOT NULL, username TEXT NOT NULL, metric TEXT NOT NULL, breakdown TEXT NOT NULL, k TEXT NOT NULL, value INTEGER, PRIMARY KEY (day, username, metric, breakdown, k))'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS ig_insights_day (day TEXT NOT NULL, username TEXT NOT NULL, metric TEXT NOT NULL, value INTEGER, PRIMARY KEY (day, username, metric))'),
    env.DB.prepare(READS_SQL), env.DB.prepare(STAMP_SQL),
  ]).then(() => env.DB.prepare('ALTER TABLE ig_media ADD COLUMN username TEXT').run().catch(() => {}))
    .then(() => env.DB.prepare('ALTER TABLE ig_media ADD COLUMN shared INTEGER').run().catch(() => {}))   // already there after the first run
    // 25 Dec 2026: the database may read 5 million rows a day, and a scan counts every row it passes. Test: scripts/qa/perf-reads-test.mjs
    .then(() => env.DB.batch([env.DB.prepare('CREATE INDEX IF NOT EXISTS ig_media_user ON ig_media (username, posted_at)'), env.DB.prepare('CREATE INDEX IF NOT EXISTS ig_audience_user ON ig_audience (username, day)'),
      env.DB.prepare('CREATE INDEX IF NOT EXISTS ig_media_posted ON ig_media (posted_at)'), env.DB.prepare('CREATE INDEX IF NOT EXISTS ig_accounts_user ON ig_accounts (username, day)')]));
    perfReady = true; }
  return env.DB;
}
const DAY_RE = /^\d{4}-\d{2}-\d{2}$/;
const nInt = (v) => (v == null || v === '' || !Number.isFinite(+v) ? null : Math.max(0, Math.min(2e9, Math.round(+v))));
const nStr = (v, n) => (typeof v === 'string' ? v.slice(0, n) : null);
// per post its newest reading only (2 looks: the newest can be a post check without the rate), never every reading it ever had
export const SKIP_SQL = `SELECT m.ig_id, COALESCE((SELECT CASE WHEN extra LIKE '%reels_skip_rate%' THEN extra END FROM ig_media_runs WHERE ig_id = m.ig_id ORDER BY at DESC LIMIT 1),
  (SELECT CASE WHEN extra LIKE '%reels_skip_rate%' THEN extra END FROM ig_media_runs WHERE ig_id = m.ig_id ORDER BY at DESC LIMIT 1 OFFSET 1)) AS extra FROM ig_media m WHERE m.username = ?1`;
// CROSS JOIN keeps the order: this account's posts first, then each post's own rows by key
export const RUNS_SQL = 'SELECT r.ig_id, r.at, r.reach, r.views, r.saves, r.shares, r.watch_avg_ms, r.follows, r.profile_visits, r.extra FROM ig_media m CROSS JOIN ig_media_runs r ON r.ig_id = m.ig_id AND r.at >= ?2 WHERE m.username = ?1 ORDER BY r.at';
// every account's name, one index step each (a plain DISTINCT reads every row of every day)
export const NAMES_SQL = 'WITH RECURSIVE n(username) AS (SELECT MIN(username) FROM ig_accounts UNION ALL SELECT (SELECT MIN(a.username) FROM ig_accounts a WHERE a.username > n.username) FROM n WHERE n.username IS NOT NULL) SELECT username FROM n WHERE username IS NOT NULL';
// views after one full day (the first reading 22 to 40 hours after posting): one index step per post, posts of the last 60 days. For the Library's Trials view (26 Dec 2026)
export const DAY1_SQL = `SELECT m.ig_id, (SELECT r.views FROM ig_media_runs r WHERE r.ig_id = m.ig_id AND r.at >= strftime('%Y-%m-%dT%H:%M:%S', substr(m.posted_at, 1, 19), '+22 hours')
  AND r.at < strftime('%Y-%m-%dT%H:%M:%S', substr(m.posted_at, 1, 19), '+40 hours') ORDER BY r.at LIMIT 1) AS v FROM ig_media m WHERE m.username = ?1 AND m.posted_at >= ?2`;
export const DAILY_SQL = 'SELECT x.ig_id, x.day, x.reach FROM ig_media m CROSS JOIN ig_metrics x ON x.ig_id = m.ig_id AND x.day >= ?2 WHERE m.username = ?1 ORDER BY x.day';
// Ready-made answers (client, 26 Dec 2026: "close the caching part"). The numbers change only when a read is saved, so each answer is built once and kept in
// the private store under cache/. Every save raises that account's stamp in the same batch as its last rows; a kept answer counts only while its stamp and its
// UTC day still match, so an old copy can never pass as current. One row read instead of hundreds or thousands. Test: scripts/qa/number-copies-test.mjs
const STAMP_SQL = 'CREATE TABLE IF NOT EXISTS num_stamp (k TEXT PRIMARY KEY, n INTEGER NOT NULL)';
// when the newest reels were last refreshed (the hourly read of the last 48 hours), beside the time of the last full read
const recentAt = (db, k) => db.prepare('INSERT INTO num_stamp (k, n) VALUES (?1, ?2) ON CONFLICT(k) DO UPDATE SET n = excluded.n').bind('recent:' + k, Date.now());
const isoOf = (n) => (n ? new Date(n).toISOString() : null);
const bump = (db, k) => db.prepare('INSERT INTO num_stamp (k, n) VALUES (?1, 1) ON CONFLICT(k) DO UPDATE SET n = n + 1').bind(k);
async function kept(env, db, k, name, build) {
  const file = `cache/${name}.json`, day = new Date().toISOString().slice(0, 10), send = (t) => new Response(t, { headers: jsonHeaders });
  // the stamp is read BEFORE the build: a save that lands meanwhile makes this copy old, never the other way round
  const n = (await db.prepare('SELECT n FROM num_stamp WHERE k = ?1').bind(k).first())?.n ?? 0, want = `${n}/${day}`;
  if (env.REELS) { try { const o = await env.REELS.get(file); if (o && o.customMetadata && o.customMetadata.stamp === want) return send(await o.text()); } catch { /* build it */ } }
  const text = JSON.stringify(await build());
  if (env.REELS) { try { await env.REELS.put(file, text, { httpMetadata: { contentType: 'application/json' }, customMetadata: { stamp: want } }); } catch { /* the next request builds it again */ } }
  return send(text);
}
const PERF_DAYS = [7, 30, 60, 90, 365];   // what our own pages and scripts ask for; any other span is built fresh
async function perfApi(request, env, p, url) {
  let db;
  try { db = await perfDb(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  if (p === '/api/perf/token') { // the refreshed Instagram token, kept so the daily collector can keep itself alive (a GitHub secret cannot be rewritten by a workflow)
    if (!(await isPrimary(request, env))) return jres({ error: 'forbidden' }, 403);
    const slot = Math.max(1, Math.min(9, Math.round(+url.searchParams.get('slot')) || 1));
    if (request.method === 'GET') {
      const row = slot === 1 ? await db.prepare('SELECT token, saved_at FROM ig_token WHERE id = 1').first() : await db.prepare('SELECT token, saved_at FROM ig_tokens WHERE slot = ?1').bind(slot).first();
      return jres(row ? { token: row.token, saved_at: row.saved_at } : { token: null });
    }
    if (request.method === 'PUT') {
      if (request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403);
      let b = null; try { b = await request.json(); } catch { /* handled below */ }
      if (!b || typeof b.token !== 'string' || b.token.length < 20 || b.token.length > 600 || /\s/.test(b.token)) return jres({ error: 'bad-request' }, 400);
      if (slot === 1) await db.prepare('INSERT INTO ig_token (id, token, saved_at) VALUES (1, ?1, ?2) ON CONFLICT(id) DO UPDATE SET token = excluded.token, saved_at = excluded.saved_at').bind(b.token, new Date().toISOString()).run();
      else await db.prepare('INSERT INTO ig_tokens (slot, token, saved_at) VALUES (?1, ?2, ?3) ON CONFLICT(slot) DO UPDATE SET token = excluded.token, saved_at = excluded.saved_at').bind(slot, b.token, new Date().toISOString()).run();
      return jres({ ok: true });
    }
    return jres({ error: 'bad-request' }, 400);
  }
  if (p === '/api/perf/alert') { // the collector reports a failing account (PUT) or clears it after a good run (DELETE)
    if (!(await isPrimary(request, env)) || request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403);
    const slot = Math.max(1, Math.min(9, Math.round(+url.searchParams.get('slot')) || 1));
    if (request.method === 'DELETE') { await db.prepare('DELETE FROM ig_alerts WHERE slot = ?1').bind(slot).run(); return jres({ ok: true }); }
    if (request.method === 'PUT') {
      let b = null; try { b = await request.json(); } catch { /* handled below */ }
      const secret = b && nStr(b.secret, 40), message = b && nStr(b.message, 400);
      if (!secret || !/^INSTAGRAM_TOKEN(_\d)?$|^BASIC_AUTH|^SITE$/.test(secret) || !message) return jres({ error: 'bad-request' }, 400);
      await db.prepare('INSERT INTO ig_alerts (slot, secret, message, at) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(slot) DO UPDATE SET secret = excluded.secret, message = excluded.message, at = excluded.at')
        .bind(slot, secret, message, new Date().toISOString()).run();
      return jres({ ok: true });
    }
    return jres({ error: 'bad-request' }, 400);
  }
  if (request.method === 'GET' && p === '/api/perf/status') { // for the app's banner: open alerts and the last day each account was saved
    const alerts = await db.prepare('SELECT slot, secret, message, at FROM ig_alerts ORDER BY slot').all();
    const last = await db.prepare('SELECT username, MAX(day) AS day FROM ig_accounts GROUP BY username').all();
    return jres({ alerts: alerts.results || [], last: last.results || [] });
  }
  if (request.method === 'GET' && p === '/api/perf') {
    const days = Math.max(7, Math.min(365, Math.round(+url.searchParams.get('days')) || 90));
    const who = nStr(url.searchParams.get('account'), 60);
    const extra = url.searchParams.get('extra') === '1', build = async () => {
    const acc = who ? await db.prepare('SELECT day, username, followers, follows, media_count FROM ig_accounts WHERE username = ?2 ORDER BY day DESC LIMIT ?1').bind(days, who).all()
      : await db.prepare('SELECT day, username, followers, follows, media_count FROM ig_account ORDER BY day DESC LIMIT ?1').bind(days).all();
    const names = await db.prepare(NAMES_SQL).all();
    const media = await db.prepare(`SELECT m.ig_id, m.username, m.template_id, m.permalink, m.posted_at, m.caption, m.kind, m.duration_s, m.shared, x.day AS metrics_day,
      x.views, x.reach, x.likes, x.comments, x.saves, x.shares, x.watch_avg_ms, x.watch_total_ms
      FROM ig_media m LEFT JOIN ig_metrics x ON x.ig_id = m.ig_id AND x.day = (SELECT MAX(day) FROM ig_metrics WHERE ig_id = m.ig_id)
      WHERE ${who ? 'm.username = ?1' : '(m.username IS NULL OR m.username = (SELECT username FROM ig_account ORDER BY day DESC LIMIT 1))'}
      ORDER BY m.posted_at DESC LIMIT 400`).bind(...(who ? [who] : [])).all();
    const last = await db.prepare('SELECT MAX(day) AS d FROM ig_metrics').first(), rd = who ? await db.prepare('SELECT at FROM ig_reads WHERE username = ?1').bind(who).first() : null;
    // the share that left in the first 3 seconds, from each post's latest reading that has it (the Library's "Fewest left early", client 25 Dec 2026)
    if (who) { const sk = {}; for (const r of ((await db.prepare(SKIP_SQL).bind(who).all()).results || [])) { try { const v = JSON.parse(r.extra).reels_skip_rate; if (typeof v === 'number') sk[r.ig_id] = Math.round((v <= 1 ? v * 100 : v) * 10) / 10; } catch { /* cut short */ } }
      for (const m of media.results || []) m.skip_pct = sk[m.ig_id] ?? null;
      const d1 = Object.fromEntries(((await db.prepare(DAY1_SQL).bind(who, new Date(Date.now() - 60 * 864e5).toISOString().slice(0, 10)).all()).results || []).map((r) => [r.ig_id, r.v])); for (const m of media.results || []) m.day1 = d1[m.ig_id] ?? null; }
    const outp = { account: (acc.results || []).reverse(), accounts: (names.results || []).map((r) => r.username), media: media.results || [], updated: (last && last.d) || null, read_at: (rd && rd.at) || null, recent_at: who ? isoOf((await db.prepare('SELECT n FROM num_stamp WHERE k = ?1').bind('recent:ig:' + who).first())?.n) : null };
    if (who && extra) { // for scripts/audit-numbers.mjs: per-run readings (and the older daily rows), latest audience, daily insights
      const since = new Date(Date.now() - days * 864e5).toISOString();
      const runs = await db.prepare(RUNS_SQL).bind(who, since).all();
      const daily = await db.prepare(DAILY_SQL).bind(who, since.slice(0, 10)).all();
      const aday = await db.prepare('SELECT MAX(day) AS d FROM ig_audience WHERE username = ?1').bind(who).first();
      const aud = aday && aday.d ? await db.prepare('SELECT metric, breakdown, k, value FROM ig_audience WHERE username = ?1 AND day = ?2').bind(who, aday.d).all() : { results: [] };
      const ins = await db.prepare('SELECT day, metric, value FROM ig_insights_day WHERE username = ?1 AND day >= ?2 ORDER BY day').bind(who, since.slice(0, 10)).all();
      Object.assign(outp, { runs: runs.results || [], daily: daily.results || [], audience: { day: (aday && aday.d) || null, rows: aud.results || [] }, insights: ins.results || [] });
    }
    return outp; };
    return who && /^[\w.]{1,30}$/.test(who) && PERF_DAYS.includes(days) ? kept(env, db, 'ig:' + who, `perf-${who}-${days}${extra ? '-extra' : ''}`, build) : jres(await build());
  }
  if (request.method === 'POST' && p === '/api/perf/ingest') {
    if (request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403); // simple cross-site requests cannot set this header
    let b = null;
    try { b = await request.json(); } catch { /* handled below */ }
    if (!b || typeof b !== 'object') return jres({ error: 'bad-request' }, 400);
    const day = typeof b.day === 'string' && DAY_RE.test(b.day) ? b.day : new Date().toISOString().slice(0, 10);
    const st = [];
    const a = b.account;
    const slot = Math.max(1, Math.min(9, Math.round(+b.slot) || 1)), uname = a && typeof a === 'object' ? nStr(a.username, 60) : null;
    const snap = b.snapshot !== false; // the 12:30 IST run keeps the nightly follower snapshot of the day
    const at = typeof b.at === 'string' && /^\d{4}-\d{2}-\d{2}T[\d:.]+Z$/.test(b.at) ? b.at : new Date().toISOString();
    if (a && typeof a === 'object' && slot === 1 && snap) st.push(db.prepare('INSERT INTO ig_account (day, username, followers, follows, media_count) VALUES (?1, ?2, ?3, ?4, ?5) ON CONFLICT(day) DO UPDATE SET username = COALESCE(excluded.username, username), followers = COALESCE(excluded.followers, followers), follows = COALESCE(excluded.follows, follows), media_count = COALESCE(excluded.media_count, media_count)')
      .bind(day, nStr(a.username, 60), nInt(a.followers), nInt(a.follows), nInt(a.media_count)));
    if (uname && snap) st.push(db.prepare('INSERT INTO ig_accounts (day, username, followers, follows, media_count) VALUES (?1, ?2, ?3, ?4, ?5) ON CONFLICT(day, username) DO UPDATE SET followers = excluded.followers, follows = excluded.follows, media_count = excluded.media_count')
      .bind(day, uname, nInt(a.followers), nInt(a.follows), nInt(a.media_count)));
    const list = Array.isArray(b.media) ? b.media.slice(0, 400) : [];
    for (const m of list) {
      if (!m || typeof m.ig_id !== 'string' || !/^\d{5,30}$/.test(m.ig_id)) continue;
      const tid = typeof m.template_id === 'string' && ID_RE.test(m.template_id) ? m.template_id : null;
      st.push(db.prepare('INSERT INTO ig_media (ig_id, template_id, permalink, posted_at, caption, kind, duration_s) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7) ON CONFLICT(ig_id) DO UPDATE SET template_id = COALESCE(excluded.template_id, template_id), permalink = COALESCE(excluded.permalink, permalink), posted_at = COALESCE(excluded.posted_at, posted_at), caption = COALESCE(excluded.caption, caption), kind = COALESCE(excluded.kind, kind), duration_s = COALESCE(excluded.duration_s, duration_s)')
        .bind(m.ig_id, tid, nStr(m.permalink, 300), nStr(m.posted_at, 40), nStr(m.caption, 600), nStr(m.kind, 30), Number.isFinite(+m.duration_s) ? +m.duration_s : null));
      if (uname) st.push(db.prepare('UPDATE ig_media SET username = ?2 WHERE ig_id = ?1').bind(m.ig_id, uname));
      if (typeof m.shared === 'boolean') st.push(db.prepare('UPDATE ig_media SET shared = ?2 WHERE ig_id = ?1').bind(m.ig_id, m.shared ? 1 : 0));
      const x = m.metrics;
      if (x && typeof x === 'object') st.push(db.prepare('INSERT INTO ig_metrics (ig_id, day, views, reach, likes, comments, saves, shares, watch_avg_ms, watch_total_ms) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10) ON CONFLICT(ig_id, day) DO UPDATE SET views = excluded.views, reach = excluded.reach, likes = excluded.likes, comments = excluded.comments, saves = excluded.saves, shares = excluded.shares, watch_avg_ms = excluded.watch_avg_ms, watch_total_ms = excluded.watch_total_ms')
        .bind(m.ig_id, day, nInt(x.views), nInt(x.reach), nInt(x.likes), nInt(x.comments), nInt(x.saves), nInt(x.shares), nInt(x.watch_avg_ms), nInt(x.watch_total_ms)));
      if (b.history !== false && x && typeof x === 'object' && x.reach != null) { let ex = null; try { ex = x.extra && typeof x.extra === 'object' && Object.keys(x.extra).length ? JSON.stringify(x.extra).slice(0, 600) : null; } catch { /* none */ }
        st.push(db.prepare('INSERT OR REPLACE INTO ig_media_runs (ig_id, at, views, reach, saves, shares, watch_avg_ms, follows, profile_visits, profile_activity, extra) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11)')
          .bind(m.ig_id, at, nInt(x.views), nInt(x.reach), nInt(x.saves), nInt(x.shares), nInt(x.watch_avg_ms), nInt(x.follows), nInt(x.profile_visits), nInt(x.profile_activity), ex)); }
    }
    if (uname) {
      const okS = (v) => typeof v === 'string' && /^[a-z_]{3,40}$/.test(v);
      for (const r of (Array.isArray(b.audience) ? b.audience.slice(0, 400) : [])) if (r && okS(r.metric) && okS(r.breakdown) && typeof r.k === 'string' && r.k)
        st.push(db.prepare('INSERT OR REPLACE INTO ig_audience (day, username, metric, breakdown, k, value) VALUES (?1, ?2, ?3, ?4, ?5, ?6)').bind(day, uname, r.metric, r.breakdown, r.k.slice(0, 80), nInt(r.value)));
      for (const r of (Array.isArray(b.insights) ? b.insights.slice(0, 200) : [])) if (r && okS(r.metric) && typeof r.day === 'string' && DAY_RE.test(r.day))
        st.push(db.prepare('INSERT OR REPLACE INTO ig_insights_day (day, username, metric, value) VALUES (?1, ?2, ?3, ?4)').bind(r.day, uname, r.metric, nInt(r.value)));
    }
    if (uname && b.post_check !== true && list.length) st.push(db.prepare('INSERT INTO ig_reads (username, at, posts) VALUES (?1, ?2, ?3) ON CONFLICT(username) DO UPDATE SET at = excluded.at, posts = excluded.posts').bind(uname, at, list.length));
    if (uname && st.length && b.history === false) st.push(recentAt(db, 'ig:' + uname));
    if (uname && st.length) st.push(bump(db, 'ig:' + uname));   // last, so half a save never marks the kept answers old
    for (let i = 0; i < st.length; i += 90) await db.batch(st.slice(i, i + 90));
    return jres({ ok: true, day, statements: st.length });
  }
  return jres({ error: 'bad-request' }, 400);
}

// ---- Cards at the top of the app (owner, 1 Nov 2026: "the app should show me everything"): the daily audit, the spare-usage night's report.
// Primary account only. Written by the "Audit card" workflow (scripts/post-card.mjs signs in with the BASIC_AUTH secrets), deleted for good by "Mark read".
let cardsReady = false;
async function cardsDb(env) {
  if (!env.DB) return null;
  if (!cardsReady) { await env.DB.exec('CREATE TABLE IF NOT EXISTS app_cards (id TEXT PRIMARY KEY, kind TEXT NOT NULL, day TEXT NOT NULL, body TEXT NOT NULL, at TEXT NOT NULL)'); cardsReady = true; }
  return env.DB;
}
const CARD_ID = /^\/api\/cards\/([a-z0-9-]{1,60})$/, CHANNELS = ['web', 'tech', 'c3'];
const lines = (v, n, len) => (Array.isArray(v) ? v.filter((x) => typeof x === 'string' && x.trim()).slice(0, n).map((x) => x.trim().slice(0, len)) : []);
function cleanCard(b) {
  if (!b || typeof b !== 'object' || !DAY_RE.test(b.day || '')) return null;
  const kind = ['audit', 'spare', 'note'].includes(b.kind) ? b.kind : 'audit', channels = {};
  for (const k of YT_CHANNELS) { const l = lines(b.channels && b.channels[k], 12, 300); if (l.length) channels[k] = l; }
  const card = { kind, day: b.day, title: nStr(b.title, 120) || (kind === 'spare' ? 'Spare-usage night' : 'Daily audit'), points: lines(b.points, 12, 300), channels };
  return card.points.length || Object.keys(channels).length ? card : null;
}
async function cardsApi(request, env, p) {
  if (!(await isPrimary(request, env))) return request.method === 'GET' ? jres({ cards: [] }) : jres({ error: 'forbidden' }, 403);
  let db;
  try { db = await cardsDb(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  if (request.method === 'GET' && p === '/api/cards') {
    const { results } = await db.prepare('SELECT id, body, at FROM app_cards ORDER BY day DESC, at DESC LIMIT 30').all();
    return jres({ cards: (results || []).map((r) => { let b = {}; try { b = JSON.parse(r.body); } catch { /* skip */ } return { id: r.id, ...b, at: r.at }; }) });
  }
  const m = CARD_ID.exec(p);
  if (!m || request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403);
  if (request.method === 'DELETE') { await db.prepare('DELETE FROM app_cards WHERE id = ?1').bind(m[1]).run(); return jres({ ok: true }); }
  if (request.method === 'PUT') {
    let b = null; try { b = await request.json(); } catch { /* handled below */ }
    const card = cleanCard(b);
    if (!card) return jres({ error: 'bad-request' }, 400);
    await db.prepare('INSERT INTO app_cards (id, kind, day, body, at) VALUES (?1, ?2, ?3, ?4, ?5) ON CONFLICT(id) DO UPDATE SET kind = excluded.kind, day = excluded.day, body = excluded.body, at = excluded.at')
      .bind(m[1], card.kind, card.day, JSON.stringify(card), new Date().toISOString()).run();
    return jres({ ok: true, id: m[1] });
  }
  return jres({ error: 'bad-request' }, 400);
}

// ---- "Needs you" (owner, 1 Nov 2026: "add to-dos that need my input, in the app, so everything gets covered from there"): questions and tasks for
// the owner, above the cards. Answering stores the reply and takes the item off the list; Claude sessions read open replies with the "Owner answers"
// workflow (scripts/asks.mjs), act on them, then clear them. Primary account only.
let asksReady = false;
async function asksDb(env) {
  if (!env.DB) return null;
  if (!asksReady) { await env.DB.exec('CREATE TABLE IF NOT EXISTS owner_asks (id TEXT PRIMARY KEY, body TEXT NOT NULL, created TEXT NOT NULL, answer TEXT, answered_at TEXT)'); asksReady = true; }
  return env.DB;
}
const ASK_ID = /^\/api\/asks\/([a-z0-9-]{1,60})(\/answer)?$/;
async function asksApi(request, env, p, url, ctx) {
  if (!(await isPrimary(request, env))) return request.method === 'GET' ? jres({ asks: [] }) : jres({ error: 'forbidden' }, 403);
  let db;
  try { db = await asksDb(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  const row = (r) => { let b = {}; try { b = JSON.parse(r.body); } catch { /* skip */ } return { id: r.id, ...b, created: r.created, answer: r.answer, answered_at: r.answered_at }; };
  if (request.method === 'GET' && p === '/api/asks') {   // open items for the app; ?answered=1 gives the replies waiting for Claude
    const answered = url.searchParams.get('answered') === '1';
    const { results } = await db.prepare(`SELECT id, body, created, answer, answered_at FROM owner_asks WHERE answer IS ${answered ? 'NOT ' : ''}NULL ORDER BY created LIMIT 50`).all();
    return jres({ asks: (results || []).map(row) });
  }
  const m = ASK_ID.exec(p);
  if (!m || request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403);
  if (request.method === 'DELETE' && !m[2]) { await db.prepare('DELETE FROM owner_asks WHERE id = ?1').bind(m[1]).run(); return jres({ ok: true }); }
  let b = null; try { b = await request.json(); } catch { /* handled below */ }
  if (request.method === 'POST' && m[2]) {   // the owner's reply
    const answer = b && nStr(b.answer, 1000);
    if (!answer || !answer.trim()) return jres({ error: 'bad-request' }, 400);
    const r = await db.prepare('UPDATE owner_asks SET answer = ?2, answered_at = ?3 WHERE id = ?1 AND answer IS NULL').bind(m[1], answer.trim(), new Date().toISOString()).run();
    const stored = !!(r.meta && r.meta.changes); if (stored && ctx) ctx.waitUntil(refWake(env, 0, null, null, fetch, 4000, `ASK ${m[1]}`));   // the studio hears it at once (the id only: the repo is public)
    return jres({ ok: true, stored });
  }
  if (request.method === 'PUT' && !m[2]) {   // a new item (or a rewrite of an open one); kind picks the buttons
    const q = b && nStr(b.question, 300), kind = b && ['yesno', 'done', 'read', 'text', 'choice'].includes(b.kind) ? b.kind : 'text';
    if (!q || !q.trim()) return jres({ error: 'bad-request' }, 400);
    const NAME = /^showreel-[a-z0-9-]{1,70}$/;   // task 12 (owner, 27 Nov 2026): an ask may name the reel or preview it is about, so the app shows its cover and player beside the question
    // 24 Dec 2026 (the app's "Needs you" row): due = when it is needed by; choice = 2 to 4 options, each with a sound or a clip from our own store; link = where to do it
    const FILE = /^\/reels\/[a-z0-9][a-z0-9/._-]{1,150}\.mp4$/, options = kind === 'choice' ? (Array.isArray(b.options) ? b.options : []).slice(0, 4).filter((o) => o && nStr(o.label, 60) && o.label.trim())
      .map((o) => ({ label: o.label.trim().slice(0, 60), audio: FILE.test(o.audio || '') ? o.audio : null, video: FILE.test(o.video || '') ? o.video : null })) : undefined;
    if (options && (options.length < 2 || new Set(options.map((o) => o.label)).size < options.length)) return jres({ error: 'bad-request', why: 'choice needs 2 to 4 options with different labels' }, 400);
    const body = JSON.stringify({ question: q.trim(), why: nStr(b.why, 300) || '', kind, options, due: isFinite(Date.parse(b.due || '')) && /T.*(Z|[+-]\d{2}:\d{2})$/.test(b.due) ? b.due : null, from: nStr(b.from, 80) || null,
      link: /^(https:\/\/[^\s"<>]{4,300}|\/[a-z0-9#/?=&._-]{0,200})$/i.test(b.link || '') ? b.link : null, linkText: nStr(b.linkText, 40) || null, channel: ['web', 'tech', 'c3', 'story', 'toggle'].includes(b.channel) ? b.channel : null, until: /^\d{4}-\d{2}-\d{2}$/.test(b.until || '') ? b.until : null,
      reel: NAME.test(b.reel || '') ? b.reel : null, preview: NAME.test(b.preview || '') ? b.preview : null });
    await db.prepare('INSERT INTO owner_asks (id, body, created) VALUES (?1, ?2, ?3) ON CONFLICT(id) DO UPDATE SET body = excluded.body, answer = NULL, answered_at = NULL').bind(m[1], body, new Date().toISOString()).run();
    return jres({ ok: true, id: m[1] });
  }
  return jres({ error: 'bad-request' }, 400);
}

// ---- Feedback (owner, 11 Nov 2026: "when we reach the limit within the week, keep an option in the app where I can submit feedback for that window,
// so you visit it first before resuming"): the owner types feedback any time (optional channel); every Claude run reads the new items first with the
// "Owner answers" workflow (scripts/asks.mjs, action read or feedback), acts on them or files them in design/todo.md, then marks them done with a
// short note (action feedback-done), which the app shows under the item. Primary account only.
let fbReady = false;
async function fbDb(env) {
  if (!env.DB) return null;
  if (!fbReady) { await env.DB.exec('CREATE TABLE IF NOT EXISTS owner_feedback (id INTEGER PRIMARY KEY AUTOINCREMENT, created TEXT NOT NULL, channel TEXT, body TEXT NOT NULL, state TEXT NOT NULL DEFAULT \'new\', note TEXT, done_at TEXT)')
    // read_at (owner, 14 Nov 2026: the side menu shows one reply at a time with "Mark read"): when the owner has read Claude's note
    // flow (owner, 24 Nov 2026): flag = received | reviewed | in_progress | done | closed; reviewed_by = Fable / Opus; report + proof (a check name, or an image in R2 fb/<id>.jpg)
    // 18 Dec 2026: read the columns first and add only the missing ones (8 failing ALTERs on every cold start were needless writes)
    .then(() => env.DB.prepare('PRAGMA table_info(owner_feedback)').all().then((x) => (x.results || []).map((c) => c.name)).catch(() => []))
    .then((have) => Promise.all(['read_at', 'flag', 'reviewed_by', 'report', 'proof', 'proof_img', 'closed_at', 'priority'].filter((c) => !have.includes(c)).map((c) => env.DB.prepare(`ALTER TABLE owner_feedback ADD COLUMN ${c} TEXT`).run().catch(() => {})))); fbReady = true; }
  return env.DB;
}
const FB_CH = ['web', 'tech', 'c3', 'app'], FB_ID = /^\/api\/feedback\/([0-9]{1,9})\/done$/, FB_READ = /^\/api\/feedback\/([0-9]{1,9})\/read$/;
const FB_FLAG = /^\/api\/feedback\/([0-9]{1,9})\/flag$/, FB_CLOSE = /^\/api\/feedback\/([0-9]{1,9})\/(close|reopen)$/;
// APP VERDICTS (client 20 Dec 2026: "I already gave Good on this but it's still not captured"; the Good was tapped at 00:24 IST and seen at 08:20).
// Every DRAFT / LOOK / CLIP answer the client taps starts .github/workflows/app-verdict.yml (GH_DISPATCH_TOKEN, Actions write), which comments it on the
// reel's inbox pull request (branch inbox/<reel>, opened by look-board.yml cmd=draft|board). The reel's builder session is subscribed to that PR, so the
// comment wakes it within a minute or two. A reel with no inbox PR gets the comment on the "App verdicts" issue instead. Never blocks the tap.
export const VERDICT_RX = /^(DRAFT|LOOK|CLIP) (showreel-[a-z0-9-]{1,60}) #\d/;
// 20 Dec 2026: the GitHub secret GH_DISPATCH_TOKEN was never added, so no tap reached a builder. The wake has its own key, GH_WAKE_TOKEN
// (fine-grained, this repo only, Actions: read and write), so adding it switches on nothing else (Post now keeps GH_DISPATCH_TOKEN).
export const wakeToken = (env) => [env.GH_WAKE_TOKEN, env.GH_DISPATCH_TOKEN].map((t) => (typeof t === 'string' ? t.trim() : '')).find(Boolean) || '';
// shown at the top of the 'Studio app' card until the key is in (it disappears by itself once GH_WAKE_TOKEN or GH_DISPATCH_TOKEN reaches the Worker)
export const WAKE_ASK = { id: 'wake-key', sev: 'critical', state: 'needs-you', date: '2026-12-20', title: 'Your Good / Not yet taps do not reach the builders by themselves yet',
  note: 'They are saved, but the app needs one GitHub key to pass them on at once. Add it as the GitHub secret GH_WAKE_TOKEN (a fine-grained token for this repo only with Actions: read and write). Until then the builders check for your answers every 15 minutes.' };
// 21 Dec 2026 (client: "a morning routine in app where you ask me on the limit"): "USAGE <n>%" from the morning card goes to the Weekly usage issue
export const USAGE_RX = /^USAGE (\d{1,3})%/;
export function verdictWake(env, text, fetchFn = fetch) {
  const u = USAGE_RX.exec(text || ''), m = u ? [0, 0, ''] : VERDICT_RX.exec(text || ''), token = wakeToken(env);
  if (!m || !token) return null;
  if (u) return fetchFn(`https://api.github.com/repos/${POST_REPO}/actions/workflows/app-verdict.yml/dispatches`, { method: 'POST',
    headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json' },
    body: JSON.stringify({ ref: 'main', inputs: { cmd: 'usage', reel: '', text: text.slice(0, 200) } }) }).then((r) => r.status, () => 0);
  return fetchFn(`https://api.github.com/repos/${POST_REPO}/actions/workflows/app-verdict.yml/dispatches`, { method: 'POST',
    headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json' },
    body: JSON.stringify({ ref: 'main', inputs: { cmd: 'verdict', reel: m[2], text: text.slice(0, 900) } }) }).then((r) => r.status, () => 0);
}
// ---- Lab (client 23 Dec 2026: "create one section altogether, and you can call it lab, where you give me one thing to follow. I do that, I acknowledge.
// Then you move to the next piece"): the tasks live in templates/lab/lab.json (served at /lab/lab.json); this stores each Done (and Undo) in D1
// lab_state and comments it on the GitHub issue labelled lab-log (app-verdict.yml cmd=lab), so a builder watching that issue hears it at once.
export const LAB_ID = /^[a-z0-9][a-z0-9-]{1,60}$/;
let labReady = false;
async function labDb(env) {
  if (!env.DB) return null;
  if (!labReady) { await env.DB.exec('CREATE TABLE IF NOT EXISTS lab_state (id TEXT PRIMARY KEY, done_at TEXT, answer TEXT, undone_at TEXT)'); labReady = true; } return env.DB;
}
export function labWake(env, text, fetchFn = fetch) {
  const token = wakeToken(env); if (!token) return null;
  return fetchFn(`https://api.github.com/repos/${POST_REPO}/actions/workflows/app-verdict.yml/dispatches`, { method: 'POST',
    headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json' },
    body: JSON.stringify({ ref: 'main', inputs: { cmd: 'lab', reel: '', text: text.slice(0, 600) } }) }).then((r) => r.status, () => 0);
}
async function labApi(request, env, p, ctx) {
  if (!(await isPrimary(request, env))) return request.method === 'GET' ? jres({ state: {} }) : jres({ error: 'forbidden' }, 403);
  let db; try { db = await labDb(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  if (request.method === 'GET') {
    const { results } = await db.prepare('SELECT id, done_at, answer FROM lab_state WHERE done_at IS NOT NULL').all();
    const state = {}; for (const r of results || []) state[r.id] = { done_at: r.done_at, answer: r.answer || null };
    return jres({ state });
  }
  if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403);
  let b = null; try { b = await request.json(); } catch { /* handled below */ }
  const id = b && typeof b.id === 'string' ? b.id.trim() : '';
  if (!LAB_ID.test(id)) return jres({ error: 'bad-request' }, 400);
  const now = new Date().toISOString();
  if (b.undo) {
    await db.prepare('INSERT INTO lab_state (id, done_at, answer, undone_at) VALUES (?1, NULL, NULL, ?2) ON CONFLICT(id) DO UPDATE SET done_at = NULL, answer = NULL, undone_at = ?2').bind(id, now).run();
  } else {
    const answer = typeof b.answer === 'string' ? b.answer.trim().slice(0, 300) : '';
    const had = await db.prepare('SELECT done_at FROM lab_state WHERE id = ?1').bind(id).first().catch(() => null);
    if (had && had.done_at) return jres({ ok: true, repeat: true });   // a retried tap is the same Done
    await db.prepare('INSERT INTO lab_state (id, done_at, answer, undone_at) VALUES (?1, ?2, ?3, NULL) ON CONFLICT(id) DO UPDATE SET done_at = ?2, answer = ?3').bind(id, now, answer || null).run();
  }
  const wake = labWake(env, (b.undo ? 'LAB UNDO ' : 'LAB DONE ') + id + (b.undo || !b.answer ? '' : ': ' + String(b.answer).trim().slice(0, 300)));
  if (wake) { if (ctx && ctx.waitUntil) ctx.waitUntil(wake); else await wake; }
  return jres({ ok: true });
}
async function feedbackApi(request, env, p, url, ctx) {
  if (!(await isPrimary(request, env))) return request.method === 'GET' ? jres({ feedback: [] }) : jres({ error: 'forbidden' }, 403);
  let db;
  try { db = await fbDb(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  if (request.method === 'GET' && p === '/api/feedback') {   // newest first; ?state=new gives only the items waiting for Claude
    const onlyNew = url.searchParams.get('state') === 'new';
    const FL = "COALESCE(flag, CASE WHEN state = 'done' THEN 'done' ELSE 'received' END)";   // old rows have no flag yet
    const { results } = await db.prepare(`SELECT id, created, channel, body, state, note, done_at, read_at, ${FL} AS fl, reviewed_by, report, proof, proof_img, priority FROM owner_feedback WHERE ${FL} <> 'closed'${onlyNew ? " AND state = 'new'" : ''} ORDER BY (priority IS NOT NULL) DESC, id DESC LIMIT 50`).all();   // closed items leave the app
    return jres({ feedback: (results || []).map((r) => ({ id: r.id, created: r.created, channel: r.channel, text: r.body, state: r.state, note: r.note, done_at: r.done_at, read_at: r.read_at,
      flag: r.fl, priority: !!r.priority, by: r.reviewed_by || null, report: r.report || r.note || null, proof: r.proof || null, proofImg: r.proof_img ? `/api/feedback/${r.id}/proof` : null })) });
  }
  const pf = /^\/api\/feedback\/([0-9]{1,9})\/proof$/.exec(p);
  if (request.method === 'GET' && pf) {
    const r = await db.prepare('SELECT proof_img FROM owner_feedback WHERE id = ?1').bind(Number(pf[1])).first();
    const o = r && r.proof_img && env.REELS ? await env.REELS.get(r.proof_img) : null;
    if (!o) return jres({ error: 'not-found' }, 404);
    return new Response(o.body, { headers: { 'Content-Type': o.httpMetadata && o.httpMetadata.contentType || 'image/jpeg', 'Cache-Control': 'private, max-age=600', 'X-Content-Type-Options': 'nosniff' } });
  }
  if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403);
  let b = null; try { b = await request.json(); } catch { /* handled below */ }
  if (p === '/api/feedback') {   // the owner's new item
    const text = b && nStr(b.text, 2000);
    if (!text || !text.trim()) return jres({ error: 'bad-request' }, 400);
    const ch = b && FB_CH.includes(b.channel) ? b.channel : null;
    // priority (owner, 26 Nov 2026): the app's Fix button on a red board row sends the failure line as a top-priority item; every reader lists these first
    // 18 Dec 2026: the app retries a tap that failed and sends a queued one later; the same text within 15 min is the same tap, never a second item
    const same = await db.prepare('SELECT id FROM owner_feedback WHERE body = ?1 AND created >= ?2 ORDER BY id DESC LIMIT 1').bind(text.trim(), new Date(Date.now() - 15 * 60e3).toISOString()).first().catch(() => null);
    if (same) return jres({ ok: true, id: same.id, repeat: true });
    let r; try { r = await db.prepare('INSERT INTO owner_feedback (created, channel, body, priority) VALUES (?1, ?2, ?3, ?4)').bind(new Date().toISOString(), ch, text.trim(), b.priority ? '1' : null).run(); }
    catch { await new Promise((res) => setTimeout(res, 400)); r = await db.prepare('INSERT INTO owner_feedback (created, channel, body, priority) VALUES (?1, ?2, ?3, ?4)').bind(new Date().toISOString(), ch, text.trim(), b.priority ? '1' : null).run(); }   // one quiet retry on a busy database
    const wake = verdictWake(env, text.trim());   // 20 Dec 2026: the builder hears a Good / Not yet / pick at once (verdictWake below)
    if (wake) { if (ctx && ctx.waitUntil) ctx.waitUntil(wake); else await wake; }
    return jres({ ok: true, id: r.meta && r.meta.last_row_id });
  }
  const rd = FB_READ.exec(p);
  if (rd) {   // the owner read Claude's reply (side menu "Mark read")
    const r = await db.prepare('UPDATE owner_feedback SET read_at = ?2 WHERE id = ?1').bind(Number(rd[1]), new Date().toISOString()).run();
    return jres({ ok: true, stored: !!(r.meta && r.meta.changes) });
  }
  const fl = FB_FLAG.exec(p);
  if (fl) {   // a Claude run moves an item along: reviewed (by Fable or Opus), in_progress, done (report + proof: a check name or an image)
    const f = b && b.flag, id = Number(fl[1]);
    if (!['reviewed', 'in_progress', 'done'].includes(f)) return jres({ error: 'bad-request' }, 400);
    const by = b && /fable/i.test(b.by || '') ? 'Fable' : b && /opus/i.test(b.by || '') ? 'Opus' : b && /sonnet|haiku/i.test(b.by || '') ? (/sonnet/i.test(b.by) ? 'Sonnet' : 'Haiku') : null;
    const report = b && nStr(b.report, 600), proof = b && nStr(b.proof, 160), now = new Date().toISOString();
    if (f === 'reviewed' && !by) return jres({ error: 'bad-request', need: 'by' }, 400);
    if (f === 'done' && (!report || !report.trim() || !((proof && proof.trim()) || (b.image && typeof b.image === 'string')))) return jres({ error: 'bad-request', need: 'report and proof' }, 400);
    let img = null;
    if (f === 'done' && typeof b.image === 'string' && env.REELS) {
      try { const bin = Uint8Array.from(atob(b.image.replace(/^data:image\/[a-z]+;base64,/, '')), (c) => c.charCodeAt(0)), png = bin[0] === 0x89, jpg = bin[0] === 0xff && bin[1] === 0xd8;
        if (bin.length <= 400 * 1024 && (png || jpg)) { img = `fb/${id}.${png ? 'png' : 'jpg'}`; await env.REELS.put(img, bin, { httpMetadata: { contentType: png ? 'image/png' : 'image/jpeg' } }); }
      } catch { /* a check name still counts */ }
    }
    let r;
    if (f === 'done') r = await db.prepare("UPDATE owner_feedback SET flag = 'done', state = 'done', note = ?2, report = ?2, proof = ?3, proof_img = ?4, done_at = ?5, read_at = NULL WHERE id = ?1 AND COALESCE(flag, 'received') <> 'closed'").bind(id, report.trim(), proof && proof.trim() || null, img, now).run();
    else if (f === 'reviewed') r = await db.prepare("UPDATE owner_feedback SET flag = 'reviewed', reviewed_by = ?2 WHERE id = ?1 AND COALESCE(flag, 'received') IN ('received', 'reviewed')").bind(id, by).run();
    else r = await db.prepare("UPDATE owner_feedback SET flag = 'in_progress', reviewed_by = COALESCE(?2, reviewed_by) WHERE id = ?1 AND COALESCE(flag, 'received') IN ('received', 'reviewed', 'in_progress')").bind(id, by).run();
    return jres({ ok: true, stored: !!(r.meta && r.meta.changes) });
  }
  const cl = FB_CLOSE.exec(p);
  if (cl) {   // the owner closes it (it leaves the app) or reopens it with a note (back to Received, read again by the next run)
    const id = Number(cl[1]), now = new Date().toISOString();
    if (cl[2] === 'close') { const r = await db.prepare("UPDATE owner_feedback SET flag = 'closed', closed_at = ?2, read_at = COALESCE(read_at, ?2) WHERE id = ?1").bind(id, now).run(); return jres({ ok: true, stored: !!(r.meta && r.meta.changes) }); }
    const note = b && nStr(b.note, 600);
    if (!note || !note.trim()) return jres({ error: 'bad-request' }, 400);
    const r = await db.prepare("UPDATE owner_feedback SET flag = 'received', state = 'new', body = body || ?2, note = NULL, report = NULL, proof = NULL, proof_img = NULL, reviewed_by = NULL, done_at = NULL, read_at = NULL, closed_at = NULL WHERE id = ?1").bind(id, '\n\nReopened: ' + note.trim()).run();
    return jres({ ok: true, stored: !!(r.meta && r.meta.changes) });
  }
  const m = FB_ID.exec(p);
  if (m) {   // a Claude run marks an item done, with a short note of what it did
    const note = b && nStr(b.note, 500);
    if (!note || !note.trim()) return jres({ error: 'bad-request' }, 400);
    const r = await db.prepare("UPDATE owner_feedback SET state = 'done', flag = 'done', note = ?2, report = ?2, done_at = ?3 WHERE id = ?1 AND COALESCE(flag, 'received') <> 'closed'").bind(Number(m[1]), note.trim(), new Date().toISOString()).run();
    return jres({ ok: true, stored: !!(r.meta && r.meta.changes) });
  }
  return jres({ error: 'bad-request' }, 400);
}

// ---- References (owner, 20 Nov 2026: "build the option to upload in app so that I can put the references"; design/todo.md 16 Nov spec): the owner adds
// a link (an Instagram reel, a site) or uploads a screenshot or a short clip, with an optional note and channel. Files go to the private R2 bucket
// under refs/ (never the repo), at most REF_MAX bytes. Claude runs read the new ones with the "Owner answers" workflow (scripts/asks.mjs, action refs:
// REF lines and small previews), study each into design/references.md (techniques only, never a piece) and set its state with a note (refs-done):
// new -> studied -> used. The owner may delete one (row and file). Primary account only.
let refReady = false;
async function refDb(env) {
  if (!env.DB) return null;
  if (!refReady) { await env.DB.exec("CREATE TABLE IF NOT EXISTS owner_refs (id INTEGER PRIMARY KEY AUTOINCREMENT, created TEXT NOT NULL, channel TEXT, url TEXT, file_key TEXT, file_type TEXT, file_name TEXT, size INTEGER, note TEXT, state TEXT NOT NULL DEFAULT 'new', reply TEXT, done_at TEXT)")
    // flow (owner, 24 Nov 2026): checklist = JSON [{t, c: keep|skip|ask|null, th: [{w, t, at}]}], stills = number of report stills in R2 (refs/<id>-still-<n>.jpg), upload_id = a multipart upload in progress, closed_at = closed (video kept 30 days, then deleted)
    .then(() => Promise.all(['checklist', 'stills', 'upload_id', 'closed_at'].map((c) => env.DB.prepare(`ALTER TABLE owner_refs ADD COLUMN ${c} TEXT`).run().catch(() => {})))); refReady = true; }
  return env.DB;
}
// up to 1 GB (owner, 24 Nov 2026): a file over REF_SINGLE goes up in parts (R2 multipart through this Worker, each part under REF_PART, which stays below the 100 MB request limit)
const REF_MAX = 1024 * 1024 * 1024, REF_SINGLE = 50 * 1024 * 1024, REF_PART = 90 * 1024 * 1024, REF_PART_SIZE = 64 * 1024 * 1024, REF_TYPES = { 'image/png': 'png', 'image/jpeg': 'jpg', 'image/webp': 'webp', 'image/gif': 'gif', 'image/heic': 'heic', 'video/mp4': 'mp4', 'video/quicktime': 'mov', 'video/webm': 'webm' };
const REF_ST = ['new', 'studied', 'used'], REF_ID = /^\/api\/refs\/([0-9]{1,9})(\/file|\/state|\/delete|\/part|\/complete|\/abort|\/report|\/check|\/thread|\/close|\/still\/[0-9]{1,2})?$/;
const jparse = (t) => { try { const v = JSON.parse(t); return Array.isArray(v) ? v : []; } catch { return []; } };
const REF_KEEP_DAYS = 30;
// closed references keep their video REF_KEEP_DAYS days after closed_at; then the file goes (row, report, stills and checklist stay). Runs on the daily cron and on the list and close calls.
async function purgeClosedRefs(env, db, now = Date.now()) {
  if (!env.REELS) return 0;
  const { results } = await db.prepare('SELECT id, file_key, closed_at FROM owner_refs WHERE closed_at IS NOT NULL AND file_key IS NOT NULL').all();
  let n = 0;
  for (const r of results || []) {
    const t = Date.parse(r.closed_at);
    if (!(t > 0) || now - t <= REF_KEEP_DAYS * 864e5) continue;
    try { await env.REELS.delete(r.file_key); await db.prepare('UPDATE owner_refs SET file_key = NULL WHERE id = ?1').bind(r.id).run(); n++; } catch { /* next run tries again */ }
  }
  return n;
}
const refOut = (r) => ({ id: r.id, created: r.created, channel: r.channel, url: r.url, file: r.file_key ? { type: r.file_type, name: r.file_name, size: r.size } : r.closed_at && r.file_name ? { type: r.file_type, name: r.file_name, size: r.size, deleted: true } : null,
  note: r.note, state: r.state, reply: r.reply, done_at: r.done_at, closed: r.closed_at || null, uploading: r.state === 'uploading',
  checklist: jparse(r.checklist), stills: Array.from({ length: Math.min(8, Number(r.stills) || 0) }, (_, i) => `/api/refs/${r.id}/still/${i + 1}`) });
// ADD REFERENCE (client 24 Dec 2026: yes to "an Add reference button in the new app that alerts me and shows what I took from each one"): every new
// reference starts app-verdict.yml cmd=ref, which comments on the pull request inbox/references; the studio session subscribed to it wakes and studies it.
// The repo is public, so the wake carries the number, channel and kind only, never the link, the file name or the note. The app is told whether it worked (woke).
const REF_CH = ['web', 'tech', 'c3', 'app', 'story', 'toggle'];
export async function refWake(env, id, ch, kind, fetchFn = fetch, waitMs = 4000, text = `REF ${id} ${ch || 'any'} ${kind}`) {
  const token = wakeToken(env); if (!token) return false;
  const go = async () => { for (let k = 0; k < 2; k++) {
    const s = await fetchFn(`https://api.github.com/repos/${POST_REPO}/actions/workflows/app-verdict.yml/dispatches`, { method: 'POST',
      headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json' },
      body: JSON.stringify({ ref: 'main', inputs: { cmd: 'ref', reel: '', text } }) }).then((r) => r.status, () => 0);
    if (s >= 200 && s < 300) return true; } return false; };
  let tm; const late = new Promise((r) => { tm = setTimeout(() => r(false), waitMs); });
  try { return await Promise.race([go(), late]); } finally { clearTimeout(tm); }
}
const refKind = (type) => (/^video\//.test(type || '') ? 'clip' : 'screenshot');
async function refsApi(request, env, p, url) {
  if (!(await isPrimary(request, env))) return request.method === 'GET' ? jres({ refs: [] }) : jres({ error: 'forbidden' }, 403);
  let db;
  try { db = await refDb(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  const m = REF_ID.exec(p);
  if (request.method === 'GET' && p === '/api/refs') {   // newest first; ?state=new gives only the ones waiting for Claude
    await purgeClosedRefs(env, db).catch(() => {});
    const onlyNew = url.searchParams.get('state') === 'new';
    const { results } = await db.prepare(`SELECT * FROM owner_refs ${onlyNew ? "WHERE state = 'new' AND closed_at IS NULL " : ''}ORDER BY id DESC LIMIT 60`).all();
    return jres({ refs: (results || []).map(refOut) });
  }
  if (request.method === 'GET' && m && m[2] === '/file') {   // the file itself, for the app's thumbnail and the workflow's preview
    if (!env.REELS) return jres({ error: 'no-store' }, 503);
    const r = await db.prepare('SELECT file_key, file_type FROM owner_refs WHERE id = ?1').bind(Number(m[1])).first();
    if (!r || !r.file_key) return jres({ error: 'not-found' }, 404);
    const o = await env.REELS.get(r.file_key);
    if (!o) return jres({ error: 'not-found' }, 404);
    return new Response(o.body, { headers: { 'Content-Type': r.file_type || 'application/octet-stream', 'Cache-Control': 'private, max-age=3600', 'X-Content-Type-Options': 'nosniff', 'Content-Disposition': 'inline' } });
  }
  if (request.method === 'GET' && m && /^\/still\//.test(m[2] || '')) {   // a still from the report
    if (!env.REELS) return jres({ error: 'no-store' }, 503);
    const o = await env.REELS.get(`refs/${m[1]}-still-${m[2].slice(7)}.jpg`);
    if (!o) return jres({ error: 'not-found' }, 404);
    return new Response(o.body, { headers: { 'Content-Type': 'image/jpeg', 'Cache-Control': 'private, max-age=3600', 'X-Content-Type-Options': 'nosniff' } });
  }
  if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403);
  const ch = (v) => (REF_CH.includes(v) ? v : null), now = new Date().toISOString();
  if (p === '/api/refs/mp/start') {   // a big file: start a multipart upload; the app sends it in parts of partSize bytes, then completes
    if (!env.REELS || !env.REELS.createMultipartUpload) return jres({ error: 'no-store' }, 503);
    let b0 = null; try { b0 = await request.json(); } catch { /* below */ }
    const type = String(b0 && b0.type || '').toLowerCase(), ext = REF_TYPES[type], size = Number(b0 && b0.size);
    if (!ext) return jres({ error: 'type', allowed: Object.keys(REF_TYPES) }, 415);
    if (!(size > 0)) return jres({ error: 'bad-request' }, 400);
    if (size > REF_MAX) return jres({ error: 'too-big', max: REF_MAX }, 413);
    const name = (nStr(b0.name, 120) || 'file').replace(/[^\w. -]/g, '_'), note = nStr(b0.note, 1000);
    const ins = await db.prepare("INSERT INTO owner_refs (created, channel, file_type, file_name, size, note, state) VALUES (?1, ?2, ?3, ?4, ?5, ?6, 'uploading')").bind(now, ch(b0.channel), type, name, size, note && note.trim() ? note.trim() : null).run();
    const id = ins.meta && ins.meta.last_row_id, key = `refs/${id}.${ext}`;
    try { const mp = await env.REELS.createMultipartUpload(key, { httpMetadata: { contentType: type } });
      await db.prepare('UPDATE owner_refs SET file_key = ?2, upload_id = ?3 WHERE id = ?1').bind(id, key, mp.uploadId).run(); }
    catch { await db.prepare('DELETE FROM owner_refs WHERE id = ?1').bind(id).run(); return jres({ error: 'store-failed' }, 502); }
    return jres({ ok: true, id, partSize: REF_PART_SIZE, max: REF_PART });
  }
  if (m && (m[2] === '/part' || m[2] === '/complete' || m[2] === '/abort')) {
    const r = await db.prepare("SELECT file_key, upload_id, size, channel, file_type FROM owner_refs WHERE id = ?1 AND state = 'uploading'").bind(Number(m[1])).first();
    if (!r || !r.upload_id || !env.REELS) return jres({ error: 'not-found' }, 404);
    const mp = env.REELS.resumeMultipartUpload(r.file_key, r.upload_id);
    if (m[2] === '/part') {   // raw part body (at most REF_PART bytes); returns its etag for /complete
      const n = Number(url.searchParams.get('n')), len = Number(request.headers.get('Content-Length') || 0);
      if (!(n >= 1 && n <= 10000) || !len) return jres({ error: 'bad-request' }, 400);
      if (len > REF_PART) return jres({ error: 'too-big', max: REF_PART }, 413);
      try { const part = await mp.uploadPart(n, request.body); return jres({ ok: true, partNumber: part.partNumber, etag: part.etag }); }
      catch { return jres({ error: 'store-failed' }, 502); }
    }
    if (m[2] === '/abort') { try { await mp.abort(); } catch { /* gone already */ } await db.prepare('DELETE FROM owner_refs WHERE id = ?1').bind(Number(m[1])).run(); return jres({ ok: true }); }
    let b1 = null; try { b1 = await request.json(); } catch { /* below */ }
    const parts = b1 && Array.isArray(b1.parts) ? b1.parts.filter((x) => x && Number(x.partNumber) >= 1 && typeof x.etag === 'string').map((x) => ({ partNumber: Number(x.partNumber), etag: x.etag })).sort((a, c) => a.partNumber - c.partNumber) : [];
    if (!parts.length) return jres({ error: 'bad-request' }, 400);
    let obj; try { obj = await mp.complete(parts); } catch { return jres({ error: 'store-failed' }, 502); }
    if (obj.size > REF_MAX) { try { await env.REELS.delete(r.file_key); } catch { /* row goes anyway */ } await db.prepare('DELETE FROM owner_refs WHERE id = ?1').bind(Number(m[1])).run(); return jres({ error: 'too-big', max: REF_MAX }, 413); }
    await db.prepare("UPDATE owner_refs SET state = 'new', upload_id = NULL, size = ?2 WHERE id = ?1").bind(Number(m[1]), obj.size).run();
    return jres({ ok: true, id: Number(m[1]), woke: await refWake(env, Number(m[1]), r.channel, refKind(r.file_type)) });
  }
  if (p === '/api/refs/upload') {   // raw file body; channel, note and name in the query
    if (!env.REELS) return jres({ error: 'no-store' }, 503);
    const type = (request.headers.get('Content-Type') || '').split(';')[0].trim().toLowerCase(), ext = REF_TYPES[type];
    if (!ext) return jres({ error: 'type', allowed: Object.keys(REF_TYPES) }, 415);
    const len = Number(request.headers.get('Content-Length') || 0);
    if (len > REF_SINGLE) return jres({ error: 'too-big', max: REF_SINGLE, multipart: true }, 413);   // bigger files use /api/refs/mp/start
    const buf = await request.arrayBuffer();
    if (!buf.byteLength) return jres({ error: 'bad-request' }, 400);
    if (buf.byteLength > REF_SINGLE) return jres({ error: 'too-big', max: REF_SINGLE, multipart: true }, 413);
    const name = (nStr(url.searchParams.get('name'), 120) || 'file').replace(/[^\w. -]/g, '_'), note = nStr(url.searchParams.get('note'), 1000);
    const ins = await db.prepare('INSERT INTO owner_refs (created, channel, file_type, file_name, size, note) VALUES (?1, ?2, ?3, ?4, ?5, ?6)')
      .bind(now, ch(url.searchParams.get('channel')), type, name, buf.byteLength, note && note.trim() ? note.trim() : null).run();
    const id = ins.meta && ins.meta.last_row_id, key = `refs/${id}.${ext}`;
    try { await env.REELS.put(key, buf, { httpMetadata: { contentType: type } }); }
    catch { await db.prepare('DELETE FROM owner_refs WHERE id = ?1').bind(id).run(); return jres({ error: 'store-failed' }, 502); }
    await db.prepare('UPDATE owner_refs SET file_key = ?2 WHERE id = ?1').bind(id, key).run();
    return jres({ ok: true, id, woke: await refWake(env, id, ch(url.searchParams.get('channel')), refKind(type)) });
  }
  let b = null; try { b = await request.json(); } catch { /* handled below */ }
  if (p === '/api/refs') {   // a link, with an optional note
    const link = b && nStr(b.url, 600), note = b && nStr(b.note, 1000);
    if (!link || !/^https:\/\/[^\s]+$/i.test(link.trim())) return jres({ error: 'bad-url' }, 400);
    const same = await db.prepare('SELECT id FROM owner_refs WHERE url = ?1 AND created > ?2 AND closed_at IS NULL').bind(link.trim(), new Date(Date.now() - 15 * 6e4).toISOString()).first();
    if (same) return jres({ ok: true, id: same.id, repeat: true, woke: true });   // a second tap on the same link within 15 min is the same reference
    const r = await db.prepare('INSERT INTO owner_refs (created, channel, url, note) VALUES (?1, ?2, ?3, ?4)').bind(now, ch(b.channel), link.trim(), note && note.trim() ? note.trim() : null).run();
    const id = r.meta && r.meta.last_row_id;
    return jres({ ok: true, id, woke: await refWake(env, id, ch(b.channel), 'link') });
  }
  if (m && m[2] === '/report') {   // a Claude run: the report, a checklist (short lines the owner marks Keep / Skip / Ask) and up to 8 stills (base64 JPEG, 200 KB each)
    const id = Number(m[1]), st = b && REF_ST.includes(b.state) ? b.state : 'studied', note = b && nStr(b.note, 1500);
    if (!note || !note.trim()) return jres({ error: 'bad-request' }, 400);
    const list = Array.isArray(b.checklist) ? b.checklist.filter((x) => typeof x === 'string' && x.trim()).slice(0, 12).map((x) => ({ t: x.trim().slice(0, 200), c: null, th: [] })) : [];
    let n = 0;
    if (Array.isArray(b.stills) && env.REELS) for (const x of b.stills.slice(0, 8)) {
      try { const bin = Uint8Array.from(atob(String(x).replace(/^data:image\/jpeg;base64,/, '')), (c) => c.charCodeAt(0));
        if (bin.length <= 200 * 1024 && bin[0] === 0xff && bin[1] === 0xd8) { n++; await env.REELS.put(`refs/${id}-still-${n}.jpg`, bin, { httpMetadata: { contentType: 'image/jpeg' } }); } } catch { /* skip this still */ }
    }
    const old0 = await db.prepare('SELECT checklist FROM owner_refs WHERE id = ?1').bind(id).first();
    const keep = old0 && jparse(old0.checklist).length ? null : JSON.stringify(list);   // a checklist the owner already marked is never replaced
    const r = await db.prepare('UPDATE owner_refs SET state = ?2, reply = ?3, done_at = ?4, checklist = COALESCE(?5, checklist), stills = CASE WHEN ?6 > 0 THEN ?6 ELSE stills END WHERE id = ?1').bind(id, st, note.trim(), now, keep, n).run();
    return jres({ ok: true, stored: !!(r.meta && r.meta.changes), stills: n, items: list.length });
  }
  if (m && (m[2] === '/check' || m[2] === '/thread')) {   // the owner marks a line Keep / Skip / Ask; Ask opens a short thread; Claude answers in it (who: claude)
    const id = Number(m[1]), i = Number(b && b.item), row = await db.prepare('SELECT checklist FROM owner_refs WHERE id = ?1').bind(id).first(), list = row ? jparse(row.checklist) : [];
    if (!row || !Number.isInteger(i) || !list[i]) return jres({ error: 'bad-request' }, 400);
    if (m[2] === '/check') { const c = b.choice === null ? null : ['keep', 'skip', 'ask'].includes(b.choice) ? b.choice : undefined; if (c === undefined) return jres({ error: 'bad-request' }, 400); list[i].c = c; }
    else { const t = nStr(b.text, 500), who = b.who === 'claude' ? 'claude' : 'owner'; if (!t || !t.trim()) return jres({ error: 'bad-request' }, 400);
      list[i].th = (list[i].th || []).concat([{ w: who, t: t.trim(), at: now }]).slice(-30); if (who === 'owner') list[i].c = 'ask'; }
    await db.prepare('UPDATE owner_refs SET checklist = ?2 WHERE id = ?1').bind(id, JSON.stringify(list)).run();
    return jres({ ok: true, item: list[i] });
  }
  if (m && m[2] === '/close') {   // the owner closes it: the video is kept REF_KEEP_DAYS days (owner rule, references.md STUDY RULES 1), then purgeClosedRefs deletes it; report, stills and checklist stay
    const id = Number(m[1]), r = await db.prepare('SELECT file_key, file_type, upload_id FROM owner_refs WHERE id = ?1').bind(id).first();
    if (!r) return jres({ ok: true, stored: false });
    let gone = false;
    if (r.upload_id && r.file_key && env.REELS) {   // an unfinished upload cannot be kept: abort it
      try { await env.REELS.resumeMultipartUpload(r.file_key, r.upload_id).abort(); } catch { /* none */ }
      try { await env.REELS.delete(r.file_key); gone = true; } catch { return jres({ error: 'store-failed' }, 502); }
    }
    await db.prepare(`UPDATE owner_refs SET closed_at = ?2, upload_id = NULL${gone ? ', file_key = NULL' : ''}, state = CASE WHEN state = 'uploading' THEN 'new' ELSE state END WHERE id = ?1`).bind(id, now).run();
    await purgeClosedRefs(env, db).catch(() => {});
    return jres({ ok: true, stored: true, videoDeleted: gone, keptDays: gone ? 0 : REF_KEEP_DAYS });
  }
  if (m && m[2] === '/state') {   // a Claude run: studied / used, with a short note the app shows
    const st = b && REF_ST.includes(b.state) ? b.state : null, note = b && nStr(b.note, 500);
    if (!st || !note || !note.trim()) return jres({ error: 'bad-request' }, 400);
    const r = await db.prepare('UPDATE owner_refs SET state = ?2, reply = ?3, done_at = ?4 WHERE id = ?1').bind(Number(m[1]), st, note.trim(), now).run();
    return jres({ ok: true, stored: !!(r.meta && r.meta.changes) });
  }
  if (m && m[2] === '/delete') {   // the owner removes one: the row and its file
    const r = await db.prepare('SELECT file_key FROM owner_refs WHERE id = ?1').bind(Number(m[1])).first();
    if (!r) return jres({ ok: true, stored: false });
    if (r.file_key && env.REELS) { try { await env.REELS.delete(r.file_key); } catch { /* the row still goes */ } }
    await db.prepare('DELETE FROM owner_refs WHERE id = ?1').bind(Number(m[1])).run();
    return jres({ ok: true, stored: true });
  }
  return jres({ error: 'bad-request' }, 400);
}

// ---- Probe log (owner, 26 Nov 2026): the studio probe (design/probe.md) appends one line per check, so the next check and the weekly tune can read
// the week without a repo push per check. Auth is STAGE_KEY (header X-Stage-Key), like POST /api/stage. POST {found, acted, what, keys?, at?};
// GET ?hours=N (default 24, at most 840) gives the rows oldest first. `keys` = the action keys the check handled (the status sheet skips those for 6 h).
// ---- Probe feedback (11 Dec 2026): the scheduled probe has no repo and no GitHub token, so it reads the NEW client feedback straight from the app.
// GET /api/probe-feedback, STAGE_KEY only (like /api/probe-log), read-only: [{id, created, channel, text, priority}] for state = new, oldest first. No secrets, no notes.
async function probeFeedbackApi(request, env) {
  if (request.method !== 'GET') return jres({ error: 'method' }, 405);
  let db;
  try { db = await fbDb(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  const FL = "COALESCE(flag, CASE WHEN state = 'done' THEN 'done' ELSE 'received' END)";
  const { results } = await db.prepare(`SELECT id, created, channel, body, priority FROM owner_feedback WHERE state = 'new' AND ${FL} <> 'closed' ORDER BY id LIMIT 50`).all();
  return jres({ items: (results || []).map((r) => ({ id: r.id, created: r.created, channel: r.channel || null, text: r.body, priority: !!r.priority })) });
}
// ---- Create reel and Post date (client, 11 Dec 2026: "for each channel, add a create reel option where I select the date for next reel ... if we miss a slot, I'll update the date
// and time of the post using the calendar"). Two small tables; the client's taps also create ONE Feedback item each, which the probe (design/probe.md) forwards to the owner chat:
//   POST /api/reel-requests {channel, postOn, postAt, note?}  (signed-in primary, X-Requested-With: reel) -> reel_requests row + Feedback "NEW REEL <channel> <YYYY-MM-DD> <HH:MM>: <note>"
//   GET  /api/reel-requests   (signed in or STAGE_KEY): the open and started requests, newest first
//   POST /api/reel-requests/<id> {state: open|started|done, reel?}  (STAGE_KEY only: a builder or the owner chat marks it started)
//   POST /api/reel-schedule {reel, postOn, postAt, channel?}  (signed-in primary) -> reel_schedule override + Feedback "SCHEDULE <reel> <YYYY-MM-DD> <HH:MM>"
//   GET  /api/reel-schedule   (signed in or STAGE_KEY): every override; scripts/schedule-sync.mjs writes the ones that differ into templates/showreels/captions.json (the source of truth for posting)
const RQ_CH = ['web', 'tech', 'c3'], RQ_DAY = /^\d{4}-\d{2}-\d{2}$/, RQ_TIME = /^([01]\d|2[0-3]):[0-5]\d$/, RQ_REEL = /^[a-z0-9][a-z0-9-]{2,79}$/;
const rqDayOk = (d) => typeof d === 'string' && RQ_DAY.test(d) && new Date(d + 'T00:00:00Z').toISOString().slice(0, 10) === d;
const rqFeedbackText = (ch, day, at, note) => `NEW REEL ${ch} ${day} ${at}: ${(note || '').replace(/\s+/g, ' ').trim() || '(no topic given: pick one from the plan)'}`;
let rqReady = false;
async function rqDb(env) {
  if (!env.DB) return null;
  if (!rqReady) { await env.DB.batch([
    env.DB.prepare('CREATE TABLE IF NOT EXISTS reel_requests (id INTEGER PRIMARY KEY AUTOINCREMENT, channel TEXT NOT NULL, post_on TEXT NOT NULL, post_at TEXT NOT NULL, note TEXT, created TEXT NOT NULL, state TEXT NOT NULL DEFAULT \'open\', reel TEXT)'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS reel_schedule (reel TEXT PRIMARY KEY, post_on TEXT NOT NULL, post_at TEXT NOT NULL, updated TEXT NOT NULL)'),
  ]); rqReady = true; }
  return env.DB;
}
async function reelRequestApi(request, env, p) {
  const stage = await stageKeyOk(request, env), primary = stage || (await isPrimary(request, env)), signed = primary || (await authed(request, env));
  if (!signed) return jres({ error: 'unauthorized' }, 401);
  let db;
  try { db = await rqDb(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  if (request.method === 'GET') {
    if (p === '/api/reel-schedule') { const { results } = await db.prepare('SELECT reel, post_on, post_at, updated FROM reel_schedule ORDER BY updated DESC LIMIT 200').all();
      return jres({ schedule: (results || []).map((r) => ({ reel: r.reel, postOn: r.post_on, postAt: r.post_at, updated: r.updated })) }); }
    if (p === '/api/reel-requests') { const { results } = await db.prepare("SELECT id, channel, post_on, post_at, note, created, state, reel FROM reel_requests WHERE state <> 'done' ORDER BY id DESC LIMIT 50").all();
      return jres({ requests: (results || []).map((r) => ({ id: r.id, channel: r.channel, postOn: r.post_on, postAt: r.post_at, note: r.note || '', created: r.created, state: r.state, reel: r.reel || null })) }); }
    return jres({ error: 'not-found' }, 404);
  }
  if (request.method !== 'POST') return jres({ error: 'method' }, 405);
  let b = null; try { b = await request.json(); } catch { /* handled below */ }
  b = b && typeof b === 'object' ? b : {};
  const today = istDayNow(), now = new Date().toISOString(), one = /^\/api\/reel-requests\/([0-9]{1,9})$/.exec(p);
  if (one) {   // a builder or the owner chat: STAGE_KEY only
    if (!stage) return jres({ error: 'forbidden' }, 403);
    const st = b.state, reel = b.reel == null ? null : String(b.reel);
    if (!['open', 'started', 'done'].includes(st) || (reel !== null && !RQ_REEL.test(reel))) return jres({ error: 'bad-request' }, 400);
    const r = reel ? await db.prepare('UPDATE reel_requests SET state = ?2, reel = ?3 WHERE id = ?1').bind(Number(one[1]), st, reel).run() : await db.prepare('UPDATE reel_requests SET state = ?2 WHERE id = ?1').bind(Number(one[1]), st).run();
    return (r.meta && r.meta.changes) ? jres({ ok: true }) : jres({ error: 'not-found' }, 404);
  }
  if (!primary || (!stage && request.headers.get('X-Requested-With') !== 'reel')) return jres({ error: 'forbidden' }, 403);
  const at = b.postAt, on = b.postOn;
  if (!rqDayOk(on) || !RQ_TIME.test(at || '') || on < today) return jres({ error: 'bad-request', need: 'postOn (today or later) and postAt HH:MM' }, 400);
  if (p === '/api/reel-requests') {
    if (!RQ_CH.includes(b.channel)) return jres({ error: 'bad-request', need: 'channel' }, 400);
    const note = nStr(b.note, 300) || '', dup = await db.prepare("SELECT id FROM reel_requests WHERE channel = ?1 AND post_on = ?2 AND state <> 'done'").bind(b.channel, on).first();
    if (dup) return jres({ error: 'taken', id: dup.id }, 409);   // one open request per channel and day
    const r = await db.prepare('INSERT INTO reel_requests (channel, post_on, post_at, note, created) VALUES (?1, ?2, ?3, ?4, ?5)').bind(b.channel, on, at, note.trim() || null, now).run();
    const fb = await (await fbDb(env)).prepare('INSERT INTO owner_feedback (created, channel, body) VALUES (?1, ?2, ?3)').bind(now, b.channel, rqFeedbackText(b.channel, on, at, note)).run();
    return jres({ ok: true, id: r.meta && r.meta.last_row_id, feedback: fb.meta && fb.meta.last_row_id });
  }
  if (p === '/api/reel-schedule') {
    if (typeof b.reel !== 'string' || !RQ_REEL.test(b.reel)) return jres({ error: 'bad-request', need: 'reel' }, 400);
    await db.prepare('INSERT INTO reel_schedule (reel, post_on, post_at, updated) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(reel) DO UPDATE SET post_on = ?2, post_at = ?3, updated = ?4').bind(b.reel, on, at, now).run();
    const fb = await (await fbDb(env)).prepare('INSERT INTO owner_feedback (created, channel, body) VALUES (?1, ?2, ?3)').bind(now, RQ_CH.includes(b.channel) ? b.channel : null, `SCHEDULE ${b.reel} ${on} ${at}`).run();
    return jres({ ok: true, feedback: fb.meta && fb.meta.last_row_id });
  }
  return jres({ error: 'not-found' }, 404);
}
let probeReady = false;
async function probeApi(request, env, url) {
  if (!env.DB) return jres({ error: 'no-db' }, 501);
  try { if (!probeReady) { await env.DB.exec('CREATE TABLE IF NOT EXISTS probe_log (id INTEGER PRIMARY KEY AUTOINCREMENT, at TEXT NOT NULL, found TEXT NOT NULL, acted INTEGER NOT NULL DEFAULT 0, what TEXT, keys TEXT)'); probeReady = true; } } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (request.method === 'GET') {
    const hours = Math.max(1, Math.min(840, Number(url.searchParams.get('hours')) || 24)), since = new Date(Date.now() - hours * 3600e3).toISOString();
    const { results } = await env.DB.prepare('SELECT id, at, found, acted, what, keys FROM probe_log WHERE at >= ?1 ORDER BY at, id LIMIT 2000').bind(since).all();
    return jres({ rows: (results || []).map((r) => ({ id: r.id, at: r.at, found: r.found, acted: !!r.acted, what: r.what || '', keys: r.keys ? r.keys.split(',') : [] })) });
  }
  if (request.method === 'POST') {
    let b = null; try { b = await request.json(); } catch { /* below */ }
    const found = b && nStr(b.found, 200);
    if (!found) return jres({ error: 'bad-request' }, 400);
    const at = b.at && !isNaN(Date.parse(b.at)) ? new Date(b.at).toISOString() : new Date().toISOString();
    const keys = Array.isArray(b.keys) ? b.keys.map((k) => String(k).replace(/[^A-Za-z0-9:_.-]/g, '').slice(0, 80)).filter(Boolean).slice(0, 12).join(',') : '';
    await env.DB.prepare('INSERT INTO probe_log (at, found, acted, what, keys) VALUES (?1, ?2, ?3, ?4, ?5)').bind(at, found, b.acted ? 1 : 0, nStr(b.what, 300) || null, keys || null).run();
    await env.DB.prepare('DELETE FROM probe_log WHERE at < ?1').bind(new Date(Date.now() - 45 * 864e5).toISOString()).run();
    return jres({ ok: true });
  }
  return jres({ error: 'bad-request' }, 400);
}

// ---- Live studio board (owner, 24 Nov 2026): sessions and workflows tell the app which stage each channel's reel of today is in, with
// POST /api/stage {reel, stage, model, line, pct, thumb?}. Auth is the secret STAGE_KEY as the header X-Stage-Key (workflows), or Authorization: Bearer <STAGE_KEY or REELS_READ_KEY>
// (sessions: one network secret per host; 26 Nov 2026); unset or empty secret = off). `reel` is a reel name or a channel (web / tech / c3), as early as the
// research, before the reel has a name. The app reads GET /api/stage (signed in): today's rows, newest first. Render % still comes from /api/journey.
// thumb = a small JPEG as base64 (at most 200 KB), kept in R2 under stage/ and shown on the card.
const STAGE_IDS = ['researching', 'topic', 'building', 'stills', 'video', 'checking', 'ready', 'skipped', 'posted', 'failed'],   // failed (task 13, 27 Nov 2026): the line starts with the step that failed ("building: no access to the repo")
      STAGE_THUMB_MAX = 200 * 1024;
let stageReady = false;
async function stageDb(env) {
  if (!env.DB) return null;
  if (!stageReady) { await env.DB.exec('CREATE TABLE IF NOT EXISTS studio_stage (reel TEXT PRIMARY KEY, ch TEXT NOT NULL, day TEXT NOT NULL, stage TEXT NOT NULL, model TEXT, line TEXT, pct INTEGER, thumb INTEGER NOT NULL DEFAULT 0, at TEXT NOT NULL)'); stageReady = true; }
  return env.DB;
}
async function stageKeyOk(request, env) {
  // two ways in (owner, 26 Nov 2026: a session environment holds ONE network secret per host, so sessions send Authorization: Bearer <key>):
  // the header X-Stage-Key (workflows) or Authorization: Bearer matching STAGE_KEY or REELS_READ_KEY. Unset or empty secrets open nothing.
  const clean = (v) => (typeof v === 'string' ? v.trim() : ''), key = clean(env.STAGE_KEY), rk = clean(env.REELS_READ_KEY), got = (request.headers.get('X-Stage-Key') || '').trim();
  const m = /^Bearer\s+(\S+)\s*$/i.exec(request.headers.get('Authorization') || ''), bearer = m ? m[1] : '';
  let ok = false;
  if (key && got && (await safeEqual(got, key))) ok = true;
  if (key && bearer && (await safeEqual(bearer, key))) ok = true;
  if (rk && bearer && (await safeEqual(bearer, rk))) ok = true;
  return ok;
}
const istDayNow = () => new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10);
const stageKey = (reel) => String(reel).replace(/[^a-z0-9-]/g, '');
async function stageApi(request, env, p, ctx) {
  let db;
  try { db = await stageDb(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  if (request.method === 'GET' && p === '/api/stage') {
    const { results } = await db.prepare("SELECT reel, ch, day, stage, model, line, pct, thumb, at FROM studio_stage WHERE day = ?1 AND ch <> 'project' ORDER BY at DESC LIMIT 12").bind(istDayNow()).all();
    return jres({ day: istDayNow(), rows: (results || []).map((r) => ({ reel: r.reel, ch: r.ch, stage: r.stage, model: r.model, line: r.line, pct: r.pct, thumb: r.thumb ? `/api/stage/thumb/${r.reel}` : null, at: r.at })) });
  }
  const th = /^\/api\/stage\/thumb\/([a-z0-9-]{1,80})$/.exec(p);
  if (request.method === 'GET' && th) {
    if (!env.REELS) return jres({ error: 'no-store' }, 503);
    const o = await env.REELS.get(`stage/${th[1]}.jpg`);
    if (!o) return jres({ error: 'not-found' }, 404);
    return new Response(o.body, { headers: { 'Content-Type': 'image/jpeg', 'Cache-Control': 'no-cache', 'X-Content-Type-Options': 'nosniff' } });
  }
  if (request.method === 'POST' && p === '/api/stage') {
    let b = null; try { b = await request.json(); } catch { /* handled below */ }
    const raw = b && typeof b.reel === 'string' ? b.reel.trim().toLowerCase() : '', pj = /^project:([a-z0-9-]{1,40})$/.exec(raw);   // project:<id> (owner, 26 Nov 2026): a project row
    const reel = pj ? 'project-' + pj[1] : stageKey(raw);
    if (pj ? !PROJECT_STAGES.includes(b.stage) : (!reel || reel.length > 80 || !STAGE_IDS.includes(b.stage))) return jres({ error: 'bad-request', stages: pj ? PROJECT_STAGES : STAGE_IDS }, 400);
    const ch = pj ? 'project' : ['web', 'tech', 'c3'].includes(reel) ? reel : chOfReel(reel, null);
    const pct = Number.isFinite(Number(b.pct)) && b.pct !== null && b.pct !== '' ? Math.max(0, Math.min(100, Math.round(Number(b.pct)))) : null;
    const model = nStr(b.model, 40), line = nStr(b.line, 140);
    let thumb = 0;
    if (typeof b.thumb === 'string' && b.thumb.length > 20 && env.REELS) {
      try { const bin = Uint8Array.from(atob(b.thumb.replace(/^data:image\/jpeg;base64,/, '')), (c) => c.charCodeAt(0));
        if (bin.length <= STAGE_THUMB_MAX && bin[0] === 0xff && bin[1] === 0xd8) { await env.REELS.put(`stage/${reel}.jpg`, bin, { httpMetadata: { contentType: 'image/jpeg' } }); thumb = 1; }
      } catch { /* no thumbnail */ }
    }
    const day = istDayNow();
    // a stage line without a new thumb keeps the one already stored for this reel today
    await db.prepare('INSERT INTO studio_stage (reel, ch, day, stage, model, line, pct, thumb, at) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9) ON CONFLICT(reel) DO UPDATE SET ch = excluded.ch, stage = excluded.stage, model = excluded.model, line = excluded.line, pct = excluded.pct, at = excluded.at, thumb = CASE WHEN excluded.thumb = 1 THEN 1 WHEN studio_stage.day = excluded.day THEN studio_stage.thumb ELSE 0 END, day = excluded.day')
      .bind(reel, ch, day, b.stage, model || null, line || null, pct, thumb, new Date().toISOString()).run();
    return jres({ ok: true, reel, ch, stage: b.stage });
  }
  return jres({ error: 'bad-request' }, 400);
}

// ---- Projects (owner, 26 Nov 2026): work that is not a channel reel (the 3D kit, an app fix) gets a row on the Today board. Its session keeps
// design/projects.json up to date in the same push as the work; this reads that file from main (no site access needed, so the second account can
// report too) and merges any newer `node scripts/stage.mjs project:<id> <stage>` row (D1 studio_stage, ch 'project'). The newer of the two wins.
// A done project leaves the board 2 days after its last update. GET /api/projects (signed in): { projects: [{ id, name, account, stage, line, pct, updatedAt, history, steps, next }] }
// Task 7 (27 Nov 2026): steps = its own ordered steps [{ name, state: done | now | next | failed }]; next = { who: other | main | owner | github, action, eta }.
const PROJECT_STAGES = ['planned', 'building', 'stills', 'render', 'checking', 'critic', 'done', 'waiting', 'failed'];
const STEP_STATES = ['done', 'now', 'next', 'failed'], NEXT_WHO = ['other', 'main', 'owner', 'github'];
const PROJECTS_RAW = 'https://raw.githubusercontent.com/imshekharsingh/aquariit-templates/main/design/projects.json', PROJECTS_TTL = 120;
async function projectsApi(request, env, fetchFile = fetch) {
  if (request.method !== 'GET') return jres({ error: 'bad-request' }, 400);
  let list = [];
  try { const r = await fetchFile(PROJECTS_RAW, { cf: { cacheTtl: PROJECTS_TTL, cacheEverything: true } }); if (r.ok) { const j = await r.json(); if (Array.isArray(j.projects)) list = j.projects; } } catch { /* the file is not reachable: the D1 rows only */ }
  let rows = [];
  try { const db = await stageDb(env); if (db) rows = (await db.prepare("SELECT reel, stage, line, pct, at FROM studio_stage WHERE ch = 'project' ORDER BY at DESC LIMIT 40").all()).results || []; } catch { /* no rows */ }
  const ok = (st) => PROJECT_STAGES.includes(st), by = new Map();
  for (const x of list) {
    if (!x || typeof x.id !== 'string' || !/^[a-z0-9-]{1,40}$/.test(x.id) || !ok(x.stage)) continue;
    by.set(x.id, { id: x.id, name: nStr(x.name, 80) || x.id, account: x.account === 'main' ? 'main' : 'other', stage: x.stage, line: nStr(x.line, 160) || '',
      pct: Number.isFinite(x.pct) ? Math.max(0, Math.min(100, Math.round(x.pct))) : null, updatedAt: typeof x.updatedAt === 'string' ? x.updatedAt : null,
      history: (Array.isArray(x.history) ? x.history : []).filter((h) => h && ok(h.stage)).slice(-20).map((h) => ({ at: typeof h.at === 'string' ? h.at : null, stage: h.stage, line: nStr(h.line, 160) || '' })),
      steps: (Array.isArray(x.steps) ? x.steps : []).filter((q) => q && nStr(q.name, 40) && STEP_STATES.includes(q.state)).slice(0, 12).map((q) => ({ name: nStr(q.name, 40), state: q.state })),
      next: x.next && nStr(x.next.action, 160) ? { who: NEXT_WHO.includes(x.next.who) ? x.next.who : 'other', action: nStr(x.next.action, 160), eta: nStr(x.next.eta, 40) || null } : null });
  }
  for (const r of rows) {
    const id = String(r.reel).replace(/^project-/, ''); if (!ok(r.stage)) continue;
    const p = by.get(id) || { id, name: id, account: 'main', stage: r.stage, line: '', pct: null, updatedAt: null, history: [], steps: [], next: null };
    if (!p.updatedAt || Date.parse(r.at) > Date.parse(p.updatedAt)) {
      p.stage = r.stage; p.line = r.line || p.line; p.pct = r.pct ?? null; p.updatedAt = r.at;
      p.history = p.history.concat([{ at: r.at, stage: r.stage, line: r.line || '' }]).slice(-20);
    }
    by.set(id, p);
  }
  const now = Date.now();
  const out = [...by.values()].filter((p) => !(p.stage === 'done' && p.updatedAt && now - Date.parse(p.updatedAt) > 2 * 864e5));
  return new Response(JSON.stringify({ projects: out }), { headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
}

// ---- Spare-usage night (owner, 1 Nov 2026): the owner's weekly Claude limit resets Wednesday 04:30 IST. From Tuesday 21:00 IST the app shows a card
// saying Claude uses the spare usage tonight, with one "Skip tonight" button (owner, 3 Nov 2026: opt-out; a skip flag for that week, stored here).
// /api/spare reports on = not skipped, and the "Spare check" workflow prints SPARE=yes unless skipped. The Worker's cron sends a Web Push reminder
// at 21:00 IST on Tuesdays to every subscribed device (VAPID keys: Worker secrets VAPID_PUBLIC_KEY / VAPID_PRIVATE_KEY) and logs each send here,
// so the card can show when the last reminder went out and to how many phones.
const IST_MS = 5.5 * 3600e3, DAY_MS = 864e5, SPARE_CRON = '30 15 * * *';   // wrangler.jsonc: the spare reminder's cron; every other cron is a post reminder
function spareWindow(now = Date.now()) {   // the next reset (Wed 04:30 IST) and whether its card is showing (from Tue 21:00 IST)
  const ist = now + IST_MS, midnight = ist - (ist % DAY_MS), dow = new Date(ist).getUTCDay();
  let reset = midnight + ((3 - dow + 7) % 7) * DAY_MS + 4.5 * 3600e3;
  if (reset <= ist) reset += 7 * DAY_MS;
  return { week: new Date(reset).toISOString().slice(0, 10), show: ist >= reset - 7.5 * 3600e3, until: new Date(reset - IST_MS).toISOString() };
}
let spareReady = false;
async function spareDb(env) {
  if (!env.DB) return null;
  if (!spareReady) { await env.DB.batch([
    env.DB.prepare('CREATE TABLE IF NOT EXISTS spare_skip (week TEXT PRIMARY KEY, at TEXT NOT NULL)'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS spare_push_log (at TEXT PRIMARY KEY, devices INTEGER NOT NULL, sent INTEGER NOT NULL, failed INTEGER NOT NULL, note TEXT)'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS push_subs (endpoint TEXT PRIMARY KEY, p256dh TEXT NOT NULL, auth TEXT NOT NULL, at TEXT NOT NULL)'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS cron_log (at TEXT NOT NULL, cron TEXT NOT NULL, scheduled TEXT, result TEXT)'),
    // D1 daily read limit (10 Dec 2026): without this index the 2-minute cron's prune scanned the whole 14-day log (~10k rows) every run, about 7M rows read a day
    env.DB.prepare('CREATE INDEX IF NOT EXISTS cron_log_at ON cron_log (at)'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS push_ack (at TEXT NOT NULL, tag TEXT NOT NULL, shown TEXT)'),
  ]); spareReady = true; }
  return env.DB;
}
async function spareApi(request, env, p, url) {
  if (p === '/api/push/key' && request.method === 'GET') return jres({ key: env.VAPID_PUBLIC_KEY || null });
  let db;
  try { db = await spareDb(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  if (request.method !== 'GET' && request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403);
  if (p === '/api/spare') {
    const w = spareWindow(), week = DAY_RE.test(url.searchParams.get('week') || '') ? url.searchParams.get('week') : w.week;
    if (request.method === 'PUT') {
      let b = null; try { b = await request.json(); } catch { /* handled below */ }
      const skip = b && typeof b.skip === 'boolean' ? b.skip : b && typeof b.on === 'boolean' ? !b.on : null;
      if (skip === null) return jres({ error: 'bad-request' }, 400);
      if (skip) await db.prepare('INSERT INTO spare_skip (week, at) VALUES (?1, ?2) ON CONFLICT(week) DO UPDATE SET at = excluded.at').bind(w.week, new Date().toISOString()).run();
      else await db.prepare('DELETE FROM spare_skip WHERE week = ?1').bind(w.week).run();
    }
    const row = await db.prepare('SELECT at FROM spare_skip WHERE week = ?1').bind(week).first();
    const last = await db.prepare('SELECT at, devices, sent, failed, note FROM spare_push_log ORDER BY at DESC LIMIT 1').first();
    return jres({ ...w, week, on: !row, skipped: !!row, at: row ? row.at : null, lastPush: last || null });
  }
  if (p === '/api/push/plan' && request.method === 'GET') {   // today's plan in plain words (Settings > Notifications, task 6)
    const day = istParts(Date.now()).day;
    return jres({ day, lines: planToday(day, SLOT_CONFIG.slots || {}, SLOT_CONFIG.tests || {}, NOTIFY_POLICY) });
  }
  if (p === '/api/push/prefs') {   // one switch per notification type (all on until switched off)
    const d = await notifyDb(env);
    if (request.method === 'PUT') {
      let b = null; try { b = await request.json(); } catch { /* handled below */ }
      if (!b || !NOTIFY_TYPES.includes(b.type) || typeof b.on !== 'boolean') return jres({ error: 'bad-request' }, 400);
      await d.prepare('INSERT INTO push_prefs (type, on_) VALUES (?1, ?2) ON CONFLICT(type) DO UPDATE SET on_ = excluded.on_').bind(b.type, b.on ? 1 : 0).run();
    }
    return jres({ prefs: await notifyPrefs(d) });
  }
  if (p === '/api/push/status' && request.method === 'GET') return jres(await pushStatus(env, db));   // read-only: the "Push check" workflow prints it
  if (p === '/api/push/ack' && request.method === 'POST') {   // the service worker's delivery receipt for each push it showed (kept 14 days)
    let b = null; try { b = await request.json(); } catch { /* handled below */ }
    if (!b || typeof b.tag !== 'string' || !/^[\w-]{1,90}$/.test(b.tag)) return jres({ error: 'bad-request' }, 400);
    await db.batch([db.prepare('INSERT INTO push_ack (at, tag, shown) VALUES (?1, ?2, ?3)').bind(new Date().toISOString(), b.tag, String(b.shown).slice(0, 100)),
      db.prepare('DELETE FROM push_ack WHERE at < ?1').bind(new Date(Date.now() - 14 * DAY_MS).toISOString())]);
    return jres({ ok: true });
  }
  if (p === '/api/push/test' && request.method === 'POST') {   // "Send a test notification": only to a device that is signed up
    let b = null; try { b = await request.json(); } catch { /* handled below */ }
    const r = b && typeof b.endpoint === 'string' ? await db.prepare('SELECT endpoint, p256dh, auth FROM push_subs WHERE endpoint = ?1').bind(b.endpoint).first() : null;
    if (!r) return jres({ error: 'not-subscribed' }, 404);
    if (!env.VAPID_PUBLIC_KEY || !env.VAPID_PRIVATE_KEY) return jres({ ok: true, sent: null });
    const status = await sendPush({ endpoint: r.endpoint, keys: { p256dh: r.p256dh, auth: r.auth } }, await testPayload(env, db), env, 600).catch(() => 0);
    if (status === 404 || status === 410) await db.prepare('DELETE FROM push_subs WHERE endpoint = ?1').bind(r.endpoint).run();
    return jres({ ok: true, sent: status });
  }
  if (p === '/api/push/subscribe') {
    let b = null; try { b = await request.json(); } catch { /* handled below */ }
    const ep = b && typeof b.endpoint === 'string' && b.endpoint.length < 1000 && PUSH_HOST.test(b.endpoint) ? b.endpoint : null;
    if (!ep) return jres({ error: 'bad-request' }, 400);
    if (request.method === 'DELETE') { await db.prepare('DELETE FROM push_subs WHERE endpoint = ?1').bind(ep).run(); return jres({ ok: true }); }
    const k = b.keys || {};
    if (request.method !== 'POST' || !/^[\w-]{80,100}$/.test(k.p256dh || '') || !/^[\w-]{16,30}$/.test(k.auth || '')) return jres({ error: 'bad-request' }, 400);
    await db.prepare('INSERT INTO push_subs (endpoint, p256dh, auth, at) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(endpoint) DO UPDATE SET p256dh = excluded.p256dh, auth = excluded.auth, at = excluded.at')
      .bind(ep, k.p256dh, k.auth, new Date().toISOString()).run();
    if (!env.VAPID_PUBLIC_KEY || !env.VAPID_PRIVATE_KEY) return jres({ ok: true, sent: null });
    if (url.searchParams.get('quiet') === '1') return jres({ ok: true });   // the app re-saves an existing subscription on open: no message
    const status = await sendPush({ endpoint: ep, keys: k }, { title: 'Notifications are on', body: 'You will get a reminder when each reel is ready to post, and the Tuesday 9 PM spare-usage reminder.', url: '/' }, env, 600).catch(() => 0);
    return jres({ ok: true, sent: status });
  }
  return jres({ error: 'bad-request' }, 400);
}
async function sparePush(env) {   // the cron runs daily at 15:30 UTC (21:00 IST); it only sends on Tuesdays (IST)
  const w = spareWindow(Date.now() + 120e3);   // a cron may fire a moment early
  if (!w.show) return { sent: 0, skipped: true };
  const db = await spareDb(env);
  if (!db) return { sent: 0 };
  const log = (devices, sent, failed, note) => db.prepare('INSERT OR REPLACE INTO spare_push_log (at, devices, sent, failed, note) VALUES (?1, ?2, ?3, ?4, ?5)')
    .bind(new Date().toISOString(), devices, sent, failed, note || null).run().catch(() => {});
  if (!env.VAPID_PUBLIC_KEY || !env.VAPID_PRIVATE_KEY) { await log(0, 0, 0, 'no-keys'); return { sent: 0, skipped: true }; }
  const { results } = await db.prepare('SELECT endpoint, p256dh, auth FROM push_subs').all();
  let sent = 0, failed = 0;
  for (const r of results || []) {
    const status = await sendPush({ endpoint: r.endpoint, keys: { p256dh: r.p256dh, auth: r.auth } },
      { title: 'Spare usage night', body: 'Tonight Claude uses your spare usage. Tap to skip.', url: '/' }, env).catch(() => 0);
    if (status === 404 || status === 410) { failed++; await db.prepare('DELETE FROM push_subs WHERE endpoint = ?1').bind(r.endpoint).run(); }   // unsubscribed device
    else if (status >= 200 && status < 300) sent++;
    else failed++;
  }
  await log((results || []).length, sent, failed);
  return { sent, failed };
}

// ---- Post-time reminders (owner, 5 Nov 2026: "less clarity on what should be uploaded when"; a 19:00 reel went out at 13:00). Each reel has an
// exact slot: "postAt" (HH:MM IST) in captions.json, else its channel's default (web 13:00, or 19:00 when its note says so; tech 19:00; c3 20:00: E15).
// The crons fire 10 minutes before each slot ("20 7 * * *" UTC = 12:50 IST, the one slot for every channel from 8 Nov 2026) and sends "Post now: <title>" for each
// reel due then and not marked uploaded; the tap opens /#reel=<name> (the app scrolls to it, opens and highlights it). Each send is logged in D1.
// The same slot rule lives in templates/index.html and scripts/check.mjs (which also checks every postAt has a cron).
const CH_NAME = { web: '@webin20sec', tech: '@techin20sec', c3: '@itturns.out', story: '@onelastthing.stories', toggle: '@re.toggle' };
export function postSlot(name, m) {
  if (m && /^\d{2}:\d{2}$/.test(m.postAt || '')) return m.postAt;
  const ch = m && CH_NAME[m.channel] ? m.channel : /^showreel-toggle-/.test(name) ? 'toggle' : /^showreel-(tech-|t\d)/.test(name) ? 'tech' : /^showreel-c3-/.test(name) ? 'c3' : 'web';
  return (SLOT_CONFIG.slots && SLOT_CONFIG.slots[ch]) || '13:00';   // design/slots.json (25 Nov 2026): tech 15:00, Turns Out 17:00, web 19:00
}
const chOfReel = (name, m) => (m && CH_NAME[m.channel] ? m.channel : /^showreel-toggle-/.test(name) ? 'toggle' : /^showreel-(tech-|t\d)/.test(name) ? 'tech' : /^showreel-c3-/.test(name) ? 'c3' : 'web');
const hookLine = (c) => String(c || '').split('\n')[0].replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}️]/gu, '').trim();
async function reelTitle(env, name, m) {
  let t = hookLine(m.caption);
  if (!t && env.REELS) { try { const o = await env.REELS.get('c/' + name + '.json'); if (o) t = hookLine((await o.json()).caption); } catch { /* fall back */ } }
  if (!t && m.concept) t = String(m.concept).split(' · ').pop();
  return t || name.replace(/^showreel-(tech-|c3-|toggle-|t\d+-)?(\d+-)?/, '').replace(/-/g, ' ');
}
const CH_SHORT = { web: 'Web', tech: 'Tech', c3: 'Turns Out', story: 'One Last Thing', toggle: 're.toggle' };
// every push is one short line: channel and reel, then the state, "Web · Anchor flip: draft #5 waiting" (client, 18 Dec 2026: "Draft 5 is waiting"
// did not say which reel; no caption, no instructions, less clutter)
export const reelShort = (name) => { const t = String(name || '').replace(/^showreel-(tech-|c3-|toggle-|t\d+-)?(\d+-)?/, '').replace(/-v\d+$/, '').replace(/-/g, ' ').trim(); return t ? t.charAt(0).toUpperCase() + t.slice(1) : name; };
export const pushWho = (name, m) => `${CH_SHORT[chOfReel(name, m || {})]} · ${reelShort(name)}`;
export function postPayload(name, m, title) {
  return { title: `${pushWho(name, m)}: ready to post`, body: '', url: '/#reel=' + name, tag: 'ready-' + name };
}
// ---- Review before posting (client, 23 Dec 2026 20:27 IST: "I cannot rely on you and your judgment of the reels. So I look at the reel first, I give a
// quick feedback, and I decide the time when it needs to be uploaded. You take care of the upload ... populate it calendar wise"). Every reel on every channel
// waits in the app's calendar until the client approves it with a time, or sends it back with a note. An approval holds only for the exact files he saw:
// the video (v/<reel>.mp4), the cover (c/<reel>-cover.jpg) and the caption + hashtags; a change to any of them asks again. The studio's own uploader
// (autoPostPlan) posts only an approved reel, at the approved day and time. A send-back is commented to the builder at once (app-verdict.yml cmd=verdict).
// reel_review = the current decision per reel; review_log = every decision (first-time approvals per channel are counted from it).
export const REVIEW_TIME = /^([01]\d|2[0-3]):[0-5]\d$/, REVIEW_DAY = /^\d{4}-\d{2}-\d{2}$/;
// what is reviewed: a reel by its name, or a trial post by its day (one reel can go out as a main post and later as a trial repost; agreed with the
// auto-post thread 23 Dec): "trial:<YYYY-MM-DD>" (the daily trial) and "trial:<YYYY-MM-DD>-r" (a winner repost). -> { key, reel, m, first, postOn } or null
export const REVIEW_KEY = /^(showreel-[a-z0-9-]{1,60}|trial:\d{4}-\d{2}-\d{2}(?:-r)?)$/;
// a trial slot that a different reel took over (the plan entry's "since", an ISO time): an approval made before then was for the old reel, so it never
// counts and never shows (24 Dec 2026: the button jump's 6 PM on the day the Pay button took)
export function reviewStale(row, plan = TRIAL_PLAN) {
  const t = /^trial:(\d{4}-\d{2}-\d{2})(-r)?$/.exec((row && row.reel) || ''); if (!t) return false;
  const q = ((t[2] ? plan.reposts : plan.queue) || []).find((x) => x && x.day === t[1] && x.reel), s = Date.parse((q && q.since) || '');
  return Number.isFinite(s) && Date.parse(row.at || '') < s;
}
// a new reel waiting for its trial slot is approved only as that trial ("trial:<day>" or "-r"): under its own name it could go out a second time as a
// normal post (24 Dec 2026). -> the trial's key, or null
export function trialOnly(name, plan = TRIAL_PLAN, now = Date.now()) {
  const day = new Date(now + 5.5 * 3600e3).toISOString().slice(0, 10);
  for (const [l, x] of [[plan.queue, ''], [plan.reposts, '-r']]) { const q = (l || []).find((y) => y && y.reel === name && y.kind === 'experiment' && y.day >= day); if (q) return 'trial:' + q.day + x; }
  return null;
}
// SEVERAL A DAY (client 27 Dec 2026, re.toggle "every couple of hours"): approved after its time, a piece takes the next free slot, 2 h or more from every
// other piece of the channel (approved, or planned and still ahead), 11:30 AM to 10:30 PM. captions.json `onlyOn` (a day) = it never moves to another day.
// The app shows the new time first (templates/studio/index.html, the same freeSlot); this is the last word.
export const SPACED = { toggle: 1 };
export function freeSlot(busy, from, only) {
  var H = 36e5, t = Math.ceil(from / 18e5) * 18e5;
  for (var i = 0; i < 672; i++, t += 18e5) { var d = new Date(t + 5.5 * H), day = d.toISOString().slice(0, 10), m = d.getUTCHours() * 60 + d.getUTCMinutes();
    if (only && day > only) return null;
    if (m >= 690 && m <= 1350 && (!only || day === only) && busy.every(function(b){ return Math.abs(b - t) >= 2 * H; })) return t; }
  return null; }
export function lateSlot(reel, ch, day, time, caps, rows, now = Date.now()) {   // -> null (in time) | { day, time } | { none: true }
  const at = (d, t) => Date.parse(`${d}T${t}:00+05:30`); if (!SPACED[ch] || !(at(day, time) < now - 5 * 60e3)) return null;
  const busy = []; for (const [n, m] of Object.entries(caps)) { if (n === reel || !m || m.channel !== ch || m.sample || m.hidden || (rows[n] && rows[n].state === 'rework')) continue;   // one being reworked holds no slot
    const r = rows[n], own = r && r.state === 'approved' && r.day && r.time, t = own ? at(r.day, r.time) : at(r && r.day ? r.day : m.postOn, m.postAt || '14:00'); if (own || t > now) busy.push(t); }
  const t = freeSlot(busy, now + 10 * 60e3, caps[reel] && caps[reel].onlyOn); if (t == null) return { none: true };
  const i = new Date(t + 5.5 * 36e5).toISOString(); return { day: i.slice(0, 10), time: i.slice(11, 16) };
}
// THE QUEUE (client 27 Dec 2026, 20:44 IST, re.toggle: "Just look at the approval and make sure that the previous upload was 2 hours before the next one ... if it's not
// approved, then you pause"). A channel with queue_gap_min in design/auto-post.json has no clock times: an approved piece goes up that long after the channel's last upload,
// day or night. First approved, first out, so a new yes never moves an earlier one back. His stored approval is never touched. captions.json: `onlyOn` (a day) = it goes that day only, and first; `queueFrom`
// ("YYYY-MM-DD HH:MM") = not before. The timer, the last question before publishing and the app all get the time from here (listApprovals, reviewOf, GET /api/review).
export const queueGap = (ch, cfg = AUTO_CONFIG) => { const n = Number(((cfg.channels || {})[ch] || {}).queue_gap_min); return n > 0 ? n * 60e3 : 0; };
const istMs = (d, t) => Date.parse(`${d}T${t}:00+05:30`), istAt = (ms) => { const i = new Date(ms + 5.5 * 36e5).toISOString(); return { day: i.slice(0, 10), time: i.slice(11, 16) }; };
// items: [{ key, plan, at, from, only, running }] (ms), last = the channel's last upload (ms) or 0. -> [{ key, due }] in order; one whose own day is over is left out
export function queueOrder(items, last, gap, now) {
  const left = items.slice().sort((a, b) => a.at - b.at || a.plan - b.plan || (a.key < b.key ? -1 : 1)), out = [];
  let t = last ? Math.round(last / 3e5) * 3e5 + gap : 0;
  while (left.length) {
    const go = (x) => Math.max(t, Math.floor(x.at / 6e4) * 6e4, x.from || 0), first = Math.min(...left.map(go));
    let i = left.findIndex((x) => x.running); if (i < 0) i = left.findIndex((x) => x.only && go(x) === first); if (i < 0) i = left.findIndex((x) => go(x) === first);
    const x = left.splice(i, 1)[0], due = Math.max(go(x), now - 12 * 36e5);   // a slot missed long ago (paused, a dead key) never runs out of its 24 h, which would block the whole queue
    if (x.only && !x.running && istAt(Math.max(due, now)).day > x.only) continue;
    out.push({ key: x.key, due }); t = Math.max(due, x.running ? 0 : Math.ceil(now / 3e5) * 3e5) + gap; }
  return out; }
let queueIndexed = false;
// list: approvals that are valid now [{ key, day, time, at }]. -> { times: { key: { day, time } }, over: [keys whose own day is over], ch: { toggle: { gap, last, free, next } } }.
// A read fault throws, like every read the uploader decides on.
async function queueOf(env, caps, list, now = Date.now(), always = false) {   // always: the app also wants the next free time when nothing is approved
  const out = { times: {}, over: [], ch: {} };
  for (const ch of Object.keys(AUTO_CONFIG.channels || {})) {
    const gap = queueGap(ch); if (!gap) continue;
    const names = Object.keys(caps).filter((n) => caps[n] && caps[n].channel === ch && !caps[n].sample), mine = list.filter((v) => names.includes(v.key) && !caps[v.key].hidden && v.day && v.time); if (!mine.length && !always) continue;
    const db = await autoDb(env); if (!db) throw new Error('no db');
    if (!queueIndexed) { await db.prepare('CREATE INDEX IF NOT EXISTS ig_publish_ch ON ig_publish (ch, at)').run(); queueIndexed = true; }
    const all = async (q, l) => { const r = []; for (let i = 0; i < l.length; i += 90) { const c = l.slice(i, i + 90), a = await db.prepare(q + ` IN (${c.map((_, k) => '?' + (k + 1)).join(',')})`).bind(...c).all(); if (!a || !Array.isArray(a.results)) throw new Error('no queue read'); r.push(...a.results); } return r; };
    const { results: recent } = await db.prepare('SELECT reel, state, at FROM ig_publish WHERE ch = ?1 ORDER BY at DESC LIMIT 20').bind(ch).all(); if (!Array.isArray(recent)) throw new Error('no queue read');
    const rows = Object.fromEntries(recent.map((r) => [r.reel, r])), marks = Object.fromEntries((await marksOf(db, names)).map((r) => [r.id, r.at]));
    const open = mine.filter((v) => !marks[v.key] && !(rows[v.key] && rows[v.key].state === 'posted')), keys = open.map((v) => v.key), miss = keys.filter((k) => !rows[k]);
    for (const r of await all('SELECT reel, state, at FROM ig_publish WHERE reel', miss)) rows[r.reel] = r;
    const held = new Set((await all('SELECT reel FROM auto_hold WHERE reel', keys)).map((r) => r.reel)), tries = Object.fromEntries((await all('SELECT reel, n FROM auto_try WHERE reel', [...new Set([...keys, ...recent.filter((r) => r.state === 'failed').map((r) => r.reel)])])).map((r) => [r.reel, r.n]));
    // the last upload: a real post, one he marked by hand, one running now, or a piece out of tries (its last try may still have reached Instagram)
    const max = AUTO_CONFIG.max_attempts || 2, live = (r) => r.state !== 'posted' && r.state !== 'failed' && now - Date.parse(r.at) < POST_STALE_MS;
    const spent = (k) => (tries[k] || 0) >= max && !(rows[k] && live(rows[k]));
    const items = open.filter((v) => !held.has(v.key) && !spent(v.key) && rows[v.key]?.state !== 'posted').map((v) => { const m = caps[v.key]; return { key: v.key, plan: istMs(v.day, v.time), at: Date.parse(v.at) || 0, only: m.onlyOn || null,
      from: m.queueFrom ? istMs(...String(m.queueFrom).split(' ')) : m.onlyOn ? istMs(m.onlyOn, '00:00') : 0, running: !!(rows[v.key] && live(rows[v.key])) }; });
    const run = new Set(items.filter((x) => x.running).map((x) => x.key));
    const last = Math.max(0, ...Object.values(marks).map((a) => Date.parse(a) || 0), ...Object.values(rows).filter((r) => r.state === 'posted' || (live(r) && !run.has(r.reel)) || (r.state === 'failed' && (spent(r.reel) || (tries[r.reel] > 0 && !items.some((x) => x.key === r.reel))))).map((r) => Date.parse(r.at) || 0));
    const l = queueOrder(items.filter((x) => Number.isFinite(x.from) && (!x.only || Number.isFinite(istMs(x.only, '00:00')))), last, gap, now);   // a mistyped day never stops the others
    for (const x of l) out.times[x.key] = istAt(x.due);
    out.over.push(...items.filter((x) => !l.some((y) => y.key === x.key)).map((x) => x.key));
    const end = l.length ? Math.max(l[l.length - 1].due, now) + gap : last ? Math.round(last / 3e5) * 3e5 + gap : 0;
    out.ch[ch] = { gap: gap / 60e3, last: last ? new Date(last).toISOString() : null, next: l.length ? l[0].key : null, free: new Date(Math.max(end, now)).toISOString(), order: l.map((x) => x.key) };
  }
  return out;
}
const OVER = 'its own day is over: give it a new day';
export function reviewTarget(key, caps, plan = TRIAL_PLAN) {
  if (!REVIEW_KEY.test(key || '')) return null;
  const t = /^trial:(\d{4}-\d{2}-\d{2})(-r)?$/.exec(key);
  if (!t) return caps[key] ? { key, reel: key, m: caps[key], first: '', postOn: caps[key].postOn } : null;
  const q = (((t[2] ? plan.reposts : plan.queue) || []).find((x) => x && x.day === t[1] && x.reel));
  return q && caps[q.reel] ? { key, reel: q.reel, m: caps[q.reel], first: q.first_line || '', postOn: t[1] } : null;
}
let reviewReady = false;
async function reviewDb(env) {
  if (!env.DB) return null;
  // one statement per exec, like every other table here (live 23 Dec 2026: the batched CREATE TABLE answered db-unavailable)
  const ddl = (q) => (typeof env.DB.exec === 'function' ? env.DB.exec(q) : env.DB.prepare(q).run());
  if (!reviewReady) { await ddl('CREATE TABLE IF NOT EXISTS reel_review (reel TEXT PRIMARY KEY, state TEXT NOT NULL, day TEXT, time TEXT, sig TEXT, note TEXT, at TEXT NOT NULL)')
    .then(() => ddl('CREATE TABLE IF NOT EXISTS review_log (id INTEGER PRIMARY KEY AUTOINCREMENT, reel TEXT NOT NULL, ch TEXT, act TEXT NOT NULL, note TEXT, sig TEXT, at TEXT NOT NULL)')); reviewReady = true; } return env.DB;
}
export function capSig(m, first = '') { const t = String(first || '') + '\n' + String((m && m.caption) || '') + '\n' + ((m && m.hashtags) || []).join(' '); let h = 2166136261; for (let i = 0; i < t.length; i++) { h ^= t.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; } return h.toString(36); }
// what he approves: "v<video upload ms>.c<cover upload ms>.t<caption hash>"; null when there is no video yet
export async function reviewSig(env, reel, m, first = '') {
  if (!env.REELS) return null;
  const [v, c] = await Promise.all([env.REELS.head('v/' + reel + '.mp4'), env.REELS.head('c/' + reel + '-cover.jpg')]);   // a store fault throws: it must never look like a changed file
  if (!v) return null;
  return `v${v.uploaded ? new Date(v.uploaded).getTime() : 0}.c${c && c.uploaded ? new Date(c.uploaded).getTime() : 0}.t${capSig(m, first)}`;
}
// { reel: { state, day, time, note, at, sig } } for the given reels (all when names is null)
async function reviewRows(db, names) {
  const { results } = await db.prepare('SELECT * FROM reel_review').all();   // a read fault throws (503 / next tick): it must never look like "not approved"
  const out = {}; for (const r of results || []) if ((!names || names.includes(r.reel)) && !reviewStale(r) && !trialOnly(r.reel)) out[r.reel] = r; return out;
}
// the state he sees: an approval whose files changed is 'changed'; a reel sent back whose video, cover or caption has since been
// replaced (a new upload) is 'back' = reworked, waiting for his OK again on its day
export function reviewState(row, sig) { if (!row) return 'waiting'; if (row.state === 'approved') return reviewValid(row, sig).ok ? 'approved' : 'changed';
  if (row.state === 'rework' && sig && row.sig && sig !== row.sig) return 'back'; return row.state; }
// an approval that still matches the files: { ok, day, time, why }
export function reviewValid(row, sig) {
  if (!row) return { ok: false, why: 'not reviewed in the app yet' };
  if (row.state !== 'approved') return { ok: false, why: row.state === 'rework' ? 'sent back for rework in the app' : 'not approved in the app' };
  if (!sig) return { ok: false, why: 'the video is not in the store' };
  if (row.sig !== sig) return { ok: false, why: 'the video, cover or caption changed after it was approved: approve it again' };
  return { ok: true, day: row.day, time: row.time };
}
// the one truth the app shows and the studio's poster reads (agreed 23 Dec): { key, reel, state, day, time, valid, why }
export async function reviewOf(env, key, caps = null, now = Date.now()) {
  const db = await reviewDb(env); const cp = caps || await captionsOf(env), tg = reviewTarget(key, cp);
  if (!db || !tg) return { key, reel: tg ? tg.reel : null, state: 'unknown', valid: false, why: 'unknown reel' };
  const row = (await reviewRows(db, [key]))[key] || null, sig = await reviewSig(env, tg.reel, tg.m, tg.first), v = reviewValid(row, sig);
  if (v.ok && !/^trial:/.test(key) && queueGap((cp[key] || {}).channel)) { const a = (await listApprovals(env, cp, now)).find((x) => x.key === key); if (a) return { key, reel: a.reel, state: a.state, day: a.day, time: a.time, at: a.at, note: row.note, sig: row.sig, currentSig: sig, valid: a.valid, why: a.why, queued: !!a.queued }; }
  return { key, reel: tg.reel, state: reviewState(row, sig), day: row && row.day, time: row && row.time, at: row ? row.at : null, note: row && row.note, sig: row && row.sig, currentSig: sig, valid: v.ok, why: v.ok ? '' : v.why };
}
// every approval, checked against the files now: [{ key, reel, day, time, at, valid, why }] (the poster's scan)
export async function listApprovals(env, caps = null, now = Date.now()) {
  const db = await reviewDb(env); if (!db) return [];
  const cp = caps || await captionsOf(env), rows = Object.values(await reviewRows(db, null)).filter((r) => r.state === 'approved');
  const l = await Promise.all(rows.map(async (r) => { const tg = reviewTarget(r.reel, cp), sig = tg ? await reviewSig(env, tg.reel, tg.m, tg.first) : null, v = reviewValid(r, sig);
    return { key: r.reel, reel: tg ? tg.reel : null, state: v.ok ? 'approved' : 'changed', day: r.day, time: r.time, at: r.at, valid: v.ok, why: v.ok ? '' : v.why }; }));
  const q = await queueOf(env, cp, l.filter((x) => x.valid), now);
  for (const x of l) { if (q.times[x.key]) Object.assign(x, q.times[x.key], { queued: true }); else if (q.over.includes(x.key)) Object.assign(x, { valid: false, why: OVER }); }
  return l;
}
export function reviewWake(env, reel, text, fetchFn = fetch) {
  const token = wakeToken(env); if (!token) return null;
  const once = () => fetchFn(`https://api.github.com/repos/${POST_REPO}/actions/workflows/app-verdict.yml/dispatches`, { method: 'POST',
    headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json' },
    body: JSON.stringify({ ref: 'main', inputs: { cmd: 'verdict', reel, text: text.slice(0, 900) } }) }).then((r) => r.status, () => 0);
  return once().then((s) => (s >= 200 && s < 300 ? s : once()));   // a refused start is tried once more (26 Dec 2026)
}
// first-time approvals per channel: a reel counts once, by its FIRST decision (approved first = first time)
export function reviewStats(log, chOf) {
  const first = {}; for (const r of log) if (!first[r.reel]) first[r.reel] = r;
  const out = {}; for (const r of Object.values(first)) { const k = r.ch || chOf(r.reel); out[k] = out[k] || { reviewed: 0, firstTime: 0 }; out[k].reviewed++; if (r.act === 'approve') out[k].firstTime++; }
  return out;
}
// GET /api/review            -> { reviews: { reel: { state, day, time, note, at, valid, why } }, stats }
// GET /api/review/<reel>     -> { reel, state, day, time, sig, currentSig, valid, why } (the uploader's check)
// POST { reel, act: 'approve', day, time } | { reel, act: 'rework', note } | { reel, act: 'undo' }   (the client only)
async function reviewApi(request, env, p, ctx) {
  let db; try { db = await reviewDb(env); } catch (e) { return jres({ error: 'db-unavailable', why: String((e && e.message) || e).slice(0, 200) }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  const caps = await captionsOf(env).catch(() => ({}));
  const one = /^\/api\/review\/(.+)$/.exec(p);
  if (request.method === 'GET' && one) { const key = decodeURIComponent(one[1]); if (!REVIEW_KEY.test(key)) return jres({ error: 'bad-request' }, 400);
    try { return jres(await reviewOf(env, key, caps)); } catch (e) { return jres({ error: 'db-unavailable', why: String((e && e.message) || e).slice(0, 200) }, 503); } }
  if (request.method === 'GET') {
    let rows; try { rows = await reviewRows(db, null); } catch (e) { return jres({ error: 'db-unavailable', why: String((e && e.message) || e).slice(0, 200) }, 503); }
    const reviews = {};
    await Promise.all(Object.values(rows).map(async (r) => { const tg = reviewTarget(r.reel, caps), sig = (r.state === 'approved' || r.state === 'rework') && tg ? await reviewSig(env, tg.reel, tg.m, tg.first) : null, v = reviewValid(r, sig);
      reviews[r.reel] = { state: reviewState(r, sig), day: r.day, time: r.time, note: r.note, at: r.at, valid: v.ok, why: v.ok ? '' : v.why }; }));
    const { results } = await db.prepare('SELECT reel, ch, act, at FROM review_log WHERE act IN (\'approve\', \'rework\') ORDER BY id').all().catch(() => ({ results: [] }));
    let queue = {}; try { const q = await queueOf(env, caps, Object.entries(reviews).filter(([, v]) => v.valid).map(([key, v]) => ({ key, ...v })), Date.now(), true); queue = q.ch;
      for (const [k, t] of Object.entries(q.times)) Object.assign(reviews[k], t, { queued: true }); for (const k of q.over) Object.assign(reviews[k], { valid: false, why: OVER }); } catch (e) { return jres({ error: 'db-unavailable', why: String((e && e.message) || e).slice(0, 200) }, 503); }
    return jres({ reviews, queue, stats: reviewStats(results || [], (n) => /^trial:/.test(n) ? 'web' : chOfReel(n, caps[n] || {})) });
  }
  if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel' || !(await isPrimary(request, env))) return jres({ error: 'forbidden' }, 403);
  let b = null; try { b = await request.json(); } catch { /* below */ }
  // { act: 'selftest' }: write, read back and delete one test row (state 'selftest', a key no reel or trial can have), so a live check proves the
  // store saves without making a decision; the uploader reads approved rows only and never sees it; nothing goes to review_log
  if (b && b.act === 'selftest') { const k = 'selftest:' + Date.now().toString(36), t0 = new Date().toISOString();
    try { await db.prepare('INSERT INTO reel_review (reel, state, day, time, sig, note, at) VALUES (?1, \'selftest\', NULL, NULL, NULL, NULL, ?2)').bind(k, t0).run();
      const got = await db.prepare('SELECT state FROM reel_review WHERE reel = ?1').bind(k).first(); await db.prepare('DELETE FROM reel_review WHERE reel = ?1').bind(k).run();
      const gone = !(await db.prepare('SELECT 1 AS x FROM reel_review WHERE reel = ?1').bind(k).first());
      return jres({ ok: !!(got && got.state === 'selftest') && gone, wrote: !!got, deleted: gone }); }
    catch (e) { return jres({ ok: false, why: String((e && e.message) || e).slice(0, 200) }, 500); } }
  const key = b && typeof b.key === 'string' ? b.key : b && typeof b.reel === 'string' ? b.reel : '', tg = reviewTarget(key, caps);
  if (!tg) return jres({ error: 'bad-request', why: 'unknown reel' }, 400);
  const reel = key, m = tg.m, ch = /^trial:/.test(key) ? 'web' : chOfReel(tg.reel, m), t = new Date().toISOString(), who = /^trial:/.test(key) ? `${tg.reel} (${/-r$/.test(key) ? 'repost' : 'trial'} ${tg.postOn})` : tg.reel;
  if (b.act === 'approve') {
    if (trialOnly(key)) return jres({ error: 'trial-only', why: 'this reel goes out as a trial: refresh the app and approve it there' }, 409);
    let day = REVIEW_DAY.test(b.day || '') ? b.day : tg.postOn, time = String(b.time || '');
    if (!REVIEW_DAY.test(day || '') || !REVIEW_TIME.test(time)) return jres({ error: 'bad-request', why: 'a day and a time (HH:MM) are needed' }, 400);
    const sig = await reviewSig(env, tg.reel, m, tg.first); if (!sig) return jres({ error: 'no-video', why: 'the video is not in the store yet' }, 409);
    const inQ = queueGap(ch) && !/^trial:/.test(key), mv = SPACED[ch] && !inQ ? lateSlot(reel, ch, day, time, caps, await reviewRows(db, null)) : null;
    if (mv && mv.none) return jres({ error: 'day-over', why: 'its day is over, and this one only fits that day' }, 409);
    if (mv) { day = mv.day; time = mv.time; }
    await db.batch([db.prepare('INSERT INTO reel_review (reel, state, day, time, sig, note, at) VALUES (?1, \'approved\', ?2, ?3, ?4, NULL, ?5) ON CONFLICT(reel) DO UPDATE SET state = \'approved\', day = ?2, time = ?3, sig = ?4, note = NULL, at = ?5').bind(reel, day, time, sig, t),
      db.prepare('INSERT INTO review_log (reel, ch, act, note, sig, at) VALUES (?1, ?2, \'approve\', ?3, ?4, ?5)').bind(reel, ch, `${day} ${time}`, sig, t)]);
    if (inQ) { const q = await listApprovals(env, caps).then((l) => l.find((x) => x.key === key && x.queued), () => null); if (q) { day = q.day; time = q.time; } }
    const w = reviewWake(env, tg.reel, `REVIEW ${who}: APPROVED for ${day} ${time} IST`); if (w && ctx) ctx.waitUntil(w);
    return jres({ ok: true, reel, state: 'approved', day, time });
  }
  // "not fit" (client 23 Dec 20:33 IST: "I'm not going to give any feedbacks, just that say that it's not fit"): a note is optional; he says whether the
  // reworked reel keeps its day or moves (day = the day it should go out). The studio works out what is wrong itself.
  if (b.act === 'rework' || b.act === 'notfit') {
    const note = typeof b.note === 'string' ? b.note.trim().slice(0, 800) : '', day = REVIEW_DAY.test(b.day || '') ? b.day : tg.postOn;
    const seen = await reviewSig(env, tg.reel, m, tg.first);
    await db.batch([db.prepare('INSERT INTO reel_review (reel, state, day, time, sig, note, at) VALUES (?1, \'rework\', ?2, NULL, ?5, ?3, ?4) ON CONFLICT(reel) DO UPDATE SET state = \'rework\', day = ?2, time = NULL, sig = ?5, note = ?3, at = ?4').bind(reel, day, note || null, t, seen),
      db.prepare('INSERT INTO review_log (reel, ch, act, note, sig, at) VALUES (?1, ?2, \'rework\', ?3, NULL, ?4)').bind(reel, ch, `${day}${note ? ' ' + note : ''}`, t)]);
    const w = reviewWake(env, tg.reel, `REVIEW ${who}: SEND BACK: not fit (${day === tg.postOn ? 'keep ' + day : 'move to ' + day})${note ? ': ' + note : ''}. Find what is wrong yourself and rework it.`); if (w && ctx) ctx.waitUntil(w);
    return jres({ ok: true, reel, state: 'rework', day });
  }
  if (b.act === 'undo') {
    await db.batch([db.prepare('DELETE FROM reel_review WHERE reel = ?1').bind(reel), db.prepare('INSERT INTO review_log (reel, ch, act, note, sig, at) VALUES (?1, ?2, \'undo\', NULL, NULL, ?3)').bind(reel, ch, t)]);
    const w = reviewWake(env, tg.reel, `REVIEW ${who}: decision undone, waiting for review again`); if (w && ctx) ctx.waitUntil(w);
    return jres({ ok: true, reel, state: 'waiting' });
  }
  return jres({ error: 'bad-request' }, 400);
}
// ---- Shorts posts (client, 23 Dec 2026 20:36 IST: "each reel starting today uploads on their Instagram as well as Shorts channel"): one row per reel
// (or trial key) once its YouTube Short is up. GET /api/shorts -> { posted: { key: { at, url } } }; POST { key, url } marks one (the uploader, or by hand).
async function shortsApi(request, env) {
  if (!env.DB) return jres({ posted: {} });
  await env.DB.exec('CREATE TABLE IF NOT EXISTS shorts_post (key TEXT PRIMARY KEY, at TEXT NOT NULL, url TEXT)');
  if (request.method === 'POST') {
    if (request.headers.get('X-Requested-With') !== 'reel' || !(await isPrimary(request, env))) return jres({ error: 'forbidden' }, 403);
    let b = null; try { b = await request.json(); } catch { /* below */ }
    if (!b || !REVIEW_KEY.test(b.key || '')) return jres({ error: 'bad-request' }, 400);
    const url = typeof b.url === 'string' && /^https:\/\/(www\.)?(youtube\.com|youtu\.be)\//.test(b.url) ? b.url : null;
    if (b.undo) await env.DB.prepare('DELETE FROM shorts_post WHERE key = ?1').bind(b.key).run();
    else await env.DB.prepare('INSERT INTO shorts_post (key, at, url) VALUES (?1, ?2, ?3) ON CONFLICT(key) DO UPDATE SET at = ?2, url = COALESCE(?3, shorts_post.url)').bind(b.key, new Date().toISOString(), url).run();
  }
  const { results } = await env.DB.prepare('SELECT * FROM shorts_post').all(); const posted = {}; for (const r of results || []) posted[r.key] = { at: r.at, url: r.url || null };
  return jres({ posted });
}
// ---- What went out (client, 24 Dec 2026 12:58 IST: "what's gone out today and platforms ... give me option to mark done so that it goes away"): one item per
// reel or trial of today and yesterday (IST), with Instagram and Shorts side by side. A platform is "up" only on a confirmed upload; "uploading" while it is on
// its way, "failed" once it was refused or is 45 min late. Done (out_seen) only means he looked at it: nothing here changes a posted state or is read by the uploader.
// SUGGESTIONS (client, 26 Dec 2026): templates/studio/suggestions.json holds them, this holds what he did with each. One empty file per answer in the private
// store, suggest/<id>.done or .skip, so nothing reads the database and two taps never overwrite each other. An answered id never comes back.
// GET /api/suggest -> { state: { id: 'done' | 'skip' } }   POST { id, as: 'done' | 'skip' | null }  (null = undo)
// Done is checked before it is believed (client 26 Dec 2026 13:33 IST: "run a check on things that you advise me to do, and I mark it done"): a trial he says he
// shared is looked up on Instagram at that moment. null = Instagram did not answer. One read, only on his tap.
async function trialShared(env, id) {
  const m = await env.DB.prepare('SELECT username FROM ig_media WHERE ig_id = ?1').bind(id).first(), ch = m && Object.keys(WATCH_SLOT).find((c) => ((AUTO_CONFIG.channels || {})[c] || {}).account === m.username); if (!ch) return null;
  const slot = WATCH_SLOT[ch], t = slot === 1 ? await env.DB.prepare('SELECT token FROM ig_token WHERE id = 1').first() : await env.DB.prepare('SELECT token FROM ig_tokens WHERE slot = ?1').bind(slot).first(); if (!t || !t.token) return null;
  const r = await fetch(`${IG_API}/${id}?fields=is_shared_to_feed`, { headers: { Authorization: 'Bearer ' + t.token }, signal: AbortSignal.timeout(10000) }), j = await r.json().catch(() => null); if (!r.ok || !j || typeof j.is_shared_to_feed !== 'boolean') return null;
  if (j.is_shared_to_feed) await env.DB.batch([env.DB.prepare('UPDATE ig_media SET shared = 1 WHERE ig_id = ?1').bind(id), bump(env.DB, 'ig:' + m.username)]);
  return j.is_shared_to_feed;
}
async function suggestApi(request, env) {
  if (!env.REELS) return jres({ error: 'no-store' }, 501);
  try {
    if (request.method === 'GET') { const state = {}; let cursor; do { const r = await env.REELS.list({ prefix: 'suggest/', cursor, limit: 1000 }); for (const o of r.objects) { const m = /^suggest\/([a-z0-9-]+)\.(done|skip)$/.exec(o.key); if (m) state[m[1]] = m[2]; } cursor = r.truncated ? r.cursor : null; } while (cursor); return jres({ state }); }
    if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel' || !(await isPrimary(request, env))) return jres({ error: 'forbidden' }, 403);
    let b = null; try { b = await request.json(); } catch { /* below */ }
    if (!b || !/^[a-z0-9-]{3,60}$/.test(b.id || '') || ![null, 'done', 'skip'].includes(b.as)) return jres({ error: 'bad-request' }, 400);
    const share = b.as === 'done' && /^share-(\d{5,30})$/.exec(b.id); let checked = false;
    if (share) { let s = null; try { s = await trialShared(env, share[1]); } catch { /* not checked */ }
      if (s === null) return jres({ error: 'not-checked', why: 'Instagram didn\u2019t answer, so this isn\u2019t checked yet. Tap Done again in a minute.' }, 502);
      if (!s) return jres({ error: 'not-shared', why: 'Instagram still shows it as a trial. Tap Share to everyone there, then Done here.' }, 409); checked = true; }
    if (b.as) await env.REELS.put(`suggest/${b.id}.${b.as}`, '');
    for (const k of ['done', 'skip']) if (k !== b.as) await env.REELS.delete(`suggest/${b.id}.${k}`);
    return jres({ ok: true, checked });
  } catch { return jres({ error: 'store-unavailable' }, 503); }
}
// GET /api/out -> { items: [{ key, reel, ch, trial, first, ig: { st, at, url }, yt: { st, at, url } | null, bad, seen }] } newest first; POST { key, seen }
const READY_LINE = 'Ready, waiting for his time';   // scripts/ig-publish.mjs hisTime
const OUT_FROM = '2026-12-24', OUT_LATE_MS = 45 * 60e3;
export function outItems({ posts = [], trials = [], ticks = [], media = {}, shorts = {}, once = [], alerts = [], seen = [], conn = {}, ytOn = {}, chOf, now = Date.now() }) {
  const day = (t) => new Date(t + 5.5 * 3600e3).toISOString().slice(0, 10), from = [OUT_FROM, day(now - DAY_MS)].sort().pop(), out = [];
  const ig = (r) => (r.state === 'posted' ? { st: 'up', at: r.at, url: r.permalink || null } : r.state === 'failed' || now - Date.parse(r.started || r.at) > OUT_LATE_MS ? { st: 'failed', at: r.at, url: null } : { st: 'uploading', at: r.at, url: null });
  const add = (key, reel, ch, trial, first, g, studio) => { if (!g.at || day(Date.parse(g.at)) < from) return;
    const s = shorts[key], c = conn[ch], row = c && once.find((x) => x.channel === c && x.reel === reel); let yt = null;
    if (s) yt = { st: 'up', at: s.at, url: s.url || null };
    else if (row && row.state === 'up') yt = { st: 'before', at: row.at, url: row.url || null };   // this reel is on that channel already, and goes there once
    else if (g.st === 'up' && studio && c && ytOn[ch]) yt = { st: alerts.some((k) => k.startsWith(`short-guard:${c}:${reel}:`)) || now - Date.parse(g.at) > OUT_LATE_MS ? 'failed' : 'uploading', at: null, url: null };
    const bad = g.st === 'failed' || !!(yt && yt.st === 'failed'); out.push({ key, reel, ch, trial, hand: !studio, first: first || null, ig: g, yt, bad, seen: !bad && seen.includes(key) }); };
  [posts, trials] = [posts, trials].map((l) => l.filter((r) => r.state === 'posted' || r.state === 'failed' || r.line !== READY_LINE));   // made ready early: nothing is going out until his time
  posts.forEach((r) => add(r.reel, r.reel, r.ch, false, null, ig(r), true));
  trials.forEach((r) => add('trial:' + r.day, r.reel, r.ch || 'web', true, r.first_line, ig(r), !/by hand/i.test(r.line || '')));
  const has = new Set(out.map((x) => x.reel)); ticks.forEach((r) => { if (!has.has(r.id) && !posts.some((x) => x.reel === r.id)) add(r.id, r.id, chOf(r.id), false, null, { st: 'up', at: r.at, url: media[r.id] || null }, false); });   // posted by hand and marked
  const last = (x) => Math.max(Date.parse(x.ig.at) || 0, x.yt && x.yt.st === 'up' ? Date.parse(x.yt.at) || 0 : 0);
  return out.sort((a, b) => last(b) - last(a));
}
let outReady = false, outIndexed = false;
async function outApi(request, env) {
  if (!(await isPrimary(request, env))) return request.method === 'GET' ? jres({ items: [] }) : jres({ error: 'forbidden' }, 403);
  if (!env.DB) return jres({ error: 'no-db' }, 501);
  try {
    if (!outReady) { await env.DB.exec('CREATE TABLE IF NOT EXISTS out_seen (key TEXT PRIMARY KEY, at TEXT NOT NULL)'); outReady = true; }
    await postDbOf(env); await trialDb(env); await ytDb(env); await notifyDb(env);
    // the open app asks this every minute: only the last 3 days' rows may be read. Never a reason to fail, and nothing the uploader waits for.
    if (!outIndexed) { await env.DB.batch([env.DB.prepare('CREATE INDEX IF NOT EXISTS reel_uploaded_at ON reel_uploaded (at)'), env.DB.prepare('CREATE INDEX IF NOT EXISTS notif_log_at ON notif_log (at)')]).catch(() => {}); await perfDb(env).catch(() => {}); outIndexed = true; }
    const all = async (q, ...a) => ((await env.DB.prepare(q).bind(...a).all()).results || []), old = new Date(Date.now() - 3 * DAY_MS).toISOString(), opt = (p) => p.catch((e) => { if (/no such table/i.test(String(e && e.message))) return []; throw e; });
    const [posts, trials, ticks, md, sh, once, al, seen, conn, caps] = await Promise.all([all('SELECT * FROM ig_publish WHERE at > ?1', old), all('SELECT * FROM ig_trial WHERE at > ?1', old), opt(all('SELECT id, at FROM reel_uploaded WHERE at > ?1', old)),
      opt(all('SELECT template_id, permalink FROM ig_media WHERE posted_at > ?1 AND template_id IS NOT NULL ORDER BY +rowid', old)), opt(all('SELECT * FROM shorts_post')), opt(all('SELECT channel, reel, state, url, at FROM yt_once')), opt(all("SELECT key FROM notif_log WHERE key LIKE 'short-guard:%' AND at > ?1", old)),
      all('SELECT key FROM out_seen'), all('SELECT ch, channel_id FROM yt_conn'), captionsOf(env)]);
    const items = outItems({ posts, trials, ticks, media: Object.fromEntries(md.map((r) => [r.template_id, r.permalink])), shorts: Object.fromEntries(sh.map((r) => [r.key, r])), once, alerts: al.map((r) => r.key), seen: seen.map((r) => r.key),
      conn: Object.fromEntries(conn.map((r) => [r.ch, r.channel_id])), ytOn: Object.fromEntries(Object.entries((AUTO_CONFIG.youtube && AUTO_CONFIG.youtube.channels) || {}).map(([k, v]) => [k, !!v.on])), chOf: (n) => chOfReel(n, caps[n] || {}) });
    if (request.method === 'GET') return jres({ items });
    if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403);
    let b = null; try { b = await request.json(); } catch { /* below */ }
    const it = b && items.find((x) => x.key === b.key); if (!it) return jres({ error: 'bad-request', why: 'it is not in the list any more' }, 400);
    if (b.seen && it.bad) return jres({ error: 'not-up', why: 'one upload is not up yet, so it stays until that is fixed' }, 409);
    if (b.seen) await env.DB.prepare('INSERT INTO out_seen (key, at) VALUES (?1, ?2) ON CONFLICT(key) DO NOTHING').bind(it.key, new Date().toISOString()).run(); else await env.DB.prepare('DELETE FROM out_seen WHERE key = ?1').bind(it.key).run();
    return jres({ ok: true, key: it.key, seen: !!b.seen });
  } catch { return jres({ error: 'db-unavailable' }, 503); }
}
// ---- One reel goes on a YouTube channel once (client, 24 Dec 2026: "a fail-safe mechanism so that one reel doesn't get posted twice on Instagram or Shorts").
// One row per YouTube channel and reel name (not per app entry: a main reel, a trial and a repost of it are the same reel), and one per channel and video file.
// scripts/yt-publish.mjs takes the row with one insert before it uploads, so two runs at the same second cannot both get it. POST /api/shorts/claim { op, channel, reel, run, sha }:
//   look  = what is on record (writes nothing)      take = take it, or say who has it      up = it is on YouTube ({ url })
//   free  = nothing went up for certain, so a later try may take it      alert = tell him once ({ why }) that this Short did not go up
// A row left at "uploading" by a run that died is never handed out within the hour (a run lasts 20 min at most); the uploader reads the channel first every time.
const CLAIM_STALE_MS = 60 * 60e3;
async function shortsClaim(request, env) {
  if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel' || !(await isPrimary(request, env))) return jres({ error: 'forbidden' }, 403);
  if (!env.DB) return jres({ error: 'no-db' }, 503);
  let b = null; try { b = await request.json(); } catch { /* below */ }
  const sha = b && /^[0-9a-f]{64}$/.test(b.sha || '') ? b.sha : null, run = String((b && b.run) || '').slice(0, 80);
  if (!b || !/^UC[\w-]{1,40}$/.test(b.channel || '') || !POST_REEL.test(b.reel || '') || !['look', 'take', 'up', 'free', 'alert'].includes(b.op)) return jres({ error: 'bad-request' }, 400);
  try {
    if (b.op === 'alert') {
      const db = await notifyDb(env), day = new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10);
      if (!db) return jres({ error: 'no-db' }, 503);
      return jres({ ok: true, push: await sendType(env, db, 'failed', `short-guard:${b.channel}:${b.reel}:${day}`, { title: 'YouTube Short not uploaded', body: `${await reelTitle(env, b.reel, (await captionsOf(env))[b.reel] || {})}: ${String(b.why || '').slice(0, 160)}`, url: '/', tag: 'short-' + b.reel }) });
    }
    await env.DB.prepare('CREATE TABLE IF NOT EXISTS yt_once (channel TEXT NOT NULL, reel TEXT NOT NULL, state TEXT NOT NULL, run TEXT, sha TEXT, url TEXT, at TEXT NOT NULL, PRIMARY KEY (channel, reel), UNIQUE (channel, sha))').run();
    const now = new Date().toISOString(), row = () => env.DB.prepare('SELECT reel, state, run, url, at FROM yt_once WHERE channel = ?1 AND (reel = ?2 OR sha = ?3) ORDER BY state = \'up\' DESC LIMIT 1').bind(b.channel, b.reel, sha).first();
    if (b.op === 'look') return jres({ ok: true, row: await row() });
    if (b.op === 'free') { const r = await env.DB.prepare('DELETE FROM yt_once WHERE channel = ?1 AND reel = ?2 AND state = \'uploading\' AND run = ?3').bind(b.channel, b.reel, run).run(); return jres({ ok: r.meta.changes === 1 }); }
    if (b.op === 'up') {
      const url = typeof b.url === 'string' && /^https:\/\/(www\.)?youtube\.com\//.test(b.url) ? b.url : null;
      await env.DB.prepare('INSERT INTO yt_once (channel, reel, state, run, url, at) VALUES (?1, ?2, \'up\', ?3, ?4, ?5) ON CONFLICT(channel, reel) DO UPDATE SET state = \'up\', url = COALESCE(excluded.url, yt_once.url)').bind(b.channel, b.reel, run, url, now).run();
      return jres({ ok: true, row: await row() });
    }
    if (!run) return jres({ error: 'bad-request' }, 400);
    await env.DB.prepare('DELETE FROM yt_once WHERE channel = ?1 AND (reel = ?2 OR sha = ?3) AND state = \'uploading\' AND at < ?4').bind(b.channel, b.reel, sha, new Date(Date.now() - CLAIM_STALE_MS).toISOString()).run();
    const got = await env.DB.prepare('INSERT OR IGNORE INTO yt_once (channel, reel, state, run, sha, at) VALUES (?1, ?2, \'uploading\', ?3, ?4, ?5)').bind(b.channel, b.reel, run, sha, now).run();
    return jres({ ok: got.meta.changes === 1, row: await row() });
  } catch { return jres({ error: 'unavailable' }, 503); }
}
// About 600 KB, and one timer run asked for it four times, most of that run's processor time (26 Dec 2026). So the read list is kept and shared (callers must not
// change it), and used again only while the file's own mark (ETag) is the same: a changed caption cancels an approval at once, whatever the Worker still remembers.
const capsKept = new WeakMap();
async function captionsOf(env) {
  const r = await env.ASSETS.fetch(new Request('https://assets.local/showreels/captions.json')); if (!r.ok) return {};
  const tag = r.headers.get('etag'), had = tag && capsKept.get(env.ASSETS); if (had && had.tag === tag) { if (r.body) await r.body.cancel(); return had.caps; }
  const caps = await r.json(); if (tag) capsKept.set(env.ASSETS, { tag, caps }); return caps;
}
// reels not marked uploaded, due between `from` and `to` (ms), oldest first; sample (6 Nov 2026, temporary): "sample": true entries are never due
async function dueReels(env, db, from, to) { const now = (from + to) / 2;
  const caps = await captionsOf(env), up = new Set((await upRows(db, caps, now)).map((r) => r.id));
  return Object.entries(caps).filter(([n, m]) => m && !m.hidden && !m.sample && /^\d{4}-\d{2}-\d{2}$/.test(m.postOn || '') && !up.has(n))
    .map(([n, m]) => ({ name: n, m, due: Date.parse(`${m.postOn}T${postSlot(n, m)}:00+05:30`) }))
    .filter((x) => x.due >= from && x.due <= to).sort((a, b) => a.due - b.due);
}
async function postDb(env) {
  const db = await spareDb(env);
  if (!db) return null;
  await db.batch([db.prepare('CREATE TABLE IF NOT EXISTS reel_uploaded (id TEXT PRIMARY KEY, at TEXT NOT NULL)'),
    db.prepare('CREATE TABLE IF NOT EXISTS post_push_log (reel TEXT NOT NULL, due TEXT NOT NULL, at TEXT NOT NULL, devices INTEGER NOT NULL, sent INTEGER NOT NULL, failed INTEGER NOT NULL, note TEXT, PRIMARY KEY (reel, due))')]);
  return db;
}
// ---- Notifications (owner, 25 Nov 2026): at a reel's slot "<Channel> reel is ready to post"; 45 min later one gentle nudge; 20:30 IST one last call; "Posted ✓" with
// the link and the plain reason on a failure (both sent when Post now reports them); 08:00 IST one morning summary. One switch per type (D1 push_prefs; all on
// until switched off). Every send has a key in D1 notif_log, written first, so a type is never sent twice for the same reel (1 nudge and 1 last call at most).
// The cron "*/2 * * * *" runs the plan in src/notify.js (design/notify-policy.json); a reel the second look has not cleared gets no "ready" push (it shows in the morning summary instead).
async function notifyDb(env) {
  const db = await postDb(env);
  if (!db) return null;
  await db.batch([db.prepare('CREATE TABLE IF NOT EXISTS push_prefs (type TEXT PRIMARY KEY, on_ INTEGER NOT NULL)'),
    db.prepare('CREATE TABLE IF NOT EXISTS notif_log (key TEXT PRIMARY KEY, at TEXT NOT NULL, type TEXT, sent INTEGER, failed INTEGER)')]);
  return db;
}
const ASK_PUSHES = ['draft', 'look'];
async function notifyPrefs(db) {
  // 20 Dec 2026 (design/posting-plan.md: the studio decides; no Good or pick is asked): draft and look/clip "waiting" pushes start off; the switch can turn them back on
  const o = Object.fromEntries(NOTIFY_TYPES.map((t) => [t, !ASK_PUSHES.includes(t)]));
  for (const r of ((await db.prepare('SELECT type, on_ FROM push_prefs').all().catch(() => ({}))).results || [])) if (r.type in o) o[r.type] = !!r.on_;
  return o;
}
// send one notification to every device unless its switch is off or its key was already used; returns { skipped } or { sent, failed }
async function sendType(env, db, type, key, payload) {
  if (ASK_PUSHES.includes(type)) return { skipped: 'studio-decides' };   // 20 Dec 2026 (client: nothing still being made reaches him): no draft, look or clip pushes
  if (!(await notifyPrefs(db))[type]) return { skipped: 'off' };
  if (!env.VAPID_PUBLIC_KEY || !env.VAPID_PRIVATE_KEY) return { skipped: 'no-keys' };
  const claim = await db.prepare('INSERT OR IGNORE INTO notif_log (key, at, type, sent, failed) VALUES (?1, ?2, ?3, 0, 0)').bind(key, new Date().toISOString(), type).run();
  if (!claim || !claim.meta || claim.meta.changes !== 1) return { skipped: 'already-sent' };
  const { results } = await db.prepare('SELECT endpoint, p256dh, auth FROM push_subs').all();
  let sent = 0, failed = 0;
  for (const r of results || []) {
    const status = await sendPush({ endpoint: r.endpoint, keys: { p256dh: r.p256dh, auth: r.auth } }, { ...payload, tag: payload.tag || type }, env).catch(() => 0);
    if (status === 404 || status === 410) { failed++; await db.prepare('DELETE FROM push_subs WHERE endpoint = ?1').bind(r.endpoint).run(); }
    else if (status >= 200 && status < 300) sent++;
    else failed++;
  }
  await db.prepare('UPDATE notif_log SET sent = ?2, failed = ?3 WHERE key = ?1').bind(key, sent, failed).run().catch(() => {});
  return { sent, failed };
}
async function readyMap(env) {   // reel name -> true when the second look cleared it, 'blocked' when a stage failed; empty when the journey cannot be read
  const out = {};
  try { const j = await (await journeyFast(env, null)).json();
    for (const r of (j && j.reels) || []) { const st = r.stages || {}; out[r.name] = st.ready && st.ready.s === 'done' ? true : Object.values(st).some((x) => x && x.s === 'fail') ? 'blocked' : false; } } catch { /* fail open below */ }
  return out;
}
async function digestPayload(env, db, caps, day, ready) {
  const rows = Object.entries(caps).filter(([, m]) => m && !m.hidden && !m.sample && m.postOn === day)
    .map(([n, m]) => ({ n, m, ch: chOfReel(n, m), at: postSlot(n, m) })).sort((a, b) => a.at.localeCompare(b.at));
  const lines = rows.map((r) => `${r.at} ${CH_SHORT[r.ch]}`);
  const missing = ['tech', 'c3', 'web'].filter((k) => !rows.some((r) => r.ch === k)).map((k) => `${CH_SHORT[k]}: nothing planned yet`);
  const blocked = rows.filter((r) => ready[r.n] === 'blocked').map((r) => `${CH_SHORT[r.ch]} needs a fix first`);
  const fails = ((await db.prepare("SELECT ch FROM ig_publish WHERE state = 'failed' AND at > ?1").bind(new Date(Date.now() - 864e5).toISOString()).all().catch(() => ({}))).results || []).map((r) => `${CH_SHORT[r.ch] || r.ch}: the last post did not go through`);
  const stuck = [...blocked, ...fails];
  return { title: 'Today’s reels', body: (lines.length ? lines.join(' · ') : 'No reel is planned yet') + '. ' + (stuck.length ? 'Blocked: ' + stuck.join('; ') + '.' : 'Nothing is blocked.') + (missing.length && lines.length ? ' ' + missing.join('. ') + '.' : ''), url: '/', tag: 'digest-' + day };
}
async function notifyTick(env, now = Date.now()) {
  const db = await notifyDb(env);
  if (!db) return { sent: 0 };
  const caps = await captionsOf(env), up = new Set((await upRows(db, caps, now)).map((r) => r.id));
  const day = istParts(now).day, tests = SLOT_CONFIG.tests || {}, upAt = {};
  for (const r of await upRows(db, caps, now)) upAt[r.id] = Date.parse(r.at);
  const owned = await autoOwned(env, db, caps);   // the studio posts these itself (design/auto-post.json): no "post now" reminders for them
  const base = Object.entries(caps).filter(([n, m]) => m && !m.hidden && !m.sample && m.postOn === day && !owned.has(n))
    .map(([n, m]) => ({ name: n, m, ch: chOfReel(n, m), day: m.postOn, due: Date.parse(`${m.postOn}T${postSlot(n, m)}:00+05:30`), posted: up.has(n), postedAt: upAt[n] || null }));
  // the timer runs every 2 minutes: the journey (who the second look cleared) is read only when a reel push is actually due
  const pre = plan(now, base.map((r) => ({ ...r, ready: true })), tests), ready = pre.some((x) => x.reel && x.type !== 'logged') ? await readyMap(env) : {};
  const reels = base.map((r) => ({ ...r, ready: ready[r.name] === undefined ? true : ready[r.name] === true }));
  const out = [];
  for (const x of plan(now, reels, tests)) {
    let payload;
    if (x.type === 'digest') payload = await digestPayload(env, db, caps, day, ready);
    else { const r = reels.find((q) => q.name === x.reel), title = await reelTitle(env, r.name, r.m), ch = CH_SHORT[chOfReel(r.name, r.m)], url = '/#reel=' + r.name;
      // words from design/notify-policy.json (the regular plan, or the slot-test plan on a test day)
      const P = x.test ? NOTIFY_POLICY.test : NOTIFY_POLICY.regular, line = P[x.type] || NOTIFY_POLICY.regular[x.type] || {};
      const v = { ch, who: pushWho(r.name, r.m), title, slot: postSlot(r.name, r.m), n: x.test && x.test.n, days: x.test && x.test.days,
        time: r.postedAt ? new Date(r.postedAt + IST_MS).toISOString().slice(11, 16) : '', ontime: x.onTime ? 'on time, it counts' : 'late, the test day is weakened' };
      payload = x.type === 'ready' && !x.test ? postPayload(r.name, r.m, title) : { title: fill(line.title, v), body: fill(line.body, v), url, tag: x.type + '-' + r.name }; }
    out.push({ type: x.type, reel: x.reel, ...(await sendType(env, db, x.type, x.key, payload)) });
  }
  // a project that reached Done in the last hour: one push "<name> is done: <line>" (task 7; type project-done, switchable in Settings)
  try {
    const pj = await (await projectsApi(new Request('https://x/api/projects'), env)).json();
    for (const p of pj.projects || []) if (p.stage === 'done' && p.updatedAt && now - Date.parse(p.updatedAt) < 3600e3 && now >= Date.parse(p.updatedAt))
      out.push({ type: 'project-done', reel: null, ...(await sendType(env, db, 'project-done', 'project-done:' + p.id, { title: `${p.name} is done`, body: p.line || 'Tap to see its steps.', url: '/#today', tag: 'project-' + p.id })) });
  } catch { /* a missing project push never breaks the reel pushes */ }
  await db.prepare('DELETE FROM notif_log WHERE at < ?1').bind(new Date(now - 14 * DAY_MS).toISOString()).run().catch(() => {});
  return out;
}
// Post now reports back: "Posted ✓" with the link, or the plain reason
async function notifyPostResult(env, db, reel, state, row) {
  try {
    await notifyDb(env);
    const caps = await captionsOf(env).catch(() => ({})), m = caps[reel] || {}, ch = CH_SHORT[chOfReel(reel, m)], title = await reelTitle(env, reel, m);
    if (state === 'posted') return await sendType(env, db, 'posted', 'posted:' + reel, { title: `${pushWho(reel, m)}: posted ✓`, body: '', url: row.permalink || '/#reel=' + reel, tag: 'posted-' + reel });
    if (state === 'failed') return await sendType(env, db, 'failed', 'failed:' + reel + ':' + row.started, { title: `${pushWho(reel, m)}: did not post`, body: String(row.error || 'Something went wrong.').slice(0, 160), url: '/#reel=' + reel, tag: 'failed-' + reel });
  } catch { /* a missing notification never breaks posting */ }
}
// Every cron run is logged (owner, 6 Nov 2026: a 12:50 reminder never came and nothing showed why), kept 14 days
async function cronLog(env, cron, scheduled, result) {
  try {
    const db = await spareDb(env); if (!db) return;
    const ins = db.prepare('INSERT INTO cron_log (at, cron, scheduled, result) VALUES (?1, ?2, ?3, ?4)').bind(new Date().toISOString(), cron || '', scheduled ? new Date(scheduled).toISOString() : null, String(result).slice(0, 500));
    // prune once an hour, not every 2 minutes, and keep 3 days (the status page shows the last 30 runs)
    if (new Date().getUTCMinutes() < 2) await db.batch([ins, db.prepare('DELETE FROM cron_log WHERE at < ?1').bind(new Date(Date.now() - 3 * DAY_MS).toISOString())]);
    else await ins.run();
  } catch { /* logging never breaks a send */ }
}
// ---- The red card (25 Dec 2026, src/critical.js): limits and security, first in the app and on the phone, without the database
const criticalSend = (env) => async (payload) => {
  if (!env.VAPID_PUBLIC_KEY || !env.VAPID_PRIVATE_KEY) return 0;
  let n = 0; for (const r of await phones(env)) { const st = await sendPush({ endpoint: r.endpoint, keys: { p256dh: r.p256dh, auth: r.auth } }, payload, env).catch(() => 0); if (st >= 200 && st < 300) n++; } return n;
};
// a new item also wakes the studio's app session (the text is public, so it names no details)
const criticalWake = (env, r) => { const token = wakeToken(env); return r && r.fresh.length && token ? fetch(`https://api.github.com/repos/${POST_REPO}/actions/workflows/app-verdict.yml/dispatches`, { method: 'POST',
  headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'Content-Type': 'application/json' }, body: JSON.stringify({ ref: 'main', inputs: { cmd: 'ref', reel: '', text: 'STUDIO CARD: a new critical item is in the app' } }), signal: AbortSignal.timeout(8000) }).catch(() => null) : null; };
async function criticalApi(request, env) {
  if (!env.REELS) return jres({ error: 'no-store' }, 501);
  try {
    if (request.method === 'GET') return jres({ items: await criticalList(env) });
    if (request.method !== 'POST') return jres({ error: 'not-found' }, 404);
    const raw = await request.json().catch(() => null), b = readItems(raw); if (!b) return jres({ error: 'bad-request' }, 400);
    const r = await setCritical(env, b.kind, b.items, criticalSend(env)); await criticalWake(env, r); if (b.kind === 'limit' && raw.all) await saveLimits(env, raw.all).catch(() => {});   // the list is an extra: the card has gone out already
    return jres({ ok: true, items: r.items, fresh: r.fresh.length });
  } catch { return jres({ error: 'unavailable' }, 503); }
}
// a sign-in that is being slowed down: noted after the answer has gone out
const criticalTries = (env, ctx) => { const p = triesCritical(env, criticalSend(env)).then((r) => criticalWake(env, r)).catch(() => {}); if (ctx && ctx.waitUntil) ctx.waitUntil(p); };

// ---- Viewers' comments in the Library, with replies the client approves (client, 25 Dec 2026): rules in src/comments.js, reading in src/comments-read.js.
// It writes to Instagram / YouTube only from POST /api/comments/reply, /edit, /delete and /hide, which only the client's own sign-in can call.
async function ytToken(env, ch) {
  await ytDb(env); const row = await env.DB.prepare('SELECT refresh, channel_id FROM yt_conn WHERE ch = ?1').bind(ch).first(); if (!row) return null;
  const r = await fetch('https://oauth2.googleapis.com/token', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ client_id: String(env.YT_CLIENT_ID || '').trim(), client_secret: String(env.YT_CLIENT_SECRET || '').trim(), refresh_token: row.refresh, grant_type: 'refresh_token' }) }), t = await r.json().catch(() => null);
  return t && t.access_token && String(t.scope || '').includes('youtube.force-ssl') ? { token: t.access_token, account: row.channel_id } : null;   // a channel connected before 24 Dec has no comments permission yet
}
function commentsOf(env) {
  return comments(env, { channels: YT_CHANNELS, read: readComments, messages: () => messagesOf(env).news(), wake: () => refWake(env, 0, null, null, fetch, 8000, 'COMMENTS draft'),   // no comment, no name, no number of the post: the repo is public
    key: async (site, ch) => {
      if (site === 'yt') return ytToken(env, ch);
      return igKey(env, ch); },
    posts: async (site, ch, token) => {   // every post of the channel with its number of comments now; null = could not read them all
      const out = [];
      if (site === 'ig') {
        let after = null; for (let i = 0; i < 4; i++) { const u = new URL(IG_API + '/me/media'); u.searchParams.set('fields', 'id,comments_count'); u.searchParams.set('limit', '100'); if (after) u.searchParams.set('after', after);
          const r = await fetch(u, { headers: { Authorization: 'Bearer ' + token }, signal: AbortSignal.timeout(10000) }), j = await r.json().catch(() => null); if (!r.ok || !j || !Array.isArray(j.data)) return null;
          out.push(...j.data.map((m) => ({ id: String(m.id), count: +m.comments_count || 0 }))); after = j.paging && j.paging.next && j.paging.cursors && j.paging.cursors.after; if (!after) break; }
        return out; }
      const ids = ((await env.DB.prepare('SELECT id FROM yt_video WHERE ch = ?1 ORDER BY published DESC LIMIT 200').bind(ch).all()).results || []).map((r) => r.id);
      for (let i = 0; i < ids.length; i += 50) { const r = await fetch('https://www.googleapis.com/youtube/v3/videos?part=statistics&maxResults=50&id=' + ids.slice(i, i + 50).join(','), { headers: { Authorization: 'Bearer ' + token }, signal: AbortSignal.timeout(10000) }), j = await r.json().catch(() => null);
        if (!r.ok || !j || !Array.isArray(j.items)) return null; out.push(...j.items.map((v) => ({ id: v.id, count: +(v.statistics || {}).commentCount || 0 }))); }
      return out; },
    info: async (posts) => { await perfDb(env);   // only the posts asked for, by key
      const out = {}, first = (s) => String(s || '').split('\n')[0].slice(0, 120), rows = async (sql, ids) => { const o = []; for (let i = 0; i < ids.length; i += 50) { const l = ids.slice(i, i + 50); o.push(...((await env.DB.prepare(sql + ` (${l.map((_, k) => '?' + (k + 1)).join(', ')})`).bind(...l).all().catch(() => ({}))).results || [])); } return o; };
      for (const m of await rows('SELECT ig_id, template_id, permalink, caption FROM ig_media WHERE ig_id IN', posts.ig)) out['ig:' + m.ig_id] = { reel: REEL_NAME.test(m.template_id || '') ? m.template_id : null, title: first(m.caption), url: m.permalink };
      for (const v of await rows('SELECT id, reel, title FROM yt_video WHERE id IN', posts.yt)) out['yt:' + v.id] = { reel: v.reel, title: v.title, url: 'https://youtube.com/shorts/' + v.id };
      return out; } });
}
// Direct messages, Instagram only (src/messages.js): read when the client opens them, nothing kept; the same keys as the comments
const CH_WORD = { web: 'Web', tech: 'Tech', c3: 'Turns Out', story: 'One Last Thing', toggle: 're.toggle' };
function messagesOf(env) {
  return messages(env, { channels: YT_CHANNELS, ours: Object.values(AUTO_CONFIG.channels || {}).map((c) => c.account).filter(Boolean), key: (ch) => igKey(env, ch),
    notify: async (chs, key) => { const db = await notifyDb(env), l = chs.map((c) => CH_WORD[c] || c), on = l.length > 1 ? l.slice(0, -1).join(', ') + ' and ' + l[l.length - 1] : l[0];
      return sendType(env, db, 'message', key, { title: 'New Instagram message', body: 'On ' + on + '. Open Messages in the Library to read it.', url: '/studio/#library' }); } });
}
async function igKey(env, ch) { await perfDb(env); const slot = WATCH_SLOT[ch], t = slot === 1 ? await env.DB.prepare('SELECT token FROM ig_token WHERE id = 1').first() : await env.DB.prepare('SELECT token FROM ig_tokens WHERE slot = ?1').bind(slot).first();
  return t && t.token ? { token: t.token, account: ((AUTO_CONFIG.channels || {})[ch] || {}).account } : null; }
async function runCron(env, cron, scheduled) { tickNo++;
  let r;
  // first, because everything below needs the database: is it used up for today?
  try { await criticalWake(env, await dbBlocked(env, criticalSend(env), scheduled || Date.now())); } catch { /* the next tick */ }
  if (cron === SPARE_CRON) { try { const db = await refDb(env); if (db) await purgeClosedRefs(env, db); } catch { /* the list call purges too */ } }
  // uploads before everything else (26 Dec 2026: Cloudflare cut off runs for processor time, and the end of a run is what is lost). A reel he posted by hand and nobody
  // marked yet is caught by the job itself: it looks at the account before it sends anything and again right before it publishes
  let a; if (cron !== SPARE_CRON) try { a = await autoPost(env, scheduled || Date.now()); } catch (e) { a = { error: String(e && e.message || e) }; }
  try { r = cron === SPARE_CRON ? await sparePush(env) : await notifyTick(env, scheduled || Date.now()); } catch (e) { r = { error: String(e && e.message || e) }; }
  if (cron !== SPARE_CRON) { let w; try { w = await postWatch(env, scheduled || Date.now()); } catch (e) { w = { error: String(e && e.message || e) }; }
    if (w) r = { watch: w, out: r };
    if (a) r = { auto: a, ...(typeof r === 'object' && r ? r : { out: r }) };
    // an approved reel that was missed wakes the uploads thread (27 Dec 2026, src/upload-late.js); looked at after the uploads, so it can never hold one back
    try { const l = await lateTick(env, scheduled || Date.now()); if (l) r = { late: l, ...(typeof r === 'object' && r ? r : { out: r }) }; } catch { /* the next look, 10 minutes later */ }
    // last, so it can never delay or stop an upload: are the Instagram and YouTube keys of the next approved reels still good? (24 Dec 2026, src/upload-watch.js)
    let k; try { k = await accessWatch(env, scheduled || Date.now()); } catch (e) { k = { error: String(e && e.message || e).slice(0, 120) }; }
    if (k) r = { access: k, ...r };
    // viewers' comments (25 Dec 2026): one channel per tick, each about every 30 minutes; the log gets counts only
    let cm; try { cm = await commentsOf(env).tick(); } catch { cm = { why: 'failed' }; }
    if (cm) r = { comments: cm, ...r };
    // the render queue every 10 minutes (24 Dec 2026): GitHub's own schedule starts hours late. After everything else, and a failed call never matters: a tick starts nothing twice
    try { await queueTick(env, scheduled || Date.now()); } catch { /* the next one, 10 minutes later */ }
    try { await criticalWake(env, await cleanupTick(env, criticalSend(env), scheduled || Date.now())); } catch { /* the next hour */ }
    try { await limitsTick(wakeToken(env), POST_REPO, scheduled || Date.now()); } catch { /* the next hour */ }
    // Instagram numbers at 5:45, 12, 6 and 11 PM (src/numbers.js)
    try { const h = await recentTick(env.DB, wakeToken(env), POST_REPO, scheduled || Date.now()); if (h) r = { recent: h, ...(typeof r === 'object' && r ? r : { out: r }) }; } catch { /* the next hour */ }
    try { const n = await numbersTick(env.DB, wakeToken(env), POST_REPO, scheduled || Date.now()); if (n) r = { numbers: n, ...(typeof r === 'object' && r ? r : { out: r }) }; } catch { /* the next tick */ }
    try { const b = await backlogTick(env.DB, wakeToken(env), POST_REPO, SHORTS_WORDS.backlog, scheduled || Date.now()); if (b) r = { shorts: b, ...(typeof r === 'object' && r ? r : { out: r }) }; } catch { /* the next tick */ } }
  await cronLog(env, cron, scheduled, JSON.stringify(r));
}
// ---- Posted watch (client, 19 Dec 2026: "It had been posted for a while now, is no one checking on this?"; Skydive sat posted 3.5 h unnoticed).
// The client posts every reel himself (nothing auto-posts). While a reel due today (or today's trial) is not marked posted, the 2-minute cron reads the
// account's latest 5 posts itself (Instagram's official API, read-only, the collector's stored token per account in D1) and marks a reel whose first caption
// line matches at its Instagram time, and today's trial by its first line (design/trial-plan.json). GitHub's scheduled post checks start hours late, so this
// runs here: every 15 min from 30 min before a slot to 2 h after it, every 30 min otherwise from 08:00 to 23:45 IST, at most
// POST_WATCH_MAX checks a day; nothing runs once everything due today is marked. It never posts or changes anything on Instagram.
export const POST_WATCH_MAX = 60;
export function postWatchDue(now, items, last, count) {
  const ist = new Date(now + IST_MS), mins = ist.getUTCHours() * 60 + ist.getUTCMinutes();
  const open = items.filter((x) => !x.posted && Number.isFinite(x.due));
  if (!open.length) return { due: false, why: 'all posted' };
  if (count >= POST_WATCH_MAX) return { due: false, why: 'daily cap' };
  if (mins > 23 * 60 + 45) return { due: false, why: 'after 23:45 IST' };
  if (mins < 8 * 60) return { due: false, why: 'before 08:00 IST' };   // from 08:00, not slot - 2 h: the client posts early too (20 Dec: the 19:00 trial at 14:51)
  const near = open.some((x) => now >= x.due - 30 * 60e3 && now <= x.due + 2 * 3600e3), gap = (near ? 15 : 30) * 60e3;
  if (last && now - last < gap - 60e3) return { due: false, why: 'checked ' + Math.round((now - last) / 60e3) + ' min ago' };
  return { due: true, why: near ? 'near a slot' : 'window' };
}
export const capKey = (c) => String(c || '').split('\n')[0].normalize('NFKD').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();   // = norm in scripts/reel-match.mjs
const WATCH_SLOT = { web: 1, tech: 2, c3: 3, story: 4, toggle: 5 }, IG_API = 'https://graph.instagram.com';
async function postWatch(env, now = Date.now()) {
  const db = await postDb(env);
  if (!db) return { checked: false, why: 'no db' };
  const day = istParts(now).day, caps = await captionsOf(env);
  const up = new Set((await upRows(db, caps, now)).map((r) => r.id));
  const tq = ((TRIAL_PLAN && TRIAL_PLAN.queue) || []).find((q) => q && q.day === day && q.reel && q.first_line);
  const rq = ((TRIAL_PLAN && TRIAL_PLAN.reposts) || []).find((q) => q && q.day === day && q.reel && q.first_line);   // the second trial (<day>-r): a winner repost, or from 24 Dec a new reel in the previous style
  // a NEW reel made for today's trial (kind experiment, client 20 Dec 2026) is watched once, as the trial: its post marks the trial day and the reel
  const items = Object.entries(caps).filter(([n, m]) => m && !m.hidden && !m.sample && m.postOn === day && !(tq && tq.reel === n) && !(rq && rq.reel === n))
    .map(([n, m]) => ({ name: n, ch: chOfReel(n, m), key: capKey(m.caption), due: Date.parse(`${m.postOn}T${postSlot(n, m)}:00+05:30`), posted: up.has(n) }));
  // 22 Dec 2026 (client: two winner reposts a week beside the daily trial): today's repost (design/trial-plan.json reposts) is watched the same way, on its own row (<day>-r)
  for (const [t, tday, clock, nm] of [[tq, day, (tq && tq.at) || TRIAL_PLAN.clock || '19:00', 'trial:'], [rq, day + '-r', (rq && rq.at) || '14:00', 'repost:']]) { if (!t) continue;
    let tr = null; try { await trialDb(env); tr = await db.prepare('SELECT state, media_id FROM ig_trial WHERE day = ?1').bind(tday).first(); } catch { /* counts as not posted */ }
    // 22 Dec 2026 (client posted the trial at 07:12, deleted it, posted it again at ~14:00): a posted trial with a media id is checked again ("verify")
    // so a deleted post is noticed and a new post of it takes its place
    const verify = tr && tr.state === 'posted' && tr.media_id ? String(tr.media_id) : '';
    items.push({ name: nm + t.reel, trial: t, tday, verify, ch: TRIAL_PLAN.channel || 'web', key: capKey(t.first_line), due: Date.parse(`${day}T${clock}:00+05:30`), posted: !!(tr && tr.state === 'posted') && !verify }); }
  await db.prepare('CREATE TABLE IF NOT EXISTS post_watch (day TEXT PRIMARY KEY, last TEXT NOT NULL, n INTEGER NOT NULL)').run();
  const row = await db.prepare('SELECT last, n FROM post_watch WHERE day = ?1').bind(day).first();
  const d = postWatchDue(now, items, row ? Date.parse(row.last) : 0, row ? row.n : 0);
  if (!d.due) return { checked: false, why: d.why };
  // claim the check first (one per gap even if two cron ticks overlap)
  await db.prepare('INSERT INTO post_watch (day, last, n) VALUES (?1, ?2, 1) ON CONFLICT(day) DO UPDATE SET last = excluded.last, n = post_watch.n + 1').bind(day, new Date(now).toISOString()).run();
  await perfDb(env);
  const marked = [], errors = [], open = items.filter((x) => !x.posted);
  for (const ch of [...new Set(open.map((x) => x.ch))]) {
    const slot = WATCH_SLOT[ch]; if (!slot) continue;
    const t = slot === 1 ? await db.prepare('SELECT token FROM ig_token WHERE id = 1').first() : await db.prepare('SELECT token FROM ig_tokens WHERE slot = ?1').bind(slot).first();
    if (!t || !t.token) { errors.push(ch + ': no stored token'); continue; }
    let posts = [];
    try { const u = new URL(IG_API + '/me/media'); u.searchParams.set('fields', 'id,caption,permalink,timestamp'); u.searchParams.set('limit', '5'); u.searchParams.set('access_token', t.token);
      const r = await fetch(u, { headers: { Accept: 'application/json' } }), j = await r.json().catch(() => null);
      if (!r.ok || !j || j.error) { errors.push(`${ch}: Instagram ${r.status}`); continue; }
      posts = (j.data || []).filter((m) => m && m.id && m.timestamp && istParts(Date.parse(m.timestamp)).day === day); } catch { errors.push(ch + ': network'); continue; }
    const taken = new Set();
    for (const x of open.filter((q) => q.ch === ch).sort((a, b) => (b.trial ? 1 : 0) - (a.trial ? 1 : 0))) {   // the trial first: its post is never a main reel's
      if (!x.key || x.key.length < 12) continue;
      const p = posts.find((m) => !taken.has(m.id) && (x.trial ? capKey(m.caption).startsWith(x.key) : (capKey(m.caption) === x.key || capKey(m.caption).startsWith(x.key) || x.key.startsWith(capKey(m.caption)) && capKey(m.caption).length >= 12)));
      if (x.verify) {   // the trial was marked posted: same post still there = nothing to do; a newer post of it = relink; none = it was deleted
        if (p && String(p.id) === x.verify) { taken.add(p.id); continue; }
        if (!p && posts.some((m) => String(m.id) === x.verify)) continue;
        if (!p) { await db.prepare("UPDATE ig_trial SET state = 'failed', line = 'Deleted on Instagram', error = 'The post was deleted on Instagram. Post it again when you are ready.', media_id = NULL, permalink = NULL WHERE day = ?1").bind(x.tday).run();
          if (x.trial.kind === 'experiment') await db.prepare('DELETE FROM reel_uploaded WHERE id = ?1').bind(x.trial.reel).run();
          marked.push(`${x.name} deleted`); continue; }
        taken.add(p.id);
        const at2 = new Date(p.timestamp).toISOString(), link2 = /^https:\/\/(www\.)?instagram\.com\//.test(p.permalink || '') ? p.permalink : null;
        await db.prepare("UPDATE ig_trial SET media_id = ?2, permalink = ?3, at = ?4, line = 'Posted by hand' WHERE day = ?1").bind(x.tday, String(p.id), link2, at2).run();
        if (x.trial.kind === 'experiment') await db.prepare('INSERT INTO reel_uploaded (id, at) VALUES (?1, ?2) ON CONFLICT(id) DO UPDATE SET at = excluded.at').bind(x.trial.reel, at2).run();
        await db.prepare('INSERT INTO ig_media (ig_id, template_id, permalink, posted_at, caption) VALUES (?1, ?2, ?3, ?4, ?5) ON CONFLICT(ig_id) DO NOTHING').bind(String(p.id), x.trial.kind === 'experiment' ? x.trial.reel : null, link2, at2, String(p.caption || '').slice(0, 2000)).run().catch(() => {});
        marked.push(`${x.name} relinked ${new Date(Date.parse(at2) + IST_MS).toISOString().slice(11, 16)}`); continue; }
      if (!p) continue;
      taken.add(p.id);
      const at = new Date(p.timestamp).toISOString(), link = /^https:\/\/(www\.)?instagram\.com\//.test(p.permalink || '') ? p.permalink : null;
      if (x.trial) {
        await db.prepare('INSERT INTO ig_trial (day, ch, reel, first_line, kind, why, state, line, error, media_id, permalink, at, started) VALUES (?1, ?2, ?3, ?4, ?5, ?6, \'posted\', \'Posted by hand\', NULL, ?7, ?8, ?9, ?9) ON CONFLICT(day) DO UPDATE SET state = \'posted\', line = CASE WHEN ig_trial.state = \'posted\' THEN ig_trial.line ELSE \'Posted by hand\' END, error = NULL, media_id = excluded.media_id, permalink = COALESCE(excluded.permalink, ig_trial.permalink), at = excluded.at')
          .bind(x.tday, x.ch, x.trial.reel, x.trial.first_line || null, x.trial.kind || null, x.trial.why || null, String(p.id), link, at).run();
        if (x.trial.kind === 'experiment') await db.prepare('INSERT INTO reel_uploaded (id, at) VALUES (?1, ?2) ON CONFLICT(id) DO NOTHING').bind(x.trial.reel, at).run();
      } else await db.prepare('INSERT INTO reel_uploaded (id, at) VALUES (?1, ?2) ON CONFLICT(id) DO NOTHING').bind(x.name, at).run();
      await db.prepare('INSERT INTO ig_media (ig_id, template_id, permalink, posted_at, caption) VALUES (?1, ?2, ?3, ?4, ?5) ON CONFLICT(ig_id) DO NOTHING')
        .bind(String(p.id), x.trial ? (x.trial.kind === 'experiment' ? x.trial.reel : null) : x.name, link, at, String(p.caption || '').slice(0, 2000)).run().catch(() => {});
      marked.push(`${x.name} ${new Date(Date.parse(at) + IST_MS).toISOString().slice(11, 16)}`);
    }
  }
  return { checked: true, why: d.why, marked, waiting: open.filter((x) => !marked.some((m) => m.startsWith(x.name + ' '))).map((x) => x.name), errors };
}
// ---- Studio upload (client, 23 Dec 2026 20:27 IST: "I look at the reel first, I give a quick feedback, and I decide the time when it needs to be uploaded.
// You take care of the upload."). The ONLY release is his approval in the app (reel_review, reviewOf / listApprovals: Approve with his day and time; any
// change to the video, cover or caption voids it). The 2-minute cron starts ig-publish.yml (auto=1) at his time if: the approval is valid, the reel's
// channel has its studio switch on in design/auto-post.json (web off until tested) and is not switched off in the app, the reel is not held in the app,
// it is unhidden in captions.json, its video is in the store, it is not marked posted, no post of it is running and it has tries left. A late approval
// (his time already passed) posts as soon as possible, for up to late_hours after he approved; an old approval never fires a day later on its own.
// ig-publish.mjs reads his approval again, checks Instagram does not already show the reel (no double post), publishes, confirms it is live and marks it
// Posted (or reports why not: a push at once). An hour before his time a reel that would not go out gets one push with the reason.
// Trials (keys trial:YYYY-MM-DD) are not uploaded by the studio yet. Runbook design/auto-post.md; learning log design/auto-post-log.md.
const AUTO_PRE_MS = 60 * 60e3, AUTO_EARLY_MS = 10 * 60e3, AUTO_LOST_MS = 4 * 60e3, AUTO_RETRY_MS = 10 * 60e3, AUTO_STOP = 99;   // AUTO_STOP tries = the double-post guard refused it: no more tries, one push
const autoDue = (e) => Date.parse(`${e.postOn}T${e.postAt}:00+05:30`);
// his approvals -> one line per reel { reel, ch, postOn, postAt, at, key } (trials kept apart: { trial: true })
export function autoEntries(approvals, caps) {
  const out = [];
  for (const a of approvals || []) {
    if (!a || a.state !== 'approved' || !a.valid || !/^\d{4}-\d{2}-\d{2}$/.test(a.day || '') || !/^\d{2}:\d{2}$/.test(a.time || '')) continue;
    const trial = /^trial:/.test(String(a.key || '')), reel = a.reel || (trial ? null : a.key);
    if (!reel || !POST_REEL.test(reel)) continue;
    const m = caps[reel] || null;
    out.push({ key: a.key || reel, reel, ch: trial ? 'web' : (m && m.channel) || chOfReel(reel, m || {}), postOn: a.day, postAt: a.time, at: a.at || null, trial, tday: trial ? String(a.key).slice(6) : null });
  }
  return out;
}
// [due - 1 h, end]: end = late_hours after his time, or after his approval when he approved after his time
export const autoWindow = (e, cfg) => { const due = autoDue(e), at = Date.parse(e.at || '') || 0, late = (cfg.late_hours || 24) * 3600e3;
  return { due, from: due - AUTO_PRE_MS, to: (at > due ? at : due) + late }; };
// one decision per approved reel near its time. state: { approvals: [...], uploaded: Set, holds: Set, off: Set (channels switched off in the app),
// rows: {reel: ig_publish row}, tries: {reel: n}, video: {reel: bool} }. -> [{ reel, ch, due, act: 'post' | 'wait' | 'skip' | 'warn', why }]
// one reel goes up once (24 Dec 2026: the app showed the same reel as a main reel and as a trial, and each card has its own approval). This is the
// first look; the firm one is src/post-once.js, asked by ig-publish.mjs right before Instagram publishes. -> '' or [act, why]
function autoTwice(e, now, state, taken) {
  const plan = state.plan || TRIAL_PLAN || {}, repost = e.trial && isRepost(plan, e.reel, e.tday);
  if (!e.trial && plannedTrial(plan, e.reel)) return ['warn', 'it is planned as a trial, so it only goes up from its trial card'];
  const live = (r) => !!r && r.state !== 'failed' && (!repost || now - Date.parse(r.at) < 36 * 3600e3);
  if (e.trial && live(state.rows[e.reel])) return ['skip', 'the same reel already went up as a normal post'];
  if (e.trial && !repost && state.uploaded.has(e.reel)) return ['skip', 'this reel is already posted'];
  if (taken.has(e.reel) || Object.entries(state.trials || {}).some(([d, r]) => d !== e.tday && r && r.reel === e.reel && live(r))) return ['skip', 'the same reel already goes up from another trial slot'];
  return '';
}
export function autoPostPlan(now, cfg, caps, state) {
  const out = [], max = cfg.max_attempts || 2, taken = new Set(), spaced = new Set();
  for (const e of autoEntries(state.approvals, caps)) {
    const w = autoWindow(e, cfg); if (!(now >= w.from && now <= w.to)) continue;
    // a trial (web, posted as an Instagram trial reel, off the grid) has its own row per day (ig_trial) and its own tries: the reel itself may be Posted long ago
    const pre = now < w.due - AUTO_EARLY_MS, m = caps[e.reel], c = (cfg.channels || {})[e.ch], id = e.trial ? e.key : e.reel;
    let row = e.trial ? (state.trials || {})[e.tday] : state.rows[e.reel];
    const again = e.trial ? againFor(cfg.again, e.key, e.reel, row) : null; if (again) row = null;   // he deleted that post and asked for it again (once)
    const say = (act, why) => out.push({ reel: e.reel, key: e.key, ch: e.ch, due: w.due, act, why, trial: e.trial, tday: e.tday });
    if ((!e.trial && state.uploaded.has(e.reel)) || (row && row.state === 'posted')) { say('skip', 'already posted'); continue; }
    if (!c) { say('skip', 'this channel has no studio upload'); continue; }
    if (!c.on) { say('skip', 'studio upload is off for this channel (he posts it by hand)'); continue; }
    if (e.trial && !cfg.trials) { say('skip', 'the studio does not upload trials yet (he posts them by hand)'); continue; }
    if (!m || m.channel !== e.ch) { say('warn', 'its post entry is missing or on another channel'); continue; }
    if (state.off.has(e.ch)) { say('skip', 'studio upload is switched off for this channel in the app'); continue; }
    if (state.holds.has(id)) { say('skip', 'held in the app'); continue; }
    if (!e.trial && (m.hidden || m.sample)) { say('warn', 'not released (hidden)'); continue; }
    if (!state.video[e.reel]) { say('warn', 'the video is not in the store'); continue; }
    const twice = autoTwice(e, now, state, taken); if (twice) { say(...twice); continue; }
    if (e.trial) taken.add(e.reel);
    if (pre) { say('wait', 'all set'); continue; }
    if (row && row.state !== 'failed' && now - Date.parse(row.at) < POST_STALE_MS) { say('wait', 'posting now (' + row.state + ')'); continue; }
    const n = state.tries[id] || 0;
    if (n >= AUTO_STOP) { say('skip', 'stopped: it could be a second post of the same reel'); continue; }
    if (!again && n >= max + ((cfg.again || []).some((a) => a.key === e.key) ? 3 : 0)) { say('warn', `did not post after ${n} tries`); continue; }
    if (row && row.state === 'failed' && now - Date.parse(row.at) < AUTO_RETRY_MS) { say('wait', 'waiting to try again'); continue; }
    // several a day (re.toggle): never beside another piece of the channel, also when paused uploads start again with several due (27 Dec 2026)
    if (SPACED[e.ch] && !e.trial) { const near = Object.values(state.rows).some((x) => x && x.reel !== e.reel && x.ch === e.ch && x.state !== 'failed' && now - Date.parse(x.at) < (queueGap(e.ch, cfg) ? 100 : 80) * 60e3);
      if (near || spaced.has(e.ch)) { say('wait', 'another one just went up: it keeps two hours between them'); continue; } spaced.add(e.ch); }
    say('post', again ? 'he deleted the post and asked for it again' : n ? `try ${n + 1}` : now < w.due ? 'getting it ready before his time' : Date.parse(e.at || '') > w.due ? 'approved after its time: as soon as possible' : 'his time reached');
  }
  return out;
}
// his approvals as the app holds them (reel_review), each checked against the files now (listApprovals: valid only while video, cover and caption match)
// Every read below is strict: a database or store fault throws, the tick ends there and the next one (2 min) starts over, so a blip can neither drop
// an approved reel nor hide that one is already posted, held or switched off.
const autoApprovals = (env, caps = null, now = Date.now()) => listApprovals(env, caps, now);
// a try that never reached Instagram (the app or the job did not answer) does not count against max_attempts; he gets one push, not one per try
async function autoUncount(env, db, id, title, key = false) {   // key: Instagram refused the channel's key, which only he can replace
  await db.prepare('UPDATE auto_try SET n = MAX(n - 1, 0) WHERE reel = ?1').bind(id).run();
  try { await notifyDb(env); await sendType(env, db, 'failed', (key ? 'auto-key:' : 'auto-later:') + id, { title: `${title}: upload delayed`, body: key ? 'Instagram wants a new key for this channel. Once it is saved, the reel goes up by itself, once.' : 'The studio is trying again by itself. Nothing for you to do.', url: '/', tag: 'later-' + id }); } catch { /* a missing notification never breaks posting */ }
}
// The job starts 10 min early (24 Dec 2026: waiting for a free machine and Instagram's processing made posts 1 to 6 min late), gets the video ready and then asks
// here until his time. Asked again inside the claim, so nothing is published before his time, or after a Not fit, a hold, a switch-off or a changed file.
// x: { key, reel, ch, sig (the files the job got ready), now } -> { ok: true } | { ok: false, code: 'wait', ms } | { ok: false, code: 'stop', why }. A fault throws.
export async function autoReady(env, db, x) {
  const caps = await captionsOf(env), v = await reviewOf(env, x.key, caps, x.now), m = caps[x.reel] || {}, stop = (why) => ({ ok: false, code: 'stop', why });
  if (v.state === 'unknown') throw new Error('no review answer');
  if (v.reel !== x.reel) return stop('his approval is for another reel');
  if (!v.valid) return stop(v.why);
  if (!x.sig || v.currentSig !== x.sig) return stop('the video, cover or caption changed while it was being prepared');
  if (!/^trial:/.test(x.key) && (m.hidden || m.sample)) return stop('not released (hidden)');
  if (await db.prepare('SELECT reel FROM auto_hold WHERE reel = ?1').bind(x.key).first()) return stop('held in the app');
  if (await db.prepare('SELECT ch FROM auto_switch WHERE ch = ?1 AND off = 1').bind(x.ch).first()) return stop('studio upload is switched off for this channel in the app');
  const ms = autoDue({ postOn: v.day, postAt: v.time }) - x.now;
  if (!Number.isFinite(ms)) return stop('his approval has no day or time');
  return ms > AUTO_EARLY_MS + 2 * 60e3 ? stop('he moved it to a later time') : ms > 0 ? { ok: false, code: 'wait', ms } : { ok: true };
}
// the job stopped before publishing because he changed his mind or the files changed: as if it never started (no failed mark, no push, no try used)
async function autoQuiet(env, db, id) {
  await autoDb(env);
  await (/^trial:/.test(id) ? db.prepare("DELETE FROM ig_trial WHERE day = ?1 AND state <> 'posted'").bind(id.slice(6)) : db.prepare("DELETE FROM ig_publish WHERE reel = ?1 AND state <> 'posted'").bind(id)).run();
  await db.prepare('UPDATE auto_try SET n = MAX(n - 1, 0) WHERE reel = ?1').bind(id).run();
}
const autoStop = (db, id) => db.prepare('INSERT INTO auto_try (reel, n, at, why) VALUES (?1, ?2, ?3, \'double-post guard\') ON CONFLICT(reel) DO UPDATE SET n = excluded.n, at = excluded.at, why = excluded.why').bind(id, AUTO_STOP, new Date().toISOString()).run();
async function autoDb(env) {
  const db = await postDbOf(env); if (!db) return null;
  await db.batch([db.prepare('CREATE TABLE IF NOT EXISTS auto_hold (reel TEXT PRIMARY KEY, at TEXT NOT NULL)'),
    db.prepare('CREATE TABLE IF NOT EXISTS auto_switch (ch TEXT PRIMARY KEY, off INTEGER NOT NULL, at TEXT NOT NULL)'),
    db.prepare('CREATE TABLE IF NOT EXISTS auto_try (reel TEXT PRIMARY KEY, n INTEGER NOT NULL, at TEXT NOT NULL, why TEXT)'),
    db.prepare('CREATE TABLE IF NOT EXISTS reel_uploaded (id TEXT PRIMARY KEY, at TEXT NOT NULL)')]);
  return db;
}
async function autoState(env, db, names, approvals = []) {
  await trialDb(env);   // the trial rows' table
  const all = async (q) => ((await db.prepare(q).all()).results || []);
  const rows = {}; for (const r of await all('SELECT * FROM ig_publish')) if (names.includes(r.reel)) rows[r.reel] = r;
  const tries = {}; for (const r of await all('SELECT reel, n FROM auto_try')) tries[r.reel] = r.n;   // a trial's tries are kept under its key (trial:<day>)
  const trials = {}; for (const r of await all('SELECT * FROM ig_trial')) trials[r.day] = r;
  const video = {}; for (const n of names) video[n] = !!(env.REELS && (await env.REELS.head('v/' + n + '.mp4')));
  // read fresh every time, but only these reels' own marks (25 Dec 2026): the whole list was read three times every 2 minutes
  return { uploaded: new Set((await marksOf(db, names)).map((r) => r.id)), holds: new Set((await all('SELECT reel FROM auto_hold')).map((r) => r.reel)),
    off: new Map((await all('SELECT ch, at FROM auto_switch WHERE off = 1')).map((r) => [r.ch, r.at])), rows, tries, video, approvals, trials };
}
// (a paused channel's reels too: they wait for him to turn uploads on again, so nothing asks him to post them by hand, 26 Dec 2026)
// reels the studio will post itself: the app shows them as "the studio posts this" and the post-now reminders leave them out
// (a read fault throws: the reminders wait for the next tick instead of asking him to post a reel the studio is posting)
async function autoOwned(env, db, caps) {
  const approvals = await autoApprovals(env, caps), es = autoEntries(approvals, caps).filter((e) => !e.trial && caps[e.reel]); if (!es.length) return new Set();
  const st = await autoState(env, await autoDb(env) || db, es.map((e) => e.reel), approvals);
  return new Set(es.filter((e) => { const c = (AUTO_CONFIG.channels || {})[e.ch], m = caps[e.reel];
      return c && c.on && m.channel === e.ch && !st.holds.has(e.reel) && !m.hidden && (st.tries[e.reel] || 0) < (AUTO_CONFIG.max_attempts || 2); }).map((e) => e.reel));
}
export async function autoPost(env, now = Date.now()) {
  const db = await autoDb(env); if (!db) return { error: 'no db' };
  const caps = await captionsOf(env), approvals = await autoApprovals(env, caps, now), es = autoEntries(approvals, caps), names = es.map((e) => e.reel);
  // a running studio post silent for 30 min is dead: failed, with a push (a retry checks Instagram first, so it never posts twice)
  // a timer run cut off between its claim and GitHub's yes ("Starting (studio)" stays): let go after 4 min, so this run starts it again. If the job was started
  // after all, both runs end at the same guard (post-once), so the reel still goes up once
  const lost = (r) => r.line === 'Starting (studio)' && now - Date.parse(r.at) > AUTO_LOST_MS;
  for (const r of ((await db.prepare("SELECT * FROM ig_publish WHERE state NOT IN ('posted', 'failed')").all().catch(() => ({}))).results || []))
    if (names.includes(r.reel) && lost(r)) await autoQuiet(env, db, r.reel);
    else if (names.includes(r.reel) && now - Date.parse(r.at) > POST_STALE_MS) {
      await db.prepare("UPDATE ig_publish SET state = 'failed', line = 'Failed', error = ?2, at = ?3 WHERE reel = ?1").bind(r.reel, 'The post job went silent for 30 minutes. The studio checks Instagram before any retry.', new Date(now).toISOString()).run();
      if (r.line === 'Started (studio)') await autoUncount(env, db, r.reel, pushWho(r.reel, caps[r.reel]));   // it never got past the start
      else await notifyPostResult(env, db, r.reel, 'failed', await db.prepare('SELECT * FROM ig_publish WHERE reel = ?1').bind(r.reel).first()); }
  const tdays = es.filter((e) => e.trial).map((e) => e.tday);   // the same for a studio trial post (its row is the day's ig_trial row)
  if (tdays.length) await trialDb(env);
  if (tdays.length) for (const r of ((await db.prepare("SELECT * FROM ig_trial WHERE state NOT IN ('posted', 'failed')").all().catch(() => ({}))).results || []))
    if (tdays.includes(r.day) && lost(r)) await autoQuiet(env, db, 'trial:' + r.day);
    else if (tdays.includes(r.day) && now - Date.parse(r.at) > POST_STALE_MS) { await db.prepare("UPDATE ig_trial SET state = 'failed', line = 'Failed', error = ?2, at = ?3 WHERE day = ?1").bind(r.day, 'The trial post job went silent for 30 minutes. The studio checks Instagram before any retry.', new Date(now).toISOString()).run();
      if (r.line === 'Started (studio)') await autoUncount(env, db, 'trial:' + r.day, 'Web \u00b7 Trial reel'); }
  if (!es.some((e) => { const w = autoWindow(e, AUTO_CONFIG); return now >= w.from && now <= w.to; })) return null;
  const plan = autoPostPlan(now, AUTO_CONFIG, caps, await autoState(env, db, names, approvals)), done = [];
  for (const x of plan) {
    if (x.act === 'warn') { await notifyDb(env); await sendType(env, db, 'failed', `auto-warn:${x.reel}:${x.why}`, { title: `${pushWho(x.reel, caps[x.reel])}: won't post by itself`, body: x.why[0].toUpperCase() + x.why.slice(1) + '. Post it by hand if it should go out.', url: '/#reel=' + x.reel, tag: 'auto-' + x.reel }).catch(() => {}); }
    if (x.act !== 'post') { done.push(`${x.key} ${x.act}: ${x.why}`); continue; }
    const token = wakeToken(env), t = new Date(now).toISOString(), stale = new Date(now - POST_STALE_MS).toISOString();
    let inputs, claim;
    if (x.trial) {   // a trial: claim the day's ig_trial row (the lock), then ig-publish posts it as an Instagram TRIAL reel (never a normal post)
      const tg = reviewTarget(x.key, caps), q = ((/-r$/.test(x.tday) ? TRIAL_PLAN.reposts : TRIAL_PLAN.queue) || []).find((y) => y && y.day === x.tday.slice(0, 10)) || {};
      if (!tg || tg.reel !== x.reel || !tg.first) { done.push(`${x.key} warn: no first line in the trial plan`); continue; }
      claim = await db.prepare('INSERT INTO ig_trial (day, ch, reel, first_line, kind, why, state, line, error, media_id, permalink, at, started) VALUES (?1, \'web\', ?2, ?3, ?4, ?5, \'queued\', \'Starting (studio)\', NULL, NULL, NULL, ?6, ?6) ON CONFLICT(day) DO UPDATE SET reel = excluded.reel, first_line = excluded.first_line, kind = excluded.kind, why = excluded.why, state = \'queued\', line = \'Starting (studio)\', error = NULL, media_id = NULL, permalink = NULL, at = ?6, started = ?6 WHERE ig_trial.state = \'failed\' OR (ig_trial.state <> \'posted\' AND ig_trial.at < ?7) OR (ig_trial.state = \'posted\' AND ig_trial.at < ?8)')
        .bind(x.tday, x.reel, tg.first.slice(0, 300), String(q.kind || '').slice(0, 20) || null, String(q.why || '').slice(0, 300) || null, t, stale, ((AUTO_CONFIG.again || []).find((a) => a.key === x.key && a.reel === x.reel) || {}).before || '').run();
      inputs = { reel: x.reel, channel: 'web', auto: '1', trial: TRIAL_PLAN.graduation === 'SS_PERFORMANCE' ? 'SS_PERFORMANCE' : 'MANUAL', first_line: tg.first, trial_day: x.tday };
    } else {
      claim = await db.prepare('INSERT INTO ig_publish (reel, ch, state, line, error, media_id, permalink, at, started) VALUES (?1, ?2, \'queued\', \'Starting (studio)\', NULL, NULL, NULL, ?3, ?3) ON CONFLICT(reel) DO UPDATE SET state = \'queued\', line = \'Starting (studio)\', error = NULL, media_id = NULL, permalink = NULL, at = ?3, started = ?3 WHERE ig_publish.state = \'failed\' OR (ig_publish.state <> \'posted\' AND ig_publish.at < ?4)')
        .bind(x.reel, x.ch, t, stale).run();
      inputs = { reel: x.reel, channel: x.ch, auto: '1' };
    }
    if (!claim || !claim.meta || claim.meta.changes !== 1) { done.push(`${x.key} busy`); continue; }
    const id = x.trial ? x.key : x.reel;
    await db.prepare('INSERT INTO auto_try (reel, n, at, why) VALUES (?1, 1, ?2, ?3) ON CONFLICT(reel) DO UPDATE SET n = auto_try.n + 1, at = excluded.at, why = excluded.why').bind(id, t, x.why).run();
    let res = null;
    if (token) { try { res = await fetch(`https://api.github.com/repos/${POST_REPO}/actions/workflows/ig-publish.yml/dispatches`, { method: 'POST',
      headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json' },
      body: JSON.stringify({ ref: 'main', inputs }) }); } catch { /* below */ } }
    if (!res || res.status !== 204) {
      const why = !token ? 'The studio has no GitHub key to start the post job.' : !res ? 'GitHub did not answer.' : 'GitHub refused to start the post job (HTTP ' + res.status + ').';
      if (x.trial) { await db.prepare("UPDATE ig_trial SET state = 'failed', line = 'Failed', error = ?2, at = ?3 WHERE day = ?1").bind(x.tday, why, new Date().toISOString()).run();
        await notifyDb(env); await sendType(env, db, 'failed', 'trial-failed:' + x.tday + ':' + t, { title: 'Web \u00b7 Trial reel: post it by hand', body: why, url: '/#trial', tag: 'trial-' + x.tday }).catch(() => {}); }
      else { await db.prepare("UPDATE ig_publish SET state = 'failed', line = 'Failed', error = ?2, at = ?3 WHERE reel = ?1").bind(x.reel, why, new Date().toISOString()).run();
        await notifyPostResult(env, db, x.reel, 'failed', await db.prepare('SELECT * FROM ig_publish WHERE reel = ?1').bind(x.reel).first()); }
      done.push(`${x.key} dispatch failed`); continue; }
    // GitHub said yes: told apart from a run that was cut off before it asked
    await (x.trial ? db.prepare("UPDATE ig_trial SET line = 'Started (studio)' WHERE day = ?1 AND state = 'queued' AND line = 'Starting (studio)'").bind(x.tday)
      : db.prepare("UPDATE ig_publish SET line = 'Started (studio)' WHERE reel = ?1 AND state = 'queued' AND line = 'Starting (studio)'").bind(x.reel)).run();
    done.push(`${x.key} started (${x.why})`);
  }
  return done.length ? done : null;
}
export async function lateTick(env, now = Date.now(), fetchFn = fetch) {
  if (!lateTurn(now)) return null;
  // the queue's own times count for a channel in a queue (re.toggle), so listApprovals and not the stored rows
  const caps = await captionsOf(env), approvals = lateRows((await listApprovals(env, caps, now)).map((a) => ({ ...a, state: 'approved' })), now); if (!approvals.length) return null;
  const names = [...new Set(approvals.map((a) => a.reel).filter(Boolean))];
  const st = await autoState(env, await autoDb(env), names, approvals), up = (k) => { const t = /^trial:(.+)$/.exec(k); return t ? (st.trials[t[1]] || {}).state === 'posted' : st.uploaded.has(k) || (st.rows[k] || {}).state === 'posted'; };
  const notes = lateNotes(now, approvals, autoPostPlan(now, AUTO_CONFIG, caps, st), up); if (!notes.length) return null;
  return { notes, sent: await sendNotes(wakeToken(env), POST_REPO, notes, fetchFn) };
}
// ---- Upload watch (24 Dec 2026): read-only key checks from an hour before each approved reel; the rules and words are in src/upload-watch.js
async function accessKeys(env) {
  await perfDb(env); await ytDb(env);
  const ig = {}, yt = {}, one = await env.DB.prepare('SELECT token FROM ig_token WHERE id = 1').first(); if (one) ig.web = one.token;
  for (const r of ((await env.DB.prepare('SELECT slot, token FROM ig_tokens').all()).results || [])) { const ch = Object.keys(WATCH_SLOT).find((c) => WATCH_SLOT[c] === r.slot); if (ch && ch !== 'web') ig[ch] = r.token; }
  for (const r of ((await env.DB.prepare('SELECT ch, refresh, channel_id FROM yt_conn').all()).results || [])) yt[r.ch] = r;
  return (x) => (x.site === 'ig' ? checkInstagram(ig[x.ch], ((AUTO_CONFIG.channels || {})[x.ch] || {}).account)
    : checkYouTube(yt[x.ch] && yt[x.ch].refresh, String(env.YT_CLIENT_ID || '').trim(), String(env.YT_CLIENT_SECRET || '').trim(), yt[x.ch] && yt[x.ch].channel_id));
}
export async function queueTick(env, now = Date.now(), fetchFn = fetch) {
  const token = wakeToken(env); if (!token || new Date(now).getUTCMinutes() % 10 > 1) return false;
  const r = await fetchFn(`https://api.github.com/repos/${POST_REPO}/actions/workflows/render-queue.yml/dispatches`, { method: 'POST',
    headers: { Authorization: `Bearer ${token}`, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'Content-Type': 'application/json' }, body: JSON.stringify({ ref: 'main', inputs: { cmd: 'tick' } }), signal: AbortSignal.timeout(8000) });
  return r.status === 204;
}
export async function accessWatch(env, now = Date.now()) {
  if (!env.DB) return null;
  const caps = await captionsOf(env), approvals = await autoApprovals(env, caps, now), es = autoEntries(approvals, caps);
  if (!es.some((e) => { const left = autoDue(e) - now; return left > 0 && left <= AUTO_PRE_MS; })) return null;
  const db = await autoDb(env), items = watchList(now, autoPostPlan(now, AUTO_CONFIG, caps, await autoState(env, db, es.map((e) => e.reel), approvals)), AUTO_CONFIG);
  if (!items.length) return null;
  await db.prepare('CREATE TABLE IF NOT EXISTS upload_watch (id TEXT PRIMARY KEY, state TEXT NOT NULL, why TEXT, bad INTEGER NOT NULL, last TEXT NOT NULL)').run();
  await notifyDb(env);
  return uploadWatch(now, items, { check: await accessKeys(env), send: (key, payload) => sendType(env, db, 'failed', key, payload), store: {
    get: (id) => db.prepare('SELECT state, why, bad, last FROM upload_watch WHERE id = ?1').bind(id).first(),
    put: (id, r) => db.prepare('INSERT INTO upload_watch (id, state, why, bad, last) VALUES (?1, ?2, ?3, ?4, ?5) ON CONFLICT(id) DO UPDATE SET state = excluded.state, why = excluded.why, bad = excluded.bad, last = excluded.last').bind(id, r.state, r.why, r.bad, r.last).run()
      .then(async (o) => { const x = items.find((q) => q.id === id); if (env.REELS && x && (r.state === 'ok' || r.bad >= 2)) { try { await keyCritical(env, x, r.state !== 'ok', YT_NAME[x.ch] || x.ch); } catch { /* the phones were told */ } } return o; }) } });
}
// POST /api/upload-watch (the primary sign-in): { "mode": "now" } asks about every channel's real keys; { "mode": "test" } sends Instagram and Google a made-up key
// through the same rules and returns the alert it would send. Neither saves anything or sends a push.
async function accessApi(request, env) {
  if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel' || !(await isPrimary(request, env))) return jres({ error: 'forbidden' }, 403);
  let b = null; try { b = await request.json(); } catch { /* below */ }
  if (!env.DB || !b || !['now', 'test'].includes(b.mode)) return jres({ error: 'bad-request' }, 400);
  const now = Date.now(), due = now + 59 * 60e3, plan = Object.entries(AUTO_CONFIG.channels || {}).map(([ch]) => ({ ch, act: 'wait', due })), all = watchList(now, plan, AUTO_CONFIG);
  try {
    if (b.mode === 'now') { const check = await accessKeys(env); return jres({ mode: 'now', channels: await Promise.all(all.map(async (x) => ({ site: x.site, ch: x.ch, ...(await check(x)) }))) }); }
    const mem = {}, alerts = [], id = String(env.YT_CLIENT_ID || '').trim(), sec = String(env.YT_CLIENT_SECRET || '').trim(), items = all.filter((x) => x.ch === 'web');
    const io = { store: { get: async (k) => mem[k], put: async (k, r) => { mem[k] = r; } }, send: async (key, payload) => { alerts.push(payload); return 'test, not sent'; },
      check: (x) => (x.site === 'ig' ? checkInstagram('upload-watch-test-not-a-real-key') : checkYouTube('upload-watch-test-not-a-real-key', id, sec)) };
    const log = []; for (const t of [now, now + 120e3, now + 240e3]) log.push(await uploadWatch(t, items, io));
    return jres({ mode: 'test', log, alerts });
  } catch { return jres({ error: 'unavailable' }, 503); }
}
// GET /api/auto: switches, holds and every approved reel with what the studio will do; POST { ch, off } switches a channel off/on, { reel, hold } holds/releases a reel
async function autoApi(request, env) {
  let db; try { db = await autoDb(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  if (request.method === 'POST') {
    if (request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403);
    let b = null; try { b = await request.json(); } catch { /* below */ }
    const t = new Date().toISOString();
    const chs = b && b.ch === 'all' ? Object.keys(AUTO_CONFIG.channels) : b && typeof b.ch === 'string' && AUTO_CONFIG.channels[b.ch] ? [b.ch] : [];
    // one tap pauses a channel or all of them, in one go; a channel already in that state keeps the time it was switched
    if (chs.length) await db.batch(chs.map((ch) => db.prepare('INSERT INTO auto_switch (ch, off, at) VALUES (?1, ?2, ?3) ON CONFLICT(ch) DO UPDATE SET off = excluded.off, at = excluded.at WHERE auto_switch.off <> excluded.off').bind(ch, b.off ? 1 : 0, t)));
    else if (b && typeof b.reel === 'string' && (POST_REEL.test(b.reel) || REVIEW_KEY.test(b.reel))) {
      if (b.hold && b.hand) {   // "Post this one myself": never while the studio is putting it up, or once it is up (that would be a second post)
        const tr = /^trial:(.+)$/.exec(b.reel); if (tr) await trialDb(env);
        const w = await (tr ? db.prepare('SELECT state, at FROM ig_trial WHERE day = ?1').bind(tr[1]) : db.prepare('SELECT state, at FROM ig_publish WHERE reel = ?1').bind(b.reel)).first(), up = !tr && await db.prepare('SELECT id FROM reel_uploaded WHERE id = ?1').bind(b.reel).first();
        if (up || (w && w.state === 'posted')) return jres({ error: 'up', why: 'it\u2019s already on Instagram' }, 409);
        if (w && w.state !== 'failed' && Date.now() - Date.parse(w.at) < POST_STALE_MS) return jres({ error: 'busy', why: 'the studio is putting it up right now. If that fails, you can post it yourself' }, 409);
      }
      if (b.hold) await db.prepare('INSERT INTO auto_hold (reel, at) VALUES (?1, ?2) ON CONFLICT(reel) DO NOTHING').bind(b.reel, t).run(); else await db.prepare('DELETE FROM auto_hold WHERE reel = ?1').bind(b.reel).run(); }
    else return jres({ error: 'bad-request' }, 400);
  }
  try {
  const caps = await captionsOf(env), approvals = await autoApprovals(env, caps), es = autoEntries(approvals, caps), now = Date.now();
  const st = await autoState(env, db, es.map((e) => e.reel), approvals);
  const reels = es.filter((e) => autoWindow(e, AUTO_CONFIG).to > now - DAY_MS).map((e) => {
    const c = AUTO_CONFIG.channels[e.ch] || {}, m = caps[e.reel] || {}, row = e.trial ? st.trials[e.tday] : st.rows[e.reel], w = autoWindow(e, AUTO_CONFIG), id = e.trial ? e.key : e.reel;
    const p = autoPostPlan(Math.min(Math.max(now, w.due), w.to), AUTO_CONFIG, caps, st).find((x) => x.key === e.key);
    const state = (!e.trial && st.uploaded.has(e.reel)) || (row && row.state === 'posted') ? 'posted' : row && row.state !== 'failed' ? 'posting' : st.holds.has(id) ? 'held' : !c.on || st.off.has(e.ch) ? 'off' : p && p.act === 'warn' ? 'problem' : row && row.state === 'failed' ? 'failed' : 'armed';
    return { reel: e.reel, key: e.key, ch: e.ch, postOn: e.postOn, postAt: e.postAt, title: hookLine(m.caption), state, why: p ? p.why : '', error: row && row.state === 'failed' ? row.error : null, permalink: row ? row.permalink : null, tries: st.tries[id] || 0, trial: e.trial };
  });
  const channels = Object.fromEntries(Object.entries(AUTO_CONFIG.channels).map(([k, c]) => [k, { studio: !!c.on, app: !st.off.has(k), account: c.account || null, since: st.off.get(k) || null }]));
  return jres({ release: 'approval', trials: !!AUTO_CONFIG.trials, channels, reels, held: [...st.holds] });
  } catch { return jres({ error: 'db-unavailable' }, 503); }
}
// ---- YouTube Shorts for every channel (client, 23 Dec 2026 20:36 IST: "each reel starting today uploads on their Instagram as well as Shorts channel";
// web main + web trials share one Shorts channel). One Google sign-in per studio channel, all under one Google account. Only the signed-in app can
// start or finish a connect: GET /yt/connect?ch=<web|tech|c3|story|toggle> makes a one-time state (D1 + an HttpOnly cookie, 15 min) and sends him to Google's consent
// for upload, read-only and youtube (adding a Short to a playlist needs it, client 23 Dec 22:31 IST; Google has no narrower one. Our code never deletes); GET /yt/callback checks the state, swaps the code, reads the channel he picked and
// keeps the refresh token in D1 for that studio channel. A YouTube channel can serve one studio channel only, and Turns Out must match youtube.match.
// The token is never shown or logged. POST /api/yt/access?ch=<ch> gives a GitHub job (signed in like the collector) a 1-hour access token; GET /api/yt
// says which channel is connected where. Uploads: scripts/yt-publish.mjs.
// youtube.force-ssl (read and answer comments) and yt-analytics.readonly (detailed numbers) are asked for from 24 Dec 2026 so a channel is connected only once.
// Every box must be ticked: otherwise nothing is saved and the key already in the app keeps working (reconnecting web, Tech, Turns Out and One Last Thing, 25 Dec).
export const YT_SCOPES = ['youtube.upload', 'youtube.readonly', 'youtube', 'youtube.force-ssl', 'yt-analytics.readonly'].map((s) => 'https://www.googleapis.com/auth/' + s).join(' ');
export const ytAllGranted = (granted) => { const g = String(granted || '').split(/\s+/); return YT_SCOPES.split(' ').every((s) => g.includes(s)); };
const YT_STATE_MS = 15 * 60e3;
export const YT_CHANNELS = ['web', 'tech', 'c3', 'story', 'toggle'];
const ytCh = (v) => (YT_CHANNELS.includes(String(v || '')) ? String(v) : null);
async function ytDb(env) {
  if (!env.DB) return null;
  await env.DB.batch([env.DB.prepare('CREATE TABLE IF NOT EXISTS yt_state2 (state TEXT PRIMARY KEY, ch TEXT NOT NULL, at TEXT NOT NULL)'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS yt_token (id INTEGER PRIMARY KEY CHECK (id = 1), refresh TEXT NOT NULL, channel_id TEXT, channel_title TEXT, channel_url TEXT, saved_at TEXT NOT NULL)'),
    env.DB.prepare('CREATE TABLE IF NOT EXISTS yt_conn (ch TEXT PRIMARY KEY, refresh TEXT NOT NULL, channel_id TEXT, channel_title TEXT, channel_url TEXT, saved_at TEXT NOT NULL)'),
    // the Turns Out connect made before 23 Dec 21:30 IST (one row, no channel) becomes the c3 row
    env.DB.prepare('INSERT OR IGNORE INTO yt_conn (ch, refresh, channel_id, channel_title, channel_url, saved_at) SELECT \'c3\', refresh, channel_id, channel_title, channel_url, saved_at FROM yt_token WHERE id = 1')]);
  return env.DB;
}
const ytPage = (title, line) => html(`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${escHtml(title)}</title></head><body style="font:17px/1.5 system-ui,sans-serif;max-width:32rem;margin:3rem auto;padding:0 1rem"><h1 style="font-size:1.3rem">${escHtml(title)}</h1><p>${escHtml(line)}</p><p><a href="/">Back to the app</a></p></body></html>`);
const escHtml = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const YT_NAME = { web: 'web (@webin20sec)', tech: 'Tech (@techin20sec)', c3: 'Turns Out', story: 'storytelling', toggle: 're.toggle' };
export const ytChannelOk = (ch, match) => !!ch && new RegExp(match || 'turns ?out|itturns', 'i').test(`${ch.title || ''} ${ch.customUrl || ''}`);
// the channel as Google's own list names it: he picks from that list, and it also holds old channels that are not ours (26 Dec 2026)
const ytListed = (k) => { const c = ((AUTO_CONFIG.youtube || {}).channels || {})[k] || {}; return c.name ? `the channel called "${c.name}"` : `the ${YT_NAME[k]} channel`; };
// may this YouTube channel be connected as studio channel `want`? others = { ch: channel_id } of the other connected studio channels;
// ids = { ch: channel id } where design/auto-post.json youtube.channels.<ch>.id names the exact channel: only that one fits, and it fits nowhere else
export function ytPickOk(want, ch, others = {}, match, ids = {}) {
  if (!ch || !ytCh(want)) return { ok: false, why: 'no channel' };
  const dup = Object.entries(others).find(([k, id]) => k !== want && id && id === ch.id);
  if (dup) return { ok: false, why: `"${ch.title}" is already connected as the ${YT_NAME[dup[0]]} Shorts channel. Open the link again and pick ${ytListed(want)}.` };
  const owner = Object.keys(ids).find((k) => ids[k] === ch.id);
  if ((ids[want] && ids[want] !== ch.id) || (owner && owner !== want)) return { ok: false, why: `You picked "${ch.title}"${owner ? `, which is ${YT_NAME[owner]}` : ''}. Open the link again and pick ${ytListed(want)}.` };
  const isC3 = ytChannelOk(ch, match);
  if (want === 'c3' && !isC3) return { ok: false, why: `You picked "${ch.title}". Open the link again and pick ${ytListed(want)}.` };
  if (want !== 'c3' && isC3) return { ok: false, why: `You picked "${ch.title}", which is Turns Out. Open the link again and pick ${ytListed(want)}.` };
  return { ok: true };
}
async function ytConnect(request, env, p, url) {
  const id = String(env.YT_CLIENT_ID || '').trim(), sec = String(env.YT_CLIENT_SECRET || '').trim(), redirect = url.origin + '/yt/callback';
  if (!id || !sec) return ytPage('YouTube is not set up yet', 'The secrets YT_CLIENT_ID and YT_CLIENT_SECRET are not in yet (or the app has not been deployed since). Add them in GitHub, then try again in a few minutes.');
  const db = await ytDb(env); if (!db) return ytPage('Not available', 'The app database is not connected.');
  const secure = url.protocol === 'https:' ? '; Secure' : '';
  if (p === '/yt/connect') {
    const want = ytCh(url.searchParams.get('ch'));
    if (!want) return ytPage('Which channel?', 'Open the connect link from the app: it says which channel (web, Tech, Turns Out, One Last Thing or re.toggle) to connect.');
    const state = b64u(crypto.getRandomValues(new Uint8Array(24))), now = new Date();
    await db.batch([db.prepare('DELETE FROM yt_state2 WHERE at < ?1').bind(new Date(now - YT_STATE_MS).toISOString()), db.prepare('INSERT INTO yt_state2 (state, ch, at) VALUES (?1, ?2, ?3)').bind(state, want, now.toISOString())]);
    const u = new URL('https://accounts.google.com/o/oauth2/v2/auth');
    for (const [k, v] of Object.entries({ client_id: id, redirect_uri: redirect, response_type: 'code', scope: YT_SCOPES, access_type: 'offline', prompt: 'consent select_account', include_granted_scopes: 'false', state })) u.searchParams.set(k, v);
    return go(u.toString(), { 'Set-Cookie': `yt_state=${state}; Path=/yt/; Max-Age=900; HttpOnly; SameSite=Lax${secure}` });
  }
  // /yt/callback
  const state = url.searchParams.get('state') || '', code = url.searchParams.get('code') || '', ck = (/(?:^|;\s*)yt_state=([\w-]+)/.exec(request.headers.get('Cookie') || '') || [])[1] || '';
  const clear = { 'Set-Cookie': `yt_state=; Path=/yt/; Max-Age=0; HttpOnly; SameSite=Lax${secure}` };
  const row = state ? await db.prepare('SELECT ch, at FROM yt_state2 WHERE state = ?1').bind(state).first() : null;
  if (state) await db.prepare('DELETE FROM yt_state2 WHERE state = ?1').bind(state).run();   // one use only
  const fresh = row && Date.now() - Date.parse(row.at) < YT_STATE_MS, want = row ? ytCh(row.ch) : null;
  if (!fresh || !want || !ck || !(await safeEqual(ck, state))) { const r = ytPage('Not connected', 'This sign-in link is old or was not started from the app. Open the connect link from the app again.'); r.headers.append('Set-Cookie', clear['Set-Cookie']); return r; }
  if (!code) return ytPage('Not connected', 'Google did not give access (' + String(url.searchParams.get('error') || 'cancelled').slice(0, 60) + '). Nothing was saved.');
  let tok = null;
  try { const r = await fetch('https://oauth2.googleapis.com/token', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ code, client_id: id, client_secret: sec, redirect_uri: redirect, grant_type: 'authorization_code' }) }); tok = await r.json().catch(() => null); } catch { /* below */ }
  if (!tok || !tok.access_token) return ytPage('Not connected', 'Google would not finish the sign-in (' + String((tok && tok.error) || 'no answer').slice(0, 60) + '). Nothing was saved. Try the link again.');
  if (!tok.refresh_token) return ytPage('Not connected', 'Google gave no lasting key. Nothing was changed: uploads carry on as before. Open the link again and tick every box. Do not remove "Studio uploads" from your Google account: that stops the uploads.');
  const granted = String(tok.scope || '');
  if (!ytAllGranted(granted)) return ytPage('Not connected', 'Not every box was ticked. Nothing was changed: uploads carry on as before. Open the link again and tick every box.');
  let ch = null;
  try { const r = await fetch('https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true', { headers: { Authorization: 'Bearer ' + tok.access_token } }); const j = await r.json(); ch = j.items && j.items[0] ? { id: j.items[0].id, title: j.items[0].snippet.title, customUrl: j.items[0].snippet.customUrl || '' } : null; } catch { /* below */ }
  if (!ch) return ytPage('Not connected', `That Google sign-in has no YouTube channel. Open the link again and pick ${ytListed(want)}.`);
  const others = {}; for (const r of ((await db.prepare('SELECT ch, channel_id FROM yt_conn').all()).results || [])) others[r.ch] = r.channel_id;
  const ycfg = AUTO_CONFIG.youtube || {}, ids = Object.fromEntries(Object.entries(ycfg.channels || {}).filter(([, c]) => c.id).map(([k, c]) => [k, c.id]));
  const ok = ytPickOk(want, ch, others, ycfg.match, ids);
  if (!ok.ok) return ytPage('Not connected', ok.why);
  await db.prepare('INSERT INTO yt_conn (ch, refresh, channel_id, channel_title, channel_url, saved_at) VALUES (?1, ?2, ?3, ?4, ?5, ?6) ON CONFLICT(ch) DO UPDATE SET refresh = excluded.refresh, channel_id = excluded.channel_id, channel_title = excluded.channel_title, channel_url = excluded.channel_url, saved_at = excluded.saved_at')
    .bind(want, tok.refresh_token, ch.id, ch.title, ch.customUrl, new Date().toISOString()).run();
  const r = ytPage('YouTube connected', `Connected "${ch.title}"${ch.customUrl ? ' (' + ch.customUrl + ')' : ''} as the ${YT_NAME[want]} Shorts channel. You can close this page.`);
  r.headers.append('Set-Cookie', clear['Set-Cookie']); return r;
}
// Every Short of ours with its numbers, for the app's Library (client, 25 Dec 2026). scripts/yt-numbers.mjs sends one channel's whole list after each read
// (POST { ch, subscribers, from, videos }): it replaces that channel's rows from `from` on, so a Short deleted on YouTube goes away here too; watch time is
// kept when a read has none. GET -> { readAt, channels: { ch: { subscribers, readAt } }, videos: [newest first] }. A store fault answers 503, never an empty list.
async function ytVideos(request, env) {
  const db = env.DB; if (!db) return jres({ error: 'no-db' }, 501);
  try {
    await db.batch([db.prepare('CREATE TABLE IF NOT EXISTS yt_video (id TEXT PRIMARY KEY, ch TEXT NOT NULL, reel TEXT, title TEXT, published TEXT NOT NULL, views INTEGER, likes INTEGER, comments INTEGER, seconds REAL, status TEXT, fault TEXT, watch_s REAL, watch_pct REAL, read_at TEXT NOT NULL)'),
      db.prepare('CREATE TABLE IF NOT EXISTS yt_channel (ch TEXT PRIMARY KEY, subscribers INTEGER, read_at TEXT NOT NULL)'), db.prepare(STAMP_SQL)]);
    if (request.method === 'POST') {
      if (request.headers.get('X-Requested-With') !== 'reel' || !(await isPrimary(request, env))) return jres({ error: 'forbidden' }, 403);
      let b = null; try { b = await request.json(); } catch { /* below */ }
      const ch = b && ytCh(b.ch), list = b && Array.isArray(b.videos) ? b.videos : null, day = (v) => typeof v === 'string' && !Number.isNaN(Date.parse(v)), num = (v) => (Number.isFinite(v) ? v : null);
      if (!ch || !list || list.length > 2000 || !day(b.from) || !list.every((v) => v && /^[\w-]{11}$/.test(v.id || '') && day(v.publishedAt))) return jres({ error: 'bad-request' }, 400);
      const at = new Date().toISOString(), put = db.prepare(`INSERT INTO yt_video (id, ch, reel, title, published, views, likes, comments, seconds, status, fault, watch_s, watch_pct, read_at) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12, ?13, ?14)
        ON CONFLICT(id) DO UPDATE SET ch = ?2, reel = ?3, title = ?4, published = ?5, views = ?6, likes = ?7, comments = ?8, seconds = ?9, status = ?10, fault = ?11, watch_s = COALESCE(?12, watch_s), watch_pct = COALESCE(?13, watch_pct), read_at = ?14`);
      const sets = list.map((v) => put.bind(v.id, ch, REEL_NAME.test(v.reel || '') ? v.reel : null, nStr(v.title, 200), new Date(v.publishedAt).toISOString(), num(v.views), num(v.likes), num(v.comments), num(v.seconds), nStr(v.status, 20), nStr(v.fault, 200) || '', num(v.watchSeconds), num(v.watchPct), at));
      // partial = only the newest Shorts were read (the hourly refresh): the channel's own read time stays, so older numbers never look newer than they are
      await db.batch([...sets, db.prepare('DELETE FROM yt_video WHERE ch = ?1 AND published >= ?2 AND read_at <> ?3').bind(ch, new Date(b.from).toISOString(), at),
        b.partial === true ? db.prepare('UPDATE yt_channel SET subscribers = COALESCE(?2, subscribers) WHERE ch = ?1').bind(ch, num(b.subscribers)) : db.prepare('INSERT INTO yt_channel (ch, subscribers, read_at) VALUES (?1, ?2, ?3) ON CONFLICT(ch) DO UPDATE SET subscribers = ?2, read_at = ?3').bind(ch, num(b.subscribers), at), ...(b.partial === true ? [recentAt(db, 'yt')] : []), bump(db, 'yt')]);
      return jres({ ok: true, saved: list.length });
    }
    return await kept(env, db, 'yt', 'yt-videos', async () => { const v = (await db.prepare('SELECT * FROM yt_video ORDER BY published DESC').all()).results || [], c = (await db.prepare('SELECT * FROM yt_channel').all()).results || [];
    return { readAt: c.map((r) => r.read_at).sort().pop() || null, recentAt: isoOf((await db.prepare("SELECT n FROM num_stamp WHERE k = 'recent:yt'").first())?.n), channels: Object.fromEntries(c.map((r) => [r.ch, { subscribers: r.subscribers, readAt: r.read_at }])),
      videos: v.map((r) => ({ id: r.id, ch: r.ch, reel: r.reel, title: r.title, publishedAt: r.published, url: 'https://youtube.com/shorts/' + r.id, views: r.views, likes: r.likes, comments: r.comments, seconds: r.seconds, status: r.status, fault: r.fault || '', watchSeconds: r.watch_s, watchPct: r.watch_pct, readAt: r.read_at })) }; });
  } catch { return jres({ error: 'db-unavailable' }, 503); }
}
const REEL_NAME = /^showreel-[a-z0-9-]{1,60}$/;
async function ytApi(request, env, p, url) {
  const db = await ytDb(env); if (!db) return jres({ error: 'no-db' }, 501);
  const rows = {}; for (const r of ((await db.prepare('SELECT * FROM yt_conn').all()).results || [])) rows[r.ch] = r;
  if (request.method === 'GET') {
    const channels = {}; for (const c of YT_CHANNELS) { const r = rows[c]; channels[c] = { connected: !!r, channel: r ? r.channel_title : null, url: r ? r.channel_url : null, since: r ? r.saved_at : null }; }
    const c3 = channels.c3;   // the Turns Out fields stay at the top for older readers
    return jres({ connected: c3.connected, channel: c3.channel, url: c3.url, since: c3.since, setUp: !!(env.YT_CLIENT_ID && env.YT_CLIENT_SECRET), channels });
  }
  if (p === '/api/yt/access' && request.method === 'POST' && request.headers.get('X-Requested-With') === 'reel') {
    const want = ytCh(url.searchParams.get('ch') || 'c3'), row = want ? rows[want] : null;
    if (!want) return jres({ error: 'bad-request', message: 'ch is web, tech, c3, story or toggle.' }, 400);
    if (!row) return jres({ error: 'not-connected', message: `YouTube is not connected for ${YT_NAME[want]}: open /yt/connect?ch=${want} in the app.` }, 409);
    let t = null;
    try { const r = await fetch('https://oauth2.googleapis.com/token', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ client_id: String(env.YT_CLIENT_ID || '').trim(), client_secret: String(env.YT_CLIENT_SECRET || '').trim(), refresh_token: row.refresh, grant_type: 'refresh_token' }) }); t = await r.json().catch(() => null); } catch { /* below */ }
    if (!t || !t.access_token) return jres({ error: 'refresh-failed', message: 'Google refused the saved YouTube key (' + String((t && t.error) || 'no answer').slice(0, 40) + '). Connect again from the app.' }, 502);
    return jres({ access_token: t.access_token, expires_in: t.expires_in, ch: want, channel_id: row.channel_id, channel: row.channel_title });
  }
  return jres({ error: 'not-found' }, 404);
}
// GET /api/push/status (signed in, read-only): devices by push host only (never endpoints or keys), the send logs, the cron runs, and the reels due
async function pushStatus(env, db) {
  const q = async (sql) => ((await db.prepare(sql).all().catch((e) => ({ results: [{ error: String(e.message || e) }] }))).results || []);
  await postDb(env).catch(() => {});
  const subs = await q('SELECT endpoint, at FROM push_subs ORDER BY at DESC');
  const now = Date.now();
  let due = [], slots = [], captions = null;
  try {   // every reel with a slot within a day either side (hidden and uploaded ones too, flagged), and the ones a reminder would go to
    const caps = await captionsOf(env); captions = Object.keys(caps).length;
    const up = new Map((await q('SELECT id, at FROM reel_uploaded')).map((r) => [r.id, r.at]));
    slots = Object.entries(caps).filter(([, m]) => m && /^\d{4}-\d{2}-\d{2}$/.test(m.postOn || '')).map(([n, m]) => ({ name: n, due: Date.parse(`${m.postOn}T${postSlot(n, m)}:00+05:30`), hidden: !!m.hidden, uploaded: up.get(n) || null }))
      .filter((x) => Math.abs(x.due - now) <= DAY_MS).sort((a, b) => a.due - b.due).map((x) => ({ ...x, due: new Date(x.due).toISOString() }));
    due = (await dueReels(env, db, now - DAY_MS, now + DAY_MS)).map((x) => x.name);
  } catch (e) { captions = 'error: ' + (e.message || e); }
  return { now: new Date(now).toISOString(), vapid: !!(env.VAPID_PUBLIC_KEY && env.VAPID_PRIVATE_KEY), captions,
    devices: subs.length, subs: subs.map((r) => ({ host: r.endpoint ? new URL(r.endpoint).host : null, at: r.at })),
    slots, remindable: due,
    postLog: await q('SELECT reel, due, at, devices, sent, failed, note FROM post_push_log ORDER BY at DESC LIMIT 20'),
    spareLog: await q('SELECT at, devices, sent, failed, note FROM spare_push_log ORDER BY at DESC LIMIT 5'),
    acks: await q('SELECT at, tag, shown FROM push_ack ORDER BY at DESC LIMIT 20'),
    cronLog: await q('SELECT at, cron, scheduled, result FROM cron_log ORDER BY at DESC LIMIT 30') };
}
// "Send a test notification": the real reminder for the next reel to post (overdue or upcoming, 3 days either side), so the tap tests the deep link
async function testPayload(env, db) {
  try {
    await postDb(env);
    const now = Date.now(), list = await dueReels(env, db, now - 3 * DAY_MS, now + 3 * DAY_MS);
    const x = list.find((r) => r.due >= now - 12 * 3600e3) || list[list.length - 1];
    if (x) { const p = postPayload(x.name, x.m, await reelTitle(env, x.name, x.m)); return { ...p, title: 'Test: ' + p.title, tag: 'test' }; }
  } catch { /* the plain test below */ }
  return { title: 'Test notification', body: 'This is how the reminders will look.', url: '/' };
}

// ---- Reel-uploaded tracking in D1 (binding "DB"). Without the binding the API answers 501 and the pages fall back to localStorage. ----
const ID_RE = /^(\d{4}-\d{2}-\d{2}(-\d{4})?|showreel-[a-z0-9-]{1,60})$/;   // old template dates and showreels (the import is also how a Claude run marks reels the owner says are posted)
const jsonHeaders = { 'Content-Type': 'application/json', ...noStore };
const jres = (obj, status = 200) => new Response(JSON.stringify(obj), { status, headers: jsonHeaders });
// the posted marks of these reels only, looked up by key (90 at a time: D1 takes 100 values a question). A read fault throws.
async function marksOf(db, ids) { const all = [...new Set(ids)], out = [];
  for (let i = 0; i < all.length; i += 90) { const l = all.slice(i, i + 90);
    const r = await db.prepare(`SELECT id, at FROM reel_uploaded WHERE id IN (${l.map((_, k) => '?' + (k + 1)).join(',')})`).bind(...l).all();
    if (!r || !Array.isArray(r.results)) throw new Error('no posted marks'); out.push(...r.results); }
  return out; }
// the posted marks for the timer's reminders and post watch: one read serves a whole tick (it was read 5 times every 2 minutes). The uploader's own guards read fresh.
let upSeen = { at: 0, rows: [], tick: 0 }, tickNo = 0;
async function upRows(db, caps, now) { const t = Date.now(); if (tickNo && upSeen.tick === tickNo && t - upSeen.at < 45e3) return upSeen.rows;
  // only reels planned within 5 days either side: the reminders and the watch never look further
  const near = (x) => Math.abs(Date.parse(x + 'T00:00:00Z') - now) < 5 * DAY_MS, ids = Object.entries(caps || {}).filter(([, m]) => m && near(m.postOn || '')).map(([n]) => n);
  try { const rows = await marksOf(db, ids); upSeen = { at: t, rows, tick: tickNo }; return rows; } catch { return []; } }
let tableReady = false;
async function uploadedDb(env) {
  if (!env.DB) return null;
  if (!tableReady) { await env.DB.exec('CREATE TABLE IF NOT EXISTS reel_uploaded (id TEXT PRIMARY KEY, at TEXT NOT NULL)'); tableReady = true; }
  return env.DB;
}
async function uploadedApi(request, env, p) {
  let db;
  try { db = await uploadedDb(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db' }, 501);
  if (request.method === 'GET' && p === '/api/uploaded') {
    const { results } = await db.prepare('SELECT id, at FROM reel_uploaded').all();
    return jres({ ids: Object.fromEntries((results || []).map((r) => [r.id, r.at])) });
  }
  if (request.method !== 'GET' && request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403); // simple cross-site requests cannot set this header
  let body = null;
  try { body = await request.json(); } catch { /* handled below */ }
  const m = /^\/api\/uploaded\/(\d{4}-\d{2}-\d{2}(?:-\d{4})?|showreel-[a-z0-9-]{1,60})$/.exec(p);   // templates (old) and showreels (owner, 23 Oct)
  if (request.method === 'PUT' && m && body && typeof body.on === 'boolean') {
    if (body.on) await db.prepare('INSERT INTO reel_uploaded (id, at) VALUES (?1, ?2) ON CONFLICT(id) DO UPDATE SET at = excluded.at').bind(m[1], new Date().toISOString()).run();
    else await db.prepare('DELETE FROM reel_uploaded WHERE id = ?1').bind(m[1]).run();
    return jres({ ok: true });
  }
  if (request.method === 'POST' && p === '/api/uploaded/import' && body && body.ids && typeof body.ids === 'object') {
    const rows = Object.entries(body.ids).filter(([id, at]) => ID_RE.test(id) && typeof at === 'string').slice(0, 500);
    // force (owner, 5 Nov 2026): the collector marks reels at their real Instagram time, overwriting a hand-tapped time
    const sql = body.force === true ? 'INSERT INTO reel_uploaded (id, at) VALUES (?1, ?2) ON CONFLICT(id) DO UPDATE SET at = excluded.at' : 'INSERT OR IGNORE INTO reel_uploaded (id, at) VALUES (?1, ?2)';
    if (rows.length) await db.batch(rows.map(([id, at]) => db.prepare(sql).bind(id, at.slice(0, 40))));
    return jres({ ok: true, imported: rows.length });
  }
  return jres({ error: 'bad-request' }, 400);
}

// GET /api/journey (owner, 15 Nov 2026): every scheduled reel's stages, planned to posted (src/journey.js). Posted comes from Mark posted / the
// collector's marks (reel_uploaded) and the collector's caption match (ig_media.template_id). Every source is optional: what is missing shows as waiting.
// stale-while-revalidate (owner, 21 Nov 2026: "Journey takes time in populating, why?"): building the journey asks GitHub for the run
// lists, each reel's jobs and review files (several round trips, 3-8 s on a cold minute). The last answer is kept in this data centre's
// cache for a day and served at once; when it is over 60 s old a fresh one is built in the background for the next open.
const J_FRESH = 60e3, J_STALE = 300e3;
// Owner, 26 Nov 2026: the board froze at 00:48 IST for ~10 h. The answer lived only in this data centre's Cache API, and every cache failure was
// swallowed (a put that threw left the 00:48 copy in place with nothing saying so). Now the answer lives in D1 (one row, the same for every phone and
// data centre) with its build time, and a failed build records WHY (note, time, count) next to it. Every answer carries builtAt, buildMs, age, and
// error {note, at, n} while the last build failed (stale:true once over 5 minutes old), plus warn (swallowed GitHub / subrequest failures of the
// build). An answer over 5 minutes old is rebuilt in the request; 1-5 minutes old is served and rebuilt in the background.
let jReady = false;
async function journeyDb(env) {
  if (!env.DB) return null;
  if (!jReady) { await env.DB.exec('CREATE TABLE IF NOT EXISTS journey_answer (id INTEGER PRIMARY KEY, body TEXT, built_at TEXT, build_ms INTEGER, err_note TEXT, err_at TEXT, err_n INTEGER NOT NULL DEFAULT 0)'); jReady = true; }
  return env.DB;
}
const jHead = { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' };
async function journeyFast(env, ctx) {
  let db = null, dbNote = null;
  try { db = await journeyDb(env); } catch (e) { dbNote = 'journey store: ' + String(e && e.message || e).slice(0, 60); }
  const build = async () => {   // -> { j } on success, { fail: note } on failure; records the outcome in D1
    const t0 = Date.now(); let r, note = null;
    try { r = await journey(env); } catch (e) { r = null; note = String(e && e.message || e).slice(0, 100); }
    let j = null;
    if (r && r.ok) { try { j = await r.json(); } catch (e) { note = 'unreadable journey: ' + String(e && e.message || e).slice(0, 60); } }
    else if (r) { try { note = (await r.json()).note; } catch { /* plain */ } note = note || 'journey ' + r.status; }
    if (j) { j.builtAt = new Date().toISOString(); j.buildMs = Date.now() - t0;
      if (db) { try { await db.prepare('INSERT INTO journey_answer (id, body, built_at, build_ms, err_note, err_at, err_n) VALUES (1, ?1, ?2, ?3, NULL, NULL, 0) ON CONFLICT(id) DO UPDATE SET body = excluded.body, built_at = excluded.built_at, build_ms = excluded.build_ms, err_note = NULL, err_at = NULL, err_n = 0')
        .bind(JSON.stringify(j), j.builtAt, j.buildMs).run(); } catch (e) { j.warn = (j.warn || []).concat('save failed: ' + String(e && e.message || e).slice(0, 60)); } }
      return { j }; }
    if (db) { try { await db.prepare('INSERT INTO journey_answer (id, err_note, err_at, err_n) VALUES (1, ?1, ?2, 1) ON CONFLICT(id) DO UPDATE SET err_note = excluded.err_note, err_at = excluded.err_at, err_n = journey_answer.err_n + 1')
      .bind(note, new Date().toISOString()).run(); } catch { /* the response still carries the note */ } }
    return { fail: note }; };
  const send = (j, status, age) => new Response(JSON.stringify(j), { status, headers: { ...jHead, 'X-Journey-Age': String(age) } });
  let row = null;
  if (db) { try { row = await db.prepare('SELECT body, built_at, build_ms, err_note, err_at, err_n FROM journey_answer WHERE id = 1').first(); } catch (e) { dbNote = 'journey store: ' + String(e && e.message || e).slice(0, 60); } }
  let old = null; try { old = row && row.body ? JSON.parse(row.body) : null; } catch { /* rebuild */ }
  const age = old && row.built_at ? Date.now() - Date.parse(row.built_at) : Infinity;
  if (old && age <= J_STALE) {
    if (age > J_FRESH && ctx) ctx.waitUntil(build().catch(() => {}));
    old.age = Math.round(age / 1000); if (row.err_note) old.error = { note: row.err_note, at: row.err_at, n: row.err_n };
    return send(old, 200, old.age);
  }
  const res = await build();
  if (res.j) { res.j.age = 0; return send(res.j, 200, 0); }
  const error = { note: res.fail || dbNote || 'build failed', at: new Date().toISOString(), n: (row && row.err_n || 0) + 1 };
  if (old) { old.stale = true; old.age = Math.round(age / 1000); old.error = error; return send(old, 200, old.age); }
  return send({ error: 'journey-failed', note: error.note, at: error.at }, 500, 0);
}
async function journey(env) {
  let captions = {}, uploaded = {}, media = {};
  try { captions = await captionsOf(env); } catch { /* empty journey */ }
  if (env.DB) {
    try { uploaded = Object.fromEntries(((await env.DB.prepare('SELECT id, at FROM reel_uploaded').all()).results || []).map((r) => [r.id, r.at])); } catch { /* none yet */ }
    try { for (const r of (await env.DB.prepare('SELECT template_id, permalink, posted_at FROM ig_media WHERE template_id IS NOT NULL ORDER BY posted_at').all()).results || []) media[r.template_id] = r; } catch { /* none yet */ }
  }
  try { return jres(await journeyApi(env, { captions, postSlot, chOf: chOfReel, uploaded, media })); }
  catch (e) { return jres({ error: 'journey-failed', note: String(e && e.message || e).slice(0, 80) }, 500); }
}

// reel media (owner, 3 Nov 2026) live in the PRIVATE R2 bucket "aquarii-reels" (binding REELS; scripts/r2.sh), served only to signed-in users.
// The repo is public, so nothing goes to the GitHub releases any more. v/<name> = MP4 and review PNG (an R2 lifecycle rule deletes them
// 15 days after upload), c/<name> = cover, config json and the minutes meter (kept). Range requests are answered so phones can seek.
// /api/showreels lists a reel while its MP4 or its cover is there: after 15 days only the cover (and the post text) remain.
const REEL = /^\/reels\/((?:study\/|ver\/|drafts\/|looks\/|lab\/)?showreel-[a-z0-9-]{1,60}\.(?:mp4|jpg|json|png))$/;   // study/: the Showreel workflow's short previews (21 Nov 2026), opened by link; ver/: each render version kept (4 Dec 2026); looks/: A/B/C look boards and 5 s clips (16 Dec 2026); lab/: small lasting copies of older versions, both kinds under c/ (24 Dec 2026)
const TYPES = { mp4: 'video/mp4', jpg: 'image/jpeg', json: 'application/json; charset=utf-8', png: 'image/png' };
const reelKey = (name) => name.startsWith('lab/') ? 'c/' + name : (name.startsWith('drafts/') || name.startsWith('looks/')) ? name : (/\.(mp4|png)$/.test(name) ? 'v/' : 'c/') + name;
async function listAll(bucket, prefix) {
  const out = [];
  let cursor;
  do { const r = await bucket.list({ prefix, delimiter: '/', cursor, limit: 1000 }); out.push(...r.objects); cursor = r.truncated ? r.cursor : undefined; } while (cursor);
  return out;
}
// Tests (task 14, owner 27 Nov 2026: test renders were invisible): every video under study/ (previews, tests, kit samples) for the app's Tests list,
// newest first (not the storytelling films, which play in the studio app's Stories group), with its date and cover (study/<name>-cover-auto.jpg when the R2 workflow made one). Never posted, never counted as a reel.
async function testsList(env) {
  if (!env.REELS) return jres({ error: 'no-store' }, 503);
  const [v, c] = await Promise.all([listAll(env.REELS, 'v/study/'), listAll(env.REELS, 'c/study/')]);
  const covers = new Map(c.map((o) => [o.key.slice(8), o]));
  const url = (o) => `/reels/${o.key.slice(2)}?v=${o.uploaded.getTime()}`;
  const tests = v.filter((o) => /^v\/study\/showreel-(?!story-\d)[a-z0-9-]{1,60}\.mp4$/.test(o.key)).map((o) => { const base = o.key.slice(8, -4), cv = covers.get(base + '-cover-auto.jpg') || covers.get(base + '-cover.jpg');
    return { name: base, video: url(o), cover: cv ? url(cv) : null, at: o.uploaded.toISOString(), mb: Math.round(o.size / 1048576 * 10) / 10 }; })
    .sort((x, y) => (x.at < y.at ? 1 : -1)).slice(0, 60);
  return jres({ tests });
}
// ---- the app's build (task 19, owner 27 Nov 2026: the installed app hung on an old copy all afternoon): a short fingerprint of the deployed
// index.html. The page is served with it written in (__APP_BUILD__), and GET /api/version returns it; the app compares the two on open and on
// resume and reloads once when they differ (templates/index.html "fresh").
let BUILD = null;
async function buildOf(text) { const h = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text))); return [...h.slice(0, 6)].map((b) => b.toString(16).padStart(2, '0')).join(''); }
async function appVersion(env) { if (!BUILD) { const r = await env.ASSETS.fetch(new Request('https://assets.local/')); BUILD = await buildOf(await r.text()); } return BUILD; }
let STUDIO_LIVE = null;   // { on, at }: the studio.json switch, read at most once a minute per isolate
async function studioLive(env) {
  if (STUDIO_LIVE && Date.now() - STUDIO_LIVE.at < 60000) return STUDIO_LIVE.on;
  let on = false; try { const r = await env.ASSETS.fetch(new Request('https://assets.local/studio/studio.json')); if (r.ok) on = (await r.json()).live === true; } catch { /* stay off */ }
  STUDIO_LIVE = { on, at: Date.now() }; return on;
}
async function appPage(request, env) {
  const r = await env.ASSETS.fetch(request);
  if (!r.ok || !(r.headers.get('Content-Type') || '').includes('text/html')) return r;
  const text = await r.text(), v = await buildOf(text); BUILD = BUILD || v;
  const h = new Headers(r.headers); h.set('Cache-Control', 'no-cache'); h.delete('Content-Length'); h.delete('ETag');
  return new Response(text.replace('__APP_BUILD__', v), { status: r.status, headers: h });
}
async function showreelList(env) {
  if (!env.REELS) return jres({ error: 'no-store' }, 503);
  const [v, c] = await Promise.all([listAll(env.REELS, 'v/'), listAll(env.REELS, 'c/')]);
  const byName = new Map([...v, ...c].map((o) => [o.key.slice(2), o]));
  let first = {};   // original render times of reels copied from the old releases (R2 dates a copy with the day it was copied)
  try { const o = await env.REELS.get('c/rendered-at.json'); if (o) first = await o.json(); } catch { /* use the R2 dates */ }
  // <name>.mp4 is the full-quality file the app plays and "Save video" downloads (owner, 11 Nov 2026); <name>-play.mp4 (a 720p copy made
  // 6-11 Nov 2026) is only a fallback for a reel without its full file
  const reels = new Set([...byName.keys()].filter((k) => !k.endsWith('-play.mp4')).map((k) => (/^(showreel-[a-z0-9-]{1,60}?)(?:\.mp4|-cover\.jpg)$/.exec(k) || [])[1]).filter(Boolean));
  // each URL carries its object's upload time: a re-render replaces the object, so the URL changes and the immutable cache never serves an old cut
  const url = (o) => (o ? `/reels/${o.key.slice(2)}?v=${o.uploaded.getTime()}` : null);
  const list = [...reels].map((n) => { const mp4 = byName.get(n + '.mp4'), main = mp4 || byName.get(n + '-cover.jpg'), play = mp4 && byName.get(n + '-play.mp4');
    return { name: n, video: url(mp4), play: url(play), cover: url(byName.get(n + '-cover.jpg')), info: byName.has(n + '.json') ? `/reels/${n}.json` : null,
      size: mp4 ? mp4.size : 0, playSize: play ? play.size : 0, uploaded: main.uploaded.toISOString(), at: first[n] || main.uploaded.toISOString() }; })
    .sort((x, y) => String(y.at).localeCompare(String(x.at)));
  // render versions (owner, 4 Dec 2026): every render's number and exact time; the newest plays, older ones are listed as replaced and play
  // from v/ver/<name>-v<N>.mp4 while R2 keeps them (15 days). Only reels whose video is still there are read (a few small files).
  const ver = new Map((await listAll(env.REELS, 'v/ver/').catch(() => [])).map((o) => [o.key.slice(6), o]));
  await Promise.all(list.filter((x) => x.video).map(async (x) => { const vl = await versionsOf(env, x.name); if (!vl) return;
    x.ver = verLabel(vl[0].v, vl[0].at);
    x.versions = vl.map((y, i) => ({ v: y.v, label: verLabel(y.v, y.at), checks: y.checks || 'pending', latest: i === 0, video: i === 0 ? x.video : url(ver.get(`${x.name}-v${y.v}.mp4`)) })); }));
  return jres({ showreels: list });
}
// ---- Stills to check (owner, 6 Dec 2026): stills sheets the builders commit at review/<channel>/<name>.stills.jpg whose reel has no MP4 yet and no CRITIC: READY.
// GET /api/stills (signed in): { stills: [{ name, ch, topic, at, img }] } newest first; GET /api/stills/img/<ch>/<name>: the sheet. Reads the public repo the way the journey does
// (GH_READ_TOKEN when set, never returned), cached 2 minutes; no new secret or service.
const STILLS_REPO = 'imshekharsingh/aquariit-templates', STILLS_DAYS = 10;
async function stillsApi(request, env, p) {
  const m = /^\/api\/stills\/img\/(web|tech|c3)\/(showreel-[a-z0-9-]{1,70})$/.exec(p);
  if (m) {
    const r = await fetch(`https://raw.githubusercontent.com/${STILLS_REPO}/main/review/${m[1]}/${m[2]}.stills.jpg`, { cf: { cacheTtl: 300, cacheEverything: true } });
    return r.ok ? new Response(r.body, { headers: { 'Content-Type': 'image/jpeg', 'Cache-Control': 'private, max-age=300' } }) : new Response('Not found', { status: 404, headers: noStore });
  }
  if (p !== '/api/stills' || request.method !== 'GET') return jres({ error: 'not-found' }, 404);
  const cache = typeof caches !== 'undefined' ? caches.default : null, ck = new Request('https://stills.cache/list');
  if (cache) { try { const hit = await cache.match(ck); if (hit) return jres(await hit.json()); } catch { /* build it */ } }
  const h = { 'User-Agent': 'studio-app', Accept: 'application/vnd.github+json', ...(env.GH_READ_TOKEN ? { Authorization: 'Bearer ' + env.GH_READ_TOKEN } : {}) };
  const api = async (path) => { const r = await fetch('https://api.github.com/repos/' + STILLS_REPO + path, { headers: h }); if (!r.ok) throw new Error('github ' + r.status); return r.json(); };
  let caps = {}; try { caps = await captionsOf(env); } catch { /* topics fall back to the name */ }
  const out = [], today = new Date(Date.now() + 19800000).toISOString().slice(0, 10), soon = new Date(Date.now() + 19800000 + 864e5).toISOString().slice(0, 10);   // today and tomorrow in IST
  try {
    const lists = await Promise.all(['web', 'tech', 'c3'].map((ch) => api('/contents/review/' + ch).then((l) => (Array.isArray(l) ? l : []).filter((f) => /^showreel-[a-z0-9-]+\.stills\.jpg$/.test(f.name)).map((f) => ({ ch, name: f.name.slice(0, -11) })), () => [])));
    await Promise.all(lists.flat().map(async (x) => {
      try {
        const e = caps[x.name];   // only a live reel: captions.json entry posting today or tomorrow (IST), not held or superseded (6 Dec 2026: an abandoned sheet showed on the phone)
        if (!e || e.hold || e.superseded || !/^\d{4}-\d{2}-\d{2}$/.test(e.postOn || '') || e.postOn < today || e.postOn > soon) return;
        if (env.REELS && await env.REELS.head('v/' + x.name + '.mp4')) return;   // already rendered
        const r = await fetch(`https://raw.githubusercontent.com/${STILLS_REPO}/main/review/${x.ch}/${x.name}.md`, { cf: { cacheTtl: 120, cacheEverything: true } });
        if (r.ok && /^[ \t>*_-]*CRITIC:\s*READY\b/m.test(await r.text())) return;   // 6 Dec 2026: only a verdict line counts; a title saying "hidden until CRITIC: READY" hid the tech sheet
        const c = await api('/commits?per_page=1&path=' + encodeURIComponent(`review/${x.ch}/${x.name}.stills.jpg`)), at = Array.isArray(c) && c[0] ? c[0].commit.committer.date : '';
        if (!at || Date.now() - Date.parse(at) > STILLS_DAYS * 864e5) return;
        const cap = e.caption ? String(e.caption).split('\n')[0].replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\uFE0F]/gu, '').trim() : '';
        out.push({ name: x.name, ch: x.ch, topic: cap || x.name.replace(/^showreel-(?:c3-|tech-)?(?:\d+-)?/, '').replace(/-/g, ' '), at, img: `/api/stills/img/${x.ch}/${x.name}` });
      } catch { /* skip this sheet */ }
    }));
  } catch { /* an empty list hides the section */ }
  out.sort((a, b) => (a.at < b.at ? 1 : -1));
  const body = { stills: out };
  if (cache) { try { await cache.put(ck, new Response(JSON.stringify(body), { headers: { 'Content-Type': 'application/json', 'Cache-Control': 'max-age=120' } })); } catch { /* no cache */ } }
  return jres(body);
}
// ---- Draft video in the app (owner chat, 11 Dec 2026): the Draft workflow's full-size 1080x1920 MP4 (real voice and sound) goes to the private R2 bucket under
// drafts/<reel>-d<n>.mp4 and shows on the reel's page with Good / Not yet; each tap is a Feedback item "DRAFT <name> #<n>: Good" or "... Not yet: <note>".
// POST /api/drafts/upload?reel=<name> (STAGE_KEY, body = the MP4, at most 90 MB (full size 1080x1920 since 11 Dec 2026; Worker request limit 100 MB)) numbers it (the next free n); no push yet: POST /api/drafts/grade sends the "draft" push only when the status is waiting (gut 8/10 or better);
// GET /api/drafts?reel=<name> (signed in) lists that reel's drafts newest first; GET /api/drafts (no reel) lists the newest draft of each reel from the last 5 days.
const DRAFT_MAX = 90 * 1048576, DRAFT_KEY = /^drafts\/(showreel-[a-z0-9-]{1,60})-d(\d{1,3})\.mp4$/, DRAFT_REEL = /^showreel-[a-z0-9-]{1,60}$/;
const CHECK_KINDS = ['fixed', 'yesno', 'choice', 'text'];
const draftRow = (o) => { const m = DRAFT_KEY.exec(o.key); return m ? { reel: m[1], n: +m[2], video: `/reels/${o.key}?v=${o.uploaded.getTime()}`, at: o.uploaded.toISOString(), mb: Math.round(o.size / 104857.6) / 10 } : null; };
async function draftsApi(request, env, p, url) {
  if (!env.REELS) return jres({ error: 'no-store' }, 503);
  const reel = (url.searchParams.get('reel') || '').trim();
  if (request.method === 'GET' && p === '/api/drafts') {
    if (reel && !DRAFT_REEL.test(reel)) return jres({ error: 'bad-request' }, 400);
    const all = (await listAll(env.REELS, 'drafts/' + (reel ? reel + '-d' : ''))).map(draftRow).filter(Boolean);
    if (reel) { const mine = all.filter((d) => d.reel === reel).sort((a, b) => b.n - a.n);
      await Promise.all(mine.map(async (d) => { try { const o = await env.REELS.get(`drafts/${reel}-d${d.n}.grade.json`); if (o) d.grade = await o.json(); } catch { /* no grade */ }
        try { const o = await env.REELS.get(`drafts/${reel}-d${d.n}.meta.json`); if (o) { const mt = await o.json(); if (mt && mt.made) d.made = mt.made; if (mt && mt.run) d.run = mt.run; } } catch { /* an older draft: no meta */ }
        try { const o = await env.REELS.get(`drafts/${reel}-d${d.n}.checks.json`); if (o) { const c = await o.json(); if (c && Array.isArray(c.items) && c.items.length) d.checks = c.items; } } catch { /* no checklist */ } }));   // the owner chat's checklist for this draft (11 Dec 2026)
      return jres({ drafts: mine }); }
    const newest = new Map(); for (const d of all) if (Date.now() - Date.parse(d.at) < 5 * 864e5 && (!newest.has(d.reel) || newest.get(d.reel).n < d.n)) newest.set(d.reel, d);
    const list = [...newest.values()].sort((a, b) => (a.at < b.at ? 1 : -1));
    await Promise.all(list.map(async (d) => { try { const o = await env.REELS.get(`drafts/${d.reel}-d${d.n}.grade.json`); if (o) d.grade = await o.json(); } catch { /* no grade */ }
      try { const o = await env.REELS.get(`drafts/${d.reel}-d${d.n}.meta.json`); if (o) { const mt = await o.json(); if (mt && mt.made) d.made = mt.made; } } catch { /* no meta */ } }));   // the owner chat's grade, for the channel blocks on Today
    return jres({ drafts: list });
  }
  if (request.method === 'POST' && p === '/api/drafts/upload') {   // STAGE_KEY only (checked by the caller)
    if (!DRAFT_REEL.test(reel)) return jres({ error: 'bad-request', need: 'reel' }, 400);
    const buf = new Uint8Array(await request.arrayBuffer());
    if (buf.length < 1024 || buf.length > DRAFT_MAX || String.fromCharCode(...buf.slice(4, 8)) !== 'ftyp') return jres({ error: 'bad-request', need: 'an MP4 under 90 MB' }, 400);
    const have = (await listAll(env.REELS, `drafts/${reel}-d`)).map(draftRow).filter((d) => d && d.reel === reel);
    // 18 Dec 2026 (client: "when it's draft 3 it must say draft 3, not draft 1; give me the time it was generated"): the builder sends ITS draft
    // number (?n=) and when the draft was made (?made=, the Draft run's start) and run id (?run=); without ?n= the next free number as before
    const want = /^\d{1,3}$/.test(url.searchParams.get('n') || '') ? +url.searchParams.get('n') : 0;
    if (want && have.some((d) => d.n === want)) return jres({ error: 'taken', need: `draft #${want} of ${reel} is already in the app` }, 409);
    const n = want || Math.max(0, ...have.map((d) => d.n)) + 1, made = url.searchParams.get('made') || '', run = url.searchParams.get('run') || '';
    await env.REELS.put(`drafts/${reel}-d${n}.mp4`, buf, { httpMetadata: { contentType: 'video/mp4' } });
    await env.REELS.put(`drafts/${reel}-d${n}.meta.json`, JSON.stringify({ made: !isNaN(Date.parse(made)) ? new Date(made).toISOString() : null, run: /^\d{1,15}$/.test(run) ? run : null }), { httpMetadata: { contentType: 'application/json' } });
    const push = { skipped: 'waits-for-grade' };   // the push goes out with the grade, and only for "Waiting for you" (12 Dec 2026)
    return jres({ ok: true, reel, n, mb: Math.round(buf.length / 104857.6) / 10, push });
  }
  if (request.method === 'POST' && p === '/api/drafts/checks') {   // STAGE_KEY only: the per-draft CHECKLIST shown under the video (11 Dec 2026; design/draft-check.md). Items {id, kind: fixed|yesno|choice|text, text, options?}; at most 20, text 300
    let b = null; try { b = await request.json(); } catch { /* below */ }
    const n = b && Number(b.n), r = b && typeof b.reel === 'string' ? b.reel.trim() : '';
    if (!DRAFT_REEL.test(r) || !Number.isInteger(n) || n < 1 || !Array.isArray(b.items) || b.items.length > 20) return jres({ error: 'bad-request', need: 'reel, n, items (at most 20)' }, 400);
    const items = [], ids = new Set();
    for (const x of b.items) {
      const id = x && typeof x.id === 'string' ? x.id.trim() : '', text = x && typeof x.text === 'string' ? x.text.trim() : '';
      if (!/^[a-z0-9][a-z0-9-]{0,39}$/i.test(id) || ids.has(id) || !CHECK_KINDS.includes(x.kind) || !text || text.length > 300) return jres({ error: 'bad-request', need: 'items with a unique id (letters, digits, -), kind fixed|yesno|choice|text and text up to 300 characters', at: id || null }, 400);
      ids.add(id); const it = { id, kind: x.kind, text };
      if (x.kind === 'choice') { const o = (Array.isArray(x.options) ? x.options : []).map((v) => (typeof v === 'string' ? v.trim() : '')); if (o.length < 2 || o.length > 6 || o.some((v) => !v || v.length > 60)) return jres({ error: 'bad-request', need: 'a choice has 2 to 6 options of up to 60 characters', at: id }, 400); it.options = o; }
      items.push(it);
    }
    if (!(await env.REELS.head(`drafts/${r}-d${n}.mp4`))) return jres({ error: 'no-such-draft' }, 404);
    await env.REELS.put(`drafts/${r}-d${n}.checks.json`, JSON.stringify({ items, at: new Date().toISOString() }), { httpMetadata: { contentType: 'application/json' } });
    return jres({ ok: true, reel: r, n, items: items.length });
  }
  if (request.method === 'POST' && p === '/api/drafts/grade') {   // STAGE_KEY only: the owner chat's grade of draft <n>, shown under the video (11 Dec 2026)
    let b = null; try { b = await request.json(); } catch { /* below */ }
    const n = b && Number(b.n), r = b && typeof b.reel === 'string' ? b.reel.trim() : '', score = b && nStr(b.score, 20), verdict = b && nStr(b.verdict, 300);
    if (!DRAFT_REEL.test(r) || !Number.isInteger(n) || n < 1 || !score || !verdict) return jres({ error: 'bad-request', need: 'reel, n, score, verdict' }, 400);
    if (!(await env.REELS.head(`drafts/${r}-d${n}.mp4`))) return jres({ error: 'no-such-draft' }, 404);
    const list = (v, k, m) => (Array.isArray(v) ? v : []).map((x) => nStr(String(x), k)).filter(Boolean).slice(0, m);
    const gut = b.gut == null || b.gut === '' ? null : nStr(String(b.gut), 6);   // the owner chat's gut mark "8/10": 8 or better = Waiting for you, below = Sent back (12 Dec 2026)
    if (gut !== null && !/^(10|\d)\/10$/.test(gut)) return jres({ error: 'bad-request', need: 'gut as n/10' }, 400);
    const status = b.status === 'waiting' || b.status === 'sent-back' ? b.status : (gut !== null && parseInt(gut, 10) < 8 ? 'sent-back' : 'waiting');
    const grade = { score, verdict, weak: list(b.weak, 240, 3), sections: list(b.sections, 60, 12), gut, status, at: new Date().toISOString() };
    await env.REELS.put(`drafts/${r}-d${n}.grade.json`, JSON.stringify(grade), { httpMetadata: { contentType: 'application/json' } });
    let push = { skipped: 'sent-back' };
    if (status === 'waiting') {   // the client's one push per draft, only now that the owner chat says it is worth their 10 seconds
      try {
        const db = await notifyDb(env), caps = await captionsOf(env).catch(() => ({})), title = await reelTitle(env, r, caps[r] || {});
        push = db ? await sendType(env, db, 'draft', `draft:${r}:${n}`, { title: `${pushWho(r, caps[r])}: draft #${n} waiting`, body: '', url: '/#reel=' + r, tag: 'draft-' + r }) : { skipped: 'no-db' };
      } catch { push = { skipped: 'error' }; }
    }
    return jres({ ok: true, reel: r, n, status, push });
  }
  return jres({ error: 'not-found' }, 404);
}
// ---- Look board and 5 s clip in the app (client, 16 Dec 2026; design/storyboard-first.md rule 6): before any draft, every channel. The builder puts ONE board
// in the app: the same 3 moments in 2 to 4 look directions (A/B/C), one line each, one of them the last approved look (safe), and the studio's pick. The client
// taps one (or "None of these" with a note); then a 5 s silent opening clip in the picked look gets Good / Not yet; then the draft. Nothing here changes drafts.
// POST /api/looks/board (STAGE_KEY) JSON {reel, ch?, moments?, pick, options: [{id: A-D, line, safe?, img: base64 JPEG/PNG}]} -> board n (the next free), images
//   looks/<reel>-b<n>-<a-d>.<jpg|png> and looks/<reel>-b<n>.json (written last), then the "look" push.
// POST /api/looks/clip?reel=<name>&n=<board> (STAGE_KEY, body = the MP4, at most 40 MB) -> looks/<reel>-b<n>-c<m>.mp4 and the "look" push.
// GET /api/looks?reel=<name> (signed in or STAGE_KEY): that reel's boards newest first, each with its clips (newest first) and the client's answers;
// GET /api/looks: the newest board of each reel from the last 7 days. The answers are the client's Feedback items, read here so a builder needs no other call:
//   "LOOK <reel> #<n>: <A-D>" (+ " — <note>") or "LOOK <reel> #<n>: None: <note>";  "CLIP <reel> #<n>.<m>: Good" or "CLIP <reel> #<n>.<m>: Not yet: <note>". Newest counts.
const LOOK_IDS = ['A', 'B', 'C', 'D'], LOOK_IMG_MAX = 6 * 1048576, LOOK_CLIP_MAX = 40 * 1048576;
const LOOK_JSON = /^looks\/(showreel-[a-z0-9-]{1,60})-b(\d{1,3})\.json$/, LOOK_CLIP = /^looks\/(showreel-[a-z0-9-]{1,60})-b(\d{1,3})-c(\d{1,3})\.mp4$/, LOOK_IMG = /^looks\/(showreel-[a-z0-9-]{1,60})-b(\d{1,3})-([a-d])\.(jpg|png|mp4)$/, LOOK_VID_MAX = 15 * 1048576;   // .mp4 = that look's silent sample video (rule 6, 16 Dec 22:48 IST)
const LOOK_RX = /^LOOK (showreel-[a-z0-9-]{1,60}) #(\d{1,3}): ([A-D](?:\+[A-D])?|None)(?:(?: — |: )([\s\S]*))?$/, CLIP_RX = /^CLIP (showreel-[a-z0-9-]{1,60}) #(\d{1,3})\.(\d{1,3}): (Good|Not yet)(?:: ([\s\S]*))?$/;
// the client's answers, oldest first so the newest wins: { reel: { boards: { n: {v, note, at} }, clips: { 'n.m': {v, note, at} } } }
export function lookReacts(rows) {
  const out = {}, put = (r) => (out[r] = out[r] || { boards: {}, clips: {} });
  for (const f of (rows || []).slice().sort((a, b) => (String(a.created || '') < String(b.created || '') ? -1 : 1))) {
    const t = String(f.body || f.text || '').split('\n')[0].trim();
    let m = LOOK_RX.exec(t); if (m) { put(m[1]).boards[+m[2]] = { v: m[3], note: (m[4] || '').trim() || null, at: f.created || '' }; continue; }
    m = CLIP_RX.exec(t); if (m) put(m[1]).clips[+m[2] + '.' + +m[3]] = { v: m[4] === 'Good' ? 'good' : 'notyet', note: (m[5] || '').trim() || null, at: f.created || '' };
  }
  return out;
}
async function lookFeedback(env, reel) {
  try { const db = await fbDb(env); if (!db) return {};
    const q = reel ? db.prepare("SELECT body, created FROM owner_feedback WHERE body LIKE ?1 OR body LIKE ?2").bind(`LOOK ${reel} #%`, `CLIP ${reel} #%`)
      : db.prepare("SELECT body, created FROM owner_feedback WHERE (body LIKE 'LOOK showreel-%' OR body LIKE 'CLIP showreel-%') AND created >= ?1").bind(new Date(Date.now() - 8 * 864e5).toISOString());
    return lookReacts((await q.all()).results || []);
  } catch { return {}; }
}
function lookBoards(objs, metas, reacts) {   // objs: R2 list rows under looks/; metas: { 'reel#n': board json }
  const boards = new Map(), files = new Map();
  for (const o of objs) { let m = LOOK_IMG.exec(o.key); if (m) { files.set(`${m[1]}#${+m[2]}#${m[3]}${m[4] === 'mp4' ? '#v' : ''}`, `/reels/${o.key}?v=${o.uploaded.getTime()}`); continue; }
    m = LOOK_CLIP.exec(o.key); if (m) { const k = `${m[1]}#${+m[2]}`; (files.get(k + '#clips') || files.set(k + '#clips', []).get(k + '#clips')).push({ m: +m[3], video: `/reels/${o.key}?v=${o.uploaded.getTime()}`, at: o.uploaded.toISOString() }); continue; }
    m = LOOK_JSON.exec(o.key); if (m && metas[`${m[1]}#${+m[2]}`]) boards.set(`${m[1]}#${+m[2]}`, { reel: m[1], n: +m[2], at: o.uploaded.toISOString() }); }
  return [...boards.values()].map((b) => { const j = metas[`${b.reel}#${b.n}`] || {}, rx = reacts[b.reel] || { boards: {}, clips: {} };
    const clips = (files.get(`${b.reel}#${b.n}#clips`) || []).sort((x, y) => y.m - x.m).map((c) => ({ ...c, react: rx.clips[b.n + '.' + c.m] || null }));
    return { ...b, ch: j.ch || null, moments: j.moments || [], pick: j.pick || null, options: (j.options || []).map((o) => ({ id: o.id, line: o.line, safe: !!o.safe, palette: o.palette || [], why: o.why || '', from: o.from || '', ...(o.var ? { var: o.var, varLine: o.varLine || o.var } : {}), img: files.get(`${b.reel}#${b.n}#${o.id.toLowerCase()}`) || null, video: files.get(`${b.reel}#${b.n}#${o.id.toLowerCase()}#v`) || null })),
      react: rx.boards[b.n] || null, clips }; });
}
async function looksApi(request, env, p, url) {
  if (!env.REELS) return jres({ error: 'no-store' }, 503);
  const reel = (url.searchParams.get('reel') || '').trim();
  if (request.method === 'GET' && p === '/api/looks') {
    if (reel && !DRAFT_REEL.test(reel)) return jres({ error: 'bad-request' }, 400);
    const objs = await listAll(env.REELS, 'looks/' + (reel ? reel + '-b' : '')), metas = {};
    let heads = objs.map((o) => [o, LOOK_JSON.exec(o.key)]).filter(([, m]) => m && (!reel || m[1] === reel));
    if (!reel) { const newest = new Map(); for (const [o, m] of heads) if (Date.now() - o.uploaded.getTime() < 7 * 864e5 && (!newest.has(m[1]) || +newest.get(m[1])[1][2] < +m[2])) newest.set(m[1], [o, m]); heads = [...newest.values()]; }
    await Promise.all(heads.map(async ([o, m]) => { try { const x = await env.REELS.get(o.key); if (x) metas[`${m[1]}#${+m[2]}`] = await x.json(); } catch { /* a broken board is left out */ } }));
    const keep = new Set(heads.map(([, m]) => `${m[1]}#${+m[2]}`));
    const list = lookBoards(objs, metas, await lookFeedback(env, reel)).filter((b) => keep.has(`${b.reel}#${b.n}`)).sort((a, b) => (reel ? b.n - a.n : a.at < b.at ? 1 : -1));
    if (reel) {   // 17 Dec 2026: a waiting build reads the client's newest draft answer here too (one status call covers samples, clip and draft)
      let draft = null;
      try { const ds = (await listAll(env.REELS, `drafts/${reel}-d`)).map(draftRow).filter((d) => d && d.reel === reel).sort((a, b) => b.n - a.n)[0];
        if (ds) { draft = { n: ds.n, at: ds.at, react: null }; const db = await fbDb(env);
          if (db) { const rows = ((await db.prepare('SELECT body, created FROM owner_feedback WHERE body LIKE ?1 ORDER BY created').bind(`DRAFT ${reel} #${ds.n}:%`).all()).results || []);
            const last = rows[rows.length - 1]; if (last) { const m = /^DRAFT \S+ #\d+: (Good|Not yet)(?:: ([^\n]*))?/.exec(last.body); if (m) draft.react = { v: m[1] === 'Good' ? 'good' : 'notyet', note: (m[2] || '').trim() || null, at: last.created }; } } }
      } catch { /* no draft info */ }
      return jres({ boards: list, draft });
    }
    return jres({ boards: list });
  }
  if (request.method === 'POST' && p === '/api/looks/board') {   // STAGE_KEY only (checked by the caller)
    let b = null; try { b = await request.json(); } catch { /* below */ }
    const r = b && typeof b.reel === 'string' ? b.reel.trim() : '', opts = b && Array.isArray(b.options) ? b.options : [];
    if (!DRAFT_REEL.test(r) || opts.length < 2 || opts.length > 4) return jres({ error: 'bad-request', need: 'reel and 2 to 4 options' }, 400);
    const ids = new Set(), clean = [];
    for (const o of opts) {
      const id = o && typeof o.id === 'string' ? o.id.trim().toUpperCase() : '', line = o && nStr(o.line, 200);
      if (!LOOK_IDS.includes(id) || ids.has(id) || !line || !line.trim() || (typeof o.img !== 'string' && typeof o.video !== 'string')) return jres({ error: 'bad-request', need: 'options with a unique id A-D, a line (up to 200 characters) and img (base64 JPEG or PNG) and/or video (base64 MP4)', at: id || null }, 400);
      let vid = null;
      if (typeof o.video === 'string') { try { const v64 = o.video.replace(/^data:video\/mp4;base64,/, ''); if (v64.length > LOOK_VID_MAX * 1.37) throw 0; vid = Uint8Array.from(atob(v64), (c) => c.charCodeAt(0)); } catch { vid = null; }
        if (!vid || vid.length < 1024 || vid.length > LOOK_VID_MAX || String.fromCharCode(...vid.slice(4, 8)) !== 'ftyp') return jres({ error: 'bad-request', need: 'video must be an MP4 of at most 15 MB, as base64', at: id }, 400); }
      // the palette card (client 19 Dec 2026: "this approach works for me to pick colours"): role swatches, the reason in plain words, what it comes from
      const card = { palette: (Array.isArray(o.palette) ? o.palette : []).filter((c) => c && /^#[0-9a-f]{6}$/i.test(c.hex || '')).slice(0, 6).map((c) => ({ role: nStr(c.role, 24) || '', hex: c.hex.toLowerCase() })), why: nStr(o.why, 400) || '', from: nStr(o.from, 160) || '', ...(typeof o.var === 'string' && /^[a-z0-9-]{1,16}$/.test(o.var) ? { var: o.var, varLine: nStr(o.varLine, 120) || o.var } : {}) };   // variation (client 19 Dec 2026: colour from one option, variation from another)
      if (typeof o.img !== 'string') { ids.add(id); clean.push({ id, line: line.trim(), safe: o.safe === true, bin: null, ext: null, vid, ...card }); continue; }
      let bin; try { const s64 = o.img.replace(/^data:image\/[a-z]+;base64,/, ''); if (s64.length > LOOK_IMG_MAX * 1.37) throw 0; bin = Uint8Array.from(atob(s64), (c) => c.charCodeAt(0)); } catch { return jres({ error: 'bad-request', need: 'img as base64, at most 6 MB', at: id }, 400); }
      const png = bin[0] === 0x89 && bin[1] === 0x50, jpg = bin[0] === 0xff && bin[1] === 0xd8;
      if (!(png || jpg) || bin.length > LOOK_IMG_MAX) return jres({ error: 'bad-request', need: 'img must be a JPEG or PNG of at most 6 MB', at: id }, 400);
      ids.add(id); clean.push({ id, line: line.trim(), safe: o.safe === true, bin, ext: png ? 'png' : 'jpg', vid, ...card });
    }
    if (clean.filter((o) => o.safe).length !== 1) return jres({ error: 'bad-request', need: 'exactly one option marked safe: the last approved look (design/storyboard-first.md rule 6)' }, 400);
    const pick = typeof b.pick === 'string' ? b.pick.trim().toUpperCase() : '';
    if (!ids.has(pick)) return jres({ error: 'bad-request', need: "pick: the studio's pick, one of the option ids" }, 400);
    const ch = ['web', 'tech', 'c3'].includes(b.ch) ? b.ch : null, moments = (Array.isArray(b.moments) ? b.moments : []).map((x) => nStr(String(x), 60)).filter(Boolean).slice(0, 4);
    const have = (await listAll(env.REELS, `looks/${r}-b`)).map((o) => LOOK_JSON.exec(o.key)).filter((m) => m && m[1] === r), n = Math.max(0, ...have.map((m) => +m[2])) + 1;
    for (const o of clean) { if (o.bin) await env.REELS.put(`looks/${r}-b${n}-${o.id.toLowerCase()}.${o.ext}`, o.bin, { httpMetadata: { contentType: o.ext === 'png' ? 'image/png' : 'image/jpeg' } });
      if (o.vid) await env.REELS.put(`looks/${r}-b${n}-${o.id.toLowerCase()}.mp4`, o.vid, { httpMetadata: { contentType: 'video/mp4' } }); }
    await env.REELS.put(`looks/${r}-b${n}.json`, JSON.stringify({ reel: r, n, ch, moments, pick, options: clean.map((o) => ({ id: o.id, line: o.line, safe: o.safe, palette: o.palette, why: o.why, from: o.from, ...(o.var ? { var: o.var, varLine: o.varLine } : {}) })), at: new Date().toISOString() }), { httpMetadata: { contentType: 'application/json' } });
    let push;
    try { const db = await notifyDb(env), caps = await captionsOf(env).catch(() => ({})), title = await reelTitle(env, r, caps[r] || {});
      push = db ? await sendType(env, db, 'look', `look:${r}:${n}`, { title: `${pushWho(r, caps[r])}: looks to pick`, body: '', url: '/#reel=' + r, tag: 'look-' + r }) : { skipped: 'no-db' };
    } catch { push = { skipped: 'error' }; }
    return jres({ ok: true, reel: r, n, options: clean.length, push });
  }
  if (request.method === 'POST' && p === '/api/looks/pick') {   // STAGE_KEY only: the client's pick said in chat, recorded so the board stops asking (16 Dec 2026). Same Feedback text the app sends.
    let b = null; try { b = await request.json(); } catch { /* below */ }
    const r = b && typeof b.reel === 'string' ? b.reel.trim() : '', n = b && Number(b.n), v = b && typeof b.v === 'string' ? b.v.trim() : '', note = b && nStr(b.note, 300);
    if (!DRAFT_REEL.test(r) || !Number.isInteger(n) || n < 1 || !/^([A-D](\+[A-D])?|None)$/.test(v)) return jres({ error: 'bad-request', need: 'reel, n, v (A-D, C+A = colour from C with the variation of A, or None)' }, 400);
    if (!(await env.REELS.head(`looks/${r}-b${n}.json`))) return jres({ error: 'no-such-board' }, 404);
    const db = await fbDb(env); if (!db) return jres({ error: 'db-unavailable' }, 503);
    const said = ((note || '').trim() ? note.trim() + ' ' : '') + '(said in chat)', text = `LOOK ${r} #${n}: ${v === 'None' ? 'None: ' + said : v + ' \u2014 ' + said}`;
    await db.prepare('INSERT INTO owner_feedback (created, channel, body, priority) VALUES (?1, ?2, ?3, NULL)').bind(new Date().toISOString(), null, text).run();
    return jres({ ok: true, reel: r, n, v });
  }
  if (request.method === 'POST' && p === '/api/looks/clip-answer') {   // STAGE_KEY only: the client's Good / Not yet on a 5 s clip said in chat (17 Dec 2026). Same Feedback text the app sends.
    let b = null; try { b = await request.json(); } catch { /* below */ }
    const r = b && typeof b.reel === 'string' ? b.reel.trim() : '', n = b && Number(b.n), m = b && Number(b.m), v = b && b.v, note = b && nStr(b.note, 300);
    if (!DRAFT_REEL.test(r) || !Number.isInteger(n) || n < 1 || !Number.isInteger(m) || m < 1 || (v !== 'good' && v !== 'notyet')) return jres({ error: 'bad-request', need: 'reel, n, m, v (good or notyet)' }, 400);
    if (!(await env.REELS.head(`looks/${r}-b${n}-c${m}.mp4`))) return jres({ error: 'no-such-clip' }, 404);
    const db = await fbDb(env); if (!db) return jres({ error: 'db-unavailable' }, 503);
    const said = ((note || '').trim() ? note.trim() + ' ' : '') + '(said in chat)';
    await db.prepare('INSERT INTO owner_feedback (created, channel, body, priority) VALUES (?1, ?2, ?3, NULL)').bind(new Date().toISOString(), null, `CLIP ${r} #${n}.${m}: ${v === 'good' ? 'Good' : 'Not yet: ' + said}`).run();
    return jres({ ok: true, reel: r, n, m, v });
  }
  if (request.method === 'POST' && p === '/api/looks/clip') {   // STAGE_KEY only (checked by the caller)
    const n = Number(url.searchParams.get('n'));
    if (!DRAFT_REEL.test(reel) || !Number.isInteger(n) || n < 1) return jres({ error: 'bad-request', need: 'reel and n (the board)' }, 400);
    if (!(await env.REELS.head(`looks/${reel}-b${n}.json`))) return jres({ error: 'no-such-board' }, 404);
    const buf = new Uint8Array(await request.arrayBuffer());
    if (buf.length < 1024 || buf.length > LOOK_CLIP_MAX || String.fromCharCode(...buf.slice(4, 8)) !== 'ftyp') return jres({ error: 'bad-request', need: 'an MP4 under 40 MB' }, 400);
    const have = (await listAll(env.REELS, `looks/${reel}-b${n}-c`)).map((o) => LOOK_CLIP.exec(o.key)).filter((m) => m && m[1] === reel && +m[2] === n), m = Math.max(0, ...have.map((x) => +x[3])) + 1;
    await env.REELS.put(`looks/${reel}-b${n}-c${m}.mp4`, buf, { httpMetadata: { contentType: 'video/mp4' } });
    let push;
    try { const db = await notifyDb(env), caps = await captionsOf(env).catch(() => ({})), title = await reelTitle(env, reel, caps[reel] || {});
      push = db ? await sendType(env, db, 'look', `clip:${reel}:${n}:${m}`, { title: `${pushWho(reel, caps[reel])}: 5 s clip waiting`, body: '', url: '/#reel=' + reel, tag: 'look-' + reel }) : { skipped: 'no-db' };
    } catch { push = { skipped: 'error' }; }
    return jres({ ok: true, reel, n, m, mb: Math.round(buf.length / 104857.6) / 10, push });
  }
  return jres({ error: 'not-found' }, 404);
}
async function reelFile(request, env, name) {
  if (!env.REELS) return null;
  const key = reelKey(name), head = request.method === 'HEAD', range = request.headers.get('Range');
  let obj;
  try { obj = head ? await env.REELS.head(key) : await env.REELS.get(key, range ? { range: request.headers } : {}); }
  catch { return new Response('Range not satisfiable', { status: 416, headers: { 'Content-Range': 'bytes */*' } }); }
  if (!obj) return null;
  const h = new Headers({ 'Content-Type': TYPES[name.split('.').pop()] || 'application/octet-stream', 'Accept-Ranges': 'bytes', ETag: obj.httpEtag,
    'Last-Modified': obj.uploaded.toUTCString(), 'Cache-Control': name.endsWith('.json') ? 'private, no-cache' : 'private, max-age=3600, immutable' });   // media names are versioned (?v=upload time)
  const r = obj.range, start = /^bytes=(\d+)-/.exec(range || '');
  if (!head && start && +start[1] >= obj.size) return new Response('Range not satisfiable', { status: 416, headers: { 'Content-Range': `bytes */${obj.size}` } });
  if (!head && range && r) {
    const suffix = typeof r.suffix === 'number', offset = suffix ? obj.size - r.suffix : (r.offset || 0), length = suffix ? r.suffix : (r.length ?? obj.size - offset);
    h.set('Content-Range', `bytes ${offset}-${offset + length - 1}/${obj.size}`); h.set('Content-Length', String(length));
    return new Response(obj.body, { status: 206, headers: h });
  }
  h.set('Content-Length', String(obj.size));
  return new Response(head ? null : obj.body, { status: 200, headers: h });
}

// ---- One-tap "Post now" (owner, 24 Nov 2026): the owner taps Post now on a Ready-to-post reel; nothing ever posts by itself. POST /api/post {reel}
// dispatches the workflow ig-publish.yml through the GitHub API (secret GH_DISPATCH_TOKEN, a fine-grained token with Actions write on this repo
// only; unset = the button says it is not switched on). The Instagram tokens never leave GitHub: the workflow signs in to this site like the
// collector does, asks POST /api/post/sign for 1-hour signed links to the reel's MP4 and cover (/pub/<exp>/<sig>/<file>, one file each, GET/HEAD
// only; Instagram fetches them), publishes through graph.instagram.com and reports each stage with POST /api/post/status. One row per reel in D1
// ig_publish is the lock: a reel that is Posted is refused, a running one is not started twice (a run silent for 30 minutes counts as dead).
// When the workflow reports "posted" the reel is also marked Posted (reel_uploaded), the same as "I posted it".
const POST_REPO = 'imshekharsingh/aquariit-templates', POST_STALE_MS = 30 * 60e3, SIGN_TTL_S = 3600;
const POST_STATES = ['uploading', 'processing', 'publishing', 'posted', 'failed'], POST_LINE = { queued: 'Starting', uploading: 'Uploading', processing: 'Processing', publishing: 'Publishing', posted: 'Posted', failed: 'Failed' };
const POST_REEL = /^showreel-[a-z0-9-]{1,60}$/;
let postReady = false;
async function postDbOf(env) {
  if (!env.DB) return null;
  if (!postReady) { await env.DB.exec('CREATE TABLE IF NOT EXISTS ig_publish (reel TEXT PRIMARY KEY, ch TEXT NOT NULL, state TEXT NOT NULL, line TEXT, error TEXT, media_id TEXT, permalink TEXT, at TEXT NOT NULL, started TEXT NOT NULL)'); postReady = true; }
  return env.DB;
}
async function signKey(env) {
  const a = accounts(env)[0];
  if (!a) return null;
  return crypto.subtle.importKey('raw', await crypto.subtle.digest('SHA-256', enc.encode(`${a.u}\n${a.p}\naquarii-post-sign-v1`)), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
}
const signFile = async (env, exp, file) => b64u(await crypto.subtle.sign('HMAC', await signKey(env), enc.encode(`${exp}.${file}`)));
// GET/HEAD /pub/<exp>/<sig>/<file>: a signed link to one reel file (mp4 or jpg), valid until exp (at most 2 h ahead)
async function pubFile(request, env, p) {
  const m = /^\/pub\/(\d{9,12})\/([\w-]{20,64})\/(showreel-[a-z0-9-]{1,60}\.(?:mp4|jpg))$/.exec(p), none = () => new Response('Not found', { status: 404, headers: noStore });
  if (!m || (request.method !== 'GET' && request.method !== 'HEAD') || !(await signKey(env))) return none();
  const exp = +m[1], now = Date.now() / 1000;
  if (exp < now || exp > now + 2 * SIGN_TTL_S || !(await safeEqual(m[2], await signFile(env, exp, m[3])))) return none();
  try { return (await reelFile(request, env, m[3])) || none(); } catch { return none(); }
}
const postRow = (r) => r && ({ reel: r.reel, ch: r.ch, state: r.state, line: r.line || POST_LINE[r.state] || r.state, error: r.error || null, permalink: r.permalink || null, at: r.at, started: r.started });
async function postApi(request, env, p) {
  let db;
  try { db = await postDbOf(env); } catch { return jres({ error: 'db-unavailable' }, 503); }
  if (!db) return jres({ error: 'no-db', message: 'Post now needs the app database, which is not connected.' }, 501);
  if (request.method === 'GET') {
    const m = /^\/api\/post\/(showreel-[a-z0-9-]{1,60})$/.exec(p);
    if (m) { const r = await db.prepare('SELECT * FROM ig_publish WHERE reel = ?1').bind(m[1]).first(); return jres({ row: postRow(r) }); }
    if (p === '/api/post') {
      const { results } = await db.prepare('SELECT * FROM ig_publish WHERE at > ?1 OR state NOT IN (\'posted\', \'failed\')').bind(new Date(Date.now() - 3 * 864e5).toISOString()).all();
      return jres({ rows: Object.fromEntries((results || []).map((r) => [r.reel, postRow(r)])) });
    }
    return jres({ error: 'not-found' }, 404);
  }
  if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403);
  let b = null; try { b = await request.json(); } catch { /* handled below */ }
  const reel = b && typeof b.reel === 'string' ? b.reel.trim() : '';
  if (!POST_REEL.test(reel)) return jres({ error: 'bad-request' }, 400);
  const now = new Date().toISOString();

  if (p === '/api/post') {   // start: every refusal is a plain sentence the app shows as it is
    const no = (error, message, status = 409) => jres({ error, message }, status);
    const token = typeof env.GH_DISPATCH_TOKEN === 'string' ? env.GH_DISPATCH_TOKEN.trim() : '';
    if (!token) return no('not-switched-on', 'Post now is not switched on yet. It needs a GitHub key and Instagram access added first.', 503);
    let caps = {}; try { caps = await captionsOf(env); } catch { /* handled below */ }
    const m = caps[reel];
    if (!m || m.sample) return no('not-found', 'This reel is not on the posting list.', 404);
    let ovr = false;   // 3 Dec 2026: a held reel posts only with the owner's override line in its review file
    if (await db.prepare('SELECT id FROM reel_uploaded WHERE id = ?1').bind(reel).first()) return no('posted', 'This reel is already marked as posted.');
    if (!env.REELS || !(await env.REELS.head('v/' + reel + '.mp4'))) return no('no-video', 'The video file is not available any more (it is removed 15 days after it is made).');
    try { const j = await (await journeyFast(env, null)).json(), r = ((j && j.reels) || []).find((x) => x.name === reel);   // the second look must have said READY (when the journey can be read)
      ovr = !!(r && r.override);
      if (j && j.stale) return no('status-old', 'The reel status is out of date, so it cannot be checked. Try again in a minute.');   // 26 Nov 2026
      if (r && !(r.stages && r.stages.ready && r.stages.ready.s === 'done')) return no('not-ready', 'This reel is not ready to post yet.'); } catch { /* the journey is optional */ }
    if (m.hidden && !ovr) return no('not-found', 'This reel is not on the posting list.', 404);
    const ch = chOfReel(reel, m);
    const claim = await db.prepare('INSERT INTO ig_publish (reel, ch, state, line, error, media_id, permalink, at, started) VALUES (?1, ?2, \'queued\', \'Starting\', NULL, NULL, NULL, ?3, ?3) ON CONFLICT(reel) DO UPDATE SET state = \'queued\', line = \'Starting\', error = NULL, media_id = NULL, permalink = NULL, at = ?3, started = ?3 WHERE ig_publish.state = \'failed\' OR (ig_publish.state <> \'posted\' AND ig_publish.at < ?4)')
      .bind(reel, ch, now, new Date(Date.now() - POST_STALE_MS).toISOString()).run();
    if (!claim || !claim.meta || claim.meta.changes !== 1) { const r = await db.prepare('SELECT * FROM ig_publish WHERE reel = ?1').bind(reel).first();
      return jres({ error: r && r.state === 'posted' ? 'posted' : 'running', message: r && r.state === 'posted' ? 'This reel is already posted.' : 'This reel is already being posted.', row: postRow(r) }, 409); }
    let res = null;
    try { res = await fetch(`https://api.github.com/repos/${POST_REPO}/actions/workflows/ig-publish.yml/dispatches`, { method: 'POST',
      headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json' },
      body: JSON.stringify({ ref: 'main', inputs: { reel, channel: ch } }) }); } catch { /* shown below */ }
    if (!res || res.status !== 204) {
      const why = !res ? 'GitHub did not answer.' : res.status === 401 || res.status === 403 || res.status === 404 ? 'GitHub refused the key that lets this button post. The key needs permission to start jobs on this repo.' : 'GitHub refused to start it (HTTP ' + res.status + ').';
      await db.prepare('UPDATE ig_publish SET state = \'failed\', line = \'Failed\', error = ?2, at = ?3 WHERE reel = ?1').bind(reel, why, new Date().toISOString()).run();
      await notifyPostResult(env, db, reel, 'failed', await db.prepare('SELECT * FROM ig_publish WHERE reel = ?1').bind(reel).first());
      return jres({ error: 'dispatch-failed', message: why, row: postRow(await db.prepare('SELECT * FROM ig_publish WHERE reel = ?1').bind(reel).first()) }, 502);
    }
    return jres({ ok: true, row: postRow(await db.prepare('SELECT * FROM ig_publish WHERE reel = ?1').bind(reel).first()) });
  }

  // a studio DRY RUN (design/auto-post.md) needs the links too, without a post row: only for a reel of a channel with a studio upload, video in the store
  if (p === '/api/post/sign' && b.dry === true) {
    let caps = {}; try { caps = await captionsOf(env); } catch { /* below */ }
    const m = caps[reel];
    if (!m || !AUTO_CONFIG.channels[m.channel]) return jres({ error: 'not-auto', message: 'Dry runs are only for reels of a channel with a studio upload.' }, 403);
    if (!env.REELS || !(await env.REELS.head('v/' + reel + '.mp4'))) return jres({ error: 'no-video', message: 'The video is not in the store.' }, 404);
    const exp = Math.floor(Date.now() / 1000) + SIGN_TTL_S, origin = new URL(request.url).origin, link = async (f) => `${origin}/pub/${exp}/${await signFile(env, exp, f)}/${f}`;
    const cover = await env.REELS.head('c/' + reel + '-cover.jpg') ? await link(reel + '-cover.jpg') : null;
    return jres({ video: await link(reel + '.mp4'), cover, exp, dry: true });
  }
  // the last question before Instagram publishes (src/post-once.js). A fault is a 503, which the job reads as "do not post"
  if (p === '/api/post/claim') {
    const tday = b.trial_day == null || b.trial_day === '' ? null : TRIAL_DAY.test(b.trial_day) ? b.trial_day : undefined, run = String(b.run || '').slice(0, 60), ch = String(b.channel || '');
    if (tday === undefined || !run || !AUTO_CONFIG.channels[ch]) return jres({ error: 'bad-request' }, 400);
    try {
      if (b.auto || b.act === 'ready') {   // a studio upload: is it still approved, with the same files, and is it his time?
        await autoDb(env);
        const a = b.auto || {}, now = Date.now(), g = b.dry === true && Number.isFinite(b.until) ? (b.until > now ? { ok: false, code: 'wait', ms: b.until - now } : { ok: true })   // a dry run waits for a made-up time
          : await autoReady(env, db, { key: tday ? 'trial:' + tday : reel, reel, ch, sig: String(a.sig || ''), now });
        if (b.act === 'ready' || !g.ok) return jres(g);
      }
      if (b.act && b.act !== 'claim') return jres({ ok: await onceMark(db, { id: String(b.id || ''), run, act: b.act, container: b.container, media_id: b.media_id, permalink: b.permalink, now: Date.now() }) });
      const vid = env.REELS && (await env.REELS.head('v/' + reel + '.mp4')); if (!vid) return jres({ error: 'no-video' }, 404);
      await trialDb(env); await autoDb(env);   // the tables the check reads
      return jres(await onceClaim(db, { ch, reel, tday, video: vid.etag || String(vid.uploaded && vid.uploaded.getTime && vid.uploaded.getTime()) + ':' + vid.size, container: b.container, run, plan: TRIAL_PLAN, again: AUTO_CONFIG.again, now: Date.now(), dry: b.dry === true }));
    } catch { return jres({ error: 'db-unavailable' }, 503); }
  }
  const row = await db.prepare('SELECT * FROM ig_publish WHERE reel = ?1').bind(reel).first();
  if (!row || row.state === 'posted' || row.state === 'failed') return jres({ error: 'not-running', message: 'No post is running for this reel.' }, 409);
  if (p === '/api/post/sign') {   // links for the workflow to hand to Instagram (a reel being posted only)
    const exp = Math.floor(Date.now() / 1000) + SIGN_TTL_S, origin = new URL(request.url).origin, link = async (f) => `${origin}/pub/${exp}/${await signFile(env, exp, f)}/${f}`;
    const cover = env.REELS && (await env.REELS.head('c/' + reel + '-cover.jpg')) ? await link(reel + '-cover.jpg') : null;
    return jres({ video: await link(reel + '.mp4'), cover, exp });
  }
  if (p === '/api/post/status') {
    if (b.state === 'failed' && b.quiet === true) { await autoQuiet(env, db, reel); return jres({ ok: true }); }
    const state = b.state, clip = (v, n) => (typeof v === 'string' && v.trim() ? v.trim().slice(0, n) : null);
    if (!POST_STATES.includes(state)) return jres({ error: 'bad-request', states: POST_STATES }, 400);
    const permalink = clip(b.permalink, 300), at = new Date().toISOString();
    await db.prepare('UPDATE ig_publish SET state = ?2, line = ?3, error = ?4, media_id = COALESCE(?5, media_id), permalink = COALESCE(?6, permalink), at = ?7 WHERE reel = ?1')
      .bind(reel, state, clip(b.line, 120) || POST_LINE[state], state === 'failed' ? clip(b.error, 400) || 'Something went wrong.' : null, clip(b.media_id, 40), permalink && /^https:\/\/(www\.)?instagram\.com\//.test(permalink) ? permalink : null, at).run();
    if (state === 'posted') await db.prepare('INSERT INTO reel_uploaded (id, at) VALUES (?1, ?2) ON CONFLICT(id) DO UPDATE SET at = excluded.at').bind(reel, at).run();   // same as "I posted it"
    if (state === 'failed' && b.retry === true) { await autoDb(env); const cp = await captionsOf(env); await autoUncount(env, db, reel, pushWho(reel, cp[reel]), b.key === true); return jres({ ok: true }); }
    if (state === 'failed' && b.stop === true) { await autoDb(env); await autoStop(db, reel); }
    if (state === 'posted' || state === 'failed') await notifyPostResult(env, db, reel, state, await db.prepare('SELECT * FROM ig_publish WHERE reel = ?1').bind(reel).first());   // "Posted ✓" or the plain reason
    return jres({ ok: true });
  }
  return jres({ error: 'not-found' }, 404);
}

// a NEW reel made for a trial day (kind experiment, client 20 Dec 2026) is that day's main post too: when the trial is marked posted, so is the reel
async function trialExpPosted(db, day, at) {
  const r = /-r$/.test(day), q = ((TRIAL_PLAN && (r ? TRIAL_PLAN.reposts : TRIAL_PLAN.queue)) || []).find((x) => x && x.day === String(day).slice(0, 10) && x.kind === 'experiment' && x.reel);
  if (!q) return;
  try { await db.prepare('CREATE TABLE IF NOT EXISTS reel_uploaded (id TEXT PRIMARY KEY, at TEXT NOT NULL)').run(); await db.prepare('INSERT INTO reel_uploaded (id, at) VALUES (?1, ?2) ON CONFLICT(id) DO NOTHING').bind(q.reel, at).run(); } catch { /* the trial row is what counts */ }
}
// ---- The daily trial reel (client, 19 Dec 2026: "a trial reel on a daily basis on the web channel so that it goes to non-followers ... schedule it and
// put a section in the app"). .github/workflows/trial-daily.yml runs at 19:00 IST: scripts/trial-pick.mjs picks the reel (design/trial-plan.json queue,
// else the best web reel by views not trialled lately) and claims the day here; scripts/ig-publish.mjs (TRIAL) gets signed links and reports each stage.
// One row per IST day in D1 ig_trial is the lock: a day that is Posted is never posted again. If the post fails, the app shows "Post it by hand" with the
// video and the words, and "I posted it" marks the day. GET /api/trial: the plan (clock, queue ahead, history) + the last 30 days with views.
const TRIAL_STATES = ['queued', 'uploading', 'processing', 'publishing', 'posted', 'failed'], TRIAL_DAY = /^\d{4}-\d{2}-\d{2}(-r)?$/;   // <day>-r = that day's winner repost (client 22 Dec 2026: 2 a week beside the daily trial)
let trialReady = false;
async function trialDb(env) {
  if (!env.DB) return null;
  if (!trialReady) { await env.DB.exec('CREATE TABLE IF NOT EXISTS ig_trial (day TEXT PRIMARY KEY, ch TEXT NOT NULL, reel TEXT NOT NULL, first_line TEXT, kind TEXT, why TEXT, state TEXT NOT NULL, line TEXT, error TEXT, media_id TEXT, permalink TEXT, at TEXT NOT NULL, started TEXT NOT NULL)'); trialReady = true; }
  return env.DB;
}
const trialRow = (r) => r && ({ day: r.day, ch: r.ch, reel: r.reel, first_line: r.first_line || '', kind: r.kind || '', why: r.why || '', state: r.state, line: r.line || POST_LINE[r.state] || r.state, error: r.error || null,
  media_id: r.media_id || null, permalink: r.permalink || null, at: r.at, started: r.started, views: r.views == null ? null : r.views, reach: r.reach == null ? null : r.reach, metrics_day: r.metrics_day || null });
async function trialRows(env, db) {
  const since = new Date(Date.now() - 30 * 864e5).toISOString().slice(0, 10);
  try { await perfDb(env); return (await db.prepare(`SELECT t.*, x.views, x.reach, x.day AS metrics_day FROM ig_trial t LEFT JOIN ig_metrics x ON x.ig_id = t.media_id AND x.day = (SELECT MAX(day) FROM ig_metrics WHERE ig_id = t.media_id)
      WHERE t.day >= ?1 ORDER BY t.day DESC`).bind(since).all()).results || []; }
  catch { return (await db.prepare('SELECT * FROM ig_trial WHERE day >= ?1 ORDER BY day DESC').bind(since).all()).results || []; }
}
async function trialApi(request, env, p) {
  let db = null, dbErr = '';
  try { db = await trialDb(env); } catch (e) { dbErr = String((e && e.message) || e).slice(0, 200); }
  const plan = TRIAL_PLAN || {}, today = new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10);
  // 21 Dec 2026 (client: "Where are web trials?"): the plan (today's trial reel, its first line) never depends on the database; a database fault
  // only empties the posted rows, and says why (dbError), so the trial always shows on Today
  if (request.method === 'GET' && p === '/api/trial') {
    let rows = [];
    if (db) try { rows = await trialRows(env, db); } catch (e) { dbErr = String((e && e.message) || e).slice(0, 200); }
    return jres({ today, channel: plan.channel || 'web', clock: plan.clock || '19:00', kinds: plan.kinds || {}, queue: (plan.queue || []).filter((q) => q && q.day >= today).slice(0, 14),
      reposts: (plan.reposts || []).filter((q) => q && q.reel && q.day >= today).slice(0, 8),   // 22 Dec 2026: winner reposts, own row <day>-r at q.at
      history: plan.history || [], share: Array.isArray(plan.share) ? plan.share : [], rows: rows.map(trialRow).filter(Boolean), dbError: dbErr || (db ? undefined : 'no-db') });   // share: trials the studio says won (client 20 Dec 2026)
  }
  if (!db) return dbErr ? jres({ error: 'db-unavailable' }, 503) : jres({ error: 'no-db' }, 501);
  if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return jres({ error: 'forbidden' }, 403);
  let b = null; try { b = await request.json(); } catch { /* handled below */ }
  const day = b && typeof b.day === 'string' && TRIAL_DAY.test(b.day) ? b.day : null, clip = (v, n) => (typeof v === 'string' && v.trim() ? v.trim().slice(0, n) : null), now = new Date().toISOString();
  if (!day) return jres({ error: 'bad-request' }, 400);
  const cur = await db.prepare('SELECT * FROM ig_trial WHERE day = ?1').bind(day).first();
  if (p === '/api/trial/status') {
    const state = b.state;
    if (!TRIAL_STATES.includes(state)) return jres({ error: 'bad-request', states: TRIAL_STATES }, 400);
    if (state === 'queued') {   // the picker claims the day; a posted day or a run that is still going is never claimed twice
      const reel = clip(b.reel, 80);
      if (!reel || !POST_REEL.test(reel)) return jres({ error: 'bad-request' }, 400);
      if (cur && cur.state === 'posted') return jres({ error: 'posted', message: 'Today\u2019s trial reel is already posted.', row: trialRow(cur) }, 409);
      if (cur && cur.state !== 'failed' && Date.parse(cur.at) > Date.now() - POST_STALE_MS) return jres({ error: 'running', message: 'Today\u2019s trial reel is already being posted.', row: trialRow(cur) }, 409);
      await db.prepare('INSERT INTO ig_trial (day, ch, reel, first_line, kind, why, state, line, error, media_id, permalink, at, started) VALUES (?1, ?2, ?3, ?4, ?5, ?6, \'queued\', \'Starting\', NULL, NULL, NULL, ?7, ?7) ON CONFLICT(day) DO UPDATE SET ch = excluded.ch, reel = excluded.reel, first_line = excluded.first_line, kind = excluded.kind, why = excluded.why, state = \'queued\', line = \'Starting\', error = NULL, media_id = NULL, permalink = NULL, at = excluded.at, started = excluded.started')
        .bind(day, ['web', 'tech', 'c3'].includes(b.ch) ? b.ch : 'web', reel, clip(b.first_line, 300), clip(b.kind, 20), clip(b.why, 300), now).run();
      return jres({ ok: true, row: trialRow(await db.prepare('SELECT * FROM ig_trial WHERE day = ?1').bind(day).first()) });
    }
    if (!cur) return jres({ error: 'not-running', message: 'No trial reel is set for that day.' }, 409);
    if (state === 'failed' && b.quiet === true) { await autoQuiet(env, db, 'trial:' + day); return jres({ ok: true }); }
    const permalink = clip(b.permalink, 300);
    await db.prepare('UPDATE ig_trial SET state = ?2, line = ?3, error = ?4, media_id = COALESCE(?5, media_id), permalink = COALESCE(?6, permalink), at = ?7 WHERE day = ?1')
      .bind(day, state, clip(b.line, 120) || POST_LINE[state], state === 'failed' ? clip(b.error, 400) || 'Something went wrong.' : null, clip(b.media_id, 40), permalink && /^https:\/\/(www\.)?instagram\.com\//.test(permalink) ? permalink : null, now).run();
    if (state === 'failed' && b.retry === true) { await autoDb(env); await autoUncount(env, db, 'trial:' + day, 'Web \u00b7 Trial reel', b.key === true); return jres({ ok: true }); }
    if (state === 'failed' && b.stop === true) { await autoDb(env); await autoStop(db, 'trial:' + day); }
    if (state === 'failed') { try { await notifyDb(env); await sendType(env, db, 'failed', 'trial-failed:' + day + ':' + cur.started, { title: `${CH_SHORT[cur.ch] || 'Web'} \u00b7 Trial reel: ${b.stop === true ? 'not posted' : 'post it by hand'}`, body: b.stop === true ? String(b.error || '').slice(0, 160) : '', url: '/#trial', tag: 'trial-' + day }); } catch { /* a missing notification never breaks posting */ } }
    return jres({ ok: true });
  }
  if (p === '/api/trial/sign') {   // links for the workflow to hand to Instagram (the day's trial, while it runs)
    if (!cur || cur.state === 'posted' || cur.state === 'failed') return jres({ error: 'not-running', message: 'No trial reel is being posted for that day.' }, 409);
    if (!env.REELS || !(await env.REELS.head('v/' + cur.reel + '.mp4'))) return jres({ error: 'no-video', message: 'The video file is not in the store.' }, 409);
    const exp = Math.floor(Date.now() / 1000) + SIGN_TTL_S, origin = new URL(request.url).origin, link = async (f) => `${origin}/pub/${exp}/${await signFile(env, exp, f)}/${f}`;
    const cover = await env.REELS.head('c/' + cur.reel + '-cover.jpg') ? await link(cur.reel + '-cover.jpg') : null;
    return jres({ video: await link(cur.reel + '.mp4'), cover, exp });
  }
  // a day the studio already posted keeps its own line: the posted check comes here too, and the card would say "Posted by hand" (24 Dec 2026)
  if (p === '/api/trial/hand') {   // the client posted it himself: "I posted it" (any time; before 19:00 it also cancels that day's automatic post)
    if (!cur) { const reel = clip(b.reel, 80);
      if (!reel || !POST_REEL.test(reel)) return jres({ error: 'not-found' }, 404);
      const mediaId = typeof b.media_id === 'string' && /^\d{5,30}$/.test(b.media_id) ? b.media_id : null, permalink = clip(b.permalink, 300);
      const at = typeof b.posted_at === 'string' && !isNaN(Date.parse(b.posted_at)) ? new Date(b.posted_at).toISOString() : now;
      await db.prepare('INSERT INTO ig_trial (day, ch, reel, first_line, kind, why, state, line, error, media_id, permalink, at, started) VALUES (?1, ?2, ?3, ?4, ?5, ?6, \'posted\', \'Posted by hand\', NULL, ?8, ?9, ?7, ?7)')
        .bind(day, ['web', 'tech', 'c3'].includes(b.ch) ? b.ch : 'web', reel, clip(b.first_line, 300), clip(b.kind, 20), clip(b.why, 300), at, mediaId,
          permalink && /^https:\/\/(www\.)?instagram\.com\//.test(permalink) ? permalink : null).run();
      await trialExpPosted(db, day, at);
      return jres({ ok: true, row: trialRow(await db.prepare('SELECT * FROM ig_trial WHERE day = ?1').bind(day).first()) }); }
    const permalink = clip(b.permalink, 300), mediaId = typeof b.media_id === 'string' && /^\d{5,30}$/.test(b.media_id) ? b.media_id : null;
    // the posted check (scripts/ig-collect.mjs, client 19 Dec 2026) also sends the post's id and Instagram time, so the trial's views show; a day already posted keeps its time
    const at = typeof b.posted_at === 'string' && !isNaN(Date.parse(b.posted_at)) ? new Date(b.posted_at).toISOString() : now;
    await db.prepare('UPDATE ig_trial SET state = \'posted\', line = CASE WHEN state = \'posted\' THEN line ELSE \'Posted by hand\' END, error = NULL, permalink = COALESCE(?2, permalink), media_id = COALESCE(?4, media_id), at = CASE WHEN state = \'posted\' AND ?4 IS NULL THEN at ELSE ?3 END WHERE day = ?1')
      .bind(day, permalink && /^https:\/\/(www\.)?instagram\.com\//.test(permalink) ? permalink : null, at, mediaId).run();
    await trialExpPosted(db, day, at);
    return jres({ ok: true, row: trialRow(await db.prepare('SELECT * FROM ig_trial WHERE day = ?1').bind(day).first()) });
  }
  return jres({ error: 'not-found' }, 404);
}

export { projectsApi };
export default {
  async scheduled(controller, env, ctx) { ctx.waitUntil(runCron(env, controller.cron, controller.scheduledTime)); },
  async fetch(request, env, ctx) {
    const url = new URL(request.url), p = url.pathname;
    const configured = accounts(env).length > 0;
    const secure = url.protocol === 'https:' ? '; Secure' : '';

    if (p === '/logout') return go('/login', { 'Set-Cookie': `${COOKIE}=; Path=/; Max-Age=0; HttpOnly; SameSite=Lax${secure}` });

    if (p === '/login') {
      if (!configured) return new Response('Site is locked: authentication is not configured.', { status: 503, headers: noStore });
      if (request.method === 'POST') {
        let f = null;
        try { f = await request.formData(); } catch { /* fall through */ }
        const next = safeNext(f && f.get('next'));
        const tk = await tryKey(request), wait = await tryTake(env, tk);
        if (wait) criticalTries(env, ctx);
        if (wait) return new Response(loginPage(next, tryWait(wait)), { status: 429, headers: { 'Content-Type': 'text/html; charset=utf-8', 'Retry-After': String(wait), ...noStore } });
        const who = f ? await matchAccount(f.get('username') || '', f.get('password') || '', env) : -1;
        if (who >= 0) await tryClear(env, tk);
        if (who >= 0) return go(next, { 'Set-Cookie': `${COOKIE}=${await makeSession(env, who)}; Path=/; Max-Age=${TTL}; HttpOnly; SameSite=Lax${secure}` });
        await new Promise((r) => setTimeout(r, 700)); // slow down guessing
        return html(loginPage(next, 'Wrong username or password.'), 401);
      }
      const next = safeNext(url.searchParams.get('next'));
      if (await authed(request, env)) return go(next);
      return html(loginPage(next, ''));
    }

    if (p.startsWith('/pub/')) return pubFile(request, env, p);   // signed single-file links for Instagram (Post now)
    if (PUBLIC(p)) return env.ASSETS.fetch(request); // manifest, service worker and icons must load without a session (PWA install)

    if (!configured) return new Response('Site is locked: authentication is not configured.', { status: 503, headers: noStore });
    const basic = basicOf(request);
    if (basic && !(await validSession(env, cookieOf(request)))) {   // a password sent with the request counts like the sign-in page
      const tk = await tryKey(request), wait = await tryTake(env, tk);
      if (wait) criticalTries(env, ctx);
      if (wait) return new Response(JSON.stringify({ error: 'slow-down', message: tryWait(wait) }), { status: 429, headers: { 'Content-Type': 'application/json', 'Retry-After': String(wait), ...noStore } });
      if ((await matchAccount(basic.user, basic.pass, env)) >= 0) await tryClear(env, tk);
    }
    const signedIn = await authed(request, env);
    if (signedIn && mainOnly(request.method, p) && !(await isPrimary(request, env))) return new Response(JSON.stringify({ error: 'forbidden', message: 'Only the main sign-in can do this.' }), { status: 403, headers: { 'Content-Type': 'application/json', ...noStore } });
    if (p === '/api/limits' && request.method === 'GET') return signedIn ? limitsApi(env) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders });   // the Limits list on Growth
    if (p === '/api/store' && request.method === 'GET') return signedIn ? storeApi(env) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders });
    if (p === '/api/critical') return (request.method === 'GET' ? signedIn : await stageKeyOk(request, env)) ? criticalApi(request, env) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders });   // the red card: read signed in, written with STAGE_KEY only
    if (p === '/api/probe-feedback') return (await stageKeyOk(request, env)) ? probeFeedbackApi(request, env) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders });   // STAGE_KEY only, read-only
    if (p === '/api/probe-log') return (await stageKeyOk(request, env)) ? probeApi(request, env, url) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders });   // STAGE_KEY only
    if (p === '/api/looks' || p.startsWith('/api/looks/')) {   // look boards and clips (16 Dec 2026): writes STAGE_KEY only; reads signed in or STAGE_KEY (a builder reads the client's pick)
      const ok = request.method === 'POST' ? await stageKeyOk(request, env) : request.method === 'GET' && p === '/api/looks' && (signedIn || (await stageKeyOk(request, env)));
      return ok ? looksApi(request, env, p, url) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders }); }
    if ((p === '/api/drafts/upload' || p === '/api/drafts/grade' || p === '/api/drafts/checks') && request.method === 'POST') return (await stageKeyOk(request, env)) ? draftsApi(request, env, p, url) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders });   // STAGE_KEY only
    if (p === '/api/stage' && request.method === 'POST') return (await stageKeyOk(request, env)) ? stageApi(request, env, p, ctx) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders });   // STAGE_KEY only
    if (p === '/api/reel-requests' || p === '/api/reel-schedule' || p.startsWith('/api/reel-requests/')) return reelRequestApi(request, env, p);   // signed-in primary (the client) or STAGE_KEY, decided inside
    if (p === '/api/app-status' && request.method === 'GET') return signedIn ? jres({ issues: [...(wakeToken(env) ? [] : [WAKE_ASK]), ...((APP_STATUS && APP_STATUS.issues) || [])], plan: (APP_STATUS && APP_STATUS.plan) || [], updated: (APP_STATUS && APP_STATUS.updated) || null }) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders });
    if (p === '/api/pocs' && request.method === 'GET') return signedIn ? jres({ pocs: (TOOL_POCS && TOOL_POCS.pocs) || [] }) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders });
    if (p === '/api/slots' && request.method === 'GET') return signedIn ? jres({ slots: SLOT_CONFIG.slots, reviewOn: SLOT_CONFIG.reviewOn }) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders });
    if (p === '/api/version' && request.method === 'GET') return signedIn ? appVersion(env).then((v) => new Response(JSON.stringify({ v }), { headers: { 'Content-Type': 'application/json', ...noStore } })) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders });
    if (p === '/yt/connect' || p === '/yt/callback') return signedIn ? ytConnect(request, env, p, url) : go('/login?next=' + encodeURIComponent(p === '/yt/connect' ? p + url.search : '/yt/connect'));   // YouTube connect: the signed-in app only (23 Dec 2026)
    if (p.startsWith('/api/')) return signedIn ? (p === '/api/messages' || p.startsWith('/api/messages/')) ? ((await isPrimary(request, env)) ? messagesOf(env).api(request, p) : jres({ error: 'forbidden' }, 403)) : (p === '/api/comments' || p.startsWith('/api/comments/')) ? ((await isPrimary(request, env)) ? commentsOf(env).api(request, p) : jres({ error: 'forbidden' }, 403)) : p === '/api/suggest' ? suggestApi(request, env) : p === '/api/yt/videos' ? ytVideos(request, env) : (p === '/api/yt' || p === '/api/yt/access') ? ytApi(request, env, p, url) : (p === '/api/projects' ? projectsApi(request, env) : p.startsWith('/api/stage') ? stageApi(request, env, p, ctx) : (p === '/api/post' || p.startsWith('/api/post/')) ? postApi(request, env, p) : p === '/api/auto' ? autoApi(request, env) : p === '/api/upload-watch' ? accessApi(request, env) : (p === '/api/trial' || p.startsWith('/api/trial/')) ? trialApi(request, env, p) : p.startsWith('/api/uploaded') ? uploadedApi(request, env, p) : p.startsWith('/api/perf') ? perfApi(request, env, p, url) : p.startsWith('/api/cards') ? cardsApi(request, env, p) : p.startsWith('/api/asks') ? asksApi(request, env, p, url, ctx) : p.startsWith('/api/feedback') ? feedbackApi(request, env, p, url, ctx) : p === '/api/lab' ? labApi(request, env, p, ctx) : (p === '/api/review' || p.startsWith('/api/review/')) ? reviewApi(request, env, p, ctx) : p === '/api/shorts/claim' ? shortsClaim(request, env) : p === '/api/shorts' ? shortsApi(request, env) : p === '/api/out' ? outApi(request, env) : p.startsWith('/api/refs') ? refsApi(request, env, p, url) : (p === '/api/spare' || p.startsWith('/api/push/')) ? spareApi(request, env, p, url) : p.startsWith('/api/stills') ? stillsApi(request, env, p) : p === '/api/drafts' ? draftsApi(request, env, p, url) : p === '/api/showreels' ? showreelList(env) : p === '/api/tests' ? testsList(env) : p === '/api/journey' && request.method === 'GET' ? journeyFast(env, ctx) : jres({ error: 'not-found' }, 404)) : new Response('{"error":"unauthorized"}', { status: 401, headers: jsonHeaders });
    // Read-only reel key (owner, 23 Nov 2026): critic and review sessions fetch the final reel files with Authorization: Bearer <REELS_READ_KEY>.
    // It opens ONLY GET/HEAD of /reels/<file> from R2: no API, no app pages, no writes, no site-copy fallback. Unset or empty secret = off.
    if (!signedIn && (await readKeyOk(request, env))) {
      const m = (request.method === 'GET' || request.method === 'HEAD') && p.match(REEL);
      if (m) { try { const v = await reelFile(request, env, m[1]); if (v) return v; } catch { /* not found below */ } return new Response('Not found', { status: 404, headers: noStore }); }
    }
    // 23 Dec 2026 (client: full studio redesign): "live": true in templates/studio/studio.json makes the new app the home page; the old app stays at
    // /classic/. Way back = "live": false (one line, one deploy). Until then the new app is a preview at /studio/.
    if (signedIn && request.method === 'GET' && (p === '/' || p === '/index.html') && await studioLive(env)) return env.ASSETS.fetch(new Request(new URL('/studio/', url), request));
    if (signedIn && request.method === 'GET' && (p === '/classic' || p === '/classic/')) return appPage(new Request(new URL('/', url), request), env);
    if (signedIn && request.method === 'GET' && (p === '/' || p === '/index.html')) return appPage(request, env);   // task 19: the page carries its build, so an old copy knows it is old
    if (signedIn) {
      const m = (request.method === 'GET' || request.method === 'HEAD') && p.match(REEL);
      if (m) { try { const v = await reelFile(request, env, m[1]); if (v) return v; } catch { /* fall back to a site copy, if any */ } }
      return env.ASSETS.fetch(request);
    }

    const wantsPage = request.method === 'GET' && ((request.headers.get('Accept') || '').includes('text/html') || request.headers.get('Sec-Fetch-Mode') === 'navigate');
    if (wantsPage) return go(`/login?next=${encodeURIComponent(p + url.search)}`);
    return new Response('{"error":"unauthorized"}', { status: 401, headers: { 'Content-Type': 'application/json', ...noStore } }); // no WWW-Authenticate: never trigger the native popup
  },
};
