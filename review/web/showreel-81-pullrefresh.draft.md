DRAFT: PASS fe09b73d (showreel-81-pullrefresh, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 20.3 s, built in 849 s)

# Draft gate: showreel-81-pullrefresh

Draft #1 (app draft #1; run 50450127401, main). Client Good in the app 19 Dec 11:44 IST. Transcribed from the Draft workflow log (the report artifact cannot be downloaded in this container).

```
VOICE (Kokoro): 12 s
FRAMES (1080x1920, 30 fps, crf 18): 777 s
SOUND + MUX: 7 s
CHECK COPY (540x960): 2 s
OUTPUT QA: 15 s
LAB (report only): 26 s

DRAFT CHECKS for showreel-81-pullrefresh (20.3 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 47 words in 18.4 s = 2.56 words/s overall; sentences: 0.0s 6w 3.49/s ok; 2.7s 10w 3.70/s ok; 6.4s 11w 3.20/s ok; 10.9s 11w 2.86/s ok; 15.8s 9w 3.57/s 
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 18.4 s, 1.9 s before the video ends (20.3 s)
PASS LOUD      [draft size] -13.9 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 1x, chime 3x, hit 3x, move 2x, pop 2x, rewind 2x, snap 3x, spark 1x, | SOUND DETAIL: 9 element sou
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 4% of the frame at 19.5 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.14 / 0.3 %, H3 3.2 %, H4 0.31, H5 0.033, H6 0.06; H7 WARN 0.028 at 7 deg / 0.033 at 269 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 3.2% of the frame, p99 C 0.141, C over 0.15 on 0.3%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 9% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 38% at 10.5 
PASS DEMO      [draft size] inside the config's qa.subject over 41 samples: contrast p95-p5 110 (at least 64); saturation 0.47 and colourfulness 36 reported only (HARMONY judges 
SKIP HUE       [n/a for this reel] house look web-ink-vermilion (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 0.3-2.9 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 24 of 255 over 41 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 3 of 20 one-second frames look like frame 7 (15%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.107 (gold 0.098), background 0.066 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 81% of 0.1 s steps, 265 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 1.2% in 0.2 s at the median (at most 3.5%), 3.0% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 4.4% of the frame in 0.2 s at its most (18.0-19.5 s; at least 2%)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 609 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.53 s (52.8), 1.40-1.53 s (11.3), 5.10 s (4.5), 9.10 
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.42 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset -11 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 76 px 1.6x, 3.0s 80 px 1.7x, 6.0s 87 p
WARN LOOKKIT   [draft size] visible guide or path line svg at 0.07 s (the path is invisible; only the slot shows); visible guide or path line #parc at 0.07 s (the path is invisib
WARN MOTION    [draft size] M1 #cshad see-through 16.03-16.37 s; M1 #code see-through 15.43-16.07 s; M1 #lostw and #card double exposure 6.00-6.03 s (one solid object at a time: 
WARN TEXT FIT  [draft size] F3 i.pt-tok "contain" sinks 53 % of the line height below "Leaving now" beside it (from 14.5 s); F3 #ctb "body" floats 174 % of the line height above 
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 23 distinct sound takes, 2-10 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -10.1 dB under the voice and -5.1 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 122 px at 1080 wide, 2.8x the median word (52 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 3.0 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.26
LAB ticks: 0.05 high-band ticks a second against 2.32 picture actions a second; 21 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset -11 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit +4.1 dB over the median level - inside the rule (at most about 6 dB)
LAB effects against voice: +0.9 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 232 deg against 32 deg of the previous reel = 160 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.42 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset -11 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
21 pass, 0 fail, 9 warn, 16 skipped; VOICE (Kokoro) 12 s, FRAMES (1080x1920, 30 fps, crf 18) 777 s, SOUND + MUX 7 s, CHECK COPY (540x960) 2 s, OUTPUT QA 15 s, LAB (report only) 26 s; total 849 s; app file 8.4 MB
```
