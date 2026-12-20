# Ref 49 motion read (20 Dec 2026)

Owner upload 20 Dec 11:47 IST, no note; in chat 11:54 IST: "Study Ref 49 and that's the kind of design learning I expect in my reels."
A designer's "Design Rule in 10 Seconds 3/10: Visual Hierarchy" reel, 14.9 s phone recording (1206x2622, 60 fps).
On screen: 53.9K likes, 197 comments, 650 shares, ~41.7K saves (the bookmark count; saves are ~77 % of likes, so it is a save-for-later reel).
Runs: refs fetch 50591029285 (source + WAV + 30 fps seq in R2 c/refs/ref-49/), refs-study 50591030706 (probe, sheet, key-moment strips, lab).
Sheet: ref-49-s01.jpg (2 frames a second). Strips: ref-49-km2-t2.0.jpg (the messy card), ref-49-km5-t11.0.jpg (the fixed card with annotations).

## What it is, beat by beat (LOOKED on the sheet and strips, timings MEASURED by the lab)
| s | picture | voice / caption |
|---|---|---|
| 0.0-1.4 | the creator's face, series card "Design Rule in 10 Seconds 3/10" (not taken: we are faceless) | - |
| 1.4-2.8 | ONE product card fills the middle (~50 % of the frame): photo of a man with earbuds on near-black, the Apple mark, then text arrives in one size, one weight, centred-right, a grey button. It is the messy "before", built in front of you | "Messy design?" |
| 2.8-4.0 | a cursor clicks the product name: it grows to the one big element | "make one element the hero," |
| 4.0-5.5 | the price and the button become the two supporting pieces (button turns blue, price takes the accent) | "two supporting," |
| 5.5-7.5 | the body copy shrinks and greys, the brand line goes tiny | "and keep everything else quiet" |
| 7.5-9.0 | the cursor nudges intensity: everything that is not the hero drops back | "by changing size and colour intensity." |
| 9.0-10.0 | a pause on the finished card | "That's hierarchy." |
| 10.0-12.5 | teacher marks draw over the card: thin dashed curves with small italic labels "1 Big Element", "medium", "Medium" | "One big, two medium, the rest small." |
| 13.0-14.9 | creator outro with a cat (not taken) | - |

## Measured numbers (lab)
- Camera: still (camera share 0.07, no translation). The frame never moves; ALL motion happens inside the one object.
- 32 moves in 14.9 s (21.5 per 10 s), median 0.43 s, median travel 16 % of the frame, overshoot share only 16 %, ease-in or ease-out (no bounce).
- 1.2 things moving at once: one change at a time, each on its spoken word.
- Still share 0.34, gaps over 1 s at 4.5-6.9 and 9.2-10.3: a held, finished frame to read is part of the design, not dead air.
- Text: a fixed top title "Rule: Visual Hierarchy" from 1.4 s to the end (y ~4 %, white, bold, small). Captions: one centred line under the
  object (y ~72 %), words arrive one by one, unread words dim grey, 12.2 new words a second. Largest word 62 px at 1080, median 30 px,
  keyword-to-body 2.3.
- Colour: #131113 82 %, #373437 13 %, warm grey #90867e 3 %, warm brown 2 %, ONE blue #1469cf 1 % (the button and the price only).
  Mean saturation 21 %, contrast 32 %.
- Sound: voice 87 % of the time at -7 dBFS, no music bed, soft UI clicks on the changes (25 hits, median 272 ms, +7.5 dB), longest
  silence 0.4 s.
- Length 14.9 s; the lesson itself is 1.4-12.5 s = 11 s, about 25 words.

## What makes it premium (and what ours miss)
1. **The object is real-grade.** A product card a designer would ship: a real photo, a system UI face in regular and light weights, one
   accent, generous dark space. Ours are hand-drawn wireframes in bold display faces (design/craft-review-2026-12-20.md F1-F13).
2. **The fix happens IN PLACE, on the same object.** No camera journey, no second scene, no cards flying in. The viewer watches the
   same card go from messy to right, one property at a time. The before and the after are the same pixels, so the change is the story.
3. **Each change lands on its word.** "hero" -> the name grows; "supporting" -> price and button; "quiet" -> the body dims. 1.2 things
   moving at once. Nothing moves that the voice is not talking about.
4. **Restraint is the look.** 82 % near-black, one blue on 1 % of the frame. The blue appears only when it means something (the action).
5. **A held, finished frame and a formula.** The last 3 s hold the fixed card while thin teacher marks label it, and the voice says the
   rule as a formula ("One big, two medium, the rest small"). That frame is what people save (~41.7K saves).
6. **A series promise.** "Design Rule in 10 Seconds 3/10" and the fixed top title tell you what you get and that there is more.

## Ours vs Ref 49 (82-signpad / 83-email / Tech safari-dark, 20 Dec)
| | Ref 49 | ours now |
|---|---|---|
| object finish | real product card, system type, 400-500 weights | hand-set UI, display face 700-900 (F1, F2) |
| where the change happens | inside one object, camera still | across props, camera moves, side tiles |
| things moving at once | 1.2 | 2-4 |
| accent | one blue, ~1 % of frame, only on the meaning | house accent on several pieces |
| ending | the fixed object + teacher marks + formula line | a closing line over a busy frame |
| length | 11 s of lesson | 18-25 s |

## Taken (RS-49-1..7 in design/references.md) and where it lives
- RS-49-1 in-place fix: frame 0 = the finished-looking object in its wrong state; the fix plays as property changes on the SAME object
  (size, weight, colour intensity, spacing, position), camera still -> recipe "In-place fix" in design/posting-plan.md, PB.act / PK.fx
  on the hero (existing); MISSING kit piece PU.restyle (todo)
- RS-49-2 one change per spoken word, 1-1.3 moving at once -> pace map rule in the recipe
- RS-49-3 real-grade object first: system UI face, 400-500 weights, one accent on <=2 % of the frame -> K12 clean-UI kit (live), PU.audit
- RS-49-4 teacher marks on the finished object: thin dashed curve + small italic label per part, drawn 0.3-0.4 s apart -> MISSING kit
  piece PU.mark (todo); hand-wire with SVG stroke-dashoffset until then
- RS-49-5 formula ending: the rule said as a 5-8 word formula over the held, fixed object (>=2 s) -> the "send line" in posting-plan.md
- RS-49-6 series promise: a fixed top title "Rule: <name>" / "Fix <n>" on from 1.5 s -> core-proposals RS-47-1 now has a 3rd reference
- RS-49-7 sound: voice + soft UI clicks on each change, no music bed -> try on the next web trial (one-variable experiment "no bed")
Not taken: the creator's face and the cat outro (faceless channels), the real Apple mark and product (ours are invented brands on web),
unread caption words in grey (our 20 Dec craft review saw them read as disabled on our lighter grounds).
