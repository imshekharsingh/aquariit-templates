// FILM LENGTH (K20, 29 Dec 2026, morning audit). A film ends where its SOUND ends: the finish step joins picture and sound with ffmpeg -shortest, and the sound is as
// long as the scene's own end (window.CUES.dur = last word + about 1.9 s). When a config's "dur" was longer than that, the follow line was placed against the
// config's length, so its last part was cut off (113-typecut on 28 Dec lost about a second and had to be rendered again).
// Now scripts/showreel/seek.mjs places the follow line against the real end, and says when the two lengths differ.
export const filmEnd = (cfgDur, sceneDur) => { const c = +cfgDur || 30; return +sceneDur > 0 ? Math.min(c, +sceneDur) : c; };
export function lengthLine(cfgDur, sceneDur, slack = .15) {
  const c = +cfgDur || 30, s = +sceneDur; if (!(s > 0)) return '';
  if (c - s > slack) return `LENGTH: the config says ${c.toFixed(1)} s but the scene ends at ${s.toFixed(1)} s, so the film stops there; the follow line is placed against ${s.toFixed(1)} s. Set "dur" to ${s.toFixed(1)}.`;
  if (s - c > slack) return `LENGTH: the scene needs ${s.toFixed(1)} s but the config stops at ${c.toFixed(1)} s, so its ending is cut. Set "dur" to ${s.toFixed(1)}.`;
  return '';
}
