// The accounts worth following from each channel, all in one place (client, 1 Jan 2027: "Consolidate accounts to follow from each of my channels and put them in one place in app").
// THE APP NEVER FOLLOWS, LIKES OR COMMENTS: it opens the profile on Instagram, he follows by hand and taps Done. The look: templates/studio/index.html "FOLLOWS".
// The repository is public, so names and reasons never go into it: they arrive in the locked box of src/linkedin.js ({ follows: true, items: [{ ch, name, why, n }] }), sent by
// scripts/follows-load.mjs. A new list replaces every account he hasn't followed yet; followed ones stay. Read only when he opens the page. Test: scripts/qa/follows-test.mjs
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const no = (code, why, s = 400) => json({ error: code, why }, s), CHS = ['web', 'tech', 'c3', 'story', 'toggle', 'aquarii'], NAME = /^[a-z0-9._]{1,30}$/, READY = new WeakSet();
export const MAX_FOLLOWS = 120, PER_DAY = 5;
export function follows(env, deps = {}) {   // deps = { now }
  const iso = () => new Date(deps.now ? deps.now() : Date.now()).toISOString();
  async function dbOf() { if (!READY.has(env.DB)) { await env.DB.prepare('CREATE TABLE IF NOT EXISTS follow_acc (ch TEXT NOT NULL, name TEXT NOT NULL, why TEXT, n INTEGER, ord INTEGER NOT NULL, done TEXT, PRIMARY KEY (ch, name))').run(); READY.add(env.DB); } return env.DB; }
  async function list() { const l = (await (await dbOf()).prepare('SELECT ch, name, why, n, done FROM follow_acc ORDER BY ord, name').all()).results || []; return json({ items: l.map((r) => ({ ...r, done: !!r.done })) }); }
  // the day's few for the card on Today, all from ONE channel (he switches account once): the channel he already followed from today, else each day the next channel that still has some. The day is his, IST
  async function day() {
    const t = (deps.now ? deps.now() : Date.now()) + 198e5, start = new Date(Math.floor(t / 864e5) * 864e5 - 198e5).toISOString();
    const l = (await (await dbOf()).prepare('SELECT ch, name, why, n, done FROM follow_acc WHERE done IS NULL OR done >= ?1 ORDER BY ord, name').bind(start).all()).results || [];
    const did = l.filter((r) => r.done), cs = CHS.filter((c) => l.some((r) => r.ch === c)); if (!cs.length) return [];
    const ch = did.length ? did.sort((a, b) => (a.done < b.done ? -1 : 1))[0].ch : cs[Math.floor(t / 864e5) % cs.length], mine = l.filter((r) => r.ch === ch);
    const keep = new Set([...mine.filter((r) => r.done), ...mine.filter((r) => !r.done)].slice(0, PER_DAY)); return mine.filter((r) => keep.has(r)).map((r) => ({ ...r, done: !!r.done }));
  }
  async function done(b) {
    const ch = String(b.ch || ''), name = String(b.name || ''); if (!CHS.includes(ch) || !NAME.test(name)) return no('bad-request', 'Which account?');
    const r = await (await dbOf()).prepare('UPDATE follow_acc SET done = ?3 WHERE ch = ?1 AND name = ?2').bind(ch, name, b.undo ? null : iso()).run();
    return r.meta && r.meta.changes ? json({ ok: true }) : no('not-found', 'That account is no longer on the list.', 404);
  }
  // m = the opened box. The answer goes to a public log: counts only
  async function load(m) {
    const l = Array.isArray(m.items) ? m.items : []; if (!l.length || l.length > MAX_FOLLOWS) return no('items', `One to ${MAX_FOLLOWS} accounts.`);
    if (new Set(l.map((x) => x.ch + ' ' + x.name)).size !== l.length) return no('twice', 'An account stands twice under one channel.');
    for (const x of l) { if (!CHS.includes(x.ch)) return no('ch', 'An account has no channel of ours.'); if (!NAME.test(String(x.name || ''))) return no('name', 'A name is not an Instagram name.'); if (!String(x.why || '').trim()) return no('why', 'An account has no reason.'); if (x.n != null && !(Number.isInteger(x.n) && x.n >= 0)) return no('n', 'A follower count is not a number.'); }
    const db = await dbOf();
    await db.batch([db.prepare('DELETE FROM follow_acc WHERE done IS NULL'),
      ...l.map((x, i) => db.prepare('INSERT INTO follow_acc (ch, name, why, n, ord) VALUES (?1, ?2, ?3, ?4, ?5) ON CONFLICT(ch, name) DO UPDATE SET why = excluded.why, n = excluded.n, ord = excluded.ord').bind(x.ch, x.name, String(x.why).trim().slice(0, 90), x.n ?? null, i))]);
    const c = await db.prepare('SELECT COUNT(*) AS n, COUNT(done) AS d FROM follow_acc').first(); return json({ ok: true, version: 'follows', posted: `${c.d} of ${c.n} followed so far` });
  }
  // the caller has already checked the sign-in (the client's own account)
  async function api(request, p) {
    try {
      if (!env.DB) return no('unavailable', 'The list could not load right now.', 503);
      if (request.method === 'GET') return p === '/api/follows' ? await list() : no('not-found', 'Not found.', 404);
      if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return no('forbidden', 'Not allowed.', 403);
      if (p === '/api/follows/done') { const b = await request.json().catch(() => null); return b && typeof b === 'object' ? await done(b) : no('bad-request', 'Nothing was sent.'); }
      return no('not-found', 'Not found.', 404);
    } catch { return no('unavailable', 'The list could not load right now.', 503); }
  }
  return { api, load, day };
}
