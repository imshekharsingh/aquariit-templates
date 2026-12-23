# showreel-91-iconwords (main web reel, post Thu 24 Dec 20:00 IST)

## REEL CARD (studio-handover)
IDEA: on a slow page your shop's icon buttons spell out their icon names (arrow_back, favorite, shopping_cart), the words spill over the labels next to
  them, then flip to icons. The icon font came late, so the browser showed the names. Load the icon font with font-display: block: the names stay
  hidden while it loads, then the icons land clean.
CLIENT'S WORDS: 22 Dec 21:18 IST "Let's go all in on Web ... each upload matters on web"; 23 Dec 00:28 IST "We still got 6% spare, use it now before reset at 4:30AM".
  22 Dec 11:08 IST "mostly static" -> the page acts on every line (HERO ACTS).
- New scene: scripts/explainer/91-iconwords.html (page-card world and kit blocks from 89-readjump).
TRIED AND REJECTED: a "layout jumps when icons load" angle (with font-display: block the invisible fallback text still takes its width, so we only claim
  the names are hidden; the icon spots are fixed 28 px boxes, so nothing in the page moves); the button-label wiggle (taken by the Thu 24 trial, 90-btnwiggle).
STEP: local draft and checks, then BAR from the craft thread, cloud Draft, finish render, unhide.
NEXT: if not ready by Thu 24 Dec 18:00 IST, hold with a heldNote and report.

## CLIENT
CURRENT DRAFT: #1 run 51163350833 DRAFT: PASS 36b86e31; finish render run 51167234771 PASS (the posted file)
CLIENT NOTES: 0 of 0 hold (no draft yet)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1, client 20 Dec 11:54 IST); no Good asked; main web reel for Thu 24 20:00 IST

## SCOUT
SCOUT (23 Dec): topic = buttons show raw icon names (ligature text) while the icon font loads; fix = font-display: block (flash family: 29-flash, 37-fontswap, 44-darkflash).
FACTS: CONFIRMED Google Fonts Material Symbols guide (developers.google.com/fonts/docs/material_symbols, read 23 Dec 2026): "Ensure the CSS request
  includes &display=block to prevent a flash of unstyled text content"; without it the ligature names show as text until the font loads. CSS Fonts:
  font-display: block = a short block period (invisible text) then swap.
DO NOT SAY: that the names are hidden forever (the block period is short, about 3 s, then the fallback text shows); that the layout never moves.
SCOUT: DONE 23 Dec

## LOCKED
- house look web-ink-vermilion: ink ground, vermilion only on the problem (title word, the raw icon names, the late font pill, the loading line), mint only for the fix (client pick B, 19 Dec).
- the code acts: "block" flies from the code line into the tab bar (client 17 Dec).
- text measured as drawn stays 36 px+ at 1080 (K12 type classes).
- still camera, one page card; the fix plays in place (Ref 49, client 20 Dec), and the main object acts through the whole story (client 22 Dec).
- no drawn hands (client 16 Dec).
- topic from the November winner family: a fault the viewer has seen on their own phone (growth audit 22 Dec).

## MANDATORY GATE (design/mandatory.md; builder's plan, filled from PREFLIGHT-ALL and the draft)
1. Topic: PASS: layout-jump winner family: the line you are reading jumps when a late banner loads above it; one fix; real CSS (MDN min-height)
2. Frame 0: PASS: AUTO SUBJECT FILL: 47% at frame 0; HOOK BUG: first at 0.30 s, second at 1.87 s: ok; frame 0 = the icons half loaded, the text mid-shove, the reading mark left on the wrong line in vermilion; fixed title from 0.0 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title above the card, captions at y .795 under it, the card (x 60-480) clear of the side buttons
4. No overlap: PASS: AUTO OVERLAP: none; UI CLEAN PASS; the code card takes the foot's place, outgoing banners fade before the next one shows
5. Motion: PASS: HERO ACTS 92 % acting (the article jumps, the mark hunts, the page rewinds, the room opens, the icons drops in, banners swap), a 10 % lean-in on the empty slot at the turn and a 7 % one on the drop
6. Subtitles: PASS: live captions word by word (PL.captions) from line 2, text 36 px+ as drawn
7. Voice: PASS: AUTO PREFLIGHT voice: 7 timed sentences, 57 words, fits 24 s; real voice pack on the local draft; ENDING 1.2 s+ after the last word
8. Sound: PASS: thud + swish per jump, tick when the mark finds the line, swish on the rewind, thud on the code, shimmer on "height", pop on the drop, tick per line read, resolve; effect cues +20 ms for N14
9. Payoff: PASS: the icons drops into its kept room and no line moves; keep frame with banners swapping inside the room, the formula and the send line
10. Facts: PASS: MDN min-height (mdn/content, read 22 Dec 2026)
11. Post data: PASS: captions.json showreel-89-readjump, channel web, postOn 2026-12-23 20:00, hidden true until the finish render; trial-plan queue 2026-12-23 swapped at unhide
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render run 51167234771 (finish=yes, parts=3, 23 Dec), Output QA PASS (issue #4444; WARN only: FOCUS, ALIVE HOLD LIFE in the keep frame, ALIVE REACT, one-frame FLICKER), OQA LOUD -14.0 LUFS / -2.4 dBTP, N14 PASS (+12 ms), R2 v/showreel-91-iconwords.mp4 (12.8 MB); unhidden for Thu 24 Dec 20:00 IST (main web reel, Nº 82)
14. Cuts: PASS: AUTO FLOW: cuts 0; one page card, still camera with one lean-in
15. Dead runs: PASS: AUTO FLOW: dead runs none; banners keep swapping and the mark keeps reading through the keep frame (declared HOLD only in the last 1.3 s)
16. Continuity: PASS: AUTO FLOW: continuity 85% (median step 1.0, 0 declared transitions); one page card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 52 of 53 animated elements have a cue (98%): ok

STILLS CHECK: APPROVED (builder, 23 Dec): stills 0-23.8 s opened at 540x960: frame 0 raw names on the bar in vermilion, "Not an icon" on shopping_cart, the spill, the flip, the reload with the late font pill, code card on the photo, names hidden (dashed spots), icons draw in mint, cart badge, keep frame formula + send pill
PREMIUM: animation 8/10, cleanliness 8/10, premium 7/10 (builder)

## SCRIPT
SCRIPT: TIMED 23 Dec 56 words, 22.32 s, 2.51 w/s (voice pack 77b0fd4b5718, af_heart all lines .85; spoken 0.35-22.67 s, last word 1.5 s+ before the end)
SCRIPT: Why do your buttons show words? / On a slow page, it spells out shopping cart. / The words spill over, then flip to icons. / The icon font came late, so you saw its names. / Load the font with display block. / Now the names stay hidden, and the icons land clean. / Say block, and your buttons stop spelling.

PREFLIGHT-ALL: PASS 36b86e31 (showreel-91-iconwords, local draft-local preflight-all with the real voice pack)
LOCAL DRAFT: PASS 36b86e31 voice 77b0fd4b5718 (showreel-91-iconwords; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-22T20:34Z, 303 s)
UI CLEAN: PASS (showreel-91-iconwords; 2026-12-22T20:30Z)
SCRIPT CLEAR: PASS (showreel-91-iconwords; 2026-12-22T20:30Z)
HERO IDLE: PASS (showreel-91-iconwords; 2026-12-22T20:31Z)
HERO ACTS: PASS (showreel-91-iconwords; 2026-12-22T20:32Z)

## LAB lines (2026-12-22, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 82 px at 1080 wide, 2.0x the median word (42 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.31
- LAB ticks: 0.08 high-band ticks a second against 4.51 picture actions a second; 33 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -23 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -15.6 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.3 dB, mostly the voice)
- LAB effects against voice: +0.8 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 229 deg, saturation 57 %))
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -23 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

## CRITIC + BAR, local draft 36b86e31 on 703ed32 (craft thread, 23 Dec 2026 ~02:10 IST)
Round 1 BELOW (icon names drawn over the labels read as glitch; code card over the mug). Fix 1 (e69a70c) cleared both; round 2 cleared the last two: the name row fades out fully before the full-width code card lands (nothing peeks around it at 13.6-14 s), and the fresh load at "Now" keeps the mug (soft, then sharp) with only the icon names hidden (16.4-17 s). The page acts on every line: the names spill and push the labels aside, the one line types, the fresh load hides the names, then they flip to icons.
BAR: HOLDS vs 82-signpad + ref-49 (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-91-iconwords.bar.jpg
CRITIC: READY (craft thread, 2026-12-23, local draft 36b86e31 on 703ed32)
