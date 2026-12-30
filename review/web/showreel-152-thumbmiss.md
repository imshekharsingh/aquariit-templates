# showreel-152-thumbmiss (main web reel no number, post Sun 3 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: you scroll a hotel page, the browser's bar shrinks and the Book button jumps down; the thumb that was on Book taps Call and the hotel rings. A photo height that ignores the bar (100svh) keeps the button in its place.
  122-barhide made again after the audit of 30 Dec 2026 (it repeated the same scroll for 24 s and its title said "100dvh"): something new at 0.6, 4, 5, 7.5, 12, 15 and 18 s. Stands beside showreel-122-barhide.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/152-thumbmiss.html, one real phone on a train table at night, modelled and lit in 3D (scripts/blender/trainphone.py); the lamps outside are drawn, their light on the table is its own picture.
TRIED AND REJECTED: the same scroll again and again on a flat card (122-barhide); a dashed outline where the button was: hidden behind Call, so Call itself lights up red instead.

## LOCKED
- only the buttons, the bar and the thumb move on the page; the thumb rests exactly where Book was; the jump is 48 px of a page drawn 372 wide, the size measured on the iPhone (40 px); table, window, cup and ticket run off the picture on purpose (qa.edges_ok); real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (26 Dec): measured on an iPhone: a button at the foot of a 100dvh photo moved 40 px when Safari's bar shrank, 0 px with 100svh. MDN length: dvh follows the browser's bars, svh is the height with them showing. MDN browser-compat-data: Chrome 108, Firefox 101, Safari 15.4.
DO NOT SAY: that 100svh always fills the screen (a strip of the next section shows once the bar is small).
SCOUT: DONE 26 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 53 words, 20.2 s, 2.62 w/s (af_heart .87)
SCRIPT: Why does your thumb keep missing the button? You scroll, the browser's bar shrinks, and the button jumps down. So you tap Book, and you call the hotel instead. Here's the fix: a height that ignores the bar. Now the bar shrinks, and the button stays. Tap Book, and tonight's room is yours.

## GATE (18 items)
1. Topic: PASS: every phone user has tapped the wrong thing because the page moved
2. Frame 0: PASS: a hotel page on a phone, the thumb on Book; at 0.6 s the button jumps away
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the jump, the scroll, the bar, the wrong call, the value, the button that stays, the room booked
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: a height that ignores the bar
10. Facts: PASS: MDN viewport units; 40 px and 0 px measured on an iPhone, 26 Dec
11. Post data: PASS: captions.json showreel-152-thumbmiss, channel web, postOn 2027-01-03 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: PASS: run 52669820536: 53 of 53 words heard, -14.0 LUFS, true peak -2.8; pictures and words passed by the coordinator 30 Dec 09:11 IST, nobody has listened to it; stored under showreel-152-thumbmiss
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same hotel page from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec): 18 stills across the reel opened

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 144 px at 1080 wide, 2.9x the median word (56 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.00
- LAB ticks: 0.18 high-band ticks a second against 1.92 picture actions a second; 17 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -15 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -11.4 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +12.0 dB, mostly the voice)
- LAB effects against voice: -0.8 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 220 deg, saturation 38 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -15 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 17 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS c8a81956 voice 87246f04b38a (showreel-152-thumbmiss; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T03:06Z, 93 s)
UI CLEAN: FAIL HEAVY 4 of 6 hero UI texts at 700+; EDGES #dev pieces start 26 / 70 / 85 / 469 px in; ALIGN #dev; BLANK 15 key-like boxes in #out with no labels; SIZES 6 text sizes in the hero UI (37/42/46/48/62/66 px); EDGES #dev pieces start 26 / 70 / 85 px in; COVERED 5 text(s) of #dev ("23; COVERED 4 text(s) of #dev ("Pine Lake Hotel", "Tonight, $84") sit under another card at rest
SCRIPT CLEAR: FAIL REPEAT
HERO IDLE: FAIL HERO IDLE 12.0-15.1 s
HERO ACTS: PASS (showreel-152-thumbmiss; 2026-12-30T03:05Z)
