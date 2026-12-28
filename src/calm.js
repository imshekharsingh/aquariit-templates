// Calmer messages to the studio's threads (client, 24 Dec 2026: "Next wednesday onwards we have to keep it in moderation"). From CALM_FROM an approval wakes nobody
// (the uploader reads it anyway), and "Not fit", notes, references and answers wait until he has been quiet for 10 minutes: then one message goes to one thread.
// At once, always: a reel sent back within 2 hours of its time, a red card, and "Ask Claude to draft". re.toggle joins on 4 Jan (its pieces go up every two hours).
// His answer itself is saved and counts at once; only the message to a thread waits. Off again: CALM_FROM '9999-12-31'. Test: scripts/qa/calm-test.mjs
export const CALM_FROM = '2026-12-30T00:00:00+05:30', TOGGLE_FROM = '2027-01-04T00:00:00+05:30', QUIET = 10 * 60e3, LONGEST = 30 * 60e3, SOON = 2 * 3600e3;
export const calm = (ch, now) => now >= Date.parse(ch === 'toggle' ? TOGGLE_FROM : CALM_FROM);
// due "YYYY-MM-DD", "HH:MM" in IST: a reel this close to its time can't wait
export const soon = (day, time, now) => { const t = Date.parse(`${day}T${time || '14:00'}:00+05:30`); return Number.isFinite(t) && t - now < SOON && now - t < 864e5; };
const DDL = 'CREATE TABLE IF NOT EXISTS wake_wait (k TEXT PRIMARY KEY, box TEXT NOT NULL, text TEXT NOT NULL, at TEXT NOT NULL)';
let ready = false; const table = async (db) => { if (!ready) { await db.prepare(DDL).run(); ready = true; } return db; };
export const forget = () => { ready = false; };   // tests: a new database
// the newest word on the same thing replaces the one still waiting
export async function hold(db, k, box, text, now) { await (await table(db)).prepare('INSERT INTO wake_wait (k, box, text, at) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(k) DO UPDATE SET box = ?2, text = ?3, at = ?4').bind(k, box, text.slice(0, 900), new Date(now).toISOString()).run(); return true; }
// -> true = it was still waiting, so nobody has heard of it
export async function drop(db, k) { const r = await (await table(db)).prepare('DELETE FROM wake_wait WHERE k = ?1').bind(k).run(); return !!(r.meta && r.meta.changes); }
// every 2 minutes, from the app's timer. send(box, text) -> true when GitHub took it; what it did not take stays for the next look
export async function calmTick(db, now, send) {
  const { results } = await (await table(db)).prepare('SELECT k, box, text, at FROM wake_wait ORDER BY at LIMIT 100').all(), by = {}; let n = 0;
  for (const r of results || []) (by[r.box] ||= []).push(r);
  for (const [box, l] of Object.entries(by)) {
    if (now - Date.parse(l[l.length - 1].at) < QUIET && now - Date.parse(l[0].at) < LONGEST) continue;
    if (!(await send(box, l.map((r) => r.text)))) continue;
    await db.batch(l.map((r) => db.prepare('DELETE FROM wake_wait WHERE k = ?1 AND at = ?2').bind(r.k, r.at))); n += l.length;   // a newer word on it stays
  }
  return n;
}
