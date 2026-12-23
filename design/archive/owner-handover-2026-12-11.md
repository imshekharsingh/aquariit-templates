# Owner chat hand-over, 11 Dec 2026 (about 12:55 IST)

Old owner chat: session_01AYvWRiq348XQsnHwaMWPqF (archived after this hand-over). Read this file, CLAUDE.md, design/archive/ground-rules.md
(rule 0: points are never shrunk; the rules are held fixed and only built on), design/archive/premium-bar-69.md (the bar, points 1-78) and
design/open-items.md. Do not re-read old transcripts.

## Live today (11 Dec)
- **Web** showreel-65-lazy-v3: CRITIC READY (v3), captions.json hidden false, postOn 11 Dec 14:00. The client taps "Post now" (manual).
- **Turns Out** showreel-c3-last-step: HELD. A fresh critic said NOT READY (v4): the fall doesn't read, the 55 mm mark is too small,
  the floor band is dark, and the loop doesn't match frame 0. Open-items line 24: rebuild 12 Dec for the 14:00 post (critic fixes 1-6 in
  review/c3/showreel-c3-last-step.md "Critic final"), one Draft, one render. Owner ruling: a lit floor (luma 35-45) wins over LOOK's dark
  share, so a LOOK waiver is allowed if needed. HARMONY is never waived. captions.json stays hidden true; move postOn to 12 Dec in the rebuild.
- **Tech** showreel-tech-hdmi-price: builder session_01AYvWRgFV959U6ZUrRPTrim (meter $74+) is doing a HERO OBJECT pass. The client said
  "I don't find cable like HDMI ... it just lies flat". It needs a recognisable HDMI Type-A plug (trapezoid shell, pin insert, ribbed boot),
  round cables with depth, life (lift-in, yaw turns, the $4 plug turns on "certified"), plus 6 fixes from the critic: framing, the coil clear
  of the headline, the tag drop clear of the caption, tags inside the left edge, plug shells in the loop, the $4-certified link kept on screen.
  **The client said YES to render 3** (11 Dec). Dispatch only after: your full-size check of 2 stills (the 0.5 s open, the plug close-up)
  passes "would a stranger name this object?", the 3 fps sheet is scored on all 78 points, main holds the passing scene, and review-gate
  passes on main. Post later today before 21:00 IST if a fresh critic says READY; otherwise move to 12 Dec. If the object isn't a real
  HDMI plug by 18:30 IST, it moves to tomorrow.

## Asked of the client, unanswered (ask again at the next message if no reply)
1. Yes/no on the "now" changes: an idea gate (one remembered image) before any build; hero object designed first at full size beside a
   real photo; critic gives a gut verdict side by side with a great reel before any numbers; the client gives one quick reaction to each
   DRAFT video; checks run as scripts, not model loops.
2. Yes/no on fewer reels until cost per reel falls (proposal: web daily, Tech and Turns Out 3 a week).
3. Yes/no on free-licence (CC0) real photos for Tech objects instead of hand-drawn ones.

## Cost picture (real meters, 11 Dec)
- Tech builder $74+ (not posted), Turns Out $45 + $26 (held), old owner chat $121 over 2 days.
- About $90-100 per reel vs the $12-18 estimate. Most of it is re-reading long contexts: every tool step re-reads the session's whole
  history. Keep sessions short; this owner chat must stay small (wake rarely, no polling, hand over when context passes about 150k).
- Client's goal: run on the Pro plan eventually (not now). Path: short sessions per stage, sonnet/haiku for mechanical work, opus only for
  idea/design/review, fix flaky checks (TEXT CLEAR, HARMONY/FLICKER re-drafts), reusable designed objects per channel, under about $10 per reel.

## Lessons from 10-11 Dec (owner chat)
- Every check passed and the reels were still weak. Judge the OBJECT and the STORY first, at full size, then the checks.
- Score from the full reel at 3 fps (ffmpeg fps=3 tile) AND full-size key frames; a 180 px sheet hides a fake object.
- A builder must push each change on a NEW branch from latest main. Pushing to a branch the pipeline already merged conflicts (lost
  about 40 min three times on 11 Dec). Before dispatching, check that main's config/scene match the passing commit.
- Render with parts=3 (parts=1 took about 60 min).
- The app's version number comes from the R2 manifest; the CRITIC line must name the app's version (the LAST CRITIC line wins).
- The client's comments are reactions; give a view, don't just agree. Answer in Done / In progress / Need from you.
