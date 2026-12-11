import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
import { readFileSync, writeFileSync } from 'node:fs';
// usage: node cap.mjs scene.html t out.png [remap.mjs]
const [scene, t, out, remap] = process.argv.slice(2);
let html = readFileSync(scene, 'utf8');
if (remap) { const m = await import(remap); html = m.default(html); }
const tmp = out.replace(/\.png$/, '.html'); writeFileSync(tmp, html);
const b = await chromium.launch(); const p0 = await b.newPage();
await p0.goto('file://' + tmp); const w = await p0.evaluate(() => parseInt((document.querySelector('meta[name=viewport]')||{content:'width=540'}).content.match(/width=(\d+)/)[1])); await p0.close();
const p = await b.newPage({ viewport: { width: w, height: Math.round(w*16/9) }, deviceScaleFactor: 1080/w });
await p.goto('file://' + tmp); await p.waitForSelector('html[data-ready]', { timeout: 30000 }).catch(()=>{});
await p.evaluate((t) => window.seek(+t), t); await p.waitForTimeout(400);
await p.evaluate(() => { const I = window.__INK; if (!I) return; const lum = (c) => { const m = c.match(/[\d.]+/g); if (!m) return 0; return (0.2126*m[0] + 0.7152*m[1] + 0.0722*m[2]) / 255; };
  for (const e of document.querySelectorAll('body *')) { if (![...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim())) continue;
    const s = getComputedStyle(e), m = s.color.match(/[\d.]+/g); if (!m) continue; const sat = Math.max(+m[0], +m[1], +m[2]) - Math.min(+m[0], +m[1], +m[2]); const L = lum(s.color);
    let a = e, dark = false; while (a && a !== document.body) { const cs = getComputedStyle(a), bm = cs.backgroundColor.match(/[\d.]+/g); if (bm && (bm[3] === undefined || +bm[3] > 0.5)) { dark = lum(cs.backgroundColor) < 0.4; break; } a = a.parentElement; } if (dark) continue;
    if (sat > 40) { if (L > 0.6) e.style.setProperty('filter', 'brightness(0.62) saturate(1.3)', 'important'); continue; }
    if (L > 0.75) e.style.setProperty('color', I[0], 'important'); else if (L > 0.45) e.style.setProperty('color', I[1], 'important'); e.style.setProperty('text-shadow', 'none', 'important'); } });
await p.waitForTimeout(100);
await p.screenshot({ path: out }); await b.close(); console.log('ok', out, w);
