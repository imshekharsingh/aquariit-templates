# Review: showreel-117-textswell (web new-look trial, postOn 2027-01-05 postAt 13:00 IST)

IDEA: The phone turns and the words swell. Fix: text-size-adjust: 100%.
STEP: FINAL STORED (render run 51878987531, finish run 51884405895: 434 frames, 1080x1920, -13.8 LUFS, peak -2.7 dB). The stored film was looked at on frames by the builder and the coordinator; nobody has listened to it. Built in Blender in the paper look (scripts/blender/README.md, "Paper look"; the client's bar: the menu sample of 24 Dec). Final render (434 frames, 24 fps, 18.1 s), then Blender finish (textswell.captions.json, snd_textswell.py, voice_run 51568609128).
NEXT: the client approves it in the app. To change a sound, edit snd_textswell.py and run Blender finish again; the picture is kept.
FILES: scripts/blender/textswell.py, paper.py, ui-textswell.html, snd_textswell.py, snd_paper.py, textswell.captions.json, textswell.reel.json (voice text), cover_paper.py.
TRIED AND REJECTED: a flat view of the whole page from the start (calm but dull); props crossing the page; captions over the moving part; synth sounds.
## CLIENT
CURRENT DRAFT: #1
CLIENT NOTES: 0 of 0 hold (draft #1)
## LOCKED
- 1. The opening: the phone is already turning at frame 0 and the words grow within half a second.
- 2. Each line swells on its own and pushes the next.
- 3. With the fix the phone turns and nothing jumps.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong. Checked by the builder on a full-length moving cut and on full-size stills with captions.

3. Safe zone: PASS: SAFE ZONE: ok; words end above y 1610 of 1920, the tag sits at y 160-224
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR: ok; clear page between the moving part and the captions, nothing under the tag
6. Subtitles: PASS: white words on a dark page, at most 2 lines, every voice line shown in full
7. Voice: PASS: VOICE: every line fits its scene; Kokoro af_heart at 0.95, voice run 51568609128, 50 words in 16.1 s (3.1 a second); the recogniser heard every word as written
8. Sound: PASS: real recordings (paper, cardboard, wood, CC0), one for each visible action, a quiet place underneath, no music; every word at least 5 dB over the effects; about -14 LUFS. Measured, not listened to by a person yet
10. Facts: PASS: MDN text-size-adjust, Can I use (Safari on iPhone). Not tried on a real iPhone; the caption keeps the -webkit- line
11. Post data: PASS: captions.json entry (channel, postOn 2027-01-05, postAt 13:00, caption, keywords, sources); caption ends with the follow line and a question
17. Strobes: PASS: FLOW: strobes 0; largest brightness step between two frames 7.2 of 255, measured on the moving cut
