// TEXT SIZE (client, 14 Dec 2026, on 76 draft #4: "when one of the objects moves from center to the top, the text indicating that gets really small ...
// what it would look like on a phone"): design/premium-standard.md asks labels 36 px+ and body 44 px+ on the 1080 frame, but the old checks measured a
// text's font-size at rest, before any transform. A card the kit carries (PB.carry), scales into a slot or shrinks for a beat takes its words with it:
// on 76 #4 the carried carousel at scale .72 read 22-29 px (8-10 pt on a phone). This check measures every visible text (opacity .5+, on the frame)
// every 0.25 s as it is actually DRAWN: font-size x the element's on-screen scale (its painted width over its layout width), on the 1080 frame.
// A text under the floor for 0.5 s+ (two samples in a row) fails; a word in flight that passes through a small size on its way is fine.
// An element marked data-small="decor" (a tiny tick, a watermark) is skipped: say why in the scene next to it.
// Usage: node scripts/qa/text-size.mjs <config.json> [--min 36] [--step 0.25]
// Prints OWNERCHECK TEXT SIZE PASS | FAIL: <text> <px> at <t> s ...
import { readFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { createRequire } from 'node:module';
const { chromium } = createRequire(process.env.PW_FROM || join(process.cwd(), 'node_modules/'))('playwright');
const a = process.argv.slice(2), at = (k, d) => (a.includes(k) ? a[a.indexOf(k) + 1] : d);
if (!a[0]) { console.error('usage: node scripts/qa/text-size.mjs <config.json> [--min 36] [--step 0.25]'); process.exit(2); }
const cfg = JSON.parse(readFileSync(a[0], 'utf8')), step = +at('--step', .25), min = +at('--min', 36);
const scene = resolve(cfg.seek || ''), dur = +(cfg.dur || cfg.duration || 20);
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } });
await p.goto('file://' + scene); await p.waitForSelector('html[data-ready]', { state: 'attached', timeout: 300000 });
const D = await p.evaluate(() => window.DUR || null), end = Math.min(dur, D || dur);
const found = {}; let prev = {};
for (let t = 0; t <= end + 1e-6; t += step) {
  const f = await p.evaluate((t) => { window.seek(t); const out = [], k = 1080 / innerWidth;
    const vis = (e) => { let o = 1; for (let x = e; x && x.nodeType === 1; x = x.parentElement) { const cs = getComputedStyle(x); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; o *= +cs.opacity; } return o; };
    const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
    while ((n = tw.nextNode())) { const txt = n.textContent.trim(); if (!txt) continue; const el = n.parentElement; if (!el || /^(SCRIPT|STYLE)$/.test(el.tagName)) continue;
      if (el.closest('[data-small=decor],[data-pl=probe]') || vis(el) < .5) continue;
      const r = el.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight || r.right < 0 || r.left > innerWidth || !r.width) continue;
      const m = el.offsetWidth === undefined && el.getScreenCTM ? el.getScreenCTM() : null;   // SVG text has no layout width: its drawn scale is its matrix (camera zoom included)
      const sc = m ? Math.hypot(m.a, m.b) : el.offsetWidth ? r.width / el.offsetWidth : 1, px = parseFloat(getComputedStyle(el).fontSize) * sc * k;
      const id = el.id || (el.closest('[id]') || {}).id || el.tagName.toLowerCase(); out.push([id + ' "' + txt.slice(0, 20) + '"', Math.round(px)]); }
    return out; }, t);
  const now = {}; for (const [who, px] of f) if (px < min) { now[who] = px; if (prev[who] !== undefined) { const x = found[who] ||= { who, px, from: +(t - step).toFixed(2), to: 0 }; x.px = Math.min(x.px, px, prev[who]); x.to = +t.toFixed(2); } }
  prev = now;
}
await b.close();
const list = Object.values(found).sort((x, y) => x.from - y.from);
console.log(list.length ? `OWNERCHECK TEXT SIZE FAIL: ${list.map((x) => `${x.who} ${x.px} px at ${x.from}-${x.to} s`).join('; ')} (floor ${min} px on the 1080 frame, as drawn)`
  : `OWNERCHECK TEXT SIZE PASS: every text reads ${min} px+ on the 1080 frame as drawn, through every carry and scale`);
