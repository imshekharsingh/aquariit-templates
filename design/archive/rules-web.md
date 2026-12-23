# @webin20sec rulebook (the gate every web reel passes before its one render)

Pruned 4 Dec 2026 (full old text in git history; removed rules listed in design/handoff-log.md). Numbers for layout, motion, colour, type and sound
live in **design/archive/premium-standard.md**; this file keeps only what is specific to web.

## FIRST: the 1 Dec 2026 audit rules (owner, 1 Dec 2026; these override any older line below)
Evidence, last 7 reels per channel: reels that kept more than half the viewers past 3 s and ran 15-19 s reached about 1,000+;
reels that lost 55%+ in the first 3 s, or ran 20-30 s, stopped at Instagram's first test (about 125).
- **A1. 17-19 s, never over 19.5 s** (owner, 5 Dec 2026: a little longer, up to 20 s; 19.5 s keeps under the 20 s line where the 1 Dec audit saw reach stop; one-week test from 6 Dec, compare reach and 3 s hold) (scripts/preflight-all.mjs LENGTH fails anything longer; tech kit reels check it by hand). Cut words, not pace.
- **A2. The answer (the fixed thing) is on screen in the first second**, next to the broken thing; no build-up before it.
- **A3. One fix per reel. No lists** (the 29 Nov five-fixes web reel, 20.8 s, reached 253 against about 1,150 usual).
- **A4. Post at 14:00 IST** (design/slots.json; all three channels).
- **A5. This week's test: the last line invites a follow for one fix a day** (follows were about 2 per 1,000 reached); judge it on follows per 1,000 after 6 reels.
- **A7. First-second checklist** (1 Dec study, design/references.md "First second (1 Dec 2026)"; the reviewer scores every reel on it, design/archive/critic.md "First-second checklist"): the problem is already happening on screen by 1 s (a number counting, something moving), a stranger can see what is wrong with the sound off, one object and 12 words or fewer at 1 s, one giant number or word (130 px or more at 1080 wide), the first spoken line names what is already visible, and the proof of the point shows by 3 s. At least 5 of 7 yes, and items 1-3 must be yes.


## Floor (lazy-v3, 10 Dec)
- **W-F. Every web reel meets premium-standard.md "Floor" F1-F11 line by line; lazy-v3 IS the floor, so web takes it as is:** terracotta #b35f48 only on the
  problem, focus blue #5d98f0 only on the fix, sand material (#e0c6a3 family) carries the light, one lit subject on the slate ground, the finish layer ON
  (web grade). The grade lifts grey material only: tinted cards and accents keep their chroma (within 10 %), so the value range (H4 0.60+) comes from the light material, not the grade.
  Every web reel carries one light-material hero (L 0.80+) so HARMONY H4 passes; the grade does not wash colour to get there (owner chat ruling, 11 Dec).

## Start from gold (design/archive/gold.md)
Every web reel starts as a copy of the gold reel: `node scripts/starter.mjs web <slug>` marks the only places to change with "CHANGE:" (broken and fixed content,
hook words, measurement, code, reaction words, voice text). Keep the rest as gold unless the review says why. `npm run check` fails while "_starter" or "CHANGE: "
remains. Fill the direction card (design/archive/direction.md) with measurable targets before the build. After the render, Output QA LOOK compares with gold and
`python3 scripts/qa/side-by-side.py reel-files/<name>.mp4` makes the sheet the reviewer views.

## Web rules (kept; each scored pass or fail, one line, in the review file)
1. **An everyday phone annoyance the viewer saw this week, as a user**, visible at a glance (layout, spacing, motion, keyboard, screen), not an invisible fix (speed, metrics).
2. **The bug is already moving in frame 0** and the fix is on screen by 8 s at the latest (A2 asks for the first second); one fix, shown as one line of code under the live picture, then the fixed picture.
3. **Hook = "Why does your X ...?" in at most 8 words**, over the broken thing; a reason to keep watching at 4, 8 and 12 s (a new reveal at each).
4. **One concrete thing to copy**, checked on MDN + BCD, on screen 3 s or more; the caption invites a save or send; end on one copyable line.
5. **Satisfying to watch, saved to reuse**: a motion or polish result is the first choice; plain layout fixes need a visual payoff.
6. **Tech terms and years are said as people say them** (scripts/voice/say.json; the preflight PRONUNCIATION line shows no "check:" words).
7. **Motion never stops and never jumps** (scripts enforce): FLOW continuity 85%+, cuts 0 (declared in window.TRANSITIONS), dead runs none; calm camera, only the broken element moves.
8. **Web look**: alternate dark and light day by day (client, 6 Dec 2026: dark - light - dark). 5 Dec dark (60-sharp), 6 Dec light (61-selectall), so 7 Dec dark, 8 Dec light, and on; the builder checks the previous web reel's look and takes the other. Dark = the black look of the top reels (KM.theme('dark')); light = the off-white page of 61-selectall. One colour world per reel with demo colours chosen (hue rule in premium-standard.md), cheap rendering only (no backdrop-filter, no live blur on big layers, no full-frame mask; about 30 GitHub minutes for 20 s).
9. **The bug happens by 0.6 s, again by 2.0 s, is named on the spot and then measured** (KM.bugs, scripts/explainer/kithook.js; stills.mjs prints HOOK BUG).
10. **Details reels** (format "details"): 3 details, about 5.5 s each (never under 4.5 s), 24-26 s, voice at most 2.4 words/s (scripts/showreel/preflight.mjs PACE).
11. **Before / after side by side** (KM.split pair) when the fix is easiest to see by comparison.

## Premium colour and life (client, 7 Dec 2026, on 62-clamp)
- **W1. Palette per beat** (premium-standard Colour): the broken card in muted tones, the fix brings the accent, the proof shows accent plus one tint. The dark ground has a light pool behind the card and a vignette; the card casts a soft shadow that moves when it moves.
- **W2. No dead time after the fix.** After the fix lands, the hero keeps changing every 1.5 s at most (another title swaps in, the button presses, a count ticks, a second card slides in at depth), until the proof.
- **W3. Sound**: every UI change (text clamp, button press, cursor, swap) gets its micro click; layers and variation as premium-standard Sound.

## Channel brief
- How a web reel is made: design/runbook-reels.md; plan, series and craft bar: design/webin20sec.md. Benchmark: @techin20sec; the daily audit compares both (design/experiments.md "Results log").
- One reel a day at 14:00 IST (design/slots.json), built the evening before; held if not clear by 21:00 IST (CLAUDE.md).
