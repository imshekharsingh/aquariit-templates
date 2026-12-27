// The hourly refresh of the last two days' reels (client yes, 26 Dec 2026). Runs scripts/ig-collect.mjs --recent against a mock Instagram and the real worker on a
// small database: only young reels are read and saved, no history row, nothing marked, the last full read keeps its time; the same for YouTube's partial save;
// and the timer starts it once an hour, not beside a full read. Run: node scripts/qa/recent-numbers-test.mjs
import http from 'node:http';
import { spawn } from 'node:child_process';
let DatabaseSync;
try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('RECENT NUMBERS TEST: skipped (this Node has no node:sqlite)'); process.exit(0); }
const { default: worker } = await import('../../src/worker.js'), { recentSlot, recentTick, RECENT } = await import('../../src/numbers.js');
const bad = [], ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) bad.push(m); };
const sql = new DatabaseSync(':memory:'), stmt = (q, v = []) => ({ bind: (...a) => stmt(q, a), first: async () => sql.prepare(q).get(...v) || null, all: async () => ({ results: sql.prepare(q).all(...v) }), run: async () => ({ meta: { changes: Number(sql.prepare(q).run(...v).changes) } }) });
const DB = { prepare: (q) => stmt(q), batch: async (l) => { for (const s of l) await s.run(); }, exec: async (q) => sql.exec(q) }, env = { DB, BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'pw-test', ASSETS: { fetch: async () => new Response('', { status: 404 }) } };
const asked = [], app = (r) => worker.fetch(r, env, { waitUntil() {}, passThroughOnException() {} });
const listen = async (f) => { const s = http.createServer(f).listen(0); await new Promise((r) => s.once('listening', r)); return s; };
const site = await listen(async (q, r) => { let b = ''; for await (const c of q) b += c; asked.push(q.method + ' ' + q.url); const x = await app(new Request('https://x.test' + q.url, { method: q.method, headers: q.headers, redirect: 'manual', body: q.method === 'GET' ? undefined : b })); const h = {}; x.headers.forEach((v, k) => { h[k] = v; }); if (x.headers.getSetCookie().length) h['set-cookie'] = x.headers.getSetCookie(); r.writeHead(x.status, h); r.end(Buffer.from(await x.arrayBuffer())); });
const H = 36e5, ago = (h) => new Date(Date.now() - h * H).toISOString(); let posts = [['11111111', 3], ['22222222', 40], ['33333333', 60], ['44444444', 900]], insights = [];
const ig = await listen((q, r) => { const u = new URL(q.url, 'http://x'), j = (o, s = 200) => { r.writeHead(s, { 'Content-Type': 'application/json' }); r.end(JSON.stringify(o)); }, m = /^\/(\d+)\/insights/.exec(u.pathname);
  if (m) { insights.push(m[1]); return j({ data: u.searchParams.get('metric').split(',').map((name) => ({ name, values: [{ value: 777 }] })) }); }
  if (u.pathname === '/me/media') return j({ data: posts.map(([id, h]) => ({ id, caption: 'A caption for ' + id, media_product_type: 'REELS', permalink: 'https://www.instagram.com/reel/' + id + '/', timestamp: ago(h), like_count: 1, comments_count: 0 })) });
  if (u.pathname === '/me') return j({ user_id: '1', username: 'webin20sec', followers_count: 9, follows_count: 1, media_count: 4 }); return j({ error: { message: 'not asked in this mode: ' + u.pathname } }, 400); });
const run = () => new Promise((r) => { const p = spawn(process.execPath, [new URL('../ig-collect.mjs', import.meta.url).pathname, '--recent', '48'], { env: { ...process.env, GITHUB_STEP_SUMMARY: '', INSTAGRAM_TOKEN: 'dummy-token-0123456789abcdef', BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'pw-test', SITE_BASE: `http://localhost:${site.address().port}`, IG_API_BASE: `http://localhost:${ig.address().port}` } }); let t = ''; p.stdout.on('data', (d) => { t += d; }); p.stderr.on('data', (d) => { t += d; }); p.on('close', (code) => r({ code, t })); });
const n = (q) => Object.values(sql.prepare(q).get())[0];
const one = await run();
ok(one.code === 0 && n('SELECT COUNT(*) FROM ig_metrics') === 2 && n("SELECT views FROM ig_metrics WHERE ig_id = '22222222'") === 777 && !insights.includes('33333333') && !insights.includes('44444444'), 'only the reels of the last 48 hours are read and saved' + (one.code ? ' ' + one.t.slice(-400) : ''));
ok(n('SELECT COUNT(*) FROM ig_media_runs') === 0 && n('SELECT COUNT(*) FROM ig_reads') === 0 && n('SELECT COUNT(*) FROM ig_accounts') === 0, 'no history row, no follower snapshot, and the last full read keeps its time');
ok(!asked.some((a) => /uploaded|trial|alert/.test(a)) && !/POSTED/.test(one.t), 'nothing is marked (' + asked.join(', ') + ')');
ok(n("SELECT n FROM num_stamp WHERE k = 'ig:webin20sec'") === 1, 'the app\'s ready-made numbers are built again');
{ const l = await app(new Request('https://x.test/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: 'u', password: 'pw-test' }) })), j = await (await app(new Request('https://x.test/api/perf?account=webin20sec', { headers: { Cookie: l.headers.get('set-cookie').split(';')[0] } }))).json(); ok(j.read_at === null && Date.now() - Date.parse(j.recent_at) < 6e4, 'the app gets the time of the refresh beside the time of the last full read'); }
posts = [['44444444', 900]]; const two = await run(); ok(two.code === 0 && /nothing to refresh/.test(two.t) && n('SELECT COUNT(*) FROM ig_metrics') === 2, 'nothing young: nothing is sent');
// YouTube: a partial save touches only the newest Shorts
const login = await app(new Request('https://x.test/login', { method: 'POST', redirect: 'manual', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: 'u', password: 'pw-test' }) })), Cookie = login.headers.get('set-cookie').split(';')[0];
const yt = (b) => app(new Request('https://x.test/api/yt/videos', { method: 'POST', headers: { Cookie, 'X-Requested-With': 'reel', 'Content-Type': 'application/json' }, body: JSON.stringify({ ch: 'web', subscribers: 6, ...b }) })), v = (id, h, views) => ({ id, publishedAt: ago(h), views });
await yt({ from: ago(100), videos: [v('aaaaaaaaaaa', 90, 5), v('bbbbbbbbbbb', 20, 6), v('ccccccccccc', 10, 7)] }); const was = n('SELECT read_at FROM yt_channel'); await new Promise((r) => setTimeout(r, 15));
await yt({ partial: true, subscribers: 8, from: ago(48), videos: [v('bbbbbbbbbbb', 20, 60)] });
ok(n("SELECT views FROM yt_video WHERE id = 'aaaaaaaaaaa'") === 5 && n("SELECT views FROM yt_video WHERE id = 'bbbbbbbbbbb'") === 60 && n("SELECT COUNT(*) FROM yt_video") === 2, 'YouTube: older Shorts stay, a young one deleted there goes');
ok(n('SELECT read_at FROM yt_channel') === was && n('SELECT subscribers FROM yt_channel') === 8, 'YouTube: followers move, the time of the last full read does not');
// the timer
const at = (t) => Date.parse(`2026-12-28T${t}:00+05:30`), on = { ...RECENT, on: true }; let starts = []; const f = async (u, o) => { starts.push(JSON.parse(o.body).inputs.read); return { status: 204 }; };
for (let t = at('00:00'); t < at('23:59'); t += 12e4) await recentTick(DB, 'k', 'a/b', t, f, on);
ok(starts.length === 13 && starts.every((x) => x === 'recent'), 'started once an hour from 8:30 AM to 10:30 PM, not beside the 12 and 6 PM reads (' + starts.length + ' a day)');
starts = []; await Promise.all([recentTick(DB, 'k', 'a/b', at('09:30') + 864e5, f, on), recentTick(DB, 'k', 'a/b', at('09:30') + 864e5, f, on)]); ok(starts.length === 1, 'two timers at once start it once');
await recentTick(DB, 'k', 'a/b', at('10:30') + 864e5, f, { ...RECENT, on: false }); ok(starts.length === 1 && recentSlot(at('07:30')) === null, 'switched off or outside its hours: nothing');
site.close(); ig.close(); console.log('RECENT NUMBERS TEST: ' + (bad.length ? 'FAIL' : 'PASS')); process.exit(bad.length ? 1 : 0);
