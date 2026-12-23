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
// a fixed evening: tonight's web reel ready, tonight's trial ready, a hidden reel with no note, a remade Thursday slot, Turns Out ready (Lab channel)
Object.assign(caps['showreel-88-pinchzoom'], { hidden: false }); delete caps['showreel-88-pinchzoom'].heldNote;
Object.assign(caps['showreel-92-textjump'], { hidden: false });
caps['showreel-c3-mirror-closer'].hidden = false; caps['showreel-88-accordion'].hidden = true; delete caps['showreel-88-accordion'].heldNote;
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
const calls = [];
const cover = (n) => { const t = ((caps[n] || {}).caption || n).split('\n')[0].replace(/[<&>]/g, '').slice(0, 60), hue = [...n].reduce((a, c) => a + c.charCodeAt(0), 0) % 360;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><rect width="1080" height="1920" fill="hsl(${hue},18%,11%)"/><circle cx="540" cy="760" r="300" fill="hsl(${hue},70%,55%)" opacity=".85"/><foreignObject x="90" y="1250" width="900" height="500"><div xmlns="http://www.w3.org/1999/xhtml" style="font:700 84px sans-serif;color:#fff">${t}</div></foreignObject></svg>`; };

let chromium; try { ({ chromium } = await import('playwright')); } catch { try { ({ chromium } = createRequire(import.meta.url)((await import('node:child_process')).execSync('npm root -g').toString().trim() + '/playwright')); } catch { console.log('STUDIO APP: SKIP (no playwright here)'); process.exit(0); } }
const b = await chromium.launch(), fails = [], errors = [];
const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: SHOTS ? 2 : 1, isMobile: true, hasTouch: true, ...(VIDEO ? { recordVideo: { dir: VIDEO, size: { width: 390, height: 844 } } } : {}) });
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
  if (p === '/api/lab' && m === 'GET') return json({ state: labState });
  if (p === '/api/lab') { const bd = JSON.parse(route.request().postData()); calls.push(m + ' ' + p + ' ' + route.request().postData()); if (bd.undo) delete labState[bd.id]; else labState[bd.id] = { done_at: new Date(NOW).toISOString(), answer: bd.answer || null }; return json({ ok: true }); }
  if (p === '/api/perf') return json(perf[u.searchParams.get('account')] || { media: [] });
  if (p === '/api/feedback') { calls.push(m + ' ' + p); return json({ ok: true }); }
  if (/^\/reels\/.*-cover\.jpg$/.test(p)) return route.fulfill({ contentType: 'image/svg+xml', body: cover(p.slice(7, -10)) });
  if (/^\/reels\//.test(p)) { await new Promise((r) => setTimeout(r, 700)); return route.fulfill({ status: 200, contentType: 'video/mp4', body: Buffer.alloc(300000, 1) }); }   // a slow video: the row shows progress first
  let f = join(ROOT, p.endsWith('/') ? p + 'index.html' : p);
  if (!existsSync(f)) return route.fulfill({ status: 404, body: 'no' });
  const type = { '.html': 'text/html', '.json': 'application/json', '.png': 'image/png', '.svg': 'image/svg+xml' }[extname(f)] || 'application/octet-stream';
  return route.fulfill({ contentType: type, body: readFileSync(f) });
});
const shot = async (n, full) => { if (SHOTS) { await page.waitForTimeout(900); await page.evaluate(() => { const t = document.getElementById('toast'); if (t) t.className = 'toast'; }); await page.waitForTimeout(300); } if (SHOTS) await page.screenshot({ path: join(SHOTS, n + '.png'), fullPage: !!full }); };
const ok = (c, msg) => { if (!c) fails.push(msg); };
await page.goto('http://studio.test/studio/');
await page.waitForFunction(() => document.querySelectorAll('.lineup .card, .lineup .line-card').length > 0, null, { timeout: 8000 }).catch(() => {});
await page.waitForTimeout(400);
// Today
const today = await page.$$eval('.lineup > *', (l) => l.map((x) => x.textContent.replace(/\s+/g, ' ').trim()));
ok(today.length === 2, 'Today: 2 rows (web + trial), got ' + today.length + ': ' + today.join(' | '));
ok(/^1/.test(today[0] || '') && /Web(?! trial)/.test(today[0] || ''), 'Today: web reel first');
ok(/Web trial/.test(today[1] || ''), 'Today: web trial second');
ok(!today.some((t) => /Turns Out|Tech/.test(t)), 'Today: Lab channels not on Today');
ok(!(await page.textContent('main')).includes('accordion'), 'Today: hidden reel without a note never shows');
ok(await page.$('.strip .mini'), 'Today: Up next / last posts strips');
await shot('1-today'); await shot('1-today-full', true);
// Post sheet: web reel
await page.click('.lineup .card .btn.go'); await page.waitForTimeout(450);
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
ok(/All posted tonight/.test(await page.textContent('.hero')), 'Today after both posted: All posted tonight');
// Lab
await page.click('.tab[data-s=lab]'); await page.waitForTimeout(300);
ok(/Ready to post/.test(await page.textContent('.lab-card')) && (await page.$$('.lab-card')).length === 1, 'Lab: one thing at a time, the ready Turns Out reel first'); ok(/Then 3 steps/.test(await page.textContent('main')), 'Lab: says what comes after'); await shot('5a-lab-reel');
await page.click('.lab-reel .btn.go'); await page.waitForTimeout(450); await page.click('#sh-foot .btn.go'); await page.waitForTimeout(400); ok(calls.some((c) => c.includes('/api/uploaded/showreel-c3-mirror-closer')), 'Lab reel: I posted it marks it'); await page.click('#sh-x'); await page.waitForTimeout(500);
ok(/Pick the new Tech name/.test(await page.textContent('.lab-card')), 'Lab: after the reel, the first step shows'); ok(await page.$eval('.lab-dock .btn.go', (x) => x.disabled), 'Lab: Done waits for the answer'); await shot('5-lab');
await page.fill('.lab-card textarea', 'Is It Worth It?'); await page.click('.lab-dock .btn.go'); await page.waitForTimeout(1000);
await page.click('.lab-dock .btn.go'); await page.waitForTimeout(1000); ok(/Post: hydroplaning/.test(await page.textContent('.lab-card')) && /I posted it/.test(await page.textContent('.lab-dock')) && /Save video/.test(await page.textContent('.lab-card')), 'Lab: a reel task shows the reel, Save video and I posted it'); await shot('5c-lab-post');
await page.click('.lab-donebtn'); await page.waitForTimeout(450); await page.click('.lab-undo'); await page.waitForTimeout(800);
ok(/Rename the account to Is It Worth It\?/.test(await page.textContent('.lab-card')), 'Lab: Done shows the next step with the answer filled in'); ok(/2 of 2/.test(await page.textContent('.lab-step')), 'Lab: counts within the channel (2 of 2)'); ok((await page.$$('.lab-copy')).length === 4 && /First choice/.test(await page.textContent('.lab-card')), 'Lab: one copy button per username, first choice marked'); { const r = await page.$eval('.lab-dock .btn.go', (b) => b.getBoundingClientRect().bottom); ok(r <= 844 - 70, 'Lab: Done visible above the tab bar (' + Math.round(r) + ')'); } ok(calls.some((c) => c.includes('/api/lab') && c.includes('Is It Worth It')), 'Lab: Done posts /api/lab with the answer'); await shot('5b-lab-next', true);
await page.click('.lab-donebtn'); await page.waitForTimeout(450); await page.click('.lab-undo'); await page.waitForTimeout(800); ok(/Pick the new Tech name/.test(await page.textContent('.lab-card')), 'Lab: Undo brings the step back');
// Calendar, Library, Growth, Archive
await page.click('.tab[data-s=calendar]'); await page.waitForTimeout(300);
ok((await page.$$('.cal-day')).length === 7, 'Calendar: 7 days'); await shot('6-calendar'); await shot('6-calendar-full', true);
await page.click('.tab[data-s=library]'); await page.waitForTimeout(400);
ok((await page.$$('.wall button')).length >= 40, 'Library: wall of posts'); { const w = await page.evaluate(() => [document.documentElement.scrollWidth, [].concat([...document.querySelectorAll('body *')].filter((e) => e.scrollWidth > 392 || (e.offsetLeft + e.offsetWidth) > 392).slice(0, 8).map((e) => e.tagName + '.' + e.className + ':' + (e.offsetLeft + e.offsetWidth) + '/' + e.scrollWidth).concat([...document.querySelectorAll('body *')].filter((e) => e.getBoundingClientRect().right > 391 && !e.closest('.tabs') && !(e.parentNode.closest && e.parentNode.closest('.chips, .strip, .cal-row'))).slice(0, 5).map((e) => e.className + ':' + Math.round(e.getBoundingClientRect().right))))]); ok(w[0] <= 390, 'Library: no sideways overflow (scrollWidth ' + w[0] + ' ' + w[1].join(',') + ')'); } await shot('7-library');
await page.click('.wall button'); await page.waitForTimeout(450); ok(/views/.test(await page.textContent('#sheet')), 'Library: post detail with numbers'); await shot('7b-post-detail'); await page.click('#sh-x'); await page.waitForTimeout(350);
await page.click('.tab[data-s=growth]'); await page.waitForTimeout(300);
ok((await page.$$('.gcard')).length === 3, 'Growth: one card per channel'); await shot('8-growth'); await shot('8-growth-full', true);
await page.click('.tab[data-s=growth]'); await page.waitForTimeout(200); await page.click('.arch-row'); await page.waitForTimeout(200); ok((await page.$$('.archive-list a')).length >= 3, 'Archive: links to the classic app'); await shot('9-archive');
for (const t of ['today', 'lab', 'calendar', 'library', 'growth']) { await page.click(`.tab[data-s=${t}]`); await page.waitForTimeout(120); const sw = await page.evaluate(() => document.documentElement.scrollWidth); ok(sw <= 390, t + ': no sideways overflow mid-transition (' + sw + ')'); }
await page.goto('http://studio.test/studio/#reel=showreel-91-btnwiggle'); await page.waitForTimeout(1500); ok(/Button jumps|btnwiggle/i.test(await page.textContent('#sheet')) && await page.$('#sheet.on'), 'Notification link #reel=<name> opens that reel');
ok(!errors.length, 'page errors: ' + errors.join(' | '));
await b.close();
console.log(fails.length ? 'STUDIO APP: FAIL\n- ' + fails.join('\n- ') : 'STUDIO APP: PASS');
process.exit(fails.length ? 1 : 0);
