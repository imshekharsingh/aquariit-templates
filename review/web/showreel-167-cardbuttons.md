# showreel-167-cardbuttons (main web reel no number, post Mon 4 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: two product cards with tents: the text gets longer and shorter and pushes each Buy button up and down. With margin-top: auto on the button both stand on one line.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/167-cardbuttons.html; the two tents are pictures from scripts/blender/tents.py; cards, text and buttons are drawn by the scene.
TRIED AND REJECTED: drawn triangles for the tents; one still pair of cards, where nothing moved in the first second.

## LOCKED
- both buttons change height at 0.3 s, and the dashed line between them tips over

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (31 Dec): MDN: auto margins in a flex container take up the free space. The same two cards ran in Chromium with this CSS: buttons at different heights without the line, at one height with it.
DO NOT SAY: that the one line is enough by itself: the card has to be a flex column and the cards equally tall (both in the caption).
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 31 Dec 43 words, 16.7 s, 2.58 w/s (af_heart .9)
SCRIPT: Why won't your card buttons line up? A button sits under its text, so longer text pushes it down. Here's the fix: margin top, auto. The button takes the free space, and both land on one line. Works on prices, products and teams.

## GATE (18 items)
1. Topic: PASS: a card is a part builders have in their own projects; idea chosen by the coordinator on 31 Dec
2. Frame 0: PASS: the two buttons stand at different heights, a red dashed line shows it
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: three swaps of the text, then line by line; the code; both buttons go down; the text goes on changing and the buttons stand
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the text changes four more times and no button moves
10. Facts: PASS: MDN, and tried in Chromium
11. Post data: PASS: captions.json showreel-167-cardbuttons, channel web, postOn 2027-01-04 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 52937514886), 18.5 s, then a new sound only (run 52958108918, pictures identical), sha256 aab71cd86deca86c; every word heard by the listening check; the coordinator looked at one frame a second, nobody has listened to it; promoted to v/showreel-167-cardbuttons.mp4 on 31 Dec
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same two cards from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 31 Dec): 18 stills across the reel opened
PREFLIGHT-ALL: PASS bd373430 (showreel-167-cardbuttons, 24 s)

## LAB lines (2026-12-31, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 212 px at 1080 wide, 5.4x the median word (38 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.40
- LAB ticks: 0.27 high-band ticks a second against 3.75 picture actions a second; 24 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +35 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.4 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +10.2 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 210 deg, saturation 50 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +35 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 24 % of actions have a hit, 0.27 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS bd373430 voice deac416ec0de (showreel-167-cardbuttons; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-31T09:45Z, 86 s)
UI CLEAN: FAIL HEAVY 6 of 11 hero UI texts at 700+; GAPS div.cd gaps 270 / 20 px@1080; GAPS div.cd gaps 212 / 8 / 13 px@1080
SCRIPT CLEAR: PASS (showreel-167-cardbuttons; 2026-12-31T09:44Z)
HERO IDLE: PASS (showreel-167-cardbuttons; 2026-12-31T09:44Z)
HERO ACTS: FAIL HERO STANDS 13.3-16.5 s
