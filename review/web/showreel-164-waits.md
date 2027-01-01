# showreel-164-waits (web trial, post Tue 5 Jan 12:00 IST)

## REEL CARD (studio-handover)
IDEA: five waits of the same length, each filled with something you want to see finished; the length is revealed at the end. No fault, no code on screen.
CLIENT'S WORDS: 30 Dec "this is the better research way we should take, so that we understand that we are able to connect with more audiences"; "Muse gets one trial one day, followed by this creator's trial the next day"
- Scene: scripts/explainer/164-waits.html, house look web-nov-classic. Glass, tea, burger layers, cake and cherry: scripts/blender/waitset.py; teapot, moped and cat from our own trials.
TRIED AND REJECTED: telling the same length in the second sentence, running seconds beside each wait, a pin at the panel's edge (coordinator).

## LOCKED
- every wait lasts exactly 2.0 s; the length is told last; the cat comes last; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-30: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): each wait runs on one clock, D = 2 s, from its first to its last step; measured in the finished film. NN/g: a progress indicator for anything over about 1 second.
DO NOT SAY: that one of them is really shorter.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 39 words, 17.1 s, 2.27 w/s (voice pack dcef488d7e6d, af_heart .85)
SCRIPT: Which of these waits feels the shortest? This elephant pours your tea. This one gets its cherries. This one brings the pizza. This one stacks up. And this one just looks at you. They all took exactly two seconds.

## GATE (18 items)
1. Topic: PASS: waiting for a food app
2. Frame 0: PASS: tea pouring, two cherries on, moped driving, burger started, the cat's ears
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: pour, cherries, drive, stack, cat, all five
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .85
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: 2.0 s on all five tiles, with the question
10. Facts: PASS: NN/g progress indicators; own film measured in Chromium 30 Dec
11. Post data: PASS: captions.json showreel-164-waits, channel web, hidden since 1 Jan, no day (placeholder 2027-01-20); trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: builder opened twelve frames and the cover of the stored film, 30 Dec; 39 of 39 words heard, -14.0 LUFS, true peak -2.9 dBTP; coordinator passed the frames; sound not heard by anyone
16. Continuity: PASS: the same five tiles from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every move has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
PREFLIGHT-ALL: PASS 6912798e (showreel-164-waits, 20 s)

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 294 px at 1080 wide, 3.6x the median word (74 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.12
- LAB ticks: 0.23 high-band ticks a second against 1.64 picture actions a second; 56 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +3 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -2.0 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.1 dB, mostly the voice)
- LAB effects against voice: -14.8 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -34 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 205 deg, saturation 35 %))
- OWNERCHECK N7 PASS: median move 0.50 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +3 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 56 % of actions have a hit, 0.23 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 6912798e voice dcef488d7e6d (showreel-164-waits; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T08:56Z, 78 s)
UI CLEAN: FAIL HEAVY 5 of 5 hero UI texts at 700+; EDGES #scr pieces start 24 / 42 / 480 / 498 px in; EDGES #scr pieces start 24 / 42 / 314 / 480 / 498 / 770 px in
SCRIPT CLEAR: PASS (showreel-164-waits; 2026-12-30T08:55Z)
HERO IDLE: PASS (showreel-164-waits; 2026-12-30T08:55Z)
HERO ACTS: PASS (showreel-164-waits; 2026-12-30T08:55Z)
WATCHED: OK (builder, 30 Dec): stills of the draft and twelve frames of the finished film; sound checked by meters only, nobody has listened to it
