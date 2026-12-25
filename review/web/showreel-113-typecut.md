# showreel-113-typecut (main web reel Nº 95, post Wed 6 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: the CSS typing effect slices letters, because its box widens at a smooth speed. Fix: steps(13), one step per character.
  Topic: the study's Wed 6 Jan entry (shaking header) moved up to Wed 30 Dec (106). This is a moving fault you see in the first frame, with a one-line fix and a sound of its own.
CLIENT'S WORDS: 24 Dec 09:41 IST "Don't ask any approval. Make the decisions. Build the right results."; 24 Dec 10:26 IST sound: "Real objects"
- Scene: scripts/explainer/113-typecut.html, house look web-nov-classic, amber accent.
TRIED AND REJECTED: none.

## LOCKED
- the November look; the edge that stops inside a letter; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (24 Dec): MDN steps(): the animation runs in equal jumps instead of smoothly; ch is the advance of the 0 glyph, the same for every character of a monospaced font, so width 0 to 13ch in 13 steps stops exactly between characters. The line on screen is 13 characters with its space and full stop.
DO NOT SAY: that it works with a proportional font (the caption says monospaced).
SCOUT: DONE 24 Dec

## SCRIPT
SCRIPT: TIMED 24 Dec 61 words, 23.88 s, 2.55 w/s (voice pack 19ec98b84af4, af_heart .86)
SCRIPT: Why does your typing effect cut letters in half? The text is uncovered at one smooth speed, so you catch every letter halfway. / A typewriter doesn't slide, it jumps one letter at a time. / Here's the fix: one step for each letter. / Now it jumps from letter to letter, and each one lands whole. / Works on typing, clocks and pixel art.

## GATE (18 items)
1. Topic: PASS: a finish fault visible in one glance, one line fixes it
2. Frame 0: PASS: a red edge slides through letters
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the edge, the keys, the marks and the new lines act on their words
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: every letter lands whole
10. Facts: PASS: MDN steps() and ch
11. Post data: PASS: captions.json showreel-113-typecut, channel web, postOn 2027-01-06 14:00, hidden true until the finish render; series Nº 95
12. Review file: PASS: this file
13. After the render: PASS: rendered with the new opening as a preview (run 51709899956), sound gate -14 LUFS, every word heard; every frame compared with a clean capture, no wrong patch; promoted to v/showreel-113-typecut.mp4
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 24 Dec): 30 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-25, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 112 px at 1080 wide, 2.1x the median word (54 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.24
- LAB ticks: 0.36 high-band ticks a second against 1.93 picture actions a second; 47 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -11 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -18.7 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +8.0 dB, mostly the voice)
- LAB effects against voice: -22.4 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 330 deg, saturation 10 %))
- OWNERCHECK N7 PASS: median move 0.35 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -11 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 47 % of actions have a hit, 0.36 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 6f337a6f voice 19ec98b84af4 (showreel-113-typecut; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-25T02:07Z, 139 s)
UI CLEAN: FAIL 
SCRIPT CLEAR: PASS (showreel-113-typecut; 2026-12-25T02:05Z)
HERO IDLE: PASS (showreel-113-typecut; 2026-12-25T02:05Z)
HERO ACTS: PASS (showreel-113-typecut; 2026-12-25T02:05Z)
