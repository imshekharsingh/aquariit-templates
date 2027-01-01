# showreel-110-menuunder (main web reel Nº 89, post Thu 31 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a menu with z-index 9999 opens under a card, because the number only counts inside its header. Fix: give the header the number.
  Topic: the study's Sun 3 Jan entry (shaking counter) repeats Nº 84's tabular digits from Sat 26 Dec. This is a fault nearly every builder has fought, seen at one glance, with a one-line fix.
CLIENT'S WORDS: 24 Dec 09:41 IST "Don't ask any approval. Make the decisions. Build the right results."; 24 Dec 10:26 IST sound: "Real objects"
- Scene: scripts/explainer/110-menuunder.html, house look web-nov-classic, amber accent.
REWORKED 28 Dec (Monday review; client 27 Dec: web stays open to rework when an audit finds a gap). Gap: the page stopped showing the fault after 3 s and tilted apart to explain. Our two reels where one big part repeats its fault until the fix (95, 97-toggle) kept 65-66 % watching against 36-46 %; two reels only, a hint. Now one flat page repeats the fault about every 2 s until the header gets its number. Voice and caption unchanged. Coordinator, 28 Dec 06:32 IST: go for the full render, after two changes, both done: the question at full strength from frame 0, the send line at caption size (it takes the caption's place after the last word).
TRIED AND REJECTED: a low tilt (the card hid the header and the menu); the page tilted apart into sheets (the 24 Dec film).

## LOCKED
- the November look; one flat page from start to end; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (24 Dec): MDN stacking context: an element with position fixed or sticky makes one; "the z-index values of its child stacking contexts only have meaning within its parent's stacking context". Tested in Chromium 24 Dec: sticky header, menu inside it z-index 9999, a later position: relative card: the card covers the menu; header z-index: 1: the menu covers the card.
DO NOT SAY: that 1 is always enough (a card with its own number needs a higher one; the caption says so).
SCOUT: DONE 24 Dec

## SCRIPT
SCRIPT: TIMED 27 Dec 56 words, 22.08 s, 2.54 w/s (voice pack 3004848e9e20, af_heart .86)
SCRIPT: Why is your menu stuck under the card? Its z-index is huge, but it only counts inside the header. / The header has no number, so the card lands on top. / Here's the fix: number the header, not the menu. / Now the header goes up one, and takes the menu along. / Works on dropdowns, popups and banners.

## GATE (18 items)
1. Topic: PASS: a finish fault visible in one glance, one line fixes it
2. Frame 0: PASS: a menu slides open under a card
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the menu opens about every 2 s; the red line, the empty number and the fix land on their words
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the menu opens on top
10. Facts: PASS: MDN stacking context, tested in Chromium
11. Post data: PASS: captions.json showreel-110-menuunder, channel web, postOn 2026-12-31 14:00, hidden true until the finish render; series Nº 89
12. Review file: PASS: this file
13. After the render: PASS: rendered again with its new number (run 52295847824), sound gate -14.0 LUFS, every word heard; frames compared with a clean capture; promoted to v/showreel-110-menuunder.mp4 (run 52298836681); new sound 1 Jan, same pictures (run 53116016096, promoted in run 53124554438)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 28 Dec): 27 frames of the draft and 16 round the fix opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2027-01-01, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 88 px at 1080 wide, 1.5x the median word (60 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.4 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.42
- LAB ticks: 0.37 high-band ticks a second against 2.62 picture actions a second; 19 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +43 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -20.0 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +4.0 dB, mostly the voice)
- LAB effects against voice: +0.1 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -32 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 300 deg, saturation 10 %))
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +43 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 19 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 958a328e voice 3004848e9e20 (showreel-110-menuunder; preflight-all + draft checks at 540x960 30 fps, real voice; 2027-01-01T04:34Z, 266 s)
UI CLEAN: PASS (showreel-110-menuunder; 2027-01-01T04:32Z)
SCRIPT CLEAR: PASS (showreel-110-menuunder; 2027-01-01T04:32Z)
HERO IDLE: PASS (showreel-110-menuunder; 2027-01-01T04:32Z)
HERO ACTS: PASS (showreel-110-menuunder; 2027-01-01T04:32Z)
