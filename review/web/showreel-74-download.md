# showreel-74-download (web; three-layer plan reel, client yes 12 Dec ~23:53 IST in the project thread, cap $25 for the pack re-check plus this reel; post date: the client decides after the draft, placeholder postOn 2026-12-16 hidden true)

The reel card (studio-handover skill):
IDEA: A plain link to a PDF opens it in the browser's viewer; the download attribute makes the browser download the file. The hero is a lavender file card whose Download button first grows a viewer that takes over the card, then, with the attribute, drops the file into Downloads.
STEP: v3.2 (living world) built on branch claude/kit-living-world, local PREFLIGHT-ALL PASS 0a1c392b, MOTION PASS (coverage 52 %, no sparse moment); draft #5 next. No render before a Good and a post date.
NEXT: Draft PASS -> draft #1 in the app -> the client's Good / Not yet (label ledger row) -> the client picks a post date; no render before that.
TRIED AND REJECTED: indigo card hue 245 (OQA HUE: 21 deg from 63-tel), near-white fields and viewer page (OQA BULK), saturated ground pool (HARMONY H5); toast over the file name (covered "invoice.pdf"): moved over the button.

## SCOUT
SCOUT (13 Dec): topic from the client-approved week plan (design/week-plan-2026-12-09.md, web Sun 13: the download attribute), never built: not in captions.json or review/web (grepped 13 Dec). Frame 0 fault: the card's Download button, tapped at 0.35 s, opens a viewer over everything.
FACTS: CONFIRMED MDN <a> element, download attribute (read 13 Dec 2026): "Causes the browser to treat the linked URL as a download"; "download only works for same-origin URLs, same-origin blob:, and data: schemes. For other URLs, the download attribute is ignored and a normal navigation happens"; "The user may be prompted before a download starts, or the file may be saved automatically".
DO NOT SAY: that it works for files on other sites (the caption says same-origin only); that it always saves silently (the caption says browsers may ask). The toast text is invented UI, not any browser's real wording.
SCOUT: DONE 13 Dec

## SCRIPT
SCRIPT: Why does Download open the PDF instead? / A plain link to a PDF just opens it in a viewer. / Add the download attribute to the link. / Now the browser downloads the file instead of opening it. / Save this for your next download button.
TIMING (Voice check run 49010951031, speed 1.0, alone): line | words | alone s | w/s
1 | 7 | 2.64 | 2.65
2 | 12 | 3.46 | 3.47
3 | 7 | 2.28 | 3.07
4 | 10 | 3.62 | 2.76
5 | 7 | 2.32 | 3.02
SCRIPT: TIMED 13 Dec 43 words, plan 18.5 s, 2.3 w/s; every word heard as written; protected: opens, download, downloads
voice.at 0.2 / 3.39 / 7.4 / 10.23 / 14.75 (pauses about 1.05 s, payoff pause about 1.4 s, by 73's rule pause = at-step - alone + 0.5 s), dur 18.5 s

## THREE LAYERS (design/workflow.md "Three layers")
Core C1-C16: scored by the grader on the draft. Pack: ref-42 (direction card). Ear and Pack report: printed by the Draft run (step "Ear and pack report"), pasted below. Label: the client's Good / Not yet goes into design/studio/label-ledger.md.

## CLIENT
CURRENT DRAFT: #3 (v3) next; #2: client 13 Dec 09:31 IST "Still don't get the feel of Ref 42" (then "We should rebuild the reel but I expect our kit to make those calls"); #1: client Not yet (13 Dec 00:46 IST: "Not yet, all this for such a basic reel?")
CLIENT NOTES: 0 of 0 hold (draft #1)

## LOCKED
- (13 Dec, client approved the style frame) the v2 look: a browser window with a working invoice page as the hero, the code line under it, the Downloads tray below; violet surfaces on a warm night ground, coral only on the problem, mint only on the fix; the file flies along a path into the folder and the ring and tick land.
  13 Dec 09:36 IST: the client chose the v3 rebuild ("Kit first, then reel"), which keeps the approved colours, materials and objects (invoice, button, viewer, code, tray, paper file) but replaces the one-window layout with sets that turn into each other (the client's Ref 42 motion note). The colours, coral-problem / mint-fix and the file flying into the folder still hold.
- one file card on a warm violet night ground, coral only on the problem, mint only on the fix; the Download button is the hero and is tapped three times (opens, opens, saves).
- the viewer grows out of the button and covers the whole card; nothing of the card shows through it once open.

## MANDATORY GATE (design/mandatory.md; builder's evidence from the local stills and PREFLIGHT-ALL on 13 Dec)
1. Topic: PASS: client-approved week plan row; not done before; one fix, no list; a real HTML rule (MDN)
2. Frame 0: PASS: AUTO SUBJECT FILL: 50% at frame 0 (v2); the file card and its Download button at frame 0, the first takeover at 0.35 s, the problem reads by 1 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; card x 60-480 css, camera 1.07x at most
4. No overlap: PASS: AUTO OVERLAP: none; TEXT CLEAR ok (preflight, every 0.25 s)
5. Motion: PASS: STATIC STRETCH none; the card floats all the way, sweeps and a slow drift through the holds
6. Subtitles: PASS: word-by-word pill 66 px with key words in the accent; the two-line end pill 42 px at 1080
7. Voice: PASS: AUTO PREFLIGHT voice: 5 timed sentences, 43 words, voice ends about 17.2 s (reel 18.5 s): fits; 5 timed sentences from voice check 49010951031; dur 18.5 s, last word about 1.4 s before the end
8. Sound: PASS: cues on every tap, the arrow dot, the chip typing, the flip and the toast; one accent hit; LOUD and N14 are read from the draft
9. Payoff: PASS: the badge flips to a mint "saves", the fix tap shows "Saved to Downloads", the last frame holds the chip, the toast and the end pill
10. Facts: PASS: MDN <a> download (read 13 Dec 2026); same-origin limit and prompts in the caption
11. Post data: PASS: captions.json showreel-74-download, channel web, postOn 2026-12-16 (placeholder), postAt 14:00, hidden true
12. Review file: PASS: this file, reel card at the top
13. After the render: n/a: no render before the client's Good and post date
14. Cuts: PASS: AUTO FLOW: cuts 0; FLOW cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none; FLOW dead runs none (window.HOLDS = the end card)
16. Continuity: PASS: AUTO FLOW: continuity 100% (median step 1.1, 6 declared transitions) (v2); FLOW continuity about 78 %
17. Strobes: PASS: AUTO FLOW: strobes 0; FLOW strobes 0
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 90 of 92 animated elements have a cue (98%): ok (v2); ELEMENT SOUND 67 of 69 (97 %)

PREMIUM: animation 8/10, cleanliness 8/10, premium 8/10 (v2, the builder's own read of the stills beside the approved style frame; the grader's read follows on the draft)
References used (design/references.md): Ref 42 through the ref-42 pack (direction card); kit PL as 73-required.

REVIEWER STILLS: NOT RUN (one stills sheet checked by the builder, CLAUDE.md stage 2)

## DRAFT #1 (run 49012757034, branch claude/web-74-download-1797100436): DRAFT: PASS 242aa65c, draft #1 in the app (8.8 MB; push waits for the grade)
23 pass, 0 fail, 4 warn: PACE 2.60 w/s (sentences 2.99 / 4.05 / 4.12 / 3.11 / 3.80), ENDING last word 2.0 s before the end, LOUD -13.9 LUFS / -2.8 dBTP, HARMONY H5 0.022, BULK none, SPREAD 5 %, HUE 265 deg, POP ok, VARIETY 16 %, CALM 4.8 %, MUTE ok, N14 -24 ms. WARN: FLICKER (1.17 / 1.67 / 2.27 / 3.30 s, the viewer in and out), N5 0 high ticks, N4 no 180 px key word, LOOKKIT fractional text.
EAR AND PACK (report only, printed by the Draft run): -13.9 LUFS, LRA 1.3, true peak -2.8; side -47.7 vs mid -16.5 dBFS (near-mono; S1 MISS by the -45 dB line); 31 confident effects, 0 in a voice gap, and NO voice gap of 250 ms+ found at all: the kit's bed fills the pauses, so S4 reads 0 and S9 "no bed music" is not met (Ref 42 has no bed). FLAGS for the client's ears: 4.63 s widest effect, 7.45 s loudest (+2 dB vs voice, the chip typing start, not a section turn), 12.72 s busiest second (4 effects). PACK-CHECK: 0 meet, 2 miss, 27 not measured.
GRADE (project thread, Opus, from the 2 fps strip of the preflight preview; the draft MP4 cannot be downloaded in this container): gut 7/10 beside Ref 42 = 9. Clear story, clean edges, every beat has a cause; weak: (1) the hero is small (33 % fill) and the lower 40 % sits empty until the end pill, (2) the last 5 s hold one frame with only the float and drift, (3) no big key word (N4), the viewer's in and out flickers (FLICKER warns). Core: C3 yes (the viewer's own tap), C5 yes, C14 yes (the opened viewer is the before), C6 one form change (badge) only, C16 yes (icon, size, badge, toast). Fix pass if the client says Not yet: card 15-20 % bigger and lower, a big "download" word on the flip, the end hold shortened by about 1 s, the bed ducked in the pauses (S4/S9).

## CLIENT ON DRAFT #1 (13 Dec 00:46 IST): Not yet, "all this for such a basic reel?"
LESSON (project thread): the three layers judge, they do not design. The reel was built on 73-required's quick-reel scene (one card, one badge) with no art-direction pass, so it passed every gate and still read as a template. The pack and the checks raise the floor; the ceiling needs the Opus art-direction pass (ground rule 10) and a look still beside Ref 42 BEFORE the build. Next step is the client's call (rebuild with art direction, drop, or decide Mon 14).
PREFLIGHT-ALL: PASS 59e055d0 (showreel-74-download, 49 s)

## DRAFT #2 (v2, run 49017265956, branch claude/web-74-download-d2-1797103373): DRAFT: PASS 59e055d0, draft #2 in the app (10.4 MB)
23 pass, 0 fail, 4 warn: N14 -11 ms; WARN FLICKER (11.90 s, the mint flip), N5 0 high ticks, N4 no 180 px key word, LOOKKIT (the chart line and the dashed slot read as path lines: both are on purpose, a drawn chart and the empty slot left by the file).
EAR AND PACK: -13.9 LUFS, true peak -2.7; near-mono (side -48 vs mid -16.5); 35 effects, 0 in a voice gap and no voice gap found (the kit bed fills the pauses: S4/S9 as on draft #1). FLAGS: 0.28 s first effect, 7.45 s loudest (+2 dB, the code typing start), 11.86 s busiest second (flip, tap, flight). PACK-CHECK 0 meet, 2 miss, 27 not measured.
GRADE (project thread, from the local stills beside the approved style frame): gut 8/10: the hero fills the frame, every beat has a verb (viewer swallows the page, code types, flip, flight, ring), a visible promise and payoff (Nothing yet -> 1 file saved), a callback (the paper icon becomes the saved file). Weak: no big key word (N4), the end hold is long, the bed under the pauses.

## CLIENT ON DRAFT #2 (13 Dec 09:31 IST): "Still don't get the feel of Ref 42, can you read the motion and identify?"
Motion read (review/kit/beats-2026-12-13.md): five gaps, none of them colour (hidden flight with no landing reward, see-through viewer crossfade, nothing arrives, no reward light, one set for 18 s). Client: "We should rebuild the reel but I expect our kit to make those calls"; chose "Kit first, then reel, ~$16-20". Kit: PB beat planner + draft check MOTION (PR #3626). MOTION on draft #2: WARN on all five.

## V3 (beat planner rebuild, branch claude/web-74-download-v3)
Built from PB.plan (direction card "Kit PB:"). Local: PREFLIGHT-ALL PASS c88ac324; MOTION PASS (0 ghosts, 16 flights seen and rewarded, 3 % of objects on screen at 0 s, longest set 4.5 s); SAFE ok; OVERLAP none; FLOW continuity 78 %; ELEMENT SOUND 72/74. LOOKKIT WARN: text scaled at rest by the camera zoom (1.04x) and the button breath.
Kit fix found while building: the beat planner's header comment held its own markers, so a second kit-inline broke the scene; fixed in scripts/kit/beats.js. Become now hands over in 0.15 s on the old box (OQA POP) and inner parts start at 30 % of the move; travel reward 'pop' for a slot inside text (TEXT CLEAR).

## DRAFT #3 (v3, run 49067506846, branch claude/web-74-download-v3): DRAFT: PASS c88ac324, draft #3 in the app (14.3 MB; push waits for the grade)
24 pass, 0 fail, 4 warn: FLICKER (0.43-0.53 s, 5.23-5.53 s: the deal-in and the small viewer), N5 0 high ticks, N4 no 180 px key word, LOOKKIT (tok2 passes over ">" at 8.53 s; text scaled at rest by the 1.04x camera). MOTION PASS. -14.0 LUFS, true peak -2.6. Pack ref-42: T9-T13 meet, 2 miss (S4/S9 as on every kit reel).

## CLIENT ON DRAFT #3 (13 Dec 10:19 IST): "Looks good but it should look more relevant on the expectations and more cleaner journey of the elements as they come to screen and go away from it, can you run a check once?"
Frame-by-frame check of every entrance and exit (handoff-log 13 Dec "clean journey"): the deal replayed its flight (kit bug), the card was dealt over the button, the become showed an empty dim box and a bullseye ring, the invoice card blinked out, the save card rose through the leaving tray, two caption pills overlapped at the end. All fixed in the kit and the scene.

## DRAFT #4 (v3.1, run 49069550038 re-run after a speech-model download rate limit, branch claude/kit-clean-journey): DRAFT: PASS 6dafe3f8, draft #4 in the app (13.9 MB)
24 pass, 0 fail, 4 warn: FLICKER down from 67.7 / 76.0 to 9.8 / 20.3 / 14.7 (the deal fix), N5, N4, LOOKKIT (token passes ">" at 8.53 s; camera zoom on text). MOTION PASS.


## CLIENT ON DRAFT #4 (13 Dec 11:03 IST, via the owner chat): "What works best for the animation at each stage, I'm okay with it ... at times when there are not much to show on the screen, it looks really tiny ... design it as a world where many things are moving and out of which the hero elements are doing their job as coming forward, get the job done and just settle down ... whatsoever changes we are incorporating, we should go to Git as well." Good job.
- Read: motion choices at each stage are ours. Measured on draft #4: 18 of 33 moments under 35 % of the safe area (mean 36 %).

## V3.2 LIVING WORLD (branch claude/kit-living-world)
- Kit: PB.world (topic pieces at three depths, always drifting, quiet bands), hero forward and settle in PB.plan, MOTION M6 SPARSE; rule in design/gold.md "Living world"; skills motion-designer v8, art-director v6.
- Scene: PB.world(st, { kinds: win, file, chip, cursor, arrow, dot; cols 5, rows 7, scale 1.3, quiet [[.13, .29]], seed 74 }). Sets and timing unchanged (LOCKED holds: the client's v3 layout).
- Local: PREFLIGHT-ALL PASS 0a1c392b; MOTION PASS, coverage 52 %, 0 sparse moments; LOOKKIT WARN as draft #4 (text scaled by the camera push).
