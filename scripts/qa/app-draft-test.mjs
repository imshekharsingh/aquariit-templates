// App draft-video test (owner chat, 11 Dec 2026): the Draft workflow's MP4 shows on the reel's page with Good / Not yet.
// 1. draftReacts() from templates/index.html (the Feedback text "DRAFT <name> #<n>: Good" / "...: Not yet: <note>"); 2. the page structure; 3. the Worker: upload (STAGE_KEY),
// numbering, list, serving the MP4 and the "draft" push type. Run: node scripts/qa/app-draft-test.mjs
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8');
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const a = html.indexOf('// TODAY-START'), b = html.indexOf('// TODAY-END');
const { draftReacts } = new Function(html.slice(a, b) + '; return { draftReacts };')();
const dr = draftReacts([
  { text: 'DRAFT showreel-x-y #2: Not yet: the number is too small', created: '2026-12-12T10:00:00Z' },
  { text: 'DRAFT showreel-x-y #1: Good', created: '2026-12-12T08:00:00Z' },
  { text: 'DRAFT showreel-x-y #2: Good', created: '2026-12-12T11:00:00Z' },
  { text: 'STILLS showreel-x-y: Looks good. Keep going.', created: '2026-12-12T07:00:00Z' },
  { text: 'DRAFT nothing #1: Good', created: '2026-12-12T07:00:00Z' },
]);
ok('Good is read per draft number', dr['showreel-x-y'] && dr['showreel-x-y']['1'].v === 'good');
ok('the newest reaction on a draft counts', dr['showreel-x-y']['2'].v === 'good' && dr['showreel-x-y']['2'].at === '2026-12-12T11:00:00Z');
ok('Not yet is read', draftReacts([{ text: 'DRAFT showreel-a #3: Not yet: slower', created: 'x' }])['showreel-a']['3'].v === 'notyet');
ok('a stills reaction or a reel without the showreel- name is not a draft reaction', Object.keys(dr).join() === 'showreel-x-y');
ok('page: the draft video sits above the video and the stills; the stills carry no buttons (16 Dec 2026)', html.indexOf("id = 'r-draft'") > 0 && html.indexOf("id = 'r-draft'") < html.indexOf("stb.id = 'r-stills'") && /function rDraft\(/.test(html) && /You react on the look board and the draft above/.test(html));
ok('Good and Not yet post the exact Feedback texts', /'DRAFT ' \+ name \+ ' #' \+ d\.n \+ ': Good'/.test(html) && /': Not yet: ' \+ t/.test(html));
ok('Today lists a reel whose newest draft has no reaction', /function dPending\(/.test(html) && /dLoadAll\(\)/.test(html));
ok('the notification switch is listed', /\['draft', 'A draft video is waiting/.test(html));

// STATUS of a draft (12 Dec 2026): Waiting for you / Sent back by owner chat / Replaced by draft #n / Good / Not yet
const { draftStatus } = new Function(html.slice(a, b) + '; return { draftStatus };')();
const gd = (n, grade) => ({ reel: 'showreel-x-y', n, grade });
ok('graded 8/10 or better: Waiting for you', draftStatus(gd(2, { score: '60/78', verdict: 'v', gut: '8/10', status: 'waiting' }), 2, null).t === 'Waiting on you');
const sb = draftStatus(gd(2, { score: '50/78', verdict: 'Flat opening', weak: ['a', 'b'], gut: '6/10', status: 'sent-back' }), 2, null);
ok('graded below 8: Sent back, draft #n+1 in progress, with the reason and "draft #3 in progress"', sb.t === 'Sent back, draft #3 in progress' && /Flat opening/.test(sb.why) && /a · b/.test(sb.why));
ok('an old grade with no status is Waiting for you; an ungraded draft is not', draftStatus(gd(1, { score: '60/78', verdict: 'v' }), 1, null).k === 'waiting' && draftStatus(gd(1, null), 1, null).k === 'grading');
ok('an older draft is Replaced by draft #n, whatever its grade or tap', draftStatus(gd(1, { gut: '9/10', status: 'waiting' }), 3, { v: 'good' }).t === 'Replaced by draft #3');
ok('the client tap shows as Good / Not yet on the newest draft', draftStatus(gd(2, { status: 'sent-back' }), 2, { v: 'good' }).t === 'Good' && draftStatus(gd(2, { status: 'waiting' }), 2, { v: 'notyet' }).t === 'Not yet');
ok('the page shows the status under the video; the Today card says "Finishing: draft #n in final checks" (20 Dec 2026 posting plan: no ask)', /var ds = draftStatus\(d, d\.n/.test(html) && /'Finishing: draft #' \+ dr\.n/.test(html) && !/' waiting for you', act: 'Watch the draft'/.test(html));
ok('a sent-back draft is not in the "needs you" list', /st\.k === 'waiting' \|\| st\.k === 'grading'/.test(html));

// "WAITING ON YOU" (12 Dec 2026, client: "I should know from the workflow itself, without tapping in"): the bar at the top of Today, the highlighted Draft step, plain words on every row
ok('an ungraded draft reads "Being graded by owner chat", never blank', draftStatus(gd(4, null), 4, null).t === 'Being graded by owner chat');
ok('a draft graded 8+ and not tapped is "Waiting on you"; Good / Not yet come from the client tap', draftStatus(gd(4, { gut: '8/10', status: 'waiting' }), 4, null).t === 'Waiting on you' && draftStatus(gd(4, { status: 'waiting' }), 4, { v: 'good' }).t === 'Good');
ok('the Today top has the Waiting on you bar with its empty line, above the lede', /id="wait-bar"/.test(html) && html.indexOf('id="wait-bar"') < html.indexOf('id="t-sub"') && /Nothing waiting on you/.test(html) && /function waitBar\(/.test(html) && /wfRender\(\)\{ (usageRender\(\); )?waitBar\(\)/.test(html.replace(/function wfRender\(\)\{/, 'wfRender(){')));
ok('the bar lists waiting and ungraded drafts (16 Dec 2026), one tap opens the reel', /st && \(st\.k === 'waiting' \|\| st\.k === 'grading'\)/.test(html) && /b\.addEventListener\('click', function\(\)\{ openReel\(d\.reel\)/.test(html));
ok('only a reel to post gets an action button (Post it); drafts and looks never ask (20 Dec 2026 posting plan)', /act: 'Post it'/.test(html) && !/act: 'Watch the draft'/.test(html) && /if \(o\.st\.act\)/.test(html));
ok('phone: the bar buttons are 44 px tall and the bar wraps (no fixed width)', /\.waitbar button\{[^}]*min-height:44px/.test(html) && !/\.waitbar\{[^}]*width:\d+px/.test(html));

// WAITING ON YOU, stale rows (client 17 Dec 2026): only active reels, newest open step, readable names
const { waitOpen, shortName } = new Function(html.slice(a, b) + '; return { waitOpen, shortName };')();
ok('posted, or past its post day, is closed; today or later is open; no date counts for 48 h', !waitOpen({ posted: true, day: '2026-12-17', today: '2026-12-17' }) && !waitOpen({ day: '2026-12-13', today: '2026-12-17' }) && waitOpen({ day: '2026-12-17', today: '2026-12-17' }) && waitOpen({ day: '', today: '2026-12-17', ageH: 3 }) && !waitOpen({ day: '', today: '2026-12-17', ageH: 60 }));
ok('short names: showreel-80-anchor-flip -> Anchor flip, showreel-tech-tap-pay -> Tap pay', shortName('showreel-80-anchor-flip') === 'Anchor flip' && shortName('showreel-tech-tap-pay') === 'Tap pay' && shortName('showreel-c3-lift-buttons') === 'Lift buttons');
ok('the wait lists drop closed reels and drafts older than a newer look board', /waitOpen\(reelInfo\(d\.reel, d\.at\)\)/.test(html) && /bd\.reel === d\.reel && String\(bd\.at/.test(html) && /waitOpen\(reelInfo\(bd\.reel, bd\.at\)\)/.test(html));

// CHECKLIST (client, 11 Dec 2026): composer, page, CLI
const { draftCheckText } = new Function(html.slice(a, b) + '; return { draftCheckText };')();
const ck = [{ id: 'd2-flicker', kind: 'fixed', text: 'x' }, { id: 'n14', kind: 'yesno', text: 'y' }, { id: 'popcorn', kind: 'choice', text: 'z', options: ['Rebuild', 'Skip Sunday'] }, { id: 'notes', kind: 'text', text: 'w' }, { id: 'unanswered', kind: 'yesno', text: 'v' }];
const ct = draftCheckText('DRAFT showreel-x-y #2: Not yet: slower', ck, { 'd2-flicker': { a: 'Not fixed', d: 'still at 3 s' }, n14: { a: 'Yes', d: '' }, popcorn: { a: 'Skip Sunday' }, notes: { a: '', d: 'all fine' } });
ok('the checklist text: line 1 is the reaction, then one CHECK line per answered item, details only when typed', ct === 'DRAFT showreel-x-y #2: Not yet: slower\nCHECK d2-flicker: Not fixed \u2014 still at 3 s\nCHECK n14: Yes\nCHECK popcorn: Skip Sunday\nCHECK notes: Note \u2014 all fine');
ok('line 1 still matches the reaction regex', draftReacts([{ text: ct, created: 'x' }])['showreel-x-y']['2'].v === 'notyet' && draftReacts([{ text: draftCheckText('DRAFT showreel-x-y #3: Good', ck, {}), created: 'x' }])['showreel-x-y']['3'].v === 'good');
ok('the text stays under the 2000-character Feedback limit', draftCheckText('DRAFT showreel-x-y #2: Good', Array.from({ length: 20 }, (_, i) => ({ id: 'i' + i, kind: 'yesno', text: 't' })), Object.fromEntries(Array.from({ length: 20 }, (_, i) => ['i' + i, { a: 'Yes', d: 'x'.repeat(300) }]))).length <= 1990);
ok('page: a draft with checks gets the checklist (rChecks), one Send, 48 px verdict buttons; without checks the old block stays', /d\.checks && d\.checks\.length\) \{ rChecks\(/.test(html) && /function rChecks\(/.test(html) && /\.dcsend\{[^}]*min-height:5\dpx/.test(html) && /\.dcv \.btn,\.dco \.btn\{[^}]*min-height:48px/.test(html) && /else \{ var row = el\('div', 'row'\), ok2 = el\('button', 'btn', 'Good'\)/.test(html));

let DatabaseSync;
try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('APP DRAFT TEST: worker part skipped (no node:sqlite)'); console.log(bad ? `APP DRAFT TEST: ${bad} FAILED` : 'APP DRAFT TEST: all passed'); process.exit(bad ? 1 : 0); }
const { default: worker } = await import('../../src/worker.js');
const sql = new DatabaseSync(':memory:');
const stmt = (q) => { let x = []; const o = { bind(...v) { x = v; return o; }, async run() { const r = sql.prepare(q).run(...x); return { meta: { changes: Number(r.changes) } }; },
  async first() { return sql.prepare(q).get(...x) || null; }, async all() { return { results: sql.prepare(q).all(...x) }; } }; return o; };
const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const y of l) await y.run(); } };
const store = new Map();   // a fake R2: key -> { buf, uploaded, type }
const REELS = { async put(k, buf, o) { store.set(k, { buf, uploaded: new Date(), type: o && o.httpMetadata && o.httpMetadata.contentType }); },
  async list({ prefix }) { return { objects: [...store].filter(([k]) => k.startsWith(prefix)).map(([key, v]) => ({ key, size: v.buf.length, uploaded: v.uploaded })), truncated: false }; },
  async get(k) { const v = store.get(k); return v ? { body: v.buf, size: v.buf.length, uploaded: v.uploaded, httpEtag: '"e"', httpMetadata: { contentType: v.type }, async json() { return JSON.parse(typeof v.buf === 'string' ? v.buf : new TextDecoder().decode(v.buf)); } } : null; },
  async head(k) { const v = store.get(k); return v ? { size: v.buf.length, uploaded: v.uploaded, httpEtag: '"e"' } : null; } };
const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', STAGE_KEY: 'test-key', DB, REELS, ASSETS: { fetch: async () => new Response('{}') } };
const ctx = { waitUntil() {} };
const lg = await worker.fetch(new Request('https://t/login', { method: 'POST', body: new URLSearchParams({ username: 'u', password: 'p' }) }), env, ctx);
const cookie = (lg.headers.get('Set-Cookie') || '').split(';')[0];
const mp4 = () => { const u = new Uint8Array(4096); u.set([0, 0, 0, 24, 0x66, 0x74, 0x79, 0x70], 0); return u; };   // "ftyp" at byte 4
const up = async (reel, body, headers) => { const r = await worker.fetch(new Request(`https://t/api/drafts/upload?reel=${reel}`, { method: 'POST', headers, body }), env, ctx); return { s: r.status, j: await r.json().catch(() => ({})) }; };
let r = await up('showreel-t-one', mp4(), {});
ok('upload without the key is refused', r.s === 401 && store.size === 0);
r = await up('showreel-t-one', mp4(), { 'X-Stage-Key': 'test-key' });
ok('first upload is draft 1 and is stored under drafts/', r.s === 200 && r.j.n === 1 && store.has('drafts/showreel-t-one-d1.mp4'));
r = await up('showreel-t-one', mp4(), { 'X-Stage-Key': 'test-key' });
ok('the next upload is draft 2', r.j.n === 2 && store.has('drafts/showreel-t-one-d2.mp4'));
r = await up('showreel-t-one-d', mp4(), { 'X-Stage-Key': 'test-key' });
ok('another reel whose name starts the same is numbered on its own', r.j.n === 1);
{ const big = new Uint8Array(60 * 1048576); big.set([0, 0, 0, 24, 0x66, 0x74, 0x79, 0x70], 0);   // a full-size 1080x1920 draft (client, 11 Dec 2026) is well over the old 40 MB cap
  r = await up('showreel-t-big', big, { 'X-Stage-Key': 'test-key' }); ok('a 60 MB full-size draft is accepted', r.s === 200 && r.j.n === 1);
  const huge = new Uint8Array(91 * 1048576); huge.set([0, 0, 0, 24, 0x66, 0x74, 0x79, 0x70], 0); r = await up('showreel-t-big', huge, { 'X-Stage-Key': 'test-key' }); ok('over 90 MB is refused', r.s === 400); store.delete('drafts/showreel-t-big-d1.mp4'); }
ok('the draft player plays the uploaded full-size file: no poster, no smaller stream', /createElement\('video'\); v\.className = 'rdv'[^\n]*v\.src = d\.video;/.test(html) && !/rdv[^\n]*poster/.test(html));
ok('the draft is made full size: seek.mjs --draft 1080 wide, crf 18, preset medium; the upload takes the full-size file', (() => { const k = readFileSync('scripts/showreel/seek.mjs', 'utf8'); return /PREVIEW \? 360 : (CHECK \? 540 : )?1080/.test(k) && /CHECK = DRAFT && process.argv.includes/.test(k) && /DRAFT \? 'medium'/.test(k) && /DRAFT \? '18'/.test(k); })() && /check\/|checkMp4/.test(readFileSync('scripts/draft.mjs', 'utf8')) && !/540x960 MP4/.test(readFileSync('scripts/draft-upload.mjs', 'utf8')));
r = await up('showreel-t-one', new Uint8Array(4096), { 'X-Stage-Key': 'test-key' });
ok('a file that is not an MP4 is refused', r.s === 400);
r = await up('bad name', mp4(), { 'X-Stage-Key': 'test-key' });
ok('a bad reel name is refused', r.s === 400);
ok('the push is skipped without sign-ups, never an error', (await up('showreel-t-two', mp4(), { 'X-Stage-Key': 'test-key' })).j.push !== undefined);
const get = async (path) => worker.fetch(new Request('https://t' + path, { headers: { Cookie: cookie } }), env, ctx);
let l = await (await get('/api/drafts?reel=showreel-t-one')).json();
ok('the list is that reel only, newest draft first', l.drafts.length === 2 && l.drafts[0].n === 2 && /^\/reels\/drafts\/showreel-t-one-d2\.mp4\?v=\d+$/.test(l.drafts[0].video));
l = await (await get('/api/drafts')).json();
ok('no reel: the newest draft of each reel', l.drafts.length === 3 && l.drafts.filter((d) => d.reel === 'showreel-t-one')[0].n === 2);
// 18 Dec 2026 (client: "when it's draft 3 it must say draft 3, not draft 1; give me the time it was generated")
r = await up('showreel-t-num&n=3&made=2026-12-18T03:40:00Z&run=4999', mp4(), { 'X-Stage-Key': 'test-key' });
ok("the builder's own number is kept: ?n=3 is draft #3 even when it is the first in the app", r.s === 200 && r.j.n === 3 && store.has('drafts/showreel-t-num-d3.mp4'));
r = await up('showreel-t-num&n=3', mp4(), { 'X-Stage-Key': 'test-key' });
ok('the same number twice is refused with a plain reason (never overwritten)', r.s === 409 && /already in the app/.test(r.j.need));
l = await (await get('/api/drafts?reel=showreel-t-num')).json();
ok('the list carries when the draft was made and its run', l.drafts[0].n === 3 && l.drafts[0].made === '2026-12-18T03:40:00.000Z' && l.drafts[0].run === '4999');
ok('the page shows the number, "newest of", and the made time in IST', /'Draft #' \+ d\.n \+ \(list\.length > 1 \? ' \(newest of '/.test(html) && /'Made ' \+ whenIst\(d\.made \|\| d\.at\)/.test(html) && /function whenIst\(/.test(html));
ok('the workflow passes the number and the run start time', (() => { const w = readFileSync('.github/workflows/look-board.yml', 'utf8'); return /n="\$\{3:-\}"/.test(w) && /run_started_at/.test(w) && /--n=\$n/.test(w); })());
// 18 Dec 2026 (client: "I'm watching a reel in full screen and it stops midway and shrinks back"): no redraw or reload while a video plays
ok('no redraw while any video plays or is full screen', /function mediaBusy\(\)/.test(html) && /function jShow\(\)\{ if \(mediaBusy\(\)\) \{ jLater = true; return; \}/.test(html) && /function rBusy\(\)\{[^\n]*\n\s*return !!\(mediaBusy\(\)/.test(html));
{ const st = JSON.parse(readFileSync('design/app-status.json', 'utf8')), S = ['fixed', 'fixing', 'needs-you', 'limit'];
  ok('app-status.json: every issue has a title, note and a known state; the plan has weeks', st.issues.every((x) => x.title && x.note && S.includes(x.state)) && st.plan.length >= 1 && st.plan.every((w) => w.week && w.title));
  ok('Today has the Studio app card (bugs, go-aheads, plan); a go-ahead opens it', /id="appst"/.test(html) && /function appStLoad\(/.test(html) && /'needs-you': 'Needs your go-ahead'/.test(html) && /if \(need\) sec\.open = true/.test(html)); }
// 18 Dec 2026 (client: "Is it still draft or final render now?"): a render newer than the newest draft is the FINAL: the page leads with it, drafts fold below, no draft asks
ok('final: finalOf compares the render time with the newest draft; the page shows "Final video · posts <day>, <time> IST" and folds the drafts', /function finalOf\(name\)/.test(html) && /t >= Date\.parse\(d\.at/.test(html) && /'Final video'/.test(html) && /'Drafts before the final \('/.test(html) && /function rFinalSync\(/.test(html));
ok('final: the card says "Ready to post at <time>" and the waiting lists drop that draft', /if \(o\.fin\) return/.test(html) && /'Ready to post at ' \+ sl/.test(html) && /&& !finalOf\(d\.reel\) && waitOpen/.test(html));
// 18 Dec 2026 (client: "many times when I tap something it says Try again"): taps retry, queue on the phone, never double, and say Saved
ok('taps: 3 tries, then the phone outbox (sent on resume / online / every minute), signed-out says so with Sign in, every tap ends with a Saved note', /function tapSend\(body\)/.test(html) && /\+\+tries < 3/.test(html) && /OUTBOX\.push/.test(html) && /window\.addEventListener\('online', obFlush\)/.test(html) && /'Saved \\u2713'/.test(html) && /e\.signin = true/.test(html));
ok('taps: draft Good / Not yet, the checklist, look picks and Message Claude all go through tapSend; a render error after saving never shows Try again', (html.match(/tapSend\(\{/g) || []).length >= 4 && !/fetch\('\/api\/feedback', \{ method: 'POST'[^\n]*body: JSON\.stringify\(\{ channel: k, text: text \}\)/.test(html));
{ const w = readFileSync('src/worker.js', 'utf8'); ok('server: the same text within 15 min is the same tap (no doubles); one quiet retry on a busy database; logs on', /WHERE body = \?1 AND created >= \?2/.test(w) && /repeat: true/.test(w) && /"observability": \{ "enabled": true \}/.test(readFileSync('wrangler.jsonc', 'utf8'))); }
ok('no new-version reload and no 15-minute refresh while a video plays', /=== 'reload' && !vidBusy\(\)/.test(html) && /15 \* 60 \* 1000 && !vidBusy\(\)/.test(html));
const v = await get(l.drafts[0].video);
ok('the draft MP4 is served to the signed-in client', v.status === 200 && v.headers.get('Content-Type') === 'video/mp4');
ok('and not to a visitor', (await worker.fetch(new Request('https://t/api/drafts?reel=showreel-t-one'), env, ctx)).status === 401);
const gr = async (b, h = { 'X-Stage-Key': 'test-key' }) => { const r = await worker.fetch(new Request('https://t/api/drafts/grade', { method: 'POST', headers: { 'Content-Type': 'application/json', ...h }, body: JSON.stringify(b) }), env, ctx); return { s: r.status, j: await r.json().catch(() => ({})) }; }
ok('a grade without the key is refused', (await gr({ reel: 'showreel-t-one', n: 2, score: '60/78', verdict: 'x' }, {})).s === 401);
ok('a grade for a draft that is not there is refused', (await gr({ reel: 'showreel-t-one', n: 9, score: '60/78', verdict: 'x' })).s === 404);
ok('a grade needs a score and a verdict', (await gr({ reel: 'showreel-t-one', n: 2, score: '60/78' })).s === 400);
ok('a grade is stored', (await gr({ reel: 'showreel-t-one', n: 2, score: '61/78', verdict: 'Alive but the number is small', weak: ['a', 'b', 'c', 'd'], sections: ['Core 8/10'] })).s === 200);
l = await (await get('/api/drafts?reel=showreel-t-one')).json();
ok('a grade with no gut and no status is stored as waiting', l.drafts[0].grade.status === 'waiting' && l.drafts[0].grade.gut === null);
ok('a bad gut mark is refused', (await gr({ reel: 'showreel-t-one', n: 2, score: '61/78', verdict: 'x', gut: '11/10' })).s === 400);
let g2 = await gr({ reel: 'showreel-t-two', n: 1, score: '40/78', verdict: 'Flat', gut: '6/10' });
ok('gut below 8 is stored as sent-back, and no push goes out for it', g2.s === 200 && g2.j.status === 'sent-back' && g2.j.push.skipped === 'sent-back');
g2 = await gr({ reel: 'showreel-t-one', n: 2, score: '70/78', verdict: 'Good', gut: '9/10' });
ok('gut 8 or better is waiting, and the push step runs for it', g2.j.status === 'waiting' && g2.j.push.skipped !== 'sent-back');
ok('an explicit status wins over the gut mark', (await gr({ reel: 'showreel-t-one', n: 2, score: '70/78', verdict: 'Good', gut: '9/10', status: 'sent-back' })).j.status === 'sent-back');
await gr({ reel: 'showreel-t-one', n: 2, score: '61/78', verdict: 'Alive but the number is small', weak: ['a', 'b', 'c', 'd'], sections: ['Core 8/10'] });
l = await (await get('/api/drafts?reel=showreel-t-one')).json();
ok('the list carries the grade on its draft (three weaknesses at most), none on the other', l.drafts[0].grade.score === '61/78' && l.drafts[0].grade.weak.length === 3 && !l.drafts[1].grade);
ok('the page shows the grade under the video', /d\.grade/.test(html) && /'Grade ' \+ d\.grade\.score/.test(html));

// checks API: STAGE_KEY only, validated, returned with the draft; a draft without checks has none
const ckp = async (b, h = { 'X-Stage-Key': 'test-key' }) => { const r = await worker.fetch(new Request('https://t/api/drafts/checks', { method: 'POST', headers: { 'Content-Type': 'application/json', ...h }, body: JSON.stringify(b) }), env, ctx); return { s: r.status, j: await r.json().catch(() => ({})) }; };
const good = [{ id: 'd2-flicker', kind: 'fixed', text: 'CLIENT D2: fix flickers' }, { id: 'popcorn', kind: 'choice', text: 'Rebuild?', options: ['Rebuild', 'Skip Sunday'] }, { id: 'notes', kind: 'text', text: 'Anything else?' }];
ok('checks without the key are refused', (await ckp({ reel: 'showreel-t-one', n: 2, items: good }, {})).s === 401);
ok('checks for a draft that is not there are refused', (await ckp({ reel: 'showreel-t-one', n: 9, items: good })).s === 404);
ok('a bad kind, a duplicate id, a long text, a one-option choice and 21 items are refused', (await ckp({ reel: 'showreel-t-one', n: 2, items: [{ id: 'a', kind: 'radio', text: 't' }] })).s === 400 && (await ckp({ reel: 'showreel-t-one', n: 2, items: [good[0], good[0]] })).s === 400 && (await ckp({ reel: 'showreel-t-one', n: 2, items: [{ id: 'a', kind: 'text', text: 'x'.repeat(301) }] })).s === 400 && (await ckp({ reel: 'showreel-t-one', n: 2, items: [{ id: 'a', kind: 'choice', text: 't', options: ['one'] }] })).s === 400 && (await ckp({ reel: 'showreel-t-one', n: 2, items: Array.from({ length: 21 }, (_, i) => ({ id: 'i' + i, kind: 'yesno', text: 't' })) })).s === 400);
ok('a valid checklist is stored', (await ckp({ reel: 'showreel-t-one', n: 2, items: good })).j.items === 3);
l = await (await get('/api/drafts?reel=showreel-t-one')).json();
ok('the list carries the checks on that draft only; a draft with none has no checks field', l.drafts[0].checks.length === 3 && l.drafts[0].checks[1].options[1] === 'Skip Sunday' && l.drafts[1].checks === undefined);

// ASKS (11 Dec 2026): details box always visible, one Send, "<choice> — <details>", reel asks inside the draft block
const { askText } = new Function(html.slice(html.indexOf('  function askText('), html.indexOf('  function askEl(')) + '; return { askText };')();
ok('ask answer = choice + details, the choice alone, or the details alone', askText('yes', 'at the headline') === 'yes \u2014 at the headline' && askText('no', '') === 'no' && askText('', ' my points ') === 'my points' && askText('', '') === '');
ok('page: asks have the always-visible details box and one Send; reel asks show in the draft block and the wait bar counts them', /function askEl\(a\)[\s\S]*Add your points here \(optional\)[\s\S]*askText\(choice, ta\.value\)/.test(html) && /function rAsks\(/.test(html) && /rAsks\(b, name\)/.test(html) && /questions\? for you|' questions'/.test(html) && !/dcmore'/.test(html.replace(/\.dcmore\{[^}]*\}/, '')));
// TODAY FIX (11 Dec 2026): ASKS was declared AFTER the code that draws Today, so with a journey cached on the phone waitBar threw on load and the page script stopped (no blocks, no questions, "nothing needs you")
ok('ASKS is declared before anything that can draw Today (waitBar, syncNeeds, tdRender), once', html.indexOf('var ASKS = [];') > 0 && html.indexOf('var ASKS = [];') < html.indexOf('function waitBar(') && html.indexOf('var ASKS = [];') < html.indexOf("jLast = jc;") && html.split('var ASKS = [];').length === 2);
ok('Drafts for you sits directly under the channel blocks, the wait bar and the subtitle count waiting drafts, and Studio no longer lists drafts', html.indexOf('id="wf-blocks"') < html.indexOf('id="d-for"') && html.indexOf('id="d-for"') < html.indexOf('id="t-post"') && /function dWaiting\(/.test(html) && /tSubD = 0;/.test(html) && /function dForRender\(/.test(html) && /function stRender\(\)\{ var D = \[\]/.test(html));
ok('the Studio footer never shows "Invalid Date": no time when the journey has none', /isNaN\(jd\.getTime\(\)\) \? ''/.test(html));
console.log(bad ? `APP DRAFT TEST: ${bad} FAILED` : 'APP DRAFT TEST: all passed'); process.exit(bad ? 1 : 0);
