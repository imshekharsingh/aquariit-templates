# Grader calibration run 2, blind, on the 16-item core (study session, 12 Dec 2026)

Order (client-approved, 12 Dec, cap $4): repeat the blind calibration of design/ref-42-study/calibration.md with the new method from
design/ref-43-study/anchors.md section 2 (core C1-C16, C4 and C16 double, max 18) plus a 1-10 feel grade.
PASS = Ref 42 and Ref 43 top two and within about 1 point of each other on feel and on the core; 68-enterkey clearly below 65-lazy-v3;
lazy-v3 between them (lazy-v3 anywhere about 7-8.5 is fine: the client's "8" is "ok to post", not an anchor).

**RESULT: FAIL.** Ref 42 is first, and 68-enterkey is below lazy-v3, as the client has it. But Ref 43 is LAST on both scales (core 9/18, feel
5.5). It sits below both of our reels, 7 core points and 2.5 feel points under Ref 42. That is the same failure as run 1, and worse: run 1 at
least put Ref 43 above 68-enterkey on feel.

## How it was run
- Same four MP4s as run 1, prepared again the same way. Ref 42 / Ref 43 source recordings came from the refs-fetch artifacts of runs
  48949590906 / 48949753402, cropped to the reel area (y 239-2383 of 2622) and scaled to 1080x1920. Our finals came from `node scripts/reel-fetch.mjs`
  (showreel-65-lazy-v3, showreel-68-enterkey). All four were re-encoded the same way (H.264 CRF 18, 60 fps, AAC 48 kHz stereo 192k, metadata stripped).
- New random labels: K = 65-lazy-v3, M = 68-enterkey, R = Ref 43, T = Ref 42. The key was kept outside the scratchpad, away from the grader's folder.
- Grader: ONE fresh Opus subagent with no study context. It was told to read only its folder (four MP4s and a neutral score sheet) and to put
  everything in its final report. The sheet carried the C1-C16 "what is checked" wording from anchors.md section 2 with no scores, reference names,
  anchor bands or the section 3 table. "As both references" was removed from C4, and a one-line example was added to some items. It also told the
  grader to ignore app overlays on screen recordings.

## Scores (unblinded)
| reel (label) | core /18 (C4, C16 x2) | feel /10 | anchors.md section 3 expected | client |
|---|---|---|---|---|
| Ref 42 (T) | **16.0** | **8** | 18 | about 9 |
| 65-lazy-v3 (K) | **15.0** | **7.5** | 8.5 | "ok to post" (8) |
| 68-enterkey (M) | **13.0** | **6** | 8 | "not premium" |
| Ref 43 (R) | **9.0** | **5.5** | 18 | about 9 |

Order by core: Ref 42 16 > lazy-v3 15 > 68-enterkey 13 > Ref 43 9. Order by feel: Ref 42 8 > lazy-v3 7.5 > 68-enterkey 6 > Ref 43 5.5.
Client: Ref 42 = Ref 43 (9) > lazy-v3 (ok to post) > 68-enterkey (not premium).

Per item (YES 1 / PARTLY 0.5 / NO 0; x2 = double weight):
| C | Ref 42 | Ref 43 | lazy-v3 | 68-enterkey |
|---|---|---|---|---|
| C1 verb | YES | PARTLY | YES | PARTLY |
| C2 callback | YES | PARTLY | YES | YES |
| C3 viewer action | YES | YES | YES | YES |
| C4 inner world x2 | YES | PARTLY | YES | PARTLY |
| C5 real UI | YES | PARTLY | PARTLY | PARTLY |
| C6 form change | YES | PARTLY | YES | YES |
| C7 selection lead | PARTLY | PARTLY | PARTLY | PARTLY |
| C8 stagger | YES | YES | YES | YES |
| C9 alive rests | PARTLY | PARTLY | YES | NO |
| C10 colour on word | YES | PARTLY | YES | YES |
| C11 one accent | YES | PARTLY | PARTLY | YES |
| C12 sound leads | PARTLY | PARTLY | PARTLY | PARTLY |
| C13 biggest on turn | PARTLY | NO | PARTLY | PARTLY |
| C14 visible before | YES | PARTLY | YES | YES |
| C15 no masking | YES | PARTLY | PARTLY | PARTLY |
| C16 detailing x2 | YES | PARTLY | YES | YES |

## Pass conditions, one by one
| condition | result |
|---|---|
| Ref 42 and Ref 43 are the top two | **NO**: Ref 43 is 4th of 4 |
| Ref 42 and Ref 43 within about 1 point (feel and core) | **NO**: 2.5 feel apart, 7 core apart |
| 68-enterkey clearly below lazy-v3 | YES on feel (6 vs 7.5); core only 2 apart (13 vs 15) |
| lazy-v3 between the references and 68 | NO: lazy-v3 sits between Ref 42 and 68, but Ref 43 is below both |
| lazy-v3 about 7-8.5 on feel | YES (7.5) |

## Does the core still rank Ref 43 below our reels?
**Yes, and further below than in run 1.** The core was built so that Ref 43 scores full (anchors.md section 3: 18/18). Read blind, it gets
9/18, below 68-enterkey. The grader's reasons:
- frozen beats (5.5-7.0 s, 14.5, 16.5, 41.5 s)
- a list section of new cards cut one to the next (28-38 s), so few callbacks and form changes
- flat logo discs and repo cards as the main heroes (C16 PARTLY)
- little colour tied to words
- mixed visual languages and a "template feel"

The study's own reading of Ref 43 (moments.md, language-ticks.md) finds the opposite on C4, C6, C15 and C16. So the core's wording does not carry
the study's reading to a reader who has not seen the study: what makes Ref 43 work is not visible to a fresh grader from these 16 checks.

Two smaller findings:
- The core ranks our two reels well. lazy-v3 at 15 and 68 at 13 are both above anchors.md's expected 8.5 and 8, so the blind grader is far
  kinder to our reels than the study was.
- The gaps are small. The core puts 68-enterkey only 3 points under Ref 42. The feel grade separates better (6 vs 8).

## What the grader could not judge
- **It cannot listen.** It read the sound from 50 ms level lines, band energy (speech, above 5 kHz, under 150 Hz), onset detection, left-right
  correlation and spectrograms (full length plus zoomed windows). It marks C12, C13 and C15 as low confidence: it could not tell dedicated effects from
  beat ticks or consonants, so it judged "sound leads" by how near picture changes sit to any onset, and "biggest sound" by peak level (peaks differ
  by about 1 dB in every reel).
- **Ref 43's sound was misread.** The grader measured Ref 43 as nearly mono (correlation 0.990, side about -39 dBFS) and found "no clear gaps".
  The Ref 43 study found the effects in the SIDE channel (L-R), wide, under a nearly continuous voice. The grader looked at overall correlation, not
  at a side-channel spectrogram. So C12, C13 and C15 for Ref 43 were scored on a reading that misses Ref 43's main sound idea. Even with all three
  sound items scored YES, Ref 43 would reach 11/18 at most, still last.
- **Overlays.** The grader cropped the right 20 % and the top and bottom bands of R and T (Ref 43 / Ref 42) out of its motion measurements, so some
  content under them may be missed, and the recording overlays stay visible in both.
- **Timing.** Motion was measured at 10 fps (13-20 fps bursts for stagger), so the 33-133 ms (C8) and 0.3-0.6 s (C7) windows were only roughly
  resolved. Each reel was graded once; there is no second grader to show spread.

## What this means (evidence only; no rule, gate, rulebook or app changed)
1. Neither ruler tried so far (L1-L25 in run 1, the 16-item core here) reproduces the client's Ref 43 = 9 when a fresh grader reads blind. That makes
   four independent readings of Ref 43 between 5 and 6/10: in-house on 11 Dec, run 1 new method, run 1 old method, and run 2 here.
2. The core is not ready as a score. It ranks Ref 42 and our reels in a sensible order, but it rates the second reference lowest.
3. The open question is still the one run 1 named, and it is for the client: what makes Ref 43 a 9 (its tools-list usefulness and saves, the look
   of its live thumbnails, or something a frame-and-meter reading cannot see)? Until that is answered, the current grading stays in force
   (Opus grader beside Ref 42 on the six points, the 86-point bar as the entry check).
4. If a run 3 is wanted, it should brief the grader to read the side channel (L-R) separately, and it should probably state each core item as
   "what fraction of the reel does this". The run 2 grader gave a single frozen beat or a single flat card a PARTLY.

Files: no media in git. The blind copies, the score sheet and the grader's frames and spectrograms are in the session scratchpad only.
