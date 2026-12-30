#!/usr/bin/env node
// LOCAL DRAFT (18 Dec 2026; client yes on "run the automatic checks locally first, so cloud runs never fail on them", on condition that results stay the same
// or better). Mandatory before every Draft workflow dispatch for reels posting from LOCAL_FROM (scripts/local-gate.mjs refuses the cloud run otherwise).
// From 14 to 18 Dec, 28 of 60 cloud Drafts (about 16 min each) failed a gate a session can run: PACE 9, FLICKER 7, BLACKBG 3, POP 2, N4/N5, N14, ENDING,
// FILL, HARMONY. This runs the same gates here, in about 4-6 min, with the REAL voice:
//   node scripts/draft-local.mjs <reel name | config> [--run <Draft run id>] [--write] [--no-dispatch]
// 1. VOICE PACK (scripts/voice-pack.mjs): the narration, Kokoro's word times and the recogniser's words for the config's current voice-hash: from the cache,
//    the last Draft run of this reel (every cloud Draft ships its pack), else a voice-only cloud run (about 4-6 min, no frames). A script change costs one
//    voice-only run instead of a failed 16-min Draft.
// 2. PREFLIGHT-ALL with that voice (scripts/preflight-all.mjs: preview + Output QA, TEXT CLEAR, REVIEW LINT, RENDER SIZE, TEXT SIZE, EDGE STACK).
// 3. DRAFT CHECKS (scripts/draft.mjs --local): the reel at 540x960 (the size the checks read) and 30 fps in 3 parallel parts, the real voice, the kit sound
//    and the mixer, Output QA (PACE, ENDING, FLICKER, POP, BLACKBG, FILL, HARMONY, ...), LAB N5/N14, N4, LOOKKIT, MOTION, TEXT FIT, SOUND lines.
// 3b. UI CLEAN (20 Dec 2026, client: the hero UI read like "an unformatted document", and fixed faults came back in the next reel; scripts/qa/ui-clean.mjs,
//    scripts/kit/ui.js audit, design/archive/fixed-faults.md): the scene's hero cards, inputs, buttons, devices and type against every fault fixed once. A FAIL fails
//    this step for a scene with the clean-UI kit (/*ui:begin*/) or a reel posting from 22 Dec; older reels get the line as a report.
// 3c. SCRIPT CLEAR: see below (21 Dec 2026).
// 3d. HERO IDLE: see below (22 Dec 2026).
// 4. One line "LOCAL DRAFT: PASS|FAIL <fingerprint> ..." (--write puts it in review/<channel>/<name>.md, replacing the last one). The cloud Draft stays the gate
//    of record (full size, its own voice and recogniser on the final mix); this step only makes sure it is not spent on a known failure.
import { spawn, spawnSync } from 'node:child_process';
import { homedir } from 'node:os';
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { resolveReel, reelHash, root } from './showreel/resolve.mjs';
import { getPack } from './voice-pack.mjs';
import { isLean, TASTE } from './lean.mjs';

const argv = process.argv.slice(2), at = (k) => (argv.includes(k) ? argv[argv.indexOf(k) + 1] : null);
if (!argv[0] || argv[0].startsWith('--')) { console.error('Usage: node scripts/draft-local.mjs <reel name | config> [--run <Draft run id>] [--write] [--no-dispatch]'); process.exit(2); }
process.chdir(root);
const T0 = Date.now(), r = resolveReel(argv[0]), { name, cfgPath, kind } = r, log = (s) => console.log(s);
if (kind !== 'web' && kind !== 'c3') { log(`LOCAL DRAFT: ${name} is a ${kind} reel: the Draft workflow covers seek scenes only, nothing to run`); process.exit(0); }
const run = (cmd, args, env = {}) => new Promise((ok) => { const p = spawn(cmd, args, { env: { ...process.env, ...env }, stdio: ['ignore', 'pipe', 'pipe'] }); let out = '';
  p.stdout.on('data', (d) => { out += d; process.stdout.write(d); }); p.stderr.on('data', (d) => { out += d; process.stderr.write(d); }); p.on('close', (c) => ok({ code: c, out })); });
const last = (out, re) => (out.split('\n').filter((l) => re.test(l)).pop() || '').trim();

// the tools the cloud Draft installs (scripts/qa/tools.sh, the Draft workflow's sound samples), once per container
const sh = (c) => spawnSync('bash', ['-c', c], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
if (sh('python3 -c "import numpy, scipy, PIL"').status) { log('setup: pip install scipy numpy Pillow'); sh('python3 -m pip install --quiet scipy==1.14.1 numpy Pillow'); }
if (sh('command -v tesseract').status) { log('setup: apt-get install tesseract-ocr (NUMBERS, SYNC, EDGES)'); sh('(sudo apt-get update -qq; sudo apt-get install -y -qq --no-install-recommends tesseract-ocr tesseract-ocr-eng) >/dev/null 2>&1'); }
const SFX = join(homedir(), '.cache/cc0-sounds'); if (!existsSync(join(SFX, 'SOURCE.txt'))) { log('setup: recorded sound samples (scripts/sound/fetch-samples.sh)'); sh(`bash scripts/sound/fetch-samples.sh '${SFX}'`); }
if (existsSync(join(SFX, 'SOURCE.txt'))) process.env.SFX_SAMPLES = SFX;

let pack;
try { pack = await getPack(argv[0], { run: at('--run'), dispatch: !argv.includes('--no-dispatch'), log }); }
catch (e) { log(`LOCAL DRAFT: FAIL ${reelHash(r)} VOICE PACK - ${e.message}`); process.exit(1); }
log(pack.dir ? `VOICE PACK: ${pack.hash} (${pack.note})` : `VOICE PACK: ${pack.note}`);
const voiceArgs = pack.dir ? ['--voice', join(pack.dir, 'narration.wav'), '--words', join(pack.dir, 'words.json'), '--heard', join(pack.dir, 'heard.json')] : [];

const pf = await run('node', ['scripts/preflight-all.mjs', cfgPath, ...(pack.dir ? ['--voice', join(pack.dir, 'narration.wav')] : []), ...(argv.includes('--write') ? ['--write'] : [])]);
const pfLine = last(pf.out, /^PREFLIGHT-ALL: /);
let caps = {}; try { caps = JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8'))[name] || {}; } catch { /* no entry yet */ }
let scene = null; try { scene = JSON.parse(readFileSync(cfgPath, 'utf8')).seek || null; } catch { /* not a seek config */ }
let uiLine = '', uiGate = false;
if (scene && existsSync(join(root, scene))) {
  const ui = await run('node', ['scripts/qa/ui-clean.mjs', scene]), probs = ui.out.split('\n').filter((l) => /^\s+PU: /.test(l)).map((l) => l.trim().replace(/^PU: /, ''));
  uiGate = readFileSync(join(root, scene), 'utf8').includes('/*ui:begin*/') || String(caps.postOn || '') >= '2026-12-22';
  uiLine = /UI CLEAN: PASS/.test(ui.out) ? `UI CLEAN: PASS (${name}; ${new Date().toISOString().slice(0, 16)}Z)`
    : /UI CLEAN: FAIL/.test(ui.out) ? `UI CLEAN: FAIL${uiGate ? '' : ' (report only: reel before K12)'} ${probs.map((x) => x.split(':')[0]).join('; ')}`.slice(0, 600) : '';
  if (!uiLine) uiGate = false;
}
// 3c. SCRIPT CLEAR (21 Dec 2026, client on the hydroplaning voiceover: "the transcripts have to be clear"; scripts/qa/script-clear.mjs, fixed-faults F24-F28):
//    topic named in the first two sentences, no bare label lines, no repeated last line, the hook's words spoken, no sound-alike traps. FAIL fails this
//    step for reels posting from 23 Dec; older reels get the line as a report.
const sc = await run('node', ['scripts/qa/script-clear.mjs', cfgPath]), scProbs = sc.out.split('\n').filter((l) => /^\s+SC: /.test(l)).map((l) => l.trim().replace(/^SC: /, ''));
const scGate = String(caps.postOn || '') >= '2026-12-23';
const scLine = /SCRIPT CLEAR: PASS/.test(sc.out) ? `SCRIPT CLEAR: PASS (${name}; ${new Date().toISOString().slice(0, 16)}Z)`
  : /SCRIPT CLEAR: FAIL/.test(sc.out) ? `SCRIPT CLEAR: FAIL${scGate ? '' : ' (report only: posts before 23 Dec)'} ${scProbs.map((x) => x.split(':')[0]).join('; ')}`.slice(0, 600) : '';
// 3d. HERO IDLE (22 Dec 2026, morning audit kit piece; fixed-faults F14, the hero-zone motion floor the 21 Dec core review accepted; client 19 Dec "keep the
//    motion", 20 Dec "doesn't do much ... around 10 seconds"): scripts/qa/hero-idle.mjs steps the scene every 0.1 s and fails a hero that sits 3 s+ while
//    the room moves (or 4 s+ with nothing moving) before the send line. FAIL fails this step for reels posting from 23 Dec; older reels get a report.
let hiLine = '';
if (scene && existsSync(join(root, scene))) {
  const hi = await run('node', ['scripts/qa/hero-idle.mjs', scene]), hiProbs = hi.out.split('\n').filter((l) => /^\s+HERO (IDLE|STILL) \d/.test(l)).map((l) => l.trim().split(':')[0]);
  hiLine = /HERO IDLE: PASS/.test(hi.out) ? `HERO IDLE: PASS (${name}; ${new Date().toISOString().slice(0, 16)}Z)`
    : /HERO IDLE: FAIL/.test(hi.out) ? `HERO IDLE: FAIL${String(caps.postOn || '') >= '2026-12-23' ? '' : ' (report only: posts before 23 Dec)'} ${hiProbs.join('; ')}`.slice(0, 400) : '';
}
const hiGate = String(caps.postOn || '') >= '2026-12-23';
// 3e. HERO ACTS (22 Dec 2026, client 11:08 IST "it seems mostly static now", 11:10 IST "make the main object act through the whole story"; F29):
//    scripts/qa/hero-acts.mjs compares the main object's SHAPES with one second later and leaves out drift, rain, glow and wobble (each spot's own
//    usual change is its floor). FAIL (acting under 75 % of the story, or a still stretch over 2.5 s before the send line) fails this step for reels
//    posting from 22 Dec (today's reworks included); nothing older is re-checked.
let haLine = '';
if (scene && existsSync(join(root, scene))) {
  const ha = await run('node', ['scripts/qa/hero-acts.mjs', scene]), haProbs = ha.out.split('\n').filter((l) => /^\s+HERO (ACTS \d|STANDS)/.test(l)).map((l) => l.trim().split(':')[0]);
  haLine = /HERO ACTS: PASS/.test(ha.out) ? `HERO ACTS: PASS (${name}; ${new Date().toISOString().slice(0, 16)}Z)`
    : /HERO ACTS: FAIL/.test(ha.out) ? `HERO ACTS: FAIL${String(caps.postOn || '') >= '2026-12-22' ? '' : ' (report only: posts before 22 Dec)'} ${haProbs.join('; ')}`.slice(0, 400) : '';
}
const haGate = String(caps.postOn || '') >= '2026-12-22';
// 3f. CAPTION ROOM (30 Dec 2026, morning audit): a subtitle that would need a third row with 5 % less width; reported, never blocking (scripts/qa/caption-room.mjs)
const crLine = scene && existsSync(join(root, scene)) ? last((await run('node', ['scripts/qa/caption-room.mjs', cfgPath])).out, /CAPTION ROOM: /) : '';
const dr = await run('node', ['scripts/draft.mjs', cfgPath, '--local', '--lab', ...voiceArgs]);
const drLine = last(dr.out, /^LOCAL DRAFT: /), hash = reelHash(r), secs = Math.round((Date.now() - T0) / 1000);
// LEAN MODE (client, 23 Dec 2026; scripts/lean.mjs): for reels posting from LEAN_FROM, UI CLEAN, SCRIPT CLEAR, HERO IDLE and HERO ACTS are taste
// measurements: they still run and print here, but only preflight-all and the draft's broken checks decide the verdict.
if (isLean(caps)) { uiGate = false; for (const l of [uiLine, scLine, hiLine, haLine]) if (/: FAIL/.test(l)) console.log(`  REPORTED ${l.slice(0, 160)} (${TASTE})`); }
const leanOff = isLean(caps);
const pfOk = /^PREFLIGHT-ALL: PASS/.test(pfLine), uiOk = !(uiGate && /^UI CLEAN: FAIL/.test(uiLine)), scOk = !(!leanOff && scGate && /^SCRIPT CLEAR: FAIL/.test(scLine)), hiOk = !(!leanOff && hiGate && /^HERO IDLE: FAIL/.test(hiLine)), haOk = !(!leanOff && haGate && /^HERO ACTS: FAIL/.test(haLine)), drOk = /^LOCAL DRAFT: PASS/.test(drLine) && uiOk && scOk && hiOk && haOk;
const verdict = pfOk && drOk ? `LOCAL DRAFT: PASS ${hash} voice ${pack.hash || 'none'} (${name}; preflight-all + draft checks at 540x960 30 fps, real voice; ${new Date().toISOString().slice(0, 16)}Z, ${secs} s)`
  : `LOCAL DRAFT: FAIL ${hash} ${!pfOk ? (pfLine.replace(/^PREFLIGHT-ALL: (FAIL )?/, 'PREFLIGHT ') || 'PREFLIGHT did not finish') : !uiOk ? uiLine : !scOk ? scLine : !hiOk ? hiLine : !haOk ? haLine : drLine.replace(/^LOCAL DRAFT: (FAIL \S+ )?/, '') || 'DRAFT CHECKS did not finish'}`.slice(0, 400);
log(''); if (uiLine) log(uiLine); if (scLine) log(scLine); if (hiLine) log(hiLine); if (haLine) log(haLine); if (crLine) log(crLine); log(verdict);
if (argv.includes('--write')) {
  const ch = caps.channel || kind;
  const rf = join(root, 'review', ch, `${name}.md`); mkdirSync(join(root, 'review', ch), { recursive: true });
  const txt = existsSync(rf) ? readFileSync(rf, 'utf8') : '';
  let out = /^LOCAL DRAFT: .*$/m.test(txt) ? txt.replace(/^LOCAL DRAFT: .*$/m, verdict) : txt.replace(/\n*$/, '\n\n') + verdict + '\n';
  if (uiLine) out = /^UI CLEAN: .*$/m.test(out) ? out.replace(/^UI CLEAN: .*$/m, uiLine) : out.replace(/\n*$/, '\n') + uiLine + '\n';
  if (scLine) out = /^SCRIPT CLEAR: .*$/m.test(out) ? out.replace(/^SCRIPT CLEAR: .*$/m, scLine) : out.replace(/\n*$/, '\n') + scLine + '\n';
  if (hiLine) out = /^HERO IDLE: .*$/m.test(out) ? out.replace(/^HERO IDLE: .*$/m, hiLine) : out.replace(/\n*$/, '\n') + hiLine + '\n';
  if (haLine) out = /^HERO ACTS: .*$/m.test(out) ? out.replace(/^HERO ACTS: .*$/m, haLine) : out.replace(/\n*$/, '\n') + haLine + '\n';
  writeFileSync(rf, out);
  log(`written to review/${ch}/${name}.md`);
}
process.exit(pfOk && drOk ? 0 : 1);
