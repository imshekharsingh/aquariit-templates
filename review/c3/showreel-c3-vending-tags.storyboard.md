# showreel-c3-vending-tags: STORYBOARD v2 (20 Dec 2026, Turns Out day-ahead build, posts Mon 21 Dec 14:00 IST)
v2 = critic round 1 fixes 1-8 (fault now matches the principle: the tag sits CLOSER to the row below; frame 0 shows what you wanted; pace re-timed
on the real voice; payoffs on their words; one drop at a time; end line 8 words; sound spacing; pace table columns, one camera move).

## Idea in one line
You typed B2 on a snack machine and the wrong snack dropped: the B2 tag hangs just above the cans (8 px) and far under the bags it belongs to
(40 px), so you read it as the can. Turns out your eye pairs a label with whatever sits closest (the proximity principle); move every tag up,
tight under its own row, and B2 can only mean one thing.

## Topic test, safety, fact
- Topic (core 1): a thing the viewer DID with their own hands in a shop / station (pressed a code on a vending machine keypad) and got wrong (the
  wrong snack). Fresh: no vending topic in captions.json, c3-queue or review/ (last four: lift buttons, glass door, fuel arrow, parking signs).
  A shop object with a label (the routine's object list); flaw obvious in 1 s: the ringed tag sits right on top of the cans, the bag is falling.
- Safety: no people, no hands, no figures, no real brands. Snacks are invented generic packs (plain shapes, no logos, no brand words).
- Fact (read 20 Dec 2026 via WebFetch): Nielsen Norman Group, Aurora Harley, "Proximity Principle in Visual Design" (2 Aug 2020,
  nngroup.com/articles/gestalt-proximity): "Items close together are likely to be perceived as part of the same group." The voice claims only
  that (your eye pairs a label with whatever is closest) and the fix that follows. The machine is a drawn example; no claim about any maker.

## Hook (core 2, storyboard-first 8)
`Hook:` "You pressed B2. Wrong *snack.*" (5 words; Instrument Serif, line 1 40 px css, "snack." italic vermilion 56 px css; band y 120-196).
Second person, the physical action, the wrong result, no jargon ("label", "closest" arrive after 7 s).
`Opening count:` at 1.5 s = 3 things: the machine front (the red bag falling from row B, the can you wanted glowing teal right under the ringed
B2 tag), the keypad display reading B2, the hook.

## Script v2 (47 words, speed .85; real-voice spans at .88 from voicecheck run 50586485268: 2.96 / 2.50 / 3.70 / 3.10 / 2.16 / 3.20 s)
1. "You pressed B2. The wrong snack dropped." (0.2) = the hook; live captions OFF for line 1
2. "That tag sits closer to the cans below." (~3.9)
   breath 0.9 s (room tone)
3. "Turns out, your eye pairs a label with whatever's closest." (~7.9)
4. "So the tag moves up, right under its snack." (~12.4)
5. "Now B2 means one thing." (~16.2)
6. "If you have to guess, the label's wrong." (~19.0) = the end line on screen; last word ~21.4, DUR ~22.9 (core 3: 18-25 s; pace ~2.2 w/s)
Pauses between lines 0.55-0.75 s (render takes add up to 0.2 s; keep all planned pauses <= 1.0 s).

## World (540 x 960 css, shop / station corner at eye level, still camera, 1 % breathe; house look c3-mist-vermilion)
- Back: mist wall (#f3f6f6 -> #dce4e4) with a sage panel; floor (#d3dcdc) from y 830; a soft ceiling light pool.
- HERO: the vending machine front filling the frame (x 22-518, y 214-820): body ink #15191c -> #2b3134 with a white rim; glass window
  (x 40-392, y 232-610) with 3 shelves (rows A, B, C) of 3 spiral coils; right panel (x 404-506): display (DM Mono "B2", teal) + 3x4 keypad
  (keys 26 px css) + coin slot; tray flap (x 40-392, y 626-690) with an open tray below it where dropped snacks show (y 690-760).
- Snacks (plain, no words): row A cookie packs (sage / white), row B crisp bags (vermilion #ef5a32: the B2 bag is the "wrong" one), row C cans
  (teal #16806f: the C2 can is what you wanted, a soft teal glow round it from 0.0 to 3.9 s).
- TAGS (Inter Tight 800, 20 px css, ink on white rails): BEFORE: each rail hangs 40 px under its own row and 8 px above the next row's tops
  (the measured fault). AFTER: each rail sits 4 px under its own row with a small tab pointing up into its coil; 44 px gap below.
- Caption pill y 77 % (740) over the machine's lower ink band, below the tray mouth (snacks in the tray sit y 690-730, above the pill).
- End pill y 800-870 (on the machine plinth), so both snacks in the tray stay visible in the last frame.

## Frames (no cut, no fade, no pan: the hero changes in its spot)
| # | Time | Voice | Hero spot | What arrives / transforms | Out |
|---|------|-------|-----------|---------------------------|-----|
| 1 | 0.0-3.9 | 1 | machine, B2 tag | 0.0 FINISHED: the B2 coil has turned, the red bag is mid-fall (tilted), the display reads B2, the vermilion pencil ring is already round the B2 tag (no scratch-in), the C2 can under it glows teal (what you wanted); 0.25 hook; 0.8 the bag hits the tray flap (swing, bump) and rests in the tray; the can's glow dims a little on "wrong" | ring fades as line 2 starts |
| 2 | 3.9-7.0 | 2 | the B2 tag | "That tag": light lands on the tag; "closer": two measure ticks grow from the tag (0.3 s each), up to the bag row reading "40" and down to the cans reading "8" (22 px css mono); "cans below": the can row lifts 3 px towards the tag (they look like a pair) | ticks hold |
| 3 | 7.0-7.9 | breath | the tag | hero holds; the glass sheen keeps crossing; coils idle | - |
| 4 | 7.9-11.8 | 3 | tag + rows | "your eye pairs": a teal pen line leaves the tag and goes straight down to the C2 can (the short "8" side) and rings it; "closest": the "8" tick flashes; the bag above stays unlinked | ticks and pen fade at 11.6 |
| 5 | 12.4-15.6 | 4 | the rails | ON "up": all three rails slide up together and lock 4 px under their own rows (0.45 s, follow-through bump, one click); the gap below each opens; then K11 PV.draw on the B2 tag at ~13.4: a light pen traces the tag and its tab pointing up into the bag coil (0.55 s), fill, sweep, settle + bloom | settled = GRASP 14.2-15.4 |
| 6 | 16.2-18.6 | 5 | B2 tag + bag | "Now B2": the display re-types B2 (keys light), a teal line joins tag and bag in one stroke; ON "one" the B2 coil turns and a bag lands in the tray; ON "thing" a teal check pops on the tag. 17.6-18.4 the display types C2 and the can drops alone into the tray (the one you wanted) | tray holds bag + can |
| 7 | 18.6-22.9 | 6 | machine | 19.0 end line "If you have to guess, the label's wrong." on the white pill on the plinth (36 px css, 2 lines), up 3.9 s+ (whole line read twice); 19.6 a small pill "Proximity principle · NN/g" drops in at the top (PV.drop, 22 px css); keep frame: fixed rails + both snacks in the tray + the line; nothing new enters after 20.4 | rest on the line |

## Pace (rule 11)
| time | kind | eye takes in | hero | moves | around the hero | voice |
|---|---|---|---|---|---|---|
| 0.0-1.6 | GRASP (fault) | wrong bag falling, ringed tag on the cans | machine still, large | bag fall + spin, flap swing | can glow, sheen | talking |
| 1.6-3.9 | FLOW | the snack you wanted | tag | bag settles in tray, glow dims | sheen, coil idle | talking |
| 3.9-7.0 | FLOW | the tag is close to the cans | tag lit | ticks grow up/down, labels pop, can row lifts | sheen, cursor blink | talking |
| 7.0-7.9 | breath | the gap numbers | tag holds | none on the hero | sheen, coil idle | pause 0.9 s |
| 7.9-11.8 | FLOW | your eye pairs by distance | tag | pen to the can, ring, "8" flash | sheen | talking |
| 11.8-12.4 | breath | - | tag | ticks/pen fade | sheen | pause |
| 12.4-14.2 | FLOW, draw 0.55 s | rails slide up, tag drawn | rails | slide + lock, PV.draw | bloom lights the bag row | talking |
| 14.2-15.4 | GRASP (turn) | each tag under its row | rails still | none on the hero | sheen, display cursor | end of line 4 |
| 16.2-18.6 | FLOW | B2 = the bag, C2 = the can | tag + rows | keys, coil turns, bag drop, check, can drop | flap swings | talking |
| 18.6-22.9 | keep frame + end line | the send-worthy line | machine | pill drops (19.6), end pill rises (19.0) | sheen, coil idle, snack sway | last line, then 1.4 s silence |
Read time: hook 5 words 0.0-3.9 (needs 2.2 s); "40"/"8" 1 word each, up 3.9-11.6; NN/g pill 4 words 19.6-22.9 (needs 1.8 s); end line 8 words
19.0-22.9 (needs 3.2 s).

Send line: "If you have to guess, the label's wrong." (8 words) over the fixed machine, both snacks in the tray, held ~3.5 s; caption ends with a one-word question.

## Roles (7a)
- the keypad display = what YOU did (B2), and it acts again on line 5;
- the can's teal glow = what you wanted (why it's annoying), visible at 0.0;
- the measure ticks "40" / "8" = the fault made measurable;
- the pen line = your eye doing the pairing (the principle shown);
- the NN/g pill = the source, one line.
No decorative tiles.

## Code acts (7b): no code. The rails ACT: they slide up and lock under their rows; the B2 tag's tab points into its coil; the keypad drops
the right snacks, one at a time.

## Kit pieces (rule 9) and today's audit (20 Dec 09:00)
- K1 scene light: the B2 tag is the light while it is named; the new tag's bloom lights the bag row and the glass.
- K2 code that acts: no code line; the rail slide + tag tab is the acting token.
- K3 colour + edge polish: PC.use = house look c3-mist-vermilion.
- K11 VFX hero draw: PV.draw on the new B2 tag (with its tab) at ~13.4 s (after the rails lock; one draw, trace .55 s, from 'left'); next GRASP
  at its t1. PV.drop on the NN/g pill.
- K4 form light (today's kit piece, required): PO on: the machine body, the tag rails and the keypad panel lit as forms from the top-left key.
- `Ref patterns:` RS-48-1 (doubt then show the use: the 40/8 ticks are the doubt, the clean drops show the use), core 4 VFX draw,
  design-study 20 Dec "keep frame" (last ~2.5 s = one readable frame: fixed rails + both snacks in the tray + the line).

## Direction per beat (rule 10)
1. movement: bag fall (gravity, spin 20 deg), flap swing + bump; light: brightest = the B2 tag inside the ring; sound: coil whirr, thunk.
2. movement: ticks grow (0.3 s each), can row lifts 3 px; light: the tag; sound: two pencil scratches, a sour two-note.
3. stillness on the hero 0.9 s; sheen moves; sound: room tone.
4. movement: pen travels tag -> can (0.45 s, eased), ring grows; light: pen tip; sound: one soft swish, a tick on "closest".
5. movement: rails slide up with a lock bump, PV.draw; light: pen tip then the tag; sound: one click, PV swish + spark.
6. movement: keys light, coil turns, bag drop, check pop, can drop; light: B2 tag, then the tray; sound: key ticks, whirr, thunk, chime, thunk.
7. movement: pill drop, sheen; sound: resolve chord, room tone.

## Colour story (house look c3-mist-vermilion, no wait)
Mist ground #f3f6f6 / #e6eded / #d3dcdc, machine ink #15191c -> #2b3134 with white rim, hero vermilion #ef5a32 / #d0401c (the wrong bag, the
ring, the hook word), accent teal #16806f (the can, the pen, the check), sage lift #82a8a0 (cookie packs, panel), text #15191c.

## Motion and sound plan
Still camera: ONE move, a 10 % push onto the B2 tag from 3.9 s that eases back to 1.0 by 12.3 s (before the rails slide); 1 % breathe.
Target the motion floor (still share <= .15, median move <= .55 s, 2.5+ actions/s): the glass sheen at constant speed, coils idling a few
degrees, the display cursor blink, the snacks in the tray swaying after each drop, a faint shop-light flicker on the wall. PS.on({ g: .4 });
hand cues x .55; at most 3 sounds in any second; 80-120 ms clear of effects around "B2", "closest", "one thing" and the last word; effects under
6.5 dB over the bed (N14 stems). Channel signature: the pencil-ring scratch at 0.3 s.

## Checks it must meet
Frame 0 finished and mid-fault; hook by 0.5 s; text 36 px+ at 1080 (tags 20 px css); one fix; the term ("label", "closest") after the turn;
caption band clear of the tags; 20-23 s; last word 1.2-1.5 s before the end; nothing touches at rest.

## v2.1 (critic round 2 fixes 1-6, decided here, carried into the build)
1. Timing at the render speed .85 (spans x1.035 of the .88 sample): voice.at 0.2 / 3.6 / 7.55 / 11.95 / 15.4 / 18.05; gaps ~0.6 s, breath 0.9 s
   before line 3; line 6 ~18.05-21.3; DUR 22.6 (last word 1.3 s before the end); end line up 18.2-22.6 (4.4 s). Re-chained on the real voice
   pack before the draft (draft-local); planned pauses stay <= 1.0 s.
2. Rails start on the measured start of "up" (V.at, within 0.15 s); PV.draw starts 0.1 s after the lock.
3. Safe zone: no text below y 787 or past x 500. The keypad panel moves to x 388-488 (glass x 30-376); the END LINE moves to the hook band
   (y 120-200, the hook is gone by then), the NN/g pill sits just under it (y 214); the tray mouth is y 656-716, above the caption pill (740).
4. Line 5 stays on row B only (B2 typed, bag drops on "one", check on "thing"). The C2 can drops alone in the gap after line 5 (~17.3-17.9).
5. Sound: no effect within 100 ms of the spoken "B2" (the bag's thunk moves to 0.95 s if "B2" lands there); key ticks before "Now", not on "B2";
   no PV spark (PV.cues swish only); 16.2-18.0 max 3 sounds a second (one tick roll, one whirr, one thunk).
6. Signature: the pencil-ring scratch at 0.3 s IS the ring's live wobble on screen (it scribbles a last loop at 0.25-0.45 s). Score line:
   PS score tense 0-12.0 (fault, ticks, pen), lift at the rails' lock (~12.4), resolve on "one" (~16.4).

## Critic round 1 (board v1, independent critic)
Critic session, 20 Dec 2026. I built no part of this reel. Board scored on what is written (grade sheet "Board, proof, draft"); no client notes on a board; no projected scores.
GRADE: STORY 7, CLARITY 6, SOUND plan 8 (board; LOOK/MOTION proof pending)
Board 13 of 20 with CLARITY under 7 = no motion proof until the board is revised and scored again. Weakest: the story's own logic (fix 1).

STORY
- S1 Y (you pressed a code on a machine and got the wrong snack: your own hands, out in the world)
- S2 Y 0.0 (bag mid-fall, display B2, ring already round the tag; see fix 8 on ring vs scratch at 0.3)
- S3 Y 0.25 ("You pressed B2. Wrong snack." 5 words, second person, action + wrong result, no jargon)
- S4 Y 0.5 (vending machine + falling bag + hook = "got the wrong snack"; but WHICH snack you wanted is not shown until the "?" at 1.6, see fix 2)
- S5 N 3.1-10.4 (the told "why" contradicts itself: line 2 and the equal "26 / 26" ticks say the tag is equally far from both rows, then line 3 says your eye picks the closest. With equal gaps proximity picks nothing; beat 4 patches it with "the bag sits higher on its coil", which is invisible at 360 px and is not what NN/g says)
- S6 Y 6.1-6.8 (0.7 s room-tone breath before "Turns out")
- S7 N 10.4-11.1 (rails start sliding at 10.4, ~0.6 s before "moves up" is spoken; line 5 lands keypad typing + coil + drop + check + a second code + a second drop, no event pinned to "one thing" within 0.15 s except the check)
- S8 Y 16.4 ("If you have to guess, the label's in the wrong place." plain and quotable; slight mismatch: the viewer did not guess, they were sure)
- S9 Y (NN/g, Harley, 2 Aug 2020, quote matches; "your eye pairs a label with whatever's closest" is a fair plain paraphrase. The PICTURE misapplies it: S5)
- S10 N (50 words in ~18.7 s of talk = ~2.7 w/s; line 4 10 words in 10.6-13.8 = 3.1 w/s, line 6 11 words in 16.3-19.6 = 3.3 w/s; times are "~" estimates, not real-voice spans, though the header says re-timed)

CLARITY
- C1 N 13.8-16.2 (display re-types twice, pairing line, B2 coil + bag drop, check pop, C2 coil + can drop, flap swing in 2.4 s; keypad at x 404-506 and tray at y 664-740 pull the eye apart)
- C2 Y (key text 36 px+ at 1080: tags 40, marks 44; the ring carries "B2". Hook size is not written, fix 8)
- C3 Y (hook 0.25-3.1 = 2.85 s for 5 words; pill 4.0 s for 4; end line 4.6 s for 11)
- C4 Y (caption pill 77 %, hook on the wall above the machine)
- C5 Y 14.0-16.2 (B2 gives the bag, C2 gives the can: the fix shown working)
- C6 Y ("label", "closest" from 6.8; "Proximity principle" only on the pill at 17.0)
- C7 N 3.1-10.4 (sound off: equal ticks say "no winner", then the pen wavers and lands on the can for no visible reason; the picture alone cannot say why you misread)
- C8 N 16.4-21.0 (the 2-line end pill sits in the caption band y 740 right on the tray flap y 664-740, covering the "keep frame" of both snacks in the tray; hook band y 120-210 ends 4 css above the machine top at 214)
- C9 N 16.4-21.0 (11 words need ~7.3 s to read twice; 4.6 s on screen)
- C10 Y ("You pressed B2 and got the bag, not the can, because the tag sat nearer the cans; put each tag tight under its own row and it can't be misread." This sentence holds only after fix 1)

SOUND plan
- So1 N (no clearance written for "B2", "closest", "one thing" or the last word; line 5 sits under key ticks x2, whirrs, two thunks, flap and a lift chord)
- So2 Y (hand cues x .55, PS g .4)  - So3 Y (every cue named on its event)  - So4 Y (stems under 6.5 dB, N14)
- So5 Y (sour two-note under the fault, lift chord on the fix, resolve at the end)  - So6 Y 0.3 (pencil-ring scratch = c3 signature)
- So7 Y 6.1-6.8 (room tone)  - So8 Y (confirm on the draft)
- So9 N 0.0-1.6, 10.4-11.8, 13.8-16.2 (whirr + thunk + scratch + flap bump + "?" pop; three clicks + PV swish + spark + C-tag drops; ticks, whirr x2, thunk x2, flap, check pop, chord: 4-7 sounds in a second)
- So10 Y (tense under the wrong drop, release from the rails locking)

FIX (8 items)
1. Make the fault match the principle: BEFORE, every rail sits nearer the row BELOW it (B rail 8 css above the can tops, 40 css under the bag row); the measure ticks read "40" up and "8" down (unequal); line 2 becomes "That tag sits closer to the cans." (7 words); beat 4 the pairing pen goes from the tag to the can in one stroke (closest wins), no waver, and drop "the bag sits higher on its coil". Then voice, picture and NN/g say the same thing (S5, C7, S9) -> Scriptwriter + Art director
2. Show what you wanted at frame 0: a teal "wanted" glow/dashed outline on the can under the B2 tag from 0.0 (finished), so "Wrong snack" is true in the 0.5 s still; cut the "?" pop at 1.6 (S4, So9) -> Art director
3. Re-time on the real voice and write the spans: at ~2.3 w/s 50 words need ~21.7 s of talk; either DUR ~23 (speed stays .88) or cut to ~44 words (line 1 voice = the hook's 5 words; fix 1 and fix 6 save more); last word 1.2-1.5 s before the end (S10) -> Scriptwriter
4. Pin payoffs on words: rails start sliding on "up" (within 0.15 s), lock by "own snack"; on line 5 only B2 -> bag, the bag lands on "one" and the check pops on "thing" (S7) -> Motion designer
5. One thing at a time after the fix: B2 -> bag on line 5 (14.0-15.0); C2 -> can alone at ~15.3-16.1, before the end line; the display types once per code (C1) -> Motion designer
6. End line and keep frame: shorten to 8 words or fewer, e.g. "If you have to guess, the label's wrong." (8), on screen 5.5 s+; move the end pill and the caption band off the tray (e.g. the wall above the machine, y 110-200, or the floor y 830-910) so both snacks in the tray stay visible (C8, C9) -> Scriptwriter + Art director
7. Thin the sound to 3 or fewer per second: beat 1 whirr + thunk + scratch only; beat 5 one click roll for the three rails + PV swish (no spark, no C-tag drop sound); beat 6 one tick roll + one thunk per drop, lift chord starts 80-120 ms after "thing" ends; write 80-120 ms clearance around "B2", "closest" and the last word (So1, So9) -> Sound designer
8. Board tidy: add `Moves:` and `Around the hero:` per Pace row (rule 11, 19 Dec), cover the missing 13.4-13.8 row and name a move every ~0.5-1.0 s in the 16.2-21.0 rest (coil idle, snack sway, cursor, sheen); frame 5 "C tags drop in" contradicts "all three rails slide up": pick one; hook size in css (56-60) and band y 120-196 so it clears the machine top by 18 css; say whether the ring is finished at 0.0 or scratched in 0.1-0.4 with the signature; the push in on line 2 and back on line 4 is two camera moves, keep one (core 6) -> Art director + Motion designer

## Critic round 2 (board v2, independent critic)
GRADE: STORY 8, CLARITY 6, SOUND plan 6 (board; LOOK/MOTION proof pending)
Critic session, 20 Dec 2026. I built no part of this reel. Scored fresh on what v2 says (grade sheet "Board, proof, draft"); no projection.
CLIENT NOTES: 0 of 0 hold (board, no draft yet). LOCKED: 0 of 0 hold (no locked list on the board yet).
Board 14 of 20 with CLARITY under 7 = revise and score again before the motion proof. Weakest: text placement and the timing chain (fixes 1 and 3).
Round 1 fixes: 1 landed (40/8, pen to the can, voice/picture/NN/g agree); 2 landed (teal glow at 0.0, "?" gone); 3 partly (spans written, but
measured at .88 while the script says .85, and the chain does not add up: see S6/S10); 4 partly (no word time for "up"; PV.draw at 13.4 is
"after the rails lock" yet "up" lands ~13.9 on the 3.10 s span); 5 partly (C2 drop 17.6-18.4 overlaps "thing"); 6 partly (8 words yes, but
the pill moved into the bottom 18 % UI zone and is up 3.9 s, not 5+); 7 partly (spark kept, 5 sounds in 17.4-18.4, the lift chord dropped);
8 landed (Moves/Around columns, one camera move, hook size, ring finished at 0.0), but it orphaned the 0.3 s signature scratch (So3).

STORY
- S1 Y (you pressed B2 on a snack machine and got the wrong snack: your own hands, in a shop)
- S2 Y 0.0 (finished: bag mid-fall, display B2, ring already round the tag, can glowing)
- S3 Y 0.25 ("You pressed B2. Wrong snack." 5 words, second person, action + wrong result, no jargon)
- S4 Y 0.5 (falling red bag + ringed tag on the cans + glowing can you wanted + hook = "wrong snack came out")
- S5 Y (moment, why annoying (the can you wanted), turn "Turns out", fix (rails up), send line: the logic now holds)
- S6 Y 6.4-7.9 (breath before "Turns out"; but on the real spans line 2 ends 6.4 (3.9 + 2.50), so the gap is 1.5 s, not the 0.9 s written, and over the board's own 1.0 s cap: fix 1)
- S7 N 12.4-18.4 ("up" has no measured word time; draw at 13.4 "after the lock" comes before "up" (~13.9 on the span); the C2 drop 17.6 lands on "thing" with the check)
- S8 Y ("If you have to guess, the label's wrong." plain, quotable, 8 words)
- S9 Y (NN/g, Harley, 2 Aug 2020; the voice claims only proximity grouping)
- S10 N (47 words fine on average, but line 6 starts 19.0 + 3.20 s span = last word ~22.2, not the ~21.4 written; DUR 22.9 leaves 0.7 s, under 1.2-1.5. Spans were read at .88, the script says .85 (~3.5 % longer again))

CLARITY
- C1 N 16.2-18.4 (keypad (x 404-506) -> tag-bag line -> tray (y 690-760) on "one" -> check on the tag on "thing" -> keypad types C2 -> tray again: the eye ping-pongs four places in ~1.2 s)
- C2 Y (hook 80/112 px at 1080, tags 40, ticks 44, end line 72, NN/g pill 44)
- C3 Y (hook 3.65 s for 5 words; end line 3.9 s for 8; pill 3.3 s for 4)
- C4 N 19.0-22.9 (end pill y 800-870 sits in the bottom 18 % (y > 787 css) under Instagram's caption UI; keypad and display run to x 506, inside the 40 css button column (x > 500); NN/g pill "at the top" has no y)
- C5 Y 16.2-18.4 (B2 gives the bag, C2 gives the can: shown working)
- C6 Y ("label", "closest" from 7.9, after the turn word; "Proximity principle" only on the pill, and the ticks/pen explain it)
- C7 Y (sound off: ringed tag on the cans, 40/8 ticks, pen to the can, rails up, B2 -> bag; live captions lines 2-6)
- C8 N 0.8-22.9 (caption pill at y 740 lies inside the tray y 690-760 where the dropped snacks rest; end pill 800-870 straddles the machine bottom (820) and floor line (830); unclear whether the line-6 live caption at 740 also shows under the end pill = two text pills stacked)
- C9 N 19.0-22.9 (8 words read twice need ~5 s; 3.9 s on screen; the board's "read twice" is not true at these times)
- C10 Y ("You pressed B2 and got crisps instead of the can because the tag sat nearer the cans; move each tag up under its own row and B2 means one thing.")

SOUND plan
- So1 N 0.8, 16.2 (the bag thunk at 0.8 lands on the spoken "B2" (~0.6-1.0); "keys light" with key ticks on "Now B2"; both break the 80-120 ms clearance the plan writes)
- So2 Y (PS g .4, hand cues x .55, voice leads)
- So3 N 0.3 (signature pencil-ring scratch at 0.3 has no picture event: the ring is finished at 0.0 with no scratch-in)
- So4 Y (stems under 6.5 dB, N14)
- So5 N (no score line: the sour two-note first comes at 3.9, not under the fault 0-3.9; no lift named on "Turns out" or on the rails lock; only a chime and a resolve chord at the end)
- So6 Y 0.3 (signature present once; see So3)
- So7 Y 6.4-7.9 (room tone in the breath)
- So8 Y (loudness/mono confirmed on the draft)
- So9 N 17.4-18.4 (bag thunk, chime, C2 key ticks, whirr, can thunk = 5 in a second; beat 5 still lists click + swish + spark)
- So10 Y (sour under the fault, chime/resolve on the fix: tension then release on paper)

FIX (6 items, carry into the build)
1. Re-time on the real voice at the render speed (rerun voicecheck at .85, or set .88) and write word times for "B2", "closest", "up", "one", "thing" and the last word. Chain: gaps 0.6 s, breath 0.9 s exactly (e.g. L1 0.2-3.2, L2 3.8-6.3, L3 7.2-10.9, L4 11.5-14.6, L5 15.3-17.4, L6 18.0-21.2, DUR ~22.6); end line up from L6's first word, ~4.6 s+ (S6, S10, C9) -> Scriptwriter
2. Pin line 4 on the measured "up": rails start within 0.15 s of it, lock by "snack"; PV.draw starts 0.1 s after the lock and ends where the GRASP starts; write the times (S7) -> Motion designer
3. Text out of the UI zones: nothing below y 787 css or right of x 500 (machine x 22-498, keypad panel inside it); end line on the wall in the hook band y 120-200 (the hook is long gone), the line-6 live caption IS that line (no second pill); NN/g pill in the caption band; tray moved up so its bottom sits 14 css+ above the caption pill top (C4, C8) -> Art director
4. One place at a time in line 5: keys light on "Now B2", then everything stays in row B: coil turns on "one", check pops on the tag on "thing", the bag lands just after the word; display types C2 and the can drops alone in the 0.6 s gap before line 6 (C1, S7) -> Motion designer
5. Sound clearance and count: no effect within 80-120 ms of spoken "B2" (move the 0.8 thunk after the word or under it at -6 dB), key ticks before "Now B2", not on it; drop the beat-5 spark; at most 3 sounds in any second of 16.2-18.0 (whirr, thunk, chime 80-120 ms after "thing"); C2 = one tick roll + one thunk (So1, So9) -> Sound designer
6. Give the signature an event and write the score: the pencil scratch goes on the first measure tick (~4.0 s) or on a 0.15 s ring flick at 0.3; a sour bed under 0.0-3.8, a lift on "Turns out" (~7.2) or the rails lock, the resolve on the end line, each with its time (So3, So5) -> Sound designer

## Critic round 3 (board v2.1, independent critic)
GRADE: STORY 8, CLARITY 8, SOUND plan 9 (board v2.1; LOOK/MOTION proof pending). Board 16 of 20, both layers 7+ = go to the motion proof.
Critic session, 20 Dec 2026. I built no part of this reel. Scored fresh on what v2.1 + v2 say; no projection.
CLIENT NOTES: 0 of 0 hold (board, no draft yet). LOCKED: 0 of 0 hold (no locked list on the board yet).
Round 2 fixes: 2 landed (rule: rails on measured "up", draw 0.1 s after lock); 3 landed for the keypad, end line and tray; 4 landed for row B;
5 and 6 landed (no spark, clearance rule, signature = ring wobble 0.25-0.45, score line). 1 partly: on v2.1's own spans (.88 x1.035 = 3.06 /
2.59 / 3.83 / 3.21 / 2.24 / 3.31 s) the voice.at chain gives gaps 0.34 / breath 1.36 / 0.57 / 0.24 / 0.41 s, not "~0.6 / 0.9"; the frame,
pace and score-line times are still the v2 ones (3.9, 7.9, 12.4, 16.2, 19.0).

STORY
- S1 Y (you pressed B2 on a snack machine, wrong snack)
- S2 Y 0.0 (finished: bag mid-fall, display B2, ring on the tag, can glowing)
- S3 Y 0.2 (5-word second-person hook, no jargon)
- S4 Y 0.5 (falling bag + ringed tag on the cans + glowing can = wrong snack)
- S5 Y (moment, annoyance, "Turns out", rails up, send line; 40/8 ticks match NN/g)
- S6 N 6.2-7.55 (breath 1.36 s on v2.1's own numbers, over the 1.0 s cap; written as 0.9)
- S7 N 17.3 (C2 drop starts while "thing" (ends ~17.64) is spoken and the check pops: the round 2 clash again)
- S8 Y ("If you have to guess, the label's wrong." 8 words)
- S9 Y (NN/g, Harley, 2 Aug 2020; voice claims only proximity)
- S10 Y (47 words, last word ~21.4, DUR 22.6 = 1.24 s; ~2.1 w/s)

CLARITY
- C1 Y (line 5 stays in row B: keys, coil, bag, check)
- C2 Y (hook 80/112 px, tags 40, ticks 44, end line 72 at 1080)
- C3 Y (hook 3+ s for 5 words, end line 4.4 s for 8)
- C4 Y (no text below y 787 or past x 500; keypad x 388-488)
- C5 Y (B2 -> bag, C2 -> can shown working)
- C6 Y ("label", "closest" after the turn; term only on the pill)
- C7 Y (sound off: ring, 40/8, pen to the can, rails up, drops)
- C8 N 18.2-22.6 (NN/g pill at y 214 sits on the machine top edge (214): touches at rest; v2.1 does not say whether line 6's live caption also shows at 740 under the end line = the same text twice)
- C9 N 18.2-22.6 (4.4 s for 8 words, under the ~4.6 s read-twice asked in round 2; starts after L6's first word)
- C10 Y ("You got the crisps because the tag sat nearer the cans; put each tag under its own row and B2 means one thing.")

SOUND plan
- So1 Y (no effect within 100 ms of "B2"; ticks before "Now"; see fix 4 on the 0.95 wording)  - So2 Y  - So3 Y 0.25-0.45 (ring wobble = scratch)
- So4 Y  - So5 Y (tense 0-12, lift at lock, resolve on "one"; times to move with fix 1)  - So6 Y 0.3  - So7 Y  - So8 Y
- So9 N 17.0-18.0 (beat 6 still lists ticks, whirr, thunk, chime, thunk; v2.1 says tick roll, whirr, thunk; with the C2 roll + thunk at 17.3-17.9 that is 4-5 in one second)
- So10 Y

FIX (4 items, carry into the build)
1. One true chain (gaps 0.6, breath 0.9): voice.at 0.2 / 3.86 / 7.35 / 11.78 / 15.59 / 18.43, DUR 23.0 (last word ~21.74, 1.26 s); end line up from 18.43 (4.6 s); move the frame, pace and score-line times onto it; draft-local writes word times for "B2", "closest", "up", "one", "thing", "wrong" (S6, C9) -> Scriptwriter
2. C2 after "thing": display types C2 at the end of "thing" +0.1 s, can drops 17.9-18.6 (under "If you have", no key word); check chime 80-120 ms after "thing"; C2 = one tick roll + one thunk; one sound list for beat 6, max 3 a second (S7, So9) -> Motion designer + Sound designer
3. NN/g pill off the machine top: into the caption band at y 740 (free once line 6 has no live caption); write that line 6 shows only as the end line, no caption at 740 (C8) -> Art director
4. Bag hit and thunk move together: the bag reaches the flap 100+ ms after the measured end of "B2" (not "0.95 if B2 lands there"), thunk on that frame (So1) -> Motion designer + Sound designer

Hand-off (Critic, 20 Dec 2026): board v2.1 scored 16 of 20 + SOUND plan 9; go to the motion proof with fixes 1-4 carried in. LOCKED: 0 of 0 hold.
