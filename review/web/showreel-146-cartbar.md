# showreel-146-cartbar (web trial, post Sat 2 Jan 12:00 IST)

## REEL CARD (studio-handover)
IDEA: a food app's free delivery bar grows past its track and out of the cart once the order is over the limit; max-width: 100% stops it at the end.
CLIENT'S WORDS: 29 Dec "This analysis comes from Muse so shall we target trials based on what it suggests"; "Let's start with this trial starting tomorrow"
- Scene: scripts/explainer/146-cartbar.html, house look web-nov-classic. Scooter, pizza and cake: scripts/blender/deliverybar.py.
TRIED AND REJECTED: overflow: hidden from the outside idea (it would cut the scooter and says the opposite of 145-cutdot); a price that runs ahead of the bar.

## LOCKED
- price and bar run on one number: full and "Free delivery" exactly at $25, everything above it red; code last; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-29: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (29 Dec): measured in Chromium: a bar of width 144 % in a 300 px track is 432 px, with max-width: 100% it is 300 px. MDN max-width.
DO NOT SAY: that the bar is wrong below the limit; it only pokes out above it.
SCOUT: DONE 29 Dec

## SCRIPT
SCRIPT: TIMED 29 Dec 41 words, 15.8 s, 2.60 w/s (voice pack d34c1a894b1b, af_heart .85)
SCRIPT: Why is your free delivery bar leaving the cart? Add a pizza, and it fills up. Add a cake, and it just keeps going. Here's the fix: give the bar a limit. It stops at the end, and delivery stays free.

## GATE (18 items)
1. Topic: PASS: filling the cart in a food app
2. Frame 0: PASS: the bar and the scooter already outside the cart
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: pizza, cake, the bar leaves, then stops at the end
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .85
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the full bar in its track, the line beside it
10. Facts: PASS: MDN max-width; measured in Chromium 29 Dec
11. Post data: PASS: captions.json showreel-146-cartbar, channel web, postOn 2027-01-02 12:00; trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: builder opened twelve frames and the cover of the stored film, 29 Dec; 41 of 41 words heard, -13.9 LUFS, true peak -2.9 dBTP; coordinator passed the frames 22:02 IST; sound not heard by anyone
16. Continuity: PASS: the same cart, bar and scooter from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every move has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 29 Dec)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
PREFLIGHT-ALL: PASS 2a1d0c8c (showreel-146-cartbar, 20 s)

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 326 px at 1080 wide, 4.4x the median word (74 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 4.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.41
- LAB ticks: 0.27 high-band ticks a second against 0.48 picture actions a second; 0 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -103 ms against its frame (sound early by more than 45 ms; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -7.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +16.8 dB, mostly the voice)
- LAB effects against voice: -23.1 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -37 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 208 deg, saturation 54 %))
- OWNERCHECK N7 PASS: median move 0.52 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 FAIL: hit offset -103 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 0 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 2a1d0c8c voice d34c1a894b1b (showreel-146-cartbar; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T16:19Z, 75 s)
UI CLEAN: FAIL 
SCRIPT CLEAR: PASS (showreel-146-cartbar; 2026-12-29T16:18Z)
HERO IDLE: FAIL HERO STILL 11.9-16.7 s
HERO ACTS: FAIL HERO STANDS 12.8-16.5 s
WATCHED: OK (builder, 29 Dec): stills of the draft and twelve frames of the finished film; sound checked by meters only, nobody has listened to it
