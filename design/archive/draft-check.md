# Draft check (owner chat, 11 Dec 2026)

Why: the client cannot judge motion from stills, and no model here can watch video in real time or hear sound. The client's 10 seconds on the DRAFT VIDEO on a phone
is the strongest check we have. The skill that makes it a step: `.claude/skills/studio-draft-check/SKILL.md`. The reel card that keeps the context when work is
handed to a new session: `.claude/skills/studio-handover/SKILL.md`. The gate that enforces it before the render: design/archive/client-gate.md.

## Full size, always (client, 11 Dec 2026)
Client, 11 Dec 2026: "Yes, always send the full size because that's important. Else I'll always report it without knowing that it's not the required fix there."
- The draft video in the app is the FULL-SIZE 1080x1920 file (30 fps, libx264 crf 18, preset medium, yuv420p, no grain or blur: those belong to the final). The old 540x960 fast encode made text edges rough and thin parallel lines shimmer, so the client reported the preview, not the reel. `scripts/draft.mjs` makes the full-size file, runs its own checks on a 540x960 copy (`out/draft/<name>/check/`, never uploaded), and `scripts/draft-upload.mjs` sends only the full-size one. The app player plays that file as it is (no poster, no smaller stream). The Worker accepts up to 90 MB (Worker request limit 100 MB).
- **Graders (owner chat, reviewer) check FULL-SIZE 1080 stills of the draft, not only the 3 fps contact sheet,** for text edges, outlines and flicker, before any grade: pull frames at the key beats and at any fast move from the full-size MP4 (`ffmpeg -ss <t> -i <draft.mp4> -frames:v 1 f.png`) and look at them at 100 %. A grade given from the contact sheet alone does not count.

## What the app does (built)
- FULL-SIZE LOOK GATE (client, 17 Dec 2026, design/archive/ground-rules.md 12): `scripts/draft-upload.mjs` refuses any file without a full-size record made from that exact
  file (scripts/qa/fullsize.mjs: one frame per second + key moments at 1080 x 1920, opened by the builder, noted feel / clutter / colour / side elements / spend,
  verdict send). So the Draft workflow no longer sends a fresh draft by itself. It shoots the draft's full-size frames itself and prints them in its log
  (cloud sessions cannot download artifacts); the builder runs `node scripts/qa/fullsize.mjs from-log <run id>` (frames + sheet + record), looks, notes,
  commit `review/<ch>/<reel>.fullsize-d<n>.json` + `.jpg`, then dispatch the Look board workflow with `cmd=draft arg="<reel> <run id>"` (files_ref = the branch).
- (Before 17 Dec) After a Draft PASS the Draft workflow ran `node scripts/draft-upload.mjs <reel> <file.mp4>` (needs the secret STAGE_KEY in the workflow, nothing in a session: the
  network proxy adds it). The Worker stores it in the private R2 bucket as `drafts/<reel>-d<n>.mp4` (n = the next free number), serves it at `/reels/drafts/...` to the
  signed-in client only, and sends NO push yet: the push goes out with the grade, and only for "Waiting on you" (below).
- The reel's page shows the newest draft at the top with **Good** and **Not yet** (+ a note). The taps post a Feedback item:
  `DRAFT <name> #<n>: Good` or `DRAFT <name> #<n>: Not yet: <note>`. Older drafts are listed under it as "replaced".
- Under the video the app shows the owner chat's **Grade**: score out of 78 (PASS count of design/archive/premium-bar-69.md), a gut verdict in one line, the top 3 weaknesses, and optional per-section counts. The owner chat posts it with `node scripts/draft-grade.mjs <reel> <n> --score 61/78 --verdict "..." --weak "a|b|c" --sections "Core 8/10|Layout 20/27|Sizes 14/18|Finish 12/15|Added 7/8" --gut 8/10` (R2 `drafts/<reel>-d<n>.grade.json`, no PR needed; the draft must be in the app first; run again to replace).
- **CHECKLIST (client, 11 Dec 2026: "specific questions should be part of draft action in the app").** The owner chat writes a per-draft list of questions: `node scripts/draft-checks.mjs <reel> <n> --checks <file.json>` (also `node scripts/draft-grade.mjs <reel> <n> --checks <file.json>`). File = `[{"id":"d2-flicker","kind":"fixed","text":"CLIENT D2: fix flickers"}, {"id":"n14","kind":"yesno","text":"..."}, {"id":"popcorn","kind":"choice","text":"...","options":["Rebuild","Skip Sunday"]}, {"id":"notes","kind":"text","text":"Anything else?"}]` (max 20 items, text 300 characters; fixed = Fixed / Not fixed for each earlier client note; every item has an optional details box; text = details box only). The app shows it under the video when the draft is waiting on the client, one Send for reaction and answers. The ONE Feedback item: line 1 as above, then one line per answered item `CHECK <id>: <Fixed|Not fixed|Yes|No|option|Note> — <details>` (details left out when empty). The probe forwards the text verbatim (design/probe.md), so the builder and owner chat read the CHECK lines in it. A draft with no checks file looks as before.
- Details box (client 11 Dec: "Yes/no doesn't help me add my points"): every checklist item and every "Questions for you" ask has an always-visible details box under its buttons; the buttons only select; Send stores `<choice> — <details>` (or the details alone). Asks about a reel (`reel` in the ask) also show inside that reel's draft block.
- **STATUS (12 Dec 2026; client: "how do I know if you re-worked a draft?").** Every draft carries one coloured label, under its video on the reel page and on the Draft step of the Today channel blocks:
  - **Waiting on you**: the owner chat graded it 8/10 or better; tap Good / Not yet. This is the only status that sends the push ("Draft <n> is waiting", switch in Settings > Notifications) and it is in "to check" on Today.
  - **Sent back, draft #n+1 in progress**: graded below 8/10. Shows the verdict and the weak points as the reason, and "Draft #<n+1> in progress". No push, no tap needed; it leaves the "to check" list.
  - **Replaced by draft #<n>**: an older draft.
  - **Good** / **Not yet**: after the client's tap on the newest draft.
  - (Until a grade exists the label says "Being graded by owner chat"; a grade saved before 12 Dec with no status counts as waiting.)
  The owner chat sets it with the grade: `--gut 8/10` (the gut mark out of 10; below 8 = sent back, else waiting) and optionally `--status waiting|sent-back` to override. A sent-back draft is only useful if the builder is really making the next one: tell the builder in the same message.
- The stills sheet stays lower down, without buttons once a draft exists. Today's "to check" list shows the reel with "Draft #n" until the client reacts.
- A draft that fails the Draft gate is never uploaded (the client's 10 seconds are not spent on a reel the scripts already reject).
- Drafts stay in R2 (full size: see the measured size in design/runbook-reels.md; the cap is 90 MB); nothing goes to GitHub.

## Who reads the reaction
Whoever reads the Feedback (the probe's owner chat, or a builder via `ACTION=feedback node scripts/asks.mjs`) writes it VERBATIM into the CLIENT section of
review/<ch>/<name>.md with the draft number and the date, and each Not yet note also becomes a LOCKED line (design/archive/client-gate.md).

## The lazy-v3 anchor grade (owner chat, 11 Dec 2026; client: "start from the level of the web reel we made premium yesterday (65-lazy-v3), never from a state we already covered")
Why: the popcorn draft passed POP, DEAD and ELEMENTS and the client still said "Not yet: object is not flowing in, I see the motion missing". The owner chat grades EVERY draft against the anchor BEFORE the client sees it, so the client is never the one who finds a miss (ground rule 5).
- **Tool:** `node scripts/qa/anchor-strip.mjs <draft.mp4 | reel#n> [--keys t1,t2]`. It makes the side-by-side strip (the draft's frames beside 65-lazy-v3's at the same relative beats: frame 0, problem, cause, fix, payoff, loop), the draft's whole reel at 3 fps, the three ALIVE lines (scripts/qa/alive.py) and the yes/no checklist of design/anchor-lazy-v3.md (35 items derived from lazy-v3's review file, premium-standard F1-F11 and the bar points it passes).
- **Grade:** the owner chat answers every checklist item YES or NO on the strip and the MP4, and gives a **gut score out of 10**. **lazy-v3 = 8/10.** Any item where the draft is below lazy-v3 is a FIX (named "below lazy-v3: <id> <what>"). **Below 8/10 the draft goes back to the builder before the client sees it**; the draft goes in the app only at 8/10 or more with no NO left, or with the owner chat's written reason.
- **In the app:** `node scripts/draft-grade.mjs <reel> <n> --score 61/81 --verdict "..." --weak "a|b|c" --gut 7/10` puts "Gut 7/10 (lazy-v3 = 8/10, below: back to the builder): ..." first in the verdict under the video (the score is out of 81 from 11 Dec: points 79-81 of design/archive/premium-bar-69.md; 78 for older drafts). A grade without its strip counts for nothing (ground rule 3).
- **Alive checks (scripts/qa/alive.py, Output QA ALIVE lines, report-only for 3 reels, hard from Wed 16 Dec: open-items.md "ALIVE checks"):** HOLD LIFE (no hero core still for over 1.5 s), REACT (the picture changes within 0.3 s of each key word), ENTRANCE (info; the strict "no fade or pop" test is `PA.problems()` in the scene). Calibrated 11 Dec: the popcorn draft #1 is the known FAIL (hero core still 3.40 s), the 65-lazy-v3 final is the known PASS (1.07 s).

## Waiting on you, unmissable (12 Dec 2026, client: "I should know from the workflow itself, without tapping in")
- Top of Today: a "Waiting on you" bar lists each reel whose newest draft is Waiting on you (reel, draft #, channel; one tap opens it); with none it reads "Nothing waiting on you".
- Channel blocks: the Draft step of such a reel is amber with the words "Waiting on you". Every row reads one of: Waiting on you / Being graded by owner chat (uploaded, no grade yet) / Sent back, draft #n+1 in progress / Good / Not yet / "Draft: not yet" (no draft). Test: scripts/qa/app-draft-test.mjs. sw.js v39.
