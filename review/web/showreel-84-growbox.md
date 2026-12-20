# showreel-84-growbox (web, post Mon 21 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: you type a long review on your phone and the box stays two lines tall, so every new line pushes the one before out of sight;
  textarea { field-sizing: content; } lets the box grow with your words and the lost lines drop back in.
CLIENT'S WORDS: none yet (day-ahead build 20 Dec 11:00 IST).
- New scene from scratch (storyboard-first rule 2): scripts/explainer/84-growbox.html; storyboard v1 critic board 25/30 BUILD; motion proof v1 39/50 REPROOF, fixes 1-8 applied for proof v2.
- House look web-ink-vermilion (design/house-looks.json; core 9: no look-board wait).
TRIED AND REJECTED: 5 ghost lines (2 would stay hidden after the grow; critic board v1 fix 3); headline "Now the box grows" over the caption (said twice, proof v1 fix 5); paper-white box (BULK gate; warm paper like 82).
STEP: proof v2, local draft, cloud draft #1 to the app by ~19:00 IST.
NEXT: critic on draft #1, r2 grade, ledger row, Good / Not yet card.

## CLIENT
CURRENT DRAFT: none yet
CLIENT NOTES: 0 of 0 hold (no draft yet)

## SCOUT
SCOUT (20 Dec): topic = a phone text box that stays two lines tall while you type, so your words slide out of sight (a fault you did with your own thumbs); fix field-sizing: content.
FACTS: CONFIRMED MDN field-sizing (content lets text inputs shrinkwrap and grow as more text is entered; fixed is the default; a textarea that cannot grow wider grows in height, then scrolls at a height limit); browser-compat-data: Chrome 123, Edge 123, Firefox 152, Safari 26.2 (iOS mirror). Read 20 Dec 2026.
DO NOT SAY: that it grows forever (a max-height caps it; the post text says so), or that older browsers support it.
SCOUT: DONE 20 Dec

## LOCKED
- house look web-ink-vermilion: ink ground, one saturated hue (vermilion) on the caret, focus ring and Post review, warm paper box, mint only for the fix (client pick B, 19 Dec).
- the code acts: content flies into the box's edge and the box grows (client 17 Dec).
- text measured as drawn stays 36 px+ at 1080; one outline per card (client 14 Dec).
- still camera, one hero spot; never a slideshow of static cards (client 16 Dec).
- no drawn hands: the thumb is a ringed dot, the keyboard keys light (client 16 Dec).

## MANDATORY GATE (design/mandatory.md; builder's plan, filled from PREFLIGHT-ALL and the draft)
1. Topic: PASS: fault you did with your own thumbs on your own phone; one fix; real CSS (MDN field-sizing)
2. Frame 0: PASS: AUTO SUBJECT FILL: 47% at frame 0; HOOK BUG: first at 0.35 s, second at 1.95 s: ok; the review box two lines tall with the second line mid-type, caret on, a key lit; hook on from 0.0 s, voice at 0.3 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; hook at top 129 css, captions at y 79.5 %, chip and bracket inside x 450-466 (clear of the right-side buttons)
4. No overlap: PASS: AUTO OVERLAP: none (stills run 20 Dec); RENDER-SIZE CARDS checked by preflight
5. Motion: PASS: POP, CALM, DEAD, VARIETY, MUTE pass on the local draft; proof lab: still share 0.12, 5.2 picture actions/s, median move 0.48 s; one push-in and back
6. Subtitles: PASS: live captions word by word (PL.captions), text 36 px+ as drawn
7. Voice: PASS: AUTO voice fits on the real voice; real voice pack 3b2de898f2f4: 48 words in 0.0-18.98 s heard = 2.53 w/s; pauses 1.0-1.58 s
8. Sound: PASS: SOUND checks on the local draft; cue gains capped for N14, bed .48
9. Payoff: PASS: content flies into the box's edge, the mint pen draws the new outline, the box grows and the three hidden lines fall back in one by one
10. Facts: PASS: MDN field-sizing + browser-compat-data (read 20 Dec 2026)
11. Post data: PASS: captions.json showreel-84-growbox, channel web, postOn 2026-12-21 14:00, hidden true until the client's Good
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING
14. Cuts: PASS: AUTO FLOW: cuts 0; one push-in for the turn and back
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 92% (median step 0.8, 0 declared transitions); one page, one box, one camera from 0 to 20.9 s; the keyboard hands its slot to the code card
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 72 of 73 animated elements have a cue (99%): ok

## SCRIPT
SCRIPT: TIMED 20 Dec 48 words, 18.98 s, 2.53 w/s (voice pack 3b2de898f2f4, voice-only run 50586619725, af_heart speed .85: voice.at 0.3 / 4.85 / 8.85 / 12.55 / 16.55; heard 0.0-18.98 s; pauses 1.0-1.58 s)
SCRIPT: You're typing a long review, and the box stays two lines tall. / Each new line pushes the last one out of sight. / The box has a fixed size, so it never grows. / One line fixes it: field sizing, content. / Now the box grows with you, and nothing hides.

STILLS CHECK: APPROVED (day-ahead web build thread, 20 Dec): stills sheet on the real voice opened 0.5-19.5 s; hook clear of the page, rows inside the box, ghosts above the box with the product row folded away, chip and bracket inside the card, code on three lines, grown box shows the whole review
PREMIUM: animation 7/10 (proof v1 critic MOTION 7, fixes applied), cleanliness 7/10 (proof v1 critic LOOK 7, fixes applied), premium 7/10 (build score 39/50 on proof v1; proof v2 pending)

## CRITIC (independent sessions)
BOARD (20 Dec): board v1 STORY 9, SOUND plan 9, CLARITY 7 = 25/30 BUILD; fixes 1-11 applied.
PROOF (20 Dec): motion proof v1 = 39/50 REPROOF (LOOK 7, MOTION 7: grow too quick, box greyed under the draw band, dashed line through the text, chip tail glyph, headline repeated the caption, empty lower card, ghosts flush on the edge, product row popped back); fixes 1-8 applied for proof v2.

## LAB lines (2026-12-20, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 114 px at 1080 wide, 2.1x the median word (52 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.1 s - inside the rule (1.5 s); references about 2.3 s; still share 0.07
- LAB ticks: 0.05 high-band ticks a second against 4.66 picture actions a second; 15 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -48 ms against its frame (sound early by more than 45 ms; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +7.2 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: +1.2 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 231 deg, saturation 35 %))
- OWNERCHECK N7 PASS: median move 0.53 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 FAIL: hits +7.2 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 15 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 01369eeb voice 3b2de898f2f4 (showreel-84-growbox; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-20T06:34Z, 231 s)
UI CLEAN: PASS (showreel-84-growbox; 2026-12-20T06:32Z)
