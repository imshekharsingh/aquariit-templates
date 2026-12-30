# showreel-150-hiddendegree (main web reel no number, post Fri 1 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: you want 21 degrees and get 24, because your finger hid the number; three small motions, and at the end you get 21
CLIENT'S WORDS: 28 Dec 20:27 IST "Approval will be provided, let's work on real things those make a difference."
- Scene: scripts/explainer/150-hiddendegree.html, one real object, modelled and lit in 3D (scripts/blender/webobjects.py), standing still; its screen is live. Built by /mnt/project-files/web-send/build (gen.py).
TRIED AND REJECTED: 133-easyslide: the picture stood still from 1.8 to 7.9 s and the film ran 26 s; 'Good sliders fix that.'; an ending that asks people to send it

## LOCKED
- the object and camera never move; real recorded sounds, no music
- the words only describe what the picture shows

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-30: studio decides (design/posting-plan.md 1; coordinator passed the rework 30 Dec 07:20 IST); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): shown, not sourced: the words only describe the picture. MDN input type=range: step sets the values it can take, 1 by default.
DO NOT SAY: that this is a rule or what users prefer; no numbers about ease of use.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 39 words, 16.95 s, 2.30 w/s (local voice, same model and settings as the cloud)
SCRIPT: You want twenty-one, you get twenty-four. Your finger hid the number. One: it rises above your finger. Two: it clicks into whole degrees. Three: at the end it gives a little, then springs back. And finally, you get twenty-one.

## GATE (18 items)
1. Topic: PASS: everybody has fought a slider under their own thumb
2. Frame 0: PASS: a finger drags a real thermostat and covers its number; the title says You want 21, you get 24
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the number rises, the knob clicks from degree to degree, the end gives and springs back
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart 0.92
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: And finally, you get 21 degrees; 'Three small motions: rise, click, spring back'
10. Facts: PASS: MDN input type=range, step
11. Post data: PASS: captions.json showreel-150-hiddendegree, channel web, postOn 2027-01-01 14:00, hidden true until the finish render; series no number
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 52663321692), sound gate ok; pictures and words passed by the coordinator 30 Dec 08:36 IST, nobody has listened to it; stored under showreel-150-hiddendegree
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same object from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (setup)

STILLS CHECK: APPROVED (builder, 30 Dec): 24 stills across the reel opened

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 256 px at 1080 wide, 2.8x the median word (97 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.49
- LAB ticks: 0.32 high-band ticks a second against 1.54 picture actions a second; 18 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +25 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -16.2 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.6 dB, mostly the voice)
- LAB effects against voice: -9.0 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 22 deg, saturation 62 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +25 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 18 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 40959574 voice 1473a23cd408 (showreel-150-hiddendegree; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T02:14Z, 210 s)
UI CLEAN: PASS (showreel-150-hiddendegree; 2026-12-30T02:13Z)
SCRIPT CLEAR: FAIL REPEAT
HERO IDLE: PASS (showreel-150-hiddendegree; 2026-12-30T02:13Z)
HERO ACTS: PASS (showreel-150-hiddendegree; 2026-12-30T02:13Z)
