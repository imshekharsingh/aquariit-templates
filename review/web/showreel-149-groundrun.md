# showreel-149-groundrun (main web reel no number, post Fri 22 Jan (placeholder, no day set) 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a game everybody knows, one measured fact: the dinosaur never gets anywhere, the ground slides under it
CLIENT'S WORDS: 28 Dec 20:27 IST "Approval will be provided, let's work on real things those make a difference."
- Scene: scripts/explainer/149-groundrun.html, one real object, modelled and lit in 3D (scripts/blender/webobjects.py), our own dinosaur, cacti and wheels as small pictures (dino.py); the page moves the ground. Built by /mnt/project-files/web-send/build (gen.py).
TRIED AND REJECTED: night with a crescent and stars (the line can't make them); a long-stopped belt with still legs (looks like a hung video); 'Day. Night. Day.' as the ending

## LOCKED
- the camera steps back once; real recorded sounds, no music
- the belt on two wheels with upside-down cacti, the stopped ground with legs still running, 'Still not running.'

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-29: studio decides (design/posting-plan.md 1; coordinator passed the film 29 Dec 23:48 IST); the client approves the finished reel in the app

## SCOUT
SCOUT (29 Dec): Chromium source on GitHub (offline.ts, trex.ts, horizon_line.ts, neterror.css), and the real game played for 63 s in Chromium: 24 px forward at the start, then the same place; night at 700 points, filter: invert(1), for 12 s. Read 29 Dec.
DO NOT SAY: that Google is involved; that the one line also makes the moon and stars; no Google logo or artwork, the dinosaur is our own drawing.
SCOUT: DONE 29 Dec

## SCRIPT
SCRIPT: TIMED 29 Dec 30 words, 14.24 s, 2.11 w/s (local voice, same model and settings as the cloud)
SCRIPT: Chrome's dinosaur isn't running. The whole desert is. Stop the ground, and it runs on the spot. And nightfall? That's another trick. One line reverses every colour. Still not running.

## GATE (18 items)
1. Topic: PASS: nearly everybody has met this game when the internet was gone
2. Frame 0: PASS: our own little dinosaur runs in a sunset window, a cactus coming; title 'Chrome's dinosaur isn't running.'
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the picture steps back and the desert is a belt on two wheels; the belt stops and the legs go on; night spreads from the sun and goes again
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart 0.95
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: One line reverses every colour. Still not running.
10. Facts: PASS: Chromium source and our own measurement in the running game, 29 Dec
11. Post data: PASS: captions.json showreel-149-groundrun, channel web, postOn 2027-01-22 14:00, hidden true until the finish render; series no number
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 52595501491), 15.6 s, sound gate ok; the coordinator looked at every quarter second, nobody has listened to it; promoted to v/showreel-149-groundrun.mp4 (run 52598291169)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same object from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (setup)

STILLS CHECK: APPROVED (builder, 29 Dec): 24 stills across the reel opened

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 166 px at 1080 wide, 2.5x the median word (66 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.3 s - inside the rule (1.5 s); references about 2.3 s; still share 0.00
- LAB ticks: 0.19 high-band ticks a second against 1.73 picture actions a second; 17 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -4 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -15.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +13.4 dB, mostly the voice)
- LAB effects against voice: -5.2 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -37 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 14 deg, saturation 36 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -4 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 17 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS b6fe163b voice f8f1bb9029c0 (showreel-149-groundrun; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T18:51Z, 248 s)
UI CLEAN: FAIL WEIGHTS 900 in the frame (b)
SCRIPT CLEAR: PASS (showreel-149-groundrun; 2026-12-29T18:50Z)
HERO IDLE: PASS (showreel-149-groundrun; 2026-12-29T18:50Z)
HERO ACTS: FAIL HERO ACTS 71 %; HERO STANDS 4.3-7.8 s
