// EDGE STACK (client, 14 Dec 2026, on 76 #4: "edges ... I have highlighted it a few times ... it's evident at multiple places"): one object, one edge at a time.
// On 76 #4 a card could carry the kit sound's edge light, a PB glow halo, a PA rim and a PL arrive ring at once, each drawn a few px apart: a doubled, muddy
// outline for 0.1-0.7 s at a time. Every 0.1 s this check takes every visible opaque card (an element with an id and a painted background, 2,000 css px2+)
// and counts the outline layers on it: its own --ps-light edge light, plus any see-through element with a border or an outer shadow whose box hugs the
// card (inside 3 px, outside 80 px). Two layers or more on one card for 0.2 s+ fails, and so does one outline standing more than 12 css px off the card on any side (a
// second outline in the air; critic on 76 #6, 14 Dec).
// Usage: node scripts/qa/edge-stack.mjs <config.json> [--step 0.1]
// Prints OWNERCHECK EDGE STACK PASS | FAIL: <card> <layers> at <t> s ...
import { readFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { createRequire } from 'node:module';
const { chromium } = createRequire(process.env.PW_FROM || join(process.cwd(), 'node_modules/'))('playwright');
const a = process.argv.slice(2), at = (k, d) => (a.includes(k) ? a[a.indexOf(k) + 1] : d);
if (!a[0]) { console.error('usage: node scripts/qa/edge-stack.mjs <config.json> [--step 0.1]'); process.exit(2); }
const cfg = JSON.parse(readFileSync(a[0], 'utf8')), step = +at('--step', .1);
const scene = resolve(cfg.seek || ''), dur = +(cfg.dur || cfg.duration || 20);
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } });
await p.addInitScript(() => { window.__still = true; });   // a 3D page leaves its motion blur out for this check
await p.goto('file://' + scene); await p.waitForSelector('html[data-ready]', { state: 'attached', timeout: 300000 });
const D = await p.evaluate(() => window.DUR || null), end = Math.min(dur, D || dur);
const found = {}; let prev = {};
for (let i = 0; i * step <= end + 1e-6; i++) { const t = +(i * step).toFixed(3);
  const r = await p.evaluate((t) => { window.seek(t);
    const vis = (n) => { let o = 1; for (let e = n; e && e.nodeType === 1; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.visibility === 'hidden' || cs.display === 'none') return 0; o *= +cs.opacity; } return o; };
    const clear = (c) => !c || c === 'rgba(0, 0, 0, 0)' || /, 0\)$/.test(c), all = [...document.querySelectorAll('body *')];
    const lines = all.filter((n) => { const cs = getComputedStyle(n); if (!clear(cs.backgroundColor) || cs.backgroundImage !== 'none') return false;
      return (parseFloat(cs.borderTopWidth) > 0 && cs.borderTopStyle !== 'none') || (cs.boxShadow !== 'none' && !/inset/.test(cs.boxShadow.split(/,(?![^(]*\))/)[0])); });
    const cards = all.filter((n) => { const cs = getComputedStyle(n); return n.id && (!clear(cs.backgroundColor) || cs.backgroundImage !== 'none') && !n.closest('[data-pl=world]'); });
    const out = [];
    for (const c of cards) { const A = c.getBoundingClientRect(); if (A.width * A.height < 2000 || A.width * A.height > .45 * innerWidth * innerHeight || vis(c) < .3) continue;
      const L = []; const v = c.style.getPropertyValue('--ps-light'); if (v && !/transparent/.test(v) && /rgba\([^)]*,\s*0?\.[1-9]|rgba\([^)]*,\s*1\)/.test(v)) L.push('edge light');
      for (const n of lines) { if (n === c || n.contains(c) || (c.contains(n) && !n.matches('[data-pa=rim],[data-pl=actor],[data-pl=ring]'))) continue; if (vis(n) < .08) continue;
        const q = n.getBoundingClientRect(); if (q.width < 30) continue; const g = [A.left - q.left, A.top - q.top, q.right - A.right, q.bottom - A.bottom];
        if (Math.min(...g) < -3 || Math.max(...g) > 80) continue; const nm = n.getAttribute('data-pl') || n.getAttribute('data-pa') || n.id || n.tagName.toLowerCase();
        if (Math.max(...g) > 12 && vis(n) >= .15) out.push(['#' + c.id, nm + ' floats ' + Math.round(Math.max(...g)) + ' px off the edge']); L.push(nm); }
      if (L.length >= 2) out.push(['#' + c.id, L.join(' + ')]); }
    return out; }, t);
  const now = {}; for (const [who, what] of r) { now[who] = what; if (prev[who] && !found[who + t]) { const k = Object.keys(found).find((x) => x.startsWith(who + '@') && found[x].to >= +(t - step - 1e-6).toFixed(3)); if (k) found[k].to = t; else found[who + '@' + t] = { who, what, from: +(t - step).toFixed(2), to: t }; } }
  prev = now;
}
await b.close();
const list = Object.values(found).sort((x, y) => x.from - y.from);
console.log(list.length ? `OWNERCHECK EDGE STACK FAIL: ${list.map((x) => `${x.who} ${x.what} at ${x.from}-${x.to} s`).join('; ')} (one edge per object at a time)`
  : 'OWNERCHECK EDGE STACK PASS: no card ever carries two outlines at once');
