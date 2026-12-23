# showreel-98-photoflash (web TRIAL, post Sun 27 Dec 20:00 IST as an Instagram Trial by the client; experiment 7, sound: voice + soft UI clicks, no music bed)

## REEL CARD (studio-handover)
IDEA: on a dark photo feed each picture starts as a blank box, flashes a pale blank, then pops in; fix: give the image its shape first
  (aspect-ratio, MDN) and a background in the photo's own colour (MDN background-color shows behind the img until it is drawn), so the box is
  already the right size and tone and the photo fades in on top.
CLIENT'S WORDS: 23 Dec 06:32 IST "Until December 25th, don't ask me any questions on cost. Go ahead with it." (coordinator: build Fri 25-Sun 27 trials).
- New scene: scripts/explainer/98-photoflash.html (from 96-ticker.html, the November look, design/nov-look.md; same look as Sun's main reel 95-spinwobble, so the one variable vs our trials is the sound).
- Topic from the web study's Thu 7 Jan slot ("Photos flash white one by one as they load"; flash family 4,017); the 7 Jan main slot needs a new topic. Sunday also carries the 14:00 winner repost (26-longname).
TRIED AND REJECTED: none yet.
NEXT: bar review, cloud draft, finish render, unhide; posted-check ~20:30 IST Sun 27.
STEP: build, local draft, bar review, cloud draft, finish render, unhide.

SCRIPT: TIMED 23 Dec 52 words, 21.62 s, 2.41 w/s (voice pack b5f7e6c3ba2b, af_heart .86, gap .55; spoken 0.03-21.65 s)

## LOCKED
- experiment 7: no music bed at all; the voice plus a soft UI click on every change (a brighter click per flash, softer per fixed photo, ticks for the rule, taps on the chips) (design/trial-plan.json ladder; Ref 49 RS-49-7)
- the November look (design/nov-look.md): question hook that leaves ~3 s, one small card, amber accent, red on the fault only

## CLIENT
CLIENT NOTES: 0 of 0 hold (no draft yet)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1); no Good asked; Sun 27 web trial, experiment 7 (client 23 Dec 06:32 IST: go ahead)

## SCOUT
SCOUT (23 Dec): MDN aspect-ratio (developer.mozilla.org/docs/Web/CSS/Reference/Properties/aspect-ratio): sets a preferred width-to-height
  ratio, so the image's box has its size before the file arrives. MDN background-color: painted behind the content; on an img it shows until the
  picture is drawn. The 2 / 1 in the code matches the drawn tiles; the caption says to use the photo's real ratio.
DO NOT SAY: that browsers paint images white by default (the pale flash is the empty box / page placeholder); that this makes images load faster.
SCOUT: DONE 23 Dec

## SCRIPT
SCRIPT: Why do your photos flash white as they load? / Each one starts blank, flashes, then pops in. / On a dark page, every flash hurts your eyes. / Here's the fix: give each image its shape with aspect ratio, and a background in its own colour. / Now each photo fades in, calm and quiet. / Works on feeds, galleries and shops.

## GATE (18 items)
1. Topic: PASS: flash family (4,017): a feed every viewer scrolls; one fix; real CSS (MDN aspect-ratio, background-color)
2. Frame 0: PASS: AUTO SUBJECT FILL: 12% at frame 0 (the winners' small card at .62 under the question, design/nov-look.md); the photo card at .62 under the question, its photos already flashing in turn
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title and card inside x 34-506, captions at y 686 left, send line y 764
4. No overlap: PASS: AUTO OVERLAP: none; deck label above the captions; price pills inside the tiles
5. Motion: PASS: the feed reloads and each photo flashes in turn (red ring, HUD count); the card steps back for the code; the boxes keep their shape then wear their colour; the photos fade in with an amber ring; on "galleries" the photos swap places, on "shops" price pills drop in
6. Subtitles: PASS: scene captions word by word from line 2, 34 px, amber/red keywords
7. Voice: PASS: AUTO PREFLIGHT voice: fits; 6 sentences, af_heart .86 (the winners' voice and speed)
8. Sound: PASS: experiment 7: no bed; a click per flash, a softer click per fixed photo, ticks while the code types, taps on the chips
9. Payoff: PASS: the photos fade in on their own colour with no flash; keep frame with chips, the shop prices and the send line
10. Facts: PASS: MDN aspect-ratio + background-color (read 23 Dec 2026)
11. Post data: PASS: captions.json showreel-98-photoflash, channel web, postOn 2026-12-27 20:00, hidden true until the finish render; trial
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING
14. Cuts: PASS: AUTO FLOW: cuts 0; one screen and its deck
15. Dead runs: PASS: AUTO FLOW: dead runs none; a reload every few seconds
16. Continuity: PASS: AUTO FLOW: continuity 65% (calm web line); one screen from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; each flash is .3 s on one tile, staggered (not a full-frame strobe)
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 60 of 60 animated elements have a cue (100%): ok; every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (web trial thread, 23 Dec): stills 0-23 s opened at 540x960: the card under the question with photos flashing in turn, red rings, 4 flashes deck, the code with the caret and highlight, the boxes in their colours, the calm fade with amber rings, photos swapping, prices, send line clear
PREMIUM: animation 8/10 (staggered flashes, colour-first boxes, the swap and the prices), cleanliness 8/10 (one screen, one deck, one accent), premium 8/10 (the November winners' type and colour; duotone drawn photos)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

LOCAL DRAFT: FAIL 0b49c443 PACE 7.4s 2 problem(s): sentence over 4.5 words/s (a short line over 4.0), not heard, or a pause out of range: "On a dark page, every flash hurts your eyes." 4.41 words/s at 7.4 s; "Now t
UI CLEAN: PASS (showreel-98-photoflash; 2026-12-23T09:21Z)
SCRIPT CLEAR: PASS (showreel-98-photoflash; 2026-12-23T09:21Z)
HERO IDLE: PASS (showreel-98-photoflash; 2026-12-23T09:21Z)
HERO ACTS: PASS (showreel-98-photoflash; 2026-12-23T09:21Z)
PREFLIGHT-ALL: PASS 0b49c443 (showreel-98-photoflash, 45 s)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB all: not measured (lab failed: TypeError: unsupported format string passed to NoneType.__format__)
- LAB keyword jump: not measured (lab failed)
- LAB still gap: not measured (lab failed)
- LAB ticks: not measured (lab failed)
- LAB sound timing: not measured (lab failed)
- LAB hits over bed: not measured (lab failed)
- LAB effects against voice: not measured (lab failed)
- LAB bed under voice: not measured (lab failed)
- LAB ground hue: not measured (lab failed)
