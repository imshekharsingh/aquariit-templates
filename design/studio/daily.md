# The daily improvement loop (client, 10 Dec 2026: "keep doing it gradually with daily progress so that our system is muscular")

One small, measured upgrade a day, to the stage that did worst. Not a rewrite, not a new rulebook: one line in one skill.

## Every evening (the owner chat, in the 19:41 evening-build run, before the builders start; about 10 minutes, no extra session)
1. **Score the day.** Add one row per reel per stage to design/studio/scorecard.md from the review files and the handoff log (pass, retries,
   later faults, points, cost). Book every fault to the stage that should have caught it (design/studio/README.md "Its fault").
2. **Pick the weakest stage**: the most points today (ties: the stage whose faults reached the client, then the higher cost). If the weakest
   stage got yesterday's upgrade and its points did not fall, upgrade the SAME line again (make it stricter or move it earlier), do not add another.
3. **One upgrade, measurable.** Change or add ONE line in that stage's skill (.claude/skills/studio-<stage>/SKILL.md) that names a number or
   an order and would have stopped today's top fault. Examples: "time every line on the real voice before draft 1" (a step), "no cue from the
   last word to 0.3 s after it" (a number), "run review-gate locally before writing the GATE line" (an order).
   - Raise the version (v1 -> v2) and add one changelog line: `- v2 <date>: <the line> (fault: <what it stopped>, <reel>)`.
   - Kit-shaped fixes (a motion or caption pattern every reel hand-builds) go into scripts/kit/premium.js with a line in design/archive/premium-kit.md,
     and the skill's line points to the new function. Kit work over about $5 is asked first (CLAUDE.md Money).
   - Producer upgrades go into design/runbook-studio.md or design/open-items.md (the Producer has no SKILL.md).
4. **Run it against the last 3 READY reels** (runbook-studio item 2): if the new line would fail them for no good reason, rewrite it.
5. **Tell the client one line**, inside "Done": `Studio: weakest today <stage> (<why, in plain words>); fixed: <the line, in plain words>.`
6. **Tomorrow's check**: the next evening's row shows whether that stage's points fell. Two days without a fall = the owner chat tells the
   client and proposes a bigger fix (a kit function, a check in scripts/qa, or a change of process) with a cost.

## Weekly (Wednesday, with the reach audit)
- Fill the weekly roll-up in the scorecard: per stage, first-time pass %, retries, later faults, cost, skill version.
- Rules land on the plan day (runbook-studio item 2): upgrades made during the week are kept only if the week's numbers moved; the rest are reverted with one changelog line.
- Each stage's skill is read once end to end; lines nobody used in the week are cut (a skill stays under about 120 lines).

## Upgrade log (newest last; one line per evening)
| date | weakest | points | upgrade (skill, version, line) | effect next day |
|---|---|---|---|---|
| 10 Dec | Scriptwriter | 19 | studio-scriptwriter v1 (first version): every line timed on the real voice (Voice check sample) before draft 1; protected key words and last word handed to the Sound designer | read on Fri 11 Dec |
| 10 Dec | Art director + Motion designer | client note | studio-art-director v2 (colour with intent, detailed drawing, edge finish) and studio-motion-designer v2 (no object static), from the client note on the tech v1 final | read on the tech v2 build |
| 10 Dec | Producer | 11 | no skill (runbook): first fix proposed in the owner chat message: no render dispatch without the Gatekeeper's "GATE: READY TO RENDER" line; no skip without the client (open-items 15) | read on Fri 11 Dec |
| 10 Dec (evening) | Scriptwriter (same line, stricter) | 7 (26 this week) | studio-scriptwriter v2: pauses pinned at 1.0 s with a 1.1 s ceiling (was 0.8-1.2, no margin); last word heard whole on 3 of 3 sample runs; retry cost written before every draft | read on Fri 11 Dec: drafts lost to PACE/ENDING (6 this evening) |
