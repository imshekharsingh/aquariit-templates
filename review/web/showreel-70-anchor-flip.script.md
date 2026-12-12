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

## RE-TIMED (motion designer, 12 Dec 2026, after the first real-voice draft failed PACE; Voice check runs 48971411578, 48971922600, 48972434225, real voice, speed 1.0)
Why the text changed: the draft (run 48970506192) FAILED "Why does your tooltip get cut off?" at 4.61 words/s (7 words, limit 4.5). Output QA PACE has `min_speed = 1.0` (a slower voice.speed is itself a PACE FAIL: "cut words, never slow the voice"), so the speed lever is closed; only wording is left. A second PACE rule was hiding behind it: once no line is FAST, `overall > 2.7 words/s` fails ("script too dense"), and the draft had 26 words in 8.8 s = 2.94 w/s. So the first 10 s is cut to 23 words.
The draft measures shorter spans than the Voice check sample for the same line (draft vs sample: L1 1.52 vs 2.04 s, L2 2.46 vs 2.76, L3 2.50 vs 3.12; the recogniser ends the last word early inside the long narration file), so a candidate is judged as sample span minus about 0.5 s.
Final text (23 words): L1 "Why is your tooltip always cut off?" (7 w, same word positions as before: tooltip 3, cut 5, off 6), L2 "It ignores its card; edges cut it." (7 w, was 9 words with "The tooltip" dropped before; "so the edge cuts it" became "edges cut it"), L3 "Name the card an anchor: the tooltip stays glued." (9 w, the "and" is gone, every key word kept: Name, card, anchor, tooltip, stays, glued).
Measured on the real voice (Voice check, first word to last, as Output QA PACE): L1 2.24 s (3.12 w/s; the old hook 2.04 s, 3.43 w/s), L2 2.48 s (2.82 w/s), L3 2.98 s (3.02 w/s). Projected in the draft (sample minus 0.5 s): L1 about 1.7 s = about 4.1 w/s (limit 4.5), L2 about 2.2 s = 3.2, L3 about 2.5 s = 3.6; overall 23 words in about 8.9 s = about 2.6 w/s (limit 2.7).
Other candidates measured and not taken: "Why does your tooltip, again, get cut off?" 8 w, 2.48 s (adds a word, the overall check then fails); "Why does your tooltip keep getting cut off?" 8 w, 2.34 s; "...keep on getting cut off?" 9 w, 2.48 s; "...always end up cut off?" 9 w, 2.62 s; "Why do tooltips always get cut off?" 7 w, 2.40 s (changes the subject word); "Why is your tooltip so often cut off?" 8 w, 2.36 s; "It ignores its card, so edges cut it." 8 w, 2.66 s.
voice.at = [0.00, 2.90, 6.40] (was 0.00 / 2.85 / 6.25). Real line ends: L1 about 2.3, L2 about 5.45, L3 about 9.48 (2.98 + 0.1 tail); pauses 0.60 and 0.95 s real (about 1.1 and 1.3 s as Output QA hears them: one pause over 1.2 s is allowed up to 1.6, so only the second one is long); true silence 9.48-10.00 = 0.5 s; ENDING needs the heard end 0.8 s before the video ends (heard end about 8.9).
Picture events follow the voice: every time in the scene is a heard word (wh()/weh()) and the word positions are looked up from the text; the two-tone blip after L2 is now placed 0.12 s after the heard end of "it" (it sat on the old L2 end 5.45).
Rest of the reel (L4, L5) is untouched and not re-timed.

## FULL REEL (stage 2, rest of the script, 12 Dec 2026, other-account handoff session; Voice check runs 48976241212 and 48976486659, real voice, speed 1.0)
Lines 1-3 are the 10 s example text (unchanged, approved by the client's yes to the full reel). L4 and L5 are shortened from the first estimate (11 + 13 words) because
the draft hears a line about 0.5 s shorter than the sample and PACE fails a line over 4.5 words/s (the 10 s failed on exactly this); no speed change (Output QA PACE min_speed 1.0).
L4: "Add a fallback, and it flips when room runs out." (10 w; sample 2.96 s = 3.38 w/s; every word conf >= 0.92; projected in the draft about 2.5 s = 4.0 w/s, limit 4.5)
L5: "A few CSS lines, and no script measures it." (9 w; sample 3.38 s = 2.66 w/s; "A" 0.65-0.70, every other word >= 0.67, most >= 0.98; projected about 2.9 s = 3.1 w/s)
Not taken (measured): "Add a fallback: it flips when there is no room." (the colon makes "Add" heard as "At"), "Add a fallback, and it flips when there is no room." 11 w 2.80 s (projected 4.8 w/s: too fast),
"Then add a fallback, and it flips if there is no room." 12 w 3.08 s, "Two CSS lines. No script to measure it." ("Two" conf 0.49), "Just two CSS lines, ..." (counts two lines; the demo shows three declarations, "a few" is true).
Facts: "flips when room runs out" = position-try-fallbacks flip-inline only when the default would overflow (never "always"); "no script measures it" (not "no JavaScript at all"); no "Baseline", no "every browser".
Full reel: 23 + 10 + 9 = 42 words.
voice.at = [0.00, 2.90, 6.40, 10.20, 14.40]. Real line ends (sample + 0.1 tail): L3 9.48, L4 about 13.26, L5 about 17.88. Pauses (real): L3-L4 0.72 s, L4-L5 1.14 s (the payoff pause, the flip lands in it; QA hears it about 0.4 s longer, so it is the ONE pause over 1.2 s that is allowed up to 1.6, the other stays at about 1.1).
Overall 42 words in about 17.9 s = 2.35 w/s (limit 2.7). Reel dur 19.2 s (heard end about 17.4, ENDING needs 0.8 s: ok; the last 1.3 s is the loop to frame 0).
Key words to protect for the Sound designer: L4 "fallback", "flips", "room"; L5 "CSS", "script", last word "it" (no cue within 0.3 s after it). Pronunciation: "CSS" (say.json has it), "fallback" ok; "tooltip" still heard "tool tip" (open say.json check from the 10 s).
