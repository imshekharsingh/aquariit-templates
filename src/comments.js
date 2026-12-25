// Viewers' comments in the app's Library, with replies the client approves (client, 25 Dec 2026). Instagram and YouTube.
// The worker reads them with the keys it already holds, so no comment ever passes through GitHub's logs (the repository is public).
// Rules: only the signed-in client's tap posts, and only the words he saw; one reply per comment (a reply he deletes frees it again); the post is read
// again right before anything is sent, so a comment that is gone, changed or already answered stops it; an unclear answer is looked up, never sent twice;
// only our own replies can be deleted. Nothing here writes a comment to a log. Reading and masking names: src/comments-read.js. Test: scripts/qa/comments-test.mjs
const IG = 'https://graph.instagram.com', YT = 'https://www.googleapis.com/youtube/v3';
export const SITES = ['ig', 'yt'], READ_GAP_MS = 30 * 60e3, STUCK_MS = 3 * 60e3, MAX_REPLY = 1000;
const NAME = { ig: 'Instagram', yt: 'YouTube' }, PLATFORM = { ig: 'instagram', yt: 'youtube' };
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const same = (s) => String(s || '').normalize('NFC').replace(/\s+/g, ' ').trim();
export const onlyEmoji = (s) => !/[\p{L}\p{N}]/u.test(String(s || ''));

// The database may read 5 million rows a day for the whole app, uploads included (25 Dec 2026): every query below goes through a key or an index
// (the test asks SQLite for each plan), the timer reads ten small rows when nothing is due, and the list comes PAGE at a time.
export const PAGE = 50;
const READY = new WeakSet();   // a flag, never a promise shared between requests
export async function commentsDb(env) {
  if (!env.DB) return null; if (READY.has(env.DB)) return env.DB;
  await env.DB.batch([
    'CREATE TABLE IF NOT EXISTS comment_row (site TEXT NOT NULL, id TEXT NOT NULL, ch TEXT NOT NULL, post TEXT NOT NULL, parent TEXT, at TEXT NOT NULL, likes INTEGER, text TEXT NOT NULL, ours INTEGER NOT NULL, PRIMARY KEY (site, id))',
    'CREATE TABLE IF NOT EXISTS comment_reply (site TEXT NOT NULL, id TEXT NOT NULL, draft TEXT, state TEXT NOT NULL, reply_id TEXT, why TEXT, at TEXT NOT NULL, PRIMARY KEY (site, id))',
    'CREATE TABLE IF NOT EXISTS comment_read (site TEXT NOT NULL, ch TEXT NOT NULL, tried TEXT NOT NULL, ok TEXT, why TEXT, PRIMARY KEY (site, ch))',
    'CREATE TABLE IF NOT EXISTS comment_post (site TEXT NOT NULL, post TEXT NOT NULL, ch TEXT NOT NULL, n INTEGER, at TEXT NOT NULL, PRIMARY KEY (site, post))',
    'CREATE INDEX IF NOT EXISTS comment_row_post ON comment_row (site, post)', 'CREATE INDEX IF NOT EXISTS comment_row_new ON comment_row (site, ours, at)', 'CREATE INDEX IF NOT EXISTS comment_row_ch ON comment_row (site, ch, ours, at)', 'CREATE INDEX IF NOT EXISTS comment_row_parent ON comment_row (site, parent)', 'CREATE INDEX IF NOT EXISTS comment_reply_state ON comment_reply (site, state)',
    'CREATE INDEX IF NOT EXISTS comment_post_ch ON comment_post (site, ch)', 'CREATE INDEX IF NOT EXISTS comment_post_at ON comment_post (site, at)', 'CREATE INDEX IF NOT EXISTS comment_reply_id ON comment_reply (site, reply_id)',
    'CREATE TABLE IF NOT EXISTS comment_key (id INTEGER PRIMARY KEY CHECK (id = 1), jwk TEXT NOT NULL, pub TEXT NOT NULL)',
  ].map((q) => env.DB.prepare(q)));
  await env.DB.prepare('ALTER TABLE comment_reply ADD COLUMN note TEXT').run().catch(() => {});   // what the viewer means, in plain words; already there after the first run
  READY.add(env.DB); return env.DB;
}
const all = async (st) => (await st.all()).results || [];
const linksOf = async (db, site, post) => Object.fromEntries((await all(db.prepare('SELECT r.id, r.reply_id FROM comment_row c JOIN comment_reply r ON r.site = c.site AND r.id = c.id WHERE c.site = ?1 AND c.post = ?2').bind(site, post))).filter((r) => r.reply_id).map((r) => [r.reply_id, r.id]));

// one post's rows are replaced only by a complete read (the reader says so); a failed or partial read keeps what we have
export async function saveRead(db, site, ch, post, r, n, now) {
  if (!r || !r.complete) return false;
  const put = db.prepare('INSERT INTO comment_row (site, id, ch, post, parent, at, likes, text, ours) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9) ON CONFLICT(site, id) DO UPDATE SET ch = ?3, post = ?4, parent = ?5, at = ?6, likes = ?7, text = ?8, ours = ?9');
  await db.batch([db.prepare('DELETE FROM comment_row WHERE site = ?1 AND post = ?2').bind(site, post),
    ...r.rows.map((x) => put.bind(site, String(x.id), ch, post, x.parentId ? String(x.parentId) : null, new Date(x.at).toISOString(), Number.isFinite(x.likes) ? x.likes : 0, String(x.text || '').slice(0, 4000), x.ours ? 1 : 0)),
    db.prepare('INSERT INTO comment_post (site, post, ch, n, at) VALUES (?1, ?2, ?3, ?4, ?5) ON CONFLICT(site, post) DO UPDATE SET n = ?4, at = ?5').bind(site, post, ch, n, new Date(now).toISOString())]);
  return true;
}

// our reply to a comment: ours, in the same conversation, written after it, and not one the app sent to another comment there (links = { reply id: comment id })
const root = (c) => c.parent || c.id;
export function ourReply(c, rows, links = {}) { return rows.filter((r) => r.ours && r.parent && r.parent === root(c) && r.at >= c.at && (!links[r.id] || links[r.id] === c.id)).sort((a, b) => (a.at < b.at ? -1 : 1))[0] || null; }

// deps = { channels: [ch], key(site, ch) -> { token, account } | null, posts(site, ch, token) -> [{ id, count }] | null, read(args), fetch, now, info({ ig: [post], yt: [post] }) -> { 'ig:<post>': { reel, title, url } } }
export function comments(env, deps) {
  const now = () => (deps.now ? deps.now() : Date.now()), iso = () => new Date(now()).toISOString(), net = deps.fetch || fetch;
  const readPost = async (site, key, post) => { try { return (await deps.read({ platform: PLATFORM[site], token: key.token, account: key.account, posts: [post], fetch: net }))[0] || null; } catch { return null; } };

  // the timer: one channel of one platform per tick, the one read longest ago. Only posts whose number of comments changed (or not read for a week) are opened.
  async function tick() {
    const db = await commentsDb(env); if (!db) return null;
    const seen = Object.fromEntries((await all(db.prepare('SELECT site, ch, tried FROM comment_read'))).map((r) => [r.site + ':' + r.ch, Date.parse(r.tried)]));
    const next = SITES.flatMap((site) => deps.channels.map((ch) => ({ site, ch, t: seen[site + ':' + ch] || 0 }))).filter((x) => now() - x.t >= READ_GAP_MS).sort((a, b) => a.t - b.t)[0];
    if (!next) return null;
    // YouTube's rules (III.E.4): a copy that could not be read again within 30 days goes; the platform still has the comment
    const old = new Date(now() - 29 * 864e5).toISOString();
    await db.batch([db.prepare("DELETE FROM comment_row WHERE site = 'yt' AND post IN (SELECT post FROM comment_post WHERE site = 'yt' AND at < ?1)").bind(old), db.prepare("DELETE FROM comment_post WHERE site = 'yt' AND at < ?1").bind(old)]);
    const { site, ch } = next, mark = (ok, why) => db.prepare('INSERT INTO comment_read (site, ch, tried, ok, why) VALUES (?1, ?2, ?3, ?4, ?5) ON CONFLICT(site, ch) DO UPDATE SET tried = ?3, ok = COALESCE(?4, ok), why = ?5').bind(site, ch, iso(), ok ? iso() : null, why || null).run();
    await mark(false, 'reading');   // claimed first: two ticks never read the same channel at once
    const key = await deps.key(site, ch); if (!key) { await mark(false, 'not-connected'); return { site, ch, why: 'not-connected' }; }
    const posts = await deps.posts(site, ch, key.token); if (!posts) { await mark(false, 'list'); return { site, ch, why: 'list' }; }
    const had = Object.fromEntries((await all(db.prepare('SELECT post, n, at FROM comment_post WHERE site = ?1 AND ch = ?2').bind(site, ch))).map((r) => [r.post, r]));
    const due = posts.filter((p) => { const h = had[p.id]; return h ? h.n !== p.count || (p.count > 0 && now() - Date.parse(h.at) > 7 * 864e5) : p.count > 0; }).slice(0, 15);
    // a post that is gone from the channel takes its comments with it (only when the list surely holds every post)
    if (posts.length && posts.length < 200) { const on = new Set(posts.map((p) => String(p.id))); for (const id of Object.keys(had)) if (!on.has(id)) await db.batch(['comment_row', 'comment_post'].map((t) => db.prepare(`DELETE FROM ${t} WHERE site = ?1 AND post = ?2`).bind(site, id))); }
    let saved = 0, bad = 0;
    if (due.length) { let out = []; try { out = await deps.read({ platform: PLATFORM[site], token: key.token, account: key.account, posts: due, fetch: net }); } catch { /* every post counts as not read */ }
      for (const p of due) { const r = out.find((x) => x && String(x.postId) === String(p.id)); if (await saveRead(db, site, ch, String(p.id), r, p.count, now())) saved++;
        // counted but never shown to us (one old comment on web): keep what we have, and ask again in a week, not every half hour
        else if (r && r.error === 'hidden') await db.prepare('INSERT INTO comment_post (site, post, ch, n, at) VALUES (?1, ?2, ?3, ?4, ?5) ON CONFLICT(site, post) DO UPDATE SET n = ?4, at = ?5').bind(site, String(p.id), ch, p.count, iso()).run();
        else bad++; } }
    await mark(!bad, bad ? 'some-posts' : null);
    return { site, ch, posts: posts.length, read: saved, notRead: bad };   // counts only: this goes to the cron log
  }

  // one page: { site, ch, before } = the newest PAGE viewers' comments (the first page also has every drafted reply that waits, however old);
  // { posts: { ig, yt } } = the comments of one reel. Their answers and the comments they answer are then fetched by key.
  async function list(o = {}) {
    const db = await commentsDb(env), J = 'SELECT c.*, r.state AS r_state, r.draft, r.note, r.why, r.reply_id, r.at AS r_at FROM ', L = ' LEFT JOIN comment_reply r ON r.site = c.site AND r.id = c.id ', got = new Map(), add = (l) => { for (const x of l) got.set(x.site + ':' + x.id, x); };
    let more = null;
    if (o.posts) { for (const s of SITES) if (o.posts[s]) add(await all(db.prepare(J + 'comment_row c' + L + 'WHERE c.site = ?1 AND c.post = ?2 LIMIT 300').bind(s, o.posts[s]))); }
    else { const s = SITES.includes(o.site) ? o.site : 'ig', to = o.before || '9999', one = o.ch && deps.channels.includes(o.ch) ? o.ch : null;
      const l = await all(one ? db.prepare(J + 'comment_row c' + L + 'WHERE c.site = ?1 AND c.ch = ?2 AND c.ours = 0 AND c.at < ?3 ORDER BY c.at DESC LIMIT ' + PAGE).bind(s, one, to) : db.prepare(J + 'comment_row c' + L + 'WHERE c.site = ?1 AND c.ours = 0 AND c.at < ?2 ORDER BY c.at DESC LIMIT ' + PAGE).bind(s, to));
      add(l); if (l.length === PAGE) more = l[l.length - 1].at;
      if (!o.before) add((await all(db.prepare("SELECT c.*, r.state AS r_state, r.draft, r.note, r.why, r.reply_id, r.at AS r_at FROM comment_reply r JOIN comment_row c ON c.site = r.site AND c.id = r.id WHERE r.site = ?1 AND r.state = 'ready' LIMIT 50").bind(s))).filter((c) => !one || c.ch === one)); }
    for (const s of SITES) { const mine = [...got.values()].filter((c) => c.site === s && !c.ours), roots = [...new Set(mine.map(root))], up = [...new Set(mine.map((c) => c.parent).filter((q) => q && !got.has(s + ':' + q)))];
      for (let i = 0; i < roots.length; i += 50) { const q = roots.slice(i, i + 50), marks = q.map((_, k) => '?' + (k + 2)).join(', ');
        if (!o.posts) add(await all(db.prepare(`SELECT * FROM comment_row WHERE site = ?1 AND parent IN (${marks}) AND ours = 1`).bind(s, ...q)));
        // which comment an answer of ours belongs to, also when that comment is not on this page
        for (const c of [...got.values()].filter((x) => x.site === s && x.ours && q.includes(x.parent))) { const k = await db.prepare('SELECT id FROM comment_reply WHERE site = ?1 AND reply_id = ?2').bind(s, c.id).first(); c.to = k ? k.id : null; } }
      for (const c of mine) { const pa = c.parent && got.get(s + ':' + c.parent); if (pa) c.of = pa.text; }
      for (let i = 0; i < up.length; i += 50) { const q = up.slice(i, i + 50); for (const pa of await all(db.prepare(`SELECT id, text FROM comment_row WHERE site = ?1 AND id IN (${q.map((_, k) => '?' + (k + 2)).join(', ')})`).bind(s, ...q))) for (const c of mine) if (c.parent === pa.id) c.of = pa.text; } }
    const rows = [...got.values()].sort((x, y) => (x.at < y.at ? 1 : -1)), rep = {}, links = { ig: {}, yt: {} };
    for (const r of rows) { if (r.r_state) rep[r.site + ':' + r.id] = { state: r.r_state, draft: r.draft, note: r.note, why: r.why, reply_id: r.reply_id, at: r.r_at }; if (r.ours && r.to) links[r.site][r.id] = r.to; }
    const info = deps.info ? await deps.info(Object.fromEntries(SITES.map((s) => [s, [...new Set(rows.filter((r) => r.site === s).map((r) => r.post))]]))) : {}, by = {}; for (const r of rows) (by[r.site + ':' + r.post] ||= []).push(r);
    const items = rows.filter((r) => !r.ours).map((c) => {
      const p = info[c.site + ':' + c.post] || {}, r = rep[c.site + ':' + c.id], mine = ourReply(c, by[c.site + ':' + c.post], links[c.site]);
      let state = mine ? 'replied' : r ? r.state : onlyEmoji(c.text) ? 'emoji' : 'open';
      if (state === 'sending' && now() - Date.parse(r.at) > STUCK_MS) state = 'unclear';
      // posted, but the reply is no longer in the last complete read: it was deleted on the platform, so the comment is open again
      if (state === 'posted') { const rd = by[c.site + ':' + c.post]; state = rd.some((x) => x.id === r.reply_id) ? 'replied' : 'deleted'; }
      return { site: c.site, ch: c.ch, id: c.id, post: c.post, parent: c.parent, of: c.of || null, at: c.at, likes: c.likes, text: c.text, reel: p.reel || null, title: p.title || null, url: p.url || null, state,
        draft: r && r.draft || '', note: r && r.note || null, why: r && ['failed', 'unclear'].includes(state) ? r.why : null, reply: mine ? { id: mine.id, text: mine.text, at: mine.at } : null };
    });
    const reads = await all(db.prepare('SELECT * FROM comment_read'));
    return { items, more, reads: reads.map((r) => ({ site: r.site, ch: r.ch, ok: r.ok, why: r.why })) };
  }

  const get = (db, site, id) => db.prepare('SELECT * FROM comment_row WHERE site = ?1 AND id = ?2').bind(site, id).first();
  const setState = (db, c, state, x = {}) => db.prepare('INSERT INTO comment_reply (site, id, draft, state, reply_id, why, at) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7) ON CONFLICT(site, id) DO UPDATE SET draft = COALESCE(?3, draft), state = ?4, reply_id = COALESCE(?5, reply_id), why = ?6, at = ?7')
    .bind(c.site, c.id, x.draft ?? null, state, x.reply ?? null, x.why ?? null, iso()).run();
  const fail = (code, why, status = 409) => json({ error: code, why }, status);   // why = what the app shows him

  // the live post, read again; the stored rows follow it when the read is complete
  async function fresh(db, c, key) {
    const r = await readPost(c.site, key, { id: c.post, count: null }); if (!r || !r.complete) return null;
    const old = await db.prepare('SELECT n FROM comment_post WHERE site = ?1 AND post = ?2').bind(c.site, c.post).first();
    await saveRead(db, c.site, c.ch, c.post, r, old ? old.n : null, now());
    return (await all(db.prepare('SELECT * FROM comment_row WHERE site = ?1 AND post = ?2').bind(c.site, c.post)));
  }

  async function reply(b) {
    const text = String(b.text || '').trim(), db = await commentsDb(env), c = await get(db, b.site, b.id), S = NAME[b.site];
    if (!text || text.length > MAX_REPLY) return fail('words', text ? 'That reply is too long.' : 'Write a reply first.', 400);
    if (!c) return fail('gone', 'That comment is no longer there.', 404);
    if (c.ours) return fail('ours', 'That is our own comment.', 400);
    if (same(b.seen) !== same(c.text)) return fail('changed', 'The comment changed. Read it again before you reply.');
    const key = await deps.key(c.site, c.ch); if (!key) return fail('not-connected', `${S} is not connected for replies on this channel yet.`);
    // claim it in one statement, so two taps (or two devices) can never both send
    const cur = await db.prepare('SELECT state, at FROM comment_reply WHERE site = ?1 AND id = ?2').bind(c.site, c.id).first();
    if (cur && cur.state === 'sending' && now() - Date.parse(cur.at) <= STUCK_MS) return fail('sending', 'This reply is already on its way.');
    const claim = cur ? await db.prepare("UPDATE comment_reply SET state = 'sending', draft = ?3, why = NULL, at = ?4 WHERE site = ?1 AND id = ?2 AND state = ?5 AND at = ?6").bind(c.site, c.id, text, iso(), cur.state, cur.at).run()
      : await db.prepare("INSERT INTO comment_reply (site, id, draft, state, at) VALUES (?1, ?2, ?3, 'sending', ?4) ON CONFLICT(site, id) DO NOTHING").bind(c.site, c.id, text, iso()).run();
    if (!claim.meta || claim.meta.changes !== 1) return fail('sending', 'This reply is already on its way.');
    const before = await fresh(db, c, key);
    if (!before) { await setState(db, c, 'failed', { why: `${S} did not answer, so nothing was sent.` }); return fail('unread', `${S} did not answer, so nothing was sent. Try again in a minute.`, 502); }
    const live = before.find((x) => x.id === c.id);
    if (!live) { await setState(db, c, 'failed', { why: 'The comment was deleted.' }); return fail('gone', `The comment is no longer on ${S}. Nothing was sent.`); }
    if (same(live.text) !== same(c.text)) { await setState(db, c, 'failed', { why: 'The comment changed.' }); return fail('changed', 'The comment changed. Read it again before you reply.'); }
    const links = await linksOf(db, c.site, c.post), there = ourReply(live, before, links);
    if (there) { await setState(db, c, 'posted', { reply: there.id }); return json({ ok: true, already: true, reply: { id: there.id, text: there.text, at: there.at } }); }
    let res = null, body = null;
    try {
      res = c.site === 'ig' ? await net(`${IG}/${root(c)}/replies`, { method: 'POST', headers: { Authorization: `Bearer ${key.token}`, 'Content-Type': 'application/json' }, body: JSON.stringify({ message: text }), signal: AbortSignal.timeout(20000) })
        : await net(`${YT}/comments?part=snippet`, { method: 'POST', headers: { Authorization: `Bearer ${key.token}`, 'Content-Type': 'application/json' }, body: JSON.stringify({ snippet: { parentId: root(c), textOriginal: text } }), signal: AbortSignal.timeout(20000) });
      body = await res.json().catch(() => null);
    } catch { /* unclear, looked up below */ }
    if (res && res.ok && body && body.id) { const id = String(body.id), at = iso();
      await db.batch([db.prepare('INSERT INTO comment_row (site, id, ch, post, parent, at, likes, text, ours) VALUES (?1, ?2, ?3, ?4, ?5, ?6, 0, ?7, 1) ON CONFLICT(site, id) DO NOTHING').bind(c.site, id, c.ch, c.post, root(c), at, text)]);
      await setState(db, c, 'posted', { reply: id }); return json({ ok: true, reply: { id, text, at } }); }
    if (res && res.status >= 400 && res.status < 500 && body && body.error) { await setState(db, c, 'failed', { why: `${S} refused the reply.` }); return json({ error: 'refused', why: `${S} refused the reply. Nothing was sent.`, code: Number(body.error.code) || res.status }, 502); }
    const after = await fresh(db, c, key), got = after && ourReply(live, after, links);
    if (got) { await setState(db, c, 'posted', { reply: got.id }); return json({ ok: true, reply: { id: got.id, text: got.text, at: got.at } }); }
    await setState(db, c, 'unclear', { why: `${S} gave no clear answer. Look at the post before you try again.` });
    return fail('unclear', `${S} gave no clear answer. Look at the post before you try again.`, 502);
  }

  async function remove(b) {   // b.id = our reply's own id
    const db = await commentsDb(env), r = await get(db, b.site, b.id), S = NAME[b.site];
    if (!r) return fail('gone', 'That reply is no longer there.', 404);
    if (!r.ours || !r.parent) return fail('not-ours', 'Only our own replies can be deleted here.', 403);
    const key = await deps.key(r.site, r.ch); if (!key) return fail('not-connected', `${S} is not connected for replies on this channel yet.`);
    const live = await fresh(db, r, key); if (!live) return fail('unread', `${S} did not answer, so nothing was deleted. Try again in a minute.`, 502);
    const x = live.find((q) => q.id === r.id);
    if (x && (!x.ours || !x.parent)) return fail('not-ours', 'Only our own replies can be deleted here.', 403);
    if (x) {
      let res = null; try { res = await net(r.site === 'ig' ? `${IG}/${r.id}` : `${YT}/comments?id=${encodeURIComponent(r.id)}`, { method: 'DELETE', headers: { Authorization: `Bearer ${key.token}` }, signal: AbortSignal.timeout(20000) }); } catch { /* looked up below */ }
      if (!res || !res.ok) { const again = await fresh(db, r, key); if (!again || again.some((q) => q.id === r.id)) return fail('refused', `${S} did not delete it. You can delete it in the ${S} app.`, 502); }
    }
    await db.batch([db.prepare('DELETE FROM comment_row WHERE site = ?1 AND id = ?2').bind(r.site, r.id), db.prepare("UPDATE comment_reply SET state = 'deleted', reply_id = NULL, at = ?3 WHERE site = ?1 AND reply_id = ?2").bind(r.site, r.id, iso())]);
    return json({ ok: true });
  }

  async function skip(b) {
    const db = await commentsDb(env), c = await get(db, b.site, b.id); if (!c || c.ours) return fail('gone', 'That comment is no longer there.', 404);
    const cur = await db.prepare('SELECT state FROM comment_reply WHERE site = ?1 AND id = ?2').bind(c.site, c.id).first();
    if (cur && ['sending', 'posted'].includes(cur.state)) return fail('sent', 'This reply has already been sent.');
    await setState(db, c, b.undo ? 'ready' : 'skipped'); return json({ ok: true });
  }

  // drafts come from a studio session through a public workflow, so they arrive locked to this key (same lock as scripts/private-view.mjs)
  async function pub() {
    const db = await commentsDb(env), k = await db.prepare('SELECT pub FROM comment_key WHERE id = 1').first(); if (k) return k.pub;
    const pair = await crypto.subtle.generateKey({ name: 'X25519' }, true, ['deriveBits']), jwk = await crypto.subtle.exportKey('jwk', pair.privateKey);
    await db.prepare('INSERT INTO comment_key (id, jwk, pub) VALUES (1, ?1, ?2) ON CONFLICT(id) DO NOTHING').bind(JSON.stringify(jwk), jwk.x).run();
    return (await db.prepare('SELECT pub FROM comment_key WHERE id = 1').first()).pub;
  }
  async function unlock(b64) {
    const db = await commentsDb(env), k = await db.prepare('SELECT jwk FROM comment_key WHERE id = 1').first(), buf = Uint8Array.from(atob(b64), (c) => c.charCodeAt(0)), me = buf.slice(0, 32);
    const priv = await crypto.subtle.importKey('jwk', JSON.parse(k.jwk), { name: 'X25519' }, false, ['deriveBits']), eph = await crypto.subtle.importKey('raw', me, { name: 'X25519' }, false, []);
    const dh = await crypto.subtle.importKey('raw', await crypto.subtle.deriveBits({ name: 'X25519', public: eph }, priv, 256), 'HKDF', false, ['deriveKey']);
    const aes = await crypto.subtle.deriveKey({ name: 'HKDF', hash: 'SHA-256', salt: me, info: new TextEncoder().encode('studio-view') }, dh, { name: 'AES-GCM', length: 256 }, false, ['decrypt']);
    const body = new Uint8Array([...buf.slice(60), ...buf.slice(44, 60)]);   // WebCrypto wants the tag at the end
    return new TextDecoder().decode(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: buf.slice(32, 44) }, aes, body));
  }
  async function todo() {   // what still needs a draft, for a studio session
    const pages = [await list({ site: 'ig' }), await list({ site: 'yt' })], items = pages.flatMap((l) => l.items);
    return { key: await pub(), items: items.filter((c) => c.state === 'open' || (c.state === 'ready' && !c.draft)).map(({ site, ch, id, at, likes, text, reel, title, of }) => ({ site, ch, id, at, likes, text, reel, title, inReplyTo: of })),
      // our replies as the app holds them; one that Instagram / YouTube has been read after (reads.ok later than at) is really there, in these words
      sent: items.filter((c) => c.state === 'replied').slice(0, 20).map((c) => ({ site: c.site, ch: c.ch, id: c.id, text: c.text, reply: c.reply })), reads: pages[0].reads };
  }
  async function drafts(b) {
    let list = null; try { list = JSON.parse(await unlock(String(b.box || ''))); } catch { return fail('locked', 'The drafts could not be opened.', 400); }
    if (!Array.isArray(list) || list.length > 200) return fail('bad-request', 'Not a list of drafts.', 400);
    const db = await commentsDb(env); let saved = 0, left = 0;
    for (const d of list) { const text = String(d && d.text || '').trim(), c = d && SITES.includes(d.site) && await get(db, d.site, String(d.id)); if (!c || c.ours || !text || text.length > MAX_REPLY) { left++; continue; }
      const r = await db.prepare("INSERT INTO comment_reply (site, id, draft, state, at, note) VALUES (?1, ?2, ?3, 'ready', ?4, ?5) ON CONFLICT(site, id) DO UPDATE SET draft = ?3, at = ?4, note = ?5 WHERE state = 'ready'").bind(c.site, c.id, text, iso(), String(d.note || '').trim().slice(0, 200) || null).run();   // never over his skip, or a reply that went out
      if (r.meta && r.meta.changes) saved++; else left++; }
    return json({ ok: true, saved, left });
  }

  const ask = (request) => { const q = new URL(request.url).searchParams, id = (k) => (/^[\w-]{2,40}$/.test(q.get(k) || '') ? q.get(k) : null), before = q.get('before');
    return q.has('ig') || q.has('yt') ? { posts: { ig: id('ig'), yt: id('yt') } } : { site: q.get('site'), ch: q.get('ch'), before: /^\d{4}-[\dT:.Z-]{5,25}$/.test(before || '') ? before : null }; };
  // the caller has already checked the sign-in (the client's own account)
  async function api(request, p) {
    try {
      if (request.method === 'GET') return p === '/api/comments' ? json(await list(ask(request))) : p === '/api/comments/todo' ? json(await todo()) : fail('not-found', 'Not found.', 404);
      if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return fail('forbidden', 'Not allowed.', 403);
      let b = null; try { b = await request.json(); } catch { /* below */ }
      if (!b || typeof b !== 'object') return fail('bad-request', 'Nothing was sent.', 400);
      if (p === '/api/comments/drafts') return await drafts(b);
      if (!SITES.includes(b.site) || !/^[\w.-]{5,120}$/.test(String(b.id || ''))) return fail('bad-request', 'Which comment?', 400);
      b.id = String(b.id);
      return p === '/api/comments/reply' ? await reply(b) : p === '/api/comments/delete' ? await remove(b) : p === '/api/comments/skip' ? await skip(b) : fail('not-found', 'Not found.', 404);
    } catch { return fail('unavailable', 'The app could not reach its comments. Try again in a minute.', 503); }
  }
  return { tick, list, api };
}
