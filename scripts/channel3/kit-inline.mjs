// Turns Out toolkits: copies a kit into a scene between its markers, so the scene stays one self-contained file (like three.js,
// scripts/channel3/three-inline.mjs). The 3D kit (kit3d.js) sits in its own script tag, <script>/*kit:begin*/ ... /*kit:end*/</script>;
// the 2.5D kit (kit25d.js) sits inside the scene's main script after the shared core, /*kit25:begin*/ ... /*kit25:end*/, since it uses
// the core's helpers. Run it after any change to a kit, for every scene that uses it; npm run check (scripts/check.mjs) fails while a
// scene's copy differs from its kit.
// The web motion kit (scripts/explainer/kitmotion.js, 7 Nov 2026) sits the same way in @webin20sec scenes, /*kitmotion:begin*/ ... /*kitmotion:end*/.
// The premium kit (scripts/kit/premium.js, 9 Dec 2026; all three channels) sits inside a scene's script, /*premium:begin*/ ... /*premium:end*/.
// The finish kit (scripts/kit/finish.js, 11 Dec 2026; new reels from scripts/starter.mjs) sits right after it, /*finish:begin*/ ... /*finish:end*/.
// The alive kit (scripts/kit/alive.js, 11 Dec 2026; new reels from scripts/starter.mjs) sits right after the finish kit, /*alive:begin*/ ... /*alive:end*/.
// The look kit (scripts/kit/look.js, 11 Dec 2026; Ref 42 defaults; new reels from scripts/starter.mjs) sits right after the alive kit, /*look:begin*/ ... /*look:end*/.
// The beat planner (scripts/kit/beats.js, 13 Dec 2026; new reels from scripts/starter.mjs) sits right after the shotcraft kit, /*beats:begin*/ ... /*beats:end*/.
// Kit sound (scripts/kit/kitsound.js, 13 Dec 2026; new reels from scripts/starter.mjs) sits right after the beat planner, /*kitsound:begin*/ ... /*kitsound:end*/.
// Scene light (scripts/kit/light.js, 17 Dec 2026; design/kit-upgrades.md K1) sits right after kit sound, /*light:begin*/ ... /*light:end*/.
// Code that acts (scripts/kit/codeact.js, 17 Dec 2026; K2) sits right after the scene light, /*codeact:begin*/ ... /*codeact:end*/.
// Colour design + edge polish (scripts/kit/colour.js, 17 Dec 2026; K3) sits after code that acts, /*colour:begin*/ ... /*colour:end*/.
// Direct manipulation (scripts/kit/handle.js, 18 Dec 2026; Ref 47 RS-47-2) sits after colour, /*handle:begin*/ ... /*handle:end*/.
// VFX hero draw (scripts/kit/vfxdraw.js, 19 Dec 2026; K11, design/core.md principle 4) sits after direct manipulation, /*vfxdraw:begin*/ ... /*vfxdraw:end*/.
// Form light (scripts/kit/form.js, 20 Dec 2026; K4) sits after the VFX hero draw, /*form:begin*/ ... /*form:end*/.
// Clean UI (scripts/kit/ui.js, 20 Dec 2026; K12) sits after the form light, /*ui:begin*/ ... /*ui:end*/.
// In-place fix (scripts/kit/restyle.js, 20 Dec 2026; Ref 49) sits after the clean UI, /*restyle:begin*/ ... /*restyle:end*/.
// Real parts (scripts/kit/parts.js, 20 Dec 2026; K14) sits after the in-place fix, /*parts:begin*/ ... /*parts:end*/.
// Rewind opening (scripts/kit/rewind.js, 23 Dec 2026; K15) sits after the real parts, /*rewind:begin*/ ... /*rewind:end*/.
// Usage: node scripts/channel3/kit-inline.mjs <scene.html> [more scenes]
import { readFileSync, writeFileSync } from 'node:fs';
export const KITS = [{ file: 'kit3d.js', begin: '<script>/*kit:begin*/', end: '/*kit:end*/</script>', skip: 8, name: '3D' }, { file: 'kit25d.js', begin: '/*kit25:begin*/', end: '/*kit25:end*/', skip: 0, name: '2.5D' },
  { file: '../explainer/kitmotion.js', begin: '/*kitmotion:begin*/', end: '/*kitmotion:end*/', skip: 0, name: 'web motion' },   // @webin20sec (scripts/explainer/newweb.mjs)
  { file: '../explainer/kitsfx.js', begin: '/*kitsfx:begin*/', end: '/*kitsfx:end*/', skip: 0, name: 'web element sound' },
  { file: '../explainer/kithook.js', begin: '/*kithook:begin*/', end: '/*kithook:end*/', skip: 0, name: 'web hook' },
  { file: '../explainer/kitsplit.js', begin: '/*kitsplit:begin*/', end: '/*kitsplit:end*/', skip: 0, name: 'web before/after split' },
  { file: '../explainer/kitmap.js', begin: '/*kitmap:begin*/', end: '/*kitmap:end*/', skip: 0, name: '2.5D map (depth)' },
  { file: '../explainer/kitref.js', begin: '/*kitref:begin*/', end: '/*kitref:end*/', skip: 0, name: 'reference pieces' },
  { file: '../kit/premium.js', begin: '/*premium:begin*/', end: '/*premium:end*/', skip: 0, name: 'premium (scripts/kit/premium.js, design/premium-kit.md)' },
  { file: '../kit/finish.js', begin: '/*finish:begin*/', end: '/*finish:end*/', skip: 0, name: 'finish (scripts/kit/finish.js: grade, rim, dissolves; premium-standard.md "Floor")' },
  { file: '../kit/alive.js', begin: '/*alive:begin*/', end: '/*alive:end*/', skip: 0, name: 'alive (scripts/kit/alive.js: flow-in, edge light, idle life, react; design/premium-kit.md section 8)' },
  { file: '../kit/look.js', begin: '/*look:begin*/', end: '/*look:end*/', skip: 0, name: 'look (scripts/kit/look.js: card, ground, type, captions, arrival, travel, idle; design/references.md R42)' },
  { file: '../kit/shotcraft.js', begin: '/*shotcraft:begin*/', end: '/*shotcraft:end*/', skip: 0, name: 'shotcraft (scripts/kit/shotcraft.js: 13 recipes from Video ShotCraft, Apache-2.0; scripts/kit/NOTICE-shotcraft.md)' },
  { file: '../kit/beats.js', begin: '/*beats:begin*/', end: '/*beats:end*/', skip: 0, name: 'beats (scripts/kit/beats.js: the beat planner, deal / become / travel / into from Ref 42 L9-L15; 13 Dec 2026)' },
  { file: '../kit/kitsound.js', begin: '/*kitsound:begin*/', end: '/*kitsound:end*/', skip: 0, name: 'kit sound (scripts/kit/kitsound.js: a sound and an edge light on every beat and act, room tone, key-word duck; 13 Dec 2026)' },
  { file: '../kit/light.js', begin: '/*light:begin*/', end: '/*light:end*/', skip: 0, name: 'scene light (scripts/kit/light.js: the world catches the hero\'s light, waves on every landing; design/kit-upgrades.md K1, 17 Dec 2026)' },
  { file: '../kit/codeact.js', begin: '/*codeact:begin*/', end: '/*codeact:end*/', skip: 0, name: 'code that acts (scripts/kit/codeact.js: a code line\'s token leaves the line and acts on its object; design/kit-upgrades.md K2, 17 Dec 2026)' },
  { file: '../kit/colour.js', begin: '/*colour:begin*/', end: '/*colour:end*/', skip: 0, name: 'colour design + edge polish (scripts/kit/colour.js: reference-backed colour sets, hero edge polish, light on the ground; design/kit-upgrades.md K3, 17 Dec 2026)' },
  { file: '../kit/handle.js', begin: '/*handle:begin*/', end: '/*handle:end*/', skip: 0, name: 'direct manipulation (scripts/kit/handle.js: PH.scrub, the hand drags the hero and the readout follows each leg; Ref 47 RS-47-2, 18 Dec 2026)' },
  { file: '../kit/vfxdraw.js', begin: '/*vfxdraw:begin*/', end: '/*vfxdraw:end*/', skip: 0, name: 'VFX hero draw (scripts/kit/vfxdraw.js: PV.draw, a light pen traces the hero, the material fills behind it, one sweep, settle and bloom; K11, core 4, 19 Dec 2026)' },
  { file: '../kit/form.js', begin: '/*form:begin*/', end: '/*form:end*/', skip: 0, name: 'form light (scripts/kit/form.js: PO, every hero and panel lit as a form from one key side, light-to-shade body sheet and key-side bevel under its content; K4, 20 Dec 2026)' },
  { file: '../kit/ui.js', begin: '/*ui:begin*/', end: '/*ui:end*/', skip: 0, name: 'clean UI (scripts/kit/ui.js: PU, one type scale, real inputs, form-width buttons, thin device edges, one left edge and the 8 px rhythm, and the audit of every fault fixed once; K12, 20 Dec 2026)' },
  { file: '../kit/restyle.js', begin: '/*restyle:begin*/', end: '/*restyle:end*/', skip: 0, name: 'in-place fix (scripts/kit/restyle.js: PR.restyle changes a hero piece in place on its spoken word, PR.mark draws a dashed teacher mark with a small italic label; Ref 49 RS-49-1/2/4, 20 Dec 2026)' },
  { file: '../kit/parts.js', begin: '/*parts:begin*/', end: '/*parts:end*/', skip: 0, name: 'real parts (scripts/kit/parts.js: PP.keyboard with labelled keys, PP.status bar + home indicator, PP.fault a designed fault instead of glitch lines, PP.pin a pill inside its card; K14, 20 Dec 2026)' },   // 11 Dec 2026: its own file and markers, so scenes built before it never change   // task 22, 28 Nov 2026   // task 16, 28 Nov 2026   // 8 Nov 2026: size-matched sound + entrance variants
  { file: '../kit/rewind.js', begin: '/*rewind:begin*/', end: '/*rewind:end*/', skip: 0, name: 'rewind opening (scripts/kit/rewind.js: PW.rewind, the fixed result first, the screen runs backwards to the fault; trial ladder exp 6, 23 Dec 2026)' }];
export function kitText(k){ return readFileSync(new URL('./' + k.file, import.meta.url), 'utf8').trim().replace(/<\/script/gi, '<\\/script'); }
// the kit's copy in a scene (null when the scene has none)
export function kitCopy(html, k){ const a = html.indexOf(k.begin), b = html.indexOf(k.end); return a < 0 || b < a ? null : html.slice(a + k.begin.length, b).trim(); }
if (import.meta.url === 'file://' + process.argv[1]) for (const scene of process.argv.slice(2)) {
  let html = readFileSync(scene, 'utf8'), n = 0;
  for (const k of KITS) { const a = html.indexOf(k.begin), b = html.indexOf(k.end); if (a < 0 || b < a) continue;
    html = html.slice(0, a + k.begin.length) + '\n' + kitText(k) + '\n' + html.slice(b); n++; console.log(`inlined the ${k.name} kit (${(kitText(k).length / 1024).toFixed(0)} KB) into ${scene}`); }
  if (!n) throw new Error(scene + ' has no kit block (/*kit:begin*/ or /*kit25:begin*/)');
  writeFileSync(scene, html);
}
