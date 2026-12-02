# Gap sheet: showreel-56-viewport against the Web owner bar (2 Dec 2026)
Bar: design/owner-bar.md "Web" (20 rules) and showreel-46-tabwiggle (design/gold.md). Sheet: review/web/showreel-56-viewport.gap.jpg
(top row viewport, bottom row tabwiggle, at 0, 0.5, 1, 2, 4, 6, 8, 13.5 s). Reels fetched with scripts/reel-fetch.mjs; lab = scripts/qa/ref-lab.py and
scripts/qa/lab-lines.py on both MP4s (run in this session; no tesseract, so word sizes are LOOKED at, not measured).
Verdict: **6 PASS, 13 MISS, 1 not scored.** The reel was judged READY (CRITIC: READY, render 2) under the old rules; most misses are the taste rules
nothing enforced. Scored by the builder of this sheet; the owner chat and the reviewer should read it, nobody here is an outside check.

| # | rule | result | evidence (seconds) |
|---|---|---|---|
| 1 | Topic and story shown to the owner before the build | MISS | built and rendered before the 2 Dec rule; no owner go on file |
| 2 | Lab line 10 on the card | MISS | review/web/showreel-56-viewport.direction.md has lines 1-9 only (the rule is 2 Dec) |
| 3 | Full plain sentences | PASS | "Why is your page so tiny? A phone lays the page out in a wide window, then shrinks it to fit. One line fixes it: ..." |
| 4 | Natural speed, never cut | PASS | 14.6 s, voice 1.0, last word inside the video (ENDING, PACE passed in the render; HITS show no silence over 0.1 s at the end) |
| 5 | Every spoken word right | NOT SCORED | needs a listen to the audio; none done here |
| 6 | Said equals shown | PASS | 2.0 s "980px window" under "A phone lays the page out"; 4 s "SHRUNK TO 40%" on "shrinks"; 6 and 16 counters match the pane text |
| 7 | Problem happening by 1 s, one giant number, 12 words or fewer | MISS | problem yes (stamp, red 6, pinch at 0.0-1.0 s) and counters 132 px; but 16 words on screen at 1 s (reviewer F5 "no") |
| 8 | One fix, 15-20 s | MISS (minor) | one fix yes; 14.6 s is 0.4 s under 15 s |
| 9 | Focus, structure, reason | MISS | 0-2 s both panes fully lit, nothing dimmed; 6.0 s an empty dark card sits in the top zone while "One line fixes it" is spoken; no fixed step label |
| 10 | Before and after read in one still | PASS | 0.5 s and 13.5 s: red stamp with 6 against the aqua page with 16 |
| 11 | Props look real | MISS | 2 s and 4 s: the shop page in both panes is an indigo card with 6 px type; at phone size it reads as blocks, only the heading is legible |
| 12 | Whole frame; the fixed thing is the biggest | MISS | 2 s, 4 s: both panes sit in the lower 55 % of the frame; the stamp (the thing being fixed) is the smallest object, tabwiggle's hero word fills the middle band |
| 13 | One vivid accent, new hue | MISS (minor) | accent logic right (red bug, aqua fix); but the indigo page holds 26 % of the frame (lab palette) as a third hue; hue gap passes: 60 deg against tabwiggle (the true previous reel, showreel-55-glide, was not fetched) |
| 14 | Keyword jump 180+ px, 4-10x body | MISS | no word reaches 180 px at 1080: hook about 108 px (0.0-1.0 s), counters 132 px, "VIEWPORT" under 100 px (8 s). Gold misses too (hook 108 px): the rule is stricter than gold |
| 15 | Short crisp moves, zero glitches | MISS | median move 0.63 s against 0.37 s in tabwiggle; 47 % of moves overshoot and settle (29 % in gold); 2.03 s ease-out at 8.43 s. Flicker: none seen (FLICKER passed) |
| 16 | Nothing idle | MISS | lab GAPS 3.7-5.1 s and 11.4-13.3 s with no new picture action (longest 1.9 s, rule 1.5 s); tabwiggle: none. Reviewer also noted BEFORE static 2.3-7.8 s |
| 17 | Sound soft, real, sparse | MISS | high-band ticks 0.07 a second against 3.84 picture actions a second (gold 0.27); sound 45 ms LATE (gold 9 ms early; rule on or up to 20 ms before); 14 % of actions have a hit within 80 ms (gold 27 %). Loudness -14.0 LUFS passes; hits +5.9 dB over the bed (rule at most ~6 dB, passes) |
| 18 | No overlap, nothing cut, aligned | PASS | stills check on 12 times (0-14.9 s), reviewer: nothing clipped or touching; counters clear of the clip |
| 19 | Premium: a deliberate look, STOP and REWATCH 7+ | MISS | reviewer PREMIUM animation 7 / cleanliness 8 / premium under gold's 7.5 / 8 / 7.5 on animation (7 against 7.5); STOP 7, REWATCH 7 is at the floor, not above it |
| 20 | Ending lands on the payoff | PASS | 13.5 s both panes 16 in aqua, code card lit (name="viewport" content="width=device-width"), pages scrolling |

## Lab numbers, both reels (scripts/qa/ref-lab.py, same measures)
| measure | viewport | tabwiggle (gold) |
|---|---|---|
| picture onsets a second | 3.84 | 2.80 |
| longest gap with no new action | 1.9 s (two gaps over 1 s) | 0.9 s (none) |
| still share | 0.02 | 0.19 |
| moves: median length / overshoot share | 0.63 s / 47 % | 0.37 s / 29 % |
| hits a second (low / mid / high) | 0.89 (0.21 / 0.62 / 0.07) | 1.20 (0.13 / 0.80 / 0.27) |
| action with a sound hit inside 80 ms | 14 % | 27 % |
| median sound offset | +45 ms (late) | -9 ms (early) |
| music bed under voice | -16 dB | -16 dB (both over the 8-14 dB rule) |
| cuts and big actions on a beat | 20 % (chance 35 %) | not run |
| ground hue against the last reel | 300 against 240 = 60 deg, inside the rule (previous reel taken as tabwiggle) | - |
| keyword jump | not measured (no tesseract) | not measured |

## Top 5 misses (by what a viewer feels)
1. Rules 1 and 2: no owner go and no Lab line 10 (process; the STORY gate fixes both).
2. Rule 16: two stretches of nothing new (3.7-5.1 s, 11.4-13.3 s) and a static BEFORE for 5 s.
3. Rule 14: no word reaches 180 px; the hook is about 108 px.
4. Rules 11 and 12: the page is a small blob in the lower half; the thing being fixed is the smallest object.
5. Rules 15 and 17: moves 0.63 s with a soft overshoot; sound 45 ms late with almost no high ticks.
Cheapest fixes if this reel were rebuilt: shrink the hook to 5 words and raise it to 180 px; dim the idle pane to 20 % during 2.3-7.8 s and let the page text
re-flow live; move the sound cues 60-70 ms earlier and add ticks on the counter changes.
