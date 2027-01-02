// His LinkedIn posts, ready to publish BY HAND (client 31 Dec 2026: "How'd you put it in app and the image for it to be used"; the look: templates/studio/index.html "LINKEDIN").
// THE APP NEVER POSTS, SIGNS IN OR TALKS TO LINKEDIN: its rules don't allow apps to automate posting. The app holds the words and the picture until he has posted them himself.
// The repository is public, so words and pictures never go into it: a post arrives as one locked box (the lock of src/comments.js; made and sent by scripts/linkedin-load.mjs, carried by
// .github/workflows/linkedin.yml), the words live in li_post, the picture in the private store as c/li/<id>-<version>.png. Read only when he opens the Calendar: a handful of rows a day.
// A box, opened: 4 bytes = the length of the words (big-endian), the words as JSON { id, version, account, suggestedAt, text, firstComment, altText, imageSha256 } or { id, remove: true }, then the PNG.
// Loading the same id again replaces it, unless he has marked it Posted or Scheduled. account = personal | aquarii, nothing else. The client's own sign-in only (worker.js). Test: scripts/qa/linkedin-test.mjs
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const no = (code, why, s = 400) => json({ error: code, why }, s), ID = /^[a-z0-9][a-z0-9-]{1,40}$/, VER = /^[a-z0-9]{4,40}$/, MAX = 12 * 1048576, KEEP = 30 * 864e5;
export const MAX_TEXT = 3000, MAX_COMMENT = 1250;   // LinkedIn's own limits for a post and a comment
const PNG = [137, 80, 78, 71, 13, 10, 26, 10], READY = new WeakSet(), ACCOUNTS = ['personal', 'aquarii'], SCHED = 'He has scheduled this one on LinkedIn: nothing was changed. He has to change it there, then tap Undo in the app.';
export const picKey = (id, ver) => `c/li/${id}-${ver}.png`;
export function linkedin(env, deps) {   // deps = { box: { pub(), open(bytes) -> bytes }, says(m), follows(m), story(m, pic), pages(m, pic), daily(m), now }
  const iso = () => new Date(deps.now ? deps.now() : Date.now()).toISOString();
  async function dbOf() { if (!READY.has(env.DB)) { await env.DB.prepare('CREATE TABLE IF NOT EXISTS li_post (id TEXT PRIMARY KEY, ver TEXT NOT NULL, at TEXT NOT NULL, account TEXT, text TEXT NOT NULL, comment TEXT, alt TEXT, pic INTEGER NOT NULL DEFAULT 0, posted TEXT, upd TEXT NOT NULL, sched TEXT)').run(); try { await env.DB.prepare('ALTER TABLE li_post ADD COLUMN sched TEXT').run(); } catch { /* it has it */ } READY.add(env.DB); } return env.DB; }
  async function list() {
    const l = (await (await dbOf()).prepare('SELECT id, ver, at, account, text, comment, alt, pic, sched FROM li_post WHERE posted IS NULL AND (sched IS NULL OR at > ?1) ORDER BY at').bind(new Date(Date.parse(iso()) - 864e5).toISOString()).all()).results || [];
    return json({ posts: l.map((r) => ({ id: r.id, version: r.ver, at: r.at, account: r.account === 'company' ? 'aquarii' : r.account, scheduled: !!r.sched, text: r.text, comment: r.comment, alt: r.alt, picture: r.pic ? `/api/linkedin/picture?id=${r.id}&v=${r.ver}` : null })) });
  }
  // what he publishes today or has not published yet, for the one list on Today: when and where, never a word of it
  async function due() {
    const end = new Date(Math.floor((Date.parse(iso()) + 198e5) / 864e5) * 864e5 + 864e5 - 198e5).toISOString();
    return ((await (await dbOf()).prepare('SELECT id, at, account FROM li_post WHERE posted IS NULL AND sched IS NULL AND at < ?1 ORDER BY at LIMIT 5').bind(end).all()).results || []).map((r) => ({ id: r.id, at: r.at, account: r.account === 'company' ? 'aquarii' : r.account }));
  }
  async function picture(u) {
    const id = u.searchParams.get('id') || '', v = u.searchParams.get('v') || '', o = ID.test(id) && VER.test(v) && env.REELS ? await env.REELS.get(picKey(id, v)) : null; if (!o) return no('not-found', 'That picture is no longer there.', 404);
    return new Response(o.body, { headers: { 'Content-Type': 'image/png', 'Content-Length': String(o.size), 'Cache-Control': 'private, max-age=86400', 'X-Content-Type-Options': 'nosniff' } });
  }
  async function posted(b) {
    const id = String(b.id || ''); if (!ID.test(id)) return no('bad-request', 'Which post?');
    if (b.scheduled === true) {   // he has put it into LinkedIn's own planner for its day; it leaves the list by itself a day after that
      const q = await (await dbOf()).prepare(b.undo ? 'UPDATE li_post SET sched = NULL, upd = ?2 WHERE id = ?1 AND posted IS NULL' : 'UPDATE li_post SET sched = COALESCE(sched, ?2), upd = ?2 WHERE id = ?1 AND posted IS NULL').bind(id, iso()).run();
      return q.meta && q.meta.changes ? json({ ok: true }) : no('not-found', 'That post is no longer there.', 404);
    }
    const r = await (await dbOf()).prepare(b.undo ? 'UPDATE li_post SET posted = NULL, upd = ?2 WHERE id = ?1' : 'UPDATE li_post SET posted = COALESCE(posted, ?2), upd = ?2 WHERE id = ?1').bind(id, iso()).run();
    return r.meta && r.meta.changes ? json({ ok: true }) : no('not-found', 'That post is no longer there.', 404);
  }
  // the answer goes to a public log: never a word of the post in it
  async function load(request) {
    const raw = new Uint8Array(await request.arrayBuffer()); if (raw.length < 80 || raw.length > MAX) return no('bad-request', 'Not a box.');
    let m, pic; try { const o = await deps.box.open(raw), n = new DataView(o.buffer, o.byteOffset, 4).getUint32(0); m = JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(o.subarray(4, 4 + n))); pic = o.subarray(4 + n); } catch { return no('locked', 'The box could not be opened.'); }
    if (m.says === true) return deps.says ? await deps.says(m) : no('says', 'Not known here.');   // the day's comments for other channels share this box (src/says.js)
    if (m.story === true) return deps.story ? await deps.story(m, pic) : no('story', 'Not known here.');   // a story to approve before its film is made (src/stories.js)
    if (m.pages === true) return deps.pages ? await deps.pages(m, pic) : no('pages', 'Not known here.');   // our Facebook and LinkedIn pages for Channel details (src/pages.js)
    if (m.daily === true) return deps.daily ? await deps.daily(m) : no('daily', 'Not known here.');   // the morning and evening summary (src/daily.js)
    if (m.follows === true) return deps.follows ? await deps.follows(m) : no('follows', 'Not known here.');   // the accounts worth following too (src/follows.js)
    const db = await dbOf(), id = String(m.id || ''); if (!ID.test(id)) return no('id', 'The post has no usable id.');
    const had = await db.prepare('SELECT ver, pic, posted, sched FROM li_post WHERE id = ?1').bind(id).first(), drop = async (v) => { try { await env.REELS.delete(picKey(id, v)); } catch { /* one small file stays */ } };
    if (had && had.posted) return no('posted', 'He has marked this one Posted: nothing was changed.', 409);
    if (had && had.sched) return no('scheduled', SCHED, 409);
    if (m.remove === true) { if (had) { await db.prepare('DELETE FROM li_post WHERE id = ?1 AND posted IS NULL').bind(id).run(); if (had.pic) await drop(had.ver); } return json({ ok: true, removed: !!had }); }
    const text = String(m.text || ''), comment = String(m.firstComment || ''), at = Date.parse(m.suggestedAt);
    if (!VER.test(String(m.version || ''))) return no('version', 'The post has no version.'); if (!text.trim() || text.length > MAX_TEXT) return no('text', 'The text is missing or longer than LinkedIn takes.');
    if (comment.length > MAX_COMMENT) return no('comment', 'The first comment is longer than LinkedIn takes.'); if (!Number.isFinite(at)) return no('time', 'The post has no time.');
    if (!ACCOUNTS.includes(m.account)) return no('account', 'The account must be personal or aquarii.');
    if (pic.length) { if (PNG.some((x, i) => pic[i] !== x)) return no('picture', 'The picture is not a PNG.');
      const h = [...new Uint8Array(await crypto.subtle.digest('SHA-256', pic))].map((x) => x.toString(16).padStart(2, '0')).join(''); if (h !== m.imageSha256) return no('picture', 'The picture is not the one the post names.');
      await env.REELS.put(picKey(id, m.version), pic, { httpMetadata: { contentType: 'image/png' } }); } else if (m.imageSha256) return no('picture', 'The picture is missing.');
    const r = await db.prepare('INSERT INTO li_post (id, ver, at, account, text, comment, alt, pic, upd) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9) ON CONFLICT(id) DO UPDATE SET ver = ?2, at = ?3, account = ?4, text = ?5, comment = ?6, alt = ?7, pic = ?8, upd = ?9 WHERE posted IS NULL AND sched IS NULL')
      .bind(id, m.version, new Date(at).toISOString(), m.account, text, comment || null, String(m.altText || '').slice(0, 1000) || null, pic.length ? 1 : 0, iso()).run();
    if (!r.meta || !r.meta.changes) return no('posted', 'He has marked this one Posted or Scheduled: nothing was changed.', 409);
    if (had && had.pic && had.ver !== m.version) await drop(had.ver);
    const gone = (await db.prepare('SELECT id, ver, pic FROM li_post WHERE posted < ?1 OR (sched IS NOT NULL AND at < ?1)').bind(new Date(Date.parse(iso()) - KEEP).toISOString()).all()).results || [];   // posted long ago: words and picture go
    for (const g of gone) { await db.prepare('DELETE FROM li_post WHERE id = ?1').bind(g.id).run(); if (g.pic) await env.REELS.delete(picKey(g.id, g.ver)); }
    return json({ ok: true, version: m.version, picture: !!pic.length });
  }
  // the caller has already checked the sign-in (the client's own account)
  async function api(request, p) {
    try {
      if (!env.DB || !env.REELS) return no('unavailable', 'The LinkedIn posts could not load right now.', 503);
      if (request.method === 'GET') return p === '/api/linkedin' ? await list() : p === '/api/linkedin/picture' ? await picture(new URL(request.url)) : p === '/api/linkedin/key' ? json({ key: await deps.box.pub() }) : no('not-found', 'Not found.', 404);
      if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return no('forbidden', 'Not allowed.', 403);
      if (p === '/api/linkedin/load') return await load(request);
      if (p === '/api/linkedin/posted') { const b = await request.json().catch(() => null); return b && typeof b === 'object' ? await posted(b) : no('bad-request', 'Nothing was sent.'); }
      return no('not-found', 'Not found.', 404);
    } catch { return no('unavailable', 'The LinkedIn posts could not load right now.', 503); }
  }
  return { api, due };
}
