// Test of the kit sound (scripts/kit/kitsound.js), 13 Dec 2026 (client, on reel 75: "sounds as things happen on the screen without breaking the audio apart";
// "edges do not glow as the objects start to play"): a scene planned with PB (deal, become, travel with a burst, into) and looped relays gets
//   a sound on every beat, the hand cue the scene placed wins over the kit's, at most 3 element sounds in any second, air sounds 0.6 s apart,
//   a looped act sounding again on one object only after 2.5 s, the moment count (80 %+), the room tone and the caption key words in the mix block,
//   the world and the act actors marked for ELEMENT SOUND, a coloured edge light (never near-white, 30 % alpha, never on a box over 45 % of the frame);
//   and PS.off() adds nothing. Needs Playwright's Chromium (SKIP, said aloud, without it).
import { readFileSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('kit-sound-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'look.js', 'shotcraft.js', 'beats.js', 'kitsound.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const dir = mkdtempSync(join(tmpdir(), 'kitsound-')), fails = [];
const ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const body = `<div id=st style="position:absolute;left:0;top:0;width:540px;height:960px">
<div id=tA style="position:absolute;left:60px;top:300px;width:120px;height:120px;background:#6a5acd;border-radius:24px"></div>
<div id=tB style="position:absolute;left:210px;top:300px;width:120px;height:120px;background:#6a5acd;border-radius:24px"></div>
<div id=tC style="position:absolute;left:360px;top:300px;width:120px;height:120px;background:#6a5acd;border-radius:24px"></div>
<div id=win style="position:absolute;left:40px;top:260px;width:460px;height:300px;background:#3b3570;border-radius:30px"><div id=wbar style="position:absolute;left:20px;top:16px;width:200px;height:24px;background:#8a80d0;border-radius:12px"></div></div>
<div id=slot style="position:absolute;left:200px;top:700px;width:140px;height:110px;background:#2a2550;border-radius:22px"></div>
<div id=file style="position:absolute;left:225px;top:712px;width:90px;height:86px;background:#e2c993;border-radius:14px"></div>
<div id=end style="position:absolute;left:70px;top:300px;width:400px;height:260px;background:#5fd6ad;border-radius:30px"></div>
<div id=huge style="position:absolute;left:0;top:0;width:540px;height:900px;opacity:0"></div></div>`;
const html = (script) => `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016">${body}<script>${kit}
var DUR = 14; window.DUR = DUR; var $ = function(id){ return document.getElementById(id); };
PK.reset(DUR); PB.install(); PL.install(); PS.install(); PL.use('web', { accent: '#ffffff' });
window.CUES = { dur: DUR, cues: [{ t: .44, k: 'pop', g: 1, hand: 1 }], mix: { duck: 8 }, bed: { bpm: 100, origin: 0, chords: [[45, 57, 64, 67, 71]] } };
${script}
PB.style('glide'); PB.world($('st'), { cols: 5, rows: 8, scale: 1.3, seed: 3 });
PL.captions($('st'), [{ w: 'files', s: 1, e: 1.4 }, { w: 'land', s: 1.5, e: 1.9 }], { y: .8, keys: [{ word: 'land', at: 1.55 }] });
PB.plan([
  { kind: 'deal', at: .3, els: [$('tA'), $('tB'), $('tC')] },
  { kind: 'become', at: 3, from: $('tB'), to: $('win'), inner: [$('wbar')], leave: [$('tA'), $('tC')] },
  { kind: 'deal', at: 4.2, els: [$('slot')] },
  { kind: 'travel', at: 6, el: $('file'), from: $('win'), slot: $('slot'), reward: 'burst' },
  { kind: 'into', at: 9, out: [$('win'), $('slot'), $('file')], 'in': [$('end')] }
], { dur: DUR });
PB.relay([{ kind: 'pop', el: $('tA') }, { kind: 'nudge', el: $('tC') }, { kind: 'tap', el: $('tB') }], { from: .9, until: 2.95, loop: true });
PB.relay([{ kind: 'pop', el: $('slot') }, { kind: 'emit', el: $('slot'), n: 4 }, { kind: 'scan', el: $('win') }], { from: 6.6, until: 8.9, loop: true });
PB.relay([{ kind: 'pop', el: $('end') }, { kind: 'tap', el: $('end') }, { kind: 'glow', el: $('end') }, { kind: 'nudge', el: $('end') }], { from: 9.4, until: 13.8, loop: true });
PB.act('pop', 12, { el: $('huge') });
PK.publish(); window.seek = function(t){ PK.apply(t); }; window.seek(0); document.documentElement.setAttribute('data-ready', 1);</script>`;
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } }), errs = [];
p.on('pageerror', (e) => errs.push(e.message));
const load = async (script) => { const f = join(dir, 'k' + Math.random().toString(36).slice(2) + '.html'); writeFileSync(f, html(script)); await p.goto('file://' + f); await p.waitForFunction(() => document.documentElement.dataset.ready);
  return p.evaluate(() => { const E = [...document.querySelectorAll('*')].filter((n) => /--ps-light/.test(n.style.boxShadow)), M = new Map();   // the light is the object's own shadow (13 Dec 2026)
    let amax = 0, stack = 0; for (let t = 0; t < 14; t += 1 / 30) { window.seek(t); E.forEach((n) => { const v = n.style.getPropertyValue('--ps-light'), m = v.match(/rgba\([^)]*,\s*([\d.]+)\)/); const a = m ? +m[1] / .9 : 0;
      if (a > .02 && (window.PEDGE || []).some((x) => x.el === n && t >= x.t0 && t <= x.t1)) stack++;
      if (a > (M.get(n) || { a: -1 }).a) M.set(n, { a, sh: v }); amax = Math.max(amax, a); }); }
    const L = E.map((n) => { const r = n.getBoundingClientRect(); return { sh: (M.get(n) || {}).sh || '', a: r.width * r.height }; });
    return { C: window.CUES, L, amax, stack, world: [...document.querySelectorAll('[data-pl=world]')].every((n) => n.closest('[data-sfx]')), actors: [...document.querySelectorAll('[data-pl=actor]')].every((n) => n.getAttribute('data-sfx') || n.closest('[data-sfx=tree]')), pbc: PB.cues() }; }); };
const r = await load('');
ok(!errs.length, 'page errors', errs);
const C = r.C, kitc = C.cues.filter((c) => c.kit), DET = new Set(['tick', 'blip', 'snap', 'touch', 'tap', 'click', 'pop', 'rustle']), AIR = new Set(['move', 'swish', 'shimmer']);
for (const k of ['become', 'travel', 'into']) ok(kitc.some((c) => c.kit === k), 'the ' + k + ' beat gets a kit sound');
ok(kitc.some((c) => c.kit === 'travel' && c.k === 'hit' && c.accent) && kitc.some((c) => c.kit === 'travel' && c.k === 'move' && c.x2 != null), 'a travel gets air that follows the flight and a burst landing (accent hit)');
ok(!kitc.some((c) => Math.abs(c.t - .44) < .12) && C.cues.some((c) => c.hand), 'the scene\'s hand cue wins over the kit\'s at the same moment');
const det = C.cues.filter((c) => DET.has(c.k)).map((c) => c.t).sort((a, b) => a - b), dens = Math.max(...det.map((a) => det.filter((u) => u >= a && u < a + 1).length));
ok(dens <= 3, 'at most 3 element sounds in any second', dens);
const air = C.cues.filter((c) => AIR.has(c.k)).map((c) => c.t).sort((a, b) => a - b); ok(air.every((t, i) => !i || t - air[i - 1] >= .6 - 1e-6), 'air sounds 0.6 s apart', air);
// 14 Dec kit round: inside 2.5 s a looped act keeps a SOFT rhythm (a third of the level, at most every 0.8 s) instead of going silent
const reps = {}, softs = {}; let repBad = 0, softN = 0; kitc.filter((c) => !/deal|become|travel|into/.test(c.kit)).forEach((c) => { const k = c.kit + c.k + c.kid;
  if (c.soft) { softN++; if (softs[k] != null && c.t - softs[k] < .8 - 1e-6) repBad++; softs[k] = c.t; return; }
  if (reps[k] != null && c.t - reps[k] < 2.4 && c.kit !== 'arrive') repBad++; reps[k] = c.t; });
ok(!repBad, 'a looped act sounds full again only after 2.5 s, softly in between (0.8 s+ apart)', repBad);
ok(softN > 0 && kitc.filter((c) => c.soft).every((c) => c.g <= .4), 'looped acts keep a soft rhythm at a third of the level', softN);
ok(C.moments && C.moments.m >= 15 && C.moments.n / C.moments.m >= .8, 'the moment count is set and 80 %+ carry a sound', C.moments);
ok(C.mix.tone === -38 && C.mix.duck === 8 && C.mix.keys && C.mix.keys.includes(1.55) && C.mix.key_db === 6, 'the mix block carries the room tone and the caption key words', C.mix);
ok(r.world && r.actors, 'the world and the act actors are marked for ELEMENT SOUND');
ok(r.L.length >= 3, 'objects starting to play get an edge light (fewer since 14 Dec: it stands aside where a glow, rim or ring owns the edge)', r.L.length);
ok(r.stack === 0, 'one edge at a time: the edge light never shows while a PB glow, PA rim or PL ring owns the same object (client 14 Dec)', r.stack);
ok(r.L.every((l) => !/255, 255, 255|#fff|white/i.test(l.sh)), 'the edge light is never white (a white accent falls back to a coloured one)', r.L.map((l) => l.sh)[0]);
ok(r.L.every((l) => l.a < .45 * 540 * 960), 'no edge light on a box over 45 % of the frame');
ok(r.amax > .2 && r.amax <= .301, 'the edge light peaks at 30 % alpha', r.amax);
const o = await load('PS.off();');
ok(!o.C.cues.some((c) => c.kit) && !o.C.moments && o.L.length === 0, 'PS.off() adds no cue, no light and no count');
await b.close();
if (fails.length) { console.log('kit-sound-test: FAIL\n  ' + fails.join('\n  ')); process.exit(1); }
console.log(`kit-sound-test: PASS (${kitc.length} kit cues, ${C.moments.n} of ${C.moments.m} moments sounded, ${r.L.length} edge lights, densest second ${dens})`);
