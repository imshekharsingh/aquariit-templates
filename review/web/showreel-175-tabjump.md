# showreel-175-tabjump (main web reel no number, post Wed 6 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: one product page with three tabs, scrolled until the tabs are at the top. A tap on a short tab, and the tabs drop away from the thumb; a red frame marks where they were. With one screen of height under them they stay.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/175-tabjump.html; everything is drawn by the scene.
TRIED AND REJECTED: the card that shakes under the mouse: phone viewers have no mouse.

## LOCKED
- the tabs drop 300 px away from the thumb at 1.8 s

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (1 Jan): MDN min-height and svh. Tried in Chromium 159 and in Safari's engine (WebKitGTK 2.52), 390 x 780: without the line the tabs land 400 px lower and stay there when you go back; with min-height: 100svh they don't move.
DO NOT SAY: that it happens on every tab: only when the opened tab is shorter than the screen.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 1 Jan 49 words, 19.0 s, 2.58 w/s (af_heart .86)
SCRIPT: Why do your tabs jump when you tap one? You tap Reviews, and they drop away. That tab is short, so the page shrinks and slides down. The fix: make it at least one screen tall. Now the tabs stay under your thumb. Works on profiles, shops and settings.

## GATE (18 items)
1. Topic: PASS: tabs are a part builders have in most projects; named in the title
2. Frame 0: PASS: the question, a tent photo and the tabs below it
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the page is scrolled, then the tabs drop; once more slowed down and marked as such
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the same taps, the tabs hold
10. Facts: PASS: MDN, and tried in Chromium and Safari's engine
11. Post data: PASS: captions.json showreel-175-tabjump, channel web, postOn 2027-01-06 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: pending
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one page from the first frame to the last
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 1 Jan): 18 stills across the reel opened
PREFLIGHT-ALL: PASS f9cced02 (showreel-175-tabjump, 22 s)

## LAB lines (2027-01-01, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 212 px at 1080 wide, 3.7x the median word (58 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.40
- LAB ticks: 0.20 high-band ticks a second against 2.35 picture actions a second; 24 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +42 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.2 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +10.8 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -33 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 205 deg, saturation 42 %))
- OWNERCHECK N7 PASS: median move 0.30 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +42 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 24 % of actions have a hit, 0.20 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS f9cced02 voice 82f89609b5f9 (showreel-175-tabjump; preflight-all + draft checks at 540x960 30 fps, real voice; 2027-01-01T05:44Z, 78 s)
UI CLEAN: FAIL RIM #dev edge 4 px at 1080; CUT 3 piece(s) of #dev (div.hero, div) sliced by its edge; WEIGHTS 700/900 in the hero UI; HEAVY 5 of 5 hero UI texts at 700+; CUT 2 piece(s) of #dev (div, div) sliced by its edge; CUT 1 piece(s) of #dev (div.hero) sliced by its edge
SCRIPT CLEAR: FAIL LABEL
HERO IDLE: PASS (showreel-175-tabjump; 2027-01-01T05:43Z)
HERO ACTS: PASS (showreel-175-tabjump; 2027-01-01T05:43Z)
