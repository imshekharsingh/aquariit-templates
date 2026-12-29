# showreel-138-tvcinema (main web reel Nº None, post Wed 30 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a good TV menu turns the living room into a cinema before any film starts; three small moves do it, and they work on any row of pictures
CLIENT'S WORDS: 28 Dec 20:27 IST "Approval will be provided, let's work on real things those make a difference."
- Scene: scripts/explainer/138-tvcinema.html, one real object, modelled and lit in 3D (scripts/blender/webobjects.py), standing still; its screen is live. Built by /mnt/project-files/web-send/build (gen.py).
TRIED AND REJECTED: a grey menu full screen first (nothing to stay for); a row of small tiles as the bad menu; 'Send this to the friend who never picks a film' (client asked whether to keep it, 29 Dec; coordinator cut it)

## LOCKED
- the object and camera never move; three small motions; real recorded sounds, no music
- the opening (split room, red sun), the dark room before the colour, the last line 'The film hasn't started. The cinema has.'

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-28: studio decides (design/posting-plan.md 1; coordinator passed the look 28 Dec 20:39 IST); the client approves the finished reel in the app

## SCOUT
SCOUT (28 Dec): shown, not sourced: the words only describe the picture. Android Developers, Focus system for TV: the focused element is scaled up; glow and border as further signs. MDN :focus-within.
DO NOT SAY: that a menu can dim a real lamp, or that this works in every tool; the films, shoes, places and records are invented.
SCOUT: DONE 28 Dec

## SCRIPT
SCRIPT: TIMED 28 Dec 67 words, 27.41 s, 2.44 w/s (local voice, same model and settings as the cloud)
SCRIPT: Why do TV menus feel switched off? Good ones feel like a real cinema. Same TV, same films, so what's different? Three small moves. One: the film you pick steps forward. Two: the others go dark, like the lights before a film. Three: its colours fill the room. Works on any row of pictures: new shoes, faraway holidays, old records. The film hasn't started. The cinema has.

## GATE (18 items)
1. Topic: PASS: everybody has scrolled through a lifeless TV menu in the evening
2. Frame 0: PASS: a living room cut in two by a bright line: left a grey lifeless menu, right the same menu glowing red with its film
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the picked film steps forward, the whole room goes dark, then the film's colours run out over screen, wall and table
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart 0.92
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: The film hasn't started. The cinema has.
10. Facts: PASS: Android Developers Focus system for TV; MDN :focus-within
11. Post data: PASS: captions.json showreel-138-tvcinema, channel web, postOn 2027-01-03 14:00, shown once stored; series Nº None
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 52487144377), 30.0 s, sound gate -14.0 LUFS; every frame compared with a clean capture; coordinator passed the finished film in frames 29 Dec 15:02 IST; stored 29 Dec
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same object from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (setup)

STILLS CHECK: APPROVED (builder, 28 Dec): 24 stills across the reel opened

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 154 px at 1080 wide, 2.1x the median word (68 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.2 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.33
- LAB ticks: 0.37 high-band ticks a second against 2.73 picture actions a second; 20 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -3 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -17.8 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads -4.7 dB, mostly the voice)
- LAB effects against voice: +1.0 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 204 deg, saturation 20 %))
- OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -3 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 20 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS a9647f9b voice 9e41b6e3a52a (showreel-138-tvcinema; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T08:21Z, 179 s)
UI CLEAN: FAIL COVERED 3 text(s) of #deck (".card
SCRIPT CLEAR: PASS (showreel-138-tvcinema; 2026-12-29T08:19Z)
HERO IDLE: FAIL HERO STILL 16.9-21.3 s
HERO ACTS: FAIL HERO STANDS 17.8-20.5 s
