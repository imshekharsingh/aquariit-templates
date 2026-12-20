// Test of the real-parts kit (scripts/kit/parts.js, K14) and the FRAME probe (scripts/qa/frame-probe.js), 21 Dec 2026; design/fixed-faults.md F19-F21.
// BEFORE: what the bar reviews of 20 Dec found (84 ghost copy of the typed text, Turns Out "B2" doubled, Tech source pill on a text line, 84 rows held
// at 30 %, a keyboard of blank keys) must trip FRAME GHOST / OVERLAP / FAINT / HOT (a vermilion button outside the hero, 85-jumpbar) and PU BLANK. AFTER: the same card built with PP.keyboard, PP.status,
// PP.fault and PP.pin must trip none of them; building twice leaves one keyboard, one status bar and one fault ring; the cues come out in time
// order; a fault on frame 0 is warned. Needs Playwright's Chromium (SKIP without it).
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('parts-kit-test: SKIP (no playwright)'); process.exit(0); }
const kit = ['premium.js', 'ui.js', 'parts.js'].map((f) => readFileSync(new URL('../kit/' + f, import.meta.url), 'utf8')).join('\n').replace(/<\/script/gi, '<\\/script');
const probe = readFileSync(new URL('./frame-probe.js', import.meta.url), 'utf8');
const fails = [], ok = (c, m, x) => { if (!c) fails.push(m + (x === undefined ? '' : ' ' + JSON.stringify(x))); };
const CSS = `*{box-sizing:border-box;margin:0}html,body{width:540px;height:960px;overflow:hidden;background:#0d0e18;font-family:Inter,sans-serif}
#dev{position:absolute;left:90px;top:120px;width:360px;height:740px;border-radius:44px;background:#15161f;box-shadow:0 0 0 3px #2b2c38;overflow:hidden}
#card{position:absolute;left:20px;top:100px;width:320px;height:260px;border-radius:20px;background:#22232f}
.t{position:absolute;left:20px;color:#f2f2f5;font-size:20px;font-weight:500;line-height:28px}`;
const BEFORE = `<div id=dev><div id=card data-hero=1>
 <div class=t style="top:20px;font-weight:600">Your review</div>
 <div class=t style="top:70px">The jacket fit</div><div class=t style="top:71px;left:22px;opacity:.5">The jacket fit</div>
 <div class=t style="top:120px;opacity:.3">Show my name</div>
 <div class=t style="top:160px">AI that finds the subject</div>
 <div style="position:absolute;left:180px;top:156px;height:30px;padding:0 10px;border-radius:15px;background:#33343f;color:#c9c8d6;font-size:18px;line-height:30px">Source: Adobe</div>
</div><div id=buy style="position:absolute;left:20px;top:380px;width:320px;height:48px;border-radius:24px;background:#f0603a"></div><div id=kb style="position:absolute;left:0;right:0;bottom:40px;height:200px">${Array.from({ length: 12 }, (_, i) => `<b style="position:absolute;left:${10 + (i % 6) * 56}px;top:${10 + Math.floor(i / 6) * 60}px;width:48px;height:50px;border-radius:8px;background:#3a3a44"></b>`).join('')}</div></div>`;
const AFTER = `<div id=dev><div id=card data-hero=1>
 <div class=t style="top:20px;font-weight:600">Your review</div>
 <div id=f class=t style="top:70px;width:280px;height:44px;border-radius:12px;background:#15161f;box-shadow:inset 0 0 0 1px #3a3b48;padding-left:14px;line-height:44px">The jacket fit</div>
 <div class=t style="top:130px;opacity:.7">Show my name</div>
 <div class=t style="top:170px">AI that finds the subject</div>
 <div id=src style="height:30px;padding:0 10px;border-radius:15px;background:#33343f;color:#c9c8d6;font-size:18px;line-height:30px;white-space:nowrap">Source: Adobe</div>
</div></div>`;
const page = (body, build) => `<!doctype html><html><head><meta charset=utf-8><style>${CSS}</style></head><body>${body}<script>${kit}</script><script>${probe}</script><script>
window.build = function(){ ${build || ''} }; build(); window.seek = function(t){ PK.apply(t); }; seek(0);</script></body></html>`;
const AFTER_BUILD = `PK.reset(); var d = document.getElementById('dev'); window.kb = PP.keyboard(d, { bottom: 40 }); PP.status(d); PP.press(kb, 'f', 1); PP.press(kb, 't', 1.2);
  PP.fault(document.getElementById('f'), 2, { label: 'Text cut off', until: 3 }); PP.pin(document.getElementById('src'), document.getElementById('card'), { corner: 'br', inset: 16 });`;
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 540, height: 960 } });
const run = async (html, ts) => { await p.setContent(html); return p.evaluate((ts) => { const codes = {}, pu = [];
  ts.forEach((t) => { seek(t); window.__FRAME.measure().problems.forEach((x) => { const k = x.split(' ')[1]; codes[k] = (codes[k] || 0) + 1; }); PU.audit(document.body).problems.forEach((x) => pu.push(x.split(' ')[1])); });
  return { codes, pu: [...new Set(pu)] }; }, ts); };
const B = await run(page(BEFORE), [0, 1.5, 3]);
['GHOST', 'OVERLAP', 'FAINT', 'HOT'].forEach((c) => ok(B.codes[c] >= 2, 'BEFORE should trip FRAME ' + c, B.codes)); ok(B.pu.includes('BLANK'), 'BEFORE should trip PU BLANK', B.pu);
const A = await run(page(AFTER, AFTER_BUILD), [0, 1.1, 2.05, 2.6, 3.5]);
['GHOST', 'OVERLAP', 'FAINT', 'HOT', 'HERO-WIDE'].forEach((c) => ok(!A.codes[c], 'AFTER should not trip FRAME ' + c, A.codes)); ok(!A.pu.includes('BLANK'), 'AFTER keyboard should not be BLANK', A.pu);
const r = await p.evaluate(() => { build(); build(); seek(2.2); const d = document.getElementById('dev');
  return { kb: d.querySelectorAll('pp-kb').length, keys: d.querySelectorAll('pp-key').length, st: d.querySelectorAll('pp-status').length, home: d.querySelectorAll('pp-home').length,
    ring: document.querySelectorAll('pp-fault').length, lab: document.querySelectorAll('pp-flab').length, ringOp: +getComputedStyle(document.querySelector('pp-fault')).opacity,
    cues: PP.cues().map((c) => c.k + '@' + c.t), labels: [...d.querySelectorAll('pp-key')].filter((k) => !k.textContent.trim()).length,
    src: (() => { const s = document.getElementById('src').getBoundingClientRect(), c = document.getElementById('card').getBoundingClientRect(); return s.left >= c.left && s.right <= c.right && s.top >= c.top && s.bottom <= c.bottom; })() }; });
ok(r.kb === 1 && r.st === 1 && r.home === 1 && r.ring === 1 && r.lab === 1, 'building twice must leave one of each part', r);
ok(r.keys === 31 && r.labels === 0, 'keyboard: 31 keys, all labelled', r); ok(r.ringOp > .9, 'fault ring shows while held', r); ok(r.src, 'PP.pin keeps the pill inside its card', r);
ok(r.cues.join(' ') === 'tick@1 tick@1.2 hit@2', 'cues in time order', r.cues);
const w = await p.evaluate(() => { PK.reset(); PP.fault(document.getElementById('f'), 0, {}); PP.press(window.kb, '%', 1); return PP.problems(); });
ok(w.some((x) => /frame 0/.test(x)) && w.some((x) => /no such key/.test(x)), 'warns a fault on frame 0 and an unknown key', w);
await b.close();
if (fails.length) { console.log('parts-kit-test: FAIL\n  ' + fails.join('\n  ')); process.exit(1); }
console.log('parts-kit-test: PASS (FRAME GHOST / OVERLAP / FAINT + PU BLANK on BEFORE, none on the kit-built AFTER; idempotent; cues; warnings)');
