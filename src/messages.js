// Instagram direct messages in the app's Library (client, 27 Dec 2026). Reading only: nothing here accepts, answers, marks as read or deletes anything on Instagram.
// NOTHING OF A MESSAGE IS KEPT: when the client opens Messages the worker asks Instagram, passes the answer on and forgets it. The database holds one small row per
// channel: when the newest message came, how many chats are new, when he last looked. No text, no name, no id. Never write any of them to a log.
// Once a day the 6 PM number read (GitHub, ig-collect.yml) knocks on /api/messages/check, and about once an hour in the daytime for the channels in deps.often
// (Aquarii Technologies, client 29 Dec 2026: Instagram gives 24 hours to answer an owner who writes in); the worker does the asking, so no message passes through GitHub.
// The client's own sign-in only (worker.js). Instagram's limits: a request older than 30 days is not returned; the last 20 messages of a chat. Test: scripts/qa/messages-test.mjs
const IG = 'https://graph.instagram.com', DAY = 864e5, CHATS = 8, LINES = 5, BACK = 20;
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const READY = new WeakSet();
async function marksDb(env) {
  if (!env.DB) return null; if (READY.has(env.DB)) return env.DB;
  await env.DB.prepare('CREATE TABLE IF NOT EXISTS message_mark (ch TEXT PRIMARY KEY, newest TEXT, n INTEGER NOT NULL DEFAULT 0, seen TEXT NOT NULL, checked TEXT, why TEXT)').run();
  READY.add(env.DB); return env.DB;
}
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
// deps = { channels: [ch], often: [ch], key(ch) -> { token, account } | null, ours: [our usernames], notify(chs, key), fetch, now }
export function messages(env, deps) {
  const now = () => (deps.now ? deps.now() : Date.now()), iso = () => new Date(now()).toISOString(), net = deps.fetch || fetch, ours = new Set(deps.ours.map((x) => String(x).toLowerCase()));
  const own = (n) => ours.has(String(n || '').toLowerCase()), when = (x) => new Date(x).toISOString();   // Instagram writes +0000
  async function ask(token, path, q) {   // -> the answer, or { bad: code }; only the fields named below are ever used, never Instagram's own "next" link (it holds the key)
    const u = new URL(IG + path); for (const [k, v] of Object.entries(q)) u.searchParams.set(k, v);
    try { const r = await net(u.toString(), { headers: { Authorization: 'Bearer ' + token }, signal: AbortSignal.timeout(10000) }), j = await r.json().catch(() => null); return !r.ok || !j || j.error ? { bad: Number(j && j.error && j.error.code) || r.status } : j; } catch { return { bad: 'network' }; }
  }
  // the chats with people outside the studio, newest first. The daily look (only = since when) asks for times and senders, never for the words
  async function chats(ch, only) {
    const key = await deps.key(ch); if (!key) return { why: 'not-connected' };
    const l = await ask(key.token, '/me/conversations', { platform: 'instagram', limit: '25', fields: 'id,updated_time,participants' }); if (!Array.isArray(l.data)) return { why: 'unread' };
    const them = (c) => (((c.participants || {}).data) || []).map((x) => x.username).filter((n) => n && !own(n));
    const l2 = l.data.filter((c) => c.id && c.updated_time && (them(c).length || !((c.participants || {}).data || []).length) && (!only || when(c.updated_time) > only)).sort((a, b) => (when(a.updated_time) < when(b.updated_time) ? 1 : -1)), take = l2.slice(0, CHATS);
    const got = await Promise.all(take.map((c) => ask(key.token, '/' + encodeURIComponent(c.id), { fields: `messages.limit(${BACK}){created_time,from${only ? '' : ',message'}}` })));
    let part = false; const out = [];
    take.forEach((c, i) => { const m = (got[i].messages || {}).data; if (!Array.isArray(m)) { part = true; return; }
      const lines = m.filter((x) => x.created_time).map((x) => ({ at: when(x.created_time), us: own((x.from || {}).username), text: String(x.message || '').slice(0, 2000) })).sort((a, b) => (a.at < b.at ? -1 : 1)); if (!lines.length) return;
      const name = them(c)[0] || (m.map((x) => (x.from || {}).username).find((n) => n && !own(n))) || null, last = lines.filter((x) => !x.us).pop();
      if (last) out.push({ ch, name, known: lines.some((x) => x.us), at: lines[lines.length - 1].at, last: last.at, lines: only ? [] : lines.slice(-LINES), answered: lines[lines.length - 1].us, guess: only ? null : guess(lines.filter((x) => !x.us).map((x) => x.text).join('\n')) }); });
    return { chats: out, more: l2.length > take.length, part };
  }
  const mark = (db, ch) => db.prepare('SELECT * FROM message_mark WHERE ch = ?1').bind(ch).first();
  const isNew = (c, seen) => !c.answered && c.last > seen;
  // one channel, asked for when he opens it; what is new stays marked in this answer, and is then counted as seen (the app says so once it is on screen)
  async function list(ch) {
    const db = await marksDb(env), m = await mark(db, ch), seen = (m && m.seen) || when(now() - 7 * DAY), r = await chats(ch); if (!r.chats) return { ch, why: r.why, chats: [] };
    return { ch, chats: r.chats.map((c) => ({ ...c, fresh: isNew(c, seen) })), more: r.more, part: r.part, at: iso() };
  }
  async function seen(ch, at) {
    const t = Math.min(now(), Date.parse(at)), db = await marksDb(env); if (!Number.isFinite(t)) return false;
    await db.prepare('INSERT INTO message_mark (ch, n, seen) VALUES (?1, 0, ?2) ON CONFLICT(ch) DO UPDATE SET n = 0, seen = MAX(seen, ?2)').bind(ch, when(t)).run(); return true;
  }
  // the daily look: counts only, and one notice for all channels that says where, never who or what
  async function check(often) {   // often = the hourly knock: only the channels that are looked at often
    const db = await marksDb(env), had = Object.fromEntries(((await db.prepare('SELECT * FROM message_mark').all()).results || []).map((r) => [r.ch, r])), tell = []; let bad = 0;
    for (const ch of deps.channels) {
      const h = had[ch], quick = (deps.often || []).includes(ch); if (often && !quick) continue;
      if (h && h.checked && now() - Date.parse(h.checked) < (quick ? 50 * 6e4 : 6 * 36e5)) continue;   // a second knock on the same day (in the same hour) asks nothing
      const from = (h && h.seen) || when(now() - 7 * DAY), r = await chats(ch, from), ok = !!r.chats && !r.part, l = (r.chats || []).filter((c) => isNew(c, from)), top = l.map((c) => c.last).sort().pop() || null;
      if (!ok) { bad++; await db.prepare('INSERT INTO message_mark (ch, n, seen, why) VALUES (?1, 0, ?2, ?3) ON CONFLICT(ch) DO UPDATE SET why = ?3').bind(ch, from, r.why || 'part').run(); continue; }   // not read: the old count stays, and the next knock tries again
      if (top && (!h || !h.newest || top > h.newest)) tell.push([ch, top]);
      await db.prepare('INSERT INTO message_mark (ch, newest, n, seen, checked, why) VALUES (?1, ?2, ?3, ?4, ?5, NULL) ON CONFLICT(ch) DO UPDATE SET newest = COALESCE(?2, newest), n = ?3, checked = ?5, why = NULL').bind(ch, top, l.length, from, iso()).run();
    }
    if (tell.length && deps.notify) { try { await deps.notify(tell.map((x) => x[0]), 'message:' + tell.map((x) => x.join('@')).join('|')); } catch { /* the mark in the app is there either way */ } }
    return { ok: !bad, unread: bad };   // this goes to a public log: not even how many are new
  }
  async function news() { const db = await marksDb(env); if (!db) return {}; return Object.fromEntries(((await db.prepare('SELECT ch, n FROM message_mark WHERE n > 0').all()).results || []).map((r) => [r.ch, r.n])); }
  // the caller has already checked the sign-in (the client's own account)
  async function api(request, p) {
    const no = (code, why, s) => json({ error: code, why }, s);
    try {
      if (!env.DB) return no('unavailable', 'Messages could not load right now.', 503);
      if (request.method === 'GET') { const ch = new URL(request.url).searchParams.get('ch'); return p === '/api/messages' && deps.channels.includes(ch) ? json(await list(ch)) : no('not-found', 'Not found.', 404); }
      if (request.method !== 'POST' || request.headers.get('X-Requested-With') !== 'reel') return no('forbidden', 'Not allowed.', 403);
      if (p === '/api/messages/check') { const b = await request.json().catch(() => null); return json(await check(!!(b && b.often))); }
      if (p === '/api/messages/seen') { const b = await request.json().catch(() => null); return b && deps.channels.includes(b.ch) && await seen(b.ch, b.at) ? json({ ok: true }) : no('bad-request', 'Which channel?', 400); }
      return no('not-found', 'Not found.', 404);
    } catch { return no('unavailable', 'Messages could not load right now.', 503); }
  }
  return { list, seen, check, news, api };
}
