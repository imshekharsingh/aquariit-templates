// scripts/channel-lookup.mjs against a stand-in for Instagram: what is asked, what comes back, and what the public log may say
import { createServer } from 'node:http';
import { spawn } from 'node:child_process';
import { names, sorted, middle, wanted, pick } from '../channel-lookup.mjs';
import { newKey, keyId, lock, openLog, filesOf } from '../private-view.mjs';
import { studioKey } from '../pictures.mjs';
const bad = [], ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) bad.push(m); };
const throws = (f) => { try { f(); return false; } catch { return true; } };
ok(names('@Some.One, two_2\ntwo_2').join() === 'some.one,two_2', 'names are tidied, once each'); ok(throws(() => names('a){id}')) && throws(() => names('')), 'anything that is not a name is refused');
ok(middle([3, 1, 2]) === 2 && middle([]) === null, 'the middle reel'); { const s = sorted([{ view_count: 100 }, { view_count: 900 }, { view_count: 300 }, { like_count: 5 }]); ok(s.posts[0].view_count === 900 && s.posts[0].times === 3 && s.posts[3].times === null, 'most viewed first, against the account\'s own middle; no views stays empty'); }
{ const w = wanted('@One\ntwo DhVKMwOzeMP,DhW7PdXTx3u'); ok(w.list.join() === 'one,two' && w.codes.two.length === 2 && !w.codes.one, 'a line can ask for reels by their code'); }
{ const now = Date.parse('2026-12-31T00:00:00Z'), at = (d) => new Date(now - d * 864e5).toISOString(), P = (view_count, times, d, shortcode) => ({ view_count, times, timestamp: at(d), id: shortcode, permalink: 'https://www.instagram.com/reel/' + shortcode + '/' });
  const l = [P(900, 9, 90, 'old'), P(800, 8, 10, 'a'), P(110, 1.1, 20, 'b'), P(100, 1, 1, 'new'), P(80, 0.8, 30, 'c'), P(20, 0.2, 5, 'd')];
  ok(pick(l, null, now).map((p) => p.id + p.kind[0]).join() === 'ab,bo,co' && !pick(l.slice(2), null, now).length && pick(l, ['old'], now).length === 1, 'breakouts of 60 days and two ordinary reels are picked; none without a breakout; asked ones always'); }
const KEY = 'EAAfakeLookupKey123456789', STAGE = 'stand-in-stage-key-0123456789'; let mode = 'ok'; const seen = [];
const srv = createServer((q, r) => { const u = new URL(q.url, 'http://x'), f = u.searchParams.get('fields') || ''; seen.push({ m: q.method, url: q.url, auth: q.headers.authorization });
  const say = (c, j) => { r.writeHead(c, { 'Content-Type': 'application/json', ...(mode === 'full' ? { 'x-app-usage': '{"call_count":91,"total_cputime":3,"total_time":7}' } : {}) }); r.end(JSON.stringify(j)); };
  if (mode === 'refused') return say(400, { error: { code: 190, message: 'token ' + KEY } });
  if (u.pathname.endsWith('/me/assigned_instagram_accounts')) return say(200, { data: [{ id: '178', username: 'ours.account' }] });
  const n = (/username\(([^)]+)\)/.exec(f) || [])[1]; if (mode === 'permission') return say(400, { error: { code: 10, message: 'no permission for ' + n } });
  if (n === 'private.person') return say(400, { error: { code: 110, error_subcode: 2207013, message: 'Invalid user id private.person' } });
  const two = /after\(C1\)/.test(f), k = +(/limit\((\d+)\)/.exec(f) || [])[1];
  say(200, { business_discovery: { username: n, followers_count: 9, media_count: 60, media: { data: Array.from({ length: two ? 10 : k }, (_, i) => ({ caption: 'secret words', view_count: (two ? 1000 : 10) + i, permalink: 'https://x/' + i })), paging: two ? {} : { cursors: { after: 'C1' } } } } });
}); await new Promise((r) => srv.listen(0, r));
const me = newKey(), box = (t) => lock(t, studioKey(STAGE).pub).toString('base64');
const go = (env) => new Promise((done) => { const p = spawn('bash', ['-c', 'set -o pipefail; node scripts/channel-lookup.mjs run | node scripts/private-view.mjs lock'], { env: { ...process.env, LOOKUP_API_BASE: `http://127.0.0.1:${srv.address().port}`, STAGE_KEY: STAGE, VIEW_KEY: me.pub, IG_LOOKUP_TOKEN: KEY, ...env } }); let o = ''; p.stdout.on('data', (d) => (o += d)); p.stderr.on('data', (d) => (o += d)); p.on('close', (c) => done({ c, o })); });
const opened = (o) => JSON.parse(filesOf(openLog(o, (k) => (k === keyId(me.pub) ? me.pem : null)))['lookup.json.bin'].toString());
{ const r = await go({ BOX: box('good.one\nprivate.person') }), j = opened(r.o); ok(r.c === 0 && /1 of 2 accounts read, views given/.test(r.o), 'counts are printed'); ok(!/good\.one|private\.person|secret words|EAAfakeLookupKey|ours\.account/.test(r.o), 'no name, no caption and no key in the public log');
  ok(j.accounts[0].read === 60 && j.accounts[0].posts[0].view_count === 1009, 'pages are followed, most viewed first'); ok(/not a professional account/.test(j.accounts[1].fault), 'a personal account is said to be one'); }
ok(seen.every((s) => s.m === 'GET' && !s.url.includes('EAAfake') && s.auth === 'Bearer ' + KEY), 'reads only, and the key never stands in an address');
{ const r = await go({}); ok(r.c === 0 && /1 of 1 accounts read/.test(r.o) && !/LOCK/.test(r.o), 'the check asks for one public account and prints a count'); }
{ mode = 'permission'; const at = seen.length, r = await go({ BOX: box('good.one\ntwo') }); ok(r.c === 1 && /permission is missing/.test(r.o) && !/good\.one/.test(r.o) && seen.length - at === 2, 'a missing permission stops the run at once'); }
{ mode = 'refused'; const r = await go({ BOX: box('good.one') }); ok(r.c === 1 && /the key is refused/.test(r.o) && !r.o.includes('EAAfake'), 'a refused key is said, not shown'); }
{ mode = 'full'; const at = seen.length, r = await go({ BOX: box('good.one\ntwo') }), j = opened(r.o); mode = 'ok'; ok(/allowance used, in percent: call_count 91/.test(r.o) && !seen.slice(at).some((s) => /username\(two\)/.test(decodeURIComponent(s.url))) && /nearly used up/.test(j.accounts[1].fault), 'near the hourly limit it stops by itself and says how full it is'); }
{ const r = await go({ IG_LOOKUP_TOKEN: '' }); ok(r.c === 1 && /not there yet/.test(r.o), 'no key: nothing is asked'); }
srv.close(); console.log('CHANNEL LOOKUP TEST: ' + (bad.length ? 'FAIL' : 'PASS')); process.exit(bad.length ? 1 : 0);
