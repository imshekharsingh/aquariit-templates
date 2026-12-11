# Review: showreel-c3-popcorn-decoy (c3, postOn 2026-12-13 postAt 14:00 IST; moved from Sat 12 by the owner chat, 11 Dec)

IDEA: a cheap-looking "medium" popcorn priced just under the large is a decoy that pulls people from the small to the large; hero = three striped paper popcorn tubs with hanging price tags, the crowd at the counter is the key moment.
STEP: draft #1 in the app (CI Draft 3, run 48748237829, DRAFT: PASS dbdba385); STOPPED for the owner chat's grade and the client's reaction (11 Dec).
NEXT: owner chat grades draft #1, the client reacts (Good / Not yet), the owner chat starts the critic and dispatches the one render.
TRIED AND REJECTED: voice speed 0.95 to slow the lines (PACE refuses any speed under 1.0, Draft 2) | hook "Why do you always pick the medium popcorn?" (week plan wording; in the decoy effect the medium is the option almost nobody picks, it pushes people to the large, so the hook would teach the wrong thing) | real statistics on screen (the effect is real but its size is disputed in later studies, so prices and crowd are drawn examples, no percentages)
## CLIENT
CURRENT DRAFT: #1
## LOCKED
- 1. Hook "Why do you end up buying the large popcorn?", not the week plan's "always pick the medium" (owner chat 11 Dec: the facts beat the week-plan wording).
- 2. Look: Spruce and saffron, a dark cinema counter with the paper tubs as the hero material (owner chat 11 Dec).
- 3. Script v1, 5 sentences, 45 words (owner chat OK 11 Dec).
- 4. Hero: three striped paper tubs (POP, invented) with hanging price tags $3 / $6.50 / $7 (example prices); the key moment (the crowd at the large, dashed outlines at the small, an arc, DECOY on the medium) reads from one frame (owner chat 11 Dec: "the tubs, prices and arc tell the story without sound").
- 5. The queue is one clear row of people with small gaps; 2-3 hold a tub after the shift (owner chat 11 Dec fix).
- 6. No percentages, no "always", no real cinema brand.

## SCOUT (builder, 11 Dec)
- Week plan row Sat 12 (design/week-plan-2026-12-09.md). Topic not a repeat: no popcorn, decoy or "medium" reel in templates/showreels/captions.json or design/topic-bank.md (the old queue idea "price tags, charm vs round" is a different trick and was never posted).
- FACTS: CONFIRMED (primary): Huber, Payne and Puto (1982), "Adding Asymmetrically Dominated Alternatives: Violations of Regularity and the Similarity Hypothesis", Journal of Consumer Research 9(1) 90-98 (working paper: https://apps.dtic.mil/sti/pdfs/ADA101132.pdf). Adding an option that is clearly worse than one choice (the large: almost the same price, less popcorn) but not worse than the other (the small) raises the share of the option it is close to. Named the attraction or decoy effect in later work.
- Caveat for the post text: Frederick, Lee and Baskin (2014), "The Limits of Attraction", Journal of Marketing Research, found the effect weak or absent in many settings (https://marketing.wharton.upenn.edu/wp-content/uploads/2016/10/The-Limits-of-Attraction.pdf). So: no "always", no percentages, prices are example prices, the crowd is a drawn illustration; the post text says "can" and names both papers.
- Safety (design/safety.md): no real cinema brand (tubs say POP, an invented label); no financial advice (a snack counter, item 10); no people's faces (figures from behind).
- Words NOT to say: "always", "everyone", any percentage, any real cinema chain.

## SCRIPT (scriptwriter, v1, 11 Dec; to be timed on the real voice before draft 1)
"Why do you end up buying the large popcorn? With only small and large, the small seems enough. Then a medium appears, priced just under the large. Researchers call it a decoy, it makes the large look cheap. Next time, cover the medium and choose again."
5 sentences, 45 words; first sentence 9 words (V3); target about 2.55 words/s over about 17.6 s of voice, DUR about 19.2 s (A1).

## LINE BY SHOT (point 74)
| # | voice line | shot (cause -> travel -> reaction) |
|---|---|---|
| 1 | Why do you end up buying the large popcorn? | Frame 0: close on the large tub already sliding across the counter to a mitten hand, its $7 tag swinging; popcorn spills one kernel. Pull back to the counter: small $3 and large $7. Hook text top, "large" in saffron. |
| 2 | With only small and large, the small seems enough. | The crowd (figures from behind) steps up to the counter one by one; 6 queue under the small, 1 under the large; each arrival taps; the small's tag rocks as each lands. |
| 3 | Then a medium appears, priced just under the large. | The medium tub slides out from behind the large tub; its $6.50 tag drops and swings; a mono bracket draws between the $6.50 and $7 tags: "+50¢". |
| 4 | Researchers call it a decoy, it makes the large look cheap. | KEY MOMENT (reads from one frame): the queue under the small hops to the large on saffron arcs, staggered 0.12 s, each leaving a dashed outline; the large's tag rings saffron and the tub lifts and glows; a terracotta DECOY band stamps onto the medium. Camera wide so tubs + crowd + outlines are all in frame (hero still C). |
| 5 | Next time, cover the medium and choose again. | A ticket stub slides over the medium and covers it; the large's glow fades; most figures hop back to the small; camera returns to frame 0's framing for the loop. |

Look: Spruce and saffron (colour-system section 4) as a dark cinema counter; the tubs are the paper objects (cream paper, muted terracotta stripes, cylinder shading, contact shadows). Hero stills: review/c3/showreel-c3-popcorn-decoy.hero-A.jpg (two tubs), hero-B.jpg (three tubs), hero-C.jpg (the shift).

## Motion designer / gatekeeper (builder, 11 Dec)
Built on the last-step frame (kits, captions, finish layer ON, capture noGpu). Set: a panelled cinema wall with seams, a brass rail with marquee bulbs (they chase slowly: life in every hold), a wood counter with panel seams; tubs with cylinder shading and a lit-side rim; tags swing on arrival and idle 1 deg; people step up one by one; the medium slides out from behind the large; the $6.50 tag drops from the rail; +50¢ bracket; DECOY stamps; five people hop to the large one by one on saffron arcs, dashed outlines left behind, two land holding a tub; the large lifts and glows; a ticket covers the medium; three hop back; loop push into frame 0's close-up. Frame 0: the person taking a large tub stands close to camera (1.7x) and steps back into the row on the pull-back.
Local stills (simulated voice): EMPTY none, STATIC none, SAFE ZONE ok, OVERLAP none, BAND clear, HOOK clear, TEXT FIT ok, SUBTITLES ok (ELEMENT SOUND is the web check, n/a).
Local draft (fake voice): DRAFT: PARTIAL 5c81d431, no FAIL (FILL fixed by the back wall and counter seams; ELEMENTS fixed by the ring on "small" and the tick on "enough"); WARN LICENCE (no real media, by design), FLICKER (2.9 s pull-back, 13.7 s, 18.9 s loop push: camera moves), N4 (report only).
LOCKED: 6 of 6 hold.
Draft #1 (CI run 48745269583, commit 809580a): DRAFT: FAIL 4b535b68 on PACE only: pauses 1.74 / 1.00 / 1.46 / 1.20 s (first over the 1.2 cap; the last on the limit); 46 words in 17.8 s = 2.58 words/s; sentences 4.09 / 3.49 / 3.52 / 3.77 / 3.74 words/s. Every other check PASS (STRAY, ENDING 1.4 s tail, LOUD -14.0 / -2.5 dBTP, SOUND, EDGES, HARMONY H4 0.80, POP, VARIETY, NUMBERS, DEAD, FILL 91 %, ELEMENTS, N5, N7); WARN LICENCE, FLICKER (camera moves), N14 +6.7 dB, N4.
Retry (the one allowed): voice speed 0.95 (no word changed: slower speech keeps the overall rate near 2.6 with pauses inside their caps with 0.1 s margin), voice.at [0.3, 3.35, 7.1, 11.15, 15.3] from Draft 1's measured lines (planned pauses about 1.05 / 1.05 / 1.45 payoff / 1.05 s, last word about 17.7 s), DUR 19.1. Picture: the ticket now rises out of the counter in front of the medium (it slid in past the right edge: SAFE ZONE at 16.0 s), headlines leave downward (one lifted above y 250 at 18.5 s). Local stills: SAFE ZONE ok, OVERLAP none, BAND clear.
Draft #2 (CI run 48746706338, commit on claude/c3-popcorn-decoy-pace): DRAFT: FAIL 57fece9f on PACE: "voice speed 0.95 in the config (natural speed is 1.0; at least 1.0)". My error: the gate refuses any speed under 1.0. ENDING PASS (last word 17.6 s, 1.5 s tail); WARN LICENCE, FLICKER (camera moves), N14 +6.6 dB, N4. STOPPED (one retry used).
Proposed Draft 3 (needs the owner chat's GO): speed 1.0; voice.at from Draft 1's measured lines (line 1 ends 2.16 s; lines 2.58 / 2.56 / 2.98 / 2.14 s): [0.3, 3.25, 6.95, 10.9, 14.95], pauses about 1.1 / 1.1 / 1.5 payoff / 1.1 s, last word about 17.2 s, DUR 18.6 (1.4 s tail). Overall about 2.67 words/s against the 2.7 limit: a thin margin (the recogniser wobbles 0.1-0.2 s). A safer option needs a script change (a 6th short sentence, i.e. one more pause), the owner chat's call.
Owner chat 11 Dec: GO for Draft 3 as proposed (speed 1.0, voice.at [0.3, 3.25, 6.95, 10.9, 14.95], DUR 18.6); script unchanged, no 6th sentence; if PACE fails again, stop, no Draft 4.
Draft 3 (CI run 48748237829, branch claude/c3-popcorn-decoy-d3): DRAFT: PASS dbdba385 (review/c3/showreel-c3-popcorn-decoy.draft.md). PACE PASS 46 words in 17.2 s = 2.68 words/s; sentences 4.09 / 3.52 / 3.52 / 3.79 / 3.77; ENDING 17.2 s (1.4 s tail). WARN LICENCE, FLICKER (2.9 s pull-back, camera moves), N14 +6.6 dB, N4. Uploaded by the workflow: "draft #1 of showreel-c3-popcorn-decoy is in the app" (the app counts uploaded drafts, so CI Draft 3 = app draft #1).
3 fps sheet of the draft: review/c3/showreel-c3-popcorn-decoy.draft3-3fps.jpg; key stills (540 x 960 draft frames): draft3-key-0.5.jpg (the take), draft3-key-13.0.jpg (the shift).
Builder's own read of the sheet (not a grade): the story reads on the frames in order; weakest: 0.7-2.3 s holds the close-up with only the tag swing and bulbs moving; the people are small (about 38 css px) in the wide framings; the loop fades the small and medium out (18.0 s) rather than moving them.
postOn moved to 2026-12-13 (owner chat 11 Dec: last-step takes Sat 12).
