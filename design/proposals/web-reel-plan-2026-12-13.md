# Web reel plan for Sun 13 / Mon 14 Dec (planning session, Sat 12 Dec ~16:00 IST)

PLAN ONLY. Nothing built, rendered or started. Planning cost: under $1.
Facts used: hand-over blocks 00I/00J, review/web/showreel-67-faq.md (locked list 1-8, grader ruling), captions.json, ground rules 0/1/8/10.
Not found: open-items row 43 and the branch claude/grader-67-faq-pause-note are not on origin; the grader's pause text is in the 67-faq review file (line 103), used as is.

## Where we stand
- Web 68-enterkey posted Sat 12. Nothing web is ready for Sun 13 14:00. captions.json already holds 67-faq on 2026-12-13 14:00, hidden true.
- 67-faq: script clear, draft #3 in the app, draft #4 (run 48948777289) built but nobody has looked at it. One open fix: the "faq" tags cross text at 9.0-9.4 s (locked line 8). Builder spend about $11-13 of a $15 cap. The client has not yet seen draft #4.
- Rules in play: money over about $5 asked first; one task at a time; ground rule 8 (fix the piece, never switch it off); a reel not clear by 21:00 the evening before is held; post call cut-off 13:30 IST.

## The three options
**A. Finish 67-faq for Sun 13 (post 14:00).** Everything below is also the Monday path, only compressed.
| # | step | owner | time | cost |
|---|---|---|---|---|
| 1 | Grade draft #4 on its own frames 8.6-10.2 s, every frame, plus its FLICKER line; check locked 8 of 8 | Opus grader | 30 min | ~$1 |
| 2 | If the tags still cross text: fix the route and make draft #5 (the ONE extra draft) | builder | 45-60 min | ~$1-2 |
| 3 | Fresh critic on main judges the DRAFT (before the render, fixes go in first) | Opus critic | 30 min | ~$2 |
| 4 | Client watches the draft in the app: Good / Not yet | client | his time | 0 |
| 5 | ONE render (3 parts, about 25-30 min on 68) | builder dispatches | 30 min | ~$5-8 |
| 6 | Output QA + 4 full-size stills | builder | 20 min | ~$1 |
| 7 | Frame match: final equals the Good draft | grader | 15 min | ~$0.5-1 |
| 8 | Critic confirms the final: CRITIC: READY or NOT READY | critic | 20 min | ~$1 |
| 9 | READY, or client says "post as is" (OWNER CHAT CALL line); owner chat sets hidden false on 67-faq (date already 13 Dec) | owner chat | 10 min | 0 |
- Time: steps 1-8 take about 3-3.5 h if nothing fails and the client answers fast. Latest clock: **render dispatched by 18:30 IST** to be READY by about 20:45; 21:00 is the hard line.
- Extra cost: about $10-14 (without step 2 about $10-12). Builder cap needs about +$3-5 (it has $2-4 left): ask with the render.
- Risk: medium-high. The tag fix has been reported "fixed" wrongly once; draft #4 is unread; any fail at step 1-3 eats the evening; a critic NOT READY (as on 68) leaves only "post as is", the client's call. If the render is still not clear at 21:00, it is held and reported, never posted as is.

**B. Finish 67-faq for Mon 14, post nothing web on Sun 13.** Same steps, no clock pressure (clear by 21:00 Sun, cut-off 13:30 Mon). Same cost. Set captions.json to 2026-12-14 with the schedule push. What the client loses: one web slot (web posts daily; Sun would be a gap right after the Sat post), a visible week-by-week streak, and one day of reach. Risk: low. Money saved: none.

**C. New reel for Mon 14.** Opus art-direction pass ($1-2), new builder (68 cost $22+ in the end), draft, render, critic: about $20-30, and 67-faq (about $12 already spent, nearly done) stays unused. Not recommended: highest cost and risk, and the client has asked for fewer reels until the cost per reel falls.

## Recommendation: A, with a hard fallback to B
A costs the same as B. It only moves the work earlier, so starting A loses nothing. Go/no-go points (all IST, Sat 12):
- **17:30** grader verdict on draft #4 (and, if needed, draft #5 pushed). If the tags are still not clear by 17:30 and no draft is Good-ready: switch to B (post Mon 14), tell the client in one line, no cost lost.
- **18:30** render must be dispatched, with the client's yes. If not: switch to B.
- **20:45** critic result. **21:00** hard line: not clear = held and reported (post Mon 14 if it clears by 21:00 Sun).
Nothing else runs on the web channel meanwhile (one task at a time). The blind re-calibration (session_01AYvWRjKmgvfZ6deUxceLPH) changes no rule, so the grader and critic use the current grading (Ref 42 = 9, six points, 86 bar as entry check).

## Order (exact)
1. Owner chat reads builder's real spend with get_session (cost_usd), not its report. Send the client ONE money message (below).
2. Wake the idle 67-faq builder (session_01AYvWRhBQrCfaRG7k6Nnch2): read-back to owner chat (studio-handover), then wait.
3. Grader (session_01AYvWRiyJ8wivbJaTRpgKW3) does step 1. FIX -> builder step 2 -> grader re-checks the new frames -> only then continue.
4. Same time: start a FRESH Opus critic on MAIN (never on a branch that may be deleted); it judges draft #4/#5.
5. Draft goes to the app; "draft #n of showreel-67-faq is in the app"; client taps Good / Not yet. Not yet: apply the one consolidated list, max one more draft, locked list 8 of 8 re-checked (ground rules 1, 5).
6. Render only after Good + the render yes + the grader's and critic's draft list applied. Then steps 6-9 in order.
7. 13:27 IST Sun: confirm captions.json (67-faq hidden false, postOn 2026-12-13 14:00) is on origin/main; after 14:00 confirm the Instagram post, mark posted, update owner-handover-current and open-items 42/43.

## Money asks the owner chat must put to the client (plain words, one message)
1. "Finish the FAQ reel for tomorrow: about $10-14 more in total (one render about $5-8, an extra check by two reviewers about $4, QA about $1; one more fix draft about $1-2 only if the tags still cross text). The builder's cap is $15 and it has used about $12; I ask to raise it by $5. Yes / No?" A "No" means plan B or hold.
2. "Draft #4 is in the app: Good or Not yet?" (a reaction, not money; needed by about 18:00).
3. If the critic says NOT READY after the render: "Post as is, or fix (about $5-8, a second render, which also needs your yes)?" Never done without a yes.

## What the client does, and when
- Now (before ~17:00): answer the money message (yes/no).
- By ~18:00: watch draft #4 (or #5) in the app and tap Good / Not yet.
- Only if NOT READY (~20:45): choose "post as is" or "fix".
- Nothing on Sunday: the owner chat reminds at the post slot as usual.

## Which sessions can be archived (only after the client has acknowledged; listed, not done)
| session | archive? | why |
|---|---|---|
| 68-enterkey builder session_01AYvWRhfGuAYAPW4nX4R9L7 | YES now | 68 posted, builder idle, client said archive after the post; its state is in review/web/showreel-68-enterkey.md |
| 67-faq builder session_01AYvWRhBQrCfaRG7k6Nnch2 | NO, not yet | it is the builder for A or B; archive after the 67-faq post is confirmed |
| GRADER session_01AYvWRiyJ8wivbJaTRpgKW3 | NO, not yet | needed for steps 1, 3 and 7; archive after the post; start a fresh short-brief grader if it passes about 150k tokens |
| TALK session_01AYvWRiupndQC4tEcdizQ9M | Not yet, Tue 15 | holds the client's reference discussion; the Ref 43 question is still open (00J line 22). Archive once the client answers it and the re-calibration lands (open-items 42, Tue 15) |
| old owner chats (previous owner chat session_01AYvWRiY1cmkqeUSrP7cBvR, "OLD", closed 12 Dec 15:40) | YES | hand-over 00J holds its state; the 5, 6, 9, 10, 11 Dec ones were already archived on the client's ask |
| OLD grader session_01AYvWRgMZ1mLH5YVCsxzLsf, old critic session_01AYvWRhann98rVH9X8ZefMC, finished KIT fetch session_01AYvWRiawj2VrLrEDBrMJX8 | YES | all finished and replaced (status per the hand-over file, not checked live) |
| STUDY session_01AYvWRio8TYtnvuUMAjtUXR | after the Ref 43 re-calibration is started as its own job | its results are in design/ref-42-study/ and design/ref-43-study/ |
