DRAFT: PASS 702bb8ac (showreel-96-ticker, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 23.4 s, built in 213 s); run 51277108218, draft #1 (after BAR HOLDS + CRITIC READY on local draft 702bb8ac)

# Draft gate: showreel-96-ticker

Draft #1 (run 51277108218, branch claude/trial-25-27 5b5c0469). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

PASS PACE      [draft size] 56 words in 21.5 s = 2.60 words/s overall; sentences: 0.0s 8w 4.04/s ok; 3.0s 8w 3.54/s ok; 6.3s 8w 3.51/s ok; 9.5s 13w 3.07/s ok; 14.4s 12w 3.43/s ok
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 21.5 s, 1.9 s before the video ends (23.4 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): swish 5x, tap 5x, thud 5x, tick 12x | SOUND DETAIL: 17 element sounds (from 37 cues); DENSITY max 3 in 
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.15 / 0.0 %, H3 1.2 %, H4 0.16, H5 0.003, H6 0.08; H7 WARN 0.017 at 21 deg / 0.003 at 67 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.2% of the frame, p99 C 0.152, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
WARN SPREAD    [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): the lower third of the safe zone (y 59%-82% of the height) is 40% emp
PASS DEMO      [draft size] inside the subject box the render recorded over 47 samples: contrast p95-p5 98 (at least 64); saturation 0.21 and colourfulness 20 reported only (HARM
WARN FOCUS     [draft size] no "qa": {"focus": {demo, subject, from, to}} in the config: declare the demo area and the subject box
PASS BLACKBG   [draft size] background outside the subject: median brightness 17 of 255 over 47 samples (at most 32; not a black-look reel, so only a warning)
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 6 of 23 one-second frames look like frame 5 (26%; at most 60%, same shot = SSIM 0.65+): the shot changes
PASS NUMBERS   [draft size (OCR on 540 px frames)] 1 spoken numbers (50); 0 large numbers read in 13 frames, 0 places, 0 changing (counters); rolled past the voice: none
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 365 sound onsets)
PASS CALM      [draft size] the frame outside the subtitle band changes 1.7% in 0.2 s at the median (at most 3.5%), 2.1% on average (at most 5%; the 15 Nov "too wiggly" form cut 
WARN MUTE      [draft size] no "qa": {"mute": {before, after}} in the config (web: declare the before/after moments)
WARN FLICKER   [draft size] 702 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 3.07-3.27 s (24.5), 19.93-20.73 s (10.9), 21.47 s (4.6
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +3 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] only 19 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.09 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; th
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 143 px 3.6x, 3.0s 128 px 3.6x, 6.0s 12
WARN MOTION    [draft size] M1 #barO see-through 1.73-2.17 s; M1 #barO see-through 3.10-3.60 s; M1 #barO see-through 4.33-4.77 s; M1 #barO see-through 5.30-5.80 s; M1 #barO see-t
WARN TEXT FIT  [draft size] F2 #c1 "Rain clears by noo" spills 172 px out of #bar (from 0 s); F2 i "·" spills 49 px out of #bar (from 0.5 s); F2 #c1 "Trains on time" spills 68 px
WARN SOUND VARIETY [draft size] 12 distinct sound takes, 2-3 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 1 part
PASS BED LEVEL [draft size] the bed sits -14.1 dB under the voice and -9.1 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +3 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: only 19 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.09 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
