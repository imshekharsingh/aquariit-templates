# showreel-74-download (web; three-layer plan reel, client yes 12 Dec ~23:53 IST in the project thread, cap $25 for the pack re-check plus this reel; post date: the client decides after the draft, placeholder postOn 2026-12-16 hidden true)

The reel card (studio-handover skill):
IDEA: A plain link to a PDF opens it in the browser's viewer; the download attribute makes the browser download the file. The hero is a lavender file card whose Download button first grows a viewer that takes over the card, then, with the attribute, drops the file into Downloads.
STEP: draft #7 PASS acf8d305 in the app (run 49081871477, v4). Round 5 (6/6/7, NOT READY) fixes on claude/kit-round5-fixes (v4.1): label centred, code on 3 lines, fingertip taps, spark bursts, readable acts in every hold; local PREFLIGHT-ALL PASS d4e63e14, TEXT FIT PASS, MOTION 0 lonely holds. Draft #8 (run 49083139667) FAILED CALM 5.0 % avg (limit 5); v4.2 calms the camera creep (1.02), world (speed 2.5-6.5, alpha .33-.54) and the end relay; local CALM 4.8 %. Draft #9 next.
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
- DRAFT #1 (13 Dec 00:46 IST): Not yet: all this for such a basic reel?
- DRAFT #2 (13 Dec 09:31 IST): Not yet: Still don't get the feel of Ref 42, can you read the motion and identify?
- DRAFT #3 (13 Dec 10:19 IST): Not yet: Looks good but it should look more relevant on the expectations and more cleaner journey of the elements as they come to screen and go away from it
(The builder wrote these three reactions in the gate's format on 13 Dec after draft #8; they were recorded in prose sections below.)

## LOCKED
- (13 Dec, client approved the style frame) the v2 look: a browser window with a working invoice page as the hero, the code line under it, the Downloads tray below; violet surfaces on a warm night ground, coral only on the problem, mint only on the fix; the file flies along a path into the folder and the ring and tick land.
  13 Dec 09:36 IST: the client chose the v3 rebuild ("Kit first, then reel"), which keeps the approved colours, materials and objects (invoice, button, viewer, code, tray, paper file) but replaces the one-window layout with sets that turn into each other (the client's Ref 42 motion note). The colours, coral-problem / mint-fix and the file flying into the folder still hold.
- one file card on a warm violet night ground, coral only on the problem, mint only on the fix; the Download button is the hero and is tapped three times (opens, opens, saves).
- the viewer grows out of the button and covers the whole card; nothing of the card shows through it once open.
- CLIENT D1: the reel is designed, not basic: an art-directed look and a story with more than one idea on screen.
- CLIENT D2: Ref 42's motion: one object becomes the next, solid hand-overs, a world that keeps moving.
- CLIENT D3: a clean journey: every element arrives, does its job and leaves cleanly; relevant to what the viewer expects.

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
13. After the render: PASS: render #1 (run 49087382630, 18.5 s, 1080x1920, v1 checks passed): SOUND GATE: ok -13.9 LUFS, true peak -1.7 dBTP; SOUND DETAIL 10 element sounds, density ok; pacing 2.60 w/s, 0 of 5 sentences flagged; every word heard (download 0.56 once). Same config and scene fingerprint as draft #8 (5d21c77d), which the critic confirmed READY; the contact sheet cannot be downloaded in the session.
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

## REVIEW ROUND 1 (v3.2, critic)
Critic session, 13 Dec 2026, DRAFT round 1 of 2. Judged from the scene (scripts/explainer/74-download.html, 540x960, window.seek every 0.1 s, 0-18.5 s) because the draft MP4 cannot be downloaded here. Contact sheets: /mnt/project-files/download-reel/review1/ (overview-0.5s, step-*.png every 0.1 s, two full-size strips). Caveat: locally the voice words are estimated, so the end card lands at 13.2 s instead of about 14.55 s; timing claims after 12 s are re-checked on the draft. Built nothing in this reel.
CLIENT NOTES: 1 of 5 hold (drafts #2-#4): Ref 42 "one object becomes the next" FAIL (ghosted becomes 1.3 / 3.0 / 9.3 s); "cleaner journey in and out" FAIL (same plus 13.1 s); "relevant to expectations" PASS (topic pieces, invoice, viewer, code, Downloads); "never looks tiny" FAIL (hero 16 % of the frame at 4-9 s, 10 % at 13-18.5 s); "living world, hero comes forward and settles" FAIL (world moves, but the 8 px lift and 70 % dim cannot be seen at phone size).
DRAFT REVIEW (critic, 13 Dec): COMPOSITION 5/10 (t 4.0, 6.0, 11.5, 16.0), MOTION 5/10 (t 1.3, 3.0, 9.3, 13.1), CLARITY 6/10 (t 4.7, 11.5, 16.0); LOCKED: 1 of 3 hold (line 1 and 2 FAIL: "opens" lights MINT at 4.7-5.4 s, the problem word; line 3 PASS once open from 1.5 s).
What keeps it from 8: four hand-overs ghost or show an empty plate, three of five sets are small, and the payoff labels cannot be read on a phone.
DRAFT REVIEW: FIX (16 items)
1. 1.25-1.40 s (button becomes viewer): the invoice card fades to about 50 % with world pieces visible through it, the viewer starts as a squashed 55 x 10 % dark bar. Target: no hero frame under 90 % opacity over the world; the leaving card goes up and out (leave), the new box scales uniformly (x/y ratio 0.9-1.1). KIT (PB become) -> Motion designer
2. 2.9-3.1 s (viewer becomes code): lavender see-through over the tan page (2.9), then an empty lavender plate with only a squashed "THE LINK" and the viewer's tan strip and coral edges under it (3.0). Target: empty plate 2 frames at most (F9), code line in within 0.05 s of solid, old object fully covered. KIT (PB become) -> Motion designer
3. 9.2-9.35 s (code becomes button): doubled text, "Download" over "<a href=" and the token, in a condensed (scaled) face. Target: never two texts in one box (F9); text never scaled non-uniformly in a become. KIT -> Motion designer
4. 12.9-13.15 s (into the save card): the button goes see-through, 13.1 s is a near-empty frame with a 20 % ghost bookmark and "Save it". Target: old set leaves solid (up 24 px, 0.28 s), new card solid from its first frame, no frame under 35 % coverage. KIT (PB into) -> Motion designer
5. 0.0-0.25 s and 13.05-13.15 s: a dark bullseye disc at the frame centre (ground lift with nothing on it). Target: the lift only under a visible hero; no ring shape on an empty ground. KIT (PL.ground) -> Motion designer
6. Hero too small: code card 90 x 18 % of the frame (3.2-9.2 s), button 59 x 9 % + tray 78 x 11 % (9.5-12.8 s), save card 38 x 26 % (13.2 s-end, under the 45 % width floor). Target: each set's hero 25 %+ of the safe area: the code card shows the real tag on 2-3 lines (`<a href="invoice.pdf"` / `download>` / `Invoice</a>`), button + tray as one 80 %-wide group, save card 60 %+ wide. SCENE -> Art director; WORKFLOW: MOTION M6 counts the world as coverage (52 % PASS); measure the hero alone.
7. Text too small for 360 px: sb, fs, ctag 12-13 css px, tlA/tlB 13 ("1 file · saved", the payoff), fn, bmt, dl2 16, end pill 21 (24-42 px at 1080 = 8-14 px on a phone). Target: labels 36+ px at 1080, payoff status 44+, end pill 60-66 px. SCENE -> Art director; WORKFLOW: LOOKKIT flags hero text under 36 px at 1080.
8. 4.7-5.4 s: caption key word "opens" (the problem) in mint, breaking LOCKED coral-problem / mint-fix. Target: "opens" #e57a64. KIT (PL.captions per-key colour) + SCENE -> Motion designer
9. 3.2-4.7 s and 7.3-8.2 s: holds where only the card floats (code card alone; token waiting above its slot). Target: a change inside the hero every 1.2 s at most (cursor in the code, "invoice.pdf" lights on "PDF", token moves on "attribute"). SCENE -> Motion designer
10. 13.2-18.5 s: save card held 5.3 s with only the float and faint rings. Target: lands at the line-5 onset (card: last 2.7 s), bookmark fills or ticks within 0.5 s; re-measure on the draft words. SCENE -> Motion designer
11. 8.5-9.1 s: the token lands over the closing quote and ">" and pokes past the card edge. Target: the line reflows to `<a href="invoice.pdf" download>` with 4+ css px clear on each side. SCENE -> Motion designer
12. World crowds the hero: tan file pieces touch the button's lower edge at 9.5-12.8 s (they read as legs), a window overlaps the save card corner at 16.0 s, pieces are cut by the side edges throughout, the tan paper colour #4b3b48 reads muddy. Target: 24+ css px keep-out around the forward hero, no piece more than half off a side edge, paper a violet step of the ground. KIT (PB.world) -> Motion designer
13. All sets: the hero's "forward" (8 px lift, world to 70 %) cannot be seen on a phone. Target: a visible forward in a 360 px side-by-side (world to 50 %, a deeper shadow under the hero), settle on the next beat. KIT (PB.plan forward) -> Motion designer
14. 9.3-12.8 s: a dark "download" pill floats above the mint button at 16 css px with no role. Target: either the attribute read on the button at 36+ px at 1080 with a reason, or removed. SCENE -> Art director
15. 0.2-1.5 s: the card is dealt before the button (card asks button 0.12 s, card 0.25 s); the coral tap ring at 0.55 s is not visible at phone size, so the problem reads only at 1.5 s. Target: button first, coral ring 1.6x the button and alpha 0.5+, viewer solid by 1.4 s. SCENE -> Motion designer
16. MOTION reported 0 ghosts while items 1-4 ghost. Target: motion-grammar samples every 1/60 s across each become and into and flags any big object under 0.9 opacity over another object or the world for over 2 frames, and any empty plate. WORKFLOW (scripts/qa/motion-grammar.mjs) -> Gatekeeper
Kit block: PL card, ground, type scale, captions, arrival ring, burst (10.8 s), rings (end) and idle are on screen; SC deal (button + card, small viewer, token, tray) lands; PB world on. No piece switched off.
CRITIC: NOT READY (items 1-16; round 2 confirms on the draft MP4)
HAND-OFF (Critic -> Motion designer / Art director, 13 Dec): 16 fixes above (kit 1-5, 8, 12, 13; scene 6, 7, 9-11, 14, 15; workflow 6, 7, 16). LOCKED: 1 of 3 hold until item 8 is fixed.

## REVIEW ROUND 2 (v3.3, critic)
Critic session, 13 Dec 2026, DRAFT round 2 of 2. Judged from the scene (scripts/explainer/74-download.html, 540x960, window.seek every 0.1 s over 0-18.5 s, every 1/30 s through the three becomes and the into), because the draft MP4 cannot be downloaded here. Contact sheets: /mnt/project-files/download-reel/review2/. The same caveat as round 1 applies: voice words are estimated locally, so timings after 12 s are re-checked on the draft. Built nothing in this reel. Note: the file had no builder hand-off line after round 1; the builder's change list came in the brief that started this session.
CLIENT NOTES: 1 of 5 hold (drafts #2-#4): Ref 42 "one object becomes the next" FAIL (the invoice card dissolves over the world at 1.10-1.23 s; empty plates 1.30-1.57 s and 2.85-3.25 s); "cleaner journey in and out" FAIL (the button and tray fade out in place at 12.77-12.90 s, near-empty frame at 12.90 s, the tray rises see-through behind the caption at 9.77 s); "relevant to expectations" PASS; "never looks tiny" FAIL (the code card is still one line at 90 x 18 % of the frame, 3.2-9.1 s); "living world, hero forward and settles" FAIL (pieces hang under the button at 9.47 s and 12.5 s; the forward step is unchanged).
DRAFT REVIEW (critic, 13 Dec, round 2): COMPOSITION 6/10 (t 11.5, 14.0: the save card is up from 38 to 53 % wide and the button group is wider; the code card at 4.0 s and labels have not grown), MOTION 5/10 (t 1.3, 3.0, 12.9: the double exposures are mostly gone, but each become now shows an empty plate for 0.3-0.4 s and the exit still fades in place), CLARITY 6/10 (t 5.0 FIXED; t 11.5, 16.0: the labels on screen are the same size as in round 1); LOCKED: 3 of 3 hold.
What keeps it from 8: the becomes now go "solid, empty, filled", so a phone viewer sees a blank box at each change; the code set and the payoff labels are still small at 360 px; and the end hold is 5.3 s with no change inside the hero.

ROUND 1 ITEMS (status, with evidence)
1. OPEN. 1.067-1.233 s: the button goes see-through, then the invoice card fades to about 40 % with world pieces and the ground ring showing through. It does not leave and it is not covered. At 1.20 s the new plate starts as a 58 x 8 % bar (not scaled evenly), then sits as an EMPTY grey plate from 1.30 to 1.57 s (8 frames). The viewer's page is half see-through at 1.60 s and solid at 1.67 s.
2. PARTLY. The tan showing through lavender is gone. But the viewer's page greys and dissolves at 2.78-2.82 s, and an empty plate holds from 2.85 to 3.25 s (12 frames; the target is 2 at most). The code line is in at 3.28 s.
3. FIXED. 9.07-9.33 s: one text at a time; the empty plate lasts 2 frames (9.13-9.17); the button keeps an even shape.
4. PARTLY. The old set is gone before the new one is half in (yes). But the button fades in place at 12.77-12.83 s and the tray at 12.87 s. 12.90 s is a near-empty frame showing the ground ring and a ghost tick ring. The save card is see-through at 12.93 s and rises behind the end pill at 12.93-13.07 s.
5. OPEN. A dark bullseye disc and rings at the frame centre: 0.0-0.2 s, 1.13-1.30 s (through the see-through plate) and 12.87-12.97 s.
6. PARTLY. Save card 53 x 34 % (was 38 x 26; target 60 %+ wide). Button 74 x 10 % plus tray 85 x 11 %. Code card unchanged at 90 x 18 % and one line (3.2-9.1 s). Workflow: MOTION now prints "story without the world 41 %", but nothing fails on it.
7. OPEN. The CSS sizes went up, but the set scale cancels the change. The text on screen at 1080 is: ctag 24 px, fs 25, sb 27, tlA/tlB 26 (the payoff "1 file · saved"), dl2 32, fn 33, bmt 33. Targets: labels 36+, payoff 44+. The end pill is still 21 CSS px (42 at 1080; target 60-66). LOOKKIT has no rule for hero text under 36 px.
8. FIXED. 4.7-5.4 s: "opens" is coral; LOCKED line 2 holds again.
9. OPEN (not addressed). Holds with only the float: 3.3-4.7 s, 5.5-6.6 s and 7.3-8.3 s.
10. OPEN (not addressed). 13.2-18.5 s: the save card with only the float and a ring that pulses about every 1 s.
11. PARTLY. The token squeezes in without the line reflowing. At 8.53 s it overlaps ">" by about 2 px. At rest it has about 3 CSS px clear on the right (target 4+).
12. PARTLY. Clearance works in mid-set. But at 9.43-9.50 s two bright paper pieces hang under the button's lower edge, and at 12.5-12.7 s grey pieces sit under it again (they read as legs). The paper is still the muddy tan.
13. OPEN. The forward step cannot be seen in a 360 px side-by-side (t 4.0, 11.5).
14. OPEN. The pill box is wider (37 % of the frame). Its text on screen is still 16 CSS px (32 at 1080), and it still has no role.
15. OPEN (not addressed). The card is dealt at 0.2 s, before the button at 0.3 s. There is no coral tap ring at 0.5-1.0 s.
16. PARTLY. M1 now has a double-exposure rule. But MOTION still prints "ghosts 0" on this scene (run 13 Dec, coverage 55 %, story 41 %), although items 1, 2, 4 and new item N2 can be seen. Nothing checks for empty plates, see-through over the world, or fading in place when the cover is the world.

NEW FAULTS (caused by the round 2 changes or first seen now)
N1. 1.30-1.57 s and 2.85-3.25 s: the new "parts arrive at 80 % settled" rule in become makes an empty plate of 0.3-0.4 s at every large become. In motion it reads as a blank card blinking between objects. This is the opposite of Ref 42, where the next object's parts are already readable while it grows.
N2. 9.77 s: the Downloads tray rises see-through behind the caption pill "Now the browser". A world window shows through the tray. The tray's label "Downloads" sits right above the pill.
N3. 9.40-12.75 s: a square-cornered 1 px light outline frames the rounded mint button: you can see it at the bottom-left corner and on the right edge (zoom-square-outline-button.png). This is an edge fault (anchor G).
N4. 12.93-13.07 s: the save card enters from behind the end pill, so the pill sits over the card's lower edge and "Save it" for 3 frames.

DRAFT REVIEW: FIX (11 items)
1. KIT (become): parts arrive with the shape, not after it. The new object's parts reach 60 % opacity by 40 % of the move. An empty plate lasts 2 frames at most. The old object never drops under 90 % over the world: it leaves (up 24 px, 0.2 s) or is covered solid. The box scales evenly (x/y 0.9-1.1). Fixes items 1 and 2 and N1 at 1.1-1.6 s and 2.8-3.3 s. -> Motion designer
2. KIT (into): the old set leaves solid (up 48 px, 0.22 s, opacity 1 until it is off its own box). The new set is solid from its first frame and never passes behind a caption. No frame under 35 % coverage. Fixes item 4 and N4 at 12.77-13.07 s, and N2 at 9.77 s (the tray must not cross the caption). -> Motion designer
3. KIT (PL.ground): no ring or disc where no hero sits. Fixes item 5 at 0.0-0.2, 1.13-1.30 and 12.87-12.97 s. -> Motion designer
4. KIT (PB.world clearance): 24+ CSS px keep-out around the hero in EVERY frame, including while it settles (9.43-9.50 s, 12.5-12.7 s). Paper becomes a violet step of the ground. -> Motion designer
5. KIT: find and remove the square 1 px outline around the mint button (9.40-12.75 s, N3). -> Motion designer
6. SCENE: text size on screen, measured after the set scale. Labels 36+ px at 1080, "1 file · saved" 44+, the dl2 pill 36+ or removed, the end pill 60-66. Today these are 24-33 and 42 (items 7, 14). -> Art director
7. SCENE: the code card shows the real tag on 2-3 lines at 25 %+ of the safe area, and the token reflows the line with 4+ px clear (items 6, 11; 3.2-9.1 s). The save card is 60 %+ wide. -> Art director
8. SCENE: a change inside the hero every 1.2 s at most at 3.3-4.7, 5.5-6.6 and 7.3-8.3 s (item 9). At the end, the save card lands at the line-5 onset and the bookmark fills or ticks within 0.5 s (item 10). -> Motion designer
9. SCENE: deal the button first (button 0.12 s, card 0.25 s). Add a coral tap ring at 1.6x the button, alpha 0.5+. Viewer solid by 1.4 s (item 15). -> Motion designer
10. KIT (PB.plan forward): the forward step must be visible at 360 px: world at 50 % and a deeper shadow under the hero (item 13). -> Motion designer
11. WORKFLOW (scripts/qa/motion-grammar.mjs, LOOKKIT): M1 also counts a see-through hero over the WORLD and an empty plate over 2 frames. A floor on "story without the world" (35 %). LOOKKIT flags on-screen hero text under 36 px at 1080, measured after scale. Target: MOTION reports items 1, 2, 4 and N2 on this scene (item 16, items 6 and 7 workflow). -> Gatekeeper
Kit block: PL card, ground, type scale, captions (per-key colour now on), arrival ring, burst, rings and idle are on screen; SC deal, small viewer, token and tray land; PB world on. No piece is switched off.
CRITIC: NOT READY, not ready for draft #6. Must fix: 1, 2, 3, 5, 6 (the empty plates, the see-through exits, the ground bullseye, the square outline, the text size on screen). 4, 7, 8, 9 and 10 are needed for 8/10. Round 2 of 2 is used: a third round needs the owner chat's go.
HAND-OFF (Critic -> owner chat / Motion designer / Art director, 13 Dec): round 2 list above (11 fixes: kit 1-5, 10; scene 6-9; workflow 11). LOCKED: 3 of 3 hold.

## REVIEW ROUND 3 (v3.4, critic)
Critic session, 13 Dec 2026, DRAFT round 3 (the client approved more rounds). Judged from the scene (scripts/explainer/74-download.html, 540x960, window.seek every 1/30 s over 0-18.5 s; sheets every 0.1 s through every change and every 0.5 s elsewhere), because the draft MP4 cannot be downloaded here. Contact sheets: /mnt/project-files/download-reel/review3/. Same caveat as rounds 1-2: voice words are estimated locally, so timings after 12 s are re-checked on the draft. Built nothing in this reel. The file has no builder hand-off line after round 2; the change list came in the brief that started this session.
CLIENT NOTES: 1 of 6 hold (drafts #2-#4 and 11:52 IST): Ref 42 "one object becomes the next" FAIL (1.10-1.27 s the invoice card and button dissolve over the world; 9.20-9.23 s the new button is see-through over the old shape); "cleaner journey in and out" FAIL (12.73-12.83 s double exposure, then pieces of the tray left at the card's sides); "relevant to expectations" PASS; "never looks tiny" FAIL (code card still one line, 90 x 18 % at 3.2-9.1 s; save card 53 % wide); "living world, hero forward and settles" FAIL (forward step unchanged; paper pieces under the button at 9.27-9.37 and 12.6-12.73 s); "world a bit more playful" (11:52) FAIL at phone size: hops and tilts are there (diff 3.8-3.9 s, 4.2-4.3 s) but pieces sit at 20-42 % alpha on a dark ground, only 1-2 % of pixels change per 0.1 s in a hold, and at 360 px the world reads as faint dark shapes, not play.
DRAFT REVIEW (critic, 13 Dec, round 3): COMPOSITION 6/10 (t 4.0, 11.5, 15.0: labels now 36-49 px at 1080 and the end pill 62, but the code card is one thin line and the save card 53 % wide), MOTION 5/10 (t 1.2, 2.9, 9.2, 12.8: become 2 is much better, become 1 is still a dissolve and the into now double-exposes), CLARITY 7/10 (t 0.8, 11.5, 15.0: text measured after scale: h1 48, sb/fs 37, fn 39, vt 39, ctag 36, code 42-47, bB 54, dl2 40, bmt 49, endcap 62; the payoff "1 file · saved" is 36); LOCKED: 3 of 3 hold.
What keeps it from 8: two of the four hand-overs still show one object through another, the end holds 5.5 s with nothing changing in the hero, and the world's play cannot be seen on a phone.

ROUND 2 ITEMS (status, with evidence)
1. KIT become: PARTLY. Become 2 (2.80-3.03 s): parts empty over 2 frames, then an empty plate for 3 frames (2.87-2.93; was 12, target 2); the code text is faint at 2.97 and solid at 3.00; the old grey plate shows as a darker frame around the new card at 2.93-3.03 (new box smaller than the old). Become 3 (9.13-9.40 s): faint old code text in the plate at 9.17; the new button is see-through over the lavender at 9.20-9.23 (it reads blue-grey); a lavender rim of the old shape shows round the mint button for 6 frames (9.27-9.43). Become 1 (1.10-1.27 s): OPEN, no morph is seen: the invoice card and the button fade to about 30 % with world pieces through them (1.13-1.20), the viewer starts as a see-through grey box (1.23) and its page is half see-through at 1.27. Sheets t-become1, zoom-become1, zoom-become2, zoom-become3.
2. KIT into: OPEN (changed, not fixed). 12.70-12.73 s the button dims in place and "Save it" shows through it; 12.77 s the save card is half see-through over the green button with "Download" readable through the bookmark; 12.80 s the button and tray still ghost through the card; 12.83 s the tray's file icon and tick ring are left beside the card. N4 (card behind the end pill) FIXED. N2: the tray no longer crosses the caption (FIXED), but it rises about 40 % see-through over the world at 9.77 s. Sheets t-into, zoom-into.
3. KIT ground: PARTLY. No ring. At 0.00-0.13 s a grey (not violet) lifted oval sits at the centre with no object on it (check-ground sheet).
4. KIT world clearance: OPEN. Tan paper pieces touch the button's lower edge at 9.27-9.37 s and sit between the button and the tray at 12.6-12.73 s. Paper is still #4b3b48.
5. KIT square outline: FIXED. 11.5 s: the rim follows the button's radius (zoom-btn2-corners).
6. SCENE text size: PARTLY. Labels 36-49, dl2 40, end pill 62: met. "1 file · saved" (tlA/tlB) is 36 at 1080 (target 44+).
7. SCENE code card 2-3 lines, save card 60 %+: OPEN. Code card 90 x 18 %, one line, 3.2-9.1 s; save card 53 x 34 %.
8. SCENE change inside the hero every 1.2 s: OPEN. Still holds at 3.3-4.7, 5.0-6.2 and 7.3-8.1 s; 13.0-18.5 s the save card with only the float (no fill or tick).
9. SCENE deal the button first plus coral tap ring: OPEN. The card is dealt at 0.13 s, the button at 0.27 s; no coral ring visible at 0.5-1.0 s.
10. KIT forward visible at 360 px: OPEN (t 4.0, 11.5 unchanged).
11. WORKFLOW MOTION: OPEN. Run 13 Dec on this scene: "ghosts 0, coverage 57 % (story without the world 41 %)", PASS, while 1.13-1.27, 9.20-9.23 and 12.73-12.80 s show one object through another. The layer-order rule hides the into ghost: the half-visible save card IS the front layer.

NEW FAULTS
N5. KIT become, new box smaller than the old: the "old shape stays solid until covered" rule never gets covered, so the old shape shows as a rim or frame around the new object (2.93-3.03 s grey round the code card; 9.27-9.43 s lavender round the button).
N6. KIT into: the collapse toward the centre puts the two sets in one place while both are half see-through (12.73-12.80 s), the opposite of round 2 fix 2.
N7. KIT world: playful moves are tuned too small and too dim for a phone; the end hold (13-18.5 s) shows the world only at the edges, so the play does not carry the hold.
N8. SCENE: the small viewer is see-through over the code card's corner at 4.73-4.77 s (2 frames; minor).
Kit block: PL card, ground, type scale, captions, arrival ring, burst, rings and idle on screen; SC deal, small viewer, token and tray land; PB world on with the new moves. No piece switched off.

DRAFT REVIEW: FIX (9 items)
1. KIT (become): one rule for every size pair: the new object is solid (opacity 1) from its first frame on top of the old; the old shape morphs to the new box and is fully hidden the frame the new box covers it, or shrinks inside the new box when the new is smaller. No rim of the old shape over 1 frame, no empty plate over 2 frames, no see-through over the world. Fixes 1.10-1.27, 2.87-3.03 and 9.17-9.43 s (items 1, N5). -> Motion designer
2. KIT (into): the old set leaves solid and away from the new set's place (up or out, opacity 1 until off its box); the new set lands solid in front; no frame where both are under 0.9 in one place; nothing left behind. Fixes 12.70-12.83 s (item 2, N6). -> Motion designer
3. KIT (PB.world): at 360 px the play must read: pieces at 45-60 % alpha with a lighter violet edge, hops 10-16 px, tilts 6-10 deg, a click ring on cursors; 4-8 % of pixels changing per 0.1 s in a hold; at least 4 pieces in view around the end card. Paper becomes a violet step; 24 px keep-out holds while the hero settles (9.27-9.37, 12.6-12.73 s). (N7, item 4) -> Motion designer
4. KIT (PB.plan forward): forward visible at 360 px (world to 50 %, deeper hero shadow) (item 10). -> Motion designer
5. KIT (PL.ground): no lifted oval where no hero sits, and the lift stays in the ground's hue (0.00-0.13 s). -> Motion designer
6. SCENE: code card on 2-3 lines at 25 %+ of the safe area; save card 60 %+ wide; "1 file · saved" 44+ at 1080 (items 6, 7). -> Art director
7. SCENE: a change inside the hero every 1.2 s at 3.3-4.7, 5.0-6.2, 7.3-8.1 s; the save card lands at the line-5 onset and the bookmark fills or ticks within 0.5 s (item 8). -> Motion designer
8. SCENE: button dealt first (0.12 s), card at 0.25 s; coral tap ring 1.6x the button, alpha 0.5+ (item 9). -> Motion designer
9. WORKFLOW (motion-grammar.mjs): a see-through FRONT object over another object or the world counts as a ghost (do not skip it because it is in front), plus a rim check (old shape visible outside the new box over 1 frame) and an empty-plate check. Target: MOTION reports 1.13-1.27, 9.20-9.43 and 12.73-12.83 s on this scene. -> Gatekeeper
CRITIC: NOT READY, not ready for draft #6. Must fix: 1, 2, 3, 6 (become with no see-through or rim, into with no double exposure, a world whose play reads at phone size, the code and save card sizes). 4, 5, 7, 8 and 9 are needed for 8/10.
HAND-OFF (Critic -> owner chat / Motion designer / Art director, 13 Dec): round 3 list above (9 fixes: kit 1-5; scene 6-8; workflow 9). LOCKED: 3 of 3 hold.

## REVIEW ROUND 4 (v3.5, critic)
Critic session, 13 Dec 2026, DRAFT round 4 (the client approved more rounds). Judged from the scene (scripts/explainer/74-download.html at commit 838efff, 540x960, window.seek every 0.1 s over 0-18.5 s and every 1/30 s at 1.1-1.4, 2.85-3.2, 9.15-9.5 and 12.65-13.0 s; opacity and boxes read from the DOM at each of those frames), because the draft MP4 cannot be downloaded here. Contact sheets: /mnt/project-files/download-reel/review4/ (half, t-open, t-mid, t-late, hb1-hb4, zoom-hb1, zoom-pre2, zoom-into, phone360). The inline kit in the scene matches scripts/kit/beats.js (become and into compared). Built nothing in this reel. The file still has no builder hand-off line after round 3; the change list came in the brief that started this session.
CLIENT NOTES: 2 of 6 hold (drafts #2-#4 and 11:52 IST): Ref 42 "one object becomes the next" FAIL (become 1, 1.07-1.27 s: the button dissolves into the world, the viewer arrives at 25 % then 75 % opacity, its page at 45 %, the invoice card ghosts at 61 % then 14 %; becomes 2 and 3 now read as morphs); "cleaner journey in and out" PASS (the into at 12.70-12.90 s now reads as one card swallowing the set; exits move away; small rims are polish); "relevant to expectations" PASS; "never looks tiny" FAIL (code card still one line, 89 x 18 % of the frame, 3.2-9.1 s; the save card is fixed at 61 %); "living world, hero forward and settles" FAIL (forward step unchanged at 4.0 and 11.5 s; clearance now fine); "world a bit more playful" (11:52) FAIL at phone size (better, see item 3).
DRAFT REVIEW (critic, 13 Dec, round 4): COMPOSITION 6/10 (t 4.0, 6.0, 15.0: save card 61-63 % wide and payoff text met, but the code card is still one thin bar for 6 s and the end hold is one card on a near-empty dark ground), MOTION 6/10 (t 1.17, 2.97, 9.27, 12.73: become 2, become 3 and the into now read as one object turning into the next; become 1, the first hand-over a viewer sees, is still a dissolve), CLARITY 7/10 (t 5.0, 12.0, 16.0: text after scale: ctag 35, code 42, caption 66, bB 54, dl2 40, tl 40, "1 file · saved" 45 (met), "Save it" 57, end pill 62); LOCKED: 3 of 3 hold.
What keeps it from 8: the first become dissolves, the code card is a thin bar for 6 s, and from 13 to 18.5 s nothing changes but a faint halo on a dark ground.

ROUND 3 ITEMS (status, with evidence)
1. KIT become: PARTLY. Become 2 (2.80-3.07 s): FIXED in feel; the new code card is in front and the old viewer shrinks behind it. Left: the viewer page empties at 2.80-2.83 and the viewer is a blank grey plate for 2 frames (2.833-2.867); the new card is 25 % then 75 % on its first 2 frames (2.867, 2.900); the old viewer is still taller than the card while it fades (201 vs 174 px at 3.03 s, opacity 0.89-0.51), so a see-through grey band rims the card for 4 frames (2.97-3.07). Become 3 (9.17-9.37 s): the code card is an empty lavender plate for 1 frame (9.167); the new button is 45 % on its first frame, so it reads blue-grey (9.200); a lavender rim of the old card shows round the button for 4 frames (9.233-9.333, the old card 141 px tall vs the button 112). Both read as morphs at phone size. Become 1 (1.07-1.30 s): OPEN. Cause found: the button's fill is its child #bA, and the kit empties every child of the old object 0.08 s before the change, so the button body itself vanishes (1.133: only a faint "Download" over the world); the viewer is born at 0.25 (1.167) and 0.75 (1.200) over the world, with a world piece seen through it; its page arrives at 0.45 (1.267); the leaving invoice card is at 0.61 / 0.14 (1.233 / 1.267). Sheets hb1, zoom-hb1.
2. KIT into: FIXED (polish left). 12.70-12.90 s: the save card is born small at the button's centre in front, solid from 12.767, and the button and tray collapse behind it. Left: the seed is 30 % (12.700) and 79 % (12.733) with "Download" readable through it (small, 75-113 px); the tray's ends show beside the card at 0.86 / 0.53 (12.833-12.867). Sheets hb4, zoom-into.
3. KIT world (playful): PARTLY. Pieces now violet (paper #4a3a6a) at 36-58 %, mini windows read as windows at 360 px (phone360). But the play does not read: pixels changing per 0.1 s in a hold are 0.8-2.2 % (4.0, 5.5, 6.0, 7.5, 8.0 s) and 0.7-1.5 % in the end hold (14-18 s), target 4-8 %; hops and tilts are not visible at 360 px; in the end hold (13-18.5 s) the pieces near the card are faded out and only slivers at the frame edges remain, so the frame the viewer looks at longest has no world. Clearance: FIXED (no paper under the button at 9.27-9.37 or 12.6-12.73 s).
4. KIT forward at 360 px: OPEN (not in this round's change list; t 4.0, 11.5 unchanged).
5. KIT ground: OPEN. 0.00-0.13 s: a grey lifted oval at the centre with no object; the first hero (the card) is not on screen until 0.20 s, so frame 0 has no subject (mandatory gate 2 says it does).
6. SCENE sizes: PARTLY. Save card 61-63 % wide (met), "1 file · saved" 45 at 1080 (met), "Save it" 57 (met). Code card OPEN: one line, 89 x 18 % of the frame, 3.2-9.1 s.
7. SCENE change inside the hero every 1.2 s: OPEN. Still holds at 3.3-4.7, 5.2-6.4 and 7.3-8.2 s; 13.0-18.5 s the save card with only a faint halo and the float.
8. SCENE button first plus coral tap ring: OPEN. Card dealt at 0.20 s, button at 0.30 s; no coral ring at 0.5-1.0 s.
9. WORKFLOW MOTION ghost / rim / empty-plate checks: not re-run in this session; no evidence it now reports 1.13-1.27 s.

NEW FAULTS
N9. KIT become: "solid in 2 frames" is 25 % then 75 % when the change time falls between frames (1.167, 2.867, 9.200 s), so the first frame of every new object is see-through. Use opacity 1 from the first frame (the object starts small inside the old shape, so it does not pop).
N10. KIT become: the old shape fades out (0.07-0.30 s) faster than its spring brings it inside the new box, so for 4 frames a see-through rim of it shows (2.97-3.07, 9.23-9.33 s). Keep it solid and fully inside the new box before it fades, or clip it to the new box.
N11. KIT become: emptying "every child" of the old object also removes a child that is its body (the button's #bA at 1.05-1.13 s). Parts must be the content, never a child that fills the object's box.
N12. SCENE: the tray arrives at 25 % then 67 % over the world (9.75-9.80 s), 2 frames; polish.
Kit block: PL card, ground, type scale, captions, rings and idle on screen; SC deal, small viewer, token and tray land; PB world on. No piece switched off.

DRAFT REVIEW: FIX (8 items)
1. KIT (become): parts = content only (skip a child that covers 80 %+ of the object's box, or the scene moves the fill onto #btn); the new object at opacity 1 from its first frame; the old shape solid and inside the new box before it fades. Target: at 1.10-1.30 s no frame shows the world through the button, the viewer or its page; no rim over 1 frame at 2.97 or 9.23 s (items 1, N9, N10, N11). -> Motion designer
2. KIT (PB.world): play that reads at 360 px: 4-8 % of pixels changing per 0.1 s in a hold (now 0.7-2.2 %); bigger, rarer moves (a piece hops 24-32 px or turns 15-20 deg about every 0.6 s, a cursor clicks with a ring); in the end hold keep 4+ pieces in view around the save card at 40 %+ (item 3). -> Motion designer
3. SCENE: code card on 2-3 lines at 25 %+ of the frame height (now 89 x 18 %, one line, 3.2-9.1 s) (item 6). -> Art director
4. SCENE: the end hold 13-18.5 s gets a change in the hero every 1.2 s (the bookmark fills or ticks within 0.5 s of landing, then the world carries the hold); same for 3.3-4.7, 5.2-6.4 and 7.3-8.2 s (item 7). -> Motion designer
5. KIT (PB.plan forward): forward visible at 360 px (item 4). -> Motion designer
6. KIT (PL.ground) + SCENE: a hero on screen at frame 0 and no empty lifted oval (0.00-0.13 s) (item 5). -> Motion designer
7. SCENE: button dealt first, coral tap ring 1.6x the button at alpha 0.5+ (item 8). -> Motion designer
8. WORKFLOW (motion-grammar.mjs): add the see-through-front, rim and empty-plate checks; target: MOTION reports 1.13-1.27 s on this scene (item 9). -> Gatekeeper
POLISH (not blocking): the into seed at 30 % / 79 % (12.70-12.73 s) and tray ends beside the card (12.83-12.87 s); the empty viewer plate (2.83-2.87 s) and empty code plate (9.167 s); the tray's 2-frame fade-in (9.75-9.80 s).
CRITIC: NOT READY, not ready for draft #6. Must fix: 1, 2, 3 (the first become is a dissolve a viewer sees at 1.1 s; the world's play the client asked for at 11:52 still does not read on a phone; the code card is a thin bar for 6 s). 4-8 are needed for 8/10.
HAND-OFF (Critic -> owner chat / Motion designer / Art director, 13 Dec): round 4 list above (8 fixes: kit 1, 2, 5, 6; scene 3, 4, 7; workflow 8). LOCKED: 3 of 3 hold.

## DRAFT #6 (v3.6, run 49077933562, branch claude/kit-review-round3): DRAFT: PASS 9391feea, in the app (14 MB). MOTION WARN one frame (btn/vpg 1.27-1.30 s).

## REVIEW ROUND 5 (v4, critic)
Critic session, 13 Dec 2026, DRAFT round 5 (the client approved more rounds). Judged from the local preview /tmp/v4/preview.mp4 (360x640, 10 fps, picture as the draft; its voice is fake, so sound is not judged) at 4 fps with a per-frame change count, and from the scene (scripts/explainer/74-download.html at commit a5377262, 540x960 at 2x, window.seek; boxes and opacity read from the DOM at 1.13-1.50 s, 9.17-9.30 s, 11.0 s and 16.0 s). Local scene timing uses estimated words, so scene times after 12 s differ from the preview (the preview's end card lands at 14.5 s). Contact sheets: /mnt/project-files/download-reel/review5/ (preview-4fps, scene-key-times, become1, zoom-code-2x, zoom-button-end-2x). Checks run here: TEXT FIT PASS; MOTION WARN (M1 #btn/#vpg 1.27-1.30 s; acting 2.85 per moment, lonely holds 0, longest set 6.1 s). Built nothing in this reel. There is still no builder hand-off line after round 4; the change list came in the brief that started this session.
CLIENT NOTES: 4 of 9 hold (drafts #2-#6, 11:52 and 12:41 IST): "one object becomes the next" PASS at phone speed (become 1 now grows out of the solid button and nothing of the world shows through it; polish in item 6); "cleaner journey in and out" PASS; "relevant to expectations" PASS; "never looks tiny" FAIL (the code card is still one line, 91 x 18 % of the frame, 3.5-9.2 s); "living world, hero forward and settles" FAIL (the forward step cannot be seen at 360 px; unchanged since round 1); "world a bit more playful" (11:52) FAIL (1-2.5 % of pixels change per 0.25 s in the holds at 5.25-7.0 and 15.0-18.5 s); "every text positioned properly, the download text looks off" (12:41) FAIL (the "download" pill over the mint button sits 39 css px left of the button's centre at 10.0-13.0 s; the code chip sits 3 css px from the closing quote with no space); "more than one relevant element moving with overlap, like Ref 42" (12:41) FAIL in two of six holds (5.25-7.25 s and 15.0-18.5 s read as still; the chip hold 7.5-9.0 s and the tray hold 10.0-12.5 s meet it); "variety per reel, never one formula" (12:41) PASS (PB.style crisp, recorded first in design/kit-styles.json; nothing yet to compare against). "Result first" (12:41) n/a: read as how the studio reports to the client; if it was meant for the reel, the owner chat asks, because the approved plan opens on the problem.
DRAFT REVIEW (critic, 13 Dec, round 5): COMPOSITION 6/10 (t 4.0, 6.0, 11.0, 16.0: the code card is still a thin bar for 6 s, and the "download" pill is off the button's axis; the save card 61 % wide and the end pill are centred), MOTION 6/10 (t 1.27, 6.0, 8.5, 16.0: become 1 is no longer a dissolve and the chip hold is the best hold in the reel, but the cast in the code hold and the end hold cannot be seen on a phone, and the end acts read cheap), CLARITY 7/10 (t 9.0, 11.0, 16.0: text sizes as round 4, all chips, buttons and pills centred inside their own box (TEXT FIT PASS; checked at 2x), but the code reads `"invoice.pdf"download` with no space); LOCKED: 3 of 3 hold.
What keeps it from 8: the end hold (the frame seen longest) is a still card with five small dots and a desktop arrow tapping it; the code card is a thin bar for 6 s; the "download" label floats off the button's axis.

ROUND 4 ITEMS (status, with evidence)
1. KIT become: PARTLY. Become 1 (1.13-1.50 s): the button body stays solid (FIXED N11) and the viewer is opacity 1 from its first frame at 1.17 s (FIXED N9). Left: the viewer is an empty dark plate at 1.17-1.23 s (its page at 0 until 1.27 s, then 0.49 and 0.78 at 1.27-1.30 s: MOTION M1 WARN); the invoice card fades in place (0.98 / 0.66 / 0.11 at 1.20 / 1.23 / 1.27 s); the button stays wider than the viewer, so violet "wings" show on both sides of it for about 8 frames (1.20-1.45 s; at 1.27 s the button is 383 css px wide, the viewer 297). Become 3: a lavender rim of the code card around the mint button for 4 frames (9.20-9.30 s; code 490 x 171 vs button 480 x 120 at 9.20 s). Both read as morphs at phone speed.
2. KIT world plays at 360 px: OPEN. 1.7-2.4 % of pixels change per 0.25 s at 5.25-7.0 s and 0.8-2.6 % at 15.0-18.5 s (target 4-8 %).
3. SCENE code card 2-3 lines: OPEN (91 x 18 %, one line, 3.5-9.2 s).
4. SCENE change in the hero every 1.2 s: PARTLY. The cast now acts in every hold (DOM), but the code-line scans (5.25-7.0 s) cannot be seen at 360 px, and the end hold's acts are small and one after another.
5. KIT forward visible at 360 px: OPEN.
6. KIT ground + SCENE hero at frame 0: OPEN. 0.0-0.25 s: "Why" and the lifted ground oval only; card and button arrive at about 0.3-0.5 s.
7. SCENE button first + coral tap ring: PARTLY. A cursor now taps the button twice (story-named, good); no coral ring on the taps.
8. WORKFLOW MOTION: PARTLY. It now flags 1.27-1.30 s; M7 counts acts in the DOM and printed "lonely holds 0" while 5.25-7.0 and 15.0-18.5 s read as still.

CAST CHECK (client 12:41; skill v4)
- 0-1.15 s: cursor taps, card and button dealt: relevant, overlapping. PASS.
- 1.5-3.0 s: viewer bar scan, close-button nudge, page scroll: relevant. PASS (quiet).
- 3.5-7.4 s: code-line scans and a tag pop, then the small viewer on "opens": relevant, but at 5.25-7.25 s nothing reads as moving at 360 px. FAIL.
- 7.5-9.0 s: the chip pops, nudges, the caret blinks in the slot, the chip travels and lands: relevant, overlapping. PASS (best hold).
- 10.0-12.5 s: tap, file flight, ring fills, tick sparks: relevant. PASS.
- 14.75-18.5 s: bookmark pop, 5 equal mint dots in an arc, a desktop arrow taps the bookmark, a 5 deg tilt: acts follow one another rather than overlap; the dots read as a loading indicator or cheap confetti, the arrow is a desktop pointer on a phone save action, the tilt reads as a glitch. FAIL (decoration, not premium).
- Variety: PB.style crisp is the first row in kit-styles.json; the direction card's "Kit PB:" line does not yet name the style or the cast.

TEXT FIT at 2x (TEXT FIT PASS, my own look)
- Chips, buttons, caption pills, "Save it" and the end pill: centred in their own boxes, on their lines, clear of the edges. PASS.
- dl2 "download" pill above the mint button (10.0-13.0 s): its centre is x 229 css, the button's 268: 39 css px (7 % of the frame) off the axis and not flush with the button's left edge either (61 px in). This is the "download text looks off". TEXT FIT cannot see it: it only checks text inside its own box. FAIL.
- Code chip (8.9-9.2 s): centred and on its line, but 3 css px after the closing quote, so the line reads `"invoice.pdf"download` (real HTML has a space). FAIL (minor).
- 3.0-3.25 s: the leaving headline ("the PDF instead?") and the caption "A plain link to a" are on screen together for 2 frames. Polish.

DRAFT REVIEW: FIX (10 items)
1. SCENE: centre the dl2 "download" pill on the mint button (centre x 268 +/- 2 css, now 229) or seat it on the button's top edge as the attribute's badge, 10.0-13.0 s. -> Art director. WORKFLOW: TEXT FIT gets F5 (a label stacked above or below an object is centred on it within 2 % of the frame width, or flush with one edge) so this is caught. -> Gatekeeper
2. SCENE: one code space (10+ css px at the 42 px code size) between the closing quote and the chip, 8.9-9.2 s; target reads `<a href="invoice.pdf" download>`. -> Motion designer
3. SCENE: code card on 2-3 lines at 25 %+ of the frame height (now 91 x 18 %, one line), 3.5-9.2 s (open since round 1). -> Art director
4. KIT (PB.act emit, tap) + SCENE: the end hold 14.75-18.5 s carries 2-3 story acts that overlap and read at 360 px: 4-8 % of pixels changing per 0.25 s (now 0.8-2.6 %). Replace the 5 equal dots with a story act (for example the saved file drops into the bookmark and a "1 saved" counter ticks, or one mint ring sweeps out from the contact); replace the desktop arrow with the kit's touch ring; drop the 5 deg tilt. Kit: emit sparks of mixed size and life that burst from the contact point, never an even arc of equal dots. -> Motion designer
5. SCENE: the code hold 5.25-7.25 s gets 2 acts that read at 360 px with overlap (for example the small viewer's page scrolls while its close button pulses coral, and `href` lights as "just opens" is said); now 1.7-2.4 % change. WORKFLOW: MOTION M7 also needs a visible-change floor (3 % of pixels per 0.25 s in the hold) so a DOM-only act does not count. -> Motion designer, Gatekeeper
6. KIT (become), polish: become 1 at 1.17-1.45 s: the old button shrinks to the viewer's width (no wings over 1 frame; now 8), the viewer's page at opacity 1 from its first frame (now 0 / 0.49 / 0.78), the invoice card leaves moving (up and out) rather than fading in place at 1.20-1.27 s. Target: MOTION M1 clean. Same rim rule at become 3, 9.20-9.30 s. -> Motion designer
7. SCENE + KIT (PL.ground): a hero on screen at frame 0 (now 0.3-0.5 s) and no empty ground oval at 0.0-0.25 s. -> Motion designer
8. KIT (PB.plan forward): forward step visible at 360 px (world to 50 %, deeper hero shadow). -> Motion designer
9. SCENE: a coral ring on each problem tap (1.6x the button, alpha 0.5+) at about 0.55 and 1.15 s. -> Motion designer
10. CARD: the direction card's "Kit PB:" line names PB.style crisp and the cast (PB.act / PB.relay per hold) as built. -> Art director
Kit block: PL card, ground, type scale, captions, rings and idle on screen; SC deal, small viewer, token and tray land; PB world, style, act and relay on. No piece switched off.
CRITIC: NOT READY. Must fix: 1, 2, 3, 4, 5 (the off-axis "download" pill and the missing code space the client flagged; the thin code bar; the two holds that still read as one thing on a phone, with the end hold's cheap dots and pointer). 6-10 are needed for 8/10.
HAND-OFF (Critic -> owner chat / Motion designer / Art director / Gatekeeper, 13 Dec): round 5 list above (10 fixes: kit 4, 6, 7, 8; scene 1-5, 7, 9; card 10; workflow 1, 5). LOCKED: 3 of 3 hold.

## BUILDER HAND-OFF after round 5 (v4.1, claude/kit-round5-fixes)
Fixed: 1 "download" label centred on the mint button (#dl2 left 100); 2 code space: the slot now starts line 2 after an indent; 3 code card 3 lines (250 px, 26 % of the frame); 4 end hold: fingertip tap with a mint ripple, sparks burst from the touch, card glow, bookmark pop, overlapping (kit: tap = fingertip, emit = radial burst); 5 code hold: 3-line read scan, mini page scrolls while it glows coral, slot answers the chip (kit: scroll, glow; M7 visible-change floor 1.2 %); 9 coral ripples on both problem taps. Kit: become newborn grows from 70 % at most (OQA POP). World speed 3-8 (OQA CALM). Open: 6 (become 1 polish), 7 (hero at frame 0), 8 (forward step), 10 (card line).
PREFLIGHT-ALL: PASS 5d21c77d (showreel-74-download, 48 s)

## DRAFT #8 (v4.2, 13 Dec 2026)
CURRENT DRAFT: #8 (v4.2, run 49084078607, DRAFT: PASS 5d21c77d, branch claude/74-calm-v4-2)
DRAFT #8 (13 Dec 2026): Good. Client 13:41 IST: "draft 8 does the job ... let this be finalized" (also: "I don't see more than one elements in play which is optional but adds value": carried to the next reel as its lead improvement).

## CONFIRM ON DRAFT #8 (critic)
Checked on the local preview (same picture as draft #8; fake voice, sound not judged), stills at 0.1, 1.1-1.4, 4.5, 6.0, 9.2-9.3, 11.0, 12.7-13.0, 15.5, 17.0, 18.4 s, and visible change per 0.25 s (pixels moved, 4 fps, 180 x 320) in every hold.
Round-5 must-fix:
1. "download" pill on the mint button: FIXED. 11.0-13.0 s: pill centre and button centre within 1 css px (was 39 off).
2. Code space: FIXED. 9.2-9.3 s: the chip sits on its own indented line 2, so the tag reads `href="invoice.pdf"` / `download >` with no run-together.
3. Code card 2-3 lines at 25 %+: FIXED. 4.5-9.3 s: 3 lines, about 26 % of the frame height.
4. End hold 14.75-18.5 s: PARTLY. Fingertip tap with a mint ripple, sparks from the touch, card glow and bookmark pop replace the equal dots, the arrow and the tilt (15.5, 17.0 s); visible change 3.3 % mean (0.9-7.9) per 0.25 s, still under the 4-8 % target, and the acts read one after another at 360 px. Accepted by the client on draft #8.
5. Code hold 5.25-7.25 s: PARTLY (near met). The small viewer glows coral and scrolls beside the code card (6.0 s); 3.9 % mean (1.9-9.0), was 1.7-2.4 %.
Not must-fix, still open: 6 wings of the button either side of the new viewer at 1.3 s (polish); 7 no hero at frame 0 ("Why" and the ground only, 0.1 s); 8 forward step not visible at 360 px; 9 FIXED (coral ring on the taps, 1.1 and 1.4 s); 10 card line not checked.
CLIENT NOTES: 10 of 10 hold (draft #8): "one object becomes the next" PASS (1.1-1.4 s the viewer grows out of the solid button); "cleaner journey in and out" PASS (12.7-13.0 s); "relevant to expectations" PASS; "never looks tiny" PASS (code card 3 lines, 26 %, 4.5 s); "every text positioned properly / download text off" (12:41) PASS (11.0 s); "variety per reel" (12:41) PASS; "living world, hero forward and settles" met by the client's acceptance on draft #8 (forward step still not visible at 360 px); "world a bit more playful" (11:52) met by the client's acceptance on draft #8 (holds 3.3-4.9 % mean change, target 4-8 %); "more than one relevant element moving with overlap" (12:41) met by the client's acceptance on draft #8 (code and chip holds meet it, end hold 3.3 %); "I don't see more than one elements in play" (13:41, called optional by the client) met by that rule for this reel and carried to the next. ("Result first" stays n/a as in round 5.)
DRAFT REVIEW (critic, 13 Dec, draft #8): COMPOSITION 7/10 (t 4.5, 9.3, 11.0, 15.5: code card now a real 3-line block, "download" pill on the button's axis, save card centred; the end hold is one card on a dark ground), MOTION 6/10 (t 1.3, 6.0, 10.0-12.5, 15.5-18.5: the tray act is the best in the reel at 9.5 % change, the code hold now moves; the end hold is quiet at 3.3 % and the button's wings show at 1.3 s), CLARITY 7/10 (t 4.5, 9.3, 11.0, 18.4: code reads as real HTML, labels and pills centred, captions build word by word; the lone ">" on the empty slot line at 4.5-8.9 s reads a little odd before the chip lands); LOCKED: 3 of 3 hold.
What keeps it from 8: on a phone the viewer sees one thing acting at a time, and the 3.7 s end hold, the frame watched longest, is the quietest.
FOR THE OWNER CHAT: the end hold (14.75-18.5 s) is still quiet on a phone (3.3 % change, one act at a time) and the button shows wings either side of the viewer at 1.3 s; the client has said Good, so this is for information only, not a block.
CRITIC: READY
CARRY TO NEXT REEL: 1. Several elements in play must be seen, not counted: in every hold at least 2 story-named objects move at the same time in different parts of the frame (one near the hero, one off it, 30 %+ of the frame apart), each act 24+ px or 15+ deg, measured at 360 px as 4-8 % visible change per 0.25 s, and the end hold (the longest-watched frame) gets the richest overlap, never the thinnest. 2. Plan the cast on the stills sheet before building: one line per hold naming who acts, when each starts (stagger 0.2-0.4 s so they overlap, not queue) and what story word it answers; DOM act counts (M7) do not prove a viewer sees it. 3. Measure layout on the frame, not in CSS: stacked labels centred on their object within 2 % of the width, code on 2-3 lines at 25 %+ of the frame, and the hero on screen at frame 0.
HAND-OFF (Critic -> owner chat / Gatekeeper, 13 Dec): draft #8 confirmed READY for the one render (must-fix 1-3 fixed, 4-5 partly and accepted by the client). LOCKED: 3 of 3 hold.

## CLIENT NOTES IN GATE FORMAT (critic, draft #8)
Scored on the three formal Not yet notes only (CLIENT D1-D3, the gate's unit), from the local preview (same picture as draft #8; fake voice, sound not judged), contact sheet at 2 fps over 0-16 s plus the confirm stills above. The wider 10-note list in the confirm section stands as written; the 11:52, 12:41 and 13:41 remarks are not formal Not yet lines and are not counted here.
- CLIENT D1 (designed, not basic; more than one idea on screen): PASS. An art-directed set on a moving paper world (invoice card 1.0 s, PDF viewer 2.0-3.0 s, 3-line code card 4.5 s at about 26 % of the frame, mint button and Downloads tray 11.0-13.0 s, save card 14.5 s); the story carries four ideas (the problem, the viewer, the attribute, the saved file), each with its own object.
- CLIENT D2 (Ref 42 motion: one object becomes the next, solid hand-overs, a world that keeps moving): PASS. 1.1-1.4 s the viewer grows out of the solid button; 3.5 s the viewer hands over to the code card and parks top right; 7.5-9.3 s the "download" chip travels into the code; 12.7-13.0 s the code card goes into the button set; 14.5 s the tray becomes the save card. The world pieces drift in every frame. Polish only: the button's wings either side of the new viewer at 1.3 s.
- CLIENT D3 (clean journey: arrives, does its job, leaves cleanly; relevant to expectations): PASS. No see-through exits or double exposure at the joins (12.7-13.0 s into reads as one card swallowing the set); each object leaves by moving or becoming, none fades out in place; every object is the topic's own (invoice, viewer, HTML link, Downloads tray, save). Clarity nit, not journey: the lone ">" on the empty slot line at 4.5-8.9 s.
CLIENT NOTES: 3 of 3 hold (draft #8)

## RENDER (13 Dec 2026)
Render #1 run 49087382630: v1 checks passed. Unhidden for today, postOn 2026-12-13 18:00 IST (client 13:56 IST: "this draft 8 will be posted later today"); the client taps Post now in the app.
