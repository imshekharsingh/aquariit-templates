# Review: showreel-tech-hdmi-price (tech, hidden until CRITIC: READY)

Post Fri 11 Dec 2026 14:00 IST. Concept review/tech/showreel-tech-hdmi-price.concept.md (SCOUT: DONE, SCRIPT: TIMED 10 Dec). Direction card
review/tech/showreel-tech-hdmi-price.direction.md. Scene scripts/explainer/tech-hdmi-price.html (HTML seek scene, owner chat GO-HTML 11 Dec; base
tech-ear-note-v2's kit blocks, the scene itself is new), config scripts/explainer/tech-hdmi-price.json (capture noGpu), captions.json entry hidden: true.

## LOCKED (approved points; a later fix may not break any line)
1. Facts only from the concept; nothing from its DO NOT SAY list; the unlabelled cable is never shown failing (its signal ends on "?", "NO LABEL = NO PROOF").
2. Script as TIMED (36 words, 3 lines); voice af_heart speed 1.0.
3. Engine HTML seek scene with capture noGpu; tech finish layer = grade only (owner chat, 11 Dec).
4. Style frame and opening as approved (owner chat 11 Dec, 8/10): hero cross-section scaled, captions at y 70 %, strike-to-TESTED by about 3.5 s, rib texture, contact shadows.
5. LIGHT-LABEL (owner chat ruling 11 Dec, replaces the approved dark panel): the label tile and scan panel are a light printed label (#f2f3f1 -> #dfe3e1, ink #141a1b, deep green #1f8a4c ticks) with a 2-layer contact shadow; same layout and motion. Reason: HARMONY H4 (no waiver) and F7 light material.
6. Lead green #72cf8e and alert red #d56b5f (C 0.13, the palette hues; HARMONY H2 after draft 1).

## STYLE FRAME + OPENING (builder, 11 Dec)
Style frame: review/tech/showreel-tech-hdmi-price.style.png (13.75 s, the scan beat: "Check the LABEL.", the scan panel with three ticked rows,
both cables, $4 / $40 tags, 4K chip, "?" and the caveat line). Opening: the first 3 s at 60 fps, 1080 x 1920, no sound (local capture, simulated
voice timing; captions follow the real word times on the draft).
Builder's own score: 8/10 at 360 px. Weak spots: the jackets are clean tube shading without a surface texture; the plug heads are small
(the shell is 56 x 36 px); the lower 30 % is ground only (rules-tech T2, nothing below 75 %).
DETAIL: cable = coil (two loops), tube-shaded jacket (dark edge, body, mid tone, 2 px key highlight, 2 px lower shade), ribbed boot (4 ribs with
highlights), overmould with brass top-left edge, aluminium shell (L 0.80+ top) with a brass key line and 5 contact slots, a shell tip; tag = light
card, punched hole, string to the coil, price in Sora 800; tile = QR, ULTRA HIGH SPEED, CERTIFIED with a drawn tick; panel = QR x2, three rows with ticks.
ALIVE: cables unroll out of the coil from frame 0 (plug rides out on the tip), drop and settle 6 %, breathe 0.5 px on 3.4 s; tags swing on the
landings and their cues, sway 1.5 deg on 2.4 s; key light wanders 4 %; dust rises in the front layer; camera 4 % push on three layers 1 : 1.5 : 2.
window.PK_PROBLEMS []; no page errors.

Owner chat round 1 (11 Dec): style frame 8, opening 6.5. Fixes applied (round 2):
1. Hero fills the middle: coils 1.25x, jackets 14 css, plug heads 1.3x, rows 458 / 572 (spacing 114); captions moved to y 70 %; the hero runs y 44-66 %,
   still 60 % of the width (a uniform 1.3x would push the tags off the left edge and break the card's 55-60 % width).
2. Life in 1.0-2.8 s: camera push 1.00 -> 1.04 over 0.1-3.2 s; tags swing with a damped overshoot after each landing; a light sweep runs along both
   jackets on "cables"; a glint runs over each plug's contacts; then the compare line and "=". A change every 0.5 s or less.
3. Lighter set: the key light on the cables lifted (brass .17 over the pair), vignette .55 -> .40, lifted jacket body, a specular stripe (2 px) and
   a fine rib texture along each tube, contact shadows .80.
4. "=" sits on the compare line, between the two plugs, and leaves with it.
5. Strike drawn in 0.3 s from "ten" - 0.08 s; PRICE leaves in 0.14 s; TESTED rises letter by letter and is whole 0.55 s after the strike ends.
STYLE FRAME: APPROVED 11 Dec 2026 (owner chat, 8/10; re-shot after the layout move)
OPENING: APPROVED 11 Dec 2026 (owner chat, round 2 8/10)
Polish for the draft (owner chat): floor sheen + 11 % reflection of the lower cable below the hero; ambient lifted (edges #111617).

## DRAFT 1 (CI run 48689178056, 11 Dec): DRAFT: FAIL 4f6b1673, 11 pass / 3 fail
- PACE: payoff pause 1.84 s -> voice.at [0.5, 5.66, 11.8], reel 16.8 s.
- HARMONY: H2 p99 0.161 -> green #72cf8e, red #d56b5f; H4 0.56 -> LIGHT-LABEL (owner chat ruling). Local stills: PASS, H4 0.66.
- FLICKER 5.77-5.97 s (label slide), 13.17-13.30 s (row wipes), 14.57-14.80 s (tags leaving frame) -> 0.5 s slide declared in qa.flicker_ok
  (T3b type a), in-out row wipes, tags fall onto the floor and dim (never out of frame).
- Flash check (owner chat method, 270x480 grey, 30 fps draft): band/foot max 1448 px at 16.47 s (the tags flying back up in the loop), whole max
  2316 px at 16.50 s. Local draft-size capture after the fixes: band/foot 0 px, whole max 941 px at 6.27 s (the label slide).
