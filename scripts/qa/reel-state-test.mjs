// Reel status and versions test (owner, 4 Dec 2026: "which version am I looking at" and "say the precise next action"): src/journey.js reelState,
// plainFails, verLabel, and scripts/showreel/versions.mjs (the manifest the Showreel workflow keeps in R2).
// Run: node scripts/qa/reel-state-test.mjs
import { reelState, plainFails, verLabel, criticStale } from '../../src/journey.js';
import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const at = (d, hm) => Date.parse(`${d}T${hm}:00+05:30`);
const D = '2026-12-05', base = (o = {}) => ({ slot: '14:00', day: D, today: D, due: at(D, '14:00'), now: at(D, '09:00'), hidden: false, posted: false, criticAt: '', ...o });
const st = (o = {}) => ({ render: { s: 'done', t: 'Rendered' }, checks: { s: 'done', t: 'Output QA PASS' }, critic: { s: 'wait' }, ready: { s: 'wait' }, ...o });
const v3 = (o = {}) => ({ v: 3, at: '2026-12-05T01:10:00.000Z', checks: 'passed', fails: [], ...o });

ok('label: "v3 · 5 Dec, 06:40 IST"', verLabel(3, '2026-12-05T01:10:00.000Z') === 'v3 · 5 Dec, 06:40 IST');
ok('plain fails: QA words, owner checks with the number, top 3 only', JSON.stringify(plainFails(['PACE: 3.9 words/s', 'OWNERCHECK N7 FAIL: median move 0.50 s (rule 0.3-0.4 s)', '- DEAD: 2.1 s still', 'LOUD: -16 LUFS']))
  === JSON.stringify(['Voice too fast or slow', 'Moves too slow: median move 0.50 s', 'Dead stretch']));

let s = reelState({ ...base(), st: st({ checks: { s: 'fail', t: 'Failed: voice too fast or slow' } }), ver: v3({ checks: 'failed', fails: ['Voice too fast or slow', 'Moves too slow: median move 0.50 s'] }) });
ok('checks failed: one status, reasons, next action names v4', s.k === 'fixing' && s.t === 'Checks failed — being fixed' && s.why.length === 2 && /v4/.test(s.next));
s = reelState({ ...base(), st: st({ render: { s: 'done' }, checks: { s: 'now', live: true } }), ver: v3({ checks: 'pending' }) });
ok('checks still running', s.k === 'checking' && /v3/.test(s.next));
s = reelState({ ...base(), st: st(), ver: v3() });
ok('checks passed, no verdict: Waiting for review', s.k === 'review' && s.t === 'Waiting for review' && /v3/.test(s.next));
s = reelState({ ...base(), st: st(), ver: v3(), critic: { ready: false, why: 'The tick flickers.', v: 2 } });
ok('a NOT READY on v2 does not count for v3: Waiting for review', s.k === 'review');
s = reelState({ ...base(), st: st(), ver: v3(), critic: { ready: false, why: 'The tick flickers.', v: null }, criticAt: '2026-12-04T20:00:00Z' });
ok('a NOT READY written before v3 was rendered does not count either', s.k === 'review');
s = reelState({ ...base(), st: st(), ver: v3(), critic: { ready: false, why: 'The tick flickers.', v: 3 } });
ok('NOT READY on v3: being fixed, with the reviewer reason', s.k === 'fixing' && /Reviewer: The tick flickers/.test(s.why[0]));
s = reelState({ ...base(), st: st({ ready: { s: 'done' } }), ver: v3(), critic: { ready: true, v: 3 } });
ok('READY on v3: Ready to post at 14:00 IST, tap Post now', s.k === 'ready' && s.t === 'Ready to post at 14:00 IST' && /Post now at 14:00/.test(s.next));
s = reelState({ ...base({ day: '2026-12-06', due: at('2026-12-06', '14:00') }), st: st({ ready: { s: 'done' } }), ver: v3(), critic: { ready: true, v: 3 } });
ok('ready for tomorrow names the day', s.t === 'Ready to post at 14:00 IST on 6 Dec');
s = reelState({ ...base({ hidden: true }), st: st(), ver: v3(), critic: { ready: true, v: 3 } });
ok('READY but still hidden: ready, the next action lifts the hold', s.k === 'ready' && /lifts the hold/.test(s.next));
s = reelState({ ...base({ now: at(D, '21:05') }), st: st(), ver: v3({ checks: 'failed', fails: ['Dead stretch'] }) });
ok('not clear by 21:00 IST: Held — not posting', s.k === 'held' && s.t === 'Held — not posting' && s.why[0] === 'Dead stretch');
s = reelState({ ...base({ now: at(D, '21:05') }), st: st({ ready: { s: 'done' } }), ver: v3(), posted: true });
ok('posted wins', s.k === 'posted' && s.t === 'Posted');
s = reelState({ ...base(), st: st({ render: { s: 'now' } }), ver: v3() });
ok('a new render running: no server status (the app shows Making the video)', s === null);
s = reelState({ ...base(), st: st({ render: { s: 'wait' }, checks: { s: 'wait' } }), ver: null });
ok('before the first video: no server status', s === null);
s = reelState({ ...base(), st: st({ checks: { s: 'done', t: 'Output QA PASS (waived by the reviewer)' } }), ver: v3({ checks: 'failed', fails: ['Numbers differ from the voice'] }) });
ok('a check the reviewer waived counts as passed', s.k === 'review');
s = reelState({ ...base(), st: st({ checks: { s: 'fail', t: 'Failed: dead stretch', why: 'DEAD: 2 s still' } }), ver: null });
ok('a reel made before versions still gets one status', s.k === 'fixing' && s.why[0] === 'Dead stretch');

// the manifest the workflow keeps
const dir = mkdtempSync(join(tmpdir(), 'ver-')), f = join(dir, 'm.json'), fails = join(dir, 'f.txt'), run = (...a) => execFileSync('node', [new URL('../showreel/versions.mjs', import.meta.url).pathname, ...a], { encoding: 'utf8' }).trim();
ok('first render is v1 (no manifest yet)', run('add', f, 'showreel-60-x', '111') === '1');
ok('next render of the same name is v2', run('add', f, 'showreel-60-x', '112') === '2');
writeFileSync(fails, 'PACE: 3.9 words/s\nOWNERCHECK N14 FAIL: median hit offset -68 ms (rule)\n');
run('done', f, '2', 'failed', fails, join(dir, 'missing.txt'));
const m = JSON.parse(readFileSync(f, 'utf8'));
ok('checks result kept on v2 only, in plain words', m.versions[0].checks === 'pending' && m.versions[1].checks === 'failed' && m.versions[1].fails[1] === 'Sound out of step with the picture: median hit offset -68 ms');
const V2 = { v: 2, at: '2026-12-07T06:00:00Z' };
ok('a READY naming v1 does not count for a new v2 (7 Dec: Post now on an unreviewed re-render)', criticStale({ ready: true, v: 1 }, V2, null) === true);
ok('a READY naming v2 counts for v2', criticStale({ ready: true, v: 2 }, V2, null) === false);
ok('a verdict naming no version, written before the v2 render, is stale', criticStale({ ready: true, v: null }, V2, '2026-12-06T10:00:00Z') === true);
ok('a verdict naming no version, written after it, counts', criticStale({ ready: true, v: null }, V2, '2026-12-07T07:00:00Z') === false);
ok('no manifest or no verdict: nothing is stale', criticStale({ ready: true, v: 1 }, null, null) === false && criticStale(null, V2, null) === false);
console.log(bad ? `REEL STATE TEST: ${bad} FAILED` : 'REEL STATE TEST: all passed'); process.exit(bad ? 1 : 0);
