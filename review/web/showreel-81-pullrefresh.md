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
CURRENT DRAFT: none yet
CLIENT NOTES: 0 of 0 hold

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
2. Frame 0: PENDING
3. Safe zone: PENDING
4. No overlap: PENDING
5. Motion: PENDING
6. Subtitles: PENDING
7. Voice: PENDING
8. Sound: PENDING
9. Payoff: PENDING
10. Facts: PASS: Chrome for Developers + MDN overscroll-behavior-y (read 18 Dec 2026)
11. Post data: PASS: captions.json showreel-81-pullrefresh, channel web, postOn 2026-12-19 14:00, hidden true until the client's Good
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING
14. Cuts: PENDING
15. Dead runs: PENDING
16. Continuity: PENDING
17. Strobes: PENDING
18. Element sound (web): PENDING

## SCRIPT
SCRIPT: You scroll up too far, and the whole page reloads. / And the message you were halfway through, gone. Now you're retyping every single word, all over again. / That's Chrome's pull to refresh, grabbing your swipe. / One line on the body stops it: overscroll behavior Y, contain. / Now the swipe just stretches, and your message stays put.
SCRIPT: TIMED 18 Dec 56 words, 25.0 s, 2.5 w/s (voice pack 2eb40b4206e1, voice-only run 50347957250, af_heart speed .88: voice.at 0.3 / 4.12 / 7.02 / 10.6 / 14.4 / 19.2; heard 0.0-22.2 s; PACE PASS locally; cloud draft #1 run 50336194450 failed PACE on 2 pauses, re-timed with margin)

## LAB lines (2026-12-18, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 110 px at 1080 wide, 1.9x the median word (58 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.0 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.30
- LAB ticks: 0.00 high-band ticks a second against 3.76 picture actions a second; 19 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +36 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +5.3 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 225 deg, saturation 70 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +36 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 19 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
