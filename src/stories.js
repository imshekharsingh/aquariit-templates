// STORIES TO APPROVE before a film is made (client, 1 Jan 2027: "let's find a way to finalize the storyline first before we make the video out of it"). Tech, Turns Out, One Last Thing.
// A story is a question of its own kind in the list "Needs you" (owner_asks, src/worker.js): first of all the draft film (a simple layout, a small MP4 with sound), then the day we
// recommend and the day he answers by, what the viewer thinks afterwards, the scenes, the sources behind one line. The draft lives under c/li/ in the private store, never under v/: no film list, no uploader ever sees it.
// TWO KINDS, one list: a story alone (text; yes = make a draft of it) and a story with its draft film (yes = make the final film). The same id goes from the first to the second with its new version.
// Two answers: "yes" or "change: <his words>", always for the version he saw; a new version takes the old answer away and asks again. The repository is public, so a story never goes into it: it arrives
// in the locked box of src/linkedin.js ({ story: true, ... } and the file), sent by scripts/stories.mjs; the studio hears only the id and "yes" or "change", the words are read back locked.
// The look: templates/studio/index.html "STORIES". Test: scripts/qa/stories-test.mjs
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const no = (code, why, s = 400) => json({ error: code, why }, s), KEEP = 30 * 864e5;
export const STORY_ID = /^story-[a-z0-9][a-z0-9-]{1,40}$/, STORY_CH = ['tech', 'c3', 'story', 'web', 'toggle', 'aquarii'], MAX_SCENES = 12;
const VER = /^[a-z0-9]{4,40}$/, ISO = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+05:30$/, WD = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], DAY = 864e5;
// THE DAYS (client 1 Jan 2027: "add a recommended time ... and this is my window for you to confirm"). posts = the day and time we recommend; the answer is needed two days before (LEAD). No answer by then: the
// recommended day moves to the channel's next posting day (days, from studio.json) that leaves him the two days and that no other story of the channel has. Worked out when read, never by a timer:
// silence makes nothing, posts nothing and writes nothing.
export const LEAD = 2 * DAY;
const ist = (t) => new Date(t + 198e5).toISOString().slice(0, 19) + '+05:30';
export function storyDays(open, taken, now) {   // open = [{ id, channel, posts, days }], taken = ['channel 2027-01-13', ...]; gives { id: { posts, due, late } }
  const out = {}, held = new Set(taken), key = (s, t) => s.channel + ' ' + ist(t).slice(0, 10), on = (s, t) => !s.days || !s.days.length || s.days.includes(WD[new Date(t + 198e5).getUTCDay()]);
  const l = open.filter((s) => Number.isFinite(Date.parse(s.posts))).sort((a, b) => Date.parse(a.posts) - Date.parse(b.posts)), inTime = (s) => Date.parse(s.posts) - LEAD > now;
  for (const s of l.filter(inTime)) held.add(key(s, Date.parse(s.posts)));
  for (const s of l) { const first = Date.parse(s.posts); let t = first; if (!inTime(s)) { do t += DAY; while (t - LEAD <= now || !on(s, t) || held.has(key(s, t))); held.add(key(s, t)); } out[s.id] = { posts: ist(t), due: ist(t - LEAD), late: t === first ? null : ist(first) }; }
  return out;
}
export const storyFile = (id, ver) => `c/li/${id}-${ver}.mp4`;
const isFilm = (b) => !!b && b.length > 12 && String.fromCharCode(...b.subarray(4, 8)) === 'ftyp';
const str = (v, max) => { const t = typeof v === 'string' ? v.trim() : ''; return t && t.length <= max ? t : null; };
export function stories(env, deps) {   // deps = { db() -> the table owner_asks, now }
  const iso = () => new Date(deps.now ? deps.now() : Date.now()).toISOString(), bodyOf = (r) => { try { return JSON.parse(r.body); } catch { return {}; } };
  const drop = async (b, id) => { if (b.ver) try { await env.REELS.delete(storyFile(id, b.ver)); } catch { /* one small file stays */ } };
  // m = the opened box, file = the draft film. The answer goes to a public log: never a word of the story
  async function load(m, file) {
    const db = await deps.db(), id = String(m.id || ''); if (!STORY_ID.test(id)) return no('id', 'The story has no usable id (story-...).');
    const had = await db.prepare('SELECT body FROM owner_asks WHERE id = ?1').bind(id).first(), old = had ? bodyOf(had) : {};
    if (m.remove === true) { if (had) { await db.prepare('DELETE FROM owner_asks WHERE id = ?1').bind(id).run(); await drop(old, id); } return json({ ok: true, removed: !!had }); }
    const title = str(m.title, 90), why = m.takeaway ? str(m.takeaway, 240) : '', sc = Array.isArray(m.scenes) ? m.scenes : [], scenes = sc.map((s) => s && ({ at: str(s.at, 30), name: str(s.name, 80), text: str(s.text, 900), say: str(s.say, 300) }));
    if (!STORY_CH.includes(m.channel)) return no('channel', 'The story has no channel of ours.'); if (!VER.test(String(m.version || ''))) return no('version', 'The story has no version.');
    if (!title || why === null) return no('title', 'The title is missing, or title or takeaway is too long.'); if (!scenes.length || scenes.length > MAX_SCENES || scenes.some((s) => !s || !s.text)) return no('scenes', `One to ${MAX_SCENES} scenes, each with its text.`);
    const film = !!(file && file.length), days = Array.isArray(m.days) ? m.days.filter((d) => WD.includes(d)) : []; if (film && !isFilm(file)) return no('file', 'The draft film is no MP4.');
    if (film || m.posts) { const posts = Date.parse(m.posts); if (!ISO.test(m.posts || '') || !Number.isFinite(posts)) return no('posts', 'The recommended day and time is missing (2027-01-13T13:00:00+05:30).');
      if (posts - LEAD <= Date.parse(iso())) return no('posts', 'The recommended day must leave two days for the answer.'); if (days.length && !days.includes(WD[new Date(posts + 198e5).getUTCDay()])) return no('posts', 'The channel does not post on that day of the week.'); }
    const sources = m.sources == null || m.sources === '' ? null : str(m.sources, 4000); if (m.sources && !sources) return no('sources', 'The sources are too long.');
    if (film) await env.REELS.put(storyFile(id, m.version), file, { httpMetadata: { contentType: 'video/mp4' } });
    const body = JSON.stringify({ question: title, why, kind: 'story', draft: film, making: !film && m.making === true, posts: m.posts || null, days, channel: m.channel, ver: m.version, scenes, note: str(m.note, 300), sources });
    // the same version again keeps an answer; another version asks again
    await db.prepare('INSERT INTO owner_asks (id, body, created) VALUES (?1, ?2, ?3) ON CONFLICT(id) DO UPDATE SET body = excluded.body' + (old.ver === m.version ? '' : ', created = excluded.created, answer = NULL, answered_at = NULL')).bind(id, body, iso()).run();
    if (old.ver && old.ver !== m.version) await drop(old, id);
    const gone = (await db.prepare("SELECT id, body FROM owner_asks WHERE id LIKE 'story-%' AND answered_at < ?1").bind(new Date(Date.parse(iso()) - KEEP).toISOString()).all()).results || [];
    for (const g of gone) { await db.prepare('DELETE FROM owner_asks WHERE id = ?1').bind(g.id).run(); await drop(bodyOf(g), g.id); }
    return json({ ok: true, version: m.version, picture: film });
  }
  // the open questions with each story's days put in. Only when a story is late are the other stories read: a few rows
  async function dated(asks) {
    const own = (l) => l.filter((a) => a.kind === 'story' && a.posts), mine = own(asks); if (!mine.length) return asks; const now = Date.parse(iso()); let open = mine, taken = [];
    if (mine.some((a) => Date.parse(a.posts) - LEAD <= now)) { const l = ((await (await deps.db()).prepare("SELECT id, body, answer FROM owner_asks WHERE id LIKE 'story-%'").all()).results || []).map((r) => ({ ...bodyOf(r), id: r.id, answer: r.answer }));
      open = own(l.filter((a) => a.answer == null)); taken = l.filter((a) => a.answer === 'yes' && a.posts).map((a) => a.channel + ' ' + a.posts.slice(0, 10)); }
    const d = storyDays(open, taken, now); return asks.map((a) => (d[a.id] ? { ...a, ...d[a.id] } : a));
  }
  // his tap. b = { answer: 'yes' | 'change', note, ver }; a story that changed while he read it takes no answer
  async function answer(id, b) {
    const db = await deps.db(), r = await db.prepare('SELECT body, answer FROM owner_asks WHERE id = ?1').bind(id).first(); if (!r) return no('not-found', 'That story is no longer there.', 404);
    const s = bodyOf(r), note = String((b && b.note) || '').trim().slice(0, 900); if (!b || !['yes', 'change'].includes(b.answer)) return no('bad-request', 'Yes or change?'); if (b.ver !== s.ver) return no('changed', 'This story changed a moment ago. Please read it again.', 409);
    if (b.answer === 'change' && !note) return no('note', 'Say in a few words what to change.');
    const day = r.answer == null ? ((await dated([{ id, ...s }]))[0] || {}).posts || s.posts : s.posts;   // a yes that comes late is a yes for the day the card shows
    const w = await db.prepare('UPDATE owner_asks SET answer = ?2, answered_at = ?3, body = ?5 WHERE id = ?1 AND answer IS NULL AND body = ?4').bind(id, b.answer === 'yes' ? 'yes' : 'change: ' + note, iso(), r.body, JSON.stringify({ ...s, posts: day })).run();
    return json({ ok: true, stored: !!(w.meta && w.meta.changes), channel: s.channel, draft: !!s.draft, posts: day });
  }
  // the draft film. An iPhone plays a film only when it can ask for a part of it
  async function file(request, u) {
    const id = u.searchParams.get('id') || '', v = u.searchParams.get('v') || '', key = storyFile(id, v), gone = () => no('not-found', 'That file is no longer there.', 404);
    if (!STORY_ID.test(id) || !VER.test(v) || !env.REELS) return gone(); const h = { 'Content-Type': 'video/mp4', 'Cache-Control': 'private, max-age=86400', 'X-Content-Type-Options': 'nosniff', 'Accept-Ranges': 'bytes' };
    const q = /^bytes=(\d{1,12})-(\d{0,12})$/.exec(request.headers.get('Range') || ''); if (!q) { const o = await env.REELS.get(key); return o ? new Response(o.body, { headers: { ...h, 'Content-Length': String(o.size) } }) : gone(); }
    const head = await env.REELS.head(key); if (!head) return gone(); const from = +q[1], to = Math.min(q[2] ? +q[2] : head.size - 1, head.size - 1); if (from > to) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${head.size}` } });
    const o = await env.REELS.get(key, { range: { offset: from, length: to - from + 1 } }); return o ? new Response(o.body, { status: 206, headers: { ...h, 'Content-Length': String(to - from + 1), 'Content-Range': `bytes ${from}-${to}/${head.size}` } }) : gone();
  }
  // for the studio: every story with its answer (the run that asks prints it locked)
  async function list() { const l = (await (await deps.db()).prepare("SELECT id, body, created, answer, answered_at FROM owner_asks WHERE id LIKE 'story-%' ORDER BY created DESC LIMIT 60").all()).results || [];
    const now = await dated(l.filter((r) => r.answer == null).map((r) => ({ id: r.id, ...bodyOf(r) }))), d = Object.fromEntries(now.map((a) => [a.id, a]));
    return json({ stories: l.map((r) => { const b = { ...bodyOf(r), ...(d[r.id] || {}) }; return { id: r.id, channel: b.channel, title: b.question, version: b.ver, draft: !!b.draft, posts: b.posts, due: b.due || null, late: b.late || null, answer: r.answer, at: r.answered_at }; }) }); }
  async function api(request, p) {
    try { const u = new URL(request.url); if (!env.DB) return no('unavailable', 'The stories could not load right now.', 503);
      if (request.method === 'GET') return p === '/api/stories' ? await list() : p === '/api/stories/file' ? await file(request, u) : no('not-found', 'Not found.', 404);
      return no('not-found', 'Not found.', 404); } catch { return no('unavailable', 'The stories could not load right now.', 503); }
  }
  return { api, load, answer, dated };
}
