# Review: showreel-107-lineup (web new-look trial, postOn 2027-01-01 postAt 13:00 IST)

IDEA: Cards with more words push their buttons lower than the rest. Fix: margin-top: auto.
STEP: FINAL STORED (render run 51813756239, finish run 51819936498: 386 frames, 1080x1920, -14.0 LUFS, peak -2.8 dB). The stored film was looked at on frames by the builder and the coordinator; nobody has listened to it. Built in Blender in the paper look (scripts/blender/README.md, "Paper look"; the client's bar: the menu sample of 24 Dec). Final render (386 frames, 24 fps, 16.1 s), then Blender finish (lineup.captions.json, snd_lineup.py, voice_run 51517779709).
NEXT: the client approves it in the app. To change a sound, edit snd_lineup.py and run Blender finish again; the picture is kept.
FILES: scripts/blender/lineup.py, paper.py, ui-lineup.html, snd_lineup.py, snd_paper.py, lineup.captions.json, lineup.reel.json (voice text), cover_paper.py.
TRIED AND REJECTED: a flat view of the whole page from the start (calm but dull); props crossing the page; captions over the moving part; synth sounds.
## CLIENT
CURRENT DRAFT: #1
CLIENT NOTES: 0 of 0 hold (draft #1)
## LOCKED
- 1. The opening: strips of words land and knock the buttons down.
- 2. With the fix the three buttons drop and land in one line, one after another.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong. Checked by the builder on a full-length moving cut and on full-size stills with captions.

3. Safe zone: PASS: SAFE ZONE: ok; words end above y 1610 of 1920, the tag sits at y 160-224
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR: ok; clear page between the moving part and the captions, nothing under the tag
6. Subtitles: PASS: white words on a dark page, at most 2 lines, every voice line shown in full
7. Voice: PASS: VOICE: every line fits its scene; Kokoro af_heart at 0.94, voice run 51517779709, 42 words in 14.8 s (2.8 a second); the recogniser heard every word as written
8. Sound: PASS: real recordings (paper, cardboard, wood, CC0), one for each visible action, a quiet place underneath, no music; every word at least 5 dB over the effects; about -14 LUFS. Measured, not listened to by a person yet
10. Facts: PASS: MDN Aligning items in a flex container (an auto margin takes all the space it can). Tested in Chromium: button tops 58, 76, 94 px become 94, 94, 94
11. Post data: PASS: captions.json entry (channel, postOn 2027-01-01, postAt 13:00, caption, keywords, sources); caption ends with the follow line and a question
17. Strobes: PASS: FLOW: strobes 0; largest brightness step between two frames 5.4 of 255, measured on the moving cut
