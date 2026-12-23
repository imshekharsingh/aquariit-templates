// RELEASE CHECK (client 20 Dec 2026, standing: "if something is being made it shouldn't be available in app at all, it's quite confusing and leads to
// back and forth"). At 390 px, with the server offering drafts, a waiting look board and grades for a reel still being made (84-growbox drafts #1, #2):
//   1. the app never asks for drafts or look boards (/api/drafts, /api/looks)
//   2. Today: the reel being made is nowhere; no "Draft #", grade ("/50"), "Finishing", "Building", "Planned" or look text; the ready reel and the
//      held reel (with its reason) are there
//   3. a link or old notification to the reel being made (#reel=<name>) lands on Today, never on a draft page
//   4. a ready reel's page has no draft, look, clip or stills section, and no "Draft #" or grade text
//   5. a hidden reel with a finished video (rendered, not released) is not shown either
// Run: node scripts/qa/app-release-test.mjs   (RELEASE_SHOT=dir saves screenshots)
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8');
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
let chromium; try { ({ chromium } = (await import('node:module')).createRequire(import.meta.url)('playwright')); } catch { console.log('RELEASE TEST: skipped (no playwright)'); process.exit(0); }

const NOW = Date.now(), IST = 5.5 * 3600e3, d = (n) => new Date(NOW + IST + n * 864e5).toISOString().slice(0, 10), today = d(0);
const REMADE = 'showreel-c3-remade', WIP = 'showreel-84-growbox', READY = 'showreel-c3-lift-buttons', HELD = 'showreel-tech-held-one', HIDDEN = 'showreel-85-rendered-hidden', UNHID = 'showreel-86-just-unhidden', NEXTHELD = 'showreel-c3-tomorrow-making';
const stages = (o) => ({ planned: { s: 'done' }, built: { s: 'done' }, render: { s: 'done' }, checks: { s: 'done' }, critic: { s: 'done', t: 'READY' }, ready: { s: 'done' }, posted: { s: 'wait', t: 'Not yet' }, ...o });
const early = { planned: { s: 'done' }, built: { s: 'done' }, render: { s: 'wait' }, checks: { s: 'wait' }, critic: { s: 'wait' }, ready: { s: 'wait' }, posted: { s: 'wait' } };
const reels = [
  { name: REMADE, ch: 'c3', day: today, slot: '20:00', title: 'Old cut being remade', stage: null, stages: stages(), state: { k: 'ready', t: 'Ready to post' } },
  { name: WIP, ch: 'web', day: d(1), slot: '20:00', title: 'The review box that grows', stage: 'draft', stages: early, state: null },
  { name: HIDDEN, ch: 'web', day: today, slot: '20:00', title: 'Rendered but not released', stage: 'render', stages: stages(), state: null },
  { name: READY, ch: 'c3', day: today, slot: '20:00', title: 'The lift button that lies', stage: null, stages: stages(), state: { k: 'ready', t: 'Ready to post' } },
  { name: HELD, ch: 'tech', day: today, slot: '20:00', title: 'A held tech reel', stage: null, stages: early, held: true, state: { k: 'held', t: 'Held', why: ['facts not confirmed yet'] } },
  { name: UNHID, ch: 'web', day: today, slot: '20:00', title: 'Just unhidden (journey not rebuilt yet)', stage: null, stages: stages({ ready: { s: 'wait', t: 'Held until its reviewer passes' } }), held: true, state: null },
  { name: 'showreel-89-today-making', ch: 'web', day: today, slot: '20:00', title: 'Today, still being made', stage: 'draft', stages: early, held: true, state: null },
  { name: NEXTHELD, ch: 'c3', day: d(1), slot: '20:00', title: 'Tomorrow, still being made', stage: 'render', stages: stages({ ready: { s: 'wait', t: 'Held until its reviewer passes' } }), held: true, state: null }];
const journey = { now: new Date(NOW).toISOString(), today, github: 'ok', reels };
const caps = { [REMADE]: { channel: 'c3', postOn: today, postAt: '20:00', hidden: true, heldNote: "New version coming, don't post yet", caption: 'Old cut\nx' }, [WIP]: { channel: 'web', postOn: d(1), postAt: '20:00', hidden: true }, [HIDDEN]: { channel: 'web', postOn: today, postAt: '20:00', hidden: true, caption: 'Hidden one\nNot yet.' },
  [READY]: { channel: 'c3', postOn: today, postAt: '20:00', hidden: false, caption: 'The lift button lies to you.\nPressing it again does nothing.' }, [HELD]: { channel: 'tech', postOn: today, postAt: '20:00', hidden: true }, ['showreel-89-today-making']: { channel: 'web', postOn: today, postAt: '20:00', hidden: true }, [NEXTHELD]: { channel: 'c3', postOn: d(1), postAt: '20:00', hidden: true, caption: 'Tomorrow\nx' }, [UNHID]: { channel: 'web', postOn: today, postAt: '20:00', hidden: false, caption: 'Just unhidden\nx' } };
const sr = (n) => ({ name: n, video: `/reels/${n}.mp4?v=1`, cover: `/reels/${n}-cover.jpg?v=1`, play: `/reels/${n}.mp4?v=1`, info: `/reels/${n}.json`, uploaded: new Date(NOW - 36e5).toISOString() });
const drafts = [{ reel: WIP, n: 2, at: new Date(NOW - 20 * 60e3).toISOString(), video: `/drafts/${WIP}-2.mp4`, grade: { score: '41/50', gut: 8, status: 'waiting' } }, { reel: WIP, n: 1, at: new Date(NOW - 3 * 36e5).toISOString(), grade: { score: '38/50' } }];
const looks = [{ reel: WIP, n: 1, ch: 'web', at: new Date(NOW - 5 * 36e5).toISOString(), options: [{ id: 'A' }, { id: 'B' }, { id: 'C' }], answer: null }];
const mp4 = readFileSync(new URL('../../review/c3/looks/showreel-c3-lift-buttons/sample-A.mp4', import.meta.url));
const jpg = readFileSync(new URL('../../review/c3/looks/showreel-c3-lift-buttons/board-A.jpg', import.meta.url));

const browser = await chromium.launch(), ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: process.env.RELEASE_SHOT ? 2 : 1, serviceWorkers: 'block' }), page = await ctx.newPage(), errors = [], asked = [], sentBodies = [];
page.on('pageerror', (e) => errors.push(e.message));
const json = (route, o, s = 200) => route.fulfill({ status: s, contentType: 'application/json', body: JSON.stringify(o) });
const handler = async (route) => {
  const u = new URL(route.request().url()), p = u.pathname, m = route.request().method();
  if (p === '/' || p === '/index.html') return route.fulfill({ status: 200, contentType: 'text/html', body: html });
  if (p === '/showreels/captions.json') return json(route, caps);
  if (p === '/api/showreels') return json(route, { showreels: [sr(READY), sr(HIDDEN), sr(REMADE), sr(UNHID), sr(NEXTHELD)] });
  if (p === '/api/journey') return json(route, journey);
  if (p === '/api/drafts') { asked.push(p); return json(route, { drafts }); }
  if (p === '/api/looks') { asked.push(p); return json(route, { boards: looks, looks }); }
  if (p === '/channels/channels.json') return json(route, { web: { username: '@webin20sec' }, tech: { username: '@techin20sec' }, c3: { username: '@itturns.out' } });
  if (p === '/api/perf') { const acc = u.searchParams.get('account'); const H = 36e5, med = (i, v, sv, sh, cap) => ({ ig_id: acc + i, username: acc, permalink: 'https://www.instagram.com/reel/x' + i + '/', posted_at: new Date(NOW - (i * 24 + 2) * H).toISOString(), caption: cap + '\nmore', views: v, saves: sv, shares: sh });
    if (acc === 'webin20sec') return json(route, { media: [{ ...med(0, 0, 0, 0, 'Posted two hours ago'), views: null }, med(1, 3000, 40, 12, 'Yesterday did well'), med(2, 900, 5, 1, 'Two days ago, weak'), med(3, 1500, 10, 3, 'Older'), med(4, 1400, 9, 2, 'Older 2')], updated: today });
    return json(route, { media: [], updated: null }); }
  if (p === '/api/trial') return json(route, { today, channel: 'web', clock: '20:00', queue: [], rows: [] });
  if (m === 'POST') { sentBodies.push(route.request().postData() || ''); return json(route, { ok: true }); }
  const rm = /^\/reels\/(showreel-[a-z0-9-]+)(\.json|\.mp4|-cover\.jpg)$/.exec(p);
  if (rm) return rm[2] === '.json' ? json(route, caps[rm[1]] || {}) : route.fulfill({ status: 200, contentType: rm[2] === '.mp4' ? 'video/mp4' : 'image/jpeg', body: rm[2] === '.mp4' ? mp4 : jpg });
  if (p.startsWith('/api/')) return json(route, p === '/api/stage' ? { rows: [] } : {});
  return route.fulfill({ status: 404, body: '' });
};
await page.route('**/*', handler);
await page.goto('https://app.test/'); await page.waitForTimeout(2500);
const shot = async (n) => { if (process.env.RELEASE_SHOT) await page.screenshot({ path: `${process.env.RELEASE_SHOT}/${n}.png` }); };
const WIPTXT = /Draft #|\d\d\/50|Finishing|Building|Pick a look|5 s clip|waiting for you|Setting the look|Checking the motion/;

ok('1. the app never asks for drafts or look boards', asked.length === 0);
const todayText = await page.evaluate(() => (document.getElementById('s-today') || document.body).innerText);
ok('2. the reel being made (84-growbox) is nowhere on Today', !/review box that grows/i.test(todayText) && await page.evaluate((n) => [...document.querySelectorAll(`[data-reel="${n}"]`)].every((e) => e.offsetParent === null), WIP));
ok(`2. no draft, grade or work-in-progress words on Today (${(WIPTXT.exec(todayText) || [''])[0]})`, !WIPTXT.test(todayText) && !/· Planned/.test(todayText));
ok('2. a rendered reel still hidden is not shown', await page.locator(`#wf-blocks [data-reel="${HIDDEN}"]`).count() === 0);
ok('2. the ready reel is listed with Post it', (await page.locator(`#tonight .rc[data-reel="${READY}"] .rca`).textContent().catch(() => '')) === 'Post it');
ok('2. the held reel shows one Held line with its reason', /Held: facts not confirmed yet/.test(await page.locator(`#tonight .rc[data-reel="${HELD}"]`).textContent().catch(() => '')));
ok('a reel unhidden a minute ago shows Ready with Post it, though the status store still says hidden (22 Dec 2026)', (await page.locator(`#tonight .rc[data-reel="${UNHID}"] .rca`).textContent().catch(() => '')) === 'Post it');
ok('a coming day\'s reel still being made (hidden) is not shown, and its fold does not call it ready (22 Dec 2026)', await page.evaluate((n) => !document.querySelector(`#wf-blocks [data-reel="${n}"]`) && !/reel ready/.test((document.querySelector('#wf-blocks .tch[data-ch="c3"] .tchs') || {}).textContent || ''), NEXTHELD));
ok('a reel for today still being made (hidden, no reason, no video) is not shown (23 Dec 2026)', await page.locator('#wf-blocks [data-reel="showreel-89-today-making"]').count() === 0);
const tp = await page.evaluate(() => { const b = document.getElementById('t-perf'); return { shown: !!b && !b.hidden, text: b ? b.innerText : '', rows: b ? b.querySelectorAll('.tprow').length : 0, links: b ? [...b.querySelectorAll('a.tprow')].filter((a) => /instagram\.com/.test(a.href)).length : 0 }; });
ok('How the last posts did: web\'s last 3 posts with views and saves + shares, each a link to the post; channels with no posts are left out (23 Dec 2026 revamp)', tp.shown && tp.rows === 3 && tp.links === 3 && !/Tech|Turns Out/.test(tp.text));
ok('a post under a day old says "numbers after 24 h", not zeros', /numbers after 24 h/.test(tp.text));
ok('a post well above the channel\'s usual says so, one well below says so', /above usual/.test(tp.text) && /below usual/.test(tp.text));
ok('the Today badge and top line count only released reels (2 ready)', (await page.textContent('#today-n')).trim() === '2' && /2 reels ready to post/.test(await page.textContent('#t-sub')));
ok('a reel being remade (hidden + heldNote) shows ONE line: the note as its title, "Old version taken down", no old title, no button (23 Dec 2026)', await page.evaluate((n) => { const c = document.querySelector(`#tonight .rc[data-reel="${n}"]`); return !!c && (c.querySelector('.rct') || {}).textContent === "New version coming, don't post yet" && /Old version taken down/.test(c.textContent) && !/Old cut being remade/.test(c.textContent) && !c.querySelector('.rca, .rco'); }, REMADE));
ok('the top line, the badge and the card count the same ready reels', await page.evaluate(() => { const m = /^(\d+) ready/.exec(document.querySelector('#tonight .tnl').textContent), n = +document.getElementById('today-n').textContent || 0, t = /(\d+) reels? ready to post/.exec(document.getElementById('t-sub').textContent); return !!m && +m[1] === n && !!t && +t[1] === n; }));
ok('no horizontal scroll at 390 px', await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
await page.evaluate(() => document.getElementById('wf-blocks').scrollIntoView()); await page.evaluate(() => window.scrollBy(0, -70)); await shot('1-today');

await page.evaluate((n) => { location.hash = '#reel=' + n; }, WIP); await page.waitForTimeout(1500);
ok('3. a link to the reel being made lands on Today, not a draft page', await page.evaluate(() => { const r = document.getElementById('s-reel'), t = document.getElementById('s-today'); return !!t && !t.hidden && (!r || r.hidden); }) && !(await page.evaluate(() => document.getElementById('reel-page').innerText)).includes('Draft'));

await page.evaluate((n) => { location.hash = '#reel=' + n; }, READY); await page.waitForTimeout(2000);
const pg = await page.evaluate(() => { const p = document.getElementById('reel-page'); return { text: p.innerText, wip: p.querySelectorAll('#r-look, #r-draft, #r-stills').length, vids: p.querySelectorAll('video').length, open: !document.getElementById('s-reel').hidden }; });
ok('4. the ready reel page opens with one player', pg.open && pg.vids === 1);
ok('4. no draft, look, clip or stills section on it', pg.wip === 0);
ok(`4. no draft or grade words on it (${(WIPTXT.exec(pg.text) || [''])[0]})`, !WIPTXT.test(pg.text));
await shot('2-ready-page');

// 5. the morning usage card (client 21 Dec 2026: "a morning routine in app where you ask me on the limit"): 05:00-11:00 IST until answered that day
const ISTAT = (hhmm) => new Date(`${today}T${hhmm}:00+05:30`);
const p2 = await ctx.newPage(); await p2.clock.install({ time: ISTAT('09:00') }); await p2.route('**/*', handler);
await p2.goto('https://app.test/'); await p2.waitForTimeout(2500);
ok('5. at 09:00 IST Today shows the morning card "Weekly usage this morning?"', await p2.evaluate(() => { const u = document.getElementById('usage'); return !!u && !u.hidden && /Weekly usage this morning\?/.test(u.textContent); }));
ok('5. Send stays off until a number 0-100 is typed', await p2.locator('#usage .btn').isDisabled());
await p2.fill('#usage input', '82'); if (process.env.RELEASE_SHOT) await p2.screenshot({ path: `${process.env.RELEASE_SHOT}/3-usage-card.png` });
await p2.click('#usage .btn'); await p2.waitForTimeout(1200);
ok('5. Send posts "USAGE 82% (<day>)" once, and the card goes away', sentBodies.filter((b) => /"text":"USAGE 82% \(/.test(b)).length === 1 && await p2.evaluate(() => document.getElementById('usage').hidden));
await p2.goto('about:blank'); await p2.goto('https://app.test/'); await p2.waitForTimeout(2000);
ok('5. answered today: the card stays away after a reload', await p2.evaluate(() => document.getElementById('usage').hidden));
await p2.close();
const p3 = await ctx.newPage(); await p3.clock.install({ time: ISTAT('11:30') }); await p3.route('**/*', handler);
await p3.addInitScript(() => { try { localStorage.removeItem('studio-usage'); } catch (e) {} }); await p3.goto('https://app.test/'); await p3.waitForTimeout(2000);
ok('5. after 11:00 IST there is no card', await p3.evaluate(() => document.getElementById('usage').hidden)); await p3.close();
ok('no page errors', errors.length === 0); if (errors.length) console.log('  errors:', errors.slice(0, 4).join(' | '));
await browser.close();
console.log(bad ? `RELEASE TEST: ${bad} FAILED` : 'RELEASE TEST: PASS'); process.exit(bad ? 1 : 0);
