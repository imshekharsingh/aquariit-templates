# showreel-85-jumpbar (web TRIAL experiment 2, post Mon 21 Dec 20:00 IST as an Instagram Trial, after the main reels)

## REEL CARD (studio-handover)
IDEA: you tap Reviews in a shop page's sticky tab bar and the page jumps so the title lands under the bar; html { scroll-padding-top: 64px; } makes every
  jump stop just below the bar. Trial experiment 2: the hook is a STATEMENT in the viewer's words ("You tapped Reviews. It hid under the bar.").
CLIENT'S WORDS: "Tomorrow's web reel ... is that a trial reel or regular one? I don't see trial one yet" (20 Dec 15:06 IST): this is the trial.
- New scene: scripts/explainer/85-jumpbar.html (K12 clean-UI page, K13 in-place fix, house look web-ink-vermilion; core 9: no look wait).
- Posting plan (design/posting-plan.md 1): no Good asked; the studio decides on topic + opening + nothing broken + send line.
TRIED AND REJECTED: password autofill topic (MDN: browsers fill login fields even without autocomplete hints, so the claim would be shaky).
STEP: build v1, local draft, cloud draft #1 to the app.
NEXT: critic on draft #1, fixes, finish render, unhide; ~20:30 IST Mon posted-check.

## CLIENT
CURRENT DRAFT: none yet
CLIENT NOTES: 0 of 0 hold (no draft yet)

## SCOUT
SCOUT (20 Dec): topic = a section link on a phone page lands its title under the sticky bar (a fault you did with your own thumb); fix scroll-padding-top.
FACTS: CONFIRMED MDN scroll-padding-top (offsets for the top of the optimal viewing region of the scrollport; excludes regions obscured by fixed-positioned toolbars); browser-compat-data: Chrome 69, Firefox 68, Safari 14.1 (iOS mirror), standard track. Read 20 Dec 2026.
DO NOT SAY: that it changes ordinary scrolling, or that 64px is a rule (post text: use your bar's real height).
SCOUT: DONE 20 Dec

## LOCKED
- house look web-ink-vermilion: ink ground, one saturated hue (vermilion) on the fault only, mint only for the fix (client pick B, 19 Dec).
- the code acts: 64px flies onto the bar it measures and the padding band is drawn (client 17 Dec).
- text measured as drawn stays 36 px+ at 1080 (K12 type classes).
- still camera, one hero spot (the page); the fix plays in place (Ref 49, client 20 Dec).
- no drawn hands: the thumb is a ringed dot (client 16 Dec).
- the hook and the post text's first line are statements, never questions (trial experiment 2).

## MANDATORY GATE (design/mandatory.md; builder's plan, filled from PREFLIGHT-ALL and the draft)
1. Topic: PASS: fault you did with your own thumb on your own phone; one fix; real CSS (MDN scroll-padding-top)
2. Frame 0: PASS: AUTO SUBJECT FILL: 52% at frame 0; HOOK BUG: first at 0.45 s, second at 1.95 s: ok; frame 0 = the page mid-jump with the dot on Reviews; the hook (a statement) on from 0.0 s, voice at 0.33 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; hook at top 131 css, captions at y 79.5 %, brackets at x 38-46 css (left edge, clear of the right-side buttons), marks inside x 34-472
4. No overlap: PASS: AUTO OVERLAP: none (stills run 20 Dec)
5. Motion: PASS: POP, CALM, DEAD, VARIETY, MUTE on the local draft; FLOW continuity 96 %, median step 1.0; still camera, the page floats and a slow sheen crosses it
6. Subtitles: PASS: live captions word by word (PL.captions), text 36 px+ as drawn
7. Voice: PASS: AUTO voice fits on the real voice; voice pack b0809b7b0a4e: 41 words in 0.33-15.80 s = 2.65 w/s; pauses 0.8-1.5 s
8. Sound: PASS: SOUND checks on the local draft; hand cues on every tap, landing and the token; bed .5
9. Payoff: PASS: 64px lands on the bar, the mint padding band is drawn, the next tap lands the title just below the bar
10. Facts: PASS: MDN scroll-padding-top + browser-compat-data (read 20 Dec 2026)
11. Post data: PASS: captions.json showreel-85-jumpbar, channel web, postOn 2026-12-21 20:00, hidden true until the finish render; trial-plan queue 2026-12-21 experiment
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: render #1 = FINISH DRAFT (Showreel run 50624620065, main, parts 3, 17.6 s, 1080x1920, draft #3 PASS 5f63d70a; BAR HOLDS, CRITIC READY draft #3, OWNER CHAT CALL studio decides): OQA LOUD -13.9 LUFS, true peak -2.9 dBTP; OUTPUT QA: PASS; owner checks success; issue #4217 checks passed; R2 v/showreel-85-jumpbar.mp4; full-size frames run50624620065 looked at, noted send.
14. Cuts: PASS: AUTO FLOW: cuts 0; one page, still camera
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 96% (median step 1.0, 0 declared transitions); one page from 0 to the end; the code card docks on it
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 37 of 38 animated elements have a cue (97%): ok

## SCRIPT
SCRIPT: TIMED 20 Dec 41 words, 15.47 s, 2.65 w/s (voice pack b0809b7b0a4e, voice-only run 50609204870, af_heart speed .88/.85: voice.at 0.3 / 3.85 / 7.35 / 10.45 / 13.65; heard 0.33-15.80 s; pauses 0.8-1.5 s)
SCRIPT: You tapped Reviews, and the title hid under the bar. / So you scroll back up, every single time. / One line fixes it: scroll padding top. / Now every jump lands just below the bar. / Scroll padding equals the bar's height.

LOCAL DRAFT: PASS 5f63d70a voice 67f746dc6044 (showreel-85-jumpbar; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-20T11:31Z, 171 s)
UI CLEAN: PASS (showreel-85-jumpbar; 2026-12-20T11:29Z)

STILLS CHECK: APPROVED (trial experiment 2 thread, 20 Dec): stills sheet 0-16.5 s opened at 540x960 and 1080 crops: hook clear of the page, x-ray shows the hidden title in its dashed box, 64px chip inside the bar, code on three lines docked on the page, the fixed jump lands the title below the bar inside the mint band, both marks inside the frame
PREMIUM: animation 7/10, cleanliness 8/10, premium 7/10 (builder's own check: K12 page passes UI CLEAN, one vermilion button, mint only on the fix)

## DRAFT #1 (cloud Draft run 50613352371, DRAFT: PASS 0dbf43b2, N14 PASS -2 ms): builder's full-size look = FIX (not sent anywhere)
- picture: the page was text rows only -> customer photo thumbnails on every review (house palette); half-cut row above Add to bag -> a taller, smoother fade; hook tight on the card -> card 12 px lower. LOCAL DRAFT PASS 40fa9b74.

## LAB lines (2026-12-20, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 102 px at 1080 wide, 2.5x the median word (40 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 0.7 s - inside the rule (1.5 s); references about 2.3 s; still share 0.17
- LAB ticks: 0.28 high-band ticks a second against 6.48 picture actions a second; 21 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +18 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.0 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -15 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 228 deg, saturation 43 %))
- OWNERCHECK N7 PASS: median move 0.60 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +18 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 21 % of actions have a hit, 0.28 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

## DRAFT #1 (cloud Draft run 50613352371, DRAFT: PASS 0dbf43b2, N14 PASS -2 ms): builder's full-size look = FIX (not sent anywhere)
- picture: the page was text rows only -> customer photo thumbnails on every review (house palette); half-cut row above Add to bag -> a taller, smoother fade; hook tight on the card -> card 12 px lower. LOCAL DRAFT PASS 40fa9b74.

## Bar review (Draft #2, run 50615722029), craft-review thread, 2026-12-20
Strong: the start reads in one glance (statement hook, the list already jumped, title gone), one big card, real store content, clean code card, the end formula with two quiet marks. UI CLEAN PASS.
Gaps (quick, no story change):
1. Hierarchy: "Add to bag · €59" is a full vermilion button for the whole reel, the hottest shape on screen while the subject is the bar and the hidden title (the 84 "loud side button" fault, F16). Make it quiet (graphite fill or outline, white text); the vermilion belongs to the hook word and the fault only.
2. Finish, about 3.5-5 s: the revealed "Reviews" heading is drawn on top of the tab labels ("Reviews" over "Sizes"), so two lines of text overlap and it reads as a glitch. Show it as a designed reveal: fade the bar to ~40 % (x-ray) or dim the tab labels while the dashed outline shows the heading beneath; never two full-strength texts on each other.
3. Finish: the bottom review row is sliced by the button (stars and a half thumbnail peeking under "Add to bag" in every frame). Add a soft fade at the list's bottom edge above the button, or end the list on a whole row.
4. Optional: the small "Fix: the jump that hides the title" label above the card is meta text at label size; drop it or make it the caption line.
Phone-size pass (critic note, posting-plan 3): topic and opening clear by 0.5 s, nothing else broken at 360 px, send line "Scroll padding = the bar's height." lands on the keep frame. After 1-3 it is ready to render.
- BAR: BELOW vs web-82-signpad + ref-49 (reviewer: craft-review thread, 2026-12-20): picture Y, hierarchy N, finish N, start Y, end Y; sheet review/web/showreel-85-jumpbar.bar.jpg; loud vermilion "Add to bag" all reel, heading drawn over the tab labels at 3.5-5 s, bottom row sliced by the button

## BAR review round 1 (craft thread, 20 Dec ~16:47 IST, on draft #2 run 50615722029): BELOW on hierarchy + finish, 3 fixes -> applied
1. Add to bag is now the kit's quiet button (no vermilion); colour lives in the product: the overshirt is muted rust (#a84a33) in the review photos and the bar's product thumb (HARMONY H3 1.1 %).
2. x-ray: the tab labels, indicator and thumb fade out fully and the bar thins to 35 %, so only the hidden title shows inside the dashed box.
3. the list fades out above the button (150 px fade), no sliced row.
LOCAL DRAFT PASS 5f63d70a; full-size local shoot local-fix4 (0.5 / 3.2 / 4 / 12.5 / 17 s) noted send.

## BAR review round 2 (craft-review thread, 20 Dec ~17:09 IST, on local-fix4 = LOCAL DRAFT 5f63d70a)
- BAR: HOLDS vs web-82-signpad + ref-49 (reviewer: craft-review thread, 2026-12-20): picture Y, hierarchy Y, finish Y, start Y, end Y; sheet review/web/showreel-85-jumpbar.bar.jpg
- Taste note (not blocking): mute every rust thumb but the first. Not taken: the rust thumbs carry HARMONY H3 (1.1 %, floor 1 %) since the button went quiet; muting four of five would drop the house accent below the floor.
PREFLIGHT-ALL: PASS 5f63d70a (showreel-85-jumpbar, 69 s)

## DRAFT #3 (cloud Draft run 50620570248, DRAFT: PASS 5f63d70a = the scene the bar reviewer held; full-size noted send; not shown in the app: release check)
CURRENT DRAFT: #3
- OWNER CHAT CALL 2026-12-20: studio decides (posting plan; trial experiment 2, client posts it as a Trial at 20:00 Mon 21)
- CRITIC: READY (draft #3) (reviewer: craft-review thread, 2026-12-20; cloud frames match the held local-fix4)
CLIENT NOTES: 0 of 0 hold (draft #3)
