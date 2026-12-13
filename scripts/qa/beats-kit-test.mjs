// Test of the beat planner (scripts/kit/beats.js) and the MOTION check (scripts/qa/motion-grammar.mjs), 13 Dec 2026:
//   a scene planned with PB (deal -> become -> travel with a reward -> into) passes MOTION with no finding and PB reports no plan problem;
//   the same objects animated the old way (all on screen at 0 s, an in-place crossfade, a flight that leaves the frame and lands with nothing, one set
//   for the whole reel) is flagged on M1, M2, M3, M4, M5 and M6 (no world: sparse); and the plan rules fire (a travel with no reward, no form change for over 9 s).
// Needs Playwright's Chromium (SKIP, said aloud, without it).
import { readFileSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('beats-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'look.js', 'shotcraft.js', 'beats.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const dir = mkdtempSync(join(tmpdir(), 'beats-')), fails = [];
const ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const body = `<div id=st style="position:absolute;left:0;top:0;width:540px;height:960px">
<div id=tA style="position:absolute;left:60px;top:300px;width:140px;height:140px;background:#6a5acd;border-radius:24px"></div>
<div id=tB style="position:absolute;left:200px;top:300px;width:140px;height:140px;background:#6a5acd;border-radius:24px"></div>
<div id=tC style="position:absolute;left:350px;top:300px;width:140px;height:140px;background:#6a5acd;border-radius:24px"></div>
<div id=win style="position:absolute;left:40px;top:260px;width:460px;height:300px;background:#3b3570;border-radius:30px"><div id=wbar style="position:absolute;left:20px;top:16px;width:200px;height:24px;background:#8a80d0;border-radius:12px"></div></div>
<div id=slot style="position:absolute;left:200px;top:700px;width:140px;height:110px;background:#2a2550;border-radius:22px"></div>
<div id=file style="position:absolute;left:225px;top:712px;width:90px;height:86px;background:#e2c993;border-radius:14px"></div>
<div id=end style="position:absolute;left:70px;top:300px;width:400px;height:260px;background:#5fd6ad;border-radius:30px"></div></div>`;
const page = (name, script) => { const f = join(dir, name + '.html'); writeFileSync(f, `<!doctype html><meta charset=utf-8><body style="margin:0;background:#0e1016">${body}<script>${kit}
var DUR = 14; window.DUR = DUR; var $ = function(id){ return document.getElementById(id); };
PK.reset(DUR); PB.install(); PL.install(); PL.use('web');
${script}
PK.publish(); window.seek = function(t){ PK.apply(t); }; window.seek(0); document.documentElement.setAttribute('data-ready', 1);</script>`);
  writeFileSync(join(dir, name + '.json'), JSON.stringify({ name, seek: f, dur: 14 })); return join(dir, name + '.json'); };
const good = page('good', `PB.style('glide'); PB.world($('st'), { cols: 5, rows: 8, scale: 1.3, seed: 3 });
PB.plan([
  { kind: 'deal', at: .3, els: [$('tA'), $('tB'), $('tC')] },
  { kind: 'become', at: 3, from: $('tB'), to: $('win'), inner: [$('wbar')], leave: [$('tA'), $('tC')] },
  { kind: 'deal', at: 4.2, els: [$('slot')] },
  { kind: 'travel', at: 6, el: $('file'), from: $('win'), slot: $('slot'), reward: 'burst' },
  { kind: 'into', at: 9, out: [$('win'), $('slot'), $('file')], 'in': [$('end')] }
], { dur: DUR });
PB.relay([{ kind: 'pop', el: $('tA') }, { kind: 'nudge', el: $('tC') }, { kind: 'tap', el: $('tB') }], { from: .9, until: 2.95, loop: true });
PB.relay([{ kind: 'pop', el: $('win') }, { kind: 'tap', el: $('win') }, { kind: 'nudge', el: $('win') }], { from: 3.8, until: 5.9, loop: true });
PB.relay([{ kind: 'pop', el: $('slot') }, { kind: 'emit', el: $('slot'), n: 4 }, { kind: 'scan', el: $('win') }], { from: 6.6, until: 8.9, loop: true });
PB.relay([{ kind: 'pop', el: $('end') }, { kind: 'tap', el: $('end') }, { kind: 'emit', el: $('end'), kind2: 1 }, { kind: 'nudge', el: $('end') }], { from: 9.4, until: 13.8, loop: true });`);
const bad = page('bad', `PK.fx($('win'), function(t){ var k = Math.min(1, Math.max(0, (t - 2) / .5)); return { o: k }; });   // fades in in place over the tiles
PK.fx($('file'), function(t){ var k = Math.min(1, Math.max(0, (t - 6) / .4)); return { tx: -180 * k - 200 * Math.sin(Math.PI * k), ty: -300 * k }; });   // leaves the frame on the way, lands with nothing
PK.fx($('end'), function(){ return { o: 0 }; }); PK.fx($('win'), function(t){ return t >= 9 ? { o: 0 } : null; });   // blinks out
PB.plan([{ kind: 'travel', at: 11, el: $('end'), from: $('slot'), reward: 'none' }], { dur: DUR });   // #end stays hidden: only the plan rule is tested here`);
const run = (cfg) => { const k = spawnSync('node', [new URL('./motion-grammar.mjs', import.meta.url).pathname, cfg, '--out', cfg + '.motion.json'], { encoding: 'utf8', env: { ...process.env, PW_FROM: new URL('../../node_modules/', import.meta.url).pathname } });
  return { line: (k.stdout || '') + (k.stderr || ''), m: (() => { try { return JSON.parse(readFileSync(cfg + '.motion.json', 'utf8')).motion; } catch { return null; } })() }; };
const g = run(good), x = run(bad);
ok(g.m && /OWNERCHECK MOTION PASS/.test(g.line), 'planned scene: MOTION PASS', g.line.slice(0, 400));
ok(x.m && x.m.findings.M1.some((f) => /fades in in place/.test(f)), 'old-way scene: M1 in-place fade flagged', x.m && x.m.findings);
ok(x.m && x.m.findings.M1.some((f) => /win vanishes/.test(f)), 'old-way scene: M1 a tile that blinks out is flagged', x.m && x.m.findings);
ok(x.m && x.m.findings.M2.length > 0, 'old-way scene: M2 flight outside the frame flagged', x.m && x.m.findings);
ok(x.m && x.m.findings.M3.length > 0, 'old-way scene: M3 landing with no reward flagged', x.m && x.m.findings);
ok(x.m && x.m.findings.M4.length > 0, 'old-way scene: M4 everything at 0 s flagged', x.m && x.m.findings);
ok(x.m && x.m.findings.M5.length > 0, 'old-way scene: M5 one set held flagged', x.m && x.m.findings);
ok(g.m && g.m.sparse_moments === 0, 'planned scene with PB.world: M6 no sparse moment', g.m && [g.m.coverage_mean, g.m.findings.M6]);
ok(g.m && g.m.lonely_holds === 0, 'planned scene with relays: M7 no lonely hold', g.m && g.m.findings.M7);
ok(x.m && x.m.findings.M7.length > 0, 'old-way scene: M7 lonely holds flagged', x.m && x.m.findings.M7);
ok(x.m && x.m.findings.M6.length > 0, 'old-way scene (no world): M6 sparse frames flagged', x.m && x.m.findings.M6);
const b = await chromium.launch(), probs = {};
for (const n of ['good', 'bad']) { const p = await b.newPage({ viewport: { width: 540, height: 960 } }), errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.goto('file://' + join(dir, n + '.html')); await p.waitForSelector('html[data-ready]', { state: 'attached' }); probs[n] = await p.evaluate(() => { const r = { pb: PB.problems(), cues: PB.cues(), all: window.PK_PROBLEMS, style: window.PB_STYLE, acts: PB.acts().length, actors: document.querySelectorAll('[data-pl=actor]').length }; PK.reset(14); r.after = document.querySelectorAll('[data-pl=actor]').length; return r; });
  ok(!errs.length, n + ': no page error', errs); await p.close(); }
await b.close();
ok(probs.good.pb.length === 0, 'planned scene: no plan problem', probs.good.pb);
ok(probs.good.cues.length >= 6, 'planned scene: cues for the sound designer (3 deals, become, slot, travel, into)', probs.good.cues);
ok(probs.good.all.filter((s) => /^PB:|become|deal at/.test(s)).length === 0, 'planned scene: PK_PROBLEMS carries no plan problem', probs.good.all);
ok(probs.good.style === 'glide', 'PB.style sets the motion palette', probs.good.style);
ok(probs.good.acts >= 6 && probs.good.actors > 0, 'PB.relay chains acts with kit actors', [probs.good.acts, probs.good.actors]);
ok(probs.good.after === 0, 'a rebuild (PK.reset) removes the last build\'s actors', probs.good.after);
ok(probs.bad.pb.some((s) => /no reward/.test(s)), 'plan rule: a travel with no reward is reported', probs.bad.pb);
ok(probs.bad.pb.some((s) => /no form change/.test(s)), 'plan rule: no form change for over 9 s is reported', probs.bad.pb);
ok(probs.bad.pb.some((s) => /no world layer/.test(s)), 'plan rule: a plan with no PB.world is reported', probs.bad.pb);
ok(probs.bad.all.some((s) => /no reward/.test(s)), 'plan problems are merged into window.PK_PROBLEMS', probs.bad.all.slice(0, 5));
if (fails.length) { console.error('beats-kit-test: FAIL\n  ' + fails.join('\n  ')); process.exit(1); }
console.log('beats-kit-test: PASS (planned scene passes MOTION with no finding; the old way is flagged on M1-M7; styles and relays work; the world fills the frame; plan rules and cues work)');
