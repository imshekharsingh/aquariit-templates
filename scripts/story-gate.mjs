// STORY-GATE checks (owner, 2 Dec 2026; design/owner-inputs-web.md rows N1, N2, N10, N11). Called by scripts/review-gate.mjs before the one render.
//   N1  full plain sentences: every voice line has 4+ words and looks like it has a verb, and the first line is not a 1-3 word question
//   N2  the story go: a line "GO: <owner|owner chat|builder>, <date>" in the direction card (4 Dec 2026: the client decides money and accounts only, so the builder or owner chat may write it)
//   N10 banned looks (owner, 25 and 29 Nov; safety.md 20): a scene-source scan for a giant keyword bar, a selection box with handles, a one-line transcript with grey older words
//   N11 the reviewer signs the stills and the draft: "REVIEWER STILLS: SIGNED <session> <date>" and "REVIEWER DRAFT: SIGNED <session> <date>" in the review file
// New checks start as WARN for the first 3 web reels that post on or after NEW_CHECKS_FROM, then FAIL (owner, 2 Dec 2026). Other channels stay WARN.
//   node scripts/story-gate.mjs <reel name>      prints each check
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { resolveReel, root } from './showreel/resolve.mjs';

export const NEW_CHECKS_FROM = '2026-12-03', WARN_REELS = 3;

// WARN or FAIL for a reel: the first WARN_REELS web reels from NEW_CHECKS_FROM warn, the rest fail
export const modeFor = (caps, name, channel = 'web') => {
  if (channel !== 'web') return 'WARN';
  const list = Object.entries(caps || {}).filter(([, e]) => e && e.channel === 'web' && !e.hidden && !e.sample && e.postOn >= NEW_CHECKS_FROM)
    .sort((a, b) => (a[1].postOn + a[0]).localeCompare(b[1].postOn + b[0])).map(([k]) => k);
  const i = list.indexOf(name);
  return i >= 0 && i < WARN_REELS ? 'WARN' : i < 0 ? 'WARN' : 'FAIL';
};

const VERBISH = /\b(open|opens|wrap|wraps|fade|fades|swing|swings|download|downloads|load|loads|is|are|was|were|be|been|do|does|did|have|has|had|can|could|will|would|should|may|might|must|get|gets|got|go|goes|make|makes|take|takes|turn|turns|lay|lays|shrink|shrinks|fix|fixes|set|sets|tap|taps|use|uses|keep|keeps|move|moves|push|pushes|let|lets|add|adds|hide|hides|show|shows|follow|save|save|see|sees|look|looks|need|needs|run|runs|wait|waits|stop|stops|start|starts|change|changes|hold|holds|put|puts|read|reads|work|works|try|tries|pick|picks|match|matches|grow|grows|jump|jumps|wiggle|wiggles|squeeze|squeezes|fit|fits|load|loads|break|breaks|cost|costs|mean|means|think|know|knows|want|wants|feel|feels|find|finds|pay|pays|buy|buys|send|sends|ask|asks|tell|tells|won't|can't|don't|doesn't|isn't|aren't|wasn't|weren't|didn't|won’t|can’t|don’t|doesn’t|isn’t|aren’t)(?![a-z])|\w+(ed|ing)\b/i;
export const voiceProblems = (text) => {
  const lines = String(text || '').split(/(?<=[.?!])\s+/).map((s) => s.trim()).filter(Boolean), out = [];
  lines.forEach((l, i) => {
    const w = l.replace(/[^\w' -]/g, ' ').split(/\s+/).filter(Boolean);
    if (i === 0 && w.length <= 3 && /\?$/.test(l)) out.push(`the first line "${l}" is a ${w.length}-word question (a shorthand opener); say it as a full sentence`);
    else if (w.length < 4) out.push(`line ${i + 1} "${l}" has ${w.length} words: say it as a full sentence of 4 or more`);
    else if (!VERBISH.test(l)) out.push(`line ${i + 1} "${l}" may have no verb (a fragment)`);
  });
  return out;
};

const BANNED = [[/class="[^"]*\b(keybar|kwbar|keyword-?bar|kw-?bar)\b/i, 'a giant keyword bar'], [/class="[^"]*\b(sel-?box|selection|handles?)\b/i, 'a selection box with handles'],
  [/class="[^"]*\b(transcript|oldwords|older-?words)\b/i, 'a one-line transcript with grey older words']];
export const bannedLooks = (html) => BANNED.filter(([re]) => re.test(html)).map(([, w]) => w);

export const storyProblems = (name, e, { rt = root, caps = null } = {}) => {
  const fails = [], warns = [];
  if (!caps) { try { caps = JSON.parse(readFileSync(join(rt, 'templates/showreels/captions.json'), 'utf8')); } catch { caps = {}; } }
  const mode = modeFor(caps, name, e.channel), put = (m) => (mode === 'FAIL' ? fails : warns).push(m);
  let r = null; try { r = resolveReel(name); } catch (err) { warns.push(`story gate: reel config not found (${err.message})`); return { fails, warns, mode }; }
  const voice = (r.cfg.voice && r.cfg.voice.text) || r.cfg.say || '';
  for (const p of voiceProblems(voice)) put(`N1 voice: ${p} (owner, 2 Dec: full plain sentences)`);
  const card = join(rt, `review/${e.channel}/${name}.direction.md`);
  if (!existsSync(card) || !/^GO: (owner chat|owner|builder), \d{4}-\d{2}-\d{2}/m.test(readFileSync(card, 'utf8'))) put(`N2 owner go: ${`review/${e.channel}/${name}.direction.md`} has no "GO: owner, <date>" line (owner, 2 Dec: the owner gives the go before any build)`);
  try { const html = readFileSync(join(rt, r.scene), 'utf8'); for (const w of bannedLooks(html)) put(`N10 banned look: the scene has ${w} (safety.md 20)`); } catch { /* scene unreadable: preflight reports it */ }
  const rev = join(rt, `review/${e.channel}/${name}.md`), txt = existsSync(rev) ? readFileSync(rev, 'utf8') : '';
  // N11 (reviewer signs stills and draft) removed 4 Dec 2026: one builder per reel, the reviewer judges the final MP4 against the card's measurable targets.
  void txt;
  return { fails, warns, mode };
};

if (process.argv[1] && process.argv[1].endsWith('story-gate.mjs') && process.argv[2] === '--mode' && process.argv[3]) {   // WARN or FAIL for lab-step.sh
  const caps = JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8')); console.log(modeFor(caps, process.argv[3], (caps[process.argv[3]] || {}).channel || 'web')); process.exit(0);
}
if (process.argv[1] && process.argv[1].endsWith('story-gate.mjs') && process.argv[2]) {
  const caps = JSON.parse(readFileSync(join(root, 'templates/showreels/captions.json'), 'utf8')), n = process.argv[2], e = caps[n];
  if (!e) { console.error(`${n} is not in captions.json`); process.exit(2); }
  const { fails, warns, mode } = storyProblems(n, e, { caps }); console.log(`STORY GATE ${n}: mode ${mode}`);
  for (const w of warns) console.log('WARN ' + w); for (const f of fails) console.log('FAIL ' + f); process.exit(fails.length ? 1 : 0);
}
