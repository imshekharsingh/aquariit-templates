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

## GATE (design/mandatory.md; builder, 23 Dec 2026)
1. Topic: PASS: the number on every mid-range phone box; a buyer's question with a surprise and an inside view
2. Frame 0: PASS: tag, the fixed title with the surprise number, the camera bump (3 things)
3. Safe zone: PASS: title y 156-245 css, tiles y 286-574 css, counters y 506-664 css, captions y 742 css, send y 800 css, source y 852 css
4. No overlap: PASS: the 48 MP tile fades while the camera leans in on the 200 MP tile
5. Motion: PASS: one dive into the sensor, one lean in; the 200 MP tile acts on every sentence (born from the lens, pulse on "dots", shrug on "twelve", dim on "light", dots join, tilt to the 48, dip, crop fills, step forward, stamp jolt, nod, rise)
6. Subtitles: PASS: kit word captions, 30 css, from 0.0 s to the verdict
7. Voice: PASS: 11 timed sentences, 83 words, plain words, one fact per line
8. Sound: PASS: one cue per event; soft pad bed (resolve parts), chime on "helps", no rustle
9. Payoff: PASS: keep frame: DEPENDS stamp on the 200 MP tile with "Zoom a lot? Buy it. If not, skip it.", counters 12.5 MP / 3 MP at 4x zoom, source, send pill; end card over the dimmed tiles
10. Facts: PASS: Samsung Semiconductor (2 pages), Xiaomi specs, Apple Newsroom (read 23 Dec 2026)
11. Post data: PASS: captions.json showreel-tech-200mp, channel tech, hidden true, postOn 2026-12-26 20:00
12. Review file: PASS: this file, reel card at the top

References used (design/references.md): RS-49-1
