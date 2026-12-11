// N14 draft gate and mixer ceiling constants (client, 12 Dec 2026). Run by npm run check.
import { mkdtempSync, mkdirSync, writeFileSync, rmSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { n14New, n14Status, N14_FROM } from '../n14.mjs';

let bad = 0;
const eq = (label, got, want) => { if (got !== want) { bad++; console.error(`FAIL ${label}: got ${got}, want ${want}`); } };
const rt = mkdtempSync(join(tmpdir(), 'n14-')); mkdirSync(join(rt, 'review/web'), { recursive: true });
const card = (n, go) => writeFileSync(join(rt, `review/web/${n}.direction.md`), `# card\n${go}\n`);
card('showreel-old', 'GO: owner chat, 2026-12-11 ("OK, build")'); card('showreel-new', 'GO: owner chat, 2026-12-12 ("OK")'); card('showreel-nogo', 'no go line');
eq('older GO is grandfathered', n14New(rt, 'web', 'showreel-old'), false);
eq('GO on the start date is new', n14New(rt, 'web', 'showreel-new'), true);
eq('no GO line is grandfathered', n14New(rt, 'web', 'showreel-nogo'), false);
eq('no card is grandfathered', n14New(rt, 'web', 'showreel-none'), false);
const L = 'hits +9.3 dB over the bed (rule at most 6.5)', O = 'hit offset +80 ms (rule -60 to +45)';
eq('new reel, level FAIL stays FAIL', n14Status('FAIL', L, true), 'FAIL');
eq('new reel, accents FAIL stays FAIL', n14Status('FAIL', '3 cues marked accent (at most 2)', true), 'FAIL');
eq('new reel, offset-only FAIL reports', n14Status('FAIL', O, true), 'WARN');
eq('old reel, level FAIL reports', n14Status('FAIL', L, false), 'WARN');
eq('PASS stays PASS', n14Status('PASS', 'ok', true), 'PASS');
eq('WARN stays WARN', n14Status('WARN', L, true), 'WARN');
const py = readFileSync(join(dirname(fileURLToPath(import.meta.url)), '../showreel/ceiling.py'), 'utf8').match(/^N14_FROM = '([\d-]+)'/m);
eq('ceiling.py and n14.mjs share the start date', py && py[1], N14_FROM);
rmSync(rt, { recursive: true, force: true });
if (bad) process.exit(1); console.log('n14 test: ok (start date, grandfathering, level FAIL, offset report, shared date)');
