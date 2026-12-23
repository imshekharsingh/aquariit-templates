// COLOUR ROLES (kit round, 14 Dec 2026; client on 76: "I don't find much difference on colour side, in fact 75 was better with colour definitions").
// The study of 75 against 76: 75 reads because its FRAME (cool teal cards) and its CONTENT (warm photos, coral numbers) sit in two colour families
// and ONE big mint accent carries each act; 76 put frame, content and accent in one plum-pink family, so nothing stood apart.
// Every 0.5 s this probe reads the DOM as drawn:
//   1. FAMILIES: for each visible card (.pl-card, or an element with an id and a painted background, 2 %+ of the frame), the frame's hue against
//      the area-weighted hue of the coloured things inside it (backgrounds and text with saturation .35+ and value .35+). When both are coloured
//      (frame saturation .15+) they must sit 30 deg+ apart (calibrated on 75, the reel the client named: teal frames over mint content sit 36 deg apart and read as two roles; 76 sat 0-15 deg apart); under that for 1 s+ = one family.
//   2. ONE ACCENT: big saturated things (saturation .5+, value .5+, 1.5 %+ of the frame, not a card frame) grouped by hue (within 40 deg = one);
//      two or more accent hues at once for 1 s+ = the act has no single accent.
// Report only until 28 Dec 2026 (design/open-items.md): prints OWNERCHECK COLOUR ROLES PASS | WARN: <what> at <t0>-<t1> s ...
// Usage: node scripts/qa/colour-roles.mjs <config.json> [--step 0.5]
import { readFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { createRequire } from 'node:module';
const { chromium } = createRequire(process.env.PW_FROM || join(process.cwd(), 'node_modules/'))('playwright');
const a = process.argv.slice(2), at = (k, d) => (a.includes(k) ? a[a.indexOf(k) + 1] : d);
if (!a[0]) { console.error('usage: node scripts/qa/colour-roles.mjs <config.json> [--step 0.5]'); process.exit(2); }
const cfg = JSON.parse(readFileSync(a[0], 'utf8')), step = +at('--step', .5);
const scene = resolve(cfg.seek || ''), dur = +(cfg.dur || cfg.duration || 20);
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } });
await p.addInitScript(() => { window.__still = true; });   // a 3D page leaves its motion blur out for this check
await p.goto('file://' + scene); await p.waitForSelector('html[data-ready]', { state: 'attached', timeout: 300000 });
const D = await p.evaluate(() => window.DUR || null), end = Math.min(dur, D || dur);
const fam = [], acc = [];
for (let t = 0; t <= end + 1e-6; t += step) {
  const f = await p.evaluate((t) => { window.seek(t); const FA = innerWidth * innerHeight;
    const hsv = (s) => { const m = String(s || '').match(/rgba?\(([^)]+)\)/); if (!m) return null; const v = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); if (v.length > 3 && v[3] < .35) return null;
      const [r, g, bb] = v.slice(0, 3).map((x) => x / 255), mx = Math.max(r, g, bb), mn = Math.min(r, g, bb), d = mx - mn; let h = 0;
      if (d) h = mx === r ? ((g - bb) / d) % 6 : mx === g ? (bb - r) / d + 2 : (r - g) / d + 4; return { h: (h * 60 + 360) % 360, s: mx ? d / mx : 0, v: mx }; };
    const paint = (e) => { const cs = getComputedStyle(e); return hsv(cs.backgroundColor) || hsv((cs.backgroundImage.match(/rgba?\([^)]+\)/) || [])[0]); };
    const vis = (e) => { let o = 1; for (let x = e; x && x.nodeType === 1; x = x.parentElement) { const cs = getComputedStyle(x); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; o *= +cs.opacity; } return o; };
    const area = (e) => { const r = e.getBoundingClientRect(); const w = Math.max(0, Math.min(r.right, innerWidth) - Math.max(r.left, 0)), h = Math.max(0, Math.min(r.bottom, innerHeight) - Math.max(r.top, 0)); return w * h; };
    const cards = [...document.querySelectorAll('.pl-card,[id]')].filter((e) => !e.closest('[data-pl=world]') && !/^(HTML|BODY|svg)$/i.test(e.tagName) && e.id !== 'st' && paint(e) && area(e) >= .02 * FA && area(e) < .9 * FA && vis(e) >= .5);
    const top = cards.filter((c) => !cards.some((o) => o !== c && o.contains(c) && o.classList.contains('pl-card') && !c.classList.contains('pl-card')));
    const hd = (x, y) => { const d = Math.abs(x - y) % 360; return d > 180 ? 360 - d : d; };
    const out = { fam: [], acc: [] };
    for (const c of top) { const fr = paint(c); if (!fr || fr.s < .15) continue; let sx = 0, sy = 0, w = 0;
      for (const e of c.querySelectorAll('*')) { if (e.closest('[data-pl]') || vis(e) < .5) continue; const ar = area(e); if (!ar) continue;
        for (const col of [paint(e), e.childNodes.length && [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()) ? hsv(getComputedStyle(e).color) : null]) {
          if (!col || col.s < .35 || col.v < .35) continue; const wt = ar * col.s; sx += Math.cos(col.h * Math.PI / 180) * wt; sy += Math.sin(col.h * Math.PI / 180) * wt; w += wt; } }
      if (w < .004 * FA) continue; const ch = (Math.atan2(sy, sx) * 180 / Math.PI + 360) % 360, d = hd(fr.h, ch);
      if (d < 30) out.fam.push((c.id || 'card') + ' frame ' + Math.round(fr.h) + ' / content ' + Math.round(ch) + ' deg'); }
    const big = [...document.querySelectorAll('body *')].filter((e) => !e.closest('[data-pl]') && !e.classList.contains('pl-card') && vis(e) >= .5 && area(e) >= .015 * FA && area(e) < .5 * FA)
      .map((e) => ({ e, c: paint(e) })).filter((x) => x.c && x.c.s >= .5 && x.c.v >= .5);
    const hues = []; for (const x of big) if (!hues.some((h) => hd(h, x.c.h) < 40)) hues.push(x.c.h);
    if (hues.length >= 2) out.acc.push(hues.length + ' accent hues (' + hues.map(Math.round).join(', ') + ' deg)');
    return out; }, t);
  fam.push([t, f.fam]); acc.push([t, f.acc]);
}
await b.close();
// runs of 1 s+ (3 samples in a row at 0.5 s) with the same problem key
const runs = (arr, key) => { const open = {}, res = [];
  for (const [t, xs] of arr) { const seen = new Set();
    for (const x of xs) { const k = key(x); seen.add(k); if (open[k] && t - open[k].t1 <= step + 1e-6) open[k].t1 = t; else { if (open[k]) res.push(open[k]); open[k] = { k, t0: t, t1: t, s: x }; } }
    for (const k of Object.keys(open)) if (!seen.has(k) && open[k].t1 < t) { res.push(open[k]); delete open[k]; } }
  return res.concat(Object.values(open)).filter((r) => r.t1 - r.t0 >= 1 - 1e-6).sort((x, y) => x.t0 - y.t0); };
const F = runs(fam, (s) => s.split(' frame')[0]), A = runs(acc, () => 'acc');
const bad = [...F.map((r) => 'one colour family: ' + r.s + ' at ' + r.t0.toFixed(1) + '-' + r.t1.toFixed(1) + ' s'), ...A.map((r) => 'no single accent: ' + r.s + ' at ' + r.t0.toFixed(1) + '-' + r.t1.toFixed(1) + ' s')];
console.log('OWNERCHECK COLOUR ROLES ' + (bad.length ? 'WARN: ' + bad.slice(0, 6).join('; ') : 'PASS: frames and content in separate colour families, one big accent at a time') + ' (report only until 28 Dec 2026)');
