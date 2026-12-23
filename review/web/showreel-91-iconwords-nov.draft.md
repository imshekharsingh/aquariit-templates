DRAFT: PASS 05663b5e (showreel-91-iconwords-nov, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 23.7 s, built in 165 s); run 51248150727, draft #1 (after BAR HOLDS + CRITIC READY on 05663b5e)

# Draft gate: showreel-91-iconwords-nov

Draft #1 (run 51248150727, branch claude/web-91-winlook c19be074 + review b451127). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

```
VOICE (Kokoro): 20 s
FRAMES (1080x1920, 30 fps, crf 18): 75 s
SOUND + MUX: 9 s
CHECK COPY (540x960): 2 s
OUTPUT QA: 18 s
LAB (report only): 31 s

DRAFT CHECKS for showreel-91-iconwords-nov (23.7 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 56 words in 22.2 s = 2.52 words/s overall; sentences: 0.0s 6w 3.33/s ok; 2.7s 9w 3.31/s ok; 6.3s 8w 3.45/s ok; 9.8s 10w 3.57/s ok; 13.6s 6w 3.90/s ok;
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 22.2 s, 1.5 s before the video ends (23.7 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 4x, move 1x, pop 4x, snap 1x, swish 6x, thud 5x, tick 12x | SOUND DETAIL: 17 element soun
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 5.5 s, over 25% fo
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.13 / 0.0 %, H3 1.5 %, H4 0.48, H5 0.004, H6 0.07; H7 WARN 0.018 at 43 deg / 0.004 at 229 deg (C 0.010+ each, 120+ deg apart; repor
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.5% of the frame, p99 C 0.131, C over 0.15 on 0.0%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 3% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 9.5 s
PASS DEMO      [draft size] inside the config's qa.subject over 48 samples: contrast p95-p5 142 (at least 64); saturation 0.18 and colourfulness 18 reported only (HARMONY judges 
SKIP HUE       [n/a for this reel] house look web-nov-classic (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 2.9-6.0 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 18 of 255 over 48 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 11 of 24 one-second frames look like frame 3 (46%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.135 (gold 0.098), background 0.069 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 73% of 0.1 s steps, 308 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 0.8% in 0.2 s at the median (at most 3.5%), 1.5% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 7.0% of the frame in 0.2 s at its most (19.2-20.7 s; at least 2%); the broken "before" 4.3% (6.6-8.1 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 708 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.70-2.80 s (16.3); one-frame jumps over 5.0 (2.5x the
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +7 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 151 px 3.8x, 3.0s 67 px 1.7x, 6.0s 67 
WARN LOOKKIT   [draft size] visible guide or path line path at 2.67 s (the path is invisible; only the slot shows); visible guide or path line #heartp at 7.73 s (the path is invi
WARN MOTION    [draft size] M3 #scr lands at 3.00 s with no reward; M3 #ttl lands at 7.80 s with no reward; M3 #ttl lands at 9.43 s with no reward; M3 #ttl lands at 17.90 s with 
WARN TEXT FIT  [draft size] F4 span.w "shopping_cart" is 0 px from the edge of span.w (from 5.25 s); F4 span.w "add_shopping_cart" is 0 px from the edge of span.w (from 6.5 s); F
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 20 distinct sound takes, 2-7 kinds in any 5 s, tuned pitch range 21 semitones over 8 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -10.7 dB under the voice and -5.9 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 78 px at 1080 wide, 2.1x the median word (38 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 2.1 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.30
LAB ticks: 0.08 high-band ticks a second against 4.49 picture actions a second; 44 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +7 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit -14.0 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.3 dB, mostly the voice)
LAB effects against voice: +1.0 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 231 deg against 228 deg of the previous reel = 3 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +7 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
21 pass, 0 fail, 9 warn, 16 skipped; VOICE (Kokoro) 20 s, FRAMES (1080x1920, 30 fps, crf 18) 75 s, SOUND + MUX 9 s, CHECK COPY (540x960) 2 s, OUTPUT QA 18 s, LAB (report only) 31 s; total 165 s; app file 3.1 MB
DRAFT: PASS 05663b5e (showreel-91-iconwords-nov, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 23.7 s, built in 165 s)
```
