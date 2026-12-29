#!/usr/bin/env node
// The full check before render 1 (owner, 26 Nov 2026: "yes, build the check"; design/todo.md "Full check before render 1"; design/runbook-reels.md "Preflight").
// On 25-26 Nov most render 1s failed on things a local check could catch, and every extra render plus its session costs about $8-15. One command,
// every channel (web showreel, Turns Out, tech kit, tech picture engine), all local, no GitHub render:
//   node scripts/preflight-all.mjs <reel name | config path> [--write] [--keep] [--voice <narration.wav>] [--only-textclear]
// 1. PREVIEW: the reel at 360x640 and 10 fps (web / Turns Out: scripts/showreel/seek.mjs --preview; tech kit: techkit/capture.cjs at 1/3 scale;
//    tech picture engine: techreel/make.py --preview), with the real voice when --voice is given, else silence (the voice is a fake one: the
//    scene is timed to simulated word times, as in the stills check).
// 2. OUTPUT QA on that preview, scripts/qa/output-qa.py with its own thresholds (scale-free: it reads frames at fixed sizes), the checks that need the
//    real sound (LOUD, SOUND, DEAD, PACE, MUTE, SYNC, NUMBERS) left to the render's Output QA (SKIP, said aloud); OQA_PREVIEW=1.
// 3. TEXT CLEAR every 0.25 s: every text against everything else on the frame and against the subtitle pill (scripts/showreel/textclear.mjs + .py:
//    the frame with and without the text, 8 px of room, text against text).
// 4. REVIEW LINT: the review file's items filled, the direction card APPROVED, a PREMIUM line (all three scores 7+), the CRITIC lines in the exact
//    "CRITIC: READY" / "CRITIC: NOT READY" form.
// 5. RENDER SIZE (13 Dec 2026; client picked "Fix 1-3 now"): web and Turns Out scenes probed at 1080x1920 (scripts/showreel/render-size.mjs) and
//    judged with a margin (scripts/qa/render-size.py): BULK (cores over 120 px, render fails at 150), SPREAD (over 9 %, render fails at 10 %; web only)
//    and CARDS (8 css px+ between opaque cards at every 1/30 s frame, through the landing overshoot). Reel 75 passed all three on its preview
//    and draft and failed them on render #1 or in the critic's frame probe.
// 5b. TEXT SIZE (client, 14 Dec 2026: "the text gets really small" when a card steps up): every visible text measured as DRAWN (font-size x on-screen
//    scale, 1080 frame) every 0.25 s; under 36 px for 0.5 s+ fails (scripts/qa/text-size.mjs). EDGE STACK (client, 14 Dec: doubled edges "evident at
//    multiple places"): a card with two outlines at once (edge light, glow halo, rim, ring) for 0.2 s+ fails (scripts/qa/edge-stack.mjs). Web and Turns Out.
// 6. One line: "PREFLIGHT-ALL: PASS <fingerprint>" or "PREFLIGHT-ALL: FAIL <check> <time> <what>". --write puts it in the review file;
//    scripts/review-gate.mjs refuses render 1 without a PASS whose fingerprint matches the config and scene (reels posting from 27 Nov 2026).
import { spawn, spawnSync } from 'node:child_process';
import { readFileSync, writeFileSync, existsSync, mkdirSync, rmSync, readdirSync, copyFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { resolveReel, reelHash, root } from './showreel/resolve.mjs';
import { simWords } from './showreel/flow.mjs';
import { reviewProblems, reviewPath, PREFLIGHT_FROM, C3_3D } from './review-gate.mjs';
import { isLean, brokenPreflight, TASTE } from './lean.mjs';

const argv = process.argv.slice(2), at = (k) => (argv.includes(k) ? argv[argv.indexOf(k) + 1] : null);
if (!argv[0] || argv[0].startsWith('--')) { console.error('Usage: node scripts/preflight-all.mjs <reel name | config path> [--write] [--keep] [--voice narration.wav]'); process.exit(2); }
process.chdir(root);
const T0 = Date.now(), r = resolveReel(argv[0]), { name, kind, cfg, cfgPath } = r;
const env = { ...process.env, PW_FROM: process.env.PW_FROM || (existsSync(join(root, 'node_modules/playwright')) ? join(root, 'node_modules/') : '/opt/node-tools/node_modules/'), KIT_Q: process.env.KIT_Q || '0.5' };
const work = resolve('out/preflight', name); rmSync(work, { recursive: true, force: true }); mkdirSync(work, { recursive: true });
const log = (s) => console.log(s);
const run = (cmd, args, o = {}) => new Promise((ok) => { const p = spawn(cmd, args, { env: { ...env, ...(o.env || {}) }, stdio: ['ignore', 'pipe', 'pipe'] }); let out = ''; p.stdout.on('data', (d) => { out += d; }); p.stderr.on('data', (d) => { out += d; }); p.on('close', (c) => ok({ code: c, out })); });
const fails = [];   // { check, time, what }
// c3-3d lane: LOOK (vs the dark gold reel), FILL (picture extent over the captions), GRADE (black point of the dark look), HARMONY (flat house-palette ground chroma / hero lift)
const C3_3D_DROPPED_OQA = ['OQA-LOOK', 'OQA-FILL', 'OQA-GRADE', 'OQA-HARMONY'];
const fail = (check, time, what) => fails.push({ check, time, what });
const dur = kind === 'kit' ? null : kind === 'pil' ? +(cfg.dur || 20) : +cfg.dur;
// LENGTH (owner, 1 Dec 2026): 15-19 s reels reached 1,000+, 20-30 s reels stopped at about 125 on all three channels; nothing over 18 s.
// a reel's config may carry "max_len" (owner, 2 Dec 2026: full sentences matter more than length, up to 20 s; showreel-57-inputzoom); every other reel keeps 18 s
// owner, 5 Dec 2026: reels may run a little longer, aim 17-19 s, hard limit 19.5 s (one-week test, then reach and 3 s hold are compared)
// client, 23 Dec 2026: Tech buyer's-question reels run longer so the story has room (our Nov breakouts: wireless-worth 41.7 s, night-mode 43 s, ai-memory 30.7 s);
// a Tech config may carry max_len up to 40; Turns Out keeps 25
// client, 29 Dec 2026: a web reel may pass 20 s when the viewer needs it to follow ("if we need to go past 20-second window, we should go"); up to 45, only where its config says so
const TURNS_OUT = /^showreel-c3-/.test(cfg.name || '');
const lenCap = /^showreel-tech-/.test(cfg.name || '') ? 40 : TURNS_OUT ? 25 : 45;
// the c3-3d lane (client 23 Dec 2026; design/c3-3d-lane.md): the "Why is it like that?" episodes are 20-35 s by the agreed series format
const ENGINE = (() => { try { return (JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8'))[cfg.name] || {}).engine || ''; } catch { return ''; } })();
// the story channel (client's coordinator, 24 Dec 2026; design/story-lane.md): short stories run up to 60 s and may be light; only for captions.json "channel": "story"
const STORY = (() => { try { return (JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8'))[cfg.name] || {}).channel === 'story'; } catch { return false; } })();
const STORY_DROPPED = ['OQA-BULK', 'RENDER-SIZE-BULK', 'OQA-SPREAD', 'RENDER-SIZE-SPREAD'];   // near-white shapes (a light page is the look) and an emptier lower third (a chat screen)
const maxLen = STORY ? 60 : ENGINE === C3_3D ? 35 : Math.min(lenCap, +cfg.max_len || 19.5);   // 16 Dec 2026 audit rules (client-approved research): web stories run 20-25 s at ~2.3 words/s, so a config may carry max_len up to 25
if (dur && dur > maxLen) fail('LENGTH', dur, `the reel is ${dur} s; the limit is ${maxLen} s (aim 17-19 s): cut words, not pace`);

// ---- 1 + 2: preview, then Output QA on it ----
const previewAndQa = async () => {
  const silent = join(work, 'preview-silent.mp4'), mp4 = join(work, 'preview.mp4'), t0 = Date.now();
  let res;
  if (kind === 'web' || kind === 'c3') {
    const words = join(work, 'words.json'); writeFileSync(words, JSON.stringify({ words: simWords(cfg).words }));
    res = await run('node', ['scripts/showreel/seek.mjs', cfgPath, silent, '--preview'], { env: { VOICE_WORDS: words } });
  } else if (kind === 'kit') {
    const b = await run('python3', ['techkit/make.py', r.slug, '--fake-vo', '--build-only']); if (b.code) { fail('PREVIEW', '-', 'techkit/make.py could not build the scene: ' + b.out.trim().split('\n').slice(-3).join(' | ')); return; }
    const out = join(root, 'out/techreel', r.slug), TL = JSON.parse(readFileSync(join(out, 'timeline.json'), 'utf8')), n = Math.ceil(TL.total * 10), fr = join(work, 'frames'); mkdirSync(fr);
    const W = 3, per = Math.ceil(n / W);   // three Chrome workers
    const caps = await Promise.all([...Array(W).keys()].filter((i) => i * per < n).map((i) => run('node', ['techkit/capture.cjs', join(out, 'scene.html'), fr, '10', String(i * per), String(Math.min(n, (i + 1) * per))], { env: { KIT_SCALE: String(360 / 1080), KITSCALE: String(360 / 1080) } })));
    const bad = caps.find((c) => c.code); if (bad) { fail('PREVIEW', '-', 'frame capture failed: ' + bad.out.trim().split('\n').slice(-2).join(' | ')); return; }
    res = await run('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', '10', '-i', join(fr, 'f%05d.jpg'), '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '23', '-pix_fmt', 'yuv420p', silent]);
    const subj = readdirSync(fr).filter((f) => /^subject_\d+\.json$/.test(f)).flatMap((f) => JSON.parse(readFileSync(join(fr, f), 'utf8'))).sort((a, b) => a[0] - b[0]);
    if (subj.length) writeFileSync(join(work, 'preview.subject0.json'), JSON.stringify(subj));
  } else {
    res = await run('python3', ['techreel/make.py', r.slug, '--fake-vo', '--preview']);
    const s = join(root, 'out/techreel', r.slug, 'preview-silent.mp4'); if (existsSync(s)) copyFileSync(s, silent);
  }
  if (res.code || !existsSync(silent)) { fail('PREVIEW', '-', 'the preview did not build: ' + res.out.trim().split('\n').slice(-3).join(' | ')); return; }
  const voice = at('--voice'), pageErr = /page errors?:/i.test(res.out) ? res.out.split('\n').find((l) => /page errors?/i.test(l)) : null;
  if (pageErr) fail('PREVIEW', '-', pageErr.trim().slice(0, 200));
  const total = +(spawnSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', silent], { encoding: 'utf8' }).stdout) || 20;
  const mux = await run('ffmpeg', ['-y', '-loglevel', 'error', '-i', silent, ...(voice ? ['-i', voice] : ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-t', String(total), mp4]);
  if (mux.code) { fail('PREVIEW', '-', 'mux failed: ' + mux.out.slice(-200)); return; }
  // seek.mjs wrote the subject box next to the silent file; Output QA reads <preview>.subject*.json (16 Dec: HARMONY H6 read the default zone without this)
  for (const f of readdirSync(work).filter((x) => /^preview-silent\.subject\d+\.json$/.test(x))) copyFileSync(join(work, f), join(work, f.replace('preview-silent', 'preview')));
  log(`PREVIEW: ${mp4} (360x640, 10 fps, ${total.toFixed(1)} s, ${voice ? 'real voice' : 'silent: fake voice timings'}) built in ${Math.round((Date.now() - t0) / 1000)} s`);
  const qa = await run('python3', ['scripts/qa/output-qa.py', mp4, cfgPath, '--fails', join(work, 'oqa-fails.txt')], { env: { OQA_PREVIEW: '1' } });
  writeFileSync(join(work, 'oqa.txt'), qa.out);
  const lines = qa.out.split('\n').filter((l) => /^OQA /.test(l)), count = (s) => lines.filter((l) => l.startsWith('OQA ') && new RegExp(`^OQA \\S+: ${s}\\b`).test(l)).length;
  for (const l of lines.filter((x) => /: (FAIL|WARN)\b/.test(x))) log(l.replace(/ \[guards:.*$/, ''));
  log(`OUTPUT QA (preview): ${count('PASS')} pass, ${count('FAIL')} fail, ${count('WARN')} warn, ${count('SKIP')} skipped (sound and voice checks run on the render)`);
  for (const l of lines.filter((x) => /: FAIL\b/.test(x))) { const m = l.match(/^OQA (\S+): FAIL (.*?)(?: \[guards:.*)?$/), t = (m[2].match(/(\d+(?:\.\d+)?)(?:-\d+(?:\.\d+)?)? ?s\b/) || [])[1]; fail('OQA-' + m[1], t ? t + 's' : '-', m[2].slice(0, 220)); }
  if (!lines.length) fail('OQA', '-', 'Output QA printed nothing: ' + qa.out.trim().split('\n').slice(-2).join(' | '));
};

// ---- 3: TEXT CLEAR ----
const textClear = async () => {
  const dump = join(work, 'textclear'), t0 = Date.now();
  let d;
  if (kind === 'pil') d = await run('python3', ['techreel/make.py', r.slug, '--fake-vo', '--textclear', dump]);
  else {
    if (kind === 'kit') { const b = await run('python3', ['techkit/make.py', r.slug, '--fake-vo', '--build-only']); if (b.code) { fail('TEXT-CLEAR', '-', 'techkit/make.py could not build the scene'); return; } }
    const words = join(work, 'words.json'); if (kind !== 'kit' && !existsSync(words)) writeFileSync(words, JSON.stringify({ words: simWords(cfg).words }));
    d = await run('node', ['scripts/showreel/textclear.mjs', cfgPath, dump, ...(kind === 'kit' ? ['--scene', join(root, 'out/techreel', r.slug, 'scene.html')] : [])], { env: kind === 'kit' ? {} : { VOICE_WORDS: words } });
  }
  if (d.code || !existsSync(join(dump, 'meta.json'))) { fail('TEXT-CLEAR', '-', 'the pictures did not build: ' + d.out.trim().split('\n').slice(-3).join(' | ')); return; }
  const meta = JSON.parse(readFileSync(join(dump, 'meta.json'), 'utf8')); if (meta.errors && meta.errors.length) fail('TEXT-CLEAR', '-', 'page errors: ' + meta.errors[0].slice(0, 160));
  const a = await run('python3', ['scripts/showreel/textclear.py', dump, '--config', cfgPath]);
  const line = a.out.split('\n').find((l) => /^TEXT CLEAR:/.test(l)) || 'TEXT CLEAR: no result: ' + a.out.trim().slice(-200);
  log(line + ` [${Math.round((Date.now() - t0) / 1000)} s]`);
  if (/^TEXT CLEAR: FAIL/.test(line)) for (const p of line.replace(/^TEXT CLEAR: FAIL /, '').replace(/ \(\+\d+ more\)$/, '').split(' | ')) fail('TEXT-CLEAR', (p.match(/^([\d.]+)-/) || [])[1] ? p.match(/^([\d.]+)-/)[1] + 's' : '-', p.replace(/^[\d.\-]+ s: /, ''));
  else if (!/^TEXT CLEAR: ok/.test(line)) fail('TEXT-CLEAR', '-', line);
};

// ---- 5: render size (BULK, SPREAD, CARDS with a margin) ----
const renderSize = async () => {
  if (kind !== 'web' && kind !== 'c3') return;
  const dir = join(work, 'render-size'), t0 = Date.now(), words = join(work, 'words.json');
  if (!existsSync(words)) writeFileSync(words, JSON.stringify({ words: simWords(cfg).words }));
  const pr = await run('node', ['scripts/showreel/render-size.mjs', cfgPath, dir], { env: { VOICE_WORDS: words } });
  if (pr.code || !existsSync(join(dir, 'cards.json'))) { fail('RENDER-SIZE', '-', 'the probe did not run: ' + pr.out.trim().split('\n').slice(-2).join(' | ')); return; }
  const q = await run('python3', ['scripts/qa/render-size.py', dir, '--channel', kind, '--config', cfgPath]);
  for (const l of q.out.split('\n').filter((x) => /^RENDER-SIZE /.test(x))) {
    log(l); const m = l.match(/^RENDER-SIZE (\S+): FAIL (.*)$/);
    if (m) { const tm = (m[2].match(/at (\d+(?:\.\d+)?) s\b/) || m[2].match(/(\d+(?:\.\d+)?)-\d+(?:\.\d+)? s\b/) || [])[1]; fail('RENDER-SIZE-' + m[1], tm ? tm + 's' : '-', m[2].slice(0, 220)); }
  }
  if (!/^RENDER-SIZE /m.test(q.out)) fail('RENDER-SIZE', '-', 'no result: ' + q.out.trim().slice(-200));
  log(`RENDER SIZE: probed at 1080x1920 in ${Math.round((Date.now() - t0) / 1000)} s`);
};

// ---- 5b: text size as drawn (through carries and scales) ----
const textSize = async () => {
  if (kind !== 'web' && kind !== 'c3') return;
  const q = await run('node', ['scripts/qa/text-size.mjs', cfgPath]), l = (q.out.match(/OWNERCHECK TEXT SIZE .*/) || [''])[0];
  log(l ? l.replace(/^OWNERCHECK /, '') : 'TEXT SIZE: no result');
  if (!l) fail('TEXT-SIZE', '-', 'the probe did not run: ' + q.out.trim().split('\n').slice(-2).join(' | '));
  else if (/ FAIL: /.test(l)) for (const x of l.replace(/^.*? FAIL: /, '').replace(/ \(floor.*$/, '').split('; ')) fail('TEXT-SIZE', ((x.match(/at ([\d.]+)-/) || [])[1] || '-') + 's', x.slice(0, 200) + ' (36 px+ as drawn)');
  const e = await run('node', ['scripts/qa/edge-stack.mjs', cfgPath]), m = (e.out.match(/OWNERCHECK EDGE STACK .*/) || [''])[0];
  log(m ? m.replace(/^OWNERCHECK /, '') : 'EDGE STACK: no result');
  if (!m) fail('EDGE-STACK', '-', 'the probe did not run: ' + e.out.trim().split('\n').slice(-2).join(' | '));
  else if (/ FAIL: /.test(m)) for (const x of m.replace(/^.*? FAIL: /, '').replace(/ \(one edge.*$/, '').split('; ')) fail('EDGE-STACK', ((x.match(/at ([\d.]+)-/) || [])[1] || '-') + 's', x.slice(0, 200) + ' (one edge per object at a time)');
  // COLOUR ROLES (kit round, 14 Dec 2026): frame vs content colour families, one big accent at a time. Report only until 28 Dec 2026 (open-items).
  const c = await run('node', ['scripts/qa/colour-roles.mjs', cfgPath]), cr = (c.out.match(/OWNERCHECK COLOUR ROLES .*/) || [''])[0];
  log(cr ? cr.replace(/^OWNERCHECK /, '') : 'COLOUR ROLES: no result');
};

// ---- 4: review-file lint ----
const lint = () => {
  const caps = JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8')), e = caps[name];
  if (!e) { fail('REVIEW', '-', `${name} has no entry in templates/showreels/captions.json`); return; }
  const f = join(root, reviewPath(e.channel, name));
  for (const p of reviewProblems(name, e, { render: true, preflight: false })) fail('REVIEW', '-', p.replace(/^review\/[^:]*: /, '').slice(0, 220));
  if (!existsSync(f)) return;
  const txt = readFileSync(f, 'utf8').split('\n');
  // LEAN MODE (client, 23 Dec 2026; scripts/lean.mjs): the PREMIUM self-scores and the direction card are taste notes for reels posting from LEAN_FROM
  if (isLean(e)) { log(`  REVIEW lint: lean mode, no PREMIUM scores or direction card needed (${TASTE})`); return; }
  // PREMIUM: "PREMIUM: animation 7/10 (..), cleanliness 7.5/10 (..), premium 7/10 (..)" or "PREMIUM 7 / 7.5 / 7"; every score 7+ (design/runbook-reels.md "Preflight")
  const pl = txt.filter((l) => /^PREMIUM\b/.test(l));
  if (!pl.length) fail('REVIEW', '-', 'no PREMIUM line (the builder\'s own Premium check, design/archive/critic.md "Premium check"): animation, cleanliness and premium out of 10');
  else {
    const l = pl[0], m = l.match(/^PREMIUM[:\s]+(\d+(?:\.\d+)?)\s*\/\s*(\d+(?:\.\d+)?)\s*\/\s*(\d+(?:\.\d+)?)/), named = [...l.matchAll(/\b(animation|cleanliness|premium)\s+(\d+(?:\.\d+)?)/gi)].map((x) => +x[2]);
    const s = m ? m.slice(1).map(Number) : named;
    if (s.length < 3) fail('REVIEW', '-', 'the PREMIUM line needs three scores (animation, cleanliness, premium): "PREMIUM: animation n/10 (t ..), cleanliness n/10 (t ..), premium n/10 (t ..)"');
    else if (Math.min(...s) < 7) fail('REVIEW', '-', `PREMIUM has a score under 7 (${s.join(' / ')}): fix before the render`);
  }
  for (const l of txt.filter((x) => /^\s*CRITIC\b/.test(x))) if (!/^CRITIC: (READY|NOT READY)\b/.test(l)) fail('REVIEW', '-', `a CRITIC line not in the exact form "CRITIC: READY" / "CRITIC: NOT READY" (the app cannot read it): "${l.slice(0, 50)}"`);
  if (!txt.some((l) => /^STILLS CHECK: APPROVED\b/m.test(l)) && !existsSync(join(root, `review/${e.channel}/${name}.direction.md`)) && !(e.engine === C3_3D && existsSync(join(root, `review/${e.channel}/${name}.board.md`)))) fail('REVIEW', '-', 'no direction card');
};

log(`PREFLIGHT-ALL for ${name} (${kind}, ${cfgPath})`);
lint();
const quick = argv.includes('--only-textclear');   // while fixing a scene: just step 3 (a PASS is never written from it)
await Promise.all([quick ? null : previewAndQa(), textClear(), quick ? null : renderSize(), quick ? null : textSize()]);
const secs = Math.round((Date.now() - T0) / 1000), hash = reelHash(r);
const order = ['PREVIEW', 'OQA', 'RENDER-SIZE', 'TEXT-CLEAR', 'REVIEW'], rank = (c) => { const i = order.findIndex((o) => c.startsWith(o)); return i < 0 ? 9 : i; };
// Waivers (owner chat, 4 Dec 2026): 'WAIVED: CHECK ... (who, why)' in the review file drops exactly those Output QA checks (OQA-<CHECK>) from the fails.
{ const rf = join(root, 'review', r.kind, `${name}.md`); const wl = existsSync(rf) ? readFileSync(rf, 'utf8').match(/^WAIVED: ([A-Z0-9 -]+?)\s*\((.+)\)\s*$/m) : null;
  // 10 Dec 2026 (ground rule 4): HARMONY cannot be waived; a VIBRANCY waiver maps to nothing (scripts/qa/oqa_waivers.py NO_WAIVER)
  if (wl) { const ws = new Set(wl[1].trim().split(/\s+/).filter((c) => c !== 'HARMONY' && c !== 'VIBRANCY').flatMap((c) => [`OQA-${c}`, c])); for (let i = fails.length - 1; i >= 0; i--) if (ws.has(fails[i].check)) { log(`  WAIVED ${fails[i].check} (${wl[2]})`); fails.splice(i, 1); } } }
// the c3-3d lane drops only the Output QA checks that measure the old Turns Out look (design/c3-3d-lane.md); they still print, as DROPPED
// ELEMENTS: the c3-3d lane keeps its dead-time half (nothing new for over 3.0 s) and drops "pictures per 10 s" (the old multi-picture journey; an episode is one object)
if (ENGINE === C3_3D) for (let i = fails.length - 1; i >= 0; i--) { const f = fails[i], g = f.check === 'OQA-ELEMENTS' && f.what.match(/longest stretch with nothing new (\d+(?:\.\d+)?) s/); if (g && +g[1] <= 3.0) { log(`  DROPPED OQA-ELEMENTS pictures per 10 s (c3-3d lane; longest stretch with nothing new ${g[1]} s, at most 3.0)`); fails.splice(i, 1); } }
if (ENGINE === C3_3D) for (let i = fails.length - 1; i >= 0; i--) if (C3_3D_DROPPED_OQA.includes(fails[i].check)) { log(`  DROPPED ${fails[i].check} (c3-3d lane, design/c3-3d-lane.md): ${fails[i].what.slice(0, 120)}`); fails.splice(i, 1); }
if (STORY) for (let i = fails.length - 1; i >= 0; i--) if (STORY_DROPPED.includes(fails[i].check)) { log(`  DROPPED ${fails[i].check} (story channel, design/story-lane.md): ${fails[i].what.slice(0, 120)}`); fails.splice(i, 1); }
// LEAN MODE (client, 23 Dec 2026; scripts/lean.mjs): for reels posting from LEAN_FROM only what a viewer would call broken fails; taste checks print as reported
{ let e = null; try { e = JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8'))[name] || null; } catch { /* no entry yet */ }
  if (isLean(e)) for (let i = fails.length - 1; i >= 0; i--) if (!brokenPreflight(fails[i].check)) { log(`  REPORTED ${fails[i].check} (${TASTE}): ${fails[i].what.slice(0, 140)}`); fails.splice(i, 1); } }
fails.sort((a, b) => rank(a.check) - rank(b.check));
for (const f of fails) log(`  FAIL ${f.check} ${f.time}: ${f.what}`);
const verdict = fails.length ? `PREFLIGHT-ALL: FAIL ${fails[0].check} ${fails[0].time} ${fails[0].what}${fails.length > 1 ? ` (+${fails.length - 1} more)` : ''}` : `PREFLIGHT-ALL: PASS ${hash} (${name}, ${secs} s)`;
log(verdict); log(`run time ${secs} s`);
if (argv.includes('--write') && !quick) {
  const caps = JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8')), e = caps[name];
  if (e) { const f = join(root, reviewPath(e.channel, name)); if (existsSync(f)) { const keep = readFileSync(f, 'utf8').split('\n').filter((l) => !/^PREFLIGHT-ALL:/.test(l)); while (keep.length && keep[keep.length - 1] === '') keep.pop(); writeFileSync(f, keep.join('\n') + '\n' + verdict + '\n'); log(`written to ${reviewPath(e.channel, name)}`); } }
}
if (!argv.includes('--keep')) for (const d of ['frames']) rmSync(join(work, d), { recursive: true, force: true });
process.exit(fails.length ? 1 : 0);
