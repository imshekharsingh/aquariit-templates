# showreel-161-toastgone (main web reel no number, post Wed 13 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: designers call the small message in an app a toast. Here it is one: "214 photos deleted, Undo" drops back into the toaster just before the finger arrives, and comes up burnt. Without the timer it stays, and the photos fly back.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/161-toastgone.html; toaster, lever, bread and burnt bread are pictures from scripts/blender/toastnote.py; words, glow, smoke and photos are drawn by the scene.
TRIED AND REJECTED: the label "In every app" (not true); a finger that lay on Undo before the bread had gone (looked like a tap that failed).

## LOCKED
- the bread is always gone before the finger touches it, until the fix; recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): W3C WCAG 2.2.1 Timing adjustable: people must be able to turn off, adjust or extend a time limit set by the content.
DO NOT SAY: that every app does it, or that deleted photos are always gone (many photo apps keep a bin for weeks, the caption says so).
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 39 words, 14.8 s, 2.64 w/s (af_heart .87)
SCRIPT: Why does Undo vanish before you can tap it? The message pops up, it drops back down, and your photos are toast. Here's the fix: take the timer away. Now it waits for you, and every photo comes back.

## GATE (18 items)
1. Topic: PASS: an Undo that is gone too soon, met by almost everybody; not told before (checked against the posted films, 30 Dec)
2. Frame 0: PASS: the message with Undo on a slice of toast
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the toast drops twice, pops up, drops, comes up burnt, the timer is struck out, the tap reaches Undo, photos fly out
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: take the timer away
10. Facts: PASS: WCAG 2.2.1
11. Post data: PASS: captions.json showreel-161-toastgone, channel web, postOn 2027-01-13 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: PASS: run 52719166564: 39 of 39 words heard, -14.0 LUFS, true peak -3.0; pictures and words looked through (every-second sheet, four full frames, every frame against a clean copy; coordinator 30 Dec 15:25 IST)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same toaster from 0 to the end; a fresh slice comes with the fix
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec): 18 stills across the reel opened

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 80 px at 1080 wide, 1.4x the median word (64 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.27
- LAB ticks: 0.30 high-band ticks a second against 2.32 picture actions a second; 40 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +10 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.8 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +11.6 dB, mostly the voice)
- LAB effects against voice: +0.1 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 228 deg, saturation 24 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +10 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 40 % of actions have a hit, 0.30 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 4d27d80a voice 6c0cbe3bcbee (showreel-161-toastgone; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T05:57Z, 104 s)
UI CLEAN: PASS (showreel-161-toastgone; 2026-12-30T05:56Z)
SCRIPT CLEAR: PASS (showreel-161-toastgone; 2026-12-30T05:56Z)
HERO IDLE: PASS (showreel-161-toastgone; 2026-12-30T05:56Z)
HERO ACTS: PASS (showreel-161-toastgone; 2026-12-30T05:56Z)
