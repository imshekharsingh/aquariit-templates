# showreel-c3-hydroplane (c3; Turns Out day-ahead build thread, 21 Dec 2026; posts Tue 22 Dec 20:00 IST, studio decides per design/posting-plan.md)
WAIVED: LOOK (builder, 21 Dec 2026: house look c3-mist-vermilion (client pick 19 Dec ~12:30 IST, colour study Turns Out board), design/house-looks.json and design/core.md 9; the light house look differs from the dark gold reel by design, as waived by the client for lift-buttons 17 Dec 09:46 IST)

The reel card (studio-handover skill):
IDEA: you drove into standing water and the car started sliding: the rear tires ride on a sheet of water, not the road (hydroplaning). The reflex is to brake; turns out braking can throw the car into a skid. Ease off the gas slowly, don't touch the brake, and the tires come back down onto the road.
CLIENT'S WORDS: none on this reel. Standing: house look = no wait for a pick (18 Dec); street-level real world for Turns Out (18 Dec 23:45 IST); no drawn hands; motion floor (19 Dec 22:45 IST); posting plan (20 Dec 11:54 IST: studio decides, 20:00 IST); phenomenon test from Tue 22 (20 Dec 22:18 IST verdict).
STEP: draft build (board v1 9/20, v2 14/20, v2.1 with the critic's 5 fixes).
NEXT: local draft, critic on the draft, BAR gate by a reviewer who did not build it, finish render, unhide for Tue 22 20:00 IST.
TRIED AND REJECTED: side-on wheel close-up (board v1: a still can't show sliding, the 12 px gap vanishes at 360 px); "hold the wheel steady" (not in the hydroplaning lines; the DMV skid line says turn into the skid); a car already skidding in frame 0 (only the brake causes the skid; the moment rewinds before the fix so easing off never "cures" a skid without steering).

## SCOUT
FACTS: CONFIRMED (read 21 Dec 2026 via WebFetch) California DMV, California Driver's Handbook, "Safe driving", Hydroplaning (dmv.ca.gov/portal/handbook/california-driver-handbook/safe-driving/): "Hydroplaning is a vehicle riding on water because the tires lose all contact with the road." "A slight change of direction, applying the brakes, or a gust of wind could throw the vehicle into a skid." "Steer around standing water, if possible." If it starts: "Slow down gradually." "Do not use the brakes. Sudden braking may cause you to lose control of your vehicle."
DO NOT SAY: anything about steering during a skid; speeds or statistics; any car maker.
SCOUT: DONE 21 Dec

## CLIENT
CURRENT DRAFT: #1 (cloud Draft run 50747359235, 21 Dec ~12:40 IST, 93ad835a)
CLIENT NOTES: 0 of 0 hold (draft #1)
OWNER CHAT CALL 2026-12-21: studio decides (design/posting-plan.md 1, client handover 20 Dec 11:54 IST): topic is a road moment the viewer has felt (phenomenon test reel 1, c3-topic-widening); opening shows the car already sliding on water at frame 0 with the hook on screen from 0.0 s and 3 things in 0-3 s; nothing broken at phone size (critic READY 43/50, BAR: HOLDS, UI CLEAN PASS, LOCAL DRAFT PASS); send line 'Send to whoever drives you home in the rain' over the settled car with the formula card held 3+ s
HANDOVER (client, 20 Dec 11:54 IST, other thread, relayed by the owner chat): "go ahead, take things up from here and I'll only go to app and see what's available to post"; "I'm good with one draft or even no draft as long as you know what to do right and where to do it" (design/posting-plan.md 1).

## SCRIPT
SCRIPT: You hit a puddle, and your car starts sliding. / That's hydroplaning: your tires are on water, not the road. / Turns out, hitting the brakes can throw you into a skid. / Ease off the gas slowly, until your tires find the road. / On water, ease off and don't brake. (v3 voice, 21 Dec after the client's transcript note: topic named in line 2, no label line, no repeat, the fix says its result, screen words = voice words, one tense, no sound-alike words: "braking" heard as "breaking")
SCRIPT: TIMED 21 Dec 2026 47 words, 18.0 s, 2.61 w/s (real voice pack 214fd9303ecc, voice-only run 50809889370, speed .85; voice.at 0.2 / 3.45 / 7.75 / 11.45 / 15.85; last word ends 18.27 s, dur 19.75)
TIMING: Voice check sample run 50736497962 (speed 0.85: lines 3.22 / 3.10 / 3.44 / 3.36 / 2.48-2.96 s, 2.4-3.0 w/s); 44 words, 6 spoken sentences, voice.at 0.2 / 4.05 / 8.05 / 12.05 / 16.1 / 17.25, dur 19.25 s; re-timed on the real voice by the local draft.

## LOCKED
- house look c3-mist-vermilion (client pick 19 Dec): misty daylight road, a graphite car (house ink #15191c / #2b3134; changed 21 Dec from white by the builder: a white car on the light road failed HARMONY H6 hero separation, L gap 0.05; mist-vermilion lesson: the car in ink) with a white plate and rim light, vermilion only on the brake lights / hook word / skid word / empty patch, teal fix (tick, patches, off ring, mark). Every colour from the set.
- no hand or figure drawn (client 16 Dec 21:48 IST); a real recognisable street at road level (client 18 Dec 23:45 IST).
- frame 0 finished and mid-fault; hook "Hit a puddle. Now you're sliding." from 0.0 s.
- text measured as drawn stays 36 px+ at 1080; no text below y 787 or past x 500 (css 540 x 960).

LOCAL DRAFT: PASS a44d2626 voice 214fd9303ecc (showreel-c3-hydroplane; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-22T08:01Z, 246 s)
UI CLEAN: PASS (showreel-c3-hydroplane; 2026-12-22T07:58Z)

## REVIEW
1. Topic: PASS: a thing the viewer did on a real street (drove into standing water, reached for the brake); the car floating on the water sheet in frame 0
2. Frame 0: PASS: AUTO SUBJECT FILL: 94% at frame 0; frame 0 finished: the dark car on a bright sheet of standing water, spray, rain, lane dashes; hook from 0.0 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; no text below y 787 or past x 500 (css); title band y 112-168, captions y 740, formula in the caption band
4. No overlap: PASS: AUTO OVERLAP: none; the off ring and the one teacher mark are declared marks on their parts; nothing else touches at rest
5. Motion: PASS: rain at constant speed, lane dashes and lamp posts rushing, spray, wobble on the water, drift, brake flare, slew on "skid", rewind, speed falls, tires settle, patches drawn (K11)
6. Subtitles: PASS: kit word captions for lines 2-4 (<= 4 words, keys water / skid / slowly); line 1 is the hook, line 5 the formula
7. Voice: PASS: AUTO PREFLIGHT voice: 5 timed sentences, 42 words: fits on the real voice (re-timed by the local draft); 5 timed sentences, 44 words at speed 0.85 on the real voice (voice-only run 50738107044)
8. Sound: PASS: one cue per event (rustle, swish on water, tap on the flare, whoosh on skid, swish on the rewind, tap on the settle, tick on brake), score tense -> lift after the rewind -> resolve on the formula
9. Payoff: PASS: the tires settle on "slowly", the off ring lands on "brake", the formula over the car back on the road
10. Facts: PASS: California DMV, California Driver's Handbook, "Safe driving" (Hydroplaning), read 21 Dec 2026
11. Post data: PASS: captions.json showreel-c3-hydroplane, channel c3, postOn 2026-12-22 20:00, hidden until the finish render passes
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render #3, acts rework (car acts through the whole story, HERO ACTS 97 %) after the client's 22 Dec "mostly static" note (run 51009920820, 19.75 s, 1080x1920, parts=3, finish=yes, LOCAL DRAFT PASS a44d2626, PREFLIGHT-ALL PASS a44d2626, BAR: HOLDS acts Y and CRITIC: READY by the craft thread, client yes on the rework spend 22 Dec): SOUND GATE ok -14.0 LUFS, true peak -2.8 dBTP; OQA PACE PASS 2.69 w/s; OUTPUT QA: PASS. Kept as v/ver/showreel-c3-hydroplane-v3.mp4. Replaces render #2 (run 50821498641, static version). Unhidden for Tue 22 Dec 20:00 IST
14. Cuts: PASS: AUTO FLOW: cuts 0; no cuts or fades; one car changed in place
15. Dead runs: PASS: AUTO FLOW: dead runs none; rain, dashes, posts and spray move every frame
16. Continuity: PASS: AUTO FLOW: continuity 100% (median step 1.9, 0 declared transitions); one world, still camera with one small push; the car stays in its spot
17. Strobes: PASS: AUTO FLOW: strobes 0; no blinking parts
18. Element sound: PASS: every moving element has a cue or is ambient (rain, dashes, posts)
19. Journey: PASS: engine design, one car changed in place
20. Depth: PASS: sky, verges and posts, road in perspective, the car with its contact shadow, water and spray, rain on top
PREMIUM: animation 8/10 (t 10.5 the slew on "skid"), cleanliness 7/10 (t 0.5 the car on the water), premium 7/10 (t 19.5 keep frame) (builder)

## LAB lines (2026-12-22, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 76 px at 1080 wide, 2.1x the median word (40 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.00
- LAB ticks: 0.15 high-band ticks a second against 4.77 picture actions a second; 7 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +24 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -12.6 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +8.5 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -18 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 150 deg, saturation 4 %))
- OWNERCHECK N7 PASS: median move 0.45 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +24 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 7 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
SCRIPT CLEAR: PASS (showreel-c3-hydroplane; 2026-12-22T07:58Z)
HERO IDLE: PASS (showreel-c3-hydroplane; 2026-12-22T07:59Z)
HERO ACTS: PASS (showreel-c3-hydroplane; 2026-12-22T07:59Z)

## BAR review, rework final candidate 7ebd7a6 (craft thread, 22 Dec 2026 ~13:35 IST)
Client 22 Dec: reels "mostly static". Opened the voice-timed sheets v1/v2 (21 frames each), the fix stills (4.8, 6.6, 10.4, 10.8 s) and the skid-in-frame stills. Clearly livelier than the app version: slide fishtails, tyre close-up with the water wedge lifting the tread, brake lights + nose-dive, skid turns and slides with spray, slow recovery, wedge drains on "find the road". Fixed on my notes: squeezed-car skid (now an 11-degree turn, both tail lights in frame), teal slab wedge (now translucent water with a gap line), close-up crop.
BAR: HOLDS vs c3-parking-signs + ref-49 (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-22): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/c3/showreel-c3-hydroplane.bar.jpg
CRITIC: READY (craft thread, 2026-12-22, final candidate 7ebd7a6, local draft a44d2626: the main object acts 97 % (was 46 %, the car standing still at 4.5-10.5 s under rain))
PREFLIGHT-ALL: PASS a44d2626 (showreel-c3-hydroplane, 80 s)
