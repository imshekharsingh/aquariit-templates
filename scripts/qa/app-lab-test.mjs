// Lab test (client 23 Dec 2026: "create one section altogether, and you can call it lab, where you give me one thing to follow. I do that,
// I acknowledge. Then you move to the next piece and ask me to do it"; "Lab should be a separate section altogether").
//   1. the Worker: POST /api/lab stores Done (with an answer) and Undo in D1 lab_state, GET returns { state }, a retried Done is one Done,
//      each tap starts app-verdict.yml cmd=lab with "LAB DONE <id>: <answer>" / "LAB UNDO <id>" (so it reaches the studio)
//   2. templates/lab/lab.json is valid: unique ids, known channels, files exist
//   3. the app at 390 px: a Lab tab of its own; ONE task (title, steps, copy, file, answer box); Done needs the answer; the next task appears;
//      the finished one sits under Done with Undo, and Undo brings it back
// Run: node scripts/qa/app-lab-test.mjs
import { readFileSync, existsSync } from 'node:fs';
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const lab = JSON.parse(readFileSync(new URL('../../templates/lab/lab.json', import.meta.url), 'utf8'));
const ids = lab.tasks.map((t) => t.id);
ok('lab.json: every task has a unique id, a known channel and a title', new Set(ids).size === ids.length && lab.tasks.every((t) => /^[a-z0-9][a-z0-9-]{1,60}$/.test(t.id) && lab.channels[t.channel] && t.title));
ok('lab.json: web never appears (Lab is for the other channels)', !lab.channels.web && lab.tasks.every((t) => t.channel !== 'web'));
ok('lab.json: every file it offers exists in templates/', lab.tasks.every((t) => (t.files || []).every((f) => existsSync(new URL('../../templates' + f.url, import.meta.url)))));
const { labWake } = await import('../../src/worker.js');
// the page part runs on a fixed order (held tasks first: they include an answer task and a picture task), so data changes in lab.json never break it
const PG = { ...lab, tasks: [...(lab.held || []), ...lab.tasks] };
ok('lab.json: held tasks are valid too, and no id is both held and live', (lab.held || []).every((t) => /^[a-z0-9][a-z0-9-]{1,60}$/.test(t.id) && lab.channels[t.channel] && t.title) && new Set(PG.tasks.map((t) => t.id)).size === PG.tasks.length);
{ const c = []; await labWake({ GH_WAKE_TOKEN: 'k' }, 'LAB DONE sheet-ig-account: fixthesheet', async (u, o) => { c.push({ u, b: JSON.parse(o.body) }); return { status: 204 }; });
  ok('a Done starts app-verdict.yml with cmd=lab and the text', c.length === 1 && /app-verdict\.yml\/dispatches$/.test(c[0].u) && c[0].b.inputs.cmd === 'lab' && c[0].b.inputs.text === 'LAB DONE sheet-ig-account: fixthesheet');
  ok('no key = no wake (the Done is still stored)', labWake({}, 'LAB DONE x', async () => ({ status: 204 })) === null); }
{ const src = readFileSync(new URL('../../.github/workflows/app-verdict.yml', import.meta.url), 'utf8');
  ok('app-verdict.yml takes cmd=lab, and each Lab tap is its own run (a queued one is never dropped)', /options: \[[^\]]*\blab\b/.test(src) && /inputs\.cmd == 'lab' && github\.run_id/.test(src)); }
let DatabaseSync; try { ({ DatabaseSync } = await import('node:sqlite')); } catch { console.log('LAB TEST: worker part skipped (no node:sqlite)'); }
if (DatabaseSync) {
  const sql = new DatabaseSync(':memory:');
  const stmt = (q) => { const st = { a: [], bind(...a) { st.a = a; return st; }, async run() { const r = sql.prepare(q).run(...st.a); return { meta: { changes: r.changes, last_row_id: Number(r.lastInsertRowid) } }; }, async first() { return sql.prepare(q).get(...st.a) || null; }, async all() { return { results: sql.prepare(q).all(...st.a) }; } }; return st; };
  const DB = { exec: async (q) => { sql.exec(q); }, prepare: stmt, batch: async (l) => { for (const y of l) await y.run(); } };
  const worker = (await import('../../src/worker.js')).default, env = { BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'p', DB, ASSETS: { fetch: async () => new Response('{}') } }, waits = [], ctx = { waitUntil(p) { waits.push(p); } };
  const lg = await worker.fetch(new Request('https://t/login', { method: 'POST', body: new URLSearchParams({ username: 'u', password: 'p' }) }), env, ctx);
  const cookie = (lg.headers.get('Set-Cookie') || '').split(';')[0];
  const post = async (b) => { const r = await worker.fetch(new Request('https://t/api/lab', { method: 'POST', headers: { Cookie: cookie, 'Content-Type': 'application/json', 'X-Requested-With': 'reel' }, body: JSON.stringify(b) }), env, ctx); return { s: r.status, j: await r.json() }; };
  const get = async () => (await (await worker.fetch(new Request('https://t/api/lab', { headers: { Cookie: cookie } }), env, ctx)).json()).state;
  ok('Done with an answer is stored and read back', (await post({ id: 'sheet-ig-account', answer: ' fixthesheet ' })).s === 200 && (await get())['sheet-ig-account'].answer === 'fixthesheet');
  ok('a retried Done is the same Done', (await post({ id: 'sheet-ig-account', answer: 'x' })).j.repeat === true && (await get())['sheet-ig-account'].answer === 'fixthesheet');
  ok('Undo clears it', (await post({ id: 'sheet-ig-account', undo: true })).s === 200 && !(await get())['sheet-ig-account']);
  ok('a bad id is refused', (await post({ id: '../x' })).s === 400);
  { const v = await worker.fetch(new Request('https://t/api/lab', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Requested-With': 'reel' }, body: JSON.stringify({ id: 'sheet-ig-pro' }) }), env, ctx);
    ok('a visitor cannot mark anything done', v.status >= 400 && !(await get())['sheet-ig-pro']); }
}
let chromium; try { ({ chromium } = (await import('node:module')).createRequire(import.meta.url)('playwright')); } catch { console.log('LAB TEST: page part skipped (no playwright)'); console.log(bad ? `LAB TEST: ${bad} FAILED` : 'LAB TEST: PASS'); process.exit(bad ? 1 : 0); }
const html = readFileSync(new URL('../../templates/index.html', import.meta.url), 'utf8'), png = readFileSync(new URL('../../templates/lab/fix-the-sheet-profile.png', import.meta.url));
const state = {}, posts = [];
const browser = await chromium.launch(), page = await (await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: process.env.LAB_SHOT ? 2 : 1, serviceWorkers: 'block' })).newPage(), errors = [];
page.on('pageerror', (e) => errors.push(e.message + ' @ ' + String(e.stack).split('\n').slice(1, 3).join(' ')));
await page.route('**/*', async (route) => { const u = new URL(route.request().url()), p = u.pathname, m = route.request().method(), json = (o) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(o) });
  if (p === '/' || p === '/index.html') return route.fulfill({ status: 200, contentType: 'text/html', body: html });
  if (p === '/lab/lab.json') return json(PG);
  if (p.startsWith('/lab/')) return route.fulfill({ status: 200, contentType: 'image/png', body: png });
  if (p === '/api/lab' && m === 'POST') { const b = JSON.parse(route.request().postData()); posts.push(b); if (b.undo) delete state[b.id]; else state[b.id] = { done_at: new Date().toISOString(), answer: b.answer || null }; return json({ ok: true }); }
  if (p === '/api/lab') return json({ state });
  if (p === '/api/journey') { const t = new Date(Date.now() + 5.5 * 36e5).toISOString().slice(0, 10); return json({ now: new Date().toISOString(), today: t, github: 'ok', reels: [] }); }
  if (p.startsWith('/api/')) return json({});
  if (p.endsWith('.json')) return json({});
  return route.fulfill({ status: 404, body: '' }); });
await page.goto('https://app.test/'); await page.waitForTimeout(1500);
ok('the bottom bar has a Lab tab of its own (4 tabs), with a badge when a task waits', await page.locator('.bnav [data-sec="lab"]').count() === 1 && await page.locator('.bnav button').count() === 4 && !(await page.locator('#lab-n').isHidden()));
await page.click('.bnav [data-sec="lab"]'); await page.waitForTimeout(600);
const shot = async (n) => { if (process.env.LAB_SHOT) await page.screenshot({ path: `${process.env.LAB_SHOT}/${n}.png`, fullPage: true }); };
ok('Lab is a full screen: Today is hidden, the Lab section shows', await page.isVisible('#s-lab') && await page.isHidden('#s-today'));
ok('exactly ONE task card, the first in the file, with its channel, steps and a Copy button', await page.locator('#lab-now .labcard').count() === 1 && await page.getAttribute('#lab-now .labcard', 'data-lab') === PG.tasks[0].id && (await page.textContent('#lab-now .labk')).includes(PG.channels[PG.tasks[0].channel].name) && await page.locator('#lab-now .labsteps li').count() >= 1 && await page.locator('#lab-now .labcp button').count() >= 1);
ok('Done waits for the answer when the task asks one', await page.isDisabled('#lab-now .labgo'));
await shot('1-task');
await page.fill('#lab-now .labask', 'fixthesheet'); await page.click('#lab-now .labgo'); await page.waitForTimeout(500);
ok('Done sends the id and the answer, and the NEXT task appears', posts.length === 1 && posts[0].id === PG.tasks[0].id && posts[0].answer === 'fixthesheet' && await page.getAttribute('#lab-now .labcard', 'data-lab') === PG.tasks[1].id);
ok('the finished task folds away under Done, with its answer and Undo', await page.isVisible('#lab-done') && /fixthesheet/.test(await page.textContent('#lab-done-list')) && await page.locator('#lab-done-list .labrow button').count() === 1);
const PIC = PG.tasks.findIndex((t) => t.files && t.files.length), PF = PG.tasks[PIC].files[0].url.replace(/[.]/g, '[.]');
for (const t of PG.tasks.slice(1, PIC)) { if (t.ask) await page.fill('#lab-now .labask', 'x'); await page.click('#lab-now .labgo'); await page.waitForTimeout(400); }
ok('a picture task shows the picture and a Save link for it', await page.getAttribute('#lab-now .labcard', 'data-lab') === PG.tasks[PIC].id && await page.locator('#lab-now .labimg').count() === 1 && new RegExp(PF + '$').test(await page.getAttribute('#lab-now .labcp a[download]', 'href')));
await page.evaluate(() => { document.getElementById('lab-done').open = true; });
await page.locator(`#lab-done-list [data-lab-done="${PG.tasks[0].id}"] button`).click(); await page.waitForTimeout(500);
ok('Undo brings the task back as the one to do', posts.at(-1).undo === true && await page.getAttribute('#lab-now .labcard', 'data-lab') === PG.tasks[0].id);
ok('no horizontal scroll at 390 px', await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
ok(`no page errors (${errors.slice(0, 2).join(' | ')})`, !errors.length);
await shot('2-after');
ok('Today has one quiet link to the new studio app preview (/studio/)', await page.locator('#s-today a.tnew[href="/studio/"]').count() === 1);
// a finished reel to post (23 Dec 2026): video (nothing loads before a tap), Save video, post text + Copy, "I posted it"
{ const p2 = await (await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: process.env.LAB_SHOT ? 2 : 1, serviceWorkers: 'block' })).newPage(), vids = [];
  const R = 'showreel-tech-fast-charge', L2 = { channels: PG.channels, tasks: [{ id: 'post-tech-fast-charge', channel: 'tech', title: 'Post: fast charging', reel: R, when: 'Today 20:00' }] };
  await p2.route('**/*', async (route) => { const u = new URL(route.request().url()), p = u.pathname, json = (o) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(o) });
    if (p === '/' || p === '/index.html') return route.fulfill({ status: 200, contentType: 'text/html', body: html });
    if (p === '/lab/lab.json') return json(L2);
    if (p === '/api/lab') return json({ state: {} });
    if (p === '/api/showreels') return json({ showreels: [{ name: R, video: `/reels/${R}.mp4?v=9`, play: `/reels/${R}-play.mp4?v=9`, cover: `/reels/${R}-cover.jpg?v=9` }] });
    if (p === '/showreels/captions.json') return json({ [R]: { channel: 'tech', hidden: true, caption: 'Is fast charging worth it?\nOnly past 50%.', hashtags: ['#tech'] } });
    if (p.endsWith('.mp4')) { vids.push(p); return route.fulfill({ status: 200, contentType: 'video/mp4', body: '' }); }
    if (p === '/api/journey') { const t = new Date(Date.now() + 5.5 * 36e5).toISOString().slice(0, 10); return json({ now: new Date().toISOString(), today: t, github: 'ok', reels: [] }); }
    if (p.startsWith('/api/') || p.endsWith('.json')) return json({});
    return route.fulfill({ status: 404, body: '' }); });
  await p2.goto('https://app.test/'); await p2.waitForTimeout(1500); await p2.click('.bnav [data-sec="lab"]'); await p2.waitForTimeout(800);
  const t = await p2.evaluate(() => { const c = document.querySelector('#lab-now .labcard'); return c ? { vid: c.querySelectorAll('video').length, save: !!c.querySelector('a[download$=".mp4"]'), text: c.innerText, btn: (c.querySelector('.labgo') || {}).textContent } : null; });
  ok('a finished reel task shows its video, Save video, the post text with Copy and "I posted it"', !!t && t.vid === 1 && t.save && /Is fast charging worth it\?/.test(t.text) && t.btn === 'I posted it');
  ok('the reel is not on Today (Lab only for these channels)', await p2.locator(`#wf-blocks [data-reel="${R}"]`).count() === 0);
  ok('no video loads before a tap', vids.length === 0);
  if (process.env.LAB_SHOT) await p2.screenshot({ path: `${process.env.LAB_SHOT}/3-post.png`, fullPage: true }); }
await browser.close();
console.log(bad ? `LAB TEST: ${bad} FAILED` : 'LAB TEST: PASS'); process.exit(bad ? 1 : 0);
