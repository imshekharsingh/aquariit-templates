// The red card at the front of Today (client, 25 Dec 2026: "Any flags on the limits or security concern should also go to the slides on the top as the critical
// item. And with most priority"). Kept in the private store, never in the database: the card must load when the database's daily limit is used up.
//   POST /api/critical (STAGE_KEY) { kind: 'limit' | 'security', items: [{ id, level: 70 | 90, title, text }] } replaces that kind; an empty list takes it away
//   GET  /api/critical (signed in) { items } newest state of both kinds, the worst first
// Each item goes to the phones once per level, whatever the notification switches say. One file per kind, so the two writers never overwrite each other.
export const KINDS = ['security', 'limit'], KEY = (kind) => `critical/${kind}.json`, PHONES = 'critical/phones.json';
const DAY = 864e5, ID = /^[a-z0-9-]{3,60}$/, words = (s, n) => String(s || '').replace(/\s+/g, ' ').trim().slice(0, n);
// what happens when it is passed, in plain words, for the ids we know
export const THEN = { 'limit-rows-read': 'If it runs out, the app can\u2019t load and approved uploads wait.', 'limit-rows-written': 'If it runs out, approvals can\u2019t be saved and uploads wait.', 'limit-requests': 'If it runs out, the app doesn\u2019t open.',
  'limit-store-size': 'Above 10 GB on average over the month, Cloudflare charges for the rest.', 'limit-store-writes': 'Above it, Cloudflare charges for the rest.', 'limit-store-reads': 'Above it, Cloudflare charges for the rest.' };
// and the name in his words: "The app's daily reading limit: 72% used"
const NAMES = { 'limit-rows-read': 'The app\u2019s daily reading limit', 'limit-rows-written': 'The app\u2019s daily saving limit', 'limit-requests': 'The app\u2019s daily visit limit', 'limit-store-size': 'Our video storage', 'limit-store-writes': 'Our monthly storage uploads', 'limit-store-reads': 'Our monthly storage downloads' };
const load = async (env, key) => { const o = env.REELS && await env.REELS.get(key); return o ? JSON.parse(await o.text()) : null; };
const save = (env, key, v) => env.REELS.put(key, JSON.stringify(v), { httpMetadata: { contentType: 'application/json' } });
export async function criticalList(env, now = Date.now()) {
  const l = (await Promise.all(KINDS.map((k) => load(env, KEY(k))))).flatMap((f) => (f && f.items) || []);
  return l.filter((x) => !x.until || x.until > now).map(({ told, ...x }) => x).sort((a, b) => b.level - a.level || KINDS.indexOf(a.kind) - KINDS.indexOf(b.kind));
}
// send(payload) -> how many phones got it. An item is told again only when its level goes up, or when no phone could be reached the last time.
export async function setCritical(env, kind, items, send, now = Date.now()) {
  const was = Object.fromEntries((((await load(env, KEY(kind))) || {}).items || []).filter((x) => !x.until || x.until > now).map((x) => [x.id, x])), fresh = [];
  const next = items.map((x) => { const o = was[x.id] || {}; return { kind, id: x.id, level: x.level, title: x.title, text: x.text, then: x.then || THEN[x.id] || '', act: x.act || '', at: o.at || new Date(now).toISOString(), told: Math.max(o.told || 0, x.told || 0), ...(x.until ? { until: x.until } : {}) }; });
  await save(env, KEY(kind), { items: next });   // the card first: a phone that cannot be reached never holds it back
  for (const x of next) if (x.level > x.told) { let n = 0; try { n = await send({ title: x.title, body: words([x.text, x.then, x.act || 'The studio is on it.'].filter(Boolean).join(' '), 300), url: '/', tag: 'critical-' + x.id }); } catch { /* next time */ } fresh.push(x.id); if (n) x.told = x.level; }
  if (fresh.length) await save(env, KEY(kind), { items: next });
  return { items: next.length, fresh };
}
// one item of a kind, the others stay. item null = take it away
export async function markCritical(env, kind, id, item, send, now = Date.now()) {
  const l = (((await load(env, KEY(kind))) || {}).items || []).filter((x) => !x.until || x.until > now), had = l.some((x) => x.id === id);
  if (!item && !had) return null;
  return setCritical(env, kind, [...l.filter((x) => x.id !== id), ...(item ? [{ ...item, id }] : [])], send, now);
}
export function readItems(b) {   // -> { kind, items } or null when the request is not one of ours
  if (!b || !KINDS.includes(b.kind) || !Array.isArray(b.items) || b.items.length > 10) return null;
  const items = b.items.map((x) => x && ID.test(x.id || '') && words(x.title, 90) ? { id: x.id, level: +x.level >= 90 ? 90 : 70, title: NAMES[x.id] && Number.isFinite(x.p) ? `${NAMES[x.id]}: ${Math.round(x.p)}% used` : words(x.title, 90), text: words(x.text, 240), act: words(x.act, 160) } : null);
  return items.includes(null) ? null : { kind: b.kind, items };
}
// the phones, from the database; a copy stays in the private store for the day the database does not answer
export async function phones(env) {
  try { const l = ((await env.DB.prepare('SELECT endpoint, p256dh, auth FROM push_subs').all()).results || []); if (l.length) await save(env, PHONES, l); return l; } catch { return (await load(env, PHONES)) || []; }
}
// wrong passwords being slowed: on the card for a day after the last one. Looked at once per 10 minutes, so a burst of tries costs nothing.
let triedAt = 0;
export async function triesCritical(env, send, now = Date.now()) {
  if (!env.REELS || now - triedAt < 6e5) return null; triedAt = now;
  return markCritical(env, 'security', 'sign-in-tries', { level: 70, title: 'Many wrong passwords on the app', text: 'Someone tried to sign in again and again. The app now makes them wait between tries.', act: 'If that was you, ignore this. If not, tell the studio in chat.', until: now + DAY }, send, now);
}
// a saved upload key was refused twice (src/upload-watch.js, which already told the phones), or works again
export const keyCritical = (env, x, bad, name, now = Date.now()) => markCritical(env, 'security', `key-${x.site}-${x.ch}`, bad ? { level: 90, told: 90, title: `${x.site === 'ig' ? 'Instagram' : 'YouTube'} stopped accepting our key: ${name}`, text: 'The studio can\u2019t upload to this channel until it\u2019s replaced.', act: 'Tell the studio in chat. Don\u2019t change any password or key yet.', until: now + DAY } : null, async () => 0, now);
// the database's daily limit is used up: seen by the timer itself, minutes after it happens, while the hourly check may be an hour away
export async function dbBlocked(env, send, now = Date.now()) {
  if (!env.DB || !env.REELS) return null;
  try { await env.DB.prepare('SELECT name FROM sqlite_master LIMIT 1').first(); return null; } catch (e) { if (!/exceed|limit|quota/i.test(String(e && e.message || e))) return null; }
  return markCritical(env, 'limit', 'limit-rows-read', { level: 90, title: 'The app\u2019s daily reading limit is used up', text: 'It starts again at 5:30 AM.' }, send, now);
}
// the nightly clean-up of the video store: a card when it has not finished for 36 hours, and one for a film that could be dropped before its post. Read here, not by
// the hourly job, so it also shows when GitHub starts nothing. scripts/store-cleanup.mjs writes the note after every good run
export const CLEAN_LATE = 36 * 36e5;
export async function cleanupTick(env, send, now = Date.now()) {
  const m = new Date(now).getUTCMinutes(); if (!env.REELS || m < 40 || m > 41) return null;
  const n = await load(env, 'critical/cleanup.json'), at = n && Date.parse(n.at || n.since), old = (n && n.old) || [];
  if (!at) { await env.REELS.put('critical/cleanup.json', JSON.stringify({ since: new Date(now).toISOString() })); return null; }   // no record yet: count from here, no alarm
  await markCritical(env, 'security', 'store-cleanup', now - at < CLEAN_LATE ? null : { level: 90, title: 'The nightly storage clean-up has stopped', text: n.at ? `It last finished ${Math.round((now - at) / 36e5)} hours ago, so old videos pile up.` : 'It has not finished once in 36 hours, so old videos pile up.' }, send, now);
  return markCritical(env, 'security', 'film-old', old.length ? { level: 70, title: `${old.length === 1 ? 'A film has' : old.length + ' films have'} waited over 22 days to post`, text: 'After 30 days storage deletes it, and a new upload needs your approval again.' } : null, send, now);
}
// GET /api/store: what is in the video store, for the Storage view. One small file the nightly clean-up writes, so opening the view reads no database
export async function storeApi(env) { return Response.json((env.REELS && await load(env, 'critical/store.json')) || { at: null }, { headers: { 'Cache-Control': 'no-store' } }); }
// every limit with how much of it is used, for the Limits list on Growth (26 Dec 2026): the hourly check sends it beside the cards. One small file, no database
const LIMITS_KEY = 'critical/limits.json';
export async function saveLimits(env, all, now = Date.now()) {
  if (!Array.isArray(all) || !all.length || all.length > 20) return false;
  const l = all.map((x) => x && ID.test(x.id || '') && words(x.text, 240) ? { id: x.id, p: Number.isFinite(x.p) ? Math.max(0, Math.round(x.p)) : null, text: words(x.text, 240) } : null); if (l.includes(null)) return false;
  await save(env, LIMITS_KEY, { at: new Date(now).toISOString(), all: l }); return true;
}
export async function limitsApi(env) { return Response.json((env.REELS && await load(env, LIMITS_KEY)) || { at: null, all: [] }, { headers: { 'Cache-Control': 'no-store' } }); }
// the hourly limit check, started here because GitHub's own timer runs hours late (scripts/cf-limits.mjs)
export async function limitsTick(token, repo, now = Date.now(), fetchFn = fetch) {
  const m = new Date(now).getUTCMinutes(); if (!token || m < 50 || m > 51) return null;
  return (await fetchFn(`https://api.github.com/repos/${repo}/actions/workflows/upkeep.yml/dispatches`, { method: 'POST',
    headers: { Authorization: `Bearer ${token}`, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'Content-Type': 'application/json' }, body: JSON.stringify({ ref: 'main', inputs: { job: 'limits' } }), signal: AbortSignal.timeout(8000) })).status === 204;
}
