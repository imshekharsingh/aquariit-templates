// Test of the motion floor (scripts/qa/motion-floor.mjs; client 19 Dec 2026)
import { motionFloor } from './motion-floor.mjs';
let fail = 0; const t = (name, ok) => { console.log((ok ? 'PASS ' : 'FAIL ') + name); if (!ok) fail++; };
const lab = (s, a, mv) => `- LAB still gap: longest stretch 1.5 s; still share ${s}\n- LAB ticks: 0.2 high-band ticks a second against ${a} picture actions a second\n- OWNERCHECK N7 PASS: median move ${mv} s`;
t('79-aspect numbers (0.06, 2.94/s, 0.53 s) pass', motionFloor(lab(0.06, 2.94, 0.53)).ok);
t('parking-signs numbers (0.15, 4.95/s, 0.75 s) fail on the slow median move', !motionFloor(lab(0.15, 4.95, 0.75)).ok && /median move/.test(motionFloor(lab(0.15, 4.95, 0.75)).bad.join()));
t('82-signpad numbers (0.27, 3.44/s, 0.37 s) fail on still share', !motionFloor(lab(0.27, 3.44, 0.37)).ok);
t('the LAST reading wins (a later draft replaces an earlier one)', motionFloor(lab(0.3, 2.0, 0.9) + '\n' + lab(0.08, 3.1, 0.45)).ok);
t('no LAB lines = floor not met', !motionFloor('no lab here').ok);
if (fail) { console.error(`motion floor test: ${fail} failed`); process.exit(1); } console.log('motion floor test: all pass');
