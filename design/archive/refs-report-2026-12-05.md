# Reference study report, 5 Dec 2026 (app references 28, 29, 30)

Study only: nothing was built or rendered. Measured by the reference lab on the full clips, with our web showreel-60-sharp and tech showreel-tech-hz1100 in the same run. Positions are % of the reel frame (top = 0 %), sizes are px at 1080 wide. Full cards: design/references.md "R-ref 5 Dec 2026".

## Summary
1. Ref 29 is the owner's tech target. It's one graphite set with one lit product. Objects move into and out of that set and nothing is cut. Drawn screen panels slide over the top half, and the caption is one line under the product.
2. Our last tech reel (hz1100) is far from it: a busy colour-tile map (47 % saturation against 11 %), a biggest word of 70 px against 192 px, and 24 s long. Tech rule L2 now holds the new look; the colour-world look is retired for tech.
3. Ref 30 fits web. One control runs its full state change (press, fill, a "Paid" or "Deleted" word with a tick), and the code under it lights up line by line. It becomes one kit piece; the list format stays banned.
4. Web 60-sharp moves fewer things at once than the references (1.19 against 2.21), sits still more often (0.22 against 0.16), and still looks like the reel before it (sameness 68, limit 66). Three targets for the 6 Dec reel are below.
5. Ref 28 is a wordless illustrated story reel (63K likes, 7.3K shares). It is a strong idea for a fourth channel; nothing is built.

## Ref 28 · new channel idea
- Pattern: a 30 s story with no voice, set to one music bed (a steady pulse). The frame is near-black with one diagonal stage (a cliff) and one small figure. Milestone words (BROKE, FIRST JOB, SIDE HUSTLE...) are written on the world in small amber caps.
- Two lines of caps sit top-centre and ask a question ("Who knew you when you had nothing?"). The second line is in an accent colour, and the question is rewritten at the end as the payoff.
- The story has one turn: someone tempts the waiting figure away, and she says no. Time passes through colour (night, then a dawn glow). The payoff is the climber coming back down for her.
- Pace is slow on purpose: 2.3 actions a second, the longest still 3.4 s, with the music carrying it.
- Result shown on screen: 63K likes, 205 comments, 7,268 shares, 6,954 saves.
- **The idea, nothing built:** "one climb, one lesson". It's a wordless 20-30 s allegory reel each day about work, money and growing up, using our own invented figures, worlds and words. The audience is 18-30 year olds starting careers or side work, in any language.
- **Why it could grow:** with no voice and no language barrier, it works worldwide. The stories invite sharing ("send this to the friend who stayed"), and shares and saves are where this reference is strongest (7.3K shares against 205 comments). It is drawn in code, so it fits our kit (inline SVG and canvas).
- **Rough daily cost:** one builder plus one reviewer session, about $4-7 a reel (our usual per-reel spend; an estimate). There is no voice cost. It needs a new Instagram account.

## Ref 29 · Tech look v2
Targets a builder can match (rule: design/archive/rules-tech.md "L2"). The still time shows where to look in the reference.
- **Ground:** graphite #131414 to #252727 with a softer light patch behind the product; saturation 11 % over the frame (ours 47 %). Accents only: link green about #5fe36a and caveat amber about #f2a65a (both read by eye), plus UI blue #3975b8 inside panels. Still: 7.3 s.
- **Layout:** top 0-45 % = hook headline or UI panel; 45-62 % = the product, 55-60 % of the width, centre at y 52-55 %; 64-72 % = the caption line; nothing in the lower 25 %. Still: 20.3 s.
- **Type:** hook builds word by word top-left; biggest word box 192 px; one word struck through on the voice. Caption words median 42 px (box), line height 105 px, left-aligned at x 2-4 %. Labels and the caveat line are in a mono font. Still: 2.0 s (hook), 60.0 s (amber caveat).
- **Motion:** 4.66 actions a second (30 fps), 2.71 things moving at once, still share 0.02, 35 moves per 10 s, median move 0.53 s, overshoot on 35 % of moves (objects settle in with a small overshoot, panels leave with ease-in). Still: 3.0 s (objects arriving with labels).
- **Cut pace:** 0 cuts a minute, camera moves 2 %. Everything happens in one set: objects drop in or pull away, a green link arc draws from device to device in about 0.33 s (still: 6.7-7.0 s), and panels slide in from the right in 0.1-0.5 s.
- **Screens:** dark settings panels with a cursor that clicks, a blue row selection and a toggle that turns on. We draw ours in code, never as screenshots. A step header goes top-left (number disc, step title, "n/4"). Still: 23.5 s.
- **Captions:** one line; words appear one by one; the newest word is highlighted. We keep our own phrase caption (current word lifted in the accent), not their white chip.
- **Sound:** keep our kit (owner); no target.
- **Not taken:** their product renders, screens, wallpaper, logo, copy, the 69 s length (ours stays 15-18 s).

## Ref 30
- **Top patterns:** one glass pill control per scene, about 65 % of the width with its centre at y about 40 %. It runs its whole state change: idle, press, a fill that counts (23 %, then 66 %), then a confirm word with a tick and a tiny burst. Each control has its own accent, and the scene swaps by morphing the pill into the next one in 0.3-0.5 s.
- **Code card:** the code sits in the lower third, y 66-100 %, with one highlighted line.
- **Measured:** 2.29 actions a second, 1.18 moving at once, move median 0.43 s, 39 % of moves with overshoot, presses cut to the music (65 % on a beat, against 49 % by chance). Result shown on screen: 2,061 likes, 732 comments, 97 shares.
- **Channel:** web. It is an interface detail plus the code that makes it, which is exactly @webin20sec. We take one control's state change and the code card that lights up with it. We don't take the nine-item list (rule A3: one fix per reel), their designs or their copy. It carries an "AI content" label, so it is not a craft benchmark.

## Our reels vs the refs
Web showreel-60-sharp, against the median of the three references:
1. Things moving at once: 1.19 against 2.21 (46 % short).
2. Still share: 0.22 against 0.16, with picture gaps at 1.1-3.0 s and 5.0-6.8 s (longest 1.9 s).
3. Colour sameness: 68 against the 59-label reel (limit 66), because the ground and the phone page stayed the same and only the accent changed. (Sound timing shows 8 % against 14 % within 80 ms, but that comes from having only 7 sounds, which our calm-sound rule wants. Not a target.)

Tech showreel-tech-hz1100, against ref 29 (the owner's target):
1. Biggest word 70 px against 192 px (keyword-to-body 2.7 against 4.6).
2. Colour: saturation 47 % (a coloured tile map) against 11 % (graphite and one lit product).
3. Things moving at once 2.25 against 2.71, and sound +49 ms late against +21 ms. It is also 24 s (rule A1: 15-18 s) and a 2.5D map (rule A6 already dropped that look).

## Web: for the next reel
The 6 Dec builder adds these three targets to its direction card, checked by the lab after the render:
1. Things moving at once: 2.0 or more (60-sharp: 1.19).
2. Still share 0.16 or less, with no picture gap over 1.2 s (60-sharp: 0.22, gap 1.9 s).
3. Sameness against 60-sharp under 66: change the ground or the page colour, not only the accent (60-sharp: 68).

## Kit piece and reviewer question added
- Kit pieces (dated todo lines in design/todo.md, P1): **W3D.uiPanel** with **W3D.linkArc** (tech, 3D kit lib3d.js; ref 29) and **KM.glassControl** (web, scripts/explainer/kitmotion.js; ref 30).
- Reviewer questions: design/archive/critic.md "Tech look v2 and control states (5 Dec)": four tech questions (graphite with one product, three zones, one set with 2.5+ moving and no gap over 1.2 s, drawn UI and a 180 px hook word) and one web question (the control's full state change within 1.5 s, with a code line lighting up).
- Rule: design/archive/rules-tech.md "L2. Tech look v2" (T1-T5), the owner's tech look from ref 29.

## Decisions for the owner
1. **Tech look:** from the next tech reel, the graphite look from ref 29 replaces the colour-world look (rule L2). Say no if you want to keep a different colour world per reel.
2. **New channel (ref 28):** a wordless story channel, about $4-7 a reel, needing a new Instagram account. Yes or no, when you're ready; nothing is built until then.
3. **Reference 25** (uploaded 29 Nov) has a file but is stuck as "uploading" in the app. Do you want it studied? References 21 and 26 have no file; re-upload them if they matter.
