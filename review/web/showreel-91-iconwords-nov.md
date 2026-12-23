# showreel-91-iconwords-nov (main web reel Nº 82, post Thu 24 Dec 20:00 IST; the November-look rework of showreel-91-iconwords)

## REEL CARD (studio-handover)
IDEA: same as showreel-91-iconwords (on a slow page the icon buttons spell out their names, spill over the labels, flip to icons; the icon font came late;
  font-display: block keeps the names hidden until the icons land). Same script and voice pack 77b0fd4b5718.
CLIENT'S WORDS: 23 Dec 08:57 IST our three top web reels (numbers 170K, flat list 10.8K, popup 6,316) look better, "color grading has gotten poor";
  09:00 IST "rework today's trial reel and regular reel to go back to same pattern ... start from today".
- New scene: scripts/explainer/91-iconwords-nov.html, house look web-nov-classic (design/nov-look.md): flat ink, Bricolage Grotesque + JetBrains Mono,
  one mint accent, red only on the raw names; the card under the question at frame 0, the question leaves, the card rises, a deck explains under it.
FALLBACK: showreel-91-iconwords (rendered, unhidden) posts unless this one passes BAR and the final render by Thu 24 Dec 18:30 IST; on pass this one is
  unhidden and showreel-91-iconwords hidden (one Nº 82 web reel on Thu 24).
TRIED AND REJECTED: the card shrinking to 0.62 under the code (Nº 09 move: text under 36 px as drawn); a paper-white Add to cart button (BULK + TEXT CLEAR); dim unsaid question words at frame 0 (bar review: ghost text).
STEP: DONE 23 Dec: BAR HOLDS + CRITIC READY, cloud Draft PASS, finish render PASS, unhidden; showreel-91-iconwords hidden.
NEXT: posted-check after Thu 24 20:00 IST (bash scripts/posted-check.sh), then resolve the thread.

## CLIENT
CURRENT DRAFT: #1 run 51248150727 DRAFT: PASS 05663b5e (not sent to the app: release check, client 20 Dec)
CLIENT NOTES: 0 of 0 hold (draft #1; no client notes on this reel: posting-plan, studio decides)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1, client 20 Dec 11:54 IST); no Good asked; main web reel for Thu 24 20:00 IST

## SCOUT
SCOUT (23 Dec): topic = buttons show raw icon names (ligature text) while the icon font loads; fix = font-display: block (flash family: 29-flash, 37-fontswap, 44-darkflash).
SCOUT: DONE 23 Dec (same facts as showreel-91-iconwords)

## LOCKED
- house look web-nov-classic (design/nov-look.md): flat #111214, Bricolage Grotesque for the question and captions, JetBrains Mono labels, one accent (mint), red only on the raw icon names.
- the code acts: "block" flies from the code line into the tab bar (client 17 Dec).
- the fix plays in place on the same card (Ref 49, client 20 Dec); the card acts on every line (client 22 Dec).
- no drawn hands (client 16 Dec).

## SCRIPT
SCRIPT: TIMED 23 Dec 56 words, 22.32 s, 2.51 w/s (voice pack 77b0fd4b5718, af_heart all lines .85; spoken 0.35-22.67 s, last word 1.5 s+ before the end)
SCRIPT: Why do your buttons show words? / On a slow page, it spells out shopping cart. / The words spill over, then flip to icons. / The icon font came late, so you saw its names. / Load the font with display block. / Now the names stay hidden, and the icons land clean. / Say block, and your buttons stop spelling.

## MANDATORY GATE (design/mandatory.md; builder's plan, filled from PREFLIGHT-ALL and the draft)
1. Topic: PASS: flash family winner topic (29-flash, 37-fontswap): icon buttons spell out their names while the icon font loads; one fix; Google Fonts Material Symbols guide (&display=block)
2. Frame 0: PASS: AUTO SUBJECT FILL: 40% at frame 0; HOOK BUG: first at 0.30 s, second at 0.97 s: ok; the card is already broken at 0.0 s under the question: four raw icon names in red push the labels aside; the question types in with the voice (Nº 09 opening, design/nov-look.md)
3. Safe zone: PASS: AUTO SAFE ZONE: ok; readout and step tag at y 124-186 under the top bar; card x 36-504; captions at y 742-800 above the bottom overlay; nothing on the outer 2 %
4. No overlap: PASS: AUTO OVERLAP: none; UI CLEAN; names take their real width and push the labels (no text on text); deck layers swap one at a time
5. Motion: PASS: HERO ACTS 84 %: the names appear, spell, spill, flip, return, hide and draw in; the card rises, pushes in twice, the button is pressed, the cart fills, the tabs are tapped
6. Subtitles: PASS: Nov captions word by word 0.15 s ahead from line 2 (the question is line 1), text 36 px+ as drawn
7. Voice: PASS: AUTO PREFLIGHT voice: 7 timed sentences, 56 words, voice ends about 23.1 s (reel 24.5 s, must end by 23.9 s), 2.4 overall: fits; same voice pack as showreel-91-iconwords (77b0fd4b5718): 7 timed sentences, 56 words, 2.51 w/s; ENDING 1.5 s+ after the last word
8. Sound: PASS: tick per name, swish on the rise, thud per spill shake, pop per flip, swish on the reload, key ticks while the code types, shimmer on "block", tick per icon, pop on the badge, tick per tab tap, resolve
9. Payoff: PASS: the icons draw into the kept spaces with no word showing; keep frame "font-display: block;" + send pill over the clean card, tabs tapped
10. Facts: PASS: Google Fonts Material Symbols guide (read 23 Dec 2026), CSS Fonts font-display: block
11. Post data: PASS: captions.json showreel-91-iconwords-nov, channel web, postOn 2026-12-24 20:00, hidden true until the finish render; swap with showreel-91-iconwords at unhide
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render run 51249148277 (finish=yes, parts=3, 23 Dec), Output QA PASS (issue #4496), -14.0 LUFS / -2.7 dBTP, N14 +7 ms, R2 v/showreel-91-iconwords-nov.mp4; replaces showreel-91-iconwords (hidden) for Thu 24 20:00 IST
14. Cuts: PASS: AUTO FLOW: cuts 0; no cuts; one card from 0 to the end
15. Dead runs: PASS: AUTO FLOW: dead runs none; something on the card changes on every line; the keep frame taps tabs (declared HOLD only in the last 1.3 s)
16. Continuity: PASS: AUTO FLOW: continuity 41% (median step 0.3, 0 declared transitions); one card and one deck from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 85 of 87 animated elements have a cue (98%): ok; every animated element of the card has its cue (AUTO ELEMENT SOUND)

STILLS CHECK: APPROVED (builder, 23 Dec): stills 0-22.5 s opened at 540x960 (/mnt/project-files/web-91-iconwords/nov-sheet.jpg): question + broken card at 0-1.6 s, rise, spelled name, spill, flip, late-font bars, push-in on the names, code with the flying "block", hidden spaces, icons landing, keep frame
PREMIUM: animation 8/10, cleanliness 8/10, premium 8/10 (builder)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 78 px at 1080 wide, 2.3x the median word (36 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.0 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.32
- LAB ticks: 0.08 high-band ticks a second against 4.73 picture actions a second; 45 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +11 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.3 dB, mostly the voice)
- LAB effects against voice: +0.8 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 220 deg, saturation 19 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +11 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 05663b5e voice 77b0fd4b5718 (showreel-91-iconwords-nov; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-23T04:33Z, 148 s)
UI CLEAN: PASS (showreel-91-iconwords-nov; 2026-12-23T04:31Z)
SCRIPT CLEAR: PASS (showreel-91-iconwords-nov; 2026-12-23T04:31Z)
HERO IDLE: PASS (showreel-91-iconwords-nov; 2026-12-23T04:31Z)
HERO ACTS: PASS (showreel-91-iconwords-nov; 2026-12-23T04:31Z)

## CRITIC + BAR, November look, local draft 05663b5e on c19be074 (craft thread, 23 Dec 2026 ~10:10 IST)
Round 1 (6a921534) BELOW: "add_sho" typing behind "Add to cart" at 1 s, deck layers cross-fading on top of each other at 9 s, an empty deck plus a stray dot at 15-16 s, ghost preview of unsaid hook words. Round 2 checked on full-size frames at 0.5, 1, 9.8, 14.7, 16.6 s and the builder's 10-frame sheet: the label steps aside before the name fades in, each deck layer leaves before the next arrives, "HIDDEN · SPACE KEPT" and the 28 PX slot show on "Now", unsaid words are hidden (first line from frame 0 is fine: said by 0.6 s). The "block" token's 0.3 s flight at ~14.7 s reads as motion at normal speed, accepted. Look by eye vs web-19-numbers: flat ground, one mint accent, red only on the fault. The buttons change on every voice line.
BAR: HOLDS vs web-19-numbers + web-82-signpad (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-91-iconwords-nov.bar.jpg
CRITIC: READY (craft thread, 2026-12-23, November look local draft 05663b5e on c19be074)
PREFLIGHT-ALL: PASS 05663b5e (showreel-91-iconwords-nov, 39 s)
