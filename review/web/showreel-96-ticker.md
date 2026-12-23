# showreel-96-ticker (web TRIAL, post Fri 25 Dec 20:00 IST as an Instagram Trial by the client; experiment 9, the November look)

## REEL CARD (studio-handover)
IDEA: a news ticker on a phone slides one copy of its text, runs out (the bar goes empty) and snaps back to the start on every loop; fix: the text
  twice in the track and slide it -50 % (MDN translate: a percentage is of the element's own box), so the second copy lands where the first began.
CLIENT'S WORDS: 23 Dec 08:57 IST "going back to the similar design approach, fonts, and a strategy" (the November look, design/nov-look.md: Fri 25 trial).
- New scene: scripts/explainer/96-ticker.html (from 92-textjump.html, the numbers.html grammar). Topic from the web study's 31 Dec slot (coordinator 23 Dec: not a number wiggle on Fri).
TRIED AND REJECTED: decimal-place number wiggle (coordinator: a wiggle the day before Saturday's monospace sequel; saved for the week after).
NEXT: bar review, cloud draft, finish render, unhide; posted-check ~20:30 IST Fri 25.
STEP: build, local draft, bar review, cloud draft, finish render, unhide.

SCRIPT: TIMED 23 Dec 55 words, 21.92 s, 2.51 w/s (voice pack bd0ef961a644, af_heart .86, gap .55; spoken 0.05-21.97 s)

## LOCKED
- the November look (design/nov-look.md): question hook that leaves ~2.7 s, one small card, amber accent, red on the fault only
- one variable vs our current trials: the look + opening package (experiment 9)

## CLIENT
CLIENT NOTES: 0 of 0 hold (no draft yet)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1); no Good asked; Fri 25 web trial, experiment 9 (client 23 Dec 09:00 IST)

## SCOUT
SCOUT (23 Dec): MDN translate (developer.mozilla.org/docs/Web/CSS/Reference/Properties/translate): values are <length-percentage>; a percentage
  is relative to the element's reference box (width for x). A track holding the text twice, translated -50 %, moves exactly one copy.
DO NOT SAY: that browsers have a built-in marquee fix; that it works without the second copy.
SCOUT: DONE 23 Dec

## SCRIPT
SCRIPT: Why does your ticker jump on every loop? / It slides, then snaps back to the start. / The loop restarts where the text runs out. / Here's the fix: write the text twice and slide it minus fifty percent. / The copy lands where the first began, so the seam never shows. / Works on tickers, logo rows and marquees.

## GATE (18 items)
1. Topic: PASS: jump family (sideways page 2,511): a ticker you have seen snap back on news and shop sites; one fix; real CSS (MDN translate)
2. Frame 0: PASS: AUTO SUBJECT FILL: 9% at frame 0 (the winners' small card at .62 under the question, design/nov-look.md); the small news card at .62 under the question, its ticker already running out (the winners' opening, design/nov-look.md)
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title and card inside x 34-506, captions at y 686 left, send line y 796, nothing under the right-side buttons
4. No overlap: PASS: AUTO OVERLAP: none; deck label above the captions; ghost and gap inside the bar; send line below the two-line caption
5. Motion: PASS: the ticker runs and snaps 3 times (red flash + ghost), the gap bracket grows as the text runs out, the card scales like the winners' screen, the second copy joins, the seam passes, the content changes on "logo rows" and "marquees"
6. Subtitles: PASS: scene captions word by word from line 2 (the winners' own), 34 px, amber/red keywords
7. Voice: PASS: AUTO PREFLIGHT voice: fits; 6 sentences, 55 words, af_heart .86 (the winners' voice and speed)
8. Sound: PASS: thud per snap, tick as the gap opens, ticks while the code types, taps on "seam" and "shows", taps on the three chips; chord bed
9. Payoff: PASS: the second copy lands where the first began and the seam slides by with no snap; keep frame with uses chips and the send line
10. Facts: PASS: MDN translate (read 23 Dec 2026)
11. Post data: PASS: captions.json showreel-96-ticker, channel web, postOn 2026-12-25 20:00, hidden true until the finish render; trial
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING
14. Cuts: PASS: AUTO FLOW: cuts 0; one screen and its deck
15. Dead runs: PASS: AUTO FLOW: dead runs none; the ticker never stops
16. Continuity: PASS: AUTO FLOW: continuity 79% (calm web line); one screen from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes (the snap outline fades over .55 s)
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 56 of 56 animated elements have a cue (100%): ok; every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (web trial thread, 23 Dec): stills 0-22 s opened at 540x960: frame 0 card under the question with the ticker running, every snap with the red outline and ghost, gap bracket, 1 copy deck, code on the small card, 2 copies amber with the seam, chips + send line
PREMIUM: animation 8/10 (three snaps, gap growing, the second copy joining, the seam passing, content swaps), cleanliness 8/10 (one screen, one deck, one accent), premium 8/10 (the November winners' type and colour)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

LOCAL DRAFT: PASS 374156b4 voice bd0ef961a644 (showreel-96-ticker; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-23T07:08Z, 177 s)
UI CLEAN: PASS (showreel-96-ticker; 2026-12-23T07:05Z)
SCRIPT CLEAR: PASS (showreel-96-ticker; 2026-12-23T07:05Z)
HERO IDLE: PASS (showreel-96-ticker; 2026-12-23T07:06Z)
HERO ACTS: PASS (showreel-96-ticker; 2026-12-23T07:06Z)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 178 px at 1080 wide, 2.8x the median word (60 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.00
- LAB ticks: 0.04 high-band ticks a second against 2.59 picture actions a second; 18 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +24 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -12.8 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +7.5 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 280 deg, saturation 13 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +24 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 18 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.04 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
