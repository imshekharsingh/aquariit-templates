# Kit upgrades: the ranked list (client, 17 Dec 2026)

Client, 17 Dec 09:50-10:19 IST: "2 and 3 are our most important points, and it should actually show up in the reels we are making. It's not like we
study, we keep it aside, and reel is still getting built from what's already there. That's not gonna work." Improvements are not to be compromised;
every agent and workflow owner is accountable. Grading must look outside our own rules (design/archive/critic.md "Market cap"). Skills and tools that help are
part of the same study (section 4).

This file is the ONE list. A study that does not become a kit piece in this list, and a kit piece that is not ON by default in the next nightly builds,
counts as not done (ground rules 9). Required pieces are enforced by `npm run check` through design/kit-upgrades.json.

## 1. What the market study looked at (17 Dec 2026)
Sources, studied frame by frame where the video played (patterns only, never a copy; design/safety.md):
- M1 "Secure Chip" feature animation (Vivid Motion, Dribbble, 30k views): a lit chip in a dark circuit world.
- M2 "3D Animation Loop" (Vivid Motion, 44k): warm cream ground, orange coins tumbling on three pillars.
- M3 "Glow Button Hover" (Aaron Iker, 287k): a dark button whose border light follows the pointer.
- M4 "Bento Grid, Smooth Motion" (Dymas Alfin, 2k): an AI-product grid, one hot tile among glass tiles.
- M5 the YouTube Shorts "UI motion design" shelf, Dec 2026 (thumbnails only: playback is blocked in our cloud browser), e.g. a glassy phone with
  floating app chips (91k views).
- M6 our measured references: Ref 42 (client 9/10, design/ref-42-study), Ref 43, Ref 27, Ref 29, Ref 30 (design/references.md).
- M7 published guides: visual hierarchy in motion (artofstyleframe.com): secondary elements -20-30 % contrast, about -15 % saturation, 4-8 px defocus.
Limits, said plainly: Instagram and YouTube video does not play in this container or the cloud browser (proxy and "Video unavailable"), so motion was
read from Dribbble's own players and our lab-measured references. Closing it: section 4, T6.

## 2. What the best pieces do that our reels do not (the gaps)
| # | Technique seen | Where | Our reels until today |
|---|---|---|---|
| G1 | The hero is the LIGHT of its world: its colour lands on the ground and on the facing edge of every neighbour; when it acts, light runs outward and the world lights up in turn | M1 traces, M4 tiles, M3 | each object lit on its own (PF rim from a fixed key, PS act light per object): side elements look pasted on a ground |
| G2 | Side elements form ONE system with the hero: linked by thin lines, the same family repeated in a phased rhythm, each with a job | M4, M2, M1 | PB.world drifts generic tiles; the client: "non-hero elements doing the same job" (open-items 63) |
| G3 | ONE hot colour (the hero, a gradient with bloom); everything else neutral glass with a 1 px top hairline and a clear value range | M4, M1 | several saturated accents compete; "dial down colour" read as desaturate-all (79) |
| G4 | Form light: a gradient across every form (light side to shadow side), a bright bevel edge, contact shadows | M2, M1 | flat card bodies with one hairline |
| G5 | Depth by atmosphere: far things lose contrast and saturation and soften; the ground falls off into a vignette | M1, M7 | world tiles only dimmed |
| G6 | The light FOLLOWS the cause: an edge brightens where the pointer or token is | M3 | rims fixed to the key side |
| G7 | Code and settings ACT on the object (the token leaves the line and does the thing) | Ref 30, Ref 42 | "the code is a flat thing lying there" (client 17 Dec) |
| G8 | Section changes by light (a sweep or reveal across the hero), not by a slide | M4, Ref 42 | dissolves and slides |
| G9 | Layout differs reel to reel (hero zone, grid, framing), the grammar stays | M4 vs M2 vs M1 | the same frame plan in most reels ("each reel looks almost the same") |

## 3. The ranked kit pieces (the 06:00 morning audit builds the next one each day; 09:00 until 21 Dec)
Ranked by how much of the client's 17 Dec list each one fixes on screen ("colour combination, edge polishing, glow on the edges, defining the world,
moving the world, non-hero elements"), then by cost. Each lands ON by default (starter head + kit-upgrades.json), with a test and a before/after clip.
| Rank | Piece | Fixes | Status |
|---|---|---|---|
| K0 | **Repeat faults first (client 18 Dec, design/archive/core.md principle 9)**: faults that cost points on reel after reel are fixed ONCE in the kit before any new piece: (a) the kit's automatic sound (scripts/kit/kitsound.js PS) puts hits ~+8 dB over the bed (glass-door N14 did not move when the scene's cue gains dropped to x0.55): measure PS levels on the next draft with ear.py and pull the auto hit gains so N14 sits at or under +6.5 dB; (b) doubled edges and ghosts on moving cards (edge light + class shadow stacking, 80 and glass-door); (c) one-frame flickers on hand-overs. Each fix is judged at full speed (core 10): only what a viewer sees. | grade sheet So4, L7, M7 | (a) **SHIPPED 18 Dec** (turnaround thread, client yes): the +8 dB was the meter, not the hits: glass-door with every effect removed still read +8.7 dB (the voice under the cues), and the ceiling pushed 20 of 24 effects to its -12 dB floor (effects 27 dB under the voice). N14 and the ceiling now use what the effects add (ceiling.py STEMS, posts from 20 Dec): glass-door N14 +8.4 -> -14.7 dB (loudest hit +2.7), effects back to their designed -17 dB, the last-word masking flag gone; design/archive/turnaround-proof.md. (b, c) NEXT before K6; owner: motion designer. (d) **SHIPPED 22 Dec** (morning audit): the hero that idles while the room moves (fixed-faults F14, core review 21 Dec) is measured: scripts/qa/hero-idle.mjs, HERO IDLE / HERO STILL lines, draft-local fails it for posts from 23 Dec |
| K1 | **Scene light** (scripts/kit/light.js, PX): catch light on every side object's edge facing the hero, falling off with distance; a wave of light on every landing and key word that lights the cast in order of distance; follows a finger or token with PX.follow | G1, G6 (part), edge polish, glow, world, non-hero | **SHIPPED 17 Dec**: ON in every new scene (all 3 channels), test scripts/qa/light-kit-test.mjs, before/after on 80-anchor-flip: /mnt/project-files/kit-upgrades/K1-scene-light-before-after.mp4 |
| K2 | **Code that acts** (scripts/kit/codeact.js, PT): PT.act(line, { at, target }): the line lights, its token lifts, flies a visible arc to the object it names and pins there as a tag (or melts in); the line dims when the next leads; each landing sends a scene-light wave and a tick/pop; PT.lines reports a line that types and sits | G7, open-items 63 | **SHIPPED 17 Dec**: in every new scene's head (one call per line), test scripts/qa/codeact-kit-test.mjs, before/after on 79-aspect: /mnt/project-files/kit-upgrades/K2-code-acts-before-after.mp4 |
| K3 | **Colour design + edge polish** (scripts/kit/colour.js, PC): reference-backed colour sets (Ref 42 indigo-ember, Ref 40 graphite-cobalt, Ref 41 teal-gold + PC.golden(main), light-studio magenta, market M1 onyx-amber), data-pc roles painted every frame, the look kit's ground and colour story take the set; hero edge polish (specular line, rim, inner shade, tinted contact shadow, own glow, light pool on the ground); PX takes the set's accent; design/colour-ledger.json + check 5d refuse a repeat of the channel's last 3 reels | client 17 Dec on 80-anchor-flip ("same feel across all our reels", "edge polishing doesn't feel like it"), G3, G4 | SHIPPED 17 Dec (moved up by the client) |
| K3b | **Size order** (PX.sizes in light.js): side objects held under .45 of the hero's on-screen area; flagged per object with the time | client 17 Dec ("background objects are almost same size as hero object") | SHIPPED 17 Dec (measure); draft-report wiring next |
| K3c | **Cast roles** (PC.cast): side objects as a system around the hero (role presets, phased rhythm), storyboard `Roles:` line maps to presets, role ledger | G2, open-items 63 | next (18 Dec audit) |
| K11 | **VFX hero draw (client 18 Dec 12:06 IST, design/archive/core.md principle 4)**: PB.vfxDraw(el, at, { trace, fill, sweep }) in beats.js on top of PB.draw: a light pen traces the hero's SVG outline / key edges (stroke-dashoffset, bright tip = the one brightest spot, kit sound 'draw' swish), the material fills behind the trace (mask following the pen), one specular sweep, settle with contact shadow + bloom that K1 scene light passes to the world; context dims to ~85 %, never hidden. Until it ships, scenes hand-wire the same steps (allowed: storyboard-first 7b "hand wiring only for an effect it cannot make"). Test + before/after clip. | G3, G4, client VFX ask | **SHIPPED 19 Dec** (morning audit): scripts/kit/vfxdraw.js, `PV.draw(hero, at, { from })` (trace 0.55 s with a lit tip and a soft glow line round an HTML hero's box plus its own SVG key edges, fill from the key side behind the pen, one specular sweep, settle 1.03 -> 1 with a bloom and a PX wave, context dims to 0.85); reports a draw before 1.5 s, a trace outside 0.4-0.7 s and two draws at once; `PV.cues()` for its swish + spark. Block required in new scenes (kit-upgrades.json K11; the call is the board's choice, core 4). Test scripts/qa/vfxdraw-kit-test.mjs. Before/after: /mnt/project-files/kit-upgrades/K11-vfx-draw-before-after.mp4. In-flight scenes (81, skydive, fuel-arrow, airplane-lock and older) not retrofitted. Owner: motion designer |
| K4 | **Form light** (scripts/kit/form.js, PO): every hero, panel and card is lit as a form from ONE key side: a light-to-shade sheet under its content and a key-side bevel (light on the facing edges, shade on the far ones); finds the scene's data-hero and its rounded cards by itself; contact shadow and hero glow stay with K3 | G4, G3 | **SHIPPED 20 Dec**: ON in every new scene (starter head, required in kit-upgrades.json), test scripts/qa/form-kit-test.mjs, clip /mnt/project-files/kit-upgrades/K4-form-light-before-after.mp4 |
| K15 | **Rewind opening** (scripts/kit/rewind.js, PW; morning audit 23 Dec): PW.rewind(stage, at) shows the fixed result first, then the screen runs backwards 0.55 s (desaturate, lift, tracking lines, "rewind" chip, kit sound rewind) and the scene swaps to the fault at R.mid; reports rewinds before 0.8 s / after 1.8 s / outside 0.35-0.8 s / twice. Optional (not in kit-upgrades.json): for the trial ladder exp 6 test of the web opening (skip 58-69 % on 84-87). Test rewind-kit-test; clip /mnt/project-files/kit-upgrades/K15-rewind/ | web 3 s skip | SHIPPED 23 Dec |
| K5 | **Atmosphere**: three depth planes, far plane -25 % contrast, -15-30 % saturation, 4-8 px soften; ground vignette; parallax tied to camera moves | G5, moving world | 21 Dec |
| K6 | **World reacts**: world paths (traces, grid lines) carry the hero's light outward on landings | G1, moving world | 22 Dec |
| K7 | **Colour budget audit** (partly covered by K3 sets): one hot hue + problem accent + fix accent, cast neutral; measured in the PK audit; palette family rotates from approved looks | G3 | 23 Dec |
| K8 | **Light reveals**: a section change by a light sweep across the hero | G8 | 24 Dec |
| K9 | **Auto follow light**: PX.follow wired to taps and PB travel tokens with no scene code | G6 | 26 Dec |
| K10 | **Layout rotation**: 6 frame plans (hero zone, grid) rotated per channel like design/kit-styles.json, checked against the last 3 reels | G9 | 27 Dec |
After K10 the audit re-studies the market (section 1 sources + new ones) and re-ranks; the list never runs dry.

## 4. Tools and skills (ranked with the pieces; client 17 Dec: "explore certain skills ... make it part of the studio design")
| Rank | Tool | What it adds | Cost / who acts |
|---|---|---|---|
| T1 | HyperFrames (in use since 16 Dec; design/hyperframes.md) | motion tests and samples before a build | in use |
| T2 | Anthropic "Design" plugin (design-critique skill) | a second, independent design critique next to our critic on every look board | free; the client installs it from the plugin directory |
| T3 | Codesign (IMG.LY plugin: animate, judge, video export, local) | an outside design engine and a "judge" to cross-check our grade | free, community plugin; one test sample first |
| T4 | posts.design (plugin) | breakdowns of launch videos from 1,000+ brands: a ready real-world benchmark library for the market cap | account needed; free 100 credits, breakdowns need a paid plan: a money ask |
| T5 | frontend-design and canvas-design skills (already here) | look sheets and style frames with a stated design direction | in use from today in the art-director stage |
| T6 | Video access for the study | YouTube / Instagram do not play here | the client either adds 1-2 top reels a week to app References (works today) or allows the video hosts in the environment |
| T7 | Connector search | finding MCP connectors (Figma, Lottie, stock sound) | the client turns on "connector suggestions" in Claude settings; until then we cannot search the registry |

## 5. Who answers for what (ground rules 9)
| Owner | Must do, every time | Checked by | If missed |
|---|---|---|---|
| Day-ahead builds (11:00 IST; evening builds until 18 Dec) | start from the starter head (every required piece ON), write `Kit pieces:` on the storyboard with each piece and what it does in THIS reel | npm run check (missing piece = fail); critic reads the line | the board fails; the miss goes in the handoff log under the build's name |
| Morning audit 06:00 (09:00 until 21 Dec) | ships ONE piece (merged by 10:30) from section 3 (code, test, starter line, kit-upgrades.json, a before/after clip in /mnt/project-files/kit-upgrades/), adds 2 market pieces to the library | the owner chat reads the clip before telling the client | a day without a shipped piece is reported to the client as a miss, with the reason |
| Critic | grades every layer against the card AND two market pieces (design/archive/critic.md "Market cap"); names the kit piece a gap needs | the owner chat checks the strip exists | a grade without its market strip counts for nothing |
| Owner chat | tells the client each day which piece shipped and shows the clip | the client | the client is never the one who finds a missing upgrade |
A kit piece that misbehaves in a reel is fixed in the kit and put back (ground rules 8), never switched off to pass.

## 6. Log
- 17 Dec 2026 ~12:15 IST: critic "First look" (full-size and phone-size whole-frame pass before any score: clutter, ghosting, ground rings, colour clash, noise, first feel; any yes keeps a draft under 40), from cart-button #6 (38/50 by the critic, visually bad to the client). Starter head: PB.world only with a job on the board, at most 8 quiet pieces; side objects = the 2-4 named cast pieces. K3 cast roles builds on this.
- 17 Dec 2026: study (section 1-2), list (section 3), tools (section 4); K1 scene light and K2 code that acts shipped and required for new scenes; ground rules 9 and 11, critic "Market cap".
- 17 Dec ~12:45 IST: full-size look gate (ground rules 12, scripts/qa/fullsize.mjs) and design/archive/studio-gaps.md; the earlier same-day starter note that cut the world down was wrong (it reversed the client's direction) and now reads: keep the living world, fix its execution.
- 17 Dec ~13:20 IST: K3 colour design + edge polish (PC) and K3b size order shipped, client's order ("colour and edge aspects covered for all reels including this so we finish that first"). PX rest light .42 -> .55, ring 4 -> 5 px. Tried on 80-anchor-flip at full size: /mnt/project-files/kit-upgrades/K3-colour-sets-anchor-flip-3s.jpg and -17s.jpg (before | r41-teal-gold | m1-onyx-amber | r40-graphite-cobalt). Light-studio set is for new builds only (an in-flight scene's hard-coded white captions vanish on it); r42 repeats 80's own feel.
- 17 Dec ~14:25 IST: outside-tool POCs recorded in design/tool-pocs.json for the app (client: the plugin call is ours, in moderation; show what was tried and how it helps). Today's trial: frontend-design skill tells audit -> critic First look item 7 TEMPLATE TELLS. Design plugin / Codesign: blocked on an install only the owner can do; not asked again.
- 19 Dec 09:25 IST (morning audit, kit piece of the day): K11 VFX hero draw shipped (PV, scripts/kit/vfxdraw.js), ON in the starter head and required for new scenes from the 11:00 builds. Picked over K0 (b, c) because the client asked for it by name on 18 Dec and every hand-wired draw was costing build time; K0 (b, c) stays next (judged at full speed only, core 10). Kit sound untouched (scenes keep their copies): a scene adds PV.cues() to its hand cues.
- 19 Dec 09:40 IST (client 09:23 IST: "drop in and draw both can be used with a bit more liveliness and better flow"): PV.draw now rises into its spot during the fill, lands on a damped spring (0.96 -> ~1.01 -> 1) with the sweep overlapping the fill, then breathes (0.6 %, 2.6 s); new PV.drop(el, at, { from }) for side pieces: fall with a tilt, 2-frame squash, spring, bloom, PX wave, neighbours bump 3 px; PV.cues adds air + snap per drop. Clip /mnt/project-files/kit-upgrades/K11b-lively-draw-and-drop.mp4.
- 20 Dec ~09:15 IST (morning audit, kit piece of the day): K4 form light shipped (PO, scripts/kit/form.js), ON in the starter head and required for new scenes from the 11:00 builds; nothing to call (PO.key only when the light comes from another side). Tried on 82-signpad (copy, not committed): 7 forms lit (card, pad, Confirm, chips, ship strip), PALETTE MATCH still PASS, text unchanged. Lessons: builders mark data-pc only on the ground, so the piece also takes data-hero and finds rounded cards itself; a contact-shadow ellipse is a rounded gradient box (skip radial gradients, blur and shadow/glow names); scenes style their own <i> children ('#ship i'), so a kit node must be its own element (<po-form>) with every box property inline. Also fixed: scripts/starter.mjs did not parse since 19 Dec 12:46 IST (an unescaped quote in the K11 note, PR 4031): npm run check now runs node --check on it.
- 20 Dec 2026 (craft review thread; client 11:07-11:12 IST: hero UI "like an unformatted document", fixes regress reel to reel): K12 clean UI, scripts/kit/ui.js (PU): the colour-study proof pages' UI grammar as one kit (Inter type scale 76/56/48/40/36, pu-card, pu-bar/pu-addr, pu-input, pu-btn, pu-device, pu-line, PU.stack on one left edge and the 8 px rhythm) plus PU.audit, the probe for every fixed fault (design/archive/fixed-faults.md F1-F13). Starter block /*ui:begin*/ + PU.install(), kit-inline entry, required in kit-upgrades.json (scenes built before listed). scripts/qa/ui-clean.mjs; draft-local fails UI CLEAN for posts from 22 Dec; draft-grade refuses 40+ on a FAIL (grade sheet "UI finish floor"). Test scripts/qa/ui-kit-test.mjs. Draft started by the 09:00 audit, finished by the craft review thread.

- 22 Dec 2026 ~08:30 IST (morning audit, kit piece of the day; audit moved to 06:00 from Wed 23 by the client): K0 (d) HERO IDLE, scripts/qa/hero-idle.mjs + hero-idle-test.mjs, in draft-local (step 3d; a FAIL fails LOCAL DRAFT for posts from 23 Dec). The scene is stepped every 0.1 s; the hero box is the box round every visible [data-hero]; a step moves when the box moves 2 px+, its picture changes by a mean of 3/255+ or 2 %+ of its pixels change by 24+. Calibrated on 8 recent scenes: idle life (breathe, dust, caret) reads 0.3-2.5, real actions 5-40. Fails 86-jumptop 15.6-19.3 s (the steps open, then 3.7 s of thin PR.mark lines only while the voice says "Links go places. Buttons do things."); passes 84, 87, safari-dark d3, photoshop, 5g-auto, vending, hydroplane. Picked over K5/K6 because it is a repeat fault the client named twice (19 Dec "keep the motion", 20 Dec "doesn't do much") and the core review asked for it on 21 Dec; it shows in the reels as hero actions the builders must add, not as a new effect. Before/after: /mnt/project-files/kit-upgrades/K0d-hero-idle/.
- 23 Dec 2026 ~07:45 IST (morning audit): K15 REWIND OPENING, scripts/kit/rewind.js (PW.rewind, own file and markers, so no inlined scene changes; starter carries the empty block + install). At ~06:30 the audit first skipped the piece (finish work shows no link to reach) and asked the client to pause the daily piece until 5 Jan; he chose to keep one a day (07:33 IST), so the piece shipped is the one that serves a judged number: the Fri 25 trial (ladder exp 6) uses it to test the web opening. Not a finish piece; not required.

## K13 in-place fix (20 Dec 2026, Ref 49; client 12:29 IST: "do it right away")
scripts/kit/restyle.js (PR), markers /*restyle:begin*/ ... /*restyle:end*/, in the starter after the clean UI (K12). PR.restyle(el, at, { to: { size, weight,
color, bg, opacity, x, y, tracking }, d, ease }) changes a hero piece in place on its spoken word (chains in time order, pure in t, rebuild-safe);
PR.stack(els, { x, top, width, gap }) reflows a column every frame as pieces grow; PR.mark(part, at, { label, side, gap }) draws a dashed teacher mark
with a small italic label (measured at its own time, labels never overlap); PR.cues() ticks and touches; PR.problems() reports early, fast (<0.25 s),
slow (>0.8 s) and crowded (>2 at once) changes and marks under 0.25 s apart. Test scripts/qa/restyle-kit-test.mjs (npm run check). Not in
kit-upgrades.json "required" yet (in-flight Mon 21 builds started before it); the posting plan 7 recipe asks for it from the 21 Dec builds; the Monday
audit makes it required. Demo (house look web ink + vermilion, invented "Nimbus Buds"): /mnt/project-files/kit-upgrades/K13-in-place-fix/.
REQUIRED from 21 Dec (Monday audit; kit-upgrades.json K13, before-list = every scene without the block). K13b (21 Dec): PR.mark keeps its label inside
the frame: a side with no room (a near-full-width part) flips to the other side, then above, then below, clamps to a 40 px margin and warns in
PR.problems(). Re-inlined 84-growbox, 85-jumpbar, c3-vending-tags, tech-photoshop-ai-off (already rendered; no picture change to their posts).
Before/after: /mnt/project-files/kit-upgrades/K13-in-place-fix/K13b-before-after.jpg.

## K14 real parts + FRAME checks + web starter from the bar (20 Dec 2026 evening; client 15:27 IST: "whether I look at it or not, kit should advance to provide that constant experience")
Every BAR: BELOW finding of 20 Dec becomes a default, not a review note. scripts/kit/parts.js (PP), markers /*parts:begin*/ ... /*parts:end*/, in the
starter after the in-place fix: PP.keyboard(screen, { theme, bottom }) a real keyboard (31 labelled keys, PP.press per letter), PP.status(device) status
bar + home indicator, PP.fault(el, wordTime, { color, label, until }) a designed fault (two decaying shakes, a ring in the hot colour, a small label pill
on the top-right edge) instead of glitch slices or ghost copies, PP.pin(pill, card, { corner }) a pill inside its card; PP.cues(); rebuild-safe.
REQUIRED for new scenes (design/kit-upgrades.json K14; every scene that existed on 20 Dec is under before). ui-clean adds FRAME GHOST / OVERLAP / FAINT
(scripts/qa/frame-probe.js; fixed-faults F19-F21), so draft-local fails them where it fails UI CLEAN. scripts/starter.mjs web now copies the web BAR reel
82-signpad (hook, one big hero card at 38 % of the frame, code-card ending, keep frame) with the hero UI in Inter and every kit block (--gold46 keeps the
old gold). Tech and Turns Out starters stay on their golds until a bar reel of theirs is built on the current kit (skydive-mac is provisional,
parking-signs predates K12): the morning audit moves them when one is. Test scripts/qa/parts-kit-test.mjs (npm run check).

## K16 November web starter (24 Dec 2026, morning audit)
The two reels that went back to the November question opening kept more viewers in the first 3 s (88-pinchzoom 48 % skipped, 92-textjump 43 %) than the four on the fixed title
(58-69 %), but the starter still copied the fixed-title page, so every builder rebuilt the opening by hand from an old reel. `node scripts/starter.mjs web <slug> --nov [--trial]`
now writes the scene from scripts/kit/nov-starter.html (question lit word by word, small card already broken, card rises) and its config. Two deck kinds (`var DECK = 'number'` or
`'split'`) so reels in a row need not look the same. Topic parts are marked CHANGE:. Also repaired: design/kit-styles.json held objects in its rotation, so the starter printed
"[object Object]" as the motion style. Test scripts/qa/nov-starter-test.mjs (npm run check). It is a starting page, not a required look. Before/after: project files
kit-upgrades/K16-nov-starter/.

## K17 slow-motion starter (26 Dec 2026, morning audit)
Web's four "three small motions, slowed down" reels (30-alive, 31-menus, 32-waiting, 40-expensive; 8-18 Nov) are its most sent: 7.2 sends and 26 saves per 1,000 reached (median) against 2.2 and 15 for the
other November reels and 0.8 and 12 in December. The format stopped on 18 Nov. `node scripts/starter.mjs web <slug> --slowmo [--trial] [--world jade|saffron|berry]` writes one again from
scripts/explainer/starterdetails.html, changed where the old page fell short of what we know now: the whole question is readable at frame 0 (it showed one word); the opening plays the same component twice, one
snapping and one eased, so the fault is in the picture with the words covered; the code is 16 px instead of 14; a plain dark look, real recorded sounds, the slower voice. Test scripts/qa/slowmo-starter-test.mjs
(all 11 components; npm run check). A starting page, not a required look. Sample: project files kit-upgrades/K17-slowmo-starter/ (its captions run early: no real voice in it).

## K18 rewind opening in the November starter (27 Dec 2026, morning audit)
97-toggle (trial, 26 Dec) opened on the finished result for about a second, rewound, then showed the fault: 25 % left in the first 3 s and people watched 65 % of it, against 34-37 % and 42-47 % on the other
previous-style web reels of 25-26 Dec. That opening was hand-built. `node scripts/starter.mjs web <slug> --nov --rewind [--trial]` now writes it: fixed page 0-1.1 s, rewind until 1.65 s, first fault at about 2 s.
In an existing copy it is one word, `var OPEN = 'rewind'`. Test in scripts/qa/nov-starter-test.mjs (npm run check). One reel is not proof: the toggle topic may carry some of it, so the second reel decides.
Stills: project files kit-upgrades/K18-rewind-starter/.

## K19 one big part (28 Dec 2026, morning audit)
The two web reels people stayed with longest (95-spinwobble 66 % watched, 97-toggle 65 %; the other previous-style web reels of 24-27 Dec 36-46 %) show ONE part that keeps making the same move from frame 0 until
the rule is in, and then makes it right. The bulb (109) stops being broken at 3 s and turns into a star and a ring; the timer (93) sits in a full card. `node scripts/starter.mjs web <slug> --nov --one [--rewind] [--trial]`
writes that page: one part fills a tall card, no second card until the code comes, the fault back every ~2.3 s. Example inside: a clock hand that swings back all the way when it passes 12.
Files scripts/kit/nov-one.html (the part) + nov-one.mjs (puts it into nov-starter.html). Test in scripts/qa/nov-starter-test.mjs. Two reels are a hint: the clock trial is the test. Stills: project files kit-upgrades/K19-one-big-part/.

## K20 the follow line can't be cut off (29 Dec 2026, morning audit)
A film ends where its sound ends (the finish step uses ffmpeg -shortest), but the follow line was placed against the config's "dur". On 113-typecut (28 Dec) the config was a second too long, the line was cut and the
film had to be rendered again. scripts/showreel/seek.mjs now places it against the real end (scripts/showreel/length.mjs) and prints a LENGTH line with the right number when config and scene differ by more than
0.15 s, in both directions. Nothing for a builder to call; films whose lengths agree are drawn exactly as before. Test scripts/qa/film-length-test.mjs (npm run check) runs the real capture on a 3 s page.

## Market library, 29 Dec 2026 (Tech): what other channels' own viewers pick
5,917 Shorts of 176 other tech channels (YouTube, collected 27 Dec): each title compared with the same channel's other Shorts. "X vs Y" titles did better in 40 of 48 channels (chance alone gives about 28), typically 1.4 times
the channel's usual views; "is it worth it" titles did not differ from the rest (14 of 23), nor did question marks; AI titles did worse in 24 of 35. Views only: it says nothing about saves or sends, and it is YouTube.

## K21 subtitles that would grow a third row (30 Dec 2026, morning audit)
A subtitle that nearly fills its rows fits on our machine and wraps once more in the cloud render (29 Dec), onto the object below it. `node scripts/qa/caption-room.mjs <config.json>` reads every subtitle every 0.25 s and
names the ones that would need a third row with 5 % less width; draft-local prints it, never blocking. Same day, two small faults: a config that says 1.0 in voice.speeds or voice.gap now finds its cloud voice (it was lost
because the cloud reads 1.0 as 1), and the morning log no longer reports a stand-in film as two reels in one slot. Test scripts/qa/caption-room-test.mjs (npm run check).
