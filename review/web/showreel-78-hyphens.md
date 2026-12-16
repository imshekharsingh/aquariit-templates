# showreel-78-hyphens (web; Web reel auto-build run, Tue 15 Dec 20:10 IST, resumed 16 Dec 04:30 IST after the usage limit; posts Thu 17 Dec 14:00 IST after the client's Good)

The reel card (studio-handover skill):
IDEA: hyphens: auto does nothing unless the page says its language: browsers only hyphenate when the lang attribute is present. A narrow justified product blurb shows giant gaps; one attribute, <html lang="en">, and the same blurb reflows: long words split with a hyphen and the gaps close. Hero: a navy-night blurb card whose 7 lines are read by a bar, gaps flaring coral and a gap meter growing; it becomes its code card, lang="en" travels into the html tag; the code becomes the same blurb, which reflows line by line into 6 even lines with two mint hyphens; the save card keeps the hyphens dropping in.
CLIENT'S WORDS: "With each passing reel we should have some kind of improvement"; "more than one elements in play"; "elements come alive from zero second ... drawn part by part" (13 Dec); 14 Dec: the client is not a designer, visual richness and the premise are the studio's calls; 19:12 IST 13 Dec: 5 web reels a week, about $15 a build, stop at the draft for Good.
IMPROVEMENTS OVER 76: a new kind of motion for the channel (text reflow: 16 word pieces with two layouts, each line reflowing as the bar reaches it); a data actor (the gap meter) that measures the problem and then the fix; built lean on 75's structure with the newest kit (draw-in, kit sound, colour story).
STEP: app draft #8 (run 49802101116, DRAFT PASS 13ad19a8; Ref 42 rebuild + the client's html snippet + the critic's must-fix joins); critic 35/50 NOT READY on the scene before the last joins; client chose to post tonight 20:30 IST with an OWNER OVERRIDE (16 Dec ~17:57 IST).
NEXT: render 1 on main -> item 13 + RENDER -> unhide (postOn 16 Dec, postAt 20:30) -> client taps Post now.
TRIED AND REJECTED: a 24 px blurb in a 240 px column (the measured words overflowed and overlapped); a 5-line fixed text with three splits (needed a 280 px column, broken gaps then too small to read as a problem); counter card under the page at y 654 (sat under the caption pill).

## SCOUT
SCOUT (16 Dec): topic from design/topic-bank.md W27-3 (hyphens: auto and lang), never built (not in captions.json or review/web; 23-sideways was a long word overflowing, not justification gaps). 77-cvis (content-visibility) holds Wed 16; this is a different topic and hue.
FACTS: CONFIRMED MDN hyphens (read 16 Dec 2026): "Hyphenation rules are language-specific. In HTML, the language is determined by the lang attribute. Browsers will only hyphenate if this attribute is present and the appropriate hyphenation dictionary is available." auto: the browser may break words at hyphenation points. Baseline widely available since September 2023.
DO NOT SAY: that every browser hyphenates every language (dictionaries vary; the post text says "the right dictionary"); per-language support numbers (not re-read on browser-compat-data this run).
SCOUT: DONE 16 Dec

## STORY REBUILD (16 Dec 09:49 IST, client: "make one for today ... show me the draft for today 20:30")
New rules (memory weekly-audit, 16 Dec research): told story, 51 words, voice speed 0.85, voice.at 0.2/4.2/8.8/12.9/16.5/20.5 (voice check run 49717329056: 3.30/3.60/3.38/2.54/3.30/2.42 s), 2.2 words/s, 24.2 s (max_len 25; preflight LENGTH cap raised to 25 for the new rule). Script: "Your justified text is full of gaps on a phone. You even set hyphens to auto, and still nothing splits. Here's the catch: the browser doesn't know your language. Add lang to your html tag. Now long words split, and the gaps close up. Send this to whoever builds your blog." Bed gain .5 (~6 dB lower), camera push 1.04 at the turn (y 720 still), caption first line "Justified text full of gaps on a phone?", 4 hashtags, post 16 Dec 20:30 IST (client). 77 dropped, so sky look back (demo hue 215 vs 76 325, 74 265, 64 95). HOOK CHECK #2 PASS (independent); fixed: dim hook words no longer sit lower, counter "0" on a darker disc. Draft run 49719211818 FAILED PACE: the gate refuses voice speed under 1.0 (and pauses ran 1.24-1.80 s). Re-timed at speed 1.0 with commas for breath: "On a phone, your justified text is full of gaps. You set hyphens to auto, and still, nothing splits. Here's the catch: the browser doesn't know your language. Add a lang attribute to your html tag. Now, long words split, and the gaps close up. Send this to whoever builds your blog." (52 words; voice check run after 49720585799), voice.at 0.2/3.74/7.5/10.94/14.59/18.13 (pause = at gap - checked span + ~0.6 s), 22.0 s. Draft run 49721824210 FAILED N14 (bed .5 put hits 7 dB over it) -> bed .6; draft run 49723342554 PASS (app). CRITIC round 1 on the story build: 34/50 NOT READY (St7 L7 M6 So7 Cl7): still gaps 0-2.4 s, step-back flicker, blank/doubled card in the become, reflow words crossing, end label. Fixed: the bar reads the lines from 0.1 s and each gap flashes coral as it is reached, slow camera drift 1.6->1.54x, step-back starts at S1-1.95; becomes without the traced outline; PL.card rims built from each card's own colour (a navy rim on sky cards was the dark doubled edge); reflow arc 4 px; end label "Fixed by lang". CRITIC round 2: 34/50 NOT READY (reflow words still crossing at 15.9-16.6 s, code card near empty at 7.6 s, empty top half on the end hold). Fixed: words that change line hop (out 0.12 s at the old place, drop in at the new one), stayers slide as one row; save card raised (top 240, centre ~45 %). CRITIC round 3: 34/50 NOT READY (St7 L7 M7 So7 Cl6): the save card reset the count to 0 and cut the blurb's words, chips clipped by the draw-in edge, code lines late. Fixed: save card lands with both hyphens in and the count at 2 (loop 2.4 s), the blurb text fades before it lands, chips dealt without draw-in or arrival ring (the ring stayed square while the chip tilted), the code become 0.25 s earlier.

## RECUT (16 Dec, client yes on the audit recut ~$5-8)
Frame 0 = the broken text full screen (page at 1.6x, raw gaps), hook in two big lines readable from frame 0, the page steps back before the first caption. Script cut from 43 words / 19.0 s to 38 words / 15.9 s: "You set hyphens to auto, but nothing splits." "It needs a language: add lang to your html tag." "Now words split, and the gaps close." "Save this for your blog layout." Voice check run 49707267781 (line spans 2.14/2.72/3.50/2.32/1.92 s), voice.at 0.2/2.85/6.05/10.05/12.85 (pauses ~0.5 s, pace ~2.6 w/s). HOOK CHECK (independent, 0-3 s, sound off): FAIL on the first cut (hook dim and small, gap marks read as redacted text, stray reading bar); all three fixed (hook 46 css full brightness, marks join at the step-back, no bar while full screen). 77 review lessons applied (16 Dec): no mood tint on card rims (PL.card mood 0; a coral hairline on sky cards read as a glitched border), card glows in their own sky light (coral only on the fault: gaps, counter, hook words), the camera lean and push keep y 720 still so no card runs into the caption pill (8+ css px clear). Recut draft #1 run 49711970244 FAILED PACE ("Save this for your blog layout." 4.41 w/s): back to "Save this for your next blog layout." (39 words, last line at 12.9 s). 77 was recoloured to blue night (demo hue 215) the same morning, so OQA HUE failed for 78: 78 moved to one green family (forest-ink night #070d0a, sage paper #95b984/#84a874, sage code card, coral only on the fault, mint fix), demo hue ~100. Retry draft run 49714798186 FAILED FOCUS 0.1-1.5 s (config subject box was the whole full-screen page, so the subject was no more colourful than the rest): qa.focus subject now the zoomed text column [24,410,470,800], demo [0,250,540,900]. Not re-drafted: held with the 77 research (client 16 Dec 09:39 IST).

## SCRIPT
SCRIPT: Why does your text leave giant gaps? / You set hyphens to auto, yet no word splits. / It needs a language: add a lang attribute to your html tag. / Now long words split, and the gaps close. / Save this for your next blog layout.
TIMING (Voice check run 49669689118, speed 1.0, on the longer first wording of lines 2-4; every word of the final lines was heard there): line | words | alone s | w/s
1 | 7 | 2.12 | 3.30
2 | 14 (first wording) | 4.30 | 3.26
3 | 15 (first wording) | 4.70 | 3.19
4 | 13 (first wording) | 4.08 | 3.19
5 | 7 | 2.14 | 3.27
SCRIPT: TIMED 16 Dec, re-cut after draft #1: the real voice read 3.3-4.3 w/s (sentences 0.0 s 3.85, 3.1 s 3.79, 7.1 s 3.33, 12.4 s 4.07, 16.5 s 4.32) so 49 words could not stay under 2.7 w/s overall with pauses under 1.2 s; now 43 words (every word already heard in voice check 49669689118 and draft #1), planned pauses 1.1 / 1.1 / 1.1 / 1.5 (payoff), ~2.65 w/s; protected: splits, lang, split
voice.at 0.2 / 2.87 / 6.37 / 11.07 / 14.67, dur 19.0 s (draft #2 run 49677360234 failed PACE: pauses 1.30 / 1.14 / 1.14 / 1.46, two over 1.2 s; lines 2-5 moved 0.25 s earlier, so 1.05 / 1.14 / 1.14 / 1.46 payoff, 2.63 w/s).

## CLIENT
CURRENT DRAFT: #8 (16 Dec 2026, Ref 42 rebuild, run 49802101116 PASS 13ad19a8, in the app). Earlier drafts #4-#7 of the same day: camera-journey build (#5, 38/50, "a slideshow"), Ref 42 rebuild #6 (critic 33/50), snippet round #7 (run 49786040516 PASS 1801def4, critic 35/50).
- DRAFT #6 (16 Dec 2026): Not yet: when we suggest the fix, show the code there (an html snippet with the tags, EN landing as lang="en" in the html tag line), fitting the current video; keep the globe's crossed lines inside the globe.
- OWNER CHAT CALL 16 Dec 2026: the client watched draft #7 and wrote in the reel thread "Make it ready, work on any fixes for final render if feasible", then chose "Tonight 20:30 IST" and "Yes, post it at 20:30" with an owner override at about 36/50; draft #8 = #7 plus the critic's must-fix joins.
OWNER OVERRIDE: post render 1 (16 Dec 2026)

## LOCKED
- the channel theme: a night ground with a living world, coral only on the problem, mint only on the fix, one card set at a time turning into the next.
- several story elements in play at once in every hold (client 13 Dec 13:41).
- elements come alive from 0 s and are drawn part by part (client 13 Dec 21:34 IST).
- text measured as drawn stays 36 px+ at 1080; one outline per card (client 14 Dec).
- CLIENT D6: the fix moment shows real code: an index.html snippet (doctype, html with lang, head, body), EN lands as lang="en" inside the html tag; globe lines stay inside the globe.

PREMIUM: animation 8/10, cleanliness 8/10, premium 7/10 (the builder's own read of the local stills; the critic's read follows on the draft)

## MANDATORY GATE (design/mandatory.md; builder's evidence from the local stills and PREFLIGHT-ALL on 16 Dec)
1. Topic: PASS: topic bank W27-3; not built before; one fix; a real HTML attribute and CSS property (MDN)
2. Frame 0: PASS: AUTO SUBJECT FILL: 67% at frame 0; RECUT 16 Dec (audit): frame 0 is the gappy blurb itself full screen (camera 1.6x on the page, raw white gaps, no marks), the question readable from frame 0, the page steps back into its card at ~1.85-2.65 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok; full-screen page text inside x 30-480 / y 125-785 css; cards x 40-500 css after the step-back
4. No overlap: PASS: AUTO OVERLAP: none; TEXT CLEAR ok (preflight, every 0.25 s); in the reflow every word steps to its new line on a short arc inside the one paragraph box
5. Motion: PASS: reading passes, gaps flare in turn, meter bars grow and shrink, words reflow line by line, hyphens drop, the world drifts
6. Subtitles: PASS: word-by-word pill with key words splits (coral), lang, hyphen (mint); two-line end pill 62 px at 1080
7. Voice: PASS: 5 timed sentences, 48 words, fits; timed on the real voice by voice check 49669689118 (SCRIPT section)
8. Sound: PASS: kit cues on every deal, become, travel and act; hand ticks per reflowed line, sparks per hyphen, a thud on "splits"; LOUD and N14 are read from the draft
9. Payoff: PASS: the even blurb with "Words split 2", then the save card whose hyphens keep dropping in, last 2.5 s+
10. Facts: PASS: MDN hyphens (read 16 Dec 2026)
11. Post data: PASS: captions.json showreel-78-hyphens, channel web, postOn 2026-12-17 14:00, hidden true until the client's Good and the render
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: render #1 (run 49807297954, 22.0 s, 1080x1920, draft #8 PASS 13ad19a8): SOUND GATE: ok -13.9 LUFS, true peak -2.7 dBTP; OUTPUT QA: PASS
14. Cuts: PASS: AUTO FLOW: cuts 0; every change is a become, travel or into
15. Dead runs: PASS: AUTO FLOW: dead runs none; window.HOLDS = the end card only
16. Continuity: PASS: AUTO FLOW: continuity 61% (median step 0.7, 6 declared transitions); one world, one camera, sets turn into each other
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes; glows rise and fall over 0.8-0.9 s
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 146 of 148 animated elements have a cue (99%): ok; kit sound on every beat and act, hand ticks per reflowed line, sparks per hyphen

## DRAFT REVIEW (critic, round 1, on the scene of draft #1; the CI MP4 cannot be downloaded in this container, judged from seeks with a simulated voice)
CLIENT NOTES: 0 of 0 hold (draft #1)
FIX LIST: 1 MUST end hold: the save card's justified line showed the very gaps the reel fixes, one 8 px hyphen was the only actor, an empty band -> 4 left-aligned lines with both hyphens dropping in turn on a loop, a mint "Words split" counter that counts them and a short mint gap meter that pulses as each lands. 2 MUST reflow: line-changing words faded out and in (blank lines, flicker) -> every word now steps on a short arc (0.3 s, 10 px lift, crisp sideways settle, opacity 1), upper rows first. 3 POLISH fixed line 2 keeps some gap (carried: text change would cost a re-time). 4 POLISH two outlines for ~0.15 s inside each become (kit become; carried to the kit backlog). 5 POLISH meter regrows after the code (carried). 6 POLISH problem hold went still before the become -> back-to-back reading passes. 7 POLISH Kit PL burst/ring not in the scene -> card amended (EDGE STACK fails a ring off the counter and a double ring on lang; the travel's pop is the reward). 8 POLISH pill against the counter -> counter cards 12 px higher. 9 POLISH pill over the code card in the push -> push 1.03 -> 1.015. 10 POLISH comment contrast -> #1f3a60. 11 POLISH config style text -> two words split.
LOCKED: 3 of 4 hold (several in play in every hold missed the end hold; fixed by must-fix 1)
GRADE: St 6, L 7, M 6, So 7, Cl 7 = 33/50 (critic, draft #1 scene)
CRITIC: NOT READY (draft #1): must-fix 1 end hold, must-fix 2 reflow; both applied for draft #2.

## FROM-SCRATCH REBUILD (16 Dec ~12:00-14:30 IST, client 11:58 IST: build today's from scratch, design first)
New scene from the storyboard (review/web/showreel-78-hyphens.storyboard.md, critic projected 38 as written, 42-43 with its 6 changes, all taken in). One tall world (phone / CSS rule / html tag joined by a wire), one camera: climbs after the coral fault, EN dictionary lands as lang="en", mint pulse dives back carrying the counter chip, the paragraph reflows on the same phone as frame 0. Same timed script (52 words, speed 1). Local: calm PASS, stills SAFE/OVERLAP/FLOW ok, preflight-all PASS c884bd46. Gate alignment in this change: OQA CALM leaves out declared camera journey moves (qa.calm_moves, each <=1.4 s, at most 4; 16 Dec rule 3).
PREFLIGHT-ALL: PASS 13ad19a8 (showreel-78-hyphens, 94 s)

## DRAFT REVIEW (critic, 16 Dec, close-up rounds on the Ref 42 rebuild; local frame-exact renders, sound from the pipeline lines)
Round on draft #7: client asks all land (index.html snippet with EN landing as lang="en" at 11.4 s; meridians clipped inside the globe at 9.0 s; end card clean at 21.0 s); 16 joins listed. Re-check after the fixes (d9): 9 of 16 fixed in full, the rest half; the builder then fixed the reflow (old rows fold together before the new rows open), globe-to-window morph, landing rays, badge cross-fade, A tile edge, book exit, first code line from the window's first frame (not re-graded).
CLIENT NOTES: 1 of 1 hold (draft #8)
GRADE: STORY 8, LOOK 7, MOTION 6, SOUND 7, CLARITY 7 = 35/50 (critic, d9 scene; before the last joins)
CRITIC: NOT READY (draft #8 scene before the last joins): MOTION 6; the client chose to post with an owner override.
Render #1 (16 Dec 2026, run 49807297954) of draft #8 (PASS 13ad19a8, client OWNER OVERRIDE for 20:30 IST, critic 35/50 NOT READY before the last joins): OUTPUT QA PASS, SOUND GATE ok -13.9 LUFS / -2.7 dBTP. Unhidden for Wed 16 Dec 20:30 IST.
