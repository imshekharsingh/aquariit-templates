DRAFT: PASS 5f63d70a (showreel-85-jumpbar, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 17.6 s, built in 1069 s)

# Draft gate: showreel-85-jumpbar

The whole reel at 1080x1920 and 30 fps (checks run on a 540x960 copy) with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; rebuilt from the Draft run 50620570248 log, artifact host not reachable from this session). 2026-12-20T12:02Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 39 words in 15.7 s = 2.48 words/s overall; sentences: 0.0s 10w 3.18/s ok; 3.7s 8w 2.88/s ok; 7.4s 7w 2.85/s ok; 10.6s 8w 3.57/s ok; 14.1s 6w 3.61/s ok |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 15.7 s, 1.9 s before the video ends (17.6 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 3x, move 1x, pop 1x, snap 2x, spark 1x, swish 7x, thud 3x,  / SOUND DETAIL: 10 element so |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 2.5 s, over 25% fo |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| HARMONY | PASS | draft size | (H1 100 %, H2 p99 0.15 / 0.3 %, H3 1.1 %, H4 0.31, H5 0.030, H6 0.09; H7 WARN 0.016 at 315 deg / 0.029 at 268 deg (C 0.010+ each, 120+ deg apart; repo |
| VIBRANCY | PASS | draft size | alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.1% of the frame, p99 C 0.146, C over 0.15 on 0.3% |
| BULK | PASS | draft size | solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 3% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 50% at 7.0 s |
| DEMO | PASS | draft size | inside the subject box the render recorded over 36 samples: contrast p95-p5 70 (at least 64); saturation 0.41 and colourfulness 28 reported only (HARM |
| HUE | SKIP | n/a for this reel | house look web-ink-vermilion (design/colour-ledger.json, core 9): the repeat test does not apply |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.9 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 22 of 255 over 36 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 7 of 18 one-second frames look like frame 14 (39%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.101 (gold 0.098), background 0.040 ( |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 97% of 0.1 s steps, 304 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 1.5% in 0.2 s at the median (at most 3.5%), 2.2% on average (at most 5%; the 15 Nov "too wiggly" form cut  |
| MUTE | PASS | draft size | the fix moves 5.0% of the frame in 0.2 s at its most (2.9-4.4 s; at least 2%); the broken "before" 13.3% (6.0-7.5 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 528 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.07-0.20 s (19.6), 9.20-9.30 s (20.0); one-frame jump |
| SCRIPT | PASS | draft size | timed on the real voice (SCRIPT: TIMED line) |
| N7 | PASS | draft size | median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | PASS | draft size | median hit offset +11 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | PASS | draft size | 21 % of actions have a hit, 0.34 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 76 px 1.9x, 3.0s 76 px 1.9x, 6.0s 66 p |
| LOOKKIT | WARN | draft size | visible guide or path line svg at 0.07 s (the path is invisible; only the slot shows); visible guide or path line #gbox at 2.67 s (the path is invisib |
| MOTION | WARN | draft size | M1 #pad see-through 9.43-9.87 s; M1 #pad see-through 16.37 s to the end; M1 #bar and #ghost double exposure 2.67-2.73 s (one solid object at a time: t |

## LAB lines (report only)

- WARN TEXT FIT  [draft size] F4 #t0 "Details" is 0 px from the edge of #bar (from 0 s); F3 #t0 "Details" floats 68 % of the line height above "Reviews" beside it (from 0 s); F4 #t
- SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
- WARN SOUND VARIETY [draft size] 18 distinct sound takes, 1-9 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 3 parts
- PASS BED LEVEL [draft size] the bed sits -12.2 dB under the voice and -8.2 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
- LAB keyword jump: largest word 82 px at 1080 wide, 2.4x the median word (38 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.2 s - inside the rule (1.5 s); references about 2.3 s; still share 0.17
- LAB ticks: 0.34 high-band ticks a second against 5.00 picture actions a second; 21 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +11 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +3.5 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -15 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 227 deg against 228 deg of the previous reel = 1 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +11 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 21 % of actions have a hit, 0.34 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Summary: 23 pass, 0 fail, 7 warn, 16 skipped; VOICE (Kokoro) 19 s, FRAMES (1080x1920, 30 fps, crf 18) 984 s, SOUND + MUX 7 s, CHECK COPY (540x960) 2 s, OUTPUT QA 16 s, LAB (report only) 29 s; total 1069 s; app file 8.2 MB
