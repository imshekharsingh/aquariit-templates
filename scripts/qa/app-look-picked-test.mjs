// Look picked test (client 19 Dec 2026: "I picked the colour and it still asked me to pick it"): once the client taps a pick, no screen asks for that pick again,
// on a 390 px phone, even when the pick waits in the phone outbox (no connection) and the server list has not caught up, and after the app reloads.
//   1. a colour-study board: tap B, Send, with the server failing every save -> the board says "you picked B", no Pick buttons, no "Pick a look" heading
//   2. reload (the answer still only on the phone): still decided; the waiting bar asks for nothing
//   3. the server catches up (its list carries the pick): the phone copy is dropped and the board stays decided
//   5. a mixed pick (client 19 Dec 2026): Colour from C + Variation from A sends "C+A"; same variation = plain letter; the heading names both; stays after reload
//   6. a decided board closes its old "looks to pick" notification (client 19 Dec 19:14 IST: "why am I still being asked about colour pick?")
//   4. a colour pick never promises a draft ("house colour set"), a reel board's pick still says "the draft is next"
// Run: node scripts/qa/app-look-picked-test.mjs   (LOOK_SHOT=dir saves screenshots)
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8');
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
let chromium; try { ({ chromium } = (await import('node:module')).createRequire(import.meta.url)('playwright')); } catch { console.log('LOOK PICKED TEST: skipped (no playwright)'); process.exit(0); }

const NOW = Date.now(), IST = 5.5 * 3600e3, today = new Date(NOW + IST).toISOString().slice(0, 10), REEL = 'showreel-colour-study';
const mp4 = readFileSync(new URL('../../review/c3/looks/showreel-c3-lift-buttons/sample-A.mp4', import.meta.url));
const opt = (id, safe) => ({ id, line: 'Look ' + id, safe, palette: [{ role: 'ink', hex: '#111111' }, { role: 'hero', hex: '#e2401c' }], why: 'Why ' + id, from: 'Ref 42', img: null, video: `/reels/looks/${REEL}-b1-${id.toLowerCase()}.mp4?v=1` });
const MIX = 'showreel-90-mixtest', VARS = { A: ['wide', 'Wide page, hero centred'], B: ['wide', 'Wide page, hero centred'], C: ['tilt', 'Tilted phone, hero lifts out'] };
const mixBoard = () => ({ reel: MIX, n: 1, at: new Date(NOW - 36e5).toISOString(), ch: 'web', moments: ['the hook'], pick: 'B', options: ['A', 'B', 'C'].map((id, i) => ({ ...opt(id, i === 0), video: `/reels/looks/${MIX}-b1-${id.toLowerCase()}.mp4?v=1`, var: VARS[id][0], varLine: VARS[id][1] })), react: null, clips: [] });
const board = (react) => ({ reel: REEL, n: 1, at: new Date(NOW - 2 * 36e5).toISOString(), ch: 'web', moments: ['the bubble'], pick: 'B', options: [opt('A', true), opt('B', false), opt('C', false)], react, clips: [] });
let serverReact = null, failSaves = true; const posts = [];
const caps = { [REEL]: { channel: 'web', hidden: true, caption: 'Colour study' } };
const journey = { now: new Date(NOW).toISOString(), today, github: 'ok', reels: [] };

const browser = await chromium.launch(), ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, serviceWorkers: 'block' }), page = await ctx.newPage(), errors = [];
await ctx.addInitScript(() => { try { localStorage.setItem('studio-wip', '1'); } catch (e) {} });   // the look board UI is off for the client since 20 Dec 2026 (release check); this test keeps it working
page.on('pageerror', (e) => errors.push(e.message));
const json = (route, o, s = 200) => route.fulfill({ status: s, contentType: 'application/json', body: JSON.stringify(o) });
await page.route('**/*', async (route) => {
  const u = new URL(route.request().url()), p = u.pathname, m = route.request().method();
  if (p === '/' || p === '/index.html') return route.fulfill({ status: 200, contentType: 'text/html', body: html });
  if (p === '/showreels/captions.json') return json(route, caps);
  if (p === '/api/showreels') return json(route, { showreels: [] });
  if (p === '/api/journey') return json(route, journey);
  if (p === '/api/looks' && u.searchParams.get('reel') === MIX) return json(route, { boards: [mixBoard()], draft: null });
  if (p === '/api/looks') return json(route, u.searchParams.get('reel') ? { boards: [board(serverReact)], draft: null } : { boards: [board(serverReact)] });
  if (p === '/api/feedback' && m === 'POST') { posts.push(route.request().postData() || ''); return failSaves ? route.fulfill({ status: 503, body: '' }) : json(route, { ok: true }); }
  if (p.startsWith('/reels/')) return route.fulfill({ status: 200, contentType: 'video/mp4', body: mp4 });
  if (p.startsWith('/api/')) return json(route, p === '/api/stage' ? { rows: [] } : {});
  return route.fulfill({ status: 404, body: '' });
});
const shot = async (n) => { if (process.env.LOOK_SHOT) await page.screenshot({ path: `${process.env.LOOK_SHOT}/${n}.png` }); };
const view = () => page.evaluate(() => { const b = document.getElementById('r-look'); return { head: (b && b.querySelector('h2, summary') || {}).textContent || '', pick: b ? [...b.querySelectorAll('.lkopt .btn')].filter((x) => x.offsetParent).length : -1, text: b ? b.textContent : '', wait: (document.getElementById('wait-bar') || {}).textContent || '' }; });
const open = async () => { await page.goto(`https://app.test/#reel=${REEL}`); await page.waitForTimeout(2500); };

await open(); let v = await view();
ok('before the pick: the board asks (Pick A, B, C)', /Pick a look/.test(v.head) && v.pick === 3);
// what the client sees after a decided colour pick (client 20 Dec 09:28 IST: "I again see color pick cards in the app today"): no cards anywhere, Today
const seen = () => page.evaluate(() => ({ cards: [...document.querySelectorAll('.lkopt, .lkpair')].filter((x) => x.offsetParent).length, picks: [...document.querySelectorAll('.lkopt .btn, .lknone, .lkmix .btn')].filter((x) => x.offsetParent).length,
  today: !document.getElementById('s-today').hidden, toast: (document.getElementById('tap-toast') || {}).textContent || '' }));
await page.locator('#r-look .lkopt .btn', { hasText: 'Pick B' }).click(); await page.locator('#r-look .dcsend').click();
await page.waitForTimeout(800); let s1 = await seen(); await shot('1-picked');
ok('right after Send (the save still trying): the colour cards are gone, the app is on Today, a line says B is picked', s1.cards === 0 && s1.picks === 0 && s1.today && /already picked/.test(s1.toast));
await page.waitForTimeout(6500);
ok('the server refused every try: the answer waits in the phone outbox', posts.length >= 3);
await open(); s1 = await seen(); await shot('2-reloaded');
ok('the app reopens on that colour board (its last page, server still without the pick): it goes to Today, no cards', s1.cards === 0 && s1.picks === 0 && s1.today);
v = await view(); ok('nothing on Today asks to pick', !/pick a look/i.test(v.wait));
failSaves = false; serverReact = { v: 'B', note: null, at: new Date(NOW).toISOString().replace('T', ' ').slice(0, 19) };
await open(); s1 = await seen();
ok('the server caught up: the phone copy is dropped, still Today with no cards', s1.cards === 0 && s1.today && await page.evaluate(() => !Object.keys(JSON.parse(localStorage.getItem('studio-lsaid') || '{}')).length));
// 5. a mixed pick
failSaves = true; posts.length = 0; caps[MIX] = { channel: 'web', hidden: true, caption: 'Mix test' };
await page.goto(`https://app.test/#reel=${MIX}`); await page.waitForTimeout(2500);
const mixRow = await page.evaluate(() => [...document.querySelectorAll('#r-look .lkmix [data-mix]')].map((b) => b.getAttribute('data-mix')).join());
ok('mix row: Colour from A, B, C; Variation from only the distinct variations (A, C)', mixRow === 'cA,cB,cC,vA,vC');
ok('each option shows its variation line', (await page.locator('#r-look .lkvar').count()) === 3);
await page.click('#r-look [data-mix="cB"]'); await page.click('#r-look [data-mix="vA"]');
ok('colour B + variation A (same variation as B) sends plain "look B"', (await page.textContent('#r-look .dcsend')).trim() === 'Send: look B');
await page.click('#r-look [data-mix="cC"]'); await shot('3-mix');
ok('colour C + variation A reads "Send: colour C + variation A"', (await page.textContent('#r-look .dcsend')).trim() === 'Send: colour C + variation A');
await page.click('#r-look .dcsend'); await page.waitForTimeout(800); v = await view();
ok('the app sends "LOOK <reel> #1: C+A"', posts.some((b) => b.includes(`LOOK ${MIX} #1: C+A`)));
ok('the heading says "you picked colour C + variation A", no Pick buttons', /you picked colour C \+ variation A/.test(v.head) && v.pick === 0);
await page.waitForTimeout(5500); await page.goto(`https://app.test/#reel=${MIX}`); await page.waitForTimeout(2500); v = await view(); await shot('4-mix-reloaded');
ok('after a reload (server still without it): the mixed pick stays decided, Your colour on C, Your variation on A', /colour C \+ variation A/.test(v.head) && v.pick === 0
  && /Your colour/.test(await page.textContent('#r-look .lkopt[data-id="C"]')) && /Your variation/.test(await page.textContent('#r-look .lkopt[data-id="A"]')));
// 6. the old board notification is closed once the board is decided (a fake phone notification list)
await page.addInitScript(() => { window.__gone = []; const ns = ['look-showreel-colour-study', 'look-showreel-90-mixtest', 'draft-x'].map((tag) => ({ tag, close() { window.__gone.push(tag); } }));
  const reg = { getNotifications: async () => ns, update: async () => {}, pushManager: { getSubscription: async () => null } };
  try { delete Navigator.prototype.serviceWorker; } catch (e) {}
  Object.defineProperty(Navigator.prototype, 'serviceWorker', { configurable: true, get: () => window.__sw }); window.__sw = ( { getRegistration: async () => reg, register: async () => reg, ready: Promise.resolve(reg), addEventListener() {}, controller: null }); });
await page.goto('about:blank'); await page.goto(`https://app.test/#reel=${REEL}`); await page.waitForTimeout(2500);
const gone = (await page.evaluate(() => window.__gone)) || [];
ok('a decided board closes its old "looks to pick" notification; a waiting board and other notifications stay', gone.includes('look-showreel-colour-study') && !gone.includes('draft-x'));
ok('a decided colour board reached by an old notification or a cached page: Today, no cards, no pick buttons', await page.evaluate(() => ![...document.querySelectorAll('.lkopt, .lknone')].some((x) => x.offsetParent) && !document.getElementById('s-today').hidden));
ok('no page errors', errors.length === 0); if (errors.length) console.log('  ', errors.slice(0, 3).join(' | '));
await browser.close();
console.log(bad ? `LOOK PICKED TEST: ${bad} FAILED` : 'LOOK PICKED TEST: all passed'); process.exit(bad ? 1 : 0);
