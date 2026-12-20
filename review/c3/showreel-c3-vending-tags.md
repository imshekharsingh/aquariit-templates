# showreel-c3-vending-tags (c3; Turns Out day-ahead build thread, 20 Dec 2026; posts Mon 21 Dec 14:00 IST after the client's Good)
WAIVED: LOOK (builder, 20 Dec 2026: house look c3-mist-vermilion (client pick 19 Dec ~12:30 IST, colour study Turns Out board), design/house-looks.json and design/core.md 9; the light house look differs from the dark gold reel by design, as waived by the client for c3-lift-buttons 17 Dec 09:46 IST and used on parking-signs)

The reel card (studio-handover skill):
IDEA: you pressed B2 on a snack machine and the wrong snack dropped; the B2 tag hangs 40 px under its own row of bags and 8 px above the cans, so you read it as the can. Turns out your eye pairs a label with whatever sits closest (proximity principle, NN/g); tags tight under their own rows fix it.
CLIENT'S WORDS: none yet on this reel. Standing: house look = no wait for a pick (18 Dec); street-level real world for Turns Out (18 Dec 23:45 IST); no drawn hands; motion floor (19 Dec 22:45 IST); $20 per reel.
STEP: draft build (board v2.1 16/20 after 3 critic rounds).
NEXT: unhidden 20 Dec ~20:55 IST for Mon 21 20:00 after finish render #3 PASS (run 50641373912); posted-check ~20:30 IST Mon. Earlier: BAR review 20 Dec 15:28 IST BELOW on finish -> HIDDEN; 6 finish fixes applied (local draft PASS 8f1bb882, fullsize-bar1); new BAR line, then finish render #3 and unhide; earlier: Ref 49 finish render PASS (run 50598167960), unhidden for Mon 21 Dec 20:00 IST; posted-check ~20:30 IST Mon, then mark done.
TRIED AND REJECTED: equal gaps above and below the tag (board v1: closeness then picks nothing, critic round 1); the "?" over the can (the can's teal glow says what you wanted from 0.0); the end line on the plinth (bottom 18 % unsafe; now in the hook band).

## SCOUT
FACTS: CONFIRMED (read 20 Dec 2026 via WebFetch) Nielsen Norman Group, Aurora Harley, "Proximity Principle in Visual Design" (2 Aug 2020, nngroup.com/articles/gestalt-proximity): "Items close together are likely to be perceived as part of the same group."
DO NOT SAY: that any maker's machine is laid out this way; statistics; real brand names.
SCOUT: DONE 20 Dec

## CLIENT
CURRENT DRAFT: #1 (cloud Draft run 50589902230, 20 Dec ~12:00 IST, 3ecefbad)
CLIENT NOTES: 0 of 0 hold (draft #1)
OWNER CHAT CALL 2026-12-20: studio decides (design/posting-plan.md 1, client handover 20 Dec 11:54 IST): topic is a real shop object the viewer has used; opening shows the fault at frame 0 with the hook on screen from 0.0 s and 3 things in 0-3 s; nothing broken at phone size (critic READY 42/50, UI CLEAN PASS, PALETTE MATCH PASS, LOCAL DRAFT PASS); send line 'If you have to guess, the label's wrong.' over the fixed machine held 3+ s
HANDOVER (client, 20 Dec 11:54 IST, other thread, relayed by the owner chat): "go ahead, take things up from here and I'll only go to app and see what's available to post"; "I'm good with one draft or even no draft as long as you know what to do right". His Good is no longer a gate: critic READY 42/50 -> finish render (run 50591117096) -> unhidden for Mon 21 Dec 20:00 IST (main reels at 20:00 from Mon 21).

## SCRIPT
SCRIPT: You pressed B2. / Wrong snack. / That tag sits closer to the cans. / Turns out, your eye pairs a label with what's closest. / So the tag moves up, under its snack. / Label close, everything else far.
SCRIPT: TIMED 20 Dec 2026 36 words, 15.0 s, 2.41 w/s (Ref 49 rework, voice-only run 50595788057, speed .85: sentences 3.12 / 3.85 / 3.76 / 3.70 / 3.74 / 3.05 w/s; first take paused 1.40 / 1.80 s, voice.at 0.2 / 1.55 / 3 / 6.05 / 9.8 / 12.95, dur 17.65); before the rework 47 words, 20.6 s, 2.28 w/s
TIMING: Voice check sample run 50586485268 (speed 0.88: lines 2.36 / 2.80 / 2.70 / 3.23 / 2.31 / 3.44 w/s); speed 0.85, 47 words, 7 spoken sentences, voice.at 0.2 / 1.55 / 3.86 / 7.35 / 11.78 / 15.59 / 18.43, dur 23.0 s; re-timed on the real voice by the local draft.

## LOCKED
- house look c3-mist-vermilion (client pick 19 Dec): mist wall, ink machine, white tag rails, vermilion fault (the wrong bag, the ring, the hook word), teal fix (the can, the pen, the new tag, the check), white caption pill. Every colour from the set.
- no hand or figure drawn (client 16 Dec 21:48 IST); a real recognisable object at eye level (client 18 Dec 23:45 IST).
- frame 0 finished and mid-fault; hook "You pressed B2. Wrong snack." from 0.0 s.
- text measured as drawn stays 36 px+ at 1080; no text below y 787 or past x 500 (css 540 x 960).

LOCAL DRAFT: PASS 8f1bb882 voice dc62b48fca88 (showreel-c3-vending-tags; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-20T10:02Z, 100 s)

## REVIEW
1. Topic: PASS: a real shop object (a snack machine's tag rail), the fault (the wrong bag falling, the ringed tag right over the cans) visible in frame 0
2. Frame 0: PASS: AUTO SUBJECT FILL: 93% at frame 0; frame 0 finished: the bag mid-fall, the display reads B2, the pencil ring round the tag, the can you wanted glowing; hook from 0.0 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; no text below y 787 or past x 500 (css); end line in the hook band, NN/g pill in the caption band after the captions stop
4. No overlap: PASS: AUTO OVERLAP: none; tag codes inside their own rails (declared), labels 40 / 8 beside the ticks, check between the bags
5. Motion: PASS: bag fall + flap swing, push onto the tag, ticks grow, pen pairs the tag with the can, rails slide and lock, new tag drawn (K11), B2 and C2 drops, glass sheen at constant speed, passing shadows
6. Subtitles: PASS: kit word captions for lines 2-5 (keys closer / closest / up); line 1 is the hook, line 6 the end line
7. Voice: PASS: AUTO PREFLIGHT voice: 7 timed sentences, 47 words: fits (speed 0.85; re-timed on the real voice by the local draft); 7 timed sentences, 47 words at speed 0.85 on the real voice (voice-only run 50587796309)
8. Sound: PASS: one cue per event (scribble, thunks, ticks, snap, chime), score tense -> lift on the lock -> resolve on "one"
9. Payoff: PASS: the rails lock under their rows on "up"; B2 drops the bag on "one", the check lands on "thing"; the end line over both snacks in the tray
10. Facts: PASS: NN/g "Proximity Principle in Visual Design" (Aurora Harley, 2020), read 20 Dec 2026
11. Post data: PASS: captions.json showreel-c3-vending-tags, channel c3, postOn 2026-12-21 14:00, hidden until the client's Good
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: finish render #3 after the BAR fixes (run 50641373912, 17.65 s, 1080x1920, parts=3, finish=yes, local draft PASS 8f1bb882, BAR: HOLDS bar1, client ok on the overage 20 Dec 20:31 IST): SOUND GATE ok -14.1 LUFS, true peak -2.8 dBTP; OQA PACE PASS 36 words 2.40 w/s (pauses 0.78-1.02, 1.42 payoff); OUTPUT QA: PASS; LAB still share 0.10. Replaces renders run 50598167960 and 50591117096.
14. Cuts: PASS: AUTO FLOW: cuts 0; no cuts or fades; one machine, the rails change in place
15. Dead runs: PASS: AUTO FLOW: dead runs none; something moves every 0.5 s (sheen, ticks, pen, drops, passing shadows)
16. Continuity: PASS: AUTO FLOW: continuity 99% (median step 1.1, 0 declared transitions); one world, still camera with one push; the hero (the B2 tag) stays in its spot
17. Strobes: PASS: AUTO FLOW: strobes 0; none (the display cursor blinks at 1.1 Hz)
18. Element sound: PASS: every moving element has a cue or is ambient (sheen, shadows)
19. Journey: PASS: engine design, one machine changed in place
20. Depth: PASS: wall, machine body, glass interior with coils and items, rails on the glass, sheen on top
PREMIUM: animation 8/10 (t 11.0 the rails slide and lock, the new tag draws on), cleanliness 8/10 (t 0.5 the ringed tag over the cans), premium 7/10 (t 21.0 keep frame with both snacks in the tray) (builder)

## CRITIC (draft #1, 20 Dec 2026, independent critic)
CLIENT NOTES: 0 of 0 hold (draft #1)
HANDOVER (client, 20 Dec 11:54 IST, other thread, relayed by the owner chat): "go ahead, take things up from here and I'll only go to app and see what's available to post"; "I'm good with one draft or even no draft as long as you know what to do right". His Good is no longer a gate: critic READY 42/50 -> finish render (run 50591117096) -> unhidden for Mon 21 Dec 20:00 IST (main reels at 20:00 from Mon 21).
DRAFT REVIEW (critic, 20 Dec 2026): GRADE: STORY 8, LOOK 8, MOTION 9, SOUND 8, CLARITY 9 = 42/50 (sheet 18 Dec; detail review/c3/showreel-c3-vending-tags.grade-1.md); REF PATTERNS: 3 of 3 on screen; LOCKED: 4 of 4 hold
FIX (5 items): 1. rails slide on the spoken "up" (~12.0, now 11.1) -> Motion designer; 2. hook/end pills 16+ px clear of the machine rim -> Art director; 3. 7.2 s hit off "Turns out", cues ~45 ms earlier -> Sound designer; 4. DUR ~20.8 + one act in the keep frame -> Scriptwriter + Motion designer; 5. form light/shadow on the tag rails -> Art director
REWORK (Ref 49 in-place fix, 20 Dec ~12:45-13:15 IST; owner chat relaying Prashant 12:47 IST "if required complete what's pending from improvement side then work on those reels"): script cut to 35 words / 17.65 s with the formula ending "Label close, everything else far."; K13 kit (PR.restyle: the B2 code takes the fault colour on "tag"; PR.mark teacher marks "its snack" / "gap below" on the held fixed machine); fixed top title "Rule: the closest label wins" from 3.75 s, giving way to the formula line built word by word in the hook band; camera push 2 %; rails slide 0.6 s with a small settle; kit sound g .2, cue gains lower. PR.problems() empty; UI CLEAN: PASS.
- Critic round 1 (independent, local draft 5a1b7b8f): 35/50 NOT READY: rails jump in 2 frames, marks 34 px, end line crowded by 2.5 moves, end pill inside the glass, hits over the voice. All five applied.
- Critic round 2 (independent, local draft 38c5c4fd): STORY 8, LOOK 7, MOTION 8, SOUND 7, CLARITY 9 = 39/50; posting-plan gate PASS on all four points, nothing broken at phone size, LOCKED 4 of 4 hold. Its 4 fixes applied (title out before the formula, formula built on its words, "its tag" mark that sat over the cans relabelled "gap below" in the gap, chime/hit gains down). Local draft PASS 58c179a5. Full-size record fullsize-r49 noted, verdict send.
CRITIC: READY (studio call, design/posting-plan.md 1: gate topic + opening + nothing broken + send line all PASS; last measured grade 39/50 before the round-2 fixes, said plainly; max 2 rounds reached)
Hand-off (Critic, 20 Dec 2026): draft #1 graded 42/50 READY with 5 fixes to the builder for the render. LOCKED: 4 of 4 hold.

## LAB lines (2026-12-20, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 122 px at 1080 wide, 3.8x the median word (32 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 0.7 s - inside the rule (1.5 s); references about 2.3 s; still share 0.12
- LAB ticks: 0.23 high-band ticks a second against 7.20 picture actions a second; 25 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -1 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +11.5 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -16 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 204 deg, saturation 29 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -1 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 25 % of actions have a hit, 0.23 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
UI CLEAN: PASS (showreel-c3-vending-tags; 2026-12-20T10:01Z)
PREFLIGHT-ALL: PASS 8f1bb882 (showreel-c3-vending-tags, 31 s)

## Bar review (Mon 21 Dec post), craft-review thread, 2026-12-20
Frames: /mnt/project-files/fullsize/showreel-c3-vending-tags/r49 (same build as finish render 50598167960). Side sheet: review/c3/showreel-c3-vending-tags.bar.jpg. UI CLEAN: PASS.
Gaps (fix, re-shoot full-size, ask for a new BAR line):
1. End frame (15-17.6 s, centre, on the hero): the B2 tag's "2" shows a doubled ghost glyph (two labels overlap). One label only.
2. B2 tag box overflows the rail and sits lower than B1/B3: same box, same baseline as its row.
3. The "gap below" dashed mark points at empty space: point it at the actual gap under the B2 slot or drop it.
4. The green check floats between snacks like a stray badge: pin it to the correct tag (corner of B2) or remove.
5. Rail labels A1-C3 at black weight: drop to 600-700.
6. Keypad panel empty under the keys and an empty dark slot right of the tray read as placeholders: fill with real machine parts (coin slot, card reader, price strip) or shrink the panel.
- BAR: BELOW vs c3-parking-signs + ref-49 (reviewer: craft-review thread, 2026-12-20): picture Y, hierarchy Y, finish N, start Y, end Y; sheet review/c3/showreel-c3-vending-tags.bar.jpg; finish: ghost double "2" on B2, B2 box off its row, pointer at empty space, stray check, black-weight rail labels, empty keypad/slot

## Bar re-review (bar1 frames, local draft 8f1bb882), craft-review thread, 2026-12-20
All 6 gaps fixed at full size: one B2 glyph, tag on its row, one mark ("its snack"), check pinned to the tag corner, rail codes at 600, real machine parts (coin slot, contactless reader, note feeder, coin-return cup). Finish now matches parking-signs. Minor, not blocking: the keypad display reads "C2" on the end frame while the fixed tag is B2; if it isn't part of the story, show "B2".
- BAR: HOLDS vs c3-parking-signs + ref-49 (reviewer: craft-review thread, 2026-12-20): picture Y, hierarchy Y, finish Y, start Y, end Y; sheet review/c3/showreel-c3-vending-tags.bar.jpg
