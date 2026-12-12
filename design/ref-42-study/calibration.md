# Grader calibration, blind (stage 1b, 12 Dec 2026, follow-up study session)

Order from the owner chat (client-approved plan, 12 Dec): a FRESH Opus grader scores Ref 42, Ref 43, 65-lazy-v3 and 68-enterkey blind, from the
MP4s with sound, on the L1-L25 language sheet (0-25) plus a 1-10 feel grade. PASS = its order and rough gaps match the client's: Ref 42 about 9,
Ref 43 about 9, lazy-v3 about 8, 68-enterkey clearly lower.

**RESULT: FAIL.** The blind grader puts Ref 42 first and 68-enterkey last on feel, but it puts Ref 43 at 6/10, BELOW lazy-v3 (7), and last of all
four on the language score (11/25). The client's order has Ref 43 level with Ref 42. So the language score (L1-L25) does not reproduce the
client's order, and the fallback applies (stage 2 stops; the current grading stays in force).

## How it was run
- Grader: a fresh Opus subagent with no study context. It was given only four files named A-D and a neutral score sheet (L1-L25 with what / check,
  no Ref 42 moment ids, no kit names, no scores), and told to read nothing else. It did not write the method and saw no earlier grade.
- Files: Ref 42 and Ref 43 source recordings (refs-fetch runs 48949590906 / 48949753402) cropped to the 9:16 reel area (y 239-2383 of 2622) and
  scaled to 1080x1920; our finals fetched with `node scripts/reel-fetch.mjs`. All four re-encoded the same way (H.264 CRF 18, 60 fps, AAC 48 kHz
  stereo, metadata stripped). Order drawn at random: A = Ref 43, B = 68-enterkey, C = Ref 42, D = 65-lazy-v3 (key kept out of the grader's folder).
- Limits of the blind: the two references are phone recordings, so the app's button column, counts and handle stay visible (the grader was told
  to ignore them); lengths differ (42.8 / 15.6 / 80.7 / 19.4 s). The grader cannot listen: sound was read from spectrograms, level lines and onset
  measurements, not heard (it says so; its sound rows for A, B, D are low confidence).

## Scores
| reel (blind label) | client | blind FEEL | blind language L1-L25 | study's own language score (gap-audit.md) |
|---|---|---|---|---|
| Ref 42 (C) | about 9 | **8** | **20** | 25 (the ruler) |
| Ref 43 (A) | about 9 | **6** | **11** | not studied (stage 2c, other account) |
| 65-lazy-v3 (D) | about 8 | **7** | **18** | about 13 |
| 68-enterkey (B) | clearly lower | **5.5** | **14.5** | about 9 |

Order by FEEL: Ref 42 8 > lazy-v3 7 > Ref 43 6 > 68-enterkey 5.5. Client: Ref 42 = Ref 43 9 > lazy-v3 8 > 68-enterkey lower.
Order by language: Ref 42 20 > lazy-v3 18 > 68-enterkey 14.5 > Ref 43 11.

## What matches and what does not
- MATCH: Ref 42 is top on both scales; 68-enterkey is below lazy-v3 on both and last on feel. The grader's words for 68-enterkey echo the client's
  ("thin: one scene, lots of stillness, a small payoff"; static keyboard 3-9.5 s; still end hold 13.45-15.6 s).
- MISS 1, Ref 43: placed third on feel and LAST on language. Its listed reasons: a list format with hard cuts and three visual worlds, no
  captions (L24 NO), no bursts (L19), no colour logic, sound not separable. The language was distilled from Ref 42 alone (gaps.md G9), and Ref 43
  is a different style (live thumbnails, glass, motion blur, a montage), so the L1-L25 sheet under-reads it. Note: the in-house Ref 43 grade of
  11 Dec (review/refs/ref-43/grade.md) also gave it 6/10 by feel; two independent readings now disagree with the client's 9 in the same way.
- MISS 2, gaps too small: the language puts 68-enterkey (14.5) only 3.5 below lazy-v3 and 5.5 below Ref 42; the client calls 68-enterkey "not
  premium" and lazy-v3 premium. The blind grader credits 68-enterkey for precise devices (caption sync L24, a real morph L9, an exit that makes room
  L14) that the client did not feel. The sheet counts whether a device is present, not how much of the reel it fills.
- MISS 3, feel scale compressed: the blind feel grades run 5.5-8 against the client's lower-than-7 to 9. The grader is stricter at the top.

## Sound, measured on the way (stage 1a, gap-audit.md)
The blind grader found the same thing the study session measured: both our finals sit on a tonal pad (about 984 / 1171 / 1312 Hz) with a steady tick
grid (68-enterkey 242.5-245 ms, lazy-v3 about 270 ms) that fills every voice gap; Ref 42 has true silence between phrases. It also measured Ref 42's
effects as landing 50-180 ms AFTER the picture on the moments it checked (2.08, 32.90, 78.83 s), which differs from the study's "droplet leads the
landing by 60-90 ms" at 8.9 s (moments.md M08). Both may be true (different moments); L21 should not be treated as settled from Ref 42 alone.

## What this means (evidence only; no rule, gate or rulebook is changed)
1. The L1-L25 language, as written from Ref 42 alone, is not yet a ruler: it ranks Ref 43 below our own reels. Using it as the score now would
   tell builders that Ref 43-style work is weak, which the client disagrees with.
2. Two things would have to change before a re-run could pass: the language needs Ref 43's own techniques (the other account's Ref 43 study, stage
   2c, does this), and the score must weigh how much of the reel each device fills (a 15 s reel with one morph should not score near a reel where
   every line has one).
3. Until then the CURRENT grading stays in force: the Opus grader beside Ref 42 on the client's six points, with the 86-point bar as the entry check.
4. Comparison for the client: a second blind Opus grader scored the same four MP4s with the OLD method (six points + the 86-point bar); see below.

## Old method, blind (fallback comparison)
A second fresh Opus grader, the same four files relabelled in a new random order (W = 65-lazy-v3, X = Ref 43, Y = 68-enterkey, Z = Ref 42), the
client's six points (detailing, animation, colour choices, coming alive, flowing in/out, edge finish), bar points 1-86 (bar file with the anchor
reel's name removed) and a 1-10 feel grade. Same limits as above (could not listen; overlay visible on the two references).

| reel | client | OLD: FEEL | OLD: six points (PASS / PARTLY / FAIL) | OLD: bar PASS (of points that apply) | NEW: FEEL | NEW: language /25 |
|---|---|---|---|---|---|---|
| Ref 42 | about 9 | **8** | 5 / 1 / 0 | 67/79 (85 %) | 8 | 20 |
| Ref 43 | about 9 | **5** | 0 / 6 / 0 | 27/74 (36 %) | 6 | 11 |
| 65-lazy-v3 | about 8 | **7** | 3 / 3 / 0 | 71/80 (89 %) | 7 | 18 |
| 68-enterkey | clearly lower | **4** | 0 / 5 / 1 (coming alive FAIL) | 43/73 (59 %) | 5.5 | 14.5 |

Both orders side by side:
- Client: Ref 42 = Ref 43 (9) > lazy-v3 (8) > 68-enterkey (lower).
- OLD method, feel and six points: Ref 42 8 > lazy-v3 7 > Ref 43 5 > 68-enterkey 4. Bar count: lazy-v3 89 % > Ref 42 85 % > 68-enterkey 59 % > Ref 43 36 %.
- NEW method, feel: Ref 42 8 > lazy-v3 7 > Ref 43 6 > 68-enterkey 5.5. Language: Ref 42 20 > lazy-v3 18 > 68-enterkey 14.5 > Ref 43 11.

Reading:
1. Neither method reproduces the client's Ref 43. Three independent readings (11 Dec in-house 6, blind new 6, blind old 5) put it far under 9.
   Either the graders miss what the client values in Ref 43 (its live thumbnails, glass look, motion-blurred arrivals), or the client's 9 for it
   rests on something outside the picture (its usefulness: 5,455 saves). This is a question for the client, not something a grader can settle.
2. On our own reels the OLD method separates better: 68-enterkey 4 vs lazy-v3 7 (client: "not premium" vs premium); the NEW language puts them only
   3.5 of 25 apart. The six points (coming alive FAIL on 68, 3.0-9.0 s static keyboard) say what the client said.
3. The 86-point bar as a ruler is still wrong at the top: it ranks lazy-v3 above Ref 42 and Ref 43 last (it counts defects, as grading-reset.md
   says). As the entry check only, it is harmless.
4. Net: the current grading (Opus grader beside Ref 42 on the six points, bar as the entry check) is the better of the two for OUR reels today. The
   language is useful as a list of what to build (inner worlds, a dry mix with pitched arrival sounds, form changes), not yet as a score.
5. Next (a separate job, owner chat's call): re-calibrate after the Ref 43 study adds its techniques, and ask the client what makes Ref 43 a 9.

Files: none of the media is in git. Blind copies and the grader's sheets, strips and spectrograms are in the session scratchpad only.
