# showreel-tech-200mp (tech)

## REEL CARD
IDEA: Tech buyer's question, verdict series (no series name), Nº 3 (Sat 26 Dec 20:00 IST): "Your 200 MP camera? 12.5 MP at night." The dots on a 200 MP sensor are tiny, so in the dark 16 join into one big dot and the photo lands at 12.5 MP; a 48 MP camera joins 4 and lands at 12. The 200 pays only on a zoom into a bright photo (4x crop: 12.5 MP vs 3 MP). Verdict: DEPENDS (zoom a lot? buy it; if not, skip it).
CLIENT: 23 Dec: topics too premium/boring; any topic is fine with a real story and inside animation; plain words, no puzzle sentences. Week plan test for this reel: a surprise number in frame 0.
STEP: scene + config built 23 Dec (local frames checked); next the voice-only run, draft-local, full-size look, then the rethink thread reviews the draft.
NEXT: hidden true until the draft passes review. When final and reviewed: add to templates/lab/lab.json.
TRIED AND REJECTED: spec-ratio hook "4x the pixels, 4x the photo?" (board r1: no "you"); "wins"/"detail"/"same quality" (sources don't support); a loupe on 0.56 µm (jargon); "blocky" as a word (fewer dots in a crop is shown, not said).

## SCOUT
FACTS: Samsung Semiconductor tech blog "What defines a true 200-megapixel experience" (smaller pixels catch less light; low light 16 merge -> 12.5 MP; full 200 MP in bright light; 12.5 MP kept up to 4x). Samsung Semiconductor "Ultra-high resolution" (default output can be 12.5 MP). Xiaomi Redmi Note 15 Pro+ 5G specs (200MP, 0.56 µm, 16in1, 2.24 µm). Apple Newsroom 7 Sep 2022 (48MP quad pixel, 4 into 1, 12MP). Arithmetic: a 4x crop keeps 1/16 of the dots (200/16 = 12.5, 48/16 = 3).
DO NOT SAY: "we tested"; same/equal photo quality; "wins"; "always 12.5"; any price.
SCOUT: DONE 23 Dec

## CLIENT
CURRENT DRAFT: #0 (scene built, local frames only)
CLIENT NOTES: 0 of 0 hold (draft #0) (no client notes under the posting plan)

## LOCKED
- house look tech-graphite-cobalt; our own drawn camera, sensor and street (no logos, no copied UI).
- frame 0: tag, the fixed title "Your 200 MP camera? / 12.5 MP at night." (surprise number), the camera bump with 200 MP on the lens ring.
- dot counts in proportion (96 x 96 : 48 x 48 = 4 : 1; joined 24 x 24 both; 4x crops 24 x 24 vs 12 x 12), never a fake.
- shared series pieces from scripts/kit/payorskip.js (tag, ONE DEPENDS stamp at the verdict on the 200 MP tile, NEXT end card), never hand-set.
- the hero acts on every line (HERO ACTS); hero actions in the last three lines: the crop fills the tile, the tile steps forward, takes the stamp.

## SCRIPT
SCRIPT: Your camera says two hundred megapixels. That's two hundred million tiny dots. / But at night, your photo has just twelve and a half million. / Each dot is so small, it catches little light. So in the dark, sixteen dots join into one big dot. / A forty-eight megapixel phone joins four, and lands near twelve million too. / Zoom into a bright photo, and the big number finally helps. / Zoom a lot? Buy it. If not, skip it. / Send this to someone who's buying a phone.

SCRIPT: VOICE CHECK 23 Dec 2026: voice-only run 51337514881 at speed .9 (send line .85); every word heard as written (numbers heard as digits).
SCRIPT: TIMED 23 Dec 2026 83 words, 34.7 s, 2.39 w/s (real voice, voice-only run 51337514881; line 3 4.1 w/s, the rest 1.5-2.8 w/s; reel 38.4 s)

## GATE (design/mandatory.md; builder, 23 Dec 2026)
1. Topic: PASS: the number on every mid-range phone box; a buyer's question with a surprise and an inside view
2. Frame 0: PASS: tag, the fixed title with the surprise number, the camera bump (3 things)
3. Safe zone: PASS: AUTO SAFE ZONE: ok (stills.mjs 23 Dec; title y 156-245 css, source y 290 css, tiles y 330-650 css, counters y 628-734 css, captions / send y 742 css)
4. No overlap: PASS: AUTO OVERLAP: none; BAND: clear (the 48 MP tile and both counters step aside while the camera leans in; the stamp line fades under NEXT)
5. Motion: PASS: one dive into the sensor, one lean in; the 200 MP tile acts on every sentence (born from the lens, pulse on "dots", shrug on "twelve", dim on "light", dots join, tilt to the 48, dip, crop fills, step forward, stamp jolt, nod, rise)
6. Subtitles: PASS: kit word captions, 30 css, from 0.0 s to the verdict
7. Voice: PASS: 11 timed sentences, 83 words, plain words, one fact per line, ends ~34.3 s (reel 37.8 s): fits
8. Sound: PASS: one cue per event; soft pad bed (resolve parts), chime on "helps", no rustle
9. Payoff: PASS: keep frame: DEPENDS stamp on the 200 MP tile with "Zoom a lot? Buy it. If not, skip it.", counters 12.5 MP / 3 MP at 4x zoom, source, send pill; end card over the dimmed tiles
10. Facts: PASS: Samsung Semiconductor (2 pages), Xiaomi specs, Apple Newsroom (read 23 Dec 2026)
11. Post data: PASS: captions.json showreel-tech-200mp, channel tech, hidden true, postOn 2026-12-26 20:00
12. Review file: PASS: this file, reel card at the top
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 88% (median step 1.6, 0 declared transitions)
17. Strobes: PASS: AUTO FLOW: strobes 0

PREMIUM: animation 7/10 (t 16.5 s sixteen tiny dots join into one and the grain clears), cleanliness 7/10 (t 0.0 s one camera bump under the surprise number), premium 7/10 (t 30 s the 4x crops side by side, 12.5 MP vs 3 MP, under the DEPENDS stamp)

References used (design/references.md): RS-49-1

LOCAL DRAFT: FAIL f593953a PREFLIGHT OQA-HARMONY - (H1 100 %, H2 p99 0.27 / 0.3 %, H3 5.2 %, H4 0.55, H5 0.012, H6 0.16; H7 WARN 0.010 at 264 deg / 0.014 at 252 deg (C 0.010+ each, 120+ deg apart; report only); 77 samples: H4 flat values: L p95-p5 0.55 (at least 0.6); pa (+6 more)
UI CLEAN: PASS (showreel-tech-200mp; 2026-12-23T13:13Z)
SCRIPT CLEAR: PASS (showreel-tech-200mp; 2026-12-23T13:13Z)
HERO IDLE: PASS (showreel-tech-200mp; 2026-12-23T13:15Z)
HERO ACTS: PASS (showreel-tech-200mp; 2026-12-23T13:15Z)
PREFLIGHT-ALL: FAIL OQA-HARMONY - (H1 100 %, H2 p99 0.27 / 0.3 %, H3 5.2 %, H4 0.55, H5 0.012, H6 0.16; H7 WARN 0.010 at 264 deg / 0.014 at 252 deg (C 0.010+ each, 120+ deg apart; report only); 77 samples: H4 flat values: L p95-p5 0.55 (at least 0.6); pa (+6 more)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 112 px at 1080 wide, 2.2x the median word (44 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 8.3 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.13
- LAB ticks: 0.13 high-band ticks a second against 2.68 picture actions a second; 8 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +68 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -12.6 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +10.3 dB, mostly the voice)
- LAB effects against voice: -0.7 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -17 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 223 deg, saturation 27 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 WARN: hit offset +68 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 8 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.13 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
