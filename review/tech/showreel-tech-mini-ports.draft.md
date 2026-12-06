DRAFT: PASS c9ef50ac (showreel-tech-mini-ports, 540x960 30 fps, real voice (Kokoro here), 17.1 s, built in 150 s)

# Draft gate: showreel-tech-mini-ports

Draft run 47657162994 (branch claude/tech-mini-ports-fix1). Copied from the run log (the artifact host is blocked in sessions).

- LICENCE WARN: [draft size] no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026)
- PACE PASS: [draft size] 39 words in 14.4 s = 2.70 words/s overall; sentences: 1.2s 5w 2.84/s ok; 3.7s 2w 5.88/s quick (short line, warning); 5.1s 12w 3.90/s ok; 9.1s 12w 3.33
- STRAY PASS: [draft size] nothing heard after the last scripted word
- ENDING PASS: [draft size] the last word ends at 15.6 s, 1.5 s before the video ends (17.1 s)
- LOUD PASS: [draft size] -13.9 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1)
- SOUND PASS: [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 1x, hit 3x, move 2x, pop 1x, snap 1x, swish 4x, tick 10x | SOUND DETAIL: 13 element sounds (from 2
- COLOUR SKIP: [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 16.0 s, over 25% f
- EDGES PASS: [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
- GRADE SKIP: [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
- BULK SKIP: [n/a for this reel] web only
- VIBRANCY SKIP: [n/a for this reel] web only
- SPREAD SKIP: [n/a for this reel] web only
- DEMO SKIP: [n/a for this reel] web only
- HUE SKIP: [n/a for this reel] web only
- FOCUS SKIP: [n/a for this reel] web only
- BLACKBG SKIP: [n/a for this reel] web only
- GUESS SKIP: [n/a for this reel] not a guess reel
- GLOW SKIP: [final only] (final only: 3D look only, judged on the render) 3D look only
- HERO SKIP: [final only] (final only: tech only, judged on the render) a 2.5D map built as a seekable scene (27 Nov 2026): the subject is the whole map, not one object that op
- POP PASS: [draft size] 1 elements arrive fast; none arrives with 80%+ of its change in 2 frames (the quickest: 66% complete after 2 frames)
- VARIETY PASS: [draft size] 4 of 17 one-second frames look like frame 0 (24%; at most 60%, same shot = SSIM 0.65+): the shot changes
- LOOK SKIP: [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-tech-ai-memory: bright 0.259 (gold 0.154), background 0.095
- NUMBERS PASS: [draft size (OCR on 540 px frames)] 4 spoken numbers (5, 10, 3, 40); 3 large numbers read in 50 frames, 3 places, 0 changing (counters); rolled past the voice: none
- SYNC SKIP: [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
- DEAD PASS: [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 84% of 0.1 s steps, 193 sound onsets)
- SHEEN SKIP: [final only] (final only: tech only, judged on the render) straight bright bands sweeping the hero zone: 0 (at none; best line score 0.70, a sweep over 0.7 for 3+
- FILL SKIP: [n/a for this reel] Turns Out only
- ELEMENTS SKIP: [n/a for this reel] Turns Out only
- REUSE SKIP: [n/a for this reel] Turns Out only
- COVER SKIP: [n/a for this reel] Turns Out only
- CALM SKIP: [n/a for this reel] web only
- MUTE SKIP: [n/a for this reel] no "qa": {"mute": {before, after}} in the config
- SPLIT SKIP: [n/a for this reel] no [data-pane] before / after panes recorded
- FLICKER PASS: [draft size] 513 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: none; one-frame jumps over 5.0 (2.5x the motion around
- N7 WARN: [draft size] median move 0.47 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- N14 WARN: [draft size] hits +6.6 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- N5 WARN: [draft size] 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
- N4 WARN: [draft size] 67 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 6.0s 200 px 3.6x, 9.0s 200 px 3.6x (owner
