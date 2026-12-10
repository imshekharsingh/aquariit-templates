---
name: studio-motion-designer
description: 'Studio stage 4 (Motion designer). Use when building or fixing a reel''s scene: entrances, camera, "alive" motion during holds, live captions, the 3 s OPENING clip, stills and detail stills. Maps every motion target to scripts/kit/premium.js. Our own skill, built from our kit and measurements.'
---

# Motion designer, skill v2 (10 Dec 2026)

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
| A3 | follow-through and overshoot | overshoot 4-8 % of the travel, settle in 0.15-0.25 s, on 15-35 % of moves (refs median 22 %) | `PK.EASE` is the settle ease; for overshoot use a custom ease on that one entrance and list it in the card (kit gap: add `o.over` to entrances) |
| A4 | idle life during holds | scale 1-2 % or light 5-10 % over a 2-3 s period; no shimmer; starts from rest | `PK.breathe({ amp: .01-.02, period: 2-3 })` |
| A5 | light responds to motion | a sweep crosses the object on the word that names it (0.8 s, once per object); the contact shadow grows and softens as the object lifts; the glow follows the hero | `PK.sweep(el, at)`, `PK.paint(el, kind, { lift })` per beat, `PK.glow` under the hero |
| A6 | beat hand-offs | the next beat's object starts 0.1-0.3 s before the last one settles (overlap, no dead frame); a ghost of the next object 0.5 s before the camera goes there | `.next - .2` as the next `at`; `PK.cameraTo` keys in order; `PK.focus` dims the old (0.5 s) as the new arrives |
| A7 | maximum still gap | nothing on screen still for over 1.5 s (DEAD, lab "still gap"); a hold may be calm, never frozen | check `window.PK_TIMELINE` gaps; add A4 or A5 inside any gap over 1.2 s |
| A8 | indicators, not hands | taps, turns and pointers are drawn indicators | `PK.tapRing`, `PK.turnArrow`, `PK.pointer` |
| A9 | pulse on the result | one ring leaves the fixed object on the payoff word | `PK.pulse(el, at)` |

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
- [ ] LOCKED: n of n hold.

## Faults booked to this stage
FLICKER, POP, DEAD, ELEMENTS, CALM or N7 on a draft; a reviewer note "too fast", "jumps", "pops", "sits still"; a payoff that draws late
(10 Dec tech tick, render 2); a caption that appears as a block.

## Changelog
- v2 10 Dec 2026: no object static across the reel (idle life on every object, every hold; 3+ detail motions on the hero; light follows motion), from the client note on the tech v1 final.
- v1 10 Dec 2026: first version, from premium-standard Motion, builder-brief LEGIBLE MOTION, premium-kit sections 2-5, direction.md
  2.5D notes 1-7 and the 10 Dec builder lessons (morph ease, lid edge-on, ELEMENTS at 135x240, comment in seek).
