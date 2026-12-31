# showreel-97-listsort (main web reel no number, post Wed 6 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a shop list with six rows: each tap on the sort button puts every row somewhere else in one frame, and the shoes are gone. With a view transition and a name per row, every row slides.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/97-listsort.html; list, rows and thumb are drawn by the scene.
TRIED AND REJECTED: the film of 23 Dec (Nº 87: a small list, two still seconds at the start, small labels in the middle, a send line); five rows turned round, where the middle row never moved; a plain reversal, where all rows met in one place half way.

## LOCKED
- the shoes jump from the first row to the last in one frame

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (31 Dec): MDN view-transition-name and match-element, startViewTransition. Tried in Chromium 159: rows moved with append: 6 of 6 slide; the list built again on each sort: 0 of 6 slide with match-element, 6 of 6 with a fixed name per row; the browser's own time is 250 ms (all in the caption).
DO NOT SAY: that match-element helps a list that is built again on every sort; that every browser has it.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 31 Dec 44 words, 16.6 s, 2.64 w/s (af_heart .9)
SCRIPT: Why does your list teleport when you sort? Every row jumps, and your customer loses the shoes. Here's the fix: start a view transition, and name each row. Now every row slides to its new place. Works on tables, rankings and to-do lists.

## GATE (18 items)
1. Topic: PASS: a list is among our most saved subjects; the coordinator asked for this rework on 31 Dec before a new OK
2. Frame 0: PASS: the whole list stands, the thumb is on its way to the sort button
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: five jumps, then the code, a name per row, one slowed slide and three at half a second
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the shoes can be followed all the way to their new place
10. Facts: PASS: MDN, and tried in Chromium (rows kept, rows built again)
11. Post data: PASS: captions.json showreel-97-listsort, channel web, postOn 2027-01-06 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 52937527635), 18.9 s, sha256 53ac1b99de95fd4e (new sound only, pictures identical to 49f39d9cfc79b085); every word heard by the listening check; the coordinator looked at one frame a second, nobody has listened to it; promoted to v/showreel-97-listsort.mp4 on 31 Dec
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one list from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 31 Dec): 18 stills across the reel opened
PREFLIGHT-ALL: PASS 5de5b49a (showreel-97-listsort, 24 s)

## LAB lines (2026-12-31, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 92 px at 1080 wide, 1.7x the median word (52 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.3 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.21
- LAB ticks: 0.37 high-band ticks a second against 4.20 picture actions a second; 25 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +34 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -14.2 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +3.6 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -34 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 217 deg, saturation 40 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +34 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 25 % of actions have a hit, 0.37 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 5de5b49a voice 24c942e7105c (showreel-97-listsort; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-31T05:23Z, 89 s)
UI CLEAN: FAIL WEIGHTS 700/900 in the hero UI; HEAVY 15 of 15 hero UI texts at 700+; RIM #dev edge 4 px at 1080
SCRIPT CLEAR: PASS (showreel-97-listsort; 2026-12-31T05:22Z)
HERO IDLE: PASS (showreel-97-listsort; 2026-12-31T05:22Z)
HERO ACTS: PASS (showreel-97-listsort; 2026-12-31T05:22Z)
