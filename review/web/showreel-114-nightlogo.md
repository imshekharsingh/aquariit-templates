# Review: showreel-114-nightlogo (web new-look trial, postOn 2027-01-02 postAt 13:00 IST)

IDEA: A page turns to dark mode and its black logo disappears. Fix: fill: currentColor.
STEP: (final render still to come) Built in Blender in the paper look (scripts/blender/README.md, "Paper look"; the client's bar: the menu sample of 24 Dec). Final render (391 frames, 24 fps, 16.3 s), then Blender finish (nightlogo.captions.json, snd_nightlogo.py, voice_run 51568592926).
NEXT: the coordinator looks at the finished file, then the client approves it in the app. To change a sound, edit snd_nightlogo.py and run Blender finish again; the picture is kept.
FILES: scripts/blender/nightlogo.py, paper.py, ui-nightlogo.html, snd_nightlogo.py, snd_paper.py, nightlogo.captions.json, nightlogo.reel.json (voice text), cover_paper.py.
TRIED AND REJECTED: a flat view of the whole page from the start (calm but dull); props crossing the page; captions over the moving part; synth sounds.
## CLIENT
CURRENT DRAFT: #1
CLIENT NOTES: 0 of 0 hold (draft #1)
## LOCKED
- 1. The opening: the light page is already peeling off at frame 0.
- 2. A soft lamp finds the black logo on the black page.
- 3. With the fix the logo turns over like a tile and is light.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong. Checked by the builder on a full-length moving cut and on full-size stills with captions.

3. Safe zone: PASS: SAFE ZONE: ok; words end above y 1610 of 1920, the tag sits at y 160-224
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR: ok; clear page between the moving part and the captions, nothing under the tag
6. Subtitles: PASS: white words on a dark page, at most 2 lines, every voice line shown in full
7. Voice: PASS: VOICE: every line fits its scene; Kokoro af_heart at 0.95, voice run 51568592926, 45 words in 14.4 s (3.1 a second); the recogniser heard every word as written
8. Sound: PASS: real recordings (paper, cardboard, wood, CC0), one for each visible action, a quiet place underneath, no music; every word at least 5 dB over the effects; about -14 LUFS. Measured, not listened to by a person yet
10. Facts: PASS: MDN currentColor (the value of the color property). Works for inline SVG, not for an SVG in an img; the caption says so
11. Post data: PASS: captions.json entry (channel, postOn 2027-01-02, postAt 13:00, caption, keywords, sources); caption ends with the follow line and a question
17. Strobes: PASS: FLOW: strobes 0; largest brightness step between two frames 44.6 (half-rate cut, the light page rolling back in once at 2 s; slowed down since, no repeated flashing) of 255, measured on the moving cut
