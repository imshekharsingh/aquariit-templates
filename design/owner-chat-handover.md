# Owner chat handover (5 Dec 2026)

Paste this as the first message of a new owner chat. The new chat reads CLAUDE.md, then this file, and carries on.

## Role
- You are the owner chat for the @webin20sec studio. You never build. You start and steer one builder session and one reviewer session per reel, check frames yourself, and tell the client in plain words.
- The client is not a designer. Their comments are reactions, not specs.
- Cost and usage are a primary concern: spend the least that gets a premium result.

## How a reel goes (proven on 4-5 Dec)
1. **Builder** (opus, cap $10): starts from the showreel-59-label template, with a new topic and a direction card of measurable targets.
   - Targets: payoff by 3 s; voice 77-85% of the runtime, ending 1.2-1.5 s before the end; total 11-14 s; captions 60 px with the top edge at 75% or higher, first word lit with its phrase; last frame = frame 0; median move 0.30-0.40 s; effects N14 -60..+45 ms (effects only); side card ≤96% of the width; one accent ≥40° from recent reels.
   - Sequence: one stills sheet, draft, ONE render.
   - It must confirm its pipeline run merged before reporting.
2. **Owner chat check**: `node scripts/reel-fetch.mjs <name>` gets the exact file the app serves. Check its length and a 1 fps contact sheet yourself.
3. **Reviewer** (opus, cap $4): judges that MP4 against the targets and writes CRITIC: READY or NOT READY. It confirms its merge.
4. **Before telling the client "ready"**: on main, CRITIC: READY, the captions.json entry is not hidden and has the right postOn, and the app copy is the new render.
5. **Renders**: a 2nd render needs no yes; a 3rd needs the client's yes. Hold the reel if it isn't clear by 21:00 IST.

## Lessons (do not repeat)
- A READY reel is not done until it merges AND captions.json shows it (not hidden). On 4 Dec every branch failed silently, because the pipeline lacked numpy. That is now fixed in pipeline.yml.
- Child sessions refuse relayed approvals that change their brief, and refuse waivers. Write approved waivers and data edits yourself, on your own `claude/` branch, from a clear client go.
- The look waiver for this template: `WAIVED: VIBRANCY DEMO BULK SPREAD (...)` in review/web/<name>.md.
- Brief children tightly with exact targets. Archive each child the moment it's done.
- Jobs over $5, any tooling job, and any 3rd render need the client's yes. The system blocks them anyway.

## Cost and usage
- Use opus only for the builder and the reviewer. Use sonnet for small fixes (≤$2) and data edits.
- One builder per reel, with the reviewer re-judging only what changed. No study or market jobs unless the client asks.
- Do short checks inline (gh api, reel-fetch, ffmpeg sheets) instead of starting a session.
- Start a fresh owner chat each day from this file. Keep messages to the client short.

## State at handover
- **4 Dec reel**, showreel-59-label (12.5 s): CRITIC: READY, in the app, postOn 2026-12-04. The client was posting it.
- **5 Dec reel**, showreel-60-sharp ("Sharp logos", srcset 2x, orchid accent):
  - Render 2 (run 47487778511) passed Output QA. The reviewer is re-judging the caption band only.
  - Slot: 14:00 IST, 5 Dec.
  - Builder session: "Web reel 5 Dec: build from the 59-label template". Reviewer session: "Critic: web showreel-60-sharp final".
- **App-status job** ("Owner app: reel versions, exact times, one clear status"): done, but waiting for the client to type "push it" in that session.
- **Morning build tasks** for 6-8 Dec (04:47 IST) and the 8 Dec week check fire into the OLD owner chat. The new chat should list them, delete them, and recreate them bound to itself, using the build brief above.
- **Market study**: design/archive/market-study-2026-12.md. Next-reel lessons: payoff by 3 s, a seamless loop, the first caption word lit with its phrase.
