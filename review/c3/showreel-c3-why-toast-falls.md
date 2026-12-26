# Review: showreel-c3-why-toast-falls (c3, postOn 2027-01-02 postAt 13:00 IST)

IDEA: Why does toast land butter side down? It opens on the splat and runs back up. The slice slides off slowly, tips, and a table is only high enough for half a turn. The fix: push it off fast. The joke at the end: a second slice drops in and lands butter side down.
STEP: Full-size render done (576 frames, run 51836865056) and finished (run 51849772025). Checked on small frames (three a second, the fast moves closer) and four full-size frames.
NEXT: released to the app on the coordinator's picture check; nobody has heard it, so the client plays it with sound and approves it in the app. To change words or sound: edit the captions or snd file, then Blender finish (name c3-why-toast-falls, captions toast.captions.json, sound snd_toast.py, voice_run 51522896290); the picture is kept.
FILES: scripts/blender/toast.py, toast.captions.json, snd_toast.py, realsound.py (recordings only), c3_table.py.
## CLIENT
CURRENT DRAFT: #1
- OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md; the coordinator passed the moving cut)
## LOCKED
- 1. The opening action, then the question.
- 2. White words with a soft shadow, clear of the object; end line "Not bad luck. Just half a turn."
- 3. Real recordings only, no music.

3. Safe zone: PASS: SAFE ZONE: ok by eye on full-size frames; words clear of the button column
4. No overlap: PASS: OVERLAP: none that hides a word; during the fast camera moves (about 2.0-2.4 s and 13-13.6 s) the blurred table leg and edge pass behind two captions; the words stay readable, left on the coordinator's call
6. Subtitles: PASS: white with a soft shadow, at most 2 lines, every spoken line shown
7. Voice: PASS: Kokoro, voice run 51522896290; every line fits its scene
8. Sound: PASS: 9 CC0 recordings, no music; effects 14.9 dB or more under the voice; -14.1 LUFS, peak -2.7 dB. Measured, not listened to by a person yet
10. Facts: PASS: Matthews 1995, European Journal of Physics (half a turn from table height; a fast push leaves no time to tip); A Moment of Science. Voice says "usually" both times; sources named in the caption
11. Post data: PASS: captions.json row (2027-01-02 13:00, caption, keywords, sources, cover)
17. Strobes: PASS: FLOW: strobes 0, measured from the brightness of every small frame
