// Live look at the new studio app (/studio/, client 23 Dec 2026 redesign): signs in, opens every screen at iPhone size with the real reels and
// numbers, saves screenshots to probe-studio/ and prints what each screen shows (rows, tiles, page errors). Never prints a secret.
// Run on GitHub: Studio shots workflow (needs BASIC_AUTH_USER / BASIC_AUTH_PASS).
import { chromium, devices } from 'playwright';
import { mkdirSync } from 'node:fs';
const B = process.env.BASE || 'https://templates.aquariit.com', U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
if (!U || !P) { console.log('STUDIO SHOTS: no sign-in secrets'); process.exit(1); }
mkdirSync('probe-studio', { recursive: true });
const b = await chromium.launch(), ctx = await b.newContext({ ...devices['iPhone 13'] }), page = await ctx.newPage(), errs = [];
page.on('pageerror', (e) => errs.push(e.message));
page.on('response', (r) => { if (r.status() >= 400 && new URL(r.url()).origin === B) errs.push(r.status() + ' ' + new URL(r.url()).pathname); });
await page.goto(B + '/login?next=/studio/');
await page.fill('input[name=username]', U); await page.fill('input[name=password]', P);
await Promise.all([page.waitForNavigation(), page.click('button[type=submit], input[type=submit]')]);
if (!/\/studio\//.test(page.url())) await page.goto(B + '/studio/');
await page.waitForTimeout(9000);
const txt = async (sel) => page.$$eval(sel, (l) => l.map((x) => x.textContent.replace(/\s+/g, ' ').trim().slice(0, 140)));
for (const s of ['today', 'lab', 'calendar', 'library', 'growth']) {
  await page.click(`.tab[data-s=${s}]`); await page.waitForTimeout(2500);
  await page.screenshot({ path: `probe-studio/${s}.png` }); await page.screenshot({ path: `probe-studio/${s}-full.png`, fullPage: true });
  console.log(`SCREEN ${s}:`, (await txt('main .hero, main h2, .lineup > *, .lab-card h3, .gcard .gtop b')).join(' | ').slice(0, 900));
}
await page.click('.tab[data-s=today]'); await page.waitForTimeout(800);
const post = await page.$('.lineup .card .btn.go');
if (post) { await post.click(); await page.waitForTimeout(1500); await page.screenshot({ path: 'probe-studio/post-sheet.png' }); console.log('POST SHEET:', (await txt('#sheet .step b')).join(' | ')); }
console.log('COVERS LOADED:', await page.$$eval('img', (l) => l.filter((i) => i.complete && i.naturalWidth > 0).length + ' of ' + l.length));
console.log('ERRORS:', errs.length ? errs.join(' | ') : 'none');
await b.close();
