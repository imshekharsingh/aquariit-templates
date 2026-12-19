# showreel-c3-parking-signs: STORYBOARD v1 (19 Dec 2026, Turns Out day-ahead build, posts Sun 20 Dec 14:00 IST)

## Idea in one line
You parked under a pole of four stacked parking signs, read them, and still got a ticket. Turns out one sign can say it all: a week grid,
days across, hours down, green = park, red = don't. Los Angeles put 100 signs like it up in a 2015 pilot.

## Topic test, safety, fact
- Topic (core 1): a thing the viewer DID with their own hands out in the world (parked the car) and got wrong (a ticket). Fresh: no parking-sign
  topic in captions.json, c3-queue or review/. A sign on a street pole (the routine's object list). Sibling of winners push-door / lift-buttons /
  fuel-arrow ("not your fault, the thing is badly designed").
- Safety: no people, no hands, no figures, no real brands. Signs are invented generic wording (not a copy of any city's sign). No person named
  on screen or in the voice (the designer and the officials are living: not named anywhere).
- Facts (read 19 Dec 2026 via WebFetch):
  - NPR, 6 Apr 2015, "How Do You Like Los Angeles' New Parking Signs?": one spot could carry "seven or eight parking signs", stacked in towers;
    the new sign is a grid with a column for each day, colour-coded hour by hour; green means you can park, red means you can't; 100 signs
    in a small section of downtown LA (Spring Street) for a six-month trial.
  - LAist, Apr 2015, "Simple parking signs going up": colour-coded grids that mark when it is OK and not OK to park in green and red; 100 signs
    on Main and Spring Streets between 2nd and 9th; a City Council pilot.
  - Voice claims only: four signs on one pole (our drawn example), one grid sign, days across / hours down, green park / red don't,
    "Los Angeles tested it in 2015". No claim about results.

## Hook (core 2, storyboard-first 8)
`Hook:` "You parked. Still got a *ticket.*" (6 words; "ticket." italic vermilion, 58 px css = 116 at 1080). Second person, the physical action,
the wrong result, zero jargon ("grid", "sign design" arrive after 6.7 s).
`Opening count:` at 1.5 s = 3 things: your car at the kerb with the vermilion ticket under its wiper, the tower of 4 signs, the hook.

## Script v1 (43 words, speed .9 then re-timed on the real voice)
1. "You parked. Still got a ticket." (0.2)  = the hook words; live captions OFF for line 1
2. "Four signs, one pole. Which one counts right now?" (~2.6)
   breath 0.7 s (room tone)
3. "Turns out, one sign can say it all." (~6.8)
4. "Days across, hours down. Green, park. Red, don't." (~9.6)
5. "Los Angeles tested it in 2015." (~13.6)
6. "Parking shouldn't need a law degree." (~16.0)  = the end line on screen, same words; last word ~18.0, DUR ~19.4

## World (540 x 960 css, street level, still camera with a 1 % breathe; house look c3-daylight-stone)
- Back: a stone building wall (#ece8df -> #ddd7cb) with a bronze-framed shop window (warm interior #fbeccb, soft shelves), a dark bronze
  awning soffit across the top (y 0-100) with three warm lamps; a street clock on a bracket at the left, face cream, reads "TUE 9:10"
  (Inter Tight 800, 22 px css) = WHEN, the clue the viewer needs.
- Pavement: stone slabs with soft joints (y 640-960), a kerb edge (y 700, bronze-grey), road strip below.
- HERO 1 (0-6.7 s): the sign pole (dark bronze, x 372, y 150-700) carrying 4 white signs (230 x 96 css each, y 170-610, 12 px gaps), each with
  a coloured first line and two ink lines, all text 18 px css or more (36 at 1080):
  1. NO PARKING / 8AM-10AM / TUESDAY (vermilion head)    2. 2 HOUR PARKING / 8AM-6PM / MON-SAT (teal head)
  3. NO STOPPING / 4PM-7PM / MON-FRI (vermilion head)    4. PERMIT ONLY / AFTER 6PM / ZONE B (ink head)
- HERO 2 (6.7 s on): the grid sign in the SAME spot, larger (300 x 430 css, x 222-522, y 170-600): white plate, bronze rim, "PARKING" head,
  7 day columns (M T W T F S S, 20 px css), hour rows 8AM ... 8PM (labels 18 px css, every 2 h), cells teal (park) and vermilion (no):
  Tue 8-10 red, Mon-Fri 4-7 red, after 6 PM permit = ink hatch (one cell band), rest teal.
- YOUR CAR: profile, facing left, dark bronze (the fuel-arrow car body, scale .8), parked at the kerb x 0-350, y 560-704, its windscreen
  under the tower's lower left. TICKET: a vermilion slip under the wiper (26 x 40 css), fluttering.
- Caption pill y 77 % (740), below the car roof and the kerb; hook y 110-210 over the soffit edge on a cream band.

## Frames (no cut, no fade, no pan: the hero changes in its spot)
| # | Time | Voice | Hero spot | What arrives / transforms | Out |
|---|------|-------|-----------|---------------------------|-----|
| 1 | 0.0-2.6 | 1 | car + ticket, tower beside | 0.0 FINISHED: the ticket is already under the wiper, flapping in a breeze (paper flutter), a vermilion pencil ring around it; 0.25 hook; 1.2 the ticket gives one big flap and the car settles | the ring fades as line 2 starts |
| 2 | 2.6-6.1 | 2 | the tower | "Four signs": a warm reading light runs down the tower, each sign tips 3 deg and back as it is read (4 ticks, 0.35 s apart); "one pole": the pole glints; "right now?": the street clock lights, its minute hand ticks to 9:10, and two signs flash at once (sign 1 vermilion, sign 2 teal) = they disagree | the signs keep a faint quiver |
| 3 | 6.1-6.8 | breath | the tower | everything goes still, the clock's light holds | - |
| 4 | 6.8-9.3 | 3 | tower -> grid | 6.9 the 4 signs slide down the pole and stack into one plate (0.5 s, follow-through bump); the stack dims, 7.4 PV.draw: a light pen traces the grid sign's outline and key edges (0.55 s), white fills from the top-left key side, one specular sweep, settle + bloom, the world dims to 85 % only; cells stay blank | grid settled at ~8.4 = GRASP 8.4-9.5 |
| 5 | 9.3-13.4 | 4 | the grid | "Days across": day letters light left to right (7 ticks); "hours down": hour labels light top to bottom; "Green, park": the teal cells fill in one wave; "Red, don't": the red cells fill, then a white "NOW" bar drops onto Tue 9:10 and lands in RED (pop, ring) = the aha, held 1.0 s (GRASP, slowest beat); the ticket on the car pulses once in answer | the clock and the NOW bar share one light |
| 6 | 13.4-15.8 | 5 | grid + car | 13.6 a small cream pill "Los Angeles · 2015 pilot" drops in under the grid (PV.drop, 22 px css); 14.2 the car starts, the ticket peels off the wiper and flutters up out of frame, the car rolls out left (1.2 s, ease, wheels turn) | the empty kerb |
| 7 | 15.8-19.4 | 6 | grid, empty kerb | 16.0 end line "Parking shouldn't need a law degree." on the white pill (40 px css, 2 lines max); the grid's Tue column breathes; hold to the end | rest on the line |

## Pace (rule 11)
| time | kind | eye takes in | hero | side pieces | voice |
|---|---|---|---|---|---|
| 0.0-2.4 | GRASP (fault) | a ticket on your car under a tower of signs | car + tower still, large | ticket flutter only | talking |
| 2.4-6.1 | FLOW | four signs, which one counts? | tower, signs tip as read | reading light, clock | talking |
| 6.1-6.8 | breath | stillness | tower | quiet | pause 0.7 s |
| 6.8-8.4 | FLOW, draw 0.55 s | signs stack, grid drawn | grid draws in the tower's spot | world dims to 85 % | talking |
| 8.4-9.5 | GRASP (turn) | one sign | grid still, blank cells | quiet | end of line 3, pause |
| 9.5-11.9 | FLOW | days, hours, green | grid fills | label ticks | talking |
| 11.9-13.4 | GRASP (aha) | NOW lands in red | grid still | ticket pulse | "Red, don't." + pause |
| 13.4-15.8 | FLOW | LA 2015, the car leaves | grid | pill drop, ticket flies, car rolls | talking |
| 15.8-19.4 | hold + end line | the send-worthy line | grid | Tue column breathes | last line, then 1.4 s silence |
Read time: hook 6 words 0.0-2.6 (needs 2.5 s); sign text is set dressing read by the light, not by the viewer; pill 4 words 13.6-19.4 (needs 1.8 s);
end line 6 words 16.0-19.4 (needs 2.5 s).

## Roles (7a)
- the street clock = WHEN (the clue that makes one sign count), then shares the NOW light with the grid;
- the ticket = the fault made visible; it answers the aha with a pulse and leaves with the car (the fix undoes it);
- the reading light = the eye going sign to sign (why it is annoying);
- the LA pill = the fact's source, one line.
No decorative tiles.

## Code acts (7b): no code. The NOW bar ACTS: it falls onto the grid at Tue 9:10, lands in red, and its light reaches the ticket.

## Kit pieces (rule 9) and today's audit (19 Dec 09:00)
- K1 scene light: the grid is the light while it draws (bloom on the wall and the car roof); the lamps under the soffit pool on the pavement.
- K2 code that acts: no code line; the NOW bar is the acting token (PT-style flight from the clock to the cell).
- K3 colour + edge polish: PC.use = house look c3-daylight-stone; edge polish on the pole and the grid rim.
- K11 VFX hero draw (today's kit piece, required): PV.draw on the grid sign at ~7.4 s (after 1.5 s, one draw, trace .55 s, from 'top'), the next
  GRASP at its t1. PV.drop (today's livelier drop-in) on the LA pill. PV.cues() in the hand cues.
- `Ref patterns:` RS-48-1 (doubt then show the use: the four-sign tower is the doubt, the grid shows the use), core 4 VFX draw.

## Direction per beat (rule 10)
1. movement: ticket flutter (2-3 Hz, damped bursts), car idle settle; light: brightest = the ticket's vermilion; sound: paper flutter + soft tick.
2. movement: sign tips 3 deg with overshoot, 0.35 s apart; clock hand tick; light: the reading light on each sign; sound: 4 soft taps rising, clock tick, a sour two-note when signs 1 and 2 flash.
3. stillness 0.7 s; sound: room tone only.
4. movement: signs slide down and stack (gravity, bump), PV.draw; light: pen tip then the plate; sound: slide + clack, PV swish + spark.
5. movement: label ticks, cell waves (teal left to right, red top to bottom), NOW bar drop with a 4 % overshoot; light: the cells being named; sound: soft ticks, a lift chord on green, one low knock + chime when NOW lands in red.
6. movement: pill drop (PV.drop), ticket peel and flutter up, car roll with wheel spin; sound: drop snap, paper whoosh, engine-free roll hush.
7. movement: pill rise, Tue column breath; sound: resolve chord, room tone.

## Colour story (house look c3-daylight-stone, no wait)
Stone ground #e9e5dc / #e0dbd1 / #d2ccc1, hero dark bronze #3a332d -> #1e1a17 (pole, car, grid rim) with rim #e2c9a0, sign plates white #ffffff
with cream shade #f3efe6, fault vermilion #c4452f (ticket, red cells, hook word), fix teal #1f8a74 (green cells, park), ink #17150F, warm lamp
#fff6dc. Three families: stone, bronze, one accent at a time (vermilion in the fault, teal + vermilion only inside the grid as its meaning).

## Motion and sound plan
Still camera (1 % breathe); ~13 moves / 10 s; no dead hold over 1.5 s outside the grasp beats. Kit sound score tense (1-2) -> lift (from the draw)
-> resolve (from the NOW landing). PS.on({ g: .4 }) (fuel-arrow lesson: the score accent is the loud one); hand cues x .55; bed under the voice;
effects measured as stems (N14) under 6.5 dB. Channel signature: the pencil-ring scratch on the ticket at 0.3 s.

## Checks it must meet
Frame 0 finished and mid-fault; hook by 0.5 s; text 36 px+ at 1080 (sign lines 18 px css); one fix; the term ("grid") after the turn;
caption band clear of the car; 18-20 s; last word 1.2-1.5 s before the end; nothing touches the pole/sign edges at rest.

## Critic round 1 (board v1, independent critic)
Critic session, 19 Dec 2026. I built no part of this reel. Board scored on what is written (grade sheet "Board, proof, draft"); no client notes on a board.
GRADE: STORY 8, CLARITY 8, SOUND plan 8 (board; LOOK/MOTION proof pending)
Board 16 of 20 with no layer under 7 = the motion proof may go ahead (storyboard-first 12) once fixes 1-3 are in the board; build needs proof LOOK + MOTION 16+.

STORY
- S1 Y (you parked, you got the ticket; physical, out in the world)
- S2 Y 0.0 (car, ticket under the wiper, tower all finished; see fix 6 on the ring)
- S3 Y 0.25 ("You parked. Still got a ticket." 6 words, second person, action + wrong result, no jargon)
- S4 Y 0.5 (vermilion slip on a windscreen under a sign tower + the hook: "parking ticket under confusing signs")
- S5 Y (ticket / four signs which one / breath + "one sign" / NOW in red / law-degree line)
- S6 Y 6.1-6.8 (0.7 s room-tone breath)
- S7 N 11.9-13.4 (NOW bar drops AFTER the red fill, tied to no word; the aha is not pinned to "don't")
- S8 Y 16.0 ("Parking shouldn't need a law degree." quotable)
- S9 Y (NPR 6 Apr 2015: day columns, hour colours, green park / red not, 100-sign trial; LAist: City Council pilot, 2015. Voice claims only those; "four signs" is our drawn example, NPR says up to seven or eight)
- S10 N 6.8-9.3 (line 3, 8 words, cannot end by 9.3 at speed .9: needs ~3.4 s; overall 44 spoken words in ~17.1 s of talk = ~2.6 w/s, over ~2.3)

CLARITY
- C1 N 13.6-15.8 (LA pill drop, ticket fly-up and the car rolling out all at once under line 5; the car's big move wins the eye over the fact)
- C2 Y (hook 116 px at 1080; NOW in red is a colour read; key text 36 px+)
- C3 Y (pill 5.8 s, end line 3.4 s; hook 0.25-2.6 = 2.35 s is 0.15 s under 2.5, nobody would notice, tidy in fix 6)
- C4 Y (caption pill 77 %; hook top 110 css = 220/1920 sits 30 px above the c3 text lane top, fixed with fix 3)
- C5 Y 12.6 (NOW lands in red: the answer is shown, not said)
- C6 Y ("grid"/days/hours only after the turn; never spoken as a term)
- C7 Y (sound off: two signs flash different colours, clock lit, grid, NOW in red, captions carry the rest)
- C8 N 0.0-14.2 (as written the grid x 222-522 y 170-600 and sign 4 y 514-610 overlap the car x 0-350 y 560-704 in x 222-350; hook band y 110-210 covers sign 1's top at y 170)
- C9 Y 16.0-19.4 (6 words, 3.4 s, readable twice)
- C10 Y ("You got a ticket under four stacked signs; one colour grid of days and hours shows at a glance you can't park now, and LA tried it in 2015.")

SOUND plan
- So1 N (no clearance written for key words: sour two-note on "right now?", knock + chime on the NOW landing at "don't")
- So2 Y (bed under the voice, hand cues x .55)  - So3 Y (every cue named on its picture event)  - So4 Y (stems under 6.5 dB, PS g .4)
- So5 Y (tense 1-2, lift from the draw, resolve on NOW)  - So6 Y 0.3 (red pencil-ring scratch = c3 signature, rules-c3 C3)
- So7 Y 6.1-6.8 (room tone in the breath)  - So8 Y (output gate; confirm on the draft)
- So9 N 4.0-6.1 and 6.9-8.0 (4 taps 0.35 s apart + clock tick + sour two-note; slide + clack + swish + spark: 4-5 sounds in a second)
- So10 Y (tense under the tower, release from the NOW landing)

FIX (6 items)
1. Re-time on the real voice before the proof: line 3 runs ~6.8-10.2 at speed .9, so the turn GRASP moves to ~10.2-11.0 (voice silent, grid still), lines 4-6 shift ~+0.9 s, DUR ~20.3 with the last word 1.2-1.5 s before the end; update Frames and Pace rows to the measured times (S10, M1) -> Scriptwriter
2. Pin the aha on its word: red cells fill on "Red", the NOW bar lands within 0.15 s of "don't", holds 1.0 s+; the knock + chime start 80-120 ms after "don't" ends so the word stays clear (S7, So1) -> Motion designer + Sound designer
3. Fix the layout clash with numbers: hook band y 125-215 css; tower and grid both y 235-540 (signs 4 x 70 + 3 x 10 gaps; grid 300 x 305); 16 css+ clear between grid/sign bottoms and the car body in x 222-350; street clock placed at y 230+ so the hook never covers it (C8, C4) -> Art director
4. One thing moves at a time in frame 6: the LA pill drops alone at 13.6 (car still) and replaces line 5's live caption (no double text); the car rolls out after the pill's 1.8 s read, ~15.4-16.4, before the end line. Drop the ticket peeling off and flying away: the grid does not cancel a ticket; let the car leave with it (C1) -> Art director + Motion designer
5. Thin the sound: beat 2 = one soft rising tick per sign under the reading light (no separate clock tick), sour two-note after "now?" ends, not on it; beat 4 = slide + PV swish only (drop the clack and the spark). At most 3 element sounds in any second (So9, So1) -> Sound designer
6. Small board tidy-ups: hook up 0.25-2.8 s (2.5 s read); say whether the pencil ring is there at 0.0 or scratched in at 0.1-0.4 with the signature (car, ticket and tower stay finished at 0.0); grid rule for Mon-Fri 6-7 PM (red wins over the permit hatch) so the grid matches the four signs (C3, S2) -> Art director

# BOARD v1.1 (19 Dec ~11:45 IST): everything above stands except these lines (critic round 1 fixes 1-6)

## Script v1.1 (41 words, speed .85; spans from the Voice check sample run 50449435799 at .9 x 1.06)
1. "You parked. Still got a ticket." (at 0.2, spoken 0.3-2.5)  = hook words, hook up to 2.8
2. "Four signs. Which one counts right now?" (at 2.8, ~2.9-5.9; "one pole" cut)
   breath 0.6 s (5.9-6.5), room tone
3. "Turns out, one sign can say it all." (at 6.5, ~6.6-9.2)
   pause 0.7 s = the turn GRASP on the drawn grid (9.2-9.9)
4. "Days across, hours down. Green, park. Red, don't." (at 9.9, ~10.0-14.2; "don't" ~13.9-14.2)
   aha hold 0.8 s (14.2-15.0): NOW lands in red within 0.15 s of "don't"
5. "Los Angeles tested it in 2015." (at 15.0, ~15.1-17.9) = the LA pill replaces line 5's live caption
6. "Parking shouldn't need a law degree." (at 18.2, ~18.3-20.6) = the end line; DUR 22.0 (last word 1.4 s before the end), max_len 23

## Layout v1.1 (fix 3)
Hook band y 125-215 (on the wall below the soffit). Tower and grid y 228-552 (signs 230 x 72 css, 3 lines of 18 px; grid 300 x 324).
Car roof at y 572 (20 px clear), wheels on the kerb y 700; caption pill y 740. Street clock x 36-150, y 250-372 (left, clear of the tower).

## Frames v1.1 (by line; same beats as v1)
- 0.0 the vermilion pencil ring is ALREADY round the ticket at frame 0 (finished frame; the scratch sound is the signature at 0.05).
- Line 2: reading light tips the 4 signs (0.3 s apart from "Four"); "right now?": the clock lights; AFTER "now?" ends, signs 1 and 2 flash together + the sour two-note.
- Line 3: 6.7 the signs slide down and stack (0.5 s); 7.3 PV.draw on the grid (trace .55, from top), settled ~8.6; GRASP 8.6-9.9 (blank grid, quiet).
- Line 4: days light on "across", hours on "down", teal wave on "Green, park", red cells on "Red", the NOW bar drops from the clock and lands in Tue 8-10 red ON "don't"; knock + chime start 0.1 s after the word ends; hold to 15.0.
- Line 5: the LA pill drops alone at 15.1 (PV.drop) under the grid. Line 6: the car rolls out left 18.0-19.0 (one move); the ticket stays on it (the grid doesn't cancel a ticket). End line 18.3 to the end.
- Grid: Mon-Fri 4-7 PM red (fix 6), Tue 8-10 AM red, Sat-Sun and the rest teal; no permit band.

## Sound v1.1 (fix 5)
At most 3 effect sounds in any second: beat 2 = 4 soft taps (0.3 s apart) + clock tick only; the sour two-note after "now?"; beat 4 = slide clack + PV swish + spark (spread over 1.3 s), nothing else.

## Critic round 2 (motion proof, independent critic)
Critic session, 19 Dec 2026. I built no part of this reel. Clips proof-turn (6.2-10.4) and proof-aha (11.4-14.8), silent, fake even-paced voice (sync not judged).
Watched at 360 px every 3rd frame first, then full size only to locate. Side still (aha f0090 vs fuel-arrow reference): /tmp/critic2/side-proof.jpg (not committed).
GRADE: LOOK 7, MOTION 7 (proof)

LOOK
- L1 Y (each frame one poster: tower, then the grid sign as the one hero)
- L2 Y (c3-daylight-stone as set: stone wall, soffit lamps, bronze car, shop window)
- L3 Y (teal + vermilion only inside the grid as meaning; ticket the only other accent)
- L4 N 8.0-14.8 (grid plate reads as a flat white card at 360: no contact shadow on wall or pole, no key-side gradient, no visible specular)
- L5 Y (clock, car + ticket, caption; 3 side pieces, each with a job)
- L6 Y (clean ground, no bands)
- L7 N 7.33-7.47 (the old stacked plate "PERMIT ONLY / ZONE B" shows under the half-drawn grid, centre of frame, on the hero)
- L8 Y (day letters, hour labels and NOW tag 36 px+ at 1080, strong contrast)
- L9 N 13.2-14.8 (NOW tag sits on the "10" hour label and hides it at rest; NOW bar overlaps the Mon cell edge)
- L10 Y (would sit next to fuel-arrow; weaker: the reference dims the world and pushes to its hero at the aha, ours keeps a mid-size flat plate with no focus light)

MOTION
- M1 Y (turn: blank grid still, side pieces quiet; aha: NOW lands ~13.3 and holds to 14.8; note the blank hold is 7.9-10.1 = 2.2 s in the proof, planned 1.3 s)
- M2 Y (signs slide and stack with a bump; cell waves eased)
- M3 Y (tower collapses into the plate and the grid draws in the same spot: no cut, fade or pan)
- M4 N 12.9-13.4 (NOW "travel" is a ~30 css white dash for ~0.2 s, invisible at 360; reaction is a faint ring; no ticket pulse seen)
- M5 N 7.3-8.0 and 12.5-13.4 (pen is a thin teal line, not the brightest spot; on "Red, don't" nothing brightens, the clock never lights; the white plate is the brightest thing throughout)
- M6 Y (outside the grasps something moves every <1.5 s)
- M7 N 7.30-7.40 (the PARKING head bar appears as a floating dark strip above the old plate, then the body wipes in: a jump on the hero at full speed)
- M8 Y (grid fills by day/hour, NOW lands in a red cell: the mechanism is shown)
- M9 Y (word-by-word captions; timing judged on the real voice)
- M10 board Y (rest on "Parking shouldn't need a law degree.")
SEEN ONLY FRAME BY FRAME: stacked header slivers 6.85-6.90 as the signs merge; NOW dash first appears above the clock from nothing (~12.9).

FIX (6 items)
1. Make the aha read at 360 px: NOW bar the full Tue cell width (~38 css, 12 css tall, white with ink rim), launched from the clock which lights on "right" (warm glow 1.3x), 0.45 s arc with a light trail; on landing the Tue red cell flashes brighter, ring holds 1.0 s, rest of grid dims to 80 %, ticket pulses +0.1 s; NOW tag left of the hour labels so "10" stays visible (M4, M5, L9) -> Motion designer
2. Kill the show-through 7.33-7.47: the stacked plate shrinks into the pen's start point (0.15 s) before the grid body fills; the PARKING head draws attached to the body, no floating strip at 7.3 (L7, M7) -> Motion designer
3. The collapsed stack 6.9-7.3 reads "PERMIT ONLY / ZONE B" (sign 4 wins): fade all sign text during the slide so the stacked plate is blank before the draw -> Motion designer
4. VFX draw per core 4: pen tip warm white glow ~24 css as the brightest spot, one specular sweep and a bloom the wall catches, world dim to 85 % visible; remove the 3 teal key-edge lines left across the blank grid 7.4-8.6 (if K11 itself draws this thin, report to the owner chat and fix the kit, do not switch it off) (M5) -> Motion designer
5. Hero material: contact shadow of the plate on wall and pole (6-10 css offset, ~25 % ink), cream gradient from the key side, rim highlight on the bronze edge; consider 330 css wide (L4, L10) -> Art director
6. Grid must match sign 1: Tue 8-10 AM = two red hour rows (the proof shows one red Tue cell); on the real voice trim the blank turn hold to the planned 8.6-9.9 and light the days on "across" -> Art director + Motion designer

## Critic round 3 (motion proof round 2, independent critic)
Critic session, 19 Dec 2026. I built no part of this reel. Clips proof-turn (6.2-10.4) and proof-aha (11.4-14.8), silent, fake even-paced voice (sync and turn-hold length not judged).
Watched at 360 px every 3rd frame (every 2nd through the draw and the landing), full size only to locate. Round 2 fixes: 3 and 6 done, 5 mostly (key-side gradient, dark rim, faint wall shadow), 1 and 2 and 4 part done (see below).
GRADE: LOOK 9, MOTION 8 (proof r2)

LOOK
- L1 Y (one poster per frame; the larger plate now owns the frame from 7.6)
- L2 Y (c3-daylight-stone as set)
- L3 Y (teal + vermilion only as meaning; but see fix 1: the hottest red sits in Tue 4-7 PM, not under NOW)
- L4 Y 7.6-14.8 (dark rim, cream key-side gradient, faint wall shadow under the plate; reads as an object at 360, shadow still weak)
- L5 Y (clock, car + ticket, caption, NOW tag)
- L6 Y (clean ground; the 75 % dim reads as light, no bands)
- L7 Y (no show-through of the old plate under the draw; sign text gone before the stack lands)
- L8 Y (NOW tag ~38 px type, hour labels and day letters 36 px+)
- L9 N 13.6-14.8 (NOW tag's right edge touches the plate frame, 0-2 px gap)
- L10 Y (would sit beside the rated reference; weaker: the draw has no light event, a thin gold trace and a tiny pen dot)

MOTION
- M1 Y (blank grid holds still and large from 7.6, side pieces quiet; aha holds from ~13.5)
- M2 Y (stack slide with bump, left-to-right fill, eased cell waves, arc of the NOW bar)
- M3 N 6.87-7.17 (the stacked plate dissolves see-through, pole showing through it, then the pole stands empty ~0.25 s before the new plate wipes in: a fade-out and gap, not a hand-over)
- M4 Y 13.33-13.9 (clock -> NOW bar arc with trail -> white flash, ring, grid dims)
- M5 N 6.95-7.5 (pen tip ~9 px at 1080; the white plate wipe and gold edge are brighter, the pen never leads the eye)
- M6 Y (faint cells rise in the blank hold; something lives every <1.5 s outside the grasps)
- M7 Y (no pop or jump at full speed)
- M8 Y (days, hours, green, red, NOW in a red Tue 8-10 cell: the mechanism works)
- M9 Y (word-by-word captions; timing judged on the real voice)
- M10 board Y
SEEN ONLY FRAME BY FRAME: sign 4's text fades last (6.6-6.7); the NOW bar first sits on the clock face (13.20-13.27) before it leaves.

FIX (5 items)
1. The answer must be the hottest red: after the white flash the Tue 8-10 cells stay salmon to 14.8 while Tue 4-7 PM (kept bright with the Tue column) is the deepest red. Return Tue 8-10 to full vermilion within 0.25 s of the flash, dim Tue 4-7 PM with the rest, warm the ring's teal halo (S7, C2) -> Motion designer
2. Hand-over 6.87-7.17: no dissolve and no empty pole. The stack shrinks into the pen's start point (0.15 s, stays opaque) and the pen leaves from that point on the next frame (M3) -> Motion designer
3. Pen tip as the light of the draw: warm glow 40-48 px at 1080 with a small bloom the wall catches, brightest thing on screen 7.0-7.6; if K11 cannot draw it, tell the owner chat and fix the kit, do not switch it off (M5) -> Motion designer
4. NOW tag 24 px clear of the plate frame (move left; it still clears the clock) (L9) -> Art director
5. NOW travel is ~0.2 s (13.33-13.53): make the arc 0.4 s so the trail reads at 360, landing on "don't"; on the real voice trim the blank grid hold (7.6-10.4 in the proof) to the planned ~1.3 s -> Motion designer

## Build score (19 Dec ~13:00 IST)
Board STORY 8 + CLARITY 8 + SOUND plan 8, proof r2 LOOK 9 + MOTION 8 = **41/50: build**. Round 3 fixes 1, 2, 4, 5 applied in the scene (NOW cells strongest red, the stack shrinks solid into the pen's start, tag 24 px left, NOW flight 0.6 s). Fix 3 (a bigger pen tip) is a kit change (scripts/kit/vfxdraw.js tip radius): left for the morning kit run, not done inside a build.
