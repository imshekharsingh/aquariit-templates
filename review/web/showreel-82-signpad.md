# showreel-82-signpad (web, post Sun 20 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: you sign for a parcel on a phone web page, the browser takes the drag as a scroll, the ink dies as one tiny tick and the page slides away;
  .pad { touch-action: none; } on the pad lets the finger draw: one clean signature, the page stays put.
CLIENT'S WORDS: none yet (day-ahead build 19 Dec 11:00 IST; Sun 20 Dec web slot was empty).
- New scene from scratch (storyboard-first rule 2): scripts/explainer/82-signpad.html; storyboard v2 + motion proof v1 = critic build score 44/50 (BUILD).
- House look web-ink-vermilion (design/house-looks.json; core 9: no look-board wait).
TRIED AND REJECTED: the signature breaking "halfway" (not what the browser does: pointercancel ends the stroke in its first pixels, critic board v1).
STEP: real voice timing, local draft.
NEXT: draft, critic grade, app draft for the client's Good; cap $20.

## CLIENT
CURRENT DRAFT: none yet
CLIENT NOTES: 0 of 0 hold

## SCOUT
SCOUT (19 Dec): topic = a web signature pad on a phone scrolls the page instead of drawing (a fault you did with your own finger); fix touch-action: none on the pad.
FACTS: CONFIRMED MDN touch-action (none disables browser handling of all panning and zooming; pointer-event apps get pointercancel when the browser starts handling a gesture; most common use: an element with its own dragging, like a map or game surface) and MDN pointercancel (fires when the pointer is used to pan, zoom or scroll the viewport), read 19 Dec 2026 from the mdn/content source. Baseline.
DO NOT SAY: that it goes on the whole page (it would block pinch zoom there), or that the signature breaks "halfway".
SCOUT: DONE 19 Dec

## LOCKED
- house look web-ink-vermilion: ink ground, one saturated hue (vermilion) on the ink and Confirm, paper-white pad, mint only for the fix (client pick B, 19 Dec).
- the code acts: none flies to the pad and draws the seal (client 17 Dec).
- text measured as drawn stays 36 px+ at 1080; one outline per card (client 14 Dec).
- still camera, one hero spot; never a slideshow of static cards (client 16 Dec).
- no drawn hands: the finger is a ringed dot (client 16 Dec).

## MANDATORY GATE (design/mandatory.md; builder's plan, filled from PREFLIGHT-ALL and the draft)
1. Topic: PASS: fault you did with your own finger on your own phone; one fix; real CSS (MDN touch-action)
2. Frame 0: PENDING
3. Safe zone: PENDING
4. No overlap: PENDING
5. Motion: PENDING
6. Subtitles: PENDING
7. Voice: PENDING
8. Sound: PENDING
9. Payoff: PENDING
10. Facts: PASS: MDN touch-action + pointercancel (read 19 Dec 2026)
11. Post data: PASS: captions.json showreel-82-signpad, channel web, postOn 2026-12-20 14:00, hidden true until the client's Good
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING
14. Cuts: PENDING
15. Dead runs: PENDING
16. Continuity: PENDING
17. Strobes: PENDING
18. Element sound (web): PENDING

## SCRIPT
SCRIPT: You sign for your parcel, and the page scrolls away. / You get one tiny tick of ink. Try again, same thing. / Your phone reads that as a scroll, not a pen. / One line on the pad fixes it: touch action, none. / Now your finger draws, and the page stays put.

## CRITIC (independent sessions)
BOARD + PROOF (19 Dec): board v1 16/20 BUILD; board v2 + motion proof v1 = STORY 9, LOOK 7, MOTION 9, SOUND plan 10, CLARITY 9 = 44/50 BUILD (storyboard file); finish fixes 1-6 applied in the scene.
