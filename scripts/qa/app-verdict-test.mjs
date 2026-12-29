// App verdict test (client 20 Dec 2026: "I already gave Good on this but it's still not captured. Why are we missing these?").
// A Good / Not yet / look pick / clip answer tapped in the app must reach the reel's builder by itself:
//   1. the Worker starts app-verdict.yml for every DRAFT / LOOK / CLIP answer (and nothing else), without slowing or failing the tap
//   2. scripts/app-inbox.mjs (against a fake GitHub): open makes branch inbox/<reel>, its file and ONE draft PR (a second open reuses it);
//      verdict comments the answer on that PR; a reel with no inbox goes to the "App verdicts" issue; close closes the PR and drops the branch
// Run: node scripts/qa/app-verdict-test.mjs
import { createServer } from 'node:http';
import { execFile } from 'node:child_process';
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const { verdictWake, VERDICT_RX, wakeToken, WAKE_ASK } = await import('../../src/worker.js');
const { verdictComment } = await import('../app-inbox.mjs');

// 1. the Worker
const calls = []; const fake = async (url, o) => { calls.push({ url, body: JSON.parse(o.body), auth: o.headers.Authorization }); return { status: 204 }; };
const env = { GH_DISPATCH_TOKEN: 'tok' };
await verdictWake(env, 'DRAFT showreel-c3-parking-signs #3: Good', fake);
await verdictWake(env, 'LOOK showreel-82-signpad #1: C+A — warmer', fake);
await verdictWake(env, 'CLIP showreel-82-signpad #1.2: Not yet: slower', fake);
ok('every DRAFT / LOOK / CLIP answer starts app-verdict.yml with cmd=verdict, the reel and the text', calls.length === 3 && calls.every((c) => /\/actions\/workflows\/app-verdict\.yml\/dispatches$/.test(c.url) && c.body.ref === 'main' && c.body.inputs.cmd === 'verdict' && c.auth === 'Bearer tok')
  && calls[0].body.inputs.reel === 'showreel-c3-parking-signs' && calls[0].body.inputs.text === 'DRAFT showreel-c3-parking-signs #3: Good' && calls[1].body.inputs.reel === 'showreel-82-signpad');
ok('other Feedback (notes, NEW REEL, SCHEDULE) starts nothing; no key = nothing', verdictWake(env, 'Make the hook faster', fake) === null && verdictWake(env, 'NEW REEL web 2026-12-21 14:00: x', fake) === null && verdictWake({}, 'DRAFT showreel-x #1: Good', fake) === null && calls.length === 3);
{ const c3 = []; await verdictWake(env, 'USAGE 82% (Mon 21 Dec)', async (u, o) => { c3.push(JSON.parse(o.body)); return { status: 204 }; });
  ok('the morning card answer "USAGE 82%" starts app-verdict.yml with cmd=usage (21 Dec 2026)', c3.length === 1 && c3[0].inputs.cmd === 'usage' && c3[0].inputs.text === 'USAGE 82% (Mon 21 Dec)' && c3[0].inputs.reel === ''); }
ok('a GitHub failure never fails the tap (resolves to a status)', (await verdictWake(env, 'DRAFT showreel-x #1: Good', async () => { throw new Error('down'); })) === 0);
ok('the tap path calls it after the insert, in the background', /const wake = verdictWake\(env, text\.trim\(\)\);[^\n]*\n\s*if \(wake\) \{ if \(ctx && ctx\.waitUntil\) ctx\.waitUntil\(wake\)/.test((await import('node:fs')).readFileSync(new URL('../../src/worker.js', import.meta.url), 'utf8')) && VERDICT_RX.test('LOOK showreel-a #2: B'));
ok('the wake uses its own key GH_WAKE_TOKEN (falls back to GH_DISPATCH_TOKEN); none = off', wakeToken({ GH_WAKE_TOKEN: ' w ' }) === 'w' && wakeToken({ GH_DISPATCH_TOKEN: 'd' }) === 'd' && wakeToken({ GH_WAKE_TOKEN: 'w', GH_DISPATCH_TOKEN: 'd' }) === 'w' && wakeToken({}) === '');
{ const c2 = []; await verdictWake({ GH_WAKE_TOKEN: 'wk' }, 'DRAFT showreel-x #2: Good', async (u, o) => { c2.push(o.headers.Authorization); return { status: 204 }; }); ok('a tap with only GH_WAKE_TOKEN set starts the run with that key', c2[0] === 'Bearer wk'); }
{ const src = (await import('node:fs')).readFileSync(new URL('../../src/worker.js', import.meta.url), 'utf8'), pl = (await import('node:fs')).readFileSync(new URL('../../.github/workflows/pipeline.yml', import.meta.url), 'utf8');
  ok('without the key the Studio app card asks the client for it (needs-you, first); with it the ask is gone', WAKE_ASK.state === 'needs-you' && /issues: \[\.\.\.\(wakeToken\(env\) \? \[\] : \[WAKE_ASK\]\)/.test(src));
  ok('the pipeline publishes GH_WAKE_TOKEN to the Worker (and the small upload timer) when the secret exists', /if \[ -n "\$GH_WAKE_TOKEN" \]; then echo GH_WAKE_TOKEN; fi/.test(pl) && (pl.match(/GH_WAKE_TOKEN: \$\{\{ secrets\.GH_WAKE_TOKEN \}\}/g) || []).length === 3); }
const vc = verdictComment('showreel-c3-x', 'DRAFT showreel-c3-x #3: Good', '2026-12-20 00:24 IST');
ok('the comment says what was answered, when (IST), the exact text, and what the builder does', /draft #3: Good/.test(vc) && /00:24 IST/.test(vc) && /`DRAFT showreel-c3-x #3: Good`/.test(vc) && /App verdicts/.test(vc));

// 2. the inbox against a fake GitHub
const st = { refs: new Set(['main']), files: {}, pulls: [], issues: [], comments: [], n: 10 };
const srv = createServer((req, res) => { let b = ''; req.on('data', (d) => { b += d; }); req.on('end', () => {
  const u = new URL(req.url, 'http://x'), p = u.pathname.replace('/repos/o/r', ''), m = req.method, j = b ? JSON.parse(b) : null;
  const send = (s, o) => { res.writeHead(s, { 'Content-Type': 'application/json' }); res.end(o === undefined ? '' : JSON.stringify(o)); };
  if (m === 'GET' && p === '/git/ref/heads/main') return send(200, { object: { sha: 'abc' } });
  if (m === 'POST' && p === '/git/refs') { const r = j.ref.replace('refs/heads/', ''); if (st.refs.has(r)) return send(422, {}); st.refs.add(r); return send(201, {}); }
  if (m === 'DELETE' && p.startsWith('/git/refs/heads/')) { st.refs.delete(decodeURIComponent(p.slice('/git/refs/heads/'.length))); return send(204); }
  if (p.startsWith('/contents/')) { const f = decodeURIComponent(p.slice(10)); if (m === 'GET') return st.files[f] ? send(200, { sha: 's' }) : send(404, {}); st.files[f] = j; return send(201, {}); }
  if (m === 'GET' && p === '/pulls') { const h = u.searchParams.get('head'); return send(200, st.pulls.filter((x) => x.state === 'open' && (!h || 'o:' + x.head.ref === h))); }
  if (m === 'POST' && p === '/pulls') { if (!st.refs.has(j.head)) return send(422, {}); const x = { number: ++st.n, html_url: 'https://gh/pr/' + st.n, state: 'open', draft: j.draft, head: { ref: j.head }, updated_at: new Date().toISOString(), title: j.title }; st.pulls.push(x); return send(201, x); }
  const pm = /^\/pulls\/(\d+)$/.exec(p); if (pm && m === 'PATCH') { st.pulls.find((x) => x.number === +pm[1]).state = j.state; return send(200, {}); }
  if (m === 'GET' && p === '/issues') return send(200, st.issues.filter((x) => !u.searchParams.get('labels') || (x.labels || []).includes(u.searchParams.get('labels'))));
  if (m === 'POST' && p === '/issues') { const x = { number: ++st.n, labels: j.labels }; st.issues.push(x); return send(201, x); }
  const cm = /^\/issues\/(\d+)\/comments$/.exec(p); if (cm && m === 'POST') { st.comments.push({ on: +cm[1], body: j.body }); return send(201, {}); }
  send(404, {}); }); });
await new Promise((r) => srv.listen(0, r));
const API = 'http://127.0.0.1:' + srv.address().port + '/repos/o/r'.slice(0, 0);
const run = (...a) => new Promise((res) => execFile('node', [new URL('../app-inbox.mjs', import.meta.url).pathname, ...a], { env: { ...process.env, GH_TOKEN: 't', GITHUB_REPOSITORY: 'o/r', GH_API: API } }, (e, out, err) => res({ code: e ? e.code : 0, out: out + err })));
let r = await run('open', 'showreel-c3-x');
ok('open: branch inbox/<reel>, its file, ONE draft PR, and the line the builder reads', r.code === 0 && st.refs.has('inbox/showreel-c3-x') && st.files['inbox/showreel-c3-x.md'] && st.pulls.length === 1 && st.pulls[0].draft && /^INBOX PR #11 /.test(r.out));
r = await run('open', 'showreel-c3-x');
ok('a second open reuses the same PR', r.code === 0 && st.pulls.length === 1 && /#11 .*already open/.test(r.out));
r = await run('verdict', 'showreel-c3-x', 'DRAFT showreel-c3-x #3: Good');
ok('verdict: the answer is commented on the inbox PR (this wakes the subscribed builder)', r.code === 0 && st.comments.length === 1 && st.comments[0].on === 11 && /draft #3: Good/.test(st.comments[0].body));
r = await run('verdict', 'showreel-tech-y', 'LOOK showreel-tech-y #1: B');
ok('no inbox for the reel: the answer goes to the "App verdicts" issue (made once)', r.code === 0 && st.issues.length === 1 && st.comments[1].on === st.issues[0].number && /no inbox/.test(r.out));
await run('verdict', 'showreel-tech-z', 'LOOK showreel-tech-z #1: A');
ok('the issue is reused, never a second one', st.issues.length === 1 && st.comments.length === 3);
r = await run('close', 'showreel-c3-x');
ok('close: the PR is closed and the branch removed', r.code === 0 && st.pulls[0].state === 'closed' && !st.refs.has('inbox/showreel-c3-x'));
r = await run('usage', '', 'USAGE 82% (Mon 21 Dec)');
const ui = st.issues.find((x) => (x.labels || []).includes('usage-log'));
ok('usage: the answer is commented on the "Weekly usage" issue (label usage-log), made once', r.code === 0 && !!ui && st.comments.some((c) => c.on === ui.number && /USAGE 82%/.test(c.body)));
await run('usage', '', 'USAGE 79% (Tue 22 Dec)');
ok('the usage issue is reused; the App verdicts issue is untouched', st.issues.filter((x) => (x.labels || []).includes('usage-log')).length === 1 && st.comments.filter((c) => c.on === ui.number).length === 2);
r = await run('usage', '', 'hello');
ok('a usage text without a % is refused', r.code !== 0);
// every "Not fit" wakes the thread that makes the channel's reels, and the app thread (26 Dec 2026: one was lost on Friday)
for (const [n, box] of [['showreel-toggle-6-x', 'toggle'], ['showreel-tech-x', 'tech'], ['showreel-c3-why-x', 'c3'], ['showreel-story-3-x', 'story'], ['showreel-aquarii-1-x', 'aquarii'], ['showreel-97-toggle', 'web']]) {
  st.comments.length = 0; r = await run('verdict', n, `REVIEW ${n}: SEND BACK: not fit (keep 2026-12-29): needs a better finish. Find what is wrong yourself and rework it.`);
  const on = (b) => { const q = st.pulls.find((x) => x.state === 'open' && x.head.ref === 'inbox/' + b); return !!q && st.comments.filter((c) => c.on === q.number && c.body.includes(n) && /needs a better finish/.test(c.body)).length === 1; };
  ok(`not fit ${n}: told once on inbox/${box} and once on inbox/app, in his words`, r.code === 0 && on(box) && on('app') && st.comments.length === 3); }
st.comments.length = 0; await run('verdict', 'showreel-tech-x', 'REVIEW showreel-tech-x: APPROVED for 2026-12-29 13:30 IST'); ok('an approval wakes nobody extra', st.comments.length === 1);
r = await run('ref', '', 'ASK some-ask'); { const q = st.pulls.find((x) => x.head.ref === 'inbox/app'); ok('an answered ask goes to the app thread', r.code === 0 && st.comments.at(-1).on === q.number && /Ask answered: some-ask/.test(st.comments.at(-1).body)); }
r = await run('ref', '', 'STUDIO CARD: a new critical item is in the app'); ok('a critical card wakes the app thread', r.code === 0 && /STUDIO CARD/.test(st.comments.at(-1).body) && st.comments.at(-1).on === st.pulls.find((x) => x.head.ref === 'inbox/app').number);
r = await run('ref', '', 'REF 70 toggle clip'); ok('a reference for re.toggle is passed on', r.code === 0 && /New reference 70/.test(st.comments.at(-1).body)); await run('open', 'comments');
for (const q of st.pulls) q.updated_at = '2026-12-01T00:00:00Z'; await run('sweep'); ok('the sweep never closes a standing inbox', st.pulls.filter((x) => x.state === 'open').length === 9);
r = await run('verdict', 'not-a-reel', 'x');
ok('a bad reel name is refused', r.code !== 0);
srv.close();
console.log(bad ? `APP VERDICT TEST: ${bad} FAILED` : 'APP VERDICT TEST: all passed'); process.exit(bad ? 1 : 0);
