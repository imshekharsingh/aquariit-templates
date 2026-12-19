// Test of the VFX hero draw (scripts/kit/vfxdraw.js, 19 Dec 2026; design/kit-upgrades.md K11, design/core.md principle 4): before the draw the hero is
// hidden and its trace unlit; mid-trace the pen line is partly drawn with its tip lit while the body is still clipped; the fill wipes in from the key side;
// the specular band crosses after the fill; settled = no clip, no scale, no trace; the context dims (never hides) and comes back; the hero's own SVG
// shapes are traced when it has them; the same picture whatever the seek order; a draw before 1.5 s, a trace outside 0.4-0.7 s and two draws at once
// are reported; PV.cues gives a swish and a spark. Needs Playwright's Chromium (SKIP, said aloud, without it).
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('vfxdraw-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'vfxdraw.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const fails = [], ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const html = `<!doctype html><meta charset=utf-8><body style="margin:0"><div id=stage style="position:absolute;inset:0">
<div id=hero style="position:absolute;left:120px;top:300px;width:300px;height:180px;border-radius:24px;background:linear-gradient(#f4c27a,#c9772f)"><span>Fixed</span></div>
<div id=side style="position:absolute;left:40px;top:600px;width:80px;height:60px;background:#345"></div>
<div id=icon style="position:absolute;left:300px;top:700px;width:120px;height:120px"><svg id=isv width=120 height=120 viewBox="0 0 60 60"><circle cx=30 cy=30 r=24 fill=#7ad/><path d="M18 30 L27 39 L43 21" fill=none stroke=#fff stroke-width=4/></svg></div></div>
<script>${kit}
var $ = function(i){ return document.getElementById(i); }; PK.reset(8);
window.R = PV.draw($('hero'), 2, { from: 'left' }); window.R2 = PV.draw($('icon'), 4, { sweep: false });
PK.publish(); window.at = function(t){ PK.apply(t); var tr = document.querySelector('[data-pv=overlay] rect:not([stroke-opacity])'), tip = document.querySelector('[data-pv=tip]'), sw = document.querySelector('[data-pv=sweep]');
  return { clip: $('hero').style.clipPath, op: $('hero').style.opacity, tf: $('hero').style.transform, fil: $('hero').style.filter, trOp: tr.style.opacity, dash: +tr.getAttribute('stroke-dashoffset'), tip: tip.style.opacity, sweep: sw.style.opacity, side: $('side').style.filter }; };
window.ready = 1;</script>`;
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } }), errs = [];
p.on('pageerror', (e) => errs.push(e.message)); await p.setContent(html); await p.waitForFunction('window.ready');
const s = await p.evaluate(() => ({ R, R2, before: at(1.9), trace: at(2.2), fill: at(2.45), sweep: at(2.75), set: at(R.t1 + .05), back: at(2.2), svgLines: document.querySelectorAll('[data-pv=overlay]')[1].querySelectorAll('circle,path').length, cues: PV.cues(), probs: PV.problems() }));
ok(s.before.op === '0' && s.before.trOp === '0' && s.before.tip === '0', 'before the draw: hero hidden, trace and tip unlit', s.before);
ok(/inset\(0px [\d.]+% 0px 0px\)/.test(s.trace.clip) && +s.trace.trOp > .9 && +s.trace.tip > .9 && s.trace.dash > 0, 'mid-trace: pen line partly drawn, tip lit, body still clipped', s.trace);
const right = (c) => +((c.clip.match(/inset\(0px ([\d.]+)%/) || [])[1] ?? 100);
ok(right(s.fill) < right(s.trace), 'the fill wipes in from the key side (left) behind the pen', [s.trace.clip, s.fill.clip]);
ok(+s.sweep.sweep > .3, 'the specular band crosses after the fill', s.sweep);
ok(!s.set.clip && !/scale/.test(s.set.tf) && s.set.trOp === '0' && s.set.tip === '0' && !s.set.fil, 'settled: no clip, no scale, no trace, no bloom left', s.set);
ok(/brightness\(0\.8/.test(s.trace.side) && !s.set.side, 'context dims to ~0.85 while the hero draws and comes back', [s.trace.side, s.set.side]);
ok(s.svgLines >= 3, 'an SVG hero is traced along its own shapes (circle + tick path) plus its tip', s.svgLines);
ok(JSON.stringify(s.back) === JSON.stringify(s.trace), 'same picture whatever the seek order', [s.back, s.trace]);
ok(Math.abs(s.R.trace1 - 2.55) < 1e-6 && s.R.t1 > s.R.trace1, 'trace 0.55 s, settles after', s.R);
ok(s.probs.length === 0, 'no problems on two clean draws', s.probs);
ok(s.cues.length === 4 && s.cues[0].k === 'swish' && s.cues[1].k === 'spark', 'PV.cues: a swish and a spark per draw', s.cues);
const bad = await p.evaluate(() => { PV.reset(); var d = document.createElement('div'); document.body.appendChild(d); PV.draw(d, .4, { trace: .3 }); PV.draw(d, .6, {}); return PV.problems(); });
ok(bad.some((w) => /1\.5 s/.test(w)) && bad.some((w) => /0\.4-0\.7/.test(w)) && bad.some((w) => /one draw at a time/.test(w)), 'early draw, short trace and overlapping draws are reported', bad);
ok(errs.length === 0, 'no page errors', errs);
await b.close();
if (fails.length) { console.error('vfxdraw-kit-test FAIL:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('vfxdraw-kit-test: PASS (PV.draw: trace with a lit tip, fill from the key side, sweep, settle, context dims, SVG shapes traced, pure in t, rules reported, cues)');
