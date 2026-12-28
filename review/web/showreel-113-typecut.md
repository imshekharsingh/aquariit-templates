# showreel-113-typecut (main web reel Nº 91, post Sat 2 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: the CSS typing effect slices letters, because its box widens at a smooth speed. Fix: steps(5), one step per character.
  Topic: the study's Wed 6 Jan entry (shaking header) moved up to Wed 30 Dec (106). This is a moving fault you see in the first frame, with a one-line fix and a sound of its own.
CLIENT'S WORDS: 24 Dec 09:41 IST "Don't ask any approval. Make the decisions. Build the right results."; 24 Dec 10:26 IST sound: "Real objects"
- Scene: scripts/explainer/113-typecut.html, house look web-nov-classic, amber accent.
REWORKED 28 Dec (coordinator, 28 Dec 15:32 IST, after the Monday review; client 27 Dec: web stays open to rework). Gaps: the big letter shrank after 3 s, and correct typing showed before the fix. Now one big word stays big from start to end and the edge slices it about every 2.5 s until the fix. Two sentences of the voice are new. Nobody had approved the old film.
TRIED AND REJECTED: a giant letter that pulls back to a small line (the 25 Dec film); a count with a half sign (reads as a per cent sign at phone size).

## LOCKED
- the November look; one word that keeps its size and place; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (24 Dec): MDN steps(): the animation runs in equal jumps instead of smoothly; ch is the advance of the 0 glyph, the same for every character of a monospaced font, so width 0 to 5ch in 5 steps stops exactly between characters. The word on screen is 5 characters.
DO NOT SAY: that it works with a proportional font (the caption says monospaced).
SCOUT: DONE 24 Dec

## SCRIPT
SCRIPT: TIMED 28 Dec 56 words, 21.94 s, 2.55 w/s (voice pack 71c443dea5af, af_heart .86)
SCRIPT: Why does your typing effect cut letters in half? / The box opens at one smooth speed, so its edge slices through every letter. / It slides, but typing should jump. / Here's the fix: one step for each letter. / Now it jumps from letter to letter, and each one lands whole. / Works on typing, clocks and pixel art.

## GATE (18 items)
1. Topic: PASS: a finish fault visible in one glance, one line fixes it
2. Frame 0: PASS: a red edge slides through letters
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the edge slices, the steps are marked and the letters land on their words
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: every letter lands whole
10. Facts: PASS: MDN steps() and ch
11. Post data: PASS: captions.json showreel-113-typecut, channel web, postOn 2027-01-02 14:00, hidden true until the finish render; series Nº 91
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 52312705832), sound gate -14.4 LUFS, 56 words of 56 heard; frames compared with a clean capture; promoted to v/showreel-113-typecut.mp4 (run 52315094430)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 28 Dec): 27 frames of the draft and 10 round the fix opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-28, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 416 px at 1080 wide, 9.5x the median word (44 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 8.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.13
- LAB ticks: 0.29 high-band ticks a second against 1.43 picture actions a second; 24 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -12 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -14.6 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.7 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 0 deg, saturation 10 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -12 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 24 % of actions have a hit, 0.29 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 859be7e8 voice 71c443dea5af (showreel-113-typecut; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-28T13:52Z, 118 s)
UI CLEAN: FAIL 
SCRIPT CLEAR: PASS (showreel-113-typecut; 2026-12-28T13:51Z)
HERO IDLE: PASS (showreel-113-typecut; 2026-12-28T13:51Z)
HERO ACTS: PASS (showreel-113-typecut; 2026-12-28T13:51Z)
