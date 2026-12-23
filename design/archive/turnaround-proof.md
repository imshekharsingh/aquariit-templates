# Turnaround changes: proof (18 Dec 2026, client: "Yes, only if we get same result or better")

## 1. Local draft (scripts/draft-local.mjs) gives the cloud Draft's verdicts
Five recent cloud Drafts, re-run here at the same commit with the voice pack of the same voice-hash (voice-only runs 50243273764, 50243276730, 50243279029):

| reel, commit | cloud Draft run | cloud verdict | local verdict | checks with the same status | local time |
|---|---|---|---|---|---|
| c3-glass-door 84b78d1 (draft #7) | 50211873512 | PASS 66b9be9a | PASS 66b9be9a | all | 194 s |
| 80-anchor-flip fec84f8 | 50235281118 | PASS e3ecd963 | PASS e3ecd963 | all | 226 s |
| 80-anchor-flip 5f98129 | 50232555223 | FAIL N5 (0.04 ticks/s) + N4 | FAIL N5 (0.08) + N4 | all | 232 s |
| tech-siri-limit 429668b | 50225751767 | FAIL FLICKER 3.80 s | FAIL FLICKER 3.80 s (confirmed at 1080) | all but N14 timing (cloud WARN +51 ms, local PASS +14 ms; WARN only) | 222 s |
| tech-siri-limit 2700e26 | 50228560003 | PASS e959fdf1 | PASS (FLICKER 23.8 s read 5.9 at 540, passed the 1080 re-shoot; WARN) | all but that N14 WARN | 237 s + ~40 s confirm |

The first try read a FLICKER the cloud did not (2700e26: 540 px drawn natively reads a jump a little higher than the cloud's 1080 -> 540 copy). Fixed: a local FLICKER FAIL is re-shot the cloud's way over 2 s around each flagged time and stays FAIL only if that fails too; it now matches on both siri drafts. A cloud Draft takes ~12-22 min (voice install + 1080 capture); a failed one is ~16 min lost. From 14 to 18 Dec, 28 of 60 failed a gate the local step runs.
Known limit: the recogniser's words come from the narration alone in a voice-only pack (from the final mix when the pack comes from a cloud Draft); a masked word that only the mix hides is still caught by the cloud Draft, which stays the gate of record.

## 2. Kit K0 (a): the "+8 dB hits"
- Glass-door draft #7 mix with EVERY effect removed: the N14 meter read +8.7 dB (with effects +8.4). The meter heard the voice under the cues, not the hits.
- The mixer's ceiling used the same reading and lowered 20 of 24 effects (13 hit its -12 dB floor): effects sat 27 dB under the voice instead of the designed 17.
- Fix (posts from 20 Dec; ceiling.py STEMS, lab-lines.py): the level of a hit is what the effects add (the mix minus the same mix with the effects silent).

| glass-door, same picture, voice and cues | before | after |
|---|---|---|
| N14 level | +8.4 dB, WARN | -14.7 dB median, loudest +2.7 (cap 6.5), PASS |
| effects lowered by the ceiling | 20 of 24 | 0 |
| element sounds vs the voice (SOUND DETAIL) | -27.2 dB | -17.3 dB (the designed level) |
| ear.py masking (last word) | 1 hit, 19.01 s on "for" | none |
| loudness / true peak | -14.0 LUFS / -2.6 dBTP | -13.9 LUFS / -2.8 dBTP |
| mono loss, density, bed level | none / max 3 in 1 s / -17.2 dB | same |
| every other draft check | PASS | PASS (same) |

Grade sheet: So1 (last word clear) and So4 (N14 level) turn from no to yes; every other item is unchanged (same picture, cues and voice), so the score can only rise. Files: /mnt/project-files/turnaround/glass-door-sound-BEFORE.mp4 and -AFTER.mp4 (540 px local drafts).

## 3. Finish draft
The likely-last draft is rendered with the Showreel workflow `finish=yes` (scripts/review-gate.mjs --finish: CRITIC: READY and client notes n of n hold; only the wait for the Good is skipped). It is the render file in R2 that posting uses, with Output QA and the owner checks; the client's Good on it posts it. Tests: scripts/qa/client-gate-test.mjs (finish cases).
