// Lean mode (client, 23 Dec 2026; scripts/lean.mjs): taste checks stop blocking new reels, broken checks and posting safeguards stay.
import assert from 'node:assert/strict';
import { isLean, LEAN_FROM, BROKEN_OQA, brokenPreflight } from './lean.mjs';
import { barProblems } from './qa/bar-gate.mjs';
import { entryProblems, watchedPass } from './auto-post-gate.mjs';

let n = 0; const ok = (c, m) => { assert.ok(c, m); n++; };
ok(LEAN_FROM === '2026-12-24', 'lean mode starts with the reels posting Thu 24 Dec');
ok(isLean({ postOn: '2026-12-24' }) && !isLean({ postOn: '2026-12-23' }) && !isLean({}), 'only reels posting from LEAN_FROM are lean');
ok(['FLICKER', 'LOUD', 'ENDING', 'NUMBERS', 'EDGES'].every((c) => BROKEN_OQA.includes(c)), 'flicker, loudness, a cut ending, wrong numbers and cut edges still block');
ok(BROKEN_OQA.includes('PACE'), 'a voice line too fast to follow still blocks');
ok(!['HARMONY', 'LOOK', 'FILL', 'ELEMENTS', 'DEMO', 'VARIETY', 'CALM'].some((c) => BROKEN_OQA.includes(c)), 'colour, look, fill, elements, demo, variety and calm only report');
ok(brokenPreflight('TEXT-CLEAR') && brokenPreflight('RENDER-SIZE-1080') && brokenPreflight('OQA-FLICKER') && !brokenPreflight('OQA-HARMONY'), 'preflight keeps text, size and broken Output QA fails');
ok(barProblems('showreel-99-x', { channel: 'web', postOn: '2026-12-26' }, '').length === 0, 'a lean web reel needs no BAR line');
ok(barProblems('showreel-99-x', { channel: 'web', postOn: '2026-12-23' }, '').length > 0, 'a reel posting before lean mode still needs its BAR line');
ok(watchedPass('WATCHED: OK (craft thread, 24 Dec): final file at phone size, nothing broken').ok, 'a WATCHED: OK line with a name passes');
ok(!watchedPass('WATCHED: OK: fine').ok && !watchedPass('').ok && !watchedPass('WATCHED: BROKEN (x, 24 Dec): flicker').ok, 'no line, no name or BROKEN does not pass');
ok(watchedPass('LEARNING PASS: YES (reviewer: craft thread, not the builder; 23 Dec)').ok, 'an older learning pass still counts');
const cfg = { channels: { c3: true }, never: ['web'] }, arm = { reel: 'showreel-c3-x', ch: 'c3', postOn: '2026-12-25', postAt: '20:00', dry: '1 25-12 OK' };
const cap = { channel: 'c3', postOn: '2026-12-25', postAt: '20:00', caption: 'x' };
ok(entryProblems(cfg, arm, cap, 'WATCHED: OK (builder, 24 Dec): phone size, nothing broken').length === 0, 'a lean Turns Out reel auto-posts on a watched line');
ok(entryProblems(cfg, arm, cap, '').length === 1, 'a lean reel with no watched line is not posted');
ok(entryProblems(cfg, { ...arm, reel: 'showreel-99-x', ch: 'web' }, { ...cap, channel: 'web' }, 'WATCHED: OK (b, 24 Dec): ok').length > 0, 'web still never posts itself');
ok(entryProblems(cfg, arm, { ...cap, hidden: true }, 'WATCHED: OK (b, 24 Dec): ok').length > 0, 'a held (hidden) reel is not posted');
console.log(`lean-test: ${n} passed`);
