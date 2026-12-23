// UI CLEAN (20 Dec 2026; design/kit-upgrades.md K12, client: hero UI "feels like an unformatted document piece"): measures a scene's hero UI with
// the clean-UI kit's audit (scripts/kit/ui.js PU.audit: fonts, weights, sizes, left edges, gaps, slab inputs) over every hero card and device in the frame (hook, captions and kit pieces left out) every 1.5 s of the reel (or --at t1,t2); LOUD counts only when it holds for 30 % of those times (a button lit as the fix lands is the payoff) and
// FRAME codes (scripts/qa/frame-probe.js, 21 Dec 2026: GHOST, OVERLAP on 2+ samples, FAINT on 30 %) join them. Prints UI CLEAN: PASS | FAIL. Works on any scene (the kit is added to the page only to measure). Usage: node scripts/qa/ui-clean.mjs <scene.html> [...]
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { createRequire } from 'node:module';
let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { console.log('ui-clean: SKIP (no playwright)'); process.exit(0); }
const kit = readFileSync(new URL('../kit/ui.js', import.meta.url), 'utf8'), frame = readFileSync(new URL('./frame-probe.js', import.meta.url), 'utf8');   // FRAME codes (21 Dec 2026, F19-F21)
const argv = process.argv.slice(2), atArg = argv.includes('--at') ? argv[argv.indexOf('--at') + 1] : null, files = argv.filter((a, i) => a !== '--at' && argv[i - 1] !== '--at'); if (!files.length) { console.error('usage: node scripts/qa/ui-clean.mjs <scene.html> [...]'); process.exit(2); }
const b = await chromium.launch(); let bad = 0;
for (const f of files) {
  const p = await b.newPage({ viewport: { width: 540, height: 960 } });
  await p.goto('file://' + resolve(f)); await p.waitForSelector('html[data-ready]', { state: 'attached', timeout: 300000 }).catch(() => {});
  await p.addScriptTag({ content: kit + '\nwindow.__PU = PU;' }); await p.addScriptTag({ content: frame });
  const r = await p.evaluate((atArg) => { const d = window.DUR || window.DURATION || (window.CUES && window.CUES.dur) || 15, seek = window.seek || window.render, out = { lines: [], probs: [] };
    const seen = {};   
    const ts = atArg ? atArg.split(',').map(Number) : Array.from({ length: Math.max(3, Math.floor((d - 1) / 1.5)) }, (_, i) => 1 + i * 1.5).filter((t) => t < d - .3);
    for (const t of ts) { if (seek) seek(t); const a = window.__PU.audit(document.body), fr = window.__FRAME ? window.__FRAME.measure() : { problems: [] }; out.lines.push(t.toFixed(1) + ' s: ' + a.lines.join(' ')); a.problems.concat(fr.problems).forEach((x) => { const k = x.replace(/[\d.]+/g, '#'); seen[k] = (seen[k] || 0) + 1; if (!out.probs.some((y) => y.replace(/[\d.]+/g, '#') === k)) out.probs.push(x); }); }
    out.probs = out.probs.filter((x) => { const n = seen[x.replace(/[\d.]+/g, '#')]; return /^(PU: LOUD |FRAME: (FAINT|HOT) )/.test(x) ? n >= Math.max(2, .3 * ts.length) : /^FRAME: /.test(x) ? n >= 2 : true; });
    return out; }, atArg);
  console.log(f); r.lines.forEach((l) => console.log('  ' + l)); r.probs.forEach((l) => console.log('  ' + l));
  console.log('UI CLEAN: ' + (r.probs.length ? 'FAIL (' + r.probs.length + ')' : 'PASS')); if (r.probs.length) bad++;
  await p.close(); }
await b.close(); process.exit(bad ? 1 : 0);
