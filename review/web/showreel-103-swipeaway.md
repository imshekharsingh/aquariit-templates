# Review: showreel-103-swipeaway (web new-look trial, postOn 2026-12-27 postAt 17:30 IST)

IDEA: One swipe too many on a row of photos and the whole page slides away, back to the search. Fix: overscroll-behavior-x: contain.
STEP: FINAL STORED 25 Dec (render run 51642831972, finish run 51650396392: 408 frames, 1080x1920, -13.9 LUFS, peak -2.6 dB). The stored film was looked at on frames by the builder and the coordinator; nobody has listened to it. Built in Blender in the paper look (scripts/blender/README.md, "Paper look"; the client's bar: the menu sample of 24 Dec). Final render (408 frames, 24 fps, 17.0 s), then Blender finish (swipe.captions.json, snd_swipe.py, voice_run 51505699149).
NEXT: the client approves it in the app. To change a sound, edit snd_swipe.py and run Blender finish again; the picture is kept.
FILES: scripts/blender/swipe.py, paper.py, ui-swipe.html, snd_swipe.py, snd_paper.py, swipe.captions.json, swipe.reel.json (voice text), cover_paper.py.
TRIED AND REJECTED: a flat view of the whole page from the start (calm but dull); props crossing the page; captions over the moving part; synth sounds.
## CLIENT
CURRENT DRAFT: #1
CLIENT NOTES: 0 of 0 hold (draft #1)
## LOCKED
- 1. The opening: the page is already leaving at frame 0.
- 2. At the end the photos pull against the edge and fall back; the page does not move.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong. Checked by the builder on a full-length moving cut and on full-size stills with captions.

3. Safe zone: PASS: SAFE ZONE: ok; words end above y 1610 of 1920, the tag sits at y 160-224
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR: ok; clear page between the moving part and the captions, nothing under the tag
6. Subtitles: PASS: white words on a dark page, at most 2 lines, every voice line shown in full
7. Voice: PASS: VOICE: every line fits its scene; Kokoro af_heart at 0.94, voice run 51505699149, 42 words in 15.3 s (2.7 a second); the recogniser heard every word as written
8. Sound: PASS: real recordings (paper, cardboard, wood, CC0), one for each visible action, a quiet place underneath, no music; every word at least 5 dB over the effects; about -14 LUFS. Measured, not listened to by a person yet
10. Facts: PASS: CSS Overscroll Behavior (W3C): contain stops scroll chaining and navigation gestures. Not tried with a real finger; the caption says that the iPhone edge swipe still goes back
11. Post data: PASS: captions.json entry (channel, postOn 2026-12-27, postAt 17:30, caption, keywords, sources); caption ends with the follow line and a question
17. Strobes: PASS: FLOW: strobes 0; largest brightness step between two frames 10.2 of 255, measured on the moving cut
