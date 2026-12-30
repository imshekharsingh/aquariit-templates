# showreel-158-popcornfall (main web reel no number, post Thu 7 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: three tubs of popcorn on a counter are the choices of an app. Your pick gets a frame, the frame needs room and pushes the others along until the large tub falls off the counter. An outline takes no room.
  Rework of 135-popcornpick (30 Dec audit): there the row moved by 6 px and nobody could see it; here the push has a consequence.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/158-popcornfall.html; the counter is one picture, the tubs and the loose corn are single pictures with a clear background (scripts/blender/snackcounter.py), moved by the scene.
TRIED AND REJECTED: 135's menu board with a 3 px border: the fault is too small and the words are a maker's.

## LOCKED
- the row stands at the left, a frame of thickness w pushes everything to its right by 2w; the counter runs off the picture on the left on purpose (qa.edges_ok); recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): MDN outline: an outline never takes up space, it is drawn outside of the element's content; a border is part of the box; Baseline, every major browser.
DO NOT SAY: that every border moves the row (box-sizing with a fixed width does not); that an outline replaces the focus ring.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 39 words, 14.5 s, 2.69 w/s (af_heart .87)
SCRIPT: Why does everything move when you pick one? Every pick gets a frame, and it pushes the rest, until the last one falls. Here's the fix: an outline; it takes no room. Now pick any size, and nothing moves.

## GATE (18 items)
1. Topic: PASS: everybody picks a size, a plan or a seat in an app
2. Frame 0: PASS: three real tubs, one framed; the first pick shoves the row at 0.16 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: three picks shove the row, the frame comes, it grows and pushes, the large tub tips and spills, the rule, three picks without a move
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: use an outline, it takes no room
10. Facts: PASS: MDN outline and border; support from MDN browser-compat-data
11. Post data: PASS: captions.json showreel-158-popcornfall, channel web, postOn 2027-01-07 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: PASS: run 52717008689: 39 of 39 words heard, -14.0 LUFS, true peak -2.7; pictures and words looked through (every-second sheet, four full frames, every frame against a clean copy; coordinator 30 Dec 15:25 IST)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same counter and tubs from 0 to the end; the fallen tub is back with the fix
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec): 18 stills across the reel opened

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 146 px at 1080 wide, 3.1x the median word (48 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.5 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.29
- LAB ticks: 0.30 high-band ticks a second against 3.04 picture actions a second; 33 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +21 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -14.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +11.8 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 220 deg, saturation 20 %))
- OWNERCHECK N7 PASS: median move 0.50 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +21 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 33 % of actions have a hit, 0.30 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS cea301a2 voice b2e0035090b4 (showreel-158-popcornfall; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T05:20Z, 238 s)
UI CLEAN: PASS (showreel-158-popcornfall; 2026-12-30T05:18Z)
SCRIPT CLEAR: PASS (showreel-158-popcornfall; 2026-12-30T05:18Z)
HERO IDLE: PASS (showreel-158-popcornfall; 2026-12-30T05:19Z)
HERO ACTS: PASS (showreel-158-popcornfall; 2026-12-30T05:19Z)
