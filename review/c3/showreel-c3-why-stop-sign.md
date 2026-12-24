# Review: showreel-c3-why-stop-sign (c3, postOn 2026-12-24 postAt 20:00 IST)

IDEA: Why are stop signs eight-sided? A stop sign buried in snow: you know what it is before you can read it. A truck shakes the snow off, then the camera walks round the post to the side the other road sees: a blank back, just the shape. US rules let no other road sign have eight sides, so even from behind you know the other driver has to stop.
STEP: Rebuilt from scratch on 23 Dec as one unbroken camera move in a full street (builds 1-2 were a sign on a pale stage: washed out, 6 s of still grey back). The coordinator cleared the opening stills and the rough cut with six fixes, all in: shorter middle, camera moves during "before the snow came off", the car stops behind the post, no orange glow on the bonnet, uneven cracks, the truck passes before the end card.
NEXT: Render run 51483176643 is stored (66,926,654 bytes, 29.2 s, -14.0 LUFS). The Studio app thread compares it with the reviewed file and shows it in the app; it uploads only on Prashant's approval there.
TRIED AND REJECTED: a line-up of other sign shapes (a diagram, slow); regular cracks (a football); a hard headlight flash on the sign (burns out); the car stopping level with the camera (looks as if it ran the sign).
## CLIENT
CURRENT DRAFT: #1
CLIENT NOTES: 0 of 0 hold (draft #1)
## LOCKED
- 1. The snow-covered sign is on screen from frame 0 with "You already know this sign."; the truck enters by 0.4 s, the snow cracks at 0.7 s, STOP reads by 1.4 s; only then the question (24 Dec, coordinator: the first 1.2 s were empty).
- 2. One camera move, no cuts.
- 3. The rule is a US one: the voice says "US rules" and the end card names the US road sign manual.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong.

3. Safe zone: PASS: SAFE ZONE: ok (stills.mjs 23 Dec); title and captions in the top band (y 250-520), end card at x 64-880, clear of Instagram's right-side buttons
4. No overlap: PASS: OVERLAP: none; captions sit on open sky above the sign; the truck passes before the end card appears
6. Subtitles: PASS: 46 px bold white on a dark pill, at most 2 lines, every voice line shown in full; the hook line (74 px) at 0-1.6 s, the question as the title (78 px) at 1.7-4.1
7. Voice: PASS: every line fits its scene; Kokoro af_heart at 0.85, voice pack 9e30bbbc76f2; 66 words (67 when "eight-sided" is counted as two), lines at 1.8 / 4.15 / 7.15 / 10.75 / 13.95 / 19.05 / 23.8 (two re-timed after render 51467276725: the last pause was 1.44 s, limit 1.2)
8. Sound: PASS: truck pass, crack, three snow falls before the voice; the last snow lands at 6.88 s in a pause; quiet ticks on the eight numbers; tyres crunch to a stop; local mix VOICE CLEAR: PASS (effects 16.5 dB+ under the voice)
10. Facts: PASS: US sign manual (MUTCD 2009) section 2A.09 "shall be used exclusively for specific signs" and Table 2A-4, octagon: Stop, "This sign shall be exclusively the shape shown"; the voice and caption say "US rules"
11. Post data: PASS: captions.json entry (channel, postOn 2026-12-24, postAt 20:00, caption, keywords); source on the end card, no brands on screen
17. Strobes: PASS: FLOW: strobes 0; 0 full-frame flashes (10 fps preview of the 29.2 s version, 24 Dec: largest change between frames 31.6 of 255 at 25.5 s, limit 60): the big steps are the two truck passes, 0.6-0.9 s and 25.5-25.8 s
SCRIPT: TIMED 23 Dec 2026 66 words, 24.5 s, 2.69 w/s (real voice pack d9c8639b7500)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 198 px at 1080 wide, 4.7x the median word (36 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 6.3 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.13
- LAB ticks: 0.00 high-band ticks a second against 2.08 picture actions a second; action-to-hit sync not measured (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: not measured (no audio hits or no actions to compare)
- LAB hits over bed: median hit +0.0 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: not measured (no music bed found or no voice found)
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 244 deg, saturation 15 %))
- OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 not measured: no audio hits or no actions
- OWNERCHECK N5 not measured: no audio hits or no actions
ACCEPTED BY THE COORDINATOR (24 Dec 08:20 IST; not a decision by the client): the render's Output QA failed on one line, overall pace 2.71 words a second against the limit of 2.70. The checker counts "eight-sided" as two words (67 words in 24.7 s); by the script it is 66 words, 2.67. Every sentence and pause passes, and so does every other blocking check. The check itself is unchanged.
PREFLIGHT-ALL: PASS 44252788 (showreel-c3-why-stop-sign, 1317 s)
