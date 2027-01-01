# showreel-174-searchflip (main web reel no number, post Sun 3 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: one search screen: the right rows stand for a moment, then an older, slower answer replaces them. Two bars show which request came back last. With the older request aborted, the right rows stay.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/174-searchflip.html; everything is drawn by the scene.
TRIED AND REJECTED: a cat and a car racing to the list: the client wants the plain shape of our best films, no characters.

## LOCKED
- three right rows turn into three wrong ones at 0.7 s

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (1 Jan): MDN AbortController: abort() stops the fetch and the reading of its answer. The caption's code ran as it stands in Chromium 159 and in Safari's engine (WebKitGTK 2.52): without it the box says cat and the list shows the answer for ca, with it the cat rows stay.
DO NOT SAY: that this always happens: only when the older answer is the slower one.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 1 Jan 45 words, 18.5 s, 2.44 w/s (af_heart .86)
SCRIPT: Why does your search flip to the wrong results? The right answer shows up, then it's gone. Your app asked twice, and the older answer came last. The fix: abort the old request. Now only the newest answer counts. Works on search, filters and maps.

## GATE (18 items)
1. Topic: PASS: a search box is a part builders have in most projects; builders ask about it in forums (kirupa, April 2026)
2. Frame 0: PASS: the question and three light rows under the word cat
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the rows flip in one frame, the bars run, nothing else moves
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the cat rows stay; search, filters and maps light up
10. Facts: PASS: MDN, and tried in Chromium and Safari's engine
11. Post data: PASS: captions.json showreel-174-searchflip, channel web, postOn 2027-01-03 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 53116530436), -13.9 LUFS, every word heard; frames compared with a clean capture; promoted to v/showreel-174-searchflip.mp4 (run 53124737345)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one screen from the first frame to the last
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 1 Jan): 18 stills across the reel opened
PREFLIGHT-ALL: PASS a739f44e (showreel-174-searchflip, 22 s)

## LAB lines (2027-01-01, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 100 px at 1080 wide, 1.6x the median word (65 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.4 s - inside the rule (1.5 s); references about 2.3 s; still share 0.47
- LAB ticks: 0.31 high-band ticks a second against 3.87 picture actions a second; 35 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -9 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -17.5 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +8.4 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -33 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 211 deg, saturation 49 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -9 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 35 % of actions have a hit, 0.31 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS a739f44e voice 94fcb8397637 (showreel-174-searchflip; preflight-all + draft checks at 540x960 30 fps, real voice; 2027-01-01T05:06Z, 81 s)
UI CLEAN: FAIL HEAVY 4 of 4 hero UI texts at 700+; RIM #dev edge 4 px at 1080; MONO b "signal; SIZES 6 text sizes in the hero UI (37/40/72/74/80/88 px)
SCRIPT CLEAR: FAIL LABEL
HERO IDLE: PASS (showreel-174-searchflip; 2027-01-01T05:05Z)
HERO ACTS: PASS (showreel-174-searchflip; 2027-01-01T05:05Z)
