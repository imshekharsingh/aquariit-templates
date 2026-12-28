// Starter: a new reel begins as a copy of its channel's GOLD reel (owner chat, 24 Nov 2026: reels had not improved for days; the only tech reel
// the owner liked is showreel-tech-ai-memory; from 25 Nov each daily build starts from its channel's best reel). design/gold.md says what makes
// each gold reel good, measured on its real MP4; scripts/qa/gold.json holds its LOOK numbers (Output QA LOOK compares every reel with them).
//
//   node scripts/starter.mjs tech <slug>   techkit/scenes/ai-memory-r4.html -> techkit/scenes/<slug>.html, techreel/topics/ai-memory.json
//                                          (+ the r4 preview keys) -> techreel/topics/<slug>.json
//   node scripts/starter.mjs tech3d <slug> the colour-world 3D look (design/3d-kit-phase2.md): techkit/scenes/gold3d-sample.html (world3d.js + lib3d.js) and
//                                          techreel/topics/gold3d-sample.json -> techkit/scenes/<slug>.html, techreel/topics/<slug>.json
//   node scripts/starter.mjs web <slug>    scripts/explainer/tabwiggle.html/.json -> scripts/explainer/<slug>.html/.json
//                                          (also: node scripts/explainer/newweb.mjs <slug> --gold)
//   node scripts/starter.mjs web <slug> --nov [--trial]
//                                          the November opening (24 Dec 2026, design/nov-look.md): scripts/kit/nov-starter.html -> scripts/explainer/<slug>.html
//                                          + its config; --trial = no series number; --rewind = opens on the fixed page, then rewinds to the fault
//                                          (27 Dec 2026, from 97-toggle); --one = one big part fills the card and repeats its fault until the fix
//                                          (28 Dec 2026, scripts/kit/nov-one.mjs). Test: scripts/qa/nov-starter-test.mjs
//   node scripts/starter.mjs web <slug> --slowmo [--trial] [--world jade|saffron|berry]
//                                          three small motions, real speed then slowed down with the curve and the CSS (26 Dec 2026): the four reels made this way in
//                                          November are our most sent and among our most saved. scripts/explainer/starterdetails.html -> scripts/explainer/<slug>.html
//                                          + its config. Test: scripts/qa/slowmo-starter-test.mjs
//   node scripts/starter.mjs c3 <slug>     scripts/channel3/design/contrast2.js -> scripts/channel3/design/<slug>.js, scripts/channel3/grey-text.json
//                                          -> scripts/channel3/<slug>.json (then node scripts/channel3/design/build.mjs <slug>)
//   [--force] overwrites existing files.
//
// The copy keeps the gold reel's light, framing, type sizes, shot rhythm, cut kinds, motion and sound. Every place the builder may change is
// marked "CHANGE:" in the copy (the topic's words and numbers, the objects, the voice lines, the post text); everything else stays as gold
// unless the review file says why it changed. Each config gets a "_starter" block listing those places; delete it once they are done.
// It also writes the empty direction card review/<channel>/<name>.direction.md (design/direction.md): fill it BEFORE the build.
// The look kit (scripts/kit/look.js) is ON in every new scene and config ("look": { "on": true }); see design/gold.md "Look kit".
// Then: the captions.json entry, the review file, stills (tech: KIT_Q=0.5 python3 techkit/make.py <slug> --fake-vo --stills ...; web and
// Turns Out: node scripts/showreel/stills.mjs <config>), ONE render, Output QA (LOOK vs gold), python3 scripts/qa/side-by-side.py for the critic.
import { readFileSync, writeFileSync, existsSync, readdirSync } from 'node:fs';
import { onePart } from './kit/nov-one.mjs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
import { cardTemplate, cardPath } from './direction.mjs';
// Premium kit (client, 9 Dec 2026 evening; design/premium-kit.md): every new scene carries scripts/kit/premium.js (PK: materials, entrances from
// objects, life, indicators, focus) and the clean render look: shutter 0.1 frame or less, grain 1 or less, blur as today. Posted reels keep theirs.
const CLEAN = { shutter: 0.1, grain: 1 };
const PREMIUM = '\n/*premium:begin*/\n/*premium:end*/\n';
// Finish layer (premium-standard.md "Floor (lazy-v3, 10 Dec)", 11 Dec 2026; scripts/kit/finish.js): ON in every new scene: the channel's colour grade
// (one tone curve, cool shadows, warm highlights, one key light), a lit-side rim on the hero and 0.35 s dissolves for anything the scene snaps on or
// off. It is its own kit block (/*finish:begin*/), so reels built before 11 Dec are untouched. FCALL runs it once the scene is ready and again after
// setVoice (real voice times move the dissolves). Turn a part off in the copy: grade: false, or drop rim / soften.
// Capture without the GPU (11 Dec 2026; premium-standard.md "Floor", capture rule): CI's Chromium 141 on SwiftShader left uncleared GPU memory (old frames)
// in masked layers of web 65-lazy-v3; seek.mjs capture.noGpu launches with --disable-gpu (about 3x faster). ON for new web and Turns Out reels; tech
// scenes draw with three.js (WebGL) and keep the GPU path.
const CAPTURE = { noGpu: true };
const FINISH = '\n/*finish:begin*/\n/*finish:end*/\n';
// Alive layer (client, 11 Dec 2026; design/premium-kit.md section 8, scripts/kit/alive.js): ON in every new scene, after the finish layer. PA.alive(el, { source, land, word })
// gives an object a flow-in from something on screen (overshoot, settle), a reaction as it arrives, a rim light on its spoken word and idle life in every hold;
// PA.install() merges its checks into window.PK_PROBLEMS (an object that pops, a hold over 1.5 s with no life, two glows at once, a late reaction). Reels built before stay as they are.
const ALIVE = '\n/*alive:begin*/\n/*alive:end*/\nif (typeof PA !== \'undefined\') PA.install();   // CHANGE: every object the scene draws gets PA.alive(el, { source, land, word, until }) in anchors() after PK.reset (design/premium-kit.md section 8)\n';
// Look kit (client, 11 Dec 2026; scripts/kit/look.js, design/gold.md "Look kit", Ref 42 R42-1..5): ON in every new scene, after the alive layer, and "look": { "on": true } in the config (the draft gate
// scripts/qa/look-gate.mjs only checks reels that carry it). PL gives one card, one ground that follows the hero, one type scale, word-by-word captions with a key-word hook, the arrival ring, the tick burst,
// travel into a visible slot, text-safe idle life and the one-take change into the next; PL.install() merges its checks into window.PK_PROBLEMS. Reels built before stay as they are. Turn it off: delete "look" from the config.
const LOOK = '\n/*look:begin*/\n/*look:end*/\n/*shotcraft:begin*/\n/*shotcraft:end*/\n/*beats:begin*/\n/*beats:end*/\nif (typeof PB !== \'undefined\') PB.install();   // BEATS (13 Dec 2026, scripts/kit/beats.js): list the story beats with PB.plan([{ kind: \'deal\' | \'become\' | \'travel\' | \'into\' | \'hold\', at, word, ... }], { dur }) in anchors() after PK.reset; the planner picks the move (arrive, solid become, visible travel + reward, one-take scene change) and reports the motion rules (design/gold.md "Beat planner"). LIVING WORLD, CLEAN EXECUTION (17 Dec 2026, client direction: a world working around the hero STAYS; cart-button #6 failed on execution, not on having a world): keep PB.world or an ambient field, but every piece is well drawn and quiet (alpha .10-.18, one colour family that belongs to the ground, no faces, figures or noise patterns, no rings on the ground), pieces have distinct jobs from the Roles line, and the hero lights them (PX). Check full-size frames (design/ground-rules.md 12) before sending\n/*kitsound:begin*/\n/*kitsound:end*/\nif (typeof PS !== \'undefined\') PS.install();\n/*light:begin*/\n/*light:end*/\nif (typeof PX !== \'undefined\') PX.install();   // SCENE LIGHT (17 Dec 2026, scripts/kit/light.js, design/kit-upgrades.md K1): ON by default, nothing to call. The hero is the light of its world: every side object\'s edge that faces it catches its colour, and each landing / key word sends a wave that lights them in turn. Name the hero with data-hero=\"1\" (or PX.hero(el)); PX.follow(el, from, to) moves the light with a finger or token\n/*codeact:begin*/\n/*codeact:end*/\nif (typeof PT !== \'undefined\') PT.install();   // CODE THAT ACTS (17 Dec 2026, scripts/kit/codeact.js, design/kit-upgrades.md K2; storyboard-first rule 7b): every code or setting line acts: PT.lines([...lines]) then, per line, PT.act(line, { at, target, token, effect: \'tag\' | \'into\' | fn, pin }) in anchors() after PK.reset; a line that types and sits is reported\n/*colour:begin*/\n/*colour:end*/\n/*handle:begin*/\n/*handle:end*/\n/*vfxdraw:begin*/\n/*vfxdraw:end*/\n//   // VFX HERO DRAW (19 Dec 2026, scripts/kit/vfxdraw.js, design/kit-upgrades.md K11, design/core.md principle 4): the hero that ARRIVES or BECOMES (the fix, the turn\'s reveal) is drawn on like a VFX shot: PV.draw(hero, at, { from: key-light side }) in anchors() after PK.reset (after 1.5 s, one at a time; trace .55 s, fill, sweep, settle + bloom, world wave); put the next GRASP hold at its t1; side pieces arrive with PV.drop(el, at, { from }) (fall, squash, spring, the world bumps; client 19 Dec: both draw and drop, lively, flowing); CUES.cues = CUES.cues.concat(PV.cues()). Skip it for the broken thing in the hook (frame 0 stays finished)\nif (typeof PC !== \'undefined\') PC.install();   // DIRECT MANIPULATION (18 Dec 2026, scripts/kit/handle.js, Ref 47 RS-47-2): when the hand moves the hero, PH.scrub(handle, readout, at, { stops: [{ x, y, value, status }] }) in anchors() after PK.reset: legs 0.24 s, the number and its status change with each leg; cue a soft tick on each of its times\n/*form:begin*/\n/*form:end*/\nif (typeof PO !== \'undefined\') PO.install();   // FORM LIGHT (20 Dec 2026, scripts/kit/form.js, design/kit-upgrades.md K4): every data-pc hero / surface / accent (and any HTML element marked data-form="hero | surface") is lit as a form from ONE key side: a light-to-shade sheet under its content and a key-side bevel; nothing to call. Optional in anchors() after PK.reset: PO.key(\'top\' | \'top-left\' | \'top-right\' | \'left\' | \'right\') to match where the scene\'s light comes from, PO.use({ light, shade, bevel }) to scale; data-form="off" leaves one element flat\n/*ui:begin*/\n/*ui:end*/\nif (typeof PU !== \'undefined\') PU.install();   // CLEAN UI (20 Dec 2026, scripts/kit/ui.js, design/kit-upgrades.md K12, design/fixed-faults.md; client: the hero UI read like an unformatted document): build every hero UI piece from the kit, never hand-set: type classes pu-title / pu-value / pu-body / pu-label / pu-hint / pu-code (Inter, 500-700, nothing under 36 px at 1080), pu-card, pu-bar + pu-addr, pu-input (+ focus) with a pu-value or pu-hint inside, pu-btn (form width, its left edge), pu-device for phones, pu-line for quiet text lines; in build() before the motion, PU.stack([title, label, field, button], { x, top, width, gap: [\'base\', \'tight\', \'loose\'] }) puts them on one left edge and the 8 px rhythm. node scripts/qa/ui-clean.mjs <scene> must print UI CLEAN: PASS (draft-local fails it from 22 Dec)\n/*restyle:begin*/\n/*restyle:end*/\nif (typeof PR !== \'undefined\') PR.install();   // IN-PLACE FIX (20 Dec 2026, scripts/kit/restyle.js, Ref 49, design/posting-plan.md 7): ONE finished-looking hero in its wrong state from frame 0, fixed IN PLACE on the voice: in anchors() after PK.reset, PR.restyle(el, wordTime, { to: { size, weight, color, bg, opacity, x, y } }) per spoken word (0.35-0.5 s, one or two at once, size in px at 1080); at the end, on the held fixed object, PR.mark(part, t, { label: \'1 big element\', side: \'left\' }) 0.3-0.4 s apart, then the formula line; CUES.cues = CUES.cues.concat(PR.cues())\n/*parts:begin*/\n/*parts:end*/\nif (typeof PP !== \'undefined\') PP.install();   // REAL PARTS (21 Dec 2026, scripts/kit/parts.js, design/kit-upgrades.md K14, design/fixed-faults.md F19-F21; client 20 Dec: the kit must give the bar by default): never draw a stand-in. A phone keyboard is PP.keyboard(screen, { theme, bottom }) (every key labelled; PP.press(kb, letter, t) per typed letter), a phone gets PP.status(device) (status bar + home indicator), the fault is PP.fault(el, wordTime, { color: house hot colour, label: \'2-3 words\', until }) (shake, ring, label pill; never sliced glitch lines, ghost copies or half-faded text), a source / chip pill is PP.pin(pill, card, { corner: \'bl\' }) inside its card; CUES.cues = CUES.cues.concat(PP.cues()). ui-clean FRAME codes fail a ghost copy, text on text and half-faded hero text\n/*rewind:begin*/\n/*rewind:end*/\nif (typeof PW !== \'undefined\') PW.install();   // REWIND OPENING (23 Dec 2026, scripts/kit/rewind.js, design/kit-upgrades.md K15; optional, nothing happens until called): for a result-first opening, show the FIXED state 0-1.1 s, then var R = PW.rewind(device, 1.1) in anchors() after PK.reset and draw the fault from R.mid on (the screen runs backwards 0.55 s, the fault is there by ~1.7 s); CUES.cues = CUES.cues.concat(PW.cues())\n//   // COLOUR DESIGN + EDGE POLISH (17 Dec 2026, scripts/kit/colour.js, design/kit-upgrades.md K3; client: "hero colour grading gives same feel across all our reels"): in anchors() after PK.reset pick the reel\'s colour set with PC dot use and a set name (PC.sets: r42-indigo-ember, r40-graphite-cobalt, r41-teal-gold, light-studio-magenta, m1-onyx-amber, or PC.golden of a main hex); mark the roles data-pc="ground | hero | surface | accent | ink | text | soft" (the hero gets edge polish and its light on the ground); add the reel to design/colour-ledger.json (npm run check refuses a set within 30 deg of the channel\'s last 3 reels); the A/B/C samples are three different sets   // KIT SOUND (13 Dec 2026, scripts/kit/kitsound.js): every PB beat, PB.act and PL.arrive gets its sound and an edge light at PK.publish, a room tone and a deeper duck under the caption key words; hand cues within 0.3 s win. PS.on({ off: [kinds], light: false }) to tune (design/gold.md "Kit sound")\n// KIT (12 Dec 2026, required for every new reel): PL (look kit) and SC (ShotCraft recipes) are both loaded here. Use the pieces and the recipe the direction card\'s "Kit PL:" / "Kit SC:" lines name (design/direction.md "Kit block"); a piece you leave out needs its reason on the card.\nif (typeof PL !== \'undefined\') PL.install();   // CHANGE: PL.use(channel, { accent, ground }) first, then PL.ground / PL.card / PL.type / PL.captions(words, { keys: { word: cueTime } }) and the motion helpers in anchors() after PK.reset (design/gold.md "Look kit")\n';
const LOOKCFG = { on: true, kit: 'scripts/kit/look.js', note: 'draft gate LOOKKIT (scripts/qa/look-gate.mjs); delete this block to turn the look kit off for this reel' };
const FCALL = (ch, o, now) => `
// CHANGE: the finish layer's hero (rim) and dissolve list (soften) if the hero or the stage moved; grade: {...} overrides one number of the channel grade.
(function(){ var O = ${JSON.stringify(o)}, base = null;
  function on(){ base = base || window.seek || window.render; if (!base) return; PF.reset(); var keep = window.seek, r0 = window.render; window.seek = base;
    PF.finish('${ch}', Object.assign({}, O, { dur: O.dur || window.DUR || window.DURATION || 15 })); var w = function(t){ var r = base(t); PF.apply(t); return r; };
    window.seek = w; if (r0 === base || r0 === keep) window.render = w; w(0); }
  function ready(){ var sv = window.setVoice; if (sv && !sv.__pf) { window.setVoice = function(){ var r = sv.apply(this, arguments); on(); return r; }; window.setVoice.__pf = 1; } on(); }
  if (${now ? 'true' : "document.documentElement.hasAttribute('data-ready')"}) ready();
  else new MutationObserver(function(m, ob){ if (document.documentElement.hasAttribute('data-ready')) { ob.disconnect(); ready(); } }).observe(document.documentElement, { attributes: true });
})();
`;
const inline = (p) => execFileSync('node', [join(root, 'scripts/channel3/kit-inline.mjs'), join(root, p)], { stdio: 'inherit' });

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const args = process.argv.slice(2), force = args.includes('--force');
const [ch, slug] = args.filter((a, i) => !a.startsWith('--') && args[i - 1] !== '--world');
if (!['tech', 'tech3d', 'web', 'c3'].includes(ch) || !/^[a-z0-9-]{2,40}$/.test(slug || '')) {
  console.error('usage: node scripts/starter.mjs tech|tech3d|web|c3 <slug> [--force] [--nov [--one] [--rewind] [--trial]: web in the November look] [--slowmo [--trial] [--world jade|saffron|berry]: web, three motions in slow motion] [--gold46: web from the old 25 Nov gold, not the bar reel]'); process.exit(1);
}
const rd = (p) => readFileSync(join(root, p), 'utf8');
const put = (p, s) => {
  if (existsSync(join(root, p)) && !force) { console.error(`${p} exists (pass --force to overwrite)`); process.exit(1); }
  writeFileSync(join(root, p), s); console.log('wrote', p);
};
// insert a CHANGE note before an anchor that must exist exactly once (a gold file that moved on fails loudly here, not silently)
const mark = (src, anchor, note, file) => {
  const i = src.indexOf(anchor);
  if (i < 0 || src.indexOf(anchor, i + 1) >= 0) { console.error(`starter: anchor not found once in ${file}: ${anchor.slice(0, 60)}`); process.exit(1); }
  return src.slice(0, i) + note + src.slice(i);
};
const gold = { name: { tech: 'showreel-tech-ai-memory', tech3d: 'showreel-tech-gold3d-sample', web: 'showreel-46-tabwiggle', c3: 'showreel-c3-grey-text' }[ch] };   // = scripts/qa/gold.json
const TODO = 'CHANGE: ';
// Motion style rotation (client, 13 Dec 2026: each reel should feel new, never one formula; design/kit-styles.json, design/gold.md "Acts, relays and styles"):
// pick the style used least recently (never used first), record it, and name it in the scene's beats line. PB.reset clears the style, so the scene calls PB.style() in anchors() after PK.reset.
const styleFile = join(root, 'design/kit-styles.json');
const STY = (() => { const k = JSON.parse(readFileSync(styleFile, 'utf8')); const last = (s) => { const u = k.used.filter((r) => r.style === s); return u.length ? u[u.length - 1].date + '#' + k.used.lastIndexOf(u[u.length - 1]) : ''; };
  const pick = [...k.rotation].sort((a, b) => (last(a) > last(b) ? 1 : last(a) < last(b) ? -1 : 0))[0]; return { k, pick }; })();
const LOOKS = LOOK.replace("PB.install();", `PB.install();   // STYLE (rotation, design/kit-styles.json): this reel's motion style is '${STY.pick}': call PB.style('${STY.pick}') in anchors() right after PK.reset, then PB.world, PB.plan and the supporting cast (PB.act / PB.relay: at least 2 objects acting in every hold; MOTION M7)\n`);

if (ch === 'tech') {
  const F = 'techkit/scenes/ai-memory-r4.html'; let h = rd(F);
  h = h.replace(/<title>[^<]*<\/title>/, `<title>${slug}</title>`);
  h = mark(h, '<!-- PREVIEW STUDY r4', `<!-- STARTER (node scripts/starter.mjs tech ${slug}) from the GOLD tech reel ${gold.name} (design/gold.md "Tech").
     Keep: the ink background (#07080c), one lit hero object low and large, the empty top band for ONE bold word or number at a time (white,
     amber for the change, cyan for the payoff), 7 shots of 3-5 s with a different cut kind each (CUTS), a slow push under every hold, motion
     blur, the caption plate at y 1448. Change only the places marked "${TODO}" below: the objects (the worlds), the bold words and numbers
     (typeLayer), the hook's story motion (LEAVE / count) and the phone screen card. Output QA LOOK compares the render with gold. -->
`, F);
  h = mark(h, '// ---------- the worlds', `// ${TODO}the objects. One world per shot (A hero, B line-up, C a big place, D a macro, E the hero's inside, F a corridor or wide, G the hero
// again for the loop). Swap the phone, chips and racks for this topic's objects; keep each world dark around one lit subject, in its own place.
`, F);
  h = mark(h, "// the phone's screen", `// ${TODO}the screen card text (the payoff number on the hero's screen).
`, F);
  h = mark(h, '// hook: four chips leave', `// ${TODO}the hook's story motion: what happens to the hero in the first 2 s (here chips fly out while the count drops).
`, F);
  h = mark(h, '// ---------- type: one bold word', `// ${TODO}the words and numbers in typeLayer: one per shot, on its cue word (C.<cue> from the topic's "cues"); sizes 168-320 px, y 470-540.
`, F);
  // the clean look: the scene's own motion-blur shutter from 1/50 s (0.6 frame at 30 fps) to 0.1 frame; the premium kit in the main script
  if (!h.includes('SHUT = 1 / 50')) { console.error('starter: SHUT = 1 / 50 not found in ' + F); process.exit(1); }
  h = h.replace('SHUT = 1 / 50', 'SHUT = 0.1 / 30').replace(/\n<script>\n/, '\n<script>' + PREMIUM + FINISH + ALIVE + LOOKS);
  h = mark(h, 'window.render(0);\n})();', '', F).replace('window.render(0);\n})();', 'window.render(0);\n' + FCALL('tech', { rim: [], soften: [] }, true) + '})();');   // tech draws on a canvas: the grade only
  put(`techkit/scenes/${slug}.html`, h); inline(`techkit/scenes/${slug}.html`);
  const t = JSON.parse(rd('techreel/topics/ai-memory.json')), r4 = JSON.parse(rd('techreel/previews/ai-memory-r4.json'));
  const out = {
    slug, engine: 'kit', scene: `techkit/scenes/${slug}.html`, topic: `${TODO}one line: the topic`,
    _starter: {
      gold: gold.name, from: ['techkit/scenes/ai-memory-r4.html', 'techreel/topics/ai-memory.json', 'techreel/previews/ai-memory-r4.json'],
      change: ['topic', 'format', 'gadget', 'device', 'lines (7 lines, one per shot: question, problem, why, number, step, surprise, takeaway)', 'cues (words the scene keys on)',
        'sfx (cue names)', 'post (title, caption, keywords, hashtags, sources)', 'qa.sync (the bold words)', 'qa.edges_ok (full-bleed shots, by time)', 'the CHANGE: places in the scene'],
      keep: 'voice, speed, gap, max_end, cutsound, fps, the scene outside its CHANGE: places',
    },
    format: t.format, audience: t.audience, gadget: t.gadget, device: t.device,
    voice: t.voice, speed: t.speed, max_speed: t.max_speed, gap: t.gap, max_end: t.max_end,
    lines: t.lines.map((l) => ({ ...l, text: `${TODO}${l.text}` })), cues: t.cues, sfx: t.sfx, cutsound: r4.cutsound,
    post: { ...t.post, title: `${TODO}${t.post.title}`, caption: `${TODO}${t.post.caption}` },
    qa: r4.qa, say: t.say, fps: t.fps, look: LOOKCFG,
  };
  put(`techreel/topics/${slug}.json`, JSON.stringify(out, null, 1) + '\n');
}

if (ch === 'tech3d') {
  const F = 'techkit/scenes/gold3d-sample.html'; let h = rd(F);
  h = h.replace(/<title>[^<]*<\/title>/, `<title>${slug}</title>`);
  h = mark(h, '<!-- 3D KIT GOLD (render v5', `<!-- STARTER (node scripts/starter.mjs tech3d ${slug}) from the tech 3D gold ${gold.name} render v5 (design/gold.md "Tech, the colour-world 3D look"; critic READY 26 Nov 2026). Keep: the stage,
     the neutral dark world and its blurred props, depth of field that follows the hero, contact shadows, glowing cables, the captions, the camera path method.
     Change only the places marked "${TODO}" below: the objects (apps, tools, hub, figures), the cables, the camera keys, the cue-driven timing.
     Rules (design/rules-tech.md D1-D8): frame 0 is the hook (busy picture + question or number), 3 distinct camera moves and a loop home, no framing over 3 s,
     cables end on tile side edges (never across a name), names never repeat, numbers ride the camera, captions on the dark fade, payoff held to the last frame, lines 6-9 words, aiLabel false.
     Critic lessons v3-v5 (techkit/README.md "3D colour-world kit"): nothing in front of the hero row may hide a middle object (check the hub against the apps, not only the wall); a close
     shot keeps every name whole; the opening moves within 3 s too; the last 2 s need an event; when a new item joins, the number on screen agrees with the picture; glow stays calm
     (bloom about .28, thin halos); give every tile its own icon; a daily reel is 20-35 s and carries one readable artifact (34 px+) in its own space. Keep window.__dbg current and
     copy techkit/check-gold3d.cjs for a no-render check of names, covers and cables. -->
`, F);
  put(`techkit/scenes/${slug}.html`, h);
  const t = JSON.parse(rd('techreel/topics/gold3d-sample.json'));
  const out = { ...t, slug, scene: `techkit/scenes/${slug}.html`, topic: `${TODO}one line: the topic`,
    _starter: { gold: gold.name, from: ['techkit/scenes/gold3d-sample.html', 'techreel/topics/gold3d-sample.json'],
      change: ['topic', 'format', 'gadget', 'device', 'lines (3-5 lines, one idea each)', 'cues (words the scene keys on)', 'sfx (cue names)', 'post (title, caption, keywords, hashtags, sources)', 'qa.edges_ok', 'the CHANGE: places in the scene (objects, cables, camera keys)'],
      keep: 'look "3d", voice, speed, gap, the world, light, DOF, captions, the scene outside its CHANGE: places' },
    lines: t.lines.map((l) => ({ ...l, text: `${TODO}${l.text}` })), post: { ...t.post, title: `${TODO}${t.post.title}`, caption: `${TODO}${t.post.caption}` } };
  put(`techreel/topics/${slug}.json`, JSON.stringify(out, null, 1) + '\n');
}

// THE NOVEMBER OPENING (24 Dec 2026, morning audit): the reels that went back to it held their first 3 s (88-pinchzoom 48 % skipped, 92-textjump 43 %)
// against 58-69 % on the four before them; until now each builder rebuilt it from a finished reel. Written out as its own page, topic parts marked CHANGE:.
if (ch === 'web' && args.includes('--nov')) {
  const page = args.includes('--one') ? onePart(rd('scripts/kit/nov-starter.html'), rd('scripts/kit/nov-one.html')) : rd('scripts/kit/nov-starter.html');
  put(`scripts/explainer/${slug}.html`, page.replace("var OPEN = 'fault'", `var OPEN = '${args.includes('--rewind') ? 'rewind' : 'fault'}'`));
  const c = JSON.parse(rd('scripts/explainer/96-popjump.json')), text = page.match(/var TEXT = "([^"]+)"/)[1];
  let hi = 81; for (const f of readdirSync(join(root, 'scripts/explainer'))) if (f.endsWith('.json')) { const n = JSON.parse(rd('scripts/explainer/' + f)).series?.n; if (n > hi) hi = n; }
  put(`scripts/explainer/${slug}.json`, JSON.stringify({ name: `showreel-NN-${slug}`, seek: `scripts/explainer/${slug}.html`,
    _starter: { from: ['scripts/kit/nov-starter.html'], change: ['name (next Nº)', 'style', 'voice.text (= TEXT in the scene; the question first, then the words fix, now and works)', 'caption, keywords, hashtags, sources', 'the CHANGE: places in the scene',
      `design/colour-ledger.json web line: { "scene": "${slug}.html", "house": "web-nov-classic" }`] },
    style: `${TODO}one line`, dur: 22, fps: 60, grain: 4, vignette: true, cover: 2.6, voice: { text: `${TODO}${text}`, voice: 'af_heart', speed: 0.9, gap: 0.55 }, sound: 'real',   // real recorded objects, no music (scripts/showreel/realsound.py)
    caption: `${TODO}the question in the viewer's words\n\n<why it happens, the rule, where it applies>\n\nSend this to <who has this problem>.\n\nFollow for a one-line fix every day.\nTomorrow: <next web topic>`,
    keywords: [], hashtags: [], sources: [], series: args.includes('--trial') ? {} : { n: hi + 1 },
    ...(args.includes('--rewind') ? { experiment: { id: 'result-first', change: 'the fixed result for a second, a rewind, then the fault (as 97-toggle)', vs: 'median' } } : {}),
    qa: { subject: c.qa.subject, palette: c.qa.palette }, max_len: 24.5 }, null, 1) + '\n');
} else
// THREE MOTIONS IN SLOW MOTION (26 Dec 2026, morning audit): 30-alive, 31-menus, 32-waiting and 40-expensive got 7.2 sends and 26 saves per 1,000 reached (median)
// against 2.2 and 15 for the other November reels and 0.8 and 12 in December, and the format was last made on 18 Nov. Topic parts: DETAILS and KINDS in the scene.
if (ch === 'web' && args.includes('--slowmo')) {
  const world = args[args.indexOf('--world') + 1], pal = args.includes('--world') ? world : 'ink';
  if (!['ink', 'jade', 'saffron', 'berry'].includes(pal)) { console.error('starter: --world is jade, saffron or berry (none = plain dark)'); process.exit(1); }
  const { write } = await import('./explainer/newdetails.mjs'), P = `scripts/explainer/${slug}.json`;
  write({ root, here: join(root, 'scripts/explainer'), out: 'scripts/explainer', force, slug, hook: 'Why does your app feel cheap?', sentences: [], n: 3, beat: 5.5, palette: pal, theme: 'dark', speed: 0.85 });
  const c = JSON.parse(rd(P));
  let hi = 81; for (const f of readdirSync(join(root, 'scripts/explainer'))) if (f.endsWith('.json')) { const n = JSON.parse(rd('scripts/explainer/' + f)).series?.n; if (n > hi) hi = n; }
  Object.assign(c, { name: `showreel-NN-${slug}`, _starter: { from: ['scripts/explainer/starterdetails.html'], change: ['name (next Nº)', 'style', "DETAILS in the scene: three kinds that share one theme (KINDS has 11; add this reel's own, with real, tested CSS)",
      'voice.text + voice.at (= TEXT and AT in the scene)', 'caption, keywords, hashtags, sources, tip', 'design/colour-ledger.json web line'] },
    style: `${TODO}one line`, shutter: CLEAN.shutter, grain: CLEAN.grain, capture: CAPTURE, sound: 'real', max_len: 26,
    experiment: { id: 'slowmo-return', change: 'three small motions in slow motion (last made 18 Nov), opening on the snapping and the eased copy side by side', vs: 'median' },
    caption: `${TODO}the question in the viewer's words\n\n1) <motion>: <its CSS>\n2) <motion>: <its CSS>\n3) <motion>: <its CSS>\n\n<where it works>\n\nSave these three for your next app, or send them to whoever builds it with you.\n\nFollow for a one-line fix every day.`,
    series: args.includes('--trial') ? {} : { n: hi + 1 } });
  writeFileSync(join(root, P), JSON.stringify(c, null, 1) + '\n');
} else
// WEB STARTS AT THE BAR (21 Dec 2026; client 20 Dec 15:27 IST: "whether I look at it or not, kit should advance to provide that constant
// experience"; design/bar-reels.json, design/bar-gate.md): a new web reel is a copy of the channel's BAR reel (web-82-signpad: posted 20 Dec, client
// Good), not of the 25 Nov gold (46-tabwiggle fails UI CLEAN and sits below today's posts). The copy keeps the bar's frame: hook top-centre at
// y 129, ONE big hero card (420 x 440 at x 60, y 200: 38 % of the frame), the finger, the chips, the one-line code card that becomes the ending,
// the push-in for the turn, the keep frame. It drops what the bar reel got wrong (UI CLEAN 20 Dec): Sora in the hero UI (now Inter; the hook keeps
// Sora), 700-800 on buttons and chips (now 600 / 700), and it carries every kit piece (form light, clean UI, in-place fix, real parts).
// node scripts/starter.mjs web <slug> --gold46 still copies the old gold.
if (ch === 'web' && !args.includes('--gold46')) {
  const F = 'scripts/explainer/82-signpad.html', B = 'showreel-82-signpad'; let h = rd(F);
  h = mark(h, '<div id="st">', `<!-- STARTER (node scripts/starter.mjs web ${slug}) from the web BAR reel ${B} (design/bar-reels.json, design/bar-gate.md). Keep: the ink
     ground and the house look (web-ink-vermilion, PC set), the hook top-centre (35 px, last word in the one hot colour), ONE big hero card (#card,
     420 x 440 at 60 / 200: change its content, not its size), the finger (.td, no drawn hand), at most two chips, the one-line code card (#code)
     that takes the bottom and stays for the keep frame, the push-in at the turn, the last 1.5 s as one still-readable frame. Change only the
     "${TODO}" places. Build the hero's UI from the clean-UI kit (pu-* classes, PU.stack) and the real parts (PP.keyboard / PP.status / PP.fault /
     PP.pin); node scripts/qa/ui-clean.mjs scripts/explainer/${slug}.html must print UI CLEAN: PASS before any board or draft. -->
`, F);
  h = mark(h, '<div id="hook"', `  <!-- ${TODO}the hook (second person, the action and the wrong result, <= 6 words, last word in <b>). -->
`, F);
  h = mark(h, '<div id="card"', `  <!-- ${TODO}the hero's content inside #card (#inner): this topic's object in its broken state from frame 0 (core 2). Keep #card, #bar, #addr. -->
`, F);
  h = mark(h, '<div id="code"', `  <!-- ${TODO}the one code line (#c0: selector / property / value spans) and the status line (#ship) of this topic. -->
`, F);
  h = mark(h, '  var TEXT = ', `  // ${TODO}TEXT = the config's voice.text, word for word; then the demo's own times below (fault by 0.5 s, the turn, the fix in place).
`, F);
  h = h.replace(/<title>[^<]*<\/title>/, `<title>${TODO}hook</title>`);
  h = h.replace("#st{position:absolute;left:0;top:0;width:540px;height:960px;overflow:hidden;font-family:'Sora',system-ui,sans-serif;", "#st{position:absolute;left:0;top:0;width:540px;height:960px;overflow:hidden;font-family:'Inter',system-ui,sans-serif;");
  h = h.replace('#hook{left:0;top:129px;', "#hook{font-family:'Sora',system-ui,sans-serif;left:0;top:129px;");
  h = h.replace(/(\.btn\{position:absolute;[^}]*?font-weight:)700/, '$1600').replace(/(\.chip\{z-index:22;[^}]*?font-weight:)800/, '$1700');
  { const add = LOOK.slice(LOOK.indexOf('\n/*form:begin*/'), LOOK.indexOf('\n//   // COLOUR DESIGN')), at = h.indexOf('/*handle:end*/');
    if (at < 0 || add.length < 50) { console.error('starter: no /*handle:end*/ in ' + F); process.exit(1); }
    h = h.slice(0, at + '/*handle:end*/'.length) + add + h.slice(at + '/*handle:end*/'.length); }
  put(`scripts/explainer/${slug}.html`, h); inline(`scripts/explainer/${slug}.html`);
  const c = JSON.parse(rd('scripts/explainer/82-signpad.json'));
  const keep = ['dur', 'fps', 'blur', 'shutter', 'grain', 'vignette', 'cover', 'palette', 'voice', 'qa', 'caption', 'keywords', 'hashtags', 'sources', 'capture', 'look', 'max_len', 'calm'];
  const out = { name: `showreel-NN-${slug}`, seek: `scripts/explainer/${slug}.html`,
    _starter: { bar: B, from: [F, 'scripts/explainer/82-signpad.json'],
      change: ['name (next Nº)', 'style (one line: this reel)', 'voice.text (= TEXT in the scene)', 'qa.focus boxes if the hero moved', 'caption, keywords, hashtags, sources', 'the CHANGE: places in the scene', 'design/colour-ledger.json line'],
      keep: 'the bar frame (hook, one big hero card, code card ending, keep frame), the house look, every kit block; UI CLEAN: PASS (hero UI from pu-* and PP parts) and a BAR: HOLDS line before render (design/bar-gate.md)' },
    style: `${TODO}one line`, ...Object.fromEntries(keep.filter((k) => k in c).map((k) => [k, c[k]])), sound: 'real' };
  out.voice = { ...c.voice, text: `${TODO}${c.voice.text}` }; out.caption = `${TODO}${c.caption}\n\nFollow for a one-line fix every day.\nTomorrow: <next web topic>`;
  // follow fix (client yes, 23 Dec 2026; design/follow-fix.md): the series tag + follow line. Next Nº = highest "series.n" in scripts/explainer + 1 (82 first).
  // A TRIAL sets "series": {} (no number); a held reel keeps its number.
  { let hi = 81; for (const f of readdirSync(join(root, 'scripts/explainer'))) if (f.endsWith('.json')) { try { const n = JSON.parse(rd('scripts/explainer/' + f)).series?.n; if (n > hi) hi = n; } catch {} }
    out.series = { n: hi + 1 }; console.log(`series: Nº ${hi + 1} (a trial: set "series": {})`); }
  put(`scripts/explainer/${slug}.json`, JSON.stringify(out, null, 1) + '\n');
} else
if (ch === 'web') {
  const F = 'scripts/explainer/tabwiggle.html'; let h = rd(F);
  h = mark(h, '<div id="vp"', `<!-- STARTER (node scripts/starter.mjs web ${slug}) from the GOLD web reel ${gold.name} (design/gold.md "Web"). Keep: the black look
     (KM.black, one accent), the label row + hook top-left (54 px, last word in the accent), the subtitles under it (30 px), the phone hero
     filling y 390-836 with the bug happening by 0.5 s and again before 2 s, the reaction words, the meter (72 px numbers), the code card that
     takes the hook's place, one still camera. Change only the "${TODO}" places: the phone's content (#bad / #good), the hook words, the
     code, the reaction words, the meter labels and the voice text (TEXT here and voice.text in the config, the same words). -->
<!-- ${TODO}the phone's content: draw this topic's broken (#bad) and fixed (#good) state; keep #ph, #scr, #hud and their boxes. -->
`, F);
  h = mark(h, '<div id="lbl"', `<!-- ${TODO}the label (Nº and topic), the hook words, the width picture (#wide: this topic's measurement), the payoff label (#lab), the reaction words (.rx). -->
`, F);
  h = mark(h, '  var TEXT = ', `  // ${TODO}TEXT = the config's voice.text, word for word.
`, F);
  h = mark(h, '  // the code: the hidden bold copy', `  // ${TODO}CODE = this fix's code (2 lit lines, the rest dim).
`, F);
  h = mark(h, '  // the tabs: real widths', `  // ${TODO}the demo's own logic below (here: tab widths, taps, wiggles). Keep the bug times (KM.bugs: first by 0.6 s, again before 2 s).
`, F);
  h = h.replace(/<title>[^<]*<\/title>/, `<title>${TODO}hook</title>`);
  { const ends = ['/*kitmotion:end*/', '/*kitsfx:end*/', '/*kithook:end*/'].map((m) => [m, h.indexOf(m)]).filter((x) => x[1] >= 0).sort((a, b) => b[1] - a[1]);   // the premium kit after the last kit block
    if (!ends.length) { console.error('starter: no kit block in ' + F); process.exit(1); } const at = ends[0][1] + ends[0][0].length; h = h.slice(0, at) + PREMIUM + FINISH + ALIVE + LOOKS + FCALL('web', { rim: '#ph', soften: '#vp [id]' }) + h.slice(at); }
  put(`scripts/explainer/${slug}.html`, h); inline(`scripts/explainer/${slug}.html`);
  const c = JSON.parse(rd('scripts/explainer/tabwiggle.json'));
  const keep = ['dur', 'fps', 'blur', 'shutter', 'grain', 'vignette', 'cover', 'palette', 'voice', 'qa', 'caption', 'keywords', 'hashtags', 'sources'];
  const out = { name: `showreel-NN-${slug}`, seek: `scripts/explainer/${slug}.html`,
    _starter: { gold: gold.name, from: ['scripts/explainer/tabwiggle.html', 'scripts/explainer/tabwiggle.json'],
      change: ['name (next Nº)', 'style (one line: this reel)', 'voice.text (= TEXT in the scene)', 'qa.focus boxes if the demo moved', 'qa.mute "say" words', 'caption, keywords, hashtags, sources', 'the CHANGE: places in the scene', 'scripts/qa/demo-hues.json line after the render'],
      keep: 'dur near 15 s, fps 60, blur, shutter (0.1 or less), grain (1 or less), palette black, PK (scripts/kit/premium.js) for objects and motion, the scene outside its CHANGE: places' },
    style: `${TODO}one line`, ...Object.fromEntries(keep.filter((k) => k in c).map((k) => [k, c[k]])), sound: 'real' };
  out.voice = { ...c.voice, text: `${TODO}${c.voice.text}` }; out.caption = `${TODO}${c.caption}`;
  out.shutter = Math.min(out.shutter ?? 1, CLEAN.shutter); out.grain = Math.min(out.grain ?? 0, CLEAN.grain); out.capture = { ...(out.capture || {}), ...CAPTURE }; out.look = LOOKCFG;
  put(`scripts/explainer/${slug}.json`, JSON.stringify(out, null, 1) + '\n');
}

if (ch === 'c3') {
  const F = 'scripts/channel3/design/contrast2.js'; let s = rd(F);
  s = mark(s, '/*css:begin*/', `/* STARTER (node scripts/starter.mjs c3 ${slug}) from the GOLD Turns Out reel ${gold.name} (design/gold.md "Turns Out"), on the design engine
   (template.html + core.js; node scripts/channel3/design/build.mjs ${slug}). Keep: the dark café stage, one artboard (the "board") at
   x 66-474 / y 396-764 that changes in place, the title line top-left with the accent word, the numbered fix chips (FIX n OF 3), one change
   per spoken sentence, the before thumbnail + after on the last 3 s. Change only the "${TODO}" places: the board's content (this topic's
   design), the before mistake, the three fixes in the script, the check chip. */
/* ${TODO}the board's CSS (sizes of this topic's design). */
`, F);
  s = mark(s, '/*board:begin*/', `/* ${TODO}the board markup: this topic's design as a believable first draft (rules-c3.md B1-B2). */
`, F);
  s = mark(s, '/*script:begin*/', `/* ${TODO}the three fixes: each lands on its spoken sentence (rules-c3.md V1-V3; critic D2). Build objects and motion with
   the premium kit, PK.growFrom / PK.unfold / PK.sweep / PK.turnArrow ... (scripts/kit/premium.js, design/premium-kit.md); build.mjs inlines it. */
`, F);
  s = s.replace('/*script:begin*/', () => "/*script:begin*/\nif (typeof PA !== 'undefined') PA.install();   // alive layer ON (scripts/kit/alive.js): PA.alive(el, { source, land, word }) for every object\nif (typeof PL !== 'undefined') PL.install();   // look kit ON (scripts/kit/look.js): PL.use('c3'), PL.card / PL.ground / PL.type / PL.captions and the motion helpers (design/gold.md \"Look kit\")");
  s = mark(s, '/*script:end*/', FCALL('c3', { rim: '#board', soften: '#vp [id]' }), F);
  put(`scripts/channel3/design/${slug}.js`, s);
  const c = JSON.parse(rd('scripts/channel3/grey-text.json'));
  const out = { ...c, name: `showreel-c3-${slug}`, seek: `scripts/channel3/${slug}.html`,
    _starter: { gold: gold.name, from: ['scripts/channel3/design/contrast2.js', 'scripts/channel3/grey-text.json'],
      change: ['voice.text (spoken sentences, a breath after each: rules-c3.md V1-V3)', 'before.mistake and before.source', 'caption, keywords, hashtags, sources', 'qa.subject if the board moved', 'note', 'the CHANGE: places in the concept file'],
      keep: 'engine design, dt 2, fps, blur, shutter (0.1 or less), grain (1 or less), the stage and the board box' } };
  out.voice = { ...c.voice, text: `${TODO}${c.voice.text}` }; out.before = { mistake: `${TODO}${c.before.mistake}`, source: c.before.source };
  out.caption = `${TODO}${c.caption}`; delete out.note;
  out.shutter = Math.min(out.shutter ?? 1, CLEAN.shutter); out.grain = Math.min(out.grain ?? 0, CLEAN.grain); out.capture = { ...(out.capture || {}), ...CAPTURE }; out.look = LOOKCFG;
  put(`scripts/channel3/${slug}.json`, JSON.stringify(out, null, 1) + '\n');
}
// the direction card (owner, 24 Nov 2026; design/direction.md): filled BEFORE the build, approved with the stills
{ const name = ch === 'tech' || ch === 'tech3d' ? `showreel-tech-${slug}` : ch === 'c3' ? `showreel-c3-${slug}` : `showreel-NN-${slug}`;
  put(cardPath(ch === 'tech3d' ? 'tech' : ch, name), cardTemplate(ch === 'tech3d' ? 'tech' : ch, name));
  if (ch === 'web') console.log(`  (web: rename ${cardPath(ch, name)} with the reel's Nº once it has one)`); }
{ const name = ch === 'tech' || ch === 'tech3d' ? `showreel-tech-${slug}` : ch === 'c3' ? `showreel-c3-${slug}` : `showreel-NN-${slug}`;
  if (!args.includes('--nov') && !args.includes('--slowmo')) {   // these two pages do not use the beats kit, so they take no turn in the rotation
  STY.k.used.push({ reel: name, style: STY.pick, date: new Date().toISOString().slice(0, 10) }); writeFileSync(styleFile, JSON.stringify(STY.k, null, 1) + '\n');
  console.log(`  motion style: ${STY.pick} (least recently used; recorded in design/kit-styles.json)`); } }
console.log(`starter: ${ch} ${slug} from ${args.includes('--slowmo') ? 'scripts/explainer/starterdetails.html (three motions in slow motion)' : args.includes('--nov') ? 'scripts/kit/nov-starter.html (the November opening)' : ch === 'web' && !args.includes('--gold46') ? 'the bar reel showreel-82-signpad' : 'gold ' + gold.name}. Fill every "CHANGE:" (grep -n CHANGE: on the new files), delete "_starter", then the captions.json entry and review file.`);
