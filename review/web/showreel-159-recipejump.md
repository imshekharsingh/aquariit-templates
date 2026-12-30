# showreel-159-recipejump (main web reel no number, post Sun 10 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: far too much salt goes into a soup. The recipe on the tablet said one pinch; then a photo arrived late, every line moved down, and where the salt had been stood the rice with its 200 g. A photo with a kept place moves nothing.
  A BET (coordinator, 30 Dec): the topic was weak twice, 79-aspect (17 Dec, main, 407 reached) and 92-textjump (23 Dec, trial, 284). Both only showed a page that moves. This one opens on the damage. Judge it against those two.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/159-recipejump.html; pictures from scripts/blender/soupkitchen.py (kitchen, salt heap, salt box) and soupbowl.py (the photo in the recipe); the recipe page, the falling salt, bubbles and steam are drawn by the scene.
TRIED AND REJECTED: the opening "Why does this recipe jump while you read it?" (nearly the question of 92-textjump); photos cut from the kitchen picture itself (looked like the pot below); a code plate over the pot (nothing alive in the picture).

## LOCKED
- the red or amber frame stays at one place on the tablet, the lines move under it; the pot runs off the picture on purpose (qa.edges_ok); recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): MDN aspect-ratio: the preferred width-to-height ratio of a box, used for its automatic size, so the box has its height before the image loads; Baseline, every major browser.
DO NOT SAY: that the recipe listed 200 g of salt (the 200 g belong to the rice); that width and height attributes are outdated (they do the same).
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 44 words, 17.6 s, 2.50 w/s (af_heart .87)
SCRIPT: Why did this recipe say two hundred grams of salt? It said one pinch. Then a photo loaded, every line jumped down, and you read the rice. Here's the fix: keep a place free for every photo. Now nothing jumps, and dinner is saved.

## GATE (18 items)
1. Topic: PASS: a page that jumps while you read, known to everybody; weak twice as a plain page, see the reel card
2. Frame 0: PASS: salt already falls into the soup, the wrong amount in the red frame
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the salt pours, it all goes back, the photo pushes the lines, the salt pours again, the photo lands in its kept place, one pinch
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: keep a place free for every photo
10. Facts: PASS: MDN aspect-ratio; support from MDN browser-compat-data
11. Post data: PASS: captions.json showreel-159-recipejump, channel web, postOn 2027-01-10 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: PASS: run 52718121446: 44 of 44 words heard, -13.9 LUFS, true peak -3.0; pictures and words looked through (every-second sheet, four full frames, every frame against a clean copy; coordinator 30 Dec 15:25 IST)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same kitchen from 0 to the end; the soup is clean again when the film goes back and with the fix
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec): 18 stills across the reel opened

LOCAL DRAFT: PASS bdd5ff1e voice e5db0d0aaf62 (showreel-159-recipejump; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T05:31Z, 104 s)
UI CLEAN: FAIL COVERED 6 text(s) of #dev ("Rice", "200 g") sit under another card at rest; CUT 3 piece(s) of #dev (div.ph, span) sliced by its edge; MONO b "width
SCRIPT CLEAR: PASS (showreel-159-recipejump; 2026-12-30T05:29Z)
HERO IDLE: PASS (showreel-159-recipejump; 2026-12-30T05:29Z)
HERO ACTS: PASS (showreel-159-recipejump; 2026-12-30T05:30Z)
PREFLIGHT-ALL: PASS bdd5ff1e (showreel-159-recipejump, 27 s)

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 162 px at 1080 wide, 2.7x the median word (60 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.0 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.30
- LAB ticks: 0.26 high-band ticks a second against 1.66 picture actions a second; 28 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -24 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -16.3 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +11.3 dB, mostly the voice)
- LAB effects against voice: -1.4 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 240 deg, saturation 9 %))
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -24 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 28 % of actions have a hit, 0.26 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
