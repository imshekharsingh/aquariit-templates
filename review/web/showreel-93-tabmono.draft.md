DRAFT: PASS b2b72ca4 (showreel-93-tabmono, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 25.0 s, built in 147 s); run 51260817494, draft #1 (after BAR HOLDS + CRITIC READY on b2b72ca4)

# Draft gate: showreel-93-tabmono

Draft #1 (run 51260817494, branch claude/project-thread-usik3k). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

```
VOICE (Kokoro): 14 s
FRAMES (1080x1920, 30 fps, crf 18): 65 s
SOUND + MUX: 8 s
CHECK COPY (540x960): 2 s
OUTPUT QA: 14 s
LAB (report only): 35 s

DRAFT CHECKS for showreel-93-tabmono (25.0 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 58 words in 23.1 s = 2.52 words/s overall; sentences: 0.0s 4w 2.15/s ok; 2.4s 7w 4.38/s ok; 4.6s 8w 3.31/s ok; 7.7s 5w 3.33/s ok; 9.9s 8w 2.20/s ok; 1
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 23.1 s, 1.9 s before the video ends (25.0 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 4x, pop 6x, swish 6x, thud 6x, tick 14x | SOUND DETAIL: 20 element sounds (from 46 cues);
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 5.5 s, over 25% fo
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.14 / 0.0 %, H3 1.3 %, H4 0.27, H5 0.004, H6 0.07; H7 WARN 0.013 at 167 deg / 0.004 at 229 deg (C 0.010+ each, 120+ deg apart; repo
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.3% of the frame, p99 C 0.139, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 11 px at 2.5 
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 3% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 88% at 4.5 s
PASS DEMO      [draft size] inside the config's qa.subject over 50 samples: contrast p95-p5 185 (at least 64); saturation 0.18 and colourfulness 16 reported only (HARMONY judges 
SKIP HUE       [n/a for this reel] house look web-nov-classic (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 2.9-6.0 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 18 of 255 over 50 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 8 of 25 one-second frames look like frame 13 (32%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.130 (gold 0.098), background 0.069 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 99% of 0.1 s steps, 377 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 1.2% in 0.2 s at the median (at most 3.5%), 1.7% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 4.8% of the frame in 0.2 s at its most (17.6-19.1 s; at least 2%); the broken "before" 7.9% (4.8-6.3 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 750 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 4.30-4.60 s (19.9), 12.93 s (20.3); one-frame jumps ov
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +24 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
PASS N4        [draft size] 100 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more) (owner 2 Dec, lab line 10 a; read from the scene 
WARN LOOKKIT   [draft size] text scaled at rest (x1.120): #ttl "Morning run" from 0.00 s; text scaled at rest (x1.120): #lapP "Lap 2" from 0.00 s; text scaled at rest (x1.120): s
WARN MOTION    [draft size] M1 #m1 see-through 15.13-16.87 s; M1 #m3 vanishes on one frame at 4.17 s (leave: move out or become the next); M5 one set from 13.87 s for 9.7 s (9 s 
WARN TEXT FIT  [draft size] F4 div.g "Ag 10" is 7 px from the edge of #deck (from 9 s); F3 i.pt-tok "tabular-nums;" sinks 51 % of the line height below "32.49" beside it (from 12
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 18 distinct sound takes, 2-8 kinds in any 5 s, tuned pitch range 21 semitones over 11 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -11.5 dB under the voice and -7.7 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 260 px at 1080 wide, 6.3x the median word (40 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 2.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.00
LAB ticks: 0.08 high-band ticks a second against 2.72 picture actions a second; 33 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +24 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit -14.0 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.8 dB, mostly the voice)
LAB effects against voice: -5.5 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 223 deg against 230 deg of the previous reel = 7 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +24 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
22 pass, 0 fail, 8 warn, 16 skipped; VOICE (Kokoro) 14 s, FRAMES (1080x1920, 30 fps, crf 18) 65 s, SOUND + MUX 8 s, CHECK COPY (540x960) 2 s, OUTPUT QA 14 s, LAB (report only) 35 s; total 147 s; app file 2.9 MB
DRAFT: PASS b2b72ca4 (showreel-93-tabmono, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 25.0 s, built in 147 s)
```
