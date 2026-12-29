# showreel-135-popcornpick (main web reel Nº 95, post Wed 6 Jan 14:00 IST)

CLIENT 29 Dec 10:23 IST: "Yes", right after the coordinator asked whether the darker look for web's 3D films is a yes (read as covering it). Rendered on the dark ground; the client still approves the film in the app. The preview of 134 stored on 29 Dec 00:30 IST was the bright version; the new render replaces it.

## REEL CARD (studio-handover)
IDEA: a picked card gets a border, a border is part of the box, so the card grows and shoves the rest. Fix: an outline.
  Takes the slot of 111-ringstart: with the words covered that one is just a working timer.
CLIENT'S WORDS: 28 Dec 23:08 IST, on web looking like the bike film: "That's good to start with"; 25 Dec 07:13 IST "I think web is something you can rework if needed, we don't have to stick to what's already done and approved because that's a channel we need right direction per day"; 24 Dec 10:26 IST sound: "Real objects"
- Scene: scripts/explainer/135-popcornpick.html; a real cinema snack counter with popcorn tubs, modelled and lit in 3D (scripts/blender/objectset.py); it stands still, only the cards on its screen and the light of its bulbs move.
TRIED AND REJECTED: the same reel on a flat card (119-picknudge), which stays as the fallback until this one is approved; red border against amber outline in the opening (the eye went to the colours, not the shove).

## LOCKED
- the object and the camera never move; same words, voice and length as 119-picknudge; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-25: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (25 Dec): MDN outline: outlines never take up space, as they are drawn outside of an element's content. The cards in the reel are real boxes with a real border and a real outline, so the browser itself does the shoving. The reel draws both thicker than 3 px so they read on a phone.
DO NOT SAY: that an outline replaces the focus ring (the caption says to keep the two apart).
SCOUT: DONE 25 Dec

## SCRIPT
SCRIPT: TIMED 24 Dec 62 words, 23.74 s, 2.61 w/s (voice pack 2391c1e511aa, af_heart .86)
SCRIPT: Why do your cards jump; when you pick one? Picking adds a border, and a border takes up space. So the card gets taller, and pushes the ones below. Here's the fix: use an outline instead. It's drawn around the card, and takes no space at all. Now pick any one, and the rest stay put. Works on sizes, plans and photos.

## GATE (18 items)
1. Topic: PASS: cards that jump when one is picked; same family as the tabs reel (a builder's own fault, seen to move)
2. Frame 0: PASS: a tap is landing; at 0.12 s the picked card shoves the rest and the bulbs turn red
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the picks, the border, the outline and the calm picks act on their words
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: any pick, nothing moves
10. Facts: PASS: MDN outline
11. Post data: PASS: captions.json showreel-135-popcornpick, channel web, postOn 2027-01-06 14:00, shown for approval since 29 Dec; series Nº 95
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
- LAB keyword jump: largest word 108 px at 1080 wide, 1.5x the median word (71 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.5 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.39
- LAB ticks: 0.36 high-band ticks a second against 1.61 picture actions a second; 40 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -16 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.5 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.2 dB, mostly the voice)
- LAB effects against voice: -0.1 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 228 deg, saturation 15 %))
- OWNERCHECK N7 PASS: median move 0.35 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -16 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 40 % of actions have a hit, 0.36 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS b51efd6c voice 2391c1e511aa (showreel-135-popcornpick; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-28T19:11Z, 142 s)
UI CLEAN: FAIL EDGES #dev pieces start 37 / 42 / 551 px in; EDGES #dev pieces start 37 / 41 px in; MONO b "3px solid g" set in mono
SCRIPT CLEAR: PASS (showreel-135-popcornpick; 2026-12-28T19:09Z)
HERO IDLE: FAIL HERO STILL 10.3-16.1 s
HERO ACTS: FAIL HERO ACTS 75 %; HERO STANDS 11.3-15.3 s
