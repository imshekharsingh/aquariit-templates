// Instagram direct messages in the app's Library (client, 27 Dec 2026). Reading only, except on the channels in deps.reply (Aquarii Technologies, client 29 Dec 2026:
// "No automatic message, you draft, I ack and you send"): there his tap on Send, and nothing else, sends one reply to someone who wrote first, in Instagram's 24 hours.
// NOTHING OF A MESSAGE IS KEPT: when the client opens Messages the worker asks Instagram, passes the answer on and forgets it. The database holds one small row per
// channel: when the newest message came, how many chats wait for an answer, when he last looked. No text, no name, no id. Never write any of them to a log.
// The one exception: a reply that waits for his OK (message_draft: OUR words and Instagram's number of the message), deleted when it is sent or 36 hours after the message
// came; the privacy page promises two days.
// Once a day the 6 PM number read (GitHub, ig-collect.yml) knocks on /api/messages/check, and about once an hour in the daytime for the channels in deps.often
// (Aquarii Technologies, client 29 Dec 2026: Instagram gives 24 hours to answer an owner who writes in); the worker does the asking, so no message passes through GitHub.
// The client's own sign-in only (worker.js). Instagram's limits: a request older than 30 days is not returned; the last 20 messages of a chat. Test: scripts/qa/messages-test.mjs
const IG = 'https://graph.instagram.com', DAY = 864e5, CHATS = 8, LINES = 5, BACK = 20, KEEP = 36 * 36e5, MAX_BYTES = 1000, STUCK = 2 * 6e4, OLD = 7 * DAY, CUT = 12.5 * 36e5;
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const READY = new WeakSet();
async function marksDb(env) {
  if (!env.DB) return null; if (READY.has(env.DB)) return env.DB;
  await env.DB.prepare('CREATE TABLE IF NOT EXISTS message_mark (ch TEXT PRIMARY KEY, newest TEXT, n INTEGER NOT NULL DEFAULT 0, seen TEXT NOT NULL, checked TEXT, why TEXT, upto TEXT)').run();
  try { await env.DB.prepare('ALTER TABLE message_mark ADD COLUMN upto TEXT').run(); } catch { /* there already: until when the number counts */ }
  await env.DB.prepare("CREATE TABLE IF NOT EXISTS message_draft (id TEXT PRIMARY KEY, ch TEXT NOT NULL, at TEXT NOT NULL, draft TEXT, state TEXT NOT NULL DEFAULT 'ready', upd TEXT NOT NULL)").run();
  READY.add(env.DB); return env.DB;
}
// what waits for an answer: the same line as in the app (msOld). It moves once a day, at 6 PM IST with the daily look, so the number on the button, the bell and the list in the Inbox never part in between
export const oldBefore = (t) => { const d = t - t % DAY + CUT; return new Date((d > t ? d - DAY : d) - OLD).toISOString(); };
// a guess from the words, shown as a guess: 'scam' = asks to act on an account or money, 'pitch' = wants to sell us something
export function guess(text) {
  const t = String(text || '').toLowerCase(), link = /https?:\/\/|www\.|\b[a-z0-9-]+\.(com|net|org|io|info|site|xyz|top|online|link|shop|ru|cc|me)\b/.test(t);
  if (/(copyright|community (guidelines|standards)|intellectual property|violat\w+|trademark).{0,160}(account|page|appeal|remov|delet|disabl|suspend|restrict)|(account|page).{0,80}(will be|has been|is being|scheduled).{0,30}(delet|disabl|suspend|remov|restrict)|(verify|confirm) your (account|identity|password)|(meta|instagram|facebook) (support|help) ?(team|center|centre)|(login|security|verification|6.digit) code|seed phrase|\b(bitcoin|crypto|forex)\b.{0,80}(invest|profit|earn|trad)|(you (have )?won|claim your (prize|reward|gift))/.test(t)) return 'scam';
  if (link && /(urgent|within 24 ?h|immediately|act now|free (gift|followers|money))/.test(t)) return 'scam';
  if (/(paid )?(promot(e|ion|ional)|collab(oration)?s?\b|sponsor|partnership|brand ambassador|ugc\b|influencer|shout ?out)|(grow|boost|increase) (your|ur) (followers|account|page|reach|channel|audience|engagement)|(we|i) (offer|provide|help (brands|creators|businesses|channels))|video edit(or|ing)|thumbnail|\bseo\b|(my|our) (rates?|services|portfolio|packages?)|(rate|price) (card|list)/.test(t)) return 'pitch';
  return null;
}
// Instagram returns requests and accepted chats in one list and does not say which is which (its folder question is ignored, 27 Dec 2026), so the app groups by `known`:
// have we ever written back (looked for in the last 20 messages). A new request is always among the ones we have not.
// deps = { channels: [ch], often: [ch], reply: [ch], box: { pub(), unlock(b64) }, wake() -> true when the studio session was told (missing = no drafts), drafted(ch, key), key(ch) -> { token, account } | null, ours: [our usernames], notify(chs, key), fetch, now }
export function messages(env, deps) {
  const now = () => (deps.now ? deps.now() : Date.now()), iso = () => new Date(now()).toISOString(), net = deps.fetch || fetch, ours = new Set(deps.ours.map((x) => String(x).toLowerCase()));
  const own = (n) => ours.has(String(n || '').toLowerCase()), when = (x) => new Date(x).toISOString();   // Instagram writes +0000
  async function ask(token, path, q, send) {   // -> the answer, or { bad: code }; only the fields named below are ever used, never Instagram's own "next" link (it holds the key)
    const u = new URL(IG + path); for (const [k, v] of Object.entries(q)) u.searchParams.set(k, v);
    try { const r = await net(u.toString(), { ...(send ? { method: 'POST', body: JSON.stringify(send) } : {}), headers: { Authorization: 'Bearer ' + token, ...(send ? { 'Content-Type': 'application/json' } : {}) }, signal: AbortSignal.timeout(10000) }), j = await r.json().catch(() => null); return !r.ok || !j || j.error ? { bad: Number(j && j.error && j.error.code) || r.status, status: r.status } : j; } catch { return { bad: 'network' }; }
  }
  const no = (code, why, s) => json({ error: code, why }, s);
  const can = (ch) => (deps.reply || []).includes(ch), newestId = (m) => (m.filter((x) => x.created_time).sort((a, b) => (when(a.created_time) < when(b.created_time) ? 1 : -1))[0] || {}).id || null;
  const inTime = (at) => now() - Date.parse(at) < DAY - 6e4;
  const clean = (db) => db.prepare('DELETE FROM message_draft WHERE at < ?1').bind(when(now() - KEEP)).run();
  // the chats with people outside the studio, newest first. The daily look (only = since when) asks for times and senders, never for the words
  async function chats(ch, only) {
    const key = await deps.key(ch); if (!key) return { why: 'not-connected' };
    const l = await ask(key.token, '/me/conversations', { platform: 'instagram', limit: '25', fields: 'id,updated_time,participants' }); if (!Array.isArray(l.data)) return { why: 'unread' };
    const them = (c) => (((c.participants || {}).data) || []).map((x) => x.username).filter((n) => n && !own(n));
    const l2 = l.data.filter((c) => c.id && c.updated_time && (them(c).length || !((c.participants || {}).data || []).length) && (!only || when(c.updated_time) > only)).sort((a, b) => (when(a.updated_time) < when(b.updated_time) ? 1 : -1)), take = l2.slice(0, CHATS);
    const one = (c) => ask(key.token, '/' + encodeURIComponent(c.id), { fields: `messages.limit(${BACK}){${only ? '' : 'id,'}created_time,from${only ? '' : ',message'}}` }), got = await Promise.all(take.map(async (c) => { const a = await one(c); return a.bad ? one(c) : a; }));   // a second try, once
    // Instagram also lists chats it has nothing to show of (a request older than 30 days): no error, no messages. Those are not a fault. A chat it refuses is: its error number is passed on, nothing else
    const part = [], out = [];
    take.forEach((c, i) => { const m = (got[i].messages || {}).data; if (!Array.isArray(m)) { if (got[i].bad) part.push(got[i].bad); return; }
      const lines = m.filter((x) => x.created_time).map((x) => ({ at: when(x.created_time), us: own((x.from || {}).username), text: String(x.message || '').slice(0, 2000) })).sort((a, b) => (a.at < b.at ? -1 : 1)); if (!lines.length) return;
      const name = them(c)[0] || (m.map((x) => (x.from || {}).username).find((n) => n && !own(n))) || null, last = lines.filter((x) => !x.us).pop();
      if (last) out.push({ ch, name, known: lines.some((x) => x.us), at: lines[lines.length - 1].at, last: last.at, lines: only ? [] : lines.slice(-LINES), answered: lines[lines.length - 1].us, ...(only || !can(ch) ? {} : { chat: take[i].id, id: newestId(m) }), guess: only ? null : guess(lines.filter((x) => !x.us).map((x) => x.text).join('\n')) }); });
    return { chats: out, more: l2.length > take.length, part: part.length ? part : false };
  }
  const mark = (db, ch) => db.prepare('SELECT * FROM message_mark WHERE ch = ?1').bind(ch).first();
  const isNew = (c, seen) => !c.answered && c.last > seen;
  const waits = (c) => !c.answered && c.guess !== 'scam' && c.last > oldBefore(now());
  // one channel, asked for when he opens it; what is new stays marked in this answer, and is then counted as seen (the app says so once it is on screen). The number on the button is set to what this list shows
  async function list(ch) {
    const db = await marksDb(env), m = await mark(db, ch), seen = (m && m.seen) || when(now() - 7 * DAY), r = await chats(ch); if (!r.chats) return { ch, why: r.why, chats: [] };
    const had = {}; if (can(ch)) { await clean(db); for (const d of (await db.prepare('SELECT * FROM message_draft WHERE ch = ?1').bind(ch).all()).results || []) had[d.id] = d; }
    const n = r.chats.filter(waits).length, t = iso(); if (m ? m.n !== n || m.upto !== t : n) await db.prepare('INSERT INTO message_mark (ch, n, seen, upto) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(ch) DO UPDATE SET n = ?2, upto = ?4').bind(ch, n, seen, t).run();
    return { ch, chats: r.chats.map(({ chat, id, ...c }) => ({ ...c, fresh: isNew(c, seen), ...(can(ch) && !c.answered ? (c.guess !== 'scam' && id && inTime(c.last) ? { reply: { chat, id, until: when(Date.parse(c.last) + DAY), draft: (had[id] || {}).draft || null, unclear: (had[id] || {}).state === 'unclear' } } : { late: c.guess !== 'scam' }) : {}) })), more: r.more, part: r.part, at: iso() };
  }
  async function seen(ch, at) {
    const t = Math.min(now(), Date.parse(at)), db = await marksDb(env); if (!Number.isFinite(t)) return false;
    await db.prepare('INSERT INTO message_mark (ch, n, seen) VALUES (?1, 0, ?2) ON CONFLICT(ch) DO UPDATE SET seen = MAX(seen, ?2)').bind(ch, when(t)).run(); return true;   // looked at is not answered: the number stays
  }
  // the daily look: counts only, and one notice for all channels that says where, never who or what
  async function check(often) {   // often = the hourly knock: only the channels that are looked at often
    const db = await marksDb(env), had = Object.fromEntries(((await db.prepare('SELECT * FROM message_mark').all()).results || []).map((r) => [r.ch, r])), tell = []; let bad = 0; if (often || (deps.reply || []).length) await clean(db);
    for (const ch of deps.channels) {
      const h = had[ch], quick = (deps.often || []).includes(ch); if (often && !quick) continue;
      if (h && h.checked && now() - Date.parse(h.checked) < (quick ? 50 * 6e4 : 6 * 36e5)) continue;   // a second knock on the same day (in the same hour) asks nothing
      const from = (h && h.seen) || when(now() - 7 * DAY), cut = oldBefore(now()), since = [from, cut, quick && h && h.newest || from].sort()[0], r = await chats(ch, since), ok = !!r.chats && !(r.part && !r.chats.length), l = (r.chats || []).filter((c) => isNew(c, from)), top = l.map((c) => c.last).sort().pop() || null;
      if (!ok) { bad++; await db.prepare('INSERT INTO message_mark (ch, n, seen, why) VALUES (?1, 0, ?2, ?3) ON CONFLICT(ch) DO UPDATE SET why = ?3').bind(ch, from, r.why || 'part').run(); continue; }   // not read: the old count stays, and the next knock tries again
      if (top && (!h || !h.newest || top > h.newest)) tell.push([ch, top]);
      // someone waits for an answer we have not drafted yet: the studio session is told, without a word of it. Not told = the old mark stays, and the next look tries again
      let newest = top; if (can(ch) && deps.wake) { const w = r.chats.filter((c) => !c.answered && inTime(c.last) && c.last > ((h && h.newest) || '')).map((c) => c.last).sort().pop(); if (w) { let told = false; try { told = !!(await deps.wake()); } catch { /* the next look */ } newest = told ? w : null; } }
      if (newest && h && h.newest > newest) newest = h.newest;
      // this look reads no words, so it cannot tell a scam: what he saw in the list, plus what came after it, and never more than what is unanswered now
      const open = r.chats.filter(waits), n = h && h.upto ? Math.min(h.n + open.filter((c) => c.last > h.upto).length, open.length) : open.length;
      await db.prepare('INSERT INTO message_mark (ch, newest, n, seen, checked, why, upto) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?5) ON CONFLICT(ch) DO UPDATE SET newest = COALESCE(?2, newest), n = ?3, checked = ?5, why = ?6, upto = ?5').bind(ch, newest, n, from, iso(), r.part ? 'part' : null).run();
    }
    if (tell.length && deps.notify) { try { await deps.notify(tell.map((x) => x[0]), 'message:' + tell.map((x) => x.join('@')).join('|')); } catch { /* the mark in the app is there either way */ } }
    return { ok: !bad, unread: bad };   // this goes to a public log: not even how many are new
  }
  // what waits for a drafted answer, for a studio session: the words, never the name. A suspected scam gets no draft
  async function waiting() { const out = []; for (const ch of deps.reply || []) { const r = await chats(ch); for (const c of r.chats || []) if (!c.answered && c.id && c.guess !== 'scam' && inTime(c.last)) out.push({ ch, id: c.id, at: c.last, until: when(Date.parse(c.last) + DAY), first: !c.known, guess: c.guess, talk: c.lines.map((x) => (x.us ? 'us: ' : 'them: ') + (x.text || '(a photo, reel or voice note)')) }); } return out; }
  async function todo() { const db = await marksDb(env); await clean(db); const had = new Set(((await db.prepare('SELECT id FROM message_draft').all()).results || []).map((d) => d.id)); return { key: await deps.box.pub(), items: (deps.wake ? await waiting() : []).map((x) => ({ ...x, drafted: had.has(x.id) })) }; }
  const bytes = (t) => new TextEncoder().encode(t).length;
  async function drafts(b) {
    let l = null; try { l = JSON.parse(await deps.box.unlock(String(b.box || ''))); } catch { return no('locked', 'The drafts could not be opened.', 400); } if (!Array.isArray(l) || l.length > 50 || !deps.wake) return no('bad-request', 'Not a list of drafts.', 400);
    const db = await marksDb(env), open = Object.fromEntries((await waiting()).map((x) => [x.id, x])); let saved = 0;
    for (const d of l) { const x = open[String(d && d.id)], text = String(d && d.text || '').trim(); if (!x || !text || bytes(text) > MAX_BYTES) continue;
      const r = await db.prepare("INSERT INTO message_draft (id, ch, at, draft, upd) VALUES (?1, ?2, ?3, ?4, ?5) ON CONFLICT(id) DO UPDATE SET draft = ?4, upd = ?5 WHERE state = 'ready'").bind(x.id, x.ch, x.at, text, iso()).run();
      if (r.meta && r.meta.changes) { saved++; if (deps.drafted) try { await deps.drafted(x.ch, 'reply:' + x.ch + '@' + x.at); } catch { /* it waits in the app either way */ } } }
    return json({ ok: true, saved, left: l.length - saved });
  }
  const less = (ch) => env.DB.prepare('UPDATE message_mark SET n = MAX(n - 1, 0) WHERE ch = ?1').bind(ch).run();   // one fewer waits
  // his tap on Send: the chat is read again first, so nothing goes out on something he has not seen, after Instagram's 24 hours, or twice
  async function reply(b) {
    const text = String(b.text || '').trim(); if (!can(b.ch) || ![b.chat, b.id].every((x) => /^[\w=+/:.-]{1,500}$/.test(String(x || '')))) return no('bad-request', 'Which message?', 400);
    if (!text) return no('words', 'Write a reply first.', 400); if (bytes(text) > MAX_BYTES) return no('words', 'That reply is too long for Instagram.', 400);
    const key = await deps.key(b.ch); if (!key) return no('not-connected', 'This account is not connected.', 502);
    const read = async () => { const m = ((await ask(key.token, '/' + encodeURIComponent(b.chat), { fields: `messages.limit(${BACK}){id,created_time,from,message}` })).messages || {}).data; return Array.isArray(m) && m.length ? m.filter((x) => x.created_time).sort((x, y) => (when(x.created_time) < when(y.created_time) ? -1 : 1)) : null; };
    const l = await read(), last = l && l[l.length - 1], from = (last && last.from) || {}; if (!last) return no('unread', 'The chat could not be read, so nothing was sent. Try again in a minute.', 502);
    const db = await marksDb(env), drop = () => db.prepare('DELETE FROM message_draft WHERE id = ?1').bind(b.id).run();
    if (own(from.username)) { await drop(); return String(last.message || '').trim() === text ? json({ ok: true, already: true, at: when(last.created_time) }) : no('answered', 'This chat already has an answer. Open the Inbox again to see it.', 409); }
    if (last.id !== b.id) return no('changed', 'They wrote again. Open the Inbox again and read it before you answer.', 409);
    if (guess(l.filter((x) => !own((x.from || {}).username)).map((x) => x.message || '').join('\n')) === 'scam') return no('scam', 'This looks like a scam, so nothing goes out from here.', 409);
    if (!inTime(when(last.created_time)) || !from.id) return no('late', 'Instagram\u2019s 24 hours are over. Answer in Instagram.', 409);
    const claim = await db.prepare("INSERT INTO message_draft (id, ch, at, draft, state, upd) VALUES (?1, ?2, ?3, ?4, 'sending', ?5) ON CONFLICT(id) DO UPDATE SET state = 'sending', draft = ?4, upd = ?5 WHERE state != 'sending' OR upd < ?6").bind(b.id, b.ch, when(last.created_time), text, iso(), when(now() - STUCK)).run();
    if (!claim.meta || claim.meta.changes !== 1) return no('sending', 'This reply is already on its way.', 409);
    const back = (state) => db.prepare('UPDATE message_draft SET state = ?2, upd = ?3 WHERE id = ?1').bind(b.id, state, iso()).run();
    const s = await ask(key.token, '/me/messages', {}, { recipient: { id: String(from.id) }, message: { text } }); if (s.message_id || s.recipient_id) { await drop(); await less(b.ch); return json({ ok: true, at: iso() }); }
    if (s.status >= 400 && s.status < 500) { await back('ready'); return json({ error: 'refused', why: 'Instagram refused the reply. Nothing was sent.', code: s.bad }, 502); }
    const again = await read(), end = again && again[again.length - 1]; if (end && own((end.from || {}).username) && String(end.message || '').trim() === text) { await drop(); await less(b.ch); return json({ ok: true, at: when(end.created_time) }); }
    await back('unclear'); return no('unclear', 'Instagram gave no clear answer. Look at the chat in Instagram before you try again.', 502);
  }
  async function news() { const db = await marksDb(env); if (!db) return {}; return Object.fromEntries(((await db.prepare('SELECT ch, n FROM message_mark WHERE n > 0').all()).results || []).map((r) => [r.ch, r.n])); }
  // the caller has already checked the sign-in (the client's own account)
  async function api(request, p) {
    try {
      if (!env.DB) return no('unavailable', 'Messages could not load right now.', 503);
      if (request.method === 'GET' && p === '/api/messages/todo') return deps.box ? json(await todo()) : no('not-found', 'Not found.', 404);
      if (request.method === 'GET') { const ch = new URL(request.url).searchParams.get('ch'); return p === '/api/messages' && deps.channels.includes(ch) ? json(await list(ch)) : no('not-found', 'Not found.', 404); }
      if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return no('forbidden', 'Not allowed.', 403);
      if (p === '/api/messages/check') { const b = await request.json().catch(() => null); return json(await check(!!(b && b.often))); }
      if (p === '/api/messages/reply' || (p === '/api/messages/drafts' && deps.box)) { const b = await request.json().catch(() => null); return b && typeof b === 'object' ? (p.endsWith('reply') ? await reply(b) : await drafts(b)) : no('bad-request', 'Nothing was sent.', 400); }
      if (p === '/api/messages/seen') { const b = await request.json().catch(() => null); return b && deps.channels.includes(b.ch) && await seen(b.ch, b.at) ? json({ ok: true }) : no('bad-request', 'Which channel?', 400); }
      return no('not-found', 'Not found.', 404);
    } catch { return no('unavailable', 'Messages could not load right now.', 503); }
  }
  return { list, seen, check, news, api };
}
