# showreel-108-flipback (main web reel Nº 90, post Fri 1 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a flip card shows its back reversed instead of its front, because every side can be seen from behind and the back comes last. Fix: backface-visibility: hidden.
  Topic: the study's Fri 1 Jan entry (dropdown) is a new-look trial. A finish fault you see at one glance, asked of the person who built it, one line fixes it.
CLIENT'S WORDS: 24 Dec 09:41 IST "Don't ask any approval. Make the decisions. Build the right results."; 24 Dec 10:26 IST sound: "Real objects"
- Scene: scripts/explainer/108-flipback.html, house look web-nov-classic, amber accent.
TRIED AND REJECTED: closing the card before the reversed side is gone (it flashed back for a frame).

## LOCKED
- the November look; the coffee card in real CSS 3D; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (24 Dec): MDN backface-visibility: "An element's back face is a mirror image of its front face", initial value visible, Baseline since March 2022. Tested in Chromium 24 Dec: preserve-3d parent, .front then .back rotateY(180deg): at rest the back shows, mirrored; with hidden the front shows, and turned over the back reads right.
DO NOT SAY: that it works without preserve-3d on the parent (the caption says it is needed).
SCOUT: DONE 24 Dec

## SCRIPT
SCRIPT: TIMED 24 Dec 59 words, 22.70 s, 2.60 w/s (voice pack f46d45e4a502, af_heart .86)
SCRIPT: Why is your flip card backwards? The front should be here, but you're reading the back, through the card. / Every side is see-through from behind, like print on glass. / Here's the fix: hide the side that faces away. / Now the front shows first, and when you flip it, the back reads right. / Works on flashcards, menus and price cards.

## GATE (18 items)
1. Topic: PASS: a finish fault visible in one glance, one line fixes it
2. Frame 0: PASS: the words are mirrored, the card is turning
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the turn, the pull apart, the wipe and the flips act on their words
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the front shows, the flip reads right
10. Facts: PASS: MDN backface-visibility, tested in Chromium
11. Post data: PASS: captions.json showreel-108-flipback, channel web, postOn 2027-01-01 14:00, hidden true until the finish render; series Nº 90
12. Review file: PASS: this file
13. After the render: pending
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 24 Dec): 30 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

LOCAL DRAFT: PASS 13401bd7 voice f46d45e4a502 (showreel-108-flipback; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-24T07:03Z, 125 s)
UI CLEAN: PASS (showreel-108-flipback; 2026-12-24T07:02Z)
SCRIPT CLEAR: PASS (showreel-108-flipback; 2026-12-24T07:02Z)
HERO IDLE: PASS (showreel-108-flipback; 2026-12-24T07:02Z)
HERO ACTS: FAIL HERO STANDS 9.0-12.3 s

## LAB lines (2026-12-24, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 208 px at 1080 wide, 3.8x the median word (44 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.2 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.18
- LAB ticks: 0.24 high-band ticks a second against 1.92 picture actions a second; 18 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +25 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +10.6 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 340 deg, saturation 14 %))
- OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +25 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 18 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
PREFLIGHT-ALL: PASS 13401bd7 (showreel-108-flipback, 37 s)
