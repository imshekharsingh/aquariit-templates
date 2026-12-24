# Review: showreel-99-paytap (web trial, postOn 2026-12-28 postAt 20:00 IST)

IDEA: You tap Pay and nothing happens, because the cookie banner you closed is still lying over the button, unseen, taking every tap. Fix: visibility: hidden.
STEP: Built in Blender in the look of the clip the client picked on 24 Dec ("web-app-layers is the best"). Trial-plan experiment 10. Final render run 51480895980 (406 frames, 24 fps, 16.9 s), then Blender finish (paytap.captions.json, snd_paytap.py, voice_run 51424791812).
NEXT: the coordinator records its own look in captions.json; then the client approves it in the app and is asked to listen to the sound. To change a sound, edit snd_paytap.py and run Blender finish again; the picture is kept.
FILES: scripts/blender/paytap.py, cafe.py, snd_paytap.py, paytap.captions.json, paytap.reel.json (voice text), cover_paytap.py.
TRIED AND REJECTED: a wrong z-index as the fault; a full-screen glass popup (milky, hid the page); the banner floating above the order list; the code card over the order at the end; white words on the light desk.
## CLIENT
CURRENT DRAFT: #1
CLIENT NOTES: 0 of 0 hold (draft #1)
## LOCKED
- 1. The opening: taps on "Pay now" from frame 0, the button never moves.
- 2. The banner shows exactly where it lies, then rises straight up off the button.
- 3. The rule stays at the top at the end, so "Paid" is clear.

Lean checks (CLAUDE.md 23 Dec, design/BRIEF.md): what a viewer would call broken or wrong. Checked by the builder on 16 full-size frames of the stored file (0 to 16.6 s) and the whole rough cut as a contact sheet.

3. Safe zone: PASS: SAFE ZONE: ok; words end above y 1600 of 1920, the tag sits at y 160-224, the button and its price stay left of x 900 in the side view
4. No overlap: PASS: OVERLAP: none; TEXT CLEAR: ok; no tag over the phone in the opening; in the side view the first caption line meets the phone's lower edge for a moment and stays readable
6. Subtitles: PASS: dark words on light wood, at most 2 lines, every voice line shown in full
7. Voice: PASS: VOICE: every line fits its scene; Kokoro af_heart at 0.9, voice pack dc7499d7b2cc, 36 words in 15.2 s (2.4 a second); the recogniser heard every word as written
8. Sound: PASS: dull taps that get no answer, a glassier tap on the banner, a click when the button takes the tap; no music bed; words measured above the effects in the voice band; -14.0 LUFS, peak about -2 dB. Measured, not listened to by a person yet
10. Facts: PASS: MDN opacity ("they still register pointer events"); MDN visibility (hidden cannot take focus, leaves the accessibility tree, animates as a discrete step). Tested in Chromium with a touch tap on a small banner over the button: 0 clicks at opacity 0, 1 click with visibility: hidden; without visibility in the transition the fade is cut at once
11. Post data: PASS: captions.json entry (channel, postOn 2026-12-28, postAt 20:00, caption, keywords, sources); caption ends with the follow line
17. Strobes: PASS: FLOW: strobes 0; largest brightness step between two frames 6.6 of 255 and no back-and-forth steps, measured on the rough cut's 406 frames
