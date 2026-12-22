# showreel-91-btnwiggle (web TRIAL, post Thu 24 Dec 20:00 IST as an Instagram Trial by the client)

## REEL CARD (studio-handover)
IDEA: you tap Add to cart; the label turns "Adding…", then "Added", and each label resizes the button, so the quantity stepper beside it slides
  away from your thumb. Stack every label in one grid cell: the button keeps its widest size and nothing moves.
EXPERIMENT: length 13-15 s (second test after 83-email, 13 s, 2,261 reach); one variable, the rest is our usual mould.
CLIENT'S WORDS: 22 Dec 21:18 IST "Let's go all in on Web ... Don't be conservative, at this point each upload matters on web"; 22 Dec 00:28 IST
  "We still got 6% spare, use it now before reset at 4:30AM". 22 Dec 11:08 IST "mostly static" -> the button row acts on every line (HERO ACTS).
- New scene: scripts/explainer/91-btnwiggle.html (page-card world and kit blocks from 89-readjump).
TRIED AND REJECTED: dark-mode form boxes (color-scheme: done twice, 29/44, and the flash family is the Thu main reel's); keyboard covers the send
  button (interactive-widget: not in Safari); fixed px width as the fix (breaks with other languages).
STEP: local draft and checks, then BAR from the craft thread, cloud Draft, finish render, unhide.
NEXT: on pass: hidden false, trial-plan.json queue entry 2026-12-24 (first line "Button jumps when you tap it? 🛒").

## CLIENT
CURRENT DRAFT: finish render run 51161201063 (after Draft #1 run 51156764374 PASS 8032cba6)
CLIENT NOTES: 0 of 0 hold (no draft yet)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1, client 20 Dec 11:54 IST); no Good asked; web trial for Thu 24 (client 22 Dec: all in on web), client posts it as a Trial at 20:00 Thu 24

## SCOUT
SCOUT (23 Dec): topic = a button that changes its label on tap (Add to cart / Adding… / Added) resizes and shoves the buttons beside it; fix = every
  label in one grid cell (wiggle winner family).
FACTS: CONFIRMED MDN grid-area (mdn/content files/en-us/web/css/reference/properties/grid-area/index.md, read 23 Dec 2026): "specifies a grid item's
  size and location within a grid"; MDN visibility (.../visibility/index.md): hidden: "The element box is invisible (not drawn), but still affects
  layout as normal." Labels at grid-area 1 / 1 share one cell, the hidden ones keep it as wide as the widest.
DO NOT SAY: that a fixed px width is the fix; that browsers do this by themselves.
SCOUT: DONE 23 Dec

## LOCKED
- house look web-ink-vermilion: ink ground, vermilion only on the problem (title words, counter, missed-tap box), mint only for the fix (client pick B, 19 Dec).
- the code acts: "grid" and "1 / 1" fly from the code lines to the cell (client 17 Dec).
- text measured as drawn stays 36 px+ at 1080 (K12 type classes).
- still camera, one page card; the fix plays in place (Ref 49, client 20 Dec), and the main object acts through the whole story (client 22 Dec).
- no drawn hands: your thumb is a tap ring (client 16 Dec).
- topic from the November winner family: a fault the viewer felt on their own phone (growth audit 22 Dec).

## MANDATORY GATE (design/mandatory.md; builder's plan, filled from PREFLIGHT-ALL and the draft)
1. Topic: PASS: wiggle winner family: the button you tap resizes with its label and shoves the stepper; one fix; real CSS (MDN grid-area, visibility)
2. Frame 0: PASS: AUTO SUBJECT FILL: 45% at frame 0; HOOK BUG declared; frame 0 = "Adding…" just shrunk, the stepper mid-slide with streaks; fixed title from 0.0 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title above the card, captions at y .795 under it, the card (x 60-480) clear of the side buttons
4. No overlap: PASS: AUTO OVERLAP: none; UI CLEAN PASS; the code card takes the foot's place; code tokens land above the cell, never on the label
5. Motion: PASS: HERO ACTS 100 % acting (label swaps resize the button and push the stepper, missed tap, cell opens, lock, taps land, count goes up), a 5 % lean-in at the turn
6. Subtitles: PASS: live captions word by word (PL.captions), text 36 px+ as drawn
7. Voice: PASS: AUTO PREFLIGHT voice: 5 timed sentences, 34 words, voice ends about 13.7 s (reel 15 s, must end by 14.4 s), 3.0 words/s while speaking, 2.5 overall: fits; real voice pack on the local draft
8. Sound: PASS: thud + swish per jump, tick per tap, thud on the miss, swish on the turn, thud on the code, shimmer on "cell", pop on each count, resolve; effect cues +20 ms for N14
9. Payoff: PASS: labels change with the button and stepper perfectly still, the tap lands on the plus; keep frame with the formula and the send line
10. Facts: PASS: MDN grid-area, visibility (mdn/content, read 23 Dec 2026)
11. Post data: PASS: captions.json showreel-91-btnwiggle, channel web, postOn 2026-12-24 20:00, hidden true until the finish render; trial-plan queue 2026-12-24 added at unhide
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render run 51161201063 (finish=yes, parts=3, 23 Dec), Output QA PASS (issue #4435; WARN only: one-frame FLICKER around 8.5 s as tokens land), SOUND GATE -14.0 LUFS / -2.8 dBTP, R2 v/showreel-91-btnwiggle.mp4; full-size run51161201063 noted send; captions hidden false for Thu 24 Dec 20:00 IST (trial)
14. Cuts: PASS: AUTO FLOW: cuts 0; one page card, still camera with one lean-in
15. Dead runs: PASS: AUTO FLOW: dead runs none; labels keep cycling and the count keeps going up through the keep frame (declared HOLD only in the last 1.3 s)
16. Continuity: PASS: AUTO FLOW: continuity 78%; one page card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 56 of 58 animated elements have a cue (97%): ok

STILLS CHECK: APPROVED (web Thu 24 trial thread, 23 Dec): stills 0-12 s opened at 540x960: frame 0 "Adding…" mid-shove, every jump readable, missed-tap box at the old plus, cell opens mint, code card over the foot, button mint and locked, tap lands on the plus (2), keep frame formula + send pill under the card
PREMIUM: animation 8/10 (five real re-layouts, missed tap, cell opens, token travel, lock, count up), cleanliness 8/10 (UI CLEAN PASS, K12 type, one left edge), premium 7/10 (house look, one hot / one cool colour)

## SCRIPT
SCRIPT: TIMED 23 Dec 34 words, 13.07 s, 2.60 w/s (voice pack 1e2fe2682741, af_heart .9/.88; spoken 0.34-13.41 s, line 5 then moved +0.1 s to 11.5; last word 1.5 s before the end)
SCRIPT: Tap Add to cart, and the buttons jump. / Adding is shorter, so the plus runs from your thumb. / Stack every label in one grid cell. / Now nothing moves. / The widest label sets the width.

LOCAL DRAFT: PASS 8032cba6 voice 01c08a5b5b40 (showreel-91-btnwiggle; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-22T20:03Z, 167 s)
UI CLEAN: PASS (showreel-91-btnwiggle; 2026-12-22T20:01Z)
SCRIPT CLEAR: PASS (showreel-91-btnwiggle; 2026-12-22T20:01Z)
HERO IDLE: PASS (showreel-91-btnwiggle; 2026-12-22T20:02Z)
HERO ACTS: PASS (showreel-91-btnwiggle; 2026-12-22T20:02Z)

## CRITIC + BAR, local2 59386736 (craft thread, 23 Dec 2026 ~01:20 IST)
Opened all 21 frames of local1 (4.7 / 7.0 / 7.6 / 8.0 s at full size) and local2 6.8 / 7.0 / 7.6 / 8.0 s. The button acts on every line (labels shove the stepper, the tap misses the plus, labels stack in one cell, the button locks mint at its widest, the count ticks on the keep frame). Fixed on my notes: tilted empty code card + cut photo frame at ~7 s (scroll ends first, card lands straight with line 1 written); the grid token's doubled word and the dark type-in slab at ~7.6 s (source word leaves a gap, line 2 revealed by a clip).
BAR: HOLDS vs 82-signpad + ref-49 (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-91-btnwiggle.bar.jpg
CRITIC: READY (craft thread, 2026-12-23, local2 59386736: HERO ACTS 100 % on local1)
PREFLIGHT-ALL: PASS 8032cba6 (showreel-91-btnwiggle, 52 s)

## LAB lines (2026-12-22, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 104 px at 1080 wide, 2.3x the median word (46 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.5 s - inside the rule (1.5 s); references about 2.3 s; still share 0.39
- LAB ticks: 0.20 high-band ticks a second against 3.33 picture actions a second; 40 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +28 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -15.4 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +7.0 dB, mostly the voice)
- LAB effects against voice: -0.8 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 228 deg, saturation 42 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +28 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 40 % of actions have a hit, 0.20 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
