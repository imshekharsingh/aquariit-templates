// TEXT FIT (client, 13 Dec 2026, on 74-download draft #6: "focus on the position of all the texts, whether it's in the code or in the object ... there is
// some positioning concern with the download text"): every text must sit properly in the object that carries it and on the line it belongs to.
// Reads the scene DOM every 0.25 s (window.seek) and reports, per element, from the first time it happens while the text is visible (opacity .5+):
//   F1 OFF-CENTRE  text in a painted box (a pill, chip, button, tag: own or parent background / border) whose glyph box is off the box's centre by more
//                  than 12 % of the box height (vertical) or, when the text is centred (text-align center), 8 % of the width (horizontal)
//   F2 SPILL       the glyph box crosses its painted box's edge (more than 1 px outside)
//   F3 OFF-LINE    an inline chip (a painted inline or inline-block element inside a line of text) whose centre sits more than 18 % of the line's height
//                  above or below the centre of the text beside it (a word in code that floats or sinks)
//   F4 CROWD       glyph box nearer than 6 % of the box height (min 2 px) to the top or bottom edge of its painted box (cramped, reads as cut)
// Usage: node scripts/qa/text-fit.mjs <config.json> [--step 0.25] [--out f.json]
// Prints OWNERCHECK TEXT FIT PASS | WARN: <findings>. REPORT-ONLY until Sun 20 Dec 2026 (open-items row 53), like MOTION.
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { createRequire } from 'node:module';
const { chromium } = createRequire(process.env.PW_FROM || join(process.cwd(), 'node_modules/'))('playwright');
const a = process.argv.slice(2), at = (k, d) => (a.includes(k) ? a[a.indexOf(k) + 1] : d);
if (!a[0]) { console.error('usage: node scripts/qa/text-fit.mjs <config.json> [--step 0.25] [--out f.json]'); process.exit(2); }
const cfg = JSON.parse(readFileSync(a[0], 'utf8')), step = +at('--step', .25), out = at('--out', null);
const scene = resolve(cfg.seek || ''), dur = +(cfg.dur || cfg.duration || 20);
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } });
await p.goto('file://' + scene); await p.waitForSelector('html[data-ready]', { state: 'attached', timeout: 300000 });
const D = await p.evaluate(() => window.DUR || null); const end = Math.min(dur, D || dur);
const found = {}; let prev = {};
for (let t = 0; t <= end + 1e-6; t += step) {
  const f = await p.evaluate((t) => { window.seek(t); const res = [];
    const vis = (e) => { let o = 1; for (let x = e; x && x.nodeType === 1; x = x.parentElement) { const cs = getComputedStyle(x); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; o *= +cs.opacity; } return o; };
    const painted = (e) => { const cs = getComputedStyle(e); return (cs.backgroundColor !== 'rgba(0, 0, 0, 0)' && !/, 0\)$/.test(cs.backgroundColor)) || cs.backgroundImage !== 'none' || parseFloat(cs.borderTopWidth) > 0; };
    const name = (e) => e.id ? '#' + e.id : (e.getAttribute('data-pl') ? '[' + e.getAttribute('data-pl') + ']' : e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : ''));
    const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
    while ((n = tw.nextNode())) { const txt = n.textContent.trim(); if (!txt) continue; const el = n.parentElement; if (!el || /^(SCRIPT|STYLE)$/.test(el.tagName)) continue; if (vis(el) < .5) continue;
      if (el.closest('[data-pl=probe]')) continue;
      const rg = document.createRange(); rg.selectNodeContents(n); const rs = [...rg.getClientRects()].filter((r) => r.width > 0); if (!rs.length) continue;
      const g = { l: Math.min(...rs.map((r) => r.left)), t: Math.min(...rs.map((r) => r.top)), r: Math.max(...rs.map((r) => r.right)), b: Math.max(...rs.map((r) => r.bottom)) };
      // the box that carries the text: the element itself or its nearest painted ancestor that is not the whole frame
      let box = null; for (let x = el; x && x !== document.body; x = x.parentElement) { const r = x.getBoundingClientRect(); if (r.width * r.height > .5 * innerWidth * innerHeight) break; if (painted(x)) { box = x; break; } }
      const lbl = name(el) + ' "' + txt.slice(0, 18) + '"';
      if (box) { const r = box.getBoundingClientRect(), cs = getComputedStyle(box); const multi = rs.length > 1 && (g.b - g.t) > 1.6 * (rs[0].bottom - rs[0].top);
        if (!multi && r.height < 160) { const dy = ((g.t + g.b) / 2 - (r.top + r.bottom) / 2) / r.height; if (Math.abs(dy) > .12 && el === box || Math.abs(dy) > .12 && box.children.length <= 1) res.push(['F1', lbl, 'sits ' + (dy < 0 ? 'high' : 'low') + ' in ' + name(box) + ' by ' + Math.round(Math.abs(dy) * 100) + ' % of its height']); }
        if (getComputedStyle(el).textAlign === 'center' || cs.textAlign === 'center') { const dx = ((g.l + g.r) / 2 - (r.left + r.right) / 2) / r.width; if (Math.abs(dx) > .08 && (el === box || box.children.length <= 1)) res.push(['F1', lbl, 'off the centre of ' + name(box) + ' by ' + Math.round(Math.abs(dx) * 100) + ' % of its width']); }
        if (cs.overflow !== 'hidden' || true) { const sp = Math.max(r.left - g.l, g.r - r.right, r.top - g.t, g.b - r.bottom); if (sp > 1) res.push(['F2', lbl, 'spills ' + Math.round(sp) + ' px out of ' + name(box)]); }
        const gap = Math.min(g.t - r.top, r.bottom - g.b), lim = Math.max(2, .06 * r.height); if (!multi && r.height < 160 && gap < lim && gap > -1) res.push(['F4', lbl, 'is ' + Math.max(0, Math.round(gap)) + ' px from the edge of ' + name(box)]); }
      // F3: an inline chip in a line of text
      const ds = getComputedStyle(el).display; const chip = box && /inline/.test(getComputedStyle(box).display) ? box : null;
      const line = chip ? chip.parentElement : null;
      if (chip && line) { const sib = [...line.childNodes].filter((c) => c !== chip && c.nodeType === 3 && c.textContent.trim()); if (sib.length) { const r2 = document.createRange(); r2.selectNodeContents(sib[0]); const q = r2.getBoundingClientRect(), cr = chip.getBoundingClientRect();
          const off = ((cr.top + cr.bottom) / 2 - (q.top + q.bottom) / 2) / Math.max(1, q.height); if (Math.abs(off) > .18) res.push(['F3', name(chip) + ' "' + txt.slice(0, 18) + '"', (off > 0 ? 'sinks ' : 'floats ') + Math.round(Math.abs(off) * 100) + ' % of the line height ' + (off > 0 ? 'below' : 'above') + ' the text beside it']); } }
      // F3 for a chip PLACED on a line (absolute, flown into a slot): any text of the same card that shares its height band and sits within 40 px beside it
      if (box && !chip && box.getBoundingClientRect().height < 100) { const cr = box.getBoundingClientRect(); let card = box.parentElement; while (card && card !== document.body && !painted(card)) card = card.parentElement;
        if (card && card !== document.body) { const w2 = document.createTreeWalker(card, NodeFilter.SHOW_TEXT); let m; while ((m = w2.nextNode())) { if (box.contains(m) || !m.textContent.trim() || vis(m.parentElement) < .5) continue; const r3 = document.createRange(); r3.selectNodeContents(m); const q = r3.getBoundingClientRect(); if (!q.width) continue;
            const ov = Math.min(q.bottom, cr.bottom) - Math.max(q.top, cr.top), near = Math.max(cr.left - q.right, q.left - cr.right) < 40; if (ov < .3 * Math.min(q.height, cr.height) || !near) continue;
            const off = ((g.t + g.b) / 2 - (q.top + q.bottom) / 2) / Math.max(1, q.height); if (Math.abs(off) > .18) { res.push(['F3', lbl, (off > 0 ? 'sinks ' : 'floats ') + Math.round(Math.abs(off) * 100) + ' % of the line height ' + (off > 0 ? 'below' : 'above') + ' "' + m.textContent.trim().slice(0, 14) + '" beside it']); break; } } } }
    }
    return res; }, t);
  // a finding counts once it holds for two samples in a row (0.5 s at rest): an object in flight or mid-spring is judged where it lands
  const now = {}; for (const [k, who, what] of f) { const key = k + '|' + who; now[key] = 1; if (prev[key] && !found[key]) found[key] = { rule: k, who, what, from: +(t - step).toFixed(2) }; } prev = now;
}
await b.close();
const list = Object.values(found).sort((x, y) => x.from - y.from);
const line = list.length ? 'OWNERCHECK TEXT FIT WARN: ' + list.map((x) => `${x.rule} ${x.who} ${x.what} (from ${x.from} s)`).join('; ') : 'OWNERCHECK TEXT FIT PASS: every text sits centred in its object, inside it, with air, and on its line';
console.log(line + ' (text fit, client 13 Dec; report-only until 20 Dec)');
if (out) writeFileSync(out, JSON.stringify({ textfit: { findings: list } }, null, 1));
