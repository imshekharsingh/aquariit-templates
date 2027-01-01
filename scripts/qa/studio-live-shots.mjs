// Live look at the new studio app (/studio/, client 23 Dec 2026 redesign): signs in, opens every screen at iPhone size with the real reels and
// numbers, saves screenshots to probe-studio/ and prints what each screen shows (rows, tiles, page errors). Never prints a secret.
// Run on GitHub: Studio shots workflow (needs BASIC_AUTH_USER / BASIC_AUTH_PASS).
import { chromium, devices } from 'playwright';
import { mkdirSync } from 'node:fs';
const B = process.env.BASE || 'https://templates.aquariit.com', U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
if (!U || !P) { console.log('STUDIO SHOTS: no sign-in secrets'); process.exit(1); }
mkdirSync('probe-studio', { recursive: true });
const TIMES = +process.env.TIMES || 0;   // set (3) = also time the opening, the home page switch, a notification link and the classic app: seven openings instead of two
const b = await chromium.launch();
if (process.env.OPEN_REEL === 'plan') { await (await import('./studio-plan-check.mjs')).planCheck(b, B, U, P, devices); await b.close(); process.exit(0); }   // a version that is not live yet, with the real plan
if (process.env.OPEN_REEL === 'record') { await (await import('./open-record.mjs')).openRecord(b, B, U, P, devices); await b.close(); process.exit(0); }   // one opening, written down for scripts/qa/open-speed.mjs
const ctx = await b.newContext({ ...devices['iPhone 13'], deviceScaleFactor: 2 }), page = await ctx.newPage(), errs = [];
page.on('pageerror', (e) => errs.push(e.message));
page.on('response', (r) => { if (r.status() >= 400 && new URL(r.url()).origin === B) errs.push(r.status() + ' ' + new URL(r.url()).pathname); });
await page.goto(B + '/login?next=/studio/');
await page.fill('input[name=username]', U); await page.fill('input[name=password]', P);
await Promise.all([page.waitForNavigation(), page.click('button[type=submit], input[type=submit]')]);
if (!/\/studio\//.test(page.url())) await page.goto(B + '/studio/');
await page.waitForTimeout(9000);
// how long Today takes to show fresh data (client 24 Dec 2026: "optimal enough to show anything that's latest"): opened, and come back to; medians of 3.
// Only with TIMES=3 (25 Dec 2026: every opening of the live app reads about 4,000 database rows, and this script opened it seven times). The rest uses two: phone and Mac.
{ const med = (l) => l.sort((a, c) => a - c)[l.length >> 1], open = [], back = [], calls = {};
  const isFresh = () => { const w = window.__studio, S = w && w.S; return !!(S && S.caps && S.trial && S.reviewSeen && !S.reviewErr && document.querySelector('.lane')); };
  for (let k = 0; k < TIMES; k++) { await page.goto('about:blank'); await page.goto(B + '/studio/', { waitUntil: 'commit' }); await page.waitForFunction(isFresh, null, { polling: 20, timeout: 30000 }); open.push(await page.evaluate(() => Math.round(performance.now()))); await page.waitForTimeout(4000);
    (await page.evaluate(() => performance.getEntriesByType('resource').filter((r) => /\/api\/|captions\.json|studio\.json/.test(r.name)).map((r) => [new URL(r.name).pathname, Math.round(r.duration), Math.round(r.transferSize / 1024)]))).forEach(([p, d, kb]) => { (calls[p] = calls[p] || { d: [], kb }).d.push(d); });
    back.push(await page.evaluate(async () => { const S = window.__studio.S, old = S.review, t = performance.now(); document.dispatchEvent(new Event('visibilitychange')); while (S.review === old && performance.now() - t < 20000) await new Promise((r) => setTimeout(r, 10)); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))); return Math.round(performance.now() - t); })); await page.waitForTimeout(3000); }
  if (TIMES) console.log(`FRESH opened ${med(open)} ms, come back to ${med(back)} ms`); if (TIMES) console.log('FRESH reads: ' + Object.entries(calls).map(([p, c]) => `${p} ${med(c.d)} ms ${c.kb} KB`).join(' | ')); }
const txt = async (sel) => page.$$eval(sel, (l) => l.map((x) => x.textContent.replace(/\s+/g, ' ').trim().slice(0, 140)));
// OPEN_REEL=follows: only the page "Accounts to follow" (src/follows.js), every channel once. Opened only to look; the log gets counts, never a name
if (process.env.OPEN_REEL === 'follows') { await page.click('.tab[data-s=growth]'); await page.waitForTimeout(2000); await page.click('#fo-row'); await page.waitForSelector('.fo', { timeout: 20000 });
  for (const k of await page.$$eval('[data-fc]', (l) => l.map((x) => x.getAttribute('data-fc')))) { await page.click(`[data-fc=${k}]`); await page.waitForTimeout(900); console.log(`FOLLOWS ${k}: ${await page.$$eval('.fo', (l) => l.length)} accounts, ${await page.$$eval('.fo.did', (l) => l.length)} followed`); console.log(`SHOT follows-${k} ` + (await page.screenshot({ type: 'jpeg', quality: 70 })).toString('base64')); }
  console.log('PAGE ERRORS: ' + (errs.join(' | ') || 'none')); await b.close(); process.exit(0); }
for (const s of ['today', 'lab', 'calendar', 'library', 'growth']) {
  await page.click(`.tab[data-s=${s}]`); await page.waitForTimeout(2500);
  await page.screenshot({ path: `probe-studio/${s}.png` }); await page.screenshot({ path: `probe-studio/${s}-full.png`, fullPage: true });
  // the artifact store is not reachable from every session: each screen also goes to the log as a JPEG (read-only look, nothing tapped that writes)
  console.log(`SHOT ${s} ` + (await page.screenshot({ type: 'jpeg', quality: 70, fullPage: true })).toString('base64'));
  console.log(`SCREEN ${s}:`, (await txt('main .slim, main .need-err, main #upd, main h2, .lane, .lab-card h3, .gcard .gtop b')).join(' | ').slice(0, 900));
}
await page.click('.tab[data-s=today]'); await page.waitForTimeout(800);
// the review sheet (23 Dec 2026): opened only to look; nothing is approved or sent back from here
await page.click('#bell'); await page.waitForTimeout(900); console.log('SHOT bell ' + (await page.screenshot({ type: 'jpeg', quality: 75 })).toString('base64')); console.log('BELL:', (await txt('.inb .nc, .inb .fy-r, .inb .sg, .inb h2')).join(' | ').slice(0, 900));
const rvb = await page.$('.inb .nc[data-key^="showreel-"], .inb .nc[data-key^="trial:"], .fy-r[data-kind=later]'); if (rvb) { await rvb.click(); await page.waitForTimeout(900); const go = await page.$('.cal-reel[data-st=review]'); if (go) await go.click(); await page.waitForTimeout(2500); console.log('SHOT review-sheet ' + (await page.screenshot({ type: 'jpeg', quality: 70 })).toString('base64')); console.log('REVIEW SHEET:', (await txt('#sheet.on')).join(' ').slice(0, 400)); await page.click('#sh-x').catch(() => {}); await page.waitForTimeout(600); } else console.log('REVIEW SHEET: nothing waits for his OK');
// a card of a reel that went out, opened (24 Dec 2026): both links and Done are only looked at, never pressed
const outc = await page.$('.inb .nc[data-key^="out:"]'); if (outc) { await outc.click(); await page.waitForTimeout(900); console.log('SHOT out-open ' + (await page.screenshot({ type: 'jpeg', quality: 75 })).toString('base64')); console.log('OUT CARD:', (await txt('#sheet.on')).join(' ').slice(0, 400)); await page.click('#sh-x').catch(() => {}); await page.waitForTimeout(600); } else console.log('OUT CARD: none');
// a row marked Done keeps him on the page at the same place (client 28 Dec 2026). The write is caught here in this browser: nothing of it reaches the app
{ let caught = 0; await page.route('**/api/out', (r) => r.request().method() === 'POST' ? (caught++, r.fulfill({ contentType: 'application/json', body: '{"ok":true}' })) : r.continue());
  const all = await page.$$('.inb .nc[data-key^="out:"]'), last = all[all.length - 1];
  if (last) { const key = await last.getAttribute('data-key'); await last.scrollIntoViewIfNeeded(); const y = await page.evaluate(() => scrollY); await last.click(); await page.waitForTimeout(700); const d = await page.$('#sheet [data-act=done]');
    if (d) { await d.click(); await page.waitForTimeout(1200); console.log(`STAYS: ${key} marked, screen ${await page.getAttribute('#main', 'data-s')}, scroll ${y} -> ${await page.evaluate(() => scrollY)}, row in place ${!!(await page.$('.inb [data-did="' + key + '"]'))}, writes caught ${caught}`); console.log('SHOT inbox-done ' + (await page.screenshot({ type: 'jpeg', quality: 75 })).toString('base64')); }
    else await page.click('#sh-x').catch(() => {}); } }
await page.click('.tab[data-s=today]'); await page.waitForTimeout(800);
// one row picked (24 Dec 2026), then every row again: the pick is kept on this browser only
if (!(await page.$('.rows')) && await page.$('.tune')) { await page.click('.tune'); await page.waitForTimeout(500); }   // the pills sit behind one button since 29 Dec 2026
const rc = await page.$('.row-c[data-row=toggle]'); if (rc) { console.log('ROWS:', (await txt('.row-c')).join(' | ')); await rc.click(); await page.waitForTimeout(1200); console.log('SHOT rows ' + (await page.screenshot({ type: 'jpeg', quality: 75 })).toString('base64')); console.log('ONE ROW:', (await txt('.rows-on, .lane')).join(' | ').slice(0, 700)); await page.click('.row-c[data-row=all]'); await page.waitForTimeout(600); await page.click('.tune').catch(() => {}); await page.waitForTimeout(400); }
// one named reel's row in the next 7 days and its sheet (OPEN_REEL): is the Approve button there? Opened only to look, never pressed
const openName = process.env.OPEN_REEL || '';
if (openName) {
  let hit = null;
  for (const r of await page.$$('.lane[data-day]')) if ((await r.innerHTML()).includes(openName + '-cover')) { hit = r; break; }
  if (!hit) { await page.click('.tab[data-s=calendar]'); for (let k = 0; k < 3 && !hit; k++) { await page.waitForTimeout(700); hit = await page.$(`.cal-reel[data-reel="${openName}"]`); if (!hit) await page.click('.weeknav [aria-label="Next week"]'); } }   // after tomorrow a reel is in the calendar
  if (!hit) console.log('OPEN REEL ' + openName + ': not in the next three weeks');
  else {
    console.log('OPEN REEL ' + openName + ' (' + await hit.getAttribute('data-day') + ', ' + await hit.getAttribute('data-lane') + '):', (await hit.textContent()).trim());
    await hit.click(); await page.waitForTimeout(4000);
    const has = async (s) => !!(await page.$('#sheet.on ' + s));
    const time = await page.$eval('#sheet.on input[type=time]', (i) => i.value).catch(() => 'none');
    const vid = await page.$eval('#sheet.on video', (v) => v.videoWidth + 'x' + v.videoHeight + ', ' + v.duration + ' s').catch(() => 'none');
    console.log('OPEN REEL SHEET: Approve', await has('[data-act=approve]'), '| Not fit', await has('[data-act=notfit]'), '| time', time, '| video', vid, '| notes', (await txt('#sheet.on .rv-note')).join(' / ') || 'none');
    console.log('SHOT open-reel ' + (await page.screenshot({ type: 'jpeg', quality: 80 })).toString('base64'));
    await page.click('#sh-x').catch(() => {}); await page.waitForTimeout(500);
  }
}
const post = await page.$('.lane .lane-go');
if (post) { await post.click(); await page.waitForTimeout(1500); await page.screenshot({ path: 'probe-studio/post-sheet.png' }); console.log('SHOT post-sheet ' + (await page.screenshot({ type: 'jpeg', quality: 70 })).toString('base64')); console.log('POST SHEET:', (await txt('#sheet .step b, #sheet .save-row b')).join(' | ')); }
const tab = async (s) => { await page.click('#sh-x', { timeout: 1500 }).catch(() => {}); await page.waitForTimeout(600); await page.click(`.tab[data-s=${s}]`); await page.waitForTimeout(2500); };   // the same open page: no new reads
await tab('library'); const t1 = await page.$('.wall button'); if (t1) { await t1.click(); await page.waitForTimeout(1500); console.log('SHOT post-detail ' + (await page.screenshot({ type: 'jpeg', quality: 70 })).toString('base64')); }
// the comments screen, read only: opens it, taps nothing in it. The log gets a count; the words are only in the locked picture
await tab('library'); const cc = await page.$('.cm-chip'); if (cc) { await cc.click(); await page.waitForTimeout(3500); console.log('COMMENTS shown:', await page.$$eval('.cm', (l) => l.length)); console.log('SHOT comments ' + (await page.screenshot({ type: 'jpeg', quality: 70, fullPage: true })).toString('base64')); } else console.log('COMMENTS: no button');
await tab('growth'); const g1 = await page.$('.gcard'); if (g1) { await g1.click(); await page.waitForTimeout(1500); console.log('SHOT growth-detail ' + (await page.screenshot({ type: 'jpeg', quality: 70 })).toString('base64')); }
try { const sv = await page.evaluate(async () => { const S = window.__studio.S, n = Object.keys(S.reels).find((k) => S.reels[k].video && S.reels[k].cover); if (!n) return 'no reel with video';
  const g = async (u) => { const r = await fetch(u, { credentials: 'same-origin' }); const b = await r.blob(); return r.status + ' ' + b.type + ' ' + Math.round(b.size / 1024) + ' KB'; };
  return n + ' | video ' + await g(S.reels[n].video) + ' | cover ' + await g(S.reels[n].cover); }); console.log('SAVE FILES (what Save video / Save cover fetch):', sv); } catch (e) { console.log('SAVE FILES ERROR', e.message); }
// the switch (studio.json live: true): / is the new app, also after the service worker takes over and on a reload; a notification link opens the Post sheet
if (TIMES) { await page.goto(B + '/'); await page.waitForTimeout(6000);
const isNew = async () => page.evaluate(() => !!document.querySelector('.tab[data-s=lab]') && !document.getElementById('fb-text'));
console.log('HOME PAGE is the new app:', await isNew(), '| service worker:', await page.evaluate(async () => { try { const r = await navigator.serviceWorker.getRegistration(); return r ? (r.active ? 'active' : 'installing') + (navigator.serviceWorker.controller ? ', controls the page' : '') : 'none'; } catch (e) { return 'error ' + e.message; } }));
await page.reload(); await page.waitForTimeout(6000); console.log('HOME PAGE after reload (through the service worker):', await isNew(), '| controlled:', await page.evaluate(() => !!navigator.serviceWorker.controller));
const want = await page.evaluate(() => { const S = window.__studio; const d = new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10); try { return (S.dayItems(d) || []).filter((x) => x.st === 'ready').map((x) => x.name); } catch (e) { return []; } });
console.log('TODAY READY:', want.join(', ') || 'none');
if (want[0]) { await page.goto(B + '/#reel=' + want[0]); await page.waitForTimeout(7000);
  console.log('NOTIFICATION LINK /#reel=' + want[0] + ':', (await txt('#sheet.on #sh-head')).join(' | ').slice(0, 200) || 'NO SHEET OPEN');
  console.log('SHOT reel-link ' + (await page.screenshot({ type: 'jpeg', quality: 60 })).toString('base64')); }
const cl = await page.goto(B + '/classic/'); console.log('CLASSIC APP at /classic/:', cl.status());
console.log('COVERS LOADED:', await page.$$eval('img', (l) => l.filter((i) => i.complete && i.naturalWidth > 0).length + ' of ' + l.length)); }
// Mac size: Today on a laptop screen
{ const mc = await b.newContext({ viewport: { width: 1440, height: 900 }, storageState: await ctx.storageState() }), mp = await mc.newPage(); await mp.goto(B + '/'); await mp.waitForTimeout(9000);
  // covers load as they come into view: scroll through once so the full-page picture has them, then name any that is really missing
  await mp.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 400)); } }); await mp.waitForTimeout(4000);
  console.log('COVERS IN LAST POSTS:', await mp.evaluate(() => [...document.querySelectorAll('.strip .cover')].map((c) => { const i = c.querySelector('img'); return !i ? 'MISSING' : i.complete && i.naturalWidth ? 'ok' : 'not loaded ' + i.src.split('/').pop(); }).join(', ')));
  // Stories (watch only): each one's cover loads and its video opens (first bytes only)
  for (const st of await mp.evaluate(async () => { const c = (await (await fetch('/studio/studio.json', { cache: 'no-store' })).json()).stories || {}; return Promise.all((c.items || []).filter((x) => x.video).map(async (x) => { const v = await fetch(x.video, { headers: { Range: 'bytes=0-999' } }), k = await fetch(x.cover), len = await new Promise((r) => { const m = document.createElement('video'); m.preload = 'metadata'; m.onloadedmetadata = () => r(m.duration); m.onerror = () => r(0); setTimeout(() => r(0), 20000); m.src = x.video; }); return { t: x.title, video: v.status, range: v.headers.get('content-range'), cover: k.status, seconds: len, shown: !!document.querySelector('[data-story="' + x.reel + '"]') }; })); })) console.log('STORY:', JSON.stringify(st));
  await mp.evaluate(() => window.scrollTo(0, 0)); await mp.waitForTimeout(500);
  console.log('SHOT today-mac ' + (await mp.screenshot({ type: 'jpeg', quality: 60, fullPage: true })).toString('base64'));
  // every other screen on a computer, from the same opening (no second load), at three window widths; only GETs leave the page, so nothing can be decided here
  await mp.route('**/*', (r) => (r.request().method() === 'GET' ? r.continue() : r.abort())); const bad = []; mp.on('pageerror', (e) => bad.push(e.message));
  const pic = async (n) => console.log('SHOT mac-' + n + ' ' + (await mp.screenshot({ type: 'jpeg', quality: 60 })).toString('base64')), wide = async (n) => { const o = await mp.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth); if (o > 0) bad.push(n + ' is ' + o + ' px too wide'); };
  for (const w of [1440, 1024, 1920]) { await mp.setViewportSize({ width: w, height: w === 1920 ? 1080 : 800 });
    for (const t of ['today', 'lab', 'calendar', 'library', 'growth']) { await mp.click(`.tab[data-s=${t}]`); await mp.waitForTimeout(w === 1440 ? 2500 : 1200); await wide(t + ' at ' + w); if (w !== 1920 || t === 'calendar' || t === 'today') await pic(t + '-' + w); }
    await mp.click('.tab[data-s=today]'); await mp.waitForTimeout(800); const l = mp.locator('.lane[data-ig=review], .lane .lane-go, .lane[data-reel]').first(); if (await l.count()) { await l.click(); await mp.waitForTimeout(2500); await pic('reel-' + w);
      const f = await mp.evaluate(() => { const q = (x) => { const e = document.querySelector(x); if (!e) return null; const r = e.getBoundingClientRect(); return r.width > 0 && r.top >= 0 && r.bottom <= innerHeight + 1 && r.right <= innerWidth + 1; }; return { film: q('#sheet .sh-media .player'), approve: q('#sheet [data-act=approve]'), notfit: q('#sheet [data-act=notfit]') }; }); console.log('MAC REEL ' + w + ':', JSON.stringify(f)); await mp.keyboard.press('Escape'); await mp.waitForTimeout(600); if (await mp.locator('#sheet.on').count()) bad.push('Esc did not close the reel at ' + w); } }
  await mp.click('#bell'); await mp.waitForTimeout(1200); await pic('bell'); console.log('MAC:', bad.length ? bad.join(' | ') : 'no errors, nothing too wide'); await mc.close(); }
console.log('ERRORS:', errs.length ? errs.join(' | ') : 'none');
await b.close();
