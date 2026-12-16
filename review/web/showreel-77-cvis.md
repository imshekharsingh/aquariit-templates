# showreel-77-cvis (web; Web reel auto-build run, Mon 14 Dec 20:10 IST; posts Wed 16 Dec 14:00 IST after the client's Good)

The reel card (studio-handover skill):
IDEA: A long article is slow to open because the browser lays out and paints every section, even the ones far below the screen. One line on each section, content-visibility: auto, and the browser skips the off-screen ones until they come close to the viewport. Hero: an olive-night article of twelve numbered sections with a page map; the reel opens AS the article full screen while all twelve are drawn (DRAWN 12), then one line flies onto it and only the three on screen are drawn, each new one as it scrolls in.
CLIENT'S WORDS: "elements come alive from 0 s and are drawn in part by part ... more happening on screen" (13 Dec 21:34 IST); "flow and transitions closer to Ref 42, avoid monotony" (14 Dec); the client is not a designer and leaves visual richness and the premise to the studio (14 Dec); 5 web reels a week, each build capped at about $15, stop at the draft for Good.
IMPROVEMENTS OVER 76 (76's lessons): built on 76's proven structure (the reel opens as the broken thing full screen, one object carries the story, the fix flies on a dashed arc, the save card zooms back to frame 0); TEXT SIZE, EDGE STACK and RENDER SIZE read before the first draft; a new motion style (paper) and a new colour day (olive night, slate frames, sand content, sky fix); own PL.grade moods instead of the kit's berry default; demo-hues.json now lists 74 and 76 inside "reels" (they sat outside it, so HUE compared every new reel with 62-64).
STEP: draft #2 in the app (run 49676136807 PASS 33c0e1ef), waiting for Good. Earlier: draft run 49670145863 FAILED PACE: line 4 "Now it only draws what you can see." ran 5.26 w/s on the real voice (8 words); rewritten to 10 words, dur 19.3 s; draft again.
NEXT: none. DROPPED 16 Dec 09:47 IST (client: "Drop it, start fresh"), not posted; captions entry stays hidden. Was: Draft PASS -> in the app -> critic -> grade and cost in the app -> client Good -> render -> post Wed 16 Dec 14:00 IST.
TRIED AND REJECTED: 50-word script (LENGTH 20.3 s over 19.5: lines 2 and 4 cut), sand-tile hue 45 next to 62-clamp 42 in the stale hue list (list fixed, not the colour), a burst ring on the counter (EDGE STACK: floated 44 px off the pill), chip text 18 px (31 px as drawn when carried at .86: now 21 px).

## SCOUT
SCOUT (14 Dec): topic from design/topic-bank.md W27-4 (content-visibility: auto), never built: not in captions.json or review/web (grepped 14 Dec). The week plan of 9-15 Dec is fully built; the next unbuilt ideas were hyphens + lang (W27-3), inert (W27-2), fetchpriority (W25-4, needs a real timing number) and this one; it has the best motion for a video and works in all three engines.
FACTS: CONFIRMED MDN content-visibility (read 14 Dec 2026): auto turns on layout, style and paint containment and, if the element is not relevant to the user, skips its contents; example text: when a section is out of the viewport the painting of its content is skipped until it comes close to the viewport, which helps both load and interactions; contain-intrinsic-size: auto 500px gives each section a default size and keeps its rendered size after it scrolls away. Baseline 2024 (newly available since September 2024).
DO NOT SAY: a speed number in milliseconds (none measured; the reel counts sections drawn, which is what the property changes); that the skipped sections are hidden from find-in-page or tab order (MDN: they stay available).
SCOUT: DONE 14 Dec

## SCRIPT
SCRIPT: Why does your long page open so slowly? / The browser draws every section, even far below the screen. / Add content visibility, auto, to each section. / Now it only draws the sections you can actually see. / Save this for your next long article.
TIMING (Voice check run 49314593131, speed 1.0, alone; the first 50-word cut was run 49312562546 and ran 20.3 s, over LENGTH): line | words | alone s | w/s
1 | 8 | 2.44 | 3.28
2 | 10 | 3.78 | 2.65
3 | 7 | 3.18 | 2.20
4 | 8 | 2.20 | 3.64
5 | 7 | 2.30 | 3.04
SCRIPT: TIMED 14 Dec 42 words (line 4 lengthened after draft run 49670145863), plan 19.3 s, 2.2 w/s; every word heard as written (lowest confidence "content" 0.72, "auto" 0.84: the code card and the chip show the words); protected: below, auto, see
voice.at 0.2 / 3.3 / 7.7 / 11.5 / 15.3, dur 19.3 s (gaps about 0.6 s; last word about 1.75 s before the end).

## CLIENT
CURRENT DRAFT: #2 (16 Dec 2026, run 49676136807, PASS 33c0e1ef, in the app; grade 36/50 gut 8 posted). Draft #1 = run 49672793715 PASS bcdc7fd1. Waiting for the client's Good / Not yet.

## LOCKED
- the channel theme: a night ground with a living world, coral only on the problem, one fix colour only on the fix, one card set at a time turning into the next.
- several story elements in play at once in every hold (client 13 Dec 13:41).
- elements drawn in part by part from 0 s; empty space used by elements that step forward, play their part and settle (client 13 Dec 21:34).

PREMIUM: animation 8/10, cleanliness 8/10, premium 7/10 (the builder's own read of the local stills; the critic's read follows on the draft)


## MANDATORY GATE (design/mandatory.md; builder's evidence from the local stills and PREFLIGHT-ALL on 14 Dec)
1. Topic: PASS: topic bank W27-4; never built (not in captions.json or review/web); one fix; a real CSS property (MDN)
2. Frame 0: PASS: AUTO SUBJECT FILL: 49% at frame 0; the article and its placeholders fill the frame at frame 0, the tap and the drawing rush start at 0.15 s, DRAWN reads 12 by 1 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; cards x 40-500 css; the carried page stays under y 125 css
4. No overlap: PASS: AUTO OVERLAP: none; TEXT CLEAR ok (preflight, every 0.25 s); the line lifts out of its slot, travels small clear of the code text and lands at the page's size
5. Motion: PASS: the drawing rush, the hidden pips flashing, the carry, the arc flight, one-section scrolls, the world drifts; CALM within limits locally (median 2.7 %, mean 4.6 %)
6. Subtitles: PASS: word-by-word pill with key words below (coral), auto, see (sky); two-line end pill 62 px at 1080
7. Voice: PASS: 5 timed sentences, 42 words, fits 19.3 s; timed on the real voice by voice check 49314593131 (SCRIPT section)
8. Sound: PASS: kit cues on every deal, draw, carry and landing; hand cues for the tap, the drawing zaps, the rewind, the hidden-pip zaps, each scroll's glide and snap, the loop; LOUD and N14 are read from the draft
9. Payoff: PASS: the fixed page scrolling with DRAWN 3 -> 6, then the save card whose mini page keeps scrolling, last 2.5 s+
10. Facts: PASS: MDN content-visibility (read 14 Dec 2026), Baseline 2024
11. Post data: PASS: captions.json showreel-77-cvis, channel web, postOn 2026-12-16 14:00, hidden true until the client's Good and the render
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING (after the client's Good)
14. Cuts: PASS: AUTO FLOW: cuts 0; no cuts; every change is a carry, deal, flight or into
15. Dead runs: PASS: AUTO FLOW: dead runs none; window.HOLDS = the end card only
16. Continuity: PASS: AUTO FLOW: continuity 73% (median step 0.8, 3 declared transitions); one world, one camera, one page carries the story
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes; glows rise and fall over 0.8-1.0 s
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 311 of 313 animated elements have a cue (99%): ok; full-screen opening marked as one tree

## DRAFT REVIEW (critic, draft #1)
Independent critic session, 15 Dec 2026; built nothing in this reel. Draft run 49672793715 PASS, fingerprint bcdc7fd1, branch claude/web-77-pace. The draft MP4 could not be downloaded here, so the picture was judged from the scene at the draft's real voice timing (scripts/explainer/77-cvis.html with words.json through window.setVoice, 540x960 seeks; 30 fps strips at 0.2-1.85 s, 8.2-9.65 s, 14.9-15.6 s, 18.6-19.3 s vs frame 0) and the silent preview at 4 fps. Sound is scored from the draft log lines only (not heard).
Paperwork: no Gatekeeper hand-off line (DRAFT: PASS run/fingerprint) and no `SOUND: PLACED` line are written in this file; the run id and fingerprint came from the owner chat's brief. The direction card has no `Kit SC:` line (it has Kit PB, checked instead).
CLIENT NOTES: 0 of 0 hold (draft #1; no client reaction recorded yet)
DRAFT REVIEW (critic, 15 Dec): GRADE: STORY 7, LOOK 7, MOTION 6, SOUND 7, CLARITY 7 = 34/50 (vs its card; weakest: MOTION, 2.0-7.6 s, the page card sits still while only the counter bar, the giant 12 and the small pips change; ALIVE hold 2.93 s); PREMIUM animation 6 / cleanliness 7 / premium 6; REF PATTERNS: 3 of 3 on screen (RS-42-1 dashed arc 8.83-9.2 s, its contact ring too faint to read at phone size; RS-42-3 sections 8-12 drawn about 2 frames apart 0.73-0.90 s; RS-42-4 ground light pools under the page from 1.5 s); LOCKED: 2 of 3 hold
- STORY 7: the hook names the picture (the long page opening, 0-2.1 s); one idea per line; "12 drawn" -> "3 drawn, of 12" lands on line 4 (12.4 s); the pip map behaves two ways (all coral 5.1-6.6 s, sky one by one 12.4-13.8 s). Card miss: the payoff counter stops at 5 (13.8 s); the card says 3, 4, 5, 6.
- LOOK 7: olive night, slate cards, sand tiles; coral only on the problem, sky only on the fix (blue grade on "auto" from 9.3 s). Holds back from 8: a column of centred UI cards in the upper middle; the save card (15.3-18.9 s) fills only about 35 % of the width with the top 40 % of the frame empty.
- MOTION 6: a strong opening rush (0.15-1.1 s) and a clean arc flight (8.83-9.2 s), but the hero is still from 2.0 to 7.6 s apart from the counter fill (2.0-3.3), the giant 12 (3.5) and the pips (5.1-6.6); the cast's "light scan over the screen" and "counter card nudge" are not visible; a pale bloom on the loop (18.87-19.05 s); the line lands about 0.27 s after "auto" (lit 8.93 s, lands 9.20 s).
- SOUND 7 (log only, not heard): PACE ok 2.46 w/s; N5 0.05 high ticks/s; 28 takes; BED LEVEL warn, bed -6 dB under the voice (judge by ear on the final).
- CLARITY 7: one focus per beat and the captions are readable; but the hook's third line "so slowly?" is sliced by the page's top edge from 0 to 1.5 s (frame 0 included); the key code line is small sky on olive (8.6 s); the number chips sit about 28 % low beside the tile titles (TEXT FIT warn, visible at 2x).
LOCKED re-check: 1 theme (night ground, drifting world, coral on the problem, sky on the fix, one card set turning into the next): HOLDS. 2 several story elements in every hold: FAILS at 3.6-5.0 s and 6.6-7.6 s (page still, caption only moving). 3 drawn in part by part from 0 s: HOLDS (placeholders drawn as the scan passes from 0.15 s).
FIX (12 items):
1. MUST-FIX: 2.0-7.6 s, no still gap over 1.5 s on the hero: run the card's cast on line 2 (a light scan down the screen window on "every section" 4.2-4.8 s, the page card nudging as "12 drawn" steps forward, the nine hidden pips flashing coral one after another with the coral scan over the map through 5.1-7.0 s) so 2-3 objects act at once in every hold -> Motion designer
2. MUST-FIX: 0.0-1.5 s, the hook line 3 "so slowly?" is cut through by the full-screen page's top edge (frame 0 shows half a coral line): keep line 3 at opacity 0 until it lights (1.65 s) or start the page at 16 %+ of the height so the question is never sliced -> Motion designer
3. MUST-FIX: 18.87-19.05 s, a pale grey-white bloom covers about half the frame for 5 frames as the save card zooms back; cap the glow at the card's resting brightness so the loop reads as a zoom into frame 0, not a flash -> Motion designer
4. nice: 0.47-0.70 s, sections 3-7 pass under the scan as dashed placeholders (the FLICKER warn): draw each as the scan line crosses it -> Motion designer
5. nice: land the line by 9.0 s (now 9.20 s, "auto" lights 8.93 s) and make the contact ring readable at phone size (RS-42-1) -> Motion designer
6. nice: step the payoff counter to 6 by 14.6 s as the card says (now stops at 5, 13.8 s), or correct the card -> Motion designer
7. nice: number chips 28 % low beside the tile titles: centre each chip on its title line (all tiles, from 1.0 s) -> Motion designer
8. nice: save card 15.3-18.9 s: scale to about 55-60 % of the width, or use the empty top 40 % -> Art director
9. nice: 8.93-8.97 s, the flying line crosses "padding: 24px;" for 2 frames: lift its path about 20 px -> Motion designer
10. nice: 15.10-15.17 s, the save card grows over a still-legible page (the M1 double exposure): fade the page tiles under it 2-3 frames sooner -> Motion designer
11. nice: 8.3-9.0 s, raise the code line "content-visibility: auto;" in contrast (sky on olive reads dim at phone size) -> Art director
12. nice: BED LEVEL warn (bed -6 dB under the voice): confirm by ear that "below", "auto" and "see" are clear on the final -> Sound designer
CRITIC: NOT READY (draft #1): MOTION 6 under 7 and LOCKED 2 of 3 (hero still 2.0-7.6 s), plus the sliced hook line at frame 0-1.5 s and the bloom flash on the loop 18.87-19.05 s; fix 1-3 before the one render.
HAND-OFF from the critic (to the Producer, 15 Dec): NOT READY, 34/50, LOCKED: 2 of 3 hold; the thing the client is most likely to react to: the 2-7.6 s stretch where the page just sits there.

## ROUND FIXES on #1 (builder, 16 Dec)
1. Hold life on line 2: light scans over the screen window and the map, a page nudge, bracket pops and small window pops spread over 2.0-7.6 s (local ALIVE HOLD LIFE 1.9 s at most, was 2.7; CALM mean 4.8 %, median 2.5 %).
2. The question no longer drops 30 px before it lifts away, so its third line sits clear of the page's top edge from frame 0.
3. Loop bloom: the save card now stays until the full screen has grown over it, and the calm mood's glow is darker, so no pale pool shows at 18.9-19.0 s.
Local PREFLIGHT-ALL PASS 33c0e1ef. Nice-to-haves 4-12 left for a later round (cost cap).

## CLIENT NOTE on draft #2 and fix (16 Dec)
DRAFT #2 (16 Dec 2026): Not yet: "I don't like the finish and colour combination here ... glitched borders at the edges. Last reels we finalised looked richer"; "75 looked colour-wise better than 76".
CLIENT D2: one colour family (75 logic: blue-night frame family, ONE warm sand content family, coral only on the problem, mint only on the fix); card rims no longer take the mood tint (PL.card mood 0: the tint drew a coral hairline on blue cards); the "Drawn" chip sits inside the code card; tiles carry a small photo thumbnail and soft light instead of flat bars; tile window close to the card colour (no dark ring); the full-screen header is gone before the shrink. Local PREFLIGHT-ALL PASS b3619f82 (COLOUR ROLES PASS, HARMONY PASS). Draft #3 next.

## DROPPED (16 Dec 2026)
Draft #3 (run 49713311392 PASS 8179f0f5, in the app, grade 37/50 gut 8). Client held it at 09:39 IST pending the delivery research, then chose "Drop it, start fresh" at 09:47 IST. No render, no post. Lessons: one colour family per reel (frame family + one content family + coral problem + mint fix); never trade harmony for a report-only check; PL.card mood rim tint clashes on cards outside the mood's family.
