// Posting-routine test (client 20 Dec 2026: "keep the app view more organised and start giving me Shorts copy as well"; design/posting-plan.md 2:
// at 8 PM the client opens Today and posts each ready reel in order: Web, Turns Out, Tech, then the web trial; the studio decides, nothing asks).
// At 390 px:
//   1. Today opens with ONE numbered list "Today · post in this order": web, Turns Out, Tech, trial; ready / finishing / held states; no Good,
//      pick or "waiting for you" prompt anywhere on Today; each of today's reels shows once; the channel folds below hold coming days, closed
//   2. a Turns Out reel page: Instagram block (post text, Save video, Save cover, Copy post text, I posted it) and a YouTube Shorts block under
//      it (Save video, a title under 100 characters ending #Shorts, a description, Copy title, Copy description), one player only
//   3. a web reel page has no Shorts block (web has no YouTube channel yet)
//   3b. trial marker (client 20 Dec: "make this switch a marker in app"): the trial row and its reel page say "Instagram: Trial ON · Auto-share OFF";
//       once the studio lists it in trial-plan share, both say "share to followers"
//   4. shortsText: long first lines are cut under 100 characters; hashtags at most 3 + #Shorts
// Run: node scripts/qa/app-shorts-test.mjs   (SHORTS_SHOT=dir saves the 390 px screenshots)
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8');
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
let chromium; try { ({ chromium } = (await import('node:module')).createRequire(import.meta.url)('playwright')); } catch { console.log('SHORTS TEST: skipped (no playwright)'); process.exit(0); }

const NOW = Date.now(), IST = 5.5 * 3600e3, d = (n) => new Date(NOW + IST + n * 864e5).toISOString().slice(0, 10), today = d(0);
const WEB = 'showreel-85-webtoday', C3 = 'showreel-c3-lift-buttons', TECH = 'showreel-tech-worth-it', HELD = 'showreel-c3-held-one', TRIAL = 'showreel-79-aspect', NEXT = 'showreel-86-webnext';
const stages = (o) => ({ planned: { s: 'done' }, built: { s: 'done' }, render: { s: 'done' }, checks: { s: 'done' }, critic: { s: 'done', t: 'READY' }, ready: { s: 'done' }, posted: { s: 'wait', t: 'Not yet' }, ...o });
const early = { planned: { s: 'done' }, built: { s: 'now' }, render: { s: 'wait' }, checks: { s: 'wait' }, critic: { s: 'wait' }, ready: { s: 'wait' }, posted: { s: 'wait' } };
const reels = [
  { name: TECH, ch: 'tech', day: today, slot: '20:00', title: 'Is a 240 Hz phone worth it?', stage: 'draft', stages: early, state: null },
  { name: C3, ch: 'c3', day: today, slot: '20:00', title: 'The lift button that lies', stage: null, stages: stages(), state: { k: 'ready', t: 'Ready to post' } },
  { name: WEB, ch: 'web', day: today, slot: '20:00', title: 'Your form forgets the email', stage: null, stages: stages(), state: { k: 'ready', t: 'Ready to post' } },
  { name: HELD, ch: 'c3', day: today, slot: '20:00', title: 'A held one', stage: null, stages: early, held: true, state: { k: 'held', t: 'Held', why: 'opening not clear yet' } },
  { name: NEXT, ch: 'web', day: d(1), slot: '20:00', title: 'Tomorrow web reel', stage: 'draft', stages: early, state: null }];
const journey = { now: new Date(NOW).toISOString(), today, github: 'ok', reels };
const longFirst = 'Why does the lift button you press five times never make the lift come any faster, even when you are late for a very important meeting?';
const caps = { [WEB]: { channel: 'web', postOn: today, postAt: '20:00', hidden: false, caption: 'Your form forgets the email?\nOne attribute fixes it.' },
  [C3]: { channel: 'c3', postOn: today, postAt: '20:00', hidden: false, caption: 'The lift button lies to you.\nPressing it again does nothing: the call is already logged.\nWhich button do you press twice? One word below.', hashtags: ['#design', '#lifts', '#ux', '#everydaydesign', '#shorts', '#psychology'] },
  [HELD]: { channel: 'c3', postOn: today, postAt: '20:00', hidden: true },
  [TECH]: { channel: 'tech', postOn: today, postAt: '20:00', hidden: true },
  [NEXT]: { channel: 'web', postOn: d(1), postAt: '20:00', hidden: true },
  [TRIAL]: { channel: 'web', postOn: d(-9), postAt: '14:00', caption: 'Old first line\nWhy aspect-ratio keeps boxes calm.' } };
const sr = (n) => ({ name: n, video: `/reels/${n}.mp4?v=1`, cover: `/reels/${n}-cover.jpg?v=1`, play: `/reels/${n}.mp4?v=1`, info: `/reels/${n}.json`, uploaded: new Date(NOW - 36e5).toISOString() });
const showreels = [sr(WEB), sr(C3), sr(TRIAL)];
const trial = { today, channel: 'web', clock: '20:00', queue: [{ day: today, reel: TRIAL, first_line: 'Fresh words for strangers' }], rows: [] };
const mp4 = readFileSync(new URL('../../review/c3/looks/showreel-c3-lift-buttons/sample-A.mp4', import.meta.url));
const jpg = readFileSync(new URL('../../review/c3/looks/showreel-c3-lift-buttons/board-A.jpg', import.meta.url));

const browser = await chromium.launch(), ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: process.env.SHORTS_SHOT ? 2 : 1, serviceWorkers: 'block' }), page = await ctx.newPage(), errors = [];
page.on('pageerror', (e) => { errors.push(e.message); if (process.env.DBG) console.log('ERR', e.message); });
const json = (route, o, s = 200) => route.fulfill({ status: s, contentType: 'application/json', body: JSON.stringify(o) });
await page.route('**/*', async (route) => {
  const u = new URL(route.request().url()), p = u.pathname, m = route.request().method();
  if (p === '/' || p === '/index.html') return route.fulfill({ status: 200, contentType: 'text/html', body: html });
  if (p === '/showreels/captions.json') return json(route, caps);
  if (p === '/api/showreels') return json(route, { showreels });
  if (p === '/api/journey') return json(route, journey);
  if (p === '/api/uploaded') return json(route, { ids: { [TRIAL]: new Date(NOW - 9 * 864e5).toISOString() } });
  if (p === '/api/trial') return json(route, trial);
  if (p === '/api/drafts') return json(route, { drafts: [{ reel: TECH, n: 2, at: new Date(NOW - 36e5).toISOString(), grade: { gut: 8, status: 'waiting' } }] });
  if (m === 'POST') return json(route, { ok: true });
  const rm = /^\/reels\/(showreel-[a-z0-9-]+)(\.json|\.mp4|-cover\.jpg)$/.exec(p);
  if (rm) return rm[2] === '.json' ? json(route, caps[rm[1]] || {}) : route.fulfill({ status: 200, contentType: rm[2] === '.mp4' ? 'video/mp4' : 'image/jpeg', body: rm[2] === '.mp4' ? mp4 : jpg });
  if (p.startsWith('/api/')) return json(route, p === '/api/stage' ? { rows: [] } : {});
  return route.fulfill({ status: 404, body: '' });
});
await page.goto('https://app.test/'); await page.waitForTimeout(2500);
const shot = async (n, full) => { if (process.env.SHORTS_SHOT) await page.screenshot({ path: `${process.env.SHORTS_SHOT}/${n}.png`, fullPage: !!full }); };

// 1. Today
const T = await page.evaluate(() => { const t = document.querySelector('#wf-blocks > #tonight');
  return t ? { order: [...t.querySelectorAll('.tnlist > .rc')].map((c) => c.dataset.reel + '|' + c.className + '|' + c.querySelector('.rch').textContent), text: t.textContent,
    today: document.getElementById('today') ? document.getElementById('today').textContent : document.body.textContent } : null; });
ok('Today opens with the list "Today · post in this order"', !!T && /Today · post in this order/.test(T.text));
const ord = T ? T.order.map((x) => x.split('|')[0]) : [];
ok(`order is Web, Turns Out (ready, then held), then the trial; Tech still being made is not shown (release check 20 Dec): ${ord.join(', ')}`, ord.join() === [WEB, C3, HELD, TRIAL].join());
const row = (n) => (T ? T.order.find((x) => x.startsWith(n + '|')) || '' : '');
ok('web and Turns Out rows are Ready with a Post it button', /rc-ready/.test(row(WEB)) && /rc-ready/.test(row(C3)) && await page.locator(`#tonight .rc[data-reel="${C3}"] .rca`).textContent() === 'Post it');
ok('the held Turns Out reel says Held with its reason', /rc-held/.test(row(HELD)) && /Held: opening not clear yet/.test(row(HELD)));
ok('the Tech reel with a draft out is not on Today at all (client 20 Dec: nothing still being made shows)', !row(TECH) && await page.locator(`#wf-blocks .rc[data-reel="${TECH}"]`).count() === 0);
ok('the summary line counts ready / finishing / held', /^3 ready · 1 held\./m.test(T ? T.text.replace(/^.*?order/, '') : ''));
const ask = await page.evaluate(() => /waiting for you|Pick a look|Watch the draft|Watch the clip|tap to watch and answer/i.test(document.getElementById('wf-blocks').textContent + document.getElementById('wait-bar').textContent));
ok('no Good / pick / "waiting for you" prompt anywhere on Today', !ask);
ok('each of today\'s reels shows once on Today', await page.evaluate((ns) => ns.every((n) => document.querySelectorAll(`#wf-blocks .rc[data-reel="${n}"]`).length === 1), [WEB, C3, HELD]));
ok('channel folds below are closed and hold no reel still being made', await page.evaluate((n) => [...document.querySelectorAll('#wf-blocks > details.tch')].every((d) => !d.open) && !document.querySelector(`#wf-blocks .rc[data-reel="${n}"]`), NEXT));
const tags = await page.evaluate(() => [...document.querySelectorAll('#tonight .rc')].map((c) => { const t = c.querySelector('.rch .chtag'); return t && t.offsetWidth > 0 ? t.textContent : ''; }));
ok(`every row says its channel in a pill (client 21 Dec: "which channel it is for"): ${tags.join(', ')}`, tags.join() === 'Web,Turns Out,Turns Out,Web trial');
ok('no horizontal scroll at 390 px', await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
await page.evaluate(() => document.getElementById('wf-blocks').scrollIntoView()); await page.evaluate(() => window.scrollBy(0, -70)); await shot('1-today');

// 2. Turns Out reel page
await page.click(`#tonight .rc[data-reel="${C3}"] .rca`); await page.waitForTimeout(2000);
const P = await page.evaluate(() => { const p = document.getElementById('reel-page'), sh = p && p.querySelector('.shorts');
  const vis = (s) => [...(s || p).querySelectorAll('.btn')].filter((b) => b.offsetParent !== null && !b.disabled).map((b) => b.textContent.trim());
  return p ? { videos: p.querySelectorAll('video').length, plats: [...p.querySelectorAll('.plat')].map((x) => x.textContent), sh: !!sh, title: sh ? sh.querySelector('.sh-t').textContent : '', desc: sh ? sh.querySelector('.sh-d').textContent : '', shBtns: vis(sh), all: vis() } : null; });
ok('Turns Out reel page: one player', !!P && P.videos === 1);
ok('Turns Out reel page: the channel pill "Turns Out" leads the page', (await page.evaluate(() => { const t = document.querySelector('#reel-page .rhead .chtag'); return t && t.offsetWidth > 0 ? t.textContent : ''; })) === 'Turns Out');
ok('Turns Out reel page: an Instagram block then a YouTube Shorts block', !!P && P.plats.join() === 'Instagram,YouTube Shorts');
ok('Instagram block keeps Copy post text, Save video, Save cover, I posted it', !!P && ['Copy post text', 'Save video', 'Save cover', 'I posted it'].every((t) => P.all.includes(t)));
ok(`Shorts title: first line + #Shorts, under 100 characters ("${P && P.title}")`, !!P && P.title === 'The lift button lies to you. #Shorts' && P.title.length < 100);
ok('Shorts description: the rest of the caption + 3 hashtags + #Shorts, no duplicate #shorts', !!P && /^Pressing it again does nothing/.test(P.desc) && /#design #lifts #ux #Shorts$/.test(P.desc) && (P.desc.match(/#shorts/gi) || []).length === 1);
ok(`Shorts block: Save video, Copy title, Copy description, all enabled (${P && P.shBtns})`, !!P && P.shBtns.join() === 'Save video,Copy title,Copy description');
ok('no horizontal scroll on the reel page', await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
await page.evaluate(() => { const s = document.querySelector('#reel-page .shorts'); if (s) s.scrollIntoView({ block: 'end' }); }); await page.evaluate(() => window.scrollBy(0, 40)); await shot('2-turns-out-shorts');
await page.evaluate(() => { const s = document.querySelector('#reel-page .plat'); if (s) s.scrollIntoView({ block: 'start' }); }); await page.evaluate(() => window.scrollBy(0, -380)); await shot('2b-turns-out-instagram');

// 3. web reel page: no Shorts
await page.evaluate((n) => { location.hash = '#reel=' + n; }, WEB); await page.waitForTimeout(1800);
ok('web reel page: no Shorts block (no YouTube channel yet)', await page.evaluate(() => { const p = document.getElementById('reel-page'); return !!p && !p.querySelector('.shorts') && !p.querySelector('.plat') && p.querySelectorAll('video').length === 1; }));

// 3b. trial marker
const mk = (sel) => page.evaluate((x) => [...document.querySelectorAll(x)].filter((e) => e.offsetParent !== null).map((e) => e.textContent).join(' | '), sel);
await page.goto('about:blank'); await page.goto('https://app.test/'); await page.waitForTimeout(2500);
ok('Today trial row: "Instagram: Trial ON · Auto-share OFF" on one line', (await mk(`#tonight .rc[data-reel="${TRIAL}"] .tmark`)) === 'Instagram: Trial ON \u00b7 Auto-share OFF');
ok('only the trial row carries the marker on Today', await page.evaluate(() => document.querySelectorAll('#wf-blocks .tmark').length) === 1);
ok('the marker line fits at 390 px (one line, no overflow)', await page.evaluate(() => { const m = document.querySelector('#tonight .tmark'); return !!m && m.getBoundingClientRect().height < 24 && document.documentElement.scrollWidth <= window.innerWidth; }));
await page.evaluate((n) => document.querySelector('#tonight .rc[data-reel="' + n + '"]').scrollIntoView({ block: 'center' }), TRIAL); await shot('3-trial-marker');
await page.evaluate((n) => { location.hash = '#reel=' + n; }, TRIAL); await page.waitForTimeout(1800);
ok('trial reel page: the channel pill says "Web trial"', (await page.evaluate(() => (document.querySelector('#reel-page .rhead .chtag') || {}).textContent)) === 'Web trial');
ok('trial reel page: the same marker under the trial line', /Instagram: Trial ON · Auto-share OFF/.test(await mk('#reel-page .tmark')));
trial.share = [{ day: today, reel: TRIAL, why: '3x our usual reach' }];
await page.goto('about:blank'); await page.goto('https://app.test/'); await page.waitForTimeout(2500);
ok('a winning trial: the row says share to followers, with where to tap', /^Won: share to followers · Instagram: open the reel › Insights › Share to followers/.test(await mk(`#tonight .rc[data-reel="${TRIAL}"] .tmark`)));
await page.evaluate((n) => { location.hash = '#reel=' + n; }, TRIAL); await page.waitForTimeout(1800);
ok('a winning trial: its reel page says it too', /share to followers/.test(await mk('#reel-page .tmark')));
await page.evaluate(() => { const m = document.querySelector('#reel-page .tmark'); if (m) m.scrollIntoView({ block: 'center' }); }); await shot('3b-trial-won-page');

// 4. shortsText edge cases, in the page
ok('no page errors', errors.length === 0); if (errors.length) console.log('  errors:', errors.slice(0, 4).join(' | '));
await browser.close();

// shortsText without a browser: the function as written in the page
const m = /function shortsText\(cap, tags\)\{[\s\S]*?\n    return \{ title: title, desc: [^\n]*\}; \}/.exec(html), fl = /function firstLine\(c\)\{[^\n]*\n/.exec(html), hl = /function headline\(t\)\{[^\n]*\n/.exec(html);
const st = m && fl && hl ? new Function(fl[0] + hl[0] + m[0] + '\nreturn shortsText;')() : null;
ok('shortsText found in the page', !!st);
if (st) { const a = st(longFirst + '\nBody line.', []), b = st('Short one?\n', ['#a', '#b', '#c', '#d']), c = st('', []);
  ok(`a long first line is cut under 100 characters and still ends #Shorts (${a.title.length})`, a.title.length <= 100 && / #Shorts$/.test(a.title));
  ok('at most 3 hashtags plus #Shorts', b.desc === '#a #b #c #Shorts');
  ok('no caption: no Shorts copy', c === null); }
console.log(bad ? `SHORTS TEST: ${bad} FAILED` : 'SHORTS TEST: PASS'); process.exit(bad ? 1 : 0);
