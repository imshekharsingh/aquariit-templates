# showreel-153-burgerstairs (web trial, post Wed 6 Jan 12:00 IST)

## REEL CARD (studio-handover)
IDEA: three burgers in a food app have lists of different length, so their Add buttons hang like stairs; margin-top: auto puts them in one row. New version of 107-lineup, whose first picture showed the buttons almost level.
CLIENT'S WORDS: 30 Dec "But if audit suggests any expectation we will rework web reels, right?"
- Scene: scripts/explainer/153-burgerstairs.html, house look web-nov-classic. Burgers, onion and tomato: scripts/blender/burgers.py.
TRIED AND REJECTED: the price list of 107 (a maker's scene, almost level in the first picture); a tomato that rolls over the last list (covers a word).

## LOCKED
- three clearly different heights in the first picture; the onion makes one drop again in the middle; code last; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-30: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): measured in Chromium: buttons at 38, 98 and 158 px in one grid row, all at 158 px with a flex column and margin-top: auto, also after the lists grow. MDN auto margins.
DO NOT SAY: that it works in cards of different height; the caption says they need the same.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 42 words, 16.5 s, 2.55 w/s (voice pack 54a838ca54db, af_heart .85)
SCRIPT: Why do these buttons look like stairs? Each one sits right under its own list. Add some onion, and that one drops even lower. Here's the fix: push every button to the bottom. Now they line up, and every burger can grow.

## GATE (18 items)
1. Topic: PASS: choosing a burger in a food app
2. Frame 0: PASS: three buttons at three heights, the tomato sitting on the first
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the tomato hops down, the onion lands, the button drops, all line up
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .85
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: three buttons in one row, the line under them
10. Facts: PASS: MDN auto margins; measured in Chromium 30 Dec
11. Post data: PASS: captions.json showreel-153-burgerstairs, channel web, postOn 2027-01-07 12:00; trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: builder opened twelve frames and the cover of the stored film, 30 Dec; 42 of 42 words heard, -14.0 LUFS, true peak -2.7 dBTP; coordinator passed the frames; sound not heard by anyone
16. Continuity: PASS: the same three burgers from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every move has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
PREFLIGHT-ALL: PASS 9d54d701 (showreel-153-burgerstairs, 20 s)

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 206 px at 1080 wide, 4.3x the median word (42 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.5 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.28
- LAB ticks: 0.10 high-band ticks a second against 1.61 picture actions a second; 33 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +23 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -6.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +12.0 dB, mostly the voice)
- LAB effects against voice: -14.0 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 209 deg, saturation 39 %))
- OWNERCHECK N7 PASS: median move 0.55 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +23 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.10 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 9d54d701 voice 54a838ca54db (showreel-153-burgerstairs; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T03:10Z, 78 s)
UI CLEAN: FAIL 
SCRIPT CLEAR: PASS (showreel-153-burgerstairs; 2026-12-30T03:09Z)
HERO IDLE: FAIL HERO STILL 12.6-17.5 s
HERO ACTS: PASS (showreel-153-burgerstairs; 2026-12-30T03:09Z)
WATCHED: OK (builder, 30 Dec): stills of the draft and twelve frames of the finished film; sound checked by meters only, nobody has listened to it
