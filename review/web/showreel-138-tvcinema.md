# showreel-138-tvcinema (main web reel Nº 92, post Sun 3 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a TV menu feels like cinema when the picked film grows, the others go dark and the screen takes the film's colours.
CLIENT'S WORDS: 28 Dec 20:27 IST "Approval will be provided, let's work on real things those make a difference."
- Scene: scripts/explainer/138-tvcinema.html, one real object, modelled and lit in 3D (scripts/blender/webobjects.py), standing still; its screen is live. Built by /mnt/project-files/web-send/build (gen.py).
TRIED AND REJECTED: four small films (too small on a phone); a row that makes room for the big one (CSS scale doesn't do that).

## LOCKED
- the object and camera never move; three small motions; real recorded sounds, no music
- the words only describe what the picture shows; the posters are our own pictures with invented names

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-28: studio decides (design/posting-plan.md 1; coordinator passed the look 28 Dec 20:39 IST); the client approves the finished reel in the app

## SCOUT
SCOUT (28 Dec): Android Developers, Focus system for TV: the focused element is scaled up. The three rules ran in Chromium on 29 Dec (scale 1.3, others .3, fade .8s).
DO NOT SAY: that every TV app does this; no names of real apps or films.
SCOUT: DONE 28 Dec

## SCRIPT
SCRIPT: TIMED 28 Dec 50 words, 18.92 s, 2.64 w/s (local voice, same model and settings as the cloud)
SCRIPT: Why do good TV menus feel like cinema? One: the film you pick grows, so you never lose your place. Two: the others go dark, like the lights before a film. Three: the screen takes its colours, and so does your room. Send these to whoever builds your TV app.

## GATE (18 items)
1. Topic: PASS: everybody picks a film on a TV; growth study 29 Dec: three things worth copying are what gets sent
2. Frame 0: PASS: a TV in a dark room, one film big and bright, its colour on the cabinet
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the picked film grows, the others go dark, the colours fill the screen and the room
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart 0.88
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: "Three small motions: grow, go dark, take the colour"; the voice says to send them to whoever builds your TV app
10. Facts: PASS: Android Developers, TV focus system; MDN :focus, :not()
11. Post data: PASS: captions.json showreel-138-tvcinema, channel web, postOn 2027-01-03 14:00, hidden true until the finish render; series Nº 92
12. Review file: PASS: this file
13. After the render: pending: not rendered yet
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same object from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (setup)

STILLS CHECK: APPROVED (builder, 28 Dec): 24 stills across the reel opened

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 84 px at 1080 wide, 1.6x the median word (58 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.6 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.49
- LAB ticks: 0.43 high-band ticks a second against 2.40 picture actions a second; 24 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -10 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -15.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads -6.4 dB, mostly the voice)
- LAB effects against voice: -18.6 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -37 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 260 deg, saturation 14 %))
- OWNERCHECK N7 PASS: median move 0.30 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -10 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 24 % of actions have a hit, 0.43 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 8eb12e36 voice b2b8afd8cb1e (showreel-138-tvcinema; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T05:44Z, 112 s)
UI CLEAN: PASS (showreel-138-tvcinema; 2026-12-29T05:42Z)
SCRIPT CLEAR: PASS (showreel-138-tvcinema; 2026-12-29T05:42Z)
HERO IDLE: FAIL HERO STILL 5.7-15.5 s
HERO ACTS: FAIL HERO ACTS 59 %; HERO STANDS 6.8-9.8 s
