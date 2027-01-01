# showreel-177-barback (main web reel no number, post Fri 8 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: photos go up one after another under one large bar. At every new photo the number says 0 % while the bar still runs back from full. Without a transition on that one step it starts empty.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/177-barback.html; everything is drawn in the page.
TRIED AND REJECTED: the price that breaks onto two lines: a trial shows it on 5 Jan.

## LOCKED
- the number says 0 % while a striped bar runs back, at 1.35 s

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (1 Jan): MDN CSS transitions: a transition runs on every change of the property. Tried in Chromium 159 and in Safari's engine (WebKitGTK 2.52): with the transition the bar reads 300, 260, 77, 14, 0 px after the step to 0; with .start 300, 0, 0, 0. The caption's JS too; without its offsetWidth line the bar still runs back.
DO NOT SAY: that CSS alone does it: the class has to be set for that step, and the picture says the JS is in the caption.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 1 Jan 45 words, 19.1 s, 2.36 w/s (af_heart .86)
SCRIPT: Why does your progress bar run backwards? One photo is done, the next one starts, and the bar slides back. The browser animates every change, even the jump to zero. The fix: no transition at the start. Now it starts empty. Works on playlists too.

## GATE (18 items)
1. Topic: PASS: a progress bar is a part builders have in most projects; named in the title
2. Frame 0: PASS: the question, a photo and a bar at 64 %
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the bar runs back, twice more slowed down and marked as such
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the next photos start with an empty bar
10. Facts: PASS: MDN, and tried in Chromium and Safari's engine
11. Post data: PASS: captions.json showreel-177-barback, channel web, postOn 2027-01-08 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: pending
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one upload from the first frame to the last
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 1 Jan): 18 stills across the reel opened
PREFLIGHT-ALL: PASS 45c4ff00 (showreel-177-barback, 23 s)

## LAB lines (2027-01-01, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 116 px at 1080 wide, 1.7x the median word (68 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.27
- LAB ticks: 0.35 high-band ticks a second against 2.78 picture actions a second; 11 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +6 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -18.5 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +10.7 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -33 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 210 deg, saturation 50 %))
- OWNERCHECK N7 PASS: median move 0.35 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +6 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 11 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 45c4ff00 voice a73e0e817c90 (showreel-177-barback; preflight-all + draft checks at 540x960 30 fps, real voice; 2027-01-01T07:24Z, 83 s)
UI CLEAN: FAIL EDGES #dev pieces start 32 / 44 / 574 px in; RIM #dev edge 4 px at 1080; HEAVY 3 of 5 hero UI texts at 700+
SCRIPT CLEAR: FAIL LABEL
HERO IDLE: PASS (showreel-177-barback; 2027-01-01T07:23Z)
HERO ACTS: PASS (showreel-177-barback; 2027-01-01T07:23Z)
