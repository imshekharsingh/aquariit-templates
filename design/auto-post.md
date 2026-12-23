# Studio auto-post (Tech, Turns Out, storytelling; never web)

Client, 23 Dec 2026 15:29 IST: "I'll also give you permission to upload so that it becomes a learning ground for you and to flag anything before we
allow upload for web as well." This replaces "nothing posts by itself" for **Tech (@techin20sec), Turns Out (@itturns.out) and the storytelling channel
only**. **Web (@webin20sec) and every web trial stay manual**: the client posts them from the app. Web is refused in four places: src/worker.js
(AUTO_NEVER), .github/workflows/ig-publish.yml (guard step, and the web token is never given to an auto run), scripts/ig-publish.mjs (AUTO=1) and
scripts/check.mjs (design/auto-post.json may never arm web).

## What has to be true for a reel to post itself
1. It is listed in `armed` in design/auto-post.json: `{ "reel", "ch", "postOn", "postAt", "dry": "<run id> <date> OK ...", "by" }`.
2. Its channel is `"on": true` there (studio switch) AND not switched off in the app (Today > "The studio posts these itself").
3. It is not held in the app (Hold button on its row).
4. captions.json: same channel, postOn and postAt, hidden false, a caption.
5. Its review file review/<ch>/<reel>.md passes, written by a reviewer who did not build it: the last `LEARNING PASS: YES (reviewer: <who>, not the builder; <date time IST>; <reason>)`
   line (a later `LEARNING PASS: NO` withdraws it), or the usual last `CRITIC: READY` plus last `BAR: HOLDS`. A score alone never passes. (Learning pass
   mark agreed with the Tech, Turns Out and storytelling threads, 23 Dec.)
6. The video is in the store at v/<reel>.mp4 (cover c/<reel>-cover.jpg optional).
7. It is not marked posted, no post of it is running, and it has not used its 2 tries.
8. Instagram does not already show it: same first line in the last 36 h = marked Posted, nothing sent; any other post on that account in the last 90 min =
   stop and report (no double post when the client posted by hand with edited words).
`npm run check` checks 1, 4, 5 and the dry run for every armed line from yesterday on; ig-publish.mjs checks them again on main at post time.

## Timeline of one post
- Slot - 60 min: the Worker's 2-minute cron looks at it. Anything that would stop it (hidden, no video, time changed, two in a slot) = one push
  "won't post by itself: <reason>" so the client can post by hand.
- Slot: the cron claims the post (one ig_publish row per reel = the lock) and starts ig-publish.yml (auto=1) with the GitHub key in the Worker.
- ig-publish: gate again -> not already on Instagram -> container -> processed -> publish once -> **live check** (the post must show on the account) ->
  app marked Posted ("Posted by the studio") + push "posted ✓" with the link. Any failure = push with the plain reason at once.
- A job silent for 30 min is marked failed (push); a retry starts 10 min after a failure, at most 2 tries, and always checks Instagram first.
- The window closes 45 min after the slot; a reel that has not gone by then stays for the client to post by hand.
- The app's own Instagram watch (posted-watch) still marks posts made by hand.

## How to arm a reel (studio)
1. Builder: release it (captions.json unhidden with postOn/postAt, MP4 in v/), review line in place.
2. Token check once per channel: dispatch ig-publish.yml `reel=showreel-check channel=<ch> auto=1 dry=check` -> "CHECK OK: ... can publish".
3. Dry run: ig-publish.yml `reel=<reel> channel=<ch> auto=1 dry=1` -> "DRY RUN OK ... NOTHING WAS PUBLISHED" (Instagram downloads and processes the
   real video; the container is never published and expires in 24 h).
4. Add the armed line with that run id; set the channel `"on": true`; push (pipeline merges and deploys).
5. Tell the client in plain words what will post, where and when, and how to stop it (Hold in the app).
6. After the slot: read the run, check the post on the account, write a line in design/auto-post-log.md.

## Off switches
- Everything: set the channel `"on": false` in design/auto-post.json (deploys in a few minutes), or remove the armed line.
- Client, any time: the channel button in the app (Tech: on/off), or Hold on one reel. Both are read by the Worker at the slot.

## Storytelling channel
Slot ready, switched off: channel key `story`, token secret `INSTAGRAM_TOKEN_4` (and the stored copy slot 4). When the account exists: add the account
handle in design/auto-post.json, the token secret, run the token check, then arm reels as above.
