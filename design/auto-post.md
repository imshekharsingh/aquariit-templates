# Studio upload: his approval releases every reel

Client, 23 Dec 2026 20:27 IST: "I look at the reel first, I give a quick feedback, and I decide the time when it needs to be uploaded. You take care
of the upload." This replaces the 15:29 IST arrangement (an `armed` list in this repo plus a studio review line). **The only release is his approval
in the app** (Approve with his day and time, kept in the app's reel_review table; any change to the video, cover or caption voids it). Every channel is
covered: web, Tech, Turns Out, the storytelling channel, re.toggle and Aquarii Technologies. Each channel also has a studio switch in design/auto-post.json:
- web: ON from 23 Dec 21:10 IST (approval path live; token check and a dry run of 91-iconwords-nov passed). Web trials are still posted by hand.
- tech: ON (coordinator, 23 Dec: his approval is the guard; a held Tech reel is simply never approved).
- c3 (Turns Out): ON.
- story (One Last Thing, @onelastthing.stories; slot 4, secret INSTAGRAM_TOKEN_4): account connected 24 Dec; ON from 24 Dec (token check and dry run OK).
- toggle (re.toggle, @re.toggle; slot 5, secret INSTAGRAM_TOKEN_5; reels named showreel-toggle-<n>-<name>): account made 24 Dec; ON from 24 Dec evening
  (client: first piece today; key check OK), Instagram and Shorts.
- re.toggle, ONE A DAY (client 29 Dec 2026 11:08 IST): "queue_at": "13:00" (1 PM since 29 Dec 12:31 IST, before that 7 PM) beside queue_gap_min in design/auto-post.json (dailyOrder in src/upload-core.js, test scripts/qa/queue-test.mjs).
  One approved piece a day at 1 PM IST; a day with an upload is used, whatever else waits. captions.json: queueNo = the studio's order, onlyOn = its own day (goes before the
  others), queueFrom = not before; an onlyOn piece with a queueFrom after queue_at is that day's planned second one (New Year, 31 Dec 11 PM). 1 PM missed: it still goes until 4 PM.
  Extras (client 29 Dec 12:03 IST): "queueExtra": true + onlyOn = the sketch films, at "queue_extra_at" (4 PM) on their day, on top of the daily piece. Not approved = empty slot. Move them all: change queue_extra_at.
- aquarii (Aquarii Technologies, @aquariitechnologies; slot 6, secret INSTAGRAM_TOKEN_6; reels named showreel-aquarii-<n>-<name>): account made 29 Dec;
  ON from 29 Dec for Instagram and Shorts (key check, YouTube check and dry run passed). Approved times, no queue.
Web trials: `"trials"` in design/auto-post.json. When true, an approved trial key (trial:YYYY-MM-DD = the daily trial, trial:YYYY-MM-DD-r = a
winner repost; reel and first line from design/trial-plan.json) is posted as an Instagram TRIAL reel (trial_params, graduation from the plan, MANUAL):
shown to non-followers, off the grid. Its lock and state are the day's ig_trial row (not the reel's own Posted mark, which may be weeks old); its tries
are counted per key. If Instagram does not accept the trial setting, the container fails and NOTHING is posted: a trial never goes out as a normal post.
A trial reel may stay hidden in captions.json. While `"trials"` is false he posts trials by hand (the app shows a Post button).

## What has to be true for the studio to upload a reel
1. The app shows his approval for it as valid (state approved; video, cover and caption unchanged since he approved).
2. Its channel's studio switch is on here AND not switched off in the app; the reel is not held in the app (Hold).
3. captions.json: same channel, hidden false, a caption. His day and time win over postOn/postAt.
4. The video is in the store at v/<reel>.mp4 (cover c/<reel>-cover.jpg optional).
5. It is not marked posted, no post of it is running, and it has not used its 2 tries.
6. Instagram does not already show it: the same first line (or the same words below an edited first line) in the last 36 h = marked Posted, nothing sent;
   older = refused (see Never twice).
The Worker checks 1-5 (autoPostPlan in src/worker.js); scripts/ig-publish.mjs (AUTO=1) reads his approval again from /api/review/<reel> at post time,
then checks 6. `npm run check` checks only the config (scripts/auto-post-gate.mjs configProblems).

## Never twice (client, 24 Dec 2026)
One reel goes up once on an account, ever, however it was approved. Code: src/post-once.js (table ig_once, POST /api/post/claim), scripts/ig-publish.mjs
steps 4 and 7, autoTwice in src/worker.js. Test: scripts/qa/post-once-test.mjs (runs the real job against a mock Instagram).
- Picture posts (client 29 Dec 2026, Aquarii Technologies; scripts/pictures.mjs, test scripts/qa/pictures-test.mjs): a row named showreel-<channel>-post-<n>-<name> with
  "pictures": <2 to 10> in captions.json goes up as one Instagram carousel, no Short, never a trial. Store: pics/<reel>.json (the ordered list) and pics/<20 hex>.jpg (named by
  their bytes; JPEG, 4:5, 1080 x 1350 or larger, up to 8 MB). His OK covers the list and the caption: a changed, added or moved picture needs a new one. The job checks every
  picture against its name before it sends anything. Into the store: `node scripts/pictures.mjs lock <reel> <folder>`,
  release the .bin, then `node scripts/pictures.mjs store <reel>` (.github/workflows/pictures.yml); a set already approved needs a new OK after that. YouTube picture posts: its API is a pilot for approved partners only (Google, 16 Nov 2026), so by hand.
- Before the upload and again right before publishing: the account's latest 50 posts, then our record. Refused if the same reel is posted, or going up,
  under any other entry, date or trial slot, or if the same video file is under another reel name. The record is one row per account and reel, so of two
  jobs in the same second one gets it.
- A reel in design/trial-plan.json never goes up as a normal post. To make it a main reel, take it out of the plan first.
- Only exception: `"kind": "winner"` in the plan (a planned repost): once per date, and not within 36 h of another upload of that reel.
- He deleted a post and asks for it again: add { key, reel, gone (the deleted post's link), before (a UTC time just before your deploy), why } to "again" in design/auto-post.json (trials only so far).
  It works once: Instagram must say the old post is gone, and only a post made before that time counts as the deleted one.
- Account or record not readable: nothing is posted; it tries again later, one push. A refusal: one push, no more tries.
- Unclear answer from Instagram: the row stays and keeps the upload's id. The next try asks Instagram about that upload, and publishes the same one if it
  did not go out. Instagram publishes one upload only once, so this cannot make a second post.

## Timeline of one post
- His time - 60 min: the Worker's 2-minute cron looks at it. Anything that would stop it (hidden, no video, a trial) = one push
  "won't post by itself: <reason>".
- His time - 10 min (24 Dec 2026): the cron claims the post (one ig_publish row per reel = the lock) and starts ig-publish.yml (auto=1) with the GitHub key in
  the Worker. The job gets the video ready on Instagram, then waits for his time ("Ready, waiting for his time") and asks the app every 30 s. A free machine
  and Instagram's processing used to make posts 1 to 6 min late.
- Nothing is published before his time, and the app is asked again inside the last claim (autoReady in src/worker.js): a Not fit, an undone approval, a hold, a
  channel switched off, a changed video, cover or caption (even if approved again), or a later time stops it. Then it counts as never started: no failed mark,
  no push, no try used, no Short; the cron starts it again when it should. Moved to an earlier time: it goes up at the next question.
- ig-publish: approval again -> not already on Instagram -> container -> processed -> publish once -> **live check** -> app marked Posted
  ("Posted by the studio") + push with the link. Any failure = push with the plain reason at once.
- A timer run cut off between its claim and GitHub's yes leaves the line "Starting (studio)"; after 4 min the next run starts the job again (no push, no try
  used). Once GitHub accepts, the line is "Started (studio)". If both jobs do run, "Never twice" lets one through.
- GitHub can accept a job and never run it (29 Dec 2026, 7 AM). No word from the job 5 min after "Started (studio)" = it is started once more (that is the second try).
  By hand: do not wait for the stuck run (it can't be cancelled); dispatch ig-publish.yml again with reel, channel and auto=1.
- Two timers (26 Dec 2026), one set of rules (src/upload-core.js) and one claim. The small one (src/uploads.js, its own Worker "aquarii-uploads", odd minutes) only
  starts uploads. The app's timer (even minutes) sends the pushes, and starts uploads only when the small one gave no sign of life for 5 min, runs dry, has
  another release, or could not get a start past GitHub (mode "failed", e.g. a bad key: it lets its claim go, uncounted). Cloudflare had cut the app's timer off for processor time. MODE in wrangler.uploads.jsonc: "dry" writes what it would start, "live" starts.
  re.toggle's queue (queueOf in src/upload-core.js) is worked out by both from the same code; the small one reads the channel's reels from upload-list/queue.json. GET /api/auto "timer" shows both signs of life and the last starts of each. Back to one timer: MODE "dry". Test: scripts/qa/uploads-test.mjs.
- A job silent for 30 min is marked failed (push); a retry starts 10 min after a failure, at most 2 tries, and always checks Instagram first.
- The app does not answer (a 503, a timeout, a database fault): never read as "not approved" or "not posted yet". The Worker's tick ends and the next one
  starts over; ig-publish asks 6 times over about a minute, then stops with nothing sent, that try is not counted, he gets one "upload delayed" push.
- Late approval (he approves after his time has passed): it goes as soon as possible. The window stays open 24 h (late_hours) after his time, or after
  his approval when that came later, so an old approval never fires days later on its own.
- The app's own Instagram watch (posted-watch) still marks posts made by hand.

## Checks the studio can run
- Token check per channel: ig-publish.yml `reel=showreel-check channel=<ch> auto=1 dry=check` -> "CHECK OK: ... can publish".
- Dry run: ig-publish.yml `reel=<reel> channel=<ch> auto=1 dry=1` -> "DRY RUN OK ... NOTHING WAS PUBLISHED" (no approval needed; Instagram processes
  the real video; the container is never published and expires in 24 h).
- After each post: read the run, look at the post on the account, write a line in design/auto-post-log.md.

## Upload watch (24 Dec 2026)
From 60 to 4 minutes before each approved reel that is all set, the Worker asks Instagram (/me, /me/content_publishing_limit) and YouTube (channels.list) whether
the saved keys still work: src/upload-watch.js, called by runCron after autoPost. Read-only; it never posts and never changes the upload path. Good: asked again
30 min later. Refused twice in a row (error 190, a 401, a missing permission, the wrong account): ONE push per site naming the channels, e.g. "Instagram access
stopped: Web, Tech". No answer, a limit or a server error is not a refusal and sends nothing.
- When he reports the push: run the token check above for each channel first (the uploader also tries the GitHub secret). Ask him for a new token only if it fails.
- By hand: upload-watch.yml mode=now (every channel's real keys) or mode=test (made-up keys must be refused and must make one alert per site; nothing is sent).

## When something fails, a thread is woken (client, 27 Dec 2026)
.github/workflows/studio-alert.yml starts by itself when "Instagram publish", "YouTube Short" or "Template pipeline" finishes, so it works while the app is broken. A failed
upload, a Short that did not go up, a failed release or the same reel twice on an account = one comment on the standing pull request inbox/uploads. The uploads thread
subscribes to it (`node scripts/app-inbox.mjs open uploads` prints it). Quiet: good uploads, dry runs, key checks, a branch that fails its own checks, and what the client stopped
himself. The same alert is written once in two hours. Rules: scripts/studio-alert.mjs. Test: scripts/qa/studio-alert-test.mjs.
- Missed reels: every 10 minutes the app's timer looks for an approved reel 6 to 26 minutes past its time with nothing uploading it (LATE), or one whose approval lapsed within
  the hour before its time (LAPSED), and starts the same workflow (src/upload-late.js).
- Try it: ig-publish.yml reel=showreel-alert-test channel=tech auto=1 dry=1. It fails on purpose, posts nothing, and the comment says TEST.
- Not covered: all of Cloudflare down. Then no timer runs, and only the upload jobs already started can tell.

## Releases and uploads stay apart (27 Dec 2026)
The pipeline waits by itself before it merges, from 13 min before to 5 min after an approved upload, so nobody has to hold a release back (scripts/release-gate.mjs;
"[release now]" in the commit message skips the wait). A release without its database or video store is refused. Right after a release the app is asked for its approvals and upload list; if
it cannot answer, the previous version is put back and the run goes red, which wakes the uploads thread. Measured 23-27 Dec: 436 releases, 3 during a real upload, no harm.

## Off switches
- Studio: set the channel `"on": false` in design/auto-post.json (deploys in a few minutes).
- Client, any time: the channel button in the app, or Hold on one reel. Both are read by the Worker at his time.

## Turning web on (when the coordinator confirms)
1. Approval store live on main, a Turns Out reel posted through his approval end to end.
2. Token check `channel=web` (dry=check) and one web dry run.
3. Set web `"on": true`, push, write a log line, tell him web is now uploaded by the studio and how to stop it.

## When Instagram refuses a channel's key
Making or adding an Instagram account, a password change or a security reset can end EVERY channel's key at once (23 and 24 Dec, error 190). An approved
reel then waits: tried again about every 10 min for up to 24 h, never counted as a failed try, one push asking for the key, and it goes up once when the
new key is in. New key: same GitHub secret, then ig-publish.yml auto=1 dry=check for that channel, then ig-collect.yml post_check=true (the app stores it).

## Storytelling channel (One Last Thing)
Channel key `story`, @onelastthing.stories, slot 4, secret `INSTAGRAM_TOKEN_4`. Before it is switched on: token check, a dry run of its first reel, that
reel's approval row in the app. Every token must open its own channel's account (ig-publish compares the username), or nothing is posted.

## Without an OK: new re.toggle films (client, 29 Dec 2026 23:31 IST)
**OFF since 1 Jan 2027, 18:20 IST (client: "Yes, it needs to get my approval."). re.toggle films wait for his approval like every other channel. Mark nothing; the rest of this section is history.**
After the re.toggle audit, new films there may go up without his approval ("skip approval and post it but make sure you have put right efforts in it"). re.toggle only; every other channel, and every film already made, still needs his OK.
- design/no-ok.json: `on` (false until the audit is done), `films_from` (when the audit was done, ISO time) and one line per film. A line is written only after the coordinator has passed that exact film: `node scripts/no-ok.mjs mark <reel> <film time> <cover time> "<words>"` (the two times are the "STORED:" lines of the run that showed the film: `private-view.mjs frames`).
- The line counts only for a new re.toggle film (not numbers 1 to 39, 42 or 43, which were in the app before, and not 46 Sparrows, which always waits for his OK), stored after `films_from`, whose film, cover, caption and hashtags are still the ones in its signature. Change one = it waits for his OK, or a new look and a new line.
- The coordinator looks at the pictures and cannot hear, so the app and the record say "pictures checked by the studio, sound not listened to". The app says "Posts at 11 AM, no OK needed", at least an hour before it can start. Not fit, a hold or pausing re.toggle stops it, also with the job already running. Once he has answered a film himself, only his answer counts; taking it back leaves it waiting for his OK.
- It is not written down as his approval. Order and times are the queue's. Code: src/no-ok.js, read in one place (reviewRows). Test: scripts/qa/no-ok-test.mjs. To end it: `"on": false`.

## The studio sets the time (client, 31 Dec 2026: "You decide the time", "I still approve, but everything from upload time to the quality ... you decide")
His OK is for the film; design/slot-times.json says when it goes up. Moving the time or the day keeps his OK. It never makes one: no OK for exactly these files = no upload, whatever the time says. A changed film, cover, caption or hashtag still needs a new OK.
- **One film:** `node scripts/slot-times.mjs move <reel | trial:<day>[-r]> <day> <HH:MM> "<who and why>"`, then a release (90 minutes before at the latest). Its stand-in moves along; a trial keeps its day. A re.toggle film gets its `queueFrom`.
- **A time per date:** "days" in the same file, per channel. Whatever main film goes up that day takes that day's time, a stand-in too. Films planned on such a day must carry that time in captions.json: `npm run check` says so, `node scripts/slot-times.mjs days` writes it. A film moved by hand is the exception.
- A time he saves himself after that was live wins. The film's page says "The studio moved the time. You had approved it for ...". His stored answer isn't touched.
- Upload-time test, Sat 2 to Fri 15 Jan 2027 (re.toggle to Sat 16): web 2 PM and Tech 8:30 PM one day, the other way round the next; re.toggle 1 PM and 7 AM. Afterwards take "days" out or set the winner. An 8:30 PM upload that fails is tried again 10 minutes later, so the same evening; releases wait for it like for every upload.
- Code: src/slot-times.js, read in one place (reviewRows). Test: scripts/qa/slot-times-test.mjs.

## The evening reserve (client, 31 Dec 2026: "Nothing should go empty. I'm okay with late upload as well")
At 9:30 PM IST a channel where nothing went up that day, and nothing approved is still on its way, puts up the first film of its list in design/slot-times.json `reserve.channels` that has his OK. One film, tried until 11 PM.
- **It never replaces an OK.** Passed over: no OK, Not fit, a changed film / cover / caption, held, hidden, ever posted (by the studio or by hand), one of a stand-in pair, or planned for a day of its own.
- **To put a film in reserve:** he has approved it; in captions.json set `postOn` and `postAt` to null and take `standsInFor` off (his OK stays); add it to the list. **To use it for a day instead:** take it off the list first; a listed film never goes at its old approved time.
- A trial doesn't count as the day's film. A film approved after the reserve went up is not uploaded that day (a warning says: give it a new day). An upload that failed today counts as tried: the reserve stays out, because it may have reached Instagram.
- re.toggle isn't in it (its queue takes the next film). The app names the approved ones under Calendar, channel, "In reserve".
- Code: reservePlan in src/upload-core.js, asked by both timers. Test: scripts/qa/reserve-test.mjs.

## The queue: re.toggle (client, 27 Dec 2026 20:44 IST)
**Since 30 Dec 2026: up to five a day (client, 29 Dec 23:45 IST "Upto 5 a day", 23:48 at the times where posts on this channel have worked).** design/auto-post.json `queue_slots` (7, 9 and 11 AM, 1 and 5 PM IST) and `queue_day_max` (5). Each time takes the next approved piece, `queueNo` first, then the order of his approvals; nothing approved by then = that time stays empty and nothing is caught up later. A dated piece (`onlyOn` + `queueFrom`) keeps its day and clock time and counts towards the five: the sketch films at 4 PM leave 5 PM empty, New year goes at 11 PM. A failed upload is tried again within 20 minutes, after that the piece takes the next time. Code: slotOrder in src/upload-core.js. Take `queue_slots` out for the older rule below.
A channel with `queue_gap_min` in design/auto-post.json has no clock times. The next approved piece goes up that many minutes (120) after the channel's last upload, day or night. Nothing approved = nothing goes up, and it carries on with his next yes.
- src/worker.js `queueOf` works out each approved piece's time and gives it to `listApprovals`, `reviewOf` and GET /api/review, so the timer, the last question before publishing, the 24-hour window and the app agree. The stored approvals are never changed.
- **A stand-in (28 Dec):** to offer a better reel for a slot whose reel he already approved, put `"standsInFor": "<the new reel>"` on the approved one and give the new one the same `postOn`. The new one goes once he approves it for that day; not approved, sent back, held or changed = the approved one goes as approved. Never both (standIns in src/upload-core.js, also asked right before publishing). Skipped = no alert. Afterwards take the field off and give the reel that stayed behind a new day.
- **A stand-in for a web trial (29 Dec):** the same for the 1 PM trial. Put the approved trial in one list of design/trial-plan.json (`queue`) and the new one in the other (`reposts`, `"kind": "experiment"`), same `day`, and `"standsIn": true` on the approved one only. The approved one's key (`trial:<day>`) must stay as it was, or its approval is lost. The new one goes once he approves it; otherwise the approved one. Never both (trialStandIns in src/upload-core.js, asked by both timers and again right before publishing). Test: scripts/qa/trial-stand-in-test.mjs.
- Order: first approved, first out. captions.json `onlyOn` = that day only, and first on it; `queueFrom` ("YYYY-MM-DD HH:MM") = not before.
- The two hours count from the last real upload: a post, one he posted by hand, one running now, or the last try of a piece that failed twice (it may have reached Instagram).
- Back to approved times: remove `queue_gap_min`. Test: scripts/qa/queue-test.mjs.
