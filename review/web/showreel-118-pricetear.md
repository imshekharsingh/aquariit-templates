# Review: showreel-118-pricetear (web new-look trial, postOn 2027-01-06 postAt 13:00 IST)

IDEA: A price is torn in two over two lines. Fix: white-space: nowrap.
STEP: FINAL STORED (render run 51898143877, finish run 51903364391: 386 frames, 1080x1920, -14.0 LUFS, peak -2.6 dB). The stored film was looked at on frames by the builder and the coordinator; nobody has listened to it. Built in Blender in the paper look (scripts/blender/README.md, "Paper look"; the client's bar: the menu sample of 24 Dec). Final render (386 frames, 24 fps, 16.1 s), then Blender finish (pricetear.captions.json, snd_pricetear.py, voice_run 51568615164).
NEXT: the client approves it in the app. To change a sound, edit snd_pricetear.py and run Blender finish again; the picture is kept.
FILES: scripts/blender/pricetear.py, paper.py, ui-pricetear.html, snd_pricetear.py, snd_paper.py, pricetear.captions.json, pricetear.reel.json (voice text), cover_paper.py.
TRIED AND REJECTED: a flat view of the whole page from the start (calm but dull); props crossing the page; captions over the moving part; synth sounds.
## CLIENT
CURRENT DRAFT: #1
CLIENT NOTES: 0 of 0 hold (draft #1)
## LOCKED
- 1. The tear is the first thing that happens.
- 2. With the fix the whole price drops to the next line in one piece.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong. Checked by the builder on a full-length moving cut and on full-size stills with captions.

3. Safe zone: PASS: SAFE ZONE: ok; words end above y 1610 of 1920, the tag sits at y 160-224
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR: ok; clear page between the moving part and the captions, nothing under the tag
6. Subtitles: PASS: white words on a dark page, at most 2 lines, every voice line shown in full
7. Voice: PASS: VOICE: every line fits its scene; Kokoro af_heart at 0.95, voice run 51568615164, 44 words in 14.2 s (3.1 a second); the recogniser heard every word as written
8. Sound: PASS: real recordings (paper, cardboard, wood, CC0), one for each visible action, a quiet place underneath, no music; every word at least 5 dB over the effects; about -14 LUFS. Measured, not listened to by a person yet
10. Facts: PASS: MDN white-space. Tested in Chromium: the price breaks at its space without it and stays in one piece with it
11. Post data: PASS: captions.json entry (channel, postOn 2027-01-06, postAt 13:00, caption, keywords, sources); caption ends with the follow line and a question
17. Strobes: PASS: FLOW: strobes 0; largest brightness step between two frames 4.6 of 255, measured on the moving cut
