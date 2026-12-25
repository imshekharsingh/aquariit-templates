# Review: showreel-105-menugap (web new-look trial, postOn 2026-12-30 postAt 13:00 IST)

IDEA: The mouse falls into the gap under a button and the menu closes. Fix: an invisible bridge across the gap.
STEP: FINAL STORED (render run 51723716898, finish run 51729888132: 394 frames, 1080x1920, -13.9 LUFS, peak -2.0 dB). The stored film was looked at on frames by the builder and the coordinator; nobody has listened to it. Built in Blender in the paper look (scripts/blender/README.md, "Paper look"; the client's bar: the menu sample of 24 Dec). Final render (394 frames, 24 fps, 16.4 s), then Blender finish (teagap.captions.json, snd_teagap.py, voice_run 51510194361).
NEXT: the client approves it in the app. To change a sound, edit snd_teagap.py and run Blender finish again; the picture is kept.
FILES: scripts/blender/teagap.py, paper.py, ui-teagap.html, snd_teagap.py, snd_paper.py, teagap.captions.json, teagap.reel.json (voice text), cover_paper.py.
TRIED AND REJECTED: a flat view of the whole page from the start (calm but dull); props crossing the page; captions over the moving part; synth sounds.
## CLIENT
CURRENT DRAFT: #1
CLIENT NOTES: 0 of 0 hold (draft #1)
## LOCKED
- 1. The opening: the menu is already closing.
- 2. The bridge is drawn as clear film, then the mouse walks over it.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong. Checked by the builder on a full-length moving cut and on full-size stills with captions.

3. Safe zone: PASS: SAFE ZONE: ok; words end above y 1610 of 1920, the tag sits at y 160-224
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR: ok; clear page between the moving part and the captions, nothing under the tag
6. Subtitles: PASS: white words on a dark page, at most 2 lines, every voice line shown in full
7. Voice: PASS: VOICE: every line fits its scene; Kokoro af_heart at 0.94, voice run 51510194361, 42 words in 15.4 s (2.7 a second); the recogniser heard every word as written
8. Sound: PASS: real recordings (paper, cardboard, wood, CC0), one for each visible action, a quiet place underneath, no music; every word at least 5 dB over the effects; about -14 LUFS. Measured, not listened to by a person yet
10. Facts: PASS: MDN ::before (a child of the element) and :hover. Tested in Chromium: the menu closes in the gap, and stays open with .menu::before { content: ""; inset: -16px 0 100% }
11. Post data: PASS: captions.json entry (channel, postOn 2026-12-30, postAt 13:00, caption, keywords, sources); caption ends with the follow line and a question
17. Strobes: PASS: FLOW: strobes 0; largest brightness step between two frames 7.9 of 255, measured on the moving cut
