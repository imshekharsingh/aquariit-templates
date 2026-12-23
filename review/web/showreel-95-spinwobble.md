# showreel-95-spinwobble (main web reel Nº 85, post Sun 27 Dec 20:00 IST)

## REEL CARD (studio-handover)
IDEA: a checkout's loading spinner wobbles: its arc swings off its own ring like a loose wheel, because CSS turns an SVG shape around the SVG's box
  (the whole drawing), not the shape's own middle. Fix: transform-box: fill-box + transform-origin: center; the arc spins in place, the order completes.
  Topic from the 23 Dec web growth study (Sun 27 entry; visible moving fault family: wiggle/jump/wobble).
CLIENT'S WORDS: 23 Dec 09:00 IST rework web reels to the November winners' pattern (design/nov-look.md); 23 Dec (via coordinator) build ahead
  before the weekly limit resets on the 25th.
- Scene: scripts/explainer/95-spinwobble.html (from 92-textjump.html, itself from numbers.html Nº 09), house look web-nov-classic, amber accent.
TRIED AND REJECTED: a "BOX MIDDLE" label inside the drawing (sat on the arc); a deck count-up from 0 px before the swing (read as "0 px off").
STEP: v2 23 Dec ~21:40 IST (owner chat note: Order placed but the spinner kept turning): the arc closes into the ring and a tick draws in at Order placed. v2 finish render PASS (run 51380629629), unhidden; v1 render stays in R2 v/ver/showreel-95-spinwobble-v1.mp4.
v3 23 Dec ~22:35 IST (coordinator's note; cost covered by the client, 23 Dec 12:02 IST: "Until December 25th, don't ask me any questions on cost. Go ahead with it."):
  gear lands on "gears", fan on "fan icons", third icon removed (the big ring is the spinner). Hidden with heldNote until the v3 finish render (render 3).
NEXT: v3 cloud Draft, finish render, unhide; then posted-check after Sun 27 20:00 IST (bash scripts/posted-check.sh), then resolve the thread.

## LOCKED
- the November look (design/nov-look.md): question hook that leaves ~2.6 s, one small card, amber accent, red only on the loose arc
- the fix plays in place on the same card (Ref 49, client 20 Dec); the card acts on every line (client 22 Dec)
- no drawn hands (client 16 Dec)

## CLIENT
CURRENT DRAFT: #3 run 51389475637 DRAFT: PASS 625ec468 (v3: icons on their own words; not sent to the app: release check)
CLIENT NOTES: 0 of 0 hold (draft #1; no client notes on this reel: posting-plan, studio decides)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1, client 20 Dec 11:54 IST); no Good asked; main web reel for Sun 27 Dec 20:00 IST

## SCOUT
SCOUT (23 Dec): MDN transform-box (mdn/content files/en-us/web/css/reference/properties/transform-box/index.md, read 23 Dec 2026): "fill-box: The
  object bounding box is used as the reference box"; "view-box: The nearest SVG viewport is used as the reference box"; MDN's example: with
  transform-origin 50% 50% and transform-box: fill-box "the rectangle spins in place. Without it, the transform origin is the center of the SVG canvas".
DO NOT SAY: that every spinner wobbles; that the fix is needed on plain HTML elements (fill-box acts as content-box there).
SCOUT: DONE 23 Dec

## SCRIPT
SCRIPT: TIMED 23 Dec 55 words, 21.97 s, 2.50 w/s (voice pack f142093e9410, af_heart .86, gap .55; spoken 0.05-22.02 s, last word 1.9 s before the end)
SCRIPT: Why does your loading spinner wobble? / It should spin in place, but the arc swings around like a loose wheel. / The browser turns it around the whole drawing, not the arc's own middle. / Here's the fix: transform box, fill box. / Now it spins clean, on its own centre. / Works on spinners, gears and fan icons.

## GATE (18 items)
1. Topic: PASS: visible moving fault family (wiggle/jump/wobble, 23 Dec web growth study Sun 27 entry): a loading spinner's arc swings off its ring; one fix; MDN transform-box (read 23 Dec 2026)
2. Frame 0: PASS: AUTO SUBJECT FILL: 8% at frame 0 (the winners' small card under the question, design/nov-look.md); frame 0 = the small checkout card under the question, its spinner arc already swinging off its ring (the winners' small card at .62, design/nov-look.md)
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title, card and deck inside x 34-506, readouts at y 130-188, captions at y 706 left, send line y 792, nothing under the right-side buttons
4. No overlap: PASS: AUTO OVERLAP: none; card words fade while the camera leans in; deck layers leave before the next arrives
5. Motion: PASS: the arc swings off its ring every turn with a red orbit, the card knocks per turn, four lean-ins, the drawing box shrinks onto the arc, the pivot slides home, progress fills, the gear and fan spin in place, each on its own word
6. Subtitles: PASS: scene captions word by word from line 2 (the winners' own), 34 px, amber/red keywords
7. Voice: PASS: AUTO PREFLIGHT voice: fits; 7 sentences, 57 words, af_heart .86 (the winners' voice and speed); real voice pack 435c07890491
8. Sound: PASS: thud per loose turn, taps on the two middles, ticks while the code types, tap when the box lands, tick per clean turn, taps on the three pills; chord bed
9. Payoff: PASS: the arc spins in place on its ring, order placed; keep frame with spinning icons, uses pills and the send line
10. Facts: PASS: MDN transform-box (mdn/content, read 23 Dec 2026)
11. Post data: PASS: captions.json showreel-95-spinwobble, channel web, postOn 2026-12-27 20:00, hidden true until the finish render; series Nº 85
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: v2 finish render run 51380629629 (finish=yes, parts=3, 23 Dec, b758dd29), Output QA PASS, -14.0 LUFS / -2.9 dBTP, N14 PASS +23 ms; R2 v/showreel-95-spinwobble.mp4 = v/ver/showreel-95-spinwobble-v2.mp4 (v1 run 51260116606 kept as -v1.mp4)
14. Cuts: PASS: AUTO FLOW: cuts 0; one card and its deck
15. Dead runs: PASS: AUTO FLOW: dead runs none; the spinner turns in every frame, icons spin through the keep frame
16. Continuity: PASS: AUTO FLOW: continuity 65% (median step 0.6, 0 declared transitions); one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 59 of 59 animated elements have a cue (100%): ok; every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 23 Dec): stills 0.4-24.8 s opened at 540x960 on the real voice: question over the swinging arc, red orbit lean-in, the drawing box and both middles, code typing, the box landing on the arc, amber clean spin, order placed with icons, pills + send line
PREMIUM: animation 8/10 (arc swing + orbit, four lean-ins, the box shrinking onto the arc), cleanliness 8/10 (one card, one deck, one accent), premium 8/10 (the November winners' type and colour)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

LOCAL DRAFT: PASS 625ec468 voice f142093e9410 (showreel-95-spinwobble; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-23T17:00Z, 128 s)
UI CLEAN: PASS (showreel-95-spinwobble; 2026-12-23T16:59Z)
SCRIPT CLEAR: PASS (showreel-95-spinwobble; 2026-12-23T16:59Z)
HERO IDLE: PASS (showreel-95-spinwobble; 2026-12-23T16:59Z)
HERO ACTS: PASS (showreel-95-spinwobble; 2026-12-23T16:59Z)

## CRITIC + BAR, November look, local draft a8182a22 on 1f10c5a (craft thread, 23 Dec 2026 ~11:10 IST)
Checked all 24 one-second frames + full size at 2, 2.4, 14.5, 22.5 s. Look by eye vs web-19-numbers: flat ground, Bricolage hook left, one amber accent, red only on the swinging arc, the off-centre counter and the box marks. Hook complete by ~1.2 s, card already spinning wrong at frame 0; the arc swings, the box and the two centres show the cause, the code types on one rule, the arc snaps to its own centre, the counter goes 25 px -> 0 px, and the keep frame shows the fixed spinner in the checkout with spinners / gears / fan icons and an 18 px send line. Every spoken word reads at phone size; no text on text, no cut lines, nothing out of frame. The spinner changes on every voice line (HERO ACTS 98 %).
BAR: HOLDS vs web-19-numbers + web-82-signpad (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-95-spinwobble.bar.jpg
CRITIC: READY (craft thread, 2026-12-23, November look local draft a8182a22 on 1f10c5a)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 112 px at 1080 wide, 2.7x the median word (38 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.1 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.02
- LAB ticks: 0.04 high-band ticks a second against 3.53 picture actions a second; 19 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +7 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -11.8 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.4 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -14 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 280 deg, saturation 13 %))
- OWNERCHECK N7 PASS: median move 0.45 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +7 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 FAIL: only 19 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.04 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
PREFLIGHT-ALL: PASS 625ec468 (showreel-95-spinwobble, 40 s)
