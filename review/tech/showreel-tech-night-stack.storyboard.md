# Storyboard v4: Tech in 20 Sec series Nº 3 (series name dropped 23 Dec), "Does night mode photograph the dark, or invent it?" (Tech; written 23 Dec 2026; no post date, hidden)

Reel: showreel-tech-night-stack (scripts/explainer/tech-night-stack.html). Cap $20 (script + board + facts so far ~$2). Animation HELD until Nº 1 (last 20 %) passes
review and its series pieces (scripts/kit/payorskip.js: tag, stamp, end card) are on main.

IDEA: Everyone has seen "Hold still" at night. The answer to "real or made up?" is in between, and that is the surprise: the phone
photographs the dark up to 15 times, lines the shots up, throws out what moved, and lets random grain cancel itself. The only thing it
CHOOSES is the look (how bright, what colour). Buyer's verdict: don't pay extra for the "night camera" label (the budget Pixel 10a has
Night Sight); the free upgrade is holding still.
WHY THIS TOPIC: our best Tech reel ever was night mode (15 Nov, 1,468 reach). This is NOT a repost: that one was a 43 s step list
(burst, align, merge, brighten). This one is a question with an answer and a verdict, 34 s, one story. Risk: a few viewers saw the
November one. Tech reach is mostly non-followers, so the overlap is small.
AUDIENCE: a normal buyer with a mid-range phone; no spec word before 3 s.

## FACTS (primary, read 23 Dec 2026; re-open on build day)
- Google Research, "Night Sight: Seeing in the Dark on Pixel Phones" (2018): handheld "up to 15" frames, up to 333 ms each
  ("333ms x 15 frames = 5.0 seconds"); tripod 6 frames up to 1 s each; frames are merged (averaged); the merge is tuned to "detect and
  reject misaligned pieces of frames"; "We also reject pieces of frames for which we can't find a good alignment"; merging reduces shot
  and read noise; white balance from a learning-based model trained on hand-corrected photos; tone mapping deliberately "brighter than
  reality" but kept looking like night (S-curve, shadows to black, after the painter Joseph Wright of Derby).
- Google Store, Pixel 10a specs (US page): camera features list "Night Sight"; from $549 (on offer from $599).
- Apple Support 102519, "Use Night mode on your iPhone": iPhone 11 and later; capture takes "a moment or several seconds" by the dark;
  hold steady until it finishes. Apple does NOT say how many photos it takes.
DO NOT SAY: that iPhone takes 15 photos; "we tested" / "we found"; that a cheap phone's night photos equal a Pro's (bigger sensors
catch more light; not claimed either way); that night mode "uses AI to invent detail" (not in the sources). Say "Google says".
Dated source: the 15 / 333 ms numbers are Google's 2018 explainer; on screen the source pill reads "Google Research, 2018"; S2 scopes it to Pixel phones.

## Script v3 (100 words, plain-words rewrite 23 Dec after Prashant's "each statement feels like a puzzle" note; speed .9; ~38 s, under the 40 s Tech cap)
Read aloud: every sentence uses everyday words, follows the one before, names its subject (no "it" reaching back past one sentence),
one fact per sentence, both halves of the verdict. v2 (88 words, voice run 51266966790, all heard) is replaced.
1. "Your phone says hold still. Is it photographing the dark, or faking it?"   (13)
2. "Google says Pixel phones can take up to fifteen quick, grainy photos."   (12)
3. "The phone lines them up, and drops any part that moved."   (11)
4. "The grain changes in every photo. The street doesn't. So stacking them fades the grain."   (15)
5. "Nothing is fake. The phone only picks the brightness and colour."   (11)
6. "Skip a pricier phone just for night mode: the budget Pixel has it too."   (14)
7. "Shoot at night a lot? Then a bigger sensor is worth paying for."   (13)  (tied straight to the Buy row, rethink review 23 Dec)
8. "Fifteen photos, not one. Send this to someone buying a phone."   (11)
VOICE CHECK v3: sample run 51274537249 at speed .9, all 8 lines heard as written. Spans 4.78 / 4.54 / 3.46 / 5.74 / 5.10 / 4.78 / 4.28 / 3.98 s = 36.7 s spoken; with ~0.3 s gaps ~39 s, tight against the 40 s cap. If LENGTH fails: drop "So" in S5 and "just" in S6, keep gaps at 0.25 s.
NEW FACT for S7 (Google Store spec pages, read 23 Dec): Pixel 10a wide camera 1/2" sensor; Pixel 10 Pro wide camera 1/1.3" sensor
(about 2.4x the area), from $999. On screen in beat 6-7: the 10a card ("Night Sight ✓ · $549 · 1/2-inch sensor") and, on "Buy",
the sensor square under the hero's lens grows to the Pro size (same hero, in place: no second phone, no extra card).
STAMP (series rule 23 Dec: once, at the verdict, on the product): ONE DEPENDS stamp lands on the hero phone's screen corner on "Skip" (~25.4 s); its two halves are plain rows "Skip: a pricier phone just for night mode" / "Buy: you shoot at night a lot". No stamp or BUY/SKIP word anywhere before.
15 s cut: "Night mode takes fifteen photos, not one." -> stack clears -> DEPENDS stamp with its two rows -> send line.

## World (540 x 960 css; house look tech-graphite-cobalt; still camera, 2 % push; Ref 49 in-place fix: everything happens ON the phone)
- Ground graphite, a cobalt pool behind the phone. Accent for "real light" = warm lamp amber (only the streetlamp and the merged photo,
  <= 3 % of the frame); "chosen" dials = cobalt rim.
- HERO: our own phone (K12/K14 parts, no logo), ~45 % of the frame, held upright, its camera screen showing a drawn night street: one
  streetlamp, a tea stall with a lit kettle, a scooter, a cat on a wall (the cat is what moves). The phone screen is the stage.
- FRAMES: 15 thin glass slides peel out of the lens one by one and fan behind the phone like a deck (in place, never off to the side);
  each is a REAL dark render of the street with its own random grain (canvas noise, new seed per frame).
- STACK METER: a small pill on the phone "1 / 15" counting, with a grain bar that drops as frames merge (the numbers follow the real
  averaging: grain falls with the square root of the count).
- LOOK DIALS: two small dials rise from the bottom of the phone screen, "Brightness" and "Colour"; the photo swings bright -> back to night,
  cold blue -> warm lamp, and settles.
- VERDICT (from ~25 s): ONE series stamp DEPENDS (POS.stamp, split fill) lands on the hero phone's screen corner on "Skip"; two plain
  rows build under the title, one per line: "Skip: a pricier phone just for night mode" (the Pixel 10a chip "Night Sight ✓ · $549" slides out of the hero's
  edge on "budget Pixel", Google Store pill inside) / "Buy: you shoot at night a lot" (on "bigger sensors" the sensor square under the
  lens opens from 1/2-inch to 1/1.3-inch, ~2.4x the area, and more light specks fall into it). Inside the story only plain labels:
  "1 shot" / "15 shots", "1 / 15", "moved", "chosen", "real light". Send pill "Send to: someone buying a phone".
- Tag "Nº 3" top-left (no series name) the whole reel. Hook text 0.0-2.8 s: "Real, or made up?" (cobalt rim on "made up"). Fixed title
  from 2.8 s: "Night mode: real or invented?". End card (heading "NEXT", POS.end, >= 1.9 s): "Nº 4: is 200 MP really better?" (series rule: end card <= 6 words).

## Frame table (every row names what the HERO does)
| # | time | voice | hero acts | around it | out |
|---|------|-------|-----------|-----------|-----|
| 1 | 0.0-4.8 | S1 | FINISHED at 0.0: the phone is up, screen almost black, "Hold still" pill with its ring counting 3 s; the phone trembles a little (a handheld shake, 1 px). On "photographing" a faint street shows through; on "inventing it?" the phone TILTS toward us, screen pulses once. Breath. | hook, tag, title from 2.8 s | the lens flashes |
| 2 | 5.2-9.0 | S2 | GRASP 1: on "shoots" the lens fires: 15 slides peel out one per 0.2 s and fan behind the phone (soft shutter tick each, rising pitch); counter 1 -> 15 on "fifteen" (end value on the word). Each slide is dark and grainy; on "grainy" one slide zooms 2x for 0.6 s so you SEE the grain. | slides, counter | slides start sliding home |
| 3 | 9.3-13.2 | S3 | The slides slide onto each other and SNAP into line (crosshair flashes on each, "lines them up"); on "moved" the cat's tail in slide 9 is a ghost: that piece is cut out (a small square lifts off, red-grey edge, drops away). The phone NODS once as the stack locks. | crosshair, cut piece | stack sits on the screen |
| 4 | 13.5-19.6 | S4 | GRASP 2 (the surprise, slowest beat): two slides side by side for 1 s: grain in different places, street the same (a dashed line links the lamp in both). On "stack them" the phone PULLS the stack into its screen: grain melts frame by frame, meter falls, the street clears (real averaging), lamp turns amber. Phone steps forward 1.04 on "fades". | meter, two-slide compare | dials rise only after the meter settles |
| 5 | 19.9-25.0 | S5 | SECOND HALF STARTS HERE (midpoint ~19.5 s). NEW: the finished photo itself changes: two dials rise; on "how bright" the photo overshoots to daylight-bright and eases back to night; on "what colour" cold blue warms to lamp light. The phone turns 6 deg as if showing you. Plain marks "chosen" by the dials, "real light" by the photo (PR.mark). | dials, marks | dials fold away |
| 6 | 25.3-30.1 | S6 | VERDICT, ONE STAMP: on "Skip" the DEPENDS stamp lands on the hero's screen corner (0.2 s, soft thud), row 1 "Skip: a pricier phone just for night mode" builds; on "budget Pixel" the 10a chip slides out of the hero's right edge ("Night Sight ✓ · $549", Google Store pill). The phone dips once. | stamp, row 1, chip | chip settles |
| 7 | 30.4-34.7 | S7 | NEW: on "bigger sensors" the hero's sensor square opens under the lens (1/2" -> 1/1.3", Google Store specs) and more light specks rain into it; row 2 "Buy: you shoot at night a lot" builds. The phone steps forward 1.04. | row 2, sensor, specks | rows hold |
| 8 | 35.0-39.0 | S8 | NEW: on "Fifteen photos, not one" the 15 slides fan out behind the screen one last time and fold back into the photo; on "send" the send pill rises under the title. KEEP FRAME 37-39: lamp flickers softly, cat blinks. Nothing new after 37.5 s. End card (POS.end) 39-41 s. | send pill, end card | loops to frame 0 |

## Pace map (core 5)
| beat | time | GRASP/FLOW | eye takes in | hero | moves around it | voice |
|---|---|---|---|---|---|---|
| 1 | 0.0-2.8 | GRASP | black screen + "Hold still" + "Real, or made up?" | trembles, ring counts | hook words | talking |
| 2 | 5.2-9.0 | FLOW then GRASP on "grainy" | many dark photos | fires 15 slides | counter | talking |
| 3 | 9.3-13.2 | FLOW | they line up, one piece thrown out | nods | crosshair, cut piece | talking |
| 4 | 13.5-19.6 | GRASP (slow) | grain differs, street doesn't -> clears | pulls stack in, steps forward | meter | talking |
| 5 | 19.9-25.0 | FLOW (new: photo changes) | brightness + colour are dials | turns 6 deg | two dials | talking |
| 6 | 25.3-30.1 | GRASP | ONE stamp DEPENDS, row "Skip: a pricier phone just for night mode" | dips, 10a chip from its edge | stamp | talking |
| 7 | 30.4-34.7 | GRASP (new: sensor grows) | "Buy: you shoot at night a lot" | sensor opens, steps forward | specks | talking |
| 8 | 35.0-41.0 | keep | 15 shots, not 1 + send | slides fan and fold back | send pill, end card | ends ~38.9 s |

## Sound
Bed low (8-14 dB under voice). Shutter ticks rising on the 15 slides; snap per alignment; small "pluck" when the moved piece drops; a
soft swell as grain melts (the one musical lift); dial clicks; the series thud on the one DEPENDS stamp; series end sting.

## Self-read before the critic (not a grade)
Strong: frame 0 is the viewer's own moment; the inside view is real (true averaging, not a fake blur-off); one hero all through.
Weak / to watch: 7 beats in ~36 s is busy (beat 5 could merge into 4 if PACE fails); beat 4 side pieces <= 3 (dials enter only after
the meter settles); drawn street must stay clean (4 objects max) or it reads as clip art.
NEXT: board PASSED 40/50 (23 Dec) -> voice check -> build on payorskip.js once Nº 1 is reviewed.

Caption CTA: "Buy or skip? Comment one word." POS.install({ next: 'is 200 MP really better?' }), no `name`.

## v4 changes (23 Dec, series rules from the rethink thread)
1. One stamp only: DEPENDS, at ~25.4 s on the hero's screen corner; its two halves are plain rows (Skip / Buy). No BUY/SKIP inside the story.
2. After the midpoint (~19.5 s) three new things happen: the photo's brightness and colour swing on the dials (S5), the sensor under the
   lens grows to the Pro size with more light falling in (S7), and the 15 shots fan out and fold back on "Fifteen photos, not one" (S8).
   The hero keeps acting to the end, so the length stays ~39 s (end card to ~41 s).
5. Length (rethink pushback 23 Dec): S5 and S7 shortened, S7 now tied to the Buy row. Voice run 51295721101 heard both new lines
   (4.02 s each): 35.3 s spoken, ~37 s with 0.25 s gaps. S7 is kept because the verdict needs both halves (plain-words rule); this is
   ~2 s over the series' 30-35 s. If the draft sags after 30 s, cut S7 and fold "unless you shoot at night a lot" into the Skip row.

## v5 (23 Dec ~15:20 IST, rethink thread; WINS over the script and verdict rows above)
Night mode now goes FIRST in the series (episode number is a variable: POS.install({ n, next })). S7 (sensor size) is cut; S5 is the reveal;
one verdict line; S8 is only the send line (the shots fan out once). "Nothing is fake" was too strong (ML picks colour; other phones add AI
detail), so S5 says what the phone does pick.
1. "Your phone says hold still. Is it photographing the dark, or faking it?"
2. "Google says Pixel phones can take up to fifteen quick, grainy photos."
3. "The phone lines them up, and drops any part that moved."
4. "The grain changes in every photo. The street doesn't. So stacking them fades the grain."
5. "It isn't one photo. It's many, stacked together. Then the phone picks the brightness and colour."
6. "Even the budget Pixel does this. So skip paying more just for night mode."
7. "Send this to someone who's buying a phone." (v5b: "who's" added, the 7-word send line ran 4.8 words/s at speed .85)
Verdict: ONE SKIP stamp on the phone's screen (line "Paying more just for night mode"), the Pixel 10a chip slides out of its bottom edge on
"budget". On "many" the screen splits into its 15 layers behind the phone and closes up; the dials pick brightness and colour. End card over
the dimmed phone (series lesson: never NEXT over black).
