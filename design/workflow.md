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
| 6b | **Draft check (client, from 12 Dec 2026)** | **studio-draft-check** | the owner chat graded the draft against the lazy-v3 anchor (strip + checklist + gut score, 8/10 or more, design/anchor-lazy-v3.md); the draft video is in the app; the client said Good (or the owner chat made the cut-off call); the reviewer wrote `CLIENT NOTES: n of n hold`; design/draft-check.md, design/client-gate.md |
| 7 | Critic | studio-critic | reads CLIENT first; `CRITIC: READY` |
| 8 | Producer | owner chat | one render, Output QA, the post |

Cross-cutting:
- **Hand-overs: studio-handover.** Every hand-over of reel work carries the one reel card at the top of review/<ch>/<name>.md (idea, the client's words verbatim, the LOCKED list,
  tried and rejected, current step, next step) and the receiver sends the owner chat a 3-line read-back and waits for an OK before changing anything. `npm run check` asks a covered reel with a draft in progress for the card.
- Ground rules: design/ground-rules.md. Premium bar: design/premium-standard.md, design/premium-bar-69.md. Money: CLAUDE.md.
- **Alive by default and the anchor (client, 11 Dec 2026):** objects flow in from something on screen, react on arrival, light on their word and never sit still (premium-bar-69.md points 79-81; scripts/kit/alive.js; design/premium-kit.md section 8). Every draft is graded against web 65-lazy-v3 (design/anchor-lazy-v3.md, scripts/qa/anchor-strip.mjs; lazy-v3 = 8/10). Checks: scripts/qa/alive.py.
- **Fix and re-introduce (client, 12 Dec 2026; ground rule 8), build and review stages:** a kit piece or improvement that misbehaves is reported to the owner chat and fixed in the kit, then re-introduced; switching it off is not a fix. The critic counts a kit piece named in the direction card's Kit block that is switched off, dropped or frozen in the scene as a FIX, not a pass.
