// App live probe (owner, 27 Nov 2026: "posts do not load" on the phone while the server answers): signs in to the live app, opens it at phone
// size, and prints every request with its status and time, page errors, what the reel list and the board show after 25 s, and screenshots.
// Run on GitHub (App probe workflow; needs BASIC_AUTH_USER / BASIC_AUTH_PASS). Never prints a secret.
import { chromium, devices } from 'playwright';
import { mkdirSync } from 'node:fs';
const B = process.env.BASE || 'https://templates.aquariit.com', U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
if (!U || !P) { console.log('PROBE: no sign-in secrets'); process.exit(1); }
mkdirSync('probe', { recursive: true });
const b = await chromium.launch();
const ctx = await b.newContext({ ...devices['iPhone 13'] });
const page = await ctx.newPage();
const log = [], t0 = Date.now(), open = new Map();
page.on('request', (r) => { if (new URL(r.url()).origin === B) open.set(r, Date.now()); });
page.on('requestfinished', async (r) => { const s = open.get(r); open.delete(r); const res = await r.response(); log.push(`${String(Date.now() - s).padStart(6)} ms  ${res ? res.status() : '---'}  ${r.method()} ${new URL(r.url()).pathname}`); });
page.on('requestfailed', (r) => { open.delete(r); log.push(`FAILED  ${r.method()} ${new URL(r.url()).pathname}  ${r.failure() && r.failure().errorText}`); });
page.on('pageerror', (e) => log.push(`PAGE ERROR  ${e.message}  ${(e.stack || '').split('\n')[1] || ''}`));
page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') log.push(`CONSOLE ${m.type()}  ${m.text().slice(0, 200)}`); });
await page.goto(B + '/login');
await page.fill('input[name=username]', U); await page.fill('input[name=password]', P);
await Promise.all([page.waitForNavigation(), page.click('button[type=submit], input[type=submit]')]);
// 23 Dec 2026: the new studio app is the home page (templates/studio/studio.json live); this probe checks the classic app, which stays at /classic/
if (!/\/classic\//.test(page.url())) await page.goto(B + '/classic/');
const shot = async (n) => page.screenshot({ path: `probe/${n}.png` });
await page.waitForTimeout(25000); await shot('1-today');
const txt = async (sel) => ((await page.$(sel)) ? (await page.textContent(sel)).replace(/\s+/g, ' ').trim().slice(0, 300) : '(missing)');
console.log('TODAY BOARD:', await txt('#s-today'));
// 21 Dec 2026 ("Where are web trials?"): what /api/trial answers, and how the trial shows on Today
try { const tr = await page.evaluate(async () => { const r = await fetch('/api/trial', { credentials: 'same-origin', cache: 'no-store' }); let j = null; try { j = await r.json(); } catch (e) {} return { s: r.status, j }; });
  const q = tr.j && (tr.j.queue || []).find((x) => x.day === tr.j.today);
  console.log('TRIAL API:', 'HTTP ' + tr.s, '| today=' + (tr.j && tr.j.today), '| reel=' + (q ? q.reel : '(none)'), '| rows=' + (tr.j && tr.j.rows ? tr.j.rows.length : '?'), '| dbError=' + ((tr.j && tr.j.dbError) || '-'), tr.j && tr.j.error ? '| error=' + tr.j.error : '');
  console.log('TRIAL ON TODAY:', await page.evaluate(() => [...document.querySelectorAll('#tonight .rc')].map((c) => ((c.querySelector('.chtag') || {}).textContent || '?') + ' / ' + ((c.querySelector('.tmark') || {}).textContent || '-')).join(' | ')));
  console.log('TRIAL SECTION:', await txt('#trial')); } catch (e) { console.log('TRIAL PROBE ERROR', e.message); }
// 23 Dec 2026 (client 22 Dec: two winner reposts a week beside the daily trial): the plan's reposts and every Repost row the app draws (Today + coming days)
try { const rp = await page.evaluate(async () => { const j = await (await fetch('/api/trial', { credentials: 'same-origin', cache: 'no-store' })).json();
    document.querySelectorAll('details').forEach((d) => { d.open = true; });
    const rows = [...document.querySelectorAll('.rc')].filter((c) => /^Repost/.test(((c.querySelector('.rct') || {}).textContent || ''))).map((c) => [(c.querySelector('.rct') || {}).textContent, (c.querySelector('.rch') || {}).textContent, (c.querySelector('.tmark') || {}).textContent, c.closest('#tonight') ? 'in Today list' : 'in coming days'].join(' / '));
    return { plan: (j.reposts || []).map((q) => q.day + ' ' + q.at + ' ' + q.reel).join(' | '), rows: rows.join(' | ') || '(none)' }; });
  console.log('REPOSTS PLAN:', rp.plan || '(none)'); console.log('REPOSTS ROWS:', rp.rows);
  const el = await page.$('.rc.rc-trial'); if (el) await page.screenshot({ path: 'probe/repost-rows.png', fullPage: true }); } catch (e) { console.log('REPOST PROBE ERROR', e.message); }
// 22 Dec 2026 (client: "I have done nothing yet" but the trial showed Posted): where a Posted mark for today's reels comes from
try { const why = await page.evaluate(async () => { const g = async (u) => { const r = await fetch(u, { credentials: 'same-origin', cache: 'no-store' }); return r.ok ? r.json() : { error: r.status }; };
    const [up, tr, jr] = await Promise.all([g('/api/uploaded'), g('/api/trial'), g('/api/journey')]); const today = tr.today || jr.today;
    const names = (jr.reels || []).filter((x) => x.day === today).map((x) => x.name);
    return { today, uploaded: Object.entries((up && (up.ids || up)) || {}).filter(([k]) => names.includes(k) || /87|86|5g|hydro/.test(k)), trialRow: (tr.rows || []).filter((r) => r.day === today),
      journey: (jr.reels || []).filter((x) => x.day === today).map((x) => ({ n: x.name, state: x.state && x.state.k, held: x.held, posted: x.stages && x.stages.posted })) }; });
  console.log('POSTED WHY:', JSON.stringify(why)); } catch (e) { console.log('POSTED WHY ERROR', e.message); }
// 22 Dec 2026: each of today's rows as the client sees it, with the video file the app would play (its upload time is in ?v=)
try { const rows = await page.evaluate(async () => { const sr = await (await fetch('/api/showreels', { credentials: 'same-origin', cache: 'no-store' })).json();
    return [...document.querySelectorAll('#tonight .rc')].map((c) => { const n = c.dataset.reel, x = (sr.showreels || []).find((y) => y.name === n) || {};
      return (c.querySelector('.rct') || {}).textContent + ' | ' + (c.querySelector('.rch') || {}).textContent + ' | ' + n + ' | video ' + (x.video || '-') + ' | uploaded ' + (x.uploaded || '-'); }); });
  rows.forEach((r, i) => console.log(`TODAY ROW ${i + 1}: ${r}`)); } catch (e) { console.log('TODAY ROWS ERROR', e.message); }
// 22 Dec 2026: the coming-days folds too (each channel fold, each reel row with its day line and video)
try { const rows = await page.evaluate(async () => { const sr = await (await fetch('/api/showreels', { credentials: 'same-origin', cache: 'no-store' })).json();
    return [...document.querySelectorAll('#wf-blocks .tch')].flatMap((f) => { const lab = ((f.querySelector('.tchs') || {}).textContent || '').trim();
      return [...f.querySelectorAll('.rc')].map((c) => { const n = c.dataset.reel, x = (sr.showreels || []).find((y) => y.name === n) || {};
        return lab + ' | ' + ((c.querySelector('.rct') || {}).textContent || '').slice(0, 60) + ' | ' + ((c.querySelector('.rch') || {}).textContent || '') + ' | ' + n + ' | video ' + (x.video || '-') + ' | uploaded ' + (x.uploaded || '-'); }); }); });
  rows.forEach((r, i) => console.log(`COMING ROW ${i + 1}: ${r}`)); if (!rows.length) console.log('COMING ROW: none'); } catch (e) { console.log('COMING ROWS ERROR', e.message); }
// 23 Dec 2026 (client: "revamp app with more organised approach"; the repeated fault was rows whose status did not match reality): every row the app
// shows is compared with the sources: the posting list (captions.json, read fresh), the status store (journey) and the posted marks. A mismatch fails the probe.
try { console.log('LAST POSTS:', await txt('#t-perf')); } catch (e) { console.log('LAST POSTS ERROR', e.message); }
let mism = 0;
try { const res = await page.evaluate(async () => { const g = async (u) => { const r = await fetch(u, { credentials: 'same-origin', cache: 'no-store' }); return r.ok ? r.json() : null; };
    const caps = (await g('/showreels/captions.json')) || {}, j = (await g('/api/journey')) || {}, sr = ((await g('/api/showreels')) || {}).showreels || [], out = [];
    const shown = new Set();
    for (const c of document.querySelectorAll('#wf-blocks .rc[data-reel]')) { const n = c.dataset.reel; shown.add(n);
      const k = (/\brc-(\w+)/.exec(c.className) || [])[1], st = k === 'you' || k === 'plan' ? 'ready' : k, trial = /trial/i.test((c.querySelector('.chtag') || {}).textContent || '');
      const m = caps[n] || {}, r = (j.reels || []).find((x) => x.name === n), posted = !!(r && (r.state && r.state.k === 'posted' || r.stages && r.stages.posted && r.stages.posted.s === 'done'));
      const vid = sr.some((x) => x.name === n && (x.video || x.play));
      let want = posted ? 'done' : m.hidden ? 'held' : vid ? 'ready' : 'held';
      if (trial && st === 'done') want = 'done';   // a trial's post mark lives in the trial store, not the journey
      const late = Date.now() + 5.5 * 36e5 >= Date.parse((j.today || '') + 'T18:30:00Z') && r && r.day === j.today;
      if (m.hidden && m.heldNote && late) { out.push({ n, st: 'still waiting for its new version', want: 'ready by 18:45 (new version, or unhide the old one)', ok: false }); continue; }   // 23 Dec 2026
      out.push({ n, st, want, ok: st === want || (st === 'work' && want === 'ready') }); }
    for (const [n, m] of Object.entries(caps)) { if (!m || m.hidden || m.sample || !m.postOn || m.postOn < (j.today || '') || shown.has(n)) continue;
      if (sr.some((x) => x.name === n && (x.video || x.play))) out.push({ n, st: 'missing', want: 'ready', ok: false }); }
    return out; });
  for (const x of res) { if (!x.ok) mism++; console.log(`STATUS ${x.ok ? 'OK' : 'MISMATCH'}: ${x.n} shows ${x.st}, sources say ${x.want}`); }
  console.log(`STATUS CHECK: ${res.length} rows, ${mism} mismatch`);
  const leak = await page.evaluate(async () => { const caps = await (await fetch('/showreels/captions.json', { credentials: 'same-origin', cache: 'no-store' })).json();
    return [...document.querySelectorAll('#s-chan [data-name], #s-chan [data-reel]')].map((x) => x.dataset.name || x.dataset.reel).filter((n) => caps[n] && caps[n].hidden); });
  for (const n of leak) { mism++; console.log(`STATUS MISMATCH: hidden reel ${n} is listed on a channel page`); } } catch (e) { mism++; console.log('STATUS CHECK ERROR', e.message); }
// 28 Nov 2026: the journey's stages for today's reels, so a Ready box that stays empty says which stage holds it (no secrets in this output)
try { const jr = await page.evaluate(async () => { const r = await fetch('/api/journey', { credentials: 'same-origin' }); return r.ok ? r.json() : { error: r.status }; });
  console.log('JOURNEY:', jr.error ? 'HTTP ' + jr.error : 'github=' + jr.github + ' warn=' + JSON.stringify(jr.warn || []));
  for (const x of (jr.reels || []).filter((y) => y.day === jr.today)) console.log('JOURNEY REEL:', x.name, ['render', 'checks', 'critic', 'ready'].map((k) => k + '=' + (x.stages[k].s + ' ' + x.stages[k].t)).join(' | ').slice(0, 400)); } catch (e) { console.log('JOURNEY: not read', String(e).slice(0, 80)); }
for (const ch of ['web', 'tech', 'c3']) {
  await page.evaluate(() => { const b = document.getElementById('t-all'); if (b) b.click(); });
  await page.waitForTimeout(500);
  const t = await page.$(`.tab[data-ch=${ch}]`); if (t) await t.click(); await page.waitForTimeout(3000); await shot(`2-reels-${ch}`);
  const rt = await txt('#t-ready'), other = { web: '@webin20sec', tech: '@techin20sec', c3: '@itturns.out' };
  for (const [k, n] of Object.entries(other)) if (k !== ch && rt.includes(n)) log.push(`PAGE ERROR  tab ${ch}: Ready to post names ${n}`);
  console.log(`REELS ${ch}: tabs=`, await txt('.tabs'), '| ready=', await txt('#t-ready'), '| list=', await txt('#list'));
}
const heavy = log.filter((l) => /\.mp4|\/api\/refs\/\d+\/file/.test(l)).length;   // counted before the board step: Open reel opens a reel page, which loads its video on purpose
// the Today board (task 21, owner chat 27 Nov 2026): each card's button is judged by what it says it does.
//   "Open to post" -> that channel's reels tab, its Ready box naming only that channel; "Open reel" -> that reel's own page, of that channel.
const NAMES = { web: '@webin20sec', tech: '@techin20sec', c3: '@itturns.out' };
for (const ch of ['tech', 'web', 'c3']) {
  await page.evaluate(() => { const b = [...document.querySelectorAll('.bnav button, nav button')].find((x) => /today/i.test(x.textContent || '')); if (b) b.click(); });
  await page.waitForTimeout(800);
  const btn = await page.evaluate((c) => { const card = [...document.querySelectorAll('.bcard')].find((x) => x.querySelector('.dot.d-' + c)); const b = card && card.querySelector('.bopen'); if (!b || b.hidden) return null; const t = b.textContent.trim(); b.click(); return t; }, ch);
  await page.waitForTimeout(1500); await shot(`3-board-${ch}`);
  if (!btn) { console.log(`OPEN FROM BOARD ${ch}: no button (nothing to open yet)`); continue; }
  const vis = async (sel) => page.evaluate((q) => { const e = document.querySelector(q); return !!e && !e.hidden && e.offsetParent !== null; }, sel);
  if (/open to post/i.test(btn)) {
    const onTab = await vis('#s-chan'), sel = await page.evaluate(() => { const t = document.querySelector('.tab[aria-selected="true"], .tab.on'); return t ? t.getAttribute('data-ch') : null; }), rt = await txt('#t-ready');
    const wrong = Object.entries(NAMES).filter(([k, n]) => k !== ch && rt.includes(n)).map(([, n]) => n);
    console.log(`OPEN FROM BOARD ${ch}: "${btn}" -> reels tab ${onTab ? 'open' : 'NOT open'}, selected ${sel || '?'}, ready=${rt.slice(0, 80)}`);
    if (!onTab) log.push(`PAGE ERROR  Open to post ${ch}: the reels tab did not open`);
    if (sel && sel !== ch) log.push(`PAGE ERROR  Open to post ${ch}: the ${sel} tab is selected`);
    if (wrong.length) log.push(`PAGE ERROR  Open to post ${ch}: Ready to post names ${wrong.join(', ')}`);
  } else if (/open reel/i.test(btn)) {
    const onReel = await vis('#s-reel'), head = await txt('#reel-page .rhead');
    console.log(`OPEN FROM BOARD ${ch}: "${btn}" -> reel page ${onReel ? 'open' : 'NOT open'}, ${head}`);
    if (!onReel) log.push(`PAGE ERROR  Open reel ${ch}: the reel page did not open`);
    else if (!head.includes(NAMES[ch])) log.push(`PAGE ERROR  Open reel ${ch}: the page is for ${head}`);
  } else console.log(`OPEN FROM BOARD ${ch}: button "${btn}" (not judged)`);
}
// Lab (23 Dec 2026): read only, never taps Done (that would tell the studio the client did it)
{ const lb = page.locator('.bnav [data-sec="lab"]');
  if (await lb.count()) { await lb.click(); await page.waitForTimeout(2500); await shot('9-lab');
    const L = await page.evaluate(() => { const c = document.querySelector('#lab-now .labcard'); return { cards: document.querySelectorAll('#lab-now .labcard').length, head: c ? c.innerText.split('\n').slice(0, 3).join(' | ') : (document.querySelector('#lab-now') || {}).innerText || '', imgs: c ? [...c.querySelectorAll('img')].map((i) => i.naturalWidth) : [], wide: document.documentElement.scrollWidth > innerWidth + 1, badge: (document.querySelector('#lab-n') || {}).textContent || '', next: ((document.querySelector('#lab-next') || {}).innerText || '').slice(0, 90) }; });
    console.log(`LAB: ${L.cards} card · ${L.head.slice(0, 120)} · badge ${L.badge || '-'} · ${L.next}`);
    if (L.cards > 1) log.push('PAGE ERROR  Lab shows more than one task');
    if (L.imgs.some((w) => !w)) log.push('PAGE ERROR  Lab picture did not load');
    if (L.wide) log.push('PAGE ERROR  Lab scrolls sideways at phone size');
  } else console.log('LAB: no Lab tab'); }
const perr = log.filter((l) => l.startsWith('PAGE ERROR')).length;
console.log(`VIDEO REQUESTS WITHOUT A TAP: ${heavy} (want 0)`);
console.log(heavy ? 'APP PROBE: FAIL (videos load on open)' : perr ? `APP PROBE: FAIL (${perr} page error)` : mism ? `APP PROBE: FAIL (${mism} row status mismatch)` : 'APP PROBE: PASS');
if (mism) process.exitCode = 1;   // a red run in Actions when a row's status is wrong   // one verdict, after every step
console.log('STILL OPEN after the run:'); for (const [r, s] of open) console.log(`  ${Date.now() - s} ms  ${r.method()} ${new URL(r.url()).pathname}`);
console.log('REQUESTS AND ERRORS:'); for (const l of log) console.log('  ' + l);
await b.close();
