# showreel-156-flapboard (main web reel no number, post Sat 9 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a split-flap departures board turns row by row, so you see what changed. The app swaps every row in one frame; your train went from platform 4 to 7 and you wait at 4. A delay per row makes the list arrive like the board.
  An old winner's idea in a new film (14-stagger, 26 Oct: 71 % watched, 51 saves per 1,000).
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/156-flapboard.html; the board's housing, the hall and the phone are one picture (scripts/blender/stationboard.py), the flaps are HTML set into the housing.
TRIED AND REJECTED: 'you miss it' without a consequence (coordinator, 30 Dec: something must go wrong); a board that stands still after 6 s: it turns once more at the end.

## LOCKED
- a real reason for every change: a train leaves and all rows move up one place; the board shows the change before the app does; invented place names; board and phone run off the picture on purpose (qa.edges_ok); the clicks are our recorded keys (key1, key2: CC0, scripts/blender/recordings/SOURCES.md), no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): MDN animation-delay: the time to wait before the animation starts; calc() with a custom property per row; Baseline, every major browser.
DO NOT SAY: that every station board turns strictly from top to bottom; that a list feels faster with it.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 54 words, 20.0 s, 2.70 w/s (af_heart .87)
SCRIPT: Why is a departures board so nice to watch? Row by row, it shows exactly what changed. The app swaps every row at once. So you wait at platform four, and your train leaves from seven. Here's the fix: each row waits its turn. Now you see the change, and you catch your train.

## GATE (18 items)
1. Topic: PASS: lists are in every app; the list film of 26 Oct is the most watched we have
2. Frame 0: PASS: a station board already turning, letters falling into place row by row
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the board turns, turns again, the app swaps at once, the wrong platform, the rule, the app row by row, both together
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: each row waits its turn
10. Facts: PASS: MDN animation-delay; support from MDN browser-compat-data
11. Post data: PASS: captions.json showreel-156-flapboard, channel web, postOn 2027-01-09 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: PASS: run 52717022555: 54 of 54 words heard, -13.9 LUFS, true peak -2.4; pictures and words looked through (every-second sheet, four full frames, every frame against a clean copy; coordinator 30 Dec 15:25 IST)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same station and the same trains from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec): 18 stills across the reel opened

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 138 px at 1080 wide, 5.8x the median word (24 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.46
- LAB ticks: 0.48 high-band ticks a second against 2.16 picture actions a second; 71 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +0 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -17.5 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.6 dB, mostly the voice)
- LAB effects against voice: -13.6 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 218 deg, saturation 57 %))
- OWNERCHECK N7 PASS: median move 0.53 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +0 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 71 % of actions have a hit, 0.48 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS d68ace4c voice 3dab2ba595bc (showreel-156-flapboard; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T05:06Z, 147 s)
UI CLEAN: FAIL HEAVY 9 of 14 hero UI texts at 700+; EDGES #dev pieces start 94 / 134 / 587 px in
SCRIPT CLEAR: PASS (showreel-156-flapboard; 2026-12-30T05:05Z)
HERO IDLE: PASS (showreel-156-flapboard; 2026-12-30T05:05Z)
HERO ACTS: FAIL HERO ACTS 62 %; HERO STANDS 5.3-9.3 s
