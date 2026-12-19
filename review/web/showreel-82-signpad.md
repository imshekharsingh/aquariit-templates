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
2. Frame 0: PASS: AUTO SUBJECT FILL: 50% at frame 0; the parcel page already slid up, one tiny vermilion tick on the pad, the finger dot on the glass; hook on from 0.0 s, voice at 0.3 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; hook at top 129 css, captions at y 79.5 %, the scroll chip kept clear of the right-side buttons
4. No overlap: PASS: AUTO OVERLAP: none (stills run 19 Dec); TEXT CLEAR after the hook pill became coloured text; RENDER-SIZE CARDS PASS
5. Motion: PASS: POP, CALM, DEAD, VARIETY, MUTE pass on the local draft; one camera journey (push into the pad, pull back to the card, code drops in from the top)
6. Subtitles: PASS: live captions word by word, TEXT SIZE PASS (36 px+ as drawn)
7. Voice: PASS: AUTO voice fits on the real voice (pack a768795b8962): lines 3.28-4.25 w/s, overall 2.67 w/s, pauses 0.86-1.02 s; ENDING last word 19.1 s of 21.3 s
8. Sound: PASS: LOUD -14.0 LUFS / -2.9 dBTP, SOUND PASS (8 element sounds), N14 PASS; N5 and BED LEVEL warnings only
9. Payoff: PASS: the mint seal draws round the pad (PV draw), the finger writes the full name, the page stays put and Confirm turns to Signed with a mint tick
10. Facts: PASS: MDN touch-action + pointercancel (read 19 Dec 2026)
11. Post data: PASS: captions.json showreel-82-signpad, channel web, postOn 2026-12-20 14:00, hidden true until the client's Good
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING
14. Cuts: PASS: AUTO FLOW: cuts 0; every section change is a camera move or a drop-in
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 58% (median step 0.5, 2 declared transitions); one card, one pad, one camera from 0 to 21.3 s
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 88 of 90 animated elements have a cue (98%): ok; SOUND DETAIL 8 element sounds, N14 offset -15 ms

## SCRIPT
SCRIPT: TIMED 19 Dec 51 words, 19.1 s, 2.67 w/s (voice pack a768795b8962, voice-only run 50457511960, af_heart speed .88 (.85 on lines 2 and 4): voice.at 0.3 / 4.05 / 7.05 / 9.15 / 12.6 / 16.7; heard 0.0-19.08 s; lines 3.28-4.25 w/s; pauses 0.86-1.02 s; DUR 21.3; cloud draft 50455957242 read line 2 at 4.65 w/s, so line 2 became 9 words with a comma)
SCRIPT: You sign for your parcel, and the page scrolls away. / You get one tiny tick of ink, that's it. Try again, same thing. / Your phone reads that as a scroll, not a pen. / One line on the pad fixes it: touch action, none. / Now your finger draws, the page stays put.

STILLS CHECK: APPROVED (day-ahead web build thread, 19 Dec): stills sheet of the scene on the real voice opened (0-21.2 s): hook clear of the page, the tick readable at the x, chips inside the safe zone, code on one line, delivery strip fills the lower third until the code card takes its place, signature reads "Asha", Signed tick lands; house look web-ink-vermilion
PREMIUM: animation 8/10 (proof critic MOTION 9), cleanliness 7/10 (proof critic LOOK 7), premium 7/10 (build score 44/50; draft critic pending)

## CRITIC (independent sessions)
BOARD + PROOF (19 Dec): board v1 16/20 BUILD; board v2 + motion proof v1 = STORY 9, LOOK 7, MOTION 9, SOUND plan 10, CLARITY 9 = 44/50 BUILD (storyboard file); finish fixes 1-6 applied in the scene.

LOCAL DRAFT: PASS 64bbfc68 voice a768795b8962 (showreel-82-signpad; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-19T07:31Z, 164 s)

## LAB lines (2026-12-19, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 70 px at 1080 wide, 1.5x the median word (46 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.27
- LAB ticks: 0.14 high-band ticks a second against 3.38 picture actions a second; 22 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +2 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +2.8 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -11 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 229 deg, saturation 57 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +2 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.14 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
