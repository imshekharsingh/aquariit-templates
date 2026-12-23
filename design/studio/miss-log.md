# Miss log (started 11 Dec 2026 by the studio daily)

Every miss of the day: something the client, the owner chat or a critic caught late. Each row names the stage that should have caught it and the
layer it was added to THE SAME DAY (preferred order: a script check, a bar point (append only), a skill changelog line, a template or kit default).
Append only; one block per day. A miss with no layer is not allowed.

## Fri 11 Dec 2026
| # | miss | caught by | stage that should have caught it | layer added (11 Dec) |
|---|---|---|---|---|
| 1 | PACE failed on 10+ drafts (web 66-focus, c3 popcorn, tech phone-tilt): scripts not timed on the real voice first; a draft reads 15-30 % faster than the Voice check sample (questions fastest, 0.71; ratios in review/tech/showreel-tech-phone-tilt.md) | Gatekeeper (draft runs) | Scriptwriter | SCRIPT CHECK: scripts/script-gate.mjs + scripts/draft.mjs stop a draft BEFORE the build without a real-voice `SCRIPT: TIMED` line (hard for reels posting from 14 Dec, WARN before; "simulated" timings do not count); test scripts/qa/script-gate-test.mjs in npm run check. Skill: studio-scriptwriter v3 (draft ratios x1.25 / x1.4) |
| 2 | N14 (hits over the bed) dominated by voice onsets: 66-focus read +7.0 to +8.1 dB whatever the cues did, blocking web renders | builder (66-focus drafts 3-4), owner chat | Sound designer (measure owned by the Gatekeeper) | SCRIPT CHECK: scripts/qa/ref-lab.py `effect_level`: with a cue file the N14 level is the median of hits matched to effect cues (within 80 ms), voice syllables left out; the all-hits reading prints as report only (LEVEL line); test in ref-lab-test.py. To confirm on the next web draft's LEVEL line |
| 3 | Objects popped in or sat still (popcorn #1 "not flowing in", tilt draft #1 phone still 0.85-6.3 s) | client, owner chat | Motion designer | REGRESSION GUARD: scripts/qa/alive-fixtures.json + alive-test.py in npm run check (65-lazy-v3 must PASS HOLD LIFE and REACT, popcorn d1 must FAIL HOLD LIFE). Bar point 82. Skill: studio-motion-designer v4 |
| 4 | A timer-wrap one-frame jump in tilt (light looped with (t x 0.12) mod 1.4, jumped at 11.67 s) | Gatekeeper (FLICKER, draft 4) | Motion designer | Bar point 83 + skill line (studio-motion-designer v4: fade every idle loop to 0 at its wrap, `k = min(u, period - u) / 0.3`, smoothstep). Kit default `PA.loop` queued: changing scripts/kit/alive.js today would stale the inlined kit in tech-tap-pay while its builder works; add it when no builder is mid-scene (open-items line) |
| 5 | Builders ran critics as subagents, and one brief told a critic to ignore weaknesses | owner chat | Producer (brief) and Critic | Skill: studio-critic changelog (a critic is a separate session, never a builder subagent; a brief that limits what the critic may report is refused and reported). Bar point 85 |
| 6 | HDMI scene changes took fade shortcuts (tech T3b: moves, never fades) | critic v3 (tag cross-fades), owner chat | Motion designer | Skill: studio-motion-designer v4 line (T3b on every tech scene change; opacity only for caption words and glow). Anchor G6 |
| 7 | The owner chat showed a 55/78 draft (popcorn #1) and graded before the status system was live | client | Producer (owner chat) | Anchor checklist G0 (no draft reaches the client ungraded or below 8; the status label is set with the grade); the status system is live since 11 Dec (draft-grade.mjs --status) |
| 8 | The owner chat graded 3 drafts 8/10 (66-focus #2, last-step #3, popcorn #5) and the client said Not yet to all 3 (Feedback #11-#13: flicker, fonts, edges, too many elements, detail not drawn as it comes alive, legs hopping on one leg) | client | Producer (owner chat grading) and Critic | Anchor checklist section G (G1-G6, append only, design/anchor-lazy-v3.md). Bar point 84 (a walking figure alternates its legs) |

## Sat 12 Dec 2026
12 Dec: kit and ShotCraft merged 11 Dec but not required in direction cards; the client expected new reels to use them. Fixed by the Kit block + critic check.

| # | miss | caught by | stage that should have caught it | layer added (12 Dec) |
|---|---|---|---|---|
| 1 | 12 Dec: builder switched off PL.ground, the arrival ring and the card shadow on 68-enterkey to get clean stills, instead of fixing the kit | owner chat | Motion designer (and Critic) | Fixed by the rule "fix and re-introduce" (ground rule 8, workflow.md, skills motion-designer / art-director / critic) + critic check (design/archive/critic.md) + report-only LOOK_FROZEN line in npm run check |
