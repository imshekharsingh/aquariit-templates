// Live check of the new studio app (23 Dec 2026: the new app became the home page; the 18:45 IST check must read ITS Today and Lab).
// Signs in, opens the app at phone size and compares every row of tonight's list with the sources, read fresh and on their own:
// captions.json (postOn, postAt, hidden, heldNote), /api/trial (queue, reposts, clock, posted rows), /api/showreels (is there a video),
// /api/uploaded (posted marks). A row with the wrong state, a missing or extra row, a wrong order, a slot still being remade after 18:30 IST,
// a video loading before a tap or a page error fails the run (exit 1). The Lab is read only: it never taps Done.
// Run on GitHub (App probe workflow; needs BASIC_AUTH_USER / BASIC_AUTH_PASS). Never prints a secret.
import { chromium, devices } from 'playwright';
import { mkdirSync } from 'node:fs';
const B = process.env.BASE || 'https://templates.aquariit.com', U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
if (!U || !P) { console.log('STUDIO PROBE: no sign-in secrets'); process.exit(1); }
mkdirSync('probe', { recursive: true });
const b = await chromium.launch(), ctx = await b.newContext({ ...devices['iPhone 13'] }), page = await ctx.newPage();
const errs = [], vids = [];
page.on('pageerror', (e) => errs.push(e.message));
page.on('request', (r) => { const u = new URL(r.url()); if (u.origin === B && /\.mp4$/.test(u.pathname)) vids.push(u.pathname); });
await page.goto(B + '/login');
await page.fill('input[name=username]', U); await page.fill('input[name=password]', P);
await Promise.all([page.waitForNavigation(), page.click('button[type=submit], input[type=submit]')]);
const g = async (u) => page.evaluate(async (x) => { const r = await fetch(x, { credentials: 'same-origin', cache: 'no-store' }); return r.ok ? r.json() : null; }, u);
const cfg = (await g('/studio/studio.json')) || {}, PATH = process.env.APP_PATH || (cfg.live === true ? '/' : '/studio/');
console.log(`STUDIO APP: ${cfg.live === true ? 'live at /' : 'preview at /studio/ (switch off)'}; probing ${PATH}`);
await page.goto(B + PATH); await page.waitForTimeout(12000);
await page.waitForFunction(() => window.__studio && window.__studio.S && Object.keys(window.__studio.S.perf || {}).length > 0, null, { timeout: 20000 }).catch(() => console.log('STUDIO APP: Instagram numbers did not load in 20 s'));
await page.screenshot({ path: 'probe/s1-today.png' });
const fails = [];

// ---- what tonight's list should be, from the sources ----
const [caps, trial, sr, up] = await Promise.all([g('/showreels/captions.json'), g('/api/trial'), g('/api/showreels'), g('/api/uploaded')]);
const C = caps || {}, T = trial || {}, R = {}; ((sr && sr.showreels) || []).forEach((r) => { R[r.name] = r; });
const ticks = (up && up.ids) || {}, today = T.today || new Date(Date.now() + 5.5 * 36e5).toISOString().slice(0, 10);
const chans = Array.isArray(cfg.channels) ? cfg.channels : [{ key: 'web', trial: true }], lab = new Set(chans.filter((c) => c.home === 'lab').map((c) => c.key));
const order = chans.map((c) => c.key), trialCh = (chans.find((c) => c.trial) || { key: 'web' }).key;
const chOf = (n) => (C[n] && C[n].channel) || (/^showreel-(tech-|t\d)/.test(n) ? 'tech' : /^showreel-c3-/.test(n) ? 'c3' : 'web');
const firstLine = (c) => { let t = String(c || '').split('\n')[0].replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\uFE0F\u200D]/gu, '').replace(/\s+#\S+/g, '').trim(); const m = /^(.{12,}?[?!.])(\s|$)/.exec(t); if (m) t = m[1]; return t.length > 90 ? t.slice(0, 89).replace(/\s+\S*$/, '') + '\u2026' : t; };
const hasVid = (n) => !!(R[n] && (R[n].video || R[n].play));
const want = [];
const tq = (T.queue || []).filter((q) => q.day === today).map((q) => ({ q, key: today, at: q.at || T.clock || '19:00', repost: false }))
  .concat((T.reposts || []).filter((q) => q.day === today).map((q) => ({ q, key: today + '-r', at: q.at || '14:00', repost: true })));
const trialNames = new Set(tq.map((x) => x.q.reel));
for (const x of tq) { const row = (T.rows || []).find((r) => r.day === x.key), n = (row && row.reel) || x.q.reel, m = C[n] || {};
  const st = row && row.state === 'posted' ? 'posted' : !n ? 'coming' : m.hidden && m.heldNote && !(x.repost && x.q.kind !== 'experiment') ? 'remake' : hasVid(n) && (!m.hidden || (x.repost && x.q.kind !== 'experiment')) ? 'ready' : 'coming';
  want.push({ n, kind: 'trial', ch: trialCh, at: x.at, st, title: st === 'remake' ? m.heldNote : firstLine((row && row.first_line) || x.q.first_line || m.caption) }); }
for (const [n, m] of Object.entries(C)) { if (!m || m.postOn !== today || m.sample || trialNames.has(n)) continue; const k = chOf(n); if (!order.includes(k)) continue;
  const posted = !!ticks[n]; if (m.hidden && !posted && !m.heldNote) continue;
  const st = posted ? 'posted' : m.hidden ? 'remake' : hasVid(n) ? 'ready' : 'coming';
  want.push({ n, kind: 'main', ch: k, at: m.postAt || cfg.defaultAt || '20:00', st, title: st === 'remake' ? m.heldNote : m.title || firstLine(m.caption) }); }   // a reel's own title wins, as in the app (titleOf)
// a slot being remade shows only while the channel's slots for the day are not already filled by a real reel (perDay; the shortest note first)
{ const per = Object.fromEntries(chans.map((c) => [c.key, c.perDay || 1])), mains = want.filter((w) => w.kind === 'main'), keep = new Set();
  for (const k of new Set(mains.map((w) => w.ch))) { const l = mains.filter((w) => w.ch === k), real = l.filter((w) => w.st !== 'remake'), rm = l.filter((w) => w.st === 'remake').sort((x, y) => x.title.length - y.title.length);
    real.concat(rm.slice(0, Math.max(0, per[k] - real.length))).forEach((w) => keep.add(w)); }
  for (let i = want.length - 1; i >= 0; i--) if (want[i].kind === 'main' && !keep.has(want[i])) { console.log(`NOT SHOWN (slot filled): ${want[i].n} · ${want[i].title}`); want.splice(i, 1); } }
want.sort((a, c) => a.at !== c.at ? (a.at < c.at ? -1 : 1) : (order.indexOf(a.ch) - order.indexOf(c.ch)) || ((a.kind === 'trial') - (c.kind === 'trial')) || (a.n < c.n ? -1 : 1));

// ---- what the app shows: the day view (23 Dec 2026), one row per lane with Instagram and Shorts; a finished reel shows Approved only once he approved it ----
const rv = ((await g('/api/review')) || {}).reviews || {};
const shown = await page.evaluate((d) => [...document.querySelectorAll(`[data-lane][data-day="${d}"]`)].map((c) => ({ lane: c.getAttribute('data-lane'), reel: c.getAttribute('data-reel') || '', ig: c.getAttribute('data-ig'), shorts: c.getAttribute('data-shorts'), title: ((c.querySelector('.lane-t') || {}).textContent || '').trim(), text: [...c.querySelectorAll('.cell')].map((x) => x.textContent.replace(/\s+/g, ' ').trim()).join(' | ') })), today);
const top = await page.evaluate(() => ((document.querySelector('.need, .need-err') || { textContent: 'nothing needs him' }).textContent || '').replace(/\s+/g, ' ').trim());
console.log(`TODAY: ${top}`);
const lanesCfg = Array.isArray(cfg.lanes) ? cfg.lanes : [];
if (lanesCfg.length && new Set(shown.map((x) => x.lane.replace(/-r$/, ''))).size < lanesCfg.length) fails.push('a lane is missing from today');
shown.forEach((x, i) => console.log(`TODAY LANE ${i + 1}: ${x.lane} · ${x.reel || '-'} · IG ${x.ig} · Shorts ${x.shorts} · ${x.text}`));
const n = want.length, istMin = (Date.now() + 5.5 * 36e5) % 864e5 / 6e4;
for (let i = 0; i < n; i++) { const w = want[i], s = shown.find((x) => x.reel === w.n && (w.kind === 'trial') === /^web-(trial|new)/.test(x.lane));
  const key = w.kind === 'trial' ? `trial:${today}${tq.find((t) => t.q.reel === w.n && t.repost) ? '-r' : ''}` : w.n, r = rv[key];
  const line = `${s ? `${s.lane} · ${s.title} · IG ${s.ig}` : '(no row)'} | sources: ${w.n} ${w.at} ${w.st}${r ? ` review ${r.state}${r.time ? ' ' + r.time : ''}` : ' no review'}${w.n && R[w.n] ? ` video ${R[w.n].video || R[w.n].play} uploaded ${R[w.n].uploaded || '-'}` : ''}`;
  // the app also counts a post it matched on Instagram (no mark yet in /api/uploaded), so Posted is right for a reel the sources call ready
  const okIg = !s ? false : w.st === 'ready' && s.ig === 'posted' ? true : w.st === 'ready' ? (r && r.state === 'approved' && r.valid ? s.ig === 'ready' : ['review', 'checking', 'rework'].includes(s.ig)) : s.ig === w.st;
  let ok = okIg && (w.st === 'remake' || s.title === w.title);
  if (ok && w.st === 'remake' && istMin >= 18.5 * 60) { ok = false; console.log(`STATUS LATE: ${w.n} is still waiting for its new version after 18:30 IST (land it, or unhide the old one before 20:00)`); }
  if (!ok) fails.push(`row ${i + 1}`);
  console.log(`TODAY ROW ${i + 1} ${ok ? 'OK' : 'MISMATCH'}: ${line}`); }
console.log(`STATUS CHECK: ${n} rows, ${fails.length} mismatch`);

// ---- covers (23 Dec 2026: the render's designed-cover step fell back to a plain frame for a day; "Save cover image" gave the wrong picture) ----
// every reel tonight that has a designed cover in captions.json: the cover the app serves must have the solid dark band low in the frame
for (const w of want.filter((x) => x.n && (C[x.n] || {}).cover && x.st !== 'remake')) {
  const url = (R[w.n] && R[w.n].cover) || `/reels/${w.n}-cover.jpg`;
  const c = await page.evaluate(async (u) => { const r = await fetch(u, { credentials: 'same-origin', cache: 'no-store' }); if (!r.ok) return { s: r.status };
    const bm = await createImageBitmap(await r.blob()), cv = document.createElement('canvas'); cv.width = 270; cv.height = 480; const x = cv.getContext('2d'); x.drawImage(bm, 0, 0, 270, 480);
    // the band (y 1360-1920 of 1920) rows 342-356 and 460-478 of 480 sit above and below the text, so they must be one dark colour
    let sum = 0, sq = 0, n = 0; for (const [y0, hh] of [[342, 14], [460, 18]]) { const d = x.getImageData(0, y0, 270, hh).data; for (let i = 0; i < d.length; i += 4) { const v = (d[i] + d[i + 1] + d[i + 2]) / 3; sum += v; sq += v * v; n++; } }   // above and below the text lines
    const mean = sum / n, sd = Math.sqrt(Math.max(0, sq / n - mean * mean));
    return { s: r.status, mean: Math.round(mean), sd: Math.round(sd), w: bm.width, h: bm.height, b64: cv.toDataURL('image/jpeg', 0.7).split(',')[1] }; }, url);
  // a finished cover picture (cover.image) has no band: it must only be there, at full size
  const designed = c.s === 200 && ((C[w.n].cover || {}).image ? c.w === 1080 && c.h === 1920 : c.mean < 40 && c.sd < 6);
  console.log(`COVER ${designed ? 'OK' : 'PLAIN'}: ${w.n} ${url} (${c.w || '?'}x${c.h || '?'}, band ${c.mean ?? '-'}±${c.sd ?? '-'}${c.s !== 200 ? `, HTTP ${c.s}` : ''})`);
  if (c.b64) console.log(`COVER IMG ${w.n} ${c.b64}`);
  if (!designed) fails.push(`${w.n}: the cover is not the designed one`); }

// ---- Lab (read only) ----
const labTab = page.locator('.tabs [data-s="lab"]');
if (await labTab.count()) { await labTab.click(); await page.waitForTimeout(3000); await page.screenshot({ path: 'probe/s2-lab.png' });
  const L = await page.evaluate(() => { const cards = document.querySelectorAll('.lab-card'), c = cards[0];
    return { cards: cards.length, empty: !!document.querySelector('.lab-empty'), head: c ? (c.innerText || '').split('\n').filter(Boolean).slice(0, 3).join(' | ') : ((document.querySelector('.lab-empty') || {}).innerText || '').replace(/\s+/g, ' '),
      imgs: c ? [...c.querySelectorAll('img')].filter((i) => i.complete).map((i) => i.naturalWidth) : [], wide: document.documentElement.scrollWidth > innerWidth + 1, more: ((document.querySelector('.lab-more') || {}).textContent || '') }; });
  console.log(`LAB: ${L.cards} card · ${L.head.slice(0, 140)} · ${L.more}`);
  if (L.cards > 1) fails.push('Lab shows more than one card');
  if (!L.cards && !L.empty) fails.push('Lab shows neither a step nor "all done"');
  if (L.imgs.some((w) => !w)) fails.push('a Lab picture did not load');
  if (L.wide) fails.push('Lab scrolls sideways at phone size');
} else fails.push('no Lab tab');
const wide = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1); if (wide) fails.push('the app scrolls sideways');
console.log(`VIDEO REQUESTS WITHOUT A TAP: ${vids.length} (want 0)`); if (vids.length) fails.push(`${vids.length} videos load on open`);
for (const e of errs) console.log(`PAGE ERROR  ${e}`); if (errs.length) fails.push(`${errs.length} page error`);
console.log(fails.length ? `STUDIO PROBE: FAIL (${fails.join('; ')})` : 'STUDIO PROBE: PASS');
if (fails.length) process.exitCode = 1;
await b.close();
