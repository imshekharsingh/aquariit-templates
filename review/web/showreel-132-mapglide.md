# showreel-132-mapglide (main web reel Nº 96, post Thu 7 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a position arrives in steps; a good map fills the time between, moves closer before a turn and fades in a tunnel.
CLIENT'S WORDS: 28 Dec 20:27 IST "Approval will be provided, let's work on real things those make a difference."
- Scene: scripts/explainer/132-mapglide.html, one real object, modelled and lit in 3D (scripts/blender/webobjects.py), standing still; its screen is live. Built by /mnt/project-files/web-send/build (gen.py).
TRIED AND REJECTED: a dark dashboard with the plate over the air vents.

## LOCKED
- the object and camera never move; three small motions; real recorded sounds, no music
- jumping and gliding stand one above the other on the same road

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
CALM CHECK: exception for this film only (coordinator, 28 and 29 Dec). The client was asked on 29 Dec whether the car driving the whole time is fine and answered "This looks good".
OWNER CHAT CALL 2026-12-28: studio decides (design/posting-plan.md 1; coordinator passed the look 28 Dec 20:39 IST); the client approves the finished reel in the app

## SCOUT
SCOUT (28 Dec): Android Developers, Request location updates: the API updates the app periodically; Mapbox shows a marker moved by interpolating between two points over time. One second is our example.
DO NOT SAY: that every phone sends one position a second, or that driving apps work exactly like this (the caption says the dot runs one step behind).
SCOUT: DONE 28 Dec

## SCRIPT
SCRIPT: TIMED 28 Dec 48 words, 19.62 s, 2.45 w/s (local voice, same model and settings as the cloud)
SCRIPT: Why do good maps feel so smooth? Your position only arrives in steps. One: the dot glides from step to step. Two: the map moves closer before you turn. Three: in a tunnel it fades to dark, it never flashes. Send these to whoever builds your delivery app.

## GATE (18 items)
1. Topic: PASS: everyone uses a map; everyone who builds deliveries or tracking has this dot
2. Frame 0: PASS: a car glides along an orange route on a car screen at dusk
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the dot jumps from step to step above and glides below; the map moves closer; day fades to dark
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart 0.88
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: "Three small motions: glide, move closer, fade"; the voice says to send them to whoever builds your delivery app
10. Facts: PASS: Android and Mapbox pages read 28 Dec
11. Post data: PASS: captions.json showreel-132-mapglide, channel web, postOn 2027-01-07 14:00, hidden true until the finish render; series Nº 96
12. Review file: PASS: this file
13. After the render: pending: not rendered yet
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same object from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (setup)

STILLS CHECK: APPROVED (builder, 28 Dec): 24 stills across the reel opened

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 88 px at 1080 wide, 1.3x the median word (67 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.3 s - inside the rule (1.5 s); references about 2.3 s; still share 0.05
- LAB ticks: 0.56 high-band ticks a second against 4.63 picture actions a second; 10 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +7 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -14.3 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads -4.3 dB, mostly the voice)
- LAB effects against voice: -3.6 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 345 deg, saturation 12 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +7 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 10 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 2abc58ac voice 7050ebdf2168 (showreel-132-mapglide; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T05:52Z, 416 s)
UI CLEAN: PASS (showreel-132-mapglide; 2026-12-29T05:46Z)
SCRIPT CLEAR: PASS (showreel-132-mapglide; 2026-12-29T05:46Z)
HERO IDLE: PASS (showreel-132-mapglide; 2026-12-29T05:47Z)
HERO ACTS: FAIL HERO ACTS 51 %; HERO STANDS 0.0-4.5 s; HERO STANDS 15.8-19.5 s
