# Studio probe (client, 11 Dec 2026: "the cheaper mix"; rewritten from the owner's 26 Nov version)

ONE cheap job: catch the client's new Feedback, above all the DRAFT reactions (`DRAFT <name> #<n>: Good` / `Not yet: <note>`, design/archive/draft-check.md), within 30-60 minutes and
tell the owner chat the client's exact words. A scheduled task starts a fresh session on `claude-haiku-5-5` at each time in **design/probe-schedule.json**; each fire reads, logs
one line and ends. About $0.09 a fire, 38 fires a day, about **$3.50 a day**.

## Times (IST; the client's choice)
- every 30 minutes from 19:00 to 09:00 (19:00, 19:30 ... 08:30), hourly from 09:00 to 19:00 (09:00 ... 18:00): 38 a day.
- Cron lines (the owner chat creates the scheduled tasks from these; `design/probe-schedule.json` "cron" holds the same three and `scripts/qa/probe-schedule-test.mjs` checks they expand to the slots):
```
CRON_TZ=Asia/Kolkata 0,30 19-23 * * *
CRON_TZ=Asia/Kolkata 0,30 0-8 * * *
CRON_TZ=Asia/Kolkata 0 9-18 * * *
```
  If the scheduler refuses `0,30` in one line (the finest step it allows), use two tasks instead that give the same 38 a day: `CRON_TZ=Asia/Kolkata 0 19-23,0-18 * * *` (every hour on the hour, 24 a day) and `CRON_TZ=Asia/Kolkata 30 19-23,0-8 * * *` (the night's half hours, 14 a day).
- The weekly tune (scripts/probe-tune.mjs) proposes nothing while the schedule says `"fixed": true`; the times change only on the client's words.

## What the probe is NOT
It never builds, renders, edits a file, pushes, merges, posts, creates scheduled tasks, judges taste, or messages the client. It reads Feedback, logs one line, and messages the owner
chat when something is new. No subagents, no polling loops beyond the one short wait for its own workflow run.
(The 26 Nov probe that read the Studio status sheet and started critics and builders is retired; scripts/studio-status.mjs and the "Studio status" workflow stay in the repo, unused by the probe. The owner chat does those jobs.)

## Why no checkout, no GitHub
Known problem (10 Dec 2026): a scheduled task that starts a fresh session per fire has no repo checkout and no session tools. Its first fire (11 Dec, 14:02 IST) also got HTTP 403 dispatching asks.yml: a fresh session has no GitHub repo attached.
It CAN reach the app (the network proxy adds the stage key for templates.aquariit.com), so the probe reads the new Feedback with ONE `curl` of `GET /api/probe-feedback` (Worker, STAGE_KEY only like /api/probe-log, read-only:
id, created, channel, text, priority of every item still "new"; no notes, no secrets; test scripts/qa/probe-feedback-test.mjs) and logs with `/api/probe-log`. The `asks.yml` dispatch route is retired for the probe.

## Tested
11 Dec 2026 (first version): dispatch route, replaced above. 11 Dec 2026 (fix): the endpoint test passes locally (401 without the key, only new and not-closed items, no notes, POST refused). Not tested from a scheduled fresh session: `send_message` and the haiku model (the owner chat's test-fire does that; the live call works only after the pipeline has deployed this change).

## The scheduled-task prompt (fresh session each fire, model claude-haiku-5-5; paste as is)
```
You are the studio probe. One fire = one cheap check of the client's new Feedback. You have NO repo checkout, NO GitHub access and may have no session tools: use only `curl` and plain shell.
Never build, edit, push, render, judge taste or message the client. No subagents. Keep every step short.

App: https://templates.aquariit.com (the network proxy adds the key; send the header X-Stage-Key: proxy-adds-it).
Owner chat session: session_01AYvWRk3RDU1x72TdjxFB4z.

1. Note the IST time (UTC+5:30) from `date -u`.
2. Read the new Feedback straight from the app (one call):
   curl -sS https://templates.aquariit.com/api/probe-feedback -H 'X-Stage-Key: proxy-adds-it'
   It answers {"items":[{"id":812,"created":"...","channel":"tech|web|c3|app|null","text":"...","priority":true|false}, ...]}: every item still "new", oldest first. `priority: true` = the app's Fix button.
   If the call fails (not HTTP 200 JSON): log "feedback read failed (HTTP <code>)" (step 4, acted false) and END; the next fire catches up.
3. Skip an id you already reported: curl -sS "https://templates.aquariit.com/api/probe-log?hours=48" -H 'X-Stage-Key: proxy-adds-it' returns rows whose keys hold "fb:<id>". (If this call fails, report everything.)
4. Log ONE line (never skip it):
   curl -sS -X POST https://templates.aquariit.com/api/probe-log -H 'Content-Type: application/json' -H 'X-Stage-Key: proxy-adds-it' -d '{"found":"<one short line>","acted":<true|false>,"what":"<what you did>","keys":["fb:<id>", ...]}'
   Nothing new (no items, or only reported ids): found "no new client feedback", acted false, END.
5. Something new: FIRST send_message to session_01AYvWRk3RDU1x72TdjxFB4z with the client's EXACT words and the item ids, one line per item, e.g.
   Probe <HH:MM> IST: new client feedback. #812 (tech) "DRAFT showreel-tech-x #2: Not yet: the number is too small". Then do step 4 with acted true, what "told the owner chat", keys the fb ids. END.
   Never paraphrase, never add advice. If you have no send_message tool, make your final reply exactly "PROBE ALERT: " followed by the same text, and log what "no send_message tool: alert in the run output".
```
After the fire the item stays "new" in the app until the owner chat marks it (`feedback-done` with flag in_progress or done); the log key keeps it from being reported twice.

## The owner chat's part (the probe never does it)
1. Create the three scheduled tasks (create_trigger, a fresh session on each fire, the cron lines and the prompt above), set the model to haiku, test-fire one (fire_trigger) and read its session: did the one `curl` of /api/probe-feedback answer 200, did it have `send_message`, did the log line land (`node scripts/probe-log.mjs list --hours 1`)? If any of those fails, fix the prompt here the same day and say so.
2. On a message from the probe: read the items (`ACTION=feedback node scripts/asks.mjs` via the "Owner answers" workflow, or the id in the message), write each DRAFT reaction VERBATIM into the CLIENT section of the reel's review file (design/archive/client-gate.md),
   tell the builder (or start one), then mark the item with feedback-done flag in_progress.
3. Cost: the day's probe cost is about $3.50; check it with the other costs every 2 hours (open-items 7). Review Wed 16 Dec (open-items 28): did the probe catch every note within its window?

## Log
One row per fire in the app's database (`/api/probe-log`): time, `found`, `acted`, `what`, `keys`. `node scripts/probe-log.mjs list --hours 24` prints them. Rows older than 45 days are dropped by the app.
