# Review: showreel-tech-watch-unlock (tech, postOn 2026-12-05 postAt 20:30 IST)

Topic: unlock your Mac with your Apple Watch (laptop class, quickmyth length 15-18 s, A1-A8 and L2 "Tech look v2"). One fix: System Settings > Touch ID & Password > Apple Watch, switch on your watch; then lift the lid. Not made before (no Apple Watch unlock or Mac login topic in captions.json or design/topics.md).
Facts (primary source, read 5 Dec 2026): Apple Mac User Guide (macOS 27), "Unlock your Mac and approve requests with Apple Watch": same Apple Account on both; Mac has Wi-Fi, Bluetooth and two-factor authentication on; a passcode on the watch; System Settings > Touch ID & Password > Apple Watch, turn on the option next to the name of your watch; "press any key on the keyboard or lift the lid on a laptop. Your Mac automatically unlocks"; the setting also approves requests. The voice says only these; the caption adds 2FA, the passcode and approvals.

Mandatory Gate items (design/mandatory.md; evidence from the local stills run of 5 Dec, simulated voice):
1. Topic: PASS: anyone with a Mac and a watch types a password many times a day; not made before; rulebook A1 (15.5 s) pass, A2 (the watch and the unlock by 3 s) pass, A3 (one fix) pass, A6 (real product) pass, A7 first second 6 of 7 (problem moving at 0 s: dots and keycaps; readable sound-off; one object and 3 words at 1 s; "Typing" 192 px; first line names the typing; proof by 3 s), L2 T1-T5 pass on the sheet
2. Frame 0: PASS: SUBJECT FILL: 16% at frame 0 (by design: L2 sets one product at 55-60 % of the width in the 45-62 % band, so a fill of 40 % does not apply); HOOK: clear of the subject; frame 0 is the Mac lock screen with a password being typed under a giant "Typing" with its caret
3. Safe zone: PASS: SAFE ZONE: ok (stills run 5 Dec, 32 moments, x 60-960 and y 250-1570 px through the camera's widest)
4. No overlap: PASS: OVERLAP: none; BAND: clear (the caption band y 612-668 css holds only the caption; TEXT CLEAR in PREFLIGHT-ALL)
5. Motion: PASS: STATIC STRETCH: none (least change 0.7 at 14 s, median 2.1)
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line; 32 css = 64 px words, one line of at most 22 characters, top at 64.8 %; TEXT FIT: all text inside its box
7. Voice: PASS: PREFLIGHT voice fits: 36 words, 5 sentences, af_heart 1.0, first sentence placed at 1.3 s (draft 1: placed at 1.0 the last word ended 2.0 s before the end of 15.8 s, so 15.5 s and 1.3 s); "ID" has its own reading in the config's say block (Wi-Fi in scripts/voice/say.json); the draft confirms the real length
8. Sound: PASS: our audio kit unchanged: a tick on every dot, word, click, toggle, chip and icon; hits on the shake, unlock, swaps and lid; two resolve chords on the unlocks; bed .5 ducked 4 dB (as 60-sharp); ELEMENT SOUND 109 of 110 (99 %)
9. Payoff: PASS: "Lift." with the lid lifting and the Mac unlocking by itself, a green tick and an "Unlocked with Apple Watch" note held about 1.2 s, then the loop to frame 0
10. Facts: PASS: Apple Mac User Guide (macOS 27) page read 5 Dec 2026, cited in the config's sources and the caption; npm run check runs before the push
11. Post data: PASS: captions.json entry (tech, postOn 2026-12-05, postAt 20:30, format quickmyth, device laptop, aiLabel false, concept, experiment tech-lab-test, style); 7 keywords, 5 hashtags
12. Review file: PASS: this file, items 1-11 PASS with their evidence from the 5 Dec stills run
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0 (one set; no declared transitions)
15. Dead runs: PASS: FLOW: dead runs none
16. Continuity: PASS: FLOW: continuity 57% (median step 0.6, 0 declared transitions; tech needs 55 %+)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 104 of 104 animated elements have a cue (100%): ok

References used (design/references.md): R-ref 5 Dec 2026, app ref 29 (Tech look v2: graphite set, one lit product, three zones, link arc, drawn settings panel with cursor and toggle, struck hook word). Patterns only: no footage, renders, copy or wallpaper of theirs; the product, panel and copy are ours. Check: a still of ours next to ref 29 would not be taken for theirs (our laptop lock-screen scene, our panel rows, our type).

Safety (design/safety.md): 1 pass (patterns only); 2-4 pass (no politics, no mocking; Apple at its strength); 7 pass (no logo shown, the product drawn generically by us, names as text); 9 pass (maker page); 10-11 pass (no security bypass: the maker's own feature); 15 pass (an honest question, a send to a friend); 17-18 pass (dated, sourced).

STORY GATE: GO: builder, 2026-12-05 in the direction card (client's go for today's tech reel via the owner chat).
Owner bar (design/owner-bar.md): one fix, 15.8 s, real product, the answer by 3 s, the hook word 192 px, every spoken line shown, loops to frame 0; voice and sound timing PENDING (draft).

PREMIUM: animation 7.5/10 (builder: 0-3 s typing, shake, watch, arc and unlock; 4.3-9 s the panel, cursor and toggle; 12.2-14 s the lid), cleanliness 7.5/10, premium 7/10; the outside reviewer scores it next

## Builder, draft 1 (run 47500581150, 5 Dec): DRAFT: FAIL 5bcbfd3d
FLICKER at 4.63, 5.30, 6.27, 9.27 s (+ more): the panel's 520 px slide, the lid's perspective close and settle bounce, the fast keycaps; ENDING tail 2.0 s. Fixed: the panel slides 140 px with a fade (exit 40 px), the lid squashes from the hinge on a sine ease over 0.7 s each way with a short closed hold, keycaps rise 70 px in 0.75 s, the hook swap gap at the loop; voice at 1.3 s, 15.5 s. Local 30 fps A-B-A probe: none. N14 -10 ms, PACE, LOUD -14.0, POP, DEAD, VARIETY passed; WARN N7 0.53 s, N5, N4 67 %.

## Builder, draft 2 (run 47501601462, 5 Dec): DRAFT: FAIL 81358721
ENDING PASS (last word 14.1 s of 15.5 s, tail 1.4 s), N14 -10 ms, LOUD -14.0, PACE, POP, DEAD PASS; FLICKER 5.60 s (the cursor crossing the pane at about 140 px a frame) and 6.57 s (the step title swapped and dimmed in one frame). Fixed: the cursor enters 150 px from the row and travels on a sine ease, no hover highlight, the step title dips and returns around the swap and the disc grows over 0.08 s. Local 30 fps probe: none. WARN N7 0.67 s, N4 33 %, N5 (report).

## Builder, draft 3 (run 47502164200, 5 Dec): DRAFT: FAIL 96f2db3c
Only FLICKER 6.57 s (the first click's ring appeared at 90 % in one frame); ENDING 1.4 s, N14 -5 ms PASS; WARN N7 0.57 s. Fixed: the click rings fade in and out over 0.45 s (peak 55 %), the row selection on an in-out ease.
PREFLIGHT-ALL: PASS be23a40f (showreel-tech-watch-unlock, 15 s)

## Builder, draft 4 (run 47502661344, 5 Dec): DRAFT: FAIL 0e09176b (paused at the cap)
A-B-A flicker: none. Only fail: a one-frame jump at 3.17 s (line 2 "your Mac password?" vanished in one frame at the strike). ENDING 1.4 s, N14 -1 ms PASS; WARN N7 0.67 s, N4 33 %, N5. Fixed on this branch, NOT yet drafted: line 2 and the caret fade out over 0.16 s before the strike; exits on an in-out ease (no hard stop), the strike bar fades in, the toggles blend to green, the arc head and flash ramp. Local 30 fps probe (16x9 tiles, outside the caption band): no A-B-A; one-frame jumps left at 5-13 (6.47 s panel sidebar 13.0, 15.17 s watch exit 10.3, others 5-7), so draft 5 may still list a jump. Paused at the $13 cap by the owner chat: no draft 5, no render.

## Builder, draft 5 (run 47504712114, 5 Dec, on main with the d4 fixes): DRAFT: PASS be23a40f
No flicker, no one-frame jump (16x9 tiles), ENDING 1.4 s, N14 -3 ms, LOUD -14.0, POP, DEAD, VARIETY PASS; WARN N7 0.67 s, N5 0.00, N4 33 % (192 px words at 0, 3, 15 s), LAB still gap 1.6 s (rule 1.5 s, report only). N7 left as is: shorter moves would raise the px a frame (the draft fails fast moves on contrasty UI over about 10 px a frame) and need another draft. Next: ONE Showreel render.

## Builder, render (Showreel run 47505201867 on main 3b95b701, 5 Dec): OUTPUT QA PASS
15.50 s, -13.9 LUFS / -2.8 dBTP, ENDING 1.4 s, FLICKER none at 60 fps, POP, DEAD, VARIETY, SOUND, EDGES, COLOUR PASS; WARN LOOK contrast 0.103 (gold 0.172), LICENCE, N5 0.00. N7 0.53 s (WARN, limit 0.45), N14 -2 ms PASS, LAB still gap 1.1 s PASS, N4 keyword 182 px at 1080 (4.1x) inside the rule. Left: independent reviewer (owner chat starts it).
