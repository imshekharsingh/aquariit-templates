# Review: showreel-62-clamp (web, postOn 2026-12-07 postAt 14:00 IST; hidden until CRITIC: READY)

Topic: a long product name wraps to five lines and pushes the price and the Add to bag button out of a fixed-height product card. One fix: -webkit-line-clamp: 2 (with display: -webkit-box, -webkit-box-orient: vertical, overflow: hidden). design/topic-bank.md Mon 7 Dec (renamed 62).
Facts (primary sources, read 6 Dec 2026): MDN line-clamp (mdn/content): "allows limiting of the contents of a block to the specified number of lines"; "In most cases you will also want to set overflow to hidden". browser-compat-data css.properties.line-clamp: -webkit- prefix in Chrome 6, Firefox 68, Safari 5; unprefixed only in previews.
Pattern: app ref 37 only (design/refs-report-2026-12-06b.md); craft base 59-label / 60-sharp / 61-selectall.
Safety (design/safety.md): 1 pass (pattern only; our card, our drawn kettle, our colours; ref 37's frame next to ours on the sheet is not mistaken for theirs); 2-4 pass; 7 pass (invented shop "Fenwick & Moss", no real brand); 8 pass (Google Fonts); 9 pass (MDN + BCD); 13 pass (no people, no hands); 15 pass (a save and a send).

Mandatory Gate items (design/mandatory.md; evidence from the local stills run of 6 Dec, simulated voice):
1. Topic: PASS: everyone has met a product card whose button or price is pushed out by a long name; line-clamp not in captions.json before; one fix; A1-A7
2. Frame 0: PASS: SUBJECT FILL: 52% at frame 0; HOOK BUG first at 0.40 s, second at 0.70 s: ok; HOOK: clear of the subject; frame 0 = the card under "Where's the button?" with the title starting to grow
3. Safe zone: PASS: SAFE ZONE: ok (stills v3, every 0.5 s: headline from y 13.3 %, card x 5-93 %, captions top 76.7 %, labels from x 32 css; nothing in the right 120 px column)
4. No overlap: PASS: OVERLAP: none; BAND: clear (stills v3, 37 moments incl. the proof crop and the loop, the broken copy clipped above the hero)
5. Motion: PASS: STATIC STRETCH: none (least change 0.9 at 0.5 s, median 2.8); window.HOLDS = the client's calm holds
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line
7. Voice: PASS: PREFLIGHT voice: 6 timed sentences, 49 words, voice ends about 16.8 s (reel 17.6 s): fits; PRONUNCIATION: no unchecked words; SENTENCE PACE ok (short lines quick: warning); the draft's real voice sets DUR
8. Sound: PASS: cues on both bugs, every headline swap, each number step, the resolve, the roll, the proof and the loop; ELEMENT SOUND 22 of 22 (100%)
9. Payoff: PASS: "Clamp it to 2 lines" with -webkit-line-clamp: 2 on the card by 3.05 s; broken above fixed at about 12 s; the last frame = frame 0
10. Facts: PASS: MDN line-clamp and browser-compat-data in the config sources
11. Post data: PASS: captions.json entry (web, postOn 2026-12-07, postAt 14:00, concept, cover, experiment web-calm-ref37, hidden until CRITIC: READY); 7 keywords, 5 hashtags, two sources
12. Review file: PASS: this file, items 1-11 and 14-18 PASS on stills v3 and Draft 4 (run 47644888583, DRAFT: PASS 5b8dcf54); 13 waits for the render
13. After the render: PASS: Showreel run 47646874897 (main, after the owner chat's go 17:30 IST), 18.4 s, 60 fps; OUTPUT QA: PASS; LOUD -14.0 LUFS, true peak -2.9 dBTP; PACE 3.17 words/s; ENDING 1.5 s; STRAY none; WARN BULK DEMO VARIETY (waived), FOCUS, LOOK (brighter than gold: the lit card), FLICKER 2.87 s (8.1) and 17.72-17.77 s (33.4, the loop return), jump 0.13 s (15.8); MP4 in R2 (v/showreel-62-clamp.mp4, v1). Caption entry stays hidden until CRITIC: READY.
14. Cuts: PASS: FLOW: cuts 0 (declared: 2 morphs and 2 shared-element moves)
15. Dead runs: PASS: FLOW: dead runs none (window.HOLDS: the four calm holds)
16. Continuity: PASS: FLOW: continuity 63% (web 35%+)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 22 of 22 animated elements have a cue (100%): ok

PREMIUM: animation 7/10 (builder: 0.1-0.7 s the title grows and the button leaves the card; 2.6-3.05 s the photo slides away for the code panel while the title collapses and 5 counts to 2; 12.5-13.0 s the hero closes and the broken copy rises above it; weak: the 6 s hold after the fix moves only by light), cleanliness 7.5/10 (one card, one headline, captions right under the card; nothing overlaps on the 0.5 s scan), premium 7/10 (one lit card on black, one gold accent, the vanishing button reads at once; weak: the kettle is a simple drawing); the outside reviewer scores it next
CALM PLAN (scripts/qa/calm-check.mjs): BEATS 3 (broken, fix, proof) | AT ONCE at most 2 | HOLD 1.5, 5.85, 1.83, 3.82 s (loop exempt) | MOVES PER STEP 1, 1, 1, 1, loop 2 | PASS
CONTRAST: 6.0:1 (black)

References used (design/references.md): app ref 37 (R-ref 6 Dec 2026 b): one component, its states as morphs of the same card, a mono counter, one big number in the card, broken vs fixed side by side.

## Builder, stills (6 Dec): one sheet, review/web/showreel-62-clamp.stills.jpg (ref 37 frame next to ours per beat, 270 px; ref times about ±4 s from the 8-frame sheet). Waiting for the owner chat's go or exact fixes before the draft.

## Builder, stills v2 (6 Dec): owner chat (session_01AYvWRiRctjzHvAhcUUzPv6) exact fixes 1-3 done on the sheet: card 88 % wide centred at 49.5 % with the caption right under it; proof stacked full width (BROKEN on top rising from behind, FIXED below, both cropped to title, price and button, words readable at 270 px); the rest kept. Waiting for the go.

## Draft 1 (run 47642676238): FAIL 1d4288f8. Real voice 49 words in 15.4 s, ENDING 1.2 s, N14 -3 ms (PASS). Fails and what changed:
- HUE: blue 205 sat 30 degrees from 56's 235 (no hue between 156 and 235 clears both by 40) -> ONE gold accent #ffc24a (hue 42), the Add to bag button in gold (the thing that vanishes now pops); demo-hues.json line added.
- VIBRANCY 1.2 % (1.4 %): the product photo backdrop warmer (apricot) and the gold button.
- POP 2.67 s / 16.37 s: the panel slide and the proof crop were front-loaded (92 % in 2 frames) -> in-out curve.
- MUTE: the window was on "stops" (after the fix) -> qa.mute.after = [2.6, 4.1] (the morph).
- BULK, DEMO: the subject is one warm-white card on black (ref 37's one lit component); asked the owner chat for the same waiver 61-selectall had.
- Voice span 88 % -> voice starts at 1.5 s, DUR 18.15 s (target 77-85 %, ending 1.2-1.5 s); the payoff morph stays at 2.6 s.

WAIVED: BULK DEMO VARIETY (owner chat session_01AYvWRiv7tmZ9knZ21bUX4x, 6 Dec: one warm-white product card on black held calm is the subject, the client's 6 Dec brief and app ref 37's single lit component, as 61-selectall; VARIETY 61 % vs 60 %)
Draft 2 (run 47643493617): FAIL f9759826 only BULK and DEMO (waived since, line above); PACE ok, ENDING 1.4 s, voice 1.2-16.7 s = 85.6 % -> voice from 1.7 s, DUR 18.35 s. WARN FLICKER (title roll 9.5 s, draft-size, unblurred), N4, N5.
Draft 3 (run 47644047913): FAIL 5b8dcf54 only VARIETY (61 % vs 60 %, the calm one-hero hold), waived by the owner chat; PACE ok, ENDING 1.5 s, voice 1.4-16.9 s = 84 %, BULK/DEMO waived.

BUILDER-SESSION: session_01AYvWRgdKYfGScstpLCkaSC
STILLS CHECK: OWNER CHAT PASS (v2 layout, gold v3, 6 Dec)

## CRITIC (independent reviewer, 6 Dec 2026): final MP4 v1, 18.35 s, 1080x1920, 60 fps
Looked at: frames every 0.25 s (73 frames, phone size), 60 fps strip 16.8-18.4 s, audio levels (-14.0 LUFS, true peak -2.9 dBFS, no silence over 0.5 s).
- Measurable targets: a PASS (card x 5-93 %, y 24-75 %, caption under it at ~77 %, headline one line top, "button" red). b PASS (title 2 -> 5 lines and button gone by 0.25-0.5 s, price cut). c PASS (headline "Clamp it to 2 lines" ~2.2 s; morph 2.6-3.05 s, count 5-4-3-2, code line on the card, button back). d PASS (about 9 s, title rolls to a longer name, still 2 lines). e PASS (about 12-13 s: broken above, fixed below, stacked full width, held ~3.8 s, text readable at 390 px). f PASS (3 beats, holds 1.5 s+, at most 2 movers, no cross-fade of the subject, no hands). g PASS (voice ~1.4-16.9 s, last frame = frame 0: card home, photo, 2 unclamped lines, BROKEN 01 / 03, first headline). h PASS (captions one line, at most 6 words, accent words).
- Accent is gold #ffc24a, not the card's #7cc4ff: changed at Draft 1 for the HUE gate and recorded in this file (Draft 1 notes); one accent, red only on the fault. Accepted. Direction card colour line (i) is stale; note only.
- 60 fps look 16.8-18.4 s: the card morphs back to the photo cleanly (16.8-17.3 s, no jump, 0.13 s change is the photo sliding in as the code panel leaves, 2 elements at once). The FLICKER at 17.72-17.77 s is the headline swap "Broken vs fixed" -> "Where's the button?": the two headlines are both half-visible for 4 frames (about 0.07 s), masked in their line, no overlap with the card or caption. Visible only frame by frame, reads as the slide; not a fix item.
- First-second checklist (0, 0.5, 1, 2, 3 s): F1 yes (title grows from 0.1 s), F2 yes (button leaves the card by 0.4 s), F3 yes (a stranger sees the button vanish), F4 no (largest word 80 px headline; the "2" is 240 px but only from 2.6 s), F5 no (card title has more than 12 words, it is the bug itself), F6 yes ("Where did the button go?" names what is visible), F7 yes (fix and count on screen by 3.05 s). 5 of 7, F1-F3 yes: pass.
- Safe zone: headline from y 13 %, card inside, captions at 77 %, nothing in the right 120 px. Lower band: card + caption end at about 80 %; the rest is the Instagram bottom zone (18 %), so no empty band inside the usable frame.
- Sound: -14.0 LUFS, peak -2.9 dBFS, calm, voice 3.2 words/s, ending 1.5 s.
- Sits next to the ref (ref 37): yes, same pattern (one lit component, its states as morphs of the same card, mono counter, one big number in the card, broken vs fixed side by side); our own colours, shop and kettle drawing, not their look. Weaker than the ref on the product art (a simple flat kettle).
- Safety (design/safety.md): pass, invented shop "Fenwick & Moss", no real brand, Google Fonts, no people. aiLabel false is right (flat drawing).
- Weak points (not blocking): kettle drawing is simple; a 6 s hold in state 2 moves only by light; F4 (hook word under 130 px).

CRITIC: READY (v1)

## Builder, render 2 (7 Dec)
Draft 1 (run 47749525188): FAIL def407ad on N5 (0.11 high ticks a second; the new thud bodies on the same frame as the ticks made those hits read low band) and N4 (0 %, the same reading as v1; FAIL now because the unhide moved 62 into FAIL mode). WARN FLICKER 0.17 / 2.83 / 9.73-9.77 s (as v1), N14 report -68 ms, hits +5.8 dB over the bed. Fix: bodies 15 ms and tails 30 ms after the transient, every micro click a high tick (pitch and level varied).
Draft 2 (run 47750500000): FAIL b94922ba on N4 only (0 %). N5 PASS (69 % of actions with a hit, 0.16 high ticks a second), N14 PASS (median -50 ms, hits +6.3 dB over the bed), N7 PASS 0.27 s; WARN FLICKER 0.17 / 2.83 / 9.73-9.77 s (as v1), BULK DEMO VARIETY waived, FOCUS.
Client decision (7 Dec, via the owner chat): no N4 waiver, fix it and keep it as the look. Done: every headline is two lines, lead words 40 css (80 px) on line 1 and ONE keyword at 120 css (240 px) on line 2 ("button?" white; "2 lines", "still 2", "fixed" gold); the world (card, proof, cursor) at 90 % from the caption line (card 79 % wide, x 50-478, y 280-721 css = 29-75 %); the slide is 196 px in-out 0.35 s with a gap so outgoing and incoming never touch (TEXT CLEAR); the keyword lands with tick + thud. Local: N4 PASS 100 % of windows, CALM PASS, TEXT CLEAR ok, FLICKER WARN 21-28 (v1 42).
Draft 3 (run 47752824500): PASS 820f0d61 (real voice). N4 PASS (two-line headlines), N5 PASS 0.16 high ticks a second (56 % of actions hit), N14 PASS -36 ms / +5.9 dB, N7 0.30 s; WARN FLICKER 2.30-2.47 s (20.6) and 9.43-9.80 s (33.0) on the masked headline slides (under v1's 41.6), BULK DEMO VARIETY waived as before, FOCUS. draft.md from the run's artifact.
Owner (7 Dec, in this session): "heading looks way off with this size ... decide better". Compared 4 sizes at phone size (keyword 240 / 184 / 160 / 132 px); chose lead 92 px + keyword 160 px (1.75x), card back to 95 % (84 % wide, x 26-478, y 255-720 css). PREFLIGHT-ALL PASS, TEXT CLEAR ok. N4 now reads FAIL again (160 px, 3.5x the median; the rule needs 180 px and 4x): no Draft run on this version until N4 is decided. Draft 3's PASS (820f0d61) is for the 240 px version and is stale.
New direction (owner chat, 7 Dec, after the client and the owner both found the big headline heavy): the card is the hero and the line COUNT is the keyword. Headline one line, 124 px Sora 600, white, accent only on its key word ("Button gone?", "Clamp to 2", "Any title, still 2", "Broken vs fixed"), 68 px of air above the card; card back to v1 (88 %). The count sits on the card where the code panel's number is: "5" in red from frame 0 (the title's 5 lines), rolling 5-4-3-2 into gold with the collapse (ticks after 0.19 s of near silence), 2 through state 2; proof: both cards at 78 % with their counts at the right (5 red on BROKEN, 2 gold on FIXED, 208 px); loop back to the red 5 (last frame = frame 0). Voice line 4 "stays at two" -> "fits in two" (story gate N1; same meaning). Local: N4 PASS 100 % (digits count since #2501), CALM PASS, TEXT CLEAR ok, PREFLIGHT-ALL PASS 666f0be5.
VISUAL GRADE: FIX 2026-12-07 owner chat: count matches the title, one gold focus, proof card overlap
VISUAL GRADE: PASS 2026-12-07 owner chat (sheet c98dd7c: count matches the title, one colour focus on the card, calm white headlines, proof stacked with clear gap, loop = frame 0)
PREFLIGHT-ALL: PASS 797e1cba (showreel-62-clamp, 12 s)
Draft 5 (run 47755288851): FAIL e21348f2 on N5 only (0.11 high ticks a second): the new 5-4-3-2 count ticks fell within 0.3 s of the fix snap at 3.05 s, so the detail bus folded the snap into them. Fix: one count tick at 2.75 s. N14 PASS -33 ms / +5.3 dB, N4 PASS.
Draft 6 (run 47756096423): PASS 797e1cba (real voice). N4 PASS, N5 PASS 0.16 high ticks a second (73 % of actions hit), N14 PASS -29 ms, N7 0.28 s; WARN FLICKER (0.17 / 2.83 / 9.73 s, as v1), BULK DEMO VARIETY waived, FOCUS. NOT rendered yet: the run's draft.md artifact could not be fetched into this branch (this session's permission check refused the download), so scripts/review-gate.mjs still sees the old draft.md.

Render 2: Showreel run 47758772541 (main 6cc9f6f, review gate items 1-12 and 14-17 PASS, DRAFT: PASS 797e1cba), showreel-62-clamp v2, 18.4 s, 60 fps.
- OUTPUT QA: PASS. LOUD -14.1 LUFS, true peak -2.9 dBTP; PACE 3.17 words/s; ENDING 1.5 s; STRAY none; SOUND DETAIL 23 element sounds from 31 cues, density max 3 in 1 s, median -17.0 dB vs voice; COLOUR, EDGES, VIBRANCY 6.2 %, SPREAD, HUE 45 deg, BLACKBG 16, POP, NUMBERS, DEAD, CALM, MUTE PASS.
- WARN: BULK DEMO VARIETY (waived 6 Dec), FOCUS, LOOK (the lit card, as v1), FLICKER at 60 fps: flicker 9.50 s (6.2), 12.33 s (5.8), 17.47 s (4.4); jumps 0.13-0.23 s (14.5, the title growth), 2.87-3.00 s (58.4, the collapse with the count rolling into gold), 12.63-12.80 s (the proof stack). For the reviewer: look at 2.8-3.1 s and 12.6-12.8 s frame by frame.
- OWNERCHECK on the final MP4: N5 PASS (85 % of actions have a hit, 0.16 high ticks a second), N14 PASS (median hit offset -23 ms, hits +5.7 dB over the bed), N7 PASS (median move 0.30 s).
What changed against v1: colour per beat (muted broken card on a cool pool, gold and a warm pool at the fix, gold plus a #ffe2a6 rim in the proof, vignette, breathing shadow, no light sweep); the line count is the keyword on the card (neutral 2 -> red 5 as the title grows -> gold 2 at the fix; proof 5 / 2 beside the stacked cards); one-line white 124 px headlines with air above the card; life in the holds every 1.5 s or less (the 2 settles, the code 2 lifts, a cursor taps Add to bag, the dots blink, the light breathes); layered sound (3-layer hero cues, pitch and level varied, panned swishes, micro ticks, riser and a 9 dB bed dip into the fix). Voice line 4 "fits in two". captions.json untouched; the reviewer judges v2.
