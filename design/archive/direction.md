# Direction card: one per reel, filled before the build (owner, 24 Nov 2026)

Why: the owner's reference reel: "It isn't a longer prompt, it's direction. Claude has to guess 1,000 things and takes the safest choice each
time: 1,000 safe choices, one boring video." Our reels read as boring next to reels like that. The gold reels (design/archive/gold.md) set the floor;
the card is where each reel makes its own choices on top of gold.

How:
- `node scripts/starter.mjs <tech|web|c3> <slug>` writes the empty card at `review/<channel>/<name>.direction.md`. Fill it BEFORE you build.
- Write each of the 9 lines as `N. <Name>: <the choice, concrete, with times> | Why: <what it does for the viewer>`. The words "default",
  "steady" and "simple" are refused as answers (npm run check). "Like gold" is not a choice either: name what you keep and why.
- MEASURABLE TARGETS (4 Dec 2026): every line carries numbers from design/archive/premium-standard.md for this reel (positions as % of frame, times, hex colours, px). The reviewer judges the final MP4 against exactly these.
- The builder checks its own stills sheet (side by side with gold) against the card and writes one line at the end: `STILLS CHECK: APPROVED (<session>, <date>): <one sentence>` or `STILLS CHECK: REDO: <which lines>`.
  The Tech reel and Showreel workflows refuse to render a reel that posts from 25 Nov without the APPROVED line (scripts/review-gate.mjs).
- The critic checks that the reel delivers the card: the rewatch moment really happens, and so do the hook and payoff (critic.md question 44).

## Kit block (client, 12 Dec 2026): required on every NEW reel's card
Why: the look kit (scripts/kit/look.js, `PL`) and the ShotCraft recipes (scripts/kit/shotcraft.js, `SC`) were merged on 11 Dec, the client loves their demo stills (review/kit/lookdemo-v3-*.png, review/kit/shotcraft/*.png) and expected new reels to pick them up, but no card asked for them (design/studio/miss-log.md, 12 Dec). A new reel (card written from 12 Dec; never a reel the client already approved, ground rule 1) fills two lines before the build:
- `Kit PL: <the pieces this reel uses, each with where>`: from card, ground, type scale, word captions, arrival ring, travel, idle, into-next. A piece left out gets `not <piece>: <reason>`. Use all that fit; leaving one out is allowed, forgetting it is not.
- `Kit SC: <recipe, time, what it lands on>`: at least ONE ShotCraft recipe that fits the story: `deal` (parts arrive on an accelerating rhythm), `rowEmbed` (rows lay flat into a page), `downgrade` (the old value is struck, the new one springs in). Other recipes only once shown on a draft. Or `none: <one-line reason>`.
- The scene carries both kits from `node scripts/starter.mjs` (PL and SC loaded, with a comment pointing here). The Art director picks the pieces and the recipe at the direction stage; the Motion designer builds from them; the reviewer checks the Kit block was used as written and names a missing piece as a fix (design/archive/critic.md "Kit block").
- `Kit PB: <the beat list: kind @ time (word)>` (13 Dec 2026): the story beats for the beat planner (design/archive/gold.md "Beat planner"), e.g. `deal @0.3 (Download), become @3.4 (opens), travel @12.6 (downloads), into @15.2 (Save)`. At least one form change (become or into) per 9 s. Until the review lint reads it, the line is REPORT-ONLY. Add the world on the same line: `world: <kinds>, <cols x rows>, quiet <bands>` (design/archive/gold.md "Living world"); every reel has one.
- `Kit cast: <style; per hold, who acts>` (client, 13 Dec 2026: "before one fades out, another one plays around" and "a combination of things so they look newer every time"): the motion style the starter picked from the rotation (design/kit-styles.json; `crisp`, `bouncy`, `glide`, `paper`; another needs a reason here), then for each hold of 1.2 s or more the supporting cast that keeps acting: `PB.act` kinds (tap, scan, pop, nudge, blink, emit) chained with `PB.relay` so the next act starts before the last one ends. Choose acts the story names (a tap on the button the voice says, a scan along the code line being read); never the same relay twice in one reel, and not the last reel's relay. Check: MOTION M7 LONELY HOLD (scripts/qa/motion-grammar.mjs). Then name the labels that sit inside chips or on a code line: TEXT FIT (scripts/qa/text-fit.mjs) checks they are centred and sit on the line. Both report-only until 20 Dec 2026 (design/open-items.md rows 52-53).
- `Ref patterns: <id> <pattern> @<time> (<what it lands on>); ...` (client, 13 Dec 2026: "ref studies are thorough ... and followed in reels"): the studied reference patterns this reel uses, by their RS ids from design/references.md "Daily reference study" (or an older R-ref card), each with where it lands; or `none: <reason>`. The Art director picks at least one from the newest study that fits the story; the critic finds each one in the draft (design/archive/critic.md question 52) and a missing one is a MOTION fix. Patterns only (layout, motion, pacing, type, sound timing), never the reference's look; the grade never measures likeness to a reference (design/archive/critic.md "Layered grade"). Report-only in the review gate (KIT BLOCK warning), like the Kit lines.
- Check: scripts/direction.mjs `kitWarnings` (printed by scripts/review-gate.mjs as "KIT BLOCK warning"), REPORT-ONLY until 21 Dec 2026 (design/open-items.md), like the LOOKKIT audit. The kit's own regression guard: scripts/qa/look-kit-test.mjs, look-still-test.mjs (rings inside the frame, no banding under the finish grade).

## Ledger rows (client's go, 5 Dec 2026: "our designs read generic"), every channel, from 6 Dec
Every direction card copies ALL rows of its channel's table in design/archive/learning-ledger.md as targets, one line each: `L-<id>: <this reel's number and frame time>` (e.g. `L-T29-7: product 57 % wide, centre y 53 % at 1.0, 6.0, 15.0 s`). A "not taken" row is copied with one line saying the reel does not drift into it. A card missing a row cannot start: the builder's stills check writes REDO, not APPROVED, and no draft or render is dispatched. Where a ledger row and an older line below disagree, the ledger row wins.

## 10. Lab line (owner, 2 Dec 2026: "make a rule to correctly refer labs learnings starting now"), every channel
Every direction card adds `10. Lab: ...` answering all five with times or numbers (sources: design/references.md "Lab v3 results",
design/archive/critic.md "Motion density"). The stills check refuses a card without it; the critic checks each in the MP4 and names misses.
(a) KEYWORD JUMP: one key word or number per shot at 180+ px on 1080 wide, 4-10x the body text (refs median 4.8x; ours were 2.7-3.6x).
(b) STILL GAP: no stretch over 1.5 s where nothing moves inside an object on screen.
(c) TICKS: a high tick sound on every small change (chip, row, tag, number, toggle).
(d) SOUND: hits land on or about 20 ms before their frame and sit at most ~6 dB over the bed; effects level with the voice; bed 8-14 dB under the voice.
(e) HUE: the ground hue is 40+ degrees from the channel's last reel.

## Focus, structure, reason (owner, 27 Nov 2026; measured on the R-ref 27 Nov system-map reel)
The reel the owner wants to reach moves LESS than our 3D v7 (motion per frame ~11-13 vs 21; still frames 8-13 % vs 1 %) yet reads far more
designed. Quality comes from three things, not from more motion; every plan, every channel, every kit (2.5D, 3D, web, Turns Out) answers them:
1. FOCUS: one subject lit per beat (spotlight or colour world), everything else dimmed to ~20 % but kept as context.
2. STRUCTURE: a fixed frame the viewer can hold on to (a title that stays, a step pill "0N / 0M · NAME", numbered steps, one map or set
   that persists), so each beat has a place in the whole.
3. REASON: every camera move goes to the next thing in the story; no move for its own sake; a calm hold is allowed when the beat needs
   reading (a still 0.5-1 s is fine), motion is not a score to maximise.
Where it fits: tech 3D kit (spotlight + dimming instead of glow everywhere; a step pill; a fixed title; camera only between story
beats), tech/web node maps (the full grammar), Turns Out (spotlight on the part being fixed, step pill over the before/after spine).
The critic's Ambition pass asks these three for every reel.

## 2.5D map reels (owner, 27 Nov 2026, notes 1-6 on the tap-to-pay test; design/references.md "R-ref 27 Nov 2026" rules)
Every 2.5D map reel (tech, and web "how the browser does X") plans these on its card:
1. Moves 0.4-0.6 s with a quick ease, leaving on the spoken step number (no dwell); no line glow or flowing pulses; one short line draw per move (cause -> effect).
2. Zero glitches: every value continuous in t (no modulo wraps, no per-frame random, fades instead of instant swaps, no will-change layers); flights start from the real hold position. Output QA FLICKER passes on a 60 fps local capture before the render.
3. A ghost of the next card 0.5 s before the camera goes there; ambient life outside the cards (dust, sub-nodes drifting, light breathing).
4. Torch-like light wedges in each node's hue; faint sub-nodes, grid and dust fill the background; dim, low contrast, no blur stacks.
5. A whole-frame map per beat on the card: top band, middle subject, edges, background, empty zones (none), Instagram zones (bottom ~25 %, right edge) with background only.
6. The structure is the topic's shape (line, loop, tree; a hub only when there is one); the camera follows the action; the explained part stays in the middle safe area.
7. Elements come alive from their shadow, in two tiers (owner, 27 Nov 2026, chose "two tiers"; all through the reel):
   - Tier 1, main elements (cards, nodes, panels, key icons): the full build: the soft shadow lands first, then the element draws itself on above
     it (outline traces, fill and content arrive, a small settle), 0.3-0.5 s, overlapped in a cascade.
   - Tier 2, small things (lines, sub-node dots, labels, small icons): a light build: lines trace in, labels fade in with their shadow, about
     0.2 s, quiet. A label is readable the moment it is spoken.
   - Everything breathes once landed (light breathing, slow idle). Nothing appears without its build; only the subject being explained is lit
     (focus rule); the glitch check still passes (note 2).
Plus (owner, 27 Nov 2026, replaces "frame 0 is the whole map"): frame 0 is the real-life moment the topic is about, the thing viewers already know (a chat window with the reply streaming in, a phone at the till, a tag in a bag), readable at phone size with the hook line on screen; within about 2.5-3 s one quick pull-back (0.5-0.6 s) turns it into the map's first card (a match cut) with the next card's ghost showing; never open on an abstract map. A pause mark after every step number; all panel text 24 px+ at 1080 (or dropped).

## Motion-design pass (owner, 26 Nov 2026), part of every direction card and 3D plan
Before the critic sees a plan, the builder writes, per element and per set piece: its entrance (how it arrives), how groups stack or
cascade, how the set itself builds (boards, walls, floors are animated in, never pre-set), and its life after landing. Taken from the
owner's references (design/references.md), named per line. Nothing may simply appear.

## The card (all channels)
1. Hook: the tension or contrast SHOWN in the first second (a thing breaking, two things side by side, a number that should not be), not a label or a title.
2. Pacing curve: a new visual idea every 1.5-2 s; say where it speeds up (times) and where the ONE held pause sits (time, how long, why).
3. Camera: one named move per shot (push, pull, orbit, rack focus, whip, crane, macro slide), with the shot's times.
4. Light and mood: the key light, the dark share, the one accent colour and what it marks; where the light changes and why.
5. Type motion: the big kinetic headline every beat (a word or number at 120+ px on a 1080 frame), its entrance, its one accent word. Subtitles alone never carry a beat.
6. Transitions: each cut's kind and what causes it (a word, a motion, a match on shape).
7. Sound moments: the 3-5 hits the ear must catch (time, sound, what it lands on), the riser, the silence if any.
8. Rewatch moment: the one surprising moment a viewer would scrub back to see again (time, what happens, why it surprises).
9. Payoff: the last 2 s: what the viewer keeps (the frame, the number, the fix) and how it loops into frame 0.

## Tech: the defaults to avoid (from the gold reel's weak spots and the USB-C reel)
- One framing for the first 8 s (ai-memory r3; r4 fixed it with a low macro and a three-quarter view): change the view by 2.5 s.
- A soft stretch with no new idea (ai-memory 16.8-19.2 s) and a black empty lower third (12.0-13.4 s): plan the pause on purpose (line 2), never by accident.
- A caption over the hero's screen UI (24.6 s): the subject's text and the subtitles never share a place.
- USB-C: a lit grey floor and a pale wash (Output QA LOOK), the same cross-section for 10 s, a plain plastic object, a small subject in a big frame, bar charts for numbers, a fast camera smear with depth blur.
- A number that only appears: it must change on the spoken word (7 -> 4 GB) or count to it.

## Web: the defaults to avoid (from the gold reel's weak spots)
- A hook built word by word, so frame 0 shows one word (tabwiggle: "Why" until 1.2 s): the whole hook and the bug are on screen at frame 0.
- One still camera for the whole reel (tabwiggle 0-15 s): calm is right, but give each beat one deliberate move (a push on the bug, a pull back for the fix).
- The idea carried by 30 px subtitles after the hook leaves (tabwiggle 1.4-15 s): a kinetic headline each beat (+33 PX, WIGGLES 0, the fix's key word).
- The touch dot resting on a label between taps; a pointer line that ends like a cursor.
- The same black and mint look every day: the accent hue moves reel to reel (Output QA HUE); the black stays.

## Turns Out: the defaults to avoid (from the gold reel's weak spots)
- A hook that is a label ("Hard to read.") over a calm board: show the tension in the first second (the menu seen from across the counter, the words vanishing as the eye reaches them).
- One camera distance for 21 s (grey-text): a push into the problem, a pull back for the before and after.
- A 6 s payoff of one picture (grey-text 15-21 s): the payoff lands, holds 1.5-2 s, then loops.
- Small title lines (31 px) as the only type: one kinetic headline per fix (FIX 1 · DARKER at 120+ px on 1080).
- A voice line near the pace limit (render 2 read 4.55 words/s): shorter sentences, a breath after each.

- (owner, 24 Nov 2026, storage-gap) The starter copies the look, light, type and pacing of the gold reel, never its hero object or layout. The critic fails a reel whose main object matches any of our last 5 reels.

## Pack line (KIT session, 12 Dec 2026): style packs, REPORT-ONLY until Mon 21 Dec 2026
Why: "premium" had silently come to mean "Ref 42's style". A reel now takes ONE style pack per layer (transitions, sound, light, captions, look), completely; the pack's measured targets (design/packs/<id>.md) are copied into the card's lines, and the style-neutral core is checked beside it (design/packs/README.md).
- `Pack: ref-42` (every layer from the one pack), or per layer `Pack: transitions=ref-42 sound=ref-42 light=ref-42 captions=ref-42 look=ref-42`, or `Pack: none: <reason>`. Never a mix of parts of two packs inside one layer.
- Check: `node scripts/qa/pack-check.mjs <channel> <name>` prints which targets the reel's own measurements meet (MEET / MISS / NOT MEASURED; measurements: the studio-ear json and review/<ch>/<name>.measure.json). REPORT-ONLY (WARN): it never blocks a gate. On Mon 21 Dec the owner chat decides hard or keep (design/open-items.md).
