# Draft check (owner chat, 11 Dec 2026)

Why: the client cannot judge motion from stills, and no model here can watch video in real time or hear sound. The client's 10 seconds on the DRAFT VIDEO on a phone
is the strongest check we have. The skill that makes it a step: `.claude/skills/studio-draft-check/SKILL.md`. The reel card that keeps the context when work is
handed to a new session: `.claude/skills/studio-handover/SKILL.md`. The gate that enforces it before the render: design/client-gate.md.

## What the app does (built)
- After a Draft PASS the Draft workflow runs `node scripts/draft-upload.mjs <reel> <file.mp4>` (needs the secret STAGE_KEY in the workflow, nothing in a session: the
  network proxy adds it). The Worker stores it in the private R2 bucket as `drafts/<reel>-d<n>.mp4` (n = the next free number), serves it at `/reels/drafts/...` to the
  signed-in client only, and sends NO push yet: the push goes out with the grade, and only for "Waiting for you" (below).
- The reel's page shows the newest draft at the top with **Good** and **Not yet** (+ a note). The taps post a Feedback item:
  `DRAFT <name> #<n>: Good` or `DRAFT <name> #<n>: Not yet: <note>`. Older drafts are listed under it as "replaced".
- Under the video the app shows the owner chat's **Grade**: score out of 78 (PASS count of design/premium-bar-69.md), a gut verdict in one line, the top 3 weaknesses, and optional per-section counts. The owner chat posts it with `node scripts/draft-grade.mjs <reel> <n> --score 61/78 --verdict "..." --weak "a|b|c" --sections "Core 8/10|Layout 20/27|Sizes 14/18|Finish 12/15|Added 7/8" --gut 8/10` (R2 `drafts/<reel>-d<n>.grade.json`, no PR needed; the draft must be in the app first; run again to replace).
- **STATUS (12 Dec 2026; client: "how do I know if you re-worked a draft?").** Every draft carries one coloured label, under its video on the reel page and on the Draft step of the Today channel blocks:
  - **Waiting for you**: the owner chat graded it 8/10 or better; tap Good / Not yet. This is the only status that sends the push ("Draft <n> is waiting", switch in Settings > Notifications) and it is in "to check" on Today.
  - **Sent back by owner chat**: graded below 8/10. Shows the verdict and the weak points as the reason, and "Draft #<n+1> in progress". No push, no tap needed; it leaves the "to check" list.
  - **Replaced by draft #<n>**: an older draft.
  - **Good** / **Not yet**: after the client's tap on the newest draft.
  - (Until a grade exists the label says "Owner chat is grading it"; a grade saved before 12 Dec with no status counts as waiting.)
  The owner chat sets it with the grade: `--gut 8/10` (the gut mark out of 10; below 8 = sent back, else waiting) and optionally `--status waiting|sent-back` to override. A sent-back draft is only useful if the builder is really making the next one: tell the builder in the same message.
- The stills sheet stays lower down, without buttons once a draft exists. Today's "to check" list shows the reel with "Draft #n" until the client reacts.
- A draft that fails the Draft gate is never uploaded (the client's 10 seconds are not spent on a reel the scripts already reject).
- Drafts stay in R2 (about 2-4 MB each); nothing goes to GitHub.

## Who reads the reaction
Whoever reads the Feedback (the probe's owner chat, or a builder via `ACTION=feedback node scripts/asks.mjs`) writes it VERBATIM into the CLIENT section of
review/<ch>/<name>.md with the draft number and the date, and each Not yet note also becomes a LOCKED line (design/client-gate.md).
