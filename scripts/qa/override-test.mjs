// Owner override (3 Dec 2026): 'OWNER OVERRIDE: post render <n> (<date>)' in a review file makes a reel ready with a label; without it a not-ready reel stays not ready.
// Run: node scripts/qa/override-test.mjs
import { readFileSync } from 'node:fs';
import { overrideOf } from '../../src/journey.js';
let bad = 0; const ok = (n, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${n}`); };
const notReady = '20. CRITIC: NOT READY dark strip\nPREMIUM 7 / 6 / 7\n';
ok('the override line is read (render and date)', JSON.stringify(overrideOf(notReady + 'OWNER OVERRIDE: post render 3 (3 Dec 2026)\n')) === '{"render":3,"date":"3 Dec 2026"}');
ok('an ISO date works too', overrideOf('OWNER OVERRIDE: post render 2 (2026-12-03)') !== null);
ok('a not-ready review without the line has no override', overrideOf(notReady) === null);
ok('the words inside a sentence are not an override', overrideOf('The owner may write OWNER OVERRIDE: post render 1 (3 Dec 2026) later.') === null);
ok('a line with no render number is not an override', overrideOf('OWNER OVERRIDE: post it') === null);
// wiring: the journey makes the reel ready from it, the app labels it, the Worker lets a held reel post only with it
const j = readFileSync('src/journey.js', 'utf8'), w = readFileSync('src/worker.js', 'utf8'), app = readFileSync('templates/index.html', 'utf8');
ok('journey: ready = override with a finished video, else a finished video with a fresh CRITIC: READY (9 Dec 2026: the reviewer decides, not the run)', /const override = !!rv\.override && st\.render\.s === 'done', ok = override \|\| \(st\.render\.s === 'done' && st\.critic\.s === 'done'\)/.test(j));
ok('journey: the reel carries the override flag', /held, override,/.test(j));
ok('app: the card shows the "Owner override" label', /'Owner override'/.test(app) && /overrideOn\(s\.name\)/.test(app));
ok('Worker: a hidden reel posts only with the override', /if \(m\.hidden && !ovr\)/.test(w));
ok('nothing in the repo scripts writes the line', !/OWNER OVERRIDE:/.test(readFileSync('scripts/preflight-all.mjs', 'utf8')));
console.log(bad ? `OVERRIDE TEST: ${bad} failed` : 'OVERRIDE TEST: all passed'); process.exit(bad ? 1 : 0);
