# Review: showreel-c3-why-manhole (c3, postOn 2026-12-25 postAt 13:00 IST)

IDEA: Why are manhole covers round? It opens on a wet night street with the question on screen and a round lid knocking round its rim until it drops into its seat. "One big reason: a square lid can fall into its own hole": a tyre flips a loose square lid, it drops through and the camera looks down the shaft after it. Corner to corner the hole is wider than the lid; a circle is the same width every way, so the round lid jams and cannot fall in on the people working below.
STEP: Reworked after the client's note of 24 Dec 12:17 IST ("Look at the start of the reel. It feels bit off and again transcript is not clear enough"): new opening on the street, no black frame, a clearer second line in the voice, larger white words without boxes, more light, real recorded sounds, a new cover.
NEXT: picture rendered 24 Dec 14:52 IST (run 51537463273, 605 frames, 25.2 s); frames 412-472 redone without the hand, a torch beam crosses the closed lid instead (run 51558916259, joined into the stored film); then Blender finish (captions manhole.captions.json, sound snd_manhole.py, voice_run 51530828113). The client approves the new version in the app and is asked to play it with sound.
FILES: scripts/blender/manhole.py, manhole.captions.json, snd_manhole.py. scripts/channel3/why-manhole.html and .json are the older three.js version: do not render them, they would replace this film in the app.
TRIED AND REJECTED: the older three.js versions (flat, "not good enough"); a cold open seen from below with a black beat before the question (three places in two seconds: "feels a bit off"); "a square one can do that" (unclear); small words in black boxes; the source on screen.
## CLIENT
CURRENT DRAFT: #2
- OWNER CHAT CALL 2026-12-24: studio decides (the coordinator passed the new first six seconds and the stills, 24 Dec 12:42 IST, with three small fixes, all made)
- CLIENT 24 Dec 12:17 IST, Not fit (draft #1): "Look at the start of the reel. It feels bit off and again transcript is not clear enough."
CLIENT NOTES: 1 of 1 hold (draft #2)
## LOCKED
- 1. The opening: the question and a moving round lid from the first frame, on the street. The view from below comes only with "on the people working below".
- 2. Words stay in the top band, white with a soft shadow, clear of the lid; the end line stands alone under the lid.
- 3. No brands and no source line on screen; sources are named in the caption.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong.

3. Safe zone: PASS: SAFE ZONE: ok; all words between y 250 and 1480 on the stills, nothing under Instagram's buttons
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR: ok by eye on stills across the film and on the first 6.6 s moving; the friend line leaves (23.35 s) before the end line comes in (23.45 s)
6. Subtitles: PASS: large white words with a soft shadow, at most 2 lines, every voice line shown in full and in the same words
7. Voice: PASS: VOICE: every line fits its scene; Kokoro af_heart at 0.85, voice pack 528675225521; "fall" is said as the lid falls (4.7 s)
8. Sound: PASS: real CC0 recordings only (a steel plate, a big lid, a stone in water, a car over steel plates); VOICE CLEAR PASS (12.5 dB or more under the voice); about -14 LUFS, peaks under -3 dB. Measured, not listened to by a person yet
10. Facts: PASS: NYC Department of Environmental Protection via Untapped New York (round covers can't fall in, fit any way); Live Science (a square cover can fall through diagonally); "one big reason", because there are others
11. Post data: PASS: captions.json entry (channel, postOn 2026-12-25, postAt 13:00, caption, keywords); sources named in the caption, not on screen
17. Strobes: PASS: FLOW: strobes 0 by the scene's timing: no black frame, no flashes, headlights sweep over 0.4 s or more

# Earlier three.js version (23 Dec, replaced)

## Reviews of the older version
- Independent watch of cut 2 (critic subagent, not the builder, 23 Dec ~21:20 IST): would stop; would leave at 9-10 s (replay); round lid showed square corners; no darkness after the clang; jam not readable; end card under the right-side buttons; "Same width" pill repeats the caption. All fixed in cuts 3-4.
- Coordinator on cut 4 (23 Dec ~21:40 IST): "good to show Prashant"; framing fixes applied before the render.

## RENDER (older version)
Render #1 below is build 3 (sent back). The night rework needs render #2.
- Render #1 run 51350857098 (23 Dec ~19:45 IST, parts 3): MP4 in R2 v/showreel-c3-why-manhole.mp4 + cover. SOUND GATE ok -14.0 LUFS, -2.9 dBTP.
- Its OUTPUT QA line reads FAIL on GRADE, HARMONY, LOOK, FILL and the pictures-per-10 s half of ELEMENTS (all dropped for c3-3d in design/c3-3d-lane.md; longest stretch with nothing new 2.6 s, inside the kept 3.0 s) and on PACE overall: 82 words in 29.5 s = 2.78 w/s (limit 2.7; every sentence passes on its own). The reviewed file has the same script and voice pack and was heard as clear by the reviewers and the fresh viewer. Accepted for Thu; next episodes stay at 2.6 w/s or under overall (Nº 3: 74 words).
- Full-size compare (builder, 23 Dec ~19:55 IST): the page on main vs the reviewed file ep2-manhole-b3-finish3.mp4 at 6 times: PSNR 39-44 dB (same frames).

Older version, local draft passed: 71428b3e voice ea78ad2f5aa1 (showreel-c3-why-manhole; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-23T18:52Z, 1611 s)
UI CLEAN: PASS (showreel-c3-why-manhole; 2026-12-23T18:37Z)
SCRIPT CLEAR: PASS (showreel-c3-why-manhole; 2026-12-23T18:37Z)
HERO IDLE: PASS (showreel-c3-why-manhole; 2026-12-23T18:42Z)
HERO ACTS: PASS (showreel-c3-why-manhole; 2026-12-23T18:43Z)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 64 px at 1080 wide, 1.8x the median word (36 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.24
- LAB ticks: 0.29 high-band ticks a second against 1.69 picture actions a second; 0 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -237 ms against its frame (sound early by more than 45 ms; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +7.0 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: -5.0 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 196 deg, saturation 35 %))
- OWNERCHECK N7 PASS: median move 0.60 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 WARN: hit offset -237 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice); hits +7.0 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 0 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
