# showreel-81-pullrefresh (web, post Sat 19 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: you scroll a web chat up too far, Chrome on Android's pull to refresh reloads the page and your half-typed message is gone;
  body { overscroll-behavior-y: contain; } stops it, so the swipe only stretches and the message is sent.
CLIENT'S WORDS: none yet (nightly build 18 Dec 20:10 IST; Sat 19 Dec web slot was empty).
- New scene from scratch (storyboard-first rule 2): scripts/explainer/81-pullrefresh.html; storyboard v2 (critic board 16/20 STORY + CLARITY, BUILD).
- House look web-night-indigo (design/house-looks.json; core 9: no look-board wait).
TRIED AND REJECTED: hook "You swiped up" (wrong gesture, critic board v1); words flying back into the field after the fix (read as CSS recovering lost text).
STEP: motion proof round 2, then local draft.
NEXT: draft, critic grade, app draft for the client's Good; cap $20.

## CLIENT
CURRENT DRAFT: #2 (draft run 50461878906, 19 Dec, in the app: full vermilion + side cards)
DRAFT #1 (19 Dec): Good (client in the app, 11:44 IST)
CLIENT NOTES: 0 of 0 hold (draft #1)

## SCOUT
SCOUT (18 Dec): topic = Chrome on Android pull to refresh reloads the page mid-task (a fault you did with your own thumb); fix overscroll-behavior-y: contain on body.
FACTS: CONFIRMED Chrome for Developers "Take control of your scroll" (pull-to-refresh is Chrome on Android; one line on html or body; contain disables it, keeps the glow) and MDN overscroll-behavior-y (contain; Chrome on Android refreshes past the top boundary), read 18 Dec 2026. MDN: not Baseline.
DO NOT SAY: that it works in every browser, or that it changes iPhone Safari.
SCOUT: DONE 18 Dec

## LOCKED
- house look web-night-indigo: indigo glass page on a near-black indigo ground, warm light on the ground, coral only on the problem, mint only on the fix.
- the code acts: body traces the page, contain becomes the lip that stops the puck (client 17 Dec).
- text measured as drawn stays 36 px+ at 1080; one outline per card (client 14 Dec).
- still camera, one hero spot; never a slideshow of static cards (client 16 Dec).
- no drawn hands: the thumb is a light dot (client 16 Dec).

## MANDATORY GATE (design/mandatory.md; builder's plan, filled from PREFLIGHT-ALL and the draft)
1. Topic: PASS: fault you did with your own thumb on your own phone; one fix; real CSS (Chrome docs, MDN)
2. Frame 0: PASS: AUTO SUBJECT FILL: 59% at frame 0; the page already reloading at 0.0 s, hook on from 0.0 s, voice at 0.3 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; hook and readout moved to top 126/146 css, pull close-up and code card kept clear of the right-side buttons
4. No overlap: PASS: AUTO OVERLAP: none (stills run 19 Dec, after the readout and lost-words fixes); TEXT CLEAR windows declared in qa.textclear_ok
5. Motion: PASS: POP, CALM, DEAD, VARIETY, MUTE pass on local draft 11; one camera journey (pull close-up, code push, page drop back)
6. Subtitles: PASS: live captions from 2.75 s (the hook line has no caption), chunks <=4 words, TEXT SIZE PASS
7. Voice: PASS: AUTO voice fits on the real voice: draft-local PACE PASS 2.56 w/s, ENDING last word 18.4 s of 20.3 s (voice pack 4c4d26450482); the simulated preflight estimate reads sentence 2 0.0 s past its slot
8. Sound: PASS: LOUD -13.9 LUFS / -2.8 dBTP, SOUND PASS (9 element sounds), N14 PASS; N5 and BED LEVEL are warnings only
9. Payoff: PASS: the swipe only stretches against the mint lip, readout counts 5 words lost -> 0, the message is sent (PV draw)
10. Facts: PASS: Chrome for Developers + MDN overscroll-behavior-y (read 18 Dec 2026)
11. Post data: PASS: captions.json showreel-81-pullrefresh, channel web, postOn 2026-12-19 14:00, hidden true until the client's Good
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: render #1 (run 50454023127, parts 3, 20.3 s, 1080x1920, draft #1 PASS fe09b73d, client Good 19 Dec 11:44 IST): OQA LOUD -13.9 LUFS, true peak -2.9 dBTP; OUTPUT QA: PASS; R2 v/showreel-81-pullrefresh.mp4
14. Cuts: PASS: AUTO FLOW: cuts 0; every change is a camera move (pull close-up, code push-in, page drop back)
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 70% (median step 0.9, 5 declared transitions); one chat page carried through all 20.3 s
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 90 of 94 animated elements have a cue (96%): ok; kit sound on every beat, N14 offset -3 ms

PREMIUM: animation 7/10 (critic d9 MOTION 7), cleanliness 7/10 (critic d9 LOOK 7), premium 7/10 (grade 36/50; client said yes on 19 Dec to send at this grade)
HARMONY NOTE (19 Dec): H4/H6 for the client-picked look web-ink-vermilion are calibrated in harmony.LOOKS on the picked sample B (H4 0.24, H6 0.06), client yes on the 19 Dec card; goes to the Monday audit.

## SCRIPT
SCRIPT: Why did your page just reload? / You scrolled up, and the message you were typing, gone. / That's Chrome on Android, turning your swipe into pull to refresh. / One line on the body stops it: overscroll behavior Y, contain. / Now the swipe just stretches, and your message stays. (19 Dec rewrite on the number-wiggle mould, client: question hook, ~21 s calm voice, lost-words readout 5 -> 0)
SCRIPT: TIMED 19 Dec 47 words, 20.8 s, 2.3 w/s (voice pack 4c4d26450482, voice-only run 50380936176, af_heart speed .88: voice.at 0.3 / 2.75 / 6.42 / 10.8 / 15.7; heard 0.0-18.8 s; PACE PASS locally, pauses kept near 1.0 s on the mix)

## CRITIC (independent sessions)
DRAFT REVIEW (critic d2, 18 Dec, local draft 25.0 s): GRADE: STORY 9, LOOK 6, MOTION 8, SOUND 8, CLARITY 8 = 39/50 (weakest LOOK: no warm light on the ground, hook edge to edge, empty end, frozen retype); CRITIC: NOT READY (LOOK 6; 39/50)
DRAFT REVIEW (critic d3, 18 Dec, local draft 24.4 s): GRADE: STORY 9, LOOK 8, MOTION 9, SOUND 8, CLARITY 9 = 43/50 (sheet 18 Dec; weakest: SOUND/LOOK - bed -9.6 dB under voice, 4 cues in 0.9-1.75 s, pool cool at 0-12 s; end rest 2.2 s after the last word); fixes 1, 2, 4, 5 landed, 3 not landed (still 2.2 s), 6 unchanged; REF PATTERNS: none named; LOCKED: 5 of 5 hold
FIX (4 items, not blocking): 1. end at 23.6-23.7 s (last word +1.4-1.5 s) -> Motion designer; 2. drop tick 1.42 s, pop 11.075 s to <=10.95 s or -4 dB, clear of "pull" -> Sound designer; 3. bed gain .7 -> ~.5 (-3 dB) -> Sound designer; 4. pool warm (coral, R>B by 8-12) at 0-14 s, contact shadow 10-15% darker -> Art director
CRITIC: READY (43/50, every layer 7+; still waiting on the HUE waiver for the house look before the cloud draft)
- Critic round d5 (independent, 19 Dec): 39/50 (S 9 L 7 M 7 So 8 C 8) NOT READY: page shot repeats at 10.5-15.5 s, code shot not a close-up, stretch ~10 % of the card, field close-up holds 6 s, bottom 30 % empty, end fan reads as doubled outlines.
- Critic round d6 (independent, 19 Dec, local draft 6, f7184b6): 38/50 (S 8 L 7 M 7 So 8 C 8) NOT READY: pull-to-refresh close-up, bigger stretch and clean end landed; open: code shot still shares the frame with the dimmed page (55 %), field shot 6 s, end holds 3 s, bottom third dark, code strip under the page ~22 px at 1080 after the lip.
- Critic round d7 (independent, 19 Dec, number-wiggle mould + onyx/amber, local draft 7): 37/50 (S 8 L 7 M 7 So 8 C 7) NOT READY: code beat an empty body { } for 2 s, hook twice (title + caption), mint slab at 16-17 s, page body muddy grey-brown, bottom 18 % empty. Fixed in draft 8: fix line typed at 11.4 s, mint band capped.
- Critic round d8 (independent, 19 Dec, ink + vermilion first pass): 36/50 (S 8 L 6 M 7 So 8 C 7) NOT READY: palette B not faithful (page/field drifted grey), hook twice, readout swaps, loud mint outline, amber dot.
- Critic round d9 (independent, 19 Dec, faithful B): 36/50 (S 8 L 7 M 7 So 7 C 7) NOT READY: ground crushed to black, mint bar loud, code shot dims the page, push-in crops bubbles. Fixed in local draft 11 (ground #10111d, page at 55 % in the code shot, 7 px lip with a small glow, push-in 1.28x).

## LAB lines (2026-12-19, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 120 px at 1080 wide, 2.2x the median word (50 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.19
- LAB ticks: 0.05 high-band ticks a second against 3.30 picture actions a second; 19 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -31 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +3.9 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: +1.1 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 231 deg, saturation 51 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -31 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 19 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS f8c63b88 voice 4c4d26450482 (showreel-81-pullrefresh; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-19T07:42Z, 202 s)
PREFLIGHT-ALL: PASS f8c63b88 (showreel-81-pullrefresh, 86 s)
