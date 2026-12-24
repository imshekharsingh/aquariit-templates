DRAFT: PASS 0e842e56 (showreel-106-headshake, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 24.9 s, built in 196 s); run 51527383906, draft #1

# Draft gate: showreel-106-headshake

Draft #1 (run 51527383906, branch claude/project-thread-oy02ej). Transcribed from the Draft workflow log.

SOUND + MUX: 5 s
OUTPUT QA: 20 s
LAB (report only): 42 s
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 61 words in 23.1 s = 2.64 words/s overall; sentences: 0.0s 8w 4.40/s ok; 2.8s 7w 3.24/s ok; 5.8s 16w 3.56/s ok; 11.4s 4w 3.39/s ok; 13.5s 12w 3.33/s o
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 23.1 s, 1.8 s before the video ends (24.9 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (scripts/blender/recordings): swish 6x, tap 4x, thud 17x, tick 9x | SOUND DETAIL: 13 element sounds (from 38 cues);
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 5% of the frame at 19.0 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.15 / 0.0 %, H3 1.6 %, H4 0.28, H5 0.003, H6 0.08; H7 WARN 0.023 at 15 deg / 0.003 at 67 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.6% of the frame, p99 C 0.148, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 3 px at 3.0 s
WARN SPREAD    [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): the lower third of the safe zone (y 59%-82% of the height) is 25% emp
PASS DEMO      [draft size] inside the subject box the render recorded over 50 samples: contrast p95-p5 122 (at least 64); saturation 0.21 and colourfulness 24 reported only (HAR
SKIP HUE       [n/a for this reel] house look web-nov-classic (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 2.6-8.6 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 17 of 255 over 50 samples (at most 32; not a black-look reel, so only a warning)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 10 of 25 one-second frames look like frame 5 (40%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.120 (gold 0.098), background 0.068 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 83% of 0.1 s steps, 775 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 2.3% in 0.2 s at the median (at most 3.5%), 2.7% on average (at most 5%; the 15 Nov "too wiggly" form cut
WARN MUTE      [draft size] no "qa": {"mute": {before, after}} in the config (web: declare the before/after moments)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 747 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.43-2.53 s (30.4), 11.27 s (11.3), 11.93 s (4.3), 12.
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
WARN N14       [draft size] hits +8.7 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
PASS N5        [draft size] 38 % of actions have a hit, 0.32 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 144 px 5.8x, 3.0s 67 px 1.8x, 6.0s 67
SKIP LOOKKIT   [n/a for this reel] look kit not on for this reel (config "look")
WARN MOTION    [draft size] M1 #sp and #uses double exposure 21.73-21.80 s (one solid object at a time: the old one leaves or becomes the next); M5 one set from 3.27 s for 21.6 s
WARN TEXT FIT  [draft size] F3 div.nm "Juniper" floats 119 % of the line height above "Flat white" beside it (from 0 s); F3 span.n "Flat white" sinks 51 % of the line height belo
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 11 distinct sound takes, 1-4 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 1 part
SKIP BED LEVEL [n/a for this reel] no bed line from the mixer
LAB keyword jump: largest word 102 px at 1080 wide, 2.9x the median word (35 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 3.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.19
LAB ticks: 0.32 high-band ticks a second against 1.20 picture actions a second; 38 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +25 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit +8.7 dB over the median level - OVER the rule (at most about 6 dB)
LAB effects against voice: -1.0 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -34 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
LAB ground hue: 260 deg against 340 deg of the previous reel = 80 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 FAIL: hits +8.7 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 PASS: 38 % of actions have a hit, 0.32 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
19 pass, 0 fail, 9 warn, 18 skipped; VOICE (Kokoro) 23 s, FRAMES (1080x1920, 30 fps, crf 18) 94 s, SOUND + MUX 5 s, CHECK COPY (540x960) 2 s, OUTPUT QA 20 s, LAB (report only) 42 s; total 196 s; app file 2.9 MB
