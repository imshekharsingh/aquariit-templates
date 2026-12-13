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
SCRIPT: TIMED 13 Dec 39 words, plan 19.3 s, 2.0 w/s; every word heard as written ("Reduce" heard as "reduced" at 0.5, the caption shows the setting's name); protected: swinging, prefers, gently
voice.at 0.2 / 3.1 / 7.6 / 11.6 / 15.0 (pauses about 0.8-1.0 s), dur 19.3 s (client 12:41: full 20 s allowed when it helps)

## CLIENT
CURRENT DRAFT: none yet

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
13. After the render: n/a: no render yet
14. Cuts: PASS: AUTO FLOW: cuts 0; no cuts; every change is a become, travel or into
15. Dead runs: PASS: AUTO FLOW: dead runs none; window.HOLDS = the end card only
16. Continuity: PASS: AUTO FLOW: continuity 88% (median step 1.4, 5 declared transitions); one world, one camera, sets turn into each other
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes; glows rise and fall over 0.8-0.9 s
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 181 of 183 animated elements have a cue (99%): ok; every planner cue has a sound (PB.cues -> KM.cue)
PREFLIGHT-ALL: PASS 571433fc (showreel-75-reducemotion, 45 s)
