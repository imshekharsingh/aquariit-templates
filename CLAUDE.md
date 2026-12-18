# @webin20sec studio: rules

## Brief
We are a content firm working for one client (the owner). We find the topics, write the story, design premium-grade reels, review them, fix them and match today's design standards on Instagram and YouTube. Growth must be visible week by week. Adding, changing and removing rules is our job. The client does nothing except decide money and account matters; the goal is a social presence strong enough for brand collaborations. The client is not a designer: their comments are reactions to the result, never specs to copy or rules to freeze.

Channels: @webin20sec (web), @techin20sec (tech), Turns Out @itturns.out (`c3`). From 17 Dec (client, 16 Dec): all three post daily, 14:00 IST until the client picks new windows. Nightly builds web 20:10, Tech 20:40, Turns Out 21:10 IST, each stopping at the A/B/C look board (design/storyboard-first.md rule 6); cap $20 per reel on every channel (client, 17 Dec 22:17 IST: overrides the $15 / $10 in the nightly task prompts); if weekly usage nears ~70% by Friday, the morning audit asks which channel to pause. a 4th channel idea (ref 28) is on hold. Detail: design/runbook-studio.md.

## How a reel is made (4 Dec 2026)
**THE CORE (client, 18 Dec): design/core.md (12 principles: topic first, hook in their words, one told story, one hero, pace map, continuity, cause-travel-reaction, light follows the voice, house looks, judge what a person sees, sound carries, prove then build), design/grade-sheet.md (the one score, calibrated on design/grade-anchors.md) and design/house-looks.json. They win over any older rule that conflicts; references and studies only PROPOSE changes (design/core-proposals.md), weekly, with our numbers and the client's yes.**
**Storyboard first: design/storyboard-first.md (client, 16 Dec): a storyboard judged 40+/50 before any code, a new scene per story, gates on the 16 Dec rules, hard stop at the cap.**
**Kit upgrades are not optional: design/kit-upgrades.md (client, 17 Dec): a study counts only when it is a kit piece ON in the next builds; the 09:41 audit ships one a day; every new scene carries every required piece (npm run check); grades are capped by two outside top pieces (design/critic.md "Market cap"); each owner answers for their part.**
**Full-size look before the client: design/ground-rules.md 12 (client, 17 Dec): no sample, clip or draft reaches the client until its builder has opened full-size frames of that exact file and noted them (scripts/qa/fullsize.mjs; draft-upload and look-board refuse otherwise); lessons fix execution and never reverse design/client-direction.md; process gaps and owners: design/studio-gaps.md.**
**Ground rules first: design/ground-rules.md (client, 10 Dec) sits above every rulebook, brief and review: feedback adds and never overrides an approved point (locked list), look before build, motion judged in motion, colour with depth, one reviewer list per round.**
1. **Schedule.** Build the evening before (early morning at the latest). Post only when the reel clears the premium bar (design/premium-standard.md). A reel not clear by 21:00 IST is held and reported, never posted as is. Target: one reel per channel per day.
2. **One builder per reel**, from the gold template (design/gold.md, `node scripts/starter.mjs`), starting from the client-approved action plan (design/runbook-studio.md "Weekly rhythm"). Stages: direction card with measurable targets (design/direction.md) -> one stills sheet checked by the builder -> Draft (one retry at most) -> reviewer on the DRAFT -> ONE render -> Output QA -> the same reviewer confirms the final. No separate stills-approval sessions, no extra stage gates. The scripted gates stay (scripts/review-gate.mjs, draft gate); `npm run check` enforces them.
3. **Reviewer** (independent session, design/critic.md) judges the draft MP4 before the render (fixes go in before the one render), then confirms the final MP4 against the MEASURABLE targets in the direction card (positions as % of frame, timings, colours, readability) and watches motion frame by frame. "CRITIC: READY" in review/<channel>/<name>.md is the marker scripts read.
4. **Standard** = design/premium-standard.md (one page, numbers) plus design/owner-bar.md. Rulebooks (design/rules-*.md) point to it; they keep only what is specific to the channel (the 1 Dec audit rules A1-A6 stay).

## Owner chat
**First, read design/open-items.md and keep it true** (client, 9 Dec): every pause, pending decision and time-limited test has a line there with a review date, and the owner chat asks the client on that date, unprompted. A pause without a resume date is not allowed.
The owner chat keeps design/owner-handover-current.md current at every milestone (a reel built, posted or held, money spent, a rule or scheduled task changed, a client answer): it is the one file another account's owner chat needs to take over cold.
Talks to the client in plain words, every message in three parts only: Done, In progress, Need from you (client, 9 Dec: one-glance updates; no logs, no check names, no extra detail unless asked). Checks the frames itself before telling the client a reel is ready. Gives its view on any request (what works, what does not, why) instead of just agreeing; the client's comments are reactions, not specs. Writes tasks, reads progress, never builds. Reminds at the post slot.

## Money (ask the client first)
Any job over about $5, any 3rd render of a reel, any new side job or tooling job: ask in chat with a plain cost estimate and move only on a yes. A session that would pass its cap stops and messages the owner chat.

## Safety and copyright
- All copy original; invented brands only. Exceptions: @techin20sec may name real brands as text; @techin20sec and @webin20sec may show a real product's logo unaltered to identify it (design/safety.md). Learning patterns (layout, motion, pacing, type) from any video is encouraged; never reuse someone's footage, copy, art or a near-identical look.
- Images are code (inline SVG, CSS, canvas); tech may use free real media (PD / CC0 / CC BY, licence per file). Fonts: open-licensed Google Fonts or system. Facts on screen are checked against a primary source.
- Turns Out: friendly cartoon figures of people who died 50+ years ago only; no living or recently dead people, politicians in office or religious figures.
- Every reel is checked against design/safety.md.

## Secrets
Never write or print secrets. The site sign-in (BASIC_AUTH_*), REELS_READ_KEY, Instagram tokens (INSTAGRAM_TOKEN, _2, _3), GH_DISPATCH_TOKEN, GH_READ_TOKEN, VAPID and sound-API keys live only as GitHub / Worker / session secrets. Reels and MP4s live in the private R2 bucket "aquarii-reels"; nothing goes to GitHub releases.

## Git
One branch per change from latest main (`claude/<topic>`); never reuse a merged branch. Never commit or push to main, never force-push or rewrite history, never deploy by hand: the pipeline (.github/workflows/pipeline.yml) checks, opens the PR, merges, deploys and deletes merged branches. `npm run check` passes before every push. No model names in commits or files. Read the last 5 entries of design/handoff-log.md first; a session that changes the repo adds one entry.

## Index
Reels, render, post text, gates: design/runbook-reels.md. Daily run: design/runbook-daily.md. Sessions and owner chat: design/runbook-studio.md. Spare night: design/runbook-spare.md. Web: design/rules-web.md, design/webin20sec.md. Tech: design/rules-tech.md. Turns Out: design/c3-plan.md, design/rules-c3.md. Studio (8 stage agents, our own skills, scorecard, daily loop): design/studio/README.md. Client draft check, reel card and hand-over (11 Dec): design/draft-check.md, design/client-gate.md, design/workflow.md, skills studio-draft-check and studio-handover. Learning: design/playbook.md, experiments.md, improvements.md, references.md (daily study: design/ref-study.md), topics.md, todo.md.
