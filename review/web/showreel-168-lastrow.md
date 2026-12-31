# showreel-168-lastrow (main web reel no number, post Thu 7 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: one party list: the Save button drops onto the last guest, Walter. Pull him up, let go to tap Invite, and he slips back: Saved, without Walter. As the last, sticky item of the list the button has its own space.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/168-lastrow.html; everything is drawn by the scene.
TRIED AND REJECTED: a second pull of the list and a scroll after the fix: muted viewers left there.

## LOCKED
- the Save button falls onto Walter's startled face in the first half second

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (31 Dec): MDN position: sticky keeps its space in the flow, fixed does not. The code shown ran in Chromium 159 and in Safari's engine (WebKitGTK 2.52): with the fixed button 8 of 76 px of the last row can be tapped, with the sticky one all 76.
DO NOT SAY: that nobody can tap the last name at all: while the list is held up a second finger can.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 31 Dec 39 words, 15.3 s, 2.55 w/s (af_heart .86)
SCRIPT: Your button sits on top of Walter. Pull him up, and he slips right back. Here's the fix: position sticky, last in the list. The list ends above it, and Walter is in. Works on carts, chats and settings.

## GATE (18 items)
1. Topic: PASS: a list with a button under it is a part builders have in their own projects; question found first, then the film (process test, 31 Dec)
2. Frame 0: PASS: the button hangs tilted over Walter, who looks startled
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: one fall, one pull, one tap, the button leaves and lands in its new place
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: Walter is invited; then the same place in a cart, a chat and settings
10. Facts: PASS: MDN, and tried in Chromium and Safari's engine
11. Post data: PASS: captions.json showreel-168-lastrow, channel web, postOn 2027-01-07 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: pending
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same list from 0 until the three examples
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 31 Dec): 18 stills across the reel opened
PREFLIGHT-ALL: PASS b21ebf88 (showreel-168-lastrow, 21 s)

## LAB lines (2026-12-31, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 90 px at 1080 wide, 2.0x the median word (50 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.27
- LAB ticks: 0.54 high-band ticks a second against 3.04 picture actions a second; 29 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +24 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -12.2 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads -2.3 dB, mostly the voice)
- LAB effects against voice: -6.2 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 210 deg, saturation 43 %))
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +24 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 29 % of actions have a hit, 0.54 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS b21ebf88 voice 476d064dde5e (showreel-168-lastrow; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-31T09:51Z, 75 s)
UI CLEAN: FAIL HEAVY 20 of 20 hero UI texts at 700+; RIM #dev edge 4 px at 1080; SIZES 6 text sizes in the hero UI (37/40/50/56/58/60 px)
SCRIPT CLEAR: PASS (showreel-168-lastrow; 2026-12-31T09:50Z)
HERO IDLE: PASS (showreel-168-lastrow; 2026-12-31T09:50Z)
HERO ACTS: PASS (showreel-168-lastrow; 2026-12-31T09:51Z)
