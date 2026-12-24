# showreel-97-listsort (main web reel Nº 87, post Tue 29 Dec 20:00 IST)

## REEL CARD (studio-handover)
IDEA: a shop list re-sorts and every row jumps to its new place in one frame, so your eye loses the row you were watching. Fix: wrap the sort in
  document.startViewTransition() and give each row its own view-transition-name (match-element); every row slides from its old place to its new one.
  Topic from the 23 Dec web growth study (Wed 30 entry, swapped to Tue 29 so Mon 28 popup and a popup topic don't run back to back; visible moving fault family: jump).
CLIENT'S WORDS: 23 Dec 09:00 IST rework web reels to the November winners' pattern (design/nov-look.md); 23 Dec 12:02 IST "until December 25th, don't ask me any questions on cost. Go ahead with it."
- Scene: scripts/explainer/97-listsort.html (own scene; choreography learnt from 95-spinwobble.html), house look web-nov-classic, amber accent.
TRIED AND REJECTED: OLD / NEW at .45 scale (rows ~6 px at phone size, BAR round 1); red/amber link ticks outside the rows (read as stray marks); a thin amber frame + slight squeeze for "wrap the sort" (HERO ACTS 72 %: the object stood still 4.5 s under the fix line); replaced by the OLD / NEW split with name lines.
STEP: DONE 23 Dec: BAR HOLDS + CRITIC READY (round 2), cloud Draft 51274605140 PASS, finish render 51276627592 PASS, unhidden for Tue 29 20:00 IST.
NEXT: posted-check after Tue 29 20:00 IST (bash scripts/posted-check.sh), then resolve the thread.

## LOCKED
- the November look (design/nov-look.md): question hook that leaves ~2.6 s, one small card, amber accent, red only on the jump
- the fix plays in place on the same card (Ref 49, client 20 Dec); the card acts on every line (client 22 Dec)
- no drawn hands (client 16 Dec)

## CLIENT
CURRENT DRAFT: #1 run 51274605140 DRAFT: PASS 2e2d4355 (not sent to the app: release check, client 20 Dec)
CLIENT NOTES: 0 of 0 hold (no client notes on this reel: posting-plan, studio decides)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1, client 20 Dec 11:54 IST); no Good asked; main web reel for Tue 29 Dec 20:00 IST

## SCOUT
SCOUT (23 Dec): MDN view-transition-name (mdn/content files/en-us/web/css/reference/properties/view-transition-name/index.md, read 23 Dec 2026): a name
  snapshots an element separately in a view transition; "match-element: The browser automatically assigns a unique name to the selected element", shown on
  a list of li rows being rearranged; only for same-document transitions. MDN browser-compat-data (read 23 Dec 2026): Document.startViewTransition Chrome 111,
  Safari 18, Firefox 144; view-transition-name: match-element Chrome 137, Safari 18.4, Firefox 144.
DO NOT SAY: that CSS alone does it (the sort is wrapped in startViewTransition, JS); that every browser ever has it (older ones just sort without the slide).
SCOUT: DONE 23 Dec

## SCRIPT
SCRIPT: TIMED 23 Dec 56 words, 21.72 s, 2.58 w/s (voice pack 97072551d81c, af_heart .86, gap .55; spoken 0.06-21.77 s, last word 1.9 s before the end)
SCRIPT: Why does your list teleport when you sort? / You tap Price, and every row just jumps. / Your eye loses the one you were watching. / Here's the fix: wrap the sort in a view transition, and give each row its own name. / Now every row slides to its new place. / Works on tables, leaderboards and to-do lists.

## GATE (18 items)
1. Topic: PASS: visible moving fault family (jump; 23 Dec web growth study Wed 30 entry, moved to Tue 29): a sorted list's rows jump in one frame; one fix; MDN view-transition-name + startViewTransition (read 23 Dec 2026)
2. Frame 0: PASS: AUTO SUBJECT FILL: 25% at frame 0 (the winners' small card under the question, design/nov-look.md); frame 0 = the small shop list under the question, its rows already jumping (the winners' small card at .62, design/nov-look.md)
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title, card and deck inside x 34-506, readouts at y 130-188, captions at y 698 left, send line in the deck label, nothing under the right-side buttons
4. No overlap: PASS: AUTO OVERLAP: none; card header and chip step out while the camera leans in; the NEW list fades in only once the OLD list has moved aside; deck layers leave before the next arrives
5. Motion: PASS: rows jump slot to slot with red ghosts and a red link, the ring (your eye) is left on an empty slot and hunts for the row, three lean-ins, an amber frame wraps the list, the list splits into OLD and NEW with a line per row, then every row slides and the ring rides along
6. Subtitles: PASS: scene captions word by word from line 2 (the winners' own), 34 px, amber/red keywords
7. Voice: PASS: AUTO PREFLIGHT voice: fits; real voice pack 97072551d81c; af_heart .86 (the winners' voice and speed), 56 words
8. Sound: PASS: thud per jump, taps on Price and the eye, ticks while the code types, a tick per row as it gets its name, a swish and tick per slide, taps on the three pills; chord bed
9. Payoff: PASS: every row slides to its new place and the ring rides with Trail shoes; keep frame keeps sorting smoothly with the uses pills and the send line
10. Facts: PASS: MDN view-transition-name, MDN browser-compat-data (read 23 Dec 2026)
11. Post data: PASS: captions.json showreel-97-listsort, channel web, postOn 2026-12-29 20:00, hidden true until the finish render; series Nº 87
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render run 51276627592 (finish=yes, parts=3, 23 Dec), Output QA PASS, -14.0 LUFS / -2.8 dBTP, N14 PASS +4 ms; R2 v/showreel-97-listsort.mp4, v/ver/showreel-97-listsort-v1.mp4 (the workflow opened no issue this run)
14. Cuts: PASS: AUTO FLOW: cuts 0; one card and its deck
15. Dead runs: PASS: AUTO FLOW: dead runs none; the list sorts, splits or slides on every line
16. Continuity: PASS: AUTO FLOW: continuity 62% (median step 0.6, 0 declared transitions); one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 74 of 74 animated elements have a cue (100%): ok; every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 23 Dec): stills 0.4-23.5 s opened at 540x960: question over the jumping list, red ghosts and the lost eye ring, the wrap frame, OLD / NEW split with name lines, code typing, every row sliding with the ring riding Trail shoes, pills + send line
PREMIUM: animation 8/10 (jumps with ghosts, the lost eye ring, the OLD / NEW split with name lines, staggered slides), cleanliness 8/10 (one card, one deck, one accent), premium 8/10 (the November winners' type and colour)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

LOCAL DRAFT: PASS 577757e6 voice 97072551d81c (showreel-97-listsort; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-24T10:39Z, 218 s)
UI CLEAN: PASS (showreel-97-listsort; 2026-12-24T10:37Z)
SCRIPT CLEAR: PASS (showreel-97-listsort; 2026-12-24T10:37Z)
HERO IDLE: PASS (showreel-97-listsort; 2026-12-24T10:37Z)
HERO ACTS: PASS (showreel-97-listsort; 2026-12-24T10:37Z)

## CRITIC + BAR, November look, local draft 2e2d4355 on 4403c1a (craft thread, 23 Dec 2026 ~12:55 IST)
Round 1 (f761c320) BELOW on all 31 local1 frames + full size 0, 5, 13.6, 18, 22 s: no question at frame 0, OLD / NEW split at ~6 px, two names stacked at the 18 s re-sort with an empty deck, stray ticks outside the card. Round 2 checked at full size 0, 13.6, 18, 18.3, 22 s: the whole question stands at frame 0 and lights word by word, OLD / NEW fills the card at row size with thick amber joins, the crossing row passes on top with a shadow (the stationary row under it shows for ~0.2 s, reads as cards passing at normal speed), the Tables pill keeps the deck filled, the ticks are gone. Look by eye vs web-19-numbers: flat ground, one amber accent, red only on the jump. Sorts are correct (price 12-129, rating 4.8-3.9). The list changes on every voice line.
BAR: HOLDS vs web-19-numbers + web-82-signpad (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-97-listsort.bar.jpg
CRITIC: READY (craft thread, 2026-12-23, November look local draft 2e2d4355 on 4403c1a)

## LAB lines (2026-12-24, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 104 px at 1080 wide, 2.7x the median word (38 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.5 s - inside the rule (1.5 s); references about 2.3 s; still share 0.29
- LAB ticks: 0.08 high-band ticks a second against 4.53 picture actions a second; 26 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +3 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -12.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.8 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 260 deg, saturation 18 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +3 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 FAIL: 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
PREFLIGHT-ALL: PASS 577757e6 (showreel-97-listsort, 56 s)
