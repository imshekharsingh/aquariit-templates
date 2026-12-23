# showreel-92-textjump (web TRIAL, post Wed 23 Dec 20:00 IST as an Instagram Trial by the client; replaces 89-readjump, which stays as the fallback)

## REEL CARD (studio-handover)
IDEA: same topic as 89-readjump (a late banner above an article shoves the line you're reading; fix min-height on the banner's box), rebuilt on the
  pattern of the three November winners (numbers wiggle Nº 09, stagger, overscroll): near-black flat ground, big left Bricolage title with one
  coloured word, one small screen that rises under it, one panel, mono labels, left captions, "The fix:" story, ~21 s at speed .86.
CLIENT'S WORDS: 23 Dec 08:57 IST "our animation hasn't changed much compared to these 3, and the color grading has gotten poor ... going back to the
  similar design approach, fonts, and a strategy"; 09:00 IST "rework today's trial reel and regular reel to go back to same pattern ... from today".
- New scene: scripts/explainer/92-textjump.html (from scripts/explainer/numbers.html, the 31 Oct winner's own source).
STEP: build, local draft, bar review, cloud draft, finish render, unhide. FALLBACK: 89-readjump (rendered, hidden) if this is not through by 18:30 IST.

SCRIPT: TIMED 23 Dec 52 words, 20.46 s, 2.54 w/s (voice pack 32a3e852b947, af_heart .86, gap .55; spoken 0.06-20.51 s, last word 1.9 s+ before the end)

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

LOCAL DRAFT: PASS df814f5e voice 32a3e852b947 (showreel-92-textjump; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-23T04:22Z, 107 s)
UI CLEAN: PASS (showreel-92-textjump; 2026-12-23T04:20Z)
SCRIPT CLEAR: PASS (showreel-92-textjump; 2026-12-23T04:20Z)
HERO IDLE: PASS (showreel-92-textjump; 2026-12-23T04:20Z)
HERO ACTS: PASS (showreel-92-textjump; 2026-12-23T04:20Z)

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
13. After the render: PENDING
14. Cuts: PASS: AUTO FLOW: cuts 0; cuts 0; one screen and its deck
15. Dead runs: PASS: AUTO FLOW: dead runs none; the mark reads on and banners rotate through the keep frame
16. Continuity: PASS: AUTO FLOW: continuity 36% (calm web line); one screen from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 60 of 60 animated elements have a cue (100%): ok; every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (web trial thread, 23 Dec): stills 0-21 s opened at 540x960: frame 0 card mid-jump under the question, every jump with the mark left behind in red, 0 px deck, code typed on the small card, kept space amber, banner drops with no line moving, keep frame chips + send line
PREMIUM: animation 8/10 (five jumps with the mark hunting, the winners' screen scale moves, space opens, drop, rotating banners), cleanliness 8/10 (one screen, one deck, one accent), premium 8/10 (the November winners' type and colour)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 216 px at 1080 wide, 5.4x the median word (40 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.1 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.45
- LAB ticks: 0.13 high-band ticks a second against 2.59 picture actions a second; 30 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +36 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +7.6 dB, mostly the voice)
- LAB effects against voice: +0.3 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 264 deg, saturation 16 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +36 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.13 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
