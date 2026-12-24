# showreel-106-headshake (main web reel Nº 88, post Wed 30 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a sticky header that gets shorter past a scroll line switches between tall and short by itself. Fix: margin-bottom on the short header, equal to the height it lost.
  Topic: the growth study's "shrinking sticky header jumps" (its Wed 6 Jan entry), moved up. The study's Wed 30 entry (closing a popup loses your place) was dropped: a popup reel
  posts Mon 28 Dec, "thrown back to the top" was 86-jumptop on 22 Dec, and Chrome's own guide advises against the overflow: hidden fix.
CLIENT'S WORDS: 24 Dec 09:41 IST "Don't ask any approval. Make the decisions. Build the right results."; 24 Dec 10:26 IST sound: "Real objects"
- Scene: scripts/explainer/106-headshake.html, house look web-nov-classic, amber accent.
TRIED AND REJECTED: overflow-anchor: none (one switch too, but the page then jumps 40 px).

## LOCKED
- the November look; the header is the only thing that shakes; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (24 Dec): own test in Chromium, a 96 px sticky header that turns 56 px past scrollY 80 (class set in a scroll event), nobody scrolling after that: 80 switches in 80 frames, scrollY 90 <-> 50.
  With margin-bottom: 40px on the short header: 1 switch, scrollY stays, content does not move. Cause: MDN, scroll anchoring (the browser adjusts the scroll position when content above changes size).
DO NOT SAY: that every shrinking header does this; that it flips as slowly as drawn (the caption says it is slowed down).
SCOUT: DONE 24 Dec

## SCRIPT
SCRIPT: TIMED 24 Dec 61 words, 23.31 s, 2.62 w/s (voice pack 77ab07330641, af_heart .86)
SCRIPT: Why does your header shake when you scroll? Past a certain line, the header shrinks. / Now the page is shorter, so you slip back above the line, and it grows again. / Shrink, grow, shrink, grow. / Here's the fix: give back the space it lost, as a margin. / Now it shrinks once, and it stays small. / Works on toolbars and search bars.

## GATE (18 items)
1. Topic: PASS: visible moving fault (shake) on a common part of a page; one line fixes it
2. Frame 0: PASS: the header flips under the question from the first frame
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: header, scroll dot, missing 40 px and page scroll act on their words
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, one per switch, no music
9. Payoff: PASS: one scroll, one shrink, and it stays
10. Facts: PASS: MDN scroll anchoring + own Chromium test 24 Dec 2026
11. Post data: PASS: captions.json showreel-106-headshake, channel web, postOn 2026-12-30 14:00, hidden true until the finish render; series Nº 88
12. Review file: PASS: this file
13. After the render: PASS: new opening rendered as a preview (run 51612946703, 24 Dec), sound gate -14.0 LUFS, peak -2.9 dBTP, 61 of 61 words heard; every frame compared with a clean capture, no wrong patch; promoted to v/showreel-106-headshake.mp4
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 24 Dec): 24 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-24, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 86 px at 1080 wide, 2.5x the median word (38 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 4.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.24
- LAB ticks: 0.20 high-band ticks a second against 1.57 picture actions a second; 41 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -9 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.8 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.3 dB, mostly the voice)
- LAB effects against voice: -2.2 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 280 deg, saturation 12 %))
- OWNERCHECK N7 PASS: median move 0.50 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -9 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 41 % of actions have a hit, 0.20 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 7b5cbda3 voice 77ab07330641 (showreel-106-headshake; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-24T10:42Z, 264 s)
UI CLEAN: FAIL CUT 1 piece(s) of #scr (div.row) sliced by its edge; CUT 2 piece(s) of #scr (div.row, span.s) sliced by its edge
SCRIPT CLEAR: PASS (showreel-106-headshake; 2026-12-24T10:38Z)
HERO IDLE: FAIL HERO STILL 5.6-9.9 s
HERO ACTS: FAIL HERO STANDS 6.5-9.3 s
PREFLIGHT-ALL: PASS 7b5cbda3 (showreel-106-headshake, 43 s)
