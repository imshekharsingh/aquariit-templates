# showreel-165-firstkeys (main web reel no number, post Fri 8 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: on the first iPhone a thumb could hit the G and still write an H: after a T the software expected an H and gave it a larger area, while the key looked the same. The same idea makes a small X easy to close.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/165-firstkeys.html; the phone and the train window are pictures from scripts/blender/trainkeys.py; keys, message, thumb, lamps and the notice are drawn by the scene.
TRIED AND REJECTED: a far camera (small keys, dark picture, nobody saw the wrong key); typing the word correctly in the first two seconds; "it still wrote H" (says it always happened).

## LOCKED
- the red G and the orange h stand in the first second

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (31 Dec): CNBC, 26 June 2017, Scott Forstall: the button kept its size to the eye while its hit region grew. WCAG 2.2 target size (enhanced): 44 by 44 CSS px. The two CSS rules ran in Chromium 159: drawn 20 px, 44 px react.
DO NOT SAY: that today's phones do it, that it always wrote the H, that the drawn area has its real size (the caption says it is drawn larger); no Apple logo, no copy of its keyboard.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 45 words, 16.9 s, 2.66 w/s (af_heart .87)
SCRIPT: The first iPhone's keyboard had a secret. Hit G or J: it could still write H. After a T, it expected H; so H caught taps next door. Yet the key itself looked unchanged. Do that on your page: small button, big place to tap.

## GATE (18 items)
1. Topic: PASS: everybody misses keys with a thumb; the story has not been told here (checked against the posted films, 31 Dec); the button fix alone ran as 28-thumb and 59-label
2. Frame 0: PASS: a thumb on the G, the G marked red, the message waits for its next letter
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the h flies from the G into the message, again from the J, the hidden area grows and catches two taps, one more try, the camera steps back, the X is missed and then closed
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: a small button with a big place to tap
10. Facts: PASS: CNBC 2017 (Forstall), WCAG 2.2 target size, code run in Chromium
11. Post data: PASS: captions.json showreel-165-firstkeys, channel web, postOn 2027-01-08 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: pending
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one phone in one train from 0 to the end; the keyboard comes back for the last picture
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec): 18 stills across the reel opened
PREFLIGHT-ALL: PASS d8999ea9 (showreel-165-firstkeys, 31 s)

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 238 px at 1080 wide, 3.3x the median word (62 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.5 s - inside the rule (1.5 s); references about 2.3 s; still share 0.05
- LAB ticks: 0.46 high-band ticks a second against 6.14 picture actions a second; 12 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +5 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -16.5 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.8 dB, mostly the voice)
- LAB effects against voice: -5.5 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 226 deg, saturation 27 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +5 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 12 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS d8999ea9 voice 4900301a4c76 (showreel-165-firstkeys; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T21:28Z, 251 s)
UI CLEAN: FAIL RIM #msg edge 4 px at 1080; COVERED 3 text(s) of #dev ("See other trains", ".close
SCRIPT CLEAR: PASS (showreel-165-firstkeys; 2026-12-30T21:26Z)
HERO IDLE: PASS (showreel-165-firstkeys; 2026-12-30T21:26Z)
HERO ACTS: FAIL HERO ACTS 34 %; HERO STANDS 0.0-11.8 s
