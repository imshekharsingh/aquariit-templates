# showreel-154-duckbus (web trial, post Fri 8 Jan 12:00 IST)

## REEL CARD (studio-handover)
IDEA: a popup taller than the phone sits in the middle, so its X hangs out above the screen and you miss your bus; a height limit brings it back. New version of 116-popupx, whose first picture showed the X in full view.
CLIENT'S WORDS: 30 Dec "But if audit suggests any expectation we will rework web reels, right?"
- Scene: scripts/explainer/154-duckbus.html, house look web-nov-classic. Street, bus and duck: scripts/blender/duckbus.py.
TRIED AND REJECTED: the paper popup of 116 (X in full view at the start); the part outside the phone from the first frame (it gives the answer away); a popup still scrolled down before the words about closing it (coordinator).

## LOCKED
- in the first picture a slice of the red X shows above the finger; the popup is back at its top before "Now you can close it"; code last; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-30: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): measured in Chromium at 360 x 640: a centred popup of 841 px has its X at -100 px; with max-height: 80dvh and overflow: auto it is 512 px tall, the X at 64 px, and the rest scrolls. MDN max-height, overflow, viewport units.
DO NOT SAY: that the X stays in place while you scroll; it scrolls with the rest.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 42 words, 16.6 s, 2.54 w/s (voice pack 7eae3fb69c84, af_heart .85)
SCRIPT: Why is this popup impossible to close? It's taller than your phone, so the X is outside. There goes your bus, without you. Here's the fix: limit the height, and it scrolls. Now you can close it, and catch the next bus.

## GATE (18 items)
1. Topic: PASS: checking the bus and a popup is in the way
2. Frame 0: PASS: the popup cut off by the phone, the finger just under the X
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the finger misses, the outside part appears, the bus leaves, the popup shrinks, closes, the next bus comes
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .85
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the bus app says now and the bus is there, the two lines under it
10. Facts: PASS: MDN max-height; measured in Chromium 30 Dec
11. Post data: PASS: captions.json showreel-154-duckbus, channel web, hidden since 1 Jan, no day (placeholder 2027-01-20); trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: builder opened twelve frames and the cover of the stored film, 30 Dec; 42 of 42 words heard, -14.0 LUFS, true peak -2.9 dBTP; coordinator passed the frames; sound not heard by anyone
16. Continuity: PASS: the same phone, popup and street from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every move has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
PREFLIGHT-ALL: PASS 89915b56 (showreel-154-duckbus, 20 s)

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 112 px at 1080 wide, 2.2x the median word (58 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.4 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.19
- LAB ticks: 0.31 high-band ticks a second against 1.39 picture actions a second; 12 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +90 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -8.5 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +15.9 dB, mostly the voice)
- LAB effects against voice: -1.9 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 240 deg, saturation 14 %))
- OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 FAIL: hit offset +90 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 12 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 89915b56 voice 7eae3fb69c84 (showreel-154-duckbus; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T03:42Z, 85 s)
UI CLEAN: FAIL HEAVY 4 of 6 hero UI texts at 700+; MONO b "max-height; SIZES 6 text sizes in the hero UI (42/46/48/54/60/116 px); COVERED 8 text(s) of #gh ("Win a duck", "One lucky winner") sit under another card at rest; SIZES 7 text sizes in the hero UI (36/42/46/48/54/60/116 px)
SCRIPT CLEAR: PASS (showreel-154-duckbus; 2026-12-30T03:41Z)
HERO IDLE: PASS (showreel-154-duckbus; 2026-12-30T03:41Z)
HERO ACTS: PASS (showreel-154-duckbus; 2026-12-30T03:41Z)
WATCHED: OK (builder, 30 Dec): stills of the draft and twelve frames of the finished film; sound checked by meters only, nobody has listened to it
