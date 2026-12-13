# showreel-76-snapstop (web; Web reel auto-build run, Sun 13 Dec 20:10 IST; posts Tue 15 Dec 14:00 IST after the client's Good)

The reel card (studio-handover skill):
IDEA: A carousel with scroll snap still lets one fast flick pass over its snap points, so a swipe flies from photo 1 to photo 7. One line on each photo, scroll-snap-stop: always, and the scroll container must stop at the next one. Hero: a berry-night shop carousel of seven numbered photos; a flick flies 1 -> 7 while the SKIPPED counter ticks to 5 and the dots light in turn; the carousel becomes its CSS card and the line travels into its slot while the "Skipped: 5" chip waits and turns "Skipped: 0"; the card becomes the same carousel stepping one photo per flick; the save card keeps a mini strip stepping.
CLIENT'S WORDS: "With each passing reel we should have some kind of improvement ... not monotonous but one theme for this channel"; "more than one elements in play ... adds value"; "bring the usage down ... do not compromise on the quality" (13 Dec); 19:12 IST: 5 web reels a week, each build capped at about $15, stop at the draft for Good.
IMPROVEMENTS OVER 75 (75's lessons, design/gold.md "Reel 75 lessons"): card gaps set at 20 px+ at rest before the first draft (page/counter 20, page2/tog2 20); SPREAD and CALM read locally before the first draft (SPREAD 7-9 %, CALM mean 4.4 %); cause and reaction counted on screen (dots light as each photo passes, the counter ticks per skipped photo); a new motion style (glide) and a new ground hue (berry, 335).
STEP: local PREFLIGHT-ALL PASS 2ebdbe13; Draft #1 next.
NEXT: Draft PASS -> in the app -> critic -> grade and cost in the app -> client Good -> render -> post Tue 15 Dec 14:00 IST.
TRIED AND REJECTED: peach/amber photos (OQA HUE 0 deg from 51-fieldsize), apricot code card (same hue family), counter card dealt on line 2 (SPREAD 14 % empty), world speed 1.2-3 and bobbing cards (CALM median 4.4 %), a bright strip vanishing on the become (OQA POP 6.93 s: the photos now dim during the selection).

## SCOUT
SCOUT (13 Dec): topic from design/topic-bank.md W25-5 (scroll-snap-stop: always), never built: not in captions.json or review/web (grepped 13 Dec; showreel-33-carousel was scroll-snap-type, the snapping itself; this is the follow-up, a fast flick passing the snaps). The week plan of 9-15 Dec has no unbuilt web row left (Tue 15 prefers-reduced-motion was built as 75).
FACTS: CONFIRMED MDN scroll-snap-stop (mdn/content source, read 13 Dec 2026): defines whether the scroll container is allowed to "pass over" possible snap positions; normal: it may pass over; always: it must not pass over a possible snap position and must snap to the first of this element's snap positions. Support (browser-compat-data css.properties.scroll-snap-stop, read 13 Dec 2026): Chrome 75, Firefox 103, Safari 15 (mobile versions mirror).
DO NOT SAY: that every carousel skips (only a fast flick on a snapping container with normal may pass over); that the line replaces scroll-snap-type / scroll-snap-align (the code card keeps align and the caption says the container snaps).
SCOUT: DONE 13 Dec

## SCRIPT
SCRIPT: Why does one swipe skip five photos? / It snaps, but one fast flick flies right past them. / Add scroll snap stop, always, to each photo. / Now each flick stops on the next one. / Save this for your next product gallery.
TIMING (Voice check run 49123116092, speed 1.0, alone): line | words | alone s | w/s
1 | 7 | 2.32 | 3.02
2 | 10 | 3.28 | 3.05
3 | 8 | 2.80 | 2.86
4 | 8 | 2.30 | 3.48
5 | 7 | 2.40 | 2.92
SCRIPT: TIMED 13 Dec 40 words, plan 18.6 s, 2.2 w/s; every word heard as written (lowest confidence "scroll" 0.65, "always" 0.72; the code card shows the words); protected: flies, always, next
voice.at 0.2 / 3.1 / 7.0 / 10.6 / 14.0 (pauses about 0.6-1.2 s), dur 18.6 s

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
13. After the render: pending (after the client's Good)
14. Cuts: PASS: AUTO FLOW: cuts 0; no cuts; every change is a become, travel or into
15. Dead runs: PASS: AUTO FLOW: dead runs none; window.HOLDS = the end card only
16. Continuity: PASS: AUTO FLOW: continuity 86% (median step 1.5, 5 declared transitions); one world, one camera, sets turn into each other
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes; glows rise and fall over 0.8-1.0 s
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 170 of 172 animated elements have a cue (99%): ok; every planner cue has a sound (PB.cues -> KM.cue); flick ticks and step pops; world and actors marked
PREFLIGHT-ALL: PASS 2ebdbe13 (showreel-76-snapstop, 41 s)
