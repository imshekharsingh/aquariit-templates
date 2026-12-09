DRAFT: FAIL b33fd4ee PACE 0.0s 4 problem(s): sentence over 4.5 words/s (a short line over 4.0), not heard, or a pause out of range: "Wait, the wrong burner is on?" 4.11 words/s at 0.0 s; "The

# Draft gate: showreel-c3-stove-knobs

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-09T04:08Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | FAIL | draft size | 4 problem(s): sentence over 4.5 words/s (a short line over 4.0), not heard, or a pause out of range: "Wait, the wrong burner is on?" 4.11 words/s at 0.0 s; "The knobs, in a row." 5.43 words/s at 2.4 s; "The burners, in a square." 4.90 words/s at 4.3 s; "So, ev |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 14.4 s, 2.4 s before the video ends (16.8 s) |
| LOUD | PASS | draft size | -13.9 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): move 1x, rustle 4x, snap 2x, swish 6x, tick 3x / SOUND DETAIL: 13 element sounds (from 61 cues); DENSITY max 2 in 1 s, mean 1.06 a second (limit 4 in 1 s); median -16.5 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 3% of the frame at 9.0 s, over 25% for 0.5 s+: never; cover 1.0 s 2%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 39%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) cover 1.0 s: subject vs its surroundings 0.60 (at least 0.2; the fogged Taj 0.03); washed-out frames (black point over 0.3) 0 of 34 (0%, at most 20%) |
| BULK | SKIP | n/a for this reel | web only |
| VIBRANCY | SKIP | n/a for this reel | web only |
| SPREAD | SKIP | n/a for this reel | web only |
| DEMO | SKIP | n/a for this reel | web only |
| HUE | SKIP | n/a for this reel | web only |
| FOCUS | SKIP | n/a for this reel | web only |
| BLACKBG | SKIP | n/a for this reel | web only |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 3 of 17 one-second frames look like frame 7 (18%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-c3-grey-text: bright 0.669 (gold 0.352), background 0.828 (0.233), dark 4% (32%), grey 18% (5%), contrast 0.298 (0.343); washed-out frames 34 of 34 (0.0-17.0 s): brightn |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 181 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | PASS | draft size | the picture fills a median 85% of the zone over the captions (extent across x extent down); samples under 80%: 3% (at most 25%; the centred framed 15 Nov Mona Lisa cut 80%): 12.0-12.5 s |
| ELEMENTS | PASS | draft size | 14 new elements land (8.3 per 10 s), 5 picture changes; longest stretch with nothing new 2.5 s at 13.5-16.0 s (at most 3.0 s); pictures per 10 s: at least 4 (from 0.0 s; not required: one design changed in place, engine design) |
| REUSE | SKIP | n/a for this reel | not an Echoes config |
| COVER | SKIP | n/a for this reel | not an Echoes reel with a cover moment |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 504 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.60 s (5.3), 2.10-2.20 s (14.9), 6.03-6.13 s (28.7), 8.73-8.80 s (37.6), 9.90 s (6.1), 16.00-16.50 s (49.9); one-frame jumps over 5.0 (2.5x the motion around them) |
| N7 | PASS | draft size | median move 0.33 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | PASS | draft size | median hit offset +27 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 200 px 2.2x, 3.0s 69 px 1.0x, 6.0s 200 px 2.4x, 9.0s 194 px 2.8x, 12.0s 228 px 3.3x, 15.0s 229 px 2.5x (owner 2 Dec, lab line 10 a; read from the sc |

## LAB lines (report only)

- LAB keyword jump: largest word 168 px at 1080 wide, 3.1x the median word (56 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 4.0 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.20
- LAB ticks: 0.00 high-band ticks a second against 3.45 picture actions a second; 31 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +27 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +5.1 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 39 deg against 37 deg of the previous reel = 1 deg apart - UNDER the rule (40+ deg) (one ground is nearly neutral, so hue says little: judge by the palettes); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.33 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 PASS: median hit offset +27 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 18 s, FRAMES (540x960, 30 fps) 144 s, SOUND + MUX 5 s, OUTPUT QA 16 s, LAB (report only) 21 s; total 209 s.
