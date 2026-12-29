// The uploader list (scripts/uploader-list.mjs) asks the app a fixed number of questions, however many reels wait (29 Dec 2026: one per reel, every 10 minutes,
// was the largest part of the app's database reads). Run: node scripts/qa/uploader-list-test.mjs
import { createServer } from 'node:http';
import { execFile } from 'node:child_process';
const asked = [], N = 60, key = (i) => 'showreel-test-' + i;
const auto = { trials: true, channels: { web: { studio: true, app: true } }, reels: Array.from({ length: N }, (_, i) => ({ key: key(i), reel: key(i), ch: 'web', postOn: '2027-01-02', postAt: '14:00', state: 'wait', why: 'all set', tries: 0 })) };
const reviews = Object.fromEntries(auto.reels.map((r, i) => [r.key, i === 1 ? { state: 'changed', valid: false, why: 'the video changed' } : { state: 'approved', valid: true, day: '2027-01-02', time: '14:00' }]));
reviews['showreel-back'] = { state: 'rework', valid: false, day: '2027-01-03', time: '13:00', why: 'sent back for rework in the app', at: '2026-12-29T01:00:00Z' };
const answers = { '/api/auto': auto, '/api/review': { reviews }, '/api/yt': {}, '/api/shorts': { posted: { [key(2)]: { url: 'https://x' } } } };
const srv = createServer((q, r) => { if (q.url === '/login') { r.writeHead(303, { 'set-cookie': 's=1' }); r.end(); return; } asked.push(q.url); const a = answers[q.url]; r.writeHead(a ? 200 : 404, { 'content-type': 'application/json' }); r.end(JSON.stringify(a || {})); });
await new Promise((ok) => srv.listen(0, '127.0.0.1', ok));
const out = await new Promise((ok) => execFile(process.execPath, ['scripts/uploader-list.mjs'], { env: { ...process.env, SITE_BASE: 'http://127.0.0.1:' + srv.address().port, BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p' }, timeout: 60e3 }, (e, so) => ok({ code: e ? 1 : 0, so }))); srv.close();
let bad = 0; const ok = (n, c) => { console.log((c ? 'PASS ' : 'FAIL ') + n); if (!c) bad++; }, l = out.so.split('\n'), of = (k) => l.find((x) => x.includes(`key=${k} `)) || '';
ok('it runs to the end', out.code === 0 && l.some((x) => x.startsWith('YOUTUBE CONNECTED')));
ok(`${N} reels, ${asked.length} questions, none of them for one reel`, asked.length <= 4 && !asked.some((u) => u.startsWith('/api/review/')));
ok('one line per approved reel, in the shape the render queue reads', l.filter((x) => /^UPLOAD (\d{4}-\d\d-\d\d) (\d\d:\d\d) IST/.test(x)).length === N);
ok('a valid approval and one whose files changed are told apart', /approval=approved\/valid /.test(of(key(0))) && /approval=changed\/NOT VALID /.test(of(key(1))));
ok('a reel sent back is listed with its reason', l.some((x) => x.startsWith('NOT IN LIST showreel-back: rework 2027-01-03 13:00 (sent back for rework in the app)')));
console.log(bad ? `UPLOADER LIST TEST: ${bad} FAILED` : 'UPLOADER LIST TEST: PASS'); process.exit(bad ? 1 : 0);
