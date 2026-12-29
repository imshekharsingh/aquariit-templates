// Instagram numbers four times a day (client, 24 Dec 2026: "fetches of the numbers ... morning around 6 a.m, then 12 p.m, then 18 p.m"): the Worker's 2-minute
// timer starts the "Instagram collect" workflow at each slot, because GitHub's own schedule started the 10:53 read at 17:59 and 18:08. Read-only.
// The first slot reads every post and keeps the day's follower snapshot (it is done before the 06:00 morning audit looks); the others refresh the latest 50.
// One start per slot. A read that has not arrived 15 minutes later (GitHub keeps one waiting run per group, so it can be dropped) is started again, 3 starts at most.
export const READ_SLOTS = [['05:45', 'full'], ['12:00', 'numbers'], ['18:00', 'numbers'], ['23:00', 'numbers']];
const FIRST = Date.parse('2026-12-26T05:30:00+05:30');   // the database was near its daily read limit on 25 Dec
const IST = 5.5 * 36e5, OPEN = 2 * 36e5, AGAIN = 15 * 6e4, STARTS = 3;

// the slot that is open now, or null: { key, kind, start }
export function readSlot(now) {
  const day = new Date(now + IST).toISOString().slice(0, 10);
  for (const [at, kind] of READ_SLOTS) { const start = Date.parse(`${day}T${at}:00+05:30`); if (now >= start && now < start + OPEN) return { key: `${day} ${at}`, kind, start }; }
  return null;
}
// row = { at (ms of the last start), tries, ok }, lastRead = ms of the newest finished read
export function readDue(now, slot, row, lastRead) {
  if (!slot || lastRead >= slot.start) return false;
  if (!row) return true;
  if (row.tries >= STARTS) return false;
  return row.ok ? now - row.at >= AGAIN : true;
}
export async function numbersTick(db, token, repo, now = Date.now(), fetchFn = fetch) {
  if (now < FIRST) return null;
  const slot = readSlot(now); if (!slot || !db || !token) return null;
  await db.batch([db.prepare('CREATE TABLE IF NOT EXISTS num_starts (slot TEXT PRIMARY KEY, at INTEGER NOT NULL, tries INTEGER NOT NULL, ok INTEGER NOT NULL)'), db.prepare(READS_SQL)]);
  const row = await db.prepare('SELECT at, tries, ok FROM num_starts WHERE slot = ?1').bind(slot.key).first();
  const last = await db.prepare('SELECT MAX(at) AS at FROM ig_reads').first();
  if (!readDue(now, slot, row, Date.parse((last && last.at) || '') || 0)) return null;
  // claimed before the call: two timers at the same moment start it once
  const got = row ? await db.prepare('UPDATE num_starts SET at = ?2, tries = tries + 1, ok = 1 WHERE slot = ?1 AND tries = ?3').bind(slot.key, now, row.tries).run()
    : await db.prepare('INSERT OR IGNORE INTO num_starts (slot, at, tries, ok) VALUES (?1, ?2, 1, 1)').bind(slot.key, now).run();
  if (!(got.meta && got.meta.changes)) return null;
  let ok = false;
  try { const r = await fetchFn(`https://api.github.com/repos/${repo}/actions/workflows/ig-collect.yml/dispatches`, { method: 'POST',
    headers: { Authorization: `Bearer ${token}`, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'Content-Type': 'application/json' }, body: JSON.stringify({ ref: 'main', inputs: { read: slot.kind } }), signal: AbortSignal.timeout(8000) }); ok = r.status === 204; } catch { /* the next tick tries again */ }
  if (!ok) await db.prepare('UPDATE num_starts SET ok = 0 WHERE slot = ?1').bind(slot.key).run();
  return { slot: slot.key, ok };
}
// The reels of the last two days, once an hour through the day (client yes, 26 Dec 2026), between the full reads. One start per hour, not repeated: the next hour
// brings the next one. Costs about 13 short GitHub runs and a few thousand database rows a day (design/handoff-log.md).
export const RECENT = { on: true, first: 8, last: 22, minute: 30, not: [12, 18] };
export function recentSlot(now, c = RECENT) {
  const t = new Date(now + IST), h = t.getUTCHours(), m = t.getUTCMinutes();
  return h >= c.first && h <= c.last && !c.not.includes(h) && m >= c.minute && m < c.minute + 20 ? `${t.toISOString().slice(0, 10)} recent ${String(h).padStart(2, '0')}` : null;
}
export async function recentTick(db, token, repo, now = Date.now(), fetchFn = fetch, c = RECENT) {
  const key = c.on ? recentSlot(now, c) : null; if (!key || !db || !token) return null;
  await db.prepare('CREATE TABLE IF NOT EXISTS num_starts (slot TEXT PRIMARY KEY, at INTEGER NOT NULL, tries INTEGER NOT NULL, ok INTEGER NOT NULL)').run();
  const got = await db.prepare('INSERT OR IGNORE INTO num_starts (slot, at, tries, ok) VALUES (?1, ?2, 1, 1)').bind(key, now).run(); if (!(got.meta && got.meta.changes)) return null;
  let ok = false; try { const r = await fetchFn(`https://api.github.com/repos/${repo}/actions/workflows/ig-collect.yml/dispatches`, { method: 'POST',
    headers: { Authorization: `Bearer ${token}`, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'Content-Type': 'application/json' }, body: JSON.stringify({ ref: 'main', inputs: { read: 'recent' } }), signal: AbortSignal.timeout(8000) }); ok = r.status === 204; } catch { /* the next hour */ }
  if (!ok) await db.prepare('UPDATE num_starts SET ok = 0 WHERE slot = ?1').bind(key).run();
  return { slot: key, ok };
}
// when each account's numbers were last read (a post check, 5 posts, does not count)
export const READS_SQL = 'CREATE TABLE IF NOT EXISTS ig_reads (username TEXT PRIMARY KEY, at TEXT NOT NULL, posts INTEGER)';

// The older web reel of the day for YouTube Shorts at 9:07 AM (25 Dec 2026): GitHub's own schedule came 7 hours late, and after 12:00 the day is skipped.
// Tried again every 20 minutes until 11:30, 3 starts at most, until one of the queue is up today. scripts/yt-backlog.mjs never uploads two on one day.
export async function backlogTick(db, token, repo, backlog, now = Date.now(), fetchFn = fetch) {
  const day = new Date(now + IST).toISOString().slice(0, 10), start = Date.parse(`${day}T09:07:00+05:30`), q = (backlog && backlog.reels) || [];
  if (!db || !token || !backlog || !backlog.on || !q.length || (backlog.from && day < backlog.from) || now < start || now > Date.parse(`${day}T11:30:00+05:30`)) return null;
  await db.batch([db.prepare('CREATE TABLE IF NOT EXISTS num_starts (slot TEXT PRIMARY KEY, at INTEGER NOT NULL, tries INTEGER NOT NULL, ok INTEGER NOT NULL)'), db.prepare('CREATE TABLE IF NOT EXISTS shorts_post (key TEXT PRIMARY KEY, at TEXT NOT NULL, url TEXT)')]);
  const { results } = await db.prepare('SELECT key, at FROM shorts_post').all(), up = Object.fromEntries((results || []).map((r) => [r.key, Date.parse(r.at)]));
  if (q.every((r) => up[r]) || q.some((r) => up[r] >= Date.parse(`${day}T00:00:00+05:30`))) return null;
  const key = `${day} shorts`, row = await db.prepare('SELECT at, tries, ok FROM num_starts WHERE slot = ?1').bind(key).first();
  if (row && (row.tries >= STARTS || (row.ok && now - row.at < 20 * 6e4))) return null;
  const got = row ? await db.prepare('UPDATE num_starts SET at = ?2, tries = tries + 1, ok = 1 WHERE slot = ?1 AND tries = ?3').bind(key, now, row.tries).run()
    : await db.prepare('INSERT OR IGNORE INTO num_starts (slot, at, tries, ok) VALUES (?1, ?2, 1, 1)').bind(key, now).run();
  if (!(got.meta && got.meta.changes)) return null;
  let ok = false;
  try { ok = (await fetchFn(`https://api.github.com/repos/${repo}/actions/workflows/yt-backlog.yml/dispatches`, { method: 'POST',
    headers: { Authorization: `Bearer ${token}`, Accept: 'application/vnd.github+json', 'User-Agent': 'studio-app', 'Content-Type': 'application/json' }, body: JSON.stringify({ ref: 'main', inputs: { dry: '0' } }), signal: AbortSignal.timeout(8000) })).status === 204; } catch { /* the next tick tries again */ }
  if (!ok) await db.prepare('UPDATE num_starts SET ok = 0 WHERE slot = ?1').bind(key).run();
  return { slot: key, ok };
}
