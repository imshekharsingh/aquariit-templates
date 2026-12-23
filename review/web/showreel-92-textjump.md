# showreel-92-textjump (web TRIAL, post Wed 23 Dec 20:00 IST as an Instagram Trial by the client; replaces 89-readjump, which stays as the fallback)

## REEL CARD (studio-handover)
IDEA: same topic as 89-readjump (a late banner above an article shoves the line you're reading; fix min-height on the banner's box), rebuilt on the
  pattern of the three November winners (numbers wiggle Nº 09, stagger, overscroll): near-black flat ground, big left Bricolage title with one
  coloured word, one small screen that rises under it, one panel, mono labels, left captions, "The fix:" story, ~21 s at speed .86.
CLIENT'S WORDS: 23 Dec 08:57 IST "our animation hasn't changed much compared to these 3, and the color grading has gotten poor ... going back to the
  similar design approach, fonts, and a strategy"; 09:00 IST "rework today's trial reel and regular reel to go back to same pattern ... from today".
- New scene: scripts/explainer/92-textjump.html (from scripts/explainer/numbers.html, the 31 Oct winner's own source).
TRIED AND REJECTED: "The fix:" opener (SCRIPT CLEAR LABEL) -> "Here's the fix:"; banner second line peeking while the box grows (bar round 1) -> hidden until it fits.
POSTED: Wed 23 Dec 15:34 IST as an Instagram Trial (posted-check run 51364467525, marked). NEXT: 24/72 h reach + skip vs 83/85/87/89 (morning audit).
STEP: build, local draft, bar review, cloud draft, finish render, unhide. FALLBACK: 89-readjump (rendered, hidden) if this is not through by 18:30 IST.

SCRIPT: TIMED 23 Dec 52 words, 20.46 s, 2.54 w/s (voice pack 32a3e852b947, af_heart .86, gap .55; spoken 0.06-20.51 s, last word 1.9 s+ before the end)

CURRENT DRAFT: #1 run 51249178270 DRAFT: PASS 26598f42; finish render run 51250090231 PASS, unhidden for Wed 23 20:00 IST

## LOCKED
- the topic and facts of 89-readjump (MDN min-height)
- the November look (design/nov-look.md): question hook that leaves ~2.6 s, one small card, amber accent, red on the fault only

## CLIENT
CLIENT NOTES: 0 of 0 hold (no draft yet)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1); no Good asked; web trial rework to the winners' pattern (client 23 Dec 09:00 IST)

## SCOUT
SCOUT (22 Dec, kept): MDN min-height (mdn/content files/en-us/web/css/reference/properties/min-height/index.md, read 22 Dec 2026): "sets the minimum
  height of an element. It prevents the used value of the height property from becoming smaller than the value specified for min-height."
DO NOT SAY: that it stops every layout shift; that browsers fix it by themselves.
SCOUT: DONE 22 Dec

## SCRIPT
SCRIPT: Why does the text jump while you read? / A banner loads late, above the article. / It pushes every line down, and you lose your place. / Here's the fix: min height on the banner. / The space is saved before it loads, and your line stays put. / Works on ads, embeds and promo bars.

LOCAL DRAFT: PASS 26598f42 voice 32a3e852b947 (showreel-92-textjump; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-23T04:33Z, 106 s)
UI CLEAN: PASS (showreel-92-textjump; 2026-12-23T04:32Z)
SCRIPT CLEAR: PASS (showreel-92-textjump; 2026-12-23T04:32Z)
HERO IDLE: PASS (showreel-92-textjump; 2026-12-23T04:32Z)
HERO ACTS: PASS (showreel-92-textjump; 2026-12-23T04:32Z)

## GATE (18 items)
1. Topic: PASS: layout-jump winner family (19-numbers): the line you are reading jumps when a late banner loads above it; one fix; real CSS (MDN min-height, read 22 Dec 2026)
2. Frame 0: PASS: AUTO SUBJECT FILL: 11% at frame 0 (the winners' small card at .62 under the question, design/nov-look.md); frame 0 = the small article card mid-jump under the question, the reading mark already left behind
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title and card inside x 34-506, captions at y 694 left, nothing under the right-side buttons
4. No overlap: PASS: AUTO OVERLAP: none; deck label above the captions; banners fade before the next one; cut lines fade inside the card
5. Motion: PASS: the card jumps 5 times, the mark hunts, the card scales like the winners' screen, the space opens, the banner drops in, banners rotate in the kept space
6. Subtitles: PASS: scene captions word by word from line 2 (the winners' own), 34 px, amber/red keywords
7. Voice: PASS: AUTO PREFLIGHT voice: fits; 6 sentences, 53 words, af_heart .86 (the winners' voice and speed); real voice pack on the local draft
8. Sound: PASS: thud per jump, tap when the mark finds its line, ticks while the code types, tap on "loads" and "put", taps on the chips; chord bed
9. Payoff: PASS: the banner drops into its kept space and no line moves; keep frame with banners rotating, uses chips and the send line
10. Facts: PASS: MDN min-height (mdn/content, read 22 Dec 2026)
11. Post data: PASS: captions.json showreel-92-textjump, channel web, postOn 2026-12-23 20:00, hidden true until the finish render; trial
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render run 51250090231 (finish=yes, parts=3, 23 Dec), Output QA PASS (issue #4501; WARN only: SPREAD + DEMO waived, FOCUS, MUTE, FLICKER), -14.0 LUFS, -2.6 dBTP; R2 v/showreel-92-textjump.mp4 (33 MB), v/ver/showreel-92-textjump-v1.mp4
14. Cuts: PASS: AUTO FLOW: cuts 0; cuts 0; one screen and its deck
15. Dead runs: PASS: AUTO FLOW: dead runs none; the mark reads on and banners rotate through the keep frame
16. Continuity: PASS: AUTO FLOW: continuity 36% (calm web line); one screen from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 60 of 60 animated elements have a cue (100%): ok; every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (web trial thread, 23 Dec): stills 0-21 s opened at 540x960: frame 0 card mid-jump under the question, every jump with the mark left behind in red, 0 px deck, code typed on the small card, kept space amber, banner drops with no line moving, keep frame chips + send line
PREMIUM: animation 8/10 (five jumps with the mark hunting, the winners' screen scale moves, space opens, drop, rotating banners), cleanliness 8/10 (one screen, one deck, one accent), premium 8/10 (the November winners' type and colour)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 250 px at 1080 wide, 6.0x the median word (40 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.6 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.48
- LAB ticks: 0.13 high-band ticks a second against 1.70 picture actions a second; 38 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +22 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +7.6 dB, mostly the voice)
- LAB effects against voice: +0.3 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 300 deg, saturation 9 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +22 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.13 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

## CRITIC + BAR, November look, local draft 26598f42 on 248244a6 (craft thread, 23 Dec 2026 ~10:20 IST)
Round 1 (df814f5e) BELOW: banner's second line half-cut and over the article at 3.2 / 7 s, code wrapped on two lines, empty deck at ~17 s, faint 12 px send line. Round 2 checked on the builder's full-size frames (3.2, 7, 8, 12, 16.5, 17, 17.5, 21.5 s) and the draft at 0.2 s steps through 2.6-3.8 s: the banner line waits for its room, the code is one line, the Ads pill lands as 80 px leaves, the send line is 18 px paper. Look by eye vs web-19-numbers: flat ground, one amber accent, red only on the fault and the counter; every spoken word reads at phone size (card at .62 waived per spec). The line and the counter move on every voice line. Note, not blocking: during the hook-to-card rise (~2.8-3.0 s) the rising card passes over the first caption word and the "0 px" deck for about 0.3 s; starting the caption and the deck 0.2 s later would make it clean.
BAR: HOLDS vs web-19-numbers + web-82-signpad (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-23): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-92-textjump.bar.jpg
CRITIC: READY (craft thread, 2026-12-23, November look local draft 26598f42 on 248244a6)
PREFLIGHT-ALL: PASS 26598f42 (showreel-92-textjump, local draft-local preflight-all with the real voice pack)
