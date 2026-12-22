// Test of the hero-acts verdict (scripts/qa/hero-acts.mjs heroActs; 22 Dec 2026, fixed-faults F29)
import { heroActs, STEP } from './hero-acts.mjs';
let fail = 0; const t = (name, ok) => { console.log((ok ? 'PASS ' : 'FAIL ') + name); if (!ok) fail++; };
const mk = (dur, still) => Array.from({ length: Math.round(dur / STEP) }, (_, k) => still.some(([a, b]) => k * STEP >= a && k * STEP < b) ? 0 : 1);
t('a hero that acts through the story passes', heroActs(mk(20, [[3, 5], [9, 11]]), 20, 17).ok);
t('a 4.3 s still stretch before the send line = HERO STANDS (86-jumptop 15.0-19.3 s)', /^HERO STANDS 15\.0-19\.3/.test(heroActs(mk(23, [[15, 19.3]]), 23, 19.3).bad.find((l) => /STANDS/.test(l)) || ''));
t('acting under 75 % fails even with short gaps', /^HERO ACTS \d+ %/.test(heroActs(mk(20, [[1, 3], [4, 6], [7, 9], [10, 12], [13, 15]]), 20, 17).bad[0] || ''));
t('the keep frame after the last line is free', heroActs(mk(22, [[17, 22]]), 22, 17).ok);
t('the voice words land in the message', /voice: "ease off"/.test(heroActs(mk(20, [[4, 8]]), 20, 17, [{ t: 4.5, w: 'ease' }, { t: 4.8, w: 'off' }]).bad.join(' ')));
if (fail) { console.error(`hero acts test: ${fail} failed`); process.exit(1); } console.log('hero acts test: all pass');
