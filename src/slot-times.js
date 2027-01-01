// THE STUDIO SETS THE TIME (client 31 Dec 2026: "You decide the time", "I still approve, but everything from upload time to the quality ... you decide"). His OK is for the film; design/slot-times.json
// says when it goes up. It moves an OK that is there, never makes one: rows without his OK come out as they went in. Read in one place (reviewRows in src/upload-core.js), so both
// timers, the last question before publishing, the release gate and the app all go by the same time.
//   "days"   the times of a channel by date, for its main films: whatever film goes up that day takes that day's time ("since": when this was live)
//   "films"  one film or trial moved by the studio: { reel, day, time, at, by }. Wins over "days"
// An OK given after `since` / `at` carries the time the app showed him then, so it is left alone: a time he sets himself afterwards wins. re.toggle goes by its queue
// (captions.json onlyOn + queueFrom), so there the date's time is only checked. Written by scripts/slot-times.mjs. Test: scripts/qa/slot-times-test.mjs
import CFG from '../design/slot-times.json' with { type: 'json' };
const DAY = /^\d{4}-\d\d-\d\d$/, TIME = /^([01]\d|2[0-3]):[0-5]\d$/, KEY = /^(showreel-[a-z0-9-]{1,60}|trial:(\d{4}-\d\d-\d\d)(?:-r)?)$/, QUEUE = 'toggle';
// the channel of a main film by its name; null = a trial
const chOf = (k) => (/^trial:/.test(k) ? null : (/^showreel-(toggle|aquarii|tech|c3|story)-/.exec(k) || [])[1] || (/^showreel-t\d/.test(k) ? 'tech' : 'web'));
export const dayTime = (ch, day, cfg = CFG) => { const t = (((cfg.days || {}).channels || {})[ch] || {})[day]; return DAY.test(day || '') && TIME.test(t || '') ? t : null; };
export function moveProblem(f) {
  const k = KEY.exec((f && f.reel) || ''); if (!k) return 'not a film, picture post or trial of ours';
  if (!DAY.test(f.day || '') || !TIME.test(f.time || '')) return 'no day and time';
  if (k[2] && k[2] !== f.day) return 'a trial keeps its day';
  if (!Number.isFinite(Date.parse(f.at || ''))) return 'no time of writing';
  return '';
}
export function setTimes(rows, cfg = CFG) {
  const films = Object.fromEntries((cfg.films || []).filter((f) => !moveProblem(f)).map((f) => [f.reel, f])), since = Date.parse((cfg.days || {}).since || ''), out = { ...rows };
  for (const [k, r] of Object.entries(rows)) { if (!r || r.state !== 'approved' || r.pass || !r.day || !r.time) continue;
    const at = Date.parse(r.at), f = films[k], ch = chOf(k); let { day, time } = r;
    if (f && Date.parse(f.at) > at) ({ day, time } = f); else if (ch && ch !== QUEUE && since > at) time = dayTime(ch, day, cfg) || time;
    if (day !== r.day || time !== r.time) out[k] = { ...r, day, time, was: `${r.day} ${r.time}` }; }
  return out;
}
// the evening reserve (reservePlan in src/upload-core.js): { at: "21:30", channels: { tech: [reels, first first] } }; no "at" = off
export const RESERVE_MS = 90 * 60e3;
export const reserveMs = (day, cfg = CFG) => { const t = (cfg.reserve || {}).at; return TIME.test(t || '') ? Date.parse(`${day}T${t}:00+05:30`) : NaN; };
export const reserveOf = (cfg = CFG) => (cfg.reserve || {}).channels || {};
