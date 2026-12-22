# showreel-89-readjump (web TRIAL, post Wed 23 Dec 20:00 IST as an Instagram Trial by the client; replaces the 88 FAQ trial)

## REEL CARD (studio-handover)
IDEA: you're reading an article on your phone; a banner loads late above it, grows and swaps, and every line you're reading jumps; the page kept no
  room for it. Give the banner's box a min-height: the room is kept before it loads, the banner drops in, the text stays still.
CLIENT'S WORDS: 22 Dec 22:01 IST (growth audit card) replace the Wed FAQ trial with a November winner-family fault reel; 22:33 IST "You should go ahead
  and build the trial reel already. We have spare limit now, which is set to expire tonight." 22 Dec 11:08 IST "mostly static" -> the article acts on every line (HERO ACTS).
- New scene: scripts/explainer/89-readjump.html (page-card world and kit blocks from 88-accordion, re-inlined 22 Dec).
TRIED AND REJECTED: overflow-anchor / scroll anchoring (browser support differs, harder to show); a late photo (done: 79-aspect); font swap (done: 37-fontswap).
STEP: DONE: finish render run 51141701063 PASS, unhidden for Wed 23 Dec 20:00 IST (trial).
NEXT: posted-check ~20:35 IST Wed 23 (bash scripts/posted-check.sh), then read 24 h / 72 h reach + skip + sends vs 83/85/87.

## CLIENT
CURRENT DRAFT: #1 run 51135180604 DRAFT: PASS 511fc038 (finish draft next: Showreel finish=yes)
FINAL: run 51141701063 finish render PASS, unhidden 23 Dec ~00:55 IST for Wed 23 Dec 20:00 IST (trial)
CLIENT NOTES: 0 of 0 hold (no draft yet)
OWNER CHAT CALL 2026-12-22: studio decides (design/posting-plan.md 1, client 20 Dec 11:54 IST); no Good asked; web trial replacing 88-accordion (client 22 Dec 22:01 IST), client posts it as a Trial at 20:00 Wed 23

## SCOUT
SCOUT (22 Dec): topic = text you're reading jumps when a late banner loads above it; fix = min-height on the banner's box (layout-jump winner family).
FACTS: CONFIRMED MDN min-height (mdn/content files/en-us/web/css/reference/properties/min-height/index.md, read 22 Dec 2026): "sets the minimum height of
  an element. It prevents the used value of the height property from becoming smaller than the value specified for min-height." An empty slot with
  min-height: 120px is 120 px tall before its banner arrives.
DO NOT SAY: that it stops every layout shift (a banner taller than the room still grows the box); that browsers fix it by themselves.
SCOUT: DONE 22 Dec

## LOCKED
- house look web-ink-vermilion: ink ground, vermilion only on the problem (title word, lost reading mark, counter, 0 px slot), mint only for the fix (client pick B, 19 Dec).
- the code acts: "120px" flies from the code line into the slot (client 17 Dec).
- text measured as drawn stays 36 px+ at 1080 (K12 type classes).
- still camera, one page card; the fix plays in place (Ref 49, client 20 Dec), and the main object acts through the whole story (client 22 Dec).
- no drawn hands: your eyes are a soft reading band (client 16 Dec).
- topic from the November winner family: a fault the viewer felt on their own phone (growth audit 22 Dec).

## MANDATORY GATE (design/mandatory.md; builder's plan, filled from PREFLIGHT-ALL and the draft)
1. Topic: PASS: layout-jump winner family: the line you are reading jumps when a late banner loads above it; one fix; real CSS (MDN min-height)
2. Frame 0: PASS: AUTO SUBJECT FILL: 47% at frame 0; HOOK BUG: first at 0.30 s, second at 1.87 s: ok; frame 0 = the banner half loaded, the text mid-shove, the reading mark left on the wrong line in vermilion; fixed title from 0.0 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title above the card, captions at y .795 under it, the card (x 60-480) clear of the side buttons
4. No overlap: PASS: AUTO OVERLAP: none; UI CLEAN PASS; the code card takes the foot's place, outgoing banners fade before the next one shows
5. Motion: PASS: HERO ACTS 92 % acting (the article jumps, the mark hunts, the page rewinds, the room opens, the banner drops in, banners swap), a 10 % lean-in on the empty slot at the turn and a 7 % one on the drop
6. Subtitles: PASS: live captions word by word (PL.captions) from line 2, text 36 px+ as drawn
7. Voice: PASS: AUTO PREFLIGHT voice: 7 timed sentences, 57 words, fits 24 s; real voice pack on the local draft; ENDING 1.2 s+ after the last word
8. Sound: PASS: thud + swish per jump, tick when the mark finds the line, swish on the rewind, thud on the code, shimmer on "height", pop on the drop, tick per line read, resolve; effect cues +20 ms for N14
9. Payoff: PASS: the banner drops into its kept room and no line moves; keep frame with banners swapping inside the room, the formula and the send line
10. Facts: PASS: MDN min-height (mdn/content, read 22 Dec 2026)
11. Post data: PASS: captions.json showreel-89-readjump, channel web, postOn 2026-12-23 20:00, hidden true until the finish render; trial-plan queue 2026-12-23 swapped at unhide
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render run 51141701063 (finish=yes, parts=3, 23 Dec), Output QA PASS (issue #4395; WARN only: FOCUS, one-frame FLICKER at 13.05/13.37 s from the speed lines as the room opens), SOUND GATE -13.9 LUFS / -2.9 dBTP, N14 stems PASS, R2 v/showreel-89-readjump.mp4 (13.9 MB); unhidden for Wed 23 Dec 20:00 IST (trial), trial-plan 2026-12-23 swapped to this reel; 88-accordion stays hidden as a spare
14. Cuts: PASS: AUTO FLOW: cuts 0; one page card, still camera with one lean-in
15. Dead runs: PASS: AUTO FLOW: dead runs none; banners keep swapping and the mark keeps reading through the keep frame (declared HOLD only in the last 1.3 s)
16. Continuity: PASS: AUTO FLOW: continuity 85% (median step 1.0, 0 declared transitions); one page card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 52 of 53 animated elements have a cue (98%): ok

STILLS CHECK: APPROVED (web trial thread, 22 Dec): stills 0-22 s opened at 540x960: frame 0 banner half loaded with the mark left behind, every jump and hunt readable, counter vermilion, 0 px slot and ghost at the turn, code card over the foot, room opens mint, banner drops with no line moving, keep frame formula + send pill under the card
PREMIUM: animation 8/10 (four jumps with the mark hunting, rewind, room opening, drop, swaps in the room; token travel), cleanliness 8/10 (UI CLEAN PASS, K12 type, one left edge), premium 7/10 (house look, one hot / one cool colour)

## SCRIPT
SCRIPT: TIMED 22 Dec 55 words, 21.11 s, 2.61 w/s (voice pack 3ec4f0fdfec3, af_heart all lines .85; spoken 0.33-21.44 s, last word 1.2 s+ before the end)
SCRIPT: Text jumps while you read? / A banner loads late above it, and every line jumps. / And you lose your place, all over again. / The page never saved room for it. / Give the banner's box a min height. / Now the banner drops in, and your line stays put. / Save the room, and the text stays still.

LOCAL DRAFT: PASS 511fc038 voice 3ec4f0fdfec3 (showreel-89-readjump; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-22T18:19Z, 340 s)
UI CLEAN: PASS (showreel-89-readjump; 2026-12-22T18:15Z)
SCRIPT CLEAR: PASS (showreel-89-readjump; 2026-12-22T18:15Z)
HERO IDLE: PASS (showreel-89-readjump; 2026-12-22T18:16Z)
HERO ACTS: PASS (showreel-89-readjump; 2026-12-22T18:16Z)

## LAB lines (2026-12-22, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 92 px at 1080 wide, 2.4x the median word (38 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.5 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.34
- LAB ticks: 0.22 high-band ticks a second against 2.79 picture actions a second; 23 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +5 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -15.7 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.5 dB, mostly the voice)
- LAB effects against voice: -1.3 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 230 deg, saturation 39 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +5 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 23 % of actions have a hit, 0.22 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

## CRITIC + BAR, local3 e4e897fb (craft thread, 22 Dec 2026 ~23:55 IST)
Opened all 23 frames of local2 and local3 5 / 14 / 22 s at half size. The article acts on every line (four jumps leave the reading mark behind, "0 px kept" becomes "120 px kept", the banner drops into the kept room, the line stays put); end "Save the room. The text stays still." + send pill. Fixed on my note: the last article line no longer sits half under the code card / foot (cut lines fade, page ends on a full line).
BAR: HOLDS vs 82-signpad + ref-49 (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-22): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-89-readjump.bar.jpg
CRITIC: READY (craft thread, 2026-12-22, local draft 511fc038 on e4e897fb: HERO ACTS 88 %)
PREFLIGHT-ALL: PASS 511fc038 (showreel-89-readjump, local draft-local preflight-all with the real voice pack)
