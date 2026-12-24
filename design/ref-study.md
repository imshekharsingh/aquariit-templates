# Daily reference study (client, 13 Dec 2026)

**24 Dec 2026: run logs are public, so ask for references with `node scripts/private-view.mjs refs [ids]` (new ones) and `... study '<json>'` (action refs-study): it dispatches, waits and writes the files to out/view/. A plain dispatch prints no pictures.**

Client, 13 Dec: "Option A with ref study on daily basis and if things go as planned we'll drop the frequency" and "we have to ensure that ref studies
are thorough like how you did today and followed it in reels." Today's model is the Ref 42 motion read (review/refs/ref-42/, design/references.md
"Ref 42", /mnt/project-files/download-reel/motion-read-ref42.md): strips at 30 fps around each moment, a table "the reference does / ours does /
the rule now in the kit", and the kit changed the same day (PB deal, become, travel, into; MOTION M1-M5).

Run inside the 09:00 IST "Morning audit and study" task (from 19 Dec 2026; before that the 18:47 "Reference study" task), so a new pattern is live by 10:30 for the 11:00 builds.
Patterns only (layout, motion, pacing, type, sound timing). Never the reference's footage, copy, art, characters, palette pairing or a near-identical
look (design/safety.md rule 1). A reference is never a grading anchor: the grade is the layered grade against the reel's own card (design/archive/critic.md).

## Cost
- No new reference: one "Owner answers" `refs` run and a log read, then stop. Nothing committed, nothing posted. About $0.30-0.80.
- A new reference: ONE reference per run (the oldest new one), capped at about $5 of Claude usage; stop at the cap and finish the next day.
  Typical $3-5. If the client uploads several, they are studied one a day.

## Steps
1. Read the last 5 entries of design/handoff-log.md and the "Daily reference study" section of design/references.md (ids already studied).
2. **New references?** Dispatch "Owner answers" with action `refs`
   (`gh api -X POST repos/imshekharsingh/aquariit-templates/actions/workflows/asks.yml/dispatches -f ref=main -f 'inputs[action]=refs'`), wait for
   the run, read its log through `gh api .../actions/jobs/<job>/logs` (REF lines: id, date, state, file). A reference is NEW when its state is
   `new` and its id has no RS line yet. None: stop here (one line in the run's reply: "no new reference").
   **Sent from the app (24 Dec 2026):** the "+ Reference" button promises the client that a reference whose alert failed is picked up at this 06:00
   check. So list EVERY new reference, not only the one you study: one with no reply yet and no RS line was missed. Set each of those at once with
   `refs-done` `{"ids":[<id>],"state":"new","note":"Being studied"}` (the app then says so) and tell the coordinator its number, channel and kind: a
   reference about a look goes to the thread "Find out if we can make this reel style", one about a topic to that channel's own thread. One whose
   reply is already "Being studied" has a thread on it: leave it to that thread, unless it is over 2 days old. When studied, the `refs-done` note
   opens with one or two plain lines on what we took from it: he reads exactly that in the app.
3. **Measure** (skill reverse-any-video, "Study with the lab"): `refs-study` with
   `{"ids":[<id>],"probe":true,"sheets":true,"lab":true,"reels":["<newest web reel>.mp4"]}`, then
   `node scripts/private-view.mjs open <run id> out/ref-study/ref-<id>` for the sheets and the lab's key-moment strips. Pick 4-6 moments where the
   picture changes form (an arrival, a hand-over, a scene change, a caption switch, the payoff) and ask a second run for them:
   `{"ids":[<id>],"strips":[[t0,t1],...],"fps":15,"seq":[[t0,t1],...]}` (strips: up to 6, 3 s each, time-stamped, 15 fps at most; seq: up to 4,
   2 s each, every frame at 30 fps for easing and overshoot) and `"frames":[t,...]` for native-size crops of type and edges.
4. **Read each moment frame by frame** and write the coverage card (references.md "STUDY RULES" 6): motion between moments (how one object becomes
   or hands over to the next), timing (frames to settle, overshoot, stagger), overlaps (what is still moving while the next thing starts), layout
   (positions as % of the 9:16 frame, how full the lower third is), type (sizes as % of height, weights, how a word arrives), sound (hits against
   the picture event, from the lab). Each row says MEASURED, LOOKED or NOT SEEN.
5. **Turn every finding into the kit** (the point of the study): for each pattern, the existing kit piece that does it with the parameter values
   (PB.plan kinds, PB.act, PB.relay, PB.style, PL.travel, PL.into, SC recipes), or a change of a kit default, or a new named recipe in
   scripts/kit/ (small, with its kit test passing: scripts/qa/beats-kit-test.mjs, look-kit-test.mjs). A pattern too big for this run gets a
   dated MISSING line in design/todo.md with its numbers, for the next kit session (money rule: ask the client before a kit job over ~$5).
6. **Write it down**: review/refs/ref-<id>/motion-read.md (the table, like Ref 42's) and its strips (small JPEGs, study material only); one line
   per pattern in design/references.md "Daily reference study": `RS-<id>-<n> <pattern, measured> -> <kit piece / default / MISSING todo line>`.
   These ids are what a direction card's `Ref patterns:` line names (design/archive/direction.md).
7. Mark the reference studied in the app: "Owner answers" `refs-done` `{"ids":[<id>],"state":"studied","note":"RS-<id>-1..n: <the kit pieces>"}`.
8. Fresh `claude/ref-study-<id>` branch from main, `npm run check`, push (the pipeline merges), one handoff-log entry. Reply in plain words, three
   parts: Done, In progress, Need from you.

## How the builds follow it
- The web auto-build and every builder read the newest RS lines before the direction card; the Art director names at least one fitting pattern
  on `Ref patterns:` (or `none: <reason>`).
- The critic finds each named pattern in the draft with its time (critic.md question 52); a missing one is a MOTION fix.
- Weekly: if two weeks of studies add nothing new to the kit, propose dropping to twice a week (client: "if things go as planned we'll drop the frequency").
