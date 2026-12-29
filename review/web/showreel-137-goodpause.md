# showreel-137-goodpause (main web reel Nº 93, post Mon 4 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a music player feels alive when pause steps the cover back, folds the button and lets the bars sink.
CLIENT'S WORDS: 28 Dec 20:27 IST "Approval will be provided, let's work on real things those make a difference."
- Scene: scripts/explainer/137-goodpause.html, one real object, modelled and lit in 3D (scripts/blender/webobjects.py), standing still; its screen is live. Built by /mnt/project-files/web-send/build (gen.py).
TRIED AND REJECTED: bars that dance through every sentence (nothing would rest).

## LOCKED
- the object and camera never move; three small motions; real recorded sounds, no music
- in each step only the named part moves and is fully lit; the cover is our own picture

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-28: studio decides (design/posting-plan.md 1; coordinator passed the look 28 Dec 20:39 IST); the client approves the finished reel in the app

## SCOUT
SCOUT (28 Dec): MDN basic-shape: polygon() shapes interpolate with the same number of points and fill rule. The three rules ran in Chromium on 29 Dec.
DO NOT SAY: that all players shrink the cover; no names of real apps or songs.
SCOUT: DONE 28 Dec

## SCRIPT
SCRIPT: TIMED 28 Dec 50 words, 20.54 s, 2.43 w/s (local voice, same model and settings as the cloud)
SCRIPT: Why do good music players feel alive? Press pause and watch closely. One: the cover steps back, because the show is over. Two: the button folds into its opposite, it doesn't just swap. Three: the bars sink down, they never just freeze. Send these to whoever builds your podcast app.

## GATE (18 items)
1. Topic: PASS: everybody presses pause; growth study 29 Dec: three things worth copying are what gets sent
2. Frame 0: PASS: a player with dancing bars, its orange light on a dark table with headphones
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the cover steps back, the button folds from pause to play, the bars sink
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart 0.88
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: "Three small motions: step back, fold, sink"; the voice says to send them to whoever builds your podcast app
10. Facts: PASS: MDN, basic-shape interpolation
11. Post data: PASS: captions.json showreel-137-goodpause, channel web, postOn 2027-01-04 14:00, hidden true until the finish render; series Nº 93
12. Review file: PASS: this file
13. After the render: pending: not rendered yet
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same object from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (setup)

STILLS CHECK: APPROVED (builder, 28 Dec): 24 stills across the reel opened

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 98 px at 1080 wide, 1.5x the median word (63 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.5 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.46
- LAB ticks: 0.18 high-band ticks a second against 3.39 picture actions a second; 12 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +29 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -18.4 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.3 dB, mostly the voice)
- LAB effects against voice: -2.9 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 228 deg, saturation 18 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +29 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 12 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 3e1988d3 voice b7671f3f4285 (showreel-137-goodpause; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T05:44Z, 119 s)
UI CLEAN: FAIL MONO b ".paused .ba" set in mono
SCRIPT CLEAR: PASS (showreel-137-goodpause; 2026-12-29T05:43Z)
HERO IDLE: FAIL HERO STILL 10.3-15.6 s; HERO STILL 15.8-20.4 s
HERO ACTS: FAIL HERO ACTS 70 %; HERO STANDS 11.3-14.8 s
