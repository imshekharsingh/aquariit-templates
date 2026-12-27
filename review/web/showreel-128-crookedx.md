# showreel-128-crookedx (web trial, previous style, post Thu 31 Dec 12:00 IST)

## REEL CARD (studio-handover)
IDEA: a menu button's X is lopsided because rotate comes before translateY; the turned line slides diagonally. Swap the two and it is centred.
CLIENT'S WORDS: 20 Dec "use web trial reels to upload as new experiments so that we learn what works best for us, not just pickup the old reels from our channel"
- Scene: scripts/explainer/128-crookedx.html, house look web-nov-classic, amber accent.
TRIED AND REJECTED: the slide only on "diagonally" (the voice says "then slides" 3 s earlier); now it slides on the word and again with its path.

## LOCKED
- the November look; the icon is real CSS (26 x 3 px lines, 8 px apart, drawn 6 times larger); real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-26: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (27 Dec): measured in Chromium, lines 26 x 3 px, 8 px apart: rotate then translateY = both lines end 5.66 px left, one 2.34 px above and one 2.34 px below the middle; translateY then rotate = 0 px off on both.
DO NOT SAY: that the lines miss each other (they still cross), or that they turn round the wrong centre.
SCOUT: DONE 27 Dec

## SCRIPT
SCRIPT: TIMED 27 Dec 50 words, 20.79 s, 2.4 w/s (voice pack 7b831edddaf1, af_heart .88)
SCRIPT: Why is the X on your menu button crooked? Each line turns first, then slides. But a turned line slides diagonally, so it lands off to the left. Here's the fix: swap the two. Now each line slides first, then turns, and they cross in the middle. Works on menus, arrows and badges.

## GATE (18 items)
1. Topic: PASS: a fault people see on real menu buttons
2. Frame 0: PASS: the crooked X is on screen, very large
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the lines turn and slide one move at a time
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .88
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: swap the two, 0 px off
10. Facts: PASS: MDN transform (functions are combined from left to right); both cases measured in Chromium 27 Dec: 5.66 px left, then 0
11. Post data: PASS: captions.json showreel-128-crookedx, channel web, postOn 2026-12-31 12:00, hidden true until the final passes; trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: run 52066848370, -14.0 LUFS, true peak -3.0 dBTP, 53 of 53 words heard; promoted to v/showreel-128-crookedx.mp4
14. Cuts: PASS: none, one card
16. Continuity: PASS: the same button from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every tap and slide has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 27 Dec): 23 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

LOCAL DRAFT: PASS abb9a158 voice 7b831edddaf1 (showreel-128-crookedx; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-27T06:07Z, 108 s)
UI CLEAN: PASS (showreel-128-crookedx; 2026-12-27T06:06Z)
SCRIPT CLEAR: FAIL REPEAT
HERO IDLE: PASS (showreel-128-crookedx; 2026-12-27T06:06Z)
HERO ACTS: PASS (showreel-128-crookedx; 2026-12-27T06:06Z)

## LAB lines (2026-12-27, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 134 px at 1080 wide, 1.8x the median word (39 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.2 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.33
- LAB ticks: 0.26 high-band ticks a second against 2.69 picture actions a second; 14 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +9 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -12.4 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.8 dB, mostly the voice)
- LAB effects against voice: -20.7 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 0 deg, saturation 11 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +9 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 14 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
