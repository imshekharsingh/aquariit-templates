// App look-board test (client, 16 Dec 2026; design/storyboard-first.md rule 6): before any draft, every channel, the client picks one of 2-4 looks, then
// answers a 5 s silent clip. 1. lookStatus / lookText / clipText from templates/index.html; 2. the page structure; 3. the Worker: board and clip uploads (STAGE_KEY),
// numbering, the list with the client's answers read from Feedback, serving the pictures, the "look" push type; 4. scripts/look-board.mjs statusLine.
// Run: node scripts/qa/app-look-test.mjs
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8');
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const a = html.indexOf('// TODAY-START'), b = html.indexOf('// TODAY-END');
const { lookStatus, lookText, clipText } = new Function(html.slice(a, b) + '; return { lookStatus, lookText, clipText };')();
const B = (react, clips) => ({ reel: 'showreel-x-y', n: 2, options: [{ id: 'A' }, { id: 'B' }, { id: 'C' }], react, clips: clips || [] });
ok('no answer: Pick a look, waiting on the client', lookStatus(B(null)).k === 'pick' && lookStatus(B(null)).wait && /A, B, C/.test(lookStatus(B(null)).t));
ok('None of these: a new board, not waiting', lookStatus(B({ v: 'None', at: '1' })).k === 'none' && !lookStatus(B({ v: 'None' })).wait);
ok('picked, no clip yet: the clip is in progress', lookStatus(B({ v: 'B', at: '2026-12-16T10:00:00Z' })).t === 'You picked B. The 5 s clip is in progress');
ok('a clip after the pick with no answer waits on the client', lookStatus(B({ v: 'B', at: '2026-12-16T10:00:00Z' }, [{ m: 1, at: '2026-12-16T11:00:00Z' }])).k === 'clip' && lookStatus(B({ v: 'B', at: '2026-12-16T10:00:00Z' }, [{ m: 1, at: '2026-12-16T11:00:00Z' }])).wait);
ok('a new pick made after the clip waits for a new clip', lookStatus(B({ v: 'C', at: '2026-12-16T12:00:00Z' }, [{ m: 1, at: '2026-12-16T11:00:00Z' }])).k === 'picked');
ok('clip Good: the draft is next; clip Not yet: a new clip', lookStatus(B({ v: 'B', at: '1' }, [{ m: 1, at: '2', react: { v: 'good' } }])).k === 'clip-good' && lookStatus(B({ v: 'B', at: '1' }, [{ m: 1, at: '2', react: { v: 'notyet' } }])).k === 'clip-notyet');
ok('Feedback texts: a pick, a pick with a note (one line), none with a note, clip Good / Not yet', lookText('showreel-x-y', 2, 'B', '') === 'LOOK showreel-x-y #2: B' && lookText('showreel-x-y', 2, 'B', 'warmer\nbutton') === 'LOOK showreel-x-y #2: B — warmer button'
  && lookText('showreel-x-y', 2, 'None', 'all too dark') === 'LOOK showreel-x-y #2: None: all too dark' && clipText('showreel-x-y', 2, 1, 'good') === 'CLIP showreel-x-y #2.1: Good' && clipText('showreel-x-y', 2, 3, 'notyet', 'slower') === 'CLIP showreel-x-y #2.3: Not yet: slower');
ok('page: the look block sits above the draft block, with pick buttons, None of these, and the silent clip', html.indexOf("lkb.id = 'r-look'") > 0 && html.indexOf("lkb.id = 'r-look'") < html.indexOf("drb.id = 'r-draft'") && /function rLook\(/.test(html) && /'Pick ' \+ o\.id/.test(html) && /'None of these'/.test(html) && /v\.muted = true/.test(html));
ok('page: the safe look and the studio pick are labelled; a picture opens full size', /'Current look'/.test(html) && /'Studio(\\u2019|\u2019)s pick'/.test(html) && /a\.target = '_blank'/.test(html));
ok('Today: a waiting board is the studio\'s step, never a prompt (20 Dec 2026 posting plan): no Pick a look / Watch the clip buttons, the wait bar lists questions only', /list = \[\], lw = \[\]/.test(html) && !/act: 'Pick a look'/.test(html) && !/act: 'Watch the clip'/.test(html) && /t: lk\.k === 'clip' \? 'Checking the motion' : 'Setting the look'/.test(html));
{ const { pocKind } = new Function(html.slice(a, b) + '; return { pocKind };')();
  ok('Tools we tried: status words map to Adopted / In part / Not adopted / Blocked', pocKind('adopted') === 'yes' && pocKind('adopted in part') === 'part' && pocKind('not pursued (paid)') === 'no' && pocKind('blocked: needs an install') === 'blocked');
  ok('Tools we tried: the panel reads /api/pocs from design/tool-pocs.json', /id="pocs"/.test(html) && /fetch\('\/api\/pocs'/.test(html) && /design\/tool-pocs\.json/.test(readFileSync(new URL('../../src/worker.js', import.meta.url), 'utf8'))); }
ok('one track: the card status follows the look board (pick, clip, then building the draft)', /look: lb && !lookDone\(lb\) \? lookStatus\(lb\) : null/.test(html) && /'Building the draft'/.test(html));
ok('phone: pick buttons are 48 px tall', /\.lkopt \.btn,\.lknone\{[^}]*min-height:48px/.test(html));
ok('the notification switch is listed', /\['look', 'A look board or 5 s clip/.test(html));

let DatabaseSync;
try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('APP LOOK TEST: worker part skipped (no node:sqlite)'); console.log(bad ? `APP LOOK TEST: ${bad} FAILED` : 'APP LOOK TEST: all passed'); process.exit(bad ? 1 : 0); }
const { default: worker, lookReacts } = await import('../../src/worker.js');
const { NOTIFY_TYPES } = await import('../../src/notify.js');
ok('the "look" push type exists', NOTIFY_TYPES.includes('look'));
const lr = lookReacts([{ body: 'LOOK showreel-x-y #1: A', created: '2026-12-16T09:00:00Z' }, { body: 'LOOK showreel-x-y #1: C — a bit warmer', created: '2026-12-16T10:00:00Z' },
  { body: 'CLIP showreel-x-y #1.2: Not yet: slower', created: '2026-12-16T11:00:00Z' }, { body: 'LOOK showreel-x-y #2: None: too dark', created: '2026-12-16T12:00:00Z' }, { body: 'DRAFT showreel-x-y #1: Good', created: 'x' }]);
ok('the server reads the newest pick per board, its note, None, and clip answers', lr['showreel-x-y'].boards[1].v === 'C' && lr['showreel-x-y'].boards[1].note === 'a bit warmer' && lr['showreel-x-y'].boards[2].v === 'None' && lr['showreel-x-y'].clips['1.2'].v === 'notyet' && lr['showreel-x-y'].clips['1.2'].note === 'slower');
const sql = new DatabaseSync(':memory:');
const stmt = (q) => { let x = []; const o = { bind(...v) { x = v; return o; }, async run() { const r = sql.prepare(q).run(...x); return { meta: { changes: Number(r.changes), last_row_id: Number(r.lastInsertRowid) } }; },
  async first() { return sql.prepare(q).get(...x) || null; }, async all() { return { results: sql.prepare(q).all(...x) }; } }; return o; };
const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const y of l) await y.run(); } };
const store = new Map();
const REELS = { async put(k, buf, o) { store.set(k, { buf, uploaded: new Date(), type: o && o.httpMetadata && o.httpMetadata.contentType }); },
  async list({ prefix }) { return { objects: [...store].filter(([k]) => k.startsWith(prefix)).map(([key, v]) => ({ key, size: v.buf.length, uploaded: v.uploaded })), truncated: false }; },
  async get(k) { const v = store.get(k); return v ? { body: v.buf, size: v.buf.length, uploaded: v.uploaded, httpEtag: '"e"', httpMetadata: { contentType: v.type }, async json() { return JSON.parse(typeof v.buf === 'string' ? v.buf : new TextDecoder().decode(v.buf)); } } : null; },
  async head(k) { const v = store.get(k); return v ? { size: v.buf.length, uploaded: v.uploaded, httpEtag: '"e"' } : null; } };
const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', STAGE_KEY: 'test-key', DB, REELS, ASSETS: { fetch: async () => new Response('{}') } };
const ctx = { waitUntil() {} }, K = { 'X-Stage-Key': 'test-key' };
const lg = await worker.fetch(new Request('https://t/login', { method: 'POST', body: new URLSearchParams({ username: 'u', password: 'p' }) }), env, ctx);
const cookie = (lg.headers.get('Set-Cookie') || '').split(';')[0];
const jpg = Buffer.from(new Uint8Array([0xff, 0xd8, 0xff, 0xe0, ...new Array(200).fill(7)])).toString('base64'), png = Buffer.from(new Uint8Array([0x89, 0x50, 0x4e, 0x47, ...new Array(200).fill(7)])).toString('base64');
const opts = () => [{ id: 'A', line: 'Last approved: espresso + sand', safe: true, img: jpg }, { id: 'b', line: 'Navy + coral accents', img: png }, { id: 'C', line: 'Ink + mint', img: jpg }];
const post = async (path, body, h = K, type = 'application/json') => { const r = await worker.fetch(new Request('https://t' + path, { method: 'POST', headers: { 'Content-Type': type, ...h }, body: type === 'application/json' ? JSON.stringify(body) : body }), env, ctx); return { s: r.status, j: await r.json().catch(() => ({})) }; };
const get = async (path, h = { Cookie: cookie }) => worker.fetch(new Request('https://t' + path, { headers: h }), env, ctx);
ok('a board without the key is refused', (await post('/api/looks/board', { reel: 'showreel-t-one', pick: 'B', options: opts() }, {})).s === 401 && store.size === 0);
ok('one option, a bad id, a missing picture, a non-image, no safe or two safe looks, a pick that is not an option: refused',
  (await post('/api/looks/board', { reel: 'showreel-t-one', pick: 'A', options: opts().slice(0, 1) })).s === 400
  && (await post('/api/looks/board', { reel: 'showreel-t-one', pick: 'A', options: [...opts().slice(0, 2), { id: 'E', line: 'x', img: jpg }] })).s === 400
  && (await post('/api/looks/board', { reel: 'showreel-t-one', pick: 'A', options: [...opts().slice(0, 2), { id: 'C', line: 'x' }] })).s === 400
  && (await post('/api/looks/board', { reel: 'showreel-t-one', pick: 'A', options: [...opts().slice(0, 2), { id: 'C', line: 'x', img: Buffer.from('hello world, not a picture').toString('base64') }] })).s === 400
  && (await post('/api/looks/board', { reel: 'showreel-t-one', pick: 'A', options: opts().map((o) => ({ ...o, safe: false })) })).s === 400
  && (await post('/api/looks/board', { reel: 'showreel-t-one', pick: 'A', options: opts().map((o) => ({ ...o, safe: true })) })).s === 400
  && (await post('/api/looks/board', { reel: 'showreel-t-one', pick: 'D', options: opts() })).s === 400 && store.size === 0);
let r = await post('/api/looks/board', { reel: 'showreel-t-one', ch: 'tech', pick: 'b', moments: ['the fault 1.5 s', 'the middle', 'the payoff'], options: opts() });
ok('a board is board 1: three pictures (jpg/png by content) and the JSON', r.s === 200 && r.j.n === 1 && store.has('looks/showreel-t-one-b1-a.jpg') && store.has('looks/showreel-t-one-b1-b.png') && store.has('looks/showreel-t-one-b1.json') && r.j.push !== undefined);
ok('the next board is board 2; a reel whose name starts the same is numbered on its own', (await post('/api/looks/board', { reel: 'showreel-t-one', pick: 'A', options: opts() })).j.n === 2 && (await post('/api/looks/board', { reel: 'showreel-t-one-b', pick: 'A', options: opts() })).j.n === 1);
let l = await (await get('/api/looks?reel=showreel-t-one')).json();
ok('the list is that reel only, newest board first, ids upper case, the safe look and the pick kept, picture links under /reels/looks/', l.boards.length === 2 && l.boards[0].n === 2 && l.boards[1].pick === 'B' && l.boards[1].ch === 'tech'
  && l.boards[1].options.map((o) => o.id).join() === 'A,B,C' && l.boards[1].options[0].safe && !l.boards[1].options[1].safe && /^\/reels\/looks\/showreel-t-one-b1-b\.png\?v=\d+$/.test(l.boards[1].options[1].img) && l.boards[1].moments.length === 3 && l.boards[1].react === null);
const im = await get(l.boards[1].options[0].img);
ok('the picture is served to the signed-in client, not to a visitor', im.status === 200 && im.headers.get('Content-Type') === 'image/jpeg' && (await worker.fetch(new Request('https://t' + l.boards[1].options[0].img, { headers: { Accept: 'image/*' } }), env, ctx)).status === 401);
ok('the list is refused to a visitor, open with the STAGE_KEY (a builder reads the pick)', (await get('/api/looks?reel=showreel-t-one', {})).status === 401 && (await get('/api/looks?reel=showreel-t-one', { Authorization: 'Bearer test-key' })).status === 200);
l = await (await get('/api/looks')).json();
ok('no reel: the newest board of each reel', l.boards.length === 2 && l.boards.filter((x) => x.reel === 'showreel-t-one')[0].n === 2);
// the client's answers, as the app sends them
const fb = async (text) => (await post('/api/feedback', { channel: 'web', text }, { Cookie: cookie, 'X-Requested-With': 'reel' })).s;
ok('the app posts the pick as Feedback', (await fb('LOOK showreel-t-one #2: C — a little warmer')) === 200);
l = await (await get('/api/looks?reel=showreel-t-one')).json();
ok('the list carries the pick and its note on that board only', l.boards[0].react && l.boards[0].react.v === 'C' && l.boards[0].react.note === 'a little warmer' && l.boards[1].react === null);
const mp4 = () => { const u = new Uint8Array(4096); u.set([0, 0, 0, 24, 0x66, 0x74, 0x79, 0x70], 0); return u; };
ok('a clip without the key, for a board that is not there, or not an MP4: refused', (await post('/api/looks/clip?reel=showreel-t-one&n=2', mp4(), {}, 'video/mp4')).s === 401 && (await post('/api/looks/clip?reel=showreel-t-one&n=9', mp4(), K, 'video/mp4')).s === 404 && (await post('/api/looks/clip?reel=showreel-t-one&n=2', new Uint8Array(4096), K, 'video/mp4')).s === 400);
r = await post('/api/looks/clip?reel=showreel-t-one&n=2', mp4(), K, 'video/mp4');
ok('the clip is clip 1 of board 2; the next is clip 2', r.s === 200 && r.j.m === 1 && store.has('looks/showreel-t-one-b2-c1.mp4') && (await post('/api/looks/clip?reel=showreel-t-one&n=2', mp4(), K, 'video/mp4')).j.m === 2);
await fb('CLIP showreel-t-one #2.2: Good');
l = await (await get('/api/looks?reel=showreel-t-one')).json();
ok('the list carries the clips newest first, with the answer on its clip', l.boards[0].clips.length === 2 && l.boards[0].clips[0].m === 2 && l.boards[0].clips[0].react.v === 'good' && l.boards[0].clips[1].react === null && /^\/reels\/looks\/showreel-t-one-b2-c2\.mp4\?v=\d+$/.test(l.boards[0].clips[0].video));
ok('the clip MP4 is served', (await get(l.boards[0].clips[0].video)).headers.get('Content-Type') === 'video/mp4');
const { statusLine } = await import('../look-board.mjs');
ok('look-board status: GOOD -> make the draft', /board #2: PICKED C \(a little warmer\), CLIP #2 GOOD -> make the draft/.test(statusLine('showreel-t-one', l.boards)));
ok('look-board status: waiting, none, no board', /WAITING for the pick/.test(statusLine('x', [{ n: 1, options: [{ id: 'A' }], pick: 'A' }])) && /NONE: too dark -> make a new board/.test(statusLine('x', [{ n: 1, react: { v: 'None', note: 'too dark' } }])) && /NO BOARD/.test(statusLine('x', [])));
r = await post('/api/looks/board', { reel: 'showreel-t-vid', pick: 'A', options: [{ id: 'A', line: 'a', safe: true, img: jpg, video: Buffer.from(mp4()).toString('base64') }, { id: 'B', line: 'b', video: Buffer.from(mp4()).toString('base64') }] });
ok('sample videos (rule 6, 16 Dec 22:48 IST): a look may carry a video, with or without a poster', r.s === 200 && store.has('looks/showreel-t-vid-b1-a.mp4') && store.has('looks/showreel-t-vid-b1-b.mp4') && store.has('looks/showreel-t-vid-b1-a.jpg'));
ok('a video that is not an MP4 is refused', (await post('/api/looks/board', { reel: 'showreel-t-vid', pick: 'A', options: [{ id: 'A', line: 'a', safe: true, video: jpg }, { id: 'B', line: 'b', img: jpg }] })).s === 400);
{ const lv = await (await get('/api/looks?reel=showreel-t-vid')).json(), o = lv.boards[0].options;
  ok('the list gives each look its video and poster', /^\/reels\/looks\/showreel-t-vid-b1-a\.mp4\?v=\d+$/.test(o[0].video) && /-b1-a\.jpg/.test(o[0].img) && o[1].img === null && /-b1-b\.mp4/.test(o[1].video) && (await get(o[0].video)).headers.get('Content-Type') === 'video/mp4');
  ok('with sample videos a pick leads to the draft', lookStatus({ options: o, react: { v: 'A', at: '1' }, clips: [] }).t === 'You picked A. The draft is next' && /PICKED A -> make the draft/.test(statusLine('x', [{ n: 1, options: o, react: { v: 'A', at: '1' }, clips: [] }]))); }
ok('page: a look with a video plays it silent in the card', /vv\.muted = true; vv\.loop = true/.test(html));
ok('a pick said in chat: STAGE_KEY only, recorded as the same Feedback text and read back', (await post('/api/looks/pick', { reel: 'showreel-t-vid', n: 1, v: 'B' }, {})).s === 401 && (await post('/api/looks/pick', { reel: 'showreel-t-vid', n: 9, v: 'B' })).s === 404 && (await post('/api/looks/pick', { reel: 'showreel-t-vid', n: 1, v: 'E' })).s === 400
  && (await post('/api/looks/pick', { reel: 'showreel-t-vid', n: 1, v: 'B' })).s === 200 && (await (await get('/api/looks?reel=showreel-t-vid')).json()).boards[0].react.v === 'B');
ok('a clip answer said in chat: STAGE_KEY only, checked against the clip, read back', (await post('/api/looks/clip-answer', { reel: 'showreel-t-one', n: 2, m: 1, v: 'good' }, {})).s === 401 && (await post('/api/looks/clip-answer', { reel: 'showreel-t-one', n: 2, m: 9, v: 'good' })).s === 404
  && (await post('/api/looks/clip-answer', { reel: 'showreel-t-one', n: 2, m: 1, v: 'good' })).s === 200 && (await (await get('/api/looks?reel=showreel-t-one')).json()).boards[0].clips[1].react.v === 'good');
{ await post('/api/drafts/upload?reel=showreel-t-vid', mp4(), K, 'video/mp4'); let lv = await (await get('/api/looks?reel=showreel-t-vid', { Authorization: 'Bearer test-key' })).json();
  const { draftLine } = await import('../look-board.mjs');
  ok('status with a reel carries the newest draft and the client answer on it', lv.draft && lv.draft.n === 1 && lv.draft.react === null && /WAITING/.test(draftLine('showreel-t-vid', lv.draft)));
  await fb('DRAFT showreel-t-vid #1: Not yet: slower start'); lv = await (await get('/api/looks?reel=showreel-t-vid')).json();
  ok('a Not yet with its note reaches the status', lv.draft.react.v === 'notyet' && lv.draft.react.note === 'slower start' && /NOT YET: slower start/.test(draftLine('showreel-t-vid', lv.draft))); }
ok('drafts still work beside looks (old prefix untouched)', (await post('/api/drafts/upload?reel=showreel-t-one', mp4(), K, 'video/mp4')).j.n === 1);
// 19 Dec 2026 (client: "this approach works for me to pick colours, show it in the app"): each option carries its palette card beside the video
{ const pal = [{ role: 'ground', hex: '#10111D' }, { role: 'hero', hex: '#f0603a' }, { role: 'bad', hex: 'red' }];
  const r = await post('/api/looks/board', { reel: 'showreel-t-pal', pick: 'B', options: [{ id: 'A', line: 'Current look', safe: true, img: jpg, palette: pal, why: 'Hero melts into the ground.', from: 'our last reels' }, { id: 'B', line: 'Ink + vermilion', img: jpg, palette: pal, why: 'One warm hero on blue-black.', from: 'Ref 42 (9/10)' }] });
  const l = await (await get('/api/looks?reel=showreel-t-pal')).json(), o = l.boards && l.boards[0] && l.boards[0].options[1];
  ok('palette card: swatches (valid hex only, lower case), why and from are stored and served', r.s === 200 && o && o.palette.length === 2 && o.palette[0].hex === '#10111d' && o.palette[1].role === 'hero' && o.why === 'One warm hero on blue-black.' && o.from === 'Ref 42 (9/10)');
  ok('page: the palette card (swatches, why, from) sits beside the video; A is "Current look", the pick "Studio\u2019s pick"', /el\('div', 'lkpair'\)/.test(html) && /el\('span', 'lkchip'\)/.test(html) && /'From ' \+ o\.from/.test(html) && /\.lkpair\{display:grid;grid-template-columns:1fr 1fr/.test(html) && /'Current look'/.test(html));
  ok('look-board.mjs passes palette, why and from from the spec', /o\.palette \? \{ palette: o\.palette \}/.test(readFileSync(new URL('../look-board.mjs', import.meta.url), 'utf8'))); }
console.log(bad ? `APP LOOK TEST: ${bad} FAILED` : 'APP LOOK TEST: all passed'); process.exit(bad ? 1 : 0);
