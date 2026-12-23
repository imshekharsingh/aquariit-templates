DRAFT: PASS effdfd69 (showreel-96-popjump, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 23.9 s, built in 166 s); run 51279176687, draft #1 (after BAR HOLDS + CRITIC READY on 945f16ae; bracket-only change to effdfd69)

# Draft gate: showreel-96-popjump

Draft #1 (run 51279176687, branch claude/project-thread-hn0vvy). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

LAB (report only): 33 s
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 49 words in 22.0 s = 2.23 words/s overall; sentences: 0.0s 8w 4.26/s ok; 3.3s 8w 2.78/s ok; 7.3s 5w 3.52/s ok; 9.5s 8w 2.99/s ok; 13.2s 6w 2.73/s ok; 
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 22.0 s, 1.9 s before the video ends (23.9 s)
PASS LOUD      [draft size] -14.1 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): swish 9x, tap 7x, thud 9x, tick 7x | SOUND DETAIL: 14 element sounds (from 34 cues); DENSITY max 3 in 1
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 5.5 s, over 25% fo
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.18 / 0.0 %, H3 1.8 %, H4 0.17, H5 0.003, H6 0.04; H7 WARN 0.018 at 19 deg / 0.003 at 66 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.8% of the frame, p99 C 0.179, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
WARN SPREAD    [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): the lower third of the safe zone (y 59%-82% of the height) is 46% emp
WARN DEMO      [draft size] waived (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md): inside the subject box the render recorded over 48 samples: contrast 
SKIP HUE       [n/a for this reel] house look web-nov-classic (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 2.6-8.6 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 17 of 255 over 48 samples (at most 32; not a black-look reel, so only a warning)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 5 of 24 one-second frames look like frame 4 (21%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.102 (gold 0.098), background 0.068 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 70% of 0.1 s steps, 370 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 0.8% in 0.2 s at the median (at most 3.5%), 1.6% on average (at most 5%; the 15 Nov "too wiggly" form cut 
WARN MUTE      [draft size] no "qa": {"mute": {before, after}} in the config (web: declare the before/after moments)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 717 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 3.33 s (6.0); one-frame jumps over 5.0 (2.5x the motio
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset -12 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.04 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 148 px 4.1x, 3.0s 156 px 3.9x, 6.0s 15
SKIP LOOKKIT   [n/a for this reel] look kit not on for this reel (config "look")
WARN MOTION    [draft size] M1 #dim see-through 19.83-21.30 s; M1 #dim fades out in place 0.30-0.37 s; M1 #dim fades in in place 0.70-0.77 s; M1 #dim fades out in place 1.10-1.17
WARN TEXT FIT  [draft size] F3 div.btn "Add to cart" sinks 52 % of the line height below "Sign up" beside it (from 0 s); F3 div.t "Get 10% off" floats 455 % of the line height ab
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 14 distinct sound takes, 2-3 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 1 part
PASS BED LEVEL [draft size] the bed sits -13.4 dB under the voice and -8.4 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 170 px at 1080 wide, 5.0x the median word (34 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 2.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.37
LAB ticks: 0.04 high-band ticks a second against 2.85 picture actions a second; 34 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset -12 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit -12.2 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +7.0 dB, mostly the voice)
LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 300 deg against 264 deg of the previous reel = 36 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
