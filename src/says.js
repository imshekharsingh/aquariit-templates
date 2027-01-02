// The day's three comments he posts BY HAND from @webin20sec under other channels' reels (client, 31 Dec 2026: "give me the comment to add ... put it in our app for me to follow as a daily ritual").
// THE APP NEVER COMMENTS, LIKES OR FOLLOWS: it shows the reel's link and the words, he copies, posts and taps Done. The look: templates/studio/index.html "SAYS".
// The repository is public, so names, links and words never go into it: they arrive in the locked box of src/linkedin.js ({ says: true, day, items: [{ id, who, title, url, text }] }), sent by
// scripts/says-load.mjs. Only the day's own set is shown; an undone one is gone the next day, because a late comment is read by nobody. Test: scripts/qa/says-test.mjs
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const no = (code, why, s = 400) => json({ error: code, why }, s), ID = /^[a-z0-9][a-z0-9-]{1,40}$/, DAY = /^\d{4}-\d\d-\d\d$/, URL_OK = /^https:\/\/www\.instagram\.com\/(?:reel|p)\/[\w-]{5,20}\/$/, KEEP = 40 * 864e5, READY = new WeakSet();
export const MAX_ITEMS = 5, MAX_SAY = 600;
export function says(env, deps = {}) {   // deps = { now, follows: () => today's accounts to follow (src/follows.js day), daily: () => the newest summary's day and part (src/daily.js last), linkedin: () => his posts due today (src/linkedin.js due) }
  const now = () => (deps.now ? deps.now() : Date.now()), today = () => new Date(now() + 198e5).toISOString().slice(0, 10);   // his day, IST
  async function dbOf() { if (!READY.has(env.DB)) { await env.DB.prepare('CREATE TABLE IF NOT EXISTS say (id TEXT PRIMARY KEY, day TEXT NOT NULL, n INTEGER NOT NULL, who TEXT NOT NULL, title TEXT, url TEXT NOT NULL, text TEXT NOT NULL, done TEXT)').run(); await env.DB.prepare('CREATE INDEX IF NOT EXISTS say_day ON say (day)').run(); READY.add(env.DB); } return env.DB; }
  async function list() {
    const l = (await (await dbOf()).prepare('SELECT id, who, title, url, text, done FROM say WHERE day = ?1 ORDER BY n').bind(today()).all()).results || [];
    let f = []; try { f = deps.follows ? await deps.follows() : []; } catch { /* the comments still show */ }
    let d = null; try { d = deps.daily ? await deps.daily() : null; } catch { /* only the line to the summary is missing */ }
    let li = []; try { li = deps.linkedin ? await deps.linkedin() : []; } catch { /* only its line is missing */ }
    return json({ day: today(), items: l.map((r) => ({ ...r, done: !!r.done })), follows: f, daily: d, linkedin: li });
  }
  async function done(b) {
    const id = String(b.id || ''); if (!ID.test(id)) return no('bad-request', 'Which comment?');
    const r = await (await dbOf()).prepare('UPDATE say SET done = ?2 WHERE id = ?1').bind(id, b.undo ? null : new Date(now()).toISOString()).run();
    return r.meta && r.meta.changes ? json({ ok: true }) : no('not-found', 'That comment is no longer there.', 404);
  }
  // m = the opened box. The answer goes to a public log: counts only. The same day again replaces what he hasn't posted yet
  async function load(m) {
    const l = Array.isArray(m.items) ? m.items : []; if (!DAY.test(String(m.day || ''))) return no('day', 'The set has no day.'); if (!l.length || l.length > MAX_ITEMS) return no('items', 'One to five comments a day.');
    if (new Set(l.map((x) => x.id)).size !== l.length) return no('id', 'Two comments share an id.');
    for (const x of l) { if (!ID.test(String(x.id || ''))) return no('id', 'A comment has no usable id.'); if (!URL_OK.test(String(x.url || ''))) return no('url', 'A link is not an Instagram post.'); if (!String(x.who || '').trim()) return no('who', 'A comment has no channel.'); const t = String(x.text || ''); if (!t.trim() || t.length > MAX_SAY) return no('text', 'A comment is empty or too long.'); }
    const db = await dbOf();
    await db.batch([db.prepare('DELETE FROM say WHERE day < ?1').bind(new Date(now() - KEEP).toISOString().slice(0, 10)), db.prepare('DELETE FROM say WHERE day = ?1 AND done IS NULL').bind(m.day),
      ...l.map((x, i) => db.prepare('INSERT INTO say (id, day, n, who, title, url, text) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7) ON CONFLICT(id) DO NOTHING').bind(x.id, m.day, i, String(x.who).trim().slice(0, 60), String(x.title || '').slice(0, 120) || null, x.url, String(x.text)))]);
    const c = await db.prepare('SELECT COUNT(*) AS n, COUNT(done) AS d FROM say').first(); return json({ ok: true, version: m.day, posted: `${c.d} of ${c.n} posted so far` });
  }
  // the caller has already checked the sign-in (the client's own account)
  async function api(request, p) {
    try {
      if (!env.DB) return no('unavailable', 'The comments could not load right now.', 503);
      if (request.method === 'GET') return p === '/api/says' ? await list() : no('not-found', 'Not found.', 404);
      if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return no('forbidden', 'Not allowed.', 403);
      if (p === '/api/says/done') { const b = await request.json().catch(() => null); return b && typeof b === 'object' ? await done(b) : no('bad-request', 'Nothing was sent.'); }
      return no('not-found', 'Not found.', 404);
    } catch { return no('unavailable', 'The comments could not load right now.', 503); }
  }
  return { api, load };
}
