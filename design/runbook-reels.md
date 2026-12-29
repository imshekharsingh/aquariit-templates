# Reel runbook: the app, how a reel is made, rendered, checked and scheduled

Moved from CLAUDE.md on 14 Nov 2026 (owner: slim CLAUDE.md). CLAUDE.md keeps the principles; this file has the detail.
Channel briefs: web design/archive/rules-web.md, tech design/archive/rules-tech.md ("Channel brief"), Turns Out design/channel3.md ("Channel brief").

## The app
- https://templates.aquariit.com/, an installed PWA behind a sign-in (templates/index.html, templates/sw.js; APIs in src/worker.js and
  src/journey.js). Renovated on 23 Nov 2026 (owner, 22 Nov: "clean, and I can see where my primary focus lies"; mockups approved 23 Nov).
- Three tabs: **Today | Growth | Inbox** (bottom bar on phones, side rail on desktop; the last one used is remembered). The gear (top right)
  opens Settings: notifications, GitHub minutes, "All reels and channel profiles", Sign out. Nothing else lives in a menu.
- **Live studio board** (owner, 24 Nov 2026; top of Today): a ring "N of 3 ready" and one card per channel's reel of today: latest frame, six stage dots
  (Researching, Topic picked, Building, Stills check, Making the video, Machine checks, Second look), then Ready to post / Posted, a % bar, the model working
  now and one live line ("Rendering 62%"). Tap a card to open its stage list. Motion is under 0.4 s; reduce motion = fades only.
  **A step that cannot go on (task 13, 27 Nov 2026):** `node scripts/stage.mjs <channel> failed --step building --line "why, plain words"` the moment it
  stops (no repo access, a failed stills sheet); the board then shows Fix with that reason on that exact step. The board also marks a step stalled on
  its own: the video over 60 min, the second look 45 min after the checks with no verdict, a build step with no stage call for 2 h.
  Sessions and workflows report with `node scripts/stage.mjs <reel|web|tech|c3> <stage> [--model fable] [--line "text"] [--pct n] [--thumb frame.jpg]`
  (stages: researching, topic, building, stills, video, checking, ready, skipped, posted, failed; use the channel until the reel has a name; `--pct` is the progress
  inside the current stage; a thumb is a small JPEG under 200 KB). Call it at every stage change, one plain line, no stage jargon. It goes to
  POST /api/stage (Worker, D1 `studio_stage`), authenticated by the header X-Stage-Key = secret STAGE_KEY (workflows) or Authorization: Bearer <STAGE_KEY or REELS_READ_KEY> (sessions: the session environment holds ONE network secret per host, so it sends Authorization: Bearer; GitHub + Worker secrets; never written to a file; scripts/qa/stage-test.mjs). The render % and the final Ready / Posted still come from
  /api/journey. A failed stage call never blocks work. **Who posts which stage (26 Nov 2026):** the builder (building, video with pct, checking, ready), the stills check session (stills), the critic (checking, then ready); a session that posts none leaves the board saying nothing. **Fix button (26 Nov 2026):** a red board row shows Fix; it sends the failure line (reel, step, why) to /api/feedback with `priority: true` and shows "Sent to the studio". `node scripts/asks.mjs feedback` prints PRIORITY items first; the daily run and owner chat handle them before anything else. **Freeze diagnosis (26 Nov 2026):** /api/journey carries `builtAt`, `buildMs`, `age`, `warn` (swallowed GitHub / subrequest failures) and, while the last build failed, `error {note, at, n}`; the answer is stored in D1 `journey_answer`, not the data centre's cache.
- **References flow** (owner, 24 Nov 2026; Inbox, Ideas and references): upload up to 1 GB (over 50 MB goes up in 64 MB parts, R2 multipart through the Worker: /api/refs/mp/start, /<id>/part, /complete, /abort; the app shows "Up to 1 GB", asks before a file over 100 MB, refuses one over 1 GB). Each reference shows Claude's report, its stills and a checklist; every line has Keep / Skip / Ask (Ask opens a short thread, Claude answers it). Close deletes the video from R2 the same day and keeps the report text, the stills and the checklist. Claude runs: `refs` prints REFCHECK (Keep / Skip) and REFASK (open questions) lines; `refs-done` takes `"checklist": [short lines]`, `"stills": [JPEG paths or base64, 8 at most, 200 KB each]` and `"replies": [{"item": n, "text": "..."}]` besides state and note (the report). Endpoints /api/refs/<id>/report, /check, /thread, /close, /still/<n>; scripts/qa/refs-test.mjs.
- **Today** answers "what needs me" and "where is today's reel": Needs you (the open questions from Owner answers `add`, with their buttons,
  then every reel ready to post due by the end of today: Copy post text, Save video, I posted it), Today's reels and Tomorrow (one row per
  channel, one status in plain words), "All reels and posted", the daily report line (`auditShow`, from /api/cards) and when it updated.
  The Today badge counts questions plus reels ready to post.
- Status words (templates/index.html `status()`, from the seven stages of GET /api/journey): Planned, Building, Making the video n%,
  Checking, Fixing (+ the reason in one line), Not ready yet (amber, the second look's first sentence, More/Less for the rest),
  Ready to post (green), Posted. No stage jargon on screen (Checks / Critic / Output QA / PR numbers); the reel page's "How it was made"
  list uses Planned, Built, Video, Machine checks, Second look, Ready to post, Posted (`plain()`).
- A decision for the owner ("post as is or one more try", "approve a preview") is an Owner answers `add` question: it shows at the top of
  Today with Yes / No (or Done / a reply). There is no separate decision API.
- Each reel has its own page (tap any row; post reminders `/#reel=<name>` open it too): step bar Planned, Made, Checked, Ready, Posted,
  the status and reason, the video, Copy post text / Save video / I posted it (Undo for a day), the post text, sources, How it was made.
- **All reels** (from Today or Settings): the old per-channel list (channel tabs, profile card, Up next / Later / Posted with each post's
  numbers). Hide a reel with `"hidden": true` under its name in templates/showreels/captions.json.
- **Growth**: All shows the three channels on one screen (followers, change this week, 30-day line, typical reach / seconds watched /
  saves of the last 7 reels); Web / Tech / Turns Out show that channel's charts, "What each reel did" and "What works" (/api/perf, inline SVG).
- **Queue and stills (owner, 6 Dec 2026: "more than one reel for each account but I cannot get to those easily").** Today shows, top to bottom: Stills to check (one row per sheet; a tap opens the reel page), Needs you (questions plus every reel ready to post today, as rows), Queue (every reel from /api/journey grouped Not posted yet / Today / Tomorrow / later days; every reel its own row, so two reels on one channel and day both show) and the live board ("Being made today"). A reel page has Previous / Next (and a sideways swipe) through the Queue order, and its stills sheet (review/<ch>/<name>.stills.jpg via /api/stills/img) below the video, kept after the render. (16 Dec 2026: these buttons and the Stills to check list are removed; the client reacts on the look board and the draft. History:) **Looks good / Change this** under the sheet sent a Feedback item `STILLS <name>: Looks good. Keep going.` or `STILLS <name>: Change this: <note>`. **Channel blocks (owner chat, 11 Dec 2026):** at the very top of Today: Web (@webin20sec), Tech (@techin20sec), Turns Out (@itturns.out); one row per reel from today on (date and day, title, a step line Idea, Script, Look, Build, Draft, Render, Review, Posted: done ticked, current lit; under it the client's latest Draft reaction and the owner chat's grade when there is one). A tap opens the reel page. Steps come from what exists (journey stages, review verdict, draft upload, reaction, grade, posted); before a draft exists a builder sets the step by hand with ONE command: `node scripts/reel-stage.mjs <reel> <idea|script|look|build>` (writes `stage` in captions.json; `none` clears it; it only moves a reel forward). Test: scripts/qa/app-channels-test.mjs. **Draft video (owner chat, 11 Dec 2026):** the client cannot judge motion from stills, so the Draft workflow's FULL-SIZE 1080x1920 MP4 (real voice and sound) goes into the app after a PASS (`node scripts/draft-upload.mjs <reel> <file.mp4>`: private R2 `drafts/<reel>-d<n>.mp4`, one push of type "draft") and plays at the TOP of the reel's page with **Good / Not yet + a short note**, which send a Feedback item `DRAFT <name> #<n>: Good` or `DRAFT <name> #<n>: Not yet: <note>`. From then on the stills sheet stays lower on the page without buttons and the Today list shows the draft (Draft #n, watch 10 seconds) instead of the sheet. What the builder and reviewer do with the reaction: .claude/skills/studio-draft-check/SKILL.md and design/archive/draft-check.md. Test: scripts/qa/app-draft-test.mjs. **Look board and 5 s clip (client, 16 Dec 2026, every channel, before any draft):** `node scripts/look-board.mjs board|clip|status` puts an A/B/C board and then the silent clip at the top of the reel's page (private R2 `looks/`, push type "look"); Today shows them in the wait bar, "Looks for you" and on the Look step. Feedback texts `LOOK <name> #<n>: B` / `LOOK <name> #<n>: None: <note>` / `CLIP <name> #<n>.<m>: Good|Not yet: <note>`, read back by GET /api/looks. Rules: design/archive/storyboard-first.md rule 6. Test: scripts/qa/app-look-test.mjs. They are reactions, never a gate (CLAUDE.md: the builder checks its own stills and keeps going): a builder reads its reel's STILLS lines with the rest of Feedback first, applies a Change this in its next Draft if the render has not started, else reports it to the owner chat for the fix-or-hold call. The Today badge counts questions, sheets without a reaction to their newest commit and reels ready to post today. Test: scripts/qa/app-queue-test.mjs.
- **Inbox** (owner, 24 Nov 2026: "too many items, add a clear message what I need to check"): the top line says "You have N things to check" (Today shows the same). (24 Nov 2026: Inbox = Ready to post reels plus Claude's replies only; every preview is needsOwner false, npm run check fails otherwise.) Older rule, no longer used: previews with `"needsOwner": true` (templates/showreels/previews.json, Like / Reject stored as Feedback), each headed by its one-line `ask`, and unread replies. **Every preview entry must carry `needsOwner` (true/false) and `ask`** (npm run check fails otherwise). Set needsOwner true only when the owner has to listen or look and the critic has already said READY (or the owner asked); a study record, a critic-decided item or a rebuild that is not READY is false and goes to the Studio log (collapsed, bottom of Inbox, 30 days). A needsOwner ask is one plain line that ends with the tap: "Listen: does the voice sound natural now? Like or Reject". A decision for the owner ("one more render?") is an Owner answers ask with a plain question ending "Yes / No". When unsure, log rather than Inbox. Other Inbox parts: Claude's replies (Mark read, Next;
  /api/feedback/<id>/read), Message Claude (D1 owner_feedback, /api/feedback; read first by every run) (each item shows its flag: Received, Reviewed by Fable or Opus, In progress, Done with an action report and proof (an image or a check name), Closed; the owner can Close it, which removes it from the app, or Reopen it with a note; POST /api/feedback/<id>/flag, /close, /reopen; owner 24 Nov 2026), Ideas and references (/api/refs,
  private R2 refs/), Daily reports (/api/cards). The Inbox badge counts unread replies, previews to answer and reports.
- Look: ink and paper, amber = needs you, green = ready; channel colours only as 8 px dots; type 28 / 16 / 14.5 / 12; cards 14 px radius,
  hairline borders; follows the phone's light or dark setting. Bump VERSION in templates/sw.js when the page changes.
- Journey data: GitHub is read with the optional Worker secret GH_READ_TOKEN (read-only Actions + Contents; cached a minute in the Worker;
  Today asks again every minute only while a reel renders). Without it, finished steps still show from R2, D1 and the review files.
  Runs name their reel through run-name ("Showreel · <config>", "Tech reel · <slug>", "Output QA · <config>"); Output QA prints one
  `::error title=Output QA::<CHECK>: ...` line per failing check, which becomes the Fixing reason. Keep both when editing those workflows.

## Post now (owner, 24 Nov 2026)
- Every Ready-to-post reel (critic READY, not hidden, not posted) has a big green **Post now** on its card and its page. Tap, a sheet shows the post text and the account, confirm, then live status: Uploading, Processing, Publishing, Posted (link to the post) or Failed (plain reason, Try again). Nothing ever posts by itself.
- Flow: the Worker `POST /api/post {reel}` locks the reel (D1 `ig_publish`; a Posted reel or a running one is refused; a run silent for 30 min counts as dead) and dispatches `.github/workflows/ig-publish.yml` with secret **GH_DISPATCH_TOKEN** (fine-grained, Actions write on this repo only; GitHub secret synced to the Worker by pipeline.yml, like STAGE_KEY). `scripts/ig-publish.mjs` signs in like the collector, asks `POST /api/post/sign` for 1-hour signed links to the MP4 and cover (`/pub/<exp>/<sig>/<file>`, one file each), checks the account's last posts for the same first caption line (never twice), creates the REELS container (`video_url`, `caption` = the app's Copy post text, `cover_url`, `share_to_feed`), polls `status_code` until FINISHED, publishes, and reports each stage to `POST /api/post/status`; "posted" also marks the reel Posted (same as I posted it).
- Tokens (GitHub secrets only): web INSTAGRAM_TOKEN, tech INSTAGRAM_TOKEN_2, Turns Out INSTAGRAM_TOKEN_3 (as ig-collect; the refreshed copy kept on the site is tried first). They need the permission `instagram_business_content_publish` besides the read one; without it the app says "The Instagram token for @x can't post yet: add the content publish permission and paste a new token."
- Owner override (owner, 3 Dec 2026): a line `OWNER OVERRIDE: post render <n> (<date>)` in review/<channel>/<name>.md makes that reel show as Ready to post (and Post now work) with a small "Owner override" label, even without CRITIC: READY, and even while the reel is hidden. The video must exist; a failed machine check does not block it. Only the owner decides it: no script or session writes that line on its own, and it is never added to a reel the owner already posted by hand. The reel must be on the board (posting day within 3 days). Test: `scripts/qa/override-test.mjs`.
- Tests: `scripts/qa/post-now-test.mjs` (mock GitHub, R2 and Instagram; nothing is posted for real). Without GH_DISPATCH_TOKEN the button says Post now is not switched on.

## Making a web reel
- Every new @webin20sec reel starts from the gold reel (`node scripts/starter.mjs web <slug>`; `node scripts/explainer/newweb.mjs <slug>` does the same by default since 28 Nov 2026, task 17: the gold reel fills the whole frame). The old template (`newweb.mjs <slug> --classic "Hook?" "Sentence." ...`) squeezes the picture and fails Output QA SPREAD; it was: `node scripts/explainer/newweb.mjs <slug> "Hook?" "Sentence." ...` and the shared motion kit
  scripts/explainer/kitmotion.js (camera rig with drift and named moves, declared transitions, springs, text and secondary motion, cues, and
  the slow-mo "details" pieces: live easing curve, time scale, spec chip, part bar). `newweb.mjs <slug> --details N` makes a compilation of
  N small UI motions with a recap grid (owner, 8 Nov 2026). Premium motion by default, not hand-built per reel (owner, 7 Nov 2026).
  A kit change: `node scripts/channel3/kit-inline.mjs <scene>`.
- Screens and small UI changes (owner yes 29 Nov 2026, ref lab): web and 2.5D tech builds use `KREF.liveScreen` (a prompt that types, rows that fill in, a ticking badge, a button that turns to a check; every change fades 4+ frames) for any screen on show, and `KREF.tick(t)` (one line, a high tick) for every small UI change (chip, row, toggle, pip). How to use: header of scripts/explainer/kitref.js; test scene scripts/previews/kit-ref-live.html.
- Look and render budget: design/archive/rules-web.md ("Channel brief").
- One seekable scene per reel, `scripts/explainer/<slug>.html` exposing `window.seek(t)` (every frame a pure function of t, seeded randomness
  only), plus `scripts/explainer/<slug>.json` (name `showreel-NN-<slug>`, dur, fps 60, cover time, caption, 6+ keywords, exactly 5 hashtags).
- Tech reels: techreel/ (techreel/README.md, design/archive/rules-tech.md). Turns Out: scripts/channel3/ (design/channel3.md).

## Render
- Always on GitHub (Actions, "Showreel" workflow, config = the json). Never render whole videos in the session.
- The MP4, cover and contact sheet go to the PRIVATE Cloudflare R2 bucket "aquarii-reels" (owner, 3 Nov 2026: the repo is public, so nothing
  goes to the GitHub releases, which stay empty; scripts/r2.sh, Worker binding REELS, only the signed-in app serves it). The Showreels page
  lists them. The contact sheet is also the run's "review" artifact for 2 days (scripts/reel-status.mjs reads it).
- Versions and status (owner, 4 Dec 2026): every full render of a name is the next version (c/versions/<name>.json in R2, scripts/showreel/versions.mjs;
  a replaced MP4 stays playable at v/ver/<name>-v<N>.mp4 for 1 day; what the store keeps and for how long: top of scripts/store-cleanup.mjs). The app shows "v3 · 5 Dec, 06:40 IST", plays the newest and lists older ones
  as replaced. Each reel has ONE status with its next action (src/journey.js reelState): Checks failed — being fixed (top 3 reasons), Checks
  running, Waiting for review, Ready to post at 14:00 IST, Held — not posting (not clear by 21:00 IST), Posted. The public issue is
  "Showreel rendered: <name> vN (checks pending)", retitled "(checks passed)" or "(checks failed)" when Output QA and the owner checks finish;
  name and status only, never "ready". The reviewer writes `CRITIC: READY (vN)` (design/archive/critic.md).
- Cover (owner, 23 Nov 2026: an automatic cover caught "7 GB" mid-count): give each reel a designed cover in its captions.json entry, `"cover": {"t": seconds, "lines": ["one or two lines"], "accent": 1}` (or a finished 1080x1920 picture made from the reel's own scene, `"cover": {"image": "scripts/cover/art/<reel>.jpg"}`, for a scene whose subject sits where the band goes; keep title and subject inside y 420-1500); pick a frame where the hook number or word is complete, never mid-count. The render builds it (scripts/cover.mjs; no "cover" = the old automatic frame); for a reel already in the app: Actions -> R2 -> cover (dst = the reel's name).
- Sound: reels carry their own sound (owner, 23 Oct: audio supports the hook): effects, bed and hook voice made in code from the scene's
  window.CUES (scripts/showreel/sound.py, on GitHub); from 24 Dec 2026 new reels set `"sound": "real"`: recorded objects, no bed, no music (BRIEF.md "Sound"); the owner may add an Instagram track under it.
- Workflows: read the workflow file first (which ref it checks out, its inputs, what it uploads). Most check out main, so a branch must be
  merged before a run can test it; never dispatch to test code that is not on the ref the workflow runs.
- After a render, one `node scripts/reel-status.mjs <config> <scratch dir>` (about 25 minutes after the dispatch) gives the run's result,
  the voice check and the contact sheet; a failed run prints the failing job's error lines.

## Post text and tips
- Post text: one block the owner copies whole, no labels: caption, a blank line, the first 6 keywords joined by " · ", a blank line, the
  5 hashtags. How to word them, and the Shorts title: design/post-words.md (25 Dec 2026).
- Reels end on the reel itself: no brand card, sign-off or call to action in the video (owner, 21 Oct). Captions may invite a save or a send.
- **Comment question, every channel (client, 17 Dec 2026; owner: each nightly builder writes it, the critic checks it):** every caption carries ONE easy question the viewer can answer in a word, tied to the moment in the reel ("Has a page ever jumped right as you tapped?"), as the line just before the send/save line. Never "DM us", "follow for more" or a claimed viewer ask. The end card may show the same question as quiet on-screen text (no voice line, no brand card): the only exception to the 21 Oct no-call-to-action rule, designed into the end card from the storyboard, never patched on after a draft. Client and brand contact lives in the profile bio and contact button, not in reels.
- Every @webin20sec reel config carries a "tip" block (title, why, code, demo, source, reel link once posted) with its live demo in
  scripts/tips/demos.mjs: it becomes an entry on the public page /tips/ (scripts/build-tips.mjs; npm run check fails if the page is stale).
  /tips/ is the only public path (src/worker.js PUBLIC): static, no data, no API calls.

## Scheduling
- Same for every channel (owner, 2 Nov 2026): each reel (scripts/explainer, scripts/channel3, techreel/topics as `showreel-tech-<slug>`)
  gets a templates/showreels/captions.json entry with "channel" (web / tech / c3), "postOn" (the IST day it should go out, chosen when it is
  made), "postAt" (the exact IST slot, HH:MM: 13:00 for every channel; the app's "Up next" shows it and a push reminder goes out 10 minutes
  before, so a new slot needs its cron in wrangler.jsonc; the only reminder cron is 12:50 IST) and "concept", in the push that makes it;
  npm run check fails without it.
- **Slots (owner plan, 24 Nov 2026): every new captions.json entry takes its "postAt" from design/slots.json (tech 15:00, Turns Out 17:00, web 19:00 IST); one config file, reviewed weekly from the numbers (web 19:00 is a one-week test, review 2 Dec). The app and the Worker use the same file for any reel without a postAt. Reminders and nudges: see "Notifications" below.**
- One reel a day per channel (owner, 8 Nov 2026; the 13:00 slot is now replaced by the file above). Learn-then-build (owner, 5 Nov 2026): every reel is built the day it
  posts (or the evening before at most), from the latest numbers and its channel's rulebook. No reels ahead. Before building, a run reads
  captions.json and never builds a second reel for a channel and slot that already has one.
- Topics for each channel and day are planned a week ahead in design/topics.md (spare-usage night); runs take theirs from it, and swap it for
  a better one when the rulebook says so.

## Notifications (owner plan, 24 Nov 2026; built 25 Nov)
- One plan (task 6, 27 Nov 2026): design/notify-policy.json holds every push's time and words; src/notify.js and the Worker read it (tested by scripts/qa/notify-test.mjs).
  The Worker cron `*/2 * * * *` runs it. Regular: "ready" 2 min BEFORE the slot (tap opens the reel with Post now), one nudge 15 min after if not posted, 20:30 IST one last call,
  "Posted ✓" with the link and the plain reason on a failure (sent when Post now reports back), 08:00 IST one morning summary. A reel the second look has not cleared gets no "ready" push.
  Slot tests: a channel listed in design/slots.json "tests" (from/until) gets "Slot test day N of M" on ready, the nudge at 10 min, a "late" push at 30 min, and a "logged" push
  when posted (on time = within 30 min); after "until" it is back on the regular plan by itself. The weekly review reads the test days from D1 reel_uploaded.at against the slot.
  Settings shows "Today's plan" in words (GET /api/push/plan).
- Settings (gear) > "What to be told about": one switch per type (GET/PUT /api/push/prefs, D1 push_prefs; all on until switched off). Every send has a key in D1 notif_log, so a reel
  never gets more than 1 nudge and 1 last call. The old "10 minutes before" reminder is gone; the 12:50 cron stays only so old 13:00 entries pass `npm run check`.

## AI label (owner plan, 24 Nov 2026; Instagram and YouTube split, 27 Dec)
- **Instagram ("AI info"), rule: scripts/ai-label.mjs.** Its help page (help.instagram.com/761121959519495) asks for a label on photorealistic video and on realistic-sounding audio, and gives a reel with a realistic AI voiceover as an example. Until 29 Dec 2026 only the channels with our computer voice had it by default; that day Instagram said a One Last Thing film (story-6-button) "can't be recommended to non-followers because it needs an AI label". So now every reel and picture post on every channel gets it.
- **Per reel:** `"igAiLabel": false` in captions.json leaves it off, only for a film that is clearly a drawing and has no voice, and it needs `"igAiLabelWhy"` (npm run check). Realistic 3D always keeps the label.
- **Switch:** design/auto-post.json `"instagram_ai_label"`, with IG_AI_LABEL in templates/index.html in the same push. Off = nothing changes on real posts; only a dry run sends the label. It changes no approval: the video, cover and caption stay the same.
- It is sent with the upload (`is_ai_generated`, Meta changelog 22 Jun 2026). Instagram's API can't change it on a post that is already up. If Instagram refuses it, nothing is posted.
- **YouTube:** `"aiLabel": true|false` (required on every reel) goes to YouTube as `containsSyntheticMedia`: true when a scene could pass as real footage. `"aiLabel": true` turns on Instagram's label too, switch or not.

## Weekly scorecard (owner plan, 24 Nov 2026; built 25 Nov)
- Growth > All channels opens with "This week": one card per channel, the last 7 days against the 7 before: reach per reel, watched on average (% of the reel), saves per 1,000 reached, new followers, the critic's average score and changes kept or dropped. Anything missing says "not measured yet".
- Reach, watch, saves and followers come from the nightly collect (/api/perf). **Critic score**: the critic writes `PREMIUM a / b / c` (0-10 each) in the review file's critic line; /api/journey averages the numbers (src/journey.js) and the app averages the week's reels. **Kept or dropped**: when an experiment's 24 h / 72 h verdict is decided, put `"verdict": "keep"` or `"drop"` inside that reel's captions.json `"experiment"` object (the daily run does this at the verdict step; design/runbook-daily.md does not mention it yet).

## Plain words on every screen (owner plan, 24 Nov 2026; built 25 Nov)
- No screen shows a code or jargon (ALARM, ESCALATE, OQA, run numbers, PR numbers, rule or item ids, secret names). Text that comes from the server, the review files or the daily report goes through `pw()` in templates/index.html (the PW list; add a line there when new jargon appears); the daily report line says "on target" or "below target".
- scripts/qa/plain-words-test.mjs (in `npm run check`) fails if the page's own text has a code or `pw()` lets one through. Writers (builders, critics, the audit) should still write plainly: the filter is a net, not a licence.
- The one place that still names a secret is the access-key fix line (Settings alert), because the owner needs the exact name to update it.

## Archiving
- A reel marked uploaded leaves the main list at once for its channel's compact "Posted" list (cover, title, posted date, its numbers once
  the collector has them; no video) (owner, 1 Nov 2026).
- Files under v/ (MP4, review/contact-sheet PNG) go 15 days after upload (owner, 3 Nov 2026), a finished film only once it has posted (scripts/store-cleanup.mjs, 26 Dec 2026; an R2 rule drops what is left at 30 days, and the app warns at 22). Never upload a film again just to keep it: that cancels his approval; caption/post
  text, sources, cover (c/), config json, scene code and numbers stay.
- Replaced code moves to attic/ in the change that replaces it. `attic/` holds retired tooling; nothing in it runs or deploys; don't build on it.
- The app's GitHub minutes meter comes from the same workflow; set the repo variable ACTIONS_MINUTES_ALLOWANCE for Pro (3000).

## Stages of a reel (4 Dec 2026; replaces the 3-gate rule of 2 Dec)
One builder per reel works from the gold template (scripts/starter.mjs) and owns it to the verdict. The bar is design/archive/premium-standard.md (numbers) and design/archive/owner-bar.md.
1. **Direction card with measurable targets** (design/archive/direction.md): topic, full voice script, shot list, Lab line 10, targets from the premium standard. The builder (or the owner chat) writes "GO: <owner chat|builder>, <date>" in it; the client is not asked about taste.
2. **One stills sheet, checked by the builder**: key frames side by side with gold (`python3 scripts/qa/side-by-side.py`) against the card's targets; the builder writes "STILLS CHECK: APPROVED (<session>, <date>): ..." (scripts accept any session). No separate stills-approval session.
3. **Draft** (Actions -> Draft): a fast whole-reel pass with the real voice; fix every FAIL (N14 only reports on the draft); commit its draft.md. First, always, the LOCAL DRAFT (see "Turnaround" below).
4. **ONE render**, then **Output QA**, then the **reviewer** (independent session) judges the final MP4 against the card's targets, watching motion frame by frame; the owner chat checks the frames itself before telling the client anything is ready.
5. **Posted check, right after the slot** (client, 19 Dec 2026: "It had been posted for a while now, is no one checking on this?"; Skydive sat posted 3.5 h unnoticed). The client posts every reel himself and never has to say so. Once the reel has his Good, the builder schedules a wake-up for about 30 minutes after its post slot (send_later), then runs `bash scripts/posted-check.sh` (starts the read-only post check and prints its lines; `--last` only reads the newest one). "POSTED <ch>: <reel> at HH:MM IST (marked)" = done: update the review file and memory, tell the thread in one line, resolve it. "NOT POSTED ... (overdue)": check again an hour later (twice at most), then leave it to the 19:00 round-up; never ask the client whether he posted. The app's own timer also reads Instagram every 15-30 min while anything due today, the trial included, is unmarked (design/runbook-daily.md "Post check"), so a post is marked within half an hour even when no session is awake.
A second render only for a defect the draft could not show (name it in the review file); a 3rd needs the client's yes with a cost estimate. The review file keeps one line per stage (review/TEMPLATE.md).

### Turnaround (client, 18 Dec 2026: "only if we get same result or better"; from the Sat 19 Dec 11:00 builds)
- **Local draft before every Draft dispatch.** `node scripts/draft-local.mjs <reel> --write`, then commit the `LOCAL DRAFT: PASS <fingerprint>` line it puts in the review file and dispatch the Draft. It gets the VOICE PACK for the config's voice-hash (narration, Kokoro word times, the recogniser's words: from out/voice/, the last Draft run of the reel, which prints its pack in the log, else a voice-only Draft run, ~4-6 min, dispatched and waited for), then runs preflight-all with that voice and `draft.mjs --local` (the reel drawn at 540x960, the size every draft check reads, 30 fps, 3 parallel parts; same mixer, Output QA, LAB N5/N14, N4, LOOKKIT, MOTION, TEXT FIT). About 3-5 min. scripts/local-gate.mjs (the Draft workflow's first step) refuses reels posting from 20 Dec without a matching PASS. A script change costs one voice-only run, not a failed 16-min Draft. Proof on 18 Dec: design/archive/turnaround-proof.md. `LOCAL DRAFT: WAIVED <fingerprint> (who, why)` only when the local step itself cannot run.
- **Every draft goes to the app as soon as it exists** (client, 19 Dec 2026: "Why do I see this at last stage in app for today?"). The first cloud Draft that passes goes to the app right away with `look-board.yml cmd=draft arg="<reel> <run id> <n>"` (after its full-size record, ground rules 12) and its grade (r2.yml action grade), even under 40 with the reason; every later draft the same way. Chat previews and local drafts are not a substitute: the app shows the reel from its first draft on.
- **Finish draft.** When a draft is the likely last one (every client note applied and locked, the reviewer wrote CLIENT NOTES n of n hold and CRITIC: READY on the fixed quick draft, whose cloud DRAFT: PASS matches), dispatch the **Showreel** workflow with `finish=yes` instead of showing the quick draft. The render gate (scripts/review-gate.mjs --finish) skips only the wait for the client's Good; Output QA, the owner checks, R2 (v/<name>.mp4, where posting reads) and the issue run as on any render. The run also uploads a "draft" artifact and prints full-size frames: `node scripts/qa/fullsize.mjs from-log <run id>`, look, note, commit, then `look-board.yml cmd=draft arg="<reel> <render run id> <n>"`. The client's Good on it is the post: write item 13 and unhide, no second render. A Not yet goes back to quick drafts (the finish render is spent once).
- **N14 level** (18 Dec): from STEMS_FROM (posts from 20 Dec) the mixer measures what the effects add (scripts/showreel/ceiling.py, "N14 STEMS:" in sound.log) and the lab's N14 reads it. The full-mix number read the voice (glass-door: +8.7 dB with every effect removed) and made the ceiling push effects 10 dB under their designed level.

### Hero UI from the kit, fixed faults stay fixed (client, 20 Dec 2026: hero UI "like an unformatted document"; "I passed 10th grade and now I'm back to nursery")
Real parts (K14, 21 Dec 2026): keyboard, status bar, the fault effect and source / chip pills come from scripts/kit/parts.js (PP.keyboard, PP.status, PP.fault, PP.pin), never hand-drawn; ui-clean's FRAME codes fail ghost copies, text on text and half-faded hero text (design/archive/fixed-faults.md F19-F22). New web reels start from the bar reel (node scripts/starter.mjs web <slug>).
- Build every hero UI piece (card, address bar, title, label, input, button, phone, text lines) from scripts/kit/ui.js (K12): the pu-* classes and
  PU.stack, never hand-set font, size, weight, border or padding. New scenes start from `node scripts/starter.mjs`; copy the last reel's choreography
  if useful, never its hero CSS.
- `node scripts/qa/ui-clean.mjs <scene>` before the look board and before every draft; draft-local runs it and writes the UI CLEAN line. Posts from
  22 Dec: a FAIL fails LOCAL DRAFT and draft-grade refuses 40+. Each code maps to a fault in design/archive/fixed-faults.md.
- A fix you had to make in your scene's own CSS: add it to the kit or the starter, or add a ledger line + probe in design/archive/fixed-faults.md, the same day.
- Full-size look (ground rules 12): put the hero card beside the colour-study proof page (sample B) at the same size before sending.

### App verdicts reach the builder by themselves (client, 20 Dec 2026: "I already gave Good on this but it's still not captured. Why are we missing these?")
**Standing inboxes (26 Dec 2026):** a reel marked Not fit is commented on its channel's pull request (`inbox/web`, `tech`, `c3`, `story`, `toggle`) and on `inbox/app`. The thread that makes the channel's reels subscribes to its channel's one; the Studio app thread to `inbox/app` (Not fit, answered asks, red cards). One thread can listen to a pull request, so when a channel moves to another thread, that thread subscribes on its first day. `node scripts/app-inbox.mjs open <name>` prints the number.
- A Good tapped at 00:24 IST on the Turns Out Sun 20 draft reached its builder only at 08:20, when the client complained. Polling on a timer stops when the builder's session goes quiet, so it is no longer the way answers arrive.
- **Every answer the client taps in the app (draft Good / Not yet, look pick, clip answer) is commented, within a minute or two, on the reel's INBOX pull request** (branch `inbox/<reel>`, a draft PR that is never merged). The Worker starts `.github/workflows/app-verdict.yml` on each tap; `scripts/app-inbox.mjs` writes the comment.
- **Builder rule: when you send a look board, clip or draft (`look-board.yml` cmd=board|clip|draft), its job summary prints `INBOX PR #<n>`. Subscribe to that PR at once with `subscribe_pr_activity`, then end your turn.** The comment wakes you; act on it as the client's own answer (a Good on a finish draft posts that file; a Good on a quick draft starts the finish render; a Not yet carries its note). `cmd=status` stays the way to re-read the full state.
- When the reel is posted, held or dropped: `gh api -X POST repos/<owner>/<repo>/actions/workflows/app-verdict.yml/dispatches -f ref=main -f 'inputs[cmd]=close' -f 'inputs[reel]=<reel>'` (a daily sweep closes inboxes untouched for 4 days).
- **The key (20 Dec 2026):** the Worker needs the GitHub secret `GH_WAKE_TOKEN` (fine-grained, this repo only, Actions: read and write; the pipeline publishes it to the Worker) to start app-verdict.yml. Without it no answer is passed on (the Signpad Good of 20 Dec was missed this way), and the Studio app card shows "wake-key" as needing the client. **Until an App verdict run with cmd=verdict has appeared in the Actions list, every builder waiting on the client ALSO runs look-board.yml cmd=status every 15 minutes (send_later), as before.**
- A reel with no inbox gets its answers on the open GitHub issue labelled `app-verdicts`; the coordinator and the morning audit read it and hand each answer to the reel's thread.

### New owner checks (owner, 2 Dec 2026: "new checks start as WARN for 3 reels, then FAIL")
Eight automatic checks came from the tracker's NOTHING rows (design/archive/owner-inputs-web.md N1-N14). Each prints WARN for the first 3 web reels that post on or after
2026-12-03 and FAIL from the 4th (`modeFor` in scripts/story-gate.mjs counts them from captions.json; other channels stay WARN until their own start). A WARN is
fixed or explained in the review file; it is never ignored. Exceptions that FAIL at once on web: N7 and N14.
- STORY gate, scripts/story-gate.mjs, read by scripts/review-gate.mjs before the render: N1 full plain sentences, N2 "GO: owner, <date>" in the direction card, N10 banned looks (scene scan), N11 "REVIEWER STILLS: SIGNED <session> <date>" and "REVIEWER DRAFT: SIGNED <session> <date>" in the review file.
- DRAFT gate, in the Draft workflow's check list: N4 key word 180+ px (scripts/qa/keyword-size.mjs, from the scene DOM), N5 ticks, N7 move length, N14 sound timing and level (OWNERCHECK lines of scripts/qa/lab-lines.py). The Showreel workflow re-runs the lab on the final MP4 and fails the run on an OWNERCHECK FAIL.
- Reviewer questions Q53-Q58 in design/archive/critic.md cover the six rules no script can judge (props, colour pairing, pronunciation, false claims, whole-frame plan, HIGH upgrades in the fix).
Thresholds for N4, N5, N7 and N14 come from two reels (tabwiggle and viewport); after the 3 WARN reels the owner chat re-tunes them from the real numbers before they FAIL.

### Every check and question, with its earliest gate
A check or question can only fail a reel at the gate where the evidence first exists; the final run repeats all of them.
| gate | Output QA checks (scripts/qa/output-qa.py) | reviewer questions (design/archive/critic.md) |
|---|---|---|
| story | LICENCE, REUSE (facts, sources); direction-card and Lab line 10 text; Owner bar; N1, N2 | F6, F3 (as a plan), 0, 0b, Q44 (card), Q56, Q57 (plan) |
| stills | N10, N11 (stills line); LOOK, HUE, GRADE, COLOUR, BLACKBG, VIBRANCY, SPREAD, EDGES, STRAY, HERO, FOCUS, SPLIT, BULK, SHEEN, GLOW, COVER, DEMO, FILL | F1-F5, F7 (stills at 0, 0.5, 1, 2, 3 s), Q1, Q2, Q11, Q12, Q18, Q23, Q28, Q30, Q42, Q43, Q47, Q52, Q53, Q54, Q57 (match), Premium (cleanliness, premium) |
| draft | N4, N5, N7, N14, N11 (draft line); FLICKER, CALM, DEAD, VARIETY, ELEMENTS, PACE, ENDING, NUMBERS, SYNC, SOUND (SOUND DETAIL), LOUD, MUTE; lab-lines: still gap, ticks, sound timing | Q3, Q4, Q5, Q6, Q7, Q32, Q37, Q44 (STOP, REWATCH), Q45, Q55, Premium (animation), Ambition pass |
| final | all of the above again on the real MP4; encode checks (size, duration, audio present) | the verdict: CRITIC: READY, UPGRADES, ENHANCE (Q29), Q58 |
Tech-only and Turns Out-only questions (Q13-Q17, Q19, Q21, Q25-Q27, Q33-Q36, Q38-Q41, Q46, Q48-Q51, D1-D4, guess Q8-Q10, Q15, Q22, Q24) keep the gate of their kind: look questions at stills, motion and sound at draft.

## Mandatory Gate (owner, 7 Nov 2026)
design/archive/mandatory.md: 13 items with a pass condition each, plus the FLOW items 14-17 (no undeclared cuts, no dead runs, continuity 85%+, at
most one declared strobe) (AUTO = a script prints it, REVIEW = the builder checks the stills and writes the evidence), plus the daily musts
(audit card, rulebook update, one craft improvement per channel logged in design/archive/craft-log.md). Applies to every reel on every channel,
every day: nothing is rendered or called ready until every item passes; a failing reel is fixed or its topic swapped. Each reel has
review/<channel>/<name>.md (from review/TEMPLATE.md, "N. item: PASS: evidence", the AUTO lines pasted); npm run check and the Showreel /
Tech reel workflows refuse a reel without it (scripts/review-gate.mjs).

## Verify the output, not the input (owner, 8 Nov 2026)
Claude is the critic. Every check measures what the viewer gets: the rendered MP4, its frames at phone size and its audio (levels, what is
audible), never only the scene code, cue lists or counts. Before calling any reel ready, read design/archive/owner-feedback.md line by line against
the finished output, and add a line there the same day whenever the owner catches something. When a new rule or check is added, ask "would
this have caught the owner's last complaint on the final video?" If not, it isn't done. Critics, the Improvement lab and every quality
review fetch the real render with `node scripts/reel-fetch.mjs <reel-name>` (read-only reel key; see "Independent critic" below) and judge
its frames and audio, not frames rebuilt from the scene.

## Output QA (owner, 12 Nov 2026: every owner complaint is a GitHub check)
Every issue the owner reports becomes an automated Output QA check (scripts/qa/) the same day, run on GitHub on the final MP4; a reel whose
Output QA fails is NOT READY. scripts/qa/output-qa.py runs by itself at the end of every Showreel and Tech reel render (and by hand:
Actions -> "Output QA", config + R2 key, no re-render): one "OQA <CHECK>: PASS|FAIL" line per check with its numbers and the owner-feedback
line it guards; any FAIL fails the run and posts "NOT READY" on the reel's issue (scripts/qa/notify.sh). Configs declare what the frames
cannot tell: "qa": {"guess"} (Turns Out guess reels; new25d.mjs --guess writes it), "mute" (web before/after), "edges_ok" (a world built
full-bleed on purpose). Web CALM, HUE, SPLIT and SPREAD can be read before the render on the scene's own frames: `node scripts/qa/frames.mjs <config> <dir>`
then `python3 scripts/qa/look.py <config> <dir>` (same functions); the new reel's demo hue goes into scripts/qa/demo-hues.json in its push.

## Independent critic (owner, 12 Nov 2026): nobody approves their own reel
A reel is ready only when a DIFFERENT session, the critic, has watched it as a
viewer. **The builder starts that critic the moment the final render passes Output QA (owner, 24 Nov 2026): create_session, tag critic, model claude-opus-5-5, prompt = reel name + this section. The Studio probe (design/probe.md; it replaced the 11:17 "Reel critic" task on 26 Nov 2026) is only a fallback for reels with no verdict. The critic decides: READY goes to "Ready to post"; NOT READY: the critic writes the exact fix and the reel is fixed and posted the same day (no skip days, owner 25 Nov 2026); the fix is render 3 and the owner chat asks the owner to approve it with its cost. The owner is never asked about taste (no preview yes/no).** The critic and written "CRITIC: READY" in its review file (item 20). The critic:
- fetches the final render and judges that (23 Nov 2026): `node scripts/reel-fetch.mjs <reel-name>` downloads the final MP4, cover and json from the app into reel-files/ (git-ignored; never commit or upload them); then `ffmpeg -i reel-files/<name>.mp4 -vf "fps=4,scale=390:-2" reel-files/f-%04d.png` gives frames at phone size every 0.25 s (look closely around every cut), and listen to the audio (`ffmpeg -i reel-files/<name>.mp4 -af ebur128 -f null -` for levels, then the words against the voice script). If reel-fetch says "read key not set up yet", fall back to the scene stills and say so in the review.
  Scene stills every 1 s (stills.mjs / qa.mjs / techreel --stills) are only for planning a fix; reads the render's voice check and sound lines;
- answers the format's own questions in design/archive/critic.md (e.g. guess: is the answer hidden until the reveal? web: is the before/after obvious
  on mute? tech: is every setting path readable and correct?) plus design/archive/owner-feedback.md line by line, and "would I stop scrolling and
  watch it twice?";
- writes every problem with its time; if any is found it fixes the reel and dispatches ONE re-render (or swaps the reel for the next day's
  topic if it cannot be fixed by 12:30 IST), then writes CRITIC: READY or CRITIC: NOT READY with the reason. The owner posts only READY reels.
- Each problem the critic or the owner finds becomes a question in design/archive/critic.md the same day.

## Preflight: one render per reel, no blind runs (owner, 27 Oct 2026)
Every render, workflow run and push costs usage; a failed or repeated one is waste. Before any of them:
- FULL CHECK before render 1 (owner, 26 Nov 2026; reels posting from 27 Nov): `node scripts/preflight-all.mjs <reel name> --write` after the stills
- RENDER SIZE in the full check (13 Dec 2026; client picked "Fix 1-3 now"): preflight-all also probes web and Turns Out scenes at 1080x1920 (scripts/showreel/render-size.mjs, about 25 s) and judges with a margin (scripts/qa/render-size.py, fixtures scripts/qa/render-size-test.py): BULK near-white cores over 120 px for 0.5 s+ (render fails at 150), SPREAD over 9 % (render fails at 10 %; CI reads ~1-2 % over the preview), CARDS under 8 css px between opaque cards at any 1/30 s frame (through the landing overshoot; 20 px+ at rest is advised, reported as CARDS-REST). Run it before the FIRST draft, not only before render 1. Reel 75's render #1 BULK failure reproduces here (375 px at 7.0 s); a pair that must overlap goes in the config's "qa": {"cardsAllow": [["#a", "#b"]]}.
  and the review file are done. All local, all channels: a 360x640 10 fps preview, Output QA on it (the sound checks wait for the render), TEXT CLEAR
  every 0.25 s (every text against every other element, the subtitle pill and other text, 8 px of room; a 3D tech scene is looked at every 0.5 s),
  and a review-file lint (items filled, direction card APPROVED, PREMIUM line with three scores 7+, CRITIC lines in the exact form). It prints
  `PREFLIGHT-ALL: PASS <fingerprint>` or `PREFLIGHT-ALL: FAIL <check> <time> <what>`; --write puts the line in the review file and scripts/review-gate.mjs
  refuses render 1 without a PASS for the current config and scene. Fix every FAIL, run again; a demo that overlaps on purpose is waived in its
  config: "qa": {"textclear_ok": [[t0, t1, "why"]]}. Run time: web and Turns Out a few minutes, a 3D tech scene longer (software GPU).
- **Drafts in the app are full size (client, 11 Dec 2026):** Client, 11 Dec 2026: "Yes, always send the full size because that's important. Else I'll always report it without knowing that it's not the required fix there." Graders check FULL-SIZE 1080 stills (not only the 3 fps contact sheet) for text edges, outlines and flicker before any grade. Detail: design/archive/draft-check.md.
- DRAFT GATE after the full check, before render 1 (owner, 2 Dec 2026; web reels posting from 3 Dec, Turns Out next, tech later; scripts/draft.mjs,
  .github/workflows/draft.yml): Actions -> Draft -> the reel's config (no secret; Kokoro makes the same voice as the render). It renders the whole reel at
  1080x1920 and 30 fps (crf 18, preset medium, no blur or grain; the checks run on a 540x960 copy, the app gets the full-size file), mixes the real voice and sound to -14 LUFS, runs Output QA with OQA_DRAFT=1 and the LAB lines (report only), prints a
  PASS/FAIL list with, per check, "draft size" or "final only" (LOOK, GRADE, COLOUR, GLOW, HERO, SHEEN wait for the render; PACE, ENDING, STRAY, SYNC,
  NUMBERS, EDGES, FLICKER, DEAD, MUTE, LOUD, SOUND and the web look checks run), and writes review/web/<name>.draft.md ("DRAFT: PASS <fingerprint>").
  Fix every FAIL and run it again until it is clean (a draft takes minutes, a render costs a session), then `gh run download <run id> -n draft` into the
  reel's branch and commit the draft.md with the reel. scripts/review-gate.mjs refuses the Showreel render without a PASS for the current config and scene.
  Locally `npm run draft -- <name>` runs the same with a FAKE voice (motion checks only, "DRAFT: PARTIAL", no draft.md; the model host is blocked in sessions).
- Script, pacing, hook and every visual fix are settled first, then ONE render. Run the local preview (`--fake-vo --stills` for techreel,
  which also prints SAFE ZONE and OVERLAP; `node scripts/showreel/preflight.mjs <config>` plus `node scripts/showreel/stills.mjs <config> <out>`
  for showreels, one sheet to review) and clear all of it:
  - PREFLIGHT voice line says "fits" (and, for a web details reel, the PACE line "ok"); PRONUNCIATION shows no "check:" words (shared
    lexicon scripts/voice/say.json, every channel); no "text wider than its box";
  - stills lines: "EMPTY FRAMES: none", "TEXT FIT: all text inside its box", "STATIC STRETCH: none", "SUBJECT FILL: nn% at frame 0" at 40% or
    more (all scan every 0.5 s; a demo that overflows on purpose marks its container data-fit="free"; a deliberate hold is marked with
    window.HOLDS = [[t0, t1]]), "SAFE ZONE: ok", "OVERLAP: none", "BAND: clear", "HOOK: clear of the subject", the SUBTITLES line;
  - the four FLOW lines ("FLOW: cuts 0", "FLOW: dead runs none", "FLOW: continuity" 85%+, "FLOW: strobes" 0 or 1 declared;
    scripts/showreel/flow.mjs, also printed by channel3/qa.mjs and techreel --stills; a planned jump is declared in
    window.TRANSITIONS = [[t0, t1, 'kind']], a tech topic's "transitions") (scripts/showreel/layout.mjs; the scene marks data-subject,
    data-band, data-hook, data-subs);
  - the direction card (owner, 24 Nov 2026; design/archive/direction.md): filled before the build; the stills check (Fable) reads it against the
    stills and writes "STILLS CHECK: APPROVED (<session>, <date>): ..." or "REDO: <lines>" in it; scripts/review-gate.mjs refuses the render without APPROVED.
  - stills at every beat checked. All of it goes into the reel's review file. Re-render only for a real defect in the output.
  - Premium check (owner, 23 Nov 2026): the builder runs the same check as the critic (design/archive/critic.md "Premium check": frontend-design +
    hyperframes skills, animation, cleanliness and premium feel out of 10 with frame times) on the stills before the one render, and writes
    the PREMIUM line in the review file. Under 7 on any of them: fix before the render.
  - References (owner, 23 Nov 2026): a reference reel from the owner's Inbox is studied with the reverse-any-video skill (.claude/skills/),
    producing a pattern card in design/references.md; a series style goes through style-sampling. Patterns, tweaked for our use; never the
    piece (design/safety.md rule 1). A reel that uses a card names it in its review file.
- Rulebooks are a gate (owner, 5 Nov 2026): design/archive/rules-web.md, rules-c3.md, rules-tech.md, 5-8 hard rules each with the numbers behind
  them. Before the one render, every reel is scored rule by rule (pass / fail, one line each) in the stills review. A reel that fails a rule
  is fixed or its topic swapped. The daily audit adds, changes or drops a rule when the numbers say so (always with the number).
- Ownership (owner, 28 Oct 2026): Claude decides the topics, runs every check, renders and delivers; the owner watches and posts. The bar is
  the owner's: every reel feels premium, nothing looks broken, every spoken line is shown and finished (no half-relayed statement), and every
  reel teaches one concrete, useful thing. Claude reviews its own stills at every beat (no overlapping or clipped text, no empty frames, the
  hook fits, the cover shows the title) and checks the render's voice check and contact sheet before calling it ready. Advise the owner
  only on what Claude cannot do itself.
- External APIs and features: check the documentation, or the result of an earlier run, that the thing exists before building on it.
- Pushes: batch a change into one push; every push to a claude/ branch is merged and deployed by the pipeline. No follow-up pushes for things
  that could have been checked before the first one.
- Say the check you ran when reporting; if a check is impossible in the session, say so before acting, not after.
- Automate as we go (owner, 27 Oct 2026): any step done by hand twice becomes a script, check or workflow step in the same change that
  repeats it. The roadmap is in design/webin20sec.md, "Automation roadmap".

## The installed app stays fresh (task 19, 27 Nov 2026)
The Worker writes the deployed build (a fingerprint of index.html) into the page and answers GET /api/version with the newest one. On open and on every
resume the app compares them and reloads ONCE after a deploy (the URL then carries ?fresh=<build>, so it never loops); a list with no answer after 20 s
reloads once (?stall=1) before it shows Try again. Nothing to do in a session: a deploy reaches the installed app by itself. Test: scripts/qa/app-fresh-test.mjs.
