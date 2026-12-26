# Review: showreel-116-popupx (web new-look trial, postOn 2027-01-04 postAt 13:00 IST)

IDEA: A popup is taller than the phone, so its X hangs above the top. Fix: max-height: 80dvh; overflow: auto.
STEP: FINAL STORED (render run 51872372505, finish run 51878983040: 379 frames, 1080x1920, -13.9 LUFS, peak -2.3 dB). The stored film was looked at on frames by the builder and the coordinator; nobody has listened to it. Built in Blender in the paper look (scripts/blender/README.md, "Paper look"; the client's bar: the menu sample of 24 Dec). Final render (379 frames, 24 fps, 15.8 s), then Blender finish (popupx.captions.json, snd_popupx.py, voice_run 51568604042).
NEXT: the client approves it in the app. To change a sound, edit snd_popupx.py and run Blender finish again; the picture is kept.
FILES: scripts/blender/popupx.py, paper.py, ui-popupx.html, snd_popupx.py, snd_paper.py, popupx.captions.json, popupx.reel.json (voice text), cover_paper.py.
TRIED AND REJECTED: a flat view of the whole page from the start (calm but dull); props crossing the page; captions over the moving part; synth sounds.
## CLIENT
CURRENT DRAFT: #1
CLIENT NOTES: 0 of 0 hold (draft #1)
## LOCKED
- 1. The X is not visible until the phone bar swings up.
- 2. With the fix the letter rolls up until it fits; the film ends on it with its X.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong. Checked by the builder on a full-length moving cut and on full-size stills with captions.

3. Safe zone: PASS: SAFE ZONE: ok; words end above y 1610 of 1920, the tag sits at y 160-224
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR: ok; clear page between the moving part and the captions, nothing under the tag; the yellow roll passes behind the captions for about a quarter of a second at the start and once at the end
6. Subtitles: PASS: white words on a dark page, at most 2 lines, every voice line shown in full
7. Voice: PASS: VOICE: every line fits its scene; Kokoro af_heart at 0.95, voice run 51568604042, 46 words in 13.8 s (3.3 a second); the recogniser heard every word as written
8. Sound: PASS: real recordings (paper, cardboard, wood, CC0), one for each visible action, a quiet place underneath, no music; every word at least 5 dB over the effects; about -14 LUFS. Measured, not listened to by a person yet
10. Facts: PASS: MDN max-height, dvh and overflow. Tested in Chromium: the top moves from above the screen to 64 px below its edge
11. Post data: PASS: captions.json entry (channel, postOn 2027-01-04, postAt 13:00, caption, keywords, sources); caption ends with the follow line and a question
17. Strobes: PASS: FLOW: strobes 0; largest brightness step between two frames 7.4 of 255, measured on the moving cut
