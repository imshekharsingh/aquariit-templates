// Test of direct manipulation (scripts/kit/handle.js, 18 Dec 2026; Ref 47 RS-47-2): PH.scrub keeps the handle and its text at rest before the grab,
// the readout and status follow each leg, the same picture whatever the seek order, it ends on the last stop with no scale left, legs 0.24 + 0.08 s
// apart, and a leg under 0.2 s is reported. Needs Playwright's Chromium (SKIP, said aloud, without it).
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('handle-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'handle.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const fails = [], ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const html = `<!doctype html><meta charset=utf-8><body style="margin:0"><div id=h style="position:absolute;left:200px;top:300px;width:20px;height:20px"></div><div id=r>8h</div><div id=s>Well rested</div>
<script>${kit}
var $ = function(i){ return document.getElementById(i); }; PK.reset(5);
window.R = PH.scrub($('h'), $('r'), 1, { status: $('s'), stops: [{ x: -60, y: 20, value: '7h 30m', status: '0.5h short' }, { x: -120, y: 40, value: '7h' }, { x: 80, y: -20, value: '9h', status: 'Well rested' }] });
PK.publish(); window.at = function(t){ PK.apply(t); return [$('h').style.transform, $('r').textContent, $('s').textContent]; }; window.ready = 1;</script>`;
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } }), errs = [];
p.on('pageerror', (e) => errs.push(e.message)); await p.setContent(html); await p.waitForFunction('window.ready');
const sc = await p.evaluate(() => ({ res: R, before: at(0.9), mid: at(R.times[0] + .01), mid2: at(R.times[1] + .01), late: at(R.times[2] + .01), back: at(R.times[0] + .01), end: at(R.t1 + .5) }));
ok(sc.before[0] === '' && sc.before[1] === '8h' && sc.before[2] === 'Well rested', 'at rest with its own text before the grab', sc.before);
ok(sc.mid[1] === '7h 30m' && sc.mid[2] === '0.5h short' && /scale\(1\.0[0-6]/.test(sc.mid[0]), 'readout and status follow the first leg, handle held', sc.mid);
ok(sc.mid2[1] === '7h' && sc.mid2[2] === '0.5h short', 'a stop with no status keeps the last status', sc.mid2);
ok(sc.late[1] === '9h' && sc.late[2] === 'Well rested', 'last stop value', sc.late); ok(sc.back[1] === '7h 30m' && sc.back[0] === sc.mid[0], 'same picture whatever the seek order', [sc.back, sc.mid]);
ok(/translate\(40(\.00)?px, ?-10(\.00)?px\)/.test(sc.end[0]) && !/scale/.test(sc.end[0]), 'ends on the last stop (80,-20 at 1080 = 40,-10 css px), released', sc.end);
ok(sc.res.times.length === 3 && Math.abs(sc.res.times[1] - sc.res.times[0] - 0.32) < 1e-3, 'legs 0.24 s + dwell 0.08 s apart', sc.res.times);
ok((await p.evaluate(() => PH.problems())).length === 0, 'no problems on the clean scrub');
const fast = await p.evaluate(() => { PH.reset(); PH.scrub(document.createElement('div'), null, 1, { leg: .14, stops: [{ x: 1, y: 0, value: 1 }] }); return PH.problems(); });
ok(fast.length === 1 && /read as jumps/.test(fast[0]), 'a leg under 0.2 s is reported', fast);
ok(errs.length === 0, 'no page errors', errs);
await b.close();
if (fails.length) { console.error('handle-kit-test FAIL:\n - ' + fails.join('\n - ')); process.exit(1); }
console.log('handle-kit-test: PASS (PH.scrub: grab, readout and status follow each leg, pure in t, lands, fast legs reported)');
