# showreel-75-reducemotion (web; client 13 Dec 13:41 IST: "create one more reel with bit of improvements ... equally good or better"; 13:56 IST: posts tomorrow, 14 Dec)

The reel card (studio-handover skill):
IDEA: Some people turn on Reduce Motion because big animations make them feel sick; a page ignores it unless the CSS asks with @media (prefers-reduced-motion: reduce). Hero: a teal-night shop page whose three product tiles swing; the toggle arrives ON and is ignored; the page becomes its CSS card, the media query travels into its slot; the card becomes the same page whose tiles now fade in one after another; the save card keeps the calm motif.
CLIENT'S WORDS: "With each passing reel we should have some kind of improvement ... not monotonous but one theme for this channel"; "more than one elements in play ... adds value to visual experience"; "grade them ... add the grade in the app"; "overall cost ... bring the usage down ... do not compromise on the quality".
IMPROVEMENTS OVER 74 (carried from the critic's CARRY TO NEXT REEL): several elements in play is the story itself (three tiles swing together = the problem; three tiles fade in one after another = the fix; the end hold keeps three tiles cycling while the toggle is tapped, sparks and glow); a hero on screen at frame 0; code on 4 lines in a card 29 % of the frame; a new motion style (bouncy, rotation); a new ground hue (teal, 55 deg from 74).
STEP: local PREFLIGHT pending the voice check; then Draft.
NEXT: Draft PASS -> in the app -> critic -> grade and cost in the app -> render -> post Mon 14 Dec 14:00 IST.
TRIED AND REJECTED: sky tile and toggle (OQA HUE 19 deg from 63-tel), amber tile (HUE 3 deg from 62-clamp), cream code card and white knobs (OQA BULK), full-time swing at 24 px (OQA CALM 7.1 %): swing in two bursts (hook, "keeps swinging") with a near-still sway between.

## SCOUT
SCOUT (13 Dec): topic from the client-approved week plan (design/week-plan-2026-12-09.md, web Tue 15: prefers-reduced-motion), never built: not in captions.json or review/web (grepped 13 Dec; scripts/explainer/smooth is scroll-behavior, a different topic).
FACTS: CONFIRMED MDN prefers-reduced-motion (read 13 Dec 2026): "used to detect if a user has enabled a setting on their device to minimize the amount of non-essential motion"; values no-preference and reduce; iOS Settings > Accessibility > Motion; Android 9+ Settings > Accessibility > Remove animations.
DO NOT SAY: that the browser slows animations by itself (it only reports the setting; the CSS must act); that every device names it "Reduce Motion" (Android calls it Remove animations; the caption says so).
SCOUT: DONE 13 Dec

## SCRIPT
SCRIPT: Why do pages make people dizzy? / Their phone has Reduce Motion on, but the page keeps swinging. / Wrap the animation in prefers reduced motion. / Now the same page fades in gently instead. / Save this for your next landing page.
TIMING (Voice check run 49087951481, speed 1.0, alone): line | words | alone s | w/s
1 | 6 | ~2.1 (hook cut from 8 words after the check: HOOK PACE) | ~2.9
2 | 11 | 3.66 | 3.01
3 | 7 | 3.22 | 2.17
4 | 8 | 2.60 | 3.08
5 | 7 | 2.28 | 3.07
SCRIPT: TIMED 13 Dec 39 words, plan 18.3 s, 2.1 w/s; every word heard as written ("Reduce" heard as "reduced" at 0.5, the caption shows the setting's name); protected: swinging, prefers, gently
voice.at 0.2 / 3.1 / 7.2 / 10.7 / 14.0 (draft run 49089856309 on the real voice: pauses were 0.74 / 1.48 / 1.44 / 1.30 s, PACE failed the 1.48; moved to about 1.0-1.1 s), dur 18.3 s (client 12:41: full 20 s allowed when it helps)

## CLIENT
CURRENT DRAFT: #1 (13 Dec 2026, run 49091559042, PASS 71ad329f, in the app)

## LOCKED
- the channel theme: a night ground with a living world, coral only on the problem, mint only on the fix, one card set at a time turning into the next.
- several story elements in play at once in every hold (client 13 Dec 13:41).

PREMIUM: animation 8/10, cleanliness 8/10, premium 7/10 (the builder's own read of the local stills; the critic's read follows on the draft)

## MANDATORY GATE (design/mandatory.md; builder's evidence from the local stills and PREFLIGHT-ALL on 13 Dec)
1. Topic: PASS: client-approved week plan row (web Tue 15); not built before; one fix; a real CSS media feature (MDN)
2. Frame 0: PASS: AUTO SUBJECT FILL: 42% at frame 0; the shop page is already landing at frame 0 (dealt from -0.3 s), the tiles swing from 0.3 s, the problem reads by 1 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; cards x 30-510 css, nothing in the top 12 % but the headline band; camera 1.05x at most
4. No overlap: PASS: AUTO OVERLAP: none; TEXT CLEAR ok (preflight, every 0.25 s); TEXT FIT PASS
5. Motion: PASS: MOTION 0 lonely holds; two swing bursts, cascades, taps, the world drifts; CALM within limits locally
6. Subtitles: PASS: word-by-word pill with key words swinging (coral), prefers, gently (mint); two-line end pill 62 px at 1080
7. Voice: PASS: AUTO PREFLIGHT voice: 5 timed sentences, 39 words, fits; timed on the real voice by voice check 49087951481 (SCRIPT section)
8. Sound: PASS: cues on every deal, become, tap and the landing; one accent hit; LOUD and N14 are read from the draft
9. Payoff: PASS: the calm page with "Respected", then the save card with tiles fading in and the toggle tapped, last 2.5 s+
10. Facts: PASS: MDN prefers-reduced-motion (read 13 Dec 2026); Android naming in the caption
11. Post data: PASS: captions.json showreel-75-reducemotion, channel web, postOn 2026-12-17 placeholder until the draft is Good, then Mon 14 Dec 14:00 IST; hidden true
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: render #2 (run 49109660685, 18.3 s, 1080x1920, draft #5 PASS 5d1d2278): SOUND GATE: ok -14.0 LUFS, true peak -2.9 dBTP; SOUND DETAIL 8 element sounds, density ok; OUTPUT QA: PASS (BULK, CALM, HUE, SPREAD, HARMONY all pass)
14. Cuts: PASS: AUTO FLOW: cuts 0; no cuts; every change is a become, travel or into
15. Dead runs: PASS: AUTO FLOW: dead runs none; window.HOLDS = the end card only
16. Continuity: PASS: AUTO FLOW: continuity 88% (median step 1.4, 5 declared transitions); one world, one camera, sets turn into each other
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes; glows rise and fall over 0.8-0.9 s
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 181 of 183 animated elements have a cue (99%): ok; every planner cue has a sound (PB.cues -> KM.cue)

## DRAFT REVIEW (critic, round 1)
Checked on the local preview out/preflight/showreel-75-reducemotion/preview.mp4 (same picture as the draft now building; fake voice, so sound and exact word sync are not judged): contact sheet at 4 fps, 14 beats at 360 px, 2x crops at 10.5, 13.0, 14.0, 17.5 s, and visible change per 0.25 s at 180x320 above the caption band. Sheets: /mnt/project-files/reel-75/sheet-4fps.jpg, beats-360.jpg. No HAND-OFF line from the previous stage was in this file; reviewed on the owner chat's brief.
CLIENT NOTES: 0 of 0 hold (no draft in the app yet)
DRAFT REVIEW (critic, 13 Dec, round 1): COMPOSITION 7/10 (0.1, 2.5, 9.8, 14.0, 15.5 s), MOTION 7/10 (1.0-2.25, 5.25-7.5, 9.5-11.25, 11.5-12.0, 15-19.3 s), CLARITY 7/10 (4.0, 9.8, 13.0, 14.0 s) = 21/30
Several in play at 360 px: YES in the hook (0.25-3.0 s: three tiles swing out of phase while the headline rises word by word, change 9-19 %), the setting (4.5-7.5 s: fingertip ring on the switch, coral frame, second swing burst, 13-21 %), the fix (12.25-13.0 s: tiles fade in one after another, mint tap, 11-18 %) and the end (15-19.3 s: switch tap ring, three small tiles cycling, sparks, glow, 4.5-10 %, above 74's 3.3 %). NO in the code hold (9.5-11.25 s): only the code card acts (chip glow, line scan, card glow), everything inside one card, nothing else on screen.
Kit block: PL card, ground (coral pool 5.5 s, mint 12.5-14 s), type scale, word captions (swinging coral, prefers and gently mint), arrival ring (4.75 s tap, 9.5 s landing), rings (17.0 s), idle: all on screen. SC deal: page at frame 0, query on "prefers", toggle2 on "same" land; toggle dealt at 3.0 s, 0.9 s before "Reduce" (polish only).
TEXT FIT: chip on code line 2, its own line, centred in its pill, "{" clear of it (9.8 s) PASS; code is valid (@media (prefers-reduced-motion) matches reduce); 4 lines, card about 30 % of the frame height PASS; "Reduce Motion" label and switch on one line (4.0 s) PASS; misses in fixes 1, 2, 4.
VS 74: better: the hero is on screen at frame 0, the code is 4 lines at about 30 % of the frame (74: 3 lines, 26 %), the hook and setting holds show 2-3 story objects acting at once and the end hold moves 4.5-10 % per 0.25 s (74: 3.3 %, one act after another), with a new bouncy style and teal ground; it is not further ahead because the code hold is still one card alone and two text placements slip (caption over the toggle at 14.0 s, the code card at the frame edge at 10.5 s).
FIX (6 items; 1-3 must-fix before the render):
1. 13.5-14.6 s: the caption pill "Save this for your next landing page." covers the lower half of the Reduce Motion toggle card (the switch half hidden, the "Respected" line gone). Target: the toggle card fully visible with 3 %+ of the frame height clear between its bottom edge and the pill top, or the page and toggle pair lifted 6 % before line 5 starts. -> Motion designer (scene)
2. 9.5-11.25 s: on the 1.05x push the code card's glow border sits 1-3 % from the left and right frame edges (about 4 px of 360 at 10.5 s). Target: 5 %+ clear on each side at peak push (card width 90 % of the frame at most), the card centred within 1 % of the width. -> Motion designer (scene)
3. 9.5-11.25 s (LOCKED 2): the code hold has one object acting. Target: a second story-named act at least 30 % of the frame from the card, overlapping the card's glow by 0.2-0.4 s, e.g. the Reduce Motion toggle parked small below the card giving one mint pulse as the query lands, or the three tile thumbnails waiting under the card nudging once; 24 px+ or 15 deg+, visible change 4-8 % per 0.25 s from it. Name it in the card's Kit cast line. -> Art director (card), Motion designer (build)
4. 12.5-14.5 s: the payoff word "Respected" on the toggle status line is about 11 px at 360 (33 px at 1080) and hidden from 13.5 s. Target: 40 px+ at 1080, mint, on screen from its slide-in to the into at 14.6 s. The "On, in phone settings" status line at 3.9-7.5 s to 36 px+ as well. -> Motion designer (scene)
5. 11.5-12.1 s: on the become from code to page, "Summer drop" floats on the ground with the card edges not yet drawn and no tiles or toggle for about 0.6 s (change jumps 37-47 % at 11.25-11.5 s). Target: card edges drawn within 0.15 s of the title, the first tile shell visible by 11.9 s, no frame where text floats without its card. -> Motion designer (scene)
6. Polish: 3.25 s a lone coral "dizzy?" ghost stays top left after the rest of the headline has gone (one frame at 4 fps); let it leave with its lines. The third tile (rose) stays on the calm page and save card: confirm its hue is 20 deg+ from the coral of "dizzy?" so coral stays on the problem only (LOCKED 1). -> Motion designer (scene), Art director (card)
LOCKED: 1 of 2 hold (theme holds; "several in play in every hold" misses at 9.5-11.25 s, fix 3)
What keeps it from 8: the code hold and the end hold keep every act inside one card, so the frame never shows the world reacting across its width; and two text placements slip.
CRITIC: NOT READY (must-fix 1-3: caption over the toggle 13.5-14.6 s, code card at the frame edge 9.5-11.25 s, one-object code hold; fixes go in before the one render)
HAND-OFF (Critic -> owner chat / Motion designer, 13 Dec): draft round 1 judged on the local preview, 21/30, better than 74; NOT READY until fixes 1-3 are in; I confirm the final on the same list. LOCKED: 1 of 2 hold.

## DRAFT REVIEW (critic, round 2, draft #1)
Checked on the local scene at the draft's fingerprint (71ad329f; the CI MP4 cannot be downloaded here, the picture is deterministic; preview word times, so sound and exact word sync are not judged: the EAR and LAB lines are read from the draft report). Frames at 540x960: 4 fps over the whole reel, 12 beats at full size, 30 fps strips at 6.80-7.30, 8.55-9.05, 10.60-11.10 and 13.60-14.10 s; element boxes read from the DOM at 8.5-13.6 s; change per 0.25 s at 180x320 above the caption band. Sheets: /mnt/project-files/reel-75/round2/sheet-4fps.jpg, beats-360.jpg, strips-30fps.jpg.
CLIENT NOTES: 0 of 0 hold (draft #1; no formal client note lines in CLIENT, only CURRENT DRAFT #1)
Round-1 must-fix:
- 1 (caption over the toggle 13.5-14.6 s): NO, in part. The toggle card is now whole and "Respected" reads (13.0-13.75 s), but its bottom edge sits at y 684-686 of 960 and the two-line caption pill's top at y 684 (pixel rows: card ground ends 683, pill rim 684): 0 px clear at 13.0 s, a 1-2 px overlap at 13.3-13.6 s. Target was 3 %+ (29 px of 960) clear.
- 2 (code card at the frame edge): YES. Card 43-496 of 540 at 9.0-10.0 s (8.0 % / 8.1 % clear), 38-502 at the 10.4 s peak (7.0 % each side), centred within 0.2 %; push now 1.03x.
- 3 (one-object code hold): YES in kind, NO in size. A second story-named actor, the "Reduce Motion: On" pill (x 291-497, y 229-278 of 540x960), is dealt at 7.75 s, nudges and glows violet on "prefers" (8.25-8.75 s) and glows mint with a pop as the query lands (9.0-9.5 s), overlapping the code card's glow. But it is 1.9 % of the frame, its change is 1.0-1.6 % of the frame per 0.25 s (target 4-8 %), the nudge is 6 deg (target 15 deg+), its label is about 12 px at 360, and the card's Kit cast line still lists the code hold without it.
Round-1 fixes 4-6: 4 YES ("Respected" 44 px at 1080, on screen 12.0-13.8 s; status line 40 px); 5 YES (page card edges drawn by 10.77 s, first tile shell by 10.9 s, no floating title); 6 YES (no "dizzy?" ghost at 3.25 s; rose tile #efb0c6 about 30 deg from coral #f0705a).
Kit block: card, ground, type scale, word captions, arrival ring (4.25-4.5 s tap, query landing 9.0 s), rings (15.0-17.0 s), idle all on screen; SC deal at its words. Text fit: chip on code line 2, centred, "{" clear (9.25-10.0 s) PASS.
DRAFT REVIEW (critic, 13 Dec, round 2, draft #1): COMPOSITION 7/10 (0.0, 2.5, 10.0, 13.0, 15.5 s), MOTION 7/10 (0.25-2.0, 5.5-6.25, 8.25-10.0, 10.6-11.1, 13.6-14.1, 15-18.3 s), CLARITY 8/10 (4.0, 9.25, 12.0, 13.0 s) = 22/30
VS 74: better than 74's 20/30 (C7 M6 Cl7 on its draft #8): hero at frame 0, code 4 lines in a centred card with 7-8 % air, two story objects act in every hold including the code hold, "Respected" readable; held under 8 by the toggle touching the caption pill at 13.0-13.6 s and a second actor too small to read at phone size.
DRAFT REVIEW: FIX (6 items; 1-2 must-fix before the render, 3 cheap polish before the render, 4-6 carry to next reel)
1. 13.0-13.75 s: the toggle2 card bottom (y 684-686 of 960) touches the caption pill top (y 684). Target: 29 px+ (3 %) clear: lift #page2 to top 225 and #tog2 to top 556 (bottom 652), or shorten #page2 by 30 px; keep the hook band clear. -> Motion designer (scene)
2. 7.75-10.5 s: the "Reduce Motion: On" pill is too small to act as the second object. Target: label 44 px at 1080 (pill about 260x60 css), nudge 15 deg+ on "prefers", the mint pop to 1.2x on the landing, so its change reads 4 %+ of the frame per 0.25 s at 9.0-9.5 s; name it in the card's Kit cast line (code hold). -> Motion designer (build), Art director (card line)
3. 8.88-9.0 s: the query chip flies over "THE CSS" and "@media" on its travel (draft LOOKKIT WARN): route it in from the right of line 1 or lift it above the tag. -> Motion designer (scene)
4. Carry: keyword size, the largest word 138 px at 1080 (2.5x median) against 180 px+ and 4x (N4 WARN); make the hook's "dizzy?" or "swinging" the giant word on the next reel. -> Art director
5. Carry: still gap 1.9 s (LAB; my 4 fps read is lowest at 3.75-4.75 s, 2.2-2.9 % change) and N5 ticks 12 % of actions; give the setting beat a second act and a high tick on small changes. -> Motion designer, Sound designer
6. Final check: re-read FLICKER at 10.70 s and MOTION M1 at 6.83-6.87 s on the render at 30 fps (the local 30 fps strips show a clean become, no A-B-A frame). -> Critic (final)
LOCKED: 2 of 2 hold (theme holds; several in play in every hold now holds at 8.25-10.0 s, thinly, fix 2)
What keeps it from 8: the end of the fix beat crowds the caption, and the code hold's second actor is a corner chip, so the world still does not react across the frame.
CRITIC: NOT READY (draft #1): the toggle card touches the caption at 13-13.6 s and the setting chip in the code scene is too small to read on a phone. Detail: fixes 1-2 must go in before the one render, 3 is cheap polish; I confirm the final on this list.
HAND-OFF (Critic -> owner chat / Motion designer, 13 Dec, round 2): draft #1 22/30, better than 74; must-fix 1-2 (toggle clear of the caption by 29 px+, the Reduce Motion chip bigger with 15 deg+ acts and in the Kit cast line), polish 3; LOCKED: 2 of 2 hold.

## DRAFT #2
CURRENT DRAFT: #2 (13 Dec 2026, run 49094477048, PASS 15ead376, in the app): critic round 2 must-fix 1-2 applied (toggle at 564, 24 px clear of the caption pill; Reduce Motion chip 44 px label, 16 deg nudge, in the Kit cast line). Polish 3 (query chip route over the code tag) carried to the next reel.

## CONFIRM ON DRAFT #2 (critic)
Checked on the local scene at the draft's fingerprint (PREFLIGHT-ALL re-run here: PASS 15ead376, same as Draft run 49094477048; the CI MP4 cannot be downloaded, the picture is deterministic; preview word times, sound not judged). Frames at 540x960 and 2x at 7.75-10.0 and 11.9-14.0 s, the chip's transform sampled at 120 Hz over 7.76-8.5 s and 30 Hz over 9.1-9.5 s, DOM boxes of #page2, #tog2, #rm, #code and the caption pill, pixel rows at x 350 css. Sheets: /mnt/project-files/reel-75/round3/confirm-draft2.jpg, toggle-gap-13.5-2x.jpg.
CLIENT NOTES: 0 of 0 hold (draft #2; CLIENT holds only the CURRENT DRAFT lines, no formal client note lines)
Round-2 must-fix:
- 1 (toggle touching the caption pill): YES. #tog2 bottom at y 660-664 (with its drift) against the pill top at y 684 over 13.0-13.75 s: 20-24 css px of ground between them (pixel rows: card ends 662-663, ground 663-683, pill rim 684), 2.1-2.5 % of the frame against my 3 % target. At phone size (360 px wide) it reads as a clear dark band of 13-16 px, the same weight as the pill's own margin, and "Respected" stays whole: accepted; 29 px is carried as a card-stage layout target.
- 2 (Reduce Motion chip too small): YES in size, partly in act. Label 22 css px (44 px at 1080), pill 254x58 css, reads at phone size (8.5, 9.3 s); the nudge peaks at about 15 deg (7.85 s, decaying wobble to 8.4 s) on the code card's arrival, 0.45 s before "prefers", and on "prefers" itself it carries the lilac glow; the landing pop is 1.10x (9.3 s) against 1.2x; its own area changes 1.7-2.7 % of the frame per 0.25 s (frame total 6.4-10.1 %) against 4 %; named in the Kit cast line (code hold). The code hold now reads as two story objects at phone size.
New on draft #2 (from moving #tog2 to 564 with #page2 at 236): the page card and the toggle card touch. Pixel rows at x 350: page2 ground to y 563, toggle rim from 564, 0 px seam at 11.9-12.5 s, 1-2 px at 13.0-13.75 s (DOM boxes page2 bottom 565-567, tog2 top 564-568). Two cards kissing reads as a mistake at the edges (anchor G3).
Polish 3 (query chip route over "THE CSS"/"@media", LOOKKIT WARN): carried, as the DRAFT #2 note says. TEXT FIT: chip on code line 2, "{" about 6 css px clear (10.0 s) PASS.
Anchor G: G1 FLICKER WARN 7.87-8.27 s is the chip's decaying 15 deg wobble (about 5 Hz, 3 frames per swing, smooth at 120 Hz), not an A-B-A blink; 5.80 and 10.70-10.83 s are re-stepped on the render (item 6 below). G2 PASS (two weights, mono code). G3 NO (the page/toggle seam above). G4 PASS (one hero set, at most two supporting objects). G5 PASS (tiles fade in one by one, the chip glows as it is asked). G6 n/a.
CONFIRM REVIEW (critic, 13 Dec, draft #2): COMPOSITION 7/10 (8.5, 9.3, 12.25, 13.5 s), MOTION 7/10 (7.8-8.4, 9.1-9.5, 11.9-12.5, 15-18.3 s), CLARITY 8/10 (8.5, 9.3, 13.0, 13.5 s) = 22/30; LOCKED: 2 of 2 hold
VS 74: better than 74's 20/30 (C7 M6 Cl7): hero at frame 0, a 4-line code card with 7-8 % air and a readable second actor in the code hold, the toggle clear of the caption; held at 7 for composition by the page/toggle seam and for motion by the 1.8 s still gap and a second actor whose own change stays under 3 % of the frame.
FIX (1 item, must-fix before the render):
1. 11.9-13.75 s: the page card (#page2) and the toggle card (#tog2) touch (0-2 px seam). Target: 8 px+ (css, 16 px at 1080) of ground between them at every frame 10.8-14.6 s, without moving #tog2 off 564 (keeps the 20 px+ caption clearance and SPREAD): #page2 height 320 -> 310 (tiles end at 290, 20 px foot), or #page2 top 236 -> 226. Then PREFLIGHT-ALL and the draft gate; I confirm the seam on the frames (a DOM and pixel-row check, no new review round). -> Motion designer (scene)
CARRY TO NEXT REEL:
1. Stacked cards: lay out the toggle/caption and card/card gaps in the direction card as numbers (caption clearance 3 % / 29 px+, card-to-card 8 px+) so a lower-third fix cannot close another seam. -> Art director
2. Second actor in a code hold: its own change 4 %+ of the frame per 0.25 s, the nudge on the named word (not on the card's arrival), the landing pop 1.2x. -> Motion designer
3. Query chip route over the code tag (round-2 polish 3, LOOKKIT WARN). -> Motion designer
4. Keyword size: one giant word 180 px+ and 4x the median (N4 WARN). -> Art director
5. Still gap 1.8 s (LAB) and N5 ticks 15 %: a second act in the setting beat, high ticks on small changes. -> Motion designer, Sound designer
6. Final check on the render at 30 fps: FLICKER 5.80, 7.87-8.27, 10.70-10.83 s and MOTION M1 6.83-6.87 s; sound by ear, every key word and "page." heard. -> Critic (final)
What keeps it from 8: the cards of the fix set touch, and the world still reacts inside one card at a time rather than across the frame.
CRITIC: NOT READY (draft #2): the shop page card and the Reduce Motion card touch at 11.9-13.75 s. Detail: confirm fix 1 above (#page2 10 px shorter or higher, seam 8 px+); must-fix 1-2 of round 2 landed; once the seam is in and PREFLIGHT-ALL passes I confirm on the frames and write READY, no third review round.
HAND-OFF (Critic -> owner chat / Motion designer, 13 Dec, confirm on draft #2): round-2 must-fix 1-2 landed (toggle 20-24 px clear of the caption, chip 44 px and readable); one new must-fix before the render: page/toggle seam 0-2 px at 11.9-13.75 s -> 8 px+; 22/30, better than 74; LOCKED: 2 of 2 hold.

## DRAFT #3
CURRENT DRAFT: #3 (13 Dec 2026, run 49095757226, PASS 88a700dd, in the app): #page2 height 320 -> 308 so it clears the toggle card by 20 css px (critic confirm on #2).

## CONFIRM ON DRAFT #3 (critic)
Checked on the local scene at the draft's fingerprint 88a700dd (the CI MP4 cannot be downloaded; the picture is deterministic): DOM boxes of #page2 and #tog2 every 1/30 s over 10.6-14.8 s with their opacity, frames at 2x at 11.47, 11.60, 12.25 and 13.75 s. Only #page2 height changed (320 -> 308); its tile foot is now 17-18 css px (12.25 s), clean; nothing else in the frame moved.
CLIENT NOTES: 0 of 0 hold (draft #3; CLIENT holds only the CURRENT DRAFT lines, no formal client note lines)
Fix 1 of the draft #2 confirm (page/toggle seam 8 px+ at every frame 10.8-14.6 s): PARTLY. The draft #3 note's "20 css px" is not what renders: #page2 sits at its 'become' position (top 245-248, bottom 553-556 css, not 544). Settled seam (both cards fully on, 11.60-13.70 s): 7.4 px at 11.60 s, 8-10 px 11.63-12.3 s, 10-14 px 12.3-13.70 s (pixel check at 12.25 and 13.75 s agrees). Miss: the toggle's deal-in overshoots upward and overlaps the page card's bottom edge by up to 2.9 css px at 11.43-11.53 s (4 frames at 30 fps, #tog2 top 551.3-556.9 against #page2 bottom 553.4-555.3, toggle opacity 1), then 7.4 px at 11.57-11.60 s. At phone speed it reads as the toggle bumping into the page card as it lands. The overlap at 13.80-13.90 s is the 'into' exit (page card fading 0.8 -> 0.1 while both collapse): accepted as a transition.
CONFIRM REVIEW (critic, 13 Dec, draft #3): COMPOSITION 7/10 (11.47, 12.25, 13.5 s), MOTION 7/10 (7.8-8.4, 9.1-9.5, 11.43-11.6, 15-18.3 s), CLARITY 8/10 (8.5, 9.3, 13.0, 13.5 s) = 22/30; LOCKED: 2 of 2 hold
FIX (1 item, must-fix before the render):
1. 11.43-11.60 s: #tog2's deal overshoot touches/overlaps #page2 (-2.9 px to 7.4 px). Target unchanged: 8 px+ css at every frame 10.8-14.6 s. Simplest: #page2 top 236 -> 224 (12 px higher; settled seam then 19-26 px, overshoot 9 px+), keeping #tog2 at 564 for the caption clearance; or cap the deal's upward overshoot at 0 px. Re-run PREFLIGHT-ALL and the draft gate; I re-measure with the same 1/30 s DOM probe. -> Motion designer (scene)
What keeps it from 8: unchanged from the draft #2 confirm (the world reacts inside one card at a time; second actor's change under 3 % of the frame).
CRITIC: NOT READY (draft #3): the Reduce Motion card still bumps into the shop page card as it lands (11.43-11.53 s, up to 3 px overlap). Detail: fix 1 above (#page2 top 236 -> 224, or no upward overshoot); the settled gap 8-14 px now holds 11.63-13.70 s. A further round needs the owner chat's go (ground rule 5); the check is a 1/30 s DOM probe, not a new review.
HAND-OFF (Critic -> owner chat / Motion designer, 13 Dec, confirm on draft #3): settled seam fixed (8-14 px 11.63-13.70 s) but the toggle's landing overshoot overlaps the page card by up to 2.9 px at 11.43-11.53 s; one-line fix #page2 top 236 -> 224; 22/30; LOCKED: 2 of 2 hold.

## DRAFT #4 (builder)
#page2 top 236 -> 224 (critic confirm on #3: the toggle overshoot covered the page edge by 2.9 px at 11.43-11.53 s; now about 9 px clear at the overshoot and about 20-26 px once landed).
CURRENT DRAFT: #4 (13 Dec 2026, run 49096975382, PASS f922ac3a, in the app)
DRAFT #4 (13 Dec 2026 16:44 IST): Good (client in the project thread: "Good and I can say better than 74")

## CONFIRM ON DRAFT #4 (critic)
Checked on the local scene at the draft's fingerprint f922ac3a (the CI MP4 cannot be downloaded; the picture is deterministic), with the simulated words shifted to the real voice's sentence starts (0.2 / 3.2 / 7.4 / 10.9 / 14.1 s; the local overshoot lands about 0.15-0.2 s later than on the MP4, the shape is the same): DOM boxes of #page2, #tog2 and every visible element and text line above #page2 every 1/30 s over 10.6-14.8 s with opacity, frames at 2x at 11.10, 11.67 and 12.50 s. Only #page2 top changed (236 -> 224); #tog2 stays at 564, so the caption clearance from the draft #2 confirm is untouched.
CLIENT NOTES: 0 of 0 hold (draft #4; CLIENT holds only the CURRENT DRAFT lines, no formal client note lines)
Fix 1 of the draft #3 confirm (page/toggle gap 8 px+ at every frame while both cards are on): HOLDS. Toggle overshoot (local 11.63-11.70 s, = MP4 about 11.43-11.53 s): 13.1, 8.3 (minimum), 8.8 css px; it no longer touches the page card's edge (frame 11.67 s: a clear dark seam under the page card's glow). At rest 11.80-13.75 s: 19-26 px (12.50 s: 23 px). The 13.9-14.0 s overlap is the 'into' exit (page card fading 0.98 -> 0.12), accepted as before. Margin note: the overshoot minimum is 8.3 px, at the 8 px target, not the 9 px+ the fix estimated; it passes.
Above #page2: no visible text over it in any probed frame (the hook has left; the Reduce Motion chip #rm is fading out at 10.90 s at opacity 0.36 and is gone by 11.00 s, before the page card rises into its band). The page card's 'become' arrival overshoots up to top 188 css (19.6 % of frame) at 11.10 s, well below the safe top and clear of everything; only background world pieces sit above it. Settled top 231-235 css (24 %). Nothing else in the frame moved or got worse.
CONFIRM REVIEW (critic, 13 Dec, draft #4): COMPOSITION 7/10 (11.67, 12.50, 13.5 s), MOTION 7/10 (7.8-8.4, 9.1-9.5, 11.43-11.6, 15-18.3 s), CLARITY 8/10 (8.5, 9.3, 13.0, 13.5 s) = 22/30; LOCKED: 2 of 2 hold
FIX (0 items).
What keeps it from 8: unchanged from the draft #2 confirm (the world reacts inside one card at a time; second actor's change under 3 % of the frame).
CRITIC: READY (draft #4, 22/30; the render may go once the client's reaction to draft #4 is not a Not yet; sound and the last word are judged by ear on the final MP4)
HAND-OFF (Critic -> owner chat / Gatekeeper, 13 Dec, confirm on draft #4): overshoot fix holds (minimum 8.3 px at the toggle's landing, 19-26 px at rest, #page2 clear of the chip, headline and safe top); 22/30; no fixes; READY for the one render pending the client's draft #4 reaction; LOCKED: 2 of 2 hold.
PREFLIGHT-ALL: PASS 5d1d2278 (showreel-75-reducemotion, 46 s)

## RENDER #1 (13 Dec 2026, run 49103196679): FAILED Output QA BULK
OQA BULK: FAIL solid near-white shapes over 150 px for 0.5 s+: 0.0-7.5 s, 11.5-14.0 s (largest 347 px at 7.0 s). The draft-size check passed (none); the render reads the pastel tiles, code card and switch knobs whiter. Fix (builder): tiles, code card x0.86 (code card x0.8), knob #b9ccd4 -> #98aab2, tile image circle .3 -> .18 white; local near-white core at S<0.3 dropped 14748 -> 578 px. Next: draft #5, client Good, render #2.
CURRENT DRAFT: #5 (13 Dec 2026, run 49106974550, PASS 5d1d2278, in the app): colour-only change from #4 (BULK fix), same motion and story.
DRAFT #5 (13 Dec 2026 17:51 IST): Good (client in the project thread: "yes", answering "reply Good here")

## CONFIRM ON DRAFT #5 (critic)
Checked on the local scene (uncommitted tree, colour-only diff from #4: tiles, #e1-#e3, #code, #kn/#kn2, tile circle .3 -> .18; no position, timing or motion line changed), frames at 10 fps, viewed at 4.0, 9.3 and 12.5 s; WCAG contrast of the code text against the new #code gradient.
CLIENT NOTES: 0 of 0 hold (draft #5; CLIENT holds only the CURRENT DRAFT and DRAFT #n reaction lines, no formal client note lines; draft #5 reaction: Good)
Colours: the toned tiles (#c297c9 / #b5a3db / #ce97aa tops) still read as three distinct pastel products on the dark page card at 4.0 and 12.5 s, hue order unchanged, the rose tile still apart from the coral of "dizzy?" (LOCKED 1). The knob #98aab2 still reads clearly against the mint track (12.5 s). The code card is now a mid mauve (#a48bb9 -> #977cae) and sits closer to the world's depth, a gain against the near-white slab of #4.
Code legibility: code lines #2a1638 on the card 5.5:1 top, 4.6:1 bottom (was 8.7 / 6.7): pass at 20 px DM Mono, readable at 9.3 s; the mint (prefers-reduced-motion) slot unaffected. The "THE CSS" tag #6e5682 drops to 2.1 / 1.8:1 (was 3.3 / 2.6): faint at phone size (9.3 s), a label, not story text.
CONFIRM REVIEW (critic, 13 Dec, draft #5): COMPOSITION 7/10 (4.0, 9.3, 12.5 s), MOTION 7/10 (unchanged from #4), CLARITY 8/10 (8.5, 9.3, 13.0, 13.5 s) = 22/30; LOCKED: 2 of 2 hold
FIX (1 item, polish, not blocking): 1. 9.1-11.0 s #ctag colour #6e5682 -> a darker plum with 3:1+ on #977cae (e.g. #4a3560), colour only, no BULK effect -> Motion designer (carry to the next reel if it would cost a render).
What keeps it from 8: unchanged from the draft #2 confirm (the world reacts inside one card at a time; second actor's change under 3 % of the frame).
CRITIC: READY (draft #5, 22/30; client Good on #5; render #2 may go; sound and the last word are judged by ear on the final MP4)
HAND-OFF (Critic -> owner chat / Gatekeeper, 13 Dec, confirm on draft #5): toned colours read well, code text 4.6-5.5:1 legible; one optional polish (THE CSS tag contrast 1.8-2.1:1); 22/30; READY for render #2; LOCKED: 2 of 2 hold.

## RENDER
Render #2 (13 Dec 2026, run 49109660685): OUTPUT QA PASS, SOUND GATE ok -14.0 LUFS / -2.9 dBTP. Render #1 (run 49103196679) failed BULK, fixed in draft #5. Unhidden for 14 Dec 14:00 IST.
