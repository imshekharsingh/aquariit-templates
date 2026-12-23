# Rebuild report, 6-7 Dec 2026 (client's go 5 Dec)

Outcome in one line: **neither rebuilt reel is ready to post.** Both are paused at the client's review (01:00 IST 6 Dec), and nothing more is being spent. The ledger (step 1) was merged at 18:38 IST on 5 Dec. Spend is roughly $37 on Turns Out and $30 on tech, plus the study, the ledger and coordination: about $70+ in all.

## Turns Out · showreel-c3-stretched-photo (planned for Sun 6 Dec, 14:00 IST)
- **Topic:** a LOST CAT poster whose square photo is squeezed into a wide box. The fix: crop to fill, never stretch.
- **Length:** 17.4 s (render 1), then 19.0 s (render 2). The v3 code on main (#2279) is 17.8 s and was never rendered.
- **Renders:** 2. Render 1 (run 47527951389) and render 2 (run 47553352958) both passed Output QA.
- **Ledger:** render 1 met 13 of 36 rows, render 2 met 21 of 36. Reviewer: CRITIC: NOT READY on v1 and v2 (review/c3/showreel-c3-stretched-photo.md). Still missed on v2:
  - no answer shown by 3 s
  - voice 69 % of the runtime, last word 1.7 s before the end
  - two stretches of 1.6 s with nothing new
  - overshoot on 29 % of moves
  - the camera push invisible (2 %)
  - breaths up to 0.78 s
- **3 biggest changes against the 5 Dec reel (open-hours):**
  1. paper ground with a serif hook instead of a card on a dark wall
  2. the red pencil line as the only transition (mark, wipe, 50 % proof, loop wipe)
  3. a fault seen at thumbnail size: 20.7-21.1 % against 7.5 %
- **Client's verdict (01:00 IST): "horrible".** On the frames:
  - about 60 % of every frame is empty beige paper
  - the poster is a thin strip
  - the cat is flat clip-art
  - the stretched and cropped versions look alike at phone size
  - every fix round added gadgets (circles, arrows, stripes, labels, a peek)
  - the topic is not a problem viewers have

## Tech · showreel-tech-stolen-device (planned for Mon 7 Dec, 14:00 IST)
- **Topic:** iPhone Stolen Device Protection (Settings > Face ID & Passcode > on; facts from Apple's page, Sources run 47528005119).
- **Length:** 17.6 s.
- **Renders:**
  - Render 1 (run 47552841017) failed Output QA on FLICKER only: one-frame flashes at 60 fps at four scene changes.
  - Render 2 (run 47558069423, after the motion-blur fix and draft 7 PASS) was still running when the client paused the work.
  - No reviewer has judged it.
- **Ledger:** not scored (no reviewer).
- **What it does meet:**
  - every scene change is a move, not a cross-fade (11 changes listed in the card)
  - length 17.6 s
  - loudness -14 LUFS
  - last word 1.4 s before the end
- **3 biggest changes against the 5 Dec reel (watch-unlock):**
  1. no cross-fades (T3b)
  2. 17.6 s against 15.5 s
  3. a topic colour key (T6)
- **Client's verdict: "horrible".** On the frames:
  - the "product" is a small flat dark phone on a black screen, carrying settings text of about 20 px that can't be read
  - the lower half is empty
  - ref 29 works because its product is a lit, detailed 3D object; ours is a dark box under a big headline

## Why it went wrong (owner chat's own account)
1. **We measured instead of looking.** The 36-row ledger turned taste into numbers. Builders and reviewers chased the numbers, and each miss got a patch. Nobody judged the frames at phone size against the reference, and the owner chat did not either until the client said so.
2. **Some ledger and look rules make empty frames.** "Object 72-82 % of the width" turns a wide poster into a strip. "Product 55-60 % of the width" gives a small slab. Size has to be judged by the share of the frame an object fills, not its width.
3. **Weak topic for Turns Out**, picked to fit the format rather than a viewer's real problem.
4. **The craft gap.** Simple code shapes (a clip-art cat, a flat phone) against rendered, lit objects in the references. More rules do not close it.
5. **Waste:** two Turns Out builders ran at once for a while (about $6). Fix rounds patched the designs instead of stopping them.

## What is kept
- The tech 60 fps flicker cause and fix: motion-blur sub-frames stepped one whole frame (#2276). It helps every tech reel.
- DT.pencil (scripts/channel3/design/core.js) as a move. The Turns Out design around it is not kept.

## For the owner
1. **Hold both reels:** no Turns Out post on 6 Dec and no tech post on 7 Dec. Neither has a READY marker, so the 21:00 IST rule holds them anyway. Web posts as normal.
2. **Before any new build, the owner chat writes a one-page method change for the client to read:**
   - looks first, at phone size, side by side with the reference
   - the ledger cut to a few rules (the hero fills the frame, one clear before and after, readable text, no empty frames)
   - size rules restated by the area of the frame
   - topics checked with the client first
   - nothing is built until the client has read it
