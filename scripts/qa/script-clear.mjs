#!/usr/bin/env node
// SCRIPT CLEAR (21 Dec 2026, client on the hydroplaning reel: "the transcripts have to be clear, they need to be saying what they want to say").
// Reads a reel's voice script as a listener hearing it once, and fails the faults found in that reel's first script (design/fixed-faults.md F24-F28):
//   TOPIC   the reel's topic word (config "topic"; without it, the first keyword's longest word as a warning) is spoken in the first two sentences
//   REPEAT  (last line vs any line: half its content words shared; other pairs: two thirds and 3+ words)
//   LABEL   no sentence opens with a bare label and a colon ("Hydroplaning: ease off..."): heard aloud the colon vanishes and the label glues to an order
//   REPEAT  no two sentences say the same thing (content-word overlap >= 50 %): a repeated last line sounds like a stutter, not an ending
//   SCREEN  every content word (5+ letters) of the on-screen hook is also spoken (screen "puddle", voice "standing water" = two names for one thing)
//   SOUND   words a listener hears as another word (braking/breaking, brakes/breaks ...) are flagged; FAIL when the wrong reading also makes sense there
// Not machine-checkable, so the critic reads them (design/critic.md "Script clear"): one tense throughout; the fix says its result; no vague "here/this".
//   node scripts/qa/script-clear.mjs <reel name | config>        prints SCRIPT CLEAR: PASS|FAIL and one line per problem
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { resolveReel, root } from '../showreel/resolve.mjs';

const STOP = new Set('a an the and or but so to of on in at by for with from into onto your you you\'re it it\'s its is are was were be been this that that\'s these those there here now then not don\'t do does did can could will would just only out up off over than as if when what why how who'.split(' '));
const words = (s) => (s.toLowerCase().match(/[a-z']+/g) || []);
const content = (s) => words(s).filter((w) => w.length > 2 && !STOP.has(w));
const stem = (w) => w.replace(/'s$/, '').replace(/(ing|ed|es|s)$/, '').replace(/([bcdfgklmnprtz])\1$/, '$1').slice(0, 6);
// sound-alikes: [spoken word, the word a listener may hear, words nearby that make the wrong reading plausible]
const SOUND = [
  ['braking', 'breaking', /\b(now|news|point|free|down|up|out|in)\b/],
  ['brakes', 'breaks', /\b(take|takes|coffee|lunch|short|the)\b/],
  ['brake', 'break', /\b(take|a|the|your)\b/],
  ['weight', 'wait', /\b(for|just|a)\b/],
  ['right', 'write', /\b(down|it|this)\b/],
  ['their', 'there', /./], ['they\'re', 'there', /./],
];

export function scriptClear(text, { topic = '', hook = '', topicSet = true } = {}) {
  const sents = (text.match(/[^.!?]+[.!?]?/g) || []).map((s) => s.trim()).filter(Boolean), probs = [], warns = [];
  if (topic) {
    const t = stem(topic.toLowerCase()), first = sents.slice(0, 2).join(' ');
    if (!words(first).some((w) => stem(w) === t)) {
      const where = sents.findIndex((s) => words(s).some((w) => stem(w) === t));
      (topicSet ? probs : warns).push(`TOPIC: "${topic}" is ${where < 0 ? 'never spoken' : `first spoken in sentence ${where + 1} of ${sents.length}`}; name it in the first two sentences`);
    }
  }
  sents.forEach((s, i) => {
    const m = s.match(/^([^:,]+):\s/);
    if (m && m[1].trim().split(/\s+/).length <= 2 && !/'/.test(m[1]) && !/^(one|two|three|four|five|first|second|third|step \w+|\d+)$/i.test(m[1].trim())) probs.push(`LABEL: sentence ${i + 1} opens with "${m[1].trim()}:": heard aloud it is a word glued to an order; make it a sentence ("That's ${m[1].trim().toLowerCase()}: ...")`);
  });
  for (let i = 0; i < sents.length; i++) for (let j = i + 1; j < sents.length; j++) {
    const a = new Set(content(sents[i]).map(stem)), b = new Set(content(sents[j]).map(stem)), both = [...a].filter((x) => b.has(x)).length;
    const small = Math.min(a.size, b.size);
    const last = j === sents.length - 1, hit = last ? (both / small >= .5 && both >= 2) : (both / small >= .67 && both >= 3);
    if (small >= 2 && hit) probs.push(`REPEAT: sentences ${i + 1} and ${j + 1} say the same thing (${[...a].filter((x) => b.has(x)).join(', ')}): the last line should add a rule, a result or a reason, not repeat`);
  }
  if (hook) {
    const spoken = new Set(words(text).map(stem)), miss = content(hook).filter((w) => w.length >= 5 && !spoken.has(stem(w)));
    if (miss.length) probs.push(`SCREEN: the hook on screen says "${miss.join('", "')}" but the voice never does: use the screen's words (one name for one thing)`);
  }
  sents.forEach((s, i) => { const ws = words(s); SOUND.forEach(([w, heard, ctx]) => {
    if (!ws.includes(w)) return;
    if (ctx.test(s.toLowerCase().replace(new RegExp(`\\b${w}\\b`), ''))) (w === 'braking' || w === 'brakes' ? probs : warns).push(`SOUND: sentence ${i + 1} "${w}" can be heard as "${heard}" here; rephrase (e.g. "hitting the brakes")`);
  }); });
  // "brakes" after "hitting the" / "use the" is unambiguous: drop that flag
  return { sents, probs: probs.filter((p) => !/^SOUND: .*"brakes"/.test(p) || !/\b(hit|hitting|use|using|press|pressing|tap|tapping) the brakes\b/i.test(text)), warns };
}

function hookOf(scenePath) {
  if (!scenePath || !existsSync(scenePath)) return '';
  const html = readFileSync(scenePath, 'utf8'), m = html.match(/<[^>]*\bdata-hook\b[^>]*>([\s\S]*?)<\/div>/);
  if (!m) return '';
  const hk = m[1].match(/<span id="hk">([\s\S]*?)<\/span>\s*<span/);
  return (hk ? hk[1] : m[1]).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const arg = process.argv[2];
  if (!arg) { console.log('usage: node scripts/qa/script-clear.mjs <reel name | config>'); process.exit(2); }
  const r = resolveReel(arg), cfg = r.cfg || JSON.parse(readFileSync(join(root, r.cfgPath), 'utf8'));
  const text = (cfg.voice && cfg.voice.text) || '', kw = (cfg.keywords || [])[0] || '';
  const topic = cfg.topic || (kw ? kw.split(/\s+/).sort((a, b) => b.length - a.length)[0] : '');
  const scene = join(root, r.scene || cfg.seek || r.cfgPath.replace(/\.json$/, '.html'));
  const { probs, warns } = scriptClear(text, { topic, topicSet: !!cfg.topic, hook: cfg.hook || hookOf(scene) });
  probs.forEach((p) => console.log('  SC: ' + p)); warns.forEach((p) => console.log('  SC warn: ' + p));
  console.log(`SCRIPT CLEAR: ${probs.length ? 'FAIL' : 'PASS'} (${r.name}; ${probs.length} problem(s), ${warns.length} warning(s))`);
  process.exit(probs.length ? 1 : 0);
}
