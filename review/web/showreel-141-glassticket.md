# showreel-141-glassticket (main web reel no number, post Mon 4 Jan 14:00 IST)

CLIENT 29 Dec, references 77 to 80 (still picture, one change, old and new shown together); coordinator 29 Dec 16:03 IST: rework the last five seconds of the glass film this way; the finished 134-glasssheet keeps Monday until this one is approved.

## REEL CARD (studio-handover)
IDEA: white words on a light glass card vanish when something bright passes behind them. Fix: a darker tint on the glass.
  Built 28 Dec instead of after the 4 January review (coordinator, 28 Dec 15:32 IST); if the review says otherwise, it changes then.
CLIENT'S WORDS: 28 Dec 23:08 IST, on web looking like the bike film: "That's good to start with"; 27 Dec 20:39 IST "Yes" (to the coordinator's "Shall I plan it?")
- Scene: scripts/explainer/141-glassticket.html; a real sheet of glass in a brass stand, modelled and lit in 3D (scripts/blender/objectset.py); it stands still, only the balloon, the line and the tint move.
TRIED AND REJECTED: the ending with two contrast numbers and a send line (134-glasssheet, the stand-in); dimming the light glass at the end (it hid the very fault); the same reel on a flat card (126-glasswords), which stays as the fallback until this one is approved; a balloon on a steady loop (it was away when the voice said "bright").

## LOCKED
- the object and the camera never move; the words up to the fix as in 134-glasssheet; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-28: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (28 Dec): white words against the brightest part behind them in this scene: 1.07:1 on the light glass, 5.40:1 on the darker glass (Chromium). WCAG 2.2 SC 1.4.3 asks 4.5:1 for normal text; that part is almost white, so the darker glass passes whatever goes behind it.
DO NOT SAY: that it works for dark words, or that nothing is lost.
PASS MARKS: keep the idea if at most 44 % leave in the first 3 s and saves are at least 15 per 1,000; drop it over 50 %.
SCOUT: DONE 28 Dec

## SCRIPT
SCRIPT: TIMED 29 Dec 58 words, 22.94 s, 2.53 w/s (local voice, af_heart .86)
SCRIPT: Why can't you read your concert ticket? White words look fine, until something bright slides behind them. Here's the fix: a darker tint on the glass. Yes, it hides more of the view. But now you can read every word, whatever passes behind. Now look at both: same ticket, same light. Only the dark one shows your seat.

## GATE (18 items)
1. Topic: PASS: a look many builders copy, with a fault seen at one glance; the client said yes
2. Frame 0: PASS: the balloon stands behind the glass and the words are gone
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the balloon drifts off and back; one line crosses the card on its words
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: light and dark glass together, the same balloon behind both: only the dark one can be read
10. Facts: PASS: measured in this scene; WCAG 2.2 SC 1.4.3; MDN backdrop-filter
11. Post data: PASS: captions.json showreel-141-glassticket, channel web, postOn 2027-01-04 14:00, hidden until its film is stored; no number
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 52508140469), sound gate -14.0 LUFS, every word heard; frames looked at, one per second and the ending; promoted to v/showreel-141-glassticket.mp4 (run 52523595903)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one object from start to end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 29 Dec): 24 stills across the reel opened, twelve of the new ending
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 94 px at 1080 wide, 1.6x the median word (60 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.42
- LAB ticks: 0.32 high-band ticks a second against 1.49 picture actions a second; 11 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +49 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -15.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads -2.6 dB, mostly the voice)
- LAB effects against voice: -9.1 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 223 deg, saturation 26 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 FAIL: hit offset +49 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 11 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS d3cf749a voice 49a19d7eb4a2 (showreel-141-glassticket; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T10:56Z, 127 s)
UI CLEAN: FAIL COVERED 2 text(s) of #deck ("background
SCRIPT CLEAR: PASS (showreel-141-glassticket; 2026-12-29T10:55Z)
HERO IDLE: PASS (showreel-141-glassticket; 2026-12-29T10:55Z)
HERO ACTS: PASS (showreel-141-glassticket; 2026-12-29T10:55Z)
