// HERO ACTS (22 Dec 2026; client 22 Dec 11:08 IST: "it seems mostly static now", 11:10 IST: the in-place fix "doesn't mean that we make it still and we are good",
// "make the main object act through the whole story" = yes). design/fixed-faults.md F29.
// Why a second probe next to hero-idle.mjs: hero-idle counts ANY changed pixel in the hero box every 0.1 s, so rain, wobble, glow pulses, a caret blink and
// small tag swaps count as "moving". The four Tue 22 reels passed it (or nearly) while the main object stood still in the eye: hydroplaning = the same car
// rear view from 3 s to the end under falling rain; 5G = a settings list where only a tick changes; autofill = 4 s of tiny pill swaps.
// This probe asks: did the main object itself CHANGE over the last second, in a way a viewer would call an action?
// How: every 0.25 s, the hero box (every visible [data-hero], else the config's qa.subject) is cut out, made grey, shrunk to 64 px wide and turned into an
// edge map (the shapes, not the brightness, so glows and light pulses do not count). The edge map at t is compared with t + 1 s on a 12 x 8 grid.
// Each grid cell's own typical change over the whole reel (its median) is its drift floor: a cell counts as acting only when it changes by
// CELL_LEVEL + 2 x its floor. So steady rain, shimmer or a looping wobble lift their own floor and stop counting; a real action (a part moves, a
// state changes, something enters or leaves the object) still does. A 1 s window acts when ACT_CELLS of the grid acts or the hero box itself moves or
// resizes by 8 % of its width (the object travels, the camera pushes in on it).
// Verdict (before the send line / last END_FREE s, as hero-idle): PASS needs the hero acting SHARE_MIN of the time AND no still stretch over GAP_MAX s.
// Calibrated 22 Dec 2026 on the bar and best reels (82-signpad 84 % / 2.0 s, numbers (number-wiggle) 92 % / 1.5 s, tech-skydive-mac 80 % / 2.2 s,
// c3-parking-signs 77 % / 2.0 s: all PASS) and the Tue 22 reels the client called static (87-autofill 66 %, 86-jumptop 71 % / 5.5 s, tech-5g-auto 73 % /
// 3.8 s, c3-hydroplane 52 % / 3.0 s: all FAIL). Mon 21 reels also fail (84-growbox 53 %, 85-jumpbar 63 %, c3-vending-tags 44 %, photoshop 58 %).
// Usage: node scripts/qa/hero-acts.mjs <scene.html> [--json]. Prints per-second bars, every still stretch with its voice words, HERO ACTS: PASS | FAIL.
// Fix a FAIL with a story action on the object on that voice line (PR.restyle WITH a part that moves, PV.draw, PP.press, PT.act token travel, a state
// change the voice names), never with drift, glow, shake or a bigger rain: those raise the cell floor and do not count.
import { readFileSync, existsSync, mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { tmpdir } from 'node:os';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
export const STEP = 0.25, LAG = 1.0, CELL_LEVEL = 4, ACT_CELLS = 0.08, BOX_MOVE = 0.08, SHARE_MIN = 0.75, GAP_MAX = 2.5, END_FREE = 2.0;

// pure part (tested in scripts/qa/hero-acts-test.mjs): acts = [0/1 per STEP slot from t = 0], dur, lastLine (voice start of the last line, 0 = none)
export function heroActs(acts, dur, lastLine, words = []) {
  const free = Math.min(dur - END_FREE, lastLine > 0 ? lastLine : Infinity), n = Math.max(1, Math.min(acts.length, Math.floor(free / STEP + 1e-6)));
  const a = acts.slice(0, n), share = a.filter(Boolean).length / n, bad = [], gaps = [];
  let i = 0;
  while (i < n) { if (a[i]) { i++; continue; } let j = i; while (j + 1 < n && !a[j + 1]) j++;
    const s = i * STEP, e = (j + 1) * STEP; if (e - s > GAP_MAX + 1e-6) gaps.push([s, e]); i = j + 1; }
  const say = (s, e) => { const w = words.filter((x) => x.t >= s - .3 && x.t < e).map((x) => x.w).join(' '); return w ? ` (voice: "${w.slice(0, 80)}")` : ''; };
  if (share < SHARE_MIN - 1e-6) bad.push(`HERO ACTS ${Math.round(share * 100)} %: the main object acts only ${Math.round(share * 100)} % of the story (needs ${Math.round(SHARE_MIN * 100)} %); drift, rain, glow and tag swaps do not count (F29)`);
  for (const [s, e] of gaps) bad.push(`HERO STANDS ${s.toFixed(1)}-${e.toFixed(1)} s: the main object stands still ${(e - s).toFixed(1)} s${say(s, e)}; give it the action this line describes (F29)`);
  return { ok: !bad.length, bad, share, gaps };
}

async function measure(file) {
  let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { return null; }
  const cfgF = file.replace(/\.html$/, '.json'), cfg = existsSync(cfgF) ? JSON.parse(readFileSync(cfgF, 'utf8')) : {};
  const subj = (cfg.qa && (cfg.qa.subject || cfg.qa.demo)) || null;
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } });
  await p.addInitScript(() => { window.__still = true; });   // a 3D page leaves its motion blur out for this check (it draws each frame up to 8 times for it)
  await p.goto('file://' + resolve(file)); await p.waitForSelector('html[data-ready]', { state: 'attached', timeout: 300000 }).catch(() => {});
  const dur = cfg.dur || await p.evaluate(() => window.DUR || window.DURATION || (window.CUES && window.CUES.dur) || 15);
  const dir = mkdtempSync(join(tmpdir(), 'heroacts-')), boxes = [];
  for (let k = 0; k * STEP < dur - 1e-6; k++) {
    const box = await p.evaluate(([t, subj]) => { const s = window.seek || window.render; if (s) s(t); let best = null;
      for (const e of document.querySelectorAll('[data-hero]')) { if (e.getAttribute('data-hero') === '0') continue; const r = e.getBoundingClientRect();
        const x0 = Math.max(0, r.left), y0 = Math.max(0, r.top), x1 = Math.min(540, r.right), y1 = Math.min(960, r.bottom);
        if (x1 - x0 < 4 || y1 - y0 < 4 || (x1 - x0) * (y1 - y0) > 540 * 960 * .92) continue;
        let vis = true; for (let x = e; x && x.nodeType === 1; x = x.parentElement) { const st = getComputedStyle(x); if (st.display === 'none' || st.visibility === 'hidden' || +st.opacity < .05) { vis = false; break; } }
        if (vis) best = best ? [Math.min(best[0], x0), Math.min(best[1], y0), Math.max(best[2], x1), Math.max(best[3], y1)] : [x0, y0, x1, y1]; }
      return best || (subj ? subj.slice(0, 4) : [54, 192, 486, 768]); }, [+(k * STEP).toFixed(2), subj]);
    boxes.push(box.map((v) => Math.round(v)));
    await p.screenshot({ path: join(dir, `f${String(k).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 80 });
  }
  const words = await p.evaluate(() => { const w = (window.VOICE && window.VOICE.words) || (window.CUES && window.CUES.words) || []; return Array.isArray(w) ? w.map((x) => ({ t: +(x.t ?? x.start ?? 0), w: String(x.w ?? x.word ?? x.text ?? '') })) : []; }).catch(() => []);
  await b.close();
  writeFileSync(join(dir, 'boxes.json'), JSON.stringify(boxes));
  const py = `
import json,sys,os
import numpy as np
from PIL import Image, ImageFilter
d=sys.argv[1]; B=json.load(open(os.path.join(d,'boxes.json'))); lag=int(sys.argv[2]); T=float(sys.argv[3]); A=float(sys.argv[4]); M=float(sys.argv[5]); n=len(B)
def edges(k):
    x0,y0,x1,y1=B[k]; c=Image.open(os.path.join(d,'f%04d.jpg'%k)).crop((x0,y0,max(x1,x0+8),max(y1,y0+8)))
    h=max(24,int(round(64*c.height/max(1,c.width))))
    g=np.asarray(c.convert('L').resize((64,h),Image.BOX).filter(ImageFilter.GaussianBlur(0.8)),dtype=np.float32)
    gx=np.zeros_like(g); gy=np.zeros_like(g); gx[:,1:-1]=g[:,2:]-g[:,:-2]; gy[1:-1]=g[2:]-g[:-2]; return np.hypot(gx,gy)
E=[edges(k) for k in range(n)]; D=[]
for k in range(n-lag):
    a,b=E[k],E[k+lag]
    if a.shape!=b.shape: b=np.asarray(Image.fromarray(b).resize((a.shape[1],a.shape[0])))
    df=np.abs(a-b); D.append(np.array([[c.mean() for c in np.array_split(r,8,axis=1)] for r in np.array_split(df,12,axis=0)]))
acts=[0]*n
if D:
    base=np.median(np.stack(D),axis=0)
    for k,c in enumerate(D):
        b0,b1=B[k],B[k+lag]; w=max(1,b0[2]-b0[0]); mv=max(abs(b1[0]-b0[0]),abs(b1[1]-b0[1]),abs((b1[2]-b1[0])-w))/w
        if (c>T+2*base).mean()>=A or mv>=M:
            for i in range(k,k+lag+1): acts[i]=1
print(json.dumps(acts))`;
  const acts = JSON.parse(execFileSync('python3', ['-I', '-c', py, dir, String(Math.round(LAG / STEP)), String(CELL_LEVEL), String(ACT_CELLS), String(BOX_MOVE)], { encoding: 'utf8', maxBuffer: 1 << 24 }));
  rmSync(dir, { recursive: true, force: true });
  const at = cfg.voice && Array.isArray(cfg.voice.at) ? cfg.voice.at : [];
  return { dur, acts, words, lastLine: at.length > 1 ? at[at.length - 1] : 0 };
}

if (import.meta.url === 'file://' + resolve(process.argv[1])) {
  const argv = process.argv.slice(2), json = argv.includes('--json'), files = argv.filter((a) => !a.startsWith('--'));
  if (!files.length) { console.error('usage: node scripts/qa/hero-acts.mjs <scene.html> [--json]'); process.exit(2); }
  let bad = 0;
  for (const f of files) {
    const m = await measure(f); if (!m) { console.log('hero-acts: SKIP (no playwright)'); process.exit(0); }
    const r = heroActs(m.acts, m.dur, m.lastLine, m.words), per = Math.round(1 / STEP);
    console.log(f);
    for (let s = 0; s < Math.ceil(m.dur); s++) console.log(`  ${String(s).padStart(2)} s  acts ${m.acts.slice(s * per, s * per + per).map((x) => x ? '#' : '.').join('')}`);
    if (json) console.log(JSON.stringify({ acts: m.acts, share: r.share, gaps: r.gaps }));
    r.bad.forEach((l) => console.log('  ' + l));
    console.log(`HERO ACTS: ${r.ok ? 'PASS' : 'FAIL (' + r.bad.length + ')'} ${Math.round(r.share * 100)} % acting, longest still ${Math.max(0, ...r.gaps.map(([a, b]) => b - a), 0).toFixed(1)} s over the ${GAP_MAX} s line`.replace(/, longest still 0\.0 s over the [\d.]+ s line/, ''));
    if (!r.ok) bad++;
  }
  process.exit(bad ? 1 : 0);
}
