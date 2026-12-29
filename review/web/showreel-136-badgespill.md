# showreel-136-badgespill (web trial, previous style, post Fri 1 Jan 12:00 IST)

## REEL CARD (studio-handover)
IDEA: 128 spills out of a red number badge because its width is fixed; min-width lets it grow, padding gives room, a big radius keeps the ends round.
CLIENT'S WORDS: 20 Dec "use web trial reels to upload as new experiments so that we learn what works best for us, not just pickup the old reels from our channel"
- Scene: scripts/explainer/136-badgespill.html, house look web-nov-classic. Experiment one-part, second film (open-items 95). Bell: scripts/blender/bellstill.py.
TRIED AND REJECTED: a first frame with 42, which almost fits (coordinator 29 Dec: the fault must be there before the title is read); one fix landing at once (three small changes show what each line does, and give three things to copy).

## LOCKED
- one big part from start to end; every badge width is measured from the real CSS; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-29: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (29 Dec): measured in Chromium, Inter bold 14 px, 20 px high, border-box: 128 is 24.0 px of text. width 20px = 20 px circle, text over both sides; min-width 20px = 24.0 px oval; plus padding 0 5px = 34.0 px oval; plus border-radius 99px = pill. 9 stays 20.0 px in all four.
DO NOT SAY: one line, or that 50% is always wrong (it is right on a square box).
SCOUT: DONE 29 Dec

## SCRIPT
SCRIPT: TIMED 29 Dec 51 words, 22.19 s, 2.30 w/s (voice pack f7088c12e6c5, af_heart .88)
SCRIPT: Why does 128 spill out of your badge? The circle's width is fixed, so a long number can't fit. Here's the fix: use min-width, and it grows. Add padding, and the number has room. Make the radius huge, and the ends stay round. Now 9 stays a circle, and 128 fits.

## GATE (18 items)
1. Topic: PASS: a counter badge, in most apps and shops
2. Frame 0: PASS: a very large red badge on a bell; 128 already spills over its edge
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: one part, one fault, then three changes one at a time
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .88
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: 9 is a circle, 128 is a pill, the three lines beside it
10. Facts: PASS: MDN min-width and border-radius; every width measured in Chromium 29 Dec
11. Post data: PASS: captions.json showreel-136-badgespill, channel web, postOn 2027-01-01 12:00; trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: builder looked at the finished film 8 pictures a second plus three full-size frames, 29 Dec; same voice as the draft, -14.0 LUFS, true peak -2.8 dBTP; coordinator passed the frames 14:56 IST; sound not heard by anyone
16. Continuity: PASS: the same badge from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every number and change has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 29 Dec): a still every second opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 142 px at 1080 wide, 2.0x the median word (64 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.6 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.52
- LAB ticks: 0.34 high-band ticks a second against 1.13 picture actions a second; 62 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -20 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -12.6 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.1 dB, mostly the voice)
- LAB effects against voice: -5.8 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 270 deg, saturation 8 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -20 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 62 % of actions have a hit, 0.34 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 1fff3a84 voice f7088c12e6c5 (showreel-136-badgespill; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T05:43Z, 118 s)
UI CLEAN: PASS (showreel-136-badgespill; 2026-12-29T05:42Z)
SCRIPT CLEAR: FAIL REPEAT
HERO IDLE: FAIL HERO STILL 12.9-17.1 s
HERO ACTS: PASS (showreel-136-badgespill; 2026-12-29T05:42Z)

WATCHED: OK (builder, 29 Dec): every second of the draft with the real voice at phone size, and every moving moment frame by frame; sound checked by meters only, nobody has listened to it
