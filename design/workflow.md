# The studio workflow (ground rule 6: the single list of stages)

Started 11 Dec 2026. Until now this file did not exist (design/studio/README.md said "does not exist yet"). It starts as the spine below; each stage names its owner and its
exit condition from design/studio/README.md and the stage skill's self-check, and anything added as an improvement goes here or it does not exist.

| # | stage | owner (skill) | exit condition |
|---|---|---|---|
| 1 | Scout | studio-scout | topic not a repeat, every fact confirmed with a source |
| 2 | Scriptwriter | studio-scriptwriter | every line timed on the real voice |
| 3 | Art director | studio-art-director | direction card with measurable targets, style frame approved |
| 4 | Motion designer | studio-motion-designer | scene alive from frame 0, one stills sheet |
| 5 | Sound designer | studio-sound-designer | cues on the motion events, every key word clear |
| 6 | Gatekeeper | studio-gatekeeper | preflight-all and the Draft PASS |
| 6b | **Draft check (client, from 12 Dec 2026)** | **studio-draft-check** | the draft video is in the app; the client said Good (or the owner chat made the cut-off call); the reviewer wrote `CLIENT NOTES: n of n hold`; design/draft-check.md, design/client-gate.md |
| 7 | Critic | studio-critic | reads CLIENT first; `CRITIC: READY` |
| 8 | Producer | owner chat | one render, Output QA, the post |

Cross-cutting:
- **Hand-overs: studio-handover.** Every hand-over of reel work carries the one reel card at the top of review/<ch>/<name>.md (idea, the client's words verbatim, the LOCKED list,
  tried and rejected, current step, next step) and the receiver sends the owner chat a 3-line read-back and waits for an OK before changing anything. `npm run check` asks a covered reel with a draft in progress for the card.
- Ground rules: design/ground-rules.md. Premium bar: design/premium-standard.md, design/premium-bar-69.md. Money: CLAUDE.md.
