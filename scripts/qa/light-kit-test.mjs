// Test of the scene light (scripts/kit/light.js, 17 Dec 2026; design/kit-upgrades.md K1): with nothing but PX.install(), a scene gets
//   the hero found (data-hero), every side object with a body in the cast (not the hero's own parts, not the full-frame world, not tiny dots),
//   a catch light on each cast edge that is brighter on a near object than a far one and faces the hero,
//   a wave on a PB landing that lights the cast IN ORDER OF DISTANCE (cause, travel, reaction), at most one wave per 0.7 s,
//   the same picture for the same t whatever the seek order, and PX.on({ off: true }) adding nothing. Needs Playwright's Chromium (SKIP, said aloud, without it).
import { readFileSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('light-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'look.js', 'shotcraft.js', 'beats.js', 'kitsound.js', 'light.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const dir = mkdtempSync(join(tmpdir(), 'pxlight-')), fails = [];
const ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const body = `<div id=st style="position:absolute;left:0;top:0;width:540px;height:960px">
<div id=bg style="position:absolute;left:0;top:0;width:540px;height:960px;background:#11131c"></div>
<div id=hero data-hero=1 style="position:absolute;left:170px;top:380px;width:200px;height:200px;background:#e0784a;border-radius:36px"><div id=part style="position:absolute;left:20px;top:20px;width:80px;height:40px;background:#fff3"></div></div>
<div id=near style="position:absolute;left:400px;top:430px;width:110px;height:100px;background:#262a3a;border-radius:24px">near</div>
<div id=mid style="position:absolute;left:30px;top:150px;width:110px;height:100px;background:#262a3a;border-radius:24px"></div>
<div id=far style="position:absolute;left:380px;top:800px;width:120px;height:110px;background:#262a3a;border-radius:24px"></div>
<div id=dot style="position:absolute;left:20px;top:20px;width:8px;height:8px;background:#fff;border-radius:4px"></div>
<div id=lone style="position:absolute;left:30px;top:600px;width:110px;height:100px;background:#262a3a;border-radius:24px" data-px=off></div></div>`;
const html = (script) => `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016">${body}<script>${kit}
var DUR = 6; window.DUR = DUR; var $ = function(id){ return document.getElementById(id); };
PK.reset(DUR); PB.install(); PL.install(); PS.install(); PX.install(); PL.use('web', { accent: '#e0784a' });
window.CUES = { dur: DUR, cues: [], mix: {}, bed: { bpm: 100, origin: 0, chords: [[45, 57, 64]] } };
${script}
PB.plan([{ kind: 'deal', at: 1.0, els: [$('hero')] }], { dur: DUR });
PX.pulse(1.3); PX.pulse(3.0, $('far'));
PK.publish(); window.seek = function(t){ PK.apply(t); }; window.render = window.seek;
</script>`;
const edge = (id) => `(function(){ var n = document.querySelector('#${id} > .px-edge'); return n ? { a: +n.style.opacity || 0, bg: n.style.background } : null; })()`;
const b = await chromium.launch();
try {
  const p = await b.newPage({ viewport: { width: 540, height: 960 } }); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  const f = join(dir, 'on.html'); writeFileSync(f, html('')); await p.goto('file://' + f);
  const rep = await p.evaluate(() => window.PX_REPORT);
  ok(!errs.length, 'no page errors', errs);
  ok(rep && rep.hero === '#hero', 'the hero is the data-hero object', rep);
  ok(rep && rep.cast === 3, 'the cast is near, mid and far (not the hero part, the full-frame ground, the tiny dot or a data-px=off object)', rep && rep.castIds);
  ok(rep && rep.waves === 2 && rep.waveAt[0] >= 1.0 && rep.waveAt[0] < 1.4, 'the deal landing makes a wave, the pulse 0.3 s later is merged, the manual pulse at 3.0 s stays', rep && rep.waveAt);
  await p.evaluate(() => window.seek(2.7)); const rest = await p.evaluate(`[${edge('near')}, ${edge('mid')}, ${edge('far')}]`);
  ok(rest[0] && rest[0].a > rest[1].a && rest[1].a > rest[2].a && rest[2].a > 0, 'at rest (hero on screen, no wave) the catch light falls off with distance (near > mid > far > 0)', rest.map((x) => x && x.a));
  ok(rest[0] && /deg/.test(rest[0].bg) && /^linear-gradient\(([6-9][0-9]|1[01][0-9])(\.\d+)?deg/.test(rest[0].bg), 'the near object (right of the hero) is lit on its LEFT edge, facing the hero', rest[0] && rest[0].bg.slice(0, 40));
  // the wave from the hero at ~1.0 s reaches near first, then mid, then far
  const peak = async (id) => { let best = -1, at = 0; for (let t = 1.0; t <= 2.2; t += 1 / 30) { await p.evaluate((x) => window.seek(x), t); const e = await p.evaluate(edge(id)); if (e && e.a > best) { best = e.a; at = t; } } return { best, at }; };
  const pn = await peak('near'), pm = await peak('mid'), pf = await peak('far');
  ok(pn.at < pm.at && pm.at < pf.at, 'the wave lights the cast in order of distance', [pn.at, pm.at, pf.at].map((x) => +x.toFixed(2)));
  ok(pn.best > rest[0].a + .15, 'the wave flash is clearly brighter than the rest light', [pn.best, rest[0].a]);
  await p.evaluate(() => { window.seek(1.2); window.seek(5); window.seek(1.2); }); const a1 = await p.evaluate(edge('mid'));
  await p.evaluate(() => { window.seek(0); window.seek(1.2); }); const a2 = await p.evaluate(edge('mid'));
  ok(a1 && a2 && a1.a === a2.a && a1.bg === a2.bg, 'the same t gives the same light whatever the seek order', [a1, a2]);
  const g = join(dir, 'off.html'); writeFileSync(g, html("PX.on({ off: true });")); await p.goto('file://' + g);
  ok(await p.evaluate(() => document.querySelectorAll('.px-edge,.px-ring').length === 0), 'PX.on({ off: true }) adds nothing');
} finally { await b.close(); }
if (fails.length) { console.error('FAIL light-kit-test:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('light-kit-test: ok');
