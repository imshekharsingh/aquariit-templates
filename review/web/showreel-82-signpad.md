# showreel-82-signpad (web, post Sun 20 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: you sign for a parcel on a phone web page, the browser takes the drag as a scroll, the ink dies as one tiny tick and the page slides away;
  .pad { touch-action: none; } on the pad lets the finger draw: one clean signature, the page stays put.
CLIENT'S WORDS: Good on draft #4 in the app (20 Dec, confirmed in chat 09:51 IST: "I already gave it a good").
- New scene from scratch (storyboard-first rule 2): scripts/explainer/82-signpad.html; storyboard v2 + motion proof v1 = critic build score 44/50 (BUILD).
- House look web-ink-vermilion (design/house-looks.json; core 9: no look-board wait).
TRIED AND REJECTED: the signature breaking "halfway" (not what the browser does: pointercancel ends the stroke in its first pixels, critic board v1).
STEP: finish draft (draft #4 + three polish touches: hook without pill, warm pad, confirm button lands from a dim state) on a fresh cloud Draft, then the Showreel render finish=yes.
NEXT: item 13 + RENDER, unhide, client posts 14:00; posted-check ~14:30.

## CLIENT
CURRENT DRAFT: #5 (finish build of draft #4, effect cues +45 ms; cloud Draft run 50590784526, DRAFT: PASS bb6c0ca0)
DRAFT #4 (20 Dec): Good (client in the app; confirmed in chat 09:51 IST)
CLIENT D4
CLIENT NOTES: 0 of 0 hold (draft #4 Good, no notes)

## SCOUT
SCOUT (19 Dec): topic = a web signature pad on a phone scrolls the page instead of drawing (a fault you did with your own finger); fix touch-action: none on the pad.
FACTS: CONFIRMED MDN touch-action (none disables browser handling of all panning and zooming; pointer-event apps get pointercancel when the browser starts handling a gesture; most common use: an element with its own dragging, like a map or game surface) and MDN pointercancel (fires when the pointer is used to pan, zoom or scroll the viewport), read 19 Dec 2026 from the mdn/content source. Baseline.
DO NOT SAY: that it goes on the whole page (it would block pinch zoom there), or that the signature breaks "halfway".
SCOUT: DONE 19 Dec

## LOCKED
- house look web-ink-vermilion: ink ground, one saturated hue (vermilion) on the ink and Confirm, paper-white pad, mint only for the fix (client pick B, 19 Dec).
- the code acts: none flies to the pad and draws the seal (client 17 Dec).
- text measured as drawn stays 36 px+ at 1080; one outline per card (client 14 Dec).
- still camera, one hero spot; never a slideshow of static cards (client 16 Dec).
- no drawn hands: the finger is a ringed dot (client 16 Dec).

## MANDATORY GATE (design/mandatory.md; builder's plan, filled from PREFLIGHT-ALL and the draft)
1. Topic: PASS: fault you did with your own finger on your own phone; one fix; real CSS (MDN touch-action)
2. Frame 0: PASS: AUTO SUBJECT FILL: 50% at frame 0; the parcel page already slid up, one tiny vermilion tick on the pad, the finger dot on the glass; hook on from 0.0 s, voice at 0.3 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; hook at top 129 css, captions at y 79.5 %, the scroll chip kept clear of the right-side buttons
4. No overlap: PASS: AUTO OVERLAP: none (stills run 19 Dec); TEXT CLEAR after the hook pill became coloured text; RENDER-SIZE CARDS PASS
5. Motion: PASS: POP, CALM, DEAD, VARIETY, MUTE pass on the local draft; one camera journey (push into the pad, pull back to the card, code drops in from the top)
6. Subtitles: PASS: live captions word by word, TEXT SIZE PASS (36 px+ as drawn)
7. Voice: PASS: AUTO voice fits on the real voice (pack a768795b8962): lines 3.28-4.25 w/s, overall 2.67 w/s, pauses 0.86-1.02 s; ENDING last word 19.1 s of 20.9 s
8. Sound: PASS: LOUD -14.0 LUFS / -2.9 dBTP, SOUND PASS (8 element sounds), N14 PASS; N5 and BED LEVEL warnings only
9. Payoff: PASS: the mint seal draws round the pad (PV draw), the finger writes the full name, the page stays put and Confirm turns to Signed with a mint tick
10. Facts: PASS: MDN touch-action + pointercancel (read 19 Dec 2026)
11. Post data: PASS: captions.json showreel-82-signpad, channel web, postOn 2026-12-20 14:00, hidden true until the client's Good
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: render #2 (run 50593523713, parts 3, 20.9 s, 1080x1920, DRAFT: PASS bb6c0ca0, client Good on draft #4 20 Dec): OQA LOUD -14.0 LUFS, true peak -2.9 dBTP; OUTPUT QA: PASS; OWNERCHECK N14 PASS -57 ms; R2 v/showreel-82-signpad.mp4 (v2). Render #1 (run 50583231852) failed only N14 -68 ms.
14. Cuts: PASS: AUTO FLOW: cuts 0; every section change is a camera move or a drop-in
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 58% (median step 0.5, 2 declared transitions); one card, one pad, one camera from 0 to 21.3 s
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 88 of 90 animated elements have a cue (98%): ok; SOUND DETAIL 8 element sounds, N14 offset -15 ms

## SCRIPT
SCRIPT: TIMED 19 Dec 51 words, 19.1 s, 2.67 w/s (voice pack a768795b8962, voice-only run 50457511960, af_heart speed .88 (.85 on lines 2 and 4): voice.at 0.3 / 4.05 / 7.05 / 9.15 / 12.6 / 16.7; heard 0.0-19.08 s; lines 3.28-4.25 w/s; pauses 0.86-1.02 s; DUR 21.3; cloud draft 50455957242 read line 2 at 4.65 w/s, so line 2 became 9 words with a comma)
SCRIPT: You sign for your parcel, and the page scrolls away. / You get one tiny tick of ink, that's it. Try again, same thing. / Your phone reads that as a scroll, not a pen. / One line on the pad fixes it: touch action, none. / Now your finger draws, the page stays put.

STILLS CHECK: APPROVED (day-ahead web build thread, 19 Dec): stills sheet of the scene on the real voice opened (0-21.2 s): hook clear of the page, the tick readable at the x, chips inside the safe zone, code on one line, delivery strip fills the lower third until the code card takes its place, signature reads "Asha", Signed tick lands; house look web-ink-vermilion
PREMIUM: animation 8/10 (proof critic MOTION 9), cleanliness 7/10 (proof critic LOOK 7), premium 7/10 (build score 44/50; draft critic pending)

## CRITIC (independent sessions)
BOARD + PROOF (19 Dec): board v1 16/20 BUILD; board v2 + motion proof v1 = STORY 9, LOOK 7, MOTION 9, SOUND plan 10, CLARITY 9 = 44/50 BUILD (storyboard file); finish fixes 1-6 applied in the scene.

LOCAL DRAFT: PASS bb6c0ca0 voice a768795b8962 (showreel-82-signpad; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-20T06:16Z, 196 s)

## Critic on draft #1 (19 Dec)
Independent critic session (built none of this reel). Draft #1 = cloud Draft run 50461867940 (LOCAL DRAFT: PASS 1d6d65d8, voice a768795b8962).
Evidence: the 22 full-size frames (t000-t021) of this run, opened; the scene seeked at 540x960 on the real voice at 0.0, 0.5, 1.5, 3.0-9.8 (10 steps),
10.4-12.6 (13 steps), 13.0-14.2 (4 steps), 14.5-17.5 every 0.25 s, 18.9, 19.2, 21.2; sound from the cue plan + draft checks (not heard by ear here).
Side-by-side: review/web/showreel-82-signpad.side-d1.jpg (19.0 s vs Ref 42 at 8.2 s).

CLIENT NOTES: 0 of 0 hold (draft #1; no client reaction yet)
GRADE D1 (critic): 41/50 (S 9 L 6 M 8 So 9 C 9), gut 7/10
DRAFT REVIEW (critic, 19 Dec): GRADE: STORY 9, LOOK 6, MOTION 8, SOUND 9, CLARITY 9 = 41/50 (sheet 18 Dec; weakest: LOOK, 0-21 s the pad is grey #a9a8b2-#9a99a5, not the look's paper #f4f2ee, and Confirm is the loudest thing in the hook; fixes 1-2); PREMIUM 8/6/7 /10; REF PATTERNS: 2 of 2 on screen (RS-48-5 strip folds 9.0 s, code card drops into its place 12.4-12.6; RS-48-4 "Signed" + mint tick 19.05-19.2); Kit block: PL.ground, hook 40 css, PL.captions at ~80 %, PV.drop (code card 12.4, chips) all on screen; LOCKED: 4 of 5 hold (paper-white pad fails, fix 1)

Hook check: 0.0 finished (page mid-scroll, tick, finger dot, rail lit, hook on); 0.5 the same + "You sign" caption; 1.5 page further up, pad top clipped by the header: the fault is clear from the caption. The tick itself is ~7x17 px at 360 wide and is the third-loudest vermilion after "scrolled." and Confirm.

STORY 9: S1 Y (your finger, a parcel pad). S2 Y (0.0). S3 Y ("You signed. The page scrolled." 5 words, 0.0). S4 Y (caption carries it; tick tiny). S5 Y. S6 Y (8.7-9.18 and 12.03-12.66 pauses). S7 Y ("none" 15.39 / token lands 15.5; "draws" 17.34 / stroke starts 17.25). S8 Y. S9 Y (MDN). S10 N (last word "put" ends 19.49 of 21.3 = 1.81 s tail; 1.2-1.5 asked).
LOOK 6: L1 N (0-4.2 s: Confirm, a ~250x55 px vermilion slab, is the biggest saturated area, so at 360 the eye lands on the button, not the tick). L2 N (pad #a9a8b2-#9a99a5 measured ~#acaab5 in t000; house look paper #f4f2ee; the hero reads as a grey slab). L3 Y. L4 Y (specular sweep 16.25, shadow). L5 Y. L6 Y. L7 N (11.9-12.2: struck "pen" and grey "scroll" chips sit at ~50 % opacity over the pad while the camera starts back: see-through copies in the centre). L8 Y (gate). L9 N (10.4-12.0 "scroll" chip covers the lit rail thumb, the cause object of the turn; 11.0-12.1 "not a pen." pill overlaps the zoomed card's bottom edge by ~14 px; 10.4-12.2 Clear touches the left frame edge). L10 Y (would sit next to Ref 42; weaker: our hero is a dim grey slab where Ref 42's hero is lit and coloured).
MOTION 8: M1 Y (grasp 1 5.4-7.0, grasp 2 10.4-11.7, grasp 3 19.2-21.3). M2 Y. M3 Y (push 9.0-10.4, back 12.2-12.5, no cuts). M4 Y. M5 N (4.92 "tick": the brightest spot is Confirm and the header glow, the spark at 5.1 is ~10 px; 13.3-15.2 "pad", "touch action": nothing lights). M6 N (12.9-15.2: code card sits, only caption words change; the LAB 1.8 s still gap). M7 Y (12.2-12.5 pull-back is quick but reads as one move). M8 Y (none flies 15.25-15.5, seal 15.75-16.1, old tick wiped in the sweep). M9 Y. M10 Y (rests on Signed).
SOUND 9 (plan + checks): So1 Y (KEY DUCK on 5 key words; no masking flag). So2 N (BED LEVEL: bed -8.3 dB under the voice, -3.7 dB in its gaps; rule -12..-24 / -18..-6). So3 Y (N14 PASS, median -1 ms). So4 Y. So5 Y (tense, lift sig 15.57, resolve sig 19.1). So6 Y. So7 Y (room tone). So8 Y (-14.0 LUFS, -2.9 dBTP). So9 Y (max 2 in 1 s). So10 Y on the plan only, not heard. N5 WARN (0.14 vs 0.15 high ticks/s): no point lost.
CLARITY 9: C1-C7 Y, C9 Y, C10 Y ("a phone signature pad scrolls the page instead of drawing; touch-action: none on the pad lets your finger sign"). C8 N (11.0-12.1 caption pill on the card edge, scroll chip on the rail).

On the builder's three notes: (a) 11-12 s crop: the push-in cropping the card's left side is fine as a push; what is wrong is Clear touching the edge and the half-faded chips during the exit (fix 4). (b) "scroll" chip over the rail: yes, it hides the thing that grabs the finger (fix 4). (c) Confirm vermilion from frame 0: yes, it steals the eye from the tick in the hook and spends the payoff early (fix 2).
SEEN ONLY FRAME BY FRAME: a faint large ring around the code card / lower card at 10.4 and 12.6-13.0 (ground-level, not noticed at speed); 1.5 s header clips the pad's top edge (reads as the page scrolling).

FIX (6 items, by gain):
1. 0-21.3 s, the pad (hero) is a dull grey slab (#a9a8b2 -> #9a99a5), not the look's paper: set #pad to the house paper, gradient #f4f2ee -> #e6e3dc, keep the sweep and shadow; check "Sign here" stays soft (#8a8aa0) and the mint seal still reads on it. Restores LOCKED 1 and makes the tick and "Asha" pop. -> Art director (Motion designer applies)
2. 0-4.2 s Confirm is the loudest thing on screen and the eye goes there, not to the tick; and at 19.05 only its label changes: draw Confirm disabled (surface #262839 fill, text #8a8aa0, no glow) from 0.0, and light it vermilion #f0603a with the press on "put" (18.86), "Signed" + mint tick as now; makes the tick the brightest spot at 0-5.5 (give the 5.1 spark 2x size). Vermilion stays on Confirm at the payoff (lock kept). -> Art director / Motion designer
3. 12.9-15.2 s the code line drops in and just sits while the voice reads it: on "pad" (13.34) light ".pad" (warm glow 0.3 s) with a thin line to the pad's edge that answers with a 1-px outline pulse; on "touch action" (14.6) a light sweep across "touch-action:" (0.4 s), then "none" lifts as now. Kills the 2.2 s still gap and puts the light on the named word. -> Motion designer
4. 10.4-12.4 s the turn's framing is messy: move the "scroll" chip left of the rail so it clears the rail thumb by 24 px (1080 scale); let the chips leave by moving (scroll slides back into the rail, pen drops 20 px and scales out, 0.18 s) and finish before the pull-back at 12.2, no half-opacity frames; push to ~1.2 so Clear sits >= 30 px inside the left edge; keep the card bottom >= 24 px above the caption pill. -> Motion designer
5. Whole reel: bed sits only -8.3 dB under the voice (-3.7 dB in gaps): bed .7 -> ~.45 (about -4 dB) so it lands near -12 dB under speech and under -6 dB in the gaps; re-run BED LEVEL. -> Sound designer
6. 19.49-21.3 s: tail is 1.81 s after "put": DUR 21.3 -> 20.9 (1.4 s), keep the Signed hold and the resolve tail inside. -> Scriptwriter
What keeps it from 8 after the fixes: the middle (12.6-15.2) is still a code card under a still page; fix 3 is the one that decides it.

Draft #1 verdict (replaced by the draft #2 line below): NOT READY (LOOK 6 under 7; LOCKED 4 of 5: paper-white pad; fixes 1-6 for draft #2)

## Critic on draft #2 (19 Dec)
Independent critic session (built none of this reel). Draft #2 = cloud Draft run 50465133084 (LOCAL DRAFT: PASS e1d31f1d, voice a768795b8962).
Evidence: all 22 full-size frames t000-t021 of this run, opened; the scene seeked at 540x960 on the real voice every 0.25 s from 0 to 21.25 s (86 stills)
plus 11.9, 12.05, 12.15, 12.3, 13.3, 13.45, 14.45, 14.6, 15.4, 15.6, 15.9, 16.4, 19.15, 19.3; ear.py on the local draft MP4 of the same fingerprint
(meters only, not heard); pixel samples on t000/t020. Side-by-side: review/web/showreel-82-signpad.side-d2.jpg (20.0 s vs Ref 42 at 8.2 s).

CLIENT NOTES: 0 of 0 hold (draft #2; no client reaction yet)
GRADE D2 (critic): 44/50 (S 9 L 8 M 9 So 9 C 9), gut 7/10
DRAFT REVIEW (critic, 19 Dec): GRADE: STORY 9, LOOK 8, MOTION 9, SOUND 9, CLARITY 9 = 44/50 (sheet 18 Dec; weakest: LOOK, 0-21.3 s the pad is still a cool lilac grey #aba9b4 (S .06, V .71, hue ~250), not the look's paper, LOCKED 1 fails; fix 1); PREMIUM 8/7/7 /10; REF PATTERNS: 2 of 2 on screen (RS-48-5 strip gives way, code card drops into its place 12.4-12.6; RS-48-4 Confirm press + mint ripple 19.06, "Signed" + mint tick 19.3); Kit block: PL.ground, hook 40 css, PL.captions (pill centre 79.5 %, card .815), PV.drop (code card 12.4, chips 10.25 / 11.0), PV.draw (seal 15.75-16.1) all on screen; LOCKED: 4 of 5 hold (paper-white pad fails, fix 1)

Fixes from draft #1, checked: 2 HOLDS (t000: Confirm a dim wine pill (fill #401b15, V .25) with a muted salmon label; the tick #f95427 V .98 and "scrolled." are the only hot spots 0-3.4 s; Confirm turns vermilion 15.7-16.0, press + mint ripple 19.06-19.25, "Signed" 19.3). 3 HOLDS but weak (".pad" glows and the pad's warm ring 13.3-13.5, clear at full size; the sweep over "touch-action:" 14.45-14.85 adds ~10 % light and is not seen at 360 px). 4 HOLDS (chips leave by moving 11.6-11.9, gone before the pull-back 12.15; Clear 48 px inside the left edge at 11.0; no half-opacity copies over the pad once the camera moves) except the card bottom: 10-12.1 s it ends ~10 px above the caption pill (24 asked). 5 PARTLY (BED LEVEL WARN -10.4 / -5.8 dB). 1 and 6 NOT DONE.

On fix 1 (the grey pad): it does not read as disabled (it is the largest light value in every frame and clearly the hero), but it reads DULL: its hue is the ink ground's cool lilac (~250 deg), so at 360 px it looks like a grey panel of the same UI, not a sheet of paper, and "Sign here" (#8a8aa0-ish on #aba9b4) nearly vanishes. The cure is the hue and ~+10 % value, not near-white. Inside BULK (V <= .82 at 270x480 or S >= .2): a WARM paper gradient #cfcbc2 -> #c2bdb3 (hue ~40 deg, S .06-.08, V .81 -> .76), "Sign here" #8f8a7e, contact shadow and rim as now. Against the #05050f ink a V .81 warm surface reads as white paper; S >= .2 (cream, ~#f2dfc0) would read as a beige card and fight the house look, so not that. Before that change the frozen band below must be fixed, or the brighter pad will trip BULK: the draft's BULK worst case (119 px of 150 at 19.0 s) is that band, not the pad.

FOUND THIS ROUND (kit, ground rule 8): the PV.draw specular sweep on #seal never runs. Its box ([data-pv=sweep] inside #seal) stays at opacity 1 with no transform from 15.75 s to the end, so a fixed white band (screen, .38 peak) sits over the left third of the pad, across "Sign here" and the "A" of Asha, for 5.5 s including the payoff. At full speed it reads as a static glare, not as a sweep that crosses and leaves (core 4: one specular sweep crosses it, then it settles). Fix it in PV.draw (the box's opacity and the band's tx are never applied when the hero is #seal), never by switching the sweep off.

STORY 9: S1 Y (your own finger on a parcel pad). S2 Y (0.0: page mid-scroll, the tick, the finger dot). S3 Y ("You signed. The page scrolled." 5 words, 0.0). S4 Y. S5 Y. S6 Y (pauses 8.71-9.18, 12.03-12.66). S7 Y ("none" 15.39 / token lifts 15.25, lands 15.6; "draws" 17.34 / stroke 17.25). S8 Y ("Now your finger draws, the page stays put."). S9 Y (MDN touch-action, pointercancel). S10 N (last word "put" ends 19.49 of 21.3 = 1.81 s; 1.2-1.5 s).
LOOK 8: L1 Y (Confirm dimmed: the tick and "scrolled." lead 0-3.4 s; the pad + seal lead 15.7-19; "Signed" ends it). L2 N (pad #aba9b4 -> #9a99a5, cool grey; house paper #f4f2ee; LOCKED 1). L3 Y. L4 Y (shadow, rim, seal glow; the gloss is the stuck band, see above). L5 Y. L6 Y (the faint large ground rings at 5.0 and 13.0 are frame-by-frame only). L7 Y (11.6-11.9 the chips fade while moving, not resting copies). L8 Y (gate; "Sign here" is a soft placeholder by design). L9 N (10.0-12.1 card bottom ~10 px above the caption pill at 1080; 10.4-11.7 the "scroll" chip sits over the top half of the finger ring, the cause object). L10 Y (would sit beside Ref 42 at 8.2 s; weaker: our hero is a cool grey slab where theirs is coloured and lit).
MOTION 9: M1 Y (grasp 1 1.6-3.7, grasp 2 10.4-11.7, grasp 3 19.3-21.3). M2 Y (push eased to 1.2 9.0-10.0, chips spring, drop squash). M3 Y (no cuts; push in, back 12.15-12.5). M4 Y. M5 N (14.6-15.3 "touch action": the sweep is too faint to see at 360, the brightest thing stays the pad). M6 Y (12.6-15.25 now lives: .pad glow 13.3, sweep 14.45, none lifts 15.25; longest still ~1.0 s outside the grasps). M7 Y. M8 Y (none flies to the pad's corner 15.25-15.6, seal draws 15.75-16.1, Confirm wakes). M9 Y. M10 Y (rests on "Signed" + Asha).
SOUND 9 (meters + plan; not heard by ear here): So1 Y (ear.py MASKING: 0 protected windows hit). So2 N (BED LEVEL WARN: -10.4 dB under the voice, -5.8 dB in the gaps; ok -24..-12 / -18..-6; ear.py finds no voice gap over 250 ms because the bed fills them). So3 Y (N14 PASS +17 ms; ear SYNC median -5 ms, worst +183 ms at 11.16 on "pen" chip). So4 Y (N14 level; loudest effect +4 dB vs voice at 9.31, the swell on the push). So5 Y. So6 Y (resolve signature 19.1). So7 Y. So8 Y (-13.9 LUFS, -2.8 dBTP; mono fold-down loses nothing). So9 Y (max 2 in 1 s). So10 Y on the plan (tense -> lift 15.57 -> resolve 19.1), not heard.
CLARITY 9: C1-C7 Y, C9 Y, C10 Y ("a phone signature pad scrolls the page instead of drawing; touch-action: none on the pad lets your finger sign"). C8 N (10.0-12.1 the "scroll, not a pen." pill crowds the zoomed card's bottom edge, ~10 px).
SEEN ONLY FRAME BY FRAME: faint large ground rings around the card at 5.0 s and around the code card at 13.0 s (as in draft #1).

FIX (4 items, by gain):
1. 0-21.3 s, LOCKED 1 (paper pad): re-tint #pad from cool grey to warm paper inside BULK: gradient #cfcbc2 -> #c2bdb3 (hue ~40 deg, S .06-.08, V <= .81 measured at 270x480), "Sign here" #8f8a7e; keep shadow, rim, seal. First fix the frozen PV.draw sweep on #seal (15.75-21.3 a static .38 white band over the left third of the pad; fix in the kit, never switch it off; ground rule 8) so the sweep crosses once in 0.35 s and leaves, which also clears the BULK headroom; re-run draft-local BULK (target worst under 150 px). If BULK still fails at V .81, ask the owner chat for one ruling on LOCKED 1 with both hexes, do neither alone (ground rule 1). -> Art director (hex), Motion designer (PV.draw sweep in the kit)
2. 10.0-12.1 s turn framing: lift the push-in 16-20 px (1080 scale) or ease it to 1.18 so the card's bottom edge sits >= 24 px above the caption pill; land the "scroll" chip >= 24 px up-right of the finger ring so the ring stays whole (it is the thing being grabbed). -> Motion designer
3. 19.49-21.3 s tail 1.81 s: DUR 21.3 -> 20.9 (tail 1.41 s); the Signed hold and the resolve tail fit inside. -> Scriptwriter
4. Bed: keep .55 in the gaps but duck 2 dB deeper under speech (-10.4 -> <= -12 dB) and -0.5 dB in the gaps (-5.8 -> <= -6.3 dB); a ducking-depth change, not a lower bed, so N14's hit-over-bed in the gaps moves only 0.5 dB (median +4.5 now, limit ~6.5). Re-run BED LEVEL and N14. -> Sound designer
What keeps it from 9 on MOTION after these: the "touch action" sweep (14.45) is too faint to carry the light; double its peak if it costs nothing.
Showing draft #2 to the client: it is 44/50 with no layer under 7, so it may go to the app for the client's reaction; the finish draft is made only after fix 1 (LOCKED 1) holds.

Earlier verdict (draft #2, replaced by the draft #4 line): NOT READY (LOCKED 4 of 5: the pad is cool grey #aba9b4, not the look's paper; fix 1 plus the frozen PV.draw sweep on #seal; fixes 2-4 for the finish draft; grade 44/50, no layer under 7)

## Critic on draft #4 (20 Dec)
Cloud Draft run 50574722682, PASS 7e08cb64; full-size frames 0, 3, 5, 9, 13, 15, 20 s opened; motion read by seeking the scene on the real voice (pad top in css px at 540x960, every 0.1 s). Built none of this reel. This file holds no "Critic on draft #3" section and no line naming run 50574722682: the run id and the 39/50 correction are taken from the owner chat's brief and design/handoff-log.md (20 Dec ~08:45).

CLIENT NOTES: 0 of 0 hold (draft #4; no draft note in CLIENT)
GRADE D4 (critic): 42/50 (S 9 L 8 M 7 So 9 C 9), gut 7/10
DRAFT REVIEW (critic, 20 Dec): GRADE: STORY 9, LOOK 8, MOTION 7, SOUND 9, CLARITY 9 = 42/50 (vs its card); motion floor PASS on the lab (0.13 / 0.37 s / 2.88 per s); LOCKED: 4 of 5 hold, 1 pending the client (LOCKED 1, paper-white pad: the pad is the warm paper-grey the BULK gate allows, the client rules on it with their Good)
STORY 9: unchanged (hook, fault, fix, payoff in one told story; tail now 20.9 s). The new end strip "Signed for A27 · Confirmed" closes the loop the "Out for delivery" strip opened at 0 s.
LOOK 8: 20.0 s the pad with "Asha", mint rim, "Signed" + tick and the mint strip read as one finished page; 13-15 s code card clean, typed line on one line. Pad warm grey (LOCKED 1, client's call).
MOTION 7 (what keeps it from 8): the page nudges are a symmetric bob, not a fight. Pad top 1.4-4.0 s: 195 / 213 / 191 / 211 / 193 css px; 4.5-7.4 s: 342 / 324 / 347 / 326 / 345; 8.7-9.9 s: 347 / 324 / 339 (about +-10 css px = +-20 px at 1080, alternating up and down every 0.68 s round a fixed point). No finger is on the glass at 3, 5 or 9 s, so nothing pulls the page: at phone speed it reads as the page breathing or jittering, not as the browser taking the drag (core: cause-travel-reaction). The waiting finger (12.6-16.6) is right for the story and only mildly competes with the token: at 15.0 s it sits mid-pad, small and grey, while the vermilion "none" flies 15.24-15.59 to the corner; the token still wins, but two movers share the pad for 0.35 s. Code line typing 12.5-13.3 lands clean (13.0 s ".pad { touch-action", 15.0 s full line).
SOUND 9: unchanged plan and meters; LAB sound timing +31 ms late and N5 WARN (20 % of actions with a hit) stand as report-only lines; the new nudges carry no cue, which is right (they are not events).
CLARITY 9: one idea, every word readable; 9.0 s the fading "Out for delivery" strip sits on the top edge of the "Your phone reads" pill for its last frames (transitional, frame-by-frame only).
Ending strip as payoff: yes, it works (callback to the hook's strip, mint bar running); it reads as a status line more than a reward because "Confirmed" is plain white and the bar is ~65 % at 20.0 s and still running on the last frame (fix 3).

FIX (3 items, for the finish draft):
1. 0.5-11.5 s, the nudges: make them go one way with the drag, not up-down. Each 0.38 s move adds 5-10 css px in the scroll direction of that drag (the page slides further with the finger), the 0.3 s rest holds, the steps add up and are taken back by the existing back1 / back2 / snag returns (no oscillation round a fixed point). Where the finger is off the glass (1.5-3.8, 4.5-7.3, 8.7-9.9 s) either keep the finger dot on the glass, moving with each step, or cut the nudge there to <= 3 css px. Keep the 0.38 / 0.3 timing so the lab still share stays <= 0.15 and actions >= 2.5 per s; re-run the LAB. -> Motion designer
2. 14.95-16.1 s: the waiting finger stops its loops (<= 2 css px) from 0.3 s before the token lifts (15.24) until the seal has drawn (~16.1), so the "none" token is the only mover in the pad during its flight; the loops/settle to the pen start resume after 16.1. -> Motion designer
3. 19.5-20.9 s end strip: put the mint tick before "Confirmed" (or set "Confirmed" in the fix mint) and let the bar reach 100 % by 20.5 s, holding full for the last 0.4 s, so the strip lands as the reward and the reel ends on a resolved frame. -> Art director (Motion designer applies)

LOCKED: 4 of 5 hold (code acts: "none" flies to the pad and the seal draws 15.24-16.1; text 36 px+ per the local draft TEXT SIZE PASS; still camera, one hero; finger a ringed dot); LOCKED 1 paper-white pad pending the client's word, not a blocker by itself (owner chat brief, 20 Dec).

CRITIC: READY (draft #4, 42/50, no layer under 7; motion floor met by the lab (still share 0.13, 2.88 actions/s, median move 0.37 s); fixes 1-3 go into the finish draft and are re-confirmed on the final; LOCKED 1 paper pad is the client's call on their Good)

## LAB lines (2026-12-20, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 116 px at 1080 wide, 2.1x the median word (52 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.12
- LAB ticks: 0.14 high-band ticks a second against 3.54 picture actions a second; 15 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -27 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +2.7 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 229 deg, saturation 55 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -27 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 15 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.14 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
PREFLIGHT-ALL: PASS bb6c0ca0 (showreel-82-signpad, 80 s)
