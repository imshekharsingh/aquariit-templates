// The accounts worth following from each channel, all in one place (client, 1 Jan 2027: "Consolidate accounts to follow from each of my channels and put them in one place in app").
// THE APP NEVER FOLLOWS, LIKES OR COMMENTS: it opens the profile on Instagram, he follows by hand and taps Done. The look: templates/studio/index.html "FOLLOWS".
// The repository is public, so names and reasons never go into it: they arrive in the locked box of src/linkedin.js ({ follows: true, items: [{ ch, name, why, n }] }), sent by
// scripts/follows-load.mjs. A new list replaces every account he hasn't followed yet; followed ones stay, and one that already stood behind the bell keeps its place there. Read only when he opens the page. Test: scripts/qa/follows-test.mjs
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const no = (code, why, s = 400) => json({ error: code, why }, s), CHS = ['web', 'tech', 'c3', 'story', 'toggle', 'aquarii'], NAME = /^[a-z0-9._]{1,30}$/, READY = new WeakSet();
export const MAX_FOLLOWS = 120, PER_DAY = 2;
export function follows(env, deps = {}) {   // deps = { now }
  const iso = () => new Date(deps.now ? deps.now() : Date.now()).toISOString();
  async function dbOf() { if (!READY.has(env.DB)) { await env.DB.prepare('CREATE TABLE IF NOT EXISTS follow_acc (ch TEXT NOT NULL, name TEXT NOT NULL, why TEXT, n INTEGER, ord INTEGER NOT NULL, done TEXT, day TEXT, PRIMARY KEY (ch, name))').run();
    try { await env.DB.prepare('SELECT day FROM follow_acc LIMIT 1').first(); } catch { await env.DB.prepare('ALTER TABLE follow_acc ADD COLUMN day TEXT').run(); } READY.add(env.DB); } return env.DB; }
  async function list() { const l = (await (await dbOf()).prepare('SELECT ch, name, why, n, done FROM follow_acc ORDER BY ord, name').all()).results || []; return json({ items: l.map((r) => ({ ...r, done: !!r.done })) }); }
  // the line behind the bell (client 1 Jan 2027: "Let's have couple ... and if I don't follow those and mark done, keep the list growing, that's fine by me"): each day (IST) two more join, both from one channel,
  // the next channel the next day. What he hasn't done stays; a tick stays for its day. `day` = when an account joined; days nobody opened the app are caught up. Together per channel, so he switches account as little as possible
  async function day() {
    const t = (deps.now ? deps.now() : Date.now()) + 198e5, dn = Math.floor(t / 864e5), iday = (k) => new Date(k * 864e5).toISOString().slice(0, 10), start = new Date(dn * 864e5 - 198e5).toISOString(), db = await dbOf();
    const l = (await db.prepare('SELECT ch, name, why, n, done, day FROM follow_acc ORDER BY ord, name').all()).results || [], joined = l.filter((r) => r.day).sort((a, b) => (a.day < b.day ? 1 : -1)), last = joined[0], put = [];
    let at = last ? CHS.indexOf(last.ch) : -1;
    for (let k = last ? Math.round(Date.parse(last.day) / 864e5) + 1 : dn; k <= dn; k++) for (let c = 0, need = PER_DAY; c < CHS.length && need; c++) { const ch = CHS[(at + 1) % CHS.length]; at++; for (const r of l.filter((x) => x.ch === ch && !x.day && !x.done).slice(0, need)) { r.day = iday(k); put.push(r); need--; } }
    if (put.length) await db.batch(put.map((r) => db.prepare('UPDATE follow_acc SET day = ?3 WHERE ch = ?1 AND name = ?2 AND day IS NULL').bind(r.ch, r.name, r.day)));
    return CHS.flatMap((c) => l.filter((r) => r.ch === c && r.day && (!r.done || r.done >= start))).map(({ day: _, ...r }) => ({ ...r, done: !!r.done }));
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
    await db.batch([db.prepare("DELETE FROM follow_acc WHERE done IS NULL AND ch || ' ' || name NOT IN (SELECT value FROM json_each(?1))").bind(JSON.stringify(l.map((x) => x.ch + ' ' + x.name))),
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
