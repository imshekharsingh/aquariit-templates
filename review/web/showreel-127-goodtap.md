# showreel-127-goodtap (main web reel Nº 94, post Tue 5 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: three small motions a builder can copy today, each at real speed and then four times slower: a button that gives, a wrong code that shakes, cards that arrive one by one.
  Takes the day of showreel-112-photogap once the client approves it; coordinator, 27 Dec, after the saves reading.
CLIENT'S WORDS: 27 Dec 10:47 IST "Based on the audits, are we reworking our reels by any chance?"
- Scene: scripts/explainer/127-goodtap.html, house look web-nov-classic, amber accent.
TRIED AND REJECTED: the badge "One-line fix" (each motion takes a few lines): "Three small motions" instead.

## LOCKED
- the November look; every motion once at real speed, then slowed 4x and labelled so; the drawn curves are the CSS in the caption; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (27 Dec): Chromium 159: a held button stands at its :active scale and overshoots a little before it settles; the shake keyframes run and end at 0; four cards arrive about 70 ms apart. MDN browser-compat-data 8.1.14: scale in Chrome 104, Firefox 72, Safari 14.1. web.dev "Add touch to your site": Safari on iOS does not apply :active by default, a touchstart listener on the body switches it on (in the caption).
DO NOT SAY: one line, or that the button reacts on iPhone without the touch listener.
READ Fri 8 Jan: worked = 5+ sends per 1,000 and over 1,500 reached.
SCOUT: DONE 27 Dec

## SCRIPT
SCRIPT: TIMED 27 Dec 57 words, 22.94 s, 2.48 w/s (voice pack eb831b604272, af_heart .86)
SCRIPT: Why do some apps feel so good; to tap? Three small motions. One: the button gives under your finger, then softly springs back. Two: a wrong code shakes, like a head saying no. Three: the cards arrive one by one, so your eyes can easily keep up. Save them, or send them to whoever builds your app.

## GATE (18 items)
1. Topic: PASS: three motions in slow motion passed 1,500 in 3 of 4 tries, last made 18 Nov; none of the 12 earlier motions reused
2. Frame 0: PASS: the same button pressed twice, one does nothing, one gives
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: three motions, each at real speed and then slowed
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: all three together at real speed
10. Facts: PASS: MDN scale and animation-delay, web.dev for :active on iOS; all three run in Chromium 159, 27 Dec
11. Post data: PASS: captions.json showreel-127-goodtap, channel web, postOn 2027-01-05 14:00, hidden true until the finish render; series Nº 94
12. Review file: PASS: this file
13. After the render: PASS: rendered with the new opening as a preview (run 52085099606), sound gate -14 LUFS, every word heard; every frame compared with a clean capture, no wrong patch; promoted to v/showreel-127-goodtap.mp4
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one card holds all three objects
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 27 Dec): 24 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-27, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 104 px at 1080 wide, 1.6x the median word (50 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.2 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.29
- LAB ticks: 0.36 high-band ticks a second against 2.13 picture actions a second; 30 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +21 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.2 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +11.4 dB, mostly the voice)
- LAB effects against voice: -3.7 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 217 deg, saturation 37 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +21 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 30 % of actions have a hit, 0.36 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS dd32431f voice eb831b604272 (showreel-127-goodtap; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-27T06:15Z, 137 s)
UI CLEAN: FAIL HEAVY 4 of 7 hero UI texts at 700+; WEIGHTS 600/900 in the hero UI; WEIGHTS 600/700/900 in the hero UI
SCRIPT CLEAR: PASS (showreel-127-goodtap; 2026-12-27T06:13Z)
HERO IDLE: PASS (showreel-127-goodtap; 2026-12-27T06:14Z)
HERO ACTS: PASS (showreel-127-goodtap; 2026-12-27T06:14Z)
CALM CHECK EXEMPT: "Coordinator's decision, 27 December 2026: 127-goodtap only. Each step shows one motion twice, at real speed and then slowed down. Measured rests after the slow passes are 1.6, 1.7 and 2.0 s. Not a precedent for other reels." This is the coordinator's decision, not the client's approval: on 27 Dec the client left how the reels look to the studio, has said nothing about this check, and on 24 Dec asked for calmer reels.
CALM CHECK BY HAND (27 Dec, draft, real voice eb831b604272): story parts 3 PASS, at most 1 thing moving PASS, rests 2.48 / 1.58 / 1.69 / 1.98 s PASS (1.5 s needed), moves per step 2 in each of the three motion steps FAIL (limit 1, the exempted point). On the full render (27 Dec, run 52085099606): same timing as the clean copy; measured still 1.60 s after the button and 1.73 s after the wrong code; after the cards the plan gives 1.98 s and 8 full-size frames there are still, not timed exactly. Only the exempted point fails.
