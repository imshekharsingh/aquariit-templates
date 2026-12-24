DRAFT: PASS 04ed5ae0 (showreel-109-glowbox, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 24.4 s, built in 168 s); run 51526739639, draft #1

# Draft gate: showreel-109-glowbox

Draft #1 (run 51526739639, branch claude/project-thread-oy02ej). Transcribed from the Draft workflow log.

SOUND + MUX: 5 s
OUTPUT QA: 15 s
LAB (report only): 30 s
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 58 words in 22.0 s = 2.63 words/s overall; sentences: 0.0s 8w 4.26/s ok; 2.9s 14w 4.00/s ok; 7.4s 11w 3.33/s ok; 11.8s 8w 3.23/s ok; 15.4s 11w 3.18/s
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 22.0 s, 2.4 s before the video ends (24.4 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (scripts/blender/recordings): swish 9x, tap 8x, thud 1x, tick 12x | SOUND DETAIL: 20 element sounds (from 42 cues);
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 4% of the frame at 19.0 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.17 / 0.0 %, H3 4.4 %, H4 0.32, H5 0.003, H6 0.14; H7 WARN 0.056 at 68 deg / 0.003 at 67 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 4.4% of the frame, p99 C 0.169, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
WARN SPREAD    [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): the lower third of the safe zone (y 59%-82% of the height) is 28% emp
PASS DEMO      [draft size] inside the subject box the render recorded over 49 samples: contrast p95-p5 179 (at least 64); saturation 0.26 and colourfulness 45 reported only (HAR
SKIP HUE       [n/a for this reel] house look web-nov-classic (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 2.6-8.6 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 17 of 255 over 49 samples (at most 32; not a black-look reel, so only a warning)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 6 of 24 one-second frames look like frame 7 (25%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.121 (gold 0.098), background 0.068 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 97% of 0.1 s steps, 731 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 1.7% in 0.2 s at the median (at most 3.5%), 1.9% on average (at most 5%; the 15 Nov "too wiggly" form cut
WARN MUTE      [draft size] no "qa": {"mute": {before, after}} in the config (web: declare the before/after moments)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 733 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 16.47-16.63 s (18.2), 17.50-17.70 s (59.7), 18.40-18.4
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
WARN N14       [draft size] hit offset +128 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice); hits +10.2 dB over the bed (rule at most 6.5) (owner 2 Dec, l
WARN N5        [draft size] only 9 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 144 px 1.0x, 3.0s 116 px 2.9x, 6.0s 11
SKIP LOOKKIT   [n/a for this reel] look kit not on for this reel (config "look")
WARN MOTION    [draft size] M1 #grid and #cor double exposure 13.30-13.37 s (one solid object at a time: the old one leaves or becomes the next); M1 #p0 vanishes on one frame at
PASS TEXT FIT  [draft size] every text sits centred in its object, inside it, with air, and on its line (text fit, client 13 Dec; report-only until 20 Dec)
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 13 distinct sound takes, 2-3 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 1 part
SKIP BED LEVEL [n/a for this reel] no bed line from the mixer
LAB keyword jump: largest word 168 px at 1080 wide, 3.1x the median word (42 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 2.2 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.04
LAB ticks: 0.20 high-band ticks a second against 1.80 picture actions a second; 9 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +128 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit +10.2 dB over the median level - OVER the rule (at most about 6 dB)
LAB effects against voice: -12.0 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
LAB ground hue: 285 deg against 340 deg of the previous reel = 55 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 FAIL: hit offset +128 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice); hits +10.2 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: only 9 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
19 pass, 0 fail, 9 warn, 18 skipped; VOICE (Kokoro) 13 s, FRAMES (1080x1920, 30 fps, crf 18) 96 s, SOUND + MUX 5 s, CHECK COPY (540x960) 2 s, OUTPUT QA 15 s, LAB (report only) 30 s; total 168 s; app file 3.0 MB
