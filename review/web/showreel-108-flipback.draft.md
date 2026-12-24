DRAFT: PASS 039362b6 (showreel-108-flipback, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 24.7 s, built in 166 s); run 51526736013, draft #1

# Draft gate: showreel-108-flipback

Draft #1 (run 51526736013, branch claude/project-thread-oy02ej). Transcribed from the Draft workflow log.

SOUND + MUX: 5 s
OUTPUT QA: 18 s
LAB (report only): 30 s
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 60 words in 22.4 s = 2.68 words/s overall; sentences: 0.0s 6w 3.85/s ok; 2.7s 13w 4.04/s ok; 7.0s 11w 3.46/s ok; 11.2s 9w 3.26/s ok; 15.0s 14w 4.02/s
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 22.4 s, 2.2 s before the video ends (24.7 s)
PASS LOUD      [draft size] -13.9 LUFS, true peak -2.5 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (scripts/blender/recordings): swish 10x, tap 8x, thud 1x, tick 14x | SOUND DETAIL: 22 element sounds (from 45 cues)
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 17% of the frame at 16.0 s, over 25%
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.15 / 0.0 %, H3 7.0 %, H4 0.44, H5 0.003, H6 0.26; H7 WARN 0.049 at 52 deg / 0.003 at 68 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 7.0% of the frame, p99 C 0.152, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
WARN SPREAD    [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): the lower third of the safe zone (y 59%-82% of the height) is 30% emp
PASS DEMO      [draft size] inside the subject box the render recorded over 50 samples: contrast p95-p5 181 (at least 64); saturation 0.29 and colourfulness 34 reported only (HAR
SKIP HUE       [n/a for this reel] house look web-nov-classic (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 2.6-8.6 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 17 of 255 over 50 samples (at most 32; not a black-look reel, so only a warning)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 5 of 25 one-second frames look like frame 16 (20%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.142 (gold 0.098), background 0.068 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 86% of 0.1 s steps, 739 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 2.3% in 0.2 s at the median (at most 3.5%), 3.8% on average (at most 5%; the 15 Nov "too wiggly" form cut
WARN MUTE      [draft size] no "qa": {"mute": {before, after}} in the config (web: declare the before/after moments)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 736 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.43-2.47 s (21.1), 4.43 s (31.5), 5.20 s (21.6), 21.2
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
WARN N14       [draft size] hits +10.7 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] only 14 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 144 px 4.0x, 3.0s 116 px 2.9x, 6.0s 11
SKIP LOOKKIT   [n/a for this reel] look kit not on for this reel (config "look")
WARN MOTION    [draft size] M1 #sF see-through 7.67-13.30 s; M3 #scr lands at 2.57 s with no reward; M5 one set from 6.33 s for 11.7 s (9 s at most); M6 4 of 49 moments cover und
PASS TEXT FIT  [draft size] every text sits centred in its object, inside it, with air, and on its line (text fit, client 13 Dec; report-only until 20 Dec)
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 12 distinct sound takes, 2-4 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 1 part
SKIP BED LEVEL [n/a for this reel] no bed line from the mixer
LAB keyword jump: largest word 154 px at 1080 wide, 3.3x the median word (42 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 3.5 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.18
LAB ticks: 0.28 high-band ticks a second against 1.96 picture actions a second; 14 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +7 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit +10.7 dB over the median level - OVER the rule (at most about 6 dB)
LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
LAB ground hue: 340 deg against 340 deg of the previous reel = 0 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 FAIL: hits +10.7 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: only 14 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
19 pass, 0 fail, 9 warn, 18 skipped; VOICE (Kokoro) 13 s, FRAMES (1080x1920, 30 fps, crf 18) 91 s, SOUND + MUX 5 s, CHECK COPY (540x960) 2 s, OUTPUT QA 18 s, LAB (report only) 30 s; total 166 s; app file 4.6 MB
