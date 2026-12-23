# showreel-97-toggle (web TRIAL, post Sat 26 Dec 20:00 IST as an Instagram Trial by the client; experiment 6, result first then rewind)

## REEL CARD (studio-handover)
IDEA: a settings switch whose knob teleports to the other side with no travel feels cheap; fix: a short slide with a slight overshoot,
  transition: translate .3s linear(0, 1.15 60%, 1) (MDN linear() easing). The reel opens on the FIXED switch springing on, the screen rewinds
  (K15 grammar), then the broken switch; a knob-position graph draws a step for the teleport and a curve with one overshoot for the fix.
CLIENT'S WORDS: 23 Dec 06:32 IST "Until December 25th, don't ask me any questions on cost. Go ahead with it." (coordinator: build Fri 25-Sun 27 trials).
- New scene: scripts/explainer/97-toggle.html (from 96-ticker.html, the November look, design/nov-look.md; same look as Sat's main reel 93-tabmono, so the one variable vs our trials is the opening).
- Topic from the web study's Fri 8 Jan slot ("A toggle switch snaps across with no give"); the 8 Jan main slot needs a new topic.
TRIED AND REJECTED: none yet.
NEXT: bar review, cloud draft, finish render, unhide; posted-check ~20:30 IST Sat 26.
STEP: build, local draft, bar review, cloud draft, finish render, unhide.

SCRIPT: TIMED 23 Dec 55 words, 22.07 s, 2.49 w/s (voice pack 22dea3244287, af_heart .86, gap .55; spoken 0.05-22.12 s)

CURRENT DRAFT: #1 run 51295952593 DRAFT: PASS b76952fa (cloud, matches LOCAL DRAFT b76952fa); finish render next

## LOCKED
- experiment 6: 0-1.1 s the fixed switch springs on and holds, a visible ~0.55 s rewind, the fault from ~1.4 s (design/trial-plan.json ladder; K15 rewind grammar)
- the November look (design/nov-look.md): question hook that leaves ~2.4 s, one small card, amber accent, red on the fault only

## CLIENT
CLIENT NOTES: 0 of 0 hold (no draft yet)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1); no Good asked; Sat 26 web trial, experiment 6 (client 23 Dec 06:32 IST: go ahead)

## SCOUT
SCOUT (23 Dec): MDN linear() easing (developer.mozilla.org/docs/Web/CSS/easing-function/linear): points joined by straight lines; an output
  value may go above 1 and a percentage sets when it is reached, so linear(0, 1.15 60%, 1) runs to 115 % at 60 % of the time, then back to 100 %.
  Supported in current Chrome, Edge, Firefox and Safari (Safari 17.2+).
DO NOT SAY: that linear() is a physics spring (it is a drawn curve that looks like one); that switches must take exactly 300 ms.
SCOUT: DONE 23 Dec

## SCRIPT
SCRIPT: Why does your toggle switch feel so cheap? / You tap it, and the knob just teleports across. / No travel, no give, so it feels broken. / Here's the fix. / Slide it over a third of a second, on a spring curve that overshoots a touch. / It travels, lands, and settles. / Works on switches, tabs and sliders.

## GATE (18 items)
1. Topic: PASS: craft-feel family (button feels dead 1,573): a switch every viewer has tapped; one fix; real CSS (MDN linear())
2. Frame 0: PASS: AUTO SUBJECT FILL: 9% at frame 0 (the winners' small card at .62 under the question, design/nov-look.md); the small settings card at .62 under the question, the switch springing on (the fixed result first, experiment 6)
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title and card inside x 34-506, captions at y 686 left, send line y 764, nothing under the right-side buttons
4. No overlap: PASS: AUTO OVERLAP: none; deck label above the captions; graph inside the card; send line below the caption
5. Motion: PASS: the switch springs on, the screen rewinds, then the knob teleports 5 times with a red flash and the graph's step; the code types; the knob slides on the spring 3 times, once slowed on "travels, lands, settles"; the chips land; the switch keeps flipping on the keep frame
6. Subtitles: PASS: scene captions word by word from line 2, 34 px, amber/red keywords
7. Voice: PASS: AUTO PREFLIGHT voice: fits; 6 sentences, af_heart .86 (the winners' voice and speed)
8. Sound: PASS: tape-back on the rewind, a thud on every teleport, a soft tap on every spring flip, ticks while the code types; chord bed
9. Payoff: PASS: the knob travels, overshoots and settles with its curve drawn; keep frame with chips and the send line
10. Facts: PASS: MDN linear() (read 23 Dec 2026)
11. Post data: PASS: captions.json showreel-97-toggle, channel web, postOn 2026-12-26 20:00, hidden true until the finish render; trial
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render run 51303146866 (finish=yes, 23 Dec), Output QA PASS (issue #4659), -14.0 LUFS, -2.7 dBTP; R2 v/showreel-97-toggle.mp4 (34 MB), v/ver/showreel-97-toggle-v1.mp4; full-size frames looked at (fullsize-run51303146866, send)
14. Cuts: PASS: AUTO FLOW: cuts 0; one screen and its deck
15. Dead runs: PASS: AUTO FLOW: dead runs none; the switch keeps flipping
16. Continuity: PASS: AUTO FLOW: continuity 43% (calm web line); one screen from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes (the teleport outline fades over .55 s; the rewind lines are a bell over .55 s)
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 46 of 46 animated elements have a cue (100%): ok; every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (web trial thread, 23 Dec): stills 0-22.7 s opened at 540x960: frame 0 small settings card under the question, the switch springs on then rewinds, every teleport with the red step on the graph and the track outline, 0 ms deck, code legible at 12.4 s on the small card, the slowed flip with +15% at the peak, 300 ms deck, chips and send line clear of the caption
PREMIUM: animation 8/10 (spring vs teleport side by side on one switch, the path graph, the rewind), cleanliness 8/10 (one screen, one deck, one accent), premium 8/10 (the November winners' type and colour)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

LOCAL DRAFT: PASS b76952fa voice 22dea3244287 (showreel-97-toggle; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-23T09:16Z, 289 s)
UI CLEAN: PASS (showreel-97-toggle; 2026-12-23T09:15Z)
SCRIPT CLEAR: PASS (showreel-97-toggle; 2026-12-23T09:15Z)
HERO IDLE: PASS (showreel-97-toggle; 2026-12-23T09:15Z)
HERO ACTS: PASS (showreel-97-toggle; 2026-12-23T09:15Z)

## CRITIC + BAR, local draft 2a6d0eef (independent critic, 23 Dec 2026)
How I looked: the scene at 1080x1920 (deviceScaleFactor 2, real voice via setVoice, pack da75372856e7) at 0.3, 0.9, 1.3, 1.5, 2.9, 4.6, 6.8, 7.5, 8.6,
10.5, 13, 15.5, 17, 19.5, 22.5, 24 s; every 1/60 s frame 0-24.2 s with a frame-difference scan for one-frame steps and still stretches; a state log
(knob x, HUD, filter) over the rewind 1.0-1.8 s and the slowed flip 16.9-18.7 s; the MP4 (540x960, 30 fps, 24.13 s) frame by frame at 9.85-10.05 and
16.33-16.53 s (it matches the scene). Read the LAB lines. Not heard by ear (no listening here). I built no part of this reel.
No prior stage hand-off line in this file; LOCAL DRAFT: PASS 2a6d0eef taken as the gatekeeper's hand-off.
CLIENT NOTES: 0 of 0 hold (no draft shown)
What works: the rewind reads (0.55 s, knob runs back 60 -> 0 px eased, desaturate + climbing lines, HUD AFTER -> REWIND -> BEFORE); step vs spring curve is
clear on the full card (17-24 s, "+15%" 36 px at 1080); red stays on the fault (teleport ring 4.30/6.55/7.20/8.25, "0 MS OF TRAVEL" on "travel" 6.6,
ring on "give" 7.2, label struck on "broken" 8.25); code fully shown 14.70-16.30 s (1.6 s); caption ends 722 css, send line 764: clear; tail 1.5 s.
Facts: linear(0, 1.15 60%, 1) is valid per MDN (points joined by straight lines, output may exceed 1, percentage = input position): 115 % at 60 %
then 100 %; transition on the individual `translate` property is valid CSS; caption and voice match. PASS.
Opening at normal speed: reads as "a switch turns on, then rolls back"; "fixed result" is carried only by the amber AFTER and the 11 css px "+15%" on the
.62 card while the eye is on the hook. Locked grammar, not a fix.
DRAFT REVIEW round 1 (independent critic, 2026-12-23): GRADE: STORY 8, LOOK 8, MOTION 5, SOUND 7, CLARITY 8 = 36/50 (sheet 18 Dec; weakest: MOTION, still
share 0.37 vs floor 0.15 = MOTION 6 at most, plus the one-frame pops below); PREMIUM 7/7/8; REF PATTERNS: 4 of 4 (Nov look, K15 rewind 1.1-1.65 s,
keep frame 22.6 s, send line 20.3 s); LOCKED: 2 of 2 hold
- STORY: S7 N (the slowed knob settles at 18.07 s, "settles" heard 18.56: 0.5 s apart; it reaches the end at 17.53 on "travels", not on "lands" 17.97);
  S4 N (the 0.5 s still is a small switch under the question; November look, not booked).
- MOTION: floor miss (LAB still share 0.37; scene still runs 1.67-2.57, 5.07-6.30, 9.00-9.67, 10.32-11.70, 18.57-19.72 s); M7 N (9.96, 16.43 s);
  M9 N (3.22 s). SOUND 7 from the LAB only: hits +19 ms (inside -60/+45), bed ~15 dB under the voice (1 dB past the rule), N5 WARN.
FIX (5 items):
1. 9.95-9.97 s (A.fix - .2): the red label, strike line, dashed ring and "0 MS OF TRAVEL" all vanish in ONE frame on the hero as the card shrinks. Fade aT/aG/aB
   and the label colour out over 0.3 s (A.fix - .35 to A.fix - .05) instead of the hard `fa` cut-off -> Motion designer
2. 16.40-16.47 s (MP4: 2 frames): after "overshoots a touch" the deck brings back the old red "0 ms / NO TRAVEL, NO GIVE" over the fading code, then flips to
   amber "300 ms" in one frame. Start #sp's second window at A.now - .1 (when `two` is true) so only "300 ms" fades in -> Motion designer
3. 3.22 s: the first caption "You tap it," pops in as one block 0.25-0.6 s after the words (tap heard 2.97); gate captions at A.leave + .35 (2.87 s, hook
   gone) so each word lands on its time -> Motion designer
4. 16.97-18.07 s, slowed flip: start it at A.travels - .05 (17.12) with duration 1.45 s so the knob reaches the end on "lands" (~17.88) and settles on
   "settles" (18.57); tag "SLOWED DOWN 3X" -> "SLOWED DOWN 5X" (1.45 / .3) -> Motion designer
5. Motion floor (still share 0.37 -> 0.15 or less): fill the still runs with the hero: a second press that teleports back during 5.1-6.3 s (two extra
   teleports keep the parity, e.g. A.across + .1 and +.7); morph the red step into the amber curve on the graph while the rule types 10.4-11.7 s (the
   scene comment already promises it); one normal-speed spring flip at ~19.0 s between "settles" and "Works"; card rise starting on hook complete
   (~2.2 s) to cover 1.67-2.57; re-run the lab and paste the new LAB lines -> Motion designer
SEEN ONLY FRAME BY FRAME (not a fix): 1.13 s "+15%" on the small card drops 1 -> 0 in one frame at the rewind; 1.65 s the graph dot flips amber -> red
(1 px path); deck top 510 sits 6 css px under the card bottom 504 (reads as a stack, fine).
BAR: BELOW vs web-82-signpad + ref-49 (+ web-19-numbers for the November look) (reviewer: independent critic session, not the builder, 2026-12-23): picture Y, hierarchy Y, finish N, start Y, end Y, acts Y; sheet review/web/showreel-97-toggle.bar.jpg; weaker: finish (one-frame drop of the red annotations on the hero at 9.96 s; old red "0 ms" deck flashes back 16.40-16.47 s) and the motion floor (still share 0.37)
CRITIC: NOT READY (independent critic, 2026-12-23, November look local draft 2a6d0eef: fixes 1-5)
HAND-OFF (critic, 23 Dec): 5 fixes back to the Motion designer (2 one-frame pops, late first caption, slowed flip off its words, motion floor); bar sheet made (0.9 / 15.5 / 24 s); LOCKED: 2 of 2 hold.

## CRITIC + BAR round 2, local draft 1ed12c34 (independent critic, 23 Dec 2026)
How I looked: the scene at 1080x1920 (real voice via setVoice, pack da75372856e7) at 0.47, 0.48, 0.9, 2.6, 2.75, 2.9, 3.2, 5.32, 5.95, 9.8, 9.95, 10.6, 11.1,
11.6, 15.5, 16.47, 16.5, 16.6, 17.6, 18.04, 19.25, 20.5, 22.5, 24 s; every 1/60 s frame 0-24.2 s with a frame-difference scan; a state log (knob, deck, annotations,
captions, card scale) over 2.4-3.4, 9.55-10.05, 16.25-16.85, 17.1-18.8 s; the same scene at 30 fps with the playhead hidden; the MP4 at 3.2, 9.9, 11.1, 16.47,
16.53 s (matches the scene). Not heard by ear. I built no part of this reel. Hand-off taken from LOCAL DRAFT: PASS 1ed12c34.
CLIENT NOTES: 0 of 0 hold (no draft shown)
Round-1 items:
1. HELD: label, strike, ring and "0 MS OF TRAVEL" fade 9.66-9.96 s (1.0 -> 0.05 in 0.3 s; strike retracts 150 -> 0 px); no one-frame drop.
2. HELD: deck empty 16.38-16.48, "300 ms" fades in from 16.50 (sp 0 -> 1 by 16.62), "OVERSHOOT, THEN SETTLE" after; no red "0 ms" frame (MP4 16.47/16.53 too).
3. HELD: hook leaves 2.22-2.57; "You" at 2.75 under the rising card (card bottom ~1030 px, caption top ~1372 px at 1080: clear), "tap" on time 2.82.
4. HELD: slowed flip 17.17 s, knob at the end 17.93 ("lands" 17.97), peak 18.04, settled 18.62 ("settles" 18.56); tag "SLOWED DOWN 5X"; extra flip 19.17 s.
5. PARTLY: the real acts are in (teleports 5.32 and 5.92 read as repeat taps, each with the red step and flash; the step bends into the amber curve
   10.46-11.64 s and is legible, red -> orange -> amber; spring flip 19.17 s). With the playhead hidden the longest still is 1.1 s (3.20-4.30 s): the floor
   holds on the hero alone. The playhead itself (below) is decoration, not an act: the 0.00 still share is the scan, not the story.
New faults:
A. 2.82-4.30 s (also in round 1 at 2.9 s; my miss then): on "You tap it" the track flashes red and the graph draws a red step UP to "on", but the knob stays
   OFF for 1.48 s until "teleports" (4.30). state() flips FL[1] from the pre-rewind ON, so the tap lands on OFF. Hero and graph disagree on the full card.
B. 0-24 s playhead (#scan): a light grey band with a hard right edge sweeping the graph every 1.2 s, on its own clock (not the flip's), crossing the curve,
   "+15%" (0.9, 15.5, 24 s) and "0 MS OF TRAVEL" (9.8 s). At phone size it reads as a loading shimmer / a smudge on the graph, the loudest moving thing on
   the card during holds.
DRAFT REVIEW round 2 (independent critic, 2026-12-23): GRADE: STORY 8, LOOK 7, MOTION 7, SOUND 7, CLARITY 7 = 36/50 (sheet 18 Dec; LOOK 7 for the scan band;
CLARITY 7 for the tap the graph shows but the knob does not; MOTION 7: real acts now fill every hold, the scan does not count); PREMIUM 7/7/8;
REF PATTERNS: 4 of 4 (Nov look, K15 rewind 1.1-1.65 s, keep frame 22.6 s, send line 20.3 s); LOCKED: 2 of 2 hold
FIX (2 items):
1. 2.82 s: the tap must move the knob the graph shows: reset the switch to OFF at the rewind (R.t1) so the tap at 2.82 teleports it ON with the red step,
   and re-check parity so the slowed flip 17.17 s still runs OFF -> ON (drop or add one teleport in 5.3-5.9 s); the knob and the graph agree on every frame
   2.8-8.3 s -> Motion designer
2. #scan: tie the playhead to the drawn path (draw it only while a path draws, at its tip, x = 20 + 372 * prog, ~0.3 opacity, no hard edge) or remove it;
   do not count it toward the still share; re-run the lab and paste the LAB lines -> Motion designer
BAR: BELOW vs web-82-signpad + ref-49 (+ web-19-numbers for the November look) (reviewer: independent critic session, not the builder, 2026-12-23): picture Y, hierarchy Y, finish N, start Y, end Y, acts Y; sheet review/web/showreel-97-toggle.bar.jpg; weaker: finish (tap at 2.82 s shows a jump the knob does not make; playhead band sweeping the graph 0-24 s)
CRITIC: NOT READY (independent critic, 2026-12-23, November look local draft 1ed12c34: fixes 1-2)
HAND-OFF (critic round 2, 23 Dec): 4 of 5 round-1 fixes held, 1 partly (floor met by real acts, the scan is decoration); 2 fixes to the Motion designer; a third round needs the owner chat's go; LOCKED: 2 of 2 hold.

## CRITIC + BAR round 3, local draft bebf8612 (independent critic, 23 Dec 2026)
How I looked: the scene at 1080x1920 (540x960 at 2x, real voice via setVoice, pack da75372856e7), every 1/60 s frame 2.6-4.6 s with a state log (knob, track flash,
path, cursor, readout), every 1/30 s 19.5-24.17 s, stills at 0.5, 0.9, 2.9, 3.3, 3.8, 4.1, 4.4, 5.0, 5.4, 6.0, 7.5, 9.8, 12.5, 13.2, 13.5, 15.5, 18.0, 20.5, 22.0, 24.0 s;
the MP4 (540x960 30 fps) at 2.9, 3.3, 4.1, 4.4, 7.0, 13.3, 16.5, 22.6, 24.1 s (matches the scene). LAB from lab-full.txt (08:43Z, same run as LOCAL DRAFT: PASS bebf8612).
Not heard by ear. I built no part of this reel. Hand-off taken from LOCAL DRAFT: PASS bebf8612 (no Motion designer hand-off line after round 2).
CLIENT NOTES: 0 of 0 hold (no draft shown)
Round-2 items:
1. HELD: the switch is OFF after the rewind (1.65-2.82 s); on "tap" (2.833 s) the knob is at 60 px (ON) in the same frame as the red track flash and the first
   step pixel; graph and knob agree 2.83-4.30 s; teleport OFF at 4.33 s. Parity holds: the slowed flip 17.17 s still runs OFF -> ON.
2. HELD: the sweeping band is gone. The cursor (soft column + thin line in the path's colour) rides the dot only while a path draws (opacity 0 at 3.58-3.93 s
   between draws, fades in/out over ~0.08 s). It no longer reads as a shimmer.
Replay (every 1.2 s, drawn over .95 s): in the fix stretch (15.5-17 s) and on the amber curve it reads as meaningful, a replay of the overshoot. In the fault
stretch it is partly noise: 3.98-4.30 s the red step redraws while the knob holds ON, then the knob jumps OFF at 4.33 s and the graph draws the step UP again.
New faults:
A. Graph direction: pathFor() always draws OFF -> ON. Every OFF flip draws a rise while the knob falls: 4.33 s (MP4 4.4: knob off, red step up), the OFF
   teleports in 5.3-9.5 s, and every OFF spring flip in the keep loop (21.10, 22.83, 24.03 s). Same class as round-2 item A, smaller.
B. End frame: the keep loop starts a flip at 24.03 s, so the last frame (24.13 s, MP4 24.1) is the knob mid-flight with a large press ring and an empty graph
   (one dot). The bar sheet's end frame (24.0 s) shows the switch OFF and a blank graph: weaker than the 22.6 s keep frame and than web-82-signpad's end.
C. Motion floor (design/grade-sheet.md "Motion floor": still share 0.15 or less, median move 0.55 s or quicker, 2.5+ picture actions a second; ANY miss =
   MOTION 6 at most, NOT READY): still share 0.15 (met, at the limit), median move 0.43 s (met), picture actions 2.45/s (MISSED, under 2.5). FLOOR NOT MET.
   LAB GAPS 6.5-8.2, 13.0-14.4, 14.4-16.2, 17.2-19.1 s; longest 1.9 s (over 1.5 s).
SEEN: amber highlight behind the linear() line grows on "curve" (300 px, ~0.4 s) and holds until the card returns: clean, on its word. Extra spring flip on
"touch" lands. 16.5 s: knob OFF under a complete amber curve (replay) for ~0.6 s before the slowed flip; logged, minor.
DRAFT REVIEW round 3 (independent critic, 2026-12-23): GRADE: STORY 8, LOOK 7, MOTION 6, SOUND 7, CLARITY 7 = 35/50 (sheet 18 Dec; weakest: MOTION, floor missed
at 2.45 actions/s, capped at 6; CLARITY 7 for the graph rising on OFF flips; LOOK 7 for the mid-flip end frame); PREMIUM 6/7/7;
REF PATTERNS: 4 of 4 (Nov look, K15 rewind 1.1-1.65 s, keep frame 22.6 s, send line 20.3 s); LOCKED: 2 of 2 hold
FIX (3 items):
1. Motion floor: add one named act in each of the LAB gaps 6.5-8.2 s and 13.0-16.2 s (e.g. the "0 ms" readout ticking on each teleport; each typed code
   token landing with a mark on the graph) so picture actions reach 2.5/s or more and no gap exceeds 1.5 s; re-run the lab and paste the LAB lines -> Motion designer
2. Graph direction: draw OFF flips falling (y 36 -> 92: the step down for teleports, the mirrored spring for the fix), so the line follows the knob on every
   flip (4.33 s, 5.3-9.5 s, 21.10, 22.83, 24.03 s); start the fault-stretch replay only after a flip's own draw, never 0.35 s before the next teleport -> Motion designer
3. End: no flip may start after ~23.4 s; the last 0.6 s holds the 22.6 s keep frame (knob ON, full amber curve, +15%) so the final frame is complete -> Motion designer
BAR: BELOW vs web-82-signpad + ref-49 (reviewer: independent critic session, not the builder, 2026-12-23): picture Y, hierarchy Y, finish N, start Y, end N, acts Y; sheet review/web/showreel-97-toggle.bar.jpg; weaker: finish (graph rises while the knob falls, 4.33 s and every OFF flip), end (last frame 24.13 s mid-flip with an empty graph; motion floor 2.45/s)
CRITIC: NOT READY (independent critic, 2026-12-23, November look local draft bebf8612: motion floor missed 2.45 < 2.5 actions/s; fixes 1-3)
HAND-OFF (critic round 3, 23 Dec): both round-2 fixes held; 3 fixes to the Motion designer (motion floor, graph direction, end frame); bar sheet regenerated (0.9 / 15.5 / 24 s); a fourth round needs the owner chat's go; LOCKED: 2 of 2 hold.

## CRITIC + BAR round 4, local draft 72ca9180 (independent critic, 23 Dec 2026)
How I looked: the scene at 1080x1920 (540x960 at 2x, real voice via setVoice, pack da75372856e7; DUR 24.165 s) with a state log every 1/60 s 4.0-6.0 s and every
1/30 s 21.0-24.165 s; stills at 0.9, 3.0, 4.32, 6.75, 7.40, 13.0, 14.3, 15.5, 16.5, 18.0, 22.6, 23.5, 24.0, 24.15 s; the MP4 (540x960 30 fps, 24.165 s) at 4.4, 18.0,
22.6, 23.6, 24.1 s and its last frame (matches the scene). LAB from lab-full.txt (same run as LOCAL DRAFT: PASS 72ca9180). Not heard by ear. I built no part of
this reel. Hand-off taken from LOCAL DRAFT: PASS 72ca9180 (no Motion designer hand-off line after round 3). 4th round: client 23 Dec 06:32 IST "go ahead" on cost.
CLIENT NOTES: 0 of 0 hold (no draft shown)
Round-3 items:
1. HELD: motion floor (design/grade-sheet.md, as written): picture actions 2.90/s (>= 2.5), still share 0.13 (<= 0.15), median move 0.47 s (<= 0.55). FLOOR MET.
   LAB longest gap 1.9 s (17.2-19.1 s) is the 1.45 s slowed flip on "travels, lands, settles": the knob and the curve move the whole time; logged, not a fix.
2. HELD: OFF flips draw going down. 4.30 s teleport OFF: knob 0 px, red flash, the path steps from 36 to 92 (MP4 4.4: knob off, red line falling); 5.92 s, 7.40 s
   the same; spring OFF flips 21.10 s and 22.83 s draw the mirrored curve down with the small undershoot (dot y 100) while the knob dips to -4 px. Line and knob agree.
   Not fixed, minor: the fault-stretch replay still restarts at 3.98 s, 0.32 s before the 4.30 s teleport.
3. NOT HELD: end frame. The last keep-loop flip is now at 22.83 s and turns the switch OFF; the knob holds OFF to the end, and the replay restarts at 23.98 s, so the
   last frame (24.13-24.165 s; MP4 last frame) is a grey OFF switch over an almost empty graph (a 60 px stub, no "+15%"). The 22.6 s keep frame (knob ON, amber
   track, full curve, +15%) is not what the reel ends on. Bar sheet end (24.0 s) is weaker than web-82-signpad's end ("Signed", full signature).
New: 7.40 s (and every replay in 6.5-9.5 s) the cursor column crosses the "0 MS OF TRAVEL" label on the graph (cuts between MS and OF at 7.40 s); small, at phone size a thin red bar through the label.
DRAFT REVIEW round 4 (independent critic, 2026-12-23): GRADE: STORY 8, LOOK 7, MOTION 7, SOUND 7, CLARITY 7 = 36/50 (sheet 18 Dec; floor met so MOTION is no
longer capped; LOOK 7 and the end held back by the 24.1 s OFF/empty end frame; CLARITY 7: graph and knob now agree; what keeps it from 8: the end frame and the label crossing); PREMIUM 7/7/7;
REF PATTERNS: 4 of 4 (Nov look, K15 rewind 1.1-1.65 s, keep frame 22.6 s, send line 20.3 s); LOCKED: 2 of 2 hold
FIX (2 items):
1. End: make the keep loop end ON (drop the 22.83 s flip or add one so the count is even) and stop the replay for the last ~1.2 s: from ~22.9 s to 24.165 s hold
   knob ON, amber track, the full amber curve and "+15%" (the 22.6 s frame); the last frame must show it -> Motion designer
2. 6.5-9.5 s: fade the cursor column (opacity 0) while it passes under the "0 MS OF TRAVEL" label, or move the label clear of the path's x range -> Motion designer
BAR: BELOW vs web-82-signpad + ref-49 (reviewer: independent critic session, not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end N, acts Y; sheet review/web/showreel-97-toggle.bar.jpg; weaker: end (last frame 24.13 s: switch OFF, graph empty, no +15%)
CRITIC: NOT READY (independent critic, 2026-12-23, November look local draft 72ca9180: end frame 24.1 s OFF with an empty graph; fixes 1-2)
HAND-OFF (critic round 4, 23 Dec): 2 of 3 round-3 fixes held (motion floor met 2.90/s, graph direction); end frame not held; 2 fixes to the Motion designer; bar sheet regenerated (0.9 / 15.5 / 24 s); LOCKED: 2 of 2 hold.

## CRITIC + BAR round 5, local draft 5a367b5b (independent critic, 23 Dec 2026)
How I looked: the scene at 1080x1920 (540x960 at 2x, real voice via setVoice, pack da75372856e7; DUR 24.165 s) with a state log every 1/30 s 6.4-9.7 s and
22.6-24.165 s; stills at 0.9, 2.0, 2.3, 4.4, 6.75, 7.4, 8.3, 8.95, 9.45, 11.0, 12.4, 15.5, 18.0, 22.6, 23.2, 23.9, 24.0, 24.165 s; the MP4 (540x960 30 fps,
24.165 s, 724 frames) at 7.4 s and its last frame (frame 723). LAB from lab-full.txt (same run as LOCAL DRAFT: PASS 5a367b5b); heard.json and cues.json for
8-10 s. Not heard by ear. I built no part of this reel. Hand-off taken from LOCAL DRAFT: PASS 5a367b5b (no Motion designer hand-off line after round 4).
5th round: client 23 Dec 06:32 IST "go ahead" (no cost questions until 25 Dec).
CLIENT NOTES: 0 of 0 hold (no draft shown)
Round-4 items:
1. HELD: end frame. No flip after 21.7 s turns the switch off: knob 60 px, amber track every frame 22.6-24.165 s. The replay restarts at 23.17 s and draws the
   amber curve over 0.95 s; "+15%" in from 23.67 s; from 24.13 s the whole curve, dot at the end, +15%, cursor 0. MP4 last frame: switch ON, full amber curve,
   +15%, chips, caption, send line (a faint cursor column at the end of the curve, opacity ~0.2, fine). Bar sheet end (24.0 s) now matches the 22.6 s keep frame.
2. HELD: cursor and label. Cursor opacity 0.00 every frame 6.6-9.66 s while "0 MS OF TRAVEL" shows (label 1.0 from 6.83 s); only the red line and dot run on
   y 36/92, clear of the label's band (MP4 7.4 s: nothing through the label).
New teleports after "broken": thuds at 8.24 s (end of "feels"), 8.84 s (just after "broken", heard 8.34-8.78 s), 9.39 s (the pause, 0.48 s before "Here's");
gain .38; "broken" heard at 0.997. They sit on the word's tail and the pause, not on a key word: no fight. Caret rides the code typing (12.4 s, amber block, on
its line). Hook leaves 2.07-2.42 s (locked ~2.4 s: holds); 2.3 s card rising alone for ~0.5 s, fine.
New, minor (not blocking): scripts/explainer/97-toggle.html line 210: the round-4 edit put the label-red statement after the new "// no cursor through the
label" comment, so "Dark mode" no longer turns red on "broken" (8.95 s: white label, red strike under it). The red strike, red caption word and red HUD still
carry the fault; restore by moving $('lab').style.color = ... out of the comment, or delete it on purpose -> Motion designer.
DRAFT REVIEW round 5 (independent critic, 2026-12-23): GRADE: STORY 8, LOOK 8, MOTION 7, SOUND 7, CLARITY 8 = 38/50 (sheet 18 Dec; t 0.9 result first,
1.1-1.65 rewind, 4.4/7.4/8.95 teleports with the red step, 12.4 code + caret, 15.5 +15%, 18.0 slowed flip, 24.165 ON with the full curve; vs its card);
what keeps MOTION and SOUND from 8: the 1.9 s gap 17.2-19.1 s is one slowed flip (knob and curve moving, nothing else acts), the cursor scan is
decoration, sound not heard by ear; PREMIUM 8/8/8; REF PATTERNS: 4 of 4 (Nov look, K15 rewind 1.1-1.65 s, keep frame 22.6-24.165 s, send line 20.3 s);
LOCKED: 2 of 2 hold
FIX (0 blocking; 1 minor): 1. restore or drop the label-red line (8.4-9.6 s, line 210) -> Motion designer
BAR: HOLDS vs web-82-signpad + ref-49 (reviewer: independent critic session, not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-97-toggle.bar.jpg
CRITIC: READY (independent critic, 2026-12-23, November look local draft 5a367b5b)
HAND-OFF (critic round 5, 23 Dec): both round-4 fixes held (ends ON with the full curve and +15%; no cursor through the label); BAR HOLDS, READY for the cloud draft and finish render; one minor code slip (label red, line 210) for the Motion designer; LOCKED: 2 of 2 hold.

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 134 px at 1080 wide, 3.7x the median word (36 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.0 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.08
- LAB ticks: 0.13 high-band ticks a second against 3.21 picture actions a second; 45 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +3 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +2.8 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -15 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 264 deg, saturation 15 %))
- OWNERCHECK N7 PASS: median move 0.45 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +3 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.13 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
BUILDER (23 Dec, after cloud Draft run 51293699151 FAIL PACE: the 3-word line "Here's the fix." read 4.29 w/s on the cloud voice): the turn is one sentence now ("Here's the fix: slide it over..."), no picture change; LOCAL DRAFT: PASS b76952fa on voice 22dea3244287.
PREFLIGHT-ALL: PASS b76952fa (showreel-97-toggle, 40 s)
