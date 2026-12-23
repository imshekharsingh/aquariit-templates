// Test of the rewind opening (scripts/kit/rewind.js, 23 Dec 2026; design/kit-upgrades.md K15): before the rewind the stage is untouched and the
// overlay hidden; at the peak the stage is desaturated and lifted and the tracking lines show; after it everything is back to identity; mid is
// the swap time; same picture whatever the seek order; a second build replaces the overlay; early / late / long rewinds are reported; PW.cues
// gives one 'rewind' sound. Needs Playwright's Chromium (SKIP, said aloud, without it).
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('rewind-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'rewind.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const fails = [], ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const html = `<!doctype html><meta charset=utf-8><body style="margin:0"><div id=dev style="position:absolute;left:60px;top:200px;width:420px;height:600px;background:#223;border-radius:30px"><p>page</p></div>
<script>${kit}
PW.install(); var $ = function(i){ return document.getElementById(i); };
window.build = function(){ PK.reset(8); window.R = PW.rewind($('dev'), 1.1); PK.publish(); };
build(); window.at = function(t){ PK.apply(t); var ov = document.querySelector('[data-pw=overlay]'); return { f: $('dev').style.filter, tf: $('dev').style.transform, op: ov.style.opacity, vis: ov.style.visibility, n: document.querySelectorAll('[data-pw=overlay]').length }; };
window.ready = 1;</script>`;
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } }), errs = [];
p.on('pageerror', (e) => errs.push(e.message)); await p.setContent(html); await p.waitForFunction('window.ready');
const s = await p.evaluate(() => ({ R, before: at(0.9), peak: at(R.mid), after: at(R.t1 + .1), back: at(R.mid), cues: PW.cues(), probs: PW.problems() }));
ok(s.R.mid === 1.375 && Math.abs(s.R.t1 - 1.65) < 1e-6, 'mid and end from at + d (0.55 s)', s.R);
ok(s.before.f === '' && s.before.tf === '' && s.before.vis === 'hidden', 'before: stage untouched, overlay hidden', s.before);
ok(/saturate\(0\.5[0-9]*\)/.test(s.peak.f) && /brightness\(1\.08/.test(s.peak.f) && +s.peak.op > .4, 'peak: stage desaturated and lifted, lines on', s.peak);
ok(s.after.f === '' && s.after.tf === '' && s.after.vis === 'hidden', 'after: back to identity', s.after);
ok(JSON.stringify(s.back) === JSON.stringify(s.peak), 'same picture whatever the seek order', [s.back, s.peak]);
ok(s.cues.length === 1 && s.cues[0].k === 'rewind' && s.cues[0].t === 1.08, 'one rewind sound just before the start', s.cues);
ok(s.probs.length === 0, 'no problems on a clean rewind', s.probs);
const again = await p.evaluate(() => { build(); return at(R.mid).n; });
ok(again === 1, 'a second build replaces the overlay, never doubles', again);
const bad = await p.evaluate(() => { PK.reset(8); PW.rewind(document.getElementById('dev'), .4, { d: 1 }); PW.rewind(document.getElementById('dev'), 2.4); return PW.problems(); });
ok(bad.some((x) => /before 0\.8/.test(x)) && bad.some((x) => /after 1\.8/.test(x)) && bad.some((x) => /lasts 1 s/.test(x)) && bad.some((x) => /second rewind/.test(x)), 'early, late, long and second rewinds are reported', bad);
ok(errs.length === 0, 'no page errors', errs);
await b.close();
if (fails.length) { console.error('rewind-kit-test FAIL:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('rewind-kit-test: PASS (PW.rewind: untouched before, desaturated + lines at the peak, identity after, pure in t, one overlay, problems reported, one cue)');
