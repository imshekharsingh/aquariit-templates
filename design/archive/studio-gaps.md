# Studio process gaps (client, 17 Dec 2026: "Can you identify any such gaps right away and address it for the studio?")

Found 17 Dec in one sweep of the pipeline (story -> samples -> draft -> grade -> client). Each gap has a fix that is a GATE, a TEST or a RUNBOOK STEP
(ground rules 12c) and an owner who answers for it (ground rules 9). Review Wed 23 Dec with the weekly audit (open-items 65).

| # | Gap | Fix (what carries it) | Owner |
|---|---|---|---|
| 1 | Builders sent samples and drafts without opening full-size frames themselves | GATE: scripts/qa/fullsize.mjs record per exact file (1/s + key moments, 1080x1920, notes, verdict); draft-upload and look-board refuse without it; test fullsize-test | Builder of each reel |
| 2 | The Draft workflow put every fresh draft in front of the client automatically, before anyone looked | GATE: the auto-send now refuses (no record yet); the builder sends after the look with Look board cmd=draft | Gatekeeper |
| 3 | Look samples were rendered at half size (540x960), hiding the faults the client then saw | GATE: fullsize.mjs refuses a video under 1080x1920; storyboard-first rule 6 now says 1080x1920 | Builder |
| 4 | A rule already said "graders check full-size stills" (draft-check.md) but nothing enforced it, so it was skipped | RULE 12c: a rule that is not a gate, test or runbook step with an owner is a wish | Whoever writes a rule |
| 5 | The Look board workflow showed green even when the board was refused (output piped through tee) | GATE: pipefail in look-board.yml | Gatekeeper |
| 6 | The critic scored against our own checklist; 38/50 on a draft the client found visually bad | GATE: critic "First look" (opens the builder's full-size sheet, no sheet = no score) + "Market cap" (two outside top pieces per layer) | Critic |
| 7 | A lesson reversed his standing direction (world taken out after he asked for a world) | RULE 12b + design/archive/client-direction.md (what stays); starter note and critic text corrected to "fix the world's execution" | Kit owner / whoever writes a lesson |
| 8 | Spend ran about 3x over the cap with no stop (78: ~$40-48 vs $15) | GATE: every send carries a spend line; over the cap is refused unless the client said yes | Builder |
| 9 | Market study was shelved instead of changing the next reels | GATE: design/kit-upgrades.json required pieces (npm run check 5c), audit ships one a day | Daily audit |
| 10 | App "Waiting on you" list showed stale steps, so taps were missed | App fix (PR 3829, 17 Dec); keep the list to active reels' newest open step | App thread |
