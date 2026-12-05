# Review: showreel-tech-stolen-device (tech, postOn 2026-12-07 postAt 14:00 IST)

Topic: iPhone Stolen Device Protection (phone class, quickmyth length 17-19 s, A1-A8, L2 "Tech look v2" T1-T6 and T3b, learning-ledger tech rows). One fix: Settings > Face ID & Passcode > Stolen Device Protection, switch it on. Not made before (no Stolen Device Protection reel in captions.json; design/topics.md line 87 planned it only inside a 3-settings list, which A3 rules out).
Facts (primary source): Apple Support, "About Stolen Device Protection for iPhone" (support.apple.com/en-us/120340), read 5 Dec 2026 through the Sources workflow (run 47528005119; the session's network cannot reach support.apple.com), page published 1 Dec 2026. Quotes: "helps prevent someone who has stolen your iPhone and knows your passcode from making critical changes to your account"; "Some security actions such as changing your Apple Account password also require you to wait an hour and then perform an additional Face ID or Touch ID authentication"; "Go to Settings, then tap Face ID & Passcode. Enter your device passcode. Tap Stolen Device Protection, then turn Stolen Device Protection on"; familiar locations "typically include your home, work"; "might be turned on by default" (so the post text says "check it's on"). The voice says only: someone saw your passcode; turn it on in Settings > Face ID & Passcode; away from home (familiar locations) the passcode alone is not enough; changing the Apple Account password needs Face ID, an hour's wait, and Face ID again. The caption adds the requirements.

Mandatory Gate items (design/mandatory.md; evidence from the local stills run of 5 Dec, simulated voice):
1. Topic: PASS: anyone with an iPhone types the passcode in public; not made before; A1 (17.6 s, re-cut to draft 1's real voice) pass, A2 (the threat by 2.6 s, the shield on screen from 3.1 s as the voice names it) pass, A3 (one fix) pass, A6 (real product) pass, A7 first second 6 of 7 (dots typing and an eye watching at 0 s; readable sound-off; one object and about 7 words at 1 s; "Passcode" 188 px; the first line names what is visible; the takeover by 2.6 s), L2 T1-T6 pass on the sheet
2. Frame 0: PASS: SUBJECT FILL: 20% at frame 0 (by design: L2 sets one product at 55-60 % of the width in the 45-62 % band, so a fill of 40 % does not apply); HOOK: clear of the subject; frame 0 is the passcode screen being typed under a giant "Passcode" with its caret and the watching eye
3. Safe zone: PASS: SAFE ZONE: ok at rest (stills run 5 Dec; the only outside hits are the Settings panel sliding in at 5.0 s and the HOME pin pulling away at 9.5 s, moving out of or into frame on purpose)
4. No overlap: PASS: OVERLAP: none; BAND: clear; TEXT CLEAR ok in PREFLIGHT-ALL (mask rolls start the incoming word 0.12 s after the outgoing one)
5. Motion: PASS: STATIC STRETCH: none (least change 0.5 at 16.5 s, median 2.7)
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line; 32 css = 64 px words, one line of at most 22 characters, top at 64.8 %; TEXT FIT: all text inside its box
7. Voice: PASS: PREFLIGHT voice fits: 41 words, 6 sentences of 4-8 words, af_heart 1.0, first sentence placed at 0.9 s; "ID" has its own reading in the config's say block; the draft confirms the real length
8. Sound: PASS: our audio kit unchanged: a tick on every dot, keycap, word, tap, toggle, chip and ring step; hits on "Password changed", the shield, the knob landing and "again"; two resolve chords; bed .5 ducked 4 dB (as watch-unlock); ELEMENT SOUND 82 of 84 (98 %)
9. Payoff: PASS: "1 hour / then Face ID again" with the phone's timer ring and a blue tick held about 1.0 s, then the loop to frame 0
10. Facts: PASS: Apple Support page cited in the config's sources and the caption; Sources run before the draft; npm run check runs before the push
11. Post data: PASS: captions.json entry (tech, postOn 2026-12-07, postAt 14:00, format quickmyth, device phone, aiLabel false, concept, experiment tech-lab-test, style); 7 keywords, 5 hashtags
12. Review file: PASS: this file, items 1-11 PASS with their evidence from the 5 Dec stills run
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0 (one set; no declared transitions)
15. Dead runs: PASS: FLOW: dead runs none
16. Continuity: PASS: FLOW: continuity 61% (median step 0.7, 0 declared transitions; tech needs 55 %+)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 82 of 84 animated elements have a cue (98%): ok

References used (design/references.md): R-ref 5 Dec 2026, app ref 29 (Tech look v2: graphite set, one lit product, three zones, link arc, drawn settings panel with a pointer and toggle, struck hook word, move-only scene changes), and every tech row of design/learning-ledger.md (copied in the direction card). Patterns only: no footage, renders, copy or wallpaper of theirs; the product, panel and copy are ours. Check: a still of ours next to ref 29 would not be taken for theirs (our landscape iPhone on a stand, our passcode / shield / Face ID screens, our cool blue grade, our type).

Safety (design/safety.md): 1 pass (patterns only); 2-4 pass (no politics, no mocking; Apple at its strength); 7 pass (no logo shown, the phone drawn generically by us, names as text); 9 pass (maker page); 10-11 pass (a protection feature, no bypass shown: the thief only changes a password in the setup, nothing is taught); 15 pass (an honest question, a send to a friend); 17-18 pass (dated, sourced).

Scene changes (T3b): the 11 moves listed in the direction card (times on the simulated voice; the page publishes them as window.SCENE_CHANGES with the real-voice times). Fast moves carry a directional motion blur sized from their own speed; local FLICKER probe (output-qa math) on a 30 fps draft capture and a 60 fps capture: none.

STORY GATE: GO: builder, 2026-12-05 in the direction card (client's go for the Mon 7 Dec tech reel via the orchestrator).
Owner bar (design/owner-bar.md): one fix, 17.6 s, real product, the answer by 3.5 s, the hook word 188 px, every spoken line shown, loops to frame 0; voice and sound timing PENDING (draft).

PREMIUM: animation 8/10 (builder: 0-3.5 s typing, takeover and the shield; 5-8.5 s the panel, two taps and the glow flight; 8.1-10.1 s pin, arc and pull; 14.4-16 s the hour ring), cleanliness 8/10, premium 7.5/10; the outside reviewer scores it next

## Builder, draft 1 (run 47528177901, 5 Dec): DRAFT: FAIL 9ad63890
Only FLICKER 8.40 s (5.6): on the real voice "switch" came later than on the simulated one, so the toggle's knob flew while the panel slid out. Fixed: the panel leaves 0.35 s after the knob lifts off, "Away" and the HOME pin wait for the panel; the flying knob is a soft blue glow (a 26 px white dot strobed at 30 fps whatever its blur or streak), 1.0 s flight; DUR 18.0 -> 17.6 (last word 16.2 s). Local probe on the real sentence times (0.9, 3.1, 5.6, 8.3, 11.0, 13.7 s), 30 and 60 fps: none. PACE, ENDING (1.8 s), LOUD -14.0, POP, DEAD, VARIETY, EDGES pass; N7 0.43 s PASS, N14 +4 ms PASS; WARN N5 0.06, N4 17 %.

## Builder, draft 2 (run 47529477443, 5 Dec): DRAFT: FAIL 5c489874
Only FLICKER: one-frame jump 4.17 s (10.8) on "Device" in line 2: the word's 2 px overshoot settled in whole-pixel steps, and a 1 px snap of sharp 64 px text reads as a jump. Fixed: sub-pixel positions everywhere, no overshoot on rising words. ENDING 1.4 s, N7 0.40 s, N14 +3 ms PASS; WARN N5 0.06, N4 17 %. Local probe (real sentence times, 30 and 60 fps; simulated voice, 30 fps): none.

## Builder, draft 3 (run 47532492479, 5 Dec): DRAFT: FAIL d1b17758
Only FLICKER 13.83 s (4.8) at the hour morph: the face glyph's scale ran on the settle curve, whose overshoot pushed the scale below 0 (a one-frame mirror flip) on the real word times. Fixed: sine curves for the glyph and hand. The 4.17 s jump is gone; ENDING 1.4 s, N14 +30 ms PASS; WARN N7 0.47 s, N5 0.06, N4 17 %. Local probe on two shifted sets of real sentence times: none.

## Builder, draft 4 (run 47533015807, 5 Dec): DRAFT: FAIL a4e13ddd
The same FLICKER 13.83 s (4.8): the cause was the Face ID scan line, which reset its position to the top on the hour while still fading out (a one-frame jump). Fixed: the scan line keeps its path while it fades. Everything else as draft 3.

## Builder, draft 5 (run 47551456002, 5 Dec): DRAFT: FAIL dd807c46
FLICKER 13.83 s down to 4.4 (limit 4.0), the only fail; ENDING 1.4 s, N7 0.43 s, N14 +3 ms PASS. Not reproducible locally on the real sentence starts (the draft MP4 is only in the artifact, whose blob host is blocked). Change for draft 6: the phone's "Face ID required" text leaves over 0.42 s (was 0.28 s, about 12 px a frame at 30 fps) and "Then wait 1 hour" enters 0.2 s later, so the two small lines never cross at speed.
PREFLIGHT-ALL: PASS b090bc9d (showreel-tech-stolen-device, 18 s)
