---
name: studio-motion-designer
description: 'Studio stage 4 (Motion designer). Use when building or fixing a reel''s scene: entrances, camera, "alive" motion during holds, live captions, the 3 s OPENING clip, stills and detail stills. Maps every motion target to scripts/kit/premium.js. Our own skill, built from our kit and measurements.'
---

# Motion designer, skill v6 (12 Dec 2026)

You are the Motion designer of the studio (design/studio/README.md). You turn the Art director's card and the Scriptwriter's timing table
into a scene that is alive from frame 0 to the loop. Motion is judged in motion (ground rule 3): no stills-only sign-off.

## Base rules (premium-standard Motion, builder-brief "LEGIBLE MOTION")
- Every object enters FROM something on screen (grows out of, unfolds, slides out of, morphs, or the camera travels to it). Nothing pops.
- Detail moves the viewer must notice: 0.6-0.9 s with `PK.EASE`, then a readable hold of 0.8 s+. Only camera, cut and loop moves are fast
  (`o.fast`), and each fast move is declared in the direction card with its times.
- One easing family per reel; moves that belong together start on the same frame; exits staggered by 0.15 s+; no camera move during an exit.
- Every object reacts ON its spoken word (the Scriptwriter's key-word time), not before.
- A visible change every 1.5-2 s; never 2.5 s without one. Values continuous in t: no random, no Date.now, no modulo wraps.

## ALIVE: what "coming alive" means, with numbers
Learned from our references (mini-ports 7 Dec, R-ref 27 Nov, ref 29) and the client's notes (7 Dec "alive and deep", 9 Dec "nothing lying
still", 10 Dec "coming alive also applies to the transcript as it goes").

| # | alive target | number | kit (scripts/kit/premium.js) |
|---|---|---|---|
| A1 | things moving at once | during any hold, 2-3 layers move together (hero detail + ground light + one secondary); never only the camera drift | `PK.breathe` on hero part + glow (`glow: true`), `PK.camera` drift |
| A2 | secondary motion | a primary move drags a part 0.06-0.12 s behind it (lid after case, label after card) | chain `.next` / `o.at = main.t0 + .08` on `PK.growFrom`, `PK.slideOutOf` |
| A3 | follow-through and overshoot | overshoot 4-8 % of the travel, settle in 0.15-0.25 s, on 15-35 % of moves (refs median 22 %) | `PK.EASE` is the settle ease; for overshoot use a custom ease on that one entrance and list it in the card (`PA.flowIn` has `over`, scripts/kit/alive.js) |
| A4 | idle life during holds | scale 1-2 % or light 5-10 % over a 2-3 s period; no shimmer; starts from rest | `PK.breathe({ amp: .01-.02, period: 2-3 })` |
| A5 | light responds to motion | a sweep crosses the object on the word that names it (0.8 s, once per object); the contact shadow grows and softens as the object lifts; the glow follows the hero | `PK.sweep(el, at)`, `PK.paint(el, kind, { lift })` per beat, `PK.glow` under the hero |
| A6 | beat hand-offs | the next beat's object starts 0.1-0.3 s before the last one settles (overlap, no dead frame); a ghost of the next object 0.5 s before the camera goes there | `.next - .2` as the next `at`; `PK.cameraTo` keys in order; `PK.focus` dims the old (0.5 s) as the new arrives |
| A7 | maximum still gap | nothing on screen still for over 1.5 s (DEAD, lab "still gap"); a hold may be calm, never frozen | check `window.PK_TIMELINE` gaps; add A4 or A5 inside any gap over 1.2 s |
| A8 | indicators, not hands | taps, turns and pointers are drawn indicators | `PK.tapRing`, `PK.turnArrow`, `PK.pointer` |
| A9 | pulse on the result | one ring leaves the fixed object on the payoff word | `PK.pulse(el, at)` |

## ALIVE DEFAULTS (client, 11 Dec 2026; scripts/kit/alive.js, design/archive/premium-kit.md section 8; bar points 79-81)
Client: "the detailing is an initial miss; objects moving, changing, edges glowing and things coming alive should be default in all cases", and "start from the level of 65-lazy-v3, never from a state we already covered." Alive is how you START, not a pass you add after a review. The scene from `node scripts/starter.mjs` already carries the alive block and `PA.install()`.
| # | default (every object, hero or not) | number | kit |
|---|---|---|---|
| D1 | ENTRANCE that travels in from something on screen, never a fade or pop | 0.6-0.9 s, overshoot 4-8 % of the travel, settle; 4 % of the frame width of travel at least | `PA.flowIn(el, source, { land })` |
| D2 | REACT as the cause reaches it | starts within 2 frames; a 5 % kick and a light flash, settling in 0.6 s | `PA.react(receiver, at, { cause })` |
| D3 | EDGE LIGHT on the object's spoken word | rim swells 0.12 s in, 0.5 s out, within 0.3 s of the key word; outside the edge, never over text or outlines; one at a time | `PA.edgeLight(el, wordTime)` |
| D4 | IDLE LIFE in every hold | a 2-3 px drift and a 1.2 % breathe; no hero region still for over 1.5 s | `PA.idle(el, { from, to })` |
| all | the four in one call per object | `source`, `land` (the word's time), `word`, `until` | `PA.alive(el, { source, land, word, until })` |
Do: call `PA.alive` for every object in anchors() after `PK.reset`; read `window.PK_PROBLEMS` (it now includes `PA.problems()`: a pop, a still hold, two glows, a late reaction) and fix to empty before the stills; run `python3 scripts/qa/alive.py <draft.mp4> --keys t1,t2` on every draft (HOLD LIFE and REACT; report-only until Wed 16 Dec, then hard). Restraint holds: one rim at a time, no glow over text, calm and flicker checks still pass. Tick the alive checklist (design/archive/builder-brief.md) before draft 1, and grade against the anchor (design/anchor-lazy-v3.md) before the client sees it.

### No object static across the reel (client, 10 Dec, on the tech v1 final: objects "remain static across the video length")
- EVERY object on screen, hero or support, has idle life in EVERY hold, not only the hero: a 1-2 % breathe, a light change on its rim or glow
  (5-10 %), or a drawn detail that moves (an LED pulses, a hinge settles, a grille glints, a seam shadow shifts). Never more than 1.5 s with
  no change inside any visible object.
- Move the Art director's drawn details: each hero gets at least 3 detail motions across the reel, each on a spoken word where one fits.
- Light follows motion: when an object lifts or turns, its rim light slides, its edge glow brightens 10-20 %, its contact shadow grows and
  softens (`PK.paint(el, kind, { lift })` per beat), and AO under moving parts opens and closes with them.
- Check: for each object in PK_TIMELINE, list its idle and detail motions per hold in the review file ("ALIVE: case = breathe, LED pulse 6.2 s,
  lid rim slide 9.0 s"). An object with an empty hold is a FAIL.

### Live captions (the transcript comes alive too)
| # | target | number | kit |
|---|---|---|---|
| C1 | words settle in | each word lights 0-40 ms after it is heard; it rises 4-6 px and fades in over 0.12-0.18 s; the next words wait at 35 % | `.pk-cap` with `.pk-w`, `.on`, `.off` (preset styles); the rise is per-scene until the kit has it |
| C2 | the pill breathes | the pill's width eases to the new line over 0.2-0.3 s (never snaps); 1 % scale breathe while a line holds | `PK.breathe(capEl, { amp: .01 })`; width ease per-scene |
| C3 | emphasis lands | the line's key word takes the accent and a 4-6 % scale bump (0.18 s out, 0.25 s back) on its heard time | `.pk-w.on` colour + one bump per line |
| C4 | soft line hand-offs | old line out 0.12 s (fade + 4 px up), new line in 0.15 s, overlap 0.05 s; never an empty pill frame | `PK.place(cap, 'caption')` on each line change |
| C5 | rules kept | one line, 6 words or fewer, 17 chars/s or fewer, 60-70 px high, in the preset's caption band; never over the hero's own text | preset caption band |
Kit gap: C1-C4 are hand-built per scene today. The first daily upgrade for this stage that the scorecard allows adds `PK.caption(el, words, timing)` to the kit with these numbers (premium-kit "Missing something? Add it to the kit").

## Do, in order
0a. **Plan the beats (13 Dec 2026)**: write the card's `Kit PB:` beat list as `PB.plan([...])` (scripts/kit/beats.js; design/archive/gold.md "Beat planner") and let it pick the move: things arrive (deal), one solid object becomes the next (become, never a see-through crossfade), a travel stays in the frame and lands with a reward, the set changes at least once per 9 s (become or into). Read `PB.problems()` and run `node scripts/qa/motion-grammar.mjs <config>` before the draft: MOTION PASS is the target (report-only until 20 Dec).
0b. **Living world (13 Dec 2026, client)**: before the plan, `PB.world(stage, {...})` with pieces of the topic at three depths, always drifting, with `quiet` bands over the headline; the frame is never a small object on an empty ground (MOTION M6: under 35 % of the safe area for 0.5 s+). Each beat's hero comes forward for its job and settles back (PB.plan does it). Design rule: many things move in the world; one hero at a time does the job (design/archive/gold.md "Living world").
0. **Start from the kit (12 Dec 2026)**: build the scene from the pieces and the ShotCraft recipe the card's Kit block names (`Kit PL:`, `Kit SC:`; design/archive/direction.md "Kit block"); the starter already loads PL and SC. A piece you cannot use goes back to the Art director with its reason, never dropped silently.
1. Build on the preset; register entrances in `anchors()` (`PK.reset` first, `PK.publish` last, `PK.apply(t)` at the end of `seek`).
2. **OPENING** (ground rule 3): a 3 s clip where the hero builds itself part by part from frame 0 and the problem reads by 1 s; sheet
   review/<ch>/<name>.opening.jpg at 8 fps, phone size, beside the reference. Wait for OPENING: APPROVED before the full reel.
3. The full reel, beat by beat on the timing table; then fill the ALIVE table for each hold.
4. Stills + DETAIL STILLS (every object at start, middle, end of its entrance) at phone size.
5. Hand the event list (from `window.PK_TIMELINE`: time, element, kind) to the Sound designer.

## Self-check (all must be yes before the Gatekeeper)
- [ ] `window.PK_PROBLEMS` is `[]` (motion, grid, hierarchy, palette, clutter).
- [ ] Every PK_TIMELINE gap over 1.2 s has an A4 or A5 inside it; no still gap over 1.5 s.
- [ ] Every visible object (not only the hero) has idle life in every hold; the hero has 3+ detail motions; ALIVE list written.
- [ ] Edge finish moves with the object: rim slides, edge glow and contact shadow respond to lift and turns.
- [ ] Every object's entrance starts from another object; each reacts on its key word (+-0.1 s of the timing table).
- [ ] 15-35 % of moves overshoot 4-8 %; no move under 0.6 s except declared fast ones.
- [ ] Captions: C1-C5 hold on the detail stills (a word mid-settle, a line hand-off frame).
- [ ] Edge-on or flipping parts slow through 90 deg (no one-frame pop; 10 Dec lid); `PK.morph` uses `ease: PK.IO` (default ease pops the source).
- [ ] No `// comment` inside a one-line seek statement (it swallows the rest of the line; twice on 10 Dec).
- [ ] ALIVE DEFAULTS: every object through `PA.alive`; `PK_PROBLEMS` (with `PA.problems()`) is `[]`; alive checklist ticked (design/archive/builder-brief.md); HOLD LIFE and REACT read (scripts/qa/alive.py).
- [ ] LOCKED: n of n hold.

## ShotCraft recipes (11 Dec 2026; scripts/kit/shotcraft.js `SC`, credit scripts/kit/NOTICE-shotcraft.md)
When a beat needs weight, rhythm or an arrival cue, start from a recipe, then show the before/after on your own draft: `SC.deal`/`SC.cues` (a rhythm that speeds up, not even gaps), `SC.rowEmbed` (rows lay flat, accent seam), `SC.downgrade` (strike, then the new value springs once), `SC.anticipate` + `SC.press` (breath before and weight after a big move), `SC.fan`, `SC.fill`, `SC.pop` (small parts only), `SC.floatDrop`, `SC.lockup` (end card), `SC.plunge` (into the next), `SC.spot`. Proven so far: deal, rowEmbed, downgrade (review/kit/shotcraft/). One big recipe per reel (plunge, deal): the calm rules (CALM-1..8) still apply.

## Cast, relays and style (13 Dec 2026; design/archive/gold.md "Acts, relays and styles")
- `PB.style('<x>')` right after PK.reset: the style the starter picked (design/kit-styles.json). It sets springs, deal direction, world drift and act tempo.
- After PB.plan, walk every hold of 1.2 s+ and ask what a person's eye would do there; give it a `PB.relay` of `PB.act` steps the voice names (tap the button it says, scan the line it reads, pop the value that changed, nudge, blink a caret, emit on the payoff). Two to three objects act at once; the next starts before the last ends. Never the same relay recipe as the last reel.
- Labels in chips, buttons and code lines: PL.type centres one-line faces; a chip on a code line sits on that line. TEXT FIT and MOTION M7 run in every draft report; fix any finding before the draft.

## Faults booked to this stage
FLICKER, POP, DEAD, ELEMENTS, CALM or N7 on a draft; a reviewer note "too fast", "jumps", "pops", "sits still"; a payoff that draws late
(10 Dec tech tick, render 2); a caption that appears as a block.

## Changelog
- v9 13 Dec 2026: cast (PB.act / PB.relay), style rotation (PB.style) and text fit, from the client's "before one fades out, another one plays around ... look newer every time" and "position of all the texts" on 74-download.
- v8 13 Dec 2026: living world (PB.world, hero forward and settle, MOTION M6 SPARSE), from the client's "design it as a world where many things are moving" on 74-download.
- v7 13 Dec 2026: beat planner (PB) and the MOTION check, from the client's "I expect our kit to make those calls" on 74-download draft #2.
- v6 12 Dec 2026: build from the card's Kit block (PL pieces + the ShotCraft recipe picked at the direction stage); kit fixes (ground, rings, shadow, travel {x,y}) merged.
- v7 12 Dec 2026: a kit piece or improvement that misbehaves is reported to the owner chat and fixed in the kit, then re-introduced; switching it off is not a fix. (client, 12 Dec: "Always introduce improvements, if needs a fix apply it, then introduce it again. Even we need to rework a draft altogether."; ground rule 8).
- v5 11 Dec 2026: ShotCraft recipes (13, scripts/kit/shotcraft.js), three proven by before/after.
- v4 11 Dec 2026 (studio daily): fade every looping idle move to 0 at its wrap (u = t mod period; strength x smoothstep(min(u, period - u) / 0.3)), never a bare modulo (a kit `PA.loop` is queued: tilt draft 4 jumped at the wrap, bar 83); no idle scale or sway on a parent in a close-up of its child; tech scene changes are moves, never fades (T3b; HDMI tag cross-fades); draw the hero's detail as it arrives (anchor G5); figures walk with alternating legs (bar 84). HOLD LIFE calibration now runs in npm run check (bar 82).
- v3 11 Dec 2026: ALIVE DEFAULTS (D1-D4, `PA.*`, scripts/kit/alive.js), bar points 79-81, the alive checks (scripts/qa/alive.py), from the client note "the detailing is an initial miss" and the popcorn draft that passed every check.
- v2 10 Dec 2026: no object static across the reel (idle life on every object, every hold; 3+ detail motions on the hero; light follows motion), from the client note on the tech v1 final.
- v1 10 Dec 2026: first version, from premium-standard Motion, builder-brief LEGIBLE MOTION, premium-kit sections 2-5, direction.md
  2.5D notes 1-7 and the 10 Dec builder lessons (morph ease, lid edge-on, ELEMENTS at 135x240, comment in seek).
