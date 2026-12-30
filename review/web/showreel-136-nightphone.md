# showreel-136-nightphone (main web reel no number, post Thu 31 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: in bed you switch dark mode on, the page goes dark, and four boxes still glare: the date, the list, the tick box and the scroll bar are drawn by the browser, and nobody told it to go dark; color-scheme: dark tells it.
  New words since 29 Dec 12:00 IST (the client: a viewer must know the place first): you book a cabin in bed, dark mode is on, four boxes still glare. Stands against showreel-125-darkhalf (approved), which goes up instead if this one is not approved by the slot.
CLIENT'S WORDS: 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"; 27 Dec 10:47 IST "Based on the audits, are we reworking our reels by any chance?"
- Scene: scripts/explainer/136-nightphone.html, one real phone on a duvet, modelled and lit in 3D (scripts/blender/nightphone.py); each white part throws its own light on the folds.
TRIED AND REJECTED: the same reel on a flat card (125-darkhalf): the white parts were only a block in a card. Kept away from Nº 19 and Nº 44 (the flash while a page loads): no loading, a standing page.

## LOCKED
- the phone and duvet never move and run off the picture on purpose (qa.edges_ok); all four boxes stay bright from the first frame until the fix; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (27 Dec): Chromium 159, a page with a dark background: date field, text field, select, checkbox, button, textarea and scroll bar are all white; with :root { color-scheme: dark } all of them are dark. MDN browser-compat-data 8.1.14: Chrome 81, Edge 81, Firefox 96, Safari 13.
DO NOT SAY: that it recolours parts you styled yourself.
SCOUT: DONE 27 Dec

## SCRIPT
SCRIPT: TIMED 29 Dec 58 words, 21.86 s, 2.65 w/s (af_heart .87)
SCRIPT: You book a cabin in bed; why does it still glare? Dark mode is on, but four boxes shine at you. The app darkened its page. The boxes are drawn by the browser, and nobody told it to go dark. Here's the fix: color scheme, dark. Now the boxes go dark. Send this to whoever built that app.

## GATE (18 items)
1. Topic: PASS: a fix every dark page needs; forms are saved 12 and dark mode is asked for often
2. Frame 0: PASS: a light booking page on a phone in bed at night, a finger about to switch dark mode on
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the switch turns the page dark, each bright box is marked, then they and the room go dark one by one
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: tell the browser it is dark
10. Facts: PASS: MDN color-scheme; both states seen in Chromium 159, 27 Dec
11. Post data: PASS: captions.json showreel-136-nightphone, channel web, postOn 2026-12-30 14:00, hidden true until the finish render; series label only, no number
12. Review file: PASS: this file
13. After the render: PASS: rendered with the new opening and words (run 52487129316), sound gate -14.0 LUFS, every word heard; frames compared with a clean capture; promoted to v/showreel-136-nightphone.mp4 (run 52490026704)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same cabin page from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 29 Dec): 24 stills across the reel opened
WAIVED: BULK RENDER-SIZE-BULK TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (BULK for this reel only: coordinator's decision of 29 Dec 12:17 IST for the version with the dark mode switch (0.8 s light page, then four bright boxes), renewing the one of 10:52 IST for the version before: the bright areas are the fault the reel is about. The client has not spoken about this check or this film; their words that leave such calls to the studio: 23 Dec 20:33 IST "all of the reels are looked at, not by the rules, but by you", 29 Dec 11:06 IST "I'm giving you all the liberty". The client still approves the finished reel in the app. Others: owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 114 px at 1080 wide, 1.7x the median word (68 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.1 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.56
- LAB ticks: 0.46 high-band ticks a second against 2.45 picture actions a second; 50 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -4 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -17.2 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +8.8 dB, mostly the voice)
- LAB effects against voice: -17.5 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -37 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 213 deg, saturation 51 %))
- OWNERCHECK N7 PASS: median move 0.35 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -4 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 50 % of actions have a hit, 0.46 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 7830b1fd voice 81886635cefa (showreel-136-nightphone; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T06:51Z, 127 s)
UI CLEAN: FAIL SIZES 6 text sizes in the hero UI (32/38/42/44/46/56 px); SMALL 1 hero UI text(s) under 36 px at 1080 (#clk 32); EDGES #dev pieces start 83 / 101 / 132 / 154 / 232 / 462 px in; RIM #dev edge 8 px at 1080; SIZES 8 text sizes in the hero UI (32/38/40/42/44/46/56/108 px); COVERED 5 text(s) of #dev ("2 nights $240", "$240") sit under another card at rest; SIZES 7 text sizes in the hero UI (32/38/42/44/46/56/62 px)
SCRIPT CLEAR: PASS (showreel-136-nightphone; 2026-12-29T06:50Z)
HERO IDLE: FAIL HERO STILL 1.1-8.0 s; HERO STILL 13.4-17.4 s
HERO ACTS: FAIL HERO STANDS 2.0-4.8 s
