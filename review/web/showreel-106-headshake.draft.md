DRAFT: PASS c6d4e828 (showreel-106-headshake, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 24.9 s, built in 170 s); run 51551699422, draft #1

# Draft gate: showreel-106-headshake

Draft #1 (run 51551699422, branch claude/project-thread-oy02ej). Transcribed from the Draft workflow log.

SOUND + MUX: 5 s
OUTPUT QA: 19 s
LAB (report only): 38 s
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 61 words in 22.9 s = 2.66 words/s overall; sentences: 0.0s 8w 4.40/s ok; 2.7s 7w 3.30/s ok; 5.6s 16w 3.56/s ok; 10.9s 4w 3.45/s ok; 13.4s 12w 3.26/s o
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 22.9 s, 2.0 s before the video ends (24.9 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -1.7 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (scripts/blender/recordings): swish 6x, tap 4x, thud 14x, tick 9x | SOUND DETAIL: 13 element sounds (from 38 cues);
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 5% of the frame at 19.0 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.18 / 0.0 %, H3 1.3 %, H4 0.23, H5 0.003, H6 0.08; H7 WARN 0.021 at 13 deg / 0.003 at 67 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.3% of the frame, p99 C 0.182, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 3 px at 2.5 s
WARN SPREAD    [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): the lower third of the safe zone (y 59%-82% of the height) is 42% emp
PASS DEMO      [draft size] inside the subject box the render recorded over 50 samples: contrast p95-p5 122 (at least 64); saturation 0.21 and colourfulness 24 reported only (HAR
SKIP HUE       [n/a for this reel] house look web-nov-classic (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 2.6-8.6 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 17 of 255 over 50 samples (at most 32; not a black-look reel, so only a warning)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 13 of 25 one-second frames look like frame 4 (52%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.118 (gold 0.098), background 0.068 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 80% of 0.1 s steps, 774 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 1.9% in 0.2 s at the median (at most 3.5%), 2.4% on average (at most 5%; the 15 Nov "too wiggly" form cut
WARN MUTE      [draft size] no "qa": {"mute": {before, after}} in the config (web: declare the before/after moments)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 747 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.30-2.43 s (23.0), 10.77 s (10.9), 12.10 s (6.2), 12.
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.42 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +6 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
PASS N5        [draft size] 41 % of actions have a hit, 0.24 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 144 px 5.8x, 3.0s 67 px 1.8x, 6.0s 67
SKIP LOOKKIT   [n/a for this reel] look kit not on for this reel (config "look")
WARN MOTION    [draft size] M1 #sp and #uses double exposure 21.73-21.80 s (one solid object at a time: the old one leaves or becomes the next); M3 #scr lands at 3.33 s with no r
WARN TEXT FIT  [draft size] F3 div.nm "Juniper" floats 119 % of the line height above "Flat white" beside it (from 0 s); F3 span.n "Flat white" sinks 51 % of the line height belo
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 11 distinct sound takes, 1-3 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 1 part
SKIP BED LEVEL [n/a for this reel] no bed line from the mixer
LAB keyword jump: largest word 78 px at 1080 wide, 2.1x the median word (36 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 4.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.24
LAB ticks: 0.24 high-band ticks a second against 1.49 picture actions a second; 41 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +6 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit -13.8 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.3 dB, mostly the voice)
LAB effects against voice: -2.2 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
LAB ground hue: 260 deg against 340 deg of the previous reel = 80 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.42 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +6 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 PASS: 41 % of actions have a hit, 0.24 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
20 pass, 0 fail, 8 warn, 18 skipped; VOICE (Kokoro) 21 s, FRAMES (1080x1920, 30 fps, crf 18) 75 s, SOUND + MUX 5 s, CHECK COPY (540x960) 2 s, OUTPUT QA 19 s, LAB (report only) 38 s; total 170 s; app file 2.6 MB
