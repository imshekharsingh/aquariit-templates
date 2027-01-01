# showreel-155-pricetorn (web trial, post Sun 10 Jan 12:00 IST)

## REEL CARD (studio-handover)
IDEA: the euro sign drops to the next line, so the paper tag tears; a bigger tart tears the second one. New version of 118-pricetear, which opened before the tear.
CLIENT'S WORDS: 30 Dec "But if audit suggests any expectation we will rework web reels, right?"
- Scene: scripts/explainer/155-pricetorn.html, house look web-nov-classic. Cakes: scripts/blender/caketart.py.
TRIED AND REJECTED: the old opening with a whole tag; the euro sign flying over the name; an XL tart at the same 18 euro (coordinator).

## LOCKED
- torn from frame 0 with a whole tag under it; the XL tart costs 26; one real space between number and sign; code last; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-30: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): measured in Chromium with Inter in a 276 px line: Cherry cake 24 and Lemon tart XL 26 break before the euro sign, Lemon tart 18 does not; with white-space: nowrap on the price all three stay whole. MDN white-space.
DO NOT SAY: that nowrap suits long text; the caption says it pushes the page sideways.
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 44 words, 17.0 s, 2.58 w/s (voice pack 9f4b29d81431, af_heart .85)
SCRIPT: Why does this price keep tearing in half? The line is full, so the euro drops to the next. Order the big tart, and that price tears. Here's the fix: keep the price in one piece. Now it moves down whole, and nothing breaks.

## GATE (18 items)
1. Topic: PASS: picking a cake in a shop app
2. Frame 0: PASS: the torn tag, the euro sign falling, a whole tag below
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the sign falls, jumps back once, drops again; the tart grows and tears; both prices move down whole
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .85
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: two whole price tags with the one line under them
10. Facts: PASS: MDN white-space; measured in Chromium 30 Dec
11. Post data: PASS: captions.json showreel-155-pricetorn, channel web, postOn 2027-01-05 12:00; trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: builder opened twelve frames and the cover of the stored film (second render), 30 Dec; 44 of 44 words heard, tart and tears with low confidence, -14.0 LUFS, true peak -2.8 dBTP; coordinator passed the frames; sound not heard by anyone
16. Continuity: PASS: the same card and two cakes from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every move has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 164 px at 1080 wide, 2.9x the median word (60 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 5.4 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.50
- LAB ticks: 0.35 high-band ticks a second against 1.11 picture actions a second; 0 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +161 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -5.3 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +15.4 dB, mostly the voice)
- LAB effects against voice: -12.6 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 208 deg, saturation 45 %))
- OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 FAIL: hit offset +161 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 0 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 7b2c2924 voice 9f4b29d81431 (showreel-155-pricetorn; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T03:53Z, 77 s)
UI CLEAN: FAIL HEAVY 6 of 6 hero UI texts at 700+
SCRIPT CLEAR: PASS (showreel-155-pricetorn; 2026-12-30T03:52Z)
HERO IDLE: PASS (showreel-155-pricetorn; 2026-12-30T03:52Z)
HERO ACTS: PASS (showreel-155-pricetorn; 2026-12-30T03:52Z)
WATCHED: OK (builder, 30 Dec): stills of the draft and twelve frames of the finished film; sound checked by meters only, nobody has listened to it
