// Comment a word, get the page (client, 29 Dec 2026, from his reference 76; his yes came with "should we have approval guard in place?"). The films are listed in
// design/comment-gifts.json. A message goes out only when ALL of these hold: the film is ready there, the client approved its exact message in the app (kept in gift_ok; a new word,
// page or text in the file needs his yes again), sending is not switched off, and the comment is just the word. Once per comment and once per person per film.
// Instagram allows one private message per comment, within 7 days; it lands under Requests for people who don't follow us. So a comment's number is claimed in the
// database BEFORE anything is sent, and an unclear answer is never tried again. It reads the comments the app already keeps (src/comments.js, about every 30 minutes).
// The hourly number read on GitHub knocks on /api/gifts/send, never the upload timer; that log is public, so only counts leave there. Kept 28 days (the privacy page says 30): the comment's number, a scrambled
// mark of the person (deps.mark, cannot be turned back into who it is), the time, how it went. Never kept or logged: names, their words again, Instagram's answer. Test: scripts/qa/gifts-test.mjs
const IG = 'https://graph.instagram.com', DAY = 864e5, WINDOW = 6.5 * DAY, KEEP = 28 * 864e5, MAX = 15;   // per knock: two calls each, and a worker run may make 50
const EXTRA = new Set(['please', 'pls', 'plz', 'thanks', 'thank', 'you', 'thx', 'me', 'hi', 'hey', 'hello', 'send', 'the', 'link', 'code']);
// just the word (or its short form in also), in any case, with emoji, signs or a "please" around it. "My slider is broken" is a real comment: it waits for him in the Library
export function asks(text, words) {
  const w = String(text || '').toLowerCase().replace(/@[\w.]+/g, ' ').match(/[\p{L}\p{N}]+/gu) || [], x = new Set([].concat(words).map((y) => y.toLowerCase()));
  return w.length <= 6 && w.some((y) => x.has(y)) && w.every((y) => x.has(y) || EXTRA.has(y));
}
export const sigOf = (g) => JSON.stringify([g.reel, g.word, g.also || [], g.page, g.text]);   // what he saw when he said yes
export const AUTO = /sends? itself|automatic/i;   // Meta recommends saying so and our privacy page promises it
const bytes = (s) => new TextEncoder().encode(s).length;
// deps = { list: [gift], key(ch) -> { token } | null, posts(reel) -> [Instagram post number], mark(text) -> a scrambled mark, fetch, now }
export function gifts(env, deps) {
  const now = () => (deps.now ? deps.now() : Date.now()), iso = (t) => new Date(t).toISOString(), net = deps.fetch || fetch, ready = (deps.list || []).filter((g) => g && g.ready === true);
  async function store() {
    const db = env.DB; await db.prepare('CREATE TABLE IF NOT EXISTS comment_gift (id TEXT PRIMARY KEY, reel TEXT NOT NULL, at TEXT NOT NULL, state TEXT NOT NULL, code INTEGER, who TEXT, tries INTEGER NOT NULL DEFAULT 0)').run();
    await db.prepare('CREATE UNIQUE INDEX IF NOT EXISTS comment_gift_who ON comment_gift (who)').run();   // one person, one film, one message
    await db.prepare('CREATE TABLE IF NOT EXISTS gift_ok (reel TEXT PRIMARY KEY, sig TEXT NOT NULL, text TEXT, at TEXT NOT NULL)').run(); return db;   // the row "*" = everything switched off
  }
  const oks = async (db) => Object.fromEntries(((await db.prepare('SELECT * FROM gift_ok').all()).results || []).map((r) => [r.reel, r]));
  const yes = (g, o) => (o[g.reel] && o[g.reel].sig === sigOf(g) ? o[g.reel] : null);
  // -> 'ok' | 'later' (surely not sent, and it would fail for the next one too) | 'no' (surely not sent) | 'unclear'
  async function post(token, body) {
    let r, j; try { r = await net(IG + '/me/messages', { method: 'POST', headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' }, body: JSON.stringify(body), signal: AbortSignal.timeout(10000) }); j = await r.json(); } catch { return { how: 'unclear' }; }
    if (r.ok && j && !j.error) return { how: 'ok' };
    const code = Number(j && j.error && j.error.code) || r.status; if (r.status >= 500 || !(j && j.error)) return { how: 'unclear', code };
    return { how: [4, 10, 17, 32, 190, 200, 368, 613].includes(code) ? 'later' : 'no', code };   // limits, a key or a permission that fails: stop here, the comment stays open
  }
  // who wrote it, asked at this moment and only kept scrambled. null = Instagram would not say: nothing is sent, or the same person could get it twice
  async function person(token, id, reel) {
    try { const r = await net(`${IG}/${encodeURIComponent(id)}?fields=from`, { headers: { Authorization: 'Bearer ' + token }, signal: AbortSignal.timeout(10000) }), j = await r.json(); return r.ok && j.from && j.from.id ? await deps.mark(`gift|${reel}|${j.from.id}`) : null; } catch { return null; }
  }
  // also once a day from the app's own timer (src/worker.js), so nothing stays once no film is ready; the privacy page promises 30 days
  async function clean() { try { await env.DB.prepare('DELETE FROM comment_gift WHERE at < ?1').bind(iso(now() - KEEP)).run(); } catch { /* no table yet */ } }
  async function send() {
    const out = { films: 0, sent: 0, again: 0, refused: 0, unclear: 0, unknown: 0, stopped: 0 }; if (!env.DB) return out; const db = await store(); await clean(); if (!ready.length) return out;
    let left = MAX;
    for (const g of ready) {
      let o = await oks(db); if (o['*']) return out; if (!yes(g, o)) continue; out.films++;
      const key = await deps.key(g.ch), posts = await deps.posts(g.reel); if (!key) continue; const from = iso(now() - WINDOW), words = [g.word, ...(g.also || [])];
      for (const p of posts) {
        const l = ((await db.prepare("SELECT c.id, c.text FROM comment_row c LEFT JOIN comment_gift g ON g.id = c.id WHERE c.site = 'ig' AND c.post = ?1 AND c.ch = ?2 AND c.ours = 0 AND c.parent IS NULL AND c.at > ?3 AND (g.id IS NULL OR g.state = 'open') ORDER BY COALESCE(g.tries, 0), c.at LIMIT 300").bind(p, g.ch, from).all()).results || []).filter((c) => asks(c.text, words));
        for (const c of l) { if (left-- <= 0) return out;
          const ok = yes(g, o = await oks(db)); if (o['*'] || !ok) return out;   // he may switch it off or take his yes back at any moment
          const who = await person(key.token, c.id, g.reel), set = (state, code) => db.prepare('UPDATE comment_gift SET state = ?2, code = ?3 WHERE id = ?1').bind(c.id, state, code || null).run();
          await db.prepare("INSERT OR IGNORE INTO comment_gift (id, reel, at, state) VALUES (?1, ?2, ?3, 'open')").bind(c.id, g.reel, iso(now())).run();
          // not sent for sure: open again, behind the others; after enough tries it is refused, so one bad comment never holds up the rest
          const back = async (max, code) => { await db.prepare("UPDATE comment_gift SET tries = tries + 1, who = NULL, code = ?3, state = CASE WHEN tries + 1 >= ?2 THEN 'refused' ELSE 'open' END WHERE id = ?1 AND state IN ('open', 'sending')").bind(c.id, max, code || null).run(); };
          if (!who) { out.unknown++; await back(5); continue; }
          if (!(await db.prepare("UPDATE OR IGNORE comment_gift SET state = 'sending', who = ?2 WHERE id = ?1 AND state = 'open'").bind(c.id, who).run()).meta.changes) {   // the same person a second time, or another knock has this comment
            if ((await db.prepare("UPDATE comment_gift SET state = 'again' WHERE id = ?1 AND state = 'open'").bind(c.id).run()).meta.changes) out.again++; continue; }
          const a = await post(key.token, { recipient: { comment_id: c.id }, message: { text: ok.text } });
          if (a.how === 'later') { await back(a.code === 10 || a.code === 200 ? 2 : 1e6, a.code); out.stopped = a.code; return out; }
          if (a.how === 'ok') { out.sent++; await set('sent'); } else { out[a.how === 'no' ? 'refused' : 'unclear']++; await set(a.how === 'no' ? 'refused' : 'unclear', a.code); } } } }
    return out;
  }
  // for the app: every film that is ready, the message he approves (his own words once he changed them), and how many got it
  async function list() {
    const db = await store(), o = await oks(db), n = {}; for (const r of (await db.prepare('SELECT reel, state, COUNT(*) AS n FROM comment_gift GROUP BY reel, state').all()).results || []) (n[r.reel] ||= {})[r.state] = r.n;
    return { off: !!o['*'], gifts: ready.map((g) => { const k = yes(g, o), c = n[g.reel] || {}; return { reel: g.reel, ch: g.ch, word: g.word, test: g.test === true, page: g.page, text: k ? k.text : g.text, sig: sigOf(g), approved: k ? k.at : null, changed: !!o[g.reel] && !k, sent: c.sent || 0, failed: (c.refused || 0) + (c.unclear || 0) }; }) };
  }
  async function api(request, p) {
    const json = (x, status = 200) => new Response(JSON.stringify(x), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } }), no = (error, why, s = 400) => json({ error, why }, s);
    if (!env.DB) return no('no-database', 'The app has no database right now.', 503);
    try {
      if (request.method === 'GET') return p === '/api/gifts' ? json(await list()) : no('not-found', '', 404);
      if (request.method !== 'POST' || !request.headers.get('X-Requested-With')) return no('not-found', '', 404);
      if (p === '/api/gifts/send') return json({ ok: true, ...(await send()) });
      const b = (await request.json().catch(() => null)) || {}, db = await store(), del = (r) => db.prepare('DELETE FROM gift_ok WHERE reel = ?1').bind(r).run(), put = (r, s, t) => db.prepare('INSERT INTO gift_ok (reel, sig, text, at) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(reel) DO UPDATE SET sig = ?2, text = ?3, at = ?4').bind(r, s, t, iso(now())).run();
      if (p === '/api/gifts/switch') { if (typeof b.off !== 'boolean') return no('bad', 'off is true or false'); b.off ? await put('*', 'off', null) : await del('*'); return json(await list()); }
      if (p === '/api/gifts/ok') { const g = ready.find((x) => x.reel === b.reel); if (!g) return no('unknown', 'This film sends no message.', 404);
        if (b.ok === false) { await del(g.reel); return json(await list()); }
        const text = String(b.text || '').trim(); if (b.ok !== true || b.sig !== sigOf(g)) return no('changed', 'The message changed while it was open. Read it again.', 409);
        if (!text.includes(g.page)) return no('no-link', 'The link to the page is missing from the message.'); if (!AUTO.test(text)) return no('no-automatic', 'Keep the line that says the message sends itself.'); if (bytes(text) > 1000) return no('too-long', 'The message is too long for Instagram.');
        await put(g.reel, b.sig, text); return json(await list()); }
      return no('not-found', '', 404);
    } catch { return no('failed', 'That did not work. Try again.', 500); }
  }
  return { send, list, api, clean };
}
