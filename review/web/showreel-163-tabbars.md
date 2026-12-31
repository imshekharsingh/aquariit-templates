# showreel-163-tabbars (web trial, post Fri 1 Jan 12:00 IST)

## REEL CARD (studio-handover)
IDEA: five good ways a tab bar can move, all with the same four dishes, so the difference is the movement alone. No fault, no code on screen.
CLIENT'S WORDS: 30 Dec "this is the better research way we should take, so that we understand that we are able to connect with more audiences"; "Muse gets one trial one day, followed by this creator's trial the next day"
- Scene: scripts/explainer/163-tabbars.html, house look web-nov-classic. Cup: scripts/blender/sodacup.py; burger, pizza, cake and tomato from our own trials.
TRIED AND REJECTED: all five starting together (the eye can't follow), small cramped rows, dark icons, the elephant teapot (coordinator).

## LOCKED
- number 5 moves first; each bar alone for about 2 s, number 5 longer; the question 1 to 5 at the end; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-30: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): every movement is drawn by our own code; the stretch in the caption (right .24s, left .4s .1s) tried in Chromium: 100 px grows to 252 and returns to 100. MDN transition.
DO NOT SAY: that one of them is right; people choose.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 30 words, 14.4 s, 2.08 w/s (voice pack 987360f2415d, af_heart .85)
SCRIPT: Five tab bars: which one is yours? The first slides. The second stretches, like gum. The third jumps. The fourth sends a tomato. And the fifth makes room for dinner.

## GATE (18 items)
1. Topic: PASS: changing tabs in a food app
2. Frame 0: PASS: five bars, number 5 already moving
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: slide, stretch, jump, tomato, hollow
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .85
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: all five again, with the question
10. Facts: PASS: MDN transition; measured in Chromium 30 Dec
11. Post data: PASS: captions.json showreel-163-tabbars, channel web, postOn 2027-01-01 12:00; trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: builder opened twelve frames and the cover of the stored film, 30 Dec; 30 of 30 words heard, -14.0 LUFS, true peak -2.7 dBTP; coordinator passed the frames; sound not heard by anyone
16. Continuity: PASS: the same four dishes from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every move has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
PREFLIGHT-ALL: PASS 3a2ec2cd (showreel-163-tabbars, 18 s)

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 158 px at 1080 wide, 2.0x the median word (67 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.09
- LAB ticks: 0.21 high-band ticks a second against 2.37 picture actions a second; 21 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -35 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -3.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +12.2 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 206 deg, saturation 46 %))
- OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -35 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 21 % of actions have a hit, 0.21 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 3a2ec2cd voice 987360f2415d (showreel-163-tabbars; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T08:33Z, 75 s)
UI CLEAN: FAIL HEAVY 5 of 5 hero UI texts at 700+
SCRIPT CLEAR: PASS (showreel-163-tabbars; 2026-12-30T08:32Z)
HERO IDLE: PASS (showreel-163-tabbars; 2026-12-30T08:33Z)
HERO ACTS: PASS (showreel-163-tabbars; 2026-12-30T08:33Z)
WATCHED: OK (builder, 30 Dec): stills of the draft and twelve frames of the finished film; sound checked by meters only, nobody has listened to it
