DRAFT: PASS fdcc7927 (showreel-107-innerradius, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 24.8 s, built in 399 s); run 51525566879, draft #1

# Draft gate: showreel-107-innerradius

Draft #1 (run 51525566879, branch claude/project-thread-oy02ej). Transcribed from the Draft workflow log.

SOUND + MUX: 7 s
OUTPUT QA: 109 s
LAB (report only): 38 s
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 60 words in 22.3 s = 2.69 words/s overall; sentences: 0.0s 7w 3.80/s ok; 2.8s 9w 3.85/s ok; 6.1s 14w 4.12/s ok; 10.6s 10w 3.47/s ok; 14.6s 5w 3.42/s o
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 22.3 s, 2.4 s before the video ends (24.8 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (scripts/blender/recordings): swish 3x, tap 14x, thud 2x, tick 16x | SOUND DETAIL: 30 element sounds (from 59 cues)
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 8% of the frame at 19.5 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.17 / 0.0 %, H3 3.7 %, H4 0.52, H5 0.003, H6 0.47; H7 WARN 0.030 at 71 deg / 0.003 at 67 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 3.7% of the frame, p99 C 0.168, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 61 px at 15.5
WARN SPREAD    [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): the lower third of the safe zone (y 59%-82% of the height) is 24% emp
PASS DEMO      [draft size] inside the subject box the render recorded over 50 samples: contrast p95-p5 138 (at least 64); saturation 0.17 and colourfulness 50 reported only (HAR
SKIP HUE       [n/a for this reel] house look web-nov-classic (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 2.6-8.6 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 17 of 255 over 50 samples (at most 32; not a black-look reel, so only a warning)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 6 of 25 one-second frames look like frame 20 (24%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.
PASS NUMBERS   [draft size (OCR on 540 px frames)] 5 spoken numbers (20, 28, 60, 20, 40); 40 large numbers read in 54 frames, 2 places, 2 changing (counters); rolled past the voice: none
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 85% of 0.1 s steps, 800 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 1.1% in 0.2 s at the median (at most 3.5%), 2.2% on average (at most 5%; the 15 Nov "too wiggly" form cut
WARN MUTE      [draft size] no "qa": {"mute": {before, after}} in the config (web: declare the before/after moments)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 742 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 6.30 s (5.3), 6.50 s (12.2), 9.50-9.60 s (18.4), 13.90
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.42 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset -10 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
PASS N5        [draft size] 23 % of actions have a hit, 0.48 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 144 px 1.0x, 3.0s 128 px 3.2x, 6.0s 12
SKIP LOOKKIT   [n/a for this reel] look kit not on for this reel (config "look")
WARN MOTION    [draft size] M1 #w0 see-through 11.13-16.30 s; M1 #even see-through 18.07-18.63 s; M1 #w3 and #deck double exposure 7.03-7.13 s (one solid object at a time: the ol
PASS TEXT FIT  [draft size] every text sits centred in its object, inside it, with air, and on its line (text fit, client 13 Dec; report-only until 20 Dec)
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 14 distinct sound takes, 1-4 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 1 part
SKIP BED LEVEL [n/a for this reel] no bed line from the mixer
LAB keyword jump: largest word 114 px at 1080 wide, 1.7x the median word (48 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 1.4 s - inside the rule (1.5 s); references about 2.3 s; still share 0.10
LAB ticks: 0.48 high-band ticks a second against 2.91 picture actions a second; 23 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset -10 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit +4.7 dB over the median level - inside the rule (at most about 6 dB)
LAB effects against voice: -5.7 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
LAB ground hue: 300 deg against 340 deg of the previous reel = 40 deg apart - inside the rule (40+ deg) (one ground is nearly neutral, so hue says little: judge by the palettes); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.42 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset -10 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 PASS: 23 % of actions have a hit, 0.48 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
21 pass, 0 fail, 7 warn, 18 skipped; VOICE (Kokoro) 23 s, FRAMES (1080x1920, 30 fps, crf 18) 209 s, SOUND + MUX 7 s, CHECK COPY (540x960) 3 s, OUTPUT QA 109 s, LAB (report only) 38 s; total 399 s; app file 2.5 MB
