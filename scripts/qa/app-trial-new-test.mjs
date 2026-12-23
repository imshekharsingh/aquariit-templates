// A NEW reel made for a trial day (kind "experiment", client 20 Dec 2026: "use web trial reels to upload as new experiments"): the app shows it as ONE
// card in the Web block, its own reel card tagged "Trial" (draft, Good, Post it like every reel), never a second trial row for the same reel; the reel
// page carries the trial's first line and "I posted the trial". At 390 px. Run: node scripts/qa/app-trial-new-test.mjs (in npm run check).
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
let chromium; try { ({ chromium } = require('playwright')); } catch { console.log('TRIAL NEW TEST: skipped (no playwright)'); process.exit(0); }
let bad = 0; const ok = (n, c) => { console.log((c ? 'PASS ' : 'FAIL ') + n); if (!c) bad++; };
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8');
const NOW = Date.now(), IST = 5.5 * 3600e3, d = (n) => new Date(NOW + IST + n * 864e5).toISOString().slice(0, 10), today = d(0);
const EXP = 'showreel-83-email', MAIN = 'showreel-82-signpad', WIN = 'showreel-35-list';   // WIN: a winner repost on the same day (client 22 Dec 2026)
const stages = (o) => ({ planned: { s: 'done' }, built: { s: 'done' }, render: { s: 'done' }, checks: { s: 'done' }, critic: { s: 'done', t: 'READY' }, ready: { s: 'done' }, posted: { s: 'wait', t: 'Not yet' }, ...o });
const reels = [{ name: MAIN, ch: 'web', day: today, slot: '14:00', title: 'Signature pad', stages: stages(), state: { k: 'ready', t: 'Ready to post' } },
  { name: EXP, ch: 'web', day: today, slot: '19:00', title: 'Email box', stages: stages(), state: { k: 'ready', t: 'Ready to post' } }];
const journey = { now: new Date(NOW).toISOString(), today, github: 'ok', reels };
const caps = { [MAIN]: { channel: 'web', postOn: today, postAt: '14:00', hidden: false, caption: 'Signature pad scrolls the page?\nOne line fixes it.' },
  [EXP]: { channel: 'web', postOn: today, postAt: '19:00', hidden: false, caption: 'Your phone capitalises your email?\nOne attribute fixes it.' },
  [WIN]: { channel: 'web', postOn: '2026-11-13', hidden: false, caption: 'Why does your list jump when you delete a row?\nCollapse it first.' } };
const sr = (n) => ({ name: n, video: `/reels/${n}.mp4?v=1`, cover: `/reels/${n}-cover.jpg?v=1`, play: `/reels/${n}.mp4?v=1`, info: `/reels/${n}.json`, uploaded: new Date(NOW - 36e5).toISOString() });
const trial = { today, channel: 'web', clock: '19:00', queue: [{ day: today, reel: EXP, kind: 'experiment', first_line: 'Fresh trial words', why: 'Experiment 1: length 12-14 s' }], rows: [],
  reposts: [{ day: today, at: '14:00', reel: WIN, kind: 'winner', first_line: 'Repost fresh words', why: 'Repost 1' }] };
const mp4 = readFileSync(new URL('../../review/c3/looks/showreel-c3-lift-buttons/sample-A.mp4', import.meta.url));
const jpg = readFileSync(new URL('../../review/c3/looks/showreel-c3-lift-buttons/board-A.jpg', import.meta.url));
const posts = [];
const browser = await chromium.launch(), ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, serviceWorkers: 'block' }), page = await ctx.newPage(), errors = [];
page.on('pageerror', (e) => errors.push(e.message));
const json = (route, o, s = 200) => route.fulfill({ status: s, contentType: 'application/json', body: JSON.stringify(o) });
await page.route('**/*', async (route) => {
  const u = new URL(route.request().url()), p = u.pathname, m = route.request().method();
  if (p === '/' || p === '/index.html') return route.fulfill({ status: 200, contentType: 'text/html', body: html });
  if (p === '/showreels/captions.json') return json(route, caps);
  if (p === '/api/showreels') return json(route, { showreels: [sr(MAIN), sr(EXP), sr(WIN)] });
  if (p === '/api/journey') return json(route, journey);
  if (p === '/api/trial') return json(route, trial);
  if (m === 'POST') { posts.push({ p, body: route.request().postData() || '' }); return json(route, { ok: true }); }
  const rm = /^\/reels\/(showreel-[a-z0-9-]+)(\.json|\.mp4|-cover\.jpg)$/.exec(p);
  if (rm) return rm[2] === '.json' ? json(route, caps[rm[1]] || {}) : route.fulfill({ status: 200, contentType: rm[2] === '.mp4' ? 'video/mp4' : 'image/jpeg', body: rm[2] === '.mp4' ? mp4 : jpg });
  if (p.startsWith('/api/')) return json(route, p === '/api/stage' ? { rows: [] } : {});
  return route.fulfill({ status: 404, body: '' });
});
await page.goto('https://app.test/'); await page.waitForTimeout(2500);
await page.evaluate(() => document.querySelectorAll('#wf-blocks details.tch').forEach((x) => { x.open = true; }));
const cards = await page.evaluate((n) => [...document.querySelectorAll(`#wf-blocks .rc[data-reel="${n}"]`)].map((c) => ({ trial: c.classList.contains('rc-trial'), top: (c.querySelector('.rct') || {}).textContent || '', tag: (c.querySelector('.chtag') || {}).textContent || '', st: (c.querySelector('.rch') || {}).textContent || '' })), EXP);
if (process.env.TRIAL_SHOT) await page.screenshot({ path: process.env.TRIAL_SHOT + '/1-today.png' });
ok('the experiment reel shows as ONE card in the Web block', cards.length === 1);
ok('that card is the reel\u2019s own card, tagged "Web trial" (channel pill, 21 Dec 2026)', cards.length === 1 && !cards[0].trial && cards[0].tag === 'Web trial');
ok('the card says today 19:00 and Ready to post', cards.length === 1 && /19:00/.test(cards[0].st) && /Ready/.test(cards[0].st));
ok('the day\u2019s main reel keeps its own card, no Trial tag', await page.evaluate((n) => { const c = document.querySelector(`#wf-blocks .rc[data-reel="${n}"] .rct`); return !!c && !/^Trial/.test(c.textContent); }, MAIN));
await page.evaluate((n) => { location.hash = '#reel=' + n; }, EXP); await page.waitForTimeout(2000);
const b = await page.evaluate(() => [...document.querySelectorAll('#reel-page .btn')].filter((x) => x.offsetParent !== null).map((x) => x.textContent.trim()));
if (process.env.TRIAL_SHOT) await page.screenshot({ path: process.env.TRIAL_SHOT + '/2-page.png' });
ok('reel page: Save video, Copy post text and I posted the trial', ['Save video', 'Copy post text', 'I posted the trial'].every((t) => b.includes(t)));
await page.waitForTimeout(1500); const capT = await page.evaluate(() => { const x = [...document.querySelectorAll('#reel-page .cap, #reel-page pre')].map((e) => e.textContent.trim()).filter(Boolean); return x.join(' || '); }); if (process.env.TRIAL_SHOT) console.log('  cap:', JSON.stringify(capT.slice(0, 80)));
ok('reel page: the post text starts with the trial\u2019s first line', /(^| \|\| )Fresh trial words/.test(capT));
// ---- 22 Dec 2026 (client: two winner reposts a week beside the daily trial): a repost is its OWN row on the same day, at its own time, marked Repost
await page.evaluate(() => { location.hash = '#today'; }); await page.waitForTimeout(1200);
const rp = await page.evaluate((n) => [...document.querySelectorAll(`.rc[data-reel="${n}"]`)].filter((c) => c.offsetParent !== null || c.closest('details')).map((c) => ({ trial: c.classList.contains('rc-trial'), top: (c.querySelector('.rct') || {}).textContent || '', tag: (c.querySelector('.chtag') || {}).textContent || '', line: (c.querySelector('.rch') || {}).textContent || '', mark: (c.querySelector('.tmark') || {}).textContent || '' })), WIN);
if (process.env.TRIAL_SHOT) await page.screenshot({ path: process.env.TRIAL_SHOT + '/3-repost.png', fullPage: true });
ok('two trial rows on one day: the experiment card and the repost row both show', rp.length >= 1 && await page.evaluate((n) => !!document.querySelector(`.rc[data-reel="${n}"]`), EXP));
ok('the repost row is a trial row titled "Repost \u00b7 ..." with the "Web trial" pill', rp.length >= 1 && rp[0].trial && /^Repost \u00b7 /.test(rp[0].top) && rp[0].tag === 'Web trial');
ok('the repost row says its own time (14:00)', rp.length >= 1 && /14:00/.test(rp[0].line));
ok('the repost marker reads Repost \u00b7 Trial ON \u00b7 Auto-share OFF', rp.length >= 1 && /^Repost \u00b7 .*Trial ON \u00b7 Auto-share OFF/.test(rp[0].mark));
await page.evaluate((n) => { location.hash = '#reel=' + n; }, WIN); await page.waitForTimeout(2200);
const capR = await page.evaluate(() => [...document.querySelectorAll('#reel-page .cap, #reel-page pre')].map((e) => e.textContent.trim()).filter(Boolean).join(' || '));
ok('repost reel page: the post text starts with the repost\u2019s first line', /(^| \|\| )Repost fresh words/.test(capR));
await page.evaluate(() => { const x = [...document.querySelectorAll('#reel-page .btn')].filter((b) => b.offsetParent !== null && b.textContent.trim() === 'I posted the trial')[0]; if (x) x.click(); }); await page.waitForTimeout(800);
const hand = posts.filter((x) => x.p === '/api/trial/hand').map((x) => { try { return JSON.parse(x.body); } catch { return {}; } }).pop() || {};
ok('repost "I posted the trial" marks the repost row (day <day>-r), not the experiment', hand.day === today + '-r' && hand.reel === WIN);
ok('no horizontal scroll at 390 px', await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
ok('no page errors', errors.length === 0); if (errors.length) console.log('  errors:', errors.slice(0, 5).join(' | '));
await browser.close();
console.log(bad ? `TRIAL NEW TEST: ${bad} FAILED` : 'TRIAL NEW TEST: all passed'); process.exit(bad ? 1 : 0);
