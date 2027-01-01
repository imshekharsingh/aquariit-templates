# showreel-176-columnjump (main web reel no number, post Thu 7 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: one table of orders with Next under it. Every tap moves the column edges, because each column fits its longest entry. With a fixed table layout the edges stay and long names end in dots.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/176-columnjump.html; the edges are measured from real tables in the page.
TRIED AND REJECTED: the card that shakes under the mouse: phone viewers have no mouse.

## LOCKED
- the City column jumps about 110 px at 1.3 s

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (1 Jan): MDN table-layout: auto fits the content, fixed takes the widths from the table, the columns or the first row. Tried in Chromium 159 and in Safari's engine (WebKitGTK 2.52) at 390 px: City starts at 124, 232 and 98 px on three pages, with fixed at 134 on all.
DO NOT SAY: that one line gives the dots: three more lines do, and the picture says so.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 1 Jan 44 words, 18.5 s, 2.37 w/s (af_heart .86)
SCRIPT: Why do your columns jump on every page? You tap Next, and every edge moves. Each column stretches to fit its longest entry. The fix: a fixed table layout. Now the columns stay, and long names end in dots. Works on orders and members.

## GATE (18 items)
1. Topic: PASS: tables with pages are a part builders have in most projects; the columns are named in the title
2. Frame 0: PASS: the question and a full table
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the edges jump, once more slowed down and marked as such
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the rows change, the edges hold
10. Facts: PASS: MDN, and tried in Chromium and Safari's engine
11. Post data: PASS: captions.json showreel-176-columnjump, channel web, postOn 2027-01-07 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: pending
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one table from the first frame to the last
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 1 Jan): 18 stills across the reel opened
PREFLIGHT-ALL: PASS 52591d51 (showreel-176-columnjump, 23 s)

## LAB lines (2027-01-01, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 178 px at 1080 wide, 3.0x the median word (58 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.5 s - inside the rule (1.5 s); references about 2.3 s; still share 0.46
- LAB ticks: 0.36 high-band ticks a second against 7.18 picture actions a second; 20 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +22 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -17.5 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +10.6 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -33 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 212 deg, saturation 53 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +22 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 20 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 52591d51 voice 3aa63cc5247d (showreel-176-columnjump; preflight-all + draft checks at 540x960 30 fps, real voice; 2027-01-01T06:47Z, 202 s)
UI CLEAN: FAIL HEAVY 17 of 17 hero UI texts at 700+; RIM #dev edge 4 px at 1080
SCRIPT CLEAR: FAIL LABEL
HERO IDLE: PASS (showreel-176-columnjump; 2027-01-01T06:47Z)
HERO ACTS: FAIL HERO ACTS 56 %; HERO STANDS 12.0-17.5 s
