// Live check of the approval path (23 Dec 2026) without making a real decision: uploads are on, so no real reel is approved or sent back.
// Proves on the live server: a made-up key is refused, a reel with no video cannot be approved, a visitor and a request without the app header
// are refused, nothing waiting is in the uploader's list (/api/auto reels), and the review sheet opens with Not fit + Approve (Not fit opened
// and cancelled, Approve never pressed). The approve -> uploader list -> valid path itself is covered by scripts/qa/review-test.mjs (local).
// Run on GitHub (Studio shots workflow on a branch; needs BASIC_AUTH_USER / BASIC_AUTH_PASS). Never prints a secret.
import { chromium, devices } from 'playwright';
const B = process.env.BASE || 'https://templates.aquariit.com', U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
if (!U || !P) { console.log('REVIEW LIVE: no sign-in secrets'); process.exit(1); }
const b = await chromium.launch(), ctx = await b.newContext({ ...devices['iPhone 13'] }), page = await ctx.newPage(), fails = [];
const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails.push(m); };
await page.goto(B + '/login?next=/'); await page.fill('input[name=username]', U); await page.fill('input[name=password]', P);
await Promise.all([page.waitForNavigation(), page.click('button[type=submit], input[type=submit]')]); await page.waitForTimeout(9000);
const call = (path, body, hdr = true) => page.evaluate(async ([u, bd, h]) => { const r = await fetch(u, bd ? { method: 'POST', credentials: 'same-origin', headers: Object.assign({ 'Content-Type': 'application/json' }, h ? { 'X-Requested-With': 'reel' } : {}), body: JSON.stringify(bd) } : { credentials: 'same-origin', cache: 'no-store' }); let j = null; try { j = await r.json(); } catch {} return { s: r.status, j }; }, [path, body, hdr]);
// the server lists decisions in any order: compare key by key, and say what differs (24 Dec 2026: three real approvals failed this check by order alone)
const same = (x, y) => { const d = [...new Set([...Object.keys(x), ...Object.keys(y)])].filter((k) => { const f = (o) => (o ? JSON.stringify(Object.keys(o).sort().map((q) => [q, o[q]])) : ''); return f(x[k]) !== f(y[k]); }); if (d.length) console.log('DIFFERS: ' + d.map((k) => `${k} ${JSON.stringify(y[k])} -> ${JSON.stringify(x[k])}`).join(' | ')); return !d.length; };
const before = await call('/api/review'); Object.entries((before.j || {}).reviews || {}).forEach(([k, r]) => console.log(`DECISION ${k}: ${r.state} ${r.day || ''} ${r.time || ''} valid ${r.valid}`)); ok(before.s === 200 && before.j && before.j.reviews, 'GET /api/review answers (' + before.s + ', ' + Object.keys((before.j || {}).reviews || {}).length + ' decisions)');
{ const o = await call('/api/out'); ok(o.s === 200, 'what went out answers (' + o.s + ')'); ((o.j || {}).items || []).forEach((x) => console.log('OUT ' + x.key + ': Instagram ' + x.ig.st + ' ' + (x.ig.at || '') + (x.ig.url ? ' link' : '') + ' · Shorts ' + (x.yt ? x.yt.st + ' ' + (x.yt.at || '') + (x.yt.url ? ' link' : '') : 'none') + (x.bad ? ' · BAD' : '') + (x.seen ? ' · ticked' : ''))); }
{ const st = await call('/api/review', { act: 'selftest' }); ok(st.s === 200 && st.j && st.j.ok, `the store saves: a test row written, read back and deleted (${st.s} ${JSON.stringify(st.j)})`); }
const fake = 'showreel-zz-test-' + Date.now().toString(36);
let r = await call('/api/review', { key: fake, act: 'approve', day: '2027-02-01', time: '23:55' }); ok(r.s === 400, `a made-up key is refused (${r.s} ${JSON.stringify(r.j)})`);
r = await call('/api/review', { key: fake, act: 'notfit', day: '2027-02-01' }); ok(r.s === 400, `not fit on a made-up key is refused (${r.s})`);
r = await call('/api/review', { key: 'trial:2027-02-01', act: 'approve', day: '2027-02-01', time: '23:55' }); ok(r.s === 400 || r.s === 409, `a trial day with nothing planned is refused (${r.s} ${JSON.stringify(r.j)})`);
const caps = (await call('/showreels/captions.json')).j || {}, have = new Set((((await call('/api/showreels')).j || {}).showreels || []).filter((x) => x.video || x.play).map((x) => x.name));
const novid = Object.keys(caps).find((n) => /^showreel-[a-z0-9-]{1,60}$/.test(n) && !have.has(n) && caps[n] && caps[n].hidden);
if (novid) { r = await call('/api/review', { key: novid, act: 'approve', day: '2027-02-01', time: '23:55' }); ok(r.s === 409, `a reel with no video cannot be approved: ${novid} (${r.s} ${JSON.stringify(r.j)})`); const g = await call('/api/review/' + novid); ok(g.s === 200 && !g.j.valid, `its record stays not valid (${g.j && g.j.state})`); }
else console.log('SKIP no captions reel without a video found');
r = await call('/api/review', { key: fake, act: 'approve', day: '2027-02-01', time: '23:55' }, false); ok(r.s === 403, `a request without the app header is refused (${r.s})`);
{ const v = await b.newContext(), vp = await v.newPage(); const s = await vp.request.post(B + '/api/review', { headers: { 'X-Requested-With': 'reel', 'Content-Type': 'application/json' }, data: { key: fake, act: 'approve', time: '20:00' }, maxRedirects: 0 }).then((x) => x.status()).catch(() => 0); ok(s >= 300, `a visitor without sign-in is refused (${s})`); await v.close(); }
// a store that does not answer proves nothing: every comparison below needs a real 200 on both sides
const after = await call('/api/review'); ok(after.s === 200 && before.s === 200 && same(after.j.reviews, before.j.reviews), 'nothing was recorded by this check');
const auto = await call('/api/auto'), waiting = Object.entries(after.j.reviews || {}).filter(([, x]) => x.state !== 'approved' || !x.valid).map(([k]) => k);
const listed = ((auto.j && auto.j.reels) || []).map((x) => x.key || x.reel);
ok(auto.s === 200, `uploader list answers (${auto.s}; release ${auto.j && auto.j.release}; ${listed.length} reels: ${listed.join(', ') || 'none'})`);
const tomorrow = new Date(Date.now() + 5.5 * 36e5 + 864e5).toISOString().slice(0, 10), tm = Object.keys(caps).filter((n) => caps[n] && caps[n].postOn === tomorrow);
for (const n of tm) { const g = await call('/api/review/' + n); console.log(`TOMORROW ${n}: ${g.j && g.j.state}, valid ${g.j && g.j.valid}${listed.includes(n) ? ' · IN UPLOADER LIST' : ''}`); if (g.s !== 200 || auto.s !== 200) ok(false, `${n}: could not be checked (review ${g.s}, uploader ${auto.s})`); else if (!g.j.valid) ok(!listed.includes(n), `${n} is not approved, so the uploader does not have it`); }
waiting.forEach((k) => ok(!listed.includes(k), `${k} (${after.j.reviews[k].state}) is not in the uploader list`));
// the sheet: open the first reel waiting for his OK, open Not fit and cancel it, never press Approve or Send back
await page.click('#bell'); await page.waitForTimeout(900); const rv = await page.$('.inb .nc[data-key^="showreel-"], .inb .nc[data-key^="trial:"], .fy-r[data-kind=later]');
if (rv) { await rv.click(); await page.waitForTimeout(600); const go = await page.$('#sheet .later-r'); if (go) { ok(!(await page.$('#sheet [data-act=approve]')), 'the list holds no Approve, only the way to the reel'); await go.click(); } await page.waitForTimeout(2500);
  ok(!!(await page.$('#sheet [data-act=notfit]')) && !!(await page.$('#sheet [data-act=approve]')) && !!(await page.$('#sheet input[type=time], #sheet [data-queue]')), 'review sheet: time, Not fit and Approve together');
  await page.click('#sheet [data-act=notfit]'); await page.waitForTimeout(500);
  ok(!(await page.$eval('#sheet .rv-back', (x) => x.hidden)) && /Send back/.test(await page.textContent('#sheet [data-act=notfit]')), 'Not fit opens keep/move day + note, then Send back');
  console.log('SHOT notfit-open ' + (await page.screenshot({ type: 'jpeg', quality: 65 })).toString('base64'));
  await page.click('#sheet [data-act=approve]'); await page.waitForTimeout(400); ok(/Approve|Save/.test(await page.textContent('#sheet [data-act=approve]')) && await page.$eval('#sheet .rv-back', (x) => x.hidden), 'Cancel closes it without sending');
  const end = await call('/api/review'); ok(end.s === 200 && before.s === 200 && same(end.j.reviews, before.j.reviews), 'still nothing recorded after the sheet test'); }
else console.log('SKIP nothing waits for his OK');
// the same request many times over: a stuck one must not block the rest
{ const many = await Promise.all(Array.from({ length: 12 }, (_, i) => call(['/api/review', '/api/auto', '/api/uploaded', '/api/trial'][i % 4]))); const bad = many.filter((x) => x.s !== 200).length; ok(!bad, `12 requests at once all answer (${bad} failed)`); }
await b.close();
console.log(fails.length ? 'REVIEW LIVE: FAIL\n- ' + fails.join('\n- ') : 'REVIEW LIVE: PASS'); process.exit(fails.length ? 1 : 0);
