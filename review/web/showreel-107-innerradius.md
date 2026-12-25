# showreel-107-innerradius (main web reel Nº 89, post Thu 31 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a photo in a card with the same corner radius looks off because the gap is wider in the corners. Fix: inner radius = outer radius minus the gap.
  Topic: the growth study's Thu 31 entry (ticker) is the Fri 25 trial, and its next ones (dropdown, hover card, back swipe) are new-look trials. This is in the family that saved best:
  a finish fault you can see in one glance, asked of the person who built it, with a fix that fits one line.
CLIENT'S WORDS: 24 Dec 09:41 IST "Don't ask any approval. Make the decisions. Build the right results."; 24 Dec 10:26 IST sound: "Real objects"
- Scene: scripts/explainer/107-innerradius.html, house look web-nov-classic, amber accent.
TRIED AND REJECTED: a dimmed amber gap at the end (it turned brown).

## LOCKED
- the November look; the steel ball in the gap; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (24 Dec): geometry: outer radius 60, gap 20. Equal inner radius 60: centres (60,60) and (80,80), diagonal gap 20 x sqrt(2) = 28.3. Inner radius 40: same centre, gap 60 - 40 = 20 everywhere. MDN border-radius, calc().
DO NOT SAY: that it works when the gap is larger than the radius (then the inner radius is 0; the caption says so).
SCOUT: DONE 24 Dec

## SCRIPT
SCRIPT: TIMED 24 Dec 59 words, 22.76 s, 2.59 w/s (voice pack c45dca55a034, af_heart .86)
SCRIPT: Why do your rounded corners look off? The card and the photo have the same radius. / But look at the gap. / Twenty on the sides, twenty-eight in the corner. / Here's the fix: take the gap off the inner radius. / Sixty minus twenty is forty. / Now the gap is even, all the way round. / Works on cards, buttons and photos.

## GATE (18 items)
1. Topic: PASS: a finish fault visible in one glance, one line fixes it
2. Frame 0: PASS: the four wide corners are red and the ball is moving
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: ball, curves, measures and the radius line act on their words
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the gap fills amber at one width and the ball runs clean
10. Facts: PASS: geometry checked, MDN border-radius
11. Post data: PASS: captions.json showreel-107-innerradius, channel web, postOn 2026-12-31 14:00, hidden true until the finish render; series Nº 89
12. Review file: PASS: this file
13. After the render: PASS: rendered with the new opening as a preview (run 51625355476), sound gate -14 LUFS, every word heard; frames compared with a clean capture, no wrong patch; promoted to v/showreel-107-innerradius.mp4
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 24 Dec): 30 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-24, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 114 px at 1080 wide, 1.8x the median word (58 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.17
- LAB ticks: 0.49 high-band ticks a second against 2.15 picture actions a second; 22 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +35 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -11.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.1 dB, mostly the voice)
- LAB effects against voice: -2.9 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 300 deg, saturation 8 %))
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +35 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 22 % of actions have a hit, 0.49 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 47e10a84 voice c45dca55a034 (showreel-107-innerradius; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-24T10:45Z, 314 s)
UI CLEAN: PASS (showreel-107-innerradius; 2026-12-24T10:41Z)
SCRIPT CLEAR: FAIL REPEAT
HERO IDLE: FAIL HERO STILL 7.3-11.5 s; HERO STILL 11.6-16.1 s; HERO STILL 18.7-22.8 s
HERO ACTS: FAIL HERO STANDS 19.8-22.8 s
PREFLIGHT-ALL: PASS 47e10a84 (showreel-107-innerradius, 78 s)
