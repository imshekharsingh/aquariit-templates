# showreel-157-taxiprice (main web reel no number, post Thu 14 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: an old taxi meter counts and its number wheels hold still; the same fare in the app jumps sideways with every change, because a 1 is thin and an 8 is wide. tabular-nums gives every number the same width.
  A shaking number was the start of our numbers films (09, 93); here with a real object that shows the remedy by itself.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/157-taxiprice.html; meter, dashboard and phone are one picture (scripts/blender/taximeter.py), the wheels are HTML set into the meter's window, the widths of the figures are measured from the font.
TRIED AND REJECTED: a Pay button that moves away from the finger: too close to 152 (coordinator, 30 Dec: it must look clearly different or the price carries the film alone).

## LOCKED
- meter and app always show the same fare; the price is centred and jumps by the real widths of the figures; phone runs off the picture on purpose (qa.edges_ok); the clicks are our recorded keys (key1, key2: CC0, scripts/blender/recordings/SOURCES.md), no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): MDN font-variant-numeric: tabular-nums = the set of figures where all numbers are of the same size; Baseline, every major browser. Inter's default figures are proportional (measured in the scene).
DO NOT SAY: that it works in every font (the font needs such figures); that every app gets this wrong.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 56 words, 22.1 s, 2.53 w/s (af_heart .87)
SCRIPT: Why does this price keep shaking? The taxi's meter counts just as fast, and holds still. A one is thin, an eight is wide; each change pushes the rest. On the meter, each number has its own slot. Here's the fix: give every number the same width. Now the price holds still, all the way home.

## GATE (18 items)
1. Topic: PASS: everybody has watched a price or a timer jitter on a phone
2. Frame 0: PASS: the taxi meter and the app's price side by side; the wheels roll and the price jumps from 0.1 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: fare counts, counts again, thin and wide are framed, one change pushes the price, the slots light up, the rule, both hold still, home
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: give every number the same width
10. Facts: PASS: MDN font-variant-numeric; support from MDN browser-compat-data
11. Post data: PASS: captions.json showreel-157-taxiprice, channel web, postOn 2027-01-14 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: pending: not rendered yet
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same taxi and the same fare from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec): 18 stills across the reel opened

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 290 px at 1080 wide, 3.8x the median word (76 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.1 s - inside the rule (1.5 s); references about 2.3 s; still share 0.20
- LAB ticks: 0.42 high-band ticks a second against 5.54 picture actions a second; 46 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +15 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -15.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +11.0 dB, mostly the voice)
- LAB effects against voice: +0.6 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 218 deg, saturation 48 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +15 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 46 % of actions have a hit, 0.42 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS a8d889b2 voice 0f62602e1407 (showreel-157-taxiprice; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T10:07Z, 139 s)
UI CLEAN: FAIL HEAVY 7 of 8 hero UI texts at 700+
SCRIPT CLEAR: PASS (showreel-157-taxiprice; 2026-12-30T10:06Z)
HERO IDLE: PASS (showreel-157-taxiprice; 2026-12-30T10:06Z)
HERO ACTS: FAIL HERO ACTS 48 %; HERO STANDS 0.0-3.3 s; HERO STANDS 5.8-8.5 s; HERO STANDS 10.5-14.0 s
