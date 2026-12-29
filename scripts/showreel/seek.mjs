// Seekable scenes (owner, 22 Oct 2026: explainer brief): a page that exposes window.seek(t) and draws every frame as a pure function of t.
// Steps t in 1/fps increments in headless Chromium and pipes the frames straight into ffmpeg (sound comes after, from the page's window.CUES: scripts/showreel/sound.py).
// Usage: node scripts/showreel/seek.mjs <config.json> <out.mp4> [--seconds S] [--part i/n]
//   --part i/n (owner, 1 Nov 2026: split render): only frames [N*i/n, N*(i+1)/n), so n jobs capture one reel side by side; the parts are
//   joined with ffmpeg's concat demuxer (same encoder settings, so -c copy). Name the parts <name>.partI.mp4; the cover time and the cues
//   go next to <name>.mp4 (written by part 0 only).
//   config: { seek: "path/to/page.html", dur, fps, width, height, blur, shutter, grain, vignette }
// --preview (preflight-all, 26 Nov 2026): the cheap local check video: 10 fps, 360x640, no blur or grain, a fast encode, no sound track here
//   (preflight-all adds the voice or silence); the scene is still laid out at its own width (deviceScaleFactor 360/width), so every check sees the same picture.
// --draft (draft gate, 2 Dec 2026; scripts/draft.mjs): the whole reel at 30 fps, no blur or grain. FULL SIZE 1080x1920 with a quality encode (libx264 crf 18,
//   preset medium; client, 11 Dec 2026: "always send the full size": at 540 px text edges looked rough and thin lines shimmered, so the client reported the preview, not the
//   reel). The scene is drawn at its own width (deviceScaleFactor 1080/width) and everything else (cues, subject and pane boxes, the cover time) is written as in a render.
//   scripts/draft.mjs makes the small 540x960 copy for its own checks from this file.
// Film look (owner, 22 Oct 2026: "we are missing motion design"): blur = sub-frames per frame (real motion blur: the page is drawn at
// several instants inside the shutter and ffmpeg averages them), shutter = fraction of a frame the shutter is open (0.5 = 180 degrees),
// grain = temporal film grain strength (0-20), vignette = a soft edge falloff. All off by default, so older configs render as before.
import { createRequire } from 'module';
import { readFileSync, writeFileSync } from 'fs';
import { spawn } from 'child_process';
import { join, resolve } from 'path';
import { filmEnd, lengthLine } from './length.mjs';
const require = createRequire(process.env.PW_FROM || join(process.cwd(), 'node_modules/'));
const { chromium } = require('playwright');
const [cfgPath, out] = process.argv.slice(2), R = JSON.parse(readFileSync(cfgPath, 'utf8'));
const PREVIEW = process.argv.includes('--preview'), DRAFT = process.argv.includes('--draft'), LITE = PREVIEW || DRAFT;
const FPS = PREVIEW ? 10 : DRAFT ? 30 : R.fps || 60, W = R.width || 540, H = R.height || 960, K = LITE ? 1 : Math.max(1, R.blur | 0), SH = R.shutter ?? .5;
const sec = process.argv.indexOf('--seconds'), DUR = sec > 0 ? +process.argv[sec + 1] : (R.dur || 30), N = Math.round(DUR * FPS);   // --seconds: quick local test
const pa = process.argv.indexOf('--part'), [PI, PN] = pa > 0 ? process.argv[pa + 1].split('/').map(Number) : [0, 1];
// --from S (18 Dec 2026, local draft FLICKER confirm): start at S seconds (with --seconds: a window of the reel)
const fr = process.argv.indexOf('--from'), FA = fr > 0 ? Math.round(+process.argv[fr + 1] * FPS) : 0;
const F0 = FA + Math.floor(N * PI / PN), F1 = FA + Math.floor(N * (PI + 1) / PN), base = out.replace(/(\.part\d+)?\.mp4$/, '');
const vf = [];
if (K > 1) vf.push(`tmix=frames=${K}`, `select='eq(mod(n\\,${K})\\,${K - 1})'`, `setpts=N/(${FPS}*TB)`);
if (R.grain && !LITE) vf.push(`noise=alls=${R.grain}:allf=t`);
if (R.vignette && !LITE) vf.push('vignette=angle=PI/12');
// capture.noGpu (opt-in per config, 11 Dec 2026; web 65-lazy-v3): CI's Chromium on SwiftShader showed uncleared GPU memory (old frames) in parts of the
// frame; with no GPU the page is composited in software. Off by default: other reels launch as before (WebGL scenes need the GPU path).
const b = await chromium.launch({ args: R.capture && R.capture.noGpu ? ['--disable-gpu'] : ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });   // software WebGL for shader scenes
// --check (local draft step, 18 Dec 2026; scripts/draft.mjs --local): the draft at 540x960, the size every draft check reads, drawn natively (a 1080 frame costs ~4x)
const CHECK = DRAFT && process.argv.includes('--check');
const p = await (await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: (PREVIEW ? 360 : CHECK ? 540 : 1080) / W })).newPage();
const errs = []; p.on('pageerror', (e) => errs.push(e.message));
await p.goto('file://' + resolve(R.seek)); await p.waitForSelector('html[data-ready]', { timeout: 300000 });
if (process.env.VOICE_WORDS) {   // narrated reels: the scene times its beats and captions to the real voice (scripts/showreel/voice.py)
  const vw = JSON.parse(readFileSync(process.env.VOICE_WORDS, 'utf8'));
  await p.evaluate((vw) => window.setVoice && window.setVoice(vw), vw);
}
// the film stops where its sound stops (K20, scripts/showreel/length.mjs): the follow line is placed against that end, not the config's
const sceneDur = await p.evaluate(() => (window.CUES && window.CUES.dur) || 0), lenNote = lengthLine(R.dur, sceneDur);
if (lenNote && PI === 0 && !FA && sec < 0) console.log(lenNote);
// series tag + follow line (client yes, 23 Dec 2026; scripts/kit/series.js, design/follow-fix.md): every capture of a config with "series" gets it
if (R.series) { await p.addScriptTag({ path: new URL('../kit/series.js', import.meta.url).pathname });
  await p.evaluate((c) => window.__series(c), Object.assign({ dur: filmEnd(R.dur, sceneDur) }, R.series)); }
// the cover (owner, 28 Oct: a cover that missed the title, three times): a scene may say when its title is fully on screen (window.COVER,
// from the real voice timings); the workflow then takes that frame instead of the config's fixed "cover"
if (PI === 0) { const cov = await p.evaluate(() => window.COVER); if (typeof cov === 'number' && cov > 0) writeFileSync(base + '.cover.txt', cov.toFixed(2));
}
const cues = await p.evaluate(() => window.CUES || null);   // sound cues for scripts/showreel/sound.py (owner, 23 Oct: sound supports the hook)
if (cues && PI === 0) writeFileSync(base + '.cues.json', JSON.stringify(Object.assign(cues, { dur: Math.min(cues.dur || DUR, DUR) })));
const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS * K), '-c:v', 'mjpeg', '-i', '-',
  ...(vf.length ? ['-vf', vf.join(',')] : []), '-r', String(FPS), '-c:v', 'libx264', '-preset', PREVIEW ? 'ultrafast' : DRAFT ? 'medium' : 'slow', '-crf', DRAFT ? '18' : PREVIEW ? '23' : '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
const done = new Promise((ok, no) => ff.on('close', (c) => c === 0 ? ok() : no(new Error('ffmpeg exited ' + c))));
const SUBJ = [], PANES = [];
for (let i = F0; i < F1; i++) {
  for (let j = 0; j < K; j++) {   // K sub-frames spread over the open shutter, centred on the frame's time
    const t = Math.min(FA ? (R.dur || 30) : DUR, Math.max(0, (i + (K > 1 ? SH * (j / (K - 1) - .5) : 0)) / FPS));
    await p.evaluate((t) => window.seek(t), t);
    await p.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));   // 13 Dec 2026 (owner chat): two frames so Chrome has painted every 256 px tile of this seek (a black tile at 17.20 s of showreel-70-anchor-flip draft #3)
    const jpg = await p.screenshot({ type: 'jpeg', quality: PREVIEW ? 85 : 95, timeout: 300000 });   // a motion-blurred 3D frame can take over 30 s on a render machine (24 Dec 2026)
    if (!ff.stdin.write(jpg)) await new Promise((r) => ff.stdin.once('drain', r));
  }
  if (i % (FPS * 5) === 0) console.log(`frame ${i}/${N}`);
  // the subject's box every 0.5 s (15 Nov 2026; owner, 14 Nov: the live demo "looks faded grey"): Output QA DEMO measures the colour and contrast
  // of the final MP4 inside it (scripts/qa/output-qa.py reads <name>.subject<part>.json next to the MP4)
  if (i % Math.max(1, Math.round(FPS / 2)) === 0) { const bx = await p.evaluate(() => { const e = document.querySelector('[data-subject]'); if (!e) return null;
    const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom].map((v) => Math.round(v)); }); if (bx) SUBJ.push([+(i / FPS).toFixed(2), ...bx]); }
  // the BEFORE / AFTER panes ([data-pane="before|after"]) every 0.1 s with their opacity (15 Nov 2026; owner: "one cannot tell if something is
  // really happening"): Output QA SPLIT compares how much each pane moves on the final MP4
  if (i % Math.max(1, Math.round(FPS / 10)) === 0) { const pn = await p.evaluate(() => [...document.querySelectorAll('[data-pane]')].map((e) => { const r = e.getBoundingClientRect(); let o = 1;
    for (let n = e; n && n.nodeType === 1; n = n.parentElement) o *= +getComputedStyle(n).opacity; return [e.dataset.pane, ...[r.left, r.top, r.right, r.bottom].map((v) => Math.round(v)), +o.toFixed(2)]; }));
    if (pn.length) PANES.push([+(i / FPS).toFixed(2), pn]); }
}
if (SUBJ.length) writeFileSync(`${base}.subject${PI}.json`, JSON.stringify(SUBJ));
if (PANES.length) writeFileSync(`${base}.panes${PI}.json`, JSON.stringify(PANES));
ff.stdin.end(); await done; await b.close();
if (errs.length) { console.error('page errors:', errs); process.exit(1); }
console.log(`wrote ${out}: ${F1 - F0} frames` + (PN > 1 ? ` (part ${PI + 1} of ${PN}, frames ${F0}-${F1 - 1} of ${N})` : '') + ` at ${FPS} fps` + (K > 1 ? `, motion blur ${K} sub-frames, shutter ${SH}` : '') + (R.grain ? `, grain ${R.grain}` : ''));
