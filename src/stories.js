// STORIES TO APPROVE before a film is made (client, 1 Jan 2027: "let's find a way to finalize the storyline first before we make the video out of it"). Tech, Turns Out, One Last Thing.
// A story is a question of its own kind in the list "Needs you" (owner_asks, src/worker.js): title, what the viewer thinks afterwards, the scenes, the sources behind one line, and first of all a rough moving version
// (client, 1 Jan: he judges a story as a reel; a small MP4 with sound) or one picture. Both live under c/li/ in the private store, never under v/: no film list, no uploader ever sees them.
// Two answers: "yes" or "change: <his words>", always for the version he saw; a new version takes the old answer away and asks again. The repository is public, so a story never goes into it: it arrives
// in the locked box of src/linkedin.js ({ story: true, ... } and the file), sent by scripts/stories.mjs; the studio hears only the id and "yes" or "change", the words are read back locked.
// The look: templates/studio/index.html "STORIES". Test: scripts/qa/stories-test.mjs
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const no = (code, why, s = 400) => json({ error: code, why }, s), KEEP = 30 * 864e5, PNG = [137, 80, 78, 71, 13, 10, 26, 10];
export const STORY_ID = /^story-[a-z0-9][a-z0-9-]{1,40}$/, STORY_CH = ['tech', 'c3', 'story', 'web', 'toggle', 'aquarii'], MAX_SCENES = 12;
const VER = /^[a-z0-9]{4,40}$/, DUE = /T.*(Z|[+-]\d{2}:\d{2})$/;
export const storyFile = (id, ver, kind) => `c/li/${id}-${ver}.${kind === 'video' ? 'mp4' : 'png'}`;
// what a file is by its first bytes
const kindOf = (b) => (!b || !b.length ? null : PNG.every((x, i) => b[i] === x) ? 'picture' : b.length > 12 && String.fromCharCode(...b.subarray(4, 8)) === 'ftyp' ? 'video' : 'other');
const str = (v, max) => { const t = typeof v === 'string' ? v.trim() : ''; return t && t.length <= max ? t : null; };
export function stories(env, deps) {   // deps = { db() -> the table owner_asks, now }
  const iso = () => new Date(deps.now ? deps.now() : Date.now()).toISOString(), bodyOf = (r) => { try { return JSON.parse(r.body); } catch { return {}; } };
  const drop = async (b, id) => { if (b.media && b.ver) try { await env.REELS.delete(storyFile(id, b.ver, b.media)); } catch { /* one small file stays */ } };
  // m = the opened box, file = the rough film or the picture, or nothing. The answer goes to a public log: never a word of the story
  async function load(m, file) {
    const db = await deps.db(), id = String(m.id || ''); if (!STORY_ID.test(id)) return no('id', 'The story has no usable id (story-...).');
    const had = await db.prepare('SELECT body FROM owner_asks WHERE id = ?1').bind(id).first(), old = had ? bodyOf(had) : {};
    if (m.remove === true) { if (had) { await db.prepare('DELETE FROM owner_asks WHERE id = ?1').bind(id).run(); await drop(old, id); } return json({ ok: true, removed: !!had }); }
    const title = str(m.title, 90), why = str(m.takeaway, 240), sc = Array.isArray(m.scenes) ? m.scenes : [], scenes = sc.map((s) => s && ({ at: str(s.at, 30), name: str(s.name, 80), text: str(s.text, 900), say: str(s.say, 300) }));
    if (!STORY_CH.includes(m.channel)) return no('channel', 'The story has no channel of ours.'); if (!VER.test(String(m.version || ''))) return no('version', 'The story has no version.');
    if (!title || !why) return no('title', 'The title or the takeaway is missing or too long.'); if (!scenes.length || scenes.length > MAX_SCENES || scenes.some((s) => !s || !s.text)) return no('scenes', `One to ${MAX_SCENES} scenes, each with its text.`);
    if (!DUE.test(m.due || '') || !Number.isFinite(Date.parse(m.due))) return no('due', 'By when is the answer needed?'); const sources = m.sources == null || m.sources === '' ? null : str(m.sources, 4000); if (m.sources && !sources) return no('sources', 'The sources are too long.');
    const media = kindOf(file); if (media === 'other') return no('file', 'The file is no MP4 and no PNG.'); if (media) await env.REELS.put(storyFile(id, m.version, media), file, { httpMetadata: { contentType: media === 'video' ? 'video/mp4' : 'image/png' } });
    const body = JSON.stringify({ question: title, why, kind: 'story', due: m.due, channel: m.channel, ver: m.version, scenes, sources, media, alt: str(m.alt, 300) });
    // the same version again keeps an answer; another version asks again
    await db.prepare('INSERT INTO owner_asks (id, body, created) VALUES (?1, ?2, ?3) ON CONFLICT(id) DO UPDATE SET body = excluded.body' + (old.ver === m.version ? '' : ', created = excluded.created, answer = NULL, answered_at = NULL')).bind(id, body, iso()).run();
    if (old.ver && (old.ver !== m.version || old.media !== media)) await drop(old, id);
    const gone = (await db.prepare("SELECT id, body FROM owner_asks WHERE id LIKE 'story-%' AND answered_at < ?1").bind(new Date(Date.parse(iso()) - KEEP).toISOString()).all()).results || [];
    for (const g of gone) { await db.prepare('DELETE FROM owner_asks WHERE id = ?1').bind(g.id).run(); await drop(bodyOf(g), g.id); }
    return json({ ok: true, version: m.version, picture: !!media });
  }
  // his tap. b = { answer: 'yes' | 'change', note, ver }; a story that changed while he read it takes no answer
  async function answer(id, b) {
    const db = await deps.db(), r = await db.prepare('SELECT body, answer FROM owner_asks WHERE id = ?1').bind(id).first(); if (!r) return no('not-found', 'That story is no longer there.', 404);
    const s = bodyOf(r), note = String((b && b.note) || '').trim().slice(0, 900); if (!b || !['yes', 'change'].includes(b.answer)) return no('bad-request', 'Yes or change?'); if (b.ver !== s.ver) return no('changed', 'This story changed a moment ago. Please read it again.', 409);
    if (b.answer === 'change' && !note) return no('note', 'Say in a few words what to change.');
    const w = await db.prepare('UPDATE owner_asks SET answer = ?2, answered_at = ?3 WHERE id = ?1 AND answer IS NULL AND body = ?4').bind(id, b.answer === 'yes' ? 'yes' : 'change: ' + note, iso(), r.body).run();
    return json({ ok: true, stored: !!(w.meta && w.meta.changes), channel: s.channel });
  }
  // the rough film or the picture. An iPhone plays a film only when it can ask for a part of it
  async function file(request, u) {
    const id = u.searchParams.get('id') || '', v = u.searchParams.get('v') || '', video = u.searchParams.get('k') === 'video', key = storyFile(id, v, video ? 'video' : 'picture'), gone = () => no('not-found', 'That file is no longer there.', 404);
    if (!STORY_ID.test(id) || !VER.test(v) || !env.REELS) return gone(); const h = { 'Content-Type': video ? 'video/mp4' : 'image/png', 'Cache-Control': 'private, max-age=86400', 'X-Content-Type-Options': 'nosniff', 'Accept-Ranges': 'bytes' };
    const q = /^bytes=(\d{1,12})-(\d{0,12})$/.exec(request.headers.get('Range') || ''); if (!q) { const o = await env.REELS.get(key); return o ? new Response(o.body, { headers: { ...h, 'Content-Length': String(o.size) } }) : gone(); }
    const head = await env.REELS.head(key); if (!head) return gone(); const from = +q[1], to = Math.min(q[2] ? +q[2] : head.size - 1, head.size - 1); if (from > to) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${head.size}` } });
    const o = await env.REELS.get(key, { range: { offset: from, length: to - from + 1 } }); return o ? new Response(o.body, { status: 206, headers: { ...h, 'Content-Length': String(to - from + 1), 'Content-Range': `bytes ${from}-${to}/${head.size}` } }) : gone();
  }
  // for the studio: every story with its answer (the run that asks prints it locked)
  async function list() { const l = (await (await deps.db()).prepare("SELECT id, body, created, answer, answered_at FROM owner_asks WHERE id LIKE 'story-%' ORDER BY created DESC LIMIT 60").all()).results || [];
    return json({ stories: l.map((r) => { const b = bodyOf(r); return { id: r.id, channel: b.channel, title: b.question, version: b.ver, answer: r.answer, at: r.answered_at }; }) }); }
  async function api(request, p) {
    try { const u = new URL(request.url); if (!env.DB) return no('unavailable', 'The stories could not load right now.', 503);
      if (request.method === 'GET') return p === '/api/stories' ? await list() : p === '/api/stories/file' ? await file(request, u) : no('not-found', 'Not found.', 404);
      return no('not-found', 'Not found.', 404); } catch { return no('unavailable', 'The stories could not load right now.', 503); }
  }
  return { api, load, answer };
}
