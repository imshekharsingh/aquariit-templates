// HERO IDLE (22 Dec 2026; design/fixed-faults.md F14, design/core.md hero-zone motion floor accepted at the 21 Dec Monday review; client 20 Dec 08:27 IST
// on Tech: "doesn't do much ... around 10 seconds", 19 Dec 22:45 IST: "keep the motion"). The whole-frame motion floor (scripts/qa/motion-floor.mjs)
// is met by background drift while the HERO sits: this probe watches the hero itself.
// How: the scene is stepped every 0.1 s at 540 x 960; the hero box is the box round every visible [data-hero] element (the page AND the code card when both are heroes; else the config's qa.subject box);
// each step's picture inside that box is compared with the step before (grey, quarter size). A step "moves" when the box moved or resized by 2 px
// or more, or its picture changed by MOVE_LEVEL or more (mean absolute difference, 0-255) or SPOT_PCT % of its pixels changed by 24+ (a tag that flies in, a mark drawn) ( calibrated 22 Dec on tech-safari-dark: idle life, breathe, grain and a caret read 0.3-2.5, real actions 5-40).
// FAIL lines (only stretches before the last voice line starts, the send line on the keep frame, and never in the last END_FREE s):
//   HERO IDLE a-b s: the hero did not move for IDLE_S s or more while the room around it did (half the steps or more) = F14 exactly
//   HERO STILL a-b s: the hero did not move for STILL_S s or more (nothing moved, the picture is a still)
// Prints HERO IDLE: PASS | FAIL (n) and, per second, a bar of hero / room motion to read by eye. Usage: node scripts/qa/hero-idle.mjs <scene.html> [--json]
// The config next to the scene (same name, .json) gives dur and qa.subject. Scenes need window.seek or window.render(t) (every kit scene has it).
import { readFileSync, existsSync, mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { tmpdir } from 'node:os';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
export const MOVE_LEVEL = 3.0, SPOT_PCT = 2.0, IDLE_S = 3.0, STILL_S = 4.0, END_FREE = 2.0, STEP = 0.1;

// pure part (tested in scripts/qa/hero-idle-test.mjs): steps = [{ t, hero: 0/1, room: 0/1 }]
export function heroIdle(steps, dur, lastLine) {
  const bad = [], free = Math.min(dur - END_FREE, lastLine > 0 ? lastLine : Infinity); let i = 0;
  while (i < steps.length) {
    if (steps[i].hero || steps[i].t >= free) { i++; continue; }
    let j = i; while (j + 1 < steps.length && !steps[j + 1].hero && steps[j + 1].t < free) j++;
    const a = steps[i].t, b = steps[j].t + STEP, len = b - a, run = steps.slice(i, j + 1), room = run.filter((s) => s.room).length / run.length;
    if (len >= IDLE_S - 1e-6 && room >= .5) bad.push(`HERO IDLE ${a.toFixed(1)}-${b.toFixed(1)} s: the hero sits ${len.toFixed(1)} s while the room moves (${Math.round(room * 100)} % of steps); give it its own action on the voice (PR.restyle, PV.draw, PP.press, a state change), not drift (F14)`);
    else if (len >= STILL_S - 1e-6) bad.push(`HERO STILL ${a.toFixed(1)}-${b.toFixed(1)} s: nothing on the hero moves for ${len.toFixed(1)} s; the voice needs a picture action here (F14)`);
    i = j + 1;
  }
  return { ok: !bad.length, bad };
}

async function measure(file) {
  let chromium; try { ({ chromium } = createRequire(import.meta.url)('playwright')); } catch { return null; }
  const cfgF = file.replace(/\.html$/, '.json'), cfg = existsSync(cfgF) ? JSON.parse(readFileSync(cfgF, 'utf8')) : {};
  const subj = (cfg.qa && (cfg.qa.subject || cfg.qa.demo)) || null;
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 540, height: 960 } });
  await p.addInitScript(() => { window.__still = true; });   // a 3D page leaves its motion blur out for this check (it draws each frame up to 8 times for it)
  await p.goto('file://' + resolve(file)); await p.waitForSelector('html[data-ready]', { state: 'attached', timeout: 300000 }).catch(() => {});
  const dur = cfg.dur || await p.evaluate(() => window.DUR || window.DURATION || (window.CUES && window.CUES.dur) || 15);
  const dir = mkdtempSync(join(tmpdir(), 'heroidle-')), boxes = [];
  for (let k = 0; k * STEP < dur - 1e-6; k++) {
    const t = +(k * STEP).toFixed(2);
    const box = await p.evaluate(([t, subj]) => { const s = window.seek || window.render; if (s) s(t);
      let best = null, ba = 0;
      for (const e of document.querySelectorAll('[data-hero]')) { if (e.getAttribute('data-hero') === '0') continue; const r = e.getBoundingClientRect();
        const x0 = Math.max(0, r.left), y0 = Math.max(0, r.top), x1 = Math.min(540, r.right), y1 = Math.min(960, r.bottom), a = Math.max(0, x1 - x0) * Math.max(0, y1 - y0);
        let vis = true; for (let x = e; x && x.nodeType === 1; x = x.parentElement) { const st = getComputedStyle(x); if (st.display === 'none' || st.visibility === 'hidden' || +st.opacity < .05) { vis = false; break; } }
        if (vis && a > 0 && a < 540 * 960 * .92) { ba += a; best = best ? [Math.min(best[0], x0), Math.min(best[1], y0), Math.max(best[2], x1), Math.max(best[3], y1)] : [x0, y0, x1, y1]; } }
      return best || (subj ? subj.slice(0, 4) : [54, 192, 486, 768]); }, [t, subj]);
    boxes.push(box.map((v) => Math.round(v)));
    await p.screenshot({ path: join(dir, `f${String(k).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 80 });
  }
  await b.close();
  writeFileSync(join(dir, 'boxes.json'), JSON.stringify(boxes));
  const py = `
import json,sys,os
import numpy as np
from PIL import Image
d=sys.argv[1]; boxes=json.load(open(os.path.join(d,'boxes.json'))); out=[]; prev=None
for k,b in enumerate(boxes):
    im=np.asarray(Image.open(os.path.join(d,'f%04d.jpg'%k)).convert('L').resize((135,240)),dtype=np.int16)
    x0,y0,x1,y1=[int(round(v/4)) for v in b]; x1=max(x1,x0+1); y1=max(y1,y0+1)
    if prev is None: out.append([0.0,0.0,0.0]); prev=(im,b); continue
    pi,pb=prev; diff=np.abs(im-pi); m=np.zeros(diff.shape,bool); m[y0:y1,x0:x1]=True
    h=float(diff[m].mean()) if m.any() else 0.0; r=float(diff[~m].mean()) if (~m).any() else 0.0
    f=float((diff[m]>=24).mean()) if m.any() else 0.0
    if max(abs(a-c) for a,c in zip(b,pb))>=2: h=max(h,99.0)
    out.append([round(h,3),round(r,3),round(f*100,3)]); prev=(im,b)
print(json.dumps(out))`;
  const res = JSON.parse(execFileSync('python3', ['-I', '-c', py, dir], { encoding: 'utf8', maxBuffer: 1 << 24 }));
  rmSync(dir, { recursive: true, force: true });
  const steps = res.map(([h, r, f], k) => ({ t: +(k * STEP).toFixed(2), hero: k === 0 ? 1 : +(h >= MOVE_LEVEL || f >= SPOT_PCT), room: +(r >= 1.0), h, r, f }));
  const at = cfg.voice && Array.isArray(cfg.voice.at) ? cfg.voice.at : [];
  return { dur, steps, lastLine: at.length > 1 ? at[at.length - 1] : 0 };
}

if (import.meta.url === 'file://' + resolve(process.argv[1])) {
  const argv = process.argv.slice(2), json = argv.includes('--json'), files = argv.filter((a) => !a.startsWith('--'));
  if (!files.length) { console.error('usage: node scripts/qa/hero-idle.mjs <scene.html> [--json]'); process.exit(2); }
  let bad = 0;
  for (const f of files) {
    const m = await measure(f); if (!m) { console.log('hero-idle: SKIP (no playwright)'); process.exit(0); }
    const r = heroIdle(m.steps, m.dur, m.lastLine);
    console.log(f);
    for (let s = 0; s < Math.ceil(m.dur); s++) { const sec = m.steps.filter((x) => x.t >= s && x.t < s + 1);
      console.log(`  ${String(s).padStart(2)} s  hero ${sec.map((x) => x.hero ? '#' : '.').join('')}  room ${sec.map((x) => x.room ? '#' : '.').join('')}`); }
    if (json) console.log(JSON.stringify(m.steps.map((x) => [x.t, x.h, x.r, x.f])));
    r.bad.forEach((l) => console.log('  ' + l));
    console.log('HERO IDLE: ' + (r.ok ? 'PASS' : 'FAIL (' + r.bad.length + ')')); if (!r.ok) bad++;
  }
  process.exit(bad ? 1 : 0);
}
