# Review: showreel-c3-why-table-wobbles (c3, postOn 2027-01-04 postAt 13:00 IST)

IDEA: Why does a table wobble? Often the floor is uneven, not the legs. Three legs always stand, the fourth hangs. Turned slowly on the spot, it lands on all four within a quarter turn. Sugar cubes stacked on it stay up.
STEP: Full-size render done (588 frames, run 51863500031) and finished (run 51872368637). Checked on small frames (three a second, the fast moves closer) and four full-size frames.
NEXT: released to the app on the coordinator's picture check; nobody has heard it, so the client plays it with sound and approves it in the app. To change words or sound: edit the captions or snd file, then Blender finish (name c3-why-table-wobbles, captions wobble_table.captions.json, sound snd_wobble_table.py, voice_run 51569917114); the picture is kept.
FILES: scripts/blender/wobble_table.py, wobble_table.captions.json, snd_wobble_table.py, realsound.py (recordings only), c3_table.py.
CHANGE 31 Dec: the last seconds were nearly still. From 19.8 s an orange now bounces in, rolls and stays put (only a level table lets it), the napkin lands, and the camera goes back out to the whole table, all four feet down. Only frames 474 to 588 are drawn again; voice and words are the same.
## CLIENT
CURRENT DRAFT: #1
- OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md; the coordinator passed the stills and words)
## LOCKED
- 1. The opening action, then the question.
- 2. White words with a soft shadow, clear of the object; end line "Not a bad table. Just a bad spot."
- 3. Real recordings only, no music.

3. Safe zone: PASS: SAFE ZONE: ok by eye on full-size frames; words clear of the button column
4. No overlap: PASS: OVERLAP: none that hides a word; at about 3.5-6.5 s a table leg stands behind the start of the small series line, then the table top passes behind it; the words stay readable, left on the coordinator's call
6. Subtitles: PASS: white with a soft shadow, at most 2 lines, every spoken line shown
7. Voice: PASS: Kokoro, voice run 51569917114; every line fits its scene
8. Sound: PASS: 6 CC0 recordings, no music; effects 17.0 dB or more under the voice; -14.0 LUFS, peak -2.6 dB. Measured, not listened to by a person yet
10. Facts: PASS: Smithsonian Magazine (quarter turn); Baritompa, Löwen, Polster, Ross 2005 (proof for a rectangular table with even legs on continuous ground). The voice says "if the legs are even"; the caption says not over a step or a loose tile
11. Post data: PASS: captions.json row (2027-01-04 13:00, caption, keywords, sources, cover)
17. Strobes: PASS: FLOW: strobes 0, measured from the brightness of every small frame
