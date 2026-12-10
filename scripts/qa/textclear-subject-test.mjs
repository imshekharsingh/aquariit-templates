// TEXT CLEAR picture B keeps the subject's own text (scripts/showreel/textclear-hide.mjs): a [data-subject] whose ancestor is hidden
// must not lose its labels through the inherited color / -webkit-text-fill-color. Runs the real dumper on a tiny scene when Playwright
// can be found (PW_FROM, ./node_modules or the global install); without it only the style is checked.
import { writeFileSync, readFileSync, mkdtempSync, rmSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { tmpdir } from 'node:os';
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { HIDE } from '../showreel/textclear-hide.mjs';
const fail = (m) => { console.error('textclear-subject-test FAIL: ' + m); process.exit(1); };
if (!/\[data-subject\],\[data-subject\] \*,\[data-ui\],\[data-ui\] \*\{-webkit-text-fill-color:currentColor!important\}/.test(HIDE)) fail('HIDE does not give [data-subject] / [data-ui] subtrees their fill back');
let pwFrom = null;
for (const d of [process.env.PW_FROM, join(process.cwd(), 'node_modules/'), '/opt/node-tools/node_modules/'].filter(Boolean)) { try { createRequire(d).resolve('playwright'); pwFrom = d; break; } catch { /* next */ } }
if (!pwFrom) { console.log('textclear-subject-test: style OK (no Playwright here: browser case skipped)'); process.exit(0); }
const dir = mkdtempSync(join(tmpdir(), 'tcsub-')), scene = join(dir, 'scene.html'), out = join(dir, 'out');
// the label sits inside the subject; the subject's parent carries the text colour and the fill and is itself hidden (it is not exempt);
// "OVERLAY" is a caption outside the subject and must go
writeFileSync(scene, `<!DOCTYPE html><html><head><style>body{margin:0;background:#000;width:540px;height:960px}
#wrap{color:#fff;-webkit-text-fill-color:#fff;font:bold 60px sans-serif}#case{position:absolute;left:100px;top:300px;width:340px;height:200px;background:#333}
#cap{position:absolute;left:100px;top:700px}</style></head><body><div id="wrap"><div id="case" data-subject><span id="lab">L R</span></div><div id="cap">OVERLAY</div></div>
<script>window.seek=()=>{};document.documentElement.setAttribute('data-ready','')</script></body></html>`);
const cfg = join(dir, 'cfg.json'); writeFileSync(cfg, JSON.stringify({ seek: scene, dur: .3, voice: { text: '' } }));
execFileSync(process.execPath, [resolve('scripts/showreel/textclear.mjs'), cfg, out, '--step', '1'], { env: { ...process.env, PW_FROM: pwFrom }, stdio: 'pipe' });
// count bright pixels in a box of each picture (the browser compares them: no image library needed)
const { chromium } = createRequire(pwFrom)('playwright'), b = await chromium.launch(), p = await b.newPage();
const bright = (f, x, y, w, h) => p.evaluate(async ([u, x, y, w, h]) => { const i = new Image(); i.src = u; await i.decode(); const c = document.createElement('canvas'); c.width = i.width; c.height = i.height;
  const g = c.getContext('2d'); g.drawImage(i, 0, 0); const d = g.getImageData(x, y, w, h).data; let n = 0; for (let k = 0; k < d.length; k += 4) if (d[k] > 200) n++; return n; },
  ['data:image/png;base64,' + readFileSync(join(out, f)).toString('base64'), x, y, w, h]);
const subA = await bright('A_0.png', 100, 300, 340, 200), subB = await bright('B_0.png', 100, 300, 340, 200);
const capA = await bright('A_0.png', 100, 680, 400, 100), capB = await bright('B_0.png', 100, 680, 400, 100);
await b.close(); rmSync(dir, { recursive: true, force: true });
if (subA < 200) fail(`the subject label did not draw in picture A (${subA} px)`);
if (subB < subA * .95) fail(`the subject label lost ink in picture B (${subA} -> ${subB} px): the hide rule reaches into [data-subject]`);
if (capA < 200 || capB > capA * .05) fail(`the overlay caption was not hidden in picture B (${capA} -> ${capB} px)`);
console.log(`textclear-subject-test: OK (subject label ${subA} -> ${subB} px kept, overlay ${capA} -> ${capB} px hidden)`);
