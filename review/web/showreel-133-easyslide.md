# showreel-133-easyslide (main web reel Nº 90, post Fri 1 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: you want 21 degrees and get 24, because your finger hides the number; good sliders fix that with three small motions
CLIENT'S WORDS: 28 Dec 20:27 IST "Approval will be provided, let's work on real things those make a difference."
- Scene: scripts/explainer/133-easyslide.html, one real object, modelled and lit in 3D (scripts/blender/webobjects.py), standing still; its screen is live. Built by /mnt/project-files/web-send/build (gen.py).
TRIED AND REJECTED: a blue to orange scale (muddy grey in the middle); opening with the good slider (29 Dec: a fresh viewer couldn't tell what was nice about it)

## LOCKED
- the object and camera never move; three small motions; real recorded sounds, no music
- the words only describe what the picture shows

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-28: studio decides (design/posting-plan.md 1; coordinator passed the look 28 Dec 20:39 IST); the client approves the finished reel in the app

## SCOUT
SCOUT (28 Dec): shown, not sourced: the words only describe the picture. MDN input type=range: step sets the values it can take, 1 by default.
DO NOT SAY: that this is a rule or what users prefer; no numbers about ease of use.
SCOUT: DONE 28 Dec

## SCRIPT
SCRIPT: TIMED 28 Dec 59 words, 24.09 s, 2.45 w/s (local voice, same model and settings as the cloud)
SCRIPT: You want twenty-one degrees, and you get twenty-four. Your finger was hiding the number. Good sliders fix that. One: the number rises above your finger, so you can read it. Two: it clicks into whole steps, never in between. Three: at the end it gives a little, then springs back into place. Send these to whoever built your slider.

## GATE (18 items)
1. Topic: PASS: everybody has fought a slider under their own thumb
2. Frame 0: PASS: a finger drags a real thermostat and covers its number; the title says You want 21, you get 24
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the number rises, the knob clicks from degree to degree, the end gives and springs back
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart 0.88
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: "Three small motions: rise, click, spring back"; the voice says to send them to whoever built your slider
10. Facts: PASS: MDN input type=range, step
11. Post data: PASS: captions.json showreel-133-easyslide, channel web, postOn 2027-01-01 14:00, shown once stored; series Nº 90
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 52487159202), 26.0 s, sound gate -14.0 LUFS; every frame compared with a clean capture; coordinator passed the finished film in frames 29 Dec 15:02 IST; stored 29 Dec
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same object from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (setup)

STILLS CHECK: APPROVED (builder, 28 Dec): 24 stills across the reel opened

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 294 px at 1080 wide, 3.4x the median word (95 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.50
- LAB ticks: 0.15 high-band ticks a second against 1.62 picture actions a second; 17 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +77 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -17.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +11.1 dB, mostly the voice)
- LAB effects against voice: -1.8 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 255 deg, saturation 8 %))
- OWNERCHECK N7 WARN: median move 0.28 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 FAIL: hit offset +77 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 FAIL: only 17 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS bb61d0ac voice 1c3fe88ca71c (showreel-133-easyslide; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T07:57Z, 121 s)
UI CLEAN: PASS (showreel-133-easyslide; 2026-12-29T07:56Z)
SCRIPT CLEAR: PASS (showreel-133-easyslide; 2026-12-29T07:56Z)
HERO IDLE: FAIL HERO STILL 3.2-9.2 s
HERO ACTS: FAIL HERO ACTS 72 %; HERO STANDS 4.3-8.3 s
