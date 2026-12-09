DRAFT: PASS d8ecda43 (showreel-tech-three-cams, 540x960 30 fps, real voice (Kokoro here), 17.9 s, built in 199 s)

# Draft gate: showreel-tech-three-cams

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-09T11:49Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | PASS | draft size | 44 words in 16.8 s = 2.63 words/s overall; sentences: 0.0s 6w 3.19/s ok; 3.0s 10w 3.50/s ok; 6.2s 8w 3.25/s ok; 9.8s 12w 3.43/s ok; 14.5s 8w 3.54/s ok; pauses 1.16, 0.30, 1.12, 1.22 |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 16.8 s, 1.1 s before the video ends (17.9 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 4x, click 5x, hit 2x, move 4x, snap 1x, swish 22x, thud 13x, whoosh  / SOUND DETAIL: 26 element sounds (from 42 cues); DENSITY max 3 in 1 s, mean 1.47 a second (limit 4 in 1 s); median -9.5 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 0% of the frame at 17.0 s, over 25% for 0.5 s+: never; cover 1.2 s 0%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 10%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | SKIP | n/a for this reel | web only |
| VIBRANCY | SKIP | n/a for this reel | web only |
| SPREAD | SKIP | n/a for this reel | web only |
| DEMO | SKIP | n/a for this reel | web only |
| HUE | SKIP | n/a for this reel | web only |
| FOCUS | SKIP | n/a for this reel | web only |
| BLACKBG | SKIP | n/a for this reel | web only |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) a 2.5D map built as a seekable scene (27 Nov 2026): the subject is the whole map, not one object that opens up (rules-tech.md K2 is the object-topic rule); FLOW, DEAD, VARIETY and FLICKER judge its motion |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 2 of 18 one-second frames look like frame 0 (11%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-tech-ai-memory: bright 0.189 (gold 0.154), background 0.111 (0.076), dark 31% (51%), grey 5% (11%), contrast 0.178 (0.172); washed-out frames 0 of 36 (none s) |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | 2 spoken numbers (3, 3); 10 large numbers read in 22 frames, 3 places, 0 changing (counters); rolled past the voice: none |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 254 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) straight bright bands sweeping the hero zone: 1 (at 16.0 s; best line score 0.89, a sweep over 0.7 for 3+ steps; the 15 Nov glass sheen: 15 sweeps) |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | waived (owner chat 9 Dec 2026, rework: only the two declared sideways pushes, the cards push-in at 13.86-14.46 s and the loop push at 17.55-18.15 s; every other A-B-A was smoothed and must read clean; the owner chat checks both pushes by eye): 535 frames at 30 |
| N7 | PASS | draft size | median move 0.40 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | PASS | draft size | median hit offset -2 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | PASS | draft size | 28 % of actions have a hit, 0.17 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 192 px 3.0x, 3.0s 192 px 3.3x, 6.0s 192 px 3.0x, 9.0s 192 px 3.0x, 12.0s 192 px 3.0x, 15.0s 192 px 3.0x (owner 2 Dec, lab line 10 a; read from the s |

## LAB lines (report only)

- LAB keyword jump: largest word 250 px at 1080 wide, 4.0x the median word (59 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.06
- LAB ticks: 0.17 high-band ticks a second against 3.37 picture actions a second; 28 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -2 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +6.1 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: -3.5 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -18 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 210 deg, saturation 32 %))
- OWNERCHECK N7 PASS: median move 0.40 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 PASS: median hit offset -2 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 28 % of actions have a hit, 0.17 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 18 s, FRAMES (540x960, 30 fps) 116 s, SOUND + MUX 4 s, OUTPUT QA 38 s, LAB (report only) 18 s; total 199 s.
