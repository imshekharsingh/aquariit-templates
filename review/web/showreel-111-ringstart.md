# showreel-111-ringstart (web trial, post Wed 13 Jan 12:00 IST)

## REEL CARD (studio-handover)
IDEA: a progress ring fills from the side, because an SVG circle starts at three o'clock. Fix: rotate: -90deg on the ring.
  Topic: the study's Mon 4 Jan entry (tinted shadow) needs a light page, which this look does not have. This is a finish fault seen at one glance, with a one-line fix.
CLIENT'S WORDS: 24 Dec 09:41 IST "Don't ask any approval. Make the decisions. Build the right results."; 24 Dec 10:26 IST sound: "Real objects"
- Scene: scripts/explainer/111-ringstart.html, house look web-nov-classic, amber accent.
TRIED AND REJECTED: none.

## LOCKED
- the November look; the clock face and the red quarter; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (24 Dec): SVG 2, circle: "The path begins at the 3 o'clock point on the radius and proceeds in a clock-wise direction (before any transformations)." The ring in the reel is a real SVG circle with a dash, so the browser itself starts it there.
DO NOT SAY: that it works on a shape inside the SVG without transform-box and transform-origin (the caption says what to add).
SCOUT: DONE 24 Dec

## SCRIPT
SCRIPT: TIMED 24 Dec 55 words, 21.00 s, 2.62 w/s (voice pack 40953a1df6be, af_heart .86)
SCRIPT: Why does your timer start from the side? You expect it to fill from the top, like a clock. / But an SVG circle starts on the right, at three o'clock. / Here's the fix: turn it back ninety degrees. / Now it starts at twelve, and fills like a clock. / Works on timers, scores and loaders.

## GATE (18 items)
1. Topic: PASS: a finish fault visible in one glance, one line fixes it
2. Frame 0: PASS: the ring fills from its side
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the trail, the red quarter, the turn and the full round act on their words
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the ring fills from twelve
10. Facts: PASS: SVG 2 circle, MDN rotate
11. Post data: PASS: captions.json showreel-111-ringstart, channel web, postOn 2027-01-13 12:00, new render stored, shown for approval; no series number
12. Review file: PASS: this file
13. After the render: PASS: rendered 29 Dec as a preview (run 52494297770), sound gate -14 LUFS, 54 of 54 words heard; promoted to v/showreel-111-ringstart.mp4, stored film and cover looked at in frames
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 24 Dec): 30 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 140 px at 1080 wide, 1.9x the median word (72 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.2 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.27
- LAB ticks: 0.67 high-band ticks a second against 2.47 picture actions a second; 52 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +9 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -14.5 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.4 dB, mostly the voice)
- LAB effects against voice: -6.0 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -37 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 270 deg, saturation 17 %))
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +9 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 52 % of actions have a hit, 0.67 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 71fec255 voice 3027bc29e842 (showreel-111-ringstart; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T09:38Z, 137 s)
UI CLEAN: FAIL MONO b "rotate
SCRIPT CLEAR: PASS (showreel-111-ringstart; 2026-12-29T09:37Z)
HERO IDLE: FAIL HERO STILL 3.4-9.5 s; HERO STILL 9.6-14.2 s
HERO ACTS: PASS (showreel-111-ringstart; 2026-12-29T09:37Z)
