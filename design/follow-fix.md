# Follow fix (web, two-week trial from Thu 24 Dec 2026)

Client said yes on 23 Dec 2026 (thread "Turn web viewers into followers"). Judge on **Tue 5 Jan 2027**.

## Why
@webin20sec gets about 1 follow per 1,000 people reached, and always has: the 31 Oct numbers reel reached ~107,000 and followers went
257 -> 374; the week to 22 Dec had 18 follows for 15,511 reached. A viral reel did not convert better, so reach alone does not grow the
channel. Viewers get no reason to follow. Instagram gives no follows per reel, so this is judged at account level.

## What every web reel carries (main reels and trials, posting from 24 Dec)
1. **Series tag** at the top from frame 0: `ONE-LINE FIX · Nº <n>` (trials: no number). Small pill above the hook, under Instagram's top bar.
2. **Follow line**: in the last ~1.6 s the tag turns into "**Follow** for a one-line fix every day". The voice keeps the send line.
   Both come from `scripts/kit/series.js`, added by `scripts/showreel/seek.mjs` to every preview, draft and render of a config with
   `"series": { "n": 92 }` (trials `"series": {}`). Nothing is hand-placed in the scene. `npm run check` requires it on visible web reels from 24 Dec.
   From Sat 2 Jan 2027 (was Wed 6 Jan; coordinator, 1 Jan: 97 was finished with this line and goes up that day) a main film may use "Follow for small details that make apps feel good." instead, in the film and in the caption (coordinator, 29 Dec 2026). The test ends with the film of Fri 1 Jan; films to Tue 5 Jan that were finished with the test line keep it.
3. **Caption**: first line stays the hook. The closing lines become
   `Follow for a one-line fix every day.` and `Tomorrow: <tomorrow's web topic in viewer words>` (the day-ahead build knows it; leave the
   Tomorrow line out if tomorrow's reel isn't finished). Keep the yes/no question last. `npm run check` requires "one-line fix" in the caption.
4. **Topic fit**: pick topics whose fix shows as one short line on screen. Long multi-step fixes don't fit the name (and did worse anyway).

## Numbers
Main web reels count on from the ~81 posts on the grid: the first main reel posting on Thu 24 Dec is **Nº 82**, then +1 per main reel posted.
Next number = the highest `series.n` in scripts/explainer/*.json + 1 (`node scripts/starter.mjs web <slug>` fills it). Thu 24 main = 82, Fri 25 main = 83.
A held reel keeps its number for when it posts. Trials carry `"series": {}` (no number). Winner reposts are old videos without the tag and keep their old
captions.json postOn, so the check skips them.

**Outside this test (30 Dec):** the web trials 163-tabbars (Fri 1 Jan), 162-tabstay (Sun 3) and 164-waits (no day since 1 Jan) end on "Follow for small motions that feel good."
They show no fault and no fix, so the one-line-fix line would be untrue on them. Leave them out when the tag is judged on Tue 5 Jan.

## Profile (the client changes it himself)
- Name field: `One-line web fixes` (searchable)
- Bio: `Why does your phone do that? 📱 The everyday web bugs, and the one line of code that fixes each. New fix daily.`
- Pins: numbers wiggle (31 Oct), tabs wiggle (24 Nov, 2,501 reach), email @ (20 Dec, 2,261 reach).

## Judge (Tue 5 Jan 2027)
Follows per 1,000 reached, account level, 7-day windows (ig-collect log: `PROBE ... follows_and_unfollows ... follows_wk`, `reach by follow_type ... total`).
Before: 1.2 (18 / 15,511, week to 22 Dec). Works: 2.0 or more. Also watch profile views a day (~5 before).
Untested idea from creator advice; if it doesn't move, take the tag off (delete "series" and this check) rather than add more.
