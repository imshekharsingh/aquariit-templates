# showreel-98-photoflash (web TRIAL, post Sun 27 Dec 20:00 IST as an Instagram Trial by the client; experiment 7, sound: voice + soft UI clicks, no music bed)

## REEL CARD (studio-handover)
IDEA: on a dark photo feed each picture starts as a blank box, flashes a pale blank, then pops in; fix: give the image its shape first
  (aspect-ratio, MDN) and a background in the photo's own colour (MDN background-color shows behind the img until it is drawn), so the box is
  already the right size and tone and the photo fades in on top.
CLIENT'S WORDS: 23 Dec 06:32 IST "Until December 25th, don't ask me any questions on cost. Go ahead with it." (coordinator: build Fri 25-Sun 27 trials).
- New scene: scripts/explainer/98-photoflash.html (from 96-ticker.html, the November look, design/nov-look.md; same look as Sun's main reel 95-spinwobble, so the one variable vs our trials is the sound).
- Topic from the web study's Thu 7 Jan slot ("Photos flash white one by one as they load"; flash family 4,017); the 7 Jan main slot needs a new topic. Sunday also carries the 14:00 winner repost (26-longname).
TRIED AND REJECTED: none yet.
NEXT: bar review, cloud draft, finish render, unhide; posted-check ~20:30 IST Sun 27.
STEP: build, local draft, bar review, cloud draft, finish render, unhide.

SCRIPT: TIMED 23 Dec 55 words, 22.76 s, 2.42 w/s (voice pack 248ebb9ac04d, af_heart .86, gap .55; spoken 0.03-22.80 s)

CURRENT DRAFT: #1 run 51319774122 DRAFT: PASS 567e69f7 (cloud, matches LOCAL DRAFT 567e69f7); finish render next

## LOCKED
- experiment 7: no music bed at all; the voice plus a soft UI click on every change (a brighter click per flash, softer per fixed photo, ticks for the rule, taps on the chips) (design/trial-plan.json ladder; Ref 49 RS-49-7)
- the November look (design/nov-look.md): question hook that leaves ~3 s, one small card, amber accent, red on the fault only

## CLIENT
CLIENT NOTES: 0 of 0 hold (no draft yet)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1); no Good asked; Sun 27 web trial, experiment 7 (client 23 Dec 06:32 IST: go ahead)

## SCOUT
SCOUT (23 Dec): MDN aspect-ratio (developer.mozilla.org/docs/Web/CSS/Reference/Properties/aspect-ratio): sets a preferred width-to-height
  ratio, so the image's box has its size before the file arrives. MDN background-color: painted behind the content; on an img it shows until the
  picture is drawn. The 2 / 1 in the code matches the drawn tiles; the caption says to use the photo's real ratio.
DO NOT SAY: that browsers paint images white by default (the pale flash is the empty box / page placeholder); that this makes images load faster.
SCOUT: DONE 23 Dec

## SCRIPT
SCRIPT: Why do your photos flash white as they load? / Each starts blank, flashes, then pops in. / On a dark page, every flash hurts your eyes. / Here's the fix: give each image its shape with aspect ratio, and a background in its own colour. / Now each photo fades in, calm. / Works on feeds, galleries and shops.

## GATE (18 items)
1. Topic: PASS: flash family (4,017): a feed every viewer scrolls; one fix; real CSS (MDN aspect-ratio, background-color)
2. Frame 0: PASS: AUTO SUBJECT FILL: 12% at frame 0 (the winners' small card at .62 under the question, design/nov-look.md); the photo card at .62 under the question, its photos already flashing in turn
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title and card inside x 34-506, captions at y 686 left, send line y 764
4. No overlap: PASS: AUTO OVERLAP: none; deck label above the captions; price pills inside the tiles
5. Motion: PASS: the feed reloads and each photo flashes in turn (red ring, HUD count); the card steps back for the code; the boxes keep their shape then wear their colour; the photos fade in with an amber ring; on "galleries" the photos swap places, on "shops" price pills drop in
6. Subtitles: PASS: scene captions word by word from line 2, 34 px, amber/red keywords
7. Voice: PASS: AUTO PREFLIGHT voice: fits; 6 sentences, af_heart .86 (the winners' voice and speed)
8. Sound: PASS: experiment 7: no bed; a click per flash, a softer click per fixed photo, ticks while the code types, taps on the chips
9. Payoff: PASS: the photos fade in on their own colour with no flash; keep frame with chips, the shop prices and the send line
10. Facts: PASS: MDN aspect-ratio + background-color (read 23 Dec 2026)
11. Post data: PASS: captions.json showreel-98-photoflash, channel web, postOn 2026-12-27 20:00, hidden true until the finish render; trial
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render run 51321752435 (finish=yes, 23 Dec), Output QA PASS (issue #4684), -13.9 LUFS, -2.9 dBTP; R2 v/showreel-98-photoflash.mp4 (35 MB), v/ver/showreel-98-photoflash-v1.mp4; full-size frames looked at (fullsize-run51321752435, send)
14. Cuts: PASS: AUTO FLOW: cuts 0; one screen and its deck
15. Dead runs: PASS: AUTO FLOW: dead runs none; a reload every few seconds
16. Continuity: PASS: AUTO FLOW: continuity 65% (calm web line); one screen from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; each flash is .3 s on one tile, staggered (not a full-frame strobe)
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 60 of 60 animated elements have a cue (100%): ok; every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (web trial thread, 23 Dec): stills 0-23 s opened at 540x960: the card under the question with photos flashing in turn, red rings, 4 flashes deck, the code with the caret and highlight, the boxes in their colours, the calm fade with amber rings, photos swapping, prices, send line clear
PREMIUM: animation 8/10 (staggered flashes, colour-first boxes, the swap and the prices), cleanliness 8/10 (one screen, one deck, one accent), premium 8/10 (the November winners' type and colour; duotone drawn photos)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

LOCAL DRAFT: PASS afa1c136 voice 248ebb9ac04d (showreel-98-photoflash; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-23T16:09Z, 133 s)
UI CLEAN: PASS (showreel-98-photoflash; 2026-12-23T16:08Z)
SCRIPT CLEAR: PASS (showreel-98-photoflash; 2026-12-23T16:08Z)
HERO IDLE: PASS (showreel-98-photoflash; 2026-12-23T16:08Z)
HERO ACTS: PASS (showreel-98-photoflash; 2026-12-23T16:08Z)

## CRITIC + BAR, local draft ce4a2c3e (independent critic, 23 Dec 2026)
How I looked: the scene at 1080x1920 (540x960 at 2x, real voice via setVoice, pack 248ebb9ac04d; DUR 24.298 s) at 0, 0.5, 1.5, 3, 3.6, 4.5, 6, 7.2, 8, 9.6, 10,
11.5, 12, 13.2, 14, 15.5, 16, 16.6, 17, 17.6, 18, 18.8, 20, 20.8, 21.5, 22, 22.4, 23, 24, 24.3 s; a state log every 1/60 s through the broken reload 3.45-4.6 s,
the "shape" reload 12.85-13.75 s, the "colour" reload and card return 16.1-17.4 s, the swap and prices 20.9-22.6 s and the end 22.75-24.3 s. Sound read from
oqa.txt, sound.log, cues.json and the LAB; NOT heard by ear. I built no part of this reel. Hand-off taken from LOCAL DRAFT: PASS ce4a2c3e.
LAB: the draft's LAB lines all read "not measured" because scripts/qa/ref-lab.py coverage_lines() formats bed_db = None on a reel with no music bed (line 721,
TypeError) -> Gatekeeper/kit: guard it, or every experiment-7 reel misses the motion floor as "not measured". I re-ran the same lab with that print skipped:
still share 0.22, 2.51 picture actions/s, median move 0.33 s, longest gap 2.5 s, gaps 3.3-5.8, 7.5-9.2, 9.9-11.1, 11.1-12.8, 14.5-15.6, 16.2-17.8, 19.7-21.0 s;
sync +21 ms (late by 1 ms of the rule), 70 % of actions with a hit in 80 ms, effects -10.5 dB under the voice, no bed found (lock holds).
CLIENT NOTES: 0 of 0 hold (no draft shown)
What holds: frame 0 is the fault mid-action (two tiles flashing pale with red rings under "Why"); the flash reads as a flash at phone size (0.3 s pale #cfcac1
box per tile, staggered 0.22 s, red ring, red header); hook leaves 3.25-3.6 s and the card rises 3.50-3.95 s with no deck overlap (deck stays 13+ px under the
card every frame 16.85-17.17 s); code facts right (aspect-ratio 2 / 1 matches the 200x100 tiles; background behind the img until drawn, MDN); "colour" reload
16.19 s shows the four tints, then each photo fades 0.45 s with an amber ring; end frame 24.3 s rests on the payoff (photos in, prices, three chips,
caption two lines, send line ~30 css px clear). Photos: sun-over-hills and mug read as pictures at 360 px; the mountain (one diagonal) and the skyline
(dark bars) read as abstract shapes.
Faults:
- MOTION floor missed: still share 0.22 (rule 0.15 or less) -> MOTION 6 at most. Idle holds: 7.8-9.2 s (one reload's flashes end 7.8 s, next 9.23 s),
  11.1-12.9 s (only the code types), 13.9-16.2 s (card idle while "aspect ratio, and a background" is said), 19.55-20.5 s (calm loop gap 18.39 -> 20.51 s).
- 21.25-21.6 s (centre of the frame, on the hero): the "galleries" swap sends all four tiles diagonally through the centre at once; at 21.43-21.5 s they pile
  into one overlapping stack (crop t021.50). Reads as a collision, not a re-order.
- 16.85-17.12 s: the code deck shrinks (162 -> 132 px) while the code is still at full opacity, so the closing "}" is cut by the deck's bottom edge (17.0 s).
- Code vs picture: `img { background: #8e6232; }` gives every image the same colour, while the voice and the tiles say each photo wears its own colour.
- Sound (not heard): 39 of 101 cues survive the density limit, so not every flash clicks (4 taps in 0.66 s per reload exceed 4/s together with the typing ticks).
DRAFT REVIEW (independent critic, 2026-12-23): GRADE: STORY 8, LOOK 7, MOTION 6, SOUND 7, CLARITY 7 = 35/50 (sheet 18 Dec; weakest: MOTION, still share 0.22,
idle 13.9-16.2 and 19.55-20.5 s; t 0.0 fault first, 3.5 flashes in turn, 16.19 tints, 17.3 calm fade, 21.43 swap pile-up, 24.3 payoff end; vs its card);
PREMIUM 7/7/7; REF PATTERNS: 4 of 4 (Nov look, Ref 49 RS-49-7 clicks with no bed, keep frame 22.6-24.3 s, named send line 20.6 s); LOCKED: 2 of 2 hold
(no bed: LAB finds none; UI clicks present, though thinned: see fix 5)
FIX (6 items):
1. Motion floor: add reloads in the idle holds: a broken reload on "flash" (~8.35 s) between 6.83 and 9.23 s; a fixed reload on "give" (~11.9 s) and on "ratio"
   (~14.0 s); a calm reload at ~19.6 s so the loop runs every ~1.1 s from 17.27 s to the end; re-run the lab until still share <= 0.15 -> Motion designer
2. 21.25-21.65 s: replace the diagonal swap (tile i -> 3-i) with a one-slot clockwise rotation (0->1->3->2->0) so no tile crosses another; keep 0.55 s -> Motion designer
3. 16.8-17.15 s: end the code's window before the deck shrinks (cd fade out by A.on-0.5) or hold the deck at 162 px until cd is 0; the "}" must never be cut -> Motion designer
4. Code: show the per-photo colour, e.g. `background: var(--tint);` with a one-line `<img style="--tint:#8e6232">` (or a comment "each photo: its own colour")
   so code and tiles agree -> Scriptwriter / Art director
5. Sound: thin the typing ticks to one per code line (5) so the density budget keeps a click on every flash and every fixed photo; pull hits 20-40 ms earlier
   (LAB +21 ms) -> Sound designer
6. Minor, LOOK: give p2 a clear peak (triangle + snow cap) and p3 lit windows so all four read as photos at 360 px -> Art director
Also: guard ref-lab.py line 721 (bed_db None) so the LAB measures no-bed reels -> Gatekeeper (kit)
BAR: BELOW vs web-82-signpad + ref-49 (reviewer: independent critic session, not the builder, 2026-12-23): picture Y, hierarchy Y, finish N, start Y, end Y, acts N; sheet review/web/showreel-98-photoflash.bar.jpg; weaker: finish (21.43 s tiles pile up through the centre; 17.0 s "}" cut), acts (still share 0.22, the card idle 13.9-16.2 and 19.55-20.5 s)
CRITIC: NOT READY (independent critic, 2026-12-23, November look local draft ce4a2c3e: motion floor missed 0.22 still share; swap pile-up 21.43 s; fixes 1-5)
HAND-OFF (critic, 23 Dec): NOT READY at 35/50; 5 fixes (1-3 Motion designer, 4 Scriptwriter/Art director, 5 Sound designer) + 1 minor; lab crash on no-bed reels for the Gatekeeper; bar sheet 0.5 / 16 / 24 s; LOCKED: 2 of 2 hold.

## CRITIC + BAR round 2, local draft b9ca0e73 (independent critic, 23 Dec 2026)
How I looked: the scene at 1080x1920 (540x960 at 2x, real voice via setVoice, pack 248ebb9ac04d; DUR 24.298 s) at 0, 0.5, 2.5, 3, 4.5, 6, 8.3, 10, 11.4, 12, 14, 15.3,
16, 16.5, 17, 17.3, 18, 20, 21.4, 22, 23, 24, 24.2 s; frames every 1/60 s through a broken reload 8.2-9.0 s, the code exit + first calm reload 16.75-17.45 s, a calm
reload 18.3-18.95 s and the re-deal 21.05-21.85 s; a per-frame log of the four photos' opacity 16.6-24.3 s. LAB from lab-full.txt; sound NOT heard by ear. I built no
part of this reel. Hand-off taken from the BUILDER note (LOCAL DRAFT: PASS b9ca0e73).
CLIENT NOTES: 0 of 0 hold (no draft shown)
Round 1 fixes: 1 HOLDS (still share 0.13, 2.52 picture actions/s, median move 0.33 s: motion floor met); 2 HOLDS (21.2-21.65 s one-slot clockwise turn at half size, no
tile crosses another, reads as a deal); 3 HOLDS for the "}" (code gone by 16.80 s, before the deck shrinks) but see new fault B; 4 HOLDS (`background: var(--tint);`
with the per-photo comment); 5 HOLDS on paper (LAB +11 ms, inside N14); 6 HOLDS (snow-capped peak and lit windows read as photos at 360 px). Broken reloads (8.2-9.0 s)
are clean: staggered pale flashes, red rings, counter steps.
New faults caused by the fixes:
A. Calm reloads blink the hero. Each calm reload (17.30, 18.40, 19.50, 20.60, 21.70, 22.80 s) drops ALL FOUR photos from opacity 1.00 to 0.00 in one frame, to flat tint
   boxes, then fades them back one by one 0.22 s apart. The four photos are never all up together for more than ~0.05 s until 23.9 s. At phone speed the card goes flat
   every 1.1 s for 6 s, under "Now each photo fades in, calm" and "0 flashes": the payoff reads as the card flickering. Worst at 21.65 -> 21.68 s: the re-deal lands and
   is wiped in the next frame, so the new order is never seen; and the shop prices (22.0 s) land on flat boxes.
B. 16.78-17.22 s (0.44 s, centre band): the deck sits empty under the card (code gone, "0 flashes" not in until ~17.22 s), with "SHAPE AND COLOUR FIRST" then "THE PHOTO
   FADES IN" labelling nothing.
C. LAB longest gap 2.3 s (3.5-5.8 s) and gaps 8.5-9.7, 9.9-11.1, 11.1-12.2 s over 1.0 s (M6); the frames show staggered single-tile flashes there, so read as small but present.
SEEN ONLY FRAME BY FRAME: 21.38-21.42 s the four half-size tiles cluster near the centre with wide empty card around them (no overlap).
DRAFT REVIEW round 2 (independent critic, 2026-12-23): GRADE: STORY 8, LOOK 7, MOTION 6, SOUND 7, CLARITY 7 = 35/50 (sheet 18 Dec; weakest: MOTION, M7: four-photo
hard blink on the hero every 1.1 s 17.30-22.80 s, re-deal wiped 21.68 s; M6 gaps 3.5-5.8 s; t 0.0 fault first, 8.3 flashes in turn, 16.0 code, 17.25 calm card, 21.5
re-deal, 24.2 payoff end; vs its card); PREMIUM 7/7/7; REF PATTERNS: 4 of 4 (Nov look, Ref 49 RS-49-7 clicks with no bed, keep frame 23.9-24.3 s, send line); LOCKED: 2 of 2 hold
FIX (3 items):
1. 17.30-22.80 s: calm reloads must not blink. Let a reload never cut a shown photo to 0: either (a) reload ONE tile per beat in a rolling order (tile k at A.on + 0.55 k),
   its photo fading out 0.15 s to its tint and back in 0.45 s, the other three staying up; or (b) keep all four but fade out 0.15 s and space reloads 2.2 s so all four
   photos rest together at least 0.8 s each cycle. No reload from galleries-0.15 s to shops+0.9 s, so the new order (21.65 s) and the prices (22.0-22.6 s) sit on full photos. -> Motion designer
2. 16.78-17.22 s: no empty deck: bring "0 flashes" in (opacity + 8 px rise, 0.3 s) starting as the code leaves (A.on-0.55), or keep the code until the deck shrinks back; the label changes with it. -> Motion designer
3. 3.5-5.8 s: add one card action between the reloads (e.g. the "4 flashes" counter ticks with a 1.06 scale pop per flash, or the deck's red underline grows per flash) so no stretch passes 1.0 s with nothing new. -> Motion designer
BAR: BELOW vs web-82-signpad + ref-49 (reviewer: independent critic session, not the builder, 2026-12-23): picture Y, hierarchy Y, finish N, start Y, end Y, acts Y; sheet review/web/showreel-98-photoflash.bar.jpg; weaker: finish (17.30-22.80 s all four photos blink to flat boxes every 1.1 s, the re-deal wiped at 21.68 s; 16.78-17.22 s empty deck)
CRITIC: NOT READY (independent critic, 2026-12-23, November look local draft b9ca0e73: calm-reload blink 17.30-22.80 s; empty deck 16.78-17.22 s; fixes 1-3)
HAND-OFF (critic round 2, 23 Dec): NOT READY at 35/50; 3 fixes, all Motion designer (1 and 2 are new faults from the round-1 reload and code-exit fixes, not visible in round 1); round-1 fixes 6 of 6 hold; bar sheet 0.5 / 16 / 24 s; LOCKED: 2 of 2 hold.

## CRITIC + BAR round 3, local draft 4521f436 (independent critic, 23 Dec 2026)
How I looked: the scene at 1080x1920 (540x960 at 2x, real voice via setVoice, pack 248ebb9ac04d; DUR 24.298 s) at 0.5, 2.5, 4.9, 6, 8.3, 11.5, 14, 16, 16.5, 16.95,
17.3, 18, 19, 20, 21.4, 21.6, 22, 22.6, 23.4, 24, 24.2 s; a per-frame state log (photo opacity, pop scale, flash, ring, tile ground) every 1/60 s through the broken
reload 4.4-5.5 s and 16.6-24.3 s (calm reloads, re-deal, prices, end); MP4 frames at 0, 0.5, 1.6, 4.85, 5.05, 8.7 s to confirm the draft matches the scene. Sound NOT
heard by ear. I built no part of this reel. Hand-off taken from the BUILDER note (LOCAL DRAFT: PASS 4521f436).
CLIENT NOTES: 0 of 0 hold (no draft shown)
BLOCKER (new, from the round-2 edit): scripts/explainer/98-photoflash.html line 158: the pop-in edit appended its comment "// broken: the photo pops in" BEFORE the
rest of the line, so `.fl` opacity, `.ring` opacity and the ring colour are never set. Result in the MP4: NO pale flash and NO ring anywhere in the reel. Frame 0
(was: two tiles flashing pale with red rings) now shows nothing flashing; each broken reload (e.g. 4.70-5.55 s, 8.2-9.0 s) is all four tiles going to empty rows
at once, then photos popping in one by one - the "flash white" the hook asks about is never shown, while the HUD counts FLASHES 10 -> 24 and the deck says "4 flashes".
The amber "lands" ring on fixed loads is gone too. The reel's subject is missing; the counter claims flashes the viewer cannot see.
Round 2 fixes: 2 HOLDS ("0 flashes" enters 16.70-16.83 s as the code leaves; deck never empty). 3 HOLDS as motion (extra reload ~4.7 s, pop-in zoom 1.16 -> 1 reads
at phone size) but it is now the only broken-load cue because of the blocker. 1 PARTLY: no all-four blink any more, re-deal 21.03-22.37 s rests on four full photos
and the first three prices land on photos, BUT:
A. 17.83-21.03 s and 22.37-24.10 s the rolling one-tile reloads overlap (1.1 s spacing, 0.22 s stagger, 0.2 s out + 0.45 s in): at every frame at least one photo is
   at 0-0.45 opacity, usually two below full. Under "Now each photo fades in, calm" the card never rests for 3.2 s; at phone speed it reads as photos dimming in a
   constant shimmer, not calm. All four full only 17.10-17.80, 21.03-22.37 and 24.10-24.30 s (0.2 s at the end).
B. 22.37 s a reload starts while the last price ($12, 22.30-22.66 s) is still landing: tile 0 dims under its price at 22.4-22.6 s; 22.6 s frame shows $12 on a
   half-faded tint box.
C. The end frame is reached by a fade still finishing at 24.07 s: the last frame is four full photos with prices (holds), but the keep frame is 0.2 s, not a rest.
DRAFT REVIEW round 3 (independent critic, 2026-12-23): GRADE: STORY 6, LOOK 6, MOTION 6, SOUND 6, CLARITY 5 = 29/50 (sheet 18 Dec; weakest: CLARITY - the fault
(pale flash) is never on screen, t 0.0-16.0 s; STORY - hook "flash white" unanswered by the picture; LOOK - red rings and amber rings gone; MOTION - calm section
shimmers 17.83-21.03 / 22.37-24.10 s; SOUND - brighter "flash" clicks now play over no flash (not heard); t 0.5 hook, 4.9 empty rows, 16.95 0 flashes, 21.4 re-deal,
24.2 payoff end; vs its card); PREMIUM 6/6/6; REF PATTERNS: 4 of 4 (Nov look, Ref 49 RS-49-7 clicks with no bed, keep frame 24.1-24.3 s (short), send line);
LOCKED: 2 of 2 hold
FIX (4 items):
1. Line 158: move the comment to the end of the line (or onto its own line) so `.fl` opacity, `.ring` opacity and `.ring` boxShadow are set again; confirm at 0.0,
   4.8 and 8.5 s that each tile shows the 0.3 s pale #cfcac1 flash with a red ring, and at 17.3 s the amber ring -> Motion designer
2. 17.83-24.10 s: calm reloads must leave rests: at most one photo down at a time and all four full at least 0.6 s between reloads (e.g. reload spacing 1.1 s with
   stagger 0 per beat = one tile per beat, or keep the stagger and space beats 2.0 s); re-run the LAB, still share <= 0.15 -> Motion designer
3. 22.37 s: start the post-price reload after the last price lands (>= shops + 0.75 = 22.66 s) -> Motion designer
4. End: finish the last calm reload by DUR - 0.8 s (23.5 s) so the end frame rests 0.8 s on four full photos with prices -> Motion designer
BAR: BELOW vs web-82-signpad + ref-49 (reviewer: independent critic session, not the builder, 2026-12-23): picture N, hierarchy Y, finish N, start N, end Y, acts Y; sheet review/web/showreel-98-photoflash.bar.jpg; weaker: picture/start (no pale flash or ring anywhere: t 0.5 frame shows a calm loading card, not the fault), finish (17.83-21.03 / 22.37-24.10 s constant one-tile dimming under "calm"; 22.4-22.6 s price on a fading tile)
CRITIC: NOT READY (independent critic, 2026-12-23, November look local draft 4521f436: flash and rings not drawn (line 158 comment swallows them); calm section never rests; fixes 1-4)
HAND-OFF (critic round 3, 23 Dec): NOT READY at 29/50; 4 fixes, all Motion designer (1 is a new blocker from the round-2 pop-in edit; 2-4 are what the round-2 calm-reload fix left); round-2 fixes 2 and 3 hold, 1 partly; bar sheet 0.5 / 16 / 24 s; LOCKED: 2 of 2 hold.

## CRITIC + BAR round 4, local draft 52946563 (independent critic, 23 Dec 2026)
How I looked: the scene at 1080x1920 (540x960 at 2x, real voice via setVoice, pack 248ebb9ac04d; DUR 24.298 s) at 0.0, 0.5, 2.5, 4.8, 4.9, 6, 8.5, 8.6, 11.5, 14, 16, 16.5,
17.3, 18.0-18.6, 19.3-19.9, 21.4, 22.6, 23.2, 23.6, 24, 24.25 s; a per-tile state log (y offset, photo opacity, ground) every 1/60 s 17.9-20.2 s through both scrolls; MP4 frames
at 0.0, 4.85, 8.5, 18.10, 18.20, 19.53, 23.2 s match the scene. Sound NOT heard by ear (LAB/meters only). I built no part of this reel. Hand-off taken from the BUILDER note (LOCAL DRAFT: PASS 52946563).
CLIENT NOTES: 0 of 0 hold (no draft shown)
Round 3 fixes: 1 HOLDS (pale #cfcac1 flash + red ring on the loading tile at 0.0, 4.8-4.9, 6.0 and 8.5 s; HUD FLASHES counts what is seen; amber ring on fixed loads 17.3 s and on
each scrolled-in row). 2 HOLDS (no dimming cycle: scroll 1 17.87-18.27 s, scroll 2 19.13-19.53 s, full rests 18.63-19.13 and 19.97-21.0 s; at most one row down at a time).
3 HOLDS (last reload 22.85-23.5 s, after $12 has landed; price stays on its tint box). 4 HOLDS (end rests on four photos with prices 23.5-24.3 s = 0.8 s).
Rounded tile corners intact through the 1.16 pop-in (8.6 s, clip-path) and the re-deal (21.4 s).
New, small (3 frames each, read as "the new row loads" at phone speed, not as a fault): the row that wraps does not scroll in. The bottom slot sits empty 18.07-18.17 /
19.40-19.50 s, then two full-opacity tint boxes appear in one frame at 18.20 / 19.53 s; and the leaving row's photos fade to tint while still visible 18.00-18.17 / 19.33-19.50 s
(a feed does not unload a photo as it scrolls off).
DRAFT REVIEW round 4 (independent critic, 2026-12-23): GRADE: STORY 7, LOOK 7, MOTION 7, SOUND 7, CLARITY 7 = 35/50 (sheet 18 Dec; t 0.0/4.8/8.5 flash + red ring answer the hook,
16.95 0 flashes, 18.0-19.9 calm scroll, 21.4 re-deal, 23.5-24.3 rest; vs its card); what keeps it from 8: flat small duotone tiles beside the bar's big lit hero, and the row wrap
snapping in instead of scrolling; SOUND from meters only (hits median +28 ms late). PREMIUM 7/7/7; REF PATTERNS: 4 of 4 (Nov look, Ref 49 RS-49-7 clicks with no bed, keep frame 23.5-24.3 s, send line); LOCKED: 2 of 2 hold
FIX (3 items, booked, minor; 1-2 are one-line and should go in before the finish render, a still check at 18.10/18.20/19.53 s is enough):
1. 18.20 / 19.53 s: bring the wrapping row in from below during the same 0.4 s scroll (sy from +224 to +112 relative to its slot; the grid clip hides it), so no box appears in one frame -> Motion designer
2. 18.00-18.17 / 19.33-19.50 s: keep the leaving row's photos at full opacity until it is out of the grid (start its reload at c + 0.4 s, when hidden) -> Motion designer
3. hits median +28 ms late (LAB): pull cues a further 0.03-0.05 s early; the owner chat hears the finish draft once by ear (clicks bright on flashes, soft on fixed loads, no bed) -> Sound designer
BAR: HOLDS vs web-82-signpad + ref-49 (reviewer: independent critic session, not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-98-photoflash.bar.jpg
CRITIC: READY (independent critic, 2026-12-23, November look local draft 52946563)
HAND-OFF (critic round 4, 23 Dec): READY at 35/50; round-3 fixes 4 of 4 hold; 3 minor booked fixes (1-2 Motion designer, row wrap 18.2/19.5 s; 3 Sound designer timing + one ear check); bar sheet 0.5 / 16 / 24 s; LOCKED: 2 of 2 hold.

## CRITIC confirm, local draft 567e69f7 (independent critic, 23 Dec 2026)
How I looked: scene at 540x960 @2x with the real voice (setVoice, pack 248ebb9ac04d; DUR 24.298 s), per-tile y / photo opacity / ring logged every 1/60 s 17.4-21.8 s, frames every 1/30 s, plus 24.25 s;
MP4 frames at 17.93, 17.97, 18.20, 19.75, 21.27 and the last frame match the scene. Sound not heard by ear (LAB only). I built no part of this reel.
CLIENT NOTES: 0 of 0 hold (no draft shown)
Booked fixes: 1 HOLDS (the wrapping row leaves at -97 px at 17.933 s, re-enters hidden at +215 px at 17.950 s and slides up 193/175/160/129/115/112 px on its tint by 18.15 s, then fades in
18.0-18.4 s; no empty slot, no one-frame box; same at 18.85, 19.75, 20.65 s). 2 HOLDS (leaving row photos at opacity 1 until hidden at every wrap). 3 HOLDS as far as meters go (cues 60 ms
earlier, LAB median +28 -> +13 ms, N14 PASS; the owner-chat ear check on the finish draft still stands).
Four scrolls: read as one calm feed scrolling under "Now each photo fades in, calm" (0.45 s moves at 17.80, 18.70, 19.60, 20.50 s, each with a 0.45 s rest, amber ring + soft fade on the
new row, no flash, no pop). No collision with the re-deal: the last scroll is home at 20.85 s, the re-deal starts 21.18 s; only the last ring's fade tail (0.6 -> 0) rides into the
first 0.2 s of the re-deal, harmless. 24.25 s rests on four photos with prices and the follow line.
Small, not a fix: at each wrap (17.90-18.00 s and repeats, ~3 frames) the leaving row's 2x speed opens a gap, so the staying row floats alone mid-card for a beat; with the 0.45 s
rests and constant scroll this is the reason the section stays a 7, not an 8.
CONFIRM (independent critic, 2026-12-23): GRADE unchanged STORY 7, LOOK 7, MOTION 7, SOUND 7, CLARITY 7 = 35/50; booked fixes 3 of 3 hold; LOCKED: 2 of 2 hold
BAR: HOLDS vs web-82-signpad + ref-49 (reviewer: independent critic session, not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-98-photoflash.bar.jpg
CRITIC: READY (independent critic, 2026-12-23, November look local draft 567e69f7)
HAND-OFF (critic confirm, 23 Dec): READY at 35/50 on 567e69f7; 3 of 3 booked fixes hold; four scrolls read calm, clear of the re-deal; ear check of the finish draft by the owner chat still open; LOCKED: 2 of 2 hold.

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 158 px at 1080 wide, 3.4x the median word (47 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.3 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.14
- LAB ticks: 0.12 high-band ticks a second against 2.11 picture actions a second; 62 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +16 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -16.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +4.6 dB, mostly the voice)
- LAB effects against voice: -6.6 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: not measured (no music bed found or no voice found)
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 300 deg, saturation 10 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +16 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 FAIL: 0.12 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

BUILDER (23 Dec, owner chat note after the final render: the coffee mug read as "a post with a hat on", shop items were landscapes): all four photos redrawn as layered SVG with light and shade (sunset over three hill layers with a sun glow; a cream mug on a café table with rim, coffee inside the rim, a lit-to-shaded body, a handle that joins it and a soft shadow; a snow-capped peak with a lit and a shaded face over a lake; a dusk skyline with lit windows). On "shops" each tile now reloads calmly (tint, then fade) into a product on a studio backdrop (headphones $89, mug $12, watch $149, plant $24) and the prices land after each product. Nothing else changed. UI CLEAN PASS, HERO ACTS 95 %, LAB still share 0.14, LOCAL DRAFT: PASS afa1c136.
PREFLIGHT-ALL: PASS afa1c136 (showreel-98-photoflash, 42 s)
