# Turns Out: true stories (owner, 31 Oct 2026; planned as "Channel 3")

**Promise: "The true story behind something everyone knows."** A 25-35 s narrated reel that takes something the whole world recognises
(a landmark, the sky, a calendar, an invention, an animal) and tells the true, surprising story behind it.

> **20 Nov 2026: read design/c3-plan.md first** (restart plan: myth topics, one frozen 15-20 s format, keep-or-stop checkpoints); it overrides c3-strategy.md and this file where they differ.

> **18 Nov 2026 (history): design/archive/c3-strategy.md** (why new reels get no reach, the 3-a-week plan, the next 6 topics, the weekly experiments). It overrides older sections here where they differ.

## The account (owner, 31 Oct 2026)
| | |
|---|---|
| Name | **Turns Out** |
| Username | **@itturns.out** |
| Bio | True stories behind things everyone knows. Sources in the comments. |
| Post window | 3 times a week, Mon, Wed, Fri, 21:00-22:00 IST (owner, 1 Nov 2026: while the channel is in 3D; was daily). Evening in Europe, morning to afternoon in the Americas |
| Logo | design/brand/accounts/turnsout-logo.svg, option M2 (see below) |

In code the channel keeps its internal id `c3`: scenes in scripts/channel3/, reels named `showreel-c3-<slug>`, `"channel": "c3"` in captions.json.

### Logo (owner chose M2, 31 Oct 2026)
**M2, "The turn"**: an amber arrow turning three quarters round a dark ring (the @techin20sec dial's sibling), with TURNS in white and OUT
in amber set large inside, in Unbounded on the same dark ink. It matches the family of the other two logos (one object, heavy Unbounded
type, one bright accent on ink), the arrow says "turns", and the name stays readable as a 110 px avatar. The owner asked for no question
mark in it. Source: design/brand/accounts/turnsout-logo.svg (+ 1080 PNG and 320 PNG; the app serves templates/channels/turnsout-logo.png).

Every option drawn on the way is in design/channel3-logo-options/: A-C (first round: turned page, the question that turns, lens), D-K
(premium serif round: masthead, serif question, coin, monogram, seal, lowercase, page turn, light masthead), L, M1, N (family round:
story book, the turn with "!", folded card). The owner found the first round not premium; the family round was preferred so the three
accounts read as siblings.

## Audience and topics
- Global: a topic must be recognisable on every continent. Over any week, the reels cover at least 4 continents.
- General knowledge: countries, people, science, history, nature, inventions. True, checked, non-controversial.
- Simple English (short sentences, no idioms that do not travel). Metric first, imperial beside it on screen (300 m · 984 ft).
  Dates as "9 July 1522" or "JUL 1522" (no 7/9/1522).

## Never (check every topic against this list first)
- Religion; active wars and disputed borders; living politicians; "which country or people is better".
- India-sensitive history (design/safety.md 16a): Mughal succession, Aurangzeb, temple / mosque origins, Partition, caste, communal history,
  regional language disputes. Swap the topic.
- Health and diet claims; tragedies as entertainment.
- Anything an official body currently disputes.

## People
- Only historical figures who died 50 or more years ago; no living or recently dead people, no politicians in office, no religious figures.
- Drawn as friendly cartoon figures recognised by props and setting (Eiffel: top hat, white beard, the tower; Pigafetta: feathered cap,
  quill and diary), never caricatured faces. This is the owner-approved exception in CLAUDE.md, Copyright-safe, for this channel only.

## Facts
- Every claim on screen or in the voice is in two reliable sources (museums, official bodies, space agencies, encyclopedias,
  peer-reviewed work). Check that it is not a known myth; no apocryphal quotes.
- When sources disagree (the Victoria's crew count: 18, 21 or 22), leave the number out rather than pick one.
- A short source credit on the last 3 s ("SOURCES: ..."). The config's `"sources"` list (title + https URL, 2 or more;
  `npm run check` fails without it) is shown on the reel in the app with **Copy as comment**: one ready-to-paste comment listing them.
- Write the checked facts and their sources in the scene's header comment.

## What works (from our reels; the craft bar is design/webin20sec.md)
- The hook question on screen and in the voice from frame 0; the cover shows it fully lit.
- Narrated in one natural take, full sentences with breaths, about 2.3-2.6 words/s overall; every spoken sentence on screen.
- A big change every ~3 s; one clear turning point; the payoff in the last 3 s.
- Real 3D, documentary look: see "Quality bar" below. No glow, no neon, no bloom.
- 25-35 s. Every frame a pure function of t (seeded randomness only).

## Quality bar (owner, 31 Oct 2026: replaces the "Premium rules"; real-time 3D from now on)

> **1 Nov 2026 (owner): 2.5D, continuous flow is the standard** (see "2.5D toolkit" below). The owner preferred the 2.5D Eiffel reel and posted it as the launch reel; the 3D version (showreel-c3-eiffel-saved) is hidden and real-time 3D is retired. Read the points below for 2.5D: one continuous camera instead of shots, illustrated figures instead of clay miniatures.
The three 2D pilots were hidden: flat shapes read as a school diagram, frames were mostly empty, a caption card stood empty, grain was
doubled. Polish cannot fix a cheap base style, so the channel moves to real-time 3D in the browser (three.js inlined into the scene,
scripts/channel3/three-inline.mjs). The bar, for a channel that tells true stories to a global audience with a documentary-explainer feel:
1. **Documentary still.** Every frame could be a still from a high-end documentary title sequence: real 3D, one motivated key light with
   soft shadows, believable materials (iron, stone, water, sky, paper), atmospheric haze for depth, gentle depth of field.
2. **Full frames.** Edge to edge: 3+ depth layers (foreground, subject, background), one focal point, no flat untextured area larger than
   about 15 % of the frame, no empty backgrounds.
3. **The camera always moves** (slow dolly, orbit, crane); cuts are motivated; a new shot every 2.5-3.5 s; flow from shot to shot (match
   cuts, the camera carries through), never pops or empty fades.
4. **Type.** One editorial serif for the hook and payoff (Playfair Display), one clean sans for captions (Inter); captions in one
   consistent lower third, at most 2 lines, never an empty caption box; dates and numbers as type set into the 3D space.
5. **One colour grade per reel** (warm golden hour, cool dawn, ...), no neon or glow; grain at most once and subtle (the render's grain 4, none in the scene).
6. **People**: stylised 3D miniature or clay figures recognised by props and setting, never caricatured faces (CLAUDE.md exception rules).
7. **Sound**: a score bed that lifts into the payoff; a clear voice; effects tied to on-screen motion.
8. **Frame 0 is cover quality**: the hook question over a finished, lit shot.
9. **The check before any render**: score every beat of the stills sheet against points 1-8; any failure is fixed first. Ask of each
   frame: "would this look at home on a premium documentary or museum channel watched worldwide?" If not, it is not ready.

### 3D craft notes (the first full 3D reel, scripts/channel3/eiffel-saved.html, 1 Nov 2026)
- One self-contained file: three.js r170 between `/*three:begin*/` and `/*three:end*/` (`node scripts/channel3/three-inline.mjs <scene> <three.module.min.js>`).
  Two canvases: the 3D layer (`#gl`) and a 2D layer over it (`#c`, 1080x1920) for the hook, captions, credit and payoff, drawn by the shared core.
- `window.seek(t)` sets camera, light and any motion from t, then renders: scene into a 4x MSAA half-float target, then one final pass
  (depth of field from the depth buffer, ACES tone, the grade, vignette). Renderer with `preserveDrawingBuffer: true` so frames capture.
- Headless Chromium renders it on SwiftShader (CPU WebGL; seek.mjs and stills.mjs launch it with the SwiftShader flags).
- The four fixes from the 3-second test (1 Nov): (1) the hook and payoff sit on open sky, with a soft dark grade behind them on the 2D layer;
  (2) the ground has detail (striped lawns in hedged panels, fine gravel, lamps, tree crowns shaded as one volume, Haussmann blocks with zinc
  mansard roofs and chimneys in a full ring round the tower), and shots are framed so no ground area dominates; (3) one low warm key from the
  back left (warm rim on the iron), a cool sky fill and hemisphere on the shadow side, a blue-to-amber sky, and haze that takes the sky's
  colour in each direction (a patched fog chunk: amber toward the sun, pale away from it; never brown); (4) one shot per sentence, cut in
  the breath before it, every shot a crane, dolly or orbit that is already moving at its first frame.
- Portrait frames are narrow (about 27 degrees across at a 46-degree vertical fov): place type and props within about 10 degrees of the
  camera's line, and check them in stills, not by eye in the code. Type faces the camera after the camera moves (not before).
- Type in 3D: a canvas texture on 9 stacked alpha-tested planes (the back ones dark bronze) reads as solid letters; no fog on type;
  dark type on a bright sky, light type on iron or city.
- Cost: render at 30 fps with no motion blur; the 3D layer at 1.4x (756x1344, upscaled; type stays at 2x); one shadow map for the whole reel
  (`shadowMap.autoUpdate = false`; nothing that casts a shadow moves); no environment map (it cost 0.7 s a frame); leaf clusters as
  icosahedra of detail 1; far city blocks at double size without chimneys; 20-tap depth of field.
- People and titles: superseded by the kit below (1 Nov, second pass).

### 3D toolkit (scripts/channel3/kit3d.js, owner 1 Nov 2026: shared parts for every 3D reel)
One file, copied into each scene between the kit markers (`node scripts/channel3/kit-inline.mjs <scene.html>`; npm run check fails on a
stale copy). In the scene: `var K = TOKIT(THREE, scene, { seed })`, then `K.tick(t)` in `seek` (wind). Built for the Eiffel reel's
review flaws; the sky and lost-day reels reuse it.
- **Figures** `K.figure({ coat, trousers, skin, hair, brows, beard, stache, hat: 'top'|'bowler'|'kepi'|'lady', dress, tunic, jacket,
  bun, parasol, phones, belt, buttons, facing, lod })`: clay-diorama miniatures about 1.75 m tall with a head of about 1/6 of the height;
  turned coats with folds in the geometry and a cloth bump, lapels and a shirt front laid on the curved chest, double-breasted buttons,
  a waist seam, collars and cuffs, mitt hands with a thumb; an egg head with a narrower jaw, skin-tone with warm cheeks (vertex colours),
  dark bead eyes, friendly brows, a nose, ears, a mouth, hair, a beard shell with sideburns and a moustache. Every clay material adds a
  little warm light in the shade and at the rim (a cheap subsurface look; `K.clay(colour, { r, m, sss, bump })`). `fig.userData.idle(t, k)`
  breathes, shifts weight and turns the head; arms are `userData.arms[i]` (shoulder, `.userData.elbow`, `.userData.hand`). `lod: 1` for
  crowds (no lapels, buttons, brows, ears, thumbs). Grey or salt-and-pepper beards, never pure white (a white beard plus a pale face read
  as a white plate). Show figures only in the shots that frame them (`visible` per shot): hundreds of small meshes cost about 0.5 s a frame.
- **Titles** `K.title(lines, widthM, o)` + `K.titleFade(group, k)`: cream type (9 stacked alpha-tested layers, dark bronze behind) on a
  thin dark plate (alpha 0.93, rounded, a fine amber rule inside the edge) that writes depth, so the depth of field keeps it sharp with
  its letters. No glow, no haze plane. Subtitles at least 150 px in the canvas (smaller ones vanish at phone size on small plates).
- **Trees** `K.tree(x, z, s, 'plane'|'round'|'far', hero)` then `K.forest()` once: a barked trunk (mottled plane-tree bark), three
  limbs with twigs, 11-13 lumpy leaf clusters (three shapes, welded and displaced icosahedra) in five greens, shaded as one crown
  (light side, shadow side, darker underneath and inside), leaf texture that fades with distance (no shimmer), a slight sway.
  `hero` (finer clusters) only for trees close to a camera; leaves are the biggest cost (keep under about 2M triangles).
- **City** `K.city({ near, mid, far, skip(x, z, f, isTree), avenues: [[x0, z0, x1, z1, width]], river: { z, w, bridges }, extra })`:
  Haussmann perimeter blocks round light courtyards; near blocks split into buildings of varied height, each with a zinc mansard (dormers
  and standing seams drawn in the shader) and chimney stacks with pots on its party walls; facades drawn in the shader at real scale (a
  shop floor, tall windows, iron balconies on the 2nd and 5th floors) fading to their average with distance; districts keep their own
  street angle; avenues cut through with plane trees down both sides; the river with quays, tree rows and bridges. Instanced and grouped
  by area so the camera skips what it cannot see; streets are grey paving (the scene's ground), parks lay their own gravel and lawns.
- Cost (Eiffel reel, 1 Nov): about 1.6-2 s a frame locally at 1080x1920 (the reel before the kit: 1.6 s); render it split in 2 parts.

### Photo stage (14 Nov 2026; rules-c3.md rule 0): real free photos are the hero of every Turns Out reel
Owner, 14 Nov: the drawn Niagara "did not look like Niagara"; "yes to free real images ... take those and work or animate your design around it".
In kit25d.js: `Kt.photos(list, base)` (a Promise: load and grade each photo once; list [{id, file?, grade: 'canvas filter'}]), `Kt.hasPhoto(id)`,
`Kt.photo(id, [u, v, z], {box, a, clip})` (cover-fitted, photo point u, v at the centre, zoom z), `Kt.photoPt(id, view, u, v)` (where a photo point
lands on screen), `Kt.kb(keys)` ([t, u, v, z] keys, eased, never stopping), `Kt.wipe(k, 'down'|'up', feather, draw)` (a soft-edged reveal of the next
photo), `Kt.pin(X, Y, k, col, t, r)` (a ring landing on a feature). Files: the config's "media" (Media workflow, R2 media/<name>/, pulled by the
Showreel render into scripts/channel3/media/<name>/; for local stills unzip the run's media-<name> artifact there). Keep the drawn world as the
fallback when the photo is not there. Sources: Wikimedia Commons PD / CC0 / CC BY, US Army Corps of Engineers, NASA, NOAA, Library of Congress
("no known restrictions"); never NC, ND, SA or editorial; no living people's faces.

### Story engine (14 Nov 2026, the default; rules-c3.md rule S): payoff picture first, one shot per beat, a mood each, camera moves
Rebuilt from the owner's reference kit (design/kits/echoes_kit.zip + echoes_history_prompt.md; techniques taken, nothing copied: its archival
"framed / full / stack" shots, film finish and fixed series outro are not used) the same way as the tech story look (PR #873).
Start: `node scripts/channel3/new25d.mjs <slug> "Payoff (6 words max)." "One question?" "Step fact." "Step fact." ["Step fact."] "Turns out, ..."`
(copies scripts/channel3/starterstory.html; checks the arc: 5-6 lines, line 2 the only question, the last starts "Turns out").
- Beats: payoff (frame 0 IS the "wait, what?" picture, the payoff line said over it, big on a plate in the low band) -> ONE question ->
  2-3 steps, one concrete sourced fact each, its big word landing on the spoken word -> the surprise worth saving -> the camera pulls back
  onto frame 0's view in the last 0.9 s (the loop). 20-24 s at about 2.5 words/s.
- Kit (kit25d.js, "story stage"): `Kt.shots(list, DUR)` (list of { at: A[i], beat, mood?, move?, focus: [x, y], draw(t, S) }; fills each
  shot's time, mood and move and declares window.TRANSITIONS / window.SHOTS); `Kt.stage(t)` draws the shot or the move between two;
  `Kt.photoWorld(name, id, t, S, o)` = the shot's real photo full-bleed on the far plane of a 4-plane world (photo, illustration `o.mid`,
  haze `o.near`, dust past the lens) through the shot's own drifting push (o.u, o.v the point held, o.z0 -> o.z1 the zoom, o.dir), with
  `o.on(t)` drawing on the photo itself in the shot's first-frame px; `Kt.photoAt(id, S, o, u, v)` = where a photo feature sits, for pins,
  rings and outlines; `Kt.big(t, text, t0, X, Y, o)` = a big word (64 px default, never under 44) on a solid plate of the moment's mood,
  o.sub a second line (30 px), o.pad room for a tally; `Kt.moodAt(t)`; `Kt.storyCues(Q)` = a low move under every camera move.
- Moods by beat (Kt.SMOODS): payoff ember, question dusk, steps ocean / jade / cobalt, surprise rose; each laid over its picture (tint in soft
  light, its shade in the corners, dark ramps under the big words and the captions), flowing during the move. Moves by order: push, match,
  pan, zoom-through (never a plain fade); set `move` or `focus` per shot where a dive or a match has a natural point.
- Frame use: the photo full-bleed (pick views where the subject fills the middle; zoom past any mount, border or handwriting; never a ring
  or mark on a face), big words in the top or low band clear of the subject, captions low (one dark card, bottom at y 763). No series
  badge, title strip, progress dots or credit plates: credits go in the caption's sources line.
- Sample: scripts/channel3/story-sample.html (hidden, stills only): radio saved the Eiffel Tower, five shots, all gates clean.

### Echoes engine (15 Nov 2026, the default from today; owner: "port the owner's kit as it is ... get past our engine if it's not helping")
The owner's kit (design/kits/echoes_kit.zip + echoes_history_prompt.md) brought in as the Turns Out engine, after the greek-colour reel held
one image for its whole run ("One image throughout a 40+ sec run?"). Files: scripts/echoes/engine.html (the kit's episode_tpl.html: shot
types, captions, film finish), scripts/echoes/build.mjs (the kit's build_ep.py + mk.sh: inlines the episode into one scene),
scripts/echoes/sound.py (the kit's sound_h.py: score, effects on every shot, its mix; effects play our recorded CC0 samples).
- The config (scripts/channel3/<slug>.json) carries `"engine": "echoes"` and an `"echoes"` block = the kit's episodes.py: title, 7 lines
  (each at most 22 words; line 1 is the payoff over the payoff picture, line 7 starts "Turns out," instead of the kit's fixed outro),
  keys (gold italic caption words), shots `{line, at: start | word | word#n, type: arch | ill, img: "a|b" (a fallback per shot), mode: framed |
  full, develop, stamp, stampRed, tone, glow}`; ill kinds: wall, dossier, counter, map (add a kind to ILL + animIll + sound.py for a new story).
  voice.text = the lines joined; `node scripts/echoes/build.mjs <config>` writes the scene. A new beat about every 2 s (16 Nov: 10-12 shots was too few).
- Images: 4-6 real archival images (>= 800 px where they exist), fetched by the Media workflow from a request in scripts/media/requests/
  (Wikimedia + Library of Congress; PD / CC0 / CC BY only, recorded per file; the MEDIA_JSON line goes into the config's "media").
- Colour per beat (web channel's input, 15 Nov): every shot has its own tone (framed: tinted blur; illustrated: its own palette), never all brown.
- 2.5D depth shot (owner, 15 Nov 2026, Mona Lisa: "use combination of 2.5D with such images to make it more available on the screen (as it
  seems to be centered mostly)"): `mode: "depth"` with `cut: [u0, v0, u1, v1]` (the subject, photo fractions: a feathered ellipse) and `cam: [[u, v,
  z], [u, v, z]]` (the photo point held at the anchor and the zoom, start and end; pan across a landscape photo, push into a portrait). The photo
  fills the frame on three planes: far (whole photo, cover-fitted, blurred, dimmed), mid (the cut-out sharp, coming forward 1.05 -> 1.13 and panning
  1.4x, a soft shadow under it), near (motes, 2.5x); `sat` calms a vivid painting. An illustrated card takes `bg: "<image id>"` (+ `bgPos`): that
  photo as a toned far plane drifting behind it. `grade` (a CSS filter, e.g. "contrast(1.6) brightness(.8)") deepens a bright print's
  pale sky: liberty-arm render 1 failed Output QA GRADE (37% washed frames) and FILL (28% under 0.80) on sepia skies, render 2 with it 1% / 11%. "framed" is retired for Turns Out (Output QA FILL fails a picture centred in the frame).
  Keep printed numbers on a photo (a police number) out of the camera's view: Output QA NUMBERS reads them.
- **Cover moment** (owner, 16 Nov 2026: "we should have that back so that people understand what is it about from profile grid, no add-on
  cover"): every Echoes reel opens with the title over the subject at frame 0 (kicker "TURNS OUT", `coverTitle` or `title`, at `coverY`,
  default 1000; `"cover": false` turns it off), inside the centre 3:4 of the frame (y 240-1680, what the profile grid shows); it holds 1.0 s
  and fades by 1.45 s, the first stamp types after it; window.COVER = 0. Output QA COVER reads the title at frame 0.
- **Layered elements** (owner, 16 Nov 2026, the Liberty arm reel: "elements are few and are spread ... more elements to show on screen as the
  storyline moves forward"; rules-c3.md rule 11: **Echoes: a new element at least every 2.5 s; no photo used twice**). A new visual beat on
  each phrase or key word, about every 2 s (18-24 beats), each photo used once (Output QA REUSE), and supporting elements that build up:
  `"hud": {years: [{line, at, y}], legs: [{line, at, from, to}], pulse: [{line, at, stop}]}` = a running year (top left; it changes on the
  spoken year, so the voice must say every year shown: Output QA NUMBERS) and a journey inset map (top right; stops paris / phila / ny in
  scripts/echoes/engine.html MAP, add a stop there for a new story; coasts only, no borders) whose route draws on its word; per shot
  `"adds": [{kind: tag | figure | clip | count, at, ...}]` = a label plate with an arrow to a point of the picture, a cut-out visitor for
  scale, a newspaper cutting (original text, never an invented quote or name), a counter that lands on the word that says its number; ill
  kinds `journey` (full-frame map: legs, pins, notes, draw = the legs already drawn) and `paper` (a newspaper page whose name lines print
  one by one). Screen px; keep them in the safe zone and clear of the captions (y 1300+). Each element is heard (scripts/echoes/sound.py).
  Output QA ELEMENTS fails a stretch over 3.0 s with nothing new on the final frames, or under 4 pictures in a 10 s window.
  `drawAt` (a journey card): the word its route starts drawing on. Leave margin: the real voice ran ~14% slower than the simulated one on the
  Liberty render 3 (41 s, not 36), which opened a 3.2 s gap and a 3-picture window the simulation passed; aim for 2.5 s / 5 pictures on the
  simulated frames, or rebuild word times from a render's PACE line (sentence starts and rates) and check again.
- Voice (owner, 15 Nov 2026: "use previous voice (from last engine not the new kit)"): af_heart, speed 1, a gap after each sentence (was the kit's
  bm_george, 45-50 s); about 35 s for 7 lines, `dur` = the preflight estimate + 4 s. The scene follows the real word
  times; the video ends 1.4 s after the last word (the sound's length; the mux is -shortest).
- Kept gates: voice fit (preflight), safe zone, text fit, subtitles, Output QA, review file (item 20 takes the finish and per-shot motion as
  evidence: the captions entry has "engine": "echoes"), design/safety.md incl. the India never-topics. Dropped for this engine: the 18-25 s
  length (rule 3), "no small furniture" (rule S: the kit's badge, title, diamonds and credit plates are its look), DEPTH planes (rule 5).
- Never the kit's Aurangzeb / Taj succession episode (India-sensitive).

### UI look (21 Nov 2026, the Turns Out default: the owner's reference reel style; design/references.md R-ref 21 Nov)
`"echoes": {"look": "ui", "steps": [{label, line, head: "STEP 01" | kicker, title}], ...}` and shots `{type: "ill", kind: "ui", art: "<UI id>", tone, opt,
crossAt}` in scripts/echoes/engine.html. Inter type, a labelled step bar with "STEP 0n" headers, big mid-frame word-by-word captions (3 words a chunk,
one orange key word), no grain / dust / leak, 0.3 s crossfades. Plates: a full-frame UI grid + one muted glow per shot (alternate bright and dark so
each shot reads as a new picture: Output QA ELEMENTS), glass cards (semi-transparent so the glow change shows), icon tiles (IC: hand-drawn SVG).
UI compositions: hero (orb + orbiting tiles), fan, lock, step (outlined number lands on its spoken word), found, zero, stat, timeline, flow,
stage, verdict. Every piece pops on its delay (data-d) and the delays go to the sound as pops. Set the config's "cover" inside the cover moment
(0.6 s) so GRADE reads the hero. First reel: showreel-c3-viking-steps.

### Sketch plates (20 Nov 2026; the first myth reel used them, removed 21 Nov for the UI look)
`{type: "ill", kind: "sketch", line, at, art: "<SK id>", tone, stamp, opt: {...}, crossAt: "<word>", xz: [x0, y0, x1, y1], drawn: true (frame 0 only)}`
in scripts/echoes/engine.html. A full-frame engraved plate: a calm colour per beat (tone, brightened and desaturated), coarse horizontal
engraving lines edge to edge (they keep Output QA FILL at ~98%), the drawing's lines draw on in ~0.5 s (pathLength 1), fills follow, a slow
push and parallax; `crossAt` draws a red cross over `xz` on its word. Drawings: SKH parts (horned, round, ghost, vekso, warrior, ship, waves,
plinth) and SK compositions (warrior, horned, ship, round, vekso, timeline, theatre, costume, stage, spot); a new myth adds its objects there.
People only as faceless silhouettes. Heard in scripts/echoes/sound.py (pen strokes, thud, a hit + drum on the cross). Word keys are normalised
(punctuation dropped): "2,900" is `at: "2900"`. Alternate light and dark tones so each new plate reads as a new picture (Output QA ELEMENTS).
First reel: showreel-c3-viking-horns (removed 21 Nov).

### 2.5D toolkit (scripts/channel3/kit25d.js, owner 1 Nov 2026: "2.5D, continuous flow", the lighter alternative to real-time 3D)
> **11 Nov 2026: depth, figure motion, ambient life** (owner, 8-9 Nov; rules-c3.md rule 11; mandatory item 20). `Kt.begin()` first in seek();
> `Kt.world(name, { air, haze, floor })` then `Kt.plane(cam, Z, { fg, clear })` per layer, far to near (the air between planes is laid for you);
> `Kt.contact(X, Y, w)` contact shadows, `Kt.lit(...)` shade for a clipped shape, `Kt.LIGHT` (upper left, one light for the journey);
> `Kt.act(keys)(t)` poses with anticipation, ease and settle ({ hit: 1 } = an impact), `Kt.figure(o, pose, t)` a jointed person (bends, crouches,
> reaches; breath and blink; its own contact shadow); `Kt.motes`, `Kt.cloth`, `Kt.flick` ambient life and `Kt.ambient(Q, kind, t0, t1, x)` its quiet
> cue ('dust', 'wind', 'cloth', 'torch', 'lamp'). qa.mjs prints `DEPTH <world>: n planes, parallax nn px, foreground yes`. Example: scripts/channel3/terracotta-colour.html.
Why: the 3D reel costs about 50 GitHub minutes, its people read as toys and its ten hard-cut shots hold the camera mostly still; flow,
not model detail, holds viewers. The 2.5D look: flat engraved layers (ink linework, cross-hatching, old paper, one amber accent, matte,
no glow) at real depths in front of ONE pinhole camera that never stops and never cuts. 2D canvas only: about 0.01-0.5 s a frame, parts 1.
Pilot: scripts/channel3/eiffel-flow.html (showreel-c3-eiffel-flow). The kit sits inside the scene's main script after the shared core
(it uses the core's helpers), between `/*kit25:begin*/` and `/*kit25:end*/`; `node scripts/channel3/kit-inline.mjs <scene.html>` copies
it in (the same command inlines kit3d.js), npm run check fails on a stale copy. In the scene: `var Kt = K25`.
- **Camera** `Kt.track([[t, x, y, cz, plane], ...])(t)` -> `{ x, y, z }`: metres, y up, looking along +Z. Between keys the distance to
  `plane` moves in log space and x, y follow 1/zoom, so a zoom from the tower (300 m) to a map (2,500 km) keeps its target in frame;
  every key keeps some speed (the camera never stops). Fly-throughs are real: put the next scene behind a plane and pass through a hole
  in it (the tower's arch). A match cut to another world: draw the new world inside a clip (the counter of the "0" in 1909, measured
  from the font at load) with its own track and `Kt.off(dx, dy)`, easing the offset to 0 as the hole covers the frame.
- **Layers** `Kt.use(cam, Z)` sets the canvas to metres at depth Z (returns px per metre, 0 when behind the camera); `Kt.proj(cam, X, Y, Z)`
  for things that span depths (wires, a floor in perspective); `Kt.vis()` is what is on screen; sort items far to near; fade an item
  as the camera reaches it (`(Z - cam.z - 3) / 10`). `Kt.ground(cam, col, line, paths, z0, z1)`: the y = 0 plane with rows fixed to it.
- **Engraving** `Kt.hatch(x0, y0, x1, y1, angle, px, col, lw)`: lines fixed to the layer at a power-of-two spacing, every other one fading
  as the zoom halves them, so they stay about `px` apart on screen at any zoom with no swimming or popping. Lattice and fine detail fade in
  by size on screen (the tower's diamonds subdivide as the camera closes in). `Kt.paperTex(seed)` once at load, laid over each frame
  with 'multiply' (fibres, mottling, specks, warm vignette; static, so it is paper, not a second grain; the render's grain 4 stays).
- **Scenery** `Kt.city(Z, seed, tone, { h, domes, dark })` an endless row of Paris blocks; `Kt.tree(x, h, seed, tone, ink)`.
  `Kt.ridge(seed, H, tone, ink, hatch, { deep, grass })` an endless engraved ridge (paler, bluer tones further back read as distance;
  `deep` fills a near meadow to the frame's bottom, `grass` inks blades along the crest: no flat ground). `Kt.wave(x0, y0, x1, y1, lam,
  amp, phase, col, lw)` a light wave as an engraved sine line that straightens once a wavelength is under ~8 px. `Kt.rings(..., r0)`
  takes a start radius (0.06 m: light scattering off a molecule) (added 2 Nov, the sky reel).
- **People** `Kt.person({ h, coat, trousers, skin, hair, beard, stache, hat: 'top'|'bowler'|'kepi'|'lady', dress, parasol, sit, arms: [[hx, hy],
  [hx, hy]], phones, buttons, chain, belt, long, detail })`: clean illustrated figures in metres (feet at 0, facing +x), hands placed by a
  two-bone reach, one eye dot and no other facial detail, recognised by props; scale them with the canvas (outlines stay in px).
- **Kinetic type** `Kt.roll(s, X, Y, size, font, col, k, knock)` (digits roll up into place), `Kt.label(...)` (spaced capitals wiped in),
  `Kt.stamp(lines, X, Y, rot, col, k)` (a rubber stamp that lands); key `k` to the word's spoken time (`WT(sentence, /word/)`), not the
  sentence's. Dark type on paper gets a paper `knock` outline; no glow. `Kt.rings(cam, X, Y, Z, t, t0, t1, every, col)`: radio rings
  that grow exp(3 x age) metres, so they keep spreading on screen through any zoom.
- Learned on the pilot's stills (1 Nov): a log of a negative distance (the camera past Z = 0) silently blanks the frame; outlines on a
  figure scaled 400x must use the canvas's real scale (`cs()`), not the layer's; a rolled number must not show its neighbours; long
  zooms over featureless land are empty, so pass them in about 0.4 s and keep a subject (rings, the tower glyph on Paris) on screen.
- Learned on its first render (1 Nov): a fix made in a scene's inlined kit copy is lost at the next `kit-inline.mjs`; fix the kit file.
  The empty caption card at a sentence change (also in the 3D render) is fixed in this scene's copy of the shared core: the new line fades
  in from 14 % of the change, not 36 % (0 empty frames by a frame-by-frame probe); carry it into the core of the next scene.

- **Starter** (3 Nov 2026): `node scripts/channel3/new25d.mjs <slug> "Hook?" "Sentence." ...` copies scripts/channel3/starter25d.html
  (the shared core, the kit, a STATION and a globe station with a fly-through, the dive onto a map and a route from A to B, hook, captions, kinetic type, credit, payoff and sound cues, all
  working) into a new scene with the story filled in, writes its config skeleton and inlines the kit. Draw the story's world into the
  stations (one subject per station, its own sky and ground), key the kinetic type to the spoken words, then qa --write. Learned on the
  60-minutes reel: a station's far ridges stand in front of the next station, so fade them out as the camera passes the subject; keep
  the subject's centre about 50 px below the frame centre (hook and kinetic type above, caption below); an exact zoom into fine detail
  is drawn in screen space with `deep()` (Kt.proj stops 5 cm from a plane).

- **Globe and map** (3 Nov 2026): `Kt.globe(R, { lon, lat }, { sea, land, ink, hi: { africa: col }, grid, shade })` draws a matte
  cut-paper globe on the current layer with { lon, lat } turned to the front (ease it to bring a region round); `Kt.gxy` gives a place's
  point on it. `Kt.map(m, o)` draws the same coastlines (Kt.LANDS: coarse on purpose, roughened by a seeded jitter) flat, with engraved
  water lines along every coast; with m = { lon, lat, k: R x pi / 180 } on the globe's plane it matches the globe's front, so the camera
  dives into the globe and lands on the map with no cut (the starter swaps them by the globe's size on screen, 900-1500 px).
  `Kt.bow(a, b, h)` + `Kt.route(pts, k, col)` draw a dashed course that grows with k (key k with the camera's own easing so the line
  leads it); `Kt.place(cam, X, Y, Z, name, k)` is a pin with its name on a tag that keeps its box inside the frame and fades once the pin
  leaves it. The starter uses all of them: hook on station 0, the globe turns place A to the front, the dive, the route from A to B, the payoff.

- **Journey** (8 Nov 2026, owner: "a JOURNEY, not a scene"; rules-c3.md rule 9; pilots scripts/channel3/sphinx-sand.html, opera-sphere.html):
  each world is one function `W(t)` that draws a whole frame with its own `Kt.track` camera (no text inside it). `Kt.paint(i, fn)` draws a world
  into off-screen buffer i (the core's context is swapped while fn runs); the transitions composite two buffers: `Kt.through(A, B, k, hole, c, s0)`
  (fly through a hole in A that A's own camera grows; s0 above 1 so B always covers the hole), `Kt.match(A, B, k, a, b)` (circle a in A onto circle b
  in B: make the two radii close), `Kt.page`, `Kt.fold`, `Kt.seam` (parallax pan: both cameras keep moving sideways), `Kt.print` (a world becomes a
  photograph). A dive is a clip at a moving cut-paper edge. Declare every one in window.TRANSITIONS. Learned on the pilots' stills: cameras for a
  landmark must hold the subject at 40-60 % of the frame width (a 70 m statue needs about 120 m of distance only for the final wide view); figures
  at 1.8 m need the camera within about 15 m to read; keep people above y 600 (the caption card); a world rendered at a frozen time (the photo) is
  painted once into its own buffer.

- **Pronunciation** (3 Nov 2026, the tea reel): a foreign or short word the voice may misread (te, thé, Tee) gets Kokoro markup in the
  config's voice text only, `[te](/tˈA/)` (misaki phonemes: A = the "ay" sound, I = "eye", O = "oh"); the scene keeps the plain word for
  the caption. qa.mjs compares the config with the markup read as its word, and `--write` keeps the markup. Read the voice check's
  "Heard" line for every foreign word after the render.
  A decimal (42.195) no longer splits a sentence (4 Nov 2026, the marathon reel): preflight.mjs, voice.py and voicecheck.py treat a dot
  before a digit as part of the sentence, and voicecheck hears "42.195" as "forty two point one nine five". Numbers are slow to say:
  a number-heavy script reads under 2 words/s, so keep the other sentences short.

- **Detail and stacking** (12 Nov 2026; owner: "more detailing and stacking ... with sound element enhancements, to avoid boring instances
  in the reel and make it tick, snap, click better"; rules-c3.md rule 9): every world builds up in small steps in front of the viewer.
  `Kt.beat(t, kind, x, y, size)` declares each small event once (at build time, with its screen point), `Kt.beatCues(Q)` gives each its
  matched sound on the element-detail bus, panned by x (pop / count = tick, stamp / label = snap, pin / toggle = click, stack / slide = a
  short paper slide and a tap on the landing, big = a soft thud with a tap, stroke = a short rustle, spark = a high tick; small high, large
  low). Drawing pieces: `Kt.stackOn` (a cut-paper piece dropping onto the pile: turned, 8 % large, a long soft shadow that tightens as it
  settles with a small overshoot), `Kt.rivet` (a head popping in with a thin ring), `Kt.sweep` (a paint stroke with bristles and a wet head),
  `Kt.tally` (a count without digits: one mark per item, fives crossed), `Kt.sparks` (dust or sparks off a landing), `Kt.lands`. qa.mjs
  prints "BUSY: longest quiet run n.n s": the beats are looked for on the drawn frames (a local change 3+ levels over the frame's median, so
  a camera drift does not count) and joined with the sound onsets; over 1.5 s, or under 80 % of the beats seen, fails. Matte: rings and
  sparkles are thin lines and dots, never glow. In a guess world the details stay neutral (cream rivets, a padlock) until the reveal.

## Pattern library (2D, retired with the pilots on 31 Oct 2026; kept for the story ideas, rebuilt in 3D)
Rotate patterns so the feed never shows the same look two days running. Each entry is a reusable recipe; a new pattern gets an entry here
before its first reel.

### 1. Storybook cut-out
Pilot: `scripts/channel3/eiffel-tower.html`, how the Eiffel Tower was nearly torn down.
- One shot per sentence. Each shot is a small paper theatre: 3-5 flat layers at depths 1.2-10 (sky, far set, subject, figures, foreground).
- Inside a shot the camera dollies forward a little (parallax: near layers move more). On the next sentence it pushes THROUGH the old
  stack (layers fly past and fade as one sheet) while the new stack already stands behind it: the signature cut.
- Figures are cut-outs with simple limb rigs (shoulder and elbow angles as functions of t): one prop identifies the person.
- Kinetic paper objects carry the numbers: hanging signs, scrolls that unroll, stamps that slam, counters that roll.
- Keep text within about 190 px of the centre on near layers: the dolly scales them by up to 1.3.
- Best for: history with people, inventions, "how X was saved / nearly lost".

### 2. One continuous zoom
Pilot: `scripts/channel3/blue-sky.html`, why the sky is blue but sunsets are red.
- One world, one camera, no cuts. The camera is (zoom, focus) keys interpolated in log zoom; the focus follows 1/zoom so a pull-out
  never swings past its target.
- Each sentence is a new scale (1x hill, 22x sunbeam strands, 160x molecules, 600x one molecule, back out to 1/26x the planet, back in).
- Details appear by scale (fade in over a zoom range), not by time, so the move itself reveals them.
- Things far away (the sun) sit on screen in their direction, kept inside the frame.
- Label small things with tags pinned to them on screen; label anything not to scale ("AIR LAYER DRAWN THICKER THAN IT IS").
- Best for: science and nature mechanisms that live at a different scale (light, cells, atoms, planets).

### 3. Living globe
Pilot: `scripts/channel3/lost-day.html`, the sailors who lost a day.
- A paper globe: hand-drawn coarse coastlines rasterised once into a land mask (coast and 30-degree grid lines precomputed), drawn per pixel
  in orthographic projection; lit by the key light with darker edges, deep ocean with paler shelves (a blurred land mask), a soft day/night edge only when the story needs the sun, a soft shadow on the paper.
- The camera follows the subject (centre longitude lags it), zooms in to a place for the turning point, spins for time passing.
- A small cartoon crew (ships, a caravan, a plane) inks the route as it goes; dates roll in a chip at the top; cards slam in for the
  turning point (diary against shore).
- Route waypoints are approximate: say so in the header comment, never on screen as exact.
- Per-pixel globe costs about 0.1-0.4 s a frame locally (the most at a 640 px close-up); keep its radius at or under ~640 px.
- Best for: geography, exploration, time zones, migrations, trade routes, "where in the world".

### Rotation (recommended)
Match the pattern to the subject, then rotate: Living globe, Storybook cut-out, One continuous zoom, repeat; never the same pattern on two
consecutive days, and no more than 3 of one pattern in a week. Spread continents across the week (at least 4).

## Making a reel
- Scene `scripts/channel3/<slug>.html` + config `<slug>.json` (name `showreel-c3-<slug>`, `"sources"`, caption with a comment prompt,
  6+ keywords, exactly 5 niche hashtags) and an entry in templates/showreels/captions.json (`"channel": "c3"`, `"concept"`:
  "Pattern N · name: topic", `"about"`).
- Start from the pilot of the same pattern. The shared core (story timing, voice, captions, hook, text probes, grain) is the block that
  starts "shared core of the Channel 3 scenes" (the Turns Out scenes); keep it identical across scenes.
- `story([[sentence, breath before it], ...])` sets one start time per sentence from the same estimate preflight uses (0.07 s a letter at
  speed 1, a digit as 4 letters) and window.VOICE; beats key off `A[i]` (sentence i's start).
- Before the one render: `node scripts/channel3/qa.mjs <config> --write` then clean, `node scripts/showreel/preflight.mjs <config>` says
  "fits", one stills sheet (`node scripts/showreel/stills.mjs <config> <out> 15`, or a comma list of times, one per beat) scored beat by beat
  against the Quality bar. Then the Showreel workflow (3D reels: "parts" 2, the capture split across two jobs).

## The three pilots (31 Oct 2026; premium pass and re-render the same day)
| Pattern | Topic | Length | Sources |
|---|---|---|---|
| Storybook cut-out | How the Eiffel Tower was nearly torn down (1889 fair, 20-year permit, army radio from 1903, Bizerte soon after (no year: sources say 1904-1907), saved 1910) | 34.4 s | Eiffel Tower official site (2 pages), History.com, Guinness World Records |
| One continuous zoom | Why the sky is blue but sunsets are red (scattering by nitrogen and oxygen, longer path at sunset) | 30.1 s | Met Office, NOAA NESDIS, NASA Space Place, Royal Museums Greenwich |
| Living globe | The sailors who lost a day (Pigafetta's Wednesday, Cape Verde's Thursday, July 1522; the date line) | 35 s | Linda Hall Library, Utrecht University (van Gent), National Geographic |

## 3D reels (from 1 Nov 2026)
| Reel | Topic | Length | Render |
|---|---|---|---|
| showreel-c3-eiffel-saved (scripts/channel3/eiffel-saved.html) | Why the Eiffel Tower was almost torn down: the pilot's facts and voice, ten 3D shots | 34.4 s | 30 fps, one job: 41 GitHub minutes (capture 38.5 min, about 2.2 s a frame; 1.3x the local time). Rendered and checked 1 Nov, posts Mon 2 Nov. Polish pass the same day (miniature figures, titles on a soft haze, a closer cover, Bizerte re-checked), re-rendered in place. Second pass the same day on the 3D toolkit (clay figures, matte title plates, real trees, a Haussmann city), re-rendered in place split in 2 parts |
| showreel-c3-eiffel-flow (scripts/channel3/eiffel-flow.html) | The same story, voice and sources in 2.5D (engraved layers, one continuous camera, no cuts), made 1 Nov to compare with the 3D version for that night's post | 34.4 s | 30 fps, parts 1 (2D canvas) |
| showreel-c3-blue-flow (scripts/channel3/blue-flow.html) | Why is the sky blue, and not violet? (scattering; the turn: less violet in sunlight, eyes see blue better) | 31.3 s | 30 fps, parts 1. Made 2 Nov for that night; the cost test for going daily |
| showreel-c3-liberty-green (scripts/channel3/liberty-green.html) | Why is the Statue of Liberty green? (copper-brown in 1886, green in about 20 years, the 1906 paint plan dropped after protests, the patina protects the copper) | 33.3 s | 30 fps, parts 1. Made 3 Nov for that night (first daily reel) |
| showreel-c3-green-sahara (scripts/channel3/green-sahara.html) | Was the Sahara always a desert? (green 10,000 years ago, hippos and crocodiles, cattle rock art; a slow wobble of the Earth moves the summer rains; dried up about 5,000 years ago; green about every 20,000 years) | 32.7 s | 30 fps, parts 1. Made on the 3 Nov spare night for Thu 5 Nov (Africa) |
| showreel-c3-tea-chai (scripts/channel3/tea-chai.html) | Why do some say tea, and others say chai? (both Chinese; cha spread west over land; Fujian's te went to Europe on Dutch ships in the 1600s; your word shows the route) | 31 s | 30 fps, parts 1. Made on the 3 Nov spare night for Fri 6 Nov (Asia). First render read "te" as "tea" and "thé, Tee" as "they tea" (voice check); re-rendered with the voice markup below |
The flat 2D Eiffel pilot and the 3-second 3D test are in attic/scripts/channel3/.
Learned from its render (fix in the shared core before the next 3D reel): at a cut the caption card stays up empty for about 0.2 s
while it changes shape (seen at 3 cuts); the voice check counts a year as four words, so its "too dense" pacing flag misreads
year-heavy scripts (81 script words in 32.1 s = 2.5 words/s). The sky and the lost day are next in 3D (step 3).

## Launch order (31 Oct 2026)
The three pilots, after the premium pass, are the first three posts, 21:00-22:00 IST: Eiffel Tower (1 Nov), the sky (2 Nov), the lost day (3 Nov).
Superseded (owner, 1 Nov 2026): the pilots were hidden and the channel moved to 3D at 3 posts a week (Mon, Wed, Fri). First post: the 3D
Eiffel reel on Mon 2 Nov; the sky and the lost day follow once rebuilt in 3D.

## Channel brief (moved from CLAUDE.md, 14 Nov 2026; overrides older sections above where they differ)
- Promise: "The true story behind something everyone knows." Instagram **@itturns.out**, display name **Turns Out**, bio "True stories
  behind things everyone knows. Sources in the comments." Logo: design/brand/accounts/turnsout-logo.svg. Internal ids stay `c3`
  (scripts/channel3/, `showreel-c3-*`, `"channel": "c3"`). The app's "Turns Out" tab has the profile card and the reels.
- ONE reel DAILY at 13:00 IST (owner, 18 Nov 2026: back to daily), ready by 12:00, built by the "Turns Out daily reel" scheduled task (~09:11 IST, fresh session), following design/archive/c3-strategy.md: reads
  Feedback first (design/runbook-daily.md step 0; Turns Out and c3 items), new globally known true story, lean (one stills sheet, one render,
  no subagents, about $4), captions.json postOn = that day, and a "note" card in the app when it is ready.
- Format: the GUESS format (E19, from 12 Nov 2026), 22-25 s: the viewer guesses (three options painted on the icon, a 3-2-1 countdown) before
  the answer, and the reel loops to frame 0. Start every reel with `node scripts/channel3/new25d.mjs <slug> --guess ...`; design/archive/rules-c3.md
  is the gate and overrides the 25-35 s length below; topics in design/topics.md. Real free photos are the hero (rules-c3.md rule 0,
  "Photo stage" above; design/safety.md).
- Fixed Cell and the fictional pilots (rivals, pick-one, velmora and the silent first set) are retired: hidden, scenes in attic/.
- Topics: general knowledge, recognisable on every continent (4+ continents a week), simple English, metric + imperial, universal dates.
  Never: religion, active wars or disputed borders, living politicians, "which country is better", health and diet claims, tragedies as
  entertainment, anything an official body disputes.
- Facts: every claim in two reliable sources, not a known myth, no apocryphal quotes; a short credit on the last frame; the config's
  "sources" list (2+, title + https url; npm run check fails without it) is shown in the app with "Copy as comment".
- People: real historical figures who died 50+ years ago may appear, drawn as friendly cartoon figures recognised by props and setting, never
  caricatured faces; no living or recently dead people, politicians in office or religious figures.
- Narrated: hook question on screen and in the voice from frame 0, full sentences at about 2.3-2.6 words/s overall, every sentence shown, a
  big change every ~3 s, payoff in the last 3 s, 25-35 s (guess format: 22-25 s), matte look (no glow), every frame a pure function of t.
- Style (owner, 1 Nov 2026): 2.5D, continuous flow ("2.5D toolkit" above): illustrated layers with parallax, ONE camera that never cuts
  (match cuts, push-ins, zoom-throughs), kinetic type in time with the voice. Real-time 3D is retired (~50 render minutes, toy-like people);
  kit3d.js stays only for reference. "Quality bar" (points 1-9) still applies, read for 2.5D, and every beat of the stills sheet is scored
  against it before the one render.
- Scenes `scripts/channel3/<slug>.html` + `.json` (name `showreel-c3-<slug>`), entry in captions.json (`"channel": "c3"`, "concept",
  "about"), built from the shared kit scripts/channel3/kit25d.js; render with Showreel "parts" 1 (about 22 GitHub minutes).
- Before the one render: `node scripts/channel3/qa.mjs <config> --write` then clean (it prints SAFE ZONE and OVERLAP), preflight says
  "fits", one stills sheet, and the Mandatory Gate passed with its review file review/c3/<name>.md.
