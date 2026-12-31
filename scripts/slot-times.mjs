// The studio sets when a film goes up; his OK stays (client 31 Dec 2026; rules: src/slot-times.js, notes: design/auto-post.md "The studio sets the time"). Takes effect with the next release.
//   node scripts/slot-times.mjs move <reel | trial:<day>[-r]> <day> <HH:MM> "<who decided it and why>"   one film; a stand-in moves along
//   node scripts/slot-times.mjs days       writes the date's time (design/slot-times.json "days") into captions.json for every main film planned on such a day
//   node scripts/slot-times.mjs check      part of npm run check: every main film planned on such a day has that day's time, unless it was moved by hand
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { moveProblem, dayTime } from '../src/slot-times.js';
import { chOfReel } from '../src/upload-core.js';
const F = 'design/slot-times.json', C = 'templates/showreels/captions.json', P = 'design/trial-plan.json', json = (f) => JSON.parse(readFileSync(f, 'utf8'));
// main films whose planned time isn't their day's: [{ reel, day, has, want }]
export function wrong(caps, cfg, trials = new Set()) {
  const own = new Set((cfg.films || []).map((f) => f.reel + ' ' + f.day)), out = [];
  for (const [n, m] of Object.entries(caps)) { if (!m || !m.postOn || m.sample || trials.has(n) || own.has(n + ' ' + m.postOn)) continue; const want = dayTime(chOfReel(n, m), m.postOn, cfg);
    if (want && (m.postAt !== want || (m.queueFrom && m.queueFrom !== `${m.postOn} ${want}`))) out.push({ reel: n, day: m.postOn, has: m.postAt, want }); }
  return out;
}
export const trialReels = (plan) => new Set([...(plan.queue || []), ...(plan.reposts || [])].filter((q) => q && q.kind === 'experiment').map((q) => q.reel));
const put = (n, m, day, time) => { m.postOn = day; m.postAt = time; if (chOfReel(n, m) === 'toggle') { m.queueFrom = `${day} ${time}`; if (m.onlyOn) m.onlyOn = day; } };
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [cmd, reel, day, time, by] = process.argv.slice(2), cfg = json(F), caps = json(C), plan = json(P), stop = (m) => { console.error('✗ ' + m); process.exit(1); }, saveCaps = () => writeFileSync(C, JSON.stringify(caps, null, 1) + '\n');
  if (cmd === 'check') { const w = wrong(caps, cfg, trialReels(plan)), b = (cfg.films || []).map((f) => [f.reel, moveProblem(f)]).filter((x) => x[1]);
    if (b.length) stop('design/slot-times.json: ' + JSON.stringify(b)); if (w.length) stop(`UPLOAD TIMES: ${w.map((x) => `${x.reel} on ${x.day} is planned for ${x.has}, that day's time is ${x.want}`).join('; ')}. Fix: node scripts/slot-times.mjs days`); console.log('UPLOAD TIMES: PASS'); }
  else if (cmd === 'days') { const w = wrong(caps, cfg, trialReels(plan)); for (const x of w) { put(x.reel, caps[x.reel], x.day, x.want); console.log(`${x.reel}: ${x.day} ${x.has} -> ${x.want}`); } saveCaps(); console.log(w.length + ' changed'); }
  else if (cmd === 'move') { if (!by || by.length < 10) stop('say who decided it and why'); const trial = /^trial:/.test(reel || ''), entry = trial ? (/-r$/.test(reel) ? plan.reposts : plan.queue).find((q) => q && q.day === reel.slice(6, 16)) : caps[reel]; if (!entry) stop('no entry in captions.json or the trial plan');
    const at = new Date(Date.now() + 60 * 60e3).toISOString(), other = trial ? [] : [Object.keys(caps).find((n) => caps[n] && caps[n].standsInFor === reel), entry.standsInFor].filter(Boolean);   // dated an hour ahead, about when it is live: until then he sees and approves the old time
    if (Date.parse(`${day}T${time}:00+05:30`) < Date.now() + 90 * 60e3) stop('less than 90 minutes away: the release takes time');
    for (const n of [reel, ...other]) { const f = { reel: n, day, time, at, by }, why = moveProblem(f); if (why) stop(why); if (trial) entry.at = time; else put(n, caps[n], day, time); cfg.films = [...cfg.films.filter((x) => x.reel !== n), f]; console.log(`${n}: ${day} ${time} IST`); }
    if (trial) writeFileSync(P, JSON.stringify(plan, null, 2) + '\n'); else saveCaps(); writeFileSync(F, JSON.stringify(cfg, null, 2) + '\n'); }
  else { console.log('move, days or check'); process.exit(1); }
}
