// Tests for scripts/look-samples.mjs (client, 19 Dec 2026: look boards are the reel's own key moment; colour from one option, variation from another)
// and the mixed pick "C+A" through scripts/look-board.mjs and the worker. Pure checks, no filming (filming is run by hand: node scripts/look-samples.mjs film).
import { mkdtempSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
const { checkBoard, houseLooks, parsePick, specOf, paletteOf, lookOf } = await import('../look-samples.mjs');
const { statusLine } = await import('../look-board.mjs');
const { lookReacts } = await import('../../src/worker.js');
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const hl = houseLooks(), dir = mkdtempSync(join(tmpdir(), 'lst-')), page = join(dir, 'p.html'); writeFileSync(page, '<!doctype html>');
const def = (ch) => hl[ch].find((x) => x.default).id, other = (ch) => hl[ch].find((x) => !x.default).id, cand = Object.keys(hl.candidates).find((k) => k !== '_doc' && (!hl.candidates[k].for || hl.candidates[k].for.includes('web')));
const board = (o = {}) => ({ reel: 'showreel-90-test', ch: 'web', page, at: 2, dur: 5, pick: 'B', moments: ['m'],
  options: [{ id: 'A', look: def('web'), var: 'big', line: 'Current' }, { id: 'B', look: other('web'), var: 'side', line: 'Second' }, { id: 'C', look: 'candidate:' + cand, var: 'big', line: 'New' }], ...o });
ok('a good board passes', checkBoard(board(), hl, dir).length === 0);
ok('option A must be the current default look', checkBoard(board({ options: [{ id: 'A', look: other('web'), line: 'x' }, { id: 'B', look: def('web'), line: 'y' }] }), hl, dir).some((w) => /option A is the current/.test(w)));
ok('at most one new candidate', checkBoard(board({ options: [...board().options, { id: 'D', look: 'candidate:' + cand, line: 'z' }] }), hl, dir).some((w) => /ONE new candidate/.test(w)));
ok('a look from another channel fails', checkBoard(board({ options: [board().options[0], { id: 'B', look: def('tech'), line: 'y' }] }), hl, dir).some((w) => /not a web house look/.test(w)));
ok('one colour only fails', checkBoard(board({ options: [board().options[0], { id: 'B', look: def('web'), var: 'side', line: 'y' }] }), hl, dir).some((w) => /2 different colour looks/.test(w)));
ok('more than 2 variations fails', checkBoard(board({ options: [{ ...board().options[0], var: 'a' }, { ...board().options[1], var: 'b' }, { ...board().options[2], var: 'c' }] }), hl, dir).some((w) => /at most 2 different variations/.test(w)));
ok('a missing page fails (the reel\'s own page)', checkBoard(board({ page: join(dir, 'none.html') }), hl, dir).some((w) => /page .* is missing/.test(w)));
ok('moment length 3-6 s', checkBoard(board({ dur: 12 }), hl, dir).some((w) => /dur: 3-6 s/.test(w)));
const b = board();
ok('pick C = option C as it is', JSON.stringify(parsePick(b, 'C')) === JSON.stringify({ tag: 'C', look: 'candidate:' + cand, var: 'big' }));
ok('pick C+B = colour of C, variation of B', JSON.stringify(parsePick(b, 'C+B')) === JSON.stringify({ tag: 'CB', look: 'candidate:' + cand, var: 'side' }));
ok('pick of a missing option is refused', parsePick(b, 'D+A') === null && parsePick(b, 'B+') === null);
const spec = specOf(b, hl);
ok('spec: A is the safe option, palette card from the look, variation carried', spec.options[0].safe && !spec.options[1].safe && spec.options[1].var === 'side' && spec.options[1].palette.length >= 4 && spec.options[0].video === 'sample-A.mp4');
ok('palette roles carry the hero colour', paletteOf(lookOf(hl, 'web', def('web')).set).some((c) => c.role === 'hero' && /^#[0-9a-f]{6}$/.test(c.hex)));
const rx = lookReacts([{ body: 'LOOK showreel-90-test #1: C+B \u2014 colour of C, layout of B', created: '2026-12-19T10:00:00Z' }]);
ok('worker reads a mixed pick from Feedback', rx['showreel-90-test'].boards[1].v === 'C+B');
ok('status line on a mixed pick says film the mix', /PICKED C\+B \(colour from C, variation from B\).*look-samples\.mjs film <board\.json> --mix C\+B/.test(statusLine('showreel-90-test', [{ n: 1, options: [{ id: 'A', video: 'x' }], react: { v: 'C+B', at: '1' }, clips: [] }])));
ok('status line on a plain pick is unchanged', /PICKED B -> make the draft/.test(statusLine('x', [{ n: 1, options: [{ id: 'A', video: 'x' }], react: { v: 'B', at: '1' }, clips: [] }])));
console.log(bad ? `look-samples-test: ${bad} FAILED` : 'look-samples-test: all passed'); process.exit(bad ? 1 : 0);
