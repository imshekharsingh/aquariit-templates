# Market study, December 2026: measured "premium" (5 Dec 2026)

Owner approved (about $5, cap $6). Goal: put numbers on the market's premium rules, using patterns only (design/safety.md rule 1). No footage, copy, art or near-identical look is taken.

## What could be measured, and what could not
- **Video was out of reach.** This session's network refuses www.youtube.com, www.instagram.com, linear.app and m3.material.io (proxy 403, 4 Dec).
  Measuring a Short or Reel frame by frame needs the video CDNs (googlevideo, cdninstagram). Those are wildcard hosts that an environment request cannot list,
  so no host request could have unlocked new video. No host approval was asked for.
- **What the numbers below rest on:**
  1. Our reference lab (scripts/qa/ref-lab.py), run on 8 high-performing reels the owner shared from the dev, design and tech niche. These are real frame
     and audio measurements, already in design/references.md: refs 15, 16, 18, 19 (lab 28 Nov), refs 20, 22 (lab v3, 29 Nov), ref 23 (30 Nov) and ref 27 (4 Dec, run 47289876924).
  2. Published platform and design guides, read through web search (standard). Their links are below.
- Our values come from showreel-59-label on claude/critic-59-label (scripts/explainer/label.html; review/web/showreel-59-label.md, final-render reviewer, lab of run 47389420275).

## Sources
| # | Source | Kind | Used for |
|---|---|---|---|
| S1 | Ref 27: design-studio reel on page transitions (owner upload, lab 4 Dec) | dev/web reel, measured | type, colour, motion, sound, ending |
| S2 | Ref 23: "edit a video with Claude" 7-step tutorial (lab 30 Nov) | AI/tech tutorial reel, measured | move timing, pacing, voice share |
| S3 | Refs 15, 16, 18, 19 (lab 28 Nov and v3 29 Nov) | tech/design reels, measured | moves, overshoot, still gaps, sound, keyword size, caption style |
| S4 | Refs 20, 22 (lab v3 29 Nov, looked on strips) | tech explainer reels with 5K comments / 9.7K shares and 1K shares | caption size, cuts, voice share |
| S5 | Meta Marketing API, Reels ads creative: https://developers.secure.facebook.com/docs/marketing-api/creative/reels-ads, plus third-party copies (https://www.socialync.io/tools/safe-zones/instagram-reels, https://www.hopperhq.com/blog/instagram-reel-size/) | platform spec | safe zones |
| S6 | Netflix Timed Text Style Guide: https://backlothelp.netflix.com/hc/en-us/articles/215758617 and the language guides | caption standard | line length, reading speed |
| S7 | Carbon motion (@carbon/motion 11.45 tokens): https://carbondesignsystem.com/elements/motion/overview/ and https://cdn.jsdelivr.net/npm/@carbon/motion@11.45.0/index.scss | product motion system | UI move durations, easing |
| S8 | Material motion (secondary copies of the M3 tokens; m3.material.io was blocked): https://m1.material.io/motion/duration-easing.html | product motion system | easing family |
| S9 | Premium craft sites, text only (design/references.md R-premium 4 Dec): Emil Kowalski, Rauno Freiberg, Linear, Josh Comeau | product and motion craft | UI response under 300 ms, ease-out |
| S10 | Hook and caption write-ups (vendor or creator data, no controlled study): https://dev.to/bulkdl/hook-engineering-the-science-of-the-first-3-seconds-in-short-form-video-2026-2jp9, https://www.opus.pro/blog/youtube-shorts-hook-formulas | trend write-ups | hook timing (treated as direction only) |

## Measured table
Units: px on a 1080 x 1920 frame; % of frame height unless marked otherwise. "Ours" means showreel-59-label (final render, 4 Dec).
| Item | Market range (source) | Ours | Target |
|---|---|---|---|
| Problem visible | 0-1 s in the refs; "payoff or problem in 3 s" in the write-ups (S3, S10) | tap dot 0.0 s, MISS by 0.5 s | keep: by 1 s |
| Answer or proof first shown | ref 15 counts 0 to its big number within 3 s; write-ups say a promise by 3-5 s (S3, S10) | first ticked box 8.5 s (F7 known miss) | proof or promise by 3 s |
| Biggest word | 152-262 px, median about 165; 4.0-9.9x body, median 4.8x (S1, S3) | 156 px, 4.1x | 180 px, 4.5x+ (inside the market range) |
| Caption size | 60-70 px high, one line, heavy grotesque (S2, S4, looked) | 52 px (Sora 600, 26 css px) = 2.7 % | 60-70 px = 3.1-3.6 % |
| Caption placement | most text top or middle in 5 of 6 refs; bottom in ref 18 only (S3) | bottom, top edge at y 1496 = 78 % | top edge at 75 % or higher when the layout allows |
| Caption style | words built one by one in 5 of 6; word highlight in 2 of 6 (S3) | karaoke highlight, lit 65-105 ms early (reviewer) | highlight 0-40 ms after the spoken word |
| Max caption lines | 1 line (refs); 2 lines and 42 characters max in film subtitles (S6) | 1 line, 6 words or fewer | 1 line, 6 words or fewer |
| Reading speed | adult subtitle cap 17 characters/s (S6) | about 15.5 characters/s (about 170 characters in 11 s) | 17 characters/s or fewer |
| Median move | 0.33-0.50 s, median 0.40 (S1-S3); UI responses 70-240 ms (S7, S9) | 0.35 s | 0.33-0.45 s; UI responses under 0.3 s |
| Overshoot share | 18-35 % of moves overshoot and settle, median 22 % (S3); 47 % read as wobbly (owner, viewport) | spring on the tap area only (about 8 %) | 15-35 % of moves |
| Easing | ease-out for entrances, accelerate for exits, one family (S7, S8, S9) | ease-out cubic-bezier(.22,1,.36,1) | keep |
| Scene changes in 15 s | 1.5-7 cuts (6.3-27 a minute) or a held camera with 12 % camera share (S1, S4) | 0 cuts, 5 framings | 3-6 framing or scene changes |
| Longest still stretch | 1.4-2.6 s, median 1.85 (S3) | 2.2 s | 1.5 s or less (our rule; inside the market range) |
| Ground and accents | near-black plus a light page plus ONE accent; saturation 11 % (S1) | near-black, off-white page, amber 0.29 % of pixels | keep: 1 accent |
| Text contrast | 90 % contrast range (S1) | white on (5,4,7) | keep: WCAG AA |
| Safe margins | Meta ads: top 14 %, bottom 35 %, sides 6 % (S5); organic guides: top 8-14 %, bottom 13-18 %, right about 11 % for the buttons (S5 copies) | content x 60-960, y 250-1570 (top 13 %, bottom 18 %) | keep 12 / 18 %, plus a 65 px left and 120 px right side margin |
| Voice share of runtime | 77-85 % (S2, S4) | about 73 % (voice 0.1-11.1 s of 15 s) | 75 % or more |
| Silent tail after the last word | ref 27 fades the phone to dark; refs 20 and 22 end on the last frame (S1, S4) | 3.9 s | 1.5 s or less (owner bar 4 still holds the picture after the voice) |
| Sound hits | 1.0-1.3 a second, 3-6 dB over the bed; sound 9-41 ms early (S3) | +5.2 dB, -9 ms | keep |
| Loop | ref 27: the phone fades to dark and its first frame starts dark; others: a hard end | phone fades to dark | the last frame matches frame 0 |

## Top 5 gaps, ranked by expected effect on reach and retention
1. **The proof comes late: 8.5 s against a 3 s market norm.** Evidence: the refs show the payoff (or a number rising toward it) inside 3 s, and the write-ups agree, but no controlled study backs this. Our own 70-74 % hold numbers (playbook) are about showing the PROBLEM in frame 0, which we already do, so do not read them as proof for this gap. Fix in the story (direction card), not in polish: show the after-state or a promise of the fix by 3 s. Too big to change for one reel tomorrow.
2. **The silent tail: 3.9 s of picture with no voice (26 % of the reel).** The refs talk for 77-85 % of their runtime. Viewers swipe when the talking stops, and every second of tail lowers the average watch percentage. Target: the last word lands 1.5 s or less before the end, so a 15 s reel needs the voice to run to about 13.5 s, or the reel ends sooner.
3. **Captions are small and low: 52 px at 78 % of the height.** The market runs 60-70 px with most text in the top or middle. Our band sits just above Instagram's caption overlay, which grows upward when the post caption is long. Sound-off viewing is large (S10, one unverified study: 54 % of Reels views start muted). Target: 60-70 px, top edge at 75 % or higher.
4. **The caption highlight runs ahead of the voice (lit 65-105 ms early).** Ours is the only reel in the set with a moving highlight, so it has to land on the word. This is the reviewer's open fix 2. Target: half bright 0-40 ms after the audible onset.
5. **The keyword jump is at the low end: 156 px, 4.1x.** The market median is about 165 px at 4.8x, and the upper half runs 170-262 px. Target: 180 px and 4.5x on one word per beat, the standing lab rule. This is a small gain.

Not gaps (we match or beat the market): problem by 0.5 s, median move 0.35 s, one accent on a near-black ground, sound timing and level, safe zone, and one-line captions.

## Verdict for showreel-59-label (post slot 5 Dec, 14:00 IST)
- The market gaps above are real, but gaps 1 and 2 are story and timeline changes. Making them on a reel that is already past its 4th render would risk the slot for an uncertain gain, so they go to the next web reel's direction card.
- The reel is still marked CRITIC: NOT READY on the reviewer's two fixes (the amber dot pops in at 2.42, 3.42 and 4.90 s; the subtitle highlight runs early). Those need one Draft and one render no matter what, and the render needs the owner's yes.
- **The market study does not add a blocker.** If that render happens anyway, one zero-cost change rides along:
  1. Captions 26 -> 30 css px (52 -> 60 px at 1080): scripts/explainer/label.html line 51, `#cap{... font:600 26px/1.1 ...}` -> `30px/1.1`. Check on the draft that the caption stays one line with 6 words or fewer and does not touch the phone (phone bottom 730 css px, caption top 748).
- The reviewer's fix 2 (subtitle lead -0.04) is the same thing as gap 4, so nothing extra is needed for it.
- If there is no render (no owner yes), the market study says the reel can post as it stands once the reviewer clears it. Nothing here is worse than the market's floor.
