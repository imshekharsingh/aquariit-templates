// Create reel + Post date test (client ask, 11 Dec 2026): "+ New reel" per channel and a calendar for every reel's post date.
//   1. the default-date logic (templates/index.html REQ block): Web daily, Tech Mon/Wed/Fri, Turns Out Tue/Thu/Sat, taken days skipped;
//   2. the Worker: POST /api/reel-requests and /api/reel-schedule validate, store, and create ONE Feedback item in the exact text the probe forwards;
//   3. scripts/schedule-sync.mjs writes the overrides into captions.json and nothing else;
//   4. the Today page at 390 px with realistic data (cached journey, drafts, requests, overrides) loads with NO page errors, shows "+ New reel" and "Post date" in every channel block.
// Run: node scripts/qa/app-requests-test.mjs   (REQ_SHOT=path.png also saves the 390 px screenshot)
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8');
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const cut = (a, b) => { const i = html.indexOf(a), j = html.indexOf(b); if (i < 0 || j < 0) { console.log(`FAIL ${a} not found in templates/index.html`); process.exit(1); } return html.slice(i, j); };

// ---- 1. default date and form checks
const { rqNextFree, rqTaken, rqCheck, rqAdd } = new Function(cut('// REQ-START', '// REQ-END') + '; return { rqNextFree, rqTaken, rqCheck, rqAdd };')();
const dow = (d) => new Date(d + 'T00:00:00Z').getUTCDay();
const T = '2026-12-11';   // Friday
ok('Web: the next free day is tomorrow (daily)', rqNextFree('web', T, []) === '2026-12-12');
ok('Web: skips a taken day', rqNextFree('web', T, ['2026-12-12', '2026-12-13']) === '2026-12-14');
ok('Tech: next Mon/Wed/Fri after Friday is Monday', rqNextFree('tech', T, []) === '2026-12-14' && dow('2026-12-14') === 1);
ok('Tech: skips a taken Monday, lands on Wednesday', rqNextFree('tech', T, ['2026-12-14']) === '2026-12-16' && dow('2026-12-16') === 3);
ok('Turns Out: next Tue/Thu/Sat after Friday is Saturday', rqNextFree('c3', T, []) === '2026-12-12' && dow('2026-12-12') === 6);
ok('Turns Out: skips Saturday, then Tuesday', rqNextFree('c3', T, ['2026-12-12', '2026-12-15']) === '2026-12-17' && dow('2026-12-17') === 4);
ok('the default is never today or earlier', ['web', 'tech', 'c3'].every((c) => rqNextFree(c, T, []) > T));
ok('a long run of taken days still finds a day', rqNextFree('tech', T, Array.from({ length: 40 }, (_, i) => rqAdd(T, i + 1))) > rqAdd(T, 40));
const caps = { 'showreel-67-faq': { postOn: '2026-12-12', channel: 'web' }, 'showreel-tech-tap-pay': { postOn: '2026-12-14' }, 'showreel-c3-door': { postOn: '2026-12-12', channel: 'c3' }, 'showreel-pv-x': { postOn: '2026-12-13', sample: true }, 'showreel-old': {} };
const chName = (n) => /^showreel-tech-/.test(n) ? 'tech' : /^showreel-c3-/.test(n) ? 'c3' : 'web';
const tk = (c) => rqTaken(c, caps, [{ channel: c, postOn: '2026-12-19', state: 'open' }, { channel: c, postOn: '2026-12-20', state: 'done' }], [{ ch: c, day: '2026-12-15' }], chName).sort().join();
ok('taken days: captions of that channel, open requests, journey reels; not samples, not done requests', tk('web') === '2026-12-12,2026-12-15,2026-12-19' && tk('tech') === '2026-12-14,2026-12-15,2026-12-19' && tk('c3') === '2026-12-12,2026-12-15,2026-12-19');
ok('form check: ok / past / taken / bad time / no date', rqCheck('2026-12-12', '14:00', T, []) === '' && /passed/.test(rqCheck('2026-12-10', '14:00', T, [])) && /already planned/.test(rqCheck('2026-12-12', '14:00', T, ['2026-12-12'])) && /time/.test(rqCheck('2026-12-12', '25:00', T, [])) && /date/.test(rqCheck('', '14:00', T, [])));

// ---- 2. the Worker
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('REQUESTS TEST: Worker part skipped (no node:sqlite)'); }
if (DatabaseSync) {
  const { default: worker } = await import('../../src/worker.js');
  const sql = new DatabaseSync(':memory:');
  const stmt = (q) => { let x = []; const o = { bind(...v) { x = v; return o; }, async run() { const r = sql.prepare(q).run(...x); return { meta: { changes: Number(r.changes), last_row_id: Number(r.lastInsertRowid) } }; },
    async first() { return sql.prepare(q).get(...x) || null; }, async all() { return { results: sql.prepare(q).all(...x) }; } }; return o; };
  const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const y of l) await y.run(); } };
  const env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', STAGE_KEY: 'test-key', DB, ASSETS: { fetch: async () => new Response('{}') } }, ctx = { waitUntil() {} };
  const basic = { Authorization: 'Basic ' + Buffer.from('u:p').toString('base64') };
  const call = async (method, path, body, h = {}) => { const r = await worker.fetch(new Request('https://t' + path, { method, headers: { 'Content-Type': 'application/json', ...h }, body: body === undefined ? undefined : JSON.stringify(body) }), env, ctx); return { s: r.status, j: await r.json().catch(() => ({})) }; };
  const client = { ...basic, 'X-Requested-With': 'reel' }, day = (n) => new Date(Date.now() + 5.5 * 3600e3 + n * 864e5).toISOString().slice(0, 10), fb = () => sql.prepare('SELECT * FROM owner_feedback ORDER BY id').all();
  let r = await call('POST', '/api/reel-requests', { channel: 'tech', postOn: day(3), postAt: '14:00', note: 'why earbuds drop' });
  ok('a request without a sign-in is refused', r.s === 401);
  r = await call('POST', '/api/reel-requests', { channel: 'tech', postOn: day(3), postAt: '14:00' }, basic);
  ok('a request without the X-Requested-With header is refused', r.s === 403);
  r = await call('GET', '/api/reel-requests', undefined, basic);
  ok('empty list for a signed-in user', r.s === 200 && r.j.requests.length === 0);
  const on = day(3);
  r = await call('POST', '/api/reel-requests', { channel: 'tech', postOn: on, postAt: '14:00', note: '  why earbuds\n drop  ' }, client);
  ok('a valid request is stored', r.s === 200 && r.j.ok && r.j.id > 0 && r.j.feedback > 0);
  let f = fb();
  ok('exactly ONE Feedback item, in the exact text the probe forwards', f.length === 1 && f[0].body === `NEW REEL tech ${on} 14:00: why earbuds drop` && f[0].channel === 'tech' && f[0].state === 'new');
  r = await call('POST', '/api/reel-requests', { channel: 'c3', postOn: day(4), postAt: '09:30', note: '' }, client);
  ok('no topic: the text still has the fixed shape', r.s === 200 && fb()[1].body === `NEW REEL c3 ${day(4)} 09:30: (no topic given: pick one from the plan)`);
  r = await call('POST', '/api/reel-requests', { channel: 'tech', postOn: on, postAt: '15:00' }, client);
  ok('a second open request for the same channel and day is refused (409), no extra Feedback', r.s === 409 && fb().length === 2);
  const n0 = fb().length;
  for (const [name, b] of [['bad channel', { channel: 'app', postOn: day(5), postAt: '14:00' }], ['bad date', { channel: 'web', postOn: '2026-02-30', postAt: '14:00' }], ['past date', { channel: 'web', postOn: day(-1), postAt: '14:00' }],
    ['bad time', { channel: 'web', postOn: day(5), postAt: '24:00' }], ['no time', { channel: 'web', postOn: day(5) }], ['text date', { channel: 'web', postOn: 'tomorrow', postAt: '14:00' }]]) {
    r = await call('POST', '/api/reel-requests', b, client); ok(`validation: ${name} -> 400, nothing stored`, r.s === 400);
  }
  ok('invalid requests created no Feedback and no rows', fb().length === n0 && sql.prepare('SELECT COUNT(*) c FROM reel_requests').get().c === 2);
  r = await call('POST', '/api/reel-requests', { channel: 'web', postOn: day(5), postAt: '14:00', note: 'x'.repeat(900) }, client);
  ok('a long note is cut to 300 characters', r.s === 200 && sql.prepare('SELECT note FROM reel_requests WHERE id = ?').get(r.j.id).note.length === 300);
  r = await call('GET', '/api/reel-requests', undefined, basic);
  ok('list: newest first, fields id, channel, postOn, postAt, note, state, reel', r.j.requests.length === 3 && r.j.requests[0].channel === 'web' && Object.keys(r.j.requests[0]).sort().join() === 'channel,created,id,note,postAt,postOn,reel,state');
  const id = r.j.requests.find((q) => q.channel === 'tech').id;
  r = await call('POST', `/api/reel-requests/${id}`, { state: 'started', reel: 'showreel-tech-earbuds' }, client);
  ok('the client cannot mark a request started (STAGE_KEY only)', r.s === 403);
  r = await call('POST', `/api/reel-requests/${id}`, { state: 'started', reel: 'Bad Name!' }, { 'X-Stage-Key': 'test-key' });
  ok('a bad reel name is refused', r.s === 400);
  r = await call('POST', `/api/reel-requests/${id}`, { state: 'started', reel: 'showreel-tech-earbuds' }, { 'X-Stage-Key': 'test-key' });
  ok('STAGE_KEY marks it started with the reel name', r.s === 200 && sql.prepare('SELECT state, reel FROM reel_requests WHERE id = ?').get(id).reel === 'showreel-tech-earbuds');
  r = await call('POST', '/api/reel-requests/99999', { state: 'done' }, { Authorization: 'Bearer test-key' });
  ok('an unknown request id is 404 (session proxy Bearer form works)', r.s === 404);
  r = await call('POST', `/api/reel-requests/${id}`, { state: 'done' }, { 'X-Stage-Key': 'test-key' });
  r = await call('GET', '/api/reel-requests', undefined, { 'X-Stage-Key': 'test-key' });
  ok('done requests leave the list; STAGE_KEY can read it', r.s === 200 && r.j.requests.length === 2);
  r = await call('POST', '/api/reel-requests', { channel: 'tech', postOn: on, postAt: '14:00', note: 'again' }, client);
  ok('after done, the same day can be requested again', r.s === 200);
  // schedule overrides
  const before = fb().length;
  r = await call('POST', '/api/reel-schedule', { reel: 'showreel-tech-tap-pay', postOn: day(2), postAt: '16:30', channel: 'tech' }, client);
  f = fb();
  ok('a Post date change is stored and creates ONE Feedback `SCHEDULE <reel> <date> <time>`', r.s === 200 && f.length === before + 1 && f[f.length - 1].body === `SCHEDULE showreel-tech-tap-pay ${day(2)} 16:30` && f[f.length - 1].channel === 'tech');
  r = await call('POST', '/api/reel-schedule', { reel: 'showreel-tech-tap-pay', postOn: day(6), postAt: '08:05' }, client);
  r = await call('GET', '/api/reel-schedule', undefined, { 'X-Stage-Key': 'test-key' });
  ok('a second change replaces the first (one override per reel); STAGE_KEY reads it', r.s === 200 && r.j.schedule.length === 1 && r.j.schedule[0].postOn === day(6) && r.j.schedule[0].postAt === '08:05' && Object.keys(r.j.schedule[0]).sort().join() === 'postAt,postOn,reel,updated');
  ok('it is a new Feedback line each change (the owner chat sees every one)', fb().length === before + 2);
  for (const [name, b] of [['bad reel name', { reel: 'X y', postOn: day(2), postAt: '14:00' }], ['no reel', { postOn: day(2), postAt: '14:00' }], ['past date', { reel: 'showreel-web-1', postOn: day(-2), postAt: '14:00' }], ['bad time', { reel: 'showreel-web-1', postOn: day(2), postAt: '7pm' }]]) {
    r = await call('POST', '/api/reel-schedule', b, client); ok(`schedule validation: ${name} -> 400`, r.s === 400);
  }
  r = await call('POST', '/api/reel-schedule', { reel: 'showreel-web-1', postOn: day(2), postAt: '14:00' }, basic);
  ok('schedule without the X-Requested-With header is refused', r.s === 403);
  ok('invalid schedule changes stored nothing', sql.prepare('SELECT COUNT(*) c FROM reel_schedule').get().c === 1 && fb().length === before + 2);
  r = await call('GET', '/api/reel-schedule');
  ok('no sign-in: the schedule is not readable', r.s === 401);
  r = await call('POST', '/api/feedback', { text: 'hello' }, client);
  ok('the existing Feedback API still works beside it', r.s === 200);
}

// ---- 3. schedule-sync
const { applyOverrides } = await import('../../scripts/schedule-sync.mjs');
const capsTxt = readFileSync(new URL('../../templates/showreels/captions.json', import.meta.url), 'utf8'), real = Object.keys(JSON.parse(capsTxt)).find((n) => JSON.parse(capsTxt)[n].postOn && JSON.parse(capsTxt)[n].postAt);
const out = applyOverrides(capsTxt, [{ reel: real, postOn: '2031-01-02', postAt: '09:15' }, { reel: 'showreel-not-there', postOn: '2031-01-02', postAt: '09:15' }]);
const a = JSON.parse(capsTxt), b = JSON.parse(out.txt);
ok('schedule-sync changes postOn and postAt of the reel', b[real].postOn === '2031-01-02' && b[real].postAt === '09:15' && out.changed.length === 1);
ok('a reel not in captions.json is reported and skipped', out.missing.join() === 'showreel-not-there');
ok('nothing else in captions.json changes', Object.keys(a).every((n) => n === real || JSON.stringify(a[n]) === JSON.stringify(b[n])) && JSON.stringify({ ...a[real], postOn: 0, postAt: 0 }) === JSON.stringify({ ...b[real], postOn: 0, postAt: 0 }));
ok('the file keeps its exact format (only those two lines differ)', out.txt.split('\n').length === capsTxt.split('\n').length && out.txt.split('\n').filter((l, i) => l !== capsTxt.split('\n')[i]).length <= 2);
ok('idempotent: a second run changes nothing', applyOverrides(out.txt, [{ reel: real, postOn: '2031-01-02', postAt: '09:15' }]).changed.length === 0);

// ---- 4. the Today page at 390 px with realistic data
let chromium; try { ({ chromium } = (await import('node:module')).createRequire(import.meta.url)('playwright')); } catch { console.log('REQUESTS TEST: page part skipped (no playwright)'); }
if (chromium) {
  const NOW = Date.now(), IST = 5.5 * 3600e3, d = (n) => new Date(NOW + IST + n * 864e5).toISOString().slice(0, 10), today = d(0);
  const stages = (over = {}) => ({ built: { s: 'wait', t: '' }, render: { s: 'wait', t: '' }, checks: { s: 'wait', t: '' }, critic: { s: 'wait', t: '' }, ready: { s: 'wait', t: '' }, posted: { s: 'wait', t: '' }, ...over });
  const reels = [
    { name: 'showreel-67-faq-plan3', ch: 'web', day: d(1), slot: '14:00', title: 'The FAQ plan trick', stage: 'draft', stages: stages({ built: { s: 'done', t: 'Built' } }), state: null },
    { name: 'showreel-68-next', ch: 'web', day: d(2), slot: '14:00', title: 'Why your OTP never arrives', stage: null, stages: stages(), state: null },
    { name: 'showreel-tech-tap-pay', ch: 'tech', day: d(2), slot: '14:00', title: 'How a tap pays, in one code', stage: 'draft', stages: stages({ built: { s: 'done', t: 'Built' } }), state: null },
    { name: 'showreel-tech-phone-tilt', ch: 'tech', day: d(0), slot: '14:00', title: 'Why a phone tilts the screen', stage: 'render', stages: stages({ built: { s: 'done', t: 'Built' }, render: { s: 'done', t: 'Rendered' } }), state: null },
    { name: 'showreel-c3-stove-knobs', ch: 'c3', day: d(1), slot: '14:00', title: 'The stove knob that lied', stage: null, stages: stages(), state: null }];
  const journey = { now: new Date(NOW).toISOString(), today, github: 'ok', reels };
  const drafts = [{ reel: 'showreel-tech-tap-pay', n: 4, at: new Date(NOW - 36e5).toISOString(), grade: { score: '66/81', gut: 8, status: 'waiting' } }, { reel: 'showreel-67-faq-plan3', n: 2, at: new Date(NOW - 72e5).toISOString(), grade: { score: '60/81', gut: 6 } }];
  const capsMock = Object.fromEntries(reels.map((r) => [r.name, { channel: r.ch, postOn: r.day, postAt: r.slot, hidden: false, concept: r.title }]));
  const showreels = reels.map((r) => ({ name: r.name, video: `/reels/${r.name}.mp4?v=1`, cover: `/reels/${r.name}-cover.jpg?v=1`, play: `/reels/${r.name}.mp4?v=1` }));
  const requests = [{ id: 7, channel: 'tech', postOn: d(4), postAt: '14:00', note: 'why earbuds drop out', created: new Date(NOW).toISOString(), state: 'open', reel: null }, { id: 8, channel: 'c3', postOn: d(5), postAt: '14:00', note: '', created: new Date(NOW).toISOString(), state: 'started', reel: 'showreel-c3-door' }];
  const sent = [], browser = await chromium.launch(), ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, serviceWorkers: 'block' }), page = await ctx.newPage(), errors = [];
  page.on('pageerror', (e) => errors.push(e.message)); page.on('console', (m) => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errors.push('console: ' + m.text()); });
  await ctx.addInitScript((j) => { try { localStorage.setItem('studio-journey', JSON.stringify(j)); localStorage.setItem('studio-sched', JSON.stringify({ 'showreel-tech-tap-pay': { postOn: j.reels[2].day, postAt: '16:30' } })); } catch (e) {} }, journey);   // a cached journey, as on the phone (the 11 Dec blank-Today bug)
  const json = (route, o, s = 200) => route.fulfill({ status: s, contentType: 'application/json', body: JSON.stringify(o) });
  await page.route('**/*', async (route) => {
    const u = new URL(route.request().url()), p = u.pathname, m = route.request().method();
    if (p === '/' || p === '/index.html') return route.fulfill({ status: 200, contentType: 'text/html', body: html });
    if (p === '/showreels/captions.json') return json(route, capsMock);
    if (p === '/api/showreels') return json(route, { showreels });
    if (p === '/api/journey') return json(route, journey);
    if (p === '/api/drafts') return json(route, { drafts });
    if (p === '/api/reel-requests' && m === 'GET') return json(route, { requests });
    if (p === '/api/reel-schedule' && m === 'GET') return json(route, { schedule: [{ reel: 'showreel-tech-tap-pay', postOn: d(2), postAt: '16:30', updated: new Date(NOW).toISOString() }] });
    if (m === 'POST' && (p === '/api/reel-requests' || p === '/api/reel-schedule')) { sent.push({ p, h: route.request().headers()['x-requested-with'], b: JSON.parse(route.request().postData() || '{}') }); return json(route, { ok: true, id: 9, feedback: 1 }); }
    if (p === '/api/feedback' || p === '/api/asks' || p === '/api/stage' || p === '/api/refs' || p === '/api/tests' || p === '/api/cards') return json(route, p === '/api/stage' ? { rows: [] } : { feedback: [], asks: [], refs: [], tests: [], cards: [] });
    if (p.startsWith('/api/')) return json(route, {});
    return route.fulfill({ status: 404, body: '' });
  });
  await page.goto('https://app.test/'); await page.waitForTimeout(1500);
  const q = (s) => page.evaluate((x) => document.querySelectorAll(x).length, s);
  ok('realistic data: the page ran with no page errors', errors.length === 0);
  if (errors.length) console.log('  errors:', errors.slice(0, 5).join(' | '));
  ok('no "+ New reel" button (client, 17 Dec: not used)', await q('#wf-blocks [data-new], .wfnew') === 0);
  ok('Today: one compact card per reel (19 Dec 2026), the Post date lives on the reel page', await q('#wf-blocks .rc[data-reel]') === 5 && await q('#wf-blocks [data-pd]') === 0);
  ok('the override shows on the card (tap-pay at 16:30, not 14:00)', (await page.textContent('#wf-blocks .rc[data-reel="showreel-tech-tap-pay"]')).includes('16:30'));
  ok('requested reels not built yet are not shown on Today (release check, client 20 Dec 2026: nothing still being made shows)', await q('[data-req]') === 0);
  ok('no horizontal scroll at 390 px', await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
  ok('Coming days: one fold per day, in date order, each naming its channels (23 Dec 2026 revamp; was one fold per channel)', await page.evaluate(() => { const d = [...document.querySelectorAll('#wf-blocks > details.tch')].map((x) => x.dataset.day); return d.length > 0 && d.every((x, i) => !i || d[i - 1] < x) && [...document.querySelectorAll('#wf-blocks > details.tch')].every((x) => x.querySelectorAll('.tchl .chtag').length === x.querySelectorAll('.rc').length); }));
  ok('every reel is its own fold; only folds that need the client start open', await page.evaluate(() => [...document.querySelectorAll('#wf-blocks details.rc')].every((d) => d.open === !!d.dataset.need)));
  ok('a channel fold starts open only when something inside needs the client', await page.evaluate(() => [...document.querySelectorAll('#wf-blocks details.tch')].every((d) => d.open === !!d.querySelector('[data-need]'))));
  if (process.env.REQ_SHOT) { await page.evaluate(() => window.scrollTo(0, 0)); await page.screenshot({ path: process.env.REQ_SHOT.replace(/\.png$/, '-top.png') }); await page.evaluate(() => document.getElementById('wf-blocks').scrollIntoView()); await page.screenshot({ path: process.env.REQ_SHOT }); }
  await page.evaluate(() => document.querySelectorAll('#wf-blocks details').forEach((d) => { d.open = true; }));
  ok('Today\'s reels sit in ONE ordered list at the top (posting plan 20 Dec): phone-tilt is there, numbered, and not repeated in a fold', await page.evaluate(() => { const t = document.querySelector('#wf-blocks > #tonight'); return !!t && t.querySelectorAll('.rc[data-reel="showreel-tech-phone-tilt"]').length === 1 && document.querySelectorAll('#wf-blocks .rc[data-reel="showreel-tech-phone-tilt"]').length === 1 && /Today · post in this order/.test(t.textContent) && /1 ready/.test(t.textContent); }));
  ok('each day fold says how many are ready, never asks', await page.evaluate(() => [...document.querySelectorAll('#wf-blocks details.tch .tchc')].every((x) => /^\d+ (ready|held)/.test(x.textContent.trim()))));
  ok('tap targets are at least 44 px', await page.evaluate(() => [...document.querySelectorAll('#wf-blocks .tchs, #wf-blocks .rcb, #wf-blocks .rca, #wf-blocks .rco')].every((b) => b.getBoundingClientRect().height >= 43.5)));
  ok('no horizontal scroll with every fold open', await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
  // change a post date (on the reel page since 19 Dec 2026)
  for (const [reel, act] of [['showreel-tech-tap-pay', 'Open the reel'], ['showreel-tech-phone-tilt', 'Post it']]) {   // a waiting draft no longer asks (posting plan 20 Dec)
    const b = page.locator(`#wf-blocks .rc[data-reel="${reel}"] :is(.rca, .rco)`);
    const okText = (await b.count()) === 1 && (await b.textContent()).trim() === act;
    if (okText) { await b.click(); await page.waitForTimeout(700); }
    ok(`"${act}" on its card opens that reel's page`, okText && await page.evaluate((r) => { const p = document.getElementById('reel-page'); return !!p && p.offsetParent !== null && !!p.querySelector(`[data-pd="${r}"]`); }, reel));
    await page.goto('https://app.test/'); await page.waitForTimeout(1500);
  }
  await page.evaluate(() => document.querySelectorAll('#wf-blocks details').forEach((d) => { d.open = false; }));
  await page.click('#wf-blocks details.tch > .tchs'); await page.waitForTimeout(200);
  ok('tapping a day header opens it', await page.evaluate(() => document.querySelector('#wf-blocks details.tch').open));
  await page.evaluate(() => document.querySelectorAll('#wf-blocks details.tch').forEach((d) => { d.open = true; }));
  await page.click('#wf-blocks .rc[data-reel="showreel-68-next"] > .rcb'); await page.waitForTimeout(200);
  ok('tapping a reel line opens it: one button, no production steps (23 Dec 2026: the client sees finished reels only)', await page.evaluate(() => { const d = document.querySelector('#wf-blocks .rc[data-reel="showreel-68-next"]'); return d.open && d.querySelectorAll('.rcsteps li').length === 0 && d.querySelectorAll('.rca, .rco').length === 1; }));
  if (process.env.REQ_SHOT) { await page.evaluate(() => document.getElementById('wf-blocks').scrollIntoView()); await page.screenshot({ path: process.env.REQ_SHOT.replace(/\.png$/, '-open.png') }); }
  await page.click('#wf-blocks .rc[data-reel="showreel-68-next"] :is(.rca, .rco)'); await page.waitForTimeout(800);
  await page.click('#reel-page [data-pd="showreel-68-next"] .pdb'); await page.waitForSelector('.pdform');
  await page.fill('.pdform input[type=date]', d(6)); await page.fill('.pdform input[type=time]', '18:45'); await page.click('.pdform .btn:not(.g)'); await page.waitForTimeout(600);
  ok('Save posts the new Post date for that reel', sent.length === 1 && sent[0].p === '/api/reel-schedule' && sent[0].b.reel === 'showreel-68-next' && sent[0].b.postOn === d(6) && sent[0].b.postAt === '18:45' && sent[0].h === 'reel');
  ok('the reel page shows the new date and time at once', (await page.textContent('#reel-page [data-pd="showreel-68-next"]')).includes('18:45'));
  ok('the reel page has the Post date control', await q('#reel-page [data-pd]') === 1);
  ok('still no page errors after the taps', errors.length === 0);
  await browser.close();
}
console.log(bad ? `REQUESTS TEST: ${bad} FAILED` : 'REQUESTS TEST: all passed'); process.exit(bad ? 1 : 0);
