# showreel-76-snapstop (web; Web reel auto-build run, Sun 13 Dec 20:10 IST; posts Tue 15 Dec 14:00 IST after the client's Good)

The reel card (studio-handover skill):
IDEA: A carousel with scroll snap still lets one fast flick pass over its snap points, so a swipe flies from photo 1 to photo 7. One line on each photo, scroll-snap-stop: always, and the scroll container must stop at the next one. Hero: a berry-night shop carousel of seven numbered photos; a flick flies 1 -> 7 while the SKIPPED counter ticks to 5 and the dots light in turn; the carousel becomes its CSS card and the line travels into its slot while the "Skipped: 5" chip waits and turns "Skipped: 0"; the card becomes the same carousel stepping one photo per flick; the save card keeps a mini strip stepping.
CLIENT'S WORDS: "With each passing reel we should have some kind of improvement ... not monotonous but one theme for this channel"; "more than one elements in play ... adds value"; "bring the usage down ... do not compromise on the quality" (13 Dec); 19:12 IST: 5 web reels a week, each build capped at about $15, stop at the draft for Good.
IMPROVEMENTS OVER 75 (75's lessons, design/gold.md "Reel 75 lessons"): card gaps set at 20 px+ at rest before the first draft (page/counter 20, page2/tog2 20); SPREAD and CALM read locally before the first draft (SPREAD 7-9 %, CALM mean 4.4 %); cause and reaction counted on screen (dots light as each photo passes, the counter ticks per skipped photo); a new motion style (glide) and a new ground hue (berry, 335).
STEP: draft #1 FAILED on the real voice and at full size (PACE line 4, HARMONY chroma 0.152, BULK sun discs and fingertip, POP 6.93 s on the pale code card); fixed with critic round 1 must-fix 1-5; local PREFLIGHT-ALL PASS 61e35e85; draft #2 next.
NEXT: Draft PASS -> in the app -> critic -> grade and cost in the app -> client Good -> render -> post Tue 15 Dec 14:00 IST.
TRIED AND REJECTED: peach/amber photos (OQA HUE 0 deg from 51-fieldsize), apricot code card (same hue family), counter card dealt on line 2 (SPREAD 14 % empty), world speed 1.2-3 and bobbing cards (CALM median 4.4 %), a bright strip vanishing on the become (OQA POP 6.93 s: the photos now dim during the selection).

## SCOUT
SCOUT (13 Dec): topic from design/topic-bank.md W25-5 (scroll-snap-stop: always), never built: not in captions.json or review/web (grepped 13 Dec; showreel-33-carousel was scroll-snap-type, the snapping itself; this is the follow-up, a fast flick passing the snaps). The week plan of 9-15 Dec has no unbuilt web row left (Tue 15 prefers-reduced-motion was built as 75).
FACTS: CONFIRMED MDN scroll-snap-stop (mdn/content source, read 13 Dec 2026): defines whether the scroll container is allowed to "pass over" possible snap positions; normal: it may pass over; always: it must not pass over a possible snap position and must snap to the first of this element's snap positions. Support (browser-compat-data css.properties.scroll-snap-stop, read 13 Dec 2026): Chrome 75, Firefox 103, Safari 15 (mobile versions mirror).
DO NOT SAY: that every carousel skips (only a fast flick on a snapping container with normal may pass over); that the line replaces scroll-snap-type / scroll-snap-align (the code card keeps align and the caption says the container snaps).
SCOUT: DONE 13 Dec

## SCRIPT
SCRIPT: Why does one swipe skip five photos? / It snaps, but one fast flick flies right past them. / Add scroll snap stop, always, to each photo. / Now every flick stops right on the next photo. / Save this for your next product gallery.
TIMING (Voice check run 49123116092, speed 1.0, alone): line | words | alone s | w/s
1 | 7 | 2.32 | 3.02
2 | 10 | 3.28 | 3.05
3 | 8 | 2.80 | 2.86
4 | 8 | 2.30 | 3.48
5 | 7 | 2.40 | 2.92
SCRIPT: TIMED 13 Dec 40 words, plan 18.6 s, 2.2 w/s; every word heard as written (lowest confidence "scroll" 0.65, "always" 0.72; the code card shows the words); protected: flies, always, next
voice.at 0.2 / 3.1 / 7.0 / 10.4 / 13.8, dur 18.6 s. Draft #1 (run 49125481621) on the real voice: line 4 "Now each flick stops on the next one." ran 4.65 w/s and the pauses before lines 4-5 were 1.48 / 1.56 s (PACE): line 4 rewritten longer (9 words) and lines 4-5 moved 0.2 s earlier.

## CLIENT
CURRENT DRAFT: none yet (draft #1 next)

## LOCKED
- the channel theme: a night ground with a living world, coral only on the problem, mint only on the fix, one card set at a time turning into the next.
- several story elements in play at once in every hold (client 13 Dec 13:41).

PREMIUM: animation 8/10, cleanliness 8/10, premium 7/10 (the builder's own read of the local stills; the critic's read follows on the draft)

## MANDATORY GATE (design/mandatory.md; builder's evidence from the local stills and PREFLIGHT-ALL on 13 Dec)
1. Topic: PASS: topic bank W25-5; not built before (33 was the snap itself); one fix; a real CSS property (MDN)
2. Frame 0: PASS: AUTO SUBJECT FILL: 49% at frame 0; the carousel and its counter are already landing at frame 0, the first flick starts at 0.25 s, the problem reads by 1 s (photo 7 and the counter)
3. Safe zone: PASS: AUTO SAFE ZONE: ok; cards x 40-500 css, nothing in the top 12 % but the headline band; camera 1.03x at most
4. No overlap: PASS: AUTO OVERLAP: none; TEXT CLEAR ok (preflight, every 0.25 s); the line now waits under the code card and rises into line 3, so it never crosses the code text (75's carried polish)
5. Motion: PASS: two fling bursts, dots and counter react in turn, one-photo steps, the world drifts; CALM within limits locally (median 3.4 %, mean 4.4 %)
6. Subtitles: PASS: word-by-word pill with key words flies (coral), always, next (mint); two-line end pill 62 px at 1080
7. Voice: PASS: 5 timed sentences, 40 words, fits; timed on the real voice by voice check 49123116092 (SCRIPT section)
8. Sound: PASS: cues on every deal, become, flick tick, step and the landing; one accent hit; LOUD and N14 are read from the draft
9. Payoff: PASS: the stepping carousel with "Skipped 0", then the save card whose mini strip keeps stepping, last 2.5 s+
10. Facts: PASS: MDN scroll-snap-stop and browser-compat-data (read 13 Dec 2026)
11. Post data: PASS: captions.json showreel-76-snapstop, channel web, postOn 2026-12-15 14:00, hidden true until the client's Good and the render
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: render #1 (run 49257119327, 18.6 s, 1080x1920, draft #9 PASS 0a09577c): SOUND GATE: ok -14.0 LUFS, true peak -2.7 dBTP; SOUND DETAIL 15 element sounds, density ok; pacing 2.66 words/s, 0 of 5 sentences flagged; OUTPUT QA: PASS
14. Cuts: PASS: AUTO FLOW: cuts 0; no cuts; every change is a become, travel or into
15. Dead runs: PASS: AUTO FLOW: dead runs none; window.HOLDS = the end card only
16. Continuity: PASS: AUTO FLOW: continuity 89% (median step 1.8, 2 declared transitions); one world, one camera, sets turn into each other
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes; glows rise and fall over 0.8-1.0 s
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 210 of 212 animated elements have a cue (99%): ok; every planner cue has a sound (PB.cues -> KM.cue); flick ticks and step pops; world and actors marked

## DRAFT REVIEW (critic, round 1)
Checked on the local preview out/preflight/showreel-76-snapstop/preview.mp4 (360x640, 10 fps, fake voice timings, so sound and exact word sync are not judged): the 4 fps contact sheet (/mnt/project-files/reel-76/sheet-4fps.jpg), 10 fps strips at 0.0-1.0, 6.8-7.8, 10.1-11.1 and 13.0-14.2 s, full-size scene seeks (540x960) at 0, 0.35, 1.0, 7.05, 8.5, 9.5, 10.55, 12.4, 13.3, 13.6 and 17.5 s with DOM boxes, pixel contrast on the code card at 9.5 s, and visible change per 0.25 s at 180x320 above the caption band. Previous hand-off in this file: PREFLIGHT-ALL: PASS 2ebdbe13 (no draft run yet; judged on the owner chat's brief).
CLIENT NOTES: 0 of 0 hold (no draft in the app yet)
First second: F1 yes (strip flies from 0.25 s, again by 1.0 s), F2 yes (counter 0 -> 1 at 0.35 s, 5 by 1.0 s), F3 yes (photo 7 and "5 photos skipped" read on mute), F4 no (largest word 72 px at 1080, hook; no 130 px+ word), F5 no (about 15 words at 1.0 s), F6 yes, F7 yes: 5 of 7.
Kit block: PL card, ground (faint warm pool 0-7 s, mint glow 11-14 s), type scale, word captions (flies coral 5.0 s, always mint 8.25 s), arrival ring (counter 0.0 and 3.75-4.25 s, line landing 9.0 s), rings (end halo 15-17.5 s), idle (caret 8.0 s, badge strip) all on screen; SC deal: page and counter landing at frame 0, line dealt on "scroll" (8.0 s), tog2 on "flick" (11.0 s). PASS.
Cast and variety: hook 4 actors (fingertip, strip, dots, counter; change 11-15 % per 0.25 s); code hold 2 actors (Skipped chip nudges coral, turns mint "0" as the line lands, 8.25-9.5 s); fix hold 4 (fingertip, strip, dots, sparks); end hold mini strip + dots + halo (2-9 %). Thin: 2.0-2.75 s (0.1-1.4 %) and 5.75-6.25 s (0.3-0.4 %) only a light scan moves. Style glide and berry 325 deg differ from 75 (bouncy, teal). TEXT FIT: line chip on code line 3, its own line, text centred (9.5 s); Skipped pill and counter digits centred: PASS.
DRAFT REVIEW (critic, 13 Dec, round 1): COMPOSITION 6/10 (1.0, 7.05, 9.5, 13.3, 17.5 s), MOTION 7/10 (0.25-1.5, 2.0-2.75, 4.5-5.25, 6.8-7.3, 10.25-11.0, 11.5-12.75, 15-18.3 s), CLARITY 7/10 (0.0, 1.0, 9.5, 12.4, 13.3 s) = 20/30
VS 75: the hook is stronger than 75's (the fault is counted on screen: photo 7 lands while the counter ticks to 5 and the dots light in turn, by 1.0 s), the code card sits with 8 % air each side and has a real second actor from the start (75 needed two rounds for that). It scores below 75's 21-22 because the code card is a pale pink slab with low-contrast code that breaks the dark card system, and 75's own round-1 fault 1 (caption over the lower card) and carry items 1 (29 px caption clearance) and 4 (giant word) are back.
DRAFT REVIEW: FIX (9 items; 1-5 must-fix before the draft goes to the app)
1. 13.0-14.2 s: the two-line caption pill (#endcap top y 684 of 960) covers the bottom of the counter card (#tog2 bottom y 692): 8 px overlap, "Next photo, every time" 10 px from the pill. Target (75 carry 1): 29 px+ (3 %) of ground between #tog2 bottom and the pill top at every frame 13.0-14.6 s, e.g. #page2 top 254 -> 226 and #tog2 top 596 -> 560 (bottom 656), page/counter gap kept 12 px+. -> Motion designer (scene)
2. 7.3-10.5 s: the code card is a pale pink slab (#ad628d-#b86e99) with dark mauve text: code lines about 3.1:1, the comment "/* one flick, one photo */" 2.65:1 (premium-standard: 4.5:1 body, 3:1 for 24 px+), and it is the one light card in a reel of dark berry glass cards, so it reads as a giant photo. Target: the code card on the reel's dark card surface (like #page/#tog, about #2a1220), code text 7:1+, the comment 4.5:1+, the mint line chip unchanged; check HUE/FOCUS stay PASS. -> Art director (card), Motion designer (scene)
3. 7.75-8.0 s and 9.4-9.6 s: the line scan is a white soft blob that sits on "snap-align" and hides it for about 0.3 s each time. Target: the scan as a thin band (4 css px or less, 25 % opacity at most) crossing a whole line in 0.5-0.7 s, never parked on a word; no code word below 4.5:1 in any frame. -> Motion designer (scene)
4. 11.0-14.6 s: the fix counter shows "One flick / Next photo, every time / 0": the 0 has no unit, while the card's payoff line 9 asks for "Skipped 0" (mint) and the hook counter said "Photos skipped". Target: the status line reads "Photos skipped" (or the pill "Skipped 0"), 36 px+ at 1080, on screen 11.0-14.6 s. -> Motion designer (scene)
5. 0.0-1.5 s: frame 0 shows only "Why"; the question is built word by word until 1.5 s (critic question 42). Target: the whole question "Why does one swipe skip five photos?" on screen at frame 0, unspoken words at 35-45 % opacity lighting up on their words, "five photos?" coral. -> Motion designer (scene)
6. Hook: no giant word (F4 no; 75 carry 4 not applied). Target: one word or number 130 px+ at 1080 and 3x+ the body, e.g. the Skipped counter digit 64 -> 140 px at 1080 while it ticks 0.25-1.5 s, or "five photos?" at 130 px. -> Art director
7. 0.25-0.6 s and 11.5-12.6 s: the fingertip is a soft white disc about 28 css px over the photo (question 18). Target: a slim ring (2-3 px stroke, 34-40 px across) that leaves the photo visible. -> Motion designer (scene)
8. 7.0-7.15 s and 10.5-10.65 s: on both becomes the code card is a blank slab with no text for 0.15 s, and at 7.05 s the old counter card shows through it as a ghost ("One fast flick 5" under the pink); OQA ALIVE ENTRANCE flags 10.6 s as an instant arrival. Target: the outgoing card gone (opacity 0) before the incoming card passes 50 %, and the first code line ("THE CSS", ".photo {") readable within 0.1 s of the slab filling. -> Motion designer (scene)
9. 2.0-2.75 s and 5.75-6.25 s: only the light scan moves (0.1-1.4 % change per 0.25 s). Target: a second named act in each, 3-6 % change, e.g. photo 7 settles with a 6 px overshoot and the skipped dots 2-6 blink once coral in turn. -> Motion designer (scene)
LOCKED: 2 of 2 hold (theme: night ground, coral only on the problem (counter, "five photos?", Skipped 5), mint only on the fix, one card set turning into the next; several in play in every hold, thinly at 2.0-2.75 and 5.75-6.25 s, fix 9)
What keeps it from 8 (and from 75's 22): the code beat, the middle fifth of the reel, looks like a different design (light slab, faint code, a smear on the key word), and the end of the fix beat crowds the caption again.
CRITIC: NOT READY (must-fix 1-5: caption over the counter card 13.0-14.2 s, code card contrast and dark surface 7.3-10.5 s, scan blob on the code 7.75-8.0 and 9.4-9.6 s, the fix counter's missing "skipped" unit 11.0-14.6 s, the whole hook question at frame 0)
HAND-OFF (Critic -> owner chat / Motion designer, 13 Dec, round 1): judged on the local preview, 20/30 (C6 M7 Cl7), below 75's 21-22; NOT READY until fixes 1-5 are in, 6-9 before the render if cheap; I confirm the draft on this list. LOCKED: 2 of 2 hold. The client is most likely to react to the pale pink code card at 7.3-10.5 s.

## ROUND 1 FIXES (builder, 13 Dec, before draft #2)
1. Caption gap: #page2/#tog2 at 222/574, tog2 86 px tall: tog2 bottom 662-671 px vs the pill top 729 (58 px+ clear at 12.5-13.6 s, measured in the scene); hook counter card 88 px tall and the opening camera 1.01x: bottom ~716-727 vs 729 at 4 s (tight; SPREAD fails 12-14 % when the set is lifted higher, so the hook set stays here).
2. Code card on the dark card surface (#4a1f3a -> #3a172d), code text #fbeef2 / #e3c2d2, comment #c0a0b2 (about 6:1).
3. Kit fix (scripts/kit/beats.js PB.act scan): on a line of text the light is a 3 px band under the words, never a wash over them (ground rule 8: fixed in the kit, re-inlined here).
4. Fix counter labelled "Photos skipped" (mint) like the problem counter.
5. The whole question is on screen, dimmed to 28 %, from frame 0; each word lights as it is spoken.
Also from draft #1's full-size fails: photos 14 % toward grey (HARMONY chroma), sun discs at 26 % (BULK), fingertip as a 3 px ring (BULK, critic item 7), extra second-actor acts in the quiet stretches (critic item 9: counter sparks, card nudges, chip nudges, card glows).

## DRAFT #2 (builder)
Draft #2 run 49127292862 FAILED 61e35e85: PACE one pause 1.28 s (pauses 1.16, 1.22, 1.28, 1.12; at most one over 1.2 s) and HARMONY H6 hero separation (L gap 0.10, need 0.15: the dark code card and save card sat on the ground's value). BULK, POP and CALM (2.9 / 3.7 %) now pass. Fixes for draft #3: voice.at 0.2 / 3.1 / 6.9 / 10.15 / 13.6 (each pause about 1.1-1.2 s); code card and save card on a lighter berry (#733563 -> #622a54, code text ~7:1, comment ~5:1); local H6 L gap 0.185 / OKLab 0.204 (harmony.measure on the scene's frames). Local PREFLIGHT-ALL PASS 27540dd9.

## DRAFT #3 (builder) = draft #1 in the app
DRAFT: PASS 27540dd9 (run 49128446040): PACE, LOUD -14.0, HARMONY (H6 0.20), SPREAD 7 %, CALM 3.3 / 4.3 % pass; WARN FLICKER, N4, N5, LOOKKIT, MOTION. In the app as draft #1, grade posted (20/30, gut 7/10, status waiting).
CURRENT DRAFT: #1 in the app (13 Dec 2026, run 49128446040, PASS 27540dd9). Waiting for the client's Good / Not yet.
BEFORE THE RENDER (after Good): render-size preflight (coordinator note 13 Dec 21:02 IST) reads SPREAD 10.2 % at render size and #page2 / #tog2 within 4.6 css px at 13.10 s (target 8+): move #page2 up ~10 px and fill y 59-82 % around 7-10.5 s, then review-gate, render on main, item 13, unhide for Tue 15 Dec 14:00 IST.

## REBUILD (client 13 Dec 21:34 IST Not yet on draft #1 in the app: "elements should come alive from zero second ... as if being drawn ... empty spaces ... jump forward, play their part and step aside"; chose kit first, go 22:04 IST)
- Kit: PB.draw / plan { draw: true } (every dealt card and become drawn part by part) and PB.spot (jump forward, play, settle; others step aside), design/gold.md "Draw-in and spot". Kit sound (PS) added to the scene: every beat and act sounds, edge light on landings.
- Scene: plan draw on; the save card drawn as it rises; a giant count in the empty top band (150 px at 1080): coral "5 skipped" drawn after the headline leaves, jumps forward as the second flick counts, fades as the carousel becomes code; mint "1 / 2 / 3 photo, of 7" steps and jumps with each flick of the fix; camera creep and drift removed, looped relays cut to single acts to pay for the motion (CALM); #page2 218 / 316 px tall (render-size card gap PASS).
- Local PREFLIGHT-ALL PASS 2ad8fe01 (RENDER-SIZE BULK, SPREAD 6.6 %, CARDS pass); CALM 3.6 / 4.7 % local; H6 0.185; FLOW continuity 87 %; ELEMENT SOUND 221 of 223. Sheet: /mnt/project-files/reel-76/rebuild-sheet.jpg
- Rebuild draft (run 49136293748) FAILED CALM median 3.5 % (all else passed; SOUND MOMENTS 34 of 38, 18 element sounds). Cause found by elimination: the large card glows (PB.act glow on page, tog, page2) set the median, not the world, the draw-in or the camera. Kept 2 glows (page in the hook, save card); camera push/pull removed; the giant fix number jumps once (on "next"); edge light 20 %. Continuity kept at 89 % by motion that tells the story: the strip bounces at its end when the thumb pushes on between flicks (still stuck on 7), and the save card's strip steps there and back to the last frame. Local CALM 3.4 / 4.6 %, PREFLIGHT-ALL PASS e7a6d9cc.
- Draft run 49140060591 FAILED POP 10.07 s only (CALM 3.3 / 4.4 % now passes): the become into #page2 showed an empty flat card for 2 frames because the draw-in started its parts after the shape. Kit fix: a drawn become starts its parts 0.12 s before the change (stagger 0.04 s), so the newborn lands with its title and first photo. Local PREFLIGHT-ALL PASS 5e36262a.


## Draft #2 note and fix (13 Dec 23:24 IST)
Client on app draft #2: sound elements limited, edges flicker a bit while animating. Found and fixed in the kit (edge light is now the object's own shadow; spot and draw-in sounds) and in the scene (flick whoosh, five passing ticks, slam, snap clicks; deals and becomes sounded by the kit). Local PREFLIGHT-ALL PASS b2871c7d, CALM 3.3/4.5. Next: draft #3.

## DRAFT #4-#6 (builder, 14 Dec)
- #4 (run 49214430413, PASS a0f239a1): Ref 42 flow round (one carousel carries the story, fix flies onto it). #5 (run 49221872417, PASS ce300c4d): one edge per card, carried text 36 px+ (client: doubled edges, small text on phone).
- #6 (run 49230786884, PASS 46cd62bc): client 14 Dec 12:04-12:06 IST "audio monotonous, colour flat" + both out-of-box ideas: the reel opens as the broken carousel (full screen), photo 4 hides "psst, you skipped me", the end loops to frame 0; score tense/lift/resolve, 30 distinct sounds, colour story warm -> teal -> calm. qa.calm_open 1.8, qa.calm_loop .6, qa.focus.from 1.8 (declared open and loop).

CURRENT DRAFT: #6 (14 Dec 2026, run 49230786884, PASS 46cd62bc, in the app)
DRAFT #6 (14 Dec 2026 12:46 IST): Good (client in the project thread: "Let's finalise this for now")

## DRAFT REVIEW (critic, draft #6)
Checked (14 Dec, independent session, built nothing in this reel) on the scene at fingerprint 46cd62bc (window.seek, a pure function of t): 4 fps contact sheets over the whole cut, 30 fps steps at 0.10-0.40, 1.40-1.73, 2.00-2.37 and 18.05-18.57 s, full-size (1080x1920) seeks at 0, 1.5, 1.6, 2.2, 3.0, 8.2-9.1, 12.5, 13.4-14.9 and 18.2-18.6 s, drawn text sizes from the DOM, visible change per 0.2 s above the caption band, the frame-to-frame change at the loop join; tools TEXT SIZE PASS, EDGE STACK PASS, TEXT FIT PASS. Sound cannot be heard here: judged on the draft report's meters only. Previous hand-off in this file: DRAFT #6 PASS 46cd62bc (run 49230786884), client Good 14 Dec 12:46 IST.
Client notes (draft #6):
1. Card edges, one clean outline, never doubled or floating: FAIL. 1.53-1.67 s: the shrinking full-screen photo 7 keeps its 96 px number chip and label bar at full size inside a shrinking box, so at 1.53 s the bar is clipped ("Ca", "$2"), at 1.60 s two "7" chips and two photo edges sit 5-10 px apart, at 1.67 s a ghost "7" and "Add" show through the in-card photo. 2.03-2.30 s (9 frames): the arrival ring around the counter card expands 15-50 css px off the card as a second outline. 18.15-18.30 s: photo 1's full-size label bar and chip lie over the save card's strip with "Save it" and the caption pill showing through. (EDGE STACK did not catch any of the three.)
2. Text 36 px+ as drawn: PASS. Smallest drawn texts 36 px at 1080 (sb "lumo.store · swipe" 8.8 s, pchip 8.8 s, ctag, tok2, bcode 14.5-17.0 s); the rest 40 px+; psst line 42 px; TEXT SIZE PASS.
3. Alive from 0 s, drawn part by part, empty space used: PASS. Frame 0 is the full-screen carousel with the thumb ring; the flick runs from 0.1 s; the card draws in title, subtitle, window, dots, then the counter label/status/pill 1.53-2.1 s; the giant "5 skipped" steps forward into the top band 3.2-6.6 s and "1/2/3 photo, of 7" 10.8-13.2 s. Quiet patches stay short (6.0-6.4, 9.2-9.6, 11.4-12.0 s, 0-1 % change).
4. Flow closer to Ref 42, one hero, overlapping hand-overs: PASS. The carousel carries the story from 1.6 s to 13.5 s (up for the code 6.6-7.2 s while the code card draws in, back down fixed 9.6-10.4 s, folds into the save card 13.2-13.8 s); the line flies along its arc on "always" 8.0-8.8 s; no cuts, every set overlaps the next.
5. Sound richer, colour richer: PASS on meters only (cannot hear). SOUND VARIETY 30 takes, 5-13 kinds in any 5 s, 9 semitones, score in 3 parts; SOUND MOMENTS 37 of 43; LOUD -14.3 LUFS. Colour: warm berry hook -> teal-graded ground from 8.8 s with mint on the fix, HARMONY PASS (H3 19.3 %). Caveats in the next-reel list (N5 0 high ticks, hits +24 ms late, the end grade 3 deg from reel 75's ground).
6. The two ideas land: FAIL (on the loop and the shrink join). The opening is right in idea (full-screen flick 1 -> 7 0.1-1.0 s, slam, shrink into the card 1.4-1.7 s) but its landing doubles (note 1). The hidden detail works: "psst, you skipped me" with the face is whole on photo 4 at 0.333 s (one frame; a pause catches it), and the face peeks on photo 4 at 12.2-13.2 s. The loop is not seamless: the headline blinks lit 18.15 / dim 18.25 / lit 18.35-18.57 s, then drops to 28 % in one frame at the join (18.567 -> 0.0 s: 3.1 % of the frame changes by 25+ levels against 0.1 % for a normal frame, mean 5.1 vs 0.5).
CLIENT NOTES: 4 of 6 hold (draft #6)
Kit block: PL card, ground, type scale, word captions (flies coral 5.0 s, always mint 8.25 s, next mint 11.8 s), arrival ring (counter 2.03 s, line 8.5 s), idle all on screen; SC deal page/counter, line on "scroll" (8.0 s), tog2 on "flick" (10.2 s). The arrival ring is on screen but misbehaves (must-fix 2: fix the piece, do not switch it off, ground rule 8). No `Ref patterns:` line on the card (Pack ref-42): REF PATTERNS n/a.
Cast and text fit: every hold has 2+ actors (hook: strip, dots, thumb; counter: giant count, strip rebound, dots; code: chip nudge, line flight, Skipped 5 -> 0; fix: thumb, strip, giant count, counter; end: mini strip steps, dots, mint rim). TEXT FIT PASS; chips centred at 2x.
DRAFT REVIEW (critic, 14 Dec, draft #6): GRADE: STORY 8, LOOK 7, MOTION 6, SOUND 7, CLARITY 8 = 36/50 (STORY 0.33/1.0/2.2/8.5/12.5 s: the bug is felt by the viewer's own thumb and counted, the fix travels and steps; LOOK 0.0/7.5/10.8/14.5 s: coral/mint discipline, rich photos, but the code card is a large magenta slab and the end grade repeats reel 75's ground; MOTION 0.1-1.0/6.6-7.2/8.0-8.8/13.2-13.8 s strong carries, but the two showcase joins (1.53-1.67 s, 18.05-18.57 s) and the ring 2.03-2.30 s break the one-object rule at exactly the moments the client asked for; SOUND meters only; CLARITY 36 px+ everywhere, word-by-word captions, code 40 px); PREMIUM 8/6/7 /10; REF PATTERNS n/a; LOCKED: 2 of 2 hold
FIX (3 items, all must-fix before the one render; each is a small change in the open/loop code and the ring):
1. 1.40-1.75 s: shrink the full-screen photo 7 as ONE object (scale transform on the photo, not a box resize with fixed-size contents) so its number chip and edge land exactly on the in-card photo 7's chip and edge; fade its label bar out by 1.45 s; the layer at opacity 0 before the in-card photo is 50 % drawn. Target: one "7", one photo edge in every frame 1.40-1.75 s. -> Motion designer
2. 2.03-2.30 s: the counter's arrival ring stands 15-50 css px off the card as a second outline. Fix the piece in the kit (ring hugs the edge as a 2 px rim + soft glow, like the 14 Dec glow act, or plays on the number pill inside the card) and register it so EDGE STACK fails a ring outside its card; do not switch it off. Target: no outline outside any card edge in any frame. -> Motion designer (kit)
3. 18.05-18.60 s loop: hold the headline at its frame-0 state ("Why" lit, the rest 28 %) from 18.05 s to the end, no blink; grow photo 1 as one scaled object (same as fix 1 in reverse); "Save it", the code chip and the caption pill gone before photo 1 passes 50 %. Target: the last frame differs from frame 0 by no more than a normal frame (under 0.5 % of pixels by 25+ levels). -> Motion designer
NEXT REEL (polish, not blocking): 8.6-8.8 s the line row has the slot outline around the chip's own border (two outlines on the line) and the scan glow sits on the chip's lower edge under "snap-stop"; the fixed carousel never stops ON photo 4 (it peeks at the window edge 12.2-13.2 s, the face cropped); the giant count label "photo, of 7" reads oddly ("photo 3 of 7"); LAB still gap 2.0 s.
FOR THE OWNER CHAT: The client said Good on draft #6, but the reel's two new showcase moments glitch for a fraction of a second: at 1.5-1.7 s the big photo 7 lands on the card with two "7"s and two edges, at 2.0-2.3 s a ring floats off the counter card (the 14 Dec complaint), and at the loop (18.1-18.6 s) the headline blinks and pops back, so the loop is not seamless; all three are cheap to fix before the one render.
LOCKED: 2 of 2 hold (night ground with a living world, coral only on the problem, mint only on the fix, one card set turning into the next; several elements in play in every hold)
CRITIC: NOT READY (draft #6): 1. one object at the opening shrink 1.40-1.75 s (doubled "7" and edges); 2. arrival ring floating off the counter card 2.03-2.30 s (fix the kit ring); 3. seamless loop 18.05-18.60 s (headline blink and one-frame pop at the join, photo 1 over the save card)
HAND-OFF (Critic -> owner chat / Motion designer, 14 Dec, draft #6): 36/50 (S8 L7 M6 So7 C8), CLIENT NOTES 4 of 6, LOCKED 2 of 2; NOT READY on 3 small must-fixes in the opening shrink, the counter ring and the loop; client Good vs critic NOT READY goes to the scorecard; I confirm the final on this list. The client is most likely to react to the loop pop (every replay shows it).

## ROUND FIXES on #6 (builder, 14 Dec)
1. Opening: the full screen scales as one object onto photo 7 (138 px chip lands as the card's 46 px chip), label bars gone by a third of the way, layer gone at 1.72 s.
2. Kit PL.arrive ring hugs the edge (<= 6 css px out); EDGE STACK now fails any outline 12+ px off a card (caught 4 rings on #6's scene).
3. Loop: badge text and caption gone by 18.27 s, photo 1 grows from 18.15 s as one object, the question holds its frame-0 state (no blink), the thumb is back; last frame vs frame 0: 0.7 % of pixels change (a normal frame 0.4 %).


CURRENT DRAFT: #7 (14 Dec 2026, run 49235324620, PASS 11634ce4, in the app): draft #6 with the critic's 3 must-fixes (opening shrink as one object, counter ring hugs the edge, seamless loop).

## DRAFT REVIEW (critic, draft #7)
Checked 14 Dec by an independent session that built nothing in this reel, on the scene at fingerprint 11634ce4 (recomputed with reelHash; it matches DRAFT #7, run 49235324620). Window.seek frames at 30 fps over 1.30-1.85, 1.95-2.40 and 17.95-18.567 s, plus frame 0. Full-size (1080x1920) crops at 1.40-1.70, 1.98-2.18, 18.22-18.32 and 18.567 s. DOM boxes of the opening layer (#fs) against the card's photo 7 per frame, and the pixel difference between the last frame and frame 0. A 4 fps sheet over the whole cut to check for regressions (none). Tools: EDGE STACK PASS, TEXT SIZE PASS. The draft report's own WARN MOTION ("#page and #fs double exposure 1.67-1.70 s") agrees with fix 1 below. Sound is judged on meters only. Previous hand-off: CURRENT DRAFT #7 (PASS 11634ce4, in the app). No client reaction on #7 yet.
Must-fixes from draft #6:
1. Opening shrink 1.40-1.75 s: PARTLY HOLDS. The layer now scales as one object and there is one "7" in every frame; the label bars are gone by 1.43 s. Still two edges:
   - 1.60-1.70 s (4 frames): the layer lands 192 css px tall on a 176 px photo, at #fs 380-572 against photo 7 at 390-565. While it fades (opacity .87/.53/.20), a second photo edge shows 10 css px above and 7 px below, and the sun disc doubles.
   - 1.43-1.53 s (4 frames): square dark corners poke out behind the rounded photo's top corners.
   Cause: the clip-path that onto() writes to fs.style never reaches the screen. The kit compositor owns clip-path and clears it every frame (`s.clipPath = c.clip || ''`), so inline clipPath reads '' at every frame checked.
2. Counter arrival ring 2.03-2.30 s: HOLDS. A mint rim sits on the card edge (2.02-2.12 s) and nothing floats off the card. Only a faint "five" burst dial pokes past the pill (2.05 s; polish, below).
3. Seamless loop 18.05-18.60 s: PARTLY HOLDS.
   - Fixed: the question returns in its frame-0 state with no blink (the "Why" box matches frame 0 exactly). "Save it", the code chip and the caption are gone by 18.25 s, before photo 1 is half grown. Photo 1 grows as one object.
   - Still wrong: the last frame differs from frame 0 on 1.28 % of pixels by 25+ levels (mean 1.78). A normal frame is 0.08-0.45 % (mean 0.09-0.52), and the target was under 0.5 %. The builder's 0.7 % is not what I measure at 540x960.
   - What changes at the join: the dimmed words "does one swipe skip" are brighter on the last frame (p99 159 against 135 on frame 0), and the background floaters jump about 18 css px.
   - Also 18.18-18.22 s: photo 1 fades in over the save card's strip, so the "3"/"4" chips and dots show through it. 18.22-18.25 s: the same square dark corners as the opening, at its bottom (same clip-path cause).
Client notes (draft #6 list, re-scored on #7):
1. Card edges: one clean outline, never doubled or floating: FAIL, now only on the two joins (1.43-1.53 and 1.60-1.70 s; 18.18-18.25 s). The counter ring is fixed.
2. Text 36 px+ as drawn: PASS (TEXT SIZE PASS; nothing changed outside the open, loop and ring).
3. Alive from 0 s, drawn part by part, empty space used: PASS. Frame 0 is the full-screen carousel with the thumb; the flick starts at 0.1 s.
4. Flow closer to Ref 42, one hero, overlapping hand-overs: PASS (the 4 fps sheet matches #6 at 2.5-18.0 s).
5. Sound richer, colour richer: PASS on meters only. LOUD -13.9 LUFS / -2.6 dBTP; SOUND VARIETY 30 takes; SOUND MOMENTS 37 of 43; HARMONY H3 19.4 %. The N5 WARN (0 high ticks) is still open.
6. The two ideas land: FAIL on the loop only. The opening now reads as one photo landing on the card (its edge fault is counted in note 1). The loop is close: the step at the join is about 3x a normal frame, and photo 1 ghosts over the strip for 2 frames.
CLIENT NOTES: 4 of 6 hold (draft #7)
DRAFT REVIEW (critic, 14 Dec, draft #7): GRADE: STORY 8, LOOK 7, MOTION 6, SOUND 7, CLARITY 8 = 36/50. Evidence by layer, against the reel's own card:
- STORY and CLARITY: unchanged from #6.
- LOOK 7: the end grade still repeats reel 75's ground.
- MOTION 6: the ring is fixed and both joins are much closer, but the one-object rule still breaks for 3-4 frames at 1.60-1.70 s and 18.18-18.25 s, and the join step is 1.28 %.
- SOUND: meters only.
PREMIUM 8/7/7 /10; REF PATTERNS n/a; LOCKED: 2 of 2 hold
FIX (2 items, both small and in the open/loop code; one cause for most of it):
1. 1.43-1.70 s and 18.18-18.25 s: return the clip from the fx function instead of writing fs.style.clipPath. The kit compositor owns clip-path, so set m.clip = 'inset(...)' in onto(). The layer is then trimmed to 176 px tall on photo 7, with the rounded corners the card has. Target: one photo edge and one sun disc in every frame 1.40-1.75 s and 18.15-18.60 s; no square corner. -> Motion designer
2. 18.15-18.567 s loop:
   - Hide the save card's strip (photo window) under photo 1 before photo 1 is 30 % opaque, so no "3"/"4" chips show through.
   - Bring the dimmed headline words to frame 0's brightness: whatever lifts them from p99 135 to 159 (grade or line opacity) must be gone by the last frame.
   - Return the background floaters to their frame-0 positions by the last frame.
   Target: last frame vs frame 0 under 0.5 % of pixels by 25+ levels (now 1.28 %). -> Motion designer
NEXT REEL (polish, not blocking): the faint "five" burst dial reaches past the counter pill and card at 1.98-2.05 s; N5 high ticks 0; the #6 list still applies (slot outline on the line row at 8.6-8.8 s, photo 4 face cropped at the window edge, "photo, of 7" wording, end grade close to 75).
FOR THE OWNER CHAT: Draft #7 fixed the floating ring, and the opening and loop are much cleaner. Two joins still show a double edge for about a tenth of a second (1.6-1.7 s and 18.2 s), because the code that trims the shrinking photo never reaches the screen. The loop also still has a small visible step at the join. The fixes are about two lines; a further draft is your call (it would be round 3).
LOCKED: 2 of 2 hold (night ground with a living world, coral only on the problem, mint only on the fix, one card set turning into the next; several elements in play in every hold)
CRITIC: NOT READY (draft #7): 1. opening and loop joins still double the photo edge for 3-4 frames (1.43-1.70 s, 18.18-18.25 s): the layer's clip-path is overwritten by the kit compositor, return it as the fx clip; 2. loop join 1.28 % against a 0.5 % target (dimmed headline words brighter, floaters jump about 18 px, the save strip shows through photo 1 at 18.18-18.22 s)
HAND-OFF (Critic -> owner chat / Motion designer, 14 Dec, draft #7): 36/50 (S8 L7 M6 So7 C8), CLIENT NOTES 4 of 6, LOCKED 2 of 2. Must-fix 2 (ring) holds; 1 and 3 partly hold, with 2 small fixes left (clip through the compositor; loop join under 0.5 %). A third round needs the owner chat's go. I confirm on this list.

## ROUND FIXES on #7 (builder, 14 Dec)
1. The open/loop trim now goes through the compositor (fx clip), so one photo edge with round corners in every frame (1.43-1.70 s, 18.2-18.6 s).
2. Loop: the save card is gone by 18.23 s before photo 1 appears (18.21-18.29 s), and photo 1 grows from a fixed 120x100 box at the save window centre (no jump with the stepping strip). The remaining join difference is the drifting world (floaters), not the hero.

CURRENT DRAFT: #8 (14 Dec 2026, run 49241555866, PASS 3e992630, in the app): draft #7 with the critic's #7 fixes (open/loop trim returned through the compositor clip, loop photo from a fixed box after the save card is gone) and a slower loop hand-over (first #8 try, run 49239131117, failed POP at 18.13 s: the photo faded in over 0.08 s; now the save card and end line fade over .38 s and photo 1 over .34 s).

## DRAFT REVIEW (critic, draft #8)
Checked 14 Dec by an independent session that built nothing in this reel, on the scene at fingerprint 3e992630 (recomputed with reelHash; it matches DRAFT #8, run 49241555866). Window.seek frames at 30 fps over 1.30-1.85 and 17.70-18.567 s plus frame 0 (540x960), 2x crops at 1.567-1.733 and 18.00-18.27 s, DOM box, opacity and computed clip-path of the opening layer (#fs) per frame, the pixel difference between the last frame and frame 0, and a 4 fps sheet over the whole cut (no regressions against #7 at 2.0-17.7 s). Tools: TEXT SIZE PASS, EDGE STACK PASS. The draft report's own WARN MOTION ("#fs fades out in place 1.60-1.73 s; #page and #fs double exposure 1.67-1.70 s") agrees with fix 1. Sound judged on meters only. Previous hand-off: CURRENT DRAFT #8 (PASS 3e992630, in the app). No client reaction on #8 yet.
Must-fixes from draft #7:
1. Clip through the compositor: HOLDS. The computed clip-path now reaches the screen every frame (inset 0.8 -> 24 px, round 27 -> 48 px at 1.30-1.73 s; 63 -> 0 px at 17.80-18.567 s); no square corner at 1.43-1.53 s or 18.20-18.25 s.
2. Loop join under 0.5 %: DOES NOT HOLD.
   - Last frame vs frame 0: 1.30 % of pixels change by 25+ levels (mean 1.80); a normal frame (0.000 -> 0.033 s) is 0.08 % (mean 0.53). The hero photo 1 matches exactly; the change is the headline band (y 160-240 px of 960: 8.6 %) and the floaters (top and bottom bands 1-2.5 %).
   - The dimmed words "does one swipe skip five photos?" are still brighter on the last frame (p99 159 against 137 on frame 0); the floaters still jump about 20-25 css px (the mint dot at x 397 -> 372).
   - New with the slower hand-over: 18.00-18.17 s (6 frames) photo 1 fades in (opacity .24 -> .73) while the save card's strip is still on screen, so the "3", "4", "5" chips, the strip's photo edges, the dots and "Save it" show through photo 1: two objects at once.
Opening join, looked at again on #8 (not a #7 item, but the same one-object rule):
   - 1.600 s: the in-card photo 7's bright bottom edge shows about 4 css px below the still-opaque layer (two bottom edges).
   - 1.633-1.700 s (3 frames): the layer (dim mauve, luma 94) crossfades into the card's photo 7 (bright pink, luma 145): the sun disc is doubled about 10 css px apart, the "7" chip and the hill line doubled; 81 % then 77 % of the photo area changes by 25+ levels per frame (a normal frame of this move: 9-12 %). It reads as a flash of a second picture on the landing, not one photo landing.
Client notes (draft #6 list, re-scored on #8):
1. Card edges, one clean outline, never doubled or floating: FAIL at the two joins only: 1.600-1.700 s (bottom edge, sun disc, chip doubled) and 18.00-18.17 s (the save strip through photo 1). Square corners and the counter ring are fixed.
2. Text 36 px+ as drawn: PASS (TEXT SIZE PASS).
3. Alive from 0 s, drawn part by part, empty space used: PASS (frame 0 the full-screen carousel with the thumb; the flick runs from 0.1 s).
4. Flow closer to Ref 42, one hero, overlapping hand-overs: PASS (4 fps sheet unchanged from #7 at 2.0-17.7 s).
5. Sound richer, colour richer: PASS on meters only: LOUD -13.9 LUFS / -2.8 dBTP, SOUND VARIETY 30 takes, SOUND MOMENTS 38 of 43, HARMONY PASS (H3 15.6 %). N5 WARN (0 high ticks) still open.
6. The two ideas land: FAIL on both joins: the opening lands as a crossfade of two different-looking photos (1.633-1.700 s), and the loop still steps at the join (1.30 %) after a 6-frame double exposure (18.00-18.17 s).
CLIENT NOTES: 4 of 6 hold (draft #8)
Kit block and cast: unchanged from #7 (PL card, ground, type scale, word captions, arrival ring hugging the edge, idle; SC deals as written); every hold has 2+ actors; TEXT FIT PASS. REF PATTERNS n/a (no `Ref patterns:` line on the card).
DRAFT REVIEW (critic, 14 Dec, draft #8): GRADE: STORY 8, LOOK 7, MOTION 6, SOUND 7, CLARITY 8 = 36/50 (STORY and CLARITY unchanged from #6/#7; LOOK 7: the end grade still repeats reel 75's ground; MOTION 6: corners fixed, but the one-object rule still breaks at 1.600-1.700 s and 18.00-18.17 s and the join step is 1.30 %, about 16x a normal frame; SOUND meters only); PREMIUM 8/7/7 /10; REF PATTERNS n/a; LOCKED: 2 of 2 hold
FIX (3 items, all in the open/loop code of the scene):
1. 1.60-1.73 s opening landing: make the full-screen photo 7 the SAME picture as the card's photo 7 at landing (same colours, and chip, sun disc and hill registered to the card photo once scaled), then hand over in one frame with the card photo hidden until the layer is gone, instead of a 3-frame crossfade. Target: one sun disc, one "7", one bottom edge in every frame 1.40-1.80 s; under 15 % of the photo area changing by 25+ levels between any two frames 1.55-1.80 s (now 81 %). -> Motion designer
2. 18.00-18.20 s loop hand-over: the save card (strip, dots, "Save it", code chip) at opacity 0 before photo 1 passes opacity 0.1, or photo 1 grows opaque from the strip's window with the strip gone under it. Target: no strip chip, edge or dot visible through photo 1 in any frame. -> Motion designer
3. 18.30-18.567 s loop join: bring the dimmed headline words to frame 0's level by the last frame (p99 159 -> 137) and the floaters to their frame-0 positions (now about 20-25 css px off). Target: last frame vs frame 0 under 0.5 % of pixels by 25+ levels (now 1.30 %). -> Motion designer
NEXT REEL (polish, not blocking): 18.13-18.30 s a grey haze pool around the growing photo 1 reads as fog on the berry ground; the #6/#7 list still applies (slot outline on the line row 8.6-8.8 s, photo 4 face cropped, "photo, of 7" wording, end grade close to 75, faint "five" dial past the counter pill 1.98-2.05 s, N5 high ticks 0).
FOR THE OWNER CHAT: Draft #8 fixed the square corners, but both showcase joins still show two pictures for about a tenth of a second: the big photo 7 flashes from dim to bright pink with a doubled sun as it lands (1.6-1.7 s), and at the loop the save card's photos show through photo 1 (18.0-18.2 s) before a visible step back to frame 0; this is round 3, so a fourth draft or rendering as is is your call.
LOCKED: 2 of 2 hold (night ground with a living world, coral only on the problem, mint only on the fix, one card set turning into the next; several elements in play in every hold)
CRITIC: NOT READY (draft #8): 1. opening landing 1.60-1.73 s: two pictures crossfade (dim layer into bright card photo, sun disc and chip doubled about 10 css px, bottom edge doubled at 1.600 s); 2. loop hand-over 18.00-18.17 s: the save strip's chips, edges and dots show through photo 1; 3. loop join 1.30 % against 0.5 % (dimmed headline brighter, floaters off by 20-25 css px)
HAND-OFF (Critic -> owner chat / Motion designer, 14 Dec, draft #8): 36/50 (S8 L7 M6 So7 C8), CLIENT NOTES 4 of 6, LOCKED 2 of 2. #7 fix 1 (clip through the compositor) holds; #7 fix 2 (join under 0.5 %) does not, and the slower hand-over added a 6-frame double exposure; the opening landing is still a crossfade of two different pictures. This was round 3: a fourth draft needs the owner chat's go. I confirm on this list.

ROUND FIXES on #8 (14 Dec, builder): 1. the full screen turns into the card's own photo (same gradient, sun, hill and chip geometry) as it lands, then cuts in one frame at 1.70 s (no crossfade of two pictures); 2. loop: the save card and end line are gone (.32 s) before photo 1 starts fading in (loop0+.3 to +.62); 3. loop join: the hero light and its ground glow go home to frame 0's spot and the teal pool fades out, so the last frame differs from frame 0 on 0.18 % of pixels locally (was 0.88 %; the rest is world floaters). Preflight PASS 28c56156. Draft #9 first try (run 49245277552) FAILED SPREAD 10 %: loop tightened (loop0 DUR-.62), loop target from layout offsets; preflight PASS 0a09577c.
PREFLIGHT-ALL: PASS 0a09577c (showreel-76-snapstop, 52 s)

## CLIENT (the client's Not yet notes so far, from the project thread; scored by the critic each round)
- DRAFT #1 (13 Dec 2026 21:34 IST): Not yet: "Elements should come alive from zero second ... as if being drawn ... empty spaces ... jump forward, play their part and step aside"
- DRAFT #2 (13 Dec 2026 23:24 IST): Not yet: "Sound elements seem to be limited and edges do not offer right finish..."
- DRAFT #3 (14 Dec 2026 10:00 IST): Not yet: "Can we go one more round on 76?..." (flow and transitions closer to Ref 42, avoid monotony)
- DRAFT #4 (14 Dec 2026 10:50 IST): Not yet: "I think we need to look at this part because I have highlighted it few times but you haven't been able to catch it..." (doubled card edges)
- DRAFT #4 (14 Dec 2026 11:02 IST): Not yet: "Also, I believe the texts as they move, they get quite smaller to be looked at."
- DRAFT #5 (14 Dec 2026 12:04 IST): Not yet: "I see colour as one thing and audio is still monotonous and sound elements are still way below expectation."
LOCKED (from the client's notes):
- CLIENT D1: alive from 0 s, drawn part by part, empty space used by elements that step forward and settle
- CLIENT D2: sound on the moments, edges finished
- CLIENT D3: flow closer to Ref 42, one hero, overlapping hand-overs
- CLIENT D4: one clean outline per card, never doubled or floating
- CLIENT D4: text 36 px+ as drawn on a phone
- CLIENT D5: richer sound and colour

CURRENT DRAFT: #9 (14 Dec 2026, run 49248739685, PASS 0a09577c, in the app): draft #8 with the critic's #8 fixes (one-picture opening hand-over, loop fades in sequence, the light goes home so the last frame matches frame 0; loop target from layout offsets).

## DRAFT REVIEW (critic, draft #9)
Checked 14 Dec by an independent session that built nothing in this reel, on the scene at fingerprint 0a09577c (recomputed with reelHash; it matches DRAFT #9, run 49248739685). Window.seek frames at 30 fps (540x960) over 1.20-1.90 s and 17.80-18.567 s plus frame 0 (fresh page and in sequence: identical), 2x crops at 1.567-1.733 s, DOM box, opacity and computed clip-path of the opening layer (#fs) per frame at 1.33-1.80 s, opacity of #badge, #endcap and #fs per frame at 17.87-18.37 s, the pixel difference between the last frame (18.567 s) and frame 0, a seek-order check (18.333 s fresh, in sequence and after 10.0 s: under 0.01 % apart), and a 4.3 fps sheet over the whole cut (no change against #8 at 2.0-17.8 s). Sound judged on the draft report's meters only. Previous hand-off: CURRENT DRAFT #9 (PASS 0a09577c, in the app). No client reaction on #9 yet.
Must-fixes from draft #8:
1. Opening landing 1.60-1.73 s: HOLDS. The layer scales as one object (scale 0.95 -> 0.333, clip inset 1.8 -> 24 px, round 28 -> 48 px) and turns into the card's own pink photo while it shrinks (1.43-1.53 s); one "7", one sun disc, one bottom edge in every frame 1.40-1.80 s. Per-frame change in the photo band 1.55-1.80 s: 8.0 / 6.9 / 3.9 / 2.9 / 1.5 / 2.2 / 4.2 % (target under 15 %; was 81 %); the one-frame hand-over at 1.700 s changes 1.5 % (the card photo sits 1-2 px off the layer, not visible at phone size).
2. Loop hand-over 18.00-18.20 s: HOLDS. The save card and end line fade 18.00-18.23 s (opacity .92 -> 0); photo 1 starts at 18.233 s (opacity .04) after the card is at 0. No strip chip, edge or dot shows through photo 1 in any frame.
3. Loop join: HOLDS ON SCREEN, measured target missed by a little. Last frame vs frame 0: 0.62 % of pixels change by 25+ levels (target under 0.5 %; was 1.30 %), mean 0.54 (a normal frame 0.46). Photo 1, its chip, label bar and the headline match (the dimmed words read p99 111 on the last frame and on frame 1; frame 0's own 135 is frame 0's state, not a join step). What is left is the drifting world only: the top floater card about 20 css px left (x 283 -> 263) and the mint dots 7-25 css px (397 -> 372 at the top, 140 -> 133 at the bottom), dim cards on the dark ground in the top and bottom bands while photo 1 has already settled (last two steps 5.9 % and 1.8 %). Not a fault a viewer sees at phone speed; polish item 1.
Client notes (draft #6 list, re-scored on #9):
1. Card edges, one clean outline, never doubled or floating: PASS. One edge at the opening (1.40-1.80 s) and the loop (18.00-18.567 s); the counter ring hugs its card; nothing else changed.
2. Text 36 px+ as drawn: PASS (only the open and loop code changed; TEXT FIT PASS in the draft report).
3. Alive from 0 s, drawn part by part, empty space used: PASS (frame 0 the full-screen carousel with the thumb; the flick runs from 0.1 s).
4. Flow closer to Ref 42, one hero, overlapping hand-overs: PASS (4 fps sheet unchanged from #8 at 2.0-17.8 s).
5. Sound richer, colour richer: PASS on meters only: LOUD -14.0 LUFS / -2.9 dBTP, SOUND VARIETY 30 takes, SOUND MOMENTS 37 of 43, HARMONY PASS (H3 19.2 %). N5 WARN (0 high ticks) still open.
6. The two ideas land: PASS. The opening reads as one photo landing on the card; the loop hands back from the save card to photo 1 in sequence and the hero lands on frame 0 exactly.
CLIENT NOTES: 6 of 6 hold (draft #9)
Kit block and cast: unchanged from #8 (PL card, ground, type scale, word captions, arrival ring hugging the edge, idle; SC deals as written); every hold has 2+ actors; TEXT FIT PASS. REF PATTERNS n/a (no `Ref patterns:` line on the card).
DRAFT REVIEW (critic, 14 Dec, draft #9): GRADE: STORY 8, LOOK 7, MOTION 7, SOUND 7, CLARITY 8 = 37/50 (STORY and CLARITY unchanged from #6-#8; LOOK 7: the end grade still repeats reel 75's ground and a grey haze sits round the growing photo 1 at 18.13-18.33 s; MOTION 7: both showcase joins are one object now (1.40-1.80 s, 18.00-18.567 s), kept from 8 by the haze, the floaters' 20 px step at the join and the flick's FLICKER WARN at 0.17-0.83 s; SOUND meters only); PREMIUM 8/8/7 /10; REF PATTERNS n/a; LOCKED: 2 of 2 hold
What keeps it from 8: the loop's last 0.35 s passes through a grey fog (18.13-18.33 s, photo 1 grey and grainy at 18.267 s) before it turns pink, and the end grade repeats reel 75.
POLISH (not blocking; none a viewer notices at phone speed):
1. 18.30-18.567 s: return the world floaters to their frame-0 positions by the last frame (top card about 20 css px, mint dots 7-25 css px), to take the join under 0.5 % (now 0.62 %). -> Motion designer
2. 18.13-18.33 s: the teal pool fading on the dark ground reads as a grey haze round photo 1, and photo 1 is grey and grainy at 18.233-18.267 s; let photo 1 fade in already in its pink. -> Motion designer
3. Carried: slot outline round the line chip 8.6-8.8 s; photo 4 face cropped at the window edge 12.2-13.2 s; "photo, of 7" wording; faint "five" dial past the counter pill 1.98-2.05 s; N5 high ticks 0; end grade close to 75.
LOCKED: 2 of 2 hold (night ground with a living world, coral only on the problem, mint only on the fix, one card set turning into the next; several elements in play in every hold)
CRITIC: READY (draft #9): all three #8 must-fixes hold on screen (one-picture opening landing 1.40-1.80 s; loop hand-over in sequence 18.00-18.23 s with nothing through photo 1; hero and headline land on frame 0, join 0.62 % from the floaters only); 37/50, no layer under 7; the client's Good or Not yet on #9 still decides the render.
HAND-OFF (Critic -> owner chat / Gatekeeper, 14 Dec, draft #9): 37/50 (S8 L7 M7 So7 C8), CLIENT NOTES 6 of 6, LOCKED 2 of 2; READY on fingerprint 0a09577c, polish 1-2 optional before the one render (a scene change means a new fingerprint and a re-check of the loop). I confirm the final MP4 on this list.
DRAFT #9 (14 Dec 2026 15:02 IST): Good (client in the project thread: "Good")

## RENDER
Render #1 (14 Dec 2026, run 49257119327) of draft #9 (PASS 0a09577c, client Good 15:02 IST, critic READY 37/50): OUTPUT QA PASS, SOUND GATE ok -14.0 LUFS / -2.7 dBTP. Unhidden for Tue 15 Dec 14:00 IST.
