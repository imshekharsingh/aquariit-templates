// Test of the full-size look gate (client, 17 Dec 2026, design/ground-rules.md 12; scripts/qa/fullsize.mjs): a draft or sample nobody looked at
// full size, frame by frame, is never sent. Makes tiny test videos with ffmpeg in a temp folder; no network.
import { spawnSync } from 'node:child_process';
import { mkdtempSync, writeFileSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
if (spawnSync('ffmpeg', ['-version']).status !== 0) { console.log('fullsize-test: SKIP (no ffmpeg)'); process.exit(0); }
const T = resolve('scripts/qa/fullsize.mjs'), dir = mkdtempSync(join(tmpdir(), 'fs-')), env = { ...process.env, FULLSIZE_ROOT: join(dir, 'frames') };
const run = (...a) => spawnSync('node', [T, ...a], { cwd: dir, env, encoding: 'utf8' });
const mk = (n, size, colour) => { const f = join(dir, n); spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', `color=c=${colour}:s=${size}:d=3.2:r=10`, '-pix_fmt', 'yuv420p', f]); return f; };
const big = mk('a.mp4', '1080x1920', 'navy'), other = mk('b.mp4', '1080x1920', 'teal'), half = mk('c.mp4', '540x960', 'navy');
let bad = 0; const ok = (c, m) => { if (!c) { bad++; console.log('FAIL ' + m); } };
const { gate } = await import(T);
const g = () => { const cwd = process.cwd(); process.chdir(dir); try { return gate('showreel-99-test', big); } finally { process.chdir(cwd); } };
ok(/no full-size look/.test(g()), 'nothing shot: the gate refuses');
ok(run('shoot', half, 'showreel-99-test', 'd1').status === 1, 'a 540 x 960 video is refused as not full size');
const s = run('shoot', big, 'showreel-99-test', 'd1', '--at', '1.5');
ok(s.status === 0, 'shoot works: ' + s.stderr);
const rp = 'review/web/showreel-99-test.fullsize-d1.json', rec = JSON.parse(readFileSync(join(dir, rp), 'utf8'));
ok(rec.frames.length === 5 && rec.frames.every((f) => f.w === 1080 && f.h === 1920), `frames at 0,1,1.5,2,3 s, all 1080 x 1920 (${rec.frames.map((f) => `${f.t}:${f.w}x${f.h}`).join(' ')})`);
ok(/notes? "feel"/.test(g()) && /no verdict/.test(g()), 'shot but not noted: refused');
ok(run('note', rp, '--feel', 'ok', '--clutter', 'fine', '--colour', 'good', '--side', 'none', '--verdict', 'send').status === 1, 'bland one-word notes are refused');
ok(run('note', rp, '--feel', 'calm navy, hero clear at 1 s', '--clutter', 'three side pieces at most, none fight', '--colour', 'navy + sand + one orange', '--side', 'price tags read as tags at 2 s', '--verdict', 'fix').status === 1, 'verdict fix is not sendable');
ok(/verdict is fix/.test(g()), 'gate names the fix verdict');
ok(run('note', rp, '--verdict', 'send').status === 1 && /no spend line/.test(g()), 'no spend line: refused');
ok(run('note', rp, '--spend', '~$22 of $15').status === 1 && /over the cap/.test(g()), 'over the cap: refused');
ok(run('note', rp, '--spend', '~$22 of $15, client ok 17 Dec').status === 0, 'over the cap with the client ok: ready');
ok(run('note', rp, '--spend', '~$6 of $15', '--verdict', 'send').status === 0, 'noted with words + spend + send: ready');
ok(g() === '', 'gate passes for the exact file: ' + g());
{ const cwd = process.cwd(); process.chdir(dir); const { gate: g2 } = await import(T); ok(/no full-size look/.test(g2('showreel-99-test', other)), 'another file (a re-render) needs its own look'); process.chdir(cwd); }
// the cloud path: the Draft workflow prints the frames, a session rebuilds them from the log (no artifact download)
{ const ci = { ...env, FULLSIZE_ROOT: join(dir, 'ci') }, l = spawnSync('node', [T, 'shoot', other, 'showreel-99-test', 'run42'], { cwd: dir, env: ci, encoding: 'utf8' });
  const lg = spawnSync('node', [T, 'log', 'review/web/showreel-99-test.fullsize-run42.json'], { cwd: dir, env: ci, encoding: 'utf8', maxBuffer: 1 << 28 });
  ok(l.status === 0 && lg.status === 0 && lg.stdout.split('\n').every((x) => x.length < 61000), 'CI shoots and prints the frames in short B64 lines');
  rmSync(join(dir, 'review/web/showreel-99-test.fullsize-run42.json')); rmSync(join(dir, 'ci'), { recursive: true });
  writeFileSync(join(dir, 'job.log'), lg.stdout.split('\n').map((x) => '2026-12-17T07:00:00.0000000Z ' + x).join('\n'));
  const fl = run('from-log', '42', '--file', 'job.log');
  const rec2 = JSON.parse(readFileSync(join(dir, 'review/web/showreel-99-test.fullsize-run42.json'), 'utf8'));
  ok(fl.status === 0 && rec2.frames.length === 4 && rec2.frames.every((f) => f.w === 1080 && f.h === 1920) && rec2.sheet, 'from-log rebuilds the 4 full-size frames, the sheet and the record: ' + fl.stderr);
  run('note', 'review/web/showreel-99-test.fullsize-run42.json', '--feel', 'teal hero reads first at every second', '--clutter', 'two side pieces, never competing', '--colour', 'teal + amber, ground tinted', '--side', 'small tiles a third of the hero', '--spend', '~$7 of $15', '--verdict', 'send');
  const cwd = process.cwd(); process.chdir(dir); const { gate: g3 } = await import(T); ok(g3('showreel-99-test', other) === '', 'a record rebuilt from the log passes the gate for that exact draft'); process.chdir(cwd); }
writeFileSync(join(dir, 'x.json'), JSON.stringify({ ...rec, frames: rec.frames.slice(0, 2) }));
ok(run('verify', 'x.json').status === 1, 'a record with missing seconds fails verify');
rmSync(dir, { recursive: true, force: true });
if (bad) { console.log(`fullsize-test: ${bad} FAILED`); process.exit(1); }
console.log('fullsize-test: PASS (refuses unseen, half-size, bland or fix-verdict looks; passes only the exact file looked at)');
