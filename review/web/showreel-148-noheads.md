# showreel-148-noheads (web trial, post Mon 4 Jan 12:00 IST)

## REEL CARD (studio-handover)
IDEA: a photo app keeps only the middle of a tall family photo, so everyone loses their head; object-position: top keeps the top. Our own idea; it replaces the share menu, whose first picture showed no fault.
CLIENT'S WORDS: 29 Dec "This analysis comes from Muse so shall we target trials based on what it suggests"; "Let's start with this trial starting tomorrow"
- Scene: scripts/explainer/148-noheads.html, house look web-nov-classic. People, dog and arms: scripts/blender/familyphoto.py.
TRIED AND REJECTED: the share menu that misses your people (three first pictures, none shows a fault without the title); a crop exactly at the collars (reads as bodies without heads, coordinator).

## LOCKED
- the smiles stay visible at the top edge in the first picture; the crop is the true one for a 468 x 624 photo in a 468 x 300 box; code last; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-30: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): measured in Chromium with the film's own photo: object-fit: cover shows the middle, object-position: top the first 300 rows. MDN object-position, initial value 50% 50%.
DO NOT SAY: that every photo needs top; the caption gives numbers for a face lower down.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 44 words, 16.9 s, 2.60 w/s (voice pack 324240b59ad0, af_heart .85)
SCRIPT: Where did everyone's heads go? The app wants a wide photo, so it keeps the middle and cuts the rest. The heads are still there, just outside. Here's the fix: tell it to keep the top. Now everyone is back, even half the dog.

## GATE (18 items)
1. Topic: PASS: a family photo in a photo app
2. Frame 0: PASS: three people cut off above the smile, the dog in full view
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the dog looks around, the whole photo appears, the frame moves to the top
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .85
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: three faces and half a dog, the line beside them
10. Facts: PASS: MDN object-position; measured in Chromium 30 Dec
11. Post data: PASS: captions.json showreel-148-noheads, channel web, postOn 2027-01-04 12:00; trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: builder opened twelve frames and the cover of the stored film, 30 Dec; 44 of 44 words heard, -13.9 LUFS, true peak -2.6 dBTP; coordinator passed the frames; sound not heard by anyone
16. Continuity: PASS: the same photo from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every move has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
PREFLIGHT-ALL: PASS aeeaf38a (showreel-148-noheads, 23 s)

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 148 px at 1080 wide, 2.6x the median word (58 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.2 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.21
- LAB ticks: 0.15 high-band ticks a second against 0.96 picture actions a second; 21 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -35 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -7.3 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +12.7 dB, mostly the voice)
- LAB effects against voice: -2.7 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -37 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 218 deg, saturation 27 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -35 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 21 % of actions have a hit, 0.15 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS aeeaf38a voice 324240b59ad0 (showreel-148-noheads; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T02:13Z, 87 s)
UI CLEAN: FAIL 
SCRIPT CLEAR: PASS (showreel-148-noheads; 2026-12-30T02:12Z)
HERO IDLE: PASS (showreel-148-noheads; 2026-12-30T02:12Z)
HERO ACTS: PASS (showreel-148-noheads; 2026-12-30T02:12Z)
WATCHED: OK (builder, 30 Dec): stills of the draft and twelve frames of the finished film; sound checked by meters only, nobody has listened to it
