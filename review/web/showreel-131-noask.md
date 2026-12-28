# showreel-131-noask (main web reel Nº 91, post Sat 2 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: asking "Are you sure?" too often teaches people to press Yes; let them delete at once and offer undo, shown with three small motions.
CLIENT'S WORDS: 28 Dec 20:27 IST "Approval will be provided, let's work on real things those make a difference."
- Scene: scripts/explainer/131-noask.html, one real object, modelled and lit in 3D (scripts/blender/webobjects.py), standing still; its screen is live. Built by /mnt/project-files/web-send/build (gen.py).
TRIED AND REJECTED: the camera cut off on one side only (looked like a mistake).

## LOCKED
- the object and camera never move; three small motions; real recorded sounds, no music
- "Can't be undone? Then ask." stays: it makes the advice honest; the tapping is over by 4 s

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-28: studio decides (design/posting-plan.md 1; coordinator passed the look 28 Dec 20:39 IST); the client approves the finished reel in the app

## SCOUT
SCOUT (28 Dec): Nielsen Norman Group, Confirmation Dialogs: warn people too often and they stop paying attention and press Yes without further thinking; offer undo. The curves drawn are the ones in the caption.
DO NOT SAY: that a popup is always wrong (payments and anything that can't be undone still ask), or that five seconds suits everyone (the caption says to pause it and give longer).
SCOUT: DONE 28 Dec

## SCRIPT
SCRIPT: TIMED 28 Dec 46 words, 18.72 s, 2.46 w/s (local voice, same model and settings as the cloud)
SCRIPT: Why do good apps skip; are you sure? Because we tap yes without reading. One: the photo shrinks, so you see what went. Two: a line gives you five seconds. Three: undo puts it back in the same place. Send this to whoever added that question.

## GATE (18 items)
1. Topic: PASS: everybody has tapped Yes without reading; builders argue about this popup
2. Frame 0: PASS: the popup "Are you sure?" stands on the back of a camera and a finger is about to tap Yes
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: photos go one by one under the popup; then one photo shrinks, a line runs down, undo brings it back to the same spot
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart 0.88
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: "Can't be undone? Then ask. For everything else, undo."; the voice says to send it to whoever added that question
10. Facts: PASS: NN/g confirmation-dialog article read 28 Dec; MDN scale
11. Post data: PASS: captions.json showreel-131-noask, channel web, postOn 2027-01-02 14:00, shown once stored; series Nº 91
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 52330738089, about 7 minutes), sound gate -14.0 LUFS, 46 words of 46 heard; every frame compared with a clean capture; coordinator passed the finished film in frames 21:38 IST; promoted to v/showreel-131-noask.mp4 at 21:47 IST
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same object from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (setup)

STILLS CHECK: APPROVED (builder, 28 Dec): 24 stills across the reel opened

## LAB lines (2026-12-28, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 246 px at 1080 wide, 3.4x the median word (72 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.0 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.38
- LAB ticks: 0.34 high-band ticks a second against 1.76 picture actions a second; 19 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +7 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -15.4 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +12.8 dB, mostly the voice)
- LAB effects against voice: -2.3 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 330 deg, saturation 17 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +7 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 19 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS dae31e86 voice d6f071c1c84a (showreel-131-noask; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-28T15:41Z, 197 s)
UI CLEAN: FAIL HEAVY 3 of 4 hero UI texts at 700+
SCRIPT CLEAR: PASS (showreel-131-noask; 2026-12-28T15:40Z)
HERO IDLE: FAIL HERO STILL 14.7-18.7 s
HERO ACTS: FAIL HERO ACTS 72 %
