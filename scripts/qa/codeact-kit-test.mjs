// Test of code that acts (scripts/kit/codeact.js, 17 Dec 2026; design/kit-upgrades.md K2, storyboard-first rule 7b): PT.act makes the line light up,
//   a token copy leave the line and travel a visible arc to its target (start near the line, end on the target, a middle point off the straight line),
//   pin on the target as a tag, the line dim once a later line leads; a registered line that never acts is reported (CODE ACTS); the same t gives the
//   same picture whatever the seek order; with the scene light on, each landing sends a light wave from the target. Needs Playwright (SKIP without it).
import { readFileSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('codeact-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'look.js', 'shotcraft.js', 'beats.js', 'kitsound.js', 'light.js', 'codeact.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const dir = mkdtempSync(join(tmpdir(), 'ptact-')), fails = [];
const ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const page = `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016"><div id=st style="position:absolute;left:0;top:0;width:540px;height:960px">
<div id=card data-hero=1 style="position:absolute;left:120px;top:200px;width:300px;height:220px;background:#2b2f45;border-radius:30px"></div>
<div id=code style="position:absolute;left:30px;top:600px;width:480px;height:160px;background:#1a1c2a;border-radius:24px;font:20px monospace;color:#ddd">
<div id=l0 style="position:absolute;left:20px;top:20px">.card { <em style="color:#7fe0c0">--glow</em>; }</div>
<div id=l1 style="position:absolute;left:20px;top:60px">.card { <em style="color:#f0b070">radius: 30px</em>; }</div>
<div id=l2 style="position:absolute;left:20px;top:100px">.card { color: red; }</div></div></div><script>${kit}
var DUR = 5; window.DUR = DUR; var $ = function(id){ return document.getElementById(id); };
PK.reset(DUR); PL.install(); PX.install(); PT.install(); PL.use('web', { accent: '#7fe0c0' });
PT.lines([$('l0'), $('l1'), $('l2')]);
window.R0 = PT.act($('l0'), { at: 1.0, target: $('card') }); PT.act($('l1'), { at: 2.0, target: $('card'), effect: 'into' });
PK.publish(); window.seek = function(t){ PK.apply(t); }; window.render = window.seek; window.seek(0);
</script>`;
const b = await chromium.launch();
try {
  const p = await b.newPage({ viewport: { width: 540, height: 960 } }); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  const f = join(dir, 'a.html'); writeFileSync(f, page); await p.goto('file://' + f);
  ok(!errs.length, 'no page errors', errs);
  const r0 = await p.evaluate(() => window.R0); ok(r0 && Math.abs(r0.land - 1.42) < .01, 'act returns lift and land (at + 0.42)', r0);
  const tokAt = async (t) => p.evaluate((t) => { window.seek(t); const n = document.querySelectorAll('.pt-tok')[0], r = n.getBoundingClientRect(); return { vis: n.style.visibility !== 'hidden', x: r.left + r.width / 2, y: r.top + r.height / 2 }; }, t);
  const a = await tokAt(.9), s = await tokAt(1.02), m = await tokAt(1.26), e = await tokAt(1.6);
  ok(!a.vis && s.vis, 'the token is hidden before at and shows when it leaves', [a.vis, s.vis]);
  ok(s.y > 600 && s.y < 700, 'it leaves from its line (inside the code card)', s);
  ok(e.y >= 160 && e.y < 200 && e.x >= 110 && e.x < 260, 'it ends pinned as a tag just above the target\'s top-left edge (outside its box: never over its text)', e);
  const lx = s.x + (e.x - s.x) * ((m.y - s.y) / (e.y - s.y)); ok(Math.abs(m.x - lx) > 8, 'the flight is an arc, not a straight slide', { m, lx });
  const bar = await p.evaluate(() => { window.seek(1.2); return +document.querySelector('#l0 > .pt-bar').style.opacity; }); ok(bar > .5, 'the line is lit while it acts', bar);
  const dim = await p.evaluate(() => { window.seek(3.2); return +($('l0').style.opacity || 1); }); ok(dim < .7, 'the line dims once a later line leads', dim);
  const into = await p.evaluate(() => { window.seek(2.9); return document.querySelectorAll('.pt-tok')[1].style.visibility; }); ok(into === 'hidden', "effect 'into' melts the token into its target", into);
  const probs = await p.evaluate(() => window.PK_PROBLEMS.filter((x) => /CODE ACTS/.test(x))); ok(probs.length === 1 && /l2/.test(probs[0]), 'the line that never acts is reported', probs);
  const waves = await p.evaluate(() => window.PX_REPORT && window.PX_REPORT.waveAt); ok(waves && waves.some((w) => Math.abs(w - 1.42) < .05), 'the landing sends a scene-light wave', waves);
  const x1 = await p.evaluate(() => { window.seek(1.2); window.seek(4); window.seek(1.2); return document.querySelectorAll('.pt-tok')[0].style.transform; });
  const x2 = await p.evaluate(() => { window.seek(0); window.seek(1.2); return document.querySelectorAll('.pt-tok')[0].style.transform; });
  ok(x1 === x2, 'the same t gives the same token position whatever the seek order', [x1, x2]);
} finally { await b.close(); }
if (fails.length) { console.error('FAIL codeact-kit-test:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('codeact-kit-test: ok');
