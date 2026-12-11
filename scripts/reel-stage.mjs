// Set the workflow step of a reel for the app's channel blocks (owner chat job, 11 Dec 2026), when it cannot be derived from what exists yet.
//   node scripts/reel-stage.mjs <reel name> <idea|script|look|build|draft|render|review|posted>     (clear it: ... none)
// Writes "stage" in templates/showreels/captions.json (the reel's entry must exist). The app lights that step; once real evidence exists
// (a draft, a render, a verdict, posted) the app uses the evidence and this field only ever moves a reel forward.
import { readFileSync, writeFileSync } from 'node:fs';
const STEPS = ['idea', 'script', 'look', 'build', 'draft', 'render', 'review', 'posted'];
const [name, step] = process.argv.slice(2), f = new URL('../templates/showreels/captions.json', import.meta.url);
if (!name || !(STEPS.includes(step) || step === 'none')) { console.error('usage: node scripts/reel-stage.mjs <reel> <' + STEPS.join('|') + '|none>'); process.exit(2); }
const txt = readFileSync(f, 'utf8'), caps = JSON.parse(txt);
if (!caps[name]) { console.error(`"${name}" is not in captions.json: add its entry (channel, postOn) first`); process.exit(1); }
// a text edit, so the rest of the file keeps its exact format: one "stage" line right after the entry's opening brace
const head = `\n "${name}": {\n`, i = txt.indexOf(head), e = Math.min(...['\n },', '\n }\n}'].map((x) => txt.indexOf(x, i)).filter((x) => x >= 0));
let body = txt.slice(i + head.length, e).replace(/^  "stage": "[a-z]+",?\n?/m, '');
if (step !== 'none') body = `  "stage": "${step}",\n` + body;
const out = txt.slice(0, i + head.length) + body + txt.slice(e);
JSON.parse(out); writeFileSync(f, out);
console.log(`${name}: stage ${step === 'none' ? 'cleared' : step}`);
