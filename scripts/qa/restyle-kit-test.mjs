// Test of the in-place fix kit (scripts/kit/restyle.js, 20 Dec 2026; Ref 49 RS-49-1/2/4): PR.restyle keeps the element at its own style before
// its word, chains restyles in time order (each from where the last left it), lands exactly on o.to, the same picture whatever the seek order,
// a rebuild (PK.reset + the same calls again) gives the same picture; PR.mark adds one label + one dashed curve per target that draw after their
// time and are replaced (not doubled) on a rebuild; problems report early, fast and crowded changes. Needs Playwright's Chromium (SKIP without).
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('restyle-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'restyle.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const fails = [], ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const html = `<!doctype html><meta charset=utf-8><body style="margin:0;background:#131113"><div id=card style="position:absolute;left:100px;top:200px;width:300px;height:300px">
<div id=n style="position:absolute;left:150px;top:40px;font:400 20px sans-serif;color:#d0d0d0">EarPods</div><div id=b style="position:absolute;left:150px;top:200px;width:120px;height:30px;font:400 20px sans-serif;color:#fff;background:#555555">Add</div></div>
<script>${kit}
var $ = function(i){ return document.getElementById(i); };
window.build = function(){ PK.reset(10);
  PR.restyle($('n'), 2, { to: { size: 76, weight: 600, color: '#ffffff' } });
  PR.restyle($('n'), 4, { to: { size: 64 } });
  PR.restyle($('b'), 3, { to: { bg: '#1469cf', y: 20 }, d: .4 });
  PR.mark($('n'), 8, { label: '1 big element', side: 'left' }); PR.mark($('b'), 8.4, { label: 'medium', side: 'left' });
  PK.publish(); };
build(); window.at = function(t){ PK.apply(t); var n = getComputedStyle($('n')), b = getComputedStyle($('b'));
  return { size: n.fontSize, w: n.fontWeight, col: n.color, bg: b.backgroundColor, tf: $('b').style.transform, marks: document.querySelectorAll('[data-pr=mark]').length,
    labels: document.querySelectorAll('.pr-label').length, lab0: document.querySelector('.pr-label').style.opacity, off: document.querySelector('[data-pr=mark] mask path').getAttribute('stroke-dashoffset') }; };
window.ready = 1;</script>`;
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } }), errs = [];
p.on('pageerror', (e) => errs.push(e.message)); await p.setContent(html); await p.waitForFunction('window.ready');
const r = await p.evaluate(() => ({ before: at(1.9), mid: at(2.21), after1: at(2.6), after2: at(5), end: at(9.5), back: at(2.21), tl: PR.timeline(), pr: PR.problems(), cues: PR.cues() }));
ok(r.before.size === '20px' && r.before.col === 'rgb(208, 208, 208)' && r.before.bg === 'rgb(85, 85, 85)', 'own style before its word', r.before);
ok(parseFloat(r.mid.size) > 20 && parseFloat(r.mid.size) < 38, 'mid-change size between the two', r.mid.size);
ok(r.after1.size === '38px' && r.after1.w === '600' && r.after1.col === 'rgba(255, 255, 255, 1)' || r.after1.col === 'rgb(255, 255, 255)', 'lands on o.to (76 px at 1080 = 38 css px, 600, white)', r.after1);
ok(r.after2.size === '32px' && r.after2.w === '600', 'a second restyle starts from where the first left it and keeps its other properties', r.after2);
ok(r.after2.bg === 'rgb(20, 105, 207)' && /translate\(0(\.00)?px, ?10(\.00)?px\)/.test(r.after2.tf), 'the button takes the blue and moves 20 px at 1080', r.after2);
ok(r.back.size === r.mid.size, 'same picture whatever the seek order', [r.back.size, r.mid.size]);
ok(r.before.lab0 === '0' && (r.end.lab0 === '1' || r.end.lab0 === '') && +r.end.off < 1, 'labels hidden before their time, the curve fully drawn after', [r.before.lab0, r.end.lab0, r.end.off]);
ok(r.end.marks === 2 && r.end.labels === 2, 'one curve and one label per mark', r.end);
ok(r.pr.length === 0, 'no problems on the clean plan', r.pr);
ok(r.cues.length === 5 && r.cues[0].k === 'tick' && r.cues[4].k === 'touch', 'a tick per restyle and a touch per mark, in time order', r.cues);
const rb = await p.evaluate(() => { build(); return { a: at(2.21), e: at(9.5) }; });
ok(rb.a.size === r.mid.size && rb.e.marks === 2 && rb.e.labels === 2, 'a rebuild gives the same picture and does not double the marks', rb);
const bad = await p.evaluate(() => { PK.reset(10); var d = function(){ var e = document.createElement('div'); document.body.appendChild(e); return e; };
  PR.restyle(d(), 1, { to: { size: 40 } }); PR.restyle(d(), 3, { to: { size: 40 }, d: .15 }); PR.restyle(d(), 5, { to: { size: 40 } }); PR.restyle(d(), 5.05, { to: { size: 40 } }); PR.restyle(d(), 5.1, { to: { size: 40 } });
  PR.mark(d(), 7, { label: 'a' }); PR.mark(d(), 7.1, { label: 'b' }); return PR.problems(); });
ok(bad.some((x) => /before 1.5 s/.test(x)), 'an early restyle is reported', bad); ok(bad.some((x) => /reads as a jump/.test(x)), 'a fast restyle is reported', bad);
ok(bad.some((x) => /3 changes moving at once/.test(x)), 'three changes at once are reported', bad); ok(bad.some((x) => /within 0.25 s/.test(x)), 'marks too close are reported', bad);
const st = await p.evaluate(() => { PK.reset(10); var mk = function(fs){ var e = document.createElement('div'); e.style.cssText = 'position:absolute;font:500 ' + fs + 'px/1.2 sans-serif;width:400px'; e.textContent = 'Word'; document.body.appendChild(e); return e; };
  var a = mk(20), c = mk(20); PR.restyle(a, 2, { to: { size: 120 } }); PR.stack([a, c], { x: 40, top: 100, gap: 'base' }); PK.publish();
  PK.apply(1); var y0 = parseFloat(c.style.top); PK.apply(3); var y1 = parseFloat(c.style.top); PK.apply(1); return [y0, y1, parseFloat(c.style.top), a.style.left]; });
ok(st[1] > st[0] + 20 && st[2] === st[0] && st[3] === '20px', 'PR.stack: the piece below moves down as the one above grows, and back on an earlier seek', st);
const fw = await p.evaluate(() => { PK.reset(10); var w = document.createElement('div'); w.style.cssText = 'position:absolute;left:24px;top:400px;width:492px;height:120px;background:#333'; document.body.appendChild(w);
  PR.mark(w, 8, { label: 'grows with you', side: 'left' }); PK.publish(); PK.apply(9.5); var l = document.querySelector('.pr-label').getBoundingClientRect();
  return { x0: l.left, x1: l.right, y1: l.bottom, top: 400, pr: PR.problems() }; });
ok(fw.x0 >= 0 && fw.x1 <= 540 && fw.y1 <= fw.top, 'a near-full-width part: the label moves above it, inside the frame', fw);
ok(fw.pr.some((x) => /no room left/.test(x)), 'the side change is reported', fw.pr);
ok(errs.length === 0, 'no page errors', errs);
await b.close();
if (fails.length) { console.error('restyle-kit-test FAIL:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('restyle-kit-test: PASS (PR.restyle chains in place and lands, pure in t, rebuild-safe; PR.mark draws once per target; Ref 49 rules reported)');
