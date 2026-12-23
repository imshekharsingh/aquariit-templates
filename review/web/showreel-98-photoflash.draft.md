DRAFT: PASS 7c4b7c26 (showreel-98-photoflash, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 24.3 s, built in 231 s); run 51385882155, draft #3 (photos redrawn, products clear of their prices)

# Draft gate: showreel-98-photoflash

Draft #3 (run 51385882155, branch claude/trial-98-render). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

PASS PACE      [draft size] 55 words in 22.4 s = 2.46 words/s overall; sentences: 0.0s 9w 3.85/s ok; 3.3s 7w 2.54/s ok; 7.0s 9w 3.52/s ok; 10.6s 18w 3.15/s ok; 17.6s 6w 3.53/s ok
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 22.4 s, 1.9 s before the video ends (24.3 s)
PASS LOUD      [draft size] -13.9 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): tap 32x, tick 7x | SOUND DETAIL: 39 element sounds (from 76 cues); DENSITY max 3 in 1 s, mean 1.76 a se
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.15 / 0.0 %, H3 5.8 %, H4 0.40, H5 0.003, H6 0.25; H7 WARN 0.051 at 63 deg / 0.003 at 67 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 5.8% of the frame, p99 C 0.145, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 76 px at 7.5 
WARN SPREAD    [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): the lower third of the safe zone (y 59%-82% of the height) is 35% emp
PASS DEMO      [draft size] inside the subject box the render recorded over 50 samples: contrast p95-p5 117 (at least 64); saturation 0.59 and colourfulness 47 reported only (HAR
WARN FOCUS     [draft size] no "qa": {"focus": {demo, subject, from, to}} in the config: declare the demo area and the subject box
PASS BLACKBG   [draft size] background outside the subject: median brightness 17 of 255 over 50 samples (at most 32; not a black-look reel, so only a warning)
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 9 of 24 one-second frames look like frame 7 (38%; at most 60%, same shot = SSIM 0.65+): the shot changes
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 94% of 0.1 s steps, 656 sound onsets)
PASS CALM      [draft size] the frame outside the subtitle band changes 2.7% in 0.2 s at the median (at most 3.5%), 3.6% on average (at most 5%; the 15 Nov "too wiggly" form cut 
WARN MUTE      [draft size] no "qa": {"mute": {before, after}} in the config (web: declare the before/after moments)
WARN FLICKER   [draft size] 725 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 3.63-3.77 s (34.8), 12.97 s (12.9); one-frame jumps ov
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +16 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
PASS N5        [draft size] 65 % of actions have a hit, 0.16 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] taste: reported, not blocking (lean mode, design/BRIEF.md): 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % 
WARN MOTION    [draft size] M1 #sp and #uses double exposure 19.47-19.50 s (one solid object at a time: the old one leaves or becomes the next); M1 #big and #uses double exposure
PASS TEXT FIT  [draft size] every text sits centred in its object, inside it, with air, and on its line (text fit, client 13 Dec; report-only until 20 Dec)
WARN SOUND VARIETY [draft size] 8 distinct sound takes, 1-2 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 1 part
OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +16 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 PASS: 65 % of actions have a hit, 0.16 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
