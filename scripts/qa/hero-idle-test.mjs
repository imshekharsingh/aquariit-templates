// Test of the hero-idle probe's verdict (scripts/qa/hero-idle.mjs heroIdle; 22 Dec 2026, fixed-faults F14)
import { heroIdle } from './hero-idle.mjs';
let fail = 0; const t = (name, ok) => { console.log((ok ? 'PASS ' : 'FAIL ') + name); if (!ok) fail++; };
const mk = (dur, still, roomMoves = true) => Array.from({ length: Math.round(dur * 10) }, (_, k) => { const s = +(k / 10).toFixed(2);
  return { t: s, hero: still.some(([a, b]) => s >= a && s < b) ? 0 : 1, room: roomMoves ? 1 : 0 }; });
t('a hero that keeps acting passes', heroIdle(mk(20, [[3, 4.5], [8, 10]]), 20, 17).ok);
t('3.5 s of a still hero while the room drifts = HERO IDLE (safari-dark ~10 s)', /^HERO IDLE 9\.0-12\.5/.test(heroIdle(mk(20, [[9, 12.5]]), 20, 17).bad[0] || ''));
t('3.5 s still with a still room passes (under the 4 s STILL line)', heroIdle(mk(20, [[9, 12.5]], false), 20, 17).ok);
t('4.5 s with nothing moving = HERO STILL', /^HERO STILL/.test(heroIdle(mk(20, [[9, 13.5]], false), 20, 17).bad[0] || ''));
t('the hold under the send line and keep frame is free', heroIdle(mk(22, [[17, 22]]), 22, 17).ok);
t('without voice times the last 2 s are free', heroIdle(mk(20, [[16.5, 20]]), 20, 0).ok && !heroIdle(mk(20, [[14, 20]]), 20, 0).ok);
if (fail) { console.error(`hero idle test: ${fail} failed`); process.exit(1); } console.log('hero idle test: all pass');
