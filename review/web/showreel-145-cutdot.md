# showreel-145-cutdot (web trial, post Fri 1 Jan 12:00 IST)

## REEL CARD (studio-handover)
IDEA: the red message dot on a friend's round photo is cut in half, because the box cuts everything outside the circle; cut the photo, not the box.
CLIENT'S WORDS: 29 Dec "This analysis comes from Muse so shall we target trials based on what it suggests"; "Let's start with this trial starting tomorrow"
- Scene: scripts/explainer/145-cutdot.html, house look web-nov-classic. Cat and hat: scripts/blender/partycat.py.
TRIED AND REJECTED: the count starting at 1 with the dot far outside (a cut 1 is not readable); the hat cut by the card at the end.

## LOCKED
- the circle really cuts the dot and the hat (clip-path), the slice is the missing part; code last; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-29: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (29 Dec): measured in Chromium: a badge on the edge of a round box with overflow: hidden is cut; overflow: visible with border-radius on the img keeps the badge whole and the photo round. MDN overflow.
DO NOT SAY: that it always works alone: a scrolling list further out can cut too; the caption says so.
SCOUT: DONE 29 Dec

## SCRIPT
SCRIPT: TIMED 29 Dec 43 words, 16.8 s, 2.56 w/s (voice pack efed68c10067, af_heart .85)
SCRIPT: Why is your new message dot cut in half? The photo is round, so everything on it gets cut. Even a party hat loses its top. Here's the fix: cut the photo, not the box. The dot is whole, and the hat fits.

## GATE (18 items)
1. Topic: PASS: a chat on New Year's Day
2. Frame 0: PASS: the dot already sliced at the edge of the photo
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: three slices fall, the hat lands and loses its top, then both whole
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .85
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: dot and hat whole, photo still round, the line beside it
10. Facts: PASS: MDN overflow; measured in Chromium 29 Dec
11. Post data: PASS: captions.json showreel-145-cutdot, channel web, postOn 2027-01-01 12:00; trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: builder opened twelve frames and the cover of the stored film, 29 Dec; 43 of 43 words heard, -14.0 LUFS, true peak -2.8 dBTP; coordinator passed the frames 21:32 IST; sound not heard by anyone
16. Continuity: PASS: the same cat, dot and hat from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every move has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 29 Dec)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 102 px at 1080 wide, 1.6x the median word (64 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.42
- LAB ticks: 0.40 high-band ticks a second against 1.31 picture actions a second; 31 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +44 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -7.4 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +17.5 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -37 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 208 deg, saturation 43 %))
- OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +44 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 31 % of actions have a hit, 0.40 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS bea3371e voice efed68c10067 (showreel-145-cutdot; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T15:43Z, 81 s)
UI CLEAN: FAIL HEAVY 3 of 4 hero UI texts at 700+
SCRIPT CLEAR: PASS (showreel-145-cutdot; 2026-12-29T15:42Z)
HERO IDLE: PASS (showreel-145-cutdot; 2026-12-29T15:42Z)
HERO ACTS: FAIL HERO ACTS 51 %; HERO STANDS 4.8-8.8 s; HERO STANDS 13.5-18.0 s
WATCHED: OK (builder, 29 Dec): stills of the draft and twelve frames of the finished film; sound checked by meters only, nobody has listened to it
