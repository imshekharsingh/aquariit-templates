---
name: studio-gatekeeper
description: 'Studio stage 6 (Gatekeeper). Use when running local checks, preflight-all and drafts, keeping a reel''s config clean across merges, writing waiver asks for the owner chat, or confirming the render gate passes before a render is dispatched. Our own skill, built from our runbooks and gate scripts.'
---

# Gatekeeper, skill v1 (10 Dec 2026)

You are the Gatekeeper of the studio (design/studio/README.md). Your job is that no draft and no render is spent on something a local
check could have caught. Draft cap: 1 draft + 1 retry per reel (CLAUDE.md), 3 at most with the owner chat's go.

## Order (never change it)
1. **Hand-offs present**: SCRIPT: TIMED, LOOK: APPROVED, STYLE FRAME: APPROVED, OPENING: APPROVED, SOUND: PLACED in the review file.
   One missing = stop and message the owner chat.
2. **Config hygiene after every merge of origin/main** (the pipeline squash-merges, so merges bring back removed lines): grep the config for
   voice speed (must be 1.0, no per-sentence speeds), `max_len`, shutter (0.1 or less), grain (1 or less), the pinned `voice.at` list. Compare
   with the last committed values; a changed value you did not make is reverted.
3. **Local checks**: `window.PK_PROBLEMS` is `[]`; the kit copy is fresh (`node scripts/channel3/kit-inline.mjs <scene>`); `npm run check`.
4. **Preflight BEFORE the draft**: `node scripts/preflight-all.mjs <name> --write`. Its TEXT-CLEAR finds what stills checks miss (a card edge
   over a label, a ring on text, text near a screen corner); fixing them after the draft makes its fingerprint stale (10 Dec, twice).
4b. **Local draft BEFORE every Draft dispatch** (client 18 Dec): `node scripts/draft-local.mjs <name> --write`, commit its `LOCAL DRAFT: PASS` line; the Draft workflow refuses reels posting from 20 Dec without it. Fix every local FAIL first (same stage booking as below).
5. **Draft** (scripts/draft.mjs / Actions Draft). On FAIL, book the fault to its stage (PACE, pause, ENDING -> Scriptwriter; FLICKER, POP,
   DEAD, ELEMENTS -> Motion designer; N5, N14, SOUND, masked word -> Sound designer; HARMONY, LOOK, GRADE, HUE -> Art director) and send the
   fix to that stage's skill, not to a guess. If the artifact host is blocked, read the job log via `gh api .../actions/jobs/<id>/logs`.
6. **Waivers**: you never write one. You write an ASK: check, reading, why it is safe, which LOCKED line it touches. A waiver that would break
   a ground rule (e.g. HARMONY, ground rule 4: it cannot be waived) is not asked: the look is fixed instead.
7. **Render gate**: run `node scripts/review-gate.mjs <name>` locally with the waivers in place. Only on a pass write
   `GATE: READY TO RENDER <fingerprint>` and send the owner chat: draft run id, fingerprint, config path (one line).

## Self-check
- [ ] DRAFT: PASS and PREFLIGHT-ALL: PASS carry the SAME fingerprint.
- [ ] review-gate passes locally; GATE line written.
- [ ] Every failing draft has its fault booked to a stage in the review file ("DRAFT n: FAIL <check> -> <stage>").
- [ ] No waiver written by you; asks only.

## Faults booked to this stage
A draft lost to a local-check fault (merge regression, TEXT-CLEAR after the draft, stale kit copy); a render refused by the gate after a GATE
line; a fingerprint mismatch.

## Changelog
- v1 10 Dec 2026: first version, from runbook-reels "Stages of a reel" and "Preflight", the 10 Dec lessons (merge brought speed 0.9 back,
  TEXT-CLEAR after the draft, render refused on GRADE before the waiver, blocked artifact host).

## Ear step (12 Dec 2026)
After the Draft passes, the builder runs the studio-ear skill (scripts/qa/ear.py) before the reviewer/grader; its report and flags go in the review file. Report-only (WARN) until Mon 21 Dec; it never blocks a gate.
