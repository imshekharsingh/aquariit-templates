# showreel-124-popvanish (main web reel Nº 90, post Fri 1 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: you gave the popup a fade, but on close it turns to display: none in the first frame, so the fade is never seen; allow-discrete keeps it until the fade is over.
  Takes the day of showreel-108-flipback once the client approves it; coordinator, 27 Dec, after the saves reading.
CLIENT'S WORDS: 27 Dec 10:47 IST "Based on the audits, are we reworking our reels by any chance?"
- Scene: scripts/explainer/124-popvanish.html, house look web-nov-classic, amber accent.
TRIED AND REJECTED: a list of restaurants behind the popup (its words were crossed by the outline and the fade): a map without words instead.

## LOCKED
- the November look; opens softly, closes in one frame; the first close after the fix is slowed down and says so; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (27 Dec): Chromium 159: a dialog with transition: opacity .4s and @starting-style opens over .4 s, and is display none 1 ms after close(). With transition: .4s allow-discrete its opacity runs 1, .59, .20, .04 and only then display none. MDN browser-compat-data 8.1.14: display transitions in Chrome 117, Edge 117, Safari 18; not in Firefox (closes at once).
DO NOT SAY: that it works in every browser, or that allow-discrete alone fades it in (that is @starting-style, Nº 03).
SCOUT: DONE 27 Dec

## SCRIPT
SCRIPT: TIMED 27 Dec 57 words, 22.27 s, 2.56 w/s (voice pack ba88e404e33a, af_heart .86)
SCRIPT: Why does your popup vanish; when you close it? You gave it a fade, and it opens softly. But on close, it turns to display none right away, so nobody sees the fade. Here's the fix: add allow discrete to the transition. Now the popup stays until the fade is done. Works on popups, menus and messages.

## GATE (18 items)
1. Topic: PASS: popups and menus are among the web topics saved most (27 Dec reading, 39 per 1,000 reached); sequel to Nº 03
2. Frame 0: PASS: the popup stands on the map; it is gone in one frame at .55 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: opens over .4 s, gone in one frame; after the fix it sinks and fades
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: close it as softly as you open it
10. Facts: PASS: MDN transition-behavior and dialog; both states measured in Chromium 159, 27 Dec
11. Post data: PASS: captions.json showreel-124-popvanish, channel web, postOn 2027-01-01 14:00, hidden true until the finish render; series Nº 90
12. Review file: PASS: this file
13. After the render: PASS: rendered with the new opening as a preview (run 52085079355), sound gate -14 LUFS, every word heard; every frame compared with a clean capture, no wrong patch; promoted to v/showreel-124-popvanish.mp4
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same map and popup from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 27 Dec): 24 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

LOCAL DRAFT: PASS cc3bfccf voice ba88e404e33a (showreel-124-popvanish; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-28T12:48Z, 141 s)
UI CLEAN: PASS (showreel-124-popvanish; 2026-12-28T12:47Z)
SCRIPT CLEAR: PASS (showreel-124-popvanish; 2026-12-28T12:47Z)
HERO IDLE: PASS (showreel-124-popvanish; 2026-12-28T12:47Z)
HERO ACTS: FAIL HERO ACTS 73 %; HERO STANDS 0.0-2.8 s

## LAB lines (2026-12-28, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 138 px at 1080 wide, 1.8x the median word (72 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 4.4 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.38
- LAB ticks: 0.17 high-band ticks a second against 1.49 picture actions a second; 11 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +48 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -18.8 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +7.4 dB, mostly the voice)
- LAB effects against voice: -6.9 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 230 deg, saturation 18 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 FAIL: hit offset +48 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 FAIL: only 11 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
