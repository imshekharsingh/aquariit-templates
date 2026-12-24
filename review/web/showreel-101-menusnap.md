# Review: showreel-101-menusnap (web new-look trial, postOn 2026-12-26 postAt 17:30 IST)

IDEA: A dropdown claps open in one frame and kicks the button away. Fix: open a grid row from 0fr to 1fr.
STEP: FINAL STORED 24 Dec (render run 51598522019, finish run 51609256953: 461 frames, 1080x1920, -13.8 LUFS, peak -2.3 dB). The stored film was looked at on frames by the builder and the coordinator; nobody has listened to it. Built in Blender in the paper look (scripts/blender/README.md, "Paper look"; the client's bar: the menu sample of 24 Dec). Final render (461 frames, 24 fps, 19.2 s), then Blender finish (scoop.captions.json, snd_scoop.py, voice_run 51504324338).
NEXT: put the new cover in the store (r2.yml, action cover: the old one has a sprinkle on a letter), then the client approves it in the app. To change a sound, edit snd_scoop.py and run Blender finish again; the picture is kept.
FILES: scripts/blender/scoop.py, paper.py, ui-scoop.html, snd_scoop.py, snd_paper.py, scoop.captions.json, scoop.reel.json (voice text), cover_paper.py.
TRIED AND REJECTED: a flat view of the whole page from the start (calm but dull); props crossing the page; captions over the moving part; synth sounds.
## CLIENT
CURRENT DRAFT: #1
CLIENT NOTES: 0 of 0 hold (draft #1)
## LOCKED
- 1. The opening: the clap and the kick from frame 2.
- 2. The menu rolls out and the button moves along with it.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong. Checked by the builder on a full-length moving cut and on full-size stills with captions.

3. Safe zone: PASS: SAFE ZONE: ok; words end above y 1610 of 1920, the tag sits at y 160-224
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR: ok; clear page between the moving part and the captions, nothing under the tag
6. Subtitles: PASS: white words on a dark page, at most 2 lines, every voice line shown in full
7. Voice: PASS: VOICE: every line fits its scene; Kokoro af_heart at 0.95, voice run 51504324338, 49 words in 17.6 s (2.8 a second); the recogniser heard every word as written
8. Sound: PASS: real recordings (paper, cardboard, wood, CC0), one for each visible action, a quiet place underneath, no music; every word at least 5 dB over the effects; about -14 LUFS. Measured, not listened to by a person yet
10. Facts: PASS: Tested in Chromium: height auto jumps the full 72 px in one frame; grid-template-rows 0fr to 1fr moves 0, 23, 51, 65, 71, 72. In Chrome and Edge 107, Firefox 66, Safari 16 and later (web-features: grid animation)
11. Post data: PASS: captions.json entry (channel, postOn 2026-12-26, postAt 17:30, caption, keywords, sources); caption ends with the follow line and a question
17. Strobes: PASS: FLOW: strobes 0; largest brightness step between two frames 6.3 of 255, measured on the moving cut
