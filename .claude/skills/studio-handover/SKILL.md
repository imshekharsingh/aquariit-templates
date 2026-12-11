---
name: studio-handover
description: 'Hand over reel work between sessions without losing context. Use whenever you give a reel to a new session (builder, reviewer, rescue, next day) or receive one: the ONE reel card at the top of review/<ch>/<name>.md (idea, the client''s words, locked list, tried and rejected, current and next step) and the 3-line read-back to the owner chat before anything is changed. Our own skill (11 Dec 2026).'
---

# Studio handover, skill v1 (11 Dec 2026)

Why: context is lost every time reel work moves to a new session (11 Dec: a rescue session re-did what an earlier round had rejected, and a fix undid an approved
point). The fix is one card that travels with the reel and a read-back before any change. The card is the top of `review/<ch>/<name>.md` (template: review/TEMPLATE.md).
`npm run check` refuses a covered reel with a draft in progress whose card is missing a field (scripts/client-gate.mjs; the Tech HDMI, web 65-lazy-v3 and
Turns Out last-step reels are exempt).

## The reel card (the first 80 lines of the review file, all six, one place)
```
IDEA: <one line: what the viewer learns and the hero object>
STEP: <where the reel is now: e.g. draft 2 is in the app, waiting for the client>
NEXT: <the one next step and who does it>
TRIED AND REJECTED: <what> (<why>) | <what> (<why>)     or "nothing yet"
## CLIENT
- DRAFT #<n> (<date time>): Good | Not yet: <the client's words, verbatim>
- OWNER CHAT CALL <date>: <reason>        (only when the cut-off passed with no reply)
## LOCKED
- 1. <approved point>   ...   - CLIENT D<n>: <each Not yet note as a rule>
```
- The CLIENT lines are copied VERBATIM by whoever reads the Feedback (`DRAFT <name> #<n>: ...`), never paraphrased, with draft number and date.
- LOCKED holds every approved point (ground rule 1) plus one `CLIENT D<n>:` line per Not yet note; a fix may not break any of them.
- TRIED AND REJECTED keeps each idea that was dropped and why (client, critic or a measurement), so the next session does not try it again.
- Update STEP and NEXT at every stage and every hand-over. A card that says "draft 1" when draft 3 is in the app is a fault.

## Giving the reel away
1. Bring the card up to date (STEP, NEXT, TRIED AND REJECTED, new CLIENT and LOCKED lines) and push it on the reel's branch.
2. Your hand-over message to the receiver (or the owner chat) names the file and nothing else a card already says. Do not retell the history.

## Receiving the reel (before you change anything)
1. Read the card, then the CLIENT section, then the LOCKED list. Read the last 5 entries of design/handoff-log.md and design/open-items.md.
2. Send the owner chat a **3-line read-back** (plain words) and WAIT for its OK before you edit, render or dispatch anything:
   - Line 1: what the reel is and where it stands (IDEA + STEP).
   - Line 2: what the client said, in their words (the latest CLIENT lines) and what stays locked.
   - Line 3: what I will do next and what I will not touch (NEXT, TRIED AND REJECTED).
3. If the owner chat corrects a line, fix the card first, then work.

## Self-check
- [ ] The card has all six fields and matches reality today.
- [ ] Every client note is verbatim in CLIENT and in LOCKED as `CLIENT D<n>`.
- [ ] I sent the 3-line read-back and have the OK (receiver) / the card is pushed (giver).

## Changelog
- v1 11 Dec 2026: first version (owner chat job: the client's words and the locked list must survive every hand-over).
