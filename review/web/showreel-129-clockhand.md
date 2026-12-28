# showreel-129-clockhand (web trial, previous style, post Sat 2 Jan 12:00 IST)

## REEL CARD (studio-handover)
IDEA: a clock hand swings all the way back at twelve because the count starts again at 0 (330deg to 0deg); keep counting and twelve is one more step (360deg).
CLIENT'S WORDS: 20 Dec "use web trial reels to upload as new experiments so that we learn what works best for us, not just pickup the old reels from our channel"
- Scene: scripts/explainer/129-clockhand.html, house look web-nov-classic, amber accent. Experiment one-part (design/experiments.md, open-items 95).
TRIED AND REJECTED: the question lit word by word (coordinator 28 Dec: still grey at .6 s; the whole question is at full strength from frame 0); a swing every 2.3 s on a fixed beat (it swung back once more as the voice said "now"); every swing now sits on a word.

## LOCKED
- one big part from start to end; the hand follows the real CSS numbers; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-28: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (28 Dec): measured in Chromium, a transition on rotate: 330deg to 0deg passes 247.5, 165, 82.5 (backwards); 330deg to 360deg passes 337.5, 345, 352.5 (one step on).
DO NOT SAY: that rotate cannot pass 360, or that the browser picks the longer way: it goes from one number to the other.
SCOUT: DONE 28 Dec

## SCRIPT
SCRIPT: TIMED 28 Dec 49 words, 19.55 s, 2.5 w/s (voice pack ca2be719026b, af_heart .88)
SCRIPT: Why does your clock hand swing backwards? At twelve, the count starts again at zero. So the browser turns the hand all the way back. Here's the fix: never start again, just keep counting. Now twelve is one more step, and the hand moves on. Works on clocks, dials and arrows.

## GATE (18 items)
1. Topic: PASS: a fault people can see on any animated clock or dial
2. Frame 0: PASS: a very large clock, its hand next to twelve; it swings back at .3 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: one part, one move, repeated until the rule is in
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .88
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: keep counting, the hand moves on
10. Facts: PASS: MDN rotate; both transitions measured in Chromium 28 Dec
11. Post data: PASS: captions.json showreel-129-clockhand, channel web, postOn 2027-01-02 12:00; trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: run 52233051480, -13.9 LUFS, true peak -2.8 dBTP, every word heard; promoted to v/showreel-129-clockhand.mp4
16. Continuity: PASS: the same clock from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every swing has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 28 Dec): 48 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-28, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 114 px at 1080 wide, 1.5x the median word (66 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.6 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.11
- LAB ticks: 0.05 high-band ticks a second against 1.83 picture actions a second; 10 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -11 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -12.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +10.1 dB, mostly the voice)
- LAB effects against voice: -1.8 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 260 deg, saturation 20 %))
- OWNERCHECK N7 PASS: median move 0.38 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -11 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 10 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 77b9395c voice ca2be719026b (showreel-129-clockhand; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-28T05:37Z, 111 s)
UI CLEAN: PASS (showreel-129-clockhand; 2026-12-28T05:36Z)
SCRIPT CLEAR: PASS (showreel-129-clockhand; 2026-12-28T05:36Z)
HERO IDLE: PASS (showreel-129-clockhand; 2026-12-28T05:36Z)
HERO ACTS: FAIL HERO STANDS 18.3-21.0 s
