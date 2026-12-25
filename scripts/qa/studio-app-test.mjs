// The new studio app (templates/studio/index.html, client 23 Dec 2026: "a full revamp so it looks like a studio"): loads the page at iPhone size
// against mocked APIs built from the real captions.json, and checks the rules that must survive the redesign:
//   Today = only released reels of the home channels in posting order (web, then its trial); hidden reels never show, a remade slot is one line;
//   the Post sheet has Save video, Save cover, Copy post text, the trial setting line and "I posted it", which marks the reel and offers the next one;
//   Lab shows one step at a time and Done moves to the next; Calendar, Library, Growth and Archive draw with no page errors.
// Usage: node scripts/qa/studio-app-test.mjs [--shots dir]   (prints STUDIO APP: PASS or the failures)
import { createRequire } from 'node:module';
import { readFileSync, mkdirSync, existsSync } from 'node:fs';
import { join, extname } from 'node:path';

const ROOT = new URL('../../templates/', import.meta.url).pathname;
const shotsAt = process.argv.indexOf('--shots'), SHOTS = shotsAt > 0 ? process.argv[shotsAt + 1] : null, vidAt = process.argv.indexOf('--video'), VIDEO = vidAt > 0 ? process.argv[vidAt + 1] : null;
if (SHOTS) mkdirSync(SHOTS, { recursive: true });
const TODAY = '2026-12-23', NOW = Date.parse('2026-12-23T19:30:00+05:30');
const caps = JSON.parse(readFileSync(join(ROOT, 'showreels/captions.json'), 'utf8'));
for (const k in caps) if (caps[k].channel === 'toggle') delete caps[k];   // the fifth channel as it was before its first reel
// the furthest day of the week view, on a channel with nothing planned that day
for (const k in caps) if (caps[k] && caps[k].channel === 'c3' && caps[k].postOn === '2026-12-29') delete caps[k];   // the day must be free for the test reel, whatever is planned
caps['showreel-c3-test-rework'] = { channel: 'c3', postOn: '2026-12-29', postAt: '20:00', hidden: true, caption: 'Test rework reel?', looked: { ok: false, line: 'Being reworked', by: 'test' } };
// a fixed evening: tonight's web reel ready, tonight's trial ready, a hidden reel with no note, a remade Thursday slot, Turns Out ready (Lab channel)
Object.assign(caps['showreel-88-pinchzoom'], { hidden: false }); delete caps['showreel-88-pinchzoom'].heldNote;
Object.assign(caps['showreel-92-textjump'], { hidden: false }); Object.assign(caps['showreel-91-btnwiggle'], { postOn: '2026-12-24' });   // the fixture's own dates, whatever the live plan says
caps['showreel-c3-mirror-closer'].hidden = false; caps['showreel-88-accordion'].hidden = true; delete caps['showreel-88-accordion'].heldNote;
for (const n of ['showreel-story-2-bus-stop', 'showreel-story-3-tree']) if (caps[n]) caps[n].postOn = null;   // undated here, so the Stories strip shows them
const ready = ['showreel-88-pinchzoom', 'showreel-92-textjump', 'showreel-c3-mirror-closer', 'showreel-91-btnwiggle', 'showreel-87-autofill', 'showreel-86-jumptop', 'showreel-85-jumpbar', 'showreel-84-growbox', 'showreel-c3-hydroplane', 'showreel-83-email', 'showreel-82-signpad'];
const showreels = ready.map((n) => ({ name: n, video: `/reels/${n}.mp4?v=1`, cover: `/reels/${n}-cover.jpg?v=1`, uploaded: '2026-12-23T08:00:00Z', at: '2026-12-23T08:00:00Z' }));
const ticks = { 'showreel-87-autofill': '2026-12-22T14:35:00Z', 'showreel-86-jumptop': '2026-12-22T14:33:00Z', 'showreel-c3-hydroplane': '2026-12-22T14:36:00Z', 'showreel-85-jumpbar': '2026-12-21T14:32:00Z', 'showreel-84-growbox': '2026-12-21T14:31:00Z' };
const trial = { today: TODAY, channel: 'web', clock: '20:00', queue: [{ day: TODAY, reel: 'showreel-92-textjump', kind: 'experiment', first_line: 'Why does the line you are reading jump? 📰' }, { day: '2026-12-24', reel: 'showreel-91-btnwiggle', kind: 'experiment' }],
  reposts: [{ day: '2026-12-24', at: '14:00', reel: 'showreel-35-list', kind: 'winner' }], share: [], rows: [{ day: '2026-12-22', reel: 'showreel-83-email', state: 'posted', at: '2026-12-22T14:40:00Z', media_id: 'm-t1' }] };
const media = (u, list) => ({ account: Array.from({ length: 30 }, (_, i) => ({ day: new Date(Date.parse('2026-11-24') + i * 864e5).toISOString().slice(0, 10), username: u, followers: 400 + Math.round(i * 5 + Math.sin(i) * 6) })),
  media: list.map((m, i) => ({ ig_id: u + i, username: u, permalink: 'https://www.instagram.com/reel/x' + i, posted_at: m[1], caption: (caps[m[0]] || {}).caption || 'Older post ' + i, template_id: m[0], views: m[2], reach: Math.round(m[2] * .7), likes: Math.round(m[2] * .03), saves: Math.round(m[2] * .01), shares: Math.round(m[2] * .006), watch_avg_ms: 7400 })), updated: '2026-12-23' });
const old = (n) => Array.from({ length: n }, (_, i) => [null, new Date(Date.parse('2026-12-19T14:30:00Z') - i * 864e5).toISOString(), 300 + ((i * 397) % 2400)]);
const perf = { webin20sec: media('webin20sec', [['showreel-87-autofill', '2026-12-22T14:35:00Z', 1210], ['showreel-86-jumptop', '2026-12-22T14:33:00Z', 980], ['showreel-85-jumpbar', '2026-12-21T14:32:00Z', 1530], ['showreel-84-growbox', '2026-12-21T14:31:00Z', 84], ...old(24)]),
  'itturns.out': media('itturns.out', [['showreel-c3-hydroplane', '2026-12-22T14:36:00Z', 1040], ...old(12)]), techin20sec: media('techin20sec', old(14)) };
const labFile = { channels: { c3: { name: 'Turns Out', color: '#f2be4a' }, tech: { name: 'Tech', color: '#6b93ff' } }, tasks: [
  { id: 'l1', channel: 'tech', title: 'Pick the new Tech name', steps: ['Open your Tech account', 'Think of a name'], ask: 'What name did you pick?' },
  { id: 'l2', channel: 'tech', title: 'Rename the account to {{l1}}', after: 'l1', steps: ['Edit profile › Name'], copy: [{ label: 'Name', text: '{{l1}}' }, { label: 'Usernames, in order', text: 'isitworth isitworth.tech isitworthit' }], links: [{ label: 'Open Instagram', url: 'https://www.instagram.com/' }] }] };
labFile.tasks.push({ id: 'l3', channel: 'c3', title: 'Post: hydroplaning', reel: 'showreel-c3-hydroplane', when: 'Today 20:00' });
const labState = {};
const labRows = JSON.parse(readFileSync(join(ROOT, 'studio/lab.json'), 'utf8')), testFile = JSON.parse(readFileSync(join(ROOT, 'studio/tests.json'), 'utf8'));
labRows.rows.push({ id: 'hidden-row', kind: 'reel', ch: 'web', reel: 'showreel-999-unfinished', title: 'unfinished', versions: [{ v: 'V1', file: 'showreel-999-unfinished-v1', what: 'a' }, { v: 'V2', what: 'b' }] });
const held = [];
// the client's review (23 Dec 2026): tonight's reels and the ready Turns Out reel are approved; Thursday's trial waits for review
const reviews = { 'showreel-88-pinchzoom': { state: 'approved', day: TODAY, time: '20:00', valid: true }, 'trial:2026-12-23': { state: 'approved', day: TODAY, time: '20:00', valid: true }, 'showreel-c3-mirror-closer': { state: 'approved', day: TODAY, time: '20:00', valid: true } };
const calls = [];
const cover = (n) => { const t = ((caps[n] || {}).caption || n).split('\n')[0].replace(/[<&>]/g, '').slice(0, 60), hue = [...n].reduce((a, c) => a + c.charCodeAt(0), 0) % 360;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><rect width="1080" height="1920" fill="hsl(${hue},18%,11%)"/><circle cx="540" cy="760" r="300" fill="hsl(${hue},70%,55%)" opacity=".85"/><foreignObject x="90" y="1250" width="900" height="500"><div xmlns="http://www.w3.org/1999/xhtml" style="font:700 84px sans-serif;color:#fff">${t}</div></foreignObject></svg>`; };

let chromium; try { ({ chromium } = await import('playwright')); } catch { try { ({ chromium } = createRequire(import.meta.url)((await import('node:child_process')).execSync('npm root -g').toString().trim() + '/playwright')); } catch { console.log('STUDIO APP: SKIP (no playwright here)'); process.exit(0); } }
const b = await chromium.launch(), fails = [], errors = [];
// --mac: a quick desktop-size look (shots only; the asserts are written for the phone)
const MAC = process.argv.includes('--mac');
// the web studio switch: off in the main run (he posts web by hand: Post buttons), on with --web-auto
const AUTO_WEB = process.argv.includes('--web-auto');
let FAIL_REF = false, WOKE = true, refs = [
  { id: 52, created: '2026-12-23T10:00:00Z', channel: 'web', url: 'https://www.instagram.com/reel/abc/', note: null, state: 'new', reply: 'Being studied', stills: [] },
  { id: 49, created: '2026-12-20T05:00:00Z', channel: 'c3', file: { type: 'video/mp4', name: 'clip.mp4', size: 9e6 }, note: 'Love how the camera moves', state: 'studied', reply: 'The object stays in place and only the part being explained changes. We now use that in every fix scene.', stills: [] }];
let FAIL_REVIEW = false, FAIL_READ = false, FAIL_ASKS = false, FAIL_OUT = false, asks = [], out = [], crit = [];
const ctx = await b.newContext({ viewport: MAC ? { width: 1440, height: 900 } : { width: 390, height: 844 }, deviceScaleFactor: SHOTS ? (MAC ? 1 : 2) : 1, isMobile: !MAC, hasTouch: !MAC, ...(VIDEO ? { recordVideo: { dir: VIDEO, size: { width: 390, height: 844 } } } : {}) });
await ctx.addInitScript(`{ const D = Date, base = ${NOW}, t0 = D.now(); class F extends D { constructor(...a){ super(...(a.length ? a : [base + (D.now() - t0)])); } static now(){ return base + (D.now() - t0); } } globalThis.Date = F; }
  Object.defineProperty(navigator, 'clipboard', { value: { writeText: (t) => { window.__copied = t; return Promise.resolve(); } } }); navigator.canShare = () => false;`);
const page = await ctx.newPage();
page.on('pageerror', (e) => errors.push(e.message));
await page.route('**/*', async (route) => {
  const u = new URL(route.request().url()), p = u.pathname, m = route.request().method();
  if (u.hostname !== 'studio.test') return route.abort();
  const json = (o, s = 200) => route.fulfill({ status: s, contentType: 'application/json', body: JSON.stringify(o) });
  if (p === '/showreels/captions.json') return json(caps);
  if (p === '/api/showreels') return json({ showreels });
  if (p === '/api/uploaded') return json({ ids: ticks });
  if (p.startsWith('/api/uploaded/')) { calls.push(m + ' ' + p + ' ' + route.request().postData()); const n = decodeURIComponent(p.split('/').pop()); if (JSON.parse(route.request().postData()).on) ticks[n] = new Date(NOW).toISOString(); else delete ticks[n]; return json({ ok: true }); }
  if (p === '/api/trial') return json(trial);
  if (p === '/api/trial/hand') { calls.push(m + ' ' + p + ' ' + route.request().postData()); trial.rows.push({ day: TODAY, reel: 'showreel-92-textjump', state: 'posted', at: new Date(NOW).toISOString() }); return json({ ok: true }); }
  if (p === '/lab/lab.json') return json(labFile);
  if (p === '/studio/lab.json') return json(labRows);
  if (FAIL_READ && m === 'GET' && (p === '/api/review' || p === '/api/auto')) return json({ error: 'db-unavailable' }, 503);
  if (p === '/api/out' && m === 'GET') return FAIL_READ ? json({ error: 'db-unavailable' }, 503) : json({ items: out });
  if (p === '/api/out') { const bd = JSON.parse(route.request().postData()); calls.push(m + ' ' + p + ' ' + route.request().postData()); if (FAIL_OUT) return json({ error: 'db-unavailable' }, 503); out.forEach((o) => { if (o.key === bd.key) o.seen = bd.seen; }); return json({ ok: true }); }
  if (p === '/api/critical') return json({ items: crit });
  if (p === '/api/asks') return FAIL_READ || FAIL_ASKS ? json({ error: 'db-unavailable' }, 503) : json({ asks });
  if (/^\/api\/asks\/.*\/answer$/.test(p)) { calls.push(m + ' ' + p + ' ' + route.request().postData()); if (FAIL_ASKS) return json({ error: 'db-unavailable' }, 503); asks = asks.filter((a) => a.id !== p.split('/')[3]); return json({ ok: true, stored: true }); }
  if (p === '/api/review' && m === 'GET') return json({ reviews, stats: { web: { reviewed: 3, firstTime: 2 } } });
  if (p === '/api/review' && FAIL_REVIEW) return json({ error: 'db-unavailable' }, 503);
  if (p === '/api/review') { const bd = JSON.parse(route.request().postData()); calls.push(m + ' ' + p + ' ' + route.request().postData());
    if (bd.act === 'approve') reviews[bd.key] = { state: 'approved', day: bd.day, time: bd.time, valid: true }; else if (bd.act === 'notfit') reviews[bd.key] = { state: 'rework', day: bd.day, note: bd.note, valid: false }; else delete reviews[bd.key]; return json({ ok: true }); }
  if (p === '/api/refs' && m === 'GET') return json({ refs });
  if (p.startsWith('/api/refs')) { const h = route.request().headers()['content-type'] || '', raw = /json/.test(h) ? route.request().postData() : ''; calls.push(m + ' ' + p + u.search + ' ' + raw); if (FAIL_REF) return json({ error: 'db-unavailable' }, 503);
    if (/\/part$/.test(p)) return json({ ok: true, partNumber: +u.searchParams.get('n'), etag: 'e' }); if (/\/start$/.test(p)) return json({ ok: true, id: 77, partSize: 64 * 1048576 });
    if (/\/delete$/.test(p)) { refs = refs.filter((r) => r.id !== +p.split('/')[3]); return json({ ok: true }); }
    const bd = /json/.test(h) && raw ? JSON.parse(raw) : {}; if (p === '/api/refs') refs.unshift({ id: 78, created: new Date(NOW).toISOString(), channel: bd.channel, url: bd.url, note: bd.note, state: 'new', stills: [] }); return json({ ok: true, id: 78, woke: WOKE }); }
  if (p === '/api/shorts') return json({ posted: {} });
  if (p === '/api/auto' && m === 'POST') { const bd = JSON.parse(route.request().postData()); calls.push(m + ' ' + p + ' ' + route.request().postData()); held.splice(0, held.length, ...held.filter((x) => x !== bd.reel), ...(bd.hold ? [bd.reel] : [])); return json({ ok: true }); }
  if (p === '/api/auto') return json({ release: 'approval', channels: { web: { studio: AUTO_WEB, app: true }, c3: { studio: true, app: true }, tech: { studio: false, app: true } }, reels: [], held });
  if (p === '/api/yt') return json({ setUp: true, channels: { web: { connected: false }, c3: { connected: true, channel: 'Turns Out', url: 'https://youtube.com/@x' } } });
  if (p === '/studio/shorts.json') return json({ reels: {}, backlog: { on: true, from: '2020-01-01', reels: ['showreel-19-numbers', 'showreel-18-overscroll'] } });
  if (p === '/api/lab' && m === 'GET') return json({ state: labState });
  if (p === '/api/lab') { const bd = JSON.parse(route.request().postData()); calls.push(m + ' ' + p + ' ' + route.request().postData()); if (bd.undo) delete labState[bd.id]; else labState[bd.id] = { done_at: '2027-01-01T00:00:00.000Z', answer: bd.answer || null }; return json({ ok: true }); }
  if (p === '/api/yt/videos') return json({ readAt: '2026-12-23T12:00:00Z', channels: {}, videos: [
    { id: 'aaaaaaaaaa1', ch: 'web', reel: 'showreel-87-autofill', title: 'Autofill #Shorts', publishedAt: '2026-12-23T09:00:00Z', url: 'https://youtube.com/shorts/aaaaaaaaaa1', views: 50, likes: 9, comments: 0, watchSeconds: null },
    { id: 'aaaaaaaaaa2', ch: 'web', reel: 'showreel-86-jumptop', title: 'Jump #Shorts', publishedAt: '2026-12-22T09:00:00Z', url: 'https://youtube.com/shorts/aaaaaaaaaa2', views: 400, likes: 4, comments: 1, watchSeconds: null },
    { id: 'aaaaaaaaaa3', ch: 'c3', reel: null, title: 'Unknown one #Shorts', publishedAt: '2026-12-21T09:00:00Z', url: 'https://youtube.com/shorts/aaaaaaaaaa3', views: null, likes: null, comments: null, watchSeconds: null }] });
  if (p === '/api/perf') return json(perf[u.searchParams.get('account')] || { media: [] });
  if (p === '/api/feedback') { calls.push(m + ' ' + p); return json({ ok: true }); }
  if (/^\/reels\/.*-cover\.jpg$/.test(p)) return route.fulfill({ contentType: 'image/svg+xml', body: cover(p.slice(7, -10)) });
  if (/^\/reels\//.test(p)) { await new Promise((r) => setTimeout(r, 700)); return route.fulfill({ status: 200, contentType: 'video/mp4', body: Buffer.alloc(300000, 1) }); }   // a slow video: the row shows progress first
  let f = join(ROOT, p.endsWith('/') ? p + 'index.html' : p);
  if (!existsSync(f)) return route.fulfill({ status: 404, body: 'no' });
  const type = { '.html': 'text/html', '.json': 'application/json', '.png': 'image/png', '.svg': 'image/svg+xml' }[extname(f)] || 'application/octet-stream';
  return route.fulfill({ contentType: type, body: readFileSync(f) });
});
const shot = async (n, full) => { if (SHOTS) { await page.waitForTimeout(900); await page.evaluate(() => { const t = document.getElementById('toast'); if (t && !t.classList.contains('act')) t.className = 'toast'; }); await page.waitForTimeout(300); } if (SHOTS) await page.screenshot({ path: join(SHOTS, n + '.png'), fullPage: !!full }); };
const ok = (c, msg) => { if (!c) fails.push(msg); };
await page.goto('http://studio.test/studio/');
await page.waitForFunction(() => document.querySelectorAll('.lineup .card, .lineup .line-card').length > 0, null, { timeout: 8000 }).catch(() => {});
await page.waitForTimeout(400);
// Today = the day view: what needs him, then each day with one row per lane, Instagram and Shorts side by side
await page.waitForFunction(() => document.querySelectorAll('.lane').length > 0, null, { timeout: 8000 }).catch(() => {});
const lane = async (id, d = TODAY) => page.$(`[data-lane="${id}"][data-day="${d}"]`);
const attr = async (id, a, d = TODAY) => { const e = await lane(id, d); return e ? e.getAttribute(a) : null; };
ok((await page.$$(`[data-lane][data-day="${TODAY}"]`)).length >= 6, 'Today: a row for every lane (web, web trial, web new look, Tech, Turns Out, storytelling)');
ok(await attr('web', 'data-ig') === 'ready' && await attr('web', 'data-reel') === 'showreel-88-pinchzoom', 'Today: web main approved (' + await attr('web', 'data-ig') + ')');
ok(await attr('web-trial', 'data-ig') === 'ready' && await attr('web-trial', 'data-reel') === 'showreel-92-textjump', 'Today: web trial approved');
ok(await attr('tech', 'data-ig') === 'none' && !!(await page.$(`[data-day="${TODAY}"] .lane-none [data-lane="tech"]`)), 'Today: Tech, with nothing chosen, is in the shared line');
ok(await attr('story', 'data-ig') === 'none' && /One Last Thing/.test(await (await lane('story')).textContent()), 'Today: the One Last Thing row is one line when nothing is planned');
ok((await page.$$('[data-lane="toggle"]')).length === 1 && /re\.toggleNot started yet/.test(await (await lane('toggle')).textContent()), 'Today: re.toggle, not started, is one quiet word on today only, no gap on the other days');
ok(!/Prashant/.test(await page.textContent('main')), 'Today: speaks to him as you, never by name');
ok(await attr('web', 'data-shorts') === 'setup' && /Shortschannelnotconnectedyet/.test((await (await lane('web')).textContent()).replace(/\s+/g, '')) && !(await (await lane('web')).$('button.cell-add')), 'Today: a missing Shorts channel is one quiet line, no button in the row');
ok(await page.$('.setup-row[data-id="setup-yt-web"] a.cell-add[href="/yt/connect?ch=web"]') && !(await page.$('.setup-row[data-id="setup-ig-story"]')), 'Today: To set up lists each missing channel once with Add');
ok((await page.$$(`[data-day="${TODAY}"] .lane-none`)).length === 1 && /Not chosen yet/.test(await page.textContent(`[data-day="${TODAY}"] .lane-none`)), 'Today: lanes with nothing chosen share one line');
ok(!/With the Instagram OK|With Instagram/.test(await page.textContent('main')), 'Today: no Shorts line while the Short only follows Instagram');
ok(/Instagram \+ Shorts/.test(await page.textContent('main')), 'Today: while the Short follows Instagram, the one line names both');
{ const d = await page.evaluate(() => { const seen = {}, dup = []; document.querySelectorAll('.lane[data-reel]').forEach((l) => { const k = l.getAttribute('data-day') + ' ' + l.getAttribute('data-reel'); if (seen[k]) dup.push(k); seen[k] = 1; }); return { dup, cards: document.querySelectorAll('.lane[data-ig="review"]').length, top: document.querySelectorAll('.nc').length }; });
  ok(!d.dup.length && d.cards === d.top, 'Today: each reel has one card a day and the count matches the cards (' + JSON.stringify(d) + ')'); }
{ await page.click('#refresh'); await page.waitForTimeout(900); ok(/Updated \d/.test(await page.textContent('#toast')) && !(await page.$('#refresh.spin')), 'Refresh: loads again and says when (' + await page.textContent('#toast') + ')');
  const inp = await page.$('#main input'); if (inp) { await inp.fill('55'); await page.click('#refresh'); await page.waitForTimeout(200); ok(await inp.evaluate((e) => e.isConnected && e.value) === '55' && /typing/.test(await page.textContent('#toast')), 'Refresh: never loses something half typed'); await inp.fill(''); } }
ok(await attr('web-new', 'data-ig', '2026-12-24') === 'review', 'Tomorrow: the checked trial waits for his OK (' + await attr('web-new', 'data-ig', '2026-12-24') + ')');
ok(await attr('web-new', 'data-reel', '2026-12-24') === 'showreel-91-btnwiggle' && await attr('web-repost', 'data-reel', '2026-12-24') === 'showreel-35-list' && !(await lane('web-trial', '2026-12-24')), 'Two trials a day: the plan queue sits in the new look row, a repost in its own row in place of the trial');
ok((await page.$$('.nc')).length === 1 && /Tomorrow/.test(await page.textContent('.nc-t')) && !(await page.$('.nc.now, .nc.today')) && !(await page.$('.needs')) && !/needs? your OK/.test(await page.textContent('.need')), 'Needs you: one card for the reel that waits, its day and time in white (' + (await page.textContent('.need')) + ')');
// a tap opens the card: details and one way on, no Approve; approving happens on the reel's own page only (client 24 Dec 2026)
{ const n = calls.length; await page.click('.nc'); await page.waitForTimeout(450); ok(!(await page.$('#sheet [data-act=approve], #sheet [data-act=notfit]')) && /Goes out/.test(await page.textContent('#sheet')) && (await page.$$('#sheet #sh-foot button')).length === 1, 'Open card of a reel: no Approve on it, one button'); await shot('open-need');
  await page.click('#sheet [data-act=reel]'); await page.waitForTimeout(500); ok(await page.$('#sheet.on [data-act=approve]') && await page.$('#sheet .player') && !calls.slice(n).some((c) => /^POST/.test(c)), 'Go to the reel: its own page with the film and Approve; nothing was sent on the way'); await page.click('#sh-x'); await page.waitForTimeout(400); }
ok(/^Updated \d/.test(await page.textContent('#upd')), 'Today says when it was last checked (' + await page.textContent('#upd') + ')');
ok(!(await page.textContent('main')).includes('accordion'), 'Today: hidden reel without a note never shows');
{ const st = await page.$$('[data-story]'); const cfgS = JSON.parse(readFileSync(join(ROOT, 'studio/studio.json'), 'utf8')).stories.items; ok(st.length === cfgS.filter((x) => x.video).length && (await st[0].textContent()).includes('1. ' + cfgS[0].title) && !(await page.$('.stories .btn')) && (await page.textContent("main")).includes(JSON.parse(readFileSync(join(ROOT, "studio/studio.json"), "utf8")).stories.line), 'Stories: only a story whose video is stored shows, with the waiting line'); await st[0].click(); await page.waitForTimeout(400); ok(await page.$eval('.viewer video', (v) => v.getAttribute('src')) === cfgS[0].video, 'Stories: a tap plays its video'); await page.click('.viewer .vx'); await page.waitForTimeout(400); }
{ const gone = await page.evaluate(async () => { const A = window.__studio, n = ['showreel-story-2-bus-stop', 'showreel-story-3-tree'], old = n.map((k) => (A.S.caps[k] || {}).postOn); n.forEach((k) => { A.S.caps[k] = Object.assign({ channel: 'story', hidden: true }, A.S.caps[k], { postOn: '2026-12-25' }); });
    A.go('growth'); A.go('today'); await new Promise((r) => setTimeout(r, 300)); const t = document.querySelector('main').textContent; n.forEach((k, i) => { A.S.caps[k].postOn = old[i] || null; }); A.go('growth'); A.go('today'); await new Promise((r) => setTimeout(r, 300)); return !/Stories/.test(t) || t.slice(Math.max(0, t.indexOf('Stories') - 80), t.indexOf('Stories') + 120); });
  ok(gone === true, 'Stories: once every story has its own day, the Stories part goes away (' + gone + ')'); }
{ const why = await page.$$eval('.lane.empty[data-ig=rework]', (l) => l.map((e) => e.textContent)); ok(why.some((t) => /Being reworked · Test rework reel/.test(t)), 'A planned reel being reworked shows on its day with its title, not "No reel planned" (' + why.join(' | ') + ')'); }
await shot('1-today'); await shot('1-today-full', true);
if (MAC) { await b.close(); console.log('STUDIO APP: MAC SHOTS'); process.exit(0); }
if (AUTO_WEB) { const w = await lane('web'), t = await lane('web-trial');
  ok(/Uploads at 8 PM/.test(await w.textContent()) && !(await w.$('.lane-go')), 'Web switch on: the web reel says the studio uploads it, no Post button');
  ok(/You post at 8 PM/.test(await t.textContent()) && await t.$('.lane-go'), 'Web switch on: the trial is still posted by hand (Post button)');
  await b.close(); console.log(fails.length ? 'STUDIO APP (web auto): FAIL\n- ' + fails.join('\n- ') : 'STUDIO APP (web auto): PASS'); process.exit(fails.length ? 1 : 0); }
// Post sheet: web reel
await page.click(`.lane[data-lane="web"][data-day="${TODAY}"] .lane-go`); await page.waitForTimeout(450);
const sh = await page.textContent('#sheet');
['Save video', 'Save cover', 'Post text', 'I posted it'].forEach((w) => ok(sh.includes(w), 'Post sheet: ' + w));
ok(/1 of 2/.test(sh), 'Post sheet: says 1 of 2');
await shot('2-post-sheet');
// Save video (iOS 23 Dec: share sheet refused after a long fetch): the file loads when the sheet opens; a tap once it's in opens the share sheet at once with the mp4
await page.evaluate(() => { window.__shared = []; navigator.canShare = () => true; navigator.share = (d) => { window.__shared.push(d.files.map((f) => f.name + ' ' + f.type + ' ' + f.size).join()); return Promise.resolve(); }; });
ok(/Getting it|Ready/.test(await page.textContent('#sheet .save-row')), 'Save video: the row says it is loading (' + (await page.textContent('#sheet .save-row small')) + ')');
await page.click('#sheet .save-row'); await page.waitForTimeout(1500);
ok(/Ready: tap to save/.test(await page.textContent('#sheet .save-row')), 'Save video: a tap while loading says "Ready: tap to save" when it is in');
await page.click('#sheet .save-row'); await page.waitForTimeout(200);
const shared = await page.evaluate(() => window.__shared); ok(shared.length === 1 && /\.mp4 video\/mp4 300000/.test(shared[0]), 'Save video: the share sheet gets the whole mp4 (' + shared.join() + ')');
ok(/Saved/.test(await page.textContent('#sheet .save-row')), 'Save video: says Saved');
await page.click('#sheet .save-row:nth-child(2)'); await page.waitForTimeout(200); ok((await page.evaluate(() => window.__shared)).length === 2, 'Save cover: one tap opens the share sheet');
ok(await page.$('#sheet a.open-file[target=_blank]'), 'Save video: "Open the video" fallback link');
await page.click('#sheet .steps .step:first-child .btn'); await page.waitForTimeout(100);
ok(((await page.evaluate(() => window.__copied)) || '').length > 40, 'Copy post text copies the caption');
await page.click('#sh-foot .btn.go'); await page.waitForTimeout(300);
ok(calls.some((c) => c.startsWith('PUT /api/uploaded/showreel-88-pinchzoom')), 'I posted it: PUT /api/uploaded');
const nextBtn = await page.$('#sh-foot .btn.next'); ok(nextBtn && /Next · Web trial/.test(await nextBtn.textContent()), 'After posting: Next button to the trial');
await shot('3-after-posted');
if (nextBtn) { await nextBtn.click(); await page.waitForTimeout(450); const t2 = await page.textContent('#sheet'); ok(/Trial ON/.test(t2) && /Auto-share OFF/.test(t2), 'Trial sheet: Trial ON / Auto-share OFF'); ok(/Why does the line you are reading jump/.test(t2), 'Trial sheet: trial first line as title'); await shot('4-trial-sheet');
  await page.click('#sh-foot .btn.go'); await page.waitForTimeout(400); ok(calls.some((c) => c.startsWith('POST /api/trial/hand')), 'Trial: I posted it posts /api/trial/hand'); }
await page.click('#sh-x'); await page.waitForTimeout(400);
ok(await attr('web', 'data-ig') === 'posted' && await attr('web-trial', 'data-ig') === 'posted', 'Today after both posted: both rows say Posted');
// Today by upload time (client 25 Dec 2026): every day in time order, the uploaded ones last, kept after a reload; back to the fixed rows with one tap
{ await page.click('.tab[data-s=today]'); await page.waitForTimeout(300);
  const rows = () => page.$$eval('.dayv', (s) => s.map((x) => [...x.querySelectorAll('.lane[data-reel], .lane[data-old]')].map((e) => ({ at: (e.querySelector('.lane-at') || {}).textContent || '', up: /Posted/.test(e.textContent), id: e.dataset.lane })))), min = (a) => { const m = /(\d+)(?::(\d+))? (AM|PM)/.exec(a); return m ? (m[1] % 12) * 60 + +(m[2] || 0) + (m[3] === 'PM' ? 720 : 0) : 9999; };
  const was = await rows(); ok(await page.getAttribute('.sort [data-sort=channel]', 'aria-pressed') === 'true', 'Order: by channel until he picks');
  await page.click('.sort [data-sort=time]'); await page.waitForTimeout(400); const now = await rows();
  ok(now.every((d) => { const w = d.filter((x) => !x.up).map((x) => min(x.at)), u = d.findIndex((x) => x.up); return w.every((v, i) => !i || w[i - 1] <= v) && (u < 0 || d.slice(u).every((x) => x.up)); }) && now.map((d) => d.length).join() === was.map((d) => d.length).join(), 'Order: by time on every day, the uploaded ones last, no reel lost'); await shot('5d-by-time');
  await page.reload(); await page.waitForTimeout(1500); ok(await page.getAttribute('.sort [data-sort=time]', 'aria-pressed') === 'true', 'Order: his pick is kept on this phone');
  await page.click('.sort [data-sort=channel]'); await page.waitForTimeout(400); ok(JSON.stringify(await rows()) === JSON.stringify(was), 'Order: back to the fixed rows'); }
// Older web reels on Shorts (client 24 Dec 2026): their own row, one a day; one can be taken out and put back, and nothing asks for his OK
await page.click('.tab[data-s=today]'); await page.waitForTimeout(300); await page.click('.row-c[data-row=web-old]'); await page.waitForTimeout(400);
{ const old = () => page.$$eval('[data-old]', (x) => x.map((e) => e.dataset.old + ' ' + e.dataset.day)), a = await old(); ok(a.length === 2 && /19-numbers/.test(a[0]) && a[0].slice(-10) < a[1].slice(-10), 'Old Shorts: one a day, in order (' + a.join(', ') + ')');
  ok(!(await page.$('[data-old] .lane-go')) && /Approved, one each morning/.test(await page.textContent('#main')), 'Old Shorts: approved already, no Approve'); await shot('5c-old-shorts');
  await page.click('[data-old]'); await page.waitForTimeout(450); await page.click('#sheet [data-act=out]'); await page.waitForTimeout(700); const b = await old(); ok(b.length === 1 && /18-overscroll/.test(b[0]) && b[0].slice(-10) === a[0].slice(-10) && calls.some((c) => /POST \/api\/auto .*"hold":true/.test(c)), 'Old Shorts: taking one out moves the next one up');
  await page.click('.setup-row .cell-add'); await page.waitForTimeout(600); ok((await old()).length === 2 && !held.length, 'Old Shorts: Put it back'); }
await page.click('.row-c[data-row=all]'); await page.waitForTimeout(300);
// Lab (client 24 Dec 2026): the versions of an idea side by side, oldest first, only to look; the running tests at the bottom
await page.click('.tab[data-s=lab]'); await page.waitForTimeout(300);
{ const cards = await page.$$eval('[data-lab=web-look] .lab-v', (x) => x.map((e) => e.textContent + (e.className.includes('now') ? '|now' : ''))), n = labRows.rows[0].versions.length;
  ok(cards.length === n && /V1/.test(cards[0]) && cards.filter((x) => x.endsWith('|now')).length === 1 && cards[n - 1].endsWith('|now'), 'Lab: the look row runs oldest to newest, only the last is outlined');
  ok(await page.$$eval('[data-lab=web-look] .lab-v', (x) => new Set(x.map((e) => Math.round(e.getBoundingClientRect().top))).size === 1 && x[0].offsetWidth * 4 < 390), 'Lab: the cards sit side by side, about four across');
  ok(await page.$$eval('[data-lab=web-look] .lab-v', (x) => new Set(x.map((e) => Math.round(e.querySelector('b').getBoundingClientRect().top))).size === 1 && x.every((e) => { const t = e.querySelector('small'); return t.scrollWidth <= t.clientWidth && t.offsetHeight < 24; })), 'Lab: the numbers line up and each caption fits one line'); }
ok(/Best so far: V2/.test(await page.textContent('[data-lab=web-look] .lab-l')), 'Lab: the row says the best version and why');
ok(!(await page.$('[data-lab=hidden-row]')), 'Lab: an unfinished reel has no row');
ok(!/Approve|Not fit|Done/.test(await page.textContent('#main')) && !(await page.$('#main textarea')), 'Lab: nothing to approve or answer');
ok(await page.evaluate(() => { const m = document.getElementById('main'), T = m.querySelector('.lab-tests'), R = m.querySelectorAll('.lab-row'); return !!(R[R.length - 1].compareDocumentPosition(T) & 4) && document.documentElement.scrollWidth <= 390; }), 'Lab: the tests come last and the page does not scroll sideways'); await shot('5-lab', true);
{ const txt = await page.textContent('.lab-tests'); ok((await page.$$('.lab-tests .test')).length === testFile.tests.length && testFile.tests.every((x) => txt.includes(x.question) && (!x.note || txt.includes(x.note))), 'Lab: every test shows, always with its note'); }
await page.click('[data-lab=web-look] .lab-v'); await page.waitForTimeout(450); ok(/topics changed too/.test(await page.textContent('#sheet')) && /1,414/.test(await page.textContent('#sheet')), 'Lab: a version opens with its reach and the honest reason'); await shot('5b-lab-version'); await page.click('#sh-x'); await page.waitForTimeout(400);
await page.click('.lab-tests .test'); await page.waitForTimeout(450); ok(/With it/.test(await page.textContent('#sheet')) && /What we read/.test(await page.textContent('#sheet')), 'Lab: a test opens with its two sides and what we read'); await page.click('#sh-x'); await page.waitForTimeout(400);
// Review (client 23 Dec 2026): Thursday's trial waits for review; nothing to post until approved; send back with a note, then approve with a time
await page.click('.tab[data-s=calendar]'); await page.waitForTimeout(300);
ok(/1 reel waits for your review/.test(await page.textContent('.rv-head')) && /Web 2 of 3/.test(await page.textContent('.rv-head')), 'Review: the calendar says what waits and the first-time count');
const rvBtn = await page.$('.cal-reel[data-reel="showreel-91-btnwiggle"][data-st="review"]'); ok(rvBtn, 'Review: the waiting reel is on its day with a Review mark');
await shot('6a-calendar-review');
if (rvBtn) { await rvBtn.click(); await page.waitForTimeout(450); const rs = await page.textContent('#sheet');
  ok(/Waiting for your review/.test(rs) && /Post text/.test(rs) && await page.$('#sheet .player video') && await page.$('#sheet .rv-cover img') && await page.$('#sheet input[type=time]'), 'Review sheet: the video, cover, post text and a time');
  ok(!/I posted it/.test(rs), 'Review sheet: no "I posted it" before approval');
  ok(await page.$('#sheet .rv-day') && (await page.$$('#sheet .rv-day option')).length >= 2, 'Not fit: keep the day or move it');
  await shot('6b-review-sheet', true);
  ok(await page.$('#sheet [data-act=notfit]') && await page.$('#sheet [data-act=approve]'), 'Review: Not fit and Approve side by side');
  await page.click('#sheet [data-act=notfit]'); await page.waitForTimeout(300); await page.click('#sheet .rv-tags .chip:nth-child(1)'); await page.click('#sheet .rv-tags .chip:nth-child(4)'); await page.fill('#sheet .rv-back textarea', 'The opening is too slow'); await shot('6c-notfit'); await page.click('#sheet [data-act=notfit]'); await page.waitForTimeout(600); ok(/Web new look sent back/.test(await page.textContent('#sheet .aft')), 'After Not fit: the sheet says what was sent back'); await page.click('#sheet [data-act=stop]'); await page.waitForTimeout(400);
  ok(calls.some((c) => /POST \/api\/review .*"key":"trial:2026-12-24".*"act":"notfit".*"Sound, Too slow: The opening is too slow"/.test(c)), 'Send back posts the quick taps and the note');
  ok(await page.$('.cal-reel[data-reel="showreel-91-btnwiggle"][data-st="rework"]'), 'After send back: the reel shows "Sent back"');
  await page.click('.cal-reel[data-reel="showreel-91-btnwiggle"]'); await page.waitForTimeout(450);
  ok(/The opening is too slow/.test(await page.textContent('#sheet')), 'The sheet shows his note');
  ok(!(await page.$('#sh-foot [data-act=approve]')), 'A reel sent back has no Approve (only Undo)');
  await page.click('#sheet .undo'); await page.waitForTimeout(600); await page.click('.cal-reel[data-reel="showreel-91-btnwiggle"]'); await page.waitForTimeout(450);
  await page.fill('#sheet input[type=time]', '21:30'); await page.click('#sh-foot [data-act=approve]'); await page.waitForTimeout(600); ok(/Web new look approved/.test(await page.textContent('#sheet .aft')) && /9:30 PM/.test(await page.textContent('#sheet .aft')), 'After Approve: the sheet says what was approved and for when'); await page.click('#sheet [data-act=stop]'); await page.waitForTimeout(400);
  ok(calls.some((c) => /POST \/api\/review .*"act":"approve".*"day":"2026-12-24".*"time":"21:30"/.test(c)), 'Approve posts the day and his time');
  ok(await page.$('.cal-reel[data-reel="showreel-91-btnwiggle"][data-st="ready"]') && /9:30 PM/.test(await page.textContent('.cal-reel[data-reel="showreel-91-btnwiggle"]')), 'After approval: the reel is OK at 9:30 PM'); }
// a failed Approve: clear message, sheet stays, nothing looks saved
// NEEDS YOU (24 Dec 2026): asks that are not reels, soonest first, colours by time, a tap opens the page, the answer takes the card away, a failed save brings it back
{ const iso = (h) => new Date(NOW + h * 36e5).toISOString(), keys = () => page.$$eval('.nc', (l) => l.map((e) => e.getAttribute('data-key'))), again = async () => { await page.click('.tab[data-s=today]'); await page.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await page.waitForTimeout(700); };
  await page.waitForTimeout(1800);   // the reel approved just above leaves the row first
  await page.click('.tab[data-s=today]'); await page.waitForTimeout(300); ok(!(await page.$('.need')) && !(await page.$('.need-err')), 'Needs you: nothing waiting = no section at all');
  asks = [{ id: 'tonight', question: 'Is the new Tech name fine?', kind: 'yesno', channel: 'tech', due: iso(3.5) }, { id: 'later', question: 'Something for later', kind: 'yesno', due: iso(80) }, { id: 'voice', question: 'Pick a voice for the zoom reel', why: 'It decides the sound of tonight\u2019s reel.', kind: 'choice', channel: 'tech', due: iso(.5), options: [{ label: 'Voice A', audio: '/reels/study/a.mp4' }, { label: 'Voice B', audio: '/reels/study/b.mp4' }, { label: 'Voice C', audio: '/reels/study/c.mp4' }] }];
  await again(); const k = await keys(); ok(k[0] === 'ask:voice' && k[2] === 'ask:later' && k.length === 3, 'Needs you: soonest first (' + k.join(', ') + ')');
  ok(/30 min left/.test(await page.textContent('.nc.now')) && (await page.$$('.nc.now')).length === 1 && (await page.$$('.nc.today')).length === 1 && /^1 of 3$/.test(await page.textContent('.need-h span')) && (await page.$$('.need-dots i')).length === 3, 'Needs you: 30 min left in red, 1 of 3, three dots'); await shot('needs-1'); if (SHOTS) { const v = page.viewportSize(); await page.setViewportSize({ width: 1280, height: 800 }); await page.waitForTimeout(400); await shot('needs-mac'); await page.setViewportSize({ width: 320, height: 640 }); await page.waitForTimeout(400); await shot('needs-small'); await page.setViewportSize(v); await page.waitForTimeout(300); }
  await page.$eval('.need-row', (e) => e.scrollTo(e.children[1].offsetLeft - e.children[0].offsetLeft, 0)); await page.waitForTimeout(500); ok(/^2 of 3$/.test(await page.textContent('.need-h span')), 'Needs you: a swipe moves the count (' + await page.textContent('.need-h span') + ')'); await shot('needs-2');
  await page.evaluate(() => window.__studio.draw()); await page.waitForTimeout(200); ok(/^2 of 3$/.test(await page.textContent('.need-h span')), 'Needs you: a refresh keeps the card he is on'); await page.$eval('.need-row', (e) => e.scrollTo(0, 0)); await page.waitForTimeout(500);
  await page.click('.nc[data-key="ask:voice"]'); await page.waitForTimeout(450); ok((await page.$$('#sheet.on .ask-opt audio')).length === 3 && await page.$('#sh-foot .btn[disabled]'), 'Ask: three voices with a player each, nothing to send before a pick'); await page.click('.ask-opt:nth-of-type(2) button'); await page.fill('.ask-note', 'warmer'); await shot('needs-ask');
  FAIL_ASKS = true; await page.click('#sh-foot .btn'); await page.waitForTimeout(500); ok(/Not saved/.test(await page.textContent('.nc[data-key="ask:voice"]')) && /Not saved/.test(await page.textContent('#toast')), 'Ask: a failed answer brings the card back and says so'); FAIL_ASKS = false;
  await page.click('.nc[data-key="ask:voice"]'); await page.waitForTimeout(450); ok(await page.inputValue('.ask-note') === 'warmer', 'Ask: what he wrote is still there'); await page.click('.ask-opt:nth-of-type(2) button'); await page.click('#sh-foot .btn'); await page.waitForTimeout(500);
  ok(/Sent/.test(await page.textContent('.nc[data-key="ask:voice"]')) && calls.some((c) => /asks\/voice\/answer \{"answer":"Voice B: warmer"\}/.test(c)), 'Ask: the pick and the note are sent, the card says Sent'); await page.waitForTimeout(1900); ok(!(await keys()).includes('ask:voice'), 'Ask: the answered card leaves');
  // reels due after tomorrow share one last card that opens the list, and the tab's number leaves them out
  const LT = ['showreel-82-signpad', 'showreel-95-spinwobble'], old = LT.map((n) => ({ ...caps[n] })); LT.forEach((n, i) => { Object.assign(caps[n], { hidden: false, status: undefined, postOn: i ? '2026-12-26' : '2026-12-25', postAt: i ? '14:00' : '12:00', looked: { ok: true, line: 'Fine', by: 'test' } }); if (!showreels.some((r) => r.name === n)) showreels.push({ ...showreels[0], name: n }); });
  await page.click('.tab[data-s=today]'); await page.click('#refresh'); await page.waitForTimeout(1200); { const kk = await keys(), w = await page.textContent('.nc[data-key="later"]').catch(() => ''), n = await page.textContent('#dot'); ok(kk[kk.length - 1] === 'later' && /2 more for later/.test(w) && /First dueFri12 PM/.test(w) && !kk.some((x) => LT.includes(x)) && n === String(kk.length - 1), 'For you: later reels share one last card, not counted on the tab (' + kk.join(', ') + ' · ' + w + ' · ' + n + ')'); }
  { const n = LT[1], at = '2026-12-23T07:00:00Z', later = () => page.textContent('.nc[data-key="later"]'); reviews[n] = { state: 'back', day: '2026-12-26', at, valid: false }; await page.click('#refresh'); await page.waitForTimeout(1200); ok(/1 more for later/.test(await later()), 'Reworked: a new film the studio has not looked at stays out of his row');
    caps[n].looked.at = '2026-12-23T08:00:00Z'; await page.click('#refresh'); await page.waitForTimeout(1200); ok(/2 more for later/.test(await later()), 'Reworked: looked at after his Not fit, it needs him again'); delete reviews[n]; await page.click('#refresh'); await page.waitForTimeout(1200); }
  await page.$eval('.need-row', (e) => e.scrollTo(9999, 0)); await page.waitForTimeout(400); await shot('later-card'); await page.click('.nc[data-key="later"]'); await page.waitForTimeout(450); ok((await page.$$('#sheet.on .later-r')).length === 2, 'For later: the list opens'); await shot('later-list'); await page.click('.later-r'); await page.waitForTimeout(450); ok(await page.$('#sheet.on #sh-foot [data-act=approve]'), 'For later: a tap opens that reel to review');
  await page.click('#sh-x'); await page.waitForTimeout(400); LT.forEach((n, i) => { Object.keys(caps[n]).forEach((x) => delete caps[n][x]); Object.assign(caps[n], old[i], { hidden: true }); }); await page.click('#refresh'); await page.waitForTimeout(1200);
  // what went out joins the same row, after the asks; a failed one leads it; Done with Undo; a failed save says so
  const up = (h, u) => ({ st: 'up', at: iso(-h), url: u }), IG = 'https://www.instagram.com/reel/x/', YT = 'https://www.youtube.com/shorts/x';
  out = [{ key: 'showreel-88-pinchzoom', reel: 'showreel-88-pinchzoom', ch: 'web', trial: false, ig: up(1, IG), yt: up(.9, YT), bad: false, seen: false }, { key: 'trial:2026-12-23', reel: 'showreel-92-textjump', ch: 'web', trial: true, first: null, ig: up(2, IG), yt: { st: 'uploading', at: null, url: null }, bad: false, seen: false },
    { key: 'showreel-c3-mirror-closer', reel: 'showreel-c3-mirror-closer', ch: 'c3', trial: false, ig: up(3, IG), yt: { st: 'failed', at: null, url: null }, bad: true, seen: false }, { key: 'old', reel: 'showreel-88-pinchzoom', ch: 'web', trial: false, ig: up(5, IG), yt: null, bad: false, seen: true }];
  await again(); { const kk = await keys(); ok(kk.length === 5 && kk[0] === 'out:showreel-c3-mirror-closer' && kk[2] === 'ask:later' && kk[3] === 'out:showreel-88-pinchzoom' && kk[4] === 'out:trial:2026-12-23', 'For you: a failed upload, then the asks, then what went out, newest first (' + kk.join(', ') + ')'); }
  const card = (k) => `.nc[data-key="out:${k}"]`, PZ = card('showreel-88-pinchzoom'), text = (q) => page.textContent(q), shut = async () => { await page.click('#sh-x'); await page.waitForTimeout(400); }, tap = async (q) => { await page[MAC ? 'click' : 'tap'](q); await page.waitForTimeout(500); };
  ok(!(await page.$('.nc a, .nc button, .nc input')) && (await page.$$('.nc')).length === (await page.$$('button.nc')).length, 'Closed cards: nothing inside them can be tapped, only the card itself');
  ok(/On Instagram, not on Shorts/.test(await text(card('showreel-c3-mirror-closer') + ' .nc-s.bad')) && /Web main.*Out on both · /.test(await text(PZ)) && /Web trial.*Short on its way/.test(await text(card('trial:2026-12-23'))) && !/both/.test(await text(card('trial:2026-12-23'))), 'Closed cards: kind, name and one short state; "both" only when both are up');
  await shot('out-1'); await page.$eval('.need-row', (e) => e.scrollTo(e.children[3].offsetLeft - e.children[0].offsetLeft, 0)); await page.waitForTimeout(500); await shot('out-2');
  await tap(PZ); { const n = calls.length, l = await page.$$eval('#sheet .oc-p a', (x) => x.map((e) => { const b = e.getBoundingClientRect(); return { h: e.href, t: e.target, top: b.top, bottom: b.bottom, w: b.width }; })); ok(n === calls.length && l.length === 2 && l[0].h === IG && l[1].h === YT && l.every((x) => x.t === '_blank' && x.bottom - x.top >= 48 && x.w >= 90) && l[1].top - l[0].bottom >= 14, 'Open card: Instagram and Shorts each with a large button, well apart (' + JSON.stringify(l.map((x) => [Math.round(x.top), Math.round(x.bottom), Math.round(x.w)])) + ')'); }
  ok(/Web main[^]*Went out.*Today, .*By the studio/.test(await text('#sheet')) && await page.$eval('#sheet', (e) => { const y = (q) => e.querySelector(q).getBoundingClientRect().top; return y('h2') < y('.oc-d') && y('.oc-d') < y('.oc-p') && y('.oc-p:last-child') + 80 < y('[data-act=done]'); }), 'Open card: what it is, the details, what to check, then Done last and set apart'); await shot('open-out');
  for (const [p, u] of [['Instagram', IG], ['Shorts', YT]]) { await page.context().route(u, (r) => r.fulfill({ contentType: 'text/html', body: 'live post' })); const [pop] = await Promise.all([page.context().waitForEvent('page'), page[MAC ? 'click' : 'tap'](`#sheet .oc-p[data-p=${p}] a`)]); await pop.waitForLoadState(); ok(pop.url() === u && await page.$('#sheet.on .oc-p'), `Open card: a tap on ${p} opens that post, the app stays where it was`); await pop.close(); }
  await shut(); ok(/^4 of 5$/.test(await text('.need-h span')), 'Open card: closing it keeps his place in the row');
  await tap(card('showreel-c3-mirror-closer')); ok(/Not up/.test(await text('#sheet .oc-p[data-p=Shorts]')) && !(await page.$('#sheet .oc-p[data-p=Shorts] a')) && !(await page.$('#sheet [data-act=done]')), 'Open card: a failed Short is said plainly and cannot be marked done'); await shot('open-failed'); await shut();
  await tap(card('trial:2026-12-23')); ok(/as a trial/.test(await text('#sheet')) && /on its way/.test(await text('#sheet .oc-p[data-p=Shorts]')) && !(await page.$('#sheet [data-act=done]')) && /once the Short is up/.test(await text('#sh-foot')), 'Open card: a trial says so, a Short on its way says so and has no Done yet'); await shot('open-trial'); await shut();
  FAIL_OUT = true; await tap(PZ); await tap('#sheet [data-act=done]'); await page.waitForTimeout(400); ok(/not saved/i.test(await text(PZ)) && /Not saved/.test(await text('#toast')), 'Done: one that was not saved says so and the card stays'); FAIL_OUT = false;
  await tap(PZ); await tap('#sheet [data-act=done]'); ok(/Done/.test(await text(PZ + ' .nc-s')) && /Undo/.test(await text('#toast')), 'Done: the card says Done, Undo at the bottom'); await shot('undo'); await tap('#toast button'); ok(/Out on both/.test(await text(PZ)) && !out[0].seen, 'Done: Undo brings it back');
  const before = calls.length; await tap(PZ); await tap('#sheet [data-act=done]'); await page.waitForTimeout(7000); ok(!(await page.$(PZ)) && out[0].seen && !calls.slice(before).some((c) => /api\/(uploaded|trial|review)/.test(c)) && /^4 of 4$/.test(await text('.need-h span')), 'Done: the card leaves, his place in the row stays, nothing about the post itself is touched');
  // something only to read: Mark as read waits 5 s for an Undo, then is sent once
  asks = [{ id: 'note', question: 'The weekly numbers are ready', why: 'Two reels did better than usual.', kind: 'read', due: iso(5) }]; out = []; await again(); ok(/To read/.test(await text('.nc[data-key="ask:note"]')), 'To read: its card says so'); await tap('.nc[data-key="ask:note"]'); ok(await text('#sh-foot .btn') === 'Mark as read' && !/needed by/.test(await text('#sheet')) && !/\d (AM|PM)/.test(await text('.nc[data-key="ask:note"]')), 'To read: Mark as read, no deadline'); await shot('open-read');
  { const sent = () => calls.filter((c) => /asks\/note\/answer/.test(c)).length; await tap('#sh-foot .btn'); await tap('#toast button'); await page.waitForTimeout(5200); ok(sent() === 0 && await page.$('.nc[data-key="ask:note"]'), 'To read: Undo in time and nothing is sent'); await tap('.nc[data-key="ask:note"]'); await tap('#sh-foot .btn'); await page.waitForTimeout(6300); ok(sent() === 1 && !(await page.$('.nc[data-key="ask:note"]')), 'To read: marked, sent once, the card leaves'); }
  asks = []; out = []; await again(); ok((await keys()).every((x) => !/^(ask|out):/.test(x)), 'For you: answered and ticked cards are gone'); }
await page.click('.tab[data-s=calendar]'); await page.waitForTimeout(300); await page.click('.cal-reel[data-reel="showreel-91-btnwiggle"]'); await page.waitForTimeout(450); await page.click('#sheet .undo'); await page.waitForTimeout(700);
FAIL_REVIEW = true; { const rb = await page.$('.cal-reel[data-reel="showreel-91-btnwiggle"]'); if (rb) { await rb.click(); await page.waitForTimeout(450); await page.click('#sh-foot [data-act=approve]'); await page.waitForTimeout(600);
  ok(/Not saved/.test(await page.textContent('#toast')) && await page.getAttribute('.cal-reel[data-reel="showreel-91-btnwiggle"]', 'data-st') === 'review', 'A failed Approve says "Not saved" and the reel still waits'); ok(await page.$('#sheet.on [data-act=approve]'), 'A failed Approve: his page is still open to try again'); await page.click('#sh-x'); await page.waitForTimeout(400); await page.click('.tab[data-s=today]'); await page.waitForTimeout(300); ok(/Not saved/.test(await page.textContent('.nc')), 'A failed Approve brings the card back'); await page.click('.tab[data-s=calendar]'); await page.waitForTimeout(300); } else ok(false, 'a reel to review for the failure test'); } FAIL_REVIEW = false;
// ONE ROW AT A TIME, the same order every day, and what comes next (client 24 Dec 2026 22:20 IST): the real plan of the coming days, all waiting for him
{ const real = JSON.parse(readFileSync(join(ROOT, 'showreels/captions.json'), 'utf8')), T1 = '2026-12-26';
  for (const n in real) { const m = real[n]; if (!m || m.hidden || !(m.postOn >= '2026-12-24' && m.postOn <= '2026-12-31')) continue; caps[n] = { ...m, looked: { ok: true, line: 'Fine', by: 'test' } }; if (!showreels.some((r) => r.name === n)) showreels.push({ ...showreels[0], name: n, cover: `/reels/${n}-cover.jpg?v=1` }); }
  const plan = JSON.parse(readFileSync(new URL('../../design/trial-plan.json', import.meta.url), 'utf8')); trial.queue = plan.queue; trial.reposts = plan.reposts;
  const sel = (id) => `.row-c[data-row="${id}"]`, num = async (id) => ((await page.$(sel(id) + ' i')) ? +(await page.textContent(sel(id) + ' i')) : 0), rows = () => page.$$eval('.lane[data-reel]', (l) => l.map((e) => [e.getAttribute('data-day'), e.getAttribute('data-lane'), e.getAttribute('data-ig')]));
  await page.click('.tab[data-s=today]'); await page.click('#refresh'); await page.waitForTimeout(1300); await page.waitForSelector(sel('all')); const ids = await page.$$eval('.row-c', (l) => l.map((e) => e.getAttribute('data-row')));
  ok(ids.join() === 'all,web,web-trial,web-new,web-repost,web-old,tech,c3,story,toggle', 'Rows: All, then the rows in the fixed order (' + ids.join() + ')');
  { const l = await rows(), bad = l.filter((x, i) => i && l[i - 1][0] === x[0] && ids.indexOf(l[i - 1][1]) > ids.indexOf(x[1])); ok(l.length > 12 && !bad.length, 'Every day has the same order, whatever the upload times (' + JSON.stringify(bad) + ')'); }
  { let sum = 0; for (const id of ids.slice(1)) sum += await num(id); ok(sum === await num('all') && sum > 10, 'Rows: the counts add up to All (' + sum + ')'); }
  await shot('r1-today'); await page.$eval('.rows', (e) => window.scrollTo(0, e.offsetTop - 60)); await shot('r2-rows'); await page.$eval(`.dayv[data-day="${T1}"]`, (e) => window.scrollTo(0, e.getBoundingClientRect().top + window.scrollY - 130)); await shot('r3-saturday');
  // approve one: what was approved, then the next one by name; nothing opens by itself
  await page.click(`.lane[data-day="${T1}"][data-lane="web"] .lane-go`); await page.waitForTimeout(500); const big = await page.$eval('#sheet .pill.huge', (e) => parseFloat(getComputedStyle(e).fontSize)); ok(big >= 24 && /Web main/.test(await page.textContent('#sheet .pill.huge')) && /Sat 26 Dec, 2 PM · 1 of \d that day/.test(await page.textContent('#sheet .rv-place')) && /Approve Web main/.test(await page.textContent('#sh-foot')), 'Review page: the name large, its day, time and place, and again on Approve (' + await page.textContent('#sheet .rv-place') + ')'); await shot('r4-review');
  await page.click('#sh-foot [data-act=approve]'); await page.waitForTimeout(700); ok(/Web main approved/.test(await page.textContent('#sheet .aft')) && /For Sat 26 Dec, 2 PM/.test(await page.textContent('#sheet .aft')) && !(await page.$('#sheet .player')) && /Next: Web (trial|new look|repost)/.test(await page.textContent('#sheet [data-act=next]')), 'After Approve: says so, names the next, opens nothing (' + await page.textContent('#sheet') + ')'); await shot('r5-approved');
  { const want = (await page.textContent('#sheet [data-act=next] b')).replace('Next: ', ''); await page.click('#sheet [data-act=next]'); await page.waitForTimeout(500); ok((await page.textContent('#sheet .pill.huge')) === want && await page.$('#sheet .player'), 'Next opens the reel it named (' + want + ')'); await page.click('#sh-x'); await page.waitForTimeout(400); }
  ok((await page.$$('.lane-next')).length === 1, 'One reel is marked as the next upload');
  // one row: only its reels, further ahead than the week, Next inside it, kept after a reload, the way back in view
  await page.evaluate(() => window.scrollTo(0, 0)); await page.click(sel('toggle')); await page.waitForTimeout(400); { const l = await rows(); ok(l.length === await num('toggle') && l.length >= 6 && l.every((x) => x[1] === 'toggle') && l.some((x) => x[0] > '2026-12-29'), 'One row: all its reels, also past seven days (' + l.length + ')'); }
  ok(/Only re\.toggle/.test(await page.textContent('.rows-on')) && await page.$('.rows-on .btn'), 'One row: says so, with Show all'); await shot('r6-one-row');
  await page.click('.lane .lane-go'); await page.waitForTimeout(450); await page.click('#sh-foot [data-act=approve]'); await page.waitForTimeout(700); ok(/Next: re\.toggle/.test(await page.textContent('#sheet [data-act=next]')) && /more to approve in this row/.test(await page.textContent('#sheet .aft')), 'One row: Next stays inside it'); await page.click('#sheet [data-act=stop]'); await page.waitForTimeout(400);
  await page.evaluate(() => window.scrollTo(0, 0)); await page.click(sel('story')); await page.waitForTimeout(300); await page.reload(); await page.waitForSelector('.rows-on'); ok(/Only One Last Thing/.test(await page.textContent('.rows-on')), 'One row: remembered after the app opens again'); await page.waitForTimeout(1200); ok((await page.evaluate(() => document.documentElement.scrollWidth)) <= 390, 'Rows: nothing wider than the phone');
  await page.click('.rows-on .btn'); await page.waitForTimeout(300); ok(!(await page.$('.rows-on')) && await page.getAttribute(sel('all'), 'aria-pressed') === 'true', 'Show all: back to every row');
  await page.click('.tab[data-s=calendar]'); await page.waitForTimeout(500); await shot('r7-calendar', true); }
// Calendar, Library, Growth, Archive
await page.click('.tab[data-s=calendar]'); await page.waitForTimeout(300);
ok((await page.$$('.cal-day')).length === 7, 'Calendar: 7 days'); await shot('6-calendar'); await shot('6-calendar-full', true);
await page.click('.tab[data-s=library]'); await page.waitForTimeout(400);
ok((await page.$$('.wall button')).length >= 40, 'Library: wall of posts'); { const w = await page.evaluate(() => [document.documentElement.scrollWidth, [].concat([...document.querySelectorAll('body *')].filter((e) => e.scrollWidth > 392 || (e.offsetLeft + e.offsetWidth) > 392).slice(0, 8).map((e) => e.tagName + '.' + e.className + ':' + (e.offsetLeft + e.offsetWidth) + '/' + e.scrollWidth).concat([...document.querySelectorAll('body *')].filter((e) => e.getBoundingClientRect().right > 391 && !e.closest('.tabs') && !(e.parentNode.closest && e.parentNode.closest('.chips, .strip, .cal-row'))).slice(0, 5).map((e) => e.className + ':' + Math.round(e.getBoundingClientRect().right))))]); ok(w[0] <= 390, 'Library: no sideways overflow (scrollWidth ' + w[0] + ' ' + w[1].join(',') + ')'); } await shot('7-library');
// the Library as a profile (client 25 Dec 2026, version A)
ok((await page.$$('.fol [data-fol]')).length === 5 && await page.getAttribute('[data-on=both]', 'aria-pressed') === 'true', 'Library: opens on All with every channel and both platforms'); { const n = await page.$$eval('.wall button', (b) => b.map((x) => x.dataset.post).filter(Boolean)); ok(new Set(n).size === n.length, 'Library: Both has one tile per reel'); }
{ const both = await page.$eval('.wall button[data-post=showreel-86-jumptop] .st', (e) => [...e.children].map((x) => x.getAttribute('aria-label')).join()); ok(/Instagram views,.*YouTube views/.test(both), 'Library: a tile names the views of each platform (' + both + ')'); }
await page.click('[data-fol=web]'); await page.waitForTimeout(500); ok(/followers/.test(await page.textContent('.pro')) && /Open on Instagram/.test(await page.textContent('.pro')) && !(await page.$('[data-on=both]')), 'Library: a channel opens as its profile'); await shot('7h-profile'); await page.click('[data-on=yt]'); await page.waitForTimeout(300); ok(/Open on YouTube/.test(await page.textContent('.pro')), 'Library: its YouTube page too'); await shot('7i-profile-yt');
await page.click('[data-lib=all]'); await page.waitForTimeout(300); await page.click('[data-on=ig]'); await page.waitForTimeout(300);
// Library by platform and sorted (client 25 Dec 2026)
{ const tiles = () => page.$$eval('.wall button', (b) => b.map((x) => x.textContent.trim().split(/\s{2,}/).pop())), names = () => page.$$eval('.wall button', (b) => b.map((x) => x.dataset.post)), pick = async (v) => { await page.click('#lib-sort'); await page.waitForTimeout(400); for (const q of [].concat(v)) { await page.click(`.srt-o [data-v="${q}"]`); await page.waitForTimeout(150); } await page.click('[data-act=show]'); await page.waitForTimeout(400); };
  const n = (await names()).length; await pick('likes'); ok((await names()).length === n && /Sort: Likes/.test(await page.textContent('#lib-sort')), 'Library: sorting keeps every post and says what it sorts by'); ok(/\d ?likes?/.test(await page.textContent('.wall button .badge')), 'Library: every number has its unit'); await shot('7c-by-likes');
  await page.click('#lib-sort'); await page.waitForTimeout(400); ok(await page.$('.srt-o [data-v=left]') && await page.$('.srt-o [data-v=true]'), 'Library: Instagram offers the first 3 seconds, and a rate for likes'); await shot('7d-sort-sheet'); await page.click('[data-act=show]'); await page.waitForTimeout(400);
  await pick(['new', '7']); ok((await names()).length < n && /7 days/.test(await page.textContent('#lib-sort')), 'Library: the last 7 days only'); await shot('7g-week'); await pick(['0', 'likes']);
  await page.click('[data-on=yt]'); await page.waitForTimeout(400); ok((await names()).join() === 'showreel-87-autofill,showreel-86-jumptop,' && /no number/.test((await tiles())[2]) && /Shorts since 23 December/.test(await page.textContent('#main')), 'Library: YouTube shows only its Shorts; one without numbers goes last and says so'); await shot('7e-youtube');
  await pick('true'); ok((await names())[0] === 'showreel-86-jumptop' && /too few/.test((await tiles())[1]), 'Library: a rate needs at least 100 views'); await page.click('.wall button'); await page.waitForTimeout(450);
  ok(JSON.stringify(await page.$$eval('#sheet .pn-h b', (l) => l.map((b) => b.textContent))) === '["YouTube","Instagram"]' && await page.$$eval('#sheet .pn-h', (l) => l.every((a) => a.href)) && !/saves/.test(await page.textContent('#sheet .pn:first-of-type .facts')) && /saves/.test(await page.textContent('#sheet')), 'Library: a Short opens with its own numbers first, then the Instagram post, each with its link'); await shot('7f-youtube-post'); await page.click('#sh-x'); await page.waitForTimeout(400);
  await page.click('[data-on=ig]'); await page.waitForTimeout(300); await pick('new'); }
await page.click('.wall button'); await page.waitForTimeout(450); ok(/views/.test(await page.textContent('#sheet')), 'Library: post detail with numbers'); await shot('7b-post-detail'); await page.click('#sh-x'); await page.waitForTimeout(350);
await page.click('.tab[data-s=growth]'); await page.waitForTimeout(300);
ok((await page.$$('.gcard')).length === JSON.parse(readFileSync(join(ROOT, 'studio/studio.json'), 'utf8')).channels.length, 'Growth: one card per channel'); await shot('8-growth'); await shot('8-growth-full', true);
// Channel details (24 Dec 2026): from Growth and from Today; copy, where it goes, what it is for; Done moves an item to "in place" and Not done yet brings it back
{ const PFJ = JSON.parse(readFileSync(join(ROOT, 'studio/profiles.json'), 'utf8')), groups = [...PFJ.channels, { key: 'other', platforms: PFJ.other }], its = (c) => c.platforms.flatMap((x) => x.items.map((i) => ({ ...i, id: `${c.key}-${x.key}-${i.id}` }))), todo = (c) => its(c).filter((i) => i.state !== 'ok'), all = groups.flatMap(todo).length;
  const ids = groups.flatMap((c) => its(c).map((i) => i.id)); ok(new Set(ids).size === ids.length && ids.every((i) => /^[a-z0-9-]{1,40}$/.test(i)), 'profiles.json: ids are unique and short');
  ok(groups.flatMap(its).every((i) => i.label && i.where && i.use && /^(ok|check|todo)$/.test(i.state) && (i.state === 'ok' || i.note) && (!i.file || existsSync(join(ROOT, i.file)))), 'profiles.json: every item has a label, where, use and state, and its picture exists');
  const cj = JSON.parse(readFileSync(join(ROOT, 'channels/channels.json'), 'utf8')); for (const c of PFJ.channels) { const v = Object.fromEntries(c.platforms[0].items.map((i) => [i.id, i.text])), o = cj[c.key]; ok(!o || (o.name === v.name && o.bio === v.bio && o.username === v.handle), 'channels.json says the same as profiles.json: ' + c.key); }
  await page.click('.pf-row'); await page.waitForTimeout(300); const c = groups.find((x) => todo(x).length); await shot('11-details'); await shot('11-details-full', true);
  if (c) { const n = todo(c), first = n.find((i) => i.text) || n[0], card = `.pf-it[data-id=${first.id}]`, line = `.pf-ln[data-id=${first.id}]`; ok((await page.$$('.pf-it')).length === n.length, 'Details: one card per thing to check'); if (first.text) { await page.click(card + ' .btn:has-text("Copy")'); ok((await page.evaluate(() => window.__copied)) === first.text, 'Details: Copy gives the exact text'); }
    await page.click(card + ' .btn:has-text("Done")'); await page.waitForTimeout(400); ok(!(await page.$(card)) && !!(await page.$(line)), 'Details: Done moves it to in place');
    await page.click(line + ' summary'); await page.waitForTimeout(150); await shot('11-details-line'); await page.click(line + ' .btn:has-text("Not done yet")'); await page.waitForTimeout(400); ok(!!(await page.$(card)), 'Details: Not done yet brings it back'); }
  for (let k = 0; k < groups.length; k++) { await page.click(`.pf-chips .chip:nth-child(${k + 1})`); await page.waitForTimeout(150); ok((await page.$$('.pf-it, .pf-ln')).length === its(groups[k]).length && (await page.evaluate(() => document.documentElement.scrollWidth)) <= 390, 'Details: ' + groups[k].key + ' shows every item and fits'); await shot('12-details-' + groups[k].key, true); }
  await page.click('.tab[data-s=today]'); await page.waitForTimeout(200); ok(!all || /Channel details: \d+ thing/.test(await page.textContent('.setup')), 'Today: To set up points to the channel details'); }
await page.click('.tab[data-s=growth]'); await page.waitForTimeout(200); await shot('8-growth-details'); await page.click('.arch-row'); await page.waitForTimeout(200); ok((await page.$$('.archive-list a')).length >= 3, 'Archive: links to the classic app'); await shot('9-archive');
for (const t of ['today', 'lab', 'calendar', 'library', 'growth']) { await page.click(`.tab[data-s=${t}]`); await page.waitForTimeout(120); const sw = await page.evaluate(() => document.documentElement.scrollWidth); ok(sw <= 390, t + ': no sideways overflow mid-transition (' + sw + ')'); }
await page.goto('http://studio.test/studio/#reel=showreel-91-btnwiggle'); await page.waitForTimeout(1500); ok((await page.textContent('#sheet')).includes(JSON.parse(readFileSync(new URL('../../templates/showreels/captions.json', import.meta.url), 'utf8'))['showreel-91-btnwiggle'].caption.split('?')[0]) && await page.$('#sheet.on'), 'Notification link #reel=<name> opens that reel, to review while it waits');
// Add reference (24 Dec 2026): one button on every tab; a link, a screenshot and a big clip all reach /api/refs; a failure keeps what was typed
await page.goto('about:blank'); await page.goto('http://studio.test/studio/'); await page.waitForTimeout(900);
for (const t of ['lab', 'calendar', 'library', 'growth', 'today']) { await page.click(`.tab[data-s=${t}]`); await page.waitForTimeout(150); ok((await page.isVisible('#ref-add')) === (t === 'lab'), 'Add reference button only in the Lab: ' + t); } await page.click('.tab[data-s=lab]');
await page.waitForTimeout(500); await shot('10-today-ref-button'); await page.click('#ref-add'); await page.waitForTimeout(500); await shot('10-reference');
{ const t = await page.textContent('#sh-body'); ok(/Being studied/.test(t) && /Studied/.test(t) && /The object stays in place/.test(t), 'References: state and what was taken'); }
await page.click('.ref .btn.go'); ok(/Paste a link or choose a file/.test(await page.textContent('.ref-msg')), 'Reference: empty send says what is missing');
await page.fill('.ref input[type=url]', 'instagram.com/reel/xyz'); await page.click('.ref .chip:has-text("Turns Out")'); await page.fill('.ref textarea', 'Slow push in');
FAIL_REF = true; await page.click('.ref .btn.go'); await page.waitForTimeout(300); ok(/Not sent/.test(await page.textContent('.ref-msg')) && (await page.inputValue('.ref input[type=url]')) === 'instagram.com/reel/xyz', 'Reference: a failure says so and keeps the link'); FAIL_REF = false;
await page.click('#sh-x'); await page.waitForTimeout(400); await page.click('#ref-add'); await page.waitForTimeout(400); ok((await page.inputValue('.ref textarea')) === 'Slow push in', 'Reference: closing the sheet keeps the draft');
await page.click('.ref .btn.go'); await page.waitForTimeout(500); ok(calls.some((c) => c === 'POST /api/refs {"url":"https://instagram.com/reel/xyz","note":"Slow push in","channel":"c3"}'), 'Reference: link, note and channel sent'); ok(/Sent as Ref 78/.test(await page.textContent('.ref-msg')) && /Ref 78/.test(await page.textContent('.ref-list')) && /Ref 49/.test(await page.textContent('.ref-list')), 'Reference: its number after sending and in the list'); ok(/The studio has been alerted/.test(await page.textContent('.ref-msg')) && /Waiting to be studied/.test(await page.textContent('.ref-list')), 'Reference: sent, listed as waiting'); await shot('10-reference-sent');
await page.setInputFiles('.ref input[type=file]', { name: 'shot.png', mimeType: 'image/png', buffer: Buffer.alloc(2000, 1) }); WOKE = false; await page.click('.ref .btn.go'); await page.waitForTimeout(500); ok(calls.some((c) => /^POST \/api\/refs\/upload\?channel=c3&note=&name=shot\.png/.test(c)), 'Reference: screenshot uploaded'); ok(/6 AM check/.test(await page.textContent('.ref-msg')), 'Reference: a failed alert is said plainly'); WOKE = true;
{ const big = join((await import('node:os')).tmpdir(), 'ref-big.mp4'), fs = await import('node:fs'); fs.writeFileSync(big, ''); fs.truncateSync(big, 130 * 1048576); await page.setInputFiles('.ref input[type=file]', big); await page.click('.ref .btn.go'); await page.waitForFunction(() => /alerted|Not sent/.test(document.querySelector('.ref-msg').textContent), null, { timeout: 30000 }).catch(() => {});
  ok(calls.filter((c) => /\/api\/refs\/77\/part\?n=[123]/.test(c)).length === 3 && calls.some((c) => /\/77\/complete/.test(c)), 'Reference: a 130 MB clip goes up in 3 parts'); fs.unlinkSync(big); }
await page.click('.ref-lk:has-text("Remove")'); await page.click('.ref-lk:has-text("Tap again")'); await page.waitForTimeout(400); ok(!/Waiting to be studied/.test(await page.textContent('.ref-list')), 'Reference: remove takes two taps'); await page.click('#sh-x'); await page.waitForTimeout(400);
// The store can't be read: nothing asks for an OK, nothing offers Post; a phone that has seen the state before keeps showing it
// the red card (25 Dec 2026): first of all, also while the database does not answer; no button on it; gone when the list is empty
{ crit = [{ kind: 'limit', id: 'limit-rows-read', level: 70, title: 'The app\u2019s daily reading limit: 72% used', text: '3.60 of 5 million. It starts again at 5:30 AM.', then: 'If it runs out, the app can\u2019t load and approved uploads wait.', act: '', at: new Date(NOW).toISOString() }]; FAIL_READ = true;
  const again = async () => { await page.goto('http://studio.test/studio/'); await page.waitForTimeout(900); }; await again();
  ok(await page.$eval('.need-row', (r) => r.firstChild.getAttribute('data-key') === 'crit') && !!(await page.$('.need-err')), 'Critical: the red card shows first even when nothing else can be read');
  FAIL_READ = false; await again(); ok(await page.$eval('.need-row', (r) => r.firstChild.getAttribute('data-key') === 'crit'), 'Critical: before everything else in the row'); await shot('critical-row');
  await page.click('.crit-c'); await page.waitForTimeout(400); const tx = await page.textContent('#sheet'); ok(/uploads wait/.test(tx) && /don\u2019t need to do anything/.test(tx) && !(await page.$('#sheet [data-act]')), 'Critical: says what happens and whether he has to do anything, and cannot be ticked away'); await shot('critical-sheet');
  crit = []; await again(); ok(!(await page.$('.crit-c')), 'Critical: gone by itself when the list is empty'); }
FAIL_READ = true;
const readLanes = () => page.evaluate(() => [...document.querySelectorAll('.lane')].map((e) => e.textContent).join(' | '));
await page.goto('http://studio.test/studio/'); await page.waitForTimeout(1500); { const t = await readLanes(); ok(/Approved/.test(t) && /Couldn.t check what needs you/.test(await page.textContent('main')), 'Store down, seen before: the last known approvals stay, with the red line'); } ok(!(await page.$('.need')) && /^(Last|Not) checked/.test(await page.textContent('#upd')), 'Store down: no old cards, and no "Updated"'); await shot('needs-down');
await page.evaluate(() => { localStorage.removeItem('seen-review'); localStorage.removeItem('seen-auto'); }); await page.goto('about:blank'); await page.goto('http://studio.test/studio/'); await page.waitForTimeout(1500);
{ const t = await readLanes(); ok(/Can.t check right now/.test(t) && !/Needs your OK|You post at/.test(t) && !(await page.$('.lane-go')), 'Store down, never seen: "Can\'t check right now", no OK asked, no Post button'); }
FAIL_READ = false;
// the morning usage question can be skipped for the day (client 25 Dec 2026)
await page.click('.tab[data-s=today]'); await page.evaluate(() => { const D = Date, back = 12 * 36e5; window.Date = class extends D { constructor(...x){ super(...(x.length ? x : [D.now() - back])); } static now(){ return D.now() - back; } }; window.__studio.draw(); }); await page.waitForTimeout(400);
ok(await page.isVisible('.usage'), 'Usage: asked in the morning'); await shot('usage'); await page.click('.usage-x'); await page.evaluate(() => window.__studio.draw()); await page.waitForTimeout(300); ok(!(await page.$('.usage')), 'Usage: the cross closes it for the day');
ok(!errors.length, 'page errors: ' + errors.join(' | '));
await b.close();
console.log(fails.length ? 'STUDIO APP: FAIL\n- ' + fails.join('\n- ') : 'STUDIO APP: PASS');
process.exit(fails.length ? 1 : 0);
