# showreel-151-nightglare (main web reel no number, post Thu 31 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: in bed, dark mode on, four boxes still glare. You turn the brightness down and can not read the page; you turn it up and the boxes glare again. color-scheme: dark tells the browser the page is dark, and all four go dark too.
  136-nightphone made again after the audit of 30 Dec 2026 (its picture hardly moved from 1 to 4.6 s and the boxes went dark at 18 s): something new at 4, 7, 11, 14 and 16 s. Stands beside showreel-136-nightphone (approved), which goes up if this one is not approved by the slot.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/151-nightglare.html, one real phone on a duvet, modelled and lit in 3D (scripts/blender/nightphone.py); each white part throws its own light on the folds.
TRIED AND REJECTED: explaining who draws the boxes (136-nightphone): nine seconds of labels. the same reel on a flat card (125-darkhalf): the white parts were only a block in a card. Kept away from Nº 19 and Nº 44 (the flash while a page loads): no loading, a standing page.

## LOCKED
- the phone and duvet never move and run off the picture on purpose (qa.edges_ok); the four boxes are as bright as the brightness slider says until the fix; words and boxes dim alike, as on a real phone; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (27 Dec): Chromium 159, a page with a dark background: date field, text field, select, checkbox, button, textarea and scroll bar are all white; with :root { color-scheme: dark } all of them are dark. MDN browser-compat-data 8.1.14: Chrome 81, Edge 81, Firefox 96, Safari 13.
DO NOT SAY: that it recolours parts you styled yourself.
SCOUT: DONE 27 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 47 words, 18 s, 2.61 w/s (af_heart .87)
SCRIPT: You book a cabin in bed; why does it still glare? Turn the brightness down, and you can't read it. Turn it up, and four boxes glare again. Here's the fix: tell the browser it's dark. Now the boxes go dark. Book the cabin, and good night.

## GATE (18 items)
1. Topic: PASS: a fix every dark page needs; forms are saved 12 and dark mode is asked for often
2. Frame 0: PASS: a light booking page on a phone in bed at night, a finger about to switch dark mode on
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the switch, brightness down, brightness up, the rule, the boxes dark one by one, the cabin booked, the phone dims
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: tell the browser it is dark
10. Facts: PASS: MDN color-scheme; both states seen in Chromium 159, 27 Dec
11. Post data: PASS: captions.json showreel-151-nightglare, channel web, postOn 2026-12-31 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: PASS: run 52666238876: 47 of 47 words heard, -14.0 LUFS, true peak -2.7; pictures and words looked through (every-second sheet, four full frames, coordinator 30 Dec 08:45 IST)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same cabin page from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec): 18 stills across the reel opened

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 118 px at 1080 wide, 1.7x the median word (64 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.4 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.57
- LAB ticks: 0.41 high-band ticks a second against 2.08 picture actions a second; 41 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -5 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -16.4 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +12.4 dB, mostly the voice)
- LAB effects against voice: -12.9 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 212 deg, saturation 46 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -5 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 41 % of actions have a hit, 0.41 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS df2f5d21 voice b4067935efb6 (showreel-151-nightglare; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T02:39Z, 83 s)
UI CLEAN: FAIL SIZES 6 text sizes in the hero UI (37/38/42/44/46/56 px); EDGES #dev pieces start 83 / 101 / 132 / 154 / 232 / 462 px in; SIZES 7 text sizes in the hero UI (37/38/42/44/46/50/56 px); COVERED 4 text(s) of #dev ("2 nights $240", "$240") sit under another card at rest; COVERED 2 text(s) of #dev ("Book", "Brightness") sit under another card at rest; COVERED 2 text(s) of #dev ("Book", "; COVERED 3 text(s) of #dev ("Book", "; EDGES #dev pieces start 83 / 101 / 132 / 154 / 232 / 350 / 462 px in
SCRIPT CLEAR: FAIL REPEAT
HERO IDLE: FAIL HERO STILL 1.1-5.3 s
HERO ACTS: FAIL HERO ACTS 71 %
