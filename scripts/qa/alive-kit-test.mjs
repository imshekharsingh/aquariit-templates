// Test of the alive kit (scripts/kit/alive.js): a flow-in that travels with overshoot and settles, a reaction within 2 frames, an edge light on its word,
// idle life in a hold, and PA.problems() catching a pop (no source) and a hold over 1.5 s. Needs Playwright's Chromium (SKIP, said aloud, without it).
import { readFileSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('alive-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'alive.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n');
const box = (id, l, t, w, h) => `<div id=${id} style="position:absolute;left:${l}px;top:${t}px;width:${w}px;height:${h}px;background:#888;border-radius:14px"></div>`;
const html = `<!doctype html><meta charset=utf-8><body style="margin:0">${box('src', 20, 20, 80, 60)}${box('a', 300, 500, 200, 120)}${box('b', 100, 300, 100, 100)}${box('c', 250, 150, 100, 100)}<script>${kit.replace(/<\/script/gi, '<\\/script')}
var DUR = 10; PK.reset(DUR); PA.install();
PA.alive(document.getElementById('a'), { source: document.getElementById('src'), land: 2, word: 3, until: DUR, id: 'a' });
PA.flowIn(document.getElementById('b'), null, { land: 4 });
PA.alive(document.getElementById('c'), { source: document.getElementById('src'), land: 2.5, until: 6, idle: false, id: 'c' });
PK.publish(); window.seek = function(t){ PK.apply(t); };</script>`;
const dir = mkdtempSync(join(tmpdir(), 'alive-')); writeFileSync(join(dir, 't.html'), html);
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } }), errs = []; p.on('pageerror', (e) => errs.push(e.message));
await p.goto('file://' + join(dir, 't.html'));
const r = await p.evaluate(() => { const a = document.getElementById('a'), at = (t) => { window.seek(t); const s = getComputedStyle(a); return { tf: s.transform, o: s.opacity, vis: s.visibility, f: s.filter }; };
  const sc = (t) => { const m = /matrix\(([^,]+)/.exec(at(t).tf); return m ? +m[1] : 1; };
  return { before: at(1), start: at(1.4), over: Math.max(sc(1.6), sc(1.7), sc(1.8)), settled: at(2.0), kick: sc(2.033), kickEnd: sc(2.9), rim: (() => { window.seek(3.2); return getComputedStyle(a.querySelector('[data-pa=rim]')).opacity; })(),
    rimOff: (() => { window.seek(5); return getComputedStyle(a.querySelector('[data-pa=rim]')).opacity; })(), idle: at(6).tf, prob: window.PK_PROBLEMS }; });
await b.close();
const ok = (c, m) => { if (!c) { console.error('FAIL alive-kit-test: ' + m, JSON.stringify(r)); process.exit(1); } };
ok(r.before.vis === 'hidden', 'the object is absent before its entrance');
ok(r.start.vis === 'visible' && /matrix/.test(r.start.tf), 'it is solid and away from its place when the travel starts');
ok(r.over > 1.003, 'overshoot (settles past its size, then back)');
ok(r.kick > 1.02 && Math.abs(r.kickEnd - 1) < .02, 'the reaction starts within 2 frames of arrival and settles');
ok(+r.rim > .5 && +r.rimOff === 0, 'the edge light swells on its word and is gone after');
ok(/matrix/.test(r.idle), 'idle life moves it in a hold');
ok(r.prob.some((x) => /^flowIn b: no source/.test(x)), 'a pop (no source) is reported');
ok(r.prob.some((x) => /^c: no life from/.test(x)), 'a hold over 1.5 s with no life is reported');
ok(!r.prob.some((x) => /^a:|flowIn a|edgeLight a|react a/.test(x)), 'a fully alive object has no problem: ' + r.prob.join(' | '));
ok(!errs.length, 'page errors: ' + errs.join('; '));
console.log('alive-kit-test: ok');
