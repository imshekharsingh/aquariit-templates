DRAFT: PASS 6421e16a (showreel-88-pinchzoom, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 21.8 s, built in 184 s; run 51249251422, draft #5: Nov-look rework, after BAR: HOLDS acts Y)

# Draft gate: showreel-88-pinchzoom

Draft #5 (run 51249251422, branch claude/project-thread-dahe98, commit 6a05e91). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session). Rework drafts #3 run 51245581374 and #4 run 51247659766 passed on earlier scene versions (reviewer fixes followed). v1 drafts #1-#2 below in git history.

    SKIP LICENCE   [n/a for this reel] no real media in the config
    PASS PACE      [draft size] 53 words in 20.5 s = 2.58 words/s overall; sentences: 0.0s 8w 4.12/s ok; 3.0s 7w 3.33/s ok; 6.2s 8w 4.26/s ok; 8.9s 9w 2.71/s ok; 13.1s 13w 3.44/s ok;
    PASS STRAY     [draft size] nothing heard after the last scripted word
    PASS ENDING    [draft size] the last word ends at 20.5 s, 1.2 s before the video ends (21.8 s)
    PASS LOUD      [draft size] -14.0 LUFS, true peak -2.6 dBTP on the final MP4 (need -15 to -13, at most -1)
    PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 4x, move 1x, pop 2x, snap 2x, swish 5x, thud 5x, tick 4x, w | SOUND DETAIL: 8 element sou
    SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 1% of the frame at 5.0 s, over 25% fo
    PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
    SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
    PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.11 / 0.0 %, H3 1.2 %, H4 0.16, H5 0.004, H6 0.08; H7 WARN 0.011 at 15 deg / 0.005 at 234 deg (C 0.010+ each, 120+ deg apart; repor
    PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.2% of the frame, p99 C 0.113, C over 0.15 on 0.0%
    PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
    WARN SPREAD    [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): the lower third of the safe zone (y 59%-82% of the height) is 30% emp
    WARN DEMO      [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): inside the config's qa.subject over 44 samples: contrast p95-p5 60 (a
    SKIP HUE       [n/a for this reel] house look web-nov-classic (design/colour-ledger.json, core 9): the repeat test does not apply
    WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 0.3-2.9 s
    PASS BLACKBG   [draft size] background outside the subject: median brightness 17 of 255 over 44 samples (at most 32)
    SKIP GUESS     [n/a for this reel] not a guess reel
    SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
    SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
    PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
    PASS VARIETY   [draft size] 8 of 22 one-second frames look like frame 8 (36%; at most 60%, same shot = SSIM 0.65+): the shot changes
    SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.107 (gold 0.098), background 0.069 (
    PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
    SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
    PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 298 sound onsets)
    SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
    SKIP FILL      [n/a for this reel] Turns Out only
    SKIP ELEMENTS  [n/a for this reel] Turns Out only
    SKIP REUSE     [n/a for this reel] Turns Out only
    SKIP COVER     [n/a for this reel] Turns Out only
    PASS CALM      [draft size] the frame outside the subtitle band changes 1.6% in 0.2 s at the median (at most 3.5%), 2.0% on average (at most 5%; the 15 Nov "too wiggly" form cut
    PASS MUTE      [draft size] the fix moves 5.2% of the frame in 0.2 s at its most (15.6-17.1 s; at least 2%); the broken "before" 5.1% (4.8-6.3 s)
    SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
    WARN FLICKER   [draft size] 652 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 6.27 s (5.1), 13.43 s (6.6), 13.90 s (6.7), 15.80-16.1
    PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
    PASS N7        [draft size] median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
    PASS N14       [draft size] median hit offset -3 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
    PASS N5        [draft size] 22 % of actions have a hit, 0.18 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
    WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 161 px 1.1x, 3.0s 92 px 1.4x, 6.0s 92
    WARN LOOKKIT   [draft size] visible guide or path line #trace at 6.13 s (the path is invisible; only the slot shows); visible guide or path line #th1 at 9.13 s (the path is invis
    WARN MOTION    [draft size] M1 #card and #trace double exposure 7.67-7.87 s (one solid object at a time: the old one leaves or becomes the next); M1 #card and #th1 double exposur
    PASS TEXT FIT  [draft size] every text sits centred in its object, inside it, with air, and on its line (text fit, client 13 Dec; report-only until 20 Dec)
    SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
    WARN SOUND VARIETY [draft size] 20 distinct sound takes, 1-8 kinds in any 5 s, tuned pitch range 0 semitones over 1 cues, score in 3 parts
    WARN BED LEVEL [draft size] the bed sits -11.1 dB under the voice and -6.2 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
