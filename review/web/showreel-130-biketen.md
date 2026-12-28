# showreel-130-biketen (main web reel Nº 94, post Tue 5 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: tabular-nums stops the wiggle, but a number that gains a digit (9.9 to 10.1) still pushes what stands beside it; keep room for the longest.
  A viewer's question under Nº 09 (31 Oct), passed on by the coordinator 25 Dec.
CLIENT'S WORDS: 28 Dec 19:46 IST "are we also looking into improving the content in general? ... I mean the visual appearance of it"; 25 Dec 07:31 IST "let us know in comments what you want to know about next"
- Scene: scripts/explainer/130-biketen.html, one real bike computer, modelled and lit in 3D (scripts/blender/bikecomputer.py), standing still; the road slides under it and the screen lights the case.
TRIED AND REJECTED: the same reel on a flat card (121-tenjump): looked like every other web reel.

## LOCKED
- the handlebar runs off both sides on purpose (qa.edges_ok); words and numbers stay inside
- the object and camera never move; only screen, light and road do; the number is real CSS (tabular-nums, then min-width and text-align); real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-25: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (25 Dec): measured in Chromium at 48 px Inter: plain digits move the unit by up to 23 px, tabular-nums by 31 px at ten (and 0 px otherwise), tabular-nums + min-width 4ch + text-align right by 0 px. Without inline-block min-width does nothing on a span; without text-align right the point still moves.
DO NOT SAY: that tabular-nums is wrong, or that 4ch fits every number (100.0 needs 5ch).
SCOUT: DONE 25 Dec

## SCRIPT
SCRIPT: TIMED 24 Dec 56 words, 21.94 s, 2.55 w/s (voice pack 4e1b24afd58a, the same script and voice as 121-tenjump)
SCRIPT: Why does your number still jump; at 10? Tabular nums made every digit the same width. But ten has one digit more, so everything beside it moves. Here's the fix: keep room for the longest number, and line it up on the right. Now it crosses ten, and nothing moves. Works on speeds, prices and scores.

## GATE (18 items)
1. Topic: PASS: a viewer asked for it under the 31 Oct number wiggle reel ("What if 14.1 then it still wiggle and what next?")
2. Frame 0: PASS: a big speed with its unit beside a line, already changing
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the unit is pushed over the line every time the speed crosses ten; after the fix it stays
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: room for the longest
10. Facts: PASS: MDN min-width and ch; the fault and the fix measured in Chromium 25 Dec: tabular digits, the unit moves 31 px at 48 px type from 9.9 to 10.1; with min-width 4ch and text-align right it moves 0
11. Post data: PASS: captions.json showreel-130-biketen, channel web, postOn 2027-01-05 14:00, shown once stored; series Nº 94
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 52319713816, about 7 minutes), sound gate -14.0 LUFS, 56 words of 56 heard; every frame compared with a clean capture; promoted to v/showreel-130-biketen.mp4 at 20:44 IST
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same bike computer from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 28 Dec): 24 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-28, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 244 px at 1080 wide, 2.9x the median word (85 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.3 s - inside the rule (1.5 s); references about 2.3 s; still share 0.00
- LAB ticks: 0.79 high-band ticks a second against 3.35 picture actions a second; 42 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +7 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -15.4 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +3.4 dB, mostly the voice)
- LAB effects against voice: -17.6 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -34 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 240 deg, saturation 16 %))
- OWNERCHECK N7 PASS: median move 0.42 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +7 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 42 % of actions have a hit, 0.79 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 864f339f voice 4e1b24afd58a (showreel-130-biketen; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-28T14:43Z, 116 s)
UI CLEAN: FAIL HEAVY 5 of 5 hero UI texts at 700+; COVERED 5 text(s) of #spill ("1", "0") sit under another card at rest
SCRIPT CLEAR: PASS (showreel-130-biketen; 2026-12-28T14:42Z)
HERO IDLE: PASS (showreel-130-biketen; 2026-12-28T14:42Z)
HERO ACTS: FAIL HERO ACTS 68 %; HERO STANDS 17.0-21.8 s
