DRAFT: PASS a8182a22 (showreel-95-spinwobble, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 23.9 s, built in 197 s); run 51257129957, draft #1 (after BAR HOLDS + CRITIC READY on a8182a22)

# Draft gate: showreel-95-spinwobble

Draft #1 (run 51257129957, branch claude/project-thread-k8myjy). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 55 words in 21.5 s = 2.56 words/s overall; sentences: 0.0s 6w 3.53/s ok; 2.6s 14w 3.54/s ok; 7.5s 13w 3.74/s ok; 12.0s 7w 2.67/s ok; 15.7s 8w 4.35/s o
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 21.5 s, 2.4 s before the video ends (23.9 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): swish 7x, tap 6x, thud 7x, tick 10x | SOUND DETAIL: 16 element sounds (from 40 cues); DENSITY max 3 in 
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 3% of the frame at 6.5 s, over 25% fo
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.19 / 0.0 %, H3 1.9 %, H4 0.13, H5 0.003, H6 0.04; H7 WARN 0.023 at 22 deg / 0.003 at 67 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.9% of the frame, p99 C 0.194, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
WARN SPREAD    [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): the lower third of the safe zone (y 59%-82% of the height) is 43% emp
WARN DEMO      [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): inside the subject box the render recorded over 48 samples: contrast 
SKIP HUE       [n/a for this reel] house look web-nov-classic (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 2.6-8.6 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 17 of 255 over 48 samples (at most 32; not a black-look reel, so only a warning)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 6 of 24 one-second frames look like frame 3 (25%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.101 (gold 0.098), background 0.068 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 95% of 0.1 s steps, 352 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 0.9% in 0.2 s at the median (at most 3.5%), 1.4% on average (at most 5%; the 15 Nov "too wiggly" form cut 
WARN MUTE      [draft size] no "qa": {"mute": {before, after}} in the config (web: declare the before/after moments)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 716 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.57-2.77 s (30.4), 13.83 s (5.3), 15.63 s (4.6); one-
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +30 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] only 19 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; th
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 144 px 4.0x, 3.0s 156 px 3.9x, 6.0s 15
SKIP LOOKKIT   [n/a for this reel] look kit not on for this reel (config "look")
WARN MOTION    [draft size] M1 #vb see-through 7.77-8.07 s; M1 #vb and #fb double exposure 14.67-14.70 s (one solid object at a time: the old one leaves or becomes the next); M1 
WARN TEXT FIT  [draft size] F4 #big "25 px" is 7 px from the edge of #deck (from 3.5 s); F4 #big "0 px" is 7 px from the edge of #deck (from 15.75 s) (text fit, client 13 Dec; re
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 12 distinct sound takes, 2-4 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 1 part
PASS BED LEVEL [draft size] the bed sits -14.8 dB under the voice and -10.0 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 218 px at 1080 wide, 5.7x the median word (36 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 1.5 s - inside the rule (1.5 s); references about 2.3 s; still share 0.01
LAB ticks: 0.08 high-band ticks a second against 4.69 picture actions a second; 19 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +30 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit -12.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +8.9 dB, mostly the voice)
LAB effects against voice: -8.5 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 300 deg against 230 deg of the previous reel = 70 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +30 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: only 19 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
19 pass, 0 fail, 10 warn, 17 skipped; VOICE (Kokoro) 22 s, FRAMES (1080x1920, 30 fps, crf 18) 89 s, SOUND + MUX 10 s, CHECK COPY (540x960) 3 s, OUTPUT QA 20 s, LAB (report only) 45 s; total 197 s; app file 2.6 MB
