# showreel-79-aspect (web; Web reel auto-build run, Wed 16 Dec 20:10 IST; posts Thu 17 Dec 14:00 IST after the client's Good)

The reel card (studio-handover skill):
IDEA: a photo that loads late shoves the button under your thumb; aspect-ratio reserves the image's box before it loads, so nothing moves. One glossy shop card is the hero (Ref 42 grammar: still camera, one hero spot, each owner grows out of the last).
CLIENT'S WORDS: 16 Dec: 40-45/50 every reel; motion as one journey, never "lies flat, does something, goes away"; a told, mature story; storyboard judged before code (design/storyboard-first.md); Ref 42 grammar + richness (illustrated glossy hero, colourful small tiles, warm ground light).
IMPROVEMENTS OVER 78: a fault the viewer felt on their own phone (topic test), the broken result by 0.45 s, a true replay with a ruler and a ghost, the fix shown as a reload into the reserved box (nothing slides), the same tap landing.
STEP: board v1.1 (critic projected 36 -> 41-42), new scene, PREFLIGHT-ALL PASS 2eda714e; critic round 1 on the scene 33/50 NOT READY; draft run 49830320818 stopped at the SCRIPT line format (fixed). HELD at the ~$15 cap, client asked.
NEXT: the client's call: one fix round on the 5 must-fixes, or skip Thu 17.
TRIED AND REJECTED: a "Sponsored" strip under the button as the wrong-tap target (the shoved button's old spot is the photo, so the tap would not land there: critic board round 1).

## SCOUT
SCOUT (16 Dec): topic = image loads late and shoves the button (aspect-ratio), set for the next web reel by the 16 Dec weekly audit (layout-jump winner theme; never built: 65-lazy was loading="lazy").
FACTS: CONFIRMED MDN aspect-ratio (read 16 Dec 2026): "The aspect-ratio CSS property allows you to define the desired width-to-height ratio of an element's box."; for a replaced element like <img>, a given ratio is used until the content loads; Baseline widely available since September 2021.
DO NOT SAY: that aspect-ratio makes a photo load faster; that it fixes every layout shift.
SCOUT: DONE 16 Dec

## SCRIPT
SCRIPT: You tap Add to cart, and the whole page jumps. / A photo loaded late, and it shoved your button down. / The browser never knew how tall that photo was. / So tell it up front: aspect ratio, four by three. / Now the space is saved before it loads, and nothing moves. / Send this to whoever built your shop.
SCRIPT: TIMED 16 Dec 53 words, 22.2 s, 2.39 w/s (on the real voice (voice check run 49822908409, speed .9): 3.28 / 3.28 / 3.18 / 3.74 / 3.80 / 2.20 s (2.7-3.7 w/s), 55 words; voice.at 0.2 / 4.0 / 7.85 / 11.6 / 15.9 / 20.2, DUR 24.5).

## CLIENT
CURRENT DRAFT: #9 (17 Dec 2026, draft run 50014892812, DRAFT: PASS 94ebe52e, in the app ~15:23 IST as app draft #6; studio grade 34/50 posted)
DRAFT #9 (17 Dec 2026): Good (client tapped Good in the app ~15:32 IST, after choosing "Show #9 in the app, stop here" at 15:21 IST; note: flow could be livelier, carry into next reels)
CLIENT NOTES: 0 of 0 hold (draft #9) (no Not yet notes in the app on this reel)

## LOCKED
- the channel theme: a night ground with a living world, coral only on the problem, mint only on the fix.
- several story elements in play at once in every hold (client 13 Dec 13:41).
- text measured as drawn stays 36 px+ at 1080; one outline per card (client 14 Dec).
- Ref 42 grammar: still camera, one hero spot, things grow out of each other; never a slideshow of static cards (client 16 Dec).

PREMIUM: animation 7/10, cleanliness 7/10, premium 7/10 (the builder's own read of the local stills; the critic's read follows on the draft)

## MANDATORY GATE (design/mandatory.md; builder's evidence from the local stills and PREFLIGHT-ALL on 16 Dec)
1. Topic: PASS: weekly audit 16 Dec (layout jumps); not built before; one fix; a real CSS property (MDN)
2. Frame 0: PASS: AUTO SUBJECT FILL: 48% at frame 0; the shop card finished, the thumb mid-descent, hook on at 0.0; the photo snaps in at 0.25 s and the thumb lands on it at 0.45 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; card x 90-450, y 186-674 css; hook y 56-160; tiles x 18-524
4. No overlap: PASS: AUTO OVERLAP: none; TEXT CLEAR (preflight, every 0.25 s)
5. Motion: PASS: snap, wrong tap, zoom sheet, rewind, slow replay with ruler and ghost, window out of the slot line, row flip to CSS, token on an arc, card reload, photo lands, tap lands, take-away
6. Subtitles: PASS: word-by-word pill, key words jumps / late / tall (coral), three / moves (mint)
7. Voice: PASS: AUTO voice fits (24.5 s); 6 timed sentences, 55 words (SCRIPT section)
8. Sound: PASS: one cue per story beat, at most 4 a second; PS score tense -> lift -> resolve; bed .7
9. Payoff: PASS: the same tap lands (Added, cart 1) and the take-away code card, end hold 2.1 s
10. Facts: PASS: MDN aspect-ratio (read 16 Dec 2026)
11. Post data: PASS: captions.json showreel-79-aspect, channel web, postOn 2026-12-17 14:00, hidden true until the client's Good
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: render #1 (run 50027857789, 24.5 s, 1080x1920, draft #9 PASS 94ebe52e, client Good 17 Dec ~15:32 IST): OQA LOUD -13.9 LUFS, true peak -2.5 dBTP; OUTPUT QA: PASS; issue #3863 checks passed; keywords css aspect-ratio / layout shift images in captions.json
14. Cuts: PASS: AUTO FLOW: cuts 0; no cuts; every change grows out of the hero spot
15. Dead runs: PASS: AUTO FLOW: dead runs none; window.HOLDS = the end card only
16. Continuity: PASS: AUTO FLOW: continuity 92% (median step 1.1, 5 declared transitions); one card, one camera
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 130 of 130 animated elements have a cue (100%): ok; kit sound on every beat

## DRAFT REVIEW (critic, round 1, 16 Dec ~21:00 IST, on the scene before any draft; local frame-exact full-size renders)
CLIENT NOTES: 0 of 0 hold (no draft yet)
FIX LIST: 1 MUST 17.6-18.1 second tap misses (tip on the stars, ~45 css above the button): tip on A.btnY at the tap | 2 MUST 14.0-15.2 code-to-card hand-over: window shrinks over the title (text ~10 css), arc dots cross the token, card squashes to scaleY .02: close the window by 13.9, trail under the token, reload as a row flip (never scale text under .6) | 3 MUST premium finish: drop the card's 16 px dark outer rim (reads as a second outline), ground glow contour rings at 6.0 / 15.0 s (one blurred radial + grain) | 4 MUST 7.7-14.0 ~6 s of dark code window, lower frame empty: window top ~520 css so the coral slot line stays visible, a second actor on "how tall" | 5 MUST ~3.4 s key word "jumps" lands on the rewind: real-speed shove 3.35-3.6 or key word on "shoved" | 6 NICE ruler line through its pill; tiles over the take-away code from 20 s; 4 / 3 chip 5 css past the card edge
LOCKED: 3 of 4 hold (text 36 px+ / one outline fails at 14.2-14.6 and on the card rim)
GRADE: STORY 7, LOOK 6, MOTION 6, SOUND 7, CLARITY 7 = 33/50 (critic, scene before draft #1)
CRITIC: NOT READY (scene before draft #1): under 40, held at the cap; the client chooses a fix round or skip.

## DRAFT REVIEW (critic, round 2, 16 Dec, draft #2: run 49889651891 PASS 912f2f54; judged on the local silent film 540x960 at 4 fps + full-size crops; CI MP4 not downloadable here)
CLIENT NOTES: 0 of 0 hold (draft #2; no client reaction yet)
DRAFT REVIEW (critic, 16 Dec): GRADE: STORY 8, LOOK 6, MOTION 6, SOUND 7 (NOT HEARD: provisional, from the cue plan; silent film), CLARITY 7 = 34/50 (true wrong tap into the zoom sheet 0.5-3.5, ruler replay 4.5-7.4, Moved 0 px proof 17.5-20; faults below; vs its card); PREMIUM 6/6/7 /10; REF PATTERNS: none named on the card; LOCKED: 4 of 4 hold
FIX (6 items):
1. 0.25-0.57 #photo grey and see-through as it snaps in (CI MOTION + FLICKER 0.37-0.53, 1.20): full opacity from its first frame, grow by clip/height only -> Motion designer
2. 17.0-17.5 #photo/#drop: a second photo strip sits over the "Kestrel" bar while the photo in #frame lands grey and noisy: drop only inside #frame (clip to the slot), full colour on landing -> Motion designer
3. 7.7-8.3 #win opens empty with a #field mini card drawn inside it; 9-13 s the #field row overlaps the window's bottom edge: #field under #win, row top >= window bottom + 12 css, first code line typed by 8.0 -> Motion designer
4. 14.9-15.3 #card reload: "Add to cart" sits on the #field row (y ~560-600 css): move the row below the card's bottom (<= 712 css) or fade it out for the reload -> Motion designer
5. 5.0-6.0 #rnum ruler chip ("2 px", "12 px") covers the end of #ttl "Trail Runner 2": put the chip on #ruler outside the card's right edge -> Art director
6. 19.2-19.5 #btn label roll spills ("Added ✓" outside #btn, CI TEXT FIT): overflow hidden, label centred; and 3.33-4.0 the key word "jumps" shows white during the rewind (CI FLICKER 3.33-3.40): make it coral and on the shove, rewind after -> Motion designer
CRITIC: NOT READY (draft #2): 34/50 under 40; LOOK and MOTION under 7.
HAND-OFF (critic, 16 Dec): draft #2 graded 34/50 NOT READY, 6 fixes booked to Motion designer (5) and Art director (1); sound not heard; nothing committed.

## DRAFT REVIEW (critic, round 2, 16 Dec, draft #3: run 49897928753 PASS 85618dd5; judged on the local silent film 540x960 at 4 fps + full-size 2x seeks at 0.3-0.6, 1.5-3.4, 5.2-5.8, 7.8-8.3, 10.9-11.3, 14.9-15.3, 17.1-17.5, 19.2-19.5, 21.5, 23.5 s; CI MP4 not downloadable here)
CLIENT NOTES: 0 of 0 hold (draft #3; no client reaction yet)
ROUND-1 FIXES: 2 (#drop strip) LANDED, 4 (button off the #field row) LANDED, 5 (ruler chip outside the card) LANDED, 6a ("Added ✓" centred) LANDED; 1 PARTLY (photo opaque now, but a flat sand band at 0.40 then the whole illustration pops in at ~0.45; CI FLICKER 0.37-0.53 still), 3 PARTLY (code typed by 8.0, but the #field row top ~630 css still sits under the window bottom ~690 css 7.8-11.1 s), 6b PARTLY ("jumps" coral now, still lands ~3.5 s on the rewind, CI FLICKER 3.33-3.40 still)
DRAFT REVIEW (critic, 16 Dec): GRADE: STORY 8, LOOK 7, MOTION 6, SOUND 7 (NOT HEARD: provisional, silent film), CLARITY 7 = 35/50 (wrong tap 0.45, ruler replay 4.5-7.4, 4 / 3 lands 15.0, same tap "Added ✓" 17.5-19.5 tell the story; faults below; vs its card); PREMIUM 6/7/7 /10; REF PATTERNS: none named on the card; KIT PL ground, grade, word captions on screen; LOCKED: 2 of 4 hold ("several elements in every hold" fails 1.25-3.6; "text 36 px+" fails mid-flip 10.9-11.3)
FIX (4 items):
1. 1.25-3.6 s the zoom sheet holds 2.3 s with only a gleam moving (still gap over 1.5 s, one actor), and the key word "jumps" lands ~3.5 s as the sheet leaves: close the sheet by 2.4 s, use 2.4-3.6 for a real-speed shove (button drops ~45 css under the touch dot) so "jumps" lands on the drop in coral, then rewind; removes the dim pulse at 3.33-3.40 -> Motion designer
2. 10.9-11.3 s the row flip squashes code text to ~0.2 height (".product img {", "aspect-ratio" unreadable for 3+ frames): never scale text under .6 (rows swap by clip or crossfade) -> Motion designer
3. 7.7-15.0 s the dimmed card behind the window reads grainy, its text eroded (noise over brightness .7): dim by brightness/blur only, no grain on text; window 8.0-11.0 is ~60% empty below one code line: fit the window to its lines (~150 css) and drop the #field row to top >= window bottom + 12 css or fade it -> Art director (card), Motion designer (build)
4. 0.37-0.53 s photo arrives as a flat sand band then the illustration pops in one frame (CI FLICKER 0.37-0.53, 1.20): reveal the illustration with the band (clip grow over 4-5 frames, no content swap), and smooth the zoom-sheet entrance at 1.20 -> Motion designer
CRITIC: NOT READY (draft #3): 35/50 under 40; MOTION under 7; LOCKED 2 of 4.
HAND-OFF (critic, 16 Dec): draft #3 graded 35/50 NOT READY (round 2 of 2), 4 fixes (Motion designer 4, Art director 1 shared); sound not heard; a further round needs the owner chat's go; nothing committed.

## DRAFT REVIEW (critic, round 3, 17 Dec, draft #4: run 49980371944 on claude/web-79-round3; judged on the local silent film 540x960 at 4 fps + 10 fps motion diff + full-size 2x seeks at 0.33-0.53 (every frame), 1.2-3.8, 7.8, 8.2, 9.5, 10.8-11.3 (every frame), 13.0, 14.5-15.1, 16.8-17.2, 19.3-20.0, 22.0 s; CI MP4 not downloadable here; no builder hand-off line for draft #4 in this file, only PREFLIGHT-ALL 1b4a2f4c)
CLIENT NOTES: 0 of 0 hold (draft #4; no client reaction in CLIENT yet)
ROUND-2 FIXES: 4 (photo pop) LANDED: the photo opens from its middle with the illustration in every frame 0.37-0.53, zoom-sheet entrance at 1.20 smooth; 2 (code squash) LANDED for the code: rows crossfade at full height 10.93-11.13, but the "height: ?" pill and dashed box squash to ~0.25 height at 10.87 (1-2 frames); 1 (zoom hold) PARTLY: sheet 1.2-2.6 s (1.4 s, was 2.3), "jumps" coral at 3.57 on a card jolt, but the jolt is ~10 css (asked ~45 css), so it reads as a nudge, not a jump; 3 (grainy card + empty window) PARTLY: window fitted to its lines, bottom ~635 css, field row ~10 css under it, no blur; the stepped-back card still carries a hatch grain over its glass and text 8.0-14.6 s (absent at 7.8 undimmed)
DRAFT REVIEW (critic, 17 Dec): GRADE: STORY 8, LOOK 7, MOTION 7, SOUND 7 (NOT HEARD: provisional, silent film), CLARITY 8 = 37/50 (wrong tap 0.45, ruler 0 -> 252 px 4.5-7.4, fitted code window 8-13, 4 / 3 arc 14.5, reload into the 4:3 box 15-17, Moved 0 px + Added 19.3; no still gap >= 0.8 s at 10 fps; vs its card); PREMIUM 7/7/7 /10; REF PATTERNS: none named on the card; KIT PL ground, grade, word captions on screen; PB open @0, deal (take-away 20.0) on screen; LOCKED: 3 of 4 hold ("text 36 px+" fails 10.87 s on the squashed "height: ?" pill)
What keeps it from 40: LOOK and MOTION at 7 (dirty stepped-back card; the "jumps" beat is a nudge), and sound not yet heard.
FIX (3 items):
1. 3.50-3.75 s the "jumps" jolt is ~10 css: drop the button ~40-45 css under where the tap landed (whole card shoves, then the rewind), so the word lands on a visible jump -> Motion designer
2. 8.0-14.6 s stepped-back card shows a hatch grain over glass and text: dim by brightness only, grain off while stepped back (keep the locked navy glass as at 7.8) -> Art director (card), Motion designer (build)
3. 10.83-10.90 s the "height: ?" pill and dashed box squash to ~0.25 height: fade them out at full height like the code rows (never scale text under .6) -> Motion designer
CRITIC: NOT READY (draft #4): 37/50 under 40; all four round-2 fixes in or partly in; LOCKED 3 of 4.
HAND-OFF (critic, 17 Dec): draft #4 graded 37/50 NOT READY (round 3), 3 fixes (Motion designer 3, Art director 1 shared); sound not heard; nothing committed.

## DRAFT REVIEW (critic, round 4, 17 Dec, draft #5: run 49985498894 on claude/web-79-round3b; judged on the local silent film 540x960 at 4 fps + 10 fps motion diff + 15 fps full-size strip 14.0-14.6, and full-size 2x seeks of the scene at 2.5-3.85 (every 0.05), 7.0, 7.8, 8.5, 9.5, 10.2-10.97 (every frame), 12.0, 12.5, 14.0-15.4 s; CI MP4 not downloadable here; no builder hand-off line for draft #5 in this file, only PREFLIGHT-ALL 39bea974; first voice line now "You tap Add to cart, and the whole page jumps.")
CLIENT NOTES: 0 of 0 hold (draft #5; no client reaction in CLIENT yet)
ROUND-3 FIXES: 2 (grain on the stepped-back card) LANDED: #cdim overlay .42, card filter none, clean navy glass and text 7.8-12.5 s, no hatch; 3 ("height: ?" squash) LANDED: pill and dashed box fade 1 -> 0 at full height 10.22-10.37 s (pill 154x50-52 css every frame); 1 ("jumps" drop) PARTLY: the whole card now drops 25 css (top 183 -> 208) at 3.05-3.10 s with a bounce to 174 and the rewind, word "jumps." coral on it; reads as a jolt, still short of the ~40-45 css asked
DRAFT REVIEW (critic, 17 Dec): GRADE: STORY 8, LOOK 8, MOTION 7, SOUND 7 (NOT HEARD: provisional, silent film), CLARITY 8 = 38/50 (wrong tap 0.45, zoom sheet 1.2-2.4, jolt 3.1, ruler 0 -> 252 px 4.5-7.4, clean dimmed card + fitted code window 7.8-13.3, 4 / 3 arc 13.6-14.3, reload into the 4:3 box, Moved 0 px + Added 18.7-19.3, take-away 19.5; calmest run 10.8-12.3 s (~1.3 s, under 1.5); vs its card); PREMIUM 7/8/7 /10; REF PATTERNS: none named on the card; KIT PL ground, grade, word captions on screen; PB open @0, deal (take-away) on screen; LOCKED: 3 of 4 hold ("text 36 px+" fails 14.33-14.47 s on the reload fold)
What keeps it from 40: MOTION at 7 (the reload fold squashes text, the jolt is 25 css) and sound not yet heard.
FIX (2 items):
1. 14.33-14.47 s (film time) the reload fold tips the card flat: "Add to cart" and "Kestrel" squash to ~0.15 height for 2 frames (also in draft #4, missed by me in round 3): reload at full height (rows flip or crossfade into the dashed 4:3 box, never scale text under .6) -> Motion designer
2. 3.05-3.15 s the jolt drops the card 25 css: deepen to ~40 css (top 183 -> ~223) keeping the bounce and rewind -> Motion designer
CRITIC: NOT READY (draft #5): 38/50 under 40; round-3 notes 2 and 3 landed, 1 partly; LOCKED 3 of 4.
HAND-OFF (critic, 17 Dec): draft #5 graded 38/50 NOT READY (round 4), 2 fixes (Motion designer 2); sound not heard; nothing committed.

## DRAFT REVIEW (critic, round 5, 17 Dec, draft #6: run 49987822607 on claude/web-79-round4; judged on the local silent film /mnt/project-files/aspect-reel/draft6/79-draft6-silent-local.mp4 at 2 and 30 fps + Playwright 2x seeks of the scene every 1/30 s through 2.9-3.5 and 14.0-14.9 s; no builder hand-off line for draft #6 in this file, only PREFLIGHT-ALL 1a24fc20 and handoff-log 17 Dec ~11:30)
CLIENT NOTES: 0 of 0 hold (draft #6; no client reaction in CLIENT yet)
ROUND-4 FIXES: 2 (jolt) LANDED: card top 183 -> 224 css at 3.10 s (41 css), bounce to 168 at 3.27, rewind after; "jumps." coral in the pill on the drop, card bottom ~12 css clear of the pill. 1 (reload fold) PARTLY: worst frame 14.37 s "Add to cart" cap height ~0.42 of rest (was ~0.15), 14.33 s "Kestrel" ~0.6; one frame still under the .6 asked. New find on the same beat: the #info block (Trail Runner 2, price, stars) is hidden 14.23-14.60 and pops back whole in one frame at 14.63 s (visibility toggle, no fade).
DRAFT REVIEW (critic, 17 Dec): GRADE: STORY 8, LOOK 8, MOTION 7, SOUND 7 (NOT HEARD: provisional, silent film), CLARITY 8 = 38/50 (vs its card: wrong tap 0.45, zoom sheet 1.2-2.4, jump 3.1 now 41 css, ruler 0 -> 252 px 4.5-7.4, fitted code window 7.8-13.3, 4 / 3 arc, reload into the 4:3 box 14.2-14.6, Moved 0 px + Added 18.7-19.3, take-away 19.5; weakest: MOTION 14.37-14.63, fold dip + info pop); PREMIUM 7/8/7 /10; REF PATTERNS: none named on the card; KIT PL ground, grade, word captions on screen; PB open @0, deal on screen; LOCKED: 3 of 4 hold ("text 36 px+" fails 1 frame at 14.37 s: "Add to cart" 28 css drawn at ~0.42 height)
MARKET: NOT MADE: no outside frames reachable here (dribbble.com refused by this session's network; M1-M4 frames from the 17 Dec study are not saved in the repo or /mnt/project-files). Under design/critic.md "Market cap" this grade counts for nothing until review/web/showreel-79-aspect.market-5.jpg exists; the card score above is the ceiling, not the grade.
FIX (2 items):
1. 14.33-14.63 s: cap the fold at ~40 deg (text stays >= .75 height in every frame) and fade #info in over ~0.2 s (14.55-14.75) instead of the one-frame pop at 14.63 -> Motion designer
2. Market strip: save 2+ frames each of M1-M4 (hero moment and an arrival) under review/market/ so a critic session can build the strip; then re-run the cap on this draft -> owner chat / 09:41 audit
CRITIC: NOT READY (draft #6): 38/50 under 40 and no market strip; round-4 note 2 landed, note 1 partly; LOCKED 3 of 4.
HAND-OFF (critic, 17 Dec): draft #6 graded 38/50 NOT READY (round 5), 2 fixes (Motion designer 1, owner chat 1); sound not heard; market cap could not be run (no outside frames here); nothing committed.
PREFLIGHT-ALL: PASS 94ebe52e (showreel-79-aspect, 117 s)

## DRAFT REVIEW (critic, round 7, 17 Dec, draft #9: run 50014892812 PASS 94ebe52e; judged on the 25 full-size frames rebuilt from the Draft log, record review/web/showreel-79-aspect.fullsize-run50014892812.json)
CLIENT NOTES: 0 of 0 hold (draft #9; no Not yet notes on this reel)
DRAFT REVIEW (critic, 17 Dec): 34/50 NOT READY. Fixed since round 6: chips off the photo edges, one tile row with one job per act, smooth ground. Still open: dimmed Add to cart reads mauve-brown and the code window tan 8-14 s; tiles tuck under the window bottom and the pill during the 5.8-6.2 s and 14.4 s shoves; 14.2-14.8 s rays, ~8 deg tilt with an empty body, 4/3 chip fades and returns; bracket stub at 5 s; arrow through "Runner"; two grey reflection bars; end card tilted; underline not exactly on "4 / 3"; no market strip (review/market/ missing).
CRITIC: NOT READY (draft #9): 34/50 under 40. Client chose "Show #9 in the app, stop here" (17 Dec 15:21 IST) and tapped Good (~15:32 IST): rendered as is on the client's call.
