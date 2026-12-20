# showreel-c3-vending-tags (c3; Turns Out day-ahead build thread, 20 Dec 2026; posts Mon 21 Dec 14:00 IST after the client's Good)
WAIVED: LOOK (builder, 20 Dec 2026: house look c3-mist-vermilion (client pick 19 Dec ~12:30 IST, colour study Turns Out board), design/house-looks.json and design/core.md 9; the light house look differs from the dark gold reel by design, as waived by the client for c3-lift-buttons 17 Dec 09:46 IST and used on parking-signs)

The reel card (studio-handover skill):
IDEA: you pressed B2 on a snack machine and the wrong snack dropped; the B2 tag hangs 40 px under its own row of bags and 8 px above the cans, so you read it as the can. Turns out your eye pairs a label with whatever sits closest (proximity principle, NN/g); tags tight under their own rows fix it.
CLIENT'S WORDS: none yet on this reel. Standing: house look = no wait for a pick (18 Dec); street-level real world for Turns Out (18 Dec 23:45 IST); no drawn hands; motion floor (19 Dec 22:45 IST); $20 per reel.
STEP: draft build (board v2.1 16/20 after 3 critic rounds).
NEXT: finish render PASS (run 50591117096), unhidden for Mon 21 Dec 20:00 IST; posted-check ~20:30 IST Mon, then mark done.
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
SCRIPT: You pressed B2. / The wrong snack dropped. / That tag sits closer to the cans below. / Turns out, your eye pairs a label with whatever's closest. / So the tag moves up, right under its snack. / Now B2 means one thing. / If you have to guess, the label's wrong.
SCRIPT: TIMED 20 Dec 2026 47 words, 20.6 s, 2.28 w/s (voice-only run 50587796309, speed .85: lines 2.14 / 2.58 / 2.99 / 2.70 / 3.43 / 2.60 / 3.30 w/s; draft-size PACE pauses 1.28 before "Turns out" and "Now" -> voice.at 0.2 / 1.55 / 3.86 / 7.1 / 11.35 / 14.64 / 17.34, dur 21.4)
TIMING: Voice check sample run 50586485268 (speed 0.88: lines 2.36 / 2.80 / 2.70 / 3.23 / 2.31 / 3.44 w/s); speed 0.85, 47 words, 7 spoken sentences, voice.at 0.2 / 1.55 / 3.86 / 7.35 / 11.78 / 15.59 / 18.43, dur 23.0 s; re-timed on the real voice by the local draft.

## LOCKED
- house look c3-mist-vermilion (client pick 19 Dec): mist wall, ink machine, white tag rails, vermilion fault (the wrong bag, the ring, the hook word), teal fix (the can, the pen, the new tag, the check), white caption pill. Every colour from the set.
- no hand or figure drawn (client 16 Dec 21:48 IST); a real recognisable object at eye level (client 18 Dec 23:45 IST).
- frame 0 finished and mid-fault; hook "You pressed B2. Wrong snack." from 0.0 s.
- text measured as drawn stays 36 px+ at 1080; no text below y 787 or past x 500 (css 540 x 960).

LOCAL DRAFT: PASS 3ecefbad voice 8c0bd67ac8c4 (showreel-c3-vending-tags; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-20T06:10Z, 126 s)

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
13. After the render: PASS: finish render #1 (run 50591117096, 21.15 s, 1080x1920, parts=3, finish=yes, local draft PASS 3ecefbad, studio call under the 20 Dec handover, no Good asked): SOUND GATE ok -14.0 LUFS, true peak -2.8 dBTP; OQA PACE PASS 49 words 2.53 w/s (pauses 0.70, 0.80, 1.02, 1.04, 1.12, 1.00); OQA LOUD, EDGES, VIBRANCY, POP PASS; OUTPUT QA: PASS; LAB still share 0.14, longest still 1.5 s; keywords in captions.json.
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
CRITIC: READY
Hand-off (Critic, 20 Dec 2026): draft #1 graded 42/50 READY with 5 fixes to the builder for the render. LOCKED: 4 of 4 hold.
PREFLIGHT-ALL: PASS 3ecefbad (showreel-c3-vending-tags, 35 s)

## LAB lines (2026-12-20, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 124 px at 1080 wide, 2.1x the median word (60 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.5 s - inside the rule (1.5 s); references about 2.3 s; still share 0.11
- LAB ticks: 0.19 high-band ticks a second against 7.11 picture actions a second; 15 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +55 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +9.5 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -16 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 170 deg, saturation 7 %))
- OWNERCHECK N7 PASS: median move 0.45 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 WARN: hit offset +55 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 15 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
UI CLEAN: PASS (showreel-c3-vending-tags; 2026-12-20T06:08Z)
Critic round 1 fixes applied (builder, 20 Dec ~11:40 IST, on top of 42/50 READY): camera returns during the breath so only the rails move on "up" (they start at the spoken "up", 12.06 s); the hook is one line on its card, clear of the machine; the end line sits on the empty glass top, away from the display; effects 45 ms earlier, kit score g .3; length 21.15 s with one tray settle ~1.6 s before the end; tag rails lit as forms (top-left light, lit edge, shade). LOCAL DRAFT PASS 3ecefbad (still share 0.11, 7.11 actions/s).
