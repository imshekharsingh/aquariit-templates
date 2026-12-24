// N4 keyword jump from the scene's own DOM (owner, 2 Dec 2026; direction.md line 10 (a); design/owner-inputs-web.md N4). No OCR needed.
// Seeks the scene every 0.5 s at 540x960, reads every visible text element's rendered font size (CSS size x the element's transform scale), doubled to 1080 wide.
// Per 3 s window: the largest word must be 180+ px at 1080 and 4-10x the median body text. Reports the share of windows that pass; PASS when 70% or more do.
//   node scripts/qa/keyword-size.mjs scripts/explainer/<slug>.json [--mode WARN|FAIL]      prints one "OWNERCHECK N4 <PASS|WARN|FAIL>: ..." line; exit 1 on FAIL
import { readFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { createRequire } from 'node:module';
const { chromium } = createRequire(process.env.PW_FROM || join(process.cwd(), 'node_modules/'))('playwright');
const [cfgPath] = process.argv.slice(2), mode = (process.argv.includes('--mode') && process.argv[process.argv.indexOf('--mode') + 1]) || 'WARN';
const cfg = JSON.parse(readFileSync(cfgPath, 'utf8')), scene = resolve(cfg.seek || cfgPath.replace(/\.json$/, '.html'));
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } });
await p.goto('file://' + scene); await p.waitForSelector('html[data-ready]', { timeout: 300000 });
const END = Math.min(cfg.dur, await p.evaluate(() => (window.CUES && window.CUES.dur) || 1e9)), samples = [];
for (let t = 0.25; t < END; t += 0.5) {
  await p.evaluate((t) => window.seek(t), t);
  samples.push(await p.evaluate(() => {
    const out = [];
    for (const e of document.querySelectorAll('body *')) {
      const own = [...e.childNodes].some((n) => { if (n.nodeType !== 3) return false; const t = n.textContent.trim(); return t.length > 1 || /^\d$/.test(t); }); if (!own) continue;   // 7 Dec 2026: a single digit counts (premium-standard: "keyword or number of the beat"; 62-clamp's 272 px "2" was skipped, which pushed a heavy headline over the card)
      let o = 1; for (let n = e; n && n.nodeType === 1; n = n.parentElement) o *= +getComputedStyle(n).opacity;
      const r = e.getBoundingClientRect(), cs = getComputedStyle(e); if (o < 0.5 || cs.visibility === 'hidden' || r.width < 4 || r.right < 0 || r.left > 540 || r.bottom < 0 || r.top > 960) continue;
      const sc = e.offsetHeight ? r.height / e.offsetHeight : 1; out.push(parseFloat(cs.fontSize) * (sc || 1) * 2);
    } return out; }));
}
await b.close();
const med = (a) => { const s = [...a].sort((x, y) => x - y); return s.length ? s[Math.floor(s.length / 2)] : 0; };
const wins = []; for (let i = 0; i < samples.length; i += 6) {
  const w = samples.slice(i, i + 6).flat(), mx = Math.max(0, ...w), md = med(w), ratio = md ? mx / md : 0;
  wins.push({ t: (i * 0.5).toFixed(1), mx, ratio, ok: mx >= 180 && ratio >= 4 && ratio <= 10 });
}
const share = wins.filter((x) => x.ok).length / Math.max(1, wins.length) * 100, worst = wins.filter((x) => !x.ok).map((x) => `${x.t}s ${x.mx.toFixed(0)} px ${x.ratio.toFixed(1)}x`).join(', ');
const ok = share >= 70, st = ok ? 'PASS' : mode === 'FAIL' ? 'FAIL' : 'WARN';
console.log(`OWNERCHECK N4 ${st}: ${share.toFixed(0)} % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more)${ok ? '' : '; short: ' + worst} (owner 2 Dec, lab line 10 a; read from the scene DOM)`);
process.exit(st === 'FAIL' ? 1 : 0);
