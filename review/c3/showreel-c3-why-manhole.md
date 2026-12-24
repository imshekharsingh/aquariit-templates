# Review: showreel-c3-why-manhole (c3, postOn 2026-12-25 postAt 20:00 IST)

IDEA: Why are manhole covers round? Cold open seen from below: a square lid tips over its hole, turns corner to corner and falls through at the camera. Clang, dark. Then the question on a wet night street, and "One big reason: a square one can do that." A circle is the same width every way, so the round lid jams in its hole and cannot fall in on the people working below.
STEP: Remade in Blender on the client's word (24 Dec 01:40 IST). Stills, a rough cut and the full-size final frames were passed by the coordinator (24 Dec 05:23 IST).
NEXT: Blender render run 51461515865 (605 frames, 24 fps, 25.2 s), then Blender finish (captions manhole.captions.json, sound snd_manhole.py, voice_run 51435612532); the client approves it in the app and is asked to listen to the clangs. To change a clang, edit its row in snd_manhole.py and run Blender finish again; the picture is kept.
FILES: scripts/blender/manhole.py, manhole.captions.json, snd_manhole.py. scripts/channel3/why-manhole.html and .json are the older three.js version: do not render them, they would replace this film in the app.
TRIED AND REJECTED: the older three.js versions (flat, "not good enough"); a long question shot (nothing moved until the car); a cut from black straight to the street; the source on screen; a two-line end card over the lid.
## CLIENT
CURRENT DRAFT: #1
- OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md; the coordinator passed the final frames for Sat 26 Dec 20:00, moved to Fri 25 Dec 20:00 on the client's 24 Dec 09:15 IST ask)
CLIENT NOTES: 0 of 0 hold (draft #1)
## LOCKED
- 1. The opening: the square lid falls through its own hole towards the camera; clang; dark; only then the question.
- 2. Words stay in the top band, clear of the lid; the end card is one line of thought: "A circle can't fall through itself."
- 3. No brands and no source line on screen; sources are named in the caption.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong.

3. Safe zone: PASS: SAFE ZONE: ok; question, captions and end card seen at full size on eleven stills (0.6 to 24.6 s), all in the top band, nothing under Instagram's buttons
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR: ok by eye on the same eleven stills; at 6.4 s the caption meets the top edge of the lid for a moment and stays fully readable
6. Subtitles: PASS: bold white with a soft dark halo, at most 2 lines, every voice line shown in full; the question is the title (2.05-4.3 s)
7. Voice: PASS: VOICE: every line fits its scene; Kokoro af_heart at 0.85, voice pack 1f989f203068; every line falls on its picture
8. Sound: PASS: scrape, a beat of silence, the clang at 1.51 s; quieter clangs at 7.44 and 11.12; the round lid jams at 16.2 between lines; VOICE CLEAR PASS (effects 14 dB+ under the voice); -14.0 LUFS, peak -1.9 dB. Measured, not listened to by a person yet
10. Facts: PASS: NYC Department of Environmental Protection via Untapped New York (round covers can't fall in, fit any way); Live Science (a square cover can fall through diagonally); "one big reason", because there are others
11. Post data: PASS: captions.json entry (channel, postOn 2026-12-25, postAt 20:00, caption, keywords); sources named in the caption, not on screen
17. Strobes: PASS: FLOW: strobes 0 by the scene's timing: one fall to dark at 1.5 s and one slow fade up at 2.0 s, headlights sweep over 0.4 s or more, no flashes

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
