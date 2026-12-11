# Direction card: showreel-tech-hdmi-price
GO: owner chat, 2026-12-11 (GO-HTML: an HTML seek scene in the L2 look, ear-note v2 as a base, not the bar). Post Fri 11 Dec 14:00 IST.
LOOK: STYLE FRAME: APPROVED 11 Dec 2026 (owner chat, 8/10); OPENING: APPROVED 11 Dec 2026 (owner chat, round 2 8/10). Polish folded into the draft:
a faint floor sheen and an 11 % reflection of the lower cable below the hero; ambient lifted (frame edges graphite #111617, vignette .40).
Bar: design/ground-rules.md, design/premium-standard.md "Floor (lazy-v3)" F1-F11, design/rules-tech.md T-F, L2 (T1-T6), L3, A1-A8; concept
review/tech/showreel-tech-hdmi-price.concept.md (facts, DO NOT SAY list, hook, script, reference numbers). Reference: ref 29 (design/refs-report-2026-12-05.md).
Scene: scripts/explainer/tech-hdmi-price.html (seek), config scripts/explainer/tech-hdmi-price.json.
Engine and capture: HTML seek scene, no WebGL, so `"capture": {"noGpu": true}` is set: the 11 Dec ghost fix (uncleared GPU memory in CI's Chromium 141)
removes the ghost risk instead of testing for it; the first CI draft is still flash-checked at 60 and 30 fps (owner chat, 11 Dec).

## Story in one line
Two cables that look the same, tags $4 and $40: the price says nothing, the LABEL does (it is the $4 one that carries it); scan it before you buy.
Facts only from the concept (HDMI.org / HDMI Forum, read 10 Dec 2026). Never said or shown: same copper, stutters, fake, scam, "cheap cables don't work",
a real brand, a real price, "HDMI 2.2 cable". The unlabelled cable is never shown failing: its signal runs and ends on "?" ("no label = no proof").
The tags and the brand on the scan result ("Nordcable", invented) are drawn examples; a small "example prices" note sits under the tags.

## Line by shot (point 74; rescue, draft 12; times on the CI draft's real voice, about)
| voice words | time | shot (camera) | what the picture shows on the word |
|---|---|---|---|
| "Two HDMI cables look the same," | 0.5-2.4 | two-shot | both leads unroll side by side; "10x the" types in; the equals mark draws between the plugs on "same" |
| "but one costs ten times more." | 2.6-4.7 | push to the tags (1.8x) | $4 and $40 tags fill the frame; the red strike draws through PRICE on "ten"; the $40 tag swings |
| (pause) "Only the certified one" | 5.6-6.7 | pull back to the two-shot | "Only one is TESTED." swaps in; on "certified" the label card grows solid out of the $4 tag (67 % wide), a 3.5 px green leader to the tag, the $4 cable brightens |
| "has passed official tests" | 6.8-8.0 | two-shot hold | the $40 cable and tag dim; the CERTIFIED tick draws on "tests" |
| "for four K at one hundred twenty hertz." | 8.3-10.4 | close on the plug heads (1.4x), then close on the $40 plug | "4K · 120 Hz: PROVEN." swaps in; the card shrinks to its corner tile; the pulse runs both leads: the $4 plug's contacts light and the 4K · 120 Hz chip grows from it; the $40 lead ends on a red "?" on its cable, NO LABEL = NO PROOF types in beside it |
| (pause) "Scan the label" | 11.8-12.6 | push 1.2x on the panel and the $4 tag | "Check the LABEL." swaps in; chip, "?" and NO LABEL have left; the tile morphs into the full panel; the scan line runs down the QR |
| "before you buy," | 12.6-13.5 | hold | the rows light in turn: brand, model, length, each with its tick |
| "because the price tag proves nothing." | 13.6-15.0 | pull back to the two-shot (1.4 s) | the $40 tag drops off its coil to the floor on "price tag"; the panel stays lit |
| (end) | 15.6-16.45 | loop | the panel shrinks back into the $4 tag, the scene returns to frame 0 |

Cold-viewer read of 0-3 s (point 73, builder, one sentence): "Two HDMI cables that look identical, but one costs $40 and the other $4: why ten times the price?" It matches the one-line story (the price is the question; the label is the answer).

## Palette (tech, design/colour-system.md section 4) and light
| role | hex | where |
|---|---|---|
| ground edge / key | #0a0e0f / #1d2324, key pool behind the cables #283130 tinted toward green (hue about 165) | whole frame; saturation 20 % or less (T6) |
| lead signal green | #72cf8e (palette #62d286 at C 0.13, HARMONY H2 after draft 1) | the fix only: TESTED, the label tile, the certified signal, the scan line and result ticks |
| alert tally red | #d56b5f (palette #da6155 at C 0.135) | the fault only: the struck line through PRICE, the "?" end of the untested signal, "NO LABEL = NO PROOF" |
| support brass | #c9a476 | the warm top key on the plug metal, the price tags' card edge, the floor pool |
| product aluminium light / shade | #c0c5c7 / #6c7376 (plug shells, light material L 0.80+, F7) | the two plugs |
| ink | #eceff0 | type |
Key light: one warm brass key from the upper left (top highlights on plugs and jackets, shadows fall down-right); the floor pool under the cables
brightens 10 % when the certified signal arrives (F5, within 2 frames) and settles in 0.4 s. One glow at a time (F3): the label tile's green halo
only while the signal or the scan runs, never over text.

## Layout (T2 zones, 1080 x 1920)
- Top 0-45 %: the hook headline "10x the PRICE." (PRICE 184 px cap box), later the label / scan panel sliding in from the right.
- 45-62 %: the hero, two HDMI cables, one above the other, each jacket + boot + metal plug; group width 600 px (56 % of the frame), centre y 1000 px (52 %).
- 64-72 %: the caption line, left from x 5 %, 60-64 px words, rising in word by word at each spoken onset; the key word in green (red for "ten").
- Nothing in the lower 25 % (y > 1440) except ground and floor light.

## Motion plan: cause, travel, reaction for every line (ground rule 3)
| line | cause | travel | reaction (in turn, within 2 frames of arrival) |
|---|---|---|---|
| 1 "Two HDMI cables look the same, but one costs ten times more." | the two cables DROP into the set (type b) at frame 0 | jackets unroll left to right behind each plug; a compare line sweeps down across both cables on "same" | each part lands with its contact shadow; matching marks (= ticks) light on both jackets in turn as the compare line reaches them; on "ten" the $40 tag swings and its price ticks up 4 -> 40, the headline's PRICE is struck through (red line draws 0.5 s), TESTED rises in its place |
| 2 "Only the certified one has passed official tests for four K at one hundred twenty hertz." | the label tile SLIDES in from the right (type a) on "certified" | it travels to the $4 cable and snaps onto its jacket; then the 4K/120 signal pulse runs along both jackets (type d arc) | certified: the plug's 19 pins light in turn as the pulse reaches them, "4K · 120 Hz" chip lands with a green tick, floor pool +10 %; untested: the pulse runs and ends on a red "?" and the amber/red caveat "NO LABEL = NO PROOF" types in, its pins stay dim |
| 3 "Scan the label before you buy, because the price tag proves nothing." | on "Scan" the label tile MORPHS (type c) into the scan panel (QR + rows) in the top zone | a green scan line travels down the QR | rows light in turn as the line reaches them: BRAND Nordcable, MODEL NC-UHS2, LENGTH 2 m, each with a tick; on "price tag" the $40 tag PULLS away down out of frame (type b); "nothing" stays clear; payoff hold on the panel + certified cable |
Holds: idle life everywhere (jackets breathe 0.5 %, tags sway 1.5 deg on 2.4 s, the key light wanders 4 % of the width, dust in the key, caret on the panel).

## The card
1. Hook: frame 0 = both cables mid-drop with their tags already readable ($4 / $40, the fault happening), "10x" built and "the" arriving; "10x the PRICE." builds word by word 0-1.6 s (PRICE 184 px cap box at 1080), the red strike draws through PRICE at the spoken "ten" (about 3.3 s) and TESTED (green, 184 px) rises in its place by 3.9 s | Why: the 10x gap reads in the first 0.5 s and the struck word gives the answer before the explanation (concept hook 1, T5)
2. Pacing curve: a part every 0.3-0.5 s in the build (0-2.0 s), then one change on every key word, about 3.5 moves per second (ref 29 35 per 10 s), no gap over 1.2 s, 0.5 s settle after each key moment (F8); payoff hold from the last row tick (about 14.2 s) to 16.4 s, loop un-builds to frame 0 by 17.0 s | Why: ref 29 density without crowding; every hold has a reading reason
3. Camera: 0 cuts; one slow 4 % push (scale 1.00 -> 1.04) from 0.2 s to the payoff, handed back over the loop; three layers at parallax 1 : 1.5 : 2 (ground and floor, cables and panels, dust) with a 1 % breathing pan | Why: T3 one set, L3c depth, no move without a reason
4. Light and mood: graphite #1d2324 -> #0a0e0f with a green-tinted key pool #283130 behind the cables; warm brass key #c9a476 from the upper left on the plug metal; hook = neutral (both cables grey-lit), fix = the green label and signal, the floor pool +10 % on the certified arrival (F5), proof = the green scan; red only on the fault (strike, "?", NO LABEL line) | Why: F4 colour tells the story, T6 topic key (green, 124 deg from the last tech reel's red key)
5. Type motion: Sora 800 for the headline (PRICE / TESTED 184 px cap box), DM Mono 500 for labels and the caveat (36 px+ at 1080), caption Sora 600 60-64 px; headline words rise 14 px letter by letter; the strike is a 6 px red line drawn left to right in 0.45 s; TESTED rises 16 px with a 6 % overshoot; panel rows type in with a caret | Why: one bold word per beat, keyword/body 4.5x+ (T29-6)
6. Transitions: cables DROP in (b) 0-0.9 s with a 6 % settle; the label tile SLIDES in from the right (a) in 0.35 s with a small overshoot at "certified" and snaps onto the $4 jacket; the 4K/120 pulse DRAWS along both jackets (d) at "four K"; the label MORPHS (c) into the scan panel on "Scan"; the $40 tag PULLS away down (b) on "price tag"; the loop: the panel folds back into the label, the label slides out right, the cables lift out up to frame 0's drop; never a fade (T3b) | Why: every object enters from something on screen
7. Sound moments: our kit: a thud + tick as each cable lands (0.35, 0.65 s), a tick per compare mark, a tag swing swish and a cash-register-free click on the 4 -> 40 roll, a scratch-free swish on the strike, a snap as TESTED lands, a slide swish + snap for the label, a rising tone along the signal and a tick per lit pin group, a soft low blip on "?", the scan sweep and a tick per row, a drop swoosh for the tag; nothing on "ten", "certified", "scan" or "nothing" or in the 0.3 s after "nothing" | Why: ELEMENT SOUND 100 %, protected key words (concept)
8. Rewatch moment: the strike through PRICE at 3.3 s comes back in the payoff: on "price tag proves nothing" the $40 tag drops away and the headline slot reads "the LABEL." for the last 1.5 s, frame 0's "10x the PRICE." returns on the loop | Why: the opening claim is answered on screen, a reason to replay
9. Payoff: on the final hold (about 14.2-16.4 s) the scan panel shows Nordcable / NC-UHS2 / 2 m with three green ticks, the $4 certified cable lit under it, the $40 tag gone; the caption ends on "nothing" (protected) | Why: a five-second action the viewer can use and send (concept send line)
10. Lab: (a) KEYWORD JUMP PRICE / TESTED 184 px cap box vs caption body 40 px = 4.6x; (b) STILL GAP none over 1.2 s, no object still over 1.5 s (idle life table above); (c) TICKS on every compare mark, pin group, row and tag move; (d) SOUND hits on or 20 ms before their frame, at most 6 dB over the bed, bed 8-14 dB under the voice; (e) HUE ground key pool hue about 165 vs ear-note v2's graphite 214 = 49 deg; the key light green vs the last tech reel's red key 124 deg
Ledger rows (design/learning-ledger.md, tech; frame times are targets, the draft measures them):
L-T29-1: 2.5+ moving at once, still share 0.05 or less, no picture gap over 1.2 s (0-17 s)
L-T29-2: median move 0.35-0.45 s, overshoot on 30-35 %, the label slide 0.35 s with overshoot, panel rows respond in under 0.3 s
L-T29-3: 0 cuts, one push 1.00 -> 1.04
L-T29-4: transitions (b) drop 0-0.9 s, (a) label slide about 6.0 s, (d) signal draw about 8.6 s, (c) morph about 12.2 s, (b) tag pull about 14.3 s; no fade
L-T29-5: one caption line, 60-64 px, left from x 5 %, top y 64-66 %, word by word, current key word in green; 12 words or fewer at 1 s
L-T29-6: hook word 184 px struck through on "ten"; keyword/body 4.6x; every label 36 px+
L-T29-7: hero 56 % wide, centre y 52 % at 1.0, 8.6 and 15.5 s; nothing below y 1440
L-T29-8: graphite with a green topic key, frame saturation 20 % or less, cables lit by the brass key, green 124 deg from the last tech key
L-T29-9: our kit, cues -60..+45 ms, hits 6.5 dB or less over the bed
L-T29-10: voice about 80 % of the runtime, last word ends 1.2-1.5 s before the end
L-T29-11: one fix (scan the label); problem moving by 0.3 s, answer (TESTED) by 3.9 s; 17.0 s; last frame = frame 0
L-T29-12: read after posting against 1,000+ reach
L-T23-1 to T23-12: not taken where marked in the ledger (ref 29 wins); no cuts, no serif pair, no cream world, no counted list (the reel does not drift into them)

## Measurable targets the critic reads on the draft and final MP4
- Hero: cable group 600 +- 30 px wide at 1080, centre y 990-1060 px (52-55 %), at 1.0 s, 8.6 s and 15.5 s.
- Hook: "10x the PRICE." whole by 1.6 s; PRICE cap box 180 px+; strike drawn on "ten" +- 0.1 s; TESTED whole by 3.9 s; only one headline on screen (F9).
- Edges: 2 px and 1 px lines only at 1080 (F2); 1 px top highlight on every object; 2-layer contact shadow under each cable.
- Light: plug metal reaches OKLab L 0.80+ (F7); H4 0.60+ with no waiver; one glow on screen at most (F3).
- Flash: band/foot (y > 1440) under 100 px a frame at 60 fps and re-encoded at 30 fps; any frame over 1000 px named.
- Captions: each word rises at its onset (within 1 frame of the voice word start); no word before it is spoken.

STILLS CHECK: APPROVED (owner chat session_01AYvWRiq348XQsnHwaMWPqF, 11 Dec 2026): style frame 8/10 and opening round 2 8/10 (LOOK and OPENING APPROVED), LIGHT-LABEL ruling; the card's targets measured on draft 6 (hero 60 % wide, y 44-66 %, captions at y 70 %, strike on "ten", ENDING 1.4 s).
