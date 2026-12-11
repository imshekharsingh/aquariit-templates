// The SCRIPT gate (studio daily, 11 Dec 2026): no draft runs until the script is timed on the REAL voice.
// On 11 Dec PACE failed on 10+ drafts (web 66-focus, c3 popcorn, tech phone-tilt) because the scripts were not timed on the real voice first,
// and a draft reads 15-30 % faster than the Voice check sample (questions fastest: 0.71; ratios in review/tech/showreel-tech-phone-tilt.md).
// A reel with narration posting on or after SCRIPT_FROM needs, in review/<channel>/<name>.md, the Scriptwriter's hand-off line
//   SCRIPT: TIMED <date> <words> words, <span> s, <overall> w/s ...
// (design/studio/README.md, .claude/skills/studio-scriptwriter v3). scripts/draft.mjs stops BEFORE the build without it (no draft spent);
// reels posting earlier get a WARN row only, so the reels already in flight on 11 Dec are not blocked.
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

export const SCRIPT_FROM = '2026-12-14';
export const TIMED_RE = /^SCRIPT: TIMED (?!.*\b(?:simulated|estimated?)\b).*\b\d+ words\b.*w\/s/m;   // any date format; a simulated or estimated timing does not count

/** [] when the script is timed (or the gate does not apply); else one problem string. entry = captions.json row ({channel, postOn}). */
export function scriptProblems(name, entry, { root = '.', hasVoice = true } = {}) {
  if (!hasVoice) return [];
  const ch = (entry && entry.channel) || 'web', rf = join(root, 'review', ch, `${name}.md`);
  const txt = existsSync(rf) ? readFileSync(rf, 'utf8') : '';
  if (TIMED_RE.test(txt)) return [];
  return [`no "SCRIPT: TIMED <date> <words> words, <span> s, <overall> w/s" line in review/${ch}/${name}.md: time every line on the real voice first `
    + '(Voice check sample, then x 1.25 for a statement and x 1.4 for a question or a comma pause; studio-scriptwriter step 2-4)'];
}

/** 'FAIL' (stop before the build) for reels posting on or after SCRIPT_FROM or with no post date yet, else 'WARN'. */
export function scriptMode(entry) { const d = entry && entry.postOn; return !d || d >= SCRIPT_FROM ? 'FAIL' : 'WARN'; }
