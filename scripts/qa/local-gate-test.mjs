// Tests for scripts/local-gate.mjs (LOCAL DRAFT gate, 18 Dec 2026) and the voice-pack log round trip (scripts/voice-pack.mjs).
import assert from 'node:assert/strict';
import { mkdtempSync, writeFileSync, readFileSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { spawnSync } from 'node:child_process';
import { localProblems, LOCAL_FROM } from '../local-gate.mjs';
import { unpack } from '../voice-pack.mjs';

const H = 'abcd1234', ok = `LOCAL DRAFT: PASS ${H} voice 0123456789ab (x)`;
assert.deepEqual(localProblems('r', { postOn: '2026-12-19' }, '', H), [], 'posts before LOCAL_FROM: not gated (tonight\'s builds)');
assert.equal(LOCAL_FROM, '2026-12-20');
assert.match(localProblems('r', { postOn: '2026-12-20' }, '', H)[0], /no "LOCAL DRAFT: PASS/);
assert.deepEqual(localProblems('r', { postOn: '2026-12-21' }, `x\n${ok}\n`, H), []);
assert.match(localProblems('r', { postOn: '2026-12-21' }, ok.replace(H, 'ffff0000'), H)[0], /now abcd1234/, 'stale fingerprint');
assert.match(localProblems('r', { postOn: '2026-12-21' }, `LOCAL DRAFT: FAIL ${H} PACE 3.1s fast`, H)[0], /says FAIL/);
assert.match(localProblems('r', { postOn: '2026-12-21' }, `LOCAL DRAFT: WAIVED ${H}`, H)[0], /who, why/);
assert.deepEqual(localProblems('r', { postOn: '2026-12-21' }, `LOCAL DRAFT: WAIVED ${H} (owner chat, chromium crashed here)`, H), []);
assert.deepEqual(localProblems('r', null, '', H, { today: '2026-12-18' }), [], 'no post date yet, before 19 Dec');
assert.match(localProblems('r', null, '', H, { today: '2026-12-19' })[0], /no "LOCAL DRAFT/);

// voice pack: log -> unpack round trip (a 0.2 s tone through FLAC must come back sample-exact)
const d = mkdtempSync(join(tmpdir(), 'vpack-')), wav = join(d, 'narration.wav');
const g = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'sine=f=440:d=0.2:r=48000', '-ac', '2', '-c:a', 'pcm_s16le', wav]);
if (g.status === 0) {
  spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', wav, '-c:a', 'flac', join(d, 'narration.flac')]);
  writeFileSync(join(d, 'words.json'), JSON.stringify({ hash: '0123456789ab', words: [{ w: 'Hi', s: 0, e: .2 }] })); writeFileSync(join(d, 'heard.json'), '[["hi",0,0.2,0.9,"Hi"]]');
  const log = spawnSync('node', ['scripts/voice-pack.mjs', 'log', d, 'showreel-zz-test', '0123456789ab'], { encoding: 'utf8' }).stdout.split('\n').map((l) => '2026-12-18T00:00:00.0000000Z ' + l).join('\n');
  const got = unpack(log); assert.equal(got.length, 1, 'one pack');
  const pcm = (f) => spawnSync('ffmpeg', ['-loglevel', 'error', '-i', f, '-f', 's16le', '-'], { maxBuffer: 1 << 26 }).stdout;
  assert.ok(pcm(wav).equals(pcm(join(got[0], 'narration.wav'))), 'narration bit-exact');
  assert.equal(readFileSync(join(got[0], 'heard.json'), 'utf8'), '[["hi",0,0.2,0.9,"Hi"]]');
  rmSync(got[0].replace(/\/[0-9a-f]{12}$/, ''), { recursive: true, force: true });
} else console.log('local-gate-test: no ffmpeg, voice-pack round trip skipped');
rmSync(d, { recursive: true, force: true });
console.log('local-gate-test: ok');
