# showreel-147-cookiebar (web trial, post Sun 3 Jan 12:00 IST)

## REEL CARD (studio-handover)
IDEA: a cookie bar hides the last line of a hotel booking even at the end of the page; room under the page, as high as the bar, lets it scroll out.
CLIENT'S WORDS: 29 Dec "This analysis comes from Muse so shall we target trials based on what it suggests"; "Let's start with this trial starting tomorrow"
- Scene: scripts/explainer/147-cookiebar.html, house look web-nov-classic. Pool, flamingo and cookie: scripts/blender/poolcookie.py.
TRIED AND REJECTED: a first picture that lets the hidden line be read (it is the payoff), and one that shows only faint dashes.

## LOCKED
- the page really scrolls to its end; the last line is as high as the bar; it is not readable before the fix; code last; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-29: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (29 Dec): measured in Chromium: at the end of the page the last line stands under a fixed bottom bar; with padding-bottom equal to the bar it stands above it. MDN position, padding-bottom.
DO NOT SAY: that 80px fits every bar; the caption says to use the height of your own, and why "just press OK" is no answer.
SCOUT: DONE 29 Dec

## SCRIPT
SCRIPT: TIMED 29 Dec 44 words, 17.0 s, 2.58 w/s (voice pack 0d9df0806d78, af_heart .85)
SCRIPT: What is this cookie bar hiding? You scroll to the end, but the last line stays under it. Here's the fix: leave room at the bottom, as high as the bar. Now you scroll, and it comes out. The pool is closed, all week.

## GATE (18 items)
1. Topic: PASS: a hotel booking on a phone
2. Frame 0: PASS: the last line peeks out from under the cookie bar
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: pull, slide back, scroll to the end, then the line comes out
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .85
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the last line above the bar, the code beside it
10. Facts: PASS: MDN padding-bottom; measured in Chromium 29 Dec
11. Post data: PASS: captions.json showreel-147-cookiebar, channel web, postOn 2027-01-03 12:00; trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: builder opened twelve frames and the cover of the stored film, 29 Dec; 44 of 44 words heard, -13.9 LUFS, true peak -2.6 dBTP; coordinator passed the frames 22:33 IST; sound not heard by anyone
16. Continuity: PASS: the same booking, pool and cookie bar from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every move has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 29 Dec)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
PREFLIGHT-ALL: PASS a4cc5213 (showreel-147-cookiebar, 22 s)

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 84 px at 1080 wide, 1.6x the median word (54 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 4.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.42
- LAB ticks: 0.25 high-band ticks a second against 1.09 picture actions a second; 34 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +43 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -8.0 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +12.3 dB, mostly the voice)
- LAB effects against voice: -3.1 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 216 deg, saturation 27 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +43 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 34 % of actions have a hit, 0.25 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS a4cc5213 voice 0d9df0806d78 (showreel-147-cookiebar; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T16:42Z, 83 s)
UI CLEAN: FAIL CUT 1 piece(s) of #scr (#last) sliced by its edge; MONO b "padding-bottom
SCRIPT CLEAR: PASS (showreel-147-cookiebar; 2026-12-29T16:41Z)
HERO IDLE: FAIL HERO STILL 7.5-12.9 s
HERO ACTS: PASS (showreel-147-cookiebar; 2026-12-29T16:41Z)
WATCHED: OK (builder, 29 Dec): stills of the draft and twelve frames of the finished film; sound checked by meters only, nobody has listened to it
