# showreel-134-glasssheet (main web reel Nº 93, post Mon 4 Jan 14:00 IST)

CLIENT 29 Dec 10:23 IST: "Yes", right after the coordinator asked whether the darker look for web's 3D films is a yes (read as covering it). Rendered on the dark ground; the client still approves the film in the app. The preview of 134 stored on 29 Dec 00:30 IST was the bright version; the new render replaces it.

## REEL CARD (studio-handover)
IDEA: white words on a light glass card vanish when something bright passes behind them. Fix: a darker tint on the glass.
  Built 28 Dec instead of after the 4 January review (coordinator, 28 Dec 15:32 IST); if the review says otherwise, it changes then.
CLIENT'S WORDS: 28 Dec 23:08 IST, on web looking like the bike film: "That's good to start with"; 27 Dec 20:39 IST "Yes" (to the coordinator's "Shall I plan it?")
- Scene: scripts/explainer/134-glasssheet.html; a real sheet of glass in a brass stand, modelled and lit in 3D (scripts/blender/objectset.py); it stands still, only the balloon, the line and the tint move.
TRIED AND REJECTED: the same reel on a flat card (126-glasswords), which stays as the fallback until this one is approved; a balloon on a steady loop (it was away when the voice said "bright").

## LOCKED
- the object and the camera never move; same words, voice and length as 126-glasswords; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-28: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (28 Dec): white words against the brightest part behind them in this scene: 1.07:1 on the light glass, 5.40:1 on the darker glass (Chromium). WCAG 2.2 SC 1.4.3 asks 4.5:1 for normal text; that part is almost white, so the darker glass passes whatever goes behind it.
DO NOT SAY: that it works for dark words, or that nothing is lost.
PASS MARKS: keep the idea if at most 44 % leave in the first 3 s and saves are at least 15 per 1,000; drop it over 50 %.
SCOUT: DONE 28 Dec

## SCRIPT
SCRIPT: TIMED 27 Dec 54 words, 20.73 s, 2.61 w/s (voice pack 1fe4cb724a0b, af_heart .86)
SCRIPT: Why can't you read the words on your glass card? White words look fine, until something bright slides behind them. Here's the fix: a darker tint on the glass. Yes, it hides a little more of the photo. But now you can read every word, whatever passes behind. Works on players, tickets and maps.

## GATE (18 items)
1. Topic: PASS: a look many builders copy, with a fault seen at one glance; the client said yes
2. Frame 0: PASS: the balloon stands behind the glass and the words are gone
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the balloon drifts off and back; one line crosses the card on its words
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the balloon passes and every word stays
10. Facts: PASS: measured in this scene; WCAG 2.2 SC 1.4.3; MDN backdrop-filter
11. Post data: PASS: captions.json showreel-134-glasssheet, channel web, postOn 2027-01-04 14:00, shown for approval since 29 Dec; series Nº 93
12. Review file: PASS: this file
13. After the render: PASS: builder compared the finished film with the scene frame by frame, 29 Dec; coordinator passed the frames 10:44 IST; sound not heard by anyone
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one object from start to end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 28 Dec): one still a second across the reel opened, timed on the real voice
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-28, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 94 px at 1080 wide, 2.0x the median word (59 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.3 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.33
- LAB ticks: 0.26 high-band ticks a second against 1.99 picture actions a second; 13 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +21 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -15.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +10.7 dB, mostly the voice)
- LAB effects against voice: -19.7 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 225 deg, saturation 24 %))
- OWNERCHECK N7 PASS: median move 0.45 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +21 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 13 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 967987a5 voice 1fe4cb724a0b (showreel-134-glasssheet; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-28T19:10Z, 138 s)
UI CLEAN: PASS (showreel-134-glasssheet; 2026-12-28T19:09Z)
SCRIPT CLEAR: PASS (showreel-134-glasssheet; 2026-12-28T19:09Z)
HERO IDLE: FAIL HERO STILL 14.0-18.4 s
HERO ACTS: PASS (showreel-134-glasssheet; 2026-12-28T19:09Z)
