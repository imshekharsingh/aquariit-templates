# The studio workflow (ground rule 6: the single list of stages)

Started 11 Dec 2026. Until now this file did not exist (design/studio/README.md said "does not exist yet"). It starts as the spine below; each stage names its owner and its
exit condition from design/studio/README.md and the stage skill's self-check, and anything added as an improvement goes here or it does not exist.

| # | stage | owner (skill) | exit condition |
|---|---|---|---|
| 1 | Scout | studio-scout | topic not a repeat, every fact confirmed with a source |
| 2 | Scriptwriter | studio-scriptwriter | every line timed on the real voice |
| 3 | Art director | studio-art-director | direction card with measurable targets, style frame approved |
| 4 | Motion designer | studio-motion-designer | scene alive from frame 0 (ALIVE DEFAULTS D1-D4, `PA.alive` on every object, `PK_PROBLEMS` empty, the builder-brief alive checklist ticked), one stills sheet |
| 5 | Sound designer | studio-sound-designer | cues on the motion events, every key word clear |
| 6 | Gatekeeper | studio-gatekeeper | preflight-all and the Draft PASS |
| 6b | **Draft check (client, from 12 Dec 2026)** | **studio-draft-check** | the owner chat graded the draft against the lazy-v3 anchor (strip + checklist + gut score, 8/10 or more, design/anchor-lazy-v3.md); the draft video is in the app; the client said Good (or the owner chat made the cut-off call); the reviewer wrote `CLIENT NOTES: n of n hold`; design/archive/draft-check.md, design/archive/client-gate.md |
| 7 | Critic | studio-critic | reads CLIENT first; `CRITIC: READY` |
| 8 | Producer | owner chat | one render, Output QA, the post |

Cross-cutting:
- **Hand-overs: studio-handover.** Every hand-over of reel work carries the one reel card at the top of review/<ch>/<name>.md (idea, the client's words verbatim, the LOCKED list,
  tried and rejected, current step, next step) and the receiver sends the owner chat a 3-line read-back and waits for an OK before changing anything. `npm run check` asks a covered reel with a draft in progress for the card.
- Ground rules: design/archive/ground-rules.md. Premium bar: design/archive/premium-standard.md, design/archive/premium-bar-69.md. Money: CLAUDE.md.
- **Alive by default and the anchor (client, 11 Dec 2026):** objects flow in from something on screen, react on arrival, light on their word and never sit still (premium-bar-69.md points 79-81; scripts/kit/alive.js; design/archive/premium-kit.md section 8). Every draft is graded against web 65-lazy-v3 (design/anchor-lazy-v3.md, scripts/qa/anchor-strip.mjs; lazy-v3 = 8/10). Checks: scripts/qa/alive.py.
- **Fix and re-introduce (client, 12 Dec 2026; ground rule 8), build and review stages:** a kit piece or improvement that misbehaves is reported to the owner chat and fixed in the kit, then re-introduced; switching it off is not a fix. The critic counts a kit piece named in the direction card's Kit block that is switched off, dropped or frozen in the scene as a FIX, not a pass.

## Three layers, the Pack line, the ear step and the intake path (KIT session, 12 Dec 2026; client decision; report-only until Mon 21 Dec 2026)
Why: every reel was judged beside Ref 42, so "premium" silently meant "Ref 42's style". The studies showed Ref 42 and Ref 43 share a core and differ in style. Nothing above is removed or shortened (ground rule 0); this adds to it. Detail: design/packs/README.md.
- **Three layers.** (1) the style-neutral CORE (design/packs/README.md C1-C16), checked on every reel, mostly by script; (2) STYLE PACKS: measured targets per layer (transitions, sound, light, captions, look); a reel takes ONE pack per layer, completely, never parts of two; (3) the client's Good / Not yet is the label, logged beside the grader's grade in design/studio/label-ledger.md. Storytelling (hook, one idea per line, payoff, callback) is a style-neutral layer above packs: the pack decides how each beat is shown. No core score or band is adopted (calibration run 2 failed); Ref 43 is dropped for now, so there is only the ref-42 pack.
- **Stage 3 (Art director): the Pack line.** The direction card gets `Pack: <id>` (or per layer, or `none: <reason>`); the Art director copies the pack's targets into the card (skill studio-art-director). Check: `node scripts/qa/pack-check.mjs <channel> <name>` prints MEET / MISS / NOT MEASURED per target. Report-only (WARN): it never blocks.
- **Stage 6 (Gatekeeper / builder): the ear step.** After the Draft passes and BEFORE the reviewer / grader, the builder runs the studio-ear skill (`python3 scripts/qa/ear.py <draft.mp4> --words ... --events ...`: loudness, true peak, stereo width, mono fold-down, silences, each cue against its picture event, masking, and 3-4 FLAGS with a 6 s WAV and a spectrogram each). The report and flags go in the review file; the owner chat sends the flagged clips to the client (about 20 s of listening, "meters, not ears"). It cannot hear. Report-only until Mon 21 Dec.
- **Stage 7 (Critic)** reads the ear report and the Pack check before judging sound and style; the client's reaction on the flagged moments is written into the label ledger.
- **Intake path (a new reference).** design/packs/intake.md: fetch, moment study with a spectrogram per sound moment, studio-ear, tick the core, write the pack file, the client labels 5-6 flagged moments in their own words, ONE blind grader check of the pack against ITS OWN reference (never against Ref 42), log it. About $5-8, asked first. Never write a score sheet from one reference; a style the grader cannot hear needs the client's ears first.
- **Weekly:** the label ledger gets the week's rows (design/studio/README.md daily brief).

