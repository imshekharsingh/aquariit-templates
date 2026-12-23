DRAFT: PASS b76952fa (showreel-97-toggle, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 23.7 s, built in 151 s); run 51295952593, draft #1 (after BAR HOLDS + CRITIC READY, round 5)

# Draft gate: showreel-97-toggle

Draft #1 (run 51295952593, branch claude/trial-25-27). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

PASS PACE      [draft size] 55 words in 21.7 s = 2.54 words/s overall; sentences: 0.0s 8w 4.40/s ok; 2.8s 9w 3.57/s ok; 6.5s 8w 3.45/s ok; 9.9s 19w 3.36/s ok; 16.5s 5w 2.66/s ok;
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 21.7 s, 2.0 s before the video ends (23.7 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): rewind 1x, swish 5x, tap 11x, thud 9x, tick 8x | SOUND DETAIL: 19 element sounds (from 50 cues); DENSIT
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.15 / 0.0 %, H3 2.0 %, H4 0.14, H5 0.003, H6 0.08; H7 WARN 0.019 at 38 deg / 0.003 at 67 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 2.0% of the frame, p99 C 0.148, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
WARN SPREAD    [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): the lower third of the safe zone (y 59%-82% of the height) is 45% emp
PASS DEMO      [draft size] inside the subject box the render recorded over 49 samples: contrast p95-p5 141 (at least 64); saturation 0.21 and colourfulness 33 reported only (HAR
WARN FOCUS     [draft size] no "qa": {"focus": {demo, subject, from, to}} in the config: declare the demo area and the subject box
PASS BLACKBG   [draft size] background outside the subject: median brightness 17 of 255 over 49 samples (at most 32; not a black-look reel, so only a warning)
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 6 of 24 one-second frames look like frame 3 (25%; at most 60%, same shot = SSIM 0.65+): the shot changes
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 93% of 0.1 s steps, 392 sound onsets)
PASS CALM      [draft size] the frame outside the subtitle band changes 1.1% in 0.2 s at the median (at most 3.5%), 1.4% on average (at most 5%; the 15 Nov "too wiggly" form cut 
WARN MUTE      [draft size] no "qa": {"mute": {before, after}} in the config (web: declare the before/after moments)
WARN FLICKER   [draft size] 710 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.37-2.43 s (49.0), 14.13 s (5.2), 18.60 s (7.1), 21.0
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +4 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
PASS N5        [draft size] 50 % of actions have a hit, 0.17 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 143 px 1.0x, 3.0s 128 px 3.6x, 6.0s 12
WARN MOTION    [draft size] M1 #gr and #rw double exposure 1.13-1.30 s (one solid object at a time: the old one leaves or becomes the next); M1 #sp and #uses double exposure 19.6
WARN TEXT FIT  [draft size] F1 #ov "+15%" sits high in #gr by 40 % of its height (from 0.75 s); F4 #ov "+15%" is 0 px from the edge of #gr (from 0.75 s) (text fit, client 13 Dec;
WARN SOUND VARIETY [draft size] 16 distinct sound takes, 1-4 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 1 part
PASS BED LEVEL [draft size] the bed sits -15.7 dB under the voice and -10.8 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +4 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 PASS: 50 % of actions have a hit, 0.17 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
