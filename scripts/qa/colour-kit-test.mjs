// Test of colour design + edge polish (scripts/kit/colour.js, 17 Dec 2026; design/kit-upgrades.md K3) and the scene light's size order (PX.sizes):
//   PC.use paints the data-pc roles from the set (ground gradient, hero gradient + ink), the hero gets edge polish (specular line, rim, tinted
//   contact shadow, its own glow) and a light pool on the ground that follows it frame by frame; PC.golden makes Ref 41's roles (accent = hue -
//   137.5 deg); two sets differ; PX takes the set's accent as its light; PX.sizes flags a side object near the hero's size and passes a small one.
import { readFileSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('colour-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'finish.js', 'look.js', 'shotcraft.js', 'beats.js', 'kitsound.js', 'light.js', 'codeact.js', 'colour.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const dir = mkdtempSync(join(tmpdir(), 'pccol-')), fails = [];
const ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const body = `<div id=st data-pc=ground style="position:absolute;left:0;top:0;width:540px;height:960px;background:#222">
<div id=hero data-hero=1 data-pc=hero style="position:absolute;left:150px;top:360px;width:240px;height:240px;border-radius:30px;background:#888"><b id=t data-pc=ink>Hi</b></div>
<div id=small style="position:absolute;left:420px;top:180px;width:70px;height:70px;border-radius:16px;background:#333"></div>
<div id=big style="position:absolute;left:20px;top:700px;width:220px;height:200px;border-radius:24px;background:#333"></div></div>`;
const html = (use) => `<!doctype html><meta charset=utf-8><body style="margin:0">${body}<script>${kit}
var DUR = 4; window.DUR = DUR; var $ = function(id){ return document.getElementById(id); };
PK.reset(DUR); PB.install(); PL.install(); PS.install(); PX.install(); PT.install(); PC.install();
window.CUES = { dur: DUR, cues: [], mix: {}, bed: { bpm: 100, origin: 0, chords: [[45, 57, 64]] } };
${use}
PK.fx($('hero'), function(t){ $('hero').style.left = (150 + t * 20) + 'px'; });
PK.publish(); window.seek = function(t){ PK.apply(t); }; window.render = window.seek; window.seek(0);
</script>`;
const b = await chromium.launch();
try {
  const p = await b.newPage({ viewport: { width: 540, height: 960 } }); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  const f = join(dir, 'a.html'); writeFileSync(f, html("PC.use('r40-graphite-cobalt');")); await p.goto('file://' + f);
  const r = await p.evaluate(() => { const h = document.getElementById('hero'), cs = getComputedStyle(h), g = getComputedStyle(document.getElementById('st'));
    return { set: window.PC_SET, hbg: cs.backgroundImage, ink: getComputedStyle(document.getElementById('t')).color, sh: cs.boxShadow, spec: !!h.querySelector('.pc-spec'), gbg: g.backgroundImage,
      pool: !!document.querySelector('.pc-pool'), px: PX.on().color }; });
  ok(!errs.length, 'no page errors', errs);
  ok(r.set && r.set.id === 'r40-graphite-cobalt' && /Ref 40/.test(r.set.from), 'the set in use is named with its reference (window.PC_SET)', r.set);
  ok(/linear-gradient/.test(r.hbg) && /52, 86, 230/.test(r.hbg), 'the hero is painted with the set\'s hero gradient', r.hbg.slice(0, 80));
  ok(/239, 237, 225/.test(r.ink), 'text on the dark cobalt hero is set light (ink follows the hero\'s lightness)', r.ink);
  ok(/linear-gradient/.test(r.gbg) && /18, 20, 22/.test(r.gbg), 'the ground takes the set\'s ground gradient', r.gbg.slice(0, 60));
  ok(/inset/.test(r.sh) && (r.sh.match(/rgba?\(/g) || []).length >= 5 && r.spec, 'the hero has edge polish: specular line, inner shade, rim, contact shadow, glow and the top sweep', r.sh.slice(0, 120));
  ok(r.pool, 'the hero throws a light pool on the ground');
  ok(await p.evaluate(() => PF.grades.web.lift === .5), 'the web finish grade lift is held at .5 (no grey streaks or rings)');
  ok(r.px && r.px !== '#e0784a', 'the scene light takes its colour from the set', r.px);
  const x0 = await p.evaluate(() => { window.seek(0); return document.querySelector('.pc-pool').style.transform; });
  const x1 = await p.evaluate(() => { window.seek(3); return document.querySelector('.pc-pool').style.transform; });
  ok(x0 !== x1, 'the pool follows the hero as it moves', [x0, x1]);
  const sz = await p.evaluate(() => PX.sizes({ dur: 4, step: .5 }));
  ok(sz.length === 1 && sz[0].id === '#big' && sz[0].ratio > .45, 'size order: the side object near the hero\'s size is flagged, the small one is not', sz);
  const g = join(dir, 'b.html'); writeFileSync(g, html("PC.use(PC.golden('#24b3a7'));")); await p.goto('file://' + g);
  const q = await p.evaluate(() => ({ s: PC.set(), a: PC._hsb(PC.set().accent)[0], m: PC._hsb('#24b3a7')[0] }));
  ok(Math.abs(((q.m - 137.5 + 360) % 360) - q.a) < 4, 'PC.golden puts the accent at hue - 137.5 deg (Ref 41)', q);
  ok(q.s.hero[0] === '#24b3a7' && q.s.ground[1] !== '#111320', 'the golden set builds its own hero and tinted ground', q.s);
  const n = join(dir, 'n.html'); writeFileSync(n, html('')); await p.goto('file://' + n);
  ok(await p.evaluate(() => !window.PC_SET && /inset/.test(getComputedStyle(document.getElementById('hero')).boxShadow)), 'without PC.use the colours stay the scene\'s own, but the hero still gets edge polish');
  const u = join(dir, 'u.html'); writeFileSync(u, html("PC.use('nope');")); await p.goto('file://' + u);
  ok(await p.evaluate(() => window.PK_PROBLEMS.some((x) => /no colour set "nope"/.test(x))), 'an unknown set is reported');
} finally { await b.close(); }
if (fails.length) { console.error('FAIL colour-kit-test:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('colour-kit-test: ok');
