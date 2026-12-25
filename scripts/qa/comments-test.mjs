// Viewers' comments and replies (src/comments.js) against a pretend Instagram and YouTube: only the client's words go out, once, to the right comment;
// a gone, changed or answered comment stops it; an unclear answer is looked up; only our own replies can be deleted. No network, nothing real is touched.
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('COMMENTS TEST: skipped (no node:sqlite)'); process.exit(0); }
const { comments, onlyEmoji } = await import('../../src/comments.js'), { lock } = await import('../private-view.mjs');
const fails = [], ok = (m, c) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails.push(m); };
const sql = new DatabaseSync(':memory:'), plans = new Map();   // every query the app makes, with SQLite's own plan for it
const seen = (q) => { if (!plans.has(q) && !/^CREATE/.test(q)) plans.set(q, sql.prepare('EXPLAIN QUERY PLAN ' + q).all().map((r) => r.detail).join(' | ')); };
const seen2 = (q) => { try { seen(q); } catch { /* a table not made yet: asked again next time */ } };
const stmt = (q, a = []) => (seen2(q), { bind: (...b) => stmt(q, b), run: async () => ({ meta: { changes: Number(sql.prepare(q).run(...a).changes) } }), first: async () => sql.prepare(q).get(...a) || null, all: async () => ({ results: sql.prepare(q).all(...a) }) });
const env = { DB: { prepare: (q) => stmt(q), batch: async (l) => { const o = []; for (const s of l) o.push(await s.run()); return o; } } };
let clock = Date.parse('2026-12-25T09:00:00Z'), next = 900, mode = 'ok', readOk = true; const sent = [];
const live = { ig: { p1: [{ id: 'c1xxx', parentId: null, at: '2026-11-01T09:13:00Z', likes: 1, text: 'What if 14.1?', ours: false }, { id: 'c2xxx', parentId: 'c1xxx', at: '2026-11-02T09:00:00Z', likes: 2, text: '@viewer just make it 14.10', ours: false },
  { id: 'c3xxx', parentId: null, at: '2026-11-03T09:00:00Z', likes: 0, text: '🔥👏', ours: false }, { id: 'c4xxx', parentId: null, at: '2026-11-04T09:00:00Z', likes: 0, text: 'Nice, how?', ours: false }, { id: 'c5xxx', parentId: 'c4xxx', at: '2026-11-05T09:00:00Z', likes: 0, text: 'Like this', ours: true }] },
  yt: { v1: [{ id: 'y1xxx', parentId: null, at: '2026-12-24T09:00:00Z', likes: 0, text: 'Does it work on iPhone?', ours: false }] } };
const where = (id) => Object.values(live).flatMap((s) => Object.values(s)).find((l) => l.some((x) => x.id === id));
const net = async (url, o = {}) => { const u = String(url); sent.push({ url: u, method: o.method, body: o.body && JSON.parse(o.body), auth: o.headers.Authorization });
  if (mode === 'refuse') return new Response('{"error":{"code":10}}', { status: 400 }); if (mode === 'down') throw new Error('network');
  if (o.method === 'DELETE') { const id = decodeURIComponent((/[?&]id=([^&]+)/.exec(u) || /\/([^/?]+)$/.exec(u))[1]), l = where(id); l.splice(l.findIndex((x) => x.id === id), 1); return u.includes('google') ? new Response(null, { status: 204 }) : new Response('{"success":true}'); }
  const b = JSON.parse(o.body), parent = b.snippet ? b.snippet.parentId : /\/([^/]+)\/replies$/.exec(u)[1], id = 'r' + next++ + 'x'; where(parent).push({ id, parentId: parent, at: new Date(clock).toISOString(), likes: 0, text: b.message || b.snippet.textOriginal, ours: true });
  if (mode === 'lost') throw new Error('timeout'); return new Response(JSON.stringify({ id })); };
const app = comments(env, { channels: ['web'], now: () => clock, fetch: net, key: async (s) => (s === 'yt' && mode === 'noyt' ? null : { token: 'T' + s, account: 'us' }),
  posts: async (s) => Object.entries(live[s]).map(([id, l]) => ({ id, count: l.length })), info: async () => ({ 'ig:p1': { reel: 'showreel-19-numbers', title: 'Why?', url: 'u' } }),
  read: async ({ platform, posts }) => posts.map((p) => ({ postId: p.id, complete: readOk, rows: readOk ? structuredClone(live[platform === 'instagram' ? 'ig' : 'yt'][p.id]) : [] })) });
const call = async (p, b, h = { 'X-Requested-With': 'reel' }) => { const r = await app.api(new Request('https://t/api/comments' + p, b ? { method: 'POST', headers: h, body: JSON.stringify(b) } : {}), '/api/comments' + p.split('?')[0]); return { s: r.status, j: await r.json() }; };
const item = async (id) => [...(await call('?site=ig')).j.items, ...(await call('?site=yt')).j.items].find((x) => x.id === id);

await app.tick(); await app.tick(); ok('both platforms are read, one per tick', (await call('?site=ig')).j.items.length === 4 && (await call('?site=yt')).j.items.length === 1); ok('nothing left to read for 30 minutes', (await app.tick()) === null);
ok('states: open, emoji, already replied', (await item('c1xxx')).state === 'open' && (await item('c3xxx')).state === 'emoji' && (await item('c4xxx')).state === 'replied' && (await item('c4xxx')).reply.text === 'Like this');
ok('our own comments are not listed', !(await item('c5xxx'))); ok('emoji test', onlyEmoji('👏👏 !') && !onlyEmoji('Thx'));
clock += 31 * 60e3; readOk = false; live.ig.p1.push({ id: 'c6xxx', parentId: null, at: '2026-12-25T09:01:00Z', likes: 0, text: 'New one', ours: false }); await app.tick(); await app.tick(); ok('a failed read keeps the old comments', (await call('?site=ig')).j.items.length === 4); readOk = true;
clock += 31 * 60e3; await app.tick(); await app.tick(); ok('a new comment shows after the next good read', !!(await item('c6xxx')));

const td = (await call('/todo')).j; ok('todo: only comments that need words', td.items.map((x) => x.id).sort().join() === 'c1xxx,c2xxx,c6xxx,y1xxx' && td.items.find((x) => x.id === 'c2xxx').inReplyTo === 'What if 14.1?');
const box = (l) => ({ box: lock(JSON.stringify(l), td.key).toString('base64') });
ok('locked drafts are saved', (await call('/drafts', box([{ site: 'ig', id: 'c1xxx', text: 'Good catch.', note: 'They ask about 14.1.' }, { site: 'ig', id: 'nope1', text: 'x' }]))).j.saved === 1 && (await item('c1xxx')).draft === 'Good catch.' && (await item('c1xxx')).note === 'They ask about 14.1.');
ok('a tampered box is refused', (await call('/drafts', { box: Buffer.alloc(90, 7).toString('base64') })).s === 400); ok('saving drafts sent nothing', sent.length === 0);

const W = 'Good catch. Show 14.10.', say = (x = {}) => ({ site: 'ig', id: 'c1xxx', text: W, seen: 'What if 14.1?', ...x });
ok('without the app header nothing happens', (await call('/reply', say(), {})).s === 403 && !sent.length); ok('words he did not see are refused', (await call('/reply', say({ seen: 'other' }))).s === 409 && !sent.length); ok('an empty reply is refused', (await call('/reply', say({ text: ' ' }))).s === 400);
readOk = false; ok('no answer from Instagram: nothing sent', (await call('/reply', say())).j.error === 'unread' && !sent.length); readOk = true;
mode = 'refuse'; ok('a refusal is said, and can be tried again', (await call('/reply', say())).j.error === 'refused' && (await item('c1xxx')).state === 'failed' && (await item('c1xxx')).draft === W); mode = 'ok'; sent.length = 0;
const two = await Promise.all([call('/reply', say()), call('/reply', say())]); ok('two taps at once send one reply', sent.length === 1 && two.filter((r) => r.s === 200).length === 1);
ok('exact words, exact comment, that account', sent[0].url === 'https://graph.instagram.com/c1xxx/replies' && sent[0].body.message === W && sent[0].auth === 'Bearer Tig'); ok('it shows as replied', (await item('c1xxx')).state === 'replied' && (await item('c1xxx')).reply.text === W);
await call('/reply', say()); ok('a third tap sends nothing', sent.length === 1); ok('the answer to one comment does not mark the other in the same conversation', (await item('c2xxx')).state === 'open');
await call('/reply', { site: 'ig', id: 'c2xxx', text: 'Yes.', seen: '@viewer just make it 14.10' }); ok("a viewer's reply is answered in its conversation", sent[1].url.endsWith('/c1xxx/replies'));
live.ig.p1.find((x) => x.id === 'c6xxx').text = 'Edited'; ok('a changed comment stops it', (await call('/reply', { site: 'ig', id: 'c6xxx', text: 'Hi', seen: 'New one' })).j.error === 'changed' && sent.length === 2);
mode = 'lost'; const lost = await call('/reply', { site: 'ig', id: 'c6xxx', text: 'Hi', seen: 'Edited' }); ok('sent but no answer: found, not sent again', lost.s === 200 && sent.length === 3); mode = 'ok';
mode = 'down'; ok('unclear is said', (await call('/reply', { site: 'yt', id: 'y1xxx', text: 'Yes', seen: 'Does it work on iPhone?' })).j.error === 'unclear' && (await item('y1xxx')).state === 'unclear'); mode = 'ok'; sent.length = 0;
await call('/reply', { site: 'yt', id: 'y1xxx', text: 'Yes', seen: 'Does it work on iPhone?' }); ok('YouTube reply', sent.length === 1 && sent[0].url.startsWith('https://www.googleapis.com/youtube/v3/comments?') && sent[0].body.snippet.parentId === 'y1xxx' && sent[0].body.snippet.textOriginal === 'Yes'); sent.length = 0;

ok("a viewer's comment can't be deleted", (await call('/delete', { site: 'ig', id: 'c1xxx' })).j.error === 'not-ours' && !sent.length);
mode = 'refuse'; const rid = (await item('c1xxx')).reply.id; ok('a refused delete is said, the reply stays', (await call('/delete', { site: 'ig', id: rid })).j.error === 'refused' && (await item('c1xxx')).state === 'replied'); mode = 'ok'; sent.length = 0;
ok('delete our reply', (await call('/delete', { site: 'ig', id: rid })).s === 200 && sent[0].method === 'DELETE' && sent[0].url.endsWith('/' + rid) && (await item('c1xxx')).state === 'deleted');
ok('after a delete he can reply again', (await call('/reply', say())).s === 200); const yr = (await item('y1xxx')).reply.id; ok('YouTube delete', (await call('/delete', { site: 'yt', id: yr })).s === 200 && sent.at(-1).url.includes('comments?id=' + yr));
await call('/skip', { site: 'ig', id: 'c3xxx' }); ok('skip', (await item('c3xxx')).state === 'skipped'); await call('/drafts', box([{ site: 'ig', id: 'c3xxx', text: 'Thanks' }])); ok('a new draft never undoes a skip', (await item('c3xxx')).state === 'skipped'); await call('/skip', { site: 'ig', id: 'c3xxx', undo: true }); ok('undo skip', (await item('c3xxx')).state === 'ready');
live.yt.v1.push({ id: 'y2xxx', parentId: null, at: '2026-12-25T10:00:00Z', likes: 0, text: 'Old', ours: false }); clock += 31 * 60e3; await app.tick(); await app.tick(); const had = !!(await item('y2xxx')); readOk = false; clock += 30 * 864e5; await app.tick(); ok('a YouTube comment not read again for 30 days is removed, Instagram stays', had && !(await item('y2xxx')) && !!(await item('c1xxx'))); readOk = true;
{ const one = (await call('?ig=p1')).j; ok('one reel: only its comments, with their answers', one.items.length === 5 && one.items.every((x) => x.post === 'p1') && one.items.find((x) => x.id === 'c4xxx').state === 'replied' && one.items.find((x) => x.id === 'c2xxx').of === 'What if 14.1?');
  const put = sql.prepare("INSERT INTO comment_row VALUES ('ig', ?, 'web', 'p9', NULL, ?, 0, 'more', 0)"); for (let i = 0; i < 120; i++) put.run('m' + (1000 + i), new Date(Date.parse('2026-12-01T00:00:00Z') + i * 6e4).toISOString());
  await call('/drafts', box([{ site: 'ig', id: 'c1xxx', text: 'x' }])); sql.prepare("INSERT INTO comment_reply (site, id, draft, state, at) VALUES ('ig', 'm1000', 'Old one', 'ready', '2026-12-01')").run();
  const all = new Set(); let q = '', n = 0, first = null; do { const l = (await call('?site=ig&ch=web' + q)).j; first ||= l; l.items.forEach((x) => all.add(x.id)); q = l.more ? '&before=' + l.more : ''; n++; } while (q && n < 9);
  ok('a page at a time, nothing missed, a waiting draft always on the first page', n === 3 && all.size === 125 && first.items.length <= 100 && first.items.some((x) => x.id === 'm1000')); }
const slow = [...plans].filter(([, p]) => /SCAN (?!comment_read\b)/.test(p)); ok(`no query reads a whole table (${plans.size} checked)`, plans.size > 15 && !slow.length); for (const x of slow) console.log(x);
const noise = JSON.stringify(sql.prepare('SELECT * FROM comment_read').all()); ok('the read log holds no comment text', !/14\.1|iPhone/.test(noise));
console.log(fails.length ? `COMMENTS TEST: FAIL (${fails.length})` : 'COMMENTS TEST: PASS'); process.exit(fails.length ? 1 : 0);
