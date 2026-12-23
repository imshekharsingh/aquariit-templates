#!/usr/bin/env node
// The DRAFT gate (owner, 2 Dec 2026): before the ONE real render, the whole reel as a fast, low-res video with the REAL voice and sound, and every motion and
// sound Output QA check run on it, so a render is never wasted on PACE, ENDING, FLICKER, NUMBERS, SYNC or EDGES that a draft would have caught.
//   npm run draft -- <reel name | config path> [--voice narration.wav --words words.json] [--write] [--lab] [--out dir]
// 1. VOICE: --voice/--words (the Draft workflow's narration, made by scripts/showreel/voice.py exactly as the Showreel workflow does), else voice.py here when
//    Kokoro is installed (it is on the GitHub runners; the model needs a host this session network blocks, so the real voice comes from the "Draft" workflow:
//    Actions -> Draft -> config; no secret is needed, Kokoro is open and keyless), else a FAKE voice (simulated word times, silence): the motion checks still
//    run, the voice and sound checks SKIP, and no draft.md is written (the gate needs the real voice).
// 2. FRAMES: scripts/showreel/seek.mjs --draft: FULL SIZE 1080x1920, 30 fps, no blur or grain, libx264 crf 18 preset medium (client, 11 Dec 2026: "always send the full
//    size"). This full-size file is the one the app gets (draft-upload.mjs); the checks run on a 540x960 copy of it (out/draft/<name>/check/), which is what their numbers were set at.
// 3. SOUND: scripts/showreel/sound.py on the scene's cues + the voice, levelled to -14 LUFS like the render, muxed.
// 4. OUTPUT QA on it (OQA_DRAFT=1: scripts/qa/output-qa.py FINAL_ONLY lists the few checks a draft cannot judge; they say SKIP "final only"), then the LAB lines
//    (--lab, report only).
// 5. A plain PASS / FAIL list, and with --write review/<channel>/<name>.draft.md whose first line is "DRAFT: PASS <fingerprint>" or "DRAFT: FAIL <fingerprint> ...";
//    scripts/review-gate.mjs makes the Showreel workflow refuse a web reel posting from 2026-12-03 whose draft.md is missing, FAIL or stale (the fingerprint is
//    the config + scene, as for PREFLIGHT-ALL).
// --local (18 Dec 2026, client yes on "run the automatic checks locally first"; scripts/draft-local.mjs runs it): the same checks in a session, before any
//    Draft workflow dispatch. Frames drawn natively at 540x960 (the size every check reads) in 3 parallel parts, the REAL voice from a cloud voice pack
//    (--voice/--words, and --heard: the recogniser's words, OQA_HEARD), no draft.md (the cloud Draft stays the gate of record), verdict "LOCAL DRAFT: ...".
// Exit 1 on any FAIL. Web and Turns Out scenes (seek.mjs); the tech kit has its own path (techkit/make.py with KIT_Q=0.25 --fake-vo --stills).
import { spawn, spawnSync } from 'node:child_process';
import { readFileSync, writeFileSync, existsSync, mkdirSync, rmSync, copyFileSync, renameSync, readdirSync, statSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { resolveReel, reelHash, root } from './showreel/resolve.mjs';
import { simWords } from './showreel/flow.mjs';
import { modeFor } from './story-gate.mjs';
import { n14New, n14Status } from './n14.mjs';
import { scriptProblems, scriptMode } from './script-gate.mjs';
import { isLean, BROKEN_DRAFT, TASTE } from './lean.mjs';

const argv = process.argv.slice(2), at = (k) => (argv.includes(k) ? argv[argv.indexOf(k) + 1] : null);
if (!argv[0] || argv[0].startsWith('--')) { console.error('Usage: npm run draft -- <reel name | config path> [--voice narration.wav --words words.json] [--write] [--lab] [--out dir]'); process.exit(2); }
process.chdir(root);
const r = resolveReel(argv[0]), { name, cfgPath, cfg, kind } = r;
if (kind !== 'web' && kind !== 'c3') { console.error(`DRAFT: ${name} is a ${kind} reel; the draft gate covers web and Turns Out scenes (seek.mjs). Tech kit: python3 techkit/make.py <slug> --fake-vo --stills with KIT_Q=0.25.`); process.exit(2); }
const env = { ...process.env, PW_FROM: process.env.PW_FROM || (existsSync(join(root, 'node_modules/playwright')) ? join(root, 'node_modules/') : '/opt/node-tools/node_modules/') };
const LOCAL = argv.includes('--local'), heardIn = at('--heard');
const work = resolve(at('--out') || join(LOCAL ? 'out/draft-local' : 'out/draft', name)); rmSync(work, { recursive: true, force: true }); mkdirSync(work, { recursive: true });
const log = (s) => console.log(s), T0 = Date.now(), secs = (t) => Math.round((Date.now() - t) / 1000), timing = [];
const run = (cmd, args, o = {}) => new Promise((ok) => { const p = spawn(cmd, args, { env: { ...env, ...(o.env || {}) }, stdio: ['ignore', 'pipe', 'pipe'] }); let out = ''; p.stdout.on('data', (d) => { out += d; }); p.stderr.on('data', (d) => { out += d; }); p.on('close', (c) => ok({ code: c, out })); });
const tail = (s, n = 3) => s.trim().split('\n').slice(-n).join(' | ').slice(0, 300);
const stop = (what, out) => { log(`DRAFT: FAIL ${what}: ${tail(out || '')}`); process.exit(1); };
const step = async (label, f) => { const t = Date.now(); const v = await f(); timing.push(`${label} ${secs(t)} s`); log(`${label}: ${secs(t)} s`); return v; };

// SCRIPT gate (studio daily 11 Dec 2026, scripts/script-gate.mjs): stop BEFORE the build when the script was not timed on the real voice
const scriptRow = (() => { let e = null; try { e = JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8'))[name] || null; } catch { /* no entry yet */ }
  const p = scriptProblems(name, e || { channel: kind }, { root, hasVoice: !!cfg.voice }); if (!p.length) return { check: 'SCRIPT', st: 'PASS', msg: 'timed on the real voice (SCRIPT: TIMED line)' };
  if (scriptMode(e) === 'FAIL') { log(`DRAFT: FAIL SCRIPT: ${p[0]}`); process.exit(1); } return { check: 'SCRIPT', st: 'WARN', msg: p[0] }; })();
const mp4 = join(work, `${name}.mp4`), silent = join(work, `${name}.silent.mp4`), cues = join(work, `${name}.cues.json`), sound = join(work, 'sound.wav');
let voiceWav = at('--voice'), words = at('--words'), real = !!(voiceWav && words), why = real ? (argv.includes('--local') ? 'real voice (cloud voice pack)' : 'real voice (the Draft workflow\'s narration)') : '';
const hasVoice = !!cfg.voice;
if (!hasVoice) { real = true; why = 'no narration in this reel'; }
else if (!real && spawnSync('python3', ['-c', 'import kokoro'], { stdio: 'ignore' }).status === 0) {
  voiceWav = join(work, 'narration.wav'); words = join(work, 'words.json');
  const v = await step('VOICE (Kokoro)', () => run('python3', ['scripts/showreel/voice.py', cfgPath, voiceWav, words]));
  if (v.code) stop('VOICE', v.out); real = true; why = 'real voice (Kokoro here)';
}
if (!real) {   // fake voice: simulated word times, no audio from the voice
  words = join(work, 'words.json'); writeFileSync(words, JSON.stringify({ words: simWords(cfg).words })); voiceWav = null; why = 'FAKE voice (simulated word times): voice and sound checks skipped, no draft.md; run the Draft workflow for the real voice';
}
else if (hasVoice) { const w = join(work, 'words.json'); if (resolve(words) !== w) copyFileSync(words, w); words = w; if (voiceWav && resolve(voiceWav) !== join(work, 'narration.wav')) { copyFileSync(voiceWav, join(work, 'narration.wav')); voiceWav = join(work, 'narration.wav'); } }

// ---- 2: the frames ----
const PARTS = Math.max(1, +(process.env.DRAFT_PARTS || 3));
const capture = async () => {
  if (!LOCAL) return run('node', ['scripts/showreel/seek.mjs', cfgPath, mp4, '--draft'], { env: hasVoice ? { VOICE_WORDS: words } : {} });
  const parts = [...Array(PARTS).keys()].map((i) => join(work, `${name}.part${i}.mp4`));
  const rs = await Promise.all(parts.map((f, i) => run('node', ['scripts/showreel/seek.mjs', cfgPath, f, '--draft', '--check', '--part', `${i}/${PARTS}`], { env: hasVoice ? { VOICE_WORDS: words } : {} })));
  const bad = rs.find((x) => x.code); if (bad) return bad;
  const list = join(work, 'parts.txt'); writeFileSync(list, parts.map((f) => `file '${f}'`).join('\n') + '\n');
  const c = await run('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', '-movflags', '+faststart', mp4]);
  for (const f of parts) rmSync(f, { force: true });
  return { code: c.code, out: rs.map((x) => x.out).join('\n') + c.out };
};
const cap = await step(LOCAL ? `FRAMES (540x960, 30 fps, ${PARTS} parts)` : 'FRAMES (1080x1920, 30 fps, crf 18)', capture);
if (cap.code || !existsSync(mp4)) stop('FRAMES', cap.out);
const pageErr = cap.out.split('\n').find((l) => /page errors?:/i.test(l)); if (pageErr) stop('FRAMES', pageErr);
renameSync(mp4, silent);
// seek.mjs wrote <name>.cues.json, .cover.txt, .subject0.json and .panes0.json next to the file it was given, which is mp4 (now silent): same base, nothing to move

// ---- 3: sound, levelled like the render, muxed ----
const ff = (args) => run('ffmpeg', ['-y', '-hide_banner', '-loglevel', 'error', ...args]);
const EQ = 'highpass=f=55,equalizer=f=200:t=q:w=1.2:g=-3,equalizer=f=3000:t=q:w=1:g=2';
const meas = async (file, af, key) => { const o = await run('ffmpeg', ['-hide_banner', '-i', file, '-af', af, '-f', 'null', '-']); const m = [...o.out.matchAll(new RegExp(`^\\s+${key}:\\s+(-?[\\d.]+|-?inf)`, 'gm'))].pop(); return m ? +m[1] : NaN; };
let soundLog = join(work, 'sound.log');
const mix = async () => {
  if (!existsSync(cues)) { writeFileSync(soundLog, 'no cues: the scene has no window.CUES\n'); await ff(['-i', silent, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-shortest', mp4]); return; }
  const echoes = readFileSync(cues, 'utf8').includes('"engine":"echoes"');
  const s = await run('python3', echoes ? ['scripts/echoes/sound.py', cues, sound, ...(voiceWav ? [voiceWav] : [])] : ['scripts/showreel/sound.py', cues, sound, ...(voiceWav ? [voiceWav] : [])], { env: { SAY_CONFIG: cfgPath } });
  writeFileSync(soundLog, s.out); if (s.code) stop('SOUND', s.out);
  const lim = (g, l = '0.7', a = '5') => `${EQ},volume=${g}dB,alimiter=limit=${l}:attack=${a}:release=60:level=false`;
  const muxWith = (g, l, a) => ff(['-i', silent, '-i', sound, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', lim(g, l, a), '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', mp4]);
  const IN = await meas(sound, `${EQ},ebur128`, 'I'); let gain = Math.round((-13.8 - IN) * 100) / 100;
  let m = await muxWith(gain); if (m.code) stop('MUX', m.out);
  for (let pass = 0; pass < 2; pass++) {   // the render's corrective passes: add the limiter's shortfall back (up to 3 dB a pass)
    const out = await meas(mp4, 'ebur128', 'I'), d = Math.max(0, Math.min(3, -13.9 - out)); if (!(d > .15)) break;
    gain = Math.round((gain + d) * 100) / 100; m = await muxWith(gain); if (m.code) stop('MUX', m.out);
  }
  const tp = await meas(mp4, 'ebur128=peak=true', 'Peak'); if (tp > -1.3) { m = await muxWith(gain, '0.6', '1'); if (m.code) stop('MUX', m.out); }
};
await step('SOUND + MUX', mix);
if (!existsSync(mp4)) stop('MUX', 'no muxed file');
const dm = spawnSync('ffmpeg', ['-hide_banner', '-i', mp4], { encoding: 'utf8' }).stderr.match(/Duration: (\d+):(\d+):([\d.]+)/);   // ffmpeg itself: the runner's fallback ffmpeg has no ffprobe
const mb = existsSync(mp4) ? (statSync(mp4).size / 1048576).toFixed(1) : '?';
const total = dm ? +dm[1] * 3600 + +dm[2] * 60 + +dm[3] : 0;

// ---- 4: Output QA, on the small 540x960 copy (the app gets the full-size mp4 above; the sidecar files go next to the copy) ----
const checkDir = join(work, 'check'), checkMp4 = join(checkDir, `${name}.mp4`); mkdirSync(checkDir, { recursive: true });
for (const f of readdirSync(work)) if (f.startsWith(`${name}.`) && /\.(json|txt)$/.test(f)) copyFileSync(join(work, f), join(checkDir, f));
const sm = await step('CHECK COPY (540x960)', () => ff(['-i', mp4, '-vf', 'scale=540:960:flags=lanczos', '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', checkMp4]));
if (sm.code || !existsSync(checkMp4)) stop('CHECK COPY', sm.out);
const qa = await step('OUTPUT QA', () => run('python3', ['scripts/qa/output-qa.py', checkMp4, cfgPath, '--log', soundLog, '--fails', join(work, 'oqa-fails.txt')], { env: { OQA_DRAFT: '1', OQA_HEARD_OUT: join(work, 'heard.json'), ...(heardIn ? { OQA_HEARD: resolve(heardIn) } : {}), ...(real ? {} : { OQA_PREVIEW: '1' }) } }));
writeFileSync(join(work, 'oqa.txt'), qa.out);
const rows = qa.out.split('\n').map((l) => l.match(/^OQA (\S+): (PASS|FAIL|WARN|SKIP) (.*?)(?: \[guards:.*)?$/)).filter(Boolean).map((m) => ({ check: m[1], st: m[2], msg: m[3] }));
if (!rows.length) stop('OUTPUT QA', qa.out);
rows.push(scriptRow);
// LOCAL FLICKER CONFIRM (18 Dec 2026, proof on 5 drafts): the 540 px native draw can read a one-frame jump a little higher than the cloud's 1080 -> 540 copy
// (tech-siri draft 3: 5.9 here, under 5.0 in the cloud). A local FLICKER FAIL is re-shot the cloud's way (1080x1920, the same 540 copy) over 2 s around each
// flagged time and judged again; it stays FAIL only if the 1080 window fails too.
if (LOCAL) { const fl = rows.find((x) => x.check === 'FLICKER' && x.st === 'FAIL');
  if (fl) { const ts = [...new Set([...fl.msg.matchAll(/(\d+\.\d+)(?:-\d+\.\d+)? s \(\d/g)].map((m) => +m[1]))].slice(0, 3), dur = +cfg.dur || total, conf = [];
    for (const t of ts) { const a = Math.max(0, Math.min(t - 1, dur - 2)), wd = join(work, `confirm-${t}`); mkdirSync(wd, { recursive: true });
      const parts = [0, 1, 2].map((i) => join(wd, `${name}.part${i}.mp4`));
      const rs = await Promise.all(parts.map((f, i) => run('node', ['scripts/showreel/seek.mjs', cfgPath, f, '--draft', '--from', String(a), '--seconds', '2', '--part', `${i}/3`], { env: hasVoice ? { VOICE_WORDS: words } : {} })));
      if (rs.some((x) => x.code)) { conf.push(`${t} s: 1080 re-shoot failed`); continue; }
      writeFileSync(join(wd, 'parts.txt'), parts.map((f) => `file '${f}'`).join('\n') + '\n');
      const w = join(wd, `${name}.mp4`); await ff(['-f', 'concat', '-safe', '0', '-i', join(wd, 'parts.txt'), '-vf', 'scale=540:960:flags=lanczos', '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '20', '-pix_fmt', 'yuv420p', w]);
      const q = await run('python3', ['scripts/qa/output-qa.py', w, cfgPath, '--only', 'flicker']);
      conf.push(`${t} s: ${/OUTPUT QA: PASS/.test(q.out) ? 'pass' : 'FAIL'} at 1080`); }
    if (conf.length && conf.every((c) => / pass at 1080$/.test(c))) { fl.st = 'WARN'; fl.msg = `local 540 read only, the cloud's 1080 -> 540 copy passes (${conf.join('; ')}): ${fl.msg}`; }
    else fl.msg = `confirmed at 1080 (${conf.join('; ')}): ${fl.msg}`; } }
const OCR = new Set(['NUMBERS', 'SYNC', 'EDGES']);   // read text off the frames: the draft's 540 px frames are upscaled to the same 1080 px grab as the render's, small type can read worse
const valid = (x) => /^\(final only/.test(x.msg) ? 'final only' : /^\(preview:/.test(x.msg) ? 'needs the real voice' : x.st === 'SKIP' && /recogniser|tesseract/.test(x.msg) ? 'runs on GitHub (needs the recogniser)' : x.st === 'SKIP' ? 'n/a for this reel' : OCR.has(x.check) ? 'draft size (OCR on 540 px frames)' : 'draft size';

// ---- 5: LAB (report only) ----
let lab = [];
if (argv.includes('--lab') && real) {
  const l = await step('LAB (report only)', () => run('bash', ['scripts/qa/lab-step.sh', mp4, name, join(work, 'lab')]));
  const f = join(work, 'lab/lab-lines.txt'); lab = existsSync(f) ? readFileSync(f, 'utf8').split('\n').filter((x) => /^(LAB|OWNERCHECK) /.test(x)) : [`LAB all: not measured (${tail(l.out, 1)})`];
}

// OWNERCHECK lines of the lab (owner, 2 Dec 2026; N5, N7, N14): they count as draft checks, so a FAIL is fixed before the one render
// N14 (client, 12 Dec 2026): for a reel started on or after N14_FROM the LEVEL part (hits over the bed, accents) FAILS on the draft exactly as on the final
// (the same lab line); the hit-offset part still only reports on the draft (it jitters about 90 ms, the FINAL decides it). Older reels: report only (grandfathered).
for (const l of lab) { const m = l.match(/^OWNERCHECK (N\d+) (PASS|WARN|FAIL): (.*)$/); if (m) rows.push({ check: m[1], st: m[1] === 'N14' ? n14Status(m[2], m[3], n14New(root, kind, name)) : m[2], msg: m[3] }); }
// N4 keyword jump read from the scene's DOM (scripts/qa/keyword-size.mjs); WARN for the first 3 web reels, then FAIL
{ let mode = 'WARN'; try { const caps = JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8')); mode = modeFor(caps, name, (caps[name] || {}).channel || kind); } catch { /* no entry yet: WARN */ }
  const k = spawnSync('node', ['scripts/qa/keyword-size.mjs', cfgPath, '--mode', mode], { cwd: root, encoding: 'utf8', timeout: 240000 }), m = (k.stdout || '').match(/OWNERCHECK (N4) (PASS|WARN|FAIL): (.*)/);
  rows.push(m ? { check: m[1], st: m[2], msg: m[3] } : { check: 'N4', st: 'SKIP', msg: `not measured (${(k.stderr || '').trim().split('\n').pop() || 'no output'})` }); }
// LOOKKIT (client, 11 Dec 2026; scripts/qa/look-gate.mjs, scripts/kit/look.js): a reel with "look": { "on": true } is checked for a hold over 1.2 s, a visible guide line, text under a
// filter or scale at rest, pure white text and a third weight; reels without the block SKIP (nothing changes for reels built before 11 Dec)
{ const k = spawnSync('node', ['scripts/qa/look-gate.mjs', cfgPath], { cwd: root, encoding: 'utf8', timeout: 240000, env }), m = (k.stdout || '').match(/OWNERCHECK (LOOKKIT) (PASS|WARN|FAIL|SKIP): (.*)/);
  rows.push(m ? { check: m[1], st: m[2], msg: m[3] } : { check: 'LOOKKIT', st: 'SKIP', msg: `not measured (${(k.stderr || '').trim().split('\n').pop() || 'no output'})` }); }
// MOTION (13 Dec 2026; scripts/qa/motion-grammar.mjs, scripts/kit/beats.js): how one moment turns into the next, read from the scene DOM on ANY reel: a see-through
// crossfade or an in-place fade of a big object, a flight that leaves the frame, a landing with no reward, a frame 0 that already shows everything, one set held over 9 s.
// REPORT-ONLY until Sun 20 Dec 2026 (design/open-items.md row 52): WARN, never FAIL. Its numbers go to <work>/motion.json for the pack report (motion.*).
{ const k = spawnSync('node', ['scripts/qa/motion-grammar.mjs', cfgPath, '--out', join(work, 'motion.json')], { cwd: root, encoding: 'utf8', timeout: 240000, env }), m = (k.stdout || '').match(/OWNERCHECK (MOTION) (PASS|WARN|FAIL|SKIP): (.*)/);
  rows.push(m ? { check: m[1], st: m[2] === 'FAIL' ? 'WARN' : m[2], msg: m[3] } : { check: 'MOTION', st: 'SKIP', msg: `not measured (${(k.stderr || '').trim().split('\n').pop() || 'no output'})` }); }
// TEXT FIT (client, 13 Dec 2026: "focus on the position of all the texts, in the code or in the object"; scripts/qa/text-fit.mjs): every text centred in the pill,
// chip or button that carries it, inside it, with air, and on its line of code. REPORT-ONLY until Sun 20 Dec 2026 (design/open-items.md row 53): WARN, never FAIL.
{ const k = spawnSync('node', ['scripts/qa/text-fit.mjs', cfgPath, '--out', join(work, 'textfit.json')], { cwd: root, encoding: 'utf8', timeout: 240000, env }), m = (k.stdout || '').match(/OWNERCHECK (TEXT FIT) (PASS|WARN|FAIL|SKIP): (.*)/);
  rows.push(m ? { check: m[1], st: m[2] === 'FAIL' ? 'WARN' : m[2], msg: m[3] } : { check: 'TEXT FIT', st: 'SKIP', msg: `not measured (${(k.stderr || '').trim().split('\n').pop() || 'no output'})` }); }
// SOUND MOMENTS (client, 13 Dec 2026: "sounds as things happen on the screen"; scripts/kit/kitsound.js): how many of the kit's on-screen moments (beats, acts, rings)
// carry a sound, from sound.py's line. Report only: PASS at 80 %+, else WARN; SKIP on a scene without the kit sound.
{ const sl = existsSync(soundLog) ? readFileSync(soundLog, 'utf8') : '', m = sl.match(/^SOUND MOMENTS: (\d+) of (\d+) (.*)$/m);
  rows.push(m ? { check: 'SOUND MOMENTS', st: +m[1] >= .8 * +m[2] ? 'PASS' : 'WARN', msg: `${m[1]} of ${m[2]} ${m[3]}`.slice(0, 240) } : { check: 'SOUND MOMENTS', st: 'SKIP', msg: 'the scene has no kit sound (scripts/kit/kitsound.js)' }); }
// SOUND VARIETY (client, 14 Dec 2026: "audio is still monotonous"; scripts/showreel/sound.py): distinct recorded takes, kinds in every 5 s, tuned pitch range, score parts. Report only.
{ const sl = existsSync(soundLog) ? readFileSync(soundLog, 'utf8') : '', m = sl.match(/^SOUND VARIETY: (ok|low): (.*)$/m);
  rows.push(m ? { check: 'SOUND VARIETY', st: m[1] === 'ok' ? 'PASS' : 'WARN', msg: m[2].slice(0, 240) } : { check: 'SOUND VARIETY', st: 'SKIP', msg: 'no variety line from the mixer' }); }
// BED LEVEL (kit round, 14 Dec 2026; scripts/showreel/sound.py): the bed under the voice and in its gaps against the speech level. Report only.
{ const sl = existsSync(soundLog) ? readFileSync(soundLog, 'utf8') : '', m = sl.match(/^BED LEVEL: (ok|off|skip): (.*)$/m);
  rows.push(m ? { check: 'BED LEVEL', st: m[1] === 'ok' ? 'PASS' : m[1] === 'skip' ? 'SKIP' : 'WARN', msg: m[2].slice(0, 240) } : { check: 'BED LEVEL', st: 'SKIP', msg: 'no bed line from the mixer' }); }
// Waivers (owner chat, 4 Dec 2026): a line 'WAIVED: CHECK CHECK ... (who, why)' in review/<channel>/<name>.md turns exactly those named
// checks from FAIL into WARN, so a judged, deliberate design choice (e.g. a calm base vs the saturation checks) does not block the draft gate.
{ const rf = join(root, 'review', kind, `${name}.md`); const wl = existsSync(rf) ? (readFileSync(rf, 'utf8').match(/^WAIVED: ([A-Z0-9 -]+?)\s*\((.+)\)\s*$/m)) : null;
  // 10 Dec 2026 (ground rule 4): HARMONY cannot be waived; a VIBRANCY waiver maps to nothing (same set as scripts/qa/oqa_waivers.py NO_WAIVER)
  if (wl) { const ws = new Set(wl[1].trim().split(/\s+/).filter((c) => c !== 'HARMONY' && c !== 'VIBRANCY')); for (const x of rows) if (x.st === 'FAIL' && ws.has(x.check)) { x.st = 'WARN'; x.msg = `waived (${wl[2]}): ${x.msg}`; } } }
// LEAN MODE (client, 23 Dec 2026; scripts/lean.mjs): for reels posting from LEAN_FROM only what a viewer would call broken fails the draft; taste rows report.
{ let e = null; try { e = JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8'))[name] || null; } catch { /* no entry yet */ }
  if (isLean(e)) for (const x of rows) if (x.st === 'FAIL' && !BROKEN_DRAFT.includes(x.check)) { x.st = 'WARN'; x.msg = `${TASTE}: ${x.msg}`; } }
const fails = rows.filter((x) => x.st === 'FAIL'), hash = reelHash(r), build = secs(T0);
const first = fails[0], tm = (first && (first.msg.match(/(\d+(?:\.\d+)?)(?:-\d+(?:\.\d+)?)? ?s\b/) || [])[1]) || '-';
const verdict = LOCAL ? (!real ? `LOCAL DRAFT: PARTIAL ${hash} (${name}: FAKE voice; get the voice pack: node scripts/draft-local.mjs ${name})` : fails.length
  ? `LOCAL DRAFT: FAIL ${hash} ${first.check} ${tm === '-' ? '-' : tm + 's'} ${first.msg.slice(0, 160)}${fails.length > 1 ? ` (+${fails.length - 1} more)` : ''}` : `LOCAL DRAFT: PASS ${hash} (${name}, 540x960 30 fps, ${why}, ${total.toFixed(1)} s, built in ${build} s)`)
  : !fails.length && !real ? `DRAFT: PARTIAL ${hash} (${name}: motion checks only, FAKE voice; the gate needs the Draft workflow's real-voice draft)` : fails.length ? `DRAFT: FAIL ${hash} ${first.check} ${tm === '-' ? '-' : tm + 's'} ${first.msg.slice(0, 160)}${fails.length > 1 ? ` (+${fails.length - 1} more)` : ''}` : `DRAFT: PASS ${hash} (${name}, 1080x1920 30 fps crf 18 (checked at 540x960), ${why}, ${total.toFixed(1)} s, built in ${build} s)`;
log(''); log(`DRAFT CHECKS for ${name} (${total.toFixed(1)} s, ${why})`);
for (const x of rows) log(`${x.st.padEnd(4)} ${x.check.padEnd(9)} [${valid(x)}] ${x.msg.slice(0, x.st === "FAIL" ? 1500 : 150)}`);   // 10 Dec 2026: a FAIL prints in full (the second PACE problem was cut off and could not be fixed)
for (const l of lab) log(l);
log(`${rows.filter((x) => x.st === 'PASS').length} pass, ${fails.length} fail, ${rows.filter((x) => x.st === 'WARN').length} warn, ${rows.filter((x) => x.st === 'SKIP').length} skipped; ${timing.join(', ')}; total ${build} s; app file ${mb} MB`);
log(verdict);

const md = [verdict, '', `# Draft gate: ${name}`, '',
  `The whole reel at 1080x1920 and 30 fps (checks run on a 540x960 copy) with ${why}, then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). ${new Date().toISOString().slice(0, 16)}Z.`, '',
  '| Check | Result | Valid at | Detail |', '|---|---|---|---|',
  ...rows.map((x) => `| ${x.check} | ${x.st} | ${valid(x)} | ${x.msg.replace(/\|/g, '/').slice(0, 260)} |`), '',
  ...(lab.length ? ['## LAB lines (report only)', '', ...lab.map((l) => '- ' + l), ''] : []), `Timing: ${timing.join(', ')}; total ${build} s.`, ''].join('\n');
writeFileSync(join(work, `${name}.draft.md`), md);
if (argv.includes('--write') && !LOCAL) {
  if (!real) log('DRAFT: not written to review/: the gate needs the real voice (run the Draft workflow)');
  else { const caps = JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8')), e = caps[name], ch = e ? e.channel : kind;
    mkdirSync(join(root, 'review', ch), { recursive: true }); writeFileSync(join(root, 'review', ch, `${name}.draft.md`), md); log(`written to review/${ch}/${name}.draft.md`); }
}
process.exit(fails.length ? 1 : 0);
