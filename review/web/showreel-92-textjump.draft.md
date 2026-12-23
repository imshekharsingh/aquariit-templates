DRAFT: PASS 26598f42 (showreel-92-textjump, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 22.4 s, built in 188 s); run 51249178270, draft #1 (after BAR HOLDS + CRITIC READY on 26598f42, branch 869bdaf9)

# Draft gate: showreel-92-textjump

Draft #1 (run 51249178270, branch claude/trial-winner-look-1797996675 869bdaf9). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

PASS PACE      [draft size] 52 words in 20.1 s = 2.59 words/s overall; sentences: 0.0s 8w 4.26/s ok; 2.9s 7w 3.12/s ok; 6.1s 10w 3.52/s ok; 10.0s 8w 3.64/s ok; 13.1s 12w 3.37/s o
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 20.1 s, 2.3 s before the video ends (22.4 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): swish 5x, tap 9x, thud 4x, tick 5x | SOUND DETAIL: 14 element sounds (from 25 cues); DENSITY max 3 in 1
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
PASS HARMONY   [draft size] (H1 96 %, H2 p99 0.13 / 0.0 %, H3 1.2 %, H4 0.21, H5 0.003, H6 0.08; H7 WARN 0.017 at 18 deg / 0.003 at 67 deg (C 0.010+ each, 120+ deg apart; report 
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.2% of the frame, p99 C 0.133, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 1 px at 0.5 s
WARN SPREAD    [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): the lower third of the safe zone (y 59%-82% of the height) is 36% emp
WARN DEMO      [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): inside the subject box the render recorded over 45 samples: contrast 
WARN FOCUS     [draft size] no "qa": {"focus": {demo, subject, from, to}} in the config: declare the demo area and the subject box
PASS BLACKBG   [draft size] background outside the subject: median brightness 17 of 255 over 45 samples (at most 32; not a black-look reel, so only a warning)
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 10 of 22 one-second frames look like frame 15 (45%; at most 60%, same shot = SSIM 0.65+): the shot changes
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 57% of 0.1 s steps, 284 sound onsets)
PASS CALM      [draft size] the frame outside the subtitle band changes 0.4% in 0.2 s at the median (at most 3.5%), 1.2% on average (at most 5%; the 15 Nov "too wiggly" form cut 
WARN MUTE      [draft size] no "qa": {"mute": {before, after}} in the config (web: declare the before/after moments)
WARN FLICKER   [draft size] 672 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.93-3.03 s (9.3), 10.10 s (4.9), 12.70 s (6.3); one-f
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +41 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.09 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 143 px 5.2x, 3.0s 156 px 3.9x, 6.0s 15
WARN MOTION    [draft size] M1 #slotl see-through 14.67 s to the end; M1 #scr and #deck double exposure 3.30-3.33 s (one solid object at a time: the old one leaves or becomes the
WARN TEXT FIT  [draft size] F4 div.bs "20% OFF · LUMO HOM" is 1 px from the edge of #b0 (from 0.25 s); F4 #big "0 px" is 7 px from the edge of #deck (from 3.5 s); F4 #big "80 px"
WARN SOUND VARIETY [draft size] 12 distinct sound takes, 2-4 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 1 part
PASS BED LEVEL [draft size] the bed sits -12.0 dB under the voice and -7.4 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +41 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.09 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
