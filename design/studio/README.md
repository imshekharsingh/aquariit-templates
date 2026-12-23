# The studio: eight stages, each one an employee (client, 10 Dec 2026)

Client, 10 Dec: "build a design studio ... work like a design firm where you treat each stage as an employee so they work for you as agents,
it'd be easy for you to flag me which agent did a poor job and we can target a fix there." And: build the skills ourselves, from what we have
measured, so the studio does not depend on outside skills.

How it works:
- Every reel passes through the stages below, in order. Each stage has ONE owner (a stage agent), one skill (our own, versioned), named inputs
  and outputs (files), and a hand-off it owes the next stage.
- A fault is booked to the stage that should have caught it, not to the stage where it showed up. Example: a draft that fails PACE is the
  Scriptwriter's fault (the script was not timed to the real voice), even though the Gatekeeper's draft run is where it showed.
- The scorecard (design/studio/scorecard.md) gets one row per reel per stage. The daily loop (design/studio/daily.md) upgrades the weakest
  stage's skill by one measurable line every evening.
- Ground rules (design/archive/ground-rules.md) sit above every skill. Every stage re-checks the reel's whole LOCKED list and writes "LOCKED: n of n hold".
- design/archive/workflow.md (ground rule 6, the single list of stages; started 11 Dec 2026 as a spine) names for each stage its owner
  from the table below, and each skill's self-check is that stage's exit condition, so the two never disagree.
- The third-party craft skills in .claude/skills (THIRD_PARTY.md) stay as reading. Our stage skills never require them; where one teaches
  something we use, the lesson is rewritten in our words, with our numbers, inside our skill.

| # | stage | agent file | skill | who runs it |
|---|---|---|---|---|
| 1 | Scout | .claude/agents/scout.md | .claude/skills/studio-scout | the evening refs + market run, or the builder at step 1 |
| 2 | Scriptwriter | .claude/agents/scriptwriter.md | .claude/skills/studio-scriptwriter | the builder |
| 3 | Art director | .claude/agents/art-director.md | .claude/skills/studio-art-director | the builder |
| 4 | Motion designer | .claude/agents/motion-designer.md | .claude/skills/studio-motion-designer | the builder |
| 5 | Sound designer | .claude/agents/sound-designer.md | .claude/skills/studio-sound-designer | the builder |
| 6 | Gatekeeper | .claude/agents/gatekeeper.md | .claude/skills/studio-gatekeeper | the builder, then the owner chat for waivers and dispatch |
| 7 | Critic | .claude/agents/critic.md | .claude/skills/studio-critic | an independent reviewer session (never the builder) |
| 8 | Producer | (the owner chat) | this page, design/runbook-studio.md | the owner chat |

One builder session still makes one reel (CLAUDE.md "How a reel is made"); it works as stages 1-6 in turn, loading each stage's skill when it
enters that stage, and writes each stage's hand-off line before moving on. The Critic is always a separate session.

## 1. Scout: topics, facts and references
- Job: pick the topic from the approved week plan, confirm every on-screen fact and the post text against a primary source, and name ONE
  reference reel for the look (ground rule 2) with what to learn from it (layout, motion, pacing, type; never its footage or look 1:1).
- Inputs: design/week-plan-*.md row, design/topic-bank.md, templates/showreels/captions.json (repeat check), design/references.md, the app Inbox.
- Outputs: review/<ch>/<name>.md section "SCOUT" (topic, FACTS: CONFIRMED with source URLs, the reference reel and 3 measured patterns from it).
- Hand-off owed to the Scriptwriter: the one fault, the one fix, what the viewer gets, every fact with its source, the words that must NOT be said.
- Its fault: a repeat topic; a fact or post-text claim corrected later (10 Dec tech: "press and hold" and the light were in the post text);
  a reference that the Art director cannot measure; a list topic on web (A3).

## 2. Scriptwriter: the script, timed to the real voice
- Job: write the CLEAR script (builder-brief) and time EVERY line on the real voice before any draft (10 Dec lesson: 5-11 drafts lost to
  pace, pauses and a masked last word).
- Inputs: the Scout section; premium-standard "Voice pace"; the channel rulebook's voice lines (V1-V4 tech, V3 Turns Out).
- Outputs: the script in the config (voice text and pinned `voice.at`), the "SCRIPT" section in the review file with each line's measured
  seconds and words/s from the Voice check sample run, and SCRIPT: CLEAR from the owner chat.
- Hand-off owed to the Art director and Motion designer: a timing table (line, start, end, its key word and the time that word is heard).
  Every visual beat is pinned to that table.
- Its fault: any PACE, pause, ENDING or "word not heard" failure on any draft; a line rewritten after the stills for pace.

## 3. Art director: the look and the measurable targets
- Job: the LOOK (ground rule 2) and the direction card with measurable targets; the style frame; composition as one poster.
- Inputs: the Scout's reference, the timing table, PK.preset for the channel, premium-standard, the channel rulebook, the learning ledger rows.
- Outputs: review/<ch>/<name>.direction.md (9 lines + Lab line 10 + ledger rows, all with numbers), review/<ch>/<name>.look.jpg (phone size,
  beside the reference), the style frame review/<ch>/<name>.style.png; LOOK: APPROVED and STYLE FRAME: APPROVED lines.
- Hand-off owed to the Motion designer: per beat, the hero, its position in % of frame, the one accent, the light direction, the palette steps,
  and the frame poster it must match.
- Its fault: a composition score under 7 found by a later stage; a colour waiver (VIBRANCY, GRADE, LOOK) that the look made necessary; a
  style frame that takes more than 2 rounds; a reel held by the client for its look.

## 4. Motion designer: the scene, alive, captions included
- Job: build the scene on the premium kit so every beat is alive (the "alive" section of its skill), and the captions are alive too.
- Inputs: the direction card, the style frame, the timing table, scripts/kit/premium.js.
- Outputs: the scene file and its config, review/<ch>/<name>.opening.jpg (0-3 s in motion), the stills and detail stills sheets,
  PK_PROBLEMS empty, OPENING: APPROVED line.
- Hand-off owed to the Sound designer: the event list (time, object, kind of move) read from window.PK_TIMELINE.
- Its fault: FLICKER, POP, DEAD, ELEMENTS, CALM, N7 fails; a move a reviewer calls too fast, jumpy or a pop; any still gap over 1.5 s; a
  caption that appears as a block or is cut; a draft spent on motion only.

## 5. Sound designer: cues and mix
- Job: place cues on the event list, layer them (premium-standard "Sound detail"), and keep every key word clear.
- Inputs: the event list, the timing table (key words and the last word), the channel's sound kit.
- Outputs: the cue block in the config and scene, the "SOUND" section in the review file (cue list with times, the protected words).
- Hand-off owed to the Gatekeeper: "SOUND: no cue within 0.3 s after the last word; no hit over a key word; N5, N14 expected readings."
- Its fault: a masked word (10 Dec tech: "written" heard as "writ."), N5, N14, SOUND, LOUD or MUTE fails, a cue off its picture event.

## 6. Gatekeeper: drafts, preflight, waivers paperwork, render dispatch check
- Job: run the checks in the right order (local checks, preflight-all, then the draft), keep the config clean across merges, collect
  waiver ASKS for the owner chat, and confirm the render gate passes locally before anyone dispatches a render.
- Inputs: the scene and config, review file, scripts/preflight-all.mjs, scripts/draft.mjs, scripts/review-gate.mjs.
- Outputs: DRAFT: PASS and PREFLIGHT-ALL: PASS lines with one fingerprint, the draft.md, a "GATE: READY TO RENDER <fingerprint>" line.
- Hand-off owed to the Critic and the Producer: the draft run id, the fingerprint, the config path, waivers asked (never written).
- Its fault: a draft lost to something a local check could catch (a merge that brought back a removed line, TEXT-CLEAR found after the
  draft); a render refused by the gate; a stale fingerprint.

## 7. Critic: independent review
- Job: judge the DRAFT (one consolidated fix list, ground rule 5), then confirm the FINAL MP4 against the card's numbers, frame by frame.
- Inputs: the draft and final MP4 frames, the direction card, the LOCKED list, design/archive/critic.md, the client's favourite reel for its channel.
- Outputs: "DRAFT REVIEW: FIX|PASS" and "CRITIC: READY" (or NOT READY) in the review file, with PREMIUM and COMPOSITION scores.
- Hand-off owed to the Producer: verdict, scores, the one thing the client is most likely to react to.
- Its fault: a READY reel the client holds or criticises for a point the questions cover; a fix found in round 3 that was visible in round 1.

## 8. Producer: the owner chat
- Job: the client, the schedule, money, waivers, renders, the scorecard and the daily loop. Talks in Done / In progress / Need from you.
- Inputs: design/open-items.md, the scorecard, every stage's hand-off line.
- Outputs: open-items kept true, waivers written (or refused), render dispatch after the Gatekeeper's line, the evening scorecard line.
- Its fault: a skip or a hold the client did not approve (open-items 15); a render dispatched before "GATE: READY TO RENDER"; a waiver that
  breaks a ground rule; spend past an estimate without asking; a client message that has logs or check names; a stage started without its
  hand-off.

## Hand-off lines (each stage writes one, in the review file, before the next starts)
`SCOUT: DONE <date>` · `SCRIPT: TIMED <date> <words> words, <span> s, <overall> w/s` · `LOOK: APPROVED` and `STYLE FRAME: APPROVED` ·
`OPENING: APPROVED` · `SOUND: PLACED <date> <cues> cues, protected: <words>` · `GATE: READY TO RENDER <fingerprint>` · `CRITIC: READY`.
A stage that starts without the previous line is a Producer fault.

## Style packs, the ear and the label ledger (KIT session, 12 Dec 2026)
A reel is judged in three layers (design/packs/README.md): the style-neutral core (checked mostly by script), ONE style pack per layer (measured targets from a reference study; only ref-42 exists, Ref 43 is dropped), and the client's Good / Not yet as the label, logged beside the grader's grade in design/studio/label-ledger.md. The Art director picks the pack and writes the `Pack:` line (stage 3); the builder runs the studio-ear skill (scripts/qa/ear.py) on every draft before the grader (stage 6) and the client hears only the 3-4 flagged clips; new references follow design/packs/intake.md. The ear and the pack check are report-only until Mon 21 Dec 2026 (open-items 47). The ear cannot hear: it reads meters.

### Weekly instruction in the studio daily brief (add to the daily brief text; the scheduled task itself is not edited here)
Once a week (Sunday evening run): (1) add one row per client Good / Not yet of the week to design/studio/label-ledger.md, beside the grade given before it and the verdict on any ear flag the client heard; (2) report the AGREE share and the largest disagreement in the weekly message (Done / In progress / Need from you); (3) write a pattern of 3 or more rows as a line in design/studio/miss-log.md; (4) change no rule from fewer than 10 rows.

