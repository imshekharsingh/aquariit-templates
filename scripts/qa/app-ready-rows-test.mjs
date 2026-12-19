// Ready-row test (client 19 Dec 2026: "Where is the save video option? I need to spoon feed every thing"): every row that is ready to go out,
// on a 390 px phone, has what the client needs to post it, and its stage tells the truth. Fails if any ready row lacks one of them.
//   1. a main reel ready to post: reel page has the video, Save video, Save cover, Copy post text (with the words loaded) and I posted it;
//      its row on Today says "Posts 14:00", never "Posted"
//   2. a posted reel lined up as today's trial: video, Save video, Save cover, Copy post text WITH the trial's first line, I posted the trial
//   3. a trial whose reel is not in the reel list (the pack under the row): the video, Save video, Save cover, Copy post text
//   4. a failed trial day in the Trial section: Save the video, Copy the words, I posted it
// Run: node scripts/qa/app-ready-rows-test.mjs   (READY_SHOT=dir also saves the 390 px screenshots)
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8');
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
let chromium; try { ({ chromium } = (await import('node:module')).createRequire(import.meta.url)('playwright')); } catch { console.log('READY ROWS TEST: skipped (no playwright)'); process.exit(0); }

const NOW = Date.now(), IST = 5.5 * 3600e3, d = (n) => new Date(NOW + IST + n * 864e5).toISOString().slice(0, 10), today = d(0);
const MAIN = 'showreel-81-pullrefresh', TRIAL = 'showreel-79-aspect', LATER = 'showreel-52-threefixes';
const stages = (o) => ({ planned: { s: 'done' }, built: { s: 'done' }, render: { s: 'done' }, checks: { s: 'done' }, critic: { s: 'done', t: 'READY' }, ready: { s: 'done' }, posted: { s: 'wait', t: 'Not yet' }, ...o });
const reels = [{ name: MAIN, ch: 'web', day: d(1), slot: '14:00', title: 'Pull to refresh', stage: null, stages: stages(), state: { k: 'ready', t: 'Ready to post' } }];
const journey = { now: new Date(NOW).toISOString(), today, github: 'ok', reels };
const caps = { [MAIN]: { channel: 'web', postOn: d(1), postAt: '14:00', hidden: false, caption: 'Your feed jumps when you pull?\nOne CSS line stops it.' },
  [TRIAL]: { channel: 'web', postOn: d(-9), postAt: '14:00', caption: 'Old first line\nWhy aspect-ratio keeps boxes calm.' },
  [LATER]: { channel: 'web', postOn: d(-20), caption: 'Older first line\nThree fixes in one.' } };
const sr = (n) => ({ name: n, video: `/reels/${n}.mp4?v=1`, cover: `/reels/${n}-cover.jpg?v=1`, play: `/reels/${n}.mp4?v=1`, info: `/reels/${n}.json`, uploaded: new Date(NOW - 36e5).toISOString() });
const showreels = [sr(MAIN), sr(TRIAL)];
const trial = { today, channel: 'web', clock: '19:00', queue: [{ day: d(1), reel: LATER, first_line: 'Fresh words for tomorrow' }],
  rows: [{ day: today, reel: TRIAL, state: 'failed', first_line: 'Fresh words for strangers', error: 'Instagram refused the upload.' }] };
const mp4 = readFileSync(new URL('../../review/c3/looks/showreel-c3-lift-buttons/sample-A.mp4', import.meta.url));
const jpg = readFileSync(new URL('../../review/c3/looks/showreel-c3-lift-buttons/board-A.jpg', import.meta.url));

const browser = await chromium.launch(), ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, serviceWorkers: 'block' }), page = await ctx.newPage(), errors = [], posts = [];
page.on('pageerror', (e) => errors.push(e.message));
const json = (route, o, s = 200) => route.fulfill({ status: s, contentType: 'application/json', body: JSON.stringify(o) });
await page.route('**/*', async (route) => {
  const u = new URL(route.request().url()), p = u.pathname, m = route.request().method();
  if (p === '/' || p === '/index.html') return route.fulfill({ status: 200, contentType: 'text/html', body: html });
  if (p === '/showreels/captions.json') return json(route, caps);
  if (p === '/api/showreels') return json(route, { showreels });
  if (p === '/api/journey') return json(route, journey);
  if (p === '/api/uploaded') return json(route, { ids: { [TRIAL]: new Date(NOW - 9 * 864e5).toISOString() } });
  if (p === '/api/trial') return json(route, trial);
  if (m === 'POST') { posts.push(p); return json(route, { ok: true }); }
  const rm = /^\/reels\/(showreel-[a-z0-9-]+)(\.json|\.mp4|-cover\.jpg)$/.exec(p);
  if (rm) return rm[2] === '.json' ? json(route, caps[rm[1]] || {}) : route.fulfill({ status: 200, contentType: rm[2] === '.mp4' ? 'video/mp4' : 'image/jpeg', body: rm[2] === '.mp4' ? mp4 : jpg });
  if (p.startsWith('/api/')) return json(route, p === '/api/stage' ? { rows: [] } : {});
  return route.fulfill({ status: 404, body: '' });
});
await page.goto('https://app.test/'); await page.waitForTimeout(2500);
const shot = async (n) => { if (process.env.READY_SHOT) await page.screenshot({ path: `${process.env.READY_SHOT}/${n}.png`, fullPage: false }); };
const btns = (sel) => page.evaluate((s) => [...document.querySelectorAll(s)].filter((b) => b.offsetParent !== null).map((b) => ({ t: b.textContent.trim(), off: !!b.disabled })), sel);
const has = (list, t) => list.some((b) => b.t === t && !b.off);

// 1. the main reel, ready to post
const row = await page.textContent(`#wf-blocks .rc[data-reel="${MAIN}"]`).catch(() => '');
ok('Today: the ready reel card says "Ready \u00b7 posts <day> 14:00", never "Posted"', /Ready/.test(row) && /14:00/.test(row) && !/Posted/.test(row));
await page.evaluate((n) => { location.hash = '#reel=' + n; }, MAIN); await page.waitForTimeout(2000); await shot('1-main');
let b = await btns('#reel-page .btn');
ok('main reel page: ONE clean player, the video shown once (client 19 Dec: "2 instances of same video")', await page.locator('#reel-page video').count() === 1);
ok('main reel page: Save video, Save cover, Copy post text (words loaded) and I posted it, all enabled', has(b, 'Save video') && has(b, 'Save cover') && has(b, 'Copy post text') && has(b, 'I posted it'));

// 2. the posted reel lined up as today's trial
await page.evaluate((n) => { location.hash = '#reel=' + n; }, TRIAL); await page.waitForTimeout(2000); await page.evaluate(() => { const x = document.querySelector('#reel-page .pdet'); if (x) x.scrollIntoView(); }); await shot('2-trial-page');
b = await btns('#reel-page .btn'); if (process.env.READY_DEBUG) console.log(JSON.stringify(b), await page.evaluate(() => typeof TRIALJ));
ok('trial reel page: ONE player, and the card with its buttons shown once', await page.locator('#reel-page video').count() === 1 && await page.locator('#reel-page .pdet').count() === 1);
ok('trial reel page: Save video, Save cover, Copy post text and I posted the trial, all enabled', has(b, 'Save video') && has(b, 'Save cover') && has(b, 'Copy post text') && has(b, 'I posted the trial'));
ok('trial reel page: the post text starts with the trial\u2019s fresh first line', /^Fresh words for strangers/.test((await page.textContent('#reel-page .pdet .cap').catch(() => '')).trim()));
await page.locator('#reel-page .btn', { hasText: 'I posted the trial' }).click(); await page.waitForTimeout(600);
ok('I posted the trial records the hand post', posts.includes('/api/trial/hand'));

// 3. tomorrow's trial whose reel is not in the list: the pack under the row
await page.goto('https://app.test/'); await page.waitForTimeout(2500);
await page.evaluate(() => document.querySelectorAll('#wf-blocks details.tch').forEach((d) => { d.open = true; }));
const later = page.locator('#wf-blocks .rc-trial > .rcb').filter({ hasText: 'Older first line' });
if (await later.count()) { await later.first().scrollIntoViewIfNeeded(); if (!(await later.first().evaluate((s) => s.parentElement.open))) await later.first().click(); await page.waitForTimeout(800); }
b = await btns('.tpack .btn'); await shot('3-trial-pack');
ok('trial pack (reel not in the list): the video is there', await page.locator('.tpack video').count() >= 1);
ok('trial pack: Save video, Save cover and Copy post text', has(b, 'Save video') && has(b, 'Save cover') && has(b, 'Copy post text'));

// 4. the failed trial day in the Trial section
b = await btns('#trial .btn');
ok('failed trial day: Save the video, Copy the words and I posted it', has(b, 'Save the video') && has(b, 'Copy the words') && has(b, 'I posted it'));

ok('no horizontal scroll at 390 px', await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
ok('no page errors', errors.length === 0); if (errors.length) console.log('  errors:', errors.slice(0, 5).join(' | '));
await browser.close();
console.log(bad ? `READY ROWS TEST: ${bad} FAILED` : 'READY ROWS TEST: all passed'); process.exit(bad ? 1 : 0);
