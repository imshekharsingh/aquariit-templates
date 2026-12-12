DRAFT: PASS ac0cc9d9 (showreel-tech-tap-pay, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 19.1 s, built in 358 s)

# Draft gate: showreel-tech-tap-pay

The whole reel at 1080x1920 and 30 fps (checks run on a 540x960 copy) with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-11T19:15Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | PASS | draft size | 47 words in 17.7 s = 2.66 words/s overall; sentences: 0.0s 9w 3.33/s ok; 3.8s 8w 3.48/s ok; 7.2s 11w 3.69/s ok; 11.3s 9w 4.02/s ok; 14.9s 10w 3.57/s ok; pauses 1.10, 1.08, 1.10, 1.38 |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 17.7 s, 1.4 s before the video ends (19.1 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 4x, move 1x, snap 3x, swish 5x, thud 4x / SOUND DETAIL: 12 element sounds (from 21 cues); DENSITY max 2 in 1 s, mean 0.74 a second (limit 4 in 1 s); median -9.5 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 7% of the frame at 1.0 s, over 25% for 0.5 s+: never; cover 1.2 s 1%; hard background colour cuts: 11.1 s (146 to 84 deg) |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 29%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| HARMONY | PASS | draft size | (H1 100 %, H2 p99 0.11 / 0.0 %, H3 5.8 %, H4 0.61, H5 0.013, H6 0.19; H7 WARN 0.042 at 84 deg / 0.009 at 64 deg (C 0.010+ each, 120+ deg apart; report only); 39 samples; palette: the config's qa.palette; hero: the subject box the render recorded) |
| VIBRANCY | PASS | draft size | alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 5.8% of the frame, p99 C 0.113, C over 0.15 on 0.0% |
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
| VARIETY | PASS | draft size | 3 of 19 one-second frames look like frame 8 (16%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-tech-ai-memory: bright 0.184 (gold 0.154), background 0.096 (0.076), dark 40% (51%), grey 3% (11%), contrast 0.195 (0.172); washed-out frames 0 of 38 (none s) |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 263 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) straight bright bands sweeping the hero zone: 0 (at none; best line score 0.83, a sweep over 0.7 for 3+ steps; the 15 Nov glass sheen: 15 sweeps) |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | PASS | draft size | 573 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: none; one-frame jumps over 5.0 (2.5x the motion around them): none (tap-to-pay test render 2: panel vanish 7.5, token scramble 12.7) |
| SCRIPT | PASS | draft size | timed on the real voice (SCRIPT: TIMED line) |
| N7 | PASS | draft size | median move 0.60 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | WARN | draft size | hits +6.6 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | only 14 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 75 px 1.0x, 3.0s 75 px 1.0x, 6.0s 75 px 1.0x, 9.0s 75 px 1.0x, 12.0s 75 px 1.0x, 15.0s 75 px 1.0x, 18.0s 0 px 0.0x (owner 2 Dec, lab line 10 a; read |
| LOOKKIT | SKIP | n/a for this reel | look kit not on for this reel (config "look") |

## LAB lines (report only)

- LAB keyword jump: largest word 162 px at 1080 wide, 2.8x the median word (58 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 4.2 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.02
- LAB ticks: 0.05 high-band ticks a second against 1.15 picture actions a second; 14 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -50 ms against its frame (sound early by more than 45 ms; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +6.6 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -11 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 36 deg, saturation 29 %))
- OWNERCHECK N7 PASS: median move 0.60 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 WARN: hits +6.6 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 14 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 15 s, FRAMES (1080x1920, 30 fps, crf 18) 287 s, SOUND + MUX 6 s, CHECK COPY (540x960) 2 s, OUTPUT QA 19 s, LAB (report only) 23 s; total 358 s.
