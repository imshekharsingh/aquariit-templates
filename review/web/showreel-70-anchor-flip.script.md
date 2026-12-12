# showreel-70-anchor-flip: SCRIPT (stage 2, 12 Dec)

STATUS: all times are ESTIMATE. The real voice cannot run in this container (python module `kokoro` is not installed, the model host is blocked,
`python3 scripts/voice/sample.py` fails with ModuleNotFoundError). So no `SCRIPT: TIMED` line is written and scripts/draft.mjs will refuse a draft
until the Voice check workflow (GitHub, input sample) has timed these lines and the onsets below are re-pinned from its output.
Estimates use draft pace (about 3.7 w/s statements, questions and comma pauses slower), pauses pinned at 1.0 s, one payoff pause 1.4 s.

## SCRIPT (CLEAR, spoken as written)
L1: Why does your tooltip get cut off?
L2: The tooltip ignores its card, so the edge cuts it.
L3: Name the card an anchor, and the tooltip stays glued.
L4: Add a fallback, and it flips whenever there is no room.
L5: That takes a few CSS lines, and no script has to measure it.

48+ words check: 7 + 10 + 10 + 11 + 13 = 51 words, reel 19.3 s, 2.64 w/s (target about 2.2-2.6, ceiling 2.7).
Said nothing about Baseline, every browser or "no JavaScript at all" (L5 says no script has to measure it).
Pronunciation to check in the sample: "tooltip", "CSS" (in say.json), "anchor", "fallback".

## First 10 s (ESTIMATE, seconds from voice start 0.00)
| line | start | end | beats (art director maps cause/travel/reaction) |
|---|---|---|---|
| L1 hook | 0.00 | 1.95 | fault already on screen: tooltip clipped at the edge |
| L2 fault | 2.95 | 5.92 | tooltip stuck in place, cut off |
| L3 fix | 6.90 | 9.60 | anchor named, tooltip snaps to its card |
| silence | 9.60 | 9.95 | TRUE SILENCE 0.35 s: place the 10 s cut at 10.00 (pause to L4 pinned 1.0 s, L4 starts 10.60) |

Key words: L1 "tooltip" 0.72 and "off" 1.62; L2 "ignores" 3.55 and "edge" 5.17; L3 "anchor" 7.75 (the fix word, lands about 7.8 s) and last word "glued" 9.30.
Hook content lands in under 1 s: "Why does your tooltip" is said by 1.2 s, "tooltip" onset 0.72.

| word | onset s | | word | onset s |
|---|---|---|---|---|
| Why | 0.00 | | the (L2) | 5.05 |
| does | 0.30 | | edge | 5.17 |
| your | 0.50 | | cuts | 5.50 |
| tooltip | 0.72 | | it | 5.78 |
| get | 1.22 | | Name | 6.90 |
| cut | 1.42 | | the | 7.18 |
| off | 1.62 | | card | 7.32 |
| The | 2.95 | | an | 7.62 |
| tooltip | 3.08 | | anchor | 7.75 |
| ignores | 3.55 | | and | 8.30 |
| its | 3.95 | | the | 8.45 |
| card | 4.10 | | tooltip | 8.57 |
| so | 4.85 | | stays | 9.03 |
| | | | glued | 9.30 (ends 9.60) |

## voice.at (sentence starts, ESTIMATE) and per-word first 10 s
```json
{"at": [0.00, 2.95, 6.90, 10.60, 14.85],
 "words10": [["Why",0.00],["does",0.30],["your",0.50],["tooltip",0.72],["get",1.22],["cut",1.42],["off",1.62],
  ["The",2.95],["tooltip",3.08],["ignores",3.55],["its",3.95],["card",4.10],["so",4.85],["the",5.05],["edge",5.17],["cuts",5.50],["it",5.78],
  ["Name",6.90],["the",7.18],["card",7.32],["an",7.62],["anchor",7.75],["and",8.30],["the",8.45],["tooltip",8.57],["stays",9.03],["glued",9.30]]}
```

## Rest of the reel (ESTIMATE, not pinned, only the first 10 s is to be timed)
| line | start | end |
|---|---|---|
| L4 | 10.60 | 13.45 (flips at "flips" 11.78; "room" 12.97) |
| payoff pause | 13.45 | 14.85 (1.4 s, the flip lands) |
| L5 | 14.85 | 18.00 (last word "it" 17.80) |
| reel end | | 19.30 (last word ends 1.3 s before) |

## For the Sound designer
Protect: tooltip, anchor, glued (first 10 s); flips, room, last word "it". No cue within 0.3 s after "it".

## To do when real voice is available
Run `python3 scripts/voice/sample.py --speed 1.0 "<L1>" ... "<L5>"` (Voice check workflow), re-pin from measured times x draft ratio (question x1.4, comma pause x1.4),
re-check L3 ends 0.3-0.4 s before the 10 s cut and L5 "it" is whole on 3 of 3 runs, then write `SCRIPT: TIMED` in the review file.

## REAL-VOICE REVISION (12 Dec, Voice check run 48964454798, Kokoro speed 1.0, measured line lengths first word to last)
Measured: L1 2.02 s, L2 3.24 s (too long: the 10 s cut would fall inside L3), L3 3.12 s, L4 3.48 s, L5 4.06 s. "tooltip" is heard by the transcriber as "tool tip" (conf 0.4 on "tool"): a say.json lexicon check is still open for the builder.
Change: L2 is now "It ignores its card, so the edge cuts it." (about 2.6 s, still to be re-timed; the first 10 s must be re-run through the Voice check on the final line text).
First 10 s windows (REAL line lengths, pauses 0.8 s, onsets inside a line ESTIMATE +-0.15 s):
- L1 0.00-2.02 ("tooltip" about 0.72)
- L2 2.85-5.45
- L3 6.25-9.37 ("anchor" about 7.25, "glued" about 9.05)
- true silence 9.37-10.00; the 10 s cut sits at 10.00. voice.at = [0.00, 2.85, 6.25] (ESTIMATE for L2 end).
No SCRIPT: TIMED line yet (the example has no render).

## RE-TIMED L2 (12 Dec, Voice check run 48966638353, real voice)
L1 2.02 s, L2 "It ignores its card, so the edge cuts it." 2.76 s (every word conf >= 0.92), L3 3.12 s (all key words conf >= 0.91; "tooltip" still heard as "tool tip", conf 0.39-0.45, say.json check open). With voice.at [0.00, 2.85, 6.25]: L2 ends 5.61, pause to L3 0.64 s, L3 ends 9.37, true silence 0.63 s to the 10.00 cut. Line lengths are measured; onsets of single words inside the lines are still the estimates above. SCRIPT: TIMED (first 10 s, example only; no full-reel timing, no render).
