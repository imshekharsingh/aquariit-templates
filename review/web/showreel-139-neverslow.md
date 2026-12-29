# showreel-139-neverslow (main web reel Nº 97, post Fri 8 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: an app never feels slow when every second of the wait shows something: the button fills, the places are held, the photo sharpens.
CLIENT'S WORDS: 28 Dec 20:27 IST "Approval will be provided, let's work on real things those make a difference."
- Scene: scripts/explainer/139-neverslow.html, one real object, modelled and lit in 3D (scripts/blender/objectset.py), standing still; its screen is live. Built by /mnt/project-files/web-106-113/three-things/build (gen.py).
TRIED AND REJECTED: a spinner beside each motion (a second object for the eye); one long search explained while it runs (nothing would rest).

## LOCKED
- the object and camera never move; three small motions; real recorded sounds, no music
- the photo's place stays grey until the third part, so there is a reason to stay; the photos are our own pictures

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-29: studio decides (design/posting-plan.md 1; coordinator passed the opening pictures 29 Dec 11:00 IST); the client approves the finished reel in the app

## SCOUT
SCOUT (29 Dec): all three rules ran in Chromium 159 on 29 Dec: a scaled fill, p:empty with min-height 1lh keeps its 24 px, blur through filter. MDN :empty, lh, blur().
DO NOT SAY: that it makes the app faster, or a number for how much shorter it feels.
SCOUT: DONE 29 Dec

## SCRIPT
SCRIPT: TIMED 29 Dec 50 words, 19.39 s, 2.58 w/s (local voice, same model and settings as the cloud)
SCRIPT: Why do good apps never feel slow? One: the button fills while it works, so you know it heard you. Two: grey shapes hold every place, so nothing jumps. Three: the photo starts as its own colours, then it sharpens. Send these to whoever built the app you wait for.

## GATE (18 items)
1. Topic: PASS: our waiting film of 10 Nov had 41 saves and 9 sends per 1,000; three things worth copying are what gets sent
2. Frame 0: PASS: a finished recipe; within 2.5 s a whole search runs at real speed
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the button fills, grey shapes hold the places, the photo sharpens
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart 0.88
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: "Three small motions: fill, hold, sharpen"; the voice says to send them to whoever built the app you wait for
10. Facts: PASS: MDN; run in Chromium 159
11. Post data: PASS: captions.json showreel-139-neverslow, channel web, postOn 2027-01-08 14:00, hidden true until the finish render; series Nº 97
12. Review file: PASS: this file
13. After the render: pending: not rendered yet
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same object from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (setup)

STILLS CHECK: APPROVED (builder, 29 Dec): 24 stills across the reel opened

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 128 px at 1080 wide, 2.3x the median word (58 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.4 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.38
- LAB ticks: 0.33 high-band ticks a second against 2.21 picture actions a second; 18 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +22 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -5.7 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +8.7 dB, mostly the voice)
- LAB effects against voice: -3.6 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 225 deg, saturation 17 %))
- OWNERCHECK N7 PASS: median move 0.30 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +22 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 18 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 6b6da915 voice 4c9a3c95bda7 (showreel-139-neverslow; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T06:01Z, 103 s)
UI CLEAN: FAIL FONTS 2 UI faces in the hero cards (bricolage grotesque, inter); HEAVY 3 of 5 hero UI texts at 700+; EDGES #dev pieces start 41 / 46 / 659 px in; EDGES #dev pieces start 38 / 46 px in
SCRIPT CLEAR: PASS (showreel-139-neverslow; 2026-12-29T06:00Z)
HERO IDLE: FAIL HERO STILL 4.2-8.6 s; HERO STILL 9.7-17.3 s
HERO ACTS: PASS (showreel-139-neverslow; 2026-12-29T06:00Z)
