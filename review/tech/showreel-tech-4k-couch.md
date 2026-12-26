# Review: showreel-tech-4k-couch (tech, postOn 2026-12-31 postAt 14:00 IST)

IDEA: A 4K TV is worth it only if you sit close enough. On a 55 inch, past about 11 feet (3.4 m) the average eye can't tell it from plain HD. Measure to your couch first; sitting far away, a bigger screen does more.
STEP: Made in Blender (24 Dec) by thread "Rethink the Tech channel". The coordinator passed the small cut and the earlier opening (25 Dec). Final render and finish done 25 Dec.
NEXT: the client listens to it and approves it in the app.
FILES: scripts/blender/tv.py, tv.captions.json, voiced/tv.json, voiced/mix_tv.py (the finished sound itself is stored privately).
## CLIENT
CURRENT DRAFT: #1
- OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md; the coordinator passed the small cut)
CLIENT NOTES: 0 of 0 hold (draft #1)

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong. Seen on the STORED film (Blender finish run 51824755811): one frame a second for all 26 s, frames at 0.5, 1, 4, 7, 10, 13, 16, 19, 22 and 25 s, and every frame scanned small for one-frame flashes.

3. Safe zone: PASS: SAFE ZONE: ok by eye; captions sit in the top band, clear of the side buttons
4. No overlap: PASS: OVERLAP: none; the words cross the screen squares at 3 to 5 s, still easy to read; TEXT CLEAR: ok by eye on the same frames
6. Subtitles: PASS: bold white with one coloured word group, at most 2 lines
7. Voice: PASS: VOICE: every line fits its scene (voiced/tv.json starts against the stored frames, one a second); the client's pick (voice C, 24 Dec); the finished film has not been listened to by a person yet
8. Sound: PASS: real recordings, all CC0, no music; -14.1 LUFS, loudest point -1.7 dB (ebur128 peak)
10. Facts: PASS: the pages listed as sources in captions.json, read 24 Dec by the maker
11. Post data: PASS: captions.json entry (channel, postOn 2026-12-31, postAt 14:00, caption, keywords, sources)
17. Strobes: PASS: FLOW: strobes 0, no one-frame flash found by the scan; the hits were the grid shrinking as the camera pulls back, and one caption change
