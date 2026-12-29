# showreel-136-nightphone (main web reel Nº 88, post Wed 30 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: the page is painted dark, but the date, the list, the tick box and the scroll bar are drawn by the browser, which thinks the page is light; color-scheme: dark tells it.
  Same words, voice and number as showreel-125-darkhalf (approved), which goes up instead if this one is not approved by the slot.
CLIENT'S WORDS: 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"; 27 Dec 10:47 IST "Based on the audits, are we reworking our reels by any chance?"
- Scene: scripts/explainer/136-nightphone.html, one real phone on a duvet, modelled and lit in 3D (scripts/blender/nightphone.py); each white part throws its own light on the folds.
TRIED AND REJECTED: the same reel on a flat card (125-darkhalf): the white parts were only a block in a card. Kept away from Nº 19 and Nº 44 (the flash while a page loads): no loading, a standing page.

## LOCKED
- the phone and duvet never move and run off the picture on purpose (qa.edges_ok); all four parts are white from the first frame (coordinator, 29 Dec); real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (27 Dec): Chromium 159, a page with a dark background: date field, text field, select, checkbox, button, textarea and scroll bar are all white; with :root { color-scheme: dark } all of them are dark. MDN browser-compat-data 8.1.14: Chrome 81, Edge 81, Firefox 96, Safari 13.
DO NOT SAY: that it recolours parts you styled yourself.
SCOUT: DONE 27 Dec

## SCRIPT
SCRIPT: TIMED 27 Dec 54 words, 20.73 s, 2.60 w/s (voice pack b9ecda3c6e39, af_heart .86)
SCRIPT: Why is half of your dark page; still white? You painted the background. But the date, the list and the tick box are drawn by the browser, and it thinks your page is light. Here's the fix: color scheme, dark. Now the browser draws them dark too. Works on fields, lists and scroll bars.

## GATE (18 items)
1. Topic: PASS: a fix every dark page needs; forms are saved 12 and dark mode is asked for often
2. Frame 0: PASS: a dark booking page on a phone in a dark room, its four parts glaring white from the first frame
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the glare settles, each white part is marked as it is named, then they and the room go dark one by one
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: tell the browser it is dark
10. Facts: PASS: MDN color-scheme; both states seen in Chromium 159, 27 Dec
11. Post data: PASS: captions.json showreel-136-nightphone, channel web, postOn 2026-12-30 14:00, hidden true until the finish render; series Nº 88
12. Review file: PASS: this file
13. After the render: pending: not rendered yet
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same cabin page from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 29 Dec): 24 stills across the reel opened
WAIVED: BULK RENDER-SIZE-BULK TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (BULK for this reel only, in this version: coordinator's decision of 29 Dec 10:52 IST, not the client's approval: the white boxes are the fault the reel is about; the client has not spoken about this check, he leaves look choices to the studio (27 Dec 10:56 IST: "on all of the channels, you can decide. I have left it to you"). Others: owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
PREFLIGHT-ALL: PASS 7022bce5 (showreel-136-nightphone, 32 s)

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 80 px at 1080 wide, 1.9x the median word (55 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.47
- LAB ticks: 0.44 high-band ticks a second against 2.35 picture actions a second; 36 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +10 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -17.3 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +11.8 dB, mostly the voice)
- LAB effects against voice: -0.9 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 216 deg, saturation 33 %))
- OWNERCHECK N7 PASS: median move 0.38 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +10 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 36 % of actions have a hit, 0.44 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 7022bce5 voice b9ecda3c6e39 (showreel-136-nightphone; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T05:24Z, 97 s)
UI CLEAN: FAIL SMALL 1 hero UI text(s) under 36 px at 1080 (#clk 32); EDGES #dev pieces start 101 / 132 / 154 / 232 px in; RIM #dev edge 8 px at 1080; SIZES 6 text sizes in the hero UI (32/38/40/44/56/108 px); COVERED 2 text(s) of #dev ("dark", "Your colours") sit under another card at rest; COVERED 1 text(s) of #dev ("; COVERED 2 text(s) of #dev ("; COVERED 1 text(s) of #dev ("Fields") sit under another card at rest; COVERED 3 text(s) of #dev ("Fields", "Lists") sit under another card at rest
SCRIPT CLEAR: PASS (showreel-136-nightphone; 2026-12-29T05:23Z)
HERO IDLE: FAIL HERO STILL 0.1-4.3 s
HERO ACTS: PASS (showreel-136-nightphone; 2026-12-29T05:23Z)
