// The slow-motion starter (scripts/explainer/starterdetails.html, node scripts/starter.mjs web <slug> --slowmo): the page a new reel is copied from must itself be sound.
// Every component in its KINDS library is tried, three to a page: no page error, the whole question readable at frame 0, the opening shows the fault without words (the upper copy is
// finished while the lower one is still moving), the code fits its pane, both opening copies stay inside the frame, and the same t draws the same frame.
// Needs Playwright's Chromium (SKIP, said aloud, without it).   node scripts/qa/slowmo-starter-test.mjs
import { createRequire } from 'node:module';
import { mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('slowmo-starter-test: SKIP (no playwright)'); process.exit(0); }
const root = fileURLToPath(new URL('../../', import.meta.url)), dir = mkdtempSync(join(tmpdir(), 'slowmo-'));
const { write } = await import('../explainer/newdetails.mjs');
const log = console.log; console.log = () => {};   // the writer's own lines are not this test's result
write({ root, here: join(root, 'scripts/explainer'), out: relative(root, dir), force: true, slug: 'page', hook: 'Why does your app feel cheap?', sentences: [], palette: 'ink', theme: 'dark', speed: 0.85 });
console.log = log;
const src = readFileSync(join(dir, 'page.html'), 'utf8').replace(/<link href="https:[^>]+>/, ''); rmSync(dir, { recursive: true, force: true });
const kinds = [...src.matchAll(/^\s{4}(\w+): \{ title: \[/gm)].map((m) => m[1]), sets = [];
for (let i = 0; i < kinds.length; i += 3) sets.push([0, 1, 2].map((j) => kinds[(i + j) % kinds.length]));
const bad = [], ok = (c, m) => { if (!c) bad.push(m); };
const b = await chromium.launch();
await Promise.all(sets.map(async (set) => {
  const at = set.join(' + '), p = await b.newPage({ viewport: { width: 540, height: 960 } }), errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.setContent(src.replace(/var DETAILS = \[.*\];/, `var DETAILS = ${JSON.stringify(set.map((kind) => ({ kind })))};`));
  await p.waitForSelector('html[data-ready]', { state: 'attached', timeout: 15000 }).catch(() => {});
  ok(!errs.length, `${at}: page error ${errs[0]}`); if (errs.length) return;
  const r = await p.evaluate(() => {
    const D = window.DURATION, box = (e) => e.getBoundingClientRect(), twin = document.querySelector('#twin .comp'), eased = document.querySelector('.pn .comp');
    const parts = (c) => [...c.querySelectorAll('*')].map((e) => e.getAttribute('style') || '').join('|');
    window.seek(0); const words = [...document.querySelectorAll('#hook .ln > span')], hook0 = words.length > 0 && words.every((w) => +w.style.opacity >= 0.45);
    const inFrame = [document.getElementById('twin'), document.querySelector('.stage')].every((e) => { const q = box(e); return q.left >= 0 && q.right <= 540 && q.top > 250 && q.bottom < 785; });
    const apart = box(document.querySelector('.stage')).top - box(document.getElementById('duo2')).bottom;
    const a0 = [parts(twin), parts(eased)]; window.seek(0.1); const a1 = [parts(twin), parts(eased)];
    let over = ''; window.seek(D - 0.5); for (const c of document.querySelectorAll('.code')) { const t = c.querySelector('.cd'); if (t.offsetLeft + t.scrollWidth > c.clientWidth || t.offsetTop + t.offsetHeight > c.clientHeight) over = t.textContent.slice(0, 30) + ' ' + (t.offsetLeft + t.scrollWidth) + ' x ' + (t.offsetTop + t.offsetHeight); }
    return { hook0, inFrame, apart, snapped: a0[0] === a1[0], easing: a0[1] !== a1[1], over, cues: window.CUES.cues.length };
  });
  // parts off screen may keep an old style, so the picture itself is compared
  const shot = async (...ts) => { for (const t of ts) await p.evaluate((x) => window.seek(x), t); return (await p.screenshot()).toString('base64'); };
  // a scene that depends on what was drawn before differs every time; a busy machine's screenshot can differ now and then (checked: the same two pictures match on a later try), so only a difference that never goes away counts
  let pure = true; for (const t of [1, 5, 12, 21]) { let same = false; for (let n = 0; n < 10 && !same; n++) same = (n && await p.waitForTimeout(60 * n), await shot(0, t) === await shot(23, 9, t)); if (!same) pure = false; }
  ok(r.hook0, `${at}: part of the question cannot be read at frame 0`); ok(r.inFrame, `${at}: an opening card leaves the safe area`); ok(r.apart >= 2, `${at}: the second label touches its card (${r.apart.toFixed(1)} px)`);
  ok(r.snapped && r.easing, `${at}: the opening does not show a finished copy beside a moving one`); ok(!r.over, `${at}: the code does not fit its pane: ${r.over}`);
  ok(pure, `${at}: the same t draws two different frames`); ok(r.cues > 20, `${at}: ${r.cues} sound cues`);
}));
await b.close();
if (bad.length) { console.error('slowmo-starter-test FAIL\n  ' + bad.join('\n  ')); process.exit(1); }
console.log(`slowmo-starter-test: OK (${kinds.length} components)`);
