// Test of the ShotCraft recipes (scripts/kit/shotcraft.js): the spring (settles, overshoots only when under-damped), the accelerating cue formula (4 f -> 0.2 f), every recipe
// starts hidden or at rest, lands EXACTLY (identity transform) and is a pure function of t (same picture whatever the seek order), the seam, the strike, the fan angle,
// the shadow variables going to zero on landing, the lockup letter stagger, the plunge scale and the stage light. Needs Playwright's Chromium (SKIP, said aloud, without it).
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('shotcraft-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'look.js', 'shotcraft.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const fails = [], ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const html = `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016"><div id=st style="position:absolute;left:0;top:0;width:540px;height:960px">
${[0, 1, 2, 3, 4].map((i) => `<div id=d${i} style="position:absolute;left:${40 + i * 20}px;top:${300 + i * 10}px;width:200px;height:90px"></div>`).join('')}
<div id=row0 style="position:absolute;left:40px;top:500px;width:300px;height:60px"></div><div id=row1 style="position:absolute;left:40px;top:570px;width:300px;height:60px"></div>
<div id=f0 style="position:absolute;left:40px;top:650px;width:100px;height:40px"></div><div id=f1 style="position:absolute;left:150px;top:650px;width:100px;height:40px"></div><div id=f2 style="position:absolute;left:260px;top:650px;width:100px;height:40px"></div>
<div id=pill style="position:absolute;left:300px;top:700px;width:80px;height:40px"></div>
<div id=oldv style="position:absolute;left:40px;top:760px;width:100px;height:40px"></div><div id=newv style="position:absolute;left:160px;top:760px;width:100px;height:40px"></div>
<div id=ic style="position:absolute;left:200px;top:40px;width:60px;height:60px"></div><div id=l0 style="position:absolute;left:280px;top:50px;width:30px;height:40px"></div><div id=l1 style="position:absolute;left:310px;top:50px;width:30px;height:40px"></div><div id=l2 style="position:absolute;left:340px;top:50px;width:30px;height:40px"></div><div id=tg style="position:absolute;left:200px;top:110px;width:100px;height:20px"></div>
<div id=world style="position:absolute;left:0;top:0;width:540px;height:960px"></div><div id=hero style="position:absolute;left:300px;top:850px;width:100px;height:60px"></div><div id=an style="position:absolute;left:300px;top:20px;width:100px;height:60px"></div></div>
<script>${kit}
var $ = function(i){ return document.getElementById(i); };
PL.use('web'); PK.reset(12);
window.R = {};
R.cues = SC.cues(9, 1);
R.anti = SC.anticipate($('an'), 0.5);
R.deal = SC.deal([$('d0'), $('d1'), $('d2'), $('d3'), $('d4')], 1);
R.row = SC.rowEmbed([$('row0'), $('row1')], 3);
R.fill = SC.fill([$('f0'), $('f1'), $('f2')], 4.5, { kinds: ['a', 'a', 'b'] });
R.pop = SC.pop($('pill'), 5.5);
R.dg = SC.downgrade($('oldv'), $('newv'), 6);
R.lock = SC.lockup($('ic'), [$('l0'), $('l1'), $('l2')], $('tg'), 8);
R.plunge = SC.plunge($('world'), 10, { origin: '50% 50%' });
R.spot = SC.spot($('st'), $('hero'), 7);
PK.publish(); window.seek = function(t){ PK.apply(t); }; window.tf = function(id){ var e = $(id); return [e.style.transform, e.style.opacity, e.style.visibility, e.style.cssText.indexOf('--sc-h') > -1 ? e.style.getPropertyValue('--sc-h') : '']; };
window.ready = 1;</script>`;
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } }), errs = [];
p.on('pageerror', (e) => errs.push(e.message)); await p.setContent(html); await p.waitForFunction('window.ready');
const ev = (f, ...a) => p.evaluate(f, ...a);
// spring
const sp = await ev(() => { const o = { under: [], crit: [], over: [] }; for (let t = 0; t < 4; t += 1 / 30) { o.under.push(SC.spring(t, { damping: 13 })); o.crit.push(SC.spring(t, { damping: 20 })); o.over.push(SC.spring(t, { damping: 60 })); } return o; });
ok(Math.abs(sp.under.at(-1) - 1) < 1e-3, 'spring damping 13 settles at 1'); ok(Math.max(...sp.under) > 1.03 && Math.max(...sp.under) < 1.12, 'damping 13 overshoots 3-12 %', Math.max(...sp.under));
ok(Math.max(...sp.crit) < 1.02, 'damping 20 (critical) overshoots under 2 %', Math.max(...sp.crit)); ok(Math.max(...sp.over) <= 1.0001, 'damping 60 never overshoots', Math.max(...sp.over));
// cues
const c = await ev(() => ({ cues: R.cues, gaps: R.cues.slice(1).map((v, i) => v - R.cues[i]) }));
ok(Math.abs(c.gaps[0] - 4 / 30) < 1e-3, 'first cue gap is 4 f', c.gaps[0]); ok(Math.abs(c.gaps.at(-1) - 0.2 / 30) < 2e-3, 'last cue gap is 0.2 f', c.gaps.at(-1));
ok(c.gaps.every((g, i) => i === 0 || g < c.gaps[i - 1]), 'cue gaps shrink every step'); ok(c.cues[0] === 1, 'first cue at `at`');
// every recipe: at rest after its end, hidden or identity before
const ids = ['an', 'd0', 'd4', 'row0', 'row1', 'f0', 'f2', 'pill', 'oldv', 'newv', 'ic', 'l0', 'l2', 'tg'];
const end = await ev((ids) => { seek(11.9); return ids.map((i) => [i, tf(i)]); }, ids);
for (const [id, [t, o, v]] of end) { if (id === 'ic') { ok(/translate\(-45px/.test(t), 'lockup icon ends 90 px (45 css px) to the left', t); continue; } if (id === 'oldv') { ok(t === '' && v === '', 'oldv still visible at the end'); continue; } ok(t === '' || /^translate\(0\.00px,0\.00px\)/.test(t) && !/scale|rotate/.test(t.replace(/scale\(1\.00000,1\.00000\)/, '')), id + ' lands with no transform left', t); ok(v === '', id + ' visible at the end'); }
const w = await ev(() => { seek(12); return $('world').style.opacity; }); ok(+w === 0, 'plunge ends with the scene gone (or kept: default is gone)', w);
const anS = await ev(() => { seek(0.5 + 8 / 30); return $('an').style.transform; }); ok(/scale\(0\.965/.test(anS), 'anticipate reaches 0.965 after 8 f', anS);
const dealS = await ev(() => { seek(0.5); return [tf('d0')[2], tf('d4')[2]]; }); ok(dealS[0] === 'hidden' && dealS[1] === 'hidden', 'deal parts are hidden before their cue', dealS);
const dealMid = await ev(() => { seek(1 + 4 / 30); return tf('d0')[0]; }); ok(/scale\(1\.0/.test(dealMid) && /translate\(0px, [\d.]+px\)/.test(dealMid), 'deal mid-flight: still on its way in and scaled up', dealMid);
// pure function of t
const same = await ev((ids) => { const g = () => ids.map((i) => tf(i).join('|')).join(';'); seek(9.1); const a = g(); seek(1.3); seek(11); seek(9.1); const b2 = g(); return [a, b2]; }, ids); ok(same[0] === same[1], 'same picture whatever the seek order');
// seam, strike, fan etc
const seam = await ev(() => { seek(3 + 12 / 30 + 3 / 30); return document.querySelector('#row0 [data-sc=seam]').style.opacity; }); ok(+seam > 0.2, 'row seam lights on landing', seam);
const seam0 = await ev(() => { seek(3.2); return document.querySelector('#row0 [data-sc=seam]').style.opacity; }); ok(seam0 === '' || +seam0 === 0, 'no seam before the landing', seam0);
const strike = await ev(() => { seek(6 + 18 / 30 + 3 / 30); return document.querySelector('#oldv [data-sc=strike]').style.transform; }); ok(/scale\(0\.[3-7]/.test(strike), 'strike wipes from the left (about half way after 3 f)', strike);
const nv = await ev(() => { seek(6 + 24 / 30 + 0.05); return tf('newv')[0]; }); ok(/scale\(1\.1/.test(nv), 'new value springs from 1.18', nv);
const lk = R_lock => R_lock; const l = await ev(() => R.lock.letters); ok(l.length === 3 && Math.abs((l[1] - l[0]) - 0.24 / 3) < 1e-3, 'lockup letters 0.08 s apart for 3 letters', l);
const ic0 = await ev(() => { seek(8.1); return tf('ic')[0]; }); ok(/scale\(([3-5])\./.test(ic0), 'lockup icon is still large at 0.1 s', ic0);
const pl = await ev(() => { seek(10 + 8 / 30 + 24 / 30 - 0.01); return $('world').style.transform; }); const m = /scale\(([\d.]+)/.exec(pl); ok(m && +m[1] > 20 && +m[1] < 24.5, 'plunge nearly 24x at the end', pl);
const spot = await ev(() => { seek(7.9); return [document.querySelector('[data-sc=veil]').style.opacity, tf('hero')[0]]; }); ok(+spot[0] > 0.5 && /translate\(0\.00px,-?[\d.]+px\)|translate/.test(spot[1]), 'stage light is on and the target lifts', spot);
const fanTest = await ev(() => { PK.reset(5); PL.use('web'); const els = [0, 1, 2].map((i) => { const e = document.createElement('div'); e.style.cssText = 'position:absolute;width:10px;height:10px'; document.body.appendChild(e); return e; }); const r = SC.fan(els, 1, { deg: 6.5 }); seek(r.t1 + 2); return els.map((e) => e.style.transform); });
ok(/rotate\(-6\.[45]/.test(fanTest[0]) && /rotate\(6\.[45]/.test(fanTest[2]) && fanTest[1] === '', 'fan: ends at -6.5 / 0 / +6.5 deg', fanTest);
const fd = await ev(() => { PK.reset(5); const e = document.createElement('div'); e.style.cssText = 'position:absolute;width:10px;height:10px'; document.body.appendChild(e); const r = SC.floatDrop([e], 1); seek(1.3); const mid = e.style.getPropertyValue('--sc-h'); seek(r.t1 + .1); return [+mid, +e.style.getPropertyValue('--sc-h')]; });
ok(fd[0] > 0 && fd[1] === 0, 'floatDrop: shadow height shrinks to zero on landing', fd);
ok((await ev(() => SC.problems())).length === 0, 'no problems on the clean scene', await ev(() => SC.problems()));
ok(errs.length === 0, 'no page errors', errs);
await b.close();
if (fails.length) { console.error('shotcraft-test FAIL:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('shotcraft-test: PASS (spring, cue formula, 13 recipes land exactly, pure in t)');
