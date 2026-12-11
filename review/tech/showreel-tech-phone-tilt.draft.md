DRAFT: PASS 6b649492 (showreel-tech-phone-tilt, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 19.2 s, built in 354 s)

# Draft gate: showreel-tech-phone-tilt

The whole reel at 1080x1920 and 30 fps (checks run on a 540x960 copy) with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-11T18:30Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | PASS | draft size | 46 words in 17.6 s = 2.61 words/s overall; sentences: 0.0s 7w 3.37/s ok; 3.2s 8w 4.17/s ok; 6.3s 7w 3.57/s ok; 9.3s 7w 3.93/s ok; 12.2s 8w 3.85/s ok; 15.4s 9w 4.13/s ok; pauses 1.12, 1.14, 1.06, 1.12, 1.16 |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 17.6 s, 1.6 s before the video ends (19.2 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 3x, move 3x, snap 2x, swish 6x, thud 4x / SOUND DETAIL: 11 element sounds (from 17 cues); DENSITY max 3 in 1 s, mean 0.64 a second (limit 4 in 1 s); median -11.3 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 5.0 s, over 25% for 0.5 s+: never; cover 1.2 s 0%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 20%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| HARMONY | PASS | draft size | (H1 100 %, H2 p99 0.12 / 0.0 %, H3 3.0 %, H4 0.62, H5 0.023, H6 0.38; H7 WARN 0.020 at 255 deg / 0.025 at 247 deg (C 0.010+ each, 120+ deg apart; report only); 39 samples; palette: the config's qa.palette; hero: the subject box the render recorded) |
| VIBRANCY | PASS | draft size | alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 3.0% of the frame, p99 C 0.122, C over 0.15 on 0.0% |
| BULK | SKIP | n/a for this reel | web only |
| SPREAD | SKIP | n/a for this reel | web only |
| DEMO | SKIP | n/a for this reel | web only |
| HUE | SKIP | n/a for this reel | web only |
| FOCUS | SKIP | n/a for this reel | web only |
| BLACKBG | SKIP | n/a for this reel | web only |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) a 2.5D map built as a seekable scene (27 Nov 2026): the subject is the whole map, not one object that opens up (rules-tech.md K2 is the object-topic rule); FLOW, DEAD, VARIETY and FLICKER judge its motion |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 3 of 19 one-second frames look like frame 10 (16%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-tech-ai-memory: bright 0.174 (gold 0.154), background 0.083 (0.076), dark 49% (51%), grey 15% (11%), contrast 0.209 (0.172); washed-out frames 0 of 38 (none s) |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | 1 spoken numbers (2); 0 large numbers read in 13 frames, 0 places, 0 changing (counters); rolled past the voice: none |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 97% of 0.1 s steps, 270 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) straight bright bands sweeping the hero zone: 0 (at none; best line score 0.87, a sweep over 0.7 for 3+ steps; the 15 Nov glass sheen: 15 sweeps) |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | PASS | draft size | 576 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: none; one-frame jumps over 5.0 (2.5x the motion around them): none (tap-to-pay test render 2: panel vanish 7.5, token scramble 12.7) |
| SCRIPT | PASS | draft size | timed on the real voice (SCRIPT: TIMED line) |
| N7 | PASS | draft size | median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | WARN | draft size | hits +8.2 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | only 19 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 64 px 1.0x, 3.0s 64 px 1.0x, 6.0s 64 px 1.0x, 9.0s 64 px 1.0x, 12.0s 64 px 1.0x, 15.0s 64 px 1.0x, 18.0s 0 px 0.0x (owner 2 Dec, lab line 10 a; read |
| LOOKKIT | SKIP | n/a for this reel | look kit not on for this reel (config "look") |

## LAB lines (report only)

- LAB keyword jump: largest word 328 px at 1080 wide, 4.2x the median word (64 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.1 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.08
- LAB ticks: 0.05 high-band ticks a second against 2.66 picture actions a second; 19 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -54 ms against its frame (sound early by more than 45 ms; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +8.2 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 216 deg, saturation 68 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 WARN: hits +8.2 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 19 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 14 s, FRAMES (1080x1920, 30 fps, crf 18) 276 s, SOUND + MUX 6 s, CHECK COPY (540x960) 2 s, OUTPUT QA 26 s, LAB (report only) 24 s; total 354 s.
