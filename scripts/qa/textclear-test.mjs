// Test for TEXT CLEAR's hiding step (scripts/showreel/textclear-hide.mjs, 10 Dec 2026): text inside [data-subject] / [data-ui] keeps its own colour and fill
// even when an ancestor is hidden (the fill is inherited), and everything else is hidden. Run by npm run check; skipped when playwright is not installed.
import { join } from 'node:path';
import { createRequire } from 'node:module';
import { HIDE, keepSubject, dropKept } from '../showreel/textclear-hide.mjs';
let chromium;
for (const base of [process.env.PW_FROM, join(process.cwd(), 'node_modules/'), '/opt/node-tools/node_modules/']) {
  if (!base) continue; try { ({ chromium } = createRequire(base)('playwright')); break; } catch {}
}
if (!chromium) { console.log('textclear test: skipped (playwright not installed)'); process.exit(0); }
const b = await chromium.launch(); const p = await b.newPage();
await p.setContent(`<body style="color:#123456"><div id=anc>outside<div id=subj data-subject style="color:rgb(10,20,30);text-shadow:1px 1px 2px rgb(1,2,3)"><span id=kid>label</span><span id=own style="-webkit-text-fill-color:rgb(200,0,0)">own</span></div><div id=ui data-ui><b id=uik>ui</b></div></div><svg><text id=st fill="red">svg</text></svg></body>`);
const get = () => p.evaluate(() => { const g = (id) => { const c = getComputedStyle(document.getElementById(id)); return [c.webkitTextFillColor, c.color, c.textShadow]; }; return { anc: g('anc'), kid: g('kid'), own: g('own'), uik: g('uik'), svg: getComputedStyle(document.getElementById('st')).fill }; });
const before = await get();
await p.evaluate(`(${keepSubject})()`); await p.addStyleTag({ content: HIDE });
const after = await get();
let bad = 0; const eq = (l, a, w) => { if (JSON.stringify(a) !== JSON.stringify(w)) { bad++; console.error(`FAIL ${l}: ${JSON.stringify(a)} want ${JSON.stringify(w)}`); } };
const T = 'rgba(0, 0, 0, 0)';
eq('ancestor text hidden', after.anc.slice(0, 2), [T, T]);
eq('subject child keeps fill, colour, shadow', after.kid, before.kid);
eq('subject own fill kept', after.own, before.own);
eq('data-ui child kept', after.uik, before.uik);
eq('svg text hidden', after.svg, 'rgba(0, 0, 0, 0)');
await p.evaluate(`(${dropKept})()`);
if (await p.evaluate(() => !!document.querySelector('[style*="--tc-"]'))) { bad++; console.error('FAIL dropKept left custom properties'); }
await b.close();
if (bad) process.exit(1); console.log('textclear test: ok (subject under a hidden ancestor keeps its fill)');
