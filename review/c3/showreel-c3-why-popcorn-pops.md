# Review: showreel-c3-why-popcorn-pops (c3, postOn 2026-12-31 postAt 13:00 IST)

IDEA: Why does popcorn pop? One kernel bursts and runs back to a seed. Cut-away: water beads turn to steam, press on the shell, and the soft starch bursts out in slow motion. The twist: the ones that never pop often have a leaky shell, shown steaming quietly while its neighbours burst.
STEP: Full-size render done (576 frames, run 51790357106) and finished (run 51806288377). Checked on small frames (three a second, the rewind closer) and four full-size frames.
NEXT: released to the app on the coordinator's picture check; nobody has heard it, so the client plays it with sound and approves it in the app. To change words or sound: edit the captions or snd file, then Blender finish (name c3-why-popcorn-pops, captions popcorn.captions.json, sound snd_popcorn.py, voice_run 51522893339); the picture is kept.
FILES: scripts/blender/popcorn.py, popcorn.captions.json, snd_popcorn.py, realsound.py (recordings only), c3_table.py.
## CLIENT
CURRENT DRAFT: #1
- OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md; the coordinator passed the moving cut)
## LOCKED
- 1. The opening action, then the question.
- 2. White words with a soft shadow, clear of the object; end line "Not a bad seed. Just a small leak."
- 3. Real recordings only, no music.

3. Safe zone: PASS: SAFE ZONE: ok by eye on full-size frames; words in the top band, clear of the button column
4. No overlap: PASS: OVERLAP: none that hides a word; in the rewind (about 2.0-2.2 s) popped kernels brush the edge of "out." and "turned" for 0.1-0.2 s each, words stay readable, left on the coordinator's call
6. Subtitles: PASS: white with a soft shadow, at most 2 lines, every spoken line shown
7. Voice: PASS: Kokoro, voice run 51522893339; every line fits its scene
8. Sound: PASS: 9 CC0 recordings, no music; effects 13.1 dB or more under the voice; -13.9 LUFS, peak -2.8 dB. Measured, not listened to by a person yet
10. Facts: PASS: Virot & Ponomarenko 2015 (PMC4345489); Purdue via EurekAlert 516139 (leaky hulls). Voice says "often", because some are simply too dry; sources named in the caption
11. Post data: PASS: captions.json row (2026-12-31 13:00, caption, keywords, sources, cover)
17. Strobes: PASS: FLOW: strobes 0, measured from the brightness of every small frame
