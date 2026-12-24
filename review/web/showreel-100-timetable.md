# Review: showreel-100-timetable (web new-look trial, postOn 2026-12-25 postAt 17:30 IST)

IDEA: You scroll a timetable sideways for the fare and the station names roll away with the rest. Fix: the first column sticky.
STEP: Built in Blender in the paper look (scripts/blender/README.md, "Paper look"; the client's bar: the menu sample of 24 Dec). Final render run 51523706135 (418 frames, 24 fps, 17.4 s), then Blender finish (timetable.captions.json, snd_timetable.py, voice_run 51503425984).
NEXT: the client approves it in the app. To change a sound, edit snd_timetable.py and run Blender finish again; the picture is kept.
FILES: scripts/blender/timetable.py, paper.py, ui-timetable.html, snd_timetable.py, snd_paper.py, timetable.captions.json, timetable.reel.json (voice text), cover_paper.py.
TRIED AND REJECTED: a flat view of the whole page from the start (calm but dull); props crossing the page; captions over the moving part; synth sounds.
## CLIENT
CURRENT DRAFT: #2
CLIENT NOTES: 1 of 1 hold (draft #2)
- 24 Dec 15:29 IST, Not fit: "Look is fine, but I was thinking if we should put it somewhere in the dark mode, which aligns with web channels theme?" -> dark desk and dark page, warm backs on the rolls, white code card.
## LOCKED
- 1. The opening: the roll swallows the station names from frame 0, close and tilted.
- 2. One slow camera move; the whole page shows only when the code is there.
- 3. The names are lifted off, pinned, and the table slides under them.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong. Checked by the builder on a full-length moving cut and on full-size stills with captions.

3. Safe zone: PASS: SAFE ZONE: ok; words end above y 1610 of 1920, the tag sits at y 160-224
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR: ok; clear page between the moving part and the captions, nothing under the tag
6. Subtitles: PASS: white words on a dark page, at most 2 lines, every voice line shown in full
7. Voice: PASS: VOICE: every line fits its scene; Kokoro af_heart at 0.92, voice run 51503425984, 43 words in 15.7 s (2.7 a second); the recogniser heard every word as written
8. Sound: PASS: real recordings (paper, cardboard, wood, CC0), one for each visible action, a quiet place underneath, no music; every word at least 5 dB over the effects; -14.0 LUFS, peak -2.7 dB in the finished file. Measured, not listened to by a person yet
10. Facts: PASS: MDN position (sticky is offset from the nearest scrolling ancestor, needs an inset). Tested in Chromium in a table with overflow-x: auto: the name cell sits at -198 px plain, 0 px with position: sticky; left: 0; without a background the numbers show through
11. Post data: PASS: captions.json entry (channel, postOn 2026-12-25, postAt 17:30, caption, keywords, sources); caption ends with the follow line and a question
17. Strobes: PASS: FLOW: strobes 0; largest brightness step between two frames 6.1 of 255, measured on the moving cut
