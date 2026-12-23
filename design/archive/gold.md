# Gold reels: the one reel per channel every new reel starts from and is judged against

Owner chat, 24 Nov 2026: reels had not improved for days. The tech USB-C reel (showreel-tech-usbc-two-numbers) passed every check and an
Opus critic and the owner called it horrible (flat washed-out grey light, the same cable close-up for about 10 s, a plain plug). The only tech
reel the owner liked is showreel-tech-ai-memory. From 25 Nov each daily build starts from its channel's gold reel (`node scripts/starter.mjs
<tech|web|c3> <slug>`), Output QA LOOK compares its light with gold, and the critic views `scripts/qa/side-by-side.py` and writes NOT READY
unless the new reel matches or beats gold (design/archive/critic.md question 43).

Everything below is measured on the posted MP4 (`node scripts/reel-fetch.mjs <name>`; light at 2 frames a second, 135x240; cuts from the
frame difference at 10 fps; loudness with ebur128) and read from the scene file, 24 Nov 2026. The LOOK numbers are in scripts/qa/gold.json.
Contact sheets: `python3 scripts/qa/side-by-side.py --contact reel-files/<name>.mp4` (16 frames, times printed).

Premium kit (client, 9 Dec 2026 evening): every new reel from the starter carries scripts/kit/premium.js (design/archive/premium-kit.md) for its objects
and motion (materials with clean edges, entrances that come from objects on screen, 0.6-0.9 s moves with 0.8 s holds, sweeps, indicators instead
of hands, the focus rule), and the clean render look: "shutter" 0.1 or less, "grain" 1 or less, "blur" as today. The gold reels below keep
their posted settings; the starter writes the clean ones into each new config.

Replace a gold reel only when a newer reel beats it on the critic's PREMIUM line and the owner did not dislike it: update gold.json (its
"look" from `gold_look.measure`), this file and the starter's source files in one push.

Finish layer (11 Dec 2026): every starter copy now carries scripts/kit/finish.js ON (premium-standard.md "Floor" F11; design/archive/premium-kit.md section 7);
the gold reels themselves are not changed.

## Tech: showreel-tech-ai-memory ("Your next phone may have less memory")
Posted file = preview r3 (Output QA PASS, critic READY, PREMIUM 7 / 7.5 / 7.5; the owner liked it). Preview r4 (critic READY 7.5 / 7.5 / 7.5)
fixed r3's one weak spot (the first 8 s sat on one framing) and has real server faces; its MP4 sits in the study store, which the read key
cannot open, so it was not measured. The starter copies the r4 scene (techkit/scenes/ai-memory-r4.html, kit3d.js) with the r4 sound and
QA keys; the LOOK numbers come from the posted r3 MP4. 30.7 s, 1080x1920, -14.5 LUFS.

Shot list (from the MP4; hard changes at 2.7, 6.7, 8.2, 10.2, 11.7, 13.3, 16.5, 20.8, 24.7, 25.4 s):
| time | shot | bold word |
|---|---|---|
| 0-2.7 | A x-ray hero phone, front, chips tear out of the board toward the camera | 7 GB counting down |
| 2.7-8.2 | B the phone line-up (r4: low macro on the 4 GB board, then a three-quarter 8 GB phone) | 3 GB, 4 GB, 8 GB |
| 8.2-11.7 | C AI server hall, a curved wall of racks with amber heat, chips streaming in | WHY?, AI |
| 11.7-16.5 | D macro on a server memory module (r4: a tray of modules to the frame foot), rack focus | +90% |
| 16.5-20.8 | E the phone's board, chips flash amber, a laser cut | PRICIER, CUT |
| 20.8-24.7 | F the server aisle to the vanishing point, push into its light | 2027 |
| 24.7-30.7 | G the phone turns from its "About phone" screen to its back: the loop back to A | RAM, 8 GB |

How often the shot changes: 7 worlds, a new world every 3-5 s and a framing change about every 2.6 s (10 hard changes in 30.7 s); each world
change is a different kind (match cut, push-through, rack focus, light wipe, whip, push-through). 80% of 1 s windows have real motion.

Light and colour: mean brightness 0.154, background level (median) 0.076, deep dark background (luminance under 0.08) 51% of the frame,
washed-out grey 11%, contrast (luminance spread) 0.172. Ink #07080c background; the hero lit by rim and soft-box light, reflections on metal.
One accent at a time: amber #ffae3d for the problem (AI, heat, +90%, PRICIER, CUT), cyan #38e1ff only for the payoff (RAM), white for neutral
numbers. Washed-out frames: 1 of 61.

Type sizes (1080 px frame): bold word or number 168-320 px (GB number 270, AI 320, PRICIER 168), Inter Display 900, in the empty top band
(y 470-540), one at a time, each with its own entrance (drop, slam, wipe, rise, stamp, track); captions 52 px / 700 at y 1448, centred, shadowed.

Hero: one phone, low and large, the board seen through the back glass; it opens the reel, returns as E and closes as G, so the reel loops.
Between, every world shows what the phone's chips are part of (hall, module, aisle). The subject is always the only lit thing.

Numbers and labels: one big number at a time, which changes on the spoken word (7 -> 4 GB, 4 -> 8 GB, +0 -> +90%), with a small pop and a
low hit; white when fine, amber when bad; "GB" at half size beside the digit. No pills, cards, bars or chart labels.

Motion and sound: every hold has a slow push; real motion blur; sparks and slow motion on the chip rip; a laser on CUT. Sound: one hit or
whoosh per shot change and per word that lands (26 cues), a swell and low hit on each cut, a riser that crests on RAM, the voice at 1.0.

The 5 things that make it good:
1. Dark room, one lit hero: half the frame is near-black, so the phone and the numbers glow.
2. A new world every few seconds: phone, line-up, server hall, module, board, aisle, phone again; never the same picture twice in a row.
3. One huge number at a time that changes when the voice says it.
4. Objects that look real: glass, metal, chips with markings, server racks with lights; no plain shapes.
5. A story that loops: it starts and ends on the same phone, and the last line tells the viewer what to do.

## Web: showreel-46-tabwiggle ("Why do your tabs wiggle?")
Posted 24 Nov; Output QA all PASS; critic READY, PREMIUM 7.5 / 8 / 7.5 (the best web score). Chosen over showreel-45-homebar (READY with
HUE soft, an older build before the hook kit). 15.0 s, 60 fps, -14.0 LUFS. Scene scripts/explainer/tabwiggle.html (motion kit, hook kit,
black look).

Shot list (one still camera, no hard cuts; the frame changes by state):
| time | what |
|---|---|
| 0-1.4 | hook "Why do your tabs wiggle?" top-left; the phone already shows the bug: a tap at 0.25 s shoves the tabs, WIGGLES 1 |
| 1.4-4.2 | the width picture replaces the hook: "Following" regular -> bold, the extra width in red (+33 PX); bug again, "again?!" |
| 4.2-7.0 | the shove explained; taps keep counting (TAPS 5, WIGGLES 5) |
| 7.0-10.0 | the code card types in the hook's place (.tab::after content: attr(data-text)); the fix lands, slots appear |
| 10.0-15.0 | AFTER: taps move nothing, WIGGLES 0 in mint, "WIDTH HELD · 0 PX" label, AFTER THE FIX |

How often the picture changes: never a cut; something lands every 0.5-1 s (a tap, a count, a word, a code line); the top zone changes role
3 times (hook, measurement, code). Calm: the median 1 s change is a third of the tech gold's.

Light and colour: mean brightness 0.098, background 0.067, deep dark 68% of the frame, washed-out grey 2%, contrast 0.144. Near-black ink,
neutral surfaces, ONE accent mint #5fe3c0 (the fix, the good number) and red for the bug (red WIGGLES, "again?!", +33 PX). No frame, no glow.

Type sizes (540 px frame, double for 1080): hook 54 px Sora 800, last word in the accent; subtitles 30 px / 600 under it; meter numbers
72 px / 800; tabs 34 px; labels 15 px mono with wide tracking; code 19 px mono.

Hero: the top of a phone 504 px wide (93% of the frame), y 390-836, with the tab bar 2x real size; it never leaves; the bug happens inside
it by 0.5 s and again before 2 s.

Numbers and labels: TAPS / WIGGLES meter under the tabs, stepping on each tap with a pop; red while broken, mint 0 after the fix; a measured
number (+33 PX) in the hook's place; a leader-line label for the result.

Motion and sound: one clean shove per tap with a ghost of the old place; reaction words pop and leave; the code types with a caret; every
element has its own sound pitched by its size; a low hit on each bug.

The 5 things that make it good:
1. The bug happens in the first half second, before the viewer reads anything.
2. Black background, one accent colour: the eye goes straight to the broken thing.
3. A counter that proves it: WIGGLES climbs while broken and sits at 0 after the fix.
4. The fix is real code on screen, short enough to screenshot.
5. Short and calm: 15 s, one camera, one thing moving at a time.

## Turns Out: showreel-c3-grey-text ("This menu is hard to read")
Render 3 (Output QA PASS, run 45338746481; critic READY, PREMIUM 7.5 / 7.5 / 7.5; the owner liked its preview). Design engine
(scripts/channel3/design/contrast2.js, the improved kit: natural voice, believable before). 21.2 s, 30 fps, -14.0 LUFS.

Shot list (one stage, the board changes in place; the camera pushes per fix):
| time | what |
|---|---|
| 0-1.5 | "Hard to read." title, the café specials board in soft grey on cream, a LIGHT GREY tag |
| 1.5-6.5 | "Soft, but too light": the mistake marked (red outlines, LOW CONTRAST tag); "text needs contrast" |
| 6.5-9.5 | FIX 1 OF 3 · darker words: the words darken, the counter behind lights up |
| 9.5-11 | FIX 2 OF 3 · lighter board: the board lightens, selection handles |
| 11-15 | FIX 3 OF 3 · check it: a contrast chip FAIL -> PASS, MIN 4.5 : 1 |
| 15-21.2 | "Same menu. Clear.": checks on every line, the before thumbnail tagged BEFORE next to the AFTER board, held 3 s+ |

How often the picture changes: one stage, a visible change about every 1.5-2.5 s (ELEMENTS longest gap 2.6 s); the title line changes 4 times.

Light and colour: mean brightness 0.352, background 0.233, deep dark 32% (the navy top band), washed-out grey 5%, contrast 0.343 (the
highest: a cream board on a dark stage). Dark navy top, warm lit wooden counter, cream board. Accent: warm orange for the problem word
("read.", "too light"), mint for the fix and PASS.

Type sizes (540 px frame): title 31 px / 900 (hook 46 px), subtitles 29 px / 700, fix chip 15-16 px tracked caps, board title 30 px,
board items 21 px, descriptions 15 px.

Hero: the board, 408 x 368 px (76% of the width), always in the same place; only its design changes, so before and after compare in place.

Numbers and labels: "FIX n OF 3" with a ring counter; one check chip with the real ratio (MIN 4.5 : 1, FAIL red -> PASS green); tags at the
board's foot (LIGHT GREY, LOW CONTRAST, BEFORE, AFTER).

Motion and sound: a slow push on each fix, colours changing live, spark bursts on each change, the room light rising as the fixes land;
one sentence a fix with a breath after it.

The 5 things that make it good:
1. A believable before: a menu someone would really make, with one honest mistake.
2. One board that changes in place, so the before and after are the same thing.
3. Three numbered fixes, each landing on its own sentence.
4. A real number to aim for (4.5 : 1) that the viewer can check themselves.
5. A last frame with before and after side by side, worth saving.

## What the gold reels share (and what the USB-C reel missed)
- A dark frame (deep dark 32-68%) with one lit subject; the USB-C reel had 19% dark and a lit grey floor (background 0.208 vs 0.076).
- One accent colour for the change; the USB-C reel had grey gradients everywhere (washed-out grey 21% vs 11%).
- The hero is a real-looking object that stays the subject; the USB-C cable cross-section held about 10 s.
- One big number or word at a time, on the spoken word.
- Output QA LOOK on the USB-C reel vs gold: FAIL, 5 of 6 measures off, 42 of 66 frames washed out (0-5.5, 10.5-24, 31-33 s).

- (owner, 24 Nov 2026, storage-gap) The starter copies the look, light, type and pacing of the gold reel, never its hero object or layout. The critic fails a reel whose main object matches any of our last 5 reels.

## Tech, the colour-world 3D look: showreel-tech-gold3d-sample (THE GOLD from render v5, 26 Nov 2026)
Built by the phase 2 3D kit (design/archive/3d-kit-phase2.md, techkit/README.md "3D colour-world kit"). Render v5 (R2 study/showreel-tech-gold3d-sample-v5-preview.mp4, 18.5 s, Output QA PASS, critic READY with PREMIUM 7.5 / 8 / 8)
is the gold for tech reels in this look; scripts/qa/gold.json "tech3d" holds its LOOK numbers (bright 0.218, bg 0.147, dark 40 %, grey 2 %, contrast 0.229). Start a reel in this look with `node scripts/starter.mjs tech3d <slug>` (config key `"look": "3d"` makes Output QA LOOK use "tech3d" and lets saturated fill cover up to 50 %).
What makes it the model: a neutral dark world with blurred background props, glossy colourful objects, thin separate glowing cables, number figures in 3D, one camera path, words boxed in blue.
Render v1 (26 Nov 2026, Actions run "Tech reel · gold3d-sample (preview)", about 12 min wall, 5.5 min a part on 6 parts): 13.8 s (the real voice is 11.3 s, so shorter than the 20 s asked), Output QA PASS (COLOUR, EDGES, LOUD, PACE, NUMBERS, VARIETY, DEAD pass; HERO warns: no subject box). LOOK numbers measured from that MP4 are in gold.json "tech3d": bright 0.19, bg 0.124, dark 43 %, grey 2 %, contrast 0.225. File: R2 study/showreel-tech-gold3d-sample-v1-preview.mp4 (app: Studio log, "3D kit sample reel", Watch).
Render v3 (the final sample, 26 Nov 2026): 18.4 s, six voice lines, Output QA PASS (only HERO warns: no subject box). v2 failed PACE on one 10-word line (4.63 words/s), v3 shortened it. gold.json "tech3d" now holds the v3 numbers (bright 0.19x, bg 0.13, dark 41 %, contrast 0.23). File: R2 study/showreel-tech-gold3d-sample-v3-preview.mp4 (app: Studio log, "3D kit sample reel").
Render v4 (critic NOT READY, 6.5 / 7 / 7.5) and v5 (26 Nov 2026, critic READY): v5 fixed v4's six faults (a camera move in the opening, the hub floating between apps and wall so all eight tools stay whole, the push-in pulled back so the app names are whole, the tangle outside the wall, a small turn home in the last 2 s, no small sub-line) and has much less glow (owner). The scene: techkit/scenes/gold3d-sample.html; its no-render layout check: techkit/check-gold3d.cjs. Render 5 failed only on loudness (the mux loop, fixed in techkit/make.py); render 6 is the v5 video.

## Beat planner (client, 13 Dec 2026): the kit makes the motion calls (scripts/kit/beats.js, global `PB`)
Why: on showreel-74-download draft #2 the client said "still don't get the feel of Ref 42", then "I expect our kit to make those calls". The motion read
(review/kit/beats-2026-12-13.md) found five gaps, none of them colour: a hidden flight with no landing reward, a see-through crossfade instead of one object
becoming the next, nothing arriving (everything on screen from frame 0), no reward light, and one fixed set for 18 s. The pieces (PL.arrive, PL.travel,
PL.burst, PL.into, SC.deal) were all in the scene; the judgement of WHEN to use them was not. The planner holds that judgement.
- The scene lists its story beats in anchors() after PK.reset: `PB.plan([{ kind, at, word, ... }], { dur })`, kinds `deal` (new things arrive into empty
  space, 33-133 ms apart, a ring on each), `become` (a breath on the old object 0.3-0.6 s before, then the new one starts on the old box, solid, springs
  into its own; its parts arrive inside it), `travel` (visible arc inside the frame, then a burst or a ring, the slot presses), `into` (the old set makes
  room as the next arrives), `hold` (planned calm). Starter scenes load it (`/*beats:begin*/`) and call `PB.install()`.
- Clean journey (client, 13 Dec on draft #3: "a cleaner journey of the elements as they come to screen and go away"): deals run in reading order with a short
  80 px rise and a 0.12 s fade-in (no part crosses the next one's place); a become holds the old box until the new object is solid (0.15 s), then springs, and its
  parts arrive at once (no empty box); the old set's other objects LEAVE with it (`leave: [...]`: up 24 px and out in 0.28 s), never blink out; an into lets the old
  set finish leaving before the new one arrives; no ring on a become (the change is the reward). Kit bug fixed the same day: SC.deal replayed its flight in the
  settle phase (a jump back mid-landing, the FLICKER warning on draft #3). MOTION M1 now also flags a big object that vanishes on one frame with nothing covering it.
- Plan rules (PB.problems, merged into window.PK_PROBLEMS): the first change by 1.0 s; a form change (become or into) at least once per 9 s; a reward on
  every travel; no more than 3 beats in any 2 s; one arrival per 6 s at least. `PB.cues()` gives the landing times for the sound designer (cue 0.06 s before).
- Draft check MOTION (scripts/qa/motion-grammar.mjs; reads the DOM of ANY scene, planned or not): M1 see-through crossfade or in-place fade of a big
  object, M2 a flight more than 20 % outside the frame, M3 a landing with no reward, M4 more than half the objects on screen at 0 s, M5 one set held over
  9 s. REPORT-ONLY until Sun 20 Dec 2026 (open-items row 52). Its numbers feed pack ref-42 targets T9-T13. Regression guard: scripts/qa/beats-kit-test.mjs.

## Living world (client, 13 Dec 2026): the frame is a world, the hero comes forward (scripts/kit/beats.js `PB.world`, `PB.forward`)
Why: on 74-download the client said "at times when there is not much to show on the screen, it looks really tiny ... design it as a world where many things
are moving and out of which the hero elements are doing their job as coming forward, get the job done and just settle down". Measured on draft #4: 18 of
33 moments covered under 35 % of the safe area (mean 36 %). With the world: none, mean 52 %.
- Every reel has a world layer behind the story: `PB.world(stage, { kinds, cols, rows, scale, quiet, seed, colors })`, called before `PB.plan`. Pieces belong
  to the topic (web: mini browser windows, files, chips, cursors, download arrows, dots), sit on a jittered grid at three depths (sizes 0.6 / 0.8 / 1 x scale,
  opacity 16 / 24 / 34 %, drift 5 / 9 / 14 px/s with a slow sway) and never stop moving. Colours are dark steps of the reel's ground, never the accent at full.
- The hero comes FORWARD for its beat and settles back: PB.plan lifts each beat's hero 8 px from its start to the next beat (2.5 s at most) while the world
  dims to 70 %; `forward: false` on a beat skips it; `PB.forward(els, t0, t1)` for a hand-made moment. Text is never scaled for this.
- Quiet bands: the world fades out on the outer 5 % top and bottom and in any `quiet: [[y0, y1]]` band (fractions), so it never sits behind headline type
  (TEXT CLEAR) or on the frame edge (OQA EDGES). On 74-download: `cols: 5, rows: 7, scale: 1.3, quiet: [[.13, .29]]` (the headline band).
- Review rounds 1-2 on v3.2 (13 Dec, critic, 16 + 5 fixes) taught the kit: a become empties the old object's parts first and covers its box solid in 0.15 s (no
  see-through swap, no squashed text: B morphs as a plain shape, its parts arrive once it settles; OPEN: that leaves a blank box 0.3 s, round 2 must-fix);
  an into clears the old set before the new is half in; world pieces keep 28 px off a hero's box until its set changes (they read as legs); caption keys
  take their own colour (the problem word in the alert colour). MOTION M1 now flags a double exposure (two half-visible objects, or a solid object's
  parts showing through a half-visible one) and prints story coverage without the world (74 v3.3: 41 % vs 55 % with it). Measure text after set scale.
- Review rounds 3-5 (13 Dec, client "go for a few more rounds"; "the world can be a bit more playful"): become = the old object's parts (not its body:
  a child covering 92 %+ of it stays) empty for 2 frames, its plain shape morphs onto the new box while the new object, solid from its first frame, grows
  EVENLY inside it (text never squashed); the old shape fades behind once 85 % inside. Leave = shrink and move away solid, fade in the last 0.1 s. Into =
  the old set collapses to the new set's centre behind it while the new set is born small and solid in front (no half-see-through set). World play: tilt
  12 deg, hops 26 px with squash, cursor clicks, chip wiggles, arrow bounce, 1.8-3.6 s beats, opacity 36-58 %; pieces fade within 28 px of a hero until
  its set changes. Ground pool one hue (a mint centre on violet read as a bullseye). Text sizes are judged as measured on screen at 1080.
- Checks: PB.problems() warns "no world layer"; draft check MOTION M6 SPARSE flags a frame under 35 % of the safe area for 0.5 s or more (the first 0.5 s and
  the end card are left out; a single sample inside a hand-over is a transition). Regression guard: scripts/qa/beats-kit-test.mjs.
- Measured 13 Dec: showreel-74-download draft #2 is flagged on all five (6 ghosts, 1 hidden flight, 1 landing with no reward, 57 % on screen at 0 s,
  one set for 16 s); 72-readonly and 73-required on M5 only (one set for 11.7 s and 14.2 s).

## Acts, relays and styles (client, 13 Dec 2026): a cast that overlaps, a look that rotates (scripts/kit/beats.js `PB.act`, `PB.relay`, `PB.style`)
Client, 13 Dec 12:41: "keep more than one elements moving on the screen with the relevance, like ref 42 ... before one fades out, another one plays around", but "the same strategy doesn't spill over to all of the other reels ... a combination of things so that things look newer every time", and "a muscular design strategy, like how you would put a human thought into visualizing something". Also: "focus on the position of all the texts, whether in the code or in the object".
- **Think like a designer, per hold.** After the beats (PB.plan) ask, for every hold of 1.2 s or more: what would a person's eye do here? Read the code line (scan), press the thing the voice names (tap), notice the changed value (pop), feel the object is alive (nudge), type (blink caret), celebrate (emit). Those are `PB.act(kind, at, { el, ... })`. Pick only acts the voice or the story names; a decorative act is clutter.
- **Overlap, never queue.** `PB.relay(steps, { from, until, overlap: .35, loop })` starts each act before the last one ends (a tap gets a .45 s lead to travel in). Two to three objects act at once in a hold, one leading. MOTION **M7 LONELY HOLD** flags 1.2 s+ where at most one cast object moves (first 0.5 s and the end card excluded); NUMBERS prints "acting X per moment" (74 v4: 3.4, 0 lonely; draft #6 had 3 lonely holds).
- **Actors live in the kit.** Pointers and sparks draw their shape in child elements (PK.fx owns an element's clip-path; a clip on the actor itself rendered as a white box). The pointer tip lands at 80 % x / 72 % y of its target so it never covers the label (TEXT CLEAR). `PB.reset` removes every actor: the scene rebuilds on setVoice, and orphan actors froze on screen (OQA BULK and EDGES failed on the 74 v4 preview until this).
- **Rotate the style.** `PB.style('crisp' | 'bouncy' | 'glide' | 'paper')` in anchors() right after PK.reset (reset clears it) sets the spring feel, where parts deal in from, the world's drift direction and the act tempo. `node scripts/starter.mjs` picks the least recently used style and records it in design/kit-styles.json; the card's `Kit cast:` line names it. Never the same relay recipe in two reels in a row; vary which acts, which objects and in which order.
- **Text sits where a designer would put it.** PL.type centres one-line pills, chips and buttons (line-height = box height, no vertical padding); a chip on a code line sits on that line's baseline band (74: `#cslot` top -9 px). **TEXT FIT** (scripts/qa/text-fit.mjs, in every draft report) samples every 0.25 s: F1 OFF-CENTRE (> 12 % of box height), F2 SPILL, F3 OFF-LINE (chip vs its line > 18 % of line height), F4 CROWD (touching the box edge); a finding counts only if it holds 2 samples, so a chip in flight is not judged. It caught the "download" chip sitting 17-25 % high on draft #6. Report-only until 20 Dec 2026.
- **Round 5 lessons (critic on v4, 6/6/7).** A desktop arrow tapping a phone UI reads cheap: `tap` is now a fingertip with a ripple (o.look 'arrow' keeps the old one). Equal dots on an arc read as a loading spinner: `emit` bursts sparks all round the contact point with uneven size and reach. Acts must read at phone size: a faint sweep on a thin bar does not count, so MOTION M7 also needs the cast to change 1.2 %+ of the frame per 0.2 s, and `glow` / `scroll` acts were added. A label above an object is centred on it (74: `#dl2`). A newborn in a become always grows (from 70 % at most); from 100 % it popped (OQA POP). Busy limit: the world calms (speed 3-8) once the cast carries the life, and glows stay tight (OQA CALM average is 5 %).
- **Reel 75 lessons (13 Dec, bouncy style, 22/30 vs 74's 20).** (1) CALM average 5 % is the budget for all motion: a living world + a cast + swinging tiles hit 7 %. Spend it where the story is: motion the voice names comes in bursts on its word, the world slows (speed 1.2-3, alpha .26-.42) while the cast acts, and a second actor (the "Reduce Motion: On" chip answering the code) costs less than a busier world. (2) A second actor must be read as one: label 44 px at 1080, acts of 15 deg+ or 1.1x+, and named on the Kit cast line. (3) Spacing between stacked cards is measured at the landing OVERSHOOT, not only at rest: bouncy overshoots ~10 px, so keep 20 px+ at rest. (4) Lifting a card to clear the caption empties the lower third (SPREAD at most 10 %, CI reads ~0.5-1 % higher than local look.py): move the card above it up instead, or shorten it. (5) ELEMENT SOUND needs actor and world nodes marked (KM.mark) until beats.js marks them itself (kit TODO).
- **Render-size preflight (13 Dec 2026).** Lessons (3) and (4) of reel 75 are now a check, not a habit: preflight-all step 5 measures BULK, SPREAD and card gaps on 1080x1920 frames of the scene, with a margin, before the first draft (design/runbook-reels.md "Preflight"). On its first run it caught reel 76: SPREAD 10.2 % at render size (preview 8 %) and #page2/#tog2 at 4.6 px at 13.1 s. It also flags 75's first toggle growing into the page card on its pop at 5.73 s (a scale act on a stacked card needs the same 8 px: scale from the far edge or keep 20 px at rest).
- **Length.** Use the full 20 s when the story needs a breath for the cast to play out; never pad a hold with acts the voice does not support (longer voice = scriptwriter stage first).

## Draw-in and spot (client, 13 Dec 2026, 21:34 IST on reel 76): every element is drawn from 0 s; empty space is used by elements that step forward and back
Client: "Elements should come alive from zero second and each detail should be observed as we progress, not just one object but all the elements in it as if being drawn ... can we do something about empty spaces ... elements jump forward, play their part and step aside, settle down".
- `PB.plan(beats, { draw: true })` (or `draw: true` on one deal / become): a dealt card's body wipes in top to bottom in 0.3 s while its parts arrive one after another in reading order (rise 10 px; pictures and shapes also grow from 90 %, text never scales), 0.06 s apart, all within 0.9 s. Parts are the card's children, opened up when a child covers 30 %+ of the card (a viewport, a strip) or holds 4+ pieces (a dot row); parts clipped out of view are skipped. A become draws the new card's parts the same way. `PB.draw(el, at, o)` does it for any element (o.body false keeps the body, o.span, o.stagger); `PB.drawn()` lists what was drawn.
- `PB.spot(el, at, until, { s, dy, aside: [...] })`: el jumps forward (1.06x, 14 px, above its neighbours), plays, then settles (0.45 s); the aside objects step back (0.95x, 85 % light) and return. Use it for the element that owns the moment, typically a big number or word placed in the empty band the headline leaves (reel 76: the giant SKIPPED count, then the giant photo number that steps with each flick).
- Budget: draw-in + edge light + the cast cost about 0.3 % CALM mean each; in 76 the camera creep/drift, looped relays and the world speed were cut to pay for them (local CALM 3.6 / 4.7 %, CI reads ~0.2 lower). Card glows (PB.act glow on a big card) are the most expensive act for the CALM median: one glow on a full card costs more than the whole world; prefer the edge light or an act on a small part. Keep the big word's leave a fade and shrink, never a rise (SAFE ZONE top is 125 css px), and give it `data-ps-light="off"` (a full-width box draws an edge-light line).

## Kit sound (client, 13 Dec 2026): every on-screen moment gets its sound and an edge light (scripts/kit/kitsound.js, global `PS`)
Client on reel 75: "On the audio, I don't see much happening there ... sounds as things happen on the screen without breaking the audio apart", and "edges do not glow as the objects start to play". Reel 75 had 8 element sounds from 9 hand cues in 18 s: kit beats and acts cued nothing.
- New reels (scripts/starter.mjs) carry `/*kitsound:begin*/ ... /*kitsound:end*/` after the beat planner and `PS.install()`. Nothing to call: at `PK.publish` the kit reads PB beats, PB acts and PL rings and adds the matching cue from the SAME timing (deal = tuned pop per landing, become = air + touch, travel = air across the stereo field + landing / accent hit on a burst, into = swish, tap = touch, pop = pop, nudge = tick, glow = soft high blip, emit = short shimmer, scan = breath of air, scroll = rustle, a lone ring = blip).
- Clean, not busy: a hand cue within 0.3 s of a moment wins; beats before acts; at most 3 element sounds a second (the detail bus checks 4); air 0.6 s apart; a looped act sounds again on one object only after 2.5 s. Element sounds stay on the detail bus (17 dB under the voice).
- Mix: a room tone (`mix.tone` -38 dB under the voice's speech peak, half-ducked) so gaps never go to digital silence; effects starting on a caption key word (the keys given to PL.captions) are ducked 6 dB more (`mix.keys`, `mix.key_db`).
- Edge light: a coloured rim (2 px ring + 12 px glow, 30 % alpha, in 0.15 s, out by 0.55 s) outside the box when an object lands, becomes or starts acting after 1.5 s at rest; never near-white (BULK), never on a box over 45 % of the frame (CALM), one per object per 1.2 s. Off: `data-ps-light="off"` on an object, or `PS.on({ light: false })`.
- It marks the world, the act actors and every element a beat or act moves for ELEMENT SOUND (scenes no longer list them by hand).
- Draft report: `SOUND MOMENTS: n of m on-screen moments carry a sound` (sound.py) and the report-only row SOUND MOMENTS (PASS at 80 %+). Tune: `PS.on({ off: ['emit'], g: .8, tone: -40, keyDb: 8 })`; `PS.off()` for a scene that places all sound by hand.
- Tested on reel 75's scene (a local copy; 75 itself is unchanged): element sounds 8 -> 17 (mean 0.97 a second, max 2 in 1 s), all effects 16 -> 27, 31 of 36 moments sounded (the 5 left are repeats of a looped act), preflight, MOTION, TEXT FIT and ELEMENT SOUND identical to the original. Tests: scripts/qa/kit-sound-test.mjs, scripts/showreel/mixer-test.py (6).

## Look kit (client, 11 Dec 2026): Ref 42's qualities as DEFAULTS (scripts/kit/look.js, global `PL`)
Source: design/references.md "Ref 42" (R42-1..5, measured numbers) and review/refs/ref-42/. We take its RULES, never its look: no indigo + orange pair, no mascot, no copied UI.
Each channel keeps its own palette (rules-web.md, rules-tech.md, rules-c3.md); `PL.use(channel, { ground, accent })` sets it. Existing reels are unchanged: the kit has its own
markers (`/*look:begin*/`), so nothing happens until a scene calls `PL`.

**How a builder turns it on.** `node scripts/starter.mjs web|c3|tech <slug>` carries it ON: the scene gets the look block and `PL.install()` after the alive layer, the config gets
`"look": { "on": true }`. In `anchors()` after `PK.reset`: `PL.use(channel, {...})` first, then the pieces below. Turn it off for a reel by deleting `look` from its config.
Demo built only from the kit (web palette, 7.5 s): `scripts/explainer/demo/lookdemo.html`, 4 full-size stills in `review/kit/`.

| Piece | Call | Rule it holds |
|---|---|---|
| Card | `PL.card(el)` | radius 34 px at 1080 (32-36), ONE 2 px top-lit hairline (+10 L over the body at the top, fading to +4), soft drop shadow (30 % black, +18 px, blur 40 px); no inset or double border, no outer neon |
| Ground | `PL.ground(host, hero)` | channel ground colour, radial lift 20 % lighter behind the hero, radius 50 % of the width, warmed 27 % toward the accent; follows the hero every frame |
| Type | `PL.type(el, 'display' / 'label' / 'code' / 'caption')` | 120 / 34 / 30 / 66 px at 1080, weights 800 and 500 only, tabular figures, warm white (never #fff), whole device pixels, no filter, never scaled at rest |
| Captions | `PL.captions(host, words, { keys: { word: cueTime } })` | words = the voice word timings (`KM.voice(...).words` or `[{ w, s, e }]`); 2-5 words per dark 117 px pill at 75 % height; all grey on the first syllable, each word warm white on its spoken frame (1 frame, no fade or scale); the key word takes the channel accent on the frame of its visual hit |
| Arrival | `PL.arrive(el, at)` | ring 1.0x to 2.0x in 0.30 s power2.out, alpha .55 to 0, drawn BEHIND the neighbours; `PL.travel` fires it on landing |
| Burst | `PL.burst(el, at)` | 24 tick rays and a ring to 2.3x in 0.30 s, gone by 0.47 s, the hero pops 8 %; 1-2 per reel (a third is reported) |
| Travel | `PL.travel(el or [els], { from, land, slot: true })` | ease-in 0.30-0.40 s, 1.5 % overshoot, 0.13 s settle, along an INVISIBLE arc into a VISIBLE slot; small parts stagger 67 ms |
| Idle | `PL.idle(el, { from, to })`, `PL.rings(hero)` | nothing holds over 1.2 s; a card shimmers its edge (text never moves), a part with no text drifts on whole pixels, a hero has two pulsing rings 54 px apart |
| Change | `PL.into(oldEls, newEls, at)` | one-take scene change: the old group rises 15 % with ease-in while the next rises into place (overlapped, 67 ms stagger); no fade, no cut, no empty frame |
| Default | `PL.alive(el, { from, at, until })` | travel (when `from`) + arrival ring + text-safe idle, for every object |

**A travelling part never crosses text** (owner chat, 11 Dec): `PL.travel` tries the arc both ways and wider and keeps the first path that clears every visible text box; where none does, the draft audit reports "part X flies over the text ...": move the text (a label sits out of the flight, as in the demo) or lift it away first.

**Do not use PA.idle on an object that holds text** in a look-kit scene: its 1.2 % breathe scales the text at rest (the LOOKKIT check reports it). Use the card edge shimmer or a counter, a scroll or typing.
Colour-only filters (the channel grade `url(#pf-grade)`, saturate, brightness, contrast) are the finish layer's look and are not counted as a filter over text; blur and drop-shadow are.

**Draft gate LOOKKIT** (`scripts/qa/look-gate.mjs`, a row in `npm run draft`; only for reels with `"look": { "on": true }`; WARN until config `look.mode` is "FAIL", open-items table): a hold over 1.2 s outside the
end card (nothing on screen changes; the last 2 s, or `window.PL_END_CARD`, are exempt), a VISIBLE guide or path line (dashed stroke or border that is not a slot), text under a blur or any other filter or a scale
(or on a fractional pixel) for 1 s or more, pure white text, more than 2 font weights, plus `PL.problems()` (merged into `window.PK_PROBLEMS`): a third burst, a travel outside 0.30-0.40 s or under 12 % of the frame
width, a caption key word more than 0.15 s off its spoken word. A judged exception: `WAIVED: LOOKKIT (who, why)` in review/<channel>/<name>.md. Test: `node scripts/qa/look-kit-test.mjs`.
Honest limits: the audit reads the DOM, so a canvas scene (tech three.js) is only checked for holds by a small pixel sample; the starter's own gold scenes report a dashed highlight and blurred hook words until the builder replaces them.

## 1 Dec fit: what each starter must change to meet the audit rules A1-A6 (checked 1 Dec 2026, no renders)
The gold reels were chosen before the 1 Dec audit. Their look (light, type, sound, one accent) stays the model; their length and opening do
not all fit. Until a newer reel replaces a gold, every build makes these changes after `node scripts/starter.mjs <channel> <slug>` and says
so in its review file. scripts/preflight-all.mjs LENGTH already fails a web or Turns Out reel over 18 s; tech kit reels are checked by hand.

| Channel | Gold | A1 length (15-18 s) | A2 fixed thing in the first second | A3 one fix |
|---|---|---|---|---|
| Web | showreel-46-tabwiggle | fits (15.0 s) | does NOT fit: 0-1.4 s shows only the bug; the fixed state arrives at 10 s | fits |
| Tech | showreel-tech-ai-memory | does NOT fit (30.7 s, 7 shots, 7 voice lines, 69 words, `max_end` 32) | partly: the number is there, the verdict is not | fits |
| Turns Out | showreel-c3-grey-text | does NOT fit (21.2 s) | does NOT fit: the before alone until 15 s; before and after side by side only at the end | does NOT fit (three fixes) |

Exact changes:
- **Web** (scripts/explainer/<slug>.html/.json from tabwiggle): replace the single phone hero with the pair from scripts/explainer/kitsplit.js
  (`KM.split`, as scripts/explainer/popover.html does): the same screen twice from frame 0, broken left with the red count, fixed right with
  the mint count, both running in step, so the fixed thing is visible by 0.5 s. Keep the hook top-left, the meter, the code card at 7-10 s and
  the black look. `dur` stays 15-17. Voice: 32-38 words, and the last sentence is "Follow for one fix a day." (A5, this week's test); keep the
  last 1.5 s on the fixed side with its count at 0.
- **Tech** (techkit/scenes/<slug>.html and techreel/topics/<slug>.json from ai-memory-r4): keep 4 of the 7 shots, A hero (the verdict), C or D
  (why), E (the proof, one number) and G (the hero again, the loop); delete the B, D or C, and F worlds and their cuts. `lines`: 4, one a
  shot, 34-38 words in all; `max_end`: 18 (was 32); `gap` stays 0.4. Shot A opens on the verdict word (YES / NO / SAFER, 270-320 px, in the
  top band) with the product already lit, not on a count-down. Check the length by hand on the stills run (`--fake-vo` prints the end time):
  over 18 s means cut words. The 3D colour-world starter (`tech3d`, 18.5 s sample) needs the same check: trim to 18 s or under.
- **Turns Out** (scripts/channel3/design/<slug>.js and scripts/channel3/<slug>.json from contrast2 / grey-text): `DUR` and `dur` 16-17 (was
  21.2). Call `DT.keep` on the before state as now, but show the kept before as a tagged BEFORE thumbnail beside the board from 0.3 s, with
  the board already in its AFTER state by 1.0 s for a half-second flash (then back to before for the telling), so the first second holds both.
  ONE fix: drop the "FIX n OF 3" dial and two of the three `DT.close` pushes; one push on the one change at about 6-8 s. Voice: 27-33 words in
  five or six sentences, `gap` list shortened to match; the proof (`DT.proof`) at about 11 s, the side-by-side held from 12 s to the end.
  The check chip stays only when the topic has a real number to check.
None of this is built or rendered yet: the 2 Dec builds are the first to use it. If a 2 Dec reel passes its reviewer and holds half its
viewers past 3 s, it replaces its channel's gold (gold.json, this file and the starter sources in one push).

## Direct manipulation (18 Dec 2026; scripts/kit/handle.js, global `PH`; Ref 47 RS-47-2)
`PH.scrub(handle, readout, at, { stops: [{ x, y, value, status }], leg: .24, dwell: .08, grab: 1.06 })`: the hand drags the hero stop to stop and the number and its
status line change WITH each leg (Ref 47: a moon dragged 8h -> 7h 30m -> 7h -> 9h, legs 0.2-0.3 s). Own markers in scripts/starter.mjs; test scripts/qa/handle-kit-test.mjs.

## ShotCraft recipes (11 Dec 2026, tooling job; scripts/kit/shotcraft.js, global `SC`; credit: scripts/kit/NOTICE-shotcraft.md)
13 motion recipes learned (numbers and method, not code) from Video ShotCraft (Apache-2.0) on top of PK and PL: `SC.spring`, `SC.cues` (accelerating gaps 4 f -> 0.2 f), `SC.anticipate`,
`SC.press`, `SC.deal`, `SC.rowEmbed` (+ accent seam), `SC.fill`, `SC.pop`, `SC.downgrade` (strike, then the new value springs), `SC.fan`, `SC.floatDrop`, `SC.lockup`, `SC.plunge`, `SC.spot`.
Own markers (/*shotcraft:begin*/ in scripts/channel3/kit-inline.mjs), so no scene changes until one inlines it. Proven by before/after: deal, rowEmbed, downgrade (review/kit/shotcraft/README.md);
the others are tested only. A reel uses a recipe only with its own before/after. Test: scripts/qa/shotcraft-test.mjs.

## Carry and visible path (client 14 Dec 2026: "flow and transitions closer to Ref 42", "avoid monotony")
- PB.carry(el, [[t, { s, tx, ty }], ...]): ONE hero stays on stage and changes size and place (0.45 s, ease in-out, no overshoot) while the parts around it come and go. A carry counts as a form change for the 9 s rule. Use it in place of card-set swaps (become) when the reel is about one object being fixed. It breaks the card-swap sameness of 74/75. 76 is the first reel to use it: the carousel steps up for the code, takes the fix, then grows back.
- PB.path(host, from, to, t0, t1, o) draws the dashed arc a part flies along (Ref 42 strip 2) and returns pos(q). Fly it ease-in (q*q), land it on the key word's frame with PL.burst, and bend the arc away from text: a guide over text counts for TEXT CLEAR.
- Hand-overs: the old part leaves with an ease-in (down 60 px, fade over 0.32 s) WHILE the next one arrives, so the lower third is never empty (SPREAD) and two solid sets never overlap (M1 ghosts 0). The ground light pool sits just UNDER the hero: it follows the hero and keeps the lower third from reading as flat ground.

## Score, colour story, open and loop (14 Dec 2026)
Client on 76 #5: "colour is one thing, audio is still monotonous, sound elements way below expectation". Found: every reel played the same 10 recorded
sounds (kenney.nl refuses the runner), one 4-chord loop the whole way (loudness range 1.3 LU), the same plum ground start to end.
- **Sound library**: scripts/sound/fetch-samples.sh now takes 50 CC0 Sonic Pi takes (elec_ pings and blips, tabla woods, hats, swooshes, glass, vinyl
  rewinds, bells); samples.py lists 3-4 different takes per kind. New kinds: `chime` (signature ping), `zap` (a fast pass, effects bus), `rewind`.
- **Score**: `PS.on({ score: [[t, 'tense'], [t, 'lift'], [t, 'resolve']] })` -> sound.py score_bed: tense = minor pad + a building 8th pulse, lift =
  major + four on the floor + a 16th arpeggio, resolve = held chord, no drums. The kit adds the signatures: a swell into the lift, the bed drops 12 dB
  for the 0.28 s before it (the held breath), hit + chime on it; the resolve chord + a soft chime on the resolve. Put the lift on the fix's key word.
- **Pitch climb**: 3+ same-kind detail sounds (or zaps) within 0.6 s of each other climb a scale (tuned cues play full semitones).
- **SOUND VARIETY** row in every draft: 12+ distinct takes, 4+ kinds in every 5 s, a score in 2+ parts.
- **Colour story**: `PL.grade([[t, 'warm'], [t, 'fix'], [t, 'calm']])` moves the whole ground (and its glow) with the story. Grounds stay as dark as
  the old one (SPREAD reads luminance; HARMONY H4/H5): a brighter teal ground hid the world parts and failed SPREAD.
- **Open beat**: `{ kind: 'open', at, d }` in PB.plan for a full-frame opening the scene draws itself (76: the reel IS the broken carousel, then shrinks
  into the card). qa.calm_open (<= 1.8 s) and qa.calm_loop (<= 0.8 s) leave a declared opening and loop out of CALM; move qa.focus.from past the open.
- **Loop + pause bait**: the last ~0.5 s zooms back to frame 0 (same photo, warm ground, the question); one skipped photo hides a detail only a pause
  catches, and the fixed carousel later shows it. Say it in the post text ("Did you spot what you skipped?").

## Colour roles and a sound that keeps moving (kit round, 14 Dec 2026; client: "75 was better with colour definitions", "audio still monotonous")
- **Two families, not one.** Card FRAMES and the CONTENT inside them sit in different colour families (30 deg+ of hue apart when both are coloured). 75 read clearly: teal frames over warm photos and a mint accent. 76 put frames, photos and accent in one plum-pink family, so nothing stood apart. `scripts/qa/colour-roles.mjs` (preflight row COLOUR ROLES, report only until 28 Dec 2026) measures it every 0.5 s and also flags two or more big saturated accent hues at once (one big accent per act).
- **The mood reaches the cards.** Under `PL.grade`, every `PL.card` rim now takes the mood's glow (top edge 32 %, bottom 13 %; `PL.card(e, { mood: 0 })` opts out), so a mood change reads on the objects, not only on the ground.
- **Bright sounds on small acts.** New kind `spark` (CC0 hat_gem / hat_star / triangle, synth fallback above 2 kHz): every other glow, every blink and every small card landing glints. N5 asks 0.15+ bright hits a second; 76 had 0. Mixer line HIGH TICKS.
- **A frame early.** Taps, pops, nudges and blinks start one frame (LEAD .033 s) before the picture: the ear hears an attack late.
- **Loops keep a soft rhythm.** A looped act inside REP_S (2.5 s) still sounds, at a third of the level, at most every 0.8 s (detail and spark cues only), instead of going silent after its first pass.
- **Bed level.** Mixer line and draft row BED LEVEL (report only): the bed -24..-12 dB under the voice and -18..-6 dB in its gaps, against the speech level.
