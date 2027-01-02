// The studio's summary, a morning and an evening entry a day, all in one place (client, 2 Jan 2027: "a crisp outline of what you're doing on day-to-day basis, a flat summary of things in one place in the
// application"). The look: templates/studio/index.html "SUMMARY". The repository is public, so the texts never go into it: an entry arrives in the locked box of src/linkedin.js
// ({ daily: true, day, part, sections: [{ h, l: [] }] }), sent by scripts/daily-load.mjs; the same day and part again replaces it. Short on purpose: an entry that is too long is refused, not cut.
// Read only when he opens it; his own sign-in only (worker.js). Test: scripts/qa/daily-test.mjs
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const no = (code, why, s = 400) => json({ error: code, why }, s), READY = new WeakSet();
export const MAX_LINES = 16, MAX_CHARS = 220, MAX_HEADS = 7, KEEP_DAYS = 60;
export function problemOf(m) {
  const s = Array.isArray(m.sections) ? m.sections : [], n = s.reduce((k, x) => k + ((x && x.l) || []).length, 0);
  if (!/^\d{4}-\d\d-\d\d$/.test(String(m.day || '')) || Number.isNaN(Date.parse(m.day))) return 'The entry has no day.'; if (!['morning', 'evening'].includes(m.part)) return 'An entry is a morning or an evening one.';
  if (!n) return 'The entry has no lines.'; if (n > MAX_LINES) return `${n} lines: at most ${MAX_LINES}, so he can read it at a glance.`; if (s.length > MAX_HEADS) return `At most ${MAX_HEADS} headings.`;
  for (const x of s) { if (String(x.h || '').length > 40) return 'A heading is longer than 40 characters.'; if (!x.l.length) return 'A heading has no line under it.'; for (const t of x.l) if (typeof t !== 'string' || !t.trim() || t.length > MAX_CHARS) return `A line is empty or longer than ${MAX_CHARS} characters.`; }
  return '';
}
export function daily(env, deps = {}) {   // deps = { now }
  const now = () => (deps.now ? deps.now() : Date.now());
  async function dbOf() { if (!READY.has(env.DB)) { await env.DB.prepare('CREATE TABLE IF NOT EXISTS daily_sum (k TEXT PRIMARY KEY, body TEXT NOT NULL, upd TEXT NOT NULL)').run(); READY.add(env.DB); } return env.DB; }   // k = "2027-01-02 2": 1 morning, 2 evening
  const of = (r) => ({ day: r.k.slice(0, 10), part: r.k.endsWith('2') ? 'evening' : 'morning', at: r.upd });
  async function last() { const r = await (await dbOf()).prepare('SELECT k, upd FROM daily_sum ORDER BY k DESC LIMIT 1').first(); return r ? of(r) : null; }   // one row, for the line on Today
  async function load(m) {
    const why = problemOf(m); if (why && m.remove !== true) return no('entry', why); const db = await dbOf(), k = `${m.day} ${m.part === 'evening' ? 2 : 1}`;
    if (m.remove === true) { const r = await db.prepare('DELETE FROM daily_sum WHERE k = ?1').bind(k).run(); return json({ ok: true, removed: !!(r.meta && r.meta.changes) }); }
    await db.prepare('INSERT INTO daily_sum (k, body, upd) VALUES (?1, ?2, ?3) ON CONFLICT(k) DO UPDATE SET body = excluded.body, upd = excluded.upd').bind(k, JSON.stringify(m.sections.map((x) => ({ h: String(x.h || '').trim(), l: x.l.map((t) => t.trim()) }))), new Date(now()).toISOString()).run();
    await db.prepare('DELETE FROM daily_sum WHERE k < ?1').bind(new Date(now() - KEEP_DAYS * 864e5).toISOString().slice(0, 10)).run(); return json({ ok: true, version: m.part });   // the answer goes to a public log: no word of it
  }
  async function api(request, p) {
    try { if (!env.DB) return no('unavailable', 'The summary could not load right now.', 503); if (request.method !== 'GET') return no('forbidden', 'Not allowed.', 403); if (p !== '/api/daily') return no('not-found', 'Not found.', 404);
      const l = (await (await dbOf()).prepare('SELECT k, body, upd FROM daily_sum ORDER BY k DESC LIMIT 60').all()).results || []; return json({ items: l.map((r) => ({ ...of(r), sections: JSON.parse(r.body) })) });
    } catch { return no('unavailable', 'The summary could not load right now.', 503); }
  }
  return { api, load, last };
}
