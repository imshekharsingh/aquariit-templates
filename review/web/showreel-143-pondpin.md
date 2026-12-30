# showreel-143-pondpin (web trial, post Wed 30 Dec 13:00 IST)

## REEL CARD (studio-handover)
IDEA: a map holds a pin by its top left corner, so the tip stands in the duck pond beside the cafe, and in the sea when you zoom out; translate: -50% -100% puts the tip on the cafe at every zoom.
CLIENT'S WORDS: 29 Dec "This analysis comes from Muse so shall we target trials based on what it suggests"; "Let's start with this trial starting tomorrow"
- Scene: scripts/explainer/143-pondpin.html, house look web-nov-classic. Town, pin and duck: scripts/blender/pondtown.py.
TRIED AND REJECTED: the tip on the road (the outside idea; a pond is clear without a word); the choice over the map together with the spoken line (coordinator 29 Dec: too much at once).

## LOCKED
- the pin keeps one size at every zoom and its place comes from the real arithmetic; code last; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-29: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (29 Dec): measured in Chromium: a 30 x 40 px pin at left 80 / top 60 has its tip at 95 / 100; with translate -50% -100% it is at 80 / 60. MDN translate: percentages refer to the element's own box.
DO NOT SAY: that every map library does this; most have an anchor setting. It is for pins placed by hand.
SCOUT: DONE 29 Dec

## SCRIPT
SCRIPT: TIMED 29 Dec 45 words, 17.7 s, 2.55 w/s (voice pack bf12a39b85b6, af_heart .85)
SCRIPT: Why is the café pin standing in the pond? Zoom right out, it lands in the sea. The map holds its corner, not its tip. Slide it left, by half its width. Then lift it, by its full height. Now it stays put, at every zoom.

## GATE (18 items)
1. Topic: PASS: a map app while looking for a cafe
2. Frame 0: PASS: the pin already stands in the duck pond, rings on the water
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the pin, the zoom, then two moves one at a time
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .85
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the tip on the cafe, zoomed out and in, the line beside it
10. Facts: PASS: MDN translate; measured in Chromium 29 Dec
11. Post data: PASS: captions.json showreel-143-pondpin, channel web, postOn 2026-12-30 13:00; trial, no series number
12. Review file: PASS: this file
13. After the render: PASS: builder opened six frames and the cover of the stored film, 29 Dec; 46 of 46 words heard, -14.0 LUFS, true peak -2.8 dBTP; coordinator passed the frames 20:01 IST; sound not heard by anyone
16. Continuity: PASS: the same pin and town from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every move has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 29 Dec; coordinator passed five moments 19:13 IST)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 164 px at 1080 wide, 2.9x the median word (56 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.32
- LAB ticks: 0.48 high-band ticks a second against 1.01 picture actions a second; 26 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +15 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -7.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +16.4 dB, mostly the voice)
- LAB effects against voice: -6.9 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 330 deg, saturation 8 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +15 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 26 % of actions have a hit, 0.48 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 4839af30 voice bf12a39b85b6 (showreel-143-pondpin; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T14:12Z, 85 s)
UI CLEAN: FAIL 
SCRIPT CLEAR: PASS (showreel-143-pondpin; 2026-12-29T14:11Z)
HERO IDLE: PASS (showreel-143-pondpin; 2026-12-29T14:11Z)
HERO ACTS: PASS (showreel-143-pondpin; 2026-12-29T14:11Z)

WATCHED: OK (builder, 29 Dec): 24 moments of the draft and six frames of the finished film, as stills; sound checked by meters only, nobody has listened to it
