// Render-size probe (13 Dec 2026, preflight-all step 5; client picked "Fix 1-3 now"): the checks that passed on the preview or the draft and failed on
// the render, read on the scene itself at render size, before the first draft.
//   node scripts/showreel/render-size.mjs <config.json> <outDir> [--step 0.5] [--cards-fps 30]
// 1. STILLS: the frame every --step s at 1080x1920 (deviceScaleFactor 1080/width), JPEG quality 95 as the render captures it, written as
//    outDir/s<ms>.jpg. scripts/qa/render-size.py reads them for BULK and SPREAD (reel 75 render #1 failed BULK at 1080 while the draft passed).
// 2. CARDS: every card's box (.pl-card from PL.card, [data-card], or the config's "qa": {"cards": [selectors]}) every 1/--cards-fps s with its
//    effective opacity, written as outDir/cards.json, so the gap between two cards is measured at the landing overshoot, not only at rest (reel 75:
//    the toggle's bouncy landing overlapped the page card by 2.9 px for 4 frames while the settled gap was 8-14 px).
// The scene is timed to VOICE_WORDS when given (preflight-all passes the simulated words), as in the preview.
import { createRequire } from 'module';
import { readFileSync, writeFileSync, mkdirSync } from 'fs';
import { join, resolve } from 'path';
const require = createRequire(process.env.PW_FROM || join(process.cwd(), 'node_modules/'));
const { chromium } = require('playwright');
const argv = process.argv.slice(2), opt = (k, d) => (argv.includes(k) ? +argv[argv.indexOf(k) + 1] : d);
const [cfgPath, out] = argv, R = JSON.parse(readFileSync(cfgPath, 'utf8'));
const W = R.width || 540, H = R.height || 960, DUR = +R.dur || 18, STEP = opt('--step', 0.5), CF = opt('--cards-fps', 30);
const sels = ((R.qa && R.qa.cards) || []).concat(['.pl-card', '[data-card]']).join(',');
mkdirSync(out, { recursive: true });
const b = await chromium.launch({ args: R.capture && R.capture.noGpu ? ['--disable-gpu'] : ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await (await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1080 / W })).newPage();
const errs = []; p.on('pageerror', (e) => errs.push(e.message));
await p.addInitScript(() => { window.__still = true; });   // a 3D page leaves its motion blur out for this check
await p.goto('file://' + resolve(R.seek)); await p.waitForSelector('html[data-ready]', { timeout: 300000 });
if (process.env.VOICE_WORDS) { const vw = JSON.parse(readFileSync(process.env.VOICE_WORDS, 'utf8')); await p.evaluate((vw) => window.setVoice && window.setVoice(vw), vw); }
const paint = () => p.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
const stills = []; let seen = 0;   // seen = cards found in the page at any still
for (let t = 0; t <= DUR - 0.05 + 1e-9; t += STEP) {
  const tt = +t.toFixed(3); await p.evaluate((t) => window.seek(t), tt); await paint();
  const f = `s${String(Math.round(tt * 1000)).padStart(6, '0')}.jpg`; writeFileSync(join(out, f), await p.screenshot({ type: 'jpeg', quality: 95 })); stills.push([tt, f]);
  seen += await p.evaluate((q) => document.querySelectorAll(q).length, sels);
}
const cards = [];
for (let i = 0; i <= Math.floor(DUR * CF); i++) {
  const t = +(i / CF).toFixed(4);
  if (!seen) { cards.push([t, []]); continue; }   // 23 Dec 2026: a 3D page has no cards at all; drawing its 700-900 frames only to list none took 40 minutes
  await p.evaluate((t) => window.seek(t), t);
  cards.push([t, await p.evaluate((sels) => [...new Set(document.querySelectorAll(sels))].map((e, k) => {
    const r = e.getBoundingClientRect(); let o = 1;
    for (let n = e; n && n.nodeType === 1; n = n.parentElement) { const cs = getComputedStyle(n); o *= +cs.opacity; if (cs.display === 'none' || cs.visibility === 'hidden') o = 0; }
    return [e.id ? '#' + e.id : e.tagName.toLowerCase() + ':' + k, ...[r.left, r.top, r.right, r.bottom].map((v) => +v.toFixed(1)), +o.toFixed(2)];
  }), sels)]);
}
writeFileSync(join(out, 'meta.json'), JSON.stringify({ width: W, height: H, step: STEP, stills, errors: errs }));
writeFileSync(join(out, 'cards.json'), JSON.stringify({ width: W, fps: CF, frames: cards }));
await b.close();
console.log(`RENDER-SIZE PROBE: ${stills.length} stills at 1080x1920, card boxes at ${CF} fps -> ${out}` + (errs.length ? ` (page errors: ${errs[0].slice(0, 120)})` : ''));
